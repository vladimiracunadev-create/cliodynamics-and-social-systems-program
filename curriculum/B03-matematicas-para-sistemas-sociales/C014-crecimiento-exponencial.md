<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C013 · Magnitudes, tasas y unidades](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C015 · Funciones logísticas y límites →](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C014 · Crecimiento exponencial

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la matemática del crecimiento a tasa constante está cerrada; que un proceso social concreto tenga tasa constante es siempre una hipótesis empírica, y por lo general válida solo por tramos.

![Mapa de la clase C014](../../assets/diagramas/clases/C014.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se resume el movimiento de una cifra que crece un mismo porcentaje cada año, sobre lo que ya había. Es la idea detrás del interés compuesto. La clase te enseña a calcular esa tasa bien y a desconfiar cuando alguien la prolonga hacia el futuro como si nada.
>
> **Piénsalo así.** Es la deuda de la tarjeta que no pagas: el interés de este mes se calcula sobre una deuda que ya incluye el interés del mes pasado. Al comienzo casi no se nota, y por eso sorprende después.
>
> **Al terminar vas a poder** calcular una tasa de crecimiento anual, estimar en cuánto tiempo algo se duplica y decir cuándo ese modelo deja de servir.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1925 el municipio de Puerto Ejemplo celebra cien años de registros y encarga a su ingeniero jefe un plan de obras para el segundo siglo: agua potable, alcantarillado, cementerio, muelles. El ingeniero es una persona seria. Reúne los censos disponibles, que en nuestra ciudad **ficticia** dicen lo siguiente:

| Año | 1825 | 1850 | 1875 | 1900 | 1925 |
|---|---|---|---|---|---|
| Habitantes (ficticio) | 8.000 | 13.100 | 24.500 | 52.000 | 98.000 |

Observa que entre 1850 y 1875 la población se multiplicó por 1,87; entre 1875 y 1900, por 2,12; entre 1900 y 1925, por 1,88. Tres cuartos de siglo en los que, cada veinticinco años, la ciudad aproximadamente se duplicó. Calcula la tasa media del periodo 1850-1925 y obtiene un 2,7 % anual. La dibuja en papel semilogarítmico y los puntos caen casi sobre una recta. Difícilmente podría pedirse un ajuste mejor.

Con esa evidencia redacta la frase central del plan: la ciudad debe prepararse para superar el millón de habitantes antes de su segundo centenario. Dimensiona un embalse, reserva terrenos para un cementerio de tamaño metropolitano y propone un empréstito cuyo servicio supone que la base de contribuyentes se duplicará cada generación.

Nosotros sabemos lo que pasó después, porque la ciudad es inventada y alguien escribió su futuro: 160.000 habitantes en 1950, 221.000 en 1975, 258.000 en 2000 y 272.000 en 2025. El millón nunca llegó. La proyección a cien años se equivocó por un factor superior a cinco.

Lo interesante es que **el ingeniero no cometió ningún error de cálculo**, ni usó datos malos, ni eligió un periodo tramposo. Su ajuste era excelente. Lo que falló fue un supuesto que no aparece en ninguna celda de su planilla: que la tasa de los setenta y cinco años observados seguiría vigente durante los cien siguientes. Antes de continuar, anota qué habrías exigido tú a ese plan en 1925, usando solo información disponible en 1925. Volveremos sobre tu respuesta al final del ejemplo trabajado.

## 🎯 Propósito

En [C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md) aprendimos a comparar dos cifras. Esta clase pregunta cómo se resume **el movimiento** de una cifra a lo largo del tiempo. El modelo más simple disponible supone que la cantidad cambia en proporción a sí misma: cada año se añade un mismo porcentaje de lo que ya había. De ese único supuesto salen el interés compuesto, el tiempo de duplicación, la gráfica semilogarítmica y buena parte de las intuiciones —correctas e incorrectas— con que se habla de población, deuda, precios y ciudades.

La decisión de investigación que la clase habilita tiene dos partes. La primera es **descriptiva**: dados dos o más puntos de una serie histórica, calcular una tasa media de crecimiento que sea comparable entre periodos de distinta duración, y decidir si describir esa serie con una sola tasa es razonable. La segunda es **inferencial y más peligrosa**: decidir qué se puede decir sobre fechas fuera del intervalo observado. La respuesta corta es que muy poco, y la clase dedica bastante esfuerzo a cuantificar cuán poco.

Al terminar deberías poder leer la frase «la población creció a un ritmo del 2,7 % anual» y saber qué operación se hizo, qué versión de la tasa se usó, qué oculta y qué predeciría si alguien la tomara en serio durante un siglo. Esa última habilidad es la que protege contra uno de los tres riesgos característicos de este bloque: extrapolar una exponencial.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Derivar** la fórmula del crecimiento geométrico discreto a partir de la regla de actualización año a año.
2. **Convertir** entre tasa discreta por periodo y tasa continua instantánea, y explicar por qué no son el mismo número.
3. **Calcular** tiempos de duplicación y de reducción a la mitad, y evaluar la regla del 70 como aproximación.
4. **Estimar** una tasa media entre dos censos separados por un intervalo cualquiera, evitando el promedio aritmético de variaciones.
5. **Diagnosticar** con logaritmos si una serie es compatible con tasa constante y localizar cambios de régimen.
6. **Cuantificar** el error de una extrapolación mediante una prueba fuera de muestra.
7. **Distinguir** crecimiento exponencial de crecimiento lineal, subexponencial e hiperbólico.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)). Se usan potencias, logaritmos naturales y la función exponencial; todo se reintroduce en el punto en que se necesita. No se requiere saber resolver ecuaciones diferenciales, que llegan en [C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md).

