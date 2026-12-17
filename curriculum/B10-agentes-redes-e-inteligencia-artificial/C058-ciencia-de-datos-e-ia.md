<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C057 · Teoría de juegos y cooperación](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C059 · Procesamiento de textos y evidencia →](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C058 · Ciencia de datos e IA

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — los principios de evaluación predictiva (separación de muestras, líneas base, control de fuga) están establecidos; que un modelo predictivo aporte conocimiento histórico es una cuestión distinta y caso por caso.

![Una línea de tiempo con la fecha de la predicción marcada: lo que se sabía antes puede entrar al modelo y lo que se supo después es fuga, aunque figure en la misma tabla](../../assets/diagramas/clases/C058.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo reaccionar cuando alguien te dice que su modelo predice rebeliones con 94 % de acierto. Ese número puede ser cierto y no significar nada. La clase te muestra las trampas más comunes y qué pedir antes de creer una predicción hecha con datos históricos.
>
> **Piénsalo así.** Si en tu ciudad casi nunca nieva, puedes anunciar todos los días «mañana no nieva» y acertar casi siempre. Serías un pronosticador con estupendas cifras y completamente inútil el único día que importaba.
>
> **Al terminar vas a poder** decidir si aceptas, matizas o rechazas una afirmación predictiva, reconocer cuándo al modelo se le coló la respuesta y distinguir predecir de explicar.
<!-- /intro -->

## 🏛️ Caso de apertura

Las inscripciones griegas en piedra llegan a menudo rotas, sin lugar seguro de procedencia y con dataciones que abarcan siglos. Un equipo formado por especialistas en aprendizaje automático y epigrafistas entrenó una red neuronal profunda, llamada Ithaca, sobre decenas de miles de inscripciones digitalizadas para tres tareas: proponer restauraciones de texto perdido, atribuir la inscripción a una región y estimar su fecha (Assael et al., 2022).

El diseño de la evaluación es lo que hace útil el caso para una clase. Para medir restauración se ocultan caracteres de inscripciones cuyo texto se conoce y se compara la propuesta con el original. Para medir datación se compara la estimación con los intervalos asignados por especialistas, sobre inscripciones que el modelo no vio durante el entrenamiento. Y se compara el desempeño de historiadores trabajando solos, del modelo solo y de historiadores asistidos por el modelo. Los autores reportan que la combinación de especialista y modelo supera con claridad a cada uno por separado en la tarea de restauración.

Ahora hagamos el ejercicio de auditoría, sin ánimo de demolición. ¿Qué es la «verdad» contra la que se evalúa la fecha? Es la datación asignada por la epigrafía moderna, que a veces se apoyó en rasgos formales del propio texto. El modelo puede estar aprendiendo a reproducir los criterios de los editores, lo cual es útil y es distinto de recuperar la fecha real. ¿Qué pasa con inscripciones casi idénticas, fórmulas repetidas en decretos o epitafios? Si una queda en entrenamiento y su gemela en prueba, parte del acierto es memoria. ¿Qué pasa con regiones poco representadas en el corpus digitalizado? Un promedio alto puede esconder un desempeño pobre justo donde se necesita ayuda.

Estas tres preguntas (qué es la etiqueta, qué se filtró y para quién funciona) recorren toda la clase. En el laboratorio de sociedad artificial del bloque tienen una ventaja pedagógica: allí conocemos la verdad porque la generamos nosotros. Podemos fabricar un pasado sintético, meterle una fuga a propósito y medir cuánto engaña.

## 🎯 Propósito

Ithaca es un caso amable: el equipo ocultó texto que conocía, comparó contra especialistas y contó qué hizo. La mayoría de las cifras de acierto que vas a encontrar llegan sin esa cortesía. Alguien te dirá que su modelo predice con 94 % de exactitud dónde hubo rebeliones coloniales, y ese número puede ser verdadero y no valer nada. Si solo hubo rebelión en el 6 % de las provincias-año, responder siempre «no» acierta lo mismo. Si entre las variables está el gasto militar de ese año, el modelo pudo leer la respuesta. Ninguna de las dos cosas se nota en la cifra.

Por eso aquí vas a aprender a **recibir una afirmación predictiva y decidir si la aceptas, la matizas o la rechazas**. El instrumental es corto y bastante artesanal: ponerte en los zapatos de quien habría tenido que predecir en esa fecha, partir los datos de modo que la prueba sea honesta, comparar contra una regla tonta, elegir métricas que no premien la rareza del evento y mirar para quién funciona el modelo y para quién no.

Detrás hay una distinción que te va a acompañar el resto del programa: predecir y explicar son cosas distintas (Shmueli, 2010). Un modelo puede anticipar bien y no decirte nada sobre por qué la gente se rebeló, y una buena explicación puede predecir mal. La cliodinámica necesita las dos, a condición de no cobrar una con el recibo de la otra.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formular** una tarea predictiva histórica especificando unidad, horizonte, fecha de corte e información disponible.
2. **Detectar** al menos cuatro formas de fuga de información en un flujo de procesamiento.
3. **Implementar** en Python estándar una evaluación con separación temporal y línea base.
4. **Calcular** e interpretar matriz de confusión, precisión, exhaustividad y puntaje de Brier con clases desbalanceadas.
5. **Distinguir** objetivos explicativos y predictivos, y evaluar la importancia de variables sin leerla como efecto causal.
6. **Redactar** una ficha de datos y una ficha de modelo breves para un proyecto histórico.
7. **Argumentar** cuándo un modelo simple e interpretable es preferible a uno flexible.

**Prerrequisitos:** regresión lineal y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)) y valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)). La aplicación especializada a conflicto armado se desarrolla en [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md) y el uso de modelos de lenguaje en [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md).

