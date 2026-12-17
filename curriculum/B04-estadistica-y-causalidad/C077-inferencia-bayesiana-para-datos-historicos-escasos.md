<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C024 · Series temporales y validación](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C078 · Diseños cuasiexperimentales y experimentos naturales →](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C077 · Inferencia bayesiana para datos históricos escasos

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la actualización bayesiana es consecuencia directa de las reglas de la probabilidad; la elección de distribuciones previas y de modelos de datos es un terreno de decisiones que deben declararse y someterse a prueba.

![Tres curvas de probabilidad: lo que creía el historiador antes, lo que sugieren por sí solos tres motines en tres carestías y lo que es razonable creer después.](../../assets/diagramas/clases/C077.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué hacer cuando tienes poquísimos casos, que en historia es lo normal. La inferencia bayesiana propone escribir con claridad qué creías antes de ver los datos y luego actualizarlo con ellos, mostrando cuánto depende la respuesta de ese punto de partida.
>
> **Piénsalo así.** Se abre una panadería nueva y vas dos veces: las dos el pan está malo. No concluyes que siempre es malo, porque sabes cómo suelen ser las panaderías, pero tampoco sigues igual de confiado. Ajustas tu opinión, y la seguirás ajustando con cada visita.
>
> **Al terminar vas a poder** combinar conocimiento previo con pocos datos de forma explícita, y mostrar cuánto cambia la conclusión si partes de otro supuesto.
<!-- /intro -->

## 🏛️ Caso de apertura

En el archivo sintético de Trigales se conservan los libros de cabildo de unos pocos tramos del siglo XVIII. En esos tramos hay exactamente tres años que califican como de carestía según la definición preregistrada. En los tres hubo motín.

¿Cuál es la probabilidad de que haya motín en Trigales en un año de carestía?

La respuesta que da la frecuencia observada es 3 de 3, es decir, 100 %. Nadie la cree. Si mañana apareciera un cuarto libro con un año caro, no apostaríamos la casa a que también hubo tumulto. El intervalo de confianza aproximado de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) es inservible aquí: con proporción 1, la fórmula del error estándar da cero.

La respuesta del escéptico es: con tres años no se puede decir nada. Tampoco es cierto. Tres de tres es informativo. Si alguien sostenía antes de abrir los libros que en Trigales la carestía casi nunca producía desórdenes, digamos con probabilidad 0,05, ahora tiene un problema serio: bajo su hipótesis, lo observado tenía una probabilidad de uno en ocho mil.

La respuesta del historiador del período suena así: «En villas cerealeras de ese tipo, la mayoría de las carestías pasaba sin motín; quizá una de cada cuatro terminaba en desorden abierto, con mucha variación entre lugares. Tres de tres me hace pensar que Trigales era de las levantiscas, pero no me haría pensar que se amotinaba siempre. Diría que alrededor de la mitad, y no me sorprendería que fuera bastante menos o bastante más».

Ese razonamiento tiene una estructura precisa: un punto de partida con su incertidumbre, unos datos, una revisión proporcional a la fuerza de los datos y un punto de llegada con su incertidumbre. La clase consiste en escribirlo con números. Veremos que, con una traducción razonable de «una de cada cuatro, con mucha variación», la cuenta da 45 %, con un rango ancho. Es decir, da aproximadamente lo que el historiador dijo, y además deja a la vista cada supuesto para que otro pueda discutirlo.

## 🎯 Propósito

Ya viste el dilema de Trigales: tres carestías, tres motines, y ninguna de las dos respuestas fáciles convence. Decir «100 %» es creerse una muestra diminuta; decir «con tres años no se puede decir nada» es tirar información que sí existe. Ese dilema es el estado normal de la investigación histórica: una villa con tres años de carestía documentados, una dinastía con cinco sucesiones, un yacimiento con nueve fechas de radiocarbono. En C024 quedamos con un método de evaluación exigente y muy pocos episodios con qué alimentarlo, y las herramientas de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md), pensadas para lo que ocurriría en muchas repeticiones, tienen poco que ofrecer en este terreno.

Lo que sí tenemos casi siempre es algo de saber previo. Conocemos otras villas parecidas, la frecuencia general de los motines, cuánto puede durar un reinado, la estratigrafía del sitio. Un historiador competente usa ese saber todo el tiempo, de manera informal, como hizo el del caso de apertura. La inferencia bayesiana permite usarlo con reglas: escribes lo que creías antes de ver los datos como una distribución de probabilidad, escribes cómo se generan los datos, y la regla de Bayes te devuelve lo que es razonable creer después, con su incertidumbre.

