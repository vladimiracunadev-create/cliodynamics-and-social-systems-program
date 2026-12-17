<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C111 · Trampas maltusianas y la respuesta de Boserup](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C113 · Sequías, cosechas y conflicto: qué muestra la evidencia →](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
<!-- /nav -->

# C112 · Energía y la escala de las sociedades

> **Bloque:** [B15 · Clima, ecología y energía](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — que la disponibilidad de energía acota la producción material y que la transición a combustibles fósiles cambió esos límites está bien sostenido; su peso causal frente a instituciones, precios y conocimiento sigue en disputa.

![Tres veredictos de un presupuesto energético según cuánto bosque haría falta: sin decidir, caro o imposible](../../assets/diagramas/clases/C112.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta muy material: ¿de dónde salía la energía para alimentar una ciudad, fundir metal o pasar el invierno cuando casi todo dependía de plantas, animales y leña? La clase te enseña a hacer cuentas gruesas para ver qué era imposible, qué era caro y qué quedaba abierto.
>
> **Piénsalo así.** Es como planear un viaje largo en auto. Antes de discutir qué ruta es más linda, calculas si te alcanza la bencina y dónde puedes cargar. Esa cuenta descarta algunos viajes y encarece otros, pero no decide adónde vas.
>
> **Al terminar vas a poder** armar un presupuesto de energía aproximado, con rangos, y usarlo para poner a prueba un relato sobre el tamaño de una sociedad.
<!-- /intro -->

## 🏛️ Caso de apertura

En las décadas centrales del siglo XIX, Chile llegó a ser uno de los principales productores mundiales de cobre. Buena parte de ese metal salió de minas y fundiciones del Norte Chico, en lo que hoy son las regiones de Atacama y Coquimbo, un territorio semiárido. Fundir cobre exige mucho calor, y en un territorio semiárido, el calor salía de arbustos, algarrobos, espinos y otros vegetales leñosos de crecimiento lento, recogidos en radios cada vez mayores, hasta que el carbón mineral del sur o el importado fue reemplazando parte de esa base.

La historiografía ambiental chilena y observadores de la época registran el retroceso de la vegetación leñosa en torno a distritos mineros. El proceso tiene una estructura que esta clase quiere volver calculable. Cada tonelada de metal implica cierta cantidad de combustible. Cada tonelada de combustible implica cierta superficie, según cuánto crezca la vegetación por hectárea y año. Y cada ampliación de la superficie implica más distancia, es decir, más mulas, más forraje y más trabajo por unidad de calor entregada. Una expansión minera financiada por precios internacionales altos puede así encontrar un límite que no está en la veta.

El caso se cruza con el conductor del bloque. En un ambiente donde la productividad vegetal depende de inviernos erráticos, una secuencia seca como las estudiadas en [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) reduce al mismo tiempo el crecimiento de la leña, el forraje de los animales que la transportan y el agua para personas y faenas. Y la megasequía reciente muestra la versión contemporánea del mismo nudo: minería, agua y energía compitiendo en la misma cuenca, con la desalación de agua de mar convirtiendo un problema hídrico en un problema energético.

Antes de seguir, haz una predicción por escrito. Una fundición que produce mil toneladas de cobre al año con leña de matorral semiárido, ¿necesita manejar cien hectáreas, diez mil o un millón? La mayoría de las personas no sabe en qué orden de magnitud está la respuesta. Al final de la clase deberías poder calcularla en diez minutos y decir qué supuestos la dominan.

## 🎯 Propósito

¿Alcanzaste a escribir tu predicción? Cien hectáreas, diez mil o un millón: da igual si le achuntaste. Lo llamativo es que se pueden leer capítulos enteros sobre minas, capitales o ejércitos sin que el autor se haya hecho nunca esa pregunta. Antes de ser problemas políticos, fundir cobre, dar de comer a cien mil personas o llevar trigo a un puerto son problemas de cuánta energía puede reunirse, en qué forma y a qué costo de acarreo.

Vas a aprender a ponerle un presupuesto a un relato histórico. Con tres o cuatro números, cada uno con su rango, se calcula cuánta superficie exige una demanda de calor, qué radio implica, cuántas mulas, y qué pasa cuando la producción se duplica o cuando cinco años secos frenan al matorral. Con esa aritmética leerás después el paso inglés de una economía orgánica a una de carbón y volverás al Norte Chico y a la zona central de Chile.

El premio está en distinguir tres frases que suelen confundirse: «esto era imposible», «esto era caro» y «sobre esto la energía no dice nada». La primera puede tumbar una crónica. La segunda te manda a buscar precios y rutas. La tercera te protege del determinismo, porque dos sociedades con la misma leña pueden organizarse de maneras muy distintas.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** energía, potencia, densidad energética y densidad de potencia por superficie, con sus unidades.
2. **Construir** un presupuesto energético de orden de magnitud para una ciudad o una faena histórica, con rangos.
3. **Calcular** la superficie de bosque necesaria para sostener una demanda de combustible y propagar la incertidumbre.
4. **Explicar** la noción de economía orgánica y el papel del carbón mineral en el argumento de Wrigley.
5. **Contrastar** explicaciones energéticas, de precios relativos y de conocimiento para la industrialización.
6. **Evaluar** índices que usan captura de energía como medida de desarrollo social.
7. **Formular** una hipótesis energética refutable sobre un caso chileno.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), Monte Carlo e incertidumbre ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)) y trampas maltusianas ([C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md)). Se conecta con industrialización ([C064](../B11-historia-comparada-america-latina-y-chile/C064-industrializacion-y-mundo-contemporaneo.md)) y con la teoría del colapso de Tainter que se discute en [C107](../B14-guerra-revolucion-y-colapso/C107-colapso.md).

