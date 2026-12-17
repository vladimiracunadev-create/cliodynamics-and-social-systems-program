<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C080 · Autocorrelación espacial y el problema de Galton](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C026 · Estructura por edades →](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
<!-- /nav -->

# C025 · Demografía histórica

> **Bloque:** [B05 · Demografía y condiciones materiales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la contabilidad de la población es exacta y la existencia de una transición demográfica está fuera de duda, pero sus causas, su cronología fina y muchas de sus cifras históricas dependen de fuentes incompletas y de modelos en disputa.

![La población como un estanque: entran nacimientos e inmigrantes, salen muertes y emigrantes, y el censo solo mide el nivel.](../../assets/diagramas/clases/C025.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De por qué cambia la cantidad de gente que vive en un lugar. La cuenta es simple: nacen, mueren, llegan y se van. Lo difícil es qué puedes afirmar cuando tienes dos censos y los registros de lo que pasó entre medio están incompletos.
>
> **Piénsalo así.** Es como mirar tu saldo del banco en enero y en diciembre, sin la cartola. Sabes que tienes más plata, pero no si ganaste mucho, gastaste poco o te cayó un préstamo. Y si despejas lo que falta por resta, también le estás metiendo todos tus errores.
>
> **Al terminar vas a poder** usar la cuenta demográfica básica entre dos censos y distinguir lo que se observó de lo que se dedujo restando.
<!-- /intro -->

## 🏛️ Caso de apertura

Supón que estás escribiendo sobre la conflictividad obrera chilena de las primeras décadas del siglo XX y encuentras dos cifras. El censo de 1907 contó algo más de 3,2 millones de habitantes; el de 1920, alrededor de 3,7 millones. Ambas figuran, con ajustes y variantes según la compilación, en las series históricas disponibles (Díaz, Lüders y Wagner, 2016). Tu primer borrador dice: «Entre 1907 y 1920 la población chilena creció lentamente, lo que refleja la altísima mortalidad de la época».

La frase parece inocente. Examinémosla. Un aumento de aproximadamente medio millón de personas en trece años equivale a una tasa media anual de poco más de 1 %. Calificarla de lenta ya supone un punto de comparación que no se ha declarado: es lenta frente al crecimiento chileno de mediados del siglo XX, que superó el 2 % anual en varios periodos, y no es lenta frente al de muchas sociedades preindustriales, que durante siglos promediaron tasas cercanas a cero (Livi-Bacci, 2017).

Pero el problema mayor está en la segunda mitad de la frase. «Refleja la altísima mortalidad» atribuye el resultado a uno de los cuatro componentes de la ecuación. La mortalidad era, en efecto, muy alta: la mortalidad infantil se movía en valores del orden de 250 a 300 defunciones de menores de un año por cada mil nacidos vivos. La natalidad también era muy alta, en torno a 40 por mil habitantes o por encima. El crecimiento es la diferencia entre dos números grandes, y una diferencia pequeña puede producirse con natalidad moderada y mortalidad moderada, con ambas altísimas, o con un crecimiento natural vigoroso compensado por emigración. Dos censos, por sí solos, no distinguen entre esas historias.

Añadamos ahora las complicaciones. Entre ambos censos ocurrieron la expansión y los sobresaltos de la industria salitrera, con desplazamientos masivos hacia el norte y de regreso; la epidemia de gripe de 1918 y sus oleadas posteriores, que estudiaremos en [C028](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md); flujos de salida hacia la Argentina desde el sur, y un registro civil que funcionaba desde 1885 pero cuya cobertura era desigual entre ciudades y campos. Además, los dos censos no tienen por qué haber omitido a la misma proporción de personas. Si el de 1920 hubiese dejado fuera a una fracción mayor que el de 1907, parte de la «lentitud» sería un artefacto.

Antes de continuar, escribe en una hoja qué documentos pedirías para poder sostener la frase original. La lista razonable incluye nacimientos registrados por año, defunciones registradas por año, alguna estimación de la cobertura de ambos registros, evidencia sobre la cobertura de ambos censos y algún rastro independiente de la migración. El resto de la clase enseña qué hacer con esa lista cuando llega incompleta, que es como llega siempre.

## 🎯 Propósito

Volvamos a tu borrador: «creció lentamente, lo que refleja la altísima mortalidad». Esta clase trata de por qué esa frase no se puede sostener con lo que tienes en la mano, y de qué hacer en cambio. Con dos censos conoces cuánta gente había en dos fechas. Lo que pasó entre medio, cuántos nacieron, cuántos murieron, cuántos llegaron y cuántos se fueron, lo tienes a medias o no lo tienes, y la tentación es rellenar el hueco con la historia que más te gusta.

Para no rellenarlo a ciegas vas a usar una herramienta vieja y austera, la **ecuación compensadora**: la población final es la inicial más los nacimientos, menos las defunciones, más los que llegan, menos los que se van. No es una teoría, así que no puede ser falsa. Lo que sí puede ser falso es cada número que le pones dentro, sobre todo el que calculas por resta. Aprenderás a ver hacia dónde viaja el error cuando un término se obtiene así, y a escribir una conclusión que diga qué se contó, qué se corrigió y qué se dedujo.

Ese es también el primer paso del caso que acompaña todo el bloque, la transición demográfica chilena desde el siglo XIX, el paso de natalidad y mortalidad altas a ambas bajas. Aquí construyes el vocabulario y la contabilidad; las cinco clases siguientes le agregan edades, ciudades, enfermedad, trabajo y migración. Al terminar, cuando alguien escriba «la población creció porque cayó la mortalidad», sabrás qué tablas pedirle antes de creerle.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Cerrar** una ecuación compensadora de población para un intervalo intercensal, con unidades y fechas coherentes.
2. **Distinguir** entre stock, flujo, tasa bruta, tasa de crecimiento y medida de período o de cohorte.
3. **Calcular** la tasa media anual de crecimiento entre dos censos y el tiempo de duplicación implícito.
4. **Propagar** rangos de cobertura censal y registral hacia un saldo migratorio calculado por residuo, y decir cuándo su signo queda indeterminado.
5. **Reconstruir** el modelo clásico de transición demográfica y enunciar al menos tres objeciones empíricas a su versión causal simple.
6. **Evaluar** una fuente demográfica chilena por su universo, su fecha de referencia, su cobertura y sus cambios de definición.
7. **Redactar** una conclusión demográfica que separe lo contado, lo ajustado y lo inferido.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)) y valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)). Ayuda haber visto fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)) y paneles sociedad-tiempo ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)).

