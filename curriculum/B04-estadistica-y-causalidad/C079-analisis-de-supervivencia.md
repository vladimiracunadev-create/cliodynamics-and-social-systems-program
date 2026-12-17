<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C078 · Diseños cuasiexperimentales y experimentos naturales](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C080 · Autocorrelación espacial y el problema de Galton →](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C079 · Análisis de supervivencia: cuánto duran Estados y regímenes

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el tratamiento de duraciones censuradas está bien establecido; las afirmaciones sustantivas sobre envejecimiento de Estados o imperios dependen de cómo se fechan nacimientos y muertes, y siguen en discusión.

![Cinco gobiernos como líneas de vida: dos terminan durante la observación y tres seguían en pie por razones distintas cuando se dejó de mirar.](../../assets/diagramas/clases/C079.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De las preguntas sobre cuánto dura algo: un gobierno, una paz, un imperio. Tienen una trampa propia, y es que cuando cierras el estudio algunos casos todavía no terminan. La clase enseña a usar esos casos sin botarlos ni darlos por acabados.
>
> **Piénsalo así.** Quieres saber cuánto duran los celulares de tu familia. Si promedias solo los que ya se murieron, dejas fuera el de tu abuela, que lleva once años funcionando. Te va a salir que duran poco, justamente porque sacaste a los que duran mucho.
>
> **Al terminar vas a poder** analizar duraciones con casos que siguen abiertos y reconocer los sesgos típicos de las cifras de longevidad.
<!-- /intro -->

## 🏛️ Caso de apertura

Una estudiante quiere saber cuánto duraban en el cargo los intendentes de la provincia sintética. Reúne ocho mandatos, **ficticios**, con sus duraciones en años. Cinco terminaron en remoción: a los 2, 3, 5, 7 y 9 años. De los otros tres, uno seguía en funciones a los 3 años cuando se quema el archivo, otro seguía a los 6 cuando la provincia es suprimida por una reorganización administrativa y el tercero seguía a los 10 cuando termina el período de estudio.

Su primer cálculo es el promedio de los mandatos que vio terminar: $(2+3+5+7+9)/5=5{,}2$ años. Escribe: «Un intendente permanecía unos cinco años en el cargo».

Su director le señala que ha tirado tres mandatos, uno de ellos de diez años. Ella corrige: promedia los ocho, tomando las duraciones observadas como si fueran completas, y obtiene $45/8\approx 5{,}6$. El director le señala que ahora ha supuesto que el intendente que seguía en funciones a los diez años fue removido a los diez años, algo que sabe que es falso.

El tercer cálculo, el que aprenderemos hoy, da una duración **mediana** de 7 años. La diferencia con los dos anteriores no viene de datos nuevos. Viene de usar correctamente la frase «seguía en funciones cuando dejamos de mirar».

El problema escala. Imagina la misma operación hecha sobre una lista de Estados del mundo para concluir que «los Estados duran en promedio dos siglos». Los Estados que existen hoy no han terminado. Si se los excluye, el promedio describe solo a los que murieron, y si la lista tiene más Estados recientes, la proporción de vivos es mayor entre ellos, de modo que el sesgo será distinto según la época. Comparar la longevidad de los Estados antiguos con la de los modernos sin tratar la censura puede producir una «aceleración de la historia» perfectamente artificial.

## 🎯 Propósito

Los tres cálculos de la estudiante muestran que la pregunta «¿cuánto dura?» es más traicionera de lo que parece. Hay una familia entera de preguntas históricas cuya variable de interés es un tiempo de espera. ¿Cuánto dura un imperio? ¿Son más frágiles los Estados viejos? ¿Caen antes los gobiernos que enfrentan una carestía? ¿Cuántos años pasan entre una reforma fiscal y la siguiente rebelión? ¿Dura más la paz cuando hubo pacto?

Ninguna herramienta anterior del bloque trata la dificultad que tienen en común. Cuando cierras la observación, **algunos casos todavía no han terminado**: el régimen seguía en pie cuando se acaba la serie, el gobernador seguía en el cargo cuando se interrumpe el archivo, la paz continúa hoy. De esos casos sabes que duraron *al menos* cierto tiempo, y nada más. Descartarlos sesga las duraciones hacia abajo, porque eliminas justo a los longevos. Tratarlos como terminados también sesga. El análisis de supervivencia es el conjunto de métodos que aprovecha esa información parcial sin mentir sobre ella.

Al terminar podrás construir a mano una curva de Kaplan-Meier, que estima qué fracción sigue «viva» a cada edad aun con casos sin terminar, y leer un modelo de Cox, que relaciona esa duración con circunstancias como un año caro. Reconocerás además el sesgo de tiempo inmortal y podrás arbitrar una afirmación como «los imperios duran en promedio tantos años». Para la pregunta del trigo, el giro es este: además de contar motines, preguntaremos si el intendente tiene más probabilidad de ser removido después de un año caro.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Definir** evento, origen, escala temporal y censura para una pregunta histórica de duración.
2. **Calcular** a mano el estimador de Kaplan-Meier de la función de supervivencia y leer su mediana.
3. **Distinguir** función de supervivencia y función de riesgo, e interpretar riesgos constantes, crecientes y decrecientes.
4. **Interpretar** una razón de riesgos en un modelo de Cox y enunciar el supuesto de proporcionalidad.
5. **Identificar** censura informativa, truncamiento por la izquierda, sesgo de tiempo inmortal y riesgos en competencia.
6. **Programar** en Python una comparación entre estimadores ingenuos y Kaplan-Meier sobre regímenes sintéticos.
7. **Redactar** la ficha de fechado que debe acompañar a cualquier base de duraciones políticas.

**Prerrequisitos:** probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), diseños cuasiexperimentales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)). Ayudan el crecimiento exponencial de [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md) y los procesos estocásticos de [C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md).

