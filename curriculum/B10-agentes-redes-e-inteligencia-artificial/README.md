| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B09 · Dinámica de sistemas y simulación](../B09-dinamica-de-sistemas-y-simulacion/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B11 · Historia comparada, América Latina y Chile →](../B11-historia-comparada-america-latina-y-chile/README.md) |

# B10 · Agentes, redes e inteligencia artificial

> *Simular sociedades y usar IA sin perder la capacidad de auditar*

**8 clases** · [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De mirar la historia con el computador de dos maneras: inventando sociedades artificiales para ver qué producen sus reglas, y sacándoles información a las huellas de las sociedades reales, con redes, predicción, textos y modelos de lenguaje. Lo que une todo es aprender a auditar, porque estas herramientas dan resultados convincentes incluso cuando están mal.
>
> **Piénsalo así.** Es como aprender a manejar un auto muy rápido. Acelerar se aprende en una tarde. Lo que ocupa el curso es saber frenar, mirar los espejos y darte cuenta a tiempo de que vas por la pista equivocada.
>
> **Al terminar vas a poder** usar modelos de agentes, redes y herramientas de inteligencia artificial en una pregunta histórica, y sobre todo revisar si el resultado merece que le creas.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B10](../../assets/diagramas/bloques/B10.svg)

## 📋 Las 8 clases

| ID | Clase | Evidencia |
|---|---|---|
| C055 | [Modelos basados en agentes](C055-modelos-basados-en-agentes.md) | `METODO` |
| C056 | [Redes y difusión](C056-redes-y-difusion.md) | `MODERADA` |
| C057 | [Teoría de juegos y cooperación](C057-teoria-de-juegos-y-cooperacion.md) | `MODERADA` |
| C058 | [Ciencia de datos e IA](C058-ciencia-de-datos-e-ia.md) | `METODO` |
| C059 | [Procesamiento de textos y evidencia](C059-procesamiento-de-textos-y-evidencia.md) | `MODERADA` |
| C060 | [Reproducibilidad, software y auditoría](C060-reproducibilidad-software-y-auditoria.md) | `METODO` |
| C088 | [Aprendizaje automático para conflicto: validación y fuga de información](C088-aprendizaje-automatico-para-conflicto.md) | `DEBATIDA` |
| C089 | [Modelos de lenguaje como asistentes de codificación histórica](C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md) | `EXPLORATORIA` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B10](../../labs/B10.md).

## 📚 Al terminar podrás

1. Especificar y documentar un modelo basado en agentes
2. Simular difusión sobre redes de distinta estructura
3. Usar juegos para aclarar problemas de cooperación
4. Evaluar un clasificador de conflicto sin fuga de información
5. Medir el error de un modelo de lenguaje que codifica fuentes históricas

## 🎯 De qué trata este bloque

En el bloque anterior modelaste sociedades como si fueran unas pocas cantidades que suben y bajan: población, recursos del Estado, seguridad. Esa manera de mirar tiene una ceguera precisa. En una ecuación sobre «la población campesina» no hay ningún campesino. No hay nadie que mire lo que hace su vecino, que tenga parientes en otra aldea, que decida rebelarse solo cuando ve rebelarse a otros tres. Y para muchas preguntas históricas eso es justamente lo que importa. Dos sociedades con la misma cantidad total de descontento pueden acabar de maneras opuestas según quién esté conectado con quién.

Este bloque abre esa caja. Primero con modelos basados en agentes, en los que se programan individuos con reglas simples y se observa qué patrones colectivos aparecen. Después con redes, que ponen en primer plano la estructura de las relaciones, y con teoría de juegos, que pone en primer plano los incentivos. Luego da un giro hacia el otro gran uso del computador en el campo: ya no generar sociedades artificiales, sino extraer información de las huellas de las reales. Ahí entran el aprendizaje automático, el procesamiento de textos, la predicción de conflictos y los modelos de lenguaje usados para codificar fuentes históricas. Y atravesándolo todo está la reproducibilidad.

Reunir estas cosas en un solo bloque puede parecer arbitrario. Tienen en común algo más importante que la técnica: **todas producen resultados convincentes cuando están mal**. Un modelo de agentes con un error en el orden de actualización genera patrones preciosos. Una red mal especificada produce un diagrama que parece un hallazgo. Un clasificador que ha visto el futuro por una rendija del código alcanza una exactitud espléndida. Un modelo de lenguaje al que se le pregunta si una crónica menciona una revuelta contesta con prosa segura, acierte o no. En historia tradicional, un argumento débil suele sonar débil. Aquí el fracaso viene bien vestido, y por eso la competencia central que enseña el bloque es la auditoría.

Auditar significa cosas concretas. Significa que puedes decir qué debería conservarse en tu simulación y comprobar que se conserva. Que puedes señalar, para cada variable de un modelo predictivo, en qué fecha habría estado disponible. Que comparas todo resultado con la alternativa más tonta que se te ocurra. Que puedes ir desde una cifra en una tabla hasta la línea del documento que la sostiene. Que otra persona, sin hablar contigo, ejecuta tu trabajo y obtiene lo mismo. Ninguna de esas operaciones requiere matemática avanzada. Todas requieren haber decidido, antes de ver un resultado bonito, que vas a intentar destruirlo.

