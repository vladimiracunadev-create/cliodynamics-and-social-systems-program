<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C015 · Funciones logísticas y límites](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C017 · Desigualdad y concentración →](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C016 · Normalización e índices

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — las operaciones de normalización, ponderación y agregación son técnicas establecidas y sus propiedades se conocen; la validez de cualquier índice compuesto como medida de un concepto social es un asunto aparte y a menudo discutido.

![Dos consolas de mezcla con tres perillas deslizantes para hacinamiento, mortalidad infantil y escolarización; con pesos iguales gana el Barrio Alto como peor barrio y con mortalidad al 60 % gana el Puerto.](../../assets/diagramas/clases/C016.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se juntan varios indicadores distintos en un solo número, por ejemplo para hablar de bienestar o de estrés social. Para eso hay que ponerlos en la misma escala, decidir hacia dónde apunta cada uno y cuánto pesa. La clase muestra que el resultado parece un dato y en realidad es una construcción.
>
> **Piénsalo así.** Cuando eliges un celular juntas precio, batería y cámara en una sola impresión de «cuál es mejor». Si tu hermana le da más peso a la cámara, le gana otro modelo, con exactamente los mismos teléfonos.
>
> **Al terminar vas a poder** construir un índice sencillo, explicar cada decisión que lleva dentro y comprobar si el ranking cambia al cambiar los pesos.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1925 —seguimos en Puerto Ejemplo, ciudad **ficticia** con datos inventados— el municipio dispone por fin de fondos para un programa de vivienda, pero solo alcanza para empezar por un barrio. La ordenanza dice que se intervendrá primero «el barrio en peores condiciones». La oficina de estadística entrega tres indicadores para los cuatro barrios de la ciudad:

| Barrio (ficticio) | Personas por pieza | Mortalidad infantil, por mil nacidos | Niños escolarizados, % |
|---|---|---|---|
| Puerto | 3,2 | 240 | 40 |
| Alto | 4,0 | 200 | 30 |
| Estación | 2,4 | 260 | 55 |
| Centro | 1,6 | 120 | 80 |

Nadie duda de que el Centro es el que está mejor. Entre los otros tres, cada indicador nombra a un culpable distinto o casi. El Alto es el más hacinado y el menos escolarizado. La Estación tiene la mortalidad infantil más alta. El Puerto no es el peor en nada, pero es el segundo peor en todo.

En el concejo hay tres posiciones. La regidora que viene del magisterio propone promediar los tres indicadores con igual peso, después de llevarlos a una escala de cero a uno. Le sale primero el Alto. El médico municipal sostiene que un niño muerto no se compensa con nada y propone que la mortalidad infantil pese el 60 % del índice. Le sale primero el Puerto, después la Estación, y el Alto cae al tercer lugar. El ingeniero de obras argumenta que un programa *de vivienda* debe mirar el hacinamiento y nada más. Le sale primero el Alto, con mucha ventaja.

Los tres usaron los mismos datos, los tres calcularon bien y los tres pueden defender su criterio con razones serias. El diario local titula que el índice oficial ha sido manipulado. Es una acusación injusta y a la vez instructiva: no hubo manipulación, pero tampoco había un índice «oficial» anterior a la discusión sobre valores. **La elección de los pesos era la decisión política, escrita en notación aritmética.**

Antes de seguir, haz dos cosas. Elige tú los pesos y escribe en una línea por qué. Después pregúntate si los habrías elegido igual sin haber visto qué barrio gana con cada opción. La distancia entre ambas respuestas es el problema de esta clase.

## 🎯 Propósito

El diario se equivocó al hablar de manipulación, pero tenía razón en una cosa: el número que sale de un índice se parece mucho a un dato y, en cambio, es una construcción. Casi nada de lo que le interesa a la cliodinámica se mide con una sola variable. «Estrés social», «capacidad estatal», «complejidad», «bienestar»: para volverlos cantidades hay que juntar indicadores que están en unidades distintas, decidir hacia dónde apunta cada uno, ponerlos en una escala común, asignarles pesos y combinarlos con alguna regla. Cada una de esas decisiones se puede defender, y ninguna viene dada por los datos.

En esta clase vas a hacer las dos cosas que hace falta saber hacer con un índice. Una es construirlo de modo que cada elección quede escrita, justificada y reversible. La otra es recibir un índice ajeno (un ranking de países, un indicador de inestabilidad, una serie de «presión política») y averiguar cuánto de su resultado viene de los datos y cuánto de las decisiones de su autor. Para eso se usa el análisis de sensibilidad, que aquí aparece en su forma más simple y que volverá, aplicado a un modelo teórico completo, en [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md).

Al terminar, una frase como «el Barrio Alto era el más vulnerable de la ciudad en 1925» te hará preguntar: ¿bajo qué normalización?, ¿con qué pesos?, ¿respecto de qué conjunto de barrios?, ¿y cuánto habría que cambiar cada una de esas cosas para que la frase fuera falsa? Si la respuesta es «muy poco», lo que vale la pena publicar es justamente esa fragilidad.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Orientar** indicadores de modo que valores mayores signifiquen lo mismo en todos, y justificar cada inversión de signo.
2. **Normalizar** por mínimo y máximo, por puntuación típica y por rangos, y describir qué información conserva y qué destruye cada método.
3. **Agregar** indicadores con media aritmética y geométrica, y explicar qué supone cada una sobre la compensación entre dimensiones.
4. **Calcular** el peso crítico en el que se invierte el orden entre dos unidades.
5. **Detectar** la dependencia del índice respecto del conjunto de referencia, incluida la inversión de orden al añadir una unidad nueva.
6. **Ejecutar** un análisis de sensibilidad con pesos aleatorios y resumirlo en intervalos de posición.
7. **Redactar** la ficha técnica de un índice de modo que un tercero pueda reconstruirlo y discutirlo.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)). Conviene conocer el tratamiento de valores faltantes ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)). La media y la desviación estándar se definen donde se usan; su estudio sistemático está en [C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md).

