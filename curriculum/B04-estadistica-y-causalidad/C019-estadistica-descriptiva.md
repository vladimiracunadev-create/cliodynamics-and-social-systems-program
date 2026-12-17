<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C076 · Procesos estocásticos y cadenas de Markov](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C020 · Correlación y covarianza →](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C019 · Estadística descriptiva

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — las medidas de resumen son matemática asentada; lo discutible en cada aplicación histórica es qué población se resume, con qué denominador y qué queda oculto al resumir.

![Un valor extremo arrastra la media como un peso lejano en un sube y baja; la mediana no se mueve.](../../assets/diagramas/clases/C019.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De lo primero que se hace con los datos, antes de cualquier modelo: mirarlos y contarlos sin engañar. Vas a ver que hasta una frase inocente como «el precio promedio fue tanto» esconde un montón de decisiones que alguien tomó sin avisarte.
>
> **Piénsalo así.** Imagina que te preguntan cuánto te demoras al trabajo. Casi siempre son 30 minutos, pero un día hubo un choque y fueron tres horas. Si das el promedio, describes un viaje que nunca hiciste. Si borras ese día, escondes justo lo que más importaba.
>
> **Al terminar vas a poder** describir una serie de datos eligiendo bien cómo resumirla, y detectar qué decisiones quedaron escondidas detrás de una cifra.
<!-- /intro -->

## 🏛️ Caso de apertura

Dos estudiantes reciben la misma carpeta. Contiene, para una villa ficticia llamada Trigales, el precio anual de la fanega de trigo durante doce años y el número de motines de subsistencia registrados por el cabildo en esos mismos años. Se les pide un párrafo que responda: ¿eran caros esos años?

El primero escribe: «El precio medio de la fanega en el período fue de 22,7 reales, con una desviación estándar de 10,0 reales. Se trata, por tanto, de un mercado de precios elevados y muy volátiles».

El segundo escribe: «En once de los doce años la fanega se cotizó entre 17 y 23 reales, con una mediana de 20. El año restante alcanzó 54 reales. Se trata de un mercado bastante estable interrumpido por un episodio de carestía extrema».

Ambos han calculado bien. Ninguno ha inventado nada. Y sin embargo describen mundos distintos: en el primero, los habitantes de Trigales viven en una incertidumbre permanente sobre el precio del pan; en el segundo, viven años parecidos entre sí hasta que un año los golpea. Si después alguien quiere explicar los motines, la diferencia es decisiva. La primera descripción invita a buscar una relación continua entre nivel de precios y protesta. La segunda invita a preguntar qué pasó en ese año singular, si hubo motín, y si la relación es de umbral.

El origen de la discrepancia es aritmético. La media y la desviación estándar son sensibles a valores extremos, y aquí un solo valor, el 54, mueve la media de 19,8 a 22,7 y multiplica la desviación estándar por más de cinco. El primer estudiante resumió la serie con dos números diseñados para distribuciones aproximadamente simétricas y sin valores aislados. El segundo miró la serie antes de elegir los números.

Hay una tercera capa. El cuaderno del cabildo del que (en nuestra ficción) proceden los precios registra la cotización del día de San Juan, a fines de junio. En un régimen agrícola con cosecha de verano, ese es precisamente el momento en que el grano del año anterior se está agotando. «El precio anual» resulta ser el precio de un día, y de un día sistemáticamente caro. Ninguno de los dos informes lo menciona, porque el dato venía en una nota al margen. La estadística descriptiva empieza, por eso, antes de la primera fórmula: empieza preguntando qué es exactamente cada celda.

Antes de seguir, escribe tu propio párrafo de tres frases sobre Trigales. Guárdalo. Al final de la clase lo reescribirás.

## 🎯 Propósito

Fíjate en lo que acaba de pasar en Trigales: dos personas con los mismos doce números contaron dos historias distintas, y ninguna se equivocó en la cuenta. Ese es el problema de hoy. Resumir una serie parece la parte inocente del trabajo, lo que se hace antes de los modelos «de verdad», y es justo donde más decisiones se toman sin que nadie se entere. Quien escribe «el precio medio del trigo fue de 23 reales por fanega» eligió un período, una plaza, una medida de capacidad, qué hacer con los años sin cotización, un tipo de promedio y si descontaba o no la inflación. Quien escribe «hubo 40 motines en el siglo» decidió qué es un motín, si tres días de disturbios en la misma plaza son uno o tres, y qué territorio cuenta. Ninguna de esas elecciones aparece en la frase, y cualquiera de ellas puede dar vuelta la conclusión.

Por eso empezamos aquí. Todo el bloque B04 gira alrededor de una pregunta vieja: **¿anticipa el precio del trigo los motines de subsistencia?** La vas a responder diez veces, cada vez con una herramienta más exigente, y en varias de esas ocasiones descubrirás que la respuesta anterior estaba mal. Antes de la primera respuesta hay que saber, simplemente, qué aspecto tienen las dos series.

Al terminar la clase podrás tomar una serie histórica que nunca habías visto y, en una hora, armar una página que diga qué se resumió, qué valores dominan el resultado y qué comparaciones son legítimas, con tres cosas que esa página no permite afirmar. El material de trabajo es sintético: villas, precios y motines inventados. Eso tiene una ventaja que ningún archivo concede, porque en varios ejercicios sabrás cómo se generaron los datos y podrás comprobar si tu herramienta lo recupera.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** entre unidad de observación, variable y denominador en una serie histórica, y detectar cuándo un resumen los ha confundido.
2. **Calcular e interpretar** media, mediana, desviación estándar, rango intercuartílico y desviación absoluta mediana, explicando cómo responde cada uno a un año de hambruna.
3. **Elegir** entre escala lineal y logarítmica para describir precios, y justificar la elección por la pregunta.
4. **Construir** tasas de motines con denominadores explícitos (años-villa, población expuesta) y explicar por qué un conteo bruto no es comparable.
5. **Reconocer** la paradoja de Simpson en una tabla agregada y decidir qué desagregación mostrar.
6. **Programar** un informe descriptivo reproducible en Python con la biblioteca estándar.
7. **Redactar** una nota de alcance que separe lo que la descripción muestra de lo que sugiere.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), normalización e índices ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)) y paneles sociedad-tiempo ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)). Conviene haber leído la clase sobre valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)). No se presupone ningún curso previo de estadística.