## 🧩 Conceptos clave

**Energía y potencia.** La energía es la cantidad de trabajo o calor que se puede obtener, y se mide en julios; la potencia es qué tan rápido se entrega, y se mide en vatios, que son julios por segundo. Una ampolleta de 60 vatios encendida una hora gasta una cantidad de energía; la potencia es lo que dice cuán brillante es mientras está encendida. Para pasar de una a otra, se divide un flujo anual de energía por los segundos del año y sale la potencia media. El error típico es mezclarlas: decir que una ciudad «consumía 2 petajulios de potencia» confunde una suma con una tasa, y el desliz se multiplica al comparar periodos.

**Densidad de potencia por superficie.** Es cuánta energía por segundo se obtiene de cada metro cuadrado del sistema que la produce, contando también el tiempo que la tierra necesita para recuperarse. Un bosque de leña entrega pocos vatios por metro cuadrado; un pozo de petróleo, muchísimos. Por eso la leña obliga a recorrer territorio y el carbón no. La confusión clásica es dividir la biomasa en pie de un bosque por un año y llamar «leña disponible» a lo que en realidad es lo acumulado durante décadas, un stock que no se renueva cada doce meses.

**Economía orgánica.** Es una economía que obtiene casi todo su calor y su fuerza de la fotosíntesis reciente (leña, forraje, alimento) y del viento y el agua. En ella, todo lo que hace falta, desde el pan hasta el combustible, compite por la misma tierra, y crecer exige más superficie productiva. Se reconoce porque la parte de los combustibles fósiles en la energía total es pequeña. Algunos casos no encajan limpiamente: la Holanda del siglo XVII, que usaba turba en abundancia, es intermedia.

**Retorno energético.** Es cuánta energía te entrega una fuente por cada unidad que gastas en obtenerla. Si una mina de carbón entrega 30 julios por cada julio invertido, su retorno es 30. Para calcularlo hay que decidir qué entra en la cuenta: la energía útil que sale, y todos los insumos energéticos, directos e indirectos. Un retorno calculado sin contar el forraje de los animales de tiro deja fuera, en muchos sistemas preindustriales, el insumo principal.

**Captura de energía per cápita.** Es la energía total que una sociedad obtiene y usa, dividida por su población. Suma alimento, forraje, combustibles y el trabajo mecánico del viento y del agua, en kilocalorías o julios por persona y día, y exige reglas de inclusión explícitas. Una estimación que solo cuenta el alimento mide la dieta, y variará poco entre sociedades de complejidad muy distinta, de modo que no sirve para compararlas.

**Cuello de botella.** Es el factor cuya escasez frena la expansión de un sistema en un momento dado, como el cuello de una botella limita cuánto líquido sale por segundo. La prueba para reconocerlo es mental: si se aflojara solo ese factor y la producción aumentara, era el cuello; si se aflojan otros y nada cambia, también. Que la leña fuera cara no la convierte en cuello de botella si la producción estaba detenida por falta de mineral o de compradores.

## 📖 Desarrollo

### Origen intelectual: energía como clave de la historia

La idea de ordenar la historia humana por la energía disponible tiene una formulación antropológica clásica en Leslie White, quien propuso que el grado de desarrollo cultural varía con la cantidad de energía aprovechada por persona y con la eficiencia de los medios técnicos para ponerla a trabajar (White, 1943). Era un programa evolucionista y ambicioso, con un defecto reconocible: medía el desarrollo por una magnitud que sus propios ejemplos terminaban ordenando con la sociedad industrial en la cima.

Décadas después, Joseph Tainter incorporó la energía a una teoría del colapso. Su argumento es que resolver problemas añadiendo complejidad (funcionarios, ejércitos, infraestructura) cuesta recursos, en última instancia energía, y que esa inversión tiene rendimientos marginales decrecientes, hasta que simplificar se vuelve una opción más atractiva o inevitable (Tainter, 1988). Es una tesis sobre costos crecientes de la escala, distinta de una tesis de agotamiento físico.

