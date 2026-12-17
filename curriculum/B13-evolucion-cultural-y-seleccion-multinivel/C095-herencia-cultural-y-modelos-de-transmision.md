<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C072 · Capstone: investigación cliodinámica](../B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C096 · La ecuación de Price y la selección multinivel →](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
<!-- /nav -->

# C095 · Herencia cultural y modelos de transmisión

> **Bloque:** [B13 · Evolución cultural y selección multinivel](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — los sesgos de aprendizaje social están bien documentados en laboratorio y los modelos formales son sólidos como matemática, pero identificar qué mecanismo generó una serie histórica concreta sigue siendo difícil.

![Una misma curva de adopción en S, compatible con cinco maneras distintas de transmitirse, y qué habría que buscar en cada caso](../../assets/diagramas/clases/C095.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se pasan las costumbres, normas y técnicas de unas personas a otras. El bloque se pregunta por qué cooperan sociedades de millones de desconocidos, y esta clase pone la primera pieza: mucho de lo que hacemos lo aprendemos de otros, y importa de quién y de qué manera.
>
> **Piénsalo así.** Piensa en cómo tomas el té o el mate. Algo lo sacaste de tu casa, algo de una profesora o un jefe y algo de tus amigos. Y quizá haces una cosa solo porque «todos la hacen». Son canales distintos, y cada uno propaga a su ritmo.
>
> **Al terminar vas a poder** distinguir por qué vías se transmite una conducta y explicar por qué una curva de adopción que parece contagio puede no serlo.
<!-- /intro -->

## 🏛️ Caso de apertura

Piensa en la hora. No en la hora astronómica, sino en la convención según la cual millones de personas entran a trabajar, abren tribunales, inician clases y despachan trenes coordinadamente. Durante la mayor parte de la historia humana cada localidad vivió con su hora solar. La expansión del ferrocarril y del telégrafo en el siglo XIX volvió costosa esa diversidad, y entre ese siglo y el XX los Estados fueron adoptando horas oficiales de referencia, con idas, vueltas y resistencias. Chile mismo cambió varias veces su hora legal a lo largo del siglo XX y sigue discutiendo hoy su horario de verano.

El caso es útil porque en él se superponen casi todos los mecanismos de esta clase. Una parte de la adopción se explica por **contenido**: coordinar trenes con una sola hora es objetivamente más fácil que con veinte. Otra parte se explica por **conformismo**: una vez que la mayoría de mis contrapartes usa la hora oficial, seguir con la solar me perjudica, cualquiera que sea mi opinión. Otra por **prestigio**: los observatorios, las capitales y las potencias marítimas fijaban referencias que otros copiaban. Otra por **transmisión oblicua**: los niños aprendieron a leer la hora oficial en la escuela, de maestros que no eran sus padres. Y otra, por último, no es transmisión en absoluto, sino **coerción**: una ley o un decreto.

Ahora imagina que solo dispones de un dato: el porcentaje de municipios de un país ficticio que usa la hora oficial, medido cada cinco años, y que la serie dibuja una S limpia. ¿Cuál de las cinco explicaciones queda confirmada? Ninguna. Una S es compatible con contagio entre vecinos, con conformismo por encima de un umbral, con una ventaja constante de la práctica nueva y con una política pública que se implementa por etapas. Si escribes en tu tesis que la curva «muestra difusión por imitación», habrás afirmado más de lo que tienes.

El caso conecta con la pregunta del bloque de forma directa. La cooperación a gran escala depende de que millones de personas compartan convenciones, expectativas y técnicas que ninguna inventó por su cuenta. Explicar esa cooperación exige explicar primero cómo esas piezas llegan a ser comunes y cómo se mantienen comunes cuando quienes las introdujeron ya no están. La herencia cultural es la condición de posibilidad de todo lo que viene después, desde la ecuación de Price ([C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md)) hasta el colapso de normas ([C101](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md)).

## 🎯 Propósito

Con la S de la hora oficial en la mano, el problema queda planteado: tienes un resultado y cinco historias que lo producen. Vamos a resolverlo al revés de como se suele. En lugar de elegir la historia que suena mejor, escribirás cada una como una regla sobre **cómo se transmite un rasgo de unas personas a otras**, dejarás correr la regla unos periodos y mirarás qué le pasa a la frecuencia. Verás que copiar al azar, copiar lo que funciona, copiar a la mayoría y copiar a quien tiene prestigio se separan bastante en situaciones concretas, por ejemplo cuando la práctica todavía es rara. Esas situaciones te dicen qué documento ir a buscar.

Importa porque toda la pregunta del bloque, **por qué cooperan sociedades de millones de personas**, descansa sobre esta pieza. Si la disposición a pagar impuestos, a respetar un turno de riego o a fiarse de una pesa se aprende de otros, entonces explicar que sea común exige explicar ese aprendizaje. La ecuación de Price de [C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md) y el derrumbe de normas de [C101](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md) suponen que ya manejas estas reglas.

No te voy a pedir que creas que la cultura es un gen. El vocabulario viene de la genética de poblaciones (Cavalli-Sforza y Feldman, 1981; Boyd y Richerson, 1985) y tiene críticos serios que discuten si aquí se copia algo en absoluto (Sperber, 1996). Te pido algo menor: que la próxima vez que leas «se difundió por imitación», sepas preguntar «¿frente a qué otra cosa?».

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** transmisión vertical, oblicua y horizontal, y dar un ejemplo histórico verificable de cada canal.
2. **Escribir y simular** la dinámica de la frecuencia de un rasgo bajo transmisión insesgada, sesgo de contenido y sesgo conformista.
3. **Calcular** a mano varias generaciones de una recursión conformista y localizar su punto de equilibrio inestable.
4. **Explicar** la paradoja de Rogers y sus consecuencias para la tesis de que la imitación es siempre adaptativa.
5. **Comparar** el modelo de poblaciones con el enfoque de la atracción cultural, formulando qué observación favorecería a cada uno.
6. **Diagnosticar** cuándo una serie histórica no permite identificar el mecanismo de transmisión que la produjo.
7. **Diseñar** una codificación de fuentes que conserve información sobre el canal y no solo sobre la frecuencia.

**Prerrequisitos:** crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)), funciones logísticas y límites ([C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)) y redes y difusión ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)). Conviene tener fresca la noción de identificabilidad de [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md). No se requiere biología.

