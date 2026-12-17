<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C073 · De Ibn Jaldún a Turchin: genealogía de las leyes de la historia](../B01-fundamentos-y-epistemologia/C073-de-ibn-jaldun-a-turchin.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C008 · Seshat y codificación histórica →](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C007 · Fuentes primarias y secundarias

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la crítica de fuentes es un procedimiento establecido del oficio histórico; lo que se discute en cada caso es su aplicación, sobre todo cuando el resultado es una cifra.

![Mapa de la clase C007](../../assets/diagramas/clases/C007.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cuánto le puedes creer a una cifra del pasado. Antes de llegar a tu planilla, ese número pasó por alguien que lo anotó con sus propios intereses, y por copias, ediciones y resúmenes. La clase te enseña a recorrer esa cadena hacia atrás.
>
> **Piénsalo así.** Es como una receta de la bisabuela que te llegó por un audio de tu tía, que se la escuchó a tu mamá. Antes de echarle «tres tazas» de algo, quieres saber quién midió, con qué taza y quién pudo haberse equivocado al repetirla.
>
> **Al terminar vas a poder** mirar una cifra histórica y decir quién la produjo, qué contaba, a quién dejaba fuera y para qué sirve.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1567 el funcionario Garci Diez de San Miguel recorrió por encargo del gobierno colonial la provincia de Chucuito, en la orilla occidental del lago Titicaca, territorio del antiguo señorío lupaqa. Su misión tenía un propósito fiscal explícito: averiguar cuánta gente había, de qué vivía y cuánto podía tributar a la Corona. Interrogó a autoridades indígenas, a religiosos, a españoles residentes, y levantó un documento extenso que fue publicado en Lima en 1964 en la edición de Waldemar Espinoza Soriano (Diez de San Miguel, 1964). John Murra hizo de esa visita una de las piezas centrales de la etnohistoria andina (Murra, 1975).

Entre lo que la visita recoge hay un contraste que sirve para abrir el bloque entero. Por un lado aparece el recuerdo de un recuento de época inca, conservado en quipu y declarado ante el visitador, que atribuía a la provincia del orden de veinte mil unidades tributarias. Por otro, el conteo colonial arroja una cifra sensiblemente menor, del orden de quince mil, con totales que cambian según qué partidas y qué grupos se sumen: que el total dependa de a quién se incluya ya es parte del problema. Trabajamos aquí con magnitudes redondeadas a propósito: la lección no depende del último dígito, y antes de usar un dígito habría que ir a la edición.

Un analista apresurado hace la resta y escribe: «la población de Chucuito cayó alrededor de un 25 % entre el fin del dominio inca y 1567». Detengámonos a enumerar lo que esa frase supone. Supone que la unidad contada por el quipucamayoc y la unidad contada por el escribano son la misma. Supone que la provincia tenía el mismo perímetro, cuando los lupaqa mantenían gente en valles de la costa y en tierras bajas orientales. Supone que el testimonio oral sobre el contenido de un quipu, traducido décadas después por un intérprete y puesto por escrito por un tercero, transmite el número sin alteración. Supone que quienes declararon no tenían motivo para inflar la cifra antigua o deprimir la presente, cuando una población presente pequeña era un argumento para pagar menos. Y supone que la diferencia, si fuese real, corresponde a muertes, cuando puede corresponder a huidas, a ocultamientos o a cambios en quién estaba obligado.

Nada de esto vuelve inútil el documento. Lo vuelve interesante. La visita es evidencia excelente de que en 1567 había una negociación fiscal en la que el tamaño de la población era objeto de disputa, evidencia buena de las categorías con que se contaba y evidencia más débil del número de personas vivas. Aprender a graduar así, pregunta por pregunta, es el contenido de la clase.

## 🎯 Propósito

Acabas de ver cómo una resta de primaria, veinte mil menos quince mil, podía producir una frase sobre la muerte de miles de personas sin que nadie hubiera comprobado que las dos cifras hablaran de lo mismo. Ese es el problema de esta clase. Entre alguien que contó en el siglo XVI y la celda de tu hoja de cálculo hubo un intérprete, un escribano, un archivo, un editor moderno y quizá un historiador que resumió. Cualquiera de ellos pudo cambiar el número, o el significado del número.

Aquí vas a aprender a recorrer esa cadena hacia atrás haciéndole a la cifra cuatro preguntas: qué contó quien la produjo, a quién dejó fuera, qué le convenía decir y por cuántas manos pasó antes de llegarte. Y vas a aprender algo más, que es propio de trabajar con código: guardar esas respuestas como columnas de tu tabla. Un historiador puede escribir sus dudas en una nota al pie. Un programa que calcula un promedio no lee notas al pie, así que la duda que no sea una variable desaparece en cuanto aprietas «ejecutar».

Practicaremos con la población y el tributo de los Andes en los siglos XVI y XVII, el caso que acompaña todo el bloque. Cuando termines, frente a una frase como «la población andina cayó tanto por ciento», tu primer reflejo debería ser preguntar de qué dos documentos salió esa división.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** un documento como fuente primaria o secundaria *respecto de una pregunta determinada*, y justificar por qué la misma obra puede ser ambas cosas.
2. **Aplicar** la crítica externa y la crítica interna a un registro tributario colonial, produciendo una ficha de procedencia completa.
3. **Trazar** la cadena de transmisión de una cifra desde su producción hasta una publicación actual e identificar los eslabones donde pudo alterarse.
4. **Distinguir** testimonios independientes de testimonios dependientes y calcular cuántas observaciones efectivas aporta un conjunto de citas.
5. **Separar** población contada, población obligada a tributar y población residente, y escribir los factores de conversión que se asumen al pasar de una a otra.
6. **Implementar** en Python un registro de afirmaciones con procedencia que detecte dependencia entre testimonios.
7. **Redactar** una nota metodológica que declare qué uso cuantitativo admite una fuente y cuál no.

**Prerrequisitos:** ninguno de carácter técnico. Ayuda haber cursado la introducción a la cliodinámica ([C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md)) y la clase sobre historia, cliometría y ciencias sociales ([C002](../B01-fundamentos-y-epistemologia/C002-historia-cliometria-y-ciencias-sociales.md)). Para la práctica basta saber leer un programa corto en Python.

## 🧩 Conceptos clave

**Fuente primaria relativa a una pregunta.** Es un testimonio hecho por alguien que tuvo acceso directo a aquello que quieres saber, o dentro del proceso que estudias. Lo de «relativa a una pregunta» es la parte importante. Piensa en una crónica escrita en 1613 que afirma cuánta gente había en 1520: si preguntas qué se pensaba en 1613, la tienes de primera mano; si preguntas cuánta gente había en 1520, el autor no estaba allí y te habla de oídas. Para saber en cuál de los dos casos estás, intenta nombrar el acto concreto por el que el autor se enteró. Si no puedes, probablemente es secundaria para tu pregunta.

**Procedencia.** Imagina que le pasas tu cifra a una compañera y ella quiere ver el mismo papel que viste tú. Todo lo que necesitaría para llegar hasta él es la procedencia: quién produjo el documento, cuándo, para qué institución, en qué archivo se conserva y qué versión consultaste tú (el original, una fotografía, una edición de 1964). «Según los censos coloniales» suena a referencia y no lo es, porque con esa frase tu compañera no puede abrir nada.

**Crítica externa.** Antes de discutir lo que un documento dice, hay que preguntar qué es. ¿Es el original, una copia o un resumen? ¿Está completo? ¿La fecha que declara es la verdadera? Eso se averigua mirando el papel, la letra, las firmas y, cuando hay otras copias, comparándolas. El malentendido habitual es creer que aprobar este examen vuelve ciertas las cifras. Un documento puede ser perfectamente auténtico y contener un fraude fiscal hecho por sus autores el mismo día en que lo firmaron.

**Crítica interna.** Es el segundo examen, ahora sobre el contenido. Tomas una cifra concreta y preguntas tres cosas: ¿podía saberla quien la escribió?, ¿le convenía que fuera alta o baja?, ¿las sumas del propio texto cierran? Un cacique que declara pocos tributarios mientras negocia cuánto va a pagar su gente te da un buen ejemplo: sabe mucho y tiene razones para decir menos. La conclusión sensata no es tirar su cifra a la basura. Es anotar hacia qué lado probablemente se equivoca y salir a buscar un testigo que ganara equivocándose hacia el otro.

**Dependencia entre testimonios.** Si tres amigos te cuentan que se suspendió la clase y los tres lo leyeron en el mismo mensaje, tienes una noticia, no tres. Con las fuentes ocurre igual: dos testimonios son dependientes cuando uno copió al otro o ambos copiaron a un tercero. Se detecta dibujando flechas de quién tomó qué de quién y contando de cuántos puntos de partida, o *raíces*, sale todo. Por eso cinco manuales que coinciden en la población del Tawantinsuyu pueden no confirmar nada: quizá los cinco repiten la misma estimación.

**Universo de registro.** Es el conjunto de personas o cosas que el documento intentaba contar, que casi nunca es «todos». Una buena manera de descubrirlo es inventar a alguien y preguntar si saldría en la lista. Una viuda de sesenta años en un pueblo andino de 1575: existía, comía, podía trabajar la tierra. ¿Aparece en un padrón de varones que deben tributo? No en la columna que se suma. Cuando puedes contestar esa pregunta para cualquier persona imaginaria, ya sabes escribir la regla de inclusión, y ya sabes por qué un padrón de tributarios no es un censo.

## 📖 Desarrollo

### Origen intelectual: del documento auténtico al documento interrogado

La crítica de fuentes moderna desciende de dos tradiciones. La primera es filológica y jurídica: desde el humanismo del siglo XV y la diplomática del XVII (la disciplina que estudia cómo se redactaban, firmaban y sellaban los documentos oficiales) se desarrollaron técnicas para establecer si un texto era lo que decía ser. La segunda es la historiografía profesional del siglo XIX, que convirtió esas técnicas en la base de una disciplina y confió, a veces en exceso, en que el archivo estatal depurado entregaría los hechos.

El giro que más importa para un analista de datos lo formuló con claridad Marc Bloch en su libro póstumo sobre el oficio del historiador (Bloch, 1949). Bloch distingue entre los testimonios voluntarios, escritos para informar o convencer, y los testigos a pesar suyo, producidos para otro fin y que revelan cosas que su autor no pretendía contar. Un registro de tributos fue escrito para cobrar; nosotros lo leemos para saber cuántos hermanos solían convivir en un hogar, qué edades se redondeaban o qué pueblos cambiaron de lugar. Esta lectura a contrapelo es la que hace posible la historia cuantitativa. Y trae su propia regla: cuanto más se aleja nuestra pregunta del propósito original del documento, más supuestos hay que declarar.

La fuente, además, no precede a la pregunta: un mismo objeto se vuelve fuente de cosas diferentes según qué se le pida. De ahí que la distinción entre primario y secundario sea relacional. La introducción de Cook a su edición de la tasa de Toledo es literatura secundaria sobre la visita general de la década de 1570 y es fuente primaria para una historia de la demografía histórica peruana en los años setenta del siglo XX.

### Mecanismo: cómo se produce un número

Ayuda pensar la cifra histórica como el producto final de una pequeña fábrica con cinco estaciones (los estadísticos la llamarían un *proceso generador de datos*: la secuencia de pasos que hizo que ese número, y no otro, llegara a existir). Síguela con un caso: un hombre de un pueblo cercano a Chucuito que podría terminar, o no, sumado en tu planilla. En la primera, una institución define una categoría: tributario, indio originario, forastero, reservado. En la segunda, unos agentes aplican la categoría sobre el terreno, con información parcial y frente a personas que reaccionan a ser contadas. En la tercera, un escribano fija el resultado por escrito, suma, resume y copia. En la cuarta, el papel sobrevive o no, y si sobrevive queda en un archivo cuya lógica de ordenación hace más fácil encontrar unas cosas que otras. En la quinta, un investigador moderno transcribe, edita, agrega y publica.

Cada estación se equivoca a su manera. En la primera, basta con que un año se decida que los forasteros ya no cuentan como tributarios para que la serie «caiga» sin que haya muerto nadie. En la segunda aparece el *subregistro diferencial*: falta gente, pero no la misma proporción en todos lados, porque esconderse es más fácil en la puna que junto a la casa del corregidor. En la tercera se cuelan errores de copia y de suma, que dejan huellas reconocibles: dígitos trocados, totales que no cierran, renglones repetidos. En la cuarta actúa el *sesgo de supervivencia*: solo estudias los papeles que no se quemaron ni se perdieron, y esos pueden ser de los lugares más ricos o más vigilados. En la quinta se añaden erratas de edición y, sobre todo, se caen por el camino las advertencias: el «unos ochocientos, según dijeron» llega a tu tabla como `800`.

```mermaid
flowchart TD
    A["Población residente"] --> B[Categoria fiscal aplicada]
    B --> C[Conteo sobre el terreno]
    K[Intereses de caciques, encomenderos y funcionarios] --> C
    C --> D[Padron original]
    D --> E[Copias y resumenes]
    E --> F{Sobrevive}
    F -->|No| G[Laguna documental]
    F -->|Sí| H[Archivo]
    H --> I["Edición moderna"]
    I --> J["Síntesis historiográfica"]
    J --> L[Cifra en tu base de datos]
    I -->|Cita directa| L
    L --> M[Modelo]
```

Lee el diagrama de arriba abajo y fíjate en algo que la prosa suele diluir: hay dos caminos hasta «Cifra en tu base de datos», uno por la edición y otro por la síntesis, y el segundo hereda todos los errores del primero y añade los propios. Cuando puedas elegir, acorta el camino. Cuando no puedas, registra cuál tomaste.

### Los registros andinos y sus productores

El corpus para el caso conductor puede ordenarse en cuatro familias, cada una con un perfil de sesgo distinto.

La primera son las **visitas**, inspecciones administrativas con interrogatorio y conteo. Además de la de Chucuito, es fundamental la que Iñigo Ortiz de Zúñiga hizo en 1562 en la región de Huánuco, que describe unidades domésticas con un detalle excepcional (Ortiz de Zúñiga, 1967). Su fuerza es la granularidad. Su debilidad, la cobertura: conocemos bien algunos lugares porque sus visitas sobrevivieron, y nada garantiza que esos lugares sean representativos.

La segunda son las **tasas y retasas**, que fijan la obligación fiscal. La visita general ordenada por el virrey Francisco de Toledo entre 1570 y 1575 produjo el conjunto más amplio, del que Noble David Cook editó una parte importante, sin la región situada al norte de Lima (Cook, 1975). Su fuerza es la cobertura y la relativa homogeneidad del procedimiento. Su debilidad es que la variable de interés para el productor era la obligación, y la población aparece en función de ella.

La tercera son los **registros parroquiales y las revisitas** posteriores, que permiten seguir cambios pero están atravesados por la movilidad: un indígena que abandonaba su pueblo podía pasar a la categoría de forastero y salir de la base tributaria de origen sin salir del mundo de los vivos (Sánchez-Albornoz, 1978).

La cuarta son los **quipus** y los testimonios basados en ellos. Los quipus eran instrumentos de registro en cuerdas anudadas con notación decimal, y el análisis de conjuntos hallados en Puruchuco, cerca de Lima, muestra cuerdas cuyos valores se agregan jerárquicamente de un quipu a otro (Urton y Brezine, 2005). Su uso se insertaba además en prácticas de autoridad y de rendición de cuentas que no se dejan reducir a un libro de contabilidad. Para el analista, la consecuencia es que una cifra «de quipu» suele ser en realidad la cifra de una lectura oral de un quipu, hecha en un momento colonial y por personas con posición en esa coyuntura.

A estas cuatro familias se suman las **crónicas**, que aportan totales llamativos y deben usarse con la mayor cautela para fines cuantitativos. Sus autores se copiaban con frecuencia unos a otros y proyectaban categorías europeas sobre lo que describían. Que tres cronistas den una magnitud parecida para un ejército inca puede significar que dos leyeron al tercero.

### Medición: de la ficha a los campos

La crítica se vuelve operativa cuando produce columnas. Proponemos un esquema mínimo de nueve campos para cualquier afirmación cuantitativa histórica que entre a una base:

1. `valor` y `unidad`, con la unidad en el vocabulario de la fuente («tributarios», no «personas»).
2. `fecha_referencia`, el momento al que se refiere la cifra, distinto de `fecha_produccion`, el momento en que se escribió.
3. `lugar`, con el topónimo original y, aparte, la correspondencia moderna propuesta.
4. `productor` e `institucion`.
5. `universo`, la regla de inclusión en una frase.
6. `interes`, la dirección en la que al productor le convenía errar, con los valores «al alza», «a la baja», «ambigua» o «desconocida».
7. `tipo_testimonio`: observación, declaración de tercero, copia, resumen, estimación retrospectiva o estimación moderna.
8. `deriva_de`, el identificador de la afirmación de la que depende, o vacío si es raíz.
9. `version_consultada`, con la edición o la signatura.

Dos campos hacen la mayor parte del trabajo estadístico. El campo `deriva_de` permite contar testimonios independientes. Esto importa por lo siguiente: cuando promedias mediciones, los programas calculan un *error estándar*, un número que dice cuánto podría moverse ese promedio por azar y que se achica a medida que sumas observaciones. Si le das cinco cifras que son copias de una sola, creerá que sabe mucho más de lo que sabe y te entregará un error diminuto y ficticio: tienes una observación repetida cinco veces. El campo `interes` permite formar cotas. Cuando dispones de una cifra producida por alguien que ganaba inflando y otra por alguien que ganaba reduciendo, la verdad relativa a ese universo tiene razones para estar entre ambas. No es un teorema, porque los dos pueden errar en la misma dirección por otras causas, pero es un supuesto declarable y falsable.

### Variantes: qué cambia con el tipo de pregunta

No todas las preguntas exigen la misma calidad de fuente, y conviene distinguir tres usos. Para **niveles** (¿cuánta gente había?) se necesitan universo conocido y factor de cobertura, y es el uso más exigente. Para **razones internas** (¿qué fracción de los varones adultos estaba reservada por edad?) basta con que el subregistro afecte de modo parecido a numerador y denominador, lo cual es menos exigente aunque no trivial. Para **cambios** (¿cayó o subió?) se necesita que el procedimiento de medición se haya mantenido entre dos fechas, o que se pueda modelar cómo cambió; un sesgo constante se cancela en la razón, un sesgo que evoluciona se disfraza de historia.

Esta tipología explica por qué una misma fuente puede ser excelente y pésima. La visita de Ortiz de Zúñiga es muy buena para composición de hogares en los pueblos visitados, mediocre para el nivel de población de la región y casi inútil, por sí sola, para una tasa de cambio demográfico.

### Frontera: poder, silencio y lectura automatizada

Dos discusiones actuales tensan el método. La primera es sobre el poder en el archivo. Michel-Rolph Trouillot argumentó que los silencios se introducen en cuatro momentos: al hacer las fuentes, al reunirlas en archivos, al recuperarlas en narrativas y al asignarles significado retrospectivo (Trouillot, 1995). En su versión fuerte, el argumento advierte que corregir el subregistro con un factor multiplicativo puede dar apariencia de neutralidad a un archivo cuya forma misma es resultado de una relación de dominación. La respuesta cuantitativa razonable consiste en modelar la producción del registro como parte del objeto de estudio y en reportar qué poblaciones no admiten estimación con ese corpus.

La segunda discusión es técnica. El reconocimiento de texto manuscrito y los modelos de lenguaje permiten extraer cifras de miles de folios en poco tiempo (véase [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md) para su evaluación). La ganancia es real y el riesgo también: un sistema que normaliza «tributarios», «indios de tasa» y «ánimas» a una columna llamada `poblacion` comete a escala industrial el error que esta clase intenta prevenir. La regla es la misma de siempre, trasladada: la extracción automática produce transcripciones candidatas con su localización en la imagen, y la asignación de unidad y universo sigue siendo una decisión auditada.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C007](../../assets/diagramas/clases/C007-ejemplo.svg)

Trabajaremos con un repartimiento **ficticio**, San Pedro de Ejemplo, para que todas las cifras puedan manipularse sin atribuir nada a un documento real. La pregunta es: ¿cuántos habitantes tenía en 1575?

Disponemos de cuatro afirmaciones:

| ID | Afirmación (ficticia) | Tipo | Deriva de |
|---|---|---|---|
| A | Retasa de 1575: 800 tributarios | Observación administrativa | — |
| B | Relación de un corregidor, 1586: «había ochocientos indios de tasa» | Copia | A |
| C | Padrón parroquial de 1576: 3.900 «ánimas de confesión» | Observación eclesiástica | — |
| D | Manual de 1990: 4.000 habitantes hacia 1575 | Estimación moderna | A |

**Paso 1. Contar raíces.** Hay cuatro afirmaciones y dos raíces: A y C. B repite A y D multiplica A por cinco. Citar «cuatro fuentes concordantes» sería falso: hay dos testimonios independientes.

**Paso 2. Fijar universos.** A cuenta varones obligados a tributar, grosso modo entre 18 y 50 años y no exentos. C cuenta personas en edad de confesarse, lo que excluye a los niños pequeños. Ninguno de los dos cuenta habitantes. Se necesita un factor de conversión para cada uno.

**Paso 3. Convertir con rangos, no con puntos.** Modelo didáctico: sea $H$ la población residente, $T$ los tributarios registrados, $c$ la fracción de tributarios efectivos que el padrón captó y $m$ el número de habitantes por tributario efectivo. Entonces

$$
H_A=\frac{T}{c}\cdot m.
$$

La fórmula se lee en dos movimientos. Primero divides por $c$ para recuperar a los tributarios que se escaparon del padrón (si se captó al 80 %, los 800 anotados eran en realidad 1.000). Después multiplicas por $m$ para pasar de cada tributario a las personas que vivían con él.

Tomemos $c$ entre 0,80 y 0,95 y $m$ entre 4,0 y 5,5, ambos rangos ficticios. Con $T=800$, la cota inferior es

$$
\frac{800}{0{,}95}\cdot 4{,}0\approx 3.368,
$$

y la superior es

$$
\frac{800}{0{,}80}\cdot 5{,}5 = 5.500.
$$

Para C, sea $s$ la fracción de la población en edad de confesión, ficticiamente entre 0,70 y 0,82, y supongamos cobertura parroquial entre 0,90 y 1. Entonces $H_C = 3.900/(s\cdot k)$, con $k$ la cobertura. El mínimo se alcanza con $s=0{,}82$ y $k=1$, unos 4.756 habitantes; el máximo, con $s=0{,}70$ y $k=0{,}90$, unos 6.190.

**Paso 4. Intersecar.** La retasa dice «la respuesta está entre aquí y aquí»; el padrón parroquial dice «está entre acá y acá». Si ambos modelos de conversión son correctos, la población tiene que estar donde los dos tramos se superponen, que es lo que significa intersecar (el símbolo $\cap$):

$$
[3.368;\ 5.500]\cap[4.756;\ 6.190]=[4.756;\ 5.500].
$$

El segundo testimonio independiente ha reducido el intervalo desde un ancho de unos 2.100 habitantes a uno de unos 740. La afirmación D, con sus 4.000 habitantes, queda fuera de la intersección: su multiplicador de cinco, aplicado sin corrección por subregistro, es incompatible con el padrón parroquial bajo nuestros supuestos.

**Paso 5. Identificar qué sostiene la conclusión.** La cota inferior de la intersección depende enteramente de $s\le 0{,}82$ y de $k\le 1$. Si el párroco hubiese incluido a niños, por ejemplo porque cobraba en función de las ánimas declaradas e infló la lista, $k$ podría ser mayor que uno y la cota inferior bajaría. El campo `interes` de C debe registrar «al alza» como posibilidad, y el análisis debe repetirse con $k$ hasta 1,10, lo que lleva la cota inferior a unos 4.324.

**Paso 6. Redactar.** «San Pedro de Ejemplo tenía en 1575-76 entre unos 4.300 y 5.500 habitantes, a partir de dos testimonios independientes y bajo los rangos de conversión declarados en la tabla de supuestos. La cifra de 4.000 que circula en la literatura secundaria deriva de la retasa y no constituye evidencia adicional». La frase es más larga que «tenía 4.000 habitantes». Contiene todo lo que un lector necesita para discrepar con fundamento.

## 💻 Práctica en código

El programa implementa los pasos 1 a 4. Representa cada afirmación con su campo `deriva_de`, resuelve recursivamente la raíz de cada una, cuenta testimonios independientes y propaga los rangos de conversión por aritmética de intervalos. Incluye un control de ciclos, porque en una base real es posible codificar por error que A deriva de B y B de A, algo que además ocurre en la historiografía cuando dos autores se citan mutuamente.

```python
afirmaciones = {
    "A": {"desc": "Retasa 1575, 800 tributarios", "deriva_de": None},
    "B": {"desc": "Relacion de corregidor 1586", "deriva_de": "A"},
    "C": {"desc": "Padron parroquial 1576, 3900 animas", "deriva_de": None},
    "D": {"desc": "Manual 1990, 4000 habitantes", "deriva_de": "A"},
    "E": {"desc": "Articulo 2005 que cita el manual", "deriva_de": "D"},
}

def raiz(clave):
    vistos = []
    while afirmaciones[clave]["deriva_de"] is not None:
        if clave in vistos:
            raise ValueError(f"ciclo de citas: {vistos}")
        vistos.append(clave)
        clave = afirmaciones[clave]["deriva_de"]
    return clave, len(vistos)

grupos = {}
for k in afirmaciones:
    r, saltos = raiz(k)
    grupos.setdefault(r, []).append((k, saltos))
    print(f"{k}: {afirmaciones[k]['desc']:<38} raiz={r}  eslabones={saltos}")
print(f"\nAfirmaciones: {len(afirmaciones)}   Testimonios independientes: {len(grupos)}")

def intervalo_tributo(t, c=(0.80, 0.95), m=(4.0, 5.5)):
    return t / c[1] * m[0], t / c[0] * m[1]

def intervalo_animas(a, s=(0.70, 0.82), k=(0.90, 1.00)):
    return a / (s[1] * k[1]), a / (s[0] * k[0])

for kmax in (1.00, 1.10, 1.25):
    ia = intervalo_tributo(800)
    ic = intervalo_animas(3900, k=(0.90, kmax))
    bajo, alto = max(ia[0], ic[0]), min(ia[1], ic[1])
    estado = f"{bajo:7.0f} a {alto:5.0f}" if bajo <= alto else "incompatibles"
    print(f"k_max={kmax:.2f}  retasa=[{ia[0]:.0f}, {ia[1]:.0f}]  "
          f"parroquia=[{ic[0]:.0f}, {ic[1]:.0f}]  interseccion: {estado}")
```

La primera parte de la salida asigna a cada afirmación su raíz y el número de eslabones que la separan de ella. El artículo de 2005 está a dos pasos de la retasa: parece bibliografía reciente y es la misma observación de 1575. El recuento final dice cinco afirmaciones y dos testimonios.

La segunda parte hace un análisis de sensibilidad sobre la cobertura máxima del padrón parroquial. Con `k_max` igual a 1,00 se obtiene la intersección del paso 4; al permitir inflación del 10 % o del 25 % la cota inferior desciende, mientras que la superior, que proviene de la retasa, no se mueve. Esa asimetría es información útil: indica que para afinar el extremo alto hay que investigar $c$ y $m$, y para afinar el bajo hay que investigar la práctica del párroco. Prueba a cambiar `m` a `(3.0, 3.8)` y observa cuándo aparece el mensaje de incompatibilidad. Dos testimonios que no se intersecan no son un fracaso del método: avisan de que al menos un supuesto de conversión es falso.

## ⚖️ Qué sostiene la evidencia y qué no

De lo más grueso estamos muy seguros: la población indígena de los Andes centrales cayó de manera enorme durante el primer siglo posterior a la invasión española. La razón para creerlo es precisamente la que enseña esta clase. No depende de un documento ni de una sola familia de documentos: aparece al comparar tasas y revisitas, en series regionales armadas con papeles distintos y en testimonios de productores con intereses diferentes. Cook (1981) sistematizó esa evidencia para el Perú.

Un paso más abajo está la forma regional de la caída, que parece haber sido más severa en buena parte de la costa que en la sierra alta. Encaja con lo que se sabe de enfermedades y de presión colonial, pero aquí hay que ir con más cuidado, porque la documentación tampoco es igual de buena en todas partes. Si en una región se registraba peor al final del periodo, esa región parecerá haber caído más aunque no lo hiciera.

Donde los especialistas discuten de verdad es en el tamaño. Para la víspera de la invasión, Rowe propuso algo del orden de seis millones de personas en el conjunto del dominio inca (Rowe, 1946), Cook trabajó con unos nueve millones para el territorio del Perú y Dobyns defendió para el área andina más de treinta millones (Dobyns, 1966). ¿Cómo pueden estar tan lejos? En buena medida porque parten de conteos coloniales y calculan hacia atrás suponiendo una tasa de despoblación. El número final hereda el supuesto. Por eso, cuando alguien te ofrezca un porcentaje de caída con decimales, pregúntale qué población inicial puso en el denominador.

También está abierto qué hay dentro de la caída. Que un hombre deje de figurar en un padrón puede querer decir que murió, que se fue, que pasó a otra categoría o que lo escondieron. Los trabajos sobre forasteros muestran que salir de la condición de originario fue masivo en algunas regiones y periodos (Wightman, 1990). Esto no convierte la catástrofe en un espejismo contable. Cambia cuánto de ella se atribuye a cada causa, que es justo lo que necesitaría saber un modelo que relacione población y crisis política.

Y hay cosas que esta evidencia no permite decir, por tentadoras que sean. No permite leer un padrón tributario como censo multiplicándolo por un mismo número en todo el virreinato, porque la relación entre tributarios y habitantes cambiaba de un lugar a otro. No permite tomar como confirmación que muchos libros repitan una cifra. No permite tratar una cifra «de quipu» como un registro inca directo, cuando nos llega a través de una declaración colonial. Tampoco da la razón al escéptico total, el que dice que de fuentes interesadas no sale ninguna magnitud: en el ejemplo trabajado, dos fuentes interesadas, con sus universos explícitos y rangos declarados, produjeron un intervalo útil y nos dijeron qué dato lo haría cambiar.

## 🌎 Desde Chile y América Latina

Para Chile el problema tiene una geografía propia. En el valle central y el Norte Chico existen visitas, tasas y registros de encomienda que permiten algunos ejercicios análogos a los peruanos. Al sur del Biobío, durante la mayor parte del periodo colonial no hubo un aparato fiscal hispano capaz de empadronar a la población mapuche, porque no la gobernaba. Lo que existe son informes militares, cartas de gobernadores, relaciones de misioneros y actas de parlamentos, producidos por actores que con frecuencia tenían razones para exagerar el número de enemigos, de convertidos o de aliados. Cruzar ese tipo de documentación con testimonios y memoria mapuche es la manera de incorporar productores distintos del Estado.

La consecuencia para una base de datos chilena es concreta: la disponibilidad de cifras está correlacionada con el control estatal. Un panel que relacione «capacidad fiscal» con «población registrada» encontrará una asociación positiva en parte por construcción, porque donde no había Estado no había quien contara. El campo `universo` debe distinguir entre población sometida a registro y población estimada desde fuera.

En el resto de América Latina la lección se repite con variantes: matrículas de tributarios en Nueva España, padrones de misiones en el Paraguay, listas de esclavizados en Brasil, cuyo productor contaba propiedad. En todos los casos la primera pregunta es la misma que en Chucuito, y la segunda también: qué le convenía a quien escribió. Cuando los descendientes de quienes fueron contados son comunidades vivas, se agrega una tercera, sobre quién decide el uso de esos registros, que se trata en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) y, desde el ángulo de las licencias, en [C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md).

