<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C068 · Diseño y construcción del dataset](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C070 · Escenarios, incertidumbre y comunicación →](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
<!-- /nav -->

# C069 · Proyecto comparativo y modelos rivales

> **Bloque:** [B12 · Investigación y proyecto integrador](README.md) · **Nivel:** Aplicado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la comparación de modelos fuera de muestra contra rivales y líneas de base es práctica establecida; qué autoriza a concluir sobre mecanismos históricos es una cuestión distinta y más difícil.

![Cuatro preguntas de seminario que desmontan un modelo con 91 % de aciertos](../../assets/diagramas/clases/C069.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo saber si tu explicación es mejor que otras. Un modelo presentado solo siempre parece bueno, porque no compite con nadie. Acá aprendes a ponerle rivales: uno muy simple, que no sabe casi nada, y otro que defienda en serio una idea distinta, todos evaluados con la misma vara.
>
> **Piénsalo así.** Alguien te dice que tiene un método infalible para elegir la fila más rápida del banco. Antes de creerle, compáralo con ponerse en la más corta. Si no le gana a eso, el método no aporta nada, por sofisticado que suene.
>
> **Al terminar vas a poder** elegir una comparación humilde y un rival serio, fijar de antemano cómo vas a medir y leer el resultado sin exagerarlo.
<!-- /intro -->

## 🏛️ Caso de apertura

Valentina, una estudiante **ficticia** que sigue el proyecto conductor, llega al seminario con una buena noticia. Entrenó un modelo que predice golpes de Estado a partir de caídas fiscales, inflación, años desde el último golpe y gasto militar. En sus datos, el modelo clasifica correctamente el **91 % de los países-año**.

Le hacen cuatro preguntas, en orden.

La primera: ¿qué porcentaje de los países-año no tuvo golpe? Responde que el 92 %. Entonces **una regla que diga «nunca habrá golpe» acierta el 92 %**, un punto más que su modelo. La exactitud no era la métrica.

La segunda: ¿cómo dividió los datos en entrenamiento y prueba? Al azar, por filas. Eso significa que para predecir Perú en 1931 el modelo pudo aprender de Perú en 1930 y en 1932. **El futuro estaba en el entrenamiento.** Se rehace con una partición temporal y el desempeño cae.

La tercera: ¿cómo se construyó «inflación»? Con el promedio del año calendario completo. Pero un golpe de marzo puede disparar la inflación de abril a diciembre. **Una variable predictora contenía información posterior al evento.** Se rehace con la inflación del año anterior y el desempeño vuelve a caer.

La cuarta: ¿le gana a un modelo que use solo «años desde el último golpe»? Lo calcula. **No.** Los países que tuvieron un golpe hace poco tienen más probabilidad de tener otro, y esa persistencia explica casi todo lo que el modelo completo sabía hacer. Las caídas fiscales añaden, en la prueba, una mejora indistinguible de cero.

Valentina sale deprimida del seminario y no debería. Entró con un resultado falso y salió con uno verdadero e interesante: en estos datos, conocer el fisco no mejora la predicción de golpes respecto de conocer el historial de golpes. Eso es publicable, contradice una intuición extendida y sugiere preguntas mejores. Sayash Kapoor y Arvind Narayanan han documentado que errores del tipo de la segunda y la tercera pregunta, agrupados bajo el nombre de fuga de información, afectan a cientos de artículos en numerosos campos que usan aprendizaje automático, y analizan en detalle un conjunto de estudios de predicción de guerras civiles cuyas ventajas sobre modelos simples desaparecían al corregirlos (Kapoor y Narayanan, 2023).

## 🎯 Propósito

Fíjate en que a Valentina nadie le discutió la teoría ni le pidió un algoritmo mejor. Le preguntaron contra qué estaba ganando. Esa es la pregunta de toda esta clase, porque «mi explicación es buena» es una frase incompleta: solo se puede ser mejor que algo, y un modelo presentado solo, con sus coeficientes y sus asteriscos, gana siempre por incomparecencia.

Ya tienes el protocolo y el dataset, así que te toca organizar la competencia antes de saber quién la gana. Vas a elegir contendientes (una línea de base humilde, tu hipótesis y al menos un rival en su mejor versión), fijar la métrica, partir los datos de modo que ningún modelo vea el examen, revisar por dónde se te pudo colar información del futuro y ponerle un intervalo a la diferencia entre modelos. Parte del oficio es saber qué no contesta el torneo: un modelo puede predecir mejor y explicar peor, o identificar bien una causa y predecir poco.

Te conviene entrar a la clase habiendo aceptado de antemano que puede ganar la línea de base. Si necesitas que gane tu modelo, encontrarás un rezago, un corte o una exclusión que lo haga ganar. En este bloque un resultado nulo, bien obtenido y bien documentado, aprueba con la nota máxima. Lo que se evalúa es la frase de conclusión que escribas al final: tendría que poder firmarla alguien que apostaba por el rival.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Construir** un conjunto de contendientes con línea de base, hipótesis principal y rival sustantivo.
2. **Distinguir** los objetivos de explicar y de predecir y elegir la evaluación acorde.
3. **Diseñar** particiones temporales y por unidad que respeten la estructura de un panel histórico.
4. **Calcular** el puntaje de Brier y el puntaje de habilidad respecto de la tasa base.
5. **Estimar** la incertidumbre de la diferencia de desempeño entre dos modelos.
6. **Detectar** fugas de información de tiempo, de unidad y de construcción de variables.
7. **Redactar** una conclusión comparativa que separe desempeño predictivo, apoyo al mecanismo y alcance.

**Prerrequisitos:** protocolo ([C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md)), dataset ([C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md)), regresión ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)), calibración e identificabilidad ([C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md)). Son muy afines el aprendizaje automático para conflicto ([C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md)) y el problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)).

