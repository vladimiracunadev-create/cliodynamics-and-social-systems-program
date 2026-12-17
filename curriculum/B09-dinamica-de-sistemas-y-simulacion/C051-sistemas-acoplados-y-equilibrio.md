<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C050 · Ecuaciones diferenciales y Euler](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C052 · No linealidad, bifurcación y caos →](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C051 · Sistemas acoplados y equilibrio

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el análisis de equilibrios y de estabilidad local es teoría matemática establecida; identificar un equilibrio de un modelo con una situación histórica concreta es una afirmación empírica aparte, casi siempre mucho más débil.

![Tres canicas quietas en un cuenco, sobre una loma y en una mesa: al empujarlas, la primera vuelve, la segunda se va y la tercera se queda donde la dejaron](../../assets/diagramas/clases/C051.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué quiere decir que algo esté en equilibrio cuando dos cosas se influyen mutuamente. La clase hace tres preguntas: dónde se puede quedar quieto el sistema, qué pasa si lo empujas un poco y qué pasa en el camino de vuelta.
>
> **Piénsalo así.** Una bolita en el fondo de un plato hondo vuelve a su lugar si la tocas. La misma bolita en la punta de una pelota también puede estar quieta, pero al primer roce se va. Vistas en una foto, las dos están en equilibrio.
>
> **Al terminar vas a poder** tomar la frase «ese orden era estable» y convertirla en una afirmación que se pueda comprobar en un modelo y contrastar con la historia.
<!-- /intro -->

## 🏛️ Caso de apertura

Lewis Fry Richardson, meteorólogo, pionero de la predicción numérica del tiempo y cuáquero, dedicó buena parte de su vida a intentar entender matemáticamente por qué los Estados van a la guerra. Su obra *Arms and Insecurity*, publicada de manera póstuma (Richardson, 1960), contiene uno de los sistemas acoplados más famosos de las ciencias sociales.

El modelo cabe en dos líneas. Sean $x$ e $y$ los gastos militares de dos países vecinos. Cada uno aumenta su gasto en proporción al del otro, porque se siente amenazado; lo reduce en proporción al propio, porque armarse es caro; y tiene un término constante que recoge agravios o buena voluntad:

$$
\frac{dx}{dt}=ay-mx+g,\qquad \frac{dy}{dt}=bx-ny+h.
$$

Los coeficientes $a$ y $b$ miden la reactividad, $m$ y $n$ la fatiga, $g$ y $h$ la disposición de fondo. Todos los términos tienen unidad de gasto por año.

Con esto se pueden hacer preguntas que en prosa serían interminables. ¿Puede existir un nivel de armamento en el que ninguno de los dos quiera cambiar? Sí: basta resolver las dos ecuaciones igualadas a cero. Si existe, ¿es una paz armada estable o el filo de una navaja? Depende de una sola comparación: el equilibrio es estable si el producto de las fatigas supera al producto de las reactividades, $mn>ab$. Si $ab>mn$, cualquier desviación hacia arriba se alimenta a sí misma y los dos gastos crecen sin límite dentro del modelo.

Ahora piensa en un observador que mira dos décadas de presupuestos militares planos. ¿Puede concluir que la relación entre los dos países era estable? **No.** Un equilibrio inestable también es un equilibrio: mientras nada empuje, los gastos se quedan quietos. La diferencia solo se revela ante una perturbación. Y piensa en el caso opuesto: otro observador ve que, tras un incidente fronterizo, ambos presupuestos suben con fuerza durante ocho años. ¿Puede concluir que la relación era inestable? **Tampoco**, como verás: algunos sistemas estables amplifican mucho antes de volver.

El caso fija el programa de la clase. Quietud, equilibrio y estabilidad son tres cosas. La primera es una propiedad de la serie observada, la segunda es una propiedad de las ecuaciones en un punto y la tercera es una propiedad de cómo responden las ecuaciones cerca de ese punto.

## 🎯 Propósito

Richardson deja una trampa puesta para cualquiera que lea series históricas. Veinte años de presupuestos militares planos no prueban que dos países estuvieran en paz estable, y ocho años de subida brusca no prueban que estuvieran al borde del abismo. La palabra «equilibrio» está haciendo tres trabajos a la vez, y conviene despedirla de dos.

Cuando un historiador escribe que un orden se mantuvo en equilibrio puede querer decir que nada cambiaba, que las fuerzas se compensaban o que el sistema habría vuelto a su sitio después de un golpe. En un modelo esas son tres frases distintas, y se comprueban de tres maneras. Aquí vas a aprender a preguntar, en orden: dónde podría quedarse quieto este sistema, qué pasa si lo aparto un poco de ahí y, lo menos conocido, qué le ocurre en el camino de vuelta. Porque un sistema estable puede amplificar un golpe durante años antes de disolverlo, y quien lo vivió no lo llamaría estable.

Casi todo se puede hacer con lápiz: nulclinas, un cruce de curvas y dos números de una matriz (la traza y el determinante). Lo practicarás con una provincia inventada que vive de un tributo y de la guarnición que lo cobra, y verás cómo un Estado puede seguir siendo técnicamente estable mientras tarda cada vez más en levantarse. Es la pregunta que le debíamos al ciclo de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md): antes de admirar que oscile, saber alrededor de qué.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Escribir** un sistema de dos ecuaciones diferenciales acopladas a partir de un argumento de interdependencia.
2. **Construir** nulclinas y localizar equilibrios como sus intersecciones.
3. **Linealizar** el sistema alrededor de un equilibrio calculando la matriz jacobiana.
4. **Clasificar** equilibrios en nodos, focos, sillas y centros mediante traza y determinante.
5. **Calcular** tiempos característicos de retorno y períodos de oscilaciones amortiguadas.
6. **Reconocer** el crecimiento transitorio en sistemas asintóticamente estables y sus implicaciones para la lectura de series cortas.
7. **Distinguir** en un texto histórico entre quietud observada, compensación de fuerzas y estabilidad frente a perturbaciones.

**Prerrequisitos:** matrices ([C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)), dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)) e integración numérica ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)). Se usan derivadas parciales a nivel elemental y la fórmula de la ecuación cuadrática.

