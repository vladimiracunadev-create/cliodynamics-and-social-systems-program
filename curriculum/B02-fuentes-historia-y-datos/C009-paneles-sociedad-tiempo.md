<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C008 · Seshat y codificación histórica](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C010 · Valores faltantes y certeza →](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C009 · Paneles sociedad-tiempo

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la organización de datos en panel y sus problemas de composición y selección están formalmente establecidos; la dificultad está en definir unidades históricas estables.

![Mapa de la clase C009](../../assets/diagramas/clases/C009.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo armar la tabla cuando quieres seguir varios lugares a lo largo del tiempo. A esa tabla se le llama panel: cada fila es un lugar en un momento. Parece puro orden, pero si defines mal qué es «el mismo lugar», todo lo que calcules después queda chueco.
>
> **Piénsalo así.** Es como llevar las notas de un curso durante cuatro años. Si dos alumnos se llaman igual, o se van los que tenían peores notas, el promedio del curso puede subir sin que nadie haya aprendido más.
>
> **Al terminar vas a poder** diseñar una tabla de lugares y fechas antes de llenarla, con una forma segura de identificar cada fila y atención a quién entra y quién sale.
<!-- /intro -->

## 🏛️ Caso de apertura

Un equipo ficticio reúne conteos de tributarios para un corregimiento andino en tres cortes: 1575, 1600 y 1625. Calcula el promedio de tributarios por repartimiento en cada corte y obtiene 1.000, 820 y 910. El titular del informe se escribe solo: tras un cuarto de siglo de caída, la población tributaria inició una recuperación de alrededor del 11 % entre 1600 y 1625.

Una integrante del equipo pide ver cuántos repartimientos entran en cada promedio. Son cinco en 1575, cinco en 1600 y tres en 1625. Pide ver cuáles faltan en 1625. Faltan los dos más pequeños. Pide ver por qué faltan. La respuesta, en este caso construido, es la más natural del mundo: se habían reducido tanto que fueron agregados administrativamente a un vecino o dejaron de justificar una revisita propia. Cuando se calcula el promedio de 1600 solo con los tres repartimientos que sí aparecen en 1625, resulta mayor que 910. Esos tres siguieron cayendo. La «recuperación» consistió en que las unidades pequeñas abandonaron el denominador.

El caso es ficticio y el mecanismo no lo es. Quien trabaja con la tasa de la visita general toledana y con documentación posterior se enfrenta exactamente a esto: la cobertura cambia entre cortes, la edición disponible cubre unas regiones y no otras (Cook, 1975), y la probabilidad de que un lugar vuelva a ser contado no es independiente de lo que le ocurrió a ese lugar. Noble David Cook construyó sus estimaciones regionales teniendo que resolver, región por región, qué conteos eran enlazables entre sí (Cook, 1981).

Lo instructivo es que ninguna celda del informe original era falsa. Cada conteo estaba bien transcrito, cada promedio bien calculado. El error vivía en una operación que nadie escribió explícitamente: tratar tres promedios sobre tres conjuntos de unidades como si fueran la historia de un mismo conjunto. La clase consiste en hacer visible esa operación y en aprender qué poner en su lugar.

## 🎯 Propósito

Una pregunta cliodinámica casi siempre tiene dos ejes. Queremos saber si las provincias que soportaban más presión tributaria perdieron más gente, si la población cayó antes en la costa que en la sierra, si la recuperación fue más lenta donde había mita. Cada una de esas frases compara unidades entre sí y compara cada unidad consigo misma en otro momento. La estructura de datos que permite hacer ambas cosas es el panel: una tabla en la que cada fila corresponde a una unidad en un momento.

La decisión de investigación que esta clase habilita es **diseñar la tabla antes de llenarla**: elegir la unidad, la resolución temporal y la clave que identifica cada fila, y prever qué se hará cuando las unidades nazcan, mueran, se fusionen, se dividan o simplemente no hayan sido observadas. Es un trabajo poco vistoso y sus errores se cuentan entre los más caros de la investigación cuantitativa, porque no producen mensajes de error. Un panel mal construido corre perfectamente y devuelve coeficientes con tres decimales.

En el caso conductor del bloque, el problema es inmediato. Disponemos de conteos de tributarios para repartimientos andinos en fechas irregulares: una visita en 1562, otra en 1567, la tasa de la década de 1570, revisitas dispersas después, numeraciones más tarde. Con eso se quiere dibujar una curva. Esta clase muestra que la curva obtenida puede depender menos de lo que les ocurrió a los pueblos que de cuáles pueblos tienen dato en cada fecha, y enseña a detectar la diferencia. La estimación econométrica con efectos fijos viene después, en [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md); aquí el objeto es la construcción y la auditoría de la tabla.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Definir** la unidad de análisis, la resolución temporal y la clave primaria de un panel histórico, y verificar que la clave es única.
2. **Distinguir** paneles balanceados y desbalanceados, y formato largo y ancho.
3. **Descomponer** el cambio de un agregado en cambio dentro de unidades y cambio por composición de la muestra.
4. **Construir** una tabla de correspondencias para unidades que se fusionan o se dividen.
5. **Implementar** en Python la detección de claves duplicadas y la comparación entre una serie ingenua y una serie de muestra constante.
6. **Identificar** situaciones de selección por supervivencia y de inferencia ecológica en datos coloniales.
7. **Redactar** la ficha de diseño de un panel, con la población a la que sus conclusiones pueden y no pueden extenderse.

**Prerrequisitos:** fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)) y Seshat y codificación histórica ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)). Se usa aritmética de porcentajes y medias; no se requiere regresión.

