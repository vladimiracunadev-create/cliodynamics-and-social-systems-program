<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C055 · Modelos basados en agentes](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C057 · Teoría de juegos y cooperación →](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C056 · Redes y difusión

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — el efecto de la topología sobre la difusión está bien establecido en modelos, pero atribuir a contagio por la red una difusión histórica observada exige descartar homofilia y exposición común, lo que rara vez se logra del todo.

![Red esquemática en que una familia une tres grupos que no se tratan entre sí: aunque tenga pocos lazos, casi todo lo que va de un grupo a otro pasa por ella](../../assets/diagramas/clases/C056.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo viajan las cosas de un lugar a otro: una noticia, una técnica, una huelga, una enfermedad. Te enseña a dibujar quién está conectado con quién y, sobre todo, a no apurarte en decir que algo se contagió cuando puede que todos hayan recibido el mismo golpe al mismo tiempo.
>
> **Piénsalo así.** Si en una semana se resfría medio curso, puede que se hayan contagiado unos a otros. O puede que todos hayan ido al mismo paseo bajo la lluvia. La lista de enfermos es idéntica en las dos historias.
>
> **Al terminar vas a poder** leer una red básica, explicar por qué un rumor y una protesta no se propagan igual y pedir la evidencia que falta antes de aceptar la palabra «contagio».
<!-- /intro -->

## 🏛️ Caso de apertura

En la Florencia de comienzos del siglo XV una familia sin el linaje más antiguo ni, al principio, la mayor riqueza acabó organizando el partido dominante de la ciudad. John Padgett y Christopher Ansell reconstruyeron a partir de fuentes y de historiografía los matrimonios, créditos, sociedades comerciales, patronazgos y amistades entre las familias de la élite florentina, y propusieron que la fuerza de los Médici residía en la forma de esas relaciones: conectaban entre sí grupos que no se conectaban de otra manera, de modo que sus aliados dependían de ellos para coordinarse (Padgett y Ansell, 1993).

El grafo de matrimonios de ese estudio se ha convertido en uno de los ejemplos canónicos de los cursos de redes, porque la lección se ve. Los Médici no solo tienen muchos lazos; están en una proporción muy alta de los caminos más cortos entre otras familias. Sus rivales oligárquicos, más densamente entrelazados entre sí, eran individualmente redundantes. La medida llamada intermediación parece explicar un hecho político.

Antes de aceptar esa lectura, conviene notar lo que el propio artículo cuida y lo que la versión de manual suele perder. Padgett y Ansell no sostienen que una medida de centralidad produjera el ascenso. Argumentan que distintos tipos de lazo vinculaban a los Médici con grupos sociales distintos, que esos grupos no se reconocían entre sí como aliados y que Cosme actuaba de manera deliberadamente ambigua frente a cada uno. El mecanismo combina estructura, tipo de relación y conducta. Si se colapsan todos los lazos en un solo grafo, el hallazgo se empobrece; si se toma solo el grafo matrimonial, se elige la capa que mejor conviene a la historia.

Hay además una pregunta de fuentes. Sabemos mucho de los Médici porque ganaron. Sus archivos se conservaron, sus corresponsales fueron estudiados y generaciones de historiadores rastrearon sus relaciones. Parte de la centralidad medida podría ser centralidad documental.

Para el laboratorio de sociedad artificial que construimos en este bloque, el caso plantea la tarea de esta clase. En [C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) los agentes interactuaban con sus vecinos de cuadrícula. Ahora les daremos una red, y comprobaremos que la misma regla de conducta produce desenlaces opuestos según cómo esté cableada la sociedad.

## 🎯 Propósito

Fíjate en lo que te acaba de pasar leyendo el caso de los Médici: el grafo convence antes que el argumento. Ves a una familia en el cruce de todos los caminos y ya crees saber por qué ganó. Pero esa misma imagen podría salir de un archivo que se conservó mejor, de haber elegido la capa de lazos que favorece la historia o de que las familias conectadas se parecieran de antemano.

La pregunta que vas a aprender a responder es entonces bien concreta: **cuándo puedes atribuir a la red la manera en que algo se difundió**. Piensa en una ola de motines. Si pasó de pueblo en pueblo por los caminos, la explicación está en la comunicación. Si todos sufrieron la misma mala cosecha, está en el clima y el mapa de caminos es decorado. Y si los pueblos unidos por caminos son justamente los que cultivan lo mismo, las dos historias dibujan el mismo mapa.

Para separarlas necesitas tres cosas, y la clase las construye en ese orden. Unas pocas medidas (grado, intermediación, distancia) sabiendo qué supone cada una. Dos reglas de contagio, porque enterarse de un rumor pide una sola persona y sumarse a una revuelta puede pedir varias (Centola y Macy, 2007). Y un protocolo de sospecha, con redes permutadas, borrado de lazos y atención a lo que las fuentes callan. De paso, los agentes de [C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) dejan la cuadrícula y empiezan a tener conocidos.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Construir** una red a partir de fuentes declarando qué es un nodo, qué es un lazo, con qué dirección, en qué fecha y con qué regla de inclusión.
2. **Calcular** a mano grado, distancia, agrupamiento e intermediación en una red pequeña e interpretar cada medida sin exceder lo que dice.
3. **Distinguir** contagio simple y contagio complejo, y predecir cómo cambia la difusión con atajos de larga distancia en cada caso.
4. **Simular** difusión por umbrales en redes de distinta estructura con Python estándar y réplicas.
5. **Formular** las tres explicaciones rivales de una difusión aparente (influencia, homofilia, exposición común) y la observación que las separaría.
6. **Aplicar** una prueba de permutación para evaluar si el orden de adopción está alineado con la red.
7. **Evaluar** cómo la supervivencia selectiva de fuentes puede fabricar centralidad.

**Prerrequisitos:** matrices y redes sociales ([C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)), probabilidad e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)) y modelos basados en agentes ([C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md)). Es útil haber visto autocorrelación espacial y el problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)). El contagio regional de protestas tiene tratamiento sustantivo propio en [C108](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md).

