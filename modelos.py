"""Estimación ponderada de la brecha. Ejecutar desde la raíz del proyecto."""
from pathlib import Path
import highspy as hs
import numpy as np
import pandas as pd

R = Path("results")
Q = [.10, .25, .50, .75, .90, .95, .99]


def muestras():
    d = pd.read_csv("data/processed/muestra.csv", dtype={"CODUSU": str})
    assert d.CH04.isin([1, 2]).all() and d.PONDIIO.gt(0).all() and d.P21.gt(0).all()
    d["Mujer"] = d.CH04.eq(2).astype(int)
    d["edad"] = (d.CH06 - 40) / 10
    d["edad2"] = d.edad**2
    d["jornada"] = d.horas / 10
    # Agrupar sin instrucción con primaria incompleta.
    d["educacion"] = d.NIVEL_ED.replace({7: 1})
    division = d.PP04B_COD // 100
    d["rama"] = pd.cut(division, [0, 9, 39, 40, 48, 53, 56, 82, 84, 88, 96, 98, 99],
                       labels=False) + 1
    d.loc[d.PP04B_COD.eq(9900), "rama"] = 10  # Organismos extraterritoriales y otros servicios
    d.loc[d.PP04B_COD.eq(9999), "rama"] = np.nan
    flujo = [("Inicial mensual", 0, len(d))]
    a = d.copy()
    for nombre, valido in [
        ("Horas positivas hasta 168", d.horas.gt(0) & d.horas.le(168)),
        ("Edad, educación y región", d.CH06.between(18, 64) & d.NIVEL_ED.isin(range(1, 8))
         & d.REGION.isin([1, 40, 41, 42, 43, 44])),
        ("Formalidad conocida", d.EMPLEO.isin([1, 2])),
        ("Actividad distinta de 9999", d.PP04B_COD.ne(9999)),
        ("División CAES agrupable", d.rama.notna())]:
        antes = len(a)
        a = a.loc[valido.loc[a.index]].copy()
        flujo.append((nombre, antes - len(a), len(a)))
    pd.DataFrame(flujo, columns=["paso", "excluidos", "restantes"]).to_csv(
        R/"muestra_modelos.csv", index=False)
    conteos = []
    for c in ["educacion", "REGION", "rama", "EMPLEO"]:
        a[c] = a[c].astype(int)
        t = pd.crosstab(a[c], a.Mujer)
        t.columns = ["varones", "mujeres"]
        conteos.append(t.rename_axis("codigo").reset_index().assign(variable=c))
    pd.concat(conteos).to_csv(R/"soporte.csv", index=False)
    return d, a


def diseno(d, modelo, nombres=False):
    x = d[["Mujer"]].copy()
    x.insert(0, "constante", 1.)
    if modelo >= 2:
        x[["edad", "edad2"]] = d[["edad", "edad2"]]
    if modelo >= 3:
        x["jornada"] = d.jornada
    referencias = {"educacion": 4, "REGION": 1} if modelo >= 2 else {}
    if modelo == 4:
        referencias.update(rama=4, EMPLEO=1)
    for campo, ref in referencias.items():
        indicadores = pd.get_dummies(d[campo], prefix=campo, dtype=float)
        x = x.join(indicadores.drop(columns=f"{campo}_{ref}"))
    if nombres:
        return x
    return x.to_numpy(float)


def cuantil(x, y, w, q, devolver_dual=False):
    # Dual de la pérdida asimétrica ponderada: X' u = 0.
    # Cada individuo tiene límites propios. No se penalizan los coeficientes.
    n, k = x.shape
    solver = hs.Highs()
    for opcion, valor in [("output_flag", False), ("threads", 1), ("solver", "simplex")]:
        estado = solver.setOptionValue(opcion, valor)
        assert estado == hs.HighsStatus.kOk
    solver.addCols(n, y, (q-1)*w, q*w, 0, [], [], [])
    filas, columnas = np.nonzero(x.T)
    inicio = np.cumsum(np.r_[0, np.bincount(filas)])
    solver.addRows(k, np.zeros(k), np.zeros(k), len(filas), inicio, columnas, x[columnas, filas])
    solver.setMaximize()
    solver.run()
    if solver.getModelStatus() != hs.HighsModelStatus.kOptimal:
        raise RuntimeError(solver.modelStatusToString(solver.getModelStatus()))
    b = np.array(solver.getSolution().row_dual)
    r = y - x @ b
    perdida = w @ np.maximum(q*r, (q-1)*r)
    assert np.isclose(perdida, solver.getObjectiveValue(), rtol=1e-7, atol=1e-7)
    if k == 2:
        for sexo in (0, 1):
            j = x[:, 1] == sexo
            orden = np.argsort(y[j])
            acumulada = w[j][orden].cumsum()
            valor = y[j][orden[np.searchsorted(acumulada, q*acumulada[-1])]]
            assert np.isclose(b[0] + sexo*b[1], valor, atol=1e-7)
    if devolver_dual:
        return b, np.asarray(solver.getSolution().col_value)
    return b, solver.getInfo().simplex_iteration_count


def estimar(cuantilica=False):
    d, a = muestras()
    filas, colas = [], []
    for resultado, campo in [("mensual", "P21"), ("horario", "salario_hora")]:
        inicial = d.dropna(subset=[campo])
        for modelo, datos in [(0, inicial)] + [(i, a) for i in range(1, 5)]:
            x = diseno(datos, max(1, modelo))
            y = np.log(datos[campo].to_numpy(float))
            w = datos.PONDIIO.to_numpy(float)
            w = w / w.mean()
            raiz = np.sqrt(w)
            xw = x * raiz[:, None]
            assert np.linalg.matrix_rank(xw) == x.shape[1]
            condicion = np.linalg.cond(xw)
            nombre = f"M{modelo}" if modelo else "M1 inicial"
            for q in Q if cuantilica else [None]:
                if cuantilica:
                    b, it = cuantil(x, y, w, q)
                else:
                    b = np.linalg.lstsq(xw, y*raiz, rcond=None)[0]
                    it = 0
                filas.append([resultado, nombre, q, len(y), b[1], -100*np.expm1(b[1]),
                              x.shape[1], condicion, it])
                if q in [.95, .99]:
                    residuo = y - x @ b
                    for sexo in [0, 1]:
                        grupo = x[:, 1] == sexo
                        arriba = w[grupo & (residuo > 1e-7)]
                        empates = grupo & (abs(residuo) <= 1e-7)
                        colas.append([resultado, nombre, q, sexo, len(arriba), empates.sum(),
                                      100*arriba.sum()/w[grupo].sum(),
                                      arriba.sum()**2/(arriba@arriba) if len(arriba) else 0,
                                      100*arriba.max()/arriba.sum() if len(arriba) else np.nan])
    tabla = pd.DataFrame(filas, columns="resultado modelo q n beta_mujer brecha_pct columnas condicion iteraciones".split())
    archivo = "cuantilica" if cuantilica else "lineal"
    tabla.to_csv(R/f"{archivo}.csv", index=False, float_format="%.10g")
    if cuantilica:
        pd.DataFrame(colas, columns="resultado modelo q mujer n_superior empates pct_peso_superior n_efectivo_superior max_peso_pct".split()).to_csv(
            R/"colas.csv", index=False, float_format="%.6g")
    return tabla