## 🧩 Conceptos clave

**Unidad de análisis.** Es la entidad de la que se predica cada fila. *Definición operacional:* se puede escribir el criterio que permite decir que la unidad observada en $t$ y la observada en $t+1$ son la misma. *Contraejemplo:* «la población de Huamanga» no identifica una unidad hasta que se dice si es la ciudad, el corregimiento o el obispado, cuyas trayectorias pueden diferir en signo.

**Clave primaria.** Es el conjunto mínimo de columnas que identifica de manera única cada fila, en el caso típico unidad y fecha. *Definición operacional:* el número de combinaciones distintas de esas columnas es igual al número de filas. *Contraejemplo:* usar el nombre del pueblo como identificador falla en cuanto hay dos San Pedro, o un pueblo cuyo nombre se escribe de tres maneras.

**Panel balanceado.** Un panel está balanceado cuando todas las unidades se observan en todos los cortes. *Definición operacional:* el número de filas es igual al producto del número de unidades por el número de periodos, sin celdas implícitamente ausentes. *Contraejemplo:* un panel con todas sus filas presentes pero con la variable principal vacía en la mitad de ellas está balanceado en apariencia y desbalanceado para todo efecto analítico.

**Efecto de composición.** Es la parte del cambio de un agregado que se debe a que cambió el conjunto de unidades agregadas. *Definición operacional:* la diferencia entre la variación calculada con todas las unidades disponibles en cada corte y la calculada con un conjunto fijo de unidades. *Contraejemplo:* si salen del panel unidades cuya media es idéntica a la de las que quedan, hay pérdida de cobertura sin efecto de composición sobre la media.

**Tabla de correspondencias.** Es la tabla que relaciona identificadores de unidades en un momento con identificadores en otro, incluidas fusiones y divisiones. *Definición operacional:* para cada evento de cambio registra unidades de origen, unidades de destino, fecha, fuente y regla de reparto. *Contraejemplo:* renombrar en la propia tabla de datos la unidad absorbida con el nombre de la absorbente borra el evento y hace irreversible la decisión.

**Selección por supervivencia.** Es el sesgo que aparece cuando la probabilidad de permanecer en el panel depende del resultado que se estudia. *Definición operacional:* la salida de una unidad puede predecirse con valores previos o contemporáneos de la variable de resultado. *Contraejemplo:* perder las unidades cuyos legajos estaban al final de una estantería que se inundó no es, por sí mismo, selección por supervivencia demográfica, aunque sea pérdida de datos.

## 📖 Desarrollo

### Origen intelectual: seguir a los mismos

La idea de observar repetidamente a las mismas unidades se desarrolló en paralelo en varias disciplinas: estudios de hogares en economía, cohortes en epidemiología, seguimientos de alumnos en educación. Su atractivo es siempre el mismo. Una comparación transversal entre un lugar con mita y otro sin mita mezcla el efecto de la mita con todo lo demás en que difieren ambos lugares: altitud, suelos, distancia a los caminos, historia anterior. Si en cambio se compara cada lugar consigo mismo antes y después, todo lo que es constante en ese lugar deja de confundir. La formalización econométrica de esa intuición, con sus supuestos y sus límites, ocupa una parte central de manuales como el de Jeffrey Wooldridge (Wooldridge, 2010), y la tradición de análisis longitudinal en ciencias sociales y de la conducta la desarrolla como modelización del cambio individual (Singer y Willett, 2003).

En historia, la ventaja viene acompañada de una dificultad que esos campos padecen menos. Una persona encuestada en 2010 es, sin mucha discusión, la misma persona en 2015. Un repartimiento andino en 1575 y «el mismo» repartimiento en 1683 pueden compartir el nombre y diferir en territorio, en pueblos, en linajes gobernantes y en criterio de adscripción de su gente. En un panel histórico la identidad de la unidad es una hipótesis.

### Diseño: las cuatro decisiones

Construir un panel exige tomar cuatro decisiones en orden.

