| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11 · Historia comparada, América Latina y Chile](../B11-historia-comparada-america-latina-y-chile/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B13 · Evolución cultural y selección multinivel →](../B13-evolucion-cultural-y-seleccion-multinivel/README.md) |

# B12 · Investigación y proyecto integrador

> *Hacer una investigación entera y defenderla*

**6 clases** · [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De hacer una investigación entera. Hasta acá aprendiste piezas sueltas, con la pregunta elegida por otro; en este bloque eliges tú, construyes los datos, comparas explicaciones, comunicas, te dejas revisar y defiendes el resultado. Son seis clases y cada una deja un entregable que alimenta a la siguiente.
>
> **Piénsalo así.** Es la diferencia entre haber aprendido a picar, sofreír y hornear en clases separadas y que un día te digan: cocina tú el almuerzo completo para la familia. Lo nuevo es el orden, las decisiones y hacerte cargo de cómo salió.
>
> **Al terminar vas a poder** llevar un proyecto desde la pregunta hasta la defensa, dejando registro suficiente para que otra persona lo revise.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B12](../../assets/diagramas/bloques/B12.svg)

## 📋 Las 6 clases

| ID | Clase | Evidencia |
|---|---|---|
| C067 | [Pregunta, revisión sistemática y protocolo](C067-pregunta-revision-sistematica-y-protocolo.md) | `METODO` |
| C068 | [Diseño y construcción del dataset](C068-diseno-y-construccion-del-dataset.md) | `METODO` |
| C069 | [Proyecto comparativo y modelos rivales](C069-proyecto-comparativo-y-modelos-rivales.md) | `METODO` |
| C070 | [Escenarios, incertidumbre y comunicación](C070-escenarios-incertidumbre-y-comunicacion.md) | `MODERADA` |
| C071 | [Replicación crítica y publicación](C071-replicacion-critica-y-publicacion.md) | `MODERADA` |
| C072 | [Capstone: investigación cliodinámica](C072-capstone-investigacion-cliodinamica.md) | `METODO` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B12](../../labs/B12.md).

## 📚 Al terminar podrás

1. Escribir un protocolo antes de mirar los resultados
2. Construir y documentar un dataset propio
3. Comparar un modelo con rivales y con un baseline
4. Comunicar incertidumbre a un público no técnico
5. Entregar un paquete que otra persona pueda replicar

## 🎯 De qué trata este bloque

Hasta aquí has aprendido piezas. Sabes criticar una fuente, construir una serie, estimar un modelo y desconfiar de él, simular un sistema, evaluar un clasificador, comparar sociedades sin fingir que son intercambiables. Cada pieza la aprendiste en condiciones protegidas: alguien había elegido la pregunta, el ejercicio tenía tamaño de ejercicio y el problema cooperaba. Este bloque retira la protección. Te pide hacer una investigación entera.

La diferencia es mayor de lo que parece, porque lo difícil de una investigación está en las junturas. Está en el momento en que descubres que la pregunta que te importa no se puede contestar con los datos que existen y la que se puede contestar no te importa. En el momento en que una decisión de codificación tomada en marzo resulta determinar el resultado de septiembre. En el momento en que el modelo da lo que esperabas y ya no tienes ganas de revisar el código. En el momento en que no da nada y tienes que decidir si eso es un fracaso. Ninguna clase de estadística te prepara para esos momentos, y son los que deciden la calidad del trabajo.

El bloque está organizado en el orden en que ocurren las cosas en un proyecto real. Primero una pregunta, lo que ya se sabe sobre ella y un protocolo que fija qué harás. Después un conjunto de datos construido y documentado por ti. Después la comparación de tu explicación con modelos rivales y con una alternativa trivial. Después los escenarios y la manera de comunicar la incertidumbre a alguien que no es técnico. Después la réplica por otra persona y la preparación de un texto publicable. Y al final, la defensa. Cada clase termina en un entregable y los entregables se acumulan: quien los hace todos llega a la última clase con la investigación terminada.

Hay una idea que atraviesa el bloque y que conviene entender desde ya, porque condiciona todo lo demás: **el orden en que tomas las decisiones es parte de la evidencia**. Un modelo que supera a sus rivales significa una cosa si elegiste la métrica, el periodo de prueba y los rivales antes de ver los resultados, y significa otra muy distinta si los elegiste después de probar doce combinaciones. Las cifras pueden ser idénticas. Lo que cambia es cuántas oportunidades tuviste de obtener por azar algo presentable. Por eso el protocolo va primero, por eso se fecha y por eso las desviaciones respecto de él se reportan.

La segunda idea es la que más tranquiliza a quien la cree de verdad: **un resultado nulo, bien obtenido y bien documentado, aprueba con la nota máxima**. Si te propusiste averiguar si un indicador de presión fiscal mejora la anticipación de episodios de inestabilidad, lo pusiste a prueba de manera honesta y resultó que no la mejora, has producido conocimiento. Has ahorrado a otras personas el camino, has acotado una teoría y has dejado datos y código que servirán para la pregunta siguiente. Se dice aquí, en la primera página, porque el incentivo contrario es poderoso y opera antes de que te des cuenta. Si sientes que necesitas un hallazgo para aprobar, encontrarás uno.

