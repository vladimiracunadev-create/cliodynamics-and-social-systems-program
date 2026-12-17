<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C058 · Ciencia de datos e IA](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C060 · Reproducibilidad, software y auditoría →](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C059 · Procesamiento de textos y evidencia

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — los métodos de texto como dato miden de manera fiable algunas propiedades de grandes corpus cuando se validan contra lectura humana; la inferencia desde el corpus hacia la sociedad que lo produjo es bastante más frágil.

![La cadena que va de lo que ocurrió en una provincia a una curva en una pantalla: en cada paso se pierde o se deforma algo, y cada paso tiene su propio control](../../assets/diagramas/clases/C059.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué pasa cuando hay demasiados documentos para leerlos y le pides al computador que cuente: cuántas veces se habla de hambre en la prensa, por ejemplo. Es muy útil y muy engañoso, porque lo que se mide es algo sobre los papeles que quedaron, y lo que quieres saber es algo sobre la gente.
>
> **Piénsalo así.** Si cuentas cuántas veces escribiste «cansado» en tus mensajes, quizá veas que se triplicó. ¿Estás más cansado, o simplemente ahora mandas tres veces más mensajes? Sin saber el total, el número no dice nada.
>
> **Al terminar vas a poder** juzgar si una serie sacada automáticamente de textos se puede usar en un argumento histórico, ponerle un nombre honesto y comprobarla leyendo.
<!-- /intro -->

## 🏛️ Caso de apertura

Entre 1789 y 1791 la Asamblea Nacional Constituyente francesa produjo decenas de miles de intervenciones registradas. Alexander Barron, Jenny Huang, Rebecca Spang y Simon DeDeo, un equipo que incluye a una historiadora especialista en el periodo, se preguntaron quién introducía patrones de lenguaje nuevos en esos debates y cuáles de esas novedades persistían. Representaron cada intervención como una distribución sobre tópicos estimados por computador y midieron dos cantidades: cuánto se apartaba cada discurso de los que lo precedían (novedad) y cuánto se parecía a él lo que vino después, descontada la semejanza con el pasado (resonancia) (Barron et al., 2018).

El resultado es interesante porque conecta una medida abstracta con distinciones que un historiador reconoce: oradores que introducen con frecuencia formas nuevas de hablar y son seguidos, oradores que innovan sin eco, y un papel específico de los comités y de la maquinaria institucional en fijar o absorber lo dicho en el pleno.

Ahora recorramos la cadena. El insumo son los *Archives parlementaires*, que no son una grabación: son una reconstrucción editorial posterior, hecha a partir de periódicos, actas y otras fuentes de desigual fidelidad. Un orador cuyas palabras fueron mejor reportadas puede parecer más distintivo. El texto pasó por digitalización. Los tópicos dependen de decisiones de preprocesamiento y del número de tópicos elegido. Y «novedad» es el nombre que se da a una divergencia entre distribuciones; que corresponda a innovación política es un argumento, que los autores sostienen combinando la medida con lectura y conocimiento del periodo.

Nada de eso invalida el estudio. Lo que muestra es el estándar al que hay que aspirar: un equipo que incluye a quien conoce la fuente, una medida definida con precisión y un regreso constante desde los números a los documentos. Para el laboratorio de sociedad artificial de este bloque, la tarea equivalente es construir la etapa en que un mundo produce papeles y un investigador intenta recuperar el mundo desde ellos. En la práctica fabricaremos un corpus pequeño donde conocemos la verdad y mediremos cuánto se equivoca un extractor razonable.

## 🎯 Propósito

Lo que hace admirable el estudio sobre la Revolución francesa es un gesto que se repite en él: cada vez que un número parece decir algo, alguien vuelve a leer los discursos. Ese viaje de ida y vuelta es el tema de la clase. Tarde o temprano vas a tener delante diez mil actas, causas criminales o páginas de prensa provincial que no podrás leer enteras, y un programa dispuesto a devolverte en segundos una curva de «menciones de escasez por año». La curva va a salir siempre. La duda es de qué es curva.

Entre lo que ocurrió en una provincia y ese gráfico hay varias manos: alguien decidió escribir, alguien conservó, alguien eligió qué digitalizar, un OCR leyó mal, un diccionario confundió «no se experimenta falta alguna» con una hambruna. Cualquiera de esos pasos puede fabricar una tendencia histórica que nunca existió.

Vas a aprender a **decidir si una serie sacada de textos puede entrar en tu argumento, y con qué nombre**. Lo del nombre parece menor y es casi todo: «escasez en la provincia» y «proporción de cartas conservadas de gobernadores que informan de escasez» son dos variables distintas, y solo la segunda es la que mediste. Para llegar ahí recorrerás la cadena eslabón por eslabón, medirás cuánto coinciden dos personas leyendo lo mismo, evaluarás un extractor contra esa lectura y dejarás un camino de regreso desde cada punto del gráfico hasta la página de la que salió (Grimmer y Stewart, 2013).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Describir** la cadena que va del documento original a la variable, identificando dónde puede entrar error.
2. **Construir** un extractor basado en diccionario con normalización ortográfica y manejo básico de la negación.
3. **Calcular** precisión y exhaustividad de un extractor contra una muestra leída por humanos.
4. **Medir** el acuerdo entre dos codificadores con la kappa de Cohen e interpretar sus límites.
5. **Distinguir** un cambio en el fenómeno de un cambio en la composición del corpus, mediante denominadores y estratificación.
6. **Elegir** entre diccionarios, clasificadores supervisados y modelos de tópicos según la pregunta.
7. **Documentar** una variable textual de modo que cada observación sea rastreable hasta su fuente.

**Prerrequisitos:** fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)), ETL, calidad y licencias ([C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md)) y ciencia de datos e IA ([C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md)). El papel de la escritura en la complejidad social se discute en [C100](../B13-evolucion-cultural-y-seleccion-multinivel/C100-escritura-informacion-y-complejidad-social.md).

