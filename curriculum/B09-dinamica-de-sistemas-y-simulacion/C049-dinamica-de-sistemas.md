<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C084 · Estados Unidos y el pronóstico de 2010 para 2010–2020](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C050 · Ecuaciones diferenciales y Euler →](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C049 · Dinámica de sistemas

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el lenguaje de stocks, flujos y bucles es una herramienta de representación bien establecida; que un diagrama concreto describa una sociedad histórica concreta es una hipótesis que la herramienta, por sí sola, no respalda.

![Un tesoro dibujado como una tina: la recaudación entra por la llave, el gasto sale por abajo y el nivel de reservas vuelve sobre la recaudación](../../assets/diagramas/clases/C049.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo escribir un argumento que da vueltas, de esos donde el efecto termina afectando a su propia causa. La herramienta es muy concreta: decir qué se acumula, qué entra, qué sale y en qué unidades. Es la base de todos los modelos del bloque.
>
> **Piénsalo así.** Piensa en una tina. El agua que hay dentro es lo acumulado; la llave es la entrada y el desagüe es la salida. Puedes cerrar la llave a la mitad y la tina seguir llenándose. Mucha discusión sobre deuda y déficit se enreda por no ver esa diferencia.
>
> **Al terminar vas a poder** tomar un argumento histórico con retroalimentación y decidir si se puede convertir en un modelo de cantidades acumuladas y flujos.
<!-- /intro -->

## 🏛️ Caso de apertura

Lee este párrafo. Es **ficticio**, escrito para la clase, pero está construido con el tipo de frases que aparecen en cualquier síntesis de historia fiscal:

> Durante el largo auge, la población de la provincia creció y con ella la base tributaria, de modo que la Corona pudo acumular reservas y mantener el orden. Cuando la tierra disponible se agotó, el excedente por habitante cayó, los ingresos dejaron de cubrir los gastos, las reservas se consumieron y la autoridad perdió la capacidad de sofocar las revueltas, que a su vez destruyeron parte de la capacidad productiva.

El párrafo se entiende sin dificultad y parece contener una teoría completa. Intenta ahora contestar, solo con lo que dice, cinco preguntas. Primera: si la población se hubiese estabilizado antes de agotar la tierra, ¿habría crisis? Segunda: si la Corona hubiese tenido el doble de reservas, ¿la crisis se evita o solo se retrasa? Tercera: después de la destrucción causada por las revueltas, ¿el sistema vuelve a crecer, se queda abajo o sigue cayendo? Cuarta: ¿puede repetirse el ciclo sin ninguna causa nueva? Quinta: ¿qué observación haría falsa la explicación?

No es posible contestar ninguna. El párrafo no dice de qué depende el gasto, ni si el orden es proporcional a las reservas o solo cae cuando se acaban, ni a qué velocidad se recupera la producción. Cada manera de completar esos huecos da una historia distinta, y algunas son opuestas entre sí. Con un gasto proporcional a la población, duplicar las reservas retrasa la crisis. Con un gasto que incluye intereses sobre deuda, puede que las reservas iniciales sean irrelevantes. Con revueltas que reducen la población más que la producción, el excedente por habitante *sube* tras la crisis y el ciclo puede reiniciarse solo.

Peter Turchin abre *Historical Dynamics* (Turchin, 2003) con una preocupación de este tipo: las teorías verbales sobre el auge y la caída de los Estados contienen mecanismos plausibles, pero mientras no se escriben formalmente no se sabe si implican lo que sus autores creen que implican. El ejercicio de formalizar no garantiza acertar. Garantiza algo más modesto y muy útil: que los huecos queden a la vista.

Guarda tus cinco respuestas, o tu imposibilidad de darlas. Al final de la clase tendrás un modelo que contesta las cuatro primeras *condicionalmente a sus supuestos*, y sabrás por qué la quinta sigue siendo la difícil.

## 🎯 Propósito

Vuelve a tus cinco preguntas sin respuesta. No fallaste tú: el párrafo estaba escrito de modo que nadie pudiera contestarlas. Y es un párrafo normal. El Estado recauda para pagar un ejército que le permite recaudar; una ciudad atrae migrantes porque paga bien y deja de pagar bien porque los atrajo. Cuando el efecto vuelve sobre la causa, la prosa puede nombrar el círculo, pero no puede decirte hacia dónde va.

Aquí vas a aprender a escribir ese círculo de otra manera. La dinámica de sistemas te obliga a decir qué se acumula (un tesoro, una población), qué entra y qué sale de cada acumulación, en qué unidades, y por qué camino lo acumulado termina modificando sus propias entradas. Nació en la ingeniería de control y en la gestión industrial, se hizo célebre y polémica en los años setenta, y sigue siendo la gramática básica de casi todo modelo cliodinámico de ciclos largos.

El ejercicio central es humilde: tomar un párrafo de historia, sacarle dos o tres stocks, hacerlos correr década por década con lápiz y después con treinta líneas de código, y anotar cada supuesto que tuviste que inventar para que corriera. Esa lista te va a importar más que el gráfico, porque separa lo que dijo el autor de lo que pusiste tú. Con este primer modelo tosco de ciclo secular trabajarás el resto del bloque.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** stocks, flujos, variables auxiliares y parámetros en un argumento histórico escrito en prosa.
2. **Verificar** la consistencia dimensional de un modelo y detectar ecuaciones que suman cantidades incompatibles.
3. **Determinar** la polaridad de un bucle de retroalimentación contando relaciones negativas, y reconocer los casos en que esa regla no basta.
4. **Traducir** un diagrama de stocks y flujos a ecuaciones en diferencias y simularlo con código propio.
5. **Comprobar** la conservación de cantidades como prueba interna contra errores de programación.
6. **Contrastar** dos estructuras causales que producen trayectorias agregadas parecidas e identificar la observación que las separaría.
7. **Documentar** un modelo con una ficha de supuestos que separe lo afirmado por la fuente, lo tomado de evidencia independiente y lo inventado para poder simular.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)) y funciones logísticas ([C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)). Ayuda haber visto la teoría estructural-demográfica ([C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md)) y los ciclos seculares ([C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md)), de donde proviene el argumento sustantivo del caso. No se requieren ecuaciones diferenciales: llegan en [C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md).

