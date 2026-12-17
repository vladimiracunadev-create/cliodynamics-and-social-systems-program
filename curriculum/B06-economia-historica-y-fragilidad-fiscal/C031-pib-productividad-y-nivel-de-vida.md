<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C030 · Migración, recursos y adaptación](../B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C032 · Inflación y salarios reales →](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C031 · PIB, productividad y nivel de vida

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la contabilidad del producto es una técnica establecida y las grandes tendencias desde el siglo XIX son sólidas, pero los niveles históricos, las comparaciones entre países y la traducción de producto a bienestar dependen de reconstrucciones con márgenes amplios.

![Un PIB por habitante alto pasa por cuatro coladores antes de decir algo sobre el nivel de vida: distribución, propiedad, composición y medición.](../../assets/diagramas/clases/C031.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué te dice y qué no te dice el PIB por habitante, probablemente la cifra más usada para afirmar que un país era rico o pobre. Vas a ver qué entra en ese número, cómo se le descuentan los precios y por qué una serie larga está hecha de retazos.
>
> **Piénsalo así.** Es como juzgar cómo vive una familia sabiendo solo cuánto produce su negocio dividido por el número de personas en la casa. Algo te dice. No te dice quién se lleva la plata, cuántas horas trabajan ni si están sanos.
>
> **Al terminar vas a poder** decidir qué afirmaciones sostiene una serie histórica de producto y cuáles necesitan otra medición.
<!-- /intro -->

## 🏛️ Caso de apertura

Sitúate en Chile hacia 1910, el año en que el país celebró el centenario de su primera junta de gobierno. Las exportaciones de salitre llevan tres décadas reordenando la economía. Tras la Guerra del Pacífico, Chile incorporó Tarapacá y Antofagasta, y con ellas los yacimientos de nitrato que abastecían de fertilizante y de insumos para explosivos a Europa y Estados Unidos. El impuesto a la exportación de salitre y yodo financió una parte muy grande del presupuesto fiscal. Se construyeron ferrocarriles, puertos, liceos, obras sanitarias y edificios públicos.

Las reconstrucciones modernas de la economía chilena sitúan su producto por habitante de ese periodo entre los más altos de América Latina, por detrás de Argentina y Uruguay y claramente por encima de la mayoría de la región (Bértola y Ocampo, 2012). La recopilación estadística de José Díaz, Rolf Lüders y Gert Wagner reúne las series de largo plazo con que hoy se discute esa trayectoria (Díaz, Lüders y Wagner, 2016). Si nos quedamos ahí, el relato es el de un país exitoso.

Ahora coloca al lado otra familia de textos y de cifras de la misma época. La mortalidad infantil estaba entre las más altas de los países con estadísticas, del orden de uno de cada cuatro nacidos vivos o más, según el año y la corrección por subregistro. Los conventillos de Santiago y Valparaíso eran objeto de informes médicos alarmados. En diciembre de 1907, el ejército disparó contra trabajadores del salitre y sus familias reunidos en la Escuela Santa María de Iquique; el número de muertos sigue en disputa. Y la literatura de la «cuestión social» y del centenario está atravesada por la sensación de que la riqueza del país no llegaba a la mayoría de sus habitantes. La historia de precios y salarios del periodo ha sido resumida por Mario Matus con una fórmula que da título a su libro: crecimiento sin desarrollo (Matus González, 2012).

La tensión es el punto de partida de la clase. No hay contradicción lógica entre ambos cuadros, porque miden cosas distintas. Antes de seguir, escribe cuatro mecanismos por los que un producto por habitante alto podría coexistir con condiciones de vida malas para la mayoría. Luego clasifícalos. ¿Cuáles son problemas de **distribución** (el promedio es alto pero la mediana no)? ¿Cuáles de **propiedad** (el producto se genera dentro pero el ingreso se cobra fuera)? ¿Cuáles de **composición** (lo producido no es lo que la gente consume)? ¿Y cuáles de **medición** (la serie está mal construida)?

Esas cuatro casillas organizan el resto de la clase. Un investigador que salta directamente de la serie de producto a una afirmación sobre el malestar social, o sobre su ausencia, está suponiendo sin decirlo que las cuatro están vacías.

## 🎯 Propósito

Lo que viste con Chile hacia 1910 le pasa a casi cualquier serie histórica de producto: la cifra es real, pero se lee como si dijera más de lo que dice. Se la cita para afirmar que un país era rico, que una región se rezagó, que una revolución estalló en plena prosperidad o en plena miseria. Y llega al lector sin su biografía. Una serie que va de 1820 a hoy parece un solo objeto, cuando en realidad es una cadena de reconstrucciones distintas, pegadas unas a otras, ajustadas por precios discutibles y divididas por poblaciones que alguien estimó entre dos censos.

Lo que vas a aprender aquí es a hacerle tres preguntas a esa cifra, en este orden. Primero, de dónde sale: qué actividades cuenta, cuáles deja fuera y cómo se pasa de pesos de cada año a una medida de cuánto se produjo. Segundo, de qué está hecha: si el producto por habitante subió porque cada trabajador rindió más, porque más gente trabajó, porque había más adultos o porque el precio del salitre mejoró. Tercero, qué permite concluir sobre la vida de las personas y qué obliga a buscar en otra parte, en salarios, mortalidad o estatura.

El salitre chileno sirve de laboratorio porque pone las tres preguntas a prueba a la vez: un enclave que emplea a una fracción pequeña de los trabajadores, con utilidades que en buena parte salen del país y un valor que depende de un precio fijado afuera. Al terminar deberías poder recibir una frase como «en 1913 Chile era uno de los países más ricos de América Latina» y escribir, en una página, qué significa, con qué margen y qué no autoriza a concluir.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** producto interno bruto, ingreso nacional e ingreso disponible, e indicar cuál responde a una pregunta histórica dada.
2. **Convertir** una serie nominal en una de volumen y explicar cómo el año base y el índice elegido cambian el resultado.
3. **Descomponer** el crecimiento del producto por habitante en productividad laboral, tasa de ocupación y estructura demográfica.
4. **Calcular** el efecto de los términos de intercambio sobre el ingreso de una economía exportadora y diferenciarlo del crecimiento del volumen producido.
5. **Propagar** el error de una reconstrucción hasta una tasa de crecimiento y decidir si dos periodos son distinguibles.
6. **Contrastar** una serie de producto con indicadores de nivel de vida que no dependen de ella, como salarios reales, mortalidad o estatura.
7. **Redactar** la ficha de procedencia de una serie histórica: fuente, método, empalmes, unidad y margen.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), normalización e índices ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)) y demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)). Ayuda haber trabajado valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)).

