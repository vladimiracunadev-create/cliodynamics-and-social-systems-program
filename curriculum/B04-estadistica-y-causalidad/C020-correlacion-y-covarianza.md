<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C019 · Estadística descriptiva](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C021 · Regresión lineal y residuos →](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C020 · Correlación y covarianza

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — las propiedades de la covarianza y de los coeficientes de correlación están demostradas; lo que se discute en cada estudio histórico es qué produce la asociación observada.

![Mapa de la clase C020](../../assets/diagramas/clases/C020.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo medir si dos cosas se mueven juntas, por ejemplo el precio del trigo y los motines. Ese número se llama correlación, se cita muchísimo y se lee mal con la misma facilidad, sobre todo cuando las dos series vienen subiendo hace décadas.
>
> **Piénsalo así.** Imagina que anotas cada año cuánto mide tu hijo y cuánto cuesta el pasaje de micro. Las dos cosas suben, así que la correlación va a salir altísima. Nadie pensaría que el niño está encareciendo la micro: simplemente ambas crecen con el tiempo.
>
> **Al terminar vas a poder** calcular e interpretar una correlación, y sospechar cuando sale alta solo porque dos series tienen la misma tendencia.
<!-- /intro -->

## 🏛️ Caso de apertura

Llega a tus manos el borrador de una tesis ficticia. Su capítulo central reúne, para Trigales, seis observaciones decenales: el precio medio de la fanega de trigo y el número de motines de subsistencia registrados en cada década. El precio pasa de 10 a 24 reales, con un pequeño retroceso por el camino. Los motines pasan de 0 a 6. El autor calcula el coeficiente de Pearson, obtiene 0,91 y escribe: «El encarecimiento del pan explica la mayor parte del aumento de la conflictividad».

La frase contiene tres afirmaciones. Que hay una asociación lineal fuerte en esta muestra: es verdad. Que la asociación refleja una relación entre fluctuaciones del precio y fluctuaciones de la protesta: eso no se ha mostrado. Y que el precio *explica*, en el sentido de que produce, el aumento de los motines: eso no se ha examinado siquiera.

Haz un experimento mental. Sustituye la columna de precios por cualquier otra cantidad que haya crecido de manera parecida en Trigales durante esos sesenta años: los folios conservados en el archivo municipal, los bautizos en la parroquia, el número de regidores. Con alta probabilidad obtendrás otra correlación cercana a 0,9. Si la correlación con los folios del archivo es igual de alta, ¿diremos que el papel explica los motines? Curiosamente, esa hipótesis no es tan absurda: más folios pueden significar más motines *registrados*.

Ahora una operación mínima. En vez de correlacionar niveles, correlacionamos cambios: cuánto subió el precio de una década a la siguiente contra cuánto subió el número de motines de esa década a la siguiente. Con los mismos seis puntos, el coeficiente resulta ser 0,14. Lo calcularemos a mano en el ejemplo trabajado.

¿Significa eso que el precio no tiene nada que ver con los motines? No. Con cinco cambios no se puede estimar casi nada, la agregación decenal puede haber borrado una relación anual y un efecto de umbral no se vería como correlación lineal. Lo que significa es más modesto y más útil: **la evidencia presentada a favor de la frase era evidencia de que ambas series subieron**. Toda la clase es aprender a ver esa diferencia antes de escribir la frase.

## 🎯 Propósito

En [C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) miramos doce años de precios y motines en Trigales y nos prohibimos decir más que «coincidieron». Ahora queremos decir algo más preciso: cuánto se mueven juntas dos series. La herramienta es la correlación, probablemente el número más citado y peor leído de las ciencias sociales.

El problema específico del material histórico es que casi todo crece. La población, los precios nominales, el número de funcionarios, la cantidad de documentos conservados y el número de protestas registradas tienen tendencias de largo plazo. Dos series con tendencia estarán correlacionadas aunque no tengan absolutamente nada que ver, y lo estarán con coeficientes que en otro contexto parecerían espectaculares. Un investigador que correlaciona niveles en un panel secular puede «descubrir» que el precio del trigo explica los motines, la alfabetización, la longitud de las catedrales o cualquier otra cosa que haya subido.

La decisión de investigación que esta clase habilita es: **cómo decidir si una correlación entre dos series históricas merece una explicación sustantiva o se agota en una tendencia compartida, un tercer factor o un artefacto de selección**. Al terminar deberías poder calcular covarianza, Pearson y Spearman a mano, saber qué supone cada uno, someter una correlación a tres pruebas de resistencia (diferencias, rezagos y placebo) y redactar el resultado sin verbos causales.

El hilo sigue siendo el mismo: datos sintéticos sobre trigo y motines. Verás cómo un coeficiente de 0,91 puede caer a 0,14 con una operación de una línea, y qué se puede y qué no se puede concluir de esa caída.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular** la covarianza muestral y explicar por qué su valor depende de las unidades.
2. **Calcular e interpretar** los coeficientes de Pearson y de Spearman, y elegir entre ellos según la forma de la relación.
3. **Diagnosticar** correlaciones espurias por tendencia común usando primeras diferencias y eliminación de tendencia.
4. **Explicar** el principio de la causa común y dibujar al menos cuatro estructuras causales que producen la misma correlación.
5. **Explorar** relaciones con rezago mediante una función de correlación cruzada, sin confundir adelanto temporal con causalidad.
6. **Simular** la distribución de correlaciones entre series independientes persistentes y compararla con la de series sin memoria.
7. **Redactar** un hallazgo correlacional con su unidad, su transformación, su ventana y sus rivales.

**Prerrequisitos:** estadística descriptiva ([C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md)), crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)) y procesos estocásticos y cadenas de Markov ([C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md)) para la intuición de caminata aleatoria. La idea de mecanismo causal se introdujo en [C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md).

