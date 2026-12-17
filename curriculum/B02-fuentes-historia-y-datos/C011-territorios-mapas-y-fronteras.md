<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C010 · Valores faltantes y certeza](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C012 · ETL, calidad y licencias →](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C011 · Territorios, mapas y fronteras

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el problema de la unidad espacial modificable y la interpolación entre zonificaciones están bien establecidos; la delimitación de cualquier territorio histórico concreto sigue siendo una reconstrucción discutible.

![Mapa de la clase C011](../../assets/diagramas/clases/C011.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta que solemos saltarnos: cuando una cifra dice «tanta gente en tal lugar», ¿qué es ese lugar? En el pasado la autoridad podía ser sobre personas más que sobre un pedazo de tierra, y los límites cambiaban. La clase enseña a no meter esos datos a la fuerza en un mapa de hoy.
>
> **Piénsalo así.** Piensa en la clientela de un peluquero de barrio. Algunos clientes se cambiaron de ciudad y siguen yendo. Si dibujas «su territorio» con una línea en el mapa y divides clientes por cuadras, el resultado no significa mucho.
>
> **Al terminar vas a poder** definir la unidad espacial de un análisis histórico y comprobar cuánto cambia el resultado si la defines de otra manera.
<!-- /intro -->

## 🏛️ Caso de apertura

Un investigador quiere comparar la densidad de población de señoríos andinos con la de otras sociedades agropastoriles. Para los lupaqa dispone de la visita de Chucuito de 1567 (Diez de San Miguel, 1964). Toma la población que deduce de ella, con los cuidados de [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md), traza un polígono alrededor de los siete pueblos principales de la orilla occidental del Titicaca y divide. Obtiene una densidad y la mete en una tabla comparativa.

John Murra le habría hecho una objeción inmediata. Leyendo precisamente esa visita y otras, Murra argumentó que muchas sociedades andinas organizaban su economía mediante el control simultáneo de tierras en pisos ecológicos distintos y no contiguos: un núcleo en la sierra o el altiplano y «islas» de colonos permanentes en valles cálidos de la costa o en las tierras bajas orientales, donde obtenían maíz, ají, algodón, coca o madera. Llamó a ese patrón control vertical de un máximo de pisos ecológicos, y la imagen que quedó es la del archipiélago (Murra, 1975).

Si Murra tiene razón, el polígono del investigador comete dos errores de signo opuesto. Cuenta en el numerador a personas que dependían de la provincia y residían a gran distancia, fuera del polígono, con lo que infla la densidad del núcleo. Y deja fuera del denominador las tierras de las islas, que eran parte de la base productiva. Si se añaden esas tierras dibujando un polígono grande que una el altiplano con la costa, se comete el error inverso: se incorporan miles de kilómetros cuadrados intermedios que los lupaqa no controlaban, y la densidad se desploma. **No existe un polígono continuo que represente bien a una unidad discontinua.**

La situación cambia otra vez unos años después. El virrey Francisco de Toledo ordenó concentrar a la población indígena en pueblos de traza regular, las reducciones, en una operación de reasentamiento de enorme escala que Jeremy Mumford ha reconstruido (Mumford, 2012). Un mapa de asentamientos de 1590 puede mostrar pocos núcleos grandes donde uno de 1550 habría mostrado muchos pequeños. Quien infiera urbanización, o despoblamiento rural, comparando ambos, estará midiendo una política.

La pregunta «¿cuán densa era la provincia?» no tiene, por tanto, una respuesta que anteceda a la definición de provincia. Tiene varias respuestas, una por definición, y el trabajo consiste en escoger la que corresponde a la teoría que se quiere contrastar.

## 🎯 Propósito

Mira cuántas decisiones caben en un gesto que parece inocente: escribes «Chucuito», lo buscas en un mapa actual, tomas el polígono del distrito y divides la gente por los kilómetros cuadrados. En esos tres pasos decidiste qué era Chucuito, dónde terminaba y quién contaba como su gente, y no quedó anotado nada de eso.

Toda cifra de población o de tributo es una cifra *de algún lugar*, y este bloque ya te ha mostrado que las cifras vienen con historia. Esta clase le agrega a esa historia un mapa. Aprenderás a distinguir tres maneras de ser «un territorio»: algo con borde, como una comuna; algo que se define por a quién se le manda o se le cobra, viva donde viva; y algo que es una red de lugares conectados, como un camino con sus tambos. También aprenderás a pasar datos de una zonificación a otra cuando las líneas cambiaron, y a medir cuánto del resultado depende de por dónde pasó la línea.

Los Andes son un buen lugar para entrenarse. Los grupos prehispánicos no siempre ocupaban un territorio continuo, el Estado colonial reordenó físicamente a la población en pueblos nuevos, y después las repúblicas trazaron sus fronteras por encima de todo eso. Quien quiera reconstruir población y tributo tendrá que resolver, por ejemplo, dónde anotar a un pastor lupaqa que tributa en el altiplano y cultiva maíz a varios días de camino. Al terminar sabrás en qué fila va, por qué, y qué conclusiones cambiarían si la pusieras en otra.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** entre territorio por perímetro, territorio por red de lugares y jurisdicción sobre personas, con un ejemplo andino de cada uno.
2. **Explicar** el problema de la unidad espacial modificable en sus dos componentes: escala y zonificación.
3. **Calcular** una interpolación areal entre dos zonificaciones y enunciar el supuesto de densidad que requiere.
4. **Demostrar** en Python que una misma distribución de puntos puede producir correlaciones distintas según cómo se agrupe.
5. **Construir** un registro espacial con vigencia temporal, tipo de geometría, fuente y confianza.
6. **Criticar** un mapa histórico identificando qué decisiones de línea, color y omisión sostienen su mensaje.
7. **Planificar** un análisis de sensibilidad a la delimitación para una afirmación cuantitativa regional.

**Prerrequisitos:** fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)) y paneles sociedad-tiempo ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)). No se requiere experiencia con sistemas de información geográfica ni bibliotecas especializadas: los ejercicios se hacen a mano y con Python estándar.

