| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08 · Teoría estructural-demográfica](../B08-teoria-estructural-demografica/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B10 · Agentes, redes e inteligencia artificial →](../B10-agentes-redes-e-inteligencia-artificial/README.md) |

# B09 · Dinámica de sistemas y simulación

> *Cómo se comportan los sistemas cuyos efectos vuelven sobre sus causas*

**9 clases** · [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo convertir un relato donde todo afecta a todo en un modelo que se pueda correr en el computador. El bloque te enseña a construirlo, a calcularlo bien y, sobre todo, a no creerle demasiado cuando produce un gráfico bonito.
>
> **Piénsalo así.** Seguir una receta leída es fácil: esto, después esto. Cocinar es otra cosa, porque tienes que decidir cuánta sal, cuánto fuego y cuántos minutos. Pasar de un relato histórico a un modelo te obliga igual a decidir todo lo que el relato dejaba en «aumentó» o «disminuyó».
>
> **Al terminar vas a poder** construir un modelo pequeño de una dinámica histórica, simularlo y decir qué parte de su resultado merece confianza.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B09](../../assets/diagramas/bloques/B09.svg)

## 📋 Las 9 clases

| ID | Clase | Evidencia |
|---|---|---|
| C049 | [Dinámica de sistemas](C049-dinamica-de-sistemas.md) | `METODO` |
| C050 | [Ecuaciones diferenciales y Euler](C050-ecuaciones-diferenciales-y-euler.md) | `METODO` |
| C051 | [Sistemas acoplados y equilibrio](C051-sistemas-acoplados-y-equilibrio.md) | `METODO` |
| C052 | [No linealidad, bifurcación y caos](C052-no-linealidad-bifurcacion-y-caos.md) | `METODO` |
| C053 | [Monte Carlo e incertidumbre](C053-monte-carlo-e-incertidumbre.md) | `METODO` |
| C054 | [Calibración e identificabilidad](C054-calibracion-e-identificabilidad.md) | `METODO` |
| C085 | [Depredador-presa y modelos de población y Estado](C085-depredador-presa-y-modelos-de-poblacion-y-estado.md) | `EXPLORATORIA` |
| C086 | [Retardos, oscilaciones y ciclos endógenos](C086-retardos-oscilaciones-y-ciclos-endogenos.md) | `DEBATIDA` |
| C087 | [Señales de alerta temprana y puntos de inflexión](C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md) | `DEBATIDA` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B09](../../labs/B09.md).

## 📚 Al terminar podrás

1. Traducir un argumento histórico a stocks, flujos y bucles
2. Integrar numéricamente y comprobar convergencia
3. Analizar equilibrios, oscilaciones y bifurcaciones
4. Propagar incertidumbre con Monte Carlo
5. Reconocer cuándo los parámetros de un modelo no son identificables

## 🎯 De qué trata este bloque

Imagina que alguien te cuenta la historia de un reino en cuatro frases. La población creció durante varias generaciones. Al crecer, la tierra disponible por familia disminuyó y los ingresos campesinos cayeron. El Estado, que vivía de esos campesinos, dejó de recaudar lo suficiente para mantener el orden. Sin orden, la producción se hundió, la población cayó y, con menos bocas sobre la misma tierra, el ciclo pudo empezar otra vez. Las cuatro frases son plausibles por separado y la secuencia parece cerrada. Ahora contesta: ¿ese reino oscila indefinidamente, se estabiliza en un punto intermedio o se derrumba y no vuelve? Si eres honesto, no lo sabes. Y no lo sabes porque la respuesta depende de cuán rápido ocurre cada cosa, de con cuánto retraso reacciona cada parte y de qué forma tienen las relaciones que el relato dejó descritas con un «aumentó» o un «disminuyó».

Ese es el problema de este bloque. El razonamiento verbal es bastante bueno para cadenas causales que van en una dirección y bastante malo para cadenas que se muerden la cola. Cuando el efecto vuelve sobre la causa, la misma lista de mecanismos puede producir comportamientos cualitativamente distintos, y ninguna cantidad de elocuencia permite deducir cuál. Hay que escribir las reglas, ponerles unidades y dejar que corran.

Lo que vas a aprender tiene tres capas. La primera es un lenguaje: stocks, flujos, bucles de refuerzo y de compensación, ecuaciones diferenciales, puntos fijos. Es la capa más fácil, aunque exige cambiar un hábito mental profundo, el de pensar en sucesos, por otro, el de pensar en acumulaciones. La segunda capa es un repertorio de comportamientos: qué hacen los sistemas acoplados, por qué los retardos generan oscilaciones, cómo una variación pequeña de un parámetro puede cambiar el régimen entero, en qué sentido preciso un sistema determinista puede ser impredecible. La tercera capa, la que distingue a quien sabe modelar de quien sabe programar, es una disciplina de la desconfianza: comprobar que el resultado no es un artefacto del método numérico, propagar la incertidumbre de los parámetros, preguntar si esos parámetros podrían haberse conocido con los datos disponibles y resistirse a leer una señal estadística como si fuera una alarma.

A lo largo del bloque te convendrá mantener separadas tres incertidumbres. La **numérica** viene de que el computador aproxima: integras con un paso finito y cometes un error que puedes reducir. La **paramétrica** viene de que no conoces los valores de las constantes: puedes explorarla variándolas. La **estructural** viene de que quizá las ecuaciones mismas estén mal: faltan variables, sobran bucles, la forma funcional es otra. Las tres se atacan con herramientas distintas, y la confusión más frecuente consiste en resolver la primera o la segunda y comportarse como si se hubiera resuelto la tercera. Un modelo puede estar integrado con precisión exquisita, acompañado de diez mil simulaciones de Monte Carlo y ser una mala descripción del mundo.

¿Por qué pertenece esto a un programa de cliodinámica? Porque buena parte de las hipótesis centrales del campo son, en su forma original, sistemas dinámicos. La teoría estructural-demográfica que estudiaste en el bloque anterior afirma que población, élites y Estado se condicionan mutuamente y que de esa interacción salen ciclos de dos o tres siglos (Turchin y Nefedov, 2009). Esa afirmación no se puede evaluar sin saber qué hace falta para que un sistema cicle. Tampoco se puede evaluar sin saber lo contrario: lo fácil que es construir un sistema que cicle. Si casi cualquier modelo con un retardo y dos variables oscila, que tu modelo oscile no es evidencia de gran cosa.

