<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C016 · Normalización e índices](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C018 · Matrices y redes sociales →](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C017 · Desigualdad y concentración

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la curva de Lorenz, el coeficiente de Gini y las familias de Theil y Atkinson tienen propiedades matemáticas conocidas; las series históricas de desigualdad a las que se aplican tienen grados de fiabilidad muy diversos.

![Dos curvas de Lorenz de reparto de tierra entre cinco familias, X e Y, que se cruzan: Y es peor para la familia más pobre y X concentra más en la familia más rica.](../../assets/diagramas/clases/C017.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se mide la desigualdad, que no es una sola cosa. Importa distinto si preguntas por lo lejos que está el 1 % de arriba o por cuánta gente está muy abajo. La clase presenta la curva de Lorenz, el Gini y otras medidas, y te ayuda a elegir según la pregunta.
>
> **Piénsalo así.** Dos grupos de amigos piden pizzas. En uno, una persona se come la mitad de todo; en el otro, la mitad del grupo come harto y la otra mitad poco. Los dos repartos son desiguales, pero no de la misma manera.
>
> **Al terminar vas a poder** leer una curva de Lorenz, calcular e interpretar un Gini y escoger la medida de desigualdad que responde a tu pregunta.
<!-- /intro -->

## 🏛️ Caso de apertura

Un historiador encuentra en el archivo de Puerto Ejemplo —la ciudad **ficticia** del bloque— un padrón de contribuciones de 1875 y, un siglo después, una encuesta municipal de ingresos de 1975. Para que el caso quepa en una página, trabajaremos con diez hogares representativos de cada fecha, cada uno equivalente a la décima parte de la ciudad. Todos los valores son inventados.

| Hogar | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ingreso 1875 (ficticio, pesos de la época) | 40 | 50 | 50 | 60 | 70 | 80 | 90 | 120 | 240 | 1.200 |
| Ingreso 1975 (ficticio, pesos de la época) | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 1.100 | 1.500 | 3.200 |

El historiador escribe tres frases para la introducción de su libro. Primera: en 1975 la brecha entre el hogar más rico y el más pobre era de 2.900 pesos, contra 1.160 en 1875, de modo que la desigualdad se había más que duplicado. Segunda: en 1875 el hogar más rico recibía treinta veces lo que el más pobre y en 1975 algo menos de once, de modo que la desigualdad había caído a un tercio. Tercera: en ambas fechas la mitad inferior de la ciudad recibía mucho menos de la mitad del ingreso, de modo que Puerto Ejemplo fue siempre una ciudad desigual.

La primera frase compara diferencias absolutas, en unidades monetarias que además no son comparables entre fechas sin deflactar. La segunda compara razones entre dos hogares y es ciega a lo que ocurre con los otros ocho. La tercera es verdadera y es compatible con cualquier tendencia.

Su editora le pide «un solo número por fecha». Él calcula el coeficiente de Gini y obtiene 0,611 para 1875 y 0,378 para 1975. Ahora la historia parece simple. Antes de aceptarla, anota qué le preguntarías. Algunas preguntas posibles: ¿quién no figura en un padrón de contribuciones de 1875?, ¿la encuesta de 1975 capturó al hogar más rico o ese hogar se negó a contestar?, ¿«ingreso» significa lo mismo en ambos documentos? Al final de la clase verás que una sola respuesta desfavorable a la segunda pregunta puede borrar buena parte de la caída.

## 🎯 Propósito

Lo que pidió la editora, «un solo número por fecha», es más difícil de conceder de lo que parece, porque la desigualdad no es una cantidad: es una propiedad de un reparto completo. Para convertirla en un número hay que decidir qué parte de ese reparto te importa más, y esa decisión tiene consecuencias. La cliodinámica le da a la desigualdad un lugar central: la teoría estructural-demográfica la conecta con salarios, élites y crisis; la historia económica la usa para discutir colonialismo, industrialización y guerras; el debate público la invoca para explicar casi cualquier estallido.

La pregunta práctica de esta clase es **qué medida usar para qué pregunta**. Si tu hipótesis es que una élite pequeña acumuló recursos hasta capturar el Estado, lo que importa es cuánto se lleva el 1 % de arriba, y el Gini quizá sea una mala elección. Si tu hipótesis es que la mitad más pobre perdió capacidad de subsistir, puede que ni el Gini ni la cima se muevan mientras ocurre lo relevante. Y si lo que quieres saber es cuánto de la desigualdad de una ciudad separa a sus barrios y cuánto divide a los vecinos entre sí, necesitas una medida que se pueda descomponer.

Vas a aprender a dibujar una curva de Lorenz y calcular un Gini a mano, a leer participaciones por tramos y a aplicar los índices de Theil y de Atkinson, sabiendo qué reglas cumple cada uno. Pero la habilidad central es otra: reconocer los casos en que dos medidas razonables dan respuestas opuestas a la pregunta de si la desigualdad subió. No son rarezas; ocurren cada vez que dos curvas de Lorenz se cruzan.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Construir** la curva de Lorenz de una distribución pequeña y leer en ella participaciones acumuladas.
2. **Calcular** el coeficiente de Gini por la fórmula de datos ordenados y verificarlo por una segunda vía.
3. **Comprobar** el principio de transferencias y la invariancia de escala sobre ejemplos numéricos.
4. **Descomponer** un índice de Theil en desigualdad entre grupos y dentro de grupos.
5. **Interpretar** el índice de Atkinson para distintos grados de aversión a la desigualdad.
6. **Identificar** un cruce de curvas de Lorenz y explicar por qué impide un ordenamiento único.
7. **Evaluar** una serie histórica de desigualdad preguntando por unidad, concepto de ingreso, fuente y cobertura de la cima.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)) y la lógica de la agregación vista en [C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md). Se usan sumatorias y logaritmos naturales. La medición sustantiva de pobreza, desigualdad y movilidad se desarrolla en [C033](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md).