## 🧩 Conceptos clave

**Stock (nivel o variable de estado).** Un stock es lo que hay acumulado en un momento dado: habitantes, pesos en caja, hectáreas cultivadas, soldados en servicio. La prueba más rápida es detener el tiempo con una fotografía: si la cantidad sigue teniendo valor, es un stock, y su unidad no lleva «por año». Por eso la recaudación anual, aunque aparezca en pesos en los libros contables, no es un stock: es pesos *por año*, algo que fluye y no algo que se guarda. La confusión es tan común que explica buena parte de las discusiones sobre deuda pública (la deuda es el stock; el déficit, el flujo que la engorda).

**Flujo.** Un flujo es la velocidad a la que un stock cambia por una vía concreta: nacimientos por año para la población, recaudación por año para el tesoro. Se reconoce porque su unidad es la del stock dividida por tiempo, y se usa así: el cambio del stock en un intervalo es lo que entró menos lo que salió, multiplicado por la duración del intervalo. Cuidado con las frases que suenan a flujo y no lo son. «La legitimidad aumenta la recaudación» no manda nada hacia la legitimidad ni desde ella; dice que una variable influye en la velocidad de otro flujo.

**Variable auxiliar.** Es una cantidad que se calcula en cada instante a partir de los stocks y los parámetros, y que no recuerda nada por sí misma: el excedente por habitante (producción dividida por población), la razón entre reservas y gasto, la densidad. Sirve para ordenar las ecuaciones y darles nombre legible. La prueba es si puedes borrarla reemplazándola por su fórmula sin que ninguna trayectoria cambie; si no puedes, es que guardaba memoria y era en realidad un stock. El «descontento» que persiste años después de que mejoren los salarios es el ejemplo clásico de algo que parece auxiliar y es stock.

**Bucle de retroalimentación.** Imagina que empujas una variable hacia arriba y sigues la cadena de consecuencias hasta que el empujón vuelve a ella. Si vuelve en la misma dirección, tienes un bucle **reforzador** (más población, más nacimientos, más población); si vuelve en la contraria, uno **compensador** (más población, menos excedente por habitante, menos nacimientos). Para clasificarlo se anota el signo de cada eslabón: con un número par de eslabones negativos el bucle refuerza, con uno impar compensa. No lo confundas con dos variables que se mueven juntas por una causa común: podrías dibujar una flecha de ida y otra de vuelta y aun así no habría ningún círculo causal.

**Frontera del modelo.** Es la línea que separa lo que el modelo explica de lo que recibe ya hecho. Lo explicado se llama endógeno y se calcula a partir de los stocks; lo recibido se llama exógeno y se lee de una serie externa o se fija como constante. Un modelo de crisis fiscal que toma el precio internacional del cobre como serie histórica observada no ha explicado las crisis causadas por caídas del cobre; ha explicado cómo respondió el fisco a ellas. Trazar esa línea parece una decisión técnica y es una decisión sobre qué se quiere entender, como verás en la sección chilena y latinoamericana.

**Ficha de supuestos.** Es la hoja que acompaña al modelo y dice, para cada ecuación y cada parámetro, de dónde salió. Cada línea lleva una de tres etiquetas: lo afirmó la fuente, lo respalda evidencia independiente, o lo introduje yo para poder simular. Ninguna línea queda sin etiqueta. Un comentario del tipo «valor razonable» en el código no cuenta, porque no dice razonable según quién ni comparado con qué. La ficha vale más que el gráfico final: te permite, y permite a otra persona, ver cuánto del resultado venía de la historia y cuánto de tus decisiones.

## 📖 Desarrollo

### Origen intelectual: de los inventarios a la historia del mundo

Jay Forrester, ingeniero eléctrico del MIT que había trabajado en servomecanismos y en computación temprana, propuso en *Industrial Dynamics* (Forrester, 1961) que los problemas de una empresa —oscilaciones de inventario, ciclos de contratación y despido— podían deberse a la estructura de sus propias reglas de decisión. La idea era contraintuitiva para la gestión de la época: un fabricante podía sufrir ciclos de producción violentos aunque la demanda de los consumidores fuese casi constante, simplemente porque cada eslabón reaccionaba con retraso a la información que recibía del anterior.

Forrester extendió después el método a la decadencia de los centros urbanos en *Urban Dynamics* (Forrester, 1969) y a la economía mundial. De esa última línea salió el informe al Club de Roma, *The Limits to Growth* (Meadows et al., 1972), que acopló población, capital, recursos, alimentos y contaminación y produjo trayectorias de sobrepaso y colapso durante el siglo XXI. Fue uno de los ejercicios de modelación social más leídos y más atacados del siglo.

Las críticas son parte de lo que debes aprender. William Nordhaus tituló la suya con la acusación central: medición sin datos (Nordhaus, 1973). Su objeción, dirigida al modelo mundial de Forrester, era que relaciones decisivas estaban fijadas sin estimación empírica y que algunas contradecían lo que se sabía sobre ellas. Un grupo de la Universidad de Sussex desmontó el modelo de Meadows pieza por pieza en *Models of Doom* (Cole et al., 1973) y mostró, entre otras cosas, que supuestos distintos sobre el cambio técnico o sobre el tamaño de los recursos alteraban drásticamente el desenlace. La conclusión metodológica sobrevive a la polémica sustantiva: **un modelo de retroalimentación puede ser internamente impecable y depender por completo de tres funciones que alguien dibujó a mano**.

George Richardson reconstruyó la genealogía más larga de estas ideas en *Feedback Thought in Social Science and Systems Theory* (Richardson, 1991), y conviene conocer su distinción entre dos tradiciones: la del servomecanismo, que piensa en bucles causales con acumulaciones y retrasos, y la cibernética, que piensa en comunicación y control mediante información de error. La dinámica de sistemas es hija sobre todo de la primera. La segunda reaparecerá más adelante en esta clase, por una razón chilena.

### La gramática: qué se puede decir y qué no

Un modelo de stocks y flujos tiene una sintaxis pequeña. Para cada stock $X$ se escribe

