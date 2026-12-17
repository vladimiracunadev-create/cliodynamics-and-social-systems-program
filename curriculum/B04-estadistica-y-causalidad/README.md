| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03 · Matemáticas para sistemas sociales](../B03-matematicas-para-sistemas-sociales/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B05 · Demografía y condiciones materiales →](../B05-demografia-y-condiciones-materiales/README.md) |

# B04 · Estadística y causalidad

> *Qué se puede inferir, con cuánta confianza y bajo qué supuestos*

**10 clases** · [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta que vas a responder varias veces con herramientas cada vez más exigentes: ¿el precio del trigo anticipa los motines por comida? Se trabaja con datos inventados, y el bloque va desde describir una serie hasta preguntarse por causas, duraciones y contagio.
>
> **Piénsalo así.** Es como aprender a sospechar de un remedio casero. Primero notas que te mejoras cuando lo tomas. Después te preguntas si te habrías mejorado igual, si lo tomas solo cuando ya vas de salida, si le funciona a alguien más. Cada pregunta exige un poco más.
>
> **Al terminar vas a poder** distinguir entre coincidir, asociarse, anticipar y causar, y elegir qué evidencia hace falta para cada una.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B04](../../assets/diagramas/bloques/B04.svg)

## 📋 Las 10 clases

| ID | Clase | Evidencia |
|---|---|---|
| C019 | [Estadística descriptiva](C019-estadistica-descriptiva.md) | `METODO` |
| C020 | [Correlación y covarianza](C020-correlacion-y-covarianza.md) | `METODO` |
| C021 | [Regresión lineal y residuos](C021-regresion-lineal-y-residuos.md) | `METODO` |
| C022 | [Probabilidad, inferencia e intervalos](C022-probabilidad-inferencia-e-intervalos.md) | `METODO` |
| C023 | [Panel y efectos fijos](C023-panel-y-efectos-fijos.md) | `METODO` |
| C024 | [Series temporales y validación](C024-series-temporales-y-validacion.md) | `METODO` |
| C077 | [Inferencia bayesiana para datos históricos escasos](C077-inferencia-bayesiana-para-datos-historicos-escasos.md) | `METODO` |
| C078 | [Diseños cuasiexperimentales y experimentos naturales](C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) | `METODO` |
| C079 | [Análisis de supervivencia: cuánto duran Estados y regímenes](C079-analisis-de-supervivencia.md) | `METODO` |
| C080 | [Autocorrelación espacial y el problema de Galton](C080-autocorrelacion-espacial-y-el-problema-de-galton.md) | `METODO` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B04](../../labs/B04.md).

## 📚 Al terminar podrás

1. Distinguir asociación de efecto causal y decir qué falta para pasar de una a otro
2. Leer intervalos frecuentistas y bayesianos sin intercambiarlos
3. Validar un modelo temporal sin fuga de información
4. Reconocer un diseño cuasiexperimental creíble
5. Corregir el exceso de confianza que produce la no independencia

## 🎯 De qué trata este bloque

Tienes dos series. Una es el precio del trigo en los mercados de un reino, año por año, durante un siglo. La otra es el número de motines de subsistencia registrados en esos mismos años. Las dibujas una encima de la otra y suben juntas: donde el pan está caro, hay gente en la calle. Calculas la correlación y sale alta. Ajustas una regresión y el coeficiente es positivo y «significativo». Has tardado diez minutos y tienes, en apariencia, un resultado sobre la historia.

Este bloque consiste en todo lo que hay que preguntarse en el minuto once. ¿Subían ambas series simplemente porque el reino se hacía más grande? ¿Se registraban más motines en los años caros porque las autoridades estaban más atentas en los años caros? ¿Venía el precio antes del motín, o el motín encarecía el precio? ¿Qué significa exactamente ese intervalo alrededor del coeficiente? ¿Desaparece el efecto si comparas cada provincia consigo misma? ¿Te habría servido para anticipar los motines de 1789 usando solo lo que se sabía en 1788? ¿Son cuarenta provincias vecinas cuarenta pruebas, o una prueba contada cuarenta veces?

El lema del bloque es una pregunta en tres partes: qué se puede inferir, con cuánta confianza y bajo qué supuestos. La primera parte distingue entre describir, asociar, predecir y atribuir un efecto, que son cuatro logros distintos y suelen redactarse con los mismos verbos. La segunda se ocupa de la incertidumbre, incluida la que no aparece en ninguna salida de ordenador porque viene de la fuente. La tercera es la que más se olvida: toda inferencia es condicional a algo, y la honestidad de un análisis se mide en buena parte por lo fácil que le resulta al lector encontrar ese algo.

Es uno de los bloques más largos del programa, diez clases, porque es donde más daño se puede hacer. Un error narrativo se discute. Un error estadístico llega envuelto en una autoridad que desalienta la discusión, se cita sin su contexto y puede sostener durante años una afirmación sobre por qué se rebela la gente, sobre qué pueblos son conflictivos o sobre qué instituciones condenan a una región. Y el material histórico es especialmente hostil: hay pocos casos, están conectados entre sí, fueron registrados por partes interesadas, sobrevivieron de manera selectiva y no admiten experimentos.

Eso no significa que las herramientas estándar no sirvan. Sirven, y vas a aprenderlas en su forma estándar. Significa que sus supuestos se rompen de maneras específicas y conocidas, y que puedes aprender el repertorio. Las tendencias comunes rompen la correlación. La autocorrelación rompe los errores estándar. La heterogeneidad entre sociedades rompe la comparación transversal. La dependencia temporal rompe la validación cruzada ingenua. La escasez rompe la estimación sin información previa. La censura rompe los promedios de duración. La difusión entre vecinos rompe la independencia. A cada rotura le corresponde, más o menos, una clase.

La secuencia sube en exigencia. Se describe antes de modelar (C019). Se asocia, y se aprende a desconfiar de la asociación (C020). Se ajusta una recta y se leen sus residuos (C021). Se infiere, con probabilidad e intervalos (C022). Se explota la estructura de panel que aprendiste a construir en B02 (C023). Se valida en el tiempo, que es donde mueren muchos resultados bonitos (C024). Después vienen cuatro respuestas a problemas propios del material: información previa cuando hay pocos datos (C077), experimentos naturales cuando no se puede asignar un tratamiento (C078), análisis de supervivencia cuando lo que importa es cuánto dura algo (C079) y correlación espacial cuando los vecinos se copian (C080).