La primera es la **unidad**. Conviene elegir la más pequeña para la que la fuente entrega datos de forma estable, porque agregar después es posible y desagregar no. Para el caso andino, eso puede significar trabajar con repartimientos y conservar, cuando existan, los pueblos o ayllus como nivel inferior.

La segunda es la **resolución temporal**. Hay dos opciones honestas. Una es conservar las fechas reales de observación, por irregulares que sean, con una columna de año. La otra es definir cortes regulares y asignar a cada corte la observación más cercana dentro de una tolerancia declarada, conservando en otra columna el año real. Lo que no es honesto es interpolar hacia cortes regulares y luego tratar los valores interpolados como observaciones: se fabrica suavidad, se fabrica tamaño muestral y se borran justamente las crisis breves.

La tercera es la **clave**. Identificadores propios, opacos y permanentes, como `R017`, separados de los nombres. Los nombres van en una tabla de variantes. La pareja identificador-año debe ser única, y cuando hay dos conteos rivales para la misma pareja la clave se amplía con la fuente: no se elige uno en silencio ni se promedian.

La cuarta es la **forma**. En formato ancho hay una fila por unidad y una columna por fecha, cómodo para mirar. En formato largo hay una fila por observación, cómodo para validar, filtrar y unir. La convención de datos ordenados, en la que cada variable es una columna y cada observación una fila, da el criterio general (Wickham, 2014). La tabla de trabajo de un panel histórico debería ser larga; las vistas anchas se generan.

### Mecanismo: cómo un agregado cambia sin que cambie nadie

El núcleo conceptual de la clase cabe en una identidad. Sea $S_t$ el conjunto de unidades observadas en el corte $t$ e $\bar{y}_t(S)$ la media de la variable en ese corte calculada sobre el conjunto $S$. El cambio ingenuo entre 0 y 1 puede escribirse sumando y restando la media inicial de las unidades que permanecen:

$$
\bar{y}_1(S_1)-\bar{y}_0(S_0)=\underbrace{\bar{y}_1(S_1)-\bar{y}_0(S_1)}_{\text{cambio en unidades fijas}}+\underbrace{\bar{y}_0(S_1)-\bar{y}_0(S_0)}_{\text{composición}},
$$

válida cuando $S_1$ es un subconjunto de $S_0$, es decir, cuando hay salidas y no entradas. El primer término compara a los supervivientes consigo mismos. El segundo mide cuánto habría cambiado la media solo por retirar a los que salieron, evaluando todo en la fecha inicial. Si las unidades que salen eran pequeñas, el segundo término es positivo y puede tapar o invertir un primer término negativo.

Este fenómeno es pariente de la paradoja discutida por E. H. Simpson, en la que una asociación presente en cada subgrupo se atenúa o cambia de signo al agregar (Simpson, 1951). Y es un caso de lo que la literatura causal llama sesgo de selección endógena: condicionar en una variable, aquí «seguir siendo observado», que es consecuencia del resultado o comparte causas con él (Elwert y Winship, 2014).

```mermaid
flowchart TD
    A[Choque sobre un repartimiento] --> B[Caida de tributarios]
    B --> C{Sigue justificando revisita propia}
    C -->|Si| D[Aparece en el corte siguiente]
    C -->|No| E[Se agrega a un vecino o desaparece del registro]
    D --> F[Media ingenua calculada sobre supervivientes]
    E --> G[Sale del denominador]
    G --> F
    F --> H[Recuperacion aparente]
    D --> I[Serie de unidades fijas]
    E --> J[Tabla de correspondencias]
    J --> K[Serie sobre perimetro constante]
    I --> L[Comparacion y reporte de ambas]
    K --> L
```

El diagrama muestra además que hay dos reparaciones distintas. La rama `I` restringe el análisis a unidades presentes en todos los cortes y responde qué les pasó a los supervivientes. La rama `K` usa la tabla de correspondencias para reconstruir un perímetro constante y responde qué le pasó a la región. No son intercambiables, y cuando divergen la divergencia es informativa.

### Medición: fusiones, divisiones y niveles

Supongamos que en 1600 los repartimientos R04 y R05 se fusionan en R06. Para variables **extensivas**, que se suman (tributarios, pesos recaudados), la reconstrucción es directa hacia adelante: se suman R04 y R05 en los cortes anteriores y se obtiene la serie del perímetro de R06. Hacia atrás, repartir R06 entre sus componentes exige un supuesto sobre proporciones, que debe quedar en la tabla de correspondencias y variarse.

Para variables **intensivas**, que no se suman (tasa por tributario, proporción de forasteros), la agregación correcta pondera por el denominador pertinente. Si R04 tiene 900 tributarios con un 10 % de reservados y R05 tiene 100 con un 40 %, la proporción conjunta es 13 %, no 25 %. Promediar tasas sin ponderar es uno de los errores de panel más comunes.

