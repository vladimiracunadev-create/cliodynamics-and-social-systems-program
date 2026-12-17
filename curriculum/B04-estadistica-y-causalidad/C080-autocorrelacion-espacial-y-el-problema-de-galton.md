<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C079 · Análisis de supervivencia: cuánto duran Estados y regímenes](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C025 · Demografía histórica →](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
<!-- /nav -->

# C080 · Autocorrelación espacial y el problema de Galton

> **Bloque:** [B04 · Estadística y causalidad](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — que la dependencia entre unidades vecinas o emparentadas invalida la inferencia convencional está demostrado; qué corrección es adecuada en cada estudio, y cuánto de la literatura de persistencia sobrevive a ella, se discute activamente.

![Tres explicaciones para el mismo mapa de pueblos amotinados: contagio de uno a otro, un choque común que golpea a todos o pueblos que ya eran parecidos.](../../assets/diagramas/clases/C080.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un supuesto que se cuela fácil: tratar cada caso como si fuera independiente. Si doce pueblos vecinos hacen lo mismo en la misma primavera, puede que no tengas doce pruebas sino una sola que se contagió o que tuvo una causa común.
>
> **Piénsalo así.** Si diez amigos te recomiendan la misma serie, parece mucha evidencia de que es buena. Pero si los diez la vieron porque uno la puso en el grupo de WhatsApp, en el fondo tienes una recomendación repetida diez veces.
>
> **Al terminar vas a poder** reconocer el problema de Galton, preguntar cuántos casos independientes hay de verdad y distinguir contagio de una causa compartida.
<!-- /intro -->

## 🏛️ Caso de apertura

Retomemos la provincia sintética. Veinticuatro villas, la primavera de 1766. El trigo había estado caro desde octubre. Entre marzo y mayo, ocho villas tuvieron motines de subsistencia. La hipótesis del bloque predice que las villas con precios más altos deberían estar entre esas ocho, y así ocurre: de las ocho villas con mayor precio de otoño, siete se amotinaron. De las dieciséis restantes, una.

Con un contraste exacto como el de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md), ese reparto es abrumador. El valor p es minúsculo. Parecería que, después de diez clases, tenemos la respuesta.

Ahora pon las villas en un mapa. Las ocho villas caras están juntas, en un mismo valle del norte donde heló en mayo del año anterior. Y los motines siguieron una secuencia: empezaron en la cabecera del valle el 12 de marzo, llegaron a las dos villas contiguas el 16, a otras tres el 21 y a la última el 3 de abril, bajando por el camino real.

¿Cuántas observaciones tenemos? Si cada villa decidió por su cuenta en respuesta a su precio, veinticuatro. Si el valle entero recibió la misma helada, comparte el mismo precio regional y tiene, además, el mismo intendente torpe, tenemos algo parecido a **una comparación entre un valle y el resto**, es decir, dos observaciones con muchas filas. Y si los motines se propagaron por imitación desde la cabecera, tenemos una decisión de amotinarse y una serie de decisiones de imitar.

Cualquier cosa que distinguiera a ese valle «explicará» los motines con el mismo valor p: la altitud, el santo patrono, el dialecto, la proporción de tejados de pizarra. El contraste de permutación que tan bien funcionaba suponía que las etiquetas eran intercambiables entre villas. En un mapa, no lo son.

## 🎯 Propósito

La helada del valle deja una pregunta que atraviesa todas las clases anteriores sin que la hayamos hecho: ¿hemos observado ocho motines o uno que se contagió? Esta es la última clase del bloque y le toca el supuesto que dejamos pasar cada vez. Cuando contamos treinta villas, hicimos como si fueran treinta testimonios. Pero las villas comparten la misma sequía, compran en el mismo mercado, leen los mismos bandos y se enteran en tres días de que en la villa de al lado la gente asaltó la alhóndiga y el cabildo cedió. Si doce villas vecinas se amotinan la misma primavera, no es obvio que haya doce observaciones.

La pregunta tiene nombre desde fines del siglo XIX, el problema de Galton, y tiene dos caras. La primera es estadística: con unidades que dependen unas de otras hay menos información de la que sugiere el número de filas, y los intervalos, los valores p y las correlaciones «significativas» pueden ser ficticios. La segunda es sustantiva: la dependencia misma puede ser el fenómeno. Que los motines se propaguen es una hipótesis histórica de primer orden, y confundir propagación con respuestas paralelas a un choque común lleva a teorías opuestas.

Al terminar podrás calcular a mano una I de Moran, que mide cuánto se parecen los vecinos entre sí, y contrastarla por permutación. Sabrás explicar por qué dos mapas sin relación alguna pueden correlacionar con fuerza, y distinguir, hasta donde los datos lo permitan, entre contagio, choque común y semejanza previa. También escribirás la sección de dependencia de un artículo comparado. Con esto cierras la pregunta del trigo, con el documento integrador que el bloque te pide: un análisis preregistrado con línea de base, validación temporal y sección de amenazas.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Enunciar** el problema de Galton y distinguir sus dimensiones espacial y genealógica.
2. **Construir** una matriz de vecindad y **calcular** la I de Moran a mano en un ejemplo pequeño.
3. **Contrastar** autocorrelación espacial por permutación e interpretar el resultado.
4. **Diferenciar** modelos de rezago espacial, de error espacial y errores estándar robustos a dependencia espacial.
5. **Separar** conceptualmente contagio, choque común y homofilia, y proponer evidencia que los distinga.
6. **Demostrar** por simulación la inflación de falsos positivos al correlacionar dos variables espacialmente suaves e independientes.
7. **Integrar** las herramientas del bloque en un análisis preregistrado de la pregunta del trigo.

**Prerrequisitos:** probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)), diseños cuasiexperimentales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)). Ayudan matrices y redes sociales ([C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)) y territorios, mapas y fronteras ([C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md)).

