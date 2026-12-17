| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02 · Fuentes, historia y datos](../B02-fuentes-historia-y-datos/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B04 · Estadística y causalidad →](../B04-estadistica-y-causalidad/README.md) |

# B03 · Matemáticas para sistemas sociales

> *La matemática mínima para no decir disparates con números*

**8 clases** · [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la matemática mínima para no decir disparates con números: tasas, crecimiento, índices, desigualdad, redes y probabilidades. Todo se practica en Puerto Ejemplo, una ciudad inventada, para que puedas concentrarte en el cálculo sin pelear con las fuentes.
>
> **Piénsalo así.** Es como aprender a manejar en un estacionamiento vacío antes de salir a la Alameda. Puerto Ejemplo es ese estacionamiento: puedes equivocarte, ver por qué te equivocaste y volver a intentarlo.
>
> **Al terminar vas a poder** leer una cifra sobre una sociedad y darte cuenta de qué mide, qué esconde y qué cálculo corresponde hacer.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B03](../../assets/diagramas/bloques/B03.svg)

## 📋 Las 8 clases

| ID | Clase | Evidencia |
|---|---|---|
| C013 | [Magnitudes, tasas y unidades](C013-magnitudes-tasas-y-unidades.md) | `METODO` |
| C014 | [Crecimiento exponencial](C014-crecimiento-exponencial.md) | `METODO` |
| C015 | [Funciones logísticas y límites](C015-funciones-logisticas-y-limites.md) | `METODO` |
| C016 | [Normalización e índices](C016-normalizacion-e-indices.md) | `METODO` |
| C017 | [Desigualdad y concentración](C017-desigualdad-y-concentracion.md) | `METODO` |
| C018 | [Matrices y redes sociales](C018-matrices-y-redes-sociales.md) | `METODO` |
| C075 | [Leyes de potencia, colas pesadas y escalamiento](C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md) | `DEBATIDA` |
| C076 | [Procesos estocásticos y cadenas de Markov](C076-procesos-estocasticos-y-cadenas-de-markov.md) | `METODO` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B03](../../labs/B03.md).

## 📚 Al terminar podrás

1. Comprobar unidades y órdenes de magnitud antes de interpretar
2. Distinguir crecimiento exponencial, logístico y de ley de potencia
3. Construir un índice y medir su sensibilidad a las decisiones
4. Calcular e interpretar medidas de desigualdad
5. Representar relaciones como matrices, redes y cadenas de Markov

## 🎯 De qué trata este bloque

Un titular dice que los homicidios en una ciudad «aumentaron un 50 %». Otro, sobre la misma ciudad y el mismo año, dice que la tasa de homicidios bajó. Los dos pueden ser verdaderos: basta con que los homicidios hayan pasado de cuarenta a sesenta mientras la población se duplicaba. Nadie ha mentido y, sin embargo, un lector sale creyendo que la ciudad se volvió más peligrosa y el otro que se volvió más segura. La distancia entre esas dos creencias cabe entera en un denominador.

Este bloque se ocupa de esa clase de distancias. Su lema es «la matemática mínima para no decir disparates con números», y cada palabra cuenta. *Mínima*, porque no vas a demostrar teoremas ni a necesitar más cálculo del que puedas seguir con papel, lápiz y una calculadora. *No decir disparates*, porque el objetivo es defensivo antes que ofensivo: la mayoría de los errores cuantitativos en historia y ciencias sociales son errores de unidad, de base, de escala o de supuesto, y se cometen mucho antes de llegar a ningún modelo sofisticado. *Con números*, porque vas a calcularlos tú.

Hay una idea que organiza el bloque entero y conviene tenerla desde el principio: toda operación matemática sobre una sociedad es una afirmación sobre esa sociedad. Cuando divides revueltas por habitantes, afirmas que la población expuesta es el denominador relevante. Cuando ajustas una exponencial, afirmas que la tasa de crecimiento es constante. Cuando ajustas una logística, afirmas que hay un techo y que no se mueve. Cuando sumas cinco indicadores en un índice de fragilidad, afirmas que se compensan entre sí al tipo de cambio que fijaron tus pesos. Cuando resumes una distribución de ingresos en un Gini, afirmas que te da igual en qué parte de la distribución está la desigualdad. Cuando calculas una centralidad, afirmas que algo circula por esos vínculos. Cuando ajustas una ley de potencia, afirmas que los sucesos gigantes pertenecen al mismo proceso que los pequeños. Cuando escribes una cadena de Markov, afirmas que el pasado no importa una vez que conoces el presente.

La mayoría de esas afirmaciones son discutibles y algunas, para un caso dado, son obviamente falsas. Eso no invalida las herramientas. Los modelos se usan para pensar precisamente porque simplifican, y una de las virtudes de escribirlos es que obligan a ver qué se está suponiendo, algo que Lave y March convirtieron en el centro de su introducción clásica a los modelos en ciencias sociales (Lave y March, 1975). Por eso cada herramienta se presenta aquí junto con la situación en que deja de servir. Esa suele ser la parte que falta en los manuales, y es la parte que te va a proteger.

Las ocho clases están ordenadas por dependencia. Primero, qué es una magnitud: stocks, flujos, tasas y unidades (C013). Después, qué ocurre cuando una tasa se mantiene en el tiempo, que es el crecimiento exponencial (C014), y qué ocurre cuando no puede mantenerse, que es la saturación logística (C015). Luego vienen dos clases sobre resumir: combinar variables heterogéneas en un índice (C016) y reducir una distribución a una medida de desigualdad (C017). Después, qué hacer cuando lo importante está en las relaciones entre unidades: matrices y redes (C018). Y finalmente, dos clases sobre mundos donde la intuición falla de manera sistemática: distribuciones de cola pesada, donde un solo suceso puede pesar más que todos los demás juntos (C075), y procesos estocásticos, donde la misma regla produce historias distintas (C076).