El bloque supone que manejas derivadas a nivel intuitivo, que puedes leer una función y que has escrito algo de código. No supone que sepas resolver ecuaciones diferenciales a mano; de hecho, casi ninguna de las interesantes se resuelve así. Supone, sobre todo, paciencia para hacer a mano dos o tres pasos de cada cálculo antes de entregárselo a la máquina. Quien ha calculado tres iteraciones con lápiz detecta después, de un vistazo, un signo invertido en mil líneas de salida.

Una advertencia sobre el tono con que conviene trabajar. Simular produce una sensación de poder peculiar. Mueves un deslizador y un imperio cae; lo mueves de vuelta y se salva. Es difícil no sentir que has entendido algo sobre imperios, cuando lo único que has entendido con certeza es algo sobre tus ecuaciones. El bloque está organizado para que esa sensación aparezca pronto y para que después tengas los medios de desmontarla. Por eso el caso termina rompiendo el modelo que habrás construido.

## 🧭 De dónde viene el problema

![De dónde viene el problema: cuatro tradiciones, la ecología matemática, la ingeniería de control, los sistemas no lineales y la computación científica, confluyen en Historical Dynamics de Turchin en 2003](../../assets/diagramas/bloques/B09-origen.svg)

La idea de que las sociedades atraviesan ciclos producidos desde dentro es muy antigua. Polibio la formuló para las formas de gobierno, Ibn Jaldún para las dinastías del Magreb, y reaparece bajo distintas figuras en la historiografía china. Lo que es reciente es la posibilidad de preguntar, con herramientas formales, si el mecanismo propuesto es capaz de producir el ciclo que se le atribuye. La historia de esas herramientas pasa por lugares que no tenían nada que ver con la historia.

El primero es la ecología matemática. En los años veinte, Alfred Lotka, desde la química física y la biología, y Vito Volterra, desde la matemática y movido en parte por las fluctuaciones de la pesca en el Adriático, llegaron a un mismo par de ecuaciones para dos poblaciones en que una se come a la otra (Lotka, 1925; Volterra, 1926). El resultado era conceptualmente escandaloso: las dos poblaciones oscilan sin que nada externo oscile. No hace falta un ciclo solar, ni sequías periódicas, ni un calendario oculto. Basta con que la abundancia de presas alimente el crecimiento de depredadores y que la abundancia de depredadores frene a las presas, con el desfase natural entre ambos procesos. La noción de ciclo endógeno, que es la columna de la teoría de los ciclos seculares, tiene ahí su modelo matemático fundacional.

El segundo lugar es la ingeniería. La teoría del control, desarrollada con fuerza en torno a la Segunda Guerra Mundial, había aprendido por las malas que un mecanismo corrector con retraso puede desestabilizar aquello que pretende estabilizar. Jay Forrester, ingeniero eléctrico del MIT, trasladó esa intuición primero a empresas y después a ciudades y al planeta. De su escuela salió el informe encargado por el Club de Roma sobre los límites del crecimiento (Meadows et al., 1972), que hizo famosa la dinámica de sistemas y también la hizo sospechosa: economistas y otros críticos objetaron que las conclusiones estaban en buena medida contenidas en los supuestos y que el aparato computacional les daba una autoridad que los datos no respaldaban. Esa discusión, con otros protagonistas, se repite hoy cada vez que se presenta un modelo de colapso.

El tercer lugar es la teoría de sistemas no lineales. Edward Lorenz, trabajando con un modelo muy reducido de convección atmosférica, mostró que un sistema determinista de tres ecuaciones podía amplificar diferencias mínimas en el estado inicial hasta volver inútil la predicción a plazo largo (Lorenz, 1963). Robert May mostró después que ni siquiera hacían falta tres ecuaciones: una regla de una línea, el mapa logístico, recorre el equilibrio, los ciclos y el caos según el valor de un solo parámetro (May, 1976). Para las ciencias sociales la lección fue doble. Por un lado, la irregularidad de una serie histórica dejó de ser prueba de que no hubiera regularidades subyacentes. Por otro, tener las leyes correctas dejó de garantizar capacidad de pronóstico.

El cuarto lugar es la computación científica, con su propia epistemología. El método de Monte Carlo nació en Los Álamos como manera de estudiar por muestreo problemas que no admitían solución analítica, y terminó siendo la forma estándar de propagar incertidumbre. Junto con su difusión creció una pregunta incómoda: ¿qué significa que un modelo numérico de un sistema abierto esté «validado»? Naomi Oreskes y sus coautores, pensando en modelos de las ciencias de la Tierra, argumentaron que en sentido estricto no puede estarlo y que la concordancia con las observaciones solo da apoyo parcial (Oreskes, Shrader-Frechette y Belitz, 1994). Es una frase que conviene tener delante cada vez que una curva simulada pasa cerca de una curva histórica.

La confluencia de esas cuatro tradiciones con la historia ocurrió de manera explícita en el trabajo de Peter Turchin, que venía precisamente de la dinámica de poblaciones animales. *Historical Dynamics* propuso tratar el ascenso y la caída de Estados con el instrumental que la ecología usaba para explicar por qué oscilan las poblaciones de insectos o de roedores: formular hipótesis rivales como modelos, derivar qué predice cada una y confrontarlas con series (Turchin, 2003). Recibió entusiasmo y resistencia en proporciones comparables. La resistencia tenía una parte razonable: las series históricas son cortas, ruidosas y están construidas con decisiones de codificación, mientras que la ecología puede a veces hacer experimentos. Este bloque vive en esa tensión. Te da las herramientas que hacen posible la propuesta y también las que permiten ver dónde promete más de lo que puede cumplir.

## 🏛️ El caso del bloque

![El caso del bloque: construir un modelo de ciclo secular, romperlo con un rival que dibuja la misma curva y calibrarlo para saber qué parámetros se pueden conocer](../../assets/diagramas/bloques/B09-caso.svg)

El caso es construir, romper y calibrar un modelo de ciclo secular. Los tres verbos están en ese orden por una razón.