## 🧩 Conceptos clave

**Producto interno bruto.** Es el valor de todo lo que se produce dentro de un territorio durante un periodo, contado una sola vez. Para no contar dos veces, de cada sector se toma solo lo que agrega a los insumos que compra: si una panadería compra harina por 60 y vende pan por 100, su aporte al producto son 40, porque la harina ya se contó en el molino. En la práctica se suma el valor agregado de cada sector más los impuestos netos sobre productos, y toda estimación debe decir cuál es su frontera de producción, es decir, qué actividades acepta como producción (el trabajo doméstico, por ejemplo, suele quedar fuera). Se confunde con «cuánto dinero se movió»: la venta de una mina ya existente por 10 millones mueve mucho dinero y no aumenta el producto, porque transfiere un activo y no produce nada nuevo.

**Volumen o producto real.** Imagina que un año se extraen 100 toneladas de nitrato y al siguiente 110, pero el precio se duplicó. En pesos corrientes la producción casi se duplicó; en volumen creció 10 %. El producto real es esa segunda medida: las cantidades, sin el vaivén de los precios. Se calcula valorando las cantidades de cada periodo con los precios de un año de referencia, o con un índice encadenado que actualiza las ponderaciones año a año. El atajo más común es dividir el producto nominal por un índice de precios al consumidor, y falla cuando la economía exporta casi todo lo que fabrica su sector principal, porque la canasta de consumo no contiene salitre.

**Productividad laboral.** Mide cuánto se produce por cada unidad de trabajo. Si la misma cuadrilla saca más nitrato por jornada porque llegó una máquina o se reorganizó la faena, la productividad subió. Se calcula dividiendo el valor agregado en volumen por las horas trabajadas o, cuando no hay horas, por las personas ocupadas, y conviene declarar cuál de las dos se usó. Se confunde con la participación en el empleo: si el producto por habitante sube porque más mujeres pasan a un trabajo remunerado y contabilizado, cada hora no rinde más; lo que cambió fue la tasa de ocupación medida.

**Términos de intercambio.** Dicen cuántas importaciones compra una unidad exportada. Si el precio del salitre sube 30 % y lo que Chile importa cuesta lo mismo, el país compra bastante más con el mismo esfuerzo productivo, aunque no embarque una tonelada adicional. Se miden como el cociente entre un índice de precios de exportación y uno de importación, ambos con la misma base, y la ganancia de ingreso asociada se estima valorando las exportaciones por su poder de compra de importaciones. Que suba el precio de lo que vendes no basta: si el salitre se duplica y también se duplica todo lo que Chile importa, los términos de intercambio no cambiaron, aunque el valor exportado sea el doble.

**Ingreso nacional.** Es lo que perciben los residentes de un país, con independencia de dónde se genere. El producto interno mira el territorio; el ingreso nacional mira a las personas y empresas del país. La conexión es una resta y una suma: al producto interno se le agregan los ingresos de factores (trabajo y capital) recibidos del exterior y se le restan los pagados al exterior. Las utilidades de una oficina salitrera de propiedad británica remitidas a Londres son un caso típico, porque forman parte del producto interno chileno y no del ingreso nacional chileno.

**Indicador independiente de bienestar.** Es una medida de condiciones de vida, como los salarios reales, la mortalidad o la estatura, construida sin usar la serie de producto. Esa independencia es lo que le da valor: si se calcula con otros datos y otros supuestos, puede contradecir al producto, y una prueba que puede contradecirte pesa más que una que repite lo que dijiste. Para reconocerla basta mirar cómo se fabricó. Una estimación de pobreza obtenida aplicando una elasticidad supuesta al producto por habitante no es evidencia adicional sobre el bienestar; es el producto con otro nombre.

## 📖 Desarrollo

### Origen intelectual: una medida hecha para gobernar

La contabilidad del producto nacional moderna se consolidó entre la Gran Depresión y la posguerra, empujada por dos preguntas de gobierno: cuánto había caído la economía y cuánto podía movilizarse para la guerra. Diane Coyle reconstruye esa historia y subraya algo que el uso cotidiano olvida: la frontera de qué cuenta como producción fue objeto de decisiones políticas y prácticas, desde el tratamiento del gasto público hasta el de los servicios financieros y el trabajo doméstico (Coyle, 2014). El agregado que hoy proyectamos hacia 1850 o hacia 1500 fue diseñado para administrar economías industriales de mediados del siglo XX.

La proyección hacia atrás tiene su propia historia. Angus Maddison dedicó décadas a ensamblar estimaciones de población y producto por habitante para prácticamente todo el mundo y para periodos muy largos, en una obra que se volvió infraestructura de la disciplina (Maddison, 2001). Su programa fue continuado por el proyecto que lleva su nombre, que actualiza y revisa las series incorporando reconstrucciones nacionales nuevas (Bolt y van Zanden, 2024). En paralelo, equipos nacionales construyeron cuentas históricas desde abajo. El ejemplo más exigente para una economía preindustrial es la reconstrucción del producto inglés y británico entre 1270 y 1870, hecha por el lado de la oferta a partir de explotaciones agrícolas, producción industrial y servicios (Broadberry et al., 2015).