Todo se practica sobre Puerto Ejemplo, una ciudad ficticia observada durante dos siglos. Volveremos sobre ella más abajo, pero la decisión de fondo merece anunciarse ya: con una ciudad inventada se conoce la verdad, y conocer la verdad permite hacer algo imposible con el pasado real, que es comprobar cuándo un cálculo correcto conduce a una conclusión falsa.

Si vienes de humanidades y la palabra «matemáticas» en el título te inquieta, debes saber que el requisito previo es saber operar con fracciones y porcentajes, leer un gráfico de dos ejes y tener paciencia con un exponente. Si vienes de ingeniería o de física, el riesgo es el opuesto: te va a parecer fácil y vas a querer saltártelo. Te propongo una prueba antes de hacerlo. Explica por qué la media de las tasas de mortalidad de diez provincias no es la tasa de mortalidad del reino, construye un contraejemplo con dos provincias y di cuál de las dos cifras usarías para qué pregunta. Si te sale de inmediato, ve rápido. Si no, este bloque es para ti.

## 🧭 De dónde viene el problema

![Línea de tiempo del bloque: de Malthus en 1798 a los métodos para ajustar leyes de potencia en 2009, con cada herramienta nacida de una disputa.](../../assets/diagramas/bloques/B03-origen.svg)

La idea de contar sociedades y operar con lo contado tiene una historia en la que casi cada herramienta de este bloque nació para resolver una disputa concreta.

Una de las primeras es la del crecimiento. En 1798, Thomas Robert Malthus publicó un ensayo cuyo argumento central descansa sobre el contraste entre dos leyes de crecimiento: la población, sin freno, se multiplica en proporción geométrica, mientras que la producción de alimentos aumentaría en proporción aritmética (Malthus, 1798). Se puede discutir casi todo en ese libro, incluidas sus conclusiones políticas, que sirvieron para justificar la dureza con los pobres. Pero el gesto matemático es de enorme alcance: comparar dos procesos por la forma de su crecimiento y deducir que, sea cual sea la ventaja inicial de uno, el otro lo alcanza.

Cuarenta años después, el matemático belga Pierre-François Verhulst propuso corregir la exponencial con un término que frena el crecimiento a medida que la población aumenta, y obtuvo la curva que hoy llamamos logística (Verhulst, 1838). Con ella entró en la demografía la idea de un límite. Y con la idea de un límite entró un problema que sigue vivo: quién fija el techo. Joel Cohen dedicó un libro entero a examinar las respuestas que se han dado a cuántas personas puede sostener la Tierra y mostró que dependen de supuestos sobre tecnología, nivel de vida e instituciones, es decir, de elecciones humanas (Cohen, 1995).

La medición de la desigualdad tiene su propia genealogía, en torno al cambio del siglo XIX al XX. Max Lorenz propuso en 1905 representar la concentración de la riqueza con una curva que relaciona proporciones acumuladas de población y de riqueza, y con ello permitió comparar países y épocas sin depender de la moneda ni del tamaño (Lorenz, 1905). Corrado Gini formuló en 1912 una medida de variabilidad basada en las diferencias entre todos los pares de observaciones, que terminaría asociada a esa curva (Gini, 1912). Décadas más tarde, Anthony Atkinson hizo explícito lo que estaba implícito desde el comienzo: toda medida sintética de desigualdad incorpora un juicio sobre cuánto nos importa una transferencia en la parte baja frente a una en la parte alta (Atkinson, 1970). El problema de los índices compuestos es una generalización de ese mismo descubrimiento.

Las redes llegaron por otra vía, desde la teoría de grafos, la sociometría y la antropología, y acabaron formando un cuerpo común con la física estadística y la informática (Newman, 2010). Para la historia, lo que ofrecen es la posibilidad de tratar la posición como variable: que una familia o un puerto importen por cómo están conectados, además de por lo que tienen.

Las colas pesadas entraron en el estudio de la violencia con Lewis Fry Richardson, un meteorólogo cuáquero que dedicó años a catalogar guerras y conflictos por su número de muertos y encontró que la distribución de tamaños era extraordinariamente asimétrica, con muchísimos episodios pequeños y unos pocos descomunales (Richardson, 1960). La afición posterior a encontrar leyes de potencia por todas partes obligó, a su vez, a establecer métodos para no encontrarlas donde no están (Clauset, Shalizi y Newman, 2009).

Por último, la idea de un proceso gobernado por probabilidades de transición entre estados se desarrolló a partir del trabajo de Andréi Markov a comienzos del siglo XX y es hoy materia estándar (Norris, 1997). Su llegada a la historia plantea la pregunta más filosófica del bloque: qué significa explicar una trayectoria cuando la misma regla habría podido producir otras.

Visto en conjunto, el bloque recorre dos siglos de gente intentando escribir con símbolos una intuición sobre la sociedad, descubriendo que funcionaba y descubriendo después que funcionaba demasiado bien, porque permitía creer cosas que los datos no decían. Aprender ambas mitades a la vez es más eficiente que aprenderlas en orden.

## 🏛️ El caso del bloque

![Puerto Ejemplo, la ciudad inventada de 8.000 a 272.000 habitantes, y las ocho preguntas que se le hacen, una por clase.](../../assets/diagramas/bloques/B03-caso.svg)

