<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C102 · Medir la guerra: bases de datos y conteo de muertes](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C104 · Guerras civiles: codicia, agravio y oportunidad →](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C103 · La distribución de tamaños de las guerras

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — que los tamaños de las guerras tienen una cola muy pesada está ampliamente respaldado; la forma funcional exacta, su mecanismo y lo que permite decir sobre tendencias siguen en discusión.

![Perfil esquemático de guerras por número de muertos: decenas de barras bajas y una sola que las supera a todas](../../assets/diagramas/clases/C103.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una característica incómoda de las guerras: la mayoría son relativamente pequeñas y unas pocas concentran una parte enorme de las muertes. A eso se le llama cola pesada, y cambia qué se puede decir sobre promedios, sobre riesgo y sobre si el mundo se ha vuelto más pacífico.
>
> **Piénsalo así.** Piensa en los reclamos a una aseguradora por daños de agua. Casi todos son filtraciones menores y uno, una inundación, puede costar más que todos los demás juntos. Calcular «el daño típico» con el promedio, o confiarse porque van años sin inundación, sería un error.
>
> **Al terminar vas a poder** explicar qué es una cola pesada y qué puede y no puede afirmarse sobre guerras grandes y sobre tendencias en la violencia.
<!-- /intro -->

## 🏛️ Caso de apertura

John Lynch abre su historia de las revoluciones hispanoamericanas describiendo un proceso continental que, entre 1808 y 1826, destruyó el dominio español desde México hasta Chile (Lynch, 1973). Tómalo como objeto estadístico y haz una pregunta aparentemente trivial: ¿cuál fue el tamaño típico de un episodio armado en esas guerras?

Si haces una lista de enfrentamientos, encontrarás cientos de acciones con pocas decenas de muertos o menos, un número menor de combates con algunos cientos y unas pocas batallas y campañas con miles. Si calculas la mediana, obtienes un número pequeño. Si calculas la media, obtienes un número varias veces mayor, arrastrado por la parte superior. Si añades a la lista un solo episodio —por ejemplo, decides que el asalto de Guanajuato de 1810 con las matanzas asociadas cuenta como uno, o que la campaña entera de 1812 en Venezuela cuenta como uno— la media se mueve de manera apreciable y la mediana apenas.

Ahora cambia la unidad. Si la unidad es «la guerra de independencia de México» y no sus combates, tienes un solo episodio de más de una década. Si la unidad es «las independencias hispanoamericanas», tienes uno continental. Una distribución de tamaños es siempre la distribución de tamaños **de algo que alguien ha decidido individualizar**, y esa decisión afecta a la cola.

Hay un tercer giro. Imagina a un observador en 1805 que dispusiera de datos sobre conflictos armados en la América hispánica durante el medio siglo anterior. Habría visto la gran rebelión andina de 1780-1781, muy letal, algunas guerras con potencias europeas libradas en los bordes, levantamientos locales y mucho tiempo sin guerras generales. Antes de seguir, escribe qué probabilidad habría asignado razonablemente ese observador a una guerra continental en los veinte años siguientes, y qué información de su muestra le habría servido para hacerlo. La respuesta incómoda —muy poca— es el tema de esta clase.

## 🎯 Propósito

Ponte otra vez en el lugar del observador de 1805. Tenía medio siglo de datos, una rebelión andina muy letal y largos tramos sin guerras generales, y nada de eso le anunciaba con claridad lo que vendría. Se puede pensar que le faltaba información. Esta clase explora una posibilidad más inquietante: que con muchos más datos del mismo tipo hubiera seguido casi igual de ciego.

La razón está en la forma de la distribución. Si ordenas guerras por número de muertos, la mayoría son pequeñas y unas pocas concentran una parte enorme del total; las dos guerras mundiales pesan, por sí solas, más que la gran mayoría de las guerras interestatales de los últimos dos siglos sumadas. Con una variable así, intuiciones que funcionan para la estatura fallan: el promedio salta con una observación, el máximo visto dice poco sobre el máximo posible y varias décadas de calma son compatibles con un riesgo intacto.

Vas a aprender a reconocer esa cola, a estimar su exponente con su incertidumbre, a desconfiar de una recta en un gráfico log-log y a simular cuánto puede tardar en llegar un evento extremo aunque nada cambie. El premio es práctico. Frases como «vivimos en la era más pacífica» o «una guerra catastrófica es improbable» circulan en prensa y en informes de política, y al terminar podrás decir qué parte de cada una está sostenida por los datos, separando cuántas guerras empiezan de cuán grandes se vuelven.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Explicar** el hallazgo de Richardson y su reformulación con métodos actuales.
2. **Distinguir** distribuciones de cola ligera y de cola pesada por el comportamiento de medias, máximos y sumas.
3. **Calcular** un estimador de Hill y un intervalo aproximado.
4. **Criticar** ajustes de ley de potencia hechos por regresión en escala log-log.
5. **Simular** periodos de calma bajo un proceso estacionario y evaluar qué informan sobre una tendencia.
6. **Comparar** mecanismos candidatos: escalada, criticalidad organizada, alianzas y negociación fallida.
7. **Aplicar** el razonamiento a conjuntos de batallas o guerras latinoamericanas con sus problemas de dato.

**Prerrequisitos:** la clase de medición de guerras ([C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md)), probabilidad e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), Monte Carlo ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)) y, de manera muy recomendable, leyes de potencia y colas pesadas ([C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md)). La controversia sobre la disminución de la violencia se audita en [C119](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md).

