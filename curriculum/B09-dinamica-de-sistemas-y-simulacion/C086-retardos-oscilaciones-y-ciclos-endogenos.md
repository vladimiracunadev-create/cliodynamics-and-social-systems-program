<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C085 · Depredador-presa y modelos de población y Estado](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C087 · Señales de alerta temprana y puntos de inflexión →](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C086 · Retardos, oscilaciones y ciclos endógenos

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — que los retardos en la retroalimentación pueden generar oscilaciones está demostrado; que los ciclos sociales de larga duración observados sean endógenos, o siquiera ciclos, sigue en discusión.

![Escena de una ducha con cañería larga: el agua caliente ya viene en camino mientras la persona, bajo el agua fría, decide abrir más la llave](../../assets/diagramas/clases/C086.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo la demora puede producir ciclos. Si reaccionas con información vieja, sigues empujando cuando ya habías llegado, te pasas y después corriges de más. La clase también advierte que un ciclo aparente puede ser puro azar o un efecto de cómo se suavizaron los datos.
>
> **Piénsalo así.** Te metes a la ducha y sale fría. Giras la llave, el agua tarda en llegar caliente y giras más. De pronto te quemas, giras al otro lado y te congelas. Nadie quería un ciclo: lo hizo la demora de la cañería.
>
> **Al terminar vas a poder** mirar una serie histórica que parece cíclica y decidir qué evidencia separaría un ciclo propio del sistema de uno causado por golpes externos, azar o el procesamiento.
<!-- /intro -->

## 🏛️ Caso de apertura

Cualquiera que se haya duchado con un calefón lejano conoce la teoría de esta clase. El agua sale fría, giras la llave hacia el calor. No pasa nada, porque el agua caliente tarda en recorrer la cañería, así que giras más. Cuando por fin llega, quema. Giras hacia el frío, no pasa nada, giras más, y ahora está helada. El sistema tiene un objetivo claro, un actor atento y una corrección en el sentido correcto, y aun así oscila. Basta con que el actor reaccione a la temperatura de hace diez segundos.

La versión económica fue descrita hace casi un siglo en mercados agrícolas. Los criadores deciden cuántos cerdos producir mirando el precio actual, pero los cerdos tardan en estar listos para la venta. Si el precio es alto, muchos amplían; cuando esa producción llega junta al mercado, el precio se hunde; con precio bajo, muchos se retiran, y la escasez posterior lo vuelve a subir. Mordecai Ezekiel sistematizó el argumento como teorema de la telaraña, por la forma que dibuja la trayectoria en un gráfico de oferta y demanda (Ezekiel, 1938). Michał Kalecki había propuesto poco antes una teoría del ciclo económico basada en un retardo de la misma familia, entre la decisión de invertir y la entrada en operación del equipo (Kalecki, 1935).

John Sterman llevó el fenómeno al laboratorio. Pidió a participantes que gestionaran inventarios en una cadena de distribución de cerveza, con retrasos entre pedir y recibir. Con una demanda del consumidor que cambiaba una sola vez, de un nivel constante a otro, los participantes generaban oscilaciones grandes en pedidos e inventarios, y tendían a atribuirlas a fluctuaciones de la demanda que no habían existido. Su análisis mostró que solían ignorar o subestimar lo que ya habían pedido y aún no llegaba (Sterman, 1989).

Ese último detalle es el que interesa a un historiador. **Los actores dentro de un ciclo endógeno suelen explicarlo por causas externas**, y esas explicaciones son las que quedan en las fuentes. Antes de seguir, piensa en un episodio de auge y caída que conozcas bien y escribe: ¿qué se decidía con información vieja?, ¿qué estaba «en la cañería» sin que nadie lo contara?, ¿cuánto tardaba en llegar?

## 🎯 Propósito

Con el calefón nadie necesita que le demuestren nada: corregir en la dirección correcta, pero tarde, produce agua hirviendo y agua helada por turnos. Lo que cuesta es reconocer la misma escena cuando la cañería mide veinte años y quien gira la llave es una universidad, una corona o un mercado de granos.

Aquí se resuelve algo que quedó pendiente en [C085](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md). El modelo depredador-presa dejaba de oscilar apenas le poníamos tierra finita, y sin embargo muchas series históricas parecen subir y bajar una y otra vez. El retardo es una de las respuestas más generales que hay. Vas a verla primero en un reino que pierde doscientos escribanos en una epidemia y que, sin que nada más ocurra, veinte años después está quejándose de que sobran letrados. Luego en una ecuación con un umbral exacto a partir del cual el ciclo se sostiene solo.

Y después viene la parte antipática, que es la que te va a ahorrar más errores. El ojo encuentra ciclos en cualquier serie suavizada, una media móvil puede fabricarlos a partir de ruido puro y seis siglos de datos contienen poquísimos ciclos seculares independientes. Así que la meta es doble: poder calcular si un retardo alcanza para producir la oscilación que se le atribuye, y poder decir de una serie que parece cíclica si apunta a un mecanismo interno, a choques, a un reloj externo o a tu propio filtro.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** retardos de información, de decisión, de maduración y de respuesta, e identificarlos en un argumento histórico.
2. **Analizar** una recurrencia lineal con retardo y determinar si converge, oscila amortiguadamente u oscila de manera creciente.
3. **Aplicar** la condición $r\tau>\pi/2$ de la logística con retardo y estimar el período resultante.
4. **Simular** ecuaciones con retardo discreto manteniendo una historia del estado.
5. **Demostrar** el efecto Slutzky-Yule: la generación de ciclos aparentes a partir de ruido.
6. **Contrastar** ciclo endógeno, oscilación excitada y forzante externo mediante predicciones distintas.
7. **Evaluar** cuántos grados de libertad efectivos sostienen una afirmación de periodicidad secular.

**Prerrequisitos:** dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)), integración numérica ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)), equilibrios y estabilidad ([C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md)) y depredador-presa ([C085](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md)). Para la parte empírica, series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)) y procesos estocásticos ([C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md)).

