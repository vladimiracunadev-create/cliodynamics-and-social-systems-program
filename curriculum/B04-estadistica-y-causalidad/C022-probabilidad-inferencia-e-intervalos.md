<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C021 · Regresión lineal y residuos](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C023 · Panel y efectos fijos →](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C022 · Probabilidad, inferencia e intervalos

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la teoría de intervalos y contrastes está bien establecida bajo sus supuestos; en datos históricos la dificultad principal es que esos supuestos, en particular la independencia, suelen fallar.

![Árbol de decisiones de análisis que se bifurcan: de muchas combinaciones posibles, solo una da p igual a 0,03 y es la que se publica.](../../assets/diagramas/clases/C022.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la pregunta que venía flotando: ¿esto no habrá salido así de pura casualidad? Vas a ver cómo se le pone un margen de incertidumbre a una estimación, qué promete ese margen y por qué con datos históricos es fácil que parezca más angosto de lo que es.
>
> **Piénsalo así.** Imagina que pruebas un restaurante tres veces y las tres comes bien. Algo sabes, pero poco. Y si fueron tres días seguidos con el mismo cocinero de reemplazo, en realidad tienes algo parecido a una sola visita.
>
> **Al terminar vas a poder** leer un intervalo de confianza sin atribuirle cosas que no dice, y notar cuándo está demasiado angosto porque los datos se parecen entre sí.
<!-- /intro -->

## 🏛️ Caso de apertura

Una estudiante quiere saber si los años caros tienen más motines en una villa sintética de la que dispone de sesenta años de registros. Empieza por definir «año caro» como aquel cuyo precio supera la mediana. No encuentra gran cosa. Prueba con el cuartil superior. Mejor. Prueba con «precio 20 % por encima del promedio de los tres años anteriores». Peor. Con el promedio de los cinco anteriores. Mejor. Descubre después que si cuenta los motines del año siguiente en lugar de los del mismo año, la diferencia crece. Y que si excluye la década en que hubo guerra, porque la guerra es un caso aparte, el valor p baja a 0,03.

Al cabo de una tarde tiene un resultado: «Los años en que el precio superó en 20 % el promedio de los cinco anteriores fueron seguidos de significativamente más motines ($p=0{,}03$), excluido el período bélico». Cada decisión fue razonable cuando la tomó. Ninguna fue deshonesta. Y el valor p que informa es falso.

Es falso en un sentido preciso. Un valor p de 0,03 significa que, *si no hubiera relación y se hubiera realizado exactamente este análisis, fijado de antemano*, un resultado al menos tan extremo aparecería tres veces de cada cien. Pero el análisis no estaba fijado. La estudiante habría informado cualquiera de varias decenas de combinaciones si alguna hubiese dado por debajo de 0,05. La probabilidad relevante es la de que **alguna** de esas combinaciones dé 0,03 o menos cuando no hay nada, y esa probabilidad puede ser diez veces mayor.

Simmons, Nelson y Simonsohn mostraron este mecanismo con datos experimentales: un puñado de grados de libertad de apariencia inocente permite presentar como significativa casi cualquier cosa (Simmons, Nelson y Simonsohn, 2011). Gelman y Loken añadieron que ni siquiera hace falta probar muchas cosas: basta con que la elección del análisis dependa de los datos, de modo que con otros datos se hubiera elegido otro, lo que llamaron el jardín de los senderos que se bifurcan (Gelman y Loken, 2014).

La historia cuantitativa es especialmente vulnerable. Los datos existen antes que la pregunta, el investigador suele conocer los episodios de memoria antes de codificarlos y casi toda exclusión tiene una justificación historiográfica disponible. Esta clase termina, por eso, con un preregistro.

## 🎯 Propósito

El resultado de la estudiante, p = 0,03, se ve convincente. Pero fíjate en que la duda que flotaba en las tres clases anteriores sigue sin respuesta: **¿podría esto haber salido por casualidad?** Diez años de carestía con seis motines suena a mucho. Con solo diez años, sin embargo, ¿cuánto es «mucho»? La inferencia estadística existe para contestar eso, y lo hace con una idea peculiar: imagina que tus datos son una realización entre muchas que el mismo proceso podría haber producido, y describe cuánto variarían tus cálculos a lo largo de todas ellas. En un ensayo clínico la imagen es casi literal, porque se puede repetir el experimento. Para el siglo XVIII de una villa, que ocurrió una sola vez, exige pensar con cuidado qué se está suponiendo. Esta clase no esquiva esa incomodidad.

Vas a aprender qué intervalo adjuntar a una estimación histórica y qué dice exactamente ese intervalo, y aprenderás a calcularlo a mano para una diferencia de proporciones. Verás por qué cien años que se parecen entre sí no equivalen a cien observaciones, y por qué un valor p pequeño puede ser, simplemente, el producto de haber buscado hasta encontrarlo. También harás un contraste por permutación, que se puede explicar a un historiador sin una sola fórmula, y terminarás escribiendo un preregistro, es decir, un plan de análisis anotado antes de mirar la relación de interés.

Detrás de todo eso hay una distinción que atraviesa el bloque y el programa: la incertidumbre muestral (lo que habría cambiado con otra muestra) es solo una de las incertidumbres. Ningún intervalo de confianza contiene información sobre un escribano que mentía.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular e interpretar** un intervalo de confianza para una diferencia de proporciones, enunciando qué propiedad garantiza y cuál no.
2. **Realizar** un contraste por permutación y explicar su hipótesis nula en lenguaje histórico.
3. **Estimar** un tamaño muestral efectivo bajo autocorrelación de primer orden y explicar su efecto sobre los intervalos.
4. **Aplicar** el bootstrap ordinario y el bootstrap por bloques, y decidir cuál corresponde a una serie temporal.
5. **Cuantificar** la inflación de falsos positivos producida por probar muchas especificaciones y proponer un remedio.
6. **Distinguir** incertidumbre muestral, incertidumbre de medición e incertidumbre de modelo en un resultado concreto.
7. **Redactar** un preregistro de media página para la pregunta del trigo.

**Prerrequisitos:** estadística descriptiva ([C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md)), correlación y covarianza ([C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)), regresión lineal y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)). La noción de proceso estocástico se introdujo en [C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md) y la de valores faltantes en [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md).

