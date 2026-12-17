<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C119 · ¿Ha disminuido la violencia? Pinker, Cirillo y Taleb y sus críticos](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | Fin del programa |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
<!-- /nav -->

# C120 · Complejidad social en una dimensión: el componente principal de Seshat

> **Bloque:** [B16 · Replicaciones y controversias](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — que muchas medidas de escala y organización estatal covarían fuertemente está bien mostrado en Seshat, pero interpretar el primer componente como «la» dimensión de la evolución social es una inferencia discutida por razones de muestreo, imputación y constructo.

![Sociedades dibujadas según su población y su burocracia forman una nube alargada: el primer componente principal es la línea que la atraviesa, y no dice por qué es alargada](../../assets/diagramas/clases/C120.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un resultado muy ambicioso: que sociedades de todo el mundo, a lo largo de milenios, se pueden ordenar casi en un solo eje llamado complejidad. La clase te muestra qué hace la técnica que produce ese eje y qué parte del hallazgo podría venir simplemente del tamaño o de las variables elegidas.
>
> **Piénsalo así.** Si mides a muchos niños el largo del pie, el del brazo y la estatura, todo te va a salir en un solo eje. Eso no significa que pies y brazos sean la misma cosa: en buena parte estás viendo que algunos niños son más grandes.
>
> **Al terminar vas a poder** explicar qué es un componente principal con tus palabras y arbitrar la afirmación de que algo complejo cabe en una sola dimensión.
<!-- /intro -->

## 🏛️ Caso de apertura

Recibes un manuscrito con la siguiente frase en el resumen: «El primer componente principal explica el 76 % de la varianza de nuestras medidas de organización social, lo que demuestra que la complejidad social es una propiedad unidimensional». Antes de abrir los anexos, haz tres experimentos mentales.

**Primero.** Imagina que en lugar de sociedades tienes viviendas de todo el mundo, desde una choza hasta un palacio, y mides superficie, número de habitaciones, metros de cañería, cantidad de ventanas, peso de los materiales y número de puertas. El primer componente explicará una proporción enorme. ¿Has descubierto que la arquitectura humana es unidimensional? Has descubierto que las viviendas difieren mucho en tamaño. Todo lo que distingue a una mezquita de una casona de campo quedará en los componentes «menores».

**Segundo.** Imagina que mides, para cada año entre 1800 y 2000 en un país, los kilómetros de líneas de transmisión, el número de títulos universitarios otorgados, los libros en la biblioteca nacional, la superficie pavimentada y las toneladas de residuos urbanos. Las cinco series crecen. Sus correlaciones serán altísimas y el primer componente será, en esencia, el calendario. Cualquier conjunto de cantidades que se acumulan exhibirá «una dimensión».

**Tercero.** Imagina que la mitad de las celdas estaba vacía y que las rellenaste prediciendo cada valor faltante a partir de las variables observadas de la misma sociedad. Los valores imputados caerán cerca de lo que predice la estructura de correlaciones. Parte de la coherencia que después encuentre el componente principal habrá sido introducida por el procedimiento de relleno.

Ninguno de los tres experimentos demuestra que el resultado de 2018 sea un artefacto. Los autores conocían estos problemas y trataron varios: usaron imputación múltiple, examinaron la capacidad predictiva entre regiones y sostuvieron que la estructura se repite en áreas del mundo con historias ampliamente independientes. Lo que los experimentos muestran es que **la cifra de tres cuartas partes, por sí sola, no discrimina entre la tesis interesante y varias tesis triviales**. El trabajo de arbitraje consiste en identificar qué análisis adicional sí discrimina.

En este bloque hemos auditado cinco resultados famosos como si fuésemos árbitros. Este último tiene una particularidad: es probable que sea en buena medida correcto en su parte descriptiva y discutible en su parte interpretativa. Aprender a escribir ese dictamen, que no es ni aceptación ni demolición, es el objetivo final.

## 🎯 Propósito

El manuscrito de la frase sobre el 76 % tiene un original. En 2018, un equipo encabezado por Peter Turchin tomó datos codificados sobre 414 sociedades de 30 regiones del mundo, a lo largo de unos diez mil años, resumió 51 variables en nueve características (población, territorio, jerarquía, gobierno, infraestructura, sistemas de información, escritura, textos y dinero, entre los aspectos cubiertos) y encontró que un solo componente principal capturaba alrededor de tres cuartas partes de la variación ([77,2 % en el texto del artículo](https://pmc.ncbi.nlm.nih.gov/articles/PMC5777031); Turchin et al., 2018). La lectura que propuso es enorme: las sociedades humanas habrían variado, en lo fundamental, a lo largo de una sola dimensión llamada complejidad, y algunas sin contacto entre sí la habrían recorrido de manera parecida.

La pregunta de la clase es **qué se ha descubierto exactamente cuando muchas medidas caben en un eje**. Primero vas a entender qué calcula la técnica, con aritmética que se hace a mano. Después vas a ver que la técnica *siempre* entrega un primer eje, y que puede salir grande porque las sociedades difieren en tamaño, porque todo sube con los siglos, por qué variables elegiste, por cómo rellenaste los huecos o por cómo codificó quien codificó. A cada sospecha le corresponde una prueba.

Con esto se cierra el bloque, y se nota: vuelven los faltantes de [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md), la procedencia de [C117](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md), las tasas base de [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) y la poca información efectiva de [C119](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md). Te servirá cada vez que alguien te muestre un índice de desarrollo, de democracia o de capacidad estatal y te diga que ahí está todo.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Explicar** qué calcula un análisis de componentes principales y qué significa la proporción de varianza explicada.
2. **Calcular a mano** los valores propios de una matriz de correlaciones equicorrelada e interpretar el primer componente.
3. **Demostrar** por simulación que una tendencia temporal compartida o el tamaño puro pueden producir un primer componente dominante sin un proceso latente único.
4. **Aplicar** un análisis paralelo por permutación y explicar qué hipótesis nula contrasta y cuál no.
5. **Evaluar** el efecto de la imputación y de la selección de variables sobre la dimensionalidad aparente.
6. **Contrastar** la lectura unidimensional con lecturas de umbrales secuenciales y con la crítica antropológica.
7. **Redactar** un dictamen final de arbitraje que integre las herramientas del bloque.

**Prerrequisitos:** Seshat y codificación histórica ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)), valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)), normalización e índices ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)), correlación y covarianza ([C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)), índices compuestos y sensibilidad ([C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md)). Conviene haber completado [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md), que usa la medida de complejidad como insumo.

