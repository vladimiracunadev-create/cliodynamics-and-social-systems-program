<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C023 · Panel y efectos fijos](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C077 · Inferencia bayesiana para datos históricos escasos →](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C024 · Series temporales y validación

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — los principios de validación temporal y de prevención de fugas están bien establecidos; su aplicación a series históricas cortas deja márgenes amplios de incertidumbre.

![Validación con ventana expansiva: en cada fila el modelo aprende solo con los años anteriores, pronostica el siguiente y el resto permanece tapado.](../../assets/diagramas/clases/C024.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De lo que significa de verdad anticipar. Es fácil explicar el pasado cuando ya sabes cómo terminó; lo difícil es decir algo útil parado antes, con lo que se sabía entonces. La clase te enseña a probar un modelo con años que nunca vio.
>
> **Piénsalo así.** Cualquiera acierta los resultados de la liga si le pasas el diario del lunes. Para saber si tu amigo entiende de fútbol, tiene que pronosticar el viernes, y además ganarle a alguien que simplemente dice «va a ganar el puntero».
>
> **Al terminar vas a poder** evaluar un pronóstico en orden temporal, compararlo con una regla simple y detectar cuándo se coló información del futuro.
<!-- /intro -->

## 🏛️ Caso de apertura

Un equipo ficticio presenta un sistema de alerta temprana de motines para una provincia sintética. Ha reunido ciento veinte años de datos de treinta villas, con precios, población, clima y registros de protesta, y ha entrenado un clasificador. El resumen anuncia un 91 % de acierto en datos de prueba.

Haz cuatro preguntas antes de impresionarte.

Primera: ¿con qué frecuencia hay motín? Si en el 90 % de los años-villa no lo hay, la regla «nunca habrá motín» acierta el 90 %. El sistema mejora en un punto a quien no hace nada.

Segunda: ¿cómo se separaron los datos de prueba? Resulta que se sortearon al azar el 20 % de los años-villa. Eso significa que para «predecir» Trigales en 1764, el modelo se entrenó con Trigales en 1763 y en 1765, y con la villa de al lado en 1764. Conocía el futuro y conocía el mismo episodio.

Tercera: ¿qué variables entraron? Una de ellas es el precio máximo del año agrícola. Pero el máximo se alcanzó, en varios casos, *después* del motín. Otra es un índice de «tensión social» codificado por asistentes a partir de crónicas; los asistentes leyeron crónicas escritas por gente que sabía que hubo motín.

Cuarta: ¿cómo se normalizaron los precios? Restando la media del período completo. La media del período completo contiene el siglo entero, incluido lo que aún no había pasado.

Ninguna de las cuatro cosas requiere mala fe, y cada una infla el resultado. Ward, Greenhill y Bakke hicieron un diagnóstico relacionado para una literatura real, la de los determinantes de la guerra civil: modelos con variables estadísticamente muy significativas resultaban ser malos pronosticadores fuera de muestra (Ward, Greenhill y Bakke, 2010). Y Kapoor y Narayanan documentaron que la fuga de información ha afectado a cientos de artículos de ciencia basada en aprendizaje automático, en numerosas disciplinas (Kapoor y Narayanan, 2023).

## 🎯 Propósito

Vuelve a mirar la pregunta que organiza todo el bloque: ¿*anticipa* el precio del trigo los motines de subsistencia? El verbo importante es «anticipar». Hasta ahora medimos asociaciones dentro de una muestra ya cerrada, con todos los años a la vista. Anticipar es otra cosa: significa que alguien situado en el otoño de 1764, con la información que había en el otoño de 1764 y ninguna más, habría podido decir algo útil sobre la primavera de 1765. El sistema del caso de apertura no pasa esa prueba, aunque presuma de un 91 %.

Esta clase convierte esa exigencia en un procedimiento. Evalúas el modelo con años que no vio, en el orden en que ocurrieron, frente a un adversario sencillo que cualquiera habría podido usar y con una métrica fijada de antemano. Dicho así parece obvio, pero en la práctica el futuro se filtra hacia el pasado por una docena de rendijas. Puede ser un promedio calculado con toda la serie, o una variable que un cronista escribió cuando ya conocía el desenlace, y el resultado son modelos que «predicen» admirablemente lo que ya sabían.

Al terminar podrás describir cuánto se parece cada año al anterior en una serie (su persistencia), construir líneas de base, ejecutar una validación en la que el modelo solo ve el pasado, y calcular un puntaje de Brier, que mide qué tan buenas son unas probabilidades anunciadas. Podrás también auditar un artículo en busca de fugas de información. Es la última de las seis clases de herramientas generales del bloque, y con ella puedes redactar la primera versión del análisis preregistrado, con línea de base, validación temporal y sección de amenazas, que se te pide para dar el bloque por cerrado.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Describir** la dependencia temporal de una serie mediante su función de autocorrelación y reconocer una serie que vaga.
2. **Distinguir** ajuste dentro de muestra, validación cruzada aleatoria y evaluación fuera de muestra con origen móvil.
3. **Construir** líneas de base adecuadas: persistencia, media histórica y frecuencia climatológica.
4. **Calcular** error absoluto medio y puntaje de Brier, y expresar el desempeño como habilidad respecto de una línea de base.
5. **Detectar** al menos cinco formas de fuga de información en un diseño histórico.
6. **Explicar** qué afirma y qué no afirma un contraste de causalidad de Granger.
7. **Programar** una validación con ventana expansiva y medir cuánto exagera una validación mal hecha.

**Prerrequisitos:** correlación y covarianza ([C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)), probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)). La distinción entre explicar y predecir se introdujo en [C005](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md).