El hilo que lo cose es la pregunta del trigo, con datos sintéticos. Cada clase la responde un poco mejor, y varias muestran que la respuesta anterior estaba mal. Quiero que esa experiencia te parezca normal. Un análisis competente es en gran parte una sucesión de ocasiones en las que uno mismo se quita la razón antes de que lo haga otro.

Llegas aquí con tres cosas. De B01, la distinción entre explicar y predecir y la idea de evidencia diagnóstica. De B02, la desconfianza hacia la fabricación del dato. De B03, tasas, escalas, matrices y procesos aleatorios. Si alguna de las tres está floja, se va a notar, y vale la pena volver.

## 🧭 De dónde viene el problema

![Ocho episodios, de Tylor en 1888 a la declaración sobre el valor p en 2016, muestran cómo cada dificultad del bloque salió de un método que decía algo absurdo.](../../assets/diagramas/bloques/B04-origen.svg)

Casi todas las dificultades de este bloque fueron descubiertas por alguien que estaba mirando datos sociales o históricos y notó que un método respetable le estaba diciendo algo absurdo.

Una de las objeciones más antiguas es la de la dependencia entre casos. En 1888, el antropólogo Edward Tylor presentó en Londres, y publicó al año siguiente, un estudio comparativo sobre reglas de matrimonio y descendencia en cientos de sociedades, buscando asociaciones estadísticas entre instituciones (Tylor, 1889). En la discusión, Francis Galton le preguntó algo devastador: cómo saber cuántas veces había surgido independientemente cada combinación, si las sociedades toman prestadas costumbres unas de otras o las heredan de un tronco común. Cien sociedades que copiaron una institución de la misma fuente no son cien confirmaciones. Desde entonces eso se llama el problema de Galton, y es una de las amenazas centrales de cualquier base comparativa en cliodinámica.

La dependencia en el tiempo tuvo su propio descubridor incómodo. En 1926, George Udny Yule se preguntó por qué a veces se obtienen correlaciones altísimas entre series temporales que no tienen ninguna relación, y mostró que la respuesta está en la estructura interna de las propias series (Yule, 1926). Medio siglo después, Clive Granger y Paul Newbold lo hicieron ver con simulaciones: regresando entre sí paseos aleatorios independientes se obtienen con gran frecuencia coeficientes aparentemente significativos (Granger y Newbold, 1974). Para alguien que trabaja con siglos de precios y de población, esa es quizá la advertencia individual más importante que existe.

Entretanto, la estadística había desarrollado su aparato de inferencia, con estimación, contrastes e intervalos, pensado en gran parte para experimentos, muestras aleatorias y mediciones repetibles. Su traslado a datos observacionales fue enormemente productivo y produjo también un uso ritual, en el que cruzar un umbral de significación se confunde con haber descubierto algo. La American Statistical Association llegó a publicar una declaración formal para recordar qué es y qué no es un valor p (Wasserstein y Lazar, 2016). En paralelo, John Tukey defendió una tradición complementaria, la del análisis exploratorio: mirar los datos, dibujarlos y dejar que sorprendan antes de someterlos a un modelo (Tukey, 1977).

La historia social aportó la pregunta que da caso al bloque. La relación entre carestía y disturbios parecía casi evidente, hasta que E. P. Thompson escribió contra la que llamó una visión espasmódica de la historia popular: la idea de que la multitud reacciona al hambre como a un estímulo. En los motines ingleses del siglo XVIII, sostuvo, operaba una noción compartida de precio justo y de obligaciones legítimas, una economía moral, de modo que el mismo precio podía producir o no un motín según qué se percibiera que había hecho quién (Thompson, 1971). Es una objeción estadística expresada por un historiador: la función que liga precio y protesta no es constante, y omite variables decisivas.

Por último, el bloque hereda dos tradiciones que nacieron en otros problemas. Del análisis médico y actuarial de la mortalidad viene el estudio de duraciones, cuya herramienta más influyente es el modelo de riesgos proporcionales de David Cox (Cox, 1972). Y de la econometría aplicada de las últimas décadas viene lo que se ha llamado una revolución de la credibilidad: la insistencia en que una afirmación causal debe apoyarse en una fuente de variación que se parezca a un experimento y en supuestos de identificación expuestos a la vista (Angrist y Pischke, 2009). Aplicada a la historia, esa exigencia ha producido algunos de los trabajos más citados e influyentes, y algunas de las disputas más instructivas.

## 🏛️ El caso del bloque

![La misma pregunta sobre el trigo y los motines se vuelve más exigente en cada clase: asociarse, anticipar y producir son tres logros distintos.](../../assets/diagramas/bloques/B04-caso.svg)

*¿Predice el precio del trigo los motines de subsistencia?* La pregunta es clásica, los datos con que la trabajarás son sintéticos y ambas cosas son deliberadas.

Es clásica porque ocupa un lugar central en la historia social europea de la época moderna y en toda teoría que conecte condiciones materiales con conflicto, incluida la estructural-demográfica que estudiarás en B08. Y tiene ya, gracias a Thompson, su objeción fuerte incorporada (Thompson, 1971). Los datos son sintéticos porque queremos saber qué es verdad. Si el proceso que generó las series está escrito en unas líneas de código, puedes comprobar si tu método recuperó el efecto, si inventó uno o si se perdió uno que existía. Con datos reales solo puedes saber si tu método dio un resultado.

Imagina, pues, una provincia inventada y una de sus villas, Trigales. Cada clase construye con ellas el conjunto de datos que necesita: doce años de precios y motines en una villa, seis décadas resumidas, un panel de treinta villas y cuarenta años, veinticuatro villas con y sin camino, ocho mandatos de intendentes, un valle de seis villas. Detrás hay trampas puestas a propósito, del tipo de las que pone la historia: tendencias que empujan a la vez dos series, villas conflictivas por razones permanentes, una década de registro perdido, un camino trazado hacia villas que ya se estaban pacificando, motines que se contagian entre vecinas.