Conviene distinguir desde el comienzo tres afirmaciones que estas herramientas invitan a confundir. La primera es de **suficiencia**: «estas reglas bastan para producir este patrón». Un modelo de agentes puede establecerla. La segunda es de **explicación histórica**: «estas reglas produjeron este patrón en esta sociedad». Un modelo de agentes, por sí solo, no la establece jamás; hace falta evidencia de que esas reglas operaban allí. La tercera es de **predicción**: «con esta información puedo anticipar este resultado en casos nuevos». Un clasificador bien evaluado puede establecerla, y puede hacerlo sin explicar nada. Gran parte de los excesos en este terreno consisten en obtener una de las tres y redactar la conclusión como si se hubiera obtenido otra.

Una palabra sobre la inteligencia artificial, porque el vocabulario cambia más rápido que los problemas. Los modelos concretos que uses mientras estudias este bloque habrán sido reemplazados dentro de poco. Por eso no se enseña ningún producto. Se enseña a tratar un modelo de lenguaje como se trataría a un ayudante de investigación muy rápido, de formación desigual, incapaz de decirte de manera fiable cuándo no sabe: se le asignan tareas acotadas, se le da un libro de códigos, se mide su error contra codificación humana y se guarda registro de qué hizo. Esa actitud sobrevivirá a las versiones.

El bloque supone que programas con soltura básica, que conoces las ideas de entrenamiento y error fuera de muestra a nivel elemental o estás dispuesto a adquirirlas, y que traes del bloque de fuentes la convicción de que un dato histórico es siempre el resultado de decisiones. Esa última es la más importante. Ninguna técnica de las que verás repara una variable mal construida; varias de ellas la vuelven más difícil de detectar.

## 🧭 De dónde viene el problema

![Cuatro tradiciones, de Schelling en 1971 a Kapoor y Narayanan en 2023, confluyen en el problema del bloque](../../assets/diagramas/bloques/B10-origen.svg)

La pregunta de fondo es antigua en la teoría social: cómo pueden las acciones de muchas personas producir resultados que ninguna buscó. Está en la mano invisible de los escoceses, en las consecuencias no intencionadas de la sociología clásica y en el problema de la acción colectiva. Lo que cambió en la segunda mitad del siglo XX fue la posibilidad de tratarla construyendo.

Thomas Schelling dio el ejemplo que todavía organiza el campo, y lo hizo en buena medida con fichas sobre un tablero. Supuso personas de dos tipos que se mudan si la proporción de vecinos semejantes cae por debajo de un umbral, y mostró que preferencias individuales bastante moderadas pueden generar una segregación agregada muy marcada (Schelling, 1971). El modelo enseña dos cosas opuestas. Una, que inferir motivos individuales a partir de patrones colectivos es peligroso. Otra, menos citada, que la existencia de un mecanismo suficiente no dice nada sobre si fue el que operó: en muchas ciudades la segregación fue impuesta por leyes, créditos y violencia.

En los años noventa la idea se volvió programa. Joshua Epstein y Robert Axtell construyeron sociedades artificiales enteras, con agentes que recolectan, comercian, se reproducen y pelean sobre un paisaje, y propusieron una consigna generativa: no has explicado un fenómeno social hasta que has mostrado cómo crecerlo (Epstein y Axtell, 1996). El grupo llevó después el método a un caso arqueológico, el poblamiento del valle de Long House en Arizona, comparando la población simulada con la reconstruida (Axtell et al., 2002). A medida que proliferaban los modelos, proliferó también la imposibilidad de entender los ajenos, y de ahí salió un protocolo de descripción estándar originado en la ecología, conocido como ODD (Grimm et al., 2006).

En paralelo corría la tradición de las redes. La sociología tenía desde antes la observación de Mark Granovetter de que los vínculos débiles, los conocidos más que los íntimos, son los que llevan información entre círculos distintos (Granovetter, 1973). La física estadística le dio después una formulación general: unos pocos atajos en una red muy agrupada reducen drásticamente las distancias, la propiedad de mundo pequeño (Watts y Strogatz, 1998). Y la sociología replicó con un matiz decisivo para la historia de la protesta: lo que acelera la difusión de una noticia puede no servir para difundir una conducta arriesgada, que requiere confirmación de varias personas (Centola y Macy, 2007).

La tercera tradición es la de la cooperación. La teoría de juegos formalizó el dilema de actores que ganarían cooperando y tienen razones individuales para no hacerlo. Robert Axelrod mostró con torneos computacionales que la repetición cambia el problema (Axelrod, 1984), y Elinor Ostrom mostró con casos, muchos de ellos con siglos de documentación, que comunidades reales construyen instituciones para sostener la cooperación sin un soberano externo ni privatización (Ostrom, 1990).

La cuarta es la más reciente: la del dato a escala. La ciencia política cuantitativa intentó predecir guerras civiles y descubrió que variables con coeficientes muy significativos podían añadir poquísima capacidad predictiva (Ward, Greenhill y Bakke, 2010). El análisis automatizado de textos se volvió herramienta corriente, con la advertencia incorporada de que ningún método exime de validar (Grimmer y Stewart, 2013). Los modelos de lenguaje extendieron la promesa a tareas de anotación que antes exigían lectores humanos (Gilardi, Alizadeh y Kubli, 2023). Y junto con la promesa llegó una crisis: revisiones sistemáticas encontraron que la fuga de información había inflado resultados de aprendizaje automático en numerosas disciplinas, la predicción de guerras civiles entre ellas (Kapoor y Narayanan, 2023).

Ese es el estado en que recibes el problema. Cada una de las cuatro tradiciones produjo un instrumento poderoso y, con cierto retraso, la literatura que explica cómo ese instrumento engaña. El bloque te da ambas cosas a la vez.

## 🏛️ El caso del bloque

