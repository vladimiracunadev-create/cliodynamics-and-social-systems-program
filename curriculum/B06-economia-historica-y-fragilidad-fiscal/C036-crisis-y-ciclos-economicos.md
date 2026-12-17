<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C035 · Fragilidad fiscal y deuda](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C081 · Dinero, crédito y defaults soberanos en la larga duración →](../B06-economia-historica-y-fragilidad-fiscal/C081-dinero-credito-y-defaults-soberanos-en-la-larga-duracion.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C036 · Crisis y ciclos económicos

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — que existen crisis severas y fluctuaciones recurrentes es indiscutible; que obedezcan a ciclos de periodo regular, y cuál es su causa en cada episodio, sigue en disputa.

![Arriba una serie de números al azar; abajo la misma serie tras un promedio móvil, que muestra ondas con aspecto de ciclos económicos.](../../assets/diagramas/clases/C036.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De dos cosas: cómo describir una crisis económica para poder compararla con otra, y cómo no dejarse engañar por los ciclos. Si suavizas lo suficiente una serie aparecen ondas, y es muy tentador creer que puedes predecir la próxima.
>
> **Piénsalo así.** Es como mirar nubes hasta que les encuentras forma de perro. Una vez que lo viste, cuesta dejar de verlo. Con las series pasa igual: la pregunta es si el ciclo estaba ahí o lo pusiste tú al procesar los datos.
>
> **Al terminar vas a poder** describir una crisis por profundidad, duración y recuperación, y pedirle pruebas a quien asegure haber encontrado un ciclo.
<!-- /intro -->

## 🏛️ Caso de apertura

En los años finales de la década de 1920, la economía chilena parecía haber encontrado una salida. Una misión encabezada por Edwin Kemmerer había asesorado la creación del Banco Central en 1925, el país volvió al patrón oro a una paridad fija, el crédito externo fluía y el gobierno de Carlos Ibáñez desplegaba un programa de obras públicas. El cobre, explotado por grandes compañías estadounidenses, había tomado parte del lugar que el salitre iba cediendo.

Entre 1929 y 1932, ese arreglo se deshizo. Los precios del cobre y del nitrato se hundieron, los volúmenes exportados se desplomaron y el financiamiento externo desapareció. El valor de las exportaciones chilenas cayó en más de 80 %, y el país figura habitualmente entre los más golpeados del mundo en las comparaciones de la Depresión (Bulmer-Thomas, 2003). La defensa de la paridad drenó reservas y contrajo el dinero; en 1931 se suspendió el servicio de la deuda externa y se introdujeron controles, y en 1932 la convertibilidad era cosa del pasado. Decenas de miles de trabajadores del norte fueron trasladados hacia el centro y alimentados en albergues y ollas comunes. En el plano político, Ibáñez cayó en julio de 1931, hubo un motín de la marinería en septiembre de ese año, una «República Socialista» en junio de 1932 y una sucesión de gobiernos antes de la normalización institucional de fines de ese año.

Paul Ellsworth escribió poco después un estudio de esa economía en transición, atento a la combinación de dependencia exportadora, política monetaria y controles (Ellsworth, 1945). Charles Kindleberger situó después episodios como este dentro de una interpretación mundial de la Depresión en la que la caída de precios de productos primarios, la interrupción del crédito y la ausencia de un prestamista internacional de última instancia se refuerzan (Kindleberger, 1973).

Antes de avanzar, haz dos ejercicios. Primero, escribe qué fecha pondrías como comienzo de la crisis chilena y qué fecha como final, y con qué variable. Verás que la respuesta cambia si miras exportaciones, empleo, precios o gobiernos. Segundo, anota la frase «Chile sufre una crisis cada ocho o diez años» y pregúntate qué observación te haría rechazarla. Si no se te ocurre ninguna, ya has identificado el segundo problema de la clase.

## 🎯 Propósito

La cliodinámica convive con una tentación particular: encontrar ciclos. Si una serie de precios, de conflictos o de producto se suaviza lo bastante y se le resta una tendencia, aparecen ondas, y las ondas invitan a proyectar la siguiente. Al mismo tiempo, el campo tiene razones legítimas para estudiar dinámicas recurrentes, de los ciclos agrarios a los seculares. Lo que falta es un criterio para distinguir una regularidad que existe de otra que fabrica el procedimiento. Esa es la segunda pregunta que te quedó abierta con la frase «cada ocho o diez años».

La clase te da dos herramientas. La primera es describir una crisis con una métrica explícita de profundidad, duración y recuperación, de modo que dos episodios puedan compararse y que la fecha de inicio no dependa de lo que pasó después. La segunda es decidir si una afirmación de ciclicidad merece crédito, y para eso la someterás a tres exámenes: ¿qué se vería por puro azar (un modelo nulo)?, ¿acierta fuera de la muestra con la que se descubrió?, ¿hay un mecanismo detrás? Ambas cosas deben quedar resueltas antes de discutir las consecuencias políticas de una crisis.

El caso del bloque llega aquí a su desenlace. La economía chilena atravesó una secuencia de convulsiones entre 1914 y 1932: paralización salitrera al estallar la guerra, nuevo auge, derrumbe de posguerra, recuperación parcial y, finalmente, una de las caídas más severas registradas en la Gran Depresión. La secuencia parece un ciclo. Verás que puede leerse como fluctuaciones con causas distintas superpuestas a una tendencia de sustitución técnica, y que la diferencia entre ambas lecturas cambia lo que se puede predecir.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Identificar** picos y valles en una serie con una regla explícita y calcular profundidad, duración y tiempo de recuperación.
2. **Distinguir** pérdida transitoria, pérdida permanente de nivel y cambio de tendencia después de una crisis.
3. **Demostrar** con una simulación que suavizar ruido produce oscilaciones de apariencia regular.
4. **Explicar** por qué el método de eliminación de tendencia puede determinar el ciclo encontrado.
5. **Clasificar** episodios por origen dominante (externo, financiero, fiscal, productivo) con la evidencia que respaldaría cada etiqueta.
6. **Diseñar** la prueba fuera de muestra de una afirmación de periodicidad.

**Prerrequisitos:** series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)), producción, recursos y comercio ([C034](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md)) y fragilidad fiscal y deuda ([C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md)).

