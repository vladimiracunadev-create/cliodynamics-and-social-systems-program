<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C025 · Demografía histórica](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C027 · Urbanización y movilidad →](../B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
<!-- /nav -->

# C026 · Estructura por edades

> **Bloque:** [B05 · Demografía y condiciones materiales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la aritmética de cohortes e inercia poblacional está establecida, pero la tesis de que un abultamiento juvenil eleva por sí mismo el riesgo de violencia política depende de la medida, del diseño y de condiciones intermedias en disputa.

![Tres pirámides de población esquemáticas de Chile: 1920, 1970 y años 2020.](../../assets/diagramas/clases/C026.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De por qué no basta saber cuántos habitantes tiene un país: importa qué edades tienen. Y también de lo resbalosa que es una frase como «había muchos jóvenes», que puede significar por lo menos cuatro cosas distintas.
>
> **Piénsalo así.** Piensa en dos almuerzos familiares de doce personas. En uno hay siete niños chicos; en el otro, siete abuelos. Son el mismo número de puestos en la mesa, pero cambia el menú, quién cocina, quién cuida a quién y de qué se conversa.
>
> **Al terminar vas a poder** elegir la medida de edades que corresponde a una pregunta y distinguir entre un grupo de edad y una generación.
<!-- /intro -->

## 🏛️ Caso de apertura

Imagina tres fotografías de Chile tomadas con medio siglo de separación aproximada. En la de 1920, la pirámide de población tiene la forma que le da nombre: una base ancha de niños, escalones que se estrechan con rapidez por la mortalidad y una punta delgada de personas mayores. En la de 1970, la base sigue siendo muy ancha, incluso más: la mortalidad infantil ha caído, sobreviven muchos más niños y la fecundidad apenas está comenzando su descenso fuerte. [Alrededor de cuatro de cada diez chilenos tienen menos de quince años](https://en.wikipedia.org/wiki/Demographics_of_Chile). En la de comienzos de la década de 2020, la figura se parece más a una columna con la base contraída: los menores de quince años rondan la quinta parte o menos, y los mayores de sesenta y cinco se acercan a una séptima parte de la población.

Ahora lee tres frases que podrían aparecer en tres libros de historia. La primera: «La movilización estudiantil y campesina de los años sesenta y setenta fue la expresión política de una sociedad extraordinariamente joven». La segunda: «El crecimiento económico de fines del siglo XX se benefició de un bono demográfico». La tercera: «Las protestas de 2011 y de 2019 fueron protagonizadas por jóvenes».

Las tres invocan la edad, y las tres hacen cosas diferentes con ella. La primera propone que la *composición* de la población contribuyó a causar un nivel de movilización. La segunda propone que la *proporción en edad de trabajar* amplió una posibilidad económica cuyo aprovechamiento dependió de otras condiciones. La tercera describe *quiénes participaron*, y puede ser verdadera sin que la estructura por edades tenga ningún papel explicativo: en 2019 la proporción de jóvenes en Chile era considerablemente menor que en 1970. Si la abundancia de jóvenes fuese una condición necesaria de la protesta masiva, la tercera frase sería una dificultad seria para la primera.

Antes de seguir, intenta escribir para cada frase qué comparación la pondría a prueba. Para la primera necesitarías otras décadas u otros países con estructuras similares y niveles distintos de movilización. Para la segunda, una descomposición del crecimiento que separe cuánto se debe a que hubo más trabajadores por habitante. Para la tercera, datos de participación por edad comparados con la composición de la población adulta. Esta clase entrega las medidas para hacer esas comparaciones y los motivos para desconfiar de los atajos.

## 🎯 Propósito

Las tres frases del caso comparten una palabra, «jóvenes», y esconden una sola pregunta: ¿qué estás midiendo exactamente cuando hablas de edad? Una sociedad de mil personas con cuatrocientos niños y otra con doscientos veinte tienen el mismo tamaño y son mundos distintos. En la primera las escuelas se desbordan y cada año llega al empleo una generación mayor que la anterior; en la segunda la discusión fiscal gira en torno a las pensiones. El número total de habitantes no dice nada de esto. La estructura por edades, sí.

El problema práctico es que «hay muchos jóvenes» admite al menos cuatro lecturas: que son una fracción alta de la población total, que son una fracción alta de los adultos, que su número absoluto crece deprisa, o que una cohorte concreta es mayor que las vecinas. Las cuatro cifras pueden moverse en direcciones opuestas en la misma década, y cada una se conecta con un mecanismo distinto: carga de cuidado, competencia política, demanda de empleo, congestión en escuelas y oficinas. Elegir mal la medida es la forma más fácil de que un dato verdadero respalde una frase falsa.

En esta clase aprenderás a elegir la medida que corresponde a una hipótesis histórica, a calcularla y a decir qué se puede concluir de ella. El caso del bloque, la transición chilena, te da el escenario: la mortalidad cayó antes que la fecundidad, la población rejuveneció primero y se envejeció después, y en el intervalo se abrió una ventana con muchas personas en edad de trabajar. Al terminar podrás dibujar esa secuencia, detectar un censo con edades mal declaradas y evaluar con sobriedad la frase «el conflicto se explica por el abultamiento juvenil».

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Leer** una pirámide de población e inferir de su forma hipótesis sobre fecundidad, mortalidad y migración pasadas, distinguiendo las que la figura no permite decidir.
2. **Calcular** razones de dependencia, proporción juvenil con dos denominadores y tasa de crecimiento de una cohorte.
3. **Explicar** la inercia demográfica con una proyección por cohortes.
4. **Detectar** atracción por dígitos en edades declaradas mediante el índice de Whipple y discutir qué mide.
5. **Separar** efectos de edad, período y cohorte, y enunciar su problema de identificación.
6. **Evaluar** la hipótesis del abultamiento juvenil en su versión fuerte, con sus mecanismos, su evidencia y sus rivales.
7. **Escribir** una conclusión sobre edades y conflicto que declare denominador, horizonte y condiciones intermedias.

**Prerrequisitos:** demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)), magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)) y correlación y covarianza ([C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)). Conviene haber visto panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)) para seguir la discusión de diseños.