## 🧩 Conceptos clave

**Índice compuesto.** Es un número por unidad (barrio, país, año) calculado a partir de varios indicadores a la vez, como la nota final de un ramo que mezcla pruebas, trabajos y asistencia. Lo que lo define son cinco decisiones que siempre existen, estén o no escritas: qué indicadores entran, hacia dónde apunta cada uno, cómo se normalizan, cuánto pesa cada uno y con qué regla se combinan. La tasa de mortalidad infantil sola puede ser un excelente termómetro de las condiciones de vida y, sin embargo, no es un índice compuesto, porque no junta dimensiones distintas.

**Orientación.** Antes de combinar, hay que ponerse de acuerdo en qué significa «alto». Si en un índice de estrés cuentas hacinamiento y escolarización sin invertir esta última, un barrio podría *mejorar* su puntuación de estrés escolarizando más niños, lo que es un absurdo. Se comprueba preguntando si, subiendo cualquier indicador con los demás fijos, el índice se mueve siempre en el mismo sentido conceptual.

**Normalización.** Es lo que haces para poder sumar peras con manzanas: llevar indicadores con unidades distintas a una escala común. Hay varias maneras. La de mínimo y máximo calcula $(x - \min)/(\max - \min)$ y deja todo entre 0 y 1; la puntuación típica calcula $(x - \bar x)/s$ y mide cuántas «desviaciones» se aleja cada dato del promedio; la de rangos reemplaza cada valor por su posición en la fila. No la confundas con cambiar la mortalidad de «por mil» a «por cien», que es una simple conversión de unidades: el resultado sigue teniendo las unidades de la variable original.

**Peso y tasa de sustitución.** El peso es el número por el que se multiplica cada indicador normalizado antes de sumarlos. Lo importante es lo que implica: en un índice aditivo, el cociente entre dos pesos dice cuántas unidades de un indicador compensan una unidad del otro, es decir, a qué precio estás dispuesto a canjear uno por otro. Por eso un peso no mide «importancia» en abstracto. Con normalización por mínimo y máximo, por ejemplo, si el rango de una variable se ensancha, su influencia efectiva baja aunque su peso nominal siga igual.

**Compensación.** Es cuánto puede un mal resultado en una dimensión taparse con uno bueno en otra. La media aritmética permite compensación total a una tasa constante; la geométrica la penaliza, y un cero en cualquier componente anula todo el índice; el mínimo no permite ninguna, porque solo cuenta la peor dimensión. Que un índice diga «incluye salud» no garantiza que un colapso sanitario se vea en él: con compensación total, una mejora educativa puede esconderlo.

**Análisis de sensibilidad.** Es preguntarle al índice: «si hubiera construido todo esto de otra manera igualmente defendible, ¿el resultado sería el mismo?». Se declara un conjunto de alternativas, se recalcula el índice con cada una y se muestra cómo se distribuye lo que importa, por ejemplo la posición de cada barrio. Ojo con la versión de pega: mostrar que el ranking apenas cambia al mover un peso de 0,33 a 0,34 no es un análisis de sensibilidad, porque la alternativa se eligió para que nada pudiera cambiar.

## 📖 Desarrollo

### Origen intelectual: números para gobernar

Los índices compuestos son hijos de una historia más larga, la de la estadística como instrumento de gobierno. Alain Desrosières mostró que las categorías y agregados estadísticos se construyen en un doble movimiento: son convenciones negociadas, con intereses detrás, y una vez estabilizadas funcionan como cosas sobre las que se puede discutir, comparar y decidir (Desrosières, 1993). Ninguna de las dos mitades anula a la otra. Un índice de precios es una convención y también restringe de manera muy real lo que se puede decir sobre los salarios.

El caso contemporáneo más influyente es el Índice de Desarrollo Humano, publicado por primera vez en el informe del Programa de las Naciones Unidas para el Desarrollo de 1990 (UNDP, 1990). Su propósito era explícitamente polémico: disputar al producto por habitante el monopolio de la comparación entre países, combinando salud, educación e ingreso. Desde entonces ha cambiado de fórmula, entre otras cosas pasando en 2010 de una media aritmética a una geométrica de sus tres dimensiones, un cambio que alteró las tasas de sustitución implícitas y generó una discusión técnica considerable (Klugman et al., 2011).

La proliferación posterior produjo sus propios críticos. Martin Ravallion llamó *mashup indices* a los índices que combinan indicadores sin que ni la teoría ni la práctica impongan disciplina sobre variables, funciones o pesos, y argumentó que sus usuarios suelen ignorar cuáles son las compensaciones que están aceptando (Ravallion, 2012). Del lado constructivo, la OCDE y el Centro Común de Investigación de la Comisión Europea publicaron un manual que ordena las etapas de construcción y exige análisis de incertidumbre y sensibilidad como parte del producto (OECD, 2008).

Para la historia cuantitativa hay además una aplicación directa: reconstruir índices de desarrollo humano hacia atrás, como ha hecho Leandro Prados de la Escosura para el periodo desde 1870, con decisiones explícitas sobre cómo tratar indicadores acotados como la esperanza de vida (Prados de la Escosura, 2015). Ese trabajo es útil para ver que las decisiones funcionales no son un apéndice: pueden cambiar la narración sobre brechas entre regiones.