## 🧩 Conceptos clave

**Covarianza.** Mide si dos variables tienden a estar del mismo lado de sus medias al mismo tiempo. *Definición operacional:* el promedio, con divisor $n-1$, de los productos de las desviaciones de cada variable respecto de su media. *Contraejemplo:* afirmar que una covarianza de 9,6 es «grande» carece de sentido, porque si el precio se expresa en maravedís en lugar de reales el número se multiplica por 34 sin que haya cambiado la relación.

**Coeficiente de Pearson.** Es la covarianza reescalada para quedar entre −1 y 1. *Definición operacional:* $r=\operatorname{cov}(x,y)/(s_x s_y)$, definido cuando ambas desviaciones estándar son positivas. Mide asociación **lineal**. *Contraejemplo:* si $y=x^2$ con $x$ simétrico alrededor de cero, la dependencia es perfecta y $r=0$; un $r$ nulo no significa ausencia de relación.

**Coeficiente de Spearman.** Es el coeficiente de Pearson calculado sobre los rangos. *Definición operacional:* se reemplaza cada valor por su posición en la muestra ordenada (con rangos promedio en los empates) y se correlacionan las posiciones (Spearman, 1904). Mide asociación **monótona**. *Contraejemplo:* una relación en forma de U, con más motines cuando el pan está muy barato por ruina de productores y cuando está muy caro por hambre de consumidores, puede dar un Spearman cercano a cero.

**Correlación espuria por tendencia.** Es la asociación entre los niveles de dos series que se debe a que ambas tienen tendencia o alta persistencia. *Definición operacional:* la correlación es alta en niveles y colapsa en primeras diferencias o tras retirar la tendencia, y un par de series independientes generadas con la misma persistencia produce coeficientes de magnitud comparable con frecuencia apreciable. *Contraejemplo:* no toda correlación entre series con tendencia es espuria; dos series pueden compartir una tendencia precisamente porque están ligadas, y diferenciar puede borrar esa relación de largo plazo.

**Causa común.** Es una variable que influye en ambas series correlacionadas. *Definición operacional:* en un diagrama causal hay flechas desde $Z$ hacia $X$ y hacia $Y$, y la asociación entre $X$ e $Y$ se reduce o desaparece al comparar observaciones con el mismo valor de $Z$. *Contraejemplo:* una variable que está *entre* $X$ e $Y$ (precio que causa hambre que causa motín) no es causa común, es mediadora; condicionar por ella borra un efecto real.

**Correlación cruzada con rezago.** Es la correlación entre $x_t$ e $y_{t+k}$ para distintos desfases $k$. *Definición operacional:* se calcula la serie de coeficientes para $k$ en un rango fijado de antemano. *Contraejemplo:* encontrar que el máximo ocurre con $x$ adelantada un año no prueba que $x$ cause $y$: los comerciantes pueden subir el precio hoy porque anticipan los desórdenes del año próximo.

## 📖 Desarrollo

### Origen intelectual: de los guisantes a las series de tiempo

El concepto moderno de correlación se gestó en el entorno de Francis Galton, interesado en cuánto se parecen padres e hijos, y recibió su formulación matemática estándar de Karl Pearson en la década de 1890. Charles Spearman propuso poco después su versión por rangos, pensada para mediciones psicológicas en las que el orden era más fiable que la magnitud (Spearman, 1904), y Maurice Kendall ofrecería más tarde otra medida de concordancia ordinal basada en contar pares ordenados del mismo modo (Kendall, 1938).

El material original importa: eran, en lo esencial, muestras transversales de individuos. Que la altura de una persona sea grande no hace más probable que lo sea la de la siguiente persona en la lista. Cuando la misma herramienta se trasladó a series temporales, esa condición se rompió, y el problema fue advertido muy pronto. George Udny Yule se preguntó en 1926 por qué obtenemos a veces correlaciones disparatadas entre series de tiempo, con ejemplos que incluían la proporción de matrimonios celebrados por la Iglesia de Inglaterra y la mortalidad (Yule, 1926). Su respuesta fue que las observaciones sucesivas de una serie persistente no son independientes, de modo que una serie de cien años puede contener la información de unas pocas observaciones.