$$
X_{t+\Delta t}=X_t+\Delta t\left(\sum \text{entradas}_t-\sum \text{salidas}_t\right),
$$

donde $\Delta t$ es el paso de tiempo. Todo lo demás consiste en especificar cómo se calcula cada entrada y cada salida a partir de los stocks, los parámetros y, a lo sumo, algunas series exógenas.

Tres reglas de sintaxis evitan la mayoría de los errores iniciales. La primera es **dimensional**: ambos lados de cada ecuación deben tener la misma unidad. Si la población $N$ se mide en personas y el tesoro $S$ en toneladas de grano, una línea que diga `S = S + N` es un error aunque el programa corra. Hace falta un coeficiente con unidad de toneladas por persona y por año, y en el momento de escribirlo te ves obligado a preguntar cuánto tributa una persona.

La segunda es de **signo y dominio**: los stocks que representan cosas contables no pueden ser negativos. Si una simulación produce una población de −3.000 habitantes, el modelo tiene una salida que no depende del stock que drena. La corrección habitual es hacer que la salida sea proporcional al stock, o limitarla explícitamente, y en ambos casos se está afirmando algo sobre el mundo.

La tercera es de **conservación**: cuando una cantidad pasa de un stock a otro, la misma expresión debe restarse en el primero y sumarse en el segundo. Esta regla regala una prueba automática. Si tu modelo mueve personas entre campo y ciudad sin nacimientos ni muertes, la suma de ambos stocks debe permanecer constante hasta el error de redondeo; si no lo hace, hay un error de programación, y lo has encontrado antes de interpretar nada.

Lo que la sintaxis no permite decir con comodidad es igual de importante. No representa bien la heterogeneidad (dos regiones con historias distintas requieren duplicar stocks), ni las redes de relaciones (quién conoce a quién), ni las decisiones estratégicas de actores que anticipan el modelo, ni los eventos únicos con nombre propio. Para lo primero hay paneles, para lo segundo [C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md), para lo tercero [C057](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md) y para lo cuarto, con frecuencia, historia narrativa.

### Cuatro comportamientos que conviene reconocer

Con muy pocos bucles se obtiene un repertorio de trayectorias. Donella Meadows lo presenta con claridad poco común en *Thinking in Systems* (Meadows, 2008), y John Sterman lo desarrolla como catálogo técnico en *Business Dynamics* (Sterman, 2000). Los cuatro que más aparecen en historia son estos.

**Crecimiento o caída exponencial.** Un solo bucle reforzador dominante. Una deuda cuyos intereses se pagan con más deuda crece así mientras nadie cambie la regla. La firma es una serie que se ve recta en escala logarítmica.

**Búsqueda de meta.** Un solo bucle compensador sin retraso apreciable. Una guarnición que recluta una fracción fija de la diferencia entre su dotación objetivo y su dotación actual se acerca al objetivo cada vez más despacio, sin sobrepasarlo.

**Crecimiento con saturación.** Un bucle reforzador que domina al comienzo y uno compensador que gana peso a medida que el stock crece. Es la curva logística de [C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md), y la forma clásica de una población que llena un territorio.

**Sobrepaso, colapso u oscilación.** Aparece cuando el bucle compensador actúa con retraso, o cuando depende de un segundo stock que se deteriora. La población sigue creciendo mientras hay reservas acumuladas, aunque el flujo de alimentos ya no alcance; cuando las reservas se agotan, el ajuste llega tarde y es brusco. Esta es la familia de los ciclos seculares, y [C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md) se dedica a ella.

Reconocer el repertorio sirve para generar hipótesis y es peligroso para confirmarlas. Que una serie de precios oscile no indica que haya un retraso endógeno: puede oscilar porque el clima oscila. La correspondencia va de la estructura a la conducta con relativa seguridad y de la conducta a la estructura con muy poca, porque muchas estructuras comparten conducta.

### El diagrama del caso

Volvamos al párrafo ficticio de apertura. Una traducción mínima tiene dos stocks: población $N$ (personas) y reservas estatales $S$ (toneladas de grano). El excedente por habitante es auxiliar y cae con $N$ porque la tierra es fija. El orden es auxiliar y depende de $S$. La mortalidad por conflicto es un flujo de salida de $N$ que aumenta cuando el orden cae.

```mermaid
flowchart TD
    N["Stock: población N"] -->|más brazos| P["Auxiliar: producción total"]
    N -->|tierra fija| E["Auxiliar: excedente por habitante"]
    P --> R["Flujo: recaudación"]
    R --> S["Stock: reservas S"]
    S -->|financia| O["Auxiliar: orden"]
    N -->|exige vigilancia| G["Flujo: gasto"]
    G -->|drena| S
    E --> C["Flujo: crecimiento demográfico"]
    C -->|suma| N
    O -->|reduce| V["Flujo: muertes por conflicto"]
    V -->|resta| N
    V -.->|afecta a| P
```

Recorre los bucles. Primero: más población produce más crecimiento vegetativo, que produce más población; es reforzador. Segundo: más población reduce el excedente por habitante, lo que reduce el crecimiento; un eslabón negativo, por tanto compensador. Tercero: más población eleva el gasto, el gasto reduce las reservas, menos reservas reducen el orden, menos orden aumenta las muertes por conflicto y esas muertes reducen la población. Cuenta los eslabones negativos antes de seguir leyendo. Gasto a reservas es negativo, orden a muertes es negativo, muertes a población es negativo; los demás son positivos. Tres negativos: bucle compensador, pero mediado por un stock, lo que le da retraso.

Ese detalle es el corazón del caso. El freno rápido (excedente) actúa en cuanto la población crece. El freno lento (fiscal) no actúa hasta que las reservas se han consumido, y cuando actúa lo hace sobre una población que siguió creciendo mientras tanto. La posibilidad de un ciclo está en esa diferencia de velocidades, aunque todavía no sabemos si *este* modelo cicla.

### Polaridad: la regla de contar signos y sus límites

Contar eslabones negativos es útil y tiene tres límites que un modelador debe conocer.

