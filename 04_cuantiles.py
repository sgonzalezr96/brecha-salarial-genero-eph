"""Ejecutar desde la raíz después de generar muestra.csv."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import chi2, norm

out = Path("results")
out.mkdir(exist_ok=True)
d = pd.read_csv("data/processed/muestra.csv")
d = d.loc[d.PP3E_TOT.between(1, 168) & d.EMPLEO.isin([1, 2])].copy()
assert d.PONDIIO.gt(0).all() and d.P21.gt(0).all() and d.CH04.isin([1, 2]).all()
d["rama"] = pd.cut(pd.to_numeric(d.PP04B_COD, errors="coerce"),
                   [99, 999, 3399, 3999, 4499, 4899, 5399, 5699, 6399,
                    6899, 8299, 8499, 8599, 8899, 9699, 9799],
                   labels=["primaria", "industria", "servicios_publicos",
                           "construccion", "comercio", "transporte", "hoteleria",
                           "informacion", "finanzas_inmuebles", "profesionales_apoyo",
                           "administracion", "educacion", "salud", "otros_servicios",
                           "hogares"]).astype("object").fillna("otra_o_sin_clasificar")
x = pd.DataFrame(dict(constante=1, mujer=d.CH04-1, edad=d.CH06-40,
                      edad2=(d.CH06-40)**2, informal=d.EMPLEO-1, horas=d.PP3E_TOT))
blocks = {"sexo": ["mujer"], "edad": ["edad", "edad2"],
          "formalidad": ["informal"], "horas": ["horas"]}
for field, name, ref in [("NIVEL_ED", "educacion", 4), ("REGION", "region", 1),
                         ("rama", "actividad", "comercio")]:
    values = d[field] if field == "rama" else d[field].astype(int)
    indicators = pd.get_dummies(values, prefix=name, dtype=float).drop(columns=f"{name}_{ref}")
    blocks[name] = list(indicators)
    x = x.join(indicators)

base = ["sexo", "edad", "educacion", "region"]
jobs = ["actividad", "formalidad"]
models = [["sexo"], base, base+jobs, base+["horas"], base+jobs+["horas"]]
w = d.PONDIIO.to_numpy()
y = np.log(d.P21.to_numpy())
from scipy.optimize import linprog
from scipy.sparse import csc_matrix

qs = [.25, .5, .75]
designs = []
for groups in models:
    names = ["constante"] + [c for g in groups for c in blocks[g]]
    designs.append((names, csc_matrix(x[names].to_numpy(float).T)))

def fit(X, q, weights, response=y):
    # Dual de la minimización de la pérdida cuantílica ponderada.
    result = linprog(-response, A_eq=X, b_eq=np.zeros(X.shape[0]),
                     bounds=np.column_stack(((q-1)*weights, q*weights)),
                     method="highs-ds")
    if not result.success:
        raise RuntimeError(result.message)
    return -result.eqlin.marginals

w = w/w.mean()
point = np.array([[fit(X,q,w) for q in qs] for _,X in designs],dtype=object)
# Bootstrap por vivienda, compartido por M1 y M5 y los tres cuantiles.
cluster = pd.factorize(d.CODUSU)[0]
N = cluster.max()+1
order = np.argsort(y)
def replicate(seed):
    rng = np.random.default_rng(seed)
    weights = w*np.bincount(rng.integers(N,size=N),minlength=N)[cluster]
    def quantiles(sex):
        ix = order[d.CH04.to_numpy()[order] == sex]
        cum = weights[ix].cumsum()
        return y[ix[np.searchsorted(cum,cum[-1]*np.array(qs))]]
    raw = quantiles(2)-quantiles(1)
    keep = weights>0
    X = designs[-1][1][:,keep]
    adjusted = [fit(X,q,weights[keep],y[keep])[1] for q in qs]
    return np.array([raw,adjusted])

if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as pool:
        boot = np.array(list(pool.map(replicate,range(202600,202799))))
    rows, coefficients, tests = [], [], []
    for j, (names, X) in enumerate(designs):
        model = f"M{j+1}"
        beta = np.array([b[1] for b in point[j]])
        sample = boot[:,int(j==4),:] if j in (0,4) else None
        if sample is not None:
            D = np.array([[1,-1,0],[0,1,-1]])
            delta = D@beta
            V = np.cov(sample@D.T,rowvar=False)
            stat = delta@np.linalg.solve(V,delta)
            tests.append([model,stat,2,chi2.sf(stat,2)])
        for k,q in enumerate(qs):
            coefficients.extend([model,q,name,value] for name,value in zip(names,point[j,k]))
            se = p = low = high = np.nan
            if sample is not None:
                se = sample[:,k].std(ddof=1)
                p = 2*norm.sf(abs(beta[k]/se))
                low,high = -100*np.expm1(beta[k]+np.array([1,-1])*norm.ppf(.975)*se)
            rows.append([model,q,len(d),beta[k],-100*np.expm1(beta[k]),se,p,low,high])

    def save(data,columns,file):
        frame = pd.DataFrame(data,columns=columns.split())
        frame.to_csv(out/file,index=False,float_format="%.10g")
        if len(data)<20:
            print(frame.to_string(index=False))
    save(rows,"modelo q n beta_mujer brecha_pct ee_beta p ic95_inf_pct ic95_sup_pct","cuantiles.csv")
    save(coefficients,"modelo q termino beta","coeficientes_cuantiles.csv")
    save(tests,"modelo Wald gl p","wald_cuantiles.csv")