## 🧩 Conceptos clave

**Territorio por perímetro.** Es la idea de territorio que traemos del colegio: un contorno cerrado y, adentro, todo lo que pertenece. La prueba es una pregunta con respuesta sí o no: «¿este punto está dentro?». Funciona para una comuna chilena de hoy, con su límite legal y sus fechas de vigencia. Falla con un señorío con colonias en valles lejanos: cualquier polígono que dibujes o deja afuera tierras propias o encierra tierras ajenas.

**Jurisdicción sobre personas.** Aquí la pertenencia no la decide dónde vives sino a quién obedeces o a quién le pagas. Un tributario matriculado como miembro de un ayllu del altiplano sigue siéndolo si trabaja en la costa. La regla de decisión es una adscripción personal, por origen, linaje o matrícula. Es muy distinta de un distrito censal moderno, que cuenta a la gente donde de hecho duerme: el mismo hombre queda en unidades diferentes según cuál de las dos reglas uses.

**Territorio por red.** A veces lo que define a una unidad no es una superficie sino un conjunto de lugares unidos entre sí: el camino inca con sus tambos, depósitos y centros administrativos. Se representa con puntos y líneas, y las distancias se miden recorriendo el camino, no en línea recta. Calcular el «tamaño» de ese dominio como el área que encierran sus puntos más lejanos ignora que el control era intenso a lo largo de los corredores y casi nulo entre ellos (Hyslop, 1984).

**Problema de la unidad espacial modificable (MAUP).** Es el nombre, en inglés *modifiable areal unit problem*, de un hecho incómodo: los resultados de una estadística cambian según cómo agrupes el espacio. Puedes repartir las mismas personas en cinco provincias de mil maneras, y cada reparto da densidades y correlaciones algo distintas. Ojo con lo que no cambia: el total de toda la región es el mismo con cualquier partición. El problema afecta a lo que calculas por unidad, como densidades, varianzas y coeficientes.

**Interpolación areal.** Es el procedimiento para traducir datos de un mapa viejo a un mapa nuevo cuando las líneas no coinciden. Si en 1575 había dos repartimientos y en 1690 hay dos corregimientos con otro límite, ¿cuánta de la gente de cada repartimiento antiguo cae en cada corregimiento nuevo? Respondes con una tabla de fracciones, y las fracciones de cada unidad antigua suman uno. Un truco de supervivencia: antes de creer el resultado, comprueba que el total de llegada es igual al de salida.

**Geometría con vigencia.** Es un dibujo (un punto, una línea, un polígono) que viene acompañado de cuatro datos: desde cuándo vale, hasta cuándo, de dónde lo sacaste y con cuánta seguridad. Sin esos campos, un archivo con los límites departamentales de hoy, aplicado a datos de 1600, es un anacronismo con aspecto de dato.

## 📖 Desarrollo

### Origen intelectual: el mapa como argumento

La historia de la cartografía produjo, a fines del siglo XX, una advertencia que conviene tener presente antes de abrir cualquier programa. J. B. Harley argumentó que los mapas deben leerse como textos retóricos producidos en relaciones de poder: deciden qué se nombra, qué se centra, qué se deja en blanco, y su apariencia técnica tiende a ocultar esas decisiones (Harley, 1989). Un espacio en blanco en un mapa colonial puede significar que no había nadie, que no se sabía quién había o que convenía que pareciera disponible.

James C. Scott llevó una idea emparentada al estudio del Estado: para gobernar, los Estados simplifican la realidad en formas legibles, como catastros, apellidos fijos o aldeas en cuadrícula, y luego actúan para que la realidad se parezca a la simplificación (Scott, 1998). Las reducciones toledanas son un caso casi de manual. Para el analista, la consecuencia es incómoda y útil a la vez: parte de la regularidad espacial que encontramos en los datos fue producida por el mismo aparato que generó los datos.

