<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C033 · Pobreza, desigualdad y movilidad](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C035 · Fragilidad fiscal y deuda →](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C034 · Producción, recursos y comercio

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la vulnerabilidad de economías y fiscos concentrados en pocos productos está bien documentada, pero la existencia y el alcance de una «maldición de los recursos» y de un deterioro secular de los precios primarios siguen en disputa.

![Mapa de la clase C034](../../assets/diagramas/clases/C034.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué pasa cuando una economía vive en buena parte de exportar un producto. Las bonanzas se cuentan fácil desde el derrumbe; la clase te da herramientas para evaluarlas desde dentro, separando lo que hicieron los precios, las cantidades y las decisiones políticas.
>
> **Piénsalo así.** Es como el trabajador independiente al que un solo cliente le da casi toda la pega. Mientras el cliente anda bien, parece un genio de los negocios. La pregunta interesante es qué podía saber y hacer antes de que el cliente dejara de llamar.
>
> **Al terminar vas a poder** medir qué tan expuesta está una economía a un producto y distinguir si un cambio vino por precio o por cantidad.
<!-- /intro -->

## 🏛️ Caso de apertura

En vísperas de la Primera Guerra Mundial, Chile exportaba del orden de dos a tres millones de toneladas anuales de salitre, y el nitrato con sus derivados, como el yodo, representaba la mayor parte del valor de sus exportaciones, habitualmente por encima de dos tercios. Pocos países de su tamaño dependían tanto de un solo rubro. El producto tenía dos grandes usos, fertilizante agrícola e insumo para explosivos, de modo que su demanda estaba atada a la agricultura del hemisferio norte y a la guerra.

La industria formaba parte de una historia más larga de fertilizantes internacionales. Antes del nitrato estuvo el guano peruano; alrededor de ambos se movilizaron capitales europeos, navieras, trabajadores chinos contratados en condiciones de servidumbre, peones andinos y chilenos enganchados. Edward Melillo ha mostrado que esa conexión entre fertilidad agrícola en un extremo del mundo y trabajo coactivo o endeudado en el otro es constitutiva del comercio y no una nota al pie (Melillo, 2012).

La guerra de 1914 sometió al sistema a una prueba doble. Cortó el mercado alemán, uno de los principales, y produjo un colapso inicial con oficinas paralizadas y miles de trabajadores trasladados hacia el centro del país. Después, la demanda aliada de explosivos generó un nuevo auge. Y la misma guerra aceleró la solución que terminaría con la industria: la síntesis de amoníaco por el proceso Haber-Bosch, que había iniciado producción industrial en Alemania en 1913, recibió un impulso enorme precisamente porque el bloqueo impedía importar nitrato chileno. En la década de 1920 la participación del nitrato natural en la oferta mundial de nitrógeno fijado cayó con rapidez, y la Gran Depresión hizo el resto.

Sitúate en 1912 como asesor del Ministerio de Hacienda. Sabes que el producto es agotable, que existe investigación química sobre fijación de nitrógeno y que tu presupuesto depende de un impuesto a esa exportación. No sabes que habrá una guerra mundial en dos años. Escribe tres recomendaciones y, debajo de cada una, qué observación te haría abandonarla. Luego responde: ¿qué recomendación habría sido mala *con la información de 1912* y cuál solo parece mala porque conoces 1931? Esa distinción entre error de decisión y mala fortuna es la columna vertebral de la clase.

## 🎯 Propósito

Una bonanza exportadora es uno de los acontecimientos más fáciles de narrar y más difíciles de evaluar. Durante años suben los embarques, los ingresos, los edificios. Luego cae el precio, o aparece un sustituto, o se agota el yacimiento, y todo lo anterior se reinterpreta como espejismo. La tentación es contar la historia desde el final. Esta clase propone herramientas para contarla desde dentro: con lo que podía saberse, con los mecanismos que operaban y con contrafactuales explícitos.

La decisión de investigación que habilita es **evaluar la exposición de una economía a un producto exportable y distinguir qué parte de una trayectoria se explica por cantidades, por precios, por reasignación interna o por decisiones políticas sobre la renta**. Para ello se necesita medir concentración, descomponer cambios del valor exportado, entender el mecanismo por el que un sector en auge encarece a los demás y revisar con ojo crítico dos tesis grandes: la del deterioro de largo plazo de los términos de intercambio primarios y la de la maldición de los recursos.

El salitre chileno permite trabajar todo esto con un caso de libro y, justamente por eso, con riesgo. Se conoce el desenlace: el nitrato sintético y la Gran Depresión hundieron la industria. Lo interesante es preguntar qué proporción del daño era evitable, qué señales existían antes, qué se hizo con la renta mientras duró y qué habría que observar para decir que la dependencia fue la *causa* de problemas posteriores y no solo su antecedente.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Medir** la concentración de una canasta exportadora y la exposición del ingreso y del fisco a un producto.
2. **Descomponer** la variación del valor exportado en efecto precio, efecto cantidad e interacción.
3. **Explicar** el mecanismo del sector en auge y derivar sus predicciones observables para otros sectores.
4. **Evaluar** una afirmación sobre tendencia secular de precios primarios atendiendo a periodo, serie y quiebres.
5. **Simular** el riesgo de una economía monoexportadora frente a una diversificada y diferenciar volatilidad de nivel.
6. **Criticar** regresiones de maldición de los recursos identificando la endogeneidad de la variable de dependencia.
7. **Formular** un contrafactual explícito para un episodio de bonanza.

**Prerrequisitos:** PIB, productividad y nivel de vida ([C031](../B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md)), inflación y salarios reales ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)) y regresión lineal y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)).

