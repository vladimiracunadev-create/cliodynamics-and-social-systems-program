<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C046 · Estrés estatal](../B08-teoria-estructural-demografica/C046-estres-estatal.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C048 · Críticas y alternativas teóricas →](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
<!-- /nav -->

# C047 · Índices compuestos y sensibilidad

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la construcción de indicadores compuestos y el análisis de incertidumbre y sensibilidad son técnicas establecidas y documentadas; lo discutible es la validez de cada índice concreto al que se apliquen.

![Árbol de decisiones que se bifurca desde unas mismas series hasta tres curvas esquemáticas de tensión con máximos en momentos distintos.](../../assets/diagramas/clases/C047.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De lo que pasa cuando juntas varias presiones en un solo número y dibujas una curva. Entre los datos y la curva hay muchas decisiones, y cambiarlas puede cambiar la conclusión. La clase te enseña a mostrar cuánto depende tu resultado de cómo lo armaste.
>
> **Piénsalo así.** Piensa en el promedio de notas de un colegio. Según cuánto pese cada ramo, y si un rojo se puede compensar con un siete, la mejor alumna del curso puede ser una u otra. Nadie mintió: cambió la receta.
>
> **Al terminar vas a poder** construir un índice compuesto, probarlo con otras decisiones razonables y señalar cuál de esas decisiones es la que mueve la conclusión.
<!-- /intro -->

## 🏛️ Caso de apertura

El caso es una situación construida para la clase, sobre el caso conductor del bloque. Dos equipos reciben el encargo de estimar la tensión estructural en Inglaterra entre 1580 y 1650. Se les entregan las mismas fuentes publicadas: una serie de población, series de precios y salarios, recuentos de admisiones a instituciones de enseñanza y estimaciones de ingresos de la Corona. Ambos leen a Goldstone y ambos se proponen construir un indicador de tensión política con tres factores (Goldstone, 1991).

El primer equipo mide el componente popular con jornales diarios de la construcción deflactados por una canasta, mide el de élites con admisiones totales a universidades e Inns of Court y mide el fiscal con la razón entre gasto e ingreso ordinario. Normaliza cada serie dividiéndola por su valor en 1580, multiplica los tres factores y suaviza con una media móvil centrada de once años. Su curva sube casi sin interrupción y alcanza su máximo alrededor de 1640.

El segundo equipo mide el componente popular con un ingreso anual que incorpora cambios en días trabajados, mide el de élites con admisiones por cada mil jóvenes y mide el fiscal con servicio de obligaciones sobre ingresos. Normaliza por mínimo y máximo, promedia los tres componentes y no suaviza. Su curva tiene un máximo en la década de 1590, con sus malas cosechas y su guerra, desciende, y vuelve a subir a fines de la década de 1630 sin superar claramente el nivel anterior.

Ninguno cometió un error de cálculo. Ninguno tomó una decisión absurda. El primero escribirá que la teoría anticipa la guerra civil. El segundo escribirá que el indicador produce una falsa alarma de magnitud comparable medio siglo antes, en una década que terminó sin ruptura del Estado.

La discrepancia es el objeto de esta clase. La pregunta productiva deja de ser cuál de los dos tiene razón y pasa a ser: **de las decisiones en que difieren, ¿cuál o cuáles explican que sus conclusiones difieran?** Antes de continuar, haz una apuesta por escrito. Ordena de mayor a menor influencia estas cinco: serie salarial, denominador de admisiones, normalización, regla de agregación, suavizado. Al final de la práctica tendrás un procedimiento para comprobar apuestas de este tipo.

## 🎯 Propósito

Tu apuesta sobre qué decisión pesó más entre los dos equipos es una buena puerta de entrada a este problema: ocurre cada vez que alguien junta varias series en un solo número. Las tres clases anteriores construyeron los componentes de la teoría estructural-demográfica, la presión popular, la competencia de élites y el estrés fiscal. Esta se ocupa del momento en que alguien los reúne en una curva que sube antes de una revolución y la muestra en una conferencia.

Ese momento es delicado porque, entre las series originales y la curva final, hay una cadena de decisiones: qué indicadores entran, cómo se rellenan los años sin datos, cómo se llevan variables en unidades distintas a una escala común, qué año sirve de base, qué peso recibe cada una, cómo se combinan y cómo se suaviza el resultado. Cada eslabón admite varias opciones defendibles. Con siete decisiones y tres opciones por decisión hay 3⁷ = 2.187 índices posibles, y todos se pueden presentar con un párrafo de justificación. Si se informa solo uno, el lector no sabe si está viendo un hecho sobre la historia o un hecho sobre la elección.

Aprenderás a publicar un índice junto con la evidencia de cuánto dependen sus conclusiones de cómo fue construido, y a señalar qué decisión concentra esa dependencia. Las herramientas son conocidas: normalizar de forma explícita, comparar reglas de combinación, recorrer muchas especificaciones razonables para ver cuánto varía el resultado, y atribuir esa variación a sus fuentes.

Es una clase de método y te servirá fuera del bloque: lo que vale para un indicador de tensión política vale para un índice de capacidad estatal o de vulnerabilidad climática. Presupone [C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md), donde se introduce la normalización, y prepara [C048](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md), donde el índice se enfrenta a resultados.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Enumerar** las decisiones de construcción de un índice compuesto y clasificarlas en conceptuales, de medición y de cálculo.
2. **Calcular** el mismo índice con agregación aritmética y geométrica y explicar la diferencia en términos de compensabilidad.
3. **Demostrar** que la elección de normalización o de año base puede invertir un ordenamiento.
4. **Implementar** un análisis de incertidumbre por Monte Carlo sobre pesos y reglas, con semilla fija.
5. **Atribuir** la variación de una conclusión a sus decisiones de origen con un análisis de sensibilidad simple.
6. **Detectar** la fuga de información futura en normalizaciones y suavizados.
7. **Redactar** una ficha de índice que permita a un tercero reproducirlo y atacarlo.

**Prerrequisitos:** [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) a [C046](../B08-teoria-estructural-demografica/C046-estres-estatal.md); normalización e índices ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)); estadística descriptiva ([C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md)). Ayuda haber visto Monte Carlo e incertidumbre ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)), aunque no es indispensable.

