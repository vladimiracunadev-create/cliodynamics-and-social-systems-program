<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C054 · Calibración e identificabilidad](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C086 · Retardos, oscilaciones y ciclos endógenos →](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C085 · Depredador-presa y modelos de población y Estado

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `EXPLORATORIA` — la matemática de los modelos depredador-presa está establecida; su aplicación a la interacción entre población, Estado e inestabilidad en sociedades históricas es una familia de hipótesis con apoyo parcial y rivales serios.

![Rueda de cuatro fases entre campesinos y recaudadores: muchos campesinos alimentan al aparato fiscal, el aparato los reduce, se achica sin ellos y los campos se repueblan](../../assets/diagramas/clases/C085.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un modelo que nació para estudiar animales que se comen a otros y que se ha usado para pensar ciclos entre población y Estado. La clase muestra qué predice, por qué es tan tentador y en qué puntos la analogía se cae.
>
> **Piénsalo así.** Cuando un barrio se llena de clientes, abren cafeterías. Cuando hay demasiadas cafeterías, a ninguna le alcanzan los clientes y cierran. Con pocas, vuelve a ser negocio abrir. Una variable sube, la otra la sigue con atraso, y así dan vueltas.
>
> **Al terminar vas a poder** evaluar si un argumento de ciclos entre población y Estado calza con un modelo depredador-presa y qué evidencia lo distinguiría de otras explicaciones.
<!-- /intro -->

## 🏛️ Caso de apertura

Después de la Primera Guerra Mundial, el biólogo italiano Umberto D'Ancona reparó en una anomalía en las estadísticas de los mercados pesqueros del Adriático. Durante la guerra la pesca se había reducido mucho. Lo razonable era esperar que, al pescarse menos, abundaran los peces de interés comercial. Sin embargo, lo que había aumentado de manera llamativa en las capturas era la proporción de peces depredadores, tiburones y afines. D'Ancona le llevó el problema a su suegro, el matemático Vito Volterra.

Volterra escribió dos ecuaciones (Volterra, 1926). Los peces presa crecen por sí solos y mueren al encontrarse con depredadores; los depredadores se reproducen en proporción a esos encuentros y mueren por sí solos. Alfred Lotka había llegado de manera independiente a la misma estructura y la había expuesto poco antes en *Elements of Physical Biology* (Lotka, 1925). El sistema oscila: muchos peces presa permiten que crezcan los depredadores, los depredadores reducen a las presas, la escasez de presas hunde a los depredadores y la recuperación de las presas reinicia el ciclo.

Lo notable fue la respuesta a D'Ancona. La pesca actúa como una mortalidad adicional sobre **ambas** especies. El modelo implica que esa mortalidad adicional **aumenta el promedio de presas y reduce el promedio de depredadores**. Suspender la pesca durante la guerra debía, por tanto, favorecer a los depredadores. Un efecto contraintuitivo quedaba explicado sin ninguna hipótesis hecha a medida: bastaba seguir la retroalimentación.

El caso es un buen modelo de lo que se le puede pedir a esta clase de teoría. Volterra no se limitó a producir curvas que oscilan. Derivó una **predicción sobre una intervención**, que podía haber salido al revés.

Ahora traslada la pregunta. Supón que alguien sostiene que campesinos y Estado forman un sistema depredador-presa: la población tributante es la presa y el aparato fiscal-militar, el depredador. Antes de seguir leyendo, escribe qué predice esa hipótesis para una intervención externa que mate por igual a campesinos y a funcionarios, por ejemplo una epidemia grande, y qué fuente mirarías. Si la hipótesis no predice nada distinto de su negación, todavía no es un modelo.

## 🎯 Propósito

Fíjate en lo que hizo Volterra, porque es el estándar con el que vamos a medir todo lo demás: no dijo «mi modelo oscila y los peces también». Dijo qué debía pasar si alguien dejaba de pescar, y la respuesta iba contra el sentido común. Si ya escribiste qué predice la versión campesina para una epidemia, tienes en la mano una apuesta del mismo tipo.

Esas dos ecuaciones llevan un siglo migrando de la biología a la historia. Se cambian conejos por campesinos y zorros por recaudadores, o población por violencia interna, y aparece un candidato a teoría de los ciclos políticos largos, con períodos seculares que salen de tasas anuales modestísimas. Es una analogía fértil y resbalosa. Un Estado también protege a quienes le pagan, el ciclo perpetuo del modelo clásico se deshace con solo admitir que la tierra es finita y dos curvas que suben y bajan desfasadas pueden estar siguiendo a una tercera sin tocarse jamás.

Por eso la clase va en dos direcciones. Primero te deja construir: equilibrio, período, desfase y una variante población-Estado con unidades que puedas defender. Después te hace desconfiar: qué cambia si el Estado protege, qué pasa al añadir tierra finita y qué diseño de contraste podría dejar mal a tu modelo. El ciclo de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) va a tener, por fin, un competidor.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Derivar** el equilibrio de coexistencia del modelo de Lotka-Volterra y explicar sus órbitas cerradas.
2. **Predecir** el desfase entre presa y depredador y reconocer su firma en una serie o en un diagrama de fases.
3. **Explicar** la fragilidad estructural del modelo clásico y el efecto de añadir saturación o autolimitación.
4. **Traducir** argumentos sobre Estado extractivo, Estado protector e inestabilidad a variantes distintas del modelo, con predicciones distintas.
5. **Simular** una variante población-Estado y clasificar su conducta de largo plazo.
6. **Criticar** la inferencia de interacción a partir de correlación cruzada con retraso entre dos series.
7. **Diseñar** un contraste con predicciones auxiliares que discrimine entre interacción endógena y choques comunes.

**Prerrequisitos:** equilibrios y estabilidad ([C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md)), integración numérica ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)) y calibración e identificabilidad ([C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md)). Sustantivamente, teoría estructural-demográfica ([C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md)) y ciclos seculares ([C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md)).