## 🧩 Conceptos clave

**Componente principal.** Es la línea que mejor atraviesa una nube de puntos. Imagina que pones a cada sociedad como un punto, con su población en un eje y su número de funcionarios en el otro. Saldrá una nube alargada, porque ambas cosas crecen juntas, y si trazas la línea por el largo de la nube, saber dónde cae cada sociedad sobre esa línea te dice casi todo sobre sus dos números. Esa línea es el primer componente. Con nueve variables se hace lo mismo en nueve dimensiones. Técnicamente es la combinación de variables, puestas en la misma escala, que tiene la mayor dispersión posible, y se obtiene de los vectores propios de la matriz de correlaciones (Jolliffe, 2002). No es lo mismo que un índice armado por un comité que decide «40 % población, 60 % escritura»: aquí los pesos los saca el cálculo de los propios datos.

**Varianza explicada.** Es qué porcentaje del largo total de la nube queda recogido por esa línea. Si la nube es un fideo, será casi 100 %; si es redonda como una pelota, la línea no te ahorra nada. Se calcula dividiendo el valor propio del componente (el número que mide cuánta dispersión corre por esa dirección) por la suma de todos, que con $p$ variables estandarizadas es $p$: para el primero, $\lambda_1/p$. Ojo con la lectura: «76 % de varianza explicada» no quiere decir que se haya capturado el 76 % de lo que importa de una sociedad. Habla solo de las columnas que alguien decidió incluir, en esa muestra.

**Factor de tamaño.** Es un primer componente que en el fondo solo dice «esta unidad es grande». Vuelve a los niños: pie, brazo y estatura suben juntos porque unos niños son más grandes que otros. Para saber si tu eje es eso, compara unidades del mismo tamaño: divide por población, o descuéntale a cada variable lo que la población predice y mira lo que sobra (eso se llama residualizar). Si tribunales y moneda siguen yendo juntos entre polidades de población parecida, hay algo más que tamaño.

**Imputación múltiple.** Es una manera honesta de rellenar celdas vacías. Si no sabes cuántos habitantes tenía una ciudad, en vez de escribir «20.000» haces varias copias de la planilla, pones en cada una un valor plausible distinto, repites el análisis en todas y miras cuánto cambian los resultados (Rubin, 1987). Esa variación es la incertidumbre del relleno. Lo contrario, rellenar una sola vez con el promedio de la columna, te hace parecer más seguro de lo que estás y deforma las correlaciones.

**Invarianza de medición.** Es la pregunta de si un indicador significa lo mismo en todas partes. Tener escritura puede ser una excelente señal de que hay administración en Mesopotamia y una pésima señal en los Andes, donde se llevaban cuentas con quipus, cuerdas anudadas. Se revisa calculando el análisis por separado en cada región o periodo y viendo si las variables pesan parecido. Si no, estás sumando peras con manzanas bajo el mismo encabezado.

**Análisis paralelo.** Es un control contra entusiasmarse con ruido, porque hasta una tabla de números al azar produce un primer componente. El procedimiento es desordenar cada columna por separado, como barajar, con lo que se rompe toda relación entre ellas; se hace muchas veces y se anota qué tan grandes salen los componentes. Solo te quedas con los que superan lo que sale barajando (Horn, 1965). Superar esta prueba muestra que las variables no son independientes. No muestra que la causa de que vayan juntas sea un proceso evolutivo único.

## 📖 Desarrollo

### Origen intelectual: la larga historia de medir «cuán compleja»

La idea de ordenar sociedades por su complejidad es tan vieja como la antropología, y arrastra un pasado incómodo: los esquemas decimonónicos de salvajismo, barbarie y civilización ponían a Europa en la cima y sirvieron para justificar la dominación colonial. El neoevolucionismo del siglo XX reformuló el asunto con tipologías —bandas, tribus, jefaturas, Estados— y con medidas de energía, integración o diferenciación.

En paralelo se desarrolló una tradición psicométrica, es decir, inspirada en cómo la psicología construye escalas: se hacen muchas preguntas y se ve si las respuestas se dejan resumir en un puntaje. George Peter Murdock y Caterina Provost construyeron una escala de complejidad cultural a partir de diez rasgos codificados en la Standard Cross-Cultural Sample, entre ellos escritura, asentamiento, agricultura, urbanización, tecnología, transporte, dinero, densidad, integración política y estratificación (Murdock y Provost, 1973). Ya entonces aparecía el fenómeno central: los rasgos covarían fuertemente y admiten un resumen en un índice. La novedad de 2018 no es, por tanto, encontrar que la complejidad se deja resumir en una sociedad etnográfica transversal, sino sostenerlo con una muestra histórica, longitudinal y con más variables.

