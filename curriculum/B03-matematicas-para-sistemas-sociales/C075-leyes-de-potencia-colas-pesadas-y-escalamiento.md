<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C018 · Matrices y redes sociales](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C076 · Procesos estocásticos y cadenas de Markov →](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C075 · Leyes de potencia, colas pesadas y escalamiento

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Intermedio-avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la matemática es segura y la existencia de colas pesadas en datos sociales está bien documentada; que esas colas sean leyes de potencia, y que las regularidades de escalamiento urbano tengan exponentes universales, está en disputa.

![Ocho patrimonios dibujados como torres, de 100 a 1.600 miles de pesos. Siete quedan bajo 460 y una torre enorme sube la media a 380, mientras la mediana es 180.](../../assets/diagramas/clases/C075.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De esas situaciones donde unos pocos casos se llevan casi todo: unas pocas guerras concentran la mayoría de las muertes, unas pocas ciudades la mayoría de la población urbana. Eso se llama cola pesada, y ahí el promedio deja de describir lo típico.
>
> **Piénsalo así.** Piensa en las reproducciones de canciones subidas a internet. La inmensa mayoría la escuchan cuatro personas y unas pocas se escuchan millones de veces. Hablar de «la canción promedio» no te dice nada útil.
>
> **Al terminar vas a poder** reconocer una distribución de cola pesada, resumirla sin engañarte con el promedio y desconfiar de quien anuncia una ley de potencia por un gráfico.
<!-- /intro -->

## 🏛️ Caso de apertura

En la notaría de Puerto Ejemplo —ciudad **ficticia**, como todo en este bloque— se conservan inventarios de bienes de difuntos de la década de 1870. Una investigadora estudia la élite mercantil y extrae los ocho patrimonios que superan los cien mil pesos. En miles de pesos, los valores inventados son: 100, 110, 130, 160, 200, 290, 450 y 1.600.

Su primer impulso es resumirlos con un promedio. La media es de 380 mil pesos. Mira la lista y se detiene: **siete de los ocho patrimonios están por debajo de 460, y seis por debajo de 300**. El «patrimonio promedio de la élite» es una cifra que no se parece a casi nadie de la élite. Si retira el inventario mayor, el de la casa naviera, la media cae a unos 206 mil, poco más de la mitad. Un solo expediente sostiene casi la mitad del promedio.

Su segundo impulso es graficar. Ordena las fortunas, calcula para cada valor qué fracción de la muestra es igual o mayor y dibuja ambos en escala logarítmica. Los puntos caen razonablemente alineados. Ha leído que eso es la firma de una ley de potencia, y escribe en su borrador: «Las fortunas porteñas obedecen la ley de Pareto, lo que revela un proceso de acumulación por ventajas acumulativas en el que la riqueza atrae riqueza».

Esa frase contiene tres afirmaciones de calidad muy distinta. Que la distribución tiene una cola pesada: casi seguro, y ya lo mostraba la media. Que es una ley de potencia: dudoso, con ocho puntos que abarcan poco más de un orden de magnitud. Que su origen es la ventaja acumulativa: no respaldado en absoluto, porque varios mecanismos distintos producen colas parecidas.

Antes de seguir, escribe qué le pedirías tú. Una pista para orientar la lista: piensa qué le ocurriría a cada una de sus tres afirmaciones si mañana apareciera un noveno inventario de doce millones de pesos, y qué le ocurriría si se demostrara que la casa naviera era en realidad de tres hermanos.

## 🎯 Propósito

La investigadora tropezó, sin saberlo, con dos problemas que no tienen nada que ver con el tiempo. A diferencia de lo visto en [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md) y [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md), donde una cantidad crecía a lo largo de los años, aquí lo que importa es cómo se reparten los tamaños y cómo cambia una cantidad cuando otra se multiplica. Unas pocas guerras concentran la mayoría de las muertes, unas pocas fortunas la mayoría del patrimonio, unas pocas ciudades la mayoría de la población urbana. Cuando eso ocurre, muchas intuiciones aprendidas con la campana de Gauss dejan de funcionar, empezando por la idea de que el promedio describe el caso típico.

Esta clase te prepara para dos tareas. La primera es reconocer que estás ante una cola pesada y adaptar el análisis: qué estadísticos reportar, cuánto desconfiar de la media y qué hacer con la observación más grande. La segunda es evaluar una afirmación de «ley de potencia», ya sea sobre una distribución o sobre la relación entre dos variables. La tentación típica es dibujar los datos en escala doble logarítmica, ver algo parecido a una recta y anunciar una ley. Ese es el tercero de los riesgos que el bloque B03 se propone desactivar.

Al terminar, una frase como «el tamaño de los disturbios sigue una ley de potencia con exponente 2,1» te hará preguntar: ¿desde qué umbral?, ¿estimado cómo?, ¿comparado con qué distribución rival?, ¿cuántas observaciones hay en la cola?, ¿cuánto cambia el exponente si se quita la mayor?

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Definir** una ley de potencia para una distribución y para una relación de escalamiento, y distinguir ambos usos.
2. **Construir** la función de distribución complementaria empírica de una muestra y leerla en ejes logarítmicos.
3. **Estimar** el exponente de cola por máxima verosimilitud sobre un umbral dado y calcular su error estándar aproximado.
4. **Demostrar** que una muestra lognormal puede producir una recta convincente en escala doble logarítmica.
5. **Determinar** para qué exponentes existen la media y la varianza, y derivar consecuencias para el reporte de resultados.
6. **Interpretar** un exponente de escalamiento urbano como afirmación sobre qué ocurre al duplicar la población.
7. **Evaluar** la sensibilidad de una conclusión al umbral, a la observación máxima y a la definición de la unidad.

**Prerrequisitos:** crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)), funciones logísticas ([C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)) y desigualdad y concentración ([C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md)). Se usan logaritmos y potencias. La verosimilitud se presenta de manera operativa; su fundamento se amplía en [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) y [C077](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md).