**Construir.** Partirás de un argumento verbal de tipo estructural-demográfico y lo reducirás a dos o tres stocks. Una versión razonable usa población campesina y recursos del Estado. La población crece a una tasa que depende de la seguridad y de la tierra disponible; los recursos estatales entran por recaudación, que depende del excedente producido, y salen por el gasto en mantener el orden; la seguridad, a su vez, depende de esos recursos. Antes de escribir una línea de código tendrás que tomar decisiones que el relato verbal te permitía no tomar. ¿El gasto es proporcional a la población o al territorio? ¿El Estado puede endeudarse, es decir, puede su stock ser negativo? ¿La seguridad responde de inmediato o se degrada lentamente? ¿Qué ocurre con la tierra abandonada tras un colapso? Cada respuesta es un supuesto, y la lista de supuestos es el primer entregable real del caso.

Luego asignarás unidades. Este paso parece burocrático y es el que más errores caza. Si la recaudación está en grano por año y el stock estatal en años de gasto, algo tiene que convertir lo uno en lo otro, y ese algo es un parámetro con significado histórico que quizá no habías advertido que necesitabas.

**Romper.** Cuando el modelo produzca su primer ciclo, resistirás la tentación de celebrarlo y le harás cinco cosas. Reducirás a la mitad el paso de integración, y otra vez a la mitad, para ver si el ciclo sigue ahí. Barrerás cada parámetro en un rango amplio para encontrar la frontera donde la oscilación desaparece. Quitarás un bucle para saber si era necesario. Cambiarás la forma funcional de una relación por otra igualmente defendible. Y, finalmente, construirás deliberadamente un modelo rival que no tenga nada de estructural-demográfico, por ejemplo, población sometida a choques epidémicos aleatorios con recuperación lenta, e intentarás que produzca una curva parecida. Es muy probable que lo consigas. Ese momento es el centro pedagógico del bloque.

**Calibrar.** Por último tomarás una serie, primero sintética, generada por ti con parámetros que conoces, y después, si quieres, una histórica publicada. Con la sintética harás la prueba más reveladora que existe: esconderte a ti mismo los valores verdaderos, añadir ruido, quitar observaciones hasta dejar la densidad típica de una fuente premoderna e intentar recuperar los parámetros. Verás que algunos se recuperan bien, que otros solo se recuperan en combinación, como un producto o un cociente, y que otros no se recuperan en absoluto. Ese mapa de lo conocible es el resultado. Turchin y Nefedov trabajan con indicadores indirectos de población, precios, salarios e inestabilidad para sociedades concretas (Turchin y Nefedov, 2009); después de este ejercicio leerás esos capítulos preguntándote qué parámetros podrían estar identificados por esas series y cuáles están siendo fijados por la teoría.

El caso está bien hecho cuando al final puedes entregar dos documentos cortos. Uno dice qué hace el modelo, con ecuaciones, unidades, supuestos y figuras regenerables. El otro dice qué no puede decidir: qué parámetros no identifica, qué rival no descarta, en qué rango sus conclusiones se invierten. El segundo suele ser más valioso que el primero.

## 📖 Capítulo por capítulo

### C049 · Dinámica de sistemas

![Dinámica de sistemas, en un dibujo](../../assets/diagramas/clases/C049.svg)

*[Abrir la clase C049 completa →](C049-dinamica-de-sistemas.md)*

La pregunta de esta clase es cómo se pasa de un relato causal a algo que pueda funcionar. La respuesta empieza con una distinción. Un **stock** es algo que se acumula y que podrías medir si detuvieras el tiempo: habitantes, grano en los graneros, deuda, soldados en servicio. Un **flujo** es algo que solo tiene sentido por unidad de tiempo: nacimientos por año, recaudación por año, deserciones por mes. La prueba de la fotografía sirve siempre: si en una foto instantánea la magnitud sigue existiendo, es un stock.

La idea central es que los stocks tienen memoria. Un Estado que recauda bien este año puede seguir siendo pobre, porque arrastra veinte años de déficit; uno que recauda mal puede seguir siendo fuerte, porque vive de lo acumulado. Buena parte de los errores de interpretación histórica vienen de leer un stock como si fuera un flujo o al revés, por ejemplo, tomar un tesoro lleno como prueba de una administración eficaz en ese momento.

Los stocks se conectan mediante **bucles de retroalimentación**. Uno es de refuerzo cuando un cambio inicial se amplifica: mayor recaudación financia mejores catastros, que permiten recaudar más. Uno es de compensación cuando el cambio se contrarresta: mayor presión sobre la tierra baja los ingresos, lo que retrasa matrimonios y frena el crecimiento demográfico. El signo del bucle no tiene contenido moral. Una espiral de refuerzo puede ser de deterioro, y un bucle compensador puede operar a través del hambre.

Lo que cuesta entender es que el mismo diagrama no determina el comportamiento. Los diagramas de flechas con signos son seductores, y es habitual creer que, una vez dibujados, se puede leer en ellos el futuro. Pero un bucle de refuerzo y uno de compensación sobre la misma variable producirán crecimiento o contención según cuál domine, y cuál domina depende de magnitudes. Sterman documenta con muchos ejemplos lo mal que razonan incluso personas muy preparadas cuando se les pide anticipar la trayectoria de un stock a partir de sus flujos (Sterman, 2000).

Esta clase abre el bloque y hereda del anterior su materia prima: los mecanismos estructural-demográficos. Deja planteada la tarea de la siguiente. Si quieres saber qué domina, necesitas escribir cuánto cambia cada stock por unidad de tiempo, y eso es una ecuación diferencial.

### C050 · Ecuaciones diferenciales y Euler

![Ecuaciones diferenciales y Euler, en un dibujo](../../assets/diagramas/clases/C050.svg)

*[Abrir la clase C050 completa →](C050-ecuaciones-diferenciales-y-euler.md)*

Una ecuación diferencial no dice cuánto vale una variable. Dice con qué rapidez cambia, dado dónde está. Escribir dx/dt = f(x, t) es afirmar: si conozco el estado actual, conozco la velocidad. La pregunta de la clase es cómo se obtiene la trayectoria a partir de esa regla y cuánto hay que desconfiar de la trayectoria obtenida.