## 🧩 Conceptos clave

**Modelo de probabilidad.** Piensa en una máquina de la que podrías sacar muchas versiones del siglo: años buenos y malos, con motines y sin ellos. El modelo de probabilidad es la descripción de esa máquina, es decir, una regla explícita, en fórmulas o en código, que produce conjuntos de datos sintéticos comparables con el observado. Si dices «los motines tienen un componente aleatorio» sin aclarar si los años son independientes entre sí, todavía no tienes modelo, y de esa aclaración dependerá el intervalo.

**Intervalo de confianza.** Es un rango calculado con un procedimiento que, repetido muchas veces sobre muestras nuevas, contiene el valor verdadero en una fracción fijada de ellas, por ejemplo el 95 % (Neyman, 1937). La garantía es del procedimiento, no de un intervalo en particular. Por eso la frase «hay un 95 % de probabilidad de que el efecto esté entre 0,06 y 0,74» no describe un intervalo de confianza: esa lectura requiere un análisis bayesiano, materia de [C077](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md).

**Valor p.** Responde a una pregunta muy específica: si no hubiera ninguna relación (la hipótesis nula) y yo hiciera exactamente este análisis, ¿qué tan seguido saldría un resultado al menos tan extremo como el mío? Para calcularlo especificas la nula, el estadístico y la dirección, y cuentas qué fracción de las realizaciones sin relación igualan o superan lo observado. Un $p=0{,}03$ no significa que haya 3 % de probabilidad de que la nula sea cierta (Wasserstein y Lazar, 2016), y es la confusión más extendida.

**Tamaño muestral efectivo.** Si cada año se parece mucho al anterior, un año nuevo te da menos información que uno independiente. El tamaño muestral efectivo es el número de observaciones independientes que darían la misma precisión que tu muestra dependiente. Para la media de una serie larga con autocorrelación de primer orden $\rho$, es aproximadamente $n_{\text{ef}}=n(1-\rho)/(1+\rho)$. Por la misma razón, interpolar una serie decenal para obtener valores anuales multiplica las filas por diez sin añadir una sola observación efectiva.

**Remuestreo.** Cuando no sabes cómo variaría tu estadístico, puedes simularlo: generas muchas muestras nuevas a partir de la que ya tienes y recalculas cada vez. El bootstrap lo hace extrayendo observaciones con reemplazo (o bloques de ellas) y repitiendo el cálculo. Sirve si respetas la estructura de los datos; si lo aplicas año por año a una serie persistente, rompes la dependencia que querías conservar y obtienes intervalos demasiado estrechos.

**Multiplicidad.** Cuanto más buscas, más seguro es que encuentres algo. La multiplicidad es el aumento de la probabilidad de al menos un falso positivo cuando haces muchos contrastes o permites muchas versiones de uno. Con $m$ contrastes independientes de nulas verdaderas a nivel $\alpha$, la probabilidad de al menos un rechazo es $1-(1-\alpha)^m$. No hay problema en informar veinte contrastes fijados de antemano, todos y con su corrección; el problema es hacer veinte e informar uno.

## 📖 Desarrollo

### Origen intelectual: dos ideas cosidas a la fuerza

Lo que se enseña como «inferencia estadística» es la fusión de dos programas que sus propios autores consideraban incompatibles, y conocer esa pelea ayuda a entender por qué el valor p se lee tan mal. Ronald Fisher desarrolló en los años veinte y treinta el contraste de significación: una hipótesis nula, un valor p como medida continua de la evidencia contra ella y ninguna regla automática de decisión. Jerzy Neyman y Egon Pearson desarrollaron una teoría de decisiones: dos hipótesis, tasas de error fijadas de antemano y un procedimiento cuya virtud es su comportamiento en el largo plazo. Neyman construyó sobre esa base la teoría de los intervalos de confianza (Neyman, 1937).