Esa muestra es la base de datos Seshat, concebida para codificar de manera sistemática variables sobre polidades del pasado con participación de historiadores y arqueólogos y con registro de incertidumbre y desacuerdo (Turchin et al., 2015). Su lógica y sus problemas de codificación se estudian en [C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md). Para esta clase importa un punto: la unidad de análisis es una polidad, o una región natural, observada en cortes temporales de un siglo. Las 414 «sociedades» no son 414 extracciones independientes; muchas son la misma sociedad en siglos sucesivos o Estados emparentados.

### El resultado en su versión más fuerte

El argumento de 2018 puede reconstruirse en cuatro pasos. Primero, se agregan 51 variables en nueve características de complejidad. Segundo, se completan los faltantes con imputación múltiple. Tercero, se extraen componentes principales: el primero concentra alrededor de tres cuartas partes de la varianza y todas las características cargan en él de manera sustancial. Cuarto, se examina si la relación es general: los autores evalúan en qué medida unas características permiten predecir otras, incluso en regiones excluidas del ajuste, y siguen las trayectorias regionales del primer componente a lo largo del tiempo (Turchin et al., 2018).

Lo que vuelve interesante el resultado es el cuarto paso. Que variables se correlacionen en una muestra agrupada es poco informativo. Que **la estructura estimada en unas regiones prediga la de otras**, incluidas regiones con historias largamente separadas como partes de América y de Eurasia, es un hecho que pide explicación. Los autores lo interpretan como evidencia de regularidades evolutivas: ciertas funciones se requieren mutuamente, de modo que una polidad grande sin jerarquía administrativa, o con gran infraestructura y sin medios de movilizar recursos, tendería a no formarse o a no durar.

En su versión más fuerte, la tesis no afirma un destino ni un ranking moral. No dice que todas las sociedades avancen, ni que avanzar sea bueno, ni que la trayectoria sea monótona. Dice que el conjunto de combinaciones observadas ocupa una región estrecha y alargada del espacio de combinaciones concebibles. Esa es una proposición empírica y falsable.

### Cinco amenazas

Si te muestran un primer componente enorme, hay cinco explicaciones que revisar. Una es la de los autores, que hay un proceso común; las otras pueden fabricar el mismo número sin él. El diagrama las pone lado a lado, cada una con la prueba que la delataría (la quinta, la codificación, se discute con la imputación porque ambas meten mano en las celdas).

```mermaid
flowchart TD
    A[Primer componente dominante] --> B{"¿Qué lo produce?"}
    B --> C[Proceso funcional común]
    B --> D[Tamaño de la polidad]
    B --> E[Tendencia temporal compartida]
    B --> F[Selección de variables y casos]
    B --> G[Imputación y codificación]
    D --> H["Prueba: residualizar por población"]
    E --> I["Prueba: diferencias o remover el tiempo"]
    F --> J["Prueba: agregar variables no estatales"]
    G --> K["Prueba: solo celdas observadas"]
    C --> L["Predicción: sobrevive a las cuatro pruebas"]
    H --> L
    I --> L
    J --> L
    K --> L
```

La primera amenaza es el **tamaño**. Población y territorio están entre las características, y otras —niveles jerárquicos, infraestructura— escalan con ellas por razones casi aritméticas. Debe preguntarse cuánta estructura queda entre polidades de población comparable. La respuesta puede ser «mucha», pero hay que mostrarla.

La segunda es la **tendencia temporal**. En un panel de milenios, variables acumulativas suben juntas. La correlación en niveles entre series con tendencia es un caso clásico de relación potencialmente espuria, tratado en [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md). La prueba pertinente es examinar cambios: cuando en una región sube la escritura administrativa entre dos siglos, ¿sube también la jerarquía *en ese intervalo*, más de lo que subiría por la tendencia general? Y cuando hay colapso, ¿bajan juntas?

La tercera es la **selección de variables y de casos**. Las variables de Seshat privilegian atributos que los Estados tienen y documentan: burocracia, tribunales, moneda, textos. Si se hubieran incluido con igual detalle densidad de redes de intercambio entre iguales, mecanismos asamblearios, complejidad del parentesco, saberes rituales o manejo de paisajes, la matriz tendría otra forma. Norman Yoffee ha argumentado desde la arqueología que los modelos de Estado arcaico tienden a proyectar un paquete de atributos que los casos reales combinan de maneras muy diversas (Yoffee, 2005). Y la selección de casos favorece sociedades que dejaron suficiente registro como para ser codificadas, lo que condiciona sobre una variable correlacionada con la propia complejidad.

La cuarta es la **imputación**. Imputar a partir de las correlaciones observadas y luego medir correlaciones tiene un riesgo de circularidad que depende del porcentaje de faltantes, de su patrón y del modelo. La imputación múltiple bien hecha propaga incertidumbre bajo un supuesto de ausencia al azar condicional, o sea, suponiendo que entre sociedades parecidas en lo que sí se observa, el hueco cayó por azar. [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) mostró qué puede ocurrir cuando ese supuesto, o uno peor, gobierna la variable decisiva. El análisis mínimo exigible es comparar con los resultados en casos completos y en correlaciones por pares observados, sabiendo que esas alternativas tienen sus propios sesgos.

La quinta es la **codificación**. Si quien codifica sabe que está describiendo un gran imperio, puede inclinarse a inferir presencia de tribunales o de caminos donde la evidencia es débil, y ausencia en una sociedad que percibe como simple. Este *efecto halo* genera correlación entre variables a través de la mente del codificador. Se detecta con codificación ciega de una submuestra: variables asignadas por personas que no ven las demás variables del caso.

