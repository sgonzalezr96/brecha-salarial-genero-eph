# Video 5 · Regresión cuantílica aplicada a la EPH y conclusiones

[Análisis reproducible](04_regresion_cuantilica.ipynb) · [Gráfico de los cinco modelos](results/cuantiles.png) · [Diapositivas HTML](video5.html)

## 0:00–0:30 · La brecha salarial a lo largo de la distribución

**¿Dónde es mayor la diferencia de ingresos?**

Estimamos siete cuantiles para cada uno de los cinco modelos del video 3.

Diseño|Regresión cuantílica ponderada
---|---
Muestra|11.191 personas asalariadas de 18 a 64 años
Respuesta|Logaritmo natural del ingreso mensual de la ocupación principal
Análisis principal|P10, P25, P50, P75, P90 y P95
Exploración|P99, el extremo superior de la distribución

**Cada una de las 35 regresiones usa la muestra completa.**

En el video tres, el modelo completo estimó una brecha del 9,9 por ciento entre medias geométricas. ¿Ese promedio refleja lo que pasa tanto en los ingresos bajos como en los altos? Para averiguarlo, aplicamos la regresión cuantílica a la EPH. Mantenemos el ponderador PONDIIO y usamos las mismas personas en los treinta y cinco ajustes.

## 0:30–1:05 · M1 · La brecha sin controles

**Qτ[ln(P21) | M] = ατ + βτ M**

M vale 1 para mujeres y 0 para varones. La brecha porcentual es 100 × (1 − exp(βτ)).

Percentil|Varones|Mujeres|Brecha
---|---|---|---
P25|$800.000|$480.000|40,0 %
P50|$1.100.000|$800.000|27,3 %
P90|$2.000.000|$2.000.000|0,0 %
P95|$3.000.000|$2.500.000|16,7 %

**El empate en P90 no se mantiene en P95.**

Empecemos con el modelo que incluye solo el sexo registrado. En el primer cuartil, el ingreso de las mujeres es de cuatrocientos ochenta mil pesos y el de los varones, ochocientos mil. La brecha es del cuarenta por ciento. Ahora miren el percentil noventa. Los dos grupos llegan a dos millones de pesos. Si termináramos ahí, nos perderíamos algo importante. Apenas cinco percentiles más arriba vuelve a aparecer una diferencia.

## 1:05–1:45 · La brecha estimada en los cinco modelos

**M2 incluye edad, edad², educación y región.**

M3 suma actividad y formalidad a M2. M4 suma horas a M2 y M5 suma horas a M3. Brechas en %.

Percentil|M1|M2|M3|M4|M5
---|---|---|---|---|---
P10|50,00|50,61|21,04|23,47|13,67
P25|40,00|42,42|15,99|21,97|8,17
P50|27,27|35,50|14,89|22,70|11,03
P75|13,33|28,98|17,03|22,49|9,76
P90|0,00|27,20|9,21|22,34|7,56
P95|16,67|23,66|5,38|18,21|4,33
P99*|20,00|27,18|14,84|20,80|12,88

**En P10, la brecha baja del 50,61 % al 23,47 % de M2 a M4.**

Cada fila muestra un percentil y cada columna, un modelo. Sigamos la primera fila. Sin controles, la brecha es del cincuenta por ciento. Al tener en cuenta la edad, la educación y la región cambia poco. Para ver qué pasa con la jornada, saltemos de M2 a M4. La brecha cae a menos de la mitad. Si además incorporamos la actividad económica y la formalidad, llegamos a una brecha cercana al catorce por ciento en el modelo completo.

## 1:45–2:20 · H1 · ¿En qué percentiles hay brecha?

**M5 compara personas con los mismos controles**

Para cada percentil contrastamos H₀: βτ = 0 frente a H₁: βτ ≠ 0 al 5 %.

Percentil|β de mujer|Brecha|IC del 95 %|Valor p
---|---|---|---|---
P10|-0,1470|13,67 %|7,42 a 19,50 %|< 0,001
P25|-0,0853|8,17 %|3,94 a 12,22 %|< 0,001
P50|-0,1169|11,03 %|6,77 a 15,10 %|< 0,001
P75|-0,1027|9,76 %|5,18 a 14,11 %|< 0,001
P90|-0,0786|7,56 %|-1,40 a 15,73 %|0,096
P95|-0,0442|4,33 %|-4,84 a 12,69 %|0,343
P99*|-0,1378|12,88 %|-0,13 a 24,19 %|0,052

**En P10, P25, P50 y P75 rechazamos la hipótesis de brecha cero.**

Miremos ahora el coeficiente de mujer dentro de cada percentil. En la mediana, el coeficiente de menos 0,117 equivale a una brecha del once por ciento. Su intervalo de confianza queda por encima de cero. Lo mismo ocurre en los percentiles diez, veinticinco y setenta y cinco. En los tres percentiles superiores los intervalos incluyen el cero. Eso significa que hay más incertidumbre sobre esas brechas.

## 2:20–3:00 · H2 · ¿La brecha varía entre percentiles?

**El test de Wald compara seis coeficientes**

H₀ plantea que los seis coeficientes de mujer son iguales. H₁ plantea que al menos uno difiere.