### Mecanismo: cinco decisiones encadenadas

Un índice se produce en cinco pasos, y en cada uno alguien elige. El diagrama los ordena junto con la pregunta que corresponde a cada uno.

```mermaid
flowchart TD
    A["Concepto teórico"] --> B["1 · Selección de indicadores"]
    B --> C["2 · Orientación del signo"]
    C --> D["3 · Normalización y conjunto de referencia"]
    D --> E["4 · Pesos"]
    E --> F["5 · Regla de agregación"]
    F --> G["Puntaje y ranking"]
    G --> H{"¿Resiste alternativas defendibles?"}
    H -->|"Sí"| I["Informar el ranking con intervalos"]
    H -->|"No"| J["Informar la fragilidad y sus causas"]
    J --> K["Volver al concepto"]
    K --> B
```

Lo que el diagrama quiere subrayar es la flecha de retorno. Cuando el resultado depende críticamente de los pesos, el problema rara vez se resuelve afinando los pesos. Suele indicar que el concepto reúne cosas que no suben y bajan juntas (que no covarían), y que la pregunta debería partirse en dos: un índice de condiciones sanitarias y otro de condiciones habitacionales, por ejemplo.

La selección de indicadores es la decisión menos visible porque ocurre antes de la primera fórmula. Incluir dos variables casi redundantes duplica de hecho el peso de la dimensión que ambas miden. Si al índice de Puerto Ejemplo añadiéramos «personas por cama» junto a «personas por pieza», el hacinamiento pasaría de un tercio a la mitad del índice con pesos nominalmente iguales. Nadie habría decidido eso.

### Medición: tres normalizaciones y lo que cuesta cada una

La **normalización por mínimo y máximo**, para un indicador orientado de modo que más es peor, es

$$
z_i = \frac{x_i - \min_j x_j}{\max_j x_j - \min_j x_j},
$$

y para uno donde más es mejor, pero queremos un índice de estrés, se invierte: $z_i = (\max_j x_j - x_i)/(\max_j x_j - \min_j x_j)$. Tiene la ventaja de ser intuitiva: 0 es el mejor observado y 1 el peor. Sus costos son tres. Depende por entero de los dos valores extremos, de modo que un dato atípico comprime a todos los demás. Estira indicadores con poca variación real hasta que ocupen todo el intervalo: si la escolarización fuese 61 % en un barrio y 63 % en otro, esos dos puntos se convertirían en la diferencia entre 1 y 0. Y el puntaje de una unidad puede cambiar sin que la unidad cambie, porque cambió otra.

La **puntuación típica** resta la media y divide por la desviación estándar,

$$
z_i = \frac{x_i - \bar x}{s}, \qquad s = \sqrt{\frac{1}{n}\sum_j (x_j - \bar x)^2}.
$$

Aquí $\bar x$ es el promedio del conjunto y $s$ la desviación estándar, una medida de cuánto se dispersan los datos alrededor de ese promedio. Esta normalización usa todos los valores y no solo los extremos, y expresa cada dato en desviaciones respecto del promedio del conjunto. No está acotada, produce valores negativos —lo que la hace incompatible con una media geométrica sin transformación adicional— y sigue dependiendo del conjunto de unidades.

La **normalización por rangos** sustituye cada valor por su posición: 1 para el menor, 2 para el siguiente. Es resistente a atípicos y a errores de medición que no alteren el orden. A cambio destruye toda la información sobre distancias: una mortalidad de 260 contra 240 pesa lo mismo que una de 240 contra 120. En la terminología de Stevens vista en [C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md), degrada una escala de razón a una ordinal y después, al promediar rangos, la trata como si fuera de intervalo.

Hay una cuarta opción, a menudo la mejor para series históricas: **normalizar contra referencias externas fijas**. En lugar del mínimo y el máximo observados, se fijan de antemano dos valores con significado —por ejemplo, 0 por mil y 300 por mil para la mortalidad infantil— y se conservan para todas las unidades y todas las fechas. El índice gana comparabilidad temporal y deja de moverse cuando entra una unidad nueva. La elección de las referencias es discutible, pero se hace una vez y a la vista.

### Pesos y agregación: donde viven los valores

Con indicadores normalizados $z_{ik}$ y pesos $w_k \geq 0$ que suman 1, la media aritmética ponderada es

$$
I_i = \sum_k w_k z_{ik}
$$

y la geométrica, para componentes positivos (el símbolo $\prod$ significa «multiplicar todos»; es la versión multiplicativa de la suma, parecida a la raíz cuadrada del producto cuando hay dos componentes),

$$
G_i = \prod_k z_{ik}^{\,w_k}.
$$

La diferencia sustantiva es la compensación. Considera dos barrios hipotéticos, puntuados de 0 a 1 en bienestar en salud y en educación. El primero tiene 0,5 y 0,5; el segundo, 0,9 y 0,1. Con pesos iguales, la media aritmética les asigna 0,5 a ambos. La geométrica asigna 0,5 al primero y 0,3 al segundo. Elegir entre ellas es decidir si un desequilibrio grave es, en sí mismo, peor.

