<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C022 · Probabilidad, inferencia e intervalos](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C024 · Series temporales y validación →](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C023 · Panel y efectos fijos

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — qué eliminan y qué no eliminan los efectos fijos está bien establecido; su uso como garantía de identificación causal en historia comparada es, caso por caso, discutible.

![Un puerto caro y tranquilo y un pueblo barato y levantisco: comparar entre ellos da una respuesta y comparar cada uno consigo mismo da la contraria.](../../assets/diagramas/clases/C023.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué se puede hacer cuando tienes muchos lugares observados durante muchos años. Esa estructura, llamada panel, permite algo muy útil: comparar cada lugar consigo mismo en años distintos, en vez de comparar lugares que se diferencian en mil cosas.
>
> **Piénsalo así.** Si quieres saber si dormir poco te pone de mal genio, compararte con tu vecino sirve de poco: capaz que él es gruñón de nacimiento. Sirve mucho más comparar tus noches malas con tus noches buenas. Eso es, en esencia, un efecto fijo.
>
> **Al terminar vas a poder** explicar qué hacen los efectos fijos, qué problemas resuelven y qué problemas dejan exactamente igual.
<!-- /intro -->

## 🏛️ Caso de apertura

Dos villas ficticias. La primera, Puerto Albo, es un puerto caro: la fanega de trigo se cotiza allí entre 30 y 34 reales, porque casi todo el grano llega por mar. Es también una villa tranquila, con un cabildo rico, un pósito grande y una guarnición: entre uno y tres motines por década. La segunda, Santa Hoz, está en el interior cerealero. El trigo es barato, entre 18 y 22 reales, y la villa es levantisca, con un cabildo pobre y una tradición de salir a la calle cuando pasan las carretas cargadas hacia la costa: entre cinco y siete motines por década.

Observamos tres décadas en cada una. En ambas villas, la década en que el trigo estuvo más caro fue la década con más motines, y la más barata fue la que menos tuvo. Dentro de cada villa, la relación es positiva y perfectamente regular.

Ahora entrega las seis observaciones a alguien que las junte en una sola regresión. La pendiente sale **negativa**. Los precios altos corresponden sobre todo a Puerto Albo, que se amotina poco, y los bajos a Santa Hoz, que se amotina mucho. El resumen del artículo resultante dirá que, contra la intuición de la economía moral, el encarecimiento del pan se asocia con menor conflictividad. Alguien propondrá un mecanismo: los precios altos atraen grano, o enriquecen a los productores, o indican prosperidad comercial. Cualquiera de esos mecanismos puede existir. Ninguno produjo este coeficiente.

El coeficiente lo produjeron las diferencias permanentes entre dos lugares. La pregunta «¿se amotina más la gente cuando su pan se encarece?» es una pregunta sobre cambios dentro de un lugar. La regresión agrupada contestó otra: «¿se amotina más la gente en los lugares donde el pan es más caro?». Ambas son preguntas legítimas, con respuestas distintas. El error fue contestar la segunda y publicar la respuesta como si fuera de la primera.

## 🎯 Propósito

Puerto Albo y Santa Hoz dejan una enseñanza incómoda: la misma información puede decir «el pan caro apacigua» o «el pan caro enfurece», según con qué se compare. Para ver qué hacer con eso hace falta un cambio de mirada. Hasta ahora trabajamos la pregunta del trigo con una sola villa o con villas amontonadas, pero el material típico de la cliodinámica tiene dos dimensiones: **muchas unidades observadas muchas veces**. Treinta villas durante ochenta años. Cuarenta polidades (sociedades con un gobierno propio) en ventanas de un siglo. Diecinueve repúblicas durante dos siglos. A esa estructura se le llama panel, y permite algo que ninguna de las dos dimensiones permite por separado: comparar cada unidad consigo misma.

El atractivo es grande. Un puerto amurallado con un pósito (granero público) bien administrado difiere de un pueblo minero de la sierra en mil cosas que jamás vamos a codificar: geografía, tradición de protesta, calidad del gobierno local, composición social, manera de llevar los libros. Si comparas al puerto en un año caro con el mismo puerto en un año barato, todo lo que no cambió entre un año y otro desaparece de la comparación. Eso hacen los efectos fijos.

En esta clase vas a aprender a estimar a mano un coeficiente que compara cada unidad con ella misma y a explicar por qué puede tener signo opuesto al de la regresión que junta todas las filas. Vas a decidir cuándo conviene usar efectos fijos de unidad y de tiempo y qué confusores siguen vivos aun con ellos, y vas a calcular una incertidumbre que no sea ficticia, agrupando los errores donde corresponde. Es la clase en que una respuesta anterior se te cae de verdad: en la regresión agrupada de un panel sintético, el pan caro parecerá *apaciguar* a la población.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** la variación de un panel en componente entre unidades y componente intra-unidad.
2. **Calcular** el estimador intra-unidad por centrado y compararlo con el agrupado y con el estimador entre unidades.
3. **Explicar** qué absorben los efectos fijos de unidad, qué absorben los de tiempo y qué no absorbe ninguno.
4. **Identificar** situaciones de causalidad inversa, confusores variables en el tiempo y sesgo en modelos dinámicos cortos.
5. **Justificar** el nivel al que se agrupan los errores estándar y explicar el problema de tener pocos grupos.
6. **Programar** el estimador de dos vías en Python y ejecutar una prueba placebo sobre un panel persistente.
7. **Redactar** la tabla y el párrafo de resultados de un análisis de panel con su sección de amenazas.

**Prerrequisitos:** paneles sociedad-tiempo ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)), regresión lineal y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)).