## 🧩 Conceptos clave

**Sistema acoplado.** Es un sistema en que lo que le pasa a una variable depende de otra, y viceversa. El gasto militar de un país responde al del vecino, y el del vecino al suyo: ninguno se entiende por separado. Matemáticamente, la tasa de cambio de $x$ debe cambiar cuando cambia $y$ (la derivada parcial de $dx/dt$ respecto de $y$ no es cero). Dos series que suben juntas porque ambas responden a una tercera, como una sequía o el precio del cobre, no forman un sistema acoplado entre sí, aunque en un gráfico lo parezcan.

**Nulclina.** Es la curva de los estados en los que una de las variables deja de cambiar. Imagina el plano donde un eje es el gasto del país $x$ y el otro el de $y$: la nulclina de $x$ marca todas las combinaciones en que $x$ no sube ni baja, y al cruzarla $x$ pasa de crecer a decrecer. Se obtiene igualando a cero la tasa de esa variable, $dx/dt=0$, y despejando. No es una línea de tendencia ajustada a una nube de datos, que describe observaciones y no una regla de movimiento.

**Equilibrio (punto fijo).** Es el estado en que todas las variables dejan de cambiar al mismo tiempo, y por eso es el punto donde se cruzan las nulclinas. Que una sola variable esté quieta no basta: el máximo de una población dentro de un ciclo tiene $dN/dt=0$ un instante, pero la otra variable sigue moviéndose y el sistema pasa de largo. Si te preguntas «¿dónde podría quedarse este sistema sin que nada lo empuje?», la respuesta son sus equilibrios.

**Matriz jacobiana.** Es una tabla con la sensibilidad de cada tasa a cada variable, calculada en un punto: cuánto cambia $dx/dt$ si muevo un poco $x$, cuánto si muevo un poco $y$, y lo mismo para $dy/dt$. Evaluada en un equilibrio, funciona como un microscopio, porque sus autovalores dicen cómo evolucionan las desviaciones pequeñas. No la confundas con una matriz de correlaciones entre series históricas, que tiene la misma forma cuadrada y no dice nada sobre estabilidad.

**Estabilidad asintótica local.** Un equilibrio es estable en este sentido si, al apartarlo un poco, el sistema vuelve; más exactamente, si toda perturbación suficientemente pequeña termina por desaparecer. En la práctica se comprueba mirando el jacobiano: basta que todos sus autovalores tengan parte real negativa. Que un régimen haya durado ochenta años no demuestra estabilidad, porque quizá nadie lo empujó justo en la dirección que lo derribaba.

**Resiliencia.** La palabra tiene dos sentidos que conviene separar. Para la ingeniería es la rapidez del retorno al equilibrio tras un golpe, que se calcula con los autovalores. Para C. S. Holling es cuánta perturbación puede absorber el sistema sin saltar a otro régimen (Holling, 1973), y eso se mide con el tamaño de la cuenca de atracción. Decir que una sociedad fue resiliente porque sobrevivió, sin precisar ante qué golpe ni en cuál de los dos sentidos, es una tautología: sobrevivió porque sobrevivió.

## 📖 Desarrollo

### Pensar en el plano

Con dos variables, el estado del sistema es un punto en un plano y la ecuación asigna a cada punto una flecha: hacia dónde se movería el sistema si estuviera allí. Una trayectoria es una curva que sigue las flechas. Esta manera de mirar, el **plano de fases**, permite ver toda la conducta posible de una vez, en lugar de una corrida por vez. Steven Strogatz ofrece la mejor introducción disponible (Strogatz, 2015), y James Murray muestra su uso sistemático en modelos biológicos que son parientes directos de los demográficos (Murray, 2002).

El procedimiento es siempre el mismo. Se dibujan las nulclinas. Se marcan sus intersecciones, que son los equilibrios. En cada región entre nulclinas se determina el signo de ambas derivadas, lo que da la dirección aproximada de las flechas. Y se comprueba qué ocurre en los bordes: si las variables representan cantidades no negativas, las flechas no deben empujar fuera del cuadrante positivo.

En el modelo de Richardson las nulclinas son rectas. La de $x$ es $x=(ay+g)/m$: el gasto que el primer país considera suficiente dado el del segundo. La de $y$ es $y=(bx+h)/n$. Son, en lenguaje de economistas, funciones de reacción. Su intersección es

$$
x^*=\frac{ah+ng}{mn-ab},\qquad y^*=\frac{bg+mh}{mn-ab}.
$$

Mira el denominador. Cuando $mn$ se acerca a $ab$, el equilibrio se aleja hacia valores enormes, y cuando $ab$ supera a $mn$, con $g$ y $h$ positivos, la intersección cae en valores negativos, que no tienen sentido como gastos. La pérdida de estabilidad y la desaparición de la paz armada ocurren juntas.

### Linealizar: el microscopio

Fuera de los modelos lineales, las nulclinas son curvas y puede haber varios equilibrios. La herramienta general es mirar de muy cerca. Sea

