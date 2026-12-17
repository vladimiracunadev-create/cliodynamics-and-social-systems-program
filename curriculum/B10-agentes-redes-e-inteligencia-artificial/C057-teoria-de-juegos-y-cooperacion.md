<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C056 · Redes y difusión](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C058 · Ciencia de datos e IA →](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C057 · Teoría de juegos y cooperación

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — los resultados formales sobre juegos repetidos son sólidos, mientras que su uso para explicar instituciones históricas concretas está apoyado de manera desigual y en algunos casos emblemáticos se discute con fuerza.

![Árbol de decisión de un agente lejano que puede robar o ser honesto, con la coalición y el juez como dos maneras distintas de hacer que robar deje de convenirle](../../assets/diagramas/clases/C057.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De situaciones en que lo que te conviene depende de lo que hagan los demás: confiarle mercadería a alguien lejano, limpiar entre todos un canal, pagar un puente que también usará el que no puso nada. La teoría de juegos sirve para escribir esos dilemas con orden y saber qué habría que encontrar en las fuentes para creerse la explicación.
>
> **Piénsalo así.** Piensa en la cuota para el asado de la oficina. Si todos ponen, hay asado. A cada uno le tienta no poner y comer igual. Lo que cambia todo es si se van a seguir viendo el próximo año y si se sabe quién no puso.
>
> **Al terminar vas a poder** tomar una explicación como «la reputación sostenía el comercio», reconocer qué juego supone y decir qué habría que comprobar para aceptarla.
<!-- /intro -->

## 🏛️ Caso de apertura

En el siglo XI, comerciantes judíos que operaban en el Mediterráneo musulmán dejaron, entre los documentos conservados en la Geniza de El Cairo, una correspondencia mercantil excepcional. Comerciaban a distancia valiéndose de colegas que recibían, vendían y remitían por su cuenta. El problema es evidente: el agente puede declarar que el lino llegó mojado, que el precio cayó o que los piratas existieron, y el principal está a semanas de distancia.

Avner Greif propuso una solución que se volvió uno de los argumentos más influyentes de la historia económica institucional. Los comerciantes que él llamó magrebíes habrían formado una coalición: compartían información sobre la conducta de los agentes y se comprometían a no contratar a quien hubiera engañado a cualquier miembro. Un agente deshonesto perdía así no una relación, sino todas. Con esa amenaza, el valor futuro de la reputación superaba la ganancia de robar hoy, y la honestidad se volvía el comportamiento racional sin necesidad de tribunales eficaces (Greif, 1993).

El argumento es un modelo de libro: un dilema, un juego repetido, un mecanismo de información, un castigo colectivo y documentos que parecen mostrar cada pieza. Durante años se enseñó como demostración de que un orden privado puede sustituir al Estado.

Jeremy Edwards y Sheilagh Ogilvie volvieron sobre las fuentes, incluidas varias de las cartas y episodios usados por Greif, y llegaron a una lectura muy distinta: encontraron recurso frecuente a tribunales y autoridades públicas, relaciones de agencia con personas ajenas al grupo y escasa evidencia directa de la regla de castigo multilateral que el modelo requiere (Edwards y Ogilvie, 2012). Greif respondió defendiendo su interpretación, y la controversia continúa siendo una lectura obligada.

Obsérvese qué está en disputa. Nadie discute la matemática: si existiera una coalición con esas propiedades, podría sostener la honestidad. Se discute si existió. Esa es la estructura típica del uso histórico de la teoría de juegos, y por eso esta clase dedica tanto tiempo a las condiciones de aplicabilidad como a los equilibrios. Para el laboratorio del bloque, el caso aporta la tercera pieza: agentes que, además de moverse ([C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md)) y de estar conectados ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)), anticipan lo que harán los otros.

## 🎯 Propósito

Lo notable de la disputa por los magrebíes es que nadie se equivoca en las cuentas. Greif tiene razón en que una coalición así podría mantener honesto a un agente, y Edwards y Ogilvie tienen razón en preguntar dónde están las cartas que muestren el castigo. Ese es el lugar exacto en que la teoría de juegos le sirve a un historiador: te dice qué tendría que haber sido cierto para que una explicación funcione, y por lo tanto qué debes ir a buscar.

Toma la frase «la reputación sostenía el comercio a distancia». Parece una descripción y es una cadena de condiciones: que la relación fuera a continuar, que las trampas se descubrieran, que quien descubría pudiera avisar y que a los avisados les conviniera castigar. Si falla un eslabón, la explicación cae aunque suene impecable. Lo mismo vale para veinte regantes que deben limpiar un canal o para un cabildo que quiere reparar un puente que usarán también los que no paguen.

En las páginas que siguen vas a **convertir un párrafo de historia institucional en un juego**: reconocer qué dilema presupone, calcular con qué parámetros se sostiene la solución propuesta, simularla cuando la gente se equivoca y escribir qué evidencia la separaría de sus rivales. Entre esas rivales está siempre la menos elegante y a menudo la verdadera: que hubiera un juez. Para el laboratorio, es el momento en que tus agentes, que ya se mueven y ya tienen conocidos, empiezan a anticipar lo que harán los otros.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Representar** una situación histórica como juego, declarando jugadores, acciones, información, secuencia y pagos.
2. **Calcular** equilibrios de Nash en juegos de dos por dos y distinguir dilema del prisionero, caza del ciervo y juego del gallina.
3. **Derivar** la condición sobre la probabilidad de continuación que permite sostener la cooperación en un juego repetido.
4. **Simular** torneos de estrategias con errores de ejecución en Python estándar e interpretar su sensibilidad.
5. **Contrastar** explicaciones por reputación, por diseño de reglas y por coerción estatal mediante predicciones que difieran.
6. **Evaluar** críticamente la reconstrucción de una institución histórica a partir de fuentes seleccionadas.
7. **Escribir** la lista de condiciones de aplicabilidad antes de invocar un resultado formal.

