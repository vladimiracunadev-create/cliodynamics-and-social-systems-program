<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C088 · Aprendizaje automático para conflicto: validación y fuga de información](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C061 · Civilizaciones antiguas y surgimiento estatal →](../B11-historia-comparada-america-latina-y-chile/C061-civilizaciones-antiguas-y-surgimiento-estatal.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C089 · Modelos de lenguaje como asistentes de codificación histórica

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `EXPLORATORIA` — los modelos de lenguaje logran buen desempeño en varias tareas de anotación, pero su fiabilidad sobre fuentes históricas en castellano y sobre categorías cliodinámicas está poco evaluada y cambia con cada versión.

![Protocolo de codificación asistida dibujado como dos lecturas del mismo legajo: el modelo etiqueta todo, personas codifican a ciegas una muestra y la comparación mide el error](../../assets/diagramas/clases/C089.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De usar un modelo de lenguaje, como los de los chatbots, para clasificar miles de documentos históricos que a una persona le tomarían años. La clase no dice que sí ni que no: enseña cómo averiguar cuánto se equivoca, en qué se equivoca y qué hacer con eso.
>
> **Piénsalo así.** Es como contratar a un ayudante rapidísimo que nunca dice «no sé». Antes de entregarle veinte mil fichas, le pasas unas que ya revisaste tú, sin mostrarle tus respuestas, y miras no solo cuántas falla sino cuáles.
>
> **Al terminar vas a poder** decidir si usar un modelo de lenguaje en una tarea concreta de codificación, diseñar la comprobación contra personas y dejar registro de todo.
<!-- /intro -->

## 🏛️ Caso de apertura

En 2023 un artículo breve en *Proceedings of the National Academy of Sciences* llevaba por título una afirmación difícil de ignorar. Fabrizio Gilardi, Meysam Alizadeh y Maël Kubli compararon ChatGPT con trabajadores contratados en plataformas de microtareas para anotar tuits y noticias según categorías como relevancia, tema, postura y marco, y encontraron que el modelo superaba a esos trabajadores en la mayoría de las tareas, con un costo por anotación muy inferior (Gilardi, Alizadeh y Kubli, 2023). El patrón de comparación era la codificación de asistentes de investigación entrenados.

Para un proyecto como Seshat (Turchin et al., 2015), o para cualquier equipo que sueñe con codificar un archivo judicial completo, la implicación parece enorme. Antes de aceptarla conviene mirar con detalle qué se demostró. Los textos eran contemporáneos y en inglés, del tipo que abunda en los datos de entrenamiento de estos modelos. Las categorías eran propias del análisis de contenido político actual. Y «mejor que trabajadores de plataforma» es una vara distinta de «tan bueno como una paleógrafa que conoce el fondo documental».

Imaginemos ahora la tarea cercana. Se tiene la transcripción de una petición de 1789 en la que los indios de un pueblo solicitan rebaja de tributo alegando que «no hay más aguas que las que el hacendado nos quiere dejar». La categoría es «conflicto por recursos hídricos con un particular». Un modelo moderno probablemente acierta. Se le presenta después una petición en que la palabra *agua* aparece tres veces en una fórmula sobre el bautismo, otra en que el conflicto se narra sin nombrar el agua y una cuarta en que el escribano atribuye a los peticionarios una queja que la contraparte niega. Se le pide además el fragmento que justifica cada etiqueta, y en uno de los casos devuelve una frase perfectamente verosímil que no está en el documento.

El laboratorio de sociedad artificial de este bloque termina de armarse con esta pieza: un asistente que codifica los papeles que produce nuestro mundo simulado. La ventaja del laboratorio es que conocemos la verdad. En la práctica haremos que el asistente se equivoque de maneras controladas y aprenderemos a estimar lo correcto a pesar de ello.

## 🎯 Propósito

El resultado de Gilardi y sus coautores es real y es fácil de sobreinterpretar, porque fue obtenido con tuits y noticias contemporáneas, y tú probablemente quieres codificar otra cosa: si una polidad tenía burócratas asalariados en el siglo XIV o si veinte mil pleitos en castellano colonial eran por agua, por tierra o por tributo. Ahí «mercedes» y «remanentes» pueden querer decir agua, y «agua» puede aparecer en un pleito por la venta de una chacra.

Lo tentador es preguntar si el modelo es bueno. La pregunta útil es más modesta: **cuánto se equivoca en esta tarea, con estos documentos, y hacia qué lado**. Porque un instrumento que acierta nueve de cada diez veces puede invertir tu conclusión si falla más en un siglo que en otro, y puede hacerlo con respuestas perfectamente redactadas.

Por eso la última clase del bloque te enseña a tratarlo como tratarías a un ayudante muy rápido al que todavía no conoces. Le darás un manual, le exigirás el fragmento que sostiene cada etiqueta y el derecho a contestar «no se puede decidir», codificarás tú a ciegas una muestra aleatoria y usarás la diferencia entre ambas lecturas para corregir la estimación completa, con su intervalo. Aquí se juntan la trazabilidad de [C059](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md), la desconfianza de [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md) y el registro de [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md), que es lo que te permitirá defender el trabajo cuando ese modelo ya no exista.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Diseñar** una tarea de codificación asistida con manual, esquema de salida cerrado y opción de abstención.
2. **Verificar** mecánicamente que toda cita atribuida por el modelo a un documento existe en ese documento.
3. **Estimar** sensibilidad y especificidad del modelo contra una muestra codificada por personas, por estrato.
4. **Calcular** prevalencias corregidas por error de clasificación y con muestra de auditoría.
5. **Detectar** errores diferenciales que sesgan comparaciones entre periodos o grupos.
6. **Documentar** modelo, versión, instrucción, parámetros y salidas de manera auditable.
7. **Identificar** tareas para las que el uso es desaconsejable por razones epistémicas o éticas.

**Prerrequisitos:** Seshat y codificación histórica ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)), valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)), procesamiento de textos ([C059](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md)) y reproducibilidad ([C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md)). La separación entre entrenamiento y prueba de [C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) se da por conocida.

