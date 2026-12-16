<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C012 · ETL, calidad y licencias](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C013 · Magnitudes, tasas y unidades →](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C074 · Proxies arqueológicos y paleodemográficos

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — los proxies arqueológicos informan sobre cambios de actividad humana, pero su conversión a tamaño de población, en particular mediante sumas de fechas radiocarbónicas, es objeto de una controversia metodológica abierta.

![Mapa de la clase C074](../../assets/diagramas/clases/C074.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se estima cuánta gente vivía en un lugar cuando nadie escribió nada. Se usan basurales, casas, carbones de fogones o polen, que funcionan como proxies: cosas que sí se pueden medir y que se toman en reemplazo de la que no. La clase enseña qué se puede afirmar con eso y qué no.
>
> **Piénsalo así.** Es como calcular cuánta gente hubo en un asado mirando al otro día la bolsa de basura. Da una idea, pero depende de cuánto come cada uno, de si alguien ya sacó parte de la basura y de qué tan bien buscaste.
>
> **Al terminar vas a poder** evaluar qué afirmación sobre la población del pasado aguanta un indicador arqueológico y cuáles se pasan de listas.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1987 John Rick publicó un artículo con un título que terminó nombrando a un campo entero: *Dates as data*. Su material era el registro radiocarbónico del periodo precerámico del Perú. Su idea, que las fechas de radiocarbono acumuladas por años de investigación podían tratarse ellas mismas como datos sobre la ocupación humana: si en una región y un intervalo hay muchas fechas, es razonable pensar que hubo más actividad que dejó materia orgánica datable, y si hay pocas, menos. Rick no presentó la relación como directa. Buena parte de su argumento consistió en enumerar los procesos que se interponen entre la gente del pasado y el número de fechas disponibles hoy (Rick, 1987).

Décadas después, esa idea se aplica a bases con miles de fechas. Uno de los usos más interesantes para nosotros está en el área centro-sur andina, que incluye el norte de Chile, el sur del Perú y el occidente boliviano. Eugenia Gayo, Claudio Latorre y Calogero Santoro analizaron con métodos de series temporales una base de fechas arqueológicas de esa región, entre los 16° y los 25° de latitud sur, para estudiar cronología de la ocupación y patrones de asentamiento (Gayo et al., 2015). Es un territorio donde la pregunta tiene una tensión particular: uno de los desiertos más áridos del mundo, con cambios importantes en la disponibilidad de agua a escala de milenios, y donde durante mucho tiempo se discutió la existencia de un prolongado «silencio arqueológico» en el Holoceno medio.

Plantea el problema como lo tendría que plantear un analista. Hay un tramo de tiempo con pocas fechas. Al menos cuatro historias lo producen. Uno: la gente se fue o disminuyó, por aridez. Dos: la gente se concentró en pocos refugios con agua, que la investigación ha muestreado poco. Tres: la gente estaba, pero sus sitios fueron enterrados por aluviones o destruidos por erosión, procesos que dependen ellos mismos del clima. Cuatro: se excavaron y dataron preferentemente sitios de otros periodos, porque eran más visibles o porque las preguntas de los proyectos eran otras.

Las cuatro predicen menos puntos en el gráfico. Solo la primera es una caída regional de población. El caso de apertura es, así, el problema de [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) en versión arqueológica: un mecanismo de faltantes que puede estar correlacionado con la variable de interés. Lo que la clase añade es el repertorio de herramientas con que se intenta separar esas historias.

## 🎯 Propósito

Todo lo que hemos aprendido en el bloque supone que alguien escribió, o anudó, o declaró ante alguien que escribía. Para la mayor parte de la historia humana, y para muchas regiones hasta fechas recientes, no hay padrón que criticar. Quedan basurales, casas, andenes, entierros, carbones de fogones y granos de polen. Con esos materiales la arqueología y la paleodemografía construyen **proxies**: magnitudes observables que se espera covaríen con la población y que se usan en su lugar.

La decisión de investigación que esta clase habilita es **juzgar qué afirmación demográfica soporta un proxy determinado**. Entre «hubo gente aquí», «hubo más actividad registrable aquí en este siglo que en el anterior», «la población creció» y «la población pasó de 40.000 a 90.000 personas» hay una escalera de compromisos inferenciales. Cada peldaño exige supuestos adicionales sobre producción de restos, conservación, muestreo y datación. Un cliodinamista suele recibir el resultado ya subido al último peldaño, en forma de una columna llamada `población`, y necesita saber bajarlo.

El caso conductor del bloque da la motivación. Todas las estimaciones de la caída demográfica andina tienen un problema de denominador: cuánta gente había *antes* del primer conteo colonial. Las fuentes escritas trabajan hacia atrás con factores supuestos ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)). La arqueología ofrece, en principio, un camino independiente que trabaja hacia adelante, con asentamientos, superficies ocupadas y fechas. Esta clase examina cuánto puede cumplir esa promesa, con especial atención al proxy que más se ha extendido en los últimos años, la distribución sumada de probabilidades de fechas de radiocarbono, y a la región andina, incluida su parte chilena, que ha sido protagonista de ese debate desde sus comienzos.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Enumerar** las principales familias de proxies paleodemográficos e indicar qué mide directamente cada una.
2. **Escribir** la cadena de supuestos que conecta población con un recuento de restos fechados, separando producción, conservación, hallazgo y datación.
3. **Explicar** qué es una distribución sumada de probabilidades y por qué la calibración, el muestreo y la pérdida tafonómica pueden crear patrones espurios.
4. **Calcular** el efecto de una corrección por pérdida tafonómica y de un cambio en la intensidad de muestreo sobre una tasa de crecimiento aparente.
5. **Simular** en Python una población constante y comprobar qué «historia demográfica» produce el registro.
6. **Aplicar** la lógica de líneas independientes de evidencia a un caso andino, combinando proxies con sesgos distintos.
7. **Redactar** la frase de resultados que corresponde a cada peldaño inferencial, sin prometer el siguiente.