Puerto Ejemplo es una ciudad que no existe. Tiene un puerto, un interior agrícola, un cabildo que después será municipalidad y doscientos años de registros que hemos decidido que tiene: recuentos de población, ingresos fiscales, precios, salarios, padrones de propiedad, contratos entre comerciantes, incendios, motines y cambios de gobierno. Todas sus cifras son inventadas y se declaran como tales.

¿Por qué aprender con una ciudad falsa en un programa que insiste tanto en las fuentes? Porque en este bloque queremos aislar una clase de error. Cuando un cálculo sobre Valparaíso o sobre Potosí da un resultado extraño, puede ser culpa de la fuente, de la historia o de la matemática, y separar las tres cosas es difícil incluso para especialistas. En Puerto Ejemplo la fuente es perfecta por decreto y la historia la escribimos nosotros. Si sale un disparate, lo puso la operación. Es el mismo motivo por el que un método nuevo se prueba primero con datos simulados.

La ciudad da material a cada clase. Para C013, la mortalidad de dos barrios en 1875, con 23,75 por mil en el Puerto y 33,20 por mil en el Alto, una comparación que la composición por edades complica. Para C014, el plan de un ingeniero que en 1925 toma una ciudad de 98.000 habitantes, prolonga cien años el 2,7 % anual con que venía creciendo desde 1850 y obtiene más de un millón de personas, cuando en 2025 hay 272.000. Para C015, cinco ingenieros que estiman el techo de la misma ciudad en momentos distintos y llegan a respuestas incompatibles. Para C016, un «índice de estrés» de cuatro barrios en 1925, hecho con hacinamiento, mortalidad infantil y escolarización, en el que un cambio de pesos invierte el orden entre el Alto y el Puerto. Para C017, diez hogares en 1875 y diez en 1975, con un Gini que baja de 0,611 a 0,378 y una caída que casi se borra si faltaba registrar bien a un hogar rico. Para C018, la red de matrimonios entre seis familias hacia 1850, en la que una sola boda no registrada destruye el papel de puente que parecía tener un vínculo. Para C075, ocho fortunas de comerciantes, donde la mayor, de 1,6 millones, reúne el 53 % de la suma. Y para C076, la sucesión de años de calma, tensión e intervención, que puede escribirse como saltos entre tres estados.

La pregunta que recorre el caso es siempre la misma, hecha de ocho maneras: ¿qué puedes afirmar legítimamente sobre Puerto Ejemplo con esta operación, y qué frase parecida sería falsa? Conviene que te acostumbres a escribir las dos. La frase falsa vecina es la mejor documentación de un supuesto.

Cuando termines, haz el movimiento inverso. Elige una ciudad real que conozcas y pregúntate qué tendría que ser cierto de sus registros para poder hacerle cada uno de estos cálculos. Verás que casi toda la dificultad que se había retirado vuelve de golpe, y que vuelve bajo la forma de los problemas de B02. Ese es el orden correcto de las cosas: primero saber qué hace la herramienta en condiciones ideales, después saber qué le hacen las condiciones reales.

## 📖 Capítulo por capítulo

### C013 · Magnitudes, tasas y unidades

![Magnitudes, tasas y unidades, en un dibujo](../../assets/diagramas/clases/C013.svg)

*[Abrir la clase C013 completa →](C013-magnitudes-tasas-y-unidades.md)*

La pregunta es qué clase de número tienes delante, porque de eso depende qué operaciones puedes hacer con él.

La idea central es la distinción entre stock, flujo y tasa. Un stock se mide en un instante: los habitantes de Puerto Ejemplo el 1 de enero, la deuda del cabildo, los barcos en la bahía. Un flujo se mide durante un intervalo: nacimientos en un año, recaudación de un trimestre. Una tasa relaciona un cambio o un conteo con una base y un periodo: defunciones por mil habitantes y año. Las unidades viajan con el número y se operan como él. Si divides pesos por habitante y por año, el resultado tiene esas tres cosas dentro, y si al final de un cálculo las unidades no son las que esperabas, has encontrado un error antes de que te encuentre a ti.

Dos ejemplos conviene tenerlos para siempre. El primero: si el desempleo pasa del 8 % al 10 %, ha subido dos puntos porcentuales y también un 25 % en términos relativos, y elegir cuál de las dos frases escribir es elegir qué impresión dejas. El segundo: un barrio de mil habitantes tiene veinte muertes al año y otro de nueve mil tiene noventa. Sus tasas son 20 y 10 por mil. El promedio de las dos tasas es 15; la tasa de los dos barrios juntos es 110 por diez mil, es decir, 11 por mil. Las tasas se agregan ponderando por sus denominadores.

Lo que cuesta entender es que la elección del denominador es sustantiva. Motines por habitante, por habitante urbano o por varón adulto contestan preguntas distintas, y ninguna es la neutral. Antes de dividir, pregúntate quién podía protagonizar o padecer aquello que cuentas.

Cuesta también adquirir el reflejo del orden de magnitud. Antes de creer que el cabildo recaudaba tres millones de pesos, divide por la población y pregúntate si ese pago por cabeza es compatible con los salarios. Es el mismo argumento con que Ibn Jaldún desconfiaba de los ejércitos imposibles de los cronistas.

La clase recoge de B02 la obsesión por saber qué se contó y la traduce a álgebra elemental. Conduce a C014 con una pregunta inmediata: si ya sabes qué es una tasa de crecimiento anual, ¿qué ocurre cuando la dejas actuar cien años?