## 🧩 Conceptos clave

**Cohorte.** Es un grupo de personas que vivió el mismo acontecimiento de origen en el mismo período, casi siempre haber nacido en esos años: quienes nacieron en Chile entre 1950 y 1954 son una cohorte. Importa porque cada cohorte llega a las instituciones a una edad distinta cuando ocurren los grandes sucesos; Norman Ryder sostuvo por eso que el relevo de cohortes es un motor del cambio social (Ryder, 1965). No la confundas con un grupo de edad: «los de 20 a 24 años» es una casilla de la tabla, y en 1970 y en 1980 la ocupan personas completamente distintas.

**Razón de dependencia demográfica.** Es una forma de preguntar cuántas personas hay en edades en que se suele depender de otros por cada cien en edades en que se suele trabajar. Se calcula sumando los menores de 15 y los de 65 o más, dividiendo por los de 15 a 64 y multiplicando por cien, y se puede partir en una parte juvenil y otra de vejez. Fíjate en el «se suele»: la razón solo mira edades, no empleo. Un niño de diez años que trabajaba en el siglo XIX y una mujer de setenta que seguía cuidando y cultivando cuentan como dependientes, así que no es el número de personas mantenidas por cada trabajador.

**Abultamiento juvenil.** Se dice que hay abultamiento cuando los jóvenes adultos pesan mucho en la población de referencia. Para que la expresión signifique algo tienes que decir qué edades cuentan (por ejemplo, 15 a 24), contra qué denominador (la población total o los mayores de 15) y a partir de cuándo es «mucho». Si no, es fácil confundirlo con que el *número* de jóvenes suba, lo que ocurre en cualquier población que crece, aunque su proporción no se mueva.

**Inercia demográfica.** Es la tendencia de una población a seguir creciendo después de que la fecundidad bajó al nivel de reemplazo, simplemente porque las generaciones que están entrando a la edad de tener hijos son numerosas. Es como un tren que sigue avanzando después de cortar la tracción. Nathan Keyfitz la analizó con detalle (Keyfitz, 1971) y se puede medir comparando la población hacia la que se converge, si la fecundidad de reemplazo rigiera desde hoy y sin migración, con la población de partida. Sirve para no culpar a una política de planificación familiar por un crecimiento que ya estaba inscrito en la pirámide.

**Bono o dividendo demográfico.** Es la oportunidad de que el producto por habitante crezca más mientras la población en edad de trabajar crece más rápido que la población total, de modo que hay más manos por cada boca. Aritméticamente es el aporte del cambio en la proporción de personas de 15 a 64 años al cambio del producto per cápita, suponiendo constantes el empleo y la productividad por trabajador. Que la razón de dependencia haya caído no significa que el país «cobró» el bono: la caída abre la posibilidad, y que se cumpla depende de que esas personas encuentren trabajo productivo.

**Atracción por dígitos.** Ocurre cuando las edades declaradas se amontonan en ciertos números, sobre todo los terminados en 0 y en 5, porque la gente redondea cuando no sabe su edad con exactitud. El índice de Whipple la detecta: cuenta quiénes declaran edades terminadas en 0 o 5 entre los 23 y los 62 años y las compara con la quinta parte del total de esas edades, por cien. Un valor de 100 indica que no hay preferencia y uno de 500 que todos declararon un múltiplo de cinco. Ojo con confundirla con una cohorte grande: un pico a los 40 años que es real se desplaza diez años en el censo siguiente, y uno producido por redondeo se queda en el 40.

## 📖 Desarrollo

### Origen intelectual: de la tabla de vida a la política de las generaciones

La idea de que la composición por edades tiene consecuencias propias llegó a la demografía por dos caminos. El primero es matemático. La teoría de poblaciones estables mostró que una población cerrada sometida durante suficiente tiempo a tasas de fecundidad y mortalidad constantes converge a una estructura por edades que depende de esas tasas y olvida la estructura inicial. De ese resultado salieron las tablas modelo, como las de Coale y Demeny, que permiten a los historiadores inferir niveles de mortalidad o de fecundidad a partir de información fragmentaria suponiendo una familia de patrones (Coale y Demeny, 1966). Es un recurso poderoso, y circular si se olvida: la población reconstruida tendrá la forma que el modelo le presta, igual que un traje a medida tiene la forma del maniquí.

El segundo camino es sociológico e histórico. Si las personas se forman políticamente en la juventud y si los puestos, las tierras y los matrimonios se reparten por turnos generacionales, entonces el tamaño relativo de una cohorte importa para lo que esa cohorte puede conseguir. Jack Goldstone incorporó esta intuición a su teoría estructural-demográfica de las revoluciones modernas tempranas: el crecimiento de la población elevaba la proporción de jóvenes, deprimía salarios reales, llenaba las ciudades y multiplicaba a los aspirantes a posiciones de élite, de manera que la juventud era uno de los canales por los cuales la demografía llegaba a la crisis estatal (Goldstone, 1991). El desarrollo completo de esa teoría ocupa [B08](../B08-teoria-estructural-demografica/README.md).

