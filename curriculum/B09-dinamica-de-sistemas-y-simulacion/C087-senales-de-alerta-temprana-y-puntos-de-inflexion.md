<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C086 · Retardos, oscilaciones y ciclos endógenos](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C055 · Modelos basados en agentes →](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C087 · Señales de alerta temprana y puntos de inflexión

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — el enlentecimiento crítico antes de ciertas bifurcaciones está demostrado y observado experimentalmente; su utilidad como alarma fiable en series reales es discutida, y su validez para crisis políticas e históricas no está establecida.

![Tres valles cada vez más planos con una pelota dentro: cuanto más cerca está el sistema del umbral, más tarda en volver a su sitio tras el mismo empujón](../../assets/diagramas/clases/C087.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una promesa atractiva: que antes de un colapso los datos darían avisos, como recuperarse cada vez más lento de golpes pequeños. La clase explica por qué eso puede pasar, cómo se calcula y por qué muchas veces falla.
>
> **Piénsalo así.** Un trompo que está por caerse empieza a tambalear y le cuesta cada vez más enderezarse si lo rozas. Eso avisa. Pero si le pegas una patada, se cae sin haber tambaleado nunca. Hay caídas que dan aviso y caídas que no.
>
> **Al terminar vas a poder** evaluar si una supuesta señal de alerta temprana pasó las pruebas que se le deben exigir a una alarma, incluidas sus falsas alarmas.
<!-- /intro -->

## 🏛️ Caso de apertura

Una consultora **ficticia** ofrece a un ministerio un sistema de alerta de estallidos urbanos. La presentación es impecable. Tomaron doce ciudades que tuvieron disturbios graves en las últimas décadas, calcularon la autocorrelación de la conflictividad semanal en los dos años previos a cada episodio y encontraron que **en diez de los doce casos la autocorrelación había subido**. Citan la literatura sobre enlentecimiento crítico. Proponen monitorear cien ciudades y avisar cuando el indicador suba.

El funcionario a cargo te pide una opinión en una página. ¿Qué preguntas?

La primera debería ser: **¿en cuántos períodos de dos años sin disturbios también subió la autocorrelación?** La consultora no lo calculó, porque solo miró las vísperas de episodios conocidos. Cuando se le pide, resulta que el indicador sube en el 30 % de los períodos tranquilos. Ya no suena igual, pero todavía parece útil: 83 % de aciertos contra 30 % de falsas alarmas.

La segunda pregunta: **¿con qué frecuencia hay disturbios graves?** Supón que, en un bienio cualquiera, los sufre el 4 % de las ciudades. Entonces, de cien ciudades monitoreadas, cuatro tendrán un episodio y el indicador avisará en algo más de tres. Las otras noventa y seis estarán tranquilas y el indicador avisará en unas veintinueve. El ministerio recibirá alrededor de treinta y dos alarmas, **de las cuales unas tres serán verdaderas**. Nueve de cada diez veces que suene, no pasará nada.

La tercera pregunta es la menos técnica: **¿qué hará el ministerio cuando suene?** Si la respuesta es reforzar la presencia policial en treinta ciudades, el sistema producirá treinta intervenciones coercitivas, casi todas sobre poblaciones que no iban a estallar, y algunas capaces de provocar lo que pretendían evitar. Si la respuesta es adelantar la apertura de mesas de diálogo, el costo de una falsa alarma es otro.

El caso contiene la clase entera: un mecanismo real, una evidencia seleccionada por el resultado, una tasa base ignorada y una decisión cuyo valor depende de errores que nadie había contado.

## 🎯 Propósito

La página que te pide el funcionario es más difícil de escribir de lo que parece, porque la consultora no está vendiendo humo. El enlentecimiento crítico existe: cerca de ciertos umbrales un sistema tarda más en recuperarse de golpes pequeños, y eso hace subir la autocorrelación y la varianza de su serie. Está medido en lagos, en modelos de clima, en experimentos. La tentación de tener un sismógrafo para estallidos sociales es completamente comprensible.

Esta última clase del bloque te da con qué contestar. Vas a ver por qué la señal debería aparecer cuando el mecanismo es el adecuado, a calcularla en ventanas móviles y después a romperla: crisis que llegan sin aviso, avisos que fabrica un periódico al contratar más corresponsales, indicadores que parecen infalibles porque solo se miraron en vísperas de lo que ya se sabía que ocurrió. Con cuatro números y una tabla de mil ciudades vas a poder explicarle a alguien sin formación estadística por qué acertar el 83 % de las veces es compatible con equivocarse en nueve de cada diez alarmas.

Y queda la pregunta que ningún indicador contesta por ti: qué se hace cuando suena. La misma alarma puede ser útil si abre una mesa de diálogo y dañina si despliega policías. Después de construir, romper y calibrar un modelo de ciclo secular, terminas el bloque decidiendo para qué estarías dispuesto a usarlo.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Derivar** por qué la proximidad a una bifurcación silla-nodo eleva la autocorrelación y la varianza de las fluctuaciones.
2. **Calcular** varianza y autocorrelación de primer retraso en ventana móvil, con eliminación previa de tendencia.
3. **Evaluar** la tendencia de un indicador con la tau de Kendall y con un modelo nulo simulado.
4. **Distinguir** transiciones por bifurcación, por ruido y por choque, y predecir cuáles pueden avisar.
5. **Construir** curvas de aciertos frente a falsas alarmas para un indicador.
6. **Calcular** el valor predictivo positivo de una alarma con la regla de Bayes y una tasa base.
7. **Detectar** la falacia del fiscal en estudios retrospectivos de alerta temprana.

**Prerrequisitos:** equilibrios y estabilidad ([C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md)), bifurcaciones ([C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md)), Monte Carlo ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)), probabilidad e inferencia ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)) y series temporales con validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)).