La tercera es de escala. Tu investigación debe ser pequeña. Una pregunta, pocas unidades, un periodo acotado, dos o tres modelos. El error típico de un primer proyecto en cliodinámica es querer explicar la inestabilidad política mundial de los últimos cinco siglos. La versión que se puede terminar pregunta si, en un país y un siglo determinados, los años de caída del salario real de un oficio documentado fueron seguidos de más conflictos laborales registrados que los demás años. Esa pregunta modesta contiene todos los problemas metodológicos interesantes, y tiene la ventaja de que puedes llegar al final.

Conviene también saber qué no se te pide. No se te pide una teoría nueva, ni un método original, ni haber leído todo. Puedes poner a prueba una hipótesis ajena, replicar un resultado publicado en un caso distinto o auditar la serie sobre la que descansa un argumento conocido. Los tres son proyectos legítimos, y el último suele ser el más útil: en un campo que trabaja con datos reconstruidos, averiguar cuánto aguanta una serie muy citada puede valer más que otro modelo ajustado sobre ella. Elige el tipo de contribución antes que el tema, porque de eso dependen el protocolo, los rivales pertinentes y lo que contará como haber terminado.

¿Qué traes de los bloques anteriores? Casi todo. De B02, la ficha de fuente. De B04, la diferencia entre asociación y causa. De B08, una teoría con mecanismos que pueden fallar. De B09, la propagación de incertidumbre y la pregunta por la identificabilidad. De B10, la prevención de fuga, el baseline y la reproducibilidad. De B11, el criterio de equivalencia y la ética de los datos sobre pueblos vivos. Si alguna de esas piezas está floja, el proyecto te lo mostrará, y volver a la clase correspondiente en ese momento es parte normal del trabajo.

Lo que te llevas al terminar es un informe, unos datos, un código y la experiencia de haber sostenido en público lo que puedes afirmar y lo que no. Esa última competencia es la que se transfiere a cualquier otro oficio intelectual.

## 🧭 De dónde viene el problema

![Línea de tiempo desde Chamberlin y Platt hasta la controversia de Seshat: cómo se descubrió que es fácil engañarse y qué reglas salieron de ahí.](../../assets/diagramas/bloques/B12-origen.svg)

La preocupación por cómo organizar una investigación para no engañarse a uno mismo tiene una historia, y conocerla evita vivir sus reglas como burocracia.

Una primera línea es la de las hipótesis múltiples. A fines del siglo XIX, el geólogo T. C. Chamberlin ya advertía que el investigador que trabaja con una sola hipótesis se encariña con ella y empieza a ver confirmaciones por todas partes, y proponía mantener varias vivas a la vez. John Platt recogió esa tradición en un ensayo muy leído: formular hipótesis alternativas, idear la observación cuyos resultados posibles excluyan alguna, hacerla y repetir (Platt, 1964). La exigencia de modelos rivales en este bloque es esa idea, aplicada a materiales históricos.

Una segunda línea viene del esfuerzo por dar a la investigación social no experimental una lógica de diseño explícita. El libro de Gary King, Robert Keohane y Sidney Verba sostuvo que la investigación cualitativa y la cuantitativa comparten una misma lógica de inferencia, y popularizó consejos que hoy parecen obvios: elegir casos de manera que la hipótesis pueda fallar, no seleccionar por el valor de la variable que se quiere explicar, maximizar las implicaciones observables de una teoría (King, Keohane y Verba, 1994). Fue discutido duramente desde la metodología cualitativa, y esa discusión es parte de su valor.

La tercera línea es la crisis de replicación. Durante décadas se supo, sin que alterara mucho la práctica, que los resultados nulos tendían a quedarse en un cajón; Robert Rosenthal le dio nombre y aritmética al problema del archivador (Rosenthal, 1979). Norbert Kerr describió la práctica de formular hipótesis después de conocer los resultados y presentarlas como previas, y la llamó HARKing (Kerr, 1998). Más tarde, Simmons, Nelson y Simonsohn mostraron con simulaciones y experimentos propios que la flexibilidad corriente en la recolección y el análisis permite presentar como significativo casi cualquier efecto (Simmons, Nelson y Simonsohn, 2011). Gelman y Loken añadieron lo más incómodo: no hace falta mala fe ni probar cien análisis, basta con que las decisiones razonables que tomas dependan de los datos que estás viendo (Gelman y Loken, 2014).

De esa crisis salió un conjunto de instituciones: el preregistro, que fija hipótesis y análisis antes de ver los resultados (Nosek et al., 2018); estándares de reporte para revisiones sistemáticas, de los que PRISMA es el más conocido (Page et al., 2021); principios para que los datos puedan encontrarse, accederse, interoperar y reutilizarse (Wilkinson et al., 2016); y la expectativa creciente de que los artículos computacionales vengan con código y datos, que Roger Peng defendió como estándar mínimo allí donde la replicación independiente es difícil (Peng, 2011).