Es importante notar la arquitectura del argumento de Goldstone, porque sus versiones populares la pierden. La proporción de jóvenes no actúa sola: forma parte de una conjunción con crisis fiscal y división de las élites. Extraer un solo término de una hipótesis conjuntiva y contrastarlo aisladamente es una manera común de confirmar o refutar algo que nadie dijo.

### Mecanismo: cómo se construye y se desplaza un abultamiento

Un abultamiento juvenil es un fenómeno con retardo. Supón que la mortalidad infantil cae con fuerza mientras la fecundidad se mantiene. De inmediato aumenta la proporción de niños. Quince o veinte años después, esos supervivientes engrosan los grupos de jóvenes adultos. Si entretanto la fecundidad ha comenzado a bajar, la proporción de jóvenes entre los *adultos* puede alcanzar su máximo y después caer, mientras la razón de dependencia total disminuye. El diagrama ordena la secuencia y muestra en qué puntos se engancha cada hipótesis. Léelo de arriba abajo, como una cadena de causas: cada rombo es una pregunta cuya respuesta decide por qué rama sigue la historia.

```mermaid
flowchart TD
    A["Cae la mortalidad infantil"] --> B["Se ensancha la base de la pirámide"]
    B --> C["Sube la dependencia juvenil"]
    B --> D["Quince a veinte años después crecen las cohortes de jóvenes"]
    D --> E["Sube la demanda de educación y empleo"]
    E --> F{"Capacidad de absorción"}
    F -->|"Alta"| G["Bono demográfico"]
    F -->|"Baja"| H["Congestión de cohorte y agravios"]
    H --> I{"Oportunidad política y organización"}
    I -->|"Presentes"| J["Mayor riesgo de movilización"]
    I -->|"Ausentes"| K["Emigración, informalidad o postergación"]
    L["Cae la fecundidad"] --> M["Se contrae la base"]
    M --> N["Envejecimiento posterior"]
```

Fíjate en cuántas bifurcaciones separan `A` de `J`. La hipótesis que va del abultamiento a la violencia atraviesa al menos dos condiciones: una sobre la capacidad de la economía y del sistema educativo para absorber a la cohorte, y otra sobre la oportunidad política. Un diseño que correlacione `D` con `J` omitiendo `F` e `I` estima un promedio sobre contextos donde el mecanismo está encendido y apagado.

### Medición: denominadores, cohortes y edades mal declaradas

Retomemos las cuatro lecturas de «hay muchos jóvenes». El primer problema de medición es el denominador. Henrik Urdal, en uno de los estudios comparativos más citados sobre el tema, mide el abultamiento como la proporción de personas de 15 a 24 años *respecto de la población de 15 años o más*, argumentando que lo relevante es el peso de los jóvenes dentro de la población adulta (Urdal, 2006). La decisión tiene consecuencias. Con la población total como denominador, un país de fecundidad muy alta puede mostrar una proporción juvenil modesta, porque el denominador está lleno de niños. El ejemplo trabajado muestra dos poblaciones con idéntica proporción de jóvenes sobre el total y proporciones claramente distintas sobre los adultos.

El segundo problema es la edad misma. En gran parte del pasado, muchas personas no conocían su edad con exactitud o no tenían razones para declararla con precisión. Las pirámides de censos históricos muestran dientes de sierra en 30, 40, 50 y 60 años. Esa imperfección se ha convertido en fuente: A'Hearn, Baten y Crayen argumentan que la intensidad de la atracción por dígitos es un indicador útil de competencias numéricas básicas y la relacionan con otras medidas de capital humano en series de larga duración (A'Hearn, Baten y Crayen, 2009). Para el demógrafo, en cambio, es primero un error que puede pasar personas de un grupo de edad a otro. Si quienes tienen 27 o 28 años tienden a declarar 25 o 30, los grupos 15–24 y 25–34 cambian de tamaño sin que haya cambiado nada real.

El tercer problema es la omisión diferencial por edad y sexo. Los hombres jóvenes, que son exactamente el grupo de interés para la hipótesis del conflicto, pueden estar subenumerados porque se mueven, porque evitan la conscripción o porque no tienen domicilio estable. Y pueden estar sobrerrepresentados localmente en campamentos mineros, puertos o guarniciones. Una provincia salitrera con muchos hombres jóvenes tiene un abultamiento producido por migración laboral, cuyo significado causal es el inverso: llegaron *porque* había empleo.

### La hipótesis del abultamiento juvenil y sus rivales

En su versión fuerte, la hipótesis dice lo siguiente. Los jóvenes adultos tienen costos de oportunidad bajos para participar en acciones de riesgo, menos ataduras familiares y laborales y mayor disponibilidad para la movilización. Cuando son muchos en relación con los puestos disponibles, se acumulan agravios; cuando son muchos en términos absolutos, a cualquier organización le resulta más barato reclutar. Urdal encuentra, en un panel de países de la segunda mitad del siglo XX, una asociación positiva entre su medida de abultamiento y el inicio de conflictos armados internos, así como con otras formas de violencia política (Urdal, 2006). El argumento une agravio y oportunidad, dos familias de explicación que [C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md) estudia para las guerras civiles.

Las objeciones serias son cuatro. Primera, **confusión**: los países con poblaciones muy jóvenes tienden a ser pobres, con mortalidad alta hasta hace poco y con Estados débiles, y cada uno de esos rasgos se asocia por sí mismo con conflicto. Los controles ayudan y no resuelven, porque la medición de capacidad estatal es mala precisamente donde más importa.