## 🧩 Conceptos clave

**Generalización.** Es qué tan bien funciona el modelo con casos que nunca vio y que vienen de la situación que de verdad te interesa. Se mide con la métrica que declaraste, sobre un conjunto de prueba que apartaste antes de tomar cualquier decisión de modelado y cuya separación imita el uso previsto (por ejemplo, entrenar con el pasado y probar con el futuro). El error calculado sobre los mismos datos con que se ajustó el modelo mide otra cosa, el ajuste, y puede ser cero en un modelo inútil, igual que un estudiante que memorizó las respuestas del ensayo.

**Fuga de información.** Es cuando, mientras construyes el modelo, se cuela algo que en el momento real de predecir no habrías sabido, y el modelo termina leyendo la respuesta. Basta con que exista una variable, una transformación o una decisión cuyo valor dependa del resultado o de datos posteriores a la fecha de corte. Usar la población censada en 1854 para predecir un evento de 1859 no es fuga si ese censo ya estaba hecho y publicado; usar una interpolación entre los censos de 1854 y 1865 sí lo es, porque esa cifra intermedia solo se pudo calcular después.

**Línea base.** Es el predictor más simple posible, contra el que debes poder ganar para que el modelo valga la pena. Se define antes de ajustar nada e incluye, como mínimo, la tasa histórica del evento (predecir siempre «lo que suele pasar») y, en series de tiempo, la persistencia (suponer que mañana será igual que hoy). Comparar un bosque aleatorio, un modelo que combina muchos árboles de decisión, contra una regresión deliberadamente mal hecha no establece el valor del bosque: lo que importa es la línea base honesta.

**Desbalance de clases.** Ocurre cuando una de las categorías del resultado es mucho más frecuente que la otra, como las rebeliones frente a los años tranquilos. Se reconoce cuando la prevalencia del evento (qué fracción de los casos lo contiene) es tan baja que un clasificador que siempre responde «no» obtiene una exactitud alta. En un corpus de cartas donde la mitad son comerciales y la mitad privadas no hay desbalance, y la exactitud sí es una métrica razonable.

**Calibración probabilística.** Es que lo que el modelo dice se cumpla en la misma proporción. Si entre todos los casos a los que asignó probabilidad cercana a 0,3 el evento ocurre más o menos el 30 % de las veces, el modelo está bien calibrado. Es distinto de ordenar bien: un modelo que clasifica perfectamente los casos de menor a mayor riesgo, pero asigna 0,9 a sucesos que ocurren una de cada diez veces, discrimina bien y aun así está mal calibrado, y quien use sus probabilidades al pie de la letra se equivocará.

**Importancia de una variable.** Responde cuánto empeora el modelo si le quitas esa variable. Se mide como el cambio en la métrica de prueba cuando se permuta (se baraja al azar) o se retira la variable, con todo lo demás fijo. Describe de qué se sirve el modelo, no qué causa el fenómeno: que la presencia de una guarnición sea la variable más importante para predecir motines no implica que instalar guarniciones los cause, porque pueden haberse instalado precisamente donde se los temía.

## 📖 Desarrollo

### Origen intelectual: dos culturas y dos preguntas

En 2001 el estadístico Leo Breiman describió su disciplina como dividida en dos culturas. Una parte de suponer un modelo estocástico para el proceso que generó los datos, estima sus parámetros e interpreta. La otra trata ese proceso como desconocido y busca algoritmos que predigan bien, juzgándolos por su error fuera de muestra (Breiman, 2001). Breiman argumentaba a favor de dar mucho más espacio a la segunda, con el reproche de que la primera obtenía conclusiones sobre el mundo a partir de modelos cuyo ajuste nadie había puesto seriamente a prueba. El artículo se publicó con réplicas de estadísticos eminentes que defendían la interpretabilidad y el razonamiento sobre el mecanismo, y leerlas juntas sigue siendo formativo.

Galit Shmueli precisó después la distinción en términos operativos. Modelar para explicar y modelar para predecir difieren en la elección de variables, en el tratamiento de la colinealidad (variables que se parecen tanto entre sí que no se puede separar su efecto), en la manera de seleccionar el modelo y en el criterio de éxito; un modelo con poder explicativo puede predecir mal y un modelo que predice bien puede usar como insumos síntomas sin ningún valor causal (Shmueli, 2010).

