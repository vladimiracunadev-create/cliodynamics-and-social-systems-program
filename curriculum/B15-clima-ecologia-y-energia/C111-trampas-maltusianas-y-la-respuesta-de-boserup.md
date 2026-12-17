<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C110 · Paleoclima y reconstrucción ambiental](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C112 · Energía y la escala de las sociedades →](../B15-clima-ecologia-y-energia/C112-energia-y-la-escala-de-las-sociedades.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
<!-- /nav -->

# C111 · Trampas maltusianas y la respuesta de Boserup

> **Bloque:** [B15 · Clima, ecología y energía](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — hay evidencia de rendimientos decrecientes y de intensificación inducida en sociedades agrarias, pero se discute la fuerza del freno maltusiano, el momento en que dejó de operar y si la presión demográfica causa innovación.

![Dos bucles desde la misma presión sobre la tierra: Malthus resta gente y Boserup levanta el techo](../../assets/diagramas/clases/C111.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué pasa cuando hay más gente para la misma tierra. Malthus dice que a cada persona le toca menos; Boserup, que la gente inventa maneras de producir más. En vez de pedirte que elijas un bando, la clase te enseña qué tendrías que observar para saber cuál estaba operando.
>
> **Piénsalo así.** Piensa en una casa donde llegan más primos a almorzar los domingos. Una posibilidad es que los platos salgan cada vez más chicos. Otra es que alguien se levante más temprano y cocine el doble. En el segundo caso todos comen igual, pero alguien está trabajando mucho más.
>
> **Al terminar vas a poder** contar las dos ideas como mecanismos, decir qué datos las distinguen y no confundir más producción con vivir mejor.
<!-- /intro -->

## 🏛️ Caso de apertura

Tomemos un valle del Chile central en algún momento del periodo en que la agricultura de cereales dependía de la lluvia invernal, de canales de riego de alcance limitado y de la fuerza de personas y animales. La clase anterior nos dejó una manera de saber, con incertidumbre, que hubo en esos siglos inviernos muy secos y secuencias de años malos. Ahora preguntamos qué le pasa a la gente.

Una lectura maltusiana es inmediata. En los años buenos la población del valle crece: hay más hijos que sobreviven, llegan peones, se ocupan laderas peores. Con más brazos sobre la misma tierra, el producto por persona baja. Cuando llega una secuencia seca, una población ya ajustada a la capacidad de los años normales no tiene margen: suben los precios, aumenta la mortalidad, se venden animales de trabajo, parte de la gente se va. El valle vuelve, más pobre por un tiempo, a una población compatible con su producto.

Una lectura boserupiana mira el mismo valle y ve otra cosa. La escasez de tierra por habitante vuelve rentable lo que antes no lo era: prolongar una acequia, construir un tranque, pasar de dos años de descanso del suelo a uno, introducir legumbres en la rotación, aterrazar. La población del valle no choca contra un techo fijo porque empuja el techo hacia arriba, al precio de trabajar más horas.

Y hay una tercera lectura que ninguna de las dos hace por sí sola. La historia agraria del valle central chileno está atravesada por la hacienda, el inquilinaje y la orientación exportadora de parte del periodo: la demanda externa de trigo, los precios y la estructura de la propiedad determinaron qué se sembraba, quién capturaba una mejora de riego y si un campesino podía responder a la escasez intensificando una tierra que no era suya (Bauer, 1975).

El caso conductor del bloque plantea la Pequeña Edad de Hielo y las megasequías. Esta clase aporta el aparato para convertir esas tres lecturas en predicciones distintas. Si no difieren en ninguna observación disponible, no tendremos tres explicaciones, sino tres maneras de narrar.

## 🎯 Propósito

En el valle del caso hay tres personas contando la misma historia. Una ve gente que se multiplica hasta que un quinquenio seco la devuelve a su sitio. Otra ve acequias nuevas, menos barbecho y un techo que se mueve porque la gente lo empuja. La tercera pregunta de quién es la acequia. Las tres suenan razonables, y ese es el problema: mientras sean relatos, cualquier cosa que ocurra en el valle les da la razón.

Aquí vas a convertirlas en mecanismos que puedan fallar. Vas a escribir a Malthus y a Boserup como modelos pequeños, hacerlos correr y preguntarle a cada uno qué espera ver en el salario real, en el rendimiento por hectárea, en el producto por hora trabajada, en la edad al matrimonio y en la mortalidad. Descubrirás que varias de las series que se suelen exhibir como prueba no sirven para elegir: una población que crece con salario constante no refuta a Malthus, y una cosecha mayor por hectárea no confirma a Boserup.

Importa porque de esa distinción depende lo que puedas decir sobre una sequía. Cerca del límite, seis años secos matan; lejos de él, encarecen el pan; y qué significa «cerca» lo deciden tanto la tierra disponible como la renta que alguien cobra por ella.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formular** el modelo maltusiano con función de producción, rendimientos decrecientes y respuesta demográfica, y hallar su estado estacionario.
2. **Predecir** el efecto de largo plazo de una mejora técnica de una sola vez, de una epidemia y de progreso técnico continuo.
3. **Reconstruir** el argumento de Boserup, distinguiendo productividad de la tierra y productividad del trabajo.
4. **Simular** en Python una economía agraria con y sin intensificación inducida, sometida a sequías.
5. **Distinguir** causalidad de población a técnica, de técnica a población y de un tercer factor a ambas.
6. **Evaluar** diseños empíricos que explotan cambios exógenos en la capacidad productiva.
7. **Aplicar** el marco a la agricultura de Chile central sin omitir la estructura de propiedad.

**Prerrequisitos:** crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)), demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)) y dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)). Se apoya en paleoclima ([C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md)) y conecta con ciclos seculares ([C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md)) y con depredador-presa ([C085](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md)).