## 🧩 Conceptos clave

**Concentración exportadora.** Es el grado en que el valor exportado se acumula en pocos productos o destinos. *Definición operacional:* índice de Herfindahl-Hirschman, la suma de los cuadrados de las participaciones, calculado con una clasificación de productos declarada. *Contraejemplo:* un país que exporta veinte minerales distintos, todos comprados por la misma industria siderúrgica extranjera, parece diversificado por productos y está concentrado en un solo riesgo de demanda.

**Exposición.** Es la sensibilidad de una variable de interés a un shock en el sector exportador. *Definición operacional:* cambio porcentual del ingreso, del empleo o de la recaudación ante un cambio de 10 % en el precio del producto, bajo supuestos explícitos sobre cantidades y reacción de política. *Contraejemplo:* que el producto sea 70 % de las exportaciones no implica que sea 70 % del producto interno ni del empleo; confundir los denominadores exagera o esconde la exposición.

**Sector en auge y enfermedad holandesa.** Es la contracción relativa de otros sectores transables inducida por una bonanza. *Definición operacional:* durante el auge se aprecia el tipo de cambio real o suben los costos internos, y cae la participación en empleo o producción de transables no beneficiados, controlando por tendencias comparables. *Contraejemplo:* una caída de la agricultura causada por una plaga durante los años del auge coincide con él y no es enfermedad holandesa.

**Encadenamientos.** Son los efectos de una actividad sobre otras a través de sus compras, de sus ventas, del consumo de sus ingresos o de la tributación. *Definición operacional:* proporción del valor generado que se gasta en insumos nacionales, se procesa localmente, financia demanda interna o entra al fisco. *Contraejemplo:* una faena que importa maquinaria, alimentos y combustible y remite sus utilidades puede tener un volumen enorme y encadenamientos productivos pequeños.

**Renta del recurso.** Es el ingreso que excede lo necesario para atraer capital y trabajo a la extracción. *Definición operacional:* valor de venta menos costos de producción, incluido un retorno normal al capital. *Contraejemplo:* el valor bruto exportado no es renta; un yacimiento de ley baja puede exportar mucho y generar poca.

**Contrafactual.** Es la trayectoria que habría seguido la economía bajo una condición alternativa especificada. *Definición operacional:* un escenario o grupo de comparación definido antes de calcular, con los supuestos que lo hacen informativo. *Contraejemplo:* «sin salitre, Chile se habría industrializado como Canadá» es una conjetura sin mecanismo ni regla de comparación, y por tanto no es refutable.

## 📖 Desarrollo

### Origen intelectual: tres tradiciones sobre exportar materias primas

La primera tradición es **optimista**. Desde la teoría clásica de la ventaja comparativa hasta las historias del crecimiento jalonado por productos básicos, exportar aquello en que un territorio es relativamente eficiente permite importar lo demás a menor costo, atrae capital, financia infraestructura y puede desencadenar actividades conexas. Australia, Canadá o los países nórdicos suelen invocarse como casos en que los recursos acompañaron el desarrollo.

La segunda es **estructuralista**. En 1950, Raúl Prebisch desde la CEPAL y Hans Singer desde Naciones Unidas argumentaron que los precios de los productos primarios tienden a deteriorarse en el largo plazo frente a los de las manufacturas, y que la inversión extranjera en enclaves traslada buena parte de las ganancias de productividad hacia los países industriales (Prebisch, 1950; Singer, 1950). La versión fuerte de la tesis tiene mecanismo: elasticidades ingreso menores para los bienes primarios, mercados de trabajo con excedente en la periferia y competencia imperfecta en el centro. Fue además un programa de política, que alimentó la industrialización dirigida por el Estado en la región.