Al terminar podrás actualizar a mano una proporción con una distribución beta, entender qué es el agrupamiento parcial entre villas y por qué beneficia más a las que tienen menos datos, y ejecutar un análisis de sensibilidad a la previa. También sabrás decir cuándo un resultado bayesiano es, en el fondo, la opinión del autor con decimales. Con eso, la pregunta del trigo gana una posibilidad nueva: decir algo sobre una villa con tres años caros sin fingir que sabemos todo ni que no sabemos nada.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Enunciar y aplicar** la regla de Bayes a una proporción desconocida con previa beta y datos binomiales.
2. **Elicitar** una distribución previa a partir de conocimiento historiográfico y comprobar que implica cosas razonables.
3. **Calcular e interpretar** un intervalo de credibilidad y distinguirlo de un intervalo de confianza.
4. **Explicar** el agrupamiento parcial y por qué mejora, en promedio, la estimación de muchas unidades con pocos datos.
5. **Ejecutar** un análisis de sensibilidad a la previa y reportarlo en una tabla.
6. **Reconocer** el uso bayesiano en cronologías de radiocarbono y sus supuestos.
7. **Programar** en Python una comparación entre estimación por separado, agrupamiento completo y agrupamiento parcial sobre datos sintéticos.

**Prerrequisitos:** probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Es útil haber visto valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)) y proxies arqueológicos ([C074](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md)).

## 🧩 Conceptos clave

**Distribución previa.** Es tu manera de decir, con una curva, qué valores de un parámetro te parecen plausibles *antes* de ver los datos de este análisis. Si crees que de cada cuatro carestías una acaba en motín, tu previa estará centrada cerca de 0,25 y será más o menos ancha según cuán seguro estés. Debe ir con su justificación y con la comprobación de qué valores del parámetro considera posibles. Si la eliges después de ver los datos, de modo que se centre en lo observado, estás contando la misma evidencia dos veces.

**Verosimilitud.** Es la probabilidad de los datos que tienes, leída como función del parámetro: para cada valor posible de $\theta$, ¿qué tan probable habría sido ver lo que viste? Para $k$ motines en $n$ años caros independientes con probabilidad $\theta$, es proporcional a $\theta^k(1-\theta)^{n-k}$. Cuidado: no es la probabilidad de $\theta$. No tiene por qué sumar uno sobre los valores de $\theta$ hasta que la combines con una previa y normalices.

**Distribución posterior.** Es lo que queda de tu creencia después de ver los datos: $p(\theta\mid D)=p(D\mid\theta)\,p(\theta)/p(D)$. Es el resultado completo del análisis. Quedarse solo con su media desecha la incertidumbre, y dos posteriores con media 0,45 autorizan conclusiones muy distintas si una es estrecha y la otra va de 0,05 a 0,95.

**Intervalo de credibilidad.** Es un rango que contiene una masa fijada de la posterior. El intervalo central del 90 % va del percentil 5 al 95, y permite decir «dado el modelo y la previa, la probabilidad de que $\theta$ esté aquí es 0,90». Esa frase no se puede trasladar a un intervalo de confianza, cuya garantía es sobre el procedimiento en repeticiones (Morey et al., 2016), y por eso conviene no confundirlos aunque a veces coincidan en los números.

**Agrupamiento parcial.** Piensa en estimar la propensión al motín de treinta villas. Puedes tratarlas por separado, juntarlas en una sola cifra, o hacer algo intermedio: suponer que son extracciones de una distribución común que también se estima. En ese caso, la estimación de cada villa queda entre su propio promedio y el promedio general, más cerca del segundo cuanto menos datos propios tenga. Promediar todas las villas e imputar el mismo valor a cada una es agrupamiento completo, y estimar cada una ignorando a las demás es no agrupar.

**Sensibilidad a la previa.** Es la pregunta «¿y si hubiera partido de otra creencia razonable?». Se responde recalculando la posterior con al menos tres previas fijadas de antemano, una de ellas la que propondría un crítico razonable, y mostrando la tabla. Mostrar tres previas casi idénticas y concluir que el resultado es robusto no es un análisis de sensibilidad.

## 📖 Desarrollo

### Origen intelectual

El nombre proviene de Thomas Bayes, cuyo ensayo fue comunicado a la Royal Society por Richard Price tras la muerte del autor y publicado en 1763 (Bayes, 1763). El problema que planteaba es exactamente el de nuestro caso de apertura: dado el número de veces que un suceso desconocido ha ocurrido y ha fallado, encontrar la probabilidad de que su probabilidad de ocurrir esté entre dos límites. Laplace desarrolló la idea con mucha mayor generalidad y la aplicó a astronomía y demografía.

Durante buena parte del siglo XX el enfoque estuvo en minoría, por razones filosóficas (la incomodidad de asignar probabilidades a parámetros) y prácticas (las integrales necesarias eran intratables fuera de casos sencillos). La segunda razón cayó con los métodos de simulación por cadenas de Markov, que reemplazan las integrales por muestreos hechos por computador, y con el abaratamiento del cómputo. La primera se ha atenuado con una práctica que trata la previa como una parte más del modelo, criticable y verificable. Gelman y Shalizi defienden esa visión: el trabajo bayesiano aplicado sano se parece más a construir modelos y ponerlos a prueba que a actualizar creencias de una vez para siempre (Gelman y Shalizi, 2013). El manual de referencia en esa tradición es el de Gelman y coautores (Gelman et al., 2013), y la introducción más amable, con código, la de Richard McElreath (McElreath, 2020).

### La actualización, paso a paso

