| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01 · Fundamentos y epistemología](../B01-fundamentos-y-epistemologia/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B03 · Matemáticas para sistemas sociales →](../B03-matematicas-para-sistemas-sociales/README.md) |

# B02 · Fuentes, historia y datos

> *Ningún modelo es mejor que la manera en que se produjo su dato*

**7 clases** · [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De dónde salen los números históricos. Una celda que dice «población: 3.200» parece un dato simple, pero detrás hay alguien que contó, gente que quedó fuera, copias, vacíos y decisiones. El bloque sigue ese recorrido con un caso: la población y el tributo de los Andes coloniales.
>
> **Piénsalo así.** Es como hacer el árbol genealógico de tu familia. Tienes actas, fotos sin fecha, lo que cuenta un tío y tres primos con el mismo nombre. Antes de sacar conclusiones tienes que saber de dónde viene cada dato y qué no está.
>
> **Al terminar vas a poder** auditar una base de datos histórica: preguntar por sus fuentes, sus vacíos, sus lugares y sus transformaciones antes de calcular nada.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B02](../../assets/diagramas/bloques/B02.svg)

## 📋 Las 7 clases

| ID | Clase | Evidencia |
|---|---|---|
| C007 | [Fuentes primarias y secundarias](C007-fuentes-primarias-y-secundarias.md) | `METODO` |
| C008 | [Seshat y codificación histórica](C008-seshat-y-codificacion-historica.md) | `MODERADA` |
| C009 | [Paneles sociedad-tiempo](C009-paneles-sociedad-tiempo.md) | `METODO` |
| C010 | [Valores faltantes y certeza](C010-valores-faltantes-y-certeza.md) | `METODO` |
| C011 | [Territorios, mapas y fronteras](C011-territorios-mapas-y-fronteras.md) | `METODO` |
| C012 | [ETL, calidad y licencias](C012-etl-calidad-y-licencias.md) | `METODO` |
| C074 | [Proxies arqueológicos y paleodemográficos](C074-proxies-arqueologicos-y-paleodemograficos.md) | `DEBATIDA` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B02](../../labs/B02.md).

## 📚 Al terminar podrás

1. Evaluar una fuente por autoría, propósito y sesgo de conservación
2. Diseñar un codebook que dos personas apliquen igual
3. Construir un panel sociedad-tiempo sin claves ambiguas
4. Tratar los faltantes sin convertirlos en ceros
5. Documentar procedencia, transformaciones y licencia de un dataset

## 🎯 De qué trata este bloque

Abre cualquier base de datos histórica y mira una celda. Dice, por ejemplo, 3.200 en una columna llamada `población`, en la fila de una provincia andina, para el año 1575. Parece el objeto más humilde del mundo: un número en su sitio. Ahora pregúntale de dónde viene. Alguien, en el siglo XVI, contó o dijo haber contado a ciertas personas, que probablemente eran varones obligados a pagar tributo y con certeza no eran «la población». Lo hizo por encargo de alguien que quería cobrar, ante gente que quería pagar menos, a través de un intérprete. Un escribano lo puso por escrito. Un archivo lo conservó, mientras perdía otros. Un editor del siglo XX lo transcribió. Un historiador lo multiplicó por un factor para pasar de tributarios a habitantes. Un asistente lo copió desde el libro del historiador a una hoja de cálculo. Y un programa lo leyó, quizá interpretando el punto de los miles como una coma decimal.

Este bloque trata de esa biografía. Su lema es que ningún modelo es mejor que la manera en que se produjo su dato, y la frase debe tomarse en su sentido literal: hay errores introducidos en esa cadena que ninguna técnica posterior puede detectar, porque para cuando llega la técnica la información necesaria para detectarlos ya no está. Un estimador no sabe que las filas ausentes son las de los pueblos que se despoblaron. Una regresión no sabe que la variable «impuestos» fue codificada con un criterio en México y con otro en los Andes. Lo tienes que saber tú, y lo tienes que haber escrito en algún lugar donde viaje con el dato.

La tesis de fondo es que la producción de datos históricos es trabajo intelectual de primer orden, del mismo rango que la modelización. Existe una división del trabajo muy extendida, en la que los historiadores «aportan los datos» y los analistas «hacen la ciencia». El bloque está construido contra esa división. Decidir qué cuenta como funcionario de tiempo completo en un Estado sin salarios es una decisión teórica. Decidir qué hacer con cuatro repartimientos sin revisita es una decisión inferencial. Decidir qué polígono representa a una sociedad que tenía gente en el altiplano y en la costa es una decisión sobre qué es esa sociedad. Quien toma esas decisiones ya está modelando, lo sepa o no.

El recorrido sigue la cadena en orden. Se empieza por la fuente y la crítica que le corresponde (C007), que es oficio de historiador. Se sigue con la codificación, el paso de una descripción a un valor comparable, tomando como referencia la base Seshat (C008). Después viene la forma de la tabla: el panel, con sus unidades que nacen, se fusionan y desaparecen (C009). Luego, lo que no está: valores faltantes y grados de certeza (C010). Luego, dónde está: territorios, mapas y fronteras (C011). Luego, cómo se mantiene todo eso en pie cuando hay código, errores de digitación y derechos de terceros (C012). Y el bloque termina donde termina la escritura: qué se puede saber de una población que no dejó listas, a partir de restos arqueológicos y fechas de radiocarbono (C074).