La práctica posterior combinó el valor p de uno con el umbral de los otros y produjo el ritual de $p<0{,}05$. Las consecuencias han sido lo bastante serias como para que la American Statistical Association publicara en 2016 una declaración sobre qué es y qué no es un valor p (Wasserstein y Lazar, 2016), y Greenland y coautores, una guía con un catálogo de malinterpretaciones frecuentes de valores p, intervalos y potencia (Greenland et al., 2016). Ambos textos son cortos y deberían leerse antes de arbitrar cualquier artículo.

### Qué es «repetir» el siglo XVIII

El lenguaje frecuentista habla de muestras repetidas. Cuando la unidad es un año de una villa que ya ocurrió, hay tres maneras de darle sentido.

La primera es el **muestreo de archivo**: los años observados son una muestra de los años que existieron, porque solo sobrevivieron algunos libros. Aquí la aleatoriedad está en la conservación, y el problema es que la conservación rara vez es aleatoria.

La segunda es el **superproceso**: imaginamos que el clima, las decisiones menudas y los accidentes podrían haberse combinado de otro modo bajo la misma estructura social, y que nos interesa esa estructura. Es la interpretación implícita en casi toda regresión histórica. Es legítima y es un supuesto.

La tercera es la **asignación hipotética**: tomamos los años como dados y preguntamos si la manera en que se emparejaron precios y motines se distingue de un emparejamiento al azar. Es la interpretación del contraste por permutación, y tiene la ventaja de no requerir ninguna población imaginaria.

Escribir en el artículo cuál de las tres se está usando mejora el artículo. Si la base de datos contiene *todas* las villas de la provincia en *todos* los años del siglo, la primera interpretación desaparece, y sin la segunda no hay nada que inferir: la diferencia observada es la diferencia.

### Intervalos: qué garantizan

Tomemos el caso más sencillo, el de comparar dos proporciones. En $n_1$ años caros hubo motín en una fracción $\hat{p}_1$ y en $n_0$ años corrientes en una fracción $\hat{p}_0$. La diferencia $\hat{p}_1-\hat{p}_0$ tiene, si los años son independientes, un error estándar aproximado

$$
\widehat{\mathrm{ee}}=\sqrt{\frac{\hat{p}_1(1-\hat{p}_1)}{n_1}+\frac{\hat{p}_0(1-\hat{p}_0)}{n_0}},
$$

y el intervalo aproximado al 95 % es la diferencia más o menos 1,96 errores estándar. Tres observaciones sobre esta fórmula.

Primero, la precisión crece con la raíz del tamaño muestral: para reducir a la mitad el ancho hay que cuadruplicar los años. Segundo, la precisión la manda el grupo pequeño: tener doscientos años corrientes no compensa tener ocho caros, y los años de crisis son siempre pocos. Tercero, la aproximación normal es mala con celdas pequeñas o proporciones cercanas a 0 o 1; con dos motines en un grupo, el intervalo debe calcularse por métodos exactos o de puntaje, y conviene decirlo.

Un intervalo ancho es un resultado. «La diferencia está entre 6 y 74 puntos porcentuales» informa de dos cosas a la vez: que probablemente es positiva y que no sabemos si es trivial o enorme. Sustituir esa frase por «la diferencia es significativa» destruye la mitad de la información.

### Permutación: el contraste que se entiende

El contraste por permutación tiene una lógica que se puede explicar a un historiador sin una sola fórmula. Escribe cada año en una tarjeta, con su precio por delante y si hubo motín por detrás. Si el precio no tuviera nada que ver, daría lo mismo cómo se emparejaran los anversos con los reversos. Baraja los reversos, vuelve a pegarlos y calcula la diferencia. Hazlo diez mil veces. La fracción de barajadas que produce una diferencia tan grande como la observada es el valor p.

Su supuesto es que, bajo la nula, los años son **intercambiables**. Y ahí está la trampa en series temporales: si tanto los años caros como los conflictivos vienen en rachas, barajar año por año compara el mundo real con mundos sin rachas, y el contraste rechaza demasiado. La solución es barajar de una manera que conserve la estructura, por ejemplo desplazando circularmente una serie respecto de la otra o permutando bloques.

### Dependencia: por qué cien años no son cien datos

Este es el punto técnico más importante de la clase. Sea una serie $y_t=\rho y_{t-1}+u_t$ con $0<\rho<1$. La varianza de su media muestral, para $n$ grande, es aproximadamente

$$
\operatorname{Var}(\bar{y})\approx\frac{\sigma^2}{n}\cdot\frac{1+\rho}{1-\rho},
$$

donde $\sigma^2$ es la varianza de $y_t$. Con $\rho=0$ recuperamos la fórmula habitual. Con $\rho=0{,}5$ la varianza se triplica, y con $\rho=0{,}8$ se multiplica por nueve: cien años contienen la información de unos once. El intervalo correcto es tres veces más ancho que el que imprime un programa que supone independencia.

Para construir intervalos en esta situación, Efron había propuesto el bootstrap para observaciones independientes (Efron, 1979) y Künsch lo extendió a series estacionarias remuestreando **bloques** de observaciones consecutivas (Künsch, 1989). Cada bloque conserva la dependencia de corto plazo en su interior. La longitud del bloque es una decisión: demasiado corta se parece al bootstrap ingenuo, demasiado larga deja muy pocos bloques distintos. Lo razonable es informar el resultado para dos o tres longitudes.