## 🧩 Conceptos clave

**Curva de Lorenz.** Imagina que formas a toda la población en una fila, del que menos gana al que más gana, y vas preguntando: «los primeros 10 % de la fila, ¿qué fracción del ingreso total reciben?». La curva de Lorenz es la respuesta a esa pregunta para cada tramo de la fila: asigna a cada fracción $p$ de la población (ordenada de menor a mayor ingreso) la fracción $L(p)$ del ingreso total que recibe, y se dibuja uniendo los puntos desde $(0,0)$ hasta $(1,1)$. Si todos ganaran lo mismo, sería la diagonal; cuanto más se curva hacia abajo, más desigual es el reparto. No debes confundirla con un gráfico del ingreso medio por decil: ese no acumula, y conserva las unidades monetarias.

**Coeficiente de Gini.** Es el doble del área entre la diagonal de la igualdad y la curva de Lorenz: un número que vale 0 con igualdad perfecta y se acerca a 1 cuando una persona se lleva todo en una población grande. Otra manera de entenderlo, equivalente, es como la diferencia promedio entre los ingresos de dos personas elegidas al azar, dividida por el doble del ingreso medio. Un Gini de 0,40 no significa que el 40 % de la población sea pobre ni que el 40 % del ingreso esté mal asignado.

**Participación de cima.** Se calcula con una pregunta mucho más directa: ¿qué fracción del total recibe el 10 % o el 1 % de arriba? En la curva de Lorenz es $1 - L(1-q)$ para el grupo superior de tamaño $q$. Ojo con las cifras sueltas: la fortuna de la persona más rica de la ciudad no es una participación de cima mientras no la dividas por la riqueza total y declares qué fracción de la población representa esa persona.

**Principio de transferencias.** Es una regla de sentido común, asociada a Pigou y Dalton: si pasas plata de alguien más rico a alguien más pobre sin que se inviertan sus posiciones, la desigualdad no puede aumentar. Para comprobarlo en una medida calculas su valor antes y después de la transferencia, dejando fijos el total y el número de personas. No todas las medidas la cumplen: la razón entre el percentil 90 y el percentil 10 no cambia si la transferencia ocurre por completo por encima del percentil 90, de modo que no la satisface en sentido estricto.

**Descomponibilidad.** Es la propiedad de poder escribir la desigualdad total como la suma de dos partes: la que hay entre grupos (por ejemplo, entre barrios) y un promedio ponderado de la que hay dentro de cada grupo. Funciona para una partición donde cada persona pertenece a un solo grupo, y en las medidas que la cumplen, ambos términos suman exactamente el total. El Gini no se descompone así en general: cuando los rangos de ingreso de los grupos se solapan, queda un residuo.

**Concentración.** Es el grado en que un total se reúne en pocas unidades, sean personas o no: tierra en pocas haciendas, exportaciones en pocos productos, cargos en pocas familias. Puede medirse con participaciones, con Gini o con el índice de Herfindahl, que suma los cuadrados de las participaciones individuales. Siempre hay que decir *entre quiénes* se mide: dos propietarios con el 50 % de la tierra cada uno forman un reparto perfectamente igual entre propietarios y extremadamente concentrado si lo miras respecto de toda la población.

## 📖 Desarrollo

### Origen intelectual: medir el reparto

A fines del siglo XIX, Vilfredo Pareto observó que las colas superiores de las distribuciones de ingreso de varios países seguían una regularidad matemática parecida y la discutió en su curso de economía política (Pareto, 1896). Esa línea, centrada en la forma de la distribución entre los ricos, se retoma en [C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md).

La herramienta gráfica llegó poco después. Max Otto Lorenz, insatisfecho con comparaciones basadas en cuántas personas superaban cierto umbral de riqueza —que dan resultados engañosos cuando cambian la población o la riqueza total—, propuso acumular población y riqueza y dibujar una contra otra (Lorenz, 1905). Corrado Gini desarrolló por una vía distinta la diferencia media entre observaciones como medida de variabilidad (Gini, 1912), y ambas construcciones resultaron ser dos caras de lo mismo.

La siguiente gran pregunta fue normativa. Anthony Atkinson mostró en 1970 que toda medida de desigualdad incorpora, lo declare o no, un juicio sobre bienestar social, y propuso hacerlo explícito mediante un parámetro de aversión a la desigualdad (Atkinson, 1970). Casi en paralelo, Henri Theil había introducido desde la teoría de la información una medida con la propiedad de descomponerse limpiamente por grupos (Theil, 1967). La síntesis de manual de toda esta familia, con sus axiomas y sus trampas, está en la obra de Frank Cowell (Cowell, 2011).

En historia económica, el programa de extender estas medidas hacia atrás ha crecido mucho. Branko Milanovic, Peter Lindert y Jeffrey Williamson reunieron tablas sociales de sociedades preindustriales y propusieron comparar la desigualdad observada con la máxima posible dado el nivel de ingreso (Milanovic et al., 2011). Guido Alfani ha sintetizado la evidencia preindustrial, buena parte de ella basada en registros fiscales europeos de riqueza (Alfani, 2021). Walter Scheidel convirtió esas series en una tesis fuerte sobre el papel de la violencia y la catástrofe en la compresión de la desigualdad (Scheidel, 2017), tesis que se audita en [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md).

