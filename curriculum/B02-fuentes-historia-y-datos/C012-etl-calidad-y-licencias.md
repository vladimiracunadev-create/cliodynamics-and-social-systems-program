<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C011 · Territorios, mapas y fronteras](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C074 · Proxies arqueológicos y paleodemográficos →](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C012 · ETL, calidad y licencias

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — las prácticas de procesamiento reproducible, validación y documentación están establecidas; su encaje con derechos de terceros y con la soberanía indígena sobre los datos exige juicio caso por caso.

![Mapa de la clase C012](../../assets/diagramas/clases/C012.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo dejar el trabajo con datos de forma que otra persona pueda rehacerlo, que los errores se detecten a tiempo y que puedas publicar sin apropiarte de lo ajeno. ETL es la sigla para eso de sacar datos de un lado, transformarlos y dejarlos listos en otro.
>
> **Piénsalo así.** Es como llevar la contabilidad de la kermés del colegio: guardas las boletas originales sin rayarlas, anotas aparte cada corrección y revisas que sume antes de presentarla. Si alguien pregunta en marzo, puedes mostrar de dónde salió cada peso.
>
> **Al terminar vas a poder** organizar un flujo de datos con originales intactos, correcciones documentadas, controles automáticos y licencias revisadas.
<!-- /intro -->

## 🏛️ Caso de apertura

Un equipo **ficticio** transcribe retasas andinas para un panel de tributo. Una asistente escribe los montos tal como aparecen en la edición que usa, con punto para los miles: `1.250` pesos. Otro asistente escribe `1250`. El archivo combinado se abre con un programa configurado en inglés, que interpreta `1.250` como uno coma veinticinco. Nadie recibe un mensaje de error. Tres semanas después, el modelo encuentra que la presión fiscal por tributario «se desplomó» en los repartimientos transcritos por la primera persona. Como esos repartimientos resultan ser los de una misma región, el hallazgo tiene una geografía, y como tiene una geografía alguien le encuentra una explicación histórica bastante buena.

El error es de un factor mil y sobrevivió porque ninguna etapa estaba obligada a mirarlo. Una regla de rango («ningún repartimiento tiene una tasa inferior a 50 pesos») lo habría detenido el primer día. Una regla contable («la suma de los renglones debe igualar el total que declara el documento») también. Y una regla de linaje («cada valor conserva la cadena de texto original») habría permitido repararlo en diez minutos en lugar de retranscribir.

Situaciones de esta familia tienen antecedentes reales y públicos. Cuando Thomas Herndon, Michael Ash y Robert Pollin reanalizaron un influyente trabajo de Carmen Reinhart y Kenneth Rogoff sobre deuda pública y crecimiento, encontraron una combinación de exclusión selectiva de datos, una ponderación discutible y un error de rango en una hoja de cálculo, que en conjunto alteraban de manera sustancial la cifra más citada (Herndon et al., 2014). En biología, una revisión de archivos suplementarios halló que alrededor de una quinta parte de los artículos examinados con listas de genes en hojas de cálculo contenía nombres de genes convertidos automáticamente en fechas u otros valores erróneos (Ziemann et al., 2016).

La moraleja de ambos casos es la misma. Personas competentes cometen errores triviales, los errores triviales pueden tener consecuencias que no lo son, y la defensa eficaz es un procedimiento que los haga visibles. Pedir más atención no es un procedimiento.

## 🎯 Propósito

En las cinco clases anteriores del bloque se tomaron decisiones: qué cuenta una fuente, cómo se codifica un rasgo, qué es una fila, qué se hace con un vacío, por dónde pasa un límite. Esta clase se ocupa de que esas decisiones sobrevivan. Sobrevivir significa tres cosas: que otra persona pueda rehacer el camino desde la transcripción hasta la tabla final, que un error introducido el martes se detecte antes de que llegue a una figura el viernes y que el resultado pueda publicarse sin apropiarse de lo que pertenece a otros.

La decisión de investigación que habilita es **diseñar el flujo de datos de un proyecto de manera que cada número del informe tenga una historia recuperable y un permiso conocido**. ETL es la sigla inglesa de extraer, transformar y cargar. En un proyecto de historia cuantitativa la extracción es sacar valores de ediciones, archivos o bases ajenas; la transformación es todo lo que se les hace después; la carga es la producción de la tabla que consumen los modelos. Alrededor de esas tres operaciones hay dos preguntas transversales: cómo sabemos que no rompimos nada, que es la pregunta por la calidad, y qué podemos hacer con el resultado, que es la pregunta por las licencias y por la ética.

El caso conductor seguirá siendo el panel andino de población y tributo. Al final de la clase deberías poder tomar tres transcripciones heterogéneas, una en tributarios, otra en «indios de tasa» y otra con la columna de pesos escrita con separador de miles, y producir un conjunto publicable: capa original intacta, script de transformación, informe de validación, diccionario de variables y declaración de derechos.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Organizar** un proyecto en capas de datos originales, intermedios y finales, con regla de inmutabilidad para la primera.
2. **Escribir** validaciones de esquema, rango, unicidad y consistencia contable para una tabla histórica.
3. **Implementar** en Python una transformación determinista con suma de verificación y cuarentena de filas inválidas.
4. **Redactar** un diccionario de variables y una ficha de conjunto de datos que incluya procedencia y usos desaconsejados.
5. **Distinguir** entre derechos sobre el documento, sobre la edición, sobre la imagen, sobre la base de datos y sobre el código, y escoger una licencia compatible para lo propio.
6. **Contrastar** los principios FAIR y CARE e identificar cuándo entran en tensión.
7. **Auditar** un conjunto ajeno y decidir si puede incorporarse a un proyecto y republicarse.

**Prerrequisitos:** [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) a [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md). Se requiere leer Python básico; no se usan bibliotecas externas. La reproducibilidad de software en sentido amplio se profundiza en [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md).

## 🧩 Conceptos clave

**Capa original.** Conjunto de archivos tal como entraron al proyecto, que nunca se modifica. *Definición operacional:* cada archivo tiene registrada una suma de verificación y esa suma es la misma al final del proyecto. *Contraejemplo:* corregir una errata evidente directamente en la transcripción recibida destruye la posibilidad de saber que hubo una corrección, quién la hizo y con qué criterio.

**Transformación idempotente y determinista.** Operación que produce siempre la misma salida a partir de la misma entrada, y que puede ejecutarse de nuevo sin acumular efectos. *Definición operacional:* borrar la carpeta de salidas, correr el script dos veces y obtener archivos idénticos byte a byte. *Contraejemplo:* un script que añade filas al final de un archivo existente duplica el panel en la segunda ejecución.

**Validación.** Comprobación automática de que los datos cumplen reglas declaradas. *Definición operacional:* un conjunto de predicados que se evalúa en cada ejecución y que detiene el proceso o envía filas a cuarentena cuando falla. *Contraejemplo:* revisar la tabla a ojo y que «se vea bien» no es validación, porque no se repite igual ni deja registro.

**Linaje.** Información que permite ir desde un valor final hasta su origen. *Definición operacional:* cada fila de salida conserva identificador de archivo fuente, localización (folio o página) y valor crudo, y cada transformación aplicada tiene nombre. *Contraejemplo:* una nota que dice «datos tomados de Cook y otros» no permite auditar ninguna celda.

**Diccionario de variables.** Documento que define cada columna: nombre, significado, unidad, tipo, valores admisibles y codificación de ausencias. *Definición operacional:* una persona ajena puede calcular correctamente una tasa a partir de la tabla leyendo solo el diccionario. *Contraejemplo:* una columna llamada `pob` sin unidad puede contener habitantes, tributarios o ánimas, con factores de diferencia de cinco.

**Licencia.** Declaración de quien tiene derechos sobre un material acerca de qué pueden hacer otros con él y en qué condiciones. *Definición operacional:* se identifica el titular, el objeto cubierto y el texto aplicable. *Contraejemplo:* que un archivo se pueda descargar sin contraseña no es una licencia, y que el repositorio de código tenga una licencia permisiva no concede nada sobre los datos de terceros que contenga.

## 📖 Desarrollo

### Origen intelectual: de la buena conducta a la infraestructura

Durante mucho tiempo la reproducibilidad fue tratada como una virtud personal: el investigador ordenado llevaba un buen cuaderno. A medida que el análisis se trasladó al computador, se hizo evidente que el cuaderno tenía que ser ejecutable. Geir Kjetil Sandve y coautores condensaron la práctica en diez reglas que siguen siendo un buen punto de partida, entre ellas registrar cómo se produjo cada resultado, evitar la manipulación manual de datos y controlar versiones (Sandve et al., 2013). Poco después, Greg Wilson y coautores propusieron un conjunto de prácticas «suficientemente buenas», pensado para investigadores sin formación en ingeniería de software, que cubre gestión de datos, código, colaboración y organización de proyectos (Wilson et al., 2017).

Para la tabla misma hay dos referencias que ahorran discusiones. Hadley Wickham formuló la idea de datos ordenados, con variables en columnas y observaciones en filas (Wickham, 2014), ya usada en [C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md). Y Karl Broman y Kara Woo escribieron una guía breve para organizar datos en hojas de cálculo, con recomendaciones tan concretas como escribir fechas en formato año-mes-día, no dejar celdas vacías con significado implícito, poner un solo dato por celda y no codificar información con colores (Broman y Woo, 2018). La última es especialmente pertinente en historia, donde «las celdas amarillas son dudosas» es una convención que muere en la primera exportación a CSV.

### Arquitectura: cuatro capas

Una tubería mínima para un proyecto histórico tiene cuatro capas.

La **capa 0** contiene lo recibido: transcripciones, descargas, fotografías de folios. Es de solo lectura y tiene un manifiesto con nombre, fecha de ingreso, origen, derechos y suma de verificación de cada archivo.

La **capa 1** contiene la extracción: tablas en un formato común, con los valores todavía como texto y en el vocabulario de la fuente. Aquí `1.250` sigue siendo la cadena `1.250` y «indios de tasa» sigue siendo «indios de tasa». El propósito es separar el problema de leer del problema de interpretar.

La **capa 2** contiene la armonización: tipos numéricos, unidades convertidas, categorías mapeadas mediante tablas explícitas, identificadores de lugar asignados desde la gaceta de [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md), estados de certeza de [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md). Cada decisión historiográfica vive en esta capa, en archivos de correspondencias que un historiador puede leer y discutir sin abrir el código.

La **capa 3** contiene los productos de análisis: el panel en la forma que consumen los modelos, con cotas o imputaciones etiquetadas como tales. Se regenera por completo a partir de las anteriores y no se edita jamás a mano.

```mermaid
flowchart TD
    A[Capa 0: recibido, solo lectura, con sumas] --> B[Extraccion]
    B --> C[Capa 1: tablas en texto, vocabulario de la fuente]
    C --> D{Validacion de esquema}
    D -->|Falla| Q[Cuarentena con motivo]
    D -->|Pasa| E[Armonizacion con tablas de correspondencia]
    E --> F[Capa 2: tipos, unidades, identificadores, certeza]
    F --> G{Validacion de rango y cuadre}
    G -->|Falla| Q
    G -->|Pasa| H[Capa 3: panel de analisis]
    H --> I[Modelos y figuras]
    J[Manifiesto de derechos] --> K{Puede publicarse}
    H --> K
    K -->|Si| L[Paquete publico]
    K -->|No| M[Metadatos publicos, datos restringidos]
    Q --> N[Revision humana y registro de decision]
    N --> C
```

Dos rasgos del diagrama merecen atención. La cuarentena tiene salida: una fila que falla no se borra, vuelve a la capa 1 después de que una persona decida y lo registre. Y la pregunta por la publicación se hace sobre el manifiesto de derechos, que se llenó al ingresar los archivos. Averiguar los permisos la semana antes de enviar el artículo es averiguarlos tarde.

### Medición: qué significa calidad

«Calidad de datos» es una expresión demasiado amplia para ser operativa. Conviene descomponerla en cinco clases de regla, ordenadas de la más barata a la más informativa.

Las reglas de **esquema** comprueban que existan las columnas esperadas y que los tipos se puedan interpretar. Las de **unicidad** comprueban la clave primaria, como en [C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md). Las de **rango** comprueban que los valores caigan en un intervalo históricamente posible: un repartimiento con tres millones de tributarios o con menos uno debe detener el proceso. Las de **integridad referencial** comprueban que todo identificador de lugar o de fuente exista en su tabla maestra.

Las quintas, las de **cuadre**, son las más valiosas y las menos usadas. Explotan la redundancia interna de los documentos fiscales. Una retasa suele declarar el número de tributarios, la tasa por cabeza y el total; un resumen provincial declara renglones y suma. Esas identidades contables permiten detectar errores de transcripción, de edición e incluso del escribano original. Cuando el cuadre falla hay que distinguir quién se equivocó: si el folio dice un total que no corresponde a sus renglones, el dato correcto para la capa 1 es el erróneo, con una bandera. Corregir en silencio al escribano borra evidencia.

A las reglas se añade un indicador de proceso: la **tasa de error de transcripción**, estimada con doble digitación de una muestra aleatoria de filas y comparación. Es el análogo, para números, de la doble codificación de [C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md).

### Variantes: derechos sobre cinco cosas distintas

La palabra «licencia» suele esconder que en un conjunto de datos históricos hay por lo menos cinco objetos con regímenes distintos.

El **documento original** del siglo XVI está normalmente en dominio público en cuanto obra, aunque el acceso físico lo regule el archivo. La **edición moderna** puede tener protección sobre introducción, notas, estudio y, según la jurisdicción, sobre aspectos del aparato editorial. La **imagen digital** del folio puede estar sujeta a condiciones del repositorio, contractuales o de propiedad intelectual. La **base de datos** como compilación puede estar protegida por la selección o disposición, y en la Unión Europea existe además un derecho específico del fabricante de bases de datos. Y el **código** con que se procesa todo pertenece a quien lo escribió, o a su institución, y se licencia aparte.

Los hechos individuales, como que un documento asigne cierta cifra de tributarios a cierto pueblo, por lo general no son apropiables por derecho de autor. De ahí no se sigue que se pueda volcar una base ajena entera en la propia y republicarla. La pregunta operativa tiene tres partes: qué estoy reproduciendo exactamente, bajo qué condiciones lo obtuve y qué permiten esas condiciones hacer con derivados.

Para lo que produce el propio proyecto, la recomendación habitual es separar: una licencia de software de código abierto para el código; una licencia Creative Commons de atribución (CC BY) o una dedicación al dominio público (CC0) para los datos sobre los que se tengan derechos suficientes; y una licencia Creative Commons para textos y figuras. Las variantes con cláusula de no comercial o de compartir igual tienen efectos sobre la combinabilidad con otras bases que conviene entender antes de elegirlas. Nada de esta sección es asesoramiento jurídico; ante un caso real dudoso se consulta a la oficina competente de la universidad.

### Frontera: FAIR, CARE y la ficha de conjunto

En 2016 un grupo amplio de autores propuso que los datos científicos fuesen localizables, accesibles, interoperables y reutilizables, los principios FAIR (Wilkinson et al., 2016). Conviene notar que «accesible» no significa «abierto»: un conjunto restringido puede ser FAIR si sus metadatos son públicos y las condiciones de acceso están claras.

FAIR mira los datos desde la perspectiva de quien quiere usarlos. Desde los movimientos de soberanía de datos indígenas se formuló un complemento que mira desde la perspectiva de los pueblos a los que los datos se refieren: los principios CARE, por sus siglas en inglés de beneficio colectivo, autoridad para controlar, responsabilidad y ética (Carroll et al., 2020). Para un panel sobre tributo andino o sobre población mapuche, las preguntas que CARE obliga a hacer son concretas: ¿hay comunidades vivas que se identifiquen con quienes aparecen contados?, ¿los datos incluyen nombres, linajes, ubicaciones de sitios o de recursos?, ¿puede su publicación usarse contra esas comunidades en un litigio por tierras o aguas?, ¿quién debería participar en decidir? FAIR y CARE pueden tensionarse, y la tensión no se resuelve eligiendo uno por defecto.

El instrumento que reúne todo lo anterior es la **ficha del conjunto de datos**. Timnit Gebru y coautoras propusieron, pensando en aprendizaje automático, que todo conjunto se acompañe de un documento que responda para qué se creó, qué contiene, cómo se recolectó, qué procesamiento tuvo, qué usos se desaconsejan y cómo se mantendrá (Gebru et al., 2021). Trasladada a la historia, la ficha es el lugar natural de la crítica de fuentes: ahí viaja, junto a la tabla, la frase «esto cuenta obligados a tributar y no habitantes».

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C012](../../assets/diagramas/clases/C012-ejemplo.svg)

Recibimos la transcripción de una retasa **ficticia** con cuatro repartimientos. El documento declara tributarios, tasa en pesos por tributario y monto total, y al final un gran total de 15.450 pesos.

| Fila | Repartimiento | Tributarios | Tasa | Monto transcrito |
|---|---|---|---|---|
| 1 | R01 | 800 | 5 | 4.000 |
| 2 | R02 | 650 | 6 | 3900 |
| 3 | R03 | 1.100 | 4 | 4.400 |
| 4 | R04 | 450 | 7 | 3.510 |

**Paso 1. Capa 0.** Guardamos el archivo recibido y calculamos su suma de verificación. No se toca, aunque ya se vea que la fila 2 usa otra convención numérica.

**Paso 2. Capa 1 y regla de formato.** Los valores entran como texto. Declaramos, tras confirmar la convención de la edición, que el punto es separador de miles. La función de lectura acepta dígitos con o sin puntos de miles bien formados y rechaza cualquier otra cosa. Con esa regla, `4.000` es 4000 y `3900` es 3900.

**Paso 3. Cuadre por fila.** Para cada renglón debe cumplirse

$$
\text{tributarios}\times\text{tasa}=\text{monto}.
$$

Fila 1: $800\cdot 5=4.000$. Fila 2: $650\cdot 6=3.900$. Fila 3: $1.100\cdot 4=4.400$. Fila 4: $450\cdot 7=3.150$, pero el monto transcrito es 3.510. La discrepancia es de 360 pesos, y la forma de ambos números sugiere una transposición de dígitos: 3150 y 3510.

**Paso 4. Cuadre del total.** La suma de los montos tal como se transcribieron es

$$
4.000+3.900+4.400+3.510=15.810,
$$

mientras que el gran total declarado es 15.450. La diferencia es exactamente 360. Con 3.150 en la fila 4, la suma da 15.450. Tenemos tres indicios independientes (producto de la fila, gran total y patrón de transposición) que apuntan al mismo error.

**Paso 5. Decidir y registrar.** La fila 4 va a cuarentena. Una persona abre la edición en la página correspondiente. Hay dos desenlaces posibles. Si la edición dice 3.150, el error era nuestro: se corrige mediante una entrada en el archivo de correcciones, con fila, valor anterior, valor nuevo, página, persona y fecha. Si la edición dice 3.510, el error es de la edición o del escribano: el valor se conserva, se añade la bandera `no_cuadra` y el análisis se corre con ambas cifras. En ningún caso se edita la capa 0.

**Paso 6. Derechos y publicación.** El manifiesto de este ejercicio dice: documento original en dominio público; transcripción propia hecha a partir de una edición del siglo XX; sin reproducción de notas ni de estudio introductorio. Publicamos la tabla de valores con referencia a edición y página, el código, el archivo de correcciones y la ficha del conjunto. No publicamos los escaneos de la edición. La ficha declara como uso desaconsejado la conversión de tributarios a habitantes sin un modelo explícito.

## 💻 Práctica en código

El programa implementa los pasos 1 a 4 en unas cincuenta líneas. Trabaja con un CSV incrustado para ser autocontenido, calcula la suma de verificación de la entrada, lee los números con una regla estricta, separa filas válidas de filas en cuarentena con su motivo y comprueba el gran total. Incluye una quinta fila con un valor escrito a la inglesa, `2,500.00`, para mostrar un rechazo de formato.

```python
import csv, hashlib, io, re

RECIBIDO = """repartimiento,tributarios,tasa,monto
R01,800,5,4.000
R02,650,6,3900
R03,1.100,4,4.400
R04,450,7,3.510
R05,500,5,"2,500.00"
"""
TOTAL_DECLARADO = 15450
print("sha256 capa 0:", hashlib.sha256(RECIBIDO.encode()).hexdigest()[:16])

PATRON = re.compile(r"\d+|\d{1,3}(\.\d{3})+")

def entero(texto):
    if not PATRON.fullmatch(texto):
        raise ValueError(f"formato numerico no admitido: {texto!r}")
    return int(texto.replace(".", ""))

def procesar(crudo):
    validas, cuarentena = [], []
    for n, fila in enumerate(csv.DictReader(io.StringIO(crudo)), 1):
        try:
            t, tasa, monto = (entero(fila[c]) for c in ("tributarios", "tasa", "monto"))
        except ValueError as err:
            cuarentena.append((n, fila["repartimiento"], str(err)))
            continue
        if not 10 <= t <= 50_000:
            cuarentena.append((n, fila["repartimiento"], f"tributarios fuera de rango: {t}"))
        elif t * tasa != monto:
            motivo = f"no cuadra: {t} x {tasa} = {t * tasa}, transcrito {monto}"
            cuarentena.append((n, fila["repartimiento"], motivo))
        else:
            validas.append({"id": fila["repartimiento"], "monto": monto,
                            "linaje": f"recibido:fila{n}", "crudo": fila["monto"]})
    return validas, cuarentena

validas, cuarentena = procesar(RECIBIDO)
for v in validas:
    print("valida     ", v)
for q in cuarentena:
    print("cuarentena ", q)

correcciones = {"R04": {"monto": 3150, "motivo": "transposicion verificada en la edicion (ficticio)"}}
documento = {v["id"]: v["monto"] for v in validas}
for rid, c in correcciones.items():
    documento[rid] = c["monto"]
    print("correccion ", rid, c)

suma = sum(documento.values())
print(f"suma de R01-R04: {suma}  declarado: {TOTAL_DECLARADO}  cuadra: {suma == TOTAL_DECLARADO}")
print("idempotente:", procesar(RECIBIDO) == (validas, cuarentena))
```

La salida puede leerse como un informe de ingreso. Tres filas pasan, cada una con su linaje y con la cadena original del monto conservada junto al número interpretado. Dos van a cuarentena por motivos diferentes: R04 porque el producto no coincide con el monto y R05 porque su formato pertenece a otra convención. Fíjate en que R05 no fue «arreglada»: el programa podría adivinar que significa 2.500, y adivinar es precisamente lo que produjo el desastre del caso de apertura.

Después se aplica la corrección, que vive en una estructura separada con su motivo, y la suma de los cuatro repartimientos del documento coincide con el gran total. La última línea comprueba que volver a procesar la misma entrada produce el mismo resultado. Como extensión, mueve `correcciones` a un segundo CSV incrustado y añade una regla que falle si una corrección se refiere a un identificador que no existe en la entrada: las correcciones huérfanas son una fuente clásica de errores cuando la capa 0 se actualiza.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que los errores de procesamiento de datos ocurren en investigación publicada, incluida la de alto impacto, y que algunos alteran conclusiones. Los reanálisis y revisiones citados en el caso de apertura son ejemplos documentados, y la posibilidad de detectarlos dependió de acceder a los archivos de trabajo.

**Sostiene con firmeza** que separar datos originales de transformaciones y automatizar validaciones reduce clases enteras de error. No hace falta un ensayo controlado para saber que una comprobación de suma detecta un total que no suma.

**Sostiene moderadamente** que publicar datos y código mejora la reproducibilidad efectiva. La disponibilidad es necesaria y con frecuencia insuficiente: materiales publicados pueden no ejecutarse, carecer de diccionario o depender de decisiones no documentadas. El beneficio proviene del paquete completo y de que alguien lo pruebe en una máquina ajena.

**Es materia de debate** dónde trazar la línea entre apertura y control cuando los datos se refieren a pueblos indígenas, a personas identificables o a sitios vulnerables. Una posición sostiene que la apertura por defecto es la mejor garantía contra el error y contra el monopolio de quienes llegaron primero al archivo. La posición CARE replica que la apertura por defecto ha funcionado históricamente como una segunda extracción, en la que la información de comunidades beneficia a terceros y las expone a ellas, y que la autoridad para decidir no puede quedar en quien digitalizó (Kukutai y Taylor, 2016). Entre ambas hay arreglos intermedios, como acceso graduado, gobernanza compartida y metadatos públicos con datos restringidos, cuya conveniencia depende del caso.

**No sostiene** que una tubería impecable produzca datos verdaderos. Se puede procesar de forma perfectamente reproducible un padrón fraudulento, y las validaciones de esta clase lo aprobarán si el fraude cuadra. Tampoco sostiene que una licencia abierta resuelva cuestiones éticas, ni que el formato elegido garantice conservación a largo plazo sin un repositorio que se haga cargo. Christine Borgman ha insistido en que qué cuenta como dato depende de la comunidad y del uso, y que compartir requiere un trabajo de contexto que los mandatos suelen subestimar (Borgman, 2015).

## 🌎 Desde Chile y América Latina

Un proyecto hecho en Chile trabaja dentro de un marco normativo concreto. La propiedad intelectual se rige por la Ley 17.336; el tratamiento de datos personales, por la Ley 19.628 y sus reformas, que importa en cuanto el panel incluya personas vivas o identificables, por ejemplo en series del siglo XX; y el acceso a información en poder de órganos del Estado, por la Ley 20.285 de transparencia. El patrimonio arqueológico está protegido por la Ley 17.288 de monumentos nacionales, lo que es pertinente para publicar coordenadas de sitios. Y Chile ratificó el Convenio 169 de la OIT, que establece obligaciones de consulta a pueblos indígenas respecto de medidas que les afecten. Ninguna de estas referencias sustituye la revisión de la norma vigente y de los procedimientos de la propia institución.

En cuanto a recursos, la región cuenta con repositorios y bibliotecas digitales públicas de gran valor, como Memoria Chilena de la Biblioteca Nacional, junto con archivos nacionales con catálogos en línea y redes de revistas en acceso abierto como SciELO. Sus condiciones de reutilización no son uniformes, ni siquiera dentro de un mismo portal, por lo que el manifiesto de derechos se llena pieza por pieza.

Hay por último una cuestión de dirección del flujo. Es frecuente que fuentes latinoamericanas sean transcritas localmente, con trabajo de asistentes, archiveros y tesistas, e incorporadas después a bases globales alojadas y citadas en otra parte. Una tubería con linaje permite reconocer ese trabajo de manera estructural: el campo que dice quién transcribió cada lote es a la vez un control de calidad y un registro de autoría. Publicar el conjunto regional con identificador propio y ficha en castellano, antes o a la vez que se contribuye a la base global, es una práctica barata que cambia quién aparece en la cita.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en parejas): la auditoría cruzada.** Cada pareja prepara en la primera hora un paquete mínimo con una tabla ficticia de quince filas de tributo o de precios, un script de validación con al menos una regla de cada una de las cinco clases, un diccionario de variables y una ficha de conjunto de una página. En la tabla debe esconder tres errores de naturaleza distinta. En la segunda hora intercambia paquetes con otra pareja, que tiene tres tareas sin poder hacer preguntas orales: ejecutar el script, encontrar los errores y decidir por escrito si el conjunto podría republicarse bajo CC BY, justificándolo con el manifiesto de derechos. El entregable es el paquete más el informe de auditoría recibido. Toda pregunta que la pareja auditora habría querido hacer de viva voz se anota como defecto de documentación.

