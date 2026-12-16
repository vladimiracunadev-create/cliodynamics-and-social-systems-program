<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C007 · Fuentes primarias y secundarias](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C009 · Paneles sociedad-tiempo →](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C008 · Seshat y codificación histórica

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la codificación sistemática con libro de códigos es un método probado; la validez de variables concretas de Seshat y de algunos resultados derivados de ellas está en discusión activa.

![Mapa de la clase C008](../../assets/diagramas/clases/C008.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se hace para comparar muchas sociedades distintas haciéndoles a todas la misma pregunta. Algo como «¿tenía funcionarios?» obliga a definir qué es un funcionario, qué fechas se miran y qué se anota cuando no se sabe. A ese trabajo se le llama codificar.
>
> **Piénsalo así.** Imagina que con un amigo quieren hacer un ranking de picadas para almorzar. Si no acuerdan antes qué cuenta como «barato» o como «porción grande», cada uno va a llenar la tabla a su manera y el ranking no va a decir nada.
>
> **Al terminar vas a poder** escribir una regla de codificación que otra persona pueda aplicar sin preguntarte, y distinguir lo ausente de lo desconocido.
<!-- /intro -->

## 🏛️ Caso de apertura

Dos estudiantes reciben el mismo encargo: completar, para el dominio inca hacia 1500, la celda de una variable llamada «impuestos». Ambos leen bibliografía seria. La primera revisa a John Murra, que describió cómo el Estado obtenía trabajo por turnos de las unidades domésticas, lo aplicaba a tierras y rebaños separados para el Estado y el culto, y almacenaba el producto, mientras la gente conservaba el acceso a sus propios recursos (Murra, 1980). Lee también la síntesis arqueológica e histórica de Terence D'Altroy sobre la organización imperial (D'Altroy, 2015). Codifica: **presente**.

El segundo estudiante lee la definición de la variable en el cuestionario que les entregaron, que dice: «extracción regular de dinero o bienes de la propiedad o el ingreso de los súbditos». Razona así: el núcleo de la exacción inca era trabajo, y lo que se depositaba en los almacenes se había producido en tierras que no eran de los tributarios. Si la definición exige que se extraiga de la propiedad o el ingreso del súbdito, y si el trabajo corvée tiene su propia variable en otra parte del cuestionario, la respuesta es **ausente**, o como mínimo marginal. Codifica: **ausente**.

Ninguno cometió un error de lectura. Comparten casi todos los hechos. Discrepan sobre la correspondencia entre esos hechos y una categoría. Si a cada uno se le encargase la mitad de una base de trescientas sociedades, el resultado contendría una variable cuyo significado depende de quién codificó cada región, y cualquier regresión posterior encontraría «efectos regionales» que serían en parte efectos de codificador.

El caso se complica cuando avanzamos en el tiempo. Para 1575, bajo el régimen fiscal reorganizado por Francisco de Toledo, los tributarios debían una tasa en plata y en especies, además de la mita. La celda «impuestos» sería ahora «presente» para ambos estudiantes. Un análisis que use la variable del segundo estudiante detectará, por tanto, la *aparición* de la tributación en los Andes en el siglo XVI. Esa aparición es un producto de la definición. Lo que cambió históricamente fue la forma, la base y el beneficiario de una exacción que existía antes.

La solución no consiste en decidir cuál estudiante tiene razón. Consiste en reescribir el libro de códigos para que la pregunta no admita ambas respuestas: separar extracción en trabajo, en especie y en moneda; declarar el beneficiario; fijar la ventana; y prever un valor para el caso dudoso con obligación de justificarlo. Esa reescritura es el oficio que la clase enseña.

## 🎯 Propósito

Para comparar cien sociedades hay que hacerles a todas la misma pregunta. Esa frase parece trivial y contiene casi todos los problemas de esta clase. ¿Tenía el Estado inca funcionarios de tiempo completo? Para responder «presente» o «ausente» hay que haber decidido qué es un funcionario, qué cuenta como tiempo completo en una economía sin salarios, qué territorio y qué décadas abarca «el Estado inca», qué evidencia basta y qué se anota cuando dos especialistas competentes no están de acuerdo. Codificar es tomar esas decisiones de manera explícita, repetible y revisable.

La decisión de investigación que la clase habilita es doble. Por un lado, **diseñar una variable histórica codificable**: escribir su definición, sus valores admisibles, su regla de evidencia y su prueba de acuerdo entre codificadores antes de mirar si confirma la hipótesis. Por otro, **usar con criterio una base codificada por terceros**, en particular Seshat: Global History Databank, que es la infraestructura de referencia en cliodinámica para comparaciones de larga duración. Usarla con criterio significa saber qué es una fila, qué significa cada código, qué versión se descargó y qué parte del resultado final pertenece a la base y qué parte a las decisiones del analista.

El hilo conductor sigue siendo el de los Andes centrales. En [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) aprendimos a interrogar una visita colonial. Aquí damos el paso siguiente: traducir lo que visitas, arqueología e historiografía permiten decir sobre población y tributo a variables comparables con las de otras sociedades. Al terminar deberías poder escribir la ficha de codificación de «sistema de tributación en trabajo» para tres ventanas temporales andinas, incluida la celda en la que la respuesta honesta es que no se sabe.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Describir** la arquitectura de una base de historia comparada: polidad, ventana temporal, variable, valor, justificación y fuente.
2. **Escribir** una entrada de libro de códigos con definición, valores admisibles, umbral de evidencia y casos límite.
3. **Distinguir** entre presencia, ausencia, presencia inferida, ausencia inferida, desconocido y desacuerdo, y explicar qué se pierde al colapsarlos.
4. **Calcular** el porcentaje de acuerdo y la kappa de Cohen entre dos codificadores e interpretar la diferencia entre ambos.
5. **Implementar** en Python un validador de registros codificados y un cálculo de acuerdo con la biblioteca estándar.
6. **Separar** problemas de fiabilidad de problemas de validez, con un ejemplo andino de cada uno.
7. **Redactar** la sección de datos de un artículo que use Seshat, con versión, reglas de recodificación y análisis de sensibilidad.

**Prerrequisitos:** fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)). Es útil recordar la discusión sobre periodización y escalas temporales ([C003](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md)). No se requiere estadística previa: la kappa se construye desde cero.