## 🧩 Conceptos clave

**Indicador compuesto.** Es una receta que convierte varias variables en una sola puntuación para representar algo que tiene muchas dimensiones, como la «tensión estructural». Lo importante es que sea una receta completa: la lista de variables, las transformaciones, los pesos y la regla para combinarlas, escritas de modo que otra persona, con los mismos datos, obtenga el mismo número. Un «semáforo de riesgo» que un panel de expertos asigna después de discutir varias series puede ser muy valioso, pero no es un indicador compuesto, porque no hay una función que lo defina.

**Normalización.** Es el paso que pone variables de distinta naturaleza en una escala común, como cuando conviertes pesos, kilos y minutos a una misma «nota» para poder sumarlos. Hay varias maneras: dividir por un valor base, reescalar entre el mínimo y el máximo, restar el promedio y dividir por la dispersión, o usar rangos. Siempre hay que declarar con respecto a qué población y a qué periodo se calcula. Deflactar los precios a moneda constante es otra operación, necesaria, pero que por sí sola no te dice cómo sumar precios con proporciones de jóvenes.

**Compensabilidad.** Es la pregunta de si un valor muy alto en un componente puede «tapar» uno muy bajo en otro. La media aritmética es totalmente compensatoria: un 0,9 y un 0,1 dan lo mismo que dos 0,5. La media geométrica castiga el desequilibrio, y el mínimo no deja compensar nada. Cambiar los pesos dentro de una media aritmética modifica cuánto cuesta sustituir un componente por otro, pero no elimina la compensabilidad.

**Análisis de incertidumbre.** Es dejar que la duda sobre los datos y sobre las decisiones llegue hasta el resultado. En la práctica se muestrean muchas especificaciones de un conjunto declarado y se mira la distribución de la cantidad que interesa, por ejemplo el año en que el índice alcanza su máximo. No es lo mismo que una banda de confianza calculada solo con el error de una serie, que mantiene fijas todas las decisiones de construcción.

**Análisis de sensibilidad.** Va un paso más allá: reparte la variación del resultado entre sus causas. Pregunta qué parte de la varianza de la cantidad de interés se asocia a cada decisión, sola o combinada con otras (Saltelli et al., 2008). Mover un parámetro un 10 % alrededor de tu valor preferido solo explora el vecindario de esa especificación y puede no decir nada de las demás.

**Fuga temporal.** Ocurre cuando el valor del índice en el año $t$ usa información que solo se conoció después de $t$, como quien corrige el examen con las respuestas. Se detecta con una prueba simple: recorta los datos en $t$ y vuelve a calcular; si el valor de $t$ cambió, hay fuga. Corregir hoy una serie de 1600 con un hallazgo de archivo reciente es otra cosa: aporta información nueva sobre 1600, pero no sobre lo que pasó después.

## 📖 Desarrollo

### Origen intelectual: la larga disputa sobre sumar cosas distintas

Los índices compuestos se volvieron ubicuos con la medición internacional del desarrollo, la competitividad, la gobernanza y la sostenibilidad. Esa proliferación produjo dos literaturas. Una, constructiva, codificó buenas prácticas; su referencia central es el manual conjunto de la OCDE y el Centro Común de Investigación de la Comisión Europea, que ordena el trabajo en pasos que van del marco teórico a la visualización e incluye el análisis de incertidumbre y sensibilidad como paso obligado (OECD, 2008). Otra, crítica, preguntó qué significan esos números. Martin Ravallion llamó *mashup indices* a las puntuaciones cuyos componentes y pesos se eligen con escasa guía teórica, y mostró que las tasas de sustitución implícitas en índices muy conocidos pueden ser difíciles de defender cuando se las hace explícitas (Ravallion, 2012).

En la teoría estructural-demográfica, el índice tiene una función distinta de la de un ranking de países. El indicador de tensión política pretende representar una *hipótesis de interacción*: que el riesgo depende de la coincidencia de tres deterioros. De ahí la forma multiplicativa que Goldstone propone y que Turchin conserva en su aplicación a Estados Unidos (Turchin, 2016). Esto da a la elección de agregación un estatuto particular. Pasar del producto a la suma no es un análisis de robustez neutro, porque cambia la proposición que se está evaluando. Volveremos sobre ello.