## 🧩 Conceptos clave

**Cola pesada.** Es la propiedad de una distribución en la que los valores gigantescos no son rarezas despreciables: son lo bastante probables como para dominar las sumas y los promedios. Contrasta con la estatura adulta, que tiene valores extremos y aun así ninguna persona, por alta que sea, mueve de modo apreciable la estatura media de un país. En las guerras ocurre lo contrario, y una sola puede ser la mayor parte del total. En la versión llamada ley de potencia, la probabilidad $P(X>x)$ de superar un tamaño $x$ decrece aproximadamente como $x^{-\alpha}$ por encima de cierto umbral. Dos pruebas prácticas sirven para reconocerla sin fórmulas: qué fracción del total aporta el 1 % mayor y cuánto se mueve la media al sumar una observación más.

**Exponente de cola.** Es el número $\alpha$ que dice con qué rapidez se vuelven improbables los valores grandes: cuanto menor es, más pesada es la cola y más probable la catástrofe. Se estima sobre las observaciones que superan un umbral declarado de antemano, por ejemplo con el estimador de Hill (Hill, 1975), y se informa con su sensibilidad a ese umbral. Hay dos cifras de referencia: si $\alpha\le1$ la media teórica no existe, y si $\alpha\le2$ no existe la varianza. La tentación habitual es calcularlo ajustando una recta a un histograma en ejes logarítmicos, y esa pendiente no es un estimador fiable de $\alpha$.

**Proceso de inicio.** Responde a la pregunta de cuándo empiezan las guerras. Se modela con la tasa de nuevos conflictos por año, en relación con cuántos pares de Estados (las llamadas díadas) o cuántos Estados están expuestos a pelear. Se confunde con la cantidad de guerras en curso en un año, que mezcla inicios con duración: diez guerras largas en marcha no indican una tasa alta de inicio, sino que algunas no terminaron.

**Proceso de escalada.** Responde a otra pregunta: una vez iniciada, ¿hasta qué tamaño llega la guerra? Se modela como la distribución de la severidad condicionada a que haya guerra, y puede cambiar sin que cambie la tasa de inicio. De ahí un error frecuente: concluir que el mundo es menos propenso a guerras enormes solo porque empiezan menos guerras, que es confundir los dos procesos.

**Estacionariedad.** Un proceso es estacionario cuando sus reglas probabilísticas no cambian con el tiempo: la tasa de inicio y la distribución de severidad son las mismas en 1850 y en 2000. Es la hipótesis nula, el punto de partida que se intenta refutar, de las pruebas de tendencia en guerras, y se evalúa preguntando con qué frecuencia un proceso así produciría una serie como la observada. Por eso una serie con cincuenta años iniciales terribles y cincuenta finales tranquilos no es, por sí sola, prueba de que algo cambió: puede ser el aspecto normal de un proceso que no cambió.

## 📖 Desarrollo

### Origen: un meteorólogo cuáquero

Lewis Fry Richardson fue matemático, pionero de la predicción numérica del tiempo, cuáquero y conductor de ambulancias en la Primera Guerra Mundial. Dedicó buena parte de su vida posterior a reunir datos sobre «querellas mortales», desde homicidios hasta guerras mundiales, con la convicción de que entender sus regularidades podía ayudar a evitarlas. Clasificó los conflictos por el logaritmo de sus muertos y observó que su frecuencia disminuía de manera regular con la magnitud: por cada paso hacia arriba en orden de magnitud, había un número sistemáticamente menor de guerras, con una relación aproximadamente lineal en escala logarítmica (Richardson, 1948). La obra completa se publicó de manera póstuma (Richardson, 1960).

Richardson observó también algo sobre el calendario: los inicios de guerra se parecían a lo que produciría un proceso aleatorio con tasa aproximadamente constante, del tipo Poisson, el que describe, por ejemplo, las llamadas que llegan a una central: impredecibles una a una, regulares en promedio. Las dos observaciones juntas componen la línea de base de casi toda la discusión posterior: **inicios casi aleatorios y severidades de cola muy pesada**.

### Cómo se ve una cola pesada