## 🧩 Conceptos clave

**Enlentecimiento crítico.** Es la pérdida de agilidad de un sistema para recuperarse de golpes pequeños a medida que se acerca a ciertas bifurcaciones. Piensa en una pelota en un valle que se va aplanando: cada empujón tarda más en corregirse. En términos del modelo, el autovalor dominante del equilibrio tiende a cero y el tiempo de retorno crece sin cota. Lo que cuenta es el cambio de velocidad, no la lentitud en sí: una institución que siempre respondió despacio no muestra enlentecimiento crítico.

**Ventana móvil.** Es un tramo de longitud fija que se desliza a lo largo de la serie y sobre el cual se recalcula un estadístico, como si miraras la serie por un marco que avanza. Para cada fecha $t$ se usan únicamente las observaciones entre $t-w+1$ y $t$: lo que ya se sabía. Una ventana centrada en $t$ usa también datos posteriores, de modo que sirve para describir el pasado pero no para evaluar una alarma en tiempo real.

**Indicador de alerta temprana.** Es un estadístico de la serie cuya subida o bajada se propone como aviso de una transición. Para merecer el nombre, debe estar definido por completo (sus parámetros de cálculo y su regla de disparo) antes de conocer el desenlace del caso al que se aplica. Un rasgo descubierto mirando la víspera de un colapso conocido es una hipótesis, no un indicador.

**Modelo nulo.** Es un proceso sin acercamiento a ninguna transición, con propiedades comparables a las de la serie, que sirve para saber cuán raro es el valor que mostró el indicador. Se simulan muchas series nulas de la misma longitud, se les aplica exactamente el mismo procedimiento y se ve con qué frecuencia el azar produce algo igual. Un valor p calculado como si las ventanas solapadas fueran independientes no es un modelo nulo válido, porque esas ventanas comparten casi todos sus datos.

**Tasa base.** Es la frecuencia con que ocurre el evento en la población de unidades y períodos a la que se aplicará la alarma, contando todas las unidades en riesgo, incluidas las que nunca lo tuvieron. Si de cien ciudades solo cuatro sufren disturbios en un bienio, la tasa base es el 4 %, y eso condiciona cuánto vale cualquier aviso. No es la proporción en una muestra armada con diez crisis y diez controles: ahí el 50 % lo puso el diseño.

**Falacia del fiscal en alerta temprana.** Es confundir dos probabilidades que se parecen y no son lo mismo: la de ver la señal sabiendo que hubo colapso, y la de que haya colapso sabiendo que se vio la señal. Se comete cuando la evidencia consiste en mostrar la señal antes de eventos seleccionados precisamente por haber ocurrido. Un estudio que aplica una regla fija a todas las unidades y publica la tabla completa de aciertos y errores no la comete.

## 📖 Desarrollo

### La teoría en media página

Considera un sistema de una variable cerca de un equilibrio estable, con autovalor $\lambda<0$, golpeado por perturbaciones aleatorias pequeñas. Observado a intervalos $\Delta t$, la desviación $z$ se comporta aproximadamente como un proceso autorregresivo:

$$
z_{t+1}=\phi z_t+\varepsilon_t,\qquad \phi=e^{\lambda\Delta t},
$$

con $\varepsilon_t$ de varianza $\sigma^2$. Para este proceso, la autocorrelación de primer retraso es $\phi$ y la varianza estacionaria es

$$
\mathrm{Var}(z)=\frac{\sigma^2}{1-\phi^2}.
$$

Ahora deja que un parámetro lento acerque el sistema a una bifurcación silla-nodo. Como se vio en [C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md), en el pliegue $\lambda\to 0$. Entonces $\phi\to 1$: **la autocorrelación sube hacia uno y la varianza crece sin cota**. Ese es todo el argumento. Christian Wissel había señalado el alargamiento del tiempo de retorno cerca de umbrales como propiedad general en ecología (Wissel, 1984), y Marten Scheffer y un grupo amplio de coautores sintetizaron en 2009 la propuesta de usar estos síntomas como señales de alerta en ecosistemas, clima, mercados y medicina (Scheffer et al., 2009). El propio Scheffer había desarrollado el marco, incluidas sus aplicaciones sociales, en un libro del mismo año (Scheffer, 2009).