## 🧩 Conceptos clave

**Stock y flujo.** Piensa en una bañera: el agua que hay en ella en este momento es un stock, y el agua que entra por la llave durante una hora es un flujo. En demografía, la población censada el día de referencia es un stock (se mide en «personas»), y los nacimientos de 1910 son un flujo (se miden en «personas por año»). La regla práctica es que solo se suman flujos del mismo intervalo y del mismo territorio. Si a la población de fines de 1920 le restas las muertes del año calendario 1918 en un territorio que después cambió de límites, la cuenta es posible en la aritmética y no significa nada.

**Ecuación compensadora.** Es la cuenta que une dos fotos de una población con lo que ocurrió entre ellas:

$$
P_{t+n}=P_t+B_{t,t+n}-D_{t,t+n}+I_{t,t+n}-E_{t,t+n},
$$

donde $P$ es la población, $B$ los nacimientos, $D$ las defunciones, $I$ la inmigración y $E$ la emigración, todos del mismo territorio y del mismo intervalo de $n$ años. Es como el saldo de una cuenta corriente: abonos, cargos y saldo final. Su trampa es que *siempre cierra* si uno de los términos se calcula despejándolo. Un saldo migratorio obtenido por resta hará que la cuenta calce incluso con un censo falsificado, de modo que el cierre no prueba que los datos sean buenos.

**Tasa bruta.** Es un flujo anual dividido por la población que estaba expuesta a él, casi siempre multiplicado por mil. La tasa bruta de natalidad, por ejemplo, es los nacidos vivos del año divididos por la población a mitad de año. Sirve para comparar poblaciones de distinto tamaño, y engaña cuando comparas poblaciones de distinta edad: una ciudad joven tendrá una tasa bruta de mortalidad baja y una ciudad envejecida una alta aunque la salud sea idéntica, porque la tasa mezcla el riesgo de morir a cada edad con cuánta gente hay en cada edad.

**Período y cohorte.** Hay dos maneras de resumir la fecundidad o la mortalidad. La medida de período toma un año calendario y junta a personas de generaciones distintas: la tasa global de fecundidad de 1960 suma lo que mujeres de todas las edades tuvieron ese año. La medida de cohorte sigue a un grupo que comparte un origen, normalmente el año de nacimiento: la descendencia final de las mujeres nacidas en 1930 cuenta los hijos que ellas tuvieron en toda su vida. Si la fecundidad de período cae de golpe, no concluyas de inmediato que las mujeres decidieron tener menos hijos; pueden estar teniéndolos más tarde, y entonces la cohorte terminará con más de lo que el año sugería.

**Cobertura.** Es qué fracción de los eventos o de las personas reales aparece de verdad en la fuente. Si se registraron 58.000 nacimientos y la cobertura era del 80 %, los nacimientos verdaderos fueron cerca de $58\,000/0{,}80$, o sea 72.500. Se confunde con el error aleatorio, pero no lo es: la omisión no se reparte pareja. Falta más en los recién nacidos que mueren a los pocos días, en la población que se mueve, en las zonas aisladas y en los grupos con razones para evitar al Estado, de modo que aplicar la cobertura nacional a una provincia rural remota es una apuesta.

**Transición demográfica.** Es el paso, a lo largo de la historia, de una sociedad con natalidad y mortalidad altas a otra con ambas bajas. Como la mortalidad suele caer antes, hay un período intermedio en que nacen muchos más de los que mueren y la población crece rápido. Se reconoce en series de tasas, idealmente corregidas, que muestran un descenso sostenido de las dos. No toda caída cuenta: la natalidad baja durante una guerra o una depresión y luego se recupera, y en una serie corta eso se parece al comienzo de la transición sin serlo.

## 📖 Desarrollo

### Origen intelectual: contar para gobernar, contar para explicar

La demografía nació pegada a las necesidades del poder. Los padrones contaban tributarios, soldados o fieles, y esa función de origen decide quién aparece en ellos. Un padrón fiscal subestima a quienes pueden esconderse del cobro; uno militar sobrerrepresenta a hombres adultos aptos o, por el contrario, los pierde cuando huyen de la leva; un registro parroquial anota bautismos y entierros, que no son lo mismo que nacimientos y muertes. La crítica de fuentes de [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) es, en este terreno, la primera operación demográfica.

La demografía histórica como disciplina se consolidó después de la Segunda Guerra Mundial, con dos técnicas que explotaron los registros parroquiales europeos. La primera fue la reconstitución de familias, que enlaza bautismos, matrimonios y entierros de una misma pareja para medir edad al casarse, intervalos entre partos y mortalidad infantil. La segunda fue el trabajo con series agregadas de muchas parroquias, cuya realización más influyente es la historia de la población inglesa de Wrigley y Schofield (Wrigley y Schofield, 1981). A partir de recuentos de bautismos y entierros, corregidos por no conformismo religioso y por fallas de registro, y mediante un procedimiento de proyección hacia atrás desde censos posteriores, reconstruyeron más de tres siglos de población, natalidad, mortalidad y nupcialidad.

