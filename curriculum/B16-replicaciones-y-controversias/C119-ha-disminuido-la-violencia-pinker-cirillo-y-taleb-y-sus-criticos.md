<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C118 · El gran nivelador: ¿solo la catástrofe reduce la desigualdad?](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C120 · Complejidad social en una dimensión: el componente principal de Seshat →](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
<!-- /nav -->

# C119 · ¿Ha disminuido la violencia? Pinker, Cirillo y Taleb y sus críticos

> **Bloque:** [B16 · Replicaciones y controversias](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — el descenso del homicidio en Europa occidental a lo largo de siglos tiene apoyo sólido, mientras que la existencia de una tendencia descendente en el riesgo de guerras muy grandes no puede establecerse con las series disponibles.

![Cuatro afirmaciones distintas se esconden bajo «la violencia ha disminuido», cada una con sus fuentes y con un grado de apoyo diferente](../../assets/diagramas/clases/C119.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una discusión grande: ¿el mundo se ha vuelto menos violento? Pinker dice que sí; Cirillo y Taleb responden que, cuando unos pocos eventos gigantes concentran gran parte de las muertes, unas décadas de calma dicen muy poco. La clase te enseña a ordenar ese debate.
>
> **Piénsalo así.** Piensa en alguien que lleva muchos años manejando sin chocar y concluye que ya no hay riesgo. Para los topones chicos su historial sirve. Para el accidente muy grave y muy raro, esos años limpios informan bastante menos de lo que parece.
>
> **Al terminar vas a poder** separar la frase «la violencia ha disminuido» en afirmaciones comprobables y explicar por qué los eventos raros y enormes complican hablar de tendencias.
<!-- /intro -->

## 🏛️ Caso de apertura

Sitúate en el papel de árbitro de una sola figura. El eje horizontal va de comienzos del siglo XIX a comienzos del XXI. El eje vertical muestra muertes en guerras interestatales. Hay muchas barras pequeñas, algunas medianas, dos colosales en la primera mitad del siglo XX y, después de 1945, un tramo de varias décadas sin nada comparable. El autor del manuscrito escribe bajo la figura: «el sistema internacional se ha vuelto estructuralmente más pacífico».

La figura parece decirlo. Pero considera un experimento mental. Toma las mismas barras y permuta sus fechas al azar. En algunas permutaciones las dos guerras gigantes quedarán en el siglo XIX y la figura sugerirá un siglo XX sorprendentemente tranquilo; en otras quedarán separadas por cien años. **Si la impresión de tendencia depende de dónde caen dos observaciones, el tamaño muestral relevante para la afirmación es mucho más parecido a dos que al número de guerras.**

Esta es la intuición que Aaron Clauset convirtió en un análisis formal. Con 95 guerras interestatales entre 1823 y 2003, ajustó modelos en los que el inicio y la severidad de las guerras siguen procesos sin cambio de régimen y preguntó con qué frecuencia esos modelos producen largas paces como la posterior a 1945. Su conclusión es que la paz de posguerra no es estadísticamente inusual bajo esos modelos, y que tendría que prolongarse del orden de otros 100 a 140 años para que pudiera considerarse evidencia sólida de un cambio en el proceso generador (Clauset, 2018).

Ahora la contrapregunta, que un buen árbitro también debe hacer. Supón que después de 1945 sí cambió algo fundamental: armas nucleares, integración económica, normas contra la conquista territorial. ¿Qué habrían mostrado estos métodos en 1975, en 2003 o en 2025? Lo mismo: «no puede distinguirse del azar». Una prueba con muy poca potencia no rechaza la hipótesis nula ni cuando es falsa. Bear Braumoeller insistió en que el problema debe plantearse con pruebas diseñadas para estas distribuciones y, con su propio análisis, rechazó la idea de un declive general de la guerra: la tasa de inicio de conflictos y su escalamiento no muestran, a su juicio, la caída que la tesis requiere, aunque sí identifica períodos en que el orden internacional modifica la conflictividad (Braumoeller, 2019).

El manuscrito, por tanto, no puede publicarse con esa frase. Tampoco con la frase opuesta. Esta clase trata de encontrar la frase que sí se puede publicar.

## 🎯 Propósito

¿Cuál es esa frase? Para encontrarla hay que entender primero por qué dos personas competentes pueden mirar la misma figura y leer cosas opuestas. De un lado está Steven Pinker, que en *The Better Angels of Our Nature*, un libro de unas ochocientas páginas, defendió que la violencia, en casi todas sus formas y medida en relación con la población, ha disminuido de manera profunda a escala de milenios, de siglos y de décadas (Pinker, 2011). Del otro, Pasquale Cirillo y Nassim Nicholas Taleb contestaron que, cuando unas pocas guerras concentran una parte enorme de los muertos, unas décadas sin una guerra gigantesca no informan casi nada sobre el riesgo de que ocurra (Cirillo y Taleb, 2016). Alrededor discuten historiadores, criminólogos, politólogos, antropólogos y médicos, sobre denominadores, fuentes, mecanismos y hasta sobre qué llamar violencia.

No vas a necesitar elegir un bando. Vas a aprender a partir la frase «la violencia ha disminuido» en afirmaciones que se pueden revisar una por una, a calcular con una calculadora cuán sorprendente es una racha de paz en un mundo donde nada ha cambiado y, después, a hacerle la misma pregunta incómoda al escéptico: ¿habría notado su prueba un cambio de verdad?

La misma herramienta sirve para epidemias, hambrunas o quiebras de Estados, donde dos o tres episodios pueden decidir el promedio de un siglo. Y te protege de confundir dos frases que suenan casi igual y no lo son: «no hay evidencia suficiente de que haya bajado» y «hay evidencia de que no ha bajado».

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** la tesis del declive en al menos cuatro proposiciones con unidades, denominadores y escalas temporales propias.
2. **Calcular** tasas de mortalidad violenta con denominadores alternativos e interpretar sus divergencias.
3. **Explicar** la relación entre el índice de cola de una ley de potencia y la existencia de media y varianza.
4. **Simular** rachas sin guerras grandes bajo un proceso estacionario y estimar su probabilidad.
5. **Distinguir** tendencia en la frecuencia de inicio, en la severidad condicional y en la letalidad dada una herida.
6. **Evaluar** la comparabilidad entre evidencia arqueológica, etnográfica, judicial y estatal.
7. **Redactar** un dictamen de arbitraje que separe potencia estadística, medición y mecanismo.

**Prerrequisitos:** leyes de potencia, colas pesadas y escalamiento ([C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md)), procesos estocásticos ([C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md)), medir la guerra ([C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md)) y la distribución de tamaños de las guerras ([C103](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md)). Esas clases enseñan las herramientas; aquí se usan para arbitrar una controversia.

## 🧩 Conceptos clave

**Tasa per cápita.** Es contar muertes en proporción a cuánta gente podía morir. Cien homicidios al año son una tragedia enorme en un pueblo de diez mil habitantes y una cifra baja en una ciudad de diez millones, por eso se suele hablar de muertes por 100.000 habitantes y por año. Toda tasa esconde tres decisiones: qué muertes van arriba, qué población va abajo y en qué periodo. Fíjate sobre todo en la de abajo: si divides los muertos de una guerra local por la población mundial, un conflicto que mató a la décima parte de una región aparece minúsculo.

**Distribución de cola pesada.** Es una forma de repartirse los tamaños en la que unos pocos casos gigantes se llevan gran parte del total. Contrasta dos experimentos. Mete en un estadio a la persona más alta del mundo: la estatura media ni se mueve. Mete a la persona más rica del mundo: el patrimonio medio se dispara. La estatura tiene cola liviana y la riqueza, pesada, y las guerras se parecen a la riqueza. El modelo típico es la ley de potencia, $P(S>s)\propto s^{-\alpha}$, que dice que la proporción de guerras mayores que un tamaño $s$ cae despacio a medida que $s$ crece. El número $\alpha$ regula cuán despacio: si es 1 o menos, el promedio teórico es infinito, y si es 2 o menos, lo es la varianza (la medida habitual de dispersión).

**Potencia estadística.** Es la capacidad de una prueba para darse cuenta de algo que sí está ahí. Piensa en un detector de humo que suena en uno de cada diez incendios: que esté callado no te tranquiliza. Se calcula inventando datos en los que el efecto existe y contando cuántas veces la prueba lo encuentra. Por eso un valor $p$ de 0,40 («no significativo») salido de un diseño con potencia 0,10 casi no es evidencia de que no haya efecto.

**Letalidad condicional.** Es la proporción de quienes caen heridos o enfermos en una guerra que termina muriendo. Importa porque puede cambiar sin que cambie la violencia. Imagina dos batallas con la misma cantidad de heridos, una sin antibióticos y otra con antibióticos, transfusiones y evacuación en helicóptero: la segunda tendrá muchos menos muertos, y nadie diría que quienes dispararon eran más pacíficos.

**Violencia directa e indirecta.** Muerte directa es la que causa el acto violento: la bala, la bomba. Muerte indirecta es la de quien muere de hambre, de disentería o por un hospital que dejó de funcionar a causa del conflicto. La segunda es mucho más difícil de contar, porque exige estimar cuánta gente habría muerto igual sin guerra. Cuando leas «muertes en batalla», recuerda que hay guerras en las que la mayoría murió lejos de cualquier batalla.

**Proceso estacionario.** Es uno cuyas reglas no cambian con el tiempo, aunque sus resultados suban y bajen. Un dado honesto es estacionario: puedes pasar veinte tiros sin un seis y el dado sigue siendo el mismo. La pregunta de esta clase es si la paz posterior a 1945 se parece a esos veinte tiros o a haber cambiado de dado. Para ver un caso claro de lo segundo, piensa en la viruela: se vacunó, se erradicó y ninguna racha de suerte explica que haya desaparecido.

## 📖 Desarrollo

### Origen intelectual: de Richardson a Pinker

La pregunta cuantitativa por la guerra tiene un fundador claro. Lewis Fry Richardson, físico, meteorólogo y cuáquero, reunió durante años un catálogo de conflictos letales y lo analizó en una obra publicada póstumamente, *Statistics of Deadly Quarrels* (Richardson, 1960). Dos de sus hallazgos estructuran todavía el debate: que los inicios de guerra se parecen bastante a un proceso de Poisson (así se llama a lo que ocurre sin calendario ni memoria, como los rayos sobre una ciudad: hay una frecuencia media, pero que acabe de caer uno no adelanta ni atrasa el siguiente), y que los tamaños de las guerras siguen una distribución extraordinariamente asimétrica, aproximable por una ley de potencia.

Por otro camino, la historia del delito había acumulado evidencia de que las tasas de homicidio en varias regiones de Europa occidental cayeron en más de un orden de magnitud entre la baja Edad Media y el siglo XX. La síntesis de Manuel Eisner es la referencia habitual: con estimaciones derivadas de registros judiciales y luego de estadísticas vitales, describe niveles que pasan del orden de decenas por 100.000 habitantes a alrededor de uno o poco más, con cronologías distintas según la región (Eisner, 2003). La interpretación dialoga con la idea de «proceso de civilización» de Norbert Elias.

Pinker unió esos hilos y añadió otros: arqueología y etnografía de sociedades sin Estado, historia de la tortura y de la pena capital, linchamientos, violencia doméstica, trato a los animales. Propuso además una arquitectura explicativa: el Leviatán estatal, el comercio, la feminización, la expansión del círculo de empatía y la razón, sobre el fondo de disposiciones psicológicas en competencia. En su versión más fuerte, el argumento **no** dice que el declive sea inevitable, monótono ni irreversible, y no depende de una sola serie: apela a la convergencia de muchas series independientes en la misma dirección. Esa es la defensa que cualquier crítica debe enfrentar.

### Cuatro proposiciones donde parecía haber una

El primer trabajo de un árbitro es desagregar. Bajo «la violencia ha disminuido» hay al menos cuatro afirmaciones. **A**: las sociedades sin Estado tenían tasas de muerte violenta mucho mayores que las sociedades estatales. **B**: el homicidio interpersonal cayó en Europa occidental a lo largo de siglos. **C**: las guerras entre Estados se han vuelto menos frecuentes o menos letales en proporción a la población. **D**: prácticas violentas institucionalizadas, como la tortura judicial o la esclavitud legal, han perdido legalidad y prevalencia.

Cada una tiene fuentes, denominadores y modos de fallar distintos. Puede aceptarse B y D y suspender el juicio sobre C. Puede aceptarse A para ciertas muestras y rechazar su generalización. Buena parte de la polémica pública consistió en usar la solidez de B o D para transferir credibilidad a C, o la debilidad de C para sembrar dudas sobre B.

Cuando te pongan delante una serie concreta, la ruta es siempre parecida: primero preguntas de qué violencia habla, luego de dónde salen sus datos y, solo si depende de unos pocos eventos enormes, simulas qué se vería en un mundo sin cambios. El diagrama la dibuja.

```mermaid
flowchart TD
    A["Afirmación: la violencia bajó"] --> B{"¿Qué violencia?"}
    B -->|Homicidio| C[Registros judiciales y vitales]
    B -->|Guerra| D[Catálogos de conflictos]
    B -->|Sociedades sin Estado| E[Arqueología y etnografía]
    C --> F{"¿Cambiaron definición o cobertura?"}
    E --> G{"¿La muestra representa algo?"}
    D --> H{"¿El estadístico depende de eventos extremos?"}
    H -->|Sí| I[Simular proceso estacionario]
    I --> J{"¿La racha es inusual?"}
    J -->|No| K[No se establece tendencia]
    J -->|Sí| L["Evidencia de cambio: buscar mecanismo"]
    K --> M[Reportar potencia de la prueba]
    F --> N[Tendencia condicionada a la medición]
    G --> N
```

### La crítica estadística: colas, sombras y rachas

El argumento más técnico de la polémica se puede contar sin fórmulas. Supón que una guerra de cada cien mata a cincuenta millones de personas y las otras noventa y nueve, a cien mil. El promedio verdadero ronda las 600.000 muertes por guerra. Pero si miras cincuenta guerras seguidas, lo más probable es que no te haya tocado ninguna gigante, y calcularás un promedio de 100.000: seis veces menos. Con esa imagen en la cabeza se entiende lo que sigue.

Cirillo y Taleb trabajan con un catálogo de conflictos armados que abarca cerca de dos milenios, ajustado por población y con atención a la incertidumbre de las cifras antiguas. Su argumento tiene tres pasos. Primero, la distribución de víctimas es de cola tan pesada que las estimaciones ingenuas del índice de cola (el $\alpha$ de la ley de potencia) caen por debajo de uno, la región en que una ley de potencia no acotada tendría media infinita. Segundo, como las víctimas no pueden superar la población mundial, la distribución verdadera está acotada y su media existe; proponen transformar la variable a una escala no acotada, aplicar teoría de valores extremos allí y volver, obteniendo lo que llaman una *media sombra*, considerablemente mayor que la media muestral. Tercero, examinan los tiempos entre eventos extremos y concluyen que no puede afirmarse ninguna tendencia clara (Cirillo y Taleb, 2016).

La implicación es severa. Si la media poblacional es mucho mayor que la observada en ventanas típicas, **la mayoría de las ventanas históricas parecerán más pacíficas que el proceso que las genera**. Un observador situado en 1910, mirando hacia atrás, habría tenido razones estadísticas ingenuas para el optimismo.

Conviene, sin embargo, presentar la defensa. Que un proceso estacionario *pueda* producir la paz posterior a 1945 no demuestra que la *haya* producido. Los partidarios de un cambio pueden aportar información que no está en la serie de tamaños: armas nucleares, caída de las conquistas territoriales reconocidas, tratados, densidad comercial. Dicho en términos bayesianos, es decir, pensando en cuánto debería cambiar lo que ya creías al ver un dato nuevo: la serie de muertos mueve poco la creencia y la evidencia sobre mecanismos puede moverla más. El desacuerdo se traslada entonces a la calidad de esa evidencia causal, que es un terreno más productivo que la contemplación de la curva.

Hay también cautelas internas a la crítica. Ajustar leyes de potencia es notoriamente delicado: la elección del umbral inferior cambia el exponente, y distribuciones alternativas, como la log-normal, pueden ajustar tan bien o mejor en el rango observado. El protocolo de referencia exige estimar por máxima verosimilitud (escoger el exponente que hace más probables los datos observados), evaluar la bondad del ajuste y comparar con rivales (Clauset et al., 2009). La tesis de la cola pesada es robusta a muchas de esas decisiones; un valor puntual de $\alpha$ no lo es.

### Medición: denominadores, medicina y selección de muestras

El **denominador** es la primera decisión con consecuencias. Dividir por población mundial favorece la apariencia de declive en una época de crecimiento demográfico enorme. Pero no está claro que la capacidad de matar en guerra deba escalar proporcionalmente con la población. Rahul Oka y colaboradores argumentan que el tamaño de los grupos combatientes crece menos que proporcionalmente con la población, de modo que las sociedades grandes pueden exhibir tasas de participación y de bajas menores por un efecto de escala, sin que sus miembros sean menos propensos a la violencia (Oka et al., 2017). Si eso es correcto, comparar tasas entre una aldea y un imperio moderno confunde tamaño con pacificación.

La **medicina** es la segunda. Tanisha Fazal ha mostrado que los avances en medicina militar, evacuación y protección han alterado profundamente la razón entre heridos y muertos, por lo que las series construidas con muertes en batalla tienden a exagerar la reducción de la guerra (Fazal, 2014). Es un caso ejemplar de cambio en el instrumento de medida correlacionado con el tiempo: la variable baja en parte porque la relación entre el fenómeno y la variable cambió.

La **selección de muestras** es la tercera y afecta sobre todo a la proposición A. Los yacimientos con signos de masacre atraen excavación y publicación; los cementerios sin traumatismos llaman menos la atención; muchas lesiones mortales no dejan huella en el hueso y algunas huellas son posmortem. Los datos etnográficos, por su parte, provienen a menudo de poblaciones ya afectadas por expansión colonial, comercio de armas o desplazamiento. El volumen editado por Douglas Fry reúne a varios autores que cuestionan la imagen de una guerra ubicua y muy letal entre cazadores-recolectores móviles (Fry, 2013). Nada de ello implica que esas sociedades fuesen pacíficas; implica que el promedio de una colección de casos no aleatoria no es una tasa poblacional.

### Variantes y críticas desde la historia

Un tercer frente objeta el uso de la historia. El volumen *The Darker Angels of Our Nature*, editado por Philip Dwyer y Mark Micale, reúne a un grupo amplio de historiadores que cuestionan la selección de fuentes, la lectura de períodos concretos, el eurocentrismo del relato y el tratamiento de la violencia colonial, la esclavitud y la violencia estructural (Dwyer y Micale, 2021). En su forma más fuerte, la objeción es de construcción: si la violencia ejercida por Estados europeos fuera de Europa se atribuye a otras rúbricas, o si la pacificación interna de un centro se logró exportando coerción a una periferia, la curva del centro no mide un descenso de la violencia del sistema.

Hay, además, una disputa conceptual. Encarcelamiento masivo, coerción creíble que no necesita ejecutarse, desplazamiento forzado y degradación ambiental que mata lentamente quedan dentro o fuera según la definición. Ampliar la definición hasta incluir todo daño evitable vuelve inmedible la pregunta. Restringirla a la muerte por acto directo produce series limpias que pueden bajar mientras sube la coerción. No hay solución técnica; la obligación es declarar la definición y no cambiarla entre la premisa y la conclusión.

### Frontera: qué podría decidir la cuestión

Puesto que la serie de grandes guerras acumulará información con exasperante lentitud —y nadie desea que la acumule—, el progreso vendrá de otros lugares. Primero, de **eventos intermedios**: crisis militarizadas, escaladas, incidentes entre potencias nucleares, mucho más frecuentes que las guerras totales. Un mecanismo pacificador debería verse en la probabilidad de escalamiento condicional a una crisis. Segundo, de **variación transversal en el mecanismo**: comparar díadas (parejas de países) que tienen el factor propuesto, por ejemplo mucho comercio entre sí, con parejas parecidas que no lo tienen, con diseños que atiendan a la selección. Tercero, de **modelos con cambio de régimen** estimados de manera bayesiana y con verificación de recuperación de parámetros: antes de aplicar un detector de quiebres a la historia, hay que saber con qué frecuencia encuentra quiebres inexistentes. Cuarto, de **series subnacionales de homicidio** con denominadores y definiciones estables, donde sí hay potencia estadística y donde los mecanismos estatales pueden contrastarse.

Para la cliodinámica hay una lección adicional. Los modelos estructural-demográficos predicen oscilaciones de la violencia política interna en escalas de décadas a siglos. Una tendencia secular descendente y un ciclo superpuesto son compatibles, y una ventana que empieza en un pico del ciclo y termina en un valle fabricará un declive. Todo manuscrito de tendencia debería mostrar qué ocurre con su pendiente al mover la fecha inicial.

## 🧮 Ejemplo trabajado

![Modelo ficticio sin ninguna tendencia: aun así, cerca de una de cada tres ventanas de 75 años pasa sin ninguna guerra gigante](../../assets/diagramas/clases/C119-ejemplo.svg)

Toda la cuenta usa una sola fórmula, así que conviene verla antes. Si algo ocurre sin memoria y, en promedio, $m$ veces en el plazo que miras, la probabilidad de que no ocurra ni una vez es $e^{-m}$, donde $e\approx 2{,}718$ (la tecla $e^x$ de tu calculadora). Si esperas una guerra gigante en ese plazo, te salvas con probabilidad $e^{-1}\approx 37\,\%$; si esperas tres, con $e^{-3}\approx 5\,\%$. Para los pasos que siguen solo tienes que averiguar, cada vez, cuánto vale $m$.

Construyamos un sistema internacional **ficticio** con un modelo didáctico que no debe atribuirse a ninguno de los autores citados. Las guerras comienzan según un proceso de Poisson con tasa de $\lambda=0{,}5$ por año. Cada guerra, independientemente de las demás, alcanza o supera los 5 millones de muertos con probabilidad $q=0{,}03$. Nada cambia nunca: el proceso es estacionario por construcción.

**Paso 1. Tasa de guerras gigantes.** Si empieza una guerra cada dos años y solo 3 de cada 100 son gigantes, entonces las gigantes llegan a un ritmo de 3 % de 0,5 por año (a quedarse con una fracción al azar de los eventos se le llama adelgazar el proceso, y el resultado sigue siendo de Poisson). Así, las guerras gigantes forman a su vez un proceso de Poisson con tasa

$$
\lambda_g=\lambda q=0{,}5\times 0{,}03=0{,}015 \text{ por año},
$$

es decir, una cada 67 años en promedio.

**Paso 2. Probabilidad de una racha de 75 años.** La probabilidad de no observar ninguna en 75 años es

$$
P(N_{75}=0)=e^{-\lambda_g\cdot 75}=e^{-1{,}125}\approx 0{,}325.
$$

En este mundo sin ninguna tendencia, aproximadamente **una de cada tres** ventanas de 75 años está libre de guerras gigantes. Un observador que viviera en una de ellas y concluyera que la humanidad cambió se equivocaría.

**Paso 3. ¿Cuánta paz haría falta para rechazar la estacionariedad?** Queremos el menor $t$ tal que $e^{-0{,}015t}\le 0{,}05$:

$$
t\ge\frac{-\ln 0{,}05}{0{,}015}=\frac{2{,}996}{0{,}015}\approx 200 \text{ años}.
$$

Con estos parámetros serían necesarios dos siglos sin una guerra gigante para alcanzar el umbral convencional, y eso suponiendo que $\lambda_g$ se conoce y que la fecha de inicio de la racha no se eligió mirando los datos.

**Paso 4. Potencia frente a un cambio real.** Supón ahora que sí hubo un cambio drástico: después de cierta fecha, $\lambda_g$ se redujo a la mitad, a $0{,}0075$. Aplicamos la regla «rechazar estacionariedad si hay 200 años sin guerra gigante». La probabilidad de rechazar es

$$
P(N_{200}=0\mid \lambda_g=0{,}0075)=e^{-1{,}5}\approx 0{,}223.
$$

Incluso con **dos siglos de datos y un riesgo verdaderamente reducido a la mitad**, la prueba detectaría el cambio menos de una de cada cuatro veces. Este es el paso que suele faltar en los manuscritos escépticos: la no significación era el resultado más probable también bajo la hipótesis optimista.

**Paso 5. Razón de verosimilitudes.** Si no basta con rechazar o no rechazar, podemos preguntar cuántas veces más probable es lo que vimos en un mundo que en el otro. Para 75 años de paz, la evidencia a favor de la tasa reducida frente a la original es

$$
\frac{e^{-0{,}0075\cdot 75}}{e^{-0{,}015\cdot 75}}=e^{0{,}5625}\approx 1{,}75.
$$

Un factor de 1,75 es evidencia débil. Alguien que asignaba probabilidades iguales a ambos mundos pasaría de 50 % a alrededor de 64 % a favor del cambio. Alguien que asignaba 10 % pasaría a alrededor de 16 %.

**Paso 6. Dictamen.** La frase publicable es: «Setenta y cinco años sin una guerra gigante son compatibles con un riesgo constante y con un riesgo reducido a la mitad; la racha favorece modestamente la segunda hipótesis, y la decisión entre ambas debe descansar en evidencia sobre mecanismos».

## 💻 Práctica en código

El programa simula dos mundos con guerras de cola pesada. En el primero el proceso no cambia nunca. En el segundo, la frecuencia de inicio cae a la mitad en la mitad del período. En ambos calculamos dos cosas: con qué frecuencia la segunda mitad *parece* al menos 50 % menos letal que la primera, y qué relación hay entre la media muestral típica y la media verdadera.

```python
import random
from statistics import median

ALFA, MIN, TOPE = 1.05, 1.0, 100_000.0   # Pareto truncada, unidades: miles de muertos

def guerra(rng):
    u = rng.random() * (1 - (MIN / TOPE) ** ALFA)
    return MIN * (1 - u) ** (-1 / ALFA)

def media_verdadera():
    a, L, H = ALFA, MIN, TOPE
    return (L**a / (1 - (L/H)**a)) * (a / (a - 1)) * (L**(1-a) - H**(1-a))

def periodo(rng, tasa, anios):
    t, sev = rng.expovariate(tasa), []
    while t < anios:
        sev.append(guerra(rng))
        t += rng.expovariate(tasa)
    return sev

mu = media_verdadera()
for nombre, tasa2 in (("sin cambio", 0.5), ("frecuencia a la mitad", 0.25)):
    rng = random.Random(119)
    R, parece, sube, medias = 6000, 0, 0, []
    for _ in range(R):
        a, b = periodo(rng, 0.5, 100), periodo(rng, tasa2, 100)
        A, B = sum(a), sum(b)
        parece += B <= 0.5 * A
        sube += B >= 2.0 * A
        if a:
            medias.append(sum(a) / len(a))
    bajo = sum(m < mu for m in medias) / len(medias)
    print(f"--- {nombre}")
    print(f"  2.o siglo al menos 50 % menos letal: {100 * parece / R:5.1f} %")
    print(f"  2.o siglo al menos el doble de letal: {100 * sube / R:5.1f} %")
    print(f"  media verdadera {mu:6.1f} | mediana de medias muestrales {median(medias):6.1f}")
    print(f"  siglos con media muestral bajo la verdadera: {100 * bajo:5.1f} %")
```

Lee primero el bloque «sin cambio». Aunque los dos siglos provienen exactamente del mismo proceso, en una fracción grande de las historias simuladas el segundo siglo es la mitad de letal o menos, y en otra fracción similar es el doble o más. **Un declive espectacular en muertes totales es un resultado ordinario de un proceso estacionario con cola pesada.** Las dos últimas líneas muestran el mecanismo de la «media sombra»: la mayoría de los siglos tiene una media muestral inferior a la verdadera, porque la mayoría no contiene ninguno de los eventos que dominan la esperanza.

Compara ahora con el bloque «frecuencia a la mitad». El porcentaje de siglos que parecen al menos 50 % menos letales sube a poco más de la mitad: aun con la tasa de guerras reducida a la mitad, en más de cuatro de cada diez historias la mejora no se ve con esa claridad, y sigue habiendo historias en las que el siglo mejor parece mucho peor. Como extensión, cambia `ALFA` a 2,5 y repite: con colas livianas, el mismo cambio de frecuencia se vuelve fácil de detectar. La dificultad de la controversia está en la cola.

## ⚖️ Qué sostiene la evidencia y qué no

De la caída del homicidio registrado en varias regiones de Europa occidental podemos estar bastante seguros, y vale la pena ver por qué. Los niveles medievales exactos son inciertos, hay problemas de denominador y problemas de registro, pero la caída es tan grande que esos errores no alcanzan para borrarla (Eisner, 2003). Con parecida seguridad se puede afirmar que prácticas como la esclavitud y la tortura judicial perdieron su legalidad, teniendo presente que prohibir algo no es hacerlo desaparecer.

Un escalón más abajo está la descripción de la posguerra. Las muertes en batalla después de 1945, y ciertas medidas de conflicto armado después de la Guerra Fría, pasaron largos periodos por debajo de sus máximos del siglo XX. Eso es lo que muestran las series. Antes de leerlo como pacificación hay que descontar la medicina militar, recordar que las muertes indirectas quedan fuera y mirar los repuntes de conflictividad de años recientes.

La comparación entre sociedades sin Estado y sociedades estatales sigue abierta. Hay contextos sin Estado con mortalidad violenta muy alta y otros con mortalidad baja, así que cualquier promedio depende de qué casos se metieron en la bolsa y de cómo se trató el tamaño de la población.

¿Y la pregunta grande, si ha bajado el riesgo de otra guerra interestatal gigante? No lo sabemos. Los análisis con modelos de colas pesadas encuentran que las series son compatibles con un riesgo que no cambió (Cirillo y Taleb, 2016; Clauset, 2018). Pero esas mismas pruebas tienen poca potencia, de modo que escribir «se ha demostrado que nada cambió» también excede lo que esos trabajos permiten.

De ahí no sale ningún pronóstico para la próxima década, ni tranquilizador ni apocalíptico, y tampoco un culpable único del descenso del homicidio: bajó mientras crecían el Estado, el mercado, la alfabetización y muchas cosas más. Si firmaras el dictamen con las cuatro letras de la clase, aceptarías B y D con reservas menores, pedirías revisión mayor para A y rechazarías la formulación fuerte de C en las dos direcciones.

## 🌎 Desde Chile y América Latina

América Latina es el contraejemplo más incómodo para un relato único. Es una región con relativamente pocas guerras interestatales de gran escala en el último siglo y, al mismo tiempo, con algunas de las tasas de homicidio más altas del mundo en las últimas décadas, muy heterogéneas entre países: desde valores de un dígito por 100.000 habitantes hasta varias decenas. «Paz» entre Estados y violencia interpersonal o criminal intensa dentro de ellos coexisten, de modo que la proposición C y la proposición B pueden apuntar en direcciones opuestas sobre el mismo territorio.

La región obliga también a mirar la violencia estatal y los conflictos internos. En Perú, la Comisión de la Verdad y Reconciliación estimó en su informe de 2003 [alrededor de 69.000 muertos y desaparecidos entre 1980 y 2000](https://es.wikipedia.org/wiki/Comisión_de_la_Verdad_y_Reconciliación_(Perú)) (intervalo de 95 %: unos 61.000 a 77.600), mediante métodos de estimación por múltiples sistemas que han sido objeto de discusión técnica: Silvio Rendón propuso en 2019 una reestimación de alrededor de 48.000, a su vez refutada por Daniel Manrique-Vallier y Patrick Ball. En Colombia, el Centro Nacional de Memoria Histórica calculó en 2013 alrededor de 220.000 muertes asociadas al conflicto armado entre 1958 y 2012, y estimaciones posteriores son mayores. Ninguna de esas cifras se comportaría de la misma manera en un catálogo de guerras interestatales.

Chile ilustra el problema del umbral. Las comisiones oficiales de verdad y reparación han reconocido [alrededor de 3.200 personas muertas o desaparecidas](https://es.wikipedia.org/wiki/Corporación_Nacional_de_Reparación_y_Reconciliación) entre 1973 y 1990, en su gran mayoría por violaciones de derechos humanos cometidas por agentes del Estado y una parte menor por violencia política, además de decenas de miles de víctimas de prisión política y tortura. Según cómo se definan «guerra» y «muerte en batalla», ese período puede aportar poco o nada a una serie de conflicto armado, siendo un episodio central de violencia estatal. Más atrás, la incorporación militar de la Araucanía y sus secuelas plantea la objeción de Dwyer y Micale en casa: la consolidación de un orden estatal pacífico visto desde Santiago tuvo otro aspecto visto desde el sur del Biobío.

Un proyecto viable para estudiantes: construir una serie de homicidio para una provincia chilena con expedientes judiciales, estadísticas oficiales y registros de defunción, documentando en qué años cambia la definición, la cobertura o el denominador, y reportar la tendencia bajo al menos tres reglas de empalme.

## 🛠️ Taller y ejercicios

**Taller: descomponer y arbitrar.** Busca una columna de opinión, un video o un hilo que defienda que «vivimos en la época más segura de la historia»; si no encuentras uno que te sirva, escribe tú 400 palabras defendiéndolo lo mejor que puedas. Empieza por extraer cada afirmación empírica y clasificarla en A, B, C, D u otra, indicando numerador, denominador, período y fuente que haría falta. Después redacta un dictamen de dos páginas: qué afirmaciones pasan, cuáles requieren revisión, cuáles deben eliminarse, y una reescritura del párrafo inicial de la columna que sea verdadera y siga siendo legible. Al releerla, comprueba que no hayas cambiado un exceso optimista por uno pesimista. Si lo haces con otras personas, dale tu reescritura a alguien que piense lo contrario que tú y pregúntale si la firmaría.

**Ejercicio 1 (básico).** Un conflicto mata a 200.000 personas en un país de 4 millones de habitantes, cuando la población mundial es de 2.500 millones. Calcula la mortalidad como porcentaje de la población nacional y como tasa por 100.000 habitantes del mundo. ¿Qué denominador es correcto?

<details>
<summary>Solución</summary>

Respecto del país, $200\,000/4\,000\,000=5\,\%$, es decir, 5.000 por 100.000. Respecto del mundo, $200\,000/2\,500\,000\,000\times 100\,000=8$ por 100.000. La diferencia es de más de dos órdenes de magnitud. Ninguno es correcto en abstracto: el nacional responde a cuál fue el riesgo para esa sociedad y el mundial a cuánto aporta ese conflicto al riesgo de una persona tomada al azar del planeta.

</details>

**Ejercicio 2 (básico-intermedio).** Para una ley de potencia no acotada con $P(S>s)\propto s^{-\alpha}$, indica si existen media y varianza con $\alpha=0{,}6$, $\alpha=1{,}5$ y $\alpha=2{,}5$, y explica qué cambia cuando la variable está acotada por la población mundial.

<details>
<summary>Solución</summary>

Con $\alpha=0{,}6$ no existen ni media ni varianza. Con $\alpha=1{,}5$ existe la media y la varianza es infinita. Con $\alpha=2{,}5$ existen ambas. Si la variable está acotada, todos los momentos son matemáticamente finitos, pero con $\alpha$ pequeño la media sigue dominada por valores cercanos a la cota que rara vez se observan, de modo que la media muestral continúa siendo un estimador muy inestable.

</details>

**Ejercicio 3 (intermedio).** Con $\lambda_g=0{,}015$ por año, calcula la probabilidad de observar dos o más guerras gigantes en una ventana de 40 años. Comenta qué diría un observador ingenuo que viviera al final de esa ventana.

<details>
<summary>Solución</summary>

El número esperado es $0{,}6$. Entonces $P(N\ge 2)=1-e^{-0{,}6}(1+0{,}6)=1-0{,}5488\times 1{,}6\approx 0{,}122$. Aproximadamente una de cada ocho ventanas de 40 años contiene dos o más. Un observador al final de una de ellas podría concluir que su época ha visto un aumento estructural de la guerra, y se equivocaría por la misma razón que el optimista del ejemplo trabajado.

</details>

**Ejercicio 4 (intermedio-avanzado).** En una guerra antigua ficticia hay 10.000 heridos graves y mueren 4.000. En una moderna hay 10.000 heridos graves de gravedad equivalente y mueren 1.000. Un autor concluye que la violencia bélica cayó 75 %. Corrige la inferencia.

<details>
<summary>Solución</summary>

El daño infligido, medido por heridos graves de gravedad equivalente, es el mismo. Lo que cayó 75 % es el número de muertes, y la diferencia se explica por la letalidad condicional, que pasa de 40 % a 10 %. Para hablar de disposición o capacidad de ejercer violencia habría que usar bajas totales o algún indicador anterior a la intervención médica. Para hablar de riesgo de morir, la caída es real. La conclusión depende de cuál de las dos preguntas se hizo.

</details>

**Ejercicio 5 (avanzado).** Un manuscrito aplica un detector de quiebre estructural a muertes anuales en guerra y encuentra un quiebre descendente en 1945 con $p=0{,}01$. Escribe tres requerimientos de arbitraje.

<details>
<summary>Solución</summary>

Primero, la fecha parece elegida o encontrada mirando los datos: el valor $p$ debe calcularse considerando la búsqueda sobre todas las fechas posibles, por ejemplo simulando series estacionarias y registrando el mejor quiebre en cada una. Segundo, la distribución nula debe tener colas tan pesadas como los datos; con errores normales, la tasa de falsos quiebres puede ser muy alta. Tercero, el quiebre ocurre inmediatamente después de uno de los dos máximos de la serie, configuración que produce regresión a la media: debe mostrarse el resultado excluyendo las guerras mundiales, variando la fecha inicial y separando frecuencia de inicio y severidad condicional.

</details>

## ⚠️ Errores frecuentes

**Extrapolar de la racha al riesgo.** La duración de una paz es un dato débil sobre la tasa de eventos raros. Este es el error central del optimismo estadístico.

**Convertir la falta de potencia en prueba de estacionariedad.** Es el error central del escepticismo estadístico. Debe reportarse qué cambio habría sido detectable.

**Promediar colecciones de oportunidad.** Una media de porcentajes de muerte violenta en yacimientos o etnografías escogidos no estima la mortalidad violenta de «las sociedades sin Estado».

**Cambiar de definición a mitad del argumento.** Usar homicidio para establecer el descenso, guerra para hablar del riesgo y violencia estructural para refutarlo produce un debate en el que nadie puede perder.

**Ajustar leyes de potencia con una recta en escala log-log.** Ese procedimiento da exponentes sesgados y no distingue entre distribuciones rivales. Debe usarse máxima verosimilitud con selección explícita del umbral y comparación de modelos.

**Tratar cifras antiguas como observaciones puntuales.** Las muertes atribuidas a conflictos premodernos pueden diferir en factores de dos, cinco o diez según la fuente. Un análisis que no propaga esos intervalos exagera su precisión.

## ✅ Autoevaluación y rúbrica

Imagina que te invitan a la radio cinco minutos después de Pinker y diez antes de Taleb. Estas son las preguntas que podría hacerte quien conduce; ensaya las respuestas con tus palabras.

1. ¿Cuáles son las cuatro proposiciones que se esconden bajo «la violencia ha disminuido» y cuál está mejor respaldada?
2. ¿Por qué la media muestral de muertes en guerra tiende a quedar por debajo de la media verdadera en la mayoría de las ventanas históricas?
3. ¿Qué significa que Clauset pida del orden de otro siglo o más de paz, y qué supuestos están dentro de esa cifra?
4. ¿Cómo puede la medicina militar producir un declive en una serie de muertes en batalla?
5. ¿Qué añade la objeción de Oka y colaboradores sobre el denominador?
6. Formula una evidencia observable en las próximas dos décadas, que no sea la ocurrencia de una guerra mundial, capaz de mover tu credibilidad en la existencia de un mecanismo pacificador.

Rúbrica del dictamen:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Desagregación de la tesis | 20 % | Trata la violencia como una variable | Separa homicidio y guerra | Separa A, B, C y D con fuentes propias |
| Tratamiento de colas | 25 % | Compara medias sin más | Reconoce la dominancia de extremos | Simula o calcula la distribución nula |
| Potencia | 20 % | Lee la no significación como ausencia | Menciona baja potencia | Cuantifica qué cambio sería detectable |
| Medición | 20 % | Acepta denominadores dados | Discute denominador y medicina | Propone series alternativas y compara |
| Calibración y tono | 15 % | Veredicto optimista o pesimista en bloque | Gradúa por proposición | Declara qué evidencia cambiaría cada grado |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El resultado depende de qué muertes cuentas y por qué población divides.
> - Una cola pesada significa que unos pocos eventos extremos pesan muchísimo en el total.
> - Una racha larga de paz es evidencia débil de que el riesgo haya bajado.
> - No detectar un cambio tampoco prueba que no lo haya.
> - Cambiar la definición de violencia a mitad del argumento arruina la discusión.
>
> **Si te quedas con una sola idea:** una temporada larga sin catástrofe no demuestra que la catástrofe se haya vuelto menos probable.
>
> 💡 **Tip:** Cada vez que leas «la violencia», detente y pregunta: ¿homicidio, guerra u otra cosa?
>
> 💡 **Tip:** Lee los dos errores centrales, el del optimista y el del escéptico, uno al lado del otro.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Pinker, S. (2011). *The Better Angels of Our Nature: Why Violence Has Declined*. Viking. — Objeto de la auditoría. Leer primero el prefacio y los capítulos sobre pacificación y sobre la larga paz, preguntando qué denominador usa cada gráfico.
- Cirillo, P., Taleb, N. N. (2016). *On the statistical properties and tail risk of violent conflicts*. Physica A: Statistical Mechanics and its Applications. — La crítica desde colas pesadas y la media sombra. Leer primero la exposición de la transformación dual.
- Clauset, A. (2018). *Trends and fluctuations in the severity of interstate wars*. Science Advances. — El contraste formal de la larga paz contra modelos sin cambio de régimen. Leer preguntando qué duración haría significativa la racha y por qué.
- Braumoeller, B. F. (2019). *Only the Dead: The Persistence of War in the Modern Age*. Oxford University Press. — Crítica politológica con pruebas diseñadas para el problema. Empezar por la distinción entre inicio y escalamiento.
- Richardson, L. F. (1960). *Statistics of Deadly Quarrels*. Boxwood Press. — Origen del enfoque cuantitativo. Leer las secciones sobre frecuencia y tamaño con la pregunta de cómo se construyó el catálogo.
- Eisner, M. (2003). *Long-term historical trends in violent crime*. Crime and Justice. — Síntesis sobre homicidio en Europa. Leer primero la discusión de fuentes y denominadores.
- Clauset, A., Shalizi, C. R., Newman, M. E. J. (2009). *Power-law distributions in empirical data*. SIAM Review. — Protocolo para ajustar y contrastar leyes de potencia. Leer el resumen de procedimiento antes de tocar ningún dato.
- Fazal, T. M. (2014). *Dead wrong? Battle deaths, military medicine, and exaggerated reports of war's demise*. International Security. — El argumento de la medicina militar. Leer preguntando qué series alternativas propone.
- Oka, R. C., Kissel, M., Golitko, M., et al. (2017). *Population is the main driver of war group size and conflict casualties*. Proceedings of the National Academy of Sciences. — El problema del escalamiento con la población. Leer primero la definición de las variables.
- Fry, D. P. (2013). *War, Peace, and Human Nature: The Convergence of Evolutionary and Cultural Views*. Oxford University Press. — Volumen crítico sobre guerra y sociedades sin Estado. Empezar por los capítulos arqueológicos y sobre forrajeadores móviles.
- Dwyer, P., Micale, M. (2021). *The Darker Angels of Our Nature: Refuting the Pinker Theory of History and Violence*. Bloomsbury. — Respuesta colectiva de historiadores. Leer la introducción y un capítulo sobre violencia colonial.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C118 · El gran nivelador: ¿solo la catástrofe reduce la desigualdad?](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C120 · Complejidad social en una dimensión: el componente principal de Seshat →](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