¿De dónde salen los pesos? Hay tres familias de respuestas. Los pesos **normativos** se fijan por deliberación, con expertos o con personas afectadas, y tienen la virtud de poner la decisión donde corresponde. Los pesos **estadísticos** se derivan de los datos, por ejemplo con componentes principales (una técnica que resume muchos indicadores en pocas combinaciones y da más peso a lo que más se mueve en conjunto); evitan una elección abierta a costa de identificar «importante» con «correlacionado», que son cosas distintas. El caso extremo de ese enfoque se audita en [C120](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md). Los pesos **iguales** se presentan a veces como ausencia de decisión, cuando son una decisión tan fuerte como cualquier otra y además dependen de cómo se hayan agrupado los indicadores. Greco y colaboradores ofrecen una revisión amplia de ponderación, agregación y robustez, con las propiedades de cada familia (Greco et al., 2019).

Hay un resultado de fondo que conviene conocer. Kenneth Arrow demostró que, cuando varios votantes ordenan unas alternativas, no existe una regla para fabricar el orden colectivo que cumpla a la vez un puñado de condiciones de apariencia inocua, entre ellas que el orden entre dos candidatos no cambie porque aparezca un tercero (Arrow, 1951). Si tratamos cada indicador como un «votante» que ordena barrios, un ranking compuesto hereda una versión del mismo problema. No implica que los índices sean inútiles. Implica que ciertas patologías, como que el orden entre dos barrios cambie al añadir un tercero, no son errores de programación que se puedan arreglar de una vez.

### Variantes: sensibilidad, de la pregunta puntual a la distribución

El análisis de sensibilidad tiene tres niveles de ambición. El primero es el **punto de inversión**: para dos unidades cuyo orden importa, se despeja el valor de un peso en el que empatan. Es barato, se hace a mano y produce una frase muy informativa: «el Alto queda por encima del Puerto mientras la mortalidad infantil pese menos de 48 %».

El segundo es el **barrido**: se mueve cada decisión por separado a sus alternativas defendibles y se tabula el ranking resultante. Muestra qué decisión es la que manda.

El tercero es el **análisis de incertidumbre global**: se muestrean simultáneamente pesos, normalizaciones y, en su caso, errores en los datos, y se reporta para cada unidad la distribución de posiciones. Saisana, Saltelli y Tarantola desarrollaron esta aproximación para indicadores compuestos y mostraron cómo atribuir la varianza del resultado a cada fuente de incertidumbre (Saisana et al., 2005). Su producto típico es un gráfico en el que cada unidad aparece con un intervalo de posiciones. A menudo revela una estructura tranquilizadora en los extremos y un centro completamente indeterminado.

Ese patrón sugiere una regla de redacción. Si un barrio es primero en el 95 % de las especificaciones, se puede decir que es el primero. Si es primero en el 40 %, segundo en el 35 % y tercero en el 25 %, la frase honesta es que pertenece a un grupo de tres que los datos no permiten ordenar.

### Frontera: índices en el tiempo e índices que se vuelven metas

La cliodinámica usa índices sobre todo en series temporales, y ahí aparecen dos problemas adicionales. El primero es la **fuga de futuro**. Si se normaliza una serie de 1825 a 2025 con el mínimo y el máximo de toda la serie, el valor asignado a 1880 depende de lo que ocurrió en 2010. Cuando ese índice se usa después para «predecir» una crisis de 1891, la predicción contiene información posterior a la crisis. La regla es ajustar la normalización solo con datos disponibles hasta la fecha, o usar referencias externas fijas. El problema general de la fuga de información se estudia en [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md).

El segundo es la **comparabilidad de componentes**. Un indicador de escolarización significa cosas distintas en 1840, cuando asistir dos años era mucho, y en 1980. Un índice de capacidad estatal que incluye kilómetros de telégrafo tendrá una caída espuria cuando llegue la radio. Mantener fija la fórmula no mantiene fijo el concepto.

Existe por último un problema que pertenece a la sociología de los números. Donald Campbell formuló la advertencia de que cuanto más se usa un indicador cuantitativo para tomar decisiones sociales, más expuesto queda a presiones que lo corrompen y más tiende a distorsionar el proceso que pretendía vigilar (Campbell, 1979). Si el programa de vivienda de Puerto Ejemplo se asigna por escolarización, habrá directores que inflen la matrícula o que dejen de inflarla. Para el historiador la consecuencia es de crítica de fuentes: una serie que fue meta administrativa en su época debe leerse como producto de esa meta.

## 🧮 Ejemplo trabajado

![Índice de estrés de tres barrios según el peso de la mortalidad infantil: el Puerto supera al Alto desde un peso de 48 % y la Estación supera al Alto desde 57,6 %.](../../assets/diagramas/clases/C016-ejemplo.svg)

Construyamos a mano el índice de estrés urbano del caso de apertura, con los datos **ficticios** de 1925, y averigüemos de qué depende la respuesta.

**Paso 1. Orientar.** Queremos que un valor mayor signifique más estrés. Personas por pieza y mortalidad infantil ya apuntan en esa dirección. La escolarización se invierte.

**Paso 2. Normalizar por mínimo y máximo.** El hacinamiento va de 1,6 a 4,0, un rango de 2,4. La mortalidad va de 120 a 260, un rango de 140. La escolarización va de 30 a 80, un rango de 50. Por ejemplo, para el Puerto:

$$
z_{\text{hac}} = \frac{3{,}2-1{,}6}{2{,}4} = 0{,}667, \quad z_{\text{mort}} = \frac{240-120}{140} = 0{,}857, \quad z_{\text{esc}} = \frac{80-40}{50} = 0{,}800.
$$

Repitiendo para los cuatro barrios se obtiene:

| Barrio | Hacinamiento | Mortalidad | Déficit escolar |
|---|---|---|---|
| Puerto | 0,667 | 0,857 | 0,800 |
| Alto | 1,000 | 0,571 | 1,000 |
| Estación | 0,333 | 1,000 | 0,500 |
| Centro | 0,000 | 0,000 | 0,000 |

