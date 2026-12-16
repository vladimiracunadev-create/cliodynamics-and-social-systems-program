<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C074 · Proxies arqueológicos y paleodemográficos](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C014 · Crecimiento exponencial →](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C013 · Magnitudes, tasas y unidades

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el análisis dimensional, la construcción de tasas y la estandarización demográfica son técnicas formales establecidas; lo discutible es su aplicación a registros históricos concretos.

![Mapa de la clase C013](../../assets/diagramas/clases/C013.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la pregunta más básica con números: ¿puedo comparar esta cifra con esa otra? Muertes en una ciudad grande contra una chica, pesos de una época contra pesos de otra. La clase ordena las diferencias entre lo que hay en un momento, lo que ocurre durante un periodo y lo que se calcula sobre una base.
>
> **Piénsalo así.** Piensa en tu cuenta del banco: el saldo de hoy es una cosa, lo que gastaste en el mes es otra y qué parte del sueldo se te va en arriendo es una tercera. Todas están en plata o salen de ella, y no se pueden sumar entre sí.
>
> **Al terminar vas a poder** reconocer si tienes delante un stock, un flujo o una tasa, y decidir cuándo dos cifras se pueden comparar.
<!-- /intro -->

## 🏛️ Caso de apertura

Puerto Ejemplo es la ciudad **ficticia** que acompañará todo este bloque. Es un puerto del Pacífico sur, inventado, observado durante dos siglos: tenía unos 8.000 habitantes en 1825 y unos 272.000 en 2025. Todos sus datos son didácticos. La ventaja de una ciudad inventada es que conocemos la verdad y podemos comprobar cuándo un cálculo impecable conduce a una conclusión falsa, algo que con una ciudad real casi nunca se puede hacer.

Estamos en 1876. El intendente debe decidir dónde instalar el único dispensario que el presupuesto permite, y pide un informe sobre la mortalidad del año anterior. La ciudad tiene 24.500 habitantes repartidos, para lo que aquí importa, en dos barrios de tamaño parecido. El Barrio del Puerto, junto a los muelles, tiene 12.000 habitantes y registró 285 defunciones. El Barrio Alto, sobre los cerros, tiene 12.500 habitantes y registró 415.

El secretario hace la cuenta correcta: divide muertes por habitantes. El Puerto tuvo 23,75 defunciones por cada mil habitantes y el Alto 33,20. La diferencia es de casi diez puntos por mil, un 40 % más. El informe recomienda poner el dispensario en el Alto y añade, con la seguridad que dan los números, que el aire de los cerros parece menos sano que el del muelle.

Un médico de la ciudad pide ver los libros parroquiales desagregados por edad. Entre los menores de quince años, murieron 50 de cada mil en el Puerto y 46 de cada mil en el Alto. Entre las personas de quince años o más, murieron 15 de cada mil en el Puerto y 14 de cada mil en el Alto. **En los dos grupos de edad, el Barrio Alto tuvo menos mortalidad que el Puerto.** Y sin embargo su tasa total es mucho mayor.

Ninguna cifra está mal copiada ni mal dividida. El Barrio Alto es un barrio de familias jóvenes donde el 60 % de la población tiene menos de quince años; el Puerto es un barrio de estibadores, marineros y pensiones donde solo la cuarta parte es menor de esa edad. Como los niños mueren más que los adultos, un barrio con muchos niños tendrá más muertes por habitante aunque cada niño y cada adulto corran allí menos riesgo.

Antes de seguir, responde por escrito dos preguntas. Si fueras el intendente y tu objetivo fuese reducir el número de muertes evitables, ¿dónde pondrías el dispensario? Si fueras el médico y tu objetivo fuese averiguar si hay algo insalubre en alguno de los dos barrios, ¿qué cifra usarías? Las dos preguntas tienen respuestas distintas, y esa es la lección central de la clase: **la tasa correcta depende de la pregunta, y ninguna tasa trae la pregunta escrita encima**.

## 🎯 Propósito

Esta es la primera clase de matemáticas del programa y trata de una decisión que se toma antes de cualquier modelo: **qué número se puede comparar con qué otro**. Parece una cuestión escolar. No lo es. Una proporción muy grande de los errores cuantitativos en historia y en ciencias sociales ocurre antes de la primera regresión, en el momento en que alguien pone dos cifras una junto a otra: muertes de una ciudad grande contra muertes de una ciudad pequeña, recaudación en pesos de 1850 contra recaudación en pesos de 1920, protestas de un decenio contra protestas de un año, la tasa de un barrio lleno de niños contra la de un barrio lleno de adultos.

Lo que esta clase habilita es un protocolo de cinco preguntas que puedes aplicar a cualquier cifra antes de interpretarla. ¿Es un stock, un flujo o una tasa? ¿Cuáles son sus unidades? ¿Cuál es su denominador y quién estaba expuesto al riesgo de aparecer en el numerador? ¿Qué orden de magnitud debería tener si todo estuviera bien? ¿Difieren en composición los grupos que se comparan? Con esas cinco preguntas se detecta la mayoría de los disparates, incluidos los propios.

Al terminar deberías poder recibir una tabla de un informe municipal, de un artículo o de un estudiante, y decir en veinte minutos cuáles de sus comparaciones son legítimas, cuáles necesitan un ajuste y cuáles no admiten arreglo con los datos disponibles. También deberías poder escribir tus propias cifras de modo que otra persona las reproduzca a mano, que es el criterio de cierre de todo el bloque B03.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** una magnitud como stock, flujo, tasa, proporción o razón, y declarar sus unidades.
2. **Comprobar** la consistencia dimensional de una fórmula y detectar sumas de cantidades incompatibles.
3. **Calcular** tasas con denominador de personas-año y distinguir cambio en puntos porcentuales de cambio relativo.
4. **Estimar** órdenes de magnitud para decidir si una cifra de archivo es plausible antes de usarla.
5. **Estandarizar** dos tasas por una variable de composición y **descomponer** su diferencia en efecto de composición y efecto de tasas.
6. **Verificar** una serie demográfica con la identidad de balance entre stocks y flujos.
7. **Documentar** cada cifra de manera que un tercero pueda recalcularla a mano.

**Prerrequisitos:** aritmética con fracciones y porcentajes. Conviene haber visto la crítica de fuentes ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)) y la construcción de paneles sociedad-tiempo ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)), porque aquí se supone que sabes de dónde sale una celda. No se requiere cálculo diferencial.