El método de Euler es la respuesta más simple. Parte del valor inicial, calcula la velocidad, supón que se mantiene constante durante un intervalo pequeño h, avanza y repite. Toma un stock que vale 10 y pierde un 20% por unidad de tiempo, es decir, dx/dt = −0,2x. Con h = 1, después de un paso tienes 10 − 2 = 8. La solución exacta en ese momento es 10·e^(−0,2), aproximadamente 8,187. Si haces dos pasos con h = 0,5, obtienes 9 y después 8,1: más cerca. El error existe porque supusiste constante una velocidad que estaba cambiando, y se reduce al acortar el paso.

De ahí sale la regla práctica más importante del bloque: **ningún resultado de simulación se interpreta antes de comprobar la convergencia**. Corre con h, con h/2 y con h/4. Si la conclusión cambia, todavía no tienes una conclusión. Y hay algo peor que la imprecisión, que es la inestabilidad. En la misma ecuación, pero con una tasa de 2,5 y h = 1, cada paso multiplica el stock por −1,5: la solución numérica cambia de signo y crece en amplitud, cuando la solución verdadera decae suavemente a cero. Un estudiante desprevenido ve oscilaciones crecientes y escribe un párrafo sobre la inestabilidad del régimen. Lo inestable era su método. Strogatz ofrece la introducción más clara a cómo pensar estos flujos antes y además de calcularlos (Strogatz, 2015).

Lo que cuesta es mantener separadas dos preguntas: si el computador resuelve bien la ecuación y si la ecuación describe bien la sociedad. La convergencia contesta la primera y no dice una palabra sobre la segunda. También cuesta recordar que, con fuentes anuales o decenales, el paso de integración y la resolución de los datos son cosas distintas: puedes y debes integrar mucho más fino de lo que observas.

La clase toma los stocks y flujos de C049 y les da movimiento, con una sola variable. La siguiente pone dos variables a depender una de la otra, que es donde empieza lo interesante.

### C051 · Sistemas acoplados y equilibrio

![Sistemas acoplados y equilibrio, en un dibujo](../../assets/diagramas/clases/C051.svg)

*[Abrir la clase C051 completa →](C051-sistemas-acoplados-y-equilibrio.md)*

¿Qué ocurre cuando la velocidad de cada variable depende del valor de la otra? La población cambia según los recursos del Estado y los recursos cambian según la población. Ya no puedes resolver una y después la otra; tienes que avanzar ambas a la vez.

La primera herramienta es buscar los **puntos fijos**: los estados en que todas las derivadas son cero a la vez y, por tanto, nada se mueve. Si x′ = 2 − 0,5x e y′ = 1 − y, el punto fijo es x = 4, y = 1. Geométricamente, cada ecuación igualada a cero traza una curva en el plano de estados, llamada nulclina, y los equilibrios están donde las curvas se cruzan. Aprender a dibujar ese plano, con flechas que indican hacia dónde se mueve el sistema en cada región, da más comprensión que decenas de series temporales.

La segunda herramienta es preguntar por la **estabilidad**. Un equilibrio es localmente estable si, empujado un poco, el sistema vuelve. Una canica en el fondo de un cuenco y una canica sobre la cima de una loma están ambas en equilibrio, pero solo una resistirá que soples. La técnica estándar consiste en aproximar el sistema cerca del punto por uno lineal y examinar sus autovalores: partes reales negativas indican retorno, alguna positiva indica alejamiento y una parte imaginaria indica que el movimiento tiene componente giratoria, es decir, oscilaciones que se amortiguan o se amplifican. Puedes hacer el bloque sin dominar el álgebra, siempre que entiendas qué se está preguntando.

El ejemplo histórico natural es la discusión sobre la «estabilidad» de un orden político. La clase te obliga a desdoblar la palabra. ¿Se quiere decir que el régimen cambia poco, que volvería a su estado tras una perturbación pequeña o que volvería tras una grande? Un sistema puede tener dos equilibrios estables, uno de Estado fuerte y otro de Estado mínimo, cada uno con su cuenca de atracción. Entonces un choque moderado se absorbe y uno algo mayor traslada la sociedad a la otra cuenca, de donde no regresa aunque el choque cese.

Lo que cuesta es no ontologizar el equilibrio. Es una propiedad de las ecuaciones con parámetros fijos, y nada garantiza que una sociedad real se haya encontrado jamás en uno. Esta clase prolonga el método numérico de C050 con preguntas cualitativas y prepara la de C052: qué pasa con los equilibrios cuando los parámetros dejan de estar fijos.

### C052 · No linealidad, bifurcación y caos

![No linealidad, bifurcación y caos, en un dibujo](../../assets/diagramas/clases/C052.svg)

*[Abrir la clase C052 completa →](C052-no-linealidad-bifurcacion-y-caos.md)*

La pregunta es cómo puede una causa pequeña tener un efecto enorme sin que haya error, milagro ni variable oculta. Hay dos respuestas distintas, y confundirlas arruina muchas discusiones.

La primera es la **bifurcación**. Al variar lentamente un parámetro, los equilibrios de un sistema pueden aparecer, desaparecer o cambiar de estabilidad. Mientras el parámetro está lejos del valor crítico, moverlo hace poco. Al cruzarlo, el comportamiento cualitativo cambia: donde había reposo hay oscilación, o donde había dos estados posibles queda uno. La causa del cambio fue gradual y el cambio es brusco. Para la historia esto ofrece una alternativa formal a la búsqueda del gran acontecimiento desencadenante.

La segunda es la **sensibilidad a las condiciones iniciales**, la marca del caos determinista. Aquí los parámetros están fijos y lo que varía es el punto de partida. El ejemplo canónico es el mapa logístico, x(t+1) = r·x(t)·(1 − x(t)) (May, 1976). Con r = 2,8, casi cualquier valor inicial entre 0 y 1 termina en el mismo punto. Con r = 3,2, la serie acaba alternando entre dos valores. Con r = 3,5, entre cuatro. Con r = 3,9, no se asienta: dos trayectorias que parten de 0,200000 y 0,200001 van juntas durante unas cuantas iteraciones y después no se parecen en nada. Hazlo en una hoja de cálculo; es un cuarto de hora y no se olvida. Lorenz había encontrado el mismo fenómeno en un sistema continuo de tres variables (Lorenz, 1963).

