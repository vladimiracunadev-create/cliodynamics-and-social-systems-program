<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C069 · Proyecto comparativo y modelos rivales](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C071 · Replicación crítica y publicación →](../B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
<!-- /nav -->

# C070 · Escenarios, incertidumbre y comunicación

> **Bloque:** [B12 · Investigación y proyecto integrador](README.md) · **Nivel:** Aplicado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — hay evidencia experimental considerable sobre qué formatos mejoran la comprensión de riesgos e incertidumbre; su traslado a resultados de investigación histórica y a audiencias políticas está menos estudiado.

![La afirmación de 2010 pierde la condición, la probabilidad y el criterio de fallo a medida que se repite](../../assets/diagramas/clases/C070.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué contestas cuando alguien te pregunta «ya, ¿y qué va a pasar?». La clase distingue tres cosas que se suelen mezclar: un pronóstico (le pone probabilidad a algo), un escenario (dice qué pasaría si se cumplen ciertas condiciones) y una proyección (estira un modelo bajo supuestos). Y enseña a comunicar la duda sin esconderla.
>
> **Piénsalo así.** Si le preguntas a un mecánico por tu auto, no es lo mismo «hay harta probabilidad de que falle la batería este invierno», que «si lo dejas un mes parado, no va a partir», que «al ritmo que lo usas, toca cambiar neumáticos el próximo año». Las tres sirven, pero prometen cosas distintas.
>
> **Al terminar vas a poder** distinguir pronóstico, escenario y proyección, y escribir una página para público general en la que la incertidumbre no se pierda.
<!-- /intro -->

## 🏛️ Caso de apertura

En febrero de 2010, la revista *Nature* publicó una carta breve de Peter Turchin. Sostenía que varios indicadores estructurales de Estados Unidos —salarios estancados, desigualdad creciente, sobreproducción de titulados, deuda— apuntaban a que la década que entonces comenzaba, la de 2010 a 2020, sería probablemente un período de inestabilidad creciente en Estados Unidos y Europa occidental (Turchin, 2010). El pronóstico se asociaba a un estallido en torno a 2020. El propio título era cauto, con un *may* en el centro.

Sigue la vida de esa afirmación. En su versión original es algo parecido a una **proyección condicional**: dado un modelo estructural y la continuación de ciertas tendencias, el riesgo de inestabilidad en una ventana de unos diez años es mayor. Repetida en una entrevista, se vuelve un **pronóstico**: habrá inestabilidad alrededor de 2020. En un titular, se vuelve una **profecía fechada**: un científico predijo la crisis. Y después de 2020 y 2021, en no pocas notas de prensa, se vuelve **prueba de la teoría**: la predicción se cumplió.

Cada paso añadió algo que no estaba. El primero quitó la condición. El segundo quitó la probabilidad. El tercero quitó la pregunta de qué habría contado como fallo. Si la década hubiese sido tranquila, ¿la proyección habría quedado refutada o se habría dicho que el riesgo era alto y no se materializó? Si no se fijaron de antemano el indicador, el umbral y la probabilidad, ambas salidas quedan disponibles. [C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md) examina ese pronóstico en detalle; aquí interesa la mecánica de la transformación.

Haz el ejercicio antes de seguir. Reescribe la afirmación de 2010 en una versión que **no pueda sufrir los tres deslizamientos**: con la condición dentro de la misma frase que la conclusión, con un número o un rango de probabilidad y con el resultado que la contaría como equivocada. Compara la longitud de tu versión con la del titular. Esa diferencia de longitud es el problema de esta clase.

## 🎯 Propósito

Si hiciste el ejercicio, tu versión te habrá salido tres o cuatro veces más larga que el titular. Ese es el aprieto: la frase honesta es larga y la que viaja es corta. Y tarde o temprano alguien que no va a leer tu informe, una periodista, un concejal o tu abuela, te va a preguntar: «entonces, ¿qué va a pasar?». Lo que contestes en los treinta segundos siguientes será, para esa persona, tu investigación entera.

En [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) averiguaste cuánto puede tu modelo frente a sus rivales. Ahora hay que decidir qué tipo de frase te permite decir ese resultado. Si evaluaste probabilidades contra lo que ocurrió, quizá puedas pronosticar. Si solo sabes qué hace tu modelo cuando le pones ciertas premisas, tienes escenarios. Si prolongas tendencias manteniendo supuestos, tienes una proyección. Son tres compromisos distintos, y un lector los confundirá salvo que la redacción se lo impida.

Vas a aprender a construir escenarios a partir de un modelo, a mostrar la incertidumbre sin inflarla ni esconderla y a escribir números y gráficos que entienda alguien sin formación estadística. El producto es una sola página sobre tu proyecto. Y la prueba es la más barata y la menos practicada: se la das a alguien, te callas y le preguntas qué entendió. Si te devuelve una afirmación más fuerte que la tuya, la que hay que corregir es la página.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** una afirmación como pronóstico, proyección, escenario o contrafactual.
2. **Construir** un conjunto de escenarios a partir de incertidumbres críticas y un modelo explícito.
3. **Traducir** probabilidades condicionales a frecuencias naturales.
4. **Distinguir** incertidumbre sobre una cantidad e incertidumbre sobre la calidad de la evidencia, y comunicar ambas.
5. **Diseñar** gráficos de incertidumbre que no sugieran más precisión ni más probabilidad de la que hay.
6. **Evaluar** pronósticos propios con una regla de puntuación propia cuando llega el desenlace.
7. **Probar** una pieza de comunicación con lectores reales y corregirla según lo que entendieron.

**Prerrequisitos:** Monte Carlo e incertidumbre ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)), señales de alerta temprana ([C087](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md)), comparación de modelos ([C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md)). Es afín la lectura del pronóstico hecho en 2010 ([C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md)).