## 🧩 Conceptos clave

**Unidad de observación.** Abre cualquier planilla: cada fila es *algo*, y ese algo es la unidad de observación. Para saber si la tienes clara, completa la frase «cada fila es un(a) ___ en ___»; «una villa en un año agrícola» funciona. La confusión se nota cuando una tabla mezcla filas de villas, filas de las provincias que las contienen y una fila final de «total del reino»: ahí no hay unidad, y cualquier promedio cuenta a algunas personas tres veces.

**Medida de centro.** Cuando alguien pregunta cuánto costaba «normalmente» el trigo, espera un número que represente a un año corriente. Hay dos candidatos. La media es la suma dividida por el número de observaciones; la mediana es el valor que, con los datos ordenados, deja la mitad a cada lado. Con los precios 12, 14, 13, 15, 14, 13 y 45, la media es 18 y la mediana 14, y solo la segunda se parece a algún año que alguien haya vivido. Se confunden porque en el habla diaria ambas son «el promedio», pero responden preguntas distintas.

**Medida de dispersión.** Dos pueblos pueden tener el mismo precio medio y vivir cosas muy distintas: en uno los precios casi no se mueven, en el otro dan saltos. Esa diferencia es la dispersión, y se mide de varias maneras. La desviación estándar muestral es la raíz del promedio de los cuadrados de las distancias a la media (dividiendo por $n-1$). El rango intercuartílico es la distancia entre los percentiles 75 y 25, o sea, el ancho de la mitad central. La desviación absoluta mediana (MAD) es la mediana de las distancias a la mediana. Decir que «el precio osciló entre 17 y 54» no es ninguna de las tres: es el rango, que depende por completo de los dos años más raros y crece solo por alargar la serie.

**Robustez.** Un estadístico es robusto cuando cambia poco aunque alteres, de cualquier manera, una fracción pequeña de los datos. Se mide con el *punto de ruptura*: la menor proporción de observaciones contaminadas capaz de llevar el estadístico tan lejos como se quiera. Para la media es casi cero (basta un dato), para la mediana es cerca de 50 % (Huber, 1981). No lo confundas con borrar a mano el año de hambruna y promediar el resto: eso no es usar un estadístico robusto, es editar la muestra después de haberla visto.

**Denominador de exposición.** Un conteo solo significa algo frente a cuántas oportunidades hubo de que ocurriera. Para motines, es el producto de unidades por tiempo observado: años-villa, o millones de habitantes-año. «Londres tuvo más motines que un pueblo de ochocientas personas» compara conteos cuyas exposiciones difieren en varios órdenes de magnitud, y por eso no dice nada sobre cuál de los dos es más propenso.

**Sesgo de agregación.** Es lo que pasa cuando el resumen del conjunto cuenta algo distinto de lo que ocurre dentro de sus partes. Lo reconoces porque la comparación entre dos grupos cambia de tamaño, o incluso de signo, al separar por una tercera variable. Cuando se invierte el signo se habla de paradoja de Simpson (Simpson, 1951). Ojo: que dos subgrupos tengan tasas distintas entre sí no es una paradoja; lo es que la comparación que te importa se dé vuelta al juntarlos.

## 📖 Desarrollo

### De dónde viene la idea de resumir una sociedad

La estadística nació, incluso etimológicamente, ligada al Estado: contar contribuyentes, soldados, bautizos y fanegas. Durante los siglos XVIII y XIX esa contabilidad administrativa se cruzó con la astronomía, que había desarrollado el promedio como manera de combinar mediciones imperfectas de una misma cantidad, y el cruce produjo una idea potente y peligrosa: tratar la variación entre personas o entre años como si fuera error alrededor de un valor verdadero. Cuando se miden diez veces la posición de una estrella, la media estima algo que existe. Cuando se promedian diez cosechas, la media no estima ninguna cosecha.

Esa distinción importa en historia. La variación que un astrónomo quiere eliminar es, con frecuencia, exactamente lo que un historiador quiere explicar. La crisis de subsistencias es la cola de la distribución. Un resumen que la suaviza puede ser excelente para comparar el nivel de vida de dos siglos y pésimo para estudiar la protesta.

En la segunda mitad del siglo XX, John Tukey defendió que mirar los datos es una actividad científica con técnicas propias y la llamó análisis exploratorio (Tukey, 1977). Su programa puede resumirse en tres consejos: graficar antes de calcular, preferir resúmenes que no se derrumben ante unos pocos valores raros y examinar siempre lo que queda después de quitar el patrón principal. Por los mismos años, Francis Anscombe publicó cuatro conjuntos de once puntos que comparten media, varianza, correlación y recta de regresión, y que al graficarse resultan ser cuatro situaciones por completo diferentes: una nube lineal, una curva, una recta con un punto aberrante y una columna vertical con un punto aislado (Anscombe, 1973). El cuarteto de Anscombe sigue siendo el argumento más breve contra entregar una tabla de resúmenes sin figura.