Lo que hace ejemplar a ese trabajo, incluso para quien discute sus resultados, es que expone la cadena completa de correcciones. El lector puede ver qué se contó, qué se infló, con qué factor y bajo qué supuesto sobre la migración. Esa es la norma que adoptaremos: una cifra demográfica histórica sin su cadena de ajustes es una cifra a medias.

### La transición demográfica: descripción fuerte, teoría débil

En 1929 Warren Thompson clasificó a los países según la relación entre su natalidad y su mortalidad, y describió grupos que hoy reconoceríamos como etapas de un mismo proceso (Thompson, 1929). En las décadas siguientes esa tipología se convirtió en una teoría: la urbanización, la industrialización, la educación y la higiene reducirían primero la mortalidad y después, con retardo, la fecundidad, a medida que las familias ajustaran su comportamiento a un mundo donde los hijos sobreviven y cuesta más criarlos.

Como descripción de largo plazo, el esquema ha resistido notablemente bien. Prácticamente todas las poblaciones nacionales han experimentado o están experimentando ambos descensos, y la magnitud del cambio es enorme: Ronald Lee ofrece una síntesis de tres siglos que conecta la caída de la mortalidad, la de la fecundidad y el envejecimiento posterior (Lee, 2003), y Jean-Claude Chesnais una comparación extensa de trayectorias nacionales (Chesnais, 1992).

Como teoría causal, su estado es más modesto. El Proyecto de Princeton sobre la fecundidad europea, resumido por Coale y Watkins, encontró que la caída de la fecundidad marital comenzó en provincias con niveles muy distintos de urbanización, ingreso y mortalidad infantil, y que la lengua, la región y la cercanía cultural predecían el calendario de manera difícil de conciliar con un modelo de puro ajuste económico (Coale y Watkins, 1986). Francia inició su descenso antes que una Inglaterra más industrializada. Dudley Kirk, haciendo balance de medio siglo de debate, concluye que la teoría conserva valor como marco general mientras que ninguna variable aislada ha funcionado como umbral universal (Kirk, 1996).

Conviene separar, entonces, tres afirmaciones que suelen viajar juntas. La primera: *ocurrió* un doble descenso. Es robusta. La segunda: la mortalidad *tendió a caer antes* que la fecundidad. Es cierta en muchos casos, con excepciones y con problemas de medición justo en el tramo inicial. La tercera: la caída de la mortalidad *causó* la de la fecundidad, por un mecanismo identificable y general. Es materia de debate. Quien cita «la transición demográfica» como explicación está usando la primera afirmación, que es sólida, para darle autoridad a la tercera, que no lo es.

### Mecanismo: la contabilidad como disciplina

La ecuación compensadora tiene una virtud que las teorías no tienen: obliga a que las historias sumen. Si alguien afirma que un valle perdió la mitad de sus habitantes en veinte años por emigración, la ecuación pregunta cuántas personas en edad de partir había, adónde llegaron y si los registros de destino muestran a esa gente. Si alguien atribuye un salto de población a una política sanitaria, la ecuación pregunta si el número de muertes evitadas alcanza para producir el salto.

Antes de seguir, mira el recorrido que hace un dato desde que ocurre hasta que aparece en una tabla publicada. El diagrama siguiente lo muestra y señala los puntos donde entra error: el registro deja pasar algunos eventos, el censo olvida a algunas personas, y lo que queda como «migración» es solo lo que sobra al final.

```mermaid
flowchart TD
    A["Nacimientos, muertes y traslados ocurridos"] --> B["Eventos registrados"]
    A --> C["Personas presentes el día del censo"]
    C --> D["Personas censadas"]
    B --> E["Corrección por cobertura del registro"]
    D --> F["Corrección por cobertura del censo"]
    E --> G["Crecimiento natural estimado"]
    F --> H["Cambio entre censos estimado"]
    G --> I{"Saldo migratorio por residuo"}
    H --> I
    I --> J["Saldo aparente que absorbe todos los errores"]
    K["Fuente migratoria independiente"] --> L["Contraste del residuo"]
    J --> L
    L --> M["Conclusión con rango y supuestos"]
```

El nodo que merece atención es `J`, el saldo aparente. Cuando la migración se calcula por diferencia, recibe la suma de los errores de todos los demás términos. Si se omitió el 15 % de los nacimientos, el crecimiento natural parece menor y la emigración parece menor o la inmigración mayor. Si el segundo censo omitió más personas que el primero, aparece una emigración que nunca existió. Un residuo es, por construcción, el lugar donde va a vivir la ignorancia.

La regla práctica se deduce sola. Si $M$ es el saldo migratorio y $N=B-D$ el crecimiento natural,

$$
\widehat{M}=(P_{t+n}-P_t)-\widehat{N},
$$

de modo que cualquier error en $\widehat{N}$ se traslada a $\widehat{M}$ con signo contrario y con el mismo tamaño absoluto. Como $N$ es a su vez la diferencia entre dos flujos grandes, un error relativo modesto en cada flujo produce un error absoluto que puede superar al propio saldo migratorio. El ejemplo trabajado mostrará un caso en que esto basta para cambiar el signo.

### Medición: tasas de crecimiento y medidas que resisten

Si un censo da 120.000 personas y otro, trece años después, 135.000, ¿cuánto creció la población «por año»? Para comparar intervalos de distinta longitud se usa la tasa media anual de crecimiento exponencial, que supone que la población crece cada año un mismo porcentaje sobre la del año anterior (el $\ln$ es el logaritmo natural, que deshace la exponencial que vimos en [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)):

$$
r=\frac{1}{n}\ln\left(\frac{P_{t+n}}{P_t}\right).
$$