En cada estación aprenderás una herramienta concreta, y conviene que sepas de antemano que ninguna es difícil. Una ficha de fuente, una medida de acuerdo entre codificadores, una descomposición de un promedio, unas cotas que se calculan con sumas, una interpolación con pesos, una regla de validación contable. La dificultad está en otra parte: en acordarse de aplicarlas cuando el resultado ya es bonito, y en aceptar lo que responden. Con frecuencia responden que el signo de un cambio no está identificado. Aprender a escribir esa frase sin sentir que has fracasado es uno de los logros del bloque.

Viene después de B01 por una razón. Allí aprendiste a formular una pregunta que pueda salir mal. Aquí aprendes que puede salir mal de dos maneras muy distintas, porque la hipótesis era falsa o porque el dato no decía lo que creías, y que confundirlas es el modo más corriente de publicar un hallazgo que no existe. Y viene antes de B03 y B04 por otra: la matemática y la estadística que vienen después operan sobre tablas, y es mejor que sepas qué es una tabla antes de que te parezca natural tener una.

## 🧭 De dónde viene el problema

![Seis corrientes, de Bloch en 1949 a los principios CARE en 2020, que se juntan en el trabajo con datos históricos: sospechar del documento, los Andes como laboratorio, los datos faltantes, el espacio, la codificación a gran escala y la circulación de los datos.](../../assets/diagramas/bloques/B02-origen.svg)

La sospecha hacia los documentos es anterior a cualquier estadística. La erudición moderna se formó en buena medida aprendiendo a detectar falsificaciones: comparar escrituras, fórmulas, anacronismos de lengua, cadenas de copia. Durante mucho tiempo la pregunta central fue la autenticidad, si el documento es lo que dice ser. En el siglo XX la pregunta se desplazó. Marc Bloch, en un libro escrito durante la Segunda Guerra Mundial y publicado póstumamente, insistió en que un documento no dice nada hasta que se lo interroga, y en que los testimonios más valiosos suelen ser los involuntarios, aquello que alguien dejó ver mientras intentaba decir otra cosa (Bloch, 1949). Un padrón fiscal miente sobre la población de maneras muy informativas sobre el fisco.

El segundo desplazamiento fue hacia lo que falta. Michel-Rolph Trouillot mostró, pensando en la revolución haitiana, que los silencios de la historia se producen en momentos distintos: cuando se crean las fuentes, cuando se reúnen en archivos, cuando se extraen para narrar y cuando se decide qué narración importa (Trouillot, 1995). Para un analista de datos, esa secuencia tiene una traducción inmediata. Cada momento es un proceso de selección, y los procesos de selección sesgan.

Los Andes fueron uno de los laboratorios donde esa manera de leer dio frutos extraordinarios. John Murra tomó visitas administrativas coloniales, documentos hechos para calcular cuánto se podía cobrar, y reconstruyó con ellas formas de organización económica que sus redactores no se proponían describir, entre ellas el control simultáneo de tierras en pisos ecológicos distantes (Murra, 1975). En paralelo, la demografía histórica intentó contar la catástrofe. Noble David Cook produjo para el Perú indígena una reconstrucción región por región en la que los supuestos de conversión, de tributarios a habitantes y de un corte a otro, ocupan un lugar central (Cook, 1981). Que estimaciones serias de la población andina anterior a la invasión difieran por un orden de magnitud enseña cuánto de una cifra puede estar en los supuestos.

La tercera corriente viene de la estadística, y empieza por tomarse en serio la celda vacía. Donald Rubin mostró en 1976 que la posibilidad de ignorar los datos faltantes depende del mecanismo que los hizo faltar, y con ello convirtió la ausencia en un objeto de modelado (Rubin, 1976). Más tarde, Charles Manski insistió en la pregunta previa: qué se puede concluir antes de suponer nada sobre ese mecanismo, y cuánto compra cada supuesto que se añade (Manski, 2003). En geografía ocurrió algo análogo con el espacio. Stan Openshaw sistematizó el problema de la unidad espacial modificable: con los mismos individuos, cambiar los límites de las zonas cambia las correlaciones que se obtienen (Openshaw, 1984).

La cuarta corriente es la comparación a gran escala con ordenadores. La idea de codificar muchas sociedades en variables comunes tiene antecedentes etnográficos antiguos, y en la última década larga tomó forma histórica en Seshat: Global History Databank, que registra rasgos de organización social con referencias, rangos e indicaciones de desacuerdo (Turchin et al., 2015). Su existencia hizo posibles análisis que antes eran impensables, y también hizo visibles sus riesgos: parte de la discusión más dura en cliodinámica ha girado sobre cómo se trataron códigos de ausencia y de desconocimiento (Beheim et al., 2021).

La última capa es infraestructural y política. Conforme los datos se volvieron objetos que circulan, hubo que decidir cómo documentarlos para que otros puedan encontrarlos y reutilizarlos, lo que se formuló en los principios FAIR (Wilkinson et al., 2016), y quién tiene autoridad sobre los que describen a pueblos indígenas, lo que se formuló en los principios CARE (Carroll et al., 2020). El bloque recorre esas cinco herencias como si fueran una sola, porque en un proyecto real llegan juntas, el mismo martes, en la misma hoja de cálculo.