A esta línea crítica se sumó otra constructiva, la de los sistemas de información geográfica históricos, que desarrolló métodos para integrar fuentes, límites cambiantes e incertidumbre en bases espacio-temporales (Gregory y Ell, 2007). Ambas líneas son complementarias. La primera dice de qué desconfiar; la segunda, cómo trabajar igual.

### Mecanismo: cómo una línea cambia un resultado

El mecanismo estadístico central lo sistematizó Stan Openshaw con el nombre de problema de la unidad espacial modificable (Openshaw, 1984). Tiene dos componentes. El **efecto de escala** aparece al agregar unidades pequeñas en otras mayores: la variación interna se promedia y desaparece, las varianzas entre unidades suelen reducirse y las correlaciones entre variables agregadas suelen crecer en valor absoluto, aunque no está garantizado. El **efecto de zonificación** aparece al cambiar la forma de las unidades manteniendo su número: distintas maneras de partir el mismo espacio en cinco provincias dan resultados distintos.

Un ejemplo con pueblos ayuda a ver qué significa eso. Piensa en la pregunta «¿cayó más la población donde había más presión de mita?». Si se trabaja con repartimientos, algunos con mucha mita y caída fuerte contrastan con otros. Si se trabaja con cuatro grandes corregimientos, cada uno mezcla repartimientos obligados y exentos, y la asociación puede atenuarse. Si los límites de los corregimientos coinciden, por razones históricas, con la frontera entre puna y valle, la asociación puede amplificarse por una tercera variable. Los datos de base son los mismos en los tres análisis.

```mermaid
flowchart TD
    A["Personas y lugares en el pasado"] --> B{"Regla de pertenencia"}
    B -->|Residencia| C["Territorio por perímetro"]
    B -->|Adscripción| D["Jurisdicción sobre personas"]
    B -->|Vínculos| E["Territorio por red"]
    C --> F["Agregación en unidades"]
    D --> F
    E --> F
    F --> G{"Escala y zonificación"}
    G --> H["Densidades y tasas"]
    G --> I["Correlaciones y coeficientes"]
    H --> J["Conclusión regional"]
    I --> J
    J --> K["Sensibilidad: repetir con otras reglas y otros límites"]
    K --> B
```

La flecha que vuelve desde «Sensibilidad» hasta «Regla de pertenencia» es la parte metodológica del diagrama (*sensibilidad* quiere decir repetir el cálculo cambiando las decisiones para ver si el resultado resiste). Una conclusión regional se considera establecida cuando sobrevive a las reglas de pertenencia y a las particiones que un crítico razonable propondría.

### Los Andes: tres capas que no coinciden

Para el caso conductor conviene pensar en tres capas superpuestas. La primera es la **geografía productiva y étnica** prehispánica, con núcleos, islas y derechos compartidos, donde un mismo valle podía albergar colonos de varios señoríos. La segunda es la **geografía imperial inca**, articulada por una red de caminos, centros administrativos y depósitos que John Hyslop documentó sobre el terreno y que se entiende mejor como sistema de corredores que como mancha de color (Hyslop, 1984). La tercera es la **geografía fiscal colonial**: repartimientos, corregimientos, reducciones y, cruzándolas, el área sujeta a la mita de Potosí.

Esa última frontera ha tenido una segunda vida en la economía histórica. Melissa Dell utilizó el límite de la región obligada a enviar trabajadores a las minas como discontinuidad geográfica para estimar efectos de largo plazo de la mita sobre resultados de desarrollo (Dell, 2010). El diseño depende de que la línea esté bien situada, de que a ambos lados las condiciones previas fueran comparables y de que la línea no coincida con otras fronteras relevantes. Es un buen ejemplo de cómo una decisión cartográfica se vuelve un supuesto de identificación.

### Medición: interpolación areal y gacetas

Dos herramientas resuelven la mayor parte del trabajo cotidiano. La primera es la **gaceta histórica**: una tabla de lugares con identificador permanente, variantes del nombre, coordenadas con radio de incertidumbre, tipo de lugar y vigencia. Cuando una reducción junta a la gente de seis asentamientos, la gaceta contiene siete entradas y seis relaciones de traslado. No se renombra nada.

La segunda es la **interpolación areal**. Sea $y_i$ la cantidad en la unidad de origen $i$ y $w_{ij}$ la fracción de $i$ que se asigna a la unidad de destino $j$, con $\sum_j w_{ij}=1$. La estimación es

$$
\hat{y}_j=\sum_i w_{ij}\,y_i .
$$