**Ejercicio 1 (básico).** Asigna cada operación a su capa (0, 1, 2 o 3): (a) convertir «pesos ensayados» a gramos de plata con un factor documentado; (b) guardar la fotografía de un folio; (c) calcular la caída porcentual de tributarios por corregimiento; (d) digitar un renglón respetando la grafía «Chucuyto».

<details>
<summary>Solución</summary>

(a) Capa 2: es armonización de unidades y el factor debe vivir en una tabla de correspondencias con su fuente. (b) Capa 0: material recibido, inmutable. (c) Capa 3: producto de análisis, regenerable. (d) Capa 1: extracción en el vocabulario de la fuente; la normalización a «Chucuito» y la asignación de identificador de lugar ocurren después, en la capa 2.

</details>

**Ejercicio 2 (básico-intermedio).** Escribe una regla de cada clase (esquema, unicidad, rango, integridad referencial, cuadre) para una tabla con columnas `lugar_id`, `año`, `originarios`, `forasteros`, `total`.

<details>
<summary>Solución</summary>

Esquema: existen las cinco columnas y `año`, `originarios`, `forasteros` y `total` se interpretan como enteros o como nulo declarado. Unicidad: no se repite la pareja (`lugar_id`, `año`), salvo que la clave incluya fuente. Rango: `año` entre 1530 y 1825 y conteos no negativos por debajo de un máximo argumentado. Integridad: todo `lugar_id` existe en la gaceta. Cuadre: cuando los tres conteos están presentes, `originarios + forasteros == total`; si falla en el propio documento, bandera y no corrección.