## 🧩 Conceptos clave

**Tasa de crecimiento discreta.** La fracción en que aumenta una cantidad entre un periodo y el siguiente. *Definición operacional:* $g = N_{t+1}/N_t - 1$, siempre acompañada de la longitud del periodo (anual, decenal). *Contraejemplo:* que una ciudad gane 2.000 habitantes por año no define una tasa discreta constante; 2.000 personas son el 20 % de una ciudad de 10.000 y el 1 % de una de 200.000.

**Tasa continua o instantánea.** La tasa a la que crece la cantidad si la capitalización ocurre en todo momento. *Definición operacional:* $r = \frac{1}{t}\ln(N_t/N_0)$, con unidades de 1/tiempo; se relaciona con la discreta anual por $r = \ln(1+g)$. *Contraejemplo:* informar «crecimiento continuo del 100 % anual» para una población que se duplicó en un año es falso: duplicarse en un año corresponde a $g = 100\%$ y a $r = \ln 2 \approx 69{,}3\%$.

**Tiempo de duplicación.** El intervalo que tarda la cantidad en multiplicarse por dos a tasa constante. *Definición operacional:* $T_2 = \ln 2 / r$, independiente del nivel inicial. *Contraejemplo:* en una serie que crece en una cantidad fija por año, el tiempo de duplicación no existe como constante: pasar de 10.000 a 20.000 toma la mitad que pasar de 20.000 a 40.000.

**Escala semilogarítmica.** Representación con el tiempo en escala ordinaria y la cantidad en escala logarítmica. *Definición operacional:* en ella, una serie con tasa constante es una recta cuya pendiente es $r$, y un cambio de pendiente es un cambio de tasa. *Contraejemplo:* que cinco o seis puntos parezcan alineados en esa escala no prueba tasa constante; la compresión logarítmica disimula desviaciones del 20 % o del 30 % en el nivel.

**Extrapolación.** El uso de una función ajustada para asignar valores fuera del intervalo de los datos. *Definición operacional:* toda afirmación sobre $N_t$ con $t$ anterior al primer dato o posterior al último. *Contraejemplo:* estimar la población de 1887 a partir de los censos de 1875 y 1900 es interpolación; también tiene riesgos —puede haber habido una epidemia en medio— pero el error está acotado por dos extremos observados.

**Régimen.** Un tramo temporal durante el cual una misma regla de cambio describe razonablemente la serie. *Definición operacional:* un intervalo cuyos residuos respecto del modelo no muestran tendencia sistemática, delimitado por fechas en las que sí cambia la pendiente. *Contraejemplo:* un año aislado de cólera que hunde la población y es seguido por un retorno a la trayectoria anterior es un shock, y no inaugura necesariamente un régimen nuevo.

## 📖 Desarrollo

### Origen intelectual: de la razón geométrica al argumento político

La distinción entre crecer sumando y crecer multiplicando es muy antigua, pero su entrada en el razonamiento social moderno tiene un texto fundacional. Thomas Robert Malthus publicó en 1798 su ensayo sobre la población, cuyo argumento central contrapone una población que, sin frenos, crecería en progresión geométrica y unos medios de subsistencia que, en su supuesto, crecerían en progresión aritmética (Malthus, 1798). Nótese la estructura: la conclusión no depende de los valores exactos de ninguna de las dos tasas. Cualquier progresión geométrica con razón mayor que uno termina superando a cualquier progresión aritmética.

Esa es la fuerza y la debilidad del argumento exponencial. Su fuerza es que extrae consecuencias enormes de premisas mínimas. Su debilidad es que la palabra «termina» no dice cuándo, y que en el intervalo pueden cambiar las premisas. Malthus lo sabía en parte: buena parte de su obra trata de los frenos que impiden que la progresión se realice.

En la ecología de poblaciones del siglo XX, el crecimiento exponencial adquirió el estatus de línea de base. Peter Turchin ha defendido que cumple allí un papel análogo al de la primera ley de Newton: describe qué hace una población cuando nada cambia en sus condiciones, y por eso lo que hay que explicar son las desviaciones (Turchin, 2001). La analogía es discutible, pero la consecuencia metodológica es útil y la adoptaremos: **la exponencial es un modelo nulo de dinámica**. Se la ajusta para ver dónde falla.

### Mecanismo: proporcionalidad y composición

Partamos de la regla discreta. Si cada año la población es la del año anterior más una fracción $g$ de ella,

$$
N_{t+1} = (1+g)\,N_t,
$$

entonces al cabo de dos años es $(1+g)(1+g)N_0$ y al cabo de $t$ años,

$$
N_t = N_0\,(1+g)^t.
$$

No hay más contenido que ese: aplicar $t$ veces el mismo factor. La versión continua se obtiene preguntando qué ocurre si el año se divide en $m$ subperiodos, en cada uno de los cuales la cantidad crece una fracción $r/m$. El factor anual es $(1+r/m)^m$, que al hacer $m$ cada vez más grande se acerca a $e^r$. De ahí