Sea $\theta$ la probabilidad de motín en un año de carestía en cierta villa. Antes de ver datos, representamos lo que sabemos con una distribución beta, una familia de curvas sobre el intervalo de 0 a 1 que sirve justamente para describir creencias sobre proporciones:

$$
p(\theta)\propto\theta^{a-1}(1-\theta)^{b-1},\qquad 0\le\theta\le 1.
$$

Los dos parámetros tienen una lectura intuitiva: la previa equivale aproximadamente a haber visto $a$ carestías con motín y $b$ sin motín. Su media es $a/(a+b)$ y la suma $a+b$ mide su firmeza. Una Beta(1, 1) es plana. Una Beta(2, 6) tiene media 0,25 y pesa como ocho observaciones. Una Beta(20, 60) tiene la misma media y pesa como ochenta.

Observamos $k$ motines en $n$ años caros. Multiplicando previa por verosimilitud,

$$
p(\theta\mid k,n)\propto\theta^{a-1}(1-\theta)^{b-1}\cdot\theta^{k}(1-\theta)^{n-k}=\theta^{a+k-1}(1-\theta)^{b+n-k-1},
$$

que es otra beta: Beta$(a+k,\,b+n-k)$. Actualizar consiste en sumar. La media posterior es

$$
E[\theta\mid k,n]=\frac{a+k}{a+b+n}=\underbrace{\frac{a+b}{a+b+n}}_{\text{peso de la previa}}\cdot\frac{a}{a+b}+\underbrace{\frac{n}{a+b+n}}_{\text{peso de los datos}}\cdot\frac{k}{n}.
$$

Esta línea contiene casi toda la intuición bayesiana. Léela despacio. La estimación posterior es un promedio ponderado entre lo que se creía y lo que se vio, con pesos proporcionales a cuánta información aporta cada parte. Con $n$ grande, la previa se vuelve irrelevante. Con $n=3$, manda bastante, y por eso hay que discutirla.

### Elegir una previa sin hacerse trampas

El momento delicado es traducir conocimiento historiográfico a $a$ y $b$. Un procedimiento razonable tiene cuatro pasos.

Primero, **preguntar en frecuencias**. «Piensa en cien carestías en villas de este tipo de las que no sabes nada más. ¿En cuántas esperarías un motín abierto?». Las personas responden mejor a esto que a preguntas sobre probabilidades.

Segundo, **preguntar por la sorpresa**. «¿Por debajo de qué número te sorprendería de verdad? ¿Por encima de cuál?». De ahí sale la firmeza.

Tercero, **devolver implicaciones**. Se calcula qué dice la previa elegida sobre casos concretos, por ejemplo, la probabilidad de cinco motines seguidos en cinco carestías, y se le pregunta al especialista si le parece razonable. Si no, se ajusta. Esta comprobación se llama predictiva previa y es el paso que más errores evita.

Cuarto, **escribir la fuente**. «Previa Beta(2, 6), elicitada antes de abrir los libros de Trigales, a partir de la lectura de tres monografías regionales» es auditable. «Se usó una previa débilmente informativa» no lo es.

Hay una tentación opuesta: usar siempre una previa plana para parecer neutral. Una Beta(1, 1) no es neutral. Afirma que antes de mirar es tan plausible que las villas se amotinen en el 99 % de las carestías como en el 25 %, algo que ningún historiador del período suscribiría. Y la planitud depende de la escala: una previa plana en $\theta$ no lo es en el logaritmo de las razones de probabilidad.

### Muchas villas: agrupamiento parcial

Supón ahora que tenemos treinta villas, cada una con entre dos y veinte carestías documentadas. Hay tres maneras de estimar la propensión de cada una.

**Por separado.** Cada villa con su frecuencia. Las villas con dos carestías darán 0 %, 50 % o 100 %. El ranking de villas «más levantiscas» estará encabezado por las peor documentadas.

**Todas juntas.** Una sola frecuencia para todas. Estable, y ciega a diferencias reales.

**Parcialmente.** Se supone que las propensiones $\theta_j$ de las villas son extracciones de una distribución común, por ejemplo una Beta$(a,b)$, cuyos parámetros se estiman con todas las villas a la vez. Cada villa recibe entonces la actualización de la sección anterior, usando como previa la distribución estimada de sus pares. La villa con dos carestías se acerca mucho al promedio; la villa con veinte conserva casi por entero su propio dato.

Que esto mejore la estimación es menos obvio de lo que parece. Efron y Morris explicaron para un público amplio el resultado conocido como paradoja de Stein: al estimar simultáneamente tres o más medias, contraerlas hacia un valor común reduce el error cuadrático total respecto de usar cada promedio por separado, con ejemplos que van del béisbol a la incidencia de una enfermedad en distintas ciudades (Efron y Morris, 1977). La versión jerárquica bayesiana da una interpretación natural: las demás unidades son información previa sobre esta.

El flujo completo se ve así:

```mermaid
flowchart TD
    A["Conocimiento historiográfico"] --> B["Previa sobre la distribución entre villas"]
    B --> C["Propensión de cada villa"]
    C --> D["Carestías con y sin motín observadas"]
    E["Proceso de conservación de los libros"] --> D
    D --> F["Posterior por villa con agrupamiento parcial"]
    F --> G["Comprobación predictiva"]
    G --> H{"¿El modelo reproduce los datos?"}
    H -->|No| I["Revisar la previa o el modelo de datos"]
    I --> B
    H -->|Sí| J["Informar intervalos y tabla de sensibilidad"]
```

El supuesto central del agrupamiento es que las villas sean **intercambiables**: que antes de ver los datos no tengamos razones para esperar que unas sean distintas de otras. Si sabemos que diez son puertos y veinte son pueblos del interior, contraer todas hacia un mismo centro es un error, y el remedio es incluir el tipo de villa en el modelo. Y el nodo del proceso de conservación recuerda algo que ninguna jerarquía resuelve: si se conservan mejor los libros de las carestías conflictivas, todas las posteriores estarán sesgadas hacia arriba, con intervalos perfectamente calculados.

### Qué añade y qué no añade al pronóstico y a la causalidad

Para la validación de [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md), el enfoque bayesiano aporta probabilidades predictivas que incorporan la incertidumbre sobre los parámetros: con pocos datos, anunciará probabilidades menos extremas que un modelo que toma la frecuencia observada por verdadera, y eso suele mejorar el puntaje de Brier. No exime de evaluar con origen móvil. Una posterior calculada con la serie completa y luego usada para «pronosticar» un año intermedio es una fuga como cualquier otra.

Para la identificación causal, no aporta nada por sí solo. La probabilidad posterior de que el coeficiente del precio sea positivo es condicional al modelo, incluidos sus supuestos sobre variables omitidas. Un confusor sigue siendo un confusor en cualquier filosofía de la probabilidad.

### Cronologías: el uso bayesiano más extendido en historia

Si alguna vez has leído una fecha arqueológica, probablemente has consumido inferencia bayesiana. Una determinación de radiocarbono no da una fecha de calendario: hay que calibrarla contra una curva construida con materiales de edad conocida, distinta para cada hemisferio (para el sur, la referencia actual es SHCal20: Hogg et al., 2020). La curva tiene mesetas y oscilaciones, de modo que una misma medición puede corresponder a varios intervalos de calendario.

Cuando hay varias fechas de un sitio, la estratigrafía aporta información previa de orden: la muestra de la capa inferior es anterior a la de la superior. Buck, Cavanagh y Litton sistematizaron el tratamiento bayesiano de esta y otras fuentes de información arqueológica (Buck, Cavanagh y Litton, 1996), y el programa OxCal de Christopher Bronk Ramsey lo volvió práctica corriente (Bronk Ramsey, 2009). Imponer el orden puede estrechar mucho los intervalos.

El ejemplo es didáctico por partida doble. Muestra que información previa bien fundada (la superposición de capas) multiplica el valor de datos escasos. Y muestra el riesgo: si la secuencia estratigráfica está mal interpretada, por una fosa intrusiva, por ejemplo, el modelo devolverá intervalos estrechos, coherentes y falsos. La previa de orden es tan buena como la excavación.

### Cómo se informa

Un resultado bayesiano publicable en historia cuantitativa trae seis elementos: la previa y su justificación; el modelo de datos; la mediana o media posterior con su intervalo de credibilidad; la tabla de sensibilidad a previas alternativas; una comprobación predictiva; y una frase sobre el proceso de selección de los datos. Si falta la tabla de sensibilidad y los datos son escasos, el lector no puede saber si está leyendo sobre el pasado o sobre el autor.

## 🧮 Ejemplo trabajado

![Con los mismos tres años de carestía con motín, tres creencias iniciales llevan a probabilidades posteriores de 80, 45 y 28 por ciento.](../../assets/diagramas/clases/C077-ejemplo.svg)

Trigales, datos **ficticios**: tres años de carestía documentados, tres con motín. Queremos la probabilidad $\theta$ de motín en un año de carestía.

**Paso 1. La previa.** El especialista ficticio dijo «alrededor de una de cada cuatro, con mucha variación entre lugares». Lo traducimos como Beta(2, 6): media $2/8=0{,}25$, con el peso de ocho carestías observadas. Comprobación predictiva: esta previa asigna a «tres motines en tres carestías» una probabilidad de

$$
\frac{2}{8}\cdot\frac{3}{9}\cdot\frac{4}{10}=\frac{24}{720}\approx 0{,}033.
$$

Poco frecuente, pero no descabellado: una de cada treinta villas tomadas al azar. Se le muestra al especialista y la acepta.

**Paso 2. Actualizar.** Con $k=3$ y $n=3$, la posterior es Beta$(2+3,\,6+0)=$ Beta(5, 6).

**Paso 3. Resumir.** La media posterior es

$$
E[\theta\mid D]=\frac{5}{11}\approx 0{,}45.
$$