## 🧩 Conceptos clave

**Línea de base.** Es el modelo más humilde que puedas construir, y sirve para saber cuánto se logra sin tu idea. Puede usar solo la tasa histórica del evento, o la persistencia (lo que pasó el año pasado), o una tendencia; lo esencial es que se evalúe con los mismos datos y la misma métrica que tu modelo. No es una línea de base un modelo rival mal armado a propósito para que pierda: eso es un espantapájaros, y vencerlo no enseña nada.

**Rival sustantivo.** Es una explicación alternativa del fenómeno, programada con el mismo cuidado que la tuya. El criterio para saber si lo es: alguien que defienda esa explicación firmaría tu versión de ella sin sentir que la caricaturizaste. Agregar «controles» a tu regresión principal no equivale a enfrentarla con un rival, porque los controles viven dentro de tu explicación y el rival propone otra.

**Puntaje propio.** Es una forma de calificar pronósticos que dan probabilidades, diseñada para que a la larga convenga decir la probabilidad que de verdad crees. El caso clásico es el puntaje de Brier (Brier, 1950): para cada caso se toma la diferencia entre la probabilidad anunciada $p_i$ y lo que ocurrió $y_i$ (1 si el evento ocurrió, 0 si no), se eleva al cuadrado y se promedia,

$$\mathrm{BS}=\frac{1}{n}\sum_i(p_i-y_i)^2,$$

de modo que menos es mejor. Se contrapone a la exactitud con corte en 0,5, que se puede inflar deformando las probabilidades y que no sirve con eventos raros, como vimos con el modelo de Valentina.

**Validación temporal.** Es evaluar un modelo como si estuvieras en el pasado: para predecir el año $t$ solo puedes ajustar con datos hasta $t-1$, y esa regla alcanza también al preprocesamiento. Es lo contrario de la validación cruzada con particiones aleatorias de filas, que mezcla pasado y futuro y deja que el modelo «aprenda» de años posteriores al que intenta predecir.

**Fuga de información.** Ocurre cuando al ajustar el modelo o construir sus predictores entra algo que no habrías sabido en el momento de predecir, o algo que viene del conjunto de prueba. Se reconoce buscando un camino que lleve desde el valor del resultado en la prueba hasta alguna cantidad usada para producir su predicción. Ojo con no confundirla con información legítima solo porque predice mucho: el tipo de régimen vigente el 31 de diciembre anterior es perfectamente usable para predecir el año siguiente.

## 📖 Desarrollo

### Explicar y predecir no son lo mismo

Galit Shmueli ordenó con claridad una distinción que atraviesa toda esta clase (Shmueli, 2010). Un modelo **explicativo** busca estimar sin sesgo el efecto de una causa que se postula; su calidad depende de que el diseño permita aislar esa causa (lo que se llama identificación) y de que no haya confusores relevantes, es decir, terceras variables que muevan a la vez causa y efecto. Un modelo **predictivo** busca minimizar el error en casos que no ha visto; puede usar variables sin interpretación causal, aceptar algo de sesgo a cambio de menor varianza y predecir muy bien apoyándose en una correlación espuria, mientras esa correlación se mantenga estable.

De ahí salen dos errores simétricos. El primero es concluir que una variable es causa porque mejora la predicción: «años desde el último golpe» predice y no explica casi nada por sí sola. El segundo es concluir que una causa no existe porque no mejora la predicción: un efecto real, moderado, sobre un evento raro puede añadir muy poco al desempeño fuera de muestra.

¿Para qué, entonces, evaluar predictivamente una hipótesis histórica? Porque es una prueba de estrés contra la flexibilidad analítica que viste en C067. Una relación que solo existe dentro de la muestra en que se descubrió es sospechosa, y la predicción fuera de muestra es la manera más barata de averiguarlo. Ward, Greenhill y Bakke mostraron para modelos influyentes de guerra civil que variables con alta significación estadística aportaban muy poco a la capacidad de predecir, y argumentaron por incorporar esa evaluación de manera rutinaria (Ward et al., 2010).

### Elegir los contendientes