Más recientemente, Ian Morris construyó un índice de desarrollo social de muy larga duración en el que la captura de energía por persona es el componente dominante, junto con organización social medida por urbanización, capacidad bélica y tecnología de la información, para comparar Eurasia occidental y oriental a lo largo de milenios (Morris, 2013). Y Vaclav Smil produjo la síntesis técnica de referencia sobre fuentes, convertidores y flujos de energía desde los cazadores recolectores hasta el presente (Smil, 2017). Entre los cuatro queda cubierto el espectro: energía como medida, como costo, como índice y como contabilidad.

### Hacer un presupuesto: la aritmética básica

Un presupuesto energético histórico se construye con cuatro multiplicaciones. Se estima la actividad (personas, toneladas de metal, kilómetros de transporte). Se multiplica por un coeficiente de consumo (combustible por persona, por tonelada o por tonelada-kilómetro). Se divide por un rendimiento de la fuente (leña por hectárea y año, forraje por hectárea). Y se compara con la superficie accesible a un costo de transporte tolerable.

Para una demanda anual de combustible $D$ en toneladas y una productividad sostenible $r$ en toneladas por hectárea y año, la superficie necesaria es

$$
S=\frac{D}{r},
$$

y si esa superficie forma un círculo alrededor del punto de consumo, con una fracción $f$ de terreno efectivamente productivo y disponible, el radio de abastecimiento es

$$
R=\sqrt{\frac{S}{\pi f}}.
$$

Estas dos fórmulas parecen escolares, pero tienen consecuencias históricas. La primera es que la incertidumbre en $r$ se traslada de manera inversa, o sea, que si $r$ se duplica la superficie se reduce a la mitad: si la productividad puede ser 0,3 o 1,5 toneladas por hectárea, la superficie varía en un factor cinco. La segunda es que el radio crece con la raíz cuadrada de la demanda, mientras que el trabajo de transporte crece aproximadamente con demanda por distancia media, es decir, con $D^{3/2}$ (la demanda por la raíz cuadrada de la demanda). Duplicar la producción multiplica el acarreo por algo cercano a 2,8. Ahí está, en una línea, buena parte de por qué el transporte terrestre limitaba el tamaño de las ciudades del interior y favorecía a las ciudades con río o puerto.

### El cuello orgánico y la salida mineral

El desarrollo más influyente de esta aritmética para la historia moderna es el de E. A. Wrigley. En una economía orgánica (el concepto que acabamos de definir), argumenta, alimento, forraje, fibras, material de construcción y combustible compiten por la misma tierra, de modo que el crecimiento sostenido de la producción industrial tropieza con la superficie. Inglaterra habría roto ese límite al apoyarse de manera creciente en el carbón, que equivale a explotar fotosíntesis acumulada durante eras geológicas, como una cuenta de ahorro que la naturaleza llenó durante millones de años, y después al convertir ese calor en movimiento con la máquina de vapor (Wrigley, 2010). Una manera de expresar el argumento es en «hectáreas fantasma»: cuánto bosque habría sido necesario para producir el calor que entregaba el carbón consumido. Hacia el siglo XIX, esa superficie virtual alcanzaba magnitudes imposibles de encontrar dentro del país.

Kenneth Pomeranz situó un argumento emparentado en una comparación con el delta del Yangzi: regiones avanzadas de Europa y de China habrían enfrentado presiones ecológicas semejantes hacia 1800, y Gran Bretaña habría escapado gracias a la combinación de carbón bien localizado y de recursos de ultramar que sustituían tierra propia (Pomeranz, 2000).

El diagrama ordena el mecanismo, incluidos los puntos en que una explicación energética necesita ayuda de otra clase.

```mermaid
flowchart TD
    A[Demanda de calor y trabajo] --> B{Fuente disponible}
    B -->|Biomasa reciente| C[Requiere superficie]
    C --> D[Radio de abastecimiento creciente]
    D --> E[Costo de transporte y forraje]
    E --> F[Techo de escala urbana y manufacturera]
    B -->|Combustible fósil| G[Stock concentrado]
    G --> H{Precio entregado y técnica de uso}
    H -->|Alto o sin convertidor adecuado| F
    H -->|Bajo y con máquinas apropiadas| I[Expansion de escala]
    J[Geografía: yacimientos, ríos, costa] --> H
    K[Salaríos, instituciones, conocimiento] --> H
    L[Sequía] -->|menor crecimiento vegetal, menos forraje y agua| E
```

El nodo `K`, que reúne salarios, instituciones y conocimiento, es decisivo. Tener carbón bajo el suelo no produce una revolución industrial. Hace falta querer usarlo a ese precio, saber usarlo y poder apropiarse de los beneficios.

### Explicaciones rivales

Tres posiciones merecen su versión fuerte.

La de **precios relativos**, desarrollada por Robert Allen, sostiene que la mecanización británica se explica por una combinación peculiar de salarios altos y energía barata: inventar y adoptar máquinas que sustituían trabajo por carbón era rentable en Gran Bretaña y no lo era, con la misma tecnología disponible, en Francia o en la India (Allen, 2009). Aquí la energía importa a través de su precio en relación con otros factores. La predicción característica es espacial y sectorial: la adopción debería seguir a los precios relativos.