![La misma aldea artificial y el mismo impuesto pueden dar una protesta local o una movilización general según cómo estén conectados los hogares](../../assets/diagramas/bloques/B10-caso.svg)

El caso es un laboratorio de sociedad artificial auditable. El adjetivo es la parte exigente. Construir una sociedad artificial toma una tarde; construir una que otra persona pueda ejecutar, entender y contradecir toma el bloque entero.

La pregunta de partida es deliberadamente clásica. Una población de hogares campesinos soporta una carga fiscal. Cada hogar tiene un nivel de agravio y un umbral: participa en una protesta cuando su agravio, combinado con la fracción de sus contactos que ya participa, supera ese umbral. ¿Bajo qué condiciones un aumento moderado del impuesto produce una movilización general, y bajo cuáles se disipa en episodios locales?

La primera versión cabe en cien o doscientas líneas. Antes de escribirlas redactarás la descripción del modelo siguiendo el espíritu de ODD (Grimm et al., 2006): propósito, entidades, variables de estado, escalas, secuencia de eventos en cada paso, inicialización. Descubrirás decisiones que habrías tomado sin darte cuenta. ¿Los hogares actualizan todos a la vez o uno tras otro? ¿Quien se movilizó puede desmovilizarse? ¿El agravio disminuye con el tiempo? La primera de esas preguntas, por sí sola, puede cambiar el resultado.

La segunda etapa fija invariantes y casos límite. Con impuesto cero y agravio cero, nadie protesta. Con umbrales nulos, protestan todos. El número de hogares no cambia. Si permutas las etiquetas de los agentes, los resultados agregados no se alteran. Estas pruebas se escriben como código y se corren cada vez que tocas algo.

La tercera etapa experimenta. Mantendrás iguales los agentes y cambiarás la red: una retícula local, una red de mundo pequeño, una red aleatoria con el mismo número de vínculos. Cada configuración se corre con muchas semillas y se reporta la distribución completa del tamaño de la movilización. Después cambiarás la regla de contagio de simple a compleja y comprobarás por ti mismo si se sostiene el argumento de Centola y Macy (Centola y Macy, 2007).

La cuarta etapa es la de la humildad. Tomarás las salidas de tu modelo, es decir, datos cuyo proceso generador conoces por completo, e intentarás predecir con un clasificador qué corridas terminan en movilización general usando solo información de los primeros pasos. Lo evaluarás contra una regla trivial. Introducirás a propósito una fuga, por ejemplo, una variable calculada con la serie entera, y medirás cuánto mejora falsamente. Y redactarás cincuenta «crónicas» breves a partir de corridas, algunas con negaciones y ambigüedades, se las darás a codificar a un modelo de lenguaje y compararás con la verdad conocida.

La quinta es la entrega. Un repositorio con un solo comando que regenera todas las figuras, versiones fijadas, semillas declaradas y un documento de límites. Se lo pasas a otra persona. Si obtiene tus cifras, has pasado la mitad de la prueba. La otra mitad consiste en que pueda escribir una objeción sustantiva, del tipo «tu resultado desaparece si los hogares pueden emigrar», y comprobarla modificando tu código en menos de una hora.

El antecedente real de todo esto es el trabajo sobre Long House Valley (Axtell et al., 2002). Léelo cuando tengas tu versión funcionando y fíjate en cuántos parámetros hubo que ajustar para acercar la curva simulada a la arqueológica. La pregunta de C054, qué estaba identificado, vuelve intacta.

## 📖 Capítulo por capítulo

### C055 · Modelos basados en agentes

![Modelos basados en agentes, en un dibujo](../../assets/diagramas/clases/C055.svg)

*[Abrir la clase C055 completa →](C055-modelos-basados-en-agentes.md)*

La pregunta es qué se gana representando individuos en lugar de promedios. La respuesta corta: se gana heterogeneidad, localidad e historia. Los agentes pueden diferir entre sí, pueden reaccionar solo a lo que tienen cerca y pueden quedar marcados por lo que les ocurrió antes.

La idea central es la de **emergencia** en un sentido sobrio: un patrón agregado que resulta de las reglas de interacción y que no estaba escrito en ninguna de ellas. La clase lo trabaja con Schelling; un ejemplo adicional, muy limpio, es casi desconcertante. Da a mil agentes cien monedas a cada uno. En cada paso, elige uno que tenga alguna moneda y haz que se la entregue a otro elegido al azar. No hay talento, ni codicia, ni explotación. Déjalo correr mucho tiempo y la distribución de la riqueza se vuelve fuertemente desigual. El total no ha cambiado. Ese es, además, tu primer invariante: si la suma deja de ser cien mil o alguien tiene una cantidad negativa, hay un error en el código.

Lo que cuesta entender es qué autoriza a concluir el ejemplo. Autoriza a decir que la desigualdad observada no implica por sí sola diferencias de mérito ni mecanismos de despojo, porque existe un proceso sin ninguna de esas cosas que la produce. No autoriza a decir que la desigualdad en una hacienda colonial se produjera por intercambios al azar. Epstein y Axtell sostienen que crecer el fenómeno es condición de explicarlo (Epstein y Axtell, 1996); fíjate en que ser condición necesaria, incluso si se concede, está muy lejos de ser condición suficiente.

Hay además un oficio. Verificar es comprobar que el programa hace lo que dice la descripción. Validar es preguntar si la descripción se parece al mundo. Se hacen en ese orden, y la descripción estandarizada existe para que un lector pueda separar ambas (Grimm et al., 2006).