Un torneo que enseñe algo tiene, como mínimo, cuatro participantes. **M0, la tasa base**: la frecuencia histórica del evento, igual para todas las unidades. **M1, la persistencia**: probabilidad condicionada a la historia reciente del propio resultado. **M2, la hipótesis principal**: M1 más la exposición postulada. **M3, el rival sustantivo**: M1 más la variable de la explicación alternativa, por ejemplo los términos de intercambio si el rival es la causa común.

La estructura anidada tiene una ventaja: la pregunta interesante deja de ser si M2 predice bien, cosa que hará en la medida en que M1 lo haga, y pasa a ser **si M2 mejora sobre M1 y cómo se compara esa mejora con la de M3**. John Platt llamó inferencia fuerte a la práctica de diseñar contrastes cuyo resultado excluya alguna de las hipótesis en competencia (Platt, 1964), y la recomendación de Chamberlin de trabajar con hipótesis múltiples, vista en [C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md), encuentra aquí su forma operativa.

### Fijar la métrica

Para eventos binarios raros, informa al menos tres cosas: el puntaje de Brier con su puntaje de habilidad respecto de M0 y de M1; una tabla de calibración, que compare probabilidades anunciadas con frecuencias observadas por tramos; y el número de eventos en el conjunto de prueba, porque todo lo demás se apoya en él. Para resultados continuos, el error absoluto medio contra persistencia y tendencia cumple el mismo papel; Spyros Makridakis, Evangelos Spiliotis y Vassilios Assimakopoulos mostraron en series de pronóstico que métodos estadísticos simples pueden igualar o superar a métodos de aprendizaje automático mucho más complejos, lo que debería disuadir de omitir la línea de base (Makridakis et al., 2018).

La métrica se fija en el protocolo. Con cinco métricas disponibles y la libertad de elegir después, se reabre el jardín de senderos de [C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md).

### Partir los datos

Un panel histórico tiene dos estructuras de dependencia: en el tiempo, dentro de cada unidad, y entre unidades, en el mismo tiempo. Cada una pide su partición.

La **partición temporal con origen móvil** contesta: ¿habría servido este modelo para anticipar lo que vino después? Se ajusta hasta 1920 y se predice 1921-1930; se ajusta hasta 1930 y se predice 1931-1940; y así. La **partición por unidad** contesta: ¿vale esta relación en un país que no participó en el ajuste? Se deja fuera un país por vez. Son preguntas distintas, y un modelo puede aprobar una y reprobar la otra. Trevor Hastie, Robert Tibshirani y Jerome Friedman dan el tratamiento general de la validación cruzada y de sus usos incorrectos, incluido el de seleccionar variables con todos los datos antes de partir (Hastie et al., 2009).

```mermaid
flowchart TD
    A["Protocolo: métrica y contendientes fijados"] --> B[Partición temporal con origen móvil]
    B --> C["Para cada origen: ajustar solo con el pasado"]
    C --> D["Predecir el bloque siguiente con M0, M1, M2, M3"]
    D --> E{"¿Alguna cantidad usó información posterior?"}
    E -->|Sí| F["Fuga: corregir y repetir"]
    F --> C
    E -->|No| G[Acumular predicciones fuera de muestra]
    G --> H[Puntajes y calibración]
    H --> I["Intervalo para la diferencia M2 menos M1"]
    I --> J{"¿El intervalo excluye una mejora relevante?"}
    J -->|Sí| K[Informar resultado nulo acotado]
    J -->|"No, y excluye cero"| L[Informar mejora y contrastar mecanismo]
    J -->|"No, e incluye cero"| M[Informar no concluyente]
```

### Inventario de fugas

Antes de creer un buen resultado, recorre esta lista:

- **Fuga temporal directa**: filas futuras en el entrenamiento.
- **Fuga por agregación**: un predictor calculado sobre un intervalo que incluye el evento, como la inflación anual de Valentina.
- **Fuga por preprocesamiento**: estandarizar, imputar o seleccionar variables usando toda la muestra.
- **Fuga por codificación**: una variable asignada por alguien que conocía el desenlace; la ceguera parcial de [C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) existe por esto.
- **Fuga por revisión de la fuente**: una serie publicada décadas después y corregida con información posterior. En historia es a veces inevitable; se declara.
- **Fuga por selección del modelo**: probar veinte especificaciones contra el conjunto de prueba e informar la mejor. El conjunto de prueba se usa una vez.

### La incertidumbre de la diferencia

Que M2 obtenga un Brier de 0,071 y M1 uno de 0,074 no significa que M2 sea mejor. Hay que poner un intervalo a la diferencia. Como las observaciones de un panel no son independientes (un año se parece al siguiente), sortear filas sueltas con reposición da intervalos demasiado estrechos; una solución sencilla es remuestrear **bloques**: países enteros o tramos de años. Para pronósticos de series, Francis Diebold y Roberto Mariano propusieron una prueba clásica de igualdad de capacidad predictiva que opera sobre la serie de diferencias de pérdida y admite correlación serial (Diebold y Mariano, 1995).