Hay un argumento sólido a favor de intentarlo, y es este. Sin un intento de medir el tamaño de las economías pasadas, las afirmaciones sobre crecimiento, rezago y divergencia quedan entregadas a impresiones que no pueden refutarse. Una estimación con error grande y supuestos explícitos es preferible a un adjetivo, porque otro investigador puede cambiar el supuesto y mostrar qué ocurre.

La objeción más seria también merece oírse entera. Morten Jerven, trabajando sobre África subsahariana, mostró que incluso para décadas recientes las cifras oficiales y las de las grandes bases internacionales pueden discrepar de manera sustancial para el mismo país y año, y que ordenaciones enteras de países dependen de decisiones estadísticas poco visibles (Jerven, 2013). Si eso ocurre con oficinas de estadística en funcionamiento, el crítico pregunta qué significa un decimal para 1840. La respuesta razonable consiste en graduar las afirmaciones: tendencias largas y diferencias de orden de magnitud resisten; niveles precisos, puntos de quiebre anuales y ordenaciones entre países cercanos, mucho menos.

### Mecanismo contable: de dónde sale la cifra

Hay tres caminos hacia el mismo agregado. Por el **lado de la producción** se suma el valor agregado de cada sector (lo que cada uno añade al valor de los insumos que compra). Por el **lado del ingreso** se suman salarios, excedentes, rentas e impuestos netos. Por el **lado del gasto** se suman consumo, inversión, gasto público en bienes y servicios y exportaciones netas. En teoría coinciden. En la práctica histórica casi nunca se dispone de los tres, y el investigador reconstruye uno con lo que hay.

Para el periodo salitrero, el lado de la producción exportable está comparativamente bien documentado, porque lo que paga derechos de aduana deja registro. La agricultura de subsistencia, el pequeño comercio urbano, el trabajo doméstico y buena parte de los servicios están mal documentados. Esta asimetría tiene una consecuencia con dirección: **la serie mide mejor lo que el Estado gravaba**. Cuando un sector gravado se expande, se expande a la vez la economía y su visibilidad. Es el mismo problema de detección que se estudia en [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) y en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md).

El paso de valores corrientes a volúmenes introduce la segunda capa de decisiones. Supón una economía con dos bienes, nitrato y trigo. Si se valora la producción de todos los años a precios de 1880, cuando el nitrato era relativamente caro, la expansión posterior del nitrato pesará mucho en el crecimiento. Si se valora a precios de 1920, el peso será otro. Este es el clásico problema del número índice, y no tiene una solución única: hay índices con propiedades preferibles, como los encadenados, pero todos responden a la pregunta «cuánto creció la economía *ponderando de esta manera*».

La tercera capa es el denominador. El producto por habitante divide por una población que entre censos está interpolada. Un censo con subenumeración del cinco por ciento infla el producto por habitante en una magnitud similar, y un cambio en la calidad censal entre dos fechas puede fabricar o borrar puntos de crecimiento. Lo aprendido en [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) sobre la ecuación compensadora, que reconcilia dos censos con los nacimientos, las muertes y las migraciones entre ambos, es aquí parte de la medición económica.

El diagrama ordena la cadena completa y marca dónde una afirmación sobre bienestar necesita información adicional.

```mermaid
flowchart TD
    A["Fuentes sectoriales y aduaneras"] --> B["Valor agregado nominal"]
    B --> C["Deflactor y año base"]
    C --> D["Producto en volumen"]
    E["Censos e interpolación"] --> F["Población"]
    D --> G["Producto por habitante"]
    F --> G
    G --> H["Términos de intercambio"]
    H --> I["Ingreso interno real"]
    I --> J["Remesas de utilidades al exterior"]
    J --> K["Ingreso nacional"]
    K --> L["Distribución entre hogares"]
    L --> M["Consumo posible del hogar mediano"]
    M --> N{"Afirmación sobre nivel de vida"}
    O["Salarios, mortalidad, estatura"] --> N
```
Cuenta las flechas que separan el nodo `G`, que es lo que suele citarse, del nodo `N`, que es lo que suele querer decirse. Cada una es un paso en el que la cifra puede dejar de responder la pregunta.

### Descomposición: de qué está hecho el crecimiento

Una identidad simple permite ordenar la pregunta. Si $Y$ es el producto, $P$ la población, $A$ la población en edad de trabajar y $L$ los ocupados, entonces

$$
\frac{Y}{P} = \frac{Y}{L}\cdot\frac{L}{A}\cdot\frac{A}{P}.
$$

El producto por habitante es productividad laboral multiplicada por tasa de ocupación multiplicada por la proporción de personas en edad de trabajar. En logaritmos, los crecimientos se suman. La identidad no explica nada por sí misma, pero obliga a preguntar por dónde entró el cambio. Un aumento de $A/P$ por transición demográfica (véase [C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)) es un dividendo que se agota. Un aumento de $L/A$ tiene techo. Solo $Y/L$ puede crecer durante siglos.

La productividad laboral admite a su vez una descomposición. Robert Solow propuso separar la parte atribuible a más capital por trabajador de un residuo que captura todo lo demás: técnica, organización, calidad del trabajo, errores de medición (Solow, 1957). Con una función de producción Cobb-Douglas (una fórmula simple que liga el producto con el capital y el trabajo) y una participación del capital $\alpha$ (la fracción del ingreso que se lleva el capital), el crecimiento de la productividad laboral se escribe

$$
g_{Y/L} = \alpha\, g_{K/L} + g_{TFP},
$$

donde $g_{K/L}$ es el crecimiento del capital por trabajador y $g_{TFP}$, la productividad total de los factores (por sus siglas en inglés), se obtiene por diferencia: es lo que el producto por trabajador creció más allá de lo que explica tener más capital. Para historia, dos advertencias pesan. La primera es que el stock de capital del siglo XIX se reconstruye con supuestos fuertes sobre inversión y depreciación, de modo que el residuo hereda esos supuestos. La segunda es que en una economía minera el «capital» incluye un recurso natural que se agota: parte de lo que aparece como productividad puede ser liquidación de un activo.