## 🧩 Conceptos clave

**Punto de giro.** Es la fecha en que una serie pasa de expansión a contracción o al revés: el pico y el valle. Para que dos personas fechen igual, se define con reglas declaradas: un máximo o mínimo local dentro de una ventana, con una amplitud mínima y con picos y valles que se alternan. La trampa es elegir la fecha por su significado político, por ejemplo señalar como pico el año anterior a un golpe de Estado porque es políticamente significativo; así se introduce el desenlace en la datación.

**Tendencia.** Es el componente de movimiento lento de una serie, el rumbo general bajo las subidas y bajadas de cada año. No existe por sí sola: siempre la define un procedimiento, ya sea una recta en logaritmos, un filtro o una regresión sobre rezagos, y conviene mostrar cuánto cambia el resultado con métodos alternativos. Un error clásico es ajustar la recta incluyendo los años posteriores a la crisis y llamar «desviación respecto de la tendencia» a la brecha contra ella: así la bonanza previa parece un exceso por construcción.

**Profundidad.** Es cuánto cae la serie desde el pico: $1 - y_{valle}/y_{pico}$, en una variable y una unidad declaradas. Si el índice pasa de 108 a 72, la profundidad es un tercio. Solo vale para comparar si se mide lo mismo: confrontar la profundidad de una crisis en exportaciones nominales con la de otra en producto real por habitante no compara crisis.

**Histéresis.** Es la persistencia de los efectos de un shock después de que el shock desaparece. La imagen es la de un resorte que, estirado en exceso, no vuelve a su largo original. Se reconoce cuando la serie permanece por debajo de una trayectoria contrafactual fijada de antemano, durante un horizonte declarado y sin tendencia a cerrar la brecha. No debe confundirse con una pérdida acumulada: una mala cosecha seguida de una cosecha normal deja un faltante, pero no histéresis en el nivel.

**Ciclo.** La palabra tiene dos sentidos que conviene separar. En el sentido débil, es la alternancia recurrente de expansiones y contracciones de duración variable. En el sentido fuerte, es una oscilación con periodo característico, como el vaivén de un péndulo. El sentido fuerte exige que la distribución de duraciones, o el espectro (la descomposición de la serie en ondas de distintos largos), se distinga de lo que produce un modelo nulo con la misma persistencia. Una media móvil de ruido blanco exhibe ondas y no tiene ciclo en sentido fuerte en el proceso original.

**Modelo nulo.** Es un generador de series sin la propiedad que se afirma, usado para saber qué se vería solo por azar. Es el grupo de control de quien busca ciclos: se fabrican muchas series con la misma longitud, persistencia y tratamiento que la serie real, se les corre exactamente el mismo procedimiento y se cuenta con qué frecuencia aparece algo tan llamativo como lo observado. Comparar una serie filtrada con ruido blanco sin filtrar favorece siempre a la hipótesis cíclica, porque la comparación no es justa.

## 📖 Desarrollo

### Origen intelectual: regularidad y escepticismo