## 🧩 Conceptos clave

**Autocorrelación.** Si el año pasado fue caro, ¿es más probable que este también lo sea? Cuando la respuesta es sí, la serie tiene autocorrelación: se parece a sí misma desplazada en el tiempo. Se mide como $\rho_k=\operatorname{corr}(y_t,y_{t-k})$, la correlación entre cada año y el que está $k$ años antes. No es lo mismo que una coincidencia entre dos años lejanos que tienen el mismo precio: la autocorrelación es un parecido sistemático a lo largo de toda la serie.

**Estacionariedad.** Una serie es estacionaria cuando su comportamiento no depende del momento en que la mires: oscila alrededor de un mismo nivel, con una amplitud parecida. En su versión débil se pide media y varianza constantes, y que las autocovarianzas dependan solo del rezago. Un precio nominal con inflación secular no lo es, porque su media de 1790 no es la de 1710. Importa porque muchas herramientas suponen estacionariedad sin decirlo.

**Línea de base.** Antes de aplaudir un modelo, ¿contra qué lo comparas? La línea de base es un método de pronóstico deliberadamente simple que sirve de vara de medir. La persistencia pronostica el último valor observado («mañana como hoy»); la climatología pronostica la frecuencia o la media histórica conocida hasta la fecha. Comparar un modelo con una moneda al aire cuando el evento ocurre uno de cada diez años es elegir un adversario inválido, porque casi cualquier cosa lo supera.

**Validación con origen móvil.** Es una evaluación que imita al pronosticador real: para cada año de prueba, ajustas el modelo solo con lo anterior, pronosticas ese año y avanzas el punto de corte. Se puede ajustar con todo lo anterior (ventana expansiva) o con los últimos $w$ períodos (ventana móvil). Partir la serie una vez al azar no cuenta, aunque haya un conjunto llamado «prueba».

**Fuga de información.** Es cuando algo que no habría estado disponible en el momento del pronóstico se cuela en el entrenamiento o en los predictores. La señal de que existe es que el valor de alguna variable, transformación o decisión para el año $t$ cambia si alteras datos posteriores a $t$. No es fuga, en cambio, usar la cosecha de agosto para pronosticar los motines de la primavera siguiente, si la cosecha ya era conocida entonces.

**Puntaje de habilidad.** Dice cuánto mejora un método respecto de la línea de base en alguna métrica de error: $1-E_{\text{modelo}}/E_{\text{base}}$. Vale 0 si iguala a la base, 1 si es perfecto y es negativo si es peor. Informar solo el error del modelo no basta, porque no sabes si la serie era fácil o difícil.

## 📖 Desarrollo

### Origen intelectual: pronosticar como disciplina

El análisis moderno de series temporales se consolidó alrededor de la idea de describir una serie por su dependencia respecto de su propio pasado y de choques aleatorios. El libro de George Box y Gwilym Jenkins organizó esa idea en un ciclo de trabajo, identificar, estimar, diagnosticar y pronosticar, que sigue estructurando la enseñanza (Box y Jenkins, 1970). Su heredero didáctico más accesible hoy es el manual de Hyndman y Athanasopoulos (Hyndman y Athanasopoulos, 2018), que insiste desde el comienzo en líneas de base y evaluación fuera de muestra.

En paralelo, la meteorología había resuelto el problema de evaluar pronósticos probabilísticos de manera rutinaria, porque recibía el veredicto todos los días. Glenn Brier propuso en 1950 una medida cuadrática del error para probabilidades anunciadas sobre eventos (Brier, 1950). Es la métrica natural para nuestra pregunta, cuyo resultado es un evento: hubo motín o no lo hubo.

La historia cuantitativa llega a esta tradición con una desventaja estructural. El meteorólogo tiene miles de días. Nosotros tenemos, con suerte, unas decenas de episodios. Y el historiador conoce el final antes de empezar, de modo que respetar el orden del tiempo es algo que tiene que imponerse a sí mismo.

### La dinámica de una serie

Antes de validar nada, conviene saber qué clase de serie se tiene. El modelo más simple con memoria es el autorregresivo de orden uno, que dice que el valor de hoy es una fracción del de ayer más una sorpresa:

$$
y_t=c+\phi y_{t-1}+u_t,
$$

con $u_t$ ruido sin estructura. Si $|\phi|<1$, la serie es estacionaria: después de un choque vuelve hacia su media $c/(1-\phi)$, tanto más despacio cuanto mayor sea $\phi$. Su autocorrelación en el rezago $k$ es $\phi^k$. Un choque tarda en reducirse a la mitad $\ln(0{,}5)/\ln(\phi)$ períodos: un año si $\phi=0{,}5$, unos seis años y medio si $\phi=0{,}9$.

Si $\phi=1$, la serie es una caminata aleatoria: no vuelve a ninguna parte, su varianza crece con el tiempo y el mejor pronóstico del nivel futuro es el nivel actual. Dickey y Fuller estudiaron la distribución de los estimadores en ese caso límite y con ello dieron la base de los contrastes de raíz unitaria (Dickey y Fuller, 1979). Con las longitudes habituales en historia, esos contrastes tienen poca capacidad para distinguir $\phi=0{,}95$ de $\phi=1$, de modo que no deben tratarse como oráculos.

La consecuencia práctica es doble. Para series muy persistentes, la persistencia («mañana como hoy») será una línea de base feroz, y un modelo con $R^2$ de 0,95 puede no superarla. Y para eventos raros, la línea de base relevante es la frecuencia histórica.

### Tres maneras de evaluar, una correcta para esta pregunta

El **ajuste dentro de muestra** mide cuán bien reproduce el modelo los datos con los que fue estimado. Mejora siempre al añadir parámetros. No informa sobre anticipación.

La **validación cruzada aleatoria** parte los datos en pliegues al azar, entrena con todos menos uno y evalúa en el restante. Es adecuada cuando las observaciones son intercambiables. En series temporales permite interpolar: el modelo aprende de los vecinos futuros del año que debe pronosticar. La prohibición, sin embargo, no es absoluta. Bergmeir y Benítez encontraron poco daño práctico con series estacionarias y recomendaron una validación cruzada por bloques (Bergmeir y Benítez, 2012), y Bergmeir, Hyndman y Koo mostraron después que la validación cruzada habitual es válida para modelos puramente autorregresivos con errores no correlacionados (Bergmeir, Hyndman y Koo, 2018). Con tendencias, quiebres o predictores persistentes, que es el caso histórico normal, el daño puede ser grande.

La **evaluación con origen móvil** reproduce la situación del pronosticador. Leonard Tashman revisó sus variantes y recomendaciones: cuántos orígenes usar, si reestimar en cada uno, ventana fija o expansiva, cómo agregar errores de distintos horizontes (Tashman, 2000). Es la que corresponde a la pregunta del bloque.

```mermaid
flowchart TD
    A["Serie completa ordenada en el tiempo"] --> B["Reservar el tramo final sin mirarlo"]
    B --> C["Fijar la métrica y las líneas de base"]
    C --> D["Origen t: usar solo datos hasta t menos 1"]
    D --> E["Calcular las transformaciones solo con esos datos"]
    E --> F["Ajustar el modelo y las líneas de base"]
    F --> G["Pronosticar t y guardar el pronóstico"]
    G --> H{"¿Quedan años?"}
    H -->|Sí| I["Avanzar el origen un año"]
    I --> D
    H -->|No| J["Comparar errores y calcular la habilidad"]
    J --> K["Informar por episodio y por subperíodo"]
```

El recuadro que más se olvida es el quinto. Medias, desviaciones, umbrales de «año caro», imputaciones y selección de variables deben recalcularse **dentro** de cada origen, con lo conocido hasta entonces.

### Métricas

Para una magnitud continua, como el precio del año próximo, la métrica más legible es el error absoluto medio:

$$
\mathrm{MAE}=\frac{1}{n}\sum_{t=1}^{n}|y_t-\hat{y}_t|,
$$

en las unidades de la serie: «nos equivocamos en promedio por 3,2 reales».

Para un evento con probabilidad anunciada $f_t$ y resultado $o_t\in\{0,1\}$, el puntaje de Brier es

$$
\mathrm{BS}=\frac{1}{n}\sum_{t=1}^{n}(f_t-o_t)^2.
$$

Vale 0 para un pronosticador perfecto. Tiene una propiedad valiosa: es una regla propia, es decir, la mejor estrategia para quien quiere minimizarlo es anunciar la probabilidad en la que realmente cree. El porcentaje de acierto carece de esa propiedad y premia redondear toda probabilidad a 0 o a 1.

El Brier solo se interpreta frente a una base. Si el evento ocurre el 10 % de las veces, anunciar siempre 0,10 da un Brier de 0,09, que suena excelente. La habilidad,

$$
\mathrm{BSS}=1-\frac{\mathrm{BS}_{\text{modelo}}}{\mathrm{BS}_{\text{base}}},
$$