## 🧩 Conceptos clave

**Evento.** Es el cambio de estado cuya espera quieres medir: la remoción, la caída, la ruptura de la paz. Para que cuente como evento necesitas una regla de codificación que permita a dos personas fechar el mismo término en el mismo año, por ejemplo «pérdida del control de la capital por más de doce meses». «La caída de Roma» no es todavía un evento operacional, porque nadie ha dicho qué hecho, de qué año, cuenta como caída.

**Censura por la derecha.** Ocurre cuando sabes que el evento no había ocurrido hasta cierta fecha, pero no cuándo ocurrió después, o si ocurrió. Cada unidad lleva así dos datos: la duración observada y un indicador de si terminó en evento. Un régimen cuya fecha de término solo se conoce dentro de un intervalo de veinte años es otra cosa: está censurado por intervalo y requiere un tratamiento distinto.

**Función de supervivencia.** Responde a la pregunta «¿qué fracción dura más de $t$ años?». Se escribe $S(t)=P(T>t)$, parte en 1 y nunca crece. Se indexa por la edad de cada unidad, no por el año calendario: la proporción de regímenes vivos en 1800 no es $S(t)$.

**Función de riesgo.** Mira la fragilidad en cada momento: entre quienes han llegado hasta $t$ sin que les ocurra el evento, ¿qué fracción lo sufre justo ahora? En tiempo discreto es $h(t)=P(T=t\mid T\ge t)$, eventos en $t$ divididos por unidades en riesgo en $t$. No la confundas con el hecho de que la mayoría termine joven: con riesgo constante, también muere joven la mayoría, simplemente porque hay más gente joven.

**Truncamiento por la izquierda.** Ocurre cuando una unidad solo entra en tu base si sobrevivió hasta cierta edad. Una base de Estados «que duraron al menos una generación» no es una muestra de Estados: está truncada, y calcular su longevidad como si no lo estuviera la infla. En la práctica, cada unidad tiene una edad de entrada mayor que cero y no debe contar en los conjuntos en riesgo anteriores.

**Sesgo de tiempo inmortal.** Surge cuando clasificas a una unidad según algo que le ocurrió *después* del origen y le atribuyes a esa clase todo el tiempo anterior (Suissa, 2008). Para pertenecer al grupo «los que adoptaron un código» hay que haber sobrevivido hasta adoptarlo. Comparar regímenes que convocaron un parlamento desde el primer día con los que nunca lo hicieron no tiene el problema; sí lo tiene comparar «los que alguna vez lo convocaron» con «los que nunca».

## 📖 Desarrollo

### Origen intelectual: de las tablas de vida a los regímenes

La idea de calcular la proporción de personas que llega viva a cada edad es tan antigua como la demografía: las tablas de vida del siglo XVII ya lo hacían, con fines que iban de la salud pública a la venta de rentas vitalicias. El salto decisivo para nuestro problema lo dieron Edward Kaplan y Paul Meier, que propusieron un estimador de la función de supervivencia capaz de incorporar observaciones incompletas sin suponer ninguna forma para la distribución (Kaplan y Meier, 1958). David Cox añadió en 1972 un modelo para relacionar el riesgo con covariables dejando sin especificar cómo varía el riesgo basal en el tiempo (Cox, 1972).

Ambos artículos nacieron pensando en pacientes y en fiabilidad industrial, y la ciencia política los adoptó para estudiar la duración de gabinetes, gobiernos, guerras y regímenes. El manual de Box-Steffensmeier y Jones es la puerta de entrada habitual para científicos sociales (Box-Steffensmeier y Jones, 2004). En paralelo, hubo una tradición de medir la vida de grandes unidades políticas: Rein Taagepera reconstruyó trayectorias de tamaño y duración de grandes entidades políticas a lo largo de milenios (Taagepera, 1997), y ese tipo de datos ha alimentado después análisis de supervivencia explícitos.

### El estimador de Kaplan-Meier

La idea cabe en una frase: **sobrevivir diez años es sobrevivir el primero, y después el segundo dado que se sobrevivió el primero, y así sucesivamente**. Es como cruzar un río por piedras: la probabilidad de llegar a la otra orilla es el producto de las probabilidades de no caer en cada piedra. Cada una de esas probabilidades condicionales puede estimarse con las unidades que estaban bajo observación en ese momento, incluidas las que más tarde quedarán censuradas.