**Prerrequisitos:** [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md), [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) y [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md). Se usan logaritmos y exponenciales de forma elemental (repasables en [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)). No se requiere formación arqueológica.

## 🧩 Conceptos clave

**Proxy.** Variable observable usada en lugar de otra que no puede observarse. *Definición operacional:* se escribe la función de enlace supuesta entre ambas y los factores que deben permanecer constantes para que el enlace se mantenga. *Contraejemplo:* el número de publicaciones arqueológicas sobre una región no es un proxy de su población pasada, aunque pueda correlacionarse con el recuento de fechas, porque su relación causal es con la investigación presente.

**Tafonomía.** Conjunto de procesos que transforman, conservan o destruyen los restos entre su producción y su hallazgo. *Definición operacional:* probabilidad de que un resto producido en el tiempo $t$ siga disponible para ser hallado hoy, como función de $t$, del material y del ambiente. *Contraejemplo:* que un equipo decida no datar contextos históricos es sesgo de investigación; no es tafonomía, porque el resto sigue ahí.

**Distribución sumada de probabilidades (SPD).** Curva que se obtiene calibrando cada fecha radiocarbónica, lo que produce una distribución de probabilidad en años calendario, y sumando las distribuciones de todas las fechas. *Definición operacional:* se especifican curva de calibración, regla de agrupación de fechas por sitio y fase, y tratamiento de la normalización. *Contraejemplo:* un histograma de los puntos medios de fechas sin calibrar no es una SPD y hereda distorsiones distintas.

**Intensidad de muestreo.** Cantidad de esfuerzo de búsqueda y datación dedicada a una región, periodo o tipo de sitio. *Definición operacional:* se aproxima con número de proyectos, superficie prospectada o fechas por sitio, desagregados por periodo. *Contraejemplo:* un aumento de fechas debido a que un solo alero rocoso recibió sesenta dataciones es un cambio de intensidad en un sitio, no un aumento de ocupación regional.

**Paradoja osteológica.** Conjunto de razones por las que la salud y la mortalidad de una población viva no pueden leerse directamente de los esqueletos de sus muertos. *Definición operacional:* se consideran explícitamente la no estacionariedad demográfica, la mortalidad selectiva y la heterogeneidad en el riesgo de morir (Wood et al., 1992). *Contraejemplo:* concluir que un grupo era más sano porque sus esqueletos muestran menos lesiones ignora que los más frágiles pueden haber muerto antes de desarrollar lesión alguna.

**Equifinalidad.** Situación en la que procesos distintos producen el mismo patrón observable. *Definición operacional:* se pueden construir al menos dos modelos generativos con conclusiones sustantivas diferentes que reproducen el dato dentro de su incertidumbre. *Contraejemplo:* dos explicaciones que predicen distinto para un segundo proxy disponible no son equifinales respecto del conjunto de la evidencia.

## 📖 Desarrollo

### Origen intelectual: contar gente que no dejó listas

La arqueología ha estimado poblaciones desde mucho antes del radiocarbono, contando casas, midiendo superficies de asentamiento, calculando cuánta gente cabía en un recinto o cuánta podía alimentar un valle. La prospección regional sistemática convirtió esos ejercicios en series: para cada fase cerámica, número de sitios y hectáreas ocupadas. En los Andes esa tradición ha sido central para discutir el crecimiento de centros, la formación estatal y el impacto inca.

En paralelo se desarrolló la paleodemografía de los esqueletos, que intenta reconstruir estructura por edades y patrones de mortalidad a partir de cementerios. Su capítulo más influyente para la historia de larga duración es probablemente la hipótesis de la transición demográfica neolítica: Jean-Pierre Bocquet-Appel identificó en series de cementerios un aumento de la proporción de individuos inmaduros asociado al paso a economías productoras, y lo interpretó como señal de un aumento de la fecundidad (Bocquet-Appel, 2002). Es un buen ejemplo de proxy indirecto: la composición por edades de los muertos se usa para inferir la natalidad de los vivos, con todos los supuestos que esa inferencia requiere.

El radiocarbono aportó la tercera vía, la de «fechas como datos». Su atractivo para la cliodinámica es evidente: produce series largas, comparables entre continentes y aparentemente continuas, justo lo que un modelo dinámico quiere comer. Por eso mismo es el proxy que exige más disciplina.

### Mecanismo: la cadena entre una persona y un punto en la curva

Escribamos la cadena como un modelo didáctico. Sea $P(t)$ la población de una región en el año $t$. El número esperado de fechas disponibles hoy para ese momento, $F(t)$, puede representarse como