El nivel de agregación condiciona, además, qué se puede inferir. William Robinson mostró que la correlación entre dos variables calculada sobre agregados territoriales puede diferir mucho, incluso en signo, de la correlación entre los individuos que los componen (Robinson, 1950). Si en un panel de repartimientos encontramos que mayor carga tributaria se asocia con mayor emigración, hemos aprendido algo sobre repartimientos. Afirmar que los hogares más cargados emigraron más es otra proposición y requiere datos de hogares.

### Variantes: paneles densos, ralos y de eventos

Los paneles históricos se presentan en tres tipos con problemas diferentes. Los **densos** tienen muchas fechas por unidad: series de diezmos, de producción minera o de recaudación en cajas reales. En ellos dominan la autocorrelación y los cambios de definición a mitad de serie. Los **ralos** tienen pocas fechas por unidad, como los conteos de tributarios. En ellos dominan la composición y la tentación de interpolar. Los **de eventos** registran cuándo ocurre algo, como el abandono de un pueblo o una rebelión, y su forma natural es la de duración hasta el evento, con censura, que se trata en [C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md).

Hay también paneles cuyo eje transversal no es territorial sino de polidades, como los que se derivan de Seshat. Ahí las unidades se suceden unas a otras sobre el mismo suelo, y la pregunta de si la unidad de 1400 y la de 1500 en la región del Cuzco son «la misma» se vuelve sustantiva: la respuesta decide si una expansión imperial aparece como crecimiento de una unidad o como reemplazo de muchas.

### Frontera: persistencia y paneles de dos momentos muy lejanos

Una de las aplicaciones más influyentes de datos andinos a la economía histórica es el estudio de Melissa Dell sobre la mita minera, que compara localidades a ambos lados del límite de la región sujeta al reclutamiento para Potosí y Huancavelica y encuentra peores resultados contemporáneos de consumo y de salud infantil dentro de ella (Dell, 2010). El diseño es una discontinuidad geográfica, con datos históricos para parte de los mecanismos y resultados medidos siglos después.

Desde el punto de vista de esta clase, ese tipo de trabajo plantea la pregunta de qué ocurre en el enorme intervalo entre causa propuesta y resultado. Entre la mita y una encuesta de hogares moderna, la gente se movió, los distritos cambiaron de perímetro y hubo reformas agrarias, guerras y migraciones masivas. Si la probabilidad de que una familia siga en el lugar depende del trato recibido, comparar lugares hoy incorpora selección acumulada. El estudio discute la migración y ofrece análisis al respecto; la lección general es que un panel de dos momentos separados por dos siglos o más necesita argumentar la continuidad de sus unidades con el mismo cuidado con que argumenta su identificación causal.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C009](../../assets/diagramas/clases/C009-ejemplo.svg)

Reconstruimos el caso de apertura con cinco repartimientos **ficticios**. Los valores son tributarios registrados.

| Repartimiento | 1575 | 1600 | 1625 |
|---|---|---|---|
| R01 | 1.600 | 1.320 | 1.150 |
| R02 | 1.300 | 1.070 | 920 |
| R03 | 1.100 | 860 | 660 |
| R04 | 600 | 500 | sin revisita propia |
| R05 | 400 | 350 | sin revisita propia |

**Paso 1. La serie ingenua.** La media de 1575 sobre cinco unidades es $5.000/5=1.000$. La de 1600 es $4.100/5=820$. La de 1625, sobre las tres unidades con dato, es $2.730/3=910$. La serie dice: caída del 18 % y luego subida del 11 %.

**Paso 2. La serie de supervivientes.** Restringimos a R01, R02 y R03. Sus sumas son 4.000, 3.250 y 2.730, y sus medias 1.333, 1.083 y 910. Entre 1600 y 1625 la variación es

$$
\frac{2.730}{3.250}-1\approx -16{,}0\,\%.
$$

El signo se invirtió. Donde la serie ingenua veía una recuperación del 11 %, los mismos repartimientos comparados consigo mismos muestran una caída del 16 %.

**Paso 3. Descomponer.** Entre 1600 y 1625 la media ingenua sube 90 tributarios, de 820 a 910. El cambio en unidades fijas es $910-1.083{,}3=-173{,}3$. El término de composición es la media de 1600 de los supervivientes menos la media de 1600 de todos: $1.083{,}3-820=263{,}3$. Se comprueba la identidad:

$$
-173{,}3+263{,}3=90{,}0.
$$

La salida de dos unidades pequeñas aportó $+263$ a la media, más que suficiente para tapar una caída de 173.