## 🧩 Conceptos clave

**Problema de Galton.** Es la dificultad de comparar casos para sacar conclusiones generales cuando esos casos no son independientes, porque están emparentados por cercanía, contacto o ascendencia común. Se detecta cuando los residuos de tu modelo se parecen entre unidades cercanas en el espacio, en una red o en una genealogía. Dos sociedades que inventaron un rasgo por separado, en condiciones parecidas, sí aportan dos testimonios: el parecido por sí solo no es el problema, lo es que no sepamos si fue invención independiente.

**Matriz de vecindad.** Antes de medir si los vecinos se parecen, tienes que decir quiénes son vecinos. La matriz de vecindad $W$ lo hace: su elemento $w_{ij}$ es positivo si $j$ cuenta como vecino de $i$ (por frontera común, distancia, camino o comercio) y cero si no, con la diagonal nula. Es una decisión sustantiva: usar la distancia en línea recta entre dos villas separadas por una cordillera sin paso declara vecinas a dos poblaciones que no se hablaban.

**I de Moran.** Es una medida de cuánto se parecen las unidades vecinas, definida como la covariación de las desviaciones respecto de la media entre pares de vecinos, normalizada por la varianza total y el número de vínculos (Moran, 1950). Un valor alto indica manchas, un valor negativo un patrón de damero. No dice *por qué* se parecen los vecinos: contagio, choque común y migración la producen igual.

**Contagio.** Una unidad influye en otra: el comportamiento de $j$ cambia el de $i$, aunque las condiciones propias de $i$ sigan iguales. Si «moviéramos» el resultado de $j$ y el de $i$ cambiara, hay contagio. Dos villas que se amotinan la misma semana porque en ambas se leyó el mismo domingo una misma pragmática no se han contagiado; las dos respondieron a una misma causa.

**Choque común.** Es un factor que golpea a la vez a un grupo de unidades vecinas, como una helada, un intendente torpe o un alza regional del precio. Lo reconoces porque, si pudieras observarlo y condicionar por él, desaparecería la correlación entre los resultados de los vecinos. Un choque que afecta a todas las villas del reino lo absorbe un efecto fijo de año; el problema de hoy es el que afecta a unas regiones y no a otras.

**Homofilia.** Es el parecido entre unidades conectadas que existe *porque* se conectaron o se ubicaron juntas siendo parecidas, y no porque una influyera en la otra. Dos villas mineras unidas por un camino que se construyó justamente porque ambas eran mineras se parecen sin que circule ninguna influencia entre ellas.

## 📖 Desarrollo

### Origen intelectual: una objeción en una sala de conferencias

En 1888, Edward Burnett Tylor presentó en Londres un trabajo ambicioso, que se publicó al año siguiente. Había recopilado información sobre reglas de matrimonio y descendencia en varios cientos de sociedades y contaba con qué frecuencia ciertos rasgos aparecían juntos, para inferir leyes del desarrollo institucional (Tylor, 1889). En la discusión, Francis Galton formuló la objeción que lleva su nombre: para que esas coincidencias sean evidencia, hace falta saber en qué medida los casos son independientes, porque si unas sociedades tomaron las costumbres de otras o las heredaron de un antepasado común, una misma invención estaría siendo contada muchas veces.

La antropología comparada convivió con la objeción durante todo el siglo XX. Raoul Naroll propuso pruebas y procedimientos de muestreo para atenuarla (Naroll, 1961), y la dimensión genealógica recibió más tarde un tratamiento formal con los métodos filogenéticos, que usan árboles de parentesco entre sociedades o lenguas para contar cambios independientes en lugar de casos. Mace y Pagel expusieron ese programa para la antropología (Mace y Pagel, 1994). La dimensión espacial tuvo su propia tradición en geografía y estadística, desde la medida de Moran hasta la econometría espacial sistematizada por Luc Anselin (Anselin, 1988), con una intuición de fondo que Waldo Tobler formuló de manera memorable: todo se relaciona con todo, pero lo cercano más que lo distante (Tobler, 1970).