Todo el contenido está en los pesos. Con ponderación por superficie, $w_{ij}$ es la fracción del área de $i$ que cae en $j$, lo que supone *densidad uniforme* dentro de $i$ (que la gente está repartida pareja sobre la superficie, como la mantequilla en el pan): un supuesto casi siempre falso en los Andes, donde la gente se concentra en valles y orillas. La alternativa es la ponderación dasimétrica (del griego «medir la densidad»), que usa información auxiliar, como suelo cultivable, altitud o ubicación de sitios, para repartir donde pudo haber gente. La fórmula conserva totales en ambos casos, y esa es su principal comprobación: si la suma de destino no iguala a la de origen, hay un error.

Para variables intensivas, como la proporción de forasteros, se interpolan por separado numerador y denominador y se divide al final. Interpolar la tasa directamente es incorrecto por la misma razón que lo era promediar tasas en [C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md).

### Variantes: distancia, red y vecindad

No toda pregunta espacial requiere polígonos. Si la teoría habla de capacidad de coerción, puede importar más el tiempo de marcha desde un centro que la pertenencia a una jurisdicción, y entonces la variable correcta es una distancia de recorrido que incorpore pendiente y caminos. Si habla de difusión de una epidemia o de una rebelión, importa quién está conectado con quién, y la representación natural es un grafo. Waldo Tobler resumió la intuición de fondo en una frase convertida en lema de la disciplina, según la cual lo cercano se parece más que lo lejano (Tobler, 1970). «Cercano», sin embargo, hay que definirlo: dos pueblos separados por veinte kilómetros y una cordillera pueden estar más lejos que dos separados por cien a lo largo de un valle.

Esa misma dependencia tiene una consecuencia inferencial. Si unidades vecinas se parecen, no son observaciones independientes, y los errores estándar que suponen independencia serán demasiado pequeños. Timothy Conley propuso estimadores que permiten correlación entre errores en función de la distancia (Conley, 1999). El desarrollo del tema corresponde a [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md); aquí basta con registrar coordenadas desde el principio, porque sin ellas esa corrección será imposible después.

### Frontera: cuándo empezó a haber fronteras lineales

La discusión más interesante es anterior a toda técnica. Jordan Branch ha argumentado que la concepción del Estado como territorio homogéneo delimitado por líneas es históricamente reciente en Europa y que se formó en interacción con la cartografía moderna, con un papel importante de las reclamaciones coloniales en América, donde se dividió sobre el mapa un espacio que no se conocía ni se controlaba (Branch, 2014). Si eso es así, una base de historia comparada que asigna a toda polidad de los últimos cinco mil años un polígono con superficie está proyectando hacia atrás una institución.

La respuesta práctica no puede ser renunciar a medir la escala espacial, que importa para casi todas las teorías de la complejidad. Puede ser medirla con más de una variable: superficie máxima reclamada, superficie con presencia administrativa regular, distancia máxima de recorrido desde el centro a un punto que tributa, número de nodos con guarnición. Cuando esas cuatro medidas cuentan historias distintas sobre la misma polidad, hemos aprendido algo sobre su forma de gobernar.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C011](../../assets/diagramas/clases/C011-ejemplo.svg)

Queremos comparar tributarios hacia 1575 y hacia 1690 en un área **ficticia**. En 1575 había dos repartimientos, Norte (N) y Sur (S). En 1690 la misma área está dividida en dos corregimientos, Valle (V) y Puna (P), cuyo límite corre en otra dirección.

Datos ficticios: N tenía 1.200 tributarios y S tenía 800. En 1690, V registra 700 y P registra 500.

**Paso 1. Comprobar el perímetro exterior.** La suma de origen es 2.000 y la de destino en 1690 es 1.200. Si el perímetro exterior es el mismo, el total cayó un 40 %. Esa afirmación no depende de ninguna interpolación, y es la primera que debe reportarse.

**Paso 2. Interpolar por superficie.** La superposición cartográfica ficticia dice que el 30 % del área de N y el 20 % del área de S corresponden a V. Con pesos por área:

$$
\hat{V}_{1575}=0{,}30\cdot 1.200+0{,}20\cdot 800=520,\qquad \hat{P}_{1575}=2.000-520=1.480.
$$

Comparando con 1690: Valle pasa de 520 a 700, **sube un 35 %**, y Puna pasa de 1.480 a 500, **cae un 66 %**.

**Paso 3. Interpolar con información auxiliar.** La ubicación de pueblos y andenes sugiere que la gente de N y de S vivía concentrada en la parte baja: el 60 % de los tributarios de N y el 50 % de los de S residían en lo que después sería V. Con pesos dasimétricos:

$$
\hat{V}_{1575}=0{,}60\cdot 1.200+0{,}50\cdot 800=1.120,\qquad \hat{P}_{1575}=880.
$$

Ahora Valle pasa de 1.120 a 700, **cae un 37,5 %**, y Puna pasa de 880 a 500, **cae un 43 %**.