## 🧩 Conceptos clave

**Lazo.** Es la conexión entre dos nodos de una red, y lo primero que hay que entender es que no viene dado por las fuentes: alguien decide qué cuenta como conexión. Una carta, un préstamo, un padrinazgo o un matrimonio pueden ser lazos, pero ninguno lo es por sí mismo. Un buen criterio es el que permite a dos codificadores, mirando la misma fuente, ponerse de acuerdo sobre si hay lazo entre A y B en el año $t$, en qué dirección y de qué tipo. Por eso no es lazo que dos personas aparezcan mencionadas en la misma página de un libro moderno: eso es coocurrencia bibliográfica, y llamarla relación social atribuye a esas personas algo que quizá pertenece al autor del libro.

**Intermediación.** Piensa en el puente que une dos barrios: si cae, la gente tiene que dar un rodeo enorme. La intermediación mide cuánto ocupa un nodo esa posición de puente. Se calcula tomando todos los pares de otros nodos, buscando el camino más corto entre cada par (el camino geodésico) y sumando la proporción de esos caminos que pasa por el nodo en cuestión. El número solo significa algo si por ese lazo realmente circulaba algo. Un nodo por el que pasan muchos caminos del grafo no es intermediario real si la relación codificada no transmite nada, como haber estudiado en la misma institución con treinta años de diferencia.

**Mundo pequeño.** Es una red donde tus conocidos tienden a conocerse entre sí (alto agrupamiento local) y, aun así, cualquiera está a pocos pasos de cualquiera. Se reconoce comparándola con una red aleatoria del mismo tamaño y densidad: el agrupamiento es mucho mayor, pero la distancia media es del mismo orden. Una cadena de postas a lo largo de un camino único tiene conexiones locales, pero distancias enormes entre sus extremos; que todos estén conectados no la convierte en un mundo pequeño.

**Contagio simple.** Se llama así cuando basta un solo contacto con alguien que ya adoptó para adoptar también: una noticia, un rumor, un resfrío. Cada contacto adicional aumenta la probabilidad, más o menos independientemente de los demás. No toda difusión es de este tipo. Sumarse a una toma de terrenos cuando hacerlo en solitario significa la cárcel no se decide con un solo contacto, por mucho que la noticia de la toma sí viaje así.

**Contagio complejo.** Es el caso contrario, cuando una sola señal no alcanza y la persona espera confirmación desde varias fuentes antes de actuar. Formalmente, un nodo adopta solo si al menos $k$ vecinos, o una fracción $\theta$ de ellos, ya adoptaron, con $k>1$. Aparece donde adoptar es costoso o arriesgado: una huelga, una rebelión, una práctica nueva que exige coordinarse. Sería un error exigirle refuerzo social a un patógeno que se transmite con un único contacto infeccioso.

**Homofilia.** Es la tendencia a formar lazos con quienes se nos parecen: «dime con quién andas». La dificultad es que confunde el análisis, porque dos nodos parecidos tienden a conectarse y también a hacer lo mismo, sin que uno influya sobre el otro. Se detecta cuando la probabilidad de lazo es mayor entre nodos con valores similares de un atributo anterior al proceso que se estudia. Ojo con el orden temporal: si dos puertos llegan a parecerse en sus precios después de décadas de comerciar entre sí, la semejanza puede ser consecuencia del lazo y no su causa.

## 📖 Desarrollo

### Origen intelectual: lazos débiles, umbrales y atajos

Tres ideas organizan casi todo el campo y conviene conocerlas en el orden en que aparecieron. La primera es de Mark Granovetter y es una paradoja: los conocidos lejanos pueden ser más importantes que los amigos íntimos para recibir información nueva, porque los íntimos se conocen entre sí y saben las mismas cosas, mientras que un conocido ocasional suele ser un puente hacia otro círculo (Granovetter, 1973). Un arriero que pasa dos veces al año puede traer a una aldea más novedad que todos sus vecinos juntos.

La segunda, del mismo autor, se refiere a la acción y ya no a la información. Si cada persona se suma a un motín cuando el número de participantes supera su umbral individual, el tamaño final de la movilización depende de la distribución completa de umbrales (Granovetter, 1978). El ejemplo clásico es cruel con la historia narrativa: cien personas con umbrales 0, 1, 2 y así hasta 99 producen un motín total, porque cada una arrastra a la siguiente. Si la persona de umbral 1 tuviera umbral 2, el motín se detendría en un solo individuo. Dos multitudes casi idénticas en sus preferencias producen un levantamiento y una tarde tranquila, y un observador posterior concluiría que la primera estaba indignada y la segunda conforme.