La búsqueda de ciclos económicos es casi tan antigua como las series largas. En el siglo XIX y comienzos del XX se propusieron periodicidades de unos pocos años asociadas a inventarios, de cerca de una década asociadas a la inversión y el crédito, de dos décadas asociadas a la construcción y la migración, y ondas de alrededor de medio siglo asociadas por Nikolái Kondrátiev a precios y técnica.

La tradición empírica más disciplinada fue la del National Bureau of Economic Research. Arthur Burns y Wesley Mitchell desarrollaron un método para fechar picos y valles en muchas series a la vez y definieron los ciclos de negocios como fluctuaciones recurrentes pero no periódicas de la actividad agregada (Burns y Mitchell, 1946). Esa fórmula conserva lo observable, la alternancia compartida entre sectores, y renuncia deliberadamente al reloj.

La advertencia más profunda llegó de Eugen Slutzky, en un trabajo cuya versión inglesa apareció en 1937: sumar o promediar perturbaciones puramente aleatorias genera series que oscilan con una regularidad visual notable (Slutzky, 1937). Si la economía acumula shocks, o si el investigador suaviza los datos, habrá ondas aunque no exista ningún mecanismo oscilatorio. Desde entonces, toda afirmación de ciclicidad tiene la carga de mostrar que dice más que Slutzky.

La versión fuerte de la posición cíclica merece respeto. Existen mecanismos capaces de generar oscilaciones endógenas, con retardos entre decisión y resultado, y modelos de ese tipo se estudian en [C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md). La cuestión empírica es si los datos históricos disponibles permiten distinguirlos de shocks propagados, y con series de cien o ciento cincuenta años el número de ciclos largos observables es muy pequeño.

### Mecanismo: anatomía de una crisis exportadora

Para una economía como la chilena de 1929 puede escribirse una secuencia con eslabones observables. Primero, **shock externo**: caen la demanda y los precios de los bienes exportados. Segundo, **cierre del financiamiento**: los acreedores dejan de renovar, justo cuando más se los necesita. Tercero, **amplificación monetaria**: bajo patrón oro, que obliga a cambiar la moneda por oro a un precio fijo (la paridad), la salida de reservas obliga a contraer dinero y crédito, lo que profundiza la recesión interna. Cuarto, **amplificación fiscal**: cae la recaudación ligada al comercio y el gobierno recorta o se endeuda, como se vio en [C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md). Quinto, **cambio de régimen**: se abandona la paridad, se suspenden pagos, se imponen controles. Sexto, **recomposición**: con precios relativos nuevos se expanden actividades que sustituyen importaciones.

```mermaid
flowchart TD
    A["Caída de demanda y precios externos"] --> B["Caen exportaciones"]
    A --> C["Se corta el crédito externo"]
    B --> D["Caída de recaudación"]
    B --> E["Salida de reservas"]
    C --> E
    E --> F["Contracción monetaria bajo paridad fija"]
    D --> G["Ajuste fiscal o atrasos"]
    F --> H["Caída de actividad y empleo"]
    G --> H
    H --> I["Conflicto y crisis de gobierno"]
    E --> J["Abandono de la paridad y controles"]
    J --> K["Nuevos precios relativos"]
    K --> L["Recomposición hacia mercado interno"]
    M["Sustituto técnico del nitrato"] --> B
```
Fíjate en el nodo `M`. La sustitución del nitrato natural por nitrógeno sintético es una tendencia estructural que entra en la misma variable que el shock cíclico. Una lectura que llame «ciclo» a la suma de ambas esperará un rebote del salitre que no podía ocurrir en la escala anterior.

### Medición: fechar, medir, comparar

Una descripción comparable de una crisis necesita al menos cuatro números: **profundidad** (caída de pico a valle), **duración de la caída** (años de pico a valle), **tiempo de recuperación** (años desde el valle hasta volver al nivel del pico) y **pérdida acumulada** (suma de brechas respecto de una referencia declarada). Dos crisis con la misma profundidad pueden diferir en un factor de cinco en pérdida acumulada.

La recuperación merece una advertencia aritmética: tras una caída de una fracción $c$, se necesita un aumento de $c/(1-c)$ para volver. Una caída de 20 % requiere subir 25 %; una de 50 %, subir 100 %. Y merece una advertencia empírica: volver al nivel anterior no significa volver a la trayectoria anterior. Valerie Cerra y Sweta Saxena estudiaron un panel amplio de países y encontraron que, después de crisis financieras y de ciertos episodios políticos, el producto tiende a no recuperar gran parte de lo perdido respecto de su senda previa (Cerra y Saxena, 2008).

La calidad de las series antiguas introduce otra trampa. Christina Romer mostró que la impresión de que el ciclo estadounidense anterior a la Primera Guerra Mundial era mucho más volátil que el posterior a la Segunda se debía en parte al modo en que se habían construido las estimaciones tempranas de producto, apoyadas en sectores de materias primas y bienes especialmente volátiles (Romer, 1989). El método de reconstrucción puede fabricar amplitud. Para América Latina, donde las series antiguas de producto se apoyan con frecuencia en el comercio exterior, la advertencia se aplica con fuerza.