## 🧩 Conceptos clave

**Patrón de referencia.** Es la respuesta correcta contra la cual comparas al modelo, y la produces tú, no él. Se obtiene con etiquetas puestas por personas competentes, de manera independiente de lo que el modelo dijo, sobre una muestra cuyas probabilidades de selección se conocen, y con el acuerdo entre codificadores reportado. Pedir a una asistente que revise las etiquetas del modelo y marque las que le parezcan mal no sirve: la respuesta propuesta la ancla, y lo que sale no es un patrón independiente.

**Confabulación.** Es cuando el modelo escribe con aplomo algo que la fuente no dice o que no es cierto: un fragmento «citado» que no aparece en el documento, un dato que no estaba en lo que se le dio, una referencia bibliográfica que no existe. La literatura técnica suele llamarla alucinación. Hay que distinguirla del simple error de clasificación: una etiqueta discutible asignada a partir de un fragmento real puede ser grave, pero no es confabulación, porque el modelo leyó algo que sí estaba.

**Error diferencial.** Es el error que no se reparte parejo, sino que depende de una variable que importa en tu análisis: el periodo, la región, la lengua, el grupo social. Se detecta cuando la sensibilidad o la especificidad estimadas difieren entre esos estratos. Es el peligroso, porque puede fabricar tendencias. Un modelo que se equivoca el 15 % de las veces con igual frecuencia en todos los estratos atenúa las diferencias, pero no las inventa por sí solo.

**Abstención.** Es el derecho del sistema a decir «este documento no permite decidir». Para que funcione, el esquema de salida incluye un valor «no determinable» con reglas claras de uso, y esos casos se derivan a revisión humana y se cuentan. Convertirlos después en «ausente» reproduce el error de recodificación a cero estudiado en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md): lo que el documento no permite saber pasa a contarse como un dato.

**Contaminación.** Ocurre cuando el modelo ya vio la respuesta durante su entrenamiento: el documento, su codificación publicada o la historiografía que la contiene eran públicos antes del corte de sus datos de entrenamiento. Entonces un buen resultado puede ser memoria y no lectura. Una transcripción inédita hecha este año por el propio equipo, de un expediente no descrito en línea, es un caso de prueba razonablemente limpio.

**Muestra de auditoría.** Es un subconjunto de documentos elegido al azar que una persona codifica, para medir cuánto se equivocó el modelo y corregir las estimaciones. Su regla de muestreo se fija antes de ver dónde acierta el modelo y sus probabilidades de inclusión se conocen. Revisar solo los casos en que el modelo declaró poca confianza no sirve, porque deja sin medir el error de los casos en que se equivocó con aplomo.

## 📖 Desarrollo

### Qué es el instrumento

Un modelo de lenguaje es un sistema entrenado para estimar la continuación probable de una secuencia de texto a partir de cantidades muy grandes de texto, y ajustado después para seguir instrucciones. Esa descripción, seca, explica sus virtudes y sus defectos. Explica por qué puede parafrasear, traducir un castellano notarial o reconocer que «se alzaron con el ganado» habla de un robo. Y explica por qué puede producir con la misma fluidez una frase verdadera y una falsa: la verosimilitud textual es lo que optimiza, y la correspondencia con un documento concreto es una propiedad que hay que imponerle desde fuera.

La crítica de Emily Bender, Timnit Gebru y coautoras insistió tempranamente en ese punto, junto con otros dos: que los corpus de entrenamiento sobrerrepresentan ciertas lenguas y puntos de vista, y que su tamaño hace muy difícil documentar qué contienen (Bender et al., 2021). La literatura técnica sobre alucinación ha catalogado después las formas en que la generación se desvía de la fuente o de los hechos, distinguiendo contenido que contradice la entrada de contenido que no puede verificarse con ella (Ji et al., 2023).

Para el trabajo histórico hay un corolario inmediato sobre bibliografía. Cuando William Walters y Esther Wilder pidieron a versiones de ChatGPT revisiones breves de literatura y examinaron las referencias resultantes, una proporción importante de las citas era fabricada, y muchas de las reales contenían errores sustantivos (Walters y Wilder, 2023). Las tasas cambian con los modelos y con el acceso a búsqueda. La regla no cambia: ninguna referencia sugerida por un modelo se usa sin comprobar que existe y que dice lo que se le atribuye.