La tercera idea es de Duncan Watts y Steven Strogatz. Partiendo de un anillo en que cada nodo se conecta con sus vecinos más próximos, mostraron que reconectar al azar una fracción muy pequeña de lazos desploma la distancia media entre nodos mientras el agrupamiento local apenas cambia (Watts y Strogatz, 1998). Basta un puñado de atajos para que un mundo de aldeas se vuelva, en cuanto a distancias, un mundo pequeño. La analogía histórica inmediata es el telégrafo, la línea de vapores o el ferrocarril.

A estas tres se suele añadir la de Albert-László Barabási y Réka Albert sobre redes que crecen por conexión preferencial: si los nodos nuevos se enlazan con mayor probabilidad a los que ya tienen muchos lazos, emerge una distribución de grados (cuántos lazos tiene cada nodo) muy desigual, con unos pocos centros (Barabási y Albert, 1999). La idea ha sido enormemente influyente y también sobreaplicada; un examen de cerca de un millar de redes empíricas encontró que la estructura libre de escala en sentido estricto, la que sigue una ley de potencias, es poco común, y que las redes sociales en particular la exhiben débilmente en el mejor de los casos (Broido y Clauset, 2019). Para un historiador, la moraleja es no presumir una ley de potencias porque haya una capital y muchos pueblos, asunto que se trata con detalle en [C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md).

### De la fuente al grafo: cinco decisiones que ya son teoría

Una red, o grafo, es solo un conjunto de nodos (los actores) y de lazos entre ellos. Antes de calcular nada hay que construirla a partir de las fuentes, y cada paso de la construcción contiene supuestos.

**Qué es un nodo.** ¿Personas, familias, casas comerciales, parroquias? Agregar personas en familias presume que la familia actuaba como unidad, lo cual en un conflicto sucesorio puede ser precisamente falso.

**Qué es un lazo.** Cartas, deudas, padrinazgos y matrimonios no transmiten lo mismo. Conviene mantener capas separadas y decidir cuál es pertinente para el proceso que se estudia. Para la difusión de un precio importa la correspondencia mercantil; para la difusión de una enfermedad importa la copresencia física.

**Qué dirección tiene.** Una deuda va de alguien a alguien. Simetrizar la matriz borra la diferencia entre acreedor y deudor, que puede ser toda la historia.

**Cuándo existe.** Una red construida con lazos de cincuenta años permite caminos imposibles: la información no puede pasar por un matrimonio celebrado después de la muerte del emisor. Las redes temporales exigen que los caminos respeten el orden de fechas.

**Quién queda dentro.** La frontera de la red suele coincidir con la frontera del archivo. Los nodos que no escribían, o cuyos papeles se quemaron, faltan, y con ellos faltan caminos. Eso infla la distancia entre algunos nodos y la intermediación de otros.

El esquema siguiente ordena el recorrido desde la fuente hasta una afirmación de difusión, con los puntos de control.

```mermaid
flowchart TD
    A[Fuentes: cartas, contratos, registros] --> B[Regla de lazo, tipo, dirección y fecha]
    B --> C[Red observada]
    S[Supervivencia desigual de archivos] --> C
    C --> D[Orden de adopción observado]
    D --> E{Está el orden alineado con la red}
    E -->|No más que en redes permutadas| F[Sin evidencia de difusión por esta red]
    E -->|Sí| G{Se descartan homofilia y choque común}
    G -->|No| H[Asociación compatible con varias historias]
    G -->|Sí, con diseño adicional| I[Difusión por la red como explicación preferida]
    X[Atributos previos compartidos] --> D
    X --> C
    Z[Choque geográfico o climático común] --> D
```

### Medir: qué dice y qué calla cada número

Con la red construida, cuatro familias de medidas responden preguntas distintas. El **grado** cuenta lazos y responde cuántas relaciones directas tiene un nodo. La **distancia geodésica** cuenta pasos en el camino más corto y responde cuán lejos están dos nodos, bajo el supuesto de que lo que circula toma caminos cortos. El **agrupamiento** mide qué fracción de los pares de vecinos de un nodo están conectados entre sí y responde cuán cerrado es su entorno. La **intermediación** y otras medidas de centralidad responden quién ocupa posiciones por las que pasarían flujos de cierto tipo.

El matiz «de cierto tipo» es esencial. La intermediación supone que el flujo viaja por geodésicas; un rumor no lo hace, pues se copia por todos los caminos a la vez. La centralidad de vector propio supone que ser importante es estar conectado con importantes, lo que puede convenir al prestigio y convenir mal a la capacidad de chantaje. No hay una centralidad verdadera. El manual de Mark Newman desarrolla estas medidas con sus supuestos y es la referencia técnica recomendable (Newman, 2010).

Para un trabajo histórico, dos hábitos valen más que dominar diez índices. El primero es reportar la estabilidad de la medida ante la eliminación aleatoria de, digamos, el 20 % de los lazos, que simula pérdida documental: si el nodo más central cambia en la mitad de las réplicas, el ranking no es un hallazgo. El segundo es comparar con la medida ingenua. Si la intermediación ordena a los actores igual que el número de documentos conservados sobre cada uno, lo que se ha medido puede ser el archivo.

### Mecanismos: por qué los atajos aceleran unas cosas y no otras

Damon Centola y Michael Macy extrajeron una consecuencia contraintuitiva de combinar umbrales con mundos pequeños. Para un contagio simple, los atajos de larga distancia aceleran la difusión, como sugieren Granovetter y Watts. Para un contagio complejo pueden no ayudar en absoluto, e incluso estorbar: un atajo lleva a una localidad remota *una sola* exposición, que no alcanza el umbral, mientras que la reconexión ha destruido lazos locales que proporcionaban el refuerzo necesario (Centola y Macy, 2007). La «fuerza de los lazos débiles» es, así, una propiedad del par formado por la red y el mecanismo.