Comprobemos la lectura como promedio ponderado: la previa pesa $8/11$ y aporta 0,25; los datos pesan $3/11$ y aportan 1. En efecto, $\tfrac{8}{11}\cdot 0{,}25+\tfrac{3}{11}\cdot 1=\tfrac{2}{11}+\tfrac{3}{11}=\tfrac{5}{11}$. La desviación estándar posterior es

$$
\sqrt{\frac{5\cdot 6}{11^2\cdot 12}}\approx 0{,}144,
$$

de modo que valores entre aproximadamente 0,22 y 0,70 siguen siendo perfectamente plausibles (es, de manera aproximada, el intervalo central del 90 %).

**Paso 4. Pronosticar.** La probabilidad de que el *próximo* año de carestía tenga motín es la media posterior, 45 %. La probabilidad de que los próximos **dos** lo tengan no es $0{,}45^2\approx 0{,}21$, porque hay que integrar sobre la incertidumbre en $\theta$:

$$
\frac{5}{11}\cdot\frac{6}{12}=\frac{30}{132}\approx 0{,}23.
$$

El primer motín adicional nos haría revisar $\theta$ hacia arriba, y por eso los dos sucesos no son independientes desde nuestro punto de vista.

**Paso 5. Sensibilidad.** Repetimos con tres previas fijadas de antemano:

| Previa | Quién la defendería | Media previa | Posterior | Media posterior |
|---|---|---|---|---|
| Beta(1, 1) | Alguien sin información alguna | 0,50 | Beta(4, 1) | 0,80 |
| Beta(2, 6) | El especialista | 0,25 | Beta(5, 6) | 0,45 |
| Beta(20, 60) | Alguien convencido de que las villas son muy parecidas | 0,25 | Beta(23, 60) | 0,28 |

Los mismos tres años llevan a 80 %, 45 % o 28 %. Esta tabla es el resultado principal. Dice que los datos de Trigales, por sí solos, **no determinan** la respuesta, y dice de qué depende: de cuánto difieren las villas entre sí.

**Paso 6. Qué investigar a continuación.** La tabla señala el dato valioso. No es otro año de Trigales solamente: es información sobre la **heterogeneidad entre villas**, que decide entre la segunda y la tercera fila. Diez villas vecinas con sus carestías documentadas permitirían estimar la firmeza de la previa en lugar de suponerla.

**Paso 7. Redactar.** «Con una previa Beta(2, 6) elicitada antes de consultar los libros, los tres años ficticios de carestía con motín llevan a una probabilidad posterior media de 0,45 (desviación 0,14). El resultado es muy sensible a la heterogeneidad supuesta entre villas: la media va de 0,28 a 0,80 bajo las previas alternativas. Se asume que la conservación de los libros es independiente de la ocurrencia de motines».

## 💻 Práctica en código

El programa genera cuarenta villas sintéticas cuya propensión verdadera se extrae de una Beta(3, 9), y les asigna entre dos y veinticinco carestías documentadas. Compara tres estimadores de la propensión de cada villa: por separado, agrupamiento completo y agrupamiento parcial, con la previa estimada a partir de los propios datos por el método de momentos (una versión llamada empírico-bayesiana). Luego calcula el error de cada uno contra la verdad.

```python
import random
import statistics as st

rng = random.Random(77)

def mundo(J=40):
    theta = [rng.betavariate(3, 9) for _ in range(J)]
    n = [rng.choice([2, 3, 3, 4, 5, 8, 12, 25]) for _ in range(J)]
    k = [sum(rng.random() < t for _ in range(m)) for t, m in zip(theta, n)]
    return theta, n, k

def previa_empirica(n, k):
    """Momentos: descuenta de la varianza observada la parte debida al muestreo."""
    N = sum(n)
    mu = min(max(sum(k) / N, 0.01), 0.99)
    crudas = [a / b for a, b in zip(k, n)]
    ruido = st.fmean(mu * (1 - mu) / m for m in n)
    entre = max(st.pvariance(crudas) - ruido, 1e-4)
    peso = min(max(mu * (1 - mu) / entre - 1, 1.0), 500.0)
    return mu * peso, (1 - mu) * peso

R = 2000
err = {"por separado": 0.0, "todas juntas": 0.0, "parcial": 0.0}
for _ in range(R):
    theta, n, k = mundo()
    a, b = previa_empirica(n, k)
    mu = sum(k) / sum(n)
    for t, m, x in zip(theta, n, k):
        err["por separado"] += (x / m - t) ** 2
        err["todas juntas"] += (mu - t) ** 2
        err["parcial"] += ((a + x) / (a + b + m) - t) ** 2

print("error cuadratico medio de la propension estimada por villa")
for nombre, e in err.items():
    print(f"  {nombre:<13} {(e / (R * 40)) ** 0.5:6.3f}  (raiz)")

theta, n, k = mundo()
a, b = previa_empirica(n, k)
print(f"\nun mundo concreto; previa estimada Beta({a:.1f}, {b:.1f})")
orden = sorted(range(40), key=lambda j: k[j] / n[j], reverse=True)[:6]
print("las seis villas 'mas levantiscas' segun la frecuencia cruda")
for j in orden:
    print(f"  {k[j]:2d} de {n[j]:2d}   cruda {k[j]/n[j]:.2f}   "
          f"parcial {(a + k[j]) / (a + b + n[j]):.2f}   verdad {theta[j]:.2f}")
```

