<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C115 · Desastres, terremotos y capacidad estatal en Chile](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C117 · Orígenes coloniales del desarrollo: Acemoglu, Johnson, Robinson y Albouy →](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
<!-- /nav -->

# C116 · Dioses moralizantes: publicación, retractación y debate

> **Bloque:** [B16 · Replicaciones y controversias](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — el artículo de 2019 fue retractado por sus autores en 2021 y la secuencia temporal entre complejidad social y religión moralizante sigue en disputa entre equipos que usan datos parcialmente comunes.

![La creencia puede existir siglos antes de que haya textos que la registren: si el silencio se codifica como cero, los dioses parecen llegar con la escritura](../../assets/diagramas/clases/C116.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un artículo famoso que dijo que los dioses que castigan la mala conducta aparecieron después de que las sociedades se volvieran complejas, y que terminó retractado. El problema estuvo en gran parte en cómo se trataron los datos que faltaban. La clase te pone a revisarlo como árbitro.
>
> **Piénsalo así.** Imagina que revisas el álbum de fotos de tu familia y concluyes que nadie fue a la playa antes de que compraran la primera cámara. Lo que empezó en esa fecha fueron las fotos. Los paseos pueden ser mucho más antiguos.
>
> **Al terminar vas a poder** evaluar una afirmación del tipo «esto vino antes que aquello» y detectar cuándo un «no sabemos» se convirtió en un «no existía».
<!-- /intro -->

## 🏛️ Caso de apertura

Imagina que eres árbitro y que te llega, en 2018, un manuscrito con esta arquitectura. Los autores han reunido información codificada sobre varios cientos de unidades sociedad-tiempo, distribuidas en 30 regiones del mundo y a lo largo de unos diez milenios. Para cada unidad disponen de un índice de complejidad social construido a partir de decenas de variables (población, territorio, jerarquías, infraestructura, sistemas de información) y de una variable de resultado: la presencia de castigo sobrenatural de las faltas morales, ya sea por dioses moralizantes o por mecanismos impersonales del tipo karma. Alinean cada serie regional en torno a la primera aparición registrada de esa creencia y preguntan qué pasó con la complejidad antes y después.

El gráfico central es persuasivo. La complejidad sube con fuerza en los siglos *anteriores* a la primera aparición de los dioses moralizantes y sube mucho más lentamente después. El resumen concluye que los dioses moralizantes no fueron un requisito para la evolución de sociedades complejas, aunque podrían haber ayudado a sostener imperios multiétnicos una vez que estos existían. Añade un corolario llamativo: esas creencias tienden a aparecer una vez que las sociedades superan un umbral poblacional del orden de un millón de personas.

Antes de seguir leyendo, anota por escrito qué pedirías a los autores. Es un ejercicio incómodo, porque el lector que conoce el desenlace cree que habría visto el problema. Considera, sin embargo, lo que había a favor: un equipo interdisciplinario, una base de datos construida durante años con consulta a especialistas, una pregunta teóricamente importante, una revista de máxima exigencia y un patrón visualmente nítido.

Ahora añade un dato que no estaba en el resumen. Según el recuento que hicieron después Bret Beheim y sus coautores, una mayoría de los valores de la variable de resultado —alrededor del 61 %— no estaban codificados ni como presencia ni como ausencia: eran desconocidos, y en el análisis se trataron como ausencia del rasgo. Añade un segundo dato: la primera aparición registrada de un dios moralizante tiende a coincidir con la disponibilidad de textos capaces de atestiguarla, y la escritura es a su vez uno de los componentes del índice de complejidad.

Con esas dos piezas, el mismo gráfico admite otra lectura: la complejidad (que incluye la escritura) crece, en algún momento hay textos, y en ese momento se vuelve *posible* registrar qué pensaba la gente sobre sus dioses. La precedencia podría estar describiendo la historia de la evidencia y no la historia de la religión. Toda la clase consiste en aprender a formular esa sospecha con precisión y a saber qué haría falta para resolverla.

## 🎯 Propósito

La sospecha con la que terminó el caso no es hipotética. El manuscrito existió: lo firmó un equipo grande, apoyado en la base de datos Seshat, y apareció en *Nature* (Whitehouse et al., 2019). De ser cierto lo que decía, una de las ideas más influyentes de la ciencia cognitiva de la religión, la de que los «grandes dioses» hicieron posible cooperar entre desconocidos, quedaba muy dañada en su versión causal fuerte. Dos años después, tras críticas centradas sobre todo en cómo se habían tratado los valores faltantes, el artículo fue retractado.

El problema que vas a aprender a resolver se enuncia en una línea: **¿cómo sabes que A ocurrió antes que B, si tu única noticia de B es que alguien lo dejó por escrito?** Vas a distinguir un «no existía» de un «no sabemos», a calcular qué se puede afirmar todavía cuando la mitad de una serie está en blanco y a descubrir qué dato valdría la pena salir a buscar.

Importa mucho más allá de la religión. La misma trampa espera a quien quiera fechar la primera burocracia, la primera moneda, la primera caballería o la primera protesta urbana: en todos esos casos el silencio de las fuentes invita a escribir un cero, y ese cero puede fabricar una secuencia causal entera a partir de la historia de la escritura. Este es el primero de los cinco arbitrajes del bloque, y empezamos por él porque el proceso completo, del artículo a la retirada, quedó a la vista.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Reconstruir** la cadena de inferencia del artículo de 2019, desde la celda codificada hasta la frase del resumen, señalando qué supuesto sostiene cada eslabón.
2. **Distinguir** entre datos faltantes completamente al azar, al azar condicional y no al azar, y clasificar ejemplos históricos en esas categorías.
3. **Demostrar con una simulación** cómo la recodificación de faltantes como ausencias puede producir una precedencia temporal espuria.
4. **Calcular** cotas de identificación parcial para la fecha de aparición de un rasgo cuando parte del registro es desconocido.
5. **Separar** la crítica de datos, la crítica de constructo y la crítica de diseño, y asignar a cada una la evidencia que podría resolverla.
6. **Redactar** un dictamen de arbitraje que recomiende aceptar, revisar o rechazar con razones verificables.
7. **Evaluar** qué estándares de publicación (datos abiertos, código, registro de decisiones) hicieron posible la corrección.

**Prerrequisitos:** Seshat y codificación histórica ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)), valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Es muy recomendable haber visto el problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)) y la clase sobre religión, rituales y dioses moralizantes ([C098](../B13-evolucion-cultural-y-seleccion-multinivel/C098-religion-rituales-y-dioses-moralizantes.md)), que presenta la teoría sustantiva; aquí nos concentramos en la controversia como caso de auditoría.