</details>

**Ejercicio 3 (intermedio).** Se toma una muestra aleatoria de 200 valores ya transcritos y una segunda persona los digita de nuevo. Difieren en 7. Al revisar contra la fuente, 5 errores eran de la primera digitación y 2 de la segunda. Estima la tasa de error de la primera digitación y el número de errores esperables en una tabla de 12.000 valores. ¿Qué error no detecta este procedimiento?

<details>
<summary>Solución</summary>

La tasa estimada es $5/200=2{,}5\,\%$, con bastante incertidumbre muestral por tratarse de cinco casos. En 12.000 valores cabría esperar del orden de 300 errores. La doble digitación no detecta los casos en que ambas personas se equivocan igual, frecuentes con una grafía ambigua o una fotografía defectuosa, ni los errores presentes en la propia edición. Para esos se necesitan reglas de cuadre o una segunda fuente.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un proyecto quiere publicar bajo CC0 un conjunto compuesto por: (a) valores transcritos por el equipo desde manuscritos; (b) una tabla descargada de una base ajena con licencia CC BY-NC; (c) fotografías de folios obtenidas de un archivo cuyas condiciones prohíben la redistribución. Diseña un plan de publicación.

<details>
<summary>Solución</summary>

No puede publicarse el conjunto entero bajo CC0. (a) puede liberarse bajo CC0 si el equipo tiene los derechos pertinentes y no hay objeciones éticas. (b) no puede relicenciarse como CC0: la condición de atribución y la restricción comercial pertenecen a su titular; lo prudente es no redistribuirla y publicar el script que la descarga y la une, o distribuirla por separado respetando su licencia. (c) no se redistribuye: se publican signatura, folio y la suma de verificación del archivo usado. El paquete público incluye un manifiesto que dice qué falta y cómo obtenerlo.