## 🧩 Conceptos clave

**Retardo.** Es el tiempo que pasa entre que se produce una condición y que su consecuencia llega a actuar: el agua caliente que tarda en recorrer la cañería, el cerdo que tarda meses en estar listo para la venta, el escribano que tarda años en formarse. En las ecuaciones aparece cuando la tasa de cambio en $t$ depende del estado en $t-\tau$, con $\tau>0$, y lo que lo hace honesto es que ese $\tau$ pueda estimarse a partir del mecanismo. No es lo mismo que un ajuste lento sin memoria, como el decaimiento exponencial hacia un objetivo: ese es gradual, pero reacciona al estado de ahora, no al de hace un rato.

**Sobrepaso.** Es pasarse del nivel de equilibrio al aproximarse a él: la ducha que quema antes de llegar a tibia. Se reconoce porque, partiendo por debajo, la trayectoria excede el equilibrio antes de estabilizarse o de invertir su marcha. No cuenta como sobrepaso un máximo alcanzado porque el propio equilibrio subió y luego bajó; ahí el sistema siguió a una meta móvil y no se pasó de ninguna.

**Ciclo endógeno.** Es una oscilación que se sostiene sola, generada por la estructura del sistema, sin que ningún forzante periódico ni ningún choque la alimente. La prueba es mental pero exigente: en el modelo, si apagas todo ruido y toda entrada variable, la oscilación debe persistir con una amplitud característica. Si desaparece al quitar el ruido, era una oscilación excitada, aunque el período lo fijara la estructura interna.

**Oscilación excitada.** Es la fluctuación casi periódica que ocurre cuando un sistema con un foco estable (que por sí solo se apagaría, como un columpio con roce) recibe golpes aleatorios que lo reactivan. Se reconoce por su autocorrelación, con lóbulos positivos y negativos que se apagan al aumentar el desfase, y por una fase que se desplaza al azar de un ciclo a otro. Se distingue de un ciclo estacional fijado por el calendario, que conserva su fase indefinidamente.

**Forzante externo.** Es una entrada que varía en el tiempo sin depender del estado del sistema: el clima para una economía agraria, un precio internacional para una economía pequeña. Se puede tratar como una función dada del tiempo, y su historia se reconstruye con fuentes independientes de lo que se estudia. Los precios internos de una economía grande no sirven de ejemplo, porque esa economía los empuja ella misma.

**Efecto Slutzky-Yule.** Es la aparición de ondulaciones de aspecto cíclico cuando se suman, promedian o filtran choques que en realidad eran independientes. La manera de comprobarlo es aplicar la misma transformación a ruido blanco y ver si también aparece periodicidad. Una periodicidad presente en la serie cruda, que se repite en series independientes y que predice fuera de muestra no se explica por este efecto.

## 📖 Desarrollo

### El caso mínimo: una recurrencia con memoria

Sea $z_t$ la desviación de una variable respecto de su objetivo y supongamos que se corrige una fracción $k$ de la desviación. Sin retardo,

$$
z_{t+1}=z_t-k\,z_t,
$$

y para $0<k<1$ la desviación decae suavemente. Ahora supongamos que la corrección se calcula con la desviación del período anterior:

$$
z_{t+1}=z_t-k\,z_{t-1}.
$$

El cambio parece menor. Buscando soluciones de la forma $z_t=\lambda^t$ se obtiene la ecuación característica $\lambda^2-\lambda+k=0$, con raíces

$$
\lambda=\frac{1\pm\sqrt{1-4k}}{2}.
$$

Para $k\le 1/4$ las raíces son reales y la desviación decae sin oscilar. Para $1/4<k<1$ son complejas con módulo $\sqrt{k}<1$: **oscilación amortiguada**, que no existía sin retardo. Para $k=1$ el módulo es uno y la oscilación se mantiene, con período 6. Para $k>1$ crece.

Tres lecciones caben en este ejemplo. Un solo período de demora bastó para crear oscilaciones. La intensidad de la reacción importa tanto como la demora: el mismo retardo es inocuo con un actor parsimonioso y explosivo con uno enérgico. Y el período de la oscilación es varias veces mayor que el retardo, lo que será importante al juzgar ciclos seculares: **un retardo de una generación puede producir un ciclo de varias generaciones**.