La clase recoge de B09 la disciplina de barrer parámetros y propagar incertidumbre, que aquí se aplica sobre semillas además de sobre valores. En esta primera versión los agentes interactúan con cualquiera. La clase siguiente elimina ese supuesto.

### C056 · Redes y difusión

![Redes y difusión, en un dibujo](../../assets/diagramas/clases/C056.svg)

*[Abrir la clase C056 completa →](C056-redes-y-difusion.md)*

¿Cambia el destino de una idea, un rumor o una rebelión según la forma de la red por la que circula, con independencia de lo atractiva que sea? Esa es la pregunta.

Una red es un conjunto de nodos unidos por relaciones, y la primera dificultad es anterior a toda técnica: decidir qué es un nodo y qué cuenta como vínculo. Una red de correspondencia entre comerciantes, una de matrimonios entre linajes y una de coincidencia en un mismo regimiento conectan a las personas de maneras distintas, y ninguna es «la» red de esa sociedad.

La idea central es que la **topología** condiciona la difusión. El ejemplo mínimo: cuatro personas en cadena, A con B, B con C, C con D, y una regla por la cual quien sabe algo lo transmite a sus vecinos en cada ronda. Si empieza A, D se entera en tres rondas. Pon a A en el centro de una estrella y todos se enteran en una. Mismas personas, mismo número de vínculos, misma regla. A escala mayor, unos pocos atajos entre grupos lejanos acortan enormemente los recorridos (Watts y Strogatz, 1998), lo que da una base formal a la intuición de Granovetter sobre los vínculos débiles (Granovetter, 1973).

Lo que cuesta entender es que el tipo de contagio interactúa con la estructura. Para enterarte de que hubo un motín te basta una persona que te lo cuente. Para sumarte a un motín probablemente necesitas ver que se suman varias personas que conoces. En el primer caso los atajos largos son autopistas; en el segundo pueden ser inútiles, porque un solo vínculo lejano no aporta la confirmación requerida, y las redes densas y redundantes se vuelven las eficaces (Centola y Macy, 2007). Un estudiante que aprendió solo el primer resultado hará predicciones invertidas sobre movilización.

La otra dificultad es documental. Las redes históricas están censuradas por la conservación de las fuentes. La persona más central de tu grafo puede ser simplemente aquella cuyo archivo sobrevivió. Antes de interpretar una medida de centralidad, borra al azar una fracción de los vínculos y mira si la conclusión aguanta.

La clase añade estructura a los agentes de C055. Todavía trata a esos agentes como transmisores sin cálculo. La siguiente les da intereses.

### C057 · Teoría de juegos y cooperación

![Teoría de juegos y cooperación, en un dibujo](../../assets/diagramas/clases/C057.svg)

*[Abrir la clase C057 completa →](C057-teoria-de-juegos-y-cooperacion.md)*

La pregunta es por qué personas que ganarían actuando juntas tan a menudo no lo hacen y, lo que resulta más interesante, por qué tan a menudo sí.

Un juego especifica jugadores, estrategias disponibles y pagos para cada combinación. Toma el dilema del prisionero en una versión agraria: dos aldeas comparten un canal y cada una decide si aporta trabajo a limpiarlo. Si ambas aportan, cada una obtiene 3. Si ninguna, 1. Si una aporta y la otra no, la que se abstiene obtiene 4 y la que trabaja, 0. Recorre las posibilidades: haga lo que haga la otra, te conviene abstenerte. La combinación en que ninguna aporta es un **equilibrio de Nash**, porque nadie mejora cambiando por su cuenta, y es peor para ambas que la cooperación mutua.

La idea central no es el dilema, sino lo que lo disuelve. Si las aldeas se encontrarán año tras año, con suficiente probabilidad de seguir haciéndolo, una estrategia como cooperar primero y después imitar lo que hizo la otra puede sostener la cooperación. Es el resultado que hizo célebre a Axelrod (Axelrod, 1984). Y si pueden crear reglas, vigilar su cumplimiento con gente propia y sancionar de forma graduada, están cambiando el juego mismo, que es lo que Ostrom documentó en sistemas de riego, bosques y pesquerías (Ostrom, 1990). Para un historiador, esta segunda observación es la fértil: muchas instituciones pueden leerse como soluciones, parciales y disputadas, a problemas de cooperación.

Lo que cuesta entender son los pagos. En el ejemplo los puse yo. En un caso real hay que argumentar qué valoraban los actores, y es peligrosamente fácil inferir los pagos a partir de la conducta observada y después «explicar» la conducta con esos pagos. Cuesta también recordar que cooperar no es sinónimo de bueno: los miembros de un cartel cooperan, y los de una partida esclavista también. Y que un equilibrio puede sostenerse por coerción, de modo que su estabilidad no dice nada sobre su justicia.

La clase puede leerse como una pregunta sobre qué reglas poner dentro de los agentes de C055 y sobre las redes de C056. Con ella termina la parte generativa del bloque. Desde C058 el problema se invierte: ya no se trata de producir datos desde reglas, sino de aprender algo desde datos.

### C058 · Ciencia de datos e IA

![Ciencia de datos e IA, en un dibujo](../../assets/diagramas/clases/C058.svg)

*[Abrir la clase C058 completa →](C058-ciencia-de-datos-e-ia.md)*

La pregunta es qué puede aportar el aprendizaje automático a la investigación histórica y qué hay que exigirle antes de creerle.