La tercera es la de la **maldición de los recursos**, formulada con datos comparados a partir de los años noventa. Jeffrey Sachs y Andrew Warner documentaron una asociación negativa entre dependencia de exportaciones de recursos naturales y crecimiento posterior, y sostuvieron que no se explicaba fácilmente por variables geográficas o climáticas omitidas (Sachs y Warner, 2001). Los mecanismos propuestos van desde la enfermedad holandesa hasta la captura de rentas, la volatilidad y el debilitamiento institucional.

Cada tradición ve algo que las otras tienden a omitir: la primera, el costo de oportunidad de no exportar; la segunda, la asimetría de poder y de precios; la tercera, los efectos internos y políticos de la renta.

### Mecanismo: cómo un auge encarece todo lo demás

W. Max Corden y J. Peter Neary dieron la formalización de referencia del sector en auge (Corden y Neary, 1982). Su economía tiene tres sectores: uno transable en auge, otro transable rezagado y uno de bienes no transables. El auge opera por dos canales. El **efecto movimiento de recursos** ocurre cuando el sector en auge puja por trabajo y capital, elevando sus precios y sacándolos de los otros sectores. El **efecto gasto** ocurre cuando el ingreso adicional se gasta, en parte en no transables, cuyo precio sube porque no pueden importarse. El resultado es una apreciación del tipo de cambio real: los costos internos suben frente a los precios internacionales y el sector transable rezagado pierde competitividad.

El modelo entrega predicciones que un historiador puede buscar. Durante el auge deberían subir los salarios en zonas y oficios que compiten por la misma mano de obra, encarecerse los servicios y la vivienda, y retroceder los transables sin renta, como cierta agricultura o cierta manufactura. Si el sector en auge es un enclave que usa poco trabajo, el primer canal es débil y domina el segundo, sobre todo a través del gasto fiscal. Ese matiz importa en Chile: la industria salitrera empleó en sus mejores años del orden de varias decenas de miles de trabajadores, una fracción pequeña de la fuerza laboral nacional, mientras que su renta gravada atravesaba el presupuesto entero.

Albert Hirschman amplió la idea de encadenamientos para economías de productos básicos, incluyendo los de consumo y los fiscales (Hirschman, 1977). El encadenamiento fiscal es el decisivo para este bloque: el Estado puede capturar renta y redirigirla hacia educación, caminos o crédito, o puede usarla para sustituir otros impuestos y sostener gasto corriente. La primera opción construye capacidad que sobrevive al recurso; la segunda construye una dependencia.

```mermaid
flowchart TD
    A[Precio mundial alto] --> B[Sector exportador en auge]
    B --> C[Mayor demanda de factores]
    B --> D[Renta privada y fiscal]
    C --> E[Suben salarios y costos]
    D --> F[Gasto interno]
    F --> G[Suben precios de no transables]
    E --> H[Apreciacion del tipo de cambio real]
    G --> H
    H --> I[Se contraen otros transables]
    D --> J{Uso del encadenamiento fiscal}
    J -->|Sustituye otros impuestos| K[Dependencia presupuestaria]
    J -->|Financia capacidad| L[Activos que sobreviven al recurso]
    M[Sustituto tecnico o caida de precio] --> N[Derrumbe]
    K --> N
    I --> N
```

### Medición: precio, cantidad, concentración

La primera herramienta es contable. El valor exportado es precio por cantidad, de modo que su variación admite la descomposición

$$
p_1q_1 - p_0q_0 = \underbrace{(p_1-p_0)q_0}_{\text{precio}} + \underbrace{p_0(q_1-q_0)}_{\text{cantidad}} + \underbrace{(p_1-p_0)(q_1-q_0)}_{\text{interacción}}.
$$

El término de interacción no es despreciable cuando ambos cambian mucho, que es justamente lo que ocurre en los derrumbes. Atribuirlo en silencio al precio o a la cantidad cambia el relato. Una alternativa limpia es trabajar en logaritmos, donde $\ln(p_1q_1/p_0q_0)=\ln(p_1/p_0)+\ln(q_1/q_0)$ y no hay residuo.

La segunda herramienta es el índice de concentración. Con participaciones $s_i$, $HHI=\sum_i s_i^2$. Una economía con un producto que pesa 70 % y seis que pesan 5 % cada uno tiene $HHI=0{,}49+6(0{,}0025)=0{,}505$. Su inverso, cercano a 2, puede leerse como número equivalente de productos.

La tercera es la comparación de fuentes. Las estadísticas de comercio tienen una propiedad valiosa: existen dos veces, en la aduana de salida y en la del país de destino. Las discrepancias pueden deberse a fletes y seguros (valores FOB frente a CIF), a rezagos, a reexportaciones o a subfacturación. Para series del siglo XIX, contrastar registros chilenos con los británicos o alemanes es una prueba de consistencia disponible con frecuencia.