La tercera herencia es la metodología de ciencia abierta, el movimiento que pide declarar de antemano cómo se va a analizar. La observación de que la flexibilidad no declarada en el análisis infla la tasa de hallazgos espurios fue formulada con fuerza para la psicología (Simmons et al., 2011), y la respuesta de presentar el conjunto completo de análisis razonables se conoce como análisis de multiverso: no escoger un camino, sino mostrar el resultado en todos los caminos razonables (Steegen et al., 2016). Un índice histórico es un terreno ideal para ambas cosas: muchas decisiones, pocas crisis contra las cuales evaluarse y un desenlace conocido por quien decide.

### Mecanismo: la cadena de decisiones

Conviene ver la construcción como un árbol. Cada nivel es una decisión y cada rama, una opción defendible.

```mermaid
flowchart TD
    A["Concepto: tensión estructural"] --> B["Selección de indicadores"]
    B --> C["Tratamiento de años faltantes"]
    C --> D["Denominadores y deflactores"]
    D --> E["Normalización y año base"]
    E --> F["Pesos"]
    F --> G["Agregación: suma, producto o mínimo"]
    G --> H["Suavizado"]
    H --> I["Cantidad de interés: año del máximo, pendiente o umbral"]
    I --> J{"Conclusión"}
    B -.->|"decisión conceptual"| K["Justificar con teoría"]
    C -.->|"decisión de medición"| L["Justificar con fuentes"]
    E -.->|"decisión de cálculo"| M["Justificar con multiverso"]
    G -.->|"decisión conceptual"| K
    H -.->|"decisión de cálculo"| M
```

Las líneas punteadas distinguen tres clases de decisión, y la distinción gobierna qué hacer con cada una. Las **conceptuales** definen de qué trata el índice: si el componente de élites es credencial o patrimonial, si la agregación es interactiva. Se justifican con teoría y se fijan antes; variar sobre ellas es comparar hipótesis distintas. Las **de medición** responden a la calidad de las fuentes: qué serie salarial, cómo tratar un hueco de doce años. Se justifican con crítica documental y conviene propagarlas. Las **de cálculo** son en gran medida convencionales: año base, ventana de suavizado, tipo de reescalamiento. Una conclusión que dependa de ellas es una mala noticia, porque no debería.

Este triaje evita dos errores opuestos. El primero es el índice único presentado como si no hubiera habido elecciones. El segundo es el multiverso indiscriminado, que mezcla especificaciones absurdas con razonables y concluye que nada puede saberse.

### Medición: normalizar y agregar

Sea $x_{it}$ el valor del componente $i$ en el año $t$. Las tres normalizaciones más usadas son la razón a una base, el reescalamiento mínimo-máximo (lleva la serie al intervalo de 0 a 1) y la tipificación (mide cuántas desviaciones estándar se aparta cada valor del promedio):

$$
z^{base}_{it}=\frac{x_{it}}{x_{i0}},\qquad z^{mm}_{it}=\frac{x_{it}-\min_s x_{is}}{\max_s x_{is}-\min_s x_{is}},\qquad z^{tip}_{it}=\frac{x_{it}-\bar{x}_i}{\sigma_i}.
$$

Cada una tiene una propiedad que conviene conocer antes de usarla. La razón a una base conserva la magnitud relativa de los cambios y hace depender todo del año elegido: si ese año fue excepcionalmente bueno, el deterioro posterior se exagera para siempre. El mínimo-máximo estira cada componente hasta ocupar todo el intervalo, de modo que una variable que osciló 3 % pesa tanto como otra que se triplicó, y su valor cero vuelve inutilizable un producto, porque anula el índice en el año del mínimo de cualquier componente. La tipificación produce valores negativos, incompatibles con la media geométrica, y depende de la varianza muestral.

Además, mínimo-máximo y tipificación calculados sobre toda la serie tienen **fuga temporal**. El valor asignado a 1600 depende del máximo alcanzado en 1645. Para describir retrospectivamente puede ser aceptable. Para sostener que el índice «anticipaba» la crisis es inadmisible, porque la escala misma fue fijada por la crisis. La versión correcta para afirmaciones predictivas usa ventanas expansivas: en cada año, mínimos, máximos y promedios se calculan solo con los datos hasta ese año.

Para agregar tres componentes positivos con pesos $w_i$ que suman uno, las opciones canónicas son

$$
I^{arit}=\sum_i w_i z_i,\qquad I^{geo}=\prod_i z_i^{w_i},\qquad I^{min}=\min_i z_i.
$$

La media aritmética permite que un deterioro fiscal enorme con élites unidas y población tranquila dé el mismo valor que un deterioro moderado en los tres frentes. La geométrica premia la coincidencia. El mínimo la exige. Nótese que el producto simple de tres factores es el cubo de la media geométrica con pesos iguales, de modo que ambos ordenan los años de manera idéntica y difieren en la escala: una duplicación visual dramática en el producto puede ser un aumento moderado en la media geométrica.

