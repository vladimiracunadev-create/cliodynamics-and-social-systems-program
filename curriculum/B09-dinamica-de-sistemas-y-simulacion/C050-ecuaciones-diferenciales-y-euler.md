<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C049 · Dinámica de sistemas](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C051 · Sistemas acoplados y equilibrio →](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C050 · Ecuaciones diferenciales y Euler

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la integración numérica de ecuaciones diferenciales es matemática establecida, con cotas de error conocidas; lo que queda abierto en cada aplicación es si la ecuación integrada describe algo del mundo social.

![Una misma curva recorrida con el método de Euler: con dos trancos largos la aproximación se aleja de la curva y con diez cortos casi la pisa](../../assets/diagramas/clases/C050.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un problema que parece técnico y no lo es tanto: el computador no calcula el tiempo de corrido, avanza a saltos. Si los saltos son muy grandes, puede inventar oscilaciones o derrumbes que no están en el modelo. La clase enseña el método más simple para avanzar, el de Euler, y cómo saber cuándo creerle.
>
> **Piénsalo así.** Vas manejando por un camino con curvas y solo puedes mirar y corregir el volante cada diez segundos. Entre mirada y mirada te pasas de largo, corriges de más y terminas zigzagueando. El camino no zigzagueaba: fue tu manera de manejarlo.
>
> **Al terminar vas a poder** recibir el gráfico de una simulación y comprobar si lo llamativo viene del modelo o del tamaño del paso con que se calculó.
<!-- /intro -->

## 🏛️ Caso de apertura

Una estudiante presenta, en un seminario **ficticio**, un modelo de población limitada por recursos. La ecuación es la logística, la misma de [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md):

$$
\frac{dN}{dt}=rN\left(1-\frac{N}{K}\right),
$$

con $N$ en millones de habitantes, $t$ en décadas, una capacidad de carga $K=1$ millón y una tasa $r=2{,}8$ por década. Muestra un gráfico: la población crece, sobrepasa la capacidad de carga, se desploma, vuelve a subir, sobrepasa otra vez. Comenta que el resultado es notable, porque sin añadir ningún mecanismo de retraso ni ningún Estado el modelo genera ciclos de auge y crisis demográfica. Propone leer con él tres siglos de historia agraria.

Alguien en la sala le pregunta con qué paso integró. Responde que con paso uno, es decir, una década, porque sus datos son decenales. Le piden que lo repita con paso un décimo. El nuevo gráfico es una curva en forma de S que sube hasta un millón y se queda allí. No hay sobrepaso, no hay crisis, no hay ciclos.

La ecuación logística en tiempo continuo, con una sola variable, **no puede oscilar**. Su solución es monótona para cualquier condición inicial positiva. Lo que la estudiante había simulado era otra cosa: la recurrencia $N_{t+1}=N_t+rN_t(1-N_t)$, que es pariente del mapa logístico y que para ese valor de $r$ tiene, en efecto, conducta oscilatoria compleja. Robert May había mostrado décadas antes lo rica que puede ser la conducta de ecuaciones en diferencias de esta familia (May, 1976). El hallazgo era real como hecho matemático sobre la recurrencia y falso como hecho sobre la ecuación que ella había escrito en la diapositiva.

El caso tiene una segunda vuelta, que es la que lo hace interesante. Cuando se le objeta, la estudiante responde que quizá la versión discreta sea la correcta: si la reproducción depende de la cosecha anterior, el mundo tiene un retraso de una estación y la recurrencia lo captura. Es un argumento legítimo. Pero entonces el paso no es libre: tiene que ser el que dicta el mecanismo, una cosecha, y no el que dicta la periodicidad del censo. Con paso anual, la tasa por paso sería $0{,}28$ y la oscilación desaparecería de nuevo.

Anota las tres preguntas que salen de aquí, porque organizan la clase: ¿estoy resolviendo una ecuación diferencial o proponiendo una recurrencia?, ¿cómo sé que mi paso es suficientemente pequeño?, ¿qué rasgos del gráfico sobreviven cuando lo achico?

## 🎯 Propósito

La estudiante del seminario no mintió ni programó mal. Encontró ciclos porque avanzó de década en década, y los ciclos se fueron en cuanto alguien le pidió avanzar de año en año. Lo incómodo es que te puede pasar con el modelo de Puerto Ejemplo que construiste en [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md), donde también elegimos saltar por décadas sin preguntarnos si el salto era inocente.

De eso trata esta clase: del puente entre una ecuación, que dice cómo cambia algo en cada instante, y un programa, que solo sabe sumar en pasos finitos. El puente más simple se llama método de Euler. Se programa en cinco líneas y falla de maneras muy instructivas: acumula error, inventa oscilaciones que la ecuación no tiene, deja poblaciones en números negativos y puede explotar donde la solución verdadera se apaga mansamente. Verás cada una de esas fallas con una guarnición de mil soldados cuya respuesta exacta conocemos, así que no tendrás que creerle a nadie.

Lo que te llevas es un reflejo. Antes de interpretar una oscilación, un umbral o un colapso en un gráfico simulado, vas a acortar el paso y mirar si sigue ahí. Y vas a distinguir el caso en que el paso sí significa algo, porque hay una cosecha al año o una elección cada cuatro. Sin esa seguridad no tiene sentido buscar bifurcaciones ni calibrar nada.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Leer** una ecuación diferencial ordinaria de primer orden e identificar estado, tasa, parámetros, unidades y condición inicial.
2. **Derivar** el método de Euler explícito y ejecutarlo a mano durante varios pasos.
3. **Distinguir** error local de truncamiento, error global y error de redondeo, y predecir cómo escala cada uno con el paso.
4. **Estimar** empíricamente el orden de convergencia de un integrador reduciendo el paso a la mitad.
5. **Diagnosticar** inestabilidad numérica y calcular, para una ecuación lineal de prueba, el paso máximo admisible.
6. **Comparar** Euler con un método de Runge-Kutta de cuarto orden a igual costo computacional.
7. **Redactar** la sección de verificación numérica de un informe de modelación.

**Prerrequisitos:** crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)), funciones logísticas ([C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)) y dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)). Basta saber qué es una derivada como tasa de cambio instantánea; no se exige saber resolver ecuaciones diferenciales analíticamente.