Lo que cuesta entender es el alcance. Que existan sistemas caóticos no prueba que la historia sea caótica. Demostrar caos en una serie corta y ruidosa es extraordinariamente difícil, porque el ruido aleatorio también produce irregularidad. Y que dos trayectorias se separen en los primeros pasos no basta: eso ocurre también en sistemas que no son caóticos, cerca de un punto inestable. La conclusión defendible es más modesta: para ciertos sistemas existe un horizonte más allá del cual el pronóstico de estados particulares se degrada, aunque propiedades estadísticas, como el rango de valores o la duración típica de los ciclos, puedan seguir siendo predecibles.

Esta clase radicaliza la noción de estabilidad de C051. Y crea la necesidad de la siguiente: si pequeñas diferencias importan, simular una sola vez con un solo juego de valores es indefendible.

### C053 · Monte Carlo e incertidumbre

![Monte Carlo e incertidumbre, en un dibujo](../../assets/diagramas/clases/C053.svg)

*[Abrir la clase C053 completa →](C053-monte-carlo-e-incertidumbre.md)*

Nunca conoces los parámetros de un modelo histórico. Sabes, con suerte, que la tasa de crecimiento demográfico estaba probablemente dentro de cierto rango. La pregunta de la clase es qué puedes decir sobre el comportamiento del modelo cuando sus entradas son inciertas.

La idea central es muy simple. En lugar de elegir un valor, declaras una distribución para cada parámetro incierto, sorteas un juego de valores, corres el modelo, guardas el resultado y repites miles de veces. Lo que obtienes es una distribución de trayectorias, y sobre ella calculas cuantiles: la mediana, la banda que contiene el 90% central, la fracción de corridas en que hubo colapso antes de cierto año. Es la misma idea de resolver por muestreo lo que no se puede resolver analíticamente.

Un ejemplo muestra por qué el promedio es un mal resumen. Supón que en la mitad de las corridas el Estado se mantiene con 100 unidades de recursos y en la otra mitad se derrumba a 0. La trayectoria media termina en 50, un valor que no aparece en ninguna corrida. Quien publique la media habrá descrito un declive moderado que su propio modelo considera casi imposible. Mira siempre una muestra de trayectorias individuales antes de resumirlas.

El paso siguiente es el **análisis de sensibilidad**: averiguar qué parte de la dispersión del resultado se debe a cada entrada. Mover los parámetros de a uno alrededor de un valor central es intuitivo y puede engañar gravemente en modelos no lineales, porque ignora las interacciones. Los métodos globales, que varían todo a la vez y descomponen la varianza, son el estándar; Saltelli y sus coautores los explican de manera accesible (Saltelli et al., 2008).

Lo que cuesta entender es el estatuto de los intervalos. Que el 90% de tus corridas caiga dentro de una banda no significa que haya un 90% de probabilidad de que la realidad estuviera ahí. La banda está condicionada a tus ecuaciones y a las distribuciones que elegiste. Cubre la incertidumbre paramétrica y deja intacta la estructural. Por lo mismo, hay que declarar la semilla aleatoria, comprobar que los cuantiles no cambian con otra semilla y justificar cada distribución.

La clase responde al problema abierto por C052. Deja otro: has propagado incertidumbre hacia adelante, de parámetros a resultados. C054 pregunta por el camino inverso.

### C054 · Calibración e identificabilidad

![Calibración e identificabilidad, en un dibujo](../../assets/diagramas/clases/C054.svg)

*[Abrir la clase C054 completa →](C054-calibracion-e-identificabilidad.md)*

Tienes un modelo y una serie observada. Buscas los valores de los parámetros que hacen que el modelo se parezca lo más posible a la serie y los encuentras. ¿Qué has averiguado? La pregunta de esta clase es esa, y la respuesta suele ser: menos de lo que parece.

El concepto central es la **identificabilidad**. Un parámetro está identificado si valores distintos del parámetro producen observaciones distintas. El ejemplo mínimo lo dice todo: si el modelo es y = (a + b)·t y observas sin error que y crece dos unidades por año, sabes que a + b = 2. El par (0,5; 1,5) y el par (1; 1) ajustan perfectamente. Ninguna cantidad adicional de datos del mismo tipo los distinguirá. Esa es falta de identificabilidad **estructural**, inscrita en las ecuaciones. Existe además la **práctica**: parámetros que en principio se distinguen, pero cuyos efectos son tan parecidos, dadas la longitud y el ruido de tu serie, que de hecho no puedes separarlos.

En un modelo de ciclo secular esto aparece enseguida. Una población puede frenar su crecimiento porque la tierra es escasa o porque la inseguridad es alta. Si solo observas la población, la productividad de la tierra y la sensibilidad a la inseguridad pueden compensarse mutuamente a lo largo de un valle entero de combinaciones con casi el mismo error. Los hidrólogos conocen el problema desde hace mucho bajo el nombre de **equifinalidad**, y Keith Beven ha argumentado que la respuesta correcta es conservar el conjunto de modelos aceptables en lugar de coronar al de mejor ajuste (Beven, 2006).

Hay tres salidas razonables. Traer información independiente que fije un parámetro, por ejemplo, rendimientos agrícolas estimados por arqueobotánica. Observar una segunda variable que los dos mecanismos predigan de manera distinta, por ejemplo, salarios. O reformular la conclusión en términos de la combinación que sí está identificada y renunciar a hablar de sus componentes.

Lo que cuesta es emocional tanto como técnico. Un buen ajuste se siente como una confirmación. Acostúmbrate a dibujar la superficie de error antes de reportar el mínimo, y a hacer la prueba de recuperación con datos sintéticos antes de tocar los históricos. Esta clase invierte la dirección de C053 y abre la secuencia final del bloque, que aplica todo lo anterior a modelos con contenido histórico explícito, empezando por C085.

### C085 · Depredador-presa y modelos de población y Estado

![Depredador-presa y modelos de población y Estado, en un dibujo](../../assets/diagramas/clases/C085.svg)

*[Abrir la clase C085 completa →](C085-depredador-presa-y-modelos-de-poblacion-y-estado.md)*

La pregunta es si la analogía más influyente de la cliodinámica matemática soporta el peso que se le pone. ¿En qué sentido se parecen un zorro y un recaudador?