### Variantes: el filtro decide

Entre la serie y el ciclo suele haber un paso de eliminación de tendencia, y ese paso puede determinar el resultado. Charles Nelson y Heejoon Kang mostraron que si una serie es un paseo aleatorio (cada valor es el anterior más un empujón al azar, sin volver a un nivel fijo) y se le resta una tendencia lineal, los residuos exhiben una periodicidad espuria cuya longitud depende del largo de la muestra (Nelson y Kang, 1981). James Hamilton formuló más tarde una crítica directa al filtro Hodrick-Prescott, un método de uso muy extendido para separar tendencia y ciclo: introduce dinámicas que no están en los datos, tiene problemas serios en los extremos de la muestra y sus parámetros habituales carecen de buena justificación; propuso como alternativa una regresión sobre valores rezagados (Hamilton, 2018).

Para el trabajo histórico se siguen tres reglas. Reportar la serie sin filtrar junto a la filtrada. Correr el análisis con al menos dos métodos de tendencia. Y no interpretar nunca los últimos años de una serie filtrada con un método bilateral (que, para cada año, usa datos de antes y de después), porque esos valores cambiarán cuando lleguen datos nuevos, lo que es especialmente grave si se pretende emitir una alerta.

### Clasificación: no todas las crisis son la misma

Carmen Reinhart y Kenneth Rogoff reunieron una base de larga duración que distingue crisis bancarias, cambiarias, inflacionarias y de deuda externa e interna, y documentaron que tienden a presentarse encadenadas y a repetirse en formas reconocibles a través de países y siglos (Reinhart y Rogoff, 2009). La tipología es útil siempre que se recuerde que clasifica manifestaciones. Una misma causa puede producir las cinco.

Para un modelo de inestabilidad resulta más informativa una clasificación por canal dominante. Una crisis **externa** se anuncia en términos de intercambio o en la demanda de socios comerciales. Una **financiera**, en crédito previo y balances bancarios. Una **fiscal**, en la base de ingresos y el calendario de vencimientos. Una **productiva**, en cosechas, epidemias, desastres o agotamiento. La prueba de cada etiqueta es temporal y comparativa: el indicador correspondiente debe moverse antes, y las unidades más expuestas a ese canal deben sufrir más.

### Frontera: de la crisis económica a la crisis política

El eslabón que más interesa a la cliodinámica es también el menos establecido. Es fácil encontrar crisis políticas precedidas de crisis económicas, 1931-1932 en Chile entre ellas. Es igualmente fácil encontrar contracciones severas absorbidas sin ruptura institucional y rupturas en años de crecimiento. La pregunta productiva es condicional: bajo qué configuración de coalición, capacidad fiscal, organización de los afectados y alternativas disponibles un shock de cierto tamaño se traduce en caída de gobierno.

Formularla así exige una muestra que incluya los no eventos, una medida de la crisis económica construida sin mirar el desenlace político y atención a la causalidad inversa, porque la expectativa de inestabilidad provoca fuga de capitales y caída de la inversión. Esos problemas se retoman en [C046](../B08-teoria-estructural-demografica/C046-estres-estatal.md) para el estrés estatal y en [C106](../B14-guerra-revolucion-y-colapso/C106-golpes-de-estado-y-quiebre-democratico.md) para golpes de Estado. Aquí basta con fijar la disciplina: la variable económica se fecha y se mide primero, con sus propias reglas.

## 🧮 Ejemplo trabajado

![Índice ficticio de producto por habitante durante doce años con pico 108 y valle 72; la pérdida acumulada es 1,3 años de producto contra el nivel del pico y 2,9 contra la tendencia previa.](../../assets/diagramas/clases/C036-ejemplo.svg)

Tomemos un índice **ficticio** de producto por habitante de una república exportadora durante doce años. Queremos describir su crisis con cuatro números y luego ver cuánto depende la «pérdida» de la referencia elegida.

| Año | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Índice (ficticio) | 100 | 104 | 108 | 97 | 81 | 72 | 79 | 88 | 95 | 101 | 109 | 112 |

**Paso 1. Puntos de giro.** Con la regla «máximo anterior a una caída de al menos 10 % y mínimo anterior a una recuperación de al menos 10 %», el pico está en el año 2, con 108, y el valle en el año 5, con 72.

**Paso 2. Profundidad y duración.** La profundidad es

$$
1-\frac{72}{108}\approx 33{,}3\,\%,
$$

y la caída dura tres años. Para volver a 108 desde 72 hace falta un aumento de 50 %.