Ya se ve un costo del método: el Centro aparece con estrés cero en todo, con 120 niños muertos por cada mil nacidos. El cero significa «el mejor de estos cuatro» y nada más.

**Paso 3. Agregar con pesos iguales, el criterio de la regidora.**

| Barrio | Índice | Posición |
|---|---|---|
| Alto | 0,857 | 1 |
| Puerto | 0,775 | 2 |
| Estación | 0,611 | 3 |
| Centro | 0,000 | 4 |

**Paso 4. Agregar con el criterio del médico.** Mortalidad 0,60 y 0,20 para cada uno de los otros dos:

$$
I_{\text{Puerto}} = 0{,}2(0{,}667) + 0{,}6(0{,}857) + 0{,}2(0{,}800) = 0{,}808.
$$

Del mismo modo, la Estación obtiene 0,767 y el Alto 0,743. El orden es ahora Puerto, Estación, Alto. **El barrio que era primero es tercero.**

**Paso 5. Encontrar el peso crítico.** Sea $w$ el peso de la mortalidad, y repártase $1-w$ por mitades entre los otros dos indicadores. Entonces

$$
I_{\text{Alto}}(w) = 0{,}571\,w + 1{,}000\,(1-w) = 1 - 0{,}429\,w,
$$

$$
I_{\text{Puerto}}(w) = 0{,}857\,w + 0{,}733\,(1-w) = 0{,}733 + 0{,}124\,w,
$$

donde 0,733 es el promedio de 0,667 y 0,800. Se igualan:

$$
1 - 0{,}429\,w = 0{,}733 + 0{,}124\,w \;\Longrightarrow\; w^{*} = \frac{0{,}267}{0{,}553} \approx 0{,}48.
$$

Toda la disputa entre la regidora y el médico sobre esos dos barrios se reduce a una pregunta: ¿debe la mortalidad infantil pesar más o menos del 48 % en este índice? Es una pregunta normativa, y ahora está formulada de manera que se puede debatir en público.

**Paso 6. Redactar el informe.** «Con normalización por mínimo y máximo sobre los cuatro barrios, el Centro es el de menor estrés bajo cualquier combinación de pesos positivos, porque obtiene el mejor valor en los tres indicadores. Entre Alto y Puerto el orden depende del peso de la mortalidad infantil: el Alto encabeza si es inferior a 48 % y el Puerto lo supera por encima. Los datos no deciden esa elección. Se recomienda que el concejo vote los pesos antes de conocer la tabla de resultados o, alternativamente, que trate a ambos barrios como grupo prioritario». La última recomendación es la que un análisis de sensibilidad suele comprar: menos precisión aparente y una decisión más defendible.

## 💻 Práctica en código

El programa toma los mismos datos **ficticios** y hace tres experimentos. Primero calcula el ranking con tres normalizaciones distintas, siempre con pesos iguales. Después muestrea 20.000 vectores de pesos de manera uniforme entre todas las combinaciones posibles y cuenta con qué frecuencia ocupa cada barrio el primer lugar. Por último añade un quinto barrio, un lazareto con hacinamiento extremo, y recalcula sin tocar ningún dato de los cuatro originales.

```python
import random, statistics as st

datos = {  # personas por pieza, mortalidad infantil, escolarizacion (ficticio)
    "Puerto": (3.2, 240, 40), "Alto": (4.0, 200, 30),
    "Estacion": (2.4, 260, 55), "Centro": (1.6, 120, 80),
}
signo = (1, 1, -1)

def normalizar(d, metodo):
    nombres = list(d)
    z = {b: [] for b in nombres}
    for k in range(3):
        x = [signo[k] * d[b][k] for b in nombres]
        if metodo == "minmax":
            v = [(a - min(x)) / (max(x) - min(x)) for a in x]
        elif metodo == "tipica":
            v = [(a - st.fmean(x)) / st.pstdev(x) for a in x]
        else:
            orden = sorted(x)
            v = [orden.index(a) + 1 for a in x]
        for b, val in zip(nombres, v):
            z[b].append(val)
    return z

def ranking(z, w):
    p = {b: sum(a * c for a, c in zip(v, w)) for b, v in z.items()}
    return sorted(p, key=p.get, reverse=True), p

iguales = (1/3, 1/3, 1/3)
for m in ("minmax", "tipica", "rangos"):
    orden, p = ranking(normalizar(datos, m), iguales)
    print(f"{m:7s}", "  ".join(f"{b} {p[b]:5.2f}" for b in orden))

rng = random.Random(16)
primero = {b: 0 for b in datos}
z = normalizar(datos, "minmax")
N = 20000
for _ in range(N):
    a, b = sorted((rng.random(), rng.random()))
    orden, _ = ranking(z, (a, b - a, 1 - b))
    primero[orden[0]] += 1
print("\nFrecuencia en primer lugar con pesos aleatorios:")
for b, n in primero.items():
    print(f"  {b:9s} {100*n/N:5.1f} %")

con_lazareto = dict(datos, Lazareto=(14.0, 250, 35))
orden, p = ranking(normalizar(con_lazareto, "minmax"), iguales)
print("\nCon un quinto barrio:", "  ".join(f"{b} {p[b]:.3f}" for b in orden))
```

La primera parte muestra cuánto y cuánto no cambia el ranking con la normalización, con pesos iguales. Compara los puntajes de Alto y Puerto en cada línea: la distancia entre ambos es distinta según el método, porque cada uno traduce de otro modo la ventaja del Puerto en hacinamiento y la del Alto en mortalidad.