Sean $t_1<t_2<\dots$ los tiempos en que ocurre algún evento, $d_j$ el número de eventos en $t_j$ y $n_j$ el número de unidades en riesgo justo antes, es decir, las que no han tenido el evento ni han sido censuradas todavía. El estimador es

$$
\hat{S}(t)=\prod_{t_j\le t}\left(1-\frac{d_j}{n_j}\right).
$$

Una unidad censurada a los 6 años forma parte de $n_j$ para todos los $t_j\le 6$, aportando la información de que sobrevivió esos riesgos, y desaparece de los denominadores posteriores sin contar nunca como evento.

La curva resultante es una escalera que baja en cada evento y se mantiene plana en las censuras. De ella se lee la **mediana**: el primer $t$ en que $\hat{S}(t)\le 0{,}5$. La media, en cambio, puede no estar identificada si las últimas observaciones están censuradas, porque depende de cuánto vivirían los sobrevivientes. Por eso en este campo se informa la mediana, o la supervivencia a horizontes fijos («el 40 % seguía en pie a los siete años»).

### La función de riesgo y lo que dice su forma

Muchas preguntas sustantivas son preguntas sobre la forma del riesgo.

Un **riesgo constante** significa que un régimen de doscientos años tiene la misma probabilidad de caer el año próximo que uno de veinte. Produce duraciones con distribución exponencial (o geométrica en tiempo discreto). Samuel Arbesman examinó las duraciones de una lista de imperios y encontró que se ajustaban razonablemente a una distribución exponencial, lo que es compatible con ausencia de envejecimiento (Arbesman, 2011).

Un **riesgo creciente** significa envejecimiento: algo se acumula que hace más frágiles a las unidades viejas, sea deuda, sobreproducción de élites ([C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md)), rigidez institucional o desgaste ecológico. Scheffer y coautores analizaron la duración de cientos de Estados premodernos y reportaron que el riesgo de término aumenta durante aproximadamente los dos primeros siglos y después se estabiliza, resultado que interpretan como evidencia de pérdida de resiliencia con la edad (Scheffer et al., 2023).

Un **riesgo decreciente** significa consolidación, o bien **heterogeneidad**. Esta segunda posibilidad es una trampa clásica. Si hay regímenes frágiles y regímenes robustos, cada uno con riesgo constante, los frágiles caen primero, la población sobreviviente se va enriqueciendo en robustos y el riesgo *agregado* baja con la edad, aunque ningún régimen individual se haya consolidado. De la forma del riesgo agregado no se infiere sin más lo que le pasa a una unidad cuando envejece.

Que dos análisis de duraciones políticas lleguen a formas distintas puede deberse a la historia, a la muestra o a las reglas de fechado. Por eso la sección sobre sesgos es la más larga.

### El modelo de Cox

Para preguntar si la carestía acelera la remoción de intendentes, el modelo de riesgos proporcionales escribe

$$
h(t\mid x)=h_0(t)\exp(\beta x),
$$

donde $h_0(t)$ es el riesgo basal, sin forma impuesta, y $x$ puede ser, por ejemplo, un indicador de año caro. La cantidad de interés es $\exp(\beta)$, la **razón de riesgos**. Un valor de 2 significa que, entre intendentes con la misma antigüedad en el cargo, el riesgo de remoción en un año caro es el doble que en uno corriente. (El riesgo basal es el que tendría un intendente en un año corriente.)

Tres notas de lectura. Primera: la razón de riesgos es relativa; duplicar un riesgo de 2 % anual y duplicar uno de 20 % son cosas muy distintas, así que conviene informar también el nivel basal. Segunda: el supuesto de **proporcionalidad** exige que esa razón sea la misma a lo largo de la duración; si la carestía es letal para un intendente recién llegado e inocua para uno con diez años de clientelas, el supuesto falla y hay que modelar la interacción con el tiempo. Tercera: las covariables pueden **cambiar en el tiempo**, y en historia casi todas lo hacen. Entonces cada mandato se parte en años-mandato, cada uno con su valor de $x$, lo que conecta directamente con los paneles de [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) y con sus advertencias sobre confusores variables.

### Los sesgos propios del pasado

El diagrama sigue la vida de una unidad política desde que existe hasta que entra en una tabla, y marca dónde se tuerce la duración.

```mermaid
flowchart TD
    A["Nace una unidad política"] --> B{"¿Llega a dejar registro?"}
    B -->|No| C["Nunca entra: truncamiento"]
    B -->|Sí| D{"¿Los historiadores le asignan un inicio?"}
    D -->|"Inicio retrospectivo"| E["Se cuenta desde que ya era exitosa"]
    D -->|"Inicio documentado"| F["Entra con edad conocida"]
    E --> G["Observación de su duración"]
    F --> G
    G --> H{"¿Cómo sale de la observación?"}
    H -->|Cae| I["Evento"]
    H -->|"Fin del estudio"| J["Censura no informativa"]
    H -->|"Se pierde el archivo por la crisis"| K["Censura informativa"]
    H -->|"Es absorbida pacíficamente"| L["Riesgo en competencia"]
```