### La logística con retardo

En 1948 G. Evelyn Hutchinson propuso modificar la ecuación logística para que el freno dependiera de la población de un tiempo $\tau$ atrás (Hutchinson, 1948):

$$
\frac{dN}{dt}=rN(t)\left(1-\frac{N(t-\tau)}{K}\right).
$$

La interpretación es natural: los recursos que escasean hoy fueron consumidos por la población de ayer. El resultado matemático es nítido. Lo que decide la conducta es el producto adimensional $r\tau$:

- Si $r\tau\le 1/e\approx 0{,}37$, la población se acerca a $K$ sin oscilar.
- Si $1/e<r\tau<\pi/2\approx 1{,}57$, se acerca a $K$ con oscilaciones amortiguadas.
- Si $r\tau>\pi/2$, el equilibrio es inestable y aparece un **ciclo límite** sostenido. Justo por encima del umbral, el período es cercano a $4\tau$, y se alarga al alejarse.

El paso por $\pi/2$ es una bifurcación de Hopf, la manera típica en que un foco estable se convierte en un ciclo límite; el marco general de bifurcaciones está en Strogatz (Strogatz, 2015) y conecta con [C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md).

Haz la cuenta para una población agraria preindustrial. Con $r=0{,}01$ por año, para que haya ciclo sostenido haría falta $\tau>157$ años. Con $r=0{,}02$, $\tau>79$ años. Es decir, **el retardo demográfico simple de una generación, con tasas de crecimiento preindustriales, produce a lo más oscilaciones amortiguadas**, y con frecuencia ni eso. Quien proponga ciclos seculares por retardo debe señalar un retardo institucional largo, una respuesta mucho más empinada o un segundo stock. Este tipo de cálculo de servilleta elimina muchas hipótesis antes de abrir un archivo.

### Retardos que no son de una sola pieza

En la realidad los retardos se distribuyen. Entre el nacimiento de una cohorte grande y su llegada al mercado de trabajo, unos entran a los quince años y otros a los veinticinco. La manera estándar de modelarlo es una cadena de stocks: el flujo pasa por $n$ compartimentos sucesivos, cada uno con vaciamiento proporcional a su contenido. Con $n=1$ se obtiene un ajuste exponencial y con $n$ grande, algo cercano a un retardo fijo. La regla general es que **cuanto más disperso está el retardo, menos desestabiliza**. Promediar respuestas de muchos actores con demoras distintas amortigua.

Cuando la retroalimentación retardada es además fuertemente no lineal, la conducta puede ir más allá del ciclo. Michael Mackey y Leon Glass mostraron, en un modelo de regulación fisiológica, que una sola ecuación con retardo puede producir oscilaciones periódicas y también caos al aumentar la demora (Mackey y Glass, 1977).

### Retardos en la teoría estructural-demográfica

El argumento estructural-demográfico de Jack Goldstone, en *Revolution and Rebellion in the Early Modern World* (Goldstone, 1991), está lleno de retardos aunque no se presente como un modelo con ellos. El crecimiento de la población presiona precios y salarios con cierta demora; produce cohortes jóvenes unos veinte años después; multiplica aspirantes a posiciones de élite todavía más tarde; y la erosión fiscal se acumula en deudas que estallan cuando se cierran las fuentes de crédito. Turchin y Nefedov desarrollaron la versión cíclica, con fases de expansión, estanflación, crisis y depresión (Turchin y Nefedov, 2009), que se estudia en [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md).

Una hipótesis demográfica emparentada, para el siglo XX, es la de Richard Easterlin: cohortes grandes enfrentan peores perspectivas relativas, tienen menos hijos y producen cohortes pequeñas, que enfrentan mejores perspectivas y tienen más (Easterlin, 1980). Es un ciclo endógeno de libro, con período de unas dos generaciones, y su historia empírica es instructiva: se ajustó bien a cierta experiencia estadounidense de posguerra y ha funcionado de manera mucho más irregular en otros países y períodos.

### Ciclos que nadie puso ahí

Ahora la parte incómoda. En 1927 G. Udny Yule mostró que un proceso en que cada valor depende de los anteriores, golpeado por perturbaciones aleatorias, genera series de apariencia periódica con amplitud y fase cambiantes, y propuso modelar así las manchas solares (Yule, 1927). Eugen Slutzky mostró que basta **sumar o promediar móvilmente números aleatorios** para obtener ondulaciones que se parecen de manera asombrosa a ciclos económicos (Slutzky, 1937). Ragnar Frisch formuló la distinción que organiza desde entonces la discusión, entre el mecanismo de propagación, que da la forma y el período, y los impulsos, que dan la energía (Frisch, 1933).

La consecuencia para la historia es severa. Muchas series de larga duración se presentan suavizadas, con medias móviles de diez o veinticinco años, precisamente para «ver la tendencia». Ese tratamiento fabrica ondulaciones. Si después se cuentan los máximos y se mide su separación, se puede estar midiendo la ventana del filtro.

### Cuatro hipótesis para una serie ondulada