</details>

**Ejercicio 5 (avanzado).** Un equipo ha construido un panel con nombres de caciques, linderos descritos en visitas y coordenadas estimadas de fuentes de agua en una zona donde hay un litigio actual por derechos de agua que involucra a comunidades indígenas. El financiador exige datos abiertos. Redacta, en no más de 200 palabras, una propuesta de publicación que tome en serio FAIR y CARE.

<details>
<summary>Solución</summary>

Una respuesta adecuada: detener la publicación de coordenadas y linderos hasta consultar con las comunidades concernidas, por sus canales de representación y con tiempo y presupuesto para ello; publicar de inmediato metadatos descriptivos con identificador, método, cobertura y condiciones de acceso, lo que satisface localizabilidad y transparencia ante el financiador; liberar el código y las variables agregadas que no permitan reconstruir ubicaciones; acordar con las comunidades un régimen para el resto, que puede ir de apertura a acceso mediado o a no publicación; documentar quién decidió qué y cuándo se revisará; ofrecer copia utilizable de los materiales a las propias comunidades. Conviene escribir al financiador que la mayoría de las políticas de datos abiertos admite excepciones justificadas y solicitar la suya por escrito.

</details>

## ⚠️ Errores frecuentes

**Editar el archivo recibido.** La corrección «rápida» sobre la capa 0 es irreversible en la práctica. Toda corrección vive en un archivo aparte con motivo y responsable.