Cinco problemas merecen nombre propio. Fíjate en que cada uno corresponde a una parte del diagrama.

**Truncamiento y fechado retrospectivo.** A menudo se fecha el nacimiento de un imperio en el momento en que ya es reconociblemente un imperio. Los años de precariedad quedan fuera, y también quedan fuera todos los proyectos que murieron en esos años. El resultado puede borrar la mortalidad infantil política y alterar la forma estimada del riesgo en las primeras edades, que es precisamente la zona de interés para la hipótesis de envejecimiento.

**Fechado de la muerte.** «¿Cuándo terminó?» suele tener varias respuestas separadas por décadas. Si los codificadores tienden a preferir fechas redondas o batallas famosas, aparecen picos espurios. Si tienden a extender la vida de Estados prestigiosos, aparece longevidad espuria. La base debe traer al menos una fecha temprana y una tardía, y el análisis debe repetirse con ambas.

**Censura informativa.** Kaplan-Meier supone que quien es censurado tenía el mismo riesgo futuro que quien sigue observado. Si el archivo se quema *porque* hubo una revuelta que terminará por derribar al intendente, la censura está correlacionada con el evento y el estimador es optimista. La pregunta a hacerse ante cada censura es por qué dejamos de ver.

**Riesgos en competencia.** Un régimen puede terminar por golpe, por conquista o por transición negociada, y el término por una vía impide el término por otra. Tratar las otras vías como censura y leer el complemento de Kaplan-Meier como «probabilidad de golpe» sobreestima esa probabilidad. Fine y Gray propusieron un modelo para la función de incidencia acumulada de una causa en presencia de las demás (Fine y Gray, 1999). Para regímenes autoritarios, la base de Geddes, Wright y Frantz codifica explícitamente los modos de término, y muestra cuánto cambia la historia al distinguirlos (Geddes, Wright y Frantz, 2014).

**Tiempo inmortal.** Supón la afirmación: «los Estados que adoptaron un código legal escrito duraron en promedio un siglo más». Para adoptar un código en su año ochenta, un Estado tuvo que vivir ochenta años. Esos ochenta años, durante los cuales era *imposible* que ese Estado muriera siendo del grupo «con código», se le acreditan al código. Aunque el código no haga nada, el grupo que lo adopta parecerá longevo. La solución es tratar la adopción como covariable que cambia en el tiempo: antes del código, el Estado aporta años al grupo sin código.

### Duración y supervivencia política como estrategia

Los gobernantes saben que pueden caer y actúan en consecuencia. Bueno de Mesquita y coautores construyeron una teoría general en torno a esa idea: el tamaño de la coalición que un gobernante necesita para mantenerse condiciona qué políticas adopta y cuánto dura (Bueno de Mesquita et al., 2003). Para el análisis empírico, la lección es incómoda: muchas covariables de interés, como el gasto en abasto o la presencia de tropas, son respuestas del gobernante a su propio riesgo percibido. Un intendente que se siente frágil compra grano. Si después observamos que los intendentes que compraron grano caen más, habremos medido su olfato. Es causalidad inversa en versión de duraciones, y se trata con los diseños de [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) o se declara.

## 🧮 Ejemplo trabajado

![Curva de Kaplan-Meier de ocho mandatos ficticios: baja por escalones a 0,875, 0,75, 0,60, 0,40 y 0,20 y cruza la mitad en el año 7.](../../assets/diagramas/clases/C079-ejemplo.svg)

Construyamos la curva de Kaplan-Meier para los ocho mandatos **ficticios** del caso de apertura. Ordenados, con un signo $+$ para los censurados, son:

$$
2,\; 3,\; 3^{+},\; 5,\; 6^{+},\; 7,\; 9,\; 10^{+}.
$$

Por convención, cuando un evento y una censura coinciden en el mismo año, se considera que la censura ocurre justo después del evento.

**Paso 1. Primer evento, año 2.** En riesgo hay 8 intendentes y cae 1. $\hat{S}(2)=1-1/8=0{,}875$.

**Paso 2. Segundo evento, año 3.** En riesgo hay 7, incluido el que será censurado ese mismo año. Cae 1. $\hat{S}(3)=0{,}875\cdot(1-1/7)=0{,}75$. Después sale el censurado, sin mover la curva.

**Paso 3. Tercer evento, año 5.** En riesgo quedan 5. Cae 1. $\hat{S}(5)=0{,}75\cdot(1-1/5)=0{,}60$. En el año 6 sale otro censurado.

**Paso 4. Cuarto y quinto eventos.** En el año 7 quedan 3 en riesgo y cae 1: $\hat{S}(7)=0{,}60\cdot(2/3)=0{,}40$. En el año 9 quedan 2 y cae 1: $\hat{S}(9)=0{,}40\cdot(1/2)=0{,}20$. El último sale censurado a los 10 años.

**Paso 5. La tabla y la mediana.**