Con pocos eventos, el intervalo será ancho. Es información. Antes de correr, conviene haber fijado en el protocolo **qué mejora sería relevante**, por ejemplo una habilidad de 5 % sobre persistencia, para poder distinguir entre «no hay mejora relevante» y «no tengo datos para saberlo».

### Selección de modelos con criterios de información

Cuando no hay datos suficientes para reservar un conjunto de prueba, la alternativa habitual son criterios que penalizan la complejidad, como el de Akaike, y el enfoque multimodelo que asigna pesos relativos a los candidatos. Kenneth Burnham y David Anderson son la referencia estándar (Burnham y Anderson, 2002). Dos advertencias: los criterios comparan los modelos que se les entregan y no dicen si alguno es adecuado; y aplicarlos sobre decenas de especificaciones generadas sin hipótesis devuelve el problema de la búsqueda libre.

### Comparar casos, además de modelos

La comparación cliodinámica tiene una segunda dimensión, anterior a la estadística: qué sociedades se ponen lado a lado y para qué. Adam Przeworski y Henry Teune distinguieron entre comparar sistemas muy similares, para aislar lo que difiere, y comparar sistemas muy distintos, para ver qué relación sobrevive a la diferencia (Przeworski y Teune, 1970). Theda Skocpol y Margaret Somers distinguieron, a su vez, entre usos de la historia comparada para demostrar una teoría en paralelo, para contrastar contextos y para el análisis macrocausal (Skocpol y Somers, 1980).

Para tu proyecto, la decisión es concreta. Si incluyes solo repúblicas exportadoras de minerales, controlas mucho y concluyes sobre poco. Si incluyes toda la región, ganas alcance y la misma variable puede significar cosas distintas en cada país. Declara cuál de las dos lógicas sigues y usa la partición por unidad para mostrar si el resultado depende de un solo caso.

### Cómo se escribe el resultado

La sección de resultados de un estudio comparativo cabe en cuatro frases. Una sobre **desempeño**: «Fuera de muestra, M2 mejora a M1 en X % de habilidad, con intervalo entre A y B». Una sobre **rivales**: «El rival M3 obtiene Y %». Una sobre **mecanismo**: «La predicción auxiliar preespecificada se observa o no se observa». Y una sobre **alcance**: «El resultado se refiere a tales países, tales años y tal definición del evento, con N episodios». Todo lo demás es apéndice.

## 🧮 Ejemplo trabajado

![Probabilidades anunciadas por tres modelos en diez años de prueba, con los dos años de golpe destacados](../../assets/diagramas/clases/C069-ejemplo.svg)

Hagamos a mano un torneo mínimo con datos **ficticios**: un solo país, diez años reservados para la prueba, en los que hubo golpe en dos, los años 4 y 7. Tres modelos, ajustados con datos anteriores, anuncian estas probabilidades:

- **M0** (tasa base): 0,10 todos los años.
- **M1** (persistencia): 0,10, salvo 0,30 en los dos años siguientes a un golpe.
- **M2** (persistencia más fisco): como M1, salvo 0,40 en los años siguientes a una caída fiscal. Hubo caídas antes de los años 4 y 9.

**Paso 1. Escribir las predicciones.**

| Año | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Golpe $y$ | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| M0 | 0,1 | 0,1 | 0,1 | 0,1 | 0,1 | 0,1 | 0,1 | 0,1 | 0,1 | 0,1 |
| M1 | 0,1 | 0,1 | 0,1 | 0,1 | 0,3 | 0,3 | 0,1 | 0,3 | 0,3 | 0,1 |
| M2 | 0,1 | 0,1 | 0,1 | 0,4 | 0,3 | 0,3 | 0,1 | 0,3 | 0,4 | 0,1 |

**Paso 2. Brier de M0.** En los dos años con golpe el error cuadrático es $0{,}81$ y en los ocho restantes es $0{,}01$: $\mathrm{BS}_0=(1{,}62+0{,}08)/10=0{,}170$.

**Paso 3. Brier de M1.** Años con golpe: ambos con 0,1, error $0{,}81$ cada uno. Años sin golpe: cuatro con 0,3 (error 0,09) y cuatro con 0,1 (error 0,01). $\mathrm{BS}_1=(1{,}62+0{,}36+0{,}04)/10=0{,}202$.

**Paso 4. Brier de M2.** Año 4: $(0{,}4-1)^2=0{,}36$. Año 7: $0{,}81$. Sin golpe: tres años con 0,3 (0,27 en total), un año con 0,4 (0,16) y cuatro con 0,1 (0,04). $\mathrm{BS}_2=(1{,}17+0{,}47)/10=0{,}164$.

**Paso 5. Habilidad.** Respecto de M0, M1 tiene $1-0{,}202/0{,}170\approx -0{,}19$: **la persistencia es peor que no saber nada** en esta década, porque los dos golpes no vinieron seguidos. M2 tiene $1-0{,}164/0{,}170\approx +0{,}035$. Respecto de M1, M2 mejora en $1-0{,}164/0{,}202\approx 19\%$.