La consecuencia para la historia es considerable. Podemos esperar que la noticia de una revolución cruce un océano en el tiempo que tarda un barco y que la *participación* en una revolución se expanda por contigüidad, de villa en villa, donde cada comunidad puede ver a varias vecinas comprometidas. Un investigador que encuentre difusión espacialmente lenta de la rebelión y concluya que la información circulaba mal habría confundido dos procesos.

Hay variantes que conviene tener en el repertorio. En el **contagio con recuperación**, propio de epidemias y de modas, los nodos dejan de transmitir después de un tiempo, y la pregunta es si el proceso se extingue antes de cruzar un puente. En el **contagio con oposición**, la adopción por unos activa la respuesta de otros, por ejemplo una guarnición que se refuerza tras el primer motín; el umbral efectivo sube con el tiempo. En el **contagio por emulación estructural**, un nodo imita a quienes ocupan posiciones parecidas a la suya aunque no tenga contacto con ellos: un gobernador copia lo que hace otro gobernador. Cada variante predice un orden de adopción distinto sobre la misma red.

### Identificación: influencia, parecido y golpe común

Supongamos que se observa que las localidades conectadas adoptan en fechas cercanas. Hay al menos tres historias. En la primera, unas influyen sobre otras. En la segunda, se conectaron porque se parecían (producían lana, hablaban la misma lengua) y lo que las hace adoptar es ese rasgo: homofilia. En la tercera, comparten un golpe externo, como la misma helada o la misma orden fiscal: exposición común.

Cosma Shalizi y Andrew Thomas mostraron que, con datos observacionales de redes, la homofilia sobre rasgos no observados y el contagio están genéricamente confundidos: se pueden construir procesos sin ninguna influencia que generen la misma evidencia que el contagio (Shalizi y Thomas, 2011). En datos contemporáneos, donde se dispone de atributos ricos, Sinan Aral y coautores emparejaron individuos por sus características y estimaron que los métodos ingenuos sobrestimaban sustancialmente la influencia en la adopción de un servicio digital, atribuyendo a contagio lo que en buena medida era homofilia (Aral, Muchnik y Sundararajan, 2009). Si eso ocurre con millones de usuarios y registros detallados, la humildad con cuarenta villas coloniales debería ser mayor.

¿Qué puede hacer el historiador? Cuatro cosas. Buscar **variación exógena en los lazos**, es decir, cambios que no dependen de los propios actores: un puente que cae, un paso cordillerano que cierra por nieve un año y no otro, un cable que se corta. Usar **redes placebo**: repetir el análisis con una red que debería ser irrelevante para el mecanismo (distancia en línea recta cuando se postula difusión por vía marítima) y ver si «explica» igual de bien. Aplicar **pruebas de permutación**, que consisten en barajar qué nodo adoptó en qué fecha y ver si la alineación observada es excepcional. Y, sobre todo, buscar **evidencia directa de transmisión**: la carta que cita la proclama vecina, el emisario procesado, la receta copiada con el mismo error. Esta última es el terreno natural del oficio histórico y vale más que cualquier estadístico.

### Frontera: redes parciales, temporales y de orden superior

Tres líneas activas merecen mención. La primera es la reconstrucción de redes incompletas con modelos probabilísticos que tratan cada lazo como incierto y propagan esa incertidumbre a las medidas; obliga a declarar un modelo de por qué faltan lazos, problema hermano del de los valores faltantes en [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md).

La segunda son las redes temporales, donde la unidad es el contacto fechado. Sobre ellas, la distancia se redefine como tiempo mínimo de llegada respetando el orden de eventos, y dos nodos vecinos en el grafo agregado pueden ser mutuamente inalcanzables.

La tercera son las estructuras de orden superior. Una asamblea de veinte personas no es lo mismo que ciento noventa relaciones de a pares: en la asamblea todos oyen lo mismo a la vez, y saben que los demás lo oyeron. Para procesos de movilización ese conocimiento común puede ser el mecanismo mismo, y los hipergrafos, que permiten que un lazo reúna a muchas personas a la vez, intentan representarlo. Todavía hay pocas aplicaciones históricas sólidas, y es razonable considerarlo un terreno exploratorio.

## 🧮 Ejemplo trabajado

![En un anillo de pueblos ficticios la misma noticia llega a todos o se queda quieta según si basta un vecino para sumarse o hacen falta dos](../../assets/diagramas/clases/C056-ejemplo.svg)

Tomemos ocho pueblos **ficticios**, numerados del 1 al 8, dispuestos en anillo a lo largo de un circuito de caminos. Cada pueblo está conectado con sus dos vecinos más próximos a cada lado: el 1 con 7, 8, 2 y 3; el 2 con 8, 1, 3 y 4; y así sucesivamente. Todos tienen grado 4.

**Paso 1. Contagio simple desde un solo foco.** En cada semana adopta todo pueblo con al menos un vecino adoptante. Semana 0: {1}. Semana 1: se suman 7, 8, 2, 3. Semana 2: se suman 4, 5, 6. Difusión completa en 2 semanas.

**Paso 2. Contagio complejo desde un solo foco.** Ahora adopta quien tenga al menos dos vecinos adoptantes. Semana 0: {1}. Ningún pueblo tiene dos vecinos adoptantes. La difusión se detiene con 1 de 8 pueblos. La misma red, la misma semilla y otra regla dan el resultado opuesto.