## 🛠️ Taller y ejercicios

**Taller: la biografía de una cifra.** Elige una cifra de población, tributo, precios o bajas militares anterior a 1850 que aparezca en un manual universitario o en una enciclopedia. Tu tarea es reconstruir su biografía hacia atrás: seguir las notas al pie hasta donde sea posible, dibujar el grafo de derivación y llenar los nueve campos del esquema para cada nodo. El entregable tiene tres partes: el grafo; una tabla con los campos; y un párrafo de no más de 150 palabras que diga qué uso cuantitativo admite la cifra (nivel, razón interna, cambio o ninguno). Si la cadena se corta porque una obra no cita su fuente, ese corte es un resultado y se reporta. Termina escribiendo cuál fue el eslabón que más alteró la cifra o sus advertencias. Si lo haces con otras personas, intercambien los grafos y traten de llegar al mismo pasaje siguiendo solo lo que anotó la otra.

**Ejercicio 1 (básico).** Indica para qué pregunta es primaria y para qué pregunta es secundaria cada obra: (a) la visita de Chucuito de 1567; (b) el libro de Cook de 1981; (c) un manual escolar peruano de 1950.

<details>
<summary>Solución</summary>

(a) Primaria para el procedimiento y la negociación fiscal de 1567; respecto de la población de la época inca es, en el mejor caso, un testimonio retrospectivo. (b) Secundaria para la demografía de 1520-1620; primaria para estudiar la demografía histórica como disciplina en torno a 1980. (c) Secundaria, y probablemente de tercer grado, para el siglo XVI; primaria para una investigación sobre cómo se enseñaba la conquista en el Perú de mediados del siglo XX.

