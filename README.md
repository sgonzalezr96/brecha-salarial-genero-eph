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

Comparar cocientes horarios cambia la variable y la muestra. Para evaluar H3 posteriormente conviene comparar modelos de ingreso mensual con y sin horas sobre las mismas personas y medir por separado el cambio de muestra. Aquí no se ajustaron modelos ni se estimó incertidumbre del diseño complejo. La EPH cubre aglomerados urbanos. La selección por empleo asalariado e ingreso declarado, la no respuesta y las diferencias de composición limitan la generalización y la interpretación causal. CH04 no releva toda la diversidad de identidades de género.