### Controversia I: ¿se deterioran los precios primarios?

La tesis Prebisch-Singer ha sido contrastada durante décadas y su suerte depende de la serie, del periodo y del tratamiento estadístico. Uno de los trabajos más ambiciosos reunió precios relativos de veinticinco productos, algunos con datos que se remontan a cerca de cuatro siglos, y encontró tendencias negativas significativas para una parte de ellos, sin evidencia de tendencias positivas significativas de largo plazo, con resultados heterogéneos entre productos (Harvey et al., 2010).

Los críticos de la tesis fuerte señalan varias cosas. Los índices de manufacturas incorporan mejoras de calidad que inflan su precio aparente. Los costos de transporte cayeron, de modo que el precio en Londres y el recibido en Valparaíso pueden seguir sendas distintas. Y una serie con raíz unitaria o con quiebres puede exhibir tendencias espurias. Los defensores responden que, incluso sin tendencia, la volatilidad y los ciclos largos bastan para hacer peligrosa la especialización.

Jeffrey Williamson añade una complicación histórica: durante buena parte del siglo XIX los términos de intercambio de muchos países periféricos *mejoraron* considerablemente, y sostiene que fue esa mejora la que contribuyó a desindustrializarlos, al volver muy rentable la especialización primaria, mientras que la volatilidad perjudicó la inversión (Williamson, 2011). Es una inversión instructiva: el daño puede venir por la puerta de la bonanza.

### Controversia II: ¿hay maldición?

La regresión típica de la maldición relaciona crecimiento posterior con exportaciones de recursos como fracción del producto o de las exportaciones totales. El problema es visible en el denominador. Un país que por cualquier razón desarrolló poco otras actividades tendrá una razón de dependencia alta *porque* es pobre o está mal gobernado. La variable explicativa contiene el resultado. Frederick van der Ploeg revisa esta literatura y muestra que las conclusiones cambian según se use dependencia o abundancia, según la calidad institucional y según el tratamiento de la volatilidad, y que la pregunta productiva es bajo qué condiciones los recursos ayudan o dañan (van der Ploeg, 2011).

Para la cliodinámica hay un aprendizaje de diseño. Si la hipótesis es que la renta de recursos debilita la capacidad fiscal ordinaria, conviene usar variación que no dependa de decisiones del propio Estado: descubrimientos, cambios de precios mundiales interactuados con dotaciones previas o conquistas de yacimientos por razones ajenas a ellos. Cada opción tiene su amenaza. En el caso chileno, la incorporación de las provincias salitreras fue resultado de una guerra en la que el propio recurso estuvo entre las causas, lo que arruina cualquier lectura ingenua como experimento natural (véase [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)).

### Frontera: exposición como variable dinámica

Un desarrollo útil consiste en dejar de tratar la exposición como un atributo fijo. La misma economía puede estar muy expuesta en ingresos fiscales y poco en empleo, expuesta a precios en el corto plazo y a sustitución técnica en el largo. Un modelo de inestabilidad política debería especificar por qué canal llegaría el shock: desempleo concentrado y migración de retorno, que predicen conflicto laboral; caída de recaudación, que predice atrasos en sueldos públicos y crisis de la coalición gobernante; o pérdida de divisas, que predice inflación y disputa distributiva.

Esa desagregación convierte la frase «la crisis del salitre desestabilizó a Chile» en tres hipótesis con fechas, actores y observables distintos. Las dos clases siguientes del bloque toman el canal fiscal ([C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md)) y el canal de crisis macroeconómica ([C036](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md)).

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C034](../../assets/diagramas/clases/C034-ejemplo.svg)

Una república **ficticia** exporta un mineral y un conjunto de otros bienes. Los datos, inventados, corresponden a un año de auge y a otro tres años posterior.

| Magnitud (ficticia) | Año 0 | Año 3 |
|---|---|---|
| Precio del mineral, pesos oro por tonelada | 100 | 70 |
| Toneladas exportadas, millones | 2,5 | 1,0 |
| Otras exportaciones, millones de pesos oro | 60 | 50 |
| Derecho de exportación, pesos oro por tonelada | 28 | 28 |
| Otros ingresos fiscales, millones de pesos oro | 60 | 48 |

**Paso 1. Valor del mineral.** Pasa de $100\times 2{,}5=250$ a $70\times 1{,}0=70$ millones: una caída de 72 %.

**Paso 2. Descomposición en niveles.** El efecto precio es $(70-100)\times 2{,}5=-75$. El efecto cantidad es $100\times(1{,}0-2{,}5)=-150$. La interacción es $(-30)(-1{,}5)=+45$. La suma, $-75-150+45=-180$, coincide con la caída.