### C014 · Crecimiento exponencial

![Crecimiento exponencial, en un dibujo](../../assets/diagramas/clases/C014.svg)

*[Abrir la clase C014 completa →](C014-crecimiento-exponencial.md)*

La pregunta es qué implica que algo crezca a un porcentaje constante.

La idea central es que un crecimiento proporcional a lo que ya hay se compone. En tiempo discreto, $P_t = P_0(1+r)^t$; en tiempo continuo, $P_t = P_0 e^{rt}$. Con diez mil habitantes y un 2 % anual, una ciudad hipotética tendría 12.190 habitantes a los diez años, unos 26.900 a los cincuenta, unos 72.400 a los cien y unos 525.000 a los doscientos. Fíjate en la forma de esa secuencia: el primer siglo añade sesenta y dos mil personas y el segundo, con la misma regla, añade cuatrocientas cincuenta mil. La intuición humana extrapola sumando, y por eso se equivoca sistemáticamente con procesos que multiplican.

La herramienta mental que acompaña a la fórmula es el tiempo de duplicación, que es $\ln 2$ dividido por la tasa continua y se aproxima bien dividiendo 70 por la tasa en porcentaje. Al 2 %, algo se duplica en unos 35 años; al 0,5 %, en unos 140. Te permite auditar afirmaciones de cabeza: si alguien sostiene que una población preindustrial creció al 3 % durante tres siglos, está diciendo que se duplicó unas trece veces, es decir, que se multiplicó por miles.

El mismo aparato funciona hacia abajo y hacia atrás. Una población que cae a tasa constante tiene un tiempo de reducción a la mitad. Y conocidos dos stocks en dos fechas, la tasa media continua entre ellos es el logaritmo de su razón dividido por los años transcurridos.

Lo que cuesta entender es la diferencia entre describir y proyectar. Una tasa media entre 1800 y 1850 es un resumen legítimo de lo que ocurrió, aunque haya habido epidemias y oleadas migratorias por medio. Prolongarla hasta 1900 es una afirmación nueva: que las causas de esa tasa seguirán operando igual. Malthus construyó su argumento precisamente sobre la imposibilidad de que una progresión geométrica se sostenga con recursos que crecen de otro modo (Malthus, 1798).

Cuesta también leer gráficos en escala logarítmica, donde una exponencial es una recta y un cambio de pendiente es un cambio de tasa. Vale la pena dedicarle una tarde.

C013 te dio la tasa; esta clase le da tiempo. C015 pregunta lo que el ingeniero de 1925 no preguntó: qué ocurre cuando lo que crece empieza a estorbarse a sí mismo.

### C015 · Funciones logísticas y límites

![Funciones logísticas y límites, en un dibujo](../../assets/diagramas/clases/C015.svg)

*[Abrir la clase C015 completa →](C015-funciones-logisticas-y-limites.md)*

La pregunta es cómo se representa un crecimiento que se frena al acercarse a un límite.

La idea central cabe en una ecuación: $dP/dt = rP(1 - P/K)$. El primer factor es la exponencial de la clase anterior. El paréntesis es el freno: vale casi uno cuando la población es pequeña frente a la capacidad $K$, se acerca a cero cuando la población se aproxima a ella y se vuelve negativo si la supera. Con $r = 0{,}1$ anual y $K = 1.000$, una población de 500 crece a 25 personas por año, una de 900 crece a 9 y una de 1.100 decrece a 11. El máximo crecimiento absoluto ocurre en la mitad del techo. Verhulst escribió esta curva pensando en poblaciones humanas (Verhulst, 1838), y la misma forma se ha usado después para difusión de técnicas, alfabetización o adopción de una moneda.

En Puerto Ejemplo, cinco ingenieros ajustan la misma curva en momentos distintos. Con datos tempranos, uno obtiene un techo negativo, que no significa nada; otros llegan a unos 411.000, 309.000, 299.000 y 283.000 habitantes. La estimación se estabiliza a medida que la serie entra en la fase de frenado, es decir, cuando la respuesta ya era menos útil para planificar. Y aun así descansa sobre un supuesto: que $K$ es una constante.

Lo que cuesta entender, en primer lugar, es que la parte inicial de una logística es casi indistinguible de una exponencial. Con datos de la fase temprana no puedes estimar el techo con ninguna confianza, por mucho que el programa te devuelva un valor. En segundo lugar, que en sociedades humanas la capacidad de carga depende de tecnología, comercio, organización y nivel de vida aceptable, de modo que es en parte resultado del propio proceso (Cohen, 1995). En tercer lugar, que una curva en forma de S observada no demuestra un mecanismo de saturación: un cambio en el registro o dos procesos sucesivos pueden dibujarla.

Esta clase importa mucho para lo que viene. La presión de una población sobre recursos que no crecen al mismo ritmo es el primer eslabón de la teoría estructural-demográfica de B08, y acoplar ecuaciones de este tipo es el oficio de B09.

De C014 toma el motor y le añade un freno. Hacia C016 deja una incomodidad: la «presión» era aquí $P/K$, una sola razón. ¿Qué hacemos cuando lo que llamamos presión se compone de cinco cosas medidas en unidades distintas?

### C016 · Normalización e índices

![Normalización e índices, en un dibujo](../../assets/diagramas/clases/C016.svg)

*[Abrir la clase C016 completa →](C016-normalizacion-e-indices.md)*

La pregunta es cómo se combinan variables que no comparten unidad, y qué se ha decidido sin decirlo cuando se consigue.