### Qué tareas tienen sentido

Conviene ordenar los usos según cuán verificable es su salida.

En el extremo favorable está la **localización**: encontrar en mil expedientes aquellos que podrían mencionar arriendo de aguas, para que los lea una persona. Los falsos positivos cuestan tiempo de lectura y los falsos negativos se estiman leyendo una muestra de lo descartado.

A continuación está la **extracción con fragmento**: fecha, lugar, nombres, montos, acompañados de la cita textual que los respalda. Es verificable en parte de manera mecánica, porque se puede comprobar que la cita existe.

Después viene la **clasificación con manual**: asignar una de pocas categorías definidas. Es útil y requiere estimación de error por estrato. La revisión de Caleb Ziems y coautores sobre modelos de lenguaje en ciencias sociales computacionales encuentra que en muchas tareas de clasificación alcanzan un acuerdo razonable con anotadores humanos sin superar a los mejores modelos ajustados, con variación grande entre tareas, y recomienda usarlos en colaboración con personas (Ziems et al., 2024).

En el extremo desfavorable está la **síntesis inferencial**: preguntar al modelo si en el reino X del siglo IX existía meritocracia burocrática. Aquí no hay documento contra el cual verificar, la respuesta mezcla historiografías de calidad desigual y la contaminación es máxima. Como punto de partida para buscar bibliografía puede servir. Como valor de una celda en una base de datos, no.

### Un protocolo en siete pasos

El protocolo que proponemos para el laboratorio del bloque es deliberadamente austero.

Uno: escribir el manual de codificación y probarlo con dos personas antes de tocar ningún modelo. Dos: apartar una muestra de desarrollo, sobre la que se ajustará la instrucción, y sellar una muestra de evaluación que no se mirará hasta congelarla. Tres: definir un esquema de salida cerrado, con la etiqueta, el fragmento literal de apoyo y la opción de abstención. Cuatro: validar mecánicamente cada salida: que el formato sea correcto, que la etiqueta pertenezca al conjunto permitido y que el fragmento sea subcadena del documento tras una normalización declarada. Cinco: estimar sensibilidad y especificidad sobre la muestra sellada, por estrato. Seis: estimar la cantidad de interés combinando etiquetas automáticas y muestra de auditoría. Siete: archivar documentos de entrada o sus identificadores, instrucción exacta, nombre y versión del modelo, fecha, parámetros y salidas íntegras.

```mermaid
flowchart TD
    A[Manual probado con dos codificadores] --> B[Separar desarrollo y evaluación sellada]
    B --> C[Ajustar instrucción solo en desarrollo]
    C --> D[Congelar modelo, versión e instrucción]
    D --> E[Codificar: etiqueta, fragmento o abstención]
    E --> F{El fragmento existe en el documento}
    F -->|No| G[Rechazar salida y enviar a revisión]
    F -->|Sí| H{Abstención}
    H -->|Sí| G
    H -->|No| I[Etiqueta provisional]
    I --> J[Muestra aleatoria de auditoría humana]
    G --> J
    J --> K[Error por estrato]
    K --> L[Estimador corregido con intervalo]
    L --> M[Archivo auditable de entradas, salidas y decisiones]
```

El paso cuatro merece énfasis porque es barato y elimina una clase entera de daño. Comprobar que una cita existe toma microsegundos. No garantiza que la cita respalde la etiqueta, pero impide que una frase inventada llegue a una nota al pie firmada por ti.

### Inferencia con etiquetas imperfectas

Supongamos que se quiere estimar qué proporción de pleitos involucra agua. Sea $\pi$ la proporción verdadera, $Se$ la sensibilidad del modelo (probabilidad de etiquetar agua cuando lo es) y $Sp$ su especificidad (probabilidad de no etiquetarla cuando no lo es). La proporción observada es

$$
q=Se\cdot\pi+(1-Sp)(1-\pi),
$$

y despejando se obtiene

$$
\hat\pi=\frac{q+Sp-1}{Se+Sp-1}.
$$

Es el estimador de Walter Rogan y Beth Gladen, propuesto en epidemiología para corregir prevalencias medidas con pruebas diagnósticas imperfectas (Rogan y Gladen, 1978). El problema de un codificador automático es formalmente el mismo que el de un test de tamizaje.

Cuando se dispone de una muestra aleatoria codificada por personas, hay una alternativa todavía más directa. Se calcula la proporción según el modelo en todo el corpus, $\bar f$, y se le suma el error medio observado en la muestra de auditoría de tamaño $n$:

$$
\hat\pi_{corr}=\bar f+\frac1n\sum_{i=1}^{n}(y_i-f_i),
$$