La historia cuantitativa incorporó estas herramientas con provecho desigual. Los manuales escritos para historiadores, como el de Feinstein y Thomas (Feinstein y Thomas, 2002), insisten en un punto que los manuales generales tratan de paso: en datos históricos, la pregunta por la procedencia del número es parte de la descripción. Esta clase sigue ese criterio.

### La pregunta sustantiva: qué hay que describir para hablar de motines

Antes de elegir estadísticos conviene saber para qué teoría se describe, porque teorías distintas piden descripciones distintas. Hay al menos tres lecturas de la relación entre pan y protesta.

La primera es **mecánica**: cuando el alimento básico se encarece, baja el consumo real de los hogares que compran pan, sube el hambre y sube la probabilidad de disturbio. Pide describir el precio en relación con el ingreso de quienes compran, es decir, algo parecido a un salario real (la construcción se estudia en [C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)).

La segunda es la de la **economía moral**. E. P. Thompson sostuvo que los motines ingleses del siglo XVIII no eran reflejos del estómago sino acciones disciplinadas que apelaban a normas compartidas sobre precios justos, acaparamiento y obligaciones de las autoridades (Thompson, 1971). En esta lectura importa menos el nivel del precio que su *desviación respecto de lo considerado legítimo*, y por tanto interesa describir saltos, comparaciones con años recientes y hechos visibles como la salida de grano de la comarca.

La tercera es la de la **oportunidad y la organización**. George Rudé mostró que las multitudes preindustriales tenían composición, repertorio y geografía identificables (Rudé, 1964), y John Bohstedt argumentó que la frecuencia de los motines ingleses dependió de condiciones políticas que hacían razonable amotinarse, porque con cierta probabilidad las autoridades cedían (Bohstedt, 2010). Aquí hay que describir, además de precios, dónde había mercado, guarnición, jueces y precedentes.

Las tres lecturas producen tres primeras tablas diferentes. Un informe que solo trae la media del precio nominal ya ha tomado partido por una versión pobre de la primera.

### Centro y dispersión: qué pregunta contesta cada número

Sea $x_1,\dots,x_n$ una serie. La media

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
$$

contesta: si repartiéramos el total en partes iguales entre las observaciones, ¿cuánto tocaría a cada una? Es el resumen adecuado cuando interesa el total, por ejemplo el gasto en grano de un pósito a lo largo de doce años. La mediana contesta: ¿cuál es el valor que separa la mitad baja de la mitad alta? Es el resumen adecuado cuando interesa la experiencia de un año corriente.

Cuando media y mediana se separan mucho, la distribución es asimétrica o contiene valores aislados, y esa separación es en sí misma información. Una regla práctica: informa ambas siempre; cuesta una línea. Piénsalo así: la media te dice cuánto habría si todo se repartiera parejo, y la mediana te dice cómo fue un año corriente.

Con la dispersión ocurre algo parecido: hay varias maneras de medirla y cada una responde otra pregunta. La desviación estándar

$$
s=\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2}
$$

eleva al cuadrado las distancias, de modo que un año que se aleja diez veces más que otro pesa cien veces más. Es útil cuando las grandes desviaciones importan desproporcionadamente y es engañosa cuando se la lee como «lo que suele variar». El rango intercuartílico describe la amplitud de la mitad central. La MAD describe la distancia típica al valor típico. Bajo una distribución normal, multiplicar la MAD por aproximadamente 1,4826 da una estimación de la desviación estándar, y la comparación entre ese número y $s$ es un diagnóstico barato: si $s$ es varias veces mayor, algún valor está dominando.

Hay un uso de la dispersión que aparece una y otra vez en cliodinámica: el **coeficiente de variación**, $s/\bar{x}$, para comparar la volatilidad de series con unidades o niveles distintos. Karl Gunnar Persson, en su estudio de los mercados europeos de grano, usa la variabilidad de los precios y la convergencia entre plazas para preguntarse por la integración de los mercados y por la eficacia de la regulación (Persson, 1999). La lección para nosotros es que la dispersión puede ser la variable de interés y no un acompañante del promedio. Pero el coeficiente de variación hereda la fragilidad de $s$ y de $\bar{x}$, y solo tiene sentido para magnitudes positivas con un cero no arbitrario.

### Escalas: niveles, logaritmos y años base

Un aumento de 10 reales significa cosas distintas si la fanega costaba 10 (se duplicó) o si costaba 100 (subió una décima). Cuando la pregunta es sobre cambios proporcionales, el logaritmo es la escala natural: la diferencia $\ln p_t - \ln p_{t-1}$ (el logaritmo natural del precio de un año menos el del anterior) aproxima la tasa de variación para cambios pequeños y es simétrica para duplicaciones y reducciones a la mitad. Muchas series de precios, además, se vuelven aproximadamente simétricas en logaritmos.

La media de los logaritmos, devuelta a la escala original con la exponencial, es la **media geométrica**. Para precios que se multiplican y dividen por factores, la media geométrica describe mejor el centro que la aritmética. Conviene declararla por su nombre, porque siempre es menor o igual que la media aritmética, y la diferencia puede ser grande.

Tres advertencias acompañan a cualquier serie de precios larga, y ninguna la encontrarás en la tabla de datos. La primera es la **unidad de cuenta**: una serie en moneda nominal mezcla escasez de grano con cambios en el contenido metálico de la moneda o con inflación general. La segunda es la **unidad física**: la fanega no midió lo mismo en todas partes ni en todas las épocas, y un cambio de padrón de medida produce un salto espurio. La tercera es el **año base** de cualquier índice: elegir como base un año de carestía hace que todo el resto parezca barato. Ninguna de las tres se detecta con estadística; se detectan leyendo la documentación de la fuente.

### Conteos: el motín como variable

El precio es una magnitud continua. El motín es un evento, y los eventos se cuentan. Contar introduce problemas propios.