La cliodinámica llegó a esta conversación con una vulnerabilidad particular. No puede repetir la historia, sus datos pasan por muchas manos antes de ser números y sus preguntas atraen atención pública. El episodio que mejor lo resume es reciente. En 2019 un equipo que trabajaba con la base Seshat publicó en *Nature* que los dioses moralizantes aparecían después, y no antes, de los grandes aumentos de complejidad social (Whitehouse et al., 2019). Otros investigadores reanalizaron el material y mostraron que la conclusión dependía de haber tratado como ausencias una gran cantidad de valores desconocidos (Beheim et al., 2021). El artículo original fue retractado, los autores publicaron nuevos análisis y la discusión continuó. Pudo ocurrir esa corrección porque los datos y el código estaban disponibles.

Hay en esta historia una advertencia para no convertir los procedimientos en talismanes. Un protocolo puede preregistrar una pregunta trivial. Un paquete impecablemente reproducible puede regenerar una variable que no mide lo que dice medir. Una revisión con diagrama de flujo puede haber buscado solo en el idioma en que no está la literatura pertinente. Las instituciones surgidas de la crisis de replicación controlan bien ciertos errores, sobre todo los que nacen de elegir después de mirar, y controlan mal otros, como la validez de los conceptos, la calidad de las fuentes o la elección de casos. Esos segundos errores siguen dependiendo del oficio del historiador, de saber quién escribió un documento, para quién y qué tenía que ganar. Por eso el bloque no sustituye la crítica de fuentes por el preregistro: te pide las dos cosas.

De ahí viene la forma de este bloque. El protocolo responde a Kerr y a Gelman y Loken; los rivales, a Chamberlin y Platt; el contrato de datos, a Seshat; la aprobación del resultado nulo, a Rosenthal; la réplica por otra persona, a Peng. Cada exigencia es la cicatriz de un error que alguien cometió antes que tú.

## 🏛️ El caso del bloque

![Una estudiante obtiene un error de 0,12 con salarios frente a 0,10 con persistencia y decide reportarlo sin retocar el análisis confirmatorio.](../../assets/diagramas/bloques/B12-caso.svg)

El caso es una investigación completa, de la pregunta a la defensa. Para que se vea la forma, sigamos un proyecto hipotético de principio a fin. Todas las cifras que aparecen en él son inventadas con fines didácticos.

Una estudiante se interesa por la idea estructural-demográfica de que el deterioro del bienestar popular precede a la conflictividad. Su primera pregunta es: «¿causa la desigualdad la inestabilidad?». Después de tres semanas de lecturas y dos conversaciones incómodas, la pregunta es esta: «en un panel regional y un periodo fijados, ¿añadir la variación del salario real de los tres años anteriores mejora la predicción del número anual de huelgas registradas, respecto de usar solo las huelgas del año anterior?». Perdió grandeza y ganó la posibilidad de equivocarse.

Escribe un **protocolo** de cuatro páginas. Unidad región-año. Fuentes previstas. Criterio de éxito: reducir el error absoluto medio en los últimos diez años de la serie, que no mirará hasta el final, respecto del baseline de persistencia. Dos explicaciones rivales: que las huelgas registradas sigan a la organización sindical legal, o que sigan al interés de la prensa. Qué hará con los años sin dato. Qué resultado la llevaría a concluir que su hipótesis no se sostiene. Lo fecha y lo deposita.

Construye el **dataset**. Descubre que la fuente de huelgas cambió de criterio a mitad del periodo y que para dos regiones faltan ocho años. Documenta ambas cosas, decide un tratamiento principal y uno alternativo, y escribe el diccionario de variables. Esta etapa le toma el doble de lo planeado, como a casi todo el mundo.

Estima los **modelos** y abre el periodo de prueba una sola vez. El baseline de persistencia tiene un error de 0,10 y su modelo con salarios, de 0,12. Es peor. Aquí ocurre el momento decisivo del caso. Tiene a mano por lo menos seis maneras de mejorar esa cifra: cambiar el rezago, excluir un año atípico, pasar a logaritmos, quitar una región. Todas son defendibles por separado. No hace ninguna en el análisis confirmatorio. Reporta el resultado, hace después dos exploraciones y las rotula como exploraciones.

Redacta los **escenarios** y la nota para público general. Su primera versión del titular decía que los salarios no influyen en la protesta. La corrige: con estos datos, este periodo y esta medida de conflicto, la variación salarial no mejoró la predicción anual. Entre ambas frases hay una distancia enorme.

Entrega el paquete a un compañero para la **réplica**. Él tarda una tarde en hacerlo correr, encuentra que un archivo se ordenaba de manera distinta en su sistema y que eso alteraba la partición. Lo corrigen y queda registrado. Después él cambia el tratamiento de faltantes y muestra que en una especificación el signo se invierte. Eso entra en el informe como límite.

**Defiende** durante veinte minutos. La mejor pregunta del tribunal es: «¿qué tendría que encontrar otra persona para que usted cambiara de opinión?». Tiene respuesta, porque la escribió en el protocolo cuatro meses antes.