La pregunta evoluciona con las clases. En C019 es qué aspecto tienen estas series, y ya allí descubres que un solo año puede concentrar la mayor parte de los motines. En C020 es si precio y motines se mueven juntos, y si siguen haciéndolo cuando se correlacionan cambios en lugar de niveles. En C021 es cuántos motines adicionales acompañan a un encarecimiento dado, y qué dicen los residuos sobre lo que falta. En C022 es cuánta confianza merece una diferencia entre años caros y corrientes. En C023 es si la relación se sostiene dentro de cada villa, o si venía de comparar villas que eran distintas desde siempre. En C024 es si el precio de otoño ayuda a anticipar los motines mejor que reglas triviales, como anunciar la frecuencia histórica o repetir el último valor. En C077 es qué hacer con una villa de la que solo se conservan tres años de carestía. En C078 es si la apertura de un camino hacia unas villas y no hacia otras permite hablar de efecto. En C079 es cuánto dura en su cargo un intendente y si cae más en los años caros. Y en C080 es cuántas observaciones independientes había en realidad.

Fíjate en que «predice» tiene al menos tres sentidos a lo largo del recorrido: está asociado con, permite anticipar y produce. Una de las cosas que debes poder hacer al final es decir cuál de los tres has establecido. Es perfectamente posible concluir que el precio está asociado con los motines, que ayuda poco a anticiparlos fuera de muestra y que su efecto causal no está identificado con estos datos. Esas tres frases juntas son un resultado excelente.

## 📖 Capítulo por capítulo

### C019 · Estadística descriptiva

![Estadística descriptiva, en un dibujo](../../assets/diagramas/clases/C019.svg)

*[Abrir la clase C019 completa →](C019-estadistica-descriptiva.md)*

La pregunta es qué aspecto tienen los datos antes de que les impongas un modelo.

La idea central es que todo resumen destaca algo y oculta algo, de modo que conviene mirar varios y mirar además el dibujo. La media usa todas las observaciones y por eso se deja arrastrar por las extremas. La mediana resiste. Con cuatro ingresos de 10, 12, 14 y 100, la media es 34 y la mediana es 13: si alguien te dice que el ingreso «típico» era 34, te ha descrito a una persona que no existía en ese pueblo. La desviación estándar te da la dispersión en las unidades originales, los cuantiles te dan la forma y un gráfico te da lo que no sabías que debías preguntar.

El ejemplo que justifica la clase entera es el cuarteto de Anscombe: cuatro conjuntos de datos con prácticamente la misma media, la misma varianza, la misma correlación y la misma recta de regresión, que al dibujarse resultan ser una nube lineal, una curva, una recta rota por un punto y una columna de puntos con un solo caso lejano (Anscombe, 1973). Ningún resumen numérico habitual los distingue. Tus ojos tardan dos segundos.

En el caso del trigo, mirar la serie ya cambia la pregunta. En los doce años ficticios de Trigales hay cuatro motines, tres de ellos en el único año de carestía, y solo dos años tuvieron algún motín. Hablar de «un motín cada tres años» sería aritméticamente defendible y sustantivamente falso, y dos preguntas distintas empiezan a separarse: cuándo hay alguno y cuántos hay cuando los hay. Tukey hizo de este modo de trabajar, mirar, reexpresar, buscar residuos, una disciplina por derecho propio (Tukey, 1977).

Lo que cuesta entender es qué hacer con los valores extremos. La reacción de limpiar es peligrosa, porque en historia el año atípico suele ser el fenómeno. No elimines una observación sin evidencia de que es un error, y cuando dudes, reporta el análisis con ella y sin ella. Cuesta también recordar que en un panel la media global mezcla diferencias entre provincias con diferencias entre años. Resume por unidad y por periodo antes de resumir todo.

La clase recoge de B03 la sospecha hacia los números únicos. Conduce a C020 por el paso natural: has mirado cada variable por separado y ahora quieres saber si dos de ellas se mueven juntas.

### C020 · Correlación y covarianza

![Correlación y covarianza, en un dibujo](../../assets/diagramas/clases/C020.svg)

*[Abrir la clase C020 completa →](C020-correlacion-y-covarianza.md)*

La pregunta es cómo se mide que dos variables varíen juntas, y qué se sigue de que lo hagan.

La idea central empieza por la covarianza, que promedia el producto de las desviaciones de cada variable respecto de su media: es positiva cuando las dos tienden a estar por encima o por debajo a la vez. Como depende de las unidades, se divide por las dos desviaciones estándar y se obtiene la correlación, que vive entre −1 y 1 y mide asociación *lineal*. Si $X$ toma los valores 1, 2, 3 e $Y$ los valores 2, 4, 6, la correlación es exactamente 1. Una relación perfecta en forma de U puede dar cero.

Después viene la parte importante, que es el catálogo de maneras de obtener una correlación sin relación causal entre las variables: una tercera variable mueve a ambas, los casos fueron seleccionados de una forma que depende de ambas, la causalidad va en sentido contrario o, simplemente, las dos tienen tendencia. Esta última es la peste particular de la historia cuantitativa. Yule la diagnosticó en 1926 (Yule, 1926), y cualquier par de cosas que hayan crecido durante un siglo, la población de un reino y el número de sus campanarios, correlacionará estupendamente.

En el caso del trigo, seis décadas ficticias de Trigales dan una correlación de 0,91 entre precio y motines en niveles. Ambas series suben a la vez. Cuando se correlacionan los cambios de una década a la siguiente, el coeficiente cae a 0,14. Con cinco diferencias eso no descarta la relación, pero deja claro que la primera cifra era sobre todo evidencia de que ambas series subieron.

Lo que cuesta entender es que quitar la tendencia tampoco es una operación inocente. Si tu hipótesis es precisamente sobre presiones lentas que se acumulan durante décadas, al diferenciar la serie has tirado el fenómeno junto con el artefacto. No hay un tratamiento correcto en abstracto: hay que decir a qué escala temporal opera el mecanismo propuesto, que es la lección de C003, y elegir en consecuencia. Mirar rezagos ayuda, porque un mecanismo de subsistencia predice que el precio va delante.