## 🧩 Conceptos clave

**Corpus.** Es el conjunto de documentos sobre el que vas a medir, y tiene que estar delimitado: una lista con fecha, procedencia y la regla que decidió qué entra y qué no, de modo que otra persona pueda reconstruir el mismo conjunto o saber por qué no puede. «Lo que devolvió el buscador de la hemeroteca el martes» no es un corpus, porque cambia con el índice y con el algoritmo de búsqueda: mañana sería otro.

**Operacionalización textual.** Es convertir una idea en una regla que el computador pueda aplicar a cada documento. Funciona si, dado un documento, el procedimiento devuelve un valor sin que el investigador tenga que decidir nada más. «Cartas que expresan descontento» todavía no está operacionalizado: falta decir qué cuenta como expresión, cómo se trata la ironía y qué se hace con el descontento que el autor atribuye a terceros.

**Validación contra lectura.** Antes de confiar en una salida automática, la comparas con lo que concluirían personas competentes leyendo los mismos textos. Se saca una muestra probabilística de documentos, se la codifica a ciegas, sin ver lo que dijo el sistema, y se reportan precisión y exhaustividad. Revisar veinte aciertos vistosos no es validar, porque no dice nada de lo que el sistema omitió.

**Acuerdo entre codificadores.** Mide si dos personas, aplicando el mismo manual, llegan a las mismas conclusiones sobre los mismos documentos. Trabajan de manera independiente y se calcula un coeficiente que descuenta el acuerdo que habría por puro azar, como la kappa de Cohen (Cohen, 1960). Si dos codificadoras discuten cada caso antes de anotarlo, alcanzarán un acuerdo perfecto que no informa sobre qué tan clara es la categoría.

**Sesgo de composición.** Es el fenómeno por el cual una serie cambia solo porque cambió qué documentos hay en el corpus, y no porque cambiara el mundo. Se detecta reponderando los estratos (géneros, lugares, emisores) a una composición fija: si el salto desaparece, era composición. Si en cambio todos los periódicos de una muestra estable aumentan a la vez sus menciones de carestía en el mismo mes, el salto no se explica por composición.

**Trazabilidad.** Es poder recorrer el camino de vuelta, desde una cifra de la serie hasta los fragmentos de texto que la produjeron. Para eso cada observación conserva el identificador del documento, su ubicación dentro de él y la versión del texto procesado. Una tabla de «menciones por año» a la que se le han borrado los identificadores no se puede auditar, aunque el código esté publicado.

## 📖 Desarrollo

### Origen intelectual: del análisis de contenido al texto como dato

Contar palabras para estudiar sociedades es bastante anterior al computador: el análisis de contenido de prensa y propaganda tiene una tradición larga en comunicación y ciencia política, con manuales, hojas de codificación y preocupación por el acuerdo entre codificadores. Lo nuevo de las últimas décadas es la escala y la automatización.

En 2011, un equipo encabezado por Jean-Baptiste Michel presentó series de frecuencia de palabras construidas sobre millones de libros digitalizados y propuso para ese programa el nombre de *culturomics* (Michel et al., 2011). Las curvas eran fascinantes y la herramienta asociada se hizo de uso público. Pocos años después, Eitan Pechenick, Christopher Danforth y Peter Dodds mostraron los límites de inferir evolución cultural desde ese corpus: en una colección de biblioteca un libro cuenta una vez, haya tenido diez lectores o un millón; autores prolíficos pueden mover series enteras; y la proporción de literatura científica crece con fuerza a lo largo del siglo XX, de modo que muchas tendencias «culturales» reflejan un cambio de composición (Pechenick, Danforth y Dodds, 2015). Ese par de artículos contiene, en pequeño, toda la clase.

En paralelo, la ciencia política y la economía sistematizaron el enfoque. Justin Grimmer y Brandon Stewart formularon principios que conviene memorizar: todos los modelos cuantitativos del lenguaje son erróneos, algunos son útiles; los métodos automáticos amplifican la lectura y no la reemplazan; no hay un método mejor en general; y la validación es obligatoria (Grimmer y Stewart, 2013). El panorama de Matthew Gentzkow, Bryan Kelly y Matt Taddy ordena los métodos según cómo se representa el texto y cómo se lo conecta con variables de interés (Gentzkow, Kelly y Taddy, 2019), y el libro de Grimmer, Roberts y Stewart desarrolla el ciclo completo de descubrimiento, medición e inferencia (Grimmer, Roberts y Stewart, 2022).