El contraste más útil es entre sumas. En una distribución de cola ligera, para que la suma de cien observaciones sea inusualmente grande, muchas tienen que serlo un poco. En una de cola pesada, lo típico es que una sola lo sea muchísimo. De ahí que el total de muertes en guerra de un siglo pueda estar dominado por uno o dos episodios.

Mark Newman ofrece una introducción clara a las leyes de potencia y distribuciones afines, con ejemplos que incluyen la severidad de guerras y con una revisión de mecanismos que pueden generarlas (Newman, 2005). La advertencia central viene de Aaron Clauset, Cosma Shalizi y Newman: ajustar una recta en ejes log-log es un procedimiento sesgado, muchas distribuciones distintas parecen rectas en ese gráfico, y lo correcto es estimar por máxima verosimilitud (buscar el valor del parámetro que hace más probables los datos observados) por encima de un umbral, evaluar la bondad de ajuste y comparar con alternativas como la log-normal, otra familia de colas largas pero menos extrema (Clauset et al., 2009). Con los tamaños de muestra disponibles para guerras, distinguir entre una ley de potencia y otra cola pesada suele ser difícil.

Esa dificultad importa menos de lo que parece para algunas conclusiones y mucho para otras. Que la cola es pesada, y que por tanto los promedios de corto plazo engañan, se sostiene bajo varias familias. La probabilidad de una guerra con cien millones de muertos, en cambio, depende de la extrapolación y puede cambiar en órdenes de magnitud con la forma funcional.

### Mecanismos

¿Por qué tendrían las guerras esta distribución? Hay al menos cuatro familias de respuesta.

La primera es la **escalada multiplicativa**: si, en cada momento, una guerra tiene cierta probabilidad de terminar y, mientras no termina, su tamaño crece de manera proporcional al que ya tiene, el resultado es una distribución de cola pesada. El mecanismo dirige la atención a la duración y a las decisiones de continuar.

La segunda es la **criticalidad autoorganizada**, por analogía con avalanchas en una pila de arena. Lars-Erik Cederman construyó un modelo de Estados que acumulan cambios tecnológicos y tensiones territoriales en el que las guerras se propagan en cascada y sus tamaños siguen aproximadamente una ley de potencia (Cederman, 2003). El modelo muestra suficiencia: un mecanismo así puede producir el patrón. No muestra que sea el que opera.

La tercera es la **difusión por alianzas y rivalidades**: las guerras grandes son aquellas en que entran más Estados, y la estructura de compromisos determina quién es arrastrado. Jack Levy sistematizó los datos sobre guerras entre grandes potencias que permiten estudiar esa dimensión (Levy, 1983).

La cuarta viene de la **teoría de la negociación**. James Fearon mostró que, siendo la guerra costosa, su ocurrencia entre actores racionales requiere información privada, problemas de compromiso o indivisibilidades (Fearon, 1995). Aplicada a la severidad, sugiere que las guerras se alargan cuando el problema que las inició es de compromiso, porque entonces revelar información en el campo de batalla no basta para terminarlas, y la cola estaría poblada por guerras sobre la supervivencia de los propios regímenes.

El diagrama separa dónde interviene cada una.

```mermaid
flowchart TD
    A[Tensiones entre actores] --> B{¿Falla la negociación?}
    B -->|No| C[No hay guerra]
    B -->|"Sí: proceso de inicio"| D[Guerra pequeña]
    D --> E{¿Entran terceros?}
    E -->|Alianzas o cascada| F[Guerra regional]
    E -->|No| G{¿Termina pronto?}
    F --> G
    G -->|"Sí: se revela información"| H[Severidad baja o media]
    G -->|"No: problema de compromiso"| I[Escalada multiplicativa]
    I --> J{¿Sigue sin terminar?}
    J -->|Sí| I
    J -->|No| K[Severidad en la cola]
```

### Tendencias: el problema de la paz larga

Desde 1945 no ha habido una guerra entre grandes potencias comparable a las dos mundiales. Steven Pinker interpretó ese periodo como parte de un descenso de largo plazo de la violencia con causas institucionales, económicas y culturales (Pinker, 2011). ¿Es el periodo sorprendente bajo la línea de base de Richardson?

Aaron Clauset examinó las guerras interestatales de 1823 a 2003 y concluyó que la paz posterior a la Segunda Guerra es compatible con fluctuaciones de un proceso estacionario, y que harían falta muchas décadas más, del orden de un siglo o más, para que su continuación constituyera evidencia estadística fuerte de un cambio (Clauset, 2018). Pasquale Cirillo y Nassim Taleb, con una serie mucho más larga y técnicas de valores extremos, argumentaron en la misma dirección sobre el riesgo de cola y subrayaron la incertidumbre de los datos antiguos (Cirillo y Taleb, 2016).

