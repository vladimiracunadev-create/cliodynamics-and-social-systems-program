<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C107 · Colapso: Tainter, el Bronce Final y los mayas](../B14-guerra-revolucion-y-colapso/C107-colapso.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C109 · Salidas de la crisis: reforma, pactos y paz duradera →](../B14-guerra-revolucion-y-colapso/C109-salidas-de-la-crisis.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C108 · Contagio regional y olas de protesta

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — que los conflictos y las protestas se agrupan en espacio y tiempo está bien establecido; separar el contagio de los shocks comunes y de la semejanza entre vecinos es difícil y en muchos casos no se ha logrado.

![Tres explicaciones para cinco ciudades que se sublevan a la vez: contagio de una a otra, una misma noticia que llega a todas o maduración paralela](../../assets/diagramas/clases/C108.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De por qué hay años en que la protesta parece saltar de una ciudad a otra y de un país a otro. Se le suele llamar contagio, pero eso es afirmar que lo ocurrido en un lugar influyó en otro. La clase enseña a distinguirlo de dos alternativas: que a todos les pegara lo mismo, o que ya se parecieran.
>
> **Piénsalo así.** Si el lunes todas las casas de una cuadra tienen paraguas abiertos, no se los contagiaron: se largó a llover. Si solo abren después de ver salir al vecino con uno, ahí hay otra historia. Desde lejos la foto es la misma.
>
> **Al terminar vas a poder** distinguir difusión, golpe común y semejanza previa, y decir qué evidencia haría falta para hablar de contagio.
<!-- /intro -->

## 🏛️ Caso de apertura

La secuencia de 1810 en Hispanoamérica es casi una ilustración de manual. Caracas forma junta el 19 de abril. Buenos Aires, el 25 de mayo. Bogotá, el 20 de julio. En México, el levantamiento encabezado por Miguel Hidalgo comienza el 16 de septiembre. Santiago forma junta el 18 de septiembre. Quito había tenido ya una junta en agosto de 1809 y volvió a formar una en 1810; Chuquisaca y La Paz se habían movido en 1809. En poco más de un año, la autoridad establecida fue desafiada en puntos separados por miles de kilómetros.

Hay al menos cuatro relatos para la misma secuencia. **Contagio:** las noticias de lo hecho en una ciudad llegaron a otra y le mostraron que podía hacerse, cómo hacerse y con qué fórmulas. **Shock común:** todas reaccionaron a la misma información desde Europa —las abdicaciones de 1808 y, sobre todo, la caída de Andalucía y la disolución de la Junta Central a comienzos de 1810—, con retardos que reflejan la distancia marítima. **Semejanza previa:** eran capitales con cabildos, élites criollas, tradición jurídica compartida y agravios parecidos, y ciudades parecidas responden parecido. **Aprendizaje de la represión:** lo ocurrido en La Paz y en Quito en 1809, seguido de represión, enseñó tanto a insurgentes como a autoridades qué esperar.

Lee ahora con cuidado algunas fechas. Caracas actúa en abril poco después de recibir noticias de Andalucía por barco. Buenos Aires actúa en mayo, días después de conocer noticias análogas llegadas por mar. Esa parte de la secuencia es muy compatible con un shock común filtrado por la geografía de la navegación. Santiago, en cambio, supo de lo ocurrido en Buenos Aires antes de formar su junta y mantenía con esa ciudad comunicación por la cordillera. Aquí el contagio tiene mejores credenciales. Y Lima recibió las mismas noticias europeas, y también las americanas, y no formó una junta autónoma.

Antes de seguir, escribe qué dato necesitarías para cada uno de los cuatro relatos. Fíjate en que la fecha del evento, que es lo que casi todas las bases registran, no basta para ninguno: hace falta la **fecha en que la noticia llegó**, y de qué era noticia.

## 🎯 Propósito

Caracas en abril, Buenos Aires en mayo, Bogotá en julio, Santiago en septiembre: puestas en fila, las fechas cuentan solas una historia de dominó. Esa es la trampa. La palabra «contagio» afirma algo fuerte, que lo ocurrido en una ciudad **cambió la probabilidad** de que ocurriera en la otra, y esa afirmación puede ser falsa aunque el mapa sea impecable. Bastaría con que todas estuvieran leyendo, con retrasos distintos, la misma mala noticia de España.

Vas a aprender a separar tres historias que dejan el mismo mapa: influencia entre unidades, respuesta paralela a un choque común y maduración de sociedades que ya se parecían. Es el problema de Galton que viste en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md), con una vuelta de tuerca: aquí los actores también han oído hablar del contagio. Miran a sus vecinos, copian, escarmientan, y los gobiernos reprimen o reforman por adelantado, de modo que un contagio potente puede incluso borrar sus propias huellas.

Para eso distinguirás mecanismos con predicciones propias, programarás una prueba de permutación espacial y revisarás los sesgos de los datos de protesta, que dependen de qué le pareció noticia a quién. Al final tendrás con qué volver sobre 1810 y con qué discutir un caso mucho más cercano, el ciclo chileno de 2019, donde la tentación de leer una secuencia como una causa es la misma y el costo político de equivocarse, bastante mayor.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** contagio, shock común, semejanza previa y aprendizaje.
2. **Explicar** contagio simple y contagio complejo y sus predicciones sobre la estructura de la red.
3. **Describir** el ciclo de protesta y sus fases.
4. **Ejecutar** una prueba de permutación y mostrar cuándo da falsos positivos.
5. **Evaluar** la evidencia sobre difusión internacional de guerras civiles y de democratización.
6. **Identificar** sesgos en bases de eventos de protesta.
7. **Diseñar** un estudio de difusión para las juntas de 1808-1810 o para una ola contemporánea.

**Prerrequisitos:** redes y difusión ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)), el problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)), movilización popular ([C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md)), teorías de la revolución y modelo de umbrales ([C105](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md)). Es útil la clase sobre análisis espacial ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)).