## 🧩 Conceptos clave

**Modelo depredador-presa.** Es la pareja de ecuaciones donde una variable alimenta a la otra a costa de sí misma: la presa crece sola y la reduce el depredador; el depredador crece gracias a la presa y se extingue sin ella. Lo reconoces por los signos de los términos cruzados, que son opuestos: más depredadores restan presas, más presas suman depredadores (en el jacobiano del equilibrio de coexistencia, un cruzado positivo y otro negativo). Cuando ambos términos cruzados son negativos, como en dos facciones que se destruyen mutuamente, el modelo no es de depredación sino de competencia.

**Desfase característico.** Es el retraso con que los máximos y mínimos del depredador siguen a los de la presa: primero abundan las presas, luego, un poco más tarde, los depredadores. En el modelo clásico y cerca del equilibrio ese retraso es de un cuarto de período, y en el plano (presa, depredador) la trayectoria da vueltas en sentido antihorario. El desfase por sí solo no prueba interacción: dos series que reaccionan con velocidades distintas al mismo ciclo climático también quedan desfasadas sin que una toque a la otra.

**Centro.** Es un equilibrio rodeado por una familia continua de órbitas cerradas, como círculos concéntricos. Si un golpe empuja al sistema, este pasa a otra órbita y se queda ahí: la amplitud de la oscilación depende de la condición inicial y no se corrige sola. Por eso una oscilación que recupera siempre la misma amplitud tras un golpe no corresponde a un centro; eso lo hace un ciclo límite.

**Ciclo límite.** Es una órbita periódica aislada hacia la que convergen las trayectorias vecinas: desde condiciones iniciales distintas se acaba en la misma amplitud y el mismo período. Es lo que uno necesita si quiere explicar ciclos que persisten sin depender de cómo empezaron. Se confunde fácilmente con una oscilación amortiguada que sigue viva porque choques aleatorios la reactivan: parece un ciclo límite durante décadas y, sin los choques, se apagaría.

**Respuesta funcional.** Es la regla que dice cuánto extrae cada unidad de depredador según cuánta presa haya. En el modelo clásico es lineal (el doble de presa, el doble de extracción); en versiones más realistas satura, porque cada depredador tiene un tiempo de manejo o un límite de capacidad. En historia, lo que cuenta es la extracción efectiva por agente en función de lo que hay para extraer, no la tasa impositiva fijada por ley.

**Estado protector.** Es la variante en que el segundo stock, además de extraer, reduce una pérdida que sufre el primero: guerra, bandidaje, desorden. Formalmente, la ecuación de la presa lleva un término positivo que depende del tamaño del aparato estatal. Un aparato que solo cobra, sin reducir ninguna otra pérdida de los productores, corresponde a la variante puramente extractiva, y la diferencia importa: con Estado protector, a veces más Estado ayuda a la población.

## 📖 Desarrollo

### El modelo clásico, paso a paso

Sean $x$ la presa e $y$ el depredador:

$$
\frac{dx}{dt}=ax-bxy,\qquad \frac{dy}{dt}=cxy-dy.
$$

Los cuatro parámetros son positivos: $a$ es la tasa de crecimiento de la presa sola, $b$ la intensidad de la depredación, $c$ la conversión de encuentros en nuevos depredadores y $d$ la mortalidad del depredador solo.

Las nulclinas son inmediatas. La presa deja de crecer cuando $y=a/b$; el depredador deja de crecer cuando $x=d/c$. El equilibrio de coexistencia es

$$
x^*=\frac{d}{c},\qquad y^*=\frac{a}{b}.
$$

Hay algo curioso en esas fórmulas: **el nivel de presa de equilibrio depende solo de parámetros del depredador, y el de depredador solo de parámetros de la presa**. Si mejora la productividad de la presa (sube $a$), lo que aumenta en el equilibrio es el depredador. Trasladado: en un mundo puramente extractivo, una innovación agrícola no enriquece en promedio a los campesinos, engorda al recaudador.

El jacobiano en el equilibrio tiene traza cero y determinante $ad>0$. Según la clasificación de [C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md), es un centro lineal. En este caso particular puede demostrarse, encontrando una cantidad conservada, que también es un centro del sistema no lineal: cada condición inicial define una órbita cerrada. El período de las oscilaciones pequeñas es $2\pi/\sqrt{ad}$. Y el promedio de cada variable a lo largo de cualquier órbita es exactamente su valor de equilibrio, que es lo que permitió a Volterra contestar a D'Ancona: una mortalidad adicional $h$ sobre ambas especies cambia $a$ por $a-h$ y $d$ por $d+h$, de modo que el promedio de presas sube a $(d+h)/c$ y el de depredadores baja a $(a-h)/b$.