Los pesos merecen un comentario. «Pesos iguales» es una elección sustantiva que parece ausencia de elección. Y los pesos nominales no son la importancia efectiva: en una suma, un componente con mucha varianza domina el índice aunque su peso sea un tercio. Conviene reportar la correlación de cada componente normalizado con el índice final.

### Variantes: análisis de incertidumbre y de sensibilidad

El procedimiento básico tiene cinco pasos. Primero, fijar la **cantidad de interés**: no «la curva», sino una afirmación evaluable, como «el máximo del índice cae entre 1630 y 1650» o «el valor de 1640 supera al de 1597». Segundo, declarar el **conjunto de especificaciones** admisibles, con sus opciones por decisión. Tercero, **recorrerlo**, por enumeración completa si es pequeño o por muestreo aleatorio con semilla registrada si es grande, incluyendo pesos tomados al azar de entre todos los repartos posibles que suman uno (el conjunto que los matemáticos llaman símplex). Cuarto, **reportar la distribución** de la cantidad de interés y la fracción de especificaciones en que la afirmación se cumple. Quinto, **atribuir**: calcular cuánto cambia esa fracción al fijar cada decisión en cada una de sus opciones.

El quinto paso es el análisis de sensibilidad propiamente dicho. En su versión formal, los índices de Sobol descomponen la varianza de la salida en contribuciones de primer orden y de interacción; Saisana, Saltelli y Tarantola mostraron su aplicación a la evaluación de indicadores compuestos (Saisana et al., 2005). Para un curso introductorio basta la versión de primer orden con decisiones discretas: si $Y$ es la cantidad de interés y $D_k$ la decisión $k$,

$$
S_k=\frac{\operatorname{Var}\!\big(\mathbb{E}[Y\mid D_k]\big)}{\operatorname{Var}(Y)}.
$$

El numerador mide cuánto se mueve el promedio de $Y$ cuando cambia $D_k$. En palabras: es la fracción de la variación total que se explica solo por saber qué se eligió en esa decisión. Un $S_k$ cercano a uno dice que esa sola decisión gobierna la conclusión. Si todos los $S_k$ son pequeños y la varianza total es grande, la dependencia está en interacciones.

### Frontera: un índice robusto puede ser inválido

El análisis de sensibilidad responde a la pregunta «¿depende mi conclusión de mis elecciones?». No responde a «¿mide mi índice lo que digo que mide?». Las dos preguntas se confunden con facilidad.

Considérese un índice cuyos tres componentes tienen tendencia creciente por la sola razón de que la población creció y ninguno fue bien normalizado por tamaño. Será extraordinariamente robusto: con cualquier peso y cualquier agregación subirá. Será robustamente un indicador de tamaño demográfico. La prueba contra este problema es de **validez discriminante**, que pregunta si el índice distingue lo que dice medir de otra cosa más simple que se le parece: compararlo con un índice trivial construido solo con población o solo con el tiempo, y exigir que añada algo.

La segunda frontera es la **validez predictiva**. Un índice de tensión debe ordenar mejor que el azar, y mejor que alternativas simples, los periodos que terminan en crisis, con evaluación fuera de la muestra usada para diseñarlo. En los estudios de conflicto se ha mostrado que variables estadísticamente significativas pueden mejorar muy poco la predicción (Ward et al., 2010). Ese contraste se desarrolla en [C048](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md).

La tercera es el problema de la **ramificación dependiente de los datos**. Andrew Gelman y Eric Loken describieron cómo un investigador que ejecuta un solo análisis, de buena fe, puede haber elegido entre muchos posibles mirando los datos, sin advertirlo (Gelman y Loken, 2014). El multiverso mitiga este riesgo solo en parte, porque quien define el conjunto de especificaciones también conoce el desenlace. El remedio más fuerte es fijar el conjunto por escrito antes de calcular, o encargarlo a alguien ciego a las fechas de las crisis, por ejemplo entregándole series con los años desplazados.

## 🧮 Ejemplo trabajado

![Matriz de cuatro reglas de agregación por tres años ficticios: según la regla, el año de máxima tensión es 1597, 1640 o 1622.](../../assets/diagramas/clases/C047-ejemplo.svg)

Tenemos tres años **ficticios** de una sociedad sintética, con los tres componentes ya expresados en una escala común de 0 a 1, donde más es peor. Las cifras están elegidas para que el ordenamiento sea sensible. La cantidad de interés es: ¿cuál es el año de mayor tensión?

| Año (ficticio) | Popular $M$ | Élites $E$ | Fiscal $F$ |
|---|---|---|---|
| 1597 | 0,95 | 0,30 | 0,75 |
| 1622 | 0,55 | 0,85 | 0,30 |
| 1640 | 0,60 | 0,60 | 0,65 |

**Paso 1. Media aritmética con pesos iguales.**

$$
I^{arit}_{1597}=\frac{0{,}95+0{,}30+0{,}75}{3}\approx0{,}667,\quad I^{arit}_{1622}\approx0{,}567,\quad I^{arit}_{1640}\approx0{,}617.
$$