## 🧩 Conceptos clave

**Panel.** Es una tabla donde cada fila es una unidad en un período, y las mismas unidades aparecen en varios períodos, de modo que la clave unidad-período no se repite. La prueba para saber si lo tienes es preguntarte si puedes comparar alguna unidad consigo misma. Cien villas observadas en 1750 y otras cien villas distintas observadas en 1800 forman dos cortes transversales, no un panel: ninguna villa aparece dos veces.

**Variación intra-unidad.** Es la parte de la variación que consiste en cuánto se aparta cada unidad de *su propio* promedio: $x_{it}-\bar{x}_i$. Mira el precio de Puerto Albo año a año, respecto de lo que suele costar allí. La diferencia entre el precio medio de Puerto Albo y el de Santa Hoz es otra cosa (variación entre unidades), por grande que sea.

**Efecto fijo de unidad.** Es darle a cada unidad su propio nivel de partida, un intercepto $\alpha_i$ en $y_{it}=\alpha_i+\beta x_{it}+\varepsilon_{it}$. Equivale a incluir una variable indicadora por unidad, y absorbe todo lo que distingue a esa unidad y no cambia durante el período: el suelo, la muralla, una vieja tradición de protesta. No absorbe lo que sí cambia: la llegada de un nuevo corregidor en 1760 sigue contaminando la comparación.

**Efecto fijo de tiempo.** Es lo mismo pero por período: un intercepto $\gamma_t$ para cada año, que absorbe lo que afecta por igual a todas las unidades en ese momento, como una guerra del reino entero. Si una sequía golpea la sierra y no la costa, no queda absorbida, porque no afecta por igual a todas.

**Error agrupado.** Los residuos de una misma villa en años distintos se parecen, así que no son independientes. Un error estándar agrupado admite una correlación cualquiera entre las observaciones de un mismo grupo; la varianza del estimador se calcula sumando, dentro de cada grupo, los productos de regresor y residuo antes de elevar al cuadrado. Ojo con que 2.400 filas de 12 villas no dan la seguridad de 2.400 observaciones, y con solo 12 grupos la aproximación tampoco es fiable.

**Confusor variable en el tiempo.** Es una causa común del precio y de los motines que cambia dentro de las unidades. Por ejemplo, una guarnición que llega a una villa en 1760 puede subir el precio local y cambiar la probabilidad de motín al mismo tiempo. La altitud de una villa, en cambio, podría causar precios y protesta, pero no cambia y por eso los efectos fijos de unidad la eliminan.

## 📖 Desarrollo

### Origen intelectual: granjas, gerentes y heterogeneidad

La idea se desarrolló en la econometría (la estadística aplicada a la economía) de mediados del siglo XX ante un problema muy concreto. Para estimar cuánto producto añade un insumo, se comparaban granjas o empresas con distinto uso del insumo. Pero las granjas con mejor suelo o mejor administrador usan más insumos *y* producen más, de modo que la comparación atribuía al insumo el mérito del administrador. Si se observa la misma granja en varios años, y el administrador no cambia, se puede comparar la granja consigo misma.

Yair Mundlak dio a esa línea una formulación influyente y mostró la conexión entre el estimador de efectos fijos y un modelo que incluye el promedio de cada unidad como regresor adicional (Mundlak, 1978). El mismo año, Jerry Hausman propuso un contraste general de especificación cuya aplicación más conocida compara efectos fijos con efectos aleatorios: si los efectos de unidad están correlacionados con los regresores, los dos estimadores divergen (Hausman, 1978). El tratamiento de referencia del conjunto es el manual de Jeffrey Wooldridge (Wooldridge, 2010).

En ciencia política e historia cuantitativa la herramienta llegó con las bases de datos país-año y polidad-período, y con ella una discusión sustantiva: muchas correlaciones clásicas entre países se debilitan o desaparecen cuando se compara cada país consigo mismo. El ejemplo más citado es el de ingreso y democracia. Acemoglu, Johnson, Robinson y Yared mostraron que la fuerte asociación transversal entre ambas variables se reduce drásticamente al introducir efectos fijos de país, e interpretaron el resultado en términos de trayectorias históricas de largo plazo que determinan conjuntamente una y otra (Acemoglu et al., 2008). La lectura de ese resultado ha sido discutida, precisamente porque los efectos fijos eliminan mucho, y entre lo que eliminan puede estar el efecto de interés.

### Descomponer antes de estimar

Cualquier observación de un panel puede escribirse como la suma de tres piezas:

$$
x_{it}=\underbrace{\bar{x}}_{\text{media general}}+\underbrace{(\bar{x}_i-\bar{x})}_{\text{entre unidades}}+\underbrace{(x_{it}-\bar{x}_i)}_{\text{intra-unidad}}.
$$