descuenta esa facilidad. Y conviene acompañarla de una tabla de calibración: de los años en que se anunció alrededor de 30 %, ¿en qué fracción hubo motín?

### Catálogo de fugas

Para material histórico, las fugas más frecuentes son siete. Léelas como una lista de control: cada una es una pregunta que le harás a tu propio trabajo.

1. **Fuga por transformación.** Normalizar, quitar tendencia o fijar umbrales con la serie completa.
2. **Fuga por calendario.** Usar un predictor «anual» cuyo valor se determinó en parte después del evento, como el precio máximo o el promedio del año.
3. **Fuga por fuente.** Usar variables codificadas desde relatos escritos con conocimiento del desenlace. Es la más específica de la historia y la más difícil de eliminar.
4. **Fuga por revisión.** Usar una reconstrucción moderna (un índice de PIB, una serie de población interpolada entre censos) que incorpora información posterior. Una interpolación entre los censos de 1760 y 1780 sabe en 1765 cuánta gente habría en 1780.
5. **Fuga por episodio compartido.** En paneles, poner en entrenamiento villas que se amotinaron en el mismo episodio que la villa de prueba. La partición debe hacerse por tiempo, y a veces por tiempo y región.
6. **Fuga por selección de muestra.** Incluir solo polidades o villas que sobrevivieron, o que llegaron a tener archivo, condiciona por el futuro.
7. **Fuga por iteración.** Evaluar en el tramo de prueba, no gustar del resultado, cambiar el modelo y volver a evaluar. A la quinta vuelta, el tramo de prueba es tramo de entrenamiento.

Para cada predictor puedes aplicar una prueba simple: *¿qué persona, en qué fecha, podría haber escrito este número en un papel?* Si no hay respuesta, hay fuga.

### Anticipación y causalidad de Granger

La econometría tiene un contraste cuyo nombre promete más de lo que da. Clive Granger definió que $x$ «causa» $y$ si el pasado de $x$ mejora el pronóstico de $y$ una vez que se ha usado el pasado de $y$ (Granger, 1969). Es exactamente una afirmación de **contenido predictivo incremental**, y es una buena formalización del verbo de nuestra pregunta.

No es causalidad en el sentido de intervención. Si los comerciantes acaparan porque temen desórdenes, el precio anticipará los motines y pasará el contraste, aunque bajar el precio por decreto no hubiese evitado nada. Y si una tercera variable, como una mala cosecha observada antes en el campo que en el mercado, mueve ambas series con distinto rezago, también. La manera sana de usarlo es llamarlo por lo que es y reservar el lenguaje causal para diseños como los de [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md).

### Pocos episodios, mucha varianza

Queda una última dificultad, propia de nuestro material. Aunque la serie tenga ochenta años de prueba, si contiene cuatro episodios de protesta, el desempeño medido depende enormemente de cómo le fue al modelo en esos cuatro años. Un solo acierto puede llevar la habilidad de negativa a muy positiva.

Por eso el informe de validación histórica debe incluir tres cosas que en otros campos serían opcionales: el número de eventos positivos en el tramo de prueba, la habilidad recalculada dejando fuera cada episodio y la lista de pronósticos individuales, año por año. Con pocos eventos, la tabla completa cabe en media página y es más informativa que cualquier resumen.

## 🧮 Ejemplo trabajado

![Seis pronósticos probabilísticos de motín comparados con la base de 0,30: la habilidad de Brier es 0,29 y cae a -0,01 al quitar el año 3.](../../assets/diagramas/clases/C024-ejemplo.svg)

Un modelo **ficticio** ha producido, con origen móvil, probabilidades de motín para seis años de prueba en Trigales, usando en cada caso solo el precio de otoño y la información anterior. La línea de base es la frecuencia climatológica, que en el tramo de entrenamiento era 0,30.

| Año | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Probabilidad del modelo $f_t$ | 0,10 | 0,20 | 0,70 | 0,30 | 0,40 | 0,60 |
| Probabilidad de la base | 0,30 | 0,30 | 0,30 | 0,30 | 0,30 | 0,30 |
| ¿Hubo motín? $o_t$ | 0 | 0 | 1 | 0 | 1 | 0 |

**Paso 1. Errores cuadráticos del modelo.** Año por año, $(f_t-o_t)^2$ vale 0,01, 0,04, 0,09, 0,09, 0,36 y 0,36. La suma es 0,95 y

$$
\mathrm{BS}_{\text{modelo}}=\frac{0{,}95}{6}\approx 0{,}158.
$$

**Paso 2. Errores cuadráticos de la base.** Los cuatro años sin motín aportan $0{,}30^2=0{,}09$ cada uno y los dos años con motín aportan $0{,}70^2=0{,}49$. La suma es $0{,}36+0{,}98=1{,}34$ y

$$
\mathrm{BS}_{\text{base}}=\frac{1{,}34}{6}\approx 0{,}223.
$$

**Paso 3. Habilidad.**

