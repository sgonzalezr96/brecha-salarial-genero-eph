# Video 3 · Regresión lineal aplicada a la EPH

[Diapositivas para descargar y abrir en el navegador](video3.html) · [Todos los coeficientes](results/coeficientes.csv) · [Pruebas conjuntas](results/wald.csv)

## Hipótesis de investigación

- **H1.** Existe una brecha de ingreso mensual entre mujeres y varones asalariados. M1 estima la brecha sin controles.
- **H2.** La brecha varía entre el primer cuartil, la mediana y el tercer cuartil. El video 5 aborda esta comparación. Para probar diferencias entre cuantiles hay que contrastarlas directamente.
- **H3.** La brecha cambia al incorporar las horas semanales. Comparamos M2 con M4 y M3 con M5. Los cambios son descriptivos. El p-valor de horas contrasta su propio coeficiente.

## 0:00–0:25 · La brecha salarial en la EPH

**¿Hay brecha salarial y qué cambia al incluir las horas?**

11.191 personas asalariadas de 18 a 64 años en los cinco modelos.

Símbolo|Significado
---|---
Y|Logaritmo natural del ingreso mensual de la ocupación principal
M|1 para mujeres y 0 para varones según el sexo registrado
H|Horas trabajadas en esa ocupación durante la semana de referencia

**Brecha entre medias geométricas = 100 × (1 − exp(β de mujer))**

Vamos a aplicar la regresión lineal a la Encuesta Permanente de Hogares. Queremos saber cuánto cambia la brecha salarial cuando tenemos en cuenta la jornada. Usamos las mismas once mil ciento noventa y una personas en cinco regresiones ponderadas. La respuesta es el logaritmo del ingreso mensual.

## 0:25–1:05 · M1 · La brecha sin controles

**Ŷ = 13,8652 − 0,3612 M**

H₀: β de mujer = 0     ·     H₁: β de mujer ≠ 0     ·     α = 0,05

Término|Coeficiente|Error HC3|z|Valor p
---|---|---|---|---
Constante|13,8652|0,0154|901,36|< 0,001
Mujer|−0,3612|0,0265|−13,62|3,12 × 10⁻⁴²

**Rechazamos H₀. La brecha estimada es del 30,3 %.**

Empecemos como en clase, reemplazando valores. Para los varones, M vale cero y queda 13,8652. Para las mujeres, M vale uno y obtenemos 13,504. La diferencia es menos 0,3612. ¿Es significativa? La hipótesis nula dice que el coeficiente es cero. Dividimos el coeficiente por su error estándar y obtenemos un estadístico z de menos 13,62. El valor p es menor que 0,05, así que rechazamos la hipótesis nula. Al transformar el coeficiente obtenemos una brecha del 30,3 por ciento entre medias geométricas.

## 1:05–1:45 · M2 · Edad, educación y región

**Ŷ = 14,0402 − 0,4807 M + 0,00811 A − 0,000722 A² + E + R**

A = edad − 40. A los 40 años, A y A² valen 0. E y R representan educación y región.

Término|Coeficiente|Error HC3|z|Valor p
---|---|---|---|---
Mujer|−0,4807|0,0250|−19,25|1,45 × 10⁻⁸²
Edad centrada|0,00811|0,00106|7,67|< 0,001
Edad centrada²|−0,000722|0,000087|−8,29|< 0,001
Superior completa|0,4481|0,0327|13,70|< 0,001

**Rechazamos H₀ para mujer. La brecha sube al 38,2 %.**

Elegimos 40 años como referencia porque está dentro de la muestra. A esa edad, los dos términos de edad valen cero. Así interpretamos la constante a los 40 años para el grupo de referencia. Centrar la edad no cambia la brecha ni las predicciones. Al incluir edad, educación y región, la brecha sube al 38,2 por ciento y sigue siendo significativa. ¿Cómo evaluamos los seis coeficientes de educación juntos?

## 1:45–2:30 · M2 · El test de Wald para educación

**Siete niveles educativos, seis coeficientes**

H₀: los seis coeficientes son cero.   H₁: al menos uno es distinto de cero.

Bloque en M2|Wald χ²|Grados de libertad|Valor p
---|---|---|---
Educación|509,81|6|6,48 × 10⁻¹⁰⁷
Región|626,63|5|< 0,001
Edad y edad²|136,14|2|< 0,001

**Rechazamos H₀. Al menos un nivel difiere de secundaria completa.**