donde $y_i$ es la etiqueta humana y $f_i$ la del modelo para el documento $i$ de la muestra. El segundo término es una estimación del sesgo. La idea ha sido desarrollada con garantías generales bajo el nombre de inferencia potenciada por predicciones (Angelopoulos et al., 2023) y, para aplicaciones en ciencias sociales con etiquetas de modelos de lenguaje, como aprendizaje supervisado basado en diseño, que muestra además cuán mal pueden portarse los intervalos ingenuos aun con etiquetas de alta exactitud (Egami et al., 2023). La propiedad central es que la validez descansa en el muestreo aleatorio de la auditoría, que controla el investigador, y no en que el modelo sea bueno. Un modelo bueno solo hace el intervalo más estrecho.

### Error diferencial, contaminación y deriva

Tres problemas requieren atención específica en historia.

El **error diferencial** es el más peligroso. Si el modelo reconoce conflictos por agua con sensibilidad 0,95 en transcripciones de 1900 y 0,60 en textos de 1700, con ortografía antigua y fórmulas jurídicas, la serie mostrará un aumento secular del conflicto hídrico fabricado por el instrumento. La corrección debe hacerse por estrato, lo que exige muestras de auditoría en cada uno.

La **contaminación** invalida evaluaciones que parecen excelentes. Si se prueba al modelo pidiéndole que codifique variables de polidades famosas cuya codificación está publicada, puede acertar por haber leído la respuesta o la enciclopedia. El desempeño relevante es sobre material que no pudo ver.

La **deriva** es el cambio del instrumento sin que tú lo decidas. Los servicios comerciales actualizan y retiran modelos. Una serie codificada mitad con una versión y mitad con otra puede tener un quiebre artificial en la frontera. La práctica mínima es codificar todo el corpus con una misma versión, o recodificar una muestra puente con ambas y estimar la diferencia. Cuando es posible, los modelos con pesos descargables y versión fija simplifican la auditoría.

### Frontera y límites éticos

La frontera técnica incluye modelos que leen directamente imágenes de manuscritos, asistentes que proponen consultas sobre bases documentales y sistemas de varios pasos que buscan, extraen y concilian fuentes. Cada paso añadido es un lugar más donde medir error. La regla de [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) se mantiene: las salidas de un componente no determinista se tratan como datos crudos, se guardan y todo lo posterior se hace reproducible.

Los límites éticos no son un apéndice. Enviar a un servicio externo transcripciones con nombres de víctimas de represión, expedientes de menores o materiales sobre los que una comunidad indígena ejerce autoridad puede vulnerar condiciones de archivo, leyes de datos personales y principios de soberanía de datos, aunque la finalidad sea académica. Antes de la primera llamada hay que saber dónde se procesan los datos, si se retienen y quién autorizó ese uso. Y hay una cuestión de crédito y de oficio: la codificación histórica ha formado a generaciones de investigadores en el contacto con las fuentes. Un laboratorio que sustituye toda esa lectura por revisión de salidas puede quedarse, en diez años, sin nadie capaz de construir el patrón de referencia.

## 🧮 Ejemplo trabajado

![Pleitos por agua en un corregimiento ficticio: el modelo dice 20 % en los dos siglos y, corregido su error en cada uno, la serie cae de 30 % a 12 %](../../assets/diagramas/clases/C089-ejemplo.svg)

Un equipo **ficticio** quiere saber si la proporción de pleitos rurales motivados por agua cambió entre el siglo XVIII y el XIX en un corregimiento imaginario. Tiene 4.000 expedientes transcritos de cada siglo y los codifica con un modelo de lenguaje. Todas las cifras son didácticas.

**Paso 1. El resultado ingenuo.** El modelo etiqueta como conflicto por agua 800 expedientes del XVIII y 800 del XIX. Proporción observada en ambos: $q=0{,}20$. Titular provisional: ningún cambio en dos siglos.

**Paso 2. La auditoría por estrato.** Antes de escribir nada, dos historiadoras codifican a ciegas una muestra aleatoria estratificada. Con ella se estima, para el XVIII, sensibilidad 0,60 y especificidad 0,97; para el XIX, sensibilidad 0,95 y especificidad 0,90. Las razones son comprensibles: en el XVIII el agua aparece bajo términos como *mercedes*, *datas* o *remanentes*, que el modelo no siempre asocia con ella; en el XIX abunda la palabra *agua* en pleitos cuyo objeto real es la venta de un predio.

**Paso 3. Corregir el siglo XVIII.**

$$
\hat\pi_{18}=\frac{q+Sp-1}{Se+Sp-1}=\frac{0{,}20+0{,}97-1}{0{,}60+0{,}97-1}=\frac{0{,}17}{0{,}57}\approx 0{,}298.
$$

**Paso 4. Corregir el siglo XIX.**

$$
\hat\pi_{19}=\frac{0{,}20+0{,}90-1}{0{,}95+0{,}90-1}=\frac{0{,}10}{0{,}85}\approx 0{,}118.
$$

**Paso 5. Comparar.** La serie que parecía plana corresponde, según la corrección, a una caída de alrededor de 30 % a alrededor de 12 %. Un error diferencial de clasificación había ocultado un cambio de 18 puntos.