De ella se deduce el tiempo de duplicación, $\ln 2 / r$, es decir, cuántos años tardaría la población en duplicarse si siguiera creciendo a ese ritmo. Dos advertencias. La primera es que $r$ es un resumen entre extremos y es ciega a lo que ocurrió en medio: una población que creció con fuerza diez años y cayó en una epidemia los tres últimos puede tener la misma $r$ que otra de crecimiento parejo. La segunda es que $r$ es muy sensible a la comparabilidad de los dos extremos. En un intervalo de diez años, una diferencia de tres puntos porcentuales en la cobertura de ambos censos altera la tasa anual en unas tres décimas de punto, lo que puede ser la tercera parte del crecimiento medido.

Para la mortalidad, la medida que más conviene conocer es la esperanza de vida al nacer. Se obtiene de una tabla de vida, que parte de 100.000 recién nacidos imaginarios y les aplica la mortalidad observada a cada edad, y por eso no depende de cuántos jóvenes o viejos tenga la población que se observó. Para la fecundidad, la tasa global de fecundidad, que suma tasas específicas por edad. El manual de Preston, Heuveline y Guillot desarrolla ambas con sus supuestos y es la referencia técnica de este bloque (Preston, Heuveline y Guillot, 2001). La trampa compartida es leer una medida de período como biografía: una esperanza de vida de 30 años en una población histórica no significa que la gente envejeciera a los 30, sino que la mortalidad de los primeros años de vida arrastra el promedio hacia abajo. Quien sobrevivía a la infancia podía esperar vivir varias décadas más.

### Variantes: cuando no hay censos ni registros

Antes del siglo XIX, y en muchas regiones mucho después, la ecuación compensadora no puede llenarse con datos directos. Hay entonces una escala de sustitutos. En un peldaño están los padrones y visitas, que dan stocks parciales de grupos definidos fiscal o eclesiásticamente. Más abajo, los registros parroquiales dan flujos de eventos religiosos sin un stock confiable. Más abajo aún, los indicadores arqueológicos (superficie ocupada, número de sitios, densidad de fechas radiocarbónicas) dan índices de actividad humana cuya relación con el número de personas es ella misma un supuesto, asunto que ocupa [C074](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md).

Cada peldaño cambia lo que puede afirmarse. Con dos padrones tributarios se puede hablar del cambio en la población tributaria registrada, que puede moverse porque murió gente, porque huyó, porque cambió de categoría o porque cambió el visitador. Con bautismos se puede hablar de la tendencia de los bautismos. Con fechas radiocarbónicas se puede hablar de la forma de una curva de evidencia datable. La regla es nombrar el objeto medido antes de nombrar el objeto de interés, y escribir en una frase separada el supuesto que permite pasar de uno a otro.

Los modelos cliodinámicos que veremos en [B08](../B08-teoria-estructural-demografica/README.md) y [B09](../B09-dinamica-de-sistemas-y-simulacion/README.md) usan con frecuencia la población como variable de estado. Para ellos esta distinción es decisiva, porque un modelo calibrado contra una curva de población que fue reconstruida suponiendo ciclos malthusianos encontrará ciclos malthusianos. La procedencia de la serie forma parte del modelo.

### Frontera: enlace de registros, grandes microdatos y sus sesgos

La disponibilidad de censos digitalizados a nivel individual y de algoritmos de enlace ha cambiado lo que es posible: seguir a la misma persona de un censo a otro, reconstruir trayectorias familiares, estimar movilidad y mortalidad diferencial a escalas que la reconstitución manual de familias nunca alcanzó. Es una ampliación real. Trae, sin embargo, un problema de selección propio. Se enlaza con mayor facilidad a quien tiene un nombre poco común, sabe su edad, no cambió de apellido y no se movió mucho. Las mujeres que cambian de apellido al casarse, los trabajadores itinerantes y quienes hablan una lengua que el enumerador transcribía a su manera quedan subrepresentados.

La frontera metodológica consiste en tratar la probabilidad de enlace como parte del análisis: estimar a quiénes es más difícil enlazar y darles más peso en el resultado, de modo que los fáciles de seguir no representen por sí solos a toda la población. La frontera sustantiva consiste en combinar la contabilidad demográfica con mecanismos económicos, sanitarios y culturales sin permitir que la elegancia del mecanismo sustituya a la comprobación de que los números suman. Para el caso chileno, existe evidencia local detallada que permite hacer ambas cosas a escala pequeña. El estudio de Robert McCaa sobre el valle de Petorca entre 1840 y 1976 reconstruye nupcialidad, migración, mortalidad y fecundidad en un mismo territorio, y muestra una población que respondió al deterioro de sus condiciones primero postergando el matrimonio y emigrando, y que adoptó la limitación extendida de los nacimientos mucho después, cuando la mortalidad infantil ya había caído considerablemente (McCaa, 1983). Es un buen antídoto contra la tentación de narrar la transición como una sola curva nacional.

## 🧮 Ejemplo trabajado

![Tres estimaciones del saldo migratorio de Río Sintético: un punto en −3.000, un intervalo que cruza el cero y un intervalo enteramente negativo.](../../assets/diagramas/clases/C025-ejemplo.svg)

Trabajaremos con una provincia **ficticia**, Río Sintético, censada en 1907 y en 1920. Todas las cifras que siguen están inventadas para la clase.

| Dato (ficticio) | Valor |
|---|---|
| Población censada en 1907 | 120.000 |
| Población censada en 1920 | 135.000 |
| Nacimientos inscritos en los 13 años | 58.000 |
| Defunciones inscritas en los 13 años | 40.000 |
| Cobertura plausible de nacimientos | entre 80 % y 95 % |
| Cobertura plausible de defunciones | entre 75 % y 95 % |

**Paso 1. Describir el cambio entre stocks.** La provincia ganó 15.000 personas censadas. La tasa media anual es

$$
r=\frac{1}{13}\ln\left(\frac{135\,000}{120\,000}\right)=\frac{0{,}1178}{13}\approx 0{,}0091,
$$