```mermaid
flowchart TD
    A[Serie de apariencia cíclica] --> B{"¿Aparece en la serie sin suavizar?"}
    B -->|No| C[Posible artefacto de filtrado]
    B -->|Sí| D{"¿Existe un forzante externo con ese período?"}
    D -->|Sí, y coincide la fase| E[Ciclo forzado]
    D -->|No| F{"¿La fase se mantiene entre ciclos?"}
    F -->|Se desplaza y la amplitud varía mucho| G[Oscilación excitada por choques]
    F -->|Amplitud estable y recuperación tras golpes| H[Candidato a ciclo endógeno]
    H --> I{"¿Se observa el retardo propuesto por separado?"}
    I -->|Sí, con magnitud suficiente| J[Hipótesis endógena con apoyo]
    I -->|No| K[Hipótesis endógena sin mecanismo demostrado]
```

Cada rama exige evidencia distinta. El **ciclo forzado** se contrasta con la historia independiente del forzante. La **oscilación excitada** se reconoce por la deriva de fase: predecir el próximo máximo se vuelve rápidamente imposible. El **ciclo endógeno** predice recuperación de la amplitud tras perturbaciones. Y en todos los casos la hipótesis de retardo tiene una predicción auxiliar barata: el retardo debe poder medirse aparte, en la edad de acceso a cargos, en la duración de las carreras, en los plazos de la deuda.

### Contar lo que de verdad se tiene

Un último punto de medición. Una serie anual de 800 años tiene 800 filas. Si la hipótesis es un ciclo de 250 años, contiene **unos tres ciclos**. La evidencia sobre periodicidad se parece más a tres observaciones que a ochocientas, porque los años dentro de un ciclo están fuertemente correlacionados. Con tres ciclos, períodos observados de 210, 260 y 310 años son compatibles con un ciclo endógeno ruidoso, con una oscilación excitada y con tres crisis sin relación entre sí. La estrategia razonable es aumentar el número de ciclos independientes comparando regiones con historias separadas, con la precaución sobre no independencia de [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md), y desplazar el contraste hacia predicciones sobre eslabones intermedios, que sí se observan muchas veces.

## 🧮 Ejemplo trabajado

![Escribanos en servicio cada cinco años en el reino ficticio: tras caer a 800 por una epidemia suben a 1.152 a los veinte años y vuelven a caer a 890](../../assets/diagramas/clases/C086-ejemplo.svg)

Un reino **ficticio** forma escribanos para su administración. Necesita 1.000 en servicio. Formar a uno toma dos quinquenios, y las autoridades deciden cada quinquenio cuántas plazas de estudio abrir mirando el déficit o excedente de escribanos en ese momento, sin descontar a quienes ya están estudiando. Sea $z_t$ la desviación respecto de 1.000 y $k$ la fracción del déficit que se manda a formar. Para mantener la aritmética corta, representamos la demora total con la recurrencia de un período adicional:

$$
z_{t+1}=z_t-k\,z_{t-1}.
$$

**Paso 1. Condición inicial.** Una epidemia mata de golpe a 200 escribanos en $t=0$. Antes todo estaba en equilibrio, así que $z_{-1}=0$ y $z_0=-200$.

**Paso 2. Reacción moderada, $k=0{,}2$.** Como $k<1/4$, no debería haber oscilación. Iterando: $z_1=-200-0{,}2\cdot 0=-200$; $z_2=-200-0{,}2\cdot(-200)=-160$; $z_3=-160+40=-120$; $z_4=-120+32=-88$; $z_5=-88+24=-64$. El déficit se cierra lentamente y sin sobrepasar.

**Paso 3. Reacción enérgica, $k=0{,}8$.** Ahora $1/4<k<1$: oscilación amortiguada.

| Quinquenio $t$ | $z_t$ | Escribanos en servicio | Lectura contemporánea |
|---|---|---|---|
| 0 | −200 | 800 | Epidemia: faltan escribanos |
| 1 | −200 | 800 | Se abrieron plazas y no llega nadie |
| 2 | −40 | 960 | Empiezan a llegar |
| 3 | +120 | 1.120 | Hay demasiados |
| 4 | +152 | 1.152 | Letrados sin oficio |
| 5 | +56 | 1.056 | El excedente cede |
| 6 | −65,6 | 934 | Vuelven a faltar |
| 7 | −110,4 | 890 | Escasez |
| 8 | −57,9 | 942 | Recuperación |

**Paso 4. Leer la tabla.** Un choque único produjo, veinte años después, una sobreproducción de 152 escribanos, el 15 % de la dotación, y cuarenta años después, una escasez nueva. Un cronista del quinquenio 4 podría atribuir la plétora de letrados a la ambición de las familias; uno del 7, la escasez a la decadencia de los estudios. Ambos estarían describiendo el eco de una epidemia.

**Paso 5. Calcular período y amortiguación.** Las raíces son $\lambda=(1\pm i\sqrt{2{,}2})/2$, con módulo $\sqrt{0{,}8}\approx 0{,}894$ y argumento $\theta=\arctan(\sqrt{2{,}2})\approx 0{,}977$ radianes. El período es $2\pi/\theta\approx 6{,}4$ quinquenios, unos **32 años**. La amplitud se multiplica por $0{,}894$ cada quinquenio, de modo que en un período completo se reduce a cerca de la mitad.