Aporta flexibilidad. Un bosque aleatorio o un modelo de potenciación del gradiente encuentra relaciones no lineales e interacciones que no tuviste que especificar. El precio es que esa misma flexibilidad le permite memorizar. Por eso la única medida de desempeño que importa es la obtenida sobre datos que el modelo no vio en ninguna etapa, y en series temporales eso significa **entrenar con el pasado y evaluar en el futuro**. Partir al azar los años de un panel deja que el modelo conozca 1932 para «predecir» 1931.

La idea central de la clase se resume en tres palabras: predicción, fuga y baseline. Fuga es cualquier vía por la que información del resultado, o posterior a él, entra en las entradas. A veces es burda, como usar el desempleo del año t+1 para anticipar algo del año t+1 desde t. A veces es sutil: una cifra del año t que fue revisada cinco años después, una variable normalizada con la media de toda la serie, una codificación de «tipo de régimen» hecha por alguien que sabía cómo terminó. El **baseline** es la alternativa simple contra la que se compara: predecir que el año próximo será igual a este, o usar la frecuencia histórica.

Un ejemplo de por qué el baseline es obligatorio. Construyes un modelo para anticipar el PIB per cápita de un país el año siguiente y obtienes una correlación altísima entre predicción y realidad. Después repites con la regla «el año próximo será igual a este» y obtienes casi lo mismo, porque la variable es muy persistente. Tu modelo había aprendido la inercia.

Lo que cuesta entender es que la fuga no se detecta mirando las métricas, porque su síntoma es que las métricas son buenas. Se detecta auditando el camino de cada variable, con la pregunta: ¿tenía esta cifra, con este valor, una persona situada en la fecha de la predicción? Kapoor y Narayanan proponen una taxonomía y una ficha de comprobación que conviene usar literalmente (Kapoor y Narayanan, 2023).

La clase da el marco que C088 aplicará a conflictos. Antes, sin embargo, hay que ocuparse de la materia de la que sale gran parte de las variables históricas, que son textos.

### C059 · Procesamiento de textos y evidencia

![Procesamiento de textos y evidencia, en un dibujo](../../assets/diagramas/clases/C059.svg)

*[Abrir la clase C059 completa →](C059-procesamiento-de-textos-y-evidencia.md)*

La mayor parte de lo que se sabe del pasado está escrito en lenguaje natural. La pregunta de esta clase es cómo usar métodos computacionales para leer mucho sin perder el vínculo con lo que cada documento dice.

Antes de entrar en la clase, que se concentra en diccionarios, negación y validación, sirve ordenar las tareas en una escalera, de menor a mayor riesgo. Buscar pasajes pertinentes en un corpus. Reconocer entidades, como personas, lugares y fechas. Clasificar fragmentos según un esquema. Extraer proposiciones, del tipo «en tal provincia aumentó la recaudación». En el primer peldaño un error significa que dejaste de leer algo; en el último, que introdujiste en tu base de datos un hecho falso con apariencia de hecho documentado.

La idea central es la **trazabilidad**. Todo dato extraído conserva un enlace al fragmento del que salió, con documento, página, edición o versión. Sin ese enlace, verificar cuesta tanto como rehacer, y lo que cuesta tanto como rehacer no se verifica. El ejemplo que conviene no olvidar es el más banal: un documento dice que la recaudación no aumentó y el extractor devuelve «aumentó recaudación». Se perdió una negación y se invirtió el signo de una observación. Las fórmulas de cancillería, las condicionales, el discurso referido y la ironía producen variantes del mismo accidente, y el reconocimiento óptico de caracteres sobre impresos antiguos añade las suyas.

Grimmer y Stewart formularon la regla general para la ciencia política: los modelos cuantitativos del lenguaje son todos incorrectos, algunos son útiles, y cuál lo es se establece validando para cada tarea y cada corpus (Grimmer y Stewart, 2013). Que una herramienta funcione con prensa contemporánea en inglés no dice nada sobre su desempeño con cartas de cabildo en castellano del siglo XVII.

Lo que cuesta entender es que hay un error anterior a la extracción. Un corpus es una selección. Si mides la conflictividad por menciones de disturbios en periódicos, mides a la vez disturbios, censura, cantidad de periódicos y criterio editorial. Un clasificador perfecto sobre ese corpus devolvería, con total precisión, esa mezcla.

Hay también una obligación práctica, que se desarrolla en C089: no subir a servicios externos material sujeto a restricciones de archivo, derechos o privacidad. La clase conecta la evaluación de C058 con las fuentes de B02, prepara el uso de modelos de lenguaje en C089 y hace evidente la necesidad de C060: con tantas etapas, sin registro nadie sabrá de dónde salió un número.

### C060 · Reproducibilidad, software y auditoría

![Reproducibilidad, software y auditoría, en un dibujo](../../assets/diagramas/clases/C060.svg)

*[Abrir la clase C060 completa →](C060-reproducibilidad-software-y-auditoria.md)*

La pregunta es simple de formular e incómoda de contestar: si te pidieran hoy la cifra principal de un trabajo que hiciste hace seis meses, ¿podrías volver a producirla?

La idea central es que una investigación computacional es el conjunto completo de lo que hace falta para regenerar sus resultados: datos o instrucciones lícitas para obtenerlos, código, versiones de las bibliotecas, parámetros, semillas y el orden de ejecución. El artículo es la descripción de ese conjunto. Sandve y sus coautores condensaron la práctica mínima en diez reglas breves, la primera de las cuales es llevar registro de cómo se produjo cada resultado (Sandve et al., 2013).