## 🧩 Conceptos clave

**Rendimientos decrecientes.** Cada trabajador adicional sobre la misma tierra y con la misma técnica añade menos cosecha que el anterior. Piensa en un huerto de una cuadra: el primer par de manos lo siembra y lo riega, el décimo apenas encuentra qué hacer. En términos técnicos, el producto marginal del trabajo cae a medida que crece el número de trabajadores. Se confunde con la simple falta de tierra, y no es lo mismo: si los trabajadores nuevos vienen con tierra nueva de igual calidad, el producto por persona se mantiene y no hemos observado ningún rendimiento decreciente.

**Trampa maltusiana.** Es la situación en que cada mejora del bienestar se gasta en tener más gente y el bienestar vuelve donde estaba. Necesita dos ingredientes: que el ingreso por persona baje cuando hay más población sobre la misma tierra, y que la población crezca cuando el ingreso sube. Combinados, el ingreso de largo plazo queda fijo, sea cual sea el nivel técnico. Hay que distinguirla de la pobreza a secas. Una sociedad pobre no está por eso en una trampa; puede serlo porque un tributo pesado le quita el excedente, con una fecundidad que ni siquiera reacciona al ingreso.

**Frenos positivos y preventivos.** Son las dos maneras en que, según Malthus, la población vuelve a ajustarse a los alimentos. Los frenos positivos suben la mortalidad: hambre, enfermedad, guerra. Los preventivos bajan la natalidad: casarse más tarde, el celibato, el control de la fecundidad. Cuando una población pierde habitantes por una deportación militar no estamos ante ninguno de los dos, porque esa pérdida no la causó un ingreso bajo.

**Intensificación inducida.** Es hacer producir más a cada hectárea porque ya no sobra tierra. Se reconoce porque el barbecho (los años de descanso del suelo) se acorta o porque aumenta la inversión por hectárea, en acequias, abonos o terrazas, después de que la densidad creció. La palabra clave es «inducida»: no basta con que la técnica cambie. Si un cultivo nuevo llega por el comercio y se difunde también donde casi no hay gente, hay cambio técnico, pero ninguna presión lo empujó.

**Productividad de la tierra y del trabajo.** Son dos cocientes distintos y la clase depende de no mezclarlos. La productividad de la tierra es el producto por hectárea y año (contando en el denominador los años de barbecho). La del trabajo es el producto por hora trabajada. Si alguien informa que el rendimiento por hectárea se duplicó, todavía no sabemos si los campesinos vivían mejor: las horas pudieron triplicarse.

**Capacidad de carga.** Es cuánta gente puede sostener un territorio de manera duradera, dados una técnica, un nivel de consumo y un acceso al exterior. Se estima dividiendo el producto sostenible por lo que consume una persona, y hay que decir en voz alta los tres condicionantes. Decir que un valle «tiene capacidad para 20.000 habitantes», sin técnica ni comercio, convierte una variable en una constante de la naturaleza.

## 📖 Desarrollo

### Origen intelectual: el argumento de 1798

Malthus publicó la primera versión de su *Ensayo* en 1798, de manera anónima, en polémica con autores que confiaban en una mejora ilimitada de la sociedad. El argumento descansa en dos postulados (el alimento es necesario y la pasión entre los sexos es constante) y en una asimetría: la población puede crecer de manera geométrica, mientras que la producción de alimentos sobre una tierra limitada crecería, en el mejor de los casos, de manera aritmética (geométrica quiere decir que se multiplica por un factor cada periodo, 2, 4, 8, 16; aritmética, que se suma una cantidad fija, 2, 4, 6, 8) (Malthus, 1798). En ediciones posteriores amplió la evidencia y dio más espacio a los frenos preventivos, en particular al retraso del matrimonio.

Conviene leer el argumento en su versión fuerte, que es dinámica y no una profecía de hambre permanente. Malthus no niega que la producción aumente. Sostiene que, si la fecundidad o la supervivencia responden al bienestar, cualquier aumento de la producción será absorbido por más personas, de modo que el nivel de vida de la mayoría tiende a volver a un nivel modesto. La predicción característica es, entonces, extraña: en una economía maltusiana, una mejora técnica se ve en la *densidad de población* y no se ve, a largo plazo, en el *salario*.

### El modelo en tres ecuaciones

La versión didáctica estándar cabe en tres líneas. Sea $N$ la población, $T$ la tierra, $A$ el nivel técnico e $y$ el producto por persona:

$$
Y=A\,T^{\alpha}N^{1-\alpha},\qquad y=\frac{Y}{N}=A\left(\frac{T}{N}\right)^{\alpha},\qquad \frac{\dot N}{N}=\gamma\,(y-\bar y),
$$

con $0<\alpha<1$, $\gamma>0$ e $\bar y$ el ingreso al cual la población se reproduce exactamente. Es un modelo didáctico: no pretende ser la formulación de Malthus, que no escribió estas ecuaciones.

El estado estacionario es el punto de equilibrio donde la población deja de cambiar; se obtiene imponiendo $\dot N=0$, lo que exige $y^*=\bar y$, y por tanto

$$
N^*=T\left(\frac{A}{\bar y}\right)^{1/\alpha}.
$$

De aquí salen tres predicciones. Una mejora de $A$ de una sola vez eleva el ingreso en el corto plazo y, en el largo, deja el ingreso igual y aumenta la población. Una epidemia que elimina a una parte de la población eleva el ingreso de los sobrevivientes por un tiempo, hasta que la población se recupera; volveremos sobre esto en [C114](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md). Y un progreso técnico continuo a tasa $g$ produce un estado con ingreso constante por encima de $\bar y$ y población creciendo a tasa $g/\alpha$. Esta última importa: observar población en crecimiento con salario estancado es compatible con la trampa, incluso es su firma.

Quamrul Ashraf y Oded Galor llevaron esas predicciones a datos entre países para la época preindustrial: encontraron que una mayor productividad de la tierra y un comienzo más temprano de la agricultura se asocian con mayor densidad de población y tienen poca o ninguna asociación con el ingreso por persona, patrón consistente con el modelo (Ashraf y Galor, 2011).

### Boserup: invertir la flecha

En 1965 Ester Boserup publicó un libro breve que invertía la dirección causal. Donde la tradición maltusiana tomaba la técnica agrícola como dada y la población como variable de ajuste, ella tomaba el crecimiento de la población como el factor que induce cambios en la técnica (Boserup, 1965). Su instrumento era una secuencia de sistemas de uso del suelo ordenados por frecuencia de cultivo: barbecho forestal largo, barbecho arbustivo, barbecho corto, cosecha anual y cosecha múltiple.

La parte más importante del argumento, y la que más se pierde, es su contabilidad del trabajo. Acortar el barbecho aumenta el producto por hectárea y año, pero exige desmalezar, abonar, arar, regar y cuidar animales, de modo que el producto por hora tiende a *bajar*. Por eso la gente no intensifica mientras le sobre tierra: intensificar es caro en esfuerzo. La presión demográfica es lo que vuelve preferible trabajar más. Boserup no es, por tanto, una optimista simple: su campesino responde a la escasez trabajando más horas.

En un libro posterior extendió el razonamiento a la relación entre densidad, infraestructura, urbanización y técnica a largo plazo (Boserup, 1981). Y una línea de la teoría del crecimiento tomó una idea emparentada por otro camino: si cada persona tiene alguna probabilidad de producir una idea útil y las ideas pueden compartirse, poblaciones mayores generan más progreso técnico. Michael Kremer argumentó que eso es consistente con la aceleración conjunta de población y técnica a escala de milenios (Kremer, 1993). Nótese que el mecanismo es distinto: en Boserup opera la necesidad; en Kremer, el número de cabezas.

### Síntesis: dos bucles en el mismo diagrama

Los dos argumentos se integran sin dificultad como bucles de retroalimentación. El primero es de balance: más población reduce el ingreso y el menor ingreso frena la población. El segundo conecta la presión con la técnica, con un retardo y con un costo en horas. Qué bucle domina depende de parámetros: la sensibilidad de la técnica a la presión, el retardo de la respuesta, el techo de intensificación disponible y la frecuencia de los shocks.

```mermaid
flowchart TD
    N[Población] -->|más brazos sobre la misma tierra| P[Presión sobre la tierra]
    P -->|rendimientos decrecientes| Y[Ingreso por persona]
    Y -->|frenos positivos y preventivos| N
    P -->|induce, con retardo| I[Intensificación: riego, menos barbecho]
    I -->|más producto por hectarea| Y
    I -->|más horas por unidad de producto| H[Carga de trabajo]
    S[Sequía plurianual] -->|reduce la cosecha| Y
    S -->|puede destruir capital y animales| I
    Q[Propiedad, tributo y precios externos] -->|deciden quién captura la mejora| Y
    Q -->|deciden quién puede invertir| I
```

El último nodo no pertenece a ninguno de los dos modelos originales en su forma elemental y es indispensable para la historia. Una mejora de riego financiada por un hacendado y capturada como renta puede elevar el producto por hectárea, aumentar la población de inquilinos y dejar su ingreso igual. Los datos agregados se verán maltusianos por una razón institucional.

La síntesis más conocida en economía es la teoría unificada del crecimiento, en la que una fase maltusiana larga, con progreso técnico lento alimentado por la escala, da paso a una etapa en que la demanda de capital humano induce a las familias a tener menos hijos y más educados, rompiendo el vínculo entre ingreso y fecundidad (Galor y Weil, 2000). Y en cliodinámica, el componente maltusiano es la base demográfica de los ciclos seculares de Peter Turchin y Sergey Nefedov, donde la presión sobre la tierra se combina con la dinámica de élites y la fiscalidad para producir fases de expansión, estanflación y crisis (Turchin y Nefedov, 2009).

