# Video 3 · Regresión lineal aplicada a la EPH

## 0:00–0:35 · La brecha salarial en la EPH

**11.191 personas asalariadas**

Comparamos el ingreso mensual de mujeres y varones de 18 a 64 años en los aglomerados urbanos de la EPH.

¿Cuánto cambia la brecha al tener en cuenta la jornada laboral?

**Guion oral**

En el video anterior vimos cómo funciona la regresión lineal. Ahora vamos a aplicarla a la Encuesta Permanente de Hogares del segundo trimestre de 2026. Queremos saber cómo cambia la diferencia de ingresos entre mujeres y varones cuando tenemos en cuenta las horas trabajadas. Para poder comparar los resultados, usamos siempre las mismas personas, con ingresos positivos y horas válidas en su ocupación principal.

## 0:35–1:15 · El ingreso mensual en el primer modelo

**M1 estima una brecha del 30,3 %**

Usamos el logaritmo del ingreso mensual. El indicador de sexo vale 1 para mujeres y 0 para varones.

Brecha (%) = 100 × (1 − exp(β de mujer))

**Guion oral**

El primer modelo incluye solo el sexo registrado en la encuesta. Ponderamos cada observación con el peso de ingresos de la ocupación principal. El coeficiente de mujer es menos 0,361. Para expresarlo como brecha porcentual usamos la fórmula de la pantalla. Obtenemos un 30,3 por ciento entre medias geométricas. Antes habíamos visto un 22,6 por ciento. ¿Por qué cambia? Antes comparábamos promedios aritméticos y además incluíamos personas sin horas válidas.

## 1:15–2:00 · Dos formas de ampliar el modelo base

**M2 incluye sexo, edad y edad²**

También incluye nivel educativo y región.\nM3 suma a M2 la actividad económica y la formalidad.

M4 suma a M2 las horas semanales.\nM5 reúne todos los controles.

**Guion oral**

En el segundo modelo incorporamos la edad y su cuadrado para permitir que la relación entre edad e ingreso cambie con la edad. Agregamos también educación y región. Desde ahí seguimos dos caminos. En el tercero agregamos la rama de actividad y la formalidad del empleo. En el cuarto volvemos al segundo y sumamos solamente las horas semanales. Así podemos ver qué cambia al incluir la jornada por separado. En el quinto reunimos todas las variables. Veamos ahora cómo leer una variable que tiene más de dos categorías.

## 2:00–2:45 · ¿Por qué educación tiene seis coeficientes?

**7 niveles y 1 referencia**

Tomamos secundaria completa como referencia. Cada uno de los otros seis niveles se compara con ella.

En M5, la media geométrica estimada es un 45,5 % mayor para quienes completaron estudios superiores.

**Guion oral**

Imaginemos tres personas iguales en las demás variables. Una terminó la secundaria, otra dejó la secundaria incompleta y la tercera terminó estudios superiores. Usamos la primera como punto de comparación. Para secundaria incompleta estimamos un ingreso un 11,6 por ciento menor. Para superior completa, un 45,5 por ciento mayor. Las dos comparaciones son con secundaria completa. Como en la encuesta hay siete niveles, necesitamos seis coeficientes. Cambiar la referencia cambia las comparaciones que vemos en la tabla, pero las predicciones siguen siendo las mismas.

## 2:45–3:35 · ¿Qué hipótesis evalúa cada p-valor?

**Administración frente a comercio**

En M5, p = 0,975. Al 5 %, no rechazamos que ambas ramas tengan el mismo ingreso logarítmico medio ajustado.

Para las 16 ramas en conjunto, p < 0,001. Hay evidencia de diferencias entre ramas.

**Guion oral**

Pasemos a la actividad económica. Elegimos comercio como referencia. La hipótesis nula para administración pública dice que su coeficiente es cero. Como el valor p supera 0,05, no rechazamos esa hipótesis. Esto tampoco demuestra que los ingresos sean iguales. ¿Podemos sacar toda la variable actividad? Para responder hacemos una prueba de Wald. Ahora la hipótesis nula dice que los quince coeficientes de actividad son simultáneamente cero. El valor p es menor que 0,001, así que la rechazamos. Al menos una rama difiere de comercio, aunque la comparación que miramos primero no sea significativa.

## 3:35–4:25 · La brecha con y sin horas trabajadas

**M1 estima 30,3 % y M2, 38,2 %**

Al agregar horas a M2, la brecha baja del 38,2 % al 22,6 % en M4.

Con actividad y formalidad, la brecha baja del 16,6 % en M3 al 9,9 % en M5 al sumar las horas.

**Guion oral**

Volvamos al coeficiente de mujer. Es negativo y estadísticamente significativo en los cinco modelos. La brecha aumenta al pasar del primero al segundo. Agregar controles puede ampliar la diferencia estimada. Para estudiar la jornada hacemos dos comparaciones. Primero pasamos del segundo al cuarto. La brecha cae unos 15,6 puntos porcentuales. Después pasamos del tercero al quinto, que ya tienen en cuenta la actividad y la formalidad. Ahí la caída es de 6,7 puntos. En ambos casos la brecha se achica al incorporar las horas, pero la magnitud depende de los otros controles.

## 4:25–5:00 · La brecha en el modelo completo

**9,9 % de brecha ajustada**

El intervalo de confianza aproximado del 95 % va del 5,7 % al 13,9 %.

¿Qué ocurre en el primer cuartil, la mediana y el tercer cuartil?

**Guion oral**

El modelo completo estima una brecha de casi diez por ciento. El intervalo usa errores robustos, aunque no recoge todo el diseño de la encuesta. Esta asociación por sí sola no permite concluir cuánto se debe a discriminación. Podrían intervenir otros factores, como la experiencia laboral. Y nos queda una pregunta. ¿La diferencia es parecida en distintos niveles de ingreso? Para investigarlo, en el próximo video vamos a introducir la regresión cuantílica.
