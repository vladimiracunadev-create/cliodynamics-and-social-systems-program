<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C075 · Leyes de potencia, colas pesadas y escalamiento](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C019 · Estadística descriptiva →](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C076 · Procesos estocásticos y cadenas de Markov

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Intermedio-avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la teoría de cadenas de Markov finitas es matemática establecida; que una secuencia histórica concreta cumpla la propiedad de Markov y sea homogénea en el tiempo es un supuesto empírico que suele fallar y debe contrastarse.

![Diagrama de tres estados de una ciudad: calma, tensión e intervención, unidos por flechas con la probabilidad de pasar de uno a otro en un año. No hay flecha directa de calma a intervención.](../../assets/diagramas/clases/C076.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De preguntas donde hay azar y el tiempo corre: si este año hay calma, ¿qué tan probable es que en cinco años haya problemas? La herramienta más simple para eso es la cadena de Markov, que describe con qué probabilidad se pasa de una situación a otra.
>
> **Piénsalo así.** Piensa en el ánimo de tu gato. Si hoy está durmiendo, lo más probable es que en una hora siga durmiendo, algo menos que esté comiendo y poco que esté corriendo por la casa. Con esas probabilidades puedes proyectar su tarde.
>
> **Al terminar vas a poder** definir estados, armar una tabla de probabilidades de paso y usarla para calcular qué podría ocurrir varios periodos más adelante.
<!-- /intro -->

## 🏛️ Caso de apertura

El consulado de una potencia comercial en Puerto Ejemplo —la ciudad **ficticia** de este bloque— lleva un registro singular. Cada 1 de enero, durante dos siglos, alguien ha anotado en qué situación estaba el gobierno municipal, con solo tres categorías: **calma**, si las autoridades ordinarias gobernaban sin desafío serio; **tensión**, si había huelgas generales, motines o conflicto abierto entre poderes; **intervención**, si la ciudad estaba bajo estado de sitio o con autoridades impuestas por la fuerza.

Entre 1825 y 2025 hay 201 anotaciones y, por tanto, 200 pasos de un año al siguiente. Un archivero los ha contado:

| De \ a (ficticio) | Calma | Tensión | Intervención | Total |
|---|---|---|---|---|
| Calma | 90 | 10 | 0 | 100 |
| Tensión | 6 | 42 | 12 | 60 |
| Intervención | 4 | 8 | 28 | 40 |

Una naviera le hace al cónsul una pregunta muy concreta. Quiere firmar un contrato de arriendo de bodegas y la ciudad está hoy en calma. Pregunta tres cosas: qué probabilidad hay de que dentro de dos años esté intervenida, qué fracción del tiempo cabe esperar que pase intervenida a la larga y cuántos años puede esperar, en promedio, hasta la primera intervención.

El cónsul mira la tabla y ve un cero en la casilla que va de calma a intervención. Responde a la primera pregunta: ninguna, porque en dos siglos la ciudad nunca pasó de la calma a la intervención. **Se equivoca**, y el error es instructivo. Nunca pasó *en un año*. En dos puede pasar por la tensión, y la tabla misma permite calcular con qué probabilidad.

Antes de seguir, intenta responder la primera pregunta usando solo la tabla y el sentido común. Después anota qué le preguntarías tú al archivero sobre esos doscientos años antes de poner tu firma en un pronóstico. Si en tu lista aparece «¿fue la misma ciudad todo ese tiempo?», ya tienes la objeción más importante de la clase.

## 🎯 Propósito

El cónsul se equivocó porque leyó la tabla como una fotografía de lo que ocurrió, cuando una tabla de transiciones es, además, una máquina para calcular lo que podría ocurrir. Los modelos vistos hasta aquí en el bloque producen, dadas sus condiciones iniciales, una sola trayectoria. Pero muchas preguntas históricas tienen otra forma: si una ciudad está en calma este año, ¿qué probabilidad hay de que esté intervenida por el ejército dentro de cinco? Si un régimen es una dictadura, ¿cuánto suele tardar en dejar de serlo? Si un abuelo fue jornalero, ¿qué posiciones ocupan sus nietos? Son preguntas sobre **secuencias de estados con azar**, y la herramienta mínima para pensarlas es la cadena de Markov.

Esta clase cierra el bloque reuniendo casi todo lo anterior: las proporciones de [C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md), la composición de tasas de [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md), los equilibrios de [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md) y, sobre todo, el producto de matrices de [C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md), ahora con probabilidades en lugar de unos y ceros. Lo que vas a decidir es **cuándo conviene modelar una historia como una sucesión de estados, qué se puede calcular si lo haces y cómo darte cuenta de que no debiste hacerlo**.

Al terminar deberías poder codificar una serie anual en estados, estimar su matriz de transición contando, calcular probabilidades a varios años, distribuciones de largo plazo y tiempos esperados hasta un evento, y someter el modelo a dos o tres pruebas que pueden hacerlo caer. También deberías poder redactar el producto de cierre del bloque: un informe de dos páginas sobre Puerto Ejemplo en el que cada cifra pueda rehacerse a mano.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Definir** espacio de estados, probabilidad de transición, propiedad de Markov y homogeneidad temporal.
2. **Estimar** una matriz de transición a partir de una serie codificada y comprobar que sus filas suman uno.
3. **Calcular** probabilidades de transición a dos o más pasos mediante productos de matrices.
4. **Encontrar** la distribución estacionaria de una cadena de tres estados y explicar qué significa y qué no.
5. **Resolver** tiempos esperados hasta un estado dado por análisis del primer paso.
6. **Contrastar** la propiedad de Markov buscando dependencia de la duración y cambios de la matriz entre periodos.
7. **Evaluar** cuánto dependen los resultados del número de transiciones observadas y de las celdas con ceros.

**Prerrequisitos:** magnitudes y tasas ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), funciones logísticas y equilibrios ([C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)) y matrices ([C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)). Se usa probabilidad elemental: suma de casos excluyentes y producto de probabilidades condicionales. La inferencia se amplía en [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md), el análisis de duraciones en [C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md) y la simulación en [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md).

## 🧩 Conceptos clave

**Proceso estocástico.** Es cualquier cosa que evoluciona en el tiempo con un componente de azar, como el clima o el humor de una ciudad. En términos formales, una colección de variables aleatorias (cantidades cuyo valor depende del azar) indexadas por el tiempo. Queda definido cuando puedes asignar probabilidad a cada trayectoria posible o, al menos, simular trayectorias. La curva logística de [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md), con parámetros fijos, no lo es: repetida mil veces da mil veces la misma serie.

**Espacio de estados.** Es la lista de situaciones en las que puede estar el sistema en cada momento, con dos condiciones: que se excluyan entre sí y que cubran todos los casos. Cada periodo observado debe recibir exactamente un estado mediante una regla de codificación escrita. «Crisis», «guerra» y «pobreza» no sirven como espacio de estados, porque pueden darse a la vez y porque puede que no se dé ninguna.

**Propiedad de Markov.** Es la hipótesis de que, para saber qué pasará mañana, basta con saber dónde estás hoy: no importa cómo llegaste ni cuánto llevas ahí. Se escribe $P(X_{t+1} = j \mid X_t = i, X_{t-1}, \dots) = P(X_{t+1} = j \mid X_t = i)$, y en palabras: agregar el pasado a la condición no cambia nada. Es fácil que falle. Si una intervención militar de ocho años tiene más probabilidad de terminar el próximo año que una de ocho meses, la propiedad no se cumple en ese espacio de estados.

**Matriz de transición.** Es la tabla $P$ donde la entrada $p_{ij}$ es la probabilidad de pasar del estado $i$ al $j$ en un paso. Sus entradas no son negativas y cada fila suma 1, porque desde cualquier estado hay que ir a alguna parte; si además no cambia con la fecha, la cadena se llama homogénea. No hay que confundirla con la tabla de conteos del archivero: para obtenerla hay que dividir cada fila por su total.

**Distribución estacionaria.** Es un reparto de probabilidad entre estados que, al aplicar la matriz, queda igual: un vector $\pi$ de componentes no negativas que suman 1 y cumplen $\pi P = \pi$. Es el equilibrio del reparto, no del sistema. Tampoco es lo mismo que la proporción de años que se pasó en cada estado durante un periodo observado corto, sobre todo si ese periodo empezó en un estado muy persistente.

**Estado absorbente.** Es un estado del que, una vez que entras, no sales: $p_{ii} = 1$. Se confunde con un estado muy persistente. Con $p_{ii} = 0{,}99$ se sale con certeza, aunque tarde cien periodos en promedio, y el comportamiento de largo plazo es por completo distinto del caso absorbente.

## 📖 Desarrollo

### Origen intelectual: poesía, obreros y regímenes

Andréi Markov introdujo estas cadenas a comienzos del siglo XX en el curso de una disputa matemática: quería mostrar que la ley de los grandes números no requiere independencia entre observaciones. Para ilustrarlo contó a mano la sucesión de vocales y consonantes en un largo tramo de *Eugenio Oneguin*, de Pushkin, y estimó las probabilidades de que a cada tipo de letra siguiera el otro. Brian Hayes cuenta la historia con detalle y reproduce el experimento (Hayes, 2013). La primera cadena de Markov empírica fue, pues, un ejercicio de codificación en dos estados.

La teoría se volvió material de manual a mediados de siglo, con el libro de John Kemeny y Laurie Snell como referencia clásica para cadenas finitas (Kemeny y Snell, 1960) y con textos modernos como el de James Norris (Norris, 1997). El problema estadístico —cómo estimar la matriz a partir de datos y cómo contrastar hipótesis sobre ella— fue tratado de manera sistemática por Theodore Anderson y Leo Goodman (Anderson y Goodman, 1957).

La entrada en las ciencias sociales fue temprana. S. J. Prais trató la movilidad social entre generaciones como una cadena de Markov entre categorías ocupacionales (Prais, 1955), y Isadore Blumen, Marvin Kogan y Philip McCarthy estudiaron la movilidad de trabajadores entre industrias. Estos últimos encontraron algo que se volvió un resultado fundacional: la matriz estimada a corto plazo, elevada a potencias, **predecía mucha más movilidad a largo plazo de la que se observaba**. Su explicación fue que la población mezclaba personas de dos tipos, unas propensas a moverse y otras a quedarse (Blumen et al., 1955). El fracaso del modelo simple enseñó más que su éxito.

En política comparada, la pregunta por transiciones entre democracia y dictadura tiene forma markoviana de manera natural. Adam Przeworski y colaboradores organizaron buena parte de su estudio sobre desarrollo y regímenes alrededor de probabilidades de transición condicionadas al ingreso, con la conclusión influyente de que la riqueza se asocia mucho más con la supervivencia de las democracias que con su aparición (Przeworski et al., 2000). David Epstein y colaboradores reexaminaron la cuestión con un espacio de tres estados, que distingue democracias parciales, y obtuvieron un cuadro distinto (Epstein et al., 2006). **La elección del espacio de estados cambió la conclusión sustantiva.**

### Mecanismo: propagar probabilidades

Si $P$ es la matriz de transición, la probabilidad de ir de $i$ a $j$ en dos pasos se obtiene sumando sobre todos los estados intermedios posibles:

$$
P(X_{t+2} = j \mid X_t = i) = \sum_k p_{ik}\,p_{kj} = (P^2)_{ij}.
$$

Es la misma operación que en [C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md) contaba recorridos de dos pasos en una red, con probabilidades en lugar de unos. Repitiendo el argumento paso tras paso, las probabilidades a $m$ pasos son las entradas de $P^m$. Si $\mu_t$ es un vector fila con la probabilidad de estar en cada estado en la fecha $t$, entonces

$$
\mu_{t+m} = \mu_t P^m.
$$

Todo el cálculo descansa en dos supuestos que entraron sin ruido. Para escribir $p_{ik}p_{kj}$ se usó la propiedad de Markov: la probabilidad de ir de $k$ a $j$ no depende de haber venido de $i$. Y para usar la misma $P$ en ambos pasos se usó la homogeneidad: la matriz del año próximo es la de este.

```mermaid
flowchart TD
    A["Crónica o serie histórica"] --> B["Regla de codificación en estados"]
    B --> C["Contar transiciones"]
    C --> D["Matriz P por filas"]
    D --> E{"¿Depende de la duración?"}
    E -->|"Sí"| F["Ampliar estados o usar modelo semimarkoviano"]
    E -->|"No"| G{"¿Es estable entre periodos?"}
    G -->|"No"| H["Matrices por periodo o covariables"]
    G -->|"Sí"| I["Calcular potencias de P"]
    I --> J["Probabilidades a m pasos"]
    I --> K["Distribución estacionaria"]
    I --> L["Tiempos hasta un estado"]
    J --> M["Informar con incertidumbre"]
    K --> M
    L --> M
```

Los dos rombos son las pruebas. Están antes de los cálculos en el diagrama y deberían estar antes en el trabajo. Una distribución estacionaria con tres decimales, obtenida de una matriz que cambió por completo en 1925, es un número sin referente.

### Medición: estimar contando

El estimador de máxima verosimilitud de $p_{ij}$ (el valor que hace lo más probable posible lo que observaste) es el que cualquiera propondría: la fracción de veces que, estando en $i$, se pasó a $j$,

$$
\hat p_{ij} = \frac{n_{ij}}{\sum_k n_{ik}},
$$

donde $n_{ij}$ es el número de transiciones observadas de $i$ a $j$ (Anderson y Goodman, 1957). Para la tabla del archivero, la primera fila da 0,90, 0,10 y 0.

Tres precauciones acompañan al conteo. La primera es el **tamaño efectivo por fila**. Doscientos años parecen muchos, pero la fila de intervención se estima con 40 transiciones, y varias de ellas pertenecen al mismo episodio largo. Con 40 observaciones, una probabilidad estimada de 0,20 tiene un error estándar binomial de unos $\sqrt{0{,}2 \times 0{,}8/40} \approx 0{,}063$: es compatible con valores desde alrededor de 0,08 hasta alrededor de 0,32.

La segunda es el **cero muestral**. Que no se haya observado ninguna transición de calma a intervención no implica que su probabilidad sea cero. Con 100 años de calma y ningún salto directo, probabilidades de hasta alrededor de 3 % son difíciles de descartar: es la llamada regla del tres, que da $3/n$ como cota superior aproximada de 95 % para un evento no observado en $n$ ensayos independientes. Poner un cero duro en la matriz es afirmar que el evento es imposible. Conviene distinguir los ceros **estructurales**, imposibles por definición, de los **muestrales**.

La tercera es el **intervalo de observación**. El registro se toma cada 1 de enero. Una intervención que empezó en marzo y terminó en octubre no existe para esta serie, y un paso de calma en enero a intervención en enero siguiente puede haber atravesado meses de tensión. La matriz anual no es la matriz mensual elevada a la doce si el proceso no es markoviano a escala mensual. Cambiar la frecuencia de registro puede cambiar qué parece posible.

### Largo plazo y primer paso

Dos cálculos concentran la mayor parte de la utilidad práctica. El primero es la **distribución estacionaria**. Para una cadena finita en la que desde cualquier estado se puede llegar a cualquier otro, (lo que se llama una cadena irreducible) existe una única $\pi$ con $\pi P = \pi$, y representa la fracción de tiempo que la cadena pasa en cada estado a largo plazo. Si además la cadena no queda atrapada en ciclos rígidos (es aperiódica), la distribución $\mu_t$ converge a $\pi$ desde cualquier punto de partida (Norris, 1997). Se calcula resolviendo un sistema lineal pequeño, añadiendo la condición de que las componentes sumen 1.

El paralelismo con [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md) es exacto y conviene verlo: $\pi$ es un equilibrio estable de la dinámica $\mu_{t+1} = \mu_t P$. La diferencia es que lo que se estabiliza es el reparto de probabilidades. La ciudad sigue saltando entre estados para siempre.

El segundo es el **análisis del primer paso**, que sirve para tiempos de espera. Sea $m_i$ el número esperado de años hasta alcanzar por primera vez un estado objetivo $A$, partiendo de $i$. Entonces $m_A = 0$ y, para todo $i \neq A$,

$$
m_i = 1 + \sum_k p_{ik}\,m_k.
$$

La ecuación dice algo casi trivial: se gasta un año con seguridad y después se está en algún estado $k$, desde el cual faltan $m_k$ años en promedio. Se escribe una ecuación por estado y se resuelve el sistema.

Un caso particular merece memorizarse. Si la probabilidad de permanecer en el estado $i$ es $p_{ii}$, la duración de cada visita a $i$ sigue una distribución geométrica (la de «cuántos intentos hasta el primer éxito», aquí el «éxito» es salir) con media

$$
E[\text{duración en } i] = \frac{1}{1 - p_{ii}}.
$$

Con $p_{ii} = 0{,}90$, diez años. Con $p_{ii} = 0{,}70$, poco más de tres. Esta fórmula es también una predicción arriesgada: dice que la duración más probable de cualquier episodio es un solo periodo, y que la probabilidad de salir es la misma el primer año que el vigésimo.

### Variantes: cuando el pasado importa

La propiedad de Markov es fuerte, y en historia suele fallar de tres maneras reconocibles.

La primera es la **dependencia de la duración**. Los regímenes se consolidan o se desgastan, de modo que la probabilidad de salida depende de la edad del episodio. Hay dos remedios. Uno es ampliar el espacio de estados —«intervención de 1 a 2 años», «intervención de 3 o más»— con lo que la propiedad puede recuperarse a costa de más parámetros. El otro es pasar a modelos semimarkovianos o de supervivencia, en los que la distribución de las duraciones se modela directamente, sin obligarla a ser geométrica. [C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md) sigue ese camino.

La segunda es la **heterogeneidad no observada**, el resultado de Blumen, Kogan y McCarthy. Si unas ciudades son intrínsecamente estables y otras intrínsecamente volátiles, la matriz agregada no describe a ninguna. Lo mismo ocurre con una sola ciudad que alterna entre épocas de distinto carácter. Burton Singer y Seymour Spilerman analizaron con rigor cuándo una matriz observada puede provenir siquiera de un proceso de Markov en tiempo continuo, y cómo la heterogeneidad y el muestreo en fechas discretas pueden producir matrices incompatibles con ese supuesto (Singer y Spilerman, 1976).

La tercera es la **no homogeneidad**: la matriz cambia con instituciones, tecnologías o contextos internacionales. La prueba elemental es partir la serie en dos o tres periodos, estimar una matriz en cada uno y comparar. Si la probabilidad de pasar de tensión a intervención era 0,35 antes de 1925 y 0,05 después, promediarlas en un 0,20 bicentenario y usarla para un contrato firmado hoy es un error grave.

Ninguna de estas fallas hace inútil el modelo. Lo convierten en lo que la exponencial era en [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md): un modelo nulo, cuyas desviaciones localizan lo que hay que explicar.

### Frontera: movilidad y la larga memoria

Uno de los debates vivos en historia social puede leerse como una pregunta sobre la propiedad de Markov entre generaciones. Si la posición de los hijos dependiera solo de la de los padres, con la persistencia moderada que suelen estimar los estudios de dos generaciones, la ventaja de una familia debería disiparse en unas pocas generaciones, porque las potencias de la matriz convergen a filas iguales.

Gregory Clark, siguiendo apellidos a lo largo de siglos en varios países, ha argumentado que la persistencia de largo plazo es mucho mayor de lo que implica esa extrapolación, y la explica con una competencia social subyacente, heredada con alta persistencia, de la cual ingreso u ocupación serían indicadores ruidosos (Clark, 2014). En términos de esta clase, lo observado no sería una cadena de Markov, aunque exista una cadena de Markov en una variable **oculta**. Sus críticos han discutido la representatividad de los apellidos, el papel de la etnicidad y de la endogamia y la interpretación del componente latente, y otros autores atribuyen la persistencia excedente a la influencia directa de abuelos y redes familiares, que sería una dependencia de orden superior.

La estructura del debate es general. Cuando $P^m$ predice menos memoria de la que se observa, hay por lo menos tres sospechosos: medición ruidosa de un estado persistente, mezcla de poblaciones con matrices distintas y dependencia genuina respecto de estados anteriores. Cada uno predice cosas diferentes, y distinguirlos es investigación.

## 🧮 Ejemplo trabajado

![Árbol de probabilidades a dos años desde la calma: 82 % de seguir en calma, 16 % de estar en tensión y 2 % de estar intervenida. Abajo, el reparto de largo plazo 50, 30 y 20 % y la espera media de veinte años.](../../assets/diagramas/clases/C076-ejemplo.svg)

Respondamos a mano las tres preguntas de la naviera con los conteos **ficticios** del archivero.

**Paso 1. Estimar la matriz.** Se divide cada fila por su total. Con los estados en el orden calma (C), tensión (T) e intervención (I):

$$
P = \begin{pmatrix} 0{,}9 & 0{,}1 & 0 \\ 0{,}1 & 0{,}7 & 0{,}2 \\ 0{,}1 & 0{,}2 & 0{,}7 \end{pmatrix}.
$$

Comprobación: cada fila suma 1. Lectura de la diagonal: un episodio de calma dura en promedio $1/0{,}1 = 10$ años, y uno de tensión o de intervención, $1/0{,}3 \approx 3{,}3$ años.

**Paso 2. ¿Qué ocurre en dos años?** Se parte de calma y se suma sobre el estado del año intermedio:

$$
\begin{aligned}
P(C \to C \text{ en } 2) &= 0{,}9(0{,}9) + 0{,}1(0{,}1) + 0(0{,}1) = 0{,}82,\\
P(C \to T \text{ en } 2) &= 0{,}9(0{,}1) + 0{,}1(0{,}7) + 0(0{,}2) = 0{,}16,\\
P(C \to I \text{ en } 2) &= 0{,}9(0) + 0{,}1(0{,}2) + 0(0{,}7) = 0{,}02.
\end{aligned}
$$

Las tres suman 1. La respuesta a la primera pregunta es **2 %**, por la única ruta disponible: un año de tensión y después la intervención. El cero del cónsul valía para un paso.

**Paso 3. Largo plazo.** Se busca $\pi = (\pi_C, \pi_T, \pi_I)$ con $\pi P = \pi$. Las ecuaciones de la primera y la tercera columna son

$$
\pi_C = 0{,}9\pi_C + 0{,}1\pi_T + 0{,}1\pi_I, \qquad \pi_I = 0{,}2\pi_T + 0{,}7\pi_I.
$$

La primera se simplifica a $0{,}1\pi_C = 0{,}1(\pi_T + \pi_I)$, de modo que $\pi_C = \pi_T + \pi_I$, y con la condición de suma 1 resulta $\pi_C = 0{,}5$. La segunda da $0{,}3\pi_I = 0{,}2\pi_T$, es decir, $\pi_I = \tfrac{2}{3}\pi_T$. Como $\pi_T + \pi_I = 0{,}5$, se obtiene $\pi_T = 0{,}3$ y $\pi_I = 0{,}2$.

**Paso 4. Verificar.** Se comprueba con la columna que no se usó: $0{,}1(0{,}5) + 0{,}7(0{,}3) + 0{,}2(0{,}2) = 0{,}05 + 0{,}21 + 0{,}04 = 0{,}30$. Cierra. La respuesta a la segunda pregunta es que, **a largo plazo, la ciudad pasaría intervenida uno de cada cinco años**.

**Paso 5. Tiempo hasta la primera intervención.** Se escriben las ecuaciones de primer paso con $m_I = 0$:

$$
m_C = 1 + 0{,}9m_C + 0{,}1m_T, \qquad m_T = 1 + 0{,}1m_C + 0{,}7m_T.
$$

De la primera, $0{,}1m_C = 1 + 0{,}1m_T$, o sea $m_C = 10 + m_T$. Se sustituye en la segunda: $0{,}3m_T = 1 + 1 + 0{,}1m_T$, de donde $m_T = 10$ y $m_C = 20$. La respuesta a la tercera pregunta: **partiendo de la calma, veinte años en promedio**; partiendo de la tensión, diez.

**Paso 6. Cuánto depende de doce casillas.** La probabilidad de pasar de tensión a intervención se estimó con 12 eventos sobre 60 años. Supón que el archivero hubiera clasificado seis de ellos como tensión persistente: $p_{TI}$ bajaría a 0,10 y $p_{TT}$ subiría a 0,80. Las ecuaciones de primer paso pasan a ser $m_C = 10 + m_T$ y $0{,}2m_T = 1 + 0{,}1m_C$, de donde $m_T = 20$ y $m_C = 30$. **Seis decisiones de codificación en doscientos años alargan la espera esperada en un 50 %.**

**Paso 7. Redactar.** «Con la codificación consular de 1825-2025 y bajo un modelo de Markov homogéneo, la probabilidad de intervención a dos años desde la calma es de alrededor de 2 %, y la espera media hasta la primera intervención, de unos veinte años, con alta sensibilidad a la frontera entre tensión e intervención. La estimación supone que la matriz de dos siglos es la vigente hoy, supuesto que debe contrastarse con la submuestra reciente antes de usarla para un contrato».

## 💻 Práctica en código

El programa tiene dos partes, ambas con datos **ficticios o sintéticos**. La primera recalcula el ejemplo trabajado: estima la matriz desde los conteos, obtiene la distribución estacionaria por iteración y el tiempo medio hasta la intervención por simulación, para contrastarlo con los veinte años obtenidos a mano.

La segunda construye una trampa. Genera un mundo en el que la probabilidad de salir de una intervención **aumenta con su duración**, es decir, que no es markoviano en tres estados. Después calcula, sobre la serie simulada, qué fracción de los años de intervención fue seguida por una salida, separando según cuántos años llevaba el episodio. Si la propiedad de Markov valiera, esas fracciones serían aproximadamente iguales.

```python
import random

conteos = [[90, 10, 0], [6, 42, 12], [4, 8, 28]]
P = [[n / sum(f) for n in f] for f in conteos]

pi = [1.0, 0.0, 0.0]
for _ in range(2000):
    pi = [sum(pi[i] * P[i][j] for i in range(3)) for j in range(3)]
print("Distribucion estacionaria:", [round(x, 3) for x in pi])

rng = random.Random(76)
def paso(probs):
    u, acum = rng.random(), 0.0
    for j, p in enumerate(probs):
        acum += p
        if u < acum:
            return j
    return len(probs) - 1

R, total = 40000, 0
for _ in range(R):
    s, t = 0, 0
    while s != 2:
        s = paso(P[s]); t += 1
    total += t
print(f"Espera media simulada hasta la intervencion: {total/R:5.1f} anios")

# Mundo sintetico con dependencia de la duracion en el estado 2
s, edad = 0, 1
casos = {1: [0, 0], 2: [0, 0], 3: [0, 0]}
for _ in range(400000):
    if s == 2:
        salida = {1: 0.10, 2: 0.30}.get(edad, 0.55)
        nuevo = paso([salida / 3, 2 * salida / 3, 1 - salida])
        k = min(edad, 3)
        casos[k][0] += nuevo != 2
        casos[k][1] += 1
    else:
        nuevo = paso(P[s])
    edad = edad + 1 if nuevo == s else 1
    s = nuevo

print("\nFraccion de salidas segun anios que lleva la intervencion")
todas = [0, 0]
for k, (sal, n) in casos.items():
    etiqueta = f"{k}" if k < 3 else "3 o mas"
    print(f"  {etiqueta:8s} {sal/n:5.2f}   (n = {n})")
    todas[0] += sal; todas[1] += n
print(f"  matriz simple (todo junto): {todas[0]/todas[1]:5.2f}")
```

La primera línea de salida devuelve 0,5, 0,3 y 0,2, igual que el cálculo a mano. La segunda da un valor muy próximo a veinte años, con la pequeña desviación propia de una simulación finita. Tener dos vías independientes hacia la misma cifra es la forma más barata de auditar un resultado.

La última tabla muestra la trampa. La fracción de salidas ronda 0,10 en el primer año de intervención, 0,30 en el segundo y 0,55 del tercero en adelante. Quien hubiera estimado una matriz simple habría obtenido el número de la última línea, **un promedio que no describe el riesgo en ninguna edad del episodio**: sobrestima mucho la probabilidad de que termine una intervención recién iniciada y subestima la de que termine una ya larga. Para la naviera, la diferencia entre ambas cosas es el contrato.

Como extensiones, separa el estado de intervención en tres estados según la edad, estima la matriz de cinco estados y comprueba que recupera las probabilidades verdaderas. Después reduce la simulación a 200 años, que es lo que tiene un historiador, y observa con qué frecuencia la dependencia de la duración sigue siendo visible al cambiar la semilla.

## ⚖️ Qué sostiene la evidencia y qué no

Los teoremas están sobre suelo firme: las probabilidades a $m$ pasos son las entradas de $P^m$, una cadena finita irreducible tiene una única distribución estacionaria y los tiempos esperados satisfacen las ecuaciones de primer paso (Kemeny y Snell, 1960; Norris, 1997). También está muy documentado, aunque en sentido incómodo, que muchos procesos sociales no son cadenas de Markov homogéneas en los estados en que se suelen observar. La sobrepredicción de movilidad a partir de matrices de corto plazo se conoce desde los años cincuenta (Blumen et al., 1955), y el análisis de cuándo una matriz empírica es compatible con un generador markoviano tiene fundamento riguroso (Singer y Spilerman, 1976).

Con un poco más de cautela se aceptan ciertas regularidades sobre transiciones de régimen político, como la asociación entre mayor ingreso y menor probabilidad de que una democracia caiga (Przeworski et al., 2000). La asociación es robusta en muchas muestras de posguerra; su interpretación causal y su relación con la probabilidad de democratizar están discutidas. Y hay dos discusiones que siguen abiertas. Una es cómo codificar los estados políticos y cuántos usar: con dos categorías, los casos híbridos se fuerzan hacia uno de los lados; con tres, las democracias parciales aparecen como el estado más volátil y menos comprendido (Epstein et al., 2006); con índices continuos cortados en umbrales, parte de las «transiciones» puede ser ruido alrededor del umbral. Cada opción tiene defensores serios. La otra es la magnitud de la persistencia social a largo plazo: la tesis de Clark, de una movilidad multigeneracional muy baja y parecida entre sociedades, tiene evidencia sugerente (Clark, 2014) y objeciones de peso sobre muestras, medición e interpretación.

Lo que la clase no autoriza es leer la distribución estacionaria como un pronóstico de hacia dónde va un país. Es una propiedad de la matriz bajo el supuesto de que la matriz no cambie nunca; decir que «a largo plazo, el 20 % del tiempo habrá intervención» es resumir doscientos años pasados en forma de condicional. Tampoco autoriza a tratar los eventos con cero casos observados como imposibles, ni a pensar que una probabilidad de transición estimada identifica una causa. Que la tensión preceda a la intervención es compatible con que la provoque, con que ambas respondan a una guerra externa y con que el codificador llamara tensión, retrospectivamente, al año anterior a un golpe.

## 🌎 Desde Chile y América Latina

La historia política latinoamericana es uno de los terrenos donde el lenguaje de transiciones ha dado más trabajo empírico. Scott Mainwaring y Aníbal Pérez-Liñán clasificaron los regímenes de veinte países de la región a lo largo de más de un siglo en tres categorías —democracias, regímenes semidemocráticos y autoritarismos— y estudiaron qué se asocia con su emergencia, supervivencia y caída (Mainwaring y Pérez-Liñán, 2013). Dos conclusiones suyas tocan directamente esta clase. La primera es que las transiciones se agrupan en olas regionales, lo que viola la independencia entre cadenas nacionales: que caiga el vecino cambia la matriz propia. La segunda es que pesan de manera importante factores como las preferencias normativas de los actores y el contexto internacional, que cambian en el tiempo y hacen insostenible una matriz homogénea.

Chile es un buen caso para pensar la codificación. ¿En qué estado está el país en 1925? ¿Cómo se trata 1932, con varios gobiernos en pocos meses, si la unidad es el año? ¿Cuándo termina el régimen iniciado en 1973: con el plebiscito de 1988, con el cambio de mando de 1990 o más tarde, en atención a los enclaves autoritarios? Cada respuesta mueve celdas de la matriz. Y la distribución de duraciones es tal que una matriz estimada con la larga estabilidad civil posterior a 1932 habría asignado a 1973 una probabilidad muy baja, lo que ilustra tanto el valor de la estimación como el peligro de leer persistencia pasada como inmunidad.

En movilidad social, Florencia Torche analizó tablas de origen y destino ocupacional para Chile en perspectiva comparada y encontró una combinación llamativa: una sociedad muy desigual con fluidez relativamente alta en buena parte de la estructura y barreras fuertes para entrar en la cima (Torche, 2005). En lenguaje de esta clase, **la matriz de transición no puede resumirse en un solo número de movilidad**: algunas celdas son permeables y otras no. Es un buen antídoto contra inferir movilidad a partir del Gini de [C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md).

## 🛠️ Taller y ejercicios

**Taller: una cadena y su acta de defunción.** Elige una secuencia histórica anual o decenal de fuente citable con al menos ochenta transiciones: régimen político de un país, situación de guerra o paz de una frontera, cosechas clasificadas en malas, normales y buenas. Haz lo siguiente: (1) escribe la regla de codificación y aplícala a veinte periodos dos veces, con unos días de diferencia, para ver cuántos años clasificas distinto (si lo haces con otra persona, que ella aplique la regla); (2) estima la matriz con sus conteos a la vista; (3) calcula una probabilidad a dos pasos, la distribución estacionaria y un tiempo esperado; (4) busca dependencia de la duración y estima la matriz en dos subperiodos; (5) redacta un «acta de defunción» de media página que describa la manera más probable en que ese modelo es falso. El acta vale tanto como los cálculos.

**Ejercicio 1 (básico).** Las cosechas de un valle ficticio se clasifican en buena (B) o mala (M). Tras una buena, la siguiente es buena con probabilidad 0,8. Tras una mala, la siguiente es mala con probabilidad 0,4. Si este año fue malo, ¿cuál es la probabilidad de que dentro de dos años la cosecha sea mala?

<details>
<summary>Solución</summary>

Hay dos rutas: mala, mala, mala, con probabilidad $0{,}4 \times 0{,}4 = 0{,}16$; y mala, buena, mala, con probabilidad $0{,}6 \times 0{,}2 = 0{,}12$. La probabilidad pedida es 0,28. Es la entrada correspondiente de $P^2$.

</details>

**Ejercicio 2 (básico-intermedio).** Para la cadena del ejercicio 1, encuentra la distribución estacionaria y la duración media de una racha de malas cosechas.

<details>
<summary>Solución</summary>

En el equilibrio, el flujo de buena a mala iguala al de mala a buena: $0{,}2\pi_B = 0{,}6\pi_M$, de modo que $\pi_B = 3\pi_M$. Con suma 1, $\pi_B = 0{,}75$ y $\pi_M = 0{,}25$. Uno de cada cuatro años es malo a largo plazo. Una racha mala dura en promedio $1/(1 - 0{,}4) \approx 1{,}67$ años. El 0,28 del ejercicio anterior ya está cerca de 0,25: esta cadena olvida rápido su punto de partida.

</details>

**Ejercicio 3 (intermedio).** En Puerto Ejemplo, con la matriz del ejemplo trabajado, supón que la ciudad está hoy intervenida. ¿Cuántos años se espera que pasen hasta que vuelva la calma por primera vez?

<details>
<summary>Solución</summary>

El objetivo es la calma, de modo que $m_C = 0$. Las ecuaciones son $m_T = 1 + 0{,}7m_T + 0{,}2m_I$ y $m_I = 1 + 0{,}2m_T + 0{,}7m_I$. Se reescriben como $0{,}3m_T - 0{,}2m_I = 1$ y $-0{,}2m_T + 0{,}3m_I = 1$. Por simetría, $m_T = m_I$, y entonces $0{,}1m = 1$, es decir, $m = 10$ años. Fíjate en el contraste: un episodio de intervención dura en promedio 3,3 años, pero volver a la calma toma diez, porque la salida más probable es hacia la tensión y desde allí se puede recaer.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una población mezcla en partes iguales dos tipos de familias. En cada generación, las del tipo «móvil» cambian de estrato con probabilidad 0,5 y las del tipo «inmóvil», con probabilidad 0,1. Hay dos estratos, igualmente poblados. Calcula la probabilidad de permanecer en el estrato de origen tras una generación y tras dos en la población total, y compara la segunda con lo que predeciría elevar al cuadrado la matriz agregada de una generación.

<details>
<summary>Solución</summary>

Tras una generación: $0{,}5(0{,}5) + 0{,}5(0{,}9) = 0{,}70$. La matriz agregada tiene 0,70 en la diagonal. Su cuadrado predice para dos generaciones $0{,}7^2 + 0{,}3^2 = 0{,}58$. La probabilidad verdadera se calcula por tipo y se promedia: para los móviles, $0{,}5^2 + 0{,}5^2 = 0{,}50$; para los inmóviles, $0{,}9^2 + 0{,}1^2 = 0{,}82$; el promedio es 0,66. La matriz agregada, elevada al cuadrado, sobrepredice la movilidad en 8 puntos, aunque cada tipo por separado sea perfectamente markoviano. Es el resultado de Blumen, Kogan y McCarthy en miniatura.

</details>

**Ejercicio 5 (avanzado).** Un investigador observa 60 años consecutivos de democracia en un país ficticio, sin ninguna quiebra, y escribe: «la probabilidad anual de quiebra es cero; la democracia es un estado absorbente». Critica ambas afirmaciones, da una cota superior aproximada para la probabilidad anual y calcula qué implica esa cota para un horizonte de veinte años.

<details>
<summary>Solución</summary>

El cero es muestral: la ausencia de eventos en 60 ensayos es compatible con probabilidades positivas. La regla del tres da una cota superior aproximada de 95 % de $3/60 = 0{,}05$ por año, bajo independencia y homogeneidad. Con 5 % anual, la probabilidad de al menos una quiebra en veinte años sería $1 - 0{,}95^{20} \approx 0{,}64$. Es decir, sesenta años limpios no excluyen, por sí solos, que una quiebra en los próximos veinte sea más probable que improbable. Llamar absorbente al estado añade un segundo error, porque convierte una estimación puntual en una propiedad estructural. Lo correcto es combinar la serie con información de otros casos, explicitando la comparabilidad.

</details>

## ⚠️ Errores frecuentes

**Leer un cero de la tabla como imposibilidad.** Es el error del cónsul, en dos versiones: ignorar las rutas de más de un paso e ignorar que un evento no observado puede tener probabilidad positiva.

**Confundir la probabilidad de estar con la de haber pasado.** $(P^5)_{CI}$ es la probabilidad de estar intervenida exactamente dentro de cinco años. La de haber tenido alguna intervención durante esos cinco años es mayor, y se calcula haciendo absorbente el estado de intervención.

**Ocultar los conteos.** Una matriz con probabilidades de dos decimales parece igual de sólida venga de tres transiciones o de tres mil. Publica siempre el número de observaciones de cada fila.

**Codificar sabiendo el desenlace.** Si quien clasifica los años sabe que hubo un golpe en el año $t+1$, tenderá a llamar «tensión» al año $t$, y la matriz «descubrirá» que la tensión precede a los golpes.

**Promediar regímenes distintos.** Estimar una sola matriz para dos siglos sin comparar subperiodos es suponer homogeneidad sin haberla mirado.

**Tratar países como réplicas independientes.** Juntar transiciones de veinte países vecinos multiplica las filas de la planilla más que la información, porque golpes y aperturas se contagian. El problema se estudia en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) y [C108](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md).