Para la historia cuantitativa la tensión es aguda. La cliodinámica quiere teorías de mecanismo, como la estructural-demográfica, y quiere someterlas a prueba. La predicción fuera de muestra es una de las pocas pruebas severas disponibles. Pero un éxito predictivo obtenido con quinientas variables y un algoritmo opaco no confirma ninguna teoría en particular. La posición de trabajo de este programa es usar modelos flexibles para acotar cuánta regularidad hay en los datos, y modelos de mecanismo para proponer de dónde viene.

### Definir la tarea antes de tocar los datos

La mitad de los errores se cometen antes de escribir código. Una tarea predictiva histórica queda definida cuando se han contestado cinco preguntas.

¿Cuál es la **unidad**? Provincia-año, parroquia-década, polidad-siglo. La elección fija la prevalencia del evento y la dependencia entre observaciones.

¿Cuál es el **resultado** y quién lo determinó? «Hubo motín» significa que alguien lo registró y que alguien lo codificó. La definición debe incluir ambos pasos.

¿Cuál es la **fecha de corte**? Para cada predicción debe existir un momento $t$ tal que todos los insumos fueran conocibles en $t$ y el resultado ocurriera después.

¿Cuál es el **horizonte**? Predecir a un año y predecir a veinte son problemas distintos, con líneas base distintas.

¿Qué **información estaba disponible**? Esta pregunta incluye los rezagos de publicación y, en historia, algo más sutil: muchas series que hoy usamos son reconstrucciones modernas que emplearon información de todo el periodo. Un índice de precios encadenado por un historiador en 1990 puede incorporar, a través de sus métodos de empalme, datos posteriores a la fecha que se pretende predecir.

### Separar: entrenamiento, validación y prueba con tiempo de por medio

El esquema básico divide los datos en tres. Con el conjunto de entrenamiento se ajustan parámetros. Con el de validación se eligen el algoritmo, los hiperparámetros (las perillas que el modelo no aprende solo, como la profundidad de un árbol) y el umbral. El de prueba se usa una vez, al final, para estimar el desempeño. El texto de referencia para el detalle técnico de estos procedimientos es el de Hastie, Tibshirani y Friedman (Hastie, Tibshirani y Friedman, 2009).

En datos históricos, la partición aleatoria de filas suele ser incorrecta. Las observaciones vecinas en el tiempo y en el espacio se parecen, de modo que repartirlas al azar coloca casi duplicados a ambos lados. La regla por defecto es separar por tiempo: entrenar con el pasado y probar con el futuro. Cuando la pregunta es de transferencia geográfica, se separa por región: entrenar sin un valle y probar en él.

El diagrama muestra el flujo con los puntos habituales de fuga.

```mermaid
flowchart TD
    A[Tarea: unidad, resultado, corte, horizonte] --> B[Separar por tiempo o por región]
    B --> C[Entrenamiento]
    B --> D[Validación]
    B --> E[Prueba sellada]
    C --> F[Imputar, escalar y seleccionar variables solo aquí]
    F --> G[Ajustar modelos y línea base]
    G --> D
    D --> H[Elegir modelo y umbral]
    H --> E
    E --> I[Informe único: métricas, subgrupos, calibración]
    X1[Fuga: variable posterior al corte] -.-> C
    X2[Fuga: imputación con todos los datos] -.-> F
    X3[Fuga: umbral elegido mirando la prueba] -.-> H
    X4[Fuga: casi duplicados a ambos lados] -.-> B
```

Sayash Kapoor y Arvind Narayanan documentaron que errores de este tipo afectan a cientos de artículos en al menos diecisiete campos que aplican aprendizaje automático, propusieron una taxonomía de formas de fuga y mostraron, con un caso de predicción de guerras civiles, que al corregirla la ventaja de modelos complejos sobre regresiones simples podía desaparecer (Kapoor y Narayanan, 2023). Conviene subrayar la dirección del sesgo: la fuga casi siempre favorece al modelo, y por eso rara vez la descubre quien desea que el modelo funcione.

### Medir: métricas que no premian lo fácil

Con un evento raro, la exactitud es una mala métrica. La herramienta básica es la matriz de confusión, con verdaderos positivos (VP), falsos positivos (FP), falsos negativos (FN) y verdaderos negativos (VN). De ella salen

$$
\text{precisión}=\frac{VP}{VP+FP},\qquad \text{exhaustividad}=\frac{VP}{VP+FN}.
$$

La precisión responde qué fracción de las alarmas era verdadera. La exhaustividad responde qué fracción de los eventos fue avisada. Ambas dependen del umbral de decisión, y por eso suele reportarse la curva completa. Para clases muy desbalanceadas, la curva de precisión contra exhaustividad es más informativa que la curva ROC, que enfrenta aciertos y falsas alarmas sobre todos los casos y puede lucir excelente mientras la mayoría de las alarmas es falsa (Saito y Rehmsmeier, 2015).

Cuando el modelo emite probabilidades, conviene añadir el puntaje de Brier, que es el error cuadrático medio entre la probabilidad $p_i$ y el resultado $y_i\in\{0,1\}$:

$$
B=\frac1n\sum_{i=1}^n (p_i-y_i)^2.
$$

Menor es mejor, y el valor de referencia es el que obtiene quien predice siempre la tasa histórica. Un modelo cuyo Brier no mejora ese valor no ha aportado información probabilística, por sofisticado que sea.

Por último, ninguna métrica agregada reemplaza el desglose. El desempeño por región, por periodo y por densidad documental suele contar la historia verdadera. Un clasificador de motines que funciona en provincias con prensa y falla en las demás ha aprendido, entre otras cosas, dónde había periodistas.

### Modelos simples, modelos flexibles y el techo de lo predecible

Ante una tarea definida y bien separada queda elegir el modelo. La recomendación es escalar: tasa histórica, persistencia, regresión logística con pocas variables motivadas por teoría y, solo después, árboles o redes. Cada escalón debe justificar su complejidad con mejora fuera de muestra.

La recomendación se apoya en un resultado que conviene tener presente. En el *Fragile Families Challenge*, 160 equipos intentaron predecir seis desenlaces vitales de adolescentes estadounidenses a partir de miles de variables recogidas desde su nacimiento, con evaluación sobre datos reservados. Las mejores predicciones fueron apenas moderadamente superiores a las de un modelo simple con unas pocas variables elegidas por especialistas, y bastante imprecisas en términos absolutos (Salganik et al., 2020). Hay desenlaces sociales con un techo de predictibilidad bajo para la información disponible, y ninguna potencia algorítmica lo perfora.

La posición rival tiene también su versión fuerte. En tareas con estructura rica en los insumos, como texto, imágenes o la epigrafía del caso de apertura, los modelos flexibles logran cosas que ningún modelo de cinco variables intenta siquiera. La pregunta útil es, entonces, dónde está la información: en unas pocas magnitudes agregadas o en patrones de alta dimensión.

### Documentar y gobernar: fichas, sesgos y frontera

Un modelo sin documentación es inauditable, y un conjunto de datos sin documentación es peligroso. Dos formatos se han extendido. Las *datasheets for datasets* piden describir por qué se creó el conjunto, cómo se recolectó, qué contiene, qué falta, qué transformaciones sufrió y para qué no debería usarse (Gebru et al., 2021). Las *model cards* piden describir el uso previsto del modelo, sus datos de evaluación, su desempeño desagregado y sus limitaciones conocidas (Mitchell et al., 2019). Para un proyecto histórico, ambas fichas caben en dos páginas y deberían añadir una sección propia: quién produjo originalmente las fuentes y con qué poder sobre las personas registradas.

Ese último punto conecta con la gobernanza. Cuando los datos conciernen a pueblos indígenas, los principios CARE (beneficio colectivo, autoridad para controlar, responsabilidad y ética) complementan la orientación de apertura con la exigencia de que las comunidades tengan voz sobre usos y accesos (Carroll et al., 2020). Entrenar un clasificador sobre registros de misiones o de reducciones es un uso, y puede no ser un uso autorizado aunque los documentos sean consultables.

La frontera actual está en los modelos preentrenados de gran tamaño. Complican la separación entre entrenamiento y prueba de una manera nueva: es posible que el modelo haya visto, durante su preentrenamiento, el texto de la prueba o la historiografía que contiene la respuesta. Predecir «sin mirar» si hubo una revolución en 1848 con un sistema que leyó miles de libros sobre 1848 carece de sentido. Este problema de contaminación se retoma en [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md).

## 🧮 Ejemplo trabajado

![Matriz de mil departamentos ficticios: el clasificador de motines acierta menos que no hacer nada (91 % contra 95 %) y aun así es útil, porque sus alarmas tienen seis veces el riesgo medio](../../assets/diagramas/clases/C058-ejemplo.svg)

Un equipo quiere evaluar un clasificador que señala departamentos-año con riesgo de motín de subsistencia en una república **ficticia**. El conjunto de prueba tiene 1.000 departamentos-año, de los cuales 50 tuvieron motín. Todas las cifras son sintéticas.

**Paso 1. La línea base constante.** Un programa que responde siempre «no habrá motín» acierta en 950 casos: exactitud de 95 %. Su exhaustividad es $0/50=0$ y su precisión no está definida, porque no emite alarmas. Fijamos esta cifra antes de mirar el modelo.

**Paso 2. El modelo del equipo.** Con el umbral elegido en validación, el clasificador emite 100 alarmas. De ellas, 30 corresponden a motines. La matriz es:

| | Hubo motín | No hubo motín | Total |
|---|---|---|---|
| Alarma | VP = 30 | FP = 70 | 100 |
| Sin alarma | FN = 20 | VN = 880 | 900 |
| Total | 50 | 950 | 1.000 |

**Paso 3. Calcular.** La exactitud es $(30+880)/1000=91\%$, *inferior* a la del programa que no hace nada. La precisión es $30/100=30\%$ y la exhaustividad $30/50=60\%$. La tasa de falsos positivos es $70/950\approx 7{,}4\%$.