$$
\frac{dx}{dt}=f(x,y),\qquad \frac{dy}{dt}=g(x,y),
$$

con un equilibrio en $(x^*,y^*)$. Si $u$ y $v$ son desviaciones pequeñas respecto de él, en primera aproximación evolucionan según

$$
\frac{d}{dt}\begin{pmatrix}u\\ v\end{pmatrix}=J\begin{pmatrix}u\\ v\end{pmatrix},\qquad J=\begin{pmatrix}\partial f/\partial x & \partial f/\partial y\\ \partial g/\partial x & \partial g/\partial y\end{pmatrix}_{(x^*,y^*)}.
$$

Los autovalores $\lambda$ de $J$ satisfacen

$$
\lambda^2-\tau\lambda+\Delta=0,
$$

donde $\tau$ es la traza de $J$ (suma de la diagonal) y $\Delta$ su determinante. De estos dos números sale la clasificación completa de los casos genéricos.

### Cuatro maneras de estar quieto

**Silla** ($\Delta<0$). Hay un autovalor positivo y uno negativo. Existe una dirección por la que el sistema se acerca y otra por la que se aleja, y casi cualquier perturbación termina alejándose. Es inestable. Históricamente es el tipo más traicionero, porque el sistema puede pasar mucho tiempo acercándose antes de salir despedido.

**Nodo** ($\Delta>0$, $\tau^2>4\Delta$). Ambos autovalores son reales y del mismo signo. Si $\tau<0$, las perturbaciones decaen sin oscilar; si $\tau>0$, crecen sin oscilar.

**Foco** ($\Delta>0$, $\tau^2<4\Delta$, $\tau\neq 0$). Los autovalores son complejos. Las perturbaciones giran: se amortiguan en espiral si $\tau<0$ y crecen en espiral si $\tau>0$. Un foco estable produce oscilaciones que se apagan, con período $2\pi/\omega$, donde $\omega$ es la parte imaginaria.

**Centro** ($\Delta>0$, $\tau=0$). Los autovalores son imaginarios puros y la linealización predice órbitas cerradas. Es un caso frontera: la aproximación lineal no basta para decidir, y términos pequeños pueden convertirlo en foco estable o inestable. [C085](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md) se encontrará con uno famoso.

El diagrama siguiente resume el procedimiento.

```mermaid
flowchart TD
    A[Calcular equilibrio] --> B[Evaluar jacobiano J]
    B --> C{"¿Determinante negativo?"}
    C -->|Sí| D["Silla: inestable"]
    C -->|No| E{"¿Signo de la traza?"}
    E -->|Positiva| F{"¿Traza al cuadrado menor que 4 det?"}
    E -->|Negativa| G{"¿Traza al cuadrado menor que 4 det?"}
    E -->|Cero| H["Centro lineal: hace falta análisis no lineal"]
    F -->|Sí| I["Foco inestable: oscila y crece"]
    F -->|No| J["Nodo inestable: crece sin oscilar"]
    G -->|Sí| K["Foco estable: oscila y se apaga"]
    G -->|No| L["Nodo estable: vuelve sin oscilar"]
```

La justificación de que el microscopio no miente, es decir, de que la conducta lineal coincide cualitativamente con la no lineal cerca del equilibrio, es un teorema que exige que ningún autovalor tenga parte real nula. Morris Hirsch, Stephen Smale y Robert Devaney lo presentan con sus hipótesis (Hirsch et al., 2013).

### Tiempos: la estabilidad que no llega a verse

Que un equilibrio sea estable es una afirmación sobre el límite cuando el tiempo crece. Para la historia importa cuánto tiempo. Si el autovalor dominante es $\lambda=-0{,}01$ por año, una perturbación se reduce a $1/e$ de su tamaño en cien años. Un sistema así es formalmente estable y, para cualquier contemporáneo, indistinguible de uno que no vuelve. Calcular el **tiempo característico de retorno**, $1/|\mathrm{Re}\,\lambda|$, y compararlo con la duración del período estudiado debería ser un reflejo.

La comparación tiene tres resultados posibles. Si el tiempo de retorno es mucho menor que el intervalo entre perturbaciones, es razonable tratar la serie como fluctuaciones alrededor de un equilibrio. Si es comparable, el sistema está permanentemente en transición y el equilibrio es una referencia que nunca se observa. Si es mucho mayor que el período estudiado, hablar de equilibrio no aporta nada: lo que se ve es la dinámica transitoria.

### Estable y explosivo a la vez

Hay un resultado menos intuitivo. Cuando el jacobiano no es simétrico —y en sistemas sociales casi nunca lo es, porque la influencia de $x$ sobre $y$ no tiene por qué igualar la de $y$ sobre $x$— una perturbación puede **crecer mucho antes de decaer**, aunque todos los autovalores tengan parte real negativa. El fenómeno recibió gran atención en dinámica de fluidos (Trefethen et al., 1993) y fue trasladado a ecología por Michael Neubert y Hal Caswell, que distinguieron entre la tasa asintótica de retorno y la reactividad inicial del equilibrio (Neubert y Caswell, 1997).

El ejemplo mínimo es

$$
J=\begin{pmatrix}-0{,}1 & 2\\ 0 & -0{,}2\end{pmatrix}.
$$

Los autovalores son $-0{,}1$ y $-0{,}2$: nodo estable. Pero si se perturba solo $y$ en una unidad, el término 2 traslada esa desviación hacia $x$, que sube hasta unas cinco unidades antes de empezar a bajar. Un cronista que viviera esos años escribiría que el orden se derrumbaba.