## 🧩 Conceptos clave

**Cola pesada.** Piensa en la estatura de un regimiento de reclutas: hay altos y bajos, pero ninguno aporta la cuarta parte de la estatura total. En una distribución de cola pesada, en cambio, los valores gigantescos son mucho más probables de lo que sugeriría una campana normal o una exponencial con un centro parecido. Se nota en que la probabilidad de superar $x$ decae más lentamente que cualquier exponencial al crecer $x$, y en la práctica, en que la observación máxima representa una fracción no despreciable del total, como pasaba con la casa naviera del caso.

**Ley de potencia en la cola.** Es el caso más famoso de cola pesada: la probabilidad de superar un valor $x$ es proporcional a una potencia negativa de $x$, a partir de cierto umbral. Con una fórmula, $P(X \geq x) = (x/x_{\min})^{-(\alpha-1)}$ para $x \geq x_{\min}$, donde $\alpha > 1$ es el exponente de la densidad. No toda cola pesada es una ley de potencia: una lognormal (la distribución de una cantidad cuyo logaritmo sigue una campana) con mucha dispersión tiene cola pesada y no es ley de potencia, y su pendiente en escala doble logarítmica se hace cada vez más empinada.

**Umbral.** Es el valor $x_{\min}$ a partir del cual se afirma que vale la ley: bajo ese valor la distribución puede ser cualquier cosa. Es un parámetro que debe elegirse con una regla declarada, porque determina cuántas observaciones entran en la estimación. No lo confundas con el umbral de registro de la fuente (por ejemplo, que solo se inventariaran patrimonios sobre cierta suma), aunque ambos puedan coincidir por accidente.

**Invariancia de escala.** Es la propiedad que da a las leyes de potencia su aire misterioso: la forma de la regularidad no depende de la unidad ni del tramo en que se mire. Si multiplicas $x$ por un factor $c$, la probabilidad de excedencia se multiplica por $c^{-(\alpha-1)}$, sea cual sea $x$. En una exponencial pasa lo contrario: pasar de 10 a 20 y pasar de 100 a 200 reducen la probabilidad de excedencia en factores muy distintos, de modo que ahí sí existe un tamaño característico.

**Relación de escalamiento.** Es otra manera de usar potencias, ahora entre dos variables: un atributo $Y$ de una unidad (patentes, calles, delitos) se relaciona con su tamaño $N$ mediante $Y = cN^{\beta}$. El exponente $\beta$ es una elasticidad: un aumento de 1 % en $N$ se asocia con un aumento de aproximadamente $\beta$ % en $Y$. Si $\beta > 1$ se llama superlineal y si $\beta < 1$, sublineal. Es una afirmación independiente de la anterior: puede valer entre ciudades cuyos tamaños no siguen una ley de potencia.

**Regla rango-tamaño.** Ordena las ciudades de un sistema de la mayor a la menor. La regla dice que la población de la ciudad en la posición $k$ es aproximadamente la de la mayor dividida por $k$: la segunda tiene la mitad de la primera, la tercera un tercio, y así. En un gráfico de logaritmo del rango contra logaritmo de la población, eso es una recta de pendiente cercana a $-1$. Un sistema con una capital varias veces mayor que la segunda ciudad viola la regla en el punto más visible, aunque el resto de la serie la siga.

## 📖 Desarrollo

### Origen intelectual: la seducción de la recta

La historia comienza con ingresos. Vilfredo Pareto observó en su curso de economía política que el número de personas con ingreso superior a una cifra dada disminuía, en los datos fiscales de varios países, aproximadamente como una potencia de esa cifra (Pareto, 1896). Medio siglo después, George Kingsley Zipf reunió regularidades del mismo tipo en frecuencias de palabras, tamaños de ciudades y muchas otras series, y propuso explicarlas todas con un principio general de economía del esfuerzo (Zipf, 1949). La combinación quedó fijada desde entonces: un patrón empírico llamativo y una teoría ambiciosa que lo reclama como prueba.

Para la historia del conflicto, el nombre fundacional es Lewis Fry Richardson, meteorólogo y pacifista que compiló guerras y episodios de violencia letal y estudió la distribución de sus tamaños, encontrando que la frecuencia cae de manera regular con la magnitud en escala logarítmica (Richardson, 1960). Ese resultado y sus reinterpretaciones modernas son el tema de [C103](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md) y atraviesan el debate sobre la disminución de la violencia en [C119](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md).

Herbert Simon hizo muy temprano la contribución que más conviene recordar: mostró que un proceso estocástico simple, en el que lo nuevo se añade a lo existente con probabilidad proporcional a lo que ya hay, genera distribuciones de cola pesada del tipo observado en palabras, ciudades, ingresos y publicaciones (Simon, 1955). La lección es de doble filo. Es posible explicar la regularidad con poco. Y como se la puede explicar con poco, **observarla dice poco sobre la causa**.

### Mecanismo: qué afirma exactamente una potencia

Escribamos la función de excedencia, también llamada distribución acumulada complementaria:

$$
\bar F(x) = P(X \geq x) = \left(\frac{x}{x_{\min}}\right)^{-(\alpha - 1)}, \qquad x \geq x_{\min}.
$$

Tomando logaritmos,

$$
\log \bar F(x) = -(\alpha-1)\log x + \text{constante},
$$

que es la ecuación de una recta de pendiente $-(\alpha-1)$ en ejes doblemente logarítmicos. De ahí la prueba visual. Conviene fijar la convención, porque es fuente de confusiones: $\alpha$ es el exponente de la densidad y $\alpha - 1$ el de la excedencia. Un artículo que informa «exponente 2» puede referirse a cualquiera de los dos.

El contenido intuitivo está en la invariancia. Con $\alpha - 1 = 1$, cada vez que se duplica el umbral se reduce a la mitad el número de casos que lo superan, ya se pase de 100 a 200 o de 100.000 a 200.000. No hay un tamaño característico.

La consecuencia estadística más importante se refiere a los *momentos*, que es como se llama a la media, la varianza y sus parientes: no siempre existen. Para la distribución anterior, la media existe solo si $\alpha > 2$ y vale $x_{\min}(\alpha-1)/(\alpha-2)$. La varianza existe solo si $\alpha > 3$. Cuando $\alpha$ está entre 2 y 3, que es un rango frecuente en estimaciones empíricas, la media poblacional es finita pero la varianza es infinita: el promedio muestral converge con extrema lentitud y da saltos cada vez que llega una observación enorme, y los intervalos de confianza habituales no valen. Cuando $\alpha \leq 2$, ni siquiera hay media a la cual converger. Mark Newman ofrece una exposición clara de estas propiedades y de varios mecanismos generadores (Newman, 2005).

```mermaid
flowchart TD
    A["Muestra de tamaños"] --> B["Graficar la excedencia en ejes log-log"]
    B --> C{"¿La cola decae lentamente?"}
    C -->|"No"| D["Usar distribuciones de cola ligera"]
    C -->|"Sí"| E["Cola pesada: reportar mediana y participaciones"]
    E --> F{"¿Se quiere afirmar ley de potencia?"}
    F -->|"No"| G["Terminar con la descripción"]
    F -->|"Sí"| H["Elegir umbral con regla declarada"]
    H --> I["Estimar alfa por máxima verosimilitud"]
    I --> J["Prueba de bondad de ajuste"]
    J --> K["Comparar con lognormal y exponencial truncada"]
    K --> L{"¿La potencia gana con claridad?"}
    L -->|"No"| M["Declarar compatible y no distinguida"]
    L -->|"Sí"| N["Afirmar la ley en el rango observado"]
    N --> O["El mecanismo requiere evidencia aparte"]
```

El diagrama tiene una salida respetable en G. En muchísimas investigaciones históricas todo lo que se necesita es saber que la cola es pesada y comportarse en consecuencia: reportar medianas, participaciones de los casos mayores y resultados con y sin el máximo. No hace falta ganar la discusión sobre la forma funcional.

### Medición: por qué no se ajusta una recta

El procedimiento que parece natural es ajustar por mínimos cuadrados una recta a los puntos en escala doble logarítmica, leer la pendiente como exponente y el $R^2$ como prueba. Aaron Clauset, Cosma Shalizi y Mark Newman mostraron por qué ese procedimiento es malo en los tres aspectos (Clauset et al., 2009). La pendiente así estimada puede estar sustancialmente sesgada. Los puntos de una curva acumulada no son independientes y su varianza no es constante, de modo que los supuestos de la regresión no se cumplen. Y el $R^2$ es alto para muchas distribuciones que no son leyes de potencia, porque toda función de excedencia es monótona decreciente.

La receta que proponen tiene cuatro pasos. Primero, estimar $\alpha$ por máxima verosimilitud, que consiste en elegir el valor del exponente que hace lo más probable posible haber observado justamente los datos que tienes. Para datos continuos sobre un umbral dado, el estimador tiene forma cerrada:

$$
\hat\alpha = 1 + n\left[\sum_{i=1}^{n}\ln\frac{x_i}{x_{\min}}\right]^{-1},
$$

donde la suma recorre las $n$ observaciones con $x_i \geq x_{\min}$, y su error estándar es aproximadamente $(\hat\alpha - 1)/\sqrt n$ para $n$ grande. Segundo, elegir $x_{\min}$ buscando el valor que minimiza la distancia de Kolmogórov-Smirnov, es decir, la mayor separación vertical entre la cola de los datos y la cola del modelo ajustado. Tercero, someter el ajuste a una prueba de bondad por simulación: generar muchas muestras del modelo ajustado, reestimar en cada una y ver con qué frecuencia se alejan tanto como los datos. Cuarto, comparar con alternativas mediante razones de verosimilitud, porque pasar la prueba de bondad no excluye que otra distribución ajuste mejor.

Aplicada a conjuntos de datos célebres, esa disciplina deja en pie menos leyes de las anunciadas. Algunos son compatibles con una potencia, muchos no se distinguen de una lognormal y otros la rechazan. Un ejercicio posterior a gran escala sobre casi mil redes encontró que las redes estrictamente libres de escala eran raras (Broido y Clauset, 2019), conclusión que a su vez fue discutida por quienes sostienen que la propiedad teórica relevante no exige un ajuste tan estricto.

### Variantes: mecanismos que compiten