$$
\mathrm{BSS}=1-\frac{0{,}158}{0{,}223}\approx 0{,}29.
$$

El modelo reduce el error cuadrático en un 29 % respecto de anunciar siempre la frecuencia histórica. Es un resultado que se publicaría con gusto.

**Paso 4. Mirar los pronósticos uno por uno.** El año 3 recibió 0,70 y hubo motín: gran acierto. El año 6 recibió 0,60 y no hubo: falsa alarma. El año 5 recibió 0,40 y hubo: apenas por encima de la base. La habilidad parece descansar en el año 3.

**Paso 5. Dejar fuera el año 3.** Con los cinco años restantes, el modelo suma $0{,}95-0{,}09=0{,}86$ y su Brier es 0,172. La base suma $1{,}34-0{,}49=0{,}85$ y su Brier es 0,170. La habilidad pasa a

$$
\mathrm{BSS}^{(-3)}=1-\frac{0{,}172}{0{,}170}\approx -0{,}01.
$$

Sin ese año, el modelo no es mejor que la frecuencia histórica. Toda la habilidad era un episodio.

**Paso 6. Preguntar por ese episodio.** La siguiente pregunta es de archivo: ¿qué sabía el modelo sobre el año 3? Si el precio de otoño de ese año fue excepcional y estaba documentado en octubre, el acierto es legítimo, aunque sea uno. Si el «precio de otoño» proviene de un expediente abierto a raíz del motín, es una fuga por fuente y el resultado desaparece.

**Paso 7. Redactar.** «En seis años ficticios de prueba con dos motines, el modelo obtiene una habilidad de Brier de 0,29 frente a la climatología. La habilidad depende por completo de un episodio (excluido, $-0{,}01$). El resultado es compatible con capacidad de anticipar carestías severas y con un acierto aislado; se requieren más episodios para distinguir ambas cosas».

## 💻 Práctica en código

El programa construye un precio sintético que es una caminata aleatoria, es decir, **esencialmente impredecible más allá de su último valor**, y compara tres evaluaciones de un mismo método, el promedio de los vecinos más cercanos en el tiempo. La primera parte los años en prueba y entrenamiento al azar, permitiendo que entre los vecinos haya años futuros. La segunda usa origen móvil. La tercera es la línea de base de persistencia. Después muestra una fuga por transformación en la definición de «año caro».

```python
import random
import statistics as st

rng = random.Random(24)
R, n, corte = 300, 160, 100
mae = {"cruzada aleatoria": [], "origen movil": [], "persistencia": []}

for _ in range(R):
    p, s = [], 20.0
    for _ in range(n):
        s += rng.gauss(0, 1)
        p.append(s)

    def vecinos(t, disponibles, k=2):
        cerca = sorted(disponibles, key=lambda j: abs(j - t))[:k]
        return st.fmean(p[j] for j in cerca)

    indices = list(range(n))
    rng.shuffle(indices)
    prueba, entreno = indices[:60], indices[60:]
    mae["cruzada aleatoria"].append(
        st.fmean(abs(p[t] - vecinos(t, entreno)) for t in prueba))
    mae["origen movil"].append(
        st.fmean(abs(p[t] - vecinos(t, range(t))) for t in range(corte, n)))
    mae["persistencia"].append(
        st.fmean(abs(p[t] - p[t - 1]) for t in range(corte, n)))

print("precio que es una caminata aleatoria, error absoluto medio")
base = st.fmean(mae["persistencia"])
for nombre, v in mae.items():
    m = st.fmean(v)
    print(f"  {nombre:<18} MAE = {m:5.2f}   habilidad frente a persistencia = {1 - m / base:+.2f}")

# Fuga por transformacion: umbral de "año caro" con la serie completa
precio = [15 + 0.08 * t + rng.gauss(0, 2) for t in range(120)]
global_ = st.median(precio)
caros_fuga = caros_ok = 0
for t in range(10, 50):
    caros_fuga += precio[t] > 1.10 * global_
    caros_ok += precio[t] > 1.10 * st.median(precio[:t])
print("\naños 10 a 49 clasificados como caros (serie con tendencia)")
print(f"  umbral con la mediana de los 120 años:  {caros_fuga:2d} de 40")
print(f"  umbral con la mediana conocida en t:    {caros_ok:2d} de 40")
```

Lee la primera tabla. La validación cruzada aleatoria atribuye al método una habilidad positiva frente a la persistencia, modesta pero imposible: parece que hemos aprendido a pronosticar una caminata aleatoria, algo que no se puede hacer. El mismo método evaluado con origen móvil es peor que la persistencia. La diferencia entre ambas filas es íntegramente futuro filtrado: en la partición aleatoria, uno de los vecinos suele ser el año siguiente.

La segunda parte ilustra la fuga más inocente. Con un precio que tiende a subir, un observador situado en los primeros cincuenta años habría considerado caros unos cuantos de ellos, comparados con lo que conocía. Calculado el umbral con la mediana de todo el período, esos mismos años parecen baratos, porque se los compara con precios que aún no existían. Un modelo de motines entrenado con esa variable aprendería una relación que nadie pudo haber usado.