$$
F(t)=P(t)\cdot g(t)\cdot s(t)\cdot m(t),
$$

donde $g(t)$ es la tasa de producción de material datable por persona, $s(t)$ la probabilidad de que ese material sobreviva hasta el presente y $m(t)$ la probabilidad de que, habiendo sobrevivido, sea hallado, seleccionado y datado. La ecuación es una simplificación para la clase, pero hace visible lo esencial: **leer $F$ como $P$ equivale a suponer que el producto $g\cdot s\cdot m$ es constante en el tiempo**.

Ninguno de los tres factores tiene por qué serlo. La producción $g$ cambia con la sedentarización, la cerámica, la metalurgia o la sustitución de leña por otro combustible. La supervivencia $s$ tiende a disminuir con la antigüedad, de modo que incluso una población constante produciría una curva creciente hacia el presente; Todd Surovell y coautores propusieron un procedimiento para corregir esa pérdida usando un registro de depósitos geológicos datados (Surovell et al., 2009). El muestreo $m$ responde a preguntas de investigación, a obras de infraestructura que activan arqueología de rescate y a la fama de ciertos periodos.

```mermaid
flowchart TD
    A[Poblacion en el ano t] --> B[Actividad que produce material datable]
    T[Tecnologia y modo de vida] --> B
    B --> C[Restos depositados]
    C --> D[Restos que sobreviven]
    G[Clima, geomorfologia, antiguedad] --> D
    D --> E[Restos hallados y datados]
    I[Intereses, presupuesto, rescate] --> E
    E --> F[Edades radiocarbonicas]
    F --> H[Calibracion]
    K[Forma de la curva de calibracion] --> H
    H --> J[Curva sumada]
    J --> L{Lectura}
    L -->|Peldano 1| M[Hubo actividad datable]
    L -->|Peldano 2, con controles| N[Cambio relativo de actividad]
    L -->|Peldano 3, con otros proxies| O[Cambio de poblacion]
    L -->|Peldano 4, con escala externa| P[Numero de personas]
```

Los cuatro nodos finales son la escalera del propósito de la clase. Los tres primeros peldaños son alcanzables con esfuerzo creciente. El cuarto requiere una escala externa, algún momento en que se conozca la población por otra vía, y hereda la incertidumbre de ese anclaje.

### Medición: cómo se construye y cómo engaña una curva sumada

Una medición de radiocarbono no entrega una fecha calendario. Entrega una edad radiocarbónica con su error, que se convierte en años calendario mediante una curva de calibración construida con materiales de edad conocida. Para el hemisferio sur, que es el pertinente para la mayor parte de los Andes, la referencia vigente en buena parte de la literatura reciente es SHCal20 (Hogg et al., 2020), con la complicación de que en zonas tropicales y andinas septentrionales puede ser necesario considerar mezcla con la curva del hemisferio norte, y de que los materiales marinos, abundantes en la costa del Pacífico, requieren correcciones por efecto reservorio.

La curva de calibración no es una recta. Tiene mesetas, tramos en que edades radiocarbónicas muy parecidas corresponden a un intervalo calendario amplio, y pendientes abruptas. Al sumar fechas calibradas, esa forma se imprime en el resultado: aparecen picos y valles que proceden del método. Alan Williams revisó sistemáticamente los problemas de construcción de estas curvas, incluidos tamaño muestral, agrupación y efectos de calibración, y propuso estándares mínimos (Williams, 2012).

La crítica se puede llevar más lejos con simulación. Daniel Contreras y John Meadows generaron poblaciones con trayectorias conocidas, simularon a partir de ellas conjuntos realistas de fechas y compararon las curvas sumadas resultantes con la verdad: fluctuaciones demográficas reales podían pasar inadvertidas y fluctuaciones aparentes podían surgir sin contrapartida (Contreras y Meadows, 2014). Ese diseño, simular con verdad conocida y ver qué recupera el método, es el que replicaremos en miniatura en la práctica.

La respuesta del campo ha sido en gran parte construir pruebas. Un procedimiento habitual compara la curva observada con un abanico de curvas generadas bajo un modelo nulo, por ejemplo crecimiento exponencial, con el mismo número de fechas y la misma calibración, y marca los tramos en que lo observado se sale del abanico. Así se analizaron, por ejemplo, los auges y caídas regionales tras la llegada de la agricultura a Europa (Shennan et al., 2013). Enrico Crema y Andrew Bevan han sistematizado estos métodos y sus extensiones, junto con el software para aplicarlos, subrayando qué preguntas puede responder cada prueba (Crema y Bevan, 2021). Conviene retener el matiz: rechazar un modelo nulo dice que la curva no es compatible con ese nulo. No dice que la causa sea demográfica.

### Variantes: otras familias de proxies y sus sesgos propios

Ningún proxy está solo, y la utilidad de tener varios es que fallan por razones distintas. Los **recuentos de sitios y la superficie ocupada** dependen de la resolución cronológica de la cerámica: una fase de cuatrocientos años acumula sitios que quizá nunca estuvieron habitados a la vez. La **arquitectura doméstica** se acerca más a personas, a cambio de supuestos sobre contemporaneidad y ocupantes por casa. La **infraestructura agraria**, como andenes y canales, informa sobre inversión de trabajo y capacidad productiva, y es difícil de fechar. Los **cementerios** informan sobre composición de los muertos, con la paradoja osteológica de por medio. Los **registros paleoambientales**, como polen, carbón en sedimentos u hongos coprófilos, informan sobre desmonte, fuego o ganado, y comparten señales con el clima; [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) trata esas reconstrucciones.

