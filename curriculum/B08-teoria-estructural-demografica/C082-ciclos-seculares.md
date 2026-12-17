<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C048 · Críticas y alternativas teóricas](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C083 · La bomba de riqueza y la redistribución del ingreso →](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
<!-- /nav -->

# C082 · Ciclos seculares: fases agrarias de expansión, estanflación y crisis

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — los grandes movimientos de población, precios y salarios en la Europa preindustrial están documentados, pero que constituyan ciclos endógenos con fases regulares es una interpretación discutida.

![Esquema de un ciclo secular en cuatro fases: la población sube, se estanca y cae mientras el jornal real se mueve en sentido contrario.](../../assets/diagramas/clases/C082.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la idea de que muchas sociedades agrarias pasaron por ciclos de dos o tres siglos: crecen, se aprietan, entran en crisis y se deprimen. La clase distingue tres afirmaciones que suelen venir mezcladas: que hubo etapas, que una etapa produce la siguiente y que eso se repite con cierto ritmo.
>
> **Piénsalo así.** Un año subiste de peso y al siguiente lo bajaste. Eso es una subida y una bajada. Para decir que tienes un ciclo necesitas que se repita y poder explicar por qué subir te lleva a bajar; si fue una gripe fuerte, no hay ciclo ninguno.
>
> **Al terminar vas a poder** evaluar si una serie histórica larga da para hablar de un ciclo secular y hasta dónde llega la evidencia.
<!-- /intro -->

## 🏛️ Caso de apertura

Hacia 1250, Inglaterra era un país lleno para los estándares de su tecnología. Las estimaciones de su población en torno a 1290 oscilan ampliamente, con muchas reconstrucciones entre algo más de cuatro y seis millones de habitantes. Se había roturado tierra marginal (puesto a cultivar suelos pobres que antes no valía la pena labrar), las tenencias campesinas se habían fragmentado, los jornales compraban poco y los señores, que vendían grano y arrendaban tierra, pasaban por un periodo favorable.

Lo que siguió es una de las secuencias más estudiadas de la historia europea. Entre 1315 y 1317 una serie de cosechas catastróficas produjo la Gran Hambruna, con una mortalidad del orden del diez por ciento o más. Desde 1348 la peste negra y sus rebrotes redujeron la población de manera drástica; hacia 1450 es común estimarla en torno a la mitad o menos de su máximo anterior. El trabajo escaseó, los salarios subieron a pesar de los intentos legales de contenerlos, las rentas cayeron. Los ingresos señoriales se resintieron. El periodo incluye la deposición de Eduardo II en 1327, la rebelión campesina de 1381, la deposición de Ricardo II en 1399 y, ya en el siglo XV, la Guerra de las Rosas.

Turchin y Nefedov leen el conjunto como un ciclo completo: expansión en el siglo XII y gran parte del XIII, estanflación desde la segunda mitad del XIII, crisis demográfica en el XIV, una larga depresión en la que la población no se recupera porque la inestabilidad y la sobreabundancia de élites armadas lo impiden, y resolución tras las guerras civiles del XV (Turchin y Nefedov, 2009). Un detalle de la lectura es central. La población permaneció baja durante más de un siglo después de 1350, en una época de salarios altos y tierra abundante. Un modelo maltusiano simple esperaría recuperación rápida. El modelo de ciclo secular atribuye el retraso, en parte, a que las élites seguían siendo demasiadas para su base de ingresos y alimentaban la violencia.

Hay otra manera de contar lo mismo. La peste fue un choque biológico de origen externo, con un reservorio y unas rutas de difusión que no dependían de la estructura social inglesa, y sus rebrotes durante generaciones bastan para explicar buena parte del estancamiento demográfico. Bruce Campbell ha argumentado que la transición del siglo XIV fue el resultado de la conjunción de cambio climático, enfermedad y transformaciones en la economía y la sociedad eurasiáticas, con componentes ambientales que no eran producto del ciclo interno (Campbell, 2016).

Antes de seguir, escribe la respuesta a esta pregunta: ¿qué habría ocurrido con la población y la política inglesas entre 1350 y 1450 si la peste no hubiera llegado? Si tu contrafáctico contiene de todos modos una crisis grave, eres en alguna medida endogenista. Si no la contiene, no lo eres. La clase intenta determinar qué evidencia podría mover esa intuición.

## 🎯 Propósito

Tu contrafáctico de la Inglaterra sin peste dice algo sobre cuánto crees en los ciclos. El problema de la clase es ese: ¿cuándo una serie histórica larga autoriza a hablar de un ciclo? Si dibujas la población de Inglaterra entre 1100 y 1750 aparecen dos grandes jorobas. La primera sube hasta alrededor de 1300, se desploma en el siglo XIV y sigue abajo hasta bien entrado el XV. La segunda sube durante el largo siglo XVI y se aplana desde mediados del XVII. Los precios de los alimentos, los salarios y la conflictividad política dibujan formas parecidas. Quien ve ese gráfico siente la tentación de decir: es un ciclo.

Peter Turchin y Sergey Nefedov convirtieron esa tentación en un programa de investigación. Sostienen que muchas sociedades agrarias atravesaron ciclos seculares de dos a tres siglos, con una fase de expansión, una de estanflación, una de crisis y una de depresión, generados desde dentro por la interacción entre población, élites y Estado (Turchin y Nefedov, 2009). Es la versión temporal de la teoría que viste en [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md).

Lo que vas a aprender es a no tragarte el paquete completo. Detrás de la palabra «ciclo» hay tres afirmaciones, cada una más exigente que la anterior: que hubo fases reconocibles, que las fases se suceden por un mecanismo interno y que el movimiento tiene una periodicidad aproximada. Las tres suelen presentarse juntas, y el prestigio de la primera se traslada a la tercera sin que nadie lo haya autorizado. Trabajarás sobre el caso conductor del bloque, el ciclo inglés Plantagenet y el Tudor-Estuardo, con un procedimiento explícito para clasificar fases y con una advertencia estadística de casi un siglo: suavizar ruido produce ondas.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Describir** las cuatro fases del modelo de Turchin y Nefedov por sus signos esperados en población, ingreso popular, élites, Estado e inestabilidad.
2. **Clasificar** periodos en fases con reglas escritas antes de mirar la cronología política.
3. **Distinguir** ciclo, fluctuación y tendencia con choques, e indicar qué evidencia separa los tres.
4. **Explicar** el efecto Slutsky y reproducirlo con un programa.
5. **Evaluar** explicaciones rivales de la crisis del siglo XIV basadas en epidemias, clima y relaciones de clase.
6. **Decidir** si el concepto de ciclo secular es aplicable a un caso latinoamericano y con qué modificaciones.

**Prerrequisitos:** [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md); periodización y escalas temporales ([C003](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md)); demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)); series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Se conecta con retardos y ciclos endógenos ([C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md)) y con trampas maltusianas ([C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md)).