La misma enfermedad tiene una versión espacial, villas vecinas que se amotinan juntas, que se trata en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md), y una versión de panel, unidades observadas repetidamente, que se trata en [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md).

### Multiplicidad y preregistro

Volvamos a la estudiante. Con veinte contrastes independientes de nulas verdaderas a nivel 0,05, la probabilidad de al menos un «hallazgo» es $1-0{,}95^{20}\approx 0{,}64$. Sus contrastes no eran independientes, lo que reduce la cifra, pero el orden del problema es ese.

Hay tres familias de remedios. La primera es **ajustar el umbral**: Bonferroni divide $\alpha$ por el número de contrastes, y Benjamini y Hochberg propusieron controlar en cambio la proporción esperada de falsos descubrimientos entre los rechazos, menos severa cuando hay muchas hipótesis (Benjamini y Hochberg, 1995). Ambas exigen saber cuántos contrastes hubo.

La segunda es **mostrar el conjunto completo** de especificaciones razonables y la distribución de resultados, de manera que el lector vea si el hallazgo es una meseta o un pico.

La tercera es **decidir antes**. Un preregistro fija por escrito, antes de mirar la relación de interés, la unidad, las definiciones, las exclusiones, el estadístico y el criterio. Nosek y coautores defienden la práctica y discuten su aplicación a datos preexistentes, que es el caso histórico: se puede preregistrar sobre un archivo que ya existe siempre que se declare qué se conocía de antemano y se reserve una parte no examinada (Nosek et al., 2018). El flujo de trabajo completo es este:

```mermaid
flowchart TD
    A["Pregunta sustantiva"] --> B["Separar datos de exploración y de confirmación"]
    B --> C["Explorar libremente en la primera parte"]
    C --> D["Escribir el preregistro: definiciones, exclusiones, estadístico"]
    D --> E["Aplicarlo una sola vez a la parte reservada"]
    E --> F{"¿Observaciones dependientes?"}
    F -->|Sí| G["Intervalo por bloques o permutación estructurada"]
    F -->|No| H["Intervalo convencional"]
    G --> I["Informar estimación, intervalo y desviaciones del plan"]
    H --> I
    I --> J["Discutir aparte el error de medición y el de modelo"]
```

### Tres incertidumbres que no hay que sumar en silencio

Cuando termines de calcular tu intervalo, pregúntate qué no contiene.

**Incertidumbre de medición.** Si el 15 % de los motines no se registró, o se registró más cuando el pan estaba caro, la diferencia estimada está sesgada. Aumentar los años estrecha el intervalo alrededor del valor equivocado. Esta incertidumbre se trata con análisis de sensibilidad: se recalcula el resultado bajo escenarios de subregistro declarados.

**Incertidumbre de modelo.** El intervalo es condicional a la especificación. Si la relación verdadera tiene un umbral y se ajustó una recta, el intervalo de la pendiente es una respuesta precisa a una pregunta mal formulada.

**Incertidumbre de transporte.** Lo estimado para una villa sintética entre 1700 y 1799 no es lo que valdría para otra villa o para otro siglo. Ningún error estándar mide eso.

Un buen párrafo de resultados tiene, por tanto, dos partes: la estimación con su intervalo muestral y una frase para cada una de las otras tres fuentes que sea relevante.

## 🧮 Ejemplo trabajado

![La misma diferencia de 40 puntos tiene un intervalo de 6 a 74 puntos si los años son independientes y de -18 a 98 si vienen en rachas.](../../assets/diagramas/clases/C022-ejemplo.svg)

Disponemos de cuarenta años **ficticios** de Trigales. La definición de año caro se fijó antes de mirar los motines. El resultado es:

| | Con motín | Sin motín | Total | Proporción con motín |
|---|---|---|---|---|
| Año caro | 6 | 4 | 10 | 0,60 |
| Año corriente | 6 | 24 | 30 | 0,20 |
| Total | 12 | 28 | 40 | 0,30 |

**Paso 1. Estimación puntual.** La diferencia es $0{,}60-0{,}20=0{,}40$: cuarenta puntos porcentuales más de años con motín entre los caros.

**Paso 2. Error estándar.**

$$
\widehat{\mathrm{ee}}=\sqrt{\frac{0{,}60\cdot 0{,}40}{10}+\frac{0{,}20\cdot 0{,}80}{30}}=\sqrt{0{,}0240+0{,}0053}\approx 0{,}171.
$$

Fíjate en los dos sumandos: el grupo de diez años aporta más de cuatro quintos de la varianza. Si quisiéramos mejorar la precisión, el dato valioso sería otro año caro.

**Paso 3. Intervalo aproximado.**

$$
0{,}40\pm 1{,}96\cdot 0{,}171=[0{,}064;\ 0{,}736].
$$

Con celdas de 4 y 6 la aproximación normal es burda, y lo anotamos. Aun tomado con esa reserva, el intervalo abarca desde un efecto modesto de 6 puntos hasta uno enorme de 74.