**Paso 6. La tentación.** La frase disponible es: «incorporar información fiscal mejora la predicción de golpes en un 19 %». Es aritméticamente correcta.

**Paso 7. Mirar de dónde viene.** M1 y M2 difieren solo en dos años, el 4 y el 9. En el 4, M2 subió la probabilidad y hubo golpe: ganó $0{,}81-0{,}36=0{,}45$. En el 9, la subió y no hubo: perdió $0{,}16-0{,}09=0{,}07$. **Toda la ventaja es un acierto en un año.** Si el golpe del año 4 se hubiese codificado en el 3, la diferencia se invertiría.

**Paso 8. Ponerle escala a la incertidumbre.** Las diferencias de pérdida año por año son cero en ocho años, $+0{,}45$ en uno y $-0{,}07$ en otro, con media $0{,}038$. Al remuestrear diez años con reposición, la probabilidad de que el año 4 no aparezca en la muestra es $0{,}9^{10}\approx 0{,}35$, y en esas muestras M2 no puede ganar. Un intervalo razonable para la mejora incluye holgadamente el cero.

**Paso 9. Escribir la conclusión.** «En una década de prueba con dos golpes, añadir caídas fiscales al modelo de persistencia redujo el Brier de 0,202 a 0,164, diferencia atribuible a un único episodio. La evidencia no permite distinguir entre una mejora relevante y ninguna. Se requieren más unidades; con la tasa observada, un panel de ocho países aportaría del orden de dieciséis episodios por década.»

## 💻 Práctica en código

El programa organiza un torneo con validación temporal sobre un panel **sintético** en el que existe persistencia verdadera y **ningún efecto fiscal**. Incluye, junto a los modelos honestos, uno con fuga: su predictor fiscal fue construido con información del propio año del evento. Solo biblioteca estándar.

```python
import random

def panel(rng, paises=12, anios=80):
    filas = []
    for p in range(paises):
        ult = 99
        for t in range(anios):
            prob = 0.22 if ult <= 2 else 0.06
            y = int(rng.random() < prob)
            fisco = int(rng.random() < 0.12)
            fuga = int(rng.random() < (0.55 if y else 0.10))
            filas.append(dict(p=p, t=t, y=y, rec=int(ult <= 2), fisco=fisco, fuga=fuga))
            ult = 1 if y else ult + 1
    return filas

def ajustar(train, variables):
    celdas = {}
    for f in train:
        k = tuple(f[v] for v in variables)
        c = celdas.setdefault(k, [1, 12])          # suavizado hacia 1/12
        c[0] += f["y"]; c[1] += 1
    base = (sum(f["y"] for f in train) + 1) / (len(train) + 12)
    return lambda f: (lambda c: c[0] / c[1] if c else base)(
        celdas.get(tuple(f[v] for v in variables)))

modelos = {"M0 tasa base": (), "M1 persistencia": ("rec",),
           "M2 + fisco": ("rec", "fisco"), "M2' con fuga": ("rec", "fuga")}

filas = panel(random.Random(69))
perdidas = {m: {} for m in modelos}
for origen in range(30, 80, 10):
    train = [f for f in filas if f["t"] < origen]
    test = [f for f in filas if origen <= f["t"] < origen + 10]
    for m, vs in modelos.items():
        pred = ajustar(train, vs)
        for f in test:
            perdidas[m][(f["p"], f["t"])] = (pred(f) - f["y"]) ** 2

n = len(perdidas["M0 tasa base"])
eventos = sum(f["y"] for f in filas if f["t"] >= 30)
print(f"observaciones de prueba: {n}   golpes en prueba: {eventos}\n")
bs = {m: sum(v.values()) / n for m, v in perdidas.items()}
for m in modelos:
    h0 = 1 - bs[m] / bs["M0 tasa base"]
    h1 = 1 - bs[m] / bs["M1 persistencia"]
    print(f"{m:16s} Brier {bs[m]:.4f}   habilidad vs M0 {100*h0:6.1f} %   vs M1 {100*h1:6.1f} %")

def intervalo(a, b, B=2000):
    rng = random.Random(1)
    por_pais = {}
    for (p, t), v in perdidas[a].items():
        por_pais.setdefault(p, []).append(perdidas[b][(p, t)] - v)
    ps, est = list(por_pais), []
    for _ in range(B):
        d = [x for _ in ps for x in por_pais[rng.choice(ps)]]
        est.append(sum(d) / len(d))
    est.sort()
    return est[int(0.05 * B)], est[int(0.95 * B)]

print("\nreduccion de Brier respecto de M1, intervalo 90 % por paises")
for m in ("M2 + fisco", "M2' con fuga"):
    lo, hi = intervalo(m, "M1 persistencia")
    print(f"  {m:14s} [{lo:+.4f}, {hi:+.4f}]")
```