La cliodinámica hereda el problema entero. Polidades vecinas en Seshat, repúblicas latinoamericanas con un pasado administrativo común, villas de un mismo valle: en ninguno de esos casos el número de filas es el número de experimentos.

### Diagnosticar: la I de Moran

Sea $y_i$ el valor de la variable en la unidad $i$, $\bar{y}$ su media y $w_{ij}$ los elementos de la matriz de vecindad. La I de Moran es

$$
I=\frac{N}{\sum_i\sum_j w_{ij}}\cdot\frac{\sum_i\sum_j w_{ij}(y_i-\bar{y})(y_j-\bar{y})}{\sum_i(y_i-\bar{y})^2}.
$$

El numerador de la segunda fracción suma, para cada par de vecinos, el producto de sus desviaciones: positivo si ambos están por encima o ambos por debajo de la media, negativo si están en lados opuestos. Es la covarianza de [C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md), restringida a los pares que la matriz declara relacionados. Valores positivos altos indican manchas; valores negativos, un patrón de damero. Sin autocorrelación, el valor esperado no es cero sino $-1/(N-1)$, diferencia que importa con pocas unidades.

Para saber si el valor observado es inusual, se permuta: se reparten los mismos valores al azar entre las posiciones del mapa miles de veces y se cuenta con qué frecuencia la I simulada alcanza la observada. Es el contraste de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md), usado ahora para preguntar por el mapa mismo.

Dos cautelas. El resultado depende de $W$, de modo que conviene calcularlo con dos o tres definiciones de vecindad defendibles. Y lo que hay que diagnosticar para juzgar una regresión es la autocorrelación de los **residuos**: que la protesta esté agrupada no es un problema si el modelo incluye la causa agrupada que la explica.

### Por qué dos mapas sin relación correlacionan

Toma un mapa de la provincia y dibuja sobre él una variable suave cualquiera, que suba de norte a sur con algunas ondulaciones. Dibuja otra, por un procedimiento independiente. Es muy probable que correlacionen con fuerza, en un sentido o en otro, porque dos superficies suaves sobre un territorio acotado tienen pocas maneras de ser distintas. Es el equivalente espacial exacto de las dos caminatas aleatorias de [C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md).

Seán Roberts y James Winters ilustraron el peligro para estudios de rasgos culturales con correlaciones manifiestamente absurdas que emergen cuando se ignoran la historia compartida y la proximidad, incluida la que da título a su artículo, entre diversidad lingüística y accidentes de tránsito (Roberts y Winters, 2013). Lo pedagógico es que cada una podría haberse publicado con un mecanismo verosímil añadido al final.

### Tres respuestas estadísticas

**Corregir la incertidumbre.** Se conserva la estimación puntual y se calculan errores estándar que permiten correlación entre observaciones cercanas. La versión más usada es la de Timothy Conley, que pondera los productos de residuos según la distancia entre unidades (Conley, 1999). Agrupar por región es una variante gruesa de la misma idea. Ambas exigen elegir un alcance, y el resultado debe mostrarse para varios.

**Modelar la dependencia en el error.** Se supone que los factores omitidos están espacialmente correlacionados, $u=\lambda Wu+\varepsilon$, y se estima $\lambda$ junto con lo demás. Es la opción natural cuando se cree que hay choques comunes no observados y no influencia entre unidades.

**Modelar la dependencia en el resultado.** Se incluye el resultado de los vecinos como regresor, $y=\rho Wy+X\beta+\varepsilon$. Es la opción que corresponde a una teoría de contagio. Franzese y Hays advierten del riesgo en ambas direcciones: omitir la interdependencia cuando existe infla los efectos atribuidos a las variables domésticas, e incluirla sin modelar bien los choques comunes atribuye a contagio lo que era exposición compartida (Franzese y Hays, 2007).

Ninguna de las tres convierte un mapa en un experimento. Si el precio y la protesta comparten un confusor regional, el coeficiente seguirá sesgado, con errores estándar ahora correctos alrededor del valor equivocado.

### La crítica a la literatura de persistencia

El problema tiene una aplicación reciente y de gran alcance. Muchos artículos de historia económica relacionan una característica de un lugar en el pasado remoto con un resultado actual, usando cientos de localidades, y reportan estadísticos $t$ impresionantes. Morgan Kelly observó que los residuos de varios de esos estudios presentan autocorrelación espacial muy alta y mostró que variables de puro ruido espacial igualan o superan con frecuencia el poder explicativo de las variables históricas propuestas (Kelly, 2019); el argumento se desarrolla en un artículo posterior con Conley (Conley y Kelly, 2025).

La crítica no afirma que ningún efecto de persistencia exista. Afirma que, con errores estándar convencionales y sin contrastar contra ruido con la misma estructura espacial, el lector no puede distinguir esos resultados de coincidencias entre mapas. Para quien arbitra, se traduce en tres solicitudes concretas: la I de Moran de los residuos, los errores bajo dependencia espacial con varios alcances y una prueba con regresores placebo que tengan la misma suavidad que el regresor de interés.