El primero es que **la polaridad puede depender del estado**. El efecto de la población sobre la recaudación es positivo mientras cada persona adicional produce por encima de la subsistencia y puede volverse negativo cuando produce por debajo, porque entonces consume excedente. Un mismo bucle es reforzador en una región del espacio de estados y compensador en otra.

El segundo es que **la polaridad no dice qué bucle domina**. Un sistema con diez bucles puede conducirse durante un siglo como si tuviera uno solo y cambiar de conducta cuando otro toma el mando. Saber que existe un bucle compensador no autoriza a predecir estabilidad.

El tercero es que **los diagramas causales sin stocks engañan**. Si se dibujan solo flechas con signos, se pierde la diferencia entre influir sobre el nivel e influir sobre la tasa de cambio. «La recaudación aumenta las reservas» es verdad en el sentido de flujo: reducir la recaudación a la mitad no reduce las reservas, solo hace que crezcan más despacio. Muchos razonamientos públicos sobre déficit y deuda cometen exactamente esta confusión, y por eso esta clase insiste en distinguir stocks y flujos antes de dibujar bucles.

### Medición: qué series corresponden a qué símbolos

Traducir a un modelo obliga a preguntar qué serie histórica podría ocupar cada lugar, y la respuesta suele ser incómoda. Para $N$ hay recuentos fiscales, padrones, registros parroquiales y proxies arqueológicos, cada uno con su propio sesgo ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md), [C074](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md)). Para $S$ puede haber libros de caja, pero la «capacidad de gasto movilizable» incluye crédito, prestaciones en trabajo y bienes en poder de intermediarios que no figuran en ellos. Para el orden no hay serie alguna: hay conteos de revueltas, que miden a la vez el desorden y la atención de quien escribe.

De ahí una práctica que conviene adoptar desde la primera clase: distinguir en la ficha de supuestos entre **variables observables**, **variables observables con modelo de medición** y **variables latentes**. Un modelo cuyo mecanismo central pasa por una variable latente sin modelo de medición puede ser valioso para pensar, pero no puede contrastarse, y el texto debe decirlo.

### Validez: qué significa que un modelo «funcione»

Yaman Barlas ordenó las pruebas de validez de los modelos de dinámica de sistemas en una secuencia que sigue siendo referencia (Barlas, 1996). Primero vienen las pruebas de estructura: ¿corresponden las ecuaciones a relaciones conocidas?, ¿son consistentes las unidades?, ¿se comporta el modelo de manera sensata en condiciones extremas? Después, las pruebas de conducta orientadas a la estructura: ¿responde a perturbaciones como la teoría dice que debe responder? Solo al final tiene sentido comparar trayectorias simuladas con series observadas.

El orden importa porque la última prueba es la menos informativa y la más persuasiva. Un gráfico donde la línea simulada acompaña a la línea histórica convence a casi cualquier audiencia, y puede obtenerse ajustando parámetros de un modelo estructuralmente absurdo. [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md) lo demostrará con código.

Las **pruebas de condiciones extremas** merecen atención especial porque no cuestan nada. Pon la población en cero: ¿la recaudación es cero? Pon las reservas en cero: ¿el gasto se detiene, o sigue drenando un tesoro vacío? Pon la tasa de mortalidad por conflicto en cero: ¿reaparece la curva logística que debería? Cada respuesta inesperada es un error o un supuesto que no sabías haber hecho.

### Frontera: qué le pide la cliodinámica actual a esta herramienta

Los modelos cliodinámicos contemporáneos rara vez se presentan con la parafernalia de la dinámica de sistemas clásica; se escriben como ecuaciones diferenciales o en diferencias de dos a cinco variables. Esa parquedad es una reacción deliberada contra los modelos mundiales de cientos de ecuaciones. Con tres variables es posible analizar el sistema entero, barrer sus parámetros y saber qué supuesto produce qué conducta. Con trescientas, el modelo se vuelve tan difícil de entender como el mundo que pretendía aclarar.

La tensión no está resuelta. Un modelo pequeño puede omitir justamente el bucle que importaba. Graham Turner comparó treinta años de series observadas con los escenarios de *The Limits to Growth* y encontró que varias se parecían a la trayectoria de referencia (Turner, 2008); para sus defensores es una señal a favor del modelo, y para sus críticos ilustra que acertar tramos de crecimiento no valida los supuestos que producen el colapso posterior, que es la parte distintiva. Ambas lecturas te serán útiles cuando, en [C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md), revises un pronóstico cliodinámico con fecha.

## 🧮 Ejemplo trabajado

![Población y reservas de Puerto Ejemplo década por década: la tierra se llena en la 2, las reservas alcanzan su máximo en la 5 y se vacían en la 10](../../assets/diagramas/clases/C049-ejemplo.svg)

Vamos a simular a mano el tesoro de Puerto Ejemplo, la ciudad **ficticia** que ya conoces de [B03](../B03-matematicas-para-sistemas-sociales/README.md). Todos los números de esta sección son inventados para que la aritmética sea transparente.

Hay dos stocks: población $N$ en miles de habitantes y reservas $S$ en miles de pesos. El paso es de una década. Las reglas son:

- La población crece 100 (miles) cada década mientras las reservas sean positivas al comienzo de la década, y cae un 20 % en la década que comienza con reservas en cero.
- Cada mil habitantes tributan 3 (miles de pesos) por década mientras $N \le 500$. Por encima de 500, la tierra está ocupada y los habitantes adicionales no tributan nada.
- El gasto en orden público es de 2 (miles de pesos) por década por cada mil habitantes.
- Las reservas no pueden bajar de cero.

Condiciones iniciales: $N_0=300$, $S_0=200$.

**Paso 1. Comprobar unidades.** La recaudación es (miles de pesos por década por mil habitantes) por (miles de habitantes), es decir, miles de pesos por década. El gasto tiene la misma forma. Ambos pueden restarse y el resultado puede sumarse a $S$ tras multiplicar por un paso de una década. La regla demográfica de crecimiento tiene unidad de miles de habitantes por década. Todo encaja.

**Paso 2. Escribir las ecuaciones.** La recaudación es $R_t=3\min(N_t,500)$ y el gasto es $G_t=2N_t$. Entonces

$$
S_{t+1}=\max\left(0,\;S_t+R_t-G_t\right),
$$