## 🧩 Conceptos clave

**Contagio o difusión.** Decimos que hay contagio cuando lo que ocurre en un lugar cambia la probabilidad de que ocurra algo parecido en otro, a través de alguna conexión: un periódico, una ruta, un parentesco, un ejército. Para afirmarlo no basta mirar el mapa. Hay que especificar de antemano la red y el canal, y mostrar que estar expuesto predice la adopción después de descontar los shocks comunes y los rasgos propios de cada lugar. Dos puertos que protestan la misma semana tras un alza mundial del precio del trigo pueden no haberse influido en absoluto.

**Shock común.** Es un cambio externo que afecta a varias unidades a la vez y las hace responder de modo parecido sin que se influyan entre sí, como cuando varias ciudades reaccionan a la misma noticia de Europa. Se identifica porque el evento de origen es independiente de las unidades estudiadas, y entonces se predice un patrón según la exposición y el momento de llegada. No hay que confundirlo con una protesta que inspira otras en sus vecinos: esa se originó dentro del sistema y, para ellos, no es un shock común.

**Contagio complejo.** Hay conductas que se adoptan con una sola señal, como enterarse de una noticia, y otras que piden varias: las arriesgadas, las costosas o las que necesitan legitimación. Nadie se suma a una protesta peligrosa porque un conocido lo hizo; se suma cuando ve a varios. Es el contagio complejo, y su huella es que la probabilidad de adoptar crece de manera no lineal con el número de contactos distintos que ya adoptaron, según el argumento de Damon Centola y Michael Macy (Centola y Macy, 2007). Enterarse de una noticia, en cambio, es contagio simple.

**Ciclo de protesta.** Es una fase en que el conflicto se intensifica en todo el sistema social, con difusión rápida desde los sectores más movilizados a los menos movilizados, innovación en las formas de acción y un declive final. Sidney Tarrow lo conceptualizó y se delimita con series de eventos por sector y por repertorio, es decir, por el conjunto de formas de acción conocidas, como marchas, huelgas o tomas (Tarrow, 1998). Un aumento de huelgas en un solo sindicato durante una negociación colectiva es un episodio, no un ciclo.

**Aprendizaje.** Es actualizar lo que uno cree sobre qué se puede lograr, cuánto cuesta o con qué técnicas, a partir de lo que le ocurrió a otro. Su huella distintiva es que importa el resultado: imitación tras un éxito y contención tras un fracaso, tanto entre desafiantes como entre gobiernos. Si la tasa de adopción fuera la misma después de éxitos resonantes que después de fracasos sangrientos, el aprendizaje sobre resultados no sería un buen candidato a explicarla.

## 📖 Desarrollo

### Por qué miraría alguien lo que hacen otros

El fundamento micro ya apareció en [C105](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md). Si la decisión de protestar depende de cuántos otros lo harán, cualquier información que cambie esa expectativa puede desencadenar participación (Granovetter, 1978). Susanne Lohmann desarrolló la idea como cascada informacional y la aplicó a las manifestaciones de los lunes en Leipzig entre 1989 y 1991: cada manifestación revelaba información sobre la impopularidad del régimen y sobre los costos de salir a la calle, y el tamaño de la siguiente respondía a ella (Lohmann, 1994).

Del nivel individual al internacional hay un salto. Que una persona en Leipzig actualice al ver a sus conciudadanos es plausible porque comparten régimen: lo que la multitud revela es información sobre **su** gobierno. Que actualice al ver a ciudadanos de otro país exige creer que ambos gobiernos se parecen en lo relevante. De ahí una predicción: el contagio debería ser más fuerte entre unidades que sus propios habitantes consideran comparables, lo cual no coincide necesariamente con la cercanía geográfica.

### Cuatro mecanismos con huellas distintas