## 🏛️ El caso del bloque

![Chucuito, 1567: una cifra de unos veinte mil y otra de unos quince mil parecen dar una caída del 25 %, pero la resta supone cinco cosas dudosas, y cada clase del bloque investiga una de las preguntas que esa resta salta.](../../assets/diagramas/bloques/B02-caso.svg)

El caso es la reconstrucción de la población y el tributo de los Andes centrales a partir de fuentes coloniales, en los siglos XVI y XVII. Se eligió porque reúne todos los problemas del bloque en un mismo material.

La escena inicial puede ser Chucuito, a orillas del Titicaca, en 1567. Garci Diez de San Miguel recorre la provincia lupaqa para averiguar cuánta gente hay y cuánto puede tributar, y deja un documento extenso, publicado en 1964 (Diez de San Miguel, 1964). En él conviven el recuerdo de un recuento de época inca, conservado en quipu y declarado ante el visitador, del orden de veinte mil unidades tributarias, y un conteo colonial del orden de quince mil. La resta es tentadora: una caída de la cuarta parte. Y la resta supone que quipucamayoc y escribano contaban la misma unidad, en el mismo perímetro, sin que nadie tuviese interés en agrandar el pasado o achicar el presente, y que quien falta ha muerto.

Cada clase vuelve a ese material con una pregunta nueva. C007 pregunta quién produjo la cifra, con qué fin y por cuántas manos pasó. C008 pregunta cómo se codifica el tributo inca, que se prestaba sobre todo en trabajo (Murra, 1980), en una variable que también deba servir para sociedades con moneda. C009 pregunta qué le ocurre a una serie de tributarios por repartimiento cuando los repartimientos pequeños dejan de ser revisitados y salen del promedio. C010 pregunta qué puede decirse de un corregimiento cuando faltan las revisitas de la puna, precisamente. C011 pregunta qué superficie tiene una sociedad distribuida en archipiélago, y qué le hace a cualquier mapa de asentamientos el reasentamiento general de la población indígena en reducciones ordenado por el virrey Toledo (Mumford, 2012). C012 pregunta cómo se publica el panel resultante de modo que otro pueda rehacerlo y sin apropiarse de lo ajeno. Y C074 pregunta por el denominador que ninguna fuente colonial puede dar: cuánta gente había antes, mirada desde la arqueología.

Conviene advertir qué se hace con cifras reales y qué con cifras inventadas. Los casos de apertura remiten a documentos y a literatura verdaderos, con magnitudes redondeadas cuando la lección no depende del dígito. Los ejemplos de cálculo usan repartimientos ficticios, declarados como tales, para que puedas manipularlos sin atribuir a ningún archivo un número que no contiene. Mantén esa misma separación en tus propios trabajos.

Hay, por último, una dimensión del caso que no es técnica. Estas cifras describen un derrumbe demográfico provocado por epidemias, guerra, desplazamiento y explotación laboral. Detrás de la celda que dice «tributario ausente» puede haber una muerte, una huida deliberada o una familia que logró hacerse invisible para sobrevivir. El rigor con los denominadores es también una forma de respeto, porque distinguir esas tres cosas, o admitir que la fuente no permite distinguirlas, es negarse a contar su historia con la categoría del recaudador.

## 📖 Capítulo por capítulo

### C007 · Fuentes primarias y secundarias

![Fuentes primarias y secundarias, en un dibujo](../../assets/diagramas/clases/C007.svg)

*[Abrir la clase C007 completa →](C007-fuentes-primarias-y-secundarias.md)*

La pregunta de la clase es qué puede sostener un número que viene del pasado.

La idea central es que esa pregunta se descompone en cuatro: qué contó quien produjo la cifra, a quién dejó fuera, con qué interés lo hizo y por cuántas manos pasó antes de llegar a ti. La distinción entre fuente primaria y secundaria es apenas el comienzo, porque una misma fuente puede ser excelente para una pregunta y pésima para otra. La visita de Chucuito es evidencia muy buena de que en 1567 el tamaño de la población era objeto de negociación fiscal, evidencia buena de las categorías con que se contaba y evidencia débil del número de personas vivas. La fiabilidad se predica de la relación entre un documento y una afirmación.

La segunda idea es la de independencia. El ejemplo trabajado te da cuatro afirmaciones sobre un repartimiento ficticio en 1575: una retasa, la relación de un corregidor, un padrón parroquial y la cifra de un manual moderno. Parecen cuatro fuentes. Son dos raíces: el corregidor copió la retasa y el manual la multiplicó por cinco. Con las dos raíces independientes, cada una convertida a habitantes mediante rangos declarados, se intersecan dos intervalos y se obtiene una horquilla mucho más estrecha, de la cual queda fuera la cifra que circula en la literatura. Tres citas concordantes pueden ser un solo testimonio repetido tres veces.

Lo que cuesta entender es que la crítica tiene que convertirse en campos. Un historiador puede llevar sus reservas en la prosa y en las notas al pie. En cuanto ejecutas código, la prosa desaparece. Si la observación «el declarante tenía interés en una cifra baja» no existe como columna `interes` con un valor, no participará en ningún análisis de sensibilidad y nadie la verá. Acostúmbrate a preguntar, de cada advertencia que se te ocurra: en qué variable va.