es decir, alrededor de 0,91 % anual, con un tiempo de duplicación de unos 77 años. Hasta aquí solo hemos usado los dos censos, y por ahora los suponemos igualmente completos.

**Paso 2. La lectura ingenua.** Si se toman los registros tal como están, el crecimiento natural es $58\,000-40\,000=18\,000$ y el saldo migratorio por residuo es

$$
\widehat{M}=15\,000-18\,000=-3\,000.
$$

El titular sería: Río Sintético fue una provincia de emigración moderada, que perdió unas tres mil personas.

**Paso 3. Acotar los flujos.** Dividimos cada registro por los extremos de su cobertura plausible. Los nacimientos verdaderos están entre $58\,000/0{,}95\approx 61\,053$ y $58\,000/0{,}80=72\,500$. Las defunciones verdaderas están entre $40\,000/0{,}95\approx 42\,105$ y $40\,000/0{,}75\approx 53\,333$.

**Paso 4. Acotar el crecimiento natural.** El mínimo combina los menos nacimientos con las más defunciones, y el máximo hace lo contrario:

$$
N_{\min}=61\,053-53\,333=7\,720,\qquad N_{\max}=72\,500-42\,105=30\,395.
$$

El crecimiento natural podría ser menos de la mitad del que sugieren los registros crudos o casi 70 % mayor. Obsérvese que coberturas que no parecen catastróficas generan un rango cuyo ancho, unas 22.700 personas, supera con holgura todo el cambio intercensal.

**Paso 5. Acotar el saldo migratorio.** Restando del cambio intercensal:

$$
M\in[15\,000-30\,395;\;15\,000-7\,720]=[-15\,395;\;+7\,280].
$$

El intervalo contiene el cero. Con esta información, Río Sintético pudo perder más de quince mil personas por emigración o ganar más de siete mil por inmigración. **El signo del saldo migratorio no está identificado.**

**Paso 6. Preguntar qué dato compraría una conclusión.** Supón que un cotejo entre libros parroquiales y registro civil permite establecer que la cobertura de defunciones fue de al menos 90 %. Las defunciones quedan entre 42.105 y $40\,000/0{,}90\approx 44\,444$, el crecimiento natural mínimo sube a $61\,053-44\,444=16\,609$ y el saldo máximo baja a $15\,000-16\,609=-1\,609$. El intervalo pasa a ser $[-15\,395;\,-1\,609]$: ahora es enteramente negativo. Una sola investigación de archivo, dirigida al término correcto, convierte una pregunta abierta en la afirmación de que hubo emigración neta, aunque su tamaño siga siendo muy incierto.

**Paso 7. Redactar.** «Entre 1907 y 1920 la población censada de Río Sintético creció alrededor de 0,9 % anual. Con coberturas registrales de 80–95 % en nacimientos y 75–95 % en defunciones, no puede determinarse si la provincia tuvo emigración o inmigración neta. Si la cobertura de defunciones fue de al menos 90 %, hubo emigración neta, de entre unas 1.600 y unas 15.400 personas. El cálculo supone igual cobertura en ambos censos y límites provinciales constantes».

## 💻 Práctica en código

El programa generaliza el ejemplo en dos direcciones. Primero reproduce las cotas anteriores. Después agrega el supuesto que el ejemplo dejó quieto: la cobertura de cada censo, que ahora puede variar entre 93 % y 98 % de manera independiente. Todos los datos son ficticios.

```python
from math import log

P0, P1, ANIOS = 120_000, 135_000, 13
NAC, DEF = 58_000, 40_000

def saldo(c_nac, c_def, c_censo0, c_censo1):
    natural = NAC / c_nac - DEF / c_def
    cambio = P1 / c_censo1 - P0 / c_censo0
    return cambio - natural

def cotas(nac, defu, censo0, censo1):
    valores = [saldo(a, b, c, d)
               for a in nac for b in defu for c in censo0 for d in censo1]
    return min(valores), max(valores)

def muestra(etiqueta, lo, hi):
    signo = "indeterminado" if lo < 0 < hi else ("emigracion" if hi < 0 else "inmigracion")
    print(f"{etiqueta:38s} [{lo:9.0f}, {hi:8.0f}]  ancho {hi-lo:7.0f}  {signo}")

r = log(P1 / P0) / ANIOS
print(f"crecimiento anual: {100*r:.2f} %   duplicacion: {log(2)/r:.0f} anios")
exacto = [1.0]
muestra("registros crudos", *cotas([1], [1], exacto, exacto))
muestra("coberturas registrales", *cotas([.80, .95], [.75, .95], exacto, exacto))
muestra("defunciones al menos 90 %", *cotas([.80, .95], [.90, .95], exacto, exacto))
muestra("idem + censos entre 93 y 98 %", *cotas([.80, .95], [.90, .95], [.93, .98], [.93, .98]))
muestra("idem + misma cobertura censal", *cotas([.80, .95], [.90, .95], [.95], [.95]))
```

La función `cotas` solo evalúa los extremos de cada rango. Eso es legítimo aquí porque el saldo es monótono en cada cobertura por separado, de modo que el mínimo y el máximo se alcanzan en esquinas; si introdujeras una relación no monótona tendrías que recorrer el interior.

Lee la salida de arriba abajo. La primera fila de cotas tiene ancho cero: es la falsa precisión de quien cree en los registros. La segunda reproduce el intervalo sin signo del ejemplo. La tercera reproduce el intervalo negativo tras el trabajo de archivo. La cuarta es la lección nueva: admitir que cada censo pudo omitir entre 2 % y 7 % de la población, con independencia uno del otro, vuelve a ensanchar el intervalo hasta que el signo se pierde. La quinta muestra por qué el supuesto de *igual* cobertura es tan poderoso: cuando ambos censos omiten la misma proporción, el error se cancela en buena parte del cambio. Un lector atento de cualquier estimación por residuo debe buscar la frase donde los autores hicieron ese supuesto.