</details>

**Ejercicio 2 (básico-intermedio).** Seis libros dan la cifra de 12.000 soldados para una batalla. Cuatro citan al quinto, el quinto cita a un cronista y el sexto cita a otro cronista que, según su editor, copió capítulos enteros del primero. ¿Cuántos testimonios independientes hay?

<details>
<summary>Solución</summary>

A lo sumo uno, si el pasaje de la batalla está entre los capítulos copiados; dos, si no lo está. Los seis libros no aportan seis observaciones. Lo correcto es registrar «una raíz segura y una posible, pendiente de cotejar el pasaje» y correr el análisis de ambas maneras si el resultado depende de ello.

</details>

**Ejercicio 3 (intermedio).** Un padrón ficticio registra 1.200 tributarios en 1575 y otro, del mismo lugar, 900 en 1600. La cobertura fue de 0,95 en la primera fecha. Calcula la variación porcentual de tributarios efectivos si la cobertura en 1600 fue (a) 0,95 y (b) 0,75. ¿Qué concluyes?

<details>
<summary>Solución</summary>

(a) Con cobertura constante, el sesgo se cancela: $900/1200-1=-25\,\%$. (b) Los tributarios efectivos pasan de $1200/0{,}95\approx 1263$ a $900/0{,}75=1200$, una caída de alrededor del 5 %. El mismo par de documentos es compatible con una caída del 25 % o del 5 %. Para afirmar un cambio hay que defender la estabilidad de la cobertura o medirla.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña el campo `interes` para tres productores de cifras sobre un mismo repartimiento: un cacique que negocia la tasa, un encomendero que percibe el tributo antes de una retasa y un funcionario que debe demostrar celo recaudador. Indica la dirección esperada del sesgo en el número de tributarios y qué par de productores daría las cotas más informativas.