**Paso 4. Perímetro constante con información adicional.** Supongamos ahora que encontramos la razón de la ausencia: R04 fue agregado a R02 y R05 a R03 antes de 1625, de modo que las cifras de 1625 para R02 y R03 **ya incluyen** a su gente. Esto cambia todo de nuevo. La región entera tenía 4.100 tributarios en 1600 y 2.730 en 1625:

$$
\frac{2.730}{4.100}-1\approx -33{,}4\,\%.
$$

Si, por el contrario, R04 y R05 simplemente no fueron revisitados y su gente no está contada en ninguna parte en 1625, el total regional de ese año es desconocido y la cifra de $-33\,\%$ sería un error grave.

**Paso 5. Acotar cuando no se sabe cuál es el caso.** Si no sabemos si hubo agregación, el total de 1625 está entre 2.730 (todo incluido ya) y 2.730 más lo que R04 y R05 pudieran tener por separado. Con el supuesto declarado de que no crecieron, su aporte está entre 0 y $500+350=850$. El total de 1625 queda en $[2.730;\ 3.580]$ y la variación regional en $[-33{,}4\,\%;\ -12{,}7\,\%]$.

**Paso 6. Redactar.** «Entre 1600 y 1625 los tributarios registrados en la región disminuyeron entre un 13 % y un 33 %, según se trate la ausencia de dos repartimientos como falta de revisita o como agregación a sus vecinos. La media por repartimiento observado aumenta en el periodo por un efecto de composición y no debe usarse como indicador de recuperación». Obsérvese que la frase habla de tributarios registrados. Pasar a habitantes exige, además, lo aprendido en [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md).

## 💻 Práctica en código

El programa parte del panel en formato largo. Primero verifica la unicidad de la clave, con un duplicado introducido a propósito para que el control tenga algo que encontrar. Después calcula la serie ingenua, la de unidades fijas y la descomposición, y finalmente las cotas regionales. Todos los datos son ficticios.

```python
from collections import Counter

filas = [
    ("R01", 1575, 1600), ("R01", 1600, 1320), ("R01", 1625, 1150),
    ("R02", 1575, 1300), ("R02", 1600, 1070), ("R02", 1625, 920),
    ("R03", 1575, 1100), ("R03", 1600, 860),  ("R03", 1625, 660),
    ("R04", 1575, 600),  ("R04", 1600, 500),
    ("R05", 1575, 400),  ("R05", 1600, 350),
    ("R03", 1600, 860),  # fila repetida al pegar dos transcripciones
]

conteo = Counter((u, t) for u, t, _ in filas)
duplicadas = {k: n for k, n in conteo.items() if n > 1}
print("claves duplicadas:", duplicadas)

panel = {}
for u, t, y in filas:
    if (u, t) in panel and panel[u, t] != y:
        raise ValueError(f"valores en conflicto para {(u, t)}: resolver a mano")
    panel[u, t] = y

cortes = sorted({t for _, t in panel})
def unidades(t):
    return {u for u, s in panel if s == t}
def media(t, conjunto):
    return sum(panel[u, t] for u in conjunto) / len(conjunto)

fijas = set.intersection(*(unidades(t) for t in cortes))
print("unidades presentes en todos los cortes:", sorted(fijas))
print(f"{'corte':>5} {'n':>2} {'media ingenua':>14} {'media fijas':>12}")
for t in cortes:
    print(f"{t:>5} {len(unidades(t)):>2} {media(t, unidades(t)):>14.1f} {media(t, fijas):>12.1f}")

t0, t1 = 1600, 1625
s0, s1 = unidades(t0), unidades(t1)
assert s1 <= s0, "la identidad usada supone salidas sin entradas"
total = media(t1, s1) - media(t0, s0)
dentro = media(t1, s1) - media(t0, s1)
composicion = media(t0, s1) - media(t0, s0)
print(f"\ncambio ingenuo {total:+.1f} = dentro {dentro:+.1f} + composicion {composicion:+.1f}")

base = sum(panel[u, t0] for u in s0)
observado = sum(panel[u, t1] for u in s1)
techo = observado + sum(panel[u, t0] for u in s0 - s1)
print(f"variacion regional entre {100*(observado/base-1):.1f} % y {100*(techo/base-1):.1f} %")
```

La primera línea de la salida denuncia la fila repetida de R03 en 1600. Como ambas copias tienen el mismo valor, el programa continúa con una sola; si hubieran diferido en un tributario, se habría detenido. Esa asimetría es deliberada: un duplicado exacto es un accidente de ensamblaje, y dos valores distintos para la misma clave son un problema histórico que ningún `drop_duplicates` debe resolver.