### Medición: cómo se contrasta

El contraste enfrenta un problema de simultaneidad, que quiere decir que población, técnica e ingreso se determinan unos a otros al mismo tiempo. Correlacionar densidad y rendimiento no dice en qué dirección corre la flecha. Hay tres estrategias principales.

La primera explota **shocks a la capacidad productiva**, es decir, golpes de suerte o de desgracia que cambian cuánto puede producir la tierra y que la población local no provocó. El ejemplo más citado es la llegada de la papa al Viejo Mundo. Nathan Nunn y Nancy Qian compararon regiones con distinta aptitud del suelo para el cultivo antes y después de su adopción y estimaron que la papa explica alrededor de una cuarta parte del crecimiento de población y de urbanización del Viejo Mundo entre 1700 y 1900 (Nunn y Qian, 2011). El diseño identifica el efecto de técnica a población, la flecha maltusiana, sin decir nada en contra de la otra.

La segunda explota **shocks a la población** no inducidos por la técnica local, como epidemias o guerras, y pregunta si después de una despoblación se *desintensifica*: se alargan barbechos, se abandonan terrazas, se sustituye cultivo por pastoreo. Si la intensificación es inducida por presión, debería ser en parte reversible. La evidencia arqueológica de sistemas intensivos abandonados en América tras el colapso demográfico posterior a la conquista es relevante aquí; William Denevan ha documentado la extensión y variedad de campos elevados, terrazas y sistemas de riego prehispánicos, así como su historia posterior (Denevan, 2001).

La tercera compara **series largas de salarios y población**. Gregory Clark ha defendido que Inglaterra fue esencialmente maltusiana hasta alrededor de 1800, con salarios reales que se mueven inversamente a la población durante siglos (Clark, 2007). Otros historiadores económicos cuestionan sus series salariales, en particular por lo que omiten sobre días trabajados, y encuentran señales de crecimiento del ingreso antes de esa fecha. Esta disputa recuerda que la variable «ingreso por persona» antes de la estadística moderna es ella misma una reconstrucción.

### Variantes: la trampa bajo un clima variable

Para el caso del bloque importa qué hace la variabilidad. Con cosechas que fluctúan, la población relevante no es la que alimenta el año medio, porque los años malos matan y los buenos no resucitan. Aparecen tres consecuencias.

Primera, el nivel de población sostenible es menor cuanto mayor es la varianza del rendimiento, a igual media, si la mortalidad responde de manera no lineal al déficit. Segunda, la **autocorrelación**, que es la tendencia de los años malos a venir en tandas, importa más que la intensidad de un año aislado: los graneros, el ganado y el crédito amortiguan una mala cosecha y se agotan en la tercera consecutiva. Una megasequía es peligrosa por su duración. Tercera, la intensificación puede aumentar o disminuir la vulnerabilidad: un tranque protege contra un año seco y puede concentrar población que queda expuesta a una sequía de ocho años que vacía el tranque.

Esta última posibilidad, que la respuesta boserupiana prepare una crisis maltusiana mayor, es una hipótesis interesante y fácil de abusar. Para sostenerla en un caso hay que mostrar que la población creció *a causa* de la infraestructura, que la sequía excedió su capacidad de amortiguación y que valles comparables sin esa infraestructura sufrieron menos en proporción.

### Frontera: qué queda abierto

Tres preguntas siguen activas. La primera es la **fuerza del freno**: en varias poblaciones históricas, la respuesta de la mortalidad y de la nupcialidad a los precios de corto plazo existe y es moderada, de modo que el ajuste pudo ser mucho más lento de lo que sugiere el modelo, con décadas o siglos fuera del estado estacionario.

La segunda es el **origen de la innovación**. La presión puede inducir intensificación con técnicas ya conocidas; que induzca técnicas nuevas es una afirmación más fuerte. Los casos de sociedades densas y estancadas y de innovaciones surgidas en contextos de salarios altos hablan contra una relación simple.

La tercera es la **salida**: cómo se escapó de la trampa. Por qué el vínculo maltusiano se rompió, primero en algunas economías y luego en la mayoría, admite respuestas que combinan energía fósil (materia de [C112](../B15-clima-ecologia-y-energia/C112-energia-y-la-escala-de-las-sociedades.md)), transición de la fecundidad, instituciones y ciencia, con pesos muy discutidos. Ninguno de los dos modelos de esta clase, por sí solo, predice la salida.

## 🧮 Ejemplo trabajado

![Tres aldeas ficticias: 400 personas antes del canal, 576 con canal a la larga y 400 con canal y 800 quintales de renta](../../assets/diagramas/clases/C111-ejemplo.svg)

Calculemos el efecto de una mejora de riego en una aldea **ficticia**, primero con lentes maltusianos y después con la contabilidad de Boserup. Usamos $\alpha=0{,}5$, lo que vuelve la aritmética transparente.