**Prerrequisitos:** probabilidad e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), modelos basados en agentes ([C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md)) y redes y difusión ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)). Es complementaria de la evolución cultural y la selección multinivel tratadas en [B13](../B13-evolucion-cultural-y-seleccion-multinivel/README.md) (en particular [C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md)) y de normas y confianza en [C101](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md).

## 🧩 Conceptos clave

**Equilibrio de Nash.** Es una situación en la que cada jugador hace lo mejor que puede dado lo que están haciendo los demás, de modo que nadie tiene motivo para cambiar por su cuenta. Para comprobarlo se toma a cada jugador por separado, se dejan fijas las estrategias de los otros y se mira si alguna desviación suya le conviene; si ninguna lo hace, hay equilibrio. Ojo con la palabra: no significa que el resultado sea bueno ni justo, solo que es estable. Un arreglo que todos consideran justo, pero del que a cada uno le convendría apartarse en secreto, no es un equilibrio, por más estable que suene en el discurso de sus defensores.

**Dilema del prisionero.** Dos personas pueden cooperar o traicionar, y traicionar le conviene a cada una pase lo que pase con la otra; sin embargo, si ambas traicionan, les va peor que si ambas hubieran cooperado. En números, con pagos $T$ (tentación de traicionar), $R$ (recompensa por cooperar ambos), $P$ (castigo por traicionar ambos) y $S$ (pago del incauto que coopera frente a un traidor), el dilema exige $T>R>P>S$. Si en cambio cooperar es lo mejor siempre que el otro coopere ($R>T$), el problema es de coordinación y de confianza, y llamarlo dilema del prisionero lleva a recetar castigos donde bastaban garantías.

**Sombra del futuro.** Es cuánto pesa en mi decisión de hoy lo que vendrá mañana con la misma persona. Si sé que volveré a tratar con ella, traicionarla hoy me puede salir caro; si sé que no la veré más, no tengo nada que perder. Se representa con $\delta$, la probabilidad de que la relación continúe un periodo más, o con un factor de descuento equivalente. Un corregidor con nombramiento de duración fija, en su último año, enfrenta una sombra del futuro corta con las comunidades, aunque la institución del corregimiento sea de larga duración: lo que cuenta es el horizonte de quien decide, no el de la institución.

**Reputación.** Es lo que los demás saben de cómo te portaste antes y usan para decidir cómo tratarte. Para que exista de verdad se necesitan dos cosas: un canal por el que la conducta con A llegue a B antes de que B decida, y que B condicione su acción a ese dato. La mala fama de un comerciante registrada en una crónica escrita después de su muerte no operó como reputación en ninguna de sus transacciones, porque nadie pudo usarla a tiempo.

**Recurso de uso común.** Es algo que muchos pueden usar, que es difícil de cerrar a quien no paga, y que se gasta cuando lo usa otro: un pastizal, una pesquería, el agua de un canal. Hacen falta ambas propiedades, la dificultad de exclusión y la rivalidad en el consumo. Un faro, en cambio, es difícil de restringir, pero su luz no se agota porque la mire otro barco; es un bien público, y su problema es el financiamiento, no la sobreexplotación.

**Equilibrio múltiple.** A veces un mismo juego admite más de un resultado estable, y la sociedad puede quedar atrapada en cualquiera de ellos: por ejemplo, que todos se levanten juntos o que todos se queden quietos. Se reconoce cuando la prueba de desviaciones unilaterales se cumple en dos o más perfiles con resultados distintos. Pero cuidado: que dos sociedades terminen con arreglos diferentes no prueba que haya multiplicidad de equilibrios, porque pueden haber enfrentado juegos con pagos distintos, cada uno con un equilibrio único.

## 📖 Desarrollo

### Origen intelectual: del conflicto como negociación a la acción colectiva

La teoría de juegos nació como matemática de la interacción estratégica a mediados del siglo XX y entró en las ciencias sociales por varias puertas. Una de ellas fue el estudio del conflicto. Thomas Schelling insistió en que casi ningún conflicto es de suma cero (lo que gana uno no es exactamente lo que pierde el otro): los adversarios comparten el interés en evitar ciertos desenlaces, y por eso las amenazas, las promesas, los compromisos irrevocables y los puntos focales (soluciones que ambos esperan que el otro elija porque destacan) importan tanto como la fuerza (Schelling, 1960). Un general que quema sus naves está haciendo teoría de juegos: elimina una opción propia para cambiar lo que el enemigo puede creer.

La segunda puerta fue la acción colectiva. Mancur Olson planteó que un interés compartido no basta para que un grupo actúe en su favor: si el beneficio es público y el costo privado, cada miembro prefiere que paguen los demás, de modo que los grupos grandes tienden a no organizarse salvo que medien incentivos selectivos o coerción (Olson, 1965). La tesis incomoda a toda explicación histórica que pasa directamente de «los campesinos estaban agraviados» a «los campesinos se levantaron».