Bear Braumoeller defendió también el escepticismo respecto de un descenso, con un análisis que separa la tasa de inicio del uso de la fuerza y la propensión a escalar, y que encuentra poca evidencia de que esta última haya disminuido (Braumoeller, 2019). La posición contraria, en su versión fuerte, responde que la prueba estadística sobre muertos ignora evidencia independiente sobre mecanismos —normas contra la conquista, interdependencia, armas nucleares— y que exigir un siglo de datos para creer en cualquier cambio es un estándar que ninguna afirmación histórica cumpliría. Es una réplica seria. El punto de acuerdo posible es más estrecho: **la serie de muertes por sí sola no puede establecer el cambio**.

### Medición: lo que entra en la muestra

Toda estimación de cola hereda los problemas de [C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md). El umbral de inclusión trunca por abajo. Las guerras antiguas o periféricas están subregistradas, y de manera dependiente del tamaño. Las cifras de los episodios más grandes, que dominan la estimación, son a veces las más inciertas, con factores de dos o más entre fuentes. La decisión de individualizar —¿fueron las dos guerras mundiales una sola?— mueve el extremo. Y normalizar por población mundial cambia el ordenamiento entre siglos.

Un protocolo mínimo incluye: declarar unidad, umbral y normalización; reportar el exponente para varios umbrales; repetir con las estimaciones alta y baja de los episodios mayores; y mostrar qué ocurre al excluir la observación más grande. Si una conclusión sobre tendencias desaparece al excluir una guerra, era una afirmación sobre esa guerra.

### Severidad absoluta, intensidad y exposición

Antes de comparar siglos o regiones hay que decidir qué magnitud se distribuye, porque hay al menos tres candidatas y responden preguntas diferentes. La **severidad absoluta** es el número de muertos de cada guerra: interesa si la pregunta es cuánto daño puede producir un episodio. La **intensidad** divide esos muertos por la población de los beligerantes: interesa si la pregunta es qué significó la guerra para las sociedades que la libraron, y coloca guerras pequeñas entre países pequeños muy arriba en el ordenamiento. La **exposición global** divide por la población mundial del momento: interesa para afirmaciones sobre el riesgo que corría una persona cualquiera.

Las tres pueden tener tendencias distintas sobre los mismos datos. Si la población mundial se multiplica y la severidad absoluta de las mayores guerras se mantiene, la exposición global disminuye sin que haya cambiado nada en la capacidad de matar de un conflicto. Quien elige normalizar por población mundial supone, implícitamente, que el tamaño posible de una guerra escala con el número de habitantes del planeta; quien no normaliza supone que no. Ninguno de los dos supuestos es obvio, y un artículo debería defender el suyo y mostrar el otro.

Hay además una distinción entre muertes por unidad de tiempo y muertes por guerra. Una guerra de treinta años con trescientos mil muertos y una de un año con la misma cifra aportan lo mismo a la distribución de severidades y cosas muy distintas a una serie anual. Las pruebas de tendencia sobre series anuales heredan la autocorrelación que producen las guerras largas (el dato de un año se parece al del año anterior porque es la misma guerra), con el problema de falsos quiebres visto en [C066](../B11-historia-comparada-america-latina-y-chile/C066-chile-caso-longitudinal.md). Por eso suele ser preferible modelar por separado cuándo empieza cada guerra, cuánto dura y con qué intensidad se libra, y recomponer después el total, en lugar de aplicar una prueba directamente a la suma de muertos de cada año.

### Frontera: riesgo sin frecuencia

Queda una pregunta que la estadística de series no responde bien: cómo razonar sobre eventos que no tienen precedente en la muestra, como una guerra nuclear generalizada. Extrapolar una cola ajustada a guerras convencionales hacia ese régimen supone que el mismo proceso gobierna ambos, algo que hay pocas razones para creer. Ahí el trabajo cuantitativo debe combinarse con análisis de sistemas de mando, de incidentes cercanos y de mecanismos de escalada, y el texto debe decir con claridad dónde termina lo estimado y empieza lo argumentado.

## 🧮 Ejemplo trabajado

![Ocho guerras ficticias en escala logarítmica: la mediana es 3.900 muertes, la media 59.200 y la mayor concentra el 89 % del total](../../assets/diagramas/clases/C103-ejemplo.svg)

Estimaremos a mano el exponente de cola de un conjunto **ficticio** de guerras. Por encima de un umbral de 1.000 muertes hay ocho guerras, con los siguientes totales en miles: 1,2; 1,6; 2,1; 3,0; 4,8; 9,5; 31; 420.

**Paso 1. Mirar antes de estimar.** El total es $473{,}2$ mil muertes. La guerra mayor aporta $420/473{,}2\approx89\,\%$. La media es 59,2 mil y la mediana, $(3{,}0+4{,}8)/2=3{,}9$ mil. La media es quince veces la mediana y ninguna de las ocho guerras se parece a ella.

**Paso 2. El estimador de Hill.** Con umbral $x_{\min}=1$ (mil muertes) y $n=8$ observaciones por encima, el estimador de máxima verosimilitud para una distribución de Pareto, la ley de potencia por encima de un mínimo, es