## 🧩 Conceptos clave

**Ecuación diferencial ordinaria.** Es una regla que dice, para cada estado del sistema, con qué velocidad está cambiando en ese instante: $dx/dt=f(x,t)$. Con ella y un punto de partida $x(t_0)$ queda fijada una única trayectoria (siempre que $f$ sea regular, como lo son los modelos habituales). Piensa en una guarnición que pierde soldados en proporción a los que tiene: la regla es «cada instante, pierdo la mitad por año de lo que hay ahora». No es una ecuación diferencial, en cambio, decir «la producción de este año depende de la lluvia del año pasado»; eso es una ecuación en diferencias con retraso, otro tipo de objeto.

**Paso de integración.** Es la duración $h$ de cada salto con que el programa aproxima el tiempo continuo. Es una decisión de quien calcula, no una propiedad del mundo, y por eso el resultado que interpretes no debe cambiar si lo reduces. No lo confundas con el intervalo entre dos censos, que es la frecuencia con que alguien observó; mezclar ambas cosas es el error de la estudiante del caso de apertura.

**Error local de truncamiento.** Es lo que se desvía un solo paso del método respecto de la solución exacta, partiendo los dos del mismo punto. Se calcula comparando con el desarrollo de Taylor, y en Euler es proporcional a $h^2$. Se llama «de truncamiento» porque el método descarta los términos de orden superior de esa serie. No es la diferencia entre tu simulación y un censo histórico: esa brecha mezcla error del modelo, de los parámetros y de la medición, y nada de eso lo causa el integrador.

**Orden de convergencia.** Dice qué tan rápido mejora el resultado cuando achicas el paso: el error global en un horizonte fijo se comporta como $Ch^p$, y $p$ es el orden. Se mide en la práctica corriendo con $h$ y con $h/2$ y tomando $\log_2$ del cociente entre ambos errores; si el cociente es 2, el orden es 1; si es 16, el orden es 4. Que dos corridas «se vean parecidas» en pantalla no establece nada, porque la resolución de un gráfico puede esconder diferencias del diez por ciento.

**Estabilidad numérica.** Es la propiedad de que el método no agrande errores que la ecuación, por sí sola, iría apagando. Para la ecuación de prueba $dx/dt=-kx$ con $k>0$, Euler explícito es estable cuando $|1-hk|<1$, es decir, cuando $h<2/k$; pasado ese umbral, cada paso multiplica el error en lugar de reducirlo. Distínguela de la divergencia legítima: un sistema con un bucle reforzador que crece sin freno no es numéricamente inestable, porque la ecuación misma crece.

**Verificación.** Es la comprobación de que el programa resuelve bien las ecuaciones que escribiste (Oberkampf y Roy, 2010); no te dice si esas ecuaciones describen el mundo, que es la tarea de la validación. En la práctica significa comparar con soluciones conocidas, hacer estudios de convergencia y vigilar invariantes. Que la trayectoria simulada se parezca a la población de Chile no verifica nada sobre el integrador: lo único que puede decir es que quizá el modelo sea razonable.

## 📖 Desarrollo

### De la tasa a la trayectoria

Una ecuación diferencial da la pendiente y pide la curva. En algunos casos la curva puede escribirse: si $dx/dt=-kx$, entonces $x(t)=x_0e^{-kt}$; si la ecuación es la logística con la que Pierre-François Verhulst describió el crecimiento de una población limitada (Verhulst, 1838), la solución es la curva en S. Pero basta acoplar dos variables con un producto entre ellas para que, en general, no exista fórmula. Casi todos los modelos interesantes de este bloque se resuelven numéricamente.

La idea de Euler es literal. Si en $t_n$ el estado vale $x_n$ y la pendiente vale $f(x_n,t_n)$, se supone que la pendiente se mantiene constante durante un intervalo pequeño $h$ y se avanza en línea recta:

$$
x_{n+1}=x_n+h\,f(x_n,t_n).
$$