## 🧩 Conceptos clave

**Pronóstico.** Es una afirmación sobre lo que va a ocurrir que trae tres cosas pegadas: una probabilidad, un horizonte de tiempo y un criterio para decidir después si se cumplió. La prueba práctica es que, llegada la fecha, dos personas que no se conocen pueden decidir si el evento ocurrió y calificar la probabilidad anunciada. «Se avecinan tiempos turbulentos» no pasa la prueba: no tiene evento, ni plazo, ni probabilidad.

**Escenario.** Es el relato de una trayectoria coherente bajo ciertas premisas, que no dice cuán probables son esas premisas. Se puede escribir siempre con la forma «si P1 y P2, entonces el modelo M produce T», dejando a la vista las premisas y el modelo. El problema típico son tres líneas rotuladas bajo, medio y alto: el lector entiende que la del medio es la más probable, y el escenario se convirtió en un pronóstico encubierto.

**Proyección.** Es seguir un modelo hacia adelante desde el estado actual, suponiendo que ciertas cosas se mantienen. Su virtud es que se puede juzgar de forma justa: si alimentas el modelo con los valores que de hecho tomaron esos supuestos y aun así no reproduce lo ocurrido, el modelo falló. Una proyección demográfica con fecundidad constante, en cambio, no se equivoca porque la fecundidad haya cambiado; lo que falló fue el supuesto, y eso estaba dicho.

**Frecuencia natural.** Es decir un riesgo como cantidad de casos dentro de un grupo concreto, en lugar de como probabilidad: «de cada 100 municipios como este, unos 12 tendrían el problema». Comparada con «la sensibilidad es de 0,83 con una tasa base de 0,04», dice lo mismo, pero casi cualquier lector puede hacer algo con la primera forma y casi ninguno con la segunda.

**Incertidumbre directa e indirecta.** Son dos preguntas distintas sobre una cifra, según la distinción de la revisión de Anne Marthe van der Bles y colaboradores (van der Bles et al., 2019). La directa pregunta cuánto puede variar la cantidad, y se comunica con un rango o una distribución. La indirecta pregunta cuán buena es la evidencia detrás de esa cantidad, y se comunica con una calificación y sus razones. Un intervalo estrecho calculado sobre una fuente dudosa comunica la primera y esconde la segunda.

**Criterio de resolución.** Es la regla, escrita en el momento de emitir un pronóstico, que dirá después si el evento ocurrió: nombra la fuente, el umbral y la fecha. Sin él, el pronóstico se puede salvar siempre. «Consideraremos cumplido el pronóstico si hay una crisis grave» deja para el futuro toda la decisión, y es justo la que hay que tomar antes.

## 📖 Desarrollo

### Qué autoriza cada tipo de evidencia

No toda investigación puede emitir todo tipo de afirmación. Un torneo de modelos como el de [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md), con habilidad demostrada fuera de muestra en muchas unidades, puede sostener **pronósticos probabilísticos a horizonte corto**, dentro del rango de condiciones en que fue evaluado. Un modelo dinámico calibrado con parámetros mal identificados, como los de [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md), puede sostener **escenarios** y algunas proyecciones robustas, y no probabilidades. Un análisis de casos históricos bien documentado puede sostener **contrafactuales argumentados**, con su cadena explícita.

Karl Popper dedicó *The Poverty of Historicism* a combatir la idea de que las ciencias sociales puedan predecir el curso de la historia mediante leyes de desarrollo, distinguiendo esas profecías incondicionales de las predicciones condicionales y acotadas que sí consideraba científicas (Popper, 1957). No hace falta aceptar toda su filosofía para usar su distinción como regla de trabajo: **la condición forma parte de la afirmación y viaja con ella**.

### Construir escenarios

