"""Acceso por consola al análisis del notebook correspondiente."""
from pathlib import Path
from ejecutar import ejecutar

if __name__ == "__main__":
    ejecutar(Path("03_regresion_lineal.ipynb"))
