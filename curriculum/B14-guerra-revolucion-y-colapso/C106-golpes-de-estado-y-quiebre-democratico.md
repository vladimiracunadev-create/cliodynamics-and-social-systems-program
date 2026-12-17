<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C105 · Teorías de la revolución en cuatro generaciones](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C107 · Colapso: Tainter, el Bronce Final y los mayas →](../B14-guerra-revolucion-y-colapso/C107-colapso.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C106 · Golpes de Estado y quiebre democrático

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — hay bases de golpes consistentes y regularidades robustas sobre su distribución; los mecanismos, la «trampa del golpe» como efecto causal y la medición de la erosión gradual siguen en discusión.

![Dos caminos al quiebre democrático: un golpe que se ejecuta en una mañana y una erosión por escalones que tarda años](../../assets/diagramas/clases/C106.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De dos maneras en que se quiebra un orden político: el golpe de Estado, dado desde dentro del propio Estado y normalmente con armas, y la erosión, en que un gobierno elegido va desmontando de a poco los controles que podrían sacarlo. La clase enseña a distinguirlas y a clasificar con una regla pareja.
>
> **Piénsalo así.** Una organización puede perder su independencia porque un día alguien cambia las chapas y se queda dentro, o porque durante años se van modificando los estatutos, una cláusula por vez, hasta que ya no hay cómo remover a la directiva. Lo segundo no tiene fecha de portada.
>
> **Al terminar vas a poder** codificar un quiebre político con una definición explícita, sin que dependa de tu simpatía por sus protagonistas.
<!-- /intro -->

## 🏛️ Caso de apertura

El golpe de Estado no esperó a que terminaran las independencias hispanoamericanas: fue uno de sus instrumentos desde el comienzo. En Chile, José Miguel Carrera llegó al poder en 1811 mediante una sucesión de movimientos militares, entre septiembre y diciembre, que terminó con la disolución del primer Congreso Nacional. En el Río de la Plata, el movimiento de octubre de 1812 encabezado, entre otros, por San Martín y la Logia Lautaro derribó al Primer Triunvirato. En México, la independencia se consumó con un jefe realista que cambió de bando y fue después proclamado emperador en medio de presión militar, y que disolvió el Congreso en 1822.

Aplica a estos episodios la pregunta de definición. Para que haya golpe contra un ejecutivo tiene que haber un ejecutivo reconocible. ¿Lo era una junta formada meses antes en nombre de un rey cautivo? Para que la acción sea ilegal tiene que haber una legalidad vigente. ¿Cuál, en 1811: la monárquica, la de la junta, la del Congreso recién reunido? Para que los autores pertenezcan al aparato estatal tiene que haber distinción entre ejército del Estado y facción armada. ¿Existía?

Ahora aplica la pregunta de mecanismo. Lo que se observa en 1811 es reconocible en golpes de siglo y medio después: un grupo pequeño de oficiales ocupa o amenaza puntos clave de la capital, exige cambios antes de que otros puedan organizarse y apuesta a que las demás unidades, al verlo en marcha, preferirán no resistir. El resultado depende menos de cuántos soldados tiene que de cuántos creen los demás que van a obedecerle.

Antes de seguir, escribe dos cosas: cómo codificarías los movimientos de Carrera en una base de golpes, con una regla que estarías dispuesto a aplicar igual a un episodio del siglo XX que te resulte políticamente antipático o simpático; y qué observación, hecha la noche anterior, te habría permitido estimar la probabilidad de que triunfaran.

## 🎯 Propósito

Intentar codificar a Carrera en 1811 produce una incomodidad útil, porque cada palabra de la definición —ejecutivo, ilegal, aparato estatal— se vuelve discutible. Y la incomodidad no desaparece con casos más cercanos. Llamar golpe a una destitución parlamentaria, o negarle el nombre a una intervención militar porque después hubo elecciones, son decisiones de codificación que la política disputa y que tú no puedes tomar según a quién le tengas simpatía.

De ahí la primera distinción de la clase. Un golpe es un evento: tiene fecha, autores y puede fracasar. Un quiebre democrático es la pérdida de lo que hacía democrático a un régimen, puede tardar años y a veces lo conduce el propio gobierno elegido, desmontando por partes los controles que podrían sacarlo, sin que ningún día merezca la portada. Si cuentas solo golpes, esas democracias te seguirán pareciendo vivas.

Después vendrán tres problemas. Por qué un grupo pequeño de oficiales puede derribar a un gobierno, algo que se entiende pensando en lo que cada comandante espera que hagan los demás. Si un golpe hace más probable el siguiente o si ciertos países simplemente tienen más de todo. Y cómo analizar Chile en 1973 con dos explicaciones rivales, poniéndolas a predecir cosas distintas, sin que la tarea de explicar cómo se llegó a la crisis diluya la responsabilidad por lo que hicieron quienes tomaron el poder.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Aplicar** la definición de golpe de Powell y Thyne a episodios de frontera.
2. **Explicar** el golpe como problema de coordinación dentro de las fuerzas armadas.
3. **Contrastar** explicaciones estructurales, institucionales y de actores del quiebre democrático.
4. **Simular** cómo la heterogeneidad entre países produce una «trampa del golpe» aparente.
5. **Distinguir** golpe militar, autogolpe y erosión ejecutiva gradual con indicadores.
6. **Evaluar** la evidencia sobre qué regímenes siguen a un golpe.
7. **Analizar** 1973 en Chile con hipótesis rivales y fuentes identificadas.

**Prerrequisitos:** distribución de poder y representación ([C040](../B07-instituciones-cohesion-y-poder/C040-distribucion-de-poder-y-representacion.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), análisis de supervivencia ([C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md)) de manera recomendable, teorías de la revolución ([C105](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md)) y el caso chileno longitudinal ([C066](../B11-historia-comparada-america-latina-y-chile/C066-chile-caso-longitudinal.md)).

## 🧩 Conceptos clave

**Golpe de Estado.** Es el intento ilegal y a la vista de todos, hecho por militares u otras élites que forman parte del aparato estatal, de deponer al ejecutivo en ejercicio. Jonathan Powell y Clayton Thyne lo formularon así y dan por exitoso el intento cuando los autores retienen el poder al menos siete días (Powell y Thyne, 2011). La definición deja fuera casos que a veces se mencionan en la prensa como golpes: una insurrección popular sin participación de actores estatales o una invasión extranjera pueden derribar gobiernos y no lo son.

**Problema de coordinación militar.** Imagina a cada comandante de unidad pensando «quiero estar del lado que gane», sabiendo que quién gana depende de lo que hagan los demás comandantes. Eso es un problema de coordinación, y explica por qué en las primeras horas de un golpe importan tanto los anuncios, el control de las comunicaciones y las señales de que el desenlace ya es inevitable. No es lo mismo que una campaña militar prolongada entre dos ejércitos que ya eligieron bando, que se decide por fuerza relativa y se describe mejor como guerra civil.

**Autogolpe.** Es la ruptura del orden constitucional realizada por el propio jefe de gobierno para anular otros poderes o extender su mandato. Se reconoce porque el ejecutivo en ejercicio disuelve o neutraliza por vías ilegales al legislativo o a la judicatura, o suspende la constitución. Se confunde con la disolución del parlamento que la constitución prevé y que va seguida de elecciones en plazo, que es un mecanismo normal y no autogolpe.

**Erosión democrática ejecutiva.** Es el debilitamiento gradual de las elecciones competitivas, los derechos y los controles por obra de un gobierno que llegó al poder con votos. Su dificultad es que no tiene una fecha. Se documenta mostrando una secuencia de cambios atribuibles al ejecutivo en al menos dos dimensiones, por ejemplo independencia judicial y administración electoral, con un efecto acumulado sobre la posibilidad de alternancia. Nancy Bermeo distingue esta vía de los golpes clásicos (Bermeo, 2016). Una reforma impopular, aprobada por mayorías, que se puede revisar y que no afecta la competencia futura, no es erosión por sí sola.

**Trampa del golpe.** Es la hipótesis de que sufrir un golpe aumenta la probabilidad de sufrir otros. Como afirmación causal exige que, para el mismo país y con las mismas condiciones de fondo, haber vivido un golpe eleve el riesgo futuro. Es distinta de la observación de que los países con golpes pasados tienen más golpes futuros, que es compatible con que ciertos países sean siempre más propensos y el golpe anterior no haya hecho nada.

## 📖 Desarrollo

### Qué se cuenta

La base de Powell y Thyne registra del orden de 450 intentos de golpe en el mundo entre 1950 y 2010, con una tasa de éxito cercana a la mitad. Su principal virtud es una definición estrecha y aplicable, construida tras comparar listas anteriores que discrepaban. Esa estrechez tiene consecuencias: deja fuera autogolpes, cae con dureza sobre episodios donde la frontera entre renuncia y deposición es borrosa y depende de fuentes periodísticas para detectar intentos fallidos, que son precisamente los que un gobierno puede ocultar o inventar.

Este último punto merece atención. Un golpe fracasado en secreto puede no existir en la base, y un «complot descubierto» puede ser un pretexto para purgar opositores. La serie de intentos está, por tanto, filtrada por la conducta de los gobiernos que la generan. Cualquier estudio sobre determinantes de los intentos debería repetir sus análisis solo con golpes exitosos, que son mucho más difíciles de ocultar.

### Por qué triunfa o fracasa un golpe

Edward Luttwak escribió un libro provocadoramente redactado como manual de instrucciones, que contiene una idea analítica central: la burocracia y las fuerzas armadas de un Estado moderno obedecen a quien parece mandar, de modo que capturar los símbolos y nodos del mando puede bastar para capturar la obediencia (Luttwak, 1968).

Naunihal Singh convirtió esa intuición en teoría y la contrastó con entrevistas y datos, con especial atención a Ghana. El golpe es un juego de coordinación: la mayoría de los oficiales no quiere pelear contra sus compañeros ni quedar en el bando perdedor, de modo que el resultado depende de qué expectativas logra fijar cada parte. De ahí predicciones específicas: controlar la radio o su equivalente importa por lo que permite anunciar; los golpes lanzados desde la cúpula parten con ventaja para generar hechos consumados, y los lanzados desde rangos bajos tienen menor probabilidad de éxito (Singh, 2014).

Milan Svolik sitúa el problema en una perspectiva más amplia del gobierno autoritario, donde el dictador enfrenta dos conflictos: controlar a la población y compartir el poder con sus aliados. Recurrir al ejército para lo primero fortalece al actor que puede derribarlo en lo segundo (Svolik, 2012). Esto explica por qué muchos gobernantes fragmentan sus fuerzas de seguridad y aceptan, a cambio, un ejército menos eficaz.

### Por qué quiebran las democracias

La literatura clásica sobre el quiebre reaccionó contra explicaciones puramente estructurales. Juan Linz y Alfred Stepan coordinaron un programa que ponía en el centro decisiones de actores, pérdida de eficacia y legitimidad, aparición de problemas declarados irresolubles y conducta de oposiciones leales, semileales y desleales (Linz y Stepan, 1978). Guillermo O'Donnell había propuesto, para Argentina y Brasil, una explicación más estructural: en cierta fase de la industrialización, coaliciones de militares, tecnócratas y capital impondrían regímenes burocrático-autoritarios para excluir a un sector popular activado (O'Donnell, 1973).

El trabajo comparado posterior estableció una regularidad fuerte: las democracias de ingreso alto quiebran muy rara vez, y la supervivencia democrática aumenta marcadamente con el ingreso por habitante (Przeworski et al., 2000). Pero América Latina muestra los límites del ingreso como explicación. Scott Mainwaring y Aníbal Pérez-Liñán argumentan, con un estudio de la región a lo largo del siglo XX, que las preferencias normativas de los actores por la democracia, la radicalidad de sus objetivos de política y el entorno internacional explican mejor la supervivencia que el nivel de desarrollo (Mainwaring y Pérez-Liñán, 2013).

```mermaid
flowchart TD
    A[Polarización y crisis de eficacia] --> B{¿Los actores relevantes prefieren la democracia?}
    B -->|Sí| C[Negociación, alternancia o reforma]
    B -->|"No: oposición armada o estatal"| D[Se prepara un golpe]
    B -->|"No: el propio gobierno"| E[Autogolpe o erosión gradual]
    D --> F{¿Las unidades esperan que triunfe?}
    F -->|Sí| G[Golpe exitoso]
    F -->|No| H[Golpe fallido o guerra civil]
    E --> I{¿Resisten los controles?}
    I -->|Sí| C
    I -->|No| J[Autoritarismo electoral]
    G --> K[Dictadura, transición pactada o nuevo golpe]
```

### La erosión sin fecha

Desde fines del siglo XX, la forma más discutida de quiebre ha sido la gradual. Steven Levitsky y Daniel Ziblatt la popularizaron alrededor de dos normas informales, la tolerancia mutua entre adversarios y la contención en el uso de prerrogativas, y de una secuencia que incluye capturar árbitros, apartar competidores y cambiar reglas (Levitsky y Ziblatt, 2018). Bermeo documentó el cambio en la composición: menos golpes clásicos y menos fraudes burdos el día de la elección, más engrandecimiento ejecutivo y manipulación estratégica previa.

Para medir, el desafío es doble. Cada paso puede ser legal y tener precedentes en democracias sanas, de modo que la clasificación depende del efecto acumulado. Y los índices basados en juicios de expertos pueden moverse por cambios en la percepción de los propios expertos. Una buena práctica es construir, junto a cualquier índice, una cronología de hechos verificables: jueces removidos, medios cerrados, plazos electorales alterados, candidatos inhabilitados, resoluciones incumplidas.

### Después del golpe

¿Qué trae un golpe? Barbara Geddes, Joseph Wright y Erica Frantz compilaron datos sobre regímenes autoritarios y sus formas de término, que permiten distinguir entre golpes que cambian al dictador dentro de un mismo régimen, golpes que instalan uno nuevo y golpes contra democracias (Geddes et al., 2014). La distinción es indispensable: agregarlos produce afirmaciones promedio que no describen a ninguno.

Nikolay Marinov y Hein Goemans observaron que, después del fin de la Guerra Fría, una proporción mucho mayor de golpes fue seguida por elecciones competitivas en plazos cortos, y lo relacionaron con la presión de donantes (Marinov y Goemans, 2014). El hallazgo abrió un debate sobre «golpes democratizadores». Su lectura responsable tiene dos límites: aplica sobre todo a golpes contra autocracias, y que después haya elecciones no informa sobre la violencia ejercida en el intervalo ni sobre las reglas con que se vota.

### A prueba de golpes, y su precio

Hay una última pieza que conecta esta clase con la pregunta fiscal del programa. Si el golpe es un problema de coordinación dentro de la coerción, el gobernante puede invertir en hacer esa coordinación difícil: crear guardias paralelas, superponer servicios de inteligencia que se vigilan entre sí, rotar mandos antes de que formen redes, ascender por lealtad familiar, étnica o partidaria, alejar unidades de la capital y aumentar salarios, pensiones y privilegios de los oficiales. La literatura llama a este repertorio *coup-proofing*, blindaje contra golpes.

Cada instrumento tiene costo. Duplicar fuerzas y pagar lealtades consume presupuesto, de modo que el blindaje es una partida de gasto que compite con otras o exige recaudar más. Seleccionar por lealtad degrada la competencia profesional, lo que puede manifestarse en derrotas externas o en incapacidad para enfrentar una insurgencia. Y fragmentar la coerción puede sustituir un riesgo por otro: un ejército que no puede coordinarse para derribar al gobierno tampoco puede coordinarse fácilmente para defenderlo, y fuerzas paralelas enfrentadas son un camino posible desde el golpe fallido hacia la guerra civil.

De aquí salen predicciones contrastables. Los gobiernos que acaban de sobrevivir a un intento deberían aumentar el gasto en fuerzas de seguridad no subordinadas al ejército regular. A igualdad de recursos, los ejércitos más blindados deberían rendir peor en combate. Y la relación entre blindaje y riesgo de golpe observada en un corte transversal debería ser engañosa, porque se blinda más quien se sabe más amenazado: es el mismo problema de selección que hace parecer peligrosos a los hospitales por la cantidad de enfermos que contienen. Para el caso hispanoamericano del siglo XIX, el uso de guardias nacionales y milicias cívicas como contrapeso del ejército de línea, documentado en varios países incluido Chile, ofrece un terreno donde estas hipótesis pueden trabajarse con fuentes fiscales y militares.

### Medición: la trampa y la heterogeneidad

John Londregan y Keith Poole documentaron temprano que la pobreza se asocia fuertemente con los golpes y que un golpe pasado predice golpes futuros, lo que dio forma a la idea de la trampa del golpe (Londregan y Poole, 1990). El problema de inferencia es de manual y muy persistente: la dependencia observada puede ser **dependencia de estado**, en la que el golpe mismo cambia al país (lo deja más frágil, con militares más politizados), o **heterogeneidad no observada**, en la que ciertos países son siempre más propensos por rasgos que no medimos y los golpes solo lo revelan. Las implicaciones de política son opuestas: en el primer caso evitar el primer golpe protege de los siguientes; en el segundo, hay que atender a las condiciones de fondo. La práctica en código muestra cómo la segunda fabrica la apariencia de la primera.

## 🧮 Ejemplo trabajado

![Valor de sumarse a un golpe según lo que un comandante espera de sus colegas: se mantiene leal por debajo de 0,5 y se suma por encima](../../assets/diagramas/clases/C106-ejemplo.svg)

Analizaremos con un **modelo didáctico**, inspirado en la lógica de coordinación de Singh, el dilema de los comandantes de tres guarniciones en un país **ficticio**. Un general inicia un golpe en la capital. Cada comandante decide sumarse o mantenerse leal. El golpe triunfa si se suman al menos dos.

**Paso 1. Los pagos.** Para cada comandante: sumarse a un golpe que triunfa vale 10; sumarse a uno que fracasa, −20; permanecer leal si el golpe fracasa, 5; permanecer leal si triunfa, −5.

**Paso 2. La decisión de uno.** Sea $q$ la probabilidad que un comandante asigna a que el golpe triunfe **si él se suma** y $r$ la probabilidad de que triunfe **si no se suma**. Cada uno cree que cada colega se sumará con probabilidad $p$, de manera independiente. Si se suma, hace falta al menos uno más de los otros dos: $q=1-(1-p)^2$. Si no, hacen falta los dos: $r=p^2$.

**Paso 3. Valores esperados.** Sumarse vale $10q-20(1-q)=30q-20$. Permanecer leal vale $-5r+5(1-r)=5-10r$. Se suma si

$$
30q-20 > 5-10r \iff 30q+10r>25.
$$

**Paso 4. Evaluar con expectativas distintas.** Con $p=0{,}3$: $q=0{,}51$, $r=0{,}09$ y $30q+10r=16{,}2$, menor que 25: permanece leal. Con $p=0{,}5$: $q=0{,}75$, $r=0{,}25$ y el valor es $25{,}0$: es indiferente. Con $p=0{,}6$: $q=0{,}84$, $r=0{,}36$ y el valor es $28{,}8$: se suma. **El umbral está en $p=0{,}5$.** Los mismos oficiales, con los mismos intereses y las mismas armas, sostienen o derriban al gobierno según lo que crean que harán los otros dos.

**Paso 5. El valor de la radio.** A las seis de la mañana, los golpistas anuncian por radio que la marina ya se ha sumado. Si el anuncio mueve $p$ de 0,4 a 0,6, el golpe triunfa, sea verdadero o falso el anuncio. Si a las siete el presidente aparece en televisión desde un cuartel leal y $p$ vuelve a 0,35, fracasa. El control de la información tiene aquí un valor que no se deduce de ningún inventario de tropas.

**Paso 6. Qué predice y qué no.** El modelo predice que las primeras horas deben ser decisivas, que señales públicas baratas pueden tener efectos grandes y que los gobiernos invertirán en comunicaciones propias y en unidades cuya lealtad no dependa de expectativas. No explica por qué alguien decide iniciar el golpe, no incorpora convicciones constitucionales, que en el modelo equivaldrían a pagos muy altos por la lealtad, y no dice nada sobre lo que el nuevo poder hará con los vencidos. La redacción defendible atribuye a la coordinación el **desenlace condicional al intento**.

## 💻 Práctica en código

El programa crea dos mundos **sintéticos** de 160 países observados durante 60 años. En el primero, los golpes no dejan ninguna huella: cada país tiene una propensión fija, baja en la mayoría y alta en una minoría. En el segundo, todos los países son iguales de partida y un golpe eleva de verdad el riesgo durante los cinco años siguientes. Para cada mundo calculamos la probabilidad de golpe con y sin golpe reciente, primero juntando todos los países y luego solo dentro de los países de propensión alta.

```python
import random

def simular(tipo, rng, paises=160, anios=60):
    datos = []
    for i in range(paises):
        alto = tipo == "heterogeneidad" and i < paises // 4
        base = 0.09 if alto else 0.015 if tipo == "heterogeneidad" else 0.025
        desde = 99
        for _ in range(anios):
            reciente = desde <= 5
            p = base
            if tipo == "trampa" and reciente:
                p = base * 4
            golpe = rng.random() < p
            datos.append((i, alto, reciente, golpe))
            desde = 1 if golpe else desde + 1
    return datos

def tasas(datos):
    con = [g for _, _, r, g in datos if r]
    sin = [g for _, _, r, g in datos if not r]
    a = 100 * sum(con) / len(con)
    b = 100 * sum(sin) / len(sin)
    return a, b, a / b

for tipo in ["heterogeneidad", "trampa"]:
    rng = random.Random(106)
    total, dentro = [], []
    for _ in range(40):
        d = simular(tipo, rng)
        total += d
        dentro += [x for x in d if x[1] or tipo == "trampa"]
    a, b, razon = tasas(total)
    print(f"{tipo:15s} todos:  con golpe reciente {a:5.2f} %  sin {b:5.2f} %  razon {razon:4.1f}")
    a, b, razon = tasas(dentro)
    etiqueta = "solo propensos" if tipo == "heterogeneidad" else "todos iguales"
    print(f"{'':15s} {etiqueta}: con golpe reciente {a:5.2f} %  sin {b:5.2f} %  razon {razon:4.1f}")
```

La primera línea parece una demostración de la trampa del golpe: la probabilidad de golpe es claramente mayor cuando hubo otro en los últimos cinco años. Y ese mundo fue construido de manera que los golpes no tienen ningún efecto. La segunda línea, calculada solo entre los países de propensión alta, devuelve una razón cercana a uno: comparado consigo mismo o con sus semejantes, un país no está más en riesgo por haber tenido un golpe reciente. Las dos últimas líneas corresponden al mundo con trampa verdadera, donde la razón elevada sí refleja un efecto.

Con datos reales no conocemos quién es propenso, de modo que la separación debe lograrse con efectos fijos por país, con modelos de heterogeneidad no observada o con variación plausiblemente aleatoria en el éxito de intentos. Como extensión, mezcla ambos mundos —heterogeneidad y trampa a la vez— y diseña un estimador dentro de país. Ten presente que, con eventos raros y paneles cortos, los efectos fijos con variable dependiente rezagada tienen sus propios sesgos.

## ⚖️ Qué sostiene la evidencia y qué no

Hay hechos bien establecidos. Los golpes han sido mucho más frecuentes en países de ingreso bajo y medio, se concentran en el tiempo y en ciertos países, aproximadamente la mitad de los intentos registrados desde 1950 tuvo éxito, y las democracias de ingreso alto quiebran muy rara vez.

Con menos certeza, pero con buen respaldo, la coordinación de expectativas aparece como central para el desenlace de un intento; los compromisos normativos de los actores políticos con la democracia contribuyen a que sobreviva; y la erosión ejecutiva gradual ha ganado peso, frente a los golpes clásicos, como vía de quiebre.

Se sigue discutiendo la magnitud de una trampa causal del golpe, si existen golpes con efectos democratizadores atribuibles al golpe mismo, qué tan válidos son los índices de expertos para medir erosión reciente y cuánto pesan los factores internos frente a la intervención externa en casos concretos.

Hay conclusiones que estos estudios no permiten. No existe un umbral de polarización o de crisis económica a partir del cual un golpe sea inevitable: en cada caso hubo personas que decidieron darlo y otras que se negaron. Que un gobierno esté en crisis no lo hace responsable de los crímenes cometidos por quienes lo derrocan. Una destitución controvertida y un bombardeo del palacio de gobierno no son variantes de lo mismo, aunque ambas terminen un mandato. Y un modelo de riesgo de golpe no es una herramienta neutral: en manos de un gobierno puede servir para purgar preventivamente a oficiales, funcionarios u opositores.

## 🌎 Desde Chile y América Latina

El 11 de septiembre de 1973, las Fuerzas Armadas y Carabineros derrocaron al gobierno constitucional de Salvador Allende, con bombardeo del palacio de La Moneda. Bajo cualquier definición de la literatura, fue un golpe militar exitoso contra una democracia. La dictadura que siguió duró hasta marzo de 1990 y cometió violaciones sistemáticas de derechos humanos, incluidas miles de ejecuciones y desapariciones y decenas de miles de casos de prisión política y tortura reconocidos por comisiones oficiales. Esos hechos no dependen de qué explicación causal del golpe se prefiera.

Sobre la explicación hay debate serio. Arturo Valenzuela puso en primer plano la dinámica política interna: polarización, erosión de los mecanismos de acomodación y deserción de un centro capaz de mediar, en una lectura afín al programa de Linz y Stepan (Valenzuela, 1978). Otra línea da mayor peso al contexto internacional de la Guerra Fría, a la política encubierta de Estados Unidos, documentada por investigaciones de su propio Senado y por archivos desclasificados, y a la acción de Brasil y de otros actores; Tanya Harmer reconstruye esa dimensión interamericana con archivos de varios países (Harmer, 2011). Una tercera atiende a la institución militar misma y a su historia de doctrina, profesionalización e intervención, sobre la que Frederick Nunn ofrece una síntesis de larga duración (Nunn, 1976). Cada una predice algo distinto: la primera, que la conducta del centro político era pivotal; la segunda, que sin apoyo externo la coordinación habría sido más difícil; la tercera, que la variable crítica estaba en cambios dentro del cuerpo de oficiales.

La comparación regional ayuda a calibrar. Brasil en 1964, Uruguay en 1973 y Argentina en 1976 terminaron en regímenes militares con trayectorias, niveles de violencia y salidas diferentes; el Perú de 1992 ofrece un autogolpe; Venezuela en el siglo XXI, un caso mayor de erosión ejecutiva. Ponerlos en una misma columna llamada «quiebre» es útil para contar y engañoso para explicar.

## 🛠️ Taller y ejercicios

**Taller: codificación a ciegas.** Reúne ocho episodios latinoamericanos y escribe de cada uno una ficha sin nombres, país ni fechas, solo con hechos: quién actuó, contra quién, con qué medios, qué decía la constitución y qué ocurrió en los siete días siguientes. Redacta tu regla de codificación y aplícala a cada ficha: golpe, autogolpe, insurrección, procedimiento constitucional o indeterminado. Guarda las respuestas y, unos días después, baraja las fichas y codifícalas de nuevo sin mirarlas. Calcula en cuántas coincidiste contigo, revisa la regla donde dudaste y escribe un informe de dos páginas con el acuerdo inicial, la regla final y un párrafo sobre si algún código habría cambiado de recordar la orientación política de los protagonistas. Si lo haces con otras personas, codifiquen por separado y midan el acuerdo entre ustedes.

**Ejercicio 1 (básico).** Codifica con la definición de Powell y Thyne: (a) coroneles ocupan la capital y gobiernan cuatro días antes de huir; (b) un presidente disuelve el Congreso con tropas y gobierna por decreto; (c) una multitud toma el palacio y el presidente renuncia, sin intervención de actores estatales.

<details>
<summary>Solución</summary>

(a) Intento de golpe fallido, porque no retuvieron el poder siete días. (b) No es un golpe bajo esta definición, porque el blanco no es el ejecutivo: es un autogolpe. (c) No es un golpe, porque faltan perpetradores dentro del aparato estatal; sería una caída por insurrección o movilización popular. Si se probara que mandos militares exigieron la renuncia, habría que recodificar.

</details>

**Ejercicio 2 (básico-intermedio).** En el modelo de los tres comandantes, recalcula el umbral de $p$ si el castigo por sumarse a un golpe fracasado sube de −20 a −50.

<details>
<summary>Solución</summary>

Sumarse vale ahora $10q-50(1-q)=60q-50$ y la condición es $60q-50>5-10r$, es decir $60q+10r>55$. Sustituyendo $q=2p-p^2$ y $r=p^2$: $120p-60p^2+10p^2>55$, o $50p^2-120p+55<0$. La raíz relevante es $p=(120-\sqrt{14\,400-11\,000})/100\approx0{,}617$. Un castigo mayor eleva el umbral de 0,50 a unos 0,62, lo que explica el interés de los gobiernos en que la sanción por fracasar sea creíble.

</details>

**Ejercicio 3 (intermedio).** Un país tiene dos tipos de años: tranquilos, con probabilidad de golpe de 1 %, y de crisis, con 10 %. Las crisis duran varios años. Explica por qué se observará «trampa» aunque los golpes no tengan efecto y qué control ayudaría.

<details>
<summary>Solución</summary>

Un golpe reciente es indicio de que el país se encuentra en un periodo de crisis, que es persistente, de modo que la probabilidad de otro golpe será mayor por el estado compartido. Es heterogeneidad no observada que varía en el tiempo, y los efectos fijos por país no la eliminan. Ayudan indicadores de crisis medidos con independencia de los golpes o un diseño que compare intentos exitosos y fallidos en condiciones similares, atribuyendo al éxito solo la diferencia posterior.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña una cronología verificable de erosión democrática con seis indicadores, y establece una regla para declarar erosión que no se active con una sola reforma controvertida.

<details>
<summary>Solución</summary>

Indicadores posibles: remoción de jueces fuera de procedimiento; incumplimiento de sentencias por el ejecutivo; cambios al órgano electoral que le quiten independencia; postergación o alteración de plazos electorales; inhabilitación de candidatos opositores viables por órganos no independientes; cierre o expropiación selectiva de medios críticos. Regla: declarar erosión cuando se observen hechos en al menos tres indicadores de dos dimensiones distintas dentro de un mandato y sin reversión por controles internos en dos años. La regla debe publicarse antes de aplicarla y ejecutarse sobre gobiernos de distinto signo, incluidos casos donde se espera que no se active.

</details>

**Ejercicio 5 (avanzado).** Formula para Chile en 1973 una hipótesis de la línea político-institucional y otra de la línea internacional que diverjan en un observable, e indica qué archivo consultarías.

<details>
<summary>Solución</summary>

Político-institucional: la disposición de los mandos a actuar debió aumentar de manera discreta tras señales de ruptura entre el gobierno y el centro opositor, por ejemplo el fracaso de instancias de diálogo de 1973, con independencia de variaciones contemporáneas en el apoyo externo. Internacional: la disposición debió covariar con decisiones y señales externas verificables, incluso en momentos sin cambios en la negociación interna. Se consultarían memorias y documentación militar, actas y prensa partidaria, y archivos desclasificados estadounidenses y brasileños, fechando cada señal. Ambas pueden ser parcialmente verdaderas, y el resultado esperable es una estimación de qué movió qué y cuándo.

</details>

## ⚠️ Errores frecuentes

**Definir por el desenlace político preferido.** Una regla de codificación que cambia con el signo de los protagonistas no es una regla; por eso se pide aplicarla igual a un episodio que simpatiza y a uno que no.

**Mezclar golpes contra democracias y contra dictaduras.** Sus causas y sus consecuencias difieren. El promedio de ambos no describe a ninguno.

**Leer persistencia como trampa.** Que los golpes se agrupen en ciertos países no demuestra que un golpe cause otro.

**Contar tropas y olvidar expectativas.** Un intento con pocas unidades puede triunfar y uno con muchas fracasar, porque lo que decide es lo que cada unidad espera que hagan las demás.

**Buscar solo el día dramático.** La erosión gradual puede completar un quiebre sin ningún episodio que entre en una base de golpes.

**Confundir explicar con justificar.** Mostrar qué hizo probable un golpe no lo legitima, y la prosa debe mantener esa distinción, sobre todo al nombrar lo que se hizo después.

## ✅ Autoevaluación y rúbrica

Abre el diario de mañana en tu cabeza: un titular dice «¿Fue golpe?». Prepárate para contestar esa llamada de la radio escribiendo tus respuestas a lo siguiente:

1. ¿Qué tres elementos exige la definición de Powell y Thyne?
2. ¿Por qué el control de la radio puede importar más que un batallón adicional?
3. ¿Qué diferencia hay entre dependencia de estado y heterogeneidad no observada, y por qué importa para la política pública?
4. ¿Qué añaden Mainwaring y Pérez-Liñán a la regularidad entre ingreso y supervivencia democrática?
5. ¿Por qué es difícil codificar erosión democrática mientras ocurre?
6. Enuncia dos explicaciones del golpe de 1973 y un observable que las distinga.

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Regla de codificación | 30 % | Implícita | Escrita y aplicable | Resuelve los desacuerdos observados |
| Fiabilidad | 20 % | No se mide | Acuerdo calculado | Analiza en qué categoría se concentra el desacuerdo |
| Tratamiento de la frontera | 20 % | Fuerza todos los casos | Usa «indeterminado» | Indica qué dato lo resolvería |
| Control de sesgo político | 20 % | No lo considera | Lo discute | Propone y aplica una prueba de inversión de signo |
| Lenguaje | 10 % | Eufemístico | Preciso | Separa explicación y justificación |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un golpe es un intento ilegal y abierto, desde dentro del Estado, de sacar al gobierno en ejercicio.
> - Parte del resultado depende de lo que cada unidad militar cree que harán las demás.
> - Golpes contra democracias y contra dictaduras no conviene promediarlos.
> - La erosión gradual puede completar un quiebre sin ningún día dramático.
> - Explicar qué hizo probable un golpe no es justificarlo.
>
> **Si te quedas con una sola idea:** la regla para llamar golpe a algo tiene que ser la misma, lo haga quien lo haga.
>
> 💡 **Tip:** El tema puede tocar memorias cercanas. Date el tiempo que necesites para leerla.
>
> 💡 **Tip:** Prueba cada definición invirtiendo el signo político del caso: si cambias de opinión, revisa la regla.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bermeo, N. (2016). *On Democratic Backsliding*. Journal of Democracy. — Tipología de vías de quiebre y su cambio temporal. Texto breve, leer completo.
- Geddes, B., Wright, J., Frantz, E. (2014). *Autocratic Breakdown and Regime Transitions: A New Data Set*. Perspectives on Politics. — Datos sobre regímenes autoritarios y su término. Leer la distinción entre gobernante y régimen.
- Harmer, T. (2011). *Allende's Chile and the Inter-American Cold War*. University of North Carolina Press. — Dimensión internacional del caso chileno. Leer los capítulos sobre 1971-1973.
- Levitsky, S., Ziblatt, D. (2018). *How Democracies Die*. Crown. — Erosión por actores elegidos y normas informales. Leer preguntando cómo se operacionalizaría cada norma.
- Linz, J. J., Stepan, A. (1978). *The Breakdown of Democratic Regimes*. Johns Hopkins University Press. — Programa clásico centrado en actores. Leer la parte teórica.
- Londregan, J. B., Poole, K. T. (1990). *Poverty, the Coup Trap, and the Seizure of Executive Power*. World Politics. — Formulación cuantitativa de la trampa. Leer con la simulación de la clase al lado.
- Luttwak, E. (1968). *Coup d'État: A Practical Handbook*. Allen Lane. — Análisis de la obediencia burocrática en un golpe. Leer los capítulos sobre condiciones previas.
- Mainwaring, S., Pérez-Liñán, A. (2013). *Democracies and Dictatorships in Latin America: Emergence, Survival, and Fall*. Cambridge University Press. — Explicación regional por actores y preferencias. Leer los capítulos teóricos.
- Marinov, N., Goemans, H. (2014). *Coups and Democracy*. British Journal of Political Science. — Golpes y elecciones tras la Guerra Fría. Leer la definición de la muestra.
- Nunn, F. M. (1976). *The Military in Chilean History: Essays on Civil-Military Relations, 1810–1973*. University of New Mexico Press. — Historia larga de la institución militar chilena. Leer los ensayos sobre el siglo XX.
- O'Donnell, G. A. (1973). *Modernization and Bureaucratic-Authoritarianism: Studies in South American Politics*. Institute of International Studies, University of California. — Explicación estructural clásica. Leer el capítulo central.
- Powell, J. M., Thyne, C. L. (2011). *Global instances of coups from 1950 to 2010: A new dataset*. Journal of Peace Research. — Base y definición de referencia. Leer la comparación con bases anteriores.
- Przeworski, A., Alvarez, M. E., Cheibub, J. A., et al. (2000). *Democracy and Development: Political Institutions and Well-Being in the World, 1950–1990*. Cambridge University Press. — Ingreso y supervivencia democrática. Leer el capítulo sobre dinámica de regímenes.
- Singh, N. (2014). *Seizing Power: The Strategic Logic of Military Coups*. Johns Hopkins University Press. — Teoría de coordinación. Leer los dos primeros capítulos.
- Svolik, M. W. (2012). *The Politics of Authoritarian Rule*. Cambridge University Press. — Control y reparto del poder en autocracias. Leer el capítulo sobre intervención militar.
- Valenzuela, A. (1978). *The Breakdown of Democratic Regimes: Chile*. Johns Hopkins University Press. — Explicación político-institucional de 1973. Leer junto con Harmer.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C105 · Teorías de la revolución en cuatro generaciones](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C107 · Colapso: Tainter, el Bronce Final y los mayas →](../B14-guerra-revolucion-y-colapso/C107-colapso.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