Segunda, **causalidad inversa y causas comunes**: un conflicto prolongado puede sostener una fecundidad alta, matar o expulsar a adultos mayores y alterar la estructura que después se usa como predictor.

Tercera, **dependencia de condiciones intermedias**. Hannes Weber reexamina la hipótesis con datos de un conjunto amplio de países para 1996–2015 y reporta que mercados laborales dinámicos pueden atenuar el riesgo, mientras que la combinación de cohortes juveniles crecientes con expansión educativa puede asociarse con más violencia política incluso sin desempleo juvenil alto (Weber, 2019). Si eso es correcto, la pregunta interesante deja de ser si los jóvenes importan y pasa a ser bajo qué configuración.

Cuarta, **la base de comparación**. La inmensa mayoría de los años-país con poblaciones muy jóvenes no registra guerra civil. Un factor puede elevar el riesgo relativo y seguir siendo un pésimo predictor individual. Quien escribe historia de un caso que sí estalló tiene siempre a mano una juventud numerosa; quien escribe sobre los casos que no estallaron rara vez la menciona.

La explicación rival más fuerte, por su parte, sostiene que la variable operativa es institucional: la capacidad de incorporar políticamente a generaciones nuevas. Bajo esa lectura, dos sociedades con la misma pirámide divergen según tengan partidos, sindicatos, elecciones creíbles o ejércitos que absorban o repriman, y la proporción de jóvenes es casi un acompañante. Ambas lecturas predicen conflicto en sociedades jóvenes con instituciones cerradas, de modo que esos casos no sirven para decidir. Sirven los cruzados: sociedades envejecidas con instituciones que se cierran y sociedades jóvenes con instituciones que incorporan.

### Frontera: edad, período, cohorte y la medida de la vejez

Dos debates muestran dónde se trabaja hoy. El primero es el problema de identificación edad-período-cohorte. Si una generación vota distinto, ¿es porque es joven (edad), porque vive en esta década (período) o porque se formó en otra (cohorte)? Como el año de nacimiento es igual al año del censo menos la edad (cohorte igual a período menos edad), los tres efectos lineales no pueden separarse sin un supuesto adicional. Es como querer repartir una cuenta entre tres personas sabiendo solo que cada una pagó lo que las otras dos no. Ningún tamaño de muestra lo arregla: es una dependencia exacta entre variables. Quien afirme que «la generación que creció bajo la dictadura es más» tal o cual cosa debe decir qué restricción impuso para poder afirmarlo.

El segundo debate es qué cuenta como viejo. La razón de dependencia de vejez usa un umbral fijo de 65 años, pero tener 65 en una población donde a esa edad quedan diez años de vida no equivale a tenerlos donde quedan veinte. Sanderson y Scherbov propusieron medir el envejecimiento con la esperanza de vida restante y mostraron que, según esa métrica, una población puede envejecer en edad cronológica y al mismo tiempo aumentar sus años promedio por vivir (Sanderson y Scherbov, 2005). Para la historia comparada la lección es general: un umbral constante puede medir cosas distintas en siglos distintos.

Finalmente, la literatura sobre el dividendo demográfico ha conectado estructura por edades y crecimiento económico. Bloom y Williamson atribuyen una parte sustancial del crecimiento del este de Asia entre 1965 y 1990 al aumento de la población en edad de trabajar respecto de la dependiente (Bloom y Williamson, 1998), y el informe de Bloom, Canning y Sevilla subraya que el dividendo es condicional a educación, salud, apertura y funcionamiento del mercado laboral (Bloom, Canning y Sevilla, 2003). La comparación con América Latina, donde la ventana demográfica fue similar en varios países y el crecimiento considerablemente menor en algunos periodos, es uno de los argumentos a favor de esa condicionalidad.

## 🧮 Ejemplo trabajado

![Barras de composición por edades de Aurora y Boreal: 20 % de jóvenes sobre el total en ambas, 33 % y 26 % sobre los adultos.](../../assets/diagramas/clases/C026-ejemplo.svg)

Compararemos dos poblaciones **ficticias** de mil habitantes cada una. Aurora está al comienzo de su transición; Boreal lleva tres décadas de descenso de la fecundidad. Todas las cifras son inventadas.

| Grupo de edad (ficticio) | Aurora | Boreal |
|---|---|---|
| 0–14 | 400 | 220 |
| 15–24 | 200 | 200 |
| 25–64 | 360 | 510 |
| 65 o más | 40 | 70 |
| **Total** | **1.000** | **1.000** |

**Paso 1. La proporción juvenil sobre la población total.** En ambas,

$$
\frac{P_{15\text{–}24}}{P}=\frac{200}{1\,000}=20\,\%.
$$

Con esta medida, Aurora y Boreal tienen el mismo abultamiento. Un análisis que la use las tratará como casos equivalentes.

**Paso 2. La proporción juvenil sobre los adultos.** El denominador es ahora la población de 15 años o más: 600 en Aurora y 780 en Boreal.

$$
J_A=\frac{200}{600}\approx 33{,}3\,\%,\qquad J_B=\frac{200}{780}\approx 25{,}6\,\%.
$$

La diferencia es de casi ocho puntos porcentuales. Si la hipótesis trata de competencia política entre adultos, Aurora está considerablemente más «abultada». Ninguna de las dos cifras es la correcta en abstracto: responden preguntas distintas, y por eso la elección debe seguir al mecanismo.