**Paso 3. Contagio complejo desde dos focos contiguos.** Semana 0: {1, 2}. Tienen dos vecinos adoptantes los pueblos 8 (vecino de 1 y 2) y 3 (vecino de 1 y 2). Semana 1: {8, 1, 2, 3}. En la semana 2, el 7 es vecino de 8 y 1, y el 4 es vecino de 2 y 3: ambos adoptan. Semana 3: el 6 es vecino de 7 y 8, el 5 es vecino de 3 y 4. Difusión completa en 3 semanas.

**Paso 4. Contagio complejo desde dos focos separados.** Semana 0: {1, 5}. Los vecinos de 1 son {7, 8, 2, 3}; los de 5 son {3, 4, 6, 7}. Tienen dos vecinos adoptantes los pueblos 3 y 7. Semana 1: {1, 3, 5, 7}. En la semana 2, el 2 es vecino de 1 y 3, el 4 de 3 y 5, el 6 de 5 y 7, y el 8 de 7 y 1. Difusión completa en 2 semanas. Con ocho nodos, dos focos en antípodas todavía comparten vecinos.

**Paso 5. Agrandar el mundo.** Repitamos el paso 4 en un anillo de dieciséis pueblos con la misma regla de conexión y focos en 1 y 9. Los vecinos de 1 son {15, 16, 2, 3} y los de 9 son {7, 8, 10, 11}. No hay ningún pueblo con dos vecinos adoptantes. La difusión se detiene con 2 de 16. Con focos contiguos en 1 y 2, en cambio, el frente avanza un pueblo por lado y por semana y alcanza los dieciséis en 7 semanas. El refuerzo local importa más que la dispersión de los focos.

**Paso 6. Calcular.** Resumimos:

| Configuración (ficticia) | Regla | Adoptantes finales | Semanas |
|---|---|---|---|
| 8 pueblos, foco 1 | un vecino | 8 de 8 | 2 |
| 8 pueblos, foco 1 | dos vecinos | 1 de 8 | — |
| 8 pueblos, focos 1 y 2 | dos vecinos | 8 de 8 | 3 |
| 16 pueblos, focos 1 y 9 | dos vecinos | 2 de 16 | — |
| 16 pueblos, focos 1 y 2 | dos vecinos | 16 de 16 | 7 |

**Paso 7. Interpretar con cuidado.** Imaginemos que un archivo registra una rebelión que tomó siete semanas en recorrer dieciséis pueblos, de vecino en vecino. Ese patrón es compatible con contagio complejo desde dos focos contiguos. También es compatible con contagio simple a través de un camino por donde la noticia viaja despacio, y con una tropa que marcha castigando pueblo por pueblo y provoca la resistencia a su paso. Lo que discriminaría es saber cuándo llegó la *noticia* a cada pueblo, por separado de cuándo se sumó. Si la noticia llegó a todos en la primera semana y la adhesión tardó siete, el contagio simple de información queda descartado como explicación del ritmo.

## 💻 Práctica en código

El programa construye anillos de Watts y Strogatz de 200 nodos con 6 vecinos cada uno, reconecta una fracción $p$ de los lazos y corre dos procesos sobre la misma red: contagio simple con probabilidad de transmisión 0,35 por contacto y semana, y contagio complejo determinista con umbral de tres vecinos. Para cada $p$ informa, sobre 40 réplicas, la proporción final alcanzada y las semanas transcurridas.

```python
import random
from statistics import mean

N, K = 200, 6

def red(p, rng):
    g = {i: set() for i in range(N)}
    for i in range(N):
        for d in range(1, K // 2 + 1):
            j = (i + d) % N
            g[i].add(j); g[j].add(i)
    for i in range(N):
        for d in range(1, K // 2 + 1):
            j = (i + d) % N
            if j in g[i] and rng.random() < p:
                libres = [x for x in range(N) if x != i and x not in g[i]]
                nuevo = rng.choice(libres)
                g[i].discard(j); g[j].discard(i)
                g[i].add(nuevo); g[nuevo].add(i)
    return g

def simple(g, rng, beta=0.35):
    act = {0}
    t = 0
    while len(act) < N and t < 500:
        nuevos = set()
        for i in sorted(act):
            for j in sorted(g[i]):
                if j not in act and rng.random() < beta:
                    nuevos.add(j)
        act |= nuevos
        t += 1
    return len(act) / N, t

def complejo(g, umbral=3):
    act = set(range(4))
    t = 0
    while True:
        nuevos = {j for j in range(N)
                  if j not in act and len(g[j] & act) >= umbral}
        if not nuevos:
            return len(act) / N, t
        act |= nuevos
        t += 1

print("  p   simple: alcance semanas | complejo: alcance semanas  % completas")
for p in (0.0, 0.01, 0.05, 0.2, 0.5, 1.0):
    s, c = [], []
    for r in range(40):
        rng = random.Random(5600 + r)
        g = red(p, rng)
        assert sum(len(v) for v in g.values()) == N * K, "cambio el numero de lazos"
        s.append(simple(g, rng))
        c.append(complejo(g))
    print(f"{p:5.2f}        {mean(x[0] for x in s):5.2f}  {mean(x[1] for x in s):6.1f}"
          f"  |           {mean(x[0] for x in c):5.2f}  {mean(x[1] for x in c):6.1f}"
          f"      {100 * sum(x[0] > 0.99 for x in c) / 40:5.0f}")
```

