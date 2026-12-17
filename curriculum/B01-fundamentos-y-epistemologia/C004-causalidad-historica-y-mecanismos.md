<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C003 · Periodización y escalas temporales](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C005 · Epistemología, falsación y predicción →](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C004 · Causalidad histórica y mecanismos

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el análisis contrafactual, los grafos causales y el rastreo de procesos son herramientas establecidas; su aplicación a causas históricas concretas depende de supuestos que los datos rara vez certifican por sí solos.

![Un barril de pólvora, una mecha y una chispa: las distintas causas de la revuelta de Nápoles de 1647](../../assets/diagramas/clases/C004.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué queremos decir cuando decimos que algo «causó» una revolución o una crisis. A veces es una condición de fondo, a veces algo que subió el riesgo y a veces solo lo que fijó la fecha. La clase te enseña a no mezclarlas y a contar el camino que va de la causa al efecto.
>
> **Piénsalo así.** Llegaste tarde al trabajo. ¿La causa fue el taco, haberte acostado a las dos o que no encontrabas las llaves? Las tres respuestas pueden ser ciertas, pero contestan preguntas distintas.
>
> **Al terminar vas a poder** formular una afirmación causal precisa, con su mecanismo, y elegir qué evidencia permitiría distinguirla de la explicación rival.
<!-- /intro -->

## 🏛️ Caso de apertura

El 7 de julio de 1647, en Nápoles, un conflicto en torno a una gabela sobre la fruta desencadenó un levantamiento que puso en cabeza a un pescadero, Tommaso Aniello, conocido como Masaniello, y que abrió meses de revolución contra el gobierno virreinal. Algunas semanas antes había habido desórdenes graves en Palermo, en un contexto de escasez y carestía.

Supongamos que quieres explicar el episodio napolitano. Tienes a mano, al menos, estos hechos: una ciudad muy grande y con población pobre numerosa; años de presión fiscal para financiar las guerras de la Monarquía Hispánica; impuestos sobre bienes de consumo; una coyuntura de subsistencias difícil; tensiones entre nobleza y representantes populares; noticias de otras revueltas; un incidente en el mercado un día concreto.

Ahora intenta responder, uno por uno, a cuatro interrogadores. El primero pregunta: **¿sin cuál de esos hechos no habría habido revuelta?** Te pide causas necesarias y descubrirás que casi ninguno lo es con certeza. El segundo pregunta: **¿cuál de ellos, por sí solo, la habría producido?** Te pide causas suficientes y ninguno lo es. El tercero pregunta: **¿cuál elevó más la probabilidad de revuelta en esa década?** Aquí la presión fiscal parece mejor candidata que el incidente del mercado. El cuarto pregunta: **¿por qué ocurrió en julio de 1647 y no en otro momento?** Ahora el incidente del mercado sube al primer puesto y la presión fiscal, que llevaba años allí, explica mal la fecha.

Los mismos hechos han producido cuatro jerarquías causales distintas sin que hayamos descubierto nada nuevo. J. H. Elliott advirtió que las revoluciones de ese periodo no pueden entenderse sin atender a cómo concebían su situación quienes actuaron, a las lealtades corporativas y al horizonte de lo imaginable (Elliott, 1969), lo que añade un quinto interrogador: qué creían estar haciendo. Antes de discutir qué causó algo conviene saber cuál de estas preguntas está sobre la mesa. El resto de la clase da herramientas para contestarlas sin cambiarlas de contrabando a mitad del argumento.

## 🎯 Propósito

Vuelve a leer lo que acaba de pasar con Nápoles: no descubrimos ningún documento nuevo y, sin embargo, la causa principal cambió cuatro veces. Cambió porque cambió la pregunta. Esto explica una parte sorprendente de las peleas entre historiadores. La revolución inglesa se ha atribuido a la religión, a los impuestos, a la torpeza de Carlos I, a una pequeña nobleza rural (la *gentry*) en ascenso, a esa misma gentry en descenso, a la población y al clima, y a menudo dos autores que parecen contradecirse están contestando a interrogadores distintos.

Lo que vas a aprender hoy es a **hacer una afirmación causal sobre el pasado de modo que se sepa qué evidencia la sostendría y cuál la derribaría**. Te harán falta tres herramientas, y cada una es en el fondo una pregunta incómoda. El contrafactual pregunta: ¿qué habría sido distinto sin esto? El grafo causal, que es un dibujo de flechas, pregunta: ¿qué otra cosa podría estar moviendo a la vez la causa y el resultado? Y el rastreo de procesos pregunta: si ocurrió como dices, ¿qué huella debió quedar en el archivo que tu rival no esperaría?

Las probarás sobre las dos explicaciones más articuladas de la crisis del siglo XVII, la estructural-demográfica (población, élites, fisco) y la climática. Tienen un problema delicioso: las dos predicen pan caro, penuria y desorden. Al terminar sabrás por qué eso vuelve inútil buena parte de la evidencia que se cita a favor de cada una, y qué tendrías que ir a buscar para elegir.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** causa necesaria, suficiente, contribuyente y detonante, con un ejemplo histórico de cada una.
2. **Reformular** una afirmación causal como contrafactual con cláusulas de qué se mantiene fijo.
3. **Dibujar** un grafo causal pequeño e identificar confusores, mediadores y colisionadores.
4. **Mostrar con una simulación** cómo un confusor produce asociación sin efecto y qué hace el ajuste.
5. **Clasificar** observaciones de archivo según las pruebas de aro, pistola humeante y doblemente decisiva.
6. **Actualizar** la credibilidad de dos mecanismos rivales mediante razones de verosimilitud y analizar su sensibilidad.
7. **Redactar** una conclusión causal graduada, con su supuesto más débil a la vista.

**Prerrequisitos:** [C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) a [C003](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md). Probabilidad elemental; la regla de Bayes se explica en el ejemplo. La inferencia causal estadística se profundiza en [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md).

## 🧩 Conceptos clave

**Causa contrafactual.** Algo es causa en este sentido si, de no haber ocurrido, el resultado no se habría dado o habría sido menos probable, dejando igual lo demás que importa. David Lewis le dio su formulación filosófica de referencia (Lewis, 1973). Lo usas cada vez que dices «sin la alcabala nueva no se amotinan». Para que sirva, tienes que decir qué cambias, qué dejas fijo y por qué esperas otro desenlace; de lo contrario cuelas trivialidades como «sin seres humanos no habría habido revolución», que es verdad y no enseña nada.

**Condición INUS.** Piensa en un incendio provocado por un cortocircuito. El cortocircuito solo no basta (hacen falta también cortinas cerca y que nadie esté en casa), pero en esa combinación no sobra; y la combinación entera tampoco era imprescindible, porque la casa pudo arder por una vela. A esa clase de factor, que es lo que casi siempre llamamos «la causa», J. L. Mackie la llamó INUS, por las iniciales en inglés de parte *insuficiente pero no redundante* de una condición *innecesaria pero suficiente* (Mackie, 1974). La prueba es quitarlo: si la combinación deja de bastar, lo era; si la puedes quitar de todas sin que cambie nada, solo acompañaba.

**Mecanismo causal.** Es el cómo: quiénes hicieron qué para que la causa terminara produciendo el efecto. «Sube el impuesto a la fruta, el vendedor lo traslada al precio, el comprador discute, los guardias intervienen, el mercado entero toma partido» es un mecanismo, y cada paso podría dejar rastro. Conviene no confundirlo con un coeficiente estadístico: saber que donde hay más impuestos hay más revueltas, incluso con tres decimales, no te dice ni uno solo de esos pasos.

**Confusor.** Es una tercera cosa que empuja a la vez a la supuesta causa y al resultado, y que por eso los hace aparecer juntos. El ejemplo de siempre: los días de muchos helados hay muchos ahogados, y el confusor es el calor. En historia, una sequía puede encarecer el pan y también dejar sin trabajo a los jornaleros que después se amotinan. No todo lo que anda cerca es confusor: si la variable está *en medio* (la sequía causa hambre y el hambre causa la revuelta, mirando el hambre) es un mediador, y «controlarla» borraría parte del efecto que querías medir.

**Huella diagnóstica.** Es el dato que te deja elegir entre dos explicaciones, porque sería esperable con una y raro con la otra. Funciona como en medicina: la fiebre no distingue entre veinte enfermedades y cierta mancha en la piel señala a una. Pan caro antes de la revuelta es la fiebre, porque la explicación fiscal y la climática lo esperan por igual. Que la revuelta empezara donde la cosecha había sido buena es la mancha. Se mide con un cociente: cuántas veces más probable es el dato bajo una hipótesis que bajo la otra; mientras más lejos de uno, más dice.

**Equifinalidad.** Se puede llegar al mismo final por caminos distintos, igual que se puede quebrar un negocio por deudas o por un incendio. Si una monarquía cae tras perder una guerra y otra tras una disputa sucesoria, sin ningún eslabón importante en común, tienes equifinalidad, y buscar «la causa de las caídas» será una pérdida de tiempo. Ojo con darla por sentada demasiado pronto: dos revueltas con detonantes diferentes y la misma cadena fiscal por debajo recorrieron en lo esencial el mismo camino.

## 📖 Desarrollo

### Origen intelectual: el historiador y la causa

Marc Bloch, en el libro sobre el oficio que dejó inacabado, se detuvo en la trampa de elegir como causa aquello que nos resulta más excepcional o más manipulable, y en la superstición de la causa única (Bloch, 1949). Su ejemplo de fondo es de una modernidad notable: entre los muchos antecedentes de un suceso, llamamos causa al que se desvía de lo que dábamos por constante, de modo que la elección depende de la pregunta. Es la misma lección de los cuatro interrogadores de Nápoles.

Durante buena parte del siglo XX, la filosofía analítica trató de disciplinar esa intuición. Lewis la formalizó con mundos posibles (Lewis, 1973) y Mackie con estructuras de condiciones (Mackie, 1974). James Woodward propuso después una teoría intervencionista especialmente útil para las ciencias: X causa Y si existe una intervención posible sobre X que, en circunstancias apropiadas, cambiaría Y (Woodward, 2003). Para la historia esto plantea una dificultad evidente, porque nadie interviene sobre el siglo XVII. La respuesta habitual es que la intervención puede ser hipotética con tal de que esté bien definida: tiene sentido preguntar por una Castilla con la alcabala congelada; tiene mucho menos sentido preguntar por una Castilla sin modernidad.

### El mecanismo del análisis: grafos causales

Judea Pearl sistematizó una notación que vuelve visibles los supuestos: variables como nodos, influencias causales directas como flechas (Pearl, 2009). El grafo siguiente recoge de forma muy simplificada las dos explicaciones de nuestro caso conductor.

```mermaid
flowchart TD
    P["Crecimiento de población"] --> S["Salario real bajo"]
    K["Anomalía climática"] --> C["Mala cosecha"]
    C --> B["Precio del pan"]
    P --> B
    G["Guerra"] --> F["Presión fiscal"]
    P --> E["Competencia entre élites"]
    F --> E
    B --> M["Movilización popular"]
    S --> M
    F --> M
    E --> A["Coalición de élites disidentes"]
    M --> R["Rebelión mayor"]
    A --> R
    K --> D["Epidemia"]
    D --> M
```

Tres estructuras elementales bastan para leerlo. (Vas a ver el verbo *condicionar*, o *ajustar*: significa comparar solo entre casos que tienen el mismo valor de una variable.) Una **cadena** (clima, cosecha, precio) transmite asociación: los años de clima raro tendrán pan caro. Pero si condicionas en el eslabón intermedio la cortas, porque entre años con la misma cosecha el clima ya no te dice nada nuevo sobre el precio. Una **bifurcación** (población hacia precio y hacia competencia entre élites) genera asociación entre dos efectos de una causa común: precios altos y élites pendencieras irán juntos aunque ninguno cause lo otro. Un **colisionador** (movilización y coalición de élites apuntando ambas a rebelión) funciona al revés: sus causas pueden ser independientes, pero si se selecciona la muestra por el resultado —si se estudian solo las rebeliones mayores— se crea entre ellas una asociación artificial. Entre las rebeliones que triunfaron con poca movilización popular encontraremos mucha disidencia de élites, porque de otro modo no estarían en la muestra.

Esta última estructura debería inquietar a cualquier historiador de revoluciones, ya que la práctica de comparar revoluciones famosas es condicionamiento sobre un colisionador. El grafo no resuelve el problema, pero lo señala antes de que se escriba la conclusión.

Conviene decir también qué no hace el grafo. Las flechas son supuestos. Una flecha ausente es un supuesto aún más fuerte, porque afirma que no hay influencia directa. Dos investigadores que dibujen grafos distintos obtendrán recetas de ajuste distintas, y los datos observacionales por sí solos no siempre permiten decidir entre ellos.

### Medición: qué se entiende por mecanismo

En ciencias sociales la palabra *mecanismo* ha tenido una carrera propia. Jon Elster la defendió como el nivel adecuado de explicación cuando no hay leyes generales: tuercas y tornillos que muestran cómo un resultado pudo producirse (Elster, 1989). Peter Hedström y Petri Ylikoski revisaron después sus usos y subrayaron que una explicación por mecanismos debe mostrar cómo entidades y actividades, organizadas de cierta manera, generan con regularidad el resultado, habitualmente pasando por situaciones, decisiones e interacciones de actores (Hedström y Ylikoski, 2010).

Para medir un mecanismo conviene exigirle cuatro cosas a cada eslabón. Primero, un **actor**: quién hace algo. «El Estado perdió capacidad» oculta si dejaron de pagar los contribuyentes, desertaron los soldados o se negaron a prestar los banqueros. Segundo, una **situación** que explique por qué ese actor actúa así. Tercero, una **temporalidad**: con qué retardo. Cuarto, una **huella**: qué documento, serie o resto material debería existir si el eslabón ocurrió y sobrevivió su registro.

Aplicado a la teoría estructural-demográfica, el eslabón «la sobreproducción de élites genera conflicto» se vuelve: segundones y graduados sin cargo (actores), ante un número de oficios que crece más despacio que ellos (situación), se incorporan a clientelas de oposición a lo largo de una o dos décadas (temporalidad), lo que debería verse en la composición de los séquitos, en peticiones y en trayectorias frustradas de los líderes insurgentes (huellas). Goldstone construye buena parte de su argumento inglés con materiales de ese tipo, incluidos movilidad social y matrícula universitaria (Goldstone, 1991).

### Variantes: rastreo de procesos y contrafactuales disciplinados

Cuando hay pocos casos, la herramienta central es el **rastreo de procesos**: examinar la evidencia interna de un caso para evaluar si un mecanismo operó. Alexander George y Andrew Bennett le dieron su presentación clásica junto al método de casos (George y Bennett, 2005). Stephen Van Evera ordenó las pruebas posibles según lo que ocurre si se superan o se fallan (Van Evera, 1997), y la clasificación se ha vuelto lengua común, recogida y ampliada en manuales como el de Derek Beach y Rasmus Pedersen (Beach y Pedersen, 2013).

Una **prueba de aro** es algo que la hipótesis necesita: fallarla la debilita mucho, superarla la ayuda poco. Que hubiera presión fiscal antes de la revuelta es un aro para la explicación fiscal. Una **prueba de pistola humeante** es algo muy improbable salvo que la hipótesis sea cierta: superarla la refuerza mucho, fallarla la daña poco, porque el documento pudo perderse. Una carta de un cabecilla condicionando su adhesión a la abolición de un impuesto sería de ese tipo. Una **prueba doblemente decisiva** combina ambas propiedades y es rara. Una **prueba de paja en el viento** tiene ambas débiles y es, por desgracia, el tipo más abundante.

El lenguaje bayesiano unifica la clasificación: lo que importa de una observación $E$ es la razón de verosimilitud $P(E\mid H_1)/P(E\mid H_2)$. Un aro tiene una razón muy desfavorable cuando falta; una pistola humeante, una razón muy favorable cuando aparece.

La otra variante es el **contrafactual disciplinado**. Philip Tetlock y Aaron Belkin propusieron criterios para que un experimento mental histórico sea evaluable: antecedente claramente especificado, coherencia entre lo que se cambia y lo que se mantiene, reescritura mínima del pasado, consistencia con conocimiento teórico y estadístico bien establecido, entre otros (Tetlock y Belkin, 1996). Preguntar qué habría ocurrido en Cataluña en 1640 si Olivares no hubiese insistido en la Unión de Armas es más disciplinado que preguntar qué habría ocurrido si España hubiese sido protestante.

### Frontera: causas estructurales, conjunciones y retroalimentación

Tres problemas siguen abiertos y conviene conocerlos desde el principio.

El primero es **comparar causas de distinto tipo**. ¿Cuánto del desorden del XVII se debe al clima y cuánto a la fiscalidad de guerra? Si el resultado requiere la conjunción de ambas, la pregunta por porcentajes no tiene respuesta única: quitando cualquiera desaparece el efecto, de modo que cada una «explica el cien por cien» en sentido contrafactual. Parker construye su síntesis como interacción entre shocks naturales y decisiones políticas que los agravaron (Parker, 2013), y esa estructura se resiste por principio a un reparto aditivo.

El segundo es la **retroalimentación**. Los grafos anteriores no tienen ciclos, pero los procesos históricos sí: la guerra eleva la presión fiscal, la presión fiscal provoca rebelión y la rebelión es guerra. Un grafo de Pearl no admite esos círculos, pero se pueden deshacer poniéndoles fecha a las variables, de modo que la guerra de 1635 cause el impuesto de 1638, que cause la rebelión de 1640. Eso exige datos con resolución mejor que los retardos, el problema de [C003](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md). La alternativa es modelar el sistema dinámico entero, que es el camino del bloque [B09](../B09-dinamica-de-sistemas-y-simulacion/README.md).

El tercero es la relación entre **generalización y caso**. Un diseño con muchos casos puede estimar que la presión fiscal eleva en promedio el riesgo de revuelta sin decir nada seguro sobre Nápoles. Un rastreo de procesos puede mostrar que en Nápoles operó la vía fiscal sin decir con qué frecuencia opera. Ninguna de las dos inferencias sustituye a la otra. Los trabajos más convincentes suelen encadenarlas: el patrón agregado sugiere dónde mirar, el caso comprueba si los eslabones existen y los casos desviados obligan a revisar el grafo.

## 🧮 Ejemplo trabajado

![Probabilidad del mecanismo fiscal en la rebelión ficticia de Ardesia: 50, 67, 95 y 98,6 por ciento, y 93 o 61 por ciento tras los ataques](../../assets/diagramas/clases/C004-ejemplo.svg)

Evaluaremos dos mecanismos para una rebelión **ficticia** en el reino imaginario de Ardesia. Los documentos y todas las probabilidades son inventados con fines didácticos.

**Paso 1. Las hipótesis.** $H_1$, mecanismo fiscal: un nuevo impuesto de guerra rompió el acuerdo entre la corona y la nobleza provincial, que dio cobertura y armas a la protesta. $H_2$, mecanismo climático: dos cosechas perdidas produjeron hambre y una revuelta de subsistencia que arrastró después a otros actores. Para simplificar suponemos que ocurrió una de las dos y solo una, y partimos sin preferencia: $P(H_1)=P(H_2)=0{,}5$, que se lee «la probabilidad de $H_1$ es la misma que la de $H_2$, un medio».

**Paso 2. Tres observaciones de archivo.** $E_1$: existen peticiones nobiliarias contra el impuesto fechadas antes de la primera mala cosecha. $E_2$: una carta de un magnate promete hombres armados a los amotinados a condición de que exijan la abolición del impuesto. $E_3$: la rebelión *no* comenzó en los distritos donde la cosecha fue peor.

**Paso 3. Asignar verosimilitudes.** Antes de calcular, escribimos cuán esperable es cada observación bajo cada hipótesis y por qué. A eso se le llama verosimilitud, y se escribe $P(E\mid H_1)$: la probabilidad de encontrar $E$ *si* $H_1$ fuera cierta (la barra vertical se lee «si» o «dado»). La columna «Razón» divide una por otra y dice cuántas veces más esperable es el dato con la explicación fiscal que con la climática:

| Observación | $P(E\mid H_1)$ | $P(E\mid H_2)$ | Razón | Lectura |
|---|---|---|---|---|
| $E_1$, peticiones previas | 0,90 | 0,45 | 2 | Aro para $H_1$; los nobles se quejan de impuestos casi siempre |
| $E_2$, carta del magnate | 0,30 | 0,03 | 10 | Pistola humeante para $H_1$ |
| $E_3$, geografía sin hambre | 0,70 | 0,20 | 3,5 | Aro que $H_2$ falla |

Obsérvese que $E_1$, la observación que un relato fiscal citaría con más orgullo, es la menos informativa de las tres.

**Paso 4. Actualizar.** Aquí entra la regla de Bayes, que en esta forma es muy simple: tu apuesta de antes, multiplicada por lo que dice cada dato, da tu apuesta de después. Empezábamos uno a uno; el primer dato la deja en dos a uno, el segundo en veinte a uno y el tercero en setenta a uno. Multiplicar así es legítimo solo si, sabiendo cuál hipótesis es la cierta, encontrar un documento no vuelve más probable encontrar los otros. Escrito con símbolos:

$$
\frac{P(H_1\mid E_1,E_2,E_3)}{P(H_2\mid E_1,E_2,E_3)}
=\frac{0{,}5}{0{,}5}\times 2\times 10\times 3{,}5=70 ,
$$

y una apuesta de setenta a uno significa acertar setenta de cada setenta y una veces, de donde

$$
P(H_1\mid E_1,E_2,E_3)=\frac{70}{71}\approx 0{,}986 .
$$

**Paso 5. Atacar el resultado.** Tres ataques razonables. Primero, la carta podría ser una falsificación producida por la fiscalía después de la derrota para justificar confiscaciones; si admitimos esa posibilidad, su razón baja, digamos, de 10 a 2, y las probabilidades a favor pasan a $2\times2\times3{,}5=14$, es decir, $P(H_1)\approx0{,}93$. Segundo, $E_1$ y $E_2$ no son independientes si proceden del mismo archivo nobiliario; contarlas como una sola observación con razón 10 deja $10\times3{,}5=35$. Tercero, un lector partidario de la explicación climática puede partir de $P(H_2)=0{,}9$; con la carta devaluada, sus probabilidades finales a favor de $H_1$ serían $14/9\approx1{,}56$, o sea $P(H_1)\approx0{,}61$.

**Paso 6. Redactar.** «La evidencia favorece el mecanismo fiscal para el inicio de la rebelión ficticia de Ardesia. La conclusión es fuerte si la carta del magnate es auténtica y moderada si no lo es; la prioridad de investigación es su crítica diplomática. El análisis compara dos mecanismos para el inicio y no evalúa si el hambre explica la extensión posterior». Los números no han añadido conocimiento que no tuviéramos. Han obligado a decir de dónde viene la confianza y han identificado el documento del que depende.

## 💻 Práctica en código

El programa construye un mundo sintético en el que conocemos la estructura causal: la sequía eleva la probabilidad de precios altos y eleva, por una vía independiente (pérdida de empleo agrícola), la probabilidad de revuelta. **El efecto del precio sobre la revuelta es exactamente cero.** Después compara tres análisis: la diferencia ingenua, la diferencia estratificada por sequía y la diferencia obtenida cuando el investigador interviene sobre el precio.

```python
import random

def mundo(rng, precio_forzado=None):
    sequia = rng.random() < 0.30
    precio_alto = rng.random() < (0.80 if sequia else 0.20)
    if precio_forzado is not None:
        precio_alto = precio_forzado
    empleo_perdido = rng.random() < (0.75 if sequia else 0.10)
    revuelta = rng.random() < (0.32 if empleo_perdido else 0.04)
    return sequia, precio_alto, empleo_perdido, revuelta

def tasa(filas):
    return sum(f[3] for f in filas) / len(filas)

def diferencia(filas):
    alto = [f for f in filas if f[1]]
    bajo = [f for f in filas if not f[1]]
    return tasa(alto) - tasa(bajo)

rng = random.Random(4)
N = 300_000
obs = [mundo(rng) for _ in range(N)]

ingenua = diferencia(obs)
con_sequia = [f for f in obs if f[0]]
sin_sequia = [f for f in obs if not f[0]]
ajustada = (len(con_sequia) * diferencia(con_sequia) +
            len(sin_sequia) * diferencia(sin_sequia)) / N

do_alto = tasa([mundo(rng, True) for _ in range(N)])
do_bajo = tasa([mundo(rng, False) for _ in range(N)])

print(f"Revuelta con precio alto menos precio bajo, ingenua : {ingenua:+.3f}")
print(f"  dentro de anos de sequia                          : {diferencia(con_sequia):+.3f}")
print(f"  dentro de anos sin sequia                         : {diferencia(sin_sequia):+.3f}")
print(f"Diferencia ajustada por sequia                      : {ajustada:+.3f}")
print(f"Intervencion sobre el precio, do(alto) - do(bajo)   : {do_alto - do_bajo:+.3f}")

# seleccion por el resultado: dos causas independientes parecen ligadas
rng = random.Random(44)
casos = [(rng.random() < 0.3, rng.random() < 0.3) for _ in range(N)]
revueltas = [(a, b) for a, b in casos if (a or b)]
def p_b(filas, a):
    s = [b for x, b in filas if x == a]
    return sum(s) / len(s)
print(f"Todos los anos   : P(elite|hambre)={p_b(casos, True):.2f}  P(elite|sin hambre)={p_b(casos, False):.2f}")
print(f"Solo con revuelta: P(elite|hambre)={p_b(revueltas, True):.2f}  P(elite|sin hambre)={p_b(revueltas, False):.2f}")
```

La primera línea muestra una asociación apreciable, del orden de diez puntos porcentuales: en este mundo, los años de pan caro tienen claramente más revueltas. Un investigador con esa tabla y un buen relato sobre economía moral escribiría un artículo convincente. Las dos líneas siguientes muestran que dentro de los años de sequía, y dentro de los años sin ella, la diferencia se desploma hasta valores próximos a cero. La cuarta línea combina los estratos y la quinta confirma el diagnóstico por la vía directa: fijar el precio desde fuera no cambia la frecuencia de revueltas.

Las dos últimas líneas ilustran el colisionador. En el conjunto de todos los años, hambre y disidencia de élites son independientes: conocer una no informa sobre la otra. Entre los años con revuelta aparece una relación negativa muy fuerte, fabricada íntegramente por la selección. Como extensión, añade un efecto verdadero del precio a la probabilidad de revuelta y comprueba que la estimación ajustada lo recupera; después ajusta por `empleo_perdido` en lugar de por sequía y explica por qué también funciona aquí.

## ⚖️ Qué sostiene la evidencia y qué no

De los puntos lógicos de la clase podemos estar seguros. Una causa común puede juntar dos cosas que no se afectan, mirar solo los casos con revuelta puede ligar dos causas que eran independientes y un dato igual de esperable bajo dos hipótesis no sirve para elegir entre ellas. No hace falta creer nada sobre la historia para aceptarlo: la simulación de la práctica te lo muestra en un mundo que programaste tú.

La confianza es menor, aunque real, en que un rastreo de procesos bien hecho pueda establecer que un mecanismo operó en un caso concreto. Menor porque las verosimilitudes las pone el investigador, porque solo compite contra los rivales que se le ocurrieron y porque no todos los documentos sobreviven por igual. Dos personas competentes pueden darle pesos distintos a la misma carta; escribir los números no elimina ese desacuerdo, pero deja a la vista dónde está. Con una reserva parecida podemos decir que la presión fiscal ligada a la guerra, la carestía y el conflicto entre élites estuvieron implicados en varias de las grandes revueltas europeas de la década de 1640, algo en lo que convergen estudios hechos desde posiciones teóricas distintas (Elliott, 1969; Goldstone, 1991; Parker, 2013).

Lo que se discute es cuánto pesa cada cosa y hasta dónde se generaliza. Trevor-Roper puso el nudo en lo que costaba un Estado cortesano (Trevor-Roper, 1959); la teoría estructural-demográfica lo pone en una presión de fondo que alimenta a la vez fisco, élites y movilización; la lectura climática da un papel mayor a golpes venidos de fuera de la sociedad. Si dibujas los tres grafos verás que comparten muchas flechas, y ahí está la trampa: buena parte de la evidencia que cada bando cita cae sobre flechas compartidas. Se discute incluso el método de esta clase. Hay quien piensa que ponerle probabilidades a la lectura de fuentes disfraza de rigor un juicio subjetivo, y la objeción tiene fuerza; una respuesta razonable es usar los números para probar qué pasa si cambian y para localizar el desacuerdo, sin presentarlos como mediciones.

Y hay tres cosas que no se siguen de nada de esto. No se puede repartir en porcentajes la culpa de una crisis que necesitó varias causas a la vez, igual que no tiene sentido preguntar qué porcentaje de un fuego se debe al oxígeno. No es cierto que, por no poder experimentar, toda afirmación causal sobre el pasado sea ilegítima. Y encontrar un mecanismo plausible no muestra que haya operado: casi cualquier resultado histórico admite varias cadenas verosímiles.

## 🌎 Desde Chile y América Latina

La noche del 13 de mayo de 1647, menos de dos meses antes del levantamiento napolitano, un terremoto destruyó Santiago de Chile y mató a una parte considerable de sus habitantes; a la catástrofe siguieron penurias y enfermedad. Diego Barros Arana reconstruyó el episodio y la respuesta de las autoridades en su historia general (Barros Arana, 1884). El caso es un excelente ejercicio de causalidad porque ofrece algo poco frecuente: **un shock mayor y en gran medida exógeno a la política**. Nadie provocó el terremoto con su fiscalidad.

Esa exogeneidad permite plantear con limpieza preguntas que en otros contextos están contaminadas. Si la penuria súbita bastara para producir rebelión, Santiago debió ser un lugar de alto riesgo. La discusión posterior giró, en cambio, en torno a la reconstrucción, a la continuidad de la ciudad en su emplazamiento y a las peticiones de alivio de cargas tributarias. Para explicar por qué un golpe de esa magnitud no abrió una crisis política comparable a la napolitana hay que introducir variables: tamaño de la ciudad, cohesión de la élite local, amenaza militar compartida en la frontera, dependencia del situado y la existencia de canales de petición. Cada una sugiere un mecanismo y huellas que podrían buscarse.

A escala regional, el siglo XVII andino ofrece otro caso de manual. La relación entre la economía minera, la fiscalidad y la estabilidad del virreinato peruano no admite una flecha única: Andrien mostró que la crisis de la hacienda se entiende junto con cambios en la economía regional y con la capacidad de actores locales para retener recursos y resistir exigencias (Andrien, 1985). Un grafo causal para el Perú que copie el de Castilla omitiría nodos decisivos, entre ellos la mita, las comunidades indígenas como actor y la opción de evadir por migración. Parte del trabajo cliodinámico en América Latina consiste en redibujar el grafo antes de estimar nada.

## 🛠️ Taller y ejercicios

**Taller: el juicio de mecanismos.** Elige una revuelta, un motín o una crisis política de la que puedas leer una monografía. Vas a hacer los tres papeles de un juicio, uno después de otro. Primero eres la defensa de un mecanismo: dibuja su grafo causal con no más de ocho nodos y propone tres observaciones de archivo, clasificadas según Van Evera. Después eres la defensa del rival más fuerte y haces lo mismo, con idéntico cariño. Por último eres quien juzga: asigna verosimilitudes a todas las observaciones, incluidas las que te incomodan, y redacta una sentencia de dos páginas con qué eslabones son compartidos, qué observación sería más diagnóstica, qué se concluye con la evidencia disponible y qué documento habría que ir a buscar. Si lo haces con otras personas, repártanse los tres papeles.

**Ejercicio 1 (básico).** Clasifica como causa necesaria, suficiente, contribuyente o detonante, razonando: (a) la existencia de un impuesto sobre la fruta para un motín *contra ese impuesto*; (b) un altercado en el mercado el día del estallido; (c) veinte años de presión fiscal.

<details>
<summary>Solución</summary>

(a) Necesaria, en parte por definición: no puede haber un motín contra un impuesto que no existe, lo que muestra que la necesidad depende de cómo se describa el efecto. Un motín ese año por otro motivo seguía siendo posible. (b) Detonante: explica la fecha y probablemente es sustituible por otro incidente. (c) Contribuyente: eleva la probabilidad durante un periodo largo, sin ser suficiente ni claramente necesaria.

</details>

**Ejercicio 2 (básico-intermedio).** En el grafo «guerra → impuesto → revuelta» y «guerra → reclutamiento → revuelta», quieres estimar el efecto total de la guerra sobre la revuelta. ¿Debes ajustar por impuesto? ¿Y si quieres el efecto del impuesto sobre la revuelta?

<details>
<summary>Solución</summary>

Para el efecto total de la guerra no debe ajustarse por impuesto, porque es un mediador y el ajuste eliminaría una de las vías por las que la guerra actúa. Para el efecto del impuesto sobre la revuelta sí hay que bloquear el camino por detrás: la guerra es confusor, pues causa el impuesto y, por la vía del reclutamiento, la revuelta. Ajustar por guerra o por reclutamiento cierra ese camino.

</details>

**Ejercicio 3 (intermedio).** Tienes $P(H_1)=0{,}3$. Observas un documento con $P(E\mid H_1)=0{,}6$ y $P(E\mid H_2)=0{,}1$. Calcula la probabilidad posterior de $H_1$, con $H_2$ como única alternativa.

<details>
<summary>Solución</summary>

Las probabilidades a favor iniciales son $0{,}3/0{,}7=3/7$ y la razón de verosimilitud es 6. Las posteriores son $18/7\approx2{,}57$, de modo que $P(H_1\mid E)=18/25=0{,}72$. Un documento bastante diagnóstico llevó la hipótesis de minoritaria a preferida, pero deja más de una probabilidad en cuatro para la rival.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un estudio de doce revoluciones exitosas encuentra que aquellas con ejércitos estatales fuertes tuvieron crisis fiscales más profundas, y concluye que los ejércitos fuertes generan crisis fiscales. Propón una explicación alternativa basada únicamente en la selección de la muestra.

<details>
<summary>Solución</summary>

El éxito revolucionario es un colisionador: es menos probable con un ejército fuerte y más probable con una crisis fiscal profunda. Entre las revoluciones que triunfaron, las que enfrentaron un ejército fuerte necesitaron probablemente una crisis fiscal mayor para ganar. La correlación positiva puede surgir sin que los ejércitos tengan efecto alguno sobre la fiscalidad. Para distinguir habría que incluir periodos sin revolución y rebeliones derrotadas.

</details>

**Ejercicio 5 (avanzado).** Aplica los criterios de un contrafactual disciplinado a la afirmación: «Sin la erupción de Huaynaputina en 1600 no habría habido crisis general del siglo XVII». Reformúlala en una versión evaluable.

<details>
<summary>Solución</summary>

El antecedente está bien especificado, pero el consecuente es enorme y heterogéneo, el retardo hasta las revueltas de 1640 es de cuatro décadas y los efectos climáticos de una erupción individual duran típicamente unos pocos años, de modo que la afirmación choca con conocimiento establecido. Una versión evaluable sería: «Sin la erupción de 1600, los rendimientos agrícolas de 1601 en determinadas regiones con series disponibles habrían sido mayores». Tiene mecanismo corto, unidad definida, ventana acotada y datos que podrían contradecirla. Extenderla hacia consecuencias políticas exige añadir y probar cada eslabón.

</details>

## ⚠️ Errores frecuentes

**Cambiar de pregunta a mitad del argumento.** Empezar preguntando por qué subió el riesgo de revuelta en una década y terminar explicando por qué estalló un martes mezcla causa contribuyente y detonante, y permite que cualquier evidencia parezca favorable.

**Contar como apoyo lo que ambos rivales predicen.** Acumular ejemplos de penuria antes de revueltas no discrimina entre explicaciones que comparten ese eslabón. Antes de citar una observación hay que preguntar qué esperaba la otra hipótesis.

**Ajustar por todo lo disponible.** Añadir controles puede cerrar caminos confusores, pero también bloquear mediadores o abrir colisionadores. La lista de controles se decide con un grafo.

**Tratar el silencio como prueba de aro fallida.** Que no se conserve la correspondencia de los conspiradores es muy esperable bajo casi cualquier hipótesis. Una ausencia solo cuenta en contra cuando había buena probabilidad de encontrar la huella de haber existido.

**Multiplicar razones de fuentes dependientes.** Tres cronistas que copian a un mismo autor son una observación. Tratarlos como tres infla la confianza de forma exponencial.

**Confundir un mecanismo plausible con uno demostrado.** La fluidez del relato no es evidencia. Cada eslabón debe tener su huella y al menos los críticos deben haberse buscado.

## ✅ Autoevaluación y rúbrica

Imagina que te toca declarar como perito en el caso de Masaniello y que te pueden preguntar cualquier cosa de lo anterior. Ensaya por escrito tus respuestas, sin la clase delante:

1. ¿Por qué la jerarquía de causas de un mismo suceso cambia con la pregunta? Ilustra con un caso distinto de Nápoles.
2. Define confusor, mediador y colisionador con un ejemplo histórico de cada uno.
3. ¿Qué ocurre con una hipótesis que supera una prueba de aro? ¿Y con una que la falla?
4. En el ejemplo de Ardesia, ¿por qué la observación $E_1$ aportaba poco pese a parecer muy favorable?
5. ¿Por qué no puede repartirse en porcentajes la responsabilidad de dos causas que actúan en conjunción?
6. ¿Qué vuelve valioso, desde el punto de vista causal, un shock exógeno como un terremoto, y qué no permite concluir por sí solo?

La sentencia del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Precisión de la pregunta causal | 20 % | Mezcla preguntas | Una pregunta definida | Distingue además fecha, riesgo y extensión |
| Grafos rivales | 25 % | Listas de factores | Dos grafos con flechas justificadas | Identifica eslabones compartidos y posibles colisionadores |
| Valor diagnóstico de la evidencia | 25 % | Acumula ejemplos | Clasifica pruebas | Asigna verosimilitudes bajo ambas hipótesis |
| Sensibilidad | 15 % | Ausente | Ataca un supuesto | Identifica el documento del que depende la conclusión |
| Conclusión graduada | 15 % | Veredicto tajante | Graduada | Declara qué queda sin evaluar |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - «Causa» se usa para cosas distintas y conviene decir cuál.
> - Una forma de pensarla es preguntarse qué habría pasado sin ella.
> - Un mecanismo cuenta los pasos intermedios entre la causa y el efecto.
> - Evidencia que las dos hipótesis predicen no ayuda a elegir entre ellas.
> - Agregar todos los controles que tengas a mano puede empeorar el análisis.
>
> **Si te quedas con una sola idea:** antes de discutir qué causó algo, ponte de acuerdo en qué estás llamando causa.
>
> 💡 **Tip:** Cuando un término se ponga técnico (por ejemplo, condición INUS), vuelve a un caso cotidiano: un incendio y el fósforo que lo inició.
>
> 💡 **Tip:** Dibuja las flechas en un papel. Un esquema de tres cajas aclara más que releer el párrafo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bloch, M. (1949). *Apologie pour l'histoire ou Métier d'historien*. Armand Colin. — Reflexión de un historiador sobre causas y fuentes. Leer las páginas sobre el análisis histórico preguntando cómo se elige «la» causa.
- Lewis, D. (1973). *Causation*. The Journal of Philosophy. — Formulación clásica de la teoría contrafactual. Leer la primera mitad para la noción de dependencia causal.
- Mackie, J. L. (1974). *The Cement of the Universe: A Study of Causation*. Clarendon Press. — Condiciones INUS. Ir al capítulo sobre regularidades causales.
- Woodward, J. (2003). *Making Things Happen: A Theory of Causal Explanation*. Oxford University Press. — Teoría intervencionista. Leer preguntando qué cuenta como intervención bien definida sobre el pasado.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*. Cambridge University Press. — Grafos causales y criterios de ajuste. Empezar por el primer capítulo.
- Elster, J. (1989). *Nuts and Bolts for the Social Sciences*. Cambridge University Press. — Introducción breve a la explicación por mecanismos. Buena primera lectura.
- Hedström, P., Ylikoski, P. (2010). *Causal mechanisms in the social sciences*. Annual Review of Sociology. — Revisión del concepto y de sus usos. Leer antes de escribir la palabra mecanismo en un proyecto.
- George, A. L., Bennett, A. (2005). *Case Studies and Theory Development in the Social Sciences*. MIT Press. — Presentación clásica del rastreo de procesos. Ir al capítulo correspondiente.
- Van Evera, S. (1997). *Guide to Methods for Students of Political Science*. Cornell University Press. — Origen de la clasificación de pruebas usada en la clase. Leer el primer capítulo.
- Beach, D., Pedersen, R. B. (2013). *Process-Tracing Methods: Foundations and Guidelines*. University of Michigan Press. — Manual con tratamiento bayesiano de la evidencia de caso. Usar al preparar el taller.
- Tetlock, P. E., Belkin, A. (Eds.) (1996). *Counterfactual Thought Experiments in World Politics: Logical, Methodological, and Psychological Perspectives*. Princeton University Press. — Criterios para contrafactuales históricos. Leer el capítulo introductorio.
- Elliott, J. H. (1969). *Revolution and continuity in early modern Europe*. Past & Present. — Las revueltas del periodo desde las concepciones de los actores. Leer como contrapeso a explicaciones puramente estructurales.
- Trevor-Roper, H. R. (1959). *The General Crisis of the Seventeenth Century*. Past & Present. — Una explicación causal fuerte de la crisis. Intentar dibujar su grafo.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — El mecanismo estructural-demográfico con sus eslabones. Leer el caso inglés buscando huellas.
- Parker, G. (2013). *Global Crisis: War, Climate Change and Catastrophe in the Seventeenth Century*. Yale University Press. — Interacción entre clima y decisiones políticas. Preguntar qué observaciones serían diagnósticas.
- Andrien, K. J. (1985). *Crisis and Decline: The Viceroyalty of Peru in the Seventeenth Century*. University of New Mexico Press. — Hacienda y economía regional en el Perú. Leer para redibujar el grafo en un contexto colonial.
- Barros Arana, D. (1884). *Historia jeneral de Chile*. Rafael Jover. — Obra en varios tomos con la narración del terremoto de 1647 y sus secuelas. Consultar el tomo correspondiente con atención a sus fuentes.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C003 · Periodización y escalas temporales](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C005 · Epistemología, falsación y predicción →](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