**Paso 3. Las razones de dependencia.** La población de 15 a 64 años es 560 en Aurora y 710 en Boreal.

$$
RD_A=\frac{400+40}{560}\times 100\approx 78{,}6,\qquad RD_B=\frac{220+70}{710}\times 100\approx 40{,}8.
$$

Aurora tiene casi el doble de personas en edades dependientes por cada cien en edades activas. Descompuesta, su dependencia juvenil es de 71,4 y la de vejez de 7,1; en Boreal, 31,0 y 9,9.

**Paso 4. El bono, en su versión aritmética.** Supón, como modelo didáctico, que en ambas sociedades trabaja el 70 % de las personas de 15 a 64 años y que cada trabajador produce lo mismo, 100 unidades. El producto por habitante es

$$
y=100\times 0{,}70\times\frac{P_{15\text{–}64}}{P},
$$

lo que da 39,2 en Aurora y 49,7 en Boreal. Con idéntica productividad e idéntica tasa de empleo, Boreal produce alrededor de 27 % más por habitante solo por su composición.

**Paso 5. Qué borra una tasa de empleo menor.** ¿Qué tasa de empleo en Boreal anularía esa ventaja por completo? Igualamos:

$$
100\times e_B\times 0{,}710=39{,}2\;\Rightarrow\; e_B\approx 0{,}552.
$$

Si en Boreal trabajara el 55 % en vez del 70 %, su producto por habitante sería el de Aurora. Esta es la forma cuantitativa de la frase «el bono es condicional»: unos quince puntos de empleo lo consumen entero. La medición de esa tasa, con sus propios problemas de denominador, es materia de [C029](../B05-demografia-y-condiciones-materiales/C029-trabajo-capital-humano-y-empleo.md).

**Paso 6. La inferencia sobre conflicto.** Supón que en Aurora hubo un levantamiento y en Boreal no. ¿Confirma la hipótesis? Con dos casos que difieren en la proporción juvenil adulta, en la dependencia, en el ingreso por habitante y presumiblemente en muchas otras cosas, la comparación es compatible con la hipótesis y con al menos tres rivales: pobreza, carga fiscal de la dependencia e instituciones. **Dos pirámides no identifican un efecto.**

**Paso 7. Redactar.** «Aurora y Boreal tienen la misma proporción de personas de 15 a 24 años sobre la población total (20 %), pero proporciones de 33 % y 26 % sobre la población adulta. La razón de dependencia es 79 en Aurora y 41 en Boreal. La diferencia de composición es suficiente para generar una brecha de 27 % en producto por habitante a productividad y empleo iguales, brecha que desaparecería con una tasa de empleo de 55 % en Boreal. Estos datos no permiten atribuir diferencias de conflictividad a la estructura por edades».

## 💻 Práctica en código

El programa hace dos cosas sobre datos **sintéticos**. Primero muestra la inercia demográfica: toma una población joven, organizada en grupos quinquenales, le impone de golpe una fecundidad de reemplazo y sin mortalidad antes de los 80 años, y la proyecta. Segundo, calcula el índice de Whipple en dos censos simulados, uno con edades exactas y otro en que una fracción de las personas redondea su edad al múltiplo de cinco más cercano.

```python
import random

# 1) Inercia: 16 grupos quinquenales (0-79), supervivencia completa hasta los 79.
pob = [1000 * 0.88 ** g for g in range(16)]
inicial = sum(pob)
print(f"periodo  poblacion  indice  %15-24 sobre adultos")
for t in range(17):
    total = sum(pob)
    jovenes = sum(pob[3:5]) / sum(pob[3:])
    if t % 2 == 0:
        print(f"{5*t:5d}   {total:9.0f}  {100*total/inicial:6.1f}  {100*jovenes:6.1f}")
    madres = sum(pob[4:8]) / 4            # tamano medio de cohortes de 20 a 39
    pob = [madres] + pob[:-1]              # reemplazo: nace una cohorte igual a esa media

# 2) Atraccion por digitos en edades declaradas.
def whipple(edades):
    rango = [e for e in edades if 23 <= e <= 62]
    preferidas = sum(1 for e in rango if e % 5 == 0)
    return 500 * preferidas / len(rango)

def declarar(edades, prob, rng):
    return [5 * round(e / 5) if rng.random() < prob else e for e in edades]

rng = random.Random(26)
pesos = [0.975 ** e for e in range(90)]
reales = rng.choices(range(90), weights=pesos, k=60_000)
for p in (0.0, 0.15, 0.40):
    dichas = declarar(reales, p, rng)
    j_real = sum(15 <= e <= 24 for e in reales)
    j_dicha = sum(15 <= e <= 24 for e in dichas)
    print(f"redondea {p:4.0%}: Whipple {whipple(dichas):6.1f}   "
          f"cambio en el grupo 15-24: {100*(j_dicha/j_real-1):+5.1f} %")
```

La primera tabla muestra la inercia. La fecundidad está en reemplazo desde el primer periodo y, aun así, el índice de población sube durante décadas antes de oscilar en torno a un nivel claramente superior a 100: las cohortes pequeñas de mayores que van saliendo por arriba son reemplazadas por cohortes grandes que envejecen. La última columna muestra otra cosa: la proporción juvenil entre adultos cae aunque nadie haya «hecho» nada respecto de los jóvenes. Un investigador que encontrara una caída de la conflictividad en esas décadas tendría delante una correlación producida por la mera maduración de la pirámide.