### La cadena: seis transformaciones entre el hecho y la celda

Sigamos un caso concreto. Se quiere una serie anual de escasez de granos en una provincia a partir de correspondencia oficial.

La primera transformación es la **producción**: alguien decidió escribir sobre la escasez. Un gobernador que pide rebaja de tributos tiene razones para exagerarla y uno que teme ser destituido, para callarla. La segunda es la **conservación**: parte de la correspondencia se perdió, y no al azar. La tercera es la **selección para digitalizar**: los archivos priorizan series, fondos y periodos. La cuarta es la **conversión a texto**, por transcripción humana o por reconocimiento óptico o de escritura manuscrita, con tasas de error que dependen de la letra, el papel y la lengua. (OCR, o reconocimiento óptico de caracteres, es el programa que convierte la imagen de una página en texto.) La quinta es la **extracción**: un diccionario o un clasificador decide que el documento habla de escasez. La sexta es la **agregación**: se suman documentos por año y se divide, o no, por algún denominador.

El diagrama muestra la cadena con el control correspondiente a cada eslabón.

```mermaid
flowchart TD
    A[Situación histórica] -->|Producción: quién escribe y para qué| B[Documentos emitidos]
    B -->|Conservación desigual| C[Documentos conservados]
    C -->|Selección para digitalizar| D[Imágenes disponibles]
    D -->|OCR o transcripción| E[Texto procesable]
    E -->|Diccionario o clasificador| F[Etiqueta por documento]
    F -->|Agregación y denominador| G[Serie anual]
    V1[Control: crítica de fuentes] -.-> B
    V2[Control: inventario de pérdidas] -.-> C
    V3[Control: modelo del corpus] -.-> D
    V4[Control: tasa de error por estrato] -.-> E
    V5[Control: precisión y exhaustividad] -.-> F
    V6[Control: composición fija] -.-> G
```

Cada flecha puede generar una tendencia. Si la calidad del reconocimiento óptico mejora con impresos más tardíos, cualquier palabra «aumenta» con el tiempo. Si en 1820 se crea una oficina que informa mensualmente sobre abastecimiento, la escasez «estalla» en 1820. Ningún refinamiento del clasificador corrige un problema de la segunda flecha.

### Métodos: diccionarios, clasificadores y tópicos

Tres familias cubren la mayor parte del trabajo aplicado.

Los **diccionarios** son listas de términos o patrones asociados a una categoría. Sus virtudes son la transparencia y el bajo costo. Sus defectos históricos son severos: ortografía variable (*hambre*, *ambre*, *hanbre*), cambio semántico (*miseria* puede ser pobreza o mezquindad), negación (*no hay falta de trigo*) y discurso referido (*corre la voz de que faltará el pan*). Un diccionario sin validación es una hipótesis sobre el vocabulario.

Los **clasificadores supervisados** aprenden la categoría a partir de documentos ya etiquetados por personas. Capturan combinaciones que ningún diccionario anticipa. Exigen un conjunto etiquetado de buen tamaño, heredan los sesgos de quien etiquetó y están sujetos a todo lo visto en [C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md): separación temporal, fuga, líneas base. Un clasificador entrenado con cartas de 1860 puede degradarse gravemente en cartas de 1780.

Los **modelos de tópicos**, cuyo exponente más conocido es la asignación latente de Dirichlet de David Blei, Andrew Ng y Michael Jordan, representan cada documento como una mezcla de distribuciones de palabras estimadas sin que nadie haya etiquetado los documentos de antemano (Blei, Ng y Jordan, 2003). Sirven para explorar qué hay en un corpus desconocido y para construir representaciones como las del caso de apertura. Su peligro es el acto de nombrar: el modelo devuelve listas de palabras y el investigador les pone títulos. «Tópico 7: amenaza popular» es una interpretación que debe validarse leyendo documentos con alta carga en ese tópico, incluidos los elegidos al azar.

La regla de elección es sencilla. Si la categoría está bien definida de antemano y el vocabulario es estable, se comienza con un diccionario. Si está bien definida y el vocabulario es variable, con un clasificador. Si todavía no se sabe cuáles son las categorías, con tópicos, sabiendo que lo obtenido es material para formular hipótesis y que medirlas exigirá otro paso.

### Validación: medir el instrumento antes de medir el pasado

Ningún instrumento de medición se usa sin conocer su error, y un extractor de texto es un instrumento. El protocolo mínimo tiene cuatro pasos.

Primero, se escribe un **manual de codificación** con la definición de la categoría, ejemplos positivos, ejemplos negativos y casos frontera resueltos. Segundo, dos personas codifican de manera independiente una muestra aleatoria de unos cientos de documentos y se calcula su acuerdo. Si la kappa es baja, el problema está en la categoría o en el manual, y no tiene sentido pedirle a un algoritmo que aprenda lo que dos especialistas no logran distinguir. Tercero, se adjudican los desacuerdos y se obtiene un patrón de referencia, contra el que se calculan precisión y exhaustividad del extractor. Cuarto, se repite la evaluación **por estratos**: por periodo, por región, por tipo documental, por calidad de digitalización.