**Paso 3. Recuperación.** El índice supera 108 por primera vez en el año 10, con 109. El tiempo de recuperación desde el valle es de cinco años y el episodio completo, de pico a recuperación, de ocho.

**Paso 4. Pérdida acumulada contra el nivel del pico.** Sumamos la distancia a 108 en los años 3 a 9: $11+27+36+29+20+13+7 = 143$ puntos. Expresada en años de producto de pico, $143/108\approx 1{,}32$. La economía perdió el equivalente de un año y un tercio de su mejor nivel.

**Paso 5. Pérdida acumulada contra la tendencia previa.** Entre los años 0 y 2 el índice creció 4 puntos por año. Si la referencia es la prolongación lineal de esa senda, el valor esperado en el año $t$ es $100+4t$. Para los años 3 a 11 la referencia es 112, 116, 120, 124, 128, 132, 136, 140, 144 y las brechas son 15, 35, 48, 45, 40, 37, 35, 31, 32, que suman 318. En años de producto de pico, $318/108\approx 2{,}94$. La pérdida más que se duplica, y en el año 11, ya «recuperado», el índice sigue 32 puntos por debajo de la referencia.

**Paso 6. Decidir qué se puede afirmar.** Con estos datos es seguro decir que hubo una caída de un tercio y que se tardó ocho años en recuperar el nivel. La magnitud de la pérdida acumulada, en cambio, va de 1,3 a 2,9 años de producto según se suponga que la economía habría quedado estancada en su pico o que habría seguido creciendo al ritmo de dos años de bonanza. Ninguna referencia es inocente: la primera ignora el crecimiento posible y la segunda extrapola un auge. El informe honesto entrega ambas y argumenta cuál corresponde a la pregunta. Si la pregunta es por expectativas frustradas de la población, la segunda puede ser pertinente; si es por costo material frente a lo ya alcanzado, la primera.

## 💻 Práctica en código

El programa reproduce el hallazgo de Slutzky con series **sintéticas**. Genera miles de series de ruido blanco de 150 años, que por construcción no contienen ciclo alguno, y les aplica medias móviles de distinta ventana. Para cada serie suavizada localiza los picos, calcula la distancia media entre ellos y la irregularidad de esa distancia. Así puede verse qué «periodo» produce el procedimiento por sí solo.

```python
import random
from statistics import mean, pstdev

def media_movil(xs, k):
    if k == 1:
        return list(xs)
    s, out = sum(xs[:k]), []
    out.append(s / k)
    for i in range(k, len(xs)):
        s += xs[i] - xs[i - k]
        out.append(s / k)
    return out

def distancias_entre_picos(xs):
    picos = [i for i in range(1, len(xs) - 1) if xs[i - 1] < xs[i] >= xs[i + 1]]
    return [b - a for a, b in zip(picos, picos[1:])]

def experimento(k, pasadas, reps=1500, n=150):
    rng = random.Random(36)
    todas = []
    for _ in range(reps):
        xs = [rng.gauss(0, 1) for _ in range(n)]
        for _ in range(pasadas):
            xs = media_movil(xs, k)
        todas += distancias_entre_picos(xs)
    m = mean(todas)
    return m, pstdev(todas) / m

print("tratamiento                 anos entre picos   irregularidad")
for nombre, k, p in (("sin suavizar", 1, 1), ("media movil 5", 5, 1),
                     ("media movil 5, dos veces", 5, 2), ("media movil 11, tres veces", 11, 3)):
    m, cv = experimento(k, p)
    print(f"{nombre:27s} {m:8.1f}           {cv:6.2f}")
```

La primera fila corresponde al ruido sin tratar: un pico cada tres años aproximadamente, que es lo que ocurre en cualquier secuencia de números independientes. Con una media móvil de cinco años la distancia entre picos aumenta, y con suavizados repetidos y ventanas mayores aparecen ondas bastante más largas. Nada cambió en el proceso generador; cambió lo que hizo el analista.

La última columna es el coeficiente de variación de las distancias, es decir, cuánto varían en relación con su promedio: cuanto más cerca de cero, más regular el supuesto ciclo. Aunque no llega a cero, una secuencia de ondas suaves de este tipo, vista en un gráfico, se percibe como mucho más ordenada de lo que es. La prueba práctica que se desprende es inmediata: ante una serie real con un ciclo declarado, aplica exactamente el mismo tratamiento a ruido, o a un proceso autorregresivo (uno en que cada valor depende en parte del anterior) con la misma persistencia, y compara. Como extensión, sustituye el ruido blanco por un paseo aleatorio, réstale una recta ajustada por mínimos cuadrados y comprueba la advertencia de Nelson y Kang variando la longitud de la serie.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas firmes, de naturaleza distinta. Una es empírica: las economías de mercado históricas experimentan contracciones recurrentes, algunas muy profundas, y la Gran Depresión fue excepcionalmente severa en Chile, como lo muestran fuentes comerciales, fiscales, monetarias y laborales independientes entre sí. La otra es matemática: el suavizado y ciertos métodos de eliminación de tendencia pueden generar oscilaciones espurias, un resultado documentado desde Slutzky (1937) y Nelson y Kang (1981).