**Paso 4. Leer contra la prevalencia.** Juzgar el modelo por su exactitud llevaría a descartarlo. Pero la prevalencia es 5 % y la precisión de sus alarmas es 30 %: un departamento señalado tiene seis veces el riesgo medio. Si el uso previsto es decidir a qué archivos departamentales enviar primero a un equipo de investigación, eso es valioso. Si el uso previsto fuera justificar el envío de tropas, siete de cada diez alarmas afectarían a lugares tranquilos, y la misma matriz sería un argumento en contra.

**Paso 5. Puntaje de Brier.** Supongamos, para simplificar, que el modelo asigna probabilidad 0,30 a los 100 casos con alarma y $20/900\approx 0{,}022$ a los 900 restantes, es decir, está perfectamente calibrado en ambos grupos. Su Brier es

$$
B=\frac{100\cdot 0{,}30\cdot 0{,}70+900\cdot 0{,}022\cdot 0{,}978}{1000}\approx\frac{21+19{,}4}{1000}\approx 0{,}0404.
$$

Quien predice siempre 0,05 obtiene $0{,}05\cdot 0{,}95=0{,}0475$. La mejora relativa es $1-0{,}0404/0{,}0475\approx 15\%$. Es una ganancia real y modesta.

**Paso 6. Desagregar.** Al separar por disponibilidad de prensa local, aparece esto: en departamentos con prensa hay 35 motines y el modelo detecta 27 (exhaustividad 77 %); en departamentos sin prensa hay 15 motines registrados y detecta 3 (20 %). El 60 % global era un promedio de dos modelos muy distintos.

**Paso 7. Buscar la fuga.** Se revisa la lista de variables y aparece «número de procesos criminales por desorden público en el año». Esos procesos se abren después de los motines y por causa de ellos. Se elimina la variable, se repite todo el flujo y la precisión baja, supongamos, de 30 % a 14 %. La mayor parte del desempeño era lectura de la respuesta.

**Paso 8. Redactar el resultado.** «Con información disponible antes de cada año, el clasificador concentra el riesgo de motín registrado en un factor cercano a tres sobre la tasa base en la prueba temporal. Su desempeño es muy inferior en departamentos sin prensa local y no debe usarse para comparar la conflictividad entre ambos grupos».

## 💻 Práctica en código

El programa fabrica un pasado sintético de 40 regiones durante 120 años. El riesgo de crisis depende débilmente de una variable de presión conocida de antemano. Hay además una variable contaminada: un índice de «gasto en orden público» que se registra al cierre del año y sube cuando hubo crisis. Se ajusta una regresión logística mínima por descenso de gradiente, con los años 0 a 89 para entrenar y 90 a 119 para probar, y se evalúan tres modelos: la tasa base, el modelo honesto y el modelo con fuga.

```python
import math, random

rng = random.Random(58)
filas = []
for region in range(40):
    presion = rng.gauss(0, 1)
    for anio in range(120):
        presion = 0.8 * presion + rng.gauss(0, 0.6)
        p = 1 / (1 + math.exp(-(-2.6 + 0.9 * presion)))
        y = 1 if rng.random() < p else 0
        gasto = 1.6 * y + rng.gauss(0, 0.8)      # se conoce DESPUES del resultado
        filas.append((anio, presion, gasto, y))

train = [f for f in filas if f[0] < 90]
test = [f for f in filas if f[0] >= 90]
assert max(f[0] for f in train) < min(f[0] for f in test), "fuga temporal en la particion"

def ajustar(cols, pasos=250, tasa=0.8):
    w = [0.0] * (len(cols) + 1)
    n = len(train)
    for _ in range(pasos):
        g = [0.0] * len(w)
        for f in train:
            x = [1.0] + [f[c] for c in cols]
            e = 1 / (1 + math.exp(-sum(a * b for a, b in zip(w, x)))) - f[3]
            for k, v in enumerate(x):
                g[k] += e * v
        w = [a - tasa * b / n for a, b in zip(w, g)]
    return lambda f: 1 / (1 + math.exp(-sum(a * b for a, b in zip(w, [1.0] + [f[c] for c in cols]))))

def evaluar(nombre, modelo):
    ps = [modelo(f) for f in test]
    ys = [f[3] for f in test]
    brier = sum((p - y) ** 2 for p, y in zip(ps, ys)) / len(ys)
    k = len(ys) // 10                      # alarmas: el 10 % de mayor riesgo
    orden = sorted(range(len(ys)), key=lambda i: -ps[i])[:k]
    vp = sum(ys[i] for i in orden)
    print(f"{nombre:12s} Brier {brier:6.4f}   precision@10% {100*vp/k:5.1f} %   "
          f"exhaustividad {100*vp/sum(ys):5.1f} %")

base = sum(f[3] for f in train) / len(train)
print(f"prevalencia en prueba: {100 * sum(f[3] for f in test) / len(test):.1f} %")
evaluar("tasa base", lambda f: base)
evaluar("honesto", ajustar([1]))
evaluar("con fuga", ajustar([1, 2]))
```