## 🧩 Conceptos clave

**Polidad.** Unidad política independiente, delimitada en el espacio y en el tiempo, que funciona como sujeto de la codificación. *Definición operacional:* se declaran nombre, fecha inicial, fecha final, área de referencia y el criterio por el que se considera continua a lo largo de ese intervalo. *Contraejemplo:* «los Andes» no es una polidad, porque en la mayor parte de su historia contuvo simultáneamente muchas; y el virreinato del Perú tampoco es una polidad independiente en sentido estricto, porque dependía de la monarquía hispánica.

**Libro de códigos.** Documento que fija, para cada variable, definición, valores admisibles, reglas de evidencia y tratamiento de casos límite. *Definición operacional:* dos personas que no se conocen, con el libro y la misma bibliografía, deberían producir el mismo valor en la gran mayoría de las celdas. *Contraejemplo:* una lista de nombres de columnas con ejemplos es un diccionario de datos; no dice qué hacer cuando el caso no se parece al ejemplo.

**Presencia y ausencia inferidas.** Valores que registran que un especialista o codificador concluye la presencia o la ausencia a partir de evidencia indirecta. *Definición operacional:* la celda tiene una justificación escrita que nombra la evidencia indirecta y el paso inferencial. *Contraejemplo:* poner «ausente» porque ninguna obra consultada menciona el rasgo no es ausencia inferida; es desconocido, salvo que se argumente que la mención debería existir si el rasgo hubiese existido.

**Desacuerdo.** Valor que conserva la existencia de posiciones especializadas incompatibles sobre la misma celda. *Definición operacional:* se registran al menos dos valores, cada uno con su fuente, sin adjudicación silenciosa. *Contraejemplo:* promediar un 0 y un 1 para obtener 0,5 produce un número que ningún especialista sostiene y que un modelo leerá como «presencia a medias».

**Fiabilidad.** Grado en que el procedimiento produce el mismo resultado al repetirse con otros codificadores. *Definición operacional:* se mide con doble codificación independiente sobre una muestra de celdas y un coeficiente de acuerdo corregido por azar. *Contraejemplo:* que la misma persona codifique dos veces igual puede reflejar que recuerda lo que puso.

**Validez.** Grado en que el valor codificado representa el concepto que la teoría requiere. *Definición operacional:* se argumenta la correspondencia entre concepto, indicador y puntuación, y se contrasta con casos donde la respuesta se conoce por otra vía (Adcock y Collier, 2001). *Contraejemplo:* codificar «escritura presente» como indicador de capacidad administrativa da una variable muy fiable y deja al Estado inca, que administraba con quipus, mal medido.

## 📖 Desarrollo

### Origen intelectual: de los archivos etnográficos al banco histórico

La idea de convertir descripciones de sociedades en variables comparables es anterior a Seshat en más de medio siglo. La antropología comparada estadounidense construyó grandes ficheros temáticos y, a partir de ellos, atlas y muestras codificadas. Un hito fue la Muestra Transcultural Estándar de George Murdock y Douglas White, un conjunto de 186 sociedades seleccionadas para representar la variación conocida reduciendo la proximidad histórica entre casos (Murdock y White, 1969). Aquella tradición descubrió pronto los tres problemas que siguen vivos: la calidad desigual de las descripciones, la no independencia de sociedades emparentadas o vecinas (materia de [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)) y la sensibilidad de los resultados a las decisiones de codificación.

Su limitación principal para la cliodinámica es que esas muestras son, en lo esencial, transversales: cada sociedad aparece en un «presente etnográfico». Una teoría sobre ciclos, crisis o crecimiento de la complejidad necesita ver a la misma región en momentos distintos. Seshat nació para proporcionar ese eje temporal. Peter Turchin y un equipo de historiadores, arqueólogos, antropólogos y científicos de sistemas presentaron el proyecto como un banco de datos global de historia diseñado para contrastar hipótesis rivales (Turchin et al., 2015), y poco después publicaron una descripción metodológica de su flujo de trabajo (François et al., 2016).

