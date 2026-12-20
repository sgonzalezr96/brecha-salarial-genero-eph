# Brecha salarial y jornada · EPH 2T 2026

Trabajo práctico de Estadística, Maestría en Ciencia de Datos, UBA. ¿Cómo cambia la brecha salarial mensual a lo largo de la distribución y qué relación guarda con las horas trabajadas?

Fuente: Instituto Nacional de Estadística y Censos (INDEC). [Catálogo](https://www.indec.gob.ar/Institucional/Indec/BasesDeDatos) · [Microdatos TXT](https://www.indec.gob.ar/ftp/cuadros/menusuperior/eph/EPH_usu_2_Trim_2026_txt.zip) · [Diseño de registros](https://www.indec.gob.ar/ftp/cuadros/menusuperior/eph/EPH_registro_2T2026.pdf).

## Reproducción

Desde la raíz del proyecto, con Python 3.12 en un entorno virtual activado, ejecutar en orden

```sh
python -m pip install -r requirements.txt
python ejecutar.py
```

También se pueden abrir los cinco notebooks en Jupyter y ejecutar todas las celdas en orden. El primero recupera los originales si faltan en data/raw, muestra sus huellas SHA-256, valida período y claves y crea data/processed/muestra.csv. El segundo regenera descriptivos, brechas p1–p99 y gráficos en results. Los CSV usan coma como separador y punto decimal. La primera ejecución requiere conexión al INDEC si los insumos no están en data/raw.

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

Comparar cocientes horarios cambia la variable y la muestra. Para evaluar H3 posteriormente conviene comparar modelos de ingreso mensual con y sin horas sobre las mismas personas y medir por separado el cambio de muestra. En la etapa exploratoria no se ajustaron modelos ni se estimó incertidumbre del diseño complejo. La EPH cubre aglomerados urbanos. La selección por empleo asalariado e ingreso declarado, la no respuesta y las diferencias de composición limitan la generalización y la interpretación causal. CH04 no releva toda la diversidad de identidades de género.


## Segunda etapa · Modelos ponderados

El ejecutor procesa 01 a 05 en procesos independientes. Para reproducir desde una copia limpia se necesita internet en 01. Los notebooks 03 y 04 usan modelos.py y graficos.py. Las tablas lineal.csv y cuantilica.csv incluyen el coeficiente de Mujer, la brecha porcentual, n y diagnósticos. comparacion_mensual.csv y comparacion_horario.csv muestran M3 menos M2 en puntos porcentuales. Las seis figuras PNG son de 1920 × 1080.

### Muestra y codificación

M1 inicial usa 11.397 personas para log(P21) y 11.191 para log(salario por hora). M1 a M4 usan las mismas 11.166 personas en ambos ejercicios. Se excluyen sucesivamente 206 sin horas útiles, 18 con actividad 9999 y siete con códigos 0035 o 0045 que no se pudieron asignar de forma inequívoca a una división. No se interpretan como sector primario. Ver results/muestra_modelos.csv y results/soporte.csv.

- M1 incluye constante y Mujer (CH04 = 2, referencia varón).
- M2 suma edad en décadas centrada en 40 y su cuadrado, NIVEL_ED (referencia 4, secundaria completa) y REGION (1, Gran Buenos Aires). Los diez casos sin instrucción en la base mensual se agrupan con primaria incompleta. Se admiten niveles 1–7 y regiones 1, 40–44.
- M3 agrega horas semanales en decenas, en forma lineal.
- M4 suma EMPLEO (1 formal de referencia, 2 informal) y rama (4 comercio de referencia). Son indicadores, sin imponer un orden a las categorías.

Agrupación propia según las dos primeras cifras de PP04B_COD con cuatro dígitos, basada en [CAES Mercosur](https://sitioanterior.indec.gob.ar/ftp/cuadros/menusuperior/clasificadores/notas_explicativas_caes_v2018.pdf). Se combinan actividades para reducir celdas escasas.

| Grupo | Divisiones | Actividad |
|---|---|---|
|1|01–09|Primarias y extracción|
|2|10–39|Industria y suministros|
|3|40|Construcción|
|4|41–48|Comercio y reparación|
|5|49–53|Transporte y almacenamiento|
|6|54–56|Alojamiento y comidas|
|7|57–82|Información, finanzas y servicios empresariales|
|8|83–84|Administración pública y defensa|
|9|85–88|Educación, salud y asistencia|
|10|89–96 y 9900|Otros servicios y organismos extraterritoriales|
|11|97–98|Hogares empleadores y actividades de hogares|

9900 solo tiene dos mujeres. Aun agrupando, hay 29 varones en hogares, 38 mujeres en primarias y 46 en construcción. Todas las matrices tienen rango completo. El número de condición del diseño ponderado llega a 44,23 en M4. Este diagnóstico depende de las unidades y no descarta asociaciones fuertes entre controles.

### Estimación e interpretación

PONDIIO se divide por su media, sin alterar el óptimo. El modelo lineal minimiza residuos cuadrados ponderados del logaritmo. HiGHS resuelve por simplex el dual cuantílico sin penalización, maximizando y′u sujeto a X′u = 0 y (τ−1)w ≤ u ≤ τw. Los 70 ajustes cuantílicos alcanzaron el óptimo y se verificó la pérdida primal contra el objetivo dual. M1 coincide con los cuantiles empíricos ponderados. Los empates pueden permitir soluciones múltiples.

La brecha es 100 × (1 − exp(β Mujer)). El modelo lineal compara medias geométricas y los cuantílicos ajustados comparan cuantiles condicionales bajo un efecto común por sexo para cada τ. No se sigue a las mismas personas a través de los percentiles.

| Ingreso mensual · brecha en % | M1 | M2 | M3 | M4 |
|---|---:|---:|---:|---:|
|Lineal|30,44|38,28|22,64|10,03|
|P10|50,00|50,76|23,83|13,48|
|P25|40,00|42,74|22,20|8,31|
|P50|27,27|35,52|22,68|11,87|
|P75|13,33|29,04|22,49|9,53|
|P90|0,00|26,57|22,26|7,74|
|P95|16,67|22,85|18,15|5,55|
|P99 complementario|20,00|27,18|20,80|10,81|

![Brechas mensuales](results/modelos_mensual.png)

La brecha aumenta de M1 a M2 en los cuantiles mensuales estudiados. Al incluir horas cae más en P10 (26,92 puntos) que en P95 (4,71). La diferencia P10 menos P50 pasa de 22,73 puntos en M1 a 1,61 en M4. El patrón compatible con piso pegajoso se atenúa considerablemente. El salto de P90 a P95 de M1 no persiste con controles. En M4, P99 supera P95 pero sigue por debajo de P50. El perfil no ofrece evidencia descriptiva uniforme de techo de cristal.

En results/colas.csv se informa el soporte por encima del cuantil ajustado. En M4 mensual, de P95 a P99 los casos estrictamente superiores bajan de 283 a 48 varones y de 223 a 46 mujeres. Sus tamaños efectivos de Kish caen de 90 a 19 y de 74 a 23. En P99 una observación concentra hasta 14,2 % del peso superior masculino y 11,2 % del femenino. Los empates y la concentración de pesos aconsejan no extrapolar el rebote. Estas medidas no son errores estándar.

En el complemento horario, la brecha lineal pasa de 10,77 % a 19,88 % entre M2 y M3 y la mediana de 11,99 % a 21,80 %. La división por horas ya incorpora la jornada en la respuesta y el control lineal no equivale a restar log(horas). P99 horario en M4 alcanza 19,52 % frente a 8,64 % en P95. Una semana poco representativa afecta especialmente este indicador. No atribuimos los cambios a mecanismos causales o domésticos. La sección siguiente incorpora inferencia aproximada. Queda pendiente el bootstrap.

## Inferencia sobre log(P21)

05_inferencia.ipynb ejecuta inferencia.py. Los CSV results/inferencia_coeficientes.csv, inferencia_wald.csv e inferencia_contrastes.csv contienen respectivamente coeficientes con EE e IC puntuales, Wald por bloque y pruebas de H1–H3. Las p muy pequeñas pueden redondearse a cero por precisión numérica.

Covarianza sándwich por CODUSU (8.061 viviendas) con pesos fijos. En cuantiles usamos puntajes duales y núcleo gaussiano para la derivada, con ancho 1,06 × min(desvío, RIC/1,349) × viviendas^(-1/5). La columna ancho es un multiplicador para sensibilidad. Ver [Parente y Santos Silva](https://doi.org/10.1515/jem-2014-0011). Es una aproximación que no incorpora todas las etapas ni estratos del diseño. Los montos redondeados afectan especialmente a M1.

H1 en M4 da p ajustada menor a 0,05 de P10 a P75. H2 rechaza igualdad de los seis coeficientes de Mujer en M1 y M2, pero no en M3 ni M4. H3 compara las brechas transformadas usando la covarianza entre modelos. La reducción resulta significativa en los seis cuantiles principales. Holm se aplica por familia de hipótesis. Lineal y P99 se presentan por separado. No se infiere causalidad.