C019 describía variables sueltas; esta clase las empareja. C021 da el paso siguiente y pregunta en cuánto cambia una cuando cambia la otra, con una recta y, sobre todo, con lo que la recta deja sin explicar.

### C021 · Regresión lineal y residuos

![Regresión lineal y residuos, en un dibujo](../../assets/diagramas/clases/C021.svg)

*[Abrir la clase C021 completa →](C021-regresion-lineal-y-residuos.md)*

La pregunta es qué dice un coeficiente de regresión, y qué dicen los errores del modelo.

La idea central es que $y = \beta_0 + \beta_1 x + \varepsilon$ propone resumir la relación con una recta, y que mínimos cuadrados elige la que hace mínima la suma de los residuos al cuadrado. El coeficiente $\beta_1$ se lee con unidades: en cuánto difiere, en promedio y bajo esta especificación, el valor esperado de $y$ entre observaciones que difieren en una unidad de $x$. Si la recta ajustada es $y = 5 + 2x$, en $x = 3$ predice 11, y si allí se observaron 14, el residuo es 3.

La clase insiste en los residuos porque son donde está la información nueva. Si tienen forma de curva, la relación no era lineal. Si se abren en abanico, la variabilidad depende del nivel. Si los positivos vienen en rachas de años seguidos, hay dependencia temporal y tus errores estándar son demasiado optimistas. Si se agrupan en ciertas provincias, falta algo propio de esas provincias. Granger y Newbold mostraron que una regresión entre series independientes con tendencia estocástica puede exhibir un ajuste vistoso y delatarse precisamente en la autocorrelación de sus residuos (Granger y Newbold, 1974).

En el caso del trigo, la recta ajustada a cinco años ficticios tiene una pendiente de 0,27 motines por real y un $R^2$ de 0,91. Parece sólida hasta que miras el apalancamiento: el año más caro tiene 0,92 sobre un máximo de 1, su residuo es pequeño porque atrajo la recta hacia sí y, al excluirlo, la pendiente pasa a 0,45. Sin diagnóstico habrías presentado como propiedad del siglo lo que dependía de un año.

Lo que cuesta entender es la expresión «controlando por». Añadir el salario a la regresión cambia la pregunta: ahora comparas años con distinto precio e igual salario. A veces es lo que quieres. Pero si el salario real es el canal por el que el precio produce el motín, al controlarlo has borrado el efecto que buscabas. Decidir qué entra en el modelo requiere el grafo causal de C004, y ningún criterio de ajuste lo sustituye.

C020 te dio la asociación; esta clase le da pendiente y diagnóstico. C022 se hace cargo de la pregunta pendiente: esa pendiente se calculó con una muestra, así que ¿cuánto podría haber sido otra?

### C022 · Probabilidad, inferencia e intervalos

![Probabilidad, inferencia e intervalos, en un dibujo](../../assets/diagramas/clases/C022.svg)

*[Abrir la clase C022 completa →](C022-probabilidad-inferencia-e-intervalos.md)*

La pregunta es cuánta confianza merece una estimación, y qué significa exactamente decirlo.

La idea central es la distribución muestral. Si el proceso que generó tus datos se repitiera, obtendrías otros datos y otra estimación; el error estándar describe cuánto se moverían esas estimaciones. Con una media estimada en 50 y un error estándar de 3, el intervalo normal aproximado del 95 % va de 44,12 a 55,88. La interpretación frecuentista es precisa y algo antipática: el procedimiento con que se construyó ese intervalo contiene el valor verdadero en el 95 % de las repeticiones, si sus supuestos se cumplen. No dice que haya un 95 % de probabilidad de que este intervalo concreto lo contenga.

El valor p responde a otra pregunta: cuán compatibles son los datos con un modelo en el que no hay efecto, suponiendo todo lo demás. No es la probabilidad de que la hipótesis nula sea verdadera ni mide el tamaño o la importancia del efecto, dos de los puntos que la declaración de la American Statistical Association intenta fijar (Wasserstein y Lazar, 2016).

Con datos sintéticos puedes ver todo esto en lugar de creerlo. Genera muchas series de cien años con una media verdadera conocida, construye cada vez el intervalo y cuenta cuántos la contienen. Si los años son independientes, la cobertura andará cerca del 95 %. Introduce autocorrelación, conserva la fórmula ingenua y verás caer la cobertura de manera notable. Luego haz el otro experimento: programa un efecto nulo, prueba veinte especificaciones distintas y quédate con la mejor. Encontrarás «resultados» con una regularidad alarmante. Simmons, Nelson y Simonsohn mostraron lo lejos que puede llegar esa flexibilidad no declarada (Simmons, Nelson y Simonsohn, 2011).

Lo que cuesta entender es que hay incertidumbres que el intervalo no contiene. Si las autoridades registraban la mitad de los motines en la periferia, el intervalo será estrecho alrededor de una cantidad equivocada. El error muestral disminuye con más datos; el sesgo de la fuente, no. Acostúmbrate a escribir dos párrafos de incertidumbre, uno para cada cosa.

C021 produjo un coeficiente y esta clase le pone márgenes. C023 ataca un sesgo que ningún margen arregla: que las provincias comparadas fueran distintas desde el principio.

### C023 · Panel y efectos fijos

![Panel y efectos fijos, en un dibujo](../../assets/diagramas/clases/C023.svg)

*[Abrir la clase C023 completa →](C023-panel-y-efectos-fijos.md)*

La pregunta es qué se gana al observar a las mismas unidades muchas veces.

La idea central es separar la variación entre unidades de la variación dentro de cada unidad. El modelo $y_{it} = \alpha_i + \gamma_t + \beta x_{it} + \varepsilon_{it}$ da a cada provincia su propio nivel, $\alpha_i$, que absorbe todo lo que en ella no cambia durante el periodo, sea observable o no: la montaña, el fuero, una larga memoria de revueltas. Y da a cada año su propio término, $\gamma_t$, que absorbe lo que golpeó a todas por igual: una guerra, una erupción, un cambio de rey. El coeficiente $\beta$ se estima entonces preguntando si una provincia tiene más motines de lo que es habitual *en ella* cuando su precio está más alto de lo que es habitual *en ella*, descontado el año.