Como extensión, convierte las cotas en una simulación: extrae cada cobertura de una distribución uniforme en su rango con `random.Random(25)`, calcula la fracción de extracciones con saldo negativo y discute por qué esa fracción no debe leerse como «probabilidad de que haya habido emigración» a menos que estés dispuesto a defender la uniformidad.

## ⚖️ Qué sostiene la evidencia y qué no

De lo que estamos más seguros es de que las poblaciones que hoy tienen mortalidad y fecundidad bajas pasaron antes por un descenso de ambas desde niveles históricamente altos, y de que Chile es una de ellas. La mortalidad infantil chilena pasó de valores del orden de un cuarto de los nacidos vivos o más, a comienzos del siglo XX, a menos de diez por mil en el siglo XXI, y la tasa global de fecundidad cayó desde unos cinco hijos por mujer hacia 1960 hasta cifras muy por debajo del nivel de reemplazo. Ningún ajuste razonable por cobertura cambia el sentido de esos movimientos, porque son demasiado grandes. Con la misma firmeza se sostiene la contabilidad: una narración histórica cuyos números violen la ecuación compensadora contiene un error, aunque todavía no sepamos cuál.

Un escalón más abajo está la secuencia en que la mortalidad cae primero. Se observa en muchas poblaciones, pero el tramo inicial de las dos series es el peor medido, y una mejora del registro puede hacer subir en el papel la natalidad o la mortalidad justo cuando la transición empieza. Algo parecido pasa con las reconstrucciones agregadas como la inglesa: sus grandes tendencias se usan ampliamente, mientras que los factores de corrección y la técnica de proyección hacia atrás han recibido críticas técnicas.

Donde la discusión sigue abierta es en por qué cayó la fecundidad. Una posición sostiene que las familias respondieron a que más hijos sobrevivían y a que criarlos costaba más y rendía menos, y que la cultura solo movió el calendario. Otra sostiene que limitar los nacimientos dentro del matrimonio fue en buena medida una innovación que se difundió por redes de lengua y cultura, y que las condiciones materiales la permitían mucho antes de que ocurriera. Ambas tienen hechos a favor, y los diseños capaces de separarlas exigen una variación que casi nunca se presenta limpia.

Lo que esta evidencia no autoriza, conviene decirlo sin rodeos: que exista un umbral universal de ingreso, urbanización o mortalidad que dispare la transición; que el crecimiento acelerado de la población cause por sí mismo inestabilidad política; que se pueda inferir el nivel de migración a partir de dos censos sin saber qué cobertura tuvieron; o que una cifra de población colonial o anterior, publicada con todos sus dígitos, tenga la precisión que esos dígitos sugieren.

Como criterio para todo el bloque, gradúa tu confianza según la distancia entre la frase y la fuente. «El censo contó tantas personas» está cerca. «La población era de tantas personas» está a un ajuste de distancia. «La provincia expulsó trabajadores por la crisis» está a un ajuste, un residuo y una teoría causal de distancia, y debe escribirse con esa conciencia.

## 🌎 Desde Chile y América Latina

Chile dispone de una secuencia censal larga para los estándares regionales, con levantamientos nacionales desde la primera mitad del siglo XIX y una serie más regular desde el censo de 1854, además de registro civil desde 1885 y anuarios estadísticos. Eso lo convierte en un buen laboratorio, con tres advertencias propias.

La primera es territorial. El Chile de 1875 y el de 1895 no ocupan el mismo espacio: entre ambos están la incorporación de Tarapacá y Antofagasta tras la Guerra del Pacífico y la ocupación militar de la Araucanía. Calcular una tasa de crecimiento nacional entre esos censos sin separar la población incorporada por anexión confunde conquista con demografía. Para cualquier serie provincial hay que reconstruir además las divisiones administrativas, que cambiaron muchas veces; las herramientas son las de [C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md).

La segunda es el universo. La población indígena fue contada de manera parcial, estimada o registrada con criterios que cambiaron entre censos. En América Latina entera la pregunta por quién es indígena en un censo mezcla lengua, autoidentificación, residencia y decisiones estatales, de modo que un «derrumbe» o una «recuperación» estadística pueden ser en parte reclasificación. Las preguntas sobre quién decide esas categorías y quién controla los datos resultantes se tratan en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

La tercera es la omisión diferencial de la primera infancia. En poblaciones con mortalidad infantil muy alta, un niño que nace y muere a los pocos días puede no ser inscrito ni como nacimiento ni como defunción. Ese doble olvido apenas altera el crecimiento natural, porque se cancela en la resta, pero deprime a la vez la natalidad y la mortalidad infantil medidas. Cuando la cobertura mejora, ambas pueden subir en el papel mientras las condiciones reales mejoran.

Para el trabajo regional, la recomendación es doble: usar compilaciones con documentación de fuentes, como la de Díaz, Lüders y Wagner para series nacionales chilenas, y contrastarlas siempre que se pueda con un estudio local de archivo. Las dos escalas se corrigen mutuamente.

## 🛠️ Taller y ejercicios

**Taller: la ficha demográfica.** Elige una provincia o región chilena y dos censos. Construye una ficha de dos páginas con: población censada en ambas fechas y fecha de referencia de cada censo; cambios de límites entre ambas; tasa media anual de crecimiento; flujos registrados de nacimientos y defunciones, si existen para esa unidad; rangos de cobertura, cada uno con su justificación o rotulado explícitamente como supuesto; cotas para el saldo migratorio; y un párrafo final con tres frases separadas, encabezadas «contado», «ajustado» e «inferido». Cuando la termines, relee tu ficha como si la hubiera escrito otra persona y busca el supuesto que más movería la conclusión. Si lo haces con otras personas, intercambien las fichas y que cada una busque ese supuesto en la ajena. Esta ficha crecerá durante el bloque y será la base del producto final.