## 🧩 Conceptos clave

**Ciclo secular.** Es una oscilación muy lenta, de dos a tres siglos, en la población y en variables sociales y políticas, que nace de retroalimentaciones internas del sistema: lo que sube acaba provocando su propia bajada. Para llamarla así no basta con que algo suba y baje; se necesita una sucesión de al menos un ascenso y un descenso sostenidos, en el orden que predice el mecanismo y con una escala temporal compatible con sus rezagos. Una población que cae a la mitad por una epidemia importada y luego se recupera dibuja una U, y eso no es un ciclo endógeno.

**Fase de expansión.** Es el momento en que hay tierra de sobra y trabajo escaso: la población crece desde un nivel bajo, el ingreso popular es relativamente alto, las élites son pocas y el Estado mantiene el orden. Se reconoce porque la población crece, el salario real está por encima de su mediana de largo plazo y la inestabilidad es baja. Cuidado con una población que crece con salarios ya deprimidos: eso pertenece a otra fase, aunque la población suba.

**Fase de estanflación.** El término viene de la macroeconomía del siglo XX (estancamiento con inflación), con sentido adaptado. Es el momento en que el crecimiento se frena cerca del límite productivo, suben precios y rentas, cae el ingreso del trabajo y se multiplican las élites. Se reconoce por una desaceleración demográfica, un salario real bajo su mediana y en descenso, e indicadores de élite en aumento. No hay que confundirla con un episodio inflacionario de cinco años por envilecimiento monetario, que no es una fase secular.

**Fase de crisis.** Es la ruptura del orden político, la caída demográfica o ambas. Se identifica con un aumento marcado y sostenido de la inestabilidad, medida con una regla externa, acompañado de estancamiento o descenso de la población. Una guerra exterior costosa con el orden interno intacto no basta.

**Depresión o interciclo.** Es lo que sigue a la crisis: la población permanece baja y la violencia política vuelve una y otra vez hasta que se restablece un orden duradero. Su firma es una población por debajo de su máximo previo, salario real alto, episodios recurrentes de violencia y élites en reducción. Una recuperación rápida y pacífica tras una catástrofe no la exhibe.

**Endogeneidad.** Es que el paso de una fase a otra lo produzcan variables internas al modelo y no golpes que llegan desde fuera. La prueba práctica: ¿puede anticiparse el giro de una variable con los valores pasados de las otras, controlando por choques externos medidos con independencia? Si cada crisis de la muestra empieza con una epidemia o una invasión que no tiene relación con el estado previo del sistema, la sucesión de fases es exógena aunque se parezca a la predicha.

## 📖 Desarrollo

### Origen intelectual: de los precios al sistema dinámico

La observación de movimientos seculares en la economía preindustrial europea es anterior a la cliodinámica. Wilhelm Abel describió grandes oscilaciones de precios agrarios, salarios y población desde la Edad Media y las interpretó en clave de presión demográfica sobre la tierra (Abel, 1980). En Francia, Emmanuel Le Roy Ladurie reconstruyó para Languedoc un gran ciclo agrario entre el siglo XV y el XVIII, con expansión, bloqueo y retroceso, y habló de una sociedad atrapada en sus límites técnicos y culturales (Le Roy Ladurie, 1966). La síntesis que resultó, a menudo llamada neomaltusiana, fue dominante durante décadas.