### Mecanismo: de la distribución al número

Todo índice de desigualdad es una compresión. Se parte de $n$ números y se termina con uno, de modo que distribuciones muy distintas tienen que compartir valor. El diagrama muestra el recorrido y los puntos en que se pierde información.

```mermaid
flowchart TD
    A["Recursos en el mundo"] --> B["Concepto: ingreso, riqueza o consumo"]
    B --> C["Unidad: persona, hogar o contribuyente"]
    C --> D["Fuente: padrón, encuesta o registro fiscal"]
    D --> E{"¿Cubre la cima y la base?"}
    E -->|"No"| F["Acotar o corregir antes de medir"]
    E -->|"Sí"| G["Distribución ordenada"]
    F --> G
    G --> H["Curva de Lorenz"]
    H --> I{"¿Las curvas a comparar se cruzan?"}
    I -->|"No"| J["Todas las medidas estándar coinciden en el orden"]
    I -->|"Sí"| K["El orden depende de la medida"]
    K --> L["Elegir medida según la hipótesis y reportar otra"]
```

El nodo I contiene el resultado teórico más útil de la clase. Si la curva de Lorenz de una distribución está en todos sus puntos por encima de la de otra, la primera es menos desigual según **cualquier** medida que cumpla cuatro condiciones razonables: que no cambie al multiplicar todos los ingresos por un mismo número (invariancia de escala), que no importe *quién* es cada persona sino solo cuánto gana (anonimato), que no cambie si se duplica la población con la misma distribución (invariancia ante réplicas) y que respete el principio de transferencias. No hace falta discutir qué índice usar. Si, en cambio, las curvas se cruzan, existen índices igualmente respetables que ordenan las dos distribuciones de manera opuesta. La recomendación práctica se sigue sola: **dibuja las curvas antes de calcular índices**.

### Medición: Lorenz, Gini y participaciones

Sean $x_1 \leq x_2 \leq \dots \leq x_n$ los ingresos ordenados y $S = \sum_i x_i$ el total. Los puntos de la curva de Lorenz son

$$
L(k/n) = \frac{1}{S}\sum_{i=1}^{k} x_i, \qquad k = 0, 1, \dots, n.
$$

El coeficiente de Gini puede calcularse de tres maneras equivalentes. Por definición, con todos los pares:

$$
G = \frac{\sum_i\sum_j |x_i - x_j|}{2n^2\mu},
$$

donde $\mu = S/n$. Con datos ordenados, mucho más rápido a mano:

$$
G = \frac{2\sum_{i=1}^{n} i\,x_i}{nS} - \frac{n+1}{n}.
$$

Y geométricamente, como uno menos el doble del área bajo la curva de Lorenz, calculada por trapecios. Tener dos vías permite verificar.

Conviene conocer cuatro propiedades. El Gini es **invariante a la escala**: multiplicar todos los ingresos por diez, o cambiar de moneda, no lo altera. No es invariante a sumar una cantidad fija a todos: un bono igual para cada hogar lo reduce. Con $n$ unidades su valor máximo es $(n-1)/n$, de modo que en muestras pequeñas no puede llegar a 1 y comparar Ginis de grupos de diez y de diez mil personas requiere cautela. Y requiere ingresos no negativos y media positiva; con riqueza neta, donde puede haber deudas, puede superar 1 y pierde su interpretación habitual.

Su sensibilidad también tiene una estructura. El efecto de una transferencia pequeña entre dos unidades es proporcional a **la diferencia entre sus posiciones en el ordenamiento**, no a la diferencia entre sus ingresos. Mover un peso del hogar décimo al primero tiene el mismo efecto sobre el Gini tanto si el hogar décimo gana el doble que el primero como si gana mil veces más, mientras los rangos sean los mismos. Por eso el Gini puede moverse poco ante un enriquecimiento espectacular de una cima muy estrecha.

Las participaciones por tramos complementan esa ceguera. La del 10 % superior, la del 1 % superior y la de la mitad inferior suelen contar juntas casi todo lo que un historiador necesita. Su debilidad es la inversa: ignoran todo lo que ocurre dentro de cada tramo.

### Variantes: Theil y Atkinson

El índice de Theil viene de la teoría de la información y compara, para cada persona, su ingreso con el promedio: quien gana exactamente el promedio aporta cero, y quien gana mucho más o mucho menos aporta algo positivo. La fórmula es

$$
T = \frac{1}{n}\sum_{i=1}^{n} \frac{x_i}{\mu}\ln\frac{x_i}{\mu},
$$

con la convención de que un ingreso cero aporta cero. Vale 0 con igualdad y alcanza $\ln n$ cuando una unidad lo recibe todo. Su virtud principal es la descomposición. Si la población se parte en grupos $g$, con participación en el ingreso $s_g$, media $\mu_g$ e índice interno $T_g$,

$$
T = \underbrace{\sum_g s_g \ln\frac{\mu_g}{\mu}}_{\text{entre grupos}} + \underbrace{\sum_g s_g T_g}_{\text{dentro de grupos}}.
$$