Fíjate en los supuestos, porque cada uno es un modo de fallo: hay un equilibrio; el acercamiento es lento comparado con la dinámica; la transición ocurre por pérdida de estabilidad de ese equilibrio; el ruido es pequeño y de intensidad constante; y la variable observada se mueve en la dirección que se debilita.

### Cómo se calcula

El procedimiento habitual, descrito con detalle por Vasilis Dakos y colaboradores (Dakos et al., 2012), tiene cinco pasos. Primero, **eliminar la tendencia** de la serie, porque una tendencia eleva por sí sola la autocorrelación. Segundo, **elegir una ventana**: larga da estimaciones estables y pocas, corta da muchas y ruidosas. Tercero, **calcular** en cada ventana la varianza y la autocorrelación de los residuos. Cuarto, **resumir la tendencia** del indicador, habitualmente con la correlación de rangos de Kendall entre el indicador y el tiempo (Kendall, 1938), que vale 1 si el indicador sube siempre y −1 si baja siempre. Quinto, **contrastar** ese valor contra un modelo nulo, porque las ventanas solapadas hacen que valores altos de tau aparezcan por azar con mucha más frecuencia de lo que sugeriría la intuición.

Cada paso tiene grados de libertad: método de eliminación de tendencia, ancho de ventana, fecha de inicio, variable, frecuencia de muestreo. Con suficientes combinaciones probadas, casi cualquier serie exhibe en alguna de ellas una subida convincente antes de casi cualquier fecha.

### Tres maneras de caer

No todas las transiciones avisan. Conviene distinguir tres.

La transición **por bifurcación** es la del argumento: un parámetro lento destruye la estabilidad del equilibrio. Puede avisar.

La transición **por ruido** ocurre en un sistema con dos equilibrios cuando una secuencia de perturbaciones lo empuja fuera de su cuenca sin que ningún parámetro haya cambiado. No hay acercamiento, de modo que **no hay enlentecimiento previo**. Peter Ditlevsen y Sigfus Johnsen argumentaron, a propósito de cambios climáticos abruptos del último período glacial registrados en testigos de hielo, que esos eventos son compatibles con transiciones inducidas por ruido y que esperar señales antes de ellos puede ser ilusorio (Ditlevsen y Johnsen, 2010).

La transición **por choque** ocurre porque algo grande golpea desde fuera: una invasión, un terremoto, la muerte de un gobernante. El sistema podía estar perfectamente lejos de cualquier umbral un día antes.

```mermaid
flowchart TD
    A[Transición abrupta] --> B{"¿Se movió un parámetro lento hacia un umbral?"}
    B -->|Sí| C{"¿La serie es larga y bien medida respecto del acercamiento?"}
    B -->|No| D{"¿Hubo un choque externo grande?"}
    D -->|Sí| E["Transición por choque: sin aviso"]
    D -->|No| F["Transición por ruido: sin aviso sistemático"]
    C -->|No| G[Señal posible en teoría e indetectable en la práctica]
    C -->|Sí| H[Señal detectable]
    H --> I{"¿Cuál es la tasa de falsas alarmas y la tasa base?"}
    I --> J[Valor predictivo de la alarma]
    J --> K[Decisión según costos de cada error]
```

Fíjate en que, incluso al final de la mejor rama, todavía falta un paso entre tener una señal y tener una alarma útil.

### Qué se ha observado

La evidencia a favor es más fuerte donde hay control: experimentos con poblaciones de laboratorio llevadas deliberadamente hacia un umbral, manipulaciones de ecosistemas acuáticos y simulaciones. En series naturales hay resultados sugerentes. Dakos y colaboradores analizaron registros paleoclimáticos de varios cambios abruptos y reportaron aumentos de autocorrelación antes de ellos (Dakos et al., 2008); ese trabajo es a la vez una de las referencias principales a favor y parte del objeto de la discusión sobre selección de casos y de procedimientos.

Para sistemas políticos la evidencia específica de enlentecimiento crítico es escasa y frágil. Las series disponibles suelen ser conteos de eventos construidos a partir de prensa, con cobertura que cambia precisamente cuando aumenta la atención. Lo que sí existe es una literatura seria de **pronóstico** de inestabilidad por otros medios. Jack Goldstone y colaboradores, en el marco del Political Instability Task Force, mostraron que un modelo con pocas variables, dominado por el tipo de régimen, distinguía con capacidad considerable a los países que sufrirían episodios de inestabilidad en los dos años siguientes (Goldstone et al., 2010). Conviene notar que no usa señales dinámicas genéricas: usa conocimiento sustantivo sobre instituciones. Y Michael Ward, Brian Greenhill y Kristin Bakke recordaron que variables estadísticamente significativas en modelos de conflicto pueden aportar muy poco a la predicción fuera de muestra, razón por la cual un sistema de alerta debe evaluarse prediciendo (Ward et al., 2010).

### La falacia del fiscal