Secundaria completa es nuestra referencia. Para cada uno de los otros seis niveles tenemos un indicador y un coeficiente. La prueba individual compara un nivel con la referencia. El test de Wald evalúa los seis coeficientes juntos, teniendo en cuenta cómo varían sus estimaciones entre sí. Bajo la hipótesis nula, el estadístico se aproxima a una distribución chi cuadrado con seis grados de libertad. Obtenemos 509,81 y un valor p mucho menor que 0,05. Rechazamos la hipótesis nula. Esto no implica que todos los niveles difieran entre sí.

## 2:30–3:10 · M3 · Actividad y formalidad laboral

**Ŷ = 14,1339 − 0,1814 M + C + B − 0,5496 I**

C reúne los controles de M2. B incluye las ramas de actividad. I vale 1 para empleo informal.

Prueba|Estimación o Wald|Valor p|Decisión al 5 %
---|---|---|---
Mujer|β = −0,1814|1,05 × 10⁻¹³|Rechazamos H₀
Informal frente a formal|β = −0,5496|< 0,001|Rechazamos H₀
Actividad en conjunto|χ²(15) = 520,79|< 0,001|Rechazamos H₀

**La brecha baja al 16,6 %. Al menos una rama difiere de comercio.**

Al segundo modelo le agregamos la actividad económica y la formalidad. Reestimamos todos los coeficientes. Para informalidad, la hipótesis nula plantea que no hay diferencia frente a un empleo formal. La rechazamos. Para actividad, la hipótesis nula dice que los quince coeficientes son cero. El test de Wald también permite rechazarla. Al comparar personas con estas características en común, el coeficiente de mujer sigue siendo significativo y la brecha estimada baja del 38,2 al 16,6 por ciento.

## 3:10–3:45 · M4 · Las horas trabajadas

**Ŷ = 13,0471 − 0,2562 M + C + 0,02319 H**

H₀: β de horas = 0     ·     H₁: β de horas ≠ 0     ·     α = 0,05

Término|Coeficiente|Error HC3|z|Valor p
---|---|---|---|---
Mujer|−0,2562|0,0232|−11,06|2,06 × 10⁻²⁸
Horas semanales|0,02319|0,00101|23,06|1,24 × 10⁻¹¹⁷

**Rechazamos H₀. La brecha pasa del 38,2 % en M2 al 22,6 % en M4.**

Para estudiar las horas por separado volvemos a M2. Mantenemos edad, educación y región y sumamos las horas semanales. El coeficiente de horas es positivo y su valor p es menor que 0,05. Rechazamos la hipótesis de que sea cero. Una hora semanal adicional se asocia con un ingreso mensual aproximadamente 2,35 por ciento mayor. La brecha se reduce en 15,6 puntos porcentuales respecto de M2.

## 3:45–4:30 · M5 · Todos los controles

**Ŷ = 13,3916 − 0,1039 M + C + B − 0,4610 I + 0,01658 H**

H₀ individual: β = 0. En el Wald de actividad, H₀ exige que los 15 coeficientes sean cero.

Prueba|Estimación o Wald|Valor p|Decisión al 5 %
---|---|---|---
Mujer|β = −0,1039|7,27 × 10⁻⁶|Rechazamos H₀
Horas semanales|β = 0,01658|< 0,001|Rechazamos H₀
Administración vs. comercio|β = −0,0012|0,975|No rechazamos H₀
Actividad en conjunto|χ²(15) = 275,09|< 0,001|Rechazamos H₀

**La brecha ajustada es del 9,9 % y sigue siendo significativa.**

El quinto modelo reúne todos los controles. Fíjense en las últimas dos filas. Para administración pública frente a comercio el valor p es 0,975. No rechazamos la hipótesis de que esa diferencia sea cero. ¿Significa que podemos eliminar actividad? Para contestar miramos el Wald conjunto. El valor p es menor que 0,001. Hay evidencia de diferencias entre ramas aunque esa comparación particular no sea significativa. Para mujer también rechazamos la hipótesis nula. La brecha estimada es del 9,9 por ciento.

## 4:30–5:00 · La jornada y la brecha salarial

**Al sumar horas, la brecha baja en ambos casos**

Cada comparación mantiene los demás controles y las mismas personas.

Controles previos|Sin horas|Con horas|Reducción
---|---|---|---
Edad, educación y región|M2 · 38,2 %|M4 · 22,6 %|15,6 puntos
Los anteriores más actividad y formalidad|M3 · 16,6 %|M5 · 9,9 %|6,7 puntos

**¿Qué tan bien se ajusta cada modelo a los datos?**

Para aislar el cambio asociado a la jornada, comparamos modelos que mantienen los demás controles. Al pasar de M2 a M4, la brecha estimada baja 15,6 puntos porcentuales. De M3 a M5, baja 6,7 puntos. Estas diferencias describen asociaciones. Ahora veamos cómo se ajusta cada modelo a los datos.