El uso sistemático de escenarios tiene una historia en planificación estratégica. Pierre Wack contó cómo el equipo de Shell los usó antes de la crisis petrolera de 1973, y su lección principal es poco técnica: su valor estaba en cambiar lo que los directivos consideraban posible, obligándolos a pensar qué harían en mundos que habían descartado (Wack, 1985). Peter Schwartz convirtió esa práctica en un método de divulgación amplia (Schwartz, 1991). En investigación sobre cambio climático, la comunidad científica ha desarrollado familias de escenarios que separan explícitamente trayectorias de emisiones, supuestos socioeconómicos y respuestas de los modelos (Moss et al., 2010).

Para un proyecto de investigación basta un procedimiento corto, que el diagrama resume:

```mermaid
flowchart TD
    A[Pregunta de quien decide o de quien lee] --> B[Listar lo que no se sabe]
    B --> C["Separar predeterminado, incierto crítico e incierto menor"]
    C --> D[Elegir dos incertidumbres críticas]
    D --> E["Cruzarlas: cuatro escenarios con nombre descriptivo"]
    E --> F["Correr el modelo en cada uno, con su incertidumbre interna"]
    F --> G[Identificar un indicador temprano por escenario]
    G --> H["Redactar premisas, resultado y qué vigilar"]
    H --> I{"¿Un lector cree que hay uno más probable sin que se haya dicho?"}
    I -->|Sí| J["Revisar nombres, orden y colores"]
    I -->|No| K[Publicar con la etiqueta de condicional]
```

Tres decisiones hacen o deshacen el resultado. **Elegir incertidumbres críticas** significa elegir aquellas que son a la vez muy inciertas y muy influyentes; el análisis de sensibilidad de [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) es la herramienta. **Nombrar descriptivamente** evita que los nombres hagan de probabilidades: «precio del cobre bajo, sin fondo de reserva» informa, «escenario catastrófico» predispone. Y **adjuntar un indicador temprano** convierte al escenario en algo útil: qué se vería en los próximos doce meses si el mundo estuviera yendo hacia allí.

### Cómo se entienden mal

Se sabe bastante sobre cómo se lee mal un escenario. La primera regularidad: **el detalle aumenta la credibilidad y reduce la probabilidad**. Amos Tversky y Daniel Kahneman mostraron que las personas juzgan con frecuencia más probable una conjunción de eventos que uno de sus componentes, cuando la conjunción cuenta una historia más representativa (Tversky y Kahneman, 1983). Un escenario vívido, con devaluación, huelga minera y renuncia ministerial, parecerá más probable que «una crisis fiscal», aunque lógicamente no puede serlo. Quien escribe escenarios está manipulando este resultado, lo quiera o no.

La segunda: **el escenario del medio se lee como pronóstico central**. Con tres opciones ordenadas, el lector asigna la mayor probabilidad a la intermedia. Usar cuatro escenarios cruzados, sin centro, reduce ese efecto.

La tercera: **las palabras de probabilidad no tienen valor estable**. «Posible», «probable» o «no descartable» cubren rangos muy distintos según quién lee. Cuando tienes un número defendible, dalo junto a la palabra.

### Frecuencias naturales

Gerd Gigerenzer y Ulrich Hoffrage mostraron que el desempeño de las personas en problemas de razonamiento bayesiano mejora de manera sustancial cuando la información se presenta como frecuencias naturales en lugar de probabilidades condicionales (Gigerenzer y Hoffrage, 1995). El cálculo de la alarma de [C087](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md) es un ejemplo: «sensibilidad 0,83, falsas alarmas 0,30, tasa base 0,04» se vuelve «de cada 100 ciudades, 4 tendrán disturbios; avisaremos en unas 3 de ellas y también en unas 29 de las 96 que estarán tranquilas».

La receta tiene cuatro pasos: elegir una población redonda, repartirla según la tasa base, aplicar a cada grupo la tasa que le corresponde y leer la respuesta contando. Y una regla de higiene: **mantener la misma población de referencia en todo el texto**. Pasar de «3 de cada 100» a «1 de cada 8» en el párrafo siguiente deshace la ventaja.

### Dos incertidumbres, no una

Imagina dos frases: «entre 10 y 20 mil personas emigraron» y «entre 10 y 20 mil personas emigraron, según una única estimación contemporánea de parte interesada». El rango es idéntico. La confianza que merece no. La literatura revisada por van der Bles y colaboradores insiste en esta doble capa, y para la historia es central, porque con frecuencia la incertidumbre indirecta domina.

Una convención práctica es acompañar cada cifra principal con una calificación de tres niveles y su razón en una línea: **evidencia firme** (varias fuentes independientes concordantes), **evidencia parcial** (una fuente buena o varias con dependencia entre sí), **evidencia débil** (reconstrucción indirecta o fuente única interesada). Las etiquetas de estado de la evidencia que encabezan cada clase de este programa son una versión de la misma idea.

### Gráficos