### Variantes y rivales

Una primera variante acepta los datos y discute la linealidad. Jaeweon Shin y colaboradores reexaminaron material de Seshat y argumentaron que el primer componente oculta una secuencia: en una primera fase el crecimiento está dominado por la **escala** de la polidad; superado cierto umbral, el crecimiento adicional se asocia sobre todo a **capacidades de procesamiento de información** y sistemas económicos; cruzado un segundo umbral, la escala puede volver a crecer (Shin et al., 2020). La implicación es importante: una dimensión puede resumir bien la varianza total y ser mala descripción de la dinámica, del mismo modo que la distancia recorrida resume bien un viaje en el que primero se caminó al norte y después al este.

Una segunda rival viene de la crítica antropológica y arqueológica de la propia categoría. David Graeber y David Wengrow sostienen que el registro contiene ciudades sin evidencia clara de gobierno centralizado, sociedades que alternaban estacionalmente formas de autoridad y Estados que combinan de modos distintos el control de la violencia, de la información y del carisma, y que la escala no exige jerarquía (Graeber y Wengrow, 2021). Su libro ha recibido objeciones serias por selección y lectura de casos. En su versión fuerte, sin embargo, plantea una predicción contrastable contra la tesis unidimensional: deberían existir, con frecuencia no despreciable, polidades muy pobladas con valores bajos en jerarquía coercitiva.

Una tercera perspectiva cambia la pregunta. James Scott argumentó que los Estados simplifican y estandarizan aquello que gobiernan para volverlo legible (Scott, 1998). Desde ahí cabe una lectura reflexiva: parte de lo que el primer componente mide podría ser **legibilidad**, la propiedad de una sociedad de producir el tipo de huellas que un equipo moderno sabe codificar. No es una refutación, porque la capacidad de hacer legible es ella misma un atributo organizacional real. Pero cambia el nombre del eje, y el nombre carga con buena parte de la teoría.

Una cuarta, desde la teoría del colapso, recuerda que la complejidad tiene costos. Joseph Tainter la trató como una estrategia de resolución de problemas con rendimientos marginales decrecientes, cuya reversión puede ser una respuesta racional (Tainter, 1988). Para esta lectura, una medida unidimensional es útil solo si permite ver movimientos hacia abajo y preguntar quién ganó con ellos; [C107](../B14-guerra-revolucion-y-colapso/C107-colapso.md) desarrolla el problema.

### Medición: qué significa replicar aquí

«Replicar» puede querer decir cuatro cosas, y un dictamen debe precisar cuál pide. **Reproducir** es correr el código original sobre los datos originales y obtener el mismo valor propio. **Probar robustez** es cambiar decisiones analíticas sobre los mismos datos: imputación, agregación, estandarización, ponderación de regiones. **Recodificar** es pedir a otro equipo que asigne valores a una submuestra desde las fuentes, sin ver los originales. **Extender** es aplicar el protocolo a polidades nuevas, idealmente seleccionadas porque la teoría rival predice que fallará.

La información que aporta cada operación es muy distinta. Reproducir detecta errores de cómputo y no dice nada sobre el efecto halo. Probar robustez detecta dependencia de decisiones y no dice nada sobre la selección de variables. Recodificar ataca la codificación. Extender ataca la generalidad. Un manuscrito que se declara «replicado» porque su código corre ha pasado la prueba menos exigente de las cuatro.

### Frontera: modelos generativos del registro

El horizonte metodológico es pasar de resumir la matriz a modelar cómo se produjo. Un modelo así tendría una variable o varias variables latentes (que no se observan directamente y se infieren de las que sí) por polidad, una dinámica temporal para ellas, dependencia entre polidades por herencia y contacto, y un modelo de observación en el que la probabilidad de que una celda esté codificada dependa de la escritura, la preservación y la intensidad de investigación. Con esa estructura se podría comparar formalmente una latente contra dos o tres, con predicción fuera de muestra por regiones enteras, y propagar la incertidumbre de fechas y de codificación.

Ese programa es caro y tiene problemas de identificabilidad (combinaciones distintas de parámetros pueden producir los mismos datos), del tipo visto en [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md). Pero permite formular la pregunta sustantiva de manera que pueda perderse: ¿cuántas dimensiones dinámicas hacen falta para predecir qué le ocurre a una polidad en el siglo siguiente? Si una basta, la tesis de 2018 saldría muy reforzada. Si hacen falta dos con dinámicas distintas, el 77 % habrá sido un buen resumen de una foto y un mal modelo de una película.

## 🧮 Ejemplo trabajado

![Dos mundos ficticios que dan el mismo 76 % de varianza explicada: al descontar la población, en uno queda 33 % y en el otro 71 %](../../assets/diagramas/clases/C120-ejemplo.svg)

Hagamos a mano la aritmética que está detrás del titular, con un **modelo didáctico**: nueve características estandarizadas cuya correlación es la misma, $r$, para todos los pares. Los números son ficticios y ninguno se atribuye a Seshat.

Antes de la fórmula, el plan. Queremos saber dos cosas: qué correlación entre variables hace falta para obtener el titular del 76 %, y si ese mismo 76 % puede salir de dos mundos muy distintos. Recuerda que una correlación $r$ va de 0 (dos variables no tienen relación lineal) a 1 (suben juntas a la perfección).

**Paso 1. Los valores propios.** Una matriz de correlaciones $p\times p$ con todas las correlaciones iguales a $r$ tiene un valor propio grande y $p-1$ valores propios idénticos:

$$
\lambda_1=1+(p-1)r,\qquad \lambda_2=\dots=\lambda_p=1-r.
$$