## 5:00–5:45 · Brecha salarial y ajuste de los cinco modelos

El R² ajustado mide el ajuste del modelo sobre ln(P21) y tiene en cuenta la cantidad de parámetros.

Modelo|Variables incluidas|Brecha|R² ajustado
---|---|---|---
M1|Sexo|30,3 %|0,053
M2|M1 + edad, edad², educación y región|38,2 %|0,255
M3|M2 + actividad y formalidad|16,6 %|0,472
M4|M2 + horas semanales|22,6 %|0,424
M5|M3 + horas semanales|9,9 %|0,543

**M5 alcanza el mayor R² ajustado (0,543). La brecha estimada es del 9,9 %.**

Las dos últimas columnas responden preguntas distintas. La brecha compara los ingresos de mujeres y varones. El erre cuadrado ajustado indica qué proporción de la variación del logaritmo del ingreso recoge el modelo, teniendo en cuenta cuántos parámetros estimamos. En M5, el 54,3 por ciento se refiere a esa variación. La brecha estimada es del 9,9 por ciento. La inferencia es aproximada porque los errores robustos no captan todo el diseño de la encuesta. ¿Cómo cambia la brecha en distintos niveles de ingreso? Para estudiarlo, pasamos a la regresión cuantílica.

## Apoyo para la exposición

Cada modelo reestima todos sus parámetros. E, R y B representan las sumas de los indicadores de educación, región y actividad multiplicados por sus coeficientes. C agrupa edad centrada, su cuadrado, E y R. Para el contraste individual bilateral usamos z = estimación / error estándar HC3. Para un bloque probamos que todos sus coeficientes valen cero frente a que al menos uno difiere de cero. Rechazamos si p < 0,05. Los siguientes resultados completan las ecuaciones de las diapositivas.