Fíjate, por último, en lo que queda disponible cuando ella cierra el proyecto. Queda una serie de huelgas con su cambio de criterio documentado, que nadie tendrá que volver a descubrir. Queda un código que permite probar otra medida de bienestar, por ejemplo, el precio de los alimentos, cambiando un archivo de entrada. Queda una sospecha precisa para el estudio siguiente: que los salarios puedan importar para los giros de la serie aunque no para su nivel anual, algo que ahora puede preregistrarse y ponerse a prueba en otra región. Un resultado nulo bien entregado deja la pregunta en mejor estado del que la encontró.

Nada en esta investigación es espectacular. Es una investigación excelente.

## 📖 Capítulo por capítulo

### C067 · Pregunta, revisión sistemática y protocolo

![Pregunta, revisión sistemática y protocolo, en un dibujo](../../assets/diagramas/clases/C067.svg)

*[Abrir la clase C067 completa →](C067-pregunta-revision-sistematica-y-protocolo.md)*

La primera clase contesta cómo se pasa de un interés a una pregunta que pueda responderse mal, es decir, que tenga una respuesta capaz de contrariarte.

La idea central tiene tres movimientos. El primero es acotar hasta que la pregunta sea **identificable**: unidad de análisis, población de casos, periodo, variable de resultado, comparación. Una prueba útil consiste en dibujar, antes de tener dato alguno, el gráfico o la tabla que contestaría la pregunta. Si no puedes dibujarlo, todavía no tienes pregunta. Una segunda prueba es dibujar dos versiones, la que confirmaría tu idea y la que la contradiría. Si no puedes imaginar la segunda, tampoco.

El segundo movimiento es averiguar qué se sabe, con un método que otra persona pueda seguir. Una revisión sistemática registra en qué bases se buscó, con qué términos, en qué fechas, con qué criterios se incluyó y excluyó y cuántos textos quedaron fuera en cada paso. PRISMA da la estructura de referencia (Page et al., 2021); no necesitas cumplirla entera para un proyecto de formación, sí necesitas su espíritu. Incluye deliberadamente literatura en el idioma de la región que estudias y literatura de historiadores, que en una búsqueda hecha solo con vocabulario cuantitativo en inglés desaparecen.

El tercero es el **protocolo**. Fija hipótesis, variables, modelo principal, partición entre ajuste y prueba, métrica, tratamiento de faltantes, rivales y criterio de fracaso. Nosek y sus coautores explican por qué hacerlo antes preserva la distinción entre predecir y acomodar, incluidos los casos difíciles de datos que ya existen (Nosek et al., 2018). En investigación histórica ese es el caso normal: los datos existen y quizá ya sabes algo de ellos. El protocolo debe declarar qué has visto ya.

Lo que cuesta entender es que preregistrar no prohíbe explorar ni cambiar de opinión. Prohíbe hacerlo en silencio. Una desviación fechada y justificada es investigación normal; una hipótesis reescrita tras ver el resultado y presentada como original es lo que Kerr llamó HARKing (Kerr, 1998).

El entregable es el protocolo. La clase recoge la epistemología de B01 y entrega a C068 algo indispensable: una especificación de qué datos hacen falta, escrita antes de ir a ver qué datos hay.

### C068 · Diseño y construcción del dataset

![Diseño y construcción del dataset, en un dibujo](../../assets/diagramas/clases/C068.svg)

*[Abrir la clase C068 completa →](C068-diseno-y-construccion-del-dataset.md)*

La pregunta es cómo se construye un conjunto de datos que otra persona pueda entender, verificar y corregir sin tenerte al lado.

La idea central es construir por capas (transcribir, codificar, derivar) y puede resumirse en dos conceptos. El primero es el **contrato de datos**, que en la clase se reparte entre el diccionario, el manual de codificación y las validaciones automáticas: la documentación que dice qué es una fila, cuál es la clave que la identifica, qué tipo y unidad tiene cada columna, qué valores son admisibles y cómo se codifica lo que falta. El segundo es el **linaje**: para cada valor, el camino desde la fuente hasta la celda, con cada transformación escrita como código o, donde hubo juicio, como decisión fechada.

Un ejemplo de por qué la codificación de faltantes merece tanta atención. Tienes una columna sobre la existencia de una institución en treinta sociedades. En diez está documentada, en cinco hay razones positivas para decir que no existía y en quince no se sabe. Si codificas lo desconocido como cero, la institución está presente en un tercio de los casos. Si usas solo los casos conocidos, en dos tercios. Y si reportas los límites, la proporción verdadera puede estar entre un tercio y cinco sextos. Son tres historias distintas a partir del mismo archivo, y exactamente esta clase de decisión estuvo en el centro de la controversia sobre los dioses moralizantes (Beheim et al., 2021).

Conviene tener dos modelos para la documentación. Los principios FAIR dicen qué propiedades debe tener el conjunto publicado para ser encontrable y reutilizable (Wilkinson et al., 2016). Las *datasheets* propuestas por Gebru y sus coautores dan una lista de preguntas sobre motivación, composición, recolección, usos previstos y usos desaconsejados (Gebru et al., 2021). Contestarlas suele revelar problemas antes que cualquier análisis.

Un recurso de trabajo: antes de meter los datos reales, construye un panel sintético con la misma estructura y prueba con él toda la cadena. Sirve para depurar el código sin mirar el resultado. No sirve como evidencia de nada histórico, y los dos conjuntos viven en carpetas separadas, con nombres que no puedan confundirse.