Hay además un efecto de composición entre sectores, que se entiende con un ejemplo. Si trabajadores pasan de una agricultura de productividad baja a una oficina salitrera de productividad medida alta, la productividad promedio sube aunque ninguna de las dos actividades haya mejorado. Ese cambio es real, pero su lectura es distinta: depende de que el sector receptor pueda seguir absorbiendo gente y de que su precio se sostenga. Cuando el salitre se hundió, parte de esa «productividad» se deshizo junto con el traslado.

### Precios externos: crecer sin producir más

Para una economía exportadora, el producto en volumen y el ingreso real pueden separarse durante años. Si la cantidad de salitre embarcada no cambia pero su precio relativo a las importaciones sube un 30 %, el país puede comprar bastante más con el mismo esfuerzo productivo. Su producto en volumen no se ha movido; su ingreso sí. A la inversa, una caída de términos de intercambio empobrece sin que cierre una sola faena.

La corrección habitual consiste en sumar al producto en volumen la diferencia entre las exportaciones valoradas por su poder de compra de importaciones y las exportaciones en volumen. Con $X$ para las exportaciones en volumen y $T$ para el índice de términos de intercambio (base 1),

$$
\text{Ingreso interno real} = Y + X\,(T-1).
$$

El término es grande cuando $X/Y$ es grande. En una economía donde las exportaciones rondan un quinto o más del producto, un movimiento de términos de intercambio del orden de los que experimentaron los exportadores latinoamericanos puede equivaler a varios años de crecimiento. Este mecanismo reaparece en [C034](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md), donde se estudia la exposición exportadora, y en [C036](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md), donde se estudia su reverso en forma de crisis.

### Del producto al nivel de vida

La pregunta por el bienestar tiene al menos tres tradiciones de medición que no pasan por el producto. La primera son los **salarios reales**, objeto de [C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md): cuánto compra la jornada de un trabajador identificado, con una canasta explícita. La segunda es la **demografía**: esperanza de vida, mortalidad infantil, causas de muerte. La tercera es la **antropometría**: la estatura adulta resume la nutrición neta de la infancia y la adolescencia, descontados enfermedad y esfuerzo físico, y puede reconstruirse a partir de registros militares, carcelarios o esqueléticos. Richard Steckel sistematizó el uso de la estatura como indicador de nivel de vida y discutió sus límites (Steckel, 1995).

Cuando los indicadores divergen, la divergencia es el hallazgo. En varios países que se industrializaron durante el siglo XIX, el producto por habitante subió mientras la estatura se estancó o cayó por periodos, un patrón que ha alimentado discusiones sobre urbanización, enfermedad y precios de los alimentos. Ninguno de los indicadores es el verdadero nivel de vida. Cada uno se genera por un camino distinto y deja fuera a alguien: los reclutas no son la población, los obreros con salario registrado no son todos los trabajadores, los muertos inscritos no son todos los muertos.

La versión normativa del problema la formuló con amplitud la comisión presidida por Joseph Stiglitz, con Amartya Sen y Jean-Paul Fitoussi: ninguna cifra única puede cargar con producción, bienestar presente y sostenibilidad, y conviene un tablero de indicadores que no se colapse en uno (Stiglitz, Sen y Fitoussi, 2010). Para historia, la tercera dimensión es la menos atendida. Una sociedad que eleva su consumo agotando un yacimiento, un bosque o un suelo registra ingreso donde hay desahorro, esto es, patrimonio que se gasta como si fuera renta.

### Frontera: series con incertidumbre explícita

El desarrollo metodológico más útil de las últimas décadas es modesto en apariencia: publicar la serie junto con su margen y con las variantes razonables. Tres prácticas lo hacen operativo. La primera es graduar la calidad por periodo y sector, de modo que el lector sepa que 1910 y 1840 no tienen el mismo estatuto. La segunda es entregar versiones alternativas bajo supuestos distintos (deflactor, empalme, población) y mostrar qué conclusiones sobreviven a todas. La tercera es separar el error que se cancela en tasas de crecimiento del que no se cancela: un error constante de nivel del 15 % no altera las tasas, mientras que un error que cambia en el tiempo, como la mejora gradual del registro, se convierte íntegro en crecimiento espurio, es decir, en un crecimiento que aparece en la serie y no ocurrió en la economía.

Queda abierta una discusión de fondo. Para economías preindustriales, algunas reconstrucciones deducen el producto agrícola desde la demanda, a partir de salarios, precios y urbanización (cuánto se comía si la gente ganaba tanto y el pan costaba tanto), mientras otras lo estiman por la oferta, contando cosechas y animales. Las dos familias pueden dar trayectorias diferentes para el mismo país, y la controversia sobre qué significa un salario diario cuando no sabemos cuántos días se trabajaba se retoma en [C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md). Hasta que esa disputa se resuelva caso por caso, usar una serie preindustrial como variable dependiente de un modelo cliodinámico exige correr el modelo con más de una.

## 🧮 Ejemplo trabajado

![Cascada del ingreso por habitante en la República del Nitro: producto 600, ingreso interno 640, ingreso nacional 550 y 470 tras caer los términos de intercambio.](../../assets/diagramas/clases/C031-ejemplo.svg)

Trabajaremos con una economía **ficticia** llamada República del Nitro, inspirada en la estructura de una economía minera pero con cifras inventadas. Queremos saber cuánto mejoró el ingreso de sus residentes entre dos años, A y B, separados por veinte años.