### Contagio, choque común u homofilia

Volvamos a la primavera de 1766. Tres historias producen el mismo mapa de motines, y cada una predice cosas distintas.

```mermaid
flowchart TD
    A["Motines agrupados en un valle"] --> B["Contagio desde la cabecera"]
    A --> C["Choque común: helada y precio regional"]
    A --> D["Homofilia: villas parecidas desde antes"]
    B --> E["Predice secuencia por caminos y mercados"]
    B --> F["Predice copia del repertorio y de las consignas"]
    C --> G["Predice simultaneidad ajustada a la exposición"]
    C --> H["Predice alza de precio antes del primer motín en todas"]
    D --> I["Predice agrupamiento también en episodios anteriores"]
    D --> J["Predice agrupamiento de otros rasgos previos"]
    E --> K["Evidencia: fechas finas, red de caminos, texto de pasquines"]
    G --> L["Evidencia: clima y precios por villa"]
    I --> M["Evidencia: protesta en décadas previas"]
```

La fila inferior es un programa de archivo, una lista de lo que habría que ir a buscar. Las **fechas finas** separan contagio de simultaneidad: con datos anuales, ambas historias son indistinguibles. La **red de comunicación** permite preguntar si la propagación siguió caminos antes que distancias. El **repertorio** ofrece evidencia cualitativa de gran valor: que en la tercera villa se griten las mismas consignas y se exija la misma tasa que en la primera es difícil de explicar por una helada.

El caso clásico es la oleada inglesa de 1830 conocida como los disturbios de Swing. Aidt, Leon-Ablan y Satchell estudian su difusión con datos de fechas y lugares, y encuentran que la información local sobre disturbios cercanos tuvo un papel importante en su propagación (Aidt, Leon-Ablan y Satchell, 2022). A otra escala, Kurt Weyland analiza cómo las olas de movilización democrática se difundieron entre países de Europa y América Latina desde 1848, y argumenta que la forma de la difusión cambió con la capacidad organizativa de quienes recibían la noticia (Weyland, 2014). Ambos trabajos muestran que la dependencia entre unidades puede ser el objeto de estudio. [C108](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md) retoma el contagio de la protesta con más detalle.

Incluso con buena evidencia, la separación es difícil. Las noticias viajan por los mismos caminos que el grano: un motín en la cabecera puede desviar compradores y subir el precio en la villa siguiente, de modo que el contagio opera *a través* del choque. Declarar esa ambigüedad es parte del resultado.

### Cuántas observaciones hay

Una manera intuitiva de informar el daño es el tamaño muestral efectivo, la misma idea de C022. Si $N$ villas se agrupan en comarcas de $m$ villas cada una, con correlación $r$ entre villas de la misma comarca y nula entre comarcas, la varianza de la media se infla por el factor $1+(m-1)r$, y

$$
N_{\text{ef}}=\frac{N}{1+(m-1)r}.
$$

Con 240 villas en comarcas de 12 y una correlación interna de 0,5, el factor es 6,5 y $N_{\text{ef}}\approx 37$. Es la misma aritmética del tamaño efectivo en series temporales de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md), con el mapa en lugar del calendario. Y tiene la misma lección de diseño: para ganar precisión sirve mucho más añadir comarcas que añadir villas dentro de una comarca.

## 🧮 Ejemplo trabajado

![Seis villas ficticias a lo largo de un río con los mismos valores de motines en dos órdenes: en gradiente la I de Moran es 0,64 y alternados es -0,94.](../../assets/diagramas/clases/C080-ejemplo.svg)

Seis villas **ficticias** se suceden a lo largo de un valle, numeradas de la cabecera a la desembocadura. Cada una es vecina de las contiguas. El número de motines registrados en una década fue:

| Villa | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Motines $y_i$ | 6 | 5 | 4 | 2 | 1 | 0 |

**Paso 1. Desviaciones.** La media es 3. Las desviaciones son 3, 2, 1, −1, −2, −3, y la suma de sus cuadrados es 28.

**Paso 2. Productos entre vecinos.** Hay cinco pares contiguos: (1,2), (2,3), (3,4), (4,5), (5,6). Sus productos de desviaciones son 6, 2, −1, 2 y 6, que suman 15. Como la matriz $W$ es simétrica, cada par aparece dos veces en la suma doble: el numerador es 30 y la suma de pesos es 10.

**Paso 3. La I de Moran.**

$$
I=\frac{6}{10}\cdot\frac{30}{28}\approx 0{,}643.
$$

El valor esperado sin autocorrelación sería $-1/5=-0{,}20$. Las villas vecinas se parecen mucho.

**Paso 4. Contraste por permutación.** Hay $6!=720$ maneras de repartir los seis valores entre las seis posiciones, pocas como para enumerarlas todas con un computador. Solo 16 producen una I mayor o igual que la observada, de modo que el valor p exacto unilateral es $16/720\approx 0{,}022$.