Lo que cuesta es la proporción del tiempo. Esta etapa suele ocupar la mayor parte del proyecto y da poca sensación de avance. Cuesta también no abrir los gráficos del resultado «solo para ver». La clase ejecuta lo que C067 especificó, con lo aprendido en B02 y B11, y deja a C069 un insumo que puede someterse a modelos.

### C069 · Proyecto comparativo y modelos rivales

![Proyecto comparativo y modelos rivales, en un dibujo](../../assets/diagramas/clases/C069.svg)

*[Abrir la clase C069 completa →](C069-proyecto-comparativo-y-modelos-rivales.md)*

¿Cómo sabes que tu explicación es buena? La respuesta de esta clase es que la pregunta está incompleta. Solo puedes saber si es mejor que algo, y por eso hay que decidir qué es ese algo.

La idea central es un torneo con al menos cuatro participantes. El primero es la **tasa base**: la frecuencia histórica del evento, sin más información. El segundo es la **persistencia**: predecir a partir de la historia reciente del propio resultado. El tercero es la **hipótesis principal**: la persistencia más la causa que postulas. El cuarto es el **rival sustantivo**: la persistencia más la variable de otro mecanismo que un colega inteligente propondría para los mismos hechos. Es la versión operativa de la inferencia fuerte de Platt (Platt, 1964): la pregunta interesante es qué observación separaría a los competidores.

Un ejemplo. Tu modelo estructural obtiene en el periodo de prueba un error absoluto medio de 0,12 y la persistencia, de 0,10. La conclusión para esa prueba es que la persistencia funciona mejor por esa métrica. No es que tu modelo «muestre un desempeño prometedor». Puedes y debes examinar dónde se equivoca cada uno: quizá la persistencia gana en los años tranquilos y falla en todos los giros. Esa es una observación valiosa, se reporta como exploratoria y genera la hipótesis del próximo estudio.

La clase añade la dimensión comparativa. Un modelo puede evaluarse en años que no vio y también en lugares que no vio, dejando fuera una región entera. Las dos pruebas contestan preguntas distintas sobre generalización, y aquí vuelve todo B11: antes de trasladar un modelo de un país a otro hay que argumentar que las variables significan lo mismo en ambos.

Lo que cuesta entender es el jardín de senderos que se bifurcan. Entre tus datos y tu tabla hay decenas de decisiones pequeñas, y si cada una se toma mirando qué deja mejor parado al modelo favorito, la comparación está viciada aunque nunca hayas hecho conscientemente trampa (Gelman y Loken, 2014). La defensa es doble: decidir en el protocolo y, para las decisiones que no se previeron, reportar el resultado bajo todas las alternativas razonables. Cuesta también dar al rival el mismo cariño técnico que al modelo propio. Un rival mal ajustado es un espantapájaros.

La clase consume el dataset de C068 y produce resultados. La siguiente se ocupa de qué se puede decir con ellos, y a quién.

### C070 · Escenarios, incertidumbre y comunicación

![Escenarios, incertidumbre y comunicación, en un dibujo](../../assets/diagramas/clases/C070.svg)

*[Abrir la clase C070 completa →](C070-escenarios-incertidumbre-y-comunicacion.md)*

La pregunta es cómo decir lo que encontraste a alguien que no va a leer tu código, sin decir más de lo que encontraste.

La primera idea central es la diferencia entre **escenario** y **pronóstico**. Un pronóstico afirma algo sobre lo que probablemente ocurrirá y se somete a evaluación contra lo que ocurra. Un escenario describe qué ocurriría dentro de un modelo si se cumplen ciertas premisas, sin afirmar que vayan a cumplirse. «Si la presión material se mantuviera en este nivel, el sistema simulado produce estas trayectorias» es un escenario. «Habrá más conflicto en la próxima década» es un pronóstico. El deslizamiento del primero al segundo suele ocurrir entre el informe y el titular. Cuando Turchin escribió en 2010 que la inestabilidad política podía aumentar en la década siguiente, hizo pública una afirmación con horizonte temporal, que por eso mismo pudo discutirse después a la luz de los hechos (Turchin, 2010); es un buen texto para analizar qué se afirma, con qué grado de compromiso y sobre qué base.

La segunda idea es que hay incertidumbres de distinto tipo y que se comunican de manera distinta. Van der Bles y sus coautores distinguen, entre otras cosas, la incertidumbre directa sobre un hecho o una cifra, que puede expresarse con un intervalo, y la indirecta, que se refiere a la calidad de la evidencia que sostiene la afirmación (van der Bles et al., 2019). En trabajo histórico la segunda suele dominar. Un intervalo estrecho calculado sobre una fuente dudosa transmite una seguridad falsa si no va acompañado de la frase sobre la fuente.

Un ejemplo de oficio. Tienes tres trayectorias simuladas bajo tres tasas supuestas. Una etiqueta mala para el gráfico dice «evolución de la inestabilidad, escenarios bajo, medio y alto». Una buena dice «trayectorias simuladas bajo tres tasas asumidas; no son probabilidades ni pronósticos de casos reales». El lector que solo vea la figura, que serán casi todos, necesita la segunda.