| Magnitud (ficticia) | Año A | Año B |
|---|---|---|
| Producto en volumen, millones de pesos de A | 1.000 | 1.800 |
| Población, miles de personas | 2.500 | 3.000 |
| Población en edad de trabajar, miles | 1.450 | 1.830 |
| Ocupados, miles | 1.000 | 1.300 |
| Exportaciones en volumen, millones de pesos de A | 250 | 600 |
| Términos de intercambio, índice | 1,00 | 1,20 |
| Ingresos de factores pagados al exterior, millones de pesos de A | 50 | 270 |

**Paso 1. El titular.** El producto por habitante pasa de $1000/2{,}5 = 400$ pesos a $1800/3 = 600$ pesos. Es un aumento de 50 % en veinte años, equivalente a

$$
(1{,}50)^{1/20}-1 \approx 2{,}05\,\% \text{ anual}.
$$

**Paso 2. De qué está hecho.** Aplicamos la identidad. La productividad laboral pasa de $1000/1000 = 1{,}000$ a $1800/1300 \approx 1{,}385$ millones por cada mil ocupados: factor 1,385. La tasa de ocupación pasa de $1000/1450 \approx 0{,}690$ a $1300/1830 \approx 0{,}710$: factor 1,030. La proporción en edad de trabajar pasa de $1450/2500 = 0{,}580$ a $1830/3000 = 0{,}610$: factor 1,052. El producto de los tres factores es

$$
1{,}385\times 1{,}030\times 1{,}052 \approx 1{,}50.
$$

En logaritmos, la productividad aporta cerca del 80 % del crecimiento ($\ln 1{,}385/\ln 1{,}5 \approx 0{,}80$), la ocupación alrededor del 7 % y la demografía alrededor del 12 %. Una parte no despreciable es dividendo demográfico y no volverá a repetirse indefinidamente.

**Paso 3. Añadir los precios externos.** En el año B los términos de intercambio están 20 % por encima del año A. El ingreso interno real es

$$
1800 + 600\times(1{,}20-1) = 1920 \text{ millones},
$$

es decir, 640 pesos por habitante. Visto como ingreso, el aumento es de 60 % y no de 50 %. Diez puntos de la mejora dependen de un precio que el país no controla.

**Paso 4. Restar lo que se cobra fuera.** En A se pagaban 50 millones a factores externos, de modo que el ingreso nacional era $1000-50 = 950$, o 380 por habitante. En B se pagan 270 millones, así que el ingreso nacional real es $1920-270 = 1650$, o 550 por habitante. El aumento del ingreso nacional por habitante es

$$
\frac{550}{380}-1 \approx 44{,}7\,\%.
$$

**Paso 5. Someter el resultado a un precio malo.** Supongamos que en el año B+1 los términos de intercambio caen a 0,80 sin que cambie ninguna cantidad ni, por simplicidad, los pagos al exterior. El ingreso interno real pasa a $1800 + 600\times(-0{,}20) = 1680$ y el nacional a 1.410, o 470 por habitante. Respecto de B, el ingreso nacional por habitante cae $1-470/550 \approx 14{,}5\,\%$ **con el producto en volumen intacto**. Una serie de producto no registraría crisis alguna.

**Paso 6. Redactar la conclusión.** «Entre A y B, el producto por habitante de la República del Nitro aumentó 50 %, principalmente por productividad medida y con un aporte demográfico apreciable. El ingreso nacional por habitante aumentó alrededor de 45 %, resultado de una ganancia de términos de intercambio parcialmente compensada por mayores pagos al exterior. Una reversión del precio externo hasta un índice de 0,80 eliminaría más de la mitad de esa mejora en un año. Nada de lo anterior informa sobre la distribución entre residentes». La última frase es parte del resultado.

## 💻 Práctica en código

La práctica responde a una pregunta que rara vez se hace explícita: si una serie tiene error, ¿con cuánta seguridad puede decirse que un periodo creció más que otro? El programa parte de una economía **sintética** cuya verdad conocemos, con crecimiento de 1,2 % anual durante treinta años y de 2,0 % durante los treinta siguientes. Luego genera miles de «reconstrucciones» que se equivocan en tres puntos de referencia (inicio, mitad y final) con errores log-normales, y cuenta cuántas ordenan correctamente los dos periodos. Repite el ejercicio para distintos tamaños de error y, al final, añade un registro que mejora con el tiempo.

```python
import math
import random

def simular(sigma, mejora=0.0, g1=0.012, g2=0.020, n=20000, semilla=31):
    rng = random.Random(semilla)
    verdad = [0.0, 30 * math.log(1 + g1), 30 * (math.log(1 + g1) + math.log(1 + g2))]
    # cobertura registrada: parte por debajo de la verdad y mejora con el tiempo
    cobertura = [math.log(1 - mejora), math.log(1 - mejora / 2), 0.0]
    acierta = 0
    a1 = []
    for _ in range(n):
        obs = [v + c + rng.gauss(0, sigma) for v, c in zip(verdad, cobertura)]
        t1 = math.exp((obs[1] - obs[0]) / 30) - 1
        t2 = math.exp((obs[2] - obs[1]) / 30) - 1
        acierta += t2 > t1
        a1.append(t1)
    a1.sort()
    return 100 * acierta / n, 100 * a1[n // 20], 100 * a1[-n // 20]

print("error  P(orden correcto)  banda 90 % del primer periodo")
for s in (0.03, 0.08, 0.15, 0.25):
    p, lo, hi = simular(s)
    print(f"{s:5.2f}  {p:10.1f} %        [{lo:5.2f} ; {hi:5.2f}] % anual")

print("\nregistro que mejora, error 0.08")
for m in (0.0, 0.10, 0.20):
    p, lo, hi = simular(0.08, mejora=m)
    print(f"cobertura inicial {100*(1-m):5.0f} %  centro primer periodo {(lo+hi)/2:5.2f} % anual")
```