**Paso 5. El mismo conjunto de valores, otro mapa.** Si los motines hubieran sido 6, 0, 5, 1, 4, 2 a lo largo del valle, la media y la varianza serían idénticas. Las desviaciones serían 3, −3, 2, −2, 1, −1, los productos entre vecinos −9, −6, −4, −2 y −1, con suma −22, y

$$
I=\frac{6}{10}\cdot\frac{-44}{28}\approx -0{,}943.
$$

Ninguna herramienta de [C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) distinguiría estas dos décadas. El mapa es información adicional a la distribución.

**Paso 6. Consecuencia para la regresión.** Supón que el precio de otoño en las seis villas fue 34, 32, 30, 24, 22, 20 reales. Su correlación con los motines es casi perfecta. Pero el precio también forma un gradiente a lo largo del valle, lo mismo que la altitud, la distancia a la guarnición y cualquier otra variable que cambie río abajo. Con dos superficies monótonas sobre seis puntos en línea, una correlación muy alta era esperable casi con independencia de qué fueran. La evidencia sobre *el precio en particular* es mucho más débil que el coeficiente.

**Paso 7. Redactar.** «En seis villas ficticias de un valle, los motines muestran autocorrelación espacial fuerte (I de Moran 0,64; permutación exacta, $p=0{,}022$, con vecindad por contigüidad). La covariación con el precio es compatible con un efecto del precio, con contagio desde la cabecera y con cualquier confusor que varíe a lo largo del valle. Distinguirlos requiere fechas intraanuales de los motines y al menos otro valle».

## 💻 Práctica en código

El programa construye una provincia sintética como una cuadrícula de catorce por catorce villas. Genera pares de variables **independientes** y mide con qué frecuencia su correlación parece significativa al 5 % bajo la fórmula habitual, primero cuando ambas son ruido sin estructura y después cuando ambas se suavizan promediando con sus vecinas. Calcula también la I de Moran media en cada caso.

```python
import math
import random
import statistics as st

rng = random.Random(80)
L = 14
N = L * L
vecinos = [[] for _ in range(N)]
for f in range(L):
    for c in range(L):
        for df, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= f + df < L and 0 <= c + dc < L:
                vecinos[f * L + c].append((f + df) * L + c + dc)

def mapa(suavizados):
    x = [rng.gauss(0, 1) for _ in range(N)]
    for _ in range(suavizados):
        x = [(x[i] + sum(x[j] for j in vecinos[i])) / (1 + len(vecinos[i]))
             for i in range(N)]
    return x

def moran(x):
    m = st.fmean(x)
    d = [v - m for v in x]
    W = sum(len(v) for v in vecinos)
    num = sum(d[i] * d[j] for i in range(N) for j in vecinos[i])
    return N / W * num / sum(v * v for v in d)

R = 400
print(f"{N} villas; pares de mapas INDEPENDIENTES")
print("suavizados   I de Moran   |r| medio   'significativos' al 5 %")
for s in (0, 2, 6, 15):
    sig, rs, ms = 0, [], []
    for _ in range(R):
        x, y = mapa(s), mapa(s)
        r = st.correlation(x, y)
        t = r * math.sqrt((N - 2) / (1 - r * r))
        sig += abs(t) > 1.97
        rs.append(abs(r))
        ms.append(moran(x))
    print(f"{s:6d}       {st.fmean(ms):6.2f}       {st.fmean(rs):5.2f}        {100 * sig / R:5.1f} %")
```

Lee la tabla por columnas. Sin suavizado, la I de Moran ronda cero, la correlación típica entre dos mapas es pequeña y la fracción de pares «significativos» está cerca del 5 % prometido. A medida que se suaviza, la I sube hacia valores altos, la correlación absoluta media entre mapas **sin ninguna relación** se multiplica y la fracción de falsos positivos crece hasta ser la regla y no la excepción. Las filas tienen el mismo número de villas. Lo que cambió es cuántas villas independientes había.

Ese es el núcleo de la crítica de Kelly, reproducido en cuarenta líneas. Tres extensiones valen la pena. Añade una columna con el contraste usando solo una villa de cada bloque de tres por tres y observa cuánto baja la tasa de falsos positivos, y cuánta muestra se sacrifica. Añade un efecto verdadero, haciendo $y$ igual a $0{,}3x$ más un mapa suave independiente, y pregunta con qué frecuencia lo detectarías con un umbral que controle los falsos positivos. Y genera un tercer mundo con contagio puro: protesta que en cada paso se copia a una villa vecina con probabilidad fija, sin ningún precio, y correlaciónala con un precio suave independiente.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más seguro es que la dependencia espacial positiva, si se ignora, infla la tasa de falsos positivos en correlaciones y regresiones entre variables que tienen estructura espacial; es un resultado analítico y de simulación. La dependencia genealógica plantea exactamente el mismo problema en comparaciones entre sociedades o lenguas emparentadas.