Lo que cuesta entender es que una banda de simulación no es un intervalo con cobertura calibrada, algo que ya viste en C053, y que llamar «central» a un escenario lo convierte en pronóstico a ojos de quien lee. Cuesta también elegir qué no mostrar.

La clase toma los resultados de C069 y los convierte en afirmaciones con forma responsable. La siguiente las entrega a alguien que intentará derribarlas.

### C071 · Replicación crítica y publicación

![Replicación crítica y publicación, en un dibujo](../../assets/diagramas/clases/C071.svg)

*[Abrir la clase C071 completa →](C071-replicacion-critica-y-publicacion.md)*

¿Qué le ocurre a tu trabajo cuando deja de estar en tus manos? La clase sostiene que conviene averiguarlo antes de publicarlo.

La idea central es distinguir operaciones que se suelen llamar igual. **Reproducir en sentido computacional** es regenerar los mismos resultados con los mismos datos y el mismo código; es el estándar mínimo que defiende Peng (Peng, 2011). **Reanalizar** es tomar los mismos datos y tomar otras decisiones razonables, para ver si la conclusión aguanta. **Replicar con evidencia nueva** es volver a hacer la pregunta con otros datos o en otros casos. Un trabajo puede pasar la primera y fallar la segunda, que es la situación más instructiva.

El caso de apertura de la clase es un estudio en que 29 equipos analizaron los mismos datos con la misma pregunta y obtuvieron razones de probabilidades entre 0,89 y 2,93 (Silberzahn et al., 2018): una reproducción computacional perfecta de cualquiera de esos análisis no habría revelado el problema. Para practicar con una controversia histórica, usa Seshat y los dioses moralizantes, que se audita en detalle en C116. El artículo de 2019 (Whitehouse et al., 2019), el reanálisis centrado en los valores faltantes (Beheim et al., 2021), la retractación y las respuestas posteriores forman un curso de metodología en miniatura. Léelos en ese orden y construye una tabla con tres columnas: qué se afirmó, qué decisión lo sostenía y qué pasa si la decisión cambia. Fíjate también en lo que la controversia no resolvió: mostrar que un resultado depende de una codificación no establece por sí solo la conclusión contraria.

El trabajo práctico tiene dos direcciones. Entregas tu paquete a otra persona, con instrucciones escritas, y no la ayudas mientras intenta correrlo: cada pregunta que te haga es un defecto de la documentación. Y tú haces lo mismo con el paquete de otro, escribiendo un informe que distinga errores, decisiones discutibles y sugerencias, con la cortesía que querrás recibir.

Después viene publicar: un texto que declare desviaciones del protocolo, resultados nulos, límites, permisos sobre los datos y cómo acceder al material. Si hay fuentes con licencia restringida o datos sujetos a autoridad de una comunidad, se publica lo que se puede publicar y se explica el resto. Antes de citar cualquier artículo, comprueba si tiene correcciones o ha sido retractado.

Lo que cuesta entender es afectivo: que alguien encuentre un error en tu trabajo es el sistema funcionando. La clase prueba todo lo producido desde C067 y deja el proyecto en condiciones de defenderse, que es la tarea de C072.

### C072 · Capstone: investigación cliodinámica

![Capstone: investigación cliodinámica, en un dibujo](../../assets/diagramas/clases/C072.svg)

*[Abrir la clase C072 completa →](C072-capstone-investigacion-cliodinamica.md)*

La última pregunta es si puedes sostener la investigación completa, por escrito y de viva voz.

La idea central es la **integración**: que cada parte conteste a la anterior. La conclusión debe responder a la pregunta del protocolo y no a otra más favorable. Los límites deben ser los que efectivamente encontraron tus pruebas y tu replicador, no una lista genérica. Las figuras deben salir del código entregado. Un tribunal atento lee precisamente las junturas: abre el protocolo, abre la conclusión y compara.

El entregable tiene cuatro componentes: informe, datos, código y defensa oral. El informe sigue un arco reconocible: pregunta y por qué importa, qué se sabía, qué se decidió antes de mirar, con qué materiales, qué se encontró, qué se probó en contra, qué no se puede afirmar. Los datos van con su contrato y su ficha. El código corre desde cero. La discusión incluye una parte propiamente histórica, donde los números vuelven a encontrarse con personas, lugares y fuentes, y una parte ética.

Para la defensa de veinte minutos, una distribución que funciona es la de la clase: dos minutos para la pregunta, tres para la hipótesis y su rival, cuatro para las fuentes y los datos, seis para el resultado principal y su comparación con los rivales, tres para lo que no se puede concluir y dos para qué se sabe ahora que no se sabía antes. Muestra pocas figuras. Ensaya con alguien de fuera del campo y pídele que te diga, al terminar, qué cree que concluiste. Si su resumen es más fuerte que tu resultado, corrige la exposición.

Prepara por escrito la respuesta a cinco preguntas que casi siempre llegan. ¿Por qué estos casos y no otros? ¿Qué explicación rival no descartaste? ¿Qué hiciste con lo que faltaba? ¿Qué decisión cambiarías? ¿Qué observación te haría retirar la conclusión? King, Keohane y Verba son buena lectura de víspera, porque buena parte de las objeciones de un tribunal son objeciones de diseño (King, Keohane y Verba, 1994).