Con un poco menos de seguridad se afirma que determinadas crisis, en particular las financieras, dejan pérdidas persistentes de producto respecto de la senda anterior (Cerra y Saxena, 2008), y que los distintos tipos de crisis tienden a encadenarse (Reinhart y Rogoff, 2009). La magnitud depende de la referencia contrafactual y de la datación, como viste en el ejemplo, donde la misma crisis costó 1,3 o 2,9 años de producto según la referencia.

La existencia de ondas largas, de periodo característico, en la actividad económica sigue en discusión. Con datos aceptables solo hay unos pocos ciclos largos observables, demasiado pocos para pruebas potentes, y los resultados son sensibles al filtro. También se debate el peso relativo de los shocks externos, la política monetaria bajo patrón oro y las decisiones domésticas en episodios concretos, incluido el chileno.

Lo que no puede decirse es que se pueda predecir la fecha de la próxima crisis a partir de la periodicidad pasada, que una crisis económica de determinado tamaño produzca por sí sola un quiebre institucional, ni que haber recuperado el nivel previo signifique que no quedaron daños. Tampoco es evidencia de un mecanismo que una serie filtrada coincida con una lista de episodios políticos elegidos por el propio autor.

## 🌎 Desde Chile y América Latina

La secuencia chilena de 1914 a 1932 contiene varias crisis de naturaleza distinta. La de 1914 fue un corte súbito de mercados y de transporte por la guerra, seguido de un auge inducido por la propia guerra. La de la posguerra combinó inventarios acumulados de nitrato, caída de la demanda militar y competencia del nitrógeno sintético. La de 1929-1932 sumó colapso de precios, cierre del crédito y defensa de una paridad. Encadenarlas bajo la palabra «ciclo» oculta que en cada una cambió el canal dominante, mientras que por debajo avanzaba una pérdida estructural del mercado salitrero.

La salida también es parte del caso. Con controles cambiarios, depreciación y protección, la producción manufacturera para el mercado interno se expandió durante la década de 1930, y en 1939 se creó la Corporación de Fomento de la Producción, en un contexto marcado además por el terremoto de Chillán. La industrialización dirigida por el Estado fue, entre otras cosas, una respuesta institucional a la experiencia de la Depresión (Bértola y Ocampo, 2012).

En perspectiva regional, la crisis de 1929 golpeó de modo desigual según producto exportado, régimen monetario, endeudamiento previo y capacidad de respuesta. Varios países suspendieron pagos; Argentina mantuvo el servicio de gran parte de su deuda nacional. Brasil sostuvo demanda en parte mediante su política cafetalera. Esa variación permite preguntas comparativas, con la cautela del problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)), porque los gobiernos se observaban y compartían acreedores y asesores, la misión Kemmerer entre ellos.

La década de 1980 ofrece un segundo laboratorio regional, con la crisis de la deuda, y Chile volvió a figurar entre los países con contracciones más fuertes, en 1982. Comparar 1931 y 1982 es un buen ejercicio de humildad cíclica: se parecen en el canal externo y financiero, difieren en régimen político, estructura exportadora e instituciones de rescate, y el intervalo entre ambos no autoriza a inferir periodo alguno.

## 🛠️ Taller y ejercicios

**Taller: dictamen sobre un ciclo.** Busca una afirmación publicada de periodicidad económica o sociopolítica. Escribe un dictamen de dos páginas que responda: cuál es la serie y de dónde viene; qué transformaciones se le aplicaron; cuántos ciclos completos contiene; qué modelo nulo sería justo; qué predicción fuera de muestra hace y si ha sido comprobada; y qué mecanismo propone, con al menos una implicación observable distinta de la propia onda. Cierra con una de tres calificaciones: regularidad respaldada, patrón sugestivo sin prueba suficiente o artefacto probable. Si lo haces con otras personas, cada una puede dictaminar por separado y comparar después las calificaciones.

**Ejercicio 1 (básico).** Un índice de exportaciones cae de 250 a 45. Calcula la profundidad y el aumento porcentual necesario para volver al nivel inicial.

<details>
<summary>Solución</summary>

La profundidad es $1-45/250 = 82\,\%$. Para volver a 250 desde 45 hace falta multiplicar por $250/45\approx 5{,}56$, es decir, un aumento de 456 %. La asimetría entre caída y recuperación se vuelve extrema en colapsos grandes.