En el caso del trigo, la diferencia puede llegar a invertir el signo. En la clase, Puerto Albo tiene pan caro y pocos motines y Santa Hoz, pan barato y muchos, de modo que la regresión que junta ambas villas da una pendiente negativa, −0,28. Comparando cada villa consigo misma, la pendiente es +0,50. Es la misma lógica del efecto de composición de C009, ahora en forma de estimador.

Lo que cuesta entender, primero, es qué no hacen los efectos fijos. No protegen contra nada que cambie en el tiempo de manera distinta entre provincias, como una guarnición nueva en una sola, ni contra la causalidad inversa. Segundo, que tienen un precio: no puedes estimar el efecto de algo que no varía dentro de la unidad, como la distancia a la capital, y si la variable se mueve poco y está mal medida, el error de medición pasa a pesar mucho. Tercero, que la tentación natural de añadir los motines del año anterior como regresor introduce un sesgo propio en paneles cortos con efectos fijos, porque ese regresor queda correlacionado con el error una vez descontada la media de la provincia. Y cuarto, que los errores de una misma provincia están correlacionados entre años, por lo que los errores estándar deben agruparse.

C022 dejó abierto el problema de que un intervalo correcto puede rodear una cantidad equivocada; esta clase elimina una familia entera de razones. C024 somete lo que sobreviva a la prueba más simple y más severa: anticipar años que el modelo no ha visto.

### C024 · Series temporales y validación

![Series temporales y validación, en un dibujo](../../assets/diagramas/clases/C024.svg)

*[Abrir la clase C024 completa →](C024-series-temporales-y-validacion.md)*

La pregunta es si un modelo habría servido para anticipar algo, usando solo la información disponible en su momento.

La idea central es que en datos temporales la forma de partir la muestra es parte del método. La validación cruzada habitual reparte las observaciones al azar entre entrenamiento y prueba. Con series históricas eso permite que el modelo aprenda de 1791 para «predecir» 1789, y la dependencia entre años vecinos hace el resto. El procedimiento adecuado respeta la flecha: se ajusta hasta un año, se pronostica el siguiente, se avanza y se repite, con ventanas que se expanden o se deslizan. Hay condiciones técnicas bajo las que esas precauciones pueden relajarse, pero la posición por defecto debe ser respetar la flecha, y el manual de Hyndman y Athanasopoulos la enseña paso a paso (Hyndman y Athanasopoulos, 2021).

La segunda idea es la línea base. Un puntaje de Brier de 0,158 no es bueno ni malo hasta que sabes cuánto se equivoca quien pronostica «lo mismo que el año pasado» o anuncia siempre la frecuencia histórica. En series persistentes, esas reglas triviales son rivales durísimos.

En el caso del trigo, seis años ficticios de prueba dan al modelo una habilidad de Brier de 0,29 frente a la frecuencia histórica. Al dejar fuera el único año con un gran acierto, la habilidad pasa a −0,01. Esto es compatible con que el precio tenga un efecto: un factor puede importar causalmente y aportar poco a la predicción, porque otras cosas dominan la variación. Es la distinción de C005 entre explicar y predecir, vivida en los dedos.

Lo que cuesta entender es la fuga de información, porque entra por puertas pequeñas. Normalizar las variables con la media de toda la serie, elegir los rezagos mirando el periodo de prueba, imputar un faltante con valores posteriores, usar una serie de precios que fue revisada décadas después. Y la fuga más difícil de todas eres tú: si has probado diez modelos contra el mismo periodo de prueba, ese periodo ya es de entrenamiento.

C023 construyó la mejor estimación disponible y esta clase le bajó los humos. Las cuatro clases restantes atienden problemas específicos, empezando por el más frecuente en historia: que casi no haya datos.

### C077 · Inferencia bayesiana para datos históricos escasos

![Inferencia bayesiana para datos históricos escasos, en un dibujo](../../assets/diagramas/clases/C077.svg)

*[Abrir la clase C077 completa →](C077-inferencia-bayesiana-para-datos-historicos-escasos.md)*

La pregunta es cómo se infiere cuando hay muy pocas observaciones y, sin embargo, no se parte de la ignorancia.

La idea central es la actualización. Se expresa lo que se sabe antes de ver los datos como una distribución previa sobre el parámetro, se especifica cómo generaría los datos cada valor posible y se combinan ambas cosas en una distribución posterior. Ya hiciste una versión en C004, con la rebelión de Ardesia y sus documentos. Aquí la haces con parámetros. El resultado permite escribir lo que mucha gente cree que dice un intervalo de confianza: que, dados el modelo, la previa y los datos, hay una probabilidad del 90 % de que el efecto esté en cierto rango. Es un intervalo de credibilidad, y no es intercambiable con el de C022.

Un ejemplo mínimo, el de la clase. En Trigales se conservan tres años de carestía y en los tres hubo motín. La frecuencia observada diría 100 %. Si partes de una previa uniforme, la media posterior es 4 de 5, es decir, 0,80. Si partes de lo que dice un especialista, alrededor de una de cada cuatro carestías con motín y con el peso de ocho observaciones, la media posterior es 5 de 11, cerca de 0,45. Puedes ver exactamente qué puso cada parte.

La versión más potente es el agrupamiento parcial de los modelos jerárquicos, que estima a la vez cuarenta villas y la distribución de la que proceden (la práctica usa una versión empírico-bayesiana). Las villas con muchas carestías documentadas hablan sobre todo por sí mismas; la que conserva dos se apoya en las demás, en proporción a lo poco que sabe. Ese encogimiento hacia el conjunto suele mejorar mucho las estimaciones de las unidades pobres en datos, y su tratamiento de referencia está en Gelman y coautores (Gelman et al., 2013).

Lo que cuesta entender es que la previa es un supuesto con consecuencias, precisamente mayores cuanto menos datos hay, que es cuando más se recurre a ella. Debe declararse, justificarse con algo distinto de los propios datos y variarse: si un lector escéptico con otra previa razonable llegaría a la conclusión opuesta, ese es el resultado. Cuesta también aceptar que el encogimiento puede borrar a la villa que de verdad era excepcional.