Y la variación total (la suma de cuadrados de las desviaciones) se parte limpiamente en dos: la que hay entre unidades y la que hay dentro de cada una. Antes de estimar nada conviene calcular qué fracción de la variación de $x$ está en cada parte. Si el 95 % de la variación del precio es entre villas, un modelo con efectos fijos trabajará con el 5 % restante, que puede contener sobre todo error de transcripción. Si la variable de interés no cambia nunca dentro de la unidad, como la distancia a la costa, su coeficiente sencillamente no se puede estimar con efectos fijos.

La misma descomposición da tres estimadores. El **agrupado** usa toda la variación. El **entre unidades** regresa los promedios $\bar{y}_i$ sobre los promedios $\bar{x}_i$. El **intra-unidad** regresa $y_{it}-\bar{y}_i$ sobre $x_{it}-\bar{x}_i$. El agrupado es un promedio ponderado de los otros dos, con pesos proporcionales a la variación de $x$ en cada dimensión. Cuando los dos tienen signos opuestos, el agrupado puede tener cualquiera.

### Cómo funciona el centrado

Partimos de

$$
y_{it}=\alpha_i+\beta x_{it}+\varepsilon_{it}.
$$

Promediando en el tiempo para la unidad $i$ obtenemos $\bar{y}_i=\alpha_i+\beta\bar{x}_i+\bar{\varepsilon}_i$, porque $\alpha_i$ es constante. Restando,

$$
y_{it}-\bar{y}_i=\beta(x_{it}-\bar{x}_i)+(\varepsilon_{it}-\bar{\varepsilon}_i).
$$

El término $\alpha_i$ ha desaparecido sin que hayamos tenido que medirlo ni saber qué contiene. Esa es toda la magia, y conviene notar su precio: ha desaparecido **porque es constante**. Todo lo que no sea constante sigue ahí.

Para añadir efectos de tiempo en un panel balanceado (todas las unidades observadas en todos los períodos) se centra en las dos direcciones:

$$
\tilde{x}_{it}=x_{it}-\bar{x}_i-\bar{x}_t+\bar{x},
$$

y lo mismo con $y$, y se regresa $\tilde{y}$ sobre $\tilde{x}$. Con paneles desbalanceados, que en historia son la norma, esta fórmula de un paso deja de ser exacta y hay que iterar el centrado o incluir las indicadoras.

### Qué queda vivo

El diagrama resume qué elimina cada componente del modelo y qué sobrevive a ambos. Lee primero las tres ramas de arriba (qué tipo de confusor es) y sigue las flechas hasta ver si cae o sigue.

```mermaid
flowchart TD
    A["Confusores posibles"] --> B["Constantes por villa: suelo, muralla, tradición"]
    A --> C["Comunes por año: clima general, política de la Corona"]
    A --> D["Variables por villa y año: nuevo corregidor, guarnición, peste local"]
    A --> E["Respuesta del precio a la protesta"]
    A --> F["Cambios en el registro dentro de la villa"]
    B --> G["Los elimina el efecto fijo de unidad"]
    C --> H["Los elimina el efecto fijo de tiempo"]
    D --> I["Siguen sesgando"]
    E --> I
    F --> I
```

Tres de las cinco ramas merecen detalle.

**Confusores por unidad y año.** Si la llegada de tropas sube el precio local, porque hay que alimentarlas, y además cambia la probabilidad de motín, el coeficiente intra-unidad mezcla ambas cosas. Ningún número de efectos fijos lo arregla. Se pueden añadir tendencias específicas por unidad, que absorben derivas suaves y también pueden absorber parte del efecto de interés.

**Causalidad inversa.** Un motín puede vaciar el mercado durante meses y encarecer el grano. O puede forzar una tasa que lo abarate. Los efectos fijos no dicen nada sobre la dirección de la flecha.

**Cambios de registro.** Si a mitad del período la villa cambia de escribano y el nuevo anota motines con más celo, hay un salto intra-unidad en el resultado. Si ese cambio coincide con años caros, se atribuirá al precio. La crítica de fuentes de [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) no queda dispensada por ninguna transformación algebraica.

### Qué pregunta contesta el coeficiente

El coeficiente intra-unidad estima la relación entre **desviaciones** de $x$ y desviaciones de $y$ dentro de las unidades que tienen variación en $x$. De ahí se siguen tres matices de lectura.

El primero: las unidades cuya $x$ apenas cambia no contribuyen. Si los precios de Puerto Albo estaban regulados y casi fijos, el resultado describe a las otras villas.

El segundo: los efectos fijos de tiempo eliminan los choques comunes, y la mala cosecha general de todo el reino es un choque común. Si la hipótesis es que las carestías generales provocan oleadas de protesta, el modelo de dos vías puede borrar precisamente la variación que importa. Queda la pregunta de si se amotinan más las villas donde el precio subió *más que en las demás*, que es otra pregunta.

El tercero: la velocidad del efecto importa. Si la relación es de acumulación, con protesta tras tres años seguidos de carestía, una regresión contemporánea intra-unidad puede no verla. Dell, Jones y Olken, al estudiar temperatura y crecimiento con un panel de países, discuten explícitamente la diferencia entre efectos sobre el nivel y efectos sobre la tasa, usando rezagos para separarlos (Dell, Jones y Olken, 2012); su artículo es un buen modelo de cómo hacer explícita la dinámica.

### Modelos dinámicos y paneles cortos