**Confiar en la inferencia automática de tipos.** Separadores de miles, ceros a la izquierda en signaturas, fechas ambiguas y topónimos que parecen números son víctimas habituales. Se lee como texto y se convierte con reglas declaradas.

**Validar solo al final.** Un control que corre antes de enviar el artículo encuentra cientos de problemas mezclados. Las reglas se ejecutan en cada ingreso de datos, cuando la causa de una falla todavía es evidente.

**Corregir al escribano.** Si el documento suma mal, el dato es que suma mal. Reemplazar su total por el nuestro sin bandera destruye una pista sobre cómo se produjo la fuente.

**Poner una licencia al repositorio y darlo por resuelto.** El archivo `LICENSE` de la raíz no alcanza a materiales de terceros. Se necesita un manifiesto por origen.

**Publicar sin probar en una máquina limpia.** El paquete que corre en el computador del autor puede depender de una ruta, una configuración regional o un archivo que nunca se subió. La prueba final consiste en que otra persona lo ejecute desde cero.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Qué contiene cada una de las cuatro capas y cuál de ellas puede borrarse sin pérdida?
2. ¿Por qué las reglas de cuadre son especialmente valiosas en documentos fiscales?
3. ¿Qué se hace cuando un total no cuadra en el propio manuscrito? ¿Por qué?
4. Nombra los cinco objetos con regímenes de derechos potencialmente distintos en un conjunto histórico.
5. ¿En qué se diferencian las preguntas que hacen FAIR y CARE? Da un caso en que se tensionen.
6. ¿Qué debe decir la ficha de un panel de tributarios para evitar su uso más probable y más erróneo?