Modelo|Wald χ² (5 gl)|Valor p|Decisión al 5 %
---|---|---|---
M1|64,42|< 0,001|Rechazamos H₀
M2|41,73|< 0,001|Rechazamos H₀
M3|15,38|0,009|Rechazamos H₀
M4|2,27|0,810|No rechazamos H₀
M5|6,22|0,286|No rechazamos H₀

**En M5 no rechazamos la igualdad de las seis brechas.**

Que haya brecha en un percentil es una pregunta. Que cambie entre percentiles es otra. Con el test de Wald comparamos los seis coeficientes principales dentro de cada modelo. Para medir su incertidumbre, remuestreamos viviendas ciento noventa y nueve veces. En los tres primeros modelos rechazamos la igualdad. En los dos que incluyen horas, el valor p supera el cinco por ciento. No tenemos evidencia suficiente para afirmar que la brecha varía, aunque tampoco demostramos que sea constante.

## 3:00–3:40 · H3 · ¿Cuánto cambia la brecha con las horas?

**Seis de las doce reducciones son significativas**

Restamos la brecha con horas de la brecha sin horas. La diferencia se mide en puntos porcentuales.

Comparación|P10|P25|P50|P75|P90|P95
---|---|---|---|---|---|---
M2 a M4|27,14†|20,45†|12,80†|6,48†|4,86|5,45
M3 a M5|7,36|7,82†|3,86|7,27†|1,65|1,05

**† Reducción significativa al 5 % tras la corrección de Holm.**

Comparamos los modelos con y sin jornada manteniendo los demás controles. Todos los números son positivos, así que las doce brechas estimadas bajan. Para evaluar si la reducción es significativa usamos las mismas viviendas en cada par de modelos. Como hacemos doce pruebas, aplicamos la corrección de Holm para limitar los falsos positivos. Seis reducciones son significativas. La mayor aparece en el percentil diez al pasar de M2 a M4, con una caída de veintisiete puntos porcentuales.

## 3:40–4:20 · ¿Hay indicios de un techo de cristal?

**En M5, la brecha vuelve a subir en P99**

Solo 90 personas superan el P99 estimado por M5. Por eso lo analizamos por separado.

Percentil|Brecha en M1|Brecha en M5|IC del 95 % en M5
---|---|---|---
P90|0,00 %|7,56 %|−1,40 a 15,73 %
P95|16,67 %|4,33 %|−4,84 a 12,69 %
P99*|20,00 %|12,88 %|−0,13 a 24,19 %

**El repunte de P99 es impreciso y no confirma un techo de cristal.**

Volvamos al extremo superior. Sin controles, la brecha pasa de cero en el percentil noventa al veinte por ciento en el noventa y nueve. Pero en el modelo completo primero baja y después repunta. Solo cuarenta y tres varones y cuarenta y siete mujeres quedan por encima del umbral estimado para sus características. El intervalo es amplio e incluye cero. Por eso presentamos el repunte como un resultado exploratorio. No alcanza para confirmar un techo de cristal.

## 4:20–5:00 · Resultados de las tres hipótesis

**H1 · Existencia**  
Con todos los controles, la brecha sigue siendo significativa en la regresión lineal y en P10, P25, P50 y P75 de M5.

**H2 · Variación**  
La brecha varía significativamente entre percentiles en M1, M2 y M3. En M4 y M5 no detectamos diferencias significativas.

**H3 · Jornada**  
Al sumar horas, la brecha estimada baja en las 12 comparaciones principales. Seis reducciones son significativas tras el ajuste de Holm.

**El contraste entre percentiles abarca de P10 a P95. P99 es exploratorio.**

Volvamos a las tres hipótesis. Primero, encontramos una brecha salarial que persiste incluso después de incorporar todos los controles. Segundo, detectamos diferencias entre percentiles en los tres primeros modelos. En los dos que incluyen las horas de trabajo, la evidencia no alcanza para afirmar que la brecha varíe entre percentiles. Tercero, al incorporar la jornada, las brechas estimadas disminuyen en las doce comparaciones principales. Seis reducciones son estadísticamente significativas después del ajuste por comparaciones múltiples.

## 5:00–5:55 · Conclusiones generales

**Regresión lineal**  
La brecha entre medias geométricas pasa del 30,3 % sin controles al 9,9 % con todos los controles.

**Regresión cuantílica**  
Sin controles, la brecha alcanza el 50 % en P10, el 27,3 % en la mediana y el 0 % en P90. En P95 vuelve a subir al 16,7 %.

**La brecha persiste tras el ajuste. Su magnitud y su distribución dependen de las características que comparamos.**

¿Qué aprendimos al combinar los dos métodos? La regresión lineal nos permitió resumir la brecha en una cifra para cada modelo. Pasamos de un treinta a un diez por ciento al considerar las características personales y laborales. La regresión cuantílica mostró algo que ese promedio ocultaba. Sin controles, la brecha es especialmente grande entre quienes menos ganan, un patrón compatible con el suelo pegajoso. En los ingresos más altos, el repunte no alcanza para confirmar un techo de cristal. En conjunto, encontramos desigualdades que persisten incluso al comparar personas con características similares. Los datos de la EPH nos permiten describir esas diferencias, pero no determinar cuánto se debe a discriminación.

P99 es exploratorio. Los intervalos son puntuales. La corrección de Holm se aplica a las doce comparaciones de H3.