Lee la salida como árbitro. M1 debe mostrar habilidad positiva sobre M0, porque la persistencia se puso en los datos. M2 debe quedar pegado a M1, con un intervalo alrededor de cero, porque el efecto fiscal es inexistente por construcción: es un resultado nulo correcto. Y M2 con fuga luce espléndido. **Si solo hubieras corrido ese, tendrías una tesis.** El intervalo por países remuestrea unidades enteras, que es la dependencia más evidente en este panel.

Extensiones. Primera: introduce un efecto fiscal verdadero moderado y encuentra cuántos países hacen falta para que el intervalo excluya el cero en la mayoría de las semillas. Segunda: reemplaza la validación temporal por particiones aleatorias de filas y compara. Tercera: añade M3, con una variable de «términos de intercambio» correlacionada con una causa verdadera, y decide qué frase escribirías sobre H1 frente a R2.

## ⚖️ Qué sostiene la evidencia y qué no

Hay un punto en que la evidencia es clara: evaluar dentro de la muestra, usar exactitud con eventos raros y dejar pasar fugas de información producen apariencias de desempeño muy superiores a la realidad. Lo demuestran simulaciones, casos concretos y revisiones de literatura.

Que incorporar validación fuera de muestra y líneas de base mejora la investigación histórica cuantitativa es muy razonable y la experiencia en estudios de conflicto va en esa dirección, pero con los tamaños de muestra típicos de la historia la propia evaluación fuera de muestra es ruidosa, y conviene no pedirle más de lo que da.

Cuánto debe pesar la capacidad predictiva al juzgar una teoría histórica es una discusión abierta. Algunos la tratan como el árbitro principal; otros responden que las teorías estructurales hablan de riesgos en horizontes largos, que un pronóstico anual capta mal. Una posición sensata es exigir que cada teoría diga de antemano qué predicción aceptaría como prueba.

Lo que casi seguro no se puede hacer es inferir causalidad a partir de quién gana el torneo: ganar no identifica un efecto. Tampoco se sigue que un resultado nulo demuestre que la relación no existe, que el modelo ganador sea verdadero, ni que un desempeño logrado en un período se mantenga en otro con instituciones distintas.

## 🌎 Desde Chile y América Latina

Un torneo de modelos sobre la región enfrenta tres problemas particulares.

El primero es el **agrupamiento temporal y regional de los eventos**. Los quiebres institucionales latinoamericanos han llegado con frecuencia en oleadas: los posteriores a la crisis de 1929 y los de los años sesenta y setenta en el contexto de la Guerra Fría. Si el conjunto de prueba contiene una oleada y el de entrenamiento no, todos los modelos parecerán malos; si la oleada está en ambos, todos parecerán buenos. La partición con origen móvil, informada tramo por tramo, muestra esa heterogeneidad en lugar de promediarla. Y la coincidencia de eventos entre países vecinos obliga a tomarse en serio la no independencia ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md), [C108](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md)).

El segundo es la **definición del evento**. En la región conviven golpes clásicos, autogolpes, renuncias forzadas, juicios políticos controvertidos y destituciones de legalidad disputada. Un modelo puede ganar con una definición y perder con otra. Por eso la variable se codificó en [C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) con indicadores que permiten incluir y excluir categorías, y por eso la sensibilidad a la definición debe figurar en la tabla principal.

El tercero es el **rival regional en su mejor versión**. Para casi cualquier hipótesis fiscal interna sobre América Latina existe un rival fuerte con larga tradición: la vulnerabilidad externa asociada a la especialización exportadora. Para el Chile salitrero, los ingresos fiscales eran en gran medida una función del mercado mundial de nitratos, de modo que «caída fiscal» y «choque externo» son casi la misma variable, y ningún torneo podrá separarlos con datos de ese país y ese período. Miguel Ángel Centeno ofrece material para construir otro rival, centrado en la estructura de la coerción y la relación entre ejércitos, guerra y capacidad estatal (Centeno, 2002). Reconocer de antemano qué rivales **no pueden** separarse con los datos disponibles es parte del resultado.

Un consejo de escala para proyectos de magíster: es preferible un torneo honesto con tres modelos, seis países y una pregunta estrecha que un modelo de aprendizaje automático con cuarenta variables regionales y ningún modo de saber qué aprendió.

## 🛠️ Taller y ejercicios

**Taller: hazte las cuatro preguntas de Valentina.** Corre tu torneo con al menos una línea de base, tu modelo y un rival, y con validación fuera de muestra. Antes de redactar nada, atácalo en tres frentes, uno por vez. Primero busca una fuga: recorre variable por variable y anota en qué fecha se habría podido conocer cada valor. Después intenta igualar tu resultado con la regla más tonta que se te ocurra. Por último, ponte en la piel de quien cree en el rival y dale la mejor versión posible: el rezago, la fuente y la forma funcional que esa persona elegiría. Corre lo que hayas encontrado y solo entonces escribe las cuatro frases de la sección de resultados. **Entregable del bloque, pieza 3:** informe comparativo de ocho páginas como máximo, con tabla de contendientes, puntajes con intervalos, inventario de fugas revisadas y los ataques que hiciste en un apéndice. Si lo haces con otras personas, entrega el código a alguien y pídele que haga de adversario.