La implicación metodológica es seria. Inferir inestabilidad a partir de una amplificación observada durante una década, o inferir estabilidad a partir de una década tranquila, son errores simétricos. Con series cortas, la conducta transitoria puede dominar por completo.

### Varios equilibrios y cuencas

Los sistemas no lineales pueden tener dos o más equilibrios estables separados por uno inestable. Cada equilibrio estable tiene una **cuenca de atracción**: el conjunto de estados iniciales desde los que se llega a él. Aquí el sentido de resiliencia de Holling se vuelve operativo, porque un equilibrio con retorno rápido puede tener una cuenca pequeña, de modo que perturbaciones moderadas lo saquen hacia otro régimen. La pregunta de qué ocurre cuando, al cambiar un parámetro, una cuenca se encoge hasta desaparecer es la de [C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md), y la de si se puede detectar con anticipación es la de [C087](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md).

Robert May aplicó el análisis de autovalores a comunidades ecológicas con muchas especies y mostró que, bajo supuestos de interacción aleatoria, aumentar el número y la intensidad de las conexiones tiende a desestabilizar (May, 1973). El resultado se cita a menudo en discusiones sobre sistemas políticos o financieros muy interconectados. Conviene citarlo con sus supuestos: las interacciones reales no son aleatorias, y esa diferencia puede invertir conclusiones.

### Medir: qué haría falta para hablar de estabilidad histórica

Para sostener empíricamente que un orden era estable en el sentido técnico se necesitan, como mínimo, tres cosas. Primero, **perturbaciones identificables y de origen externo**: una epidemia, una sequía, una caída de precios internacionales, algo cuya ocurrencia no haya sido producida por el propio estado del sistema. Segundo, **observación de la respuesta durante un plazo comparable al tiempo de retorno**. Tercero, **varias perturbaciones en direcciones distintas**, porque un sistema puede absorber golpes demográficos y ser frágil ante golpes fiscales.

Hay un cuarto problema, más profundo. Los coeficientes del jacobiano describen cómo reaccionan actores, y los actores pueden cambiar su manera de reaccionar cuando cambia el régimen o cuando aprenden. La formulación clásica de esta dificultad en economía es la crítica de Robert Lucas a la evaluación de políticas con relaciones estimadas bajo otro régimen (Lucas, 1976). Un análisis de estabilidad supone que las reglas de reacción se mantienen mientras el sistema responde, y en las crisis políticas ese suele ser el supuesto menos creíble.

### Frontera: equilibrio como método y como ideología

Paul Samuelson formuló como principio que el análisis de estática comparativa —cómo cambia el equilibrio cuando cambia un parámetro— solo tiene sentido acompañado de un análisis dinámico que muestre que el equilibrio es estable (Samuelson, 1947). Es una regla de higiene que sigue vigente: decir que un impuesto mayor eleva la guarnición de equilibrio no informa nada si ese equilibrio es una silla.

La crítica opuesta también debe tomarse en serio. Organizar la historia alrededor de equilibrios puede hacer que todo cambio parezca desviación y que la permanencia parezca el estado natural, con lo que se vuelve invisible la coerción necesaria para mantenerla. Un sistema de encomienda puede tener un punto fijo estable en tributo y guarnición; que lo tenga no dice nada sobre su justicia ni sobre su costo humano. La respuesta no es abandonar la herramienta, sino incluir entre las variables o entre las salidas informadas aquello que el equilibrio cuesta.

## 🧮 Ejemplo trabajado

![Plano de fases de la provincia ficticia: al subir la deserción de 0,50 a 0,75 el equilibrio pasa de 400 a 200 soldados y el tiempo de recuperación de 2 a 6,4 años](../../assets/diagramas/clases/C051-ejemplo.svg)

Una provincia **ficticia** tiene dos variables: el tributo anual recaudado $T$, en miles de fanegas, y la guarnición $G$, en cientos de soldados. La guarnición permite recaudar, con rendimientos decrecientes por resistencia local; el tributo se erosiona por evasión en proporción a su nivel. El tributo financia reclutamiento y la guarnición se deshace por deserción. Los parámetros son inventados:

$$
\frac{dT}{dt}=4G-0{,}5G^2-T,\qquad \frac{dG}{dt}=0{,}25T-0{,}5G.
$$

**Paso 1. Nulclinas.** La de $T$ es la parábola $T=4G-0{,}5G^2$. La de $G$ es la recta $T=2G$.

**Paso 2. Equilibrios.** Igualando, $4G-0{,}5G^2=2G$, es decir $G(2-0{,}5G)=0$. Hay dos soluciones: $G=0$ con $T=0$ (provincia sin Estado) y $G=4$ con $T=8$ (400 soldados y 8.000 fanegas al año).

**Paso 3. Jacobiano general.** Derivando,

$$
J=\begin{pmatrix}-1 & 4-G\\ 0{,}25 & -0{,}5\end{pmatrix}.
$$

**Paso 4. Clasificar el origen.** En $G=0$, la traza es $-1{,}5$ y el determinante es $0{,}5-1=-0{,}5$. Determinante negativo: silla. La ausencia de Estado es inestable en este modelo; una guarnición pequeña con algo de tributo se autoalimenta.

**Paso 5. Clasificar el equilibrio con Estado.** En $G=4$, el término $4-G$ es cero:

$$
J^*=\begin{pmatrix}-1 & 0\\ 0{,}25 & -0{,}5\end{pmatrix}.
$$