$$
N(t) = N_0\, e^{rt}, \qquad \frac{dN}{dt} = rN.
$$

La segunda expresión es la que contiene el mecanismo: la velocidad de cambio es proporcional a la cantidad presente. Para una población, eso equivale a decir que la diferencia entre natalidad y mortalidad por persona, más la migración neta por persona, se mantiene constante. Ahora el supuesto se ve en toda su crudeza. No basta con que la gente siga teniendo hijos: hace falta que la suma de tres tasas, cada una con sus propias causas, no se mueva.

```mermaid
flowchart TD
    A[Serie historica observada] --> B[Tomar logaritmos]
    B --> C{Puntos alineados}
    C -->|No| D[Buscar cambios de regimen o otra forma funcional]
    C -->|Si| E[Estimar tasa media r]
    E --> F[Examinar residuos por fecha]
    F --> G{Hay tendencia en los residuos}
    G -->|Si| D
    G -->|No| H[Describir el tramo con r]
    H --> I{Se quiere proyectar}
    I -->|No| J[Reportar r, periodo y fuente]
    I -->|Si| K[Probar fuera de muestra]
    K --> L[Declarar horizonte y mecanismo que sostiene r]
```

El diagrama separa dos usos que la práctica confunde. Llegar a J es describir. Llegar a L es hacer una afirmación sobre el mundo futuro, y esa afirmación necesita algo que el ajuste no proporciona: una razón para creer que el mecanismo que mantenía $r$ seguirá operando.

### Medición: estimar la tasa sin engañarse

Dados dos censos $N_0$ y $N_T$ separados por $T$ años, la tasa continua media es

$$
r = \frac{\ln(N_T/N_0)}{T}
$$

y la tasa discreta anual equivalente, también llamada tasa de crecimiento anual compuesta, es

$$
g = \left(\frac{N_T}{N_0}\right)^{1/T} - 1.
$$

Para Puerto Ejemplo entre 1850 y 1925, $r \approx 0{,}0268$ por año y $g \approx 2{,}72\%$ anual. La diferencia entre ambas es pequeña porque la tasa es pequeña; con tasas altas, como las de una inflación, deja de serlo.

Hay tres errores de medición frecuentes. El primero es dividir la variación total por el número de años. Entre 1850 y 1925 la población aumentó un 648 %; dividido por 75 da 8,6 % anual, más del triple de la tasa correcta. El segundo es promediar aritméticamente variaciones sucesivas: la media aritmética de $+50\%$ y $-50\%$ es cero, mientras que la cantidad cayó un 25 %. Los factores de crecimiento se promedian geométricamente, o, lo que es igual, las tasas logarítmicas se promedian aritméticamente. El tercero es usar solo los extremos cuando uno de ellos es anómalo. Si 1850 fue el año siguiente a un incendio que vació la ciudad, toda tasa calculada desde esa fecha estará inflada por la recuperación.

Contra el tercer error hay un remedio sencillo: ajustar una recta a los logaritmos de todos los puntos disponibles, no solo de los extremos, y comparar. Si la pendiente por mínimos cuadrados y la tasa de extremos difieren mucho, la serie no está bien descrita por una sola tasa o alguno de los extremos es atípico.

El tiempo de duplicación se obtiene haciendo $e^{rT_2} = 2$:

$$
T_2 = \frac{\ln 2}{r} \approx \frac{0{,}693}{r}.
$$

De ahí la conocida **regla del 70**: con la tasa expresada en porcentaje, $T_2 \approx 70/r_{\%}$. A 2,68 % continuo, unos 26 años. Albert Bartlett dedicó una célebre conferencia, publicada como artículo, a mostrar cuántas discusiones sobre energía y recursos se aclaran con esa sola división (Bartlett, 1978). Para decrecimientos vale la misma fórmula con $\ln(1/2)$: una población que cae al 1,5 % continuo se reduce a la mitad en unos 46 años.

### La propagación del error de la tasa

Hay una propiedad de la exponencial que merece atención propia, porque explica por qué las proyecciones largas son tan frágiles incluso cuando el modelo es correcto. Supón que la tasa verdadera es constante, pero que la estimamos con un error $\varepsilon$. La proyección a $h$ años será

$$
\hat N_{T+h} = N_T\, e^{(r+\varepsilon)h} = N_{T+h}\, e^{\varepsilon h}.
$$

El error multiplicativo es $e^{\varepsilon h}$: **crece exponencialmente con el horizonte**. Con un error de medio punto porcentual en la tasa ($\varepsilon = 0{,}005$), la proyección a 10 años se desvía un 5 %, la de 50 años un 28 % y la de 100 años un 65 %. Y medio punto es un error modesto para tasas calculadas a partir de censos históricos, cuya cobertura puede variar varios puntos porcentuales de un levantamiento a otro.

Obsérvese que esto es independiente de la pregunta de si la tasa seguirá constante. Hay dos fuentes de error superpuestas: error en el parámetro dentro de un modelo correcto y error en el modelo. El caso del ingeniero contiene sobre todo la segunda. Pero incluso un mundo que hubiera cooperado con su supuesto le habría devuelto intervalos muy anchos.