**Ejercicio 1 (básico).** En un panel con 500 países-año y 25 golpes, ¿qué exactitud obtiene la regla «nunca hay golpe»? ¿Cuál es el Brier de anunciar siempre 0,05?

<details>
<summary>Solución</summary>

La regla acierta en 475 de 500 casos: 95 % de exactitud sin ninguna información. Anunciar siempre 0,05 da errores de $0{,}9025$ en los 25 años con golpe y de $0{,}0025$ en los 475 restantes: $\mathrm{BS}=(22{,}5625+1{,}1875)/500=0{,}0475$, que es $0{,}05\cdot 0{,}95$. Ese es el puntaje de referencia contra el cual debe medirse la habilidad.

</details>

**Ejercicio 2 (básico-intermedio).** Identifica la fuga, si la hay, en cada caso: (a) predecir un motín de 1905 con el precio promedio del trigo de 1905, habiendo ocurrido el motín en febrero; (b) estandarizar los salarios con la media de 1850-1950 y predecir desde 1900; (c) usar el tipo de régimen al 31 de diciembre de 1904 para predecir 1905.

<details>
<summary>Solución</summary>

(a) Fuga por agregación: el promedio anual incluye diez meses posteriores al evento; debe usarse el precio de enero o el del año anterior. (b) Fuga por preprocesamiento: la media incluye cincuenta años futuros; debe calcularse solo con datos anteriores a cada origen de predicción. (c) No hay fuga, siempre que la codificación del régimen en esa fecha no se haya hecho a la luz de lo ocurrido en 1905.

</details>

**Ejercicio 3 (intermedio).** M1 tiene Brier 0,080 y M2, 0,074. El intervalo del 90 % para la reducción, por remuestreo de países, es $[-0{,}004;\,0{,}017]$. El protocolo fijó como mejora relevante una habilidad del 5 % sobre M1. Redacta la conclusión.

<details>
<summary>Solución</summary>

La mejora puntual es $0{,}006$, es decir, una habilidad de 7,5 %. El umbral de relevancia equivale a una reducción de $0{,}004$. El intervalo incluye valores negativos y valores muy superiores al umbral, de modo que el resultado es no concluyente: «La estimación puntual supera la mejora relevante preespecificada, pero los datos son compatibles tanto con ninguna mejora como con una mejora de alrededor del 20 %». No corresponde escribir «el fisco no predice» ni «el fisco mejora la predicción».

</details>

**Ejercicio 4 (intermedio-avanzado).** Un modelo aprueba la validación temporal con habilidad de 12 % y obtiene habilidad de −3 % dejando un país fuera por vez. Propón dos interpretaciones y un análisis para distinguirlas.

<details>
<summary>Solución</summary>

Primera: la relación es específica de cada país, de modo que el modelo anticipa el futuro de países que conoce y no transfiere a uno nuevo. Segunda: un solo país con muchos episodios sostiene la habilidad temporal, y al dejarlo fuera no queda señal. Para distinguirlas se informa la habilidad por país en la validación temporal: si es positiva en la mayoría, favorece la primera; si es alta en uno y nula en el resto, la segunda. El alcance de la conclusión cambia mucho entre ambos casos.

</details>

**Ejercicio 5 (avanzado).** Diseña el rival sustantivo «causa común externa» para el proyecto conductor: variable, fuente posible, especificación y la predicción que lo haría ganar a H1. Señala en qué circunstancias el contraste sería imposible.

<details>
<summary>Solución</summary>

Variable: variación de los términos de intercambio o del precio real del principal producto de exportación de cada país en el año anterior, ponderada por su participación exportadora medida antes del período de prueba. Fuente: precios internacionales de mercados de referencia y estadísticas de comercio de socios o compilaciones nacionales. Especificación: M3 igual a persistencia más esa variable, y un M4 con ambas. R2 gana si M3 mejora a M1 en magnitud similar o mayor que M2 y si M4 no mejora a M3, es decir, si la caída fiscal no añade nada una vez conocido el choque externo. El contraste es imposible cuando los ingresos fiscales dependen casi enteramente de derechos de exportación, porque ambas variables son prácticamente colineales; entonces se informa que H1 y R2 no son separables con esa muestra.

</details>

## ⚠️ Errores frecuentes

**Presentar un modelo sin línea de base.** Sin referencia no hay cómo saber si un puntaje es bueno o malo. La persistencia toma cinco minutos de programar.

**Construir un rival débil.** Vencer a una caricatura no informa nada. Pide a alguien que crea en el rival que revise cómo lo especificaste.

**Usar el conjunto de prueba varias veces.** Cada vez que mejoras el modelo tras mirar la prueba, esa parte de los datos pasa a ser entrenamiento sin que lo notes. Si hay que iterar, se itera dentro del entrenamiento.

