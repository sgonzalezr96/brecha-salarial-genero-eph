# Brecha salarial y jornada · EPH 2T 2026

Trabajo práctico de Estadística, Maestría en Ciencia de Datos, UBA. ¿Cómo cambia la brecha salarial mensual a lo largo de la distribución y qué relación guarda con las horas trabajadas?

Fuente: Instituto Nacional de Estadística y Censos (INDEC). [Catálogo](https://www.indec.gob.ar/Institucional/Indec/BasesDeDatos) · [Microdatos TXT](https://www.indec.gob.ar/ftp/cuadros/menusuperior/eph/EPH_usu_2_Trim_2026_txt.zip) · [Diseño de registros](https://www.indec.gob.ar/ftp/cuadros/menusuperior/eph/EPH_registro_2T2026.pdf).

## Guía de lectura

1. [Preparación de la muestra](01_preprocesamiento.ipynb)
2. [Distribución del ingreso y la jornada](02_analisis_exploratorio.ipynb)
3. [Regresión lineal ponderada](03_regresion_lineal.ipynb)
4. [Regresión cuantílica, pruebas y conclusiones](04_regresion_cuantilica.ipynb)

**H1** plantea que existe una brecha de ingresos. **H2** plantea que su magnitud varía entre cuantiles. **H3** plantea que la brecha disminuye al agregar las horas semanales. La información corresponde al sexo registrado por la EPH.

## Reproducción

Desde la raíz del proyecto, con Python 3.12 en un entorno virtual activado, ejecutar en orden

```sh
python -m pip install -r requirements.txt
python ejecutar.py
```

También se pueden abrir los cuatro notebooks en Jupyter y ejecutar todas las celdas en orden. El primero recupera los originales si faltan en data/raw, muestra sus huellas SHA-256, valida período y claves y crea data/processed/muestra.csv. El segundo regenera descriptivos, brechas p1–p99 y gráficos en results. Los dos últimos regeneran las regresiones. Las 199 réplicas del cuarto pueden tardar varios minutos. Los CSV usan coma como separador y punto decimal. La primera ejecución requiere conexión al INDEC si los insumos no están en data/raw.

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

Comparar cocientes horarios cambia la variable y la muestra. Comparamos modelos de ingreso mensual con y sin horas sobre las mismas personas. Los descriptivos no incorporan inferencia del diseño complejo. La EPH cubre aglomerados urbanos. La selección por empleo asalariado e ingreso declarado, la no respuesta y las diferencias de composición limitan la generalización y la interpretación causal. CH04 no releva toda la diversidad de identidades de género.


## Video 3 · Regresión lineal

Para repetir solo una etapa después de 01, usar `python 03_modelos.py` o `python 04_cuantiles.py` desde la raíz. [Diapositivas y guion](video3.md) · [Resumen](results/modelos.csv) · [Coeficientes y pruebas individuales](results/coeficientes.csv) · [Contrastes conjuntos](results/wald.csv).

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

## Regresión cuantílica · Resultados actualizados

El informe preliminar usaba cuatro modelos. Su M3 corresponde al actual M4 y su M4 al actual M5 en cuanto a variables. El nuevo M3 incorpora actividad y formalidad sin horas. El análisis usa la misma codificación y las mismas 11.191 personas que el lineal. El [guion del video 5](video5.md) y las [diapositivas para descargar y abrir en el navegador](video5.html) cubren los siete cuantiles.

Cada ajuste pondera por PONDIIO y estima un cuantil de ln(P21) en toda la muestra. La brecha porcentual es 100 × (1 − exp(β de mujer)). P99 se muestra por separado y queda fuera de las pruebas conjuntas principales.

|Percentil|M1|M2|M3|M4|M5|
|---|---:|---:|---:|---:|---:|
|P10|50,00 %|50,61 %|21,04 %|23,47 %|13,67 %|
|P25|40,00 %|42,42 %|15,99 %|21,97 %|8,17 %|
|P50|27,27 %|35,50 %|14,89 %|22,70 %|11,03 %|
|P75|13,33 %|28,98 %|17,03 %|22,49 %|9,76 %|
|P90|0,00 %|27,20 %|9,21 %|22,34 %|7,56 %|
|P95|16,67 %|23,66 %|5,38 %|18,21 %|4,33 %|
|P99*|20,00 %|27,18 %|14,84 %|20,80 %|12,88 %|


![Brecha salarial en siete cuantiles](results/cuantiles.png)

## Conclusiones

- **H1 · Existencia.** En M5 hay evidencia de una brecha distinta de cero en P10, P25, P50 y P75 al 5 %. En P90 y P95 los intervalos incluyen cero.
- **H2 · Variación.** Para P10 a P95 rechazamos la igualdad de coeficientes en M1 (p < 0,001), M2 y M3. No la rechazamos en M4 ni en M5 (p = 0,286 en M5). Esto no prueba igualdad. En el contraste secundario de P25, P50 y P75, M5 conserva el resultado anterior (p = 0,328).
- **H3 · Jornada.** Las estimaciones bajan en los seis cuantiles principales en ambas comparaciones. Tras ajustar por Holm, 6 de 12 reducciones son significativas al 5 %. De M2 a M4 son P10, P25, P50 y P75. De M3 a M5 son P25 y P75. La mayor reducción se observa de M2 a M4 en P10, con 27,14 puntos porcentuales.

**Suelo pegajoso.** La brecha bruta del 50 % en P10 frente al 27,27 % en la mediana es compatible con una desventaja más marcada en ingresos bajos. El contraste global en M5 no permite sostener ese patrón después de todos los controles.

**Techo de cristal.** El empate en P90 de M1 no se mantiene en P95 ni en P99. En M5 la brecha estimada pasa de 7,56 % a 4,33 % y luego a 12,88 %. En P99 el intervalo puntual aproximado va de −0,13 % a 24,19 %. El repunte exploratorio no basta para afirmar que exista un techo de cristal. Estas asociaciones no miden discriminación causal.


### Verificación y alcance

El archivo de [sensibilidad](results/sensibilidad.csv) compara las 35 estimaciones con otra corrida sobre 11.166 personas. Se excluyen 18 casos con código 9999 y siete con 0035 o 0045. Con la codificación actual, la mayor variación absoluta es 0,94 puntos en M2, P95. Esta comprobación aísla el cambio de muestra. El informe preliminar tenía su propia agrupación de ramas.

Usamos 199 réplicas por vivienda con reemplazo (CODUSU, semillas 202600 a 202798), compartidas por los cinco modelos y siete cuantiles. Ponderamos por PONDIIO multiplicado por la frecuencia de selección. Las pruebas e intervalos individuales usan aproximación normal. El Wald conjunto compara coeficientes consecutivos. El contraste de tres cuartiles se conserva como análisis secundario. Los resultados son aproximados por los empates, la cantidad de réplicas y el diseño complejo que no se reproduce íntegramente. Las estimaciones no identifican efectos causales.

[Brechas e intervalos](results/cuantiles.csv) · [Coeficientes](results/coeficientes_cuantiles.csv) · [Wald](results/wald_cuantiles.csv) · [Cambios al incluir horas](results/horas_cuantiles.csv)