El primer vector propio pondera todas las variables por igual, $1/\sqrt{p}$ cada una.

**Paso 2. La varianza explicada.** La proporción del primer componente es

$$
\frac{\lambda_1}{p}=\frac{1+(p-1)r}{p}.
$$

Con $p=9$ y $r=0{,}73$:

$$
\frac{1+8(0{,}73)}{9}=\frac{6{,}84}{9}=0{,}76.
$$

Es decir, **una correlación media de 0,73 entre nueve variables basta para que el primer componente explique 76 %**. El titular es otra manera de decir que las características están muy correlacionadas entre sí. La pregunta científica se traslada íntegramente a por qué lo están.

**Paso 3. Cuánto aporta el tamaño.** Dos características pueden ir juntas por dos razones: porque ambas siguen a la población, o porque algo más las une aunque la población sea la misma. Vamos a repartir el 0,73 entre esas dos razones. Supón que cada característica es $x_j=a\,S+\varepsilon_j$, donde $S$ es el logaritmo estandarizado de la población, $a$ es la carga común y los residuos tienen varianza $1-a^2$ y una correlación $\rho$ entre sí. La correlación total entre dos características es

$$
r=a^2+(1-a^2)\rho.
$$

Si $a=0{,}80$ y queremos $r=0{,}73$, entonces $0{,}64+0{,}36\rho=0{,}73$, de donde $\rho=0{,}25$. En ese mundo, controlar por tamaño deja una correlación residual de apenas 0,25.

**Paso 4. El primer componente de los residuos.** Aplicamos la misma fórmula a la matriz residual:

$$
\frac{1+8(0{,}25)}{9}=\frac{3}{9}\approx 0{,}333.
$$

Descontada la población, el primer componente explicaría un tercio de la varianza residual. Sigue habiendo estructura —la línea de base sin ninguna correlación sería $1/9\approx 0{,}111$— pero la frase «la organización social es unidimensional» ya no describe este mundo.

**Paso 5. Un mundo observacionalmente parecido.** Ahora supón $a=0{,}40$ y la misma correlación total: $0{,}16+0{,}84\rho=0{,}73$, de donde $\rho\approx 0{,}679$. El primer componente residual explica

$$
\frac{1+8(0{,}679)}{9}\approx 0{,}714.
$$

Aquí la tesis fuerte sobrevive con holgura: incluso a igual población, hay un eje organizacional dominante.

**Paso 6. Dictamen.** Los dos mundos producen exactamente el mismo 76 % en la matriz original y conclusiones opuestas después de condicionar en tamaño. El requerimiento de arbitraje queda escrito solo: «Reportar la estructura de correlaciones de las características después de residualizar por población y por siglo. El porcentaje de varianza en niveles no discrimina entre la hipótesis de los autores y la de un factor de escala».

## 💻 Práctica en código

El programa construye tres paneles sintéticos de 30 regiones y 20 siglos, con nueve variables cada uno. En el primero existe de verdad un eje organizacional común. En el segundo no existe tal eje: cada variable es un paseo aleatorio con deriva positiva, independiente de las demás, de modo que solo comparten el paso del tiempo. En el tercero, todas dependen de la población y de nada más. Para cada panel calcula el peso del primer componente en niveles, en cambios entre siglos y después de residualizar por la primera variable, que hace de población.

```python
import random
from math import sqrt
from statistics import mean

def corr_matrix(cols):
    z = []
    for c in cols:
        m = mean(c); s = sqrt(sum((x - m) ** 2 for x in c))
        z.append([(x - m) / s for x in c])
    return [[sum(a * b for a, b in zip(u, v)) for v in z] for u in z]

def pc1(cols):
    R = corr_matrix(cols); p = len(R); v = [1 / sqrt(p)] * p
    for _ in range(300):
        w = [sum(r * x for r, x in zip(f, v)) for f in R]
        n = sqrt(sum(x * x for x in w)); v = [x / n for x in w]
    return 100 * n / p

def residuos(y, x):
    mx, my = mean(x), mean(y)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return [c - my - b * (a - mx) for a, c in zip(x, y)]

def panel(rng, tipo, G=30, T=20, p=9):
    out = []
    for _ in range(G):
        serie = [[0.0] * p for _ in range(T)]
        eje, cur = 0.0, [rng.gauss(0, 0.3) for _ in range(p)]
        for t in range(T):
            eje += rng.gauss(0.35, 0.6)
            if tipo == "solo tiempo":
                cur = [x + rng.gauss(0.35, 0.45) for x in cur]
                serie[t] = cur[:]
            elif tipo == "eje comun":
                pob = eje + rng.gauss(0, 1.3)
                serie[t] = [pob] + [eje + rng.gauss(0, 0.6) for _ in range(p - 1)]
            else:
                serie[t] = [eje] + [eje + rng.gauss(0, 0.9) for _ in range(p - 1)]
        out.append(serie)
    return out

print(f"{'mundo':14s} {'niveles':>8s} {'cambios':>8s} {'sin poblacion':>14s}")
for tipo in ("eje comun", "solo tiempo", "solo tamano"):
    P = panel(random.Random(120), tipo)
    filas = [f for s in P for f in s]
    cols = [list(c) for c in zip(*filas)]
    dif = [[b - a for a, b in zip(x, y)] for s in P for x, y in zip(s, s[1:])]
    dcols = [list(c) for c in zip(*dif)]
    res = [residuos(c, cols[0]) for c in cols[1:]]
    print(f"{tipo:14s} {pc1(cols):7.1f}% {pc1(dcols):7.1f}% {pc1(res):13.1f}%")
```