Lee la primera tabla de arriba hacia abajo. Con un error de 3 % en cada punto de referencia, casi todas las reconstrucciones ordenan bien los dos periodos. A medida que el error sube a 15 % y a 25 %, la proporción de aciertos cae y la banda del primer periodo se ensancha hasta incluir tasas muy distintas de la verdadera. Fíjate en que la diferencia real entre periodos, ocho décimas de punto anual, es grande para los estándares de la historia económica: diferencias menores serían invisibles bastante antes.

La segunda parte muestra el problema más peligroso, porque no se promedia. Cuando el registro inicial captura solo el 90 % o el 80 % de la actividad y la cobertura se completa al final, el crecimiento estimado del primer periodo sube de forma sistemática. Aumentar el número de simulaciones no lo corrige, del mismo modo que tener más fuentes igualmente incompletas no lo corregiría.

Como extensiones, introduce una correlación entre los errores de los tres puntos de referencia (un deflactor común) y comprueba qué parte se cancela en las tasas. Después sustituye el criterio «el segundo periodo creció más» por «el segundo periodo creció al menos medio punto más» y observa cuánto más exigente se vuelve la afirmación.

## ⚖️ Qué sostiene la evidencia y qué no

De lo que estamos más seguros es de lo grande. Desde el siglo XIX el producto por habitante de las economías que hoy tienen ingreso medio y alto se multiplicó varias veces, y ese cambio no tiene precedente en los siglos anteriores. Lo confirman reconstrucciones independientes, hechas por la oferta y por el ingreso, y encaja con indicadores físicos de energía, transporte, alfabetización y mortalidad; ningún margen razonable de error lo revierte. Con la misma firmeza se sostiene algo que sale de la propia contabilidad: en economías que viven de exportar pocos productos, el ingreso real puede moverse con fuerza solo por los precios externos, y la historia latinoamericana lo documenta bien (Bértola y Ocampo, 2012).

Cuando bajamos al detalle, la seguridad se reparte de manera desigual. Que Chile estuviera en el grupo de ingreso alto de la región hacia comienzos del siglo XX resiste distintas series y puede afirmarse con confianza moderada. Su distancia exacta respecto de Argentina o Uruguay, o su lugar en un año concreto, ya depende de deflactores, paridades y empalmes, y ahí las series discrepan. Más abajo todavía está la economía preindustrial, incluso la europea mejor estudiada. Allí se discute el nivel y la trayectoria del producto por habitante: los métodos por la oferta y por la demanda pueden dar resultados distintos, y el tratamiento de los días trabajados altera la lectura. También se discute cuánto del crecimiento anterior a las cuentas oficiales, en países con registros débiles, es mejora de cobertura y no crecimiento real, en la línea de la advertencia de Jerven (2013).

Hay, en cambio, inferencias que la evidencia no autoriza y que abundan en los ensayos históricos. Un producto por habitante alto no implica un nivel de vida alto para el hogar mediano; un producto en aumento no excluye el empobrecimiento de grupos grandes; la riqueza que viene de un recurso agotable no es ingreso en sentido pleno; y dos países cuyos productos por habitante difieren en 10 o 15 % en una reconstrucción decimonónica no pueden ordenarse con confianza, porque esa diferencia cabe dentro del error.

Por eso, ante cualquier argumento histórico apoyado en una serie de producto, un árbitro razonable pediría cuatro cosas: la procedencia de la serie, al menos una serie alternativa, el margen declarado por sus autores y un indicador independiente para la parte del argumento que trate sobre la vida de las personas.

## 🌎 Desde Chile y América Latina

Chile dispone de una infraestructura de series largas poco común en la región. Además de la recopilación de Díaz, Lüders y Wagner (2016), la historiografía económica cuenta con la síntesis de Carmen Cariola y Osvaldo Sunkel sobre el siglo que va de 1830 a 1930, escrita desde una preocupación estructuralista por los efectos del sector exportador sobre el resto de la economía (Cariola y Sunkel, 1982). Leer ambas tradiciones juntas es instructivo: comparten muchos datos y no necesariamente la pregunta.

El enclave salitrero obliga a tomar en serio la distinción entre producto interno e ingreso nacional. Una proporción importante de la propiedad de las oficinas, de la comercialización y del transporte estuvo en manos extranjeras, con un peso británico destacado. Parte de la renta se quedó en el país por la vía del impuesto de exportación, que es precisamente lo que vuelve fiscal la historia y conecta esta clase con [C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md). Preguntar «cuánto creció Chile gracias al salitre» sin decir si se habla del territorio, de los residentes o del fisco es hacer tres preguntas a la vez.

Hay también una advertencia sobre fronteras. Las series «de Chile» antes y después de la Guerra del Pacífico se refieren a territorios distintos. Un salto del producto por habitante que coincide con la incorporación de provincias mineras mezcla crecimiento con anexión, y para Perú y Bolivia el mismo episodio es pérdida. El problema de unidades territoriales cambiantes se trató en [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md).

Finalmente, buena parte de América Latina carece de cuentas comparables antes del siglo XX. Para esos casos conviene invertir el orden habitual: empezar por lo que sí se puede medir bien (exportaciones, ingresos fiscales, algunos precios, población con correcciones) y formular la hipótesis en esas variables, sin pasar por un producto por habitante interpolado.

## 🛠️ Taller y ejercicios

**Taller: la ficha de procedencia.** Elige una afirmación publicada sobre el producto por habitante de un país latinoamericano en algún año anterior a 1940. Rastrea la cifra hasta la serie de origen y redacta una ficha de una página con: unidad y año base; territorio cubierto; método de estimación; empalmes; fuente de población; margen o calificación de calidad declarada por los autores; y una serie alternativa. Cierra con dos listas, «esta cifra permite decir» y «esta cifra no permite decir», con tres frases cada una. Déjala reposar un día y vuelve a leerla como si fuera de otra persona: ¿podrías llegar a la misma cifra usando solo lo escrito? Si lo haces con otras personas, intercambien las fichas y comprueben eso mismo.