La segunda parte muestra el índice de Whipple. Sin redondeo se sitúa cerca de 100 y crece con la proporción de personas que redondean. La última columna es la advertencia práctica: el redondeo mueve personas a través de los límites de 15 y de 24 años, y el grupo que interesa a la hipótesis cambia de tamaño por un fenómeno de declaración. Aquí el redondeo es simétrico; en censos reales puede depender del sexo, de la edad o del interés de la persona por parecer mayor o menor.

Como extensión, haz que solo redondeen los varones que temen la conscripción y que lo hagan siempre hacia abajo entre los 18 y los 22 años, hacia 15. Calcula cuánto se distorsiona la proporción juvenil masculina y discute qué fuente independiente permitiría detectarlo.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más seguro es la aritmética. La estructura por edades de una población es el resultado acumulado de su fecundidad, su mortalidad y su migración pasadas; tiene inercia, condiciona cuántas personas entrarán a la escuela, al trabajo y a la jubilación en las décadas siguientes y modifica cualquier tasa bruta. También está bien establecido que Chile y buena parte de América Latina pasaron en cerca de medio siglo de poblaciones muy jóvenes a poblaciones que envejecen.

Con menos firmeza se sostiene que una proporción alta de población en edades laborales amplía el potencial de crecimiento del producto por habitante. La parte contable no admite dudas. Lo que se discute es cuánto del crecimiento de un episodio concreto, como el del este de Asia, se debe a la demografía, porque depende de la especificación y de cómo se trate la endogeneidad: la propia fecundidad responde al crecimiento económico, de modo que causa y efecto se entrelazan.

Donde de verdad hay disputa es en el efecto del abultamiento juvenil sobre la violencia política. Hay asociaciones publicadas en paneles internacionales, un marco teórico razonable y evidencia de que ciertas condiciones las modulan. Hay también problemas de confusión, de medición del denominador, de causalidad inversa y de dependencia del tipo de conflicto y del período. Lo defendible es que una cohorte joven numerosa *puede* elevar el riesgo cuando se combina con bloqueos laborales o políticos, y que su magnitud como efecto aislado no está establecida. Se discute también cómo medir el envejecimiento para comparar épocas, y qué restricciones son aceptables para separar efectos de edad, período y cohorte.

Lo que no se puede decir con estos datos es que una pirámide permita pronosticar un estallido; que una protesta protagonizada por jóvenes haya sido causada por la proporción de jóvenes; que la razón de dependencia mida cuántas personas viven del trabajo de otras; ni que el envejecimiento implique por sí mismo decadencia económica o política. Tampoco vale la inferencia inversa, frecuente en el ensayo público, de que una sociedad envejecida es inmune a crisis graves.

Para graduar una afirmación propia, hazte tres preguntas en orden. ¿Sobrevive si cambio el denominador? ¿Sobrevive si la comparo con sociedades de la misma pirámide donde el resultado no ocurrió? ¿Sobrevive si el mecanismo intermedio que propongo (empleo, educación, bloqueo político) se mide directamente? Una frase que pasa la primera y no se ha sometido a las otras dos es una hipótesis.

## 🌎 Desde Chile y América Latina

La transición latinoamericana fue rápida. En muchos países de la región la mortalidad cayó con fuerza entre las décadas de 1930 y 1960, con ayuda de tecnologías sanitarias que no habían estado disponibles para Europa en una etapa comparable, mientras la fecundidad se mantenía alta o incluso subía. El resultado fue un rejuvenecimiento intenso, con poblaciones en las que cuatro de cada diez personas o más eran menores de quince años, seguido por un descenso de la fecundidad que en varios países ocurrió en el plazo de una generación.

Chile ofrece una secuencia particularmente legible. Los censos de 1952, 1960 y 1970 registran la fase joven, y los de 1992, 2002 y 2017 la contracción de la base. Eso permite preguntas históricas concretas: qué tamaño tenían las cohortes que llegaron a la educación secundaria y universitaria durante la expansión de los años sesenta, qué tamaño tenían las que entraron al mercado laboral durante la recesión de 1982 y qué parte de la presión posterior sobre pensiones estaba inscrita en la pirámide de 1970. Para series nacionales de población y sus componentes, la compilación de Díaz, Lüders y Wagner es un punto de partida documentado (Díaz, Lüders y Wagner, 2016).

Hay tres precauciones regionales. La primera es la heterogeneidad interna: la pirámide nacional promedia territorios con calendarios distintos, y la de una comuna mapuche rural, la de un campamento minero del norte y la de una comuna acomodada de Santiago pueden diferir más que las de dos países. La segunda es la migración, que modifica la estructura por edades en plazos cortos porque quienes se mueven son desproporcionadamente jóvenes adultos, tema de [C030](../B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md). La tercera es la violencia estatal: en una región con dictaduras que persiguieron con especial intensidad a militantes jóvenes, plantear la juventud solo como factor de riesgo de desorden invierte a veces la relación histórica entre quién ejerció la fuerza y quién la sufrió. La variable de resultado debe distinguir violencia desde el Estado, contra el Estado y entre civiles.

## 🛠️ Taller y ejercicios

**Taller: auditar una frase generacional.** Elige una afirmación publicada o construida sobre un episodio chileno o latinoamericano que invoque la juventud o el envejecimiento como causa. El producto es un informe de dos páginas con: la afirmación reescrita como hipótesis con unidad, horizonte y resultado; la medida de estructura por edades que corresponde a su mecanismo, con denominador justificado; el cálculo de esa medida en dos censos; un caso de comparación con pirámide parecida y resultado distinto; la explicación rival más fuerte, y una frase final que diga qué se puede sostener. Agrega a la ficha demográfica iniciada en [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) la pirámide de tu provincia en ambas fechas. Si lo haces con otras personas, elijan cada una una frase distinta y compárenlas al final: ¿qué medida de edad terminó pareciendo la adecuada en cada caso?