### Arquitectura: qué es una observación

La unidad lógica de Seshat puede describirse con seis elementos: una **polidad**, una **fecha o intervalo**, una **variable**, un **valor**, una **justificación narrativa** y unas **referencias**. La muestra inicial se organizó en torno a treinta áreas geográficas naturales distribuidas en diez regiones del mundo, escogidas para incluir en cada región áreas de complejidad temprana, intermedia y tardía, y dentro de cada área se reconstruye la secuencia de polidades. Muchos análisis publicados convierten luego esa información en un panel con cortes a intervalos regulares, por ejemplo cada cien años.

Es indispensable ver que ese panel es un producto derivado. Entre la observación original («tal polidad, entre tales fechas, tenía tal rasgo según tal especialista») y la fila que entra a una regresión hay decisiones: qué polidad se asigna a un año en que hubo dos, cómo se trata un rasgo que apareció a mitad de la ventana, qué número representa un intervalo de población, qué se hace con los desconocidos.

```mermaid
flowchart TD
    A[Literatura especializada y consulta a expertos] --> B[Libro de codigos]
    B --> C[Codificacion por asistentes e investigadores]
    C --> D{Revision experta}
    D -->|Acuerdo| E[Valor con justificacion y referencia]
    D -->|Posiciones incompatibles| F[Valor en desacuerdo]
    D -->|Sin evidencia suficiente| G[Valor desconocido]
    E --> H[Version publicada de la base]
    F --> H
    G --> H
    H --> I[Decisiones del analista]
    I --> J[Panel con cortes temporales]
    J --> K[Modelo estadistico]
    I --> L[Analisis de sensibilidad]
    L --> K
```

El diagrama separa dos responsabilidades. Hasta `H` responde el equipo de la base. Desde `I` responde quien publica el análisis. Muchas controversias se vuelven manejables cuando se pregunta en cuál de los dos tramos vive la objeción.

### Mecanismo: cómo se construye una variable andina

Tomemos la variable que originó la discrepancia del caso de apertura y construyámosla bien. El concepto teórico es la capacidad del centro político para extraer recursos de la población. Ese concepto se descompone en al menos cuatro indicadores: existencia de obligación laboral regular hacia el centro; existencia de obligación en bienes; existencia de obligación en moneda o metal; y existencia de un registro que permita asignar la obligación a unidades identificables.

Para cada indicador se escribe una regla. Por ejemplo, para el primero: «Presente si existe evidencia de que unidades domésticas o comunidades debían periódicamente días de trabajo o contingentes de trabajadores a la autoridad central o a instituciones designadas por ella. No cuenta la movilización única para una campaña. No cuenta la ayuda recíproca entre hogares. Cuenta aunque haya contraprestaciones en comida y bebida». La regla tiene tres componentes que conviene reconocer: la condición positiva, las exclusiones y la decisión explícita sobre el caso fronterizo más previsible.

Aplicada a tres ventanas, la variable se comporta de manera informativa. Hacia 1500, en las provincias nucleares del dominio inca, el indicador laboral se codifica presente con evidencia convergente. Hacia 1575 se codifica presente también, con la mita como institución. Hacia 1100, para un valle serrano sin dominio imperial conocido, la respuesta puede ser desconocido: hay arquitectura que pudo requerir trabajo coordinado, pero pasar de muros a obligación regular hacia una autoridad central es una inferencia que un arqueólogo puede aceptar y otro rechazar. Alan Covey, que estudió la formación del núcleo inca en la región del Cuzco, es un buen ejemplo de cuánto depende esa lectura de la combinación de patrones de asentamiento y documentos posteriores (Covey, 2006).

### Medición: acuerdo entre codificadores

Una vez escrito el libro, hay que probarlo. El procedimiento básico es la doble codificación ciega: dos personas codifican de modo independiente la misma muestra de celdas y se compara. La medida intuitiva es el porcentaje de acuerdo, $p_o$. Su defecto es que ignora el acuerdo que se obtendría por azar. Si el 90 % de las celdas es «presente», dos codificadores que escriban «presente» sin leer nada coincidirán casi siempre.

Jacob Cohen propuso corregir por esa coincidencia esperada (Cohen, 1960). Sea $p_e$ la probabilidad de acuerdo si cada codificador asignara categorías al azar respetando sus propias frecuencias marginales:

$$
p_e=\sum_{k} p_{1k}\,p_{2k},
$$

donde $p_{1k}$ es la proporción de celdas que el primer codificador puso en la categoría $k$ y $p_{2k}$ la del segundo. El coeficiente es

$$
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

Vale 1 con acuerdo perfecto, 0 cuando el acuerdo observado iguala al esperado por azar y puede ser negativo. Es sensible a la prevalencia: con categorías muy desbalanceadas puede resultar baja aun con porcentaje de acuerdo alto. Para más de dos codificadores, datos incompletos o escalas ordinales, la familia de medidas tratada por Klaus Krippendorff es más adecuada (Krippendorff, 2004). Ningún umbral es universal. Lo que sí es universal es la obligación de reportar $p_o$, $\kappa$, la tabla cruzada y el número de celdas, y de leer los desacuerdos uno por uno, porque son el mejor diagnóstico disponible del libro de códigos.