Medio siglo después, Clive Granger y Paul Newbold mostraron por simulación que la regresión entre dos caminatas aleatorias independientes produce con gran frecuencia ajustes aparentemente buenos y coeficientes aparentemente significativos, acompañados de residuos muy autocorrelacionados (Granger y Newbold, 1974). El artículo cambió la práctica de la econometría. No ha cambiado por completo la de la historia cuantitativa, donde todavía es común presentar correlaciones entre niveles seculares.

### La matemática, con unidades

Sean $(x_i,y_i)$ pares observados. La covarianza muestral es

$$
\operatorname{cov}(x,y)=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y}).
$$

Cada sumando es positivo si las dos variables están en esa observación del mismo lado de su media y negativo si están en lados opuestos. Las unidades son el producto de las unidades: reales por motines, en nuestro caso, una magnitud sin interpretación intuitiva. Dividir por las dos desviaciones estándar elimina las unidades:

$$
r=\frac{\sum_i (x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum_i (x_i-\bar{x})^2}\,\sqrt{\sum_i (y_i-\bar{y})^2}}.
$$

Geométricamente, $r$ es el coseno del ángulo entre los dos vectores de desviaciones. De ahí se siguen varias propiedades útiles: no cambia si se suma una constante a cualquiera de las variables ni si se la multiplica por un número positivo; cambia de signo si se multiplica una por un número negativo; y vale 1 en valor absoluto solo si los puntos caen sobre una recta.

También se siguen varias cosas que $r$ **no** es. No es la pendiente: una relación muy empinada con mucho ruido tiene $r$ bajo y una relación casi plana sin ruido tiene $r$ alto. No es un porcentaje: su cuadrado es la fracción de varianza de $y$ que una recta en $x$ reproduce, y aun esa lectura es descriptiva. No es comparable entre muestras con rangos distintos: si se seleccionan solo los años de crisis, el rango de precios se estrecha y la correlación suele bajar, un efecto conocido como restricción de rango. Y no es robusta: un solo año de hambruna con muchos motines puede llevar $r$ de 0,1 a 0,8.

Por esta última razón es buena práctica informar Pearson y Spearman juntos. Cuando discrepan mucho, hay que mirar el gráfico: o la relación es monótona y curva (Spearman alto, Pearson menor) o un punto aislado está fabricando la linealidad (Pearson alto, Spearman bajo).

### Por qué la tendencia fabrica correlación

Considera dos series independientes con tendencia lineal: $x_t=a t+u_t$ e $y_t=b t+v_t$, con $u_t$ y $v_t$ ruidos sin relación entre sí. La covarianza entre $x$ e $y$ contiene el término $ab\operatorname{Var}(t)$, que crece con la longitud de la ventana. Alargar la serie, que normalmente mejora una estimación, aquí empuja la correlación hacia 1 (o hacia −1 si $a$ y $b$ tienen signos opuestos). **El tiempo es la causa común.**

El caso de las caminatas aleatorias es peor, porque no hay tendencia determinista que retirar. Si $x_t=x_{t-1}+u_t$, la serie vaga, y dos series que vagan durante un siglo tienden a mostrar tramos largos en que suben o bajan juntas por azar. La distribución de $r$ entre caminatas independientes no se concentra alrededor de cero al aumentar $n$: permanece ancha. La práctica en código lo muestra.

Hay tres respuestas habituales, cada una con un supuesto:

1. **Diferenciar.** Se correlacionan $\Delta x_t=x_t-x_{t-1}$ y $\Delta y_t$. Es la respuesta natural para caminatas aleatorias. Cambia la pregunta: ahora se examina si los *cambios de corto plazo* se acompañan.
2. **Retirar una tendencia estimada.** Se ajusta una recta u otra curva a cada serie y se correlacionan los residuos. Es la respuesta natural para tendencias deterministas y depende de acertar con la forma.
3. **Modelar la relación de largo plazo.** Cuando se sospecha que dos series persistentes están ligadas por un equilibrio, existen métodos de cointegración. Exigen series largas, que la historia preindustrial rara vez ofrece con calidad homogénea.

El error frecuente es elegir entre las tres después de ver cuál da el resultado deseado. La transformación debe justificarse por la pregunta. Si la hipótesis es de economía moral, «la gente se amotina cuando el precio salta», la variable teórica ya es un cambio y diferenciar es lo coherente. Si la hipótesis es de empobrecimiento secular, diferenciar puede eliminar precisamente lo que se quería estudiar, y entonces hace falta otra fuente de identificación.

### Una correlación, muchas historias

Hans Reichenbach formuló con claridad la idea de que dos sucesos correlacionados, ninguno de los cuales influye en el otro, remiten a una causa común (Reichenbach, 1956). El principio organiza el menú de explicaciones de cualquier correlación observada entre precio $P$ y motines $M$:

```mermaid
flowchart TD
    R[Correlacion observada entre precio y motines] --> A[El precio causa motines]
    R --> B[El temor a motines causa acaparamiento y sube el precio]
    R --> C[Una guerra encarece el grano y ademas genera desordenes]
    R --> D[Ambas series tienen tendencia]
    R --> E[Solo se archivan precios de anos conflictivos]
    R --> F[Azar en una muestra pequena o entre series persistentes]
    A --> G[Predice respuesta a malas cosechas exogenas]
    B --> H[Predice alzas previas a cosechas normales]
    C --> I[Predice desordenes sin alza en plazas abastecidas]
    D --> J[Predice colapso al diferenciar]
    E --> K[Predice huecos de precio en anos tranquilos]
    F --> L[Predice falla fuera de muestra]
```

La columna inferior es la parte importante. Cada historia deja una huella distinta, y el trabajo empírico consiste en ir a buscar esas huellas. Judea Pearl y Dana Mackenzie han popularizado la formulación general: ninguna cantidad de información sobre la distribución conjunta de $P$ y $M$ decide por sí sola entre estructuras causales que producen esa misma distribución; hacen falta supuestos causales o variación de otro tipo (Pearl y Mackenzie, 2018). Las clases [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) y [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) tratan dos maneras de obtener esa variación.

Nótese la quinta historia, la de selección. Si la existencia del dato depende de ambas variables, por ejemplo porque los cabildos anotaban el precio con cuidado cuando necesitaban justificar medidas ante un desorden, la correlación en la muestra conservada puede ser fuerte aun cuando en la población de años no exista. Condicionar por «este año tiene documentación» es condicionar por una consecuencia común, y crea asociación donde no la había.

### Rezagos: el orden en el tiempo

La pregunta del bloque tiene una palabra temporal: ¿*anticipa* el precio los motines? Una correlación contemporánea no la contesta. La herramienta descriptiva es la correlación cruzada:

$$
\rho_k=\operatorname{corr}(\Delta x_t,\,\Delta y_{t+k}).
$$

Si $\rho_1$ es alta y $\rho_{-1}$ es baja, los saltos de precio tienden a ir seguidos de aumentos en la protesta y no precedidos por ellos. Es información valiosa, con cuatro cautelas. La primera: si se examinan veinte rezagos y se informa el mejor, el coeficiente está inflado por la búsqueda ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) cuantifica ese efecto). La segunda: la datación debe ser más fina que el rezago de interés; con cosecha en verano y motines en primavera, el «año» calendario puede poner la causa después del efecto. La tercera: la agregación temporal destruye rezagos cortos, y por eso datos decenales no pueden contestar una pregunta sobre semanas. La cuarta: la anticipación por parte de los actores invierte el orden sin invertir la causalidad.

### Qué hacer con una correlación que sobrevive

Supón que la correlación entre cambios de precio y cambios de protesta resiste la diferenciación, aparece con el rezago esperado y se ve también en Spearman. ¿Entonces qué? Hay tres movimientos razonables antes de escribir.

El primero es una **prueba placebo**: correlacionar la misma serie de motines con una variable que no debería tener relación, por ejemplo el precio de un bien que la población amotinable no consumía, o el precio del trigo en una región sin conexión comercial. Si el placebo da lo mismo, el procedimiento está captando otra cosa.

El segundo es una **prueba de réplica interna**: partir el período en dos mitades fijadas antes de mirar y ver si el signo y el orden de magnitud se conservan.

El tercero es **traducir el coeficiente a unidades**. «$r=0{,}45$» no significa nada para quien quiere saber algo de Trigales. «En los años posteriores a un alza superior a diez reales hubo motín cuatro de cada diez veces; en el resto, una de cada diez» sí. Esa traducción prepara el terreno para la regresión de [C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md).

### Cómo se escribe el resultado

Un hallazgo correlacional publicable tiene seis componentes: la unidad de observación, la ventana, la transformación aplicada a cada serie, el coeficiente con su tamaño muestral, el resultado de al menos una prueba de resistencia y la lista de rivales no descartados. Por ejemplo, con datos ficticios: «En 84 años-villa, el cambio anual logarítmico del precio del trigo en otoño correlaciona 0,38 (Spearman 0,35) con el cambio en el número de motines del año agrícola siguiente. La asociación es similar en ambas mitades del período y cercana a cero usando el precio de la cera. No se descartan choques bélicos comunes».

Es más largo que «el precio explica los motines». También es una frase que otro investigador puede intentar derribar, que es lo que la hace científica.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C020](../../assets/diagramas/clases/C020-ejemplo.svg)

Los seis puntos decenales **ficticios** de la tesis del caso de apertura son:

| Década | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Precio $x$ (reales) | 10 | 12 | 11 | 15 | 18 | 24 |
| Motines $y$ | 0 | 2 | 3 | 3 | 4 | 6 |

**Paso 1. Medias y desviaciones.** $\bar{x}=15$ e $\bar{y}=3$. Las desviaciones del precio son −5, −3, −4, 0, 3, 9; las de los motines son −3, −1, 0, 0, 1, 3.