Esa síntesis fue atacada desde otro lado. Robert Brenner objetó que la misma presión demográfica había producido resultados opuestos según las relaciones de propiedad y el balance de fuerzas entre señores y campesinos: segunda servidumbre en el este, consolidación de la propiedad campesina en buena parte de Francia, agricultura de arrendatarios capitalistas en Inglaterra. Si eso es así, la demografía no puede ser la variable independiente (Brenner, 1976). Esta objeción sigue siendo la más importante que enfrenta cualquier teoría de ciclos agrarios.

Turchin y Nefedov responden incorporando a las élites y al Estado como variables dinámicas. El giro de la población deja de ser un choque mecánico contra la capacidad de carga y pasa a depender de cuántos extractores de excedente hay, de cuánto extraen y de si existe un Estado capaz de mantener la paz. La formalización previa en lenguaje de sistemas, con ecuaciones acopladas y rezagos, está en *Historical Dynamics* (Turchin, 2003); *Secular Cycles* la enfrenta a ocho ciclos en Inglaterra, Francia, Roma y Rusia (Turchin y Nefedov, 2009).

### Mecanismo: cuatro fases y sus giros

El mecanismo puede contarse como un recorrido: la sociedad pasa por cuatro situaciones y cada una prepara la siguiente. En la **expansión**, la tierra sobra, el trabajo es caro y el orden permite cultivar; la población crece. A medida que crece, el trabajo se abarata y la tierra se encarece, lo que eleva los ingresos de quienes la poseen y permite que la élite aumente. En la **estanflación**, la población se acerca al límite, el ingreso popular es bajo y la élite, ahora numerosa, ha ajustado sus expectativas a un nivel de renta que la base ya no puede sostener para todos. En la **crisis**, la competencia entre élites se vuelve conflicto, el Estado pierde capacidad fiscal y la población, debilitada, es vulnerable a hambre, enfermedad y guerra. En la **depresión**, la población es baja y los salarios altos, con lo que la base de renta de la élite se ha hundido; mientras el número de élites no se reduzca, la violencia recurrente impide la recuperación. Cuando la depuración se completa, puede comenzar otra expansión.

```mermaid
stateDiagram-v2
    [*] --> Expansión
    Expansión --> Estanflación: población cerca del límite, salarios caen
    Estanflación --> Crisis: élites excedentes, fisco debilitado, detonante
    Crisis --> Depresión: caída demográfica, rentas hundidas
    Depresión --> Depresión: élites aún excesivas, guerras recurrentes
    Depresión --> Expansión: élites reducidas, orden restablecido
    Expansión --> Crisis: choque externo grave
    Estanflación --> Expansión: innovación, tierras nuevas o emigración
```

Sigue las flechas principales del diagrama como una vuelta completa, y fíjate después en las dos últimas transiciones, que son las incómodas. Un choque externo suficientemente grande puede llevar a la crisis a una sociedad en expansión, y una innovación o una válvula de escape puede devolver a la expansión a una sociedad en estanflación. Ambas deben estar permitidas, porque ocurren. Y cada transición adicional permitida reduce lo que el modelo prohíbe.

La predicción más característica es de **orden de giro**. El ingreso popular debe deteriorarse antes de que la población alcance su máximo; los indicadores de élite deben seguir subiendo después de que la población se haya frenado; la reducción de élites debe preceder a la recuperación demográfica sostenida. Estas relaciones de adelanto y retraso son más informativas que la forma general de las curvas, y deberían ser el blanco principal de cualquier contraste.

### Medición: construir las cinco series

Para clasificar fases hacen falta, como mínimo, cinco familias de indicadores. La **población** proviene de reconstrucciones. Para Inglaterra después de 1541 existe la de Wrigley y Schofield, de calidad excepcional (Wrigley y Schofield, 1981); antes de esa fecha se depende de extrapolaciones desde el Domesday, los impuestos de capitación y evidencia manorial, con márgenes muy amplios. Broadberry y sus coautores reúnen estimaciones de población y de producto para 1270-1870 dentro de un marco de cuentas nacionales históricas, útil precisamente porque expone sus supuestos (Broadberry et al., 2015).

El **ingreso popular** se aproxima con salarios reales, con los problemas tratados en [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md). Los **precios** son la familia más abundante y la de interpretación más ambigua, porque responden también a la moneda. Los **indicadores de élite** incluyen número de titulados o de señores, ingresos señoriales, matrículas y consumo suntuario, casi siempre discontinuos. La **inestabilidad** se cuenta a partir de guerras civiles, rebeliones y deposiciones, con la advertencia de que el recuento depende de qué se considere un episodio y de la densidad de las crónicas.

Con esas series, la regla de oro es **clasificar las fases sin usar la cronología política y después contrastar con ella**. Si la crisis se define por la presencia de guerra civil, la afirmación de que la inestabilidad se concentra en las fases de crisis es circular. Un procedimiento defendible asigna fases con población y salario real, fija los umbrales por escrito y solo entonces cuenta episodios de inestabilidad por fase.