La tabla central pone una junto a otra las dos series. En la columna ingenua se ve el rebote de 1625; en la de unidades fijas, un descenso sostenido. La columna `n` es la que un lector debería exigir siempre: el rebote coincide con el paso de cinco unidades a tres. La línea de descomposición reproduce la aritmética del paso 3 y la última, las cotas del paso 5. Como extensión, agrega un repartimiento R06 que *entre* en 1625 y observa cómo salta el `assert`; después deduce la identidad con un término adicional para las entradas.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza**, porque es aritmética, que la variación de una media calculada sobre conjuntos distintos de unidades no identifica el cambio experimentado por ninguna de ellas. No hay discusión posible sobre la identidad de descomposición. Lo que puede discutirse en un caso dado es qué término responde a la pregunta.

**Sostiene con firmeza** también que en series coloniales andinas la cobertura varió entre cortes y regiones, y que por tanto cualquier serie agregada necesita documentar qué unidades incluye. Las ediciones de fuentes y la historia demográfica de la región lo muestran en cada capítulo.

**Sostiene moderadamente** que la restricción a unidades observadas en todos los cortes es una buena primera aproximación. Elimina el efecto mecánico de composición, pero selecciona a los supervivientes, que pueden ser sistemáticamente los lugares más grandes, mejor situados o más valiosos para el fisco. Su trayectoria puede ser mejor o peor que la regional, y el signo del sesgo no puede fijarse sin información sobre por qué salieron los demás.

**Es materia de debate** cuánto puede concluirse de diseños que enlazan instituciones coloniales con resultados contemporáneos. La posición a favor sostiene que una discontinuidad bien argumentada, con controles geográficos y evidencia de mecanismos, identifica efectos persistentes que ninguna otra estrategia alcanza. La posición escéptica subraya la continuidad incierta de las unidades, la migración selectiva, la elección del límite y la dependencia espacial de los errores, que [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md) y [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) retoman. Un lector puede considerar convincente el resultado central de un estudio y dudosa la lista de mecanismos, o al revés.

**No sostiene** que un panel, por el hecho de serlo, entregue inferencia causal. La estructura longitudinal elimina la confusión por características constantes de las unidades y deja intactos los confusores que cambian en el tiempo: una epidemia que golpea más a los pueblos con mita es indistinguible, sin más información, de un efecto de la mita. Tampoco sostiene que interpolar entre visitas aporte observaciones. Y no sostiene conclusiones sobre hogares o personas cuando las unidades son repartimientos.

## 🌎 Desde Chile y América Latina

Chile ofrece un laboratorio excelente para aprender estos problemas con datos modernos antes de enfrentarlos con datos coloniales. Los censos republicanos existen desde el siglo XIX y cualquier intento de seguir departamentos, provincias o comunas a lo largo de ellos tropieza con anexiones, creación de provincias, la incorporación de Tarapacá y Antofagasta tras la Guerra del Pacífico, la ocupación de la Araucanía y la regionalización de los años setenta del siglo XX. Un panel provincial de población chilena sin tabla de correspondencias atribuirá a crecimiento demográfico lo que fue conquista o redibujo administrativo. La transición demográfica chilena, caso conductor de [B05](../B05-demografia-y-condiciones-materiales/README.md), depende en parte de resolver esto bien.

El caso de la Araucanía es especialmente instructivo en clave de composición. Antes de la ocupación militar, buena parte de su población no entraba en el universo censal efectivo. Un total nacional que la incorpora en un censo posterior suma personas que ya vivían allí. En el lenguaje de la clase, es una entrada de unidades, y la serie nacional necesita el término correspondiente.

En el resto del continente, las series largas más usadas en historia económica, sean de población, recaudación o comercio, atraviesan independencias, secesiones y cambios de soberanía sobre territorios extensos. La práctica recomendable es publicar siempre dos vistas: una sobre territorio contemporáneo a cada dato, que responde qué gobernaba ese Estado, y otra sobre perímetro constante, que responde qué ocurrió en ese espacio. Una pregunta sobre capacidad fiscal suele requerir la primera; una sobre crecimiento demográfico, la segunda. Confundirlas es frecuente porque ambas columnas se llaman igual.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, grupos de tres): la ficha de diseño.** El grupo recibe o escoge una pregunta con dos ejes, por ejemplo: «¿se recuperaron antes los corregimientos sin obligación de mita?». Debe producir, sin estimar nada, una ficha de diseño de dos páginas con: (1) definición de la unidad y criterio de identidad en el tiempo; (2) cortes temporales y tolerancia de asignación; (3) esquema de la clave; (4) borrador de tabla de correspondencias con al menos una fusión y una división hipotéticas; (5) tres mecanismos por los que una unidad podría salir del panel, indicando para cada uno la dirección esperada del sesgo; (6) la frase de alcance: a qué población se extenderán las conclusiones. Después los grupos intercambian fichas y actúan como adversarios: cada uno debe construir un conjunto de cinco unidades ficticias en el que el diseño del otro grupo produzca la conclusión equivocada.