**Informar la diferencia sin su intervalo.** Con pocos eventos, una gran diferencia de puntaje puede deberse a un solo episodio. Mira qué observaciones producen la ventaja.

**Traducir habilidad predictiva en efecto causal.** «Mejora la predicción en 10 %» no significa «explica el 10 % de los golpes» ni «evitar caídas fiscales reduciría los golpes».

**Esconder el nulo.** Si reformulas la pregunta hasta que algún modelo gane, destruyes el valor del protocolo. El resultado nulo, con su intervalo, es el resultado.

## ✅ Autoevaluación y rúbrica

Haz de cuenta que te toca ser la quinta persona que levanta la mano en el seminario de Valentina, y después que Valentina eres tú. Escribe qué contestarías:

1. ¿Por qué el 91 % de aciertos de Valentina no valía nada?
2. Distingue explicar y predecir, con una variable que sirva mucho para una cosa y poco para la otra.
3. ¿Qué contesta la partición temporal y qué contesta la partición por país?
4. Enumera cuatro tipos de fuga de información y marca cuáles revisaste en tu proyecto.
5. En el ejemplo trabajado, ¿de qué observación dependía toda la ventaja de M2?
6. Escribe las cuatro frases de la sección de resultados de tu proyecto, aunque sea con cifras provisorias.

El informe comparativo se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Contendientes | 20 % | Modelo solo | Base, principal y rival | Rival validado por alguien que lo defiende |
| Partición y fugas | 25 % | Dentro de muestra | Validación temporal | Además por unidad e inventario de fugas |
| Métricas | 20 % | Exactitud | Brier y habilidad | Calibración y número de eventos |
| Incertidumbre | 20 % | Puntos sin intervalo | Intervalo por bloques | Comparado con umbral de relevancia |
| Conclusión | 15 % | Causal o triunfal | Acotada | Separa desempeño, mecanismo y alcance |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Sin un punto de comparación no se sabe si un resultado es bueno.
> - La línea de base es la regla más simple razonable, como suponer que mañana será igual a hoy.
> - El rival debe estar tan bien hecho que alguien que crea en él lo firmaría.
> - Los datos de examen se usan una vez; si ajustas mirándolos, dejan de ser examen.
> - Predecir mejor no demuestra haber encontrado la causa.
>
> **Si te quedas con una sola idea:** un modelo sin rival siempre gana, así que ponle uno.
>
> 💡 **Tip:** Antes de entrar en las métricas, escribe cuál sería tu «regla tonta» para tu propio tema.
>
> 💡 **Tip:** Si un puntaje te confunde, pregunta primero si en esa métrica es mejor que el número sea alto o bajo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Kapoor, S., Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. — Taxonomía de fugas de información con un estudio de caso sobre guerras civiles. Lectura central.
- Brier, G. W. (1950). *Verification of forecasts expressed in terms of probability*. Monthly Weather Review. — Origen del puntaje de Brier. Tres páginas.
- Shmueli, G. (2010). *To explain or to predict?* Statistical Science. — La distinción entre modelación explicativa y predictiva. Leer antes de escribir conclusiones.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Significación frente a predicción en estudios de conflicto. Leer entero.
- Platt, J. R. (1964). *Strong inference*. Science. — Diseñar contrastes que excluyan hipótesis. Ensayo breve.
- Hastie, T., Tibshirani, R., Friedman, J. (2009). *The Elements of Statistical Learning*. Springer. — Referencia sobre validación cruzada. Consultar la discusión sobre sus usos incorrectos.
- Diebold, F. X., Mariano, R. S. (1995). *Comparing predictive accuracy*. Journal of Business & Economic Statistics. — Prueba de igualdad de capacidad predictiva. Lectura técnica.
- Burnham, K. P., Anderson, D. R. (2002). *Model Selection and Multimodel Inference: A Practical Information-Theoretic Approach*. Springer. — Criterios de información e inferencia multimodelo. Capítulos iniciales.
- Makridakis, S., Spiliotis, E., Assimakopoulos, V. (2018). *Statistical and machine learning forecasting methods: Concerns and ways forward*. PLoS ONE. — Por qué la complejidad no garantiza mejor pronóstico. Leer la comparación principal.
- Przeworski, A., Teune, H. (1970). *The Logic of Comparative Social Inquiry*. Wiley-Interscience. — Diseños de sistemas más similares y más distintos. Leer el capítulo sobre diseño.
- Skocpol, T., Somers, M. (1980). *The uses of comparative history in macrosocial inquiry*. Comparative Studies in Society and History. — Tres lógicas de la historia comparada. Útil para justificar la selección de casos.
- Centeno, M. A. (2002). *Blood and Debt: War and the Nation-State in Latin America*. Pennsylvania State University Press. — Material para construir rivales sobre coerción y capacidad estatal en la región. Lectura de fondo.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C068 · Diseño y construcción del dataset](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C070 · Escenarios, incertidumbre y comunicación →](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