## 🧩 Conceptos clave

**Stock.** Una cantidad que existe en un instante y se mide con una fotografía: habitantes al 31 de diciembre, pesos en la caja municipal, barcos en la bahía. *Definición operacional:* tiene sentido preguntar «cuánto había en la fecha $t$» sin mencionar ningún intervalo. *Contraejemplo:* «las defunciones de 1875» no son un stock, porque la pregunta «cuántas defunciones había el 3 de marzo» cambia de naturaleza: hay que decir desde cuándo se cuentan.

**Flujo.** Una cantidad que se acumula a lo largo de un intervalo: nacimientos en un año, toneladas desembarcadas en un mes, pesos recaudados en un ejercicio fiscal. *Definición operacional:* sus unidades incluyen un tiempo en el denominador (personas/año), y al duplicar la duración del intervalo se espera, a ritmo constante, duplicar la cantidad. *Contraejemplo:* la deuda pública es un stock aunque se hable de ella junto al déficit, que sí es un flujo; sumar deuda de 1870 y deuda de 1871 cuenta dos veces los mismos pesos.

**Tasa de ocurrencia.** El cociente entre un número de eventos y la exposición que pudo producirlos, medida en personas-año u otra unidad de oportunidad. *Definición operacional:* toda persona que contribuye al numerador debe haber contribuido al denominador mientras estaba expuesta. *Contraejemplo:* dividir las muertes en el hospital del puerto por la población del puerto infla la tasa si buena parte de los fallecidos eran marineros de paso que nunca fueron contados como habitantes.

**Unidad y dimensión.** La unidad es la vara con que se mide (varas, metros, pesos, habitantes); la dimensión es el tipo de cosa medida (longitud, dinero, personas, tiempo). *Definición operacional:* dos términos pueden sumarse o compararse solo si tienen la misma dimensión, y pueden hacerlo sin conversión solo si tienen además la misma unidad. *Contraejemplo:* un «índice de presión» que suma precio del pan en centavos y número de desertores no tiene dimensión definida; para combinarlos hay que normalizar primero, con los problemas que se estudian en [C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md).

**Efecto de composición.** La parte de la diferencia entre dos tasas agregadas que se debe a que los grupos tienen distinta mezcla interna, y no a que las tasas específicas difieran. *Definición operacional:* es la diferencia que persistiría si se asignaran a ambos grupos las mismas tasas por subgrupo y se conservara la mezcla de cada uno. *Contraejemplo:* si dos barrios tienen exactamente la misma estructura de edades, la diferencia entre sus tasas brutas no contiene efecto de composición por edad, aunque puede contenerlo por sexo, oficio o cualquier otra variable.

**Orden de magnitud.** La potencia de diez en cuyo entorno cae una cantidad. *Definición operacional:* antes de aceptar una cifra, se calcula por una vía independiente y gruesa qué valor debería tener, y se comprueba que ambos no difieren en un factor de diez o más. *Contraejemplo:* comprobar que 24.500 no es exactamente 24.512 no es un control de orden de magnitud; comprobar que una ciudad de 24.500 habitantes no pudo enterrar a 7.000 personas en un año ordinario sí lo es.

## 📖 Desarrollo

### Origen intelectual: la medida no estaba dada

Hoy damos por evidente que un kilogramo es un kilogramo. Para la mayor parte del pasado que estudia la cliodinámica eso es falso. Witold Kula mostró que las medidas preindustriales europeas eran objetos sociales y políticos: variaban entre pueblos vecinos, cambiaban según se comprara o se vendiera, incorporaban convenciones sobre si el recipiente se llenaba al ras o colmado, y podían ser manipuladas por señores y comerciantes como forma encubierta de modificar precios y tributos (Kula, 1986). Una serie que registra «fanegas de trigo» durante dos siglos puede estar registrando, en parte, la historia de la fanega.

La reflexión formal sobre qué operaciones admite un número es más reciente. Percy Bridgman sistematizó para la física el análisis dimensional, es decir, el uso de las dimensiones de las cantidades para decidir qué relaciones entre ellas pueden tener sentido (Bridgman, 1922). En psicología, S. S. Stevens propuso la distinción entre escalas nominales, ordinales, de intervalo y de razón, con la tesis de que cada escala autoriza unas operaciones estadísticas y no otras (Stevens, 1946). Su taxonomía ha sido muy discutida, pero deja una pregunta que sigue siendo la correcta: antes de promediar, ¿qué representa la distancia entre dos valores de esta variable?

La tercera raíz es demográfica. Desde que existen registros de defunciones por edad, los estadísticos saben que comparar la mortalidad bruta de dos poblaciones con pirámides distintas es comparar dos cosas a la vez. La estandarización de tasas y su descomposición, formalizada entre otros por Evelyn Kitagawa (Kitagawa, 1955), es la respuesta técnica, y constituye hoy materia de manual (Preston et al., 2001). El caso de apertura es, en esencia, un problema resuelto por esa tradición.

Estas tres raíces —metrología histórica, teoría de la medición y demografía— dan el programa de la clase. Primero, saber qué vara se usó. Segundo, saber qué operaciones permite el número resultante. Tercero, saber entre quiénes se está comparando.

### Mecanismo: cómo una operación correcta produce una frase falsa

Conviene ver de dónde sale el error, porque no sale de dividir mal. Sale de una cadena en la que cada paso es localmente razonable. Alguien registra eventos con un propósito administrativo. Alguien agrega esos eventos en una unidad territorial conveniente. Alguien divide por una población contada en otra fecha y con otro criterio. Alguien compara el cociente con otro cociente. Y alguien redacta una frase causal sobre la comparación.