**Paso 3. Descomposición logarítmica.** $\ln(70/250)\approx -1{,}273$, que se reparte en $\ln(0{,}7)\approx -0{,}357$ por precio y $\ln(0{,}4)\approx -0{,}916$ por cantidad. La cantidad explica $0{,}916/1{,}273\approx 72\,\%$ de la caída logarítmica y el precio 28 %. Si alguien describiera el episodio como «el derrumbe del precio», estaría atribuyendo al precio la parte menor.

**Paso 4. Concentración.** En el año 0, el mineral pesa $250/310\approx 80{,}6\,\%$. Tratando las otras exportaciones como un solo rubro, $HHI\approx 0{,}806^2+0{,}194^2\approx 0{,}688$. En el año 3, el mineral pesa $70/120\approx 58{,}3\,\%$ y $HHI\approx 0{,}514$. El índice *mejoró*, y lo hizo porque el sector principal se hundió. Una «diversificación» así es una mala noticia.

**Paso 5. Exposición fiscal.** En el año 0, el derecho recauda $28\times 2{,}5=70$ millones, sobre ingresos totales de 130: 53,8 %. En el año 3 recauda 28 millones, sobre un total de 76: 36,8 %. La recaudación total cayó $1-76/130\approx 41{,}5\,\%$. Obsérvese que un derecho específico, fijado por tonelada, hace que el fisco sea insensible al precio *mientras no cambie la cantidad* y plenamente sensible a la cantidad. Con un derecho *ad valorem* de 28 %, la recaudación habría pasado de 70 a 19,6 millones.

**Paso 6. Redactar.** «Entre los años 0 y 3, el valor exportado del mineral cayó 72 %; en términos logarítmicos, cerca de tres cuartas partes de la caída correspondieron a menores cantidades. Los ingresos fiscales totales cayeron 41 %, con el diseño específico del derecho atenuando el componente precio. La disminución del índice de concentración no indica diversificación productiva. Queda por establecer si la caída de cantidades refleja demanda, sustitución técnica o restricción deliberada de la oferta por los productores». Esa última frase señala el dato que habría que ir a buscar: la existencia de acuerdos de combinación entre productores, que en la industria salitrera real fueron recurrentes.

## 💻 Práctica en código

El programa compara dos economías **sintéticas** durante sesenta años. Ambas exportan por el mismo valor esperado. La primera obtiene todo de un producto; la segunda, de cinco productos cuyos precios comparten un componente global y tienen además un componente propio. Para cada economía se calcula la volatilidad del ingreso exportador y la frecuencia de «crisis», definidas como caídas superiores a 25 % en tres años. El ejercicio se repite con distintos grados de correlación entre los precios.

```python
import math
import random
from statistics import pstdev

def trayectoria(n_prod, rho, rng, anos=60, sigma=0.20, persistencia=0.75):
    comun = 0.0
    propios = [0.0] * n_prod
    serie = []
    for _ in range(anos):
        comun = persistencia * comun + rng.gauss(0, sigma * math.sqrt(rho))
        propios = [persistencia * x + rng.gauss(0, sigma * math.sqrt(1 - rho)) for x in propios]
        serie.append(sum(math.exp(comun + x) for x in propios) / n_prod)
    return serie

def evaluar(n_prod, rho, reps=400):
    rng = random.Random(34)
    vol = crisis = ventanas = 0
    for _ in range(reps):
        s = trayectoria(n_prod, rho, rng)
        vol += pstdev(math.log(x) for x in s)
        for t in range(3, len(s)):
            crisis += s[t] < 0.75 * s[t - 3]
            ventanas += 1
    return vol / reps, 100 * crisis / ventanas

v, c = evaluar(1, 0.0)
print(f"monoexportadora              volatilidad {v:5.3f}   caidas >25 % en 3 anos: {c:5.1f} %")
for rho in (0.0, 0.3, 0.6, 0.9):
    v, c = evaluar(5, rho)
    print(f"5 productos, correlacion {rho:3.1f} volatilidad {v:5.3f}   caidas >25 % en 3 anos: {c:5.1f} %")
```

Lee la salida de arriba hacia abajo. La economía monoexportadora tiene la mayor volatilidad y la mayor frecuencia de caídas fuertes. Con cinco productos independientes, ambas cifras se reducen de manera sustancial. A medida que aumenta la correlación entre precios, la protección se evapora, y con correlación de 0,9 la economía «diversificada» se parece mucho a la que depende de un solo producto.