La tercera fue el problema de los comunes. Garrett Hardin popularizó la imagen de un pastizal abierto que cada pastor sobrecarga porque se queda con toda la ganancia de un animal adicional y comparte el daño (Hardin, 1968). La parábola tuvo un éxito enorme y una debilidad histórica seria, porque muchos comunes reales nunca fueron de acceso abierto. Elinor Ostrom reunió casos de bosques, pastos, pesquerías y sistemas de riego gobernados por sus usuarios durante largos periodos, a veces siglos, y extrajo regularidades: límites claros, reglas adaptadas al lugar, participación en su modificación, monitoreo, sanciones graduadas, mecanismos baratos de resolución de disputas (Ostrom, 1990). Su contribución puede resumirse así: el dilema no es un destino, porque la gente cambia el juego.

### Tres juegos que se confunden

Buena parte de los malos usos históricos de la teoría consiste en llamar dilema del prisionero a cualquier fracaso cooperativo. Conviene tener a mano tres estructuras.

En el **dilema del prisionero**, traicionar es mejor haga lo que haga el otro. Ejemplo estilizado: dos encomenderos que extraen trabajo de la misma población y que ganarían ambos moderando la exigencia para no despoblar, pero cada uno gana individualmente exigiendo más antes de que lo haga el otro. La solución requiere cambiar pagos o introducir repetición con castigo.

En la **caza del ciervo**, cooperar es lo mejor si el otro coopera y es desastroso si no lo hace. Ejemplo: dos villas que podrían sumarse a un levantamiento y que solo sobreviven si se suman ambas. Hay dos equilibrios, levantarse juntas y quedarse quietas juntas. Aquí lo que falta es seguridad sobre la conducta ajena, y lo que resuelve es comunicación creíble, juramentos, rehenes o señales públicas.

En el **juego del gallina**, lo peor es que ninguno ceda. Ejemplo: dos facciones que disputan la sucesión, cada una prefiriendo que la otra retroceda, pero prefiriendo retroceder a la guerra civil. Hay equilibrios en que cede uno u otro, y la pelea estratégica es por parecer incapaz de ceder.

Con los mismos hechos narrados («no cooperaron»), los tres juegos recomiendan investigar cosas distintas. El diagrama propone un orden de preguntas.

```mermaid
flowchart TD
    A[Episodio de cooperación o de su fracaso] --> B{Si el otro coopera, me conviene traicionar}
    B -->|No| C{Si el otro no coopera, cooperar es muy costoso}
    C -->|Sí| D[Caza del ciervo: buscar evidencia de comunicación y garantías]
    C -->|No| E[Sin dilema relevante: buscar otra explicación]
    B -->|Sí| F{Si el otro traiciona, prefiero ceder}
    F -->|Sí| G[Gallina: buscar compromisos y señales de firmeza]
    F -->|No| H[Dilema del prisionero]
    H --> I{Hay repetición y detección}
    I -->|Sí| J[Reputación o reciprocidad: buscar canal de información y castigos]
    I -->|No| K[Cambio de pagos: buscar juez, coerción o garantías]
```

### La repetición y su aritmética

El resultado más útil para la historia institucional es elemental. Supongamos un dilema del prisionero que se repite, con probabilidad $\delta$ de que haya una ronda más, y una estrategia de gatillo, que castiga para siempre: cooperar mientras el otro coopere y, tras la primera traición, no cooperar nunca más. Cooperar siempre rinde

$$
R+\delta R+\delta^2R+\dots=\frac{R}{1-\delta}.
$$

Traicionar ahora rinde la tentación hoy y el castigo después:

$$
T+\delta P+\delta^2P+\dots=T+\frac{\delta P}{1-\delta}.
$$

La cooperación se sostiene si lo primero es mayor o igual que lo segundo, lo que se reduce a

$$
\delta\ge\frac{T-R}{T-P}.
$$

La desigualdad se lee como historia. Todo lo que acorte el horizonte (guerra, epidemia, destitución inminente) baja $\delta$ y amenaza la cooperación. Todo lo que aumente la tentación (un cargamento excepcionalmente valioso) sube el umbral. Todo lo que endurezca el castigo baja $P$ y lo facilita. Y hay un supuesto escondido: que la traición se detecta. Si se detecta con probabilidad $q<1$, el umbral sube.

La literatura evolutiva aborda la misma cuestión sin suponer jugadores calculadores. Los torneos computacionales de Robert Axelrod, en que programas enviados por distintos investigadores jugaban dilemas repetidos entre sí, hicieron célebre a *tit for tat*: cooperar primero y luego copiar la última jugada del otro (Axelrod, 1984). Martin Nowak ordenó después los mecanismos que pueden favorecer la cooperación en poblaciones en evolución en cinco familias: selección por parentesco, reciprocidad directa, reciprocidad indirecta, reciprocidad en redes y selección de grupo, cada una con su propia condición sobre la razón entre beneficio y costo (Nowak, 2006). Para un historiador, esa taxonomía funciona como lista de hipótesis rivales ante una misma conducta cooperativa.