### Fragilidad estructural

Las órbitas cerradas del modelo clásico son un accidente de su forma exacta. Si se añade la más mínima autolimitación a la presa —un término $-ex^2$, porque la tierra es finita—, el centro se convierte en un foco estable y las oscilaciones se amortiguan hasta desaparecer. Si se añade saturación a la respuesta funcional, el equilibrio puede desestabilizarse y aparecer un ciclo límite. Michael Rosenzweig y Robert MacArthur analizaron gráficamente las condiciones de estabilidad de esta familia (Rosenzweig y MacArthur, 1963), y James Murray ofrece un tratamiento de manual (Murray, 2002).

Para la modelación histórica esto tiene una consecuencia precisa. **No se puede invocar Lotka-Volterra como explicación de ciclos seculares**, porque en cuanto se le añade el hecho más seguro de una economía agraria, que la tierra es limitada, deja de ciclar por sí solo. Quien quiera oscilaciones persistentes debe mostrar qué las sostiene: saturación, retrasos ([C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md)), un tercer stock o choques repetidos. Cada opción es una hipótesis sustantiva distinta.

### Tres traducciones políticas

La frase «población y Estado forman un sistema depredador-presa» admite al menos tres lecturas, y conviene separarlas.

**Estado extractivo.** El aparato fiscal crece con lo que puede sacar a los productores y su extracción reduce la población productiva. Es la traducción literal. Se emparenta con la imagen del gobernante como bandido que Mancur Olson usó para pensar el paso del saqueo itinerante a la tributación estable (Olson, 1993), aunque el argumento de Olson añade algo que el modelo clásico no tiene: un bandido estacionario internaliza el efecto de su extracción y la modera.

**Estado protector.** El aparato extrae y a la vez reduce pérdidas por guerra y desorden. Los términos cruzados ya no tienen signos fijos: con poco Estado, más Estado es bueno para la población, y con mucho, es malo. Esta variante conecta con la literatura sobre coerción, guerra y formación estatal que Charles Tilly sintetizó en *Coercion, Capital, and European States* (Tilly, 1990). Es la base de modelos de ciclo fiscal-demográfico como los que Turchin desarrolla en *Historical Dynamics* (Turchin, 2003), y es pariente directa del modelo construido en [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md).

**Población e inestabilidad.** Aquí el depredador no es el Estado sino la violencia interna: el crecimiento demográfico produce, tras deteriorar las condiciones, inestabilidad, y la inestabilidad reduce la población o su capacidad productiva. Peter Turchin y Andrey Korotayev examinaron esta versión con datos de varias sociedades agrarias y argumentaron que la relación solo se ve bien cuando se la busca como relación dinámica, entre el nivel de una variable y la tasa de cambio de la otra, porque el desfase destruye la correlación contemporánea simple (Turchin y Korotayev, 2006).

El diagrama ordena las tres y sus predicciones distintivas.

```mermaid
flowchart TD
    A[Oscilación conjunta de población y otra variable] --> B{"¿Cuál es la segunda variable?"}
    B -->|Aparato fiscal| C{"¿Reduce el aparato alguna pérdida de los productores?"}
    C -->|No| D[Estado extractivo]
    C -->|Sí| E[Estado protector]
    B -->|Violencia interna| F[Población e inestabilidad]
    D --> G["Predicción: reducir el aparato eleva la población"]
    E --> H["Predicción: reducir el aparato la eleva o la hunde según el nivel"]
    F --> I["Predicción: la inestabilidad sigue con retraso y precede a la caída"]
    G --> J[Contraste con intervenciones externas]
    H --> J
    I --> J
```

### Modelos de recursos: primos cercanos

La misma estructura aparece cuando la presa es un recurso natural y el depredador es la población que lo explota. James Brander y M. Scott Taylor la usaron para modelar Rapa Nui, con un recurso renovable de crecimiento lento y una población cuyo crecimiento depende de lo que cosecha, y obtuvieron auge y declive (Brander y Taylor, 1998). Safa Motesharrei, Jorge Rivas y Eugenia Kalnay extendieron la idea en el modelo HANDY, con dos clases sociales, naturaleza y riqueza acumulada, para discutir colapsos bajo distintos grados de desigualdad (Motesharrei et al., 2014).

Ambos trabajos son útiles para aprender y ambos ilustran un riesgo. El relato del colapso autoinfligido de Rapa Nui que motivó buena parte de esta modelación ha sido fuertemente cuestionado por arqueólogos, entre ellos Terry Hunt y Carl Lipo, que atribuyen un papel central a ratas introducidas en la deforestación y a enfermedades, incursiones esclavistas y despojo posteriores al contacto en la catástrofe demográfica (Hunt y Lipo, 2011). **Un modelo puede reproducir con elegancia una historia que no ocurrió así.** Y cuando la historia es la de un pueblo vivo, atribuir su catástrofe a una dinámica interna tiene consecuencias que no son solo científicas.

### Por qué las poblaciones humanas no son conejos