y

$$
N_{t+1}=\begin{cases}N_t+100 & \text{si } S_t>0,\\ 0{,}8\,N_t & \text{si } S_t=0.\end{cases}
$$

**Paso 3. Buscar el punto de quiebre antes de simular.** El saldo por década es $3\min(N,500)-2N$. Para $N\le 500$ es $N$, positivo: el tesoro crece. Para $N>500$ es $1500-2N$, que es positivo hasta $N=750$ y negativo después. Ya sabemos algo que el párrafo verbal no decía: **el tesoro no empieza a caer cuando se agota la tierra, sino bastante después**. Entre 500 y 750 habitantes el excedente por habitante baja y las reservas siguen subiendo.

**Paso 4. Iterar.** Aplicamos las reglas década por década.

| Década $t$ | $N_t$ | $S_t$ | $R_t$ | $G_t$ | Saldo |
|---|---|---|---|---|---|
| 0 | 300 | 200 | 900 | 600 | +300 |
| 1 | 400 | 500 | 1200 | 800 | +400 |
| 2 | 500 | 900 | 1500 | 1000 | +500 |
| 3 | 600 | 1400 | 1500 | 1200 | +300 |
| 4 | 700 | 1700 | 1500 | 1400 | +100 |
| 5 | 800 | 1800 | 1500 | 1600 | −100 |
| 6 | 900 | 1700 | 1500 | 1800 | −300 |
| 7 | 1000 | 1400 | 1500 | 2000 | −500 |
| 8 | 1100 | 900 | 1500 | 2200 | −700 |
| 9 | 1200 | 200 | 1500 | 2400 | −900 |
| 10 | 1300 | 0 | 1500 | 2600 | el tesoro está vacío |
| 11 | 1040 | 0 | 1500 | 2080 | sigue vacío |
| 12 | 832 | 0 | 1500 | 1664 | sigue vacío |
| 13 | 665,6 | 0 | 1500 | 1331 | +169 |
| 14 | 532,5 | 169 | 1500 | 1065 | +435 |

**Paso 5. Leer la trayectoria.** Hay cuatro fases reconocibles. De la década 0 a la 2, expansión con excedente por habitante constante. De la 3 a la 4, la tierra está llena pero el tesoro sigue creciendo: un observador que mirase solo las cuentas fiscales diría que todo va bien. De la 5 a la 9, las reservas caen mientras la población sigue subiendo, sostenida por lo acumulado. De la 10 a la 13, con el tesoro vacío, la población se contrae hasta que el saldo vuelve a ser positivo, y en la década 14 comienza otra vez la acumulación. El modelo produce un ciclo sin ninguna causa externa.

**Paso 6. Contestar las preguntas de apertura.** Si la población se hubiese estabilizado por debajo de 750, no habría crisis: el saldo sería positivo para siempre. Si las reservas iniciales hubiesen sido el doble, $S_0=400$, cada valor de $S_t$ hasta el agotamiento subiría en 200: el tesoro llegaría a la década 9 con 400, insuficientes para cubrir el déficit de 900 de esa década, y la crisis comenzaría igualmente en la 10. Haría falta $S_0>900$ para llegar a la década 10 con algo en caja y retrasarla. Tras la contracción, el sistema vuelve a crecer, pero eso se debe enteramente a que supusimos que la caída demográfica no destruye capacidad productiva.

**Paso 7. Anotar qué inventamos.** El umbral de 500, la contracción del 20 %, el crecimiento aditivo de 100 por década y el hecho de que la población reaccione a $S=0$ y no a $S$ pequeño son todos supuestos introducidos para poder simular. Ninguno estaba en el párrafo. El ciclo depende de ellos, y esa frase es la primera línea de la ficha de supuestos.

## 💻 Práctica en código

El programa siguiente implementa una versión continua en sus reglas (sin interruptores) del mismo argumento y añade dos pruebas que debes incorporar como hábito: una de condiciones extremas y una de conservación. Los parámetros son **sintéticos** y solo usa la biblioteca estándar.

```python
def simular(N0=0.3, S0=0.2, anios=600, dt=0.25, r=0.02, muerte=0.04,
            tributo=1.0, gasto=0.55, devolver_cuentas=False):
    N, S = N0, S0
    ingresos = egresos = 0.0
    serie = []
    pasos = int(anios / dt)
    for i in range(pasos + 1):
        serie.append((i * dt, N, S))
        excedente = max(0.0, 1.0 - N)
        orden = S / (S + 0.05)
        R = tributo * N * excedente
        G = min(gasto * N * N, R + S / dt)
        dN = r * N * (0.3 + excedente) - muerte * N * (1 - orden)
        S_nuevo = S + dt * (R - G)
        ingresos += dt * R
        egresos += dt * G
        N, S = max(0.0, N + dt * dN), S_nuevo
    if devolver_cuentas:
        return serie, ingresos, egresos, S
    return serie

# 1. Trayectoria base
serie = simular()
print("anio   poblacion  reservas")
for t, N, S in serie[::4 * 40]:
    print(f"{t:5.0f}  {N:8.3f}  {S:8.3f}")

# 2. Prueba de conservacion: S_final = S0 + ingresos - egresos
_, ing, egr, Sfin = simular(devolver_cuentas=True)
print("\nerror de conservacion:", abs(Sfin - (0.2 + ing - egr)))

# 3. Condiciones extremas
vacio = simular(N0=0.0, S0=0.0, anios=50)
print("sin gente, poblacion final:", vacio[-1][1], "reservas:", vacio[-1][2])
minimo = min(S for _, _, S in simular(S0=0.0, anios=300))
print("reserva minima partiendo de cero >= 0:", minimo >= -1e-12)

# 4. Que cambia al duplicar la reserva inicial
def primer_pico(s):
    valores = [N for _, N, _ in s]
    k = valores.index(max(valores))
    return s[k][0], valores[k]

for S0 in (0.2, 0.4, 0.8):
    t, N = primer_pico(simular(S0=S0))
    print(f"S0={S0:.1f}: maximo de poblacion {N:.3f} en el anio {t:.0f}")
```