Lee primero las columnas del contagio simple. El alcance se mantiene cerca de uno en todas las filas y el número de semanas cae con fuerza apenas aparecen atajos: la mayor parte de la aceleración se obtiene ya con fracciones pequeñas de reconexión, que es el resultado de mundo pequeño.

Lee después el contagio complejo. En el anillo intacto, cuatro focos contiguos bastan para recorrerlo entero, paso a paso. Con apenas un 1 % de reconexión ya solo se completa en una minoría de las réplicas, y con un 5 % deja de completarse. Cuando $p$ crece hasta destruir el agrupamiento local, el alcance medio y el porcentaje de réplicas completas se desploman: la red está «más conectada» en el sentido de tener distancias cortas y es peor para difundir algo que necesita confirmación. La columna de semanas de esta mitad debe leerse junto con la de alcance, porque un proceso que muere pronto también termina pronto.

La aserción dentro del bucle es un invariante: reconectar no debe crear ni destruir lazos. Es el equivalente en redes de la conservación del censo en [C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md). Para extender la práctica, cambia el umbral a 2, coloca los cuatro focos en nodos aleatorios o elimina al azar el 20 % de los lazos *después* de correr la difusión y recalcula qué nodo parece más central, que es una manera de simular lo que hace un archivo incompleto.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme son los resultados formales, porque son consecuencias demostrables, o al menos reproducibles por computador, de supuestos explícitos: en un modelo, unos pocos atajos reducen drásticamente las distancias, y el efecto de esos atajos sobre la difusión depende de si adoptar exige una exposición o varias.

Para casos históricos reales el apoyo es de otra naturaleza. Hay buenos argumentos de que la posición en redes de parentesco, crédito y correspondencia tuvo consecuencias políticas y económicas, y el estudio florentino convence porque combina la estructura con evidencia cualitativa sobre cómo se usaban los lazos. Esa segunda parte es la que sostiene el argumento: cuando de un caso solo queda el grafo, la conclusión se debilita mucho.

Lo que se discute es cuánto de la difusión observada de rebeliones, instituciones o técnicas se debe a influencia a través de las relaciones, y cuánto a homofilia y a golpes comunes. El problema de identificación es general y no se disuelve con más potencia de cálculo. En literaturas específicas, como la difusión de constituciones o de políticas entre Estados, conviven estimaciones de influencia considerable con lecturas que atribuyen la mayor parte a condiciones compartidas. También se ha cuestionado la universalidad de las redes libres de escala, afirmada en su momento con gran confianza y puesta en duda con datos amplios; conviene citar esa propiedad solo cuando se ha probado contra alternativas en la red concreta.

Lo que ninguna de estas evidencias autoriza es suponer que un nodo central del grafo fue poderoso, que dos adopciones cercanas en el tiempo entre nodos conectados prueban transmisión, o que la ausencia de un lazo en el archivo sea ausencia de relación. Tampoco permite concluir que un modelo de difusión calibrado en redes digitales contemporáneas describa cómo circulaban las noticias en una sociedad de baja alfabetización, ni inferir intenciones: que una estructura favorezca a un actor no muestra que ese actor la diseñara.

## 🌎 Desde Chile y América Latina

La geografía chilena es un experimento de topología. Durante siglos el territorio se articuló como una cadena de puertos y valles con conexión marítima longitudinal y conexiones terrestres difíciles, de modo que dos localidades próximas en el mapa podían estar lejos en la red. Los ferrocarriles, el cabotaje a vapor y el telégrafo alteraron esas distancias de manera desigual. Una pregunta trabajable es si la expansión de huelgas y sociedades de resistencia en el ciclo salitrero siguió más la red de ferrocarriles y puertos que la distancia geográfica, y si lo hizo con la firma de un contagio simple o de uno complejo.

El ejercicio tiene trampas locales que ilustran bien la clase. Las oficinas unidas por una misma línea férrea solían pertenecer a distritos con condiciones laborales parecidas, de modo que la red está contaminada por homofilia. Las huelgas solían coincidir con caídas del precio del salitre, un golpe común. Y la fuente principal sobre muchos conflictos es la prensa o la correspondencia de autoridades, que registraba con más detalle lo ocurrido cerca de ciudades con imprenta y guarnición. Las tres rivales del diagrama están presentes a la vez.

A escala continental, la circulación de noticias durante la crisis de 1808 a 1810 ofrece otro caso natural: juntas formadas en distintas capitales con meses de diferencia, conectadas por barcos, correos y corresponsales. La correspondencia permite a veces fechar la llegada de la noticia por separado de la fecha de la acción, que es exactamente la separación que el ejemplo trabajado mostró como decisiva. El caso de las independencias como guerra y colapso se desarrolla en [B14](../B14-guerra-revolucion-y-colapso/README.md).

## 🛠️ Taller y ejercicios

**Taller: reconstruir y atacar una red.** Parte de un epistolario, un conjunto de actas o un listado de socios que puedas consultar; si no tienes ninguno a mano, inventa quince cartas breves entre ocho personajes. Primero escribe la regla de lazo y construye la lista de aristas con fecha y tipo. Después calcula grado e intermediación y formula por escrito una afirmación sobre quién era central. Por último, atácala: elimina al azar el 20 % de los documentos diez veces, registra en cuántas réplicas se mantiene el nodo más central y redacta tres explicaciones rivales de esa centralidad. El entregable es un repositorio pequeño con datos, regla y script, que se añade al laboratorio del bloque. Si lo haces con otras personas, intercambien los corpus antes de la última parte: es más fácil atacar una red ajena.