La literatura sobre difusión de políticas y de regímenes distingue cuatro mecanismos que conviene importar a este caso. Las palabras son técnicas y sus significados, sencillos. **Emulación**: se copia un modelo por su prestigio. **Aprendizaje**: se infiere de resultados observados. **Coerción**: un actor externo empuja. **Flujos**: personas, armas, dinero o combatientes cruzan la frontera y cambian las condiciones materiales.

Cada uno deja una huella diferente. La emulación predice similitud en formas —consignas, documentos, repertorios— incluso donde las condiciones difieren. El aprendizaje predice dependencia del resultado ajeno. La coerción predice correlación con la posición respecto de la potencia que presiona. Los flujos predicen dependencia de fronteras porosas, refugiados o rutas concretas. Para las juntas de 1810, la circulación de fórmulas jurídicas es evidencia de emulación o de tradición común; la marcha de expediciones porteñas hacia el Alto Perú y, años después, del Ejército de los Andes a Chile es difusión por flujo armado, un mecanismo sobre cuya eficacia hay poca duda.

```mermaid
flowchart TD
    A[Eventos agrupados en espacio y tiempo] --> B{¿Hay un shock externo común?}
    B -->|Sí| C[Predice orden por exposición y llegada de noticias]
    B -->|No o no basta| D{¿Las unidades se parecían antes?}
    D -->|Sí| E[Predice agrupamiento por covariables]
    D -->|Residuo| F{¿Hay interdependencia?}
    F --> G["Emulación: se copian formas"]
    F --> H["Aprendizaje: importa el resultado ajeno"]
    F --> I["Coerción: importa la potencia externa"]
    F --> J["Flujos: importan fronteras y rutas"]
    G --> K[Contrastar huellas específicas]
    H --> K
    I --> K
    J --> K
```

### Guerras que cruzan fronteras

Los conflictos armados están espacialmente agrupados, y tener un vecino en guerra civil es uno de los predictores repetidos de inicio. Halvard Buhaug y Kristian Skrede Gleditsch preguntaron si eso es contagio o agrupamiento de factores de riesgo, y encontraron que la asociación no se reduce a características compartidas de los países vecinos y que se relaciona en particular con conflictos separatistas y con vínculos étnicos a través de la frontera (Buhaug y Gleditsch, 2008). Idean Salehyan y Gleditsch examinaron uno de los flujos y encontraron que la llegada de refugiados desde países en conflicto se asocia con mayor riesgo en el país receptor, con la advertencia expresa de que la enorme mayoría de los refugiados no participa en violencia alguna (Salehyan y Gleditsch, 2006).

Esa advertencia tiene que viajar con el hallazgo. Un coeficiente sobre stocks de refugiados puede terminar citado para justificar el cierre de fronteras a quienes huyen. El estudio no identifica conducta individual, y los mecanismos que discute incluyen redes armadas, efectos sobre equilibrios locales y respuestas de los propios Estados.

### Democracias en racimo

La democratización también se agrupa. Kristian Gleditsch y Michael Ward mostraron que la probabilidad de transición hacia la democracia aumenta con la proporción de vecinos democráticos y con cambios en el entorno regional (Gleditsch y Ward, 2006). Daniel Brinks y Michael Coppedge documentaron un patrón de convergencia hacia los niveles de democracia de los países vecinos (Brinks y Coppedge, 2006).

Kurt Weyland aportó una lectura de mecanismo con racionalidad limitada. Comparó las olas de 1848, de 1917-1919 y posteriores, y argumentó que un éxito extranjero vívido induce inferencias apresuradas: desafiantes mal organizados sobrestiman sus probabilidades y se lanzan pronto, con muchos fracasos, mientras que sociedades con organizaciones capaces esperan y eligen mejor el momento. Eso explica un patrón incómodo para el modelo simple: en 1848 la propagación fue muy rápida y la mayoría de los desafíos terminó derrotada (Weyland, 2014).

### Lo que hacen los gobiernos

Una ola tiene dos lados. Los gobernantes también observan y aprenden: refuerzan la policía, cortan comunicaciones, hacen concesiones preventivas, detienen organizadores. Esa respuesta produce un problema de identificación especialmente traicionero. Si todos los gobiernos vecinos reprimen preventivamente tras un estallido cercano, el contagio potencial puede ser grande y el observado, nulo. **La ausencia de eventos en cadena no demuestra ausencia de influencia.**

La Primavera Árabe ilustra la combinación. Jason Brownlee, Tarek Masoud y Andrew Reynolds muestran que la protesta se propagó ampliamente mientras que los desenlaces dependieron sobre todo de condiciones internas: la disponibilidad de rentas petroleras para resistir y la existencia o no de sucesión hereditaria, que ataba a los aparatos coercitivos a la suerte del gobernante (Brownlee et al., 2015). Conviene entonces separar dos variables dependientes: la difusión del **desafío** y la difusión del **resultado**.