**Ejercicio 1 (básico).** Una población ficticia tiene 100.000 habitantes al inicio de un año. Durante el año hay 2.000 nacimientos, 1.000 defunciones, 600 inmigrantes y 400 emigrantes. Calcula la población final. Repite con 1.200 emigrantes y calcula en ambos casos la tasa bruta de natalidad usando la población media.

<details>
<summary>Solución</summary>

Primer caso: $100\,000+2\,000-1\,000+600-400=101\,200$. La población media es aproximadamente 100.600 y la tasa bruta de natalidad, $2\,000/100\,600\times 1\,000\approx 19{,}9$ por mil.

Segundo caso: $100\,000+2\,000-1\,000+600-1\,200=100\,400$. La población media es 100.200 y la tasa, alrededor de 20,0 por mil. Los nacimientos no cambiaron: la tasa se movió levemente porque cambió el denominador.

</details>

**Ejercicio 2 (básico-intermedio).** Dos censos ficticios separados por 10 años cuentan 200.000 y 242.000 personas. Calcula la tasa media anual exponencial. Después supón que el primer censo tuvo una cobertura de 92 % y el segundo de 97 %, y recalcula. Interpreta.

<details>
<summary>Solución</summary>

Sin ajustar: $r=\ln(1{,}21)/10\approx 0{,}0191$, es decir, 1,91 % anual. Ajustando: las poblaciones estimadas son $200\,000/0{,}92\approx 217\,391$ y $242\,000/0{,}97\approx 249\,485$, y $r=\ln(249\,485/217\,391)/10\approx 0{,}0138$, o 1,38 % anual. Más de una cuarta parte del crecimiento aparente era mejora de cobertura. Un autor que explicara la aceleración demográfica de esa década estaría explicando, en parte, a los enumeradores.

</details>

**Ejercicio 3 (intermedio).** En Río Sintético, supón que el archivo establece en cambio que la cobertura de *nacimientos* fue de al menos 90 %, manteniendo la de defunciones entre 75 % y 95 %. ¿Se determina el signo del saldo migratorio? Compara con el paso 6 del ejemplo.

<details>
<summary>Solución</summary>

Los nacimientos quedan entre 61.053 y $58\,000/0{,}90\approx 64\,444$. El crecimiento natural va de $61\,053-53\,333=7\,720$ a $64\,444-42\,105=22\,339$, y el saldo migratorio de $15\,000-22\,339=-7\,339$ a $15\,000-7\,720=7\,280$. El intervalo sigue conteniendo el cero. Para determinar un saldo negativo hace falta elevar la *cota inferior* del crecimiento natural, y esa cota depende del máximo de defunciones. Por eso mejorar la información sobre defunciones decidía el signo y mejorar la de nacimientos, en esta dirección, no. No toda investigación adicional vale lo mismo.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un autor escribe: «La tasa bruta de mortalidad de la provincia subió de 14 a 17 por mil entre dos fechas; por tanto, empeoraron las condiciones sanitarias». Enumera tres procesos que producirían ese aumento sin ningún empeoramiento del riesgo de morir a cada edad, e indica qué dato distinguiría cada uno.

<details>
<summary>Solución</summary>

Primero, envejecimiento de la población, por caída de la fecundidad o por emigración de adultos jóvenes: se distingue con la estructura por edades y tasas específicas por edad. Segundo, mejora de la cobertura del registro de defunciones: se distingue con cotejos contra fuentes independientes o con un cambio documentado en la administración del registro. Tercero, subestimación del denominador en la segunda fecha, por un censo menos completo o por una extrapolación errónea entre censos: se distingue revisando la cobertura censal. Un cuarto posible es la inauguración de un hospital regional que atrae enfermos de otras provincias, si las defunciones se anotan por lugar de ocurrencia y no de residencia.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, si dos censos tienen la misma cobertura $c$, la tasa media anual $r$ calculada con poblaciones censadas es idéntica a la calculada con poblaciones verdaderas, pero el cambio absoluto no lo es. Deduce qué implica esto para un saldo migratorio obtenido por residuo.

<details>
<summary>Solución</summary>

Con poblaciones verdaderas $P_t/c$ y $P_{t+n}/c$,

$$
\frac{1}{n}\ln\left(\frac{P_{t+n}/c}{P_t/c}\right)=\frac{1}{n}\ln\left(\frac{P_{t+n}}{P_t}\right),
$$

porque $c$ se cancela. El cambio absoluto verdadero, en cambio, es $(P_{t+n}-P_t)/c$, mayor que el censado cuando $c<1$. Como el residuo usa el cambio absoluto, incluso una omisión idéntica en ambos censos lo sesga en $(P_{t+n}-P_t)(1/c-1)$. Con los datos de Río Sintético y $c=0{,}95$, el sesgo es de unas 789 personas: pequeño frente a otros errores, pero no nulo. La cancelación es completa para tasas y parcial para diferencias.

</details>

## ⚠️ Errores frecuentes

**Presentar un residuo como una observación.** Un saldo migratorio obtenido por diferencia no es evidencia de migración hasta que se contrasta con una fuente independiente. Escribir «emigraron 3.000 personas» cuando lo que se hizo fue restar es atribuir a la realidad lo que pertenece a la aritmética.

**Sumar eventos y stocks de universos distintos.** Bautismos católicos, defunciones por lugar de ocurrencia y población residente de hecho no describen al mismo conjunto de personas. Antes de meterlos en una ecuación hay que verificar territorio, definición de residencia y cobertura.