### Variantes: consenso, pluralidad y codificación asistida

Hay al menos tres maneras de organizar la codificación. En el **modelo de consenso**, los desacuerdos se discuten hasta producir un valor único; gana usabilidad y pierde información sobre la incertidumbre. En el **modelo pluralista**, se conservan las codificaciones rivales como capas separadas y los análisis se repiten con cada capa; gana transparencia y multiplica el trabajo. En el **modelo asistido**, una herramienta propone valores con citas y una persona los acepta, corrige o rechaza; gana escala y corre el riesgo de que la propuesta ancle el juicio humano, además de los problemas que se estudian en [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md).

Seshat combina elementos de los dos primeros: tiene códigos explícitos para desacuerdo e incertidumbre y somete las codificaciones a revisión experta. Cuánto de esa riqueza sobrevive en un análisis concreto depende de lo que haga el analista con ella.

### Frontera: las objeciones fuertes

Tres críticas merecen conocerse en su mejor versión. La primera es **historiográfica**. Un grupo de historiadores y especialistas en religión, respondiendo a un artículo de 2019 basado en Seshat (retractado por *Nature* en julio de 2021), objetó codificaciones concretas y, de modo más general, el procedimiento por el que un conocimiento especializado y argumentativo se convierte en valores puntuales, así como el grado real de participación experta en esa conversión (Slingerland et al., 2020). La objeción no se responde diciendo que toda medición simplifica: exige mostrar, celda por celda, quién decidió y con qué.

La segunda es sobre **faltantes**. La crítica de Beheim y coautores mostró que convertir en ausencias una masa de valores desconocidos podía determinar la conclusión sustantiva de aquel artículo (Beheim et al., 2021). El caso completo se estudia en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) y la técnica en [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md). Para esta clase basta la moraleja arquitectónica: los códigos de incertidumbre de una base no protegen de nada si el primer paso del análisis los colapsa.

La tercera es sobre **agregación**. Uno de los resultados más citados del programa es que un conjunto amplio de medidas de organización social se resume en gran parte por un solo componente principal (Turchin et al., 2018). Se discute cuánto de esa unidimensionalidad refleja la historia y cuánto la selección de variables, la imputación y la correlación que introduce la propia disponibilidad de evidencia. [C120](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md) está dedicada a esa controversia.

Ninguna de las tres implica abandonar la codificación. La alternativa a codificar explícitamente suele ser comparar con categorías implícitas, que tienen los mismos problemas y ningún registro de ellos.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C008](../../assets/diagramas/clases/C008-ejemplo.svg)

Dos codificadoras, Ana y Berta, aplican un borrador de libro de códigos a veinte celdas **ficticias** de la variable «obligación laboral regular hacia un centro político», para polidades andinas sintéticas. Por ahora solo se admiten dos valores, presente (P) y ausente (A), y se cruzan sus respuestas:

| | Berta: P | Berta: A | Total Ana |
|---|---|---|---|
| **Ana: P** | 12 | 3 | 15 |
| **Ana: A** | 1 | 4 | 5 |
| **Total Berta** | 13 | 7 | 20 |

**Paso 1. Acuerdo observado.** Coinciden en 12 celdas presentes y 4 ausentes:

$$
p_o=\frac{12+4}{20}=0{,}80.
$$

Un 80 % suena satisfactorio.

**Paso 2. Acuerdo esperado por azar.** Ana dice P en 15 de 20 celdas (0,75) y Berta en 13 de 20 (0,65). Entonces

$$
p_e=0{,}75\cdot 0{,}65+0{,}25\cdot 0{,}35=0{,}4875+0{,}0875=0{,}575.
$$

Dos personas que respetaran esas frecuencias sin mirar los casos coincidirían en el 57,5 % de las celdas.

**Paso 3. Kappa.**

$$
\kappa=\frac{0{,}80-0{,}575}{1-0{,}575}=\frac{0{,}225}{0{,}425}\approx 0{,}53.
$$

De la distancia disponible entre el azar y el acuerdo perfecto, las codificadoras recorrieron algo más de la mitad. El mismo ejercicio que sonaba bien con $p_o$ se ve bastante menos sólido.

**Paso 4. Leer los cuatro desacuerdos.** Las tres celdas «Ana P, Berta A» corresponden, en este ejercicio ficticio, a sociedades con grandes obras de irrigación y sin documentos. Ana infiere obligación laboral a partir de las obras; Berta exige evidencia de un destinatario central. La celda inversa corresponde a una movilización militar repetida. Los desacuerdos no están dispersos: tres de cuatro tienen la misma causa. El problema es el libro, que no dice si la arquitectura monumental basta.