C024 mostró los límites de predecir con lo que hay. Esta clase muestra cómo usar lo que se sabe además. Ninguna de las dos ha resuelto la atribución causal, que es el asunto de C078.

### C078 · Diseños cuasiexperimentales y experimentos naturales

![Diseños cuasiexperimentales y experimentos naturales, en un dibujo](../../assets/diagramas/clases/C078.svg)

*[Abrir la clase C078 completa →](C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)*

La pregunta es cuándo una circunstancia histórica se parece lo bastante a un experimento como para hablar de efecto.

La idea central es buscar variación en la causa propuesta que se haya producido por razones ajenas al resultado. Hay un repertorio pequeño. Diferencias en diferencias compara el cambio en unidades que recibieron algo con el cambio, en las mismas fechas, en unidades que no, y supone que sin ello habrían evolucionado en paralelo. La regresión discontinua compara a quienes quedaron a uno y otro lado de un umbral arbitrario, y supone que todo lo demás varía suavemente al cruzarlo. Las variables instrumentales usan algo que mueve la causa sin afectar al resultado por otra vía. Angrist y Pischke ofrecen la caja de herramientas (Angrist y Pischke, 2009), y Dunning, la pregunta previa de cuándo es creíble que la asignación fuera como si hubiera sido aleatoria (Dunning, 2012).

En el caso del trigo, la Corona terminó en 1760 un camino ficticio hacia doce villas y otras doce quedaron fuera. En las primeras, la proporción de años con motín bajó de 30 % a 15 %; en las segundas, de 25 % a 22 %. La estimación por diferencias en diferencias es de doce puntos menos. Luego vienen las preguntas. ¿Se parecían las trayectorias antes? Aquí no: las villas elegidas ya bajaban cuatro puntos por década más deprisa. ¿Quién decidió el trazado? Si el intendente escogió a los pueblos que ya se calmaban, parte del efecto es suyo. ¿Se desvió grano desde las villas sin camino? Entonces el grupo de comparación también fue tratado.

El ejemplo real que conviene leer es el de Melissa Dell sobre la mita minera en el Perú, que usa el límite del área sujeta a trabajo forzado como discontinuidad y atribuye a esa institución efectos sobre el bienestar siglos después (Dell, 2010). Reúne todo: una pregunta importante, un diseño ingenioso, mucho trabajo de archivo y un conjunto de supuestos sobre el límite, la migración y la continuidad de las poblaciones que puedes, y debes, interrogar con lo que aprendiste en B02.

Lo que cuesta entender es que la credibilidad la ponen los supuestos de identificación, y esos se defienden con conocimiento histórico. Un estimador sofisticado sobre una asignación mal comprendida no vale nada.

C077 trató la escasez y esta clase, la atribución. C079 cambia la variable de resultado: en lugar de cuántos motines, cuánto tiempo hasta que ocurre algo.

### C079 · Análisis de supervivencia: cuánto duran Estados y regímenes

![Análisis de supervivencia: cuánto duran Estados y regímenes, en un dibujo](../../assets/diagramas/clases/C079.svg)

*[Abrir la clase C079 completa →](C079-analisis-de-supervivencia.md)*

La pregunta es cómo se estudian duraciones cuando algunas todavía no han terminado, o terminaron fuera de la vista.

La idea central tiene dos piezas. La primera es la censura. Si quieres saber cuánto duran los regímenes y promedias solo los que ya cayeron, excluyes a los que siguen en pie, que tienden a ser los largos, y subestimas. Si les asignas como duración la edad que tienen hoy, también. Lo correcto es usar lo que sí sabes de ellos: que duraron *al menos* hasta aquí. La segunda pieza es la función de riesgo, la probabilidad de terminar ahora dado que se ha llegado hasta ahora. Preguntar por su forma es preguntar algo histórico: si crece con la edad, los regímenes envejecen, como quería Ibn Jaldún; si es plana, la edad no informa; si cae, sobrevivir consolida.

Un cálculo a mano basta para entender la curva de supervivencia. Diez gobiernos provinciales ficticios. En el segundo año caen dos: sobrevive el 80 %. Antes del quinto año se cierra el archivo de otros tres, que seguían en pie, y en el quinto cae uno de los cinco que aún observas. La supervivencia pasa a 0,80 por cuatro quintos, es decir, 0,64. Los tres censurados contribuyeron mientras los viste y dejaron de contar en el denominador cuando dejaste de verlos. En la clase harás lo mismo con ocho mandatos de intendentes.

Para preguntar qué acorta o alarga una duración, la herramienta clásica es el modelo de Cox, que estima cómo multiplican el riesgo ciertas covariables sin tener que especificar su forma de base (Cox, 1972). En el caso del trigo, la pregunta se vuelve: ¿cuánto dura un intendente en su cargo, y es mayor el riesgo de remoción en los años caros? Los intendentes que seguían en funciones cuando se quemó el archivo o terminó el estudio son observaciones censuradas y valiosas.

Lo que cuesta entender es el supuesto de que la censura no informa sobre el riesgo. Si el archivo se interrumpe *porque* el régimen se estaba desmoronando y ya nadie llevaba libros, el método se sesga, y en historia ese caso es frecuente: es el mecanismo de ausencia de C010 otra vez. Cuesta también la definición del evento. Decidir cuándo «cae» un Estado es un problema de codificación, con todo lo que aprendiste en C008.

C078 preguntó si algo cambia un resultado; esta clase, si cambia un tiempo. C080 cierra el bloque atacando un supuesto compartido por casi todo lo anterior: que los casos son independientes.

### C080 · Autocorrelación espacial y el problema de Galton

![Autocorrelación espacial y el problema de Galton, en un dibujo](../../assets/diagramas/clases/C080.svg)

*[Abrir la clase C080 completa →](C080-autocorrelacion-espacial-y-el-problema-de-galton.md)*

La pregunta es cuántas observaciones tienes realmente cuando tus casos se tocan.