Carl Boettiger y Alan Hastings pusieron nombre preciso a la trampa del caso de apertura (Boettiger y Hastings, 2012a). Supón un sistema que **no** se acerca a ninguna bifurcación y que, por azar, sufre de vez en cuando una excursión grande. Si se reúnen muchas series de ese tipo y se seleccionan **las que terminaron colapsando**, las vísperas de esos colapsos mostrarán con frecuencia aumento de varianza y de autocorrelación, por la simple razón de que una excursión azarosa hacia el umbral es, ella misma, un tramo de desviaciones grandes y persistentes. La selección por el desenlace fabrica la señal.

En historia, esta trampa es casi la condición por defecto. Las crisis que tienen nombre son las que ocurrieron. Nadie escribe monografías sobre la casi revolución que no fue, y por tanto nadie calcula indicadores sobre ella. El remedio es de diseño: **fijar la regla, aplicarla a todas las unidades y períodos en riesgo y reportar la tabla completa**.

### Límites de detección

Aun con el mecanismo correcto y sin selección, puede no haber datos suficientes. Boettiger y Hastings estudiaron en otro trabajo cuánto puede distinguirse una serie que se acerca a un umbral de una que no, mediante curvas de aciertos frente a falsas alarmas, y mostraron que con series de longitud realista la discriminación de los indicadores habituales puede ser pobre (Boettiger y Hastings, 2012b). Una serie anual de cuarenta años, que en historia política es larga, contiene muy pocas ventanas independientes.

### Puntos de inflexión, sin metáfora

La expresión *tipping point* se popularizó masivamente con el libro de Malcolm Gladwell (Gladwell, 2000) y arrastra desde entonces al menos tres sentidos: un umbral de contagio, un punto de bifurcación y, sencillamente, el momento en que algo empezó a notarse. Solo el segundo autoriza a esperar enlentecimiento crítico. Y ninguno coincide con el punto de inflexión de los matemáticos, que es donde cambia el signo de la curvatura de una función: una logística tiene uno en la mitad de su techo y en él no ocurre ninguna crisis. Cuando leas la expresión en un informe, pide que se diga cuál de los cuatro.

### Frontera

La investigación actual se mueve en tres direcciones: indicadores multivariados y espaciales, que usan la información de muchas unidades a la vez; clasificadores de aprendizaje automático entrenados con simulaciones de distintas bifurcaciones, con la duda abierta de cuánto transfieren a sistemas reales; y la integración de señales genéricas con modelos sustantivos, donde la teoría dice qué variable debería debilitarse primero. Para la cliodinámica, la tercera parece la más prometedora: un modelo estructural-demográfico podría predecir que la capacidad fiscal debería volverse lenta en recuperarse de malas cosechas antes que la conflictividad, una predicción con dirección y con fuente posible.

## 🧮 Ejemplo trabajado

![Mil cuadritos que representan mil ciudades monitoreadas: la alarma suena en 321 y solo en 33 había un disturbio en camino](../../assets/diagramas/clases/C087-ejemplo.svg)

Calculemos a mano el valor del sistema que ofrecía la consultora, con sus números **ficticios**, y después veamos qué haría falta para que fuera útil.

**Paso 1. Los datos.** Sensibilidad (probabilidad de alarma dado que habrá episodio): $10/12\approx 0{,}833$. Tasa de falsas alarmas (probabilidad de alarma dado que no habrá episodio): $0{,}30$. Tasa base por ciudad y bienio: $0{,}04$.

**Paso 2. Tabla para 1.000 ciudades-bienio.** Con frecuencias naturales el cálculo se hace solo.

| | Habrá episodio | No habrá episodio | Total |
|---|---|---|---|
| Suena la alarma | 33 | 288 | 321 |
| No suena | 7 | 672 | 679 |
| Total | 40 | 960 | 1.000 |

**Paso 3. Valor predictivo positivo.** De 321 alarmas, 33 anteceden a un episodio:

$$
P(\text{episodio}\mid\text{alarma})=\frac{0{,}833\cdot 0{,}04}{0{,}833\cdot 0{,}04+0{,}30\cdot 0{,}96}\approx 0{,}104.
$$

Alrededor de una de cada diez alarmas es verdadera.

**Paso 4. Qué aporta el silencio.** De 679 períodos sin alarma, 7 tienen episodio: un 1 %. El silencio reduce la probabilidad de 4 % a 1 %. La información existe; la pregunta es para qué sirve.

**Paso 5. Poner costos.** Supón que responder a una alarma con una mesa de diálogo anticipada cuesta 1 unidad y que, cuando había un episodio en camino, la mesa evita daños por 15 unidades. Por cada 1.000 ciudades-bienio, actuar ante cada alarma cuesta 321 y evita $33\cdot 15=495$: beneficio neto de $+174$. No actuar nunca da 0. Actuar **siempre**, sin sistema de alerta, cuesta 1.000 y evita $40\cdot 15=600$: resultado $-400$. Con estos costos, el sistema es útil a pesar de equivocarse nueve de cada diez veces.