La posición **escéptica respecto del carbón** responde que, en términos cuantitativos, su contribución pudo ser menor de lo que sugiere la narrativa. Gregory Clark y David Jacks construyeron evidencia sobre precios y producción carbonífera inglesa y argumentaron que la expansión del sector respondió en gran medida a la demanda, y que la disponibilidad de carbón por sí misma no fue la causa del despegue (Clark y Jacks, 2007). Para esta lectura, la energía fósil es compañera del crecimiento antes que su motor.

La posición **de conocimiento y cultura** subraya que la relación sistemática entre ciencia, artesanía e innovación es lo que permitió convertir un combustible en una secuencia abierta de mejoras. Su predicción característica es que sociedades con carbón y sin esas condiciones no industrializan, y que la difusión posterior sigue a la capacidad de absorber conocimiento.

Estas posiciones no son excluyentes. Una síntesis defendible diría que el carbón fue probablemente necesario para *sostener* la expansión a la escala del siglo XIX y claramente insuficiente para *iniciarla* por sí solo. Obsérvese que esa frase contiene dos afirmaciones distintas, que requieren evidencia distinta.

### Medición: qué se sabe y con qué error

Las series de consumo de energía antes del siglo XX son reconstrucciones. Para el carbón hay registros de producción, comercio y a veces impuestos, con cobertura desigual. Para la leña, que puede haber sido la fuente principal de calor en gran parte del mundo hasta muy tarde, casi no hay estadística: se estima multiplicando población por consumos per cápita supuestos, con intervalos que fácilmente abarcan un factor dos. Para el trabajo animal se necesitan censos ganaderos y supuestos sobre qué fracción del hato trabajaba.

Que unas fuentes se conozcan bien y otras casi nada tiene un efecto perverso sobre las comparaciones. Si se mide bien la energía moderna y se omite o subestima la tradicional, la transición energética parece un aumento desde casi nada y exagera el salto. Un estudio latinoamericano útil para ver cómo se trabaja con lo disponible es el de María del Mar Rubio, César Yáñez, Mauricio Folchi y Albert Carreras, que estima el consumo aparente de energías modernas (carbón, petróleo e hidroelectricidad) para treinta países de América Latina y el Caribe entre 1890 y 1925, sobre todo a partir de estadísticas de comercio, y lo emplea como indicador de modernización (Rubio et al., 2010). El título de la variable es preciso: energías *modernas*, consumo *aparente*. Ambas palabras son parte del resultado.

Para índices compuestos como el de Morris rigen además las advertencias de [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md) y [C120](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md): si la energía domina el índice y los otros componentes están correlacionados con ella, el índice hereda sus errores de estimación y puede convertir una serie conjetural en la columna vertebral de una comparación de quince milenios.

### Frontera: retorno energético, complejidad y transición actual

Tres líneas quedan abiertas. La primera es la relación entre **retorno energético y complejidad**: la hipótesis de que sociedades con fuentes de alto retorno pueden sostener más especialistas es plausible, y contrastarla exige medir retornos históricos con límites de sistema consistentes, algo que casi nunca se ha logrado.

La segunda es el **acople con modelos cliodinámicos**. En la teoría estructural-demográfica, la presión maltusiana es uno de los motores del ciclo. Una economía que expande su base energética relaja esa presión por un tiempo, lo que sugiere preguntar si las dinámicas seculares de sociedades agrarias se trasladan sin cambios a sociedades fósiles. La respuesta por defecto debería ser que no sin evidencia nueva.

La tercera es la **transición actual**. Sustituir fósiles por solar y eólica devuelve parte del problema de la superficie y de la intermitencia, con densidades de potencia distintas y con una geografía nueva de minerales críticos en la que Chile ocupa un lugar central por el cobre y el litio. El análisis histórico puede aportar preguntas sobre quién carga con los costos territoriales. No autoriza pronósticos por analogía.

## 🧮 Ejemplo trabajado

![Mapa esquemático del radio de leña de una fundición ficticia: 16 km en año normal, 20,6 con sequía y 22,6 al duplicar la producción](../../assets/diagramas/clases/C112-ejemplo.svg)

Volvamos a la predicción del caso de apertura con una fundición **ficticia** y coeficientes **didácticos**, elegidos para mostrar el procedimiento. En un estudio real, cada uno debe salir de fuentes.

**Paso 1. Actividad y coeficiente.** La fundición produce 1.000 toneladas de cobre al año. Supondremos que cada tonelada de cobre requiere 20 toneladas de leña seca, con un rango de sensibilidad de 12 a 30. La demanda central es

$$
D=1.000\cdot 20=20.000\text{ toneladas de leña al año}.
$$

**Paso 2. Productividad de la fuente.** Supondremos que el matorral semiárido produce de manera sostenible 0,5 toneladas de leña por hectárea y año, con rango de 0,2 a 1,0. La superficie central es