La columna de niveles es alta en los tres mundos: un lector que solo viera esa columna no podría distinguirlos. La columna de cambios entre siglos desploma el mundo «solo tiempo» hasta cerca de la línea de base de 11 %, porque allí las innovaciones de cada variable son independientes, mientras que los otros dos conservan un primer componente apreciable. La tercera columna separa a esos dos: al descontar la población, el mundo con eje organizacional mantiene un primer componente fuerte, y el mundo de «solo tamaño» queda mucho más abajo. Obsérvese que en ese último mundo la estructura residual no cae del todo a la línea de base: aquí la población se mide sin error, pero en el ejercicio propuesto a continuación verás qué ocurre cuando no.

Tres extensiones. Añade ruido a la variable de población antes de residualizar y comprueba que un control mal medido deja estructura espuria. Borra al azar 40 % de las celdas, rellénalas con la predicción a partir de la media de las demás variables de la fila y observa cómo sube el primer componente. Y programa un análisis paralelo permutando cada columna 200 veces: verás que los tres mundos lo superan holgadamente en niveles, incluido el que no tiene ningún eje.

## ⚖️ Qué sostiene la evidencia y qué no

La parte descriptiva está en buena forma. Entre las polidades codificadas en Seshat, escala, jerarquía, infraestructura, información y dinero van muy de la mano, y un solo índice las resume bien. Ayuda a creerlo que algo parecido hubiera salido décadas antes con otra muestra, etnográfica, y otros codificadores (Murdock y Provost, 1973): es más difícil que sea un accidente de un único proyecto.

¿Será solo que todo sube con los siglos? Probablemente no del todo, porque lo estimado en unas regiones permite predecir en otras. Cuánto queda en pie después de descontar la población, la dependencia entre polidades emparentadas y el efecto halo es otra pregunta, y esa está bastante menos resuelta.

Donde se discute de frente es en la dinámica. Que un eje resuma bien la varianza acumulada no quiere decir que los procesos históricos avancen a lo largo de él, y Shin y colaboradores muestran que con material muy emparentado se puede contar una historia de dos regímenes (Shin et al., 2020). Se discute también el nombre. Si el cuestionario pregunta sobre todo por cosas que hacen los Estados, llamar «complejidad social» a lo que sale es haber puesto parte de la respuesta en las preguntas. Cuánto cambiaría el resultado con un cuestionario diseñado desde otra teoría es algo que, hasta donde alcanza esta clase, nadie ha resuelto de manera sistemática.

Y hay conclusiones para las que este número no da. No ordena a las sociedades por su valor, no predice que una sociedad dada deba recorrer el eje y un puntaje bajo no indica menos sofisticación intelectual, técnica, jurídica o moral. Tampoco prueba por sí solo nada causal sobre religión, guerra o agricultura: los análisis que usan el índice como insumo heredan sus problemas y les suman los propios.

Un dictamen justo aceptaría la descripción, con análisis adicionales obligatorios (residualización, cambios, casos completos, recodificación ciega de una submuestra), y pediría revisión mayor de toda frase que pase de «un componente resume estas variables» a «la evolución social es unidimensional».

## 🌎 Desde Chile y América Latina

Los Andes son el caso que mejor somete a prueba la invarianza de medición. El Estado inca articuló territorio, caminos, depósitos, censos y prestaciones de trabajo a una escala enorme, sin moneda acuñada, sin mercados monetizados de tipo euroasiático y sin una escritura alfabética, con los quipus como tecnología principal de registro. John Murra mostró cómo esa organización se apoyaba en la movilización de trabajo, la redistribución y el control de pisos ecológicos distintos (Murra, 1975). Un índice en el que dinero y textos pesan como características propias puntuará a ese Estado por debajo de polidades mucho menores que sí los tenían. La pregunta para el estudiante es precisa: **¿el residuo andino es ruido alrededor del eje o evidencia de que hay más de una manera de resolver el problema de coordinar a millones de personas?**

El sur de Chile plantea la prueba complementaria. El pueblo mapuche resistió durante siglos la incorporación al dominio español, con capacidad militar, diplomática y de coordinación regional notable y sin un Estado centralizado permanente. Tom Dillehay ha argumentado, combinando arqueología, historia y etnografía, que en la región de Purén y Lumaco se desarrolló una forma de organización política amplia vinculada a paisajes de montículos ceremoniales, redes de parentesco y alianzas (Dillehay, 2007). En una matriz dominada por burocracia, tribunales y textos, ese orden obtendría valores bajos en casi todo, y sin embargo hizo algo que el índice debería ayudar a explicar: sostener acción colectiva a gran escala frente a un imperio.

De ambos casos se desprenden tres prácticas. Reportar siempre los residuos regionales junto con la varianza explicada, porque allí está la información. Distinguir en la codificación entre *ausencia de un medio* (moneda) y *ausencia de una función* (movilizar recursos a distancia), con columnas separadas. Y, cuando la unidad codificada corresponde a un pueblo vivo, tomar en serio las cuestiones de soberanía sobre los datos tratadas en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md): la decisión de puntuar a una sociedad en una escala de complejidad tiene una historia política en la región y sus descendientes tienen algo que decir sobre ella.

## 🛠️ Taller y ejercicios