**Paso 1. Situación inicial.** La aldea tiene $T=400$ hectáreas, técnica $A=10$ y un ingreso de reproducción $\bar y=10$ quintales por persona y año. Entonces $y=A\sqrt{T/N}$ y el estado estacionario es

$$
N^*=T\left(\frac{A}{\bar y}\right)^2=400\cdot 1=400\text{ personas},
$$

con $Y=10\cdot\sqrt{400\cdot 400}=4.000$ quintales.

**Paso 2. Llega el canal.** Una acequia nueva eleva $A$ de 10 a 12. El primer año, con la misma población, $y=12\cdot\sqrt{1}=12$ quintales por persona, un 20 % más. Es la fotografía que vería un visitante entusiasta.

**Paso 3. El largo plazo maltusiano.** La población crece hasta que el ingreso vuelve a 10:

$$
N^{**}=400\left(\frac{12}{10}\right)^2=400\cdot 1{,}44=576.
$$

La aldea tiene ahora un 44 % más de habitantes, produce $Y=5.760$ quintales y cada persona recibe, otra vez, 10. El rendimiento por hectárea pasó de 10 a 14,4 quintales. El ingreso no cambió.

**Paso 4. Introducir un propietario.** Supongamos que el canal es del hacendado, que cobra como renta el aumento de producto por persona desde el primer año. Los inquilinos siguen recibiendo 10, de modo que no hay impulso demográfico: la población permanece en 400 y la renta es $2\cdot 400=800$ quintales anuales. Mismo canal, resultado opuesto en población. Un historiador que observara «mejora de riego sin crecimiento demográfico» no habría refutado a Malthus.

**Paso 5. La contabilidad de Boserup.** Volvamos a la aldea sin propietario en su estado final, pero supongamos ahora que la técnica regada exige más trabajo. Antes, cada persona trabajaba 1.500 horas al año. Con riego, limpieza de acequias y doble labor, trabaja 2.100. El producto por hora era $10/1500\approx 6{,}67$ quintales por cada mil horas y pasa a $10/2100\approx 4{,}76$, una caída de alrededor de 29 %.

**Paso 6. Tabular.**

| Indicador (ficticio) | Antes | Canal, largo plazo | Canal con renta |
|---|---|---|---|
| Población | 400 | 576 | 400 |
| Producto (quintales) | 4.000 | 5.760 | 4.800 |
| Quintales por hectárea | 10 | 14,4 | 12 |
| Ingreso campesino por persona | 10 | 10 | 10 |
| Renta (quintales) | 0 | 0 | 800 |

**Paso 7. Añadir la sequía.** En la aldea de 576 personas llega una secuencia seca que seca el canal: $A$ vuelve a 10. El ingreso cae a $10\sqrt{400/576}=10\cdot 20/24\approx 8{,}33$, un 17 % bajo el nivel de reproducción. En la aldea con renta, si el hacendado suspende el cobro, los 400 inquilinos obtienen $10\sqrt{1}=10$: la misma sequía no los lleva bajo el umbral.

**Paso 8. Qué aprender.** El rendimiento por hectárea subió en ambos escenarios con canal, de modo que no discrimina entre ellos. Discriminan la población, la renta y la vulnerabilidad posterior. Para un estudio real, la lista de compras documental es: padrones antes y después, arriendos, días de trabajo exigidos y mortalidad en la primera secuencia seca posterior.

## 💻 Práctica en código

El programa simula 400 años de una economía agraria con tres variantes: maltusiana pura, con intensificación inducida por la presión y la misma intensificación bajo un clima con sequías persistentes. La cosecha se multiplica por un factor climático que sigue un proceso autorregresivo; la técnica crece solo cuando el ingreso está bajo un umbral de incomodidad y hasta un techo. Se informan población final, ingreso medio y la peor caída de población en veinticinco años.

```python
import math, random

def simular(induccion, persistencia, sigma, anios=400, semilla=111):
    rng = random.Random(semilla)
    T, alfa, ybar = 400.0, 0.5, 10.0
    A, A_max, N, clima = 10.0, 16.0, 300.0, 0.0
    pob, ing = [], []
    for _ in range(anios):
        clima = persistencia * clima + rng.gauss(0, sigma)
        y = A * math.exp(clima) * (T / N) ** alfa
        r = 0.04 * (y - ybar) / ybar
        if r < 0:
            r *= 2.5                       # la mortalidad responde mas que la natalidad
        N *= math.exp(max(-0.25, min(0.03, r)))
        if y < 1.05 * ybar:                # presion: se invierte en intensificar
            A += induccion * (A_max - A)
        assert N > 0 and A <= A_max + 1e-9, "invariante roto"
        pob.append(N); ing.append(y)
    peor = min(pob[t + 25] / pob[t] - 1 for t in range(100, anios - 25))
    return pob[-1], sum(ing[-200:]) / 200, A, 100 * peor

casos = [
    ("maltusiano, sin clima",     0.000, 0.0, 0.00),
    ("boserup, sin clima",        0.010, 0.0, 0.00),
    ("boserup, anios sueltos",    0.010, 0.0, 0.18),
    ("boserup, sequias largas",   0.010, 0.9, 0.0785),
]
print(f"{'escenario':26s} {'poblacion':>9s} {'ingreso':>8s} {'tecnica':>8s} {'peor 25 anios':>14s}")
for nombre, ind, rho, sig in casos:
    N, y, A, peor = simular(ind, rho, sig)
    print(f"{nombre:26s} {N:9.0f} {y:8.2f} {A:8.2f} {peor:13.1f}%")
```