Es natural querer incluir el resultado del período anterior como una variable más del modelo (un regresor), porque la protesta de hoy depende de la de ayer. Combinado con efectos fijos, eso produce un problema conocido. Al centrar, el rezago centrado queda correlacionado mecánicamente con el error centrado, porque el promedio de la unidad contiene a ambos. Stephen Nickell caracterizó el sesgo resultante, que es de orden $1/T$: serio con cinco o diez períodos, menor con cien (Nickell, 1981). Los paneles históricos en ventanas seculares, con $T$ de cinco a diez por polidad, están en la zona peligrosa.

### Incertidumbre: agrupar

Los residuos de una misma villa en años distintos se parecen. Si se calculan errores estándar como si cada fila fuera independiente, salen demasiado pequeños, por la razón de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md). Bertrand, Duflo y Mullainathan hicieron la demostración más influyente: inventaron leyes placebo con fechas aleatorias, las aplicaron a estados estadounidenses elegidos al azar en datos reales de salarios y encontraron efectos «significativos» al 5 % en hasta cerca del 45 % de los casos (Bertrand, Duflo y Mullainathan, 2004).

La respuesta habitual es agrupar los errores por unidad. Con un regresor y variables ya centradas, la varianza agrupada de la pendiente es

$$
\widehat{V}(\hat{\beta})=\frac{\sum_{i=1}^{G}\left(\sum_t \tilde{x}_{it}e_{it}\right)^2}{\left(\sum_{i}\sum_t \tilde{x}_{it}^2\right)^2},
$$

habitualmente con una corrección por número finito de grupos. La suma interior se hace *antes* de elevar al cuadrado, y así la correlación dentro del grupo entra en la varianza.

La fórmula se apoya en que $G$, el número de grupos, sea grande. Con ocho o doce villas puede rechazar en exceso de todos modos. Cameron, Gelbach y Miller estudiaron alternativas basadas en bootstrap por grupos para esa situación (Cameron, Gelbach y Miller, 2008). La regla práctica: informa siempre cuántos grupos hay, al lado de cuántas observaciones.