$$
\hat\alpha=\frac{n}{\sum_{i=1}^{n}\ln(x_i/x_{\min})}.
$$

Los logaritmos naturales son: 0,182; 0,470; 0,742; 1,099; 1,569; 2,251; 3,434; 6,040. Su suma es 15,787. Por tanto

$$
\hat\alpha=\frac{8}{15{,}787}\approx0{,}507.
$$

**Paso 3. Interpretar.** Un $\hat\alpha$ menor que 1 corresponde a una distribución sin media finita. Eso no significa que puedan morir infinitas personas: la población acota. Significa que, en el rango observado, la media muestral no se estabilizará al acumular datos y no debe usarse como resumen del riesgo.

**Paso 4. Incertidumbre.** El error estándar asintótico es $\hat\alpha/\sqrt n\approx0{,}507/2{,}83\approx0{,}179$. Un intervalo aproximado de 95 % va de **0,16 a 0,86**. Con ocho observaciones la aproximación asintótica es pobre, y aun así el intervalo ya es muy ancho.

**Paso 5. Sensibilidad a la mayor guerra.** Supongamos que la cifra de 420 mil es disputada y que otra fuente da 140 mil. El último logaritmo pasa de 6,040 a 4,942, la suma a 14,689 y $\hat\alpha$ a 0,545. El exponente se mueve poco, pero la media pasa de 59,2 a 24,2 mil: **se reduce a menos de la mitad**. El estimador que trabaja en logaritmos es mucho más estable que el promedio.

**Paso 6. Sensibilidad al umbral.** Subamos $x_{\min}$ a 3 mil, lo que deja cinco guerras (3,0; 4,8; 9,5; 31; 420). Los logaritmos de $x_i/3$ son 0; 0,470; 1,153; 2,335; 4,942, con suma 8,900. Con la observación situada en el umbral incluida, $\hat\alpha=5/8{,}900\approx0{,}562$, con error estándar cercano a 0,25. La redacción defendible es: «Por encima de mil muertes, la cola es muy pesada, con exponente estimado en torno a 0,5 e incertidumbre amplia (aproximadamente 0,15 a 0,9 con ocho observaciones). El resultado cualitativo es estable al umbral y a la cifra disputada de la guerra mayor; la media no lo es».

## 💻 Práctica en código

El programa pregunta cuánto informa medio siglo de calma. Genera mundos **sintéticos** perfectamente estacionarios: en cada año empieza una guerra con probabilidad fija y su severidad se extrae de una misma Pareto truncada. No hay progreso, aprendizaje ni decadencia. Sobre cada mundo de 200 años comparamos las muertes de los últimos 70 con las de los 70 primeros y contamos con qué frecuencia parece haber una gran pacificación.

```python
import random

def mundo(rng, anios=200, p_inicio=0.45, alfa=0.55, xmin=1.0, xmax=60000.0):
    serie = []
    for _ in range(anios):
        muertos = 0.0
        if rng.random() < p_inicio:
            u = rng.random()
            c = 1 - (xmax / xmin) ** (-alfa)
            muertos = xmin * (1 - u * c) ** (-1 / alfa)
        serie.append(muertos)
    return serie

rng = random.Random(103)
R = 20000
caida_50 = caida_90 = alza_10x = 0
concentracion = []
for _ in range(R):
    s = mundo(rng)
    antes, despues = sum(s[:70]), sum(s[-70:])
    if antes == 0:
        continue
    razon = despues / antes
    caida_50 += razon <= 0.5
    caida_90 += razon <= 0.1
    alza_10x += razon >= 10
    concentracion.append(max(s) / sum(s))

n = len(concentracion)
concentracion.sort()
print(f"mundos con caida de 50 % o mas entre periodos:  {100*caida_50/n:5.1f} %")
print(f"mundos con caida de 90 % o mas:                 {100*caida_90/n:5.1f} %")
print(f"mundos con aumento de 10 veces o mas:           {100*alza_10x/n:5.1f} %")
print(f"peso mediano de la mayor guerra en el total:    {100*concentracion[n//2]:5.1f} %")
```

Lee las tres primeras líneas juntas. Una proporción grande de estos mundos exhibe una caída de la mitad o más en las muertes bélicas entre el comienzo y el final de la serie, y una fracción nada despreciable exhibe caídas del 90 %. Una proporción parecida de mundos muestra el fenómeno inverso, un aumento de diez veces. En todos ellos la verdad es que no cambió nada. Un historiador situado al final de un mundo del primer tipo tendría materia para un libro sobre la pacificación y uno del segundo tipo, para un libro sobre la barbarie creciente.

La última línea explica por qué: en el mundo mediano, una sola guerra aporta una parte muy grande de todos los muertos de dos siglos, de modo que la comparación entre periodos es en buena medida un sorteo sobre en cuál cayó.

