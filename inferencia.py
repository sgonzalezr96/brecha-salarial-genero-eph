"""Inferencia aproximada por vivienda para log(P21). Ejecutar después de 04."""
from math import erfc, sqrt, exp, gamma
import numpy as np
import pandas as pd
from modelos import R, Q, muestras, diseno, cuantil


def wald(b, influencia):
    """Cola chi cuadrado por recurrencia de la gamma incompleta."""
    cov = influencia.T @ influencia
    k = len(b)
    assert np.linalg.matrix_rank(cov) == k
    z = max(0., float(b @ np.linalg.solve(cov, b)) / 2)
    a = .5 if k % 2 else 1.
    p = erfc(sqrt(z)) if k % 2 else exp(-z)
    while a < k/2:
        p += exp(-z)*z**a/gamma(a+1)
        a += 1
    return min(1., p)


def holm(p):
    orden = np.argsort(p)
    ajuste = np.maximum.accumulate(np.asarray(p)[orden]*np.arange(len(p), 0, -1))
    return np.minimum(ajuste[np.argsort(orden)], 1)


def inferir():
    a = muestras()[1]
    grupo, viviendas = pd.factorize(a.CODUSU)
    g = len(viviendas)
    print(len(a), "personas en", g, "viviendas")
    w = a.PONDIIO.to_numpy(float)
    w = w/w.mean()
    y = np.log(a.P21.to_numpy(float))
    coef, bloques, pruebas = [], [], []
    ajustes = {}
    etiquetas = ["Lineal"] + [f"P{round(100*q)}" for q in Q]
    for i in range(1, 5):
        m = f"M{i}"
        matriz = diseno(a, i, nombres=True)
        x = matriz.to_numpy(float)
        for q, etiqueta in zip([None]+Q, etiquetas):
            if q is None:
                b = np.linalg.lstsq(x*np.sqrt(w[:, None]), y*np.sqrt(w), rcond=None)[0]
                u = w*(y-x@b)
            else:
                # El dual distribuye el puntaje en las observaciones empatadas.
                b, u = cuantil(x, y, w, q, devolver_dual=True)
            assert np.max(abs(x.T@u)) < 1e-4
            s = np.zeros((g, len(b)))
            np.add.at(s, grupo, x*u[:, None])
            r = y-x@b
            escala = min(r.std(), np.subtract(*np.percentile(r, [75, 25]))/1.349)
            for factor in [0.7, 1., 1.4]:
                # Núcleo gaussiano alrededor de cero para la derivada de los puntajes.
                h = factor*1.06*escala*g**(-.2)
                densidad = 1 if q is None else np.exp(-.5*(r/h)**2)/(h*np.sqrt(2*np.pi))
                jac = x.T @ ((w*densidad)[:, None]*x)
                infl = np.linalg.solve(jac, s.T).T * np.sqrt(g/(g-1))
                ajustes[factor, m, etiqueta] = b[1], infl[:, 1]
                if factor != 1:
                    continue
                for nombre, valor, col in zip(matriz.columns, b, infl.T):
                    ee = np.linalg.norm(col)
                    coef.append([m, etiqueta, nombre, valor, ee, valor-1.96*ee,
                                 valor+1.96*ee, erfc(abs(valor/ee)/sqrt(2))])
                for nombre in ["edad", "educacion", "REGION", "rama", "EMPLEO", "jornada", "Mujer"]:
                    idx = matriz.columns.str.startswith(nombre)
                    if idx.any():
                        bloques.append([m, etiqueta, nombre, sum(idx), wald(b[idx], infl[:, idx])])
    for f in [.7, 1., 1.4]:
        for t in etiquetas:
            beta, influencia = ajustes[f, "M4", t]
            p = erfc(abs(beta)/np.linalg.norm(influencia)/sqrt(2))
            pruebas.append([f, "H1-M4", t, np.nan, np.nan, np.nan, p])
        for m in ["M1", "M2", "M3", "M4"]:
            # H2: cinco diferencias respecto de P50. P99 no integra la prueba.
            b, v = ajustes[f, m, "P50"]
            pares = [ajustes[f, m, t] for t in etiquetas[1:-1] if t != "P50"]
            dif = np.array([a-b for a, _ in pares])
            inf = np.column_stack([u-v for _, u in pares])
            pruebas.append([f, "H2", m, np.nan, np.nan, np.nan, wald(dif, inf)])
        for t in etiquetas:
            b, u = ajustes[f, "M2", t]
            c, v = ajustes[f, "M3", t]
            # H3: reducción de brecha en puntos, delta con covarianza emparejada.
            dif = 100*(exp(c)-exp(b))
            ee = 100*np.linalg.norm(exp(c)*v-exp(b)*u)
            pruebas.append([f, "H3", t, dif, dif-1.96*ee, dif+1.96*ee, erfc(abs(dif/ee)/sqrt(2))])
    C = pd.DataFrame(coef, columns="modelo ajuste variable beta ee li95 ls95 p".split())
    B = pd.DataFrame(bloques, columns="modelo ajuste bloque gl p".split())
    T = pd.DataFrame(pruebas, columns="ancho hipotesis ajuste reduccion_pp li95 ls95 p".split())
    for (f, hip), t in T.groupby(["ancho","hipotesis"]):
        idx = t.index[~t.ajuste.isin(["Lineal", "P99"])]
        T.loc[idx, "p_holm"] = holm(T.loc[idx, "p"])
    for tabla, archivo in [(C,"coeficientes"), (B,"wald"), (T,"contrastes")]:
        tabla.to_csv(R/f"inferencia_{archivo}.csv", index=False, float_format="%.10g")
    return C, B, T


if __name__ == "__main__":
    inferir()