**Paso 6. Preguntar por la incertidumbre.** Las sensibilidades se estimaron con muestras finitas. Supongamos que la sensibilidad del XVIII podría estar razonablemente entre 0,50 y 0,70, manteniendo la especificidad en 0,97. La proporción corregida iría de $0{,}17/0{,}47\approx 0{,}36$ a $0{,}17/0{,}67\approx 0{,}25$. Y la especificidad del XIX es todavía más influyente: con $Sp=0{,}87$, $\hat\pi_{19}=0{,}07/0{,}82\approx 0{,}085$; con $Sp=0{,}93$, $\hat\pi_{19}=0{,}13/0{,}88\approx 0{,}148$. Los intervalos resultantes, aproximadamente $[25\%;36\%]$ y $[9\%;15\%]$, no se solapan, de modo que la caída sobrevive a esta sensibilidad. Un análisis completo propagaría ambos parámetros a la vez, por ejemplo por remuestreo.

**Paso 7. Comprobar con el estimador de auditoría.** En la muestra aleatoria del XIX, de 300 expedientes, las historiadoras marcaron agua en 36 y el modelo en 63. El error medio es $(36-63)/300=-0{,}09$, y el estimador corregido es $0{,}20-0{,}09=0{,}11$, cercano al 0,118 obtenido por la otra vía. Que dos procedimientos coincidan aproximadamente es tranquilizador; no sustituye al intervalo.

**Paso 8. Redactar.** «Entre los expedientes conservados y transcritos, estimamos que la proporción de pleitos por agua cae de aproximadamente 30 % en el siglo XVIII a aproximadamente 12 % en el XIX, tras corregir por error de clasificación estimado por estrato. Las proporciones sin corregir son iguales entre siglos y no deben utilizarse». Queda pendiente, y debe decirse, si cambió la litigiosidad o cambió qué conflictos llegaban a este tribunal.

## 💻 Práctica en código

El programa construye el corpus sintético del ejemplo, con prevalencias verdaderas conocidas de 30 % y 12 %, y un codificador automático simulado cuya sensibilidad y especificidad difieren por siglo. No llama a ningún servicio externo: lo que interesa es la estadística posterior. Después toma una muestra de auditoría de 300 documentos por siglo y compara la estimación ingenua con la corregida, repitiendo el procedimiento mil veces para medir sesgo y cobertura del intervalo. Incluye además el verificador de fragmentos.

```python
import math, random, unicodedata

def normalizar(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return " ".join("".join(c for c in s if not unicodedata.combining(c)).split())

def fragmento_valido(fragmento, documento):
    f = normalizar(fragmento)
    return len(f) >= 12 and f in normalizar(documento)

doc = "Dicen que no hay más aguas que las que el hacendado nos quiere dejar."
assert fragmento_valido("no hay mas aguas que las que el hacendado", doc)
assert not fragmento_valido("el hacendado nos ha quitado la acequia", doc)

def corpus(rng, n, pi, se, sp):
    datos = []
    for _ in range(n):
        y = 1 if rng.random() < pi else 0
        f = 1 if rng.random() < (se if y else 1 - sp) else 0
        datos.append((y, f))
    return datos

def estimar(datos, rng, n_aud=300):
    N = len(datos)
    fbar = sum(f for _, f in datos) / N
    muestra = rng.sample(datos, n_aud)
    d = [y - f for y, f in muestra]
    md = sum(d) / n_aud
    var_d = sum((x - md) ** 2 for x in d) / (n_aud - 1)
    est = fbar + md
    ee = math.sqrt(var_d / n_aud + fbar * (1 - fbar) / N)
    return fbar, est, ee

rng = random.Random(89)
siglos = {"XVIII": (0.30, 0.60, 0.97), "XIX": (0.12, 0.95, 0.90)}
R = 1000
for nombre, (pi, se, sp) in siglos.items():
    ing = cor = cub_ing = cub_cor = 0.0
    for _ in range(R):
        datos = corpus(rng, 4000, pi, se, sp)
        fbar, est, ee = estimar(datos, rng)
        ing += fbar / R
        cor += est / R
        ee_ing = math.sqrt(fbar * (1 - fbar) / len(datos))
        cub_ing += (abs(fbar - pi) <= 1.96 * ee_ing) / R
        cub_cor += (abs(est - pi) <= 1.96 * ee) / R
    print(f"siglo {nombre:5s}  verdad {pi:5.3f} | ingenuo {ing:5.3f} "
          f"(cobertura {100*cub_ing:5.1f} %) | corregido {cor:5.3f} "
          f"(cobertura {100*cub_cor:5.1f} %)")
```

Las dos aserciones prueban el verificador de fragmentos con un caso positivo, que además exige tolerar un acento ausente, y con uno negativo: una frase verosímil que no está en el documento. En un proyecto real habría que añadir casos con cortes de línea, guiones de separación silábica y abreviaturas desarrolladas.

La tabla de salida es el argumento de la clase en dos líneas. La estimación ingenua da valores parecidos en ambos siglos, lejos de la verdad en los dos y en direcciones opuestas, y su intervalo convencional casi nunca contiene la prevalencia real: es preciso y equivocado. El estimador con auditoría se centra en la verdad en ambos casos y su intervalo la contiene con una frecuencia cercana al 95 % nominal, a cambio de ser más ancho.