La idea central tiene tres pasos. Primero se normaliza. La transformación mínimo-máximo, $x' = (x - \min)/(\max - \min)$, lleva el rango de referencia al intervalo de cero a uno: un precio de 60, en una serie que fue de 20 a 100, vale 0,5. Segundo se orienta, decidiendo en qué sentido «más» es peor, porque un salario alto y un precio alto no tiran hacia el mismo lado. Tercero se pondera y se agrega. Con dos componentes normalizados de 0,3 y 0,8, y pesos de 0,4 y 0,6, el índice vale 0,60. Con los pesos invertidos vale 0,50. Nada ha cambiado en la ciudad.

El ejemplo central es el índice de estrés de cuatro barrios de Puerto Ejemplo en 1925, hecho con hacinamiento, mortalidad infantil y escolarización. Qué barrio está peor entre el Alto y el Puerto depende del peso asignado a los componentes, y el orden se invierte en torno a un peso del 48 %. Ambas versiones son defendibles, y un autor que hubiera probado las dos antes de escribir podría elegir la que acompaña mejor a su relato. El remedio es un análisis de sensibilidad: recalcular con un abanico de pesos razonables y reportar qué conclusiones sobreviven a todos. El manual de la OCDE sobre indicadores compuestos trata esa secuencia entera y sigue siendo una buena lista de comprobación (OECD, 2008).

Lo que cuesta entender son tres trampas. La primera: el mínimo y el máximo dependen del periodo de referencia, de modo que añadir una década nueva puede cambiar los valores de todas las anteriores; y una observación posterior fuera del rango dará más de uno o menos de cero, lo cual no es un error de cálculo. La segunda: si normalizas usando toda la serie y después usas el índice para «predecir» un motín de mitad de serie, has metido información del futuro en el pasado. Volverá en C024. La tercera: un índice aditivo supone compensación, es decir, que suficiente salario puede cancelar cualquier cantidad de hambre.

Y una advertencia de lenguaje: un índice de 0,60 no es una probabilidad del 60 % de nada.

C015 resumía la presión en una razón; esta clase la resume en una suma ponderada. C017 estudia el caso particular más importante de resumen, el de una distribución entera en un solo número.

### C017 · Desigualdad y concentración

![Desigualdad y concentración, en un dibujo](../../assets/diagramas/clases/C017.svg)

*[Abrir la clase C017 completa →](C017-desigualdad-y-concentracion.md)*

La pregunta es cómo se mide lo desigualmente repartido que está algo, y qué deja fuera cada medida.

La idea central se ve antes de calcularse. Ordena a los hogares de menor a mayor ingreso y dibuja qué porcentaje del ingreso total acumula cada porcentaje acumulado de hogares: tienes la curva de Lorenz (Lorenz, 1905). Si todos ganan igual, es la diagonal. Cuanto más se hunde por debajo, mayor es la concentración. El coeficiente de Gini resume ese hundimiento en un número, y puede calcularse como la suma de las diferencias absolutas entre todos los pares de personas dividida por $2n^2\mu$, donde $\mu$ es la media. Para tres personas con ingresos 10, 10 y 30, vale aproximadamente 0,267. Para 5, 5 y 5, vale cero. Para 0, 0 y 15, vale dos tercios, que es el máximo posible con tres personas.

En Puerto Ejemplo, diez hogares de 1875 dan un Gini de 0,611 y diez de 1975 uno de 0,378, y basta que un hogar rico haya quedado subdeclarado en la segunda fecha para que desaparezca la mayor parte de la caída. Además, dos distribuciones con Gini parecido pueden ser muy distintas: una puede concentrar la desigualdad abajo, con una masa de jornaleros sin nada, y otra arriba, con unas pocas familias muy ricas. Si tu hipótesis es sobre motines de subsistencia, la primera es alarmante. Si es sobre competencia entre élites o captura del cabildo, lo es la segunda. El Gini no te avisa. Atkinson mostró que ninguna medida sintética puede ser neutral a este respecto, porque ordenar distribuciones cuyas curvas se cruzan exige un juicio sobre qué transferencias importan más (Atkinson, 1970).

Lo que cuesta entender, además, es que desigualdad y pobreza son cosas distintas: una ciudad en la que todos pasan hambre por igual tiene Gini cero. Y que en sociedades pobres hay un techo a la desigualdad posible, porque la mayoría necesita al menos la subsistencia para seguir viva, de manera que un mismo Gini puede representar una extracción moderada en una economía rica y una feroz en una preindustrial. Milanovic, Lindert y Williamson construyeron sobre esa idea su comparación de sociedades anteriores a la industrialización (Milanovic, Lindert y Williamson, 2011).

Esta clase es un caso especial de C016, con las mismas lecciones sobre lo que un resumen decide por ti. Trata a las personas como una lista de cantidades. C018 añade lo que esa lista ignora por completo: quién está conectado con quién.

### C018 · Matrices y redes sociales

![Matrices y redes sociales, en un dibujo](../../assets/diagramas/clases/C018.svg)

*[Abrir la clase C018 completa →](C018-matrices-y-redes-sociales.md)*

La pregunta es cómo se representan formalmente las relaciones, y qué se puede concluir de la posición de alguien en ellas.

La idea central es que una red cabe en una tabla. La matriz de adyacencia $A$ tiene una fila y una columna por actor, y la celda $A_{ij}$ vale uno si hay un vínculo de $i$ a $j$. Si la casa A presta a B y a C, y B presta a C, sumar la fila de A da su grado de salida, que es dos, y sumar la columna de C da su grado de entrada, que también es dos. A partir de ahí se construyen medidas de posición: cuántos vínculos tienes, cuán cerca estás del resto, en cuántos caminos entre otros dos eres paso obligado, cuán bien conectados están tus contactos. Newman ofrece el tratamiento sistemático de todas ellas (Newman, 2010).