**Paso 2. Covarianza.** Los productos de desviaciones son 15, 3, 0, 0, 3 y 27, que suman 48. Con divisor $n-1=5$,

$$
\operatorname{cov}(x,y)=\frac{48}{5}=9{,}6 \text{ reales}\cdot\text{motines}.
$$

Obsérvese que la última década aporta 27 de los 48: más de la mitad de la covarianza viene de un solo punto.

**Paso 3. Pearson.** Las sumas de cuadrados son 140 para el precio y 20 para los motines. Entonces

$$
r=\frac{48}{\sqrt{140\cdot 20}}=\frac{48}{52{,}92}\approx 0{,}907.
$$

Este es el 0,91 de la tesis.

**Paso 4. Spearman.** Los rangos del precio son 1, 3, 2, 4, 5, 6. Los de los motines, con rango promedio para el empate en 3, son 1, 2, 3,5, 3,5, 5, 6. El coeficiente de Pearson entre ambos vectores de rangos es $15{,}5/\sqrt{17{,}5\cdot 17}\approx 0{,}899$. También alto: la relación en niveles es monótona, como cabe esperar de dos series que suben.

**Paso 5. Primeras diferencias.** Calculamos los cambios de una década a la siguiente.

| Transición | 1→2 | 2→3 | 3→4 | 4→5 | 5→6 |
|---|---|---|---|---|---|
| $\Delta x$ | +2 | −1 | +4 | +3 | +6 |
| $\Delta y$ | +2 | +1 | 0 | +1 | +2 |

Las medias son 2,8 y 1,2. La suma de productos de desviaciones es 1,2; las sumas de cuadrados son 26,8 y 2,8. Por tanto,

$$
r_{\Delta}=\frac{1{,}2}{\sqrt{26{,}8\cdot 2{,}8}}=\frac{1{,}2}{8{,}66}\approx 0{,}139.
$$

El coeficiente cayó de 0,91 a 0,14. Fíjate en la transición 3→4: el precio subió 4 reales y los motines no se movieron. Y en la 2→3: el precio bajó y los motines aumentaron. En niveles, ambos episodios quedaban ocultos bajo la subida general.

**Paso 6. Redactar.** «En seis décadas ficticias, precio y motines crecieron conjuntamente ($r=0{,}91$ en niveles). Los cambios decenales de ambas series muestran una asociación débil ($r=0{,}14$, cinco diferencias), por lo que los datos no permiten atribuir la covariación a una respuesta de la protesta a las fluctuaciones del precio. Con este tamaño muestral tampoco permiten descartarla. Se requieren datos anuales». Esa última oración es la que convierte un resultado negativo en un programa de trabajo.

## 💻 Práctica en código

El programa hace dos cosas. Primero genera miles de pares de series **independientes** de cien años y cuenta con qué frecuencia su correlación supera 0,3 en valor absoluto, bajo tres procesos: ruido sin memoria, series con tendencia y caminatas aleatorias. Después genera un Trigales sintético donde la verdad es conocida (los motines responden al salto de precio del año anterior) y calcula la correlación cruzada para varios rezagos.

```python
import math
import random
import statistics as st

rng = random.Random(20)
n, R = 100, 3000

def ruido():
    return [rng.gauss(0, 1) for _ in range(n)]

def tendencia():
    return [0.03 * t + rng.gauss(0, 1) for t in range(n)]

def caminata():
    x, s = [], 0.0
    for _ in range(n):
        s += rng.gauss(0, 1)
        x.append(s)
    return x

def diff(x):
    return [b - a for a, b in zip(x, x[1:])]

print("series INDEPENDIENTES, % de pares con |r| > 0,30")
for nombre, gen in (("sin memoria", ruido), ("con tendencia", tendencia),
                    ("caminata aleatoria", caminata)):
    niv = dif = 0
    for _ in range(R):
        x, y = gen(), gen()
        niv += abs(st.correlation(x, y)) > 0.30
        dif += abs(st.correlation(diff(x), diff(y))) > 0.30
    print(f"  {nombre:<19} niveles {100 * niv / R:5.1f} %   diferencias {100 * dif / R:5.1f} %")

# Trigales sintetico: los motines responden al salto de precio del año anterior
logp, riesgo = [math.log(18)], [0.0]
for t in range(1, 400):
    logp.append(logp[-1] + rng.gauss(0.004, 0.12) - 0.25 * (logp[-1] - math.log(18)))
    salto_previo = logp[t - 1] - logp[t - 2] if t >= 2 else 0.0
    riesgo.append(6 * salto_previo + rng.gauss(0, 0.8))

dp = diff(logp)
m = riesgo[1:]
print("\ncorrelacion entre cambio de precio en t y protesta en t+k")
for k in range(-3, 4):
    if k >= 0:
        a, b = dp[:len(dp) - k], m[k:]
    else:
        a, b = dp[-k:], m[:len(m) + k]
    print(f"  k = {k:+d}   r = {st.correlation(a, b):+.2f}")
```