La primera línea de la salida da la prevalencia, que es la vara para todo lo demás. La fila de la tasa base ordena los casos de manera arbitraria, de modo que su precisión en el decil superior es esencialmente ruido alrededor de la prevalencia; su Brier es la referencia probabilística.

El modelo honesto mejora el Brier de manera visible y discreta, y sus alarmas tienen una precisión claramente superior a la prevalencia. Así luce un predictor real de un fenómeno ruidoso. El modelo con fuga obtiene un salto grande en las tres columnas. Nada en el código falla, ninguna advertencia aparece y la partición temporal es correcta: la fuga estaba en la *definición de una variable*. Ese es el punto del ejercicio. La aserción sobre la partición protege contra un tipo de error y es ciega frente a otro.

Para seguir trabajando, haz tres cambios por separado. Sustituye `gasto` por su valor del año anterior dentro de la misma región y comprueba que la ventaja se desploma. Reemplaza la partición temporal por una aleatoria y compara. Y reduce el coeficiente 0,9 de la presión a 0,2 para ver qué aspecto tiene un problema cuyo techo de predictibilidad es bajo.

## ⚖️ Qué sostiene la evidencia y qué no

Hay tres cosas de las que estamos bastante seguros, porque son resultados estándar que cualquiera puede reproducir con simulaciones como la de la práctica: evaluar sobre los mismos datos con que se ajustó el modelo sobrestima su desempeño, la fuga de información infla las métricas de manera sistemática, y la exactitud engaña cuando el evento es raro. En tareas específicas, además, los modelos de aprendizaje profundo han asistido de forma útil a especialistas que trabajan con grandes corpus históricos, como en la restauración y atribución de textos, siempre que se evalúen sobre material reservado.

Con más cautela puede decirse que, para muchos desenlaces sociales con datos en forma de tabla, la ventaja de los algoritmos complejos sobre modelos simples bien especificados es pequeña. Hay evidencia fuerte en algunos dominios, pero que valga para todos los problemas históricos no está establecido.

Lo que se discute es qué valor científico tiene el éxito predictivo para la teoría histórica. Para unos es la prueba más severa disponible y debería ser condición para publicar modelos de mecanismo. Para otros, los eventos que interesan son pocos, heterogéneos y reflexivos (la gente reacciona a las predicciones), de modo que la predicción es un criterio mal adaptado y conviene dar prioridad a la explicación contrafactual o a la comparación estructurada.

Lo que esa evidencia no permite concluir es que un modelo con buen desempeño haya descubierto causas, que la importancia de una variable mida su efecto, que un clasificador entrenado en un archivo sea neutral respecto de quienes produjeron el archivo, o que un desempeño obtenido en un siglo se traslade a otro. Y tampoco justifica el escepticismo contrario, el de pensar que porque existen fugas los métodos son inútiles: la fuga se audita, y esa auditoría se puede enseñar.

## 🌎 Desde Chile y América Latina

Chile dispone de material inusualmente bueno para ejercicios predictivos con historia: censos desde el siglo XIX, series estadísticas oficiales extensas, el acervo digitalizado de la Biblioteca Nacional y del Archivo Nacional, registros electorales y series hidrometeorológicas. Una tarea razonable para un proyecto de semestre sería predecir, a escala comuna-década, qué localidades mineras perdieron más de la mitad de su población en la década siguiente, usando solo información disponible al inicio de cada década. La línea base natural es la persistencia de la tendencia previa, y la prueba interesante es entrenar en el ciclo salitrero y evaluar en el ciclo del carbón.

Ese diseño tropieza pronto con problemas muy latinoamericanos. Los límites administrativos cambian, de modo que la «misma» comuna en dos censos puede no ser el mismo territorio, y las armonizaciones modernas pueden introducir información posterior. Los censos subregistraron de manera desigual a población indígena, rural e itinerante. Y la densidad documental está correlacionada con la presencia estatal, que a menudo es parte de lo que se quiere explicar. Un modelo que predice «conflicto» en la Araucanía a partir de fuentes militares del siglo XIX está modelando, en parte, la actividad del ejército.

Hay además una cuestión de uso. En una región donde los registros policiales de dictaduras existen, están parcialmente abiertos y contienen información sobre víctimas, construir clasificadores sobre ese material plantea riesgos de reidentificación y de reproducción de categorías represivas como «subversivo». La ficha de datos de un proyecto así debe decir qué no se va a modelar y por qué, y la revisión ética es parte del diseño.

## 🛠️ Taller y ejercicios

**Taller: la trampa para tu yo futuro.** Toma el programa de la práctica e introduce *una* fuga de información distinta de la que ya contiene y difícil de ver: imputación con la media de todo el periodo, selección de variables con los datos de prueba, umbral elegido mirando la prueba o duplicación de regiones a ambos lados. Guarda el script sin comentarios que la delaten, déjalo descansar unos días y audítalo como si fuera ajeno: encuéntrala, explica el mecanismo por escrito, corrígela y mide cuánto desempeño se va con ella. Termina con una ficha de modelo de una página para la versión corregida. El par de scripts (con fuga y corregido) se guarda en el laboratorio del bloque como prueba de regresión. Si lo haces con otras personas, intercambien los scripts y busquen la fuga ajena.