<details>
<summary>Solución</summary>

Cacique: a la baja, porque menos tributarios registrados significan menos obligación colectiva, aunque puede tener interés al alza si el número de sujetos sostiene su rango. Encomendero: al alza, porque una base mayor sostiene una tasa mayor. Funcionario: al alza, con posible tope en lo que pueda efectivamente cobrar, ya que responder por una deuda incobrable también tiene costos. El par cacique-encomendero es el más informativo porque sus intereses principales se oponen. El interés «ambiguo» del cacique debe quedar anotado.

</details>

**Ejercicio 5 (avanzado).** Tienes $n$ cifras para una magnitud, agrupadas en $r$ raíces, y dentro de cada raíz las cifras son copias exactas. Un colega calcula la media de las $n$ cifras y su error estándar con $\sigma/\sqrt{n}$. Explica los dos errores que comete y propón una alternativa.

<details>
<summary>Solución</summary>

Primer error: la media simple pondera cada raíz por su número de copias, es decir, por su éxito bibliográfico, que no tiene relación necesaria con su fiabilidad. Segundo error: divide por $\sqrt{n}$ cuando la información independiente corresponde, como máximo, a $r$ observaciones, lo que subestima el error en un factor de hasta $\sqrt{n/r}$. Alternativa: colapsar a un valor por raíz, reportar el rango entre raíces y, si $r$ es muy pequeño, abstenerse de calcular un error estándar y presentar intervalos bajo supuestos de conversión, como en el ejemplo trabajado.