El error habitual es tratar la edición como si fuera el documento. Entre ambos hay decisiones de lectura, de normalización y a veces erratas, y la referencia que sirve es la que permite a otro abrir la misma página.

Esta clase recoge de C006 la advertencia sobre quién produce el registro y la vuelve procedimiento. Conduce a C008 por una vía natural: ya sabes qué dice una fuente sobre un lugar; ahora quieres hacer que cien fuentes sobre cien lugares contesten la misma pregunta.

### C008 · Seshat y codificación histórica

![Seshat y codificación histórica, en un dibujo](../../assets/diagramas/clases/C008.svg)

*[Abrir la clase C008 completa →](C008-seshat-y-codificacion-historica.md)*

La pregunta es cómo se convierte una descripción histórica en un valor comparable entre sociedades, y cómo se usa con criterio una base donde otros ya lo hicieron.

La idea central es que codificar consiste en fijar, antes de mirar los resultados, una definición, unos valores admisibles, una regla de evidencia y una prueba de acuerdo. Seshat es el caso de referencia: registra variables de organización social para sociedades delimitadas en espacio y tiempo, con citas, rangos y la posibilidad de marcar incertidumbre o desacuerdo entre especialistas (Turchin et al., 2015). Su unidad básica es una afirmación sobre una variable, en una polidad, durante un intervalo, con su justificación. Entender eso cambia cómo lees cualquier resultado construido sobre ella.

El caso de apertura es muy bueno. Dos estudiantes deben codificar si el dominio inca tenía «impuestos». Ambos leen bibliografía seria. La primera parte de Murra, para quien el Estado obtenía ante todo trabajo por turnos y lo aplicaba a tierras estatales (Murra, 1980). Una codifica presente; el otro, ateniéndose a una definición que exige extracción de la propiedad o el ingreso del súbdito, codifica ausente. Comparten los hechos y discrepan sobre la categoría. Si esa definición se deja intacta, un análisis detectará la *aparición* de la tributación en los Andes con el régimen colonial, y lo que habrá detectado es una propiedad del cuestionario.

El ejemplo trabajado te enseña la kappa de Cohen. Dos codificadoras coinciden en el 80 % de veinte celdas, lo que suena bien, hasta que se descuenta el acuerdo esperable por azar y queda en 0,53. Al leer los desacuerdos, tres de cuatro tienen la misma causa: el libro no decía si una gran obra de irrigación basta para inferir trabajo obligatorio. Se repara la regla y la kappa sube a 0,85, con dos advertencias: parte de la mejora se compró mandando los casos difíciles a «desconocido» y la regla se ajustó mirando esas mismas celdas.

Cuesta aceptar que un desacuerdo entre codificadores competentes es información. La tentación es resolverlo por mayoría y borrar la huella. Conservarlo permite después preguntar si el resultado depende de la lectura de un bando.

La clase toma de C007 la crítica de la fuente individual y la multiplica por cien casos. Entrega a C009 un conjunto de valores que todavía no es una tabla: falta decidir qué es una fila.

### C009 · Paneles sociedad-tiempo

![Paneles sociedad-tiempo, en un dibujo](../../assets/diagramas/clases/C009.svg)

*[Abrir la clase C009 completa →](C009-paneles-sociedad-tiempo.md)*

La pregunta es cómo diseñar una tabla que permita comparar unidades entre sí y cada unidad consigo misma a lo largo del tiempo.

La idea central es que un panel exige cuatro decisiones antes de llenarse: cuál es la unidad, cuál la resolución temporal, cuál la clave que identifica cada fila y qué se hará cuando las unidades nazcan, mueran, se fusionen, se dividan o no sean observadas. Ninguna es vistosa. Todas tienen la propiedad de que, si se toman mal, el programa corre igual y devuelve coeficientes con tres decimales.

El mecanismo que debes llevarte es el efecto de composición: un promedio puede subir aunque todas las unidades estén bajando. El ejemplo trabajado lo muestra con cinco repartimientos ficticios. La media de tributarios por repartimiento pasa de 820 en 1600 a 910 en 1625, y alguien escribe que comenzó una recuperación del 11 %. Pero en 1625 solo hay dato de tres, y faltan los dos más pequeños. Comparados consigo mismos, esos tres cayeron un 16 %. La descomposición es exacta: la caída dentro de las unidades fijas resta 173 a la media y la salida de las pequeñas le suma 263. Después viene el segundo giro: si los dos ausentes fueron agregados a sus vecinos, la región entera cayó un 33 %; si simplemente no fueron revisitados, el total de 1625 es desconocido y lo honesto es un intervalo, entre un 13 % y un 33 % de caída bajo supuestos declarados.

No es un riesgo de laboratorio. Cualquiera que trabaje con conteos coloniales irregulares tiene que decidir qué observaciones son enlazables entre sí, que es exactamente el trabajo que Cook tuvo que hacer región por región (Cook, 1981).