**Paso 6. Cambiar la intervención.** Supón ahora que la respuesta es un despliegue policial que cuesta 2 unidades, evita 15 cuando había episodio en camino y, en un 5 % de las ciudades tranquilas intervenidas, **provoca** un episodio con daño de 15. El costo directo es $642$, lo evitado es $495$ y el daño inducido es $0{,}05\cdot 288\cdot 15=216$. Resultado neto: $642$ en contra, $495$ a favor y $216$ en contra, es decir, $-363$. **La misma alarma, con otra respuesta, hace daño.**

**Paso 7. Encontrar el umbral de tasa base.** Con la respuesta dialogante, actuar ante la alarma conviene si $15\,P(\text{episodio}\mid\text{alarma})>1$, es decir, si el valor predictivo supera $1/15\approx 0{,}067$. Resolviendo con sensibilidad 0,833 y falsas alarmas 0,30, eso ocurre cuando la tasa base $\pi$ cumple $0{,}833\pi/(0{,}833\pi+0{,}30(1-\pi))>1/15$, o sea $\pi>0{,}025$. En un país donde los episodios afecten al 2 % de las ciudades por bienio, **el mismo sistema deja de convenir**.

**Paso 8. Redactar el dictamen.** «Con las cifras entregadas, aproximadamente 9 de cada 10 alarmas serán falsas. El sistema puede justificarse para activar respuestas baratas y no coercitivas mientras la tasa base supere el 2,5 % por bienio. No debe usarse para activar despliegues policiales. La sensibilidad informada se estimó sobre episodios seleccionados por haber ocurrido; antes de contratar, debe evaluarse de manera prospectiva con la regla congelada.»

## 💻 Práctica en código

El programa hace tres cosas. Genera series **sintéticas** que se acercan a una pérdida de estabilidad y series que no; calcula en cada una la tau de Kendall de la autocorrelación en ventana móvil; y mide, para varios umbrales, la proporción de aciertos y de falsas alarmas, con series de dos longitudes. Solo biblioteca estándar.

```python
import random

def serie(rng, n, acercamiento):
    z, out = 0.0, []
    for t in range(n):
        phi = 0.3 + 0.65 * t / (n - 1) if acercamiento else 0.3
        z = phi * z + rng.gauss(0, 1)
        out.append(z)
    return out

def ac1(x):
    m = sum(x) / len(x)
    d = [v - m for v in x]
    den = sum(v * v for v in d)
    return sum(a * b for a, b in zip(d, d[1:])) / den if den else 0.0

def kendall(y):
    n, s = len(y), 0
    for i in range(n - 1):
        yi = y[i]
        for yj in y[i + 1:]:
            s += (yj > yi) - (yj < yi)
    return s / (n * (n - 1) / 2)

def tau_alerta(x, puntos=30):
    w = len(x) // 2
    paso = max(1, (len(x) - w) // puntos)
    ind = [ac1(x[i:i + w]) for i in range(0, len(x) - w + 1, paso)]
    return kendall(ind)

def experimento(n, R=400):
    rng = random.Random(87)
    si = [tau_alerta(serie(rng, n, True)) for _ in range(R)]
    no = [tau_alerta(serie(rng, n, False)) for _ in range(R)]
    return si, no

def auc(si, no):
    gana = sum((a > b) + 0.5 * (a == b) for a in si for b in no)
    return gana / (len(si) * len(no))

base = 0.04
for n in (40, 400):
    si, no = experimento(n)
    print(f"\nseries de {n} observaciones   AUC = {auc(si, no):.2f}")
    print("umbral  aciertos  falsas alarmas  valor predictivo (base 4 %)")
    for u in (0.0, 0.3, 0.6):
        se = sum(t > u for t in si) / len(si)
        fa = sum(t > u for t in no) / len(no)
        den = se * base + fa * (1 - base)
        vpp = se * base / den if den else float("nan")
        print(f"{u:5.1f}   {se:6.2f}     {fa:6.2f}          {vpp:6.2f}")
```

Lee primero la tasa de falsas alarmas: hay una fracción considerable de series **sin ningún acercamiento** cuya autocorrelación muestra una tendencia ascendente, incluso con umbrales que parecen exigentes. Compara después el área bajo la curva entre las dos longitudes: con cuarenta observaciones la discriminación es mediocre y con cuatrocientas mejora mucho, aunque el acercamiento total del parámetro sea idéntico. Por último, mira la columna de valor predictivo: con una tasa base del 4 %, ni siquiera un buen discriminador produce alarmas que sean mayoritariamente verdaderas en los umbrales bajos.

Tres extensiones. Primera: reproduce la falacia del fiscal. Genera diez mil series sin acercamiento, selecciona las que superan alguna vez un valor extremo en sus últimas diez observaciones y calcula la tau sobre lo anterior solo para ellas; compara con la distribución completa. Segunda: introduce en las series sin acercamiento un aumento gradual de la varianza del ruido, como el que produciría una mejora de la cobertura de prensa, y mira qué le ocurre a un indicador basado en varianza. Tercera: genera una transición por choque, con un salto grande en una fecha al azar, y comprueba que la tau previa se distribuye igual que en el grupo nulo.