Traza $-1{,}5$, determinante $0{,}5$, y $\tau^2-4\Delta=2{,}25-2=0{,}25>0$. Los autovalores son $\lambda=(-1{,}5\pm 0{,}5)/2$, es decir $-0{,}5$ y $-1$. Nodo estable: las desviaciones pequeñas se disuelven sin oscilar.

**Paso 6. Tiempo de retorno.** El autovalor más lento es $-0{,}5$ por año, de modo que el tiempo característico es de 2 años. Tras seis años queda alrededor de $e^{-3}\approx 5\%$ del componente lento.

**Paso 7. Estática comparativa.** Supón que mejora la paga de desertar y la tasa de deserción sube de 0,5 a 0,75. La nueva nulclina de $G$ es $T=3G$, y el equilibrio con Estado cumple $4G-0{,}5G^2=3G$, de donde $G=2$ y $T=6$. Un aumento del 50 % en la tasa de deserción **reduce la guarnición a la mitad** y el tributo en un 25 %. El nuevo jacobiano tiene $\partial f/\partial G=2$, traza $-1{,}75$ y determinante $0{,}75-0{,}5=0{,}25$; sigue siendo estable.

**Paso 8. Tiempo de retorno tras el deterioro.** Los nuevos autovalores resuelven $\lambda^2+1{,}75\lambda+0{,}25=0$, con raíces aproximadas $-0{,}157$ y $-1{,}593$. El tiempo característico pasó de 2 a unos **6,4 años**. El Estado sigue siendo estable y tarda más del triple en recuperarse de un golpe.

**Paso 9. El límite.** Con tasa de deserción $d$, el equilibrio con Estado cumple $G=2(4-4d)$, que se anula en $d=1$. A medida que $d$ se acerca a 1, ese equilibrio se funde con el origen y su tiempo de retorno crece sin cota.

| Deserción $d$ | $G^*$ | $T^*$ | Autovalor lento | Tiempo de retorno (años) |
|---|---|---|---|---|
| 0,50 | 4,0 | 8,00 | −0,500 | 2,0 |
| 0,75 | 2,0 | 6,00 | −0,157 | 6,4 |
| 0,90 | 0,8 | 2,88 | −0,054 | 18,5 |
| 0,95 | 0,4 | 1,52 | −0,026 | 38,5 |

**Paso 10. Frase para el informe.** «En este modelo ficticio el equilibrio con Estado es localmente estable para tasas de deserción inferiores a 1, pero su tiempo de retorno pasa de 2 a unos 38 años entre tasas de 0,50 y 0,95. La afirmación de que el orden provincial era estable es verdadera en sentido técnico y engañosa en sentido histórico para la parte alta del rango.»

## 💻 Práctica en código

El programa calcula autovalores sin bibliotecas externas, reproduce la tabla del ejemplo y muestra el crecimiento transitorio de la matriz no simétrica discutida en el desarrollo. Datos **sintéticos**.

```python
import cmath

def autovalores(a, b, c, d):
    tr, det = a + d, a * d - b * c
    raiz = cmath.sqrt(tr * tr - 4 * det)
    return (tr + raiz) / 2, (tr - raiz) / 2

def clasificar(a, b, c, d):
    tr, det = a + d, a * d - b * c
    if det < 0: return "silla"
    if abs(tr) < 1e-12: return "centro lineal"
    forma = "foco" if tr * tr < 4 * det else "nodo"
    return f"{forma} {'estable' if tr < 0 else 'inestable'}"

def equilibrio(desercion):
    G = 2 * (4 - 4 * desercion)
    T = 4 * desercion * G
    J = (-1.0, 4 - G, 0.25, -desercion)
    return G, T, J

print("origen con d=0.5:", clasificar(-1, 4, 0.25, -0.5))
print("\n   d     G*     T*   tipo           retorno")
for d in (0.50, 0.75, 0.90, 0.95):
    G, T, J = equilibrio(d)
    lento = max(l.real for l in autovalores(*J))
    print(f"{d:5.2f} {G:6.2f} {T:6.2f}  {clasificar(*J):13s} {-1/lento:6.1f} anios")

def trayectoria(J, u, v, anios, h=0.01):
    a, b, c, d = J
    serie = [(0.0, u, v)]
    for i in range(1, int(anios / h) + 1):
        u, v = u + h * (a * u + b * v), v + h * (c * u + d * v)
        serie.append((i * h, u, v))
    return serie

J = (-0.1, 2.0, 0.0, -0.2)
print("\nautovalores:", [round(l.real, 3) for l in autovalores(*J)], "->", clasificar(*J))
serie = trayectoria(J, 0.0, 1.0, 80)
t_max, u_max, _ = max(serie, key=lambda p: p[1])
print(f"perturbacion inicial 1.00; maximo de x: {u_max:.2f} en el anio {t_max:.1f}")
for anio in (5, 10, 20, 40, 80):
    t, u, v = serie[anio * 100]
    print(f"  anio {anio:2d}: x = {u:6.3f}   y = {v:6.3f}")

print("\nRichardson: gasto tras 30 anios partiendo del equilibrio + 1")
for a in (0.3, 0.6):
    m = 0.5
    J = (-m, a, a, -m)
    s = trayectoria(J, 1.0, 1.0, 30)
    print(f"  reactividad {a}: {clasificar(*J):14s} desviacion final {s[-1][1]:9.3f}")
```

La primera parte confirma la tabla del ejemplo trabajado, incluido el alargamiento del tiempo de retorno. La segunda es la más importante: la matriz es un nodo estable y, sin embargo, una perturbación de tamaño uno en $y$ produce una desviación de $x$ varias veces mayor, con un máximo que llega años después del golpe. La tercera parte es el modelo de Richardson en desviaciones: con reactividad menor que la fatiga, el incidente se disuelve; con reactividad mayor, el mismo incidente inicia una carrera.