## 🧩 Conceptos clave

**Rasgo cultural.** Es una idea, destreza o costumbre que una persona adquiere de otras aprendiendo, y que después influye en lo que hace; es la definición de Richerson y Boyd (2005). Tomar mate con bombilla o saber leer un plano son rasgos culturales. Para decidir si algo lo es, hay que poder decir con claridad qué cuenta como tenerlo y por qué vía plausible pasó de una persona a otra. Se confunde con las regularidades biológicas de una población: que los habitantes de un valle de altura tengan más hemoglobina es un patrón compartido, pero no es cultural, porque nadie se lo enseña a nadie.

**Canal de transmisión.** Es el camino por el que algo pasa de quien lo sabe a quien lo aprende, según quién enseña y quién aprende. Cavalli-Sforza y Feldman (1981) distinguen tres: el vertical, de padres a hijos; el oblicuo, de adultos sin parentesco a jóvenes, como una maestra o un maestro de oficio; y el horizontal, entre pares de la misma generación, como dos conscriptos que se enseñan canciones. Se reconoce un canal cuando la fuente permite decir de quién aprendió cada persona. El error habitual es deducirlo del parecido: que padres e hijos hablen la misma lengua no prueba transmisión vertical, porque ambos pueden haberla tomado del mismo entorno.

**Sesgo de contenido.** Se llama así cuando una variante se adopta más por lo que ella misma es que por quién la usa o cuánta gente la usa: porque funciona mejor, se recuerda fácil o emociona. Piensa en dos maneras de cobrar una deuda, una que evita disputas y otra que las provoca; la primera tiene ventaja sin importar quién la propone. Para reconocerlo se hace una prueba mental o experimental: si cambias al portador o el número de portadores y la ventaja se mantiene, es de contenido. Si un peinado se copia porque lo lleva un cantante célebre y con otra persona nadie lo habría imitado, el motivo es el portador, no el peinado.

**Sesgo dependiente de la frecuencia.** Es la tendencia a adoptar algo según cuán común sea. Su caso más conocido es el conformismo, que consiste en adoptar la variante mayoritaria con una probabilidad mayor que su proporción en la población (Boyd y Richerson, 1985): si el 60 % usa una medida, más del 60 % de los nuevos la elegirá. Se detecta dibujando cuántos adoptan frente a cuántos hay; si la curva tiene forma de S alrededor de la mitad, hay conformismo. No hay que confundirlo con copiar a una persona elegida al azar: ahí la probabilidad de adoptar es igual a la frecuencia, y eso es imitación, pero no conformismo.

**Sesgo de prestigio.** Es la inclinación a copiar a quienes los demás admiran y escuchan por voluntad propia, incluso en asuntos distintos de aquel en que destacaron, como cuando alguien imita el modo de vestir de una científica famosa. Henrich y Gil-White (2001) lo separan con cuidado de la dominación, que es obedecer a quien puede castigarte. Para distinguirlos hay que mirar si la deferencia se da libremente o si hay una sanción detrás. Adoptar la religión del conquistador bajo amenaza no es prestigio, es coerción.

**Deriva cultural.** Es el cambio de frecuencias por pura suerte del muestreo, sin que ninguna variante sea preferida. En un grupo pequeño unas personas dejan más imitadores que otras por azar, y con las generaciones una variante puede subir o desaparecer sin que nadie la prefiera, como pasa con una moneda que sale cara varias veces seguidas. Se sospecha cuando la distribución de popularidades coincide con la de un modelo de copia aleatoria. Se descarta cuando la misma variante sube a la vez en comunidades independientes tras una ventaja verificable, porque la deriva no coordina direcciones entre poblaciones que no se hablan.

## 📖 Desarrollo

### Origen intelectual: la genética de poblaciones sin genes

La idea de que la cultura cambia de forma análoga a las especies es tan antigua como el darwinismo y tuvo durante décadas una historia poco feliz, mezclada con esquemas de progreso unilineal que ordenaban a los pueblos en una escalera con Europa arriba. Lo que se discute hoy bajo el nombre de evolución cultural proviene de otro lugar: del intento, en los años setenta y ochenta, de tomar prestada la **maquinaria formal de la genética de poblaciones**, que no requiere ninguna escalera, para describir la herencia por aprendizaje.

Dos libros fundan el programa. Luigi Luca Cavalli-Sforza y Marcus Feldman publicaron en 1981 un tratamiento cuantitativo de la transmisión cultural, centrado en los canales y en sus consecuencias para la velocidad del cambio y la persistencia de la variación (Cavalli-Sforza y Feldman, 1981). Robert Boyd y Peter Richerson publicaron en 1985 el segundo, que añade una pregunta evolutiva: bajo qué condiciones la selección natural habría favorecido psicologías que aprenden de otros, y con qué reglas de aprendizaje (Boyd y Richerson, 1985). Una síntesis posterior y accesible del programa en su conjunto es la de Mesoudi (2011).