```mermaid
flowchart TD
    A[Eventos ocurridos] --> B[Eventos registrados]
    B --> C{Que se cuenta}
    C --> D[Numerador]
    E[Personas presentes] --> F[Personas censadas]
    F --> G[Denominador o exposicion]
    D --> H[Tasa bruta]
    G --> H
    I[Composicion por edad u oficio] --> H
    H --> J{Misma unidad, periodo y mezcla}
    J -->|Si| K[Comparacion legitima]
    J -->|No| L[Convertir, ajustar o estandarizar]
    L --> M{Hay datos para ajustar}
    M -->|Si| K
    M -->|No| N[Declarar que no es comparable]
```

El diagrama tiene una salida que suele olvidarse, la de abajo a la derecha. Hay comparaciones que no se pueden arreglar con los datos disponibles, y decirlo es un resultado. Si de un barrio conocemos las muertes por edad y del otro solo el total, ninguna habilidad aritmética permite separar composición y riesgo.

Cada flecha admite una pregunta de control. Entre A y B: ¿qué muertes no llegaban al libro parroquial? Los párvulos sin bautizar, los disidentes religiosos o quienes morían en el mar son candidatos obvios. Entre E y F: ¿el censo contaba población residente o población presente la noche del empadronamiento? En un puerto la diferencia puede ser de miles. Entre H y J: ¿el numerador cubre un año calendario y el denominador corresponde a una fecha dentro de ese año? El protocolo de cinco preguntas del propósito es simplemente este diagrama recorrido de arriba abajo.

### Medición: stocks, flujos y la identidad que los ata

Stocks y flujos están unidos por una identidad contable. Si $N_t$ es la población al comienzo del año $t$, $B_t$ los nacimientos, $D_t$ las defunciones, $I_t$ los inmigrantes y $E_t$ los emigrantes del año, entonces

$$
N_{t+1} = N_t + B_t - D_t + I_t - E_t.
$$

A esto se le llama ecuación de balance demográfico. No es una teoría y no puede ser falsa: es la definición de lo que significa contar personas sin perder ninguna. Por eso es un instrumento de auditoría tan poderoso. Si un archivo ofrece dos censos y los libros de nacimientos y defunciones entre ambos, la identidad obliga a la migración neta a tomar un valor determinado. Si ese valor resulta absurdo —por ejemplo, la llegada neta de media ciudad en un año sin ferrocarril, puerto nuevo ni guerra— alguno de los otros términos está mal.

Obsérvense las unidades. $N$ se mide en personas. $B$, $D$, $I$ y $E$ se miden en personas por año, y al escribir la ecuación para un paso de un año se están multiplicando implícitamente por «1 año», lo que los convierte en personas. Si el intervalo entre censos es de diez años, hay que sumar diez flujos anuales; usar el flujo de un solo año es un error de factor diez que la comprobación dimensional habría detectado.

La tasa de ocurrencia requiere un denominador más cuidadoso: la exposición en **personas-año**. Una persona que vivió en la ciudad todo 1875 aporta una persona-año; un marinero que estuvo tres meses aporta 0,25. Cuando la población cambia poco y de forma aproximadamente lineal, la población a mitad de año es una buena aproximación de las personas-año totales. Cuando cambia mucho, deja de serlo. Si una epidemia mata o expulsa a un cuarto de la ciudad en febrero, dividir las muertes del año por la población de enero y dividirlas por la de diciembre dará dos tasas muy distintas, y ninguna será la correcta.

Conviene distinguir además tres cocientes que el lenguaje corriente llama «tasa» indistintamente. Una **proporción** tiene el numerador incluido en el denominador y vive entre 0 y 1: la fracción de habitantes menores de quince años. Una **razón** compara dos cantidades de las que ninguna contiene a la otra: hombres por cada cien mujeres. Una **tasa** en sentido estricto tiene exposición temporal en el denominador y unidades de 1/tiempo: defunciones por persona-año. Una proporción no puede superar el 100 %; una tasa sí puede superar 1 por persona-año, algo que ocurre en poblaciones muy frágiles observadas por periodos cortos.

### Promedios, porcentajes y puntos: el álgebra que se rompe

Las tasas no se suman ni se promedian como si fueran cantidades. Supón que en Puerto Ejemplo la mortalidad de un barrio es de 40 por mil y la de otro de 20 por mil. La mortalidad del conjunto es 30 por mil solo si ambos barrios tienen la misma población. Si el primero tiene 1.000 habitantes y el segundo 9.000, hubo 40 y 180 muertes, 220 sobre 10.000 personas: 22 por mil. La tasa de un agregado es el promedio de las tasas de sus partes **ponderado por los denominadores**. El promedio simple responde a otra pregunta, la de cuál es la tasa del barrio típico, que puede ser legítima si se declara.

Tampoco se suman tasas de cambio sucesivas. Si la recaudación cae 50 % y luego sube 50 %, no ha vuelto al punto de partida: ha pasado de 100 a 50 y de 50 a 75. Las variaciones porcentuales se componen multiplicando factores, tema que se desarrolla en [C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md).

La tercera trampa es la confusión entre puntos porcentuales y cambio relativo. Si la proporción de hogares con agua potable pasa del 8 % al 12 %, aumentó 4 puntos porcentuales y aumentó 50 % en términos relativos. Las dos frases son verdaderas y transmiten impresiones opuestas. Una regla de redacción útil es dar siempre los dos niveles, inicial y final, antes de dar cualquier diferencia: «pasó de 8 % a 12 %» no puede ser malinterpretado.

Por último, está el cambio de base. Una serie fiscal expresada como porcentaje del producto puede subir porque sube la recaudación o porque cae el producto. Una serie de protestas por cada cien mil habitantes puede bajar porque hay menos protestas o porque se amplió la definición de la ciudad e ingresaron suburbios tranquilos. Cuando una razón se mueve, la primera pregunta es cuál de sus dos términos se movió, y la manera de contestarla es graficar numerador y denominador por separado.