$$
S=\frac{20.000}{0{,}5}=40.000\text{ hectáreas}=400\text{ km}^2.
$$

**Paso 3. Radio.** Si solo la mitad del territorio es productiva y accesible ($f=0{,}5$),

$$
R=\sqrt{\frac{400}{\pi\cdot 0{,}5}}\approx\sqrt{254{,}6}\approx 16\text{ km}.
$$

Dieciséis kilómetros en terreno quebrado, con mulas, es una jornada larga de ida y vuelta.

**Paso 4. Acarreo.** La distancia media de los puntos de un disco a su centro es dos tercios del radio: unos 10,6 km. Si una mula carga 120 kg por viaje, la demanda exige $20.000/0{,}12\approx 167.000$ viajes cargados al año, es decir, algo más de 450 diarios. A un viaje por mula y día durante 300 días, se necesitan alrededor de 555 mulas trabajando, con sus arrieros y su forraje, en un territorio donde el forraje también es escaso.

**Paso 5. Rangos.** El caso favorable (12 toneladas de leña por tonelada de cobre, productividad 1,0) requiere 12.000 hectáreas. El desfavorable (30 y 0,2) requiere 150.000. Entre ambos hay un factor de 12,5. La respuesta a la pregunta del caso de apertura es, bajo estos supuestos, «del orden de decenas de miles de hectáreas»: ni cien ni un millón.

**Paso 6. Expandir.** Si el precio internacional induce a duplicar la producción, la superficie central pasa a 80.000 hectáreas, el radio a unos 22,6 km y el trabajo de acarreo, que es toneladas por distancia media, se multiplica por $2\sqrt 2\approx 2{,}83$. El combustible se encarece antes de agotarse.

**Paso 7. Añadir la sequía.** Una secuencia de cinco años secos reduce la productividad vegetal, supongamos, en 40 %: $r$ pasa de 0,5 a 0,3. Para mantener 1.000 toneladas de cobre se requieren 66.700 hectáreas y un radio de unos 20,6 km. El acarreo sube alrededor de 29 %. Y el forraje para las mulas cae al mismo tiempo, de modo que el efecto real sobre la faena sería mayor.

**Paso 8. Enunciar la hipótesis refutable.** «Si la leña era el cuello de botella de la fundición, deberíamos observar precio creciente del combustible puesto en faena, ampliación documentada de los radios de abastecimiento y adopción de carbón mineral antes en distritos lejanos a la costa *solo si* el carbón llegaba allí a precio competitivo. Si, en cambio, la producción fluctúa con el precio del cobre sin relación con el costo del combustible, la explicación energética es secundaria para este caso». La última oración es la que convierte el cálculo en investigación.

## 💻 Práctica en código

El programa propaga por Monte Carlo la incertidumbre del presupuesto de la fundición ficticia. Cada parámetro se sortea de una distribución triangular entre los extremos del rango, con moda en el valor central. Se informan los percentiles 10, 50 y 90 de superficie y radio, en año normal y en sequía, y se mide cuál de los parámetros domina la incertidumbre fijándolos uno por uno.

```python
import math, random

RANGOS = {                       # (minimo, moda, maximo), valores didacticos
    "lena_por_t_cobre": (12, 20, 30),
    "t_lena_por_ha":    (0.2, 0.5, 1.0),
    "fraccion_util":    (0.3, 0.5, 0.7),
}

def presupuesto(x, cobre=1000, factor_clima=1.0):
    ha = cobre * x["lena_por_t_cobre"] / (x["t_lena_por_ha"] * factor_clima)
    radio = math.sqrt(ha / 100 / (math.pi * x["fraccion_util"]))
    return ha, radio

def simular(n=20000, fijar=None, factor_clima=1.0, semilla=112):
    rng = random.Random(semilla)
    ha, radio = [], []
    for _ in range(n):
        x = {k: rng.triangular(a, c, m) for k, (a, m, c) in RANGOS.items()}
        if fijar:
            x[fijar] = RANGOS[fijar][1]
        h, r = presupuesto(x, factor_clima=factor_clima)
        ha.append(h); radio.append(r)
    ha.sort(); radio.sort()
    q = lambda v, p: v[int(p * (len(v) - 1))]
    return [q(ha, p) for p in (.1, .5, .9)], [q(radio, p) for p in (.1, .5, .9)]

central = {k: v[1] for k, v in RANGOS.items()}
ha, r = presupuesto(central)
assert math.isclose(ha, 40000) and 15.5 < r < 16.5, "no reproduce el calculo a mano"

for nombre, clima in (("anio normal", 1.0), ("sequia larga", 0.6)):
    h, r = simular(factor_clima=clima)
    print(f"{nombre:13s} hectareas p10-p50-p90: {h[0]:7.0f} {h[1]:7.0f} {h[2]:7.0f}   "
          f"radio km: {r[0]:5.1f} {r[1]:5.1f} {r[2]:5.1f}")

base, _ = simular()
ancho = base[2] - base[0]
print("\nreduccion del intervalo 10-90 al conocer con certeza cada parametro:")
for k in RANGOS:
    h, _ = simular(fijar=k)
    print(f"  {k:18s} {100 * (1 - (h[2] - h[0]) / ancho):6.1f} %")
```