**Paso 6. Reacción excesiva, $k=1{,}2$.** El módulo es $\sqrt{1{,}2}\approx 1{,}095$: cada oscilación es mayor que la anterior. La misma institución, con la misma demora y autoridades algo más impacientes, desestabiliza su propio cuerpo de funcionarios.

**Paso 7. Probar la reforma.** Supón que las autoridades aprenden a descontar a quienes ya están estudiando. Eso equivale a decidir con la información completa, y la recurrencia vuelve a ser $z_{t+1}=(1-k)z_t$. Con $k=0{,}8$, el déficit de 200 se convierte en 40, 8, 1,6: desaparece sin oscilar. **La intervención eficaz fue contar lo que estaba en la cañería**, el mismo hallazgo de Sterman.

**Paso 8. Qué habría que ver en un archivo.** Si esta fuera la explicación de un episodio real, deberían encontrarse: matrículas o grados que suben tras la escasez y caen tras el excedente; un desfase entre matrícula y nombramientos del orden de la duración de los estudios; y, tras una reforma que introdujera planificación por cohortes, oscilaciones menores. Ninguna de las tres predicciones requiere contar ciclos.

## 💻 Práctica en código

El laboratorio tiene tres partes: la logística de Hutchinson a ambos lados del umbral, con período medido; la recurrencia de los escribanos con ruido; y la fabricación de un ciclo por media móvil. Datos **sintéticos**, solo biblioteca estándar.

```python
import math
import random

def hutchinson(r, tau, T=1200.0, dt=0.02):
    lag = int(round(tau / dt))
    N = [0.5] * (lag + 1)
    for _ in range(int(T / dt)):
        N.append(N[-1] + dt * r * N[-1] * (1 - N[-1 - lag]))
    return N[lag:]

tau = 1.0
print("r*tau   minimo  maximo   periodo/tau")
for rt in (0.3, 1.2, 1.5, 1.8, 2.2):
    dt = 0.002
    s = hutchinson(rt / tau, tau, T=400, dt=dt)
    cola = s[len(s) // 2:]
    lo, hi = min(cola), max(cola)
    picos = [i for i in range(1, len(cola) - 1)
             if cola[i - 1] < cola[i] >= cola[i + 1] and cola[i] > 1.02]
    if hi - lo > 0.05 and len(picos) > 2:
        per = f"{(picos[-1] - picos[0]) * dt / (len(picos) - 1) / tau:6.2f}"
    else:
        per = "   sin ciclo sostenido"
    print(f"{rt:5.2f}  {lo:6.3f}  {hi:6.3f}   {per}")

def escribanos(k, n=400, ruido=0.0, semilla=86):
    rng = random.Random(semilla)
    z = [0.0, -200.0]
    for _ in range(n):
        z.append(z[-1] - k * z[-2] + rng.gauss(0, ruido))
    return z[1:]

for ruido in (0.0, 30.0):
    z = escribanos(0.8, ruido=ruido)
    cola = z[-200:]
    de = math.sqrt(sum(x * x for x in cola) / len(cola))
    print(f"\nruido {ruido:4.1f}: dispersion en los ultimos 200 quinquenios = {de:7.2f}")

def media_movil(x, w):
    return [sum(x[i:i + w]) / w for i in range(len(x) - w + 1)]

def cruces(x):
    m = sum(x) / len(x)
    return sum(1 for a, b in zip(x, x[1:]) if (a - m) * (b - m) < 0)

def autocorr(x, k):
    m = sum(x) / len(x)
    num = sum((x[i] - m) * (x[i + k] - m) for i in range(len(x) - k))
    return num / sum((v - m) ** 2 for v in x)

rng = random.Random(1937)
blanco = [rng.gauss(0, 1) for _ in range(3000)]
print("\nventana  autocorr(10)  anios por ciclo aparente")
for w in (1, 11, 25, 51):
    s = media_movil(blanco, w) if w > 1 else blanco
    print(f"{w:5d}    {autocorr(s, 10):8.3f}      {2 * len(s) / max(cruces(s), 1):7.1f}")
```

En la primera tabla, comprueba que por debajo de $\pi/2$ la serie termina pegada a uno y que por encima oscila con un período cercano a cuatro retardos justo después del umbral, que se alarga al aumentar $r\tau$. En la segunda parte, sin ruido la oscilación de los escribanos se ha extinguido por completo y con ruido sigue viva indefinidamente: es la distinción de Frisch entre propagación e impulso. En la tercera, la fila con ventana 1 es ruido blanco, sin memoria; las filas siguientes son **el mismo ruido** promediado, que ahora muestra autocorrelación alta y «ciclos» cada vez más largos a medida que crece la ventana.