El primero es la **definición**. ¿Tres días de disturbios en la misma plaza son uno o tres? ¿Una amenaza escrita que logró que el alcalde fijara el precio es un motín? Un protocolo de codificación ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)) debe responder antes de contar, y el informe descriptivo debe reproducir la regla en una nota de tabla.

El segundo es la **abundancia de ceros**. En una villa cualquiera, la mayoría de los años no tiene ningún motín registrado. La media de motines por año puede ser 0,3, un número que no corresponde a ningún año posible. Es preferible describir con dos cantidades: la proporción de años con al menos un motín y la distribución del número de motines en los años que tuvieron alguno.

El tercero es el **denominador**. Si la comarca A registró 30 motines y la B registró 10, nada se sigue hasta saber que A agrupa quince villas observadas durante cien años (1.500 años-villa, tasa de 2 por cien años-villa) y B agrupa dos villas observadas durante cincuenta (100 años-villa, tasa de 10 por cien años-villa). El orden se invierte al dividir.

El cuarto es la **doble naturaleza del cero**. Un año sin motín registrado puede ser un año sin motín o un año sin registro. Si el libro del cabildo se perdió entre 1741 y 1746, esos seis años no son seis ceros: son seis faltantes, y deben salir del numerador *y del denominador*. [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) desarrolla el problema; aquí basta con la regla de que todo informe descriptivo incluya cuántas unidades-año están observadas y cuántas no.

### Agregar y desagregar

El último peligro es el más contraintuitivo. Supón, con números ficticios, que comparamos la frecuencia de motines en años caros y baratos en dos tipos de villa.

| Tipo de villa | Años baratos con motín | Años caros con motín |
|---|---|---|
| Con guarnición | 2 de 80 (2,5 %) | 1 de 20 (5 %) |
| Sin guarnición | 6 de 20 (30 %) | 32 de 80 (40 %) |
| **Total** | **8 de 100 (8 %)** | **33 de 100 (33 %)** |

Dentro de cada tipo de villa, los años caros tienen más motines, pero la diferencia es de 2,5 puntos en unas y de 10 puntos en otras. En el agregado, la diferencia es de 25 puntos, mayor que en cualquiera de los dos grupos. La razón es que los años caros se concentran en las villas sin guarnición, que se amotinan más en cualquier año. El agregado mezcla el efecto del precio con la composición.

Con otra distribución de años entre tipos de villa, el agregado podría mostrar que los años caros tienen *menos* motines, aunque dentro de cada tipo tengan más. No hay una regla mecánica que diga si la cifra «verdadera» es la agregada o la desagregada: depende de si la tercera variable es causa común, consecuencia o algo ajeno, una pregunta causal que retomaremos en [C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md) y [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md). Lo que la descripción debe hacer es mostrar ambas tablas cuando difieren.

Existe también el error inverso. William Robinson mostró que correlaciones calculadas entre agregados territoriales pueden diferir radicalmente, incluso en signo, de las correlaciones entre individuos (Robinson, 1950). Que las provincias con pan caro tengan más motines no establece que se amotinaran quienes pagaban el pan caro.

### Qué debe contener la página descriptiva

Todo lo anterior cabe en un flujo de trabajo corto. Síguelo en orden, porque cada paso puede obligarte a volver al anterior.

```mermaid
flowchart TD
    A["Pregunta: ¿precio y motines?"] --> B["Definir qué es una fila"]
    B --> C["Contar años observados y años faltantes"]
    C --> D["Dibujar cada serie en el tiempo"]
    D --> E{"¿Hay valores aislados o asimetría?"}
    E -->|Sí| F["Informar mediana, IQR y MAD junto a media y desviación"]
    E -->|No| G["Informar media y desviación junto a la mediana"]
    F --> H["Calcular tasas con denominador de exposición"]
    G --> H
    H --> I["Separar por la variable de composición más obvia"]
    I --> J{"¿Cambia la comparación?"}
    J -->|Sí| K["Mostrar ambas tablas"]
    J -->|No| L["Mostrar el agregado y decir que se comprobó"]
    K --> M["Nota de alcance: lo que no se puede afirmar"]
    L --> M
```

La página resultante tiene cinco elementos: una frase que define la unidad y el período; el número de unidades-tiempo observadas y faltantes; una figura temporal de cada variable principal; una tabla con centro, dispersión y tasas; y una nota de alcance. Si falta alguno, el lector no puede auditar el trabajo.

William Cleveland mostró, a partir de estudios sobre percepción gráfica, que no todas las codificaciones visuales se leen con la misma precisión: la posición sobre una escala común se juzga mejor que la longitud, y ambas mucho mejor que el área o el color (Cleveland, 1985). Para nuestra página eso se traduce en preferencias sencillas: series de precios como líneas sobre un eje compartido, motines como marcas sobre el mismo eje temporal, y nada de mapas de burbujas para comparar cantidades que caben en una tabla.

## 🧮 Ejemplo trabajado

![Precios del trigo en doce años ficticios de Trigales, con media 22,67 y mediana 20; tres de los cuatro motines ocurren el año 12.](../../assets/diagramas/clases/C019-ejemplo.svg)

Volvamos a Trigales. Los doce precios **ficticios**, en reales por fanega, y los motines **ficticios** registrados cada año son:

| Año | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Precio | 18 | 19 | 17 | 20 | 21 | 19 | 22 | 18 | 20 | 23 | 21 | 54 |
| Motines | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |

**Paso 1. Ordenar y localizar el centro.** Los precios ordenados son

$$
17,\,18,\,18,\,19,\,19,\,20,\,20,\,21,\,21,\,22,\,23,\,54.
$$