**Paso 4. Contraste por permutación.** Hay 12 años con motín y 10 años caros. Si el emparejamiento fuera al azar, el número de años caros con motín seguiría una distribución hipergeométrica, con valor esperado $10\cdot 12/40=3$. La probabilidad de observar 6 o más es

$$
P(X\ge 6)=\sum_{k=6}^{10}\frac{\binom{12}{k}\binom{28}{10-k}}{\binom{40}{10}}\approx 0{,}026.
$$

Este es el valor p unilateral exacto bajo intercambiabilidad. Unas 26 de cada mil barajadas producirían un resultado tan favorable a la hipótesis.

**Paso 5. Sensibilidad a la dependencia.** Supón que los cuarenta años son consecutivos y que tanto la carestía como la protesta tienen una autocorrelación cercana a 0,5. Como aproximación gruesa, multiplicamos el error estándar por $\sqrt{(1+0{,}5)/(1-0{,}5)}=\sqrt{3}\approx 1{,}73$. El error pasa a unos 0,297 y el intervalo a $[-0{,}18;\ 0{,}98]$, que incluye el cero. Esta corrección es deliberadamente conservadora (la inflación relevante para una diferencia depende de la persistencia de ambas variables), pero muestra la dirección: la misma tabla puede ser evidencia convincente o débil según si los diez años caros fueron diez episodios o tres rachas.

**Paso 6. Sensibilidad al registro.** Supón que en tres de los 24 años corrientes sin motín hubo en realidad un motín que nadie anotó. La proporción en años corrientes sube a 0,30 y la diferencia baja a 0,30. Ningún intervalo de los anteriores advertía de esto.

**Paso 7. Redactar.** «Entre cuarenta años ficticios, hubo motín en 6 de 10 años caros y en 6 de 30 corrientes (diferencia de 40 puntos; intervalo aproximado al 95 % bajo independencia, 6 a 74; prueba exacta unilateral, $p=0{,}026$). Si los años caros se agrupan en rachas, la evidencia se debilita sustancialmente. Un subregistro de tres motines en años corrientes reduciría la diferencia a 30 puntos».

## 💻 Práctica en código

El programa examina la cobertura de tres procedimientos para construir un intervalo del 95 % para la media de una serie de cien años: la fórmula habitual, el bootstrap año por año y el bootstrap por bloques de diez años. Lo hace para series independientes y para series con autocorrelación 0,7, donde la media verdadera es cero. Al final simula la búsqueda entre veinte especificaciones cuando no existe ningún efecto.

```python
import math
import random
import statistics as st

rng = random.Random(22)

def serie(n, rho):
    x = rng.gauss(0, 1 / math.sqrt(1 - rho * rho))
    out = []
    for _ in range(n):
        x = rho * x + rng.gauss(0, 1)
        out.append(x)
    return out

def ic_formula(x):
    ee = st.stdev(x) / math.sqrt(len(x))
    m = st.fmean(x)
    return m - 1.96 * ee, m + 1.96 * ee

def ic_bootstrap(x, bloque, B=200):
    n = len(x)
    medias = []
    for _ in range(B):
        m = []
        while len(m) < n:
            i = rng.randrange(n - bloque + 1)
            m.extend(x[i:i + bloque])
        medias.append(sum(m[:n]) / n)
    medias.sort()
    return medias[int(0.025 * B)], medias[int(0.975 * B) - 1]

R, n = 400, 100
for rho in (0.0, 0.7):
    hits = {"formula": 0, "bootstrap anual": 0, "bootstrap por bloques": 0}
    for _ in range(R):
        x = serie(n, rho)
        for nombre, (a, b) in (("formula", ic_formula(x)),
                               ("bootstrap anual", ic_bootstrap(x, 1)),
                               ("bootstrap por bloques", ic_bootstrap(x, 10))):
            hits[nombre] += a <= 0 <= b
    print(f"autocorrelacion {rho}: cobertura de intervalos nominales al 95 %")
    for nombre, h in hits.items():
        print(f"   {nombre:<22} {100 * h / R:5.1f} %")

# Buscar entre 20 definiciones de "año caro" cuando NO hay efecto
exitos_una = exitos_alguna = 0
R2 = 2000
for _ in range(R2):
    motin = [rng.random() < 0.3 for _ in range(60)]
    ps = []
    for _ in range(20):
        caro = [rng.random() < 0.3 for _ in range(60)]
        a = [m for m, c in zip(motin, caro) if c]
        b = [m for m, c in zip(motin, caro) if not c]
        if len(a) < 2 or len(b) < 2:
            ps.append(1.0)
            continue
        p = sum(motin) / 60
        ee = math.sqrt(p * (1 - p) * (1 / len(a) + 1 / len(b))) or 1.0
        z = (st.fmean(a) - st.fmean(b)) / ee
        ps.append(math.erfc(abs(z) / math.sqrt(2)))
    exitos_una += ps[0] < 0.05
    exitos_alguna += min(ps) < 0.05
print(f"\nfalsos positivos con un contraste fijado de antemano: {100 * exitos_una / R2:5.1f} %")
print(f"falsos positivos informando el mejor de veinte:       {100 * exitos_alguna / R2:5.1f} %")
```

