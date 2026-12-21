# Video 5 · Regresión cuantílica aplicada a la EPH y conclusiones

## 0:00–0:30 · La brecha salarial en tres cuartiles

**¿La brecha cambia según el nivel de ingreso?**

Usamos las mismas 11.191 personas asalariadas y los cinco modelos del video 3.

Cuartil|Posición en la distribución condicional
---|---
Q25|Primer cuartil, percentil 25
Q50|Mediana, percentil 50
Q75|Tercer cuartil, percentil 75

**Cada regresión usa la muestra completa.**

En el video tres vimos que, al incorporar las horas trabajadas, la brecha salarial estimada se achicaba. Ahora retomamos nuestra segunda hipótesis. ¿La diferencia es igual en distintos niveles de ingreso? Estimamos tres cuantiles con las mismas once mil ciento noventa y una personas. Para cada cuartil usamos toda la muestra. Lo que cambia es el punto de la distribución que estimamos.

## 0:30–1:05 · M1 · La brecha sin controles

**Qτ[ln(P21) | M] = ατ + βτ M**

M vale 1 para mujeres y 0 para varones. P21 es el ingreso mensual de la ocupación principal.

Cuartil|Varones|Mujeres|β de mujer|Brecha
---|---|---|---|---
Q25|$800.000|$480.000|−0,5108|40,0 %
Q50|$1.100.000|$800.000|−0,3185|27,3 %
Q75|$1.500.000|$1.300.000|−0,1431|13,3 %

**Brecha = 100 × (1 − exp(β de mujer))**

Como en la regresión lineal, usamos el logaritmo natural del ingreso y el ponderador PONDIIO. Empezamos solo con el sexo registrado. En el primer cuartil observamos ochocientos mil pesos para los varones y cuatrocientos ochenta mil para las mujeres. La diferencia equivale al cuarenta por ciento del ingreso de referencia. Al repetir el cálculo para la mediana y el tercer cuartil, la brecha se reduce al veintisiete y al trece por ciento, respectivamente.

## 1:05–1:40 · M2 y M3 · Los controles laborales

**¿Qué cambia al incluir actividad y formalidad?**

M2 incluye sexo, edad, edad², educación y región. M3 agrega actividad y formalidad.

Modelo|Q25|Q50|Q75
---|---|---|---
M1 · Solo sexo|40,0 %|27,3 %|13,3 %
M2 · Edad, educación y región|42,4 %|35,5 %|29,0 %
M3 · M2 más actividad y formalidad|16,0 %|14,9 %|17,0 %

**En Q25, la brecha pasa del 42,4 % al 16,0 % de M2 a M3.**

En el segundo modelo comparamos personas de la misma edad, nivel educativo y región. La brecha aumenta en los tres cuartiles y sigue siendo mayor en el primero. Cuando incorporamos también la rama de actividad y la formalidad laboral, el resultado cambia. En el primer cuartil pasa del cuarenta y dos al dieciséis por ciento. En el tercero queda cerca del diecisiete. Las estimaciones ahora se parecen mucho más.

## 1:40–2:15 · M4 y M5 · La jornada laboral

**H3 · La brecha al incorporar horas semanales**

M4 suma horas a M2. M5 suma horas a M3 y reúne todos los controles.

Brecha estimada|Q25|Q50|Q75
---|---|---|---
M2 sin horas|42,4 %|35,5 %|29,0 %
M4 con horas|22,0 %|22,7 %|22,5 %
M3 sin horas|16,0 %|14,9 %|17,0 %
M5 con horas|8,2 %|11,0 %|9,8 %

**Al sumar horas, las seis estimaciones de la brecha disminuyen.**

Para estudiar nuestra tercera hipótesis hacemos dos comparaciones. Primero sumamos las horas al segundo modelo y obtenemos el cuarto. Después las agregamos al tercero y obtenemos el quinto. En la mediana, por ejemplo, la brecha pasa del catorce coma nueve al once por ciento en esta segunda comparación. Las seis diferencias van en la misma dirección. Son cambios descriptivos entre modelos, sin una prueba específica de su magnitud.

## 2:15–2:55 · M5 · La brecha en cada cuartil