Para continuar, introduce un cambio verdadero: reduce `p_inicio` a la mitad en los últimos 70 años y mide con qué frecuencia la razón entre periodos lo detecta. Luego compara con una prueba sobre el **número** de guerras en lugar de sus muertos. Verás que un cambio en la tasa de inicio es mucho más fácil de detectar contando inicios, lo que da contenido práctico a la separación entre los dos procesos.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme de la clase es la forma de la distribución: la severidad de las guerras registradas es de cola muy pesada, de modo que una minoría pequeña de guerras concentra la mayor parte de las muertes. El resultado reaparece desde Richardson con bases de datos y métodos distintos, y por eso nadie serio lo discute.

Con menos seguridad puede decirse que una ley de potencia describe razonablemente la parte alta de la distribución por encima de cierto umbral. Con las muestras disponibles no siempre se pueden descartar otras colas pesadas, y el exponente depende del umbral, de la unidad escogida y de la fuente. Algo parecido pasa con las tendencias: la serie de muertes en guerras interestatales desde el siglo XIX no permite, por sí sola, rechazar con fuerza un proceso estacionario. Esa conclusión depende de la potencia de las pruebas, es decir, de su capacidad para detectar un cambio cuando existe, y no equivale a haber demostrado que nada cambió.

Lo que sigue en disputa es si desde 1945 han cambiado la tasa de inicio o la propensión a escalar, cuánto pesa la evidencia sobre mecanismos frente a la evidencia sobre resultados, y qué proceso genera la cola. También es discutible la calidad de las cifras premodernas que alimentan las series muy largas.

Hay cosas que de estos datos no se desprenden. Que las guerras sean inevitables, por ejemplo: una distribución describe resultados agregados y es compatible con que cada escalada haya tenido responsables concretos. Tampoco se desprende un pronóstico de la fecha de la próxima gran guerra, ni la frase «el riesgo es bajo porque hace mucho que no ocurre». Y no autoriza a tratar ochenta millones de muertos como la cola de una curva sin más: la utilidad del modelo es dimensionar un riesgo que se quiere evitar.

## 🌎 Desde Chile y América Latina

América Latina parece, a primera vista, una región situada lejos de la cola: pocas guerras interestatales en dos siglos en comparación con Europa, el tema que organizaba la discusión de Centeno en [C065](../B11-historia-comparada-america-latina-y-chile/C065-america-latina-desarrollo-y-fragilidad.md). Pero sus dos mayores excepciones son instructivas. La Guerra de la Triple Alianza, entre 1864 y 1870, tuvo para Paraguay una letalidad proporcional extrema, con estimaciones de pérdida demográfica que han variado enormemente entre autores; Thomas Whigham es una referencia central para su historia (Whigham, 2002). La Guerra del Chaco, entre 1932 y 1935, costó del orden de cien mil vidas entre Bolivia y Paraguay. Una estimación de cola para la región está dominada por uno o dos episodios cuya cifra principal es incierta.

La Guerra del Pacífico, el caso chileno evidente, se sitúa en un tramo intermedio: una cifra de muertos que las estimaciones sitúan en el orden de una a varias decenas de miles, con diferencias grandes según la fuente, según se cuenten las muertes por enfermedad y según se incluya la campaña de la sierra. Sirve para practicar la individualización. Contada como una guerra es una observación grande; contada por campañas, son varias medianas; contada por batallas, muchas pequeñas y algunas grandes. El exponente estimado para «conflictos chilenos» cambiaría con esa sola decisión.

Hay además una advertencia de composición. Si la violencia política latinoamericana del siglo XX se mide solo con guerras interestatales, la región parece pacífica, y esa medición excluye guerras civiles largas en Colombia, Guatemala, El Salvador o el Perú, además del terrorismo de Estado en el Cono Sur. Una región puede estar lejos de la cola de una distribución y en el centro de otra. Qué distribución se estima es una decisión sobre qué sufrimiento entra en la muestra.

## 🛠️ Taller y ejercicios

**Taller: del titular a la afirmación.** Junta o redacta cinco titulares sobre guerra y tendencia, por ejemplo «nunca hubo tan pocas muertes en combate» o «el mundo vive su periodo más violento desde 1945». Para cada uno identifica la variable, la unidad, el periodo y la normalización que da por supuestos; di si habla de inicio, escalada, duración o total; indica qué base y qué prueba harían falta, y reescríbelo en no más de cuarenta palabras de modo que sea defendible. Después elige uno y somételo a dos manipulaciones legítimas, cambiar el año inicial y excluir la observación mayor, con una serie publicada o con la salida del programa. Quédate con la tabla de cinco filas y una página sobre el titular elegido. Si lo haces con otras personas, comparen quién logró la reescritura más corta sin perder ninguna reserva.

**Ejercicio 1 (básico).** Cinco guerras ficticias tuvieron 2, 3, 4, 6 y 185 mil muertos. Calcula media, mediana y peso de la mayor en el total.