| Año $t_j$ | En riesgo $n_j$ | Eventos $d_j$ | $1-d_j/n_j$ | $\hat{S}(t_j)$ |
|---|---|---|---|---|
| 2 | 8 | 1 | 7/8 | 0,875 |
| 3 | 7 | 1 | 6/7 | 0,750 |
| 5 | 5 | 1 | 4/5 | 0,600 |
| 7 | 3 | 1 | 2/3 | 0,400 |
| 9 | 2 | 1 | 1/2 | 0,200 |

La curva cruza 0,5 en el año 7: la duración mediana estimada es de siete años. Compárese con el 5,2 que daban los mandatos completos y el 5,6 que daba tratar las censuras como caídas.

**Paso 6. Ligar con la carestía.** En total hay 45 años-mandato y 5 remociones. Supongamos que 10 de esos años-mandato fueron caros y que 3 de las remociones ocurrieron en ellos. Las tasas brutas son

$$
\frac{3}{10}=0{,}30\quad\text{en años caros},\qquad \frac{2}{35}\approx 0{,}057\quad\text{en años corrientes},
$$

con una razón de tasas de 5,25. Bajo riesgo basal constante, esa razón es una estimación elemental de la razón de riesgos. Descansa sobre cinco eventos: si una sola de las tres remociones en años caros hubiera caído en un año corriente, las tasas serían 0,20 y 0,086 y la razón bajaría a 2,3.

**Paso 7. Redactar.** «En ocho mandatos ficticios, tres de ellos censurados, la duración mediana estimada es de siete años. Las remociones fueron más frecuentes en años-mandato caros (3 en 10) que corrientes (2 en 35), pero con cinco eventos la razón es extremadamente inestable. Una de las censuras, por supresión de la provincia, podría ser informativa si la reorganización respondió a desórdenes».

## 💻 Práctica en código

El programa hace dos experimentos. En el primero, genera regímenes sintéticos con duración mediana verdadera de unos 35 años y los observa durante una ventana que termina, de modo que muchos quedan censurados; compara tres estimadores de la mediana. En el segundo, demuestra el sesgo de tiempo inmortal: una «reforma» sin ningún efecto, adoptada en un año aleatorio, se evalúa de manera ingenua y de manera correcta.

```python
import math
import random
import statistics as st

rng = random.Random(79)

def km_mediana(datos):
    """datos: lista de (duracion, evento). Devuelve la mediana de Kaplan-Meier o None."""
    datos = sorted(datos, key=lambda d: (d[0], not d[1]))
    n, s = len(datos), 1.0
    for t, evento in datos:
        if evento:
            s *= 1 - 1 / n
            if s <= 0.5:
                return t
        n -= 1
    return None

riesgo = 0.02
verdad = math.log(0.5) / math.log(1 - riesgo)
solo, todos, km = [], [], []
censurados = 0
R, N = 1500, 200
for _ in range(R):
    datos = []
    for _ in range(N):
        dur = 1
        while rng.random() > riesgo:
            dur += 1
        ventana = rng.randint(5, 90)          # años que alcanzamos a observar
        evento = dur <= ventana
        censurados += not evento
        datos.append((min(dur, ventana), evento))
    solo.append(st.median(d for d, e in datos if e))
    todos.append(st.median(d for d, _ in datos))
    m = km_mediana(datos)
    if m is not None:
        km.append(m)

print(f"mediana verdadera: {verdad:5.1f} años   censurados: {100 * censurados / (R * N):4.1f} %")
print(f"  solo regimenes que terminaron:  {st.fmean(solo):5.1f}")
print(f"  censurados tratados como caida: {st.fmean(todos):5.1f}")
print(f"  Kaplan-Meier:                   {st.fmean(km):5.1f}")

# Tiempo inmortal: una reforma SIN efecto, adoptada en un año aleatorio
h = 0.03
con, sin = [], []
ev = {False: 0, True: 0}
exp = {False: 0, True: 0}
for _ in range(100_000):
    dur = max(1, math.ceil(math.log(1 - rng.random()) / math.log(1 - h)))
    adopcion = rng.randint(1, 120)
    reformo = dur > adopcion
    (con if reformo else sin).append(dur)
    antes = min(dur, adopcion)
    exp[False] += antes
    exp[True] += dur - antes
    ev[reformo] += 1

print("\nreforma sin ningun efecto")
print(f"  duracion media, alguna vez reformo: {st.fmean(con):5.1f} años")
print(f"  duracion media, nunca reformo:      {st.fmean(sin):5.1f} años")
print(f"  riesgo anual antes de reformar:     {100 * ev[False] / exp[False]:5.2f} %")
print(f"  riesgo anual despues de reformar:   {100 * ev[True] / exp[True]:5.2f} %")
```

Lee el primer bloque comparando con la primera línea. Descartar los regímenes que no terminaron subestima la mediana de manera severa. Tratar las censuras como caídas también la subestima. Kaplan-Meier la recupera de forma aproximada, usando exactamente los mismos datos.