David Spiegelhalter, Mike Pearson e Ian Short revisaron formas de visualizar incertidumbre sobre el futuro —abanicos, barras, pictogramas, distribuciones— y sus malentendidos habituales (Spiegelhalter et al., 2011). Alberto Cairo ha mostrado con muchos ejemplos cómo un gráfico correcto puede leerse mal por el eje, la escala o la convención (Cairo, 2019). De ambas fuentes salen cinco reglas para este bloque:

1. El título dice qué tipo de afirmación es: «Cuatro escenarios», «Simulación bajo supuestos», «Pronóstico con probabilidad».
2. La línea observada y la simulada se distinguen sin leer la leyenda, y hay una marca donde termina lo observado.
3. Ninguna línea simulada se dibuja más gruesa que las demás si no es más probable.
4. Si hay banda, el pie dice de qué es la banda, con palabras de [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md): el 80 % de las corridas bajo estos supuestos.
5. El gráfico debe entenderse en blanco y negro y por alguien que no distingue rojo de verde: diferencia con forma de línea y rótulos directos.

### Ponerse a prueba

Philip Tetlock siguió durante años miles de predicciones políticas de expertos y encontró que su desempeño promedio era modesto, frecuentemente superado por reglas simples, y que la fama y la confianza no eran buenos indicadores de acierto (Tetlock, 2005). La implicación para un investigador es incómoda y liberadora: si vas a pronosticar, **registra y puntúa**.

Para puntuar necesitas una regla de puntaje propia, es decir, una en la que la mejor estrategia sea decir lo que realmente crees. Tilmann Gneiting y Adrian Raftery dan el tratamiento general (Gneiting y Raftery, 2007); el puntaje de Brier que usaste en [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) es suficiente. Una hoja con veinte pronósticos sobre tu región, fechados, con probabilidad y criterio de resolución, revisada dos años después, enseña más sobre tu propia calibración que cualquier curso.

### La prueba de lectura

El último paso cuesta quince minutos. Entrega tu página a tres personas que no conozcan el proyecto, déjalas leer dos minutos, retira la hoja y hazles cuatro preguntas: ¿qué encontró esta investigación?, ¿qué va a pasar?, ¿qué tan seguro está el autor?, ¿qué no sabe? Anota las respuestas textuales. Si alguien contesta a la segunda pregunta con una afirmación incondicional y tu página contenía escenarios, **la página está mal**, por correcta que sea cada una de sus frases. Se corrige y se vuelve a probar con otras tres personas.

## 🧮 Ejemplo trabajado

![Matriz de cuatro escenarios para las reservas de salud de una comuna minera](../../assets/diagramas/clases/C070-ejemplo.svg)

Un concejo municipal **ficticio**, en una comuna minera, pide una página sobre la pregunta: ¿puede el municipio sostener su programa de salud primaria en los próximos cinco años? Todas las cifras son inventadas. Partimos de un modelo de reservas como el de [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md).

**Paso 1. Separar lo predeterminado de lo incierto.** Predeterminado, a efectos prácticos: la población mayor de 65 años crecerá, porque esas personas ya viven en la comuna. Incierto menor: inflación de insumos. Incierto crítico, según el análisis de sensibilidad: la transferencia ligada a la actividad minera y la renovación de un convenio con el servicio de salud.

**Paso 2. Cruzar las dos incertidumbres críticas.**

| | Convenio se renueva | Convenio no se renueva |
|---|---|---|
| **Transferencia minera se mantiene** | A. Reservas suben de 800 a 1.050 millones | B. Reservas bajan de 800 a 300 millones |
| **Transferencia minera cae 30 %** | C. Reservas bajan de 800 a 450 millones | D. Reservas se agotan en el año 4 |

**Paso 3. Añadir la incertidumbre interna.** Cada escenario se corre mil veces variando costos e inflación. En el escenario C, por ejemplo, 8 de cada 10 corridas terminan el quinto año con reservas entre unos 320 y 570 millones. En el D, 9 de cada 10 agotan las reservas entre los años 3 y 5.

**Paso 4. Asignar indicadores tempranos.** Para B y D, la señal es que el borrador de presupuesto regional del próximo año excluya el convenio; se conoce en octubre. Para C y D, que la producción de la faena principal caiga dos trimestres seguidos; se conoce con tres meses de retraso.

**Paso 5. Calificar la evidencia.** Gasto en salud: firme, cuentas municipales auditadas. Relación entre actividad minera y transferencia: parcial, estimada con nueve años de datos. Probabilidad de renovación del convenio: **no estimada**; depende de una decisión política sobre la que no hay base para poner un número.

**Paso 6. Primera redacción, rechazada.** «El escenario base (C) proyecta una reducción moderada de reservas, mientras que en el escenario pesimista (D) existe riesgo de insolvencia y en el optimista (A), holgura.» En la prueba de lectura, dos de tres personas contestaron que el estudio predecía C. La palabra «base» hizo de probabilidad, y B desapareció.

**Paso 7. Segunda redacción, la que se entrega.**