Lo que cuesta entender es que ninguna celda del informe erróneo era falsa. Estamos entrenados para buscar errores en los valores, y este error estaba en una operación que nadie escribió: tratar tres promedios sobre tres conjuntos distintos de unidades como la historia de un solo conjunto. El hábito protector es barato. Junto a toda serie agregada, publica cuántas unidades entran en cada fecha y cuáles.

De C008 la clase toma los valores codificados y les da estructura. A C010 le entrega la pregunta que acaba de asomar: por qué faltan los que faltan, y qué se puede decir a pesar de ello.

### C010 · Valores faltantes y certeza

![Valores faltantes y certeza, en un dibujo](../../assets/diagramas/clases/C010.svg)

*[Abrir la clase C010 completa →](C010-valores-faltantes-y-certeza.md)*

La pregunta es qué hacer con una celda vacía sin inventar y sin paralizarse.

La idea central es que todo tratamiento de los faltantes es un supuesto sobre datos que no viste. Eliminar las filas incompletas supone que se parecen a las completas. Rellenar con la media supone eso y además finge que no hay variación. Imputar con un modelo supone que la ausencia se explica por lo que sí observas. La tipología de Rubin ordena esos casos según de qué dependa la probabilidad de que un valor falte: de nada relevante, de variables observadas o del propio valor no observado (Rubin, 1976). El tercer caso es el difícil y, en historia, el frecuente.

El caso de apertura lo hace palpable. Faltan las revisitas de los cuatro repartimientos más altos de un corregimiento de doce. Puede que se perdiera un legajo, que la puna fuera cara de visitar, que no quedara nadie a quien cobrar o que allí se escondiera gente huida de otros lados. Los ocho documentos conservados son idénticos en los cuatro mundos, de modo que ninguna operación sobre ellos te dirá en cuál estás.

El ejemplo trabajado aplica las cotas de Manski (Manski, 2003). Los ocho revisitados perdieron en promedio un 20 %. Sin supuesto alguno sobre los ausentes, más allá de un rango lógico amplio, la caída del corregimiento está entre −3 % y 47 %: ni el signo está fijado. Añades que ninguno de puna creció y el suelo sube a 13 %. Añades, con un diezmo como argumento, que ninguno perdió más del 60 % y el techo baja a 33 %. Y luego das la vuelta a la pregunta: para que la caída hubiese superado el 25 %, los cuatro ausentes tendrían que haber perdido en promedio más que el peor de los ocho documentados. Una disputa abstracta se ha convertido en una pregunta de archivo.

Cuesta entender que la confianza también es un dato. «1.200 tributarios contados casa por casa» y «unos mil indios según el cura» no deben ocupar la misma columna como si fueran lo mismo. Y cuesta recordar que codificar «desconocido» como «ausente» puede invertir el resultado de un estudio entero, como se discutió a propósito de los dioses moralizantes en Seshat (Beheim et al., 2021), en un artículo que *Nature* terminó retractando en 2021.

C009 mostró que los ausentes cambian un promedio; esta clase enseña a acotar cuánto. C011 aplica la misma disciplina a otro supuesto que suele pasar callado: el lugar.

### C011 · Territorios, mapas y fronteras

![Territorios, mapas y fronteras, en un dibujo](../../assets/diagramas/clases/C011.svg)

*[Abrir la clase C011 completa →](C011-territorios-mapas-y-fronteras.md)*

La pregunta es de qué lugar es una cifra, y cuánto depende el resultado de cómo se conteste.

La idea central es que la unidad espacial se construye. Hay territorios que se definen por un perímetro y otros que se definen por una lista de gente o de lugares sujetos a una autoridad. Proyectar un polígono actual sobre el pasado convierte silenciosamente los segundos en los primeros. Y aun cuando hubiese perímetro, cambiar la zonificación cambia densidades, tasas y correlaciones, que es el problema que Openshaw sistematizó (Openshaw, 1984).

El caso de apertura es la densidad de población de los lupaqa. Si trazas un polígono alrededor de los pueblos del altiplano, cuentas a gente que dependía de la provincia y vivía en valles de la costa, y dejas fuera las tierras que esa gente trabajaba. Si agrandas el polígono hasta incluir esas «islas», incorporas miles de kilómetros cuadrados intermedios que nadie de Chucuito controlaba. El archipiélago que describió Murra (Murra, 1975) no admite un polígono continuo que lo represente bien. Y unos años después del conteo, las reducciones toledanas reordenan físicamente el poblamiento (Mumford, 2012), de modo que comparar mapas de asentamientos de 1550 y 1590 mide en parte una política.

El ejemplo trabajado te enseña a interpolar. Dos repartimientos ficticios de 1575 deben compararse con dos corregimientos de 1690 cuyo límite corre en otra dirección. El total cae un 40 %, y eso no depende de nada. Pero si repartes la población de 1575 en proporción a la superficie, el valle aparece creciendo un 35 % y la puna desplomándose; si la repartes según dónde estaban los pueblos y los andenes, ambas zonas caen en torno al 40 %. Con los mismos cuatro conteos, una historia de divergencia dramática o una de caída generalizada.

Cuesta entender que un mapa persuade más de lo que informa. Una coropleta con límites nítidos comunica una precisión que ninguno de sus insumos tenía. El hábito que propone la clase es reportar primero lo invariante, el total en un perímetro común, y presentar la distribución interna con el supuesto que la produce a la vista.