El segundo bloque es el que conviene recordar. La reforma no hace absolutamente nada: el riesgo anual es el mismo por construcción. Sin embargo, los regímenes que «alguna vez reformaron» duran en promedio bastante más del doble que los que nunca lo hicieron, porque para reformar hay que seguir vivo. Cuando cada año se asigna al estado en que se vivió, las dos últimas líneas muestran riesgos prácticamente idénticos, cercanos al 3 %.

Tres extensiones. Haz que la censura sea informativa, censurando con probabilidad 0,5 los regímenes dos años antes de su caída, y observa qué le ocurre a Kaplan-Meier. Simula dos tipos de régimen con riesgos constantes de 0,01 y 0,08 y calcula el riesgo agregado por edad para ver la consolidación aparente. Y trunca la muestra excluyendo a todos los que duraron menos de 25 años para medir cuánto se infla la longevidad.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más seguro es que ignorar la censura sesga las estimaciones de duración y que clasificar unidades por sucesos posteriores al origen produce tiempo inmortal. Ambos resultados se demuestran, y no dependen del material histórico.

Con algo menos de seguridad se puede decir que las duraciones de las grandes unidades políticas son muy dispersas: muchas vidas cortas y algunas larguísimas. Por eso un «promedio de vida de los imperios» dice poco sobre cualquier imperio concreto.

Lo que sí se discute es si los Estados envejecen. Los resultados de riesgo más o menos constante y los de riesgo creciente en los primeros siglos vienen de muestras, reglas de fechado y unidades distintas. La hipótesis de pérdida de resiliencia es seria, y compite con explicaciones por selección, por heterogeneidad y por convenciones de datación. Se discute también qué cuenta como muerte de un Estado, y con ello casi cualquier cifra de longevidad: una secuencia de dinastías puede codificarse como una unidad larga o como varias cortas.

Hay dos conclusiones que estos resultados no respaldan. No sirven para pronosticar la vida restante de un Estado contemporáneo a partir de curvas de Estados premodernos, porque la extrapolación cruza tecnologías, sistemas internacionales y definiciones de soberanía. Y una razón de riesgos grande no identifica una causa de caída, porque las covariables políticas suelen ser respuestas anticipadas al propio riesgo.

## 🌎 Desde Chile y América Latina

La historia política latinoamericana es un campo natural para el análisis de supervivencia, y también un campo de minas para la definición del evento. Arturo Valenzuela llamó la atención sobre la frecuencia con que presidentes elegidos en la región no terminaron sus mandatos en las décadas posteriores a las transiciones democráticas (Valenzuela, 2004), y Aníbal Pérez-Liñán estudió cómo el juicio político se convirtió en una vía de término que removía gobernantes sin interrumpir el régimen (Pérez-Liñán, 2007).

Esa distinción es exactamente un problema de riesgos en competencia y de elección de unidad. Si el evento es «caída del presidente», una remoción por juicio político cuenta. Si el evento es «quiebre del régimen democrático», no cuenta, y ese año sigue sumando vida a la democracia. La misma década puede parecer de extrema inestabilidad o de notable persistencia según la columna que se llame «evento». Ninguna de las dos es la correcta en abstracto; la pregunta decide.

Para Chile, el ejercicio de fechado es instructivo. ¿Cuántos regímenes políticos ha habido desde 1810? Una codificación puede tratar 1833-1925 como una unidad larga de vigencia constitucional; otra partirla en 1891 por la guerra civil y el cambio en el equilibrio entre Ejecutivo y Congreso; el período 1924-1932 puede contarse como uno o como una ráfaga de unidades muy cortas. Las medianas de duración cambian de manera drástica entre esas codificaciones. Una tabla que muestre la misma curva bajo dos reglas de fechado enseña más que cualquier debate sobre la «excepcional estabilidad» chilena en abstracto.

Para el período colonial, los gobiernos de corregidores, intendentes y gobernadores ofrecen series con muchos más casos y con fechas de nombramiento relativamente bien documentadas. Ahí la censura informativa adopta formas reconocibles: muerte en el cargo, ascenso, juicio de residencia, supresión de la jurisdicción. Cada salida debe codificarse por separado antes de decidir cuáles son eventos de interés y cuáles riesgos en competencia.

## 🛠️ Taller y ejercicios

**Taller: la ficha de fechado.** Elige una secuencia de gobiernos o regímenes que puedas documentar con dos obras de referencia. Escribe reglas operacionales para fechar inicio, término y modo de término, y codifica doce casos. Unos días después, sin mirar tu primera versión, vuelve a codificar los mismos casos a partir de las reglas, y mide en cuántos difieren en más de dos años. Construye la curva de Kaplan-Meier con la codificación más temprana de los términos y con la más tardía, y redacta una ficha de fechado de una página que incluya reglas, casos dudosos y sensibilidad de la mediana. Rotula como ilustrativo cualquier dato que no hayas verificado en fuente. Si lo haces con otras personas, que cada una codifique por separado los mismos doce casos y comparen sus codificaciones.