La segunda parte es un análisis de incertidumbre en miniatura. El Centro nunca es primero en estrés, como estaba garantizado. Los otros tres se reparten el primer lugar, cada uno en una fracción apreciable de los casos. Si alguien presenta uno de ellos como «el peor barrio de la ciudad» sin declarar sus pesos, ahora tienes un número con el cual contestarle.

La tercera parte es la más contraintuitiva. Al entrar el lazareto, con 14 personas por pieza, el rango del hacinamiento se multiplica por cinco y la ventaja del Alto en esa variable se encoge hasta casi desaparecer. **El Puerto pasa por delante del Alto sin que haya cambiado un solo dato de ninguno de los dos.** Repite ese experimento con la puntuación típica y después con referencias externas fijas, que tendrás que programar, y comprueba cuál de los tres procedimientos es inmune.

## ⚖️ Qué sostiene la evidencia y qué no

Lo formal no se discute. La normalización por mínimo y máximo depende de los extremos, la media aritmética admite compensación total, y existe un peso de inversión cuando ninguna de las dos unidades domina a la otra en todos los indicadores. Y cuando una sí la domina, ningún vector de pesos positivos puede invertir su orden en un índice aditivo.

También hay buena evidencia de que los rankings compuestos de uso público pueden ser muy sensibles a decisiones de construcción, sobre todo en la parte media de la tabla. Está documentado con análisis de incertidumbre sobre índices reales (Saisana et al., 2005) y es parte de la justificación de los protocolos del manual de la OCDE (OECD, 2008). Un poco más tibia es la afirmación de que índices simples pueden capturar diferencias históricas gruesas en condiciones de vida que el producto por habitante deja escapar: las reconstrucciones de desarrollo humano de larga duración muestran trayectorias que se separan de las del ingreso en periodos importantes (Prados de la Escosura, 2015), aunque la magnitud depende de decisiones funcionales que sus propios autores discuten.

Donde hay una discusión abierta es en si vale la pena agregar. Una posición sostiene que un índice comunica, moviliza atención y obliga a explicitar prioridades que de otro modo operarían sin examen. La crítica responde que la agregación destruye justo la información que importaba para decidir, que sus compensaciones implícitas pueden ser moralmente inaceptables (por ejemplo, valorar de manera distinta un año de vida según el ingreso del país) y que un tablero de indicadores sin agregar sirve mejor (Ravallion, 2012). Hay posiciones intermedias, como los enfoques de conteo, que identifican privaciones por dimensión antes de agregar (Alkire y Foster, 2011).

Hay, finalmente, cosas que ni el mejor análisis permite afirmar. Que un índice resista el análisis de sensibilidad no lo valida: robustez y validez son propiedades distintas, y un índice de «virtud cívica» construido con tres indicadores de consumo de cerveza puede ser admirablemente estable ante cambios de pesos. Y no se puede leer en términos de cantidad los puntajes normalizados: que el Alto tenga 0,857 y la Estación 0,611 no significa que el primero sufra un 40 % más de estrés. El cero es convencional, la escala depende del conjunto y los cocientes entre puntajes no tienen interpretación.

## 🌎 Desde Chile y América Latina

América Latina ha sido uno de los laboratorios más activos de medición compuesta de la privación. Antes de que se generalizaran los índices internacionales de pobreza multidimensional, la región usó ampliamente el método de necesidades básicas insatisfechas, promovido desde la CEPAL, que clasifica hogares según carencias en vivienda, servicios, hacinamiento, escolaridad y capacidad económica. Más recientemente, Chile incorporó a la encuesta CASEN una medición oficial de pobreza multidimensional emparentada con el método de Alkire y Foster, que cuenta privaciones ponderadas por hogar y fija un umbral a partir del cual el hogar se considera pobre (Alkire y Foster, 2011).

El diseño por conteo ilustra bien varias ideas de la clase. Tiene dos capas de umbrales: uno por indicador, que decide cuándo hay privación, y otro global, que decide cuántas privaciones hacen pobreza. Ambos son decisiones y ambos mueven la cifra nacional. Además, cuando se amplían o redefinen las dimensiones entre una edición y otra de la medición, la serie deja de ser comparable sin un recálculo hacia atrás. Quien encuentre un salto en una serie latinoamericana de pobreza multidimensional debe preguntar primero qué cambió en el cuestionario.

Para trabajo histórico chileno, la dificultad principal es la disponibilidad desigual de componentes. Las series largas compiladas para el país permiten construir índices nacionales de condiciones de vida para buena parte de los siglos XIX y XX (Díaz et al., 2016), pero la desagregación provincial o comunal es mucho más irregular, y algunos indicadores aparecen precisamente cuando el Estado empieza a preocuparse por el problema que miden. Un índice provincial de 1900 construido «con lo que hay» tenderá a describir mejor las provincias con más burocracia.

Hay, finalmente, una cuestión sobre quién fija los pesos. Un índice de bienestar aplicado a comunidades mapuche, aymara o rapanui que puntúe como privación formas de vivienda, de tenencia o de educación propias de esas comunidades convierte una diferencia cultural en un déficit. La orientación del signo, que parecía la decisión más técnica de la lista, puede ser la más política. [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) trata el problema de la soberanía sobre esos datos.

## 🛠️ Taller y ejercicios