El máximo es 1597.

**Paso 2. Media geométrica con pesos iguales.**

$$
I^{geo}_{1597}=(0{,}95\times0{,}30\times0{,}75)^{1/3}=(0{,}21375)^{1/3}\approx0{,}598,
$$

$$
I^{geo}_{1622}=(0{,}14025)^{1/3}\approx0{,}520,\qquad I^{geo}_{1640}=(0{,}234)^{1/3}\approx0{,}616.
$$

El máximo es 1640. Con los mismos datos y los mismos pesos, cambiar la compensabilidad invirtió el orden entre los dos primeros años. 1597 tiene un componente bajo y la media geométrica lo castiga; 1640 es el año equilibrado.

**Paso 3. Mínimo.** Los valores son 0,30, 0,30 y 0,60. El máximo es 1640, ahora por un margen amplio, y 1597 empata con 1622. Cuanto menos compensatoria es la regla, más favorecido queda el año de deterioro simultáneo.

**Paso 4. Pesos.** Volvamos a la media aritmética y demos al componente de élites un peso de 0,45, con 0,275 para cada uno de los otros dos:

$$
I_{1597}=0{,}275(0{,}95+0{,}75)+0{,}45\times0{,}30\approx0{,}603,
$$

$$
I_{1622}=0{,}275(0{,}55+0{,}30)+0{,}45\times0{,}85\approx0{,}616,\qquad I_{1640}=0{,}275(0{,}60+0{,}65)+0{,}45\times0{,}60\approx0{,}614.
$$

El máximo pasa a ser 1622, por dos milésimas. Tenemos ya tres «años de máxima tensión» distintos con especificaciones que un autor podría defender en una nota al pie.

**Paso 5. Encontrar el punto de cambio.** En lugar de probar pesos sueltos, se puede preguntar a partir de qué peso $p$ del componente de élites, con el resto dividido por igual, 1640 supera a 1597 en la media aritmética. Los dos índices son

$$
I_{1597}(p)=0{,}85(1-p)+0{,}30p,\qquad I_{1640}(p)=0{,}625(1-p)+0{,}60p.
$$

Igualando: $0{,}85-0{,}55p=0{,}625-0{,}025p$, de donde $0{,}525p=0{,}225$ y $p\approx0{,}43$. **La afirmación «1640 fue peor que 1597» equivale, bajo agregación aritmética, a sostener que la competencia de élites merece al menos un 43 % del peso.** Esta reformulación es mucho más útil que la tabla de índices, porque traslada la discusión a una proposición que un historiador puede evaluar.

**Paso 6. Redactar.** «Con los datos sintéticos, la identificación del año de máxima tensión no es robusta: es 1597 con media aritmética equiponderada, 1640 con media geométrica o mínimo y 1622 con media aritmética y peso 0,45 en élites. Ningún año domina a otro en los tres componentes. La conclusión de que 1640 supera a 1597 requiere no compensabilidad o un peso de élites superior a 0,43». La penúltima frase es una comprobación que conviene hacer siempre primero: si un año fuera peor que otro en *todos* los componentes, ningún índice monótono podría invertirlos y no habría nada que discutir.

## 💻 Práctica en código

El programa construye el multiverso completo para los tres años ficticios: tres reglas de agregación combinadas con dos mil vectores de pesos tomados uniformemente del símplex. Reporta con qué frecuencia cada año resulta ser el máximo, desglosado por regla, y calcula el índice de sensibilidad de primer orden de la decisión «regla» para la afirmación «1640 es el máximo». La semilla es fija.

```python
import math, random

datos = {1597: (0.95, 0.30, 0.75), 1622: (0.55, 0.85, 0.30), 1640: (0.60, 0.60, 0.65)}

def agregar(z, w, regla):
    if regla == "aritmetica":
        return sum(a * b for a, b in zip(w, z))
    if regla == "geometrica":
        return math.exp(sum(a * math.log(b) for a, b in zip(w, z)))
    # minimo ponderado hacia la media geometrica: mezcla muy poco compensatoria
    g = math.exp(sum(a * math.log(b) for a, b in zip(w, z)))
    return 0.8 * min(z) + 0.2 * g

def pesos(rng):
    e = [rng.expovariate(1.0) for _ in range(3)]
    s = sum(e)
    return [x / s for x in e]

rng = random.Random(47)
reglas = ("aritmetica", "geometrica", "casi_minimo")
N = 2000
muestra = [pesos(rng) for _ in range(N)]
frac = {}
for r in reglas:
    cuenta = {a: 0 for a in datos}
    for w in muestra:
        ganador = max(datos, key=lambda a: agregar(datos[a], w, r))
        cuenta[ganador] += 1
    frac[r] = cuenta[1640] / N
    detalle = "  ".join(f"{a}: {100*c/N:5.1f} %" for a, c in cuenta.items())
    print(f"{r:12s} {detalle}")

p = sum(frac.values()) / len(reglas)
var_total = p * (1 - p)
var_regla = sum((f - p) ** 2 for f in frac.values()) / len(reglas)
print(f"\nP(1640 es el maximo), todo el multiverso: {100*p:5.1f} %")
print(f"Sensibilidad de primer orden a la regla: {var_regla/var_total:5.2f}")
```