## 🧩 Conceptos clave

**Valor faltante informativo.** Es una celda vacía cuyo vacío, por sí mismo, te dice algo. Si de una sociedad sin escritura no sabemos en qué dioses creía, el hueco no cayó ahí por casualidad: cayó ahí *porque* no había escritura. Lo reconoces haciendo una prueba sencilla: intenta adivinar qué celdas están vacías usando otras columnas (antigüedad, presencia de escritura, cuánto se ha excavado). Si aciertas bastante mejor que lanzando una moneda, los faltantes son informativos. Compáralo con un archivero que derrama café sobre un 5 % de fichas al azar: también pierdes datos, pero la pérdida no sabe nada de la historia.

La estadística distingue tres situaciones, y conviene que tengas los tres nombres. Un dato falta **completamente al azar** cuando el hueco no depende de nada (el café). Falta **al azar condicional** cuando depende de algo que sí tienes anotado, y dentro de cada grupo ya es azar (faltan más datos en sociedades sin escritura, pero sabes cuáles tenían escritura). Y falta **no al azar** cuando depende del propio valor que no ves (un cronista calla las rebeliones que triunfaron contra su patrón). La primera situación solo te quita precisión, la segunda puede corregirse con supuestos y la tercera puede darte la respuesta equivocada con toda seguridad.

**Recodificación a cero.** Es cambiar «no sabemos» por «no existía». En la práctica suele ser una línea de código que toma cada `NA` (la marca que usan los programas para un dato ausente) y escribe un 0 antes de estimar nada. No toda ausencia codificada es culpable de esto. Si en una ciudad muy excavada, con metales bien conservados, no aparece una sola moneda, decir «no había moneda acuñada» es razonable, porque habrías encontrado algo de haberlo. La pregunta que separa ambos casos es siempre la misma: ¿hay un argumento de que, si hubiera existido, lo habríamos visto?

**Precedencia temporal.** «A precede a B» quiere decir que A empezó antes que B. Parece trivial hasta que notas que casi nunca conoces la fecha en que algo empezó, solo la fecha de su primera huella conservada. Imagina que A se graba en piedra y B se cuenta alrededor del fuego: encontrarás A primero aunque B tenga mil años más. Por eso una precedencia está establecida solo si se sostiene para todas las fechas compatibles con la evidencia, o con una probabilidad que declaras junto con tu modelo de cómo se dejan las huellas.

**Identificación parcial.** Es la idea de que, cuando no puedes saber un número, a menudo sí puedes saber entre qué valores está. Si la última noche que viste el auto en la calle fue el lunes y la primera mañana que faltó fue el viernes, no sabes cuándo se lo llevaron, pero sabes que fue entre lunes y viernes. Con datos históricos se hace igual: rellenas los huecos de todas las maneras admisibles y anotas el resultado mínimo y el máximo, que son las **cotas** (Manski, 2003). Se confunde con imputar, que es rellenar los huecos con *un* valor razonable. La imputación te entrega un intervalo estrecho, pero esa estrechez la puso el supuesto.

**Validez de constructo.** Es la pregunta de si la columna mide lo que dice su encabezado. Un «constructo» es el concepto de la teoría, aquí «dios moralizante»; la variable es lo que alguien pudo anotar. Piensa en dos deidades: una vigila si engañas a tu vecino en el mercado y la otra solo castiga a quien jura en falso contra el rey. Si ambas reciben un 1, la columna reúne dos mecanismos que predicen cosas distintas sobre la cooperación. Se pone a prueba viendo si dos equipos, con el mismo manual, codifican igual los mismos casos, y si la variable se comporta como se espera en casos donde ya se sabe la respuesta.

**Retractación.** Es la retirada formal de un artículo, pedida por la revista o por los propios autores. El texto no desaparece: queda accesible, marcado, con un aviso que explica por qué se retira. No es lo mismo que una fe de erratas, que corrige una tabla y deja en pie las conclusiones, ni es lo mismo que una acusación de fraude. Se puede retractar un trabajo honesto por un error de análisis, y en este caso nadie ha establecido fraude.

## 📖 Desarrollo

### Origen intelectual: por qué alguien querría datar a los dioses

La idea de que la creencia en vigilantes sobrenaturales sostiene el orden social es antiquísima, pero su forma científica reciente es de finales del siglo XX y comienzos del XXI. Los estudios comparativos con muestras etnográficas habían encontrado una asociación entre tamaño o estratificación de las sociedades y presencia de «dioses altos moralizantes»; el trabajo de Frans Roes y Michel Raymond (Roes y Raymond, 2003) es una referencia habitual de esa línea. Ara Norenzayan sistematizó la hipótesis en *Big Gods* (Norenzayan, 2013): la selección cultural habría favorecido creencias en agentes omniscientes, interesados en la moral y capaces de castigar, porque los grupos que las adoptaban podían sostener cooperación entre no parientes a escalas mayores. Dominic Johnson desarrolló un argumento emparentado sobre el castigo sobrenatural en *God Is Watching You* (Johnson, 2016).

Conviene reconstruir la hipótesis en su versión más fuerte, porque admite al menos tres lecturas. La primera es **causal de umbral**: sin grandes dioses no se cruza hacia sociedades grandes. Predice precedencia estricta de la religión moralizante respecto del salto de escala. La segunda es **coevolutiva**: creencias y escala se refuerzan mutuamente, con formas débiles de castigo sobrenatural presentes antes y formas plenas consolidándose después. Predice correlación y retroalimentación, pero no una secuencia limpia. La tercera es **de estabilización**: la escala puede alcanzarse por otras vías (guerra, extracción, coerción) y la religión moralizante reduce la probabilidad de fragmentación posterior. Predice un efecto sobre la *duración* más que sobre el crecimiento, algo que se estudia con herramientas como las de [C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md).