La misma propiedad opera hacia atrás. Retroproyectar la población de una ciudad en 1700 a partir de su tasa entre 1850 y 1925 multiplica el error por un factor igual de grande, con el agravante de que la retroproyección suele presentarse como reconstrucción y recibir menos escrutinio que un pronóstico.

### Variantes: no todo lo que sube rápido es exponencial

Es útil tener a la vista cuatro formas de crecer, ordenadas por lo que le pasa a la tasa por unidad de cantidad.

En el **crecimiento lineal**, se añade una cantidad fija por periodo, de modo que la tasa proporcional disminuye continuamente. Una ciudad que recibe un cupo fijo de 1.500 colonos por año crece así. En escala ordinaria es una recta; en semilogarítmica, una curva que se aplana.

En el **crecimiento exponencial**, la tasa proporcional es constante. En semilogarítmica es una recta.

En el **crecimiento subexponencial**, la tasa proporcional disminuye, pero la cantidad crece más que linealmente, por ejemplo como $t^2$. Puede imitar a la exponencial durante sus primeros tramos. La versión con techo —la logística— es el tema de [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md), y la relación de potencia entre dos variables se estudia en [C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md).

En el **crecimiento hiperbólico**, la tasa proporcional *aumenta* con la cantidad. Si $dN/dt = aN^2$, la solución diverge en un tiempo finito. Heinz von Foerster y colaboradores ajustaron una curva de este tipo a las estimaciones de población mundial y titularon su artículo con la fecha de la singularidad resultante: viernes 13 de noviembre de 2026 (von Foerster et al., 1960). La fecha llegó y pasó con una población mundial finita. Michael Kremer propuso más tarde un mecanismo que genera un tramo de crecimiento de esa clase —más personas producen más ideas, y más ideas sostienen a más personas— y lo contrastó con datos de muy larga duración (Kremer, 1993). El ajuste histórico podía ser bueno y la extrapolación absurda al mismo tiempo.

La manera práctica de distinguir entre las cuatro es calcular la tasa logarítmica por tramos. En Puerto Ejemplo, por periodos de 25 años desde 1825, sale aproximadamente 1,97 %, 2,50 %, 3,01 %, 2,53 %, 1,96 %, 1,29 %, 0,62 % y 0,21 %. Sube hasta 1900 y después baja de manera sostenida. Ninguna tasa constante describe eso, y el dato de 1925 ya contenía un aviso: **la tasa del último tramo era menor que la del anterior**.

### Frontera: tasas que cambian por razones

El paso de la descripción a la explicación consiste en preguntar de qué depende $r$. La demografía histórica tiene para eso un marco influyente, la transición demográfica: la mortalidad cae primero, la tasa de crecimiento se dispara, la fecundidad cae después y la tasa de crecimiento vuelve a bajar. Ronald Lee ofrece una síntesis de la secuencia y de sus consecuencias (Lee, 2003). Bajo ese marco, la joroba en las tasas de Puerto Ejemplo no es una anomalía que haya que suavizar, sino la forma esperada.

La cliodinámica añade otra posibilidad: que la tasa dependa de variables que a su vez dependen de la población, como los salarios, la presión sobre la tierra o la estabilidad política. Entonces $r$ deja de ser un parámetro y se vuelve parte de un sistema con retroalimentación, que puede producir oscilaciones de larga duración. Turchin desarrolla la matemática de esa idea para poblaciones animales (Turchin, 2003) y con Sergey Nefedov la aplica a ciclos históricos de sociedades agrarias (Turchin y Nefedov, 2009). Esos modelos se estudian en [B08](../B08-teoria-estructural-demografica/README.md) y [B09](../B09-dinamica-de-sistemas-y-simulacion/README.md).

Joel Cohen, al revisar siglos de intentos de calcular cuántas personas puede sostener el planeta, mostró cuán dependientes son esas respuestas de supuestos sobre tecnología, consumo e instituciones, y cuán mal han envejecido muchas proyecciones formuladas con aplomo (Cohen, 1995). La lección para esta clase es acotada y firme: una tasa es el resumen de un periodo. Para que sea también una predicción hace falta una teoría de por qué no cambiará, y esa teoría debe poder fallar.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C014](../../assets/diagramas/clases/C014-ejemplo.svg)

Vamos a rehacer el plan del ingeniero y después a someterlo a prueba. Todos los datos de Puerto Ejemplo son **ficticios**.

**Paso 1. Estimar la tasa con la información de 1925.** Se toman 1850 y 1925 como extremos, $T = 75$ años:

$$
r = \frac{\ln(98.000/13.100)}{75} = \frac{\ln 7{,}481}{75} = \frac{2{,}0123}{75} \approx 0{,}02683 \text{ por año}.
$$

La tasa discreta equivalente es $e^{0{,}02683}-1 \approx 2{,}72\%$ anual.

**Paso 2. Traducir la tasa a un tiempo.** El tiempo de duplicación es

$$
T_2 = \frac{0{,}6931}{0{,}02683} \approx 25{,}8 \text{ años}.
$$

Este paso tiene valor como control de sensatez. Cien años son casi cuatro duplicaciones. Cuatro duplicaciones son un factor 16. Antes de usar ninguna calculadora, ya sabemos que el supuesto implica una ciudad de cerca de millón y medio de habitantes en 2025.