## ⚖️ Qué sostiene la evidencia y qué no

Lo sólido es teórico: en modelos donde la estabilidad local se pierde gradualmente y el ruido es pequeño, la autocorrelación y la varianza de las fluctuaciones aumentan al acercarse a la bifurcación. Es un resultado matemático, confirmado en simulaciones y en experimentos controlados.

Fuera del laboratorio la confianza baja. Señales de este tipo pueden detectarse en algunos sistemas físicos y ecológicos cuando hay series largas y un mecanismo conocido, pero los resultados dependen de elecciones de procesamiento y conviven con casos negativos.

Se discute si sirven como alarma operativa. La discusión incluye las falsas alarmas, las transiciones que llegan sin aviso, la selección retrospectiva de casos y la sensibilidad a la ventana y al filtrado. Hay investigadores que ven en ellas una herramienta valiosa dentro de sistemas de monitoreo más amplios, y otros que advierten contra presentarlas a quienes deciden como si fueran avisos.

Para crisis políticas la evidencia casi no existe. No hay, hasta donde llega una lectura prudente de la literatura, un indicador genérico de enlentecimiento crítico validado prospectivamente antes de revoluciones, guerras civiles o colapsos estatales. Y conviene no leer de más en esa ausencia: no se puede sostener que la falta de señales garantice seguridad, que una subida de varianza en una serie social anuncie una crisis, ni que un estudio retrospectivo de crisis conocidas mida la capacidad de predecir. Tampoco una alarma estadística legitima por sí misma una medida coercitiva.

## 🌎 Desde Chile y América Latina

Después de octubre de 2019, la pregunta «¿se podía haber visto venir?» ocupó buena parte de la conversación pública chilena. Es un caso excelente para practicar la disciplina de esta clase, porque la respuesta fácil está disponible en ambos sentidos. Quien quiera decir que sí encontrará diagnósticos anteriores sobre malestar y desigualdad —el informe *Desiguales* del PNUD es de 2017 (Programa de las Naciones Unidas para el Desarrollo, 2017)— y ciclos de movilización en 2006, 2011 y 2016. Quien quiera decir que no encontrará que esos mismos antecedentes convivieron durante años con la ausencia de un estallido de esa escala.

Ambas observaciones son compatibles y señalan el punto técnico. Los diagnósticos estructurales pueden elevar la probabilidad de crisis en un horizonte amplio sin contener información sobre la fecha. Y para evaluar si un indicador de conflictividad «avisó», habría que fijar la regla sin mirar octubre, aplicarla a todos los semestres desde, por ejemplo, 2000 y contar cuántas veces habría sonado. Un trabajo que hiciera eso, con un resultado cualquiera, sería más valioso que diez ensayos retrospectivos.

La región impone además un problema de medición específico. Las bases de eventos de protesta y violencia dependen en gran medida de prensa y de organizaciones que registran; la cobertura cambia con la concentración de medios, la censura, la llegada de redes sociales y la propia atención que genera una crisis en ciernes. **Un aumento de la varianza o de la persistencia de los eventos registrados puede ser un aumento de la varianza o de la persistencia del registro.** Cualquier sistema de alerta latinoamericano debe incluir una serie de control sobre capacidad de registro.

Hay, por último, una historia que obliga a pensar el uso. En buena parte de América Latina, la anticipación estatal del «desorden» sirvió durante el siglo XX para justificar vigilancia política, listas de personas y represión preventiva; en el Cono Sur de los años setenta y ochenta, con consecuencias atroces documentadas por comisiones de verdad. El paso 6 del ejemplo trabajado tiene ese trasfondo. Un estudiante que diseñe indicadores de inestabilidad debe especificar quién recibirá la alarma, qué respuestas quedan excluidas y qué ocurre con los datos, con los criterios de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md).

## 🛠️ Taller y ejercicios

**Taller: el dictamen de la alarma.** Con el código de la clase genera veinte series **sintéticas** de conflictividad de cuatro tipos (acercamiento a un umbral, choque súbito, nada y cambio de cobertura) y haz que el programa las baraje y guarde los desenlaces en un archivo que no abrirás todavía. Escribe tu regla de alarma y congélala. Aplícala, recién entonces abre los desenlaces y arma la tabla de aciertos y errores. Calcula el valor predictivo para tasas base de 2 %, 10 % y 40 % y redacta una página para alguien que decide y no sabe estadística: qué respuestas puede activar esta alarma y cuáles no. Si lo haces con otras personas, que cada una prepare las series de otra.

**Ejercicio 1 (básico).** Un proceso autorregresivo tiene $\sigma^2=1$. Calcula su varianza estacionaria con $\phi=0{,}3$, $\phi=0{,}8$ y $\phi=0{,}95$, e interpreta.