Con doce valores, la mediana es el promedio del sexto y el séptimo: $(20+20)/2=20$. La suma es 272, de modo que la media es $272/12\approx 22{,}67$. La media supera a once de los doce valores menos uno: solo el 23 y el 54 quedan por encima de ella. Esa es la primera señal de que no describe un año típico.

**Paso 2. Medir la dispersión de tres maneras.** La desviación estándar muestral es aproximadamente 10,02 reales. Los cuartiles, con interpolación inclusiva, son 18,75 y 21,25, así que el rango intercuartílico es 2,5 reales. Para la MAD calculamos las distancias a la mediana (3, 2, 2, 1, 1, 0, 0, 1, 1, 2, 3, 34), las ordenamos (0, 0, 1, 1, 1, 1, 2, 2, 2, 3, 3, 34) y tomamos su mediana: 1,5 reales. Escalada por 1,4826, la MAD sugiere una dispersión de unos 2,2 reales, contra los 10,0 de $s$. La razón entre ambas, superior a cuatro, diagnostica dominación por valores extremos.

**Paso 3. Hacer explícita la influencia del año 12.** Repetimos el cálculo sin ese año, no para reemplazar el análisis sino para reportar la sensibilidad:

| Estadístico | Doce años | Sin el año 12 |
|---|---|---|
| Media | 22,67 | 19,82 |
| Mediana | 20,0 | 20,0 |
| Desviación estándar | 10,02 | 1,83 |
| Rango intercuartílico | 2,50 | 2,50 |

La mediana no se mueve, el rango intercuartílico tampoco, la media cae casi tres reales y la desviación estándar se reduce a menos de la quinta parte. Este cuadro de cuatro filas vale más que cualquiera de los dos párrafos del caso de apertura.

**Paso 4. Describir los motines.** Hay 4 motines en 12 años-villa: una tasa de 33,3 por cien años-villa. Pero solo 2 de los 12 años tuvieron algún motín (16,7 %), y 3 de los 4 motines ocurrieron en el año 12. «Un motín cada tres años» sería una paráfrasis aritméticamente defendible y sustantivamente falsa.

**Paso 5. Comparar con cautela.** Si llamamos «caro» a todo año cuyo precio supera en un 25 % la mediana (es decir, mayor que 25 reales), hay un solo año caro, con 3 motines, y once años no caros, con 1 motín en total. La tentación es escribir que la tasa de motines es 33 veces mayor en años caros. Esa razón descansa sobre **un año**. La frase honesta es: «El único año de carestía del período concentró tres de los cuatro motines registrados».

**Paso 6. Escribir la nota de alcance.** «Doce años de una villa. Precio de San Juan, en reales nominales por fanega local. Motines según libro del cabildo, sin lagunas declaradas. La serie no permite estimar una relación entre precios y motines: contiene un solo episodio de carestía. Sí permite afirmar que ese episodio coincidió con la mayor parte de la protesta registrada». Compara esta nota con el párrafo que escribiste en el caso de apertura.

## 💻 Práctica en código

El programa genera un siglo sintético para Trigales, con una regla conocida: la probabilidad de motín es baja en años corrientes y salta cuando el precio supera en un 40 % la mediana de los cinco años anteriores, una versión de juguete de la economía moral. Además borra el registro de motines durante una década. Luego produce la página descriptiva y muestra qué ocurre si la década perdida se cuenta como ceros.

```python
import math
import random
import statistics as st

rng = random.Random(19)
precios, motines = [], []
for t in range(100):
    base = 18 + 0.06 * t
    p = base * math.exp(rng.gauss(0, 0.10))
    if rng.random() < 0.10:                 # mala cosecha
        p *= rng.uniform(1.5, 2.4)
    precios.append(p)
    previos = precios[-6:-1]
    salto = bool(previos) and p > 1.4 * st.median(previos)
    motines.append(int(rng.random() < (0.55 if salto else 0.06)))

perdidos = set(range(40, 50))               # libro extraviado
obs = [None if t in perdidos else m for t, m in enumerate(motines)]

def resumen(nombre, x):
    q1, q2, q3 = st.quantiles(x, n=4, method="inclusive")
    mad = st.median(abs(v - q2) for v in x)
    print(f"{nombre:<12} n={len(x):3d}  media={st.mean(x):6.2f}  "
          f"mediana={q2:6.2f}  s={st.stdev(x):6.2f}  "
          f"IQR={q3 - q1:5.2f}  1.48*MAD={1.4826 * mad:5.2f}")

resumen("precio", precios)
resumen("log precio", [math.log(p) for p in precios])
print(f"media geometrica: {st.geometric_mean(precios):6.2f}")

vistos = [m for m in obs if m is not None]
print(f"\naños-villa observados: {len(vistos)}  faltantes: {len(perdidos)}")
print(f"tasa correcta (faltantes fuera):    {100 * st.mean(vistos):5.1f} por 100 años-villa")
ceros = [0 if m is None else m for m in obs]
print(f"tasa incorrecta (faltantes = cero): {100 * st.mean(ceros):5.1f} por 100 años-villa")

caros, resto = [], []
for t in range(5, 100):
    if obs[t] is None:
        continue
    salto = precios[t] > 1.4 * st.median(precios[t - 5:t])
    (caros if salto else resto).append(obs[t])
for nombre, g in (("salto de precio", caros), ("resto", resto)):
    tasa = 100 * st.mean(g) if g else float("nan")
    print(f"{nombre:<16} {sum(g):2d} motines en {len(g):2d} años  ({tasa:5.1f} %)")
```