Conviene no canonizar a *tit for tat*. Su éxito depende de la población de rivales y se deteriora cuando hay errores, porque dos jugadores de esa estrategia pueden quedar atrapados en represalias alternadas tras un solo malentendido. Más tarde, William Press y Freeman Dyson mostraron que en el dilema iterado existen estrategias capaces de imponer unilateralmente una relación lineal entre los pagos propios y los ajenos, incluidas estrategias extorsivas (Press y Dyson, 2012). La repetición puede sostener cooperación y también puede sostener explotación estable, algo que no debería sorprender a quien haya estudiado el tributo.

### Medición: cómo se contrasta un juego con fuentes

Los pagos no se observan. Lo que se puede hacer es derivar predicciones de estática comparada, esto es, qué debería cambiar si cambia un parámetro y los demás se mantienen, y buscar esa variación en las fuentes. Si la honestidad de los agentes depende de la sombra del futuro, debería deteriorarse cerca del retiro, de la muerte anunciada del principal o del cierre de una ruta. Si depende de una coalición informativa, debería haber cartas que denuncien a un agente ante terceros y, sobre todo, terceros que dejen de contratarlo. Si depende de un juez, debería haber pleitos, y la conducta debería cambiar cuando cambia el acceso al tribunal.

Hay una asimetría probatoria incómoda. En un equilibrio de castigo que funciona bien, los castigos casi no se observan, porque nadie se desvía. La ausencia de sanciones es compatible con una amenaza eficacísima y con una amenaza inexistente. Para salir de ese empate se necesitan los momentos de desequilibrio: shocks que vuelvan rentable desviarse, errores, recién llegados. Los archivos judiciales, que registran precisamente lo que salió mal, introducen a su vez un sesgo de selección en la dirección opuesta.

Una tercera vía es la comparación entre instituciones expuestas al mismo problema. Si dos comunidades de regantes con caudales parecidos adoptaron reglas de monitoreo distintas y sus conflictos difieren en la dirección predicha, hay algo más que una historia coherente. Ese es, en el fondo, el método de Ostrom, con la advertencia de que los casos que sobrevivieron lo bastante como para ser estudiados están seleccionados por su éxito.

### Variantes: cuando el problema es la guerra

La aplicación más influyente fuera de la historia económica es probablemente la de James Fearon sobre la guerra. Su punto de partida es un acertijo: si combatir destruye recursos, siempre debería existir un reparto negociado que ambos bandos prefieran a pelear. Que haya guerras entre actores racionales exige entonces algo más, y Fearon identifica fuentes como la información privada con incentivos a falsearla, los problemas de compromiso y, en menor medida, la indivisibilidad de lo disputado (Fearon, 1995).

El marco es productivo para la historia latinoamericana y para las guerras civiles de [C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md). Un caudillo regional puede rechazar una amnistía generosa porque sabe que, una vez desarmado, nada impide al gobierno fusilarlo: problema de compromiso. Dos Estados pueden ir a la guerra por un territorio salitrero o guanero sobrestimando ambos la debilidad ajena: información privada. Las predicciones difieren. Si el obstáculo es informativo, la guerra misma revela fuerza y debería terminar cuando las estimaciones convergen. Si es de compromiso, puede prolongarse aun cuando todos sepan quién es más fuerte, y la paz requiere garantes, reparto de cargos o desarme verificable.

La versión fuerte de la objeción también merece espacio. Muchos historiadores sostienen que el modelo presupone actores unitarios con preferencias dadas, cuando lo que hay que explicar es cómo se formaron esos actores, qué consideraban negociable y por qué el honor o la soberanía no eran divisibles para ellos. La respuesta razonable es que el modelo sirve para identificar qué habría que explicar además, y que pierde valor cuando se usa para clausurar esa parte.

### Frontera: juegos que cambian mientras se juegan

La línea más interesante para la cliodinámica trata instituciones y pagos como variables endógenas. Si la cooperación exitosa aumenta la población y la población presiona el recurso, el juego de la generación siguiente tiene otra tentación $T$. Si el castigo exige vigilantes pagados, esos vigilantes pueden convertirse en una élite con intereses propios, que es un puente hacia la teoría estructural-demográfica de [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md). Acoplar un juego a un modelo dinámico como los de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) permite preguntar cuándo un arreglo cooperativo genera las condiciones de su propia crisis.

El riesgo es obvio: cada capa añade parámetros que nadie observa. La disciplina de [C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) se aplica sin cambios: patrones declarados de antemano, modelos nulos, ablaciones y una frase de alcance que no prometa más de lo que el modelo puede dar.

## 🧮 Ejemplo trabajado

![Cuanto más difícil es descubrir un robo, más futuro necesita ver el agente para seguir honesto: el umbral sube de 0,71 a 0,92, y una coalición o un juez lo bajan](../../assets/diagramas/clases/C057-ejemplo.svg)

Consideremos a un comerciante **ficticio** de Valparaíso en la década de 1830 que consigna mercadería a un agente en un puerto del norte. Queremos saber bajo qué condiciones la sola amenaza de no volver a contratar mantiene honesto al agente. Todas las cifras son didácticas.

**Paso 1. Los pagos.** Si el agente es honesto, gana una comisión de 40 pesos por temporada. Si desvía parte de la venta, se queda con 100 pesos esta temporada. Si es despedido, pasa a un empleo alternativo que le rinde 15 pesos por temporada. En la notación del desarrollo: $R=40$, $T=100$, $P=15$.