<details>
<summary>Solución</summary>

La varianza es $1/(1-\phi^2)$: aproximadamente 1,10, 2,78 y 10,26. Con la misma intensidad de choques, las fluctuaciones observadas se multiplican por unas nueve veces en varianza al pasar de 0,3 a 0,95, solo porque el sistema se recupera más despacio. Obsérvese que la mayor parte del aumento ocurre al final: la señal de varianza puede ser tardía.

</details>

**Ejercicio 2 (básico-intermedio).** Una alarma tiene sensibilidad 0,90 y tasa de falsas alarmas 0,10. Calcula su valor predictivo positivo con tasas base de 1 % y de 30 %.

<details>
<summary>Solución</summary>

Con 1 %: $0{,}009/(0{,}009+0{,}099)\approx 0{,}083$; once de cada doce alarmas son falsas. Con 30 %: $0{,}27/(0{,}27+0{,}07)\approx 0{,}79$; cuatro de cada cinco son verdaderas. La alarma es la misma. Lo que cambió es la población a la que se aplica, y por eso un valor predictivo estimado en una muestra de casos y controles equilibrada no se traslada al monitoreo general.

</details>

**Ejercicio 3 (intermedio).** Un artículo ficticio muestra que la varianza de los precios del grano subió antes de seis motines de subsistencia. Enumera tres explicaciones que no invocan enlentecimiento crítico y un análisis que ayude a evaluar cada una.

<details>
<summary>Solución</summary>

Primera: los choques de cosecha se hicieron más grandes, es decir, subió $\sigma^2$ y no $\phi$; se evalúa con series climáticas o de rendimientos y mirando si la autocorrelación también subió. Segunda: el nivel de precios subió y la varianza escala con el nivel; se evalúa trabajando con logaritmos o con el coeficiente de variación. Tercera: selección por el desenlace, porque se miraron solo vísperas de motines; se evalúa calculando el indicador en todos los años y localidades con serie, con o sin motín, y reportando la tabla completa.

</details>

**Ejercicio 4 (intermedio-avanzado).** En el ejemplo trabajado con respuesta dialogante, supón que se puede subir el umbral del indicador de modo que la sensibilidad baje a 0,60 y las falsas alarmas a 0,08. Recalcula el beneficio neto por 1.000 ciudades-bienio y compara.

<details>
<summary>Solución</summary>

Hay 40 períodos con episodio, de los cuales suena la alarma en 24, y 960 sin episodio, de los cuales suena en unos 77. El total de alarmas es 101, con un costo de 101, y lo evitado es $24\cdot 15=360$. El beneficio neto es $+259$, frente a $+174$ con el umbral original. Se avisa de menos episodios y el sistema mejora, porque se ahorran 211 intervenciones inútiles. El umbral óptimo depende de la razón de costos y no puede elegirse mirando solo la sensibilidad.

</details>

**Ejercicio 5 (avanzado).** Diseña un protocolo de evaluación prospectiva de cinco años para un indicador de estrés fiscal municipal. Indica qué debe congelarse antes de empezar, cuál es el grupo de comparación y cómo tratarías el hecho de que las alarmas pueden provocar intervenciones que evitan la crisis anunciada.

<details>
<summary>Solución</summary>

Se congelan y registran públicamente la definición de crisis, las unidades, la fórmula, la ventana, el umbral y la métrica de evaluación. El comparador incluye un modelo simple, por ejemplo deuda sobre ingresos del año anterior, y la tasa base. La profecía autonegada es el problema central: si cada alarma desencadena un rescate, los aciertos parecerán falsas alarmas. Se puede retener la publicación de la señal durante un período de validación silenciosa cuando sea éticamente admisible, registrar todas las intervenciones y sus fechas, o aleatorizar entre municipios en alarma respuestas de distinta intensidad cuando ninguna sea claramente debida. Si ninguna opción es aceptable, debe declararse que la capacidad predictiva no será estimable sin supuestos adicionales.

</details>

## ⚠️ Errores frecuentes

**Mirar solo antes de los colapsos.** Es la falacia del fiscal. Toda afirmación sobre una señal necesita el denominador de períodos sin colapso tratados con la misma regla.

**Usar ventanas centradas o tendencias ajustadas con toda la serie.** Ambas introducen información del futuro. Una alarma debe poder calcularse con lo que se sabía en la fecha en que habría sonado.

**Reportar la combinación de parámetros que funcionó.** Ventana, filtro y fecha de inicio ofrecen cientos de variantes. Informa todas las probadas o fija una antes.

**Olvidar la tasa base.** Sensibilidad y especificidad no dicen cuántas alarmas serán verdaderas. Calcula siempre el valor predictivo para la población de uso.

**Esperar aviso de toda crisis.** Las transiciones por choque y por ruido no lo dan. Un sistema que no sonó antes de una invasión no falló por eso, y uno que sonó antes no acertó por su mecanismo.

**Separar la alarma de la respuesta.** El valor de un sistema de alerta es el valor de las decisiones que induce, incluidos sus daños. Evaluar la señal sin la acción es evaluar la mitad.