Extensiones. Primera: sustituye el retardo fijo de Hutchinson por una cadena de tres compartimentos con la misma demora media y busca el nuevo umbral de oscilación. Segunda: en `escribanos`, haz que la decisión descuente una fracción $f$ de lo que está en formación y dibuja la dispersión con ruido en función de $f$. Tercera: entrega a un compañero cuatro gráficos sin rotular —un ciclo límite, una oscilación excitada, una senoide con ruido y ruido suavizado— y pídele que los clasifique.

## ⚖️ Qué sostiene la evidencia y qué no

Lo seguro es de naturaleza analítica y reproducible: los retardos en bucles compensadores pueden generar sobrepaso, oscilaciones amortiguadas y ciclos límite; que se den o no depende conjuntamente de la demora y de la intensidad de la respuesta; y filtrar una serie sin memoria puede producir ciclos aparentes.

Menos definitivo es que los actores humanos, al gestionar sistemas con demoras, tiendan a sobrerreaccionar y a subestimar lo que ya han encargado. Hay evidencia experimental robusta en tareas de inventario y observaciones de campo compatibles, pero llevar eso a Estados y élites a lo largo de generaciones es una extrapolación.

Se discute, en cambio, la existencia de ciclos seculares endógenos de dos o tres siglos en sociedades agrarias. En algunos casos la coincidencia de varias series es sugerente; las críticas fuertes apuntan a la periodización, la selección de casos, el número efectivo de ciclos y los rivales climáticos o epidémicos. [C048](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md) y [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md) presentan ambos lados.

Donde la evidencia es más frágil es en las ondas largas de período fijo, políticas o económicas, inferidas de series suavizadas y de unos pocos máximos: es el terreno en que el efecto Slutzky-Yule y la elección posterior de fechas tienen más poder. De ahí que no se pueda sostener que toda recurrencia sea un ciclo, que identificar uno en el pasado autorice a fechar la próxima crisis, ni que un modelo con retardo ajustable explique algo por reproducir el período: con $\tau$ libre se obtiene casi cualquier período.

## 🌎 Desde Chile y América Latina

La historia económica latinoamericana es un repertorio de ciclos de exportación —plata, guano, salitre, caucho, café, cobre— y es por eso un buen lugar para aprender a distinguir las cuatro ramas del diagrama.

Buena parte de la oscilación de esas economías es **forzada**: precios internacionales, guerras europeas, crisis financieras en los centros. Carmen Cariola y Osvaldo Sunkel reconstruyeron la economía chilena del período 1830-1930 en esos términos, con fases de expansión ligadas a la demanda externa (Cariola y Sunkel, 1982). Atribuir esas fases a un retardo interno sin controlar por el forzante sería un error elemental.

Sobre el forzante actúan, sin embargo, **propagadores internos con retardo**. El salitre es un ejemplo para pensar. Abrir o ampliar oficinas salitreras requería capital, equipos, ferrocarril y enganche de trabajadores, con plazos de años. Los precios altos inducían ampliaciones que maduraban juntas y contribuían a episodios de sobreoferta, a los que los productores respondieron repetidas veces con combinaciones para restringir la producción. La estructura se parece a la telaraña de Ezekiel montada sobre una demanda externa variable. Cuánto de la volatilidad corresponde a cada componente es una pregunta empírica que se puede atacar con series de capacidad instalada, producción y precios, y con las fechas de las combinaciones salitreras.

La minería del cobre ofrece la versión contemporánea: entre la decisión de desarrollar un yacimiento grande y su producción plena pueden pasar diez años o más, lo que hace a la oferta poco sensible en el corto plazo y propensa a llegar tarde. La política fiscal chilena de balance estructural, adoptada a comienzos de este siglo, puede leerse en el lenguaje de esta clase: es una regla que intenta que el gasto reaccione a una estimación de ingresos de largo plazo y no al ingreso corriente, es decir, que reduce la intensidad $k$ con que el fisco responde a una señal ruidosa.

La educación superior ofrece un paralelo directo con los escribanos. La expansión de matrícula en carreras que tardan cinco o siete años en producir titulados, decidida por estudiantes y universidades mirando los salarios actuales, es una estructura candidata a sobrepaso. La región tiene registros administrativos de matrícula y titulación por carrera que permitirían contrastarla, y la pregunta conecta con la sobreproducción de élites de [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md).

## 🛠️ Taller y ejercicios

**Taller: ¿esto es un ciclo?** Consigue una serie larga publicada de alguna región latinoamericana de la que se diga que es cíclica (o genera una **sintética** con el código de la clase, sin mirar la semilla). Grafícala sin suavizar y luego con dos ventanas distintas, y cuenta cuántos ciclos completos contiene de verdad. Recorre las cuatro hipótesis del diagrama, propón un retardo, estima su magnitud con evidencia que no sea la propia serie y haz la cuenta de servilleta para ver si alcanza. Termina con una predicción sobre un eslabón intermedio y con una última frase que empiece por «Cambiaría de opinión si». Si lo haces con otras personas, pásenles la serie antes de contarles qué creen ver.

**Ejercicio 1 (básico).** Para $z_{t+1}=z_t-kz_{t-1}$, clasifica la conducta con $k=0{,}15$, $k=0{,}5$ y $k=1{,}3$.