Lee el primer bloque por filas. Con ruido sin memoria, un coeficiente de 0,30 con cien observaciones es raro. Con tendencia compartida aparece en una fracción grande de los pares en niveles, y con caminatas aleatorias en la mayoría. La segunda columna muestra que diferenciar devuelve las tres situaciones a una tasa baja. Ninguna de estas series tenía relación alguna con su pareja.

El segundo bloque muestra qué se ve cuando sí hay una relación con rezago: el coeficiente positivo dominante aparece en $k=+1$, que es el rezago programado. Observa también que otros rezagos no son exactamente cero; en parte por azar y en parte porque la reversión del precio hacia su media induce autocorrelación en sus propios cambios. Leer una función de correlación cruzada exige conocer la dinámica de cada serie por separado.

Tres extensiones. Reduce $n$ de 100 a 30 y observa cómo sube la tasa de coeficientes grandes incluso en la fila sin memoria. Agrega la serie de protesta en bloques de diez años y repite la correlación cruzada: comprobarás que el rezago desaparece. Y construye una versión donde los comerciantes suben el precio en $t$ porque anticipan la protesta de $t+1$, sin que el precio tenga efecto alguno: verifica que la función cruzada se parece a la anterior.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que correlacionar niveles de series persistentes produce coeficientes altos entre series independientes con frecuencia elevada. Es un resultado analítico y reproducible por simulación, conocido desde Yule y sistematizado por Granger y Newbold.

**Sostiene con firmeza** que una correlación, por alta que sea, no identifica por sí sola la dirección causal ni descarta causas comunes o selección.

**Sostiene moderadamente**, en lo sustantivo, que en economías preindustriales los precios de los alimentos básicos subían con fuerza tras malas cosechas y que la protesta por subsistencias fue más frecuente en esos episodios. La asociación de corto plazo tiene apoyo en historiografías regionales diversas. Su magnitud varía mucho con la fuente, la región y la definición de motín.

**Es materia de debate** cuánto de la variación de largo plazo en la conflictividad puede atribuirse a precios. Bohstedt, por ejemplo, documenta para Inglaterra que la frecuencia de los motines por alimentos cambió con condiciones políticas y que hubo carestías severas con respuestas muy distintas (Bohstedt, 2010). Una correlación secular no puede arbitrar esa discusión.

**No sostiene** que diferenciar sea siempre lo correcto. Si la relación teórica es entre niveles persistentes, la primera diferencia puede eliminar la señal y aumentar el peso del error de medición, que en series históricas es considerable. Un coeficiente bajo en diferencias, con pocas observaciones ruidosas, es compatible con un efecto real.

**No sostiene** que un rezago positivo pruebe precedencia causal. Los actores anticipan, los archivos fechan con desfase y la agregación desplaza acontecimientos entre años.

## 🌎 Desde Chile y América Latina

La literatura latinoamericana sobre precios y crisis ofrece un terreno natural para estas cautelas. En el México borbónico, la asociación entre alzas del maíz, crisis agrícolas y tensiones sociales fue planteada tempranamente por Florescano (Florescano, 1969), y la pregunta de cuánto conecta esa secuencia con la movilización de 1810 ha acompañado a la historiografía desde entonces. Es un caso ejemplar del riesgo de selección: la sequía y la carestía de 1808-1810 son muy visibles porque sabemos qué vino después. Para evaluar la asociación hay que mirar también las carestías comparables que *no* fueron seguidas de insurrección.

John Coatsworth, al examinar los obstáculos al crecimiento mexicano del siglo XIX, discute el peso relativo de factores que se mueven juntos en el largo plazo, como geografía, costos de transporte, instituciones y conflicto (Coatsworth, 1978). Leído desde esta clase, su problema es el de la causa común: cuando guerra civil, desorden fiscal y deterioro del comercio coinciden durante décadas, ninguna correlación bivariada entre dos de ellos puede sostener una atribución.

Para Chile, considera una pregunta tentadora: ¿se asocia la inflación del siglo XX con la frecuencia de huelgas? Ambas series pueden construirse, ambas tienen tramos de fuerte persistencia y ambas están condicionadas por cambios de régimen que alteraron simultáneamente la política de precios, el derecho a huelga y la manera de registrar los conflictos. Una correlación en niveles entre 1930 y 1990 mezclaría todo eso. Un diseño mínimamente responsable trabajaría con cambios dentro de períodos de reglas laborales estables, marcaría los quiebres de fuente y usaría un placebo. Las compilaciones de largo plazo como la de Díaz, Lüders y Wagner (Díaz, Lüders y Wagner, 2016) facilitan la parte económica de ese trabajo; la serie de conflictos exige otra crítica de fuentes.