Para el periodo que interesa al caso conductor hay además un proxy que funciona como puente: los **asentamientos visibles en la transición colonial**, donde se puede comparar qué dice la superficie ocupada de un valle con lo que dice su primera visita. Esos solapamientos son especialmente valiosos, porque permiten estimar factores de conversión en lugar de suponerlos.

### Frontera: de curvas a modelos demográficos

La frontera actual tiene tres direcciones. La primera consiste en abandonar la suma como objeto intermedio y estimar directamente los parámetros de un modelo de población, por ejemplo con métodos bayesianos que incorporan la incertidumbre de calibración de cada fecha y el tamaño muestral. Mejora la inferencia estadística y no elimina el problema de $g$, $s$ y $m$.

La segunda consiste en usar estas series a escala continental para contrastar teorías dinámicas. Amy Goldberg, Alexis Mychajliw y Elizabeth Hadly, por ejemplo, analizaron una compilación de fechas sudamericanas y propusieron una secuencia de colonización rápida, un largo periodo de tamaño relativamente estable compatible con límites ambientales y un crecimiento posterior asociado a economías sedentarias (Goldberg et al., 2016). Es exactamente el tipo de resultado que interesa a la cliodinámica, y exactamente el tipo de resultado cuya lectura depende de cómo se hayan tratado pérdida tafonómica, cobertura espacial y heterogeneidad del muestreo entre regiones.

La tercera es la integración con bases históricas codificadas como la estudiada en [C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md). Ahí aparece un riesgo de circularidad que conviene nombrar: si la población de una polidad se codificó a partir de estimaciones arqueológicas basadas en tamaño de asentamientos, y el índice de complejidad incluye el tamaño del mayor asentamiento, una correlación entre población y complejidad está parcialmente construida. Antes de correlacionar dos columnas hay que preguntar de qué restos salió cada una.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C074](../../assets/diagramas/clases/C074-ejemplo.svg)

Un valle andino **ficticio** ha sido investigado y se dispone de fechas, ya calibradas y agrupadas por ocupación para no contar varias veces el mismo evento, en dos ventanas de quinientos años: una temprana, centrada en 2.500 años antes del presente, y una tardía, centrada en 1.000 años antes del presente. Hay 30 en la temprana y 120 en la tardía. La pregunta es cuánto creció la población.

**Paso 1. La lectura ingenua.** La razón de fechas es $120/30=4$. Si $F$ se lee como $P$, la población se cuadruplicó en 1.500 años, lo que corresponde a una tasa de crecimiento anual

$$
r=\frac{\ln 4}{1.500}\approx 0{,}00092,
$$

alrededor del 0,09 % anual.

**Paso 2. Corregir por supervivencia.** Supongamos, con un modelo didáctico, que el material datable se pierde a una tasa constante $\lambda=0{,}0003$ por año, de modo que $s=e^{-\lambda a}$ para una antigüedad $a$. Entonces $s_{temprana}=e^{-0{,}75}\approx 0{,}472$ y $s_{tardía}=e^{-0{,}30}\approx 0{,}741$. La razón corregida es

$$
4\cdot\frac{0{,}472}{0{,}741}\approx 2{,}55.
$$

Una parte considerable del crecimiento aparente era mejor conservación de lo reciente.

**Paso 3. Corregir por muestreo.** El inventario de proyectos, también ficticio, muestra que dos tercios del esfuerzo de excavación se dirigió a sitios del periodo tardío y un tercio a sitios del temprano, es decir, $m_{tardía}/m_{temprana}=2$. La razón corregida pasa a

$$
\frac{2{,}55}{2}\approx 1{,}28.
$$

Lo que parecía una cuadruplicación es ahora un aumento del orden del 28 %.

**Paso 4. Considerar la producción por persona.** En el periodo tardío hay cerámica abundante, cocción más intensiva y aldeas permanentes. Si cada persona producía 1,5 veces más contextos con carbón datable, la razón de población es $1{,}28/1{,}5\approx 0{,}85$: **una disminución del 15 %**. Si la producción por persona no cambió, se mantiene el aumento del 28 %.

**Paso 5. Propagar rangos.** Admitamos $\lambda$ entre 0,0001 y 0,0005, muestreo relativo entre 1,5 y 2,5 y producción relativa entre 1,0 y 1,5. El factor de supervivencia relativo es $s_{temprana}/s_{tardía}=e^{-1.500\lambda}$, que va de $e^{-0{,}75}\approx 0{,}472$ a $e^{-0{,}15}\approx 0{,}861$. El máximo de la razón de población es

$$
\frac{4\cdot 0{,}861}{1{,}5\cdot 1{,}0}\approx 2{,}30
$$

y el mínimo

$$
\frac{4\cdot 0{,}472}{2{,}5\cdot 1{,}5}\approx 0{,}50.
$$

La población tardía fue entre la mitad y más del doble de la temprana. El signo del cambio no está identificado con este proxy y estos rangos.