**Paso 5. Reparar la regla y recodificar.** Se añade: «La existencia de obras de gran tamaño, por sí sola, se codifica desconocido. Puede codificarse presencia inferida si hay además evidencia de administración supralocal, que debe citarse». Aplicada la regla, las tres celdas salen de la comparación binaria y pasan a desconocido por acuerdo de ambas. Sobre las 17 celdas restantes la tabla queda 12, 0, 1, 4, con $p_o=16/17\approx 0{,}941$. Los marginales son 12 presentes para Ana y 13 para Berta, de modo que

$$
p_e=\frac{12}{17}\cdot\frac{13}{17}+\frac{5}{17}\cdot\frac{4}{17}=\frac{176}{289}\approx 0{,}609,
\qquad
\kappa\approx\frac{0{,}941-0{,}609}{1-0{,}609}\approx 0{,}85.
$$

**Paso 6. Interpretar con prudencia.** La kappa subió de 0,53 a 0,85, pero parte de la mejora se compró retirando los casos difíciles. El informe debe decir ambas cosas: la regla nueva es más fiable *y* la variable tiene ahora un 15 % de celdas desconocidas, concentradas en sociedades sin documentos. Además, como la regla se ajustó mirando estas veinte celdas, la cifra de 0,85 es optimista; hay que volver a medir sobre una muestra nueva.

## 💻 Práctica en código

El programa hace dos cosas que todo proyecto de codificación debería automatizar desde el primer día. Primero valida registros contra reglas estructurales: el valor pertenece al vocabulario, las fechas están en orden, una inferencia tiene justificación y un desacuerdo tiene al menos dos fuentes. Después calcula la kappa de Cohen sobre las veinte celdas del ejemplo, antes y después de reparar la regla. Los registros son ficticios.

```python
from collections import Counter

VALORES = {"presente", "ausente", "presente_inferido",
           "ausente_inferido", "desconocido", "desacuerdo"}

def validar(r):
    e = []
    if r["valor"] not in VALORES:
        e.append(f"valor fuera de vocabulario: {r['valor']!r}")
    if r["desde"] > r["hasta"]:
        e.append("fecha inicial posterior a la final")
    if r["valor"].endswith("_inferido") and not r["justificacion"]:
        e.append("inferencia sin justificacion")
    if r["valor"] == "desacuerdo" and len(r["fuentes"]) < 2:
        e.append("desacuerdo con menos de dos fuentes")
    if r["valor"] in {"presente", "ausente"} and not r["fuentes"]:
        e.append("valor afirmativo sin fuente")
    return e

registros = [
    dict(id="r1", desde=1450, hasta=1532, valor="presente", justificacion="", fuentes=["f1"]),
    dict(id="r2", desde=1100, hasta=1200, valor="ausente_inferido", justificacion="", fuentes=[]),
    dict(id="r3", desde=1575, hasta=1530, valor="presente", justificacion="", fuentes=["f2"]),
    dict(id="r4", desde=1300, hasta=1400, valor="desacuerdo", justificacion="", fuentes=["f3"]),
    dict(id="r5", desde=1000, hasta=1100, valor="no", justificacion="", fuentes=[]),
    dict(id="r6", desde=900, hasta=1000, valor="desconocido", justificacion="", fuentes=[]),
]
for r in registros:
    print(r["id"], validar(r) or "ok")

def kappa(pares):
    n = len(pares)
    po = sum(a == b for a, b in pares) / n
    m1 = Counter(a for a, _ in pares)
    m2 = Counter(b for _, b in pares)
    pe = sum(m1[k] * m2[k] for k in set(m1) | set(m2)) / n**2
    k = (po - pe) / (1 - pe) if pe < 1 else float("nan")
    return po, pe, k

antes = [("P", "P")] * 12 + [("P", "A")] * 3 + [("A", "P")] + [("A", "A")] * 4
despues = [("P", "P")] * 12 + [("?", "?")] * 3 + [("A", "P")] + [("A", "A")] * 4
sin_dudosos = [p for p in despues if "?" not in p]

for nombre, datos in [("borrador, 20 celdas", antes),
                      ("regla nueva, 17 celdas binarias", sin_dudosos),
                      ("regla nueva, 20 celdas, 3 valores", despues)]:
    po, pe, k = kappa(datos)
    print(f"{nombre:<34} po={po:.3f}  pe={pe:.3f}  kappa={k:.2f}")
```

El validador deja pasar `r1` y `r6`, y detiene los otros cuatro por razones distintas. Observa que `r6`, un desconocido sin fuentes, es un registro válido: no saber es un estado legítimo de la base. En cambio `r5`, con el valor `no`, es inválido aunque cualquier persona entendería qué quiso decir; si se acepta, en seis meses la columna tendrá `no`, `No`, `0` y `ausente`.

Las tres últimas líneas muestran algo que el ejemplo trabajado dejó implícito. Sobre las 17 celdas binarias se recupera la kappa de alrededor de 0,85. Sobre las 20 celdas, tratando «desconocido» como tercera categoría en la que ambas codificadoras coinciden, la kappa también es alta. Ambas cifras son correctas y responden preguntas distintas: cuán bien distinguen presencia de ausencia cuando deciden, y cuán bien coinciden en la tarea completa, incluida la decisión de abstenerse. Un informe que escoja la más favorable sin decir cuál es comete una forma leve de sobreventa.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la codificación con libro de códigos explícito y doble codificación mejora la comparabilidad y hace auditables decisiones que de otro modo quedarían ocultas. Es un resultado acumulado del análisis de contenido y de la antropología comparada, no una promesa de Seshat en particular.

