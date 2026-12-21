# Brecha salarial y jornada · EPH 2T 2026

Trabajo práctico de Estadística, Maestría en Ciencia de Datos, UBA. ¿Cómo cambia la brecha salarial mensual a lo largo de la distribución y qué relación guarda con las horas trabajadas?

Fuente: Instituto Nacional de Estadística y Censos (INDEC). [Catálogo](https://www.indec.gob.ar/Institucional/Indec/BasesDeDatos) · [Microdatos TXT](https://www.indec.gob.ar/ftp/cuadros/menusuperior/eph/EPH_usu_2_Trim_2026_txt.zip) · [Diseño de registros](https://www.indec.gob.ar/ftp/cuadros/menusuperior/eph/EPH_registro_2T2026.pdf).

## Reproducción

Desde la raíz del proyecto, con Python 3.12 en un entorno virtual activado, ejecutar en orden

```sh
python -m pip install -r requirements.txt
python ejecutar.py
```

También se pueden abrir los dos notebooks en Jupyter y ejecutar todas las celdas en orden. El primero recupera los originales si faltan en data/raw, muestra sus huellas SHA-256, valida período y claves y crea data/processed/muestra.csv. El segundo regenera descriptivos, brechas p1–p99 y gráficos en results. Los CSV usan coma como separador y punto decimal. La primera ejecución requiere conexión al INDEC si los insumos no están en data/raw.

## Variables conservadas

| Dimensión | Campos y significado |
|---|---|
| Identificación | CODUSU vivienda, NRO_HOGAR hogar, COMPONENTE persona, ANO4 y TRIMESTRE período |
| Localización | REGION y AGLOMERADO |
| Características personales | CH04 sexo registrado (1 varón, 2 mujer), CH06 edad, NIVEL_ED nivel educativo |
| Trabajo | ESTADO actividad, CAT_OCUP categoría, PP04B_COD rama económica de la ocupación principal |
| Formalidad | EMPLEO formalidad del puesto (1 formal, 2 informal), SECTOR formalidad del sector, PP07H descuento jubilatorio |
| Ingreso y tiempo | P21 ingreso mensual habitual de la ocupación principal en pesos, PP3E_TOT horas efectivas de esa ocupación en la semana de referencia |
| Pesos | PONDERA general, PONDIIO ocupación principal, PONDII ingreso total individual, PONDIH ingreso del hogar |

El diseño de registros (pp. 20–21 y 30–35, anexo I) fundamenta el uso de PONDIIO corregido por no respuesta para P21. También se usa para la jornada de estos perceptores, por lo que no se estima la jornada de toda la población ocupada. La columna n es el recuento sin ponderar. El perfil cuenta coincidencias numéricas, no declara faltante todo valor terminado en nueves. Consultar categorias.csv para las frecuencias originales.

## Muestra y resultados

De 44.467 personas, sin claves duplicadas, quedan 19.990 ocupadas, 14.180 asalariadas, 13.786 de 18 a 64 años y 11.397 con P21 positivo. El último paso excluye 2.214 casos con −9 y 175 con cero. Todos los pesos finales son positivos. Ver results/filtros.csv para las bajas sucesivas.

La media mensual ponderada es $1.003.628 para mujeres y $1.297.296 para varones (22,6 % de diferencia). La brecha se define como 100 × (1 − ingreso de mujeres / ingreso de varones) para cada estadístico. En p10, p25, p50, p75 y p90 alcanza respectivamente 50 %, 40 %, 27,3 %, 13,3 % y 0 %. El patrón descriptivo es compatible con H1 y H2. La igualdad en p90 puede reflejar concentración en montos redondos y no implica igualdad en toda la cola superior.

Para 5.371 mujeres y 5.820 varones las horas son positivas y posibles. Se mantienen 203 casos de cero horas y tres con 999 solo en el análisis mensual. La jornada media es de 30,87 y 40,70 horas respectivamente. El ingreso horario aproximado, P21 / (horas × 52/12), tiene medianas de $6.346 y $6.250. Una semana atípica puede distorsionar el cociente, en especial con pocas horas. No se imputaron datos ni se recortaron valores extremos.

Comparar cocientes horarios cambia la variable y la muestra. Para evaluar H3 posteriormente conviene comparar modelos de ingreso mensual con y sin horas sobre las mismas personas y medir por separado el cambio de muestra. Los descriptivos no incorporan inferencia del diseño complejo. La EPH cubre aglomerados urbanos. La selección por empleo asalariado e ingreso declarado, la no respuesta y las diferencias de composición limitan la generalización y la interpretación causal. CH04 no releva toda la diversidad de identidades de género.


## Video 3 · Regresión lineal

Después de instalar los requisitos y ejecutar los notebooks, correr `python 03_modelos.py` desde la raíz. [Diapositivas y guion](video3.md) · [Resumen](results/modelos.csv) · [Coeficientes y pruebas individuales](results/coeficientes.csv) · [Contrastes conjuntos](results/wald.csv).

|Modelo|Variables|Brecha|IC 95 % aproximado|R² ajustado|
|---|---|---:|---:|---:|
|M1|Sexo|30,3 %|26,6–33,8 %|0,053|
|M2|M1 + edad, edad², educación y región|38,2 %|35,1–41,1 %|0,255|
|M3|M2 + actividad y formalidad|16,6 %|12,5–20,5 %|0,472|
|M4|M2 + horas semanales|22,6 %|19,0–26,0 %|0,424|
|M5|M3 + horas semanales|9,9 %|5,7–13,9 %|0,543|

![Brechas e intervalos por modelo](results/modelos.svg)

Se ajusta ln(P21) por mínimos cuadrados ponderados con PONDIIO sobre los mismos 11.191 casos con horas válidas y formalidad conocida. La brecha es 100 × (1 − exp(β de mujer)) entre medias geométricas condicionales. En esos casos la brecha aritmética bruta es 22,5 %. El 22,6 % descriptivo inicial usa 11.397 casos. El 22,6 % de M4 corresponde a otra medida.

La caída al sumar horas es de 15,6 puntos de M2 a M4 y 6,7 de M3 a M5. M3 y M4 son alternativas no anidadas. Las diferencias entre estimaciones son descriptivas. Los contrastes de Wald evalúan coeficientes dentro de cada modelo. La asociación es compatible con H3 y no identifica causas.

### Cómo leer los contrastes

Se centra la edad en 40 antes de elevarla al cuadrado. Las referencias son varón, secundaria completa (4), Gran Buenos Aires (1), comercio y empleo formal. Agrupamos PP04B_COD en 15 ramas amplias y una categoría residual según los cortes explícitos del script. Es una agrupación propia. Las horas efectivas de una semana pueden diferir de la jornada habitual.

Con intercepto, educación tiene seis indicadores para siete niveles. Los códigos 1 a 7 representan primaria incompleta, primaria completa, secundaria incompleta, secundaria completa, superior incompleta, superior completa y sin instrucción. Para cada fila se contrasta β = 0 frente a β ≠ 0. Una diferencia porcentual respecto de la referencia se obtiene con 100 × (exp(β) − 1). El Wald de educación en M5 contrasta los seis ceros simultáneamente (χ² = 268,60, 6 grados de libertad, p < 0,001). Rechazar indica que al menos un nivel difiere de la referencia.

Usamos aproximación normal bilateral y Wald χ² con HC3 al 5 %, sin corrección por comparaciones múltiples. HC3 contempla heterocedasticidad pero no todo el diseño complejo de la EPH. Los grupos pequeños requieren cautela. Los controles responden a las preguntas de investigación y no se eliminan automáticamente por su p-valor.

## Video 5 · Regresión cuantílica

[Guion de cinco minutos](video5.md) · [Diapositivas para descargar y abrir en un navegador](video5.html) · [Brechas e intervalos](results/cuantiles.csv) · [Coeficientes](results/coeficientes_cuantiles.csv) · [Wald](results/wald_cuantiles.csv)

Después de generar la muestra, ejecutar `python 04_cuantiles.py`. En las mismas 11.191 observaciones y con la misma especificación de M1 a M5, el programa minimiza la pérdida cuantílica de ln(P21) ponderada por PONDIIO mediante programación lineal dual. Cada ajuste usa toda la muestra. La brecha condicional para cada τ es 100 × (1 − exp(β de mujer en τ)). El indicador de sexo no interactúa con los controles.

|Modelo|Q25|Mediana|Q75|
|---|---:|---:|---:|
|M1|40,0 %|27,3 %|13,3 %|
|M2|42,4 %|35,5 %|29,0 %|
|M3|16,0 %|14,9 %|17,0 %|
|M4|22,0 %|22,7 %|22,5 %|
|M5|8,2 %|11,0 %|9,8 %|

En M1 y M5 estimamos la covarianza con 199 réplicas bootstrap por vivienda (CODUSU, semillas 202600 a 202798). Cada réplica comparte los mismos sorteos entre cuantiles. M1 equivale a tomar cuantiles ponderados por sexo. Los valores p individuales usan aproximación normal bilateral y los intervalos transforman los extremos del intervalo normal del coeficiente. Las celdas vacías en M2–M4 indican que solo se estimaron valores puntuales.

Para H2 el contraste de Wald evalúa las diferencias entre coeficientes de mujer consecutivos, con dos grados de libertad. En M1 se rechaza la igualdad (p < 0,001). En M5 no se rechaza (p = 0,328), aunque cada coeficiente difiere significativamente de cero al 5 %. H3 se analiza descriptivamente al sumar horas. Los errores son aproximados por el número de réplicas, los empates en ingresos y el diseño complejo de la encuesta, que el remuestreo por vivienda no reproduce por completo.