Extensiones. Primera: cambia el 2 de la matriz no simétrica por 0,2 y por 8 y relaciona el tamaño del pico con el acoplamiento. Segunda: perturba solo $x$ en lugar de $y$ y explica por qué no hay pico: la dirección del golpe importa. Tercera: añade ruido anual a la trayectoria estable y genera veinte series de quince años; intenta decidir a ojo cuáles vienen de un sistema estable y cuáles de uno con $a=0{,}6$ en el modelo de Richardson.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es el aparato matemático: cómo se clasifican los equilibrios por sus autovalores, la condición $mn>ab$ del modelo de Richardson y la posibilidad de que un sistema lineal estable amplifique un golpe antes de absorberlo. Son resultados demostrados, y no dependen de ningún dato histórico.

En un escalón más bajo está la utilidad de este análisis para la historia comparada. Preguntar por funciones de reacción, tiempos de retorno y direcciones de fragilidad ha ordenado discusiones reales en economía política, relaciones internacionales y ecología humana. Pero que la pregunta sea fértil no quiere decir que los coeficientes puedan estimarse.

Se discute si las carreras armamentistas históricas se parecen al modelo de Richardson. El gasto militar responde también a ciclos fiscales, a la política interna, a intereses corporativos y a la tecnología disponible, y separar la reacción al rival de una tendencia que ambos comparten es un problema de identificación difícil ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)). Como punto de referencia conceptual el modelo sigue vivo; como descripción estimada de casos concretos, su historial es irregular.

Lo que no se puede hacer es inferir estabilidad de la duración de un régimen: la duración mezcla la estabilidad del sistema con la suerte en la secuencia de golpes. Para preguntas de duración conviene el análisis de supervivencia de [C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md), y aun allí la lectura causal pide cuidado. Tampoco hay base para decir que las sociedades tienden a equilibrios, que uno estable sea preferible a uno inestable, que la ausencia de cambio observado pruebe una compensación de fuerzas, o que los resultados de matrices aleatorias sobre estabilidad y conectividad puedan trasladarse a sistemas políticos sin justificar sus supuestos.

## 🌎 Desde Chile y América Latina

El Cono Sur ofrece un laboratorio natural para pensar el modelo de Richardson. Entre la década de 1890 y 1902, Argentina y Chile, en medio de disputas limítrofes, se embarcaron en una carrera naval costosa con compras de acorazados y cruceros en astilleros europeos. La tensión se desactivó con los Pactos de Mayo de 1902, que incluyeron un sistema de arbitraje y una convención de limitación de armamentos navales, con cancelación o venta de buques encargados.

La tentación es leer el episodio como un sistema con $ab>mn$ que fue devuelto a la estabilidad por un tratado que bajó la reactividad. Puede ser una lectura útil, pero hay que ver qué deja sin resolver. Los pactos se firmaron en un contexto de restricción fiscal en ambos países y de presión diplomática y financiera británica; es decir, pudieron subir $m$ y $n$, la fatiga, tanto como bajar $a$ y $b$. Ambas intervenciones estabilizan en el modelo y tienen interpretaciones históricas muy distintas. Un ejercicio de tesis razonable consistiría en preguntar qué fuentes permitirían distinguirlas: correspondencia diplomática, debates parlamentarios sobre presupuesto, series de gasto naval anteriores y posteriores.

Hay un contrapunto regional. Miguel Ángel Centeno mostró que, en comparación con Europa, América Latina tuvo relativamente pocas guerras interestatales intensas y Estados cuya capacidad fiscal no se construyó del modo que predice la secuencia guerra-impuestos (Centeno, 2002). En términos de esta clase, el acoplamiento entre guarnición y tributo del ejemplo trabajado puede ser débil cuando el Estado dispone de rentas de aduana o de exportación: la variable $T$ deja de depender de $G$ y empieza a depender de un precio externo. Para el Chile salitrero, un modelo con ese acoplamiento interno sería el modelo equivocado, por elegante que fuera su plano de fases.

La tradición latinoamericana de economía del desarrollo aporta además una advertencia sobre la palabra misma. Aníbal Pinto, en *Chile, un caso de desarrollo frustrado* (Pinto, 1959), y después Osvaldo Sunkel y Pedro Paz (Sunkel y Paz, 1970), describieron configuraciones que podían persistir largo tiempo —especialización exportadora, desigualdad, bajo crecimiento— sin que esa persistencia tuviera nada de deseable. En el lenguaje de esta clase, sería un equilibrio de bajo nivel con una cuenca de atracción amplia: un estado donde el sistema se queda y al que vuelve aunque lo empujen. La pregunta de política cambia por completo: deja de ser cómo restaurar el equilibrio y pasa a ser qué perturbación sacaría al sistema de su cuenca.

## 🛠️ Taller y ejercicios

**Taller: ¿estable o solo quieto?** Escoge un orden político o fiscal que algún autor haya llamado estable (o inestable) y ponle a prueba el adjetivo. Define dos variables de estado con unidades, escribe las ecuaciones más simples que respeten el argumento, dibuja a mano el plano de fases con sus nulclinas y clasifica los equilibrios para dos juegos de parámetros. Calcula en años cuánto tarda en volver tras un golpe. Cierra con media página titulada «Qué observación distinguiría estabilidad de quietud en este caso» y, debajo, inventa la perturbación que más daño le haría a tu modelo porque no la puede representar. Si lo haces con otras personas, que otra haga de historiador escéptico y proponga esa perturbación.