**Sostiene con firmeza** también que Seshat hizo posible una clase de contrastes longitudinales que antes apenas podía intentarse, y que la disponibilidad pública de datos y código permitió que terceros encontraran errores importantes. La existencia de la crítica de 2021 es, en parte, evidencia a favor de la infraestructura.

**Sostiene moderadamente** la fiabilidad de las variables sobre rasgos materialmente visibles y relativamente bien definidos, como la presencia de fortificaciones, de moneda acuñada o de ciertos tipos de infraestructura. La confianza disminuye conforme la variable requiere atribuir funciones (¿era este personaje un funcionario profesional?), normas o creencias.

**Es materia de debate** si el grado de revisión experta y la documentación de cada celda bastan para sostener inferencias causales finas, en particular sobre precedencia temporal. Los defensores argumentan que los errores de codificación, si no están correlacionados con la hipótesis, tienden a atenuar efectos más que a crearlos, y que el programa corrige y versiona sus datos. Los críticos responden que la premisa es justamente lo dudoso: la disponibilidad de evidencia está correlacionada con escritura, con Estado y con intensidad de investigación, que son a su vez predictores de interés. Ambas posiciones tienen fuerza, y la disputa se decide variable por variable.

**No sostiene** que un valor de la base sea un hecho histórico independiente de su definición, como muestra la «aparición» de impuestos en los Andes del caso de apertura. No sostiene que una kappa alta implique validez: dos codificadores pueden aplicar con perfecta consistencia una mala definición. Y no sostiene que el tamaño de la base compense errores sistemáticos. Si una regla trata mal a todas las sociedades sin escritura, añadir más sociedades sin escritura estrecha el intervalo de confianza alrededor de una respuesta equivocada.

## 🌎 Desde Chile y América Latina

Las categorías con que se construyen los cuestionarios comparativos tienen una historia, y esa historia es en buena medida euroasiática. Variables como «burocracia profesional», «sistema legal escrito» o «moneda» recorren con naturalidad la secuencia de Roma, China o Persia. Aplicadas a los Andes, tienden a devolver ausencias en un Estado que movilizaba trabajo a gran escala, mantenía caminos y depósitos a lo largo de miles de kilómetros y llevaba contabilidad en cuerdas. Un libro de códigos responsable separa la función (registrar obligaciones) de su implementación más familiar (escribirlas en un soporte plano), y codifica ambas.

Para Chile, el caso límite es el territorio mapuche entre los siglos XVI y XIX: una sociedad que sostuvo coordinación militar y negociación diplomática con un imperio durante generaciones sin una autoridad central permanente. ¿Cuál es «la polidad»? ¿El linaje, el rehue, el ayllarehue, los butalmapus que aparecen en los parlamentos? La elección de unidad decide de antemano el valor de casi todas las variables de escala y jerarquía. Codificarla como ausencia de Estado es correcto y pobre; codificarla como una polidad única es cómodo y falso. La salida práctica es codificar a más de una resolución y declarar que la capacidad de coordinación era variable y situacional.

Para un equipo latinoamericano que quiera contribuir a bases globales hay una oportunidad concreta. La literatura arqueológica y etnohistórica en castellano y portugués, incluidas tesis, informes de excavación y revistas regionales, está subrepresentada en las síntesis en inglés sobre las que suele apoyarse la codificación. Auditar veinte celdas andinas o del Cono Sur contra esa literatura es un trabajo de seminario factible, publicable y útil, siempre que se reporte también cuántas celdas resistieron la auditoría sin cambios.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en parejas): doble codificación ciega.** La pareja recibe o construye la definición de una variable: «existencia de almacenamiento de alimentos administrado por una autoridad supralocal». Fase 1, 25 minutos: escribir juntos una entrada de libro de códigos de no más de una página, con condición positiva, dos exclusiones y regla de evidencia. Fase 2, 50 minutos: cada persona codifica por separado las mismas doce combinaciones región-periodo, escogidas por el docente, usando solo la bibliografía asignada y anotando la página que sostiene cada valor. Fase 3, 30 minutos: construir la tabla cruzada, calcular $p_o$ y $\kappa$ y clasificar cada desacuerdo como error de lectura, ambigüedad del libro o conflicto real en la bibliografía. Fase 4, 15 minutos: redactar la versión 2 de la regla y un registro de cambios que diga qué celdas se verían afectadas. El entregable son los cuatro productos, con la versión 1 conservada.

**Ejercicio 1 (básico).** Asigna el código adecuado a cada situación: (a) tres cronistas y una excavación documentan depósitos estatales; (b) no se ha excavado ningún sitio del periodo en la región; (c) la región está intensamente prospectada, se conocen cientos de sitios y ninguno tiene estructuras compatibles con almacenamiento supralocal; (d) dos arqueólogos interpretan el mismo conjunto de recintos, uno como depósitos y otro como viviendas.