**Ejercicio 1 (básico).** Una población ficticia tiene 20.000 menores de 15 años, 50.000 personas de 15 a 64 y 10.000 de 65 o más. Calcula la razón de dependencia total y sus dos componentes. Repite con 60.000 personas de 15 a 64.

<details>
<summary>Solución</summary>

Con 50.000: dependencia juvenil $20/50\times100=40$, de vejez $10/50\times100=20$, total 60. Con 60.000: juvenil 33,3, vejez 16,7, total 50. La caída de diez puntos no informa nada sobre cuántas personas están empleadas ni sobre cuántas personas mayores dependen económicamente de otras.

</details>

**Ejercicio 2 (básico-intermedio).** En una ciudad ficticia la población de 15 a 24 años pasa de 30.000 a 42.000 en diez años, la población total de 150.000 a 210.000 y la población de 15 años o más de 100.000 a 150.000. ¿Hubo abultamiento juvenil? Responde con tres medidas.

<details>
<summary>Solución</summary>

Número absoluto: sube 40 %. Proporción sobre la población total: pasa de 20 % a 20 %, sin cambio. Proporción sobre la población adulta: pasa de 30 % a 28 %, baja. Si el mecanismo propuesto es la demanda de cupos escolares o de viviendas, la medida pertinente puede ser la absoluta; si es el peso político de los jóvenes entre los adultos, la ciudad se desabultó. La pregunta «¿hubo abultamiento?» no tiene respuesta antes de fijar el mecanismo.

</details>

**Ejercicio 3 (intermedio).** En un censo ficticio hay 10.000 personas con edades declaradas entre 23 y 62 años, de las cuales 3.400 declaran una edad terminada en 0 o 5. Calcula el índice de Whipple. ¿Qué fracción de la población tendría que haber redondeado, si todos los que redondean declaran un múltiplo de cinco y en ausencia de redondeo exactamente una quinta parte lo tendría?

<details>
<summary>Solución</summary>

El índice es $500\times 3\,400/10\,000=170$. Si una fracción $p$ redondea, la proporción observada en múltiplos de cinco es $p+(1-p)\cdot 0{,}2=0{,}2+0{,}8p$. Igualando a 0,34 se obtiene $p=0{,}175$: alrededor de 17,5 % de las personas redondeó. La cuenta supone que ninguna cruza los límites del intervalo 23–62 y que no hay cohortes realmente mayores en edades terminadas en 0 o 5.

</details>

**Ejercicio 4 (intermedio-avanzado).** Se encuesta en 2020 a personas de 20, 40 y 60 años y se encuentra que la participación en protestas fue de 30 %, 18 % y 10 % respectivamente (datos ficticios). Un autor concluye: «la generación nacida en 2000 es la más contestataria». Construye dos interpretaciones alternativas compatibles exactamente con los mismos datos y diseña la observación adicional que ayudaría a elegir.

<details>
<summary>Solución</summary>

Interpretación de edad pura: toda persona protesta 30 % a los 20 años, 18 % a los 40 y 10 % a los 60, en cualquier generación. Interpretación de cohorte pura: cada generación mantiene su nivel toda la vida, de modo que la nacida en 1960 ya protestaba 10 % cuando tenía 20 años. Con un solo corte transversal, edad y cohorte son la misma variable. Una segunda encuesta en 2040 ayudaría: si quienes nacieron en 2000 protestan 18 % a los 40, se favorece la edad; si siguen en 30 %, la cohorte. Pero entraría entonces un posible efecto de período propio de 2040, de modo que incluso dos cortes requieren un supuesto.

</details>

**Ejercicio 5 (avanzado).** En un conjunto ficticio de 1.000 años-país, 200 tienen abultamiento juvenil. Hubo inicio de conflicto armado en 16 de esos 200 y en 24 de los 800 restantes. Calcula el riesgo relativo, la diferencia de riesgos y la proporción de conflictos que se habría anticipado usando el abultamiento como alarma. ¿Qué dirías a un ministerio que quiere usarlo como sistema de alerta?

<details>
<summary>Solución</summary>

Riesgo con abultamiento: $16/200=8\,\%$. Sin abultamiento: $24/800=3\,\%$. Riesgo relativo: 2,67. Diferencia: 5 puntos porcentuales. Sensibilidad de la alarma: $16/40=40\,\%$ de los conflictos ocurrió con la alarma encendida, y 60 % con ella apagada. Valor predictivo positivo: 8 %, es decir, 92 % de las alarmas fueron falsas. Al ministerio habría que decirle que una asociación de tamaño apreciable es compatible con un indicador malo para decidir intervenciones, y que actuar contra poblaciones jóvenes sobre la base de una alarma con 92 % de falsos positivos tiene costos humanos propios.

</details>

## ⚠️ Errores frecuentes

**No declarar el denominador.** «Los jóvenes eran el 30 %» es una frase incompleta. Treinta por ciento de la población total y treinta por ciento de los adultos describen sociedades distintas.

**Confundir grupo de edad con cohorte.** Seguir a «los de 20 a 24» a lo largo de tres censos no sigue a nadie. Para hablar de la experiencia de una generación hay que moverse en diagonal por la tabla.