Para preguntas cliodinámicas esta identidad es valiosa. Una hipótesis sobre competencia entre élites predice aumento de la desigualdad *dentro* del tramo superior; una hipótesis sobre centralismo predice aumento *entre* la capital y las provincias; una hipótesis étnica, *entre* grupos definidos por origen. Con un Gini nacional, las tres son indistinguibles: todas harían subir el mismo número.

El índice de Atkinson hace explícito el juicio normativo. Para un parámetro de aversión $\varepsilon > 0$, $\varepsilon \neq 1$,

$$
A_\varepsilon = 1 - \frac{1}{\mu}\left(\frac{1}{n}\sum_i x_i^{1-\varepsilon}\right)^{1/(1-\varepsilon)},
$$

y para $\varepsilon = 1$ es uno menos el cociente entre la media geométrica y la aritmética. Su lectura es elegante. Un $A = 0{,}30$ significa que un ingreso total 30 % menor, repartido por igual, produciría el mismo bienestar social que la distribución actual, **dado ese $\varepsilon$**. Con $\varepsilon$ bajo, la medida atiende sobre todo a la parte alta; con $\varepsilon$ alto, se vuelve muy sensible a lo que ocurre en la base. Calcular $A$ con dos o tres valores del parámetro es una forma económica de detectar cruces.

Existe además toda una familia de medidas de concentración aplicables a totales que no son ingresos personales. El índice de Herfindahl, $H = \sum_i p_i^2$, tiene una traducción intuitiva: $1/H$ es el «número efectivo» de unidades. Si tres familias controlan el 60 %, el 30 % y el 10 % de los asientos de un cabildo, $H = 0{,}46$ y el cabildo se comporta, en ese sentido, como uno de poco más de dos familias iguales.

### Frontera: la desigualdad que no está en la fuente

Con datos históricos, el error de la elección del índice suele ser pequeño al lado del error de la fuente. Hay cuatro problemas recurrentes.

El primero es **la cima ausente**. Las encuestas de hogares capturan mal a los hogares más ricos, por falta de respuesta y por subdeclaración. Cuando se combinan con registros tributarios, las estimaciones de concentración pueden subir de forma sustancial. El trabajo de Flores, Sanhueza, Atria y Mayer para Chile es un ejemplo directamente relevante (Flores et al., 2020).

El segundo es **la base ausente**. Un padrón fiscal registra a quien paga. Si la mitad de la población está por debajo del umbral imponible, o es indígena, esclavizada o itinerante, el Gini del padrón es el Gini de los contribuyentes. Tratar a los ausentes como ceros exagera; ignorarlos puede atenuar mucho. Lo honesto suele ser calcular cotas, con supuestos mínimos y máximos sobre su ingreso.

El tercero es **el concepto**. Riqueza, ingreso y consumo tienen distribuciones muy distintas, por lo general en ese orden de mayor a menor desigualdad. Una serie que empalma inventarios sucesorios del siglo XVIII con encuestas de ingreso del siglo XX produce una tendencia que puede ser enteramente un artefacto del empalme.

El cuarto es **la reconstrucción por tablas sociales**. Cuando no hay microdatos, se estima el número de personas en cada clase y su ingreso medio. El método asigna a todos los miembros de una clase el mismo ingreso, con lo que omite la desigualdad interna y tiende a subestimar la total, además de heredar cada supuesto del compilador (Milanovic et al., 2011). Esas estimaciones son valiosas, y deben citarse con su método al lado.

## 🧮 Ejemplo trabajado

![Tres franjas con el ingreso de diez hogares: en 1875 el más rico recibe 60 % (Gini 0,611), en 1975 recibe 32 % (Gini 0,378) y, si ese hogar declaró un tercio de lo que ganaba, recibe 59 % (Gini 0,582).](../../assets/diagramas/clases/C017-ejemplo.svg)

Calculemos a mano la desigualdad de Puerto Ejemplo en 1875 y 1975 con los diez hogares **ficticios** del caso de apertura.

**Paso 1. Ordenar y acumular.** Los ingresos de 1875 ya están ordenados y suman 2.000; los de 1975 suman 10.000. Se acumulan y se divide por el total.

| Población acumulada | 10 % | 20 % | 30 % | 40 % | 50 % | 60 % | 70 % | 80 % | 90 % | 100 % |
|---|---|---|---|---|---|---|---|---|---|---|
| $L(p)$ en 1875 | 2,0 % | 4,5 % | 7,0 % | 10,0 % | 13,5 % | 17,5 % | 22,0 % | 28,0 % | 40,0 % | 100 % |
| $L(p)$ en 1975 | 3 % | 7 % | 12 % | 18 % | 25 % | 33 % | 42 % | 53 % | 68 % | 100 % |

**Paso 2. Comprobar si hay cruce.** En los nueve puntos interiores, la curva de 1975 está por encima de la de 1875. No hay cruce: **toda medida estándar dirá que la distribución de 1975 es menos desigual**. Esta comprobación vale más que cualquier índice individual. Se refiere, por supuesto, a estos números tal como están registrados.

**Paso 3. Gini de 1875 por la fórmula ordenada.** Se multiplica cada ingreso por su posición y se suma:

$$
\sum_i i x_i = 40 + 100 + 150 + 240 + 350 + 480 + 630 + 960 + 2.160 + 12.000 = 17.110.
$$

Entonces

$$
G_{1875} = \frac{2 \times 17.110}{10 \times 2.000} - \frac{11}{10} = 1{,}711 - 1{,}100 = 0{,}611.
$$

