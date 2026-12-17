<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C117 · Orígenes coloniales del desarrollo: Acemoglu, Johnson, Robinson y Albouy](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C119 · ¿Ha disminuido la violencia? Pinker, Cirillo y Taleb y sus críticos →](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
<!-- /nav -->

# C118 · El gran nivelador: ¿solo la catástrofe reduce la desigualdad?

> **Bloque:** [B16 · Replicaciones y controversias](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — está bien documentado que guerras masivas, revoluciones, colapsos y pandemias han coincidido con nivelaciones importantes, pero la tesis de que sean la única vía de reducción sustancial depende de umbrales, mediciones y contrafactuales disputados.

![Dos preguntas distintas sobre los mismos periodos: de las grandes nivelaciones, cuántas tuvieron catástrofe, y de las catástrofes, cuántas nivelaron](../../assets/diagramas/clases/C118.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una tesis incómoda: que la desigualdad solo ha bajado mucho, casi siempre, por guerras masivas, revoluciones, colapsos del Estado o pandemias. La clase no te pide que te guste o no; te enseña cómo se pone a prueba una frase del tipo «esto solo pasa si pasa aquello».
>
> **Piénsalo así.** Alguien te dice que solo ordena su pieza a fondo cuando se cambia de casa. Para comprobarlo tienes que buscar ordenadas grandes sin mudanza. Y aparte, preguntar cuántas mudanzas terminan con la pieza igual de desordenada. Son dos preguntas distintas.
>
> **Al terminar vas a poder** arbitrar una afirmación de «solo ocurre si», buscando contraejemplos, tasas base y casos que quedaron fuera de la tabla.
<!-- /intro -->

## 🏛️ Caso de apertura

Pon sobre la mesa dos episodios. El primero es Europa occidental después de la peste que comenzó en 1347. La mortalidad de la primera oleada se estima habitualmente entre un tercio y la mitad o más de la población, con grandes diferencias regionales y con una incertidumbre considerable. Tierra y capital no mueren de peste; los trabajadores sí. En varias regiones los salarios reales subieron y la distribución de la riqueza se volvió menos concentrada durante décadas. Los trabajos de Guido Alfani con fuentes fiscales italianas y de otras regiones europeas han documentado esa caída como una de las pocas interrupciones serias de una tendencia secular hacia mayor concentración en la Europa preindustrial (Alfani, 2021).

El segundo es América Latina durante la primera década larga del siglo XXI. En la mayoría de los países de la región para los que hay encuestas de hogares comparables, el coeficiente de Gini del ingreso de los hogares cayó, en muchos casos varios puntos. No hubo guerra de movilización masiva, ni pandemia letal en ese período, ni colapso estatal generalizado, ni revolución que expropiara a las élites en la mayor parte de los países afectados. Las explicaciones propuestas combinan la reducción de la prima salarial por educación, la expansión de transferencias, políticas laborales y un ciclo favorable de precios de materias primas (López-Calva y Lustig, 2010).

¿Es el segundo episodio un contraejemplo de la tesis de Scheidel? Hay al menos tres respuestas posibles. Puede decirse que **no, porque es pequeño**: unos pocos puntos de Gini desde niveles muy altos no son una «gran nivelación». Puede decirse que **no, porque está mal medido**: las encuestas capturan mal los ingresos del capital y la parte superior, y con registros tributarios la caída se atenúa o desaparece en algunos países. O puede decirse que **sí, y que la objeción del tamaño protege a la tesis de cualquier refutación**: si «sustancial» se define de modo que solo las catástrofes alcancen el umbral, la proposición se vuelve verdadera por construcción.

Cada respuesta tiene algo de razón, y el trabajo de un árbitro es impedir que se alternen según convenga. Antes de continuar, escribe tu propio umbral: ¿cuántos puntos de Gini, o cuántos puntos de participación del 1 % superior, en cuántos años, contarían como nivelación sustancial? Guárdalo. Al final de la clase comprobarás cuánto del veredicto dependía de ese número.

## 🎯 Propósito

El número que acabas de anotar puede decidir una de las tesis más sombrías y mejor documentadas de la historia económica reciente. En 2017 el historiador de la Antigüedad Walter Scheidel sostuvo que, a lo largo de milenios, las reducciones grandes de la desigualdad material han venido casi siempre de la mano de cuatro «jinetes»: la guerra con movilización masiva, la revolución transformadora, el colapso estatal y la pandemia letal, mientras que la paz y la estabilidad habrían tendido a concentrar ingreso y riqueza (Scheidel, 2017). Si eso es cierto en su versión fuerte, lo que puede lograr una política redistributiva en tiempos normales es bastante poco.

El problema que vas a aprender a resolver es de lógica antes que de historia: **¿cómo se pone a prueba una frase del tipo «Y solo ocurre si ocurre X»?** Parece que bastara con juntar ejemplos, y vas a ver que se pueden reunir decenas de ejemplos verdaderos a favor de una frase falsa. Para evitarlo necesitas cuatro cosas: fijar qué cuenta como «grande», saber con qué frecuencia hay catástrofes de todos modos, salir a buscar los casos que no están en la tabla y no confundir un índice que baja con una sociedad que mejora.

Lo resolverás contando. Con una tabla de cuarenta periodos inventados y aritmética de fracciones vas a ver cómo los mismos datos producen un titular u otro, y al final vas a poder decir qué parte del libro resiste, qué parte depende de decisiones de medición y qué evidencia contaría en contra.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formalizar** la tesis en tres versiones (necesidad estricta, necesidad probabilística, mayor tamaño de efecto) y decir qué evidencia refuta cada una.
2. **Calcular** $P(\text{choque}\mid\text{nivelación})$ y $P(\text{nivelación}\mid\text{choque})$ y explicar por qué no son intercambiables.
3. **Demostrar** con un ejemplo numérico cómo el Gini puede caer mientras todos los grupos se empobrecen.
4. **Evaluar** la sensibilidad de la proporción de nivelaciones «catastróficas» al umbral de magnitud y a la ventana de atribución.
5. **Construir** por simulación una distribución nula de coincidencias entre choques y nivelaciones.
6. **Contrastar** la tesis con la explicación política de la tributación progresiva y con la evidencia latinoamericana posterior a 2000.
7. **Redactar** un dictamen de arbitraje sobre una afirmación histórica de necesidad.

**Prerrequisitos:** desigualdad y concentración ([C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md)), pobreza, desigualdad y movilidad ([C033](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md)), probabilidad e inferencia ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)). Son útiles la bomba de riqueza ([C083](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md)), la clase sobre pandemias ([C114](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md)) y la de salidas de la crisis ([C109](../B14-guerra-revolucion-y-colapso/C109-salidas-de-la-crisis.md)).

## 🧩 Conceptos clave

**Condición necesaria.** X es necesaria para Y si Y nunca ocurre sin X. Tener boleto es necesario para ganar la lotería, y eso no te dice que comprar uno te haga ganar, que sería la condición *suficiente*. Para revisar la necesidad miras solo los casos donde ocurrió Y y cuentas en cuántos estaba X; eso se escribe $P(X\mid Y)$ y se lee «probabilidad de X dado Y». En su versión estricta tiene que dar 1, y un solo contraejemplo la derriba. En su versión probabilística («casi siempre») tiene que superar un umbral que declaras antes de mirar.

**Tasa base.** Es la frecuencia con que ocurre X en general, haya o no haya Y. Suena a detalle y lo cambia todo. Si alguien te cuenta que el 80 % de las grandes nivelaciones coincidió con una guerra o una epidemia, pregúntale cuántas generaciones *cualesquiera* tuvieron guerra o epidemia. Si la respuesta es también 80 %, no te ha contado nada. Para calcularla se cuentan todos los periodos de la muestra, con la misma regla de codificación.

**Selección por la variable dependiente.** Es elegir los casos porque en ellos ya pasó lo que quieres explicar. Se parece a estudiar el éxito entrevistando solo a millonarios: descubrirás que todos tomaron riesgos y nunca verás a quienes los tomaron y quebraron. Lo reconoces porque en la muestra no hay periodos sin nivelación, o aparecen solo de adorno. El diseño contrario, tomar *todas* las guerras totales y pandemias mayores de una región, hayan nivelado o no, sí te permite calcular qué fracción niveló, $P(Y\mid X)$.

**Coeficiente de Gini y participaciones superiores.** Son dos maneras de ponerle número a la desigualdad. El Gini toma todas las parejas posibles de personas, mira cuánto difieren sus ingresos y lo resume entre 0 (todos ganan igual) y 1 (una persona se lo lleva todo); en la prensa se habla de «puntos», y 10 puntos son 0,10. La participación del 1 % superior es más directa: de cada cien pesos, cuántos recibe el centésimo más rico. No se mueven siempre juntos. Si le quitas algo a alguien de clase media baja y se lo das a alguien muy pobre, el Gini baja y el 1 % ni se entera. Y ninguno significa nada hasta que sabes si se midió ingreso o riqueza, antes o después de impuestos y con qué fuente.

**Frontera de posibilidades de desigualdad.** Es la desigualdad máxima que puede tener una sociedad sin que la gente común se muera de hambre; el concepto se asocia a Branko Milanovic y colaboradores (véase Milanovic, 2016). Piensa en una aldea donde cada persona necesita 100 para vivir. Si el ingreso medio es 110, la élite solo puede quedarse con ese pequeño excedente, por voraz que sea. Si el ingreso medio es 1.000, puede quedarse con muchísimo. Con ingreso medio $\mu$, subsistencia $s$ y una élite minúscula que se apropia de todo el excedente, el Gini máximo es $1-s/\mu$. Por eso un Gini de 0,30 es moderado en un país rico y puede ser extracción al máximo en una economía cuyo ingreso medio supera en apenas 40 % la subsistencia.

**Contrafactual de persistencia.** Es la respuesta a «¿y qué habría pasado sin el choque?». Nunca se observa, así que se aproxima: con lugares parecidos que no lo sufrieron, con la tendencia que ya venía o con un modelo explícito. El error típico es restar dos fotos. Si comparas la desigualdad de 1938 con la de 1970 y le atribuyes toda la diferencia a la Segunda Guerra Mundial, le has regalado a la guerra lo que hayan hecho los sindicatos, la escuela y los partidos en los veinticinco años siguientes.

## 📖 Desarrollo

### Origen intelectual: contra Kuznets y con Piketty

Durante décadas la referencia obligada fue la conjetura de Simon Kuznets: la desigualdad subiría en las primeras fases de la industrialización, por el traslado de población desde una agricultura relativamente igualitaria hacia una economía urbana más productiva y desigual, y bajaría después (Kuznets, 1955). El propio Kuznets presentó la idea con muchas cautelas, pero en su recepción se volvió una promesa: el crecimiento terminaría nivelando.

El trabajo con fuentes tributarias de largo plazo desarmó esa lectura. Las series de ingresos superiores construidas por Thomas Piketty, Anthony Atkinson, Emmanuel Saez y muchos colaboradores mostraron que la gran caída de la concentración en varios países ricos se produjo entre 1914 y fines de los años cuarenta, de manera abrupta, y que en algunos de ellos la concentración volvió a crecer con fuerza desde alrededor de 1980 (Atkinson et al., 2011). Piketty interpretó el siglo XX como la combinación de choques —guerras, inflación, destrucción de capital, depresión— y de respuestas políticas, en particular la tributación progresiva (Piketty, 2014).

Scheidel tomó esa intuición sobre el siglo XX y la extendió a toda la historia registrada: el Imperio romano y su disolución, China imperial, la peste, las revoluciones rusa y china, los colapsos antiguos. Su apuesta es que el patrón del siglo XX no fue una anomalía sino la regla. Conviene reconocer la fuerza del argumento. Es comparativo, abarca casos muy distintos, toma en serio la mala calidad de los datos y, sobre todo, dedica espacio considerable a examinar vías alternativas —reforma agraria pacífica, democratización, expansión educativa, crisis económicas— para argumentar que sus efectos fueron, por lo general, menores, reversibles o dependientes de la amenaza de violencia.

### Mecanismos: cuatro jinetes, al menos tres palancas

Los cuatro jinetes no nivelan de la misma manera, y agruparlos puede ocultar que operan sobre variables distintas. Es útil distinguir tres palancas. La primera es la **destrucción o desvalorización de activos**: bombardeos, inflación que licúa deudas y rentas, pérdida de propiedades en el exterior. Golpea arriba porque los activos están concentrados arriba. La segunda es el **cambio en la escasez relativa de factores**: si muere una fracción grande de los trabajadores y la tierra permanece, el salario sube y la renta baja. La tercera es el **cambio en el poder coercitivo y de negociación**: conscripción que vuelve políticamente exigible la imposición a los ricos, expropiación revolucionaria, desaparición del aparato que garantizaba la extracción.

```mermaid
flowchart TD
    A[Guerra de movilización masiva] --> D[Destrucción de activos]
    A --> P[Cambio en poder de negociación]
    B[Revolución transformadora] --> P
    C[Colapso estatal] --> D
    C --> P
    E[Pandemia letal] --> F[Escasez de trabajo]
    D --> N[Caída de la concentración]
    P --> N
    F -->|Si no hay coerción laboral eficaz| N
    F -->|Si la élite reimpone coerción| Q[Sin nivelación o nivelación breve]
    N --> R{Persisten instituciones nuevas}
    R -->|Sí| S[Nivelación duradera]
    R -->|No| T[Reconcentración]
```

El diagrama incorpora una observación que complica cualquier versión mecánica: la misma pandemia puede nivelar o no según la capacidad de los propietarios para reimponer coerción. Alfani subraya, por ejemplo, que las pestes del siglo XVII no produjeron en Italia una nivelación comparable a la del siglo XIV, en parte por adaptaciones institucionales como las que protegían la integridad de los patrimonios en la herencia (Alfani, 2021). Si el efecto de X depende de instituciones previas, «X causa nivelación» es una frase incompleta, y la variable institucional pasa de ser ruido a ser parte de la explicación.

### Medición: qué baja cuando «baja la desigualdad»

Hay cuatro problemas de medición que un árbitro debe revisar antes de aceptar cualquier tabla de episodios.

Primero, **el indicador**. Ingreso y riqueza no se mueven juntos necesariamente, y Gini y participación del 1 % tampoco. Una revolución que expropia tierras puede reducir drásticamente la concentración de la propiedad privada mientras crea diferencias enormes de acceso a bienes por posición política, que ninguna serie de ingresos monetarios registra.

Segundo, **la población cubierta**. Los catastros y estimos fiscales preindustriales suelen omitir a quienes no poseen nada declarable y a veces a grupos privilegiados exentos. Si después de una epidemia cambia quién figura en el registro, cambia la desigualdad medida sin que haya cambiado la de la población.

Tercero, **los supervivientes**. Después de un choque letal, la distribución se calcula sobre quienes quedaron vivos. Si murieron desproporcionadamente los pobres, la desigualdad entre supervivientes puede bajar por pura composición. Es la versión más macabra del sesgo de selección.

Cuarto, **el nivel**. En economías cercanas a la subsistencia, una caída del ingreso medio reduce mecánicamente la desigualdad máxima posible, porque achica el excedente disponible para la élite. Un colapso puede «nivelar» empobreciendo a todos. El concepto de frontera de posibilidades permite distinguir entre una sociedad que se volvió menos extractiva y una que simplemente se quedó sin qué extraer. El propio Scheidel insiste en que varias de sus nivelaciones fueron catástrofes humanas para la mayoría; la advertencia es que nadie debería leer un Gini descendente como un indicador de bienestar.

### Variantes rivales: la política de la igualación

La rival más articulada no niega el papel de la guerra. Lo reinterpreta. Kenneth Scheve y David Stasavage, con dos siglos de datos sobre impuestos en un conjunto de países, argumentan que la democracia por sí sola no produjo tasas altas sobre los ricos, y que estas se impusieron cuando la guerra de movilización masiva volvió creíble un argumento de compensación: si unos ponen la vida, otros deben poner la fortuna (Scheve y Stasavage, 2016). La diferencia con Scheidel parece sutil y es grande. Si el mecanismo es un argumento de justicia que la guerra activa, entonces otras circunstancias capaces de activar argumentos equivalentes podrían producir efectos similares, y la guerra deja de ser necesaria en sentido estricto.

Una segunda rival se centra en la reforma agraria. Michael Albertus, con un análisis comparado donde América Latina tiene un lugar central, muestra que redistribuciones considerables de tierra han sido llevadas a cabo con frecuencia por gobiernos autoritarios, sobre todo cuando la coalición gobernante está separada de la élite terrateniente, mientras que las democracias han enfrentado a menudo más restricciones (Albertus, 2015). Esta literatura admite dos lecturas. Para un defensor de Scheidel, la coerción estatal intensa confirma que hace falta violencia o su amenaza. Para un crítico, muestra que la variable decisiva es la configuración de élites, que puede cambiar sin ninguno de los cuatro jinetes.

Una tercera rival es la historia de fuerzas de mercado e instituciones de largo plazo. Peter Lindert y Jeffrey Williamson reconstruyen la desigualdad en Estados Unidos desde la época colonial y atribuyen sus subidas y bajadas a una combinación de guerras, demografía, oferta educativa, cambio técnico, comercio, regulación financiera y política, sin un motor único (Lindert y Williamson, 2016). Su versión es menos elegante y más difícil de refutar, lo que es a la vez su debilidad.

Finalmente, la cliodinámica estructural-demográfica ofrece una lectura endógena: la concentración genera sobreproducción de élites y presión popular, que elevan la probabilidad de crisis violentas, las cuales nivelan. En ese marco los jinetes no caen del cielo; son en parte producto de la desigualdad previa. Eso complica mucho atribuir la caída al choque. Supón que las revoluciones estallan cuando la desigualdad está en su máximo. Después de un máximo, lo más probable es que venga algo menos extremo, haya revolución o no, igual que después del día más caluroso del año suele venir uno más fresco (se llama regresión a la media). Si mides antes y después, le anotarás a la revolución una caída que en parte ya venía.

### Frontera: cómo se contrasta una tesis de necesidad

Un programa de contraste serio tendría cinco componentes. Primero, un **marco muestral definido antes de mirar los resultados**: por ejemplo, todas las ventanas de veinticinco años para un conjunto de países con series suficientes. Segundo, **umbrales prerregistrados** de nivelación sustancial y de choque calificado, con análisis de sensibilidad en una grilla. Tercero, **una ventana de atribución fija**: si se permite que la nivelación ocurra entre diez años antes y treinta después del choque, casi cualquier episodio encontrará su catástrofe. Cuarto, **una distribución nula** que respete la frecuencia y la agrupación temporal de los choques, para saber cuántas coincidencias se esperarían por azar. Quinto, **casos negativos**: guerras totales, revoluciones y pandemias graves que no nivelaron, y nivelaciones sin ninguno de ellos, ambos buscados activamente.

La frontera empírica está en los datos. La expansión de registros tributarios vinculados, de series de riqueza a partir de herencias y catastros y de reconstrucciones de tablas sociales está aumentando el número de sociedades-período con medición aceptable. Eso permitirá pasar de una comparación de episodios célebres a paneles con casos ordinarios, que son los que informan sobre tasas base.

## 🧮 Ejemplo trabajado

![Panel ficticio de 40 periodos: con umbral de 10 puntos de Gini, 7 de 8 nivelaciones tuvieron choque; con umbral de 4 puntos, 12 de 18](../../assets/diagramas/clases/C118-ejemplo.svg)

Supón un panel **ficticio** de 40 períodos de 25 años. Para cada uno se ha codificado si hubo un choque calificado (alguno de los cuatro jinetes) y cuántos puntos cayó el Gini del ingreso. Los conteos son estos:

| Caída del Gini (ficticio) | Con choque | Sin choque | Total |
|---|---|---|---|
| 10 puntos o más | 7 | 1 | 8 |
| Entre 4 y 9 puntos | 5 | 5 | 10 |
| Menos de 4 puntos o alza | 6 | 16 | 22 |
| **Total** | **18** | **22** | **40** |

**Paso 1. La tasa base.** Hubo choque en 18 de 40 períodos:

$$
P(X)=\frac{18}{40}=0{,}45.
$$

**Paso 2. Necesidad con umbral alto.** Definamos nivelación sustancial como una caída de 10 puntos o más. Hay 8 episodios y 7 tuvieron choque:

$$
P(X\mid Y_{10})=\frac{7}{8}=0{,}875.
$$

Frente a una tasa base de 0,45, la concentración es notable. Con este umbral, la frase «las grandes nivelaciones vienen casi siempre con catástrofe» describe bien el panel, aunque el episodio restante ya refuta la necesidad *estricta*.

**Paso 3. Necesidad con umbral moderado.** Bajemos el umbral a 4 puntos. Ahora hay 18 episodios, 12 con choque:

$$
P(X\mid Y_{4})=\frac{12}{18}\approx 0{,}667.
$$

Un tercio de las nivelaciones ocurrió sin ninguno de los cuatro jinetes. El mismo panel, con otra definición de «sustancial», sostiene una frase distinta: «los choques elevan la frecuencia de nivelación, pero existe una vía pacífica apreciable».

**Paso 4. Suficiencia.** La pregunta inversa es cuántos choques nivelaron. Con umbral alto,

$$
P(Y_{10}\mid X)=\frac{7}{18}\approx 0{,}389,
$$

es decir, la mayoría de los períodos con catástrofe **no** produjo una gran nivelación. Una galería de episodios célebres seleccionados porque nivelaron deja esta cifra invisible. Y aun así los choques importan. Sin choque, nivelaron mucho 1 de 22 períodos; con choque, 7 de 18. Dividir la segunda frecuencia por la primera da la razón de riesgos, es decir, cuántas veces más probable es la gran nivelación cuando hay choque:

$$
\frac{7/18}{1/22}\approx 8{,}56.
$$

**Paso 5. ¿Podría ser azar?** Si choques y grandes nivelaciones fuesen independientes, con 18 períodos con choque entre 40 y 8 nivelaciones, el número de coincidencias seguiría una distribución hipergeométrica con media $8\cdot 18/40=3{,}6$. La probabilidad de 7 o más es

$$
P(K\ge 7)=\frac{\binom{18}{7}\binom{22}{1}+\binom{18}{8}\binom{22}{0}}{\binom{40}{8}}=\frac{700\,128+43\,758}{76\,904\,685}\approx 0{,}0097.
$$

La fórmula dice menos de lo que asusta. Imagina 40 bolitas en una bolsa, 18 naranjas (periodos con choque) y 22 grises, y saca 8 a ciegas (las 8 grandes nivelaciones). La distribución hipergeométrica cuenta con qué frecuencia te salen 7 u 8 naranjas por pura suerte: el denominador es la cantidad de maneras de sacar 8 bolitas cualesquiera, el numerador es la cantidad de maneras de sacar 7 u 8 naranjas, y $\binom{40}{8}$ se lee «de cuántas formas puedo elegir 8 entre 40». Sale alrededor de 1 vez en 100, así que la asociación es difícil de atribuir al azar.

Eso vale si los periodos son intercambiables, como bolitas que no saben nada unas de otras. Ese supuesto es fuerte: los períodos contiguos están correlacionados, y la simulación de la práctica permite aflojarlo.

**Paso 6. Dictamen.** Tres frases, todas verdaderas respecto de este panel: los choques se asocian con una probabilidad mucho mayor de gran nivelación; la mayoría de los choques no produce una gran nivelación; la proporción de nivelaciones «no catastróficas» pasa de uno de cada ocho a uno de cada tres según el umbral. Un resumen que incluya solo la primera sería correcto y engañoso.

## 💻 Práctica en código

El programa hace dos cosas. Primero, muestra con cinco hogares ficticios cómo un Gini puede caer mientras todos pierden ingreso. Segundo, construye una serie sintética en la que los choques **no tienen ningún efecto** sobre la desigualdad y calcula qué proporción de las nivelaciones encontraría «su» catástrofe según lo ancha que se permita la ventana de atribución.

```python
import random

def gini(v):
    v = sorted(v); n = len(v)
    return sum((2 * i - n + 1) * x for i, x in enumerate(v)) / (n * sum(v))

antes = [20, 30, 40, 60, 250]
despues = [16, 22, 28, 38, 80]
print("Hogares ficticios: Gini antes %.3f, despues %.3f" % (gini(antes), gini(despues)))
print("Todos pierden ingreso:", all(d < a for a, d in zip(antes, despues)))

def serie(rng, T=400):
    g, choque, estado = [0.45], [], False
    for _ in range(T - 1):
        g.append(0.45 + 0.93 * (g[-1] - 0.45) + rng.gauss(0, 0.018))
    for _ in range(T):               # choques agrupados, sin efecto sobre g
        estado = rng.random() < (0.55 if estado else 0.06)
        choque.append(estado)
    return g, choque

def atribucion(g, choque, umbral, antes_, despues_, L=15):
    nivel = con = 0
    for t in range(40, len(g) - L - 40):
        if g[t] - g[t + L] >= umbral:
            nivel += 1
            con += any(choque[t - antes_: t + L + despues_])
    return nivel, con

print("\nventana de atribucion      % de nivelaciones 'explicadas'")
for a, d, nombre in ((0, -10, "primeros 5 anios"), (0, 0, "los 15 anios"),
                     (10, 0, "desde 10 antes"), (25, 15, "25 antes, 15 despues")):
    N = C = 0
    for s in range(300):
        g, ch = serie(random.Random(1180 + s))
        n, c = atribucion(g, ch, 0.06, a, d)
        N += n; C += c
    print(f"{nombre:26s} {100 * C / N:6.1f}")
```

La primera parte es una advertencia aritmética. Los cinco hogares pierden ingreso, el superior pierde mucho más en proporción y el Gini se desploma. Quien leyera solo el índice registraría una gran nivelación donde hubo una catástrofe generalizada.

La segunda parte es la advertencia inferencial. En estas series los choques se generan con independencia total de la desigualdad, de modo que ninguna nivelación es causada por ellos. Aun así, la proporción de nivelaciones que «coinciden con un choque» crece de forma sostenida al ensanchar la ventana, y con la ventana más generosa la gran mayoría parece tener explicación catastrófica. La lección para un árbitro es directa: **una proporción alta de coincidencias no significa nada sin la proporción esperada bajo la misma regla de atribución**. Como ejercicio, añade un efecto verdadero —resta 0,03 al Gini en el primer año de cada racha de choques— y busca qué ventana discrimina mejor entre el mundo con efecto y el mundo sin él.

## ⚖️ Qué sostiene la evidencia y qué no

Hay una parte de la tesis que está bien plantada. Algunas de las mayores caídas documentadas de la concentración del ingreso o de la riqueza vinieron con catástrofes: las dos guerras mundiales en varios países beligerantes, ciertas revoluciones con expropiación masiva, la Europa posterior a la peste del siglo XIV en las regiones que tienen fuentes. Y también parece firme el reverso: en tiempos estables, la desigualdad no ha tendido a corregirse sola. La versión optimista de la curva de Kuznets no sobrevive a las series disponibles.

Sobre *por qué* nivelaron sabemos menos. Hay evidencia razonable de que la destrucción y desvalorización de activos pesó en la primera mitad del siglo XX, y de que la movilización bélica facilitó gravar a los ricos. Lo difícil es repartir el mérito entre esas palancas, porque actuaron al mismo tiempo, sobre los mismos países.

La discusión de verdad está en la palabra «solo». Que sin alguno de los cuatro jinetes, o sin su amenaza, no haya nivelación sustancial depende de dónde pongas el umbral, cuán ancha sea la ventana y qué aceptes como amenaza. Este último término merece vigilancia, porque si la sombra de una revolución posible cuenta como revolución, casi ninguna reforma queda fuera y la tesis deja de prohibir algo. También se discute el contraejemplo más citado: que el Gini de encuestas cayó en América Latina después de 2000 está bien documentado, pero cuánto cayó la parte alta, una vez que se suman registros tributarios y utilidades retenidas en las empresas, se sabe bastante peor.

Y hay dos lecturas que conviene no sacar de aquí. Nada de esto convierte a la violencia en una herramienta recomendable de redistribución: muchas guerras, colapsos y epidemias no nivelaron, varias nivelaciones se revirtieron en una o dos generaciones y en muchas la mayoría quedó peor en términos absolutos. Tampoco se sigue que la política ordinaria sea impotente, porque por vías pacíficas ha habido mejoras enormes en pobreza, mortalidad infantil y escolarización, que pueden importarle más a la parte baja que el Gini.

Puesto en forma de dictamen: la tesis de magnitud («las mayores compresiones conocidas tienden a ser catastróficas») es recomendable, la de necesidad no está demostrada y la lectura de suficiencia («con catástrofe hay nivelación») es falsa tal como está.

## 🌎 Desde Chile y América Latina

La región es un banco de pruebas privilegiado porque combina desigualdad alta y persistente con relativamente pocas guerras interestatales de movilización total en el siglo XX. Jeffrey Williamson y otros han planteado que una parte de la singularidad latinoamericana consiste precisamente en haberse perdido la gran nivelación que las guerras mundiales y sus secuelas produjeron en los países ricos, una lectura compatible con Scheidel. Pero dentro de la región hay revoluciones con efectos redistributivos grandes, como la cubana, reformas agrarias militares, como la peruana desde 1969, y episodios de compresión y reapertura que no encajan limpiamente en ningún molde.

Chile ofrece una secuencia especialmente útil. La reconstrucción de largo plazo de Javier Rodríguez Weber describe ciclos de aumento y descenso de la desigualdad entre 1850 y 2009, ligados a la economía política, al poder relativo de las élites y a la acción estatal, con una fase de reducción en las décadas centrales del siglo XX y una reversión fuerte bajo la dictadura iniciada en 1973 (Rodríguez Weber, 2017). Obsérvese qué le hace esa secuencia a la tesis. La fase igualadora, con sindicalización, ampliación del electorado y, hacia su final, reforma agraria bajo los gobiernos de Frei Montalva y Allende, ocurrió en buena medida por vías institucionales y en un contexto de movilización social intensa. Y el choque violento mayor del período, el golpe de 1973, **reconcentró**. Un defensor de Scheidel dirá que una contrarrevolución no es una revolución transformadora en su sentido; un crítico dirá que la dirección del efecto de la violencia depende de quién la ejerce, que es exactamente la variable política que la tesis relega.

Para un trabajo de investigación desde Chile, tres tareas son productivas: reconstruir participaciones de la propiedad agraria antes y después de la reforma y la contrarreforma con catastros y roles de avalúos; comparar Gini de encuestas con estimaciones que integren datos tributarios; y examinar terremotos mayores como choques destructivos sin componente bélico, donde la pregunta por el efecto distributivo se cruza con la capacidad estatal estudiada en [C115](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md).

## 🛠️ Taller y ejercicios

**Taller: la búsqueda de casos negativos.** Vas a jugar en dos turnos contra ti. En el primero eres quien defiende la tesis de necesidad: antes de buscar ningún caso, escribe tu definición de nivelación sustancial, tu definición de cada jinete y tu ventana de atribución (cuántos años antes o después puede estar la catástrofe). Cierra esa hoja. En el segundo eres quien quiere derribarla: busca, con fuente, tres candidatos a nivelación sin jinete y tres catástrofes calificadas sin nivelación. Puedes descartar un candidato solo invocando las reglas que escribiste; si necesitas una regla nueva, anótala como modificación *post hoc*, es decir, inventada después de ver el caso. Si lo haces con otras personas, un equipo puede defender y el otro atacar. El producto final es un dictamen de dos páginas con la lista de casos, las modificaciones introducidas y una valoración de cuánto contenido empírico conserva la tesis.

**Ejercicio 1 (básico).** En una muestra, 9 de 10 grandes nivelaciones tuvieron choque y 85 % de todos los períodos tuvieron choque. ¿Qué concluyes sobre la asociación?

<details>
<summary>Solución</summary>

Muy poco. $P(X\mid Y)=0{,}90$ apenas supera la tasa base de $0{,}85$. Con esa frecuencia de choques, se esperarían unas 8,5 coincidencias por azar entre 10 nivelaciones. La cifra de 90 %, presentada sola, suena a confirmación fuerte; frente a la tasa base es casi no informativa.

</details>

**Ejercicio 2 (básico-intermedio).** Calcula el Gini máximo de la frontera de posibilidades para ingreso medio igual a 1,5 veces la subsistencia y para ingreso medio igual a 10 veces la subsistencia. Después interpreta un Gini observado de 0,30 en cada economía.

<details>
<summary>Solución</summary>

Con $\mu/s=1{,}5$, el máximo es $1-1/1{,}5\approx 0{,}333$; con $\mu/s=10$, es $0{,}90$. Un Gini de 0,30 equivale en la primera economía a alrededor del 90 % de lo máximo posible y en la segunda a un tercio. Si un colapso llevara la segunda economía a $\mu/s=1{,}5$, su Gini tendría que caer a 0,333 o menos por pura aritmética.

</details>

**Ejercicio 3 (intermedio).** Con la tabla del ejemplo trabajado, calcula $P(Y_4\mid X)$, $P(Y_4\mid \neg X)$ y la razón de riesgos. Compara con el resultado para $Y_{10}$.

<details>
<summary>Solución</summary>

$P(Y_4\mid X)=12/18\approx 0{,}667$ y $P(Y_4\mid\neg X)=6/22\approx 0{,}273$. La razón de riesgos es aproximadamente $2{,}44$, frente a $8{,}56$ con el umbral de 10 puntos. En este panel ficticio, los choques distinguen mucho mejor las nivelaciones enormes que las moderadas. Ese patrón es compatible con la tesis de magnitud y contrario a la de exclusividad.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una epidemia mata al 40 % de la mitad pobre y al 10 % de la mitad rica de una población donde cada pobre gana 10 y cada rico gana 30. Los ingresos individuales no cambian. Calcula la participación del grupo pobre en la población y en el ingreso antes y después, y explica qué le ocurre a la lectura distributiva.

<details>
<summary>Solución</summary>

Con 50 pobres y 50 ricos, antes los pobres son el 50 % de la población y reciben $500/2000=25\,\%$ del ingreso. Después quedan 30 pobres y 45 ricos: los pobres son el 40 % de la población y reciben $300/1650\approx 18{,}2\,\%$. Ningún superviviente cambió de ingreso. La razón entre la participación en el ingreso y la participación en la población pasa de 0,50 a unos 0,45, y cualquier índice cambiará por composición. Atribuir ese movimiento a una nivelación o a una concentración económica sería un error: hay que comparar con un modelo demográfico explícito.

</details>

**Ejercicio 5 (avanzado).** Un autor responde a todo contraejemplo diciendo que «existía la amenaza de revolución». Diseña una operacionalización de «amenaza» que evite la circularidad y di qué resultado refutaría la tesis ampliada.

<details>
<summary>Solución</summary>

La amenaza debe medirse con información anterior a la reforma e independiente de ella: por ejemplo, ocurrencia de levantamientos armados en países vecinos en los cinco años previos, eventos de protesta por habitante según una fuente definida o evaluaciones de riesgo redactadas antes del episodio. Se fija un umbral y se codifican todos los países-período, no solo los reformistas. La tesis ampliada quedaría refutada en su forma de necesidad si hubiese nivelaciones sustanciales con amenaza por debajo del umbral, y debilitada si la frecuencia de nivelación no aumentara con la amenaza medida.

</details>

## ⚠️ Errores frecuentes

**Invertir el condicional.** «Casi todas las grandes nivelaciones fueron catastróficas» y «las catástrofes suelen nivelar» son proposiciones distintas, y la segunda puede ser falsa siendo la primera verdadera.

**Leer el Gini como bienestar.** Un índice relativo puede mejorar mientras caen el ingreso, la esperanza de vida y la seguridad de todos los grupos. Toda nivelación debe reportarse junto con cambios en niveles.

**Ajustar la ventana caso por caso.** Permitir que la revolución de un episodio haya ocurrido veinte años antes y la de otro cinco años después garantiza coincidencias. La ventana se fija una vez.

**Ignorar la endogeneidad del choque.** Si la desigualdad alta eleva el riesgo de revolución o de colapso, comparar antes y después mezcla efecto causal, selección y regresión a la media.

**Tratar la tesis como normativa.** Scheidel describe y explica; no recomienda catástrofes. Criticar la proposición empírica atribuyéndole una preferencia moral es atacar a un adversario inexistente.

**Refutar con un solo indicador de encuesta.** El error simétrico del entusiasta de las vías pacíficas es presentar una caída del Gini de encuestas como contraejemplo decisivo sin examinar qué ocurrió en el 1 % superior.

## ✅ Autoevaluación y rúbrica

Alguien en la sobremesa suelta: «la historia demuestra que solo una guerra baja la desigualdad». Comprueba si ya tienes con qué contestarle, escribiendo tu respuesta a cada una:

1. ¿Qué diferencia lógica hay entre la tesis de magnitud y la tesis de exclusividad, y qué evidencia refuta cada una?
2. ¿Por qué hace falta la tasa base de choques para interpretar $P(X\mid Y)$?
3. ¿En qué se distingue la explicación de la compensación fiscal de la explicación por destrucción de activos, y qué predicción las separa?
4. ¿Cómo puede una epidemia cambiar la desigualdad medida sin cambiar el ingreso de ningún superviviente?
5. ¿Qué hace el caso chileno del siglo XX con la idea de que la violencia nivela?
6. Vuelve al umbral que anotaste en el caso de apertura. ¿Qué habrías concluido con un umbral dos veces mayor y con uno dos veces menor?

El dictamen del taller se evalúa así:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Definiciones previas | 25 % | Umbrales implícitos | Umbrales y ventana explícitos | Incluye grilla de sensibilidad |
| Uso de tasas base | 20 % | Solo episodios positivos | Calcula ambos condicionales | Construye una distribución nula |
| Medición | 20 % | Un índice sin fuente | Distingue indicadores | Trata composición, cobertura y nivel |
| Casos negativos | 20 % | Ninguno | Al menos tres con fuente | Explica qué variable institucional los distingue |
| Calibración del veredicto | 15 % | Acepta o rechaza en bloque | Separa proposiciones | Declara qué dato nuevo lo haría cambiar |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Condición necesaria y condición suficiente son cosas distintas.
> - Si guerras y epidemias son muy frecuentes, que coincidan con la nivelación dice poco.
> - Elegir solo casos donde bajó la desigualdad sesga la prueba.
> - Umbrales y ventanas de tiempo se fijan antes de mirar los casos.
> - Un índice de desigualdad puede bajar mientras todos están peor.
>
> **Si te quedas con una sola idea:** que casi todas las grandes nivelaciones hayan sido catastróficas no significa que las catástrofes suelan nivelar.
>
> 💡 **Tip:** Cuando te enredes, escribe la frase al revés y fíjate si sigue siendo cierta.
>
> 💡 **Tip:** Ante cada caso de nivelación, pregunta también qué pasó con el nivel de vida.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Scheidel, W. (2017). *The Great Leveler: Violence and the History of Inequality from the Stone Age to the Twenty-First Century*. Princeton University Press. — Objeto de la auditoría. Leer primero la introducción y la parte dedicada a vías alternativas, preguntando qué caso le haría retirar la tesis.
- Kuznets, S. (1955). *Economic growth and income inequality*. American Economic Review. — La conjetura contra la que se escribe gran parte del debate. Leer prestando atención a las cautelas del propio autor sobre sus datos.
- Atkinson, A. B., Piketty, T., Saez, E. (2011). *Top incomes in the long run of history*. Journal of Economic Literature. — Síntesis de las series tributarias de ingresos superiores. Empezar por la discusión metodológica sobre qué capturan.
- Piketty, T. (2014). *Capital in the Twenty-First Century*. Harvard University Press. — Choques y política en la compresión del siglo XX. Leer la parte sobre la estructura de la desigualdad preguntando cuánto se atribuye a cada factor.
- Milanovic, B. (2016). *Global Inequality: A New Approach for the Age of Globalization*. Harvard University Press. — Fuerzas malignas y benignas de reducción de la desigualdad. Leer primero el capítulo sobre desigualdad dentro de los países.
- Alfani, G. (2021). *Economic inequality in preindustrial times: Europe and beyond*. Journal of Economic Literature. — Estado de la evidencia preindustrial, con la peste como caso central. Leer preguntando por qué epidemias comparables tuvieron efectos distintos.
- Scheve, K., Stasavage, D. (2016). *Taxing the Rich: A History of Fiscal Fairness in the United States and Europe*. Princeton University Press. — La rival política más precisa. Empezar por la exposición del argumento de compensación.
- Albertus, M. (2015). *Autocracy and Redistribution: The Politics of Land Reform*. Cambridge University Press. — Reforma agraria y configuración de élites, con fuerte contenido latinoamericano. Leer primero el marco teórico.
- Lindert, P. H., Williamson, J. G. (2016). *Unequal Gains: American Growth and Inequality since 1700*. Princeton University Press. — Explicación multicausal de tres siglos en un país. Leer los capítulos sobre la compresión del siglo XX.
- López-Calva, L. F., Lustig, N. (2010). *Declining Inequality in Latin America: A Decade of Progress?*. Brookings Institution Press. — Volumen colectivo sobre la caída posterior a 2000. Leer el capítulo de síntesis con la pregunta de qué ocurre en la parte alta.
- Rodríguez Weber, J. E. (2017). *Desarrollo y desigualdad en Chile (1850-2009): historia de su economía política*. Centro de Investigaciones Diego Barros Arana. — Serie larga e interpretación política para Chile. Leer primero las fases de mediados del siglo XX y posterior a 1973.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C117 · Orígenes coloniales del desarrollo: Acemoglu, Johnson, Robinson y Albouy](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C119 · ¿Ha disminuido la violencia? Pinker, Cirillo y Taleb y sus críticos →](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