**Ejercicio 1 (básico).** En una estrella con un centro y cinco hojas, calcula el grado, la distancia media entre pares de nodos y la intermediación (número de pares de otros nodos cuyo camino más corto pasa por él) del centro.

<details>
<summary>Solución</summary>

El centro tiene grado 5 y cada hoja grado 1. Hay 15 pares de nodos en total: 5 pares centro-hoja a distancia 1 y 10 pares hoja-hoja a distancia 2. La distancia media es $(5+20)/15\approx 1{,}67$. Los 10 pares de hojas tienen un único camino más corto y pasa por el centro, de modo que su intermediación es 10; la de cualquier hoja es 0.

</details>

**Ejercicio 2 (básico-intermedio).** Diez personas tienen umbrales de participación en una protesta iguales a 0, 1, 1, 3, 4, 4, 5, 6, 7 y 8 (número de participantes previos requerido). ¿Cuántas participan al final? ¿Qué ocurre si la persona con umbral 3 pasa a tener umbral 4?

<details>
<summary>Solución</summary>

Parte la de umbral 0 (1 participante). Se suman las dos de umbral 1 (3). Se suma la de umbral 3 (4), luego las dos de umbral 4 (6), la de 5 y la de 6 (8), la de 7 (9) y la de 8 (10): participan todas. Si la persona de umbral 3 pasa a 4, tras los tres primeros participantes nadie tiene umbral menor o igual a 3, y la protesta se detiene en 3. Un cambio de una unidad en una persona convierte una movilización total en una marginal.

</details>

**Ejercicio 3 (intermedio).** Un artículo muestra que las ciudades unidas por telégrafo en 1880 adoptaron alumbrado público en años más cercanos entre sí que las no unidas, y concluye difusión por telégrafo. Propón una red placebo y una fuente de variación que mejorarían el diseño.

<details>
<summary>Solución</summary>

Red placebo: líneas telegráficas proyectadas o concesionadas que no llegaron a construirse por causas ajenas a la ciudad. Si esas parejas «conectadas en el papel» muestran la misma cercanía en fechas de adopción, el resultado refleja selección de ciudades parecidas. Fuente de variación: interrupciones prolongadas de tramos por temporales o guerra, que alteran la conexión sin alterar de inmediato los atributos de las ciudades. También sería valioso controlar por puerto, capitalidad y población previa, sabiendo que eso no elimina la homofilia no observada.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña una prueba de permutación para la afirmación «los pueblos conectados por camino se sumaron a la rebelión en semanas más próximas que los no conectados». Especifica estadístico, qué se baraja y qué hipótesis nula contrasta.

<details>
<summary>Solución</summary>

Estadístico: diferencia entre la media de $|t_i-t_j|$ en pares no conectados y la media en pares conectados. Se barajan las fechas de adhesión entre los pueblos, manteniendo fija la red, unas miles de veces, y se calcula la fracción de permutaciones con un estadístico mayor o igual al observado. La nula es que las fechas son intercambiables respecto de la red. Rechazarla indica alineación entre fechas y red, y es compatible con influencia, homofilia o golpe común. Una versión más exigente baraja solo dentro de zonas climáticas o productivas, lo que descuenta parte de las dos últimas.

</details>

**Ejercicio 5 (avanzado).** En un anillo grande donde cada nodo se conecta con sus $m$ vecinos más próximos a cada lado, demuestra que un contagio con umbral $k\le m$ iniciado en $m$ nodos contiguos recorre el anillo entero, y que con $k=m+1$ y esos mismos focos no se suma ningún nodo.

<details>
<summary>Solución</summary>

Sean adoptantes los nodos $1,\dots,m$. El nodo $m+1$ tiene como vecinos a la izquierda exactamente a $1,\dots,m$, todos adoptantes, de modo que tiene $m\ge k$ vecinos adoptantes y adopta. Ahora los adoptantes contiguos son $m+1$ o más, y el argumento se repite para $m+2$ con los $m$ nodos a su izquierda, por inducción hasta cerrar el anillo. Con $k=m+1$, un nodo exterior al bloque inicial puede ver a lo sumo $m$ nodos del bloque: todos ellos caben por un solo lado y, en un anillo suficientemente grande, no hay ninguno al otro lado. Tiene como máximo $m<k$ vecinos adoptantes y el proceso no arranca.

</details>

## ⚠️ Errores frecuentes

**Confundir centralidad con poder.** Un nodo central es una propiedad de un grafo construido con ciertas reglas, no un hecho sobre la sociedad. Para convertirla en influencia política hace falta mostrar que algo circulaba por esos lazos y que el actor podía condicionar esa circulación.

**Agregar décadas en un solo grafo.** Si juntas cincuenta años de lazos en una sola red, aparecen caminos que la cronología no permite, como una noticia que pasa por un matrimonio celebrado después de la muerte de quien la dio. Toda afirmación de transmisión debe poder recorrerse hacia adelante en el tiempo.

**Mezclar capas sin decirlo.** Sumar matrimonios, deudas y cartas en una sola matriz produce medidas sin referente claro, porque cada tipo de lazo transporta cosas distintas. Se analizan por separado y, si se combinan, se argumenta por qué.