Un ejemplo. Vuelves a correr un análisis y el coeficiente principal cambió. ¿Cambió el código, cambió una biblioteca o alguien corrigió tres filas en el archivo de datos? Si guardaste un hash del archivo de entrada, una huella que se altera con cualquier modificación del contenido, contestas la tercera pregunta en un segundo. Si tienes control de versiones, contestas la primera. Si fijaste el entorno, la segunda. Sin esas tres cosas, puedes pasar una semana investigándote a ti mismo.

Junto al registro están las pruebas. Las hay de invariantes, que comprueban propiedades que deben valer siempre; de casos límite; de regresión, que avisan si cambia una cifra ya aceptada, y de recuperación, que comprueban que el análisis encuentra lo que se puso en unos datos sintéticos. Los invariantes de C055 son pruebas. La comprobación de fechas de disponibilidad de C058 puede escribirse como prueba.

Lo que cuesta entender es el alcance. Un trabajo perfectamente reproducible puede estar perfectamente equivocado: regenerar el mismo error es reproducirlo. La reproducibilidad es la condición para que otra persona **encuentre** el error. Por eso la auditoría es algo más que volver a ejecutar; incluye leer las decisiones, probar variantes e intentar romper la conclusión. Cuesta también aceptar el precio inicial en tiempo, que es real y se paga antes de que se vea el beneficio.

Esta clase es el eje del bloque. Las cinco anteriores generan motivos para ella y las dos que siguen, sobre conflicto y modelos de lenguaje, son los lugares donde su ausencia hace más daño.

### C088 · Aprendizaje automático para conflicto: validación y fuga de información

![Aprendizaje automático para conflicto: validación y fuga de información, en un dibujo](../../assets/diagramas/clases/C088.svg)

*[Abrir la clase C088 completa →](C088-aprendizaje-automatico-para-conflicto.md)*

¿Se pueden anticipar guerras civiles, golpes o estallidos de violencia política? Esta clase toma la aplicación más visible del aprendizaje automático en el campo y la usa para aprender a evaluar.

Empieza por la aritmética. Supón un panel de países y años en que el inicio de una guerra civil ocurre en el 2% de las observaciones. Un modelo que responde siempre «no habrá guerra» acierta el 98% de las veces y no sirve absolutamente para nada. Con clases desbalanceadas, la **exactitud** es una métrica vacía. Hay que mirar la sensibilidad (qué fracción de los inicios detecta), la precisión (qué fracción de sus alarmas era cierta), la curva que relaciona ambas y la calibración de las probabilidades. Si tu modelo detecta el 80% de los inicios y da falsa alarma en el 10% de los años de paz, de cada mil observaciones levantará 16 alarmas correctas y 98 falsas: aproximadamente una de cada siete alarmas será verdadera.

La segunda idea es que significación y predicción son cosas distintas. Ward, Greenhill y Bakke tomaron modelos influyentes de conflicto civil y mostraron que variables estadísticamente significativas podían aportar muy poco a la capacidad de anticipar casos (Ward, Greenhill y Bakke, 2010). La tercera es que la fuga ha sido un problema efectivo en esta literatura: al corregirla, la ventaja atribuida a modelos complejos sobre una regresión logística en varios estudios de predicción de guerra civil desapareció en lo sustancial (Kapoor y Narayanan, 2023).

Existe también la versión institucional y cuidadosa de la empresa. ViEWS, desarrollado en Uppsala y coalojado hoy con el PRIO de Oslo, publica pronósticos de violencia política con métodos documentados y evaluación fuera de muestra (Hegre et al., 2019). Vale la pena estudiarlo por lo que hace con la modestia: probabilidades, horizontes declarados y comparación con la historia reciente de violencia, que es un baseline muy difícil de vencer.

Lo que cuesta entender es la diferencia entre anticipar la continuación y anticipar el inicio. Predecir que seguirá habiendo guerra donde hay guerra es fácil y puede inflar cualquier métrica agregada. El problema interesante, y el duro, son los casos que venían en paz.

La clase aplica C058 y C060 y recoge la advertencia sobre alarmas de C087. La siguiente se pregunta por la fiabilidad de quien fabrica las variables.

### C089 · Modelos de lenguaje como asistentes de codificación histórica

![Modelos de lenguaje como asistentes de codificación histórica, en un dibujo](../../assets/diagramas/clases/C089.svg)

*[Abrir la clase C089 completa →](C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md)*

La última pregunta es práctica y urgente: ¿se puede encargar a un modelo de lenguaje la codificación de fuentes históricas, esa tarea que ha consumido años de trabajo humano en proyectos comparativos?

Hay evidencia de que, en ciertas tareas de anotación de textos contemporáneos, estos modelos pueden igualar o superar a anotadores reclutados en plataformas de trabajo en línea, a una fracción del costo (Gilardi, Alizadeh y Kubli, 2023). Eso justifica probarlos. No justifica trasladar el resultado a una crónica medieval, a otro idioma o a variables que requieren juicio de especialista.

La idea central es tratar al modelo como **un instrumento cuyo error se mide**. El procedimiento tiene pasos. Se escribe un libro de códigos con definiciones, casos límite y la categoría explícita «la fuente no permite decidir». Personas competentes codifican a ciegas una muestra. El modelo codifica la misma muestra. Se comparan, por categoría y no solo en agregado. Se leen los desacuerdos. Se ajusta el libro de códigos con una parte de la muestra y se evalúa con otra que no se tocó. Se registra la versión del modelo, la instrucción exacta y la fecha.