El cuarto paso es el que distingue un trabajo histórico serio. Un extractor con 85 % de exhaustividad promedio puede tener 95 % en impresos de 1900 y 50 % en manuscritos de 1780. La serie resultante mostrará un aumento secular del fenómeno que es, en parte o en todo, un aumento secular de la capacidad de detectarlo. Cuando la exhaustividad $r_t$ y la tasa de falsos positivos $f_t$ se conocen por periodo, la proporción observada $q_t$ se relaciona con la proporción verdadera $\pi_t$ mediante

$$
q_t=r_t\pi_t+f_t(1-\pi_t),
\qquad\text{de donde}\qquad
\pi_t=\frac{q_t-f_t}{r_t-f_t},
$$

siempre que $r_t>f_t$. La corrección es elemental y hereda la incertidumbre de $r_t$ y $f_t$, que se estimaron con muestras finitas. Volveremos sobre esta misma identidad al evaluar modelos de lenguaje en [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md).

### Composición y denominadores

Aun con un extractor perfecto, queda el problema del corpus. Supongamos que en una década se conservan sobre todo cartas de intendentes y en la siguiente, sobre todo cartas de párrocos, y que los intendentes mencionan el orden público tres veces más. La proporción de cartas sobre orden público se desplomará sin que nada cambie fuera del archivo.

Hay tres defensas. La primera es reportar siempre el **denominador**: documentos totales por año y por estrato. Una serie de conteos sin denominador no debe publicarse. La segunda es la **estandarización directa**, tomada de la demografía: se calcula la tasa dentro de cada estrato y se la promedia con pesos fijos, igual que se estandarizan tasas de mortalidad por edad. La tercera es el **panel de emisores estables**: se restringe el análisis a fuentes que cubren todo el periodo, por ejemplo un mismo periódico o una misma serie de actas, aceptando perder volumen a cambio de comparabilidad.

Ninguna resuelve los cambios dentro de un estrato, como un periódico que cambia de dueño. Para eso no hay sustituto del conocimiento de la fuente.

### Frontera: silencios, archivos del poder y recuperación asistida

Hay una línea de crítica que no es estadística y que un programa de cliodinámica debe tomar en su versión fuerte. Ann Laura Stoler propuso leer los archivos coloniales a lo largo de su propia veta, estudiando cómo sus categorías, sus ansiedades y sus rutinas de clasificación fueron parte del ejercicio de gobernar (Stoler, 2009). Desde esa perspectiva, un clasificador que extrae con gran exactitud la categoría «vagos y malentretenidos» de causas judiciales ha automatizado el punto de vista del juez. La variable puede ser excelente como medida de actividad clasificatoria estatal y pésima como medida de conducta popular. Ponerle el nombre correcto es la solución.

La frontera técnica, mientras tanto, se ha movido hacia la recuperación semántica y la extracción con modelos de lenguaje: buscar pasajes por su sentido, extraer tablas desde prosa, resolver nombres de personas y lugares. Estas herramientas multiplican lo alcanzable y añaden un riesgo específico, que es la producción de resultados fluidos y falsos, incluidas citas que no están en el documento. La regla operativa es que ningún fragmento atribuido a una fuente entra a la base sin comprobación mecánica de que esa cadena de caracteres existe en el texto indicado. [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md) desarrolla el protocolo completo.

## 🧮 Ejemplo trabajado

![De 80 cartas que un diccionario marcó como escasez, solo 45 lo eran: 19 decían que no faltaba nada y 9 usaban la palabra falta en otro sentido](../../assets/diagramas/clases/C059-ejemplo.svg)

Dos asistentes de investigación leen de manera independiente 200 cartas **ficticias** de gobernadores provinciales y marcan cada una según informe o no de escasez de alimentos en la provincia del remitente. Después evaluaremos un diccionario contra su criterio adjudicado. Todas las cifras son didácticas.

**Paso 1. La tabla de acuerdo.**

| | Lectora 2: sí | Lectora 2: no | Total |
|---|---|---|---|
| Lectora 1: sí | 48 | 14 | 62 |
| Lectora 1: no | 10 | 128 | 138 |
| Total | 58 | 142 | 200 |

**Paso 2. Acuerdo observado.** Coinciden en $48+128=176$ cartas: $p_o=0{,}88$.

**Paso 3. Acuerdo esperado por azar.** Si cada lectora repartiera sus «sí» al azar con sus propias tasas, coincidirían en

$$
p_e=\frac{62}{200}\cdot\frac{58}{200}+\frac{138}{200}\cdot\frac{142}{200}=0{,}31\cdot 0{,}29+0{,}69\cdot 0{,}71\approx 0{,}580.
$$

**Paso 4. Kappa.**