Lee la salida por bloques. Con autocorrelación cero, los tres procedimientos tienen una cobertura no lejana del 95 %, con el bootstrap por bloques algo por debajo porque trabaja con pocos bloques efectivos. Con autocorrelación 0,7, la fórmula y el bootstrap anual se desploman hasta valores del orden del 60 %: intervalos que prometen fallar una vez de cada veinte fallan más de una de cada tres. El bootstrap por bloques mejora mucho y **no llega** al 95 %; es un paliativo, y conviene no venderlo como solución.

Las dos últimas líneas cuantifican el caso de apertura. Con un contraste fijado, la tasa de falsos positivos ronda el 5 % prometido. Informando el mejor de veinte, se acerca a dos de cada tres, sin que exista efecto alguno.

Tres extensiones. Cambia la longitud del bloque a 5 y a 25 y describe el compromiso. Sube $n$ de 100 a 400 con $\rho=0{,}7$ y comprueba qué procedimientos mejoran y cuáles no. Y aplica Bonferroni a la búsqueda de veinte (umbral $0{,}05/20$) para verificar que la tasa de falsos positivos vuelve a un valor bajo.

## ⚖️ Qué sostiene la evidencia y qué no

Lo que podemos afirmar con más firmeza es técnico y se puede comprobar con unas cincuenta líneas de código. Si ignoras que las observaciones dependen unas de otras, tus intervalos salen demasiado estrechos y rechazas la hipótesis nula con demasiada frecuencia. Y si analizas con flexibilidad no declarada, probando versiones hasta que una funcione, la tasa de falsos positivos se infla, de modo que un valor p informado después de buscar ya no vale lo que dice.

Con algo menos de seguridad cabe decir que el preregistro mejora la credibilidad de la investigación confirmatoria. El argumento lógico es sólido. La evidencia sobre su eficacia viene sobre todo de la psicología y la biomedicina, y su traslado a la historia cuantitativa, donde los archivos se conocen de antemano, es solo parcial.

Hay un debate de fondo sobre el papel de la inferencia frecuentista cuando dispones de todos los casos que existieron, o cuando el «superproceso» (la idea de que el pasado podría haberse repetido de otra manera) es una ficción discutible. Hay posiciones razonables a favor de informar intervalos como medida de fragilidad, y otras a favor de prescindir de ellos en beneficio de análisis de sensibilidad.

Hay también dos lecturas que estos resultados no permiten. Que un resultado no sea significativo no demuestra que el efecto no exista: con diez años caros, efectos sustantivamente importantes pasan inadvertidos con facilidad. Y la significación no mide importancia: con suficientes años-villa, una diferencia de medio punto porcentual será significativa y a la vez irrelevante para cualquier explicación histórica.

## 🌎 Desde Chile y América Latina

El material latinoamericano obliga a tomarse en serio las tres incertidumbres. Las series de precios coloniales reunidas en trabajos como los compilados por Johnson y Tandeter (Johnson y Tandeter, 1990) tienen lagunas, cambios de comprador institucional y, a veces, precios fijados por la autoridad. Un intervalo calculado sobre esas series describe la variabilidad de *los precios anotados*. Si el precio anotado en un año de tensión era la postura decretada por el cabildo y no el precio al que se conseguía el grano, el error es sistemático y apunta en una dirección conocida: subestima la carestía precisamente cuando más importa.

Hay un ejemplo contemporáneo que ilustra con nitidez la diferencia entre incertidumbre muestral y de medición. Alberto Cavallo comparó índices de precios construidos con datos de supermercados en línea con los índices oficiales argentinos y documentó que, desde 2007, la inflación oficial fue muy inferior a la que mostraban los precios en línea (Cavallo, 2013). Cualquier intervalo de confianza calculado sobre la serie oficial habría sido estrecho, correcto según sus fórmulas e inútil. Lo que resolvió el problema fue una segunda fuente con un proceso de producción independiente. El paralelo con el archivo es directo: cuando se sospecha de la fuente, el remedio es triangular.

Para Chile, la dependencia temporal es el problema dominante en casi cualquier serie política o económica del siglo XX. Un análisis que trate los años entre 1930 y 2000 como setenta observaciones independientes ignora que los regímenes de política económica duran lustros y que buena parte de la variación ocurre *entre* ellos. Con las series compiladas por Díaz, Lüders y Wagner (Díaz, Lüders y Wagner, 2016) es un ejercicio instructivo calcular la autocorrelación de la inflación anual y, a partir de ella, el tamaño muestral efectivo, antes de estimar ninguna relación con otra variable.

## 🛠️ Taller y ejercicios

**Taller: el preregistro del trigo.** Modifica el generador de [C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) para producir ciento veinte años de precios y motines. Divide la serie en dos tramos de sesenta años y explora el primer tramo con total libertad. Después escribe un preregistro de media página: definición de año caro, rezago, exclusiones, estadístico, tipo de intervalo, predicción y resultado que considerarías contrario a la hipótesis. Fecha el documento y, sin modificarlo, ejecuta tu plan sobre el segundo tramo, que hasta ahora no has mirado. Compara la estimación exploratoria con la confirmatoria y escribe qué explica la diferencia. Si lo haces con otras personas, que cada una ejecute el plan de otra sobre el tramo reservado. Guarda el documento: se ampliará en las clases siguientes del bloque.