Supón que la cola es, en efecto, aproximadamente una potencia. ¿Qué la produjo? Michael Mitzenmacher revisó la larga historia de modelos generadores y mostró cuán cerca están entre sí los que producen leyes de potencia y los que producen lognormales: cambios pequeños en los supuestos llevan de unos a otros (Mitzenmacher, 2004). Conviene conocer al menos cuatro familias.

La **ventaja acumulativa** es la de Simon: quien tiene más recibe nuevas unidades con mayor probabilidad. Para fortunas, sugiere crédito más barato para quien ya es rico.

El **crecimiento proporcional aleatorio** supone que cada unidad crece a una tasa aleatoria independiente de su tamaño. Sin más, genera distribuciones lognormales cada vez más dispersas; con un piso que impide que las unidades se achiquen indefinidamente, puede generar una cola de Pareto. Xavier Gabaix usó este argumento para derivar la regla de Zipf en tamaños de ciudades (Gabaix, 1999).

La **mezcla de poblaciones** no requiere ninguna dinámica de enriquecimiento. Si se juntan en una misma muestra artesanos, comerciantes y casas navieras, cada grupo con su propia distribución de cola moderada, el agregado puede exhibir una cola pesada por pura heterogeneidad.

La **selección por la fuente** produce colas por el modo de observar. Si la probabilidad de que un patrimonio sea inventariado, o de que un motín sea registrado por la prensa, crece con su tamaño, la forma de la distribución observada mezcla la del fenómeno con la de la función de registro.

Las cuatro tienen implicancias distintas y contrastables con datos que no son la distribución misma: trayectorias de unidades en el tiempo, pertenencia a grupos, comparación entre fuentes. Esa es la regla de la clase: **la forma acota los mecanismos posibles y no elige entre ellos**.

### Frontera: escalamiento urbano

El segundo uso de las potencias relaciona dos variables. Luís Bettencourt, José Lobo, Dirk Helbing, Christian Kühnert y Geoffrey West reportaron que, a través de sistemas urbanos contemporáneos, muchas magnitudes escalan con la población según $Y = cN^{\beta}$ con exponentes agrupados en tres familias: cercanos a 1 para necesidades individuales como vivienda o empleo, menores que 1 para infraestructura y mayores que 1, en torno a 1,1 o 1,2, para productos socioeconómicos como patentes, salarios totales o ciertos delitos (Bettencourt et al., 2007).

La lectura es directa. Si $\beta = 1{,}15$, duplicar la población multiplica $Y$ por $2^{1{,}15} \approx 2{,}22$: el valor por habitante sube alrededor de 11 %. Si $\beta = 0{,}85$, duplicar la población multiplica $Y$ por $2^{0{,}85} \approx 1{,}80$: se necesita alrededor de 10 % menos por habitante. Esta lectura tiene una consecuencia inmediata para lo aprendido en [C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md): **comparar tasas por habitante entre ciudades de distinto tamaño no neutraliza el tamaño** cuando la relación no es lineal.

El programa se ha extendido hacia atrás. Scott Ortman y colaboradores encontraron relaciones de escalamiento entre población y extensión de asentamientos en la cuenca de México prehispánica, y argumentaron que reflejan principios de organización del espacio y la interacción que no dependen de la economía moderna (Ortman et al., 2014).

La crítica principal apunta a la unidad. Elsa Arcaute y colaboradores construyeron las ciudades de Inglaterra y Gales de muchas maneras distintas, variando umbrales de densidad, de conmutación y de población mínima, y mostraron que los exponentes de varios indicadores cambian con la definición, al punto de poder pasar de un lado a otro de la linealidad (Arcaute et al., 2015). Para el historiador, que trabaja con «ciudades» cuyos límites fueron trazados por administraciones sucesivas, la advertencia es seria: antes de interpretar $\beta$ hay que saber qué se llamó ciudad.

## 🧮 Ejemplo trabajado

![Eje del exponente alfa dividido en tres zonas: sin media, con media pero sin varianza, con media y varianza. La estimación 2,17 con sus dos errores estándar va de 1,34 a 2,99 y cruza zonas; sin el mayor patrimonio salta a 2,71.](../../assets/diagramas/clases/C075-ejemplo.svg)

Estimemos a mano el exponente de cola de los ocho patrimonios **ficticios** del caso de apertura y averigüemos cuánto merece ser creído.

**Paso 1. Construir la excedencia empírica.** Con los valores ordenados en miles de pesos, se cuenta qué fracción de la muestra es igual o mayor que cada uno.

| Patrimonio $x$ | 100 | 110 | 130 | 160 | 200 | 290 | 450 | 1.600 |
|---|---|---|---|---|---|---|---|---|
| $\bar F(x)$ | 1,000 | 0,875 | 0,750 | 0,625 | 0,500 | 0,375 | 0,250 | 0,125 |

**Paso 2. Calcular los logaritmos de los cocientes.** Se fija provisionalmente $x_{\min} = 100$ y se calcula $\ln(x_i/100)$ para cada caso.

| $x_i$ | 100 | 110 | 130 | 160 | 200 | 290 | 450 | 1.600 |
|---|---|---|---|---|---|---|---|---|
| $\ln(x_i/100)$ | 0 | 0,0953 | 0,2624 | 0,4700 | 0,6931 | 1,0647 | 1,5041 | 2,7726 |

La suma es 6,862. Fíjate en que el último término aporta por sí solo el 40 %.

**Paso 3. Estimar.** Se aplica el estimador de máxima verosimilitud:

$$
\hat\alpha = 1 + \frac{8}{6{,}862} = 2{,}166.
$$

El error estándar aproximado es