**Paso 3. Proyectar.** Se aplica $\hat N = 98.000 \cdot e^{0{,}02683\,h}$ para cada horizonte $h$, y se compara con lo que ocurrió.

| Año | Horizonte | Proyección | Observado (ficticio) | Error |
|---|---|---|---|---|
| 1950 | 25 años | ≈ 191.700 | 160.000 | +20 % |
| 1975 | 50 años | ≈ 374.800 | 221.000 | +70 % |
| 2000 | 75 años | ≈ 733.100 | 258.000 | +184 % |
| 2025 | 100 años | ≈ 1.433.700 | 272.000 | +427 % |

El error no crece de manera pareja con el horizonte: se acelera. A veinticinco años el plan era mediocre pero utilizable; a cien, era una fantasía.

**Paso 4. ¿Qué tasa habría acertado?** Para pasar de 98.000 a 272.000 en cien años hace falta

$$
r^{*} = \frac{\ln(272.000/98.000)}{100} = \frac{1{,}0208}{100} \approx 1{,}02\% \text{ anual}.
$$

El ingeniero usó 2,68 %. La diferencia, 1,66 puntos, parece pequeña sobre el papel. Compuesta durante un siglo es un factor $e^{1{,}66} \approx 5{,}3$, que es exactamente la razón entre su proyección y la realidad.

**Paso 5. Qué se sabía en 1925.** Se calcula la tasa por tramos con los mismos cinco censos: 1,97 % (1825-50), 2,50 % (1850-75), 3,01 % (1875-1900) y 2,53 % (1900-25). Dos observaciones estaban disponibles para el ingeniero. La primera es que la tasa no había sido constante: el máximo supera al mínimo en más de un punto. La segunda es que el último tramo ya marcaba un descenso de casi medio punto respecto del anterior. Ninguna de las dos permitía predecir 272.000. Ambas bastaban para rechazar la presentación de una sola trayectoria.

**Paso 6. El plan que se debió escribir.** Con solo los datos de 1925, un informe defendible habría mostrado un abanico: si se mantiene la mayor tasa observada (3,01 %), unos 208.000 habitantes en 1950; si se mantiene la menor (1,97 %), unos 160.000. Habría fijado el horizonte de diseño en veinticinco años, dimensionado el embalse por etapas, condicionado cada etapa a un censo y evitado un empréstito cuya solvencia dependiera de la cuarta duplicación. La matemática no le habría dicho el futuro. Le habría dicho qué decisiones hacer reversibles.

## 💻 Práctica en código

El programa trabaja sobre la serie completa, **ficticia**, de Puerto Ejemplo. Primero calcula la tasa logarítmica de cada tramo de 25 años. Después hace una prueba fuera de muestra sistemática: se sitúa en cada censo desde 1875, ajusta una recta a los logaritmos usando **solo los datos disponibles hasta esa fecha**, proyecta 25 años y compara con el censo siguiente. Esta disciplina, la de no dejar que el futuro participe en el ajuste, reaparece en [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) y en [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md).

```python
import math

anios = [1825, 1850, 1875, 1900, 1925, 1950, 1975, 2000, 2025]
pob = [8000, 13100, 24500, 52000, 98000, 160000, 221000, 258000, 272000]

print("Tasa continua por tramo")
for i in range(len(anios) - 1):
    r = math.log(pob[i + 1] / pob[i]) / (anios[i + 1] - anios[i])
    dup = math.log(2) / r
    print(f"  {anios[i]}-{anios[i+1]}: {100*r:5.2f} % anual   duplicacion en {dup:6.0f} anios")

def ajustar(t, n):
    y = [math.log(x) for x in n]
    mt, my = sum(t) / len(t), sum(y) / len(y)
    pend = sum((a - mt) * (b - my) for a, b in zip(t, y)) / sum((a - mt) ** 2 for a in t)
    return pend, my - pend * mt

print("\nPrueba fuera de muestra, horizonte de 25 anios")
for corte in range(3, len(anios)):
    r, b = ajustar(anios[:corte], pob[:corte])
    pred = math.exp(b + r * anios[corte])
    error = 100 * (pred / pob[corte] - 1)
    print(f"  datos hasta {anios[corte-1]}: r={100*r:5.2f} %   "
          f"{anios[corte]} predicho {pred:10,.0f}   observado {pob[corte]:8,d}   error {error:+6.0f} %")
```

La primera tabla muestra la joroba: la tasa sube hasta cerca del 3 % en 1875-1900 y luego baja hasta alrededor de 0,2 % en 2000-2025, con lo que el tiempo de duplicación pasa de poco más de veinte años a más de tres siglos. Ese último número es en sí mismo una advertencia: cuando $r$ se acerca a cero, el tiempo de duplicación se vuelve enorme y muy inestable, y conviene dejar de reportarlo.

La segunda tabla es la que importa. Mientras la tasa estaba aumentando, la exponencial ajustada al pasado **subestima** el censo siguiente. Una vez que la tasa empieza a caer, la misma regla **sobrestima**, y cada vez más, porque el ajuste arrastra la memoria de los tramos rápidos. El signo del error no es aleatorio: lleva información sobre el cambio de régimen. Un analista que viera dos o tres errores consecutivos del mismo signo debería dejar de recalibrar la exponencial y empezar a buscar otro modelo.