**Paso 4. Comparar.** Con los mismos cuatro conteos, el supuesto de densidad uniforme cuenta una historia de divergencia dramática, con un valle en auge y una puna desplomada. El supuesto dasimétrico cuenta una historia de caída generalizada y bastante parecida. La «recuperación del valle» del paso 2 era un artefacto de repartir la gente en proporción a la tierra.

**Paso 5. Acotar.** Si solo se sabe que la fracción de N en V está entre 0,30 y 0,70 y la de S entre 0,20 y 0,60, el valor de 1575 para Valle va de $360+160=520$ a $840+480=1.320$. Su variación hasta 1690 queda entre $700/1.320-1\approx -47\,\%$ y $700/520-1\approx +35\,\%$. El signo del cambio en Valle no está identificado sin información auxiliar. El cambio total, $-40\,\%$, sí.

**Paso 6. Redactar.** «En el área de estudio, los tributarios registrados cayeron un 40 % entre 1575 y 1690. La distribución de esa caída entre valle y puna depende de cómo se reasigne la población de 1575 a los límites de 1690: con pesos basados en asentamientos ambas zonas caen en torno al 40 %; con pesos por superficie el valle aparece creciendo. Preferimos la primera asignación por las razones expuestas y reportamos ambas».

## 💻 Práctica en código

El programa hace visible el MAUP con un mundo sintético. Genera 400 localidades en una cuadrícula de 20 por 20, cada una con un índice de presión fiscal y una caída demográfica. Ambas variables comparten un gradiente suave de oeste a este (piensa en la altitud) y tienen mucho ruido local propio. Después calcula la correlación entre presión y caída con las localidades originales y con cinco agregaciones distintas.

```python
import random

rng = random.Random(11)
N = 20
loc = []
for x in range(N):
    for y in range(N):
        gradiente = x / (N - 1)
        presion = gradiente + rng.gauss(0, 0.8)
        caida = gradiente + rng.gauss(0, 0.8)
        loc.append((x, y, presion, caida))

def corr(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    cov = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    va = sum((p - ma) ** 2 for p in a)
    vb = sum((q - mb) ** 2 for q in b)
    return cov / (va * vb) ** 0.5

def agregar(zona):
    grupos = {}
    for x, y, p, c in loc:
        g = grupos.setdefault(zona(x, y), [0.0, 0.0, 0])
        g[0] += p
        g[1] += c
        g[2] += 1
    ps = [g[0] / g[2] for g in grupos.values()]
    cs = [g[1] / g[2] for g in grupos.values()]
    return len(grupos), corr(ps, cs)

particiones = [
    ("localidades",          lambda x, y: (x, y)),
    ("cuadros 2x2",          lambda x, y: (x // 2, y // 2)),
    ("cuadros 5x5",          lambda x, y: (x // 5, y // 5)),
    ("franjas norte-sur",    lambda x, y: x // 2),
    ("franjas este-oeste",   lambda x, y: y // 2),
    ("diagonales",           lambda x, y: (x + y) // 4),
]
print(f"{'particion':<20} {'unidades':>8} {'correlacion':>12}")
for nombre, zona in particiones:
    n, r = agregar(zona)
    print(f"{nombre:<20} {n:>8} {r:>12.2f}")
```

La primera fila muestra una correlación débil entre presión y caída a escala de localidad: el gradiente compartido explica una parte pequeña de la variación frente al ruido local. Al agregar en cuadros cada vez mayores, la correlación tiende a subir, porque el ruido se promedia y el gradiente permanece. Ese es el efecto de escala.

Las filas de franjas ilustran el efecto de zonificación. Ambas particiones tienen diez unidades del mismo tamaño. Las franjas orientadas de norte a sur conservan el gradiente entre unidades y producen una correlación alta; las orientadas de este a oeste lo promedian dentro de cada unidad y dejan solo ruido, con una correlación que puede tener cualquier signo. Nada causal cambió entre ambas filas. Y obsérvese que en este mundo la presión **no causa** la caída en ninguna escala: ambas dependen del gradiente. Una correlación provincial elevada habría sido un argumento persuasivo y falso a favor del efecto de la presión fiscal. Cambia la semilla varias veces y anota cuáles de estas regularidades se mantienen.

## ⚖️ Qué sostiene la evidencia y qué no

Que los resultados por unidad dependan de la escala y de la zonificación es una propiedad demostrable, no una opinión: la práctica de esta clase lo muestra con un mundo inventado. De la misma manera, está bien documentado que repartir población en proporción a la superficie produce errores grandes donde la gente vive apiñada, como en valles de montaña, oasis o costas de desierto.

Tampoco hay dudas de que el reasentamiento ordenado por Toledo transformó profundamente el patrón de asentamiento indígena. Por eso comparar un mapa de sitios de 1550 con otro de 1590 confunde una política con un fenómeno demográfico. Cuánto de lo reasentado perduró, y cuánta gente volvió a dispersarse, es algo que varió según la región.