**Taller: auditar un ranking.** Elige un índice compuesto publicado que ofrezca sus componentes (un índice internacional, uno regional o uno de una investigación histórica). Reconstruye las cinco decisiones, recalcular el puntaje de al menos seis unidades, busca el par de unidades vecinas en el ranking cuyo orden sea más fácil de invertir y calcula el peso de inversión. El producto es una ficha técnica de una página más un párrafo titulado «Qué frases autoriza este índice y cuáles no». Una buena prueba es dejar la ficha de lado un par de días y comprobar que tú misma puedes reproducir los seis puntajes solo con lo escrito. Si lo haces con otras personas, intercambien fichas y reprodúzcanlas.

**Ejercicio 1 (básico).** Cinco provincias ficticias tienen 12, 15, 18, 21 y 34 soldados por cada mil habitantes. Normaliza por mínimo y máximo. ¿Qué le ocurre a la separación entre las cuatro primeras si la quinta tuviera 112 en lugar de 34?

<details>
<summary>Solución</summary>

Con máximo 34 el rango es 22 y los valores son 0; 0,136; 0,273; 0,409 y 1. Con máximo 112 el rango es 100 y los valores pasan a 0; 0,03; 0,06; 0,09 y 1. Las cuatro primeras provincias, cuyos datos no cambiaron, quedan comprimidas en menos de una décima del intervalo. En un índice con otros componentes, esta variable dejaría prácticamente de distinguir entre ellas.

</details>

**Ejercicio 2 (básico-intermedio).** Dos ciudades ficticias tienen puntajes de bienestar en salud, educación y vivienda de (0,60; 0,60; 0,60) y (0,95; 0,85; 0,10). Calcula la media aritmética y la geométrica con pesos iguales. ¿Cuál queda primero con cada una?

<details>
<summary>Solución</summary>

Aritmética: 0,600 y $1{,}90/3 \approx 0{,}633$; gana la segunda. Geométrica: 0,600 y $\sqrt[3]{0{,}95 \times 0{,}85 \times 0{,}10} = \sqrt[3]{0{,}08075} \approx 0{,}432$; gana la primera. La elección de la regla de agregación equivale a decidir si una vivienda pésima puede compensarse con buena salud y buena educación.

</details>

**Ejercicio 3 (intermedio).** Con los valores normalizados del ejemplo trabajado, encuentra el peso de la mortalidad en el que la Estación supera al Alto, manteniendo el resto del peso repartido por mitades entre hacinamiento y déficit escolar.

<details>
<summary>Solución</summary>

El promedio de hacinamiento y déficit escolar es 0,4167 para la Estación y 1,000 para el Alto. Entonces $I_E(w) = w + 0{,}4167(1-w) = 0{,}4167 + 0{,}5833w$ e $I_A(w) = 0{,}571w + (1-w) = 1 - 0{,}429w$. Igualando: $1{,}0123w = 0{,}5833$, de donde $w \approx 0{,}576$. Con la mortalidad pesando más de 57,6 %, la Estación queda por encima del Alto. Esto es coherente con el 60 % del médico, que daba 0,767 contra 0,743.

</details>

**Ejercicio 4 (intermedio-avanzado).** Demuestra que, en un índice aditivo con pesos estrictamente positivos y normalización por mínimo y máximo, si la unidad $A$ tiene un valor orientado mayor que la unidad $B$ en todos los indicadores, ningún vector de pesos puede poner a $B$ por encima de $A$. Explica después por qué esto no impide que un índice dominado sea mala guía de política.

<details>
<summary>Solución</summary>

La normalización por mínimo y máximo es estrictamente creciente en cada indicador orientado, de modo que $z_{Ak} > z_{Bk}$ para todo $k$. Entonces $I_A - I_B = \sum_k w_k(z_{Ak} - z_{Bk})$ es una suma de términos estrictamente positivos, y por tanto positiva. Sin embargo, la dominancia se refiere a los indicadores incluidos. Si se omitió la variable relevante para la intervención —por ejemplo, el riesgo de inundación cuando el programa es de drenaje— $B$ puede ser el lugar donde actuar aunque $A$ lo domine en todo lo medido.

</details>

**Ejercicio 5 (avanzado).** Un equipo construye un índice anual de «presión política» para 1825-2025, normalizando cada componente con el mínimo y el máximo de toda la serie, y afirma que el índice superaba 0,8 antes de cada crisis mayor. Identifica el problema, propón dos correcciones y predice qué podría ocurrir con la afirmación.

<details>
<summary>Solución</summary>

El valor asignado a cualquier año depende de extremos que pueden haber ocurrido después, de modo que un observador de la época no habría podido calcular el índice: hay fuga de información futura. Corrección primera: normalizar en cada año $t$ solo con datos de 1825 a $t$, con un periodo inicial de calentamiento. Corrección segunda: fijar referencias externas antes de mirar la serie. La afirmación puede sobrevivir, debilitarse por falsas alarmas tempranas (cuando el máximo histórico aún es bajo, valores modestos se normalizan cerca de 1) o desaparecer si los picos eran altos solo en comparación con un máximo conocido después.

</details>

## ⚠️ Errores frecuentes

**Olvidar invertir un indicador.** Parece imposible y pasa seguido, sobre todo cuando el índice tiene treinta componentes. Un control simple es correlacionar cada componente orientado con el índice final y mirar con lupa todo signo inesperado.

**Presentar pesos iguales como neutralidad.** Pesos iguales dependen de cuántos indicadores se hayan asignado a cada dimensión: con cuatro variables educativas y una sanitaria, esa igualdad nominal significa un 80 % para educación.

**Leer cocientes entre puntajes normalizados.** «Dos veces más vulnerable» no tiene sentido cuando el cero lo fija la mejor unidad de la muestra.