En Puerto Ejemplo, la red es la de matrimonios entre seis familias hacia 1850. Un vínculo entre los Cano y los Dávila aparece como puente entre dos mitades de la red, con una intermediación muy alta, hasta que se añade un matrimonio entre los Arce y los Fuentealba que el registro había omitido: el puente deja de serlo. Grado e intermediación miden cosas distintas, y la segunda puede ser muy frágil ante un dato faltante. El ejemplo histórico clásico de este razonamiento es el estudio de Padgett y Ansell sobre los Médici, cuya fuerza política se entiende mejor por su posición entre redes de matrimonio y de negocios que apenas se tocaban (Padgett y Ansell, 1993).

Lo que cuesta entender es que la red la defines tú. Qué cuenta como vínculo, durante qué años, con qué umbral y dónde termina la muestra son decisiones, y la centralidad de un actor puede cambiar por completo con ellas. Además, las redes históricas se reconstruyen desde archivos, de modo que quien dejó más papeles parece más conectado. Y la centralidad no equivale a poder: un mensajero puede ser muy central. Por último, simular la eliminación de un nodo te dice qué le ocurre al grafo, y los actores reales se recablean.

C017 distribuía cantidades entre personas; esta clase distribuye vínculos. Al contar cuántos vínculos tiene cada actor es frecuente encontrar que unos pocos tienen muchísimos, y esa forma de distribución es el asunto de C075.

### C075 · Leyes de potencia, colas pesadas y escalamiento

![Leyes de potencia, colas pesadas y escalamiento, en un dibujo](../../assets/diagramas/clases/C075.svg)

*[Abrir la clase C075 completa →](C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md)*

La pregunta es qué cambia cuando los sucesos extremos no son excepcionales.

La idea central se entiende comparando dos mundos. Si mides la estatura de mil vecinos de Puerto Ejemplo y añades al más alto de la historia de la ciudad, la media apenas se mueve. Si registras los patrimonios de mil comerciantes y añades al más rico, la media puede duplicarse. En el primer mundo los valores se agrupan alrededor de un tamaño típico. En el segundo, una fracción minúscula de sucesos concentra gran parte del total, y la idea misma de fortuna típica se vuelve engañosa. A eso llamamos cola pesada.

Una ley de potencia es una forma particular de cola pesada, en la que la probabilidad de superar un tamaño $x$ cae como $x^{-a}$. Su firma es que multiplicar el tamaño por diez divide la frecuencia siempre por el mismo factor, lo que dibuja una recta en ejes logarítmicos. Según el valor del exponente, la varianza o incluso la media teórica pueden no existir. Richardson encontró una asimetría de esta familia en los muertos por conflictos violentos (Richardson, 1960), y de ahí se sigue algo incómodo para quien estudia la guerra: unas décadas sin una guerra enorme son poca evidencia de que hayan dejado de ser posibles.

El escalamiento es la idea hermana. En lugar de preguntar cómo se distribuye una variable, pregunta cómo cambia con el tamaño del sistema: si algo crece como $N^b$, un $b$ mayor que uno significa que duplicar la población más que duplica ese algo. Bettencourt y coautores reportaron regularidades de este tipo en ciudades actuales, superlineales para producción e innovación y sublineales para parte de la infraestructura (Bettencourt et al., 2007).

Lo que cuesta entender es que una recta que se ve bien en un gráfico log-log prueba muy poco. Una lognormal puede pasar por ley de potencia en un rango amplio. Hay que estimar desde qué tamaño se aplica, ajustar por máxima verosimilitud, medir la bondad del ajuste y comparar con distribuciones rivales (Clauset, Shalizi y Newman, 2009).

C018 sugirió la pregunta con la distribución de vínculos. Esta clase la contesta para tamaños. C076 añade lo que falta: el azar desplegándose en el tiempo.

### C076 · Procesos estocásticos y cadenas de Markov

![Procesos estocásticos y cadenas de Markov, en un dibujo](../../assets/diagramas/clases/C076.svg)

*[Abrir la clase C076 completa →](C076-procesos-estocasticos-y-cadenas-de-markov.md)*

La pregunta es cómo se modela una historia en la que la misma situación puede continuar de maneras distintas.

La idea central es sustituir «después de A viene B» por «después de A viene B con cierta probabilidad». En su versión más simple, una cadena de Markov tiene unos pocos estados y una matriz de probabilidades de pasar de cada uno a cada otro, con filas que suman uno. Puerto Ejemplo puede estar en calma, en tensión o bajo intervención. De la calma se sigue calma nueve años de cada diez y tensión uno. De la tensión se vuelve a la calma una de cada diez veces, se sigue en tensión siete y se pasa a intervención dos. Con esa tabla puedes calcular la probabilidad de estar bajo intervención dentro de cinco años, la proporción de tiempo que la ciudad pasará en cada estado a la larga y la duración esperada de un periodo de calma, que aquí es de diez años. La matriz de C018 ha vuelto, ahora con probabilidades dentro (Norris, 1997).

El experimento que debes hacer es simular. Con una misma matriz, corre veinte historias de doscientos años. Algunas tendrán un siglo entero sin intervenciones y otras tendrán tres en una década. Si te hubieran entregado cualquiera de ellas sola, habrías escrito una explicación: la sabiduría de un cabildo en la primera, la descomposición social en la segunda. Ambas ciudades tienen exactamente las mismas reglas. Esta es quizá la lección más importante del bloque para quien viene de la historia narrativa.