$$
\kappa=\frac{p_o-p_e}{1-p_e}=\frac{0{,}880-0{,}580}{0{,}420}\approx 0{,}71.
$$

El 88 % de coincidencia, que sonaba excelente, corresponde a una kappa de 0,71 una vez descontado lo que se obtendría por azar. Es un acuerdo utilizable para muchos fines y deja margen de mejora en el manual.

**Paso 5. Leer los desacuerdos.** Hay 24 cartas discrepantes. Al revisarlas, 15 resultan ser anuncios de escasez *futura* («se teme que falte el trigo para la cuaresma»). El manual no decía qué hacer con ellas. Se decide crear dos categorías, escasez presente y escasez anticipada, y esa decisión tiene contenido histórico: la segunda puede ser mejor predictor de acaparamiento y la primera, de motín.

**Paso 6. Evaluar el diccionario.** Tras adjudicar, el patrón de referencia contiene 60 cartas con escasez presente o anticipada. Un diccionario con los términos *falta*, *escasez*, *carestía* y *hambre* marca 80 cartas, de las cuales 45 están en el patrón. Su precisión es $45/80\approx 56\%$ y su exhaustividad, $45/60=75\%$. Entre los 35 falsos positivos, 19 contienen negaciones («no se experimenta falta alguna») y 9 usan *falta* en el sentido de delito o de ausencia de una persona.

**Paso 7. Mejorar y volver a medir en otra muestra.** Se añade una regla de negación y se restringe *falta* a su aparición junto a nombres de alimentos. No se puede evaluar el diccionario corregido sobre las mismas 200 cartas, porque la corrección se diseñó mirándolas. Se codifica una segunda muestra de 200 y ahí se reporta, supongamos, precisión de 79 % y exhaustividad de 71 %.

**Paso 8. Corregir la serie.** En la década de 1790 el diccionario marca el 30 % de las cartas. Si en esa década su exhaustividad es 0,71 y su tasa de falsos positivos 0,08, la proporción corregida es

$$
\pi=\frac{0{,}30-0{,}08}{0{,}71-0{,}08}=\frac{0{,}22}{0{,}63}\approx 0{,}35.
$$

La frase publicable dice: «Estimamos que alrededor de un tercio de las cartas conservadas de gobernadores en la década informa de escasez presente o anticipada». El sujeto de la frase son las cartas conservadas, y eso es deliberado.

## 💻 Práctica en código

El programa trabaja sobre un corpus sintético de doce frases ficticias, cada una con su etiqueta verdadera. Compara dos extractores: un diccionario ingenuo y otro con normalización de acentos y una regla de negación de alcance corto. Para cada uno calcula precisión y exhaustividad y lista los errores con su identificador, que es la forma mínima de trazabilidad.

```python
import re, unicodedata

CORPUS = [
 ("c01", 1, "Se padece gran falta de trigo en esta villa"),
 ("c02", 0, "No se experimenta falta alguna de trigo"),
 ("c03", 1, "La carestia del pan aflige a los pobres"),
 ("c04", 0, "El reo fue condenado por una falta leve"),
 ("c05", 1, "Hay HAMBRE en los pueblos de la cordillera"),
 ("c06", 0, "Gracias a Dios no hay hambre ni peste"),
 ("c07", 1, "Se teme escasez de granos para la cuaresma"),
 ("c08", 0, "El mercado se halla bien abastecido"),
 ("c09", 1, "Los vecinos no tienen con que comer"),
 ("c10", 0, "Cesó la carestía con la llegada de los buques"),
 ("c11", 1, "Es notoria la escaséz de maíz en el partido"),
 ("c12", 0, "Me hace falta la firma del escribano"),
]
TERMINOS = {"falta", "escasez", "carestia", "hambre"}
NEGADORES = {"no", "ni", "sin", "ceso"}

def ingenuo(texto):
    return int(any(p in TERMINOS for p in texto.split()))

def normalizar(texto):
    t = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in t if not unicodedata.combining(c))

def con_negacion(texto, ventana=4):
    palabras = re.findall(r"[a-z]+", normalizar(texto))
    for i, p in enumerate(palabras):
        if p in TERMINOS and not NEGADORES & set(palabras[max(0, i - ventana):i]):
            return 1
    return 0

def evaluar(nombre, f):
    vp = fp = fn = 0
    errores = []
    for ident, verdad, texto in CORPUS:
        pred = f(texto)
        vp += pred and verdad
        fp += pred and not verdad
        fn += verdad and not pred
        if pred != verdad:
            errores.append((ident, "falso positivo" if pred else "omitido", texto))
    prec = vp / (vp + fp) if vp + fp else 0.0
    exh = vp / (vp + fn)
    print(f"\n{nombre}: precision {100*prec:5.1f} %   exhaustividad {100*exh:5.1f} %")
    for e in errores:
        print(f"   {e[0]}  {e[1]:14s}  {e[2]}")

assert len({c[0] for c in CORPUS}) == len(CORPUS), "identificadores repetidos"
evaluar("diccionario ingenuo", ingenuo)
evaluar("normalizado + negacion", con_negacion)
```