Tres extensiones. Sube $k$ de 2 a 10 y observa cómo cambian ambas evaluaciones. Sustituye la caminata por un proceso autorregresivo con coeficiente 0,5 y verifica que entonces la persistencia deja de ser la línea de base más exigente. Y agrega una tercera fuga deliberada: un predictor igual al motín del año más una cantidad grande de ruido, «codificado a partir de crónicas», y mide cuánta habilidad aporta.

## ⚖️ Qué sostiene la evidencia y qué no

Lo que mejor sabemos es de método. El desempeño dentro de muestra, y el que se obtiene con particiones que dejan usar información futura, puede exagerar de manera drástica la capacidad de anticipar; eso se demuestra por simulación y está documentado en varias literaturas aplicadas. De ahí sale una regla que no admite excepciones: todo desempeño predictivo se informa frente a una línea de base simple y diciendo cuántos eventos se evaluaron.

Con algo menos de firmeza podemos decir que la significación estadística de una variable es una mala guía de su valor predictivo. El trabajo de Ward, Greenhill y Bakke lo muestra con modelos influyentes de guerra civil, aunque el tamaño de la brecha depende del problema.

Donde hay discusión es en cuánto vale la predicción fuera de muestra para juzgar explicaciones históricas. Una posición sostiene que una teoría que no anticipa nada no ha mostrado que entienda el fenómeno. Otra responde que muchos mecanismos verdaderos operan sobre sucesos tan contingentes que su capacidad predictiva será baja sin que eso los refute. Las dos tienen casos a favor. El pronóstico estructural-demográfico para Estados Unidos, que se estudia en [C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md), es un lugar natural para discutirlo.

Hay dos conclusiones que estos resultados no autorizan. Superar la validación temporal no demuestra causalidad, porque un indicador adelantado puede anticipar muy bien sin ser una palanca. Y un modelo validado en un período no tiene por qué seguir valiendo en otro: la validación estima el desempeño en condiciones parecidas a las del tramo de prueba, y un cambio de régimen comercial, fiscal o político puede romper la relación.

## 🌎 Desde Chile y América Latina

La región ofrece material inmejorable para pensar quiebres. Chile pasó en el siglo XX por regímenes de inflación muy distintos, desde décadas de inflación persistente hasta la explosión de los primeros años setenta y la estabilización de los noventa. Un modelo de la relación entre precios y conflictividad estimado con 1940-1970 y evaluado en 1971-1975 se enfrenta a valores del predictor fuera de todo rango de entrenamiento y a un cambio radical en las reglas de acción y de registro de la protesta. Su fracaso no diría mucho sobre la teoría, y su éxito tampoco. Con las series de Díaz, Lüders y Wagner (Díaz, Lüders y Wagner, 2016) es un ejercicio valioso estimar la persistencia de la inflación por subperíodos y ver cuánto cambia $\phi$.

La fuga por revisión tiene aquí una versión clara. Muchas series históricas latinoamericanas de producto o de población son reconstrucciones posteriores, que interpolan entre censos o empalman bases contables. Son excelentes para describir el pasado y peligrosas como predictores en un ejercicio de anticipación, porque ningún contemporáneo conoció esos números. Cuando se usen, hay que decir que la evaluación es «con información reconstruida» y no «en tiempo real».

Y hay una versión política de la fuga por fuente. La medición contemporánea puede estar intervenida en tiempo real, como mostró Cavallo para la inflación oficial argentina posterior a 2007 (Cavallo, 2013). Un pronosticador honesto de protesta en esos años debía elegir entre la serie oficial, disponible y sesgada, y medidas alternativas que no siempre existían cuando se habrían necesitado. La pregunta «¿qué podía saberse entonces?» incluye «¿qué se estaba ocultando entonces?».

Para el período colonial, la fuga por fuente es la dominante. Buena parte de lo que se sabe sobre precios en vísperas de tumultos proviene de informes levantados *por causa* de los tumultos. La regla de trabajo es construir el predictor con fuentes rutinarias, como cuentas de abasto llevadas todos los años, y usar los expedientes del desorden solo para codificar el resultado.

## 🛠️ Taller y ejercicios

**Taller: el protocolo del bloque, versión uno.** Toma el preregistro de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) y la tabla de [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) y redacta un protocolo de dos páginas para evaluar si el precio de otoño anticipa los motines de la primavera siguiente en un panel sintético de treinta villas. Debe contener: definición del evento; predictores con la fecha en que cada uno era conocible; tramo de desarrollo y tramo de prueba; esquema de origen móvil; dos líneas de base; métrica; análisis dejando fuera cada episodio; y sección de amenazas con las siete fugas del catálogo marcadas como descartada, mitigada o abierta. Déjalo reposar un día y reléelo como si lo hubiera escrito otra persona: busca una fuga que no habías visto. Si lo haces con otras personas, intercámbienlo y que cada una intente encontrar esa fuga en el de la otra. Volverás a este documento al final del bloque.