Un ejemplo muestra por qué importa mirar por categoría. Sobre 200 fragmentos, el modelo coincide con la codificación humana en 180: un 90% que suena excelente. Pero en 20 fragmentos la respuesta correcta era «desconocido» y el modelo contestó «ausente» en 16. Para quien estudie cuándo aparece una institución, ese error es devastador, porque convierte el silencio de las fuentes en prueba de inexistencia, y lo hace de manera sistemática, más en las sociedades peor documentadas.

Lo que cuesta entender es que los errores no son aleatorios. Un error que se reparte al azar añade ruido; uno correlacionado con la región, el idioma o la época puede fabricar el resultado de una comparación. A eso se añaden dos riesgos propios: el modelo puede contestar desde lo que absorbió en su entrenamiento sobre el caso en lugar de desde el documento que le diste, y puede producir citas y referencias que no existen. Ninguna referencia generada entra en un trabajo sin haber sido localizada y leída.

La clase cierra el bloque reuniendo la trazabilidad de C059, la evaluación de C088 y la auditoría de C060. Y entrega a B11 la pregunta correcta para una base comparativa: quién codificó esto, con qué reglas y con qué error en cada región.

## ⚖️ Debates abiertos

![Cinco debates abiertos del bloque, cada uno con las dos posiciones que tiran en sentidos opuestos](../../assets/diagramas/bloques/B10-debate.svg)

**¿Explica algo una simulación generativa?** La posición fuerte sostiene que mostrar cómo reglas locales producen un patrón es la forma característica de la explicación en ciencias de sistemas sociales (Epstein y Axtell, 1996). La objeción es la multiplicidad: casi siempre hay muchos conjuntos de reglas que producen el mismo patrón, y el modelador eligió uno y ajustó hasta que funcionó. Una posición intermedia concede a estos modelos la capacidad de refutar afirmaciones de imposibilidad y de necesidad, del tipo «esta segregación solo puede deberse a preferencias extremas», y les niega la de establecer qué ocurrió. El caso de Long House Valley es un buen lugar para decidir qué piensas, porque allí hay datos contra los que comparar y también muchos grados de libertad (Axtell et al., 2002).

**¿Qué parte de la acción histórica cabe en un juego?** El enfoque estratégico ilumina negociaciones fiscales, alianzas y compromisos incumplidos. Sus críticos señalan que presupone actores con preferencias definidas antes de interactuar, cuando en muchos procesos lo que se disputa es quiénes son los actores y qué quieren. La obra de Ostrom es instructiva porque usa el aparato y a la vez lo desborda: la investigación de campo y de archivo encuentra reglas, identidades e historias locales que ningún juego genérico anticipaba (Ostrom, 1990).

**¿Predecir es comprender?** Un modelo opaco que anticipa bien ¿es conocimiento histórico? Para algunos, la capacidad predictiva fuera de muestra es el control más severo disponible contra teorías complacientes, y ese es parte del argumento de Ward y sus coautores (Ward, Greenhill y Bakke, 2010). Para otros, un campo que optimiza predicción acabará midiendo inercia y abandonando las preguntas sobre mecanismos. El desacuerdo se vuelve manejable si se pregunta para qué uso: asignar atención humanitaria y explicar la Revolución francesa no exigen lo mismo.

**¿Es aceptable delegar la lectura?** A favor está la escala, y también la posibilidad de hacer explícitas reglas de codificación que antes vivían en la cabeza de un asistente. En contra, que leer es parte de cómo un historiador descubre que su pregunta estaba mal planteada, y que un corpus codificado por máquina puede no ser leído nunca por nadie. Hay además un problema de reproducibilidad propio: los modelos comerciales cambian o se retiran, de modo que un procedimiento documentado puede dejar de ser ejecutable. Los modelos de pesos abiertos mitigan esto parcialmente.

**¿Quién debe poder usar predicciones de conflicto?** Los proyectos públicos como ViEWS defienden la publicación abierta de pronósticos y métodos (Hegre et al., 2019). La objeción es que una herramienta que señala dónde habrá protesta sirve igual a una agencia humanitaria y a una policía política. No hay solución técnica. Sí hay decisiones de diseño con consecuencias, como el nivel de agregación espacial, la inclusión o no de datos sobre personas y la elección del resultado que se predice, y esas decisiones se toman antes de que alguien use el modelo.

## 🛠️ Cómo estudiar este bloque

Programa desde el primer día. Este bloque no se aprende leyendo sobre él. Elige un lenguaje que ya conozcas; Python o R bastan, y no necesitas un entorno especializado de agentes para el caso.

Recorre C055 a C057 construyendo sobre el mismo código, de modo que al terminar tengas agentes, luego agentes en una red, luego agentes en una red con reglas de decisión. Lee C060 antes de tiempo, incluso en la primera semana, e instala desde el comienzo el control de versiones, las semillas y dos o tres pruebas. Hacerlo al final es mucho más caro.

De la bibliografía, empieza por Schelling, que se lee en una tarde, y reprodúcelo. Sigue con Kapoor y Narayanan antes de entrenar tu primer clasificador. Deja Epstein y Axtell para cuando ya te haya sorprendido un modelo tuyo.

Lleva una bitácora de errores: cada vez que un resultado resulte ser un fallo de código o una fuga, anota qué viste, qué creíste y cómo lo descubriste. Al terminar el bloque tendrás tu propia lista de comprobación, que te servirá más que cualquier otra.

Para C089, codifica tú primero la muestra. Si ves antes las respuestas del modelo, tu codificación quedará anclada a ellas.

## ⚠️ Riesgos característicos