**Paso 4. Verificar por trapecios.** El área bajo la curva, con intervalos de ancho 0,1, es $0{,}1 \times (\sum_{k=1}^{9} L_k + 0{,}5)$. La suma de los nueve valores interiores es $1{,}445$, de modo que el área es $0{,}1945$ y $G = 1 - 2(0{,}1945) = 0{,}611$. Coincide. Para 1975, la suma interior es $2{,}61$, el área es $0{,}311$ y $G_{1975} = 0{,}378$.

**Paso 5. Leer participaciones.** El 10 % superior recibía el 60 % del ingreso en 1875 y el 32 % en 1975. La mitad inferior recibía el 13,5 % y después el 25 %. La razón entre la participación del décimo superior y la de la mitad inferior cayó de 4,4 a 1,3.

**Paso 6. Comprobar el principio de transferencias.** Supón que en 1875 el hogar 10 hubiera transferido 20 pesos al hogar 1. No cambia ningún rango. El nuevo $\sum_i i x_i$ disminuye en $20 \times (10 - 1) = 180$ y queda en 16.930, con lo que $G = 1{,}693 - 1{,}100 = 0{,}593$. El índice baja 0,018, como exige el axioma.

**Paso 7. La prueba de estrés.** Retomemos la sospecha sobre la encuesta de 1975. Supón que el hogar más rico declaró la tercera parte de su ingreso y que el verdadero era 9.600. El total sube de 10.000 a 16.400 y $\sum_i i x_i$ sube en $10 \times 6.400 = 64.000$, de 73.900 a 137.900. Entonces

$$
G_{1975}^{\text{corr}} = \frac{2 \times 137.900}{10 \times 16.400} - 1{,}1 = 1{,}682 - 1{,}100 = 0{,}582.
$$

La caída entre fechas pasa de 0,233 a 0,029. **Un solo hogar mal medido borra casi nueve décimos del resultado.** La conclusión publicable es condicional: la desigualdad registrada cayó mucho, y la solidez de esa caída depende de la cobertura de la cima en 1975, que debe contrastarse con otra fuente antes de construir una explicación sobre ella.

## 💻 Práctica en código

El programa hace tres cosas con datos **ficticios**. Calcula Gini, Theil y dos índices de Atkinson para las dos fechas. Descompone el Theil de 1875 entre dos barrios: los hogares 1 a 5 viven en el Puerto y los hogares 6 a 10 en el Centro. Y compara dos distribuciones construidas para que sus curvas de Lorenz se crucen: en la primera hay una base muy pobre y el resto es parejo; en la segunda nadie es tan pobre, pero hay una cima que se despega.

```python
import math

def gini(x):
    x = sorted(x); n, s = len(x), sum(x)
    return 2 * sum(i * v for i, v in enumerate(x, 1)) / (n * s) - (n + 1) / n

def theil(x):
    mu = sum(x) / len(x)
    return sum(v / mu * math.log(v / mu) for v in x if v > 0) / len(x)

def atkinson(x, e):
    n = len(x); mu = sum(x) / n
    if e == 1:
        return 1 - math.exp(sum(math.log(v) for v in x) / n) / mu
    return 1 - (sum(v ** (1 - e) for v in x) / n) ** (1 / (1 - e)) / mu

d1875 = [40, 50, 50, 60, 70, 80, 90, 120, 240, 1200]
d1975 = [300, 400, 500, 600, 700, 800, 900, 1100, 1500, 3200]
for nombre, d in (("1875", d1875), ("1975", d1975)):
    print(f"{nombre}: Gini {gini(d):.3f}  Theil {theil(d):.3f}  "
          f"A(0.5) {atkinson(d, 0.5):.3f}  A(2) {atkinson(d, 2):.3f}")

grupos = {"Puerto": d1875[:5], "Centro": d1875[5:]}
S, mu = sum(d1875), sum(d1875) / 10
entre = dentro = 0.0
for g, v in grupos.items():
    s_g, mu_g = sum(v) / S, sum(v) / len(v)
    entre += s_g * math.log(mu_g / mu)
    dentro += s_g * theil(v)
T = theil(d1875)
assert abs(T - entre - dentro) < 1e-12
print(f"\nTheil 1875 = {T:.3f}: entre barrios {100*entre/T:.0f} %, dentro {100*dentro/T:.0f} %")

A = [5, 100, 100, 100, 100, 100, 100, 100, 100, 100]
B = [50, 50, 50, 50, 50, 50, 50, 50, 50, 455]
print("\nDos distribuciones con curvas que se cruzan")
for nombre, f in (("Gini", gini), ("A(0.2)", lambda x: atkinson(x, 0.2)),
                  ("A(3)", lambda x: atkinson(x, 3))):
    a, b = f(A), f(B)
    print(f"  {nombre:7s} A={a:.3f}  B={b:.3f}  mas desigual: {'A' if a > b else 'B'}")
```

Las dos primeras líneas confirman lo anticipado por la inspección de las curvas: como no hay cruce, los cuatro índices bajan entre 1875 y 1975. Los niveles son muy distintos entre índices, lo que recuerda que no se comparan valores de medidas diferentes.

La descomposición muestra cuánto del Theil de 1875 corresponde a la distancia entre el promedio del Puerto y el del Centro y cuánto a diferencias entre vecinos de un mismo barrio. La instrucción `assert` verifica la identidad. Observa que el componente interno está dominado por el Centro, que es donde vive el hogar de 1.200 pesos: una política territorial que igualara los promedios de ambos barrios dejaría intacta una parte grande de la desigualdad.