Prueba tres modificaciones. Cambia el ajuste para que use solo los tres últimos censos disponibles en cada corte y observa que se adapta más rápido. Introduce un error de censo del −15 % en 1875 y mira cómo se propaga a las tasas de los dos tramos que comparten ese punto, con signos opuestos. Y alarga el horizonte de la prueba a 50 años.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene sin reservas** la parte matemática: que una tasa proporcional constante genera una trayectoria exponencial, que esa trayectoria es una recta en escala semilogarítmica y que los errores en la tasa se amplifican con el horizonte según $e^{\varepsilon h}$. Nada de esto es empírico.

**Sostiene con firmeza** que muchas poblaciones, economías y ciudades han atravesado tramos largos de crecimiento aproximadamente geométrico, y también que esos tramos terminan o cambian de tasa. La secuencia de la transición demográfica es uno de los hechos mejor documentados de la historia social de los dos últimos siglos, con gran variación en fechas y ritmos entre países (Lee, 2003).

**Sostiene moderadamente** explicaciones específicas de *por qué* la tasa fue la que fue en un periodo dado. El vínculo entre tamaño de población y ritmo de innovación que propone Kremer es coherente con varias regularidades de larga duración (Kremer, 1993), pero descansa en estimaciones de población remotas con incertidumbre muy grande, y hay explicaciones institucionales, climáticas y epidemiológicas que compiten por los mismos datos.

**Es materia de debate** hasta qué punto puede hablarse de leyes en la dinámica de poblaciones. La posición que ve en la exponencial una ley básica sobre la que se añaden mecanismos tiene una defensa articulada (Turchin, 2001). La posición contraria sostiene que un enunciado condicional del tipo «si nada cambia, nada cambia en la tasa» es demasiado vacío para llamarse ley, y que en historia humana la cláusula «si nada cambia» casi nunca se cumple durante un periodo interesante. Ambas pueden aceptar el uso de la exponencial como modelo nulo.

**No sostiene** ninguna inferencia del tipo «el ajuste fue bueno, luego la proyección será buena». Puerto Ejemplo es un contraejemplo construido y la singularidad de von Foerster uno real. Un modelo puede describir siglos de datos y fallar por completo en el siglo siguiente, porque la calidad del ajuste no contiene información sobre la persistencia del mecanismo.

**No sostiene** tampoco la inferencia inversa, según la cual el fracaso de una proyección exponencial refuta la preocupación que la motivaba. Que la población de una ciudad no llegara al millón no dice si su agua potable era suficiente. Entre quienes discutieron límites al crecimiento, varias advertencias erradas en la fecha apuntaban a restricciones reales, y varias acertadas en la forma estaban equivocadas en el mecanismo. Separar la pregunta por la trayectoria de la pregunta por la restricción es parte del oficio (Cohen, 1995).

## 🌎 Desde Chile y América Latina

Chile ofrece un buen laboratorio para esta clase. El censo de 1854 registró alrededor de 1,4 millones de habitantes y el de 2024 unos 18,5 millones: un factor cercano a trece en 170 años, lo que corresponde a una tasa continua media del orden de 1,5 % anual. Pero esa media no describe bien casi ningún tramo. El crecimiento fue moderado durante buena parte del siglo XIX y comienzos del XX, con mortalidad muy alta; se aceleró hacia mediados del siglo XX con la caída de la mortalidad; y se ha frenado con fuerza al desplomarse la fecundidad. Además, el territorio cubierto y la calidad de la cobertura censal no fueron los mismos, de modo que parte de la tasa de algunos intervalos es crecimiento del Estado que cuenta. Las series compiladas por Díaz, Lüders y Wagner permiten reconstruir la trayectoria y examinar esos empalmes (Díaz et al., 2016). La transición misma es el caso conductor de [B05](../B05-demografia-y-condiciones-materiales/README.md).

La segunda lección regional es urbana. Muchas capitales latinoamericanas crecieron durante varias décadas del siglo XX a tasas del 3 % al 5 % anual o más, alimentadas por migración rural, y una parte de la planificación de la época tomó esas tasas como horizonte. Cuando la reserva de población rural se redujo y la fecundidad urbana cayó, las tasas bajaron, y varias proyecciones metropolitanas quedaron muy por encima de lo observado. El mecanismo es instructivo: una tasa alimentada por el vaciamiento de un stock finito no puede ser constante, porque consume su propia causa.

La tercera es monetaria. La historia latinoamericana incluye inflaciones en las que la distinción entre tasa discreta y continua deja de ser un detalle. Un 20 % mensual no es un 240 % anual: compuesto durante doce meses es $1{,}2^{12} - 1$, algo más de 790 %. Quien convierta series mensuales multiplicando por doce producirá errores de factor tres o más.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en parejas): el horizonte defendible.** Cada pareja recibe o elige una serie histórica real con al menos ocho observaciones (población de una ciudad, tonelaje de un puerto, matrícula escolar) procedente de una fuente citable. Deben: (1) graficarla en escala ordinaria y semilogarítmica; (2) calcular tasas por tramo; (3) cortar la serie a la mitad, ajustar una exponencial a la primera parte y proyectar la segunda; (4) determinar a qué horizonte el error superó por primera vez el 25 %; (5) redactar una página titulada «Hasta dónde habría servido esta tasa», que identifique el cambio de régimen y proponga, con fuentes, un mecanismo candidato. La página debe distinguir de forma explícita lo que era cognoscible en la fecha de corte de lo que solo se sabe después.