Un árbitro debe exigir que el manuscrito diga cuál de las tres está contrastando, porque un resultado de precedencia inversa perjudica mucho a la primera, poco a la segunda y casi nada a la tercera. Parte del ruido posterior provino de que el titular público se leyó contra «la hipótesis de los grandes dioses» en bloque.

Antes de 2019 ya había resultados con otro diseño. Joseph Watts y colaboradores (Watts et al., 2015) trabajaron con sociedades austronesias y con métodos filogenéticos, es decir, usaron el árbol de parentesco entre sus lenguas para inferir qué rasgos tenían los antepasados comunes y en qué orden aparecieron, como un biólogo con un árbol de especies. Con eso reportaron que el castigo sobrenatural en sentido amplio tendía a preceder a la complejidad política, mientras que los dioses altos moralizantes no. Es decir, la distinción entre formas de castigo sobrenatural ya estaba planteada como decisiva.

### El diseño de 2019

El artículo de Harvey Whitehouse, Pieter François, Patrick Savage y numerosos coautores, incluido Peter Turchin, se tituló «Complex societies precede moralizing gods throughout world history». Su insumo fue Seshat, cuya lógica de codificación se estudia en [C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md): equipos de asistentes e investigadores traducen la literatura especializada a variables para polidades en ventanas temporales, con revisión de expertos y con códigos que distinguen presencia, ausencia, presencia inferida, ausencia inferida, desconocido y desacuerdo.

El análisis tenía cuatro pasos. Primero, resumir la complejidad social en una medida sintética (la construcción de esa medida es en sí misma materia de controversia y ocupa [C120](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md)). Segundo, construir la variable de castigo sobrenatural moralizante. Tercero, identificar para cada región la primera unidad temporal con presencia del rasgo y alinear las series en torno a ese momento. Cuarto, comparar el cambio de complejidad antes y después.

El diseño tiene virtudes reales. Es longitudinal: sigue a una misma región a lo largo de los siglos. Buena parte de la evidencia anterior era transversal, una foto de muchas sociedades distintas en un mismo momento, que puede decirte que las grandes suelen tener grandes dioses pero nunca qué llegó primero. Formula una predicción que podía salir mal para alguna de las partes. Y publicó datos y código, condición sin la cual esta clase no existiría. Pero cada paso contiene una decisión que un árbitro debe interrogar. ¿Qué ocurre con las regiones donde el rasgo está presente desde la primera unidad codificada, para las que no hay «antes»? ¿Qué ocurre con aquellas donde nunca aparece en la ventana observada? A esas se las llama censuradas por la derecha: sabemos que hasta la última fecha no se había registrado, y ahí se nos acaba la película. ¿Qué valor recibe la variable de resultado en los siglos sin información? ¿Puede el predictor (complejidad, que contiene escritura) causar mecánicamente la *observación* del resultado?

El siguiente diagrama ordena la cadena y marca dónde puede entrar el sesgo.

```mermaid
flowchart TD
    A[Creencias efectivas en el pasado] --> B[Huellas producidas]
    B --> C[Huellas conservadas]
    D[Escritura y burocracia] --> C
    C --> E[Codificación en Seshat]
    E --> F{Celda con información}
    F -->|Sí| G[Presencia o ausencia argumentada]
    F -->|No| H["Desconocido (NA)"]
    H -->|Recodificado a cero| I[Ausencia aparente]
    H -->|Mantenido como NA| J[Cotas o modelo de observación]
    D --> K[Índice de complejidad]
    I --> L[Fecha de aparición sesgada hacia tarde]
    K --> M[Precedencia aparente de la complejidad]
    L --> M
    J --> N[Conclusión condicionada y más débil]
```

Léelo de arriba abajo. Hay un solo camino desde lo que la gente creía hasta lo que dice la base de datos, y pasa por que algo se escribiera, se conservara y alguien lo codificara. El nodo crítico es el de «Escritura y burocracia»: la escritura alimenta a la vez el predictor y la posibilidad de observar el resultado. Esa doble flecha convierte un problema de faltantes, que en otro contexto sería una pérdida de precisión, en un problema de sesgo con dirección conocida.

### La crítica: el tratamiento de los faltantes determina la conclusión

La crítica más consecuente fue la de Bret Beheim, Quentin Atkinson, Joseph Bulbulia, Will Gervais, Russell Gray, Joseph Henrich, Martin Lang, M. Willis Monroe, Michael Muthukrishna, Ara Norenzayan, Benjamin Grant Purzycki, Azim Shariff, Edward Slingerland, Rachel Spicer y Aiyana Willard, publicada en *Nature* con un título que es casi un resumen: «Treatment of missing data determined conclusions regarding moralizing gods» (Beheim et al., 2021). Circuló como preprint bastante antes.

El argumento tiene tres capas. La primera es descriptiva: la variable de resultado estaba mayoritariamente sin información, y esos desconocidos habían sido convertidos en ausencias, sin que el artículo lo hiciera patente al lector. La segunda es estructural: los desconocidos se concentran de manera sistemática en los periodos anteriores a la primera atestiguación, que suelen ser periodos sin escritura o con escritura escasa. La tercera es inferencial: cuando los faltantes se tratan como faltantes, o se modelan de formas alternativas, el patrón de precedencia deja de sostenerse en la forma reportada y, según la especificación, la evidencia puede volverse compatible con la secuencia opuesta o simplemente no informar sobre el orden.

Fíjate en lo poco que necesitaban demostrar Beheim y sus coautores. No tenían que probar que los dioses moralizantes llegaron antes que la complejidad; les bastaba con mostrar que la conclusión publicada cambiaba al cambiar una decisión de procesamiento que nadie había justificado. De ahí sale la regla que te va a ordenar cualquier polémica de este tipo, que es separar tres preguntas que la discusión pública suele mezclar. ¿Hubo un error? ¿Ese error cambia el resultado? ¿Es falsa la hipótesis de fondo? Se puede contestar que sí a la primera, que sí a la segunda y que no lo sabemos a la tercera, porque **refutar un argumento no equivale a establecer la tesis contraria**.