**Ejercicio 1 (básico).** Cinco treguas ficticias duran 1, 4, $4^+$, 6 y $8^+$ años, donde $+$ indica que seguían vigentes al cierre. Calcula $\hat{S}(t)$ en cada tiempo de evento y la mediana.

<details>
<summary>Solución</summary>

En $t=1$: 5 en riesgo, 1 evento, $\hat{S}=0{,}80$. En $t=4$: 4 en riesgo (la censura a los 4 se cuenta después del evento), 1 evento, $\hat{S}=0{,}80\cdot 3/4=0{,}60$. En $t=6$: 2 en riesgo, 1 evento, $\hat{S}=0{,}60\cdot 1/2=0{,}30$. La curva cruza 0,5 en el año 6, que es la mediana estimada.

</details>

**Ejercicio 2 (básico-intermedio).** En una muestra ficticia de 100 dinastías, 40 terminan en su primer siglo y, de las 60 que entran en el segundo, 18 terminan durante ese siglo. Calcula el riesgo por siglo en cada tramo. ¿Está envejeciendo la dinastía típica?

<details>
<summary>Solución</summary>

El riesgo es $40/100=0{,}40$ en el primer siglo y $18/60=0{,}30$ en el segundo: decrece. No se sigue que ninguna dinastía se haya consolidado. Una mezcla de 50 dinastías frágiles con riesgo 0,60 y 50 robustas con riesgo 0,20 produciría 40 términos en el primer siglo (30 y 10) y dejaría 20 frágiles y 40 robustas; en el segundo caerían 12 y 8, es decir, 20 de 60, un riesgo de 0,33. La heterogeneidad sola genera una caída parecida con riesgos individuales constantes.

</details>

**Ejercicio 3 (intermedio).** Un modelo de Cox estima $\hat{\beta}=0{,}69$ para «año de carestía» en la remoción de gobernadores, con un riesgo basal de 4 % anual. Calcula la razón de riesgos y tradúcela a una frase para un historiador.

<details>
<summary>Solución</summary>

$\exp(0{,}69)\approx 1{,}99$: el riesgo aproximadamente se duplica. Una frase útil: «Entre gobernadores con la misma antigüedad, unos 4 de cada 100 eran removidos en un año corriente y unos 8 de cada 100 en un año de carestía». La frase conserva el nivel basal, sin el cual «se duplica» puede sugerir un peligro mucho mayor del que hubo, y no afirma que la carestía causara la remoción.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un manuscrito ficticio concluye: «Los reinos que emprendieron una reforma fiscal antes de su caída sobrevivieron en promedio 190 años, frente a 85 de los que nunca reformaron; la reforma prolonga la vida estatal». Escribe la objeción principal y el reanálisis que pedirías.

<details>
<summary>Solución</summary>

La clasificación usa un suceso posterior al origen, de modo que los años previos a la reforma son tiempo inmortal acreditado al grupo reformador. Además, los reinos que viven más tienen más oportunidades de reformar. Pediría tratar la reforma como covariable dependiente del tiempo, con cada reino aportando años-riesgo al grupo sin reforma hasta el año en que reforma, e informar la razón de riesgos resultante. Pediría también discutir la causalidad inversa: las reformas pueden emprenderse cuando el gobernante percibe peligro, lo que sesgaría en sentido contrario.

</details>

**Ejercicio 5 (avanzado).** De 100 regímenes ficticios observados diez años, sin censura intermedia, 30 terminan por golpe y 30 por transición negociada; todas las transiciones ocurren en los años 1 a 5 y todos los golpes en los años 6 a 10. Calcula la incidencia acumulada de golpe a diez años y compárala con el complemento de Kaplan-Meier obtenido tratando las transiciones como censura.

<details>
<summary>Solución</summary>

La incidencia acumulada de golpe es simplemente $30/100=0{,}30$. Si las 30 transiciones se tratan como censura, al llegar al año 6 quedan 70 en riesgo y caen por golpe 30, de modo que $\hat{S}(10)=40/70\approx 0{,}571$ y su complemento es 0,429. Ese 43 % estima la probabilidad de golpe en un mundo hipotético donde la transición negociada no existiera y los que transitaron hubieran tenido el mismo riesgo de golpe que los demás. No es la fracción de regímenes que terminó en golpe, que fue 30 %.

</details>

## ⚠️ Errores frecuentes

**Promediar solo los casos terminados.** Elimina a los longevos y produce vidas cortas por construcción. Con unidades recientes en la muestra, el sesgo puede fabricar tendencias históricas.

**Clasificar por lo que ocurrió después.** «Los que alguna vez hicieron X duraron más» es casi siempre tiempo inmortal. Cada año se asigna al estado en que se vivió.

**Leer la forma del riesgo agregado como biografía.** Un riesgo que baja puede ser pura selección de los robustos. La heterogeneidad no observada siempre es candidata.

**Tratar la censura como inocua sin preguntar por su causa.** Si dejamos de ver a la unidad por la misma crisis que la matará, el estimador es optimista.

**Mezclar modos de término.** Conquista, golpe y fusión pacífica tienen determinantes distintos. Juntarlos en «caída» puede cancelar efectos de signo opuesto.