**Ejercicio 1 (básico).** En 500 casos hay 25 eventos. Un modelo emite 40 alarmas, de las cuales 15 son correctas. Calcula exactitud, precisión y exhaustividad, y la exactitud del clasificador constante.

<details>
<summary>Solución</summary>

VP = 15, FP = 25, FN = 10, VN = 450. Exactitud: $465/500=93\%$. Precisión: $15/40=37{,}5\%$. Exhaustividad: $15/25=60\%$. El clasificador que siempre dice «no» tiene exactitud $475/500=95\%$, superior a la del modelo, lo que ilustra por qué la exactitud no debe encabezar el informe.

</details>

**Ejercicio 2 (básico-intermedio).** Indica cuáles de estas variables introducen fuga al predecir en enero de 1891 si habrá guerra civil durante ese año: (a) precio del salitre en 1890; (b) número de decretos de estado de sitio de 1891; (c) población según el censo de 1885; (d) «grado de polarización parlamentaria» codificado por un historiador en 1970 para el bienio 1890-1891.

<details>
<summary>Solución</summary>

(a) No, si el dato estaba disponible en enero de 1891; conviene comprobar la fecha de publicación de la serie usada. (b) Sí, es posterior al corte y probablemente consecuencia del resultado. (c) No. (d) Sí: la codificación abarca el periodo del resultado y fue hecha por alguien que conocía el desenlace, lo que puede haber influido en el valor asignado.

</details>

**Ejercicio 3 (intermedio).** Dos modelos se evalúan sobre los mismos 200 casos con 20 eventos. El modelo A asigna 0,10 a todos. El modelo B asigna 0,40 a 50 casos que contienen 16 eventos y 0,05 a los 150 restantes, que contienen 4. Calcula el puntaje de Brier de cada uno.

<details>
<summary>Solución</summary>

Modelo A: $[20(0{,}9)^2+180(0{,}1)^2]/200=(16{,}2+1{,}8)/200=0{,}090$. Modelo B: en los 50 casos, $16(0{,}6)^2+34(0{,}4)^2=5{,}76+5{,}44=11{,}2$; en los 150, $4(0{,}95)^2+146(0{,}05)^2=3{,}61+0{,}365=3{,}975$. Total $15{,}175/200\approx 0{,}0759$. B mejora la referencia en alrededor de un 16 %.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo informa que la variable más importante para predecir colapsos dinásticos es «número de crónicas conservadas del reinado». Propón dos interpretaciones y un análisis que ayude a elegir.

<details>
<summary>Solución</summary>

Primera interpretación: los reinados convulsos generan más escritura, de modo que la variable es un síntoma, posiblemente posterior al resultado. Segunda: los reinados mejor documentados tienen más colapsos *detectados*, es decir, la variable mide la probabilidad de registro del resultado. Un análisis útil es restringir las crónicas a las redactadas antes de la fecha de corte y repetir. Otro es evaluar el modelo dentro de estratos de densidad documental similar: si el desempeño desaparece, lo aprendido era en gran medida el archivo.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, entre todas las predicciones constantes $c\in[0,1]$, la que minimiza el puntaje de Brier es la frecuencia observada del evento, y que el mínimo vale $\bar y(1-\bar y)$.

<details>
<summary>Solución</summary>

Con predicción constante, $B(c)=\frac1n\sum_i(c-y_i)^2$. Derivando, $B'(c)=\frac2n\sum_i(c-y_i)=2(c-\bar y)$, que se anula en $c=\bar y$; como $B''(c)=2>0$, es un mínimo. Sustituyendo y usando que $y_i^2=y_i$ para variables binarias,

$$
B(\bar y)=\frac1n\sum_i(\bar y^2-2\bar y y_i+y_i)=\bar y^2-2\bar y^2+\bar y=\bar y(1-\bar y).
$$

Por eso la tasa base es la referencia natural. Nótese que usar la tasa *del conjunto de prueba* como línea base es una ventaja que no se tendría en tiempo real; la base honesta es la tasa del entrenamiento.

</details>

## ⚠️ Errores frecuentes

**Partir al azar datos con tiempo.** Si mezclas años entre entrenamiento y prueba, el modelo puede interpolar el pasado (rellenar un hueco entre dos años que ya conoce) y tú llamarlo predicción. Si la pregunta es prospectiva, la partición también tiene que serlo.

**Preprocesar antes de separar.** Imputar valores faltantes, estandarizar o seleccionar variables con el conjunto completo filtra información de la prueba hacia el entrenamiento. Toda transformación que aprende algo de los datos debe ajustarse dentro del entrenamiento y aplicarse después a lo demás.

**Usar la prueba muchas veces.** Cada vez que cambias el modelo después de ver su resultado de prueba, ese conjunto se gasta un poco, porque tus decisiones ya lo incorporan. Conviene registrar cuántas evaluaciones se hicieron.