**Ejercicio 1 (básico).** Una deuda municipal ficticia de Puerto Ejemplo crece al 6 % anual compuesto sin que se pague nada. ¿Cuántos años tarda en duplicarse según la fórmula exacta y según la regla del 70?

<details>
<summary>Solución</summary>

La tasa discreta es $g = 0{,}06$, de modo que $(1{,}06)^T = 2$ y $T = \ln 2/\ln 1{,}06 \approx 11{,}9$ años. La regla del 70 aplicada a 6 da 11,7 años. Si se trabajara con una tasa *continua* de 6 %, el tiempo sería $0{,}693/0{,}06 \approx 11{,}6$ años. Las tres cifras son cercanas, pero responden a definiciones distintas de «6 %».

</details>

**Ejercicio 2 (básico-intermedio).** El tonelaje desembarcado en Puerto Ejemplo (ficticio) fue de 40.000 toneladas en 1880, subió 80 % hasta 1890 y cayó 45 % hasta 1900. Calcula la tasa media anual de todo el periodo. Compárala con la que se obtendría promediando aritméticamente las dos variaciones decenales y dividiendo por diez.

<details>
<summary>Solución</summary>

El factor total es $1{,}80 \times 0{,}55 = 0{,}99$: en 1900 hay 39.600 toneladas. La tasa continua media es $\ln(0{,}99)/20 \approx -0{,}05\%$ anual, prácticamente cero y levemente negativa. El promedio aritmético de $+80\%$ y $-45\%$ es $+17{,}5\%$ por decenio, que dividido por diez sugeriría $+1{,}75\%$ anual. El método incorrecto convierte un leve descenso en un crecimiento apreciable.

</details>

**Ejercicio 3 (intermedio).** Un analista estima que la tasa de crecimiento de una ciudad es 2,0 % continuo, con un posible error de ±0,6 puntos por problemas de cobertura censal. La ciudad tiene hoy 100.000 habitantes. Calcula el intervalo de la proyección a 10 y a 60 años suponiendo que la tasa verdadera es constante.

<details>
<summary>Solución</summary>

A 10 años: entre $100.000\,e^{0{,}14} \approx 115.000$ y $100.000\,e^{0{,}26} \approx 129.700$, con un valor central de 122.100. El cociente entre extremos es 1,13. A 60 años: entre $100.000\,e^{0{,}84} \approx 231.600$ y $100.000\,e^{1{,}56} \approx 475.900$, con un centro de 332.000. El cociente entre extremos es 2,05: el extremo alto más que duplica al bajo. Y esto supone que el modelo es correcto.

</details>

**Ejercicio 4 (intermedio-avanzado).** Dos ciudades ficticias pasan ambas de 20.000 a 80.000 habitantes en 60 años. En A la población a los 30 años era de 40.000; en B, de 50.000. ¿Cuál es compatible con crecimiento exponencial? ¿Qué forma sugiere la otra?

<details>
<summary>Solución</summary>

Con tasa constante, el valor a mitad del intervalo debe ser la media geométrica de los extremos: $\sqrt{20.000 \times 80.000} = 40.000$. La ciudad A es compatible, con duplicación cada 30 años. En B, 50.000 coincide con la media aritmética: la ciudad ganó 30.000 en cada mitad, lo que corresponde a crecimiento lineal de 1.000 personas por año. Su tasa proporcional cayó de $\ln(2{,}5)/30 \approx 3{,}1\%$ a $\ln(1{,}6)/30 \approx 1{,}6\%$. Con solo los dos extremos, ambas ciudades habrían recibido la misma tasa media, 2,31 %.

</details>

**Ejercicio 5 (avanzado).** Sea una población que sigue $dN/dt = aN^2$ con $N(0) = N_0$. Comprueba que $N(t) = N_0/(1 - aN_0 t)$ satisface la ecuación, encuentra la fecha de la singularidad y explica por qué un buen ajuste de esta curva a datos históricos no autoriza a creer en esa fecha.

<details>
<summary>Solución</summary>

Derivando, $dN/dt = N_0 \cdot aN_0/(1-aN_0t)^2 = a\,[N_0/(1-aN_0t)]^2 = aN^2$. El denominador se anula en $t^{*} = 1/(aN_0)$, donde la población diverge. La fecha depende enteramente de extender hasta $t^{*}$ una relación —tasa proporcional creciente con $N$— que solo fue observada para valores de $N$ muy inferiores. Ninguna población puede tener natalidad por persona arbitrariamente alta, de modo que el mecanismo debe romperse antes. El buen ajuste informa sobre el tramo observado; la singularidad es una propiedad de la fórmula.

</details>

## ⚠️ Errores frecuentes

**Dividir la variación total por el número de años.** Produce tasas infladas, tanto más cuanto más largo el periodo. La operación correcta es la raíz $T$-ésima del factor, o el logaritmo dividido por $T$.

**Mezclar tasas continuas y discretas en una misma tabla.** Con tasas de 2 % la diferencia es invisible; con tasas de 30 % no lo es. Cada columna debe declarar su definición.