### Medición: de dónde salen los eventos

Casi todas las bases de protesta se construyen a partir de prensa. Jennifer Earl y coautores revisaron lo que eso implica: sesgo de selección, porque se cubren más los eventos grandes, violentos, urbanos o cercanos a agencias, y sesgo de descripción, porque cifras de asistencia y atribuciones de violencia dependen de la fuente (Earl et al., 2004).

Para el estudio del contagio hay un sesgo adicional y grave: **la atención mediática es contagiosa**. Después de un estallido resonante, los periódicos buscan y publican protestas que antes no habrían cubierto. La serie de eventos registrados en países vecinos puede subir sin que suba la protesta. Una defensa parcial es seguir categorías de evento que se registraban antes con independencia de la moda informativa, como huelgas en registros laborales o detenciones en registros policiales, sabiendo que estas tienen sus propios sesgos.

### Qué sería un diseño convincente

Los mejores estudios de difusión comparten un rasgo: encuentran variación en la **exposición** que no depende de la propensión a protestar. Puede ser una interrupción del correo o del telégrafo por un temporal, el alcance geográfico de una señal de radio determinado por el relieve, el calendario de llegada de un barco fijado por los vientos o la asignación de soldados a guarniciones por sorteo. Si dos pueblos parecidos difieren en si pudieron enterarse de lo ocurrido en un tercero, y esa diferencia se debe a algo ajeno a su conflictividad, la comparación entre ellos habla de contagio con una fuerza que ningún coeficiente de rezago espacial alcanza.

Ese tipo de variación es escaso, y la historia latinoamericana tiene algunos terrenos prometedores. Los pasos cordilleranos entre Cuyo y Chile central se cerraban con la nieve, de modo que la comunicación terrestre entre ambos lados tenía una estacionalidad exógena a la política. La introducción escalonada del telégrafo y del ferrocarril en el siglo XIX cambió los tiempos de llegada de noticias entre localidades en fechas conocidas, aunque el trazado mismo de las líneas fue una decisión política y debe tratarse como endógeno. Y las rutas de cabotaje ordenaban puertos de manera distinta que la distancia en línea recta.

Un diseño así tiene que superar todavía una objeción: el canal que transporta noticias suele transportar también mercancías, personas y tropas. Si la nieve cierra un paso, se interrumpen la información, el comercio y la posibilidad de una expedición armada. Atribuir el efecto a la información exige un momento o un lugar en que uno de esos flujos se corte y los otros no. Decir con claridad cuál de los flujos identifica el diseño, y cuáles quedan mezclados, es la diferencia entre un resultado interpretable y una correlación mejor vestida.

### Frontera: cómo se apagan las olas

Sabemos menos sobre el declive que sobre el ascenso. Tarrow señala agotamiento, divisiones entre moderados y radicales, institucionalización de parte de las demandas y represión selectiva. Un modelo epidémico añadiría agotamiento de susceptibles. Esas explicaciones hacen predicciones diferentes sobre la composición de la protesta en la fase final: la polarización de tácticas predice menos eventos y más violentos; la institucionalización, desplazamiento hacia canales electorales o legales; la represión, caída abrupta correlacionada con detenciones. Con datos de eventos desagregados por táctica esto es contrastable, y es un buen tema de tesis.

Hay una segunda pregunta abierta, sobre la memoria. Una ola derrotada deja organizaciones, mártires, canciones, oficiales purgados y archivos policiales. Es posible que su efecto principal ocurra una generación después, al reducir el costo de coordinar el desafío siguiente o al enseñar al Estado cómo sofocarlo. Los diseños habituales, con rezagos de uno o dos años, no pueden ver ese tipo de difusión. Para detectarla hace falta seguir lugares durante décadas y preguntar si la geografía de la ola anterior predice la de la siguiente después de dar cuenta de todo lo que hizo movilizable a esos lugares la primera vez, que es otra vez el problema de la semejanza previa, ahora estirado en el tiempo.

## 🧮 Ejemplo trabajado

![Seis ciudades ficticias en un eje de días: cuatro forman junta poco después de la noticia europea y antes de saber de sus vecinas, y solo dos admiten contagio](../../assets/diagramas/clases/C108-ejemplo.svg)

Seis ciudades **ficticias**, de A a F, forman juntas tras una crisis. La noticia de la crisis llega a cada puerto en una fecha distinta. Queremos saber si la secuencia se explica mejor por contagio desde la ciudad anterior o por la llegada del shock común. Los tiempos se miden en días desde el primer aviso.

**Paso 1. Los datos.**

| Ciudad | Llega la noticia europea | Llega la noticia de la junta más cercana anterior | Forma junta |
|---|---|---|---|
| A | 0 | — | 12 |
| B | 30 | 75 | 41 |
| C | 55 | 70 | 66 |
| D | 80 | 95 | 92 |
| E | 140 | 98 | 112 |
| F | 150 | 120 | 135 |