La misma separación gradúa un dictamen. Hay fallos que invalidan la conclusión (el resultado desaparece al corregirlos), fallos que la debilitan (sobrevive, pero con menos fuerza o menos alcance) y fallos que solo obligan a reescribir el resumen (el análisis está bien y la frase promete más de lo que muestra). Un buen árbitro dice de cuál se trata.

Hubo también críticas de constructo desde la historia y los estudios de religión. Edward Slingerland y un grupo de colegas publicaron una respuesta de historiadores que objetaba codificaciones concretas y la forma en que se había incorporado el conocimiento especializado. Este frente es independiente del anterior: incluso con una solución impecable para los faltantes, si la variable mezcla fenómenos distintos o asigna mal casos clave, el resultado seguiría en duda.

### Respuesta, retractación y reanálisis

Los autores originales respondieron. Su posición, en su versión más fuerte, puede resumirse así. En muchos periodos sin evidencia de dioses moralizantes, los especialistas considerarían razonable inferir ausencia, porque hay información suficiente sobre la religión o sobre la sociedad como para esperar alguna huella; tratar todo silencio como incertidumbre máxima desecha conocimiento. Además, algunos de los procedimientos alternativos de imputación introducen sus propios supuestos, que pueden ser tan discutibles como el original. Y la cuestión sustantiva debía decidirse con análisis ampliados, no con la anulación del programa.

El punto tiene mérito parcial. Existe la ausencia razonada, y Seshat dispone precisamente de un código de ausencia inferida para registrarla. Pero de ahí se sigue que la inferencia de ausencia debe hacerse celda por celda, con argumento documentado y *antes* de estimar, no mediante una conversión global de todos los desconocidos. La diferencia entre «un especialista concluyó que probablemente no existía» y «nadie codificó esto» es exactamente la información que la recodificación destruye.

El artículo de 2019 fue retractado en 2021; el aviso de retractación deja constancia de que tres de los autores originales, John Baines, Alan Covey y Kevin Feeney, no estuvieron de acuerdo con ella. Posteriormente, miembros del equipo publicaron reanálisis y nuevas pruebas con datos ampliados y variables revisadas, entre ellas un trabajo sobre hipótesis rivales acerca del ascenso de las religiones moralizantes (Turchin et al., 2023), donde sostienen que los grandes dioses no fueron un motor principal del crecimiento de la complejidad y otorgan mayor peso a factores como la tecnología militar y la productividad agrícola. Los críticos no han aceptado en general esas conclusiones como definitivas. El estado honesto es, por tanto: **artículo retractado, programa de investigación vivo, pregunta abierta**.

### Medición: qué habría que medir para decidir

Un diseño capaz de decidir la cuestión necesita separar tres procesos que en 2019 estaban fundidos. El **proceso histórico** (cuándo surge la creencia), el **proceso de registro** (cuándo una creencia existente deja huellas interpretables) y el **proceso de codificación** (cuándo un equipo moderno convierte esas huellas en un valor). Un modelo de observación explícito escribe la probabilidad de ver una presencia como producto de la probabilidad de que el rasgo exista y la probabilidad de detectarlo dado que existe. La ecología usa esta estructura desde hace décadas en los modelos de ocupación, donde no avistar una especie no implica que esté ausente.

Con números se entiende enseguida. Si hay un 50 % de probabilidad de que la creencia existiera y, de haber existido, solo un 20 % de que dejara rastro, entonces de cada cien regiones esperamos ver el rastro en diez. Quien cuente «ausente» en todo lo que no se vio dirá que la creencia faltaba en noventa, cuando en realidad estaba en cincuenta. La dificultad es que esos dos números no vienen separados en los datos: solo observas su producto, el diez. Para identificar la probabilidad de detección se necesitan fuentes de variación adicionales: varias clases independientes de evidencia (textos, iconografía, prácticas funerarias), casos donde la escritura llega por contacto externo y «enciende» la observación sin que cambie la complejidad local, o rasgos de control que se sabe que existían y cuya tasa de atestiguación puede medirse. Este último recurso es poderoso. Un placebo, en medicina, es la pastilla sin fármaco: si «cura», sospechas del ensayo. Aquí la idea es la misma: si aplicamos el mismo procedimiento a un rasgo que sabemos muy anterior a la escritura —por ejemplo, alguna forma de culto a los muertos— y el método lo «hace aparecer» junto con los primeros textos, hemos construido una **prueba placebo** contra nuestro propio método.

Hace falta, además, un tratamiento de la no independencia. Treinta regiones no son treinta experimentos: el zoroastrismo, el judaísmo, el cristianismo y el islam están genealógica o históricamente conectados, y el budismo difundió nociones kármicas por buena parte de Asia. El número efectivo de invenciones independientes es menor que el de regiones con presencia, y [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) explica por qué eso estrecha artificialmente los intervalos.

### Frontera: qué enseña el caso sobre el sistema de publicación

Hay una lectura pesimista —una revista de élite publicó un resultado que dependía de una recodificación— y una lectura optimista —datos y código abiertos permitieron detectarlo en un plazo corto—. Ambas son correctas. Lo interesante para un programa de formación es qué prácticas habrían adelantado la detección.

La primera es un **informe de faltantes obligatorio**: proporción de desconocidos por variable, por región y por periodo, en el texto principal. La segunda es un **análisis de multiverso**, en el sentido propuesto para la psicología (Steegen et al., 2016): estimar el resultado bajo el conjunto de decisiones de procesamiento razonables y mostrar la distribución completa. La tercera es la **colaboración adversarial**, en la que equipos con expectativas opuestas fijan de antemano el diseño y qué resultado contaría contra cada uno. La cuarta es separar en la estructura de autoría y revisión a quien codifica de quien conoce la hipótesis, de modo que los desacuerdos de codificación no se resuelvan, sin intención, en la dirección esperada.

Ninguna de estas prácticas garantiza la verdad. Un multiverso puede excluir la especificación correcta; una colaboración adversarial puede pactar un constructo malo. Lo que hacen es volver visible la dependencia entre conclusión y decisión, que es precisamente la información que un árbitro necesita.

## 🧮 Ejemplo trabajado

![Valle Sintético: según en qué ventana entre la 2 y la 7 aparecieran los dioses, la diferencia de crecimiento antes y después va de −0,030 a +0,070](../../assets/diagramas/clases/C116-ejemplo.svg)

