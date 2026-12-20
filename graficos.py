"""Figuras 16:9 para presentación. El eje horizontal es categórico."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from modelos import R, Q

COLORES = ["#365790", "#b44912", "#007868", "#743895"]


def figuras(lineal, cuantiles):
    for variable, titulo in [("mensual", "Ingreso mensual"), ("horario", "Ingreso horario aproximado")]:
        t = cuantiles.query("resultado == @variable and modelo != 'M1 inicial'")
        tabla = t.pivot(index="q", columns="modelo", values="brecha_pct")
        tabla["M3 menos M2 (pp)"] = tabla.M3 - tabla.M2
        tabla.to_csv(R/f"comparacion_{variable}.csv", float_format="%.5f")
        medias = lineal.query("resultado == @variable").set_index("modelo").brecha_pct
        for tipo, texto in [("modelos", "Brecha por modelo"), ("jornada", "Cambio al incorporar horas"),
                            ("metodos", "M4 · Comparación de métodos")]:
            fig, ax = plt.subplots(figsize=(12.8, 7.2))
            fig.subplots_adjust(left=.10, right=.96, bottom=.19, top=.77)
            fig.text(.10, .90, titulo + "   /   " + texto, fontsize=23, weight="bold", color="#162e45")
            ax.axvspan(5.55, 6.4, color="#eef0f6")
            ax.axhline(0, color="#677381", lw=1)
            for i, modelo in enumerate(["M1", "M2", "M3", "M4"]):
                if tipo == "jornada" and i not in (1, 2):
                    continue
                if tipo == "metodos" and i != 3:
                    continue
                y = tabla[modelo].to_numpy()
                estilo = dict(color=COLORES[i], lw=3, marker="os^D"[i], ms=8)
                etiqueta = "Cuantílica" if tipo == "metodos" else modelo
                ax.plot(range(6), y[:6], label=etiqueta, **estilo)
                ax.plot([5, 6], y[5:], ls="--", **estilo)
            if tipo == "metodos":
                ax.axhline(medias.M4, color=COLORES[0], lw=3, label=f"Lineal ponderada ({medias.M4:.1f} %)")
            ax.set_xticks(range(7), [f"P{round(100*q)}" for q in Q])
            ax.set_xlim(-.3, 6.4)
            ax.set_ylabel("Brecha respecto de varones (%)", fontsize=15)
            ax.tick_params(labelsize=14)
            ax.grid(axis="y", alpha=.22)
            ax.spines[:].set_visible(False)
            ax.legend(loc="lower left", bbox_to_anchor=(0, 1), ncol=4, fontsize=14, frameon=False)
            fig.text(.10, .075, f"Cuantiles a igual distancia visual   ·   P99 complementario   ·   Muestra común de {t.n.iloc[0]} personas", fontsize=12)
            fig.text(.10, .035, "Fuente: INDEC, EPH 2T 2026. Elaboración propia con PONDIIO.", fontsize=11)
            fig.savefig(R/f"{tipo}_{variable}.png", dpi=150)
            plt.close(fig)