El movimiento conceptual central es el **pensamiento poblacional**. No se pregunta por qué una persona adoptó una práctica, sino qué ocurre con la distribución de prácticas en una población cuando muchas personas aplican cierta regla de adopción. Ese desplazamiento tiene una consecuencia importante para la historia: propiedades agregadas, como la estabilidad secular de una costumbre o la coexistencia de dos, pueden no corresponder a la intención de ningún actor. Un lector formado en historia social reconocerá el parentesco con viejas preguntas sobre mentalidades y larga duración; la diferencia es que aquí la regla de agregación se escribe explícitamente y puede resultar falsa.

### Mecanismo: cuatro reglas y cuatro dinámicas

Para ver qué hace cada regla, usaremos una población grande con solo dos variantes de una práctica, A y B, y llamaremos $p$ a la fracción de personas que usa A. Cada periodo, los aprendices eligen según una regla, y las ecuaciones solo dicen cuánto vale $p$ en el periodo siguiente. Las cuatro reglas que siguen son modelos didácticos, simplificaciones de familias de modelos de la literatura citada.

La primera es la **copia insesgada**: cada aprendiz elige un modelo al azar y lo copia. La frecuencia esperada no cambia,

$$
p_{t+1}=p_t .
$$

Si cada aprendiz copia a alguien al azar, en promedio nada se mueve. Este resultado, aparentemente trivial, es la línea de base de todo lo demás. La transmisión por sí sola no produce difusión. Cuando alguien explica que algo se expandió «porque la gente se imita», debe añadir qué rompe la simetría.

La segunda es el **sesgo de contenido** o sesgo directo. Si al encontrar ambas variantes el aprendiz se inclina hacia A con fuerza $b$, una forma estándar es

$$
p_{t+1}=p_t + b\,p_t(1-p_t).
$$

El término $p_t(1-p_t)$ cuenta, en esencia, cuántos aprendices se topan con las dos variantes a la vez y pueden compararlas, es decir, mide las oportunidades de comparación: es pequeño cuando A es rara y cuando A es casi universal, y máximo en la mitad. De ahí la forma en S.

La tercera es el **sesgo conformista**. Si cada aprendiz mira a tres personas y se inclina por la variante que usa la mayoría de ellas, con una fuerza $D$ entre 0 y 1 (cero es no hacerles caso, uno es seguirlas siempre), la recursión es

$$
p_{t+1}=p_t + D\,p_t(1-p_t)(2p_t-1).
$$

El factor $(2p_t-1)$ cambia de signo en $p=0{,}5$: por encima, A crece; por debajo, A decrece. Hay dos estados estables, todos A o todos B, separados por un equilibrio inestable. Esta regla puede mantener diferencias entre comunidades vecinas a pesar de la migración, propiedad que será decisiva cuando discutamos selección entre grupos en [C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md). También implica que **una innovación superior pero rara puede no difundirse nunca**, algo que la segunda regla excluye.

La cuarta es la **deriva**. En una población finita de $N$ personas, incluso la copia insesgada cambia las frecuencias, porque algunos modelos son copiados más veces que otros por azar. La varianza del cambio por generación es del orden de $p(1-p)/N$. En comunidades pequeñas la deriva puede eliminar variantes útiles. Sobre esa idea se construyó un argumento influyente y disputado acerca de la pérdida de tecnologías en Tasmania tras su aislamiento del continente australiano (Henrich, 2004), al que volveremos en la frontera.

El diagrama siguiente resume cómo se pasa de una afirmación verbal a una predicción.

```mermaid
flowchart TD
    A["Observación: una práctica se volvió común"] --> B{"¿Qué rompe la simetría?"}
    B -->|Nada| C["Copia insesgada: deriva"]
    B -->|Propiedad de la práctica| D["Sesgo de contenido"]
    B -->|Cuántos la usan| E["Sesgo conformista"]
    B -->|Quién la usa| F["Sesgo de prestigio"]
    B -->|Alguien la impone| G["Coerción o política"]
    C --> H["Sin dirección común entre poblaciones"]
    D --> I["Crece aun siendo rara"]
    E --> J["Umbral y dependencia del estado inicial"]
    F --> K["Saltos tras la adopción por figuras concretas"]
    G --> L["Quiebres alineados con jurisdicciones"]
```

### Medición: del laboratorio al archivo

La evidencia sobre reglas de aprendizaje social proviene de tres fuentes con fortalezas complementarias. Los **experimentos** permiten manipular por separado contenido, frecuencia e identidad del modelo, y muestran de manera repetida que las personas usan información social de forma selectiva; su debilidad es la validez externa, es decir, que lo que pasa en una sala con estudiantes no tiene por qué pasar en una aldea, y la heterogeneidad individual, que suele ser grande. Los **estudios de campo** con redes de aprendizaje identifican canales reales, a costa de confundir con facilidad influencia y **homofilia** (la tendencia a juntarse con quien ya se parece a uno): dos amigos se parecen porque uno convenció al otro o porque se hicieron amigos por parecerse. Las **series históricas y arqueológicas** ofrecen profundidad temporal y casi ninguna información directa sobre el acto de aprender.

Para esta última familia existe una tradición de pruebas contra el modelo neutral. Neiman (1995) usó la lógica de deriva e innovación para interpretar la variación estilística en cerámica de Illinois, y Bentley, Hahn y Shennan (2004) mostraron que distribuciones de popularidad tan distintas como nombres de pila, motivos decorativos y otros repertorios pueden parecerse mucho a lo que produce la copia aleatoria. La enseñanza metodológica es doble. Primero, un patrón llamativo, con pocas variantes muy populares y una cola larga de variantes raras, **no requiere** que las populares sean mejores. Segundo, la compatibilidad con el modelo neutral no demuestra neutralidad: distintos sesgos pueden compensarse y el promediado temporal de los conjuntos arqueológicos altera los estadísticos.