Vamos a calcular cotas de identificación parcial para una región **ficticia**, a la que llamaremos Valle Sintético. Tenemos diez ventanas de dos siglos, numeradas de 1 a 10, con un índice de complejidad entre 0 y 1 y un código para dioses moralizantes: `1` presencia, `0` ausencia argumentada por un especialista, `?` desconocido.

| Ventana | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Complejidad (ficticio) | 0,10 | 0,15 | 0,22 | 0,35 | 0,50 | 0,63 | 0,70 | 0,74 | 0,77 | 0,79 |
| Dioses (ficticio) | 0 | ? | ? | ? | ? | ? | 1 | 1 | 1 | 1 |

**Paso 1. La lectura con recodificación a cero.** Si cada `?` es un `0`, la primera aparición es la ventana 7. La complejidad pasó de 0,10 a 0,70 antes de la aparición y de 0,70 a 0,79 después. La tasa media de cambio previa es

$$
\frac{0{,}70-0{,}10}{7-1}=0{,}100 \text{ por ventana},
$$

y la posterior es

$$
\frac{0{,}79-0{,}70}{10-7}=0{,}030 \text{ por ventana}.
$$

El titular sería: la complejidad crece más de tres veces más rápido antes de los dioses que después.

**Paso 2. Qué es compatible con los datos.** Supongamos únicamente que, una vez surgida, la creencia persiste dentro de la ventana observada (supuesto de monotonía, que hay que declarar). La ventana 1 es ausencia argumentada y la 7 es presencia observada. La primera aparición verdadera $T$ puede ser cualquiera de las ventanas 2 a 7:

$$
T \in \{2,3,4,5,6,7\}.
$$

Este es el conjunto identificado. La lectura del paso 1 escogió su extremo superior.

**Paso 3. Propagar la incertidumbre al estadístico de interés.** Definamos $\Delta(T)$ como la diferencia entre la tasa de cambio anterior y la posterior a $T$:

$$
\Delta(T)=\frac{C_T-C_1}{T-1}-\frac{C_{10}-C_T}{10-T}.
$$

Calculamos para cada valor admisible:

| $T$ | $C_T$ | Tasa previa | Tasa posterior | $\Delta(T)$ |
|---|---|---|---|---|
| 2 | 0,15 | 0,050 | 0,080 | −0,030 |
| 3 | 0,22 | 0,060 | 0,081 | −0,021 |
| 4 | 0,35 | 0,083 | 0,073 | +0,010 |
| 5 | 0,50 | 0,100 | 0,058 | +0,042 |
| 6 | 0,63 | 0,106 | 0,040 | +0,066 |
| 7 | 0,70 | 0,100 | 0,030 | +0,070 |

**Paso 4. Leer las cotas.** El intervalo identificado para $\Delta$ es aproximadamente $[-0{,}030;\,0{,}070]$. Incluye el cero y cambia de signo. Con estos datos y solo con el supuesto de monotonía, **no se puede afirmar que la complejidad creciera más rápido antes de la aparición**. Si $T=2$ o $T=3$, creció más rápido después.

**Paso 5. Preguntar qué compraría una conclusión.** Para que $\Delta>0$ en todo el conjunto identificado bastaría excluir $T=2$ y $T=3$, es decir, disponer de ausencia argumentada en la ventana 3. Esta es la parte constructiva del ejercicio: las cotas no solo dicen «no sabemos», dicen **qué dato adicional valdría la pena buscar**. Una excavación, una relectura de iconografía o la opinión fundada de un especialista sobre la ventana 3 tiene aquí un valor inferencial muy superior al de codificar una ventana más al final de la serie.

**Paso 6. Redactar la frase honesta.** «En Valle Sintético, la primera aparición de dioses moralizantes es compatible con cualquier ventana entre la 2 y la 7. La conclusión de que la complejidad se aceleró antes de esa aparición requiere suponer ausencia en las ventanas 2 y 3, para lo cual no disponemos de evidencia directa». Es menos vistosa que el titular del paso 1 y tiene la ventaja de ser cierta respecto de estos datos.

## 💻 Práctica en código

El programa construye un mundo sintético donde conocemos la verdad y donde, por diseño, **los dioses moralizantes aparecen antes del despegue de la complejidad**. Luego impone un proceso de registro: la creencia solo se observa con alta probabilidad cuando hay escritura, y la escritura llega cuando la complejidad supera un umbral. Finalmente compara tres analistas: uno que ve la verdad, uno que recodifica los desconocidos a cero y uno que reporta cotas.

```python
import random

def mundo(rng, n=30):
    dios = rng.randint(3, 7)                 # aparicion verdadera
    despegue = dios + rng.randint(2, 5)      # la complejidad despega DESPUES
    comp, c = [], 0.05
    for t in range(n):
        c += 0.01 if t < despegue else 0.07 * (1 - c)
        comp.append(c)
    escritura = next(t for t, x in enumerate(comp) if x >= 0.45)
    obs = []
    for t in range(n):
        p = 0.95 if t >= escritura else 0.04
        if rng.random() < p:
            obs.append(1 if t >= dios else 0)
        else:
            obs.append(None)
    return dios, despegue, escritura, obs

rng = random.Random(116)
R = 4000
verdad = cero = contiene = decide = 0
ancho = 0
for _ in range(R):
    dios, despegue, escritura, obs = mundo(rng)
    verdad += dios < despegue
    unos = [t for t, v in enumerate(obs) if v == 1]
    ceros = [t for t, v in enumerate(obs) if v == 0 and t < unos[0]]
    t_cero = unos[0]
    cero += t_cero < despegue
    bajo = (max(ceros) + 1) if ceros else 0
    alto = unos[0]
    contiene += bajo <= dios <= alto
    ancho += alto - bajo
    decide += (alto < despegue) or (bajo >= despegue)

print(f"Dioses antes del despegue, verdad:        {100*verdad/R:6.1f} %")
print(f"Dioses antes del despegue, NA -> 0:       {100*cero/R:6.1f} %")
print(f"Cotas que contienen la fecha verdadera:   {100*contiene/R:6.1f} %")
print(f"Ancho medio de las cotas (ventanas):      {ancho/R:6.1f}")
print(f"Mundos donde las cotas deciden el orden:  {100*decide/R:6.1f} %")
```