Lee la salida en cuatro tiempos. La tabla inicial muestra si, con estos parámetros, la población sube, se estanca o retrocede; fíjate en qué hacen las reservas en los mismos años y en cuál de los dos stocks gira primero. El error de conservación debe ser del orden del redondeo de coma flotante: si cambias la línea de `S_nuevo` y olvidas cambiar la contabilidad, ese número se disparará y te avisará. Las dos pruebas extremas verifican que de la nada no sale gente ni dinero y que el tesoro no se vuelve negativo, gracias al `min` que acota el gasto. El último bloque contesta la segunda pregunta de apertura para este modelo.

Tres modificaciones valen la pena. Primera: elimina la cota `R + S / dt` del gasto y observa qué prueba falla. Segunda: haz `muerte=0` y comprueba que la población se comporta como un crecimiento que se frena sin caer. Tercera: sustituye `orden` por una función que valga 1 hasta que $S$ baje de 0,01 y 0 después, y compara; habrás pasado de un freno suave a un interruptor, que es lo que hacía el ejemplo a mano, y verás cuánto de la forma del ciclo dependía de esa elección.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es de naturaleza matemática: un sistema con acumulaciones y retroalimentación puede producir sobrepaso, contracción y oscilación sin que nadie lo empuje desde fuera, solo por sus reglas internas. No hace falta creerle a nadie; el ejemplo trabajado lo demuestra con aritmética de primaria, y cualquiera puede repetirlo. Casi igual de firme es que la intuición humana anticipa mal esas conductas, algo que la literatura experimental de la propia dinámica de sistemas documenta y que verás en [C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md).

Algo menos sólido, aunque razonable, es que escribir un argumento histórico como stocks y flujos mejore la discusión sobre él. La razón es la experiencia acumulada en varios campos: la formalización obliga a decir los supuestos, deja ver inconsistencias y produce predicciones secundarias que se pueden revisar. Lo que falta es una evaluación controlada que muestre que quienes modelan acierten más que quienes no lo hacen; se trata de una confianza basada en práctica, no en experimento.

Donde sí hay disputa es en cuánto se puede inferir sobre el pasado con modelos agregados. Quienes los defienden señalan que los patrones de larga duración que se repiten piden mecanismos internos. Quienes los critican responden que esa repetición se establece con periodizaciones discutibles ([C003](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md)) y que un modelo con suficientes funciones libres reproduce casi cualquier curva. El debate sobre *The Limits to Growth* es la versión mejor documentada de esa pelea, y no terminó con un vencedor limpio.

Y hay cosas que la evidencia no respalda. Un modelo pequeño de stocks y flujos no puede, por sí solo, pronosticar crisis sociales con fecha: es sensible a sus supuestos estructurales, sus variables centrales suelen ser latentes y las series disponibles son cortas frente a los períodos que se quieren explicar. Tampoco prueba que existan los bucles el hecho de dibujarlos, ni que una sociedad «sea» un sistema de stocks y flujos, ni que lo que queda fuera de la frontera carezca de peso causal: un terremoto, una invasión o la decisión de un ministro pueden dominar un episodio que el modelo atribuiría a la estructura.

## 🌎 Desde Chile y América Latina

América Latina ocupa un lugar propio en la historia de esta herramienta, por dos episodios que todo estudiante del programa debería conocer.

El primero es la respuesta de la Fundación Bariloche a *The Limits to Growth*. Un equipo encabezado por Amílcar Herrera construyó un modelo mundial alternativo, publicado en inglés como *Catastrophe or New Society? A Latin American World Model* (Herrera et al., 1976). La crítica de fondo era política y metodológica a la vez: el modelo del MIT tomaba como dado el orden distributivo existente y preguntaba cuándo chocaría con límites físicos; el modelo de Bariloche tomaba como objetivo la satisfacción de necesidades básicas y preguntaba qué organización social la haría posible. Para esta clase, la lección es que **la frontera del modelo y la elección de qué es endógeno contienen una teoría social**, aunque se presenten como decisiones técnicas. Dos equipos competentes, con la misma gramática, produjeron mundos distintos porque trazaron esa línea en lugares distintos.