**Taller final del bloque: el comité editorial.** Eres el comité entero de una revista ficticia. Te llega un manuscrito que construye un «índice de capacidad estatal» para veinte polidades latinoamericanas ficticias en cinco cortes temporales y concluye que la capacidad es unidimensional. Léelo tres veces, poniéndote cada vez un sombrero distinto, y escribe una página por lectura: datos y procedencia (herramientas de [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) y [C117](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md)), inferencia y tasas base ([C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) y [C119](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md)) y constructo (esta clase). Con tus tres informes delante, fíjate en qué se contradicen, decide qué pesa más y redacta la carta de decisión, que debe contener: decisión, tres requerimientos ordenados por importancia, para cada uno el resultado que llevaría al rechazo, y un párrafo sobre qué parte del manuscrito debería publicarse aunque fallen las pruebas. Si lo haces con otras personas, cada una puede quedarse con un sombrero y la carta se negocia entre todas.

**Ejercicio 1 (básico).** Con $p=5$ variables equicorreladas y $r=0{,}50$, calcula los valores propios y la proporción de varianza del primer componente.

<details>
<summary>Solución</summary>

$\lambda_1=1+4(0{,}50)=3$ y los otros cuatro valores propios valen $0{,}50$ cada uno. La suma es 5, como debe ser con cinco variables estandarizadas. El primer componente explica $3/5=60\,\%$ de la varianza. Una correlación moderada de 0,50 ya produce un primer componente claramente dominante.

</details>

**Ejercicio 2 (básico-intermedio).** Un manuscrito reporta 80 % de varianza en el primer componente con 4 variables; otro reporta 55 % con 20 variables. Suponiendo equicorrelación, ¿en cuál es mayor la correlación entre variables?

<details>
<summary>Solución</summary>

Despejando, $r=(p\cdot s-1)/(p-1)$, donde $s$ es la proporción explicada. Para el primero, $r=(3{,}2-1)/3\approx 0{,}733$. Para el segundo, $r=(11-1)/19\approx 0{,}526$. La correlación es mayor en el primero. El ejercicio muestra que las proporciones de varianza no son comparables entre estudios con distinto número de variables sin esta traducción.

</details>

**Ejercicio 3 (intermedio).** Con el modelo del ejemplo trabajado y correlación total $r=0{,}73$, halla la carga $a$ de la población para la cual la correlación residual $\rho$ sería exactamente cero. Interpreta.

<details>
<summary>Solución</summary>

Con $\rho=0$ se tiene $r=a^2$, de modo que $a=\sqrt{0{,}73}\approx 0{,}854$. Si cada característica correlacionara alrededor de 0,854 con la población y los residuos fuesen independientes, el 76 % de varianza del primer componente sería enteramente un factor de tamaño. La cifra da un criterio empírico: hay que mirar cuán lejos de ese valor están las correlaciones observadas con la población y cuánta correlación residual queda.

</details>

**Ejercicio 4 (intermedio-avanzado).** En una matriz con dos variables de correlación verdadera cero, falta 50 % de los valores de la segunda. Un analista imputa cada faltante con el valor de la primera variable en la misma fila, suponiendo que «van juntas». Si ambas tienen varianza uno y los faltantes son completamente al azar, ¿qué correlación encontrará aproximadamente después?

<details>
<summary>Solución</summary>

Sea $X$ la primera e $Y^*$ la segunda tras imputar. En la mitad observada la covarianza con $X$ es 0 y en la mitad imputada es $\operatorname{Var}(X)=1$, de modo que $\operatorname{Cov}(X,Y^*)=0{,}5$. La varianza de $Y^*$ sigue siendo 1, porque es una mezcla de dos variables de media cero y varianza uno. La correlación resultante es aproximadamente $0{,}5$, creada íntegramente por la regla de relleno. Los procedimientos de imputación múltiple bien especificados no hacen esto, pero el ejemplo aísla la dirección del riesgo.

</details>

**Ejercicio 5 (avanzado).** Escribe el protocolo, en no más de 250 palabras, para una recodificación ciega que permita estimar el efecto halo en una base de datos histórica. Indica qué resultado lo confirmaría.

<details>
<summary>Solución</summary>

Respuesta modelo. Seleccionar al azar 60 polidades-siglo, estratificando por región y por nivel del índice original. Para cada una, preparar tres paquetes de fuentes recortados temáticamente (justicia, infraestructura, fiscalidad), eliminando nombre de la polidad, población y referencias a otros atributos en la medida de lo posible. Asignar cada paquete a un codificador distinto, que no vea los otros dos ni los valores originales, con el mismo manual y la opción «desconocido». Duplicar 20 % de las asignaciones para estimar acuerdo entre codificadores. Calcular la matriz de correlaciones entre los tres bloques con los códigos ciegos y compararla con la matriz original de las mismas 60 unidades, con intervalos por remuestreo agrupado por región. El efecto halo quedaría respaldado si las correlaciones entre bloques fuesen sistemáticamente menores en la codificación ciega, en exceso de lo atribuible a la menor fiabilidad medida en las asignaciones duplicadas. Quedaría debilitado si la estructura se mantuviera. Prerregistrar manual, muestra y criterio antes de codificar.

</details>

## ⚠️ Errores frecuentes

**Leer la varianza explicada como verdad explicada.** El porcentaje se refiere a las columnas incluidas. Agregar cinco variables casi duplicadas de población lo aumentaría sin añadir conocimiento.

**Nombrar el componente y luego razonar con el nombre.** Una vez que el eje se llama «complejidad», es fácil importar todo lo que la palabra connota. Conviene releer el argumento llamándolo PC1 y ver qué frases siguen en pie.

**Controlar por lo que se quiere explicar.** El error simétrico del entusiasta: residualizar por población y concluir que no hay eje organizacional ignora que la organización puede ser la causa de que la polidad haya podido crecer. La residualización informa sobre estructura condicional y no decide la dirección causal.

**Tratar polidades-siglo como independientes.** Cortes sucesivos de una misma región y Estados emparentados comparten historia. Los intervalos y las pruebas deben agrupar o modelar esa dependencia.