La lección es directa para leer la historia latinoamericana: contar productos no mide diversificación cuando todos responden al mismo ciclo industrial de las economías compradoras, como ocurrió con muchos minerales y materias primas en 1930. Dos extensiones valen la pena. Añade un sustituto técnico, un año aleatorio a partir del cual la demanda de uno de los productos cae de forma permanente, y compara el daño. Después grava las exportaciones con un fondo que ahorra cuando el ingreso supera su media móvil y desahorra cuando queda por debajo, y mide cuánto suaviza el gasto.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que las economías y, sobre todo, los fiscos concentrados en pocos productos exportables experimentan fluctuaciones grandes de ingreso originadas fuera de sus fronteras. La historia latinoamericana de 1914, 1921 o 1929-1932 lo muestra con claridad (Bulmer-Thomas, 2003).

**Sostiene con firmeza** que un sustituto técnico puede destruir de manera permanente la renta de un recurso. El nitrato natural frente al amoníaco sintético es un caso nítido, con un mecanismo identificable e independiente de la política chilena.

**Sostiene moderadamente** la existencia de efectos de enfermedad holandesa, con magnitudes que dependen del peso laboral del sector, del régimen cambiario y del uso de la renta. Para el Chile salitrero, la evidencia sobre qué habrían sido la agricultura y la manufactura sin el auge es indirecta, y la manufactura también creció en el periodo, algo que complica la versión fuerte.

**Es materia de debate** la tendencia secular de los términos de intercambio primarios, donde los resultados son heterogéneos por producto y sensibles al método (Harvey et al., 2010), y la maldición de los recursos como regularidad general, dada la endogeneidad de las medidas de dependencia (van der Ploeg, 2011).

**No sostiene** que exportar materias primas impida desarrollarse, ni que baste con diversificar para evitar crisis, ni que la caída posterior de un sector demuestre que haberlo explotado fue un error. Tampoco sostiene contrafactuales nacionales grandiosos en ninguna dirección. Un Chile sin salitre habría tenido menos ingreso fiscal, otro territorio, posiblemente otra guerra y otra coalición política; demasiadas cosas cambian a la vez como para asignarle una tasa de crecimiento.

El umbral razonable para una afirmación causal sobre bonanzas es: un mecanismo nombrado, una predicción sobre alguna variable intermedia observable y un caso o periodo de comparación que podría haberla desmentido.

## 🌎 Desde Chile y América Latina

La historiografía chilena sobre el salitre ha oscilado entre lecturas. Una subraya la desnacionalización y la oportunidad perdida: renta extraordinaria en manos extranjeras o consumida por un Estado y una élite que no transformaron la estructura productiva. Otra destaca lo construido con ella, incluida una expansión considerable del aparato educativo y de la infraestructura, y un crecimiento manufacturero nada despreciable. La síntesis de Cariola y Sunkel es útil porque obliga a pensar conjuntamente enclave, fisco, agricultura e industria, en lugar de elegir uno (Cariola y Sunkel, 1982).

El patrón regional tiene variantes que sirven de control informal. El guano peruano es el antecedente más directo: una renta enorme, en gran medida pública, que acabó asociada a endeudamiento externo y a una crisis fiscal antes de la Guerra del Pacífico. El estaño boliviano combinó concentración extrema con un Estado débil frente a unos pocos grandes empresarios. El café brasileño involucró una política activa de sostén de precios, posible porque el país pesaba mucho en la oferta mundial. Y el cobre chileno del siglo XX reabrió el problema con otra institucionalidad: nacionalización, participación de empresa estatal y, más tarde, reglas fiscales y fondos de estabilización.

Comparar esos casos exige cuidado con el problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)), porque no son independientes: comparten acreedores, compradores, asesores y lecciones aprendidas unos de otros. Exige también atender a lo que no aparece en la contabilidad exportadora. El desierto quedó sembrado de oficinas abandonadas y de poblaciones desplazadas; la minería contemporánea de cobre y litio abre disputas por agua y por territorios de comunidades atacameñas y de otros pueblos. Esos costos forman parte de la evaluación de una bonanza, aunque no figuren en la balanza comercial.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en grupos de tres): el memorándum de 1912.** Cada grupo redacta un memorándum de tres páginas dirigido al ministro de Hacienda de Chile en 1912, usando solo información que un funcionario informado pudiera tener ese año. Debe contener: un diagnóstico de exposición con al menos dos denominadores distintos; tres escenarios a diez años con la observación temprana que anunciaría cada uno; una recomendación sobre el uso de la renta; y los perdedores de esa recomendación, con nombre de grupo social. En la segunda hora, otro grupo recibe el memorándum y marca cada frase que dependa de conocer el futuro. Se evalúa la disciplina informativa tanto como el contenido.

**Ejercicio 1 (básico).** Un país ficticio exporta trigo por 30, cobre por 50 y lana por 20. Calcula el índice Herfindahl-Hirschman y el número equivalente de productos.

<details>
<summary>Solución</summary>