$$
\frac{\hat\alpha - 1}{\sqrt n} = \frac{1{,}166}{2{,}828} \approx 0{,}41.
$$

La aproximación es para muestras grandes y aquí es generosa. Aun así, un intervalo de dos errores estándar va de alrededor de 1,34 a 2,99: incluye distribuciones sin media y distribuciones con media finita y varianza infinita.

**Paso 4. Leer la estimación puntual.** Con $\hat\alpha = 2{,}166$, la media teórica sería $100 \times 1{,}166/0{,}166 \approx 702$ mil pesos, casi el doble de la media muestral de 380. Con $\hat\alpha = 2{,}05$ sería de 2,1 millones. Con $\hat\alpha = 2{,}5$, de 300 mil. **Cambios del exponente muy inferiores a su error estándar mueven la media implícita en un factor siete.** Ninguna afirmación sobre el patrimonio medio debería apoyarse en este ajuste.

**Paso 5. Quitar el máximo.** Sin la casa naviera quedan siete observaciones y la suma de logaritmos baja a 4,090:

$$
\hat\alpha_{-1} = 1 + \frac{7}{4{,}090} = 2{,}71.
$$

Un solo expediente movió el exponente en más de medio punto.

**Paso 6. Mover el umbral.** Con $x_{\min} = 160$ quedan cinco observaciones (160, 200, 290, 450 y 1.600). La suma de $\ln(x_i/160)$ es 4,155 y

$$
\hat\alpha_{160} = 1 + \frac{5}{4{,}155} = 2{,}20.
$$

Aquí el punto se mueve poco, pero el error estándar sube a unos $1{,}20/\sqrt 5 \approx 0{,}54$. Cada observación sacrificada para limpiar la cola se paga en precisión.

**Paso 7. Qué se puede escribir.** «Los patrimonios inventariados sobre cien mil pesos presentan una cola pesada: el mayor de ocho reúne el 53 % de la suma y la mediana, 180 mil, es menos de la mitad de la media. Con esta muestra no es posible distinguir una ley de potencia de una lognormal ni acotar útilmente un exponente. No se extraen conclusiones sobre el mecanismo de acumulación». Los estadísticos que sobreviven son los de la salida G del diagrama: mediana, participación del máximo y resultados con y sin él.

## 💻 Práctica en código

El programa fabrica dos mundos **sintéticos**. En el primero, los tamaños provienen de una ley de Pareto auténtica con $\alpha = 2{,}2$. En el segundo, de una lognormal, que no es una ley de potencia. Sobre el 10 % superior de cada muestra hace lo que haría un analista apresurado, ajustar una recta a la excedencia en escala doble logarítmica y mirar el $R^2$, y después aplica el estimador de máxima verosimilitud con dos umbrales distintos. En una ley de potencia, el exponente estimado debe mantenerse aproximadamente estable al subir el umbral.

```python
import math, random

rng = random.Random(75)
n = 20000
pareto = sorted(100 * (1 - rng.random()) ** (-1 / 1.2) for _ in range(n))
logn = sorted(math.exp(rng.gauss(5, 1.6)) for _ in range(n))

def recta_loglog(cola):
    m = len(cola)
    x = [math.log(v) for v in cola]
    y = [math.log((m - i) / m) for i in range(m)]
    mx, my = sum(x) / m, sum(y) / m
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    return sxy / sxx, sxy * sxy / (sxx * syy)

def alfa_mv(cola):
    xmin = cola[0]
    return 1 + len(cola) / sum(math.log(v / xmin) for v in cola)

for nombre, d in (("Pareto", pareto), ("Lognormal", logn)):
    top10, top1 = d[-n // 10:], d[-n // 100:]
    pend, r2 = recta_loglog(top10)
    print(f"{nombre}")
    print(f"  recta log-log en el 10 % superior: pendiente {pend:6.2f}   R2 {r2:.4f}")
    print(f"  alfa por verosimilitud, 10 % superior: {alfa_mv(top10):5.2f}")
    print(f"  alfa por verosimilitud,  1 % superior: {alfa_mv(top1):5.2f}")
    print(f"  participacion del 1 % superior en el total: {100*sum(top1)/sum(d):5.1f} %\n")
```

Lee primero los dos valores de $R^2$. **Ambos son muy altos.** Si el criterio de decisión fuera la rectitud del gráfico, el analista habría descubierto dos leyes de potencia, una de ellas en datos generados por una lognormal.

Compara después los dos exponentes de cada mundo. En el mundo Pareto, la estimación con el 10 % superior y la estimación con el 1 % superior rondan ambas el valor verdadero de 2,2, con más ruido la segunda porque usa diez veces menos datos. En el mundo lognormal, el exponente aumenta de manera apreciable al subir el umbral, porque la cola se va empinando. Ese desplazamiento sistemático es la huella que la recta ocultaba.

La última línea de cada bloque recuerda por qué el asunto importa incluso sin resolver la forma funcional: en ambos mundos el 1 % superior acumula una fracción del total muchas veces mayor que su peso en la población. Como extensiones, repite con $n = 200$, un tamaño más realista para datos históricos, y con distintas semillas, y observa que la distinción entre los dos mundos se vuelve poco fiable. Después calcula la media muestral del mundo Pareto para las primeras 100, 1.000, 10.000 y 20.000 extracciones sin ordenar, y mira cómo se comporta.

## ⚖️ Qué sostiene la evidencia y qué no