Lee la tabla por filas. Bajo la regla aritmética, el título de año más tenso se reparte entre los tres años según los pesos sorteados. Bajo la geométrica, 1640 gana terreno. Bajo la regla casi mínima, domina. Las dos últimas líneas resumen: la probabilidad de la afirmación sobre todo el multiverso y la fracción de su varianza atribuible a la sola elección de la regla. El resto corresponde a los pesos y a su interacción con la regla.

Dos advertencias de interpretación. La probabilidad global depende de haber dado el mismo peso a las tres reglas y una distribución uniforme a los pesos, decisiones que también son discutibles; no es la probabilidad de que 1640 «fuera de verdad» el año más tenso. Y como la agregación es, en esta teoría, una decisión conceptual, el resultado más honesto es la tabla desagregada y no el promedio.

Como extensión, añade un cuarto año ficticio que sea peor que 1640 en los tres componentes y verifica que 1640 nunca vuelve a ser el máximo, con independencia de regla y pesos. Después introduce ruido de medición de desviación 0,05 en cada componente y compara su contribución con la de los pesos.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas que son resultados técnicos y no admiten mayor discusión. Las puntuaciones y los ordenamientos de un indicador compuesto pueden cambiar mucho según la normalización, los pesos y la regla de combinación: es un resultado matemático, ilustrado en numerosas aplicaciones y recogido en la guía metodológica estándar (OECD, 2008; Saisana et al., 2005). Y el análisis de incertidumbre y sensibilidad permite cuantificar esa dependencia y localizar sus fuentes, con fundamentos conocidos y software abundante (Saltelli et al., 2008).

Algo menos asentado, aunque bien respaldado, es que declarar el conjunto de especificaciones mejora la inferencia frente a informar solo una. La evidencia proviene sobre todo del estudio de la flexibilidad analítica en otras disciplinas (Simmons et al., 2011; Gelman y Loken, 2014). Trasladarlo a la historia cuantitativa parece directo, aunque se ha sistematizado menos.

Donde hay discusión de fondo es en la regla de combinación cuando esta expresa la teoría. Un defensor de la TED puede sostener, con razón, que promediar resultados de índices aditivos y multiplicativos es absurdo, porque el aditivo niega la hipótesis. Un crítico puede responder, también con razón, que si solo la forma multiplicativa produce el ascenso previo a la crisis, ese ascenso no es evidencia independiente a favor de la forma multiplicativa. La salida es evaluar ambas formas como hipótesis rivales contra casos que no se usaron para elegirlas. Se discute asimismo si conviene agregar. Ravallion (2012) da argumentos fuertes a favor de no hacerlo cuando ninguna teoría fija las tasas de sustitución; quien necesita comunicar un diagnóstico o evaluar un pronóstico tiene razones para agregar.

Conviene tener presente lo que no se sigue de todo esto. Un índice robusto no es por eso válido, un análisis de sensibilidad no corrige datos malos, y la fracción de especificaciones favorables a una conclusión no es la probabilidad de que la conclusión sea verdadera. Tampoco es una predicción la curva ascendente de un índice construido después de conocer la crisis. Esta última distinción, entre ajuste retrospectivo y anticipación, es la que separa la mayor parte de los gráficos persuasivos de la evidencia.

## 🌎 Desde Chile y América Latina

América Latina tiene experiencia directa con la política de los índices compuestos. El índice de desarrollo humano, los indicadores de gobernanza, las mediciones de pobreza multidimensional y los rankings de riesgo país han movido presupuestos, titulares y tasas de interés. Chile incorporó una medición de pobreza multidimensional a la encuesta CASEN en la década de 2010, con dimensiones, umbrales y pesos que fueron objeto de decisión explícita y de ampliaciones posteriores. Es un buen ejemplo de lo que esta clase recomienda en un punto: las reglas están publicadas, de modo que puede discutirse cuánto cambiaría la incidencia con otras.

Para un indicador estructural-demográfico chileno aparecen tres problemas específicos. El primero son los **quiebres de serie**: cambios de metodología en cuentas nacionales, censos irregulares, el censo fallido de 2012, territorios incorporados tras la guerra del Pacífico. Cada empalme es una decisión de medición que debe entrar en el multiverso. Javier Rodríguez Weber, al reconstruir la desigualdad chilena entre 1850 y 2009, tuvo que combinar fuentes muy heterogéneas en tablas sociales, y su trabajo es una buena escuela sobre cómo se documentan esos supuestos (Rodríguez Weber, 2017).

El segundo es la **elección del año base**. Normalizar por 1920, por 1970 o por 1990 significa tomar como normalidad, respectivamente, la antesala de la crisis salitrera, una economía en vísperas de un quiebre democrático o el final de una dictadura. Ninguna es neutral, y un índice en razón a la base heredará esa elección.