Con menos seguridad se puede decir que varias formas de protesta se difunden entre lugares conectados. Hay estudios cuidadosos, con fechas y lugares precisos, como los de los disturbios de Swing, y una historiografía amplia sobre oleadas. Cuánto se debe a contagio y cuánto a exposición común varía según el episodio y según cómo se identifique.

Hay debates abiertos. Uno metodológico y vivo es cuánto de la literatura de persistencia histórica sobrevive a una inferencia espacial adecuada, qué correcciones bastan y cómo elegir su alcance; incluye respuestas de autores afectados. Otro es la elección de la matriz de vecindad, que en historia debería reflejar los caminos, ríos navegables, circuitos comerciales y jurisdicciones de la época, información a menudo incompleta.

Hay dos lecturas que estos resultados no autorizan. Corregir los errores estándar no identifica un efecto causal, y un coeficiente de rezago espacial no mide por sí solo contagio. Ambas lecturas requieren supuestos adicionales sobre los choques comunes.

## 🌎 Desde Chile y América Latina

Pocas regiones ilustran tan bien el problema de Galton como América Latina. Las repúblicas hispanoamericanas heredaron un aparato jurídico y administrativo de una misma monarquía, se independizaron en un mismo ciclo, copiaron constituciones unas de otras, recibieron los mismos choques de precios de exportación y vivieron oleadas sincronizadas de golpes, transiciones y reformas. Una regresión con diecinueve países que trate a cada uno como un experimento independiente sobre, digamos, el efecto de cierta institución fiscal cuenta una herencia común diecinueve veces.

La dimensión de difusión está bien documentada para la movilización política. El trabajo de Weyland incluye explícitamente la llegada a la región de modelos de contienda originados en Europa y su adopción selectiva (Weyland, 2014). Para quien estudie protesta latinoamericana con datos país-año, la implicación práctica es doble: añadir una medida de protesta reciente en países conectados y desconfiar de ella hasta haber modelado los choques comunes.

A escala subnacional, el diseño de frontera de Dell sobre la mita andina (Dell, 2010), que auditamos en [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md), está entre los trabajos a los que se dirige naturalmente la pregunta espacial: comunidades a uno y otro lado de un borde se parecen a sus vecinas por muchas razones además de la mita. Releerlo preguntando por la I de Moran de los residuos y por el alcance de la corrección es un ejercicio de seminario excelente.

Chile añade una particularidad geométrica. Es un territorio casi unidimensional, ordenado de norte a sur, en el que clima, población indígena, fecha de incorporación al Estado, minería, régimen de tierras y distancia a Santiago varían a lo largo del mismo eje. Cualquier correlación entre dos características provinciales chilenas corre el riesgo de ser una correlación con la latitud. El ejemplo trabajado de esta clase, seis villas en un valle, es en pequeño el problema de estudiar Chile con provincias. Una regla mínima: incluir siempre un regresor placebo suave en latitud y ver cuánto «explica». Y recordar que los límites provinciales cambiaron, con lo que la propia matriz de vecindad tiene fecha ([C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md)).

## 🛠️ Taller y ejercicios

**Taller: el cierre del bloque.** Termina el protocolo que iniciaste en [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md), ampliaste en [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md) y redactaste en [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md). Con un panel sintético de treinta villas y sesenta años generado por ti (añade a las villas una posición en una cuadrícula y un componente espacial en la protesta), entrega un análisis de cuatro páginas con: (1) pregunta y preregistro, fechado antes de correr el modelo principal; (2) descripción según [C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md); (3) tabla de cuatro columnas según [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md); (4) validación con origen móvil, dos líneas de base y habilidad de Brier según [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md); (5) tratamiento de villas con pocas carestías según [C077](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md); (6) I de Moran de los residuos y conclusión bajo una corrección espacial; (7) sección de amenazas, incluida la frase sobre qué diseño de [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) permitiría hablar de causas. Cuando lo termines, déjalo reposar y léelo como árbitro: escribe una página de objeciones a tu propio análisis y decide cuáles cambiarían tu conclusión. Si lo haces con otras personas, intercambien los análisis y que cada una arbitre el de la otra.

**Ejercicio 1 (básico).** Cuatro villas en línea tienen protestas 8, 6, 2, 0. Con vecindad por contigüidad, calcula la I de Moran y su valor esperado sin autocorrelación.

<details>
<summary>Solución</summary>

La media es 4 y las desviaciones son 4, 2, −2, −4, con suma de cuadrados 40. Los productos entre vecinos son 8, −4 y 8, que suman 12; contando ambas direcciones, 24. La suma de pesos es 6. Entonces $I=(4/6)\cdot(24/40)=0{,}40$. El valor esperado sin autocorrelación es $-1/3\approx -0{,}33$. Con cuatro unidades hay solo 24 permutaciones, de modo que ningún resultado puede ser muy concluyente.

</details>

**Ejercicio 2 (básico-intermedio).** Un estudio tiene 600 parroquias agrupadas en 20 valles de 30 parroquias. La correlación de la protesta entre parroquias de un mismo valle es 0,30. Calcula el tamaño muestral efectivo y compáralo con duplicar el número de parroquias por valle.