**Ejercicio 1 (básico).** Clasifica cada operación según aumente o no el producto interno del año y explica por qué: (a) una oficina salitrera produce nitrato que queda en bodega sin venderse; (b) una compañía compra una oficina construida diez años antes; (c) el Estado paga sueldos a preceptores de escuelas públicas; (d) una familia campesina cultiva sus propias papas y las come.

<details>
<summary>Solución</summary>

(a) Sí: entra como variación de existencias, parte de la inversión. (b) No, salvo los servicios de intermediación de la compraventa: es la transferencia de un activo existente. (c) Sí: los servicios públicos no vendidos se valoran habitualmente por su costo, lo que por construcción impide ver cambios de productividad en ellos. (d) En principio sí, porque la producción agrícola para autoconsumo está dentro de la frontera de producción; en la práctica histórica suele estar estimada con supuestos o subregistrada, y su paso al mercado puede aparecer como crecimiento espurio.

</details>

**Ejercicio 2 (básico-intermedio).** En un país ficticio, el producto nominal pasa de 500 a 900 y el deflactor de 100 a 150. La población pasa de 2,0 a 2,4 millones. Calcula la variación del producto real por habitante y compárala con la que obtendría alguien que deflactara con un índice de precios al consumidor que pasó de 100 a 125.

<details>
<summary>Solución</summary>

Con el deflactor del producto, el volumen final es $900/1{,}5 = 600$: crece 20 %, igual que la población, de modo que el producto real por habitante no cambia. Con el índice de consumo, el valor final es $900/1{,}25 = 720$, es decir, 44 % más, y 20 % más por habitante. La diferencia no es un error aritmético: el segundo cálculo mide poder de compra en bienes de consumo e incorpora un cambio de precios relativos. Responde a otra pregunta y no debe rotularse como crecimiento del producto.

</details>

**Ejercicio 3 (intermedio).** El producto por habitante de una economía ficticia creció 40 % en un cuarto de siglo. En el mismo periodo, la proporción en edad de trabajar subió de 0,55 a 0,62 y la tasa de ocupación bajó de 0,70 a 0,66. ¿Cuánto creció la productividad laboral?

<details>
<summary>Solución</summary>

Por la identidad, $1{,}40 = g_{Y/L}\times(0{,}66/0{,}70)\times(0{,}62/0{,}55)$. El factor de ocupación es 0,943 y el demográfico 1,127, cuyo producto es 1,063. Entonces la productividad laboral se multiplicó por $1{,}40/1{,}063 \approx 1{,}317$, un aumento cercano a 32 %. Si se hubiera igualado productividad con producto por habitante, se habría sobrestimado su avance en unos ocho puntos.

</details>

**Ejercicio 4 (intermedio-avanzado).** Las exportaciones en volumen de una economía ficticia equivalen a 35 % de su producto, que es 1.000. ¿Qué caída de los términos de intercambio produce la misma pérdida de ingreso interno real que una recesión de 7 % en el volumen producido, suponiendo que en la recesión los términos de intercambio permanecen en 1?

<details>
<summary>Solución</summary>

La recesión resta 70. Con el producto en 1.000 y exportaciones de 350, la pérdida por precios es $350\,(1-T)$. Igualando, $350\,(1-T)=70$, de donde $T = 0{,}80$. Una caída de 20 % en los términos de intercambio equivale, en ingreso, a una recesión de 7 %. Episodios de deterioro bastante mayores que 20 % ocurrieron en exportadores latinoamericanos, lo que explica por qué el producto en volumen puede subestimar la gravedad de una crisis.

</details>

**Ejercicio 5 (avanzado).** Una autora sostiene que la industrialización de una región mejoró el nivel de vida obrero porque el producto por habitante regional creció 1,5 % anual durante cuarenta años. Un autor sostiene que lo empeoró porque la estatura de los reclutas cayó dos centímetros. Diseña tres análisis que permitan discriminar entre explicaciones e indica qué resultado esperarías bajo cada una.

<details>
<summary>Solución</summary>

Primero, comprobar la selección de los reclutas: si cambiaron los criterios de admisión o la oferta de voluntarios con el mercado laboral, la caída puede ser composicional; bajo esa hipótesis debería atenuarse en cohortes sometidas a conscripción general. Segundo, construir salarios reales de una ocupación constante con canasta local: bajo la tesis optimista deberían subir de forma sostenida; bajo la pesimista, estancarse o caer, en especial deflactados por alimentos. Tercero, separar enfermedad de ingreso comparando estatura y mortalidad entre localidades con distinta densidad urbana y salarios similares: si la caída se concentra en ciudades insalubres, ambas tesis pueden ser parcialmente ciertas, con mayor ingreso y peor entorno sanitario. Un buen diseño fija de antemano qué combinación de resultados contaría contra cada autor.

</details>

## ⚠️ Errores frecuentes

**Citar una serie sin versión.** Las grandes bases históricas se revisan. «Según Maddison» no identifica una cifra: hay que indicar edición o año de la base, unidad y fecha de consulta, o el resultado no es reproducible.

**Restar o sumar tasas como si fueran niveles.** Si el producto crece 30 % y la población 20 %, el producto por habitante crece 8,3 % y no 10 %. En periodos largos la diferencia se vuelve grande.

**Tratar el año base como neutro.** Comparar volúmenes valorados a precios de bases distintas, o empalmar dos series sin revisar el solapamiento, puede introducir un quiebre justo en el año que se quiere explicar.

**Leer la interpolación como observación.** Una serie anual construida entre dos referencias censales separadas por diez años no contiene información anual sobre crisis. Correlacionarla con motines o elecciones año a año es correlacionar contra un supuesto.

**Usar el producto como variable de control universal.** Meter el producto por habitante en una regresión sobre conflicto (una variable de control es la que se añade para «limpiar» el efecto de otra) y declarar «controlado el desarrollo» importa al modelo todo su error de medición, que puede estar correlacionado con la capacidad estatal y por tanto con el propio conflicto.