El tercero es **político**. Un índice de «tensión estructural» para un país latinoamericano actual, publicado con un solo número y sin banda de especificaciones, puede ser usado para alarmar a mercados, para justificar estados de excepción o para descalificar una movilización legítima. La obligación de mostrar la sensibilidad es aquí también una obligación ética, en la línea de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md). Una regla práctica razonable: ningún índice de riesgo político sobre un país vivo se publica sin su tasa de falsas alarmas histórica y sin la lista de decisiones que cambiarían su color.

## 🛠️ Taller y ejercicios

**Taller: ficha de índice y ataque propio.** Primero, diseña un indicador de estrés fiscal o de presión popular para un país latinoamericano entre 1900 y 1930 y redacta una ficha de una página con concepto, indicadores y fuentes, normalización, pesos, agregación, tratamiento de faltantes, cantidad de interés y conjunto de especificaciones alternativas, marcando cada decisión como conceptual, de medición o de cálculo. No calcules nada todavía. Después, ponte en el papel del crítico: deja pasar un rato, relee tu ficha como si fuera de otra persona y busca dos especificaciones admisibles según la propia ficha que, a tu juicio, producirían conclusiones opuestas, y señala cualquier punto donde exista fuga temporal. Responde por escrito aceptando, rebatiendo o restringiendo tu ficha. Si lo haces con otras personas, intercambien las fichas y que cada quien ataque la ajena.

**Ejercicio 1 (básico).** Dos años tienen componentes $(0{,}9;\,0{,}1)$ y $(0{,}5;\,0{,}5)$. Calcula su media aritmética y su media geométrica con pesos iguales e interpreta.

<details>
<summary>Solución</summary>

Aritmética: 0,50 en ambos; la regla los considera equivalentes. Geométrica: $\sqrt{0{,}09}=0{,}30$ para el primero y 0,50 para el segundo. La media geométrica considera más grave el deterioro equilibrado, porque no permite que un componente muy alto compense por completo a uno muy bajo.

</details>

**Ejercicio 2 (básico-intermedio).** Una serie vale 80, 100, 120 y 200 en 1600, 1610, 1620 y 1640. Calcula el valor mínimo-máximo de 1620 usando toda la serie y usando solo lo disponible en 1620. ¿Cuál sirve para evaluar una afirmación predictiva?

<details>
<summary>Solución</summary>

Con toda la serie: $(120-80)/(200-80)\approx0{,}33$. Con datos hasta 1620: $(120-80)/(120-80)=1$. Para una afirmación predictiva solo sirve la segunda, o alguna otra normalización que no use el futuro. La primera hace que 1620 parezca tranquilo porque se conoce el valor de 1640.

</details>

**Ejercicio 3 (intermedio).** En el ejemplo trabajado, calcula a partir de qué peso $p$ del componente de élites, con el resto dividido por igual, el año 1622 supera a 1640 bajo agregación aritmética.

<details>
<summary>Solución</summary>

$I_{1622}(p)=0{,}425(1-p)+0{,}85p$ e $I_{1640}(p)=0{,}625(1-p)+0{,}60p$. Igualando: $0{,}425+0{,}425p=0{,}625-0{,}025p$, de donde $0{,}45p=0{,}20$ y $p\approx0{,}444$. Junto con el umbral de 0,43 frente a 1597, se sigue que 1640 es el máximo aritmético solo en una franja muy estrecha, aproximadamente entre 0,43 y 0,44.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un multiverso de 1.000 especificaciones concluye que el índice alcanza su máximo en la década anterior a la crisis en el 97 % de ellas. Los tres componentes son población total, número absoluto de graduados y deuda nominal. ¿Qué concluyes y qué pides?

<details>
<summary>Solución</summary>

Que la robustez puede ser trivial: las tres variables tienden a crecer con el tamaño del país y con el tiempo, así que casi cualquier índice tendrá su máximo cerca del final de la ventana. Se pide normalizar por tamaño (graduados por joven, deuda sobre ingresos), comparar contra un índice placebo formado solo por el año calendario y extender la ventana varias décadas más allá de la crisis para comprobar que el índice es capaz de bajar.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, si el año $A$ tiene valores mayores o iguales que el año $B$ en todos los componentes, ninguna regla de agregación monótona no decreciente puede asignar a $B$ un índice estrictamente mayor, y explica qué uso práctico tiene el resultado.

<details>
<summary>Solución</summary>

Sea $f$ no decreciente en cada argumento y sea $z_i^A\ge z_i^B$ para todo $i$. Pasando de $z^B$ a $z^A$ un componente a la vez, cada paso aumenta o mantiene un argumento y por monotonía no reduce $f$; encadenando, $f(z^A)\ge f(z^B)$. El uso práctico: antes de discutir pesos se comprueba la dominancia. Los pares de años ordenados por dominancia admiten conclusiones robustas a toda la familia de índices monótonos con esa normalización, y la discusión sobre pesos y compensabilidad puede concentrarse en los pares no comparables.

</details>

## ⚠️ Errores frecuentes

**Presentar el índice preferido como único.** Si hubo alternativas razonables, el lector tiene derecho a saber qué habría visto con ellas.

**Normalizar con el futuro.** Mínimos, máximos y desviaciones calculados sobre toda la muestra invalidan cualquier lenguaje de anticipación.