Con más reservas se acepta el modelo del archipiélago vertical como descripción de varios grupos andinos, siendo los lupaqa el caso mejor conocido. Se ha revisado qué tan general es, desde cuándo existía en cada lugar y cuánto de esa organización fue creada o reorganizada bajo dominio inca. Es una buena hipótesis de trabajo; convertirla en supuesto universal para repartir población entre pisos ecológicos ya sería pasarse.

El gran debate actual es cuánto se puede concluir de las líneas históricas sobre los efectos de las instituciones. Quienes usan esos diseños argumentan que aprovechan una variación imposible de conseguir de otro modo y que parte de sus supuestos se puede poner a prueba con características previas. Quienes los critican responden que las fronteras casi nunca se trazaron al azar (siguieron ríos, alturas, diferencias anteriores), que los resultados pueden ser sensibles a detalles técnicos de la estimación y que la parecida suerte de lugares vecinos puede inflar la significación. No hay veredicto general: se resuelve, cuando se resuelve, frontera por frontera.

Por último, lo que esta evidencia no autoriza. No existe una delimitación «verdadera» que cierre el problema, pero no por eso todos los mapas son igual de arbitrarios: algunas líneas están respaldadas por amojonamientos, pleitos y descripciones que coinciden, y otras son reconstrucciones modernas dibujadas con aplomo. Para no tratarlas igual existe el campo `certeza`. Y un sistema de información geográfica no aporta precisión por sí mismo: unas coordenadas con seis decimales pueden estar a cincuenta kilómetros del lugar real.

## 🌎 Desde Chile y América Latina

La historia territorial chilena es un curso completo de geometría con vigencia. El «Chile» de 1810 en un panel nacional puede significar la jurisdicción reclamada, que era extensa y en buena parte nominal, o el territorio efectivamente gobernado, que en lo sustantivo iba del Norte Chico al Biobío, con Chiloé y Valdivia en situaciones particulares y un extenso territorio mapuche autónomo en medio. Durante el siglo XIX ese territorio cambió por colonización en Magallanes, por la ocupación de la Araucanía y por la incorporación de provincias antes peruanas y bolivianas tras la Guerra del Pacífico, con Tacna devuelta al Perú en 1929. Una serie de «población por kilómetro cuadrado de Chile» que no declare cuál de estas geometrías usa en cada año carece de interpretación.

El norte chileno ofrece además la continuación meridional del problema andino. Comunidades aymaras y atacameñas articularon históricamente recursos de puna, quebradas, oasis y costa, y sus circuitos cruzan hoy fronteras con Bolivia, Perú y Argentina. Agregar datos históricos por país moderno parte en tres o cuatro lo que para la pregunta demográfica puede ser una sola unidad.

A escala continental, el principio de *uti possidetis* convirtió con frecuencia límites administrativos coloniales, a menudo vagos, en fronteras entre repúblicas, y muchos pleitos del siglo XIX y XX versaron precisamente sobre por dónde pasaban. Para el analista esto recomienda dos prácticas: usar identificadores de lugar independientes del país actual y mantener la asignación nacional como una vista derivada; y, al cartografiar territorios indígenas pasados o presentes, considerar que un polígono publicado puede tener efectos jurídicos y políticos sobre comunidades vivas, asunto que se discute en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) y en [C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md).

## 🛠️ Taller y ejercicios

**Taller: una gaceta mínima.** Escoge un valle, una comuna o una provincia que conozcas y construye una gaceta histórica de diez lugares con dos fechas separadas por al menos cien años. Para cada lugar registra: identificador propio, variantes del nombre, coordenadas con radio de incertidumbre, tipo, unidad administrativa en cada fecha, fuente y certeza. Luego dibuja a mano dos mapas esquemáticos, uno por fecha, y un tercero «engañoso»: un mapa en el que todos los datos son correctos y la elección de límites o de unidades sugiere una conclusión falsa. Déjalo reposar un día y míralo como si lo hubiera hecho otra persona: escribe el truco que ves e indica qué campo de la gaceta habría permitido detectarlo. Si lo haces con otras personas, intercambien los terceros mapas y diagnostíquense. El entregable son la gaceta, los tres mapas y el diagnóstico.

**Ejercicio 1 (básico).** Clasifica cada unidad como territorio por perímetro, jurisdicción sobre personas o territorio por red: (a) el conjunto de tributarios matriculados como originarios de un ayllu, vivan donde vivan; (b) una comuna chilena actual; (c) la serie de tambos a lo largo de un tramo del camino inca y los pueblos obligados a abastecerlos.

<details>
<summary>Solución</summary>

(a) Jurisdicción sobre personas: la regla es la adscripción. (b) Territorio por perímetro, con límites legales y vigencia determinable. (c) Territorio por red, con una componente de jurisdicción: los nodos y el camino definen la unidad, y la obligación de abastecer añade una regla de adscripción. Que un caso combine dos tipos es habitual y debe registrarse.