La aserción inicial comprueba que el código reproduce el cálculo hecho a mano con los valores centrales. Es una prueba de caso conocido en el sentido de [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) y toma una línea.

Las dos primeras filas de la salida muestran el presupuesto con su incertidumbre. Nótese que los intervalos de año normal y de sequía se solapan ampliamente: con estos rangos, no podrías inferir que hubo sequía mirando solo la superficie de abastecimiento. Nótese también que el radio es mucho menos incierto, en términos relativos, que la superficie, por efecto de la raíz cuadrada.

La última parte responde una pregunta de diseño de investigación: si solo pudieras ir al archivo por uno de los tres números, ¿por cuál irías? Conocer la productividad de la vegetación reduce el intervalo de superficie bastante más que conocer el coeficiente de la fundición, y la fracción de terreno útil no lo reduce en absoluto, porque no interviene en la superficie, solo en el radio. Modifica la función para hacer el mismo análisis sobre el radio y compara.

## ⚖️ Qué sostiene la evidencia y qué no

La parte más firme es de física elemental. En una economía que depende de la biomasa, producir más calor exige más superficie, más transporte o más eficiencia, y el costo de acarrear combustible crece más rápido que la demanda concentrada en un punto. Es igualmente seguro que el consumo de energía por persona en las economías industrializadas es de un orden muy superior al de las orgánicas.

Con menos seguridad se afirma que el acceso a carbón barato fue una condición importante para la escala de la industrialización británica. Los autores discrepan sobre cuánto contribuyó, y sobre todo sobre si importó para empezar el proceso o solo para sostenerlo.

Allí entra el debate de fondo: cuánto pesaron la energía, los precios relativos, las instituciones y el conocimiento. Se discute igualmente si tiene sentido ordenar sociedades de la larga duración con índices dominados por la captura de energía, dado el tamaño de los errores en las estimaciones tempranas. Y es frágil la evidencia cuantitativa sobre los retornos energéticos históricos y sobre el consumo de leña en gran parte del mundo, América Latina incluida antes del siglo XX: muchas cifras que circulan son productos de supuestos per cápita.

Lo que esta evidencia no autoriza es lo siguiente. La energía disponible no determina la forma política de una sociedad. Más captura de energía no equivale a más bienestar. El agotamiento de un combustible no explica un colapso mientras no se muestre que era el cuello de botella y que no había sustitutos a precios alcanzables. Y la historia de la transición fósil no permite pronosticar cómo terminará la transición actual.

## 🌎 Desde Chile y América Latina

La historia económica chilena puede contarse como una sucesión de problemas energéticos. La fundición de cobre del Norte Chico sobre leña y después carbón. Los ferrocarriles y vapores que demandaban carbón del golfo de Arauco y carbón importado. El salitre, cuya elaboración exigía grandes cantidades de combustible en medio del desierto más árido del planeta, lo que convertía el flete de carbón en un componente central de sus costos. Lota y Coronel, cuya minería del carbón sostuvo una sociedad obrera entera. Y, en el siglo XX, la hidroelectricidad y el petróleo, con ENDESA y ENAP como empresas estatales creadas en torno a ese problema.

Esa secuencia ofrece preguntas contrastables. ¿Adoptaron antes el carbón mineral las fundiciones más alejadas de fuentes de leña, o las más cercanas a puertos? ¿Cómo se transmitieron a la economía del norte las interrupciones del abastecimiento de carbón durante la Primera Guerra Mundial? ¿Qué le ocurrió al sistema eléctrico en años hidrológicos muy secos, como los de la sequía de fines de la década de 1990, que forzó racionamientos? Cada una admite series, fuentes identificables y grupos de comparación.

A escala regional, el trabajo de Rubio y coautores muestra diferencias enormes en consumo de energías modernas entre países latinoamericanos a comienzos del siglo XX, con economías del cono sur y algunas exportadoras muy por delante de otras. Esas diferencias están ligadas a ferrocarriles, minería, puertos y disponibilidad de combustible propio. Un proyecto de cliodinámica puede preguntar cómo se relacionan con capacidad fiscal y conflicto, la pregunta común de [B11](../B11-historia-comparada-america-latina-y-chile/README.md).

Hay, por último, una dimensión de justicia que un presupuesto no muestra. La leña, el agua y las caídas de río se obtuvieron de territorios habitados. Las centrales en el alto Biobío, en tierras pehuenches, son el recordatorio más conocido de que el numerador de un balance energético nacional puede tener como contrapartida una pérdida local que no figura en él.

## 🛠️ Taller y ejercicios