Regla práctica para la región: antes de correlacionar dos series que cruzan una independencia, una guerra o un golpe, dibuja esas fechas como líneas verticales y calcula el coeficiente dentro de cada tramo. Si solo existe en la serie completa, probablemente estás midiendo el quiebre.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en tríos): la fábrica de correlaciones.** Una persona genera en secreto cuatro pares de series anuales de ochenta años modificando el programa de la práctica: uno con relación real con rezago de un año, uno con tendencia común, uno con causa común de corto plazo y uno con selección (solo se conservan los años en que la suma de ambas variables supera un umbral). Las otras dos reciben los pares sin etiqueta y deben clasificarlos, usando como máximo correlación en niveles, en diferencias, correlación cruzada y gráficos. Entregan un informe de una página con su clasificación, la evidencia para cada decisión y, sobre todo, qué par no pudieron clasificar y qué dato adicional habrían necesitado.

**Ejercicio 1 (básico).** Tres años ficticios tienen precios 20, 25, 30 y motines 3, 1, 2. Calcula la covarianza y el coeficiente de Pearson. ¿Qué pasa con cada uno si el precio se expresa en maravedís, a 34 maravedís por real?

<details>
<summary>Solución</summary>

Medias: 25 y 2. Desviaciones del precio: −5, 0, 5; de los motines: 1, −1, 0. Productos: −5, 0, 0, suma −5; la covarianza es $-5/2=-2{,}5$ reales por motín. Sumas de cuadrados: 50 y 2, de modo que $r=-5/\sqrt{100}=-0{,}5$. En maravedís la covarianza se multiplica por 34 y pasa a −85, mientras que $r$ sigue siendo −0,5. Con tres puntos, ese −0,5 no autoriza ninguna conclusión.

</details>

**Ejercicio 2 (básico-intermedio).** Cinco villas ficticias tienen precios 16, 17, 18, 19, 60 y motines 5, 4, 3, 2, 9. Sin calcular con exactitud, predice el signo de Pearson y el de Spearman. Después calcula Spearman.

<details>
<summary>Solución</summary>

El punto (60, 9) arrastra Pearson hacia un valor positivo alto, aunque en las otras cuatro villas la relación es perfectamente negativa. Los rangos del precio son 1, 2, 3, 4, 5 y los de los motines 4, 3, 2, 1, 5. Desviaciones: −2, −1, 0, 1, 2 y 1, 0, −1, −2, 2. La suma de productos es $-2+0+0-2+4=0$, así que Spearman vale 0. Pearson, en cambio, es cercano a 0,8. La discrepancia manda a mirar el gráfico y a preguntar qué es esa quinta villa.

</details>

**Ejercicio 3 (intermedio).** Dos series son $x_t=2t$ e $y_t=100-3t$ para $t=1,\dots,50$, sin ruido. ¿Cuánto vale su correlación en niveles? ¿Qué ocurre con sus primeras diferencias? Interpreta.

<details>
<summary>Solución</summary>

En niveles, $y$ es una función lineal decreciente de $x$ ($y=100-1{,}5x$), de modo que $r=-1$. Las primeras diferencias son constantes, 2 y −3; su desviación estándar es cero y el coeficiente no está definido. La correlación perfecta en niveles provenía por completo del tiempo como causa común, y una vez retirada la tendencia no queda variación con la cual estimar nada.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un estudio ficticio encuentra $\rho_{+1}=0{,}41$ entre el cambio del precio en otoño y los motines del año calendario siguiente, y $\rho_0=0{,}05$ con los motines del mismo año calendario. Los motines ocurren casi todos entre marzo y mayo. ¿Qué dirías del «rezago de un año»?

<details>
<summary>Solución</summary>

El rezago de doce meses es en buena medida un artefacto de calendario. Un alza en octubre y un motín en abril están separados por seis meses, pero caen en años calendario distintos. Lo correcto es redefinir la unidad como año agrícola (por ejemplo, de agosto a julio), con lo cual la asociación pasaría a ser contemporánea, o trabajar con datos mensuales. La conclusión sustantiva puede mantenerse; la descripción del rezago no.

</details>

**Ejercicio 5 (avanzado).** En una población de años, los saltos de precio $P$ y los motines $M$ son independientes; cada uno ocurre con probabilidad 0,5. Un año queda documentado si ocurrió al menos uno de los dos. Calcula $P(M\mid P)$ y $P(M\mid \text{no } P)$ entre los años documentados.

<details>
<summary>Solución</summary>

Las cuatro combinaciones tienen probabilidad 0,25 cada una. La combinación sin salto y sin motín no queda documentada. Entre los tres casos restantes, los años con salto son dos, uno con motín y uno sin él, de modo que $P(M\mid P)=0{,}5$. El único año documentado sin salto tiene motín, de modo que $P(M\mid \text{no } P)=1$. En el archivo, los saltos de precio parecen *reducir* los motines, aunque en la población no hay relación alguna. Es selección por una consecuencia común.

</details>

## ⚠️ Errores frecuentes

**Correlacionar niveles seculares.** Es el error central. Dos líneas que suben durante un siglo correlacionan; eso describe el siglo y no la relación.