**Ejercicio 1 (básico).** Los precios observados en cuatro años fueron 20, 24, 23 y 30, y el precio del año anterior al primero fue 19. Calcula el MAE del pronóstico de persistencia. Un modelo pronosticó 21, 22, 25 y 24. ¿Cuál es su habilidad respecto de la persistencia?

<details>
<summary>Solución</summary>

La persistencia pronostica 19, 20, 24 y 23, con errores absolutos 1, 4, 1 y 7, y MAE de $13/4=3{,}25$ reales. El modelo tiene errores 1, 2, 2 y 6, con MAE de $11/4=2{,}75$. Su habilidad es $1-2{,}75/3{,}25\approx 0{,}15$: reduce el error en un 15 %. Con cuatro años, esa cifra no permite ninguna conclusión firme.

</details>

**Ejercicio 2 (básico-intermedio).** Un pronosticador anuncia siempre probabilidad 0,10 en veinte años, de los cuales dos tuvieron motín. Otro anuncia 0 siempre. Calcula porcentaje de acierto (umbral 0,5) y puntaje de Brier de ambos.

<details>
<summary>Solución</summary>

Ambos clasifican todos los años como «sin motín» y aciertan 18 de 20, el 90 %. El Brier del primero es $(18\cdot 0{,}01+2\cdot 0{,}81)/20=1{,}80/20=0{,}09$. El del segundo es $2\cdot 1/20=0{,}10$. El porcentaje de acierto no los distingue; el Brier premia al que anuncia la frecuencia verdadera.

</details>

**Ejercicio 3 (intermedio).** Clasifica cada caso según el catálogo de fugas: (a) se usa la población de 1765 interpolada entre los padrones de 1755 y 1778; (b) se eligen las variables del modelo por su correlación con los motines en toda la serie y después se hace origen móvil; (c) se incluyen solo las villas cuyo archivo municipal se conserva hoy; (d) se usa el precio promedio de enero a diciembre para pronosticar motines de abril.

<details>
<summary>Solución</summary>

(a) Fuga por revisión: la interpolación usa el padrón de 1778. (b) Fuga por transformación o por iteración: la selección de variables es parte del modelo y se hizo con datos futuros; debe repetirse dentro de cada origen o limitarse al tramo de desarrollo. (c) Fuga por selección de muestra: la conservación del archivo ocurrió después y puede depender de la conflictividad. (d) Fuga por calendario: el promedio incluye de mayo a diciembre, posterior al evento.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una serie sigue un proceso autorregresivo con $\phi=0{,}8$. ¿En cuántos años se reduce a la mitad el efecto de una mala cosecha? ¿Cuál es la autocorrelación a cinco años? ¿Qué implica para un intento de pronosticar el precio con cinco años de anticipación?

<details>
<summary>Solución</summary>

La vida media es $\ln(0{,}5)/\ln(0{,}8)\approx 3{,}1$ años. La autocorrelación a cinco años es $0{,}8^5\approx 0{,}33$, y la fracción de varianza que el valor actual permite anticipar a ese horizonte es su cuadrado, alrededor de 0,11. A un año esa fracción era 0,64. A cinco años, un pronóstico basado en el precio actual será poco mejor que pronosticar la media histórica.

</details>

**Ejercicio 5 (avanzado).** En un mundo sintético, una mala cosecha se observa en los campos en julio, sube el precio en octubre y produce motines en abril. Además, la cosecha también reduce el empleo rural, que es el verdadero determinante de los motines; el precio no tiene efecto propio. ¿Pasará el precio un contraste de Granger? ¿Qué ocurriría si la autoridad fijara el precio por decreto en noviembre?

<details>
<summary>Solución</summary>

Sí pasará: el precio de octubre contiene información sobre la cosecha y mejora el pronóstico de los motines de abril respecto de usar solo el pasado de los motines. Es contenido predictivo real. Pero fijar el precio en noviembre no reduciría los motines, porque el canal es el empleo. Si además se incluyera la cosecha de julio en el conjunto de información, el aporte incremental del precio desaparecería. El ejercicio muestra por qué la causalidad de Granger es relativa a las variables incluidas y no autoriza recomendaciones de intervención.

</details>

## ⚠️ Errores frecuentes

**Barajar años antes de partir.** Es la opción por defecto de muchas bibliotecas de aprendizaje automático y es inadecuada para casi toda pregunta histórica de anticipación.

**Informar porcentaje de acierto con eventos raros.** No distingue un modelo útil de la regla «nunca pasa nada». Usa una regla propia y una línea de base.

**Calcular transformaciones con la serie completa.** Medias, umbrales, componentes principales e imputaciones son parte del modelo y deben recalcularse dentro de cada origen.