**Ejercicio 1 (básico).** En 25 años caros hubo motín en 10 y en 75 años corrientes en 15. Calcula la diferencia de proporciones y su intervalo aproximado al 95 % bajo independencia.

<details>
<summary>Solución</summary>

Las proporciones son 0,40 y 0,20, con diferencia 0,20. El error estándar es $\sqrt{0{,}40\cdot 0{,}60/25+0{,}20\cdot 0{,}80/75}=\sqrt{0{,}0096+0{,}0021}\approx 0{,}108$. El intervalo es $0{,}20\pm 0{,}212$, aproximadamente $[-0{,}012;\ 0{,}412]$. Incluye por poco el cero. Sería un error resumirlo como «no hay efecto»: la mayor parte del intervalo corresponde a efectos positivos, algunos grandes.

</details>

**Ejercicio 2 (básico-intermedio).** Una serie anual de precios tiene 150 observaciones y autocorrelación de primer orden 0,8. ¿Cuál es el tamaño muestral efectivo aproximado para estimar su media? ¿Por qué factor se ensancha el intervalo?

<details>
<summary>Solución</summary>

$n_{\text{ef}}=150\cdot(1-0{,}8)/(1+0{,}8)=150\cdot 0{,}2/1{,}8\approx 16{,}7$. El intervalo se ensancha por $\sqrt{(1+0{,}8)/(1-0{,}8)}=\sqrt{9}=3$. Siglo y medio de datos anuales informa sobre el nivel medio aproximadamente como diecisiete observaciones independientes.

</details>

**Ejercicio 3 (intermedio).** Un artículo ficticio contrasta la relación entre carestía y protesta con cuatro definiciones de año caro, tres rezagos y dos criterios de exclusión, e informa la única combinación con $p<0{,}05$, que dio $p=0{,}02$. ¿Cuántas combinaciones hubo? ¿Sobrevive a Bonferroni?

<details>
<summary>Solución</summary>

Hubo $4\times 3\times 2=24$ combinaciones. El umbral de Bonferroni es $0{,}05/24\approx 0{,}0021$, de modo que $p=0{,}02$ no sobrevive. Bonferroni es conservador cuando los contrastes están muy correlacionados, como aquí, y por eso un árbitro pediría además la distribución completa de las 24 estimaciones. Si todas tienen el mismo signo y magnitud similar, la conclusión sería distinta que si la informada es un pico aislado.

</details>

**Ejercicio 4 (intermedio-avanzado).** Explica por qué el contraste por permutación año a año es inválido para la pregunta del trigo con series autocorrelacionadas y describe un contraste por desplazamiento circular.

<details>
<summary>Solución</summary>

Barajar año a año supone que todos los emparejamientos son igualmente probables bajo la nula, pero si precio y motines vienen en rachas, dos series independientes producirán por azar solapamientos largos con mucha más frecuencia que dos secuencias sin memoria; el contraste rechazará de más. En un desplazamiento circular se deja fija la serie de motines y se desplaza la de precios $k$ años, haciendo que los últimos $k$ pasen al comienzo. Se calcula el estadístico para cada $k$ suficientemente alejado de cero y el valor p es la fracción de desplazamientos con un estadístico al menos tan extremo como el observado. Cada serie conserva su estructura temporal (salvo el punto de unión) y solo se rompe el alineamiento entre ambas. Con tendencias fuertes hay que retirarlas antes.

</details>

**Ejercicio 5 (avanzado).** La probabilidad verdadera de motín es 0,40 en años caros y 0,20 en corrientes. El registro capta el 90 % de los motines ocurridos en años caros, porque las autoridades están atentas, y el 60 % de los ocurridos en años corrientes. ¿Qué diferencia estimará un investigador con infinitos años? ¿Qué le ocurre a su intervalo?

<details>
<summary>Solución</summary>

Observará $0{,}40\cdot 0{,}90=0{,}36$ en años caros y $0{,}20\cdot 0{,}60=0{,}12$ en corrientes: una diferencia de 0,24 en lugar de 0,20, y una razón de 3 en lugar de 2. Con infinitos años, el intervalo de confianza se estrecha hasta colapsar sobre 0,24, excluyendo el valor verdadero. El sesgo de medición diferencial no disminuye con el tamaño muestral; hay que modelarlo o acotarlo.

</details>

## ⚠️ Errores frecuentes

**Leer el intervalo de confianza como probabilidad sobre el parámetro.** La garantía es del procedimiento en repeticiones. Para afirmar probabilidades sobre el efecto hace falta otro marco, el de [C077](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md).

**Tratar años consecutivos como independientes.** Es el error con mayor impacto en historia cuantitativa. Antes de informar un error estándar, calcula la autocorrelación de los residuos.