**Omitir la línea base.** Un 80 % de acierto no informa si no sabes cuánto acierta la regla tonta. La tasa histórica y la persistencia deben aparecer en la misma tabla que el modelo.

**Interpretar importancias como efectos.** Las medidas de importancia describen de qué se sirve el modelo para predecir. La pregunta de qué pasaría si se interviniera la variable requiere otro diseño ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)).

**Reportar solo el promedio.** Si el buen desempeño se concentra en los casos bien documentados, el promedio esconde justamente el hallazgo principal: el modelo funciona donde hay archivo.

## ✅ Autoevaluación y rúbrica

Mañana aparece en el diario que una inteligencia artificial «predice revoluciones con 95 % de acierto» y te piden un comentario. Prepáralo contestando por escrito, con la clase cerrada:

1. ¿Qué cinco elementos definen una tarea predictiva histórica?
2. ¿Por qué un clasificador con 91 % de exactitud puede ser mejor que otro con 95 %?
3. Da un ejemplo de fuga que ninguna partición temporal detectaría.
4. ¿Qué diferencia hay entre discriminar bien y estar bien calibrado?
5. ¿Qué muestra el *Fragile Families Challenge* sobre el techo de la predicción y qué no muestra sobre el pasado remoto?
6. Escribe tres campos que añadirías a una ficha de datos de registros parroquiales coloniales.

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Identificación de la fuga | 30 % | No la encuentra | La encuentra | La encuentra y predice la dirección y tamaño del sesgo antes de corregir |
| Corrección | 25 % | Rompe el flujo | Corrige y corre | Corrige y añade una prueba automática que la detectaría de nuevo |
| Línea base y métricas | 20 % | Solo exactitud | Tasa base, precisión y exhaustividad | Añade Brier y desglose por subgrupo |
| Ficha de modelo | 15 % | Genérica | Uso previsto y límites | Incluye usos desaconsejados con razones |
| Reproducibilidad | 10 % | Resultados cambian entre corridas | Semilla fija | Semilla, versiones y un solo comando de ejecución |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Cuando el evento es raro, un porcentaje alto de aciertos puede no valer nada.
> - Fuga de información es usar datos que no habrías tenido en el momento de predecir.
> - Todo modelo se compara primero con un rival tonto, como repetir lo de siempre.
> - Con datos de años, se entrena con el pasado y se prueba con lo que vino después.
> - Que una variable sirva para predecir no significa que sea la causa.
>
> **Si te quedas con una sola idea:** antes de admirar un porcentaje de acierto, pregunta cuánto habría acertado alguien que no sabe nada.
>
> 💡 **Tip:** Para cada variable, hazte la pregunta: ¿esto se sabía en la fecha en que se hacía el pronóstico?
>
> 💡 **Tip:** No te trabes con los nombres de los algoritmos. Lo central de la clase es cómo se arma la prueba.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Assael, Y., Sommerschield, T., Shillingford, B., et al. (2022). *Restoring and attributing ancient texts using deep neural networks*. Nature. — El caso de apertura. Leer primero el diseño de evaluación y preguntar qué se toma como verdad en cada tarea.
- Breiman, L. (2001). *Statistical modeling: The two cultures*. Statistical Science. — Manifiesto sobre modelado algorítmico. Leer junto con los comentarios publicados con él.
- Shmueli, G. (2010). *To explain or to predict?* Statistical Science. — Distinción operativa entre ambos objetivos. Leer con un artículo cliodinámico al lado y clasificar sus afirmaciones.
- Hastie, T., Tibshirani, R., Friedman, J. (2009). *The Elements of Statistical Learning*. Springer. — Referencia técnica. Consultar el capítulo sobre evaluación y selección de modelos, incluida la manera incorrecta de validar.
- Kapoor, S., Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. — Taxonomía de fugas y caso de guerras civiles. Leer la taxonomía antes del taller.
- Saito, T., Rehmsmeier, M. (2015). *The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets*. PLoS ONE. — Argumento sobre métricas con eventos raros. Leer los ejemplos gráficos.
- Salganik, M. J., Lundberg, I., Kindel, A. T., et al. (2020). *Measuring the predictability of life outcomes with a scientific mass collaboration*. Proceedings of the National Academy of Sciences. — Evidencia sobre techos de predictibilidad. Leer comparando los mejores modelos con la línea base simple.
- Gebru, T., Morgenstern, J., Vecchione, B., et al. (2021). *Datasheets for datasets*. Communications of the ACM. — Formato de documentación de datos. Usar sus preguntas como plantilla.
- Mitchell, M., Wu, S., Zaldivar, A., et al. (2019). *Model cards for model reporting*. Proceedings of the Conference on Fairness, Accountability, and Transparency. — Formato de documentación de modelos. Leer la sección sobre evaluación desagregada.
- Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). *The CARE Principles for Indigenous Data Governance*. Data Science Journal. — Marco de gobernanza para datos sobre pueblos indígenas. Leer preguntando quién autoriza el uso en tu proyecto.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C057 · Teoría de juegos y cooperación](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C059 · Procesamiento de textos y evidencia →](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