El último bloque es el central. El Gini y el Atkinson con aversión baja señalan a B, la de la cima despegada, como la más desigual. El Atkinson con aversión alta señala a A, la del hogar que vive con 5. **Ninguno está equivocado.** Responden a juicios distintos sobre qué parte de la distribución pesa. Prueba a subir el ingreso mínimo de A de 5 a 50 y observa en qué momento desaparece el desacuerdo.

## ⚖️ Qué sostiene la evidencia y qué no

La parte axiomática es sólida y no depende de ningún dato: la equivalencia entre las fórmulas del Gini, la descomposición del Theil, la dependencia del Atkinson respecto de $\varepsilon$ y el teorema según el cual la dominancia de Lorenz induce el mismo orden en toda medida que cumpla los axiomas estándar (Cowell, 2011).

En cuanto a los datos, hay bastante certeza de que la medición de la cima es decisiva para los niveles y, a veces, para las tendencias. La comparación entre encuestas y registros tributarios lo muestra para Chile (Flores et al., 2020), y el problema es general. Con un poco más de cautela se acepta un conjunto de tendencias preindustriales, como el aumento secular de la concentración de la riqueza en varias regiones europeas entre finales de la Edad Media y el siglo XIX, interrumpido con fuerza por la Peste Negra. Las fuentes fiscales en que eso descansa son desiguales en cobertura y territorio, y la generalización fuera de Europa es más débil (Alfani, 2021).

Donde hay disputa abierta es en qué explica las grandes compresiones de la desigualdad. Scheidel sostiene que, históricamente, las reducciones sustanciales se han asociado sobre todo a guerra de movilización masiva, revolución, colapso estatal y pandemias (Scheidel, 2017). Sus críticos responden que la tesis puede subestimar reformas pacíficas y episodios redistributivos, y que la definición de qué cuenta como reducción «sustancial» ya es parte del argumento. También se discute la comparabilidad de las tablas sociales entre sociedades y cómo interpretar el cociente entre desigualdad observada y máxima posible.

Y hay conclusiones que la evidencia no autoriza. Un Gini alto no predice por sí mismo conflicto o inestabilidad: la relación empírica entre desigualdad individual y conflicto civil ha resultado esquiva, y hay teorías que ponen el peso en desigualdades entre grupos movilizables, en expectativas frustradas o en la competencia dentro de la élite. Pasar de un coeficiente a una revuelta exige un mecanismo, tema de [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md), [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) y [C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md). Tampoco se puede leer bienestar a partir del Gini solo: una sociedad en la que todos se empobrecen a la mitad conserva su Gini intacto, y una en la que todos mejoran, pero los ricos más, lo ve subir. La desigualdad relativa y el nivel de vida son dos variables, y un informe que entregue la primera debería entregar también la segunda.

## 🌎 Desde Chile y América Latina

América Latina figura de manera persistente entre las regiones de mayor desigualdad de ingreso del mundo, y la profundidad temporal de ese hecho es objeto de una discusión viva. Una interpretación muy influyente remonta el patrón a instituciones coloniales de trabajo y de propiedad. Jeffrey Williamson ha argumentado, con tablas sociales y series de rentas y salarios, que la región no era excepcionalmente desigual antes de finales del siglo XIX en comparación con otras sociedades preindustriales y que el rasgo distintivo es posterior, en parte porque América Latina no participó de la misma manera en la gran compresión del siglo XX (Williamson, 2010). Otros autores defienden un origen más temprano. La disputa es un buen ejercicio, porque obliga a preguntar respecto de qué comparación y con qué fuentes. El vínculo con los orígenes coloniales se examina en [C117](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md).

Para Chile, Javier Rodríguez Weber construyó una reconstrucción de largo plazo de la distribución del ingreso desde 1850 y la integró en una historia de economía política en la que cambios de modelo de desarrollo, ciclos exportadores y correlaciones de fuerza entre actores se reflejan en movimientos de la desigualdad (Rodríguez Weber, 2017). Es la lectura indicada para quien quiera aplicar esta clase a una serie nacional, y conviene leerla prestando atención a cómo se construyen los ingresos de cada categoría en cada periodo.

Para el último medio siglo, la combinación de encuestas, cuentas nacionales y registros tributarios muestra que la participación de la cima chilena es considerablemente mayor que la que sugieren las encuestas por sí solas, y que las conclusiones sobre tendencias recientes dependen de cómo se traten las utilidades retenidas en empresas (Flores et al., 2020). Esto tiene una consecuencia directa para discusiones sobre el malestar social: dos personas pueden afirmar de buena fe que la desigualdad bajó y que no bajó, mirando series distintas, y la conversación útil comienza por identificar qué serie mira cada una.

## 🛠️ Taller y ejercicios

**Taller: la biografía de un Gini.** Toma una cifra histórica de desigualdad publicada, para Chile u otro lugar, y reconstruye su procedencia: concepto medido, unidad, fuente primaria, cobertura de base y cima, supuestos de imputación y fórmula. Después calcula dos cotas con supuestos declarados: qué valor tendría si la cima estuviera subregistrada en un factor dos y qué valor tendría si se añadiera un 20 % de población ausente con un ingreso igual al mínimo observado. El producto es una ficha de dos páginas con una frase final del tipo «esta cifra autoriza a decir que…, y no autoriza a decir que…». Si lo haces con otra persona, comparen qué supuestos eligió cada una para las cotas y cuánto cambió el resultado.