**Ejercicio 1 (básico).** Una tabla tiene columnas `pueblo`, `año`, `fuente`, `tributarios` y contiene dos filas para San Juan en 1602, una de una revisita con 410 y otra de una relación con 455. ¿Cuál debe ser la clave? ¿Qué harías con las dos filas?

<details>
<summary>Solución</summary>

La clave debe incluir la fuente: (`pueblo_id`, `año`, `fuente_id`), con un identificador de pueblo que no sea el nombre. Se conservan ambas filas. La elección de un valor para el análisis se hace en una vista derivada, con una regla escrita (por ejemplo, preferir revisita sobre relación) y con el análisis repetido usando la alternativa. Antes conviene comprobar si la relación deriva de otro conteo y si ambos usan el mismo universo.

</details>

**Ejercicio 2 (básico-intermedio).** Dos unidades se fusionan. La primera tiene 900 tributarios con 10 % de reservados y la segunda 100 con 40 %. Calcula la proporción de reservados de la unidad fusionada y compárala con el promedio simple.

<details>
<summary>Solución</summary>

Hay $90+40=130$ reservados sobre 1.000, es decir, 13 %. El promedio simple de las dos tasas es 25 %, casi el doble. Para agregar una variable intensiva se pondera por su denominador. Nótese que hay que verificar además cuál es el denominador: si la proporción se definió sobre varones adultos y no sobre tributarios, la ponderación cambia.

</details>

**Ejercicio 3 (intermedio).** Una región tiene cuatro unidades con 200, 400, 600 y 800 tributarios en el corte inicial. En el final, cada una ha perdido el 10 %, pero solo se observan las dos menores. Calcula el cambio ingenuo de la media, el cambio en unidades fijas y la composición.

<details>
<summary>Solución</summary>

Media inicial de las cuatro: 500. Media final de las dos observadas: $(180+360)/2=270$. Cambio ingenuo: $-230$, es decir, $-46\,\%$. Media inicial de las dos observadas: 300, de modo que el cambio en unidades fijas es $270-300=-30$ ($-10\,\%$) y la composición $300-500=-200$. Aquí la salida de unidades grandes exagera la caída. El sesgo de composición no tiene un signo fijo: depende de quién sale.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un colega dispone de conteos en 1575 y 1625, interpola linealmente valores para cada uno de los años intermedios y corre una regresión del cambio anual en tributarios sobre una variable de epidemias. Obtiene un coeficiente cercano a cero y concluye que las epidemias no importaron. Evalúa el argumento.

<details>
<summary>Solución</summary>

La interpolación lineal impone que el cambio anual sea idéntico en todos los años del intervalo. La variable dependiente no tiene, por construcción, variación interanual dentro de cada unidad, de modo que no puede correlacionarse con la cronología de las epidemias. El coeficiente nulo es un artefacto. Además, el número de filas se multiplicó por unas cincuenta sin añadir información, con lo que los errores estándar serían engañosos aun si hubiera señal. El diseño correcto trabaja con el cambio total del intervalo y medidas acumuladas de exposición, o busca fuentes de mayor frecuencia.

</details>

**Ejercicio 5 (avanzado).** Demuestra cómo se generaliza la identidad de descomposición cuando hay salidas y también entradas. Sea $C=S_0\cap S_1$ el conjunto de unidades presentes en ambos cortes.

<details>
<summary>Solución</summary>

Se suma y se resta la media de $C$ en cada fecha:

$$
\bar{y}_1(S_1)-\bar{y}_0(S_0)=\big[\bar{y}_1(C)-\bar{y}_0(C)\big]+\big[\bar{y}_1(S_1)-\bar{y}_1(C)\big]+\big[\bar{y}_0(C)-\bar{y}_0(S_0)\big].
$$

El primer corchete es el cambio en unidades comunes, el segundo el efecto de las entradas evaluado en la fecha final y el tercero el efecto de las salidas evaluado en la fecha inicial. Cuando no hay entradas, $S_1=C$, el segundo corchete se anula y se recupera la fórmula de la clase. La identidad no requiere supuestos; interpretar cualquiera de los términos como causal sí.

</details>

## ⚠️ Errores frecuentes

**Reportar medias sin reportar $n$.** Cada punto de una serie de panel debe venir acompañado del número de unidades que lo componen. Es la defensa más barata contra la composición.

**Identificar unidades por su nombre.** Los topónimos coloniales varían en grafía, se repiten y se trasladan con los pueblos reducidos. El cruce por nombre funde lugares distintos y parte lugares iguales, y ambos errores son silenciosos.

**Resolver duplicados con la primera fila.** Cuando dos fuentes dan valores distintos para la misma unidad y fecha, quedarse con la que el archivo trae primero convierte el orden de carga en un supuesto historiográfico.