> **¿Puede la comuna sostener su programa de salud por cinco años?**
> Depende sobre todo de dos cosas: si se renueva el convenio de salud y si se mantiene la transferencia minera. No sabemos cuál de estos cuatro casos ocurrirá.
> - Con convenio y con minería: sí, y sobran recursos.
> - Con convenio y sin parte de la minería: sí, gastando cerca de la mitad de las reservas.
> - Sin convenio y con minería: sí, pero quedarían pocas reservas al quinto año.
> - Sin convenio y sin parte de la minería: no. El dinero se acabaría hacia el cuarto año. En 9 de cada 10 variantes que probamos, se acaba entre el tercero y el quinto.
> **Qué mirar este año:** el presupuesto regional en octubre y la producción de la faena cada trimestre.
> **Qué no sabemos:** la probabilidad de que se renueve el convenio. Este estudio no la estima.

**Paso 8. Volver a probar.** Con la segunda versión, las tres personas nuevas contestaron «depende» a la pregunta de qué va a pasar y nombraron el convenio. Una no recordaba los indicadores, que se movieron a un recuadro. Esa es la versión final, con un apéndice técnico de dos páginas para quien lo pida.

## 💻 Práctica en código

El programa genera los cuatro escenarios del ejemplo con incertidumbre interna y produce directamente el texto en frecuencias naturales. Parámetros **sintéticos**, solo biblioteca estándar. La última parte puntúa dos colecciones ficticias de pronósticos ya resueltos.

```python
import random

def simular(rng, convenio, mineria, reservas=800.0):
    ingreso_minero = 400.0 * (1.0 if mineria else 0.70)
    transferencia = 695.0 if convenio else 545.0
    gasto = 1000.0
    agotado = None
    for anio in range(1, 6):
        gasto *= 1 + rng.gauss(0.015, 0.012)
        ingreso = ingreso_minero * (1 + rng.gauss(0, 0.06)) + transferencia
        reservas += ingreso - gasto
        if reservas <= 0:
            reservas = 0.0
            agotado = agotado or anio
    return reservas, agotado

def describir(nombre, convenio, mineria, n=4000):
    rng = random.Random(70)
    finales, agotan = [], 0
    for _ in range(n):
        r, a = simular(rng, convenio, mineria)
        finales.append(r)
        agotan += a is not None
    finales.sort()
    lo, hi = finales[n // 10], finales[9 * n // 10]
    k = round(10 * agotan / n)
    if k == 0:
        riesgo = "en menos de 1 de cada 10 variantes se acaban las reservas"
    elif k == 10:
        riesgo = "en casi todas las variantes se acaban las reservas antes de cinco anios"
    else:
        riesgo = f"en unas {k} de cada 10 variantes se acaban las reservas"
    print(f"Si {nombre}:")
    print(f"   {riesgo}; en 8 de cada 10, el saldo final queda entre {lo:5.0f} y {hi:5.0f}")

for nombre, c, m in (("hay convenio y hay mineria", True, True),
                     ("hay convenio y cae la mineria", True, False),
                     ("no hay convenio y hay mineria", False, True),
                     ("no hay convenio y cae la mineria", False, False)):
    describir(nombre, c, m)

def brier(pronosticos):
    return sum((p - y) ** 2 for p, y in pronosticos) / len(pronosticos)

prudente = [(0.2, 0)] * 8 + [(0.2, 1)] * 2 + [(0.7, 1)] * 7 + [(0.7, 0)] * 3
tajante = [(0.02, 0)] * 8 + [(0.02, 1)] * 2 + [(0.98, 1)] * 7 + [(0.98, 0)] * 3
print(f"\nBrier, pronosticador que dice 20 % y 70 %: {brier(prudente):.3f}")
print(f"Brier, pronosticador que dice  2 % y 98 %: {brier(tajante):.3f}")
```

Lee primero las cuatro descripciones y compáralas con la página del ejemplo trabajado: son el insumo del que se redactó. Obsérvese que el programa no asigna probabilidad a ninguno de los cuatro escenarios, solo describe qué ocurre dentro de cada uno. En la última parte, los dos pronosticadores ordenaron los mismos veinte casos de la misma manera y se equivocaron en los mismos cinco. El que habló con probabilidades acordes a su tasa de acierto obtiene un puntaje mejor que el tajante: **la regla castiga la confianza inmerecida**.

Extensiones. Primera: añade una correlación entre renovación del convenio y actividad minera y discute si sigue teniendo sentido presentar cuatro escenarios como cruce independiente. Segunda: dibuja los cuatro abanicos con la herramienta gráfica que prefieras siguiendo las cinco reglas. Tercera: escribe veinte pronósticos reales sobre tu país con probabilidad, fecha y criterio de resolución, guárdalos y pon en el calendario la fecha en que los vas a puntuar.

## ⚖️ Qué sostiene la evidencia y qué no