La primera fila es la trampa en estado puro: la población sube hasta alrededor de 400 y se queda, con ingreso pegado a 10 y técnica inmóvil. En la segunda se activa la intensificación: la técnica sube hacia su techo y la población se multiplica, mientras el ingreso medio sigue cerca del nivel de reproducción. Quien mirase solo el salario no distinguiría estas dos economías.

Las dos últimas filas comparan dos climas construidos para tener una varianza incondicional parecida: en una, los años malos llegan sueltos; en la otra, se agrupan en secuencias porque el proceso es muy persistente. Fíjate en la última columna. La peor caída de población en un cuarto de siglo depende mucho de cómo se organizan en el tiempo los años secos. Es la versión computacional de la diferencia entre un año seco y una megasequía.

Los parámetros son didácticos y varios resultados dependen de ellos. Tres ejercicios de robustez: cambia la semilla en veinte réplicas y reporta la distribución de la última columna; iguala la respuesta de la mortalidad y de la natalidad quitando el factor 2,5; y haz que la técnica pueda *bajar* cuando el ingreso es alto, para simular desintensificación tras una despoblación.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es lo más general. En sociedades agrarias preindustriales, la capacidad productiva de la tierra condicionó cuánta gente vivió en ella, y cuando esa capacidad aumentó por causas ajenas a la población local, como la llegada de cultivos de alto rendimiento calórico, la población creció de forma considerable. También está bien documentado que existió intensificación con costos crecientes en trabajo e inversión: campos elevados, terrazas, riego y barbechos más cortos aparecen en muchas regiones del mundo.

Lo que se sostiene con menos seguridad es la dirección de la flecha. Hay casos convincentes en que la presión demográfica indujo intensificación, pero separarla de otras razones es difícil, porque los mercados, los tributos y el poder político también empujan a producir más por hectárea.

Se discute, en cambio, si el nivel de vida estuvo realmente estancado durante milenios o si hubo etapas largas de mejora antes de la industrialización; la respuesta depende de series de salarios y de producto cuya construcción es disputada. Se discute también cuán fuertes y rápidos fueron los frenos, y si una población mayor produce más innovación.

Hay cosas que estos datos no autorizan a decir. La pobreza de una sociedad no prueba que tuviera demasiada gente. Una hambruna no demuestra que se hubiera superado la capacidad de carga, porque muchas ocurrieron con alimento disponible y fallas de acceso. La presión no siempre encuentra una respuesta técnica. El marco maltusiano no justifica políticas coercitivas sobre la fecundidad, una extrapolación con una historia grave. Y una sequía reconstruida no permite, por sí sola, inferir una crisis demográfica.

## 🌎 Desde Chile y América Latina

América ofrece el mayor experimento involuntario sobre la flecha inversa. El colapso de la población indígena tras la invasión europea, causado por epidemias, guerra, trabajo forzado y desarticulación de las economías locales, fue seguido en muchas regiones por abandono de terrazas, canales y campos elevados. Una lectura boserupiana predice desintensificación al caer la densidad, y algo de eso se observa. Pero la caída vino acompañada de despojo de tierras, tributo, ganado europeo y reasentamientos forzados, de modo que atribuir el abandono solo a la falta de presión demográfica sería absolver a las instituciones.

En Chile central, la historia de la hacienda pone a prueba ambos modelos. La demanda externa de trigo, primero desde Perú y en el siglo XIX desde mercados del Pacífico y del Atlántico, expandió superficies y justificó obras de riego, mientras la población rural permanecía ligada a la tierra mediante el inquilinaje y otras formas de trabajo dependiente (Bauer, 1975). La intensificación y la expansión respondieron en parte a precios externos, que es una causa distinta de la presión local, y la distribución de sus frutos dependió de la propiedad. Es el escenario «canal con renta» del ejemplo trabajado, con todas las complicaciones de un caso real.

Hacia el norte, los sistemas de terrazas y riego atacameños y aymaras muestran intensificación en ambientes donde el factor limitante es el agua antes que la tierra. Allí la variable de presión debe definirse como personas por unidad de caudal aprovechable, y la competencia contemporánea con usos mineros y urbanos cambia el problema. Hacia el sur, leer la sociedad mapuche prerreduccional como economía «extensiva» a la espera de intensificación sería reproducir el argumento con que se justificó ocupar sus tierras. La densidad y el uso del suelo tienen que describirse con sus propios objetivos productivos.

## 🛠️ Taller y ejercicios