Lo que cuesta entender es la propiedad de Markov: la probabilidad de lo que viene depende solo del estado presente, sin memoria de cómo se llegó. Para muchas cuestiones históricas eso es falso, porque una ciudad que se amotinó hace tres años conserva rencores, redes y muertos. A veces se arregla ampliando el estado para que incluya la memoria relevante, al precio de necesitar muchos más datos. Cuesta también recordar que las probabilidades de transición se estiman, que con pocas transiciones observadas son muy inciertas y que suponerlas constantes durante dos siglos es un supuesto fuerte.

Esta clase cierra el bloque integrando las anteriores: tasas, tiempo, matrices y azar de cola. Y abre B04, que hace la pregunta inversa: aquí conocíamos la regla y generábamos datos; allí tendrás los datos y querrás inferir la regla.

## ⚖️ Debates abiertos

![Cuatro debates abiertos del bloque: leyes o regularidades locales, índices o componentes, forma de la distribución o mecanismo, azar como ignorancia o como indeterminación.](../../assets/diagramas/bloques/B03-debate.svg)

Puede parecer que un bloque de matemática elemental no debería tener debates. Tiene al menos cuatro, y ninguno se resuelve calculando mejor.

El primero es si hay leyes cuantitativas de lo social o solo regularidades locales. El hallazgo de relaciones de escala en ciudades contemporáneas (Bettencourt et al., 2007) alentó la idea de una ciencia urbana con constantes aproximadamente universales, y se han buscado relaciones análogas en asentamientos del pasado. La respuesta crítica es que los exponentes pueden depender de cómo se delimita una ciudad, de qué se incluye en la muestra y del método de ajuste, con lo que parte de la universalidad sería una propiedad del procedimiento. Lo que está en juego es considerable: si la regularidad es robusta, sirve para estimar lo que falta en un registro arqueológico; si no lo es, usarla así introduce en los datos la conclusión.

El segundo es el de los índices compuestos. Una posición sostiene que son indispensables, porque conceptos como fragilidad estatal o presión social son multidimensionales y alguna agregación ocurre siempre, aunque sea en la cabeza del autor, de modo que es preferible hacerla por escrito. La otra sostiene que un índice da apariencia de medición a una decisión política sobre qué se compensa con qué, y que la práctica responsable es presentar los componentes por separado. Es el argumento de Atkinson sobre la desigualdad (Atkinson, 1970) llevado a su forma general. Una salida razonable es publicar ambas cosas, pero no elimina el problema, porque el número único es el que se cita.

El tercero es qué hacer con los extremos. Si la distribución de muertes en guerras tiene cola muy pesada, las afirmaciones sobre un declive de la violencia se vuelven difíciles de establecer, porque periodos largos de relativa calma son compatibles con un proceso que no ha cambiado. Quien ve una tendencia responde que hay razones institucionales para creer que el proceso generador sí cambió, y que no mirar esas razones es otra manera de equivocarse. La disputa enfrenta dos tipos de evidencia, la forma de una distribución y la plausibilidad de un mecanismo, y no hay regla que diga cuánto debe pesar cada una.

El cuarto es el estatuto del azar. Cuando modelas la sucesión de intervenciones como una cadena de Markov, ¿afirmas que la historia es en sí misma indeterminada, o solo que ignoras las causas finas? Para calcular da igual. Para explicar, no. Si el azar resume ignorancia, mejores fuentes deberían reducirlo y la tarea es seguir buscando causas. Si hay procesos cuya sensibilidad a detalles mínimos es tal que ninguna fuente alcanzará, entonces preguntar por qué la intervención fue en 1843 y no en 1847 puede carecer de respuesta útil, y lo explicable sería la frecuencia. Los historiadores llevan mucho tiempo discutiendo esto con el nombre de contingencia.

Ninguno de los cuatro debates te impide hacer los ejercicios. Todos deberían impedirte escribir, después de hacerlos, la palabra «ley» sin pensarlo dos veces.

## 🛠️ Cómo estudiar este bloque

Con papel. Haz cada ejemplo a mano antes de tocar un ordenador, con las unidades escritas en cada línea. Después reprodúcelo en una hoja de cálculo o en el notebook del bloque y comprueba que coincide. Cuando no coincida, resiste la tentación de creerle a la máquina por defecto: encuentra la discrepancia.

Antes de cada cálculo, escribe qué esperas que dé, aunque sea de forma burda: más o menos de cien, positivo o negativo, se duplica o no. La sorpresa registrada es lo que educa la intuición, sobre todo en C014 y C075.

Sigue el orden. C013 a C015 forman una unidad que puede hacerse en una sentada larga. C016 y C017 se estudian mejor juntas, porque son dos versiones del problema de resumir. C018 es relativamente independiente. C075 y C076 son las más exigentes; dales el doble de tiempo y simula en ambas, porque leer sobre una cola pesada no produce la experiencia de ver cómo una sola extracción mueve la media.

Ten a mano un cuaderno de frases falsas vecinas. Por cada resultado correcto, anota la conclusión parecida que no se sigue. Al final del bloque será tu mejor material de repaso.

Si un símbolo te detiene, tradúcelo a una oración con nombres de Puerto Ejemplo. Si la oración sale, ya entiendes la fórmula.

## ⚠️ Riesgos característicos