</details>

**Ejercicio 2 (básico-intermedio).** Una unidad de origen con 900 tributarios se divide entre dos unidades de destino. El 75 % de su superficie cae en A y el 25 % en B, pero el 80 % de sus asentamientos conocidos está en B. Estima los tributarios de cada destino por ambos métodos y comprueba la conservación del total.

<details>
<summary>Solución</summary>

Por superficie: A recibe 675 y B recibe 225. Con pesos dasimétricos por asentamientos: A recibe 180 y B recibe 720. En ambos casos la suma es 900. Los dos métodos conservan el total y discrepan en un factor superior a tres para cada unidad, de modo que pasar la prueba de conservación es necesario y no dice nada sobre la corrección de los pesos.

</details>

**Ejercicio 3 (intermedio).** Cuatro localidades tienen (población, forasteros): (100, 50), (900, 90), (500, 100), (500, 200). Calcula la proporción de forasteros si se agrupan 1 con 2 y 3 con 4, y después si se agrupan 1 con 4 y 2 con 3. ¿Qué componente del MAUP ilustra?

<details>
<summary>Solución</summary>

Primera partición: $140/1.000=14\,\%$ y $300/1.000=30\,\%$, una razón de más de dos a uno entre provincias. Segunda partición: $250/600\approx 41{,}7\,\%$ y $190/1.400\approx 13{,}6\,\%$. El total regional es 22 % en ambas. El número de unidades no cambió y sí su composición: es el efecto de zonificación.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo ficticio encuentra que las localidades dentro de un antiguo límite fiscal son hoy más pobres. El límite coincide en el 70 % de su trazado con la cota de 3.800 metros. Escribe dos explicaciones rivales y un análisis que ayude a separarlas.

<details>
<summary>Solución</summary>

Primera: la institución fiscal tuvo efectos persistentes. Segunda: la altitud condiciona productividad agrícola, salud y conectividad, y produce la diferencia con o sin institución. Un análisis informativo restringe la comparación al 30 % del trazado donde el límite *no* coincide con la cota: si la brecha se mantiene, gana crédito la primera; si desaparece, la segunda. Complementos: comparar resultados anteriores a la institución, si existen, y correr la misma especificación sobre límites placebo trazados a lo largo de la cota en regiones sin la institución.

</details>

**Ejercicio 5 (avanzado).** Propón cuatro indicadores de «escala espacial» para una polidad premoderna, indica qué fuente requiere cada uno y construye un caso hipotético en el que dos polidades se ordenen de manera opuesta según el indicador.

<details>
<summary>Solución</summary>

Indicadores posibles: superficie máxima reclamada (tratados, inscripciones, crónicas); superficie con administración regular (registros fiscales, nombramientos); tiempo de marcha máximo desde el centro hasta un punto que tributa (itinerarios, red de caminos, registros fiscales); número de nodos con guarnición (arqueología, documentación militar). Caso: la polidad X reclama un millón de kilómetros cuadrados de estepa y recauda en tres oasis a quince días del centro; la polidad Y ocupa un valle largo de cien mil kilómetros cuadrados y recauda en cada pueblo hasta a cuarenta días de marcha. X es mayor por superficie reclamada e Y por superficie administrada y por alcance fiscal en tiempo. Una teoría sobre capacidad estatal debe decir cuál de las dos es «más grande» antes de mirar los datos.

</details>

## ⚠️ Errores frecuentes

**Usar polígonos actuales para datos antiguos.** Es cómodo, porque esos archivos están a un clic. Pero cada vez que superpones el distrito de hoy a una cifra de 1600 le estás atribuyendo superficies, vecinos y densidades que quizá nunca existieron. Toda geometría necesita fecha de vigencia.

**Geocodificar por nombre sin revisar.** Un buscador te devolverá el San Pedro más famoso. Un pueblo reducido, trasladado o abandonado quedará clavado en un homónimo actual, a veces a cientos de kilómetros. La coordenada se anota con un radio de incertidumbre y una fuente.

**Interpolar por superficie en geografías concentradas.** En una montaña, un desierto o un oasis, repartir gente en proporción a la tierra manda a la mitad de los habitantes a lugares donde no vive nadie. Si no tienes información auxiliar, reporta cotas.

**Buscar la partición que da significación.** Pruebas con cuadros de 2×2, de 5×5, con franjas, y te quedas con el agrupamiento donde la correlación sale linda. Esa partición no descubrió nada: la elegiste porque confirmaba. Define la principal antes y muestra todas las demás.

**Leer el blanco del mapa como vacío.** Que en una región no haya puntos ni nombres puede significar que nadie vivía, que nadie la controlaba, que a nadie le interesó o que nadie la investigó. Es un valor desconocido, con todo lo aprendido en [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md).

