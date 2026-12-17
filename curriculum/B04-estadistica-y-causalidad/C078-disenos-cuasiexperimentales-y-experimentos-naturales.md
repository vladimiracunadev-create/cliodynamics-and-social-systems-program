<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C077 · Inferencia bayesiana para datos históricos escasos](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C079 · Análisis de supervivencia: cuánto duran Estados y regímenes →](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C078 · Diseños cuasiexperimentales y experimentos naturales

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la lógica de diferencias en diferencias, variables instrumentales y discontinuidad está bien desarrollada; la credibilidad de cada aplicación histórica depende de supuestos sustantivos que se discuten caso por caso.

![Escena: dos pueblos gemelos a ambos lados de una sierra; una helada cae sobre uno y no sobre el otro, como si el cielo hubiera sorteado.](../../assets/diagramas/clases/C078.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cuándo se puede hablar de causas mirando el pasado, donde nadie puede hacer experimentos. La respuesta es buscar situaciones en que algo parecido a un sorteo ocurrió solo, como una regla o un accidente que tocó a unos lugares y no a otros parecidos.
>
> **Piénsalo así.** Dos cursos iguales de un colegio, y a uno se le echa a perder la calefacción todo julio. Nadie lo eligió por sus notas. Si después ese curso rinde distinto, tienes una pista bastante mejor que comparar a los alumnos friolentos con los que no lo son.
>
> **Al terminar vas a poder** reconocer un experimento natural creíble, nombrar el supuesto del que depende y decir qué lo echaría abajo.
<!-- /intro -->

## 🏛️ Caso de apertura

En la provincia sintética de nuestro bloque, la Corona terminó en 1760 un camino carretero que conectó doce villas con el puerto. Otras doce villas, parecidas en tamaño, quedaron fuera. La hipótesis es atractiva: un camino permite traer grano en años de mala cosecha, amortigua los picos de precio y, si la escasez causa motines, debería reducirlos.

Los datos ficticios parecen darle la razón. En la década de 1750, las villas que recibirían el camino tenían motín en el 30 % de los años-villa. En la de 1760, en el 15 %. Se redujo a la mitad.

Una primera objeción es inmediata: tal vez los años sesenta fueron mejores para todos. Miramos las villas sin camino y, en efecto, pasaron de 25 % a 22 %. De la caída de quince puntos en las villas con camino, tres habrían ocurrido igual. Quedan doce. Acabamos de hacer diferencias en diferencias.

Una segunda objeción es menos cómoda. ¿Por qué esas doce villas recibieron el camino? Un intendente podría haberlo trazado hacia las villas que ya se estaban pacificando, porque eran más seguras para las cuadrillas. O hacia villas cuyos comerciantes estaban ganando influencia, lo cual podría estar cambiando por sí solo su abasto. Si es así, las villas con camino ya venían bajando antes de 1760. Vamos a la década de 1740 y encontramos que sí: tenían motín en el 36 % de los años-villa, contra 27 % en las otras. Antes de que hubiera camino, ya caían seis puntos mientras las otras caían dos.

¿Cuál es ahora el efecto del camino? Quizá ocho puntos, si la tendencia previa habría continuado al mismo ritmo. Quizá doce, si se habría detenido. Quizá cero, si se habría acelerado. Los datos no eligen entre esos mundos. Lo que elige es un supuesto sobre qué habría pasado sin camino, y toda la clase consiste en aprender a poner ese supuesto sobre la mesa.

## 🎯 Propósito

El caso del camino deja a la vista algo que llevamos varias clases repitiendo con otras palabras. La correlación no identifica dirección, la regresión no elimina los confusores omitidos, los efectos fijos no tocan lo que varía por villa y año, y anticipar no es causar. Toca preguntar qué *sí* podría sostener una afirmación causal sobre el pasado, donde nadie puede asignar al azar las malas cosechas a unas villas y no a otras. El camino de 1760 muestra el problema en pequeño: la caída de los motines es real, pero lo que no sabemos es qué habría pasado sin camino.

La respuesta es buscar situaciones en que algo parecido a una asignación al azar ocurrió por su cuenta. Una helada que cayó de un lado de la sierra y no del otro. Una línea administrativa que separó dos pueblos por lo demás iguales. Una reforma que llegó a unas provincias diez años antes que a otras por razones ajenas a su conflictividad. A esas situaciones se las llama experimentos naturales, y a los procedimientos para aprovecharlas, diseños cuasiexperimentales.

Al terminar podrás calcular a mano una estimación de diferencias en diferencias y su placebo (la misma cuenta aplicada a una fecha donde no debería haber efecto), explicar qué le exige uno a un instrumento, decir qué estima una discontinuidad geográfica y a quién se aplica, y escribir el informe de arbitraje de un artículo de persistencia histórica. La etiqueta «experimento natural» tiene mucho prestigio, y el prestigio invita a usarla de más. La mitad de la clase consiste en aprender a decir que no.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formular** un efecto causal en términos de resultados potenciales y explicar por qué no se observa directamente.
2. **Calcular** un estimador de diferencias en diferencias y realizar una prueba de tendencias previas.
3. **Enunciar** las condiciones de relevancia, exclusión e independencia de un instrumento y criticar el uso del clima como instrumento.
4. **Explicar** qué identifica un diseño de discontinuidad, incluida su versión geográfica, y qué amenazas le son propias.
5. **Reconocer** cuándo conviene un control sintético para un caso único.
6. **Programar** en Python una simulación donde diferencias en diferencias acierta y otra donde falla.
7. **Auditar** un argumento de experimento natural con una lista de control de seis preguntas.

**Prerrequisitos:** regresión lineal y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Se usará la noción de mecanismo de [C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md).

## 🧩 Conceptos clave

**Resultados potenciales.** Para cada villa existen dos mundos posibles: uno con camino y otro sin él. Los resultados potenciales son los valores que tomaría el resultado en cada uno, $Y_i(1)$ con camino e $Y_i(0)$ sin él, y el efecto sobre la villa es $Y_i(1)-Y_i(0)$. El problema fundamental es que solo ves uno de los dos términos. Comparar a la villa antes y después no resuelve eso, porque la villa de 1750 no es la villa de 1765 sin camino.

**Tendencias paralelas.** Es el supuesto central de diferencias en diferencias: que, sin el tratamiento, el resultado promedio de tratados y controles habría cambiado lo mismo. En fórmula, $E[Y_1(0)-Y_0(0)\mid \text{tratado}]=E[Y_1(0)-Y_0(0)\mid \text{control}]$. Es una afirmación sobre un mundo que no ocurrió. Que ambos grupos partan del mismo nivel no la garantiza, y que partan de niveles distintos no la impide: lo que importa es la *pendiente*.

**Instrumento.** Es una palanca externa: algo que mueve la causa que te interesa y que afecta al resultado solo a través de ella. Debe cumplir tres condiciones. Relevancia: mueve de verdad la causa. Independencia: es ajeno a los confusores. Exclusión: no tiene otro camino hacia el resultado. La lluvia como instrumento del precio del grano viola la exclusión si la lluvia también impide que la gente se junte en la plaza.

**Discontinuidad.** Si un umbral asigna el tratamiento (todas las villas de más de mil vecinos, por ejemplo), las villas que quedaron apenas a un lado y apenas al otro deberían parecerse en todo salvo en el tratamiento. El diseño estima el salto del resultado en el punto de corte, suponiendo que todo lo demás varía de manera continua allí. Si en el umbral salta todo, como cuando una frontera provincial coincide con una cordillera, no es creíble.

**Experimento natural.** Es un episodio en que la causa fue asignada, por razones que se pueden documentar, como si fuera al azar. Para sostener la etiqueta tienes que describir con fuentes cómo se asignó y argumentar que la asignación no dependió del resultado ni de sus determinantes; ese argumento, además, produce comprobaciones empíricas (Dunning, 2012). Una reforma adoptada por las provincias que la pidieron no lo es, aunque sus efectos se hayan estimado con un panel.

**Prueba de falsación.** Es una comprobación que debería salir nula si tu diseño es válido: aplicar el mismo estimador a una fecha anterior al tratamiento, a un resultado que no debería reaccionar, o a unidades que no pudieron ser tratadas. Si da un efecto, algo anda mal. Añadir controles hasta que el coeficiente principal no cambie no es una prueba de falsación.

## 📖 Desarrollo

### Origen intelectual

El antepasado canónico es John Snow. En su estudio del cólera en Londres explotó una circunstancia extraordinaria: dos compañías abastecían de agua a las mismas calles, a veces a casas contiguas, y una de ellas había trasladado su toma a un tramo del Támesis libre de aguas residuales. Los hogares no habían elegido su compañía pensando en el cólera, y la mortalidad difería enormemente entre ambos grupos (Snow, 1855). David Freedman usa ese trabajo como ejemplo de que la fuerza de la inferencia provino del conocimiento detallado del proceso de asignación y del trabajo de campo, mucho antes que de la técnica (Freedman, 1991).

En la economía y la ciencia política de fines del siglo XX, esa lógica se sistematizó en lo que Angrist y Pischke describen como un enfoque basado en el diseño: la credibilidad se decide por la fuente de variación, antes de estimar (Angrist y Pischke, 2009). Paralelamente, historiadores y científicos sociales defendieron la comparación deliberada de episodios históricos como experimentos naturales, un programa que tiene una muestra accesible en el volumen editado por Jared Diamond y James Robinson (Diamond y Robinson, 2010). Thad Dunning ofreció después el tratamiento metodológico más completo y, significativamente, uno de los más escépticos (Dunning, 2012).

### El problema fundamental

Para la villa $i$, el efecto del camino es $Y_i(1)-Y_i(0)$: lo que le pasó con camino menos lo que le habría pasado sin él. Nunca observamos ambos términos. Lo mejor que puede hacerse es estimar un promedio sobre un grupo, sustituyendo el término no observado por el comportamiento de otras unidades. La comparación ingenua entre tratados y controles se descompone así:

$$
E[Y\mid T]-E[Y\mid C]=\underbrace{E[Y(1)-Y(0)\mid T]}_{\text{efecto sobre los tratados}}+\underbrace{E[Y(0)\mid T]-E[Y(0)\mid C]}_{\text{sesgo de selección}}.
$$

El segundo sumando, el sesgo de selección, es la diferencia que habría existido entre los grupos aunque ninguno hubiera recibido el camino. En un experimento, la aleatorización lo hace cero en esperanza. En historia, cada diseño es una manera distinta de argumentar que ese término es cero, o que puede restarse.

### Cuatro diseños

```mermaid
flowchart TD
    A["Pregunta causal sobre el pasado"] --> B{"¿Qué tipo de variación existe?"}
    B -->|"Unas unidades cambian en una fecha y otras no"| C["Diferencias en diferencias"]
    B -->|"Algo ajeno desplaza la causa"| D["Variable instrumental"]
    B -->|"Un umbral asigna el tratamiento"| E["Discontinuidad"]
    B -->|"Un solo caso tratado y varios comparables"| F["Control sintético"]
    C --> G["Supuesto: tendencias paralelas"]
    D --> H["Supuesto: exclusión e independencia"]
    E --> I["Supuesto: continuidad en el umbral"]
    F --> J["Supuesto: la combinación seguiría ajustando"]
    G --> K["Pruebas de falsación"]
    H --> K
    I --> K
    J --> K
    B -->|"Ninguna de estas"| L["Describir y no hablar de efectos"]
```

El último nodo es parte del método. Muchas preguntas históricas importantes no tienen ninguna de esas variaciones disponibles, y la respuesta correcta es un estudio descriptivo bien hecho.

### Diferencias en diferencias

Con dos grupos y dos períodos, el estimador es

$$
\hat{\delta}=(\bar{Y}_{T,\text{después}}-\bar{Y}_{T,\text{antes}})-(\bar{Y}_{C,\text{después}}-\bar{Y}_{C,\text{antes}}).
$$

La primera resta elimina diferencias permanentes entre villas, como los efectos fijos de unidad de [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md). La segunda elimina lo que les pasó a todas, como los efectos fijos de tiempo. De hecho, con dos grupos y dos períodos, $\hat{\delta}$ es el coeficiente de la interacción «tratada por después» en un modelo de dos vías.

El supuesto de tendencias paralelas se refiere a un contrafactual y por tanto **no se puede probar**. Lo que se puede hacer es examinar si los grupos evolucionaban de manera paralela *antes*. Tendencias previas divergentes son mala noticia. Tendencias previas paralelas son buena noticia modesta: no garantizan que lo hubieran seguido siendo, y con pocos años ruidosos la prueba puede no detectar divergencias relevantes.

Hay tres amenazas adicionales que en historia aparecen todo el tiempo. La **anticipación**: si las villas sabían desde 1755 que vendría el camino, los comerciantes pueden haber cambiado su conducta antes. Los **efectos sobre los controles**: si el camino desvía grano desde las villas sin camino, estas empeoran por causa del tratamiento y la diferencia exagera el beneficio. Y la **adopción escalonada**: cuando distintas villas reciben el camino en años distintos y el efecto cambia con el tiempo, la regresión habitual de dos vías usa villas ya tratadas como controles y puede dar resultados muy engañosos. Callaway y Sant'Anna desarrollan estimadores que evitan esas comparaciones definiendo efectos por cohorte y período (Callaway y Sant'Anna, 2021).

### Variables instrumentales

Supón que queremos el efecto del **precio** sobre los motines y nos preocupa la causalidad inversa. Si las lluvias de primavera alteran la cosecha, y la cosecha el precio, podemos usar solo la parte de la variación del precio que proviene de la lluvia. Con un instrumento $Z$ (la lluvia), una causa $X$ (el precio) y un resultado $Y$ (los motines), el estimador simple es

$$
\hat{\beta}_{VI}=\frac{\operatorname{cov}(Z,Y)}{\operatorname{cov}(Z,X)},
$$

es decir, cuánto mueve $Z$ al resultado dividido por cuánto mueve $Z$ a la causa.

El ejemplo moderno más influyente en el estudio del conflicto es el de Miguel, Satyanath y Sergenti, que instrumentan el crecimiento económico de países africanos con la variación de las lluvias y encuentran que los choques negativos aumentan la probabilidad de conflicto civil (Miguel, Satyanath y Sergenti, 2004). El artículo es también el mejor lugar para aprender a criticar el diseño. La **exclusión** exige que la lluvia no afecte al conflicto por otra vía, y hay candidatas obvias: caminos intransitables, costo de movilizar combatientes, migración. La **relevancia** exige que el instrumento mueva la causa con fuerza; si la mueve poco, el denominador es pequeño y el estimador se vuelve inestable y sensible a cualquier violación menor de la exclusión.

Hay además una cuestión de interpretación. Angrist, Imbens y Rubin mostraron que, cuando los efectos difieren entre unidades y bajo una condición de monotonía, el estimador recupera el efecto promedio **para aquellas unidades cuya causa fue movida por el instrumento** (Angrist, Imbens y Rubin, 1996). El efecto de un alza de precio debida a una mala cosecha local puede no ser el efecto de un alza debida a una prohibición real o a una guerra. Para la economía moral de [C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md), esa diferencia es casi toda la teoría.

### Discontinuidades, incluidas las geográficas

Si una ordenanza obligó a mantener pósito a las villas de más de mil vecinos, las villas de 990 y de 1.010 vecinos deberían parecerse en todo salvo en el pósito. Comparar a ambos lados del umbral estima el efecto del pósito **cerca de ese umbral**, y no necesariamente para una ciudad de veinte mil.

Las amenazas propias son dos. La **manipulación**: si las villas podían declarar menos vecinos para eludir la obligación, habrá una acumulación sospechosa justo por debajo del corte y las de un lado no serán comparables con las del otro. Y la **flexibilidad funcional**: ajustando polinomios de grado alto a cada lado se puede fabricar un salto casi donde se quiera, razón por la cual Gelman e Imbens recomiendan no usarlos y preferir ajustes locales lineales o de bajo orden (Gelman y Imbens, 2019).

La versión geográfica usa una frontera administrativa como umbral. Es la favorita de la historia económica reciente y la más delicada. En una frontera pueden saltar a la vez muchas cosas; la posición de la frontera pudo elegirse precisamente por diferencias preexistentes; y las observaciones vecinas están correlacionadas en el espacio, de modo que los errores estándar convencionales pueden ser muy optimistas, problema al que se dedica [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

### Control sintético

A veces hay un solo caso tratado: una ciudad que liberalizó su comercio de granos en 1765 y ninguna otra. El control sintético construye un comparador a medida: un promedio ponderado de ciudades no tratadas, con pesos elegidos para que el promedio reproduzca la trayectoria de la ciudad tratada **antes** de la reforma. La brecha posterior entre ambas es la estimación. Abadie, Diamond y Hainmueller desarrollaron el método con el programa californiano de control del tabaco e incorporan una inferencia por placebos: se finge que cada ciudad del grupo de comparación fue la tratada y se pregunta si la brecha real es inusual (Abadie, Diamond y Hainmueller, 2010).

Exige un período previo largo y bien medido, condición exigente en historia preindustrial, y es vulnerable a choques propios del caso tratado que coincidan con la reforma.

### Seis preguntas para auditar

Ante cualquier artículo que anuncie un experimento natural, conviene contestar por escrito:

1. **¿Quién asignó el tratamiento, con qué información y con qué fines?** Si la respuesta no cita fuentes históricas, el argumento está incompleto.
2. **¿Qué otras cosas cambiaron en la misma fecha o en la misma frontera?** Lista concreta.
3. **¿Pasan las pruebas de falsación más obvias?** Fechas placebo, resultados placebo, equilibrio de variables anteriores al tratamiento.
4. **¿Pudieron moverse las unidades o la línea?** Migración selectiva, manipulación del umbral, frontera endógena.
5. **¿Cuántas unidades independientes hay realmente?** Veinte mil hogares a ambos lados de una sola frontera contienen mucha menos información de la que sugiere el número.
6. **¿Para quién vale el efecto?** Locales del umbral, unidades movidas por el instrumento, el caso único del control sintético.

## 🧮 Ejemplo trabajado

![Diferencias en diferencias con datos ficticios: las villas con camino bajan de 36 a 30 y a 15 por ciento de años con motín, las villas sin camino de 27 a 25 y a 22; el contrafactual es 27.](../../assets/diagramas/clases/C078-ejemplo.svg)

Formalicemos el caso de apertura con sus datos **ficticios**. La tabla da la proporción de años-villa con motín.

| | 1740–1749 | 1750–1759 | 1760–1769 |
|---|---|---|---|
| Doce villas con camino desde 1760 | 0,36 | 0,30 | 0,15 |
| Doce villas sin camino | 0,27 | 0,25 | 0,22 |

**Paso 1. Antes-después ingenuo.** En las villas con camino, $0{,}15-0{,}30=-0{,}15$. Quince puntos menos. Esta cifra atribuye al camino todo lo que cambió entre ambas décadas.

**Paso 2. Diferencias en diferencias.** En las villas sin camino, $0{,}22-0{,}25=-0{,}03$. Por tanto

$$
\hat{\delta}=-0{,}15-(-0{,}03)=-0{,}12.
$$

Bajo tendencias paralelas, el camino redujo en doce puntos la proporción de años con motín. El contrafactual implícito es que, sin camino, las villas tratadas habrían estado en $0{,}30-0{,}03=0{,}27$.

**Paso 3. Placebo temporal.** Aplicamos el mismo estimador a las dos décadas anteriores, cuando no había camino:

$$
\hat{\delta}_{\text{placebo}}=(0{,}30-0{,}36)-(0{,}25-0{,}27)=-0{,}06-(-0{,}02)=-0{,}04.
$$

Debería ser cercano a cero y es un tercio de la estimación principal. Las villas elegidas ya venían bajando más deprisa.

**Paso 4. Un supuesto alternativo.** Si suponemos que la divergencia previa de cuatro puntos por década habría continuado, la parte atribuible al camino es

$$
\hat{\delta}_{\text{ajustado}}=-0{,}12-(-0{,}04)=-0{,}08.
$$

**Paso 5. Un abanico de supuestos.** En lugar de elegir, declaramos cómo depende la conclusión de cuánto habría continuado la divergencia:

| Supuesto sobre la divergencia sin camino | Efecto estimado |
|---|---|
| Se habría detenido (tendencias paralelas) | −0,12 |
| Habría continuado a la mitad del ritmo | −0,10 |
| Habría continuado igual | −0,08 |
| Se habría duplicado | −0,04 |
| Se habría triplicado | 0,00 |

El efecto sigue siendo negativo salvo que la pacificación previa se hubiera acelerado al triple. Esa frase es defendible y discutible con fuentes: ¿hay en el archivo algo que sugiera que esas villas iban a calmarse tan deprisa por su cuenta?

**Paso 6. Volver a la asignación.** La última pregunta es documental. Si el expediente del camino muestra que el trazado lo fijó la topografía de un paso de montaña, el diseño gana mucho. Si muestra que el intendente escogió «los pueblos de gente quieta», la divergencia previa tiene nombre y el diseño pierde casi todo.

**Paso 7. Redactar.** «En datos ficticios de 24 villas, la apertura del camino se asocia con una caída relativa de 12 puntos en la proporción de años con motín bajo tendencias paralelas. Existe una divergencia previa de 4 puntos por década; si se hubiera mantenido, el efecto sería de 8 puntos. No se ha examinado el desvío de grano desde las villas sin camino, que exageraría la estimación».

## 💻 Práctica en código

El programa simula muchas provincias de cuarenta villas donde el efecto verdadero del camino es −0,10. En el primer mundo, el camino se sortea. En el segundo, se asigna preferentemente a villas que ya se estaban pacificando. En cada uno se calculan el antes-después, diferencias en diferencias y el placebo sobre los dos períodos previos.

```python
import random
import statistics as st

rng = random.Random(78)
EFECTO = -0.10

def provincia(asignacion):
    villas = []
    for _ in range(40):
        nivel = rng.uniform(0.28, 0.42)
        deriva = rng.gauss(-0.03, 0.035)      # cambio propio por decada
        villas.append([nivel, deriva])
    if asignacion == "sorteo":
        rng.shuffle(villas)
    else:                                      # el intendente elige 'gente quieta'
        villas.sort(key=lambda v: v[1] + rng.gauss(0, 0.03))
    out = []
    for i, (nivel, deriva) in enumerate(villas):
        tratada = i < 20
        serie = []
        for d in range(3):
            comun = -0.02 if d == 2 else 0.0
            efecto = EFECTO if tratada and d == 2 else 0.0
            serie.append(nivel + deriva * d + comun + efecto + rng.gauss(0, 0.025))
        out.append((tratada, serie))
    return out

def estimadores(datos):
    def media(grupo, d):
        return st.fmean(s[d] for t, s in datos if t == grupo)
    antes_despues = media(True, 2) - media(True, 1)
    did = antes_despues - (media(False, 2) - media(False, 1))
    placebo = (media(True, 1) - media(True, 0)) - (media(False, 1) - media(False, 0))
    return antes_despues, did, placebo

R = 3000
print(f"efecto verdadero del camino: {EFECTO:+.3f}")
for asignacion in ("sorteo", "intendente"):
    res = [estimadores(provincia(asignacion)) for _ in range(R)]
    ad, did, pl = (st.fmean(c) for c in zip(*res))
    dispersion = st.stdev(r[1] for r in res)
    print(f"\nasignacion por {asignacion}")
    print(f"  antes-despues en tratadas    {ad:+.3f}")
    print(f"  diferencias en diferencias   {did:+.3f}  (desviacion entre provincias {dispersion:.3f})")
    print(f"  placebo previo               {pl:+.3f}")
    print(f"  did menos placebo            {did - pl:+.3f}")
```

Lee la salida por mundos. Con sorteo, el antes-después exagera el efecto, porque le suma la pacificación general, mientras que diferencias en diferencias recupera aproximadamente −0,10 en promedio y el placebo ronda cero. Con el intendente, diferencias en diferencias exagera de manera sistemática y el placebo lo delata con un valor claramente negativo. En este mundo concreto, donde la deriva de cada villa es constante, restar el placebo devuelve el efecto verdadero.

No saques de ahí la regla de restar siempre el placebo. Funciona porque programamos una tendencia lineal que continúa igual. Tres extensiones lo muestran. Haz que la deriva de cada villa se detenga en la última década (multiplica por cero el cambio propio entre $d=1$ y $d=2$) y comprueba que ahora la corrección introduce sesgo. Haz que el camino desvíe grano y suba 0,05 la protesta en las villas sin camino, y observa qué estima diferencias en diferencias. Y reduce a ocho el número de villas para ver cuánto crece la dispersión entre provincias, es decir, cuánto puede equivocarse un estudio individual incluso con sorteo.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es teórico: cuando la asignación es verdaderamente ajena a los determinantes del resultado, estos diseños recuperan efectos causales bien definidos. Con el mismo grado de firmeza se sabe que varias prácticas frecuentes pueden producir resultados espurios, como los polinomios de orden alto en discontinuidades, las regresiones de dos vías con adopción escalonada y efectos cambiantes, y los instrumentos débiles.

En lo sustantivo hay una confianza moderada en que los choques económicos negativos aumentan el riesgo de violencia o protesta en economías agrarias. Hay resultados en esa dirección con diseños distintos, entre ellos choques climáticos y de precios. La magnitud varía mucho, y el signo puede depender de si el choque reduce el ingreso del trabajo o aumenta el valor de lo que se puede capturar.

Donde hay discusión abierta es en buena parte de la literatura de persistencia histórica, la que atribuye resultados actuales a instituciones o episodios de hace siglos mediante instrumentos o fronteras. La controversia sobre los orígenes coloniales del desarrollo se estudia en [C117](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md), y la crítica por autocorrelación espacial, en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

Hay dos cosas que un diseño limpio no da. No identifica el mecanismo: saber que el camino redujo los motines no dice si lo hizo abaratando el pan, facilitando el paso de tropas o permitiendo emigrar a los descontentos. Y no garantiza validez externa: un efecto local, en un umbral o en una provincia, es eso, y llevarlo a otro siglo es una hipótesis nueva.

## 🌎 Desde Chile y América Latina

Uno de los artículos de historia cuantitativa más citados de las últimas décadas es latinoamericano por su objeto. Melissa Dell estudió los efectos de largo plazo de la mita minera que obligaba a comunidades de una región de Perú y Bolivia a enviar trabajadores a Potosí y Huancavelica, con un diseño de discontinuidad geográfica en el borde del área sujeta a la obligación. Encontró menor consumo de los hogares y mayor desnutrición infantil en el lado de la mita, y propuso como canales la formación de haciendas, la provisión de bienes públicos y la conexión vial (Dell, 2010).

El artículo es un excelente ejercicio de auditoría con las seis preguntas. ¿Quién trazó la frontera y con qué criterios? ¿Eran parecidos ambos lados antes de la mita, en lo que puede saberse? ¿Qué otras instituciones coinciden con el borde? ¿Hubo migración selectiva para escapar de la obligación, que la historiografía andina documenta como fenómeno real? ¿Cuánta información independiente hay en un borde en el que las comunidades vecinas se parecen entre sí? El propio texto aborda varias de estas objeciones, y la discusión posterior ha insistido en otras. Leerlo junto con historiografía del virreinato es más formativo que leerlo solo.

Para la relación entre choques y violencia, Dube y Vargas ofrecen un diseño colombiano de gran claridad: comparan municipios con distinta especialización antes y después de movimientos en los precios internacionales, que Colombia no controla por entero. La caída del precio del café se asocia con más violencia en municipios cafeteros, y el alza del petróleo, con más violencia en municipios petroleros, lo que encaja con la distinción entre ingreso del trabajo y botín disputable (Dube y Vargas, 2013).

Para Chile hay candidatos a experimento natural que conviene mirar con escepticismo entrenado: la llegada escalonada del ferrocarril, la incorporación de provincias tras la Guerra del Pacífico, terremotos con intensidad variable en el territorio. Cada uno falla alguna de las seis preguntas de manera interesante. El trazado ferroviario respondió a intereses productivos; la anexión cambió todo a la vez; los terremotos son ajenos a la política, pero la capacidad de registrar sus consecuencias no lo es. [C115](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md) vuelve sobre el último.

## 🛠️ Taller y ejercicios

**Taller: el dictamen.** Imagina que te llega, como árbitro, el resumen de un manuscrito ficticio: «Usamos la frontera entre dos intendencias para mostrar que la existencia de pósitos municipales redujo los motines de subsistencia en 40 %. La intendencia oriental exigió pósitos desde 1745; la occidental no. Comparamos 300 villas a menos de cien kilómetros de la frontera, con un polinomio de quinto grado en la distancia». La frontera sigue un río navegable. Redacta un dictamen de dos páginas: contesta las seis preguntas de auditoría, ordena tres objeciones por gravedad, solicita tres análisis indicando qué resultado cambiaría tu recomendación y propone, si existe, un diseño alternativo con los mismos archivos.

**Ejercicio 1 (básico).** En villas tratadas, los motines por década pasan de 8 a 5; en villas de control, de 6 a 7. Calcula la estimación de diferencias en diferencias y escribe el contrafactual que supone.

<details>
<summary>Solución</summary>

$\hat{\delta}=(5-8)-(7-6)=-4$ motines por década. El contrafactual es que, sin tratamiento, las villas tratadas habrían subido 1 como los controles, hasta 9. El efecto es la distancia entre ese 9 imaginado y el 5 observado. Obsérvese que es mayor que la caída bruta de 3, porque se supone que lo «natural» era empeorar.

</details>

**Ejercicio 2 (básico-intermedio).** Un instrumento mueve el precio en 4 reales y, en la misma comparación, la probabilidad de motín en 0,06. Calcula el estimador de variables instrumentales. Si el instrumento tuviera además un efecto directo de 0,02 sobre la probabilidad de motín, ¿cuál sería el efecto verdadero del precio?

<details>
<summary>Solución</summary>

El estimador es $0{,}06/4=0{,}015$ por real. Si 0,02 de los 0,06 se deben a un canal directo, la parte que pasa por el precio es 0,04 y el efecto verdadero es $0{,}04/4=0{,}010$: el estimador lo exageraba en un 50 %. Con un instrumento más débil, que moviera el precio solo 1 real, el mismo canal directo de 0,02 sesgaría la estimación en 0,02 por real, cuatro veces más.

</details>

**Ejercicio 3 (intermedio).** Una ordenanza exige pósito a villas de 1.000 vecinos o más. En los padrones hay 61 villas que declaran entre 950 y 999 vecinos y 14 que declaran entre 1.000 y 1.049. ¿Qué sospechas y qué implica para el diseño?

<details>
<summary>Solución</summary>

Sin manipulación esperaríamos cantidades parecidas a ambos lados. La acumulación por debajo sugiere que las villas declaraban menos vecinos para eludir la obligación. Si las que lograron quedar por debajo son distintas, por ejemplo por tener cabildos más capaces o más reacios a la Corona, la comparación en el umbral está confundida. Se podría buscar una medida de población no manipulable, como bautizos parroquiales, y usar el umbral sobre esa medida, declarando que la asignación pasa a ser imperfecta.

</details>

**Ejercicio 4 (intermedio-avanzado).** Tres villas recibieron el camino en 1760, otras tres en 1780 y el efecto crece con los años: −0,02 por cada año desde la apertura, hasta −0,20. Explica por qué usar en 1780–1790 las villas de 1760 como control de las de 1780 sesga la estimación, e indica la dirección.

<details>
<summary>Solución</summary>

En 1780 las villas tratadas en 1760 llevan veinte años con camino. Si su efecto ya alcanzó el tope de −0,20, su trayectoria posterior es plana y sirven razonablemente; pero si el efecto siguiera creciendo, su resultado continuaría cayendo por causa del propio tratamiento. Al restar esa caída como si fuera la tendencia «sin tratamiento», se descontaría de más y el efecto estimado para las villas de 1780 quedaría atenuado hacia cero, o incluso con signo invertido. Por ejemplo, con un efecto sin tope de −0,02 anuales, ambas cohortes caerían al mismo ritmo después de 1780 y la comparación daría un efecto adicional nulo. La solución es usar como controles villas aún no tratadas o nunca tratadas.

</details>

**Ejercicio 5 (avanzado).** Quieres estimar el efecto de la carestía sobre los motines usando heladas tardías como instrumento. Escribe dos violaciones plausibles de la exclusión y, para cada una, una prueba de falsación que podría detectarla.

<details>
<summary>Solución</summary>

Primera: la helada destruye también viñas y huertas y reduce la demanda de jornaleros, de modo que afecta a los motines por el empleo. Prueba: estimar el efecto de la helada sobre los motines en villas que compran casi todo su grano fuera y cuyo empleo sí depende del cultivo local; si hay efecto sin movimiento del precio del pan, hay otro canal. Segunda: la helada induce a las autoridades a adoptar medidas preventivas, como distribución de socorros o refuerzo de guarniciones, antes de que suba el precio. Prueba: usar como resultado placebo la correspondencia del cabildo solicitando tropas o permisos de compra en las semanas posteriores a la helada y anteriores al alza; una respuesta fuerte indica un canal institucional propio.

</details>

## ⚠️ Errores frecuentes

**Llamar experimento natural a cualquier cambio.** Lo que hace natural al experimento es la asignación ajena al resultado, y eso se demuestra con fuentes. Una reforma pedida por los afectados no califica.

**Tratar la prueba de tendencias previas como certificado.** No detectar divergencia con pocos períodos ruidosos es evidencia débil. Informa la magnitud de la divergencia que habrías podido detectar.

**Usar el clima como instrumento sin discutir la exclusión.** El clima afecta a casi todo: movilidad, enfermedad, empleo, capacidad militar. La lista de canales alternativos debe aparecer en el texto.

**Ajustar polinomios altos en una discontinuidad.** Fabrican saltos. Se prefieren ajustes locales simples y se muestran para varios anchos de banda.

**Ignorar los efectos sobre los controles.** Grano, tropas y personas se mueven. Si el tratamiento de unos cambia la situación de otros, la comparación ya no mide lo que dice.

**Deducir el mecanismo del efecto.** El diseño identifica que algo tuvo consecuencias. Por qué las tuvo es otra pregunta, con su propia evidencia.

## ✅ Autoevaluación y rúbrica

Alguien te muestra un artículo que anuncia haber encontrado un «experimento natural». Antes de creerle, ¿qué le preguntarías? Escribe con tus palabras las preguntas y tu razón para cada una, y contrasta después con esto:

1. ¿Por qué el efecto causal sobre una villa concreta no es observable?
2. Enuncia el supuesto de tendencias paralelas sin usar fórmulas y explica por qué no se puede probar.
3. ¿Qué tres condiciones debe cumplir un instrumento y cuál es la más difícil de defender con material histórico?
4. ¿Qué identifica una discontinuidad y para qué población?
5. ¿Qué preguntarías primero sobre una frontera usada como experimento natural?
6. Describe un episodio histórico que te parezca un experimento natural y la mejor razón para pensar que no lo es.

El dictamen del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Proceso de asignación | 30 % | No lo examina | Pregunta quién trazó la frontera y por qué | Señala el río como diferencia que salta en el umbral |
| Supuesto central | 25 % | No lo nombra | Lo enuncia correctamente | Lo traduce a una comprobación ejecutable |
| Objeciones técnicas | 15 % | Genéricas | Detecta el polinomio de quinto grado | Propone la especificación alternativa |
| Pruebas solicitadas | 20 % | Sin criterio de decisión | Tres pruebas pertinentes | Cada una con el resultado que cambiaría el dictamen |
| Tono y claridad | 10 % | Descalifica | Profesional | Útil para que los autores mejoren el trabajo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El efecto causal compara lo que pasó con lo que habría pasado sin el cambio, y eso segundo nunca se observa.
> - Un experimento natural vale si lo que repartió el cambio no tenía que ver con el resultado.
> - Cada diseño descansa en un supuesto, como que los grupos habrían seguido tendencias parecidas.
> - Pasar una prueba con pocos datos no certifica el supuesto.
> - Si el cambio en unos afecta a los otros, la comparación se ensucia.
>
> **Si te quedas con una sola idea:** para hablar de causas necesitas explicar por qué les tocó a unos y no a otros.
>
> 💡 **Tip:** En cada ejemplo, hazte la misma pregunta: ¿quién decidió a quién le tocaba, y por qué?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Dunning, T. (2012). *Natural Experiments in the Social Sciences: A Design-Based Approach*. Cambridge University Press. — El texto central de la clase. Leer primero los criterios para evaluar la asignación como si fuera aleatoria.
- Snow, J. (1855). *On the Mode of Communication of Cholera*. John Churchill. — El experimento natural canónico. Leer la comparación entre compañías de agua.
- Freedman, D. A. (1991). *Statistical models and shoe leather*. Sociological Methodology. — Por qué el conocimiento del terreno sostiene la inferencia de Snow.
- Angrist, J. D., Pischke, J.-S. (2009). *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press. — Desarrollo de instrumentos, diferencias en diferencias y discontinuidades.
- Diamond, J., Robinson, J. A. (2010). *Natural Experiments of History*. Belknap Press of Harvard University Press. — Colección de estudios comparados. Leer preguntando en cuáles la asignación es defendible.
- Angrist, J. D., Imbens, G. W., Rubin, D. B. (1996). *Identification of causal effects using instrumental variables*. Journal of the American Statistical Association. — Qué efecto estima un instrumento cuando los efectos son heterogéneos.
- Miguel, E., Satyanath, S., Sergenti, E. (2004). *Economic shocks and civil conflict: An instrumental variables approach*. Journal of Political Economy. — Aplicación influyente del clima como instrumento. Leer la discusión de la exclusión.
- Callaway, B., Sant'Anna, P. H. C. (2021). *Difference-in-differences with multiple time periods*. Journal of Econometrics. — Estimación con adopción escalonada. Basta la introducción para entender el problema.
- Gelman, A., Imbens, G. (2019). *Why high-order polynomials should not be used in regression discontinuity designs*. Journal of Business & Economic Statistics. — Advertencia breve y directamente aplicable.
- Abadie, A., Diamond, A., Hainmueller, J. (2010). *Synthetic control methods for comparative case studies: Estimating the effect of California's tobacco control program*. Journal of the American Statistical Association. — El método para un caso tratado, con inferencia por placebos.
- Dell, M. (2010). *The persistent effects of Peru's mining mita*. Econometrica. — Discontinuidad geográfica en los Andes. Auditar con las seis preguntas.
- Dube, O., Vargas, J. F. (2013). *Commodity price shocks and civil conflict: Evidence from Colombia*. The Review of Economic Studies. — Choques externos con exposición diferencial y dos mecanismos de signo opuesto.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C077 · Inferencia bayesiana para datos históricos escasos](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C079 · Análisis de supervivencia: cuánto duran Estados y regímenes →](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