Fíjate en que es exactamente la ecuación de actualización de stocks de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md), con $f$ en el lugar de «entradas menos salidas». La diferencia es conceptual: allí el paso formaba parte de la descripción; aquí es un artificio que querríamos llevar a cero.

Cuidado también con la unidad. Si $x$ se mide en personas y $t$ en años, $f$ se mide en personas por año y $h$ en años. Cambiar la unidad de tiempo del modelo sin cambiar el valor de las tasas es un error frecuente y silencioso: una tasa de 0,02 por año es 0,2 por década en la ecuación diferencial, y en una recurrencia decenal sería $1{,}02^{10}-1\approx 0{,}219$.

### De dónde viene el error

Desarrollando la solución exacta en serie de Taylor alrededor de $t_n$:

$$
x(t_n+h)=x(t_n)+h\,x'(t_n)+\frac{h^2}{2}x''(t_n)+O(h^3).
$$

Euler conserva los dos primeros términos y descarta el resto. El error de un paso es, por tanto, aproximadamente $\tfrac{1}{2}h^2x''$. Depende de la segunda derivada, es decir, de la curvatura: donde la trayectoria es casi recta, Euler es excelente; donde dobla con fuerza, es malo.

Para cubrir un horizonte fijo $T$ hacen falta $T/h$ pasos. Si cada uno aporta un error del orden de $h^2$, la suma es del orden de $h$. Por eso Euler es un método **de primer orden**: dividir el paso por diez divide el error global aproximadamente por diez y multiplica el trabajo por diez. Ernst Hairer, Syvert Nørsett y Gerhard Wanner dan el tratamiento riguroso, incluidas las condiciones bajo las cuales los errores de los pasos no se amplifican de manera descontrolada (Hairer et al., 1993).

Hay un segundo error que tira en sentido contrario. Los computadores representan los números reales con precisión finita, y cada operación redondea. David Goldberg escribió la exposición clásica de ese problema (Goldberg, 1991). Con pasos absurdamente pequeños se hacen miles de millones de sumas, y el redondeo acumulado puede superar al truncamiento. En los modelos de esta clase, con aritmética de doble precisión y horizontes de siglos, ese régimen queda lejos; conviene saber que existe para no creer que achicar el paso mejora las cosas indefinidamente.

### Estabilidad: cuando el método inventa conducta

El error de truncamiento hace que la curva esté un poco corrida. La inestabilidad hace algo peor: cambia la conducta cualitativa. Considera la ecuación de prueba $dx/dt=-kx$. La solución decae suavemente a cero para cualquier $k>0$. Euler da

$$
x_{n+1}=(1-hk)\,x_n,
$$

de modo que tras $n$ pasos $x_n=(1-hk)^nx_0$. El factor $1-hk$ decide todo:

- Si $0<hk<1$, el factor está entre 0 y 1: decaimiento monótono, como la solución.
- Si $hk=1$, el factor es 0: la variable salta a cero en un paso.
- Si $1<hk<2$, el factor está entre −1 y 0: la variable **cambia de signo en cada paso** mientras se amortigua. Si era una población, ahora es negativa en pasos alternos.
- Si $hk=2$, el factor es −1: oscilación perpetua de amplitud constante.
- Si $hk>2$, el factor es menor que −1: oscilación creciente, explosión.

Un modelador que viera el cuarto o el tercer régimen sin conocer esta tabla podría escribir un párrafo sobre ciclos endógenos. La regla práctica es que el paso debe ser pequeño frente al **tiempo característico más corto** del sistema, que para este caso es $1/k$. En un modelo con varias variables, manda la más rápida, aunque sea la que menos te interesa. Cuando las escalas difieren mucho —precios que se ajustan en semanas y población que se ajusta en generaciones— el sistema se llama **rígido** (*stiff*), y los métodos explícitos exigen pasos diminutos por razones de estabilidad, no de precisión. Germund Dahlquist sentó buena parte de la teoría de qué métodos toleran esa situación (Dahlquist, 1963); en la práctica, la respuesta son métodos implícitos, que Randall LeVeque presenta de manera accesible (LeVeque, 2007).

El árbol de decisión siguiente resume qué hacer ante un rasgo llamativo en una trayectoria simulada.

```mermaid
flowchart TD
    A[Rasgo llamativo en la trayectoria] --> B{"¿El modelo es continuo?"}
    B -->|No, es una recurrencia| C{"¿El paso lo fija el mecanismo?"}
    C -->|Sí| D[Documentar el mecanismo que fija el paso]
    C -->|No| E[Reformular como ecuación diferencial]
    B -->|Sí| F[Reducir el paso a la mitad]
    E --> F
    F --> G{"¿El rasgo persiste?"}
    G -->|Desaparece| H["Artefacto numérico: no interpretar"]
    G -->|Cambia de tamaño| I[Seguir reduciendo hasta converger]
    I --> F
    G -->|Se mantiene| J[Comprobar con un método de otro orden]
    J --> K{"¿Coinciden?"}
    K -->|No| H
    K -->|Sí| L["Rasgo de la ecuación: ahora discutir el modelo"]
```

Mira dónde termina la rama buena: en la posibilidad de *empezar* a discutir el modelo. La verificación numérica no aporta ninguna evidencia sobre el pasado.