Lee primero la lista de errores del diccionario ingenuo. Omite frases por razones triviales y distintas entre sí: una mayúscula, un acento puesto donde hoy no va. Y marca como escasez oraciones que la niegan. Ninguno de esos errores es exótico; todos aparecen en la primera hora de trabajo con documentos reales.

El segundo extractor corrige buena parte y conserva dos clases de error instructivas. Sigue omitiendo la frase de los vecinos que «no tienen con qué comer», porque la escasez está expresada sin ninguno de los términos: ampliar la lista ayuda y nunca termina. Y sigue marcando usos de *falta* que no se refieren a alimentos, porque la regla no sabe de qué hay falta. Obsérvese también que la ventana de negación es un parámetro: con ventana larga, un «no» de la oración anterior anularía una mención legítima.

Para continuar, sustituye el corpus por cincuenta oraciones que transcribas tú de una fuente de dominio público, sepáralas en dos mitades *antes* de tocar el diccionario y reporta el desempeño final solo sobre la mitad que no miraste. Guarda ambos resultados en el laboratorio del bloque.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es doble. Por un lado, los métodos automáticos pueden medir de manera reproducible propiedades bien definidas de corpus grandes, y su error puede estimarse comparando con la lectura humana sobre muestras probabilísticas. Por otro, la composición del corpus puede producir tendencias espurias de gran magnitud, como mostró la crítica a los libros digitalizados.

Algo menos seguro, aunque razonable, es que series textuales validadas informen sobre procesos históricos externos al corpus, cuando se las combina con crítica de fuentes y con indicadores independientes. Una serie de menciones de carestía que coincide con precios notariales del trigo gana credibilidad justamente por esa coincidencia. Cuánto apoyo da en cada caso depende de la estabilidad con que se producía el documento.

Hay dos discusiones abiertas. La primera es el valor de los modelos de tópicos como instrumento de medición: para explorar hay amplio acuerdo, pero para construir variables que entren en un modelo causal, la dependencia respecto del preprocesamiento, del número de tópicos y de la interpretación de sus etiquetas genera desconfianza fundada, y distintos autores trazan la línea en lugares distintos. La segunda es hasta dónde la crítica poscolonial y archivística es compatible con la cuantificación. Una posición sostiene que contar categorías producidas por el poder las naturaliza; otra responde que contar es una de las mejores maneras de mostrar cómo operaban. La clase toma partido solo en un punto procedimental: el nombre de la variable debe decir qué se contó.

Y hay cosas que el método no autoriza: que la frecuencia de una palabra mida la frecuencia de un hecho; que un corpus grande sea representativo por ser grande; que la ausencia de menciones equivalga a ausencia del fenómeno, problema ya conocido de [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) y [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md); o que una salida fluida de un sistema de extracción corresponda a lo que el documento dice.

## 🌎 Desde Chile y América Latina

La región ofrece corpus extraordinarios y dificultades propias. En Chile, Memoria Chilena y la Biblioteca Nacional Digital, el Archivo Nacional y los registros de sesiones del Congreso Nacional permiten proyectos de texto sobre dos siglos de vida política y social. Para el periodo colonial y republicano temprano, buena parte del material es manuscrito, con abreviaturas, ortografía inestable y escribanos de hábitos muy distintos, lo que hace que la cuarta flecha del diagrama sea la más cara.

La advertencia estructural fue formulada con fuerza por Ángel Rama: en América Latina la escritura fue desde la colonia un atributo y un instrumento de una minoría letrada asociada al poder urbano, administrativo y eclesiástico (Rama, 1984). Un corpus de textos latinoamericanos anteriores a la alfabetización masiva es, en una medida difícil de exagerar, el habla de esa ciudad letrada sobre los demás. Medir «demandas populares» en ese material exige distinguir peticiones firmadas por comunidades, a menudo mediadas por un escribano o un abogado, de descripciones de esas demandas hechas por autoridades.

Hay además lenguas. Fuentes en mapudungun, quechua o aymara, y fuentes en castellano llenas de préstamos y topónimos de esas lenguas, degradan cualquier herramienta entrenada con español peninsular contemporáneo. Un reconocedor de entidades que convierte un *lonko* en nombre de lugar introduce un error sistemático contra cierto tipo de actor. La validación por estratos debe incluir ese eje, y el trabajo con materiales indígenas debe considerar quién tiene autoridad sobre su procesamiento, según lo discutido en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

## 🛠️ Taller y ejercicios

**Taller: construir y certificar una variable textual.** Elige un periódico o una serie de documentos de dominio público y define una categoría, por ejemplo «noticia de paralización laboral». Escribe el manual de codificación, saca 60 fragmentos al azar y codifícalos. Deja pasar unos días y vuelve a codificarlos sin mirar lo que pusiste: la kappa entre tus dos rondas mide cuánto depende la variable de tu humor (es acuerdo intracodificador, más benigno que el de dos personas, y debes decirlo). Revisa los desacuerdos, corrige el manual, escribe un diccionario en Python y evalúalo contra 40 fragmentos nuevos. El entregable es un certificado de una página: definición, kappa, precisión, exhaustividad, composición de la muestra y cinco errores comentados con su referencia a la fuente. Si lo haces con otras personas, reemplaza la segunda ronda por una lectura independiente.