Conviene conocer primero el original. Las presas crecen por sí solas y disminuyen en proporción a sus encuentros con depredadores; los depredadores mueren por sí solos y crecen en proporción a esos mismos encuentros (Lotka, 1925; Volterra, 1926). El sistema tiene un equilibrio de coexistencia rodeado de órbitas cerradas: oscila para siempre, con los depredadores retrasados respecto de las presas, y la amplitud queda fijada por las condiciones iniciales. Esta última propiedad es frágil. Basta añadir un poco de competencia entre las presas para que las oscilaciones se amortigüen y el sistema vaya al reposo. Que el modelo clásico cicle es, en parte, consecuencia de una idealización.

La traslación histórica toma al menos tres formas, que la clase separa. En la del **Estado extractivo**, el aparato fiscal crece con lo que saca a los productores y su extracción reduce la población productiva: es la traducción literal. En la del **Estado protector**, el aparato extrae y a la vez reduce las pérdidas por guerra y desorden, de modo que la relación deja de ser puramente depredadora; es la base de modelos fiscal-demográficos como los de Turchin (Turchin, 2003). En la de **población e inestabilidad**, el lugar del depredador lo ocupa la violencia interna (Turchin y Korotayev, 2006). Cambiar esa relación cambia la matemática y también lo que se predice.

Un ejercicio ilustra bien el punto. Escribe tres variantes: una en que el Estado solo extrae, otra en que extrae y protege, y una tercera en que protege pero su gasto crece con la población. Integra las tres con parámetros del mismo orden y compara. Obtendrás comportamientos distintos a partir de relatos que, contados en voz alta, sonarían casi idénticos.

Lo que cuesta entender es qué cuenta como evidencia a favor. El desfase entre dos series, con una adelantada a la otra, es compatible con el mecanismo depredador-presa, pero también con dos variables que responden con distinta lentitud a una tercera. Una prueba más exigente pregunta si la tasa de cambio de cada variable depende del nivel de la otra, con el signo predicho, y si eso se sostiene en casos que no se usaron para formular el modelo.

La clase pone contenido en el aparato de C049 a C054. Y señala un ingrediente que hasta ahora ha estado implícito, el tiempo que tardan las cosas en hacer efecto, que es el tema de C086.

### C086 · Retardos, oscilaciones y ciclos endógenos

![Retardos, oscilaciones y ciclos endógenos, en un dibujo](../../assets/diagramas/clases/C086.svg)

*[Abrir la clase C086 completa →](C086-retardos-oscilaciones-y-ciclos-endogenos.md)*

¿Por qué un sistema que se corrige a sí mismo puede oscilar? La respuesta intuitiva la conoces de la ducha con caño largo: abres el agua caliente, no pasa nada, abres más, y cuando por fin llega te quemas; cierras, no pasa nada, cierras más, y te congelas. Cada decisión era razonable dada la información disponible. La oscilación la produce el retraso.

Esa es la idea central: un bucle compensador con retardo suficiente sobrepasa su objetivo. G. Evelyn Hutchinson la incorporó temprano a la ecología al hacer que el freno al crecimiento de una población dependiera de su tamaño en un momento anterior (Hutchinson, 1948). En esa ecuación logística con retardo, con tasa de crecimiento r y retardo τ, todo depende del producto rτ: si es pequeño, la población se acerca suavemente a su límite; si es mayor, se acerca con oscilaciones que se apagan; y si supera π/2, aproximadamente 1,57, el equilibrio pierde estabilidad y aparece un ciclo sostenido. Es una bifurcación, de modo que C052 reaparece aquí.

El vocabulario histórico está lleno de retardos. Quien nace hoy presiona el mercado de trabajo dentro de quince o veinte años. Un aspirante a cargo de élite tarda una generación en formarse y otra en jubilarse. La deuda contraída en una guerra se paga durante décadas. La memoria de una guerra civil puede contener la violencia mientras vivan quienes la recuerdan. Parte del atractivo de la teoría de los ciclos seculares es que ofrece retardos de la magnitud adecuada para producir periodos largos.

En la práctica, un retardo puede modelarse de dos maneras que no son equivalentes: como demora fija, donde lo que entra sale exactamente τ años después, o como una cadena de stocks intermedios, donde la salida se reparte en el tiempo. Sterman dedica un tratamiento detallado a la diferencia (Sterman, 2000). La elección puede decidir si tu modelo oscila, así que es un supuesto que se declara y se prueba.

Lo que cuesta es resistirse a ver ciclos. El ojo humano encuentra periodicidad en ruido suavizado, y ciertos procedimientos, como aplicar medias móviles, pueden fabricarla. Antes de buscar un mecanismo para una oscilación, hay que preguntar con cuántos ciclos completos se cuenta, qué tratamiento se aplicó a la serie y si un proceso aleatorio persistente produciría algo igual de convincente. La clase completa el modelo de C085 y prepara la última pregunta: si el sistema se acerca a un cambio de régimen, ¿se podría notar antes?

### C087 · Señales de alerta temprana y puntos de inflexión

![Señales de alerta temprana y puntos de inflexión, en un dibujo](../../assets/diagramas/clases/C087.svg)

*[Abrir la clase C087 completa →](C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md)*

La última clase formula la pregunta más tentadora del bloque: ¿existen síntomas medibles de que un sistema está por cambiar de régimen?

Hay una razón teórica para pensar que a veces sí. Cerca de ciertas bifurcaciones, la fuerza que devuelve el sistema a su equilibrio se debilita, y la recuperación tras perturbaciones pequeñas se vuelve cada vez más lenta. El fenómeno se llama **enlentecimiento crítico** y deja huellas estadísticas: la autocorrelación de la serie aumenta, porque cada valor se parece más al anterior, y la varianza crece, porque las perturbaciones se acumulan antes de disiparse. Scheffer y un amplio grupo de coautores reunieron la teoría y la evidencia en lagos, clima, ecosistemas y otros sistemas (Scheffer et al., 2009). Puedes reproducirlo tú: simula un modelo con bifurcación, acerca lentamente el parámetro al valor crítico, añade ruido pequeño y calcula ambos indicadores en ventanas móviles.