Lo mejor documentado es que el formato en que se presenta la información probabilística cambia mucho cómo se entiende, y en particular que las frecuencias naturales mejoran el razonamiento sobre tasas base en muchas tareas. La evidencia experimental es amplia.

Con más cautela se puede afirmar dos cosas. Comunicar abiertamente la incertidumbre no tiene por qué hacer perder confianza en la fuente, aunque los resultados varían con el tipo de incertidumbre, el formato y el tema, y la investigación sigue activa. Y registrar y puntuar los propios pronósticos mejora la calibración de quien los hace.

Se discute la utilidad de los escenarios en política pública. Sus defensores dicen que amplían el conjunto de futuros considerados y preparan respuestas; sus críticos, que pueden operar como pronósticos sin rendición de cuentas y que casi nunca se evalúan de forma sistemática. Ambas cosas ocurren.

Donde menos sabemos es en lo que más tentaría: que los modelos cliodinámicos emitan pronósticos probabilísticos calibrados de crisis políticas a una década o más. Hay proyecciones estructurales interesantes y muy poca evaluación prospectiva con criterios fijados de antemano. Por eso conviene no tomar un escenario que se parece a lo ocurrido como validación del modelo que lo produjo, no creer que callar los números sea más prudente que dar un rango honesto, y recordar que ningún formato impide toda mala lectura.

## 🌎 Desde Chile y América Latina

Desde Chile y la región hay buenas razones para tomarse en serio esta clase, y aquí van cuatro.

Chile tiene una institución que comunica incertidumbre a diario y que conviene estudiar como caso: el Banco Central publica en su *Informe de Política Monetaria* proyecciones con rangos y analiza escenarios de sensibilidad alrededor del escenario central. Un ejercicio valioso es tomar tres informes de años pasados, extraer qué se proyectó y con qué rango, compararlo con lo ocurrido y observar cómo tituló la prensa cada uno. Se ve en vivo el deslizamiento del caso de apertura, de proyección con rango a número único en un titular.

El riesgo sísmico y de tsunami ofrece la versión de vida o muerte. La madrugada del 27 de febrero de 2010, tras el terremoto del Maule, fallas en la evaluación y en la comunicación del riesgo de tsunami tuvieron consecuencias fatales en localidades costeras, y el episodio fue objeto de investigaciones judiciales y de reformas institucionales. La lección para esta clase es precisa: un mensaje de riesgo se evalúa por lo que la gente entendió y pudo hacer con él, y la frase técnicamente defendible puede ser la frase equivocada.

Hay además un problema de **asimetría de audiencias**. En comunas mineras, forestales o salmoneras, el mismo escenario será leído por una empresa con equipo de analistas y por una junta de vecinos con diez minutos en una reunión nocturna. Si la única versión es la técnica, la incertidumbre se traduce en ventaja para quien puede leerla. Producir la página de una cara, en castellano llano y, donde corresponda, en mapudungun, aymara o rapanui, es parte de la investigación.

Por último, **la memoria política de la predicción**. En sociedades que vivieron dictaduras, la afirmación de que se avecina el desorden tiene una historia de uso como justificación de medidas de excepción. Un escenario de inestabilidad producido por un centro universitario puede ser citado con fines que sus autores no previeron. Es razonable incluir en toda pieza pública sobre riesgo político una línea sobre qué no autoriza a concluir, y pensar de antemano cómo se responderá si se la usa mal.

## 🛠️ Taller y ejercicios

**Taller: la página.** Toma los resultados de tu [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) y escribe una página para público no técnico, con escenarios o con pronóstico según lo que tu evidencia permita, y un gráfico hecho a mano o en computador. Antes de enseñársela a nadie, escribe tú qué debería contestar un lector que la entendió bien a las cuatro preguntas del desarrollo. Después pásasela a alguien que no conozca tu proyecto (sirve alguien de tu casa), sin explicarle nada, hazle esas cuatro preguntas y anota sus respuestas con sus palabras. Compara con lo que esperabas, corrige la página donde se torció la lectura y pruébala de nuevo con otra persona. **Entregable del bloque, pieza 4:** la página final, la primera versión, las respuestas textuales de los lectores y media página sobre qué cambió y por qué. Si lo haces con otras personas, pueden turnarse como lectores de prueba, siempre que cada página la lea alguien que no vio el borrador anterior.

**Ejercicio 1 (básico).** Clasifica: (a) «Hay un 15 % de probabilidad de un cambio de gabinete mayor antes del 30 de junio, definido como la salida de tres o más ministros en una semana»; (b) «Si la sequía se prolonga tres años más y no se construyen desaladoras, el racionamiento alcanzaría a la capital»; (c) «Con la fecundidad y la migración de este año mantenidas, la población llegaría a tal cifra en 2050»; (d) «Sin la caída del salitre, la reforma tributaria se habría postergado».

<details>
<summary>Solución</summary>