**Paso 6. Traer un segundo proxy y redactar.** Una prospección sistemática del mismo valle registra, en este ejercicio, 14 hectáreas de ocupación doméstica en la ventana temprana y 41 en la tardía. Ese dato tiene sus propios sesgos, pero no comparte $g$ ni, en la misma medida, $m$ con las fechas, y hace poco plausible la parte del intervalo por debajo de uno. La frase de resultados queda así: «La actividad datable registrada se cuadruplicó entre ambas ventanas. Corregidas conservación, muestreo y producción dentro de rangos declarados, las fechas por sí solas son compatibles con cualquier razón de población entre 0,5 y 2,3. La superficie doméstica prospectada apoya un aumento, sin permitir fijar su magnitud». Se alcanzó el peldaño tres de manera débil y no se intentó el cuatro.

## 💻 Práctica en código

La simulación sigue la lógica de Contreras y Meadows en versión mínima y sin calibración. Creamos una población **constante** durante 5.000 años. Generamos restos en proporción a ella, los sometemos a pérdida exponencial con la antigüedad y después a un muestreo que privilegia el último milenio. Luego comparamos cuatro lecturas: sin corregir, corregida por tafonomía con la tasa verdadera, corregida por tafonomía y muestreo, y corregida con una tasa de pérdida equivocada.

```python
import math, random

rng = random.Random(74)
LAMBDA = 0.0004
ANCHO, N_BINS = 500, 10
edades_medias = [ANCHO * i + ANCHO / 2 for i in range(N_BINS)]  # anos antes del presente

def muestreo(edad):
    return 0.16 if edad < 1000 else 0.08

fechas = [0] * N_BINS
for _ in range(60_000):
    edad = rng.random() * ANCHO * N_BINS          # poblacion constante
    if rng.random() > math.exp(-LAMBDA * edad):   # perdida tafonomica
        continue
    if rng.random() > muestreo(edad):             # hallazgo y datacion
        continue
    fechas[int(edad // ANCHO)] += 1

def indice(serie):
    media = sum(serie) / len(serie)
    return [v / media for v in serie]

cruda = indice(fechas)
tafo = indice([f * math.exp(LAMBDA * e) for f, e in zip(fechas, edades_medias)])
ambas = indice([f * math.exp(LAMBDA * e) / muestreo(e) for f, e in zip(fechas, edades_medias)])
errada = indice([f * math.exp(2 * LAMBDA * e) / muestreo(e) for f, e in zip(fechas, edades_medias)])

print(f"fechas totales: {sum(fechas)}   (la poblacion verdadera es constante: indice 1.00)")
print(f"{'anos AP':>10} {'n':>5} {'cruda':>6} {'tafo':>6} {'tafo+muestreo':>14} {'tasa doble':>11}")
for i in reversed(range(N_BINS)):
    tramo = f"{ANCHO*(i+1)}-{ANCHO*i}"
    print(f"{tramo:>10} {fechas[i]:>5} {cruda[i]:>6.2f} {tafo[i]:>6.2f} {ambas[i]:>14.2f} {errada[i]:>11.2f}")

def razon(serie):
    return (serie[0] + serie[1]) / (serie[-1] + serie[-2])
print("\nrazon ultimo milenio / primer milenio:")
for nombre, s in [("cruda", cruda), ("tafo", tafo), ("tafo+muestreo", ambas), ("tasa doble", errada)]:
    print(f"  {nombre:<14} {razon(s):6.2f}")
```

La tabla se lee del pasado, arriba, al presente, abajo. La columna cruda cuenta una historia estupenda: milenios de crecimiento lento y una explosión en los últimos mil años. Es enteramente falsa, puesto que la población no cambió. La columna corregida por tafonomía elimina la pendiente larga y deja un escalón reciente, que es el muestreo: un analista que solo conociera la primera corrección descubriría una «revolución demográfica» fechada exactamente cuando cambió el interés de los arqueólogos.

Con ambas correcciones, el índice oscila alrededor de 1, con la variación que deja un número finito de fechas, mayor en los tramos antiguos donde sobreviven menos. La última columna aplica la misma fórmula con una tasa de pérdida del doble de la verdadera e invierte la historia: ahora la población parece haber declinado hacia el presente. Corregir no es gratis, porque la corrección es otro modelo. Como extensión, reduce la muestra a 6.000 restos iniciales y observa cuántos «auges» y «colapsos» de más del 30 % aparecen en la columna bien corregida por puro ruido.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que el registro arqueológico contiene información sobre cambios grandes en la presencia y la intensidad de la actividad humana. La diferencia entre una región sin ocupación conocida tras prospección intensiva y la misma región con cientos de aldeas no es un artefacto tafonómico. También está establecido que el recuento de fechas, sin controles, confunde población con conservación, muestreo y calibración; esto lo señalaron sus propios promotores desde el comienzo.

**Sostiene moderadamente** que curvas construidas con muestras grandes, agrupación adecuada, pruebas contra modelos nulos y corroboración por otros proxies pueden identificar auges y caídas regionales de varios siglos. La confianza aumenta cuando el mismo patrón aparece en superficie ocupada o en registros paleoambientales, cuyos sesgos son distintos.