Con el dinero ocurre lo mismo con un nivel adicional. Un salario de dos pesos diarios en 1850 y otro de dos pesos diarios en 1920 comparten número y nombre de la unidad, pero no poder de compra. La conversión requiere un deflactor, y el deflactor contiene decisiones sobre qué canasta se compra y a qué precios; ese problema se trabaja en [C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md). Aquí basta la regla: una serie monetaria sin indicación de si es nominal o real, y en qué año base, no está lista para usarse.

### Variantes: comparar poblaciones con distinta mezcla

El caso de apertura es una instancia de lo que se conoce como paradoja de Simpson: una asociación que tiene un signo en cada subgrupo puede tener el signo contrario en el agregado. Edward Simpson discutió el problema en el contexto de tablas de contingencia (Simpson, 1951), y el ejemplo empírico que lo hizo célebre es el de las admisiones de posgrado en la Universidad de California en Berkeley, donde una desventaja agregada de las postulantes se explicaba en gran parte porque postulaban con mayor frecuencia a departamentos con tasas de admisión bajas (Bickel et al., 1975).

Hay dos herramientas estándar para estos casos. La primera es la **estandarización directa**: se elige una población de referencia con una mezcla determinada y se calcula qué tasa bruta tendría cada grupo si tuviera esa mezcla. Si $r_{gi}$ es la tasa del grupo $g$ en la categoría de edad $i$, y $w_i^{*}$ es la proporción de esa categoría en la población de referencia,

$$
R_g^{*} = \sum_i w_i^{*}\, r_{gi}.
$$

La segunda es la **descomposición de Kitagawa**, que reparte la diferencia entre dos tasas brutas en dos sumandos: uno debido a la diferencia de mezclas y otro debido a la diferencia de tasas específicas. Con $w_{gi}$ la proporción de la categoría $i$ en el grupo $g$,

$$
R_A - R_B = \underbrace{\sum_i (w_{Ai}-w_{Bi})\,\frac{r_{Ai}+r_{Bi}}{2}}_{\text{composición}} + \underbrace{\sum_i (r_{Ai}-r_{Bi})\,\frac{w_{Ai}+w_{Bi}}{2}}_{\text{tasas}}.
$$

La identidad es exacta con dos grupos y una variable de clasificación. Cada término usa como ponderador el promedio del otro factor entre los dos grupos, lo que evita que el resultado dependa de cuál de los dos se toma como base.

Existe también la estandarización indirecta, que aplica tasas específicas de referencia a la mezcla de cada grupo para obtener un número de eventos esperado y lo compara con el observado. Es la opción habitual cuando los subgrupos son tan pequeños que sus tasas propias resultan inestables, algo frecuente en datos parroquiales. Tiene un costo: dos razones indirectas calculadas para dos grupos distintos no son estrictamente comparables entre sí, porque cada una usa la mezcla propia.

Ninguna de estas técnicas decide por qué variable estandarizar. Ajustar por edad parece obvio en mortalidad. Ajustar por oficio puede borrar precisamente el mecanismo de interés, si la hipótesis es que el trabajo portuario mata. La elección de la variable de ajuste es una decisión causal, y se estudia como tal en [B04](../B04-estadistica-y-causalidad/README.md).

### Órdenes de magnitud: el control que cuesta un minuto

La última herramienta es la más barata. Antes de usar una cifra, se la reconstruye de manera gruesa por otra vía. El género tiene nombre en física —estimaciones de Fermi— y una literatura didáctica entretenida (Weinstein y Adam, 2008). En historia cuantitativa su uso es inmediato.

Supón que un viajero afirma que de Puerto Ejemplo salían, hacia 1860, 400.000 toneladas de trigo al año. ¿Es plausible? Los barcos de vela de la ruta, en nuestro mundo ficticio, cargan unas 500 toneladas. Se necesitarían 800 salidas anuales, más de dos barcos cargados por día, todos los días, desde un muelle que según el plano tiene tres sitios de atraque y en una ciudad de unos 17.000 habitantes. Además, con un rendimiento supuesto de una tonelada por hectárea, harían falta 400.000 hectáreas sembradas de excedente en un interior que se recorre en dos días a caballo. La cifra no queda refutada con certeza, pero queda bajo sospecha fuerte: lo razonable es buscar el manifiesto aduanero y preguntarse si el viajero escribió quintales.

El método tiene tres pasos: descomponer la cantidad en factores que se puedan acotar, asignar a cada factor un valor con un rango generoso y multiplicar los extremos. Si la cifra bajo examen cae fuera incluso del rango generoso, hay un problema. Si cae dentro, no se ha demostrado nada: el control es asimétrico y sirve para descartar, no para confirmar.

### Frontera: cuándo el denominador es el problema de investigación

Hasta aquí el denominador ha sido algo que existe y que hay que encontrar. En muchas preguntas cliodinámicas, construirlo es la parte difícil y discutible. ¿Cuál es la población expuesta al riesgo de una guerra civil: los países, los años-país, las parejas de grupos étnicos? ¿Cuál es el denominador de la «tasa de golpes de Estado» en un periodo en que se están creando los Estados? ¿Por cuántos habitantes se divide la producción de textos de una sociedad de la que no conocemos la población dentro de un factor tres?

Pat Hudson insiste, en su introducción a los métodos cuantitativos para historiadores, en que las categorías con que se cuenta son parte del objeto estudiado y no un preliminar neutro (Hudson, 2000). La consecuencia práctica es que conviene reportar el resultado con al menos dos denominadores defendibles. Si la frase «la violencia política aumentó» es verdadera por habitante y falsa por persona urbana adulta, el lector tiene derecho a saberlo. Si es verdadera con ambos, la conclusión gana fuerza a un costo mínimo.