**Paso 2. Qué ciudades pudieron contagiarse.** Para que la junta vecina influya, su noticia debe llegar **antes** de la decisión. En B, la noticia americana llega el día 75 y la junta se forma el 41; en C, llega el 70 y la junta es del 66; en D, llega el 95 y la junta es del 92. **B, C y D no pueden haberse contagiado** por esa vía, por muy sugerente que sea la secuencia de fechas de sus juntas.

**Paso 3. Qué ciudades no pudieron reaccionar al shock.** E forma junta el día 112 y la noticia europea le llega el 140. F la forma el 135 y la noticia europea llega el 150. **E y F no pueden haber respondido a esa noticia directa**, mientras que ambas conocían ya una junta vecina.

**Paso 4. Retardos.** Para A, B, C y D, el retardo entre noticia europea y junta es

$$
12,\; 11,\; 11,\; 12 \text{ días},
$$

extraordinariamente regular, con media 11,5. Para E y F, el retardo desde la noticia vecina es 14 y 15 días. La partición es limpia: cuatro respuestas al shock común y dos compatibles con contagio.

**Paso 5. Qué habría concluido un análisis sin fechas de llegada.** Con solo las fechas de formación de juntas —12, 41, 66, 92, 112, 135— se observa una cadena con intervalos de 29, 25, 26, 20 y 23 días, que invita a escribir «la revolución se propagó de ciudad en ciudad a razón de unas tres semanas por eslabón». Esa frase sería **falsa para tres de los cinco eslabones**.

**Paso 6. Redactar.** «De seis juntas, cuatro se formaron unos doce días después de recibir la noticia europea y antes de conocer ninguna junta vecina; dos se formaron antes de recibir la noticia europea directa y después de conocer una vecina. La evidencia es compatible con un mecanismo mixto. En las dos últimas, la junta vecina puede haber actuado como portadora de la propia noticia europea, de modo que distinguir emulación de retransmisión requiere leer qué decía el mensaje». Los datos son inventados para exhibir el razonamiento; la versión histórica exige reconstruir correos y arribos de barcos.

## 💻 Práctica en código

Una forma habitual de afirmar contagio es mostrar que las unidades con evento tienen más vecinos con evento de lo que se esperaría por azar, mediante una prueba de permutación. El programa construye una grilla **sintética** de 20 por 20 regiones en tres mundos: en el primero, los eventos caen al azar; en el segundo, hay contagio verdadero entre vecinas; en el tercero, **no hay contagio alguno**, pero el riesgo depende de un rasgo geográfico suave, como la altitud o la cercanía a la costa. Luego aplica la prueba ingenua y una prueba que permuta solo dentro de estratos de ese rasgo.

```python
import random

N = 20
celdas = [(i, j) for i in range(N) for j in range(N)]

def vecinos(i, j):
    return [(a, b) for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)) if 0 <= a < N and 0 <= b < N]

def generar(mundo, rng):
    if mundo == "azar":
        return {c: rng.random() < 0.20 for c in celdas}
    if mundo == "geografia":
        return {c: rng.random() < (0.38 if c[1] < N // 2 else 0.04) for c in celdas}
    y = {c: rng.random() < 0.07 for c in celdas}
    for _ in range(3):
        nuevo = dict(y)
        for c in celdas:
            k = sum(y[v] for v in vecinos(*c))
            if not y[c] and rng.random() < 0.13 * k:
                nuevo[c] = True
        y = nuevo
    return y

def pares(y):
    return sum(y[c] and y[v] for c in celdas for v in vecinos(*c))

def valor_p(y, estrato, rng, B=99):
    obs, mayores = pares(y), 0
    grupos = {}
    for c in celdas:
        grupos.setdefault(estrato(c), []).append(c)
    for _ in range(B):
        z = {}
        for g in grupos.values():
            vals = [y[c] for c in g]
            rng.shuffle(vals)
            z.update(zip(g, vals))
        mayores += pares(z) >= obs
    return (mayores + 1) / (B + 1)

print("mundo        rechaza: permutacion libre   rechaza: permutacion por estratos")
for mundo in ["azar", "contagio", "geografia"]:
    rng = random.Random(108)
    R, libre, estrat = 30, 0, 0
    for _ in range(R):
        y = generar(mundo, rng)
        libre += valor_p(y, lambda c: 0, rng) < 0.05
        estrat += valor_p(y, lambda c: c[1] < N // 2, rng) < 0.05
    print(f"{mundo:10s}          {100*libre/R:6.1f} %                   {100*estrat/R:6.1f} %")
```