<details>
<summary>Solución</summary>

El total es 200 mil. La media es 40 mil, la mediana 4 mil y la guerra mayor aporta $185/200=92{,}5\,\%$. La media es diez veces la mediana. Describir esta serie diciendo que «la guerra promedio causó 40 mil muertes» induce a error.

</details>

**Ejercicio 2 (básico-intermedio).** Si $P(X>x)=(x/1\,000)^{-0{,}5}$ para $x\ge1\,000$, ¿qué fracción de las guerras supera el millón de muertes?

<details>
<summary>Solución</summary>

$(10^6/10^3)^{-0{,}5}=(10^3)^{-0{,}5}=10^{-1{,}5}\approx3{,}2\,\%$. Con $\alpha=1$ la fracción sería 0,1 %: una diferencia de 30 veces en el riesgo de cola por un cambio de medio punto en el exponente.

</details>

**Ejercicio 3 (intermedio).** Los inicios de guerras grandes siguen un proceso de Poisson con tasa de una cada 40 años. ¿Cuál es la probabilidad de no observar ninguna en 80 años?

<details>
<summary>Solución</summary>

El número esperado en 80 años es 2 y la probabilidad de cero es $e^{-2}\approx13{,}5\,\%$. Un periodo de 80 años sin guerras grandes ocurriría aproximadamente una de cada siete u ocho veces sin ningún cambio en la tasa, lo que ilustra por qué la calma por sí sola es evidencia débil.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo ficticio ajusta una recta por mínimos cuadrados al histograma log-log de 60 guerras, obtiene $R^2=0{,}96$ y concluye que ha demostrado una ley de potencia. Redacta tres objeciones.

<details>
<summary>Solución</summary>

Primera: la regresión sobre un histograma en escala log-log produce estimaciones sesgadas del exponente y depende del ancho de los intervalos; debe estimarse por máxima verosimilitud. Segunda: un $R^2$ alto no discrimina, porque log-normales y otras distribuciones también generan gráficos casi rectos; hace falta una prueba de bondad de ajuste y una comparación con alternativas. Tercera: no se informa cómo se eligió el umbral ni la sensibilidad del resultado a él, a la definición de guerra y a las cifras de los episodios mayores.

</details>

**Ejercicio 5 (avanzado).** Demuestra que si $X$ sigue una Pareto con exponente $\alpha$ y mínimo $x_{\min}$, entonces $\ln(X/x_{\min})$ sigue una distribución exponencial de tasa $\alpha$, y usa ese hecho para justificar el estimador de Hill.

<details>
<summary>Solución</summary>

Sea $Y=\ln(X/x_{\min})$. Para $y\ge0$,

$$
P(Y>y)=P(X>x_{\min}e^{y})=\left(\frac{x_{\min}e^y}{x_{\min}}\right)^{-\alpha}=e^{-\alpha y},
$$

que es la función de supervivencia de una exponencial de tasa $\alpha$. La media de esa exponencial es $1/\alpha$ y el estimador de máxima verosimilitud de su tasa es el inverso de la media muestral: $\hat\alpha=n/\sum_i\ln(X_i/x_{\min})$. Esto explica también su estabilidad relativa: una variable exponencial tiene cola ligera, de modo que su promedio sí se comporta bien.

</details>

## ⚠️ Errores frecuentes

**Resumir con la media.** En una cola pesada, la media muestral describe sobre todo a la observación mayor. Decir que «la guerra promedio causó 40 mil muertes» cuando cuatro de cinco causaron menos de siete mil es una descripción que no se parece a ninguna guerra real.

**Declarar ley de potencia por un gráfico.** La rectitud visual en ejes logarítmicos es compatible con varias distribuciones distintas, y el ojo se deja engañar con facilidad.

**Leer calma como cambio.** Décadas sin eventos extremos son esperables bajo procesos estacionarios; es lo que muestra la práctica en código.

**Mezclar inicio y severidad.** Menos guerras y guerras menos letales son proposiciones distintas, con pruebas distintas, y una puede ser cierta sin la otra.

**Ignorar la unidad.** Batallas, campañas, guerras y conjuntos de guerras tienen distribuciones diferentes. Cambiar de unidad a mitad del argumento invalida la comparación.

**Naturalizar.** Decir que la guerra «obedece» a una ley de potencia sugiere fatalidad, como si fuera un fenómeno de la naturaleza. La distribución resume resultados de decisiones y puede cambiar si cambian ellas.

## ✅ Autoevaluación y rúbrica

Piensa en el último gráfico descendente sobre violencia que hayas visto. Antes de volver a la clase, comprueba por escrito si tienes con qué discutirlo:

1. ¿Qué dos regularidades encontró Richardson y cuál se refiere a cada proceso?
2. ¿Por qué la media muestral es inestable cuando $\alpha$ es menor que 1?
3. ¿Qué muestra y qué no muestra el modelo de Cederman?
4. Resume la posición de Clauset sobre la paz posterior a 1945 y la réplica más fuerte en su contra.
5. En el ejemplo trabajado, ¿qué estadístico fue sensible a la cifra disputada y cuál no?
6. ¿Por qué la exclusión de guerras civiles cambia la imagen de América Latina?

El taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Identificación de supuestos | 25 % | Parafrasea el titular | Variable, unidad y periodo | Además normalización y umbral |
| Separación de procesos | 20 % | Los mezcla | Distingue inicio y severidad | Incorpora duración |
| Manipulaciones de sensibilidad | 25 % | No se hacen | Dos ejecutadas | Interpreta cuál cambia la conclusión |
| Reescritura | 20 % | Sigue siendo indefendible | Defendible | Defendible y legible para un público amplio |
| Tratamiento de la incertidumbre | 10 % | Ausente | Rango | Distingue dato, muestra y modelo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - En una cola pesada, unos pocos casos enormes dominan los totales.
> - El promedio es inestable y describe sobre todo al caso mayor.
> - Que un gráfico se vea recto en escala logarítmica no prueba una ley de potencia.
> - Décadas sin guerras muy grandes pueden no decir casi nada sobre el riesgo.
> - Que haya menos guerras y que las guerras sean menos letales son afirmaciones distintas.
>
> **Si te quedas con una sola idea:** con las guerras, la calma del pasado reciente no es garantía.
>
> 💡 **Tip:** Si los logaritmos te frenan, piensa solo esto: esa escala pone a la misma distancia 10 y 100 que 100 y 1.000.
>
> 💡 **Tip:** El laboratorio y el notebook del bloque trabajan esta clase; te van a ayudar a asentarla.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Braumoeller, B. F. (2019). *Only the Dead: The Persistence of War in the Modern Age*. Oxford University Press. — Contraste de la tesis del declive separando inicio y escalada. Leer los capítulos sobre escalada.
- Cederman, L.-E. (2003). *Modeling the Size of Wars: From Billiard Balls to Sandpiles*. American Political Science Review. — Modelo generativo de la cola. Leer preguntando qué otra dinámica produciría el mismo patrón.
- Cirillo, P., Taleb, N. N. (2016). *On the statistical properties and tail risk of violent conflicts*. Physica A: Statistical Mechanics and its Applications. — Análisis de valores extremos en series largas. Leer la sección sobre incertidumbre de los datos.
- Clauset, A. (2018). *Trends and fluctuations in the severity of interstate wars*. Science Advances. — Prueba de la paz larga contra una línea de base estacionaria. Leer con la pregunta por la potencia.
- Clauset, A., Shalizi, C. R., Newman, M. E. J. (2009). *Power-Law Distributions in Empirical Data*. SIAM Review. — Método de referencia para colas. Leer las secciones sobre estimación y sobre alternativas.
- Fearon, J. D. (1995). *Rationalist explanations for war*. International Organization. — Teoría de la negociación fallida. Leer preguntando qué implica para la duración.
- Hill, B. M. (1975). *A Simple General Approach to Inference About the Tail of a Distribution*. The Annals of Statistics. — Fuente del estimador usado en el ejemplo. Lectura técnica opcional.
- Levy, J. S. (1983). *War in the Modern Great Power System, 1495–1975*. University Press of Kentucky. — Datos y definiciones sobre guerras de grandes potencias. Leer los capítulos de definición.
- Lynch, J. (1973). *The Spanish American Revolutions, 1808–1826*. Weidenfeld and Nicolson. — Marco narrativo del caso conductor del bloque. Leer pensando en cómo individualizar episodios.
- Newman, M. E. J. (2005). *Power laws, Pareto distributions and Zipf's law*. Contemporary Physics. — Introducción accesible a colas y mecanismos. Buena primera lectura técnica.
- Pinker, S. (2011). *The Better Angels of Our Nature: Why Violence Has Declined*. Viking. — Versión fuerte de la tesis del declive. Leer los capítulos sobre guerra junto con Braumoeller.
- Richardson, L. F. (1948). *Variation of the Frequency of Fatal Quarrels with Magnitude*. Journal of the American Statistical Association. — Formulación original de la regularidad. Leer el planteamiento y las tablas.
- Richardson, L. F. (1960). *Statistics of Deadly Quarrels*. Boxwood Press. — Obra póstuma con datos y reflexión. Leer selecciones sobre inicios de guerras.
- Whigham, T. L. (2002). *The Paraguayan War. Volume 1: Causes and Early Conduct*. University of Nebraska Press. — Historia del mayor episodio interestatal sudamericano. Leer la introducción.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C102 · Medir la guerra: bases de datos y conteo de muertes](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C104 · Guerras civiles: codicia, agravio y oportunidad →](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