Ronald Lee revisó de manera sistemática qué tienen en común la dinámica de poblaciones humanas y la de otras especies, y qué no (Lee, 1987). Tres diferencias importan para esta clase. La primera es la **escala generacional**: la estructura por edades introduce retrasos de quince o veinte años entre nacer y producir, tributar o rebelarse, y esos retrasos pueden generar ciclos por sí mismos. La segunda es la **tecnología y las instituciones**, que desplazan la capacidad de carga, en parte en respuesta a la propia presión ([C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md)). La tercera es que los choques exógenos de mortalidad y de clima pueden dominar la dinámica dependiente de la densidad durante períodos largos.

A esas tres se añade una que es propia del depredador estatal: **anticipa**. Un fisco puede moderar la extracción porque conoce el modelo, endeudarse para alisar, conquistar otra presa. Un recaudador con archivo no se comporta como un zorro.

### Qué cuenta como evidencia

La evidencia que suele ofrecerse es una correlación cruzada: la segunda serie correlaciona fuertemente con la primera retrasada $k$ años. Es un argumento débil por cuatro razones. Primero, dos series cíclicas cualesquiera con períodos parecidos tendrán algún retraso en el que correlacionan mucho. Segundo, elegir $k$ después de mirar infla la correlación. Tercero, las series autocorrelacionadas producen correlaciones espurias con facilidad ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Cuarto, un factor común que actúe con velocidades distintas sobre ambas produce exactamente el mismo patrón.

Una evidencia más exigente combina cuatro elementos. **Predicción fuera de muestra**: ¿mejora la predicción de la tasa de cambio de una variable al conocer el nivel de la otra, respecto de su propia historia? **Intervenciones**: ¿responde el sistema a un choque externo sobre una variable como predice el jacobiano del modelo? **Series auxiliares**: ¿se mueven como deben los eslabones intermedios, por ejemplo salarios reales, gasto militar, tamaño del aparato? Y **rivales explícitos**: ¿predice mejor que un modelo con clima o precios internacionales como causa común?

### Frontera: sistemas con más de dos actores

La teoría estructural-demográfica contemporánea no es un modelo depredador-presa de dos variables: incluye élites, Estado, población e inestabilidad, con la sobreproducción de élites como motor ([C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md), [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md)). Añadir un tercer y un cuarto actor hace posibles ciclos más realistas y agrava todos los problemas de identificabilidad vistos en [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md). La pregunta abierta es metodológica tanto como histórica: qué combinación de series largas permitiría distinguir un modelo de cuatro stocks de uno de dos con retraso. Hasta que esa pregunta tenga respuesta para un caso concreto, lo prudente es presentar estos modelos como generadores de hipótesis.

## 🧮 Ejemplo trabajado

![Barras antes y después de una peste sostenida en el modelo ficticio: el promedio de campesinos sube de 500.000 a 600.000 y el de agentes fiscales baja de 2.000 a 1.500](../../assets/diagramas/clases/C085-ejemplo.svg)

Trabajemos la variante extractiva con números **ficticios**. Sea $x$ la población campesina en cientos de miles y $y$ el aparato recaudador en miles de agentes:

$$
\frac{dx}{dt}=0{,}04x-0{,}02xy,\qquad \frac{dy}{dt}=0{,}01xy-0{,}05y,
$$

con $t$ en años.

**Paso 1. Unidades.** El coeficiente $0{,}02$ tiene unidad de 1/(mil agentes × año): cada millar de agentes resta un 2 % anual a la población campesina. El coeficiente $0{,}01$ tiene unidad de 1/(cien mil campesinos × año): cada cien mil campesinos aportan un 1 % anual al crecimiento del aparato.

**Paso 2. Equilibrio.** $x^*=d/c=0{,}05/0{,}01=5$, es decir 500.000 campesinos, e $y^*=a/b=0{,}04/0{,}02=2$, es decir 2.000 agentes.

**Paso 3. Período.** Para oscilaciones pequeñas, $P=2\pi/\sqrt{ad}=2\pi/\sqrt{0{,}002}\approx 140{,}5$ años. Obsérvese que parámetros anuales de magnitud modesta generan un período de escala secular. El desfase esperado es de un cuarto de período, unos 35 años.

**Paso 4. Recorrer una vuelta cualitativa.** Partimos con $x$ en su promedio y $y$ por debajo del suyo. Con pocos agentes, la población crece (fase 1). Cuando $x$ supera 5, el aparato empieza a crecer y alcanza su promedio de 2 cuando $x$ está en su máximo (fase 2). Con más de 2.000 agentes la población cae, pero el aparato sigue creciendo mientras $x>5$: alcanza su máximo cuando la población ya ha bajado a 5 (fase 3). Con $x<5$ el aparato se contrae, y cuando baja de 2 la población toca su mínimo y comienza a recuperarse (fase 4).

| Fase | Población $x$ | Aparato $y$ | Lectura de un cronista |
|---|---|---|---|
| 1 | Bajo 5 pasando a 5, creciendo | Mínimo | Campos que se repueblan, autoridad ausente |
| 2 | Máximo | 2, creciendo | Prosperidad, oficinas nuevas |
| 3 | 5, cayendo | Máximo | Quejas por la multitud de recaudadores |
| 4 | Mínimo | 2, cayendo | Aldeas vacías, sueldos impagos |