**Taller: predicciones cruzadas.** Elige una región chilena o latinoamericana y un periodo de al menos cincuenta años. Escribe tres explicaciones de su trayectoria agraria, una maltusiana, una boserupiana y una institucional, cada una en un párrafo que su defensor firmaría. Luego llena una matriz con seis observables (población, producto por hectárea, horas por persona, salario o ración, renta o arriendo, respuesta a la peor sequía del periodo) y anota qué signo predice cada explicación en cada celda. Busca las dos celdas donde más discrepan y averigua qué fuente podría informarlas. Termina modificando la simulación de la práctica para representar la explicación institucional con una tasa de extracción. Guarda la matriz con sus fuentes y el script: son insumos para el estudio de shock ambiental del bloque. Si lo haces con otras personas, que cada una defienda una explicación y llene la columna de su rival.

**Ejercicio 1 (básico).** Con $\alpha=0{,}5$, $T=900$, $A=8$ e $\bar y=12$, calcula la población y el producto de estado estacionario.

<details>
<summary>Solución</summary>

$N^*=900\,(8/12)^2=900\cdot 4/9=400$ personas. El producto es $Y^*=\bar y N^*=4.800$ unidades, que puede comprobarse con $8\sqrt{900\cdot 400}=8\cdot 600=4.800$.

</details>

**Ejercicio 2 (básico-intermedio).** Una epidemia mata a un 36 % de la población de la aldea del ejercicio anterior sin alterar tierra ni técnica. ¿Cuánto sube el ingreso por persona inmediatamente después? ¿Cuál es el ingreso de largo plazo?

<details>
<summary>Solución</summary>

La población cae a 256. El ingreso pasa a $8\sqrt{900/256}=8\cdot 30/16=15$, un 25 % más que antes. En el largo plazo, sin otros cambios, la población vuelve a 400 y el ingreso a 12. El auge salarial posepidémico es transitorio en este modelo.

</details>

**Ejercicio 3 (intermedio).** Muestra que, si la técnica crece a tasa constante $g$, el modelo tiene una trayectoria con ingreso constante. Calcula ese ingreso para $g=0{,}002$, $\alpha=0{,}5$, $\gamma=0{,}002$ por unidad de ingreso e $\bar y=10$.

<details>
<summary>Solución</summary>

De $y=A(T/N)^\alpha$, la tasa de crecimiento del ingreso es $g-\alpha\dot N/N$. Ingreso constante exige $\dot N/N=g/\alpha$. Sustituyendo la ecuación demográfica, $\gamma(y-\bar y)=g/\alpha$, de donde

$$
y=\bar y+\frac{g}{\alpha\gamma}=10+\frac{0{,}002}{0{,}5\cdot 0{,}002}=12.
$$

La población crece a $0{,}4\%$ anual y el ingreso se mantiene 20 % por encima del nivel de reproducción. Un salario estable con población creciente es la firma de este régimen.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un historiador muestra que en un valle andino la densidad y el número de hectáreas aterrazadas están fuertemente correlacionados a lo largo de cuatro siglos y concluye intensificación inducida por presión. Propón dos explicaciones alternativas y una observación para cada una.

<details>
<summary>Solución</summary>

Primera: causalidad inversa maltusiana, en que las terrazas, construidas por otras razones, elevaron la capacidad y la población creció después; se esperaría que la construcción preceda al aumento demográfico, lo que exige datar ambos con resolución suficiente. Segunda: un tercer factor, como un Estado que exige tributo en maíz, moviliza trabajo para aterrazar y reasienta población; se esperaría que terrazas y población aumenten juntas tras la incorporación política, con arquitectura estatal y depósitos asociados, también en valles de baja densidad previa.

</details>

**Ejercicio 5 (avanzado).** Sea la cosecha por persona $y$ una variable aleatoria con media $\bar y$ y sea la tasa de crecimiento demográfico $r(y)=a(y-\bar y)$ si $y\ge\bar y$ y $r(y)=b(y-\bar y)$ si $y<\bar y$, con $b>a>0$. Demuestra que la tasa esperada es negativa. Calcúlala si $y-\bar y$ toma los valores $+2$ y $-2$ con igual probabilidad, $a=0{,}004$ y $b=0{,}010$.

<details>
<summary>Solución</summary>

Sea $x=y-\bar y$, con $E[x]=0$. Escribimos $E[r]=aE[x^+]-bE[x^-]$, donde $x^+=\max(x,0)$ y $x^-=\max(-x,0)$. Como $E[x]=0$, se tiene $E[x^+]=E[x^-]=m>0$ si $x$ no es degenerada, y por tanto $E[r]=(a-b)m<0$. En el caso numérico, $m=1$ y $E[r]=0{,}004-0{,}010=-0{,}006$, es decir, $-0{,}6\%$ anual, aunque la cosecha media sea exactamente la de reproducción. Para sostener la población, la cosecha media debe ser mayor: la variabilidad reduce la capacidad de carga efectiva.

</details>

## ⚠️ Errores frecuentes

**Leer salario estancado como ausencia de progreso.** En un régimen maltusiano el progreso se manifiesta en densidad. Hay que mirar población y salario juntos.

**Leer rendimiento por hectárea como bienestar.** La intensificación puede elevar el producto por superficie mientras cae el producto por hora. Sin datos de trabajo no hay conclusión sobre el nivel de vida.

**Tratar la capacidad de carga como constante natural.** Depende de técnica, dieta, comercio e instituciones. Una cifra sin esos condicionantes no significa nada.