La matemática es segura: la linealidad en escala doble logarítmica, las condiciones de existencia de media y varianza, la forma del estimador de máxima verosimilitud y la lectura de $\beta$ como elasticidad. Y también lo es, desde el punto de vista empírico, que muchas magnitudes de interés histórico tienen colas pesadas: tamaños de guerras, poblaciones de ciudades, patrimonios. Para la práctica, eso basta para exigir medianas, análisis con y sin casos extremos y desconfianza hacia los promedios. Hay además un consenso metodológico amplio en que la inspección visual y la regresión en escala doble logarítmica no son pruebas válidas de una ley de potencia (Clauset et al., 2009).

Donde se discute es en cuántas de las leyes de potencia anunciadas lo son realmente y cuánto importa la diferencia. Una posición sostiene que distinguir la forma funcional es indispensable, porque determina qué extrapolaciones sobre eventos extremos son admisibles. Otra responde que, para buena parte de las preguntas científicas, «cola muy pesada» contiene casi toda la información útil y que las pruebas estrictas rechazan modelos que son buenas idealizaciones. El intercambio alrededor de las redes libres de escala ilustra ambas posturas (Broido y Clauset, 2019). Algo parecido ocurre con la universalidad del escalamiento urbano: a favor está la recurrencia de exponentes parecidos en sistemas distintos, incluidos algunos preindustriales (Bettencourt et al., 2007; Ortman et al., 2014); en contra, la sensibilidad de esos exponentes a la definición de ciudad (Arcaute et al., 2015), a la especificación estadística y a la presencia de ceros en los indicadores. Una síntesis razonable es que existen regularidades de agregación urbana y que atribuir valores universales a sus exponentes está por demostrar.

Hay dos cosas que esta clase no autoriza. La primera es pasar de la distribución al mecanismo: ventaja acumulativa, crecimiento aleatorio con piso, mezcla de poblaciones y selección por la fuente pueden producir colas similares (Mitzenmacher, 2004). La segunda es extrapolar más allá del rango observado: una potencia ajustada a ciudades de entre diez mil y un millón de habitantes no informa sobre cómo sería una de cien millones, ni una cola ajustada a guerras pasadas fija por sí sola la probabilidad de una guerra diez veces mayor que todas ellas.

## 🌎 Desde Chile y América Latina

América Latina es el contraejemplo de manual para la versión ingenua de la regla rango-tamaño. Mark Jefferson observó ya en 1939 que en muchos países la ciudad principal es desproporcionadamente mayor que la segunda, y llamó a esa regularidad la ley de la ciudad primada (Jefferson, 1939). Buenos Aires, Lima, Montevideo o Santiago han sido durante largos periodos ejemplos claros. En Chile, el área metropolitana de Santiago reúne alrededor de cuatro de cada diez habitantes del país y es varias veces mayor que cualquiera de las conurbaciones siguientes.

Esto ofrece un ejercicio de unidad y de mecanismo a la vez. De unidad, porque la razón entre la primera y la segunda ciudad cambia mucho según se compare comunas, áreas urbanas continuas o zonas metropolitanas funcionales: la comuna de Santiago, tomada sola, no es siquiera la más poblada del país. De mecanismo, porque el desvío respecto de la recta de Zipf es precisamente lo interesante: invita a preguntar por el centralismo fiscal y administrativo, la estructura radial del transporte, la orientación exportadora de los puertos y la historia colonial de la red urbana. Un modelo de crecimiento proporcional aleatorio puede dar cuenta del cuerpo de la distribución y dejar sin explicar su primer punto.

La minería ofrece otro caso de cola pesada con consecuencias políticas. La producción de cobre chilena se concentra en un número reducido de grandes faenas, como antes el valor salitrero en un conjunto acotado de empresas y puertos. Cuando los tamaños tienen cola pesada, lo que ocurra en una sola unidad —una huelga, un derrumbe, una nacionalización— puede mover un agregado nacional. Un modelo fiscal que trate la recaudación como suma de muchos aportes pequeños e independientes subestimará gravemente su volatilidad. Ese hilo se retoma en [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md).

Por último, los desastres. Los terremotos chilenos tienen magnitudes y daños con colas muy pesadas, y la memoria institucional se organiza alrededor de unos pocos eventos, como los de 1939 y 1960. Promediar «daño anual por terremotos» sobre una ventana de treinta años que incluya o excluya uno de ellos da respuestas incomparables. [C115](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md) estudia la relación con la capacidad estatal.

## 🛠️ Taller y ejercicios

**Taller: juicio a una recta.** Elige un conjunto de tamaños de fuente citable con al menos cincuenta casos (poblaciones de localidades de un censo, víctimas por episodio de violencia, tonelaje por nave). Haz lo siguiente: (1) grafica la excedencia en ejes logarítmicos; (2) reporta mediana, media y participación de los tres casos mayores; (3) estima $\alpha$ por máxima verosimilitud con tres umbrales; (4) repite sin la observación máxima; (5) propón dos mecanismos rivales y un dato que los distinga; (6) redacta un veredicto en una de tres categorías: cola ligera, cola pesada de forma indeterminada o compatible con ley de potencia en un rango declarado. Para probarlo, escribe después, como si fueras un fiscal, las tres objeciones más duras contra tu propio veredicto y responde a cada una. Si lo haces con otra persona, que sea ella quien haga de fiscal.

**Ejercicio 1 (básico).** Con $\alpha = 2{,}5$ y $x_{\min} = 1.000$ habitantes (modelo didáctico), ¿qué fracción de las localidades que superan el umbral tiene al menos 10.000 habitantes? ¿Y al menos 100.000?

<details>
<summary>Solución</summary>