### Métodos mejores, y cuánto mejores

Si la pendiente cambia dentro del paso, parece razonable mirarla más de una vez. El método de Heun calcula la pendiente al comienzo, avanza de prueba, calcula la pendiente al final y promedia; es de segundo orden. El Runge-Kutta clásico evalúa la pendiente cuatro veces —al comienzo, dos veces en el medio y al final— y combina los resultados con pesos $1/6$, $2/6$, $2/6$, $1/6$; es de cuarto orden. John Butcher desarrolló la teoría general de esta familia y la expone en su manual (Butcher, 2008).

Cuarto orden significa que dividir el paso por dos divide el error por unas dieciséis veces. La comparación justa no es a igual paso sino a igual número de evaluaciones de $f$, porque ese es el costo. Aun así, para problemas suaves y no rígidos, Runge-Kutta de cuarto orden suele ganar por varios órdenes de magnitud. La práctica profesional va más allá y usa métodos con **paso adaptativo**, que estiman el error en cada paso y ajustan $h$ sobre la marcha; *Numerical Recipes* es la puerta de entrada tradicional (Press et al., 2007).

¿Por qué aprender Euler, entonces? Por tres razones. Porque es transparente y permite ver de dónde viene cada error. Porque muchos modelos cliodinámicos publicados y muchísimos modelos de estudiantes están integrados con Euler o con algo equivalente, a veces sin saberlo, y hay que poder auditarlos. Y porque como implementación independiente sirve de control: si un integrador sofisticado y un Euler con paso muy pequeño coinciden, es poco probable que ambos tengan el mismo error de programación.

### Discontinuidades, umbrales y condicionales

Los modelos históricos están llenos de frases como «cuando el tesoro se agota, el ejército se disuelve». Traducidas a un `if`, introducen una discontinuidad en $f$, y las garantías de orden de convergencia se apoyan en que $f$ sea suave. Con una discontinuidad, un método de cuarto orden puede comportarse como uno de primero, y la fecha del evento queda determinada con una imprecisión del orden del paso.

Hay tres respuestas razonables. La primera es suavizar el umbral con una función continua y comprobar que la conclusión no depende del grado de suavizado. La segunda es detectar el instante del cruce por bisección, detener la integración allí y reiniciarla con la nueva ecuación. La tercera es reconocer que el evento es discreto por naturaleza y modelarlo como tal, separando la dinámica continua entre eventos de las reglas que actúan en ellos. Lo que no es razonable es informar que «la crisis ocurre en el año 214» cuando el paso es de diez años.

### Positividad e invariantes

Muchas cantidades sociales no pueden ser negativas, y algunas deben sumar uno: proporciones de población en distintos estatus, cuotas del presupuesto. Euler no respeta automáticamente ninguna de esas restricciones de dominio. La tentación es escribir `x = max(0, x)` y seguir. Esa línea convierte un síntoma en silencio: el paso era demasiado grande o la ecuación permitía una salida que no depende del stock, y ahora no lo sabrás.

La práctica recomendable es dejar que el programa **falle ruidosamente** ante un estado imposible, con una aserción, y decidir después. Si el problema es el paso, se reduce. Si el problema es la ecuación, se corrige. Si la variable se mueve en órdenes de magnitud y es estrictamente positiva, a menudo conviene integrar su logaritmo: si $y=\ln x$, entonces $dy/dt=f(x,t)/x$ y $x=e^y$ es positivo por construcción.

### Qué escribir en el informe

La verificación que no se informa no existe para el lector. Una sección mínima, de un párrafo y una tabla, debe contener: el método y su orden; el paso usado y el tiempo característico más corto del sistema; el resultado de interés calculado con $h$, $h/2$ y $h/4$; la comparación con un segundo método; y los invariantes comprobados. Naomi Oreskes, Kristin Shrader-Frechette y Kenneth Belitz advirtieron, en un artículo muy citado sobre modelos de las ciencias de la Tierra, que incluso la verificación y la validación cuidadosas no establecen la verdad de un modelo de un sistema abierto (Oreskes et al., 1994). La advertencia se aplica con más fuerza aún a una sociedad.

## 🧮 Ejemplo trabajado

![Barras con los soldados que quedan a los cuatro años según el paso de Euler: 0, 62,50, 100,11, 118,07 y 126,79, frente a la respuesta exacta de 135,34](../../assets/diagramas/clases/C050-ejemplo.svg)

Tomemos el caso más simple posible, con datos **ficticios**. Una guarnición fronteriza tiene 1.000 soldados en el año 0 y, sin reclutamiento, pierde efectivos por deserción, enfermedad y retiro a una tasa instantánea $k=0{,}5$ por año:

$$
\frac{dx}{dt}=-0{,}5\,x,\qquad x(0)=1000.
$$

Queremos la dotación a los 4 años. Elegimos esta ecuación porque conocemos la respuesta exacta y podemos medir el error.

**Paso 1. Solución exacta.** $x(4)=1000\,e^{-2}\approx 135{,}34$ soldados.