<details>
<summary>Solución</summary>

Con $k=0{,}15<1/4$ las raíces son reales, positivas y menores que uno: retorno sin oscilación. Con $k=0{,}5$ son complejas con módulo $\sqrt{0{,}5}\approx 0{,}71$: oscilación amortiguada con rapidez; las raíces son $(1\pm i)/2$, con argumento $\pi/4$, así que el período es de 8 pasos. Con $k=1{,}3$ son complejas con módulo $\sqrt{1{,}3}\approx 1{,}14$: oscilación creciente.

</details>

**Ejercicio 2 (básico-intermedio).** Una población agraria tiene $r=0{,}008$ por año. ¿Qué retardo mínimo exigiría la ecuación de Hutchinson para un ciclo sostenido? ¿Y para oscilaciones amortiguadas?

<details>
<summary>Solución</summary>

El ciclo sostenido exige $r\tau>\pi/2$, es decir $\tau>1{,}571/0{,}008\approx 196$ años. Las oscilaciones, aun amortiguadas, exigen $r\tau>1/e$, es decir $\tau>0{,}368/0{,}008\approx 46$ años. Un retardo demográfico de 25 años daría $r\tau=0{,}2$: aproximación a la capacidad de carga sin oscilación alguna. La hipótesis de ciclos por simple retardo generacional no pasa la servilleta.

</details>

**Ejercicio 3 (intermedio).** Un libro ficticio presenta la tasa de revueltas de un reino, suavizada con media móvil de 31 años, y observa «un ciclo de unos 45 años». Escribe la objeción y el procedimiento para evaluarla.

<details>
<summary>Solución</summary>

Una media móvil de 31 años aplicada a ruido sin memoria produce ondulaciones con separación entre máximos de escala comparable o superior a la ventana, de modo que un período aparente de 45 años podría ser obra del filtro. Procedimiento: mostrar la serie cruda; generar mil series permutando al azar los años, aplicarles el mismo filtro y obtener la distribución del período aparente y de su amplitud; repetir el análisis con ventanas de 11 y 51 años y comprobar si el período se mueve con la ventana. Si se mueve, no es una propiedad del reino.

</details>

**Ejercicio 4 (intermedio-avanzado).** En el ejemplo de los escribanos con $k=0{,}8$, supón que las autoridades descuentan la mitad de la sobrerreacción reduciendo $k$ a 0,4, sin eliminar la demora. Calcula $z_1$ a $z_6$ desde $z_{-1}=0$, $z_0=-200$ y compara el máximo sobrepaso y el tiempo de cierre.

<details>
<summary>Solución</summary>

Iterando: $z_1=-200$, $z_2=-120$, $z_3=-40$, $z_4=8$, $z_5=24$, $z_6=20{,}8$. El sobrepaso máximo baja de 152 a unos 24 escribanos, de 15 % a poco más de 2 %. A cambio, el déficit sigue siendo de 120 en el segundo quinquenio, frente a 40 con $k=0{,}8$: la respuesta prudente tolera más escasez inicial para evitar la plétora posterior. Es el dilema clásico entre velocidad y estabilidad.

</details>

**Ejercicio 5 (avanzado).** Dos regiones muestran oscilaciones de unos 60 años en conflictividad. Diseña un contraste para distinguir un ciclo endógeno de una oscilación excitada usando únicamente la fase de la serie, y explica por qué puede no ser concluyente.

<details>
<summary>Solución</summary>

En un ciclo endógeno con ruido moderado, la separación entre máximos fluctúa alrededor del período propio y, tras una perturbación, la amplitud se recupera. En una oscilación excitada por choques, amplitud y fase dependen de los choques recientes y pueden pasar tramos largos casi sin oscilación. Se puede estimar la relación entre el tamaño de la amplitud en un ciclo y en el siguiente, y examinar si tras un tramo de amplitud baja la oscilación se restablece sin choques grandes identificables. No será concluyente con pocos ciclos: la deriva de fase se estima muy mal con cuatro o cinco máximos, el ruido de datación la infla y ambos modelos pueden producir tramos parecidos. Por eso conviene añadir la predicción sobre el retardo medido por separado.

</details>

## ⚠️ Errores frecuentes

**Suavizar primero y contar ciclos después.** El filtro puede ser el autor del ciclo. Muestra siempre la serie cruda y aplica el mismo procedimiento a ruido.

**Proponer un retardo sin hacer la cuenta.** Que exista una demora no implica que alcance. El producto entre intensidad de respuesta y demora decide, y suele poder estimarse en cinco minutos.

**Contar años en lugar de ciclos.** La longitud de la serie en filas no mide la evidencia sobre periodicidad. Informa cuántos ciclos completos hay.

**Dejar libre el retardo en la calibración.** Si $\tau$ se ajusta para igualar el período observado, la coincidencia de períodos deja de ser evidencia. El retardo debe venir de otra fuente.

**Integrar ecuaciones con retardo sin historia inicial.** Una ecuación con retardo necesita conocer el estado en todo el intervalo $[-\tau,0]$. Fijar esa historia en un valor arbitrario produce transitorios que pueden confundirse con dinámica propia; descártalos antes de medir.