**Interpolar y contar lo interpolado.** Rellenar años puede ser útil para dibujar. Usar esos años como observaciones infla el tamaño muestral y suprime la variación que interesaba.

**Promediar tasas entre unidades de tamaños distintos.** La tasa regional se calcula sumando numeradores y denominadores. El promedio simple de tasas responde otra pregunta, la del repartimiento típico, que rara vez es la que se quería.

**Leer resultados de unidades como resultados de personas.** «Los pueblos con más mita perdieron más tributarios» no implica «los mitayos murieron más». Entre ambas frases están la migración, el cambio de categoría y la falacia ecológica.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué en un panel histórico la identidad de la unidad es una hipótesis? Da un ejemplo andino.
2. Escribe la descomposición del cambio de una media cuando hay salidas y explica cada término en una frase.
3. ¿Qué pregunta responde una serie de supervivientes y cuál una serie de perímetro constante?
4. ¿Qué diferencia hay entre agregar una variable extensiva y una intensiva?
5. ¿Qué confusión elimina la comparación de una unidad consigo misma y cuál deja intacta?
6. ¿Por qué un duplicado exacto y un duplicado con valores distintos merecen tratamientos diferentes?

La ficha de diseño del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Unidad e identidad temporal | 25 % | Nombra la unidad sin criterio | Criterio explícito | Criterio probado contra una fusión y una división |
| Clave y estructura | 15 % | Usa nombres como clave | Identificadores propios, formato largo | Prevé fuentes rivales en la clave |
| Correspondencias | 20 % | No hay tabla | Tabla con eventos y fechas | Distingue reparto observado de reparto supuesto |
| Mecanismos de salida | 25 % | Menciona «datos faltantes» | Tres mecanismos con dirección | Propone qué dato permitiría distinguirlos |
| Frase de alcance | 15 % | Generaliza a «la región» | Limita a unidades observadas | Declara además el nivel de inferencia admisible |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - En un panel, cada fila es una unidad en un momento.
> - Hay que poder decir que el lugar de una fecha es el mismo de la otra.
> - Los nombres de los pueblos son malos identificadores: se repiten y cambian.
> - Un promedio puede moverse solo porque cambiaron los lugares que lo componen.
> - Si dos fuentes chocan, no se resuelve quedándose con la primera fila.
>
> **Si te quedas con una sola idea:** antes de preguntar qué cambió, asegúrate de estar mirando lo mismo dos veces.
>
> 💡 **Tip:** Dibuja en papel una tabla de tres pueblos y tres fechas y ve probando ahí cada problema que aparece en la clase.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Cook, N. D. (1975). *Tasa de la visita general de Francisco de Toledo*. Universidad Nacional Mayor de San Marcos. — Material primario editado para el corte de la década de 1570. Leer la introducción preguntando qué unidades incluye y cuáles faltan.
- Cook, N. D. (1981). *Demographic Collapse: Indian Peru, 1520–1620*. Cambridge University Press. — Construcción de series regionales con conteos irregulares. Leer un capítulo regional y reconstruir qué observaciones se enlazan entre sí.
- Wooldridge, J. M. (2010). *Econometric Analysis of Cross Section and Panel Data*. MIT Press. — Referencia técnica sobre paneles. Leer primero la introducción a modelos con efectos no observados; el resto acompaña a [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md).
- Singer, J. D., Willett, J. B. (2003). *Applied Longitudinal Data Analysis: Modeling Change and Event Occurrence*. Oxford University Press. — Exposición accesible de datos longitudinales. Empezar por los capítulos sobre estructura de los datos y exploración del cambio.
- Wickham, H. (2014). *Tidy data*. Journal of Statistical Software. — Criterio para formato largo y ancho. Leer los ejemplos de tablas desordenadas y buscar cuál se parece a la tuya.
- Simpson, E. H. (1951). *The interpretation of interaction in contingency tables*. Journal of the Royal Statistical Society: Series B. — Origen de la discusión sobre reversión al agregar. Leer preguntando qué información externa decide qué tabla es la relevante.
- Elwert, F., Winship, C. (2014). *Endogenous selection bias: the problem of conditioning on a collider variable*. Annual Review of Sociology. — Marco causal para la selección de unidades observadas. Leer los ejemplos de selección de muestra y dibujar el del caso de apertura.
- Robinson, W. S. (1950). *Ecological correlations and the behavior of individuals*. American Sociological Review. — Advertencia clásica sobre inferencias entre niveles. Artículo corto; rehacer uno de sus cálculos.
- Dell, M. (2010). *The persistent effects of Peru's mining mita*. Econometrica. — Aplicación influyente con geografía andina. Leer el diseño preguntando qué supuestos de continuidad de unidades y de población requiere.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C008 · Seshat y codificación histórica](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C010 · Valores faltantes y certeza →](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