Cuando el denominador se conoce con error grande, el error se propaga al cociente de forma asimétrica. Si las muertes son 700 y la población está entre 20.000 y 30.000, la tasa está entre 23,3 y 35 por mil: el intervalo se extiende más hacia arriba que hacia abajo respecto del valor central de 28. Reportar un solo número con dos decimales en esas condiciones es atribuir al dato una precisión que no tiene. El tratamiento sistemático de esa incertidumbre llegará con los intervalos de [C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md) y con la simulación de [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md).

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C013](../../assets/diagramas/clases/C013-ejemplo.svg)

Resolvamos a mano el informe del intendente. Todos los datos son **ficticios** y corresponden a Puerto Ejemplo en 1875.

| Barrio | Menores de 15 años | Defunciones | De 15 años o más | Defunciones | Población total | Defunciones totales |
|---|---|---|---|---|---|---|
| Puerto | 3.000 | 150 | 9.000 | 135 | 12.000 | 285 |
| Alto | 7.500 | 345 | 5.000 | 70 | 12.500 | 415 |
| Ciudad | 10.500 | 495 | 14.000 | 205 | 24.500 | 700 |

Tomamos la población de cada celda como aproximación de las personas-año de exposición durante 1875. Ese es un supuesto y queda escrito.

**Paso 1. Tasas brutas.** Para cada barrio se divide el total de defunciones por la población total y se expresa por mil:

$$
R_{\text{Puerto}}=\frac{285}{12.000}\times 1.000 = 23{,}75, \qquad R_{\text{Alto}}=\frac{415}{12.500}\times 1.000 = 33{,}20.
$$

La diferencia bruta es de 9,45 defunciones por mil personas-año, en contra del Alto. Comprobación de agregación: la tasa de la ciudad es $700/24.500 = 28{,}57$ por mil, que cae entre las dos, como debe ocurrir con un promedio ponderado.

**Paso 2. Tasas específicas por edad.** Se repite la división dentro de cada celda.

| Barrio | Menores de 15 | 15 o más | Proporción de menores |
|---|---|---|---|
| Puerto | 50 por mil | 15 por mil | 0,25 |
| Alto | 46 por mil | 14 por mil | 0,60 |

El Alto tiene menor mortalidad en ambas filas. Aparece la paradoja.

**Paso 3. Estandarización directa.** Elegimos como referencia la estructura de la ciudad entera: $10.500/24.500 = 3/7$ de menores y $4/7$ de mayores. Aplicamos esas proporciones a las tasas de cada barrio:

$$
R^{*}_{\text{Puerto}} = \tfrac{3}{7}(50)+\tfrac{4}{7}(15) = 30{,}00, \qquad R^{*}_{\text{Alto}} = \tfrac{3}{7}(46)+\tfrac{4}{7}(14) = 27{,}71.
$$

Con la misma mezcla de edades, el Alto tendría unas 2,3 defunciones por mil **menos** que el Puerto.

**Paso 4. Descomposición de Kitagawa.** El término de composición, para Alto menos Puerto, es

$$
(0{,}60-0{,}25)\frac{46+50}{2} + (0{,}40-0{,}75)\frac{14+15}{2} = 16{,}800 - 5{,}075 = 11{,}725,
$$

y el término de tasas es

$$
(46-50)\frac{0{,}60+0{,}25}{2} + (14-15)\frac{0{,}40+0{,}75}{2} = -1{,}700 - 0{,}575 = -2{,}275.
$$

**Paso 5. Verificar que cierra.** La suma es $11{,}725 - 2{,}275 = 9{,}450$, exactamente la diferencia bruta del paso 1. Esta comprobación no es opcional: si no cierra, hay un error de signo o de ponderador. La lectura es que la composición por edad por sí sola produciría una desventaja del Alto de 11,7 puntos por mil, y que las menores tasas específicas del Alto compensan 2,3 de esos puntos.

**Paso 6. Redactar según la pregunta.** Para la pregunta del intendente —dónde se producen más muertes que un dispensario podría atender— importa la carga absoluta: 415 contra 285, con 345 de las muertes del Alto concentradas en menores de quince años. El Alto sigue siendo un buen lugar, y conviene que el dispensario sea pediátrico. Para la pregunta del médico —dónde es más peligroso vivir a igualdad de edad— la respuesta es el Puerto, con la reserva de que solo hemos ajustado por edad y con dos tramos muy gruesos. Para la frase del secretario sobre el aire de los cerros, los datos no ofrecen ningún apoyo.

## 💻 Práctica en código

El programa hace dos auditorías sobre Puerto Ejemplo, con **datos ficticios**. La primera recalcula el ejemplo trabajado con una función general de descomposición, y comprueba que los dos términos suman la diferencia bruta. La segunda aplica la ecuación de balance a una serie de cinco años en la que se introdujo deliberadamente un error de transcripción: en un año, las defunciones se copiaron con un cero de más.

```python
def tasa_bruta(pob, muertes):
    return 1000 * sum(muertes) / sum(pob)

def kitagawa(pob_a, mue_a, pob_b, mue_b):
    comp = tasas = 0.0
    for pa, ma, pb, mb in zip(pob_a, mue_a, pob_b, mue_b):
        wa, wb = pa / sum(pob_a), pb / sum(pob_b)
        ra, rb = 1000 * ma / pa, 1000 * mb / pb
        comp += (wa - wb) * (ra + rb) / 2
        tasas += (ra - rb) * (wa + wb) / 2
    return comp, tasas

alto = ([7500, 5000], [345, 70])
puerto = ([3000, 9000], [150, 135])
dif = tasa_bruta(*alto) - tasa_bruta(*puerto)
comp, tas = kitagawa(*alto, *puerto)
print(f"Diferencia bruta:      {dif:7.3f} por mil")
print(f"  por composicion:     {comp:7.3f}")
print(f"  por tasas por edad:  {tas:7.3f}")
assert abs(dif - (comp + tas)) < 1e-9

# Auditoria de balance: (anio, poblacion inicial, nacimientos, defunciones, poblacion final)
libro = [
    (1876, 24500, 980, 690, 25080),
    (1877, 25080, 1005, 705, 25700),
    (1878, 25700, 1030, 7200, 26350),
    (1879, 26350, 1055, 745, 26990),
    (1880, 26990, 1080, 760, 27650),
]
print("\nanio  migracion neta implicita  % de la poblacion")
for anio, n0, b, d, n1 in libro:
    mig = n1 - n0 - b + d
    pct = 100 * mig / n0
    alerta = "  <-- revisar" if abs(pct) > 5 else ""
    print(f"{anio}  {mig:>12,d}             {pct:6.2f}{alerta}")
```