<details>
<summary>Solución</summary>

El factor de inflación es $1+29\cdot 0{,}30=9{,}7$ y $N_{\text{ef}}=600/9{,}7\approx 62$. Con 60 parroquias por valle, $N=1200$ y el factor es $1+59\cdot 0{,}30=18{,}7$, de modo que $N_{\text{ef}}\approx 64$: duplicar la recolección añade dos observaciones efectivas. Si en cambio se añaden otros 20 valles de 30 parroquias, $N_{\text{ef}}\approx 124$. El esfuerzo de archivo debe ir a valles nuevos.

</details>

**Ejercicio 3 (intermedio).** Propón tres matrices de vecindad distintas para estudiar el contagio de motines entre ciudades hispanoamericanas del siglo XVIII e indica qué mecanismo presupone cada una.

<details>
<summary>Solución</summary>

Primera: vecindad por tiempo de viaje en rutas de la época (arrieros, navegación), que presupone difusión de noticias por personas. Segunda: vecindad por pertenencia a un mismo circuito de abasto de grano, que presupone propagación por precios o por desvío de compras. Tercera: vecindad por pertenencia a una misma audiencia o jurisdicción, que presupone aprendizaje sobre la respuesta de una autoridad común: si cedió allá, cederá aquí. Que el resultado sea más fuerte con una que con otras es evidencia, débil pero informativa, sobre el mecanismo; elegir la matriz después de ver cuál da significativa la anula.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo ficticio reporta que las provincias con misiones antes de 1750 tienen hoy mayor alfabetización, con $t=5{,}8$ sobre 400 municipios y errores robustos a heterocedasticidad. Las misiones se concentran en dos regiones contiguas. Escribe los tres análisis que pedirías y qué resultado de cada uno te haría dudar.

<details>
<summary>Solución</summary>

Primero, la I de Moran de los residuos; me haría dudar un valor alto, porque los errores informados suponen independencia. Segundo, errores de Conley para varios alcances o agrupamiento a nivel regional; me haría dudar que el $t$ cayera a valores del orden de 2 o menos con alcances razonables. Tercero, una batería de regresores placebo generados como ruido con la misma suavidad espacial que la variable de misiones; me haría dudar que una fracción apreciable de ellos obtuviera un $t$ tan grande como 5,8. Añadiría una pregunta histórica: por qué las misiones se establecieron en esas dos regiones.

</details>

**Ejercicio 5 (avanzado).** En dos villas vecinas A y B, los motines ocurren el 12 y el 16 de marzo. El precio subió en ambas en octubre, tras una helada común. El 14 de marzo llegó a B un pasquín copiado del que circuló en A. Escribe qué aporta cada dato a la evaluación de contagio frente a choque común, y qué observación sería la más valiosa que falta.

<details>
<summary>Solución</summary>

El alza común de octubre es evidencia de choque compartido y establece que ambas villas estaban en riesgo: por sí sola, predice motines próximos pero no un orden. El desfase de cuatro días es compatible con contagio y también con umbrales ligeramente distintos ante el mismo choque. El pasquín es la evidencia más diagnóstica: documenta transmisión de contenido desde A antes del motín de B, algo que la helada no predice, aunque no prueba que sin él B no se hubiera amotinado. La observación más valiosa que falta sería una villa C con la misma helada y el mismo precio pero sin comunicación con A, por ejemplo por un puente caído: su comportamiento aproxima el contrafactual de choque sin contagio.

</details>

## ⚠️ Errores frecuentes

**Contar filas como observaciones independientes.** Es el problema de Galton en estado puro. Antes de informar un $N$, pregúntate cuántos episodios, regiones o linajes hay.

**Correlacionar dos mapas suaves y contar una historia.** Dos gradientes sobre el mismo territorio correlacionan con facilidad. Sin un placebo de igual suavidad, el coeficiente dice poco.

**Elegir la matriz de vecindad por el resultado.** $W$ es un supuesto sustantivo sobre cómo viajan las cosas. Se justifica con historia y se fija antes, o se muestran varias.

**Leer el rezago espacial como contagio.** El resultado de los vecinos recoge cualquier choque regional omitido. Sin fechas finas o variación que afecte solo a algunos, la interpretación es frágil.

**Creer que la corrección de errores arregla el sesgo.** Los errores de Conley atienden a la incertidumbre. Un confusor regional sigue sesgando la estimación puntual.

**Tratar la dependencia solo como molestia.** Si la pregunta es por qué se propagan las rebeliones, la autocorrelación es el dato. Eliminarla por reflejo puede eliminar el fenómeno.

## ✅ Autoevaluación y rúbrica

Has llegado al final del bloque, y la pregunta con que empezó sigue ahí. Antes de pasar a lo siguiente, escribe con tus palabras lo que le contarías a alguien que no hizo estas diez clases, apoyándote en estas preguntas:

1. ¿Cuál fue la objeción de Galton a Tylor y por qué sigue siendo pertinente?
2. ¿Qué mide la I de Moran y por qué su valor esperado sin autocorrelación no es cero?
3. ¿Por qué dos variables espacialmente suaves e independientes pueden correlacionar con fuerza?
4. Distingue contagio, choque común y homofilia con un ejemplo propio y una predicción para cada uno.
5. ¿Qué arregla y qué no arregla un error estándar de Conley?
6. Después de todo el bloque, ¿anticipa el precio del trigo los motines de subsistencia? Contesta en cinco líneas, indicando qué tipo de evidencia sostendría cada parte de tu respuesta.

El análisis integrador del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Preregistro | 15 % | Escrito después de los resultados | Fechado y ejecutable | Documenta las desviaciones del plan |
| Estimación y panel | 20 % | Solo regresión agrupada | Tabla de cuatro columnas | Lectura de qué confusor mueve cada columna |
| Validación temporal | 25 % | Partición aleatoria | Origen móvil con líneas de base | Análisis dejando fuera cada episodio |
| Dependencia espacial | 20 % | No se examina | I de Moran de residuos | Conclusión bajo dos alcances o dos matrices |
| Amenazas y lenguaje | 20 % | Verbos causales | Amenazas pertinentes | Propone el diseño que permitiría hablar de causas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Los casos cercanos o conectados se parecen, y eso reduce la información real.
> - El número de filas no es el número de veces que la historia hizo la prueba.
> - Decir quién cuenta como vecino de quién es un supuesto que hay que justificar.
> - Que los vecinos se parezcan no prueba contagio: puede haber un golpe común a todos.
> - Corregir los márgenes de error no corrige una causa regional omitida.
>
> **Si te quedas con una sola idea:** doce vecinos diciendo lo mismo pueden ser un solo testigo.
>
> 💡 **Tip:** Antes de impresionarte con el tamaño de una muestra, pregunta cuántas regiones o episodios distintos hay.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Tylor, E. B. (1889). *On a method of investigating the development of institutions; applied to laws of marriage and descent*. The Journal of the Anthropological Institute of Great Britain and Ireland. — El artículo que provocó la objeción. Leer también la discusión posterior a la conferencia.
- Naroll, R. (1961). *Two solutions to Galton's problem*. Philosophy of Science. — Intento clásico de tratamiento en antropología comparada.
- Mace, R., Pagel, M. (1994). *The comparative method in anthropology*. Current Anthropology. — Exposición del enfoque filogenético, con comentarios críticos y respuesta.
- Moran, P. A. P. (1950). *Notes on continuous stochastic phenomena*. Biometrika. — Origen de la medida de autocorrelación espacial que lleva su nombre.
- Tobler, W. R. (1970). *A computer movie simulating urban growth in the Detroit region*. Economic Geography. — Fuente de la llamada primera ley de la geografía.
- Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer Academic Publishers. — Tratamiento sistemático de modelos de rezago y de error espacial.
- Conley, T. G. (1999). *GMM estimation with cross sectional dependence*. Journal of Econometrics. — Fundamento de los errores estándar robustos a dependencia espacial.
- Franzese, R. J., Hays, J. C. (2007). *Spatial econometric models of cross-sectional interdependence in political science panel and time-series-cross-section data*. Political Analysis. — Sobre cómo distinguir interdependencia de choques comunes.
- Roberts, S., Winters, J. (2013). *Linguistic diversity and traffic accidents: Lessons from statistical studies of cultural traits*. PLoS ONE. — Demostración accesible de correlaciones espurias entre rasgos culturales.
- Kelly, M. (2019). *The standard errors of persistence*. SSRN Electronic Journal. — Documento de trabajo con la crítica a la literatura de persistencia. Leer primero los ejercicios con ruido espacial.
- Conley, T. G., Kelly, M. (2025). *The standard errors of persistence*. Journal of International Economics. — Desarrollo publicado del argumento. Leer las recomendaciones para la práctica.
- Aidt, T., Leon-Ablan, G., Satchell, M. (2022). *The social dynamics of collective action: Evidence from the diffusion of the Swing riots, 1830–1831*. The Journal of Politics. — Difusión de disturbios con fechas y lugares. Atender a la estrategia de identificación.
- Weyland, K. (2014). *Making Waves: Democratic Contention in Europe and Latin America since the Revolutions of 1848*. Cambridge University Press. — Olas de movilización y su difusión hacia y dentro de América Latina.
- Dell, M. (2010). *The persistent effects of Peru's mining mita*. Econometrica. — Para releer con la pregunta espacial en mente.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C079 · Análisis de supervivencia: cuánto duran Estados y regímenes](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md) | [Bloque B04](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C025 · Demografía histórica →](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) |

🧪 **Práctica del bloque B04:** [Laboratorio](../../labs/B04.md) · [Notebook](../../notebooks/B04.md) · [Evaluación](../../evaluacion/B04.md)