**Gastar el tramo de prueba.** Cada vez que se mira el resultado en prueba y se modifica algo, se consume parte de su valor. Se fija el protocolo, se evalúa una vez y se informa lo que salga.

**Ocultar de cuántos episodios depende el resultado.** Una habilidad agregada puede ser un solo acierto. La tabla año por año y el análisis dejando fuera cada episodio son obligatorios con pocos eventos.

**Llamar causa a lo que anticipa.** Un barómetro anticipa la tormenta. Mover su aguja no la provoca.

## ✅ Autoevaluación y rúbrica

Si un amigo te muestra con orgullo un modelo que «acierta el 91 %», ¿qué le preguntarías, y por qué en ese orden? Escribe tu respuesta con tus palabras y verifica que cubre estos puntos:

1. ¿Por qué la persistencia es una línea de base exigente para un precio y débil para un evento raro?
2. ¿Qué información usa indebidamente la validación cruzada aleatoria en una serie con tendencia?
3. ¿Qué significa que el puntaje de Brier sea una regla propia?
4. Describe una fuga por fuente en un tema histórico que conozcas.
5. ¿Qué afirma exactamente un contraste de Granger positivo?
6. Tu modelo tiene habilidad 0,40 en un tramo de prueba con tres eventos. ¿Qué dos tablas pedirías antes de creerlo?

El protocolo del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Disponibilidad temporal | 30 % | Predictores sin fecha | Cada predictor con su fecha de conocibilidad | Identifica qué persona o institución lo conocía |
| Esquema de validación | 25 % | Partición aleatoria | Origen móvil correcto | Transformaciones recalculadas en cada origen |
| Líneas de base y métrica | 20 % | Sin base | Dos bases y regla propia | Añade tabla de calibración |
| Fragilidad | 15 % | Solo un número agregado | Número de eventos informado | Análisis dejando fuera cada episodio |
| Amenazas | 10 % | Ausentes | Catálogo recorrido | Fugas abiertas declaradas con su dirección probable |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Se entrena con el pasado y se prueba con lo que vino después, sin barajar los años.
> - Todo modelo debe ganarle a una regla tonta, como «mañana será igual que hoy».
> - Con eventos raros, un alto porcentaje de acierto puede lograrse diciendo «nunca pasa nada».
> - Hasta un promedio calculado con toda la serie puede filtrar información del futuro.
> - Si el éxito depende de uno o dos episodios, hay que decirlo.
>
> **Si te quedas con una sola idea:** un modelo anticipa solo si acierta con años que no vio y le gana a no pensar.
>
> 💡 **Tip:** Ante cada variable pregúntate: ¿esto se sabía en la fecha en que se hace el pronóstico?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Box, G. E. P., Jenkins, G. M. (1970). *Time Series Analysis: Forecasting and Control*. Holden-Day. — Texto fundacional. Leer la presentación del ciclo de identificación, estimación y diagnóstico.
- Hyndman, R. J., Athanasopoulos, G. (2018). *Forecasting: Principles and Practice*. OTexts. — Manual aplicado y abierto. Empezar por los capítulos de métodos simples y evaluación de pronósticos.
- Dickey, D. A., Fuller, W. A. (1979). *Distribution of the estimators for autoregressive time series with a unit root*. Journal of the American Statistical Association. — Base de los contrastes de raíz unitaria.
- Granger, C. W. J. (1969). *Investigating causal relations by econometric models and cross-spectral methods*. Econometrica. — La definición original. Leerla atendiendo al papel del conjunto de información.
- Brier, G. W. (1950). *Verification of forecasts expressed in terms of probability*. Monthly Weather Review. — Tres páginas que fundan la evaluación de pronósticos probabilísticos.
- Tashman, L. J. (2000). *Out-of-sample tests of forecasting accuracy: An analysis and review*. International Journal of Forecasting. — Guía de diseño para evaluaciones con origen móvil.
- Bergmeir, C., Benítez, J. M. (2012). *On the use of cross-validation for time series predictor evaluation*. Information Sciences. — Cuándo la validación cruzada es o no aceptable en series.
- Bergmeir, C., Hyndman, R. J., Koo, B. (2018). *A note on the validity of cross-validation for evaluating autoregressive time series prediction*. Computational Statistics & Data Analysis. — Condiciones bajo las que la validación cruzada habitual es válida para modelos autorregresivos.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Significación frente a capacidad predictiva en modelos de guerra civil.
- Kapoor, S., Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. — Taxonomía de fugas con evidencia de su extensión. Usar como lista de auditoría.
- Cavallo, A. (2013). *Online and official price indexes: Measuring Argentina's inflation*. Journal of Monetary Economics. — Qué ocurre cuando la serie disponible en tiempo real está intervenida.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones UC. — Series largas para practicar persistencia por subperíodos y quiebres.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C023 · Panel y efectos fijos](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C077 · Inferencia bayesiana para datos históricos escasos →](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