**Ejercicio 1 (básico).** En el modelo de Richardson con $a=0{,}2$, $b=0{,}3$, $m=0{,}5$, $n=0{,}4$, $g=1$ y $h=1$, calcula el equilibrio y decide si es estable.

<details>
<summary>Solución</summary>

El denominador es $mn-ab=0{,}20-0{,}06=0{,}14$. Entonces $x^*=(ah+ng)/0{,}14=(0{,}2+0{,}4)/0{,}14\approx 4{,}29$ e $y^*=(bg+mh)/0{,}14=(0{,}3+0{,}5)/0{,}14\approx 5{,}71$. El jacobiano tiene traza $-0{,}9$ y determinante $0{,}14$, positivo; con traza negativa el equilibrio es estable. Como $\tau^2-4\Delta=0{,}81-0{,}56>0$, es un nodo estable.

</details>

**Ejercicio 2 (básico-intermedio).** Clasifica los equilibrios cuyos jacobianos son: (a) $\begin{pmatrix}-1 & -2\\ 2 & -1\end{pmatrix}$; (b) $\begin{pmatrix}1 & 3\\ 2 & 1\end{pmatrix}$; (c) $\begin{pmatrix}0 & -1\\ 1 & 0\end{pmatrix}$.

<details>
<summary>Solución</summary>

(a) Traza $-2$, determinante $1+4=5$; $\tau^2-4\Delta=4-20<0$: foco estable, con autovalores $-1\pm 2i$ y período $2\pi/2=\pi$ unidades de tiempo. (b) Traza 2, determinante $1-6=-5$: silla, independientemente de la traza. (c) Traza 0, determinante 1: centro lineal; la linealización no decide la estabilidad del sistema no lineal original y hace falta otro argumento.

</details>

**Ejercicio 3 (intermedio).** En la provincia ficticia del ejemplo, una reforma cambia la ecuación de la guarnición a $dG/dt=0{,}5T-0{,}5G$, es decir, duplica el reclutamiento por fanega. Calcula el equilibrio con Estado y su tipo.

<details>
<summary>Solución</summary>

La nulclina de $G$ pasa a ser $T=G$. Igualando, $4G-0{,}5G^2=G$, de donde $G=6$ y $T=6$. El jacobiano es $\begin{pmatrix}-1 & -2\\ 0{,}5 & -0{,}5\end{pmatrix}$, porque $4-G=-2$. Traza $-1{,}5$, determinante $0{,}5+1=1{,}5$, y $\tau^2-4\Delta=2{,}25-6<0$: foco estable. La guarnición es mayor, el tributo es menor que antes (6 contra 8) porque la guarnición está más allá del máximo de la parábola, y el retorno ahora es oscilatorio.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo ficticio afirma que un sistema de partidos era inestable porque la polarización se triplicó durante los cinco años posteriores a un escándalo. Escribe la objeción basada en crecimiento transitorio y propone dos análisis que la resolverían.

<details>
<summary>Solución</summary>

Un sistema lineal con todos sus autovalores de parte real negativa y jacobiano no simétrico puede amplificar varias veces una perturbación antes de disolverla, de modo que triplicarse en cinco años es compatible con estabilidad asintótica. Primer análisis: extender la serie hasta cubrir varias veces el tiempo característico estimado y comprobar si la desviación decae. Segundo: buscar otras perturbaciones de origen externo, en otros años, y comparar respuestas; si todas amplifican y ninguna decae, la hipótesis de inestabilidad gana apoyo. En ambos casos hay que considerar que las reglas de reacción pueden haber cambiado tras el escándalo.

</details>

**Ejercicio 5 (avanzado).** Demuestra que en el modelo simétrico de Richardson ($a=b$, $m=n$) las desviaciones en la suma $u+v$ y en la diferencia $u-v$ evolucionan por separado, halla sus tasas e interpreta qué modo se desestabiliza primero cuando crece $a$.

<details>
<summary>Solución</summary>

Las ecuaciones en desviaciones son $du/dt=av-mu$ y $dv/dt=au-mv$. Sumándolas, $d(u+v)/dt=(a-m)(u+v)$; restándolas, $d(u-v)/dt=-(a+m)(u-v)$. Los autovalores son $a-m$ y $-(a+m)$. Con $a,m>0$, el modo diferencia siempre decae, mientras que el modo suma cambia de signo en $a=m$, que es la condición $ab=mn$. La desigualdad entre los dos arsenales tiende a corregirse y lo que se desboca es el nivel conjunto: una carrera armamentista es la inestabilidad del modo común.

</details>

## ⚠️ Errores frecuentes

**Llamar equilibrio a una serie plana.** Una serie sin tendencia puede corresponder a un equilibrio estable, a uno inestable no perturbado, a un transitorio lento o a una interpolación hecha por quien construyó los datos.

**Clasificar sin evaluar en el punto.** El jacobiano de un sistema no lineal cambia con el estado. Calcularlo en forma general y concluir sobre estabilidad sin sustituir las coordenadas del equilibrio produce respuestas sin contenido.

**Mirar solo el signo de los autovalores.** Un autovalor de $-0{,}005$ por año es negativo y describe un retorno de dos siglos. El signo sin la magnitud rara vez sirve a un historiador.

**Hacer estática comparativa sobre un equilibrio inestable.** Si el punto al que se refiere la comparación no atrae al sistema, saber cómo se desplaza con un parámetro no predice nada observable.

**Ignorar la dirección de la perturbación.** Un sistema puede absorber un golpe en una variable y amplificar otro del mismo tamaño en la otra. Probar la robustez con un solo tipo de choque da una impresión falsa.