Prueba tres variantes. Reduce la auditoría a 60 documentos y observa el ancho y la cobertura. Sustituye la muestra aleatoria por una que tome solo documentos etiquetados como positivos por el modelo y comprueba que la corrección se destruye. E iguala sensibilidad y especificidad entre siglos para ver qué parte del problema era el carácter diferencial del error.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas firmes. Los modelos de lenguaje pueden producir citas, fragmentos y referencias inexistentes con apariencia perfectamente correcta, y por eso la verificación externa es obligatoria. Y es un resultado estadístico que ignorar el error de clasificación sesga prevalencias y comparaciones, mientras que una muestra de auditoría aleatoria permite corregirlas.

Con apoyo algo menor, en clasificación de texto contemporáneo con categorías bien definidas, sobre todo en inglés, estos modelos alcanzan desempeños útiles y a veces superiores a los de anotadores no especializados. Varios estudios independientes apuntan en esa dirección, con heterogeneidad considerable entre tareas.

Sobre la codificación histórica propiamente tal, en cambio, la evidencia es exploratoria. Hay experiencias prometedoras con manuscritos transcritos de ortografía antigua, con lenguas indígenas, con categorías institucionales de larga duración y con juicios que exigen conocer el género documental, pero faltan evaluaciones amplias con material no contaminado y con error reportado por estrato.

Lo que se discute es cuánto sustituir y cuánto asistir. Una posición sostiene que, con corrección estadística, la sustitución masiva es legítima y democratiza investigaciones antes reservadas a equipos ricos. Otra responde que codificar es también descubrir: quien lee encuentra la categoría que faltaba en el manual, y esa función se pierde cuando solo se revisan salidas. También se discute la dependencia de proveedores privados para infraestructura científica.

Y hay cosas que nada de esto respalda: que la confianza que expresa un modelo sea una probabilidad calibrada, que la coherencia de sus explicaciones pruebe que leyó correctamente, que un buen resultado con una versión valga para la siguiente, o que una síntesis generada sobre una sociedad del pasado pueda ocupar el lugar de una fuente o de un especialista en una base de datos.

## 🌎 Desde Chile y América Latina

Para archivos latinoamericanos la oportunidad es grande y las condiciones son particulares. Hay fondos judiciales, notariales, parroquiales y de intendencias con millones de folios, buena parte sin descripción a nivel de documento. Usar modelos de lenguaje para la tarea de localización, es decir, para producir índices provisionales que orienten la lectura humana, puede cambiar lo que un tesista es capaz de abordar en dos años.

Las dificultades se concentran donde menos conviene. El castellano colonial y decimonónico de Chile tiene vocabulario jurídico, agrario y minero poco frecuente en los corpus de entrenamiento: *censo* puede ser un gravamen sobre la tierra y no un recuento de población, *merced* puede ser una concesión de agua, *faena* y *enganche* tienen sentidos laborales específicos. Un modelo que resuelva esas palabras por su acepción moderna mayoritaria producirá errores diferenciales correlacionados con la antigüedad, que es la variable temporal de casi cualquier estudio.

La segunda dificultad es el punto de vista. En fuentes sobre el pueblo mapuche, las categorías «malón», «robo», «parlamento» o «pacificación» llegan cargadas por quien escribió. Un modelo entrenado en gran medida con textos que reproducen la historiografía republicana puede codificar como delito lo que otras fuentes describen como represalia o como cobro. El manual debe separar la categoría empleada por la fuente de la categoría analítica del proyecto, y la evaluación debe incluir a lectores que conozcan la historiografía mapuche.

La tercera es jurídica y de gobernanza. Chile ha regulado el tratamiento de datos personales desde la Ley 19.628, reformada de manera sustancial en 2024, y muchos archivos imponen condiciones propias de reproducción. Los materiales de derechos humanos y los relativos a comunidades indígenas requieren autorizaciones que no se suplen con la disponibilidad técnica de una herramienta.

## 🛠️ Taller y ejercicios

**Taller: escribe el protocolo y después rómpelo.** Reúne veinte documentos históricos breves de dominio público y define una tarea de clasificación en tres categorías más abstención. Redacta el manual y codifica los veinte antes de ver ninguna respuesta del modelo, porque si la ves primero tu lectura quedará anclada. Luego pide las etiquetas a un modelo de lenguaje disponible, con fragmento de apoyo, registrando versión e instrucción exacta; verifica todos los fragmentos con la función de la práctica y calcula la matriz de confusión contra tu codificación. Para cerrar, fabrica dos documentos adversariales que lo hagan fallar por razones históricamente interesantes y coméntalos. El entregable es la sección de métodos, de dos páginas, con todos los campos del paso siete del protocolo. Si no tienes acceso a un modelo, haz su papel con un diccionario de términos y el resto no cambia. Si lo haces con otras personas, agrega una segunda codificación humana independiente y adjudiquen los desacuerdos.

**Ejercicio 1 (básico).** Un modelo tiene sensibilidad 0,80 y especificidad 0,95. Etiqueta como positivos el 23 % de 10.000 expedientes. Estima la prevalencia verdadera.