El segundo es chileno. Entre 1971 y 1973, el gobierno de Salvador Allende desarrolló con la asesoría del cibernetista británico Stafford Beer el proyecto Cybersyn, un sistema de información y control para la economía estatizada que incluía, entre sus componentes, un simulador económico. Eden Medina reconstruyó su historia en *Cybernetic Revolutionaries* (Medina, 2011). Beer pertenecía a la tradición cibernética, la segunda de las dos que distinguía Richardson, y había expuesto sus ideas sobre organizaciones viables en *Brain of the Firm* (Beer, 1972). El caso es instructivo por lo que no funcionó tanto como por lo que sí: los datos dependían de [indicadores anotados en papel, retecleados y enviados por télex](https://en.wikipedia.org/wiki/Project_Cybersyn), con modelos de fábrica lentos de construir, el simulador nunca alcanzó la madurez prevista y el sistema político cambió más rápido que cualquier modelo de él. Es un recordatorio concreto de que la distancia entre un diagrama de control y una sociedad en conflicto no se cierra con capacidad de cómputo.

Para un proyecto de modelación sobre Chile hoy hay un punto de partida material: la compilación de estadísticas históricas de José Díaz, Rolf Lüders y Gert Wagner, *Chile 1810-2010: la República en cifras* (Díaz et al., 2016), reúne series largas de población, producción, comercio, precios y cuentas fiscales. Antes de conectar cualquiera de ellas a un stock, revisa tres cosas: si la serie es un stock o un flujo, si está en unidades nominales o reales y si el territorio al que se refiere cambió en el período. La incorporación de las provincias salitreras tras la Guerra del Pacífico y la ocupación de la Araucanía alteran a la vez población, tierra y base fiscal; un modelo con «tierra fija» aplicado sin más al Chile del siglo XIX tendría un supuesto falso en su primera línea.

Hay además una cuestión de vocabulario que se ve mejor con un caso. En un modelo, la ocupación de la Araucanía podría aparecer como un aumento exógeno del parámetro de tierra disponible. Esa línea de código describiría como dotación lo que fue un proceso de conquista y despojo de territorio mapuche. La ficha de supuestos es el lugar para decirlo, y [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) discute por qué no es un asunto de estilo.

## 🛠️ Taller y ejercicios

**Taller: traduce un párrafo.** Busca en un libro de historia que tengas a mano un pasaje de ocho a quince líneas donde algo se muerda la cola (impuestos, población, ejército o legitimidad). Dibújalo con dos o tres stocks, sus flujos y el signo de cada bucle. Escribe las ecuaciones en diferencias con sus unidades y pásalas a un programa de no más de cincuenta líneas, con una prueba de conservación y dos de condiciones extremas. Arma la ficha de supuestos con sus tres etiquetas y cierra con media página titulada «Lo que el autor dijo y mi modelo no dice». Déjalo reposar un día y reléelo buscando un supuesto que se te haya pasado sin etiquetar. Si lo haces con otras personas, intercambien modelos: el supuesto invisible se ve mucho mejor en trabajo ajeno.

**Ejercicio 1 (básico).** Clasifica como stock, flujo, auxiliar o parámetro: (a) soldados en servicio; (b) deserciones por mes; (c) soldados por cada mil habitantes; (d) toneladas de grano que consume un soldado al año.

<details>
<summary>Solución</summary>

(a) Stock, en personas. (b) Flujo de salida del stock anterior, en personas por mes. (c) Auxiliar: se calcula en cada instante dividiendo dos stocks y no tiene memoria propia. (d) Parámetro, con unidad de toneladas por persona y por año; multiplicado por el stock (a) da un flujo de salida de un stock de grano. Si el consumo por soldado dependiera del precio, dejaría de ser parámetro y pasaría a auxiliar.

</details>

**Ejercicio 2 (básico-intermedio).** Determina la polaridad del bucle: más impuestos reducen el salario real; menos salario real aumenta las revueltas; más revueltas aumentan el gasto militar; más gasto militar aumenta los impuestos.

<details>
<summary>Solución</summary>

Los eslabones son: impuestos a salario real, negativo; salario real a revueltas, negativo; revueltas a gasto militar, positivo; gasto militar a impuestos, positivo. Hay dos eslabones negativos, un número par, de modo que el bucle es reforzador: un aumento inicial de impuestos tiende a producir más impuestos. Obsérvese que existe probablemente otro bucle, omitido, por el cual el gasto militar reduce las revueltas; ese sería compensador, y la conducta del sistema dependería de cuál domine.

</details>

**Ejercicio 3 (intermedio).** En el modelo de Puerto Ejemplo, cambia la regla de gasto a $G_t=1{,}5\,N_t$ y deja el resto igual. ¿Por encima de qué población se vuelve negativo el saldo? Calcula $S_t$ hasta $t=5$.

<details>
<summary>Solución</summary>

Para $N>500$ el saldo es $1500-1{,}5N$, que se anula en $N=1000$. Partiendo de $N_0=300$, $S_0=200$, los saldos son: $t=0$, $900-450=450$, así que $S_1=650$; $t=1$, $1200-600=600$, así que $S_2=1250$; $t=2$, $1500-750=750$, así que $S_3=2000$; $t=3$, $1500-900=600$, así que $S_4=2600$; $t=4$, $1500-1050=450$, así que $S_5=3050$. Abaratar el orden público desplaza el umbral de crisis de 750 a 1.000 habitantes y aumenta mucho lo acumulado antes de llegar a él.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un colega presenta un modelo de migración campo-ciudad sin nacimientos ni muertes. Tras cien pasos, la población total pasó de 1.000.000 a 1.043.000. Propón dos errores de programación que podrían causarlo y la prueba que los habría detectado.

<details>
<summary>Solución</summary>

Primero: el flujo se resta del campo calculándolo con la población rural antigua y se suma a la ciudad calculándolo después de haber actualizado otra variable, de modo que las dos expresiones ya no son iguales. Segundo: un `max(0, rural)` impide que el campo sea negativo, pero el flujo completo se sigue sumando a la ciudad, con lo que se crean personas cada vez que la cota actúa. Ambos se detectan afirmando en cada paso que `rural + urbana` es igual al total inicial dentro de una tolerancia. La corrección del segundo consiste en acotar el flujo antes de aplicarlo a ambos stocks.

</details>

**Ejercicio 5 (avanzado).** Dos modelos explican una caída de reservas estatales. En el modelo A, la causa es el crecimiento endógeno de la población por encima del umbral fiscal. En el modelo B, la población es constante y la causa es un aumento exógeno y gradual del precio de los pertrechos militares. Ambos reproducen la misma serie de reservas. Indica dos observaciones que permitirían separarlos y una manera en que la separación podría fallar.

<details>
<summary>Solución</summary>

Primera observación: la trayectoria de la población; A exige que crezca antes y durante la caída de reservas y B no. Segunda: la composición del gasto; B predice que sube el costo por soldado con dotación estable y A predice que sube la dotación o el gasto en orden interno con costo unitario estable. La separación podría fallar si la serie de población se hubiese construido a partir de la recaudación, como ocurre con algunas estimaciones basadas en registros tributarios: en ese caso la observación que debía discriminar contiene la variable que se quería explicar.

</details>

## ⚠️ Errores frecuentes

**Dibujar bucles sin stocks.** Un diagrama de flechas con signos no distingue entre cambiar un nivel y cambiar una velocidad. El síntoma es una frase como «bajar el déficit reduce la deuda», falsa mientras el déficit siga siendo positivo.

**Meter la conclusión en una función.** Si se define la mortalidad por conflicto como una función que se dispara exactamente en el año de la revuelta conocida, el modelo «predice» la revuelta por construcción. Toda función elegida después de mirar la serie objetivo debe figurar así en la ficha de supuestos.

**Ampliar el modelo ante cada objeción.** Cada vez que alguien señala un factor omitido es tentador añadir un stock. El resultado es un modelo que nadie puede analizar. La respuesta disciplinada es preguntar si el factor cambia la conducta cualitativa; si no la cambia, se anota en la frontera y se deja fuera.

**Confundir el paso de tiempo con un detalle.** En el ejemplo a mano el paso era una década, y parte de la brusquedad de la caída viene de ahí. Con pasos grandes, un modelo puede oscilar por razones puramente aritméticas. [C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) muestra cómo comprobarlo.

**Tratar variables latentes como observadas.** Escribir `orden` en el código no crea una medición del orden. Si el argumento depende de esa variable, el texto debe decir con qué se la contrastaría o admitir que no se la contrasta.

**Presentar la corrida favorita.** Un modelo con seis parámetros produce conductas distintas en distintas regiones. Mostrar solo la combinación que da el ciclo esperado es seleccionar resultados. Lo mínimo es informar en qué fracción del rango razonable aparece esa conducta, algo que se aprende a hacer en [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md).

## ✅ Autoevaluación y rúbrica

Imagina que le explicas Puerto Ejemplo a alguien que solo ha leído las cuentas del tesoro y está convencido de que todo iba bien. Con eso en la cabeza, contesta sin volver atrás:

1. ¿Por qué reducir a la mitad la recaudación no reduce a la mitad las reservas?
2. En el ejemplo de Puerto Ejemplo, ¿por qué el tesoro sigue creciendo dos décadas después de agotada la tierra, y qué implica eso para quien busca señales de crisis en las cuentas fiscales?
3. ¿Qué puede deducirse de la polaridad de un bucle y qué no?
4. Enuncia tres pruebas de condiciones extremas para un modelo de ejército y abastecimiento.
5. ¿Qué objetaba la crítica de Nordhaus y en qué se parece a la función de la ficha de supuestos?
6. ¿Qué decisión de frontera separaba al modelo de Bariloche del modelo del MIT?

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Identificación de stocks y flujos | 25 % | Mezcla niveles y tasas | Clasificación correcta con unidades | Señala además qué stocks son latentes |
| Análisis de bucles | 20 % | Flechas sin polaridad | Polaridad correcta de cada bucle | Indica cuándo cambia la dominancia |
| Implementación y pruebas | 25 % | El código no corre o no tiene pruebas | Corre con conservación y extremos | Las pruebas atraparon un error documentado |
| Ficha de supuestos | 20 % | Incompleta o sin etiquetas | Toda ecuación etiquetada | Ordena los supuestos por su efecto sobre la conclusión |
| Lectura histórica | 10 % | Atribuye el modelo al autor | Separa texto y modelo | Identifica qué se perdió en la traducción |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un stock es lo que se acumula: gente, plata en caja, soldados.
> - Un flujo es la velocidad con que ese stock sube o baja.
> - Un bucle es un camino por el que el efecto vuelve sobre la causa.
> - Bajar el déficit no baja la deuda mientras siga habiendo déficit.
> - Ponerle nombre a una variable en el código no significa que la hayas medido.
>
> **Si te quedas con una sola idea:** antes de opinar sobre un sistema, distingue lo que se acumula de lo que fluye.
>
> 💡 **Tip:** Ante cada cantidad, hazte la prueba de la foto: si detienes el tiempo, ¿sigue teniendo un valor? Si sí, es stock.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Forrester, J. W. (1961). *Industrial Dynamics*. MIT Press. — Texto fundacional. Leer los primeros capítulos preguntando qué problema empresarial se atribuye a la estructura y no a causas externas.
- Forrester, J. W. (1969). *Urban Dynamics*. MIT Press. — Primera extensión ambiciosa a un problema social. Útil para observar cuántas relaciones se fijan por juicio.
- Meadows, D. H., Meadows, D. L., Randers, J., Behrens, W. W. (1972). *The Limits to Growth*. Universe Books. — El modelo mundial más influyente. Leer la presentación de los escenarios distinguiendo supuestos de resultados.
- Nordhaus, W. D. (1973). *World Dynamics: Measurement Without Data*. The Economic Journal. — La crítica económica central a los modelos mundiales. Leer como modelo de informe de arbitraje.
- Cole, H. S. D., Freeman, C., Jahoda, M., Pavitt, K. (1973). *Models of Doom: A Critique of The Limits to Growth*. Universe Books. — Auditoría colectiva, subsistema por subsistema. Muy útil para preparar el taller.
- Richardson, G. P. (1991). *Feedback Thought in Social Science and Systems Theory*. University of Pennsylvania Press. — Historia intelectual del concepto de retroalimentación. Empezar por la distinción entre la tradición del servomecanismo y la cibernética.
- Sterman, J. D. (2000). *Business Dynamics: Systems Thinking and Modeling for a Complex World*. Irwin/McGraw-Hill. — Manual de referencia. Consultar los capítulos sobre stocks y flujos y sobre pruebas de modelos.
- Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green. — La introducción más accesible. Buena primera lectura antes del taller.
- Barlas, Y. (1996). *Formal aspects of model validity and validation in system dynamics*. System Dynamics Review. — Ordena las pruebas de validez. Leer preguntando cuáles pueden aplicarse sin ninguna serie histórica.
- Turchin, P. (2003). *Historical Dynamics: Why States Rise and Fall*. Princeton University Press. — Formalización cliodinámica de teorías del Estado. Leer el planteamiento inicial sobre por qué modelar.
- Turner, G. M. (2008). *A comparison of The Limits to Growth with 30 years of reality*. Global Environmental Change. — Contraste retrospectivo. Leer preguntando qué parte del modelo queda efectivamente a prueba.
- Herrera, A. O., Scolnik, H. D., Chichilnisky, G., et al. (1976). *Catastrophe or New Society? A Latin American World Model*. International Development Research Centre. — Respuesta latinoamericana al modelo del MIT. Leer qué variables pasan de exógenas a endógenas.
- Medina, E. (2011). *Cybernetic Revolutionaries: Technology and Politics in Allende's Chile*. MIT Press. — Historia del proyecto Cybersyn. Leer atendiendo a la calidad y al retraso de los datos.
- Beer, S. (1972). *Brain of the Firm*. Allen Lane. — Base cibernética del diseño chileno. Lectura complementaria.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Series históricas chilenas para proyectos de modelación. Revisar la documentación de cada serie antes de usarla.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C084 · Estados Unidos y el pronóstico de 2010 para 2010–2020](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C050 · Ecuaciones diferenciales y Euler →](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