El salto a la historia es inmediato y peligroso. Si las sociedades tienen puntos de inflexión, quizá la conflictividad menor o la volatilidad de precios se comporten de ese modo antes de una revolución. La clase te da cuatro razones para frenar. Primera, no toda transición abrupta proviene de una bifurcación con enlentecimiento: un choque externo grande llega sin aviso. Segunda, la varianza y la autocorrelación pueden subir por motivos ajenos, incluido un cambio en la calidad del registro: si los cronistas escriben más a medida que se acerca la crisis, la señal está en los cronistas. Tercera, los resultados dependen de decisiones de análisis, como el ancho de la ventana y la manera de quitar la tendencia. Cuarta, el sesgo de selección: si buscas la señal retrospectivamente en series que sabes que terminaron en colapso, encontrarás señales incluso en sistemas donde el colapso fue una fluctuación casual. Boettiger y Hastings llamaron a esto una forma de la falacia del fiscal (Boettiger y Hastings, 2012).

Lo que cuesta entender es la diferencia entre P(señal | colapso) y P(colapso | señal). Aunque la primera fuera alta, la segunda puede ser muy baja si los colapsos son raros y las señales comunes. Una alarma se evalúa contando también las veces que sonó y no pasó nada.

Con esta clase se cierra el bloque: usa la bifurcación de C052, el muestreo de C053 y la cautela de C054. Y conecta con B10, donde la evaluación de predicciones de conflicto convierte esa cautela en procedimiento.

## ⚖️ Debates abiertos

![Cinco debates abiertos del bloque: si la historia tiene reglas estables, para qué sirve un modelo no validable, cuánta complejidad usar, qué hacer con modelos que ajustan igual y si es legítima la alerta temprana](../../assets/diagramas/bloques/B09-debate.svg)

El primer debate es **si la historia tiene la clase de dinámica que estos modelos suponen**. Un sistema de ecuaciones diferenciales presupone que hay un estado, descrito por pocas variables agregadas, y reglas estables que gobiernan su cambio. Muchos historiadores sostienen que las reglas mismas cambian por efecto de lo que ocurre: la gente aprende, inventa instituciones, lee sobre revoluciones anteriores y actúa para evitar la siguiente. La respuesta habitual desde la cliodinámica es que esto limita el dominio de aplicación sin vaciarlo, y que las sociedades agrarias ofrecen regularidades materiales suficientemente persistentes. Es una respuesta razonable que traslada la carga: hay que decir, antes de ver el ajuste, para qué sociedades y qué periodos se afirma que valen las reglas.

El segundo es **para qué sirve un modelo que no se puede validar**. Si se acepta el argumento de Oreskes y sus coautores (Oreskes, Shrader-Frechette y Belitz, 1994), la concordancia con datos no establece la verdad del modelo. Una posición concluye que los modelos históricos deben juzgarse como instrumentos de razonamiento: sirven para descubrir que un argumento era incoherente, que necesitaba un supuesto no declarado o que implicaba algo absurdo. Otra posición considera que eso es demasiado cómodo, porque inmuniza al modelo contra la refutación y, a la vez, se sigue citando como apoyo empírico de la teoría. La pregunta útil para cualquier artículo es cuál de los dos usos está haciendo, y si cambia de uso a mitad de camino.

El tercero es **cuánta complejidad es la adecuada**. Los modelos mínimos son transparentes, se pueden barrer enteros y dejan ver qué mecanismo produce qué. Los modelos grandes incorporan lo que cualquier especialista consideraría indispensable y, a cambio, acumulan parámetros que nadie puede identificar. La controversia alrededor de *The Limits to Growth* ya contenía esta discusión (Meadows et al., 1972). No tiene solución general. Sí tiene una regla de procedimiento defendible: cada variable añadida debe venir con la observación que permitiría descubrir que sobra.

El cuarto es **qué hacer con la equifinalidad**. Beven propone aceptar muchos modelos a la vez y trabajar con el conjunto (Beven, 2006). Sus críticos han objetado que los criterios para declarar aceptable a un modelo pueden ser subjetivos y que las bandas resultantes no tienen una interpretación probabilística clara. En historia el problema se agrava, porque los modelos rivales suelen diferir en estructura y no solo en parámetros, y el conjunto de estructuras posibles no está acotado.

El quinto es **la legitimidad de la alerta temprana en sistemas sociales**. Hay quienes piensan que incluso un indicador imperfecto puede orientar políticas preventivas. Hay quienes señalan que una alarma de inestabilidad en manos de un gobierno puede servir para justificar represión preventiva, que el propio anuncio puede alterar el resultado y que la tasa de falsas alarmas en eventos raros hace temeraria cualquier aplicación (Boettiger y Hastings, 2012). Aquí el desacuerdo es a la vez estadístico y ético, y no conviene fingir que la mejora de los métodos resolverá la segunda parte.

## 🛠️ Cómo estudiar este bloque

Trabaja con dos ventanas abiertas: un cuaderno de cómputo y un cuaderno de papel. En el de papel, escribe antes de cada simulación qué esperas que ocurra y por qué. Después corre. Las discrepancias entre predicción y resultado son donde se aprende, y si no anotaste la predicción tu memoria la reescribirá.

Sigue el orden de las clases hasta C054 sin saltos. De C085 a C087 puedes moverte con más libertad, aunque conviene terminar por alerta temprana. Calcula a mano los tres primeros pasos de todo modelo nuevo. Programa tu propio Euler antes de usar un integrador de biblioteca; son diez líneas y después sabrás qué le estás pidiendo a la biblioteca.

Para leer, empieza por los primeros capítulos de Strogatz para la intuición geométrica, sigue con Sterman para stocks y retardos, y deja Turchin para cuando ya hayas construido un modelo propio: su libro se lee de otra manera cuando conoces los problemas por experiencia. El artículo de May es corto y puedes leerlo entero en una sesión.

Lleva el caso en paralelo desde la primera semana. Al terminar C049 ya puedes tener el diagrama; al terminar C050, una versión que corre; al terminar C054, la prueba de recuperación. Dejarlo para el final lo convierte en un trámite.

Si estudias con otra persona, hagan este ejercicio: cada uno genera una serie con un modelo secreto y el otro intenta adivinar el mecanismo a partir de la serie sola.

## ⚠️ Riesgos característicos

**Creer un modelo porque reproduce la forma de una serie.** Reconocerás el riesgo por una frase: «y el modelo captura muy bien el patrón». El antídoto es preguntar qué otro modelo, con un mecanismo incompatible, también lo capturaría, e intentar construirlo antes de escribir la frase.