**Leer la pirámide como un relato único.** Una muesca puede ser una epidemia, una guerra, una caída de la natalidad, una ola emigratoria o un censo que omitió a ese grupo. La figura genera hipótesis y otras fuentes las deciden.

**Inferir causa desde la composición de los participantes.** Que quienes protestan sean jóvenes es compatible con que la protesta tenga causas que no guardan relación alguna con cuántos jóvenes hay.

**Tratar el bono demográfico como un premio automático.** La parte aritmética se produce sola. La parte económica exige empleo, y la comparación entre regiones muestra que puede desperdiciarse.

**Seleccionar por el resultado.** Buscar la estructura por edades solo de las sociedades que tuvieron revoluciones garantiza encontrar muchas sociedades jóvenes, porque durante la mayor parte de la historia casi todas lo fueron. Sin los casos tranquilos no hay comparación.

## ✅ Autoevaluación y rúbrica

Imagina que alguien te dice «Chile era un país joven y por eso hubo tanta movilización». Antes de responderle, comprueba qué puedes decir con lo que aprendiste y escribe tus respuestas con tus palabras:

1. ¿Por qué una caída de la mortalidad infantil rejuvenece a una población en vez de envejecerla?
2. ¿Qué mecanismo justificaría usar la población adulta como denominador del abultamiento juvenil, y cuál justificaría usar el número absoluto de jóvenes?
3. ¿Por qué una población puede seguir creciendo treinta años después de alcanzar la fecundidad de reemplazo?
4. Enuncia el problema de identificación edad-período-cohorte en una frase y con un ejemplo chileno.
5. ¿Qué dos tipos de caso permitirían distinguir la hipótesis juvenil de la hipótesis de cierre institucional?
6. ¿Puede un factor con riesgo relativo cercano a 3 ser inútil como alarma? Explica con números.

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Formulación de la hipótesis | 20 % | Frase causal vaga | Unidad, horizonte y resultado definidos | Explicita las condiciones intermedias |
| Elección de la medida | 25 % | Sin denominador | Denominador justificado por el mecanismo | Muestra sensibilidad a la medida alternativa |
| Calidad de los datos | 20 % | Cifras sin fuente | Censos identificados | Evalúa declaración de edades u omisión |
| Comparación | 20 % | Solo el caso positivo | Un caso con resultado distinto | Caso elegido para discriminar entre rivales |
| Conclusión | 15 % | Sobreafirma | Proporcionada | Indica qué observación la cambiaría |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Dos sociedades del mismo tamaño pueden ser muy distintas por sus edades.
> - Una cohorte es gente nacida en la misma época; «los de 20 a 24» son personas distintas en cada censo.
> - Todo porcentaje de jóvenes necesita decir sobre qué total se calcula.
> - Una muesca en la pirámide de población admite varias explicaciones.
> - Tener más gente en edad de trabajar no produce prosperidad por sí solo.
>
> **Si te quedas con una sola idea:** antes de decir que había muchos jóvenes, di muchos respecto de quiénes.
>
> 💡 **Tip:** Cada vez que leas un porcentaje, subraya su denominador (el total por el que se divide).
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Ryder, N. B. (1965). *The cohort as a concept in the study of social change*. American Sociological Review. — Texto fundador sobre cohortes y cambio social. Leer preguntando qué distingue a una cohorte de un grupo de edad.
- Keyfitz, N. (1971). *On the momentum of population growth*. Demography. — Análisis clásico de la inercia demográfica. Leer primero el planteamiento y contrastarlo con la proyección de la práctica.
- Coale, A. J., Demeny, P. (1966). *Regional Model Life Tables and Stable Populations*. Princeton University Press. — Tablas modelo usadas para reconstruir poblaciones con datos escasos. Leer la introducción con la pregunta de qué se toma prestado al usarlas.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Sitúa la juventud dentro de una explicación conjuntiva de la crisis estatal. Leer primero el modelo general y localizar qué otros factores exige.
- Urdal, H. (2006). *A clash of generations? Youth bulges and political violence*. International Studies Quarterly. — Prueba comparativa de referencia. Leer la definición de la variable de abultamiento antes que los resultados.
- Weber, H. (2019). *Age structure and political violence: A re-assessment of the "youth bulge" hypothesis*. International Interactions. — Reevaluación con atención a mercado laboral y educación. Leer preguntando bajo qué configuraciones aparece el riesgo.
- A'Hearn, B., Baten, J., Crayen, D. (2009). *Quantifying quantitative literacy: Age heaping and the history of human capital*. The Journal of Economic History. — La atracción por dígitos como error y como indicador. Leer la sección metodológica.
- Sanderson, W. C., Scherbov, S. (2005). *Average remaining lifetimes can increase as human populations age*. Nature. — Cuestiona el umbral cronológico fijo para medir envejecimiento. Lectura breve, ideal para discutir en clase.
- Bloom, D. E., Williamson, J. G. (1998). *Demographic transitions and economic miracles in emerging Asia*. The World Bank Economic Review. — Formulación influyente del dividendo demográfico. Leer preguntando qué parte es contable y qué parte es causal.
- Bloom, D. E., Canning, D., Sevilla, J. (2003). *The Demographic Dividend: A New Perspective on the Economic Consequences of Population Change*. RAND. — Síntesis que subraya la condicionalidad del dividendo. Leer el contraste entre Asia oriental y América Latina.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones Universidad Católica de Chile. — Series históricas chilenas. Revisar la documentación de las series demográficas antes de calcular indicadores.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C025 · Demografía histórica](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C027 · Urbanización y movilidad →](../B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