**Paso 2. El umbral con detección perfecta.** La honestidad se sostiene si

$$
\delta\ge\frac{T-R}{T-P}=\frac{100-40}{100-15}=\frac{60}{85}\approx 0{,}706.
$$

El agente debe creer que hay al menos un 71 % de probabilidad de que la relación continúe otra temporada. Eso equivale a una duración esperada de unas $1/(1-\delta)\approx 3{,}4$ temporadas o más.

**Paso 3. Detección imperfecta.** Supongamos que el desvío se descubre con probabilidad $q$. Comparamos la honestidad perpetua, de valor $V_H=R/(1-\delta)$, con desviar en cada temporada hasta ser descubierto. Sea $V_D$ el valor de desviar. Cada temporada el agente recibe $T$; con probabilidad $1-q$ sigue en el cargo y con probabilidad $q$ pasa al empleo alternativo para siempre:

$$
V_D=T+\delta\left[(1-q)V_D+q\frac{P}{1-\delta}\right].
$$

Despejando,

$$
V_D=\frac{T+\delta q P/(1-\delta)}{1-\delta(1-q)}.
$$

**Paso 4. El nuevo umbral.** Imponer $V_H\ge V_D$ y simplificar da

$$
\delta q (R-P)\ge (T-R)(1-\delta),
\qquad\text{es decir,}\qquad
\delta\ge\frac{T-R}{T-R+q(R-P)}.
$$

Con $q=1$ se recupera $60/85$. Con $q=0{,}5$ el umbral es $60/72{,}5\approx 0{,}828$. Con $q=0{,}2$ es $60/65\approx 0{,}923$: el agente debe esperar unas trece temporadas de relación para que no le convenga robar.

**Paso 5. Qué compra una coalición.** Si varios comerciantes comparten información, ocurren dos cosas. Sube $q$, porque hay más ojos sobre los precios del puerto, y baja $P$, porque el despedido ya no encuentra otro principal en la red. Supongamos $q=0{,}5$ y $P=5$. El umbral pasa a $60/(60+0{,}5\cdot 35)=60/77{,}5\approx 0{,}774$, frente a $0{,}828$ sin exclusión colectiva.

**Paso 6. Qué compra un juez.** Supongamos en cambio que no hay coalición, pero existe un tribunal que, descubierto el desvío, obliga a devolver lo desviado con probabilidad $f$. Eso reduce la tentación efectiva. Si el valor esperado de la devolución baja $T$ de 100 a 70, con $q=0{,}5$ y $P=15$ el umbral es $30/(30+12{,}5)\approx 0{,}706$: el juez logra, con detección a medias, lo mismo que la detección perfecta sin juez.

**Paso 7. Qué ir a buscar.** Las dos instituciones bajan el umbral y ambas producen agentes honestos. Difieren en la evidencia. La coalición predice cartas entre comerciantes sobre agentes concretos, exclusión por terceros no perjudicados y dificultad del despedido para reemplearse. El juez predice protestos, demandas y conducta sensible a la distancia al tribunal. Si el archivo notarial está lleno de cobros judiciales exitosos, la explicación por reputación pura pierde fuerza, por elegante que sea.

## 💻 Práctica en código

El programa corre un torneo de todos contra todos entre cinco estrategias clásicas, con 200 rondas por partida, y repite el torneo con tres tasas de error de ejecución: la probabilidad de que un jugador haga lo contrario de lo que quería. El error es históricamente la regla: cargamentos que se pierden de verdad, cartas que no llegan, pagos que se atrasan por causas ajenas.

```python
import random

PAGO = {("C", "C"): (3, 3), ("C", "D"): (0, 5), ("D", "C"): (5, 0), ("D", "D"): (1, 1)}

def siempre_c(yo, el): return "C"
def siempre_d(yo, el): return "D"
def tft(yo, el): return el[-1] if el else "C"
def gatillo(yo, el): return "D" if "D" in el else "C"
def pavlov(yo, el):
    if not yo: return "C"
    return "C" if yo[-1] == el[-1] else "D"

E = {"siempre_C": siempre_c, "siempre_D": siempre_d, "tit_for_tat": tft,
     "gatillo": gatillo, "pavlov": pavlov}

def partida(a, b, error, rng, rondas=200):
    ha, hb, pa, pb, coop = [], [], 0, 0, 0
    for _ in range(rondas):
        x, y = a(ha, hb), b(hb, ha)
        if rng.random() < error: x = "D" if x == "C" else "C"
        if rng.random() < error: y = "D" if y == "C" else "C"
        u, v = PAGO[(x, y)]
        pa += u; pb += v
        coop += (x == "C") + (y == "C")
        ha.append(x); hb.append(y)
    return pa / rondas, pb / rondas, coop / (2 * rondas)

def torneo(error, replicas=40):
    rng = random.Random(57)
    total = {k: 0.0 for k in E}
    propia = {}
    for i in E:
        for j in E:
            s = c = 0.0
            for _ in range(replicas):
                u, _, k = partida(E[i], E[j], error, rng)
                s += u; c += k
            total[i] += s / replicas / len(E)
            if i == j: propia[i] = c / replicas
    return total, propia

# Caso limite con solucion conocida
assert partida(siempre_d, siempre_d, 0.0, random.Random(1))[:2] == (1, 1)
assert partida(tft, tft, 0.0, random.Random(1))[2] == 1

for error in (0.0, 0.02, 0.10):
    total, propia = torneo(error)
    print(f"\nerror = {error:.2f}   pago medio   cooperacion consigo misma")
    for k in sorted(total, key=lambda k: -total[k]):
        print(f"  {k:12s}   {total[k]:6.2f}        {100 * propia[k]:5.1f} %")
```