Las tres primeras líneas reproducen el cálculo a mano: 9,450 de diferencia, 11,725 de composición y −2,275 de tasas. La instrucción `assert` convierte la comprobación del paso 5 en parte del programa: si alguien modifica la función y la identidad deja de cerrar, la ejecución se detiene.

La tabla inferior es más interesante. En cuatro de los cinco años, la migración neta implícita es de unos pocos cientos de personas, en torno al 1 % o 2 % de la población. En 1878 la identidad exige la llegada neta de más de 6.000 personas, alrededor de la cuarta parte de la ciudad, y que se compense con exactitud con una mortalidad diez veces superior a la habitual. Nada en el programa «sabe» que la cifra correcta era 720. Lo que hace la identidad es localizar la fila que hay que ir a mirar al archivo.

Prueba tres variaciones. Cambia la población de referencia del ejemplo para estandarizar con la mezcla del Puerto y luego con la del Alto, y observa que los niveles cambian mientras que el orden se mantiene. Sustituye el 7.200 por 720 y comprueba que la alerta desaparece. Y baja el umbral de alerta del 5 % al 1,5 %: aparecerán falsos positivos, lo que te obligará a pensar qué migración anual es plausible en un puerto.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene sin reservas** la parte formal. La ecuación de balance, la ponderación de tasas por sus denominadores y la descomposición de Kitagawa para dos grupos son identidades algebraicas. No dependen de ninguna teoría sobre la sociedad y no necesitan validación empírica. Si una aplicación no cierra, el error está en la aplicación.

**Sostiene con firmeza** que la composición puede invertir el signo de una comparación agregada, y que esto ocurre en datos reales y no solo en ejemplos construidos. El caso de Berkeley es el más citado (Bickel et al., 1975), y en demografía la sensibilidad de las tasas brutas a la estructura por edades es conocimiento de manual (Preston et al., 2001).

**Sostiene con condiciones** la interpretación del término «de tasas» como diferencia de riesgo. Que dos poblaciones tengan tasas específicas distintas después de ajustar por edad no significa que el lugar cause la diferencia. Pueden diferir en oficio, ingreso, origen o calidad del registro. Además, con tramos de edad gruesos queda composición residual dentro de cada tramo: si los menores de quince años del Alto tienen en promedio diez años y los del Puerto tres, buena parte de la «ventaja» del Alto podría ser todavía efecto de edad.

**Es materia de debate**, en la literatura metodológica, cómo decidir por qué variables ajustar. Una posición sostiene que la paradoja de Simpson no tiene solución puramente estadística, porque la misma tabla exige ajustar o no ajustar según cuál sea la estructura causal que la produjo. Otra, más pragmática, defiende reportar siempre tasas brutas, específicas y estandarizadas, y dejar la elección a la vista del lector. Ambas coinciden en algo importante: ajustar por una variable que es consecuencia de la exposición estudiada puede introducir sesgo en vez de quitarlo.

**No sostiene** que una cifra plausible sea una cifra verdadera. El control de órdenes de magnitud descarta disparates de factor diez y deja pasar errores del 40 %. Tampoco sostiene que una serie que satisface la ecuación de balance sea correcta: un copista que calculó la población final a partir de sus propios nacimientos y defunciones, errores incluidos, producirá un libro que cierra a la perfección. En ese caso la consistencia interna no aporta información independiente, y conviene preguntar siempre si alguno de los términos fue obtenido como residuo de los demás.

**No sostiene**, por último, ninguna afirmación sobre ciudades reales a partir de Puerto Ejemplo. Los números fueron elegidos para que la paradoja aparezca. Muestran que algo es posible; no dicen con qué frecuencia ocurre.

## 🌎 Desde Chile y América Latina

Quien trabaje con series chilenas de los siglos XIX y XX encontrará los cinco problemas de esta clase en estado puro. El primero es metrológico: fanegas, quintales, arrobas, cuadras y varas conviven en la documentación con unidades métricas durante décadas después de la adopción legal del sistema métrico decimal, y la conversión debe documentarse fuente por fuente. Copiar un factor de conversión de un manual y aplicarlo a toda una serie es una decisión, y debe figurar como tal en el libro de códigos.

El segundo es monetario. Chile ha tenido peso, luego escudo y luego otra vez peso, con cambios de unidad que implican factores de mil, además de episodios prolongados de inflación alta y, desde 1967, una unidad de cuenta reajustable, la Unidad de Fomento. Una serie de salarios o de gasto público que atraviese esos cambios sin conversión y deflactación explícitas puede contener saltos de varios órdenes de magnitud que no corresponden a ningún hecho económico. Las compilaciones de estadísticas históricas, como la de Díaz, Lüders y Wagner, son un punto de partida valioso precisamente porque documentan empalmes y supuestos (Díaz et al., 2016); usarlas bien significa leer esas notas.

El tercero es territorial y afecta a los denominadores. Entre la independencia y comienzos del siglo XX, el territorio administrado por el Estado chileno cambió de manera sustancial, con la incorporación de Tarapacá y Antofagasta, la ocupación de la Araucanía y la anexión de Rapa Nui, entre otros procesos. Una tasa «nacional» de 1860 y otra de 1900 no se refieren a la misma población ni al mismo espacio, y los censos decimonónicos contabilizaron de manera muy desigual a la población indígena. Dividir por «la población de Chile» sin decir cuál es elegir un denominador sin advertirlo.