**Olvidar que las unidades vecinas no son independientes.** Cien distritos pegados unos a otros no hacen cien experimentos: se parecen porque están cerca. Si tu análisis va a calcular errores estándar, tienes que tener en cuenta esa dependencia desde el diseño.

## ✅ Autoevaluación y rúbrica

Cuando veas la próxima vez un mapa de calor con una cifra por región, ¿qué le preguntarías? Prueba si, con la clase cerrada, puedes responder esto:

1. ¿Por qué ningún polígono continuo representa bien a los lupaqa si se acepta el modelo de Murra?
2. Distingue el efecto de escala del efecto de zonificación con un ejemplo de cada uno.
3. Escribe la fórmula de la interpolación areal y enuncia el supuesto oculto en los pesos por superficie.
4. ¿Qué afirmaciones del ejemplo trabajado eran invariantes a la interpolación y cuáles no?
5. ¿Cómo puede una política de asentamiento falsear una serie de urbanización?
6. ¿Qué cuatro campos mínimos debe llevar una geometría histórica?

La gaceta y los mapas del taller se evalúan con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Identificación de lugares | 25 % | Solo nombres actuales | Identificadores y variantes | Registra traslados y homónimos |
| Vigencia y fuente | 25 % | Sin fechas | Vigencia y fuente por registro | Distingue fecha de la fuente y fecha de la situación descrita |
| Incertidumbre | 20 % | Coordenadas desnudas | Radio y certeza | Propaga la incertidumbre a una magnitud calculada |
| Mapa engañoso | 15 % | Contiene datos falsos | Datos correctos, límites sesgados | Explota escala o zonificación de forma difícil de detectar |
| Diagnóstico | 15 % | «El mapa está mal» | Nombra la decisión responsable | Propone la comprobación que lo habría evitado |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - No toda unidad histórica es un área con bordes: algunas se definen por las personas adscritas.
> - Los límites actuales no sirven sin más para datos antiguos.
> - Todo mapa histórico necesita fecha.
> - Buscar un lugar por su nombre puede mandarte a otro que se llama igual.
> - La misma información agrupada en zonas distintas puede dar resultados distintos.
>
> **Si te quedas con una sola idea:** un mapa es una decisión más, y puede cambiar tu resultado sin avisar.
>
> 💡 **Tip:** Lee la clase con un mapa de los Andes abierto al lado. Ubicar los lugares hace todo mucho más fácil.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Contiene la formulación del control vertical. Leer ese ensayo primero, con un mapa físico al lado y preguntando qué sería «la superficie» de cada grupo.
- Diez de San Miguel, G. (1964). *Visita hecha a la provincia de Chucuito por Garci Diez de San Miguel en el año 1567*. Casa de la Cultura del Perú. — Fuente del caso de apertura. Buscar las menciones de gente y tierras fuera del altiplano.
- Mumford, J. R. (2012). *Vertical Empire: The General Resettlement of Indians in the Colonial Andes*. Duke University Press. — Historia de las reducciones toledanas. Leer preguntando qué le hace esta política a cualquier serie de asentamientos.
- Hyslop, J. (1984). *The Inka Road System*. Academic Press. — Documentación de la red vial inca. Útil para pensar el territorio como red de nodos y tramos.
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*. Geo Books. — Exposición clásica y breve del MAUP. Leer los ejemplos empíricos antes que la discusión general.
- Gregory, I. N., Ell, P. S. (2007). *Historical GIS: Technologies, Methodologies and Scholarship*. Cambridge University Press. — Manual de referencia. Empezar por los capítulos sobre fuentes y sobre unidades cuyos límites cambian.
- Harley, J. B. (1989). *Deconstructing the map*. Cartographica. — Ensayo sobre el mapa como texto y como poder. Leer con un mapa escolar de tu país delante.
- Scott, J. C. (1998). *Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed*. Yale University Press. — Marco sobre legibilidad estatal. Leer la primera parte preguntando qué regularidades de tu base fabricó quien contaba.
- Dell, M. (2010). *The persistent effects of Peru's mining mita*. Econometrica. — Uso de un límite histórico como discontinuidad. Leer la sección de diseño y enumerar sus supuestos cartográficos.
- Branch, J. (2014). *The Cartographic State: Maps, Territory, and the Origins of Sovereignty*. Cambridge University Press. — Argumento sobre el origen reciente de la territorialidad lineal. Leer los capítulos sobre expansión colonial.
- Conley, T. G. (1999). *GMM estimation with cross sectional dependence*. Journal of Econometrics. — Base de los errores estándar con dependencia por distancia. Basta la introducción en esta etapa; se retoma en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).
- Tobler, W. R. (1970). *A computer movie simulating urban growth in the Detroit region*. Economic Geography. — Origen de la formulación sobre cercanía y parecido. Artículo breve; leer preguntando qué métrica de cercanía sirve en los Andes.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C010 · Valores faltantes y certeza](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C012 · ETL, calidad y licencias →](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