El primero es sumar o promediar tasas que no lo admiten. Antes de agregar, vuelve a los numeradores y denominadores. Si no los tienes, di que no puedes calcular la tasa conjunta.

El segundo es extrapolar una exponencial. Que una curva haya ajustado bien cincuenta años es compatible con que sea la fase inicial de una logística, con un tramo de un ciclo y con muchas otras cosas. Toda proyección debe llevar escrito qué tendría que seguir siendo cierto.

El tercero es declarar una ley de potencia porque una recta se ve bien en ejes logarítmicos. El ojo es un estimador pésimo en esos ejes. Exige un ajuste adecuado y una comparación con alternativas.

El cuarto es la precisión prestada. Un Gini de 0,4731 calculado sobre un padrón que omitió a un tercio de la población tiene cuatro decimales y quizá ninguna cifra fiable. Reporta los dígitos que tus datos pueden sostener, y acompaña todo índice o medida sintética con la decisión que más podría cambiarlo.

## ✅ Para dar el bloque por cerrado

El producto es un informe de dos páginas sobre Puerto Ejemplo en el que cada cifra sea reproducible a mano por otra persona.

Debe contener, como mínimo: una tasa con su numerador, su denominador y sus unidades; una proyección con la frase que dice qué supone; un índice recalculado con al menos dos juegos de pesos; una medida de desigualdad acompañada de la curva o de los datos que resume; y una afirmación sobre sucesos extremos o sobre probabilidades de transición con su principal limitación.

La prueba es sencilla. Entrega el informe a alguien con una calculadora y sin acceso a ti. Si puede rehacer todas las cifras y señalar qué supuesto discutiría primero en cada una, el bloque está cerrado. Si tiene que preguntarte de dónde salió un número, todavía no.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Primero se revisan unidades y denominadores.
> - El crecimiento a porcentaje fijo se acumula, y en la realidad suele encontrar un techo.
> - Índices y medidas de desigualdad llevan decisiones dentro.
> - Las redes sirven cuando lo importante está en los vínculos.
> - Con colas pesadas y con azar, el promedio o una sola trayectoria no bastan.
>
> **Si te quedas con una sola idea:** casi todos los errores con números ocurren antes del cálculo difícil.
>
> 💡 **Tip:** No necesitas ser bueno para las matemáticas. Ten papel, lápiz y calculadora, y rehaz los ejemplos.
>
> 💡 **Tip:** Si una fórmula te traba, sigue hasta el ejemplo numérico y vuelve a ella después.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Atkinson, A. B. (1970). *On the measurement of inequality*. Journal of Economic Theory. — Por qué toda medida de desigualdad contiene un juicio de valor; leer la discusión sobre curvas de Lorenz que se cruzan.
- Bettencourt, L. M. A., Lobo, J., Helbing, D., et al. (2007). *Growth, innovation, scaling, and the pace of life in cities*. Proceedings of the National Academy of Sciences. — Escalamiento urbano; mirar primero la tabla de exponentes.
- Clauset, A., Shalizi, C. R., Newman, M. E. J. (2009). *Power-law distributions in empirical data*. SIAM Review. — Cómo ajustar y contrastar leyes de potencia; leer antes de afirmar una.
- Cohen, J. E. (1995). *How Many People Can the Earth Support?*. Norton. — El concepto de capacidad de carga examinado a fondo; acompaña a C015.
- Gini, C. (1912). *Variabilità e mutabilità*. Tipografia di Paolo Cuppini. — El origen de la medida basada en diferencias entre pares; de interés histórico, después de dominar el cálculo.
- Lave, C. A., March, J. G. (1975). *An Introduction to Models in the Social Sciences*. Harper and Row. — La mejor primera lectura del bloque; empezar por los capítulos iniciales sobre cómo se inventa un modelo.
- Lorenz, M. O. (1905). *Methods of measuring the concentration of wealth*. Publications of the American Statistical Association. — Artículo breve con la curva de concentración; leer entero junto a C017.
- Malthus, T. R. (1798). *An Essay on the Principle of Population*. J. Johnson. — El contraste entre progresión geométrica y aritmética; bastan los dos primeros capítulos.
- Milanovic, B., Lindert, P. H., Williamson, J. G. (2011). *Pre-industrial inequality*. The Economic Journal. — Desigualdad en sociedades preindustriales y su techo; leer la construcción del límite de subsistencia.
- Newman, M. E. J. (2010). *Networks: An Introduction*. Oxford University Press. — Referencia general sobre redes; consultar los capítulos sobre matrices y medidas de centralidad.
- Norris, J. R. (1997). *Markov Chains*. Cambridge University Press. — Tratamiento estándar; para C076 basta el comienzo sobre cadenas en tiempo discreto.
- OECD (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing. — Guía de normalización, ponderación y sensibilidad; usar como lista de comprobación en C016.
- Padgett, J. F., Ansell, C. K. (1993). *Robust action and the rise of the Medici, 1400–1434*. American Journal of Sociology. — Redes en un caso histórico; leer fijándose en cómo se construyeron los vínculos.
- Richardson, L. F. (1960). *Statistics of Deadly Quarrels*. Boxwood Press. — Conflictos ordenados por magnitud; consultar la regla de inclusión y la distribución de tamaños.
- Verhulst, P.-F. (1838). *Notice sur la loi que la population suit dans son accroissement*. Correspondance mathématique et physique. — La formulación original de la logística; texto corto para leer con C015.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02 · Fuentes, historia y datos](../B02-fuentes-historia-y-datos/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B04 · Estadística y causalidad →](../B04-estadistica-y-causalidad/README.md) |