Con eventos al azar, ambas pruebas rechazan pocas veces, cerca de su nivel nominal. Con contagio verdadero, ambas rechazan casi siempre. La tercera fila es la lección: en un mundo **sin ninguna interdependencia**, la permutación libre declara contagio prácticamente siempre, porque las regiones de riesgo alto están juntas. Al permutar dentro de estratos, la tasa de falsos positivos vuelve a niveles bajos.

La prueba de permutación responde exactamente a la hipótesis nula que se le programa. «Los eventos están agrupados más que si se hubieran barajado por todo el mapa» no equivale a «los eventos se causan unos a otros». Con datos reales, además, rara vez se conoce el estrato correcto. Como extensión, haz que la prueba estratifique por el rasgo equivocado —las filas en vez de las columnas— y comprueba qué ocurre con la protección.

## ⚖️ Qué sostiene la evidencia y qué no

Que las protestas, las guerras civiles y los cambios de régimen se agrupan en el espacio y en el tiempo está bien establecido, y también que la información sobre eventos ajenos circula y es citada por participantes y por gobiernos. La pregunta difícil es cuánto de ese agrupamiento es interdependencia real.

Una parte sí lo es, con apoyo razonable para tres mecanismos: el flujo armado a través de fronteras, los vínculos étnicos transfronterizos en conflictos separatistas y el aprendizaje en episodios documentados de cerca. Lo que sigue en discusión es la magnitud del contagio una vez descontados los shocks comunes y la semejanza previa, el papel específico de los medios digitales, si existen efectos causales de vecindad democrática y si las variables de difusión predicen algo más allá de la historia del propio país.

De los datos no se desprenden cuatro cosas. Un mapa animado de eventos no demuestra propagación. La ausencia de eventos en un país vecino no demuestra ausencia de influencia, porque su gobierno pudo haberse anticipado. La existencia de inspiración extranjera no implica que una protesta fuera organizada desde fuera: esa inferencia ha sido una coartada recurrente de gobiernos para desestimar demandas y para reprimir. Y no permite tratar a refugiados, migrantes o manifestantes como vectores de una enfermedad, que es donde la metáfora epidemiológica se vuelve políticamente peligrosa.

## 🌎 Desde Chile y América Latina

América Latina ofrece olas de distinto tipo: independencias, movimientos universitarios que siguieron a la reforma de Córdoba de 1918, guerrillas inspiradas en la Revolución cubana, golpes militares de los años sesenta y setenta, transiciones de los ochenta, caídas presidenciales con protesta en los años noventa y dos mil y los estallidos de 2019 en varios países. Eduardo Silva estudió la ola de movilización contra reformas de mercado en Argentina, Bolivia, Ecuador y Venezuela y la explicó sobre todo por condiciones internas compartidas —exclusión política y económica, capacidad asociativa, coaliciones—, con casos de contraste donde la movilización no alcanzó esa escala (Silva, 2009). Es un buen modelo de cómo tomar en serio la alternativa de semejanza.