</details>

## ⚠️ Errores frecuentes

**Llamar censo a un padrón.** Encuentras «800» en una retasa, escribes `poblacion = 800` y acabas de borrar a las mujeres, los niños y los ancianos del lugar. Un registro hecho para cobrarle a una categoría de personas cuenta esa categoría. Deja en la columna la palabra de la fuente, `tributarios`, y si multiplicas para llegar a habitantes, que el multiplicador se vea.

**Citar la edición como si fuera el documento.** Si leíste la visita de Chucuito en el libro de 1964, lo que consultaste es ese libro, con las decisiones de lectura y las posibles erratas de quien lo preparó. Cítalo así, para que quien encuentre una diferencia con el manuscrito sepa en qué eslabón buscar.

**Confundir autenticidad con veracidad.** «El documento es original, así que la cifra es buena» salta de una pregunta a otra. Una declaración de impuestos de hoy puede llevar tu firma verdadera y un ingreso falso. Con un padrón colonial pasa lo mismo.

**Contar copias como confirmaciones.** Cuanto más famosa es una cifra, más libros la repiten y más sólida parece, aunque ninguno haya vuelto a mirar nada. Antes de promediar cinco números, dibuja quién copió a quién.

**Descartar por sesgo en lugar de modelar el sesgo.** Si solo aceptas testigos sin ningún interés, te quedas sin historia, porque no existen. Es mucho más productivo anotar «a este le convenía decir menos» y buscar a alguien a quien le conviniera decir más.