**Ejercicio 1 (básico).** Un extractor marca 120 documentos; 90 son correctos. En el corpus hay 150 documentos de la categoría. Calcula precisión y exhaustividad.

<details>
<summary>Solución</summary>

Precisión: $90/120=75\%$. Exhaustividad: $90/150=60\%$. Tres de cada cuatro marcas son acertadas y se pierden cuatro de cada diez documentos relevantes. Si la pérdida se concentra en un periodo, la serie temporal tendrá una tendencia espuria.

</details>

**Ejercicio 2 (básico-intermedio).** Dos codificadores clasifican 100 actas. Ambos dicen «sí» en 5, ambos «no» en 85, y discrepan en 10 (5 en cada dirección). Calcula el acuerdo observado y la kappa, y comenta.

<details>
<summary>Solución</summary>

$p_o=0{,}90$. Cada codificador dice «sí» en 10 actas, de modo que $p_e=0{,}1^2+0{,}9^2=0{,}82$. Entonces $\kappa=(0{,}90-0{,}82)/0{,}18\approx 0{,}44$. Con una categoría rara, un 90 % de coincidencia es compatible con un acuerdo mediocre: de las 15 actas que al menos uno consideró positivas, solo coinciden en 5.

</details>

**Ejercicio 3 (intermedio).** En 1840 el corpus tiene 800 cartas de intendentes, 20 % de ellas sobre orden público, y 200 de párrocos, 5 % sobre orden público. En 1860 tiene 200 de intendentes, 20 % sobre orden público, y 800 de párrocos, 5 % sobre orden público. Calcula la serie cruda y la estandarizada con pesos iguales.

<details>
<summary>Solución</summary>

Cruda en 1840: $(160+10)/1000=17\%$. Cruda en 1860: $(40+40)/1000=8\%$. La serie cruda cae a menos de la mitad. Estandarizada con pesos de 50 % por estrato: $0{,}5\cdot 20\%+0{,}5\cdot 5\%=12{,}5\%$ en ambos años. Dentro de cada tipo de emisor nada cambió; toda la caída es composición.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un extractor tiene exhaustividad 0,90 y falsos positivos 0,05 en impresos de 1910, y exhaustividad 0,55 y falsos positivos 0,05 en manuscritos de 1810. En ambos periodos marca el 16 % de los documentos. Estima la proporción verdadera en cada uno e interpreta.

<details>
<summary>Solución</summary>

En 1910: $(0{,}16-0{,}05)/(0{,}90-0{,}05)\approx 12{,}9\%$. En 1810: $(0{,}16-0{,}05)/(0{,}55-0{,}05)=22\%$. La serie cruda sugería estabilidad; la corregida sugiere una caída de unos nueve puntos. La conclusión depende críticamente de la exhaustividad en 1810, de modo que conviene propagar su intervalo de confianza antes de interpretar.

</details>

**Ejercicio 5 (avanzado).** Demuestra que si $r_t=r$ y $f_t=f$ son constantes en el tiempo, con $r>f$, la serie observada $q_t$ conserva el signo de todos los cambios de $\pi_t$ pero atenúa su magnitud. ¿Qué implica para comparar el tamaño de dos crisis?

<details>
<summary>Solución</summary>

De $q_t=f+(r-f)\pi_t$ se sigue $q_t-q_s=(r-f)(\pi_t-\pi_s)$. Como $r-f>0$, los signos coinciden, y como $r-f\le 1$, la magnitud se reduce por ese factor. Con $r=0{,}70$ y $f=0{,}10$, un aumento real de 20 puntos se observa como 12. Si se comparan dos crisis medidas con el mismo instrumento, su razón de cambios se conserva; si se comparan contra un umbral externo («la escasez afectó a más de un tercio»), hay que corregir primero.

</details>

## ⚠️ Errores frecuentes

**Contar sin denominador.** El número de menciones crece cuando crece el número de documentos, aunque nada cambie en lo que dicen. Toda serie debe acompañarse de su base: cuántos documentos hubo cada año.

**Validar solo los aciertos.** Revisar lo que el sistema encontró permite estimar la precisión, pero deja la exhaustividad en la oscuridad, porque no ves lo que se le escapó. Hay que leer también una muestra de lo que no marcó.

**Ajustar y evaluar sobre la misma muestra.** Un diccionario pulido mirando doscientas cartas funcionará de maravilla en esas doscientas cartas, y eso no dice nada sobre las demás.

**Poner nombres ambiciosos.** Llamar «índice de malestar social» a la frecuencia de cinco palabras en dos periódicos capitalinos promete lo que la medida no tiene. El nombre debe decir lo que se contó.

**Aplicar herramientas modernas sin adaptar.** Lematizadores (que reducen cada palabra a su forma base), reconocedores de entidades y análisis de sentimiento entrenados en texto reciente fallan de manera sistemática con la ortografía y el vocabulario históricos.