En fuentes escritas, el problema práctico es de codificación. Un panel que registra solo «porcentaje de localidades con escuela pública» ha destruido la información sobre el canal. Si el mismo trabajo de archivo hubiera anotado de dónde venía el primer preceptor de cada escuela, qué localidad vecina ya la tenía y qué autoridad la decretó, sería posible contrastar difusión por vecindad contra implementación administrativa. La regla general es **codificar el evento de adopción con sus posibles fuentes, no solo el estado resultante**.

### La paradoja de Rogers: imitar no es gratis

Una intuición frecuente dice que el aprendizaje social mejora la suerte de una población porque ahorra el costo de descubrir cada cosa de nuevo. Alan Rogers construyó un modelo sencillo que la pone en aprietos (Rogers, 1988). Supón un ambiente que cambia de vez en cuando y dos tipos de personas: aprendices individuales, que pagan un costo por averiguar la conducta adecuada, e imitadores, que copian sin costo a alguien de la generación anterior. Cuando los imitadores son pocos les va muy bien, porque casi siempre copian a alguien que averiguó. A medida que se multiplican, copian cada vez más a otros imitadores y por tanto reproducen información vieja, inadecuada tras un cambio ambiental. En el equilibrio, ambos tipos obtienen lo mismo, y eso significa que **la población con imitadores no está mejor que una población compuesta solo por aprendices individuales**.

El resultado no dice que imitar sea inútil. Dice que la imitación indiscriminada es parasitaria del esfuerzo de otros y que su valor depende de su frecuencia. La salida propuesta por buena parte de la literatura posterior es la imitación selectiva: aprender por cuenta propia cuando es barato e imitar cuando es caro, copiar a quien le va bien, o mejorar lo copiado antes de transmitirlo. Esta última posibilidad es la base de la idea de **evolución cultural acumulativa**: conocimientos que ningún individuo podría producir en una vida.

Para la cliodinámica la paradoja tiene una lectura institucional sugerente. Una burocracia que copia procedimientos de su propio pasado funciona muy bien mientras el entorno se parece al que generó esos procedimientos y puede fallar colectivamente, y de modo sincronizado, cuando deja de parecerse. La sugerencia es una hipótesis de trabajo, no un resultado histórico.

### Variantes rivales: la atracción cultural

La objeción más seria al programa anterior viene de la antropología cognitiva. Dan Sperber sostiene que la analogía con la copia genética falla en su núcleo: cuando una persona cuenta a otra un relato, una receta o una norma, **no replica, reconstruye** (Sperber, 1996). Las versiones se deforman en direcciones predecibles por la estructura de la mente y del entorno, hacia ciertos puntos que él llama atractores. Si un rasgo es estable a lo largo de generaciones, la causa puede no ser la fidelidad de la copia ni la selección entre variantes, sino la convergencia de reconstrucciones imperfectas.

La versión fuerte del argumento tiene consecuencias. En el modelo de selección, sin variantes mejores disponibles no hay cambio dirigido; en el modelo de atracción, puede haber cambio dirigido sin que nadie elija entre variantes, porque la dirección está en la transformación misma. Claidière, Scott-Phillips y Sperber (2014) formalizan el contraste y argumentan que la selección es un caso particular dentro de un marco más general de transformación.

Los defensores del enfoque de Boyd y Richerson responden que sus modelos nunca exigieron replicación fiel de unidades discretas, que la transformación sesgada puede representarse como una fuerza más y que la media poblacional puede heredarse con bastante fidelidad aunque cada copia individual sea ruidosa. Buena parte del desacuerdo es, entonces, empírica y local. Una observación que separa ambos enfoques es la trayectoria de una variante **cuando se la introduce lejos del atractor en una población aislada de alternativas**: la atracción predice que se desplazará, la selección entre variantes existentes predice que no tiene hacia dónde.

Hay además una objeción desde la historiografía que no debe confundirse con la anterior. Muchos historiadores dirán que estos modelos tratan a los receptores como superficies y ocultan la apropiación, la negociación y el poder. Que una comunidad andina colonial adoptara formas de cabildo no se describe bien como «copió la variante A». La objeción acierta contra un uso descuidado del modelo. No lo invalida cuando el investigador declara qué abstrae y comprueba que lo abstraído no decide la conclusión.

### Frontera: demografía, complejidad e identificación

La discusión sobre Tasmania condensa la frontera del campo. El argumento de Henrich (2004) es que el nivel de habilidad que una población puede sostener depende de cuántas personas conectadas participan del aprendizaje: con menos modelos, los mejores son peores, las copias imperfectas no se compensan y las técnicas complejas se degradan. La hipótesis es atractiva para la cliodinámica porque une demografía y tecnología en un solo mecanismo.

Vaesen, Collard, Cosgrove y Roebroeks cuestionaron que el tamaño poblacional explique los cambios pasados de complejidad cultural, revisando tanto los supuestos de los modelos como la evidencia etnográfica y arqueológica invocada (Vaesen et al., 2016). Entre los problemas señalados están la dificultad de medir la población efectiva en el pasado, la posibilidad de que los cambios tasmanos respondan a decisiones de subsistencia o a condiciones ambientales, y la dependencia de los resultados respecto de supuestos sobre cómo se elige al modelo. El debate continúa. Su lección para esta clase es que **un modelo matemáticamente correcto puede ser históricamente inaplicable** si sus variables no se miden o sus condiciones de frontera no se cumplen.