**Confundir reproducir con replicar.** Que el código devuelva el mismo valor propio es condición mínima. No dice nada sobre codificación, selección de variables ni generalidad.

**Escribir dictámenes sin parte constructiva.** Un informe que enumera amenazas aplicables a cualquier trabajo histórico no ayuda a decidir nada. Cada objeción debe venir con el análisis que la resolvería y con el resultado que haría retirarla.

## ✅ Autoevaluación y rúbrica

Es la última autoevaluación del programa. Tómala como la conversación que tendrías con alguien que te muestra, muy contento, su índice del 76 %, y contesta por escrito:

1. ¿Qué correlación media entre nueve variables produce un primer componente de 76 %, y qué implica eso para la lectura del titular?
2. ¿Por qué el análisis paralelo por permutación no protege contra una tendencia temporal compartida?
3. ¿Qué prueba distingue un factor de tamaño de un eje organizacional, y qué no puede decidir esa prueba?
4. ¿Qué añade la capacidad predictiva entre regiones que no añade la varianza explicada en la muestra agrupada?
5. ¿Por qué el caso inca es un problema de invarianza de medición?
6. De los cinco resultados auditados en el bloque, ¿cuál cambió más tu forma de escribir un resumen y qué frase concreta dejarías de escribir?

El dictamen final del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Descripción exacta de la afirmación | 15 % | Parafrasea el titular | Separa descripción e interpretación | Separa además estática y dinámica |
| Análisis de alternativas | 25 % | «Podría ser espurio» | Identifica tamaño, tiempo e imputación | Asocia a cada una una prueba que discrimina |
| Datos y constructo | 25 % | Acepta variables dadas | Discute codificación e invarianza | Propone recodificación o caso de extensión |
| Criterios de decisión | 20 % | Sin umbrales | Indica qué pediría | Indica qué resultado llevaría a rechazar y cuál a aceptar |
| Equidad con los autores | 15 % | Caricatura | Resume su mejor argumento | Identifica qué debe publicarse en cualquier caso |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un componente principal es un resumen que junta variables que se mueven juntas.
> - Ese método siempre entrega un primer componente, así que encontrarlo no sorprende.
> - El porcentaje explicado se refiere solo a las variables que se incluyeron.
> - Parte del eje puede ser un factor de tamaño: todo crece con la población.
> - Una buena crítica dice qué análisis resolvería la duda.
>
> **Si te quedas con una sola idea:** que muchas medidas quepan en un eje no prueba que las sociedades tengan una sola manera de cambiar.
>
> 💡 **Tip:** Prueba releer las conclusiones cambiando la palabra «complejidad» por «componente 1».
>
> 💡 **Tip:** Es la síntesis del bloque: ten presentes los problemas de datos faltantes de la primera clase.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018). *Quantitative historical analysis uncovers a single dimension of complexity that structures global variation in human social organization*. Proceedings of the National Academy of Sciences. — Objeto de la auditoría. Leer primero materiales y métodos, preguntando qué se imputa y cómo se valida entre regiones.
- Turchin, P., Brennan, R., Currie, T., et al. (2015). *Seshat: The global history databank*. Cliodynamics. — Diseño de la base de datos. Leer la lógica de codificación con la pregunta de dónde podría entrar un efecto halo.
- Shin, J., Price, M. H., Wolpert, D. H., et al. (2020). *Scale and information-processing thresholds in Holocene social evolution*. Nature Communications. — La lectura de umbrales secuenciales. Empezar por la figura central y contrastarla con la idea de un eje único.
- Murdock, G. P., Provost, C. (1973). *Measurement of cultural complexity*. Ethnology. — Antecedente etnográfico de la escala de complejidad. Leer qué diez rasgos se eligieron y cuáles faltan.
- Jolliffe, I. T. (2002). *Principal Component Analysis*. Springer. — Referencia técnica general. Leer los capítulos iniciales y la discusión sobre interpretación de componentes.
- Horn, J. L. (1965). *A rationale and test for the number of factors in factor analysis*. Psychometrika. — Origen del análisis paralelo. Leer preguntando cuál es exactamente la hipótesis nula.
- Rubin, D. B. (1987). *Multiple Imputation for Nonresponse in Surveys*. Wiley. — Fundamento de la imputación múltiple. Leer los supuestos sobre el mecanismo de ausencia antes que las fórmulas.
- Yoffee, N. (2005). *Myths of the Archaic State: Evolution of the Earliest Cities, States, and Civilizations*. Cambridge University Press. — Crítica arqueológica del paquete estatal. Empezar por los capítulos iniciales sobre neoevolucionismo.
- Graeber, D., Wengrow, D. (2021). *The Dawn of Everything: A New History of Humanity*. Allen Lane. — Rival antropológica de la secuencia escala-jerarquía. Leer los capítulos sobre ciudades tempranas, contrastando cada caso con la literatura especializada.
- Scott, J. C. (1998). *Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed*. Yale University Press. — El concepto de legibilidad. Leer la primera parte pensando en qué huellas sabe codificar una base de datos.
- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Organización andina sin moneda. Leer primero el ensayo sobre el control de pisos ecológicos.
- Dillehay, T. D. (2007). *Monuments, Empires, and Resistance: The Araucanian Polity and Ritual Narratives*. Cambridge University Press. — Organización política mapuche y paisajes monumentales. Leer preguntando qué puntaje recibiría y qué perdería ese puntaje.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C119 · ¿Ha disminuido la violencia? Pinker, Cirillo y Taleb y sus críticos](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | Fin del programa |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