Una segunda regla es declarar la **resolución temporal**. Muchas series medievales solo admiten observaciones por cuarto de siglo o peor. Con esa resolución, afirmar que un giro precedió a otro en veinte años es afirmar algo que los datos no pueden sostener.

### Variantes: rivales para la misma joroba

La **explicación epidémica** atribuye el perfil del siglo XIV a la peste, con la estructura social modulando las consecuencias y sin producir la causa. Su predicción distintiva: regiones con distinta presión demográfica previa deberían sufrir caídas parecidas si la exposición al patógeno fue parecida.

La **explicación climática y ambiental** pone anomalías climáticas y epizootias junto a la enfermedad humana, en la línea de Campbell (2016). Su predicción distintiva: sincronía de crisis entre sociedades en fases distintas de su ciclo interno. [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) y [C114](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md) desarrollan la evidencia de clima y pandemias.

La **explicación de relaciones de clase**, en la línea de Brenner (1976), predice que sociedades con jorobas demográficas parecidas tendrán salidas institucionales divergentes, explicables por la distribución de poder local antes de la crisis.

La **explicación por cambio técnico y estructural** niega que el techo fuera fijo. En la República neerlandesa, urbanización, especialización agraria, comercio y energía de turba sostuvieron niveles de ingreso altos durante un periodo largo, con un perfil propio de ascenso y posterior estancamiento que De Vries y Van der Woude analizan como el de una economía moderna temprana (De Vries y Van der Woude, 1997). Su predicción distintiva: el ciclo secular debería debilitarse o desaparecer donde el comercio desacopla población y tierra local.

Ninguna rival necesita negar las fases. La disputa es sobre qué mueve las transiciones.

### Frontera: ¿hay periodicidad?

Aquí conviene volver a las tres afirmaciones de fuerza creciente. Que hubo fases reconocibles (población, salarios e inestabilidad que suben y bajan de manera ordenada) está bien respaldado. Que las fases se suceden por un mecanismo interno es materia de debate. Y que el movimiento tiene una periodicidad de dos o tres siglos es lo más difícil de sostener, por una razón aritmética. Una serie inglesa de seis o siete siglos contiene dos ciclos, quizá tres. Con dos oscilaciones no se puede distinguir un proceso periódico de uno aperiódico con persistencia. Agregar sociedades ayuda solo si son independientes y si sus ciclos fueron delimitados con las mismas reglas, sin ajustar fechas de inicio y término caso por caso.

A esto se suma un problema clásico. Eugen Slutsky mostró que, si tomas una secuencia de perturbaciones puramente aleatorias y le aplicas sumas o medias móviles (promedios de ventanas que se deslizan), obtienes series con ondulaciones de aspecto cíclico (Slutzky, 1937). Toda serie histórica reconstruida ha sido suavizada de alguna manera: por interpolación entre puntos distantes, por promedios decenales, por el propio método de retroproyección. Y toda población es, por construcción, una suma acumulada de nacimientos, muertes y migraciones, es decir, una variable muy persistente. **Ver jorobas en una serie así es lo esperable incluso si no hubiera ningún mecanismo cíclico.**

La frontera productiva está por eso en otra parte: en predicciones de orden de giro contrastadas en muchas regiones con datos independientes, en proxies arqueológicos que amplían la muestra ([C074](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md)) y en modelos estimados que compiten explícitamente con alternativas de choques exógenos.

## 🧮 Ejemplo trabajado

![Ocho periodos de un reino ficticio con población, jornal real y número de rebeliones; las fases asignadas son expansión, expansión, estanflación, estanflación, crisis, depresión, depresión y expansión.](../../assets/diagramas/clases/C082-ejemplo.svg)

Clasificaremos en fases ocho periodos de cincuenta años de un reino **ficticio**, Mercia Sintética. Disponemos de población (millones) y de un índice de salario real con mediana de largo plazo igual a 100. Las cifras son inventadas.

| Periodo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Población final | 2,4 | 3,2 | 4,0 | 4,4 | 3,0 | 2,6 | 2,7 | 3,5 |
| Salario real medio | 135 | 118 | 92 | 74 | 96 | 140 | 145 | 122 |

La población al comienzo del periodo 1 es 1,9 millones.

**Paso 1. Escribir las reglas antes de clasificar.** Sea $g$ la tasa de crecimiento del periodo y $w$ el salario real medio. Regla A: crisis si $g<-15$ %. Regla B: depresión si el periodo sigue a una crisis o a otra depresión, $-15\,\%\le g<10$ % y $w>100$. Regla C: estanflación si $g\ge0$ y $w<100$. Regla D: expansión si $g\ge10$ % y $w\ge100$. Las reglas se aplican en ese orden.

**Paso 2. Calcular las tasas.**

$$
g_1=\frac{2{,}4}{1{,}9}-1\approx26\,\%,\quad g_2\approx33\,\%,\quad g_3=25\,\%,\quad g_4=10\,\%,
$$