La otra frontera es la identificación. Con la proliferación de corpus digitalizados es posible medir frecuencias de palabras, patentes o citas a escala enorme. Más observaciones de frecuencias no resuelven por sí mismas qué regla de aprendizaje operó, porque el problema no es de ruido sino de **equivalencia observacional**: reglas distintas pueden dibujar exactamente la misma curva, y entonces ningún dato adicional de la misma clase las separa. Lo que resuelve es información de otro tipo: redes de contacto, cambios exógenos en la visibilidad de una variante, fronteras administrativas que cortan vecindades similares. Ahí la evolución cultural necesita las herramientas cuasiexperimentales de [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) y la cautela espacial de [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

## 🧮 Ejemplo trabajado

![Uso de la fanega nueva en tres periodos, desde un mismo 30 %, con copia insesgada, sesgo de contenido y conformismo](../../assets/diagramas/clases/C095-ejemplo.svg)

Trabajaremos con una comarca **ficticia** en la que se introduce una medida de áridos normalizada (llamémosla la fanega nueva) que compite con la medida tradicional. Queremos saber qué predice cada regla a partir de la misma situación inicial: un 30 % de los comerciantes usa la medida nueva, es decir, $p_0=0{,}30$.

**Paso 1. Copia insesgada.** En una población grande, $p_1=p_2=p_3=0{,}30$. Si el escribano vuelve diez años después y encuentra 31 %, no tiene nada que explicar.

**Paso 2. Sesgo de contenido con $b=0{,}20$.** La medida nueva evita disputas en el mercado y eso la hace algo preferible. Aplicamos la recursión:

$$
p_1 = 0{,}30 + 0{,}20\cdot 0{,}30\cdot 0{,}70 = 0{,}342 .
$$

Repitiendo, $p_2=0{,}342+0{,}20\cdot0{,}342\cdot0{,}658\approx 0{,}387$ y $p_3\approx 0{,}434$. La variante crece desde el comienzo, a pesar de ser minoritaria.

**Paso 3. Conformismo con $D=0{,}20$, partiendo de 0,30.** Ahora los comerciantes tienden a usar lo que usa la mayoría de sus contrapartes:

$$
p_1 = 0{,}30 + 0{,}20\cdot 0{,}30\cdot 0{,}70\cdot(0{,}60-1) = 0{,}2832 .
$$

El factor $2p-1=-0{,}40$ es negativo, así que la medida nueva retrocede. Continuando, $p_2\approx 0{,}266$ y $p_3\approx 0{,}247$. **La misma medida, con el mismo apoyo inicial, está condenada bajo esta regla.**

**Paso 4. Conformismo partiendo de 0,60.** Supongamos que un puerto vecino ya la usa y que sus comerciantes elevan la frecuencia inicial al 60 %:

$$
p_1 = 0{,}60 + 0{,}20\cdot 0{,}60\cdot 0{,}40\cdot 0{,}20 = 0{,}6096 ,
$$

y la frecuencia seguirá subiendo, lentamente al principio. El umbral está en $p^*=0{,}50$.

**Paso 5. Combinar contenido y conformismo.** Lo realista es que operen ambos. Sumando los dos términos, el cambio es

$$
\Delta p = p(1-p)\left[b + D(2p-1)\right].
$$

El equilibrio interior se obtiene igualando el corchete a cero:

$$
p^* = \frac{1}{2}-\frac{b}{2D}.
$$

Con $b=0{,}08$ y $D=0{,}20$, $p^*=0{,}5-0{,}2=0{,}30$. Una ventaja de contenido baja el umbral de la mitad al 30 %. Con $b\ge D$ el umbral desaparece y la medida se difunde desde cualquier frecuencia positiva.

**Paso 6. Qué significa para el archivo.** Si en dos comarcas con la misma medida y la misma utilidad observamos difusión en una y fracaso en otra, la regla de contenido puro tiene dificultades y la mixta no. Pero para sostener la regla mixta necesitamos mostrar que la frecuencia inicial difería **antes** de que se conociera el resultado, y que esa diferencia no se debía a algo que además hiciera más útil la medida (por ejemplo, mayor comercio exterior). La recursión nos ha dicho qué documento buscar: un registro de uso temprano y sus causas.

## 💻 Práctica en código

El programa pone a prueba la advertencia central de la clase. Genera dos trayectorias: una por sesgo de contenido puro, sin ninguna influencia de la mayoría, y otra por una política de implementación escalonada en la que **nadie imita a nadie** y cada localidad cambia cuando le llega su turno administrativo, con fechas distribuidas según una campana. Luego ajusta ambas y mide cuánto se parecen. Al final añade una tercera población finita para mostrar la deriva.

```python
import math, random

T = 40
# Proceso 1: sesgo de contenido
contenido, p = [], 0.02
for t in range(T):
    contenido.append(p)
    p += 0.25 * p * (1 - p)

# Proceso 2: decreto escalonado, sin transmision entre localidades
t_medio = min(range(T), key=lambda t: abs(contenido[t] - 0.5))
def acumulada_normal(x, mu, sigma):
    return 0.5 * (1 + math.erf((x - mu) / (sigma * math.sqrt(2))))

mejor = None
for decimas in range(30, 140):
    sigma = decimas / 10
    for desplazamiento in range(-20, 21):
        mu = t_medio + desplazamiento / 10
        serie = [acumulada_normal(t, mu, sigma) for t in range(T)]
        err = max(abs(a - b) for a, b in zip(serie, contenido))
        if mejor is None or err < mejor[0]:
            mejor = (err, mu, sigma)

err, mu, sigma = mejor
print(f"Decreto escalonado: mu={mu:.1f}, sigma={sigma:.1f}")
print(f"Diferencia maxima entre ambas curvas: {100*err:.1f} puntos porcentuales")

# Proceso 3: copia insesgada en poblaciones finitas
def fijacion(N, p0, rng):
    k = int(N * p0)
    g = 0
    while 0 < k < N:
        q = k / N
        k = sum(rng.random() < q for _ in range(N))
        g += 1
    return k == N, g

rng = random.Random(95)
for N in (20, 80):
    R = 300
    gana = tiempo = 0
    for _ in range(R):
        ok, g = fijacion(N, 0.3, rng)
        gana += ok
        tiempo += g
    print(f"N={N:3d}: se universaliza en {100*gana/R:5.1f} % de las corridas; "
          f"duracion media {tiempo/R:6.1f} generaciones")
```

La primera parte de la salida entrega los parámetros de la campana que mejor imita al contagio por contenido y la mayor discrepancia entre ambas curvas: alrededor de punto y medio porcentual a lo largo de cuarenta periodos. Con mediciones quinquenales y el error habitual de una fuente histórica, esa diferencia es invisible. La segunda parte muestra la deriva: en ambos tamaños la variante que parte en 30 % termina universalizándose en una fracción cercana al 30 % de las corridas, porque bajo copia insesgada la probabilidad de fijación iguala la frecuencia inicial, pero el tiempo necesario crece aproximadamente con el tamaño de la población. Para extender el ejercicio, añade ruido de medición de cinco puntos a las dos curvas y observa sobre cien réplicas con qué frecuencia eliges el proceso correcto por error cuadrático.

## ⚖️ Qué sostiene la evidencia y qué no

Hay tres cosas de las que podemos estar bastante seguros, y la razón es que han sido puestas a prueba muchas veces en laboratorio. La primera es que las personas no copian a ciegas: la identidad del modelo, cuánta gente hace lo mismo y lo que la conducta misma ofrece influyen en lo que se adopta. La segunda es que reglas de aprendizaje distintas producen dinámicas distintas en el conjunto, como acabamos de ver al calcular. La tercera, la más sólida, es la parte matemática: lo que se sigue de cada conjunto de supuestos es cuestión de cálculo y no se discute.

Donde la seguridad baja es en el paso a la historia. Que el pensamiento poblacional ayude a explicar la persistencia de diferencias entre comunidades o la forma de ciertas distribuciones de popularidad es una apuesta razonable, pero los datos suelen ser compatibles con los modelos más a menudo de lo que los distinguen entre sí, y conviene no vender la compatibilidad como confirmación.

Hay desacuerdos reales. Los especialistas no se ponen de acuerdo en cuánto pesa la selección entre variantes frente a la transformación por reconstrucción, ni en cuán general es el conformismo en sentido estricto: en experimentos, la proporción de personas con una respuesta claramente sigmoide a la frecuencia varía con la tarea, el pago y la población estudiada. Tampoco se ha cerrado el vínculo entre tamaño poblacional y complejidad tecnológica.

Lo que todavía no sabemos hacer es trasladar parámetros de laboratorio a procesos de siglos. Un valor de $D$ medido con estudiantes frente a una pantalla no estima la fuerza conformista de campesinos ante un cambio de cultivo.

Y hay cosas que el programa no dice, aunque a veces se le cuelguen. Que algo se difundiera no prueba que fuera mejor, porque la deriva, el prestigio y la coerción también difunden variantes mediocres. Que algo persista no prueba que sea funcional. Tampoco hay jerarquías entre sociedades según su «nivel» cultural: la maquinaria no contiene ningún eje de progreso. Y una sola serie de frecuencias no permite inferir el mecanismo de transmisión.

La posición rival más fuerte merece quedar escrita. Un crítico puede argumentar que todo el aparato es redundante para la historia: allí donde hay fuentes suficientes para identificar el canal, el historiador ya puede narrar la adopción sin ecuaciones, y allí donde no las hay, las ecuaciones no la identifican. La respuesta razonable es parcial. Los modelos agregan valor cuando obligan a hacer explícita una predicción contraintuitiva (un umbral, una no difusión) que orienta la búsqueda documental; agregan poco cuando se usan para poner notación a un relato ya cerrado.

## 🌎 Desde Chile y América Latina

América Latina es un laboratorio exigente para estos modelos porque gran parte de sus procesos de transmisión más estudiados ocurrieron bajo **asimetrías extremas de poder**. La expansión del castellano es el ejemplo evidente. Describirla como un sesgo de contenido (la lengua de la administración era «más útil») es circular, porque fue la administración la que volvió inútiles para muchos fines a las otras lenguas. Describirla como prestigio borra la distinción de Henrich y Gil-White entre deferencia y dominación. Un modelo honesto de ese proceso necesita un término institucional explícito y, probablemente, uno de castigo sobre la transmisión vertical, que documentan los testimonios sobre escuelas en que se sancionaba hablar mapudungun, quechua o aimara.

El mismo territorio ofrece el caso inverso: persistencias que un modelo ingenuo de asimilación no anticipa. El mapudungun, el quechua y el aimara siguen vivos tras siglos de presión, con trayectorias regionales muy distintas entre sí. La comparación permite preguntar por los canales protectores: densidad de redes locales, transmisión oblicua por autoridades propias, usos rituales, escritura y radio en lengua propia. Son preguntas empíricas, y en ellas las organizaciones indígenas y sus investigadores no son solo informantes; lo tratado en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) sobre soberanía de los datos se aplica a cualquier encuesta lingüística o panel de prácticas.