<details>
<summary>Solución</summary>

(a) Presente. (b) Desconocido: no hubo oportunidad de observar. (c) Ausente inferido, con justificación que mencione la intensidad de prospección y la visibilidad esperada de esas estructuras. (d) Desacuerdo, registrando ambas lecturas con sus referencias. La diferencia entre (b) y (c) es la más importante: en ambos casos no hay hallazgos.

</details>

**Ejercicio 2 (básico-intermedio).** Dos codificadores clasifican 50 celdas. Ambos dicen presente en 40, ambos dicen ausente en 2, el primero presente y el segundo ausente en 4, y el primero ausente y el segundo presente en 4. Calcula $p_o$, $p_e$ y $\kappa$.

<details>
<summary>Solución</summary>

$p_o=42/50=0{,}84$. Cada codificador dice presente en 44 celdas (0,88) y ausente en 6 (0,12), de modo que $p_e=0{,}88^2+0{,}12^2=0{,}7888$. Entonces $\kappa=(0{,}84-0{,}7888)/(1-0{,}7888)\approx 0{,}24$. Un acuerdo del 84 % convive con una kappa baja porque la categoría presente domina: los codificadores casi no logran coincidir sobre cuáles son los pocos casos ausentes.

</details>

**Ejercicio 3 (intermedio).** La variable «escritura presente» tiene $\kappa=0{,}97$. Un colega propone usarla como medida de capacidad estatal de registro. Evalúa fiabilidad y validez por separado y propone una alternativa.

<details>
<summary>Solución</summary>

La fiabilidad es excelente. La validez para el concepto propuesto es deficiente: habrá Estados con registro no escrito (el caso inca) y sociedades con escritura de uso restringido y sin administración fiscal. Una alternativa es codificar la función: «existencia de un sistema duradero para asignar y verificar obligaciones a unidades identificables», con una variable separada para el soporte. Probablemente la kappa bajará. Se habrá cambiado fiabilidad por validez, y conviene decirlo.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una base registra la población de una polidad como «entre 40.000 y 160.000». Un analista la convierte en 100.000 (punto medio) y toma logaritmo decimal para una regresión. Calcula qué valor daría la media geométrica y el rango en la escala logarítmica, y propone un tratamiento.

<details>
<summary>Solución</summary>

La media geométrica es $\sqrt{40.000\cdot 160.000}=80.000$, con logaritmo aproximado 4,90; el punto medio aritmético da exactamente 5,00. El rango en logaritmos va de 4,60 a 5,20. Para una variable que se analizará en escala logarítmica, el centro natural es la media geométrica, pero lo importante es no usar un solo punto: repetir el análisis con ambos extremos o muestrear dentro del intervalo y reportar la dispersión de los coeficientes.

</details>

**Ejercicio 5 (avanzado).** Redacta, en un máximo de 180 palabras, la subsección «Datos» de un artículo ficticio que usa una base codificada por terceros para estimar la relación entre obligación laboral central y red vial. Debe permitir que otra persona reconstruya tu panel.

<details>
<summary>Solución</summary>

Una respuesta adecuada incluye: nombre de la base, versión o fecha de descarga y suma de verificación del archivo; criterio de selección de polidades y número resultante; resolución temporal del panel y regla de asignación cuando dos polidades se solapan; tabla de recodificación que diga qué se hizo con cada uno de los seis valores; porcentaje de desconocidos por variable; tratamiento principal de los desconocidos y dos alternativas reportadas en el apéndice; ubicación del código. Si alguna de esas piezas falta, la prueba es simple: preguntar qué número cambiaría si dos lectores la completaran de modo distinto.

</details>

## ⚠️ Errores frecuentes

**Escribir la definición después de codificar.** Cuando la regla se redacta mirando los valores ya asignados, tiende a racionalizar lo hecho, y en el peor caso a favorecer la hipótesis. La versión fechada del libro debe preceder a la codificación principal.

**Colapsar seis estados en dos.** Convertir inferidos en observados y desconocidos en ausentes produce una tabla limpia y destruye la información por la que se pagó. Si el modelo exige binarios, la conversión se hace en el análisis, se documenta y se varía.

**Reportar solo el porcentaje de acuerdo.** Con categorías desbalanceadas, $p_o$ puede ser alto por aritmética. Acompáñalo siempre de la tabla cruzada y de un coeficiente corregido por azar.

**Confundir la fecha de la evidencia con la fecha del rasgo.** Un documento de 1571 que describe cómo se tributaba «en tiempo del Inga» no autoriza a codificar 1571 ni, sin más, 1450. La ventana de la celda es la del rasgo, y la justificación debe defenderla.

**Citar «Seshat» sin versión.** Una base viva cambia. Dos análisis que dicen usar Seshat pueden estar usando archivos distintos, y sin versión la discrepancia entre ellos es imposible de diagnosticar.