Lo que cuesta entender es que defender no consiste en no ceder. La respuesta «no lo había considerado, y creo que afectaría a mi resultado de esta manera» suele ser la mejor de la sesión.

Esta clase cierra el núcleo de este recorrido metodológico. Lo que sigue en el programa profundiza en temas y controversias, y lo leerás de otra manera, porque ya sabrás cuánto trabajo hay detrás de una sola afirmación defendible.

## ⚖️ Debates abiertos

![Cinco debates abiertos del bloque, cada uno con las dos posiciones enfrentadas y la cuestión de fondo que las separa.](../../assets/diagramas/bloques/B12-debate.svg)

**¿Tiene sentido preregistrar investigación histórica?** A favor: la flexibilidad analítica que el preregistro combate es, si acaso, mayor cuando se trabaja con fuentes heterogéneas y muchas decisiones de codificación (Simmons, Nelson y Simonsohn, 2011). En contra: el investigador suele conocer ya la historia que va a «predecir», y gran parte del descubrimiento en historia ocurre en el archivo, al encontrar lo que no se buscaba. Una posición razonable reserva el preregistro pleno para la fase confirmatoria, exige declarar el conocimiento previo y protege la exploración rotulándola. Queda abierto cuánto vale un preregistro cuando quien lo firma ya sabe que hubo una revolución en 1789.

**¿Qué se debe hacer con lo desconocido?** La controversia Seshat mostró que la respuesta puede decidir una conclusión publicada en la revista más visible del mundo (Whitehouse et al., 2019; Beheim et al., 2021). Hay defensores de la imputación, de trabajar con límites, de modelar explícitamente el proceso que produce los faltantes y de negarse a agregar por encima de cierto nivel de ignorancia. Cada opción incorpora supuestos sobre por qué falta lo que falta, y esos supuestos rara vez son contrastables con los mismos datos.

**¿Es la predicción el criterio adecuado de éxito?** Este bloque usa con frecuencia el desempeño fuera de muestra, porque es difícil de falsear. Pero hay explicaciones históricas valiosas que no mejoran ninguna predicción anual, por ejemplo, las que identifican una condición de fondo que opera durante décadas, y hay predictores excelentes que no explican nada. Convertir el error absoluto medio en árbitro universal sesgaría el campo hacia las preguntas de corto plazo. King, Keohane y Verba ofrecen un criterio más amplio, el de las implicaciones observables de una teoría, que admite otras pruebas (King, Keohane y Verba, 1994).

**¿Debe la cliodinámica hablar del futuro?** Para algunos, una ciencia histórica que no se arriesga a hacer afirmaciones prospectivas renuncia a su prueba más exigente, y el texto de Turchin de 2010 es un ejemplo de ese compromiso (Turchin, 2010). Para otros, los pronósticos sobre inestabilidad son difíciles de evaluar cuando se formulan de manera amplia, pueden leerse como confirmados por casi cualquier década agitada y adquieren usos políticos que sus autores no controlan. El punto en que ambas partes pueden encontrarse es la exigencia de definiciones, horizontes y probabilidades fijados de antemano.

**¿Quién paga la reproducibilidad?** Documentar, limpiar y publicar cuesta meses. Ese costo se distribuye de manera desigual entre universidades ricas y pobres, entre personas con contrato estable y estudiantes, entre quienes trabajan en inglés y quienes no. Los estándares como FAIR describen un destino deseable (Wilkinson et al., 2016), pero no resuelven quién financia el camino ni cómo se reconoce ese trabajo en una carrera académica.

## 🛠️ Cómo estudiar este bloque

Haz tu calendario hacia atrás desde la defensa y asigna a la construcción del dataset el doble de lo que te parezca razonable. Reserva dos semanas completas para la réplica por otra persona y para corregir lo que encuentre.

Consigue desde el comienzo un compañero de réplica. Si estudias sin grupo, busca a alguien en una comunidad en línea de tu lenguaje de programación o de humanidades digitales; ofrécele replicar su trabajo a cambio.

Abre el repositorio el primer día, con el control de versiones andando y un archivo de bitácora. Anota cada sesión en tres líneas: qué hiciste, qué decidiste, qué quedó dudoso. Esa bitácora escribirá la mitad de tu sección de métodos.

Antes de empezar tu protocolo, lee un par de protocolos ajenos en un registro público y el artículo de Gelman y Loken. Después escribe el tuyo en una tarde, mal, y corrígelo durante una semana.

Cada viernes, contesta por escrito en un párrafo: ¿qué puedo afirmar hoy? Verás crecer y, sobre todo, encogerse esa afirmación. El encogimiento es buena señal.

## ⚠️ Riesgos característicos

**Empezar por los datos disponibles y buscarles una pregunta.** El síntoma es que tu pregunta menciona el nombre de una base de datos. El remedio es escribir qué datos necesitaría la pregunta idealmente y después declarar la distancia entre eso y lo que hay.

