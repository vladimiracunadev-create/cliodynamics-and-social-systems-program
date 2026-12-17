<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C020 · Correlación y covarianza](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C022 · Probabilidad, inferencia e intervalos →](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C021 · Regresión lineal y residuos

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — mínimos cuadrados es un procedimiento matemáticamente bien caracterizado; la interpretación causal de sus coeficientes depende de supuestos que los datos históricos rara vez garantizan.

![Residuos de una regresión dibujados año por año: se distinguen una carestía sin motín, un motín sin carestía y una racha entera por encima de la recta.](../../assets/diagramas/clases/C021.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De pasar de «estas dos cosas se mueven juntas» a «cuando una sube tanto, la otra suele subir cuánto». Para eso se ajusta una recta a los datos. Y después se mira lo que la recta no logra explicar, los residuos, que suele ser lo más interesante.
>
> **Piénsalo así.** Piensa en tu cuenta de la luz. Puedes estimar cuánto sube por cada día de frío y te va a ir bastante bien. Hasta que llega un mes tibio con una cuenta enorme: ese mes que se escapa de la regla es el que te avisa que el refrigerador está fallando.
>
> **Al terminar vas a poder** ajustar una recta, leer su pendiente con sus unidades y usar los errores del modelo para descubrir qué se te está quedando fuera.
<!-- /intro -->

## 🏛️ Caso de apertura

Un investigador ficticio reúne datos de cuarenta villas de una provincia sintética. Para cada villa conoce el número de motines de subsistencia por década y si había o no guarnición militar. Ajusta una regresión y obtiene un coeficiente positivo y considerable: las villas con guarnición registran, en promedio, dos motines más por década. Su borrador sostiene que la presencia de soldados irrita a la población y provoca desórdenes.

El coeficiente es correcto como descripción. La frase puede ser exactamente lo contrario de la verdad.

Piensa en cómo llegan los soldados a una villa. Si la Corona destina guarniciones a los lugares que ya se habían amotinado, la causalidad va de los motines a los soldados. Si las destina a las villas grandes, y las villas grandes se amotinan más porque tienen más compradores de pan, el tamaño es una variable omitida que se cuela en el coeficiente. Si, además, los oficiales de la guarnición escriben partes cada vez que hay un tumulto, la guarnición aumenta la probabilidad de que el motín quede *registrado*. Y es perfectamente posible que, con todo eso operando, el efecto propio de tener soldados sea disuasorio, es decir, negativo.

Supón que el investigador, advertido, añade la población como control y el coeficiente baja de 2,0 a 0,6. Añade después el número de arrestos por desorden público y el coeficiente se vuelve −0,8. ¿Debe concluir ahora que los soldados disuaden? Tampoco. Los arrestos son en parte consecuencia de los motines y en parte consecuencia de que haya soldados que arresten. Controlar por ellos puede fabricar un coeficiente de cualquier signo.

Tres regresiones, tres historias, los mismos datos. Ninguna cantidad de estrellas de significación decide entre ellas. Lo que decide es un argumento sobre cómo se generaron los datos, y la disciplina de esta clase consiste en escribir ese argumento antes de elegir las columnas.

## 🎯 Propósito

Quedémonos un momento con el investigador de las guarniciones: su regresión estaba bien calculada y aun así lo llevó a una conclusión que podía ser exactamente la contraria de la verdad. Esta clase trata de cómo se evita eso. La correlación de [C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md) nos dijo si precio y motines se mueven juntos, pero no *cuánto*. Si el alcalde de Trigales preguntara qué esperar cuando la fanega suba diez reales, un coeficiente de 0,45 no le serviría de nada. La regresión lineal responde a esa pregunta: ajusta una recta, entrega una pendiente con sus unidades (motines por real) y deja a la vista lo que la recta no consigue reproducir.

Esa segunda parte, los **residuos**, es la razón de ser de la clase. Casi todos los cursos enseñan a leer la tabla de coeficientes y dejan los residuos como un apéndice de diagnóstico. En trabajo histórico conviene invertir el orden, porque los residuos son los años que el modelo no entiende: la carestía sin motín, el motín sin carestía, la década entera en que todo queda por encima de la recta. Ahí suele estar la historia, y ahí están también las señales de que el modelo está mal.

Al terminar deberías poder calcular una recta a mano y leer la pendiente sin añadirle un contrafactual que no contiene. Deberías poder comprobar cuánto depende de uno o dos años influyentes, reconocer en los residuos señales de curvatura, de rachas o de grupos olvidados, y razonar hacia dónde empuja la pendiente una variable que no pudiste medir. Y deberías poder rechazar con argumentos una regresión con quince controles elegidos sin criterio. Seguimos con datos sintéticos, lo que permite algo imposible en el archivo: esconder a propósito una variable y ver cómo la pendiente miente.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Derivar y calcular** los estimadores de mínimos cuadrados para una recta con una variable explicativa.
2. **Interpretar** pendiente, intercepto y $R^2$ en unidades históricas, incluidos los casos en logaritmos.
3. **Diagnosticar** no linealidad, heterocedasticidad, autocorrelación y puntos influyentes a partir de residuos.
4. **Predecir** el signo del sesgo por variable omitida con la fórmula correspondiente.
5. **Distinguir** controles que reducen el sesgo de controles que lo introducen, con ayuda de un diagrama causal.
6. **Programar** una regresión con dos variables explicativas sin bibliotecas externas y comprobar el sesgo en datos sintéticos.
7. **Redactar** la sección de resultados de una regresión histórica sin atribuir a un coeficiente más de lo que su diseño permite.

**Prerrequisitos:** estadística descriptiva ([C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md)), correlación y covarianza ([C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)) y matrices en el nivel introductorio de [C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md). Para la interpretación causal es útil haber cursado [C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md).

## 🧩 Conceptos clave

**Pendiente.** Es lo que cambia, en promedio, el valor ajustado de $y$ por cada unidad más de $x$: en la recta $\hat{y}=b_0+b_1x$, el número $b_1$, que se lee con las unidades de $y$ por unidad de $x$. Si $b_1=0{,}27$ motines por real, las villas con un real más de precio tienen, en esta muestra y con este modelo, 0,27 motines más. Lo que no dice es que *subirle* el precio a una villa vaya a producir 0,27 motines: eso añade un contrafactual que la estimación no contiene.

**Residuo.** Es lo que sobra cuando comparas lo observado con lo que la recta predijo: $e_i=y_i-\hat{y}_i$, con signo. Si la recta dice 11 y se observaron 14, el residuo es 3. No lo confundas con el término de error $\varepsilon_i$ del modelo teórico: el error nunca se observa, mientras que los residuos están obligados por el ajuste a sumar cero cuando hay intercepto, algo que nada obliga a cumplir a los errores.

**Coeficiente de determinación.** Se escribe $R^2$ y responde a esta pregunta: de toda la variación que había en $y$, ¿qué fracción reproducen los valores ajustados? Se calcula como $1-\sum e_i^2/\sum (y_i-\bar{y})^2$. Un valor alto parece una buena noticia y no siempre lo es: un $R^2$ de 0,95 entre dos series con tendencia puede acompañar a un modelo vacío, como viste en [C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md).

**Apalancamiento.** En una balanza, quien se sienta lejos del centro mueve más el sube y baja. Aquí es lo mismo: una observación con un valor de $x$ muy distinto del resto tira de la recta con más fuerza. En regresión simple se mide con $h_i=1/n+(x_i-\bar{x})^2/\sum_j(x_j-\bar{x})^2$, un número entre $1/n$ y 1. Es una propiedad de $x$, no de $y$: un año con un número de motines extraordinario pero con precio promedio tiene un residuo grande y poco apalancamiento, y no es lo mismo ser raro en $y$ que serlo en $x$.

**Sesgo por variable omitida.** Ocurre cuando dejas fuera del modelo algo que influye en $y$ y que además se relaciona con $x$: entonces la pendiente que estimas no es la que habrías obtenido con esa variable dentro. Si $y=\beta x+\gamma z+\varepsilon$ y regresas $y$ solo sobre $x$, la pendiente tiende a $\beta+\gamma\,\delta$, donde $\delta$ es la pendiente de $z$ sobre $x$. Si $z$ afecta a $y$ pero no tiene relación con $x$ ($\delta=0$), omitirla solo añade ruido y no sesga.

**Mal control.** Un control es una variable que añades para comparar villas «iguales» en eso, y es *mal* control cuando incluirla introduce sesgo en lugar de quitarlo. Es lo que ocurre cuando la variable está en el camino entre la causa y el resultado (mediadora), o cuando es consecuencia común de tu explicativa y de algo que afecta al resultado. Controlar por la población, fijada antes de que llegara la guarnición y relevante para ambas cosas, puede ser un buen control; controlar por los arrestos posteriores no lo es.

## 📖 Desarrollo

### Origen intelectual: una palabra engañosa

El nombre viene de Francis Galton, que observó que los hijos de personas muy altas tendían a ser altos pero menos que sus padres, y que los hijos de personas muy bajas tendían a ser bajos pero menos que ellos. Llamó a eso regresión hacia la mediocridad (Galton, 1886). El método de ajuste por mínimos cuadrados era anterior, de comienzos del siglo XIX, asociado a Legendre y a Gauss y desarrollado para combinar observaciones astronómicas y geodésicas.

El fenómeno de Galton merece atención aparte porque produce errores históricos concretos. Si se seleccionan las villas con más motines de una década, en la década siguiente tenderán a tener menos, aunque no haya ocurrido nada, simplemente porque parte de su valor extremo fue azar. Una Corona que envió tropas a esas villas verá caer los desórdenes y atribuirá la caída a las tropas. Toda evaluación de una medida tomada *en respuesta* a un máximo está expuesta a regresión a la media.

En el siglo XX la regresión se volvió el instrumento por defecto de la economía y la ciencia política, y con ello apareció su patología característica: la creencia de que añadir suficientes variables de control equivale a hacer un experimento. David Freedman opuso a esa práctica un argumento que conviene leer entero: los modelos de regresión rara vez sustituyen al trabajo de ir a averiguar cómo ocurrieron las cosas, lo que él llamó suela de zapato (Freedman, 1991). Para un historiador, la tesis tiene un eco obvio: el archivo es la suela de zapato.

### La estimación

Tenemos pares $(x_i,y_i)$ y queremos la recta que minimiza

$$
S(b_0,b_1)=\sum_{i=1}^{n}(y_i-b_0-b_1x_i)^2.
$$

Para hallarla se deriva respecto de cada coeficiente y se iguala a cero (es el cálculo de un mínimo). Derivando respecto de $b_0$ se obtiene $b_0=\bar{y}-b_1\bar{x}$: la recta pasa por el punto de las medias. Sustituyendo y derivando respecto de $b_1$,

$$
b_1=\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}{\sum_i(x_i-\bar{x})^2}=\frac{\operatorname{cov}(x,y)}{\operatorname{Var}(x)}.
$$

La pendiente es la covarianza dividida por la varianza de la variable explicativa. De ahí se sigue la relación con [C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md): $b_1=r\,s_y/s_x$. La correlación y la pendiente tienen siempre el mismo signo, y difieren en que la segunda conserva las unidades.

Elevar al cuadrado los residuos es una elección con consecuencias. Un residuo de 6 pesa treinta y seis veces más que uno de 1, de modo que la recta hará grandes concesiones, torciéndose, para acercarse a un año excepcional. Minimizar valores absolutos produce otra recta, menos sensible. No hay una opción neutral: hay que saber cuál se está usando.

### Unidades, logaritmos y conteos

La pendiente solo se entiende con sus unidades. Cuatro formas cubren la mayor parte de los usos históricos:

- **Nivel sobre nivel**, $y=b_0+b_1x$: un real más se asocia con $b_1$ motines más.
- **Nivel sobre logaritmo**, $y=b_0+b_1\ln x$: un aumento de 10 % en el precio se asocia con aproximadamente $0{,}095\,b_1$ motines más.
- **Logaritmo sobre nivel**, $\ln y=b_0+b_1x$: un real más se asocia con un cambio aproximado de $100\,b_1$ % en $y$, para $b_1$ pequeño.
- **Logaritmo sobre logaritmo**, $\ln y=b_0+b_1\ln x$: $b_1$ es una elasticidad, el cambio porcentual en $y$ por cada 1 % en $x$.

Los conteos de motines, con muchos ceros, se llevan mal con el logaritmo, porque $\ln 0$ no existe, y el truco de sumar 1 antes de tomar logaritmos da resultados que cambian según la unidad en que cuentes. Para conteos existen modelos específicos, como la regresión de Poisson. En esta clase usamos la recta por transparencia y la tratamos como primera aproximación; Gelman y Hill ofrecen una transición ordenada hacia modelos lineales generalizados y multinivel (Gelman y Hill, 2006).

El intercepto merece una línea. Es el valor ajustado cuando $x=0$, y un precio de cero reales por fanega no existió nunca. Un intercepto de −2,94 motines no es absurdo ni informativo: es una extrapolación. Centrar $x$ en su media o en un valor de referencia convierte el intercepto en algo legible, «motines esperados a un precio de 20 reales».

### Leer los residuos

Después de ajustar, se grafican los residuos de tres maneras: contra los valores ajustados, contra el tiempo y contra alguna variable que no entró en el modelo. Cada gráfico busca un patrón distinto.

**No linealidad.** Si los residuos son positivos en los extremos y negativos en el centro, la relación es curva. En la pregunta del trigo, la sospecha teórica es un umbral: poco efecto hasta cierto precio y mucho después.

**Heterocedasticidad.** Si la dispersión de los residuos crece con el valor ajustado, los errores estándar convencionales son incorrectos. La pendiente puede seguir bien estimada, pero su incertidumbre no. Halbert White propuso una estimación de la matriz de varianzas robusta a heterocedasticidad de forma desconocida (White, 1980), hoy de uso general.

**Autocorrelación.** Si los residuos de años vecinos se parecen, hay información no modelada que persiste, y los errores estándar convencionales suelen ser demasiado pequeños. Durbin y Watson propusieron un estadístico clásico para detectarla (Durbin y Watson, 1950):

$$
d=\frac{\sum_{t=2}^{n}(e_t-e_{t-1})^2}{\sum_{t=1}^{n}e_t^2},
$$

que ronda 2 cuando no hay autocorrelación de primer orden y se acerca a 0 cuando es fuerte y positiva. Un $R^2$ alto con un $d$ muy bajo es la firma de la regresión espuria.

**Puntos influyentes.** Si eliminar una observación cambia sustancialmente la pendiente, esa observación debe aparecer en el texto con nombre y fecha. El procedimiento es elemental: reajustar $n$ veces dejando fuera cada punto e informar el rango de pendientes.

**Estructura por grupos.** Si todos los residuos de una comarca tienen el mismo signo, falta algo de esa comarca. Es la antesala de los efectos fijos de [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) y, cuando los grupos son espaciales, del problema de Galton de [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

### La variable omitida, con fórmula

Supón que los motines dependen del precio y también del tamaño de la villa:

$$
y_i=\beta x_i+\gamma z_i+\varepsilon_i,
$$

con $\varepsilon$ sin relación con $x$ ni con $z$. Si regresamos $y$ solo sobre $x$, la pendiente estimada converge a

$$
\beta+\gamma\,\frac{\operatorname{cov}(x,z)}{\operatorname{Var}(x)}.
$$

El segundo sumando es el sesgo. Es el producto de dos cosas: cuánto afecta la variable omitida al resultado ($\gamma$) y cuánto se asocia con la variable incluida. La fórmula permite razonar sobre el **signo** del sesgo aun sin tener $z$:

| | $z$ se asocia positivamente con $x$ | $z$ se asocia negativamente con $x$ |
|---|---|---|
| $z$ aumenta $y$ ($\gamma>0$) | sesgo hacia arriba | sesgo hacia abajo |
| $z$ reduce $y$ ($\gamma<0$) | sesgo hacia abajo | sesgo hacia arriba |

Aplicación: si las villas con pósitos bien provistos tienen precios más bajos ($\operatorname{cov}<0$) y además se amotinan menos ($\gamma<0$), omitir el pósito sesga hacia arriba la pendiente del precio. Si las autoridades bajan por decreto el precio registrado justo cuando temen un tumulto, el sesgo va en la otra dirección. Este razonamiento es exigible en cualquier manuscrito: la sección de amenazas debe decir qué se omitió y hacia dónde empuja.

### Qué controlar y qué no

La reacción natural ante la variable omitida es incluirlo todo. Christopher Achen argumentó contra esa práctica, que llamó regresión de cubo de basura: con muchas covariables y formas funcionales impuestas, los coeficientes pueden salir arbitrariamente mal incluso cuando las variables incluidas son relevantes, y propuso trabajar con modelos pequeños sobre muestras cuya homogeneidad se haya examinado (Achen, 2005). Cinelli, Forney y Pearl ofrecen el complemento constructivo, un catálogo de casos en que añadir un control ayuda, es neutro o perjudica, decidibles a partir del diagrama causal (Cinelli, Forney y Pearl, 2022).

Para el caso de la guarnición, el diagrama causal (flechas que van de causa a efecto) es este:

```mermaid
flowchart TD
    P["Población de la villa"] --> G["Guarnición"]
    P --> M["Motines"]
    H["Motines anteriores"] --> G
    H --> M
    G -->|"efecto de interés"| M
    G --> A["Arrestos"]
    M --> A
    G --> R["Probabilidad de registro"]
    R --> O["Motines observados"]
    M --> O
```

Población y motines anteriores apuntan a la guarnición y a los motines: son causas comunes y conviene controlarlas. Arrestos recibe flechas de la guarnición y de los motines: es una consecuencia común, y condicionar por ella abre una asociación falsa entre guarnición y motines. La probabilidad de registro es un problema que ningún control resuelve, porque afecta a la medición del resultado; requiere otra fuente.

La regla breve es: **se controla por lo que ocurrió antes y afecta a ambas variables; no se controla por lo que ocurrió después y depende de ellas**. Tiene excepciones, y por eso se dibuja el diagrama.

### Qué significa «explicar» con una regresión

Angrist y Pischke organizan la econometría aplicada alrededor de una pregunta previa a toda estimación: cuál sería el experimento ideal que contestaría lo que se quiere saber (Angrist y Pischke, 2009). La pregunta es sana incluso cuando el experimento es imposible. Para «¿aumenta la carestía la probabilidad de motín?», el experimento ideal asignaría malas cosechas al azar a villas comparables. Eso sugiere buscar variación en el precio provocada por algo ajeno a la conflictividad, como el clima, idea que se desarrolla en [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md). Para «¿reducen las guarniciones los motines?», el experimento ideal asignaría tropas al azar, y la distancia entre eso y el comportamiento de cualquier Corona indica cuán poco puede decir una regresión transversal.

Cuando no hay diseño, la regresión sigue siendo útil como **descripción condicional**: resume cómo difiere el promedio de $y$ entre observaciones con distinto $x$ y valores parecidos de otras variables. Es un uso legítimo y debe llamarse por su nombre.

## 🧮 Ejemplo trabajado

![Apalancamiento de cinco años ficticios: el año E, con precio 34, pesa 0,92 de 1; al quitarlo la pendiente pasa de 0,27 a 0,45 motines por real.](../../assets/diagramas/clases/C021-ejemplo.svg)

Cinco años **ficticios** de Trigales, con el precio de otoño en reales por fanega y el número de motines del año agrícola:

| Año | A | B | C | D | E |
|---|---|---|---|---|---|
| Precio $x$ | 16 | 18 | 20 | 22 | 34 |
| Motines $y$ | 1 | 2 | 2 | 4 | 6 |

**Paso 1. Medias y sumas.** $\bar{x}=22$ e $\bar{y}=3$. Las desviaciones del precio son −6, −4, −2, 0, 12 y las de los motines −2, −1, −1, 1, 3. La suma de productos es $12+4+2+0+36=54$ y la suma de cuadrados del precio es $36+16+4+0+144=200$.

**Paso 2. La recta.**

$$
b_1=\frac{54}{200}=0{,}27 \text{ motines por real},\qquad b_0=3-0{,}27\cdot 22=-2{,}94.
$$

En una frase con unidades: en estos cinco años, diez reales más de precio se asocian con 2,7 motines más.

**Paso 3. Ajustados y residuos.**

| Año | A | B | C | D | E |
|---|---|---|---|---|---|
| $\hat{y}$ | 1,38 | 1,92 | 2,46 | 3,00 | 6,24 |
| Residuo | −0,38 | +0,08 | −0,46 | +1,00 | −0,24 |
| Apalancamiento | 0,38 | 0,28 | 0,22 | 0,20 | 0,92 |

Los residuos suman cero. La suma de sus cuadrados es 1,42 y la variación total de $y$ es 16, de modo que $R^2=1-1{,}42/16\approx 0{,}91$.

**Paso 4. Buscar quién manda.** El año E tiene un residuo pequeño y un apalancamiento de 0,92 sobre un máximo posible de 1. Esa combinación es engañosa: el residuo es pequeño *porque* el punto atrajo la recta hacia sí. Alguien que solo mirara residuos concluiría que E está bien explicado.

**Paso 5. Reajustar sin E.** Con los cuatro años restantes, $\bar{x}=19$, $\bar{y}=2{,}25$, la suma de productos es 9 y la suma de cuadrados 20. La pendiente pasa a

$$
b_1^{(-E)}=\frac{9}{20}=0{,}45 \text{ motines por real}.
$$

La pendiente aumenta en dos tercios al quitar un año. Ninguna de las dos es «la buena». Lo que aprendemos es que la relación dentro del rango corriente de precios, de 16 a 22 reales, parece más empinada que la recta global, y que extender esa pendiente hasta 34 reales predeciría unos 9 motines cuando se observaron 6. Una relación que se aplana arriba es compatible con que en la carestía extrema intervinieran las autoridades.

**Paso 6. Redactar.** «En cinco años ficticios, la pendiente de motines sobre precio de otoño es de 0,27 por real ($R^2=0{,}91$). El ajuste depende en alto grado del año de mayor precio (apalancamiento 0,92); excluido ese año, la pendiente es 0,45. Con estas observaciones no puede distinguirse entre una relación lineal, una que se satura y una con umbral. No se ha controlado por conducta de las autoridades, cuya omisión podría sesgar la pendiente hacia abajo si intervenían más cuando el precio era más alto».

Comprueba la última afirmación con la tabla de signos: la intervención reduce los motines ($\gamma<0$) y se asocia positivamente con el precio, luego el sesgo es hacia abajo.

## 💻 Práctica en código

El programa construye doscientos años-villa sintéticos en los que conocemos el proceso: el precio tiene un efecto verdadero de 0,20 sobre un índice de protesta, y la existencia de abasto municipal reduce a la vez el precio y la protesta. Luego estima tres modelos: sin el abasto, con el abasto y con el abasto más un mal control (los arrestos). Calcula además el estadístico de Durbin-Watson para una regresión entre dos caminatas aleatorias independientes.

```python
import random
import statistics as st

def mco(y, *xs):
    """Minimos cuadrados con intercepto, por ecuaciones normales."""
    X = [[1.0, *fila] for fila in zip(*xs)]
    k = len(X[0])
    A = [[sum(r[i] * r[j] for r in X) for j in range(k)]
         + [sum(r[i] * v for r, v in zip(X, y))] for i in range(k)]
    for c in range(k):
        piv = max(range(c, k), key=lambda f: abs(A[f][c]))
        A[c], A[piv] = A[piv], A[c]
        for f in range(k):
            if f != c:
                m = A[f][c] / A[c][c]
                A[f] = [a - m * b for a, b in zip(A[f], A[c])]
    b = [A[i][k] / A[i][i] for i in range(k)]
    e = [v - sum(bi * xi for bi, xi in zip(b, r)) for v, r in zip(y, X)]
    return b, e

def durbin_watson(e):
    return sum((b - a) ** 2 for a, b in zip(e, e[1:])) / sum(x * x for x in e)

rng = random.Random(21)
n = 200
abasto = [rng.gauss(0, 1) for _ in range(n)]
precio = [20 - 3 * z + rng.gauss(0, 3) for z in abasto]
protesta = [0.20 * p - 1.5 * z + rng.gauss(0, 1) for p, z in zip(precio, abasto)]
arrestos = [0.8 * m + 0.15 * p + rng.gauss(0, 0.7) for m, p in zip(protesta, precio)]

print("efecto verdadero del precio: 0.200")
for nombre, xs in (("solo precio", (precio,)),
                   ("precio + abasto", (precio, abasto)),
                   ("precio + abasto + arrestos", (precio, abasto, arrestos))):
    b, e = mco(protesta, *xs)
    print(f"{nombre:<27} pendiente del precio = {b[1]:+.3f}")

delta = st.covariance(precio, abasto) / st.variance(precio)
print(f"sesgo predicho por la formula: {-1.5 * delta:+.3f}")

def caminata(k):
    s, out = 0.0, []
    for _ in range(k):
        s += rng.gauss(0, 1)
        out.append(s)
    return out

a, b_ = caminata(150), caminata(150)
coef, e = mco(a, b_)
tss = sum((v - st.mean(a)) ** 2 for v in a)
r2 = 1 - sum(x * x for x in e) / tss
print(f"\ncaminatas independientes: R2 = {r2:.2f}   Durbin-Watson = {durbin_watson(e):.2f}")
```

Lee la salida línea por línea. La primera regresión sobreestima con claridad el efecto del precio, porque le atribuye la protección que en realidad presta el abasto. La segunda recupera un valor cercano a 0,20. La tercera vuelve a alejarse, ahora hacia abajo: los arrestos contienen información sobre la protesta misma, y al «mantenerlos constantes» se borra parte del efecto que se quería medir. Añadir una variable empeoró la estimación. Compara también la diferencia entre la primera pendiente y 0,20 con el sesgo que predice la fórmula.

La última línea muestra la otra patología. Las dos series no tienen relación alguna; el $R^2$ depende de la semilla y puede ser apreciable, pero el estadístico de Durbin-Watson es muy inferior a 2, la señal de que los residuos arrastran estructura temporal y de que la regresión no debe leerse.

Tres extensiones. Pon en cero el efecto del abasto sobre el precio (cambia el 3 por 0) y verifica que omitirlo deja de sesgar. Invierte el signo de su efecto sobre la protesta y predice antes de ejecutar hacia dónde irá el sesgo. Y repite la regresión entre caminatas con cincuenta semillas, guardando cada $R^2$: dibuja el histograma a mano y decide qué valor de $R^2$ te impresionaría.

## ⚖️ Qué sostiene la evidencia y qué no

Lo que está fuera de discusión es el álgebra. La forma del estimador, la fórmula del sesgo por variable omitida y el hecho de que condicionar por una consecuencia del resultado puede sesgar en cualquier dirección son resultados demostrables, que además puedes verificar por simulación. También es sólido que los errores estándar convencionales dejan de ser fiables cuando hay heterocedasticidad (la dispersión de los errores cambia con el nivel) o residuos autocorrelacionados, dos rasgos frecuentes en datos históricos.

Con menos seguridad podemos decir que la regresión es útil en historia como herramienta de descripción condicional y de disciplina argumental, porque obliga a declarar unidades, comparaciones y omisiones. Qué tanto sirva depende de la calidad de la medición tanto o más que de la especificación.

Lo que se discute es cuánto se puede avanzar hacia conclusiones causales con controles observados. Una tradición confía en el ajuste cuidadoso acompañado de análisis de sensibilidad. Otra, siguiendo argumentos como los de Freedman, sostiene que sin una fuente de variación creíble el ajuste aporta poco. El bloque toma en serio la segunda objeción, y por eso dedica [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) a los diseños que la enfrentan.

Hay dos cosas que esta evidencia no permite. Un $R^2$ alto no valida un modelo ni uno bajo lo refuta: un efecto causal real puede explicar una fracción pequeña de la varianza, y una relación vacía puede explicar casi toda. Y tampoco permite extrapolar: una pendiente estimada con precios entre 16 y 34 reales no informa sobre lo que habría pasado a 90, y los episodios extremos, que suelen ser los que motivan la pregunta, son con frecuencia aquellos para los que la recta tiene menos apoyo.

## 🌎 Desde Chile y América Latina

La historia económica latinoamericana ha usado la comparación cuantitativa para atacar preguntas grandes sobre atraso y crecimiento, y con ello ha expuesto los límites de atribuir una brecha a una variable. El artículo de Coatsworth sobre México en el siglo XIX (Coatsworth, 1978) es instructivo leído con la fórmula del sesgo en la mano: transporte, organización institucional, conflicto y dotaciones se relacionan entre sí, de modo que el peso atribuido a cualquiera de ellos depende de qué se mantenga constante. El mérito de ese tipo de trabajo está en hacer explícito el ejercicio contable y sus supuestos.

Para la pregunta del bloque, el material colonial plantea una variable omitida de libro: la **política de abasto**. Cabildos, alhóndigas y pósitos intervinieron en los mercados de grano de muchas ciudades hispanoamericanas, y lo hicieron en parte para evitar desórdenes. Esto crea los dos problemas a la vez. La intervención reduce la protesta (variable omitida) y responde al temor de protesta (causalidad inversa). Una regresión ingenua puede encontrar que precios altos se asocian con poca protesta precisamente en las ciudades mejor gobernadas. Las series reunidas por Johnson y Tandeter (Johnson y Tandeter, 1990) y el trabajo de Florescano sobre el maíz (Florescano, 1969) permiten empezar la parte de precios; la parte de intervención exige actas.

En Chile, una pregunta análoga de fines del siglo XIX y comienzos del XX vincula costo de la vida y protesta urbana. Cualquier regresión de movilizaciones sobre precios en ese período debe considerar al menos tres omisiones con signo discutible: la capacidad organizativa de sociedades obreras, la respuesta represiva y el ciclo del salitre, que movía a la vez empleo, ingresos fiscales y precios (el caso fiscal se estudia en [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md)). El ejercicio recomendable es llenar la tabla de signos para cada una antes de estimar, con un historiador del período al lado. Si dos omisiones empujan en direcciones opuestas, la conclusión honesta puede ser que el signo del sesgo total es desconocido.

## 🛠️ Taller y ejercicios

**Taller: el informe de residuos.** Modifica el programa de la práctica para generar ochenta años de una villa con un umbral oculto: la protesta no responde al precio hasta los 26 reales y responde con fuerza después. Guarda aparte la regla y trabaja solo con los datos, como si los hubieras recibido de otra persona. Ajusta una recta, grafica residuos contra precio y contra tiempo, calcula Durbin-Watson, identifica los tres puntos de mayor apalancamiento, reajusta sin cada uno y propón una forma funcional. El informe, de una página, debe incluir la frase de resultados y un párrafo titulado «Qué me haría cambiar de modelo». Al final, abre la regla que habías guardado y compara: ¿tu forma funcional se parecía a la verdadera? Si lo haces con otras personas, intercambien los datos sin la regla y comparen sus hallazgos.

**Ejercicio 1 (básico).** Con $x=(1,2,3,4)$ e $y=(2,3,5,6)$, calcula $b_0$, $b_1$ y los cuatro residuos. Verifica que suman cero.

<details>
<summary>Solución</summary>

Medias: 2,5 y 4. Desviaciones de $x$: −1,5, −0,5, 0,5, 1,5; de $y$: −2, −1, 1, 2. Suma de productos: $3+0{,}5+0{,}5+3=7$. Suma de cuadrados de $x$: 5. Por tanto $b_1=1{,}4$ y $b_0=4-3{,}5=0{,}5$. Los ajustados son 1,9, 3,3, 4,7, 6,1 y los residuos 0,1, −0,3, 0,3, −0,1, que suman cero.

</details>

**Ejercicio 2 (básico-intermedio).** Una regresión estima $\ln(\text{salario})=1{,}2-0{,}40\ln(\text{precio del pan})$. Interpreta el coeficiente y calcula el cambio aproximado en el salario asociado a un alza de 25 % en el precio.

<details>
<summary>Solución</summary>

El coeficiente es una elasticidad: 1 % más de precio se asocia con 0,40 % menos de salario. Para un alza de 25 %, la aproximación lineal daría −10 %, pero con cambios grandes conviene el cálculo exacto: $1{,}25^{-0{,}40}=e^{-0{,}40\ln 1{,}25}\approx e^{-0{,}0893}\approx 0{,}915$, es decir, unos 8,5 % menos. La diferencia entre ambas cifras ilustra por qué la lectura porcentual directa vale solo para cambios pequeños.

</details>

**Ejercicio 3 (intermedio).** El proceso verdadero es $y=0{,}3x-2z+\varepsilon$ y la pendiente de $z$ sobre $x$ es $-0{,}05$. ¿Qué pendiente estimará, en promedio, una regresión de $y$ sobre $x$ solo? ¿Qué pendiente del proceso haría que la regresión ingenua diera cero?

<details>
<summary>Solución</summary>

La pendiente tiende a $\beta+\gamma\delta=0{,}3+(-2)(-0{,}05)=0{,}4$: sobreestima en un tercio. Para que la regresión ingenua diera cero con los mismos $\gamma$ y $\delta$ se necesitaría $\beta+0{,}1=0$, es decir, $\beta=-0{,}1$: un efecto verdadero negativo del tamaño justo quedaría completamente oculto. Una pendiente nula en una regresión sin diseño no autoriza a decir que no hay efecto.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un manuscrito ficticio estima el efecto de la llegada del ferrocarril sobre los motines de subsistencia y controla por (a) población diez años antes de la línea, (b) precio del trigo cinco años después de la línea y (c) distancia a la costa. Clasifica cada control.

<details>
<summary>Solución</summary>

(a) Buen control en principio: es anterior y puede afectar tanto a la probabilidad de recibir la línea como a la protesta. (b) Mal control si el interés es el efecto total: abaratar y estabilizar el grano es uno de los canales por los que el ferrocarril podría reducir los motines, de modo que condicionar por el precio posterior borra un mediador. Podría incluirse en un análisis de mecanismos declarado como tal, con supuestos adicionales. (c) Control razonable: es anterior, fijo y plausiblemente relacionado con el trazado y con el abasto.

</details>

**Ejercicio 5 (avanzado).** La Corona envía tropas a las diez villas más conflictivas de 1760 (de cien villas). En 1770 esas diez villas tienen en promedio 40 % menos motines. Diseña dos comparaciones que ayuden a separar el efecto de las tropas de la regresión a la media.

<details>
<summary>Solución</summary>

Primera: tomar un año anterior sin envío de tropas, por ejemplo 1740, seleccionar las diez villas más conflictivas entonces y medir cuánto bajaron hacia 1750. Esa caída estima la regresión a la media sin tratamiento. Segunda: comparar, dentro de 1760, las villas situadas justo por encima y justo por debajo del corte de selección; su regresión esperada es parecida y solo unas recibieron tropas, lo que anticipa la lógica de discontinuidad de [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md). En ambos casos hay que comprobar además que la presencia de tropas no cambió la probabilidad de registrar motines.

</details>

## ⚠️ Errores frecuentes

**Leer el coeficiente como efecto.** El estimador resume diferencias condicionales en la muestra. El salto a «si subiéramos $x$, $y$ cambiaría» requiere un diseño o un argumento causal explícito.

**Controlar por todo lo disponible.** Más columnas no implican menos sesgo. Cada control se justifica con su posición temporal y causal; los que dependen del resultado se excluyen.

**Mirar el $R^2$ y no los residuos.** El $R^2$ puede ser alto por tendencia, por un punto con gran apalancamiento o por incluir el resultado disfrazado. El gráfico de residuos cuesta un minuto.

**Borrar el punto incómodo.** Informar solo la regresión sin la observación que estorba, o solo con la observación que ayuda, oculta la información más relevante. Se informan ambas.

**Extrapolar a los extremos.** Las crisis mayores suelen caer fuera del rango de los datos corrientes. Predecirlas con una recta ajustada en años normales es un acto de fe.

**Ignorar la regresión a la media.** Cualquier intervención decidida en respuesta a un valor extremo parecerá eficaz. En historia administrativa, donde casi toda medida responde a una crisis, el problema es ubicuo.

## ✅ Autoevaluación y rúbrica

Si tuvieras que explicarle a una amiga por qué «sale significativo» no basta para creerle a una regresión, ¿qué le dirías? Pon a prueba tu explicación respondiendo con tus palabras:

1. ¿Qué información tiene la pendiente que no tiene la correlación?
2. ¿Por qué un punto con gran apalancamiento puede tener un residuo pequeño?
3. Enuncia la fórmula del sesgo por variable omitida y aplícala, en palabras, a un ejemplo histórico tuyo.
4. ¿Qué patrón en los residuos te haría sospechar de un umbral?
5. ¿Por qué controlar por arrestos en la regresión de la guarnición es un error?
6. Describe el experimento ideal para una pregunta causal que te interese y di qué lo vuelve imposible.

El informe de residuos se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Estimación | 20 % | Coeficientes sin unidades | Recta correcta con unidades | Añade una reescala legible para un historiador |
| Diagnóstico | 30 % | No grafica residuos | Detecta no linealidad o autocorrelación | Localiza el umbral y lo contrasta con una alternativa |
| Influencia | 20 % | No la examina | Reajusta sin los puntos extremos | Informa el rango de pendientes y lo interpreta |
| Omisiones | 15 % | Lista genérica | Dos variables con signo del sesgo | Distingue omisiones de malos controles |
| Redacción | 15 % | Lenguaje causal | Descripción condicional | Incluye qué evidencia cambiaría el modelo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La pendiente dice cuánto cambia una variable por cada unidad de la otra.
> - El residuo es lo que pasó menos lo que la recta decía que iba a pasar.
> - Los años mal explicados suelen ser donde está la historia.
> - Un ajuste muy bueno en el papel puede deberse a la tendencia o a un solo dato.
> - Una pendiente no prueba que mover una cosa cause la otra.
>
> **Si te quedas con una sola idea:** lee la recta, pero después mira con calma todo lo que se le escapó.
>
> 💡 **Tip:** Ante cada regresión, pide el gráfico de residuos antes que el R² (el porcentaje que el modelo dice explicar).
>
> 💡 **Tip:** Si te cuesta una fórmula, traduce primero la pendiente a una frase con unidades.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Galton, F. (1886). *Regression towards mediocrity in hereditary stature*. The Journal of the Anthropological Institute of Great Britain and Ireland. — Origen del término y del fenómeno. Leer preguntando qué parte es biología y qué parte es estadística.
- Freedman, D. A. (1991). *Statistical models and shoe leather*. Sociological Methodology. — La crítica imprescindible a la regresión como sustituto de la investigación. Empezar por el caso de John Snow.
- White, H. (1980). *A heteroskedasticity-consistent covariance matrix estimator and a direct test for heteroskedasticity*. Econometrica. — Fundamento de los errores estándar robustos. Basta leer la introducción para el uso aplicado.
- Durbin, J., Watson, G. S. (1950). *Testing for serial correlation in least squares regression: I*. Biometrika. — Planteamiento clásico del problema de residuos autocorrelacionados.
- Achen, C. H. (2005). *Let's put garbage-can regressions and garbage-can probits where they belong*. Conflict Management and Peace Science. — Argumento contra la acumulación de controles. Seguir sus ejemplos numéricos.
- Cinelli, C., Forney, A., Pearl, J. (2022). *A crash course in good and bad controls*. Sociological Methods & Research. — Catálogo de controles buenos y malos con diagramas causales. Lectura directa para el taller.
- Angrist, J. D., Pischke, J.-S. (2009). *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press. — Los primeros capítulos desarrollan la regresión en relación con el experimento ideal.
- Gelman, A., Hill, J. (2006). *Data Analysis Using Regression and Multilevel/Hierarchical Models*. Cambridge University Press. — Tratamiento aplicado, con transformaciones, conteos y modelos multinivel.
- Coatsworth, J. H. (1978). *Obstacles to economic growth in nineteenth-century Mexico*. The American Historical Review. — Caso latinoamericano de atribución con factores correlacionados.
- Johnson, L. L., Tandeter, E. (1990). *Essays on the Price History of Eighteenth-Century Latin America*. University of New Mexico Press. — Series de precios coloniales y discusión de su producción institucional.
- Florescano, E. (1969). *Precios del maíz y crisis agrícolas en México (1708-1810)*. El Colegio de México. — Material clásico para pensar precios, abasto y crisis.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C020 · Correlación y covarianza](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C022 · Probabilidad, inferencia e intervalos →](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