Lee primero la tabla de errores. La estimación por separado es, con diferencia, la peor: con dos o tres carestías por villa, el ruido domina. Juntar todas las villas mejora mucho. El agrupamiento parcial obtiene el menor error, porque aprovecha la información común sin renunciar a la propia.

Después mira el mundo concreto. Las villas que encabezan el ranking de frecuencia cruda tienden a ser villas con muy pocas carestías documentadas y propensiones verdaderas bastante menores que su frecuencia observada. La columna parcial las devuelve hacia valores razonables. Si alguna vez has leído una lista de «las regiones más conflictivas» construida con denominadores pequeños, ya sabes qué preguntar.

Tres extensiones. Cambia la distribución verdadera a Beta(0.6, 1.8), que tiene la misma media y mucha más heterogeneidad, y observa cuánto se reduce la ventaja sobre la estimación por separado. Rompe la intercambiabilidad haciendo que la mitad de las villas venga de una Beta(1, 9) y la otra de una Beta(6, 6), y comprueba quién sale perjudicado. Y haz que la probabilidad de conservar el registro de una carestía sea mayor si hubo motín: verifica que los tres estimadores se sesgan.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es la coherencia matemática: dadas una previa y una verosimilitud, la posterior se sigue de las reglas de la probabilidad, sin vueltas. También hay buena base, tanto teórica como por simulación y en aplicaciones, para afirmar que estimar a la vez muchas unidades semejantes con pocos datos cada una (agrupamiento parcial) reduce el error total.

Con un poco menos de seguridad se puede decir que los modelos bayesianos de cronología mejoran la datación de secuencias arqueológicas. La mejora es real cuando la información estratigráfica es correcta, y esa dependencia es fuerte: si el orden de las capas está mal interpretado, el modelo devuelve intervalos estrechos y equivocados.

Lo que se discute es cómo interpretar las previas en historia: si son grados de creencia de quien investiga, resúmenes de evidencia externa o simples recursos de regularización. Se discute también cuándo conviene comparar hipótesis históricas rivales con factores de Bayes, que pueden ser muy sensibles a previas que nadie sabe fijar bien.

El enfoque bayesiano no resuelve la escasez de datos: con tres observaciones la conclusión será en buena parte la previa, y su virtud es que eso se vea. Tampoco hace que el intervalo de credibilidad incorpore el sesgo de conservación, una mala codificación o un confusor omitido; recoge la incertidumbre que se modeló y ninguna otra.

## 🌎 Desde Chile y América Latina

Uno de los debates arqueológicos más importantes del continente se ha librado en buena medida sobre información escasa y fechas de radiocarbono. Monte Verde, en la región de Los Lagos, cuya ocupación fue documentada por el equipo de Tom Dillehay, desafió durante años la cronología entonces dominante del poblamiento de América; entre la evidencia publicada posteriormente hay algas marinas con fechas directas en torno a los 14.000 años (Dillehay et al., 2008). La discusión ilustra cada pieza de esta clase. La previa del campo era fuerte: un modelo que hacía muy improbable una ocupación tan temprana tan al sur. Los datos tuvieron que ser lo bastante sólidos, y lo bastante diversos, para moverla. Y buena parte de las objeciones apuntó al modelo de datos, es decir, a la asociación entre lo fechado y la actividad humana, y no a la aritmética.

Para trabajar con fechas de la región hay un detalle técnico que no es menor: los sitios del hemisferio sur se calibran con la curva correspondiente, SHCal20 en su versión vigente (Hogg et al., 2020), y en zonas de influencia mixta o con muestras marinas la elección de curva y de corrección por efecto reservorio es parte del modelo y debe declararse.

En historia colonial y republicana, el agrupamiento parcial tiene un uso natural y poco explotado: partidos, corregimientos o departamentos con registros muy desiguales. Un ranking de provincias chilenas del siglo XIX por tasa de algún delito, de bandolerismo o de protestas, calculado con frecuencias crudas, estará dominado en sus extremos por las provincias con menos población o peor documentadas. Antes de explicar por qué cierta provincia era excepcionalmente violenta conviene estimar si lo era.

Hay, por último, una pregunta de autoridad. Cuando se elicita una previa sobre sociedades indígenas, quién cuenta como especialista no es obvio: la historiografía académica y el conocimiento de las propias comunidades pueden partir de lugares distintos. Presentar dos previas, con su procedencia, puede ser más honesto que fundirlas. [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) trata la cuestión más amplia de la soberanía sobre los datos.

## 🛠️ Taller y ejercicios

**Taller: elicitar y romper.** Elige una cantidad histórica que puedas formular como proporción (por ejemplo, la fracción de sucesiones disputadas en una monarquía que conozcas) y construye tu previa beta con el procedimiento de cuatro pasos, incluida la comprobación predictiva; anótala con fecha antes de seguir. Luego genera, con un programa o con dados, entre tres y ocho observaciones inventadas y rotuladas como ficticias, y calcula la posterior. Construye la tabla de sensibilidad con tres previas, una de ellas la que propondría tu crítico más severo. Por último, escribe el párrafo de resultados con los seis elementos y añade al protocolo de [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) una sección sobre qué hacer con las villas que tengan menos de cinco carestías. Si lo haces con otras personas, que una te elicite la previa y otra te entregue las observaciones.