**Cambiar la hipótesis después de ver el resultado sin decirlo.** Rara vez se vive como engaño; se vive como haber entendido por fin de qué trataba el trabajo. El protocolo fechado y el control de versiones existen para protegerte de esa sensación. Cambia lo que haga falta y cuéntalo.

**Presentar escenarios como pronósticos.** Revisa títulos, ejes, leyendas y resumen, que es por donde se cuela. Si una frase puede citarse sola, debe contener su condicional.

**Ampliar el alcance al redactar la conclusión.** El análisis fue sobre un país, un periodo y una medida; la conclusión habla de «las sociedades». Subraya cada sustantivo de tu último párrafo y comprueba que todos estaban en tus datos.

## ✅ Para dar el bloque por cerrado

El cierre es el capstone: informe, datos, código y defensa oral de veinte minutos. Está terminado cuando se cumple lo siguiente.

- Existe un protocolo fechado antes del análisis confirmatorio y todas las desviaciones están listadas.
- La búsqueda bibliográfica puede repetirse con lo que escribiste sobre ella.
- El dataset tiene contrato, linaje y tratamiento explícito de faltantes.
- El resultado principal se compara con un baseline y con al menos una hipótesis rival.
- Otra persona ejecutó el paquete sin tu ayuda y su informe está respondido.
- Toda figura distingue observación, estimación y escenario.
- El resumen puede leerlo alguien no técnico sin salir creyendo más de lo que encontraste.
- Puedes decir qué evidencia te haría retirar tu conclusión.

Ninguno de estos puntos exige que tu hipótesis haya resultado cierta.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Se parte con una pregunta acotada y un protocolo escrito antes de ver resultados.
> - Los datos se construyen por capas y con sus decisiones a la vista.
> - Tu explicación se mide contra una regla simple y contra un rival serio.
> - Lo que se comunica incluye la incertidumbre.
> - Antes de cerrar, alguien más intenta replicar y tú defiendes el conjunto.
>
> **Si te quedas con una sola idea:** investigar bien es organizarte para que sea difícil engañarte a ti mismo.
>
> 💡 **Tip:** Elige desde la primera clase un tema pequeño y que te importe: lo vas a cargar seis clases.
>
> 💡 **Tip:** Lee primero el caso del bloque; muestra el recorrido completo con un proyecto hipotético.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Beheim, B. et al. (2021). *Treatment of missing data determined conclusions regarding moralizing gods*. Nature. — El reanálisis que muestra el peso de los valores desconocidos; léelo después del artículo original.
- Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H. y Crawford, K. (2021). *Datasheets for datasets*. Communications of the ACM. — Preguntas para documentar un dataset; úsalo como plantilla en C068.
- Gelman, A. y Loken, E. (2014). *The statistical crisis in science*. American Scientist. — Por qué se puede sesgar un análisis sin proponérselo; la primera lectura del bloque.
- Kerr, N. L. (1998). *HARKing: Hypothesizing after the results are known*. Personality and Social Psychology Review. — Define el problema que el protocolo previene; acompaña C067.
- King, G., Keohane, R. O. y Verba, S. (1994). *Designing Social Inquiry: Scientific Inference in Qualitative Research*. Princeton University Press. — Diseño de investigación no experimental; comienza por los capítulos sobre qué evitar al seleccionar casos.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. — Qué es preregistrar y cómo hacerlo con datos existentes.
- Page, M. J. et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ. — Estándar de reporte para revisiones; usa la lista de verificación.
- Peng, R. D. (2011). *Reproducible research in computational science*. Science. — La defensa breve de datos y código como estándar mínimo; leer con C071.
- Platt, J. R. (1964). *Strong inference*. Science. — Hipótesis múltiples y observaciones que excluyen; base de C069.
- Rosenthal, R. (1979). *The file drawer problem and tolerance for null results*. Psychological Bulletin. — La formulación clásica del problema de los nulos no publicados.
- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant*. Psychological Science. — Demostración accesible del costo de la flexibilidad analítica.
- Silberzahn, R. et al. (2018). *Many analysts, one data set: Making transparent how variations in analytic choices affect results*. Advances in Methods and Practices in Psychological Science. — El caso de apertura de C071.
- Turchin, P. (2010). *Political instability may be a contributor in the coming decade*. Nature. — Una afirmación prospectiva desde la cliodinámica; analízala con los criterios de C070.
- van der Bles, A. M., van der Linden, S., Freeman, A. L. J., Mitchell, J., Galvao, A. B., Zaval, L. y Spiegelhalter, D. J. (2019). *Communicating uncertainty about facts, numbers and science*. Royal Society Open Science. — Marco para comunicar distintos tipos de incertidumbre; central para C070.
- Whitehouse, H. et al. (2019). *Complex societies precede moralizing gods throughout world history*. Nature. — El artículo, después retractado, que abre la controversia de C071; léelo junto con su nota de retractación.
- Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Los principios FAIR en su formulación original; consultar al preparar la publicación de datos.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11 · Historia comparada, América Latina y Chile](../B11-historia-comparada-america-latina-y-chile/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B13 · Evolución cultural y selección multinivel →](../B13-evolucion-cultural-y-seleccion-multinivel/README.md) |