**Paso 5. Una intervención.** Una peste prolongada añade una mortalidad $h=0{,}01$ anual a ambos grupos. Los nuevos promedios son $x^*=(0{,}05+0{,}01)/0{,}01=6$ e $y^*=(0{,}04-0{,}01)/0{,}02=1{,}5$. **Una epidemia sostenida eleva el promedio campesino en un 20 % y reduce el aparato en un 25 %.** Es la predicción de Volterra trasladada, y es lo bastante extraña como para ser una buena prueba. No se refiere a una epidemia breve, que solo traslada al sistema a otra órbita, sino a un aumento duradero de la mortalidad.

**Paso 6. Añadir tierra finita.** Agregamos autolimitación, $-0{,}002x^2$, a la primera ecuación. El nuevo equilibrio tiene $x^*=5$ todavía, porque lo fija la ecuación del aparato, e $y^*=(0{,}04-0{,}002\cdot 5)/0{,}02=1{,}5$. El jacobiano en ese punto es

$$
J=\begin{pmatrix}-0{,}01 & -0{,}10\\ 0{,}015 & 0\end{pmatrix},
$$

con traza $-0{,}01$ y determinante $0{,}0015$. Como la traza es negativa y $\tau^2<4\Delta$, es un foco estable. La parte real es $-0{,}005$ por año: la amplitud se reduce a $1/e$ en 200 años y a la mitad en unos 139.

**Paso 7. Sacar la conclusión.** Con un freno agrario débil, el ciclo ya no es perpetuo: se apaga a lo largo de unos pocos siglos. Si se quiere sostener que una región tuvo cinco ciclos de amplitud comparable, el modelo extractivo con tierra finita **no basta** y hay que añadir una fuente de persistencia, que pasará a ser la verdadera hipótesis.

## 💻 Práctica en código

El programa integra con Runge-Kutta tres versiones del sistema del ejemplo —clásica, con tierra finita y clásica con mortalidad adicional— y mide amplitudes, promedios y desfase. Parámetros **sintéticos**, solo biblioteca estándar.

```python
def campo(x, y, e=0.0, h=0.0):
    dx = 0.04 * x - 0.02 * x * y - e * x * x - h * x
    dy = 0.01 * x * y - 0.05 * y - h * y
    return dx, dy

def integrar(x, y, anios, dt=0.1, **kw):
    serie = [(0.0, x, y)]
    for i in range(1, int(anios / dt) + 1):
        a1, b1 = campo(x, y, **kw)
        a2, b2 = campo(x + dt * a1 / 2, y + dt * b1 / 2, **kw)
        a3, b3 = campo(x + dt * a2 / 2, y + dt * b2 / 2, **kw)
        a4, b4 = campo(x + dt * a3, y + dt * b3, **kw)
        x += dt * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        y += dt * (b1 + 2 * b2 + 2 * b3 + b4) / 6
        serie.append((i * dt, x, y))
    return serie

def maximos(serie, col):
    return [serie[i] for i in range(1, len(serie) - 1)
            if serie[i - 1][col] < serie[i][col] >= serie[i + 1][col]]

clasico = integrar(5.5, 2.0, 1500)
px, py = maximos(clasico, 1), maximos(clasico, 2)
periodo = (px[-1][0] - px[0][0]) / (len(px) - 1)
desfase = next(p[0] for p in py if p[0] > px[0][0]) - px[0][0]
print(f"periodo medido: {periodo:6.1f} anios   desfase: {desfase:5.1f} anios")

print("\nmaximos sucesivos de poblacion")
for nombre, kw in (("clasico", {}), ("tierra finita", {"e": 0.002})):
    s = integrar(7.0, 1.5, 1500, **kw)
    picos = [f"{p[1]:5.2f}" for p in maximos(s, 1)[:8]]
    print(f"  {nombre:14s}", " ".join(picos))

def promedios(serie):
    p = maximos(serie, 1)
    t0, t1 = p[0][0], p[-1][0]
    tramo = [(x, y) for t, x, y in serie if t0 <= t < t1]
    return sum(x for x, _ in tramo) / len(tramo), sum(y for _, y in tramo) / len(tramo)

print("\npromedios de largo plazo")
for nombre, h in (("sin peste", 0.0), ("peste sostenida", 0.01)):
    for x0 in (6.5, 8.0):
        mx, my = promedios(integrar(x0, 2.0, 3000, h=h))
        print(f"  {nombre:16s} inicio x={x0}:  poblacion {mx:5.2f}   aparato {my:5.2f}")
```

Contrasta la salida con el ejemplo trabajado. El período medido debe estar cerca de 140 años y el desfase, cerca de 35. En la segunda parte, los máximos del modelo clásico se repiten sin cambio y los del modelo con tierra finita decrecen de una vuelta a la siguiente. En la tercera, los promedios coinciden con $(5, 2)$ sin peste y con $(6, 1{,}5)$ con peste sostenida, **cualquiera que sea la condición inicial**: la amplitud depende de dónde se empezó y el promedio no.