$$
g_5=\frac{3{,}0}{4{,}4}-1\approx-32\,\%,\quad g_6\approx-13\,\%,\quad g_7\approx4\,\%,\quad g_8\approx30\,\%.
$$

**Paso 3. Asignar.** Periodos 1 y 2: expansión. Periodos 3 y 4: estanflación, porque la población sube con salario bajo 100. Periodo 5: crisis. Periodos 6 y 7: depresión, con población cayendo o casi estancada y salarios altos. Periodo 8: expansión. La secuencia es

$$
\text{E, E, S, S, C, D, D, E}.
$$

**Paso 4. Comprobar el orden de giro.** El salario cae ya en el periodo 2 y está bajo la mediana en el 3, mientras la población alcanza su máximo al final del 4. El deterioro del ingreso precede al máximo demográfico por uno o dos periodos, como predice el mecanismo. Esta comprobación usa información que las reglas no forzaban del todo: nada en ellas exigía que el salario empezara a caer durante la expansión.

**Paso 5. Contrastar con la inestabilidad, medida aparte.** Un segundo codificador, sin acceso a la tabla, contó rebeliones mayores y guerras civiles por periodo: 0, 1, 1, 3, 5, 4, 2, 0. Las tasas medias por fase son 0,33 en expansión (tres periodos), 2,0 en estanflación, 5,0 en crisis y 3,0 en depresión. El patrón coincide con la teoría, incluido el detalle no trivial de que la depresión es más violenta que la estanflación a pesar de tener salarios altos.

**Paso 6. Atacar el resultado.** Ahora movemos un umbral. Si la regla A exigiera $g<-35$ %, el periodo 5 dejaría de ser crisis; no sería depresión, porque no sigue a una crisis, ni estanflación ni expansión, porque $g<0$. Quedaría **sin clasificar**, y con él los periodos 6 y 7, cuya regla depende de que haya habido crisis. Tres de ocho periodos dependen de ese umbral. Segundo ataque: el periodo 4 tiene $g=10$ % exacto; si el salario medio hubiera sido 101 en lugar de 74 sería expansión. Esa fragilidad no preocupa, porque 74 está lejos del corte.

**Paso 7. Redactar.** «Con reglas fijadas sobre población y salario, Mercia Sintética exhibe la secuencia expansión-estanflación-crisis-depresión-expansión, y la inestabilidad codificada de forma independiente se concentra en crisis y depresión. La identificación de la crisis depende de un umbral de caída demográfica situado entre 15 % y 32 %. Cuatro siglos con una sola crisis no permiten decir nada sobre periodicidad». La última frase separa la primera afirmación, sostenida, de la tercera, que no lo está.

## 💻 Práctica en código

El programa reproduce el efecto Slutsky con un experimento a la medida de esta clase. Genera siglos de cambios demográficos anuales completamente aleatorios, los acumula, les quita la tendencia lineal y los suaviza con una media móvil, que es lo que suele ocurrirle a una serie antes de llegar a un gráfico. Luego cuenta «ciclos» mediante cruces por cero y mide qué parte de la varianza parece estar en oscilaciones lentas.

```python
import random

def suavizar(x, k):
    out, s = [], sum(x[:k])
    for i in range(len(x) - k):
        out.append(s / k)
        s += x[i + k] - x[i]
    return out

def sin_tendencia(y):
    n = len(y)
    mt, my = (n - 1) / 2, sum(y) / n
    b = sum((t - mt) * (v - my) for t, v in enumerate(y)) / sum((t - mt) ** 2 for t in range(n))
    return [v - my - b * (t - mt) for t, v in enumerate(y)]

def cruces(y):
    return sum((a < 0) != (b < 0) for a, b in zip(y, y[1:]))

rng = random.Random(82)
R, anos = 200, 700
for ventana in (1, 10, 50):
    for acumulada in (False, True):
        ciclos = 0.0
        for _ in range(R):
            x = [rng.gauss(0, 1) for _ in range(anos + ventana)]
            if acumulada:
                t, acc = 0.0, []
                for e in x:
                    t += e
                    acc.append(t)
                x = acc
            y = sin_tendencia(suavizar(x, ventana))
            ciclos += cruces(y) / 2
        c = ciclos / R
        tipo = "acumulada" if acumulada else "ruido    "
        print(f"{tipo}  media movil {ventana:2d}  ciclos aparentes {c:6.1f}"
              f"  periodo aparente {anos/c:6.0f} anos")
```

La salida tiene seis filas. El ruido sin suavizar cruza su media constantemente y su «periodo aparente» es de pocos años. El mismo ruido con media móvil de cincuenta años exhibe muchas menos oscilaciones y un periodo aparente de largo plazo que nadie puso ahí. Las series acumuladas, que son el análogo de una población, muestran pocos ciclos y periodos largos incluso antes de suavizar demasiado. Fíjate en la última fila: ruido acumulado y suavizado produce un periodo aparente del orden de dos a tres siglos.