**Taller: auditar un relato con un presupuesto.** Toma de un texto académico o de divulgación una afirmación sobre la escala de una ciudad, una faena o un ejército en Chile o América Latina, y cópiala literal. Identifica qué flujo de energía da por supuesto. Construye el presupuesto con tres parámetros, cada uno con su rango y con fuente o con el rótulo de «supuesto», adaptando el programa de la práctica. Decide entonces en qué casillero cae la afirmación: imposible, cara o sin decidir. Cierra escribiendo la hipótesis refutable al estilo del paso 8 del ejemplo trabajado, incluido qué esperarías ver en un año de sequía. Te debe quedar una página y un script, que puedes incorporar al estudio de shock ambiental del bloque. Si lo haces con otras personas, cambien de presupuesto y traten de tumbar el ajeno moviendo un solo parámetro dentro de lo razonable.

**Ejercicio 1 (básico).** Un adulto consume alrededor de 10 megajulios de alimento al día. ¿Cuál es su potencia metabólica media en vatios?

<details>
<summary>Solución</summary>

Un día tiene 86.400 segundos. La potencia media es $10^7\text{ J}/86.400\text{ s}\approx 116$ W. Una persona es, energéticamente, algo parecido a una ampolleta incandescente antigua encendida de manera permanente, y solo una fracción de ese flujo puede convertirse en trabajo mecánico útil.

</details>

**Ejercicio 2 (básico-intermedio).** Una ciudad ficticia de 50.000 habitantes consume 1 tonelada de leña por persona y año. Su entorno produce 2 toneladas por hectárea y año de manera sostenible y el 40 % del territorio está disponible. Calcula superficie y radio de abastecimiento.

<details>
<summary>Solución</summary>

La demanda es 50.000 toneladas y la superficie, 25.000 hectáreas o 250 km². El radio es $\sqrt{250/(\pi\cdot 0{,}4)}\approx\sqrt{199}\approx 14{,}1$ km. Si la ciudad creciera a 200.000 habitantes, el radio se duplicaría, a unos 28 km, y el trabajo de acarreo se multiplicaría por ocho.

</details>

**Ejercicio 3 (intermedio).** Demuestra que la distancia media al centro de los puntos de un disco de radio $R$, con demanda abastecida de manera uniforme por superficie, es $2R/3$.

<details>
<summary>Solución</summary>

La fracción de superficie a distancia entre $x$ y $x+dx$ es $2\pi x\,dx/(\pi R^2)$. La distancia media es

$$
\bar d=\int_0^R x\,\frac{2x}{R^2}\,dx=\frac{2}{R^2}\cdot\frac{R^3}{3}=\frac{2R}{3}.
$$

Como $R\propto\sqrt D$, el trabajo de transporte $D\bar d$ es proporcional a $D^{3/2}$.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un autor sostiene que una ciudad minera declinó porque agotó la leña de su entorno. Indica tres observaciones que apoyarían la tesis y dos que la debilitarían.

<details>
<summary>Solución</summary>

Apoyarían: aumento del precio del combustible puesto en faena antes de la caída de producción; ampliación documentada de radios de abastecimiento; caída mayor en establecimientos más alejados de puerto o de fuentes alternativas, a igual ley de mineral. Debilitarían: que la producción cayera al mismo tiempo que el precio internacional del metal y en la misma proporción que en distritos con combustible abundante; que hubiera carbón mineral disponible a precio similar por unidad de calor. Sería útil también controlar por agotamiento de la ley del mineral, el rival más directo.

</details>

**Ejercicio 5 (avanzado).** En una economía orgánica, una región de superficie $T$ debe asignar tierra entre alimento, a razón de $a$ hectáreas por persona, y combustible, a razón de $c$ hectáreas por persona más $m$ hectáreas por unidad de producto manufacturero $M$. Halla la población máxima compatible con un producto $M$ y calcula cómo cambia si $T=1.000.000$, $a=1$, $c=0{,}5$, $m=2$ y $M$ pasa de 50.000 a 200.000. Interpreta qué hace el carbón.

<details>
<summary>Solución</summary>

La restricción es $(a+c)N+mM\le T$, de modo que $N_{max}=(T-mM)/(a+c)$. Con $M=50.000$: $N_{max}=900.000/1{,}5=600.000$. Con $M=200.000$: $N_{max}=600.000/1{,}5=400.000$. Cuadruplicar la manufactura cuesta 200.000 personas de capacidad. Si el calor doméstico y manufacturero proviene de carbón, $c$ y $m$ tienden a cero y $N_{max}$ tiende a $T/a=1.000.000$, con independencia de $M$ dentro de este modelo. El carbón disuelve la competencia por la tierra entre comer y producir; el límite pasa a estar en el precio del carbón, su extracción y su transporte.

</details>

## ⚠️ Errores frecuentes

**Confundir stock con flujo.** Un bosque en pie puede sostener una fundición durante diez años y ser incapaz de sostenerla durante cincuenta. La cifra relevante para la persistencia es el crecimiento anual.

**Dar un número sin rango.** Los coeficientes históricos de consumo y productividad suelen conocerse dentro de un factor dos o peor. Un presupuesto con tres cifras significativas transmite una precisión inexistente.