**Confundir un artefacto numérico con un hallazgo.** Oscilaciones que dependen del paso de integración, stocks que se vuelven negativos sin que eso tenga sentido, colapsos que ocurren porque una división se acerca a cero. Toda conducta llamativa se somete a la prueba de reducir el paso y a la de revisar unidades y límites antes de recibir una interpretación.

**Leer señales de alerta temprana como alarmas fiables.** Un aumento de autocorrelación es un aumento de autocorrelación. Para llamarlo alarma hace falta conocer la tasa de falsos positivos en series que no terminaron en crisis.

**Ajustar la historia al modelo.** Cuando la simulación no coincide con los datos, siempre hay una fuente dudosa, una fecha discutible o un caso que «en realidad es especial». Cada exclusión puede ser legítima; la sucesión de exclusiones decididas después de ver el ajuste no lo es. Registra los criterios antes.

## ✅ Para dar el bloque por cerrado

El producto de cierre es un modelo de dos o tres variables documentado, con barrido de parámetros y la lista de lo que no puede decidir. Puedes darlo por terminado cuando respondes afirmativamente a lo siguiente.

- Otra persona puede leer tus ecuaciones, con unidades y supuestos, y regenerar tus figuras.
- Comprobaste convergencia y puedes mostrar que la conclusión no depende del paso.
- Sabes en qué región de parámetros el comportamiento principal aparece y en cuál desaparece.
- Propagaste incertidumbre y reportas cuantiles y trayectorias individuales además de resúmenes.
- Hiciste la prueba de recuperación con datos sintéticos y puedes nombrar qué parámetros no se recuperan.
- Tienes al menos un modelo rival con otro mecanismo y dices qué observación los distinguiría.
- Puedes explicar en cinco minutos, sin notación, por qué tu sistema hace lo que hace.

Si falla el último punto, vuelve al modelo y quítale cosas.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - C049 y C050 enseñan a escribir el modelo y a calcularlo sin inventar resultados.
> - C051 y C052 explican equilibrios, umbrales y caos.
> - C053 trata la incertidumbre corriendo el modelo muchas veces.
> - C054 pregunta si los datos alcanzaban para conocer los parámetros.
> - C085 y C086 estudian de dónde pueden salir los ciclos.
> - C087 pone a prueba la idea de avisos antes de un colapso.
>
> **Si te quedas con una sola idea:** un modelo sirve para descubrir qué estabas suponiendo sin darte cuenta.
>
> 💡 **Tip:** Es el bloque con más matemática. En una primera pasada quédate con qué pregunta responde cada clase y deja las derivaciones para la segunda.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Beven, K. (2006). *A manifesto for the equifinality thesis*. Journal of Hydrology. — La formulación más directa del problema de los muchos modelos que ajustan igual; lee la primera mitad con C054.
- Boettiger, C. y Hastings, A. (2012). *Early warning signals and the prosecutor's fallacy*. Proceedings of the Royal Society B. — El antídoto contra la lectura retrospectiva de alarmas; imprescindible junto a C087.
- Turchin, P. (2003). *Historical Dynamics: Why States Rise and Fall*. Princeton University Press. — Los modelos formales de población, Estado y élites; léelo después de construir un modelo propio.
- Hutchinson, G. E. (1948). *Circular causal systems in ecology*. Annals of the New York Academy of Sciences. — Antecedente clásico de la retroalimentación con retardo en poblaciones; útil para C086.
- Lorenz, E. N. (1963). *Deterministic nonperiodic flow*. Journal of the Atmospheric Sciences. — El artículo de la sensibilidad a condiciones iniciales; lee la introducción y mira las figuras.
- Lotka, A. J. (1925). *Elements of Physical Biology*. Williams & Wilkins. — Una de las dos fuentes originales del modelo depredador-presa; consultar para contexto.
- Meadows, D. H., Meadows, D. L., Randers, J. y Behrens, W. W. (1972). *The Limits to Growth*. Universe Books. — El caso más célebre y discutido de modelización de sistemas sociales a gran escala; léelo preguntando qué conclusiones estaban en los supuestos.
- May, R. M. (1976). *Simple mathematical models with very complicated dynamics*. Nature. — Bifurcaciones y caos con una ecuación de una línea; la mejor primera lectura para C052.
- Volterra, V. (1926). *Fluctuations in the abundance of a species considered mathematically*. Nature. — La versión breve en inglés de la otra fuente original del modelo depredador-presa; acompaña C085.
- Oreskes, N., Shrader-Frechette, K. y Belitz, K. (1994). *Verification, validation, and confirmation of numerical models in the earth sciences*. Science. — Qué puede y qué no puede significar que un modelo esté validado; leer entero.
- Saltelli, A., Ratto, M., Andres, T., Campolongo, F., Cariboni, J., Gatelli, D., Saisana, M. y Tarantola, S. (2008). *Global Sensitivity Analysis: The Primer*. Wiley. — Manual de análisis de sensibilidad global; comienza por el capítulo introductorio.
- Scheffer, M., Bascompte, J., Brock, W. A., Brovkin, V., Carpenter, S. R., Dakos, V., Held, H., van Nes, E. H., Rietkerk, M. y Sugihara, G. (2009). *Early-warning signals for critical transitions*. Nature. — La síntesis de referencia sobre enlentecimiento crítico; leer antes que a sus críticos.
- Sterman, J. D. (2000). *Business Dynamics: Systems Thinking and Modeling for a Complex World*. Irwin/McGraw-Hill. — El manual más completo sobre stocks, flujos y retardos; los ejemplos son empresariales y se trasladan bien.
- Strogatz, S. H. (2015). *Nonlinear Dynamics and Chaos*. Westview Press. — La mejor introducción a puntos fijos, estabilidad y bifurcaciones; empieza por los sistemas unidimensionales.
- Turchin, P. y Korotayev, A. (2006). *Population dynamics and internal warfare: A reconsideration*. Social Evolution & History. — La versión del modelo en que la violencia interna ocupa el lugar del depredador; acompaña C085.
- Turchin, P. y Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — La contrastación histórica de los ciclos estructural-demográficos; lee la introducción y un caso completo.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08 · Teoría estructural-demográfica](../B08-teoria-estructural-demografica/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B10 · Agentes, redes e inteligencia artificial →](../B10-agentes-redes-e-inteligencia-artificial/README.md) |