El exponente de la excedencia es $\alpha - 1 = 1{,}5$. Para 10.000: $10^{-1{,}5} \approx 0{,}0316$, alrededor del 3,2 %. Para 100.000: $100^{-1{,}5} = 0{,}001$, una de cada mil. Cada factor diez en tamaño divide el número de localidades por unos 31,6, cualquiera sea el punto de partida dentro del rango en que vale la ley.

</details>

**Ejercicio 2 (básico-intermedio).** Cuatro motines ficticios registraron 50, 100, 200 y 800 detenidos. Con $x_{\min} = 50$, estima $\alpha$ por máxima verosimilitud y calcula su error estándar aproximado. Comenta.

<details>
<summary>Solución</summary>

Los logaritmos de los cocientes son 0, $\ln 2 = 0{,}693$, $\ln 4 = 1{,}386$ y $\ln 16 = 2{,}773$; suman 4,852. Entonces $\hat\alpha = 1 + 4/4{,}852 = 1{,}82$, con error estándar aproximado $0{,}82/2 = 0{,}41$. La estimación puntual está por debajo de 2, lo que implicaría media infinita, pero con cuatro observaciones el intervalo abarca de alrededor de 1,0 a 2,6. No debe reportarse un exponente; debe reportarse que el motín mayor reúne el 70 % de los detenidos.

</details>

**Ejercicio 3 (intermedio).** En un sistema de ciudades ficticio, el número de imprentas escala con la población con $\beta = 1{,}20$. Una ciudad de 25.000 habitantes tiene 5 imprentas. ¿Cuántas predice la relación para una de 200.000? Compara con lo que predeciría una tasa per cápita constante.

<details>
<summary>Solución</summary>

La población se multiplica por 8, de modo que las imprentas se multiplican por $8^{1{,}2} = 2^{3{,}6} \approx 12{,}1$: unas 61. Con tasa constante se esperarían $5 \times 8 = 40$. Si un historiador observara 55 imprentas en la ciudad grande y comparara tasas por habitante, concluiría que era excepcionalmente letrada (27,5 por cien mil contra 20); respecto de la relación de escalamiento, estaría por debajo de lo esperado. El signo de la anomalía depende de la línea de base.

</details>

**Ejercicio 4 (intermedio-avanzado).** Deriva la fracción del total que reúne el 1 % superior en una población infinita con excedencia de Pareto y $\alpha > 2$, sabiendo que la participación del grupo superior de tamaño $q$ es $q^{(\alpha-2)/(\alpha-1)}$. Evalúala para $\alpha = 3$ y para $\alpha = 2{,}2$, y explica qué ocurre cuando $\alpha$ se acerca a 2.

<details>
<summary>Solución</summary>

Para $\alpha = 3$, el exponente es $1/2$ y la participación es $\sqrt{0{,}01} = 0{,}10$: el 1 % superior reúne el 10 %. Para $\alpha = 2{,}2$, el exponente es $0{,}2/1{,}2 = 1/6$ y la participación es $0{,}01^{1/6} \approx 0{,}464$: casi la mitad. Cuando $\alpha$ baja hacia 2, el exponente tiende a cero y la participación tiende a 1 para cualquier $q$, por pequeño que sea. La media está a punto de dejar de existir y el total queda dominado por los casos más extremos. Esta es la conexión formal con las participaciones de cima de [C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md).

</details>

**Ejercicio 5 (avanzado).** Una autora estima la distribución de tamaños de protestas con datos de prensa y obtiene $\hat\alpha = 1{,}9$. Sabe que la probabilidad de que un diario registre una protesta es aproximadamente proporcional a $x^{0{,}5}$, donde $x$ es el número de asistentes, en todo el rango analizado. Si la densidad verdadera es proporcional a $x^{-\alpha_v}$, ¿cuál es $\alpha_v$? ¿En qué dirección sesga la fuente?

<details>
<summary>Solución</summary>

La densidad observada es el producto de la verdadera por la probabilidad de registro: $x^{-\alpha_v} \cdot x^{0{,}5} = x^{-(\alpha_v - 0{,}5)}$. Por tanto $\alpha_v - 0{,}5 = 1{,}9$ y $\alpha_v = 2{,}4$. La fuente hace parecer la cola más pesada de lo que es, porque omite proporcionalmente más protestas pequeñas. La diferencia es cualitativa: con 1,9 la distribución no tendría media y con 2,4 sí la tiene. Todo el ajuste descansa en el supuesto sobre la función de registro, que debería contrastarse con una segunda fuente.

</details>

## ⚠️ Errores frecuentes

**Probar la ley con el gráfico.** Una recta en ejes logarítmicos es compatible con una ley de potencia y con varias cosas más. Sirve para explorar, no para demostrar.

**Reportar la media de una cola pesada como valor típico.** Si el máximo aporta la mitad de la suma, la media describe al máximo. Informa la mediana y declara cuánto concentra el mayor.

**Borrar el caso mayor por atípico.** En una cola pesada, la observación enorme es parte del fenómeno y con frecuencia la parte principal. Se analiza con y sin ella, pero no se elimina.

**Elegir el umbral después de ver el exponente.** El umbral es un grado de libertad considerable. Fíjalo con una regla declarada y muestra la estimación con varios.

**Confundir distribución con escalamiento.** Que los tamaños de las ciudades sigan a Zipf y que sus patentes escalen superlinealmente con su población son afirmaciones distintas, con datos, pruebas y críticas distintas.