Con C009 y C010 resolviste quién está en la tabla y quién falta; con esta, dónde está. C012 se ocupa de que todas esas decisiones sobrevivan al contacto con un ordenador y con otras personas.

### C012 · ETL, calidad y licencias

![ETL, calidad y licencias, en un dibujo](../../assets/diagramas/clases/C012.svg)

*[Abrir la clase C012 completa →](C012-etl-calidad-y-licencias.md)*

La pregunta es cómo se consigue que cada número de un informe tenga una historia recuperable y un permiso conocido.

La idea central es una arquitectura por capas. Lo recibido se guarda intacto, con una suma de verificación. Las transformaciones se hacen con código, en pasos que pueden rehacerse. Las correcciones manuales viven en un archivo aparte que dice qué se cambió, por qué, quién y cuándo. Y sobre cada capa corren reglas de validación que fallan ruidosamente: rangos plausibles, claves únicas, sumas que deben cuadrar. ETL, la sigla inglesa de extraer, transformar y cargar, es el nombre industrial de algo que un buen editor de fuentes reconocería como aparato crítico.

El caso de apertura muestra por qué. Una asistente transcribe `1.250` pesos con punto de miles, el programa está configurado en inglés y lee uno coma veinticinco. No hay mensaje de error. Semanas después, el modelo descubre que la presión fiscal se desplomó en una región, que resulta ser la que ella transcribió, y alguien le encuentra una explicación histórica bastante buena.

El ejemplo trabajado es una retasa ficticia de cuatro filas. En cada fila, tributarios por tasa debe dar el monto. Una no cuadra: dice 3.510 donde el producto da 3.150. El gran total declarado por el documento difiere de la suma transcrita exactamente en esos 360 pesos. Antes de corregir nada se abre la edición, porque hay dos mundos posibles: si la edición dice 3.150, el error es tuyo y se corrige dejando registro; si dice 3.510, el error estaba en la fuente, el valor se conserva y se añade una bandera. Esa distinción es el núcleo de la clase.

Cuesta entender la parte de derechos, porque se quiere que haya una sola respuesta y hay varias. El documento colonial puede estar en dominio público mientras la edición, el escaneo y la base que lo sistematiza tienen regímenes distintos. FAIR te dice cómo hacer encontrable y reutilizable un conjunto (Wilkinson et al., 2016); CARE te recuerda que, cuando describe a pueblos indígenas, que algo pueda abrirse no resuelve quién tiene autoridad para abrirlo (Carroll et al., 2020).

Esta clase recoge las decisiones de las cinco anteriores y les da soporte. C074 cierra el bloque preguntando qué hacemos cuando no hay nada que transcribir.

### C074 · Proxies arqueológicos y paleodemográficos

![Proxies arqueológicos y paleodemográficos, en un dibujo](../../assets/diagramas/clases/C074.svg)

*[Abrir la clase C074 completa →](C074-proxies-arqueologicos-y-paleodemograficos.md)*

La pregunta es qué afirmación demográfica soporta un resto material.

La idea central es una escalera de compromisos. «Hubo gente aquí», «hubo más actividad registrable en este siglo que en el anterior», «la población creció» y «la población pasó de cuarenta mil a noventa mil personas» son cuatro afirmaciones, y cada peldaño exige supuestos adicionales sobre cuántos restos produce una persona, cuántos se conservan, cuántos se buscan y cómo se datan. A ti el resultado suele llegarte ya subido al último peldaño, en una columna llamada `población`. La destreza consiste en saber bajarlo.

El caso de apertura es el artículo en que John Rick propuso tratar las fechas de radiocarbono del precerámico peruano como datos sobre la ocupación humana, y dedicó buena parte de su argumento a los procesos que se interponen entre la gente y la fecha (Rick, 1987). Un tramo con pocas fechas puede significar que la gente se fue, que se concentró en refugios poco excavados, que sus sitios quedaron enterrados o erosionados o que los proyectos arqueológicos dataron preferentemente otras épocas. Las cuatro historias dibujan el mismo valle en la curva y solo la primera es una caída regional de población. En el área centro-sur andina, con el norte de Chile dentro, esa discusión tiene consecuencias directas.

El ejemplo trabajado desmonta una cuadruplicación. Un valle ficticio tiene 30 fechas en una ventana temprana y 120 en una tardía. Corregida la pérdida de material con la antigüedad, la razón baja de 4 a unos 2,55. Corregido que se excavó el doble en sitios tardíos, baja a 1,28. Y si cada persona tardía producía una vez y media más contextos datables, la razón es 0,85: una disminución. Propagando rangos razonables, la población tardía pudo ser desde la mitad hasta más del doble de la temprana. Un segundo proxy con sesgos distintos, la superficie doméstica prospectada, es lo que permite inclinarse por un aumento, sin fijar su magnitud.

Lo que cuesta entender es que aumentar el tamaño de la muestra no arregla esto. Diez mil fechas con el mismo sesgo de muestreo estiman con gran precisión el sesgo.

La clase es C010 en versión arqueológica, con un mecanismo de ausencia que puede depender de la variable de interés, y cierra el círculo abierto en C007. Con ella sales hacia B03, donde aprenderás a manejar tasas, crecimientos e índices sobre números de cuya fabricación ya sabes desconfiar.