La idea central es la objeción de Galton a Tylor, convertida en procedimiento. Unidades cercanas se parecen por al menos tres razones: comparten condiciones, como un mismo invierno; se influyen, porque la noticia de un motín viaja por el camino; o descienden de una misma unidad anterior, como provincias desgajadas de un antiguo reino. En los tres casos, contar cada una como prueba independiente exagera la evidencia. Veinticuatro villas pueden contener poco más que la información de un valle comparado con el resto.

El diagnóstico consiste en definir quién es vecino de quién, con una matriz de pesos como las de C018, y preguntar si los valores, o mejor los residuos del modelo, se parecen más entre vecinos de lo que se parecerían barajados al azar; el índice de Moran resume esa comparación y Anselin sistematizó el aparato econométrico que la rodea (Anselin, 1988). Las respuestas van de corregir los errores estándar por agrupamiento o por distancia a modelar explícitamente la difusión.

En el caso del trigo, esta clase da el último golpe. En la primavera de 1766 de la provincia ficticia, siete de las ocho villas con el trigo más caro se amotinaron, contra una de las otras dieciséis, y parece evidencia abrumadora. Pero las ocho villas caras están en un mismo valle donde heló, y los motines bajaron por el camino real en cuestión de semanas. Si compartían choque o se copiaron, el valor p minúsculo suponía una independencia que no existía. Los datos no han cambiado. Ha cambiado tu estimación de cuántos eran.

Lo que cuesta entender es que contagio y exposición común pueden ser muy difíciles de distinguir. Dos provincias vecinas que se amotinan en mayo pueden haberse imitado o haber sufrido la misma helada, y la diferencia importa mucho, porque solo en el primer caso contener un motín previene otro. Separarlas suele requerir información sobre tiempos y canales: quién supo qué, cuándo y por qué camino. Cuesta también aceptar que la matriz de vecindad es otra decisión sustantiva, el problema de C011: en los Andes o en un archipiélago, la distancia en línea recta puede decir muy poco.

Con esta clase el bloque se cierra donde empezó su historia, con Tylor y Galton en 1888. Lo que te llevas a B08, B11 y B16 es la pregunta de Galton como reflejo: antes de admirar un tamaño de muestra, pregunta cuántas veces ocurrió la cosa por separado.

## ⚖️ Debates abiertos

![Cuatro debates abiertos de la estadística histórica: significación, alcance de la causalidad, previas bayesianas y estabilidad del coeficiente.](../../assets/diagramas/bloques/B04-debate.svg)

El primero es el más práctico: qué hacer con la significación estadística. Una posición propone abandonar el umbral como criterio de decisión y reportar magnitudes, intervalos y sensibilidad, apoyándose en críticas como las recogidas por la American Statistical Association (Wasserstein y Lazar, 2016). Otra responde que sin algún compromiso previo sobre qué contará como evidencia la flexibilidad del analista crece en lugar de disminuir, y que el problema documentado por Simmons, Nelson y Simonsohn se combate con preregistro antes que con vocabulario nuevo (Simmons, Nelson y Simonsohn, 2011). La historia añade una dificultad: los datos suelen ser conocidos antes de formular la hipótesis, de modo que preregistrar en sentido estricto es raro. Qué equivale a atarse las manos cuando el pasado ya se ha leído es una pregunta abierta.

El segundo es el alcance de la identificación causal. Los defensores de los diseños cuasiexperimentales sostienen que han elevado el estándar de la historia económica cuantitativa y que una afirmación causal sin fuente creíble de variación exógena debería tratarse como conjetura. Sus críticos hacen tres objeciones distintas. Que la búsqueda de experimentos naturales selecciona las preguntas por la disponibilidad de un truco. Que un efecto local, identificado junto a una frontera minera andina, dice poco sobre otros lugares. Y que los estudios de persistencia de muy largo plazo acumulan supuestos sobre siglos enteros y sobre datos espacialmente correlacionados que pueden producir precisión ficticia. Se puede admirar el trabajo de Dell (Dell, 2010) y considerar legítimas las tres objeciones a la literatura que creció en esa dirección.

El tercero enfrenta, con menos estridencia que antes, a frecuentistas y bayesianos. Para datos históricos escasos, la posibilidad de incorporar información externa y de agrupar parcialmente unidades es muy atractiva (Gelman et al., 2013). La preocupación es que la previa se convierta en la puerta por la que entra, con aspecto técnico, la teoría favorita del autor. Si la previa sobre el efecto de la presión demográfica se elige leyendo a quienes sostienen que ese efecto existe, y con doce casos la posterior les da la razón, ¿qué se ha aprendido? La respuesta habitual, hacer análisis de sensibilidad a la previa, es correcta y deja sin resolver quién define el rango de previas razonables.

El cuarto es el de Thompson, y es el más profundo (Thompson, 1971). Si la relación entre precio y motín está mediada por lo que la gente considera justo, y esa noción cambia en el tiempo, difiere entre lugares y se transforma por la propia experiencia de amotinarse, entonces puede no existir un $\beta$ estable que estimar. Una respuesta es modelar la mediación: interacciones con instituciones, con memoria de conflictos, con la conducta de las autoridades. Otra es aceptar coeficientes que varían por contexto y hacer de esa variación el objeto de estudio. Una tercera, de muchos historiadores, es que en ese punto la regresión ha dejado de ser la herramienta adecuada y lo que se necesita es reconstruir casos. No tienes que decidir ahora. Sí conviene que, cada vez que estimes un coeficiente único para un siglo, recuerdes que la constancia de ese número era un supuesto tuyo.

## 🛠️ Cómo estudiar este bloque

Simula todo. Es la ventaja de trabajar con datos sintéticos y sería una lástima no usarla. Por cada advertencia que leas, construye el caso en que se cumple: genera dos paseos aleatorios y regrésalos, genera un panel con provincias conflictivas y estímalo con y sin efectos fijos, genera un efecto nulo y búscale un resultado significativo. Una tarde así enseña más que un mes de lectura.

Mantén un solo cuaderno para la pregunta del trigo desde C019 hasta C080. No borres los análisis que resultaron equivocados. Debajo de cada uno escribe qué creías, qué te hizo dudar y qué hiciste. Al final tendrás el borrador de tu sección de amenazas.