Lee la salida en cuatro pasos. Primero compara la fila del precio con la del logaritmo: en niveles, la desviación estándar es bastante mayor que la MAD escalada y la media supera a la mediana, el perfil típico de una serie con malas cosechas; en logaritmos la discrepancia se atenúa. Segundo, observa que la media geométrica queda por debajo de la aritmética. Tercero, compara las dos tasas de motines: contar la década perdida como diez años pacíficos reduce la tasa sin que haya cambiado nada en el mundo sintético. Cuarto, mira la última tabla: la diferencia entre años con salto y años sin salto es grande, pero fíjate en cuántos años sostienen la primera fila.

Tres extensiones. Cambia la semilla diez veces y anota el rango de valores que toma la tasa en años con salto: es tu primer encuentro con la incertidumbre muestral, que se formaliza en [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md). Sustituye la definición de año caro por «precio mayor que la mediana de todo el siglo» y observa cómo la tendencia creciente del precio contamina la clasificación. Y mueve la década perdida a un tramo con muchas malas cosechas: comprueba que la tasa «correcta» también se sesga cuando el faltante no es ajeno al fenómeno.

## ⚖️ Qué sostiene la evidencia y qué no

De lo que podemos estar más seguros es de la parte matemática, porque se demuestra y no depende de ningún archivo. La media es sensible a los valores extremos y la mediana mucho menos; resúmenes idénticos pueden corresponder a distribuciones por completo distintas; y una comparación agregada puede invertirse al desagregar. De ahí sale una regla de práctica igual de firme: una tasa sin denominador de exposición y sin el recuento de faltantes no es comparable entre lugares ni entre épocas.

En el plano histórico la confianza baja un escalón. En muchas sociedades europeas preindustriales los episodios de protesta por alimentos se concentraron en años de carestía, y la historiografía lo documenta ampliamente; Rudé, Thompson y Bohstedt son buenos puntos de entrada. Pero esa evidencia es sobre todo descriptiva y de casos: muestra que ambas cosas coinciden, y no cuánto aumenta la probabilidad de motín ni por qué camino.

Ese «por qué camino» es justamente lo que se discute, y la descripción sola no lo zanja. ¿Importa el nivel del precio, su salto respecto de los años recientes, la salida visible de grano de la comarca o la conducta de las autoridades? En los años críticos todas esas cosas se mueven juntas, así que ninguna tabla separa la lectura mecánica de la economía moral.

Hay además cosas que estos datos no permiten decir. Un año sin motín registrado no fue por fuerza un año tranquilo, porque el registro de la protesta dependía de quién tenía interés en anotarla: un cabildo recién reprendido por un desorden tiene incentivos muy distintos de uno que quiere pedir tropas. Y una tabla en que los años caros tienen más motines no establece causa alguna. Es compatible con que la guerra encarezca el grano y además cause desórdenes, con que el miedo al motín provoque acaparamiento y suba el precio, o con que los cronistas anoten el precio sobre todo en años conflictivos. Describir bien es condición necesaria para distinguir esas historias, y no basta para hacerlo.

## 🌎 Desde Chile y América Latina

La historia de precios latinoamericana es un excelente laboratorio para esta clase, porque obliga a enfrentar juntos todos los problemas de unidad. El volumen coordinado por Lyman Johnson y Enrique Tandeter sobre precios en la América Latina del siglo XVIII (Johnson y Tandeter, 1990) reúne series construidas a partir de cuentas de conventos, hospitales, haciendas y administraciones. Cada tipo de fuente observa un precio distinto: lo que pagaba un comprador institucional con contrato no es lo que pagaba una familia en la plaza. Antes de calcular una mediana hay que decidir de quién es ese precio.

Para México, Enrique Florescano reconstruyó precios del maíz y los puso en relación con las crisis agrícolas del siglo XVIII (Florescano, 1969). Su material muestra bien por qué la media de un siglo dice poco: la estructura interesante está en la recurrencia de picos, en su estacionalidad y en lo que ocurría con el abasto urbano cuando se producían. También recuerda que en buena parte de América el grano políticamente sensible no fue el trigo. Trasladar la pregunta del bloque exige preguntar primero cuál era el alimento básico de la población que podía amotinarse.

Para Chile hay dos advertencias adicionales. La primera es de composición: en el siglo XVIII y buena parte del XIX el trigo fue a la vez alimento interno y bien de exportación, de modo que un precio alto podía significar mala cosecha o buena demanda externa, dos situaciones con consecuencias opuestas para productores y peones. Gabriel Salazar estudia esa sociedad cerealera desde el lado de labradores y peones (Salazar, 1985), y su lectura es un antídoto contra describir «la economía» con la serie que interesaba al exportador. La segunda advertencia es de cobertura: las compilaciones estadísticas de largo plazo disponibles para el país, como la de Díaz, Lüders y Wagner (Díaz, Lüders y Wagner, 2016), son herramientas valiosas, y cada serie larga empalma fuentes distintas. Los años de empalme deben marcarse en la figura, porque un quiebre en esos puntos puede ser del archivo y no de la historia.

De ahí sale una regla para cualquier descripción con material latinoamericano: la tabla debe tener una columna de **fuente y tipo de precio** y la figura debe tener marcados los **cambios de fuente, de unidad y de moneda**. Cuesta poco y evita explicar con lucha de clases lo que fue un cambio de contador.

## 🛠️ Taller y ejercicios

**Taller: la página única.** Ejecuta el programa de la práctica con una semilla que elijas tú y, mientras armas la página, no mires la regla que generó los datos. Produce una página con: definición de unidad y período; unidades-año observadas y faltantes; una figura del precio con los años de motín marcados (puede ser a mano o con caracteres); una tabla de centro y dispersión; tasas con denominador; una desagregación por mitades del siglo; y una nota de alcance con tres cosas que no se pueden afirmar. Cuando la termines, léela como lector hostil: escribe la conclusión más exagerada que tu propia página permita sin mentir literalmente. Si te sale con facilidad, falta una línea en tu nota de alcance. Si lo haces con otras personas, intercambien las páginas y que cada una intente esa conclusión exagerada con la ajena.