(a) Pronóstico: tiene evento, probabilidad, horizonte y criterio de resolución. (b) Escenario: describe qué se seguiría de premisas, sin asignarles probabilidad. (c) Proyección: prolonga desde el estado actual bajo supuestos de constancia declarados. (d) Contrafactual: afirma qué habría ocurrido en un pasado distinto; para sostenerlo hace falta argumentar la cadena y considerar qué más habría cambiado.

</details>

**Ejercicio 2 (básico-intermedio).** Traduce a frecuencias naturales: un indicador de crisis bancaria suena antes del 70 % de las crisis y también en el 10 % de los años sin crisis; hay crisis en el 5 % de los años. Contesta qué fracción de las alarmas antecede a una crisis.

<details>
<summary>Solución</summary>

De cada 1.000 años, 50 anteceden a una crisis y 950 no. El indicador suena en 35 de los 50 y en 95 de los 950. Suena, por tanto, 130 veces, y en 35 hay crisis: alrededor de 27 de cada 100 alarmas, o algo más de una de cada cuatro. Una redacción posible: «Cuando este indicador se enciende, lo habitual es que no venga una crisis; viene en aproximadamente una de cada cuatro ocasiones».

</details>

**Ejercicio 3 (intermedio).** Reescribe sin los tres deslizamientos del caso de apertura el titular ficticio: «Modelo matemático anticipa estallido social en la región para 2031».

<details>
<summary>Solución</summary>

Una versión: «Si la desigualdad y el desempleo juvenil siguen la tendencia de la última década, un modelo ajustado con datos de seis países estima que el riesgo de protestas masivas entre 2028 y 2034 sería mayor que en la década anterior; los autores no han evaluado aún sus predicciones fuera de muestra». Recupera la condición, sustituye la fecha puntual por una ventana, convierte la afirmación categórica en una sobre riesgo relativo e informa el estado de la validación. Qué contaría como fallo debe figurar en el cuerpo, con indicador y umbral.

</details>

**Ejercicio 4 (intermedio-avanzado).** Dos analistas pronosticaron cuatro eventos. Ana anunció 0,9, 0,9, 0,1, 0,1 y Bruno 0,6, 0,6, 0,4, 0,4. Ocurrieron el primero y el tercero. Calcula el Brier de cada uno e interpreta.

<details>
<summary>Solución</summary>

Ana: errores $0{,}01$, $0{,}81$, $0{,}81$, $0{,}01$; Brier $0{,}41$. Bruno: errores $0{,}16$, $0{,}36$, $0{,}36$, $0{,}16$; Brier $0{,}26$. Ambos acertaron y fallaron en los mismos casos con un umbral de 0,5, y Bruno puntúa mejor porque su confianza era acorde a lo poco que sabía. Cuatro eventos son, por supuesto, muy pocos para evaluar a nadie; el ejercicio ilustra la regla.

</details>

**Ejercicio 5 (avanzado).** Tu torneo de [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) dio un resultado no concluyente sobre el efecto de caídas fiscales en golpes. Una periodista te pide «la conclusión en dos frases». Escribe las dos frases y explica qué dos frases alternativas evitarías y por qué.

<details>
<summary>Solución</summary>

Propuesta: «Con los datos que pudimos reunir, saber que un gobierno sufrió una caída fuerte de ingresos no nos permite anticipar mejor si tendrá un golpe de Estado que saber si tuvo otro hace poco. Los datos son escasos, así que tampoco podemos descartar que el efecto exista». Evitaría «Las crisis fiscales no causan golpes», porque convierte falta de evidencia en evidencia de ausencia y además salta de predicción a causalidad. Y evitaría «Encontramos indicios de que las crisis fiscales aumentan el riesgo de golpes», aunque la estimación puntual fuera positiva, porque el intervalo incluía ninguna mejora y el titular borraría esa parte.

</details>

## ⚠️ Errores frecuentes

**Llamar «base» a un escenario.** La palabra asigna una probabilidad sin decirla. Si no tienes un caso más probable, no nombres ninguno como central; si lo tienes, di por qué y con qué número.

**Dejar la condición para una nota al pie.** Lo que no está en la misma frase que la conclusión se pierde en la primera cita. Redacta de modo que cortar la condición rompa la gramática.

**Comunicar solo incertidumbre estadística.** Un intervalo estrecho sobre una fuente dudosa tranquiliza sin razón. Agrega la calificación de la evidencia.

**Acumular advertencias.** Doce salvedades genéricas equivalen a ninguna, porque el lector deja de leerlas. Elige las dos que cambiarían su decisión y ponlas arriba.

**No probar el texto.** El autor es la única persona incapaz de leer mal su propia página. Tres lectores y quince minutos encuentran lo que diez revisiones propias no.

**Reclamar aciertos que no se habrían contado como fallos.** Si el pronóstico no tenía criterio de resolución, su cumplimiento aparente no es evidencia. Fija el criterio antes o renuncia a celebrarlo después.