**Qτ[ln(P21) | M, X] = ατ + βτ M + X′γτ**

X reúne los controles de M5. En cada cuartil probamos H₀: βτ = 0 frente a H₁: βτ ≠ 0.

Cuartil|β de mujer|Brecha|IC del 95 %|Valor p
---|---|---|---|---
Q25|−0,0853|8,2 %|3,9 a 12,2 %|0,00021
Q50|−0,1169|11,0 %|6,8 a 15,1 %|< 0,00001
Q75|−0,1027|9,8 %|5,2 a 14,1 %|0,00005

**Al 5 %, rechazamos la hipótesis de brecha cero en cada cuartil.**

En el modelo completo cada cuartil tiene su propia ecuación. La letra X representa todos los controles y beta mide la diferencia asociada al indicador de mujer. En la mediana, por ejemplo, el coeficiente es menos 0,1169. Aplicando la fórmula de la brecha, obtenemos un once por ciento. Los tres valores p están por debajo del cinco por ciento. Tenemos evidencia de brecha en cada cuartil. Queda una pregunta distinta. ¿Las tres brechas difieren significativamente entre sí?

## 2:55–3:40 · H2 · Diferencias entre cuartiles

**El test de Wald compara los tres coeficientes**

H₀: β₂₅ = β₅₀ = β₇₅. La alternativa plantea que al menos uno difiere.

Modelo|Wald χ²|Grados de libertad|Valor p
---|---|---|---
M1 · Solo sexo|39,56|2|< 0,001
M5 · Todos los controles|2,23|2|0,328

**Rechazamos la igualdad en M1. En M5 no podemos rechazarla.**

El test de Wald compara el coeficiente de mujer del primer cuartil con el de la mediana, y el de la mediana con el del tercer cuartil. Son dos restricciones. Para medir la incertidumbre volvimos a tomar muestras de viviendas y estimamos los tres cuartiles en cada repetición. Sin controles, el valor p es menor que 0,001. Con todos los controles, el valor p es 0,328. Por eso, en el modelo completo no tenemos evidencia suficiente para afirmar que las brechas difieran. Tampoco demostramos que sean iguales.

## 3:40–4:15 · El promedio y la mediana en M5

**¿Cómo se comparan los dos videos?**

Las dos regresiones usan las mismas personas, los mismos controles y el ponderador PONDIIO.

Método|Qué comparamos|Brecha
---|---|---
Lineal sobre ln(P21)|Medias geométricas|9,9 %
Cuantílica en Q50|Medianas|11,0 %

**La regresión cuantílica también estima la brecha en Q25 y Q75.**

Volvamos al resultado del video tres. Con todos los controles, la regresión lineal estimaba una brecha del nueve coma nueve por ciento entre medias geométricas. En la regresión cuantílica, la brecha en la mediana es del once por ciento. Son medidas distintas. La ventaja de mirar los cuartiles es que podemos investigar si la brecha se concentra en algún tramo de la distribución, incluso después de ajustar por las características observadas.

## 4:15–5:00 · Conclusiones de la investigación

**La brecha persiste al ajustar por la jornada**

Los resultados corresponden a personas asalariadas de 18 a 64 años en los aglomerados urbanos de la EPH.

Hipótesis|Resultado
---|---
H1 · Existencia|En M5 hay evidencia de brecha en los tres cuartiles.
H2 · Cuartiles|Detectamos diferencias en M1, pero no en M5.
H3 · Jornada|La brecha estimada baja al sumar las horas en cada cuartil.

**El análisis identifica asociaciones y no permite atribuir causas.**

Para cerrar, volvamos a las tres hipótesis. Primero, encontramos una brecha salarial en los tres cuartiles incluso después de ajustar por las variables observadas. Segundo, sin controles la diferencia es mayor en la parte baja de la distribución. Al incluir todos los controles ya no detectamos diferencias significativas entre cuartiles. Tercero, incorporar la jornada reduce las brechas estimadas. La inferencia es aproximada porque el remuestreo no reproduce todo el diseño de la EPH. Tampoco podemos determinar qué parte de la brecha se debe a discriminación.