Para América Latina en conjunto vale una advertencia adicional sobre la composición. Las poblaciones de la región fueron muy jóvenes durante gran parte del siglo XX y han envejecido con rapidez desde entonces. Toda comparación de tasas brutas de mortalidad, delito o desempleo entre la región y Europa, o entre la región de 1960 y la de hoy, mezcla riesgo y pirámide. Antes de atribuir la diferencia a instituciones o políticas, hay que estandarizar.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en grupos de tres): auditar una tabla.** Cada grupo elige una tabla con al menos seis cifras de un anuario estadístico, un censo o un artículo de historia económica de acceso abierto. El producto es una ficha de dos páginas con cinco columnas, una por cada pregunta del protocolo: tipo de magnitud, unidades, denominador y exposición, control de orden de magnitud, riesgos de composición. Deben elegir la comparación más importante que la tabla invita a hacer y clasificarla como legítima, ajustable o no comparable. Al final, cada grupo entrega su ficha a otro, que intenta recalcular a mano tres cifras usando solo lo escrito. Toda cifra que no pueda reproducirse se devuelve.

**Ejercicio 1 (básico).** Clasifica como stock, flujo, proporción, razón o tasa, e indica unidades: (a) 98.000 habitantes en el censo de 1925 de Puerto Ejemplo; (b) 3.400 nacimientos en 1925; (c) 34,7 nacimientos por mil personas-año; (d) 112 hombres por cada 100 mujeres; (e) 41 % de la población menor de quince años.

<details>
<summary>Solución</summary>

(a) Stock, en personas. (b) Flujo, en personas por año. (c) Tasa en sentido estricto, con dimensión 1/tiempo; equivale a 0,0347 por año. (d) Razón: ni los hombres contienen a las mujeres ni a la inversa; es adimensional. (e) Proporción: el numerador está contenido en el denominador; es adimensional y está acotada entre 0 y 100 %.

</details>

**Ejercicio 2 (básico-intermedio).** En 1900 el 18 % de los hogares de Puerto Ejemplo tenía agua de cañería y en 1925 el 45 % (datos ficticios). Expresa el cambio en puntos porcentuales y en términos relativos. Después calcula el cambio relativo de la proporción de hogares **sin** agua de cañería y comenta.

<details>
<summary>Solución</summary>

El acceso subió 27 puntos porcentuales y 150 % en términos relativos ($45/18 = 2{,}5$). Los hogares sin agua pasaron de 82 % a 55 %: bajaron los mismos 27 puntos, pero solo un 32,9 % en términos relativos ($55/82 \approx 0{,}671$). «El acceso aumentó 150 %» y «la carencia disminuyó un tercio» describen el mismo hecho. Ninguna de las dos dice cuántos hogares carecen de agua: si el número de hogares se duplicó con holgura, los hogares sin agua pudieron aumentar en términos absolutos.

</details>

**Ejercicio 3 (intermedio).** Una epidemia afecta a Puerto Ejemplo en 1887 (datos ficticios). La población es de 32.000 personas entre el 1 de enero y el 31 de marzo y de 26.000 desde el 1 de abril hasta el 31 de diciembre, por muertes y huida. Hubo 2.200 defunciones en el año. Calcula la tasa usando (a) la población inicial, (b) la población final, (c) las personas-año.

<details>
<summary>Solución</summary>

(a) $2.200/32.000 = 68{,}75$ por mil. (b) $2.200/26.000 = 84{,}62$ por mil. (c) Las personas-año son $32.000\times 0{,}25 + 26.000\times 0{,}75 = 8.000 + 19.500 = 27.500$, de modo que la tasa es $2.200/27.500 = 80$ por mil personas-año. Elegir el denominador inicial habría subestimado la tasa en 14 %. Si la caída se hubiera producido en noviembre, la tasa correcta estaría mucho más cerca de (a).

</details>

**Ejercicio 4 (intermedio-avanzado).** Dos parroquias ficticias tienen estas cifras. Norte: 2.000 menores con 80 defunciones y 8.000 adultos con 96. Sur: 6.000 menores con 270 y 4.000 adultos con 56. Calcula tasas brutas, tasas específicas y la descomposición de Kitagawa para Sur menos Norte.

<details>
<summary>Solución</summary>

Tasas brutas: Norte $176/10.000 = 17{,}6$ por mil; Sur $326/10.000 = 32{,}6$ por mil. Diferencia: 15,0. Tasas específicas: menores, 40 en Norte y 45 en Sur; adultos, 12 en Norte y 14 en Sur. Composición: $(0{,}6-0{,}2)\cdot 42{,}5 + (0{,}4-0{,}8)\cdot 13 = 17{,}0-5{,}2 = 11{,}8$. Tasas: $(45-40)\cdot 0{,}4 + (14-12)\cdot 0{,}6 = 2{,}0+1{,}2 = 3{,}2$. Suma: $15{,}0$, que cierra. A diferencia del caso de apertura, aquí no hay inversión de signo: Sur es peor en ambos tramos, pero casi cuatro quintos de su desventaja bruta se deben a que tiene más niños.

</details>

**Ejercicio 5 (avanzado).** Una crónica ficticia afirma que en el incendio de 1851 ardieron 9.000 casas de Puerto Ejemplo. La ciudad tenía entonces unos 13.500 habitantes. Haz un control de orden de magnitud con rangos explícitos y propón dos explicaciones de la cifra que no supongan mala fe del cronista.

<details>
<summary>Solución</summary>

Con entre 4 y 8 personas por casa, la ciudad tendría entre unas 1.700 y unas 3.400 casas. Aun con 3 personas por casa serían 4.500. La cifra de 9.000 excede entre dos y cinco veces el parque total plausible, de modo que no puede referirse a viviendas quemadas en sentido estricto. Explicaciones sin mala fe: el cronista contó cuartos o piezas de alquiler en lugar de casas; o bien hubo un error de copia o de lectura (900 por 9.000), que daría una cifra de entre un cuarto y la mitad del parque, grande pero posible. Cada hipótesis sugiere una búsqueda distinta: la primera, el vocabulario de la época en otros documentos; la segunda, otros testimonios manuscritos de la misma crónica.