## ⚖️ Debates abiertos

![Cinco debates abiertos del bloque, cada uno con dos posiciones enfrentadas y la grieta que las separa: codificar a gran escala, modelar o acotar los datos faltantes, el tamaño del derrumbe demográfico andino, datos abiertos frente a autoridad de las comunidades y la extracción con modelos de lenguaje.](../../assets/diagramas/bloques/B02-debate.svg)

El primer debate es si la codificación a gran escala pierde más de lo que gana. Sus defensores sostienen que la historia comparada ya codifica, solo que de manera implícita, dentro de la cabeza del comparatista, y que hacer explícita la operación la vuelve criticable. Sus críticos, entre ellos muchos historiadores especialistas, responden que la forma de la pregunta impone una ontología, que la celda «presente» aplana disputas enteras y que la cita adjunta da una apariencia de respaldo a lecturas que sus propios autores rechazarían. Ambos tienen parte de razón, y el desacuerdo productivo es más estrecho de lo que parece: para qué variables, con qué regla de evidencia, con qué participación de especialistas en el control y con qué análisis de sensibilidad a las celdas disputadas.

El segundo es qué hacer cuando el mecanismo de ausencia depende de lo que no se ve. Una escuela prefiere modelar: imputación múltiple, información auxiliar, modelos explícitos de selección, porque negarse a estimar deja el campo a quien estimará peor. Otra prefiere acotar, en la línea de Manski, porque un estimador puntual obtenido con supuestos no contrastables acaba citándose sin los supuestos. La primera produce números utilizables y frágiles. La segunda produce intervalos honestos y a veces tan anchos que no deciden nada. No hay regla general para elegir, pero sí una obligación común: que el lector pueda ver qué parte de la conclusión viene de los datos.

El tercero atraviesa toda la demografía histórica americana: la magnitud del derrumbe. La existencia de una catástrofe demográfica de enormes proporciones no está en disputa. Sí lo están la población de partida, el peso relativo de epidemias, violencia, explotación y desorganización de la reproducción, y cuánta de la caída de *tributarios* corresponde a muerte y cuánta a huida, cambio de categoría u ocultamiento. El problema metodológico es que la cifra inicial suele obtenerse retrocediendo desde conteos posteriores con factores que incorporan una teoría de la propia caída. La arqueología ofrece un camino independiente en principio y, como muestra C074, muy incierto en la práctica. Es posible que la respuesta correcta para algunas regiones sea un intervalo que nunca se estrechará mucho.

El cuarto es político y epistemológico a la vez: apertura y soberanía. La reproducibilidad pide datos abiertos. La gobernanza indígena de datos pide que las comunidades descritas tengan autoridad sobre su uso (Carroll et al., 2020). En muchos casos ambas exigencias conviven sin dificultad. En otros chocan: ubicaciones de sitios funerarios, genealogías, registros levantados bajo coerción. Hay quien sostiene que un documento colonial público es patrimonio de todos y que restringir su sistematización produce una segunda pérdida. Hay quien responde que la publicidad del documento fue ella misma un acto del poder que lo produjo. Trouillot es útil aquí porque impide la salida fácil: abrir un archivo no deshace los silencios con que fue construido (Trouillot, 1995).

Finalmente, hay un debate incipiente sobre la extracción asistida por modelos de lenguaje. Leer miles de folios con ayuda automática promete bases que ningún equipo podría construir a mano. También introduce un productor de errores nuevo, cuyos errores son plausibles, fluidos y posiblemente correlacionados entre sí. Qué constituye procedencia suficiente para un valor propuesto por un modelo, y qué fracción debe verificar una persona contra la imagen, son preguntas todavía sin estándar asentado.

## 🛠️ Cómo estudiar este bloque

Elige desde el principio una fuente pequeña y real que puedas abrir: un censo provincial publicado, una serie de precios de un anuario, un padrón editado, las tablas de un artículo de historia regional. Unas decenas de filas bastan. Será tu material durante todo el bloque, y le harás lo que cada clase enseña: ficha de fuente tras C007, libro de códigos tras C008, estructura de panel tras C009, mapa de ausencias tras C010, declaración de unidad espacial tras C011 y validaciones tras C012.

Haz el ejercicio de codificación con otra persona. La kappa leída se olvida en una semana; descubrir que alguien inteligente codificó distinto que tú la misma celda, con tu propia definición delante, no se olvida.

Rehaz a mano, en papel, tres cálculos: la descomposición de C009, las cotas de C010 y la interpolación de C011. Después cambia un supuesto en cada uno y predice la dirección del cambio antes de calcularla.

Lee al menos una fuente primaria editada durante varias horas seguidas. Un interrogatorio completo de la visita de Chucuito enseña sobre producción de datos más que cualquier manual.

C074 puede leerse en paralelo con C010, porque son el mismo problema en dos materiales. Deja C012 para cuando ya tengas algo que romper.

## ⚠️ Riesgos característicos

El primero es leer un padrón fiscal como si fuera un censo. Un padrón cuenta obligaciones. Entre tributarios y habitantes hay un modelo, con parámetros inciertos, y entre tributarios registrados y tributarios existentes hay otro. Si tu columna se llama `población`, pregúntate quién le puso el nombre.