Para un proyecto chileno hay fuentes en que el canal es parcialmente observable: registros parroquiales y civiles para la elección de nombres de pila, con padrinos identificados; censos con lengua o pertenencia declarada, sujetos a cambios de pregunta entre rondas; archivos escolares con procedencia de preceptores. La recomendación es empezar por un corte donde se pueda codificar **quién pudo haber aprendido de quién** antes que por la serie más larga disponible.

## 🛠️ Taller y ejercicios

**Taller: diseña una base de datos que no pierda el canal.** Escoge una práctica cuya difusión en Chile o en otro país latinoamericano te dé curiosidad: una técnica agrícola, la sociedad de socorros mutuos, un tipo de protesta. Haz tres cosas. Primero, escribe tres mecanismos rivales como reglas de adopción, cada uno con una predicción que los otros dos no hagan. Segundo, arma un diccionario de no más de doce variables para codificar eventos de adopción, con la fuente que alimenta cada una y el valor que recibe lo desconocido. Tercero, inventa una tabla, rotulada como ficticia, con ocho filas que apoyarían tu mecanismo preferido y ocho que lo contradirían. Déjala un día y trata de explicar las ocho favorables con uno de los rivales: si te resulta fácil, a tu diccionario le falta una variable. Si lo haces con otras personas, pídele ese ataque a alguien que no haya visto tu diseño.

