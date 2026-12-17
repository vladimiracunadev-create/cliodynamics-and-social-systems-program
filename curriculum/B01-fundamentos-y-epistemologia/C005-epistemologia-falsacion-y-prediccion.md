<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C004 · Causalidad histórica y mecanismos](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C006 · Ética, enfoque humanista y pluralismo →](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C005 · Epistemología, falsación y predicción

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la evaluación de pronósticos probabilísticos y los riesgos de selección posterior a los datos son materia técnica establecida; hasta dónde puede predecirse la inestabilidad histórica es una cuestión abierta.

![Dos tiradores: uno dispara y pinta la diana después, el otro pinta la diana antes de disparar](../../assets/diagramas/clases/C005.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una trampa muy humana: después de una crisis todos sabemos por qué pasó, pero antes casi nadie la anunció de una forma que pudiera fallar. La clase enseña a convertir una teoría en una apuesta clara y a ponerle nota con honestidad, contando también los errores.
>
> **Piénsalo así.** El lunes todos saben por qué perdió la selección el domingo. El que merece crédito es el que dijo el viernes qué iba a pasar, con suficiente detalle como para haber quedado en ridículo.
>
> **Al terminar vas a poder** escribir una predicción que pueda salir mal, fijar de antemano cómo se va a juzgar y compararla con una apuesta simple.
<!-- /intro -->

## 🏛️ Caso de apertura

En febrero de 2010, *Nature* publicó una carta breve de Peter Turchin. En el contexto de una serie de textos sobre lo que podría deparar la década siguiente, Turchin escribió que la inestabilidad política en Estados Unidos y Europa occidental probablemente aumentaría, con un pico esperable alrededor de 2020, y apoyó la afirmación en la teoría estructural-demográfica y en indicadores como el estancamiento de salarios, la sobreproducción de titulados con aspiraciones de élite y la deuda pública (Turchin, 2010).

Diez años después, Turchin y Andrey Korotayev publicaron una evaluación retrospectiva y concluyeron que la predicción se había cumplido: varias series de manifestaciones antigubernamentales y disturbios mostraban un aumento marcado hacia el final de la década en Estados Unidos y en países europeos (Turchin y Korotayev, 2020). Para muchos lectores, 2020 había sido la confirmación espectacular de una teoría de la historia.

Ponte ahora en el lugar de un epistemólogo poco impresionable y haz la lista de preguntas. ¿Qué se predijo exactamente: el nivel de qué variable, medida por quién? ¿Qué se habría considerado un fallo? Si el pico hubiese llegado en 2016 o en 2027, ¿cuenta? ¿Qué probabilidad se asignaba? ¿Qué habría pronosticado alguien sin teoría alguna, por ejemplo mirando que la polarización ya venía subiendo? ¿Quién eligió, en 2020, las series con las que se evaluó? ¿Cuántos pronósticos sobre la década se publicaron, y cuántos de los fallidos recordamos?

Ninguna de estas preguntas acusa a nadie, y el pronóstico tiene un mérito real y poco común: **se publicó antes, con dirección, lugar, horizonte aproximado y mecanismo**. La mayoría de las teorías de la historia jamás se ha expuesto de esa manera. Al mismo tiempo, un acierto de este tipo puede ser evidencia modesta o fuerte según cómo se contesten las preguntas anteriores. Al final de la clase deberías poder decir cuánto debería moverte, y qué diseño lo habría hecho moverte más. El análisis sustantivo del caso ocupa [C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md).

## 🎯 Propósito

Quizá conoces a alguien que, después de cada partido, te explica con toda seguridad por qué tenía que terminar así. Nunca se equivoca, y justamente por eso no sabes si entiende de fútbol. Con las teorías sobre la historia pasa lo mismo: después de una crisis es facilísimo explicar por qué ocurrió, de modo que **poder explicarla dice muy poco sobre lo buena que es la teoría con la que la explicas**. Lo que informa es haber dicho algo antes, en términos que pudieran salir mal.

En esta clase vas a aprender a **convertir una idea teórica en una apuesta y a ponerle nota con honestidad**. Parece sencillo y esconde varias trampas. Hay una manera de contar aciertos en la que gana quien anuncia rebeliones en todas partes, y la vas a desarmar con diez provincias y una cuenta que se hace a mano. Hay una manera de buscar en la que cien indicadores hechos de puro ruido te regalan uno que parece profético, y la vas a ver ocurrir en tu computador. Y está el problema de qué hacer cuando la apuesta falla, porque ninguna teoría llega sola ante los datos: llega con indicadores, fuentes y supuestos a los que siempre se les puede echar la culpa.

Queda la objeción que atraviesa todo el bloque. Del siglo XVII ya sabemos cómo terminó. ¿Se puede poner a prueba una teoría contra un final conocido? Se puede, con condiciones, y la clave va a estar en distinguir lo que el investigador tuvo la oportunidad de ajustar de lo que no.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Exponer** el criterio de falsabilidad de Popper, la objeción de Duhem y Quine y la respuesta de Lakatos.
2. **Distinguir** explicación ex post, retrodicción, predicción fuera de muestra y pronóstico registrado.
3. **Transformar** una afirmación vaga en una predicción con variable, unidad, horizonte, probabilidad y regla de resolución.
4. **Calcular** el puntaje de Brier y un índice de destreza frente a una línea base.
5. **Demostrar con código** cómo la selección del mejor entre muchos predictores produce aciertos aparentes.
6. **Evaluar** críticamente un pronóstico cliodinámico publicado, incluidos sus grados de libertad en la resolución.
7. **Redactar** un preregistro breve para un análisis histórico.

**Prerrequisitos:** [C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) a [C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md). Aritmética con fracciones y decimales. La validación temporal se profundiza en [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) y la fuga de información en [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md).

## 🧩 Conceptos clave

**Falsabilidad.** Una hipótesis es falsable cuando prohíbe algo, es decir, cuando puedes nombrar un hallazgo que la dejaría mal. «Si la recaudación por habitante cae veinte años seguidos, habrá más guerras civiles en la década siguiente» lo es: bastaría con que no las hubiera. «Toda sociedad entra en crisis cuando sus tensiones superan su capacidad de absorberlas» suena profundo y no lo es, porque si hubo crisis las tensiones superaron la capacidad y si no la hubo, no la superaron. La prueba es intentar escribir, antes de mirar, el resultado que te haría retroceder.

**Supuesto auxiliar.** Para sacar una predicción de una teoría siempre hay que añadirle cosas: que este indicador mide el salario, que esta fuente registró las revueltas, que la provincia no recibía ayuda de fuera. Cada uno de esos añadidos es un supuesto auxiliar, y son los primeros sospechosos cuando la predicción falla. Se reconocen negándolos: si al quitar la premisa la teoría ya no predice eso, era auxiliar. Si al quitarla todo se predice igual, era decoración, y no vale culparla después.

**Retrodicción.** Es predecir hacia atrás: deducir de la teoría algo que ocurrió en el pasado y que *no usaste para construirla*. Todo depende de esa segunda mitad. Si armas tu teoría con Inglaterra y Francia y luego aciertas lo que pasó en Suecia sin haber mirado sus datos, retrodijiste. Si armas tu teoría estudiando la guerra civil inglesa y después anuncias que «retrodice» la guerra civil inglesa, solo comprobaste que te acuerdas de ella.

**Pronóstico registrado.** Es una apuesta sobre algo que aún no se sabe, dejada por escrito, con fecha y con la manera en que se decidirá quién acertó. «Le doy 30 % a que haya un golpe de Estado en este país antes de fines de 2030, según lo cuente esta base de datos» lo tiene todo: variable, fuente, plazo y probabilidad. «Se avecinan tiempos turbulentos» no registra nada, y por eso se cumplirá siempre.

**Regla de puntuación propia.** Es una manera de poner nota a pronósticos con probabilidades en la que te conviene decir lo que de verdad crees. La más usada es la de Glenn Brier (Brier, 1950): se toma la distancia entre lo que dijiste y lo que pasó (1 si ocurrió, 0 si no) y se eleva al cuadrado. Si dijiste 0,9 y ocurrió, pagas 0,01; si dijiste 0,9 y no ocurrió, pagas 0,81. Menos es mejor. Compárala con la regla ingenua de contar cuántas crisis anunciaste: esa premia a quien grita crisis todos los años.

**Grados de libertad del investigador.** Son todas las decisiones que puedes tomar después de haber visto los datos: qué indicador usar, desde qué año empezar, qué caso dejar fuera, qué contar como acierto. Cada una parece razonable por separado, y juntas dan margen para encontrar casi cualquier cosa, como el tirador que dispara contra una pared y dibuja la diana después. La manera de reconocerlos es hacer la lista y preguntar, de cada decisión, si estaba fijada de antemano.

## 📖 Desarrollo

### Origen intelectual: ¿hay leyes en la historia?

El debate moderno puede abrirse en 1942, con un artículo de Carl Hempel que sostenía que la explicación histórica tiene la misma forma que la explicación en las ciencias naturales: se deduce el suceso de leyes generales más condiciones iniciales, y cuando los historiadores parecen no usar leyes es porque ofrecen esbozos de explicación con leyes implícitas (Hempel, 1942). Una consecuencia incómoda del modelo es la simetría entre explicar y predecir: si las premisas explican el suceso después, habrían permitido predecirlo antes. Una «explicación» histórica que jamás habría permitido anticipar nada queda bajo sospecha.

Karl Popper aceptaba que los historiadores usan regularidades triviales, pero negaba rotundamente que existan leyes del *desarrollo* histórico global. Su ataque al historicismo sostiene, entre otras cosas, que el curso de la historia depende del crecimiento del conocimiento humano y que no podemos predecir hoy lo que solo sabremos mañana; las tendencias, además, no son leyes, porque dependen de condiciones que pueden dejar de darse (Popper, 1957). La objeción sigue siendo la mejor vacuna contra la versión grandilocuente de la cliodinámica, y es compatible con su versión modesta, la que hace afirmaciones condicionales sobre riesgos.

### El mecanismo de la prueba: conjeturas, auxiliares y programas

La propuesta positiva de Popper es conocida. Ninguna cantidad de casos favorables verifica un enunciado universal, pero un caso contrario bien establecido lo contradice; de ahí que el rasgo de una teoría científica sea exponerse a refutación, y que sean preferibles las teorías que prohíben más (Popper, 1959).

La dificultad es que las teorías no se prueban solas. W. V. O. Quine, desarrollando una idea que venía de Pierre Duhem, argumentó que nuestros enunciados se enfrentan a la experiencia como un cuerpo corporativo, de modo que ante una observación adversa siempre hay más de un enunciado que puede revisarse (Quine, 1951). En cliodinámica esto es la vida diaria. Si un índice de presión estructural no anticipa una guerra civil, puede ser falsa la teoría, pero también puede estar mal el indicador de salario, mal fechado el conflicto, fuera de alcance el caso o ausente una condición moderadora.

Imre Lakatos propuso una salida que no renuncia a evaluar. La unidad de evaluación sería el programa de investigación, con un núcleo que se protege y un cinturón de hipótesis auxiliares que se modifica. Modificar es legítimo; la cuestión es si las modificaciones son **progresivas**, es decir, si predicen hechos nuevos y algunos se corroboran, o **degenerativas**, si se limitan a absorber anomalías ya conocidas (Lakatos, 1978). El criterio traduce bien a una regla de trabajo, resumida en el diagrama.

```mermaid
flowchart TD
    A["Teoría más auxiliares"] --> B["Predicción registrada con horizonte y probabilidad"]
    B --> C["Llega el resultado"]
    C --> D{"¿Coincide con lo apostado?"}
    D -->|Sí| E["Comparar con línea base y sumar al historial"]
    D -->|No| F{"¿Qué se revisa?"}
    F --> G["Medición o fuente, con razón independiente"]
    F --> H["Alcance o auxiliar"]
    F --> I["Núcleo de la teoría"]
    G --> J{"¿La versión revisada predice algo nuevo?"}
    H --> J
    J -->|"Sí, y se corrobora"| K["Cambio progresivo"]
    J -->|No| L["Cambio degenerativo"]
    I --> M["Nueva teoría, nuevo historial"]
    K --> B
```

Lo importante del diagrama es la flecha que vuelve arriba: una teoría corregida tras un fallo no hereda los aciertos que obtendría sobre el dato que la obligó a corregirse. Tiene que volver a apostar.

### Medición: cómo se puntúa un pronóstico

Supón que cada año asignas una probabilidad $p_t$ a que un país sufra un golpe de Estado y que después anotas qué pasó, $y_t$, que vale 1 si hubo golpe y 0 si no. El puntaje de Brier es el promedio de lo que pagaste cada año, es decir, del error al cuadrado (la $\sum$ solo dice «suma todos los años» y $N$ es cuántos fueron):

$$
BS=\frac{1}{N}\sum_{t=1}^{N}(p_t-y_t)^2 ,
$$

con 0 para el pronóstico perfecto. Tiene la propiedad de ser propio: si crees que la probabilidad es 0,2, declarar 0,2 minimiza tu penalización esperada, y exagerar a 0,6 para «no perderte» el golpe la empeora (Brier, 1950).

Un puntaje aislado dice poco, porque depende de lo raro que sea el evento. Predecir 0,01 cada año para un suceso que ocurre una vez por siglo da un Brier excelente sin saber nada. Por eso se compara con una línea base, habitualmente la frecuencia histórica $\bar y$, mediante un índice de destreza:

$$
BSS = 1-\frac{BS}{BS_{\text{base}}},
$$

que vale 1 con pronósticos perfectos, 0 si se iguala a la línea base y es negativo si se hace peor.

Conviene separar además dos virtudes. Un pronosticador está **calibrado** si, entre las ocasiones en que dijo 30 %, el suceso ocurrió cerca del 30 % de las veces. Tiene **resolución** o poder discriminante si asigna probabilidades altas a unas ocasiones y bajas a otras, y acierta en la separación. Quien declara siempre la tasa base está perfectamente calibrado y carece de toda resolución.

La evidencia empírica sobre pronóstico político recomienda humildad. Philip Tetlock reunió durante años predicciones de expertos sobre asuntos políticos y económicos, las puntuó con métodos de este tipo y encontró que con frecuencia apenas superaban reglas simples, que la confianza excedía a la precisión y que el estilo de razonamiento importaba más que las credenciales (Tetlock, 2005). En la predicción de guerras civiles, Michael Ward, Brian Greenhill y Kristin Bakke mostraron que variables estadísticamente significativas en modelos influyentes aportaban muy poco a la capacidad de predecir fuera de muestra (Ward et al., 2010).

### Variantes: explicar, retrodecir, predecir

Sería un error concluir que solo vale predecir el futuro. Galit Shmueli ha argumentado que explicar y predecir son objetivos distintos, que conducen a modelos, métricas y decisiones diferentes, y que confundirlos daña a ambos: un modelo correcto causalmente puede predecir peor que uno más simple, y uno con gran capacidad predictiva puede no decir nada sobre causas (Shmueli, 2010).

Para trabajo histórico resulta útil una escala de cuatro peldaños, ordenados por cuánto pudo ajustar el investigador. En el primero está la **explicación ex post**: teoría y caso se ajustan mutuamente. Sirve para generar hipótesis y para comprobar coherencia. En el segundo, la **retrodicción fuera de muestra**: una teoría fijada con ciertos casos se aplica a otros, o a otros periodos, cuyos datos no se miraron. En el tercero, la **predicción sobre datos aún no recolectados** acerca del pasado: antes de codificar una región o de abrir un archivo, se registra qué se espera encontrar. Este peldaño está muy infrautilizado y es el más prometedor para la cliodinámica, porque el pasado contiene una enorme cantidad de futuro epistemológico. En el cuarto, el **pronóstico registrado** sobre lo que aún no ha ocurrido.

La crisis del XVII puede trabajarse en el segundo y el tercer peldaño. Goldstone desarrolló la teoría estructural-demográfica con Inglaterra, Francia, el Imperio otomano y China a la vista (Goldstone, 1991); aplicarla con indicadores fijados de antemano a unidades que no entraron en su construcción, o a series que se codifiquen después de registrar la expectativa, sería una prueba de otra categoría que volver a narrar Inglaterra.

### Frontera: caminos que se bifurcan, preregistro y reflexividad

El enemigo práctico de todo lo anterior es la flexibilidad no declarada. Andrew Gelman y Eric Loken la describieron con la imagen del jardín de senderos que se bifurcan: incluso un investigador que ejecuta un solo análisis puede haberlo elegido, entre muchos posibles, en función de cómo venían los datos, y eso basta para invalidar la interpretación habitual de su resultado (Gelman y Loken, 2014). En un panel histórico, donde pueden elegirse indicadores, retardos, ventanas, umbrales de crisis y casos excluidos, el jardín es un bosque.

La respuesta institucional más difundida es el preregistro: fijar hipótesis, datos y plan de análisis antes de observar el resultado, para separar lo confirmatorio de lo exploratorio (Nosek et al., 2018). Para la investigación histórica requiere adaptaciones, porque los datos suelen existir y el investigador suele conocer la historia general. Aun así pueden preregistrarse reglas de codificación, criterios de inclusión, la definición del evento y el análisis principal, y puede cegarse a los codificadores respecto de la variable de resultado.

Queda una dificultad específica de las ciencias sociales: la **reflexividad**. Un pronóstico público de crisis puede alterar la conducta de quienes lo leen, provocando reformas que lo desmientan o expectativas que lo cumplan. Esto no vuelve imposible la evaluación, pero introduce casos en que un fallo aparente es un éxito preventivo y abre, con ello, una coartada peligrosa: si todo fallo puede atribuirse a que la advertencia fue escuchada, el pronóstico deja de prohibir nada. La única salida es especificar de antemano el pronóstico condicional, con la intervención que lo anularía y cómo se verificaría que ocurrió.

## 🧮 Ejemplo trabajado

![Matriz de probabilidades de tres pronosticadores para diez provincias ficticias y su puntaje de Brier](../../assets/diagramas/clases/C005-ejemplo.svg)

Tres pronosticadores evalúan diez provincias **ficticias** de un imperio imaginario. Antes de conocer lo ocurrido en la década, cada uno declaró la probabilidad de que la provincia sufriera una rebelión mayor. Todos los números son inventados.

**Paso 1. Apuestas y resultados.**

| Provincia | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Rebelión ($y$) | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |
| Alarmista | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 |
| Tasa base | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 |
| Modelo | 0,1 | 0,2 | 0,7 | 0,2 | 0,1 | 0,3 | 0,6 | 0,2 | 0,5 | 0,1 |

La «tasa base» declara para todas la frecuencia histórica del imperio, que suponemos de 0,3 y conocida de antemano.

**Paso 2. La métrica engañosa.** Si preguntamos cuántas rebeliones fueron anunciadas con probabilidad superior a 0,5, el alarmista obtiene 3 de 3, un acierto del 100 %. El modelo obtiene 2 de 3, porque en la provincia 9 dijo exactamente 0,5. La tasa base obtiene 0 de 3. Con esta métrica, el mejor es quien no distingue ninguna provincia de ninguna otra. Las siete falsas alarmas del alarmista han desaparecido de la cuenta.

**Paso 3. Puntaje de Brier.** Para el alarmista hay siete errores de $0{,}9^2$ y tres de $0{,}1^2$:

$$
BS_A=\frac{7(0{,}81)+3(0{,}01)}{10}=0{,}570 .
$$

Para la tasa base, siete errores de $0{,}3^2$ y tres de $0{,}7^2$:

$$
BS_B=\frac{7(0{,}09)+3(0{,}49)}{10}=0{,}210 .
$$

Para el modelo, los diez errores cuadráticos son 0,01; 0,04; 0,09; 0,04; 0,01; 0,09; 0,16; 0,04; 0,25; 0,01, que suman 0,74:

$$
BS_M=0{,}074 .
$$

**Paso 4. Destreza frente a la base.** Para el alarmista, $BSS_A = 1-0{,}570/0{,}210\approx -1{,}71$: mucho peor que no saber nada salvo la frecuencia. Para el modelo, $BSS_M = 1-0{,}074/0{,}210\approx 0{,}65$: elimina cerca de dos tercios del error de la base.

**Paso 5. Preguntar por la fragilidad.** Con diez casos y tres sucesos, una sola provincia pesa mucho. Supón que la provincia 6, a la que el modelo dio 0,3, hubiese tenido una rebelión por un motivo fortuito. El error de esa celda pasaría de 0,09 a 0,49 y el Brier del modelo de 0,074 a 0,114; la base, recalculada con su 0,3 declarado, pasaría a 0,250, y la destreza bajaría a $1-0{,}114/0{,}250\approx0{,}54$. Sigue siendo apreciable, pero un par de accidentes más la llevaría a un terreno indistinguible de la suerte.

**Paso 6. Redactar.** «En diez provincias ficticias y con apuestas registradas antes de conocer los resultados, el modelo obtuvo un puntaje de Brier de 0,074 frente a 0,210 de la tasa base. La muestra contiene solo tres rebeliones, de modo que la estimación de destreza es imprecisa. Si el modelo hubiese sido elegido entre varios después de ver estas diez provincias, la comparación carecería de valor confirmatorio». La última frase es la que la sección siguiente convierte en experimento.

## 💻 Práctica en código

El programa simula a un investigador con un defecto muy humano. Dispone de 40 sociedades, la mitad de las cuales sufrió una crisis por puro sorteo, y de una batería de indicadores candidatos que son **ruido sin relación alguna con las crisis**. Prueba todos, se queda con el que mejor clasifica y lo publica. Después el programa evalúa ese mismo indicador en sociedades nuevas. El ejercicio se repite muchas veces para distintos tamaños de batería.

```python
import random

def exactitud(x, y):
    # mejor de las dos reglas: "crisis si x>0" o "crisis si x<=0"
    a = sum((v > 0) == c for v, c in zip(x, y)) / len(y)
    return (a, True) if a >= 0.5 else (1 - a, False)

def experimento(rng, k, n=40):
    y = [rng.random() < 0.5 for _ in range(n)]
    mejor, signo = 0.0, True
    for _ in range(k):
        x = [rng.gauss(0, 1) for _ in range(n)]
        e, s = exactitud(x, y)
        if e > mejor:
            mejor, signo = e, s
    # sociedades nuevas: el indicador elegido sigue siendo ruido
    y2 = [rng.random() < 0.5 for _ in range(n)]
    x2 = [rng.gauss(0, 1) for _ in range(n)]
    fuera = sum(((v > 0) == signo) == c for v, c in zip(x2, y2)) / n
    return mejor, fuera

rng = random.Random(5)
R = 600
print(f"{'indicadores':>11s} {'acierto publicado':>18s} {'acierto en nuevas':>18s} {'>= 70 %':>8s}")
for k in (1, 5, 20, 100):
    res = [experimento(rng, k) for _ in range(R)]
    dentro = sum(r[0] for r in res) / R
    fuera = sum(r[1] for r in res) / R
    notable = sum(r[0] >= 0.70 for r in res) / R
    print(f"{k:11d} {100 * dentro:17.1f}% {100 * fuera:17.1f}% {100 * notable:7.1f}%")
```

La columna central sube con el número de indicadores probados: cuanto más busca el investigador, mejor parece su hallazgo. La tercera columna permanece alrededor del 50 % en todas las filas, porque en sociedades nuevas el indicador vale lo que una moneda. La última columna da la fracción de investigadores que obtendrían un acierto de 70 % o más, una cifra que sonaría muy bien en un resumen: es pequeña cuando se prueba un solo indicador y se vuelve habitual cuando se prueban cien.

Obsérvese que nadie ha falsificado nada y que cada cálculo individual es correcto. El problema está en el procedimiento completo, del cual el artículo publicado muestra solo la última etapa. Dos extensiones son instructivas. Sube `n` de 40 a 400 y comprueba cuánto se reduce el acierto espurio. Después haz que uno de los indicadores tenga una relación verdadera débil con la crisis y mide con qué frecuencia la búsqueda lo elige a él en lugar de a un impostor afortunado.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas de las que podemos estar muy seguros. La primera es que ajustar mirando hacia atrás hace parecer mejor a una teoría de lo que es, siempre que hubo libertad para elegir variables, casos o qué contar como éxito. Es matemática, la viste en la simulación y está documentada en varias disciplinas. La segunda se desprende de ella: un pronóstico con probabilidades hay que puntuarlo con una regla propia y compararlo con lo que habría dicho alguien sin teoría.

Bastante seguros, aunque con menos generalidad, estamos de que un factor «estadísticamente significativo» en un modelo explicativo puede servir muy poco para predecir. Lo mostraron Ward y coautores con modelos influyentes de guerra civil, que es un terreno casi idéntico al nuestro (Ward et al., 2010). Con más cautela se puede decir que el *riesgo* de inestabilidad política a plazos cortos se anticipa algo mejor que con la tasa base global. Pero conviene mirar de dónde sale esa capacidad: en buena parte, de predictores poco glamorosos como haber tenido conflicto hace poco, el ingreso y el tipo de régimen, que no prueban ninguna teoría general de la historia.

Cuánto apoya el pronóstico para 2020 a la teoría estructural-demográfica es una discusión abierta, y es un buen ejercicio sostener las dos listas en la cabeza. A su favor: fue público, fue anterior, tenía dirección y tenía mecanismo. En contra de leerlo como una confirmación fuerte: es esencialmente un caso, no traía probabilidad ni una regla cerrada para decidir el resultado, lo evaluó uno de sus autores con series elegidas después y competía con gente sin teoría que también esperaba turbulencia. Las dos listas son verdaderas a la vez. Abierta está también la cuestión filosófica de fondo, si basta la falsabilidad para separar ciencia de lo que no lo es: Quine muestra que ninguna refutación es automática (Quine, 1951), y Lakatos traslada el juicio al historial de un programa, con el inconveniente de que un programa puede parecer agotado durante años y después recuperarse (Lakatos, 1978).

Lo que no se sigue de nada de esto: que una teoría incapaz de predecir fechas sea inútil, que un modelo que predice bien haya encontrado las causas o que el fracaso de un indicador hunda por sí solo a la teoría que lo inspiró. Tampoco se sigue la versión más fuerte de Popper. Que no se pueda predecir el curso entero de la historia no impide estimar un riesgo bajo ciertas condiciones, del mismo modo que no saber cuándo temblará no impide saber qué edificios se van a caer.

## 🌎 Desde Chile y América Latina

América Latina es, para un epistemólogo de la predicción, un terreno a la vez fértil y aleccionador. Fértil porque ofrece muchos sucesos comparables —golpes, crisis de deuda, hiperinflaciones, olas de protesta— en países con trayectorias documentadas. Aleccionador porque algunas de sus crisis más importantes fueron acompañadas por diagnósticos previos de estabilidad.

El estallido social chileno de octubre de 2019 es el ejemplo que todo estudiante chileno tiene a mano. En los años anteriores existían diagnósticos serios de malestar, desigualdad y desafección política; el informe del PNUD sobre desigualdades en Chile, publicado en 2017, es uno de ellos (PNUD, 2017). Después de octubre, esos textos fueron releídos como anuncios. La pregunta epistemológica es precisa: **¿qué probabilidad de un estallido de esa magnitud, en un horizonte de tres años, implicaba cada diagnóstico antes de que ocurriera?** Un diagnóstico de condiciones estructurales puede ser correcto y, al mismo tiempo, haber sido compatible con otra década entera de calma. Acreditarle la predicción del suceso confunde el primer peldaño de la escala con el cuarto.

El mismo cuidado vale hacia atrás. Las explicaciones de la guerra civil chilena de 1891 o de la crisis que desemboca en 1973 se han escrito conociendo el desenlace, con archivos leídos a su luz. Un ejercicio de tercer peldaño sería factible: registrar qué predice una teoría determinada para series fiscales, parlamentarias o de prensa de décadas aún no codificadas, con la regla de evaluación escrita, y codificarlas después. Las estadísticas históricas disponibles para el país abaratan parte de ese trabajo (Díaz et al., 2016). Para estudiantes de la región hay además una ventaja comparativa: conocen archivos que no entraron en la construcción de las teorías dominantes, que es exactamente lo que una prueba fuera de muestra necesita.

## 🛠️ Taller y ejercicios

**Taller: un preregistro histórico.** Elige una hipótesis sobre un periodo y lugar para el que exista una fuente que **todavía no hayas examinado**. Antes de abrirla, redacta un preregistro de dos páginas (el documento donde dejas por escrito qué vas a buscar y qué contará como acierto) con: hipótesis y mecanismo; fuente y regla de codificación; definición del evento; probabilidad que asignas al resultado esperado; análisis principal; línea base; resultado que te haría abandonar la hipótesis; resultado que te haría solo restringir su alcance. Cuando lo tengas, ponte en tu contra: encuentra tres maneras en que podrías declarar éxito aunque los datos salieran mal y cierra cada una con una cláusula nueva. Fecha la versión final, y solo entonces abre la fuente. Si lo haces con otras personas, pídele a alguna que busque esas tres salidas por ti.

**Ejercicio 1 (básico).** Ordena de menos a más falsable: (a) «los imperios caen»; (b) «los imperios agrarios con ingresos fiscales per cápita en descenso durante veinte años tienen mayor frecuencia de guerra civil en la década siguiente que los que no»; (c) «los imperios caen cuando pierden su vitalidad».

<details>
<summary>Solución</summary>

(c) es la menos falsable, porque «vitalidad» carece de medida independiente y puede inferirse de la caída. (a) prohíbe poco sin un horizonte: ningún imperio que aún exista la contradice. (b) es la más falsable: especifica población, predictor, ventana, resultado y comparación, de modo que una muestra en que las frecuencias fuesen iguales o inversas contaría en contra.

</details>

**Ejercicio 2 (básico-intermedio).** Un pronosticador asigna 0,8, 0,1, 0,4 y 0,1 a cuatro golpes de Estado posibles. Ocurrieron el primero y el tercero. Calcula su Brier y su destreza frente a declarar 0,5 siempre.

<details>
<summary>Solución</summary>

Errores cuadráticos: $0{,}04$, $0{,}01$, $0{,}36$ y $0{,}01$; suman $0{,}42$ y dan $BS=0{,}105$. Declarar 0,5 siempre da $0{,}25$. La destreza es $1-0{,}105/0{,}25=0{,}58$. Con cuatro casos, la cifra es anecdótica.

</details>

**Ejercicio 3 (intermedio).** Demuestra que, si crees que un suceso tiene probabilidad $q$, la declaración $p$ que minimiza tu Brier esperado es $p=q$.

<details>
<summary>Solución</summary>

La penalización esperada es

$$
f(p)=q(p-1)^2+(1-q)p^2 = p^2-2qp+q .
$$

Su derivada es $2p-2q$, que se anula en $p=q$, y la segunda derivada es positiva, de modo que es un mínimo. Cualquier exageración en una u otra dirección aumenta la penalización esperada en $(p-q)^2$.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una teoría predijo un aumento de rebeliones en una región que permaneció en calma. Sus defensores proponen tres reparaciones: (a) la región recibió un subsidio externo que alivió la presión fiscal; (b) la presión estaba latente; (c) la teoría solo vale para Estados sin frontera militar activa. Evalúa cada una con el criterio de Lakatos.

<details>
<summary>Solución</summary>

(a) Puede ser progresiva: implica que otras regiones subsidiadas deberían mostrar calma y que la interrupción del subsidio debería ir seguida de conflicto, predicciones nuevas y comprobables. (b) Es degenerativa tal como se enuncia: «latente» absorbe el fallo sin añadir observación alguna; mejoraría si incluyera un indicador independiente de latencia y un plazo. (c) Es intermedia: restringe el alcance de modo verificable, pero parece diseñada alrededor del caso; adquiere valor solo si se prueba después en otros Estados con y sin frontera activa.

</details>

**Ejercicio 5 (avanzado).** Reescribe el pronóstico de Turchin de 2010 como un pronóstico registrado completo para un solo país, de modo que dos árbitros independientes llegasen en 2021 al mismo veredicto. Indica qué decisiones tuviste que inventar.

<details>
<summary>Solución</summary>

Una versión posible: «Para Estados Unidos, la media de 2018–2022 del número anual de manifestaciones antigubernamentales violentas por millón de habitantes, según una base de eventos designada en 2010 y con su regla de codificación congelada, será superior a la media de 2003–2007 en al menos un 50 %. Probabilidad: 0,7. Línea base: extrapolación lineal de 1995–2009». Hubo que inventar la variable, la fuente, la ventana, el umbral, la probabilidad y la línea base, y como la ventana se cierra en 2022 el veredicto llegaría algo después de 2021. Esa lista de invenciones mide la distancia entre un pronóstico direccional con mecanismo y uno puntuable. Otras reescrituras razonables podrían dar veredictos distintos.

</details>

## ⚠️ Errores frecuentes

**Contar solo los aciertos.** Un historial se evalúa completo, con falsas alarmas y con los pronósticos que envejecieron mal. Seleccionar el acierto memorable es la versión longitudinal de probar cien indicadores.

**Puntuar sin línea base.** «Acertó el 85 % de los años» impresiona hasta que se sabe que no hubo crisis en el 90 % de ellos.

**Dejar abierta la regla de resolución.** Si qué cuenta como «inestabilidad» se decide cuando ya se conoce la década, el veredicto contiene la decisión.

**Llamar predicción a la retrodicción dentro de muestra.** Que un modelo reproduzca los casos con los que fue construido informa sobre su flexibilidad, además de sobre su acierto.

**Tomar un fallo por refutación instantánea.** Antes de abandonar el núcleo hay que examinar medición y auxiliares. La disciplina está en que la reparación elegida arriesgue algo nuevo.

**Acreditar a un diagnóstico la predicción de un suceso.** Haber descrito condiciones de malestar y haber asignado una probabilidad alta a un estallido en un plazo son afirmaciones muy distintas.

## ✅ Autoevaluación y rúbrica

Acabas de aprender a desconfiar de los aciertos, incluidos los tuyos. Apuesta ahora a que puedes contestar esto sin mirar la clase, escríbelo y después puntúate:

1. ¿Qué problema le plantea al falsacionismo la existencia de supuestos auxiliares, y qué propone Lakatos?
2. Ordena los cuatro peldaños de la escala de prueba e indica cuál es más accesible para un tesista de historia.
3. ¿Por qué el alarmista del ejemplo trabajado parecía excelente con una métrica y pésimo con otra?
4. ¿Qué diferencia hay entre calibración y resolución? Da un pronosticador calibrado e inútil.
5. En la práctica, ¿qué columna de la salida corresponde a lo que vería el lector de la revista y cuál a lo que es cierto?
6. ¿Cuánto debería moverte, a ti, el pronóstico para 2020? Indica qué dato adicional te haría moverte más.

El preregistro del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Precisión de la predicción | 25 % | Dirección vaga | Variable, horizonte y umbral | Añade probabilidad y fuente de resolución |
| Condición de fallo | 25 % | Ausente | Un resultado que la contradice | Distingue abandono de restricción de alcance |
| Línea base | 15 % | Ninguna | Tasa base | Línea base fuerte, defendida |
| Control de grados de libertad | 20 % | Análisis abierto | Análisis principal fijado | Cierra las tres vías halladas por el revisor |
| Ceguera respecto del resultado | 15 % | Fuente ya conocida | Fuente no examinada | Codificación cegada o por terceros |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Explicar lo que ya pasó es fácil y por eso prueba poco.
> - Una hipótesis es falsable si hay algún resultado que la dejaría mal parada.
> - La regla para decidir si se acertó se escribe antes de conocer el resultado.
> - Un porcentaje alto de aciertos no impresiona si el evento casi nunca ocurre.
> - El historial se evalúa completo, con falsas alarmas incluidas.
>
> **Si te quedas con una sola idea:** una teoría se gana la confianza por lo que se atrevió a prohibir antes de saber el final.
>
> 💡 **Tip:** Ten presente este ejemplo: decir «hoy no habrá terremoto» acierta casi todos los días y no sirve de nada.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Hempel, C. G. (1942). *The function of general laws in history*. The Journal of Philosophy. — La defensa clásica del modelo nomológico en historia. Leer preguntando qué sería un esbozo de explicación aceptable.
- Popper, K. R. (1957). *The Poverty of Historicism*. Routledge and Kegan Paul. — La objeción más influyente a las leyes del desarrollo histórico. Leer la distinción entre leyes y tendencias.
- Popper, K. R. (1959). *The Logic of Scientific Discovery*. Hutchinson. — Falsabilidad y contenido empírico. Empezar por los capítulos iniciales.
- Quine, W. V. O. (1951). *Two dogmas of empiricism*. The Philosophical Review. — Origen de la formulación holista moderna. Leer la sección final.
- Lakatos, I. (1978). *The Methodology of Scientific Research Programmes*. Cambridge University Press. — Programas progresivos y degenerativos. Ir al ensayo sobre falsación y metodología.
- Brier, G. W. (1950). *Verification of forecasts expressed in terms of probability*. Monthly Weather Review. — Tres páginas que fundan la puntuación usada en la clase. Leer entero.
- Tetlock, P. E. (2005). *Expert Political Judgment: How Good Is It? How Can We Know?*. Princeton University Press. — Evidencia sobre pronóstico experto. Leer los capítulos de método y las defensas que ensayan los expertos cuando fallan.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Significación frente a capacidad predictiva. Comparar las tablas dentro y fuera de muestra.
- Shmueli, G. (2010). *To explain or to predict?*. Statistical Science. — Por qué explicar y predecir requieren decisiones distintas. Leer antes de elegir métrica.
- Gelman, A., Loken, E. (2014). *The statistical crisis in science*. American Scientist. — El jardín de senderos que se bifurcan. Leer pensando en un panel histórico.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., et al. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. — Qué es y qué no es preregistrar, incluido el caso de datos existentes. Usar en el taller.
- Turchin, P. (2010). *Political instability may be a contributor in the coming decade*. Nature. — El pronóstico del caso de apertura. Leer anotando qué está fijado y qué no.
- Turchin, P., Korotayev, A. (2020). *The 2010 structural-demographic forecast for the 2010–2020 decade: A retrospective assessment*. PLoS ONE. — La evaluación de sus autores. Leer preguntando cómo se eligieron las series.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — La teoría y los casos con que se construyó. Útil para definir qué contaría como fuera de muestra.
- PNUD (2017). *Desiguales: Orígenes, cambios y desafíos de la brecha social en Chile*. Uqbar Editores. — Diagnóstico chileno anterior a 2019. Leer preguntando qué probabilidad de estallido implicaba.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras*. Ediciones UC. — Series para diseñar retrodicciones sobre Chile. Consultar la construcción de cada serie antes de preregistrar.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C004 · Causalidad histórica y mecanismos](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C006 · Ética, enfoque humanista y pluralismo →](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