Extensiones. Primera: sustituye la peste sostenida por un golpe único que reduzca ambas variables un 30 % en el año 300 y describe qué cambia. Segunda: añade a la versión con tierra finita un ruido pequeño anual sobre $x$ y observa que reaparecen oscilaciones irregulares de período cercano al natural: un foco estable golpeado parece un ciclo. Tercera: genera dos series independientes, cada una una senoide de 140 años con ruido, calcula su correlación cruzada para retrasos de 0 a 140 y anota cuál es la máxima. Es una vacuna contra la evidencia por correlación con retraso.

## ⚖️ Qué sostiene la evidencia y qué no

Lo firme son los resultados matemáticos: órbitas cerradas en el modelo clásico, promedios que no cambian con la condición inicial, un desfase de un cuarto de período para oscilaciones pequeñas, y la pérdida de la oscilación persistente cuando se añade una autolimitación a la presa.

Con menos seguridad se puede decir que, en varias sociedades agrarias de larga documentación, los períodos de inestabilidad interna no se reparten de manera uniforme y tienden a agruparse tras fases prolongadas de crecimiento demográfico. Hay trabajos comparativos que lo argumentan, aunque la fuerza del patrón depende de las periodizaciones, de la selección de casos y de cómo se codifica la inestabilidad.

Lo que se discute es si ese patrón debe leerse como una interacción endógena de tipo depredador-presa. El clima, las epidemias, las guerras de origen externo y los ciclos sucesorios son rivales con apoyo propio, y en muchos casos las series disponibles no permiten excluirlos.

Donde la evidencia flaquea es en la identificación cuantitativa de parámetros de extracción o de respuesta funcional en Estados históricos: se combinan series cortas, variables latentes y los problemas de equifinalidad de [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md). Y hay dos lecturas que no se pueden hacer. Los Estados no «son» depredadores ni la población «es» presa: esas son etiquetas de posiciones en un sistema de ecuaciones. Tampoco se puede concluir que los colapsos de sociedades concretas, Rapa Nui incluida, fueran producto de su dinámica interna solo porque un modelo interno los reproduzca.

## 🌎 Desde Chile y América Latina

América Latina es un lugar instructivo para aplicar, y sobre todo para no aplicar sin más, esta familia de modelos.

El supuesto central de la variante extractiva es que el aparato estatal vive de la población productiva interna. Para muchos Estados latinoamericanos republicanos, ese supuesto es parcial o falso. Los ingresos fiscales dependieron en proporciones muy altas de aduanas y de la exportación de productos como el guano peruano o el salitre chileno. Cuando el «depredador» come de un mercado mundial, su ecuación deja de depender de $x$ y el sistema se desacopla: la población puede estancarse mientras el aparato crece, y el aparato puede desplomarse por una innovación química en otro continente. Miguel Ángel Centeno ha argumentado que esta disponibilidad de rentas externas y de deuda es parte de la explicación de por qué en la región la guerra no produjo Estados fiscalmente fuertes del modo que la literatura europea haría esperar (Centeno, 2002). En términos de la clase: antes de escribir $cxy$, hay que comprobar que la $x$ es la correcta.

Para el período colonial, el acoplamiento interno es más plausible, al menos en los Andes, donde el tributo indígena y las obligaciones laborales vinculaban ingresos a población. Y allí aparece otra dificultad: la catástrofe demográfica posterior a la conquista fue en gran parte epidémica, un choque de origen externo al sistema fiscal y de magnitud enorme. Un modelo depredador-presa calibrado sobre el siglo XVI atribuiría a la extracción una mortalidad que tiene varias causas, o bien absolvería a la extracción cargándolo todo a los patógenos. Ambas salidas serían artefactos de la especificación, y la historiografía ha insistido en que enfermedad, guerra y explotación actuaron entrelazadas.

El caso de Rapa Nui, territorio bajo soberanía chilena desde 1888, merece una mención directa. El relato del ecocidio ha circulado como parábola mundial y ha alimentado modelos de recursos y población. La investigación arqueológica reciente lo ha cuestionado seriamente, y la historia documentada del siglo XIX incluye incursiones esclavistas, epidemias y despojo de tierras. Un estudiante chileno que modele la isla debería empezar por esa historiografía, por lo que la propia comunidad rapanui sostiene sobre su pasado y por los criterios de gobernanza de datos indígenas que se discuten en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md). El modelo viene después.

Un proyecto viable para este programa sería modesto y verificable: elegir una provincia con serie tributaria colonial razonable, construir una serie independiente de tamaño del aparato o de gasto en administración y preguntar, antes de ajustar nada, si la segunda responde a la primera o a precios mineros. Es la pregunta por el acoplamiento, y contestarla en negativo sería un resultado.

## 🛠️ Taller y ejercicios

**Taller: un diseño que pueda perder.** Elige una afirmación de algún historiador que vincule en ciclos la población con la capacidad del Estado, o la población con la violencia interna, en una región que conozcas. Decide a cuál de las tres traducciones políticas corresponde, escribe las dos ecuaciones con unidades y calcula el equilibrio y su tipo para unos parámetros que declares. Busca en la historia de esa región una intervención externa identificable y di qué predice tu modelo para ella. Después construye un rival con causa común y arma una tabla de tres columnas (serie requerida, predicción de la interacción, predicción del rival) con al menos cuatro filas. Revisa fila por fila si de verdad discrimina. Si lo haces con otras personas, pídeles que ataquen esa tabla.