El paquete y la auditoría del taller se evalúan con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Separación de capas | 20 % | Un único archivo editado | Original intacto y script | Regeneración completa idéntica |
| Validaciones | 25 % | Solo esquema | Las cinco clases de regla | Cuarentena con motivos legibles por un historiador |
| Documentación | 20 % | Sin diccionario | Diccionario y ficha | La pareja auditora no necesitó preguntar nada |
| Derechos y ética | 20 % | Licencia única sin análisis | Manifiesto por origen | Identifica tensiones CARE y propone procedimiento |
| Informe de auditoría | 15 % | Lista de quejas | Errores hallados con evidencia | Distingue error de transcripción, de fuente y de diseño |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El archivo recibido no se edita nunca.
> - Cada corrección queda aparte, con su motivo y su responsable.
> - Borrar los resultados y volver a correr todo debe dar lo mismo.
> - Los controles de calidad se corren cada vez que entran datos, no solo al final.
> - Poder descargar algo no significa poder redistribuirlo.
>
> **Si te quedas con una sola idea:** si nadie puede rehacer tu tabla paso a paso, nadie tiene por qué creerle.
>
> 💡 **Tip:** No necesitas dominar ninguna herramienta para entender la clase. Sigue la idea de las capas: original, correcciones y resultado.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Sandve, G. K., Nekrutenko, A., Taylor, J., et al. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology. — Punto de entrada breve. Leer contra un proyecto propio y contar cuántas reglas cumple hoy.
- Wilson, G., Bryan, J., Cranston, K., et al. (2017). *Good enough practices in scientific computing*. PLoS Computational Biology. — Guía realista para equipos pequeños. Empezar por la sección de gestión de datos.
- Wickham, H. (2014). *Tidy data*. Journal of Statistical Software. — Criterio de forma para la capa 2. Leer los tipos de desorden y reconocer los de una transcripción real.
- Broman, K. W., Woo, K. H. (2018). *Data organization in spreadsheets*. The American Statistician. — Reglas concretas para la capa 1. Conviene entregarlo a todo asistente antes de su primer día de digitación.
- Herndon, T., Ash, M., Pollin, R. (2014). *Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff*. Cambridge Journal of Economics. — Reanálisis instructivo. Leer separando qué parte del cambio se debe a cada decisión o error.
- Ziemann, M., Eren, Y., El-Osta, A. (2016). *Gene name errors are widespread in the scientific literature*. Genome Biology. — Evidencia sobre conversiones automáticas. Artículo corto; preguntar cuál es el equivalente en tus columnas.
- Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Formulación de FAIR. Leer qué exige y qué no exige la letra A.
- Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). *The CARE Principles for Indigenous Data Governance*. Data Science Journal. — Formulación de CARE. Leer con un conjunto andino o mapuche concreto en mente.
- Kukutai, T., Taylor, J. (2016). *Indigenous Data Sovereignty: Toward an agenda*. ANU Press. — Volumen colectivo sobre soberanía de datos. Leer el capítulo introductorio preguntando quién tiene autoridad para decidir.
- Gebru, T., Morgenstern, J., Vecchione, B., et al. (2021). *Datasheets for datasets*. Communications of the ACM. — Modelo de ficha de conjunto. Recorrer sus preguntas y adaptarlas a una fuente colonial.
- Borgman, C. L. (2015). *Big Data, Little Data, No Data: Scholarship in the Networked World*. MIT Press. — Reflexión sobre qué es un dato en distintas disciplinas. Leer los capítulos sobre humanidades preguntando qué contexto debe viajar con la tabla.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C011 · Territorios, mapas y fronteras](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C074 · Proxies arqueológicos y paleodemográficos →](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