**Suavizar con medias centradas y hablar de alerta.** Una media móvil centrada de once años usa cinco años posteriores a cada fecha. Puede adelantar visualmente el ascenso de una crisis que aún no había dejado rastro.

**Confundir pesos con importancia.** El componente con mayor varianza puede dominar un índice equiponderado. La importancia efectiva se calcula.

**Promediar sobre decisiones conceptuales.** Mezclar en un solo porcentaje índices que encarnan teorías incompatibles produce un número sin proposición detrás.

**Tratar la fracción del multiverso como probabilidad posterior.** El porcentaje depende de qué opciones se incluyeron y cuántas veces. Agregar tres variantes casi idénticas de una misma decisión la triplica sin aportar información.

## ✅ Autoevaluación y rúbrica

Antes de dar la clase por vista, comprueba si podrías convencer a alguien de que una curva bonita no prueba nada. Responde por escrito, sin mirar el texto:

1. ¿Por qué elegir entre suma y producto es, en la teoría estructural-demográfica, una decisión conceptual?
2. ¿Qué problema introduce un reescalamiento mínimo-máximo cuando después se multiplican los componentes?
3. Da una definición operacional de fuga temporal y un ejemplo que no sea la normalización.
4. ¿Qué dice y qué no dice un índice de sensibilidad de primer orden igual a 0,70?
5. ¿Cómo puede un índice ser muy robusto y carecer de validez?
6. Vuelve a la apuesta del caso de apertura. Describe el experimento de cálculo con el que comprobarías tu ordenamiento de las cinco decisiones.

El taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Completitud de la ficha | 25 % | Faltan pasos de la cadena | Reproducible por un tercero | Cada decisión con justificación y tipo |
| Cantidad de interés | 20 % | «Ver la curva» | Afirmación evaluable | Afirmación con condición de fracaso |
| Conjunto de especificaciones | 25 % | Solo cambia pesos | Varía medición y cálculo | Separa además lo conceptual |
| Ataque cruzado | 30 % | Crítica genérica | Dos especificaciones en conflicto | Localiza fuga temporal o dominancia trivial |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un índice es una receta: variables, escala, pesos y forma de combinar.
> - Con los mismos datos se pueden armar muchísimos índices defendibles.
> - Promediar permite que un valor alto tape uno bajo; otras reglas no lo permiten.
> - Si usas información posterior a una fecha, no puedes decir que anticipaste nada.
> - Hay que mostrar qué habría visto el lector con las otras opciones.
>
> **Si te quedas con una sola idea:** una curva convincente puede estar hablando de tus decisiones y no de la historia.
>
> 💡 **Tip:** No te asustes con la cantidad de técnicas. Todas responden la misma pregunta: ¿qué pasa si esto lo hubiera hecho de otra manera?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- OECD (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing. — Guía estándar. Leer primero la lista de pasos y después la parte sobre incertidumbre y sensibilidad.
- Saisana, M., Saltelli, A., Tarantola, S. (2005). *Uncertainty and sensitivity analysis techniques as tools for the quality assessment of composite indicators*. Journal of the Royal Statistical Society: Series A. — Aplicación completa del procedimiento. Leer preguntando qué decisión concentra la varianza en su ejemplo.
- Saltelli, A., Ratto, M., Andres, T., et al. (2008). *Global Sensitivity Analysis: The Primer*. Wiley. — Fundamentos de la descomposición de varianza. Empezar por el capítulo introductorio.
- Ravallion, M. (2012). *Mashup indices of development*. The World Bank Research Observer. — La crítica más útil a los índices sin teoría. Leer lo relativo a tasas de sustitución implícitas.
- Simmons, J. P., Nelson, L. D., Simonsohn, U. (2011). *False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant*. Psychological Science. — Demostración del costo de la flexibilidad no declarada. Leer las simulaciones.
- Steegen, S., Tuerlinckx, F., Gelman, A., et al. (2016). *Increasing transparency through a multiverse analysis*. Perspectives on Psychological Science. — Formulación del análisis de multiverso. Leer el ejemplo y trasladarlo a un índice histórico.
- Gelman, A., Loken, E. (2014). *The statistical crisis in science*. American Scientist. — Ramificación dependiente de los datos sin mala fe. Leer antes de definir un conjunto de especificaciones.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Origen del indicador de tensión política. Leer su construcción marcando cada decisión como conceptual, de medición o de cálculo.
- Turchin, P. (2016). *Ages of Discord: A Structural-Demographic Analysis of American History*. Beresta Books. — Aplicación extensa a otro país. Leer la construcción de los componentes con la misma plantilla.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Por qué hay que validar fuera de muestra. Leer la comparación entre significación y predicción.
- Rodríguez Weber, J. E. (2017). *Desarrollo y desigualdad en Chile (1850–2009): historia de su economía política*. Centro de Investigaciones Diego Barros Arana. — Construcción documentada de indicadores chilenos de larga duración. Leer la metodología de tablas sociales.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C046 · Estrés estatal](../B08-teoria-estructural-demografica/C046-estres-estatal.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C048 · Críticas y alternativas teóricas →](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