El segundo es rellenar celdas vacías para que el modelo corra. La presión es real, porque muchas funciones descartan filas o se detienen ante un faltante. Poner un cero donde no se sabe convierte ignorancia en una observación extrema, y poner la media convierte ignorancia en normalidad.

El tercero es proyectar fronteras actuales hacia atrás. «Perú en 1575» o «Chile en 1650» son unidades que importan instituciones futuras a la base de datos y pueden fabricar diferencias nacionales donde no había naciones.

El cuarto es la limpieza que borra evidencia. Un valor que no cuadra, una grafía extraña o un total que no suma pueden ser información sobre el escribano, la copia o una disputa. Corrige en una capa nueva y deja la anterior como estaba.

## ✅ Para dar el bloque por cerrado

El producto es un minidataset histórico construido por ti, con tres componentes: un libro de códigos, la fuente de cada celda hasta el nivel de página o registro y una declaración de lo que el conjunto no contiene.

Compruébalo con cuatro pruebas. Primera: entrega el libro de códigos y cinco fuentes a otra persona y mira si codifica lo mismo que tú. Segunda: señala una celda al azar y llega en menos de cinco minutos desde ella hasta el texto de origen. Tercera: verifica que puedes distinguir, sin ambigüedad, un cero observado, un valor desconocido y una pregunta que no aplica. Cuarta: borra la tabla final y regenérala desde la capa original ejecutando tus pasos.

La declaración de ausencias cierra el trabajo. Debe nombrar qué personas, lugares o años faltan, por qué crees que faltan y qué conclusión te parecería imprudente extraer con este conjunto.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Cada cifra tiene autor, propósito y exclusiones.
> - Comparar sociedades exige reglas de codificación escritas.
> - Una casilla vacía no es un cero.
> - Qué se entiende por «un lugar» puede cambiar el resultado.
> - Sin textos también se puede estimar, con indicadores indirectos y más cautela.
>
> **Si te quedas con una sola idea:** ningún modelo es mejor que la manera en que se produjo su dato.
>
> 💡 **Tip:** Acompaña la lectura con una pregunta fija: ¿qué tuvo que pasar para que este número exista?
>
> 💡 **Tip:** Haz el laboratorio apenas puedas: auditar una tabla enseña más que leer sobre auditarla.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Beheim, B., Atkinson, Q. D., Bulbulia, J., et al. (2021). *Treatment of missing data determined conclusions regarding moralizing gods*. Nature. — Lo que ocurre al colapsar «desconocido» en «ausente»; leer con C010.
- Bloch, M. (1949). *Apologie pour l'histoire ou métier d'historien*. Armand Colin. — La crítica clásica del testimonio; empezar por el capítulo sobre la observación histórica.
- Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). *The CARE Principles for Indigenous Data Governance*. Data Science Journal. — Autoridad indígena sobre los datos; leer con un conjunto andino o mapuche concreto en mente.
- Cook, N. D. (1981). *Demographic Collapse: Indian Peru, 1520–1620*. Cambridge University Press. — La reconstrucción regional de referencia; leer primero los capítulos de método, separando observaciones de supuestos.
- Diez de San Miguel, G. (1964). *Visita hecha a la provincia de Chucuito por Garci Diez de San Miguel en el año 1567*. Casa de la Cultura del Perú. — La fuente central del caso; leer un interrogatorio completo antes que cualquier resumen.
- Manski, C. F. (2003). *Partial Identification of Probability Distributions*. Springer. — El fundamento de las cotas; ir al capítulo inicial sobre resultados faltantes.
- Mumford, J. R. (2012). *Vertical Empire: The General Resettlement of Indians in the Colonial Andes*. Duke University Press. — Historia de las reducciones toledanas; leer preguntando qué le hace esa política a una serie de asentamientos.
- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Las visitas leídas como etnohistoria; empezar por el ensayo sobre el control vertical.
- Murra, J. V. (1980). *The Economic Organization of the Inka State*. JAI Press. — Trabajo, tierras estatales y almacenamiento; base sustantiva para codificar el tributo inca.
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. Geo Books. — Cómo la zonificación cambia los resultados; leer los ejemplos empíricos antes que la discusión general.
- Rick, J. W. (1987). *Dates as data: an examination of the Peruvian preceramic radiocarbon record*. American Antiquity. — El origen del uso demográfico de las fechas; leer primero la discusión de sesgos.
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika. — El artículo fundacional sobre mecanismos de ausencia; leer la introducción y los ejemplos.
- Trouillot, M.-R. (1995). *Silencing the Past: Power and the Production of History*. Beacon Press. — Los momentos en que se produce un silencio; empezar por el primer capítulo.
- Turchin, P., Brennan, R., Currie, T. E., et al. (2015). *Seshat: The Global History Databank*. Cliodynamics. — La presentación de la base; ir a la sección sobre estructura de los datos.
- Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Qué debe cumplir un conjunto reutilizable; usar como lista de comprobación en C012.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01 · Fundamentos y epistemología](../B01-fundamentos-y-epistemologia/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B03 · Matemáticas para sistemas sociales →](../B03-matematicas-para-sistemas-sociales/README.md) |