**Perder la advertencia al pasar a código.** Escribes en tus apuntes «ojo, esta cifra copia a la anterior» y dos semanas después corres una regresión que las cuenta como dos observaciones. El programa nunca vio tus apuntes. Si la dependencia o el universo importan, tienen que ser columnas, y el código tiene que usarlas.

## ✅ Autoevaluación y rúbrica

Piensa en la última cifra del pasado que repetiste sin dudar: los muertos de una batalla, los habitantes de una ciudad antigua. Tenla presente y prueba a contestar esto con la clase cerrada:

1. ¿Por qué la distinción entre primario y secundario es relativa a la pregunta? Da un ejemplo que no aparezca en la clase.
2. ¿Qué cinco etapas median entre una población y una cifra en tu base, y qué patología introduce cada una?
3. ¿En qué condición un subregistro del 20 % no afecta a la estimación de un cambio porcentual?
4. ¿Qué aporta un segundo testimonio independiente que no aportan diez copias del primero?
5. ¿Qué es exactamente una cifra «de quipu» tal como llega en una visita colonial?
6. Enuncia el argumento fuerte de Trouillot contra la corrección mecánica del subregistro y una respuesta metodológica posible.

La biografía de una cifra, producto del taller, se evalúa así:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Grafo de derivación | 25 % | Lista de citas sin relaciones | Raíces y copias identificadas | Distingue además dependencias probables de demostradas |
| Ficha de procedencia | 25 % | Campos vacíos o genéricos | Nueve campos completos | Universo e interés argumentados con evidencia del documento |
| Tratamiento de conversiones | 20 % | Multiplicadores implícitos | Multiplicadores declarados | Rangos propagados y análisis de sensibilidad |
| Juicio de uso admisible | 20 % | «Es confiable» o «no sirve» | Distingue nivel, razón y cambio | Indica qué dato ampliaría el uso admisible |
| Trazabilidad | 10 % | No se puede repetir la búsqueda | Ediciones identificadas | Otra persona llega al mismo pasaje en minutos |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una fuente es primaria o secundaria según la pregunta que le hagas.
> - Un padrón hecho para cobrar no es un censo de la población.
> - Importa la historia del documento: quién lo hizo, para quién y por dónde pasó.
> - Si usaste una edición moderna, eso es lo que consultaste.
> - Que un documento sea auténtico no significa que sus cifras sean ciertas.
>
> **Si te quedas con una sola idea:** antes de usar un número del pasado, averigua quién lo contó y para qué.
>
> 💡 **Tip:** Quédate con cuatro preguntas: ¿qué contaron?, ¿a quién dejaron fuera?, ¿qué interés tenían?, ¿por cuántas manos pasó?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bloch, M. (1949). *Apologie pour l'histoire ou métier d'historien*. Armand Colin. — Formulación clásica de la crítica del testimonio. Leer primero el capítulo sobre la observación histórica, preguntando qué es un testigo a pesar suyo en tu propio corpus. Hay traducciones al castellano.
- Trouillot, M.-R. (1995). *Silencing the Past: Power and the Production of History*. Beacon Press. — Argumento sobre la producción de silencios. Leer el primer capítulo con la pregunta de qué silencio no se arregla con un multiplicador.
- Diez de San Miguel, G. (1964). *Visita hecha a la provincia de Chucuito por Garci Diez de San Miguel en el año 1567*. Casa de la Cultura del Perú. — Fuente del caso de apertura, en edición de Waldemar Espinoza Soriano. Leer un interrogatorio completo y preguntar quién responde y qué gana con cada respuesta.
- Ortiz de Zúñiga, I. (1967). *Visita de la provincia de León de Huánuco en 1562*. Universidad Nacional Hermilio Valdizán. — Visita con gran detalle doméstico, editada por John V. Murra. Leer el registro de un pueblo y escribir su regla de inclusión.
- Cook, N. D. (1975). *Tasa de la visita general de Francisco de Toledo*. Universidad Nacional Mayor de San Marcos. — Edición del principal conjunto tributario de la década de 1570. Empezar por la introducción y anotar qué regiones faltan.
- Cook, N. D. (1981). *Demographic Collapse: Indian Peru, 1520–1620*. Cambridge University Press. — Síntesis demográfica de referencia. Leer primero los capítulos sobre métodos de estimación, separando observaciones de supuestos.
- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Lectura etnohistórica de las visitas. Leer los ensayos sobre los lupaqa preguntando qué cambia en el conteo si la gente vive en varios pisos ecológicos.
- Urton, G., Brezine, C. J. (2005). *Khipu accounting in ancient Peru*. Science. — Análisis de agregación numérica entre quipus. Leer qué puede inferirse de la estructura sin conocer qué se contaba.
- Sánchez-Albornoz, N. (1978). *Indios y tributos en el Alto Perú*. Instituto de Estudios Peruanos. — Tributo, forasteros y movilidad. Útil para el problema de salir del padrón sin morir.
- Wightman, A. M. (1990). *Indigenous Migration and Social Change: The Forasteros of Cuzco, 1570–1720*. Duke University Press. — Migración y cambio de categoría en el Cuzco. Leer los capítulos cuantitativos preguntando cómo se descompone una caída registrada.
- Rowe, J. H. (1946). *Inca culture at the time of the Spanish conquest*. En J. H. Steward (ed.), Handbook of South American Indians, vol. 2. — Estimación clásica a la baja de la población incaica. Leer la sección demográfica y localizar sus multiplicadores.
- Dobyns, H. F. (1966). *Estimating aboriginal American population: an appraisal of techniques with a new hemispheric estimate*. Current Anthropology. — Estimación muy alta y discutida. Leer junto a los comentarios publicados, preguntando qué hace la tasa de despoblación supuesta.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C073 · De Ibn Jaldún a Turchin: genealogía de las leyes de la historia](../B01-fundamentos-y-epistemologia/C073-de-ibn-jaldun-a-turchin.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C008 · Seshat y codificación histórica →](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