Lee la salida en orden. La primera línea es 100 % por construcción. La segunda cae drásticamente: el analista que recodifica a cero concluye en la gran mayoría de los mundos que los dioses llegaron después del despegue, **exactamente lo contrario de lo que ocurrió**. No hay mala fe ni error de programación en ese analista; hay una regla de procesamiento que convierte la llegada de la escritura en la llegada de los dioses. La tercera línea muestra que las cotas contienen siempre la fecha verdadera, porque solo usan presencias y ausencias efectivamente observadas. La cuarta y la quinta muestran el precio: los intervalos son anchos y en la mayor parte de los mundos no permiten decidir el orden.

Tres extensiones valen la pena. Sube la probabilidad de detección sin escritura de 0,04 a 0,40 y observa cómo disminuye el sesgo. Introduce falsos positivos (presencias atribuidas retrospectivamente por textos posteriores) y comprueba que las cotas dejan de ser válidas. Y genera un mundo en que la tesis de 2019 sea verdadera: verás que la recodificación a cero «acierta», lo que enseña que un método sesgado puede dar la respuesta correcta y seguir siendo inservible como evidencia.

## ⚖️ Qué sostiene la evidencia y qué no

De lo que podemos estar bastante seguros es de algo negativo: el artículo de 2019, tal como se publicó, no respalda su conclusión central. Las razones se encadenan. Una masa grande de valores desconocidos entró al análisis como ausencia, esos desconocidos no estaban repartidos al azar respecto del tiempo ni de la escritura, y el propio registro editorial recoge la retractación. Por eso citar hoy la precedencia de la complejidad remitiendo a ese artículo, sin mencionar su estado, es un error profesional.

Con bastante menos fuerza se puede decir que sociedades grandes y estatales, por un lado, y doctrinas atestiguadas de castigo sobrenatural de la conducta moral, por otro, tienden a aparecer juntas en el registro comparado. La asociación se repite en fuentes y diseños distintos, y eso cuenta. Lo que no sabemos es cómo leerla, porque al menos tres cosas podrían producirla sin que una cause la otra: la escritura, que hace visibles ambas; la difusión desde unas pocas tradiciones muy expansivas; y el sesgo en qué sociedades fueron descritas y por quién.

La secuencia temporal, que era el asunto del artículo, se sigue discutiendo. Los reanálisis del equipo de Seshat la leen como contraria a un papel motor de los grandes dioses. Los investigadores próximos a la hipótesis original responden que la codificación y el tratamiento de la incertidumbre no permiten cerrar el asunto. Y por debajo hay una pregunta de definición que puede cambiar la respuesta: si hablamos de castigo sobrenatural en sentido amplio o solo de dioses altos moralizantes.

¿Y los experimentos? Ayudan con el mecanismo psicológico y callan sobre la cronología. Hay estudios transculturales con juegos económicos (situaciones en que la gente reparte dinero real), como el de Purzycki y colaboradores (Purzycki et al., 2016), que asocian la creencia en deidades vigilantes y punitivas con mayor imparcialidad hacia correligionarios lejanos. A la vez, la literatura de *priming* religioso, que consiste en recordarle sutilmente la religión a una persona y medir si se porta distinto, ha tenido problemas de replicación y de tamaño de efecto. Y ningún experimento con personas de hoy, por bueno que sea, pone fecha a algo que ocurrió hace tres mil años.

Por último, en la discusión pública circularon varias frases que esta evidencia no autoriza: que la religión sea irrelevante para cooperar a gran escala, que sea necesaria para ello, que la retractación demuestre la hipótesis de Norenzayan, que el episodio invalide Seshat en conjunto o que hubiese fraude. La última merece cuidado especial, porque si encontrar un error analítico equivale a acusar a alguien, la próxima vez nadie publicará los datos que permitieron encontrarlo.

Si tuvieras que dictaminar hoy, podrías escribir: la pregunta es legítima, el diseño longitudinal es valioso, una conclusión fuerte en cualquier dirección es prematura y lo publicable es un análisis con modelo de observación explícito, cotas y prueba placebo.

## 🌎 Desde Chile y América Latina

El problema del silencio documental tiene en América Latina una forma particularmente áspera. Buena parte de lo que se «sabe» sobre las religiones andinas y mesoamericanas del momento de la conquista proviene de cronistas, misioneros, visitadores y extirpadores de idolatrías, es decir, de actores cuyo oficio consistía en clasificar esas creencias con categorías cristianas de pecado, falta y castigo. En ese contexto la variable «dioses moralizantes» corre el riesgo opuesto al de la recodificación a cero: **falsos positivos inducidos por el traductor**. Cuando un catecismo en quechua reutiliza un término indígena para decir pecado, un codificador de siglos después puede encontrar una noción de falta moral sancionada que fue, al menos en parte, producida por el encuentro. El trabajo de Pierre Duviols sobre la extirpación (Duviols, 1971) y el de Gerald Taylor sobre el manuscrito de Huarochirí son puntos de entrada para ver cómo de mediadas están esas fuentes.

En el territorio mapuche el problema se redobla. Las descripciones coloniales de Alonso de Ovalle o de Diego de Rosales son obra de jesuitas, y la discusión sobre qué significa Ngünechen, y en qué medida su figura como ser supremo se configuró en interacción con el cristianismo, es un debate abierto en la etnohistoria y la antropología. Codificar «presente» o «ausente» para una ventana precolonial a partir de esos textos sería una decisión fuerte. Además hay comunidades vivas cuya religión es el objeto de la codificación, lo que activa las preguntas sobre soberanía de los datos tratadas en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

De aquí salen tres reglas de trabajo para un proyecto latinoamericano. Registrar para cada celda no solo el valor sino **quién escribió la fuente, en qué lengua y con qué propósito institucional**. Mantener separados el código «atestiguado antes del contacto por evidencia independiente» y el código «atestiguado solo en fuentes coloniales». Y correr el análisis principal con y sin el segundo grupo. Si el resultado depende de las fuentes misioneras, eso es un hallazgo sobre las fuentes misioneras y debe figurar en el resumen.

## 🛠️ Taller y ejercicios