**Explicar el resultado con uno solo de los cuatro términos.** «Creció poco porque moría mucha gente» olvida que el crecimiento depende también de cuántos nacen y de cuántos llegan o se van; es la frase de tu borrador. Para atribuir el resultado a un componente tienes que haber mirado los otros tres.

**Leer la esperanza de vida como edad típica de muerte.** Con mortalidad infantil alta, la distribución de edades al morir tiene dos concentraciones y el promedio cae en una zona donde moría relativamente poca gente.

**Usar la transición demográfica como causa.** La expresión nombra un patrón. Decir que algo ocurrió «por la transición» es decir que ocurrió por un cambio conjunto de natalidad y mortalidad cuyo propio origen queda sin explicar.

**Hablar de la población como si fuera un fluido.** Términos como presión, excedente o desborde son metáforas útiles en un modelo y peligrosas en una conclusión. Detrás de cada unidad del stock hay una persona con razones, y detrás de varias políticas coercitivas del siglo XX hubo diagnósticos de «sobrepoblación» que trataron a personas concretas como el problema. Las preguntas de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md) valen aquí.

## ✅ Autoevaluación y rúbrica

Imagina que una compañera te muestra su borrador con la frase «la población creció lentamente por la altísima mortalidad». Prueba qué tanto lo has entendido contestando con tus palabras:

1. ¿Por qué la ecuación compensadora no puede ser falsa, y qué se sigue de eso cuando uno de sus términos se obtiene despejándola?
2. ¿En qué dirección se sesga un saldo migratorio por residuo si el segundo censo es menos completo que el primero?
3. Da un ejemplo de afirmación verdadera sobre la transición demográfica y otro de afirmación causal sobre ella que siga en debate.
4. ¿Qué diferencia hay entre la fecundidad de período de un año dado y la descendencia final de una cohorte?
5. ¿Por qué una tasa de crecimiento nacional chilena entre 1875 y 1885 exige información territorial?
6. Te entregan una serie de población colonial con cifras exactas por década. ¿Cuáles son tus tres primeras preguntas?

La ficha demográfica del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Fuentes y universo | 25 % | Cifras sin origen | Fuente, fecha de referencia y territorio declarados | Documenta cambios de definición y de límites |
| Contabilidad | 25 % | Mezcla stocks y flujos | Ecuación cerrada con unidades | Separa términos observados de términos por residuo |
| Incertidumbre | 25 % | Un solo número | Rangos de cobertura propagados | Identifica qué dato decidiría el signo |
| Interpretación | 15 % | Causalidad sin apoyo | Frases proporcionadas a la evidencia | Presenta una explicación rival |
| Reproducibilidad | 10 % | Cálculos opacos | Cálculos verificables a mano | Incluye el código y sus supuestos |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La población final es la inicial más nacimientos, menos muertes, más llegadas, menos partidas.
> - Una cosa es la cantidad de gente en una fecha y otra lo que ocurre durante un período.
> - Solo se pueden sumar cifras del mismo territorio e intervalo.
> - La migración calculada por resta carga con todos los errores de las otras cifras.
> - La esperanza de vida no es la edad a la que muere la persona típica.
>
> **Si te quedas con una sola idea:** una cifra obtenida restando no es algo que alguien haya visto ocurrir.
>
> 💡 **Tip:** Haz el ejemplo de la ecuación con lápiz antes de seguir leyendo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Wrigley, E. A., Schofield, R. S. (1981). *The Population History of England, 1541–1871: A Reconstruction*. Edward Arnold. — La reconstrucción agregada de referencia. Leer primero los capítulos sobre corrección de los registros, con la pregunta de cuánto del resultado está en los datos y cuánto en los factores de ajuste.
- Thompson, W. S. (1929). *Population*. American Journal of Sociology. — Una de las formulaciones tempranas de lo que después se llamó transición demográfica. Leer su clasificación de países y preguntar qué es descripción y qué es predicción.
- Kirk, D. (1996). *Demographic transition theory*. Population Studies. — Balance de medio siglo de teoría y críticas. Leer como mapa del debate antes de entrar en trabajos particulares.
- Lee, R. (2003). *The demographic transition: Three centuries of fundamental change*. Journal of Economic Perspectives. — Síntesis accesible del proceso completo, incluido el envejecimiento. Leer primero las secciones sobre secuencia y preguntar qué se supone sobre causalidad.
- Chesnais, J.-C. (1992). *The Demographic Transition: Stages, Patterns, and Economic Implications*. Oxford University Press. — Comparación extensa de trayectorias nacionales. Útil para situar el calendario latinoamericano frente al europeo.
- Coale, A. J., Watkins, S. C. (eds.) (1986). *The Decline of Fertility in Europe*. Princeton University Press. — Resultados del Proyecto de Princeton. Leer los capítulos de síntesis con la pregunta de qué predice el calendario del descenso.
- Preston, S. H., Heuveline, P., Guillot, M. (2001). *Demography: Measuring and Modeling Population Processes*. Blackwell. — Manual técnico del bloque. Empezar por tasas y ecuación de balance, y seguir con tablas de vida.
- Livi-Bacci, M. (2017). *A Concise History of World Population*. Wiley-Blackwell. — Panorama de larga duración. Leer primero el capítulo inicial para fijar órdenes de magnitud de las tasas preindustriales.
- McCaa, R. (1983). *Marriage and Fertility in Chile: Demographic Turning Points in the Petorca Valley, 1840–1976*. Westview Press. — Historia demográfica local chilena. Leer preguntando en qué orden aparecen postergación del matrimonio, emigración, caída de la mortalidad y limitación de los nacimientos.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones Universidad Católica de Chile. — Compilación de series históricas chilenas. Leer las notas de fuentes de las series de población antes de usar cualquier cifra.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C080 · Autocorrelación espacial y el problema de Galton](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C026 · Estructura por edades →](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