**Creer la explicación de los contemporáneos.** Quien vive dentro de un ciclo endógeno suele atribuir cada fase a una causa de esa fase. Las fuentes narrativas son evidencia sobre percepciones y requieren contraste.

## ✅ Autoevaluación y rúbrica

La próxima vez que te duches, repasa mentalmente la clase. Y antes de eso, fíjate si puedes contestar:

1. ¿Por qué un actor que corrige en la dirección correcta puede generar oscilaciones?
2. ¿Qué distingue un ciclo límite de una oscilación excitada, y qué observarías si cesaran los choques?
3. ¿Por qué el retardo generacional simple no basta para producir ciclos demográficos preindustriales en la ecuación de Hutchinson?
4. Describe el efecto Slutzky-Yule a alguien que no sabe estadística, en cinco frases.
5. ¿Cuántos ciclos de 200 años contiene una serie de 650 años, y qué se sigue para el contraste?
6. En el ejemplo de los escribanos, ¿qué reforma eliminó la oscilación y por qué?

El informe de periodicidad se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Tratamiento de la serie | 20 % | Solo serie suavizada | Cruda y dos ventanas | Comparación con ruido filtrado |
| Conteo de evidencia | 15 % | Se invoca el número de años | Ciclos completos informados | Discute independencia entre ciclos |
| Hipótesis rivales | 25 % | Solo la endógena | Las cuatro ramas recorridas | Evidencia asignada a cada rama |
| Retardo candidato | 25 % | Nombrado sin magnitud | Magnitud de fuente independiente | Cálculo de suficiencia |
| Condición de refutación | 15 % | Ausente | Predicción refutable | Predicción sobre un eslabón intermedio con fuente |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un retardo es el tiempo entre que algo pasa y que su consecuencia actúa.
> - Con suficiente demora y suficiente reacción, el sistema se pasa y oscila.
> - Algunas oscilaciones se sostienen solas; otras solo duran mientras llegan golpes.
> - Suavizar una serie puede fabricar ciclos donde no los había.
> - Para hablar de periodicidad importa cuántos ciclos completos hay, no cuántos años.
>
> **Si te quedas con una sola idea:** cuando la respuesta llega tarde, corregir un problema puede crear el siguiente.
>
> 💡 **Tip:** Cada vez que un autor muestre un ciclo, busca la serie sin suavizar. Es la pregunta más barata y más útil de la clase.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Ezekiel, M. (1938). *The cobweb theorem*. The Quarterly Journal of Economics. — Síntesis clásica de los ciclos por retardo en mercados. Leer los diagramas y sus condiciones de convergencia.
- Kalecki, M. (1935). *A macrodynamic theory of business cycles*. Econometrica. — Ciclo económico a partir de la demora entre invertir y producir. Lectura selectiva.
- Sterman, J. D. (1989). *Modeling managerial behavior: Misperceptions of feedback in a dynamic decision making experiment*. Management Science. — Evidencia experimental sobre oscilaciones autogeneradas. Leer entero.
- Hutchinson, G. E. (1948). *Circular causal systems in ecology*. Annals of the New York Academy of Sciences. — Origen de la logística con retardo. Leer la parte sobre poblaciones.
- Strogatz, S. H. (2015). *Nonlinear Dynamics and Chaos*. Westview Press. — Marco general para bifurcaciones de Hopf y ciclos límite. Consultar los capítulos correspondientes.
- Mackey, M. C., Glass, L. (1977). *Oscillation and chaos in physiological control systems*. Science. — Ciclos y caos en una ecuación con retardo. Artículo breve.
- Yule, G. U. (1927). *On a method of investigating periodicities in disturbed series, with special reference to Wolfer's sunspot numbers*. Philosophical Transactions of the Royal Society of London. Series A. — Oscilaciones excitadas por perturbaciones. Leer la introducción y la analogía del péndulo.
- Slutzky, E. (1937). *The summation of random causes as the source of cyclic processes*. Econometrica. — Ciclos a partir de ruido sumado. Mirar primero las figuras.
- Frisch, R. (1933). *Propagation problems and impulse problems in dynamic economics*. En Economic Essays in Honour of Gustav Cassel. Allen & Unwin. — La distinción entre propagación e impulso. Lectura conceptual.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Argumento estructural-demográfico con retardos implícitos. Leer subrayando cada demora.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Versión cíclica y comparativa. Leer preguntando cuántos ciclos independientes aporta cada caso.
- Easterlin, R. A. (1980). *Birth and Fortune: The Impact of Numbers on Personal Welfare*. Basic Books. — Ciclo de cohortes por retardo generacional. Leer preguntando qué predice para América Latina.
- Cariola, C., Sunkel, O. (1982). *Un siglo de historia económica de Chile, 1830-1930*. Ediciones Cultura Hispánica. — Fases de la economía exportadora chilena. Leer con atención a qué es forzante externo.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C085 · Depredador-presa y modelos de población y Estado](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C087 · Señales de alerta temprana y puntos de inflexión →](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