**Ejercicio 1 (básico).** Una villa ficticia registra los siguientes precios en siete años: 12, 14, 13, 15, 14, 13, 45. Calcula media, mediana y MAD. ¿Cuál de los tres cambiaría si el último valor fuese 450 en lugar de 45?

<details>
<summary>Solución</summary>

Ordenados: 12, 13, 13, 14, 14, 15, 45. La mediana es 14. La suma es 126 y la media es 18. Las distancias a la mediana son 2, 1, 1, 0, 0, 1, 31; ordenadas: 0, 0, 1, 1, 1, 2, 31, de modo que la MAD es 1. Si el último valor fuese 450, la media pasaría a $531/7\approx 75{,}9$ y la mediana y la MAD no cambiarían. Seis de los siete años están por debajo de la media original: informar solo 18 sería describir un año que nadie vivió.

</details>

**Ejercicio 2 (básico-intermedio).** La comarca A tiene 8 villas observadas durante 60 años, con 24 motines. La comarca B tiene 3 villas observadas durante 100 años, pero a una de ellas le faltan 40 años de registro, y registra 26 motines. Calcula ambas tasas por cien años-villa.

<details>
<summary>Solución</summary>

A tiene $8\times 60=480$ años-villa y una tasa de $24/480\times 100=5{,}0$. B tiene $3\times 100-40=260$ años-villa observados y una tasa de $26/260\times 100=10{,}0$. Si se hubiese usado 300 como denominador, la tasa de B habría sido 8,7: los años sin registro se habrían contado como pacíficos. La comparación correcta dice que B duplica a A, condicional a que la definición de motín y la propensión a registrarlo sean iguales en ambas.

</details>

**Ejercicio 3 (intermedio).** Con la tabla de villas con y sin guarnición del desarrollo, calcula qué diferencia agregada entre años caros y baratos se observaría si cada tipo de villa conservara sus tasas pero los años caros fuesen el 50 % en ambos tipos (100 años en cada tipo).

<details>
<summary>Solución</summary>

Con guarnición: 50 años baratos al 2,5 % dan 1,25 motines esperados y 50 caros al 5 % dan 2,5. Sin guarnición: 50 baratos al 30 % dan 15 y 50 caros al 40 % dan 20. En total, los baratos tienen $16{,}25/100=16{,}25$ % y los caros $22{,}5/100=22{,}5$ %. La diferencia es de 6,25 puntos, el promedio de 2,5 y 10. Los 25 puntos de la tabla original se debían en su mayor parte a que los años caros estaban concentrados en las villas propensas. Esta operación de fijar la composición se llama estandarización.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo ficticio afirma: «El coeficiente de variación del precio del trigo cayó de 0,42 en 1700–1749 a 0,21 en 1750–1799, lo que demuestra la integración del mercado». Propón tres explicaciones alternativas compatibles con esa caída y, para cada una, la información descriptiva que pedirías.

<details>
<summary>Solución</summary>

Primera: la segunda mitad tuvo menos malas cosechas por razones climáticas; pediría la dispersión en plazas no conectadas con el mercado en cuestión, que debería caer también. Segunda: cambió la fuente (por ejemplo, de precios de plaza a precios de contrato institucional, más estables); pediría el tipo de fuente por año. Tercera: subió el nivel medio por inflación mientras la variación absoluta se mantuvo, con lo que el denominador creció; pediría la serie deflactada y la dispersión de los cambios logarítmicos. La integración predice algo más específico: que se reduzcan las diferencias de precio *entre* plazas, y eso no se ve en el coeficiente de variación de una sola serie.

</details>

**Ejercicio 5 (avanzado).** Construye a mano dos series de cinco valores enteros con la misma media y la misma mediana, pero tales que en una la probabilidad de superar los 30 reales sea cero y en la otra sea 20 %. Explica qué implica para la elección de resúmenes en un estudio con un mecanismo de umbral.

<details>
<summary>Solución</summary>

Una posibilidad: la serie 16, 18, 20, 27, 29 tiene media 22 y mediana 20; la serie 13, 14, 20, 20, 43 tiene media 22 y mediana 20. En la primera ningún valor supera 30; en la segunda lo hace uno de cinco. Si la teoría dice que se amotina la gente cuando el precio cruza 30, ni la media ni la mediana contienen la información relevante. El resumen adecuado es la frecuencia de excedencia del umbral, y el umbral debe fijarse antes de mirar en qué años hubo motines.

</details>

## ⚠️ Errores frecuentes

**Informar media y desviación estándar por reflejo.** Son los valores por defecto del software y de la costumbre. En series históricas con crisis, suelen describir mal tanto los años corrientes como las crisis. Grafica primero y elige después.

**Eliminar valores extremos porque estorban.** Un precio de 54 reales puede ser un error de transcripción o puede ser el año más importante del siglo, y desde la tabla no hay cómo saberlo. La decisión se toma volviendo a la fuente, se documenta y se acompaña del análisis con y sin el valor. En el estudio de la protesta, los extremos suelen ser el fenómeno.

**Contar los faltantes como ceros.** Es el error más barato de cometer, porque muchas hojas de cálculo lo hacen solas, y produce décadas pacíficas allí donde se perdió un libro.

**Comparar conteos brutos.** Las capitales tienen más motines porque tienen más gente, más años documentados y más funcionarios que escriben. Sin denominador de exposición, un mapa de protestas es un mapa de población y de archivos.