**Confundir emergencia en la simulación con explicación del pasado.** La frase de alarma es «esto muestra por qué». Sustitúyela por «esto muestra que sería suficiente» y comprueba si tu párrafo sigue en pie. Después pregunta qué evidencia independiente indicaría que esas reglas operaban en el caso.

**Reportar exactitud en clases desbalanceadas.** Si el evento es raro, ninguna cifra de aciertos globales significa nada. Publica siempre la frecuencia del evento, la matriz de confusión y el desempeño del baseline junto al de tu modelo.

**Aceptar citas o codificaciones generadas sin verificarlas.** La fluidez de una respuesta no guarda relación fiable con su corrección. Toda referencia se localiza; toda codificación se audita sobre una muestra estratificada, incluidas las regiones y categorías menos frecuentes.

**Elegir la semilla.** Correr veinte veces y mostrar la corrida más elocuente es una forma de selección de resultados. Reporta la distribución completa y decide de antemano qué corrida, si alguna, ilustrará el texto.

## ✅ Para dar el bloque por cerrado

El producto de cierre es un repositorio pequeño que otra persona ejecuta desde cero y obtiene tus mismas cifras. Antes de entregarlo, comprueba que puedes contestar que sí a todo esto.

- Hay una descripción del modelo que permitiría reimplementarlo sin leer tu código.
- Los invariantes y casos límite están escritos como pruebas y pasan.
- Un solo comando regenera tablas y figuras, con versiones y semillas fijadas.
- El resultado principal se reporta sobre muchas semillas y en al menos dos topologías de red.
- Todo modelo predictivo se evalúa sin fuga y contra un baseline.
- Si usaste un modelo de lenguaje, constan su versión, la instrucción y el error medido por categoría.
- Otra persona lo ejecutó de verdad, y atendiste por escrito al menos una objeción suya.
- El documento de límites dice qué afirmaciones sobre sociedades reales no se siguen de nada de lo anterior.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Los modelos de agentes muestran qué patrones pueden salir de reglas individuales simples.
> - Las redes ponen el foco en quién está conectado con quién; la teoría de juegos, en qué le conviene a cada uno.
> - Con datos, textos y predicciones, el peligro es que se cuele la respuesta o que se mida otra cosa.
> - Todo resultado se compara con la alternativa más tonta posible.
> - Otra persona tiene que poder repetir tu trabajo sin hablar contigo.
>
> **Si te quedas con una sola idea:** en este bloque un resultado malo se ve igual de bien que uno bueno, así que hay que ir a revisarlo.
>
> 💡 **Tip:** Lee las clases en el orden del bloque y deja la de reproducibilidad siempre a mano.
>
> 💡 **Tip:** No necesitas dominar todas las técnicas. Para cada una, apréndete su manera típica de fallar.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books. — Los torneos del dilema del prisionero iterado; lee la primera parte junto con C057.
- Axtell, R. L., Epstein, J. M., Dean, J. S., Gumerman, G. J., Swedlund, A. C., Harburger, J., Chakravarty, S., Hammond, R., Parker, J. y Parker, M. (2002). *Population growth and collapse in a multiagent model of the Kayenta Anasazi in Long House Valley*. Proceedings of the National Academy of Sciences. — El caso arqueológico de referencia para modelos de agentes; atiende a cómo se ajustó.
- Centola, D. y Macy, M. (2007). *Complex contagions and the weakness of long ties*. American Journal of Sociology. — Por qué difundir conductas arriesgadas no es como difundir noticias; central para C056.
- Epstein, J. M. y Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press. — El manifiesto generativo con sus modelos; empieza por el primer capítulo.
- Gilardi, F., Alizadeh, M. y Kubli, M. (2023). *ChatGPT outperforms crowd workers for text-annotation tasks*. Proceedings of the National Academy of Sciences. — Evidencia temprana sobre anotación con modelos de lenguaje; léelo preguntando hasta dónde se generaliza.
- Granovetter, M. S. (1973). *The strength of weak ties*. American Journal of Sociology. — El argumento clásico sobre vínculos débiles; lectura breve previa a C056.
- Grimm, V. et al. (2006). *A standard protocol for describing individual-based and agent-based models*. Ecological Modelling. — El protocolo ODD; úsalo como plantilla para el caso.
- Grimmer, J. y Stewart, B. M. (2013). *Text as data: The promise and pitfalls of automatic content analysis methods for political texts*. Political Analysis. — La mejor introducción a validar métodos de texto; base de C059.
- Hegre, H. et al. (2019). *ViEWS: A political violence early-warning system*. Journal of Peace Research. — Cómo se construye y evalúa un sistema público de pronóstico de violencia; leer con C088.
- Kapoor, S. y Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. — Taxonomía de la fuga y reanálisis de la predicción de guerra civil; lectura obligatoria antes de entrenar nada.
- Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press. — Instituciones de cooperación en casos reales; comienza por el capítulo de casos de larga duración.
- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology. — Lista operativa para C060; se lee en veinte minutos.
- Schelling, T. C. (1971). *Dynamic models of segregation*. Journal of Mathematical Sociology. — El modelo de agentes fundacional; léelo y reprodúcelo.
- Ward, M. D., Greenhill, B. D. y Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Por qué una variable significativa puede no predecir; acompaña C088.
- Watts, D. J. y Strogatz, S. H. (1998). *Collective dynamics of 'small-world' networks*. Nature. — La formalización del mundo pequeño; corto y muy claro.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B09 · Dinámica de sistemas y simulación](../B09-dinamica-de-sistemas-y-simulacion/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B11 · Historia comparada, América Latina y Chile →](../B11-historia-comparada-america-latina-y-chile/README.md) |