**Ejercicio 1 (básico).** Clasifica como transmisión vertical, oblicua u horizontal, o indica que la información no alcanza: (a) una aprendiz de imprenta adquiere técnicas de un maestro sin parentesco, treinta años mayor; (b) dos conscriptos de la misma clase se enseñan canciones en el cuartel; (c) una nieta habla aimara y su abuela también.

<details>
<summary>Solución</summary>

(a) Oblicua. (b) Horizontal. (c) No alcanza. Puede haber transmisión directa de la abuela, que en la clasificación por linaje se asimila a la vertical, pero la nieta pudo adquirir la lengua de pares, de la escuela intercultural o de la radio. La coincidencia de estados entre parientes no identifica el canal.

</details>

**Ejercicio 2 (básico-intermedio).** Con sesgo de contenido $b=0{,}30$ y $p_0=0{,}10$, calcula $p_1$ y $p_2$. ¿Por qué el segundo incremento es mayor que el primero?

<details>
<summary>Solución</summary>

$p_1=0{,}10+0{,}30\cdot0{,}10\cdot0{,}90=0{,}127$. Luego $p_2=0{,}127+0{,}30\cdot0{,}127\cdot0{,}873\approx0{,}160$. Los incrementos son 0,027 y aproximadamente 0,033. El segundo es mayor porque $p(1-p)$ crece mientras $p<0{,}5$: hay más encuentros entre portadores de ambas variantes y por tanto más oportunidades de que el sesgo actúe.

</details>

**Ejercicio 3 (intermedio).** En el modelo mixto, una variante tiene $b=-0{,}06$ (es algo peor que la alternativa) y $D=0{,}30$. Halla el umbral y describe qué ocurre con una población que parte en $p_0=0{,}70$.

<details>
<summary>Solución</summary>

El umbral es $p^*=0{,}5-b/(2D)=0{,}5+0{,}06/0{,}60=0{,}60$. Como $0{,}70>0{,}60$, la variante inferior se universaliza: el conformismo la sostiene a pesar de su desventaja. Partiendo de 0,55 habría desaparecido. Es un modelo mínimo de persistencia de una institución mala pero mayoritaria.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una investigadora muestra que la proporción de municipalidades de un país ficticio con presupuesto participativo dibuja una S entre dos fechas y concluye que hubo aprendizaje entre alcaldes vecinos. Propón dos observaciones que aumentarían tu confianza y una que la destruiría.

<details>
<summary>Solución</summary>

Aumentarían la confianza: que la probabilidad de adopción salte tras la adopción de un vecino con el que existe contacto documentado y no tras la de un municipio similar sin contacto; y que un cambio exógeno en la conectividad, como un camino nuevo por razones ajenas al tema, adelante la adopción. La destruiría descubrir que un programa central financió la medida por tramos cuyo calendario reproduce la S, o que los municipios adoptantes estaban ya agrupados por partido y el partido la ordenó.

</details>

**Ejercicio 5 (avanzado).** En una versión mínima del modelo de Rogers, sea $x$ la proporción de imitadores. El aprendiz individual obtiene siempre $w_A=1-c$ por encima de una línea de base, con $c=0{,}4$, y el imitador obtiene $w_S=1-x$. Halla la proporción de equilibrio y el pago medio de la población. Compáralo con el de una población sin imitadores.

<details>
<summary>Solución</summary>

El equilibrio iguala pagos: $1-x=1-c$, de donde $x=c=0{,}4$. En ese punto ambos tipos obtienen $0{,}6$ y el pago medio es $0{,}4\cdot0{,}6+0{,}6\cdot0{,}6=0{,}6$. Una población sin imitadores obtiene $1-c=0{,}6$. La posibilidad de imitar no elevó el bienestar medio, que es el contenido de la paradoja. La forma lineal de $w_S$ es un supuesto didáctico; lo esencial es que decrezca con $x$.

</details>

## ⚠️ Errores frecuentes

**Leer una S como firma de contagio.** Es el error más caro. Si la mayoría adopta en fechas cercanas a un momento central y pocos muy temprano o muy tarde (lo que los estadísticos llaman distribución unimodal), la curva acumulada dibuja una S sea cual sea la razón por la que cada unidad adoptó cuando lo hizo.

**Llamar conformismo a toda influencia de la mayoría.** Si la probabilidad de adoptar es proporcional a la frecuencia (con el 30 % usándola, el 30 % de los nuevos la elige), se trata de copia insesgada. El conformismo en sentido técnico exige sobrerrepresentar a la mayoría, y esa diferencia decide si hay umbral.

**Inferir utilidad desde la persistencia.** El razonamiento «si duró cuatro siglos, algo resolvía» ignora la dependencia de la frecuencia, la deriva y la imposición. La función de una práctica debe mostrarse con evidencia independiente de su supervivencia.

**Confundir homofilia con influencia.** Que personas conectadas se parezcan es compatible con que se hayan conectado por parecerse. Sin información sobre el orden temporal o una fuente de variación externa en los vínculos, el coeficiente de «contagio» no es interpretable.

**Tratar la coerción como un sesgo más.** Incluir la violencia estatal dentro del parámetro de prestigio o de contenido produce descripciones formalmente limpias e históricamente falsas. Si hubo sanción, debe aparecer en el modelo como sanción.

**Suponer que las unidades son independientes.** Cien localidades que copiaron a la misma capital no son cien pruebas de la misma regla. Es el problema de Galton, tratado en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