Las participaciones son 0,3, 0,5 y 0,2. $HHI=0{,}09+0{,}25+0{,}04=0{,}38$, y el número equivalente es $1/0{,}38\approx 2{,}63$. Tiene tres productos, pero su concentración equivale a la de algo más de dos y medio de igual tamaño.

</details>

**Ejercicio 2 (básico-intermedio).** El precio de un producto sube de 40 a 60 y la cantidad exportada cae de 10 a 8. Descompón la variación del valor en precio, cantidad e interacción.

<details>
<summary>Solución</summary>

El valor pasa de 400 a 480, con variación de +80. Precio: $20\times 10=+200$. Cantidad: $40\times(-2)=-80$. Interacción: $20\times(-2)=-40$. Suma: $200-80-40=80$. Si se hubiera omitido la interacción, se habría reportado un aumento de 120.

</details>

**Ejercicio 3 (intermedio).** El mineral es 75 % de las exportaciones, las exportaciones son 30 % del producto y el sector emplea 6 % de los ocupados. El fisco obtiene 45 % de sus ingresos de un derecho *ad valorem* sobre el mineral. Con cantidades constantes, ¿cuál es el efecto directo de una caída de 20 % en el precio sobre el valor total exportado, sobre los ingresos fiscales y sobre el empleo?

<details>
<summary>Solución</summary>

El valor exportado total cae $0{,}75\times 20=15\,\%$, equivalente a $0{,}15\times 30=4{,}5\,\%$ del producto. Los ingresos fiscales caen $0{,}45\times 20=9\,\%$. El efecto directo sobre el empleo, con cantidades constantes, es cero; cualquier efecto laboral requiere suponer cierres o ajustes. La misma perturbación tiene tres tamaños distintos según el denominador, y por eso hay que nombrar el canal.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo regresa el crecimiento de 1960 a 2000 sobre la razón entre exportaciones de recursos y producto *en 2000*, encuentra un coeficiente negativo y concluye que los recursos frenan el crecimiento. Identifica el problema principal y propone un rediseño.

<details>
<summary>Solución</summary>

El denominador en 2000 es el resultado acumulado del crecimiento que se quiere explicar: un país que creció poco tendrá, mecánicamente, una razón más alta. Hay causalidad inversa incorporada en la definición. Un rediseño usaría una medida de dotación anterior al periodo, o reservas por habitante estimadas con información geológica previa, o la interacción entre dotación inicial y precios mundiales en un panel con efectos fijos. Habría que discutir, además, que el propio descubrimiento de reservas depende de la inversión en exploración y por tanto de las instituciones.

</details>

**Ejercicio 5 (avanzado).** Formula una prueba del mecanismo de enfermedad holandesa para el Chile salitrero que no dependa de series de producto nacional. Indica variables, fuentes plausibles, predicción y principal amenaza.

<details>
<summary>Solución</summary>

Puede explotarse variación interanual y regional: si el mecanismo opera por competencia de trabajo, en años de auge deberían subir más los jornales agrícolas en provincias con mayores flujos históricos de enganche hacia el norte que en provincias poco conectadas. Fuentes plausibles son anuarios estadísticos, memorias ministeriales, contabilidades de haciendas y registros de enganche o de pasajeros de cabotaje. Predicción: interacción positiva entre precio o embarques de salitre y conexión migratoria previa. Amenaza principal: la conexión migratoria no es aleatoria y puede correlacionar con pobreza rural, ferrocarril o puertos que afectan los jornales por otras vías; conviene medirla antes de 1880 y añadir un resultado placebo en años previos a la incorporación de las provincias salitreras.

</details>

## ⚠️ Errores frecuentes

**Contar la historia desde el derrumbe.** El conocimiento del final vuelve obvias decisiones que no lo eran. Toda evaluación de política debe fijar el conjunto de información disponible en la fecha.

**Cambiar de denominador a mitad del argumento.** Pasar de «70 % de las exportaciones» a «la economía dependía en 70 %» es un error aritmético con consecuencias retóricas enormes.

**Leer la caída del índice de concentración como diversificación.** Si el sector dominante se hunde, el índice baja. Hay que mirar el nivel de los demás rubros.

**Atribuir al precio lo que hicieron las cantidades.** O a la inversa. Los dos componentes tienen causas distintas y remedios distintos, y la descomposición cuesta cinco minutos.

**Usar la dependencia como variable exógena.** Las razones de dependencia contienen el desempeño del resto de la economía. Sin una fuente de variación defendible, la regresión describe y no identifica.