<details>
<summary>Solución</summary>

$\hat\pi=(0{,}23+0{,}95-1)/(0{,}80+0{,}95-1)=0{,}18/0{,}75=0{,}24$. Aquí la corrección es pequeña porque falsos positivos y falsos negativos casi se compensan en la proporción agregada. Los errores a nivel de documento siguen existiendo: se pierde uno de cada cinco positivos.

</details>

**Ejercicio 2 (básico-intermedio).** Clasifica por riesgo, de menor a mayor, estos usos: (a) pedir al modelo que diga si el Estado chileno de 1845 tenía alta capacidad fiscal; (b) pedirle que ordene 5.000 expedientes por probabilidad de mencionar minería para leerlos en ese orden; (c) pedirle que extraiga el monto de cada remate con la cita textual. Justifica.

<details>
<summary>Solución</summary>

El orden es (b), (c), (a). En (b) la decisión final la toma una persona que lee, y el costo del error es eficiencia de lectura, con la precaución de auditar el final de la lista. En (c) la salida es un dato, pero cada valor viene con un fragmento comprobable mecánicamente y revisable. En (a) no hay documento contra el cual verificar, el concepto es teórico y la respuesta puede venir de historiografía no identificada; no debe usarse como valor de una variable.

</details>

**Ejercicio 3 (intermedio).** En un corpus de 6.000 cartas, el modelo marca 1.500 como peticiones. En una muestra aleatoria de 200 cartas, el modelo marcó 48 y las codificadoras humanas, 58. Calcula el estimador con auditoría de la proporción de peticiones.

<details>
<summary>Solución</summary>

La proporción del modelo en el corpus es $1500/6000=0{,}25$. El error medio en la muestra es $(58-48)/200=0{,}05$. El estimador corregido es $0{,}30$. Nótese que solo se necesita la diferencia entre totales para el estimador puntual, pero para el error estándar hace falta la tabla documento por documento, porque depende de cuántos desacuerdos hubo en cada dirección.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un equipo valida un modelo pidiéndole que codifique la presencia de moneda acuñada en 40 imperios famosos y obtiene 97 % de acuerdo con una base publicada. Concluye que puede codificar 400 polidades poco conocidas. Escribe la objeción y propón la evaluación correcta.

<details>
<summary>Solución</summary>

Hay contaminación probable: la información sobre imperios famosos, y quizá la propia base, estaba en el entrenamiento. Hay además selección: los casos de evaluación son los mejor documentados y los de aplicación, los peor documentados, de modo que el error será diferencial. Y la tarea no parte de un documento, por lo que no hay fragmento verificable. Una evaluación correcta entregaría al modelo pasajes concretos de publicaciones especializadas sobre una muestra aleatoria de las 400 polidades, con opción de abstención, y compararía con codificación humana independiente, reportando error por nivel de documentación.

</details>

**Ejercicio 5 (avanzado).** Demuestra que el estimador $\hat\pi_{corr}=\bar f+\frac1n\sum_{i\in S}(y_i-f_i)$ es insesgado para la proporción verdadera del corpus cuando $S$ es una muestra aleatoria simple de tamaño $n$, cualquiera sea la calidad del modelo. ¿Qué ocurre con su varianza si el modelo es perfecto?

<details>
<summary>Solución</summary>

El corpus está fijo, con $N$ documentos, etiquetas $y_i$ y $f_i$. Bajo muestreo aleatorio simple, la media muestral de cualquier cantidad definida sobre los documentos es insesgada para su media poblacional, de modo que

$$
E\left[\frac1n\sum_{i\in S}(y_i-f_i)\right]=\frac1N\sum_{i=1}^N(y_i-f_i)=\bar y-\bar f.
$$

Como $\bar f$ es constante respecto del muestreo, $E[\hat\pi_{corr}]=\bar f+\bar y-\bar f=\bar y$. No se usó ningún supuesto sobre $f$. Si el modelo es perfecto, $y_i-f_i=0$ para todo $i$ y la varianza debida al muestreo es cero. Si es pésimo, las diferencias varían mucho y el intervalo se ensancha: la calidad del modelo compra precisión, y el diseño compra validez.

</details>

## ⚠️ Errores frecuentes

**Evaluar mirando ejemplos.** Leer treinta salidas que parecen razonables no estima nada, porque es fácil que sean justo las más vistosas. Se necesita una muestra probabilística, codificación humana independiente y una matriz de confusión.

**Ajustar la instrucción sobre la muestra de evaluación.** Cada reformulación que haces después de ver errores en la muestra sellada la convierte, sin que lo anotes, en muestra de desarrollo, y ya no sirve para evaluar.

**Usar la tasa de error global.** Para comparar periodos o grupos hace falta el error dentro de cada uno. Una exactitud promedio alta es compatible con una tendencia enteramente fabricada por el instrumento.

**Aceptar fragmentos sin comprobarlos.** La comprobación de subcadena es trivial y detiene las confabulaciones más dañinas. No hay razón para omitirla.

