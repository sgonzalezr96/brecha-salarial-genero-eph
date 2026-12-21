"""Ejecutar desde la raíz después de generar muestra.csv."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import chi2, norm
import matplotlib.pyplot as plt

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
summary, estimates, tests = [], [], []
w = d.PONDIIO.to_numpy()
y = np.log(d.P21.to_numpy())
for j, groups in enumerate(models, 1):
    model = f"M{j}"
    names = ["constante"] + [c for g in groups for c in blocks[g]]
    X = x[names].to_numpy(float)
    n, k = X.shape
    # Mínimos cuadrados ponderados por QR y covarianza robusta HC3.
    root = np.sqrt(w)
    Q, R = np.linalg.qr(X * root[:, None])
    assert np.linalg.matrix_rank(R) == k
    A = np.linalg.solve(R, Q.T)
    b = A @ (root*y)
    residual = y-X@b
    h = (Q**2).sum(axis=1)
    assert h.max() < 1-1e-10
    influence = A * (root*residual/(1-h))
    cov = influence @ influence.T
    se = np.sqrt(cov.diagonal())
    z = b/se
    p = 2*norm.sf(abs(z))
    for i, name in enumerate(names):
        estimates.append([model, name, b[i], se[i], z[i], p[i], p[i]<.05])
    contrasts = {g: blocks[g] for g in groups}
    if "actividad" in groups:
        contrasts["actividad_y_formalidad"] = blocks["actividad"]+blocks["formalidad"]
    if j == 2:
        contrasts["controles_M2"] = names[2:]
    for group, cols in contrasts.items():
        idx = [names.index(c) for c in cols]
        stat = b[idx] @ np.linalg.solve(cov[np.ix_(idx, idx)], b[idx])
        prob = chi2.sf(stat, len(idx))
        tests.append([model, group, len(idx), stat, prob, prob<.05])
    adj = 1-(w@residual**2)/(w@(y-np.average(y, weights=w))**2)*(n-1)/(n-k)
    gap, low, high = -100*np.expm1(b[1]+norm.ppf(.975)*se[1]*np.array([0,1,-1]))
    summary.append([model,n,b[1],p[1],gap,low,high,adj])

def save(rows, columns, filename):
    table = pd.DataFrame(rows, columns=columns.split())
    table.to_csv(out/filename, index=False, float_format="%.10g")
    return table

save(estimates, "modelo termino beta ee_HC3 z p significativo_5pct", "coeficientes.csv")
save(tests, "modelo bloque gl Wald p significativo_5pct", "wald.csv")
s = save(summary, "modelo n beta_mujer p brecha_pct inferior95 superior95 R2_ajustado", "modelos.csv")
print(s.to_string(index=False))
fig, ax = plt.subplots(figsize=(8,4), layout="constrained")
ax.errorbar(s.brecha_pct, range(5), xerr=[s.brecha_pct-s.inferior95,
            s.superior95-s.brecha_pct], fmt="o", color="#006F63", capsize=5)
ax.set_yticks(range(5), ["M1   Sexo","M2   + edad, educación y región",
              "M3   M2 + actividad y formalidad","M4   M2 + horas","M5   Todos los controles"])
ax.invert_yaxis()
ax.set_xlim(left=0)
ax.set_xlabel("Brecha entre medias geométricas (%) con IC del 95 % (HC3)")
ax.set_title("Ingreso mensual de la ocupación principal · EPH 2T 2026")
fig.savefig(out/"modelos.svg")