El punto es preciso. Este experimento no demuestra que los ciclos seculares sean artefactos, puesto que una serie con un mecanismo cíclico verdadero también mostraría oscilaciones. Demuestra que **la presencia de oscilaciones largas en una serie persistente o suavizada no es evidencia a favor del mecanismo**. Como extensión, genera dos series independientes por este procedimiento, «población» e «inestabilidad», y calcula con qué frecuencia su correlación supera 0,5 en valor absoluto. El resultado te cambiará la manera de mirar gráficos con dos curvas.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es historiografía consolidada: la Europa occidental preindustrial conoció movimientos seculares amplios de población, precios y salarios, con un máximo demográfico hacia 1300, un colapso en el siglo XIV y una nueva expansión en el largo siglo XVI. Es lo que se lee de Abel (1980) a Broadberry et al. (2015), con desacuerdos importantes sobre magnitudes.

Con menos firmeza, la relación entre presión sobre la tierra, salarios y rentas parece tener la forma general que el modelo propone, y la inestabilidad política interna fue mayor en ciertos tramos de estanflación, crisis y depresión que en los de expansión para los casos estudiados por Turchin y Nefedov (2009). Lo dejamos en moderado porque la delimitación de las fases y la selección de indicadores fueron hechas por los propios proponentes.

La discusión central es la endogeneidad. Para el ciclo medieval inglés, la objeción epidémica y ambiental es muy fuerte: si el mayor giro de la serie lo causó un patógeno, el ciclo le debe mucho a un accidente biológico (Campbell, 2016). La respuesta del modelo, que la vulnerabilidad previa era endógena, es razonable para la hambruna de 1315-1317 y menos evidente para la letalidad de la peste. Se discute además si la demografía tiene prioridad frente a las relaciones de propiedad: la objeción de Brenner (1976) no ha quedado saldada por añadir élites al modelo, porque lo que él considera decisivo es la estructura institucional del conflicto entre clases, que en la TED entra de forma bastante agregada.

Hay cosas que la evidencia no permite afirmar. Una periodicidad establecida de dos o tres siglos: con dos o tres oscilaciones por serie, series suavizadas y fechas de fase flexibles, esa afirmación excede los datos. Que el modelo agrario se aplique sin modificación a economías industriales, una extensión con variables distintas que se discute en [C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md). Y cualquier inferencia del tipo «estamos en la fase tres»: el esquema de fases fue construido para reconstruir pasados, y usarlo para ubicar el presente añade un problema de validación que no ha sido resuelto.

## 🌎 Desde Chile y América Latina

La mayor caída demográfica documentada en la historia americana es un recordatorio contundente de los límites de la endogeneidad. El derrumbe de la población indígena en los siglos XVI y XVII, en los Andes, en México y en el resto del continente, fue producido por la conjunción de epidemias introducidas, guerra, trabajo forzado, desplazamiento y destrucción de economías locales. Si se dibujara la población de los Andes centrales entre 1400 y 1800, saldría una joroba espectacular. Llamarla ciclo secular sería un error grave, científico y moral: convertiría una conquista en la fase de crisis de una oscilación interna. El caso conductor de [B02](../B02-fuentes-historia-y-datos/README.md) muestra además cuánto dependen esas cifras de visitas y padrones tributarios, y [C093](../B11-historia-comparada-america-latina-y-chile/C093-mesoamerica-y-los-andes-antes-de-la-conquista.md) examina las sociedades anteriores a la conquista con sus propias dinámicas.

Chile plantea una pregunta distinta. Entre el siglo XVIII y comienzos del XX, el valle central conoció expansión demográfica, orientación cerealera hacia mercados externos en distintos momentos, abundancia de mano de obra con salarios bajos, fortalecimiento de la hacienda y emigración de peones hacia obras, minas y ciudades. Arnold Bauer estudió esa sociedad rural atendiendo a la relación entre tierra, trabajo y mercados exportadores (Bauer, 1975). Algunos rasgos se parecen a una estanflación: población creciente, trabajo barato, rentas altas. El motor de la demanda, sin embargo, fue en buena parte externo, con el trigo para California, Australia e Inglaterra en el siglo XIX, y la válvula de salida hacia el norte salitrero modificó la trayectoria.

Para aplicar el esquema en la región conviene introducir tres modificaciones explícitas: una variable de demanda externa que pueda mover rentas sin que cambie la población local, una variable de migración interregional que pueda impedir la saturación y una fecha de inicio posterior al reordenamiento colonial, para no tratar una catástrofe inducida como condición inicial de un ciclo. Con esas tres, la pregunta se vuelve contrastable: ¿añade algo el estado demográfico interno, una vez conocidos precios de exportación y migración, para anticipar conflicto político?

## 🛠️ Taller y ejercicios