## ✅ Autoevaluación y rúbrica

Piensa en alguna costumbre que aprendiste sin darte cuenta, tenla presente y prueba a contestar esto con tus palabras:

1. ¿Por qué la copia insesgada no cambia la frecuencia esperada y, sin embargo, puede universalizar una variante en una aldea?
2. ¿Qué predicción distingue el sesgo de contenido del sesgo conformista cuando la variante es rara?
3. ¿Qué es lo parasitario de la imitación en el modelo de Rogers?
4. Formula el desacuerdo entre atracción cultural y selección de variantes en términos que un partidario de cada lado aceptaría.
5. ¿Qué variable añadirías a un panel histórico de adopciones si solo pudieras añadir una, y por qué?
6. Da un ejemplo latinoamericano en que hablar de «difusión» ocultaría un mecanismo distinto.

El producto del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Mecanismos rivales | 30 % | Frases sinónimas | Tres reglas distintas | Cada regla tiene una predicción exclusiva y verificable |
| Diccionario de datos | 25 % | Solo registra frecuencias | Registra eventos de adopción | Registra fuentes posibles de aprendizaje y trata lo desconocido |
| Vínculo con fuentes | 20 % | Fuentes genéricas | Fuente identificable por variable | Discute quién produjo la fuente y qué no pudo registrar |
| Tablas ficticias | 15 % | Solo casos favorables | Favorables y contrarios | Los contrarios corresponden a un rival concreto |
| Poder y coerción | 10 % | Ausentes | Mencionados | Incorporados como variable del diseño |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un rasgo cultural es algo que afecta la conducta y que se aprende de otras personas.
> - Se puede aprender de los padres, de adultos o maestros, o de los pares.
> - Conformismo, en sentido técnico, es seguir a la mayoría más de lo que su tamaño explicaría.
> - Una curva de adopción en forma de S no prueba que la gente se haya copiado.
> - Que una práctica haya durado mucho no demuestra que sirviera para algo.
>
> **Si te quedas con una sola idea:** para explicar por qué una costumbre se extendió hay que mostrar quién la aprendió de quién.
>
> 💡 **Tip:** Ten en mente una costumbre tuya y pásala por cada concepto a medida que aparece.
>
> 💡 **Tip:** Deja el código para la segunda lectura; la idea se entiende primero con palabras.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Cavalli-Sforza, L. L., Feldman, M. W. (1981). *Cultural Transmission and Evolution: A Quantitative Approach*. Princeton University Press. — Texto fundacional sobre canales vertical, oblicuo y horizontal. Leer el capítulo inicial preguntando qué cambia en la velocidad de difusión al cambiar el canal.
- Boyd, R., Richerson, P. J. (1985). *Culture and the Evolutionary Process*. University of Chicago Press. — Modelos de sesgo directo, indirecto y dependiente de la frecuencia. Leer primero los capítulos sobre sesgos, siguiendo una recursión con papel y lápiz.
- Richerson, P. J., Boyd, R. (2005). *Not by Genes Alone: How Culture Transformed Human Evolution*. University of Chicago Press. — Exposición sin aparato matemático pesado. Buena puerta de entrada; leer preguntando qué evidencia se ofrece para cada afirmación.
- Mesoudi, A. (2011). *Cultural Evolution: How Darwinian Theory Can Explain Human Culture and Synthesize the Social Sciences*. University of Chicago Press. — Síntesis de métodos experimentales, filogenéticos e históricos. Leer los capítulos sobre laboratorio y campo para comparar tipos de evidencia.
- Rogers, A. R. (1988). *Does Biology Constrain Culture?*. American Anthropologist. — Origen de la paradoja que lleva su nombre. Artículo breve; leer preguntando qué supuesto habría que cambiar para que imitar mejore el bienestar medio.
- Henrich, J., Gil-White, F. J. (2001). *The evolution of prestige: freely conferred deference as a mechanism for enhancing the benefits of cultural transmission*. Evolution and Human Behavior. — Distinción entre prestigio y dominación. Leer con un caso colonial en mente.
- Sperber, D. (1996). *Explaining Culture: A Naturalistic Approach*. Blackwell. — Formulación del enfoque de la atracción cultural. Leer preguntando qué observación separaría reconstrucción y copia en una fuente propia.
- Claidière, N., Scott-Phillips, T. C., Sperber, D. (2014). *How Darwinian is cultural evolution?*. Philosophical Transactions of the Royal Society B. — Contraste formal entre selección y atracción. Leer después de Sperber, atendiendo a los ejemplos.
- Neiman, F. D. (1995). *Stylistic Variation in Evolutionary Perspective: Inferences from Decorative Diversity and Interassemblage Distance in Illinois Woodland Ceramic Assemblages*. American Antiquity. — Aplicación pionera de deriva e innovación a cerámica. Leer preguntando qué le hace el promediado temporal a la prueba.
- Bentley, R. A., Hahn, M. W., Shennan, S. J. (2004). *Random drift and culture change*. Proceedings of the Royal Society B. — Muestra cuánto puede producir la copia aleatoria. Útil como vacuna contra la lectura funcionalista de la popularidad.
- Henrich, J. (2004). *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses: The Tasmanian Case*. American Antiquity. — Argumento sobre población y pérdida tecnológica. Leer primero el modelo y luego listar qué variables habría que medir para aplicarlo.
- Vaesen, K., Collard, M., Cosgrove, R., Roebroeks, W. (2016). *Population size does not explain past changes in cultural complexity*. Proceedings of the National Academy of Sciences. — Crítica del argumento demográfico. Leer a continuación de Henrich (2004) y evaluar qué objeciones son de modelo y cuáles de datos.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C072 · Capstone: investigación cliodinámica](../B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C096 · La ecuación de Price y la selección multinivel →](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