**Inferir dirección causal de una correlación de largo plazo.** Densidad e intensidad de uso del suelo crecen juntas bajo ambas teorías y bajo varias terceras causas.

**Omitir quién captura el excedente.** Renta, tributo y términos de intercambio pueden producir series de aspecto maltusiano por razones distributivas.

**Ignorar la autocorrelación climática.** Modelar la sequía como años malos independientes subestima el riesgo de crisis, porque los amortiguadores se agotan con la duración.

## ✅ Autoevaluación y rúbrica

Vuelve mentalmente al valle con su acequia nueva y sus años secos. Trata de responder estas preguntas como se las explicarías a quien vive ahí:

1. ¿Por qué el nivel técnico no aparece en el ingreso de estado estacionario del modelo maltusiano?
2. ¿Qué dice Boserup sobre el producto por hora y por qué eso explica que la gente no intensifique antes?
3. ¿Qué diferencia hay entre el mecanismo de Boserup y el de Kremer?
4. ¿Qué identifica el diseño de Nunn y Qian y qué no identifica?
5. Da un escenario institucional en que una mejora de riego no produzca crecimiento demográfico.
6. ¿Por qué una sequía de seis años puede ser mucho más letal que seis sequías separadas?

La matriz del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Formulación de mecanismos | 25 % | Etiquetas sin mecanismo | Tres mecanismos explícitos | Cada uno con sus supuestos institucionales |
| Predicciones | 30 % | Coinciden en todo | Signos por observable | Identifica celdas discriminantes y magnitudes |
| Fuentes | 20 % | Genéricas | Serie o fondo identificado | Fuente con su sesgo y su cobertura temporal |
| Tratamiento del clima | 15 % | Ausente | Peor sequía incluida | Duración y persistencia consideradas |
| Simulación | 10 % | No corre | Corre | Incluye extracción y réplicas con semillas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Con la tierra fija, cada trabajador adicional agrega menos cosecha.
> - En la trampa maltusiana, las mejoras se las come el crecimiento de la población.
> - Boserup plantea que la presión empuja a trabajar la tierra de forma más intensa.
> - Producir más por hectárea puede significar ganar menos por hora de trabajo.
> - También importa quién se queda con el excedente: la pobreza puede venir del reparto.
>
> **Si te quedas con una sola idea:** que se produzca más en la misma tierra no quiere decir que la gente viva mejor.
>
> 💡 **Tip:** Cada vez que veas una serie, pregúntate si es por persona, por hectárea o por hora.
>
> 💡 **Tip:** Sigue los modelos primero con palabras; las ecuaciones se entienden mucho mejor después.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Malthus, T. R. (1798). *An Essay on the Principle of Population*. J. Johnson. — Formulación original. Leer los dos primeros capítulos, preguntando qué variables responden a cuáles.
- Boserup, E. (1965). *The Conditions of Agricultural Growth*. Allen & Unwin. — La inversión causal. Leer los capítulos sobre tipos de barbecho y sobre productividad del trabajo.
- Boserup, E. (1981). *Population and Technological Change*. University of Chicago Press. — Extensión a la larga duración. Leer preguntando qué técnicas considera inducidas y cuáles difundidas.
- Kremer, M. (1993). *Population growth and technological change: One million B.C. to 1990*. Quarterly Journal of Economics. — Escala de población e ideas. Leer el modelo y después pensar qué datos de población antigua lo sostienen.
- Galor, O., Weil, D. N. (2000). *Population, technology, and growth: From Malthusian stagnation to the demographic transition and beyond*. American Economic Review. — Síntesis en teoría del crecimiento. Leer la introducción y la descripción de los tres regímenes.
- Ashraf, Q., Galor, O. (2011). *Dynamics and stagnation in the Malthusian epoch*. American Economic Review. — Contraste entre países de las predicciones sobre densidad e ingreso. Leer atendiendo a cómo se miden ambas.
- Clark, G. (2007). *A Farewell to Alms: A Brief Economic History of the World*. Princeton University Press. — Defensa fuerte de la tesis maltusiana. Leer la primera parte junto con alguna reseña crítica.
- Nunn, N., Qian, N. (2011). *The potato's contribution to population and urbanization: Evidence from a historical experiment*. Quarterly Journal of Economics. — Shock exógeno a la capacidad productiva. Leer la estrategia de identificación.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Componente maltusiano dentro de ciclos con élites y Estado. Leer el capítulo teórico.
- Denevan, W. M. (2001). *Cultivated Landscapes of Native Amazonia and the Andes*. Oxford University Press. — Intensificación prehispánica y su historia posterior. Leer los capítulos andinos con la pregunta por el abandono.
- Bauer, A. J. (1975). *Chilean Rural Society from the Spanish Conquest to 1930*. Cambridge University Press. — Historia agraria del valle central. Leer sobre trigo, riego e inquilinaje antes de modelar el caso chileno.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C110 · Paleoclima y reconstrucción ambiental](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C112 · Energía y la escala de las sociedades →](../B15-clima-ecologia-y-energia/C112-energia-y-la-escala-de-las-sociedades.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