**Taller: periodizar a ciegas.** Con el programa de la clase genera dos series de población y salario real de ocho a diez periodos: una a partir de un modelo con ciclo y otra como paseo aleatorio (una serie que avanza por pasos al azar, sin mecanismo alguno). Mézclalas con una semilla y no mires cuál es cuál; si puedes, pídele a otra persona que las mezcle y guarde la clave. Después: escribe tus reglas de clasificación antes de abrir los archivos, clasifica ambas series, registra cuántos periodos quedan sin clasificar, apuesta cuál es la serie con mecanismo y justifica la apuesta. La entrega final incluye las reglas, las dos clasificaciones y un párrafo sobre qué información adicional habría permitido distinguir mejor. Se evalúa el procedimiento, con independencia de haber acertado. Si lo haces con otras personas, cada una clasifica por su cuenta y comparan después dónde discrepan.

**Ejercicio 1 (básico).** Indica a qué fase corresponde cada descripción: (a) población estable y baja, jornales altos, tres guerras entre magnates en cuarenta años; (b) roturación de tierras, jornales altos, paz interna; (c) población casi estancada en su máximo, jornales en mínimos, multiplicación de pleitos por cargos.

<details>
<summary>Solución</summary>

(a) Depresión o interciclo: población baja con salarios altos y violencia de élite recurrente. (b) Expansión. (c) Estanflación: límite demográfico, ingreso popular deprimido e indicios de competencia de élites.

</details>

**Ejercicio 2 (básico-intermedio).** Una población pasa de 5,0 a 3,9 millones en cincuenta años. Calcula la tasa del periodo y la tasa anual media, y clasifícala con las reglas de Mercia Sintética, sabiendo que el periodo anterior fue de estanflación y que el salario medio es 105.

<details>
<summary>Solución</summary>

Tasa del periodo: $3{,}9/5{,}0-1=-22$ %. Tasa anual media: $(0{,}78)^{1/50}-1\approx-0{,}50$ % anual. Como la caída supera el 15 %, la regla A la clasifica como crisis, con independencia del salario. Una caída de medio punto anual podría pasar inadvertida a los contemporáneos, lo que recuerda que la fase es una categoría del analista.

</details>

**Ejercicio 3 (intermedio).** En Mercia Sintética, recalcula la tasa media de inestabilidad por fase si el periodo 4 se clasificara como crisis. ¿Qué peligro metodológico ilustra hacer esa reclasificación *después* de ver que tuvo tres episodios violentos?

<details>
<summary>Solución</summary>

Estanflación quedaría solo con el periodo 3, tasa 1,0, y crisis con los periodos 4 y 5, tasa 4,0. La estanflación parecería más pacífica. Reclasificar un periodo por su violencia y luego informar que las fases de crisis son violentas es circular: la variable de resultado habría entrado en la definición de la explicativa.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo muestra que, en doce sociedades, la duración media de sus ciclos seculares es de 240 años con poca dispersión, y concluye que hay un periodo característico. Las fechas de inicio y fin de cada ciclo fueron fijadas por los autores a partir de eventos políticos significativos. Formula dos objeciones y un análisis que las atienda.

<details>
<summary>Solución</summary>

Primera: con libertad para elegir qué evento abre y cierra cada ciclo, la baja dispersión puede ser producto de la selección. Segunda: ciclos en curso o muy cortos pueden haber sido excluidos o fusionados, lo que trunca la distribución. Análisis: entregar a codificadores independientes las series demográficas sin fechas ni nombres, con una regla de detección de máximos y mínimos fijada antes, incluir todas las oscilaciones detectadas y comparar la distribución de duraciones con la que produce la misma regla sobre series acumuladas aleatorias de igual longitud.

</details>

**Ejercicio 5 (avanzado).** Diseña un contraste que discrimine entre la explicación endogenista y la epidémica para la profundidad de la caída demográfica del siglo XIV, usando variación regional. Indica predicciones, datos necesarios y principal amenaza.

<details>
<summary>Solución</summary>

Predicción endogenista: a igual exposición al patógeno, las regiones con mayor presión previa (tenencias menores, salarios más bajos) tendrán mayor caída o recuperación más lenta. Predicción epidémica pura: la caída dependerá de conectividad, densidad y ecología de la transmisión, con poco papel de la presión económica una vez controladas estas. Datos: estimaciones regionales de población antes y después, proxies de presión anteriores a 1315 y medidas de conectividad. Amenaza principal: presión, densidad y conectividad están muy correlacionadas, de modo que se necesitan regiones densas y holgadas, y la supervivencia de fuentes manoriales no es aleatoria respecto de la gravedad del colapso.

</details>

## ⚠️ Errores frecuentes

**Ver un ciclo donde hay una joroba.** Un ascenso y un descenso son compatibles con un choque sobre una serie persistente. Para hablar de ciclo hace falta repetición y mecanismo.

**Definir la crisis por la violencia.** Si la fase se asigna mirando las guerras civiles, la concentración de guerras civiles en esa fase no es un hallazgo.

**Atribuir al modelo cualquier retraso.** Que la recuperación tardara un siglo es compatible con élites excedentes, con rebrotes de peste y con clima adverso. Elegir la primera requiere descartar o medir las otras dos.

**Confiar en la suavidad de las series.** Curvas elegantes con pocas observaciones por siglo suelen ser producto de la interpolación. Conviene graficar los puntos efectivamente observados.