**Convertir abstenciones en ceros.** «No determinable» es información sobre el documento y sobre el instrumento. Se reporta su frecuencia por estrato en lugar de esconderla en una categoría.

**No registrar la versión.** Un resultado obtenido con «un modelo de lenguaje» no puede auditarse ni repetirse. Nombre, versión, fecha, instrucción y salidas forman parte de los datos.

## ✅ Autoevaluación y rúbrica

Imagina que dentro de cinco años alguien te escribe: «no me creo tu serie de pleitos por agua, la hizo una máquina». Deberías poder contestarle. Comprueba con la clase cerrada y por escrito que tienes con qué.

1. ¿Por qué un modelo con 90 % de exactitud puede invertir la comparación entre dos siglos?
2. ¿Qué diferencia hay entre una confabulación y un error de clasificación, y qué control atiende a cada uno?
3. Escribe el estimador de Rogan y Gladen y explica cada término.
4. ¿De dónde obtiene su validez el estimador con muestra de auditoría?
5. Da un ejemplo de término histórico chileno cuya acepción moderna induciría error diferencial.
6. Enumera la información que archivarías para que otra persona pueda auditar una codificación asistida dentro de cinco años.

La sección de métodos del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Manual y patrón de referencia | 25 % | Sin codificación humana independiente | Dos codificadores y adjudicación | Acuerdo reportado y casos frontera documentados |
| Verificación mecánica | 15 % | Ausente | Fragmentos comprobados | Comprobación con pruebas propias de casos difíciles |
| Estimación del error | 30 % | Exactitud global | Sensibilidad y especificidad | Por estrato, con corrección e incertidumbre |
| Registro auditable | 20 % | Nombre comercial del modelo | Versión e instrucción | Versión, instrucción, parámetros, fecha y salidas íntegras |
| Límites y ética | 10 % | No se mencionan | Límites de la tarea | Incluye autorizaciones y usos descartados con razones |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El modelo es un instrumento de medición y hay que compararlo con codificación humana independiente.
> - Confabular es inventar algo con total soltura, como una cita que no está en el documento.
> - Un acierto promedio alto puede esconder que se equivoca mucho más en un siglo que en otro.
> - «No se puede determinar» es una respuesta válida y no debe convertirse en cero.
> - Versión del modelo, fecha e instrucciones forman parte de los datos.
>
> **Si te quedas con una sola idea:** no importa solo cuánto se equivoca el modelo, importa si se equivoca más justo donde estás comparando.
>
> 💡 **Tip:** Cuando te citen un porcentaje de exactitud, pide ese mismo número por periodo o por grupo.
>
> 💡 **Tip:** La comprobación más barata es la mejor: verifica que cada cita textual exista en el documento.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Gilardi, F., Alizadeh, M., Kubli, M. (2023). *ChatGPT outperforms crowd workers for text-annotation tasks*. Proceedings of the National Academy of Sciences. — El caso de apertura. Leer preguntando qué textos, qué lengua y qué patrón de comparación.
- Ziems, C., Held, W., Shaikh, O., et al. (2024). *Can large language models transform computational social science?* Computational Linguistics. — Evaluación amplia por tareas. Leer las recomendaciones sobre trabajo conjunto con anotadores humanos.
- Bender, E. M., Gebru, T., McMillan-Major, A., et al. (2021). *On the dangers of stochastic parrots: Can language models be too big?* Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency. — Crítica de datos, documentación y punto de vista. Leer la discusión sobre corpus de entrenamiento.
- Ji, Z., Lee, N., Frieske, R., et al. (2023). *Survey of hallucination in natural language generation*. ACM Computing Surveys. — Taxonomía de la confabulación. Basta con las secciones iniciales de definiciones.
- Walters, W. H., Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. — Evidencia sobre referencias inventadas. Leer antes de pedirle bibliografía a cualquier modelo.
- Rogan, W. J., Gladen, B. (1978). *Estimating prevalence from the results of a screening test*. American Journal of Epidemiology. — Origen de la corrección por sensibilidad y especificidad. Leer junto con el ejemplo trabajado.
- Angelopoulos, A. N., Bates, S., Fannjiang, C., et al. (2023). *Prediction-powered inference*. Science. — Marco general para combinar predicciones con una muestra etiquetada. Leer primero la intuición del corrector de sesgo.
- Egami, N., Hinck, M., Stewart, B. M., et al. (2023). *Using imperfect surrogates for downstream inference: Design-based supervised learning for social science applications of large language models*. Advances in Neural Information Processing Systems. — Aplicación directa a etiquetas de modelos de lenguaje. Leer la simulación sobre cobertura de intervalos ingenuos.
- Turchin, P., Brennan, R., Currie, T. E., et al. (2015). *Seshat: The Global History Databank*. Cliodynamics. — Modelo de codificación histórica con especialistas. Leer preguntando qué pasos admitirían asistencia automática y cuáles no.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C088 · Aprendizaje automático para conflicto: validación y fuga de información](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C061 · Civilizaciones antiguas y surgimiento estatal →](../B11-historia-comparada-america-latina-y-chile/C061-civilizaciones-antiguas-y-surgimiento-estatal.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