</details>

**Ejercicio 2 (básico-intermedio).** Dos crisis ficticias tienen profundidad de 15 %. En la primera, la serie va 100, 85, 100. En la segunda, 100, 85, 86, 88, 90, 93, 96, 100. Calcula la pérdida acumulada respecto del nivel 100 en cada una.

<details>
<summary>Solución</summary>

Primera: la única brecha es 15, de modo que se pierden 0,15 años de producto de pico. Segunda: las brechas son 15, 14, 12, 10, 7 y 4, que suman 62, es decir, 0,62 años. Con idéntica profundidad, la segunda crisis costó más de cuatro veces lo que la primera. La profundidad sola es una mala medida de severidad.

</details>

**Ejercicio 3 (intermedio).** Un autor suaviza una serie anual de motines de 120 años con una media móvil de 15 años, observa tres grandes ondas y concluye que existe un ciclo de cuarenta años. Enumera tres análisis que exigirías antes de aceptar la conclusión.

<details>
<summary>Solución</summary>

Primero, mostrar la serie sin suavizar y el efecto de variar la ventana, por ejemplo 5, 10 y 20 años: si el periodo se mueve con la ventana, es del filtro. Segundo, aplicar el mismo procedimiento a miles de series de un modelo nulo con la misma persistencia y reportar con qué frecuencia aparecen tres ondas de amplitud comparable. Tercero, reservar un tramo final o un país no usado para comprobar la predicción de fase. Con tres ondas, además, la incertidumbre sobre el periodo es grande incluso si hubiera oscilación.

</details>

**Ejercicio 4 (intermedio-avanzado).** En un panel ficticio de 40 años-país hubo 10 años con crisis económica severa. En 4 de ellos cayó el gobierno al año siguiente. En los 30 años sin crisis, el gobierno cayó al año siguiente en 6. Calcula el riesgo relativo y escribe la conclusión prudente.

<details>
<summary>Solución</summary>

El riesgo tras crisis es $4/10 = 40\,\%$ y sin crisis $6/30 = 20\,\%$: riesgo relativo 2. Pero la mayoría de las crisis, seis de diez, no fue seguida de caída, y seis de las diez caídas ocurrieron sin crisis previa. Con números tan pequeños, mover dos casos cambia sustancialmente el cociente. La conclusión prudente es que los datos son compatibles con un aumento del riesgo, que la crisis no es necesaria ni suficiente y que hacen falta intervalos, controles de dependencia entre años del mismo país y una discusión de causalidad inversa.

</details>

**Ejercicio 5 (avanzado).** Diseña una estrategia para distinguir, en el Chile de 1919-1932, cuánto de la caída del empleo salitrero se debió a sustitución técnica y cuánto a la Depresión mundial.

<details>
<summary>Solución</summary>

Una estrategia combina tiempo y comparación. La sustitución predice una caída de la participación del nitrato natural en la oferta mundial de nitrógeno fijado *antes* de 1929; la Depresión predice una caída de la demanda total de nitrógeno después. Puede descomponerse el volumen chileno en demanda mundial por participación de mercado y atribuir cambios a cada factor, con una descomposición logarítmica. Como control, otras exportaciones mineras chilenas sin un sustituto sintético comparable, en particular el cobre, informan sobre el componente cíclico. Amenazas: la participación de mercado respondía también a decisiones de cartelización y a política chilena de precios, y la propia Depresión alteró los precios relativos entre producto natural y sintético por vía de protección en los países compradores.

</details>

## ⚠️ Errores frecuentes

**Encontrar el ciclo después de suavizar.** Si la onda solo se ve en la serie filtrada, la primera hipótesis debe ser que la produjo el filtro.

**Fechar con el desenlace.** Elegir como inicio o final de la crisis una fecha políticamente célebre mezcla la variable explicativa con la explicada.

**Contar solo crisis que terminaron mal.** Una muestra de contracciones seguidas de revoluciones confirma cualquier teoría sobre crisis y revoluciones. Los no eventos son la mitad de la evidencia.

**Confundir recuperación del nivel con recuperación de la trayectoria.** Volver al producto del pico diez años después puede ser compatible con una pérdida permanente grande.

**Tratar tendencia estructural como fase baja.** Un sector desplazado por un sustituto no está en la parte inferior de un ciclo. Esperar el rebote fue, en el caso del salitre, un error con costos reales.

**Extrapolar periodicidad.** «Han pasado diez años, toca crisis» no es un pronóstico. Sin un mecanismo con implicaciones verificables, la distancia a la crisis anterior es una guía muy débil.

## ✅ Autoevaluación y rúbrica