**Taller: el dictamen.** Vas a tomar el rol de árbitro 2 de un manuscrito ficticio titulado «La burocracia precede a la moneda en doce regiones». El manuscrito codifica presencia de moneda acuñada o de medios de pago estandarizados, trata como ausentes todas las ventanas sin mención y concluye que la burocracia es condición previa de la monetización. Redacta un dictamen de dos páginas con esta estructura: resumen de la afirmación en tres frases; diagrama de la cadena de medición; tres objeciones ordenadas por gravedad; tres análisis solicitados, cada uno con el resultado que te haría cambiar de opinión; recomendación. Cuando termines, déjalo reposar un día y léelo como si fueras el editor: tacha toda objeción que los autores no podrían verificar ni contestar con un análisis. Si lo haces con otras personas, intercambien los dictámenes y hagan esa poda cada una sobre el ajeno.

**Ejercicio 1 (básico).** Clasifica cada situación como faltante completamente al azar, al azar condicional a variables observadas o no al azar: (a) se perdió un lote de fichas por una falla de disco; (b) faltan datos de población para sociedades sin escritura, y el panel registra si había escritura; (c) los cronistas omitieron deliberadamente rebeliones exitosas contra su patrón.

<details>
<summary>Solución</summary>

(a) Completamente al azar, siempre que la falla no dependa del contenido. (b) Al azar condicional a la presencia de escritura solo si, dentro de cada grupo, la ausencia del dato no depende del tamaño de la población; es un supuesto fuerte, porque las sociedades mayores pueden dejar más huellas. (c) No al azar: la probabilidad de que falte depende del valor mismo de la variable (hubo rebelión exitosa). En este último caso ninguna imputación basada solo en las variables observadas elimina el sesgo.

</details>

**Ejercicio 2 (básico-intermedio).** Una serie tiene códigos `0, ?, ?, 0, ?, 1, 1` en siete ventanas. Bajo monotonía, ¿cuál es el conjunto identificado para la primera aparición? ¿Qué ocurre si se abandona la monotonía?

<details>
<summary>Solución</summary>

Con monotonía, la última ausencia argumentada está en la ventana 4 y la primera presencia en la 6, de modo que la primera aparición está en {5, 6}. Sin monotonía, el rasgo pudo aparecer en la ventana 2 o 3, desaparecer antes de la 4 y reaparecer, por lo que la primera aparición puede ser cualquiera de {2, 3, 5, 6}. El supuesto de persistencia está haciendo trabajo y debe declararse.

</details>

**Ejercicio 3 (intermedio).** Con los datos de Valle Sintético, supón que un especialista establece ausencia argumentada en la ventana 4. Recalcula el conjunto identificado para $T$ y las cotas de $\Delta$.

<details>
<summary>Solución</summary>

Por monotonía, ausencia en la ventana 4 implica ausencia en 2 y 3, así que $T\in\{5,6,7\}$. Según la tabla, $\Delta$ toma los valores 0,042, 0,066 y 0,070, y el intervalo identificado es aproximadamente $[0{,}042;\,0{,}070]$, enteramente positivo. Ahora sí puede afirmarse que la complejidad creció más rápido antes de la aparición, condicional a la monotonía, al índice y a la fiabilidad del nuevo código. Ello todavía no establece causalidad.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña una prueba placebo para el procedimiento «alinear por primera atestiguación y comparar tasas de crecimiento». Indica el rasgo placebo, la predicción si el método es válido y la predicción si está contaminado por la escritura.

<details>
<summary>Solución</summary>

Se elige un rasgo del que haya evidencia independiente de que existía mucho antes de la escritura en las regiones analizadas, pero cuya *atestiguación textual* dependa de textos, por ejemplo la existencia de relatos orales sobre antepasados fundadores o de juramentos. Se le aplica el procedimiento usando solo atestiguación textual. Si el método es válido, no debería producir de forma sistemática un patrón de «crecimiento rápido antes, lento después» centrado en la aparición. Si está contaminado, reproducirá el patrón publicado para los dioses moralizantes, lo que mostraría que el patrón es compatible con un rasgo que no cambió en absoluto.

</details>

**Ejercicio 5 (avanzado).** Escribe la verosimilitud de un modelo de ocupación mínimo para una ventana: $\psi$ es la probabilidad de que el rasgo exista, $p$ la probabilidad de detectarlo con una fuente dado que existe, y hay dos fuentes independientes sin falsos positivos. Calcula la probabilidad de que el rasgo exista dado que ninguna fuente lo detectó, con $\psi=0{,}5$ y $p=0{,}2$.

<details>
<summary>Solución</summary>

La probabilidad de no detección en ambas fuentes es $\psi(1-p)^2+(1-\psi)$. Por Bayes,

$$
P(\text{existe}\mid 0,0)=\frac{\psi(1-p)^2}{\psi(1-p)^2+(1-\psi)}=\frac{0{,}5\cdot 0{,}64}{0{,}32+0{,}5}\approx 0{,}39.
$$

Con dos fuentes mudas y detección baja, la probabilidad de existencia apenas bajó de 0,50 a 0,39. Recodificar esa celda a cero equivale a afirmar que bajó a 0. Con $p=0{,}9$, en cambio, la misma cuenta da alrededor de 0,01 y la inferencia de ausencia sería razonable: todo depende de la capacidad de detección.

</details>

## ⚠️ Errores frecuentes

**Tratar la primera mención como la primera existencia.** Es el error central del caso. La primera mención es una cota superior para la fecha de origen, y nada más, salvo que se modele la detección.

**Imputar y olvidar que se imputó.** La imputación múltiple es una herramienta legítima, pero hereda el supuesto de faltantes al azar condicional. Aplicarla a un proceso no al azar y reportar sus intervalos como si incorporaran toda la incertidumbre traslada el problema a un lugar menos visible.

**Leer la retractación como veredicto sustantivo.** La retirada de un argumento a favor de la proposición X no es evidencia fuerte de no X. En los debates públicos esta asimetría se pierde con facilidad.

**Contar regiones como réplicas independientes.** Treinta regiones con unas pocas tradiciones religiosas de gran alcance contienen muchas menos invenciones independientes. El tamaño muestral nominal sobreestima la información.