**Inferir deseabilidad de la estabilidad.** Que un arreglo se sostenga no es un argumento a su favor. Informa junto al equilibrio qué nivel de coerción, pobreza o mortalidad implica.

## ✅ Autoevaluación y rúbrica

Vuelve a los dos observadores del caso de apertura, el de los presupuestos planos y el de la subida de ocho años. Si respondes bien a esto, ya sabrías qué decirle a cada uno:

1. ¿Qué diferencia hay entre quietud, equilibrio y estabilidad? Da un ejemplo de cada par que no coincida.
2. ¿Qué dice la condición $mn>ab$ en palabras, sin símbolos?
3. ¿Por qué un determinante negativo basta para afirmar inestabilidad, sin mirar la traza?
4. ¿Cómo puede crecer cinco veces una perturbación en un sistema cuyos autovalores son todos negativos?
5. En el ejemplo trabajado, ¿qué le ocurre al tiempo de retorno cuando la deserción se acerca a 1, y por qué importa para [C087](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md)?
6. ¿Qué evidencia permitiría distinguir un tratado que redujo la reactividad de uno que aumentó la fatiga fiscal?

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Formulación del sistema | 20 % | Variables sin unidades | Ecuaciones consistentes | Cada término vinculado al argumento del autor |
| Plano de fases | 20 % | Ausente | Nulclinas y equilibrios correctos | Direcciones de flujo y cuencas |
| Clasificación | 25 % | Errónea o sin cálculo | Jacobiano y tipo correctos | Dos regímenes de parámetros comparados |
| Tiempos | 15 % | No se calculan | Tiempo de retorno en años | Comparado con la frecuencia de perturbaciones |
| Contraste empírico | 20 % | Se afirma estabilidad por duración | Propone una perturbación observable | Propone varias, en direcciones distintas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un equilibrio es un punto donde nada cambia, para todas las variables a la vez.
> - Puede ser estable (vuelve tras un empujón) o inestable (se aleja).
> - No basta saber si vuelve: importa cuánto tarda.
> - Un sistema estable puede agrandar un golpe durante un tiempo antes de absorberlo.
> - Que un orden sea estable no significa que sea bueno.
>
> **Si te quedas con una sola idea:** estar quieto y ser estable son dos cosas distintas.
>
> 💡 **Tip:** Si las matrices te frenan, quédate primero con los dibujos del plano. Entiende hacia dónde apuntan las flechas y después vuelve a los autovalores.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Richardson, L. F. (1960). *Arms and Insecurity*. Boxwood Press. — El modelo de carrera armamentista en la versión del autor. Leer la derivación inicial y luego sus dudas sobre los coeficientes.
- Strogatz, S. H. (2015). *Nonlinear Dynamics and Chaos*. Westview Press. — La introducción recomendada a planos de fases y bifurcaciones. Estudiar los capítulos sobre sistemas lineales y plano de fases.
- Hirsch, M. W., Smale, S., Devaney, R. L. (2013). *Differential Equations, Dynamical Systems, and an Introduction to Chaos*. Academic Press. — Tratamiento con demostraciones. Consultar el teorema de linealización y sus hipótesis.
- Murray, J. D. (2002). *Mathematical Biology I: An Introduction*. Springer. — Muchos ejemplos trabajados de sistemas acoplados de dos variables. Útil para practicar.
- Holling, C. S. (1973). *Resilience and stability of ecological systems*. Annual Review of Ecology and Systematics. — Origen de la distinción entre dos sentidos de resiliencia. Leer con ejemplos históricos en mente.
- May, R. M. (1973). *Stability and Complexity in Model Ecosystems*. Princeton University Press. — Estabilidad y conectividad en sistemas grandes. Leer atendiendo a los supuestos sobre la matriz de interacciones.
- Trefethen, L. N., Trefethen, A. E., Reddy, S. C., Driscoll, T. A. (1993). *Hydrodynamic stability without eigenvalues*. Science. — Por qué los autovalores no agotan la cuestión de la estabilidad. La introducción es accesible.
- Neubert, M. G., Caswell, H. (1997). *Alternatives to resilience for measuring the responses of ecological systems to perturbations*. Ecology. — Reactividad y amplificación transitoria en modelos ecológicos. Leer los ejemplos de dos variables.
- Lucas, R. E. (1976). *Econometric policy evaluation: A critique*. Carnegie-Rochester Conference Series on Public Policy. — Por qué las reglas de reacción pueden cambiar con el régimen. Trasladar el argumento a una crisis política.
- Samuelson, P. A. (1947). *Foundations of Economic Analysis*. Harvard University Press. — Vínculo entre estática comparativa y estabilidad dinámica. Lectura selectiva.
- Centeno, M. A. (2002). *Blood and Debt: War and the Nation-State in Latin America*. Pennsylvania State University Press. — Contrapunto latinoamericano a la secuencia guerra-impuestos-Estado. Leer el argumento fiscal.
- Pinto, A. (1959). *Chile, un caso de desarrollo frustrado*. Editorial Universitaria. — Interpretación clásica de una configuración persistente y de bajo dinamismo. Leer preguntando qué se sostendría en el tiempo y por qué.
- Sunkel, O., Paz, P. (1970). *El subdesarrollo latinoamericano y la teoría del desarrollo*. Siglo XXI. — Marco estructuralista sobre persistencia del subdesarrollo. Lectura complementaria a Pinto.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C050 · Ecuaciones diferenciales y Euler](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C052 · No linealidad, bifurcación y caos →](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