## ✅ Autoevaluación y rúbrica

Suena el teléfono: es una periodista que leyó el resumen de tu proyecto y sale al aire en diez minutos. Antes de devolverle la llamada, ordena tus ideas por escrito:

1. ¿Qué diferencia un escenario de un pronóstico, y qué hace que un lector los confunda?
2. ¿Qué tres cosas se perdieron entre la carta de 2010 y los titulares posteriores?
3. Explica con frecuencias naturales por qué una alarma con buena sensibilidad puede equivocarse la mayoría de las veces.
4. Da un ejemplo de tu proyecto en que la incertidumbre indirecta sea mayor que la directa.
5. ¿Qué es una regla de puntuación propia y por qué importa?
6. ¿Qué entendió mal alguno de tus lectores de prueba y qué cambiaste?

El entregable se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Tipo de afirmación | 25 % | Escenario presentado como pronóstico | Coherente con la evidencia | Condición integrada en cada conclusión |
| Números | 20 % | Probabilidades condicionales o ninguna cifra | Frecuencias naturales | Población de referencia constante |
| Incertidumbre | 20 % | Oculta o en nota | Visible | Directa e indirecta diferenciadas |
| Gráfico | 15 % | Depende del color o de la leyenda | Cinco reglas cumplidas | Se entiende sin el texto |
| Prueba de lectura | 20 % | No se hizo | Tres lectores y correcciones | Segunda ronda documentada |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un pronóstico necesita un evento, un plazo, una probabilidad y una forma de saber después si ocurrió.
> - Un escenario dice «si pasa esto, se sigue esto otro», sin afirmar que vaya a pasar.
> - La condición importante va en la misma frase que la conclusión, no en una nota al pie.
> - Dos advertencias que cambien una decisión valen más que doce genéricas.
> - Un texto se prueba con lectores reales: tú eres la persona menos indicada para saber si se entiende.
>
> **Si te quedas con una sola idea:** di qué crees, con qué probabilidad y bajo qué condiciones, en ese mismo aliento.
>
> 💡 **Tip:** Lee tu conclusión cortándola en la primera coma. Si lo que queda promete demasiado, reescríbela.
>
> 💡 **Tip:** Prueba tu página con alguien de tu casa y pídele que te cuente qué entendió, sin ayudarle.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Turchin, P. (2010). *Political instability may be a contributor in the coming decade*. Nature. — La carta del caso de apertura. Leerla entera, es muy breve, y compararla con cómo se la cita.
- Popper, K. R. (1957). *The Poverty of Historicism*. Routledge & Kegan Paul. — Crítica clásica de la predicción histórica incondicional. Lectura selectiva de la parte sobre predicción.
- van der Bles, A. M., van der Linden, S., Freeman, A. L. J., et al. (2019). *Communicating uncertainty about facts, numbers and science*. Royal Society Open Science. — Marco de referencia sobre tipos de incertidumbre y su comunicación. Lectura central.
- Gigerenzer, G., Hoffrage, U. (1995). *How to improve Bayesian reasoning without instruction: Frequency formats*. Psychological Review. — Evidencia sobre frecuencias naturales. Leer los problemas de ejemplo.
- Tversky, A., Kahneman, D. (1983). *Extensional versus intuitive reasoning: The conjunction fallacy in probability judgment*. Psychological Review. — Por qué un escenario detallado parece más probable. Leer los primeros experimentos.
- Spiegelhalter, D., Pearson, M., Short, I. (2011). *Visualizing uncertainty about the future*. Science. — Revisión de formatos gráficos. Breve y muy útil.
- Cairo, A. (2019). *How Charts Lie: Getting Smarter about Visual Information*. W. W. Norton. — Errores de lectura y de diseño en gráficos. Consultar antes de dibujar.
- Wack, P. (1985). *Scenarios: Uncharted waters ahead*. Harvard Business Review. — Origen empresarial del método de escenarios. Leer por su descripción de cómo cambian los modelos mentales.
- Schwartz, P. (1991). *The Art of the Long View*. Doubleday. — Guía de construcción de escenarios. Lectura opcional.
- Moss, R. H., Edmonds, J. A., Hibbard, K. A., et al. (2010). *The next generation of scenarios for climate change research and assessment*. Nature. — Escenarios en ciencia del clima. Leer cómo se separan premisas y resultados.
- Tetlock, P. E. (2005). *Expert Political Judgment: How Good Is It? How Can We Know?* Princeton University Press. — Evaluación sistemática de pronósticos políticos. Leer el diseño de puntuación.
- Gneiting, T., Raftery, A. E. (2007). *Strictly proper scoring rules, prediction, and estimation*. Journal of the American Statistical Association. — Teoría de reglas de puntuación propias. Lectura técnica.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C069 · Proyecto comparativo y modelos rivales](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C071 · Replicación crítica y publicación →](../B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