**Poner un cero donde falta el dato.** Un componente sin dato convertido en cero puede hacer que la provincia peor documentada parezca la más sana o la más enferma, según la orientación. La política de faltantes es una sexta decisión y tiene que figurar en la ficha.

**Elegir los pesos mirando el resultado.** Basta probar unas pocas combinaciones para que el caso favorito quede primero. Los pesos se fijan antes, o se reporta la distribución completa.

**Correlacionar un índice con uno de sus propios componentes.** Descubrir que la «capacidad estatal» se asocia con la recaudación no informa nada si la recaudación es un tercio del índice de capacidad.

## ✅ Autoevaluación y rúbrica

Imagina que una amiga que trabaja en el municipio te pregunta cómo se decide cuál es «el peor barrio». Sin releer, respóndele por escrito y apóyate en estas preguntas:

1. ¿Cuáles son las cinco decisiones que definen un índice compuesto?
2. ¿Por qué el puntaje de un barrio puede cambiar sin que cambie ningún dato de ese barrio?
3. ¿Qué diferencia sustantiva hay entre agregar con media aritmética y con media geométrica?
4. ¿Qué información entrega un peso de inversión que no entrega el ranking?
5. Da un ejemplo de índice robusto e inválido.
6. Revisa los pesos que elegiste en el caso de apertura. ¿Qué barrio produce tu elección y la mantendrías?

Para revisar la ficha técnica del taller puedes usar esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reconstrucción de decisiones | 25 % | Describe solo los componentes | Las cinco decisiones explícitas | Añade faltantes y conjunto de referencia |
| Reproducibilidad | 20 % | No se puede recalcular | Seis puntajes reproducidos | Reproducidos a mano por otra persona |
| Sensibilidad | 30 % | Ausente | Un peso de inversión correcto | Barrido de normalización y de pesos |
| Validez conceptual | 15 % | Da por buena la etiqueta | Discute qué queda fuera | Propone una prueba de validez independiente |
| Redacción | 10 % | Lectura cardinal o ranking sin reservas | Frases autorizadas y no autorizadas | Propone cómo informar grupos en vez de posiciones |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un índice combina varios indicadores con reglas que alguien eligió.
> - Antes de combinar hay que orientarlos: que «más alto» signifique lo mismo en todos.
> - Normalizar es llevarlos a una escala común.
> - Dar el mismo peso a todo también es una decisión.
> - Conviene mostrar qué pasa con el resultado si se usan otros pesos.
>
> **Si te quedas con una sola idea:** un índice es una opinión con decimales, así que muestra con qué decisiones lo armaste.
>
> 💡 **Tip:** Haz el ejercicio a mano con tres comunas inventadas y dos indicadores. En diez minutos se entiende todo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Alkire, S., Foster, J. (2011). *Counting and multidimensional poverty measurement*. Journal of Public Economics. — Método de conteo con doble umbral. Leer primero la definición de identificación de la pobreza y preguntar qué decisiones quedan en manos del analista.
- Arrow, K. J. (1951). *Social Choice and Individual Values*. John Wiley & Sons. — Fundamento de la dificultad general para agregar ordenamientos. Leer el enunciado de las condiciones antes que la demostración.
- Campbell, D. T. (1979). *Assessing the impact of planned social change*. Evaluation and Program Planning. — Formulación clásica de la corrupción de indicadores usados para decidir. Leer la sección sobre indicadores y pensar qué series históricas fueron metas.
- Desrosières, A. (1993). *La politique des grands nombres: Histoire de la raison statistique*. La Découverte. — Historia de la estadística como convención y herramienta de gobierno (hay traducción al castellano). Leer la introducción con la pregunta de qué hace estable a un agregado.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras. Historical Statistics*. Ediciones UC. — Componentes para un índice histórico chileno. Revisar qué series de salud y educación empiezan en qué fecha.
- Greco, S., Ishizaka, A., Tasiou, M., et al. (2019). *On the Methodological Framework of Composite Indices: A Review of the Issues of Weighting, Aggregation, and Robustness*. Social Indicators Research. — Revisión técnica amplia. Leer la sección de ponderación primero.
- Klugman, J., Rodríguez, F., Choi, H.-J. (2011). *The HDI 2010: new controversies, old critiques*. The Journal of Economic Inequality. — Discusión del cambio de fórmula del IDH. Leer la parte sobre agregación y tasas de sustitución.
- OECD (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing. — Protocolo de referencia por etapas. Usar la lista de pasos como guía para la ficha del taller.
- Prados de la Escosura, L. (2015). *World Human Development: 1870–2007*. Review of Income and Wealth. — Índice histórico de larga duración. Leer cómo se tratan los indicadores acotados y qué cambia con ello.
- Ravallion, M. (2012). *Mashup Indices of Development*. The World Bank Research Observer. — La crítica más directa a los índices sin disciplina teórica. Leer preguntando qué defensa podría hacerse del IDH frente a ella.
- Saisana, M., Saltelli, A., Tarantola, S. (2005). *Uncertainty and sensitivity analysis techniques as tools for the quality assessment of composite indicators*. Journal of the Royal Statistical Society: Series A. — Análisis de incertidumbre global aplicado a rankings. Leer los gráficos de posiciones antes que la técnica.
- UNDP (1990). *Human Development Report 1990*. Oxford University Press. — Documento fundacional del IDH. Leer la justificación de las tres dimensiones y compararla con la fórmula.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C015 · Funciones logísticas y límites](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C017 · Desigualdad y concentración →](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