**Tratar polidades sucesivas como réplicas independientes.** Cinco ventanas de un mismo Estado comparten instituciones, fuentes y a menudo codificador. El número de filas sobrestima la información; [C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md) y [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) desarrollan por qué.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué los dos estudiantes del caso de apertura pueden discrepar compartiendo los hechos?
2. ¿Qué seis elementos componen una observación en una base de historia comparada?
3. Construye de memoria la fórmula de la kappa y explica qué representa su denominador.
4. Da un ejemplo de variable fiable e inválida y otro de variable válida y poco fiable.
5. ¿Qué diferencia hay entre una objeción dirigida a la base y una dirigida al análisis? ¿Por qué importa asignarla bien?
6. ¿En qué condición añadir más casos no mejora una conclusión basada en datos codificados?

El producto del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Entrada de libro de códigos | 30 % | Definición genérica | Condición, exclusiones y regla de evidencia | Anticipa el caso límite que luego apareció |
| Trazabilidad de celdas | 20 % | Valores sin fuente | Fuente y página por celda | Justificación de cada inferencia |
| Medición del acuerdo | 20 % | Solo porcentaje | Tabla, $p_o$ y $\kappa$ | Discute prevalencia y número de celdas |
| Diagnóstico de desacuerdos | 20 % | Los resuelve sin clasificar | Los clasifica en tres tipos | Vincula cada tipo con una reparación distinta |
| Versionado | 10 % | Sobrescribe la regla | Conserva ambas versiones | Lista las celdas afectadas por el cambio |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La unidad que se compara es una entidad política con fechas y espacio definidos.
> - Las reglas se escriben en un libro de códigos antes de codificar.
> - «No existía» y «no sabemos» son respuestas distintas.
> - Lo inferido no debe mezclarse en silencio con lo observado.
> - Que dos personas coincidan mucho no basta por sí solo para confiar en la codificación.
>
> **Si te quedas con una sola idea:** codificar es tomar decisiones, y esas decisiones tienen que quedar escritas para que otro pueda discutirlas.
>
> 💡 **Tip:** Seshat es el nombre de una base de datos histórica; no necesitas conocerla de antes. Concéntrate en el tipo de decisiones que exige.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Turchin, P., Brennan, R., Currie, T. E., et al. (2015). *Seshat: The Global History Databank*. Cliodynamics. — Presentación programática de la base. Leer primero la sección sobre estructura de los datos, preguntando qué es exactamente una observación.
- François, P., Manning, J. G., Whitehouse, H., et al. (2016). *A macroscope for global history. Seshat Global History Databank: a methodological overview*. Digital Humanities Quarterly. — Descripción del flujo de trabajo. Leer la parte sobre incertidumbre y desacuerdo.
- Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018). *Quantitative historical analysis uncovers a single dimension of complexity that structures global variation in human social organization*. Proceedings of the National Academy of Sciences. — Uso agregado más conocido de la base. Leer los métodos con la pregunta de qué decisiones ocurren después de la codificación.
- Slingerland, E., Monroe, M. W., Sullivan, B., et al. (2020). *Historians respond to Whitehouse et al. (2019)*. Journal of Cognitive Historiography. — Crítica historiográfica de la codificación. Leer preguntando qué objeciones se resolverían con mejor documentación y cuáles no.
- Beheim, B., Atkinson, Q. D., Bulbulia, J., et al. (2021). *Treatment of missing data determined conclusions regarding moralizing gods*. Nature. — Demostración de lo que ocurre al colapsar códigos de incertidumbre. Leer la distribución de valores desconocidos.
- Murdock, G. P., White, D. R. (1969). *Standard cross-cultural sample*. Ethnology. — Antecedente de la codificación comparada. Leer los criterios de selección de casos y preguntar qué problema intentan resolver.
- Cohen, J. (1960). *A coefficient of agreement for nominal scales*. Educational and Psychological Measurement. — Origen de la kappa. Artículo breve; reproducir a mano uno de sus cálculos.
- Krippendorff, K. (2004). *Content Analysis: An Introduction to Its Methodology*. Sage. — Tratamiento general de codificación y fiabilidad. Empezar por los capítulos sobre registro y fiabilidad.
- Adcock, R., Collier, D. (2001). *Measurement validity: a shared standard for qualitative and quantitative research*. American Political Science Review. — Marco para ir del concepto a la puntuación. Leer con la variable «impuestos» en la cabeza.
- Murra, J. V. (1980). *The Economic Organization of the Inka State*. JAI Press. — Base sustantiva sobre trabajo, tierras estatales y almacenamiento. Leer los capítulos sobre tributo en trabajo preguntando qué variables distinguirías.
- D'Altroy, T. N. (2015). *The Incas*. Wiley Blackwell. — Síntesis arqueológica e histórica. Leer el tratamiento de la economía imperial y anotar qué afirmaciones son inferencias desde restos materiales.
- Covey, R. A. (2006). *How the Incas Built Their Heartland: State Formation and the Innovation of Imperial Strategies in the Sacred Valley, Peru*. University of Michigan Press. — Formación estatal en el núcleo cuzqueño. Útil para practicar la frontera entre presencia inferida y desconocido.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C007 · Fuentes primarias y secundarias](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C009 · Paneles sociedad-tiempo →](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