**Paso 2. Euler con $h=2$ años.** El factor por paso es $1-hk=1-1=0$. Tras el primer paso la guarnición tiene 0 soldados y tras el segundo, 0. El método afirma que la guarnición desapareció en dos años. Error: 135,34.

**Paso 3. Euler con $h=1$ año.** El factor es $0{,}5$ y hay cuatro pasos: 1.000, 500, 250, 125, 62,5. Estimación: 62,5 soldados. Error: 72,84.

**Paso 4. Seguir reduciendo.** Con $h=0{,}5$ el factor es $0{,}75$ y hay ocho pasos: $1000\cdot 0{,}75^8\approx 100{,}11$. Con $h=0{,}25$ el factor es $0{,}875$ y hay dieciséis: $1000\cdot 0{,}875^{16}\approx 118{,}07$. Con $h=0{,}125$: $1000\cdot 0{,}9375^{32}\approx 126{,}79$.

**Paso 5. Tabular errores y cocientes.**

| $h$ (años) | $x(4)$ estimado | Error absoluto | Cociente con la fila anterior |
|---|---|---|---|
| 2 | 0,00 | 135,34 | — |
| 1 | 62,50 | 72,84 | 1,86 |
| 0,5 | 100,11 | 35,23 | 2,07 |
| 0,25 | 118,07 | 17,27 | 2,04 |
| 0,125 | 126,79 | 8,55 | 2,02 |

El cociente se acerca a 2: cada vez que el paso se divide por dos, el error se divide por dos. El orden estimado es $p=\log_2(2{,}02)\approx 1{,}01$. Es la firma de un método de primer orden.

**Paso 6. Extrapolar.** Si el error es proporcional a $h$, dos estimaciones permiten cancelarlo. La combinación $2x_{h/2}-x_h$ con las dos últimas filas da $2\cdot 126{,}79-118{,}07=135{,}51$, a 0,17 soldados del valor exacto. Este truco, la extrapolación de Richardson, muestra que un estudio de convergencia produce de paso una estimación mucho mejor.

**Paso 7. Buscar el límite de estabilidad.** Aquí $2/k=4$ años. Con $h=5$ el factor sería $1-2{,}5=-1{,}5$: tras un paso, −1.500 soldados; tras dos, 2.250; tras tres, −3.375. Una guarnición que en la ecuación se extingue suavemente, en la simulación alterna entre ejércitos negativos y ejércitos cada vez mayores.

**Paso 8. Redactar la frase.** «La dotación simulada a los cuatro años es de 135 soldados. Con Euler explícito, un paso de 0,125 años subestima ese valor en un 6 %; el orden observado es 1. Ninguna conclusión del informe depende de diferencias menores que ese error.» Ten presente que un 6 % con un paso de mes y medio puede ser inaceptable si la pregunta era si la guarnición superaba los 130 efectivos.

## 💻 Práctica en código

El laboratorio hace tres cosas: mide el orden de Euler y de Runge-Kutta sobre la logística, compara ambos a igual costo y reproduce el «colapso» del caso de apertura. Parámetros **sintéticos**, solo biblioteca estándar.

```python
import math

def euler(f, x, h, pasos):
    serie = [x]
    for _ in range(pasos):
        x = x + h * f(x)
        serie.append(x)
    return serie

def rk4(f, x, h, pasos):
    serie = [x]
    for _ in range(pasos):
        k1 = f(x)
        k2 = f(x + h * k1 / 2)
        k3 = f(x + h * k2 / 2)
        k4 = f(x + h * k3)
        x = x + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        serie.append(x)
    return serie

def logistica(r, K=1.0):
    return lambda n: r * n * (1 - n / K)

def exacta(t, n0, r, K=1.0):
    return K / (1 + (K / n0 - 1) * math.exp(-r * t))

r, n0, T = 0.8, 0.05, 6.0
valor = exacta(T, n0, r)
for nombre, metodo in (("Euler", euler), ("RK4", rk4)):
    print(f"\n{nombre}: h, error en T, orden observado")
    previo = None
    for pasos in (12, 24, 48, 96, 192):
        err = abs(metodo(logistica(r), n0, T / pasos, pasos)[-1] - valor)
        orden = "" if previo is None else f"{math.log2(previo / err):5.2f}"
        print(f"  {T/pasos:7.4f}  {err:10.3e}  {orden}")
        previo = err

print("\nMismo costo, 96 evaluaciones de f:")
e = abs(euler(logistica(r), n0, T / 96, 96)[-1] - valor)
k = abs(rk4(logistica(r), n0, T / 24, 24)[-1] - valor)
print(f"  Euler, 96 pasos: {e:.3e}   RK4, 24 pasos: {k:.3e}")

print("\nEl colapso del seminario (r = 2,8 por decada):")
for h in (1.0, 0.5, 0.1):
    pasos = int(round(40 / h))
    s = euler(logistica(2.8), 0.05, h, pasos)
    caidas = sum(1 for a, b in zip(s, s[1:]) if b < a - 1e-6)
    print(f"  h={h:4.1f}  maximo={max(s):6.3f}  pasos con caida={caidas}")
```