**Perder el camino de vuelta.** Si al final del proyecto no puedes abrir el documento que produjo un valor atípico, no puedes saber si la anomalía más interesante de la serie es un hallazgo histórico o un error de lectura, y nadie más podrá comprobarlo.

## ✅ Autoevaluación y rúbrica

Abre mentalmente un diario de hace cien años y piensa cuántas veces dice «orden público». Ahora cierra la clase y contesta por escrito qué harías antes de convertir ese conteo en historia.

1. Enumera las seis transformaciones de la cadena y da un ejemplo de tendencia espuria para tres de ellas.
2. ¿Por qué el hallazgo de Pechenick y coautores afecta a la interpretación de curvas de frecuencia en libros?
3. ¿Qué significa una kappa de 0,45 y qué harías antes de entrenar un clasificador?
4. ¿Cuándo preferirías un diccionario a un modelo de tópicos?
5. Escribe la fórmula de corrección por exhaustividad y falsos positivos y di qué supone.
6. Propón un nombre honesto para una variable extraída de partes policiales sobre ebriedad pública.

El certificado del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Manual de codificación | 25 % | Definición de una línea | Definición con ejemplos y contraejemplos | Casos frontera resueltos con razones |
| Acuerdo | 20 % | Porcentaje simple | Kappa calculada | Kappa antes y después de revisar el manual, en muestras distintas |
| Evaluación del extractor | 25 % | Sobre la muestra de diseño | Sobre muestra nueva | Sobre muestra nueva y por estrato |
| Trazabilidad | 20 % | Cifras sin origen | Identificadores conservados | Cada error comentado se abre en la fuente |
| Nombre y alcance | 10 % | Nombra el fenómeno social | Nombra el corpus | Declara además qué inferencias no autoriza |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un corpus es un conjunto de documentos bien delimitado, que otra persona podría volver a reunir.
> - Todo conteo de menciones necesita su total de documentos al lado.
> - Hay que leer una muestra de lo que el sistema encontró y también de lo que dejó pasar.
> - Las herramientas entrenadas con textos actuales fallan con ortografía y vocabulario antiguos.
> - De cualquier número debes poder volver al documento que lo produjo.
>
> **Si te quedas con una sola idea:** lo que cuentas son palabras en papeles que sobrevivieron, y ponerle nombre de fenómeno social es una afirmación aparte.
>
> 💡 **Tip:** Cada vez que veas una curva subir, pregunta primero: ¿subió también la cantidad de documentos?
>
> 💡 **Tip:** Desconfía del nombre del índice. Reescríbelo diciendo literalmente qué se contó.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Barron, A. T. J., Huang, J., Spang, R. L., et al. (2018). *Individuals, institutions, and innovation in the debates of the French Revolution*. Proceedings of the National Academy of Sciences. — El caso de apertura. Leer primero cómo definen novedad y resonancia y luego cómo vuelven a los oradores concretos.
- Michel, J.-B., Shen, Y. K., Aiden, A. P., et al. (2011). *Quantitative analysis of culture using millions of digitized books*. Science. — Programa de series de frecuencia a gran escala. Leer anotando qué población de textos hay detrás de cada curva.
- Pechenick, E. A., Danforth, C. M., Dodds, P. S. (2015). *Characterizing the Google Books corpus: Strong limits to inferences of socio-cultural and linguistic evolution*. PLoS ONE. — Crítica de composición. Leer a continuación del anterior.
- Grimmer, J., Stewart, B. M. (2013). *Text as data: The promise and pitfalls of automatic content analysis methods for political texts*. Political Analysis. — Principios y mapa de métodos. Leer las secciones sobre validación antes del taller.
- Grimmer, J., Roberts, M. E., Stewart, B. M. (2022). *Text as Data: A New Framework for Machine Learning and the Social Sciences*. Princeton University Press. — Manual de referencia. Consultar la parte sobre medición cuando definas tu variable.
- Gentzkow, M., Kelly, B., Taddy, M. (2019). *Text as data*. Journal of Economic Literature. — Panorama para economistas e historiadores económicos. Leer la sección sobre representación del texto.
- Blei, D. M., Ng, A. Y., Jordan, M. I. (2003). *Latent Dirichlet allocation*. Journal of Machine Learning Research. — Artículo original del modelo de tópicos más usado. Leer la descripción del proceso generativo.
- Cohen, J. (1960). *A coefficient of agreement for nominal scales*. Educational and Psychological Measurement. — Definición de la kappa. Leer rehaciendo a mano el ejemplo trabajado de esta clase.
- Stoler, A. L. (2009). *Along the Archival Grain: Epistemic Anxieties and Colonial Common Sense*. Princeton University Press. — Crítica del archivo colonial como tecnología de gobierno. Leer el capítulo inicial preguntando qué mediría un clasificador sobre ese archivo.
- Rama, A. (1984). *La ciudad letrada*. Ediciones del Norte. — Escritura y poder en América Latina. Leer los primeros capítulos con la pregunta de quién habla en tu corpus.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C058 · Ciencia de datos e IA](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C060 · Reproducibilidad, software y auditoría →](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