Las dos aserciones iniciales son casos límite con respuesta conocida: dos traidores incondicionales obtienen 1 por ronda y dos *tit for tat* sin errores cooperan siempre. Si alguna fallara, nada de lo que sigue sería interpretable.

En la salida, mira primero la última columna. Sin errores, todas las estrategias condicionales cooperan plenamente consigo mismas y son indistinguibles en ese aspecto. Con 2 % de error, el gatillo se derrumba: un accidente basta para que dos jugadores que querían cooperar pasen el resto de la partida castigándose. *Tit for tat* también se degrada, por las represalias en eco. *Pavlov*, que repite su jugada si el resultado anterior fue simétrico y corrige tras un desencuentro, recupera la cooperación mutua en pocas rondas y conserva un porcentaje alto. Con 10 % de error la cooperación de Pavlov también cae, aunque sigue muy por encima de la de *tit for tat* y la del gatillo.

Mira después la columna de pago medio y resiste la tentación de coronar a un ganador. El ranking depende de qué otras estrategias están en el torneo: con un traidor incondicional y un cooperador incondicional en la población, explotar al segundo rinde. La lección transferible es que «qué institución funciona» es una pregunta relativa al entorno de jugadores y de errores. Para extender la práctica, haz que $\delta$ sea la probabilidad de continuar tras cada ronda en lugar de fijar 200 rondas, o conecta los jugadores a la red de [C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md) y permite que solo interactúen con sus vecinos.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido son los resultados condicionales de la teoría, que son teoremas o cálculos directos: la repetición con probabilidad suficiente de continuación puede sostener la cooperación en equilibrio, la detección imperfecta eleva esa exigencia, y los juegos repetidos admiten muchos equilibrios. Nada de eso depende de la historia; dice qué tendría que ser cierto para que una explicación funcione.

Para el mundo real hay un segundo piso con apoyo razonable. Comunidades de usuarios han gobernado recursos comunes durante periodos largos con reglas propias de monitoreo y sanción, y la documentación comparativa reunida por Ostrom y por una literatura posterior amplia convence respecto de que el fenómeno existe. Sabemos menos de cuán frecuente es, porque los casos fracasados dejan menos estudios detrás, y de cuáles de los principios de diseño causan el éxito y cuáles solo lo acompañan.

Donde la discusión sigue abierta es en la importancia histórica del orden privado basado en reputación como sustituto de instituciones públicas; el caso magrebí, su ejemplo emblemático, está disputado en sus propias fuentes. También se debate cuánto de la guerra se entiende como fracaso de negociación entre actores estratégicos y cuánto exige explicar primero cómo se constituyeron esos actores y sus preferencias.

Lo que no sabemos resolver todavía es cómo estimar pagos y horizontes con fuentes históricas de manera que el modelo pueda ser rechazado. En muchos trabajos los parámetros se eligen para que la institución observada resulte ser un equilibrio, algo que siempre se logra con suficiente libertad.

Y hay conclusiones que nada de esto respalda: que una institución exista porque sea eficiente; que la cooperación observada fuera voluntaria, puesto que un equilibrio puede incluir amenazas brutales; que los participantes calcularan conscientemente; o que un torneo computacional identifique la estrategia que usaron personas reales. Tampoco respalda la tragedia de los comunes como diagnóstico general de la propiedad colectiva, una extrapolación que ha servido para justificar despojos.

## 🌎 Desde Chile y América Latina

Los Andes ofrecen un laboratorio de acción colectiva de larga duración. John Murra documentó cómo comunidades y señoríos andinos organizaron el acceso a pisos ecológicos distintos y movilizaron trabajo por turnos y obligaciones de reciprocidad, que el Estado inca reutilizó a otra escala (Murra, 1975). La mita, la minga y la limpieza anual de acequias son problemas de teoría de juegos con sanciones, fiestas, registros y autoridades. También muestran la ambigüedad del concepto de cooperación: la misma forma de trabajo por turnos sostuvo canales comunitarios y alimentó, transformada por el régimen colonial, la mita minera de Potosí. Que un arreglo sea un equilibrio no informa sobre quién se queda con el excedente.

En Chile, el gobierno del agua es el caso más directo. Las asociaciones de canalistas del valle central y los sistemas de riego del norte, incluidos los de comunidades atacameñas y aymaras, han regulado turnos, aportes a la mantención y multas durante generaciones. El marco legal cambió de manera profunda, en especial con el Código de Aguas de 1981, que fortaleció los derechos de aprovechamiento como bienes transables. Para un análisis de juegos, la reforma es interesante porque altera la opción exterior de cada regante: quien puede vender su derecho a una minera tiene otra sombra del futuro respecto de sus vecinos. Una predicción contrastable es que la participación en faenas comunes debería caer más en canales donde la venta externa se volvió viable. Comprobarla exige actas, registros de multas y de transferencias, y un grupo de comparación.

Una advertencia final. Describir conflictos entre comunidades indígenas y el Estado como «fallas de coordinación» puede dar por simétricas partes que no lo eran. Antes de escribir la matriz hay que preguntar quién fijó el conjunto de acciones disponibles.