## ✅ Autoevaluación y rúbrica

Eres tú quien firma la página para el ministerio. Antes de enviarla, comprueba que podrías defenderla frente a estas preguntas:

1. ¿Por qué un autovalor que tiende a cero eleva tanto la autocorrelación como la varianza?
2. ¿Por qué una transición inducida por ruido no tiene por qué ser precedida de enlentecimiento?
3. Explica la falacia del fiscal en alerta temprana con un ejemplo latinoamericano.
4. Una alarma acierta el 85 % de las crisis. ¿Qué dos números faltan para saber si conviene escucharla?
5. ¿Cómo puede un cambio en la cobertura de prensa producir una señal falsa?
6. ¿Qué respuestas excluirías del repertorio de un sistema de alerta de protesta, y por qué?

El dictamen del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Regla congelada | 20 % | Ajustada tras ver desenlaces | Escrita antes | Incluye ventana, filtro y umbral |
| Tabla de errores | 25 % | Solo aciertos | Tabla completa | Desagregada por tipo de transición |
| Valor predictivo | 20 % | Ausente | Calculado para tres tasas base | Expresado en frecuencias naturales |
| Análisis de la respuesta | 20 % | No se considera | Costos de cada error | Considera daños inducidos |
| Comunicación | 15 % | Técnica u ominosa | Clara para un decisor | Clara y con límites de uso explícitos |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Cerca de ciertos puntos de quiebre, un sistema tarda más en recuperarse.
> - La alarma debe calcularse solo con lo que se sabía en esa fecha.
> - Mirar únicamente antes de los colapsos conocidos es hacer trampa.
> - Si las crisis son raras, incluso una alarma buena puede equivocarse la mayoría de las veces que suena.
> - Algunas crisis llegan por un golpe y no dan ningún aviso.
>
> **Si te quedas con una sola idea:** una alarma se juzga también por todas las veces que sonó y no pasó nada.
>
> 💡 **Tip:** Si sensibilidad y especificidad se te confunden, imagina mil años concretos y cuenta: cuántos tuvieron crisis, en cuántos sonó, en cuántos ambas cosas.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Scheffer, M., Bascompte, J., Brock, W. A., et al. (2009). *Early-warning signals for critical transitions*. Nature. — La síntesis que popularizó la propuesta. Leer primero los supuestos.
- Scheffer, M. (2009). *Critical Transitions in Nature and Society*. Princeton University Press. — Marco general con capítulos sobre sistemas sociales. Leer distinguiendo evidencia de analogía.
- Wissel, C. (1984). *A universal law of the characteristic return time near thresholds*. Oecologia. — Antecedente teórico sobre tiempos de retorno. Lectura breve.
- Dakos, V., Scheffer, M., van Nes, E. H., et al. (2008). *Slowing down as an early warning signal for abrupt climate change*. Proceedings of the National Academy of Sciences. — Evidencia paleoclimática a favor. Leer las decisiones de procesamiento.
- Dakos, V., Carpenter, S. R., Brock, W. A., et al. (2012). *Methods for detecting early warnings of critical transitions in time series illustrated using simulated ecological data*. PLoS ONE. — Guía práctica de cálculo. Referencia para el laboratorio.
- Kendall, M. G. (1938). *A new measure of rank correlation*. Biometrika. — Origen del estadístico tau. Consulta opcional.
- Ditlevsen, P. D., Johnsen, S. J. (2010). *Tipping points: Early warning and wishful thinking*. Geophysical Research Letters. — Transiciones por ruido sin aviso. Artículo breve y necesario.
- Boettiger, C., Hastings, A. (2012a). *Early warning signals and the prosecutor's fallacy*. Proceedings of the Royal Society B. — Cómo la selección por el desenlace fabrica señales. Lectura central.
- Boettiger, C., Hastings, A. (2012b). *Quantifying limits to detection of early warning for critical transitions*. Journal of the Royal Society Interface. — Curvas de aciertos frente a falsas alarmas con series realistas. Leer las figuras principales.
- Goldstone, J. A., Bates, R. H., Epstein, D. L., et al. (2010). *A global model for forecasting political instability*. American Journal of Political Science. — Pronóstico de inestabilidad con variables sustantivas. Leer el diseño de evaluación.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Por qué significación no es predicción. Leer entero.
- Gladwell, M. (2000). *The Tipping Point: How Little Things Can Make a Big Difference*. Little, Brown. — Origen de buena parte del uso popular del término. Leer contando cuántos sentidos distintos recibe.
- Programa de las Naciones Unidas para el Desarrollo (2017). *Desiguales: orígenes, cambios y desafíos de la brecha social en Chile*. Uqbar Editores. — Diagnóstico estructural anterior a 2019. Leer preguntando qué contiene sobre probabilidad y qué sobre fecha.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C086 · Retardos, oscilaciones y ciclos endógenos](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C055 · Modelos basados en agentes →](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