Las dos primeras tablas muestran el orden observado: valores cercanos a 1 para Euler y cercanos a 4 para Runge-Kutta, con desviaciones en los pasos gruesos porque la fórmula del orden es asintótica. La línea de igual costo responde a la objeción de que Runge-Kutta «hace más trabajo por paso»: con el mismo número de evaluaciones de la función, su error es mucho menor. El último bloque es el caso de apertura: con paso de una década hay máximos por encima de la capacidad de carga y numerosas caídas; con paso de un décimo, el máximo no pasa de uno y no hay ninguna caída.

Tres extensiones. Primera: integra el decaimiento de la guarnición con $h=3{,}9$ y con $h=4{,}1$ durante cien pasos y observa la frontera de estabilidad. Segunda: añade a la logística una cosecha constante que se apague cuando $N<0{,}3$ mediante un `if`, mide otra vez el orden de Runge-Kutta y comprueba qué le hace la discontinuidad. Tercera: toma la función `simular` de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md), córrela con `dt` igual a 1, 0,5, 0,25 y 0,125 y decide cuál es el mayor paso con el que informarías la fecha del primer máximo demográfico.

## ⚖️ Qué sostiene la evidencia y qué no

Lo que está fuera de discusión son los resultados matemáticos: Euler explícito es de primer orden en problemas suaves, el Runge-Kutta clásico es de cuarto, y la condición $h<2/k$ para la ecuación lineal de prueba es exacta. Son teoremas, y el código de la clase los reproduce. Con la misma firmeza se sostiene que los artefactos numéricos pueden fabricar conductas cualitativas —oscilaciones, sobrepasos, divergencias— que la ecuación no tiene; el caso de apertura lo demuestra construyéndolo.

Más débil es la recomendación de informar estudios de convergencia como estándar en la modelación social. El argumento es sólido y en ingeniería y física computacional ya es norma, pero nadie ha medido qué fracción de las conclusiones publicadas en modelación histórica cambiaría si se aplicara. Afirmar que muchas lo harían sería adelantarse a lo que se sabe.

Se discute, y sin respuesta general, si los procesos sociales se describen mejor en tiempo continuo o discreto. Una posición dice que los procesos agrarios, fiscales y políticos tienen calendarios propios (la cosecha, el presupuesto, la elección) y que la recurrencia es su descripción natural. La otra responde que esos calendarios no coinciden entre sí y que, al agregar, se difuminan hasta justificar el tiempo continuo. Conviene decidirlo caso por caso, argumentándolo, y comprobar si la conclusión sobrevive a las dos formulaciones.

Lo que esta evidencia no autoriza es creer que un modelo bien integrado es un modelo correcto: un Runge-Kutta impecable sobre una ecuación equivocada produce errores con ocho decimales. Tampoco muestra que las trayectorias suaves sean más realistas que las bruscas, ni que la historia sea continua.

## 🌎 Desde Chile y América Latina

Las series históricas latinoamericanas plantean el problema del paso de una manera particular, porque sus calendarios de observación son irregulares. La población chilena se conoce por censos levantados en los siglos XIX y XX con periodicidad aproximadamente decenal pero imperfecta, con años desplazados, cobertura variable y territorios que cambian; la compilación de Díaz, Lüders y Wagner ofrece series anuales que en varios casos son reconstrucciones o interpolaciones entre puntos observados, y lo documenta (Díaz et al., 2016). De esa situación salen tres reglas prácticas.

La primera: **el paso de integración no lo decide el censo**. Se integra con un paso fino, decidido por el estudio de convergencia, y se compara con los datos solo en los años en que hay dato. Interpolar primero la serie censal a frecuencia anual y ajustar después el modelo a la serie interpolada hace que el modelo aprenda la regla de interpolación.

La segunda: **los choques tienen fecha y duración propias**. El terremoto de Valdivia de mayo de 1960 actúa en minutos sobre el stock de viviendas y en años sobre la reconstrucción. Si el modelo tiene paso anual y el choque entra como un flujo repartido en el año, se está afirmando algo sobre su forma. Cuando un evento es mucho más corto que el paso, debe entrar como un salto en el estado entre dos tramos de integración.

La tercera: **la inflación convierte problemas suaves en rígidos**. Un modelo fiscal chileno de comienzos de los años setenta o argentino de fines de los ochenta contiene variables nominales que pueden multiplicarse por varios factores en un año junto a stocks reales que se mueven despacio. Con paso anual y Euler explícito, la variable rápida puede desestabilizar el cálculo entero. Las salidas son trabajar en términos reales, integrar logaritmos o usar un método implícito; la que nunca es aceptable es interpretar la explosión numérica como hiperinflación.

Hay además un punto de formación. Buena parte de la capacidad de auditar modelos en la región no depende de infraestructura: todo lo de esta clase corre en un computador modesto, con la biblioteca estándar de Python, en menos de un segundo. Un seminario de historia económica en una universidad regional puede exigir estudios de convergencia a los modelos que discute, incluidos los que vienen publicados desde fuera.

## 🛠️ Taller y ejercicios