**Omitir a quién le llegó la renta.** Hablar de lo que «Chile» ganó con el salitre agrega accionistas extranjeros, fisco, comerciantes, terratenientes proveedores y peones. La distribución de la renta es parte del mecanismo político posterior.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Cuáles son los dos canales del modelo del sector en auge y cuál debería dominar en un enclave que emplea poco trabajo?
2. ¿Por qué la descomposición en logaritmos no tiene término de interacción?
3. ¿Qué diferencia fiscal hay entre un derecho específico por tonelada y uno *ad valorem* ante una caída de precio con cantidades constantes?
4. ¿Qué problema introduce medir la abundancia de recursos con exportaciones como fracción del producto?
5. ¿En qué sentido la tesis de Williamson invierte el relato estructuralista habitual sobre el siglo XIX?
6. Formula un contrafactual sobre el salitre que sea refutable y otro que no lo sea, y explica la diferencia.

El memorándum del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Diagnóstico de exposición | 25 % | Un porcentaje suelto | Dos denominadores correctos | Separa canales fiscal, laboral y cambiario |
| Disciplina informativa | 25 % | Usa hechos posteriores | Solo información de la época | Explicita qué se ignoraba |
| Escenarios | 20 % | Un pronóstico único | Tres escenarios | Cada uno con señal temprana observable |
| Recomendación | 15 % | Genérica | Instrumento concreto | Con costo y condición de abandono |
| Distribución de costos | 15 % | No la menciona | Nombra perdedores | Analiza su capacidad de bloquear la medida |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La concentración mide cuánto de lo exportado depende de pocos productos o destinos.
> - Ser gran parte de las exportaciones no es ser gran parte de toda la economía.
> - El valor exportado puede cambiar por precios o por cantidades, con causas distintas.
> - Un índice de concentración puede bajar solo porque se hundió el sector principal.
> - Juzgar una política exige fijarse en lo que se sabía en ese momento.
>
> **Si te quedas con una sola idea:** una bonanza se evalúa con lo que se podía saber entonces, no con lo que sabes del final.
>
> 💡 **Tip:** Cada vez que aparezca un porcentaje de dependencia, pregunta: ¿porcentaje de qué?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Prebisch, R. (1950). *The Economic Development of Latin America and Its Principal Problems*. United Nations. — Formulación fundacional de la tesis estructuralista. Leer distinguiendo diagnóstico de precios y programa de política.
- Singer, H. W. (1950). *The distribution of gains between investing and borrowing countries*. The American Economic Review. — Argumento paralelo, centrado en la inversión extranjera y los enclaves. Leer pensando en la propiedad de las oficinas salitreras.
- Corden, W. M., Neary, J. P. (1982). *Booming sector and de-industrialisation in a small open economy*. The Economic Journal. — Modelo de referencia del sector en auge. Leer primero la distinción entre efecto gasto y efecto movimiento de recursos.
- Hirschman, A. O. (1977). *A generalized linkage approach to development, with special reference to staples*. Economic Development and Cultural Change. — Amplía los encadenamientos a consumo y fisco. Atender a la parte sobre encadenamientos fiscales.
- Sachs, J. D., Warner, A. M. (2001). *The curse of natural resources*. European Economic Review. — Versión influyente de la tesis de la maldición. Leer preguntando cómo se mide la dependencia.
- van der Ploeg, F. (2011). *Natural resources: Curse or blessing?*. Journal of Economic Literature. — Revisión equilibrada de mecanismos y evidencia. Buen lugar para ordenar hipótesis rivales.
- Harvey, D. I., Kellard, N. M., Madsen, J. B., et al. (2010). *The Prebisch-Singer hypothesis: Four centuries of evidence*. Review of Economics and Statistics. — Contraste de largo plazo por productos. Leer atendiendo a la heterogeneidad de resultados.
- Williamson, J. G. (2011). *Trade and Poverty: When the Third World Fell Behind*. MIT Press. — Términos de intercambio, desindustrialización y volatilidad en la periferia. Leer los capítulos latinoamericanos.
- Bulmer-Thomas, V. (2003). *The Economic History of Latin America since Independence*. Cambridge University Press. — Síntesis regional del modelo exportador y sus crisis. Empezar por los capítulos sobre la fase exportadora y 1929.
- Melillo, E. D. (2012). *The first green revolution: Debt peonage and the making of the nitrogen fertilizer trade, 1840–1930*. The American Historical Review. — Conecta guano, nitrato, agricultura mundial y trabajo coactivo. Leer preguntando qué costos no registra la balanza comercial.
- Cariola, C., Sunkel, O. (1982). *Un siglo de historia económica de Chile, 1830-1930: dos ensayos y una bibliografía*. Ediciones Cultura Hispánica. — Interpretación conjunta de enclave, fisco y estructura productiva. Leer los pasajes sobre el periodo salitrero.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C033 · Pobreza, desigualdad y movilidad](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C035 · Fragilidad fiscal y deuda →](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