Chile en octubre de 2019 es un caso exigente. La secuencia interna comienza con evasiones masivas estudiantiles en el metro de Santiago tras un alza de la tarifa y se extiende en pocos días a ciudades de todo el país. Ahí hay al menos tres preguntas de difusión separables: la propagación dentro de Santiago, la propagación entre ciudades chilenas y la relación, si la hubo, con protestas contemporáneas en Ecuador y, poco después, en Colombia. Cada una requiere datos distintos. Para la segunda, por ejemplo, el shock común es fuerte, porque la cobertura televisiva fue nacional, mientras que el estado de emergencia se decretó por zonas y de manera escalonada ([primero en Santiago el 19 de octubre y luego en otras ciudades y regiones](https://www.emol.com/noticias/Nacional/2019/10/23/965179/Cronologia-Crisis-Social-Evasion-Protestas.html)), posiblemente en respuesta a la propia protesta. Ordenar ciudades por fecha de primera protesta dice poco.

Un estudio responsable de ese ciclo debe además decidir qué hace con la violencia: incendios, saqueos, muertes y violaciones graves de derechos humanos por agentes del Estado, incluidas lesiones oculares numerosas, documentadas por el Instituto Nacional de Derechos Humanos y por organismos internacionales. Codificar «eventos de protesta» sin una variable para la acción policial produciría una serie en la que la escalada parece generarse desde un solo lado.

## 🛠️ Taller y ejercicios

**Taller: protocolo para afirmar contagio.** Elige una ola y, dentro de ella, un par de unidades. Escribe un protocolo de unas tres páginas con: la afirmación de difusión en una oración, con el canal especificado; la fecha del evento y la fecha estimada en que llegó la información, con fuente; el shock común candidato y el patrón que predice; dos características previas compartidas que podrían producir la coincidencia; una huella propia del mecanismo propuesto y dónde la buscarías; una unidad expuesta que no tuvo evento, y la regla por la que abandonarías la hipótesis de contagio, escrita antes de empezar a buscar. Termina intentando explicar tu propio par sin ninguna interdependencia, con la mejor versión que puedas. Si lo haces con otras personas, intercambien protocolos y ataquen el ajeno.

**Ejercicio 1 (básico).** Clasifica como contagio, shock común o semejanza previa: (a) huelgas portuarias en tres países tras un aumento mundial de fletes; (b) estudiantes de un país copian el formato de asamblea y las consignas de estudiantes vecinos; (c) dos regiones mineras con historia sindical parecida tienen huelgas frecuentes.

<details>
<summary>Solución</summary>

(a) Candidato a shock común. (b) Candidato a contagio por emulación, siempre que se documente la exposición anterior. (c) Candidato a semejanza previa. En los tres casos la clasificación es provisional: en (a) podría haber además coordinación entre sindicatos, y en (b), una tradición compartida que explique la similitud sin copia.

</details>

**Ejercicio 2 (básico-intermedio).** Una persona protesta si al menos tres de sus contactos lo hacen. Explica por qué añadir muchos lazos largos y aleatorios a una red puede **frenar** la difusión de esta conducta aunque acelere la de un rumor.

<details>
<summary>Solución</summary>

El rumor es un contagio simple: un solo lazo largo lo lleva a una región nueva de la red. La protesta con umbral tres es un contagio complejo: necesita varios contactos ya activos sobre la misma persona. Si la red se recablea reemplazando lazos locales redundantes por lazos largos aislados, cada persona lejana recibe una sola señal, insuficiente, y se pierde la redundancia local que permitía alcanzar el umbral. Es el argumento de Centola y Macy.

</details>

**Ejercicio 3 (intermedio).** En el ejemplo trabajado, supón que se descubre que la noticia europea llegó a la ciudad E el día 100 por vía terrestre. ¿Cómo cambia la conclusión?

<details>
<summary>Solución</summary>

E pasa a conocer la noticia europea el día 100 y forma junta el 112, con retardo de 12 días, idéntico al patrón de A a D. Conocía también la noticia vecina desde el día 98. E queda sobredeterminada: ambas explicaciones son compatibles, aunque la regularidad del retardo de 11 o 12 días favorece la respuesta al shock. Una ruta de información omitida puede cambiar la atribución, por lo que el catálogo de canales es parte central de la evidencia.

</details>

**Ejercicio 4 (intermedio-avanzado).** Después de un estallido en el país X, una base construida con prensa internacional registra que las protestas en sus vecinos se duplican. Propón dos pruebas para distinguir contagio de atención mediática.

<details>
<summary>Solución</summary>

Primera: comparar con una fuente cuya cobertura no dependa de la atención internacional, como registros administrativos de huelgas o diarios locales con línea de cobertura estable; si allí no hay aumento, el salto es sospechoso. Segunda: desagregar por tamaño; la atención adicional debería inflar sobre todo el conteo de eventos pequeños, que antes no se cubrían, mientras que un contagio real debería verse también en eventos grandes, que se habrían reportado de todos modos.

</details>

**Ejercicio 5 (avanzado).** Diseña una prueba de la predicción de Weyland de que un éxito extranjero vívido induce desafíos prematuros en sociedades con organizaciones débiles.

<details>
<summary>Solución</summary>

Unidad: país-episodio expuesto a un éxito resonante en otro país. Medida previa de fuerza organizativa: densidad y continuidad de sindicatos o partidos de oposición antes del evento externo. Predicciones: menor tiempo hasta el primer desafío y menor tasa de éxito condicional en países de organización débil, y la diferencia debe atenuarse o desaparecer tras éxitos poco vívidos o mal conocidos, que sirven de comparación. Amenazas: la organización débil puede correlacionar con regímenes más represivos, lo que reduce el éxito por otra vía, y los desafíos abortados por gobiernos que aprendieron no se observan.

</details>

## ⚠️ Errores frecuentes

**Leer una secuencia como una cadena.** Que B ocurra después de A no implica que B supiera de A.

**Usar la fecha del evento en lugar de la fecha de la noticia.** En sociedades con comunicaciones lentas la diferencia puede invertir la conclusión, y en sociedades rápidas la simultaneidad puede ocultar el canal.

**Permutar contra un azar sin geografía.** Rechazar que los eventos estén repartidos al azar por el mapa no es evidencia de interdependencia: ciudades parecidas, vecinas o con las mismas causas se agrupan igual.

**Tomar la prensa por el fenómeno.** La cobertura de protestas es ella misma contagiosa, de modo que la serie de eventos puede subir solo porque los periódicos empezaron a mirar.

**Omitir a los gobiernos.** La represión o la concesión preventivas pueden borrar la huella de un contagio potente.

**Seguir la metáfora epidemiológica hasta el final.** Los manifestantes deciden, argumentan y tienen demandas. Describirlos solo como infectados elimina el contenido político del fenómeno.

## ✅ Autoevaluación y rúbrica

Vuelve a la fila de fechas de 1810, esa que parecía un dominó. Comprueba cuánto ha cambiado tu manera de leerla contestando por escrito:

1. ¿Qué cuatro explicaciones compiten para la secuencia de juntas de 1810?
2. ¿Por qué el contagio complejo hace predicciones distintas sobre la estructura de la red?
3. ¿Qué advertencia debe acompañar el hallazgo sobre refugiados y conflicto?
4. ¿Qué distingue la difusión del desafío de la difusión del resultado?
5. En la práctica en código, ¿por qué la permutación libre rechazaba en un mundo sin contagio?
6. ¿Cómo puede un contagio potente ser invisible en los datos?

El protocolo del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Afirmación y canal | 20 % | «Se contagió» | Canal especificado | Con huella propia del mecanismo |
| Cronología de la información | 25 % | Solo fechas de evento | Fechas de llegada | Con fuentes y rutas alternativas |
| Alternativas | 25 % | No se consideran | Shock y semejanza | Con predicciones que divergen |
| Caso no afectado | 15 % | Ausente | Identificado | Explicado |
| Regla de abandono | 15 % | Ausente | Enunciada | Observable y fechada antes de buscar |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Contagio significa que un evento en un lugar cambió la probabilidad de otro en otro lugar.
> - Un shock común, como un alza de precios, puede producir protestas simultáneas sin influencia mutua.
> - Que algo ocurra después no prueba que supieran de lo anterior.
> - Importa cuándo llegó la noticia, no solo cuándo pasó el hecho.
> - La prensa también se contagia, y los gobiernos pueden reprimir o ceder por anticipado.
>
> **Si te quedas con una sola idea:** un mapa que parece contagio no demuestra que alguien haya contagiado a alguien.
>
> 💡 **Tip:** Ante cada ola, hazte tres preguntas en orden: ¿se enteraron?, ¿les pasó lo mismo?, ¿ya se parecían?
>
> 💡 **Tip:** La palabra contagio es una metáfora útil, pero recuerda que aquí las personas deciden.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Brinks, D., Coppedge, M. (2006). *Diffusion Is No Illusion: Neighbor Emulation in the Third Wave of Democracy*. Comparative Political Studies. — Convergencia regional hacia niveles de democracia vecinos. Leer la especificación.
- Brownlee, J., Masoud, T., Reynolds, A. (2015). *The Arab Spring: Pathways of Repression and Reform*. Oxford University Press. — Difusión del desafío frente a divergencia de resultados. Leer el argumento central.
- Buhaug, H., Gleditsch, K. S. (2008). *Contagion or Confusion? Why Conflicts Cluster in Space*. International Studies Quarterly. — La pregunta de esta clase aplicada a guerras civiles. Lectura central.
- Centola, D., Macy, M. (2007). *Complex Contagions and the Weakness of Long Ties*. American Journal of Sociology. — Contagio complejo y estructura de red. Leer la primera mitad.
- Earl, J., Martin, A., McCarthy, J. D., et al. (2004). *The Use of Newspaper Data in the Study of Collective Action*. Annual Review of Sociology. — Sesgos de datos de prensa. Leer antes de usar cualquier base de eventos.
- Gleditsch, K. S., Ward, M. D. (2006). *Diffusion and the International Context of Democratization*. International Organization. — Entorno regional y transiciones. Leer el modelo.
- Granovetter, M. (1978). *Threshold Models of Collective Behavior*. American Journal of Sociology. — Fundamento micro de la participación interdependiente.
- Lohmann, S. (1994). *The Dynamics of Informational Cascades: The Monday Demonstrations in Leipzig, East Germany, 1989–91*. World Politics. — Cascadas informacionales con un caso bien medido. Leer la narración junto con el modelo.
- Salehyan, I., Gleditsch, K. S. (2006). *Refugees and the Spread of Civil War*. International Organization. — Flujos transfronterizos y riesgo. Leer con atención a sus advertencias.
- Silva, E. (2009). *Challenging Neoliberalism in Latin America*. Cambridge University Press. — Ola regional explicada con casos de contraste. Leer el marco y un caso.
- Tarrow, S. (1998). *Power in Movement: Social Movements and Contentious Politics*. Cambridge University Press. — Ciclos de protesta, ascenso y declive. Leer el capítulo sobre ciclos.
- Weyland, K. (2014). *Making Waves: Democratic Contention in Europe and Latin America since the Revolutions of 1848*. Cambridge University Press. — Olas y racionalidad limitada. Leer el capítulo teórico y el de 1848.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C107 · Colapso: Tainter, el Bronce Final y los mayas](../B14-guerra-revolucion-y-colapso/C107-colapso.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C109 · Salidas de la crisis: reforma, pactos y paz duradera →](../B14-guerra-revolucion-y-colapso/C109-salidas-de-la-crisis.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