**Ejercicio 1 (básico).** Para $dx/dt=0{,}06x-0{,}03xy$ y $dy/dt=0{,}015xy-0{,}06y$, calcula el equilibrio de coexistencia y el período de las oscilaciones pequeñas.

<details>
<summary>Solución</summary>

El equilibrio es $x^*=0{,}06/0{,}015=4$ e $y^*=0{,}06/0{,}03=2$. El período es $2\pi/\sqrt{ad}=2\pi/\sqrt{0{,}0036}=2\pi/0{,}06\approx 104{,}7$ años. El desfase esperado entre el máximo de $x$ y el de $y$ es de unos 26 años.

</details>

**Ejercicio 2 (básico-intermedio).** En el sistema anterior, una innovación agrícola sube $a$ de 0,06 a 0,09. ¿Qué ocurre con los promedios de largo plazo? Interpreta.

<details>
<summary>Solución</summary>

El promedio de $x$ no cambia, sigue en 4, porque depende solo de $d$ y $c$. El promedio de $y$ pasa de 2 a $0{,}09/0{,}03=3$: aumenta un 50 %. En un mundo puramente extractivo y sin autolimitación, la mejora de productividad es capturada íntegramente por el aparato. Si se observara que una innovación elevó de manera duradera la población campesina sin agrandar el aparato, sería evidencia contra esta variante.

</details>

**Ejercicio 3 (intermedio).** Un colega informa que la serie de agentes fiscales correlaciona 0,81 con la de población retrasada 40 años, retraso que eligió tras probar de 0 a 120 años. Escribe tres objeciones y el análisis que pedirías.

<details>
<summary>Solución</summary>

Primera: elegir el retraso que maximiza la correlación entre 121 candidatos infla el valor; se pide fijar el retraso con datos de otra región o período, o calcular la distribución del máximo bajo series independientes con la misma autocorrelación. Segunda: ambas series pueden tener tendencia o fuerte persistencia; se pide repetir con diferencias o con un modelo que incluya la propia historia de la variable. Tercera: una causa común, como precios mineros, puede mover ambas con velocidades distintas; se pide incluirla y ver si el retraso de la población conserva capacidad predictiva fuera de muestra.

</details>

**Ejercicio 4 (intermedio-avanzado).** Escribe una variante con Estado protector en la que la población sufra una pérdida por bandidaje $\beta x/(1+y)$ y una extracción $bxy$. Con $a=0{,}05$, $b=0{,}01$ y $\beta=0{,}06$, ¿para qué niveles de $y$ crece la población?

<details>
<summary>Solución</summary>

La ecuación es $dx/dt=x\,[0{,}05-0{,}01y-0{,}06/(1+y)]$. Crece cuando el corchete es positivo. Multiplicando por $1+y$: $0{,}05+0{,}05y-0{,}01y-0{,}01y^2-0{,}06>0$, es decir $-0{,}01y^2+0{,}04y-0{,}01>0$, o bien $y^2-4y+1<0$. Las raíces son $2\pm\sqrt{3}$, aproximadamente 0,27 y 3,73. Con menos de 0,27 unidades de Estado la población cae por bandidaje, con más de 3,73 cae por extracción y entre ambos valores crece. El efecto marginal del Estado cambia de signo, que es la firma de esta variante.

</details>

**Ejercicio 5 (avanzado).** Se dispone de dos regiones con ciclos de población y tamaño del aparato parecidos. En una hubo, por razones externas, una supresión administrativa que redujo a la mitad el número de funcionarios en un año conocido. Explica qué predicen para los veinte años siguientes el modelo extractivo clásico, el protector con aparato inicialmente pequeño y un modelo de causa común climática.

<details>
<summary>Solución</summary>

El extractivo clásico predice que la población crecerá más deprisa (o caerá más despacio) inmediatamente después, porque disminuye $bxy$, y que el sistema pasará a otra órbita. El protector con aparato inicialmente pequeño predice lo contrario: menos protección, más pérdidas, caída de la población. El de causa común climática predice que la supresión no tendrá efecto sobre la trayectoria demográfica, que seguirá al clima igual que en la región vecina. La comparación entre ambas regiones antes y después es un diseño de diferencias en diferencias ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)), con la condición de que la supresión no haya sido respuesta a la propia trayectoria demográfica.

</details>

## ⚠️ Errores frecuentes

**Citar Lotka-Volterra como explicación de ciclos persistentes.** El modelo clásico oscila por una propiedad que se pierde al añadir tierra finita. La fuente de persistencia debe nombrarse y defenderse.

**Tomar el desfase por prueba de interacción.** Un desfase es compatible con causa común, con retrasos de medición y con autocorrelación. Es una condición de entrada al debate y no lo cierra.

**Confundir el efecto de un golpe con el de un cambio de parámetro.** Una epidemia breve cambia la órbita; una mortalidad elevada de manera sostenida cambia los promedios. Las predicciones de Volterra se refieren a lo segundo.

**Acoplar variables que no estaban acopladas.** Si el fisco vive de la aduana, escribir su crecimiento como función de la población campesina introduce por decreto la relación que se quería contrastar.