**Ejercicio 1 (básico).** Calcula el Gini de tres aldeas ficticias con ingresos (5, 5, 5), (0, 0, 15) y (10, 10, 30). Explica por qué el de la segunda no es 1.

<details>
<summary>Solución</summary>

Primera: 0, porque todos reciben lo mismo. Segunda: $\sum i x_i = 45$, de modo que $G = 2(45)/(3 \times 15) - 4/3 = 2 - 1{,}333 = 0{,}667$. Tercera: $\sum i x_i = 10 + 20 + 90 = 120$ y $G = 2(120)/(3 \times 50) - 4/3 = 1{,}6 - 1{,}333 = 0{,}267$. El de la segunda no es 1 porque con $n$ unidades el máximo es $(n-1)/n$, que para tres unidades vale $2/3$.

</details>

**Ejercicio 2 (básico-intermedio).** En la tercera aldea, el municipio puede (a) duplicar todos los ingresos o (b) dar 10 pesos a cada hogar. Calcula el Gini en ambos casos e interpreta.

<details>
<summary>Solución</summary>

(a) Con (20, 20, 60) el Gini sigue siendo 0,267, por invariancia de escala. (b) Con (20, 20, 40), $\sum i x_i = 20 + 40 + 120 = 180$ y $G = 360/240 - 4/3 = 1{,}5 - 1{,}333 = 0{,}167$. El bono igual reduce la desigualdad relativa y deja intacta la brecha absoluta de 20 pesos. La política (a) duplica la brecha absoluta sin mover el Gini. Qué cuenta como «más desigual» depende de si la pregunta es relativa o absoluta.

</details>

**Ejercicio 3 (intermedio).** Dos distribuciones ficticias de tierra entre cinco familias son X = (10, 10, 20, 20, 40) e Y = (5, 15, 20, 25, 35). Construye sus curvas de Lorenz y determina si se cruzan.

<details>
<summary>Solución</summary>

Ambas suman 100. Las participaciones acumuladas de X son 10, 20, 40, 60 y 100 %; las de Y son 5, 20, 40, 65 y 100 %. En el primer punto X está por encima (10 contra 5), en el segundo y el tercero coinciden y en el cuarto está por debajo (60 contra 65). Las curvas se cruzan. Una medida muy sensible a la base dirá que Y es más desigual, por su familia con 5; una sensible a la cima puede decir que lo es X, por su familia con 40. El Gini las ordena así: para X, $\sum i x_i = 370$ y $G = 740/500 - 1{,}2 = 0{,}28$; para Y, $\sum i x_i = 370$ y también $G = 0{,}28$. Dos distribuciones distintas, con curvas cruzadas, comparten exactamente el mismo Gini.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una provincia ficticia tiene dos comunas de igual población. En la primera todos ganan 100; en la segunda todos ganan 300. Calcula el Theil provincial y su descomposición. ¿Qué ocurriría con ambos componentes si dentro de cada comuna apareciera desigualdad sin cambiar las medias?

<details>
<summary>Solución</summary>

La media es 200. Las participaciones en el ingreso son 0,25 y 0,75. El componente entre comunas es $0{,}25\ln(0{,}5) + 0{,}75\ln(1{,}5) = -0{,}1733 + 0{,}3041 = 0{,}1308$. El componente interno es cero, porque dentro de cada comuna hay igualdad, de modo que $T = 0{,}1308$. Si aparece desigualdad interna sin cambiar las medias, el componente entre comunas permanece en 0,1308, porque solo depende de medias y participaciones, y el interno se vuelve positivo, con lo que $T$ aumenta exactamente en esa cantidad.

</details>

**Ejercicio 5 (avanzado).** En un padrón ficticio de 600 contribuyentes, el Gini del ingreso es 0,45. Se sabe que en la ciudad había además 400 hogares no contribuyentes. Muestra que, si esos 400 hogares tuvieran ingreso cero, el Gini de la ciudad sería 0,67, y explica por qué eso es una cota y no una estimación.

<details>
<summary>Solución</summary>

Cuando a una población con Gini $G_c$ se le añade una fracción $z$ de unidades con ingreso cero, el nuevo coeficiente es $G = z + (1-z)G_c$. Con $z = 0{,}4$ y $G_c = 0{,}45$: $G = 0{,}4 + 0{,}6(0{,}45) = 0{,}67$. Es una cota superior bajo el supuesto de que todos los no contribuyentes eran más pobres que cualquier contribuyente, porque asignarles el mínimo ingreso posible maximiza la desigualdad. En realidad tenían algún ingreso, de modo que el valor verdadero sería menor. Si algunos ausentes eran ricos exentos, ni siquiera la cota se mantiene: el supuesto sobre quién falta hace todo el trabajo.

</details>

## ⚠️ Errores frecuentes

**Comparar Ginis de conceptos distintos.** Un Gini de riqueza de 0,75 y uno de ingreso de 0,50 no dicen que la primera sociedad sea más desigual que la segunda: la riqueza casi siempre está más concentrada que el ingreso.

**Promediar Ginis.** El Gini de un país no es el promedio de los Ginis de sus provincias, porque falta la desigualdad entre provincias. Si lo que quieres es sumar componentes, usa una medida descomponible.

**Ignorar quién falta.** Presentar el Gini de un padrón de contribuyentes como el Gini de la ciudad es probablemente el error más frecuente en la historia cuantitativa de la desigualdad.

**Calcular sobre tramos agrupados sin avisarlo.** Aplicar la fórmula a cinco quintiles medios borra la desigualdad interna de cada quintil y sesga el resultado hacia abajo.