**Es materia de debate** el uso de curvas sumadas como serie de población para alimentar modelos dinámicos. Los defensores argumentan que es la única fuente comparable a escala de milenios y continentes, que los métodos de prueba han mejorado sustancialmente y que errores locales tienden a compensarse en compilaciones grandes. Los críticos responden que varios sesgos no se compensan porque están correlacionados entre regiones, como la pérdida con la antigüedad o la preferencia por ciertos periodos; que la función que une actividad datable y personas cambia precisamente con las transiciones que se quieren explicar; y que la capacidad de ajustar modelos sofisticados a estas series puede exceder lo que las series saben. Ambas posiciones están representadas en la literatura citada en esta clase, y un estudiante debería poder defender cualquiera de las dos durante diez minutos.

**También se debate** la lectura de la paleodemografía esquelética en términos de fecundidad y salud. Los patrones de composición por edades son reales en las muestras; su interpretación está expuesta a sesgos de enterramiento, de conservación de huesos infantiles y a los problemas formulados como paradoja osteológica.

**No sostiene** cifras absolutas de población derivadas solo de fechas. No sostiene que un valle en la curva sea un colapso, ni que su coincidencia con un evento climático establezca causalidad, sobre todo cuando el clima afecta también a la conservación de los sitios. Y no sostiene, para el caso conductor, que la arqueología pueda hoy dirimir por sí sola entre las estimaciones altas y bajas de la población andina de comienzos del siglo XVI. Lo que puede hacer es acotar, valle por valle, qué estimaciones son difíciles de conciliar con lo que se ve en el terreno.

## 🌎 Desde Chile y América Latina

Chile es un lugar privilegiado para aprender este tema porque recorre casi todo el gradiente de conservación imaginable. En el desierto de Atacama sobreviven textiles, maderas, semillas y cuerpos durante milenios. En Chile central, la urbanización y la agricultura intensiva han destruido o sellado una parte grande del registro, y la arqueología de rescate concentra hallazgos a lo largo de obras. En el sur templado y lluvioso, la materia orgánica se conserva mal salvo en condiciones excepcionales, como la turbera que protegió los restos de Monte Verde, cerca de Puerto Montt, excavado por Tom Dillehay y su equipo y decisivo para la discusión sobre la antigüedad del poblamiento americano (Dillehay, 1997), y cuya cronología volvió a disputarse en 2026, cuando un estudio propuso una edad del Holoceno medio que Dillehay y otros especialistas impugnaron (Surovell et al., 2026). Una curva sumada «de Chile» que mezcle esas tres situaciones es, en buena parte, una curva de dónde se conservan las cosas y de dónde se construyen carreteras.

De ahí una regla regional: estratificar por zona de conservación antes de agregar, y publicar las curvas por estrato. Una segunda regla concierne a la costa. El uso intensivo de recursos marinos hace que conchas, huesos humanos y huesos de animales marinos puedan arrojar edades afectadas por el efecto reservorio, que en el Pacífico sudoriental varía en el espacio y en el tiempo a causa de la surgencia. Mezclar materiales terrestres y marinos sin tratamiento diferenciado desplaza fechas en siglos.

Hay por último una dimensión ética que forma parte del método. Los cementerios con los que se hace paleodemografía contienen antepasados de pueblos vivos, atacameños, aymaras, mapuche y otros, que han planteado demandas sobre excavación, custodia, análisis destructivos y repatriación. La datación consume material y el análisis de restos humanos requiere autorización y, crecientemente, diálogo con las comunidades. Las coordenadas de sitios, además, pueden facilitar el saqueo y están sujetas a la legislación de monumentos. Los principios CARE discutidos en [C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md) y las cuestiones de soberanía de [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) se aplican aquí de lleno: una base de fechas pública puede y a veces debe publicarse con ubicaciones degradadas.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, grupos de cuatro): triangular un valle.** Cada grupo recibe del docente un expediente ficticio sobre un valle en tres periodos, con cuatro hojas: recuento de fechas por periodo con inventario de proyectos; superficie ocupada según prospección, con una nota sobre resolución cerámica; composición por edades de tres cementerios; y un resumen de un testigo de sedimento con carbón y polen. Cada integrante adopta un proxy y prepara en 30 minutos la versión más fuerte de la historia demográfica que ese proxy sugiere por sí solo. En los siguientes 45 minutos el grupo confronta las cuatro historias, identifica para cada discrepancia qué factor de la cadena podría producirla y construye una tabla de compatibilidad. Los últimos 45 minutos se dedican a redactar un informe de una página con cuatro apartados, uno por peldaño, donde se diga qué se afirma en cada uno, con qué evidencia, y en qué peldaño se detiene el grupo y por qué.

**Ejercicio 1 (básico).** Indica qué factor de $F=P\cdot g\cdot s\cdot m$ altera principalmente cada situación: (a) una autopista nueva motiva cuarenta excavaciones de rescate; (b) la adopción de la metalurgia aumenta el uso de carbón; (c) un río erosiona las terrazas bajas; (d) un proyecto internacional se concentra en el periodo formativo.

<details>
<summary>Solución</summary>

(a) $m$: aumenta la probabilidad de hallazgo y datación a lo largo de la traza. (b) $g$: más material datable por persona. (c) $s$: se destruyen restos ya depositados, y de modo selectivo según su posición en el paisaje. (d) $m$, con sesgo por periodo en lugar de por lugar. Ninguna de las cuatro situaciones requiere que $P$ haya cambiado para alterar $F$.

</details>