## 🛠️ Taller y ejercicios

**Taller: diseccionar una institución.** Elige una institución de cooperación documentada: una cofradía de socorros mutuos, una asociación de canalistas, una sociedad de resistencia obrera. Escribe primero, en un párrafo y sin tecnicismos, la explicación corriente de por qué funcionaba. Luego conviértela en un juego (jugadores, acciones, información, secuencia y pagos ordinales) y deriva una condición de sostenibilidad. Después inventa dos instituciones rivales que habrían producido la misma cooperación. Cierra con una tabla de tres columnas: predicción, fuente donde la buscarías y resultado que te haría abandonar la explicación inicial. Entrega la tabla junto con un script de menos de cien líneas que simule la versión mínima, para el laboratorio del bloque. Si lo haces con otras personas, que alguien defienda a propósito la institución rival.

**Ejercicio 1 (básico).** Dos villas deciden si cierran sus mercados a una tropa. Si ambas cierran, cada una obtiene 4; si ninguna, 2; si cierra solo una, la que cierra obtiene 0 y la otra 3. ¿Qué juego es y cuáles son sus equilibrios en estrategias puras?

<details>
<summary>Solución</summary>

Es una caza del ciervo. Si la otra cierra, conviene cerrar (4 frente a 3); si la otra no cierra, conviene no cerrar (2 frente a 0). Hay dos equilibrios puros: ambas cierran y ninguna cierra. El primero es mejor para ambas y más riesgoso. Lo que debería buscar el historiador es evidencia de comunicación y de garantías entre villas antes de la llegada de la tropa.

</details>

**Ejercicio 2 (básico-intermedio).** Con $T=8$, $R=5$ y $P=2$, ¿cuál es la probabilidad mínima de continuación que sostiene la cooperación con estrategia de gatillo y detección perfecta? ¿Qué ocurre si una epidemia reduce $\delta$ a 0,4?

<details>
<summary>Solución</summary>

El umbral es $(8-5)/(8-2)=0{,}5$. Con $\delta=0{,}4$ la condición no se cumple y la amenaza de ruptura futura ya no compensa la tentación presente: el modelo predice deserciones. Una comprobación histórica sería si los incumplimientos aumentan durante la epidemia incluso en obligaciones cuyo costo directo no cambió.

</details>

**Ejercicio 3 (intermedio).** Con $T=100$, $R=40$ y $P=15$, ¿cuál es la probabilidad mínima de detección $q$ que mantiene honesto a un agente con $\delta=0{,}9$?

<details>
<summary>Solución</summary>

La condición es $\delta q(R-P)\ge(T-R)(1-\delta)$, es decir

$$
q\ge\frac{(T-R)(1-\delta)}{\delta(R-P)}=\frac{60\cdot 0{,}1}{0{,}9\cdot 25}\approx 0{,}267.
$$

Basta descubrir algo más de uno de cada cuatro desvíos. Si la relación fuese menos estable, con $\delta=0{,}8$, se necesitaría $q\ge 12/20=0{,}6$.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un historiador argumenta que la ausencia de sanciones registradas en las actas de una asociación de regantes demuestra que las sanciones eran irrelevantes para la cooperación. Evalúa el argumento y propón una prueba mejor.

<details>
<summary>Solución</summary>

El argumento no se sigue: en un equilibrio sostenido por una amenaza creíble, los castigos se observan poco o nada. La misma ausencia es compatible con sanciones eficaces, con sanciones inexistentes y con sanciones no registradas. Mejores pruebas: la conducta en años en que la tentación subió (sequías), la conducta de regantes que iban a vender y abandonar el canal (horizonte corto) o el efecto de un cambio que quitó a la asociación su capacidad de cortar el agua.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, en un dilema del prisionero repetido infinitamente con error de ejecución $\varepsilon>0$ independiente en cada ronda, dos jugadores de gatillo abandonan la cooperación con probabilidad uno. Calcula la duración esperada de la fase cooperativa para $\varepsilon=0{,}02$.

<details>
<summary>Solución</summary>

Mientras ambos pretenden cooperar, en cada ronda no ocurre ningún error con probabilidad $(1-\varepsilon)^2$. La probabilidad de que no haya habido error en $n$ rondas es $(1-\varepsilon)^{2n}$, que tiende a cero cuando $n\to\infty$; por tanto, el primer error llega con probabilidad uno y activa el castigo permanente. El número de rondas hasta la primera con algún error es geométrico con parámetro $1-(1-\varepsilon)^2$. Con $\varepsilon=0{,}02$ ese parámetro es $0{,}0396$ y la espera media es $1/0{,}0396\approx 25$ rondas. Una institución sin perdón es frágil incluso entre personas honradas.

</details>

## ⚠️ Errores frecuentes

**Llamar dilema del prisionero a todo.** Si el problema real era de confianza o de información, buscar castigos es buscar en el lugar equivocado. Antes de nombrar el juego conviene recorrer las preguntas del diagrama de los tres juegos.

**Elegir los pagos al final.** Si los parámetros se escogen para que lo observado resulte ser equilibrio, el modelo no ha arriesgado nada: con suficiente libertad cualquier institución cuadra. Los pagos deben defenderse con evidencia independiente del desenlace.