**Leer homofilia como contagio.** Que los vecinos hagan lo mismo es el punto de partida de la investigación, no su conclusión. Sin placebo, permutación o evidencia directa, usar la palabra «contagio» ya está prejuzgando.

**Tratar la red observada como la red.** El grafo es lo que sobrevivió en los archivos y alguien codificó. Por eso conviene informar cuánto cambian los resultados si se pierden algunos lazos, y hacerlo de manera rutinaria.

**Elegir el mecanismo después de ver la curva.** Con un umbral libre se puede ajustar casi cualquier secuencia de adopciones. El tipo de contagio debe justificarse antes de ajustar, por lo que costaba o arriesgaba adoptar en esa sociedad.

## ✅ Autoevaluación y rúbrica

Piensa en la última cosa que supiste por un conocido lejano y en la última que te animaste a hacer porque la hacían tus amigos. Con esas dos escenas en la cabeza y la clase cerrada, contesta:

1. ¿Por qué un atajo de larga distancia puede acelerar un rumor y no ayudar a una rebelión?
2. Enumera las cinco decisiones de construcción de una red e indica cuál cambiaría más el resultado en una red de padrinazgos parroquiales.
3. ¿Qué mostraron Shalizi y Thomas y qué consecuencia tiene para un estudio de difusión de motines?
4. ¿Qué medirías para distinguir centralidad social de centralidad documental?
5. Construye tres umbrales que produzcan participación total en un grupo de tres personas y tres que produzcan participación nula.
6. ¿Qué evidencia cualitativa haría que aceptaras una afirmación de transmisión que ninguna regresión podría sostener por sí sola?

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Regla de lazo | 25 % | Implícita | Escrita con tipo, dirección y fecha | Dos personas la aplican con resultados casi iguales |
| Cálculo y código | 20 % | No se puede rehacer | Script que corre | Script con semilla, invariantes y prueba en red de juguete |
| Sensibilidad a faltantes | 25 % | Ausente | Eliminación aleatoria de documentos | Además, eliminación dirigida según un modelo de pérdida plausible |
| Explicaciones rivales | 20 % | Solo contagio | Tres rivales nombradas | Cada rival con la observación que la descartaría |
| Redacción del alcance | 10 % | Lenguaje causal pleno | Lenguaje de asociación | Asociación más programa de evidencia pendiente |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un lazo es una relación entre dos, y hay que decir con qué criterio se anota.
> - Estar muy al centro de una red no significa tener poder.
> - Para un rumor basta un contacto; para algo arriesgado puedes necesitar varios conocidos que ya se hayan sumado.
> - Si juntas décadas en un solo dibujo, puedes inventar recorridos que viajan hacia atrás en el tiempo.
> - Que los vecinos hagan lo mismo puede deberse a que se parecen o a que les pasó lo mismo.
>
> **Si te quedas con una sola idea:** que dos lugares conectados hagan lo mismo no prueba que uno se lo haya pasado al otro.
>
> 💡 **Tip:** Frente a cada flecha de la red, pregúntate qué circulaba por ahí y en qué fecha.
>
> 💡 **Tip:** Piensa cuánto le costaba a la gente sumarse antes de decidir qué tipo de contagio es.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Granovetter, M. S. (1973). *The strength of weak ties*. American Journal of Sociology. — Origen del argumento sobre puentes e información. Leer preguntando qué equivaldría a un lazo débil en una sociedad rural del siglo XVIII.
- Granovetter, M. (1978). *Threshold models of collective behavior*. American Journal of Sociology. — Modelo de umbrales. Leer el ejemplo del motín y rehacerlo cambiando un solo umbral.
- Watts, D. J., Strogatz, S. H. (1998). *Collective dynamics of 'small-world' networks*. Nature. — Demostración del efecto de pocos atajos. Leer junto con la práctica en código.
- Barabási, A.-L., Albert, R. (1999). *Emergence of scaling in random networks*. Science. — Conexión preferencial y grados desiguales. Leer preguntando qué datos harían falta para afirmar ese mecanismo en una red histórica.
- Broido, A. D., Clauset, A. (2019). *Scale-free networks are rare*. Nature Communications. — Examen empírico amplio de la hipótesis libre de escala. Leer la comparación con distribuciones alternativas.
- Centola, D., Macy, M. (2007). *Complex contagions and the weakness of long ties*. American Journal of Sociology. — Fundamento de la distinción central de la clase. Leer primero los argumentos con grafos pequeños.
- Padgett, J. F., Ansell, C. K. (1993). *Robust action and the rise of the Medici, 1400–1434*. American Journal of Sociology. — El caso de apertura. Leer atendiendo a cómo se combinan capas de relación y evidencia cualitativa.
- Aral, S., Muchnik, L., Sundararajan, A. (2009). *Distinguishing influence-based contagion from homophily-driven diffusion in dynamic networks*. Proceedings of the National Academy of Sciences. — Estimación de cuánto se sobrestima la influencia sin emparejar. Leer preguntando qué atributos tendrías tú para emparejar.
- Shalizi, C. R., Thomas, A. C. (2011). *Homophily and contagion are generically confounded in observational social network studies*. Sociological Methods & Research. — Resultado de no identificación. Leer los diagramas causales antes que el desarrollo formal.
- Newman, M. E. J. (2010). *Networks: An Introduction*. Oxford University Press. — Manual de referencia. Consultar la parte sobre medidas y métricas al calcular centralidades en el taller.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C055 · Modelos basados en agentes](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C057 · Teoría de juegos y cooperación →](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