Antes de ejecutar cada modelo, anota el signo y la magnitud aproximada que esperas. Después de ejecutarlo, mira los residuos antes que los coeficientes.

Divide el bloque en dos tramos. C019 a C024 son secuenciales y no admiten saltos. C077 a C080 pueden reordenarse según tu proyecto, aunque C080 conviene dejarla para el final. Haz una pausa entre ambos tramos y relee C004 y C005: se entienden de otra manera después de haber ajustado modelos.

Lee un artículo aplicado completo, con sus apéndices. El de Dell es una buena elección.

## ⚠️ Riesgos característicos

El primero es tratar treinta sociedades conectadas como treinta experimentos. El tamaño de muestra que aparece en la salida del programa es el número de filas. El número de veces que la historia hizo la prueba puede ser mucho menor.

El segundo es probar especificaciones hasta que una funcione. Rara vez se vive como trampa: cada ajuste parece una mejora razonable en el momento de hacerlo. Lleva la cuenta de cuántos modelos estimaste y repórtala.

El tercero es evaluar un modelo con los mismos años con que se ajustó, o con años que se colaron en el ajuste por la normalización, la imputación o la selección de variables. Un ajuste dentro de muestra describe; no anticipa.

El cuarto es el ascenso silencioso de los verbos. El análisis encontró que el precio «se asocia con» los motines, la discusión dice que «influye en» ellos y el resumen afirma que los «provoca». Relee cada texto tuyo buscando ese deslizamiento, sobre todo en el título.

## ✅ Para dar el bloque por cerrado

El producto es un análisis preregistrado de la pregunta del trigo. Preregistrado quiere decir que antes de tocar el conjunto de evaluación escribes, con fecha: la hipótesis, la variable de resultado, la especificación principal, la partición temporal, la métrica y qué resultado considerarías contrario.

El informe debe incluir una línea base trivial y la comparación contra ella, una validación hacia adelante en el tiempo, la estimación principal con un intervalo que tenga en cuenta la dependencia entre observaciones y una sección de amenazas con al menos tres, cada una con la dirección en que sesgaría el resultado.

Está cerrado cuando puedes escribir tres frases separadas, qué está asociado, qué se puede anticipar y qué se puede atribuir causalmente, y defender que ninguna dice más de lo que tu análisis establece. Un resultado nulo bien documentado aprueba sin ninguna penalización.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Se parte describiendo y mirando los datos.
> - Correlación y regresión miden relaciones, con trampas cuando hay tendencias.
> - Los intervalos, los paneles y la validación temporal ponen a prueba esas relaciones.
> - Para hablar de causas se necesitan diseños especiales.
> - Pocos datos, casos sin terminar y casos conectados tienen sus propias herramientas.
>
> **Si te quedas con una sola idea:** una cosa es que dos hechos vayan juntos y otra muy distinta es que uno cause el otro.
>
> 💡 **Tip:** No trates de dominar todas las técnicas de una vez: quédate con qué pregunta contesta cada clase.
>
> 💡 **Tip:** Cuando dudes, simula un caso donde tú sabes la respuesta y mira si el método la encuentra.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Angrist, J. D., Pischke, J.-S. (2009). *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press. — Regresión e identificación causal; leer los capítulos iniciales antes de C078.
- Anscombe, F. J. (1973). *Graphs in statistical analysis*. The American Statistician. — El cuarteto; artículo corto y primera lectura de C019.
- Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer Academic Publishers. — Referencia sobre dependencia espacial; consultar la parte sobre matrices de pesos y diagnósticos.
- Cox, D. R. (1972). *Regression models and life-tables*. Journal of the Royal Statistical Society: Series B. — El modelo de riesgos proporcionales; leer el planteamiento una vez entendida la censura.
- Dell, M. (2010). *The persistent effects of Peru's mining mita*. Econometrica. — Regresión discontinua con historia andina; leer la sección de diseño y enumerar sus supuestos.
- Dunning, T. (2012). *Natural Experiments in the Social Sciences: A Design-Based Approach*. Cambridge University Press. — Cómo evaluar si una asignación fue como si aleatoria; empezar por los casos.
- Gelman, A., Carlin, J. B., Stern, H. S., et al. (2013). *Bayesian Data Analysis*. CRC Press. — Tratamiento de referencia; para C077, ir a los modelos jerárquicos.
- Granger, C. W. J., Newbold, P. (1974). *Spurious regressions in econometrics*. Journal of Econometrics. — Regresiones entre series independientes; leer y replicar la simulación.
- Hyndman, R. J., Athanasopoulos, G. (2021). *Forecasting: Principles and Practice*. OTexts. — Manual abierto de pronóstico; leer los capítulos sobre líneas base y validación para C024.
- Simmons, J. P., Nelson, L. D., Simonsohn, U. (2011). *False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant*. Psychological Science. — El costo de probar especificaciones; leer entero con C022.
- Thompson, E. P. (1971). *The moral economy of the English crowd in the eighteenth century*. Past & Present. — La objeción histórica a la relación mecánica entre precio y motín; es la lectura sustantiva del bloque.
- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley. — Mirar antes de modelar; consultar los primeros capítulos.
- Tylor, E. B. (1889). *On a method of investigating the development of institutions; applied to laws of marriage and descent*. The Journal of the Anthropological Institute of Great Britain and Ireland. — El artículo que provocó la objeción de Galton; leer incluida la discusión publicada.
- Wasserstein, R. L., Lazar, N. A. (2016). *The ASA statement on p-values: Context, process, and purpose*. The American Statistician. — Qué es y qué no es un valor p; leer con C022.
- Yule, G. U. (1926). *Why do we sometimes get nonsense-correlations between time-series? A study in sampling and the nature of time-series*. Journal of the Royal Statistical Society. — El diagnóstico original de las correlaciones espurias en series; leer la introducción y mirar las figuras.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03 · Matemáticas para sistemas sociales](../B03-matematicas-para-sistemas-sociales/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B05 · Demografía y condiciones materiales →](../B05-demografia-y-condiciones-materiales/README.md) |