**Calibrar antes de preguntar por la identificabilidad.** Con dos series cortas y cuatro parámetros, un ajuste excelente es casi garantizable. Haz primero la prueba de recuperación de [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md).

**Naturalizar la violencia.** Escribir la mortalidad de una población como término de depredación puede convertir decisiones de actores identificables en una ley de la naturaleza. Nombra a los actores en el texto aunque no aparezcan en la ecuación.

## ✅ Autoevaluación y rúbrica

Volterra se jugó su modelo en una predicción sobre la pesca. Comprueba si podrías jugarte el tuyo, respondiendo esto de memoria:

1. ¿Por qué suspender la pesca favoreció a los depredadores en el modelo de Volterra?
2. ¿Qué le ocurre al centro del modelo clásico cuando se añade un término $-ex^2$, y por qué importa para la historia agraria?
3. Distingue Estado extractivo y Estado protector por una predicción sobre una intervención.
4. Da dos mecanismos sin interacción que produzcan dos series cíclicas desfasadas.
5. ¿Qué supuesto de la variante extractiva falla en un Estado cuya renta principal es el salitre?
6. ¿Qué lección metodológica deja la modelación de Rapa Nui?

El diseño discriminante se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Traducción del argumento | 20 % | Analogía sin ecuaciones | Variante correcta con unidades | Justifica el acoplamiento con evidencia |
| Análisis del modelo | 20 % | Sin equilibrio | Equilibrio y tipo | Discute fuente de persistencia |
| Predicción de intervención | 25 % | Ausente | Predicción refutable | Identifica un episodio concreto y su fuente |
| Modelo rival | 20 % | Sin rival | Rival con causa común | Rival en su versión más fuerte |
| Tabla discriminante | 15 % | Filas que no separan | Cuatro filas discriminantes | Ordenadas por costo de obtener el dato |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una variable crece sola y la otra crece a costa de la primera.
> - De eso pueden salir oscilaciones, con una variable siguiendo a la otra con atraso.
> - El modelo clásico es frágil: con cambios razonables deja de oscilar igual.
> - Dos series desfasadas no prueban que una actúe sobre la otra.
> - Poner muertes en una ecuación no debe borrar a quienes tomaron las decisiones.
>
> **Si te quedas con una sola idea:** una analogía que genera buenas preguntas no es todavía una explicación.
>
> 💡 **Tip:** Sigue primero la historia con palabras (quién sube, quién baja después) y solo entonces mira las ecuaciones.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Lotka, A. J. (1925). *Elements of Physical Biology*. Williams & Wilkins. — Una de las dos formulaciones originales. Lectura selectiva de los capítulos sobre interacción entre especies.
- Volterra, V. (1926). *Fluctuations in the abundance of a species considered mathematically*. Nature. — Versión breve en inglés del argumento de Volterra. Leer entera.
- Rosenzweig, M. L., MacArthur, R. H. (1963). *Graphical representation and stability conditions of predator-prey interactions*. The American Naturalist. — Análisis de estabilidad con nulclinas curvas. Leer con [C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md) al lado.
- Murray, J. D. (2002). *Mathematical Biology I: An Introduction*. Springer. — Tratamiento de manual de los modelos de interacción. Consultar el capítulo correspondiente.
- Turchin, P. (2003). *Historical Dynamics: Why States Rise and Fall*. Princeton University Press. — Modelos de población y Estado formulados para historia. Leer el capítulo sobre ciclos fiscal-demográficos.
- Turchin, P., Korotayev, A. (2006). *Population dynamics and internal warfare: A reconsideration*. Social Evolution & History. — La relación dinámica entre población e inestabilidad. Leer preguntando cómo se construyen las series.
- Olson, M. (1993). *Dictatorship, democracy, and development*. American Political Science Review. — El bandido itinerante y el estacionario. Leer buscando qué añade la anticipación.
- Tilly, C. (1990). *Coercion, Capital, and European States, AD 990-1990*. Basil Blackwell. — Coerción, protección y formación estatal. Lectura de fondo para la variante protectora.
- Brander, J. A., Taylor, M. S. (1998). *The simple economics of Easter Island: A Ricardo-Malthus model of renewable resource use*. The American Economic Review. — Modelo de recurso y población. Leer junto a la crítica arqueológica.
- Hunt, T., Lipo, C. (2011). *The Statues that Walked: Unraveling the Mystery of Easter Island*. Free Press. — Cuestionamiento del relato del ecocidio. Imprescindible antes de modelar la isla.
- Motesharrei, S., Rivas, J., Kalnay, E. (2014). *Human and nature dynamics (HANDY): Modeling inequality and use of resources in the collapse or sustainability of societies*. Ecological Economics. — Extensión con clases sociales. Leer distinguiendo resultados del modelo de afirmaciones sobre casos.
- Lee, R. D. (1987). *Population dynamics of humans and other animals*. Demography. — Qué se traslada y qué no desde la ecología. Lectura central para la clase.
- Centeno, M. A. (2002). *Blood and Debt: War and the Nation-State in Latin America*. Pennsylvania State University Press. — Rentas externas, deuda y capacidad fiscal en la región. Leer para discutir el acoplamiento.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C054 · Calibración e identificabilidad](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C086 · Retardos, oscilaciones y ciclos endógenos →](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