**Informar el mejor análisis de muchos.** Si hubo búsqueda, se dice, se cuenta y se muestra. Lo exploratorio tiene valor cuando se presenta como exploratorio.

**Aplicar bootstrap ingenuo a series.** Remuestrear años sueltos produce una falsa sensación de rigor: miles de réplicas computadas bajo el supuesto equivocado.

**Creer que el intervalo cubre el sesgo de fuente.** Más datos de una fuente sesgada dan una estimación más precisa de la cantidad equivocada.

**Convertir «no significativo» en «no existe».** La ausencia de significación con poca potencia es compatible con efectos grandes. Informa el intervalo y di qué magnitudes quedan excluidas.

## ✅ Autoevaluación y rúbrica

Prueba a explicar con tus palabras, como si se lo contaras a alguien que nunca ha oído hablar de valores p, qué cambió entre la estudiante del caso y alguien que hubiera preregistrado su análisis:

1. Explica qué significa «95 % de confianza» a una persona que no ha estudiado estadística, sin usar la palabra *probabilidad* aplicada al parámetro.
2. ¿Cuáles son las tres maneras de entender la aleatoriedad en datos de un pasado que ocurrió una vez?
3. ¿Por qué la autocorrelación positiva ensancha el intervalo correcto?
4. ¿Qué supone un contraste por permutación y cuándo falla ese supuesto?
5. Describe una decisión analítica tuya que pudiera haber dependido de los datos sin que lo advirtieras.
6. Da un ejemplo de error que no disminuye al aumentar el tamaño muestral.

El preregistro del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Definiciones | 25 % | Ambiguas | Ejecutables por otra persona sin preguntar | Incluyen el tratamiento de empates y faltantes |
| Plan de inferencia | 25 % | Solo «se hará un test» | Estadístico e intervalo especificados | Método coherente con la dependencia temporal |
| Falsabilidad | 20 % | Ningún resultado contaría en contra | Declara el resultado contrario | Declara además la magnitud mínima relevante |
| Separación de fases | 15 % | Mezcla exploración y confirmación | Tramos separados | Documenta qué se sabía antes de empezar |
| Otras incertidumbres | 15 % | No aparecen | Menciona medición | Propone un análisis de sensibilidad al subregistro |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un intervalo es un rango calculado con un método que acierta un porcentaje de las veces que se repite.
> - No significa que haya esa probabilidad de que el valor verdadero esté ahí adentro.
> - Años consecutivos se parecen y aportan menos información de la que aparentan.
> - Si pruebas muchas cosas, alguna va a salir «significativa» por azar.
> - Ningún intervalo corrige una fuente sesgada.
>
> **Si te quedas con una sola idea:** un intervalo mide la incertidumbre que tu método supone, no toda la que existe.
>
> 💡 **Tip:** Cada vez que veas un margen de error, pregunta: ¿se supuso que los años eran independientes?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Neyman, J. (1937). *Outline of a theory of statistical estimation based on the classical theory of probability*. Philosophical Transactions of the Royal Society of London, Series A. — Fundación de los intervalos de confianza. Leer la discusión inicial sobre qué se le puede pedir a un intervalo.
- Wasserstein, R. L., Lazar, N. A. (2016). *The ASA statement on p-values: Context, process, and purpose*. The American Statistician. — Seis principios sobre el valor p. Lectura obligatoria y breve.
- Greenland, S., Senn, S. J., Rothman, K. J., et al. (2016). *Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations*. European Journal of Epidemiology. — Catálogo de errores de interpretación. Útil como lista de control al redactar.
- Efron, B. (1979). *Bootstrap methods: Another look at the jackknife*. The Annals of Statistics. — Artículo original del bootstrap para observaciones independientes.
- Künsch, H. R. (1989). *The jackknife and the bootstrap for general stationary observations*. The Annals of Statistics. — Extensión por bloques a series dependientes. Para la intuición, leer la introducción.
- Simmons, J. P., Nelson, L. D., Simonsohn, U. (2011). *False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant*. Psychological Science. — Demostración del efecto de la flexibilidad analítica. Rehacer mentalmente con un panel histórico.
- Gelman, A., Loken, E. (2014). *The statistical crisis in science*. American Scientist. — El jardín de los senderos que se bifurcan, explicado sin tecnicismos.
- Benjamini, Y., Hochberg, Y. (1995). *Controlling the false discovery rate: A practical and powerful approach to multiple testing*. Journal of the Royal Statistical Society, Series B. — Alternativa a Bonferroni basada en la tasa de falsos descubrimientos.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. — Argumento a favor del preregistro. Leer la sección sobre datos ya existentes.
- Cavallo, A. (2013). *Online and official price indexes: Measuring Argentina's inflation*. Journal of Monetary Economics. — Caso nítido de error de medición que ningún intervalo detecta.
- Johnson, L. L., Tandeter, E. (1990). *Essays on the Price History of Eighteenth-Century Latin America*. University of New Mexico Press. — Para pensar qué población de precios describe una serie colonial.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones UC. — Series largas para practicar el cálculo de tamaños muestrales efectivos.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C021 · Regresión lineal y residuos](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C023 · Panel y efectos fijos →](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