**Ejercicio 2 (básico-intermedio).** Con pérdida exponencial y $\lambda=0{,}0002$ por año, una ventana centrada en 4.000 años antes del presente tiene 40 fechas y otra centrada en 1.000 años tiene 100. Calcula la razón cruda y la corregida por supervivencia.

<details>
<summary>Solución</summary>

La razón cruda es $100/40=2{,}5$. El factor de corrección es $s_{antigua}/s_{reciente}=e^{-0{,}0002\cdot 3.000}=e^{-0{,}6}\approx 0{,}549$. La razón corregida es $2{,}5\cdot 0{,}549\approx 1{,}37$. Más de la mitad del aumento aparente desaparece, condicional a la forma y a la tasa de pérdida supuestas.

</details>

**Ejercicio 3 (intermedio).** Una región tiene 200 fechas, de las cuales 70 provienen de un mismo alero y corresponden a un intervalo de tres siglos. Ese intervalo aparece como el mayor pico de la curva regional. Explica el problema y propón dos análisis.

<details>
<summary>Solución</summary>

El pico puede reflejar intensidad de datación en un sitio. Primer análisis: agrupar las fechas por sitio y fase antes de sumar, de modo que las 70 aporten como un número reducido de eventos de ocupación. Segundo: recalcular la curva excluyendo el alero, o hacer un análisis de influencia dejando fuera un sitio cada vez, y comprobar si el pico persiste. Si desaparece, la afirmación regional no se sostiene con estos datos.

</details>

**Ejercicio 4 (intermedio-avanzado).** La prospección de un valle registra 60 sitios en una fase cerámica de 500 años. Si la ocupación típica de un sitio duraba 100 años y los inicios se distribuyen de manera uniforme dentro de la fase, ¿cuántos sitios estaban ocupados a la vez, en promedio, de forma aproximada? ¿Qué implica para comparar con otra fase de 150 años que tiene 30 sitios?

<details>
<summary>Solución</summary>

Ignorando efectos de borde, la fracción de la fase durante la cual un sitio está ocupado es $100/500=0{,}2$, de modo que había unos $60\cdot 0{,}2=12$ sitios simultáneos. En la fase de 150 años, la fracción es $100/150\approx 0{,}67$ y los sitios simultáneos unos 20. La fase con la mitad de sitios registrados tendría más sitios ocupados a la vez. Comparar recuentos entre fases de distinta duración sin corregir por contemporaneidad puede invertir el signo del cambio.

</details>

**Ejercicio 5 (avanzado).** Un artículo ficticio correlaciona una curva sumada regional con un índice paleoclimático de aridez, encuentra que los periodos áridos tienen menos fechas y concluye que la aridez redujo la población. Escribe dos mecanismos alternativos que produzcan la misma correlación sin caída de población y diseña una prueba que discrimine.

<details>
<summary>Solución</summary>

Primer mecanismo: la aridez, o las transiciones hidrológicas asociadas, altera $s$, por ejemplo mediante erosión o enterramiento profundo de sitios en fondos de quebrada. Segundo: la aridez desplaza a la población hacia refugios poco muestreados o cambia su modo de vida hacia campamentos efímeros, alterando $m$ o $g$ sin reducir $P$ regional. Pruebas: comparar contextos con conservación independiente del régimen hídrico, como aleros altos; incorporar un registro de depósitos geológicos datados para estimar $s$; hacer prospección dirigida a los refugios predichos, con la predicción escrita antes; y contrastar con un proxy de composición distinta, como cementerios o materias primas transportadas. La hipótesis demográfica gana crédito si la caída persiste en los contextos de conservación estable y los refugios, una vez buscados, no muestran aumento compensatorio.

</details>

## ⚠️ Errores frecuentes

**Rotular el eje vertical «población».** Lo que se graficó es probabilidad sumada, número de fechas o hectáreas. El rótulo debe decir lo que se midió, y el paso a personas debe aparecer como inferencia en el texto.

**Interpretar cada pico y cada valle.** Con muestras finitas y una curva de calibración irregular, parte del relieve es ruido o artefacto. Solo se interpretan rasgos que superan una prueba contra simulaciones con el mismo tamaño muestral.

**Corregir por tafonomía y declararse satisfecho.** La corrección atiende a $s$ y deja intactos $g$ y $m$. Además depende de una tasa que puede estar mal, y la práctica mostró cuánto cambia la historia con una tasa equivocada.

**Sumar regiones con regímenes de conservación distintos.** El agregado mezcla desierto, ciudad y bosque húmedo en proporciones que dependen de la compilación. Se estratifica primero.

**Leer esqueletos como muestras aleatorias de los vivos.** Quién murió, quién fue enterrado allí, qué huesos sobrevivieron y qué parte se excavó son cuatro filtros sucesivos.

**Usar un proxy para validar una variable construida con ese proxy.** Si una estimación histórica de población se basó en superficie de asentamientos, su correlación con la superficie de asentamientos no confirma nada. Se traza la procedencia de ambas columnas antes de correlacionar.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Qué debe suponerse constante para leer un recuento de fechas como un índice de población?
2. ¿Por qué una población constante puede producir una curva sumada creciente hacia el presente?
3. ¿Qué agrega la comparación contra un modelo nulo simulado y qué deja sin resolver?
4. Enuncia la paradoja osteológica con un ejemplo propio.
5. ¿Por qué dos proxies con sesgos distintos valen más que dos con el mismo sesgo?
6. Ordena los cuatro peldaños inferenciales e indica qué evidencia adicional exige cada uno.