**Definir «año caro» después de ver los motines.** Si el umbral se ajusta hasta que los años de protesta queden del lado caro, la tabla resultante confirma la hipótesis por construcción. El umbral se fija antes, o se muestra la tabla para varios umbrales.

**Leer la tabla como explicación.** El paso de «coincidieron» a «causó» ocurre casi siempre en la redacción, con verbos como *provocar*, *desatar* o *responder*. Revisa los verbos de tu nota descriptiva.

## ✅ Autoevaluación y rúbrica

Antes de pasar a C020, comprueba que podrías explicarle esto a alguien que no ha visto la clase. Escribe tus respuestas con tus palabras:

1. ¿Qué pregunta contesta la media que no contesta la mediana, y en qué situación histórica preferirías la primera?
2. ¿Por qué la razón entre la desviación estándar y la MAD escalada sirve como diagnóstico?
3. Da un ejemplo propio de conteo de eventos históricos y propón su denominador de exposición.
4. ¿Cómo puede ser la diferencia agregada entre dos grupos mayor que la diferencia dentro de cada subgrupo?
5. ¿Qué tres decisiones de unidad hay que documentar en una serie larga de precios?
6. Reescribe el párrafo que redactaste sobre Trigales en el caso de apertura. ¿Qué cambió?

La página única del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Unidad y cobertura | 20 % | No se sabe qué es una fila | Unidad, período y faltantes declarados | Marca además cambios de fuente o de medida |
| Centro y dispersión | 25 % | Solo media y desviación | Estadísticos clásicos y robustos | Muestra sensibilidad a los valores influyentes |
| Tasas | 20 % | Conteos brutos | Denominador explícito | Faltantes excluidos de numerador y denominador, con justificación |
| Desagregación | 15 % | Solo el agregado | Una desagregación pertinente | Explica por qué esa variable y qué cambiaría con otra |
| Nota de alcance | 20 % | Verbos causales | Separa coincidencia de causa | Nombra una historia rival concreta compatible con la tabla |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Antes de calcular, ten claro qué representa cada fila de la tabla.
> - El promedio se deja arrastrar por los años extremos; la mediana (el valor del medio) resiste.
> - Un valor raro puede ser un error o el año más importante: se revisa la fuente antes de tocarlo.
> - Un dato que falta no es un cero.
> - Para comparar conteos hay que considerar cuánta gente y cuántos años hay detrás.
>
> **Si te quedas con una sola idea:** todo resumen muestra algo y esconde algo, así que mira los datos antes de resumirlos.
>
> 💡 **Tip:** Dibuja la serie antes de calcular nada.
>
> 💡 **Tip:** Cuando veas una cifra, pregúntate qué habría que haber decidido para poder escribirla.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley. — El texto fundador del análisis exploratorio. Leer los primeros capítulos con lápiz y una serie propia al lado.
- Anscombe, F. J. (1973). *Graphs in statistical analysis*. The American Statistician. — Artículo breve con el cuarteto. Reproduce los cuatro gráficos antes de leer la discusión.
- Huber, P. J. (1981). *Robust Statistics*. Wiley. — Tratamiento formal de la robustez y del punto de ruptura. Para consulta, con foco en la introducción.
- Cleveland, W. S. (1985). *The Elements of Graphing Data*. Wadsworth. — Criterios para construir figuras legibles. Leer preguntando qué codificación visual usa tu gráfico favorito.
- Simpson, E. H. (1951). *The interpretation of interaction in contingency tables*. Journal of the Royal Statistical Society, Series B. — Fuente clásica de la paradoja que lleva su nombre. Leer los ejemplos numéricos.
- Robinson, W. S. (1950). *Ecological correlations and the behavior of individuals*. American Sociological Review. — La advertencia sobre inferir conductas individuales desde agregados territoriales, directamente aplicable a mapas de protesta.
- Feinstein, C. H., Thomas, M. (2002). *Making History Count: A Primer in Quantitative Methods for Historians*. Cambridge University Press. — Manual para historiadores. Los capítulos descriptivos complementan esta clase con ejemplos de historia económica.
- Thompson, E. P. (1971). *The moral economy of the English crowd in the eighteenth century*. Past & Present. — Artículo central sobre motines de subsistencia. Leer preguntando qué variables habría que describir para contrastarlo.
- Rudé, G. (1964). *The Crowd in History: A Study of Popular Disturbances in France and England, 1730–1848*. Wiley. — Historia social de la multitud. Útil para ver qué cuenta un historiador antes de contar.
- Bohstedt, J. (2010). *The Politics of Provisions: Food Riots, Moral Economy, and Market Transition in England, c. 1550–1850*. Ashgate. — Estudio de largo plazo de los motines ingleses y de sus condiciones políticas.
- Persson, K. G. (1999). *Grain Markets in Europe, 1500–1900: Integration and Deregulation*. Cambridge University Press. — Ejemplo de uso de la dispersión de precios como variable de interés.
- Johnson, L. L., Tandeter, E. (1990). *Essays on the Price History of Eighteenth-Century Latin America*. University of New Mexico Press. — Series y discusión de fuentes. Leer preguntando de quién es cada precio.
- Florescano, E. (1969). *Precios del maíz y crisis agrícolas en México (1708-1810)*. El Colegio de México. — Clásico latinoamericano sobre precios de un alimento básico y crisis.
- Salazar, G. (1985). *Labradores, peones y proletarios*. Ediciones Sur. — Historia social del Chile cerealero del siglo XIX, para pensar qué significaba un precio alto según la posición de cada quien.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones UC. — Compilación de series largas. Antes de usar una serie, leer su nota de fuentes y localizar los empalmes.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C076 · Procesos estocásticos y cadenas de Markov](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C020 · Correlación y covarianza →](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