**Taller: audita tu propio modelo.** Abre el modelo de dos stocks que hiciste en el taller de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) (o usa el código de Puerto Ejemplo) y, sin tocar las ecuaciones, somételo a examen. Estima su tiempo característico más corto, calcula una magnitud que te interese con cuatro pasos cada vez partidos por dos, obtén el orden observado y compara con Runge-Kutta. Marca las líneas del código que recortan valores o meten discontinuidades. Termina con una página donde cada afirmación cualitativa que habías hecho sobre el modelo reciba una etiqueta: sobrevive, depende del paso o no se pudo determinar. Si lo haces con otras personas, audita el modelo de otro y deja que auditen el tuyo.

**Ejercicio 1 (básico).** Para $dx/dt=0{,}1x$ con $x(0)=200$, haz tres pasos de Euler con $h=1$ y compara con la solución exacta en $t=3$.

<details>
<summary>Solución</summary>

El factor por paso es $1+0{,}1=1{,}1$, de modo que la secuencia es 200, 220, 242, 266,2. La solución exacta es $200e^{0{,}3}\approx 269{,}97$. Euler subestima en unos 3,77, algo más del 1,4 %. Subestima porque la solución es convexa: la pendiente aumenta dentro de cada paso y Euler usa la del comienzo.

</details>

**Ejercicio 2 (básico-intermedio).** Una variable de precios se ajusta hacia su equilibrio según $dp/dt=-6(p-p^*)$, con $t$ en años. ¿Cuál es el mayor paso con el que Euler es estable? ¿Y el mayor con el que no oscila?

<details>
<summary>Solución</summary>

Escribiendo $x=p-p^*$ se obtiene la ecuación de prueba con $k=6$ por año. La estabilidad exige $h<2/6\approx 0{,}333$ años, unos cuatro meses. Para que el factor $1-6h$ no sea negativo, es decir, para que no haya cambios de signo espurios, hace falta $h\le 1/6$, dos meses. Con paso anual, habitual porque los datos son anuales, el factor sería −5 y la simulación explotaría.

</details>

**Ejercicio 3 (intermedio).** Un estudiante informa que el máximo de reservas de su modelo vale 812, 861 y 887 con pasos de 1, 0,5 y 0,25. Estima el orden de convergencia sin conocer la solución exacta y propone un valor límite.

<details>
<summary>Solución</summary>

Si el error es $Ch^p$, las diferencias sucesivas se reducen por un factor $2^p$. Las diferencias son 49 y 26, con cociente 1,88, de modo que $p\approx 0{,}91$, compatible con primer orden. Suponiendo orden 1, la extrapolación de Richardson con los dos pasos más finos da $2\cdot 887-861=913$. El valor informable es alrededor de 910, y conviene correr un cuarto paso para comprobar que la diferencia siguiente es de unos 13.

</details>

**Ejercicio 4 (intermedio-avanzado).** Reescribe la ecuación logística en términos de $y=\ln N$ y explica qué ventaja y qué límite tiene integrar en esa variable.

<details>
<summary>Solución</summary>

Como $dy/dt=(1/N)\,dN/dt$, se obtiene $dy/dt=r(1-e^y/K)$. La ventaja es que $N=e^y$ es positivo para cualquier paso, de modo que no pueden aparecer poblaciones negativas. El límite es que la positividad no garantiza exactitud ni estabilidad: con un paso grande la solución en $y$ todavía puede sobrepasar $\ln K$ y oscilar. Además, el método no puede representar una extinción exacta, porque $N=0$ corresponde a $y=-\infty$.

</details>

**Ejercicio 5 (avanzado).** Un artículo ficticio sostiene que un Estado «colapsa en 37 años» según un modelo integrado con Euler, paso de cinco años, y con la regla «si las reservas son negativas, el Estado colapsa». Escribe tres objeciones numéricas y el análisis que pedirías para cada una.

<details>
<summary>Solución</summary>

Primera: con paso de cinco años, el tiempo 37 no está en la malla, así que la fecha proviene de interpolar o de otro procedimiento no descrito; se pide la definición exacta. Segunda: la regla introduce un evento discontinuo cuya fecha tiene una imprecisión del orden del paso; se pide localizar el cruce por bisección o reducir $h$ hasta que la fecha se estabilice. Tercera: con Euler, unas reservas negativas pueden ser un artefacto si algún flujo de salida es grande respecto del stock dividido por $h$; se pide repetir con $h$ igual a 2,5, 1,25 y 0,625 y con Runge-Kutta. Si el cruce desaparece al refinar, no hay colapso que fechar.

</details>

## ⚠️ Errores frecuentes

**Usar como paso la frecuencia de los datos.** Es el error del caso de apertura. La frecuencia con que alguien contó personas no contiene información sobre qué paso hace estable a un integrador.

**Comprobar solo que el programa corre.** Un integrador inestable corre perfectamente y devuelve números. La ausencia de mensajes de error no es evidencia de nada.

**Recortar estados imposibles sin avisar.** Un `max(0, x)` puede ocultar durante meses un paso demasiado grande o una ecuación mal escrita. Usa aserciones durante el desarrollo y documenta cualquier cota que sobreviva en la versión final.

**Convertir tasas entre unidades de tiempo con la regla equivocada.** En una ecuación diferencial, una tasa anual se multiplica por diez para expresarla por década; en una recurrencia, se compone. Mezclar ambas reglas altera la dinámica sin dejar rastro visible en el código.