**Arbitrar el titular en lugar del análisis.** Un informe que discute si es plausible que la religión sostenga la cooperación, sin abrir el código ni contar los `NA`, no habría detectado nada. El trabajo de auditoría empieza por tabular la variable de resultado.

**Exigir pureza y bloquear todo.** El error simétrico consiste en declarar que, como hay faltantes, no se puede decir nada. Las cotas del ejemplo trabajado muestran que casi siempre se puede decir algo, y sobre todo qué dato convendría buscar.

## ✅ Autoevaluación y rúbrica

Imagina que un amigo te manda el titular de 2019 con el mensaje «listo, la religión llegó después». Estas preguntas son lo que necesitarías tener claro para contestarle; escríbelas con tus palabras antes de volver al texto.

1. ¿Por qué el hecho de que la escritura forme parte del índice de complejidad convierte los faltantes en una fuente de sesgo con dirección?
2. ¿Cuál de las tres versiones de la hipótesis de los grandes dioses queda más expuesta a un hallazgo de precedencia inversa, y por qué?
3. ¿Qué diferencia operacional hay entre ausencia inferida por un especialista y recodificación global a cero?
4. ¿Qué puede y qué no puede aportar un experimento con poblaciones actuales a esta controversia?
5. Menciona dos prácticas editoriales que habrían adelantado la detección y un modo en que cada una podría fallar.
6. Si recibieras hoy un reanálisis que confirma la conclusión de 2019 con datos nuevos, ¿qué tabla pedirías ver antes que ninguna otra?

El dictamen del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reconstrucción de la cadena de medición | 25 % | Parafrasea el resumen | Identifica resultado, predictor y procesamiento | Localiza el nodo compartido entre predictor y detección |
| Tratamiento de faltantes | 25 % | No los menciona | Los clasifica y pide sensibilidad | Propone cotas o modelo de observación con supuestos explícitos |
| Verificabilidad de las objeciones | 20 % | Objeciones genéricas | Cada objeción tiene un análisis asociado | Cada análisis declara qué resultado cambiaría la recomendación |
| Separación de afirmaciones | 15 % | Confunde error con tesis contraria | Distingue ambas | Distingue además error, constructo y diseño |
| Claridad y tono profesional | 15 % | Imputa intenciones | Neutral y ordenado | Útil para los autores aunque rechace |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Que algo no esté registrado no significa que no existiera.
> - La primera mención solo dice que para entonces ya existía.
> - Los vacíos pueden no ser azarosos: las sociedades con escritura dejan más rastro.
> - Aun con muchos vacíos se pueden dar cotas, es decir, un mínimo y un máximo.
> - Que se retracte un argumento a favor de una idea no demuestra la idea contraria.
>
> **Si te quedas con una sola idea:** si conviertes el silencio de las fuentes en un cero, puedes fabricar una historia causal entera.
>
> 💡 **Tip:** Lo primero en cualquier base de datos: cuenta cuántas celdas están vacías y en qué casos.
>
> 💡 **Tip:** Esta clase es la base del laboratorio y del notebook del bloque; vale la pena leerla con calma.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Whitehouse, H., François, P., Savage, P. E., et al. (2019). *Complex societies precede moralizing gods throughout world history*. Nature. — Objeto de la auditoría, retractado en 2021. Leer primero los métodos sobre la variable de resultado, preguntando qué valor recibe una celda sin información, y después el aviso de retractación.
- Beheim, B., Atkinson, Q. D., Bulbulia, J., et al. (2021). *Treatment of missing data determined conclusions regarding moralizing gods*. Nature. — La crítica central. Leer primero la distribución temporal de los faltantes, con la pregunta de si podrían haberse generado al azar.
- Turchin, P., Whitehouse, H., Larson, J., et al. (2023). *Explaining the rise of moralizing religions: a test of competing hypotheses using the Seshat Databank*. Religion, Brain & Behavior. — Posición posterior de buena parte del equipo. Leer la comparación de hipótesis y preguntar qué modelo de observación supone.
- Norenzayan, A. (2013). *Big Gods: How Religion Transformed Cooperation and Conflict*. Princeton University Press. — Formulación más influyente de la hipótesis puesta a prueba. Empezar por los capítulos iniciales y distinguir sus versiones causales.
- Johnson, D. (2016). *God Is Watching You: How the Fear of God Makes Us Human*. Oxford University Press. — Versión evolutiva del argumento del castigo sobrenatural. Leer preguntando qué predice para sociedades pequeñas.
- Roes, F. L., Raymond, M. (2003). *Belief in moralizing gods*. Evolution and Human Behavior. — Antecedente comparativo transversal. Útil para ver qué puede y qué no puede decir un diseño sin eje temporal.
- Watts, J., Greenhill, S. J., Atkinson, Q. D., et al. (2015). *Broad supernatural punishment but not moralizing high gods precede the evolution of political complexity in Austronesia*. Proceedings of the Royal Society B. — Muestra que la definición del constructo cambia la respuesta. Leer primero las definiciones de las dos variables religiosas.
- Purzycki, B. G., Apicella, C., Atkinson, Q. D., et al. (2016). *Moralistic gods, supernatural punishment and the expansion of human sociality*. Nature. — Evidencia experimental transcultural sobre el mecanismo. Leer preguntando qué parte del argumento histórico puede informar.
- Manski, C. F. (2003). *Partial Identification of Probability Distributions*. Springer. — Fundamento de las cotas del ejemplo trabajado. Leer el tratamiento inicial de resultados faltantes.
- Steegen, S., Tuerlinckx, F., Gelman, A., et al. (2016). *Increasing transparency through a multiverse analysis*. Perspectives on Psychological Science. — Método para exponer la dependencia respecto de decisiones de procesamiento. Leer el ejemplo y trasladarlo a un panel histórico.
- Duviols, P. (1971). *La lutte contre les religions autochtones dans le Pérou colonial*. Institut Français d'Études Andines. — Contexto para evaluar fuentes andinas producidas por la extirpación de idolatrías (hay traducción al castellano). Leer preguntando quién define qué cuenta como falta moral.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C115 · Desastres, terremotos y capacidad estatal en Chile](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C117 · Orígenes coloniales del desarrollo: Acemoglu, Johnson, Robinson y Albouy →](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