**Omitir el forraje.** En sistemas con tracción animal, alimentar a los convertidores es parte sustantiva del costo energético y compite por tierra.

**Saltar de restricción a causa.** Que la energía limitara la escala posible no muestra que una crisis concreta se debiera a esa restricción. Hay que establecer que era el cuello de botella en ese momento.

**Comparar energías con límites de sistema distintos.** Una serie que incluye leña y otra que no la incluye no miden lo mismo, y su empalme fabrica una transición.

**Leer captura de energía como progreso.** Es una magnitud física. Convertirla en escala de valor de las sociedades introduce un juicio que debe argumentarse aparte.

## ✅ Autoevaluación y rúbrica

Piensa que estás junto a la fundición, con un arriero que te pregunta por qué la leña está cada año más lejos. Si puedes contestar lo que sigue, entendiste la clase:

1. ¿Por qué el trabajo de acarreo crece con la demanda elevada a 3/2?
2. ¿Qué significa hablar de hectáreas fantasma en el argumento sobre el carbón inglés?
3. ¿En qué difieren la predicción de Allen y la de una explicación puramente geológica?
4. ¿Qué advierten las palabras «modernas» y «aparente» en el indicador de Rubio y coautores?
5. ¿Cómo afecta una sequía plurianual a un sistema de abastecimiento de leña por mulas? Menciona dos vías.
6. Da un ejemplo de afirmación histórica que un presupuesto energético puede refutar y otro que deja sin decidir.

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Unidades | 20 % | Mezcla stocks y flujos | Unidades correctas | Límites del sistema declarados |
| Parámetros | 25 % | Valores sin origen | Rango por parámetro | Rango con fuente o supuesto defendido |
| Incertidumbre | 20 % | Cálculo puntual | Propagación por Monte Carlo | Identifica el parámetro dominante |
| Clasificación | 15 % | Determinismo energético | Distingue imposible, caro e indeciso | Señala qué dato cambiaría la clasificación |
| Hipótesis refutable | 20 % | No hay | Predicción observable | Predicción con rival explícito y caso de comparación |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Energía es cantidad; potencia es cantidad por unidad de tiempo.
> - Un bosque en pie es un ahorro; lo que sostiene a largo plazo es lo que crece cada año.
> - Los animales de trabajo también comen y compiten por la tierra.
> - Los números históricos se dan con rango, porque se conocen mal.
> - Que la energía ponga un límite no prueba que haya causado una crisis concreta.
>
> **Si te quedas con una sola idea:** la energía marca qué tan grande puede ser una sociedad, pero no decide cómo se organiza.
>
> 💡 **Tip:** No te asustes con julios y vatios: la distinción que necesitas es total versus ritmo.
>
> 💡 **Tip:** En cada cuenta, pregúntate si estás mirando algo acumulado o algo que se renueva cada año.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- White, L. A. (1943). *Energy and the evolution of culture*. American Anthropologist. — Formulación antropológica clásica. Leer preguntando qué entiende por desarrollo y qué deja fuera esa definición.
- Tainter, J. A. (1988). *The Collapse of Complex Societies*. Cambridge University Press. — Costos crecientes de la complejidad. Leer el capítulo sobre rendimientos marginales decrecientes.
- Smil, V. (2017). *Energy and Civilization: A History*. MIT Press. — Referencia técnica sobre fuentes y convertidores. Consultar los capítulos sobre agricultura tradicional y combustibles antes de fijar coeficientes.
- Wrigley, E. A. (2010). *Energy and the English Industrial Revolution*. Cambridge University Press. — Argumento de la economía orgánica y la salida mineral. Leer con la aritmética de superficie a mano.
- Pomeranz, K. (2000). *The Great Divergence: China, Europe, and the Making of the Modern World Economy*. Princeton University Press. — Comparación ecológica entre regiones avanzadas. Leer la parte sobre tierra y carbón.
- Allen, R. C. (2009). *The British Industrial Revolution in Global Perspective*. Cambridge University Press. — Salarios altos y energía barata. Leer preguntando qué predice para una región minera sudamericana.
- Clark, G., Jacks, D. (2007). *Coal and the Industrial Revolution, 1700–1869*. European Review of Economic History. — Lectura escéptica sobre el papel del carbón. Leer a continuación de Wrigley.
- Morris, I. (2013). *The Measure of Civilization: How Social Development Decides the Fate of Nations*. Princeton University Press. — Índice de desarrollo social con la energía como componente central. Leer el capítulo sobre captura de energía y sus márgenes de error.
- Rubio, M. d. M., Yáñez, C., Folchi, M., et al. (2010). *Energy as an indicator of modernization in Latin America, 1890–1925*. Economic History Review. — Estimación comparada para treinta países de la región, con Chile incluido. Leer primero cómo se construye el consumo aparente.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C111 · Trampas maltusianas y la respuesta de Boserup](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C113 · Sequías, cosechas y conflicto: qué muestra la evidencia →](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