**Inferir existencia desde posibilidad.** Que una coalición reputacional pudiera sostener el comercio no prueba que hubiera coalición. Cada pieza del mecanismo, desde el canal de información hasta la disposición a castigar, necesita su propia evidencia.

**Olvidar la opción exterior.** Lo que le espera a quien rompe el acuerdo o es expulsado, el valor de $P$, suele decir más que la tentación. Fronteras abiertas, puertos nuevos o minas vecinas lo cambian y, con él, la cooperación.

**Tratar cooperación como sinónimo de bienestar.** Los cárteles cooperan, y también los propietarios que se coordinan para no contratar a un peón huido. Que haya cooperación no dice a quién beneficia.

**Ignorar el error.** Un modelo sin ruido favorece estrategias implacables, que en un mundo con naufragios y cartas perdidas se autodestruyen: una traición aparente, que en realidad fue una carta extraviada, dispara represalias que nadie quería.

## ✅ Autoevaluación y rúbrica

Haz la prueba de explicarle esta clase a alguien que arrienda una pieza sin contrato escrito y quiere saber por qué no lo estafan. Si puedes contestar esto por escrito y con la clase cerrada, se la puedes explicar.

1. ¿Qué se discute entre Greif y Edwards y Ogilvie, y qué no se discute?
2. Da un ejemplo chileno o latinoamericano de caza del ciervo y explica qué solución institucional predices.
3. Deriva la condición $\delta\ge(T-R)/(T-P)$ y explica cada término en palabras.
4. ¿Por qué la ausencia de castigos observados es evidencia ambigua?
5. ¿Qué predicción distingue una guerra por información privada de una guerra por problema de compromiso?
6. ¿Qué aprendes del torneo con errores que no aprenderías del torneo sin ellos?

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Representación del juego | 25 % | Jugadores o información sin definir | Juego completo con pagos ordinales | Pagos defendidos con fuentes independientes del desenlace |
| Condición de sostenibilidad | 20 % | Ausente | Derivada correctamente | Derivada e interpretada con variación histórica |
| Instituciones rivales | 25 % | Ninguna | Dos rivales | Dos rivales en su versión más fuerte |
| Tabla de predicciones | 20 % | Predicciones no observables | Predicciones con fuente | Incluye el resultado que haría abandonar la tesis |
| Simulación mínima | 10 % | No corre | Corre con semilla | Corre con semilla, errores y casos límite |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un equilibrio de Nash es una situación en la que a nadie le conviene cambiar de conducta por su cuenta.
> - En el dilema del prisionero a cada uno le conviene no cooperar, y así terminan peor todos.
> - La «sombra del futuro» es cuánto pesa hoy saber que se van a volver a encontrar.
> - Lo que le espera a quien rompe el trato y se va importa tanto o más que la tentación.
> - Cooperar no es sinónimo de bueno: un cartel también coopera.
>
> **Si te quedas con una sola idea:** un juego bien armado te dice qué ir a buscar en las fuentes, pero no reemplaza haberlo encontrado.
>
> 💡 **Tip:** Antes de decir «dilema del prisionero», revisa si no era simplemente un problema de confianza.
>
> 💡 **Tip:** Las letras T, R, P y S son solo cuatro premios o castigos. Ponles un ejemplo con plata y se vuelve fácil.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press. — Conflicto como interacción con intereses mixtos. Leer las partes sobre negociación y compromiso preguntando qué cuenta como amenaza creíble.
- Olson, M. (1965). *The Logic of Collective Action*. Harvard University Press. — Problema del polizón en grupos grandes. Leer el primer capítulo antes de explicar cualquier rebelión por agravio.
- Hardin, G. (1968). *The tragedy of the commons*. Science. — Formulación célebre y discutida. Leer con la pregunta de qué supone sobre el acceso al recurso.
- Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press. — Respuesta empírica a Hardin. Empezar por los casos de riego y por los principios de diseño.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books. — Torneos de dilemas repetidos. Leer los capítulos sobre el torneo y compararlos con los resultados de la práctica con errores.
- Greif, A. (1993). *Contract enforceability and economic institutions in early trade: The Maghribi traders' coalition*. American Economic Review. — El caso de apertura en su versión original. Leer separando modelo de evidencia documental.
- Edwards, J., Ogilvie, S. (2012). *Contract enforcement, institutions, and social capital: the Maghribi traders reappraised*. Economic History Review. — Reexamen crítico de las fuentes. Leer como ejemplo de auditoría de un modelo histórico.
- Fearon, J. D. (1995). *Rationalist explanations for war*. International Organization. — Guerra como fracaso de negociación. Leer la sección sobre problemas de compromiso con un conflicto latinoamericano en mente.
- Nowak, M. A. (2006). *Five rules for the evolution of cooperation*. Science. — Taxonomía compacta de mecanismos. Usar como lista de hipótesis rivales.
- Press, W. H., Dyson, F. J. (2012). *Iterated Prisoner's Dilemma contains strategies that dominate any evolutionary opponent*. Proceedings of the National Academy of Sciences. — Estrategias extorsivas en el dilema iterado. Leer preguntando qué significa cooperar bajo dominación.
- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Base etnohistórica para pensar turnos, reciprocidad y acceso a recursos en los Andes. Leer el ensayo sobre el control vertical de pisos ecológicos.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C056 · Redes y difusión](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C058 · Ciencia de datos e IA →](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