## ✅ Autoevaluación y rúbrica

Imagina que la naviera te pide que le expliques tu respuesta con palabras sencillas, sin matrices. Prepárala por escrito, sin releer la clase, y apóyate en estas preguntas:

1. ¿Qué afirma exactamente la propiedad de Markov y en qué paso del cálculo de $P^2$ se usa?
2. ¿Por qué la probabilidad de intervención a dos años desde la calma es positiva si la de un año es cero?
3. ¿Qué significa $\pi_I = 0{,}2$ y qué supuesto sobre el futuro contiene?
4. ¿Cómo detectarías dependencia de la duración en una serie de regímenes?
5. ¿Por qué una mezcla de dos cadenas de Markov puede no ser una cadena de Markov?
6. Vuelve a la lista de preguntas que le habrías hecho al archivero. ¿Cuáles cubre la clase y cuál falta?

Para valorar el trabajo del taller puedes usar esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Espacio de estados y codificación | 20 % | Categorías solapadas | Regla aplicable por otra persona | Acuerdo entre codificadores medido |
| Estimación | 20 % | Matriz sin conteos | Matriz correcta con conteos | Distingue ceros estructurales y muestrales |
| Cálculos derivados | 25 % | Errores en $P^2$ o en $\pi$ | Los tres cálculos correctos | Verificados por una segunda vía |
| Pruebas del supuesto | 20 % | Ninguna | Duración o subperiodos | Ambas, con consecuencias para la conclusión |
| Acta de defunción | 15 % | Objeciones genéricas | Una falla específica plausible | Falla específica más el dato que la confirmaría |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un proceso estocástico es algo que evoluciona en el tiempo con una parte de azar.
> - Los estados deben cubrir todos los casos sin superponerse.
> - Una matriz de transición dice con qué probabilidad se pasa de cada estado a cada otro.
> - Que un paso nunca se haya observado no lo hace imposible.
> - Estar en crisis dentro de cinco años no es lo mismo que haber tenido alguna crisis en esos cinco años.
>
> **Si te quedas con una sola idea:** con azar no se predice qué va a pasar, se calcula qué tan probable es cada camino.
>
> 💡 **Tip:** Trabaja primero con dos estados, como «calma» y «crisis», con lápiz y papel. Cuando eso salga, pasa a tres.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Anderson, T. W., Goodman, L. A. (1957). *Statistical Inference about Markov Chains*. The Annals of Mathematical Statistics. — Fundamento de la estimación y de los contrastes. Leer la formulación del estimador y la prueba de estacionariedad de la matriz.
- Blumen, I., Kogan, M., McCarthy, P. J. (1955). *The Industrial Mobility of Labor as a Probability Process*. Cornell University. — Origen del modelo de móviles e inmóviles. Leer la comparación entre matrices predichas y observadas.
- Clark, G. (2014). *The Son Also Rises: Surnames and the History of Social Mobility*. Princeton University Press. — La tesis de la persistencia de largo plazo. Leer un capítulo nacional y preguntar qué se observa y qué se infiere como latente.
- Epstein, D. L., Bates, R., Goldstone, J., et al. (2006). *Democratic Transitions*. American Journal of Political Science. — Qué cambia al pasar de dos a tres estados. Leer la discusión sobre democracias parciales.
- Hayes, B. (2013). *First Links in the Markov Chain*. American Scientist. — Historia accesible del experimento con Pushkin. Lectura ideal antes de la clase.
- Kemeny, J. G., Snell, J. L. (1960). *Finite Markov Chains*. Van Nostrand. — Tratamiento clásico. Consultar los capítulos sobre cadenas regulares y absorbentes para tiempos de espera.
- Mainwaring, S., Pérez-Liñán, A. (2013). *Democracies and Dictatorships in Latin America: Emergence, Survival, and Fall*. Cambridge University Press. — Transiciones de régimen en la región. Leer primero el capítulo de clasificación y preguntar cómo codificarías Chile.
- Norris, J. R. (1997). *Markov Chains*. Cambridge University Press. — Manual moderno. El primer capítulo cubre con rigor todo lo usado en esta clase.
- Prais, S. J. (1955). *Measuring Social Mobility*. Journal of the Royal Statistical Society. Series A. — Aplicación temprana a la movilidad entre generaciones. Leer cómo se interpreta la distribución de equilibrio.
- Przeworski, A., Alvarez, M. E., Cheibub, J. A., et al. (2000). *Democracy and Development: Political Institutions and Well-Being in the World, 1950–1990*. Cambridge University Press. — Probabilidades de transición de régimen e ingreso. Leer el capítulo sobre dinámica de regímenes políticos.
- Singer, B., Spilerman, S. (1976). *The Representation of Social Processes by Markov Models*. American Journal of Sociology. — Cuándo una matriz observada puede ser markoviana. Leer la motivación y los ejemplos antes que la parte técnica.
- Torche, F. (2005). *Unequal but Fluid: Social Mobility in Chile in Comparative Perspective*. American Sociological Review. — Movilidad en Chile. Leer la lectura de las tablas fijándose en qué celdas son permeables.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C075 · Leyes de potencia, colas pesadas y escalamiento](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C019 · Estadística descriptiva →](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