**Elegir la transformación por el resultado.** Probar niveles, diferencias, logaritmos y tres ventanas, y publicar la combinación más favorable, produce hallazgos que no sobreviven a otra muestra. La transformación se decide por la hipótesis y se declara antes.

**Leer $r$ como tamaño de efecto.** Un coeficiente no dice cuántos motines más siguen a un alza de cinco reales. Para eso hace falta una pendiente, con sus unidades, y esa es materia de [C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md).

**Interpretar $r\approx 0$ como ausencia de relación.** Los umbrales, las relaciones en U y los efectos que solo aparecen en ciertos regímenes políticos pueden dar correlaciones lineales nulas. Grafica antes de archivar la hipótesis.

**Olvidar el proceso de conservación.** Si el dato existe porque pasó algo, la correlación en la muestra conservada puede tener cualquier signo. Pregunta siempre por qué existe cada fila.

**Confundir adelanto con causa.** Que $x$ se mueva antes que $y$ es compatible con que los actores muevan $x$ porque esperan $y$. En mercados de grano, la anticipación es la regla.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué el valor de la covarianza no informa sobre la fuerza de una relación?
2. Describe un par de series históricas, de un tema que te interese, que correlacionaría en niveles por tendencia común.
3. ¿En qué situación preferirías Spearman a Pearson, y en qué situación ambos te fallarían?
4. ¿Qué pregunta contesta la correlación en primeras diferencias que no contesta la correlación en niveles?
5. Dibuja tres estructuras causales distintas que produzcan una correlación positiva entre precio y motines, y escribe la predicción que las separa.
6. ¿Qué placebo propondrías para la pregunta del trigo y qué resultado te haría desconfiar de tu análisis?

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Cálculo | 20 % | Errores en coeficientes o transformaciones | Coeficientes correctos en niveles y diferencias | Añade intervalos de variación por semilla |
| Diagnóstico de tendencia | 25 % | No la examina | La detecta y la trata | Justifica la transformación por la hipótesis |
| Estructuras rivales | 25 % | Una sola historia | Tres historias posibles | Cada historia con una predicción que la distingue |
| Límites | 15 % | Declara todo clasificado | Señala un caso ambiguo | Precisa qué dato resolvería la ambigüedad |
| Redacción | 15 % | Verbos causales | Lenguaje de asociación | Frase reproducible, con unidad, ventana y transformación |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La correlación dice si dos cosas se mueven juntas, no si una causa la otra.
> - Dos series que suben con los años van a correlacionar aunque no tengan nada que ver.
> - Una correlación cercana a cero no descarta que haya relación: puede no ser en línea recta.
> - No te dice cuánto cambia una cosa cuando cambia la otra.
> - Probar muchas versiones y mostrar solo la que resultó es hacer trampa sin querer.
>
> **Si te quedas con una sola idea:** que dos líneas suban juntas puede no decir nada más que las dos subieron.
>
> 💡 **Tip:** Ante una correlación alta, lo primero es preguntar: ¿estas dos cosas venían creciendo de todas formas?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Yule, G. U. (1926). *Why do we sometimes get nonsense-correlations between time-series? A study in sampling and the nature of time-series*. Journal of the Royal Statistical Society. — El diagnóstico original. Leer los primeros ejemplos y la explicación por dependencia entre observaciones sucesivas.
- Granger, C. W. J., Newbold, P. (1974). *Spurious regressions in econometrics*. Journal of Econometrics. — Simulaciones con caminatas aleatorias independientes. Leer junto con la práctica en código.
- Spearman, C. (1904). *The proof and measurement of association between two things*. The American Journal of Psychology. — Origen del coeficiente por rangos y discusión temprana del error de medición.
- Kendall, M. G. (1938). *A new measure of rank correlation*. Biometrika. — Alternativa ordinal basada en pares concordantes. Útil cuando hay pocas observaciones.
- Reichenbach, H. (1956). *The Direction of Time*. University of California Press. — Formulación filosófica del principio de la causa común. Leer la parte dedicada a la estructura causal.
- Pearl, J., Mackenzie, D. (2018). *The Book of Why: The New Science of Cause and Effect*. Basic Books. — Introducción accesible a los diagramas causales, incluida la selección por consecuencias comunes.
- Bohstedt, J. (2010). *The Politics of Provisions: Food Riots, Moral Economy, and Market Transition in England, c. 1550–1850*. Ashgate. — Contrapeso histórico a una lectura puramente correlacional de precios y protesta.
- Florescano, E. (1969). *Precios del maíz y crisis agrícolas en México (1708-1810)*. El Colegio de México. — Serie y argumento clásicos. Leer preguntando qué carestías no fueron seguidas de desórdenes mayores.
- Coatsworth, J. H. (1978). *Obstacles to economic growth in nineteenth-century Mexico*. The American Historical Review. — Ejemplo de discusión de factores que covarían en el largo plazo.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones UC. — Fuente de series largas para Chile; antes de correlacionar, localizar los empalmes.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C019 · Estadística descriptiva](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C021 · Regresión lineal y residuos →](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