**Creer en la recta semilogarítmica.** La escala logarítmica comprime. Conviene acompañarla siempre de la tabla de tasas por tramo o de un gráfico de residuos.

**Proyectar sin horizonte declarado.** Una proyección sin fecha límite de validez invita a usarla donde su error es de varios cientos por ciento. Todo pronóstico debe decir hasta cuándo se ofrece y qué observación obligaría a retirarlo.

**Confundir desaceleración con caída.** Una tasa que baja de 3 % a 1 % describe una población que sigue creciendo. Titulares del tipo «se hunde el crecimiento» y «se hunde la población» se refieren a derivadas distintas.

**Llamar exponencial a cualquier cosa rápida.** En el habla corriente, «exponencial» significa «mucho». En un texto de investigación significa tasa proporcional constante, y es una afirmación que puede ser falsa para una serie que sube deprisa.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Qué supone exactamente, en términos de natalidad, mortalidad y migración, decir que una población crece a tasa continua constante?
2. ¿Por qué un error de medio punto en la tasa es irrelevante a cinco años y grave a cien?
3. Tienes censos en 1860 y 1920. ¿Cómo calculas la tasa media y qué dato adicional mínimo pedirías antes de describir el periodo con ella?
4. ¿Qué patrón en los errores de predicción fuera de muestra sugiere un cambio de régimen?
5. Explica por qué el valor a mitad de intervalo distingue crecimiento lineal de exponencial.
6. ¿Qué le habrías exigido al ingeniero de 1925? Compara con lo que escribiste durante el caso de apertura.

El informe del taller se evalúa así:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Cálculo de tasas | 20 % | Divide por años | Tasas logarítmicas correctas por tramo | Compara además extremos y mínimos cuadrados |
| Diagnóstico de régimen | 25 % | Ajusta una sola tasa sin examen | Identifica el cambio de pendiente | Fecha el cambio y evalúa su sensibilidad |
| Prueba fuera de muestra | 25 % | Ajusta con todos los datos | Respeta la fecha de corte | Reporta error por horizonte |
| Mecanismo | 15 % | No propone ninguno | Uno plausible con fuente | Dos rivales y qué dato los separaría |
| Redacción prudente | 15 % | Promete el futuro | Declara horizonte | Declara horizonte, condición y regla de retiro |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Crecer a un porcentaje fijo es multiplicar, no sumar.
> - Dividir el aumento total por la cantidad de años infla la tasa.
> - En una escala logarítmica, el crecimiento a tasa constante se ve como una recta.
> - Hay tasas discretas y continuas, y no se mezclan.
> - Toda proyección necesita un horizonte declarado.
>
> **Si te quedas con una sola idea:** lo que crece en porcentaje se acumula sobre sí mismo, y ninguna cosa real lo hace para siempre.
>
> 💡 **Tip:** Ten una calculadora a mano y rehaz un ejemplo con tus propios números. Los logaritmos pueden esperar a la segunda lectura.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bartlett, A. A. (1978). *Forgotten fundamentals of the energy crisis*. American Journal of Physics. — Exposición clásica del tiempo de duplicación. Leer de un tirón y preguntarse qué supuesto sobre la tasa sostiene cada ejemplo.
- Cohen, J. E. (1995). *How Many People Can the Earth Support?*. W. W. Norton. — Historia crítica de proyecciones y límites. Empezar por la parte dedicada a los métodos de proyección, con la pregunta de cómo envejecieron.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras. Historical Statistics*. Ediciones UC. — Series para practicar tasas por tramo con datos chilenos. Leer primero la documentación de la serie de población.
- Kremer, M. (1993). *Population Growth and Technological Change: One Million B.C. to 1990*. The Quarterly Journal of Economics. — Mecanismo para un crecimiento más que exponencial en la larga duración. Leer el modelo básico y revisar de dónde salen las poblaciones antiguas.
- Lee, R. (2003). *The Demographic Transition: Three Centuries of Fundamental Change*. Journal of Economic Perspectives. — Síntesis de por qué la tasa de crecimiento tiene joroba. Leer la descripción de la secuencia antes de la discusión económica.
- Malthus, T. R. (1798). *An Essay on the Principle of Population*. J. Johnson. — El argumento geométrico original. Bastan los dos primeros capítulos, leídos preguntando qué parte es matemática y qué parte es empírica.
- Turchin, P. (2001). *Does population ecology have general laws?*. Oikos. — Defensa de la exponencial como ley de base. Leer con la pregunta de si el argumento se traslada a poblaciones humanas.
- Turchin, P. (2003). *Complex Population Dynamics: A Theoretical/Empirical Synthesis*. Princeton University Press. — Qué ocurre cuando la tasa depende de la población y de otras variables. Leer los capítulos iniciales de teoría.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Aplicación histórica de tasas endógenas. Leer el capítulo introductorio como anticipo de [B08](../B08-teoria-estructural-demografica/README.md).
- von Foerster, H., Mora, P. M., Amiot, L. W. (1960). *Doomsday: Friday, 13 November, A.D. 2026*. Science. — Caso real de ajuste hiperbólico extrapolado hasta una singularidad. Leer preguntando en qué frase se pasa de describir a predecir.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C013 · Magnitudes, tasas y unidades](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C015 · Funciones logísticas y límites →](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