**Pasar del exponente al mecanismo.** «Encontramos una ley de potencia, luego hay ventaja acumulativa» omite al menos tres explicaciones rivales, incluida la de que la fuente registraba mejor lo grande.

## ✅ Autoevaluación y rúbrica

Imagina que te llega un artículo que anuncia una ley de potencia a partir de ocho fortunas. Sin releer la clase, escribe qué le contestarías, apoyándote en estas preguntas:

1. ¿Qué significa que una ley de potencia no tenga un tamaño característico?
2. ¿Para qué valores de $\alpha$ existe la media y para cuáles la varianza, y qué consecuencia tiene cada límite para un informe?
3. ¿Por qué un $R^2$ de 0,99 en escala doble logarítmica no prueba nada?
4. Nombra tres mecanismos que produzcan colas pesadas y un dato que ayude a distinguir entre dos de ellos.
5. Si $\beta = 0{,}85$ para kilómetros de calles, ¿qué ocurre con los kilómetros por habitante al duplicarse la población?
6. Vuelve al borrador de la investigadora del caso de apertura y reescribe su frase de modo que sea defendible.

Para valorar el veredicto del taller puedes usar esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Descripción de la cola | 20 % | Solo media | Mediana y participación de los mayores | Añade resultados con y sin el máximo |
| Estimación | 25 % | Pendiente por regresión | Máxima verosimilitud correcta | Tres umbrales con error estándar |
| Rivales | 25 % | Ninguno | Dos mecanismos | Dos mecanismos con dato discriminante disponible |
| Fuente y unidad | 15 % | No se discuten | Identifica umbral de registro o definición | Cuantifica su posible efecto |
| Veredicto | 15 % | Anuncia una ley sin reservas | Categoría justificada | Declara rango de validez y qué no puede extrapolarse |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - En una cola pesada, los valores enormes son mucho más comunes de lo que uno esperaría.
> - El promedio puede estar dominado por el caso más grande.
> - La mediana suele describir mejor lo típico.
> - El caso gigante no se borra por raro: suele ser parte central del fenómeno.
> - Una recta en un gráfico logarítmico no prueba que haya una ley de potencia.
>
> **Si te quedas con una sola idea:** cuando pocos casos se llevan casi todo, el promedio deja de hablar de la mayoría.
>
> 💡 **Tip:** Las fórmulas con exponentes se pueden saltar al comienzo. Quédate primero con la pregunta: ¿cuánto del total aporta el caso más grande?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Arcaute, E., Hatna, E., Ferguson, P., et al. (2015). *Constructing cities, deconstructing scaling laws*. Journal of the Royal Society Interface. — Sensibilidad de los exponentes a la definición de ciudad. Leer primero cómo se construyen las unidades.
- Bettencourt, L. M. A., Lobo, J., Helbing, D., et al. (2007). *Growth, innovation, scaling, and the pace of life in cities*. Proceedings of the National Academy of Sciences. — Formulación influyente del escalamiento urbano. Leer la tabla de exponentes preguntando qué se llamó ciudad en cada país.
- Broido, A. D., Clauset, A. (2019). *Scale-free networks are rare*. Nature Communications. — Aplicación a gran escala de pruebas estrictas. Leer la definición graduada de evidencia antes que el titular.
- Clauset, A., Shalizi, C. R., Newman, M. E. J. (2009). *Power-Law Distributions in Empirical Data*. SIAM Review. — La referencia metodológica central. Leer la receta de estimación y contraste y conservarla como lista de control.
- Gabaix, X. (1999). *Zipf's Law for Cities: An Explanation*. The Quarterly Journal of Economics. — Derivación desde crecimiento proporcional aleatorio. Leer el argumento verbal inicial antes que la demostración.
- Jefferson, M. (1939). *The Law of the Primate City*. Geographical Review. — Artículo breve sobre capitales desproporcionadas. Leer con un país latinoamericano en mente.
- Mitzenmacher, M. (2004). *A Brief History of Generative Models for Power Law and Lognormal Distributions*. Internet Mathematics. — Por qué muchos mecanismos dan colas parecidas. Leer las secciones sobre procesos multiplicativos.
- Newman, M. E. J. (2005). *Power laws, Pareto distributions and Zipf's law*. Contemporary Physics. — La mejor introducción a la matemática. Leer primero las secciones sobre identificación y momentos.
- Ortman, S. G., Cabaniss, A. H. F., Sturm, J. O., et al. (2014). *The Pre-History of Urban Scaling*. PLoS ONE. — Escalamiento en asentamientos prehispánicos. Leer preguntando cómo se estimaron población y superficie.
- Pareto, V. (1896). *Cours d'économie politique*. F. Rouge. — Origen de la regularidad en ingresos. Leer la discusión de la curva de los ingresos y de los datos fiscales empleados.
- Richardson, L. F. (1960). *Statistics of Deadly Quarrels*. Boxwood Press. — Compilación fundacional sobre tamaños de conflictos. Leer cómo se decide qué es un episodio y cuál es su magnitud.
- Simon, H. A. (1955). *On a Class of Skew Distribution Functions*. Biometrika. — El mecanismo de ventaja acumulativa en forma general. Leer la introducción, que enumera los fenómenos que se quería unificar.
- Zipf, G. K. (1949). *Human Behavior and the Principle of Least Effort*. Addison-Wesley. — Fuente de la regla rango-tamaño. Leer un capítulo empírico y separar lo que se observa de lo que se explica.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C018 · Matrices y redes sociales](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C076 · Procesos estocásticos y cadenas de Markov →](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