Modelo|Término|Coeficiente|Error HC3|z|p
---|---|---:|---:|---:|---:
M1|constante|13,865|0,015383|901,36|< 0,001
M1|mujer|-0,36125|0,026527|-13,618|< 0,001
M2|constante|14,040|0,028786|487,74|< 0,001
M2|mujer|-0,48074|0,024975|-19,249|< 0,001
M2|edad|0,0081060|0,0010568|7,6704|< 0,001
M2|edad2|-0,00072155|0,000086988|-8,2948|< 0,001
M2|educacion_1|-0,59796|0,13053|-4,5810|< 0,001
M2|educacion_2|-0,37365|0,044995|-8,3042|< 0,001
M2|educacion_3|-0,28476|0,035916|-7,9284|< 0,001
M2|educacion_5|0,12426|0,035388|3,5115|< 0,001
M2|educacion_6|0,44807|0,032696|13,704|< 0,001
M2|educacion_7|-0,71909|0,38137|-1,8855|0,059357
M2|region_40|-0,31477|0,024553|-12,820|< 0,001
M2|region_41|-0,36870|0,029831|-12,359|< 0,001
M2|region_42|-0,29566|0,033121|-8,9269|< 0,001
M2|region_43|-0,096950|0,025412|-3,8151|< 0,001
M2|region_44|0,23746|0,030787|7,7131|< 0,001
M3|constante|14,134|0,035242|401,05|< 0,001
M3|mujer|-0,18137|0,024397|-7,4341|< 0,001
M3|edad|0,0065363|0,00097278|6,7192|< 0,001
M3|edad2|-0,00039383|0,000080094|-4,9171|< 0,001
M3|educacion_1|-0,31465|0,10711|-2,9376|0,0033081
M3|educacion_2|-0,18772|0,037877|-4,9561|< 0,001
M3|educacion_3|-0,11590|0,032049|-3,6165|< 0,001
M3|educacion_5|0,059728|0,031475|1,8977|0,057741
M3|educacion_6|0,35471|0,031642|11,210|< 0,001
M3|educacion_7|-0,42360|0,23484|-1,8038|0,071266
M3|region_40|-0,24298|0,022099|-10,995|< 0,001
M3|region_41|-0,27572|0,026187|-10,529|< 0,001
M3|region_42|-0,21864|0,028969|-7,5474|< 0,001
M3|region_43|-0,076532|0,021692|-3,5281|< 0,001
M3|region_44|0,16353|0,025339|6,4536|< 0,001
M3|actividad_administracion|-0,082291|0,041034|-2,0054|0,044917
M3|actividad_construccion|0,080909|0,042544|1,9018|0,057200
M3|actividad_educacion|-0,41906|0,045771|-9,1555|< 0,001
M3|actividad_finanzas_inmuebles|0,21857|0,075286|2,9032|0,0036942
M3|actividad_hogares|-0,78479|0,053180|-14,757|< 0,001
M3|actividad_hoteleria|-0,090318|0,049198|-1,8358|0,066385
M3|actividad_industria|0,098005|0,036091|2,7155|0,0066178
M3|actividad_informacion|0,25194|0,069655|3,6170|< 0,001
M3|actividad_otra_o_sin_clasificar|0,042689|0,15162|0,28155|0,77829
M3|actividad_otros_servicios|-0,19299|0,073449|-2,6276|0,0085990
M3|actividad_primaria|0,49600|0,063362|7,8280|< 0,001
M3|actividad_profesionales_apoyo|-0,0039703|0,046938|-0,084586|0,93259
M3|actividad_salud|-0,14167|0,046100|-3,0732|0,0021180
M3|actividad_servicios_publicos|0,069989|0,085863|0,81512|0,41500
M3|actividad_transporte|0,16044|0,050187|3,1969|0,0013891
M3|informal|-0,54959|0,027284|-20,143|< 0,001
M4|constante|13,047|0,053356|244,53|< 0,001
M4|mujer|-0,25616|0,023170|-11,056|< 0,001
M4|edad|0,0094176|0,00093913|10,028|< 0,001
M4|edad2|-0,00058681|0,000076478|-7,6730|< 0,001
M4|educacion_1|-0,48102|0,11435|-4,2067|< 0,001
M4|educacion_2|-0,33696|0,038549|-8,7410|< 0,001
M4|educacion_3|-0,25099|0,031911|-7,8653|< 0,001
M4|educacion_5|0,17031|0,032459|5,2470|< 0,001
M4|educacion_6|0,49347|0,029231|16,882|< 0,001
M4|educacion_7|-0,63924|0,35367|-1,8074|0,070696
M4|region_40|-0,29015|0,022187|-13,077|< 0,001
M4|region_41|-0,37207|0,026692|-13,939|< 0,001
M4|region_42|-0,26751|0,028841|-9,2752|< 0,001
M4|region_43|-0,081751|0,022618|-3,6145|< 0,001
M4|region_44|0,18292|0,025474|7,1807|< 0,001
M4|horas|0,023188|0,0010056|23,057|< 0,001
M5|constante|13,392|0,054041|247,81|< 0,001
M5|mujer|-0,10386|0,023155|-4,4856|< 0,001
M5|edad|0,0069801|0,00091579|7,6220|< 0,001
M5|edad2|-0,00035840|0,000073247|-4,8931|< 0,001
M5|educacion_1|-0,29686|0,098153|-3,0245|0,0024909
M5|educacion_2|-0,20605|0,035327|-5,8327|< 0,001
M5|educacion_3|-0,12307|0,029779|-4,1327|< 0,001
M5|educacion_5|0,094306|0,029873|3,1569|0,0015944
M5|educacion_6|0,37507|0,030237|12,404|< 0,001
M5|educacion_7|-0,44600|0,21987|-2,0285|0,042507
M5|region_40|-0,24159|0,020592|-11,732|< 0,001
M5|region_41|-0,30180|0,024461|-12,338|< 0,001
M5|region_42|-0,21720|0,026470|-8,2053|< 0,001
M5|region_43|-0,070410|0,020373|-3,4561|< 0,001
M5|region_44|0,12751|0,022893|5,5699|< 0,001
M5|actividad_administracion|-0,0012305|0,038499|-0,031963|0,97450
M5|actividad_construccion|0,11130|0,039834|2,7942|0,0052026
M5|actividad_educacion|-0,19631|0,041771|-4,6998|< 0,001
M5|actividad_finanzas_inmuebles|0,25445|0,070866|3,5906|< 0,001
M5|actividad_hogares|-0,51398|0,049732|-10,335|< 0,001
M5|actividad_hoteleria|-0,094275|0,044537|-2,1168|0,034277
M5|actividad_industria|0,096849|0,035992|2,6908|0,0071276
M5|actividad_informacion|0,31274|0,067656|4,6225|< 0,001
M5|actividad_otra_o_sin_clasificar|0,063150|0,16866|0,37442|0,70809
M5|actividad_otros_servicios|-0,12320|0,069485|-1,7731|0,076218
M5|actividad_primaria|0,41540|0,069805|5,9508|< 0,001
M5|actividad_profesionales_apoyo|0,026275|0,043415|0,60521|0,54504
M5|actividad_salud|-0,10688|0,043273|-2,4700|0,013513
M5|actividad_servicios_publicos|0,085849|0,086950|0,98734|0,32348
M5|actividad_transporte|0,098940|0,047498|2,0831|0,037246
M5|informal|-0,46104|0,025080|-18,383|< 0,001
M5|horas|0,016580|0,00090841|18,252|< 0,001