Alguien te muestra un gráfico lleno de ondas y asegura que anuncia la próxima crisis. Antes de responderle, escribe con tus palabras cómo contestarías estas preguntas, y revisa después qué te costó:

1. ¿Qué diferencia hay entre ciclo en sentido débil y en sentido fuerte?
2. Explica, como si hablaras con alguien sin formación estadística, por qué promediar ruido produce ondas.
3. ¿Cuáles son los cuatro números mínimos para describir una crisis y qué añade cada uno?
4. ¿Por qué no deben interpretarse los últimos años de una serie tratada con un filtro bilateral?
5. ¿Qué advertencia se desprende del trabajo de Romer para series latinoamericanas construidas desde el comercio exterior?
6. ¿Qué debe contener una muestra para poder decir algo sobre crisis económicas y caída de gobiernos?

El dictamen sobre un ciclo se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Procedencia y transformaciones | 20 % | No identifica la serie | Documenta fuente y filtro | Muestra la serie sin tratar |
| Modelo nulo | 25 % | Ausente | Nulo pertinente | Nulo con igual persistencia y tratamiento |
| Prueba fuera de muestra | 20 % | No la considera | La describe | Evalúa fase y periodo por separado |
| Mecanismo | 20 % | Invoca la onda misma | Propone un mecanismo | Deriva una implicación independiente |
| Calificación final | 15 % | No se sigue | Coherente | Indica qué dato la cambiaría |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una crisis se describe diciendo cuánto cayó, cuánto duró y cómo se recuperó.
> - Las fechas de inicio y término se fijan con reglas, no con eventos políticos famosos.
> - Suavizar o filtrar datos puede fabricar ondas.
> - Hay que contar también las crisis que no terminaron mal.
> - Un sector reemplazado por un sustituto no está esperando rebotar.
>
> **Si te quedas con una sola idea:** ver un ciclo es fácil; lo difícil es mostrar que no lo fabricaste tú.
>
> 💡 **Tip:** Ante cualquier gráfico con ondas, pide ver la serie sin suavizar.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Burns, A. F., Mitchell, W. C. (1946). *Measuring Business Cycles*. National Bureau of Economic Research. — Método clásico de datación. Leer primero la definición de ciclo y preguntarse por qué excluye la periodicidad.
- Slutzky, E. (1937). *The summation of random causes as the source of cyclic processes*. Econometrica. — Demostración de que acumular azar genera ondas. Mirar los gráficos antes que las fórmulas.
- Nelson, C. R., Kang, H. (1981). *Spurious periodicity in inappropriately detrended time series*. Econometrica. — Advertencia sobre restar tendencias lineales a paseos aleatorios. Leer la relación entre periodo espurio y largo de muestra.
- Hamilton, J. D. (2018). *Why you should never use the Hodrick-Prescott filter*. The Review of Economics and Statistics. — Crítica y alternativa al filtro más usado. Atender al problema de los extremos.
- Romer, C. D. (1989). *The prewar business cycle reconsidered: New estimates of gross national product, 1869–1908*. Journal of Political Economy. — Muestra cómo la reconstrucción puede fabricar volatilidad. Leer pensando en series latinoamericanas.
- Cerra, V., Saxena, S. C. (2008). *Growth dynamics: The myth of economic recovery*. American Economic Review. — Evidencia sobre pérdidas persistentes tras crisis. Leer atendiendo a la referencia contrafactual.
- Reinhart, C. M., Rogoff, K. S. (2009). *This Time Is Different: Eight Centuries of Financial Folly*. Princeton University Press. — Tipología y base de larga duración de crisis. Empezar por los capítulos de definiciones.
- Kindleberger, C. P. (1973). *The World in Depression, 1929–1939*. University of California Press. — Interpretación internacional de la Depresión. Leer los capítulos sobre precios de productos primarios.
- Ellsworth, P. T. (1945). *Chile: An Economy in Transition*. Macmillan. — Estudio de la economía chilena en la crisis y su salida. Leer la parte sobre política monetaria y controles.
- Bulmer-Thomas, V. (2003). *The Economic History of Latin America since Independence*. Cambridge University Press. — Síntesis comparada de 1929 en la región. Leer el capítulo sobre la Depresión.
- Bértola, L., Ocampo, J. A. (2012). *The Economic Development of Latin America since Independence*. Oxford University Press. — Contexto de la salida industrializadora y de la crisis de la deuda. Leer los capítulos sobre industrialización dirigida por el Estado.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C035 · Fragilidad fiscal y deuda](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C081 · Dinero, crédito y defaults soberanos en la larga duración →](../B06-economia-historica-y-fragilidad-fiscal/C081-dinero-credito-y-defaults-soberanos-en-la-larga-duracion.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