**Trasladar fases al presente.** Diagnosticar que un país contemporáneo está en estanflación secular toma prestado el vocabulario de un modelo agrario sin tomar sus condiciones de aplicación.

**Naturalizar catástrofes políticas.** Una conquista, una política de exterminio o una hambruna provocada no son fases. Incorporarlas a un ciclo sin marcar su origen borra responsabilidades y sesga la estimación.

## ✅ Autoevaluación y rúbrica

Prueba a explicar, con papel y lápiz, qué distingue un ciclo de una joroba. Si alguna de estas preguntas te frena, ahí está lo que debes releer:

1. ¿Qué signos esperados tienen población, salario real e inestabilidad en cada una de las cuatro fases?
2. ¿Por qué la depresión puede ser violenta a pesar de tener salarios altos, según el modelo?
3. ¿Cuál es el contenido de la objeción de Brenner y qué tendría que añadir la TED para responderla?
4. ¿Qué demuestra y qué no demuestra el efecto Slutsky respecto de los ciclos seculares?
5. ¿Por qué las predicciones de orden de giro son más informativas que la forma de las curvas?
6. Vuelve a tu contrafáctico de la Inglaterra sin peste. ¿Qué dato regional podría hacerte cambiarlo?

El taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reglas previas | 30 % | Escritas después de ver datos | Fijadas antes, con umbrales | Incluyen qué hacer con casos ambiguos |
| Clasificación | 25 % | Intuitiva | Aplica las reglas sin excepción | Reporta sensibilidad a un umbral |
| Comparación con ruido | 25 % | Ignora la serie aleatoria | Contrasta ambas series | Explica el papel de la persistencia |
| Conclusión | 20 % | Afirma periodicidad | Separa fases de mecanismo | Separa fases, mecanismo y periodicidad |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un ciclo secular sería una oscilación larga producida desde dentro de la propia sociedad.
> - Se describe en fases: expansión, estanflación (se frena y se encarece), crisis y depresión.
> - Una sola joroba en un gráfico no es un ciclo.
> - Si asignas la fase de crisis mirando las guerras, encontrar guerras en esa fase no prueba nada.
> - Una conquista o un exterminio no son fases naturales: tienen responsables.
>
> **Si te quedas con una sola idea:** ver una subida y una bajada es fácil; demostrar que una causó la otra es el trabajo.
>
> 💡 **Tip:** Antes de seguir, separa en tu cuaderno las tres afirmaciones: hubo fases, hay mecanismo, hay ritmo. Cada una pide más pruebas que la anterior.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Texto central de la clase. Leer el capítulo teórico y después el ciclo Plantagenet, preguntando quién fijó las fechas de fase y con qué series.
- Turchin, P. (2003). *Historical Dynamics: Why States Rise and Fall*. Princeton University Press. — Formalización previa. Leer lo relativo a retardos y oscilaciones endógenas.
- Abel, W. (1980). *Agricultural Fluctuations in Europe: From the Thirteenth to the Twentieth Centuries*. Methuen. — Descripción clásica de los movimientos seculares. Leer las partes medieval y moderna mirando qué es serie y qué es interpretación.
- Le Roy Ladurie, E. (1966). *Les paysans de Languedoc*. SEVPEN. — Un gran ciclo agrario regional. Leer la síntesis con la pregunta de qué papel tienen los factores no demográficos.
- Brenner, R. (1976). *Agrarian class structure and economic development in pre-industrial Europe*. Past & Present. — La objeción de las relaciones de propiedad. Leer entero antes de aceptar cualquier motor demográfico.
- Campbell, B. M. S. (2016). *The Great Transition: Climate, Disease and Society in the Late-Medieval World*. Cambridge University Press. — Rival ambiental y epidémica. Leer los capítulos sobre el siglo XIV.
- Broadberry, S., Campbell, B. M. S., Klein, A., et al. (2015). *British Economic Growth, 1270–1870*. Cambridge University Press. — Reconstrucción de población y producto. Leer el capítulo de población atendiendo a sus supuestos.
- Wrigley, E. A., Schofield, R. S. (1981). *The Population History of England, 1541–1871: A Reconstruction*. Edward Arnold. — Base para el ciclo Tudor-Estuardo. Consultar los totales y la discusión del método.
- De Vries, J., Van der Woude, A. (1997). *The First Modern Economy: Success, Failure, and Perseverance of the Dutch Economy, 1500–1815*. Cambridge University Press. — Caso que tensiona el techo agrario. Leer la conclusión sobre el estancamiento posterior.
- Slutzky, E. (1937). *The summation of random causes as the source of cyclic processes*. Econometrica. — Advertencia estadística fundamental. Leer las figuras antes que las demostraciones.
- Bauer, A. J. (1975). *Chilean Rural Society from the Spanish Conquest to 1930*. Cambridge University Press. — Material para el contraste chileno. Leer lo relativo a mercados cerealeros y mano de obra.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C048 · Críticas y alternativas teóricas](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C083 · La bomba de riqueza y la redistribución del ingreso →](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