El informe de peldaños del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Cadena de supuestos | 25 % | Trata el proxy como población | Separa producción, conservación y muestreo | Asigna dirección de sesgo a cada factor en el caso |
| Uso de líneas independientes | 25 % | Acumula proxies que coinciden | Compara sesgos entre proxies | Explica una discrepancia con un mecanismo contrastable |
| Cuantificación | 20 % | Un número puntual | Rangos con supuestos declarados | Identifica qué supuesto domina el ancho del rango |
| Disciplina de peldaños | 20 % | Promete cifras absolutas | Se detiene donde la evidencia alcanza | Indica qué dato permitiría subir un peldaño |
| Cuidado ético y de ubicación | 10 % | No lo considera | Menciona restricciones | Propone una forma de publicación compatible |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un proxy mide otra cosa y supone un vínculo con la población.
> - Los restos se pierden con el tiempo, y no todos al mismo ritmo.
> - Dónde y cuánto se ha excavado también moldea los datos.
> - No todo pico o valle en una curva significa algo.
> - El eje del gráfico debe decir lo que se midió, que casi nunca es «personas».
>
> **Si te quedas con una sola idea:** contar restos no es contar personas: entre una cosa y la otra hay una inferencia que debes mostrar.
>
> 💡 **Tip:** Cada vez que aparezca un indicador, pregúntate: ¿qué otra cosa, aparte de más gente, podría hacerlo subir?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Rick, J. W. (1987). *Dates as data: an examination of the Peruvian preceramic radiocarbon record*. American Antiquity. — Texto fundacional, con datos andinos. Leer primero la discusión de los sesgos y preguntar cuáles siguen sin resolver.
- Gayo, E. M., Latorre, C., Santoro, C. M. (2015). *Timing of occupation and regional settlement patterns revealed by time-series analyses of an archaeological radiocarbon database for the South-Central Andes (16°–25°S)*. Quaternary International. — Aplicación a un área que incluye el norte de Chile. Leer la construcción de la base antes que los resultados.
- Williams, A. N. (2012). *The use of summed radiocarbon probability distributions in archaeology: a review of methods*. Journal of Archaeological Science. — Revisión de problemas y estándares. Usar como lista de verificación al leer cualquier curva sumada.
- Contreras, D. A., Meadows, J. (2014). *Summed radiocarbon calibrations as a population proxy: a critical evaluation using a realistic simulation approach*. Journal of Archaeological Science. — Crítica por simulación con verdad conocida. Leer comparando cada curva simulada con la trayectoria que la generó.
- Crema, E. R., Bevan, A. (2021). *Inference from large sets of radiocarbon dates: software and methods*. Radiocarbon. — Estado de los métodos de prueba y modelización. Leer preguntando qué hipótesis nula corresponde a cada pregunta.
- Surovell, T. A., Byrd Finley, J., Smith, G. M., et al. (2009). *Correcting temporal frequency distributions for taphonomic bias*. Journal of Archaeological Science. — Procedimiento de corrección por pérdida con la antigüedad. Leer de dónde sale la curva de referencia.
- Surovell, T. A., Méndez, C., García, J.-L., et al. (2026). *A mid-Holocene age for Monte Verde challenges the timeline of human colonization of South America*. Science. — Propuesta de rejuvenecer Monte Verde, muy discutida. Leer junto a las respuestas de Dillehay y otros. https://doi.org/10.1126/science.adw9217
- Shennan, S., Downey, S. S., Timpson, A., et al. (2013). *Regional population collapse followed initial agriculture booms in mid-Holocene Europe*. Nature Communications. — Uso influyente de pruebas contra un modelo nulo. Leer el método y preguntar qué se concluiría con otro nulo.
- Goldberg, A., Mychajliw, A. M., Hadly, E. A. (2016). *Post-invasion demography of prehistoric humans in South America*. Nature. — Síntesis continental con fechas sudamericanas. Leer el tratamiento de tafonomía y cobertura con la cadena de esta clase en la mano.
- Hogg, A. G., Heaton, T. J., Hua, Q., et al. (2020). *SHCal20 Southern Hemisphere calibration, 0–55,000 years cal BP*. Radiocarbon. — Curva de calibración austral. Consultar la introducción para entender por qué el hemisferio importa.
- Wood, J. W., Milner, G. R., Harpending, H. C., et al. (1992). *The osteological paradox: problems of inferring prehistoric health from skeletal samples*. Current Anthropology. — Formulación de la paradoja. Leer junto con los comentarios publicados con el artículo.
- Bocquet-Appel, J.-P. (2002). *Paleoanthropological traces of a Neolithic demographic transition*. Current Anthropology. — Inferencia de fecundidad desde cementerios. Leer preguntando qué otros procesos cambiarían la proporción de inmaduros.
- Dillehay, T. D. (1997). *Monte Verde: A Late Pleistocene Settlement in Chile*. Smithsonian Institution Press. — Caso chileno de conservación excepcional. Leer la sección sobre formación del sitio pensando en qué se sabría sin la turbera.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C012 · ETL, calidad y licencias](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C013 · Magnitudes, tasas y unidades →](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