**Leer estabilidad del Gini como estabilidad del reparto.** La cima puede ganar a costa del medio mientras la base mejora, con un Gini casi constante. Acompáñalo siempre de dos o tres participaciones.

**Inferir causalidad política desde la medida.** Que la desigualdad medida subiera antes de una crisis es compatible con que ambas respondieran a un tercer proceso, como una guerra o un auge exportador.

## ✅ Autoevaluación y rúbrica

Prueba a explicarle a alguien, con papel y lápiz, cómo se dibuja la curva de Lorenz de diez sueldos inventados, y después responde por escrito:

1. ¿Qué representa el punto $L(0{,}5) = 0{,}135$ de una curva de Lorenz?
2. ¿Por qué la no existencia de cruce entre dos curvas es más informativa que un índice?
3. ¿Qué hipótesis cliodinámica se contrasta mejor con una participación de cima y cuál con un Theil descompuesto?
4. ¿Qué significa un índice de Atkinson de 0,30 y de qué depende esa lectura?
5. ¿En qué dirección sesga el Gini la omisión de hogares muy ricos? ¿Y la omisión de hogares muy pobres?
6. Redacta en tres frases qué puede afirmar y qué no puede afirmar el historiador del caso de apertura.

Para valorar la ficha del taller puedes usar esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Procedencia de la cifra | 25 % | Cita solo el número | Concepto, unidad y fuente | Reconstruye imputaciones y empalmes |
| Cálculo | 20 % | Errores sin verificar | Gini correcto y reproducible | Verificado por dos vías |
| Cobertura | 25 % | No discute ausentes | Identifica base o cima ausente | Calcula ambas cotas con supuestos |
| Elección de medida | 20 % | Gini por defecto | Justifica según la hipótesis | Reporta una segunda medida y busca cruces |
| Frase final | 10 % | Sobreinterpreta | Declara alcance | Distingue reparto, nivel de vida y causalidad |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La desigualdad es una propiedad de todo el reparto, y cada medida mira una parte.
> - La curva de Lorenz acumula cuánto recibe cada porción de la población.
> - El Gini resume esa curva: 0 es igualdad perfecta.
> - Dos sociedades pueden tener el mismo Gini y repartos muy distintos.
> - No se comparan sin más Ginis de riqueza y de ingreso, ni se promedian.
>
> **Si te quedas con una sola idea:** antes de decir cuánta desigualdad hay, decide qué desigualdad te importa.
>
> 💡 **Tip:** Inventa diez sueldos, ordénalos de menor a mayor y arma la curva de Lorenz en papel. Después de eso el Gini se entiende solo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Alfani, G. (2021). *Economic Inequality in Preindustrial Times: Europe and Beyond*. Journal of Economic Literature. — Síntesis de la evidencia preindustrial. Leer primero la discusión de fuentes y después las tendencias.
- Atkinson, A. B. (1970). *On the measurement of inequality*. Journal of Economic Theory. — El juicio normativo dentro de los índices. Leer preguntando qué valor de aversión a la desigualdad defenderías y por qué.
- Cowell, F. A. (2011). *Measuring Inequality*. Oxford University Press. — Manual de referencia. Empezar por los capítulos sobre curvas, axiomas e índices; sirve de consulta para toda la clase.
- Flores, I., Sanhueza, C., Atria, J., et al. (2020). *Top Incomes in Chile: A Historical Perspective on Income Inequality, 1964–2017*. Review of Income and Wealth. — Qué cambia en Chile al incorporar registros tributarios. Leer la sección de fuentes antes que los gráficos.
- Gini, C. (1912). *Variabilità e mutabilità*. Tipografia di Paolo Cuppini. — Origen de la diferencia media. Interesa como documento; para aprender la técnica conviene Cowell.
- Lorenz, M. O. (1905). *Methods of Measuring the Concentration of Wealth*. Publications of the American Statistical Association. — Artículo breve y legible donde se propone la curva. Leer la crítica a los métodos anteriores.
- Milanovic, B., Lindert, P. H., Williamson, J. G. (2011). *Pre-Industrial Inequality*. The Economic Journal. — Tablas sociales y frontera de desigualdad posible. Leer cómo se construye una tabla antes de usar sus resultados.
- Pareto, V. (1896). *Cours d'économie politique*. F. Rouge. — Regularidad de la cola superior. Leer la parte sobre la curva de los ingresos como antecedente de [C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md).
- Rodríguez Weber, J. (2017). *Desarrollo y desigualdad en Chile (1850-2009): historia de su economía política*. Centro de Investigaciones Diego Barros Arana. — Reconstrucción chilena de largo plazo. Leer primero el capítulo metodológico.
- Scheidel, W. (2017). *The Great Leveler: Violence and the History of Inequality from the Stone Age to the Twenty-First Century*. Princeton University Press. — La tesis de la nivelación violenta. Leer la introducción preguntando qué observación la refutaría.
- Theil, H. (1967). *Economics and Information Theory*. North-Holland. — Origen del índice descomponible. Leer el capítulo sobre desigualdad de ingresos.
- Williamson, J. G. (2010). *Five centuries of Latin American income inequality*. Revista de Historia Económica / Journal of Iberian and Latin American Economic History. — La tesis revisionista sobre la profundidad temporal de la desigualdad regional. Leer con la pregunta de qué parte descansa en observaciones y qué parte en retroproyecciones.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C016 · Normalización e índices](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C018 · Matrices y redes sociales →](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