Queda otra dependencia, la que corre entre unidades en un mismo año, villas vecinas que se contagian. Agrupar por villa no la trata. Es materia de [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

### La tabla de cuatro columnas

Una presentación honesta de un análisis de panel cabe en cuatro columnas: agrupado, efectos de unidad, efectos de tiempo y dos vías. Cada columna con su coeficiente, su error agrupado, el número de filas y el número de unidades. Leer la tabla de izquierda a derecha cuenta la historia del resultado: qué parte dependía de diferencias permanentes, qué parte de choques comunes y qué queda.

Ruixue Jia ofrece un ejemplo histórico de cómo se construye un argumento con esta estructura: con un panel de unidades territoriales chinas a lo largo de varios siglos, estudia la relación entre sequías y revueltas campesinas y cómo la adopción de la batata, un cultivo resistente a la sequía, la modificó (Jia, 2014). Lo persuasivo del diseño es la interacción: no solo pregunta si los malos años traen revueltas, sino si las traen menos donde existía una manera de amortiguar el mal año, una predicción que las historias rivales más obvias no hacen.

## 🧮 Ejemplo trabajado

![Dispersión de seis décadas en dos villas ficticias: la recta agrupada baja con pendiente -0,28 y dentro de cada villa la relación sube con pendiente 0,50.](../../assets/diagramas/clases/C023-ejemplo.svg)

Los seis datos **ficticios** del caso de apertura son:

| Villa | Década | Precio $x$ | Motines $y$ |
|---|---|---|---|
| Puerto Albo | 1 | 30 | 1 |
| Puerto Albo | 2 | 32 | 2 |
| Puerto Albo | 3 | 34 | 3 |
| Santa Hoz | 1 | 18 | 5 |
| Santa Hoz | 2 | 20 | 6 |
| Santa Hoz | 3 | 22 | 7 |

**Paso 1. Regresión agrupada.** Las medias generales son $\bar{x}=26$ e $\bar{y}=4$. Las desviaciones del precio son 4, 6, 8, −8, −6, −4 y las de los motines −3, −2, −1, 1, 2, 3. La suma de productos es $-12-12-8-8-12-12=-64$ y la suma de cuadrados del precio es $16+36+64+64+36+16=232$. Entonces

$$
\hat{\beta}_{\text{agrupado}}=\frac{-64}{232}\approx -0{,}276 \text{ motines por real}.
$$

Diez reales más de precio se asociarían con casi tres motines **menos**.

**Paso 2. Estimador entre villas.** Los promedios son (32, 2) para Puerto Albo y (20, 6) para Santa Hoz. La recta que une ambos puntos tiene pendiente $(2-6)/(32-20)=-1/3\approx -0{,}333$.

**Paso 3. Centrar por villa.** Restamos a cada observación el promedio de su villa:

| | Albo 1 | Albo 2 | Albo 3 | Hoz 1 | Hoz 2 | Hoz 3 |
|---|---|---|---|---|---|---|
| $x_{it}-\bar{x}_i$ | −2 | 0 | +2 | −2 | 0 | +2 |
| $y_{it}-\bar{y}_i$ | −1 | 0 | +1 | −1 | 0 | +1 |

**Paso 4. Estimador intra-villa.**

$$
\hat{\beta}_{\text{intra}}=\frac{\sum (x_{it}-\bar{x}_i)(y_{it}-\bar{y}_i)}{\sum (x_{it}-\bar{x}_i)^2}=\frac{2+0+2+2+0+2}{16}=0{,}50.
$$

Diez reales más de precio, dentro de la misma villa, se asocian con cinco motines **más**. El signo se ha invertido.

**Paso 5. Verificar la descomposición.** La suma de cuadrados total del precio, 232, se parte en una parte intra de 16 y una parte entre villas de $3\cdot 6^2+3\cdot(-6)^2=216$. El agrupado debe ser el promedio ponderado:

$$
\frac{216}{232}\left(-\tfrac{1}{3}\right)+\frac{16}{232}(0{,}50)=\frac{-72+8}{232}=\frac{-64}{232}.
$$

Cuadra exactamente. El 93 % de la variación del precio estaba entre villas, y por eso la regresión agrupada hablaba casi solo de la diferencia entre un puerto y un pueblo.

**Paso 6. Preguntar qué pasa con la década.** Con efectos fijos de década además de los de villa, los valores doblemente centrados de $x$ son todos cero: ambas villas subieron 2 reales por década. No queda variación y $\beta$ no se puede estimar. La relación intra-villa de 0,50 es indistinguible de cualquier otra cosa que aumentara al mismo ritmo en ambas villas, por ejemplo la población o el celo de los escribanos.

**Paso 7. Redactar.** «En un panel ficticio de dos villas y tres décadas, la pendiente agrupada es −0,28 y la intra-villa +0,50; la inversión refleja diferencias permanentes entre villas. Toda la variación intra-villa del precio es común a ambas, de modo que no puede separarse de tendencias compartidas. Con dos unidades no procede informar errores estándar agrupados».

## 💻 Práctica en código

El programa genera un panel de treinta villas y cuarenta años. El efecto verdadero del precio sobre la protesta es +0,15. Las villas difieren en una propensión permanente, correlacionada negativamente con su precio medio, y hay choques anuales comunes que suben a la vez precio y protesta. Se estiman los cuatro modelos de la tabla. Después se repite el ejercicio de Bertrand y coautores en miniatura: se inventa una reforma placebo en la mitad de las villas y se cuenta cuántas veces parece significativa con errores ingenuos y con errores agrupados.

```python
import math
import random
import statistics as st

rng = random.Random(23)
N, T = 30, 40

def centrar(m, unidad, tiempo):
    f = [fila[:] for fila in m]
    if unidad:
        f = [[v - st.fmean(fila) for v in fila] for fila in f]
    if tiempo:
        cols = [st.fmean(c) for c in zip(*f)]
        f = [[v - c for v, c in zip(fila, cols)] for fila in f]
    if not unidad and not tiempo:
        g = st.fmean(v for fila in f for v in fila)
        f = [[v - g for v in fila] for fila in f]
    return f

def estimar(x, y, unidad, tiempo):
    xc, yc = centrar(x, unidad, tiempo), centrar(y, unidad, tiempo)
    sxx = sum(v * v for fila in xc for v in fila)
    b = sum(a * c for fx, fy in zip(xc, yc) for a, c in zip(fx, fy)) / sxx
    e = [[c - b * a for a, c in zip(fx, fy)] for fx, fy in zip(xc, yc)]
    s2 = sum(v * v for fila in e for v in fila) / (N * T)
    ingenuo = math.sqrt(s2 / sxx)
    carne = sum(sum(a * r for a, r in zip(fx, fe)) ** 2 for fx, fe in zip(xc, e))
    agrupado = math.sqrt(carne * N / (N - 1)) / sxx
    return b, ingenuo, agrupado

comun = [rng.gauss(0, 1) for _ in range(T)]
x, y = [], []
for i in range(N):
    nivel = rng.gauss(0, 1)
    propension = -1.5 * nivel + rng.gauss(0, 0.5)
    fx = [22 + 4 * nivel + 2 * comun[t] + rng.gauss(0, 2) for t in range(T)]
    fy = [propension + 0.15 * p + 0.5 * comun[t] + rng.gauss(0, 1)
          for t, p in enumerate(fx)]
    x.append(fx)
    y.append(fy)

print("efecto verdadero: +0.150")
for nombre, u, t in (("agrupado", False, False), ("efectos de villa", True, False),
                     ("efectos de año", False, True), ("dos vias", True, True)):
    b, _, ee = estimar(x, y, u, t)
    print(f"{nombre:<17} b = {b:+.3f}   ee agrupado = {ee:.3f}")

R = 400
falsos_i = falsos_g = 0
for _ in range(R):
    yy = []
    for i in range(N):
        v, fila = 0.0, []
        for _ in range(T):
            v = 0.85 * v + rng.gauss(0, 1)
            fila.append(v)
        yy.append(fila)
    tratadas = set(rng.sample(range(N), N // 2))
    inicio = rng.randint(12, 28)
    d = [[float(i in tratadas and t >= inicio) for t in range(T)] for i in range(N)]
    b, ei, eg = estimar(d, yy, True, True)
    falsos_i += abs(b / ei) > 1.96
    falsos_g += abs(b / eg) > 1.96
print(f"\nreforma placebo 'significativa', errores ingenuos:  {100 * falsos_i / R:5.1f} %")
print(f"reforma placebo 'significativa', errores agrupados: {100 * falsos_g / R:5.1f} %")
```

Lee la tabla de arriba abajo. La regresión agrupada da un coeficiente negativo: el pan caro apacigua. Los efectos de villa eliminan la propensión permanente y devuelven un coeficiente positivo, todavía mayor que el verdadero porque los choques anuales comunes suben a la vez precio y protesta. Los efectos de año, solos, no arreglan la diferencia entre villas. El modelo de dos vías queda cerca de 0,15. Cada columna eliminó un confusor distinto, y solo recuperamos la verdad porque en este mundo sintético no había otros.

La segunda parte es la advertencia. La «reforma» no existe: la protesta se generó sin ninguna referencia a ella. Con errores ingenuos aparece significativa en una fracción muy alta de los intentos, porque la protesta es persistente dentro de cada villa. Con errores agrupados, la tasa baja a las cercanías del 5 %.

Tres extensiones. Reduce el número de villas a 6 y observa qué ocurre con la tasa de falsos positivos agrupada. Añade un confusor por villa y año, por ejemplo una guarnición que sube el precio 3 unidades y la protesta 1, y comprueba que el modelo de dos vías queda sesgado. Y elimina al azar el 30 % de las observaciones para pensar qué cambia en el centrado cuando el panel deja de ser balanceado.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es álgebra: los efectos fijos de unidad eliminan el sesgo que producen los factores aditivos constantes dentro de la unidad, y los de tiempo eliminan el de los factores comunes a todas las unidades en un período. Igual de sólido es que ignorar la correlación entre años dentro de una misma unidad puede producir tasas de falsos positivos muy por encima del nivel nominal.

Con menos seguridad podemos decir que, en muchas preguntas históricas comparadas, el estimador intra-unidad es más creíble que la comparación transversal. La cláusula importa: lo es cuando los confusores principales son permanentes, cuando hay variación suficiente dentro de cada unidad y cuando el error de medición no domina esa variación.

Lo discutible es cómo interpretar los resultados que se desvanecen con efectos fijos. El caso de ingreso y democracia sirve de ejemplo: un coeficiente intra-país cercano a cero puede significar que no hay efecto, que opera en plazos más largos que el panel o que el error de medición lo atenuó. Otros trabajos, como el de Haber y Menaldo sobre recursos naturales y autoritarismo, han usado series largas y comparación dentro de cada país para cuestionar un resultado transversal muy consolidado (Haber y Menaldo, 2011), y esa línea también ha generado réplica.

Lo que no se puede concluir es que un modelo de dos vías equivalga a un experimento: los confusores que varían por unidad y período, la causalidad inversa y los cambios en el registro sobreviven intactos. Tampoco que agrupar los errores resuelva la inferencia cuando hay pocas unidades o cuando las unidades vecinas dependen unas de otras.

## 🌎 Desde Chile y América Latina

América Latina parece hecha para el análisis de panel: unas veinte repúblicas, dos siglos, un origen administrativo en parte común y abundante variación política y económica. Esa apariencia debe tomarse con tres cautelas.

La primera es que **los choques comunes son enormes**. Crisis de precios de exportación, guerras mundiales, la depresión de los años treinta o la crisis de la deuda de 1982 golpearon a muchos países a la vez. Los efectos de año absorberán gran parte de la variación interesante, y lo que quede identificará efectos a partir de diferencias en exposición. Ese es un diseño posible, pero hay que decir que es ese: comparar cómo respondieron países o regiones con distinta dependencia de un producto ante el mismo choque. Dube y Vargas lo hacen a escala municipal para Colombia con precios internacionales del café y del petróleo, y encuentran respuestas de la violencia de signo opuesto según el tipo de producto (Dube y Vargas, 2013).

La segunda es que **la unidad cambia**. Las fronteras se movieron, hubo federaciones que se disolvieron, provincias que se anexaron tras guerras. Un efecto fijo para «Chile» antes y después de incorporar Tarapacá y Antofagasta absorbe la media de dos economías distintas. Cuando la unidad no es la misma cosa a lo largo del panel, compararla consigo misma pierde sentido; [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md) trata el problema territorial.

La tercera es que **el registro cambia con el régimen**. Las estadísticas de huelgas, detenciones o muertes por violencia política no se produjeron igual bajo democracia que bajo dictadura. En un panel que incluya el Chile de 1973 a 1990, un efecto fijo de país no corrige nada de eso, porque el cambio es intra-unidad y coincide con casi todas las variables de interés.

Para la pregunta del bloque en versión regional, un diseño razonable usaría ciudades dentro de una misma jurisdicción colonial, con precios de abasto y actas de cabildo, efectos fijos de ciudad y de año, y una columna adicional en la tabla que excluya los años de guerra. Las compilaciones de precios coordinadas por Johnson y Tandeter (Johnson y Tandeter, 1990) son un punto de partida para evaluar su viabilidad.

## 🛠️ Taller y ejercicios

**Taller: la tabla de cuatro columnas.** Retoma el preregistro que escribiste en [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) y amplíalo a panel. Con el generador de la práctica, produce tu propio mundo cambiando los parámetros, incluido al menos un confusor por villa y año; anota cuál es en un papel aparte y no lo mires mientras analizas. Trabaja solo con los datos: produce la tabla de cuatro columnas con errores agrupados, el porcentaje de variación del precio que es intra-villa y un párrafo de doscientas palabras que termine con la frase «Este resultado sería engañoso si...». Al final abre el papel y evalúa si esa frase anticipó tu confusor. Si lo haces con otras personas, intercambien los datos y revelen los confusores al terminar.

**Ejercicio 1 (básico).** Dos villas ficticias, dos años. Villa A: $(x,y)=(10,4)$ y $(14,6)$. Villa B: $(20,1)$ y $(26,4)$. Calcula el estimador intra-villa.

<details>
<summary>Solución</summary>

En A, las desviaciones son $x$: −2, 2 e $y$: −1, 1. En B, $x$: −3, 3 e $y$: −1,5, 1,5. La suma de productos es $2+2+4{,}5+4{,}5=13$ y la suma de cuadrados de $x$ es $4+4+9+9=26$. El estimador intra-villa es $13/26=0{,}50$. Obsérvese que B tiene mayor precio y menor protesta en promedio, de modo que la pendiente entre villas es negativa.

</details>

**Ejercicio 2 (básico-intermedio).** Indica cuáles de estos factores quedan absorbidos por efectos fijos de villa, cuáles por efectos fijos de año y cuáles por ninguno: (a) la distancia al puerto; (b) una pragmática real de libre comercio de granos aplicada en todo el reino en el mismo año; (c) una epidemia que afectó solo a tres villas en 1781; (d) la existencia de una muralla construida antes del período; (e) la apertura de un camino nuevo a una villa en 1765.

<details>
<summary>Solución</summary>

(a) y (d) quedan absorbidos por los efectos de villa. (b) queda absorbida por los efectos de año, en la medida en que su efecto sea igual en todas las villas; si afectó más a las exportadoras, la parte diferencial sobrevive. (c) y (e) no quedan absorbidos por ninguno: varían por villa y por año. Ambos son candidatos a confusor si se relacionan con el precio.

</details>

**Ejercicio 3 (intermedio).** En un panel, la varianza total del precio es 50, de la cual 45 es entre villas. La pendiente entre villas es −0,20 y la intra-villa es +0,30. Calcula la pendiente agrupada. ¿Qué fracción intra haría que la agrupada fuese cero?

<details>
<summary>Solución</summary>

La agrupada es $0{,}90\cdot(-0{,}20)+0{,}10\cdot 0{,}30=-0{,}18+0{,}03=-0{,}15$. Para que sea cero se necesita $(1-w)(-0{,}20)+w\cdot 0{,}30=0$, es decir, $w=0{,}40$. Si el 40 % de la variación fuese intra-villa, la regresión agrupada no encontraría relación alguna, aunque existan dos relaciones de signo opuesto.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo ficticio usa doce provincias y ciento cincuenta años, informa 1.800 observaciones, efectos fijos de dos vías y errores robustos a heterocedasticidad sin agrupar, con $t=2{,}6$. Escribe las dos objeciones de inferencia más importantes y lo que pedirías.

<details>
<summary>Solución</summary>

Primera: los errores robustos a heterocedasticidad no tratan la correlación serial dentro de provincia, que con ciento cincuenta años será casi con seguridad importante; pediría errores agrupados por provincia. Segunda: aun agrupando, doce grupos son pocos para la aproximación asintótica; pediría bootstrap por grupos adecuado a pocos grupos o una prueba de permutación a nivel de provincia. Un estadístico de 2,6 calculado como si hubiese 1.800 observaciones independientes puede dejar de ser convincente con ambas correcciones.

</details>

**Ejercicio 5 (avanzado).** Propón, para la pregunta del trigo, una predicción de interacción al estilo de la de Jia: algo que debería atenuar la relación precio-protesta si el mecanismo es el hambre y que no debería atenuarla si el coeficiente refleja cambios en el celo del escribano. Escribe el modelo.

<details>
<summary>Solución</summary>

Si el mecanismo es la escasez para los compradores, la relación debería ser más débil en villas y años con un sustituto barato disponible, por ejemplo cosecha abundante de maíz o de papa en la comarca. Sea $s_{it}$ la disponibilidad del sustituto. El modelo es $y_{it}=\alpha_i+\gamma_t+\beta x_{it}+\lambda s_{it}+\theta x_{it}s_{it}+\varepsilon_{it}$ y la predicción del mecanismo es $\theta<0$. Un cambio en el celo registrador no tiene por qué covariar con la cosecha del sustituto, de modo que no predice $\theta<0$. Una historia rival que sí podría producirlo es que la buena cosecha del sustituto coincida con otras mejoras de ingreso, y habría que discutirla.

</details>

## ⚠️ Errores frecuentes

**Contestar la pregunta entre unidades y publicarla como intra-unidad.** «Los lugares con pan caro se amotinan menos» y «la gente se amotina menos cuando su pan se encarece» son afirmaciones distintas. La regresión agrupada no distingue.

**Creer que los efectos fijos controlan por todo.** Controlan por lo constante y por lo común. La mayor parte de los confusores históricos interesantes, como guerras locales, cambios de autoridades o epidemias, no es ninguna de las dos cosas.

**No mirar cuánta variación queda.** Un coeficiente estimado con el 3 % de la varianza original puede estar determinado por un puñado de errores de transcripción. Informa la descomposición.

**Borrar el efecto con efectos de año.** Si la hipótesis trata de choques generales, los efectos de año eliminan el tratamiento. Primero se formula la variación que identifica y después se eligen los efectos.

**Contar filas en lugar de grupos.** La precisión de un panel persistente depende mucho más del número de unidades que del número de unidades-año. Informa ambos.

**Incluir el rezago del resultado en un panel corto sin advertirlo.** Con pocos períodos, la combinación con efectos fijos introduce el sesgo de Nickell. Si se usa, se discute.

## ✅ Autoevaluación y rúbrica

Imagina que debes convencer a una colega, que solo ha usado regresiones con todas las filas juntas, de que mire sus datos de otra forma. Escribe con tus palabras cómo se lo explicarías, y comprueba que tu explicación contesta esto:

1. ¿Por qué desaparece $\alpha_i$ al centrar y qué condición lo permite?
2. ¿Cómo puede tener la regresión agrupada signo opuesto a la relación que se da dentro de cada unidad?
3. Da un confusor de la pregunta del trigo que sobreviva a efectos fijos de dos vías.
4. ¿Qué pregunta deja de poder contestarse al incluir efectos fijos de año?
5. ¿Por qué se agrupan los errores y por qué no basta con agrupar cuando hay ocho unidades?
6. Describe una predicción de interacción para un tema histórico de tu interés.

La tabla de cuatro columnas del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Estimación | 25 % | Una sola especificación | Cuatro columnas correctas | Añade la descomposición de la varianza |
| Inferencia | 25 % | Errores ingenuos | Errores agrupados con número de grupos | Discute pocos grupos y dependencia entre villas |
| Lectura | 20 % | Comenta solo la columna favorable | Explica qué cambia entre columnas | Vincula cada cambio con un confusor concreto |
| Amenazas | 20 % | Ausentes | Frase «sería engañoso si» pertinente | Anticipa el confusor oculto |
| Claridad | 10 % | Jerga sin unidades | Coeficientes con unidades | Legible para un historiador no cuantitativo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un panel sigue a las mismas unidades a lo largo de varios períodos.
> - Comparar entre lugares y comparar un lugar consigo mismo responden preguntas distintas.
> - Los efectos fijos descuentan lo que distingue a cada lugar y no cambia en el tiempo.
> - No descuentan lo que sí cambia, como una guerra local o una epidemia.
> - Siempre hay que mirar cuánta variación queda después de aplicarlos.
>
> **Si te quedas con una sola idea:** comparar cada lugar consigo mismo elimina mucho ruido, pero no todo.
>
> 💡 **Tip:** Antes de leer un coeficiente, pregunta: ¿esto compara lugares distintos o el mismo lugar en años distintos?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Mundlak, Y. (1978). *On the pooling of time series and cross section data*. Econometrica. — Conexión entre efectos fijos y promedios por unidad. Leer la introducción y el argumento central.
- Hausman, J. A. (1978). *Specification tests in econometrics*. Econometrica. — Contraste clásico entre efectos fijos y aleatorios. Útil para entender qué supuesto separa a ambos.
- Wooldridge, J. M. (2010). *Econometric Analysis of Cross Section and Panel Data*. MIT Press. — Manual de referencia. Consultar los capítulos sobre modelos lineales de efectos no observados.
- Nickell, S. (1981). *Biases in dynamic models with fixed effects*. Econometrica. — El sesgo del rezago dependiente en paneles cortos.
- Bertrand, M., Duflo, E., Mullainathan, S. (2004). *How much should we trust differences-in-differences estimates?*. The Quarterly Journal of Economics. — El experimento de leyes placebo. Leer el diseño de la simulación antes que las soluciones.
- Cameron, A. C., Gelbach, J. B., Miller, D. L. (2008). *Bootstrap-based improvements for inference with clustered errors*. The Review of Economics and Statistics. — Qué hacer con pocos grupos.
- Acemoglu, D., Johnson, S., Robinson, J. A., Yared, P. (2008). *Income and democracy*. American Economic Review. — Ejemplo influyente de un resultado transversal que cambia con efectos fijos. Leer con la pregunta de qué puede haber sido absorbido.
- Haber, S., Menaldo, V. (2011). *Do natural resources fuel authoritarianism? A reappraisal of the resource curse*. American Political Science Review. — Series largas y comparación intrapaís aplicadas a una tesis consolidada.
- Dell, M., Jones, B. F., Olken, B. A. (2012). *Temperature shocks and economic growth: Evidence from the last half century*. American Economic Journal: Macroeconomics. — Modelo de cómo discutir dinámica y rezagos en un panel.
- Jia, R. (2014). *Weather shocks, sweet potatoes and peasant revolts in historical China*. The Economic Journal. — Panel histórico con una predicción de interacción. Leer primero la construcción de los datos de revueltas.
- Dube, O., Vargas, J. F. (2013). *Commodity price shocks and civil conflict: Evidence from Colombia*. The Review of Economic Studies. — Choques comunes con exposición diferencial a escala municipal.
- Johnson, L. L., Tandeter, E. (1990). *Essays on the Price History of Eighteenth-Century Latin America*. University of New Mexico Press. — Punto de partida para evaluar la viabilidad de paneles coloniales de precios.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C022 · Probabilidad, inferencia e intervalos](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C024 · Series temporales y validación →](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