**Informar más precisión de la que hay.** Escribir que la población máxima fue de 1,284 millones cuando el estudio de convergencia solo estabiliza la primera cifra decimal es afirmar algo falso sobre el propio cálculo.

**Creer que verificar es validar.** La tabla de convergencia certifica la aritmética. La discusión sobre si el mecanismo existió empieza después, con fuentes, y no se abrevia con un método de orden superior.

## ✅ Autoevaluación y rúbrica

Haz de esa persona del público que levantó la mano en el seminario. Estas son las preguntas que tendrías que poder hacer, y también contestar:

1. ¿Por qué el error local de Euler es de orden $h^2$ y el global de orden $h$?
2. ¿Qué verías en la trayectoria de $dx/dt=-kx$ con $hk=1{,}5$, y qué interpretación errónea podría sugerir?
3. ¿Cómo estimarías el orden de convergencia de un integrador si no conoces la solución exacta?
4. ¿En qué circunstancias es legítimo que el paso tenga un valor fijo con significado sustantivo?
5. ¿Qué le ocurre a un método de cuarto orden cuando la función contiene un `if`?
6. Escribe en cuatro líneas la sección de verificación numérica que acompañaría a un modelo fiscal de dos variables.

El informe de auditoría del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Estudio de convergencia | 30 % | Una sola corrida | Cuatro pasos tabulados | Orden estimado y extrapolación |
| Diagnóstico de estabilidad | 20 % | No se aborda | Tiempo característico identificado | Frontera de estabilidad comprobada con código |
| Comparación entre métodos | 15 % | Ausente | Euler contra Runge-Kutta | Comparación a igual costo |
| Tratamiento de discontinuidades | 15 % | No se detectan | Se listan | Se mide su efecto sobre las fechas informadas |
| Veredicto sobre afirmaciones | 20 % | Juicio global | Cada afirmación etiquetada | Propone la redacción corregida |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una ecuación diferencial dice a qué velocidad cambia algo en cada momento.
> - Euler la resuelve avanzando en pasos pequeños.
> - Un paso demasiado grande puede inventar ciclos o dar poblaciones negativas.
> - La prueba básica es achicar el paso y ver si el resultado se mantiene.
> - Que el cálculo esté bien hecho no prueba que el modelo sea cierto.
>
> **Si te quedas con una sola idea:** si el resultado cambia cuando achicas el paso, todavía no es un resultado.
>
> 💡 **Tip:** No necesitas dominar el cálculo para seguir la clase. Haz a mano dos o tres pasos de Euler y el resto se vuelve mucho más claro.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Hairer, E., Nørsett, S. P., Wanner, G. (1993). *Solving Ordinary Differential Equations I: Nonstiff Problems*. Springer. — Tratado de referencia. Consultar la parte sobre métodos de Runge-Kutta y convergencia cuando se necesite el argumento riguroso.
- Butcher, J. C. (2008). *Numerical Methods for Ordinary Differential Equations*. Wiley. — Manual de la teoría de orden. Leer el capítulo introductorio sobre Euler antes que el resto.
- LeVeque, R. J. (2007). *Finite Difference Methods for Ordinary and Partial Differential Equations*. SIAM. — Exposición clara de estabilidad y rigidez. Útil si tu modelo mezcla variables rápidas y lentas.
- Press, W. H., Teukolsky, S. A., Vetterling, W. T., Flannery, B. P. (2007). *Numerical Recipes: The Art of Scientific Computing*. Cambridge University Press. — Puerta de entrada práctica a métodos con paso adaptativo. Leer preguntando cómo se estima el error sin conocer la solución.
- Dahlquist, G. G. (1963). *A special stability problem for linear multistep methods*. BIT. — Artículo clásico sobre estabilidad para problemas rígidos. Lectura avanzada y opcional.
- Goldberg, D. (1991). *What every computer scientist should know about floating-point arithmetic*. ACM Computing Surveys. — Por qué el redondeo existe y cuándo importa. Leer la primera parte.
- Oberkampf, W. L., Roy, C. J. (2010). *Verification and Validation in Scientific Computing*. Cambridge University Press. — Fija la distinción entre verificación y validación. Leer los capítulos conceptuales iniciales.
- Oreskes, N., Shrader-Frechette, K., Belitz, K. (1994). *Verification, validation, and confirmation of numerical models in the earth sciences*. Science. — Ensayo breve sobre los límites epistemológicos de ambas operaciones. Leer entero.
- May, R. M. (1976). *Simple mathematical models with very complicated dynamics*. Nature. — Muestra lo que puede hacer una ecuación en diferencias de una variable. Leer con el caso de apertura al lado.
- Verhulst, P.-F. (1838). *Notice sur la loi que la population suit dans son accroissement*. Correspondance mathématique et physique. — Formulación original de la logística. Interesante leer qué datos tenía el autor.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Series largas chilenas. Revisar en la documentación qué puntos están observados y cuáles reconstruidos.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C049 · Dinámica de sistemas](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C051 · Sistemas acoplados y equilibrio →](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