**Ejercicio 1 (básico).** Con previa Beta(3, 7) y 4 motines en 10 carestías, calcula la posterior, su media y el peso de los datos en esa media.

<details>
<summary>Solución</summary>

La posterior es Beta$(3+4,\,7+6)=$ Beta(7, 13), con media $7/20=0{,}35$. La previa equivalía a 10 observaciones y los datos aportan otras 10, de modo que cada parte pesa la mitad: $0{,}5\cdot 0{,}30+0{,}5\cdot 0{,}40=0{,}35$.

</details>

**Ejercicio 2 (básico-intermedio).** Dos villas tienen la misma frecuencia cruda, 75 %: una con 3 motines en 4 carestías y otra con 30 en 40. Con una previa común Beta(3, 9), calcula ambas medias posteriores y explica la diferencia.

<details>
<summary>Solución</summary>

La primera tiene posterior Beta(6, 10), con media $6/16=0{,}375$. La segunda tiene posterior Beta(33, 19), con media $33/52\approx 0{,}635$. La previa pesa como doce observaciones: aplasta a cuatro datos propios y cede ante cuarenta. La misma frecuencia observada es evidencia débil en un caso y fuerte en el otro.

</details>

**Ejercicio 3 (intermedio).** Un especialista propone Beta(1, 19) para la probabilidad de motín en un año de carestía. Calcula qué probabilidad asigna esa previa a observar motín en dos carestías seguidas. ¿Qué le preguntarías?

<details>
<summary>Solución</summary>

La probabilidad predictiva es $\frac{1}{20}\cdot\frac{2}{21}=\frac{2}{420}\approx 0{,}005$: una vez de cada doscientas. Le preguntaría si de verdad le asombraría tanto encontrar una villa con motines en sus dos primeras carestías documentadas. Si responde que ha visto varias, la previa es más firme o más baja de lo que él mismo cree y hay que ajustarla antes de abrir los datos.

</details>

**Ejercicio 4 (intermedio-avanzado).** En un sitio ficticio, la capa inferior tiene una fecha calibrada compatible, con igual probabilidad, con los intervalos A (año 800 a 900) o B (año 1000 a 1100). La capa superior está fechada sin ambigüedad entre 920 y 980. Aplica la información estratigráfica. ¿Qué ocurre si después se descubre que la muestra superior venía de una fosa excavada desde un nivel posterior?

<details>
<summary>Solución</summary>

La previa de orden exige que la capa inferior sea anterior a la superior. El intervalo B es posterior a 980 y queda con probabilidad cero; toda la masa se concentra en A, entre 800 y 900. Si la muestra superior era intrusiva y no corresponde a esa capa, la restricción era falsa: la fecha inferior vuelve a ser ambigua entre A y B con 50 % cada una. El intervalo estrecho anterior no contenía ninguna advertencia de esa posibilidad.

</details>

**Ejercicio 5 (avanzado).** En una población de villas, la mitad son «mansas» ($\theta=0{,}1$) y la mitad «levantiscas» ($\theta=0{,}7$). Una villa muestra 2 motines en 3 carestías. Calcula la probabilidad posterior de que sea levantisca y la probabilidad de motín en su próxima carestía. Compara con lo que daría una previa beta unimodal de la misma media.

<details>
<summary>Solución</summary>

La verosimilitud de 2 en 3 es proporcional a $\theta^2(1-\theta)$: $0{,}01\cdot 0{,}9=0{,}009$ para mansa y $0{,}49\cdot 0{,}3=0{,}147$ para levantisca. Con previa de 0,5 para cada tipo, la posterior de levantisca es $0{,}147/0{,}156\approx 0{,}94$. La probabilidad predictiva es $0{,}94\cdot 0{,}7+0{,}06\cdot 0{,}1\approx 0{,}66$. Una previa beta de media 0,40 con peso diez, Beta(4, 6), daría $(4+2)/13\approx 0{,}46$. Cuando la población es bimodal, contraer hacia la media general perjudica: ninguna villa es «promedio». La forma de la heterogeneidad es parte del modelo.

</details>

## ⚠️ Errores frecuentes

**Llamar neutral a una previa plana.** Toda previa afirma algo. La uniforme asigna mucha probabilidad a valores que el conocimiento histórico descarta.

**Fijar la previa mirando los datos.** Si la previa se centra en lo observado, el intervalo posterior se estrecha con evidencia contada dos veces. Se elicita antes y se documenta la fecha.

**Omitir la tabla de sensibilidad.** Con pocos datos, es el resultado más importante del análisis. Un intervalo bajo una sola previa oculta la mayor fuente de incertidumbre.