**No publicar la regla de fechado.** Sin ella, ninguna cifra de longevidad es replicable. Es el equivalente, en este campo, de no publicar el código.

## ✅ Autoevaluación y rúbrica

Alguien afirma, muy seguro, que «los imperios duran en promedio doscientos años». Antes de contestarle, ordena tus ideas respondiendo con tus palabras a estas preguntas:

1. ¿Qué información aporta a la curva de Kaplan-Meier una unidad censurada a los seis años?
2. ¿Por qué se suele informar la mediana y no la media?
3. Describe cómo una población con riesgos individuales constantes puede mostrar un riesgo agregado decreciente.
4. ¿Qué es el tiempo inmortal? Inventa un ejemplo histórico distinto de los de la clase.
5. ¿Cuándo debe tratarse un modo de término como riesgo en competencia?
6. ¿Qué tres cosas pedirías antes de creer la frase «los imperios duran en promedio doscientos años»?

La ficha de fechado del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reglas operacionales | 30 % | Ambiguas | Permiten codificar sin consultar | Cubren inicio, término y modo de término |
| Desacuerdos | 20 % | No se miden | Contados por caso | Clasificados por su causa |
| Estimación | 20 % | Promedios ingenuos | Kaplan-Meier correcto | Curvas con fecha temprana y tardía |
| Censura | 15 % | No se discute | Cada censura con su razón | Evalúa cuáles pueden ser informativas |
| Alcance | 15 % | Conclusiones generales | Limitadas a la muestra | Explica qué cambiaría con otra unidad de análisis |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Primero hay que definir qué cuenta como el final, de modo que dos personas lo fechen igual.
> - Un caso que no ha terminado igual informa: sabes que duró al menos hasta ahí.
> - Promediar solo los terminados acorta artificialmente las duraciones.
> - Clasificar por algo que ocurrió después infla la vida de quienes alcanzaron a vivirlo.
> - Caer por conquista, por golpe o por fusión pacífica no es lo mismo.
>
> **Si te quedas con una sola idea:** los que todavía no terminan también son datos, y botarlos cambia la respuesta.
>
> 💡 **Tip:** Ante cualquier cifra de «cuánto dura», pregunta: ¿qué hicieron con los que seguían en pie?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Kaplan, E. L., Meier, P. (1958). *Nonparametric estimation from incomplete observations*. Journal of the American Statistical Association. — El estimador original. Leer la introducción y el primer ejemplo numérico.
- Cox, D. R. (1972). *Regression models and life-tables*. Journal of the Royal Statistical Society, Series B. — El modelo de riesgos proporcionales. Para uso aplicado, combinar con un manual.
- Box-Steffensmeier, J. M., Jones, B. S. (2004). *Event History Modeling: A Guide for Social Scientists*. Cambridge University Press. — Manual de referencia para ciencias sociales, con covariables dependientes del tiempo y riesgos en competencia.
- Suissa, S. (2008). *Immortal time bias in pharmacoepidemiology*. American Journal of Epidemiology. — Explicación clara del sesgo en otro campo. Traducir sus diagramas a un ejemplo político.
- Fine, J. P., Gray, R. J. (1999). *A proportional hazards model for the subdistribution of a competing risk*. Journal of the American Statistical Association. — Modelo para incidencia acumulada con riesgos en competencia.
- Arbesman, S. (2011). *The life-spans of empires*. Historical Methods: A Journal of Quantitative and Interdisciplinary History. — Análisis breve de duraciones imperiales. Leer preguntando de dónde salen las fechas.
- Taagepera, R. (1997). *Expansion and contraction patterns of large polities: Context for Russia*. International Studies Quarterly. — Reconstrucción de trayectorias de grandes entidades políticas. Útil para pensar el problema del fechado.
- Scheffer, M., van Nes, E. H., Kemp, L., et al. (2023). *The vulnerability of aging states: A survival analysis across premodern societies*. Proceedings of the National Academy of Sciences. — Argumento a favor del envejecimiento estatal. Leer primero la construcción de la muestra.
- Geddes, B., Wright, J., Frantz, E. (2014). *Autocratic breakdown and regime transitions: A new data set*. Perspectives on Politics. — Base de regímenes autoritarios con modos de término codificados.
- Bueno de Mesquita, B., Smith, A., Siverson, R. M., Morrow, J. D. (2003). *The Logic of Political Survival*. MIT Press. — Teoría de la supervivencia de gobernantes. Leer preguntando qué covariables son endógenas al riesgo.
- Valenzuela, A. (2004). *Latin American presidencies interrupted*. Journal of Democracy. — Panorama de mandatos interrumpidos en la región.
- Pérez-Liñán, A. (2007). *Presidential Impeachment and the New Political Instability in Latin America*. Cambridge University Press. — Estudio de una vía de término que separa la caída del gobierno de la caída del régimen.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C078 · Diseños cuasiexperimentales y experimentos naturales](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C080 · Autocorrelación espacial y el problema de Galton →](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