**Saltar del promedio a la persona.** Ninguna cifra por habitante describe a un habitante. La frase «los chilenos eran más ricos» requiere evidencia distributiva, que se trabaja en [C033](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md).

## ✅ Autoevaluación y rúbrica

Un compañero te muestra la curva del producto por habitante de Chile hacia 1910 y concluye que el país vivía bien. Para contestarle, escribe tus respuestas a estas preguntas y revisa después lo que no te salió:

1. ¿Por qué las utilidades remitidas por una oficina salitrera extranjera forman parte del producto interno chileno y no del ingreso nacional chileno?
2. ¿Qué tipo de error de medición se cancela al calcular tasas de crecimiento y cuál se convierte en crecimiento espurio?
3. ¿En qué circunstancias puede caer con fuerza el ingreso de un país sin que caiga su producto en volumen?
4. ¿Qué diferencia hay entre un indicador independiente de bienestar y uno derivado del producto?
5. ¿Qué parte del crecimiento por habitante atribuible a la estructura por edades no puede sostenerse indefinidamente, y por qué?
6. Si tuvieras que incluir producto por habitante del siglo XIX en un modelo de inestabilidad política, ¿qué análisis de sensibilidad correrías primero?

La ficha de procedencia del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Trazabilidad de la cifra | 25 % | Cita un sitio agregador | Llega a la serie original y su versión | Documenta además empalmes y fuente de población |
| Corrección contable | 25 % | Confunde producto e ingreso | Distingue volumen, ingreso interno e ingreso nacional | Cuantifica la diferencia entre ellos para el caso |
| Tratamiento de la incertidumbre | 20 % | Reporta un punto | Reporta margen o calidad | Muestra qué conclusión cambia con la serie alternativa |
| Contraste con otra evidencia | 15 % | Ninguno | Un indicador independiente | Explica la divergencia o convergencia entre ambos |
| Alcance de la conclusión | 15 % | Infiere bienestar desde el promedio | Delimita lo que la cifra permite | Indica qué dato adicional cambiaría el juicio |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El PIB mide la producción nueva de bienes y servicios en un territorio.
> - Para comparar años hay que descontar los cambios de precios.
> - Las tasas de crecimiento no se restan entre sí como si fueran cantidades.
> - Una serie anual rellenada entre dos censos no informa de crisis año a año.
> - Producto por habitante no es lo mismo que nivel de vida.
>
> **Si te quedas con una sola idea:** el PIB por habitante mide una cosa útil y bastante acotada: cuánto se produce por persona.
>
> 💡 **Tip:** Cuando veas una cifra histórica de PIB, pregunta de qué fuente y de qué versión salió.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Coyle, D. (2014). *GDP: A Brief but Affectionate History*. Princeton University Press. — Historia breve de cómo se construyó la medida y de sus decisiones de frontera. Empezar por los capítulos sobre el origen y preguntarse qué pregunta de gobierno resolvía el agregado.
- Maddison, A. (2001). *The World Economy: A Millennial Perspective*. OECD. — La obra de referencia de las reconstrucciones mundiales de larga duración. Leer los apéndices metodológicos antes que los cuadros.
- Bolt, J., van Zanden, J. L. (2024). *Maddison-style estimates of the evolution of the world economy: A new 2023 update*. Journal of Economic Surveys. — Documenta la versión actualizada de la base Maddison. Leer qué series nacionales se reemplazaron y por qué.
- Broadberry, S., Campbell, B. M. S., Klein, A., et al. (2015). *British Economic Growth, 1270–1870*. Cambridge University Press. — Ejemplo mayor de reconstrucción por el lado de la oferta. Leer el capítulo de un sector con la pregunta de qué se observa y qué se supone.
- Jerven, M. (2013). *Poor Numbers: How We Are Misled by African Development Statistics and What to Do about It*. Cornell University Press. — La crítica más útil a la confianza en series de producto. Leer preguntándose qué parte del argumento se traslada a la América Latina decimonónica.
- Solow, R. M. (1957). *Technical change and the aggregate production function*. The Review of Economics and Statistics. — Origen de la descomposición entre capital por trabajador y residuo. Leer la construcción de las series antes que las conclusiones.
- Steckel, R. H. (1995). *Stature and the standard of living*. Journal of Economic Literature. — Síntesis sobre la estatura como indicador independiente. Atender a la discusión sobre selección de muestras.
- Stiglitz, J. E., Sen, A., Fitoussi, J.-P. (2010). *Mismeasuring Our Lives: Why GDP Doesn't Add Up*. The New Press. — Argumento a favor de un tablero de indicadores. Leer la parte sobre sostenibilidad pensando en un recurso agotable como el nitrato.
- Bértola, L., Ocampo, J. A. (2012). *The Economic Development of Latin America since Independence*. Oxford University Press. — Síntesis comparada de la región con series y discusión de términos de intercambio. Empezar por los capítulos sobre la fase primario-exportadora.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810–2010: La República en cifras. Historical Statistics*. Ediciones Universidad Católica de Chile. — Compilación de series largas chilenas. Consultar el capítulo de cuentas nacionales junto con sus notas de construcción.
- Cariola, C., Sunkel, O. (1982). *Un siglo de historia económica de Chile, 1830-1930: dos ensayos y una bibliografía*. Ediciones Cultura Hispánica. — Interpretación estructuralista del ciclo exportador. Leer preguntando por los encadenamientos entre enclave, fisco y resto de la economía.
- Matus González, M. (2012). *Crecimiento sin desarrollo: precios y salarios reales durante el ciclo salitrero en Chile (1880-1930)*. Editorial Universitaria. — Contrapunto directo entre agregado y condiciones de vida. Leer primero la construcción de la canasta.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C030 · Migración, recursos y adaptación](../B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C032 · Inflación y salarios reales →](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