**Agrupar unidades que no son intercambiables.** Contraer puertos y aldeas hacia un centro común produce estimaciones malas para ambos. Lo que se sabe que distingue a las unidades entra en el modelo.

**Confundir intervalos.** Un intervalo de credibilidad del 90 % y uno de confianza del 90 % pueden coincidir numéricamente en problemas simples y afirman cosas distintas.

**Creer que la posterior corrige el archivo.** El sesgo de conservación entra por la verosimilitud. Si no se modela, la actualización bayesiana lo incorpora con total disciplina.

## ✅ Autoevaluación y rúbrica

Imagina que una compañera dice «con tres datos no se puede concluir nada» y otro dice «tres de tres es cien por ciento». Escribe qué les contestarías a ambos, con tus palabras, y comprueba que tu respuesta cubre esto:

1. ¿Por qué la frecuencia 3 de 3 no es una buena estimación y por qué tampoco es cierto que no informe nada?
2. Explica la media posterior de una proporción como promedio ponderado.
3. ¿Qué es una comprobación predictiva previa y qué error evita?
4. ¿Por qué el agrupamiento parcial afecta más a unas villas que a otras?
5. ¿Qué supuesto introduce la estratigrafía en un modelo de cronología y cómo puede fallar?
6. Describe un resultado bayesiano que no creerías aunque su intervalo fuese muy estrecho.

El párrafo y la tabla del taller se evalúan con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Previa | 25 % | Sin justificación | Elicitada y documentada | Con comprobación predictiva aceptada por la contraparte |
| Cálculo | 20 % | Errores de actualización | Posterior y resúmenes correctos | Añade probabilidad predictiva de sucesos futuros |
| Sensibilidad | 25 % | Una sola previa | Tres previas distintas | Incluye la del crítico y explica de qué depende el resultado |
| Selección de datos | 15 % | No se menciona | Supuesto de conservación declarado | Dirección probable del sesgo argumentada |
| Redacción | 15 % | Confunde credibilidad y confianza | Interpretación correcta | Indica qué dato adicional reduciría más la incertidumbre |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La previa es lo que crees antes de ver los datos, escrito y justificado.
> - La posterior es lo que crees después de combinarla con los datos.
> - No existe una previa neutra: hasta la plana afirma algo.
> - Definir la previa mirando los datos cuenta la misma evidencia dos veces.
> - Con pocos casos, mostrar qué pasa con otras previas es parte central del resultado.
>
> **Si te quedas con una sola idea:** con pocos datos igual se puede decir algo, siempre que muestres de dónde partiste.
>
> 💡 **Tip:** No te asustes con la regla de Bayes: sigue primero el ejemplo en palabras y después vuelve a la fórmula.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bayes, T. (1763). *An essay towards solving a problem in the doctrine of chances*. Philosophical Transactions of the Royal Society of London. — El planteamiento original. Basta leer el enunciado del problema y la carta introductoria de Price.
- Gelman, A., Carlin, J. B., Stern, H. S., et al. (2013). *Bayesian Data Analysis*. Chapman and Hall/CRC. — Manual de referencia, tercera edición. Empezar por modelos de un parámetro y por los modelos jerárquicos.
- McElreath, R. (2020). *Statistical Rethinking: A Bayesian Course with Examples in R and Stan*. Chapman and Hall/CRC. — La mejor puerta de entrada para estudiar con código. Segunda edición.
- Gelman, A., Shalizi, C. R. (2013). *Philosophy and the practice of Bayesian statistics*. British Journal of Mathematical and Statistical Psychology. — Defensa de la comprobación de modelos dentro de la práctica bayesiana.
- Efron, B., Morris, C. (1977). *Stein's paradox in statistics*. Scientific American. — La intuición de la contracción hacia un valor común, explicada sin tecnicismos.
- Morey, R. D., Hoekstra, R., Rouder, J. N., et al. (2016). *The fallacy of placing confidence in confidence intervals*. Psychonomic Bulletin & Review. — Sobre la diferencia entre lo que garantiza un intervalo de confianza y lo que se le suele hacer decir.
- Buck, C. E., Cavanagh, W. G., Litton, C. D. (1996). *Bayesian Approach to Interpreting Archaeological Data*. Wiley. — Fundamento del uso de información estratigráfica y de otras previas arqueológicas.
- Bronk Ramsey, C. (2009). *Bayesian analysis of radiocarbon dates*. Radiocarbon. — Descripción de los modelos implementados en OxCal. Leer los supuestos de secuencia y fase.
- Hogg, A. G., Heaton, T. J., Hua, Q., et al. (2020). *SHCal20 Southern Hemisphere calibration, 0–55,000 years cal BP*. Radiocarbon. — Curva de calibración para muestras terrestres del hemisferio sur.
- Dillehay, T. D., Ramírez, C., Pino, M., et al. (2008). *Monte Verde: Seaweed, food, medicine, and the peopling of South America*. Science. — Caso chileno central en el debate sobre el poblamiento. Leer atendiendo a cómo se argumenta la asociación entre muestra y actividad humana.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C024 · Series temporales y validación](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C078 · Diseños cuasiexperimentales y experimentos naturales →](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