</details>

## ⚠️ Errores frecuentes

**Comparar recuentos entre poblaciones de tamaño distinto.** «Hubo más homicidios en la capital que en la aldea» no informa sobre el riesgo. El recuento sirve para planificar recursos; para comparar peligro hace falta la tasa.

**Promediar tasas sin ponderar.** El promedio simple de las tasas de diez comunas no es la tasa del conjunto de las diez. Si se quiere la segunda, hay que volver a numeradores y denominadores.

**Borrar el denominador al copiar.** Una columna titulada «mortalidad» con valores como 28,6 puede ser por mil habitantes, por cien nacidos o por diez mil personas-año. Una vez perdida la unidad en una hoja de cálculo, recuperarla puede exigir volver a la fuente. Los nombres de columna deben contener la unidad.

**Ajustar por todo lo disponible.** Estandarizar por edad, oficio, barrio e ingreso a la vez parece prudente y puede eliminar el fenómeno que se quería estudiar, además de dejar celdas con dos o tres personas.

**Tratar un residuo como una medición.** Si la migración de una serie fue calculada con la ecuación de balance, esa migración absorbe todos los errores de los otros términos. Interpretar sus fluctuaciones como olas migratorias es interpretar ruido de registro.

**Reportar más cifras significativas que las que el dato soporta.** Una tasa de 28,571 por mil calculada sobre un censo con un margen de error del 10 % comunica una precisión inexistente. En un informe, «alrededor de 29 por mil, entre 26 y 32 según el denominador» es más honesto y más útil.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué la tasa bruta del Barrio Alto es mayor si sus dos tasas por edad son menores?
2. ¿Qué unidades tiene cada término de la ecuación de balance demográfico, y qué cambia si el intervalo entre censos es de diez años?
3. ¿En qué situación el promedio simple de dos tasas coincide con la tasa del agregado?
4. Da un ejemplo en el que ajustar por una variable de composición eliminaría precisamente el mecanismo que se quiere estudiar.
5. ¿Por qué un libro demográfico que cierra perfectamente puede ser falso?
6. Tienes una cifra de exportaciones de 1840 en «quintales». Enumera qué necesitas saber antes de sumarla a otra de 1910 en toneladas métricas.

La ficha de auditoría del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Clasificación y unidades | 20 % | Faltan unidades | Cada cifra tiene tipo y unidad | Detecta unidades que cambian dentro de una misma serie |
| Denominador y exposición | 25 % | Acepta el denominador dado | Identifica la población expuesta | Recalcula con un denominador alternativo defendible |
| Control de magnitud | 15 % | No lo hace | Un control con supuestos explícitos | Control con rangos y discusión de su asimetría |
| Composición | 25 % | No la considera | Señala la variable relevante | Estandariza o descompone y verifica que cierra |
| Reproducibilidad | 15 % | No se puede recalcular | Otro grupo reproduce tres cifras | Otro grupo reproduce todas, incluidas las conversiones |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un stock es cuánto hay en una fecha.
> - Un flujo es cuánto ocurre durante un intervalo.
> - Una tasa pone un conteo en relación con una base y un periodo.
> - Para comparar riesgo entre lugares de distinto tamaño no sirve el conteo bruto.
> - Promediar tasas sin considerar el tamaño de cada lugar da una cifra equivocada.
>
> **Si te quedas con una sola idea:** nunca compares dos números sin preguntar antes en qué unidades están y divididos por qué.
>
> 💡 **Tip:** Acostúmbrate a escribir la unidad al lado de cada cifra. La mitad de los enredos se arregla ahí.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bickel, P. J., Hammel, E. A., O'Connell, J. W. (1975). *Sex Bias in Graduate Admissions: Data from Berkeley*. Science. — El ejemplo empírico clásico de inversión por composición. Leer preguntando qué estructura causal hace razonable desagregar por departamento.
- Bridgman, P. W. (1922). *Dimensional Analysis*. Yale University Press. — Fundamento de la comprobación dimensional. Basta el primer capítulo, con la pregunta de qué puede saberse de una fórmula antes de tener datos.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras. Historical Statistics*. Ediciones UC. — Compilación de series históricas chilenas. Leer primero las notas metodológicas de la serie que se vaya a usar, buscando empalmes y cambios de unidad.
- Hudson, P. (2000). *History by Numbers: An Introduction to Quantitative Approaches*. Arnold. — Introducción para historiadores. Leer los capítulos iniciales con la pregunta de quién construyó las categorías que se cuentan.
- Kitagawa, E. M. (1955). *Components of a Difference Between Two Rates*. Journal of the American Statistical Association. — Origen de la descomposición usada en el ejemplo trabajado. Leer primero el caso de dos factores.
- Kula, W. (1986). *Measures and Men*. Princeton University Press. — Historia social de las medidas preindustriales. Leer preguntando quién ganaba con la ambigüedad de una unidad.
- Preston, S. H., Heuveline, P., Guillot, M. (2001). *Demography: Measuring and Modeling Population Processes*. Blackwell. — Manual de referencia. El capítulo inicial sobre tasas y personas-año es la continuación natural de esta clase.
- Simpson, E. H. (1951). *The Interpretation of Interaction in Contingency Tables*. Journal of the Royal Statistical Society. Series B. — Formulación clásica de la paradoja. Leer las secciones con ejemplos numéricos y preguntar cuándo la tabla agregada es la relevante.
- Stevens, S. S. (1946). *On the Theory of Scales of Measurement*. Science. — Artículo breve sobre qué operaciones admite cada tipo de escala. Leer preguntando en qué escala está una variable codificada de 0 a 3 por un asistente.
- Weinstein, L., Adam, J. A. (2008). *Guesstimation: Solving the World's Problems on the Back of a Cocktail Napkin*. Princeton University Press. — Entrenamiento en estimaciones de orden de magnitud. Resolver cinco problemas antes de leer sus soluciones.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C074 · Proxies arqueológicos y paleodemográficos](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C014 · Crecimiento exponencial →](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
