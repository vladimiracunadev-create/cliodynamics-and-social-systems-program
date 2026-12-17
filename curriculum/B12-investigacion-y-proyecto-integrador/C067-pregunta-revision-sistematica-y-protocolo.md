<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C094 · Pueblos originarios, Wallmapu y soberanía sobre los datos](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C068 · Diseño y construcción del dataset →](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
<!-- /nav -->

# C067 · Pregunta, revisión sistemática y protocolo

> **Bloque:** [B12 · Investigación y proyecto integrador](README.md) · **Nivel:** Aplicado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — hay razones sólidas y evidencia empírica para exigir búsquedas documentadas y planes de análisis previos; su aplicación a investigación histórica con fuentes ya conocidas requiere adaptaciones que siguen en discusión.

![Cuatro decisiones razonables tomadas mirando los datos llevan a Tomás hasta un p = 0,012](../../assets/diagramas/clases/C067.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo pasar de «me interesa este tema» a una pregunta que se pueda contestar. Aquí parte tu proyecto de investigación, y lo primero es escribir un protocolo: un documento corto, con fecha, que dice qué vas a preguntar, cómo lo vas a mirar y qué resultado te haría reconocer que estabas equivocado, todo antes de ver los resultados.
>
> **Piénsalo así.** Es como hacer la lista antes de ir al supermercado con hambre. Si decides qué comprar cuando ya estás frente a las repisas, cualquier cosa te va a parecer necesaria y después vas a encontrar razones para haberla traído.
>
> **Al terminar vas a poder** acotar una pregunta, documentar cómo buscaste lo que ya se sabe y escribir un protocolo breve que después se pueda comparar con lo que hiciste.
<!-- /intro -->

## 🏛️ Caso de apertura

Tomás, un estudiante **ficticio** de magíster, quiere mostrar que las crisis fiscales producen inestabilidad política. Tiene buenas razones: ha leído la teoría, conoce casos elocuentes y ha conseguido una serie de ingresos públicos y una cronología de golpes, motines y guerras civiles para ocho países a lo largo de noventa años.

Empieza por lo obvio: correlaciona caída de ingresos en un año con desorden al año siguiente. No sale nada. Piensa, con razón, que un año es poco tiempo para que una crisis fiscal madure, y prueba con dos. Sale débil. Observa que la cronología mezcla motines locales con golpes de Estado, que son cosas distintas, y se queda con los golpes. Mejora. Nota que dos países tenían rentas de exportación que amortiguaban el fisco, así que los excluye por razones teóricas. Mejora más. Finalmente recuerda que antes de 1870 las cuentas públicas eran muy poco fiables, y corta la serie allí. El coeficiente es grande, tiene el signo esperado y su valor p es 0,012.

Cada decisión de Tomás era defendible. Ninguna fue deshonesta. Y el resultado vale muy poco, porque **fue elegido entre decenas de análisis posibles precisamente por haber salido así**. Si los primeros intentos hubiesen funcionado, los golpes nunca se habrían separado de los motines; si con golpes hubiese salido mal y con motines bien, la explicación teórica para quedarse con motines habría estado igualmente disponible.

Andrew Gelman y Eric Loken llamaron a esta situación el jardín de los senderos que se bifurcan: no hace falta probar conscientemente muchas especificaciones para tener el problema, basta con que las decisiones dependan de los datos observados (Gelman y Loken, 2014). Joseph Simmons, Leif Nelson y Uri Simonsohn habían mostrado, con simulaciones y con experimentos deliberadamente absurdos, que la combinación de unas pocas flexibilidades corrientes puede llevar la tasa de falsos positivos muy por encima del 5 % nominal (Simmons et al., 2011).

Antes de seguir, escribe qué debería haber tenido Tomás en un cajón, fechado, antes de abrir la serie, para que el mismo resultado final fuese evidencia fuerte. Esa lista es, aproximadamente, el índice de un protocolo.

## 🎯 Propósito

Lo que le faltaba a Tomás cabía en unas pocas páginas y había que escribirlas antes. Si hubiera anotado, con fecha, que miraría golpes de Estado, con dos años de rezago, en esos ocho países y desde 1870, el mismo coeficiente sería una predicción cumplida. Como lo decidió sobre la marcha, es la descripción del mejor camino que encontró. Ese documento previo se llama protocolo, y es lo primero que vas a construir en este bloque.

Un protocolo dice qué vas a preguntar, qué se sabe ya, con qué unidades y variables vas a trabajar, qué análisis vas a correr, qué resultado contaría a favor, cuál en contra y qué harás cuando algo salga distinto de lo previsto. Importa porque te protege de ti: una persona honesta y competente que mira sus datos sin plan encontrará casi siempre algún corte temporal razonable y alguna especificación que sostiene su idea, y creerá de buena fe haberla predicho.

El problema de esta clase es, entonces, cómo pasar de «me interesan las crisis fiscales» a algo que te pueda llevar la contraria. Trabajaremos con una pregunta que te acompañará seis clases: *¿aumentan las caídas abruptas de ingresos fiscales la probabilidad de desorden político en los dos años siguientes, en repúblicas hispanoamericanas?* Puedes adoptarla, con datos sintéticos, o usar la tuya. Al cerrar deberías tener la pregunta acotada, una búsqueda bibliográfica que otra persona pueda repetir y un protocolo de no más de seis páginas, incluido el umbral bajo el cual dirás que tu hipótesis no se sostuvo.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Convertir** un tema en una pregunta con unidad de análisis, población, exposición, resultado, horizonte y comparación.
2. **Diseñar** una búsqueda bibliográfica reproducible y registrar su flujo de inclusión y exclusión.
3. **Extraer** de la literatura una matriz de evidencia que separe afirmaciones, diseños y datos.
4. **Formular** hipótesis rivales y la observación que discriminaría entre ellas.
5. **Distinguir** análisis confirmatorio y exploratorio y etiquetar cada uno.
6. **Calcular** cómo crece la probabilidad de un falso hallazgo con el número de análisis posibles.
7. **Redactar** un protocolo completo con criterios de abandono y una sección de desviaciones.

**Prerrequisitos:** epistemología, falsación y predicción ([C005](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md)), fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)), probabilidad e inferencia ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)) y series temporales con validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). El bloque supone recorridos los conceptos centrales de [B01](../B01-fundamentos-y-epistemologia/README.md) a [B11](../B11-historia-comparada-america-latina-y-chile/README.md), aunque puede hacerse consultándolos en paralelo.

## 🧩 Conceptos clave

**Pregunta contestable.** Es una pregunta que te deja decir de antemano qué datos te harían responder «sí» y qué datos te harían responder «no». Para lograrlo hay que fijar seis cosas: la unidad (qué es una fila de tu tabla), la población, la exposición, el resultado, el horizonte y la comparación. Compara: «¿qué papel jugó el fisco en la inestabilidad latinoamericana?» no es contestable, porque todo factor jugó algún papel y cualquier hallazgo cabe en la respuesta. «¿Suben los golpes de Estado en los dos años siguientes a una caída real de ingresos del 15 % o más?» sí lo es.

**Revisión sistemática.** Es una revisión de la literatura hecha de tal modo que otra persona, siguiendo tus pasos, llegue al mismo conjunto de textos. Eso exige anotar qué bases consultaste, con qué cadenas de búsqueda, en qué fecha, con qué criterios dejaste entrar o salir un trabajo y cuántos documentos quedaron en cada etapa; la guía PRISMA 2020 ordena ese registro y nació en las ciencias de la salud, de donde otros campos la adaptan (Page et al., 2021). Se confunde con una bibliografía bien escogida, y la diferencia es enorme: treinta trabajos elegidos porque apoyan tu hipótesis te informan de lo que ya piensas, mientras que una búsqueda documentada te muestra también lo que no encaja.

**Protocolo.** Piensa en una receta escrita y fechada antes de cocinar: el protocolo es el plan de tu investigación, redactado antes de conocer el resultado principal. Su utilidad aparece al final, cuando alguien lo pone junto al informe y puede ver qué se hizo como estaba previsto y qué no. Una sección de métodos redactada después de obtener los resultados puede ser impecable y aun así no ser un protocolo, porque no se puede saber si se escribió para describir lo hecho o para guiarlo.

**HARKing.** Es presentar como hipótesis de partida una que en realidad se formuló después de ver los datos; la sigla viene del inglés *hypothesizing after the results are known* y el análisis clásico es de Norbert Kerr (Kerr, 1998). Se reconoce con una pregunta simple: ¿existe algún documento anterior a los resultados que contenga esa hipótesis? Si no existe y el informe no declara que es posterior, hay HARKing. No lo es, en cambio, que un hallazgo inesperado te dé una idea nueva y la presentes abiertamente como exploratoria: eso es ciencia normal y a menudo la mejor parte del trabajo.

**Hipótesis rival.** Es otra explicación del mismo fenómeno que, en algún punto concreto, predice algo distinto de tu hipótesis principal. Lo que la hace útil es ese punto: puedes nombrar una observación que la favorecería a ella y no a ti. Por eso «es puro azar» no cuenta como rival, ya que es la hipótesis nula y no te dice qué mirar; sí cuenta, en cambio, la causalidad inversa («el desorden hundió la recaudación y no al revés»), que te manda a buscar fechas más finas.

**Criterio de abandono.** Es la condición, fijada antes de mirar, bajo la cual aceptarás que tu hipótesis principal no recibió apoyo. Para que funcione tiene que hablar de una cantidad que se pueda calcular y traer su umbral, por ejemplo «una diferencia menor de 3 puntos porcentuales». La versión floja, «revisaremos la hipótesis si la evidencia es contraria», deja para después justamente la decisión difícil, que es qué cuenta como contrario.

## 📖 Desarrollo

### De un tema a una pregunta en seis casillas

Casi todo proyecto empieza como un tema: fisco e inestabilidad, sequías y migración, élites y reforma. Para convertirlo en pregunta puedes llenar seis casillas, y conviene hacerlo con cuidado, porque cada casilla en blanco es una decisión que alguien tomará más tarde mirando los datos.

**Unidad.** ¿Qué es una fila de tu tabla? País-año, provincia-década, gobierno, batalla. La unidad decide qué variación podrás aprovechar y cuántas observaciones realmente independientes tendrás ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)).

**Población.** ¿Sobre qué conjunto se quiere concluir? Incluye territorio y período, con su justificación escrita antes de ver el resultado. «Desde 1870, porque antes las cuentas no existen de manera comparable» es una justificación; debe poder verificarse sin mirar la variable de resultado.

**Exposición.** ¿Cuál es la causa candidata y cómo se mide? «Caída abrupta de ingresos» exige un umbral: por ejemplo, una disminución real interanual superior al 15 %.

**Resultado.** ¿Qué cuenta como desorden? Golpe consumado, golpe intentado, guerra civil con cierto número de muertes, motín urbano. Cada definición es otra pregunta.

**Horizonte.** ¿En qué plazo se espera el efecto? Debe derivarse del mecanismo propuesto. Si el canal es el impago a la guarnición, meses; si es la erosión de legitimidad, años.

**Comparación.** ¿Contra qué? Contra los años sin caída del mismo país, contra países vecinos en el mismo año, contra la predicción de un modelo simple.

Gary King, Robert Keohane y Sidney Verba dedicaron un libro influyente a mostrar que estas decisiones de diseño tienen la misma lógica en investigación cualitativa y cuantitativa, incluida la advertencia contra seleccionar casos por el valor de la variable dependiente (King et al., 1994). Un estudio que solo mire países con golpes no puede decir nada sobre qué aumenta la probabilidad de golpes.

### Rivales antes que resultados

En 1890 el geólogo Thomas Chamberlin recomendó trabajar con **múltiples hipótesis de trabajo** a la vez, con el argumento de que quien adopta una sola termina encariñándose con ella y viendo confirmaciones en todas partes (Chamberlin, 1890). El consejo sigue siendo el mejor antídoto barato contra el sesgo de confirmación.

Para el proyecto conductor hay al menos cuatro. H1: la caída fiscal **causa** desorden al reducir la capacidad de pagar lealtades. R1: **causalidad inversa**, el desorden incipiente hunde la recaudación antes de que se registre como episodio. R2: **causa común**, un choque externo de precios produce a la vez caída fiscal y empobrecimiento, y es el empobrecimiento lo que moviliza. R3: **artefacto de registro**, los años de desorden tienen cuentas públicas peores o publicadas tarde, lo que genera caídas aparentes. Escribir los cuatro antes de tocar los datos cambia qué datos se van a buscar: R1 pide fechas mensuales, R2 pide precios o salarios, R3 pide información sobre la procedencia de cada cifra.

### La búsqueda reproducible

Una revisión para un proyecto de magíster no necesita la maquinaria completa de una revisión médica. Sí necesita ser reproducible. Mark Petticrew y Helen Roberts escribieron la guía de referencia para ciencias sociales (Petticrew y Roberts, 2006), y Hilary Arksey y Lisa O'Malley describieron la variante más ligera llamada revisión de alcance, útil cuando se quiere cartografiar qué existe antes de sintetizar resultados (Arksey y O'Malley, 2005).

El mínimo tiene cinco piezas. Primera, **dónde se buscó**: al menos un índice general, una base disciplinar y, para América Latina, bases regionales como SciELO o Redalyc, porque una búsqueda solo en índices anglosajones excluye de manera sistemática una parte importante de la historiografía. Segunda, **con qué cadenas**, en español, inglés y portugués cuando corresponda, copiadas textualmente. Tercera, **cuándo**, con fecha. Cuarta, **con qué criterios** de inclusión y exclusión, escritos antes de leer. Quinta, **cuántos documentos** quedaron en cada etapa: encontrados, sin duplicados, cribados por resumen, leídos completos, incluidos.

Hay un sesgo que la búsqueda no corrige sola. Robert Rosenthal llamó problema del cajón de archivos a la posibilidad de que los estudios con resultados nulos queden sin publicar (Rosenthal, 1979), y Annie Franco, Neil Malhotra y Gabor Simonovits lo documentaron en ciencias sociales siguiendo una cohorte de experimentos aprobados de antemano: los resultados nulos tenían una probabilidad mucho menor de ser escritos y publicados (Franco et al., 2014). La consecuencia práctica es incluir tesis, documentos de trabajo y actas, y anotar en la revisión que la literatura publicada probablemente sobrestima la fuerza de la relación.

### La matriz de evidencia

Leer cincuenta trabajos y resumirlos en prosa produce un capítulo que nadie puede auditar. La alternativa es una tabla con una fila por estudio y columnas fijas: afirmación principal, unidad y período, definición de la exposición, definición del resultado, diseño de identificación, fuente de los datos, tamaño del efecto en unidades interpretables, principal amenaza a la validez y disponibilidad de datos y código.

La tabla hace visibles tres cosas que la prosa oculta. Que varios «apoyos independientes» usan la misma base de datos, y por tanto no son independientes. Que estudios que parecen contradecirse miden resultados distintos. Y que hay celdas vacías —ningún estudio para antes de cierta fecha, ninguno con salarios— que son candidatas a ser la contribución de tu proyecto.

### El protocolo, sección por sección

```mermaid
flowchart TD
    A[Tema] --> B[Pregunta en seis casillas]
    B --> C[Búsqueda reproducible y matriz de evidencia]
    C --> D[Hipótesis principal y tres rivales]
    D --> E[Variables, fuentes y regla de faltantes]
    E --> F[Análisis principal único]
    F --> G[Criterio de apoyo y criterio de abandono]
    G --> H[Lista de análisis de sensibilidad]
    H --> I[Fechar y depositar el protocolo]
    I --> J[Mirar los resultados]
    J --> K{"¿Hubo que desviarse?"}
    K -->|Sí| L[Registrar la desviación, la razón y la fecha]
    K -->|No| M[Informar como confirmatorio]
    L --> N[Informar ambos análisis con sus etiquetas]
```

Dos elementos del esquema merecen comentario. El **análisis principal es uno**. Puede haber diez análisis de sensibilidad, pero la pregunta se contesta con uno designado de antemano; los demás informan cuánto depende la respuesta de decisiones razonables. Y el protocolo incluye una **sección de desviaciones vacía**, lista para llenarse. Desviarse no es una falta. Ocultar la desviación lo es.

### ¿Se puede preregistrar la historia?

La objeción es seria. El preregistro fue pensado para experimentos, donde los datos no existen cuando se escribe el plan. En historia, los datos existen desde hace un siglo y el investigador conoce los casos famosos. ¿Qué significa escribir «antes de ver el resultado» cuando ya sabes que hubo una guerra civil en 1891?

Brian Nosek y colaboradores, al defender la distinción entre predicción y posdicción, discuten explícitamente la situación de datos preexistentes y recomiendan declarar qué se conocía de ellos al momento de planificar (Nosek et al., 2018). Para la investigación histórica esto se traduce en cuatro prácticas. **Declaración de conocimiento previo**: qué casos y qué patrones conoces ya. **Separación por ceguera parcial**: construir la variable de exposición sin tener delante la de resultado, idealmente con personas distintas. **Reserva de casos**: dejar países o décadas sin abrir para una prueba final. Y **preferencia por predicciones auxiliares** que no conoces: puedes saber que hubo una guerra civil e ignorar por completo qué hicieron los sueldos de la guarnición en los dieciocho meses anteriores.

Ninguna de estas prácticas reproduce la fuerza de un preregistro experimental. Todas mejoran mucho la situación de partida.

### Cuánto cuesta no tener protocolo

El argumento puede hacerse aritmético. Si no existe ninguna relación y se corre un análisis con umbral del 5 %, la probabilidad de un falso hallazgo es 0,05. Si se dispone de $k$ análisis independientes y se informa el mejor, es

$$
1-0{,}95^k.
$$

Con diez análisis, 40 %. Con veinte, 64 %. Los análisis de Tomás no eran independientes, lo que reduce la cifra, pero el número de combinaciones era mucho mayor que veinte: dos o tres retrasos, tres definiciones del resultado, varias exclusiones de países y varios años de corte se multiplican rápidamente. La práctica en código de esta clase lo mide.

## 🧮 Ejemplo trabajado

![Golpes esperados tras 73 caídas fiscales según no haya efecto, suba el riesgo 20 % o se duplique](../../assets/diagramas/clases/C067-ejemplo.svg)

Escribamos la versión abreviada del protocolo del proyecto conductor. Los países, fechas de búsqueda y cifras de cribado son **ficticios**; la estructura es la que debes entregar.

**Paso 1. Pregunta en seis casillas.**

| Casilla | Decisión |
|---|---|
| Unidad | País-año |
| Población | Ocho repúblicas, 1870-1960 |
| Exposición | Caída real interanual de ingresos fiscales mayor o igual a 15 % en $t$ |
| Resultado | Al menos un golpe de Estado intentado o consumado en $t+1$ o $t+2$ |
| Horizonte | Dos años |
| Comparación | Países-año sin caída, en los mismos países; y tasa base por país |

**Paso 2. Contar antes de prometer.** Ocho países por 91 años dan 728 países-año. Si las caídas ocurren en el 10 % de ellos, habrá unas 73 exposiciones. Si la probabilidad de golpe en una ventana de dos años es del 15 %, se esperan unos 11 episodios tras caídas si no hay efecto y unos 22 si la exposición duplica el riesgo. La comparación es factible para detectar un efecto grande y **no lo es para un efecto de 20 %**, que implicaría 13 contra 11. Esta frase va en el protocolo.

**Paso 3. Búsqueda.** Cadena en español: `("crisis fiscal" OR "ingresos públicos") AND ("golpe de Estado" OR inestabilidad) AND ("América Latina" OR Hispanoamérica)`, con equivalente en inglés. Resultados ficticios: 412 registros, 351 sin duplicados, 74 tras cribar resúmenes, 29 leídos completos, 17 incluidos en la matriz.

**Paso 4. Hipótesis y rivales con su discriminador.**

| Hipótesis | Predicción distintiva |
|---|---|
| H1 capacidad de pago | El aumento de riesgo es mayor donde el gasto militar era una fracción alta del presupuesto |
| R1 causalidad inversa | Los episodios de protesta registrados en prensa preceden a la caída dentro del año $t$ |
| R2 causa común | El efecto desaparece al condicionar por términos de intercambio |
| R3 artefacto de registro | Las caídas se concentran en años cuyas cuentas fueron publicadas con retraso |

**Paso 5. Análisis principal único.** Diferencia en la proporción de países-año seguidos por golpe entre expuestos y no expuestos, calculada dentro de cada país y promediada con pesos proporcionales al número de exposiciones. Intervalo del 90 % por permutación de los años de exposición dentro de cada país.

**Paso 6. Criterios.** *Apoyo:* diferencia de al menos 8 puntos porcentuales y menos del 5 % de las permutaciones con diferencia igual o mayor. *Abandono:* diferencia menor de 3 puntos. *Zona intermedia:* se informará como no concluyente, sin análisis adicionales destinados a moverla.

**Paso 7. Sensibilidad preespecificada.** Umbrales de caída de 10 % y 20 %; horizonte de un año; resultado restringido a golpes consumados; exclusión de cada país por turno. Se informarán todos, en una sola figura.

**Paso 8. Conocimiento previo y reserva.** Se declara conocer la cronología general de golpes en Chile, Perú y Argentina y no haber visto series fiscales anuales de los otros cinco países. La exposición será codificada por una persona sin acceso a la cronología. El período 1946-1960 queda reservado y no se abrirá hasta terminar el análisis principal en 1870-1945.

**Paso 9. Desviaciones.** Sección vacía, con columnas: fecha, qué cambió, por qué, si se conocía el resultado principal al decidirlo.

## 💻 Práctica en código

El programa simula la situación de Tomás con datos **sintéticos en los que no existe ninguna relación**. Compara la frecuencia de «hallazgos» para quien corre el análisis preespecificado y para quien elige el mejor entre combinaciones de horizonte, subconjunto de países y período. Solo biblioteca estándar.

```python
import math
import random

PAISES, ANIOS = 8, 90

def mundo(rng):
    caida = [[rng.random() < 0.12 for _ in range(ANIOS)] for _ in range(PAISES)]
    golpe = [[rng.random() < 0.09 for _ in range(ANIOS)] for _ in range(PAISES)]
    return caida, golpe

def valor_p(caida, golpe, horizonte, paises, inicio):
    a = n1 = b = n0 = 0
    for i in paises:
        for t in range(inicio, ANIOS - horizonte):
            y = any(golpe[i][t + 1:t + 1 + horizonte])
            if caida[i][t]:
                n1 += 1; a += y
            else:
                n0 += 1; b += y
    if n1 < 5 or n0 < 5:
        return 1.0
    p = (a + b) / (n1 + n0)
    if p in (0, 1):
        return 1.0
    z = (a / n1 - b / n0) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n0))
    return 0.5 * math.erfc(z / math.sqrt(2))   # prueba unilateral

horizontes = (1, 2, 3)
subconjuntos = [list(range(8))] + [[j for j in range(8) if j not in par]
                for par in ((0, 1), (2, 3), (4, 5), (6, 7))]
inicios = (0, 15, 30)

rng = random.Random(67)
R = 600
fijo = flexible = 0
for _ in range(R):
    c, g = mundo(rng)
    fijo += valor_p(c, g, 2, subconjuntos[0], 0) < 0.05
    mejor = min(valor_p(c, g, h, s, i)
                for h in horizontes for s in subconjuntos for i in inicios)
    flexible += mejor < 0.05

k = len(horizontes) * len(subconjuntos) * len(inicios)
print(f"analisis posibles: {k}")
print(f"falsos hallazgos con protocolo:  {100 * fijo / R:5.1f} %")
print(f"falsos hallazgos eligiendo:      {100 * flexible / R:5.1f} %")
print(f"cota si fueran independientes:   {100 * (1 - 0.95 ** k):5.1f} %")
```

La primera tasa debe quedar en el entorno del 5 %, con algo de variación por tratarse de una aproximación normal y de ventanas solapadas. La segunda es varias veces mayor, **en un mundo donde caídas y golpes se sortearon por separado**. La tercera línea muestra cuál sería la tasa si los 45 análisis fueran independientes; la observada es menor porque comparten datos, y sigue siendo inaceptable.

Extensiones. Primera: añade una cuarta flexibilidad, dos definiciones del resultado, y vuelve a medir. Segunda: introduce un efecto verdadero haciendo más probable el golpe tras una caída, y compara la potencia del análisis fijo con la del flexible; verás por qué la flexibilidad es tentadora. Tercera: implementa la reserva de casos —elige la mejor especificación con los primeros 60 años y evalúala en los últimos 30— y mide la tasa de falsos hallazgos del procedimiento completo.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es el problema que motiva la clase. Cuando el análisis se va ajustando a lo que muestran los datos (el corte temporal, el retraso, los países incluidos), la tasa de falsos positivos sube por encima de lo que anuncia el 5 %. No es una opinión: sale de la aritmética, se reproduce por simulación y se ha documentado en varias disciplinas. De la misma familia es otro hecho bien establecido, que los resultados nulos se publican mucho menos que los positivos, de modo que la literatura visible exagera la fuerza de las relaciones.

Sobre la solución hay menos certeza, aunque sí buenas razones. Que el preregistro y los protocolos públicos mejoran la credibilidad de lo que se publica es plausible por lógica y hay cambios medibles en los patrones de resultados tras su adopción en algunos campos. Pero un protocolo vale lo que vale su calidad, y solo sirve si alguien lo compara después con el informe.

Donde de verdad se discute es en su aplicación a la historia y a la investigación cualitativa. Una posición dice que se importa un molde experimental a un oficio cuyo valor está en dejar que las fuentes reformulen la pregunta; la otra responde que basta con separar con honestidad lo que se planeó de lo que se descubrió. Ambas coinciden en lo esencial, que es no presentar lo encontrado como si se hubiera predicho.

Tampoco conviene esperar demasiado de la revisión sistemática: documenta tu búsqueda, pero no hace aparecer los estudios que nunca se escribieron ni las fuentes que nadie conservó. Y un protocolo no garantiza verdad: un resultado preregistrado puede ser falso, uno exploratorio puede ser cierto, y ningún plan compensa una pregunta trivial o una medición inválida.

## 🌎 Desde Chile y América Latina

Hacer este proyecto desde América Latina trae cuatro particularidades que conviene escribir en el protocolo desde el comienzo.

La primera es dónde está la literatura. Buena parte de la historia fiscal, agraria y política de la región está en libros de editoriales universitarias latinoamericanas, en revistas nacionales y en tesis, y los índices internacionales la cubren mal. Para Chile, una búsqueda razonable incluye el catálogo de la Biblioteca Nacional, Memoria Chilena, los repositorios de tesis de las universidades y revistas como *Historia*, de la Pontificia Universidad Católica de Chile. Si tu cadena de búsqueda está solo en inglés, la matriz de evidencia describirá lo que se ha dicho de la región desde fuera.

La segunda es que las series de datos están repartidas de manera desigual. Chile cuenta con una compilación larga y documentada, la de Díaz, Lüders y Wagner (Díaz et al., 2016), y otros países tienen compilaciones de calidad y extensión diversas. La tentación es elegir los países por la comodidad de sus datos, y ahí hay una trampa: los países con buenas series suelen ser los de instituciones más estables, y eso está relacionado con tu variable de resultado. Por eso el protocolo debe decir cómo se eligió la muestra y qué países quedaron fuera por falta de datos.

La tercera es el tiempo que cuesta llegar a los archivos. Si tu plan depende de documentos del Archivo Nacional Histórico o de archivos provinciales, incluye un piloto de dos días para estimar cuántos folios por hora puedes procesar y en qué proporción de los años hay información. Ese dato entra en el conteo del paso 2 del ejemplo.

La cuarta es ética y de lugar. Las preguntas sobre desorden político tocan pasados recientes, con víctimas y familiares vivos, y palabras como «motín», «subversión» o «pacificación» fueron con frecuencia producidas por una de las partes del conflicto. El protocolo debe definir el vocabulario de codificación, justificar sus términos y, cuando haya personas o comunidades identificables, pasar por la revisión ética correspondiente, con los criterios de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md) y [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

## 🛠️ Taller y ejercicios

**Taller: ataca tu propio protocolo.** Escribe un borrador de no más de seis páginas con la estructura del ejemplo trabajado y déjalo reposar un día. Vuelve a leerlo como si lo hubiera escrito otra persona y tuvieras que ejecutarlo al pie de la letra: marca cada punto en que te verías obligado a tomar una decisión que el documento no toma. Después cambia de bando. Eres quien defiende al rival más fuerte: escribe la especificación con la que intentarías hundir tu hipótesis. Con esas dos listas, corrige. **Entregable del bloque, pieza 1:** el protocolo fechado, con las objeciones que encontraste y lo que hiciste con cada una. Si lo haces con otras personas, intercambien borradores: un lector ajeno ve huecos que tú ya rellenas de memoria.

**Ejercicio 1 (básico).** Convierte en pregunta de seis casillas el tema «sequías y conflicto rural en Chile central».

<details>
<summary>Solución</summary>

Una respuesta posible. Unidad: departamento o provincia por año. Población: provincias entre Aconcagua y Ñuble, 1900-1970, con límites administrativos armonizados. Exposición: índice de precipitación anual por debajo del percentil 15 de la serie local. Resultado: al menos un conflicto colectivo rural registrado en una fuente definida de antemano. Horizonte: el mismo año agrícola y el siguiente. Comparación: la misma provincia en años sin sequía, con efectos de año nacional. Hay otras respuestas válidas; lo que se evalúa es que ninguna casilla quede para decidirse mirando el resultado.

</details>

**Ejercicio 2 (básico-intermedio).** Si no existe relación y un investigador dispone de 14 especificaciones independientes, ¿cuál es la probabilidad de que al menos una dé $p<0{,}05$? ¿Qué umbral por análisis mantendría la tasa global en 5 %?

<details>
<summary>Solución</summary>

La probabilidad es $1-0{,}95^{14}\approx 0{,}512$: algo más de la mitad. Para que la tasa global sea 0,05 se necesita $1-(1-\alpha)^{14}=0{,}05$, es decir $\alpha\approx 0{,}00366$. La corrección de Bonferroni, $0{,}05/14\approx 0{,}00357$, da casi lo mismo. Con especificaciones correlacionadas, estas correcciones son conservadoras. Nada de esto ayuda si el número de especificaciones posibles no se conoce, que es el problema del jardín de los senderos.

</details>

**Ejercicio 3 (intermedio).** Un protocolo dice: «consideraremos apoyada la hipótesis si encontramos una relación positiva y significativa en alguna de las principales especificaciones». Identifica tres defectos y reescribe la frase.

<details>
<summary>Solución</summary>

Defectos: «alguna» permite elegir después entre análisis; «principales» no está definido; «significativa» no fija umbral ni prueba, y no exige un tamaño de efecto relevante. Reescritura: «Consideraremos apoyada H1 si, en el análisis de la sección 5 y solo en él, la diferencia de riesgo es de al menos 8 puntos porcentuales y menos del 5 % de 10.000 permutaciones dentro de país produce una diferencia igual o mayor. Consideraremos no apoyada H1 si la diferencia es menor de 3 puntos».

</details>

**Ejercicio 4 (intermedio-avanzado).** A mitad del proyecto descubres que en dos países el año fiscal comenzaba en julio y la serie los asigna al año calendario de cierre. Todavía no has calculado el resultado principal. ¿Qué haces y qué escribes? ¿Y si ya lo hubieras calculado y la corrección lo hiciera significativo?

<details>
<summary>Solución</summary>

En el primer caso, corriges la asignación, anotas en la sección de desviaciones la fecha, el hallazgo, la regla nueva y que el resultado principal no se conocía; el análisis sigue siendo confirmatorio. En el segundo, informas ambos resultados, el del protocolo original y el corregido, con la fecha de la corrección y la declaración de que se decidió conociendo el primero. Puedes argumentar que el corregido es el mejor estimador, porque la razón es independiente del resultado, pero el lector debe poder juzgarlo. No es admisible presentar solo el corregido como si hubiera sido el plan.

</details>

**Ejercicio 5 (avanzado).** Con los números del paso 2 del ejemplo trabajado, un evaluador propone añadir como resultado secundario las guerras civiles, que ocurren en el 2 % de las ventanas de dos años. Argumenta si el proyecto debe incluirlas como resultado confirmatorio.

<details>
<summary>Solución</summary>

Con 73 exposiciones y una tasa base de 2 %, se esperan alrededor de 1,5 episodios tras caídas si no hay efecto y alrededor de 3 si la exposición duplica el riesgo. Ninguna regla razonable distinguirá con fiabilidad entre 1,5 y 3 episodios esperados, y uno o dos casos codificados de otro modo invertirían la conclusión. Incluirlas como confirmatorias produciría un resultado nulo sin información o un positivo frágil. Lo adecuado es declararlas descriptivas, listar los episodios con sus fuentes y, si interesan de verdad, diseñar un estudio aparte con más unidades o con estudio de casos.

</details>

## ⚠️ Errores frecuentes

**Empezar por los datos disponibles.** Encuentras una base atractiva y le buscas una pregunta; el resultado es una pregunta con la forma de las columnas de esa base. Conviene invertir el orden: primero la pregunta, después el inventario de lo que haría falta para contestarla.

**Seleccionar por la variable de resultado.** Si estudias solo países con golpes o solo provincias con revueltas, no tienes con qué comparar, y entonces no puedes decir qué hace más probable un golpe o una revuelta.

**Escribir un protocolo de veinte páginas.** Un documento tan largo que nadie puede cotejarlo con el informe final no restringe nada. Seis páginas con decisiones claras valen más que veinte con intenciones.

**No contar antes de prometer.** Muchos proyectos, por su tamaño, no tienen cómo distinguir la hipótesis de su contraria. El cálculo del paso 2 toma diez minutos y puede ahorrar un año.

**Tratar la desviación como un fracaso.** Si registrar un cambio da vergüenza, la gente lo oculta. La sección de desviaciones existe para que desviarse sea barato y visible.

**Confundir revisión con autoridad.** Que diecisiete trabajos afirmen la relación no la establece, sobre todo si catorce usan la misma cronología y ninguno publicó sus nulos. La matriz de evidencia sirve para ver eso.

## ✅ Autoevaluación y rúbrica

Imagina que Tomás te manda su resultado, entusiasmado, y te pide una opinión antes de enviarlo a una revista. Contéstale por escrito, apoyándote en estas preguntas y sin volver al texto:

1. ¿Por qué el resultado de Tomás vale poco si cada una de sus decisiones era defendible?
2. Nombra las seis casillas de una pregunta contestable y llénalas para tu proyecto.
3. Da un rival por causalidad inversa y uno por artefacto de registro para tu hipótesis.
4. ¿Qué conocimiento previo de tus datos deberías declarar en el protocolo?
5. ¿Cuál es tu criterio de abandono, con su umbral?
6. ¿Qué tamaño de efecto podría detectar tu diseño, aproximadamente, y cuál no?

El protocolo se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Pregunta | 20 % | Tema amplio | Seis casillas completas | Cada casilla justificada por el mecanismo |
| Revisión | 20 % | Bibliografía a favor | Búsqueda reproducible con conteos | Matriz de evidencia con amenazas |
| Rivales | 20 % | Solo la nula | Tres rivales con predicción distintiva | Fuente identificada para discriminar |
| Plan de análisis | 25 % | Varios análisis posibles | Análisis principal único y sensibilidad listada | Incluye conteo de factibilidad |
| Criterios y desviaciones | 15 % | Ausentes | Apoyo y abandono con umbrales | Declaración de conocimiento previo y reserva |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una pregunta sirve si puedes imaginar datos que te digan que sí y otros que te digan que no.
> - Revisar la literatura en serio es dejar anotado dónde buscaste, qué dejaste entrar y por qué.
> - El protocolo se escribe antes de mirar resultados; su gracia es protegerte de ti.
> - Si eliges solo los casos donde pasó lo que estudias, no puedes saber qué lo hace más probable.
> - Antes de prometer, cuenta si tienes suficientes casos para distinguir tu idea de su contraria.
>
> **Si te quedas con una sola idea:** decide qué te haría cambiar de opinión antes de ver los datos.
>
> 💡 **Tip:** Haz la prueba con tu pregunta: escribe en una línea qué resultado sería un «no». Si no te sale, todavía es un tema.
>
> 💡 **Tip:** Apunta a pocas páginas con decisiones claras; no necesitas un documento enorme.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Gelman, A., Loken, E. (2014). *The statistical crisis in science*. American Scientist. — El jardín de los senderos que se bifurcan, explicado para no especialistas. Primera lectura de la clase.
- Simmons, J. P., Nelson, L. D., Simonsohn, U. (2011). *False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant*. Psychological Science. — Demostración por simulación y por experimento. Leer las simulaciones.
- Kerr, N. L. (1998). *HARKing: Hypothesizing after the results are known*. Personality and Social Psychology Review. — Origen del término y análisis de sus costos. Lectura selectiva.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. — Argumento a favor del preregistro, con los casos difíciles. Leer la parte sobre datos preexistentes.
- Chamberlin, T. C. (1890). *The method of multiple working hypotheses*. Science. — Ensayo clásico sobre trabajar con rivales. Breve y vigente.
- King, G., Keohane, R. O., Verba, S. (1994). *Designing Social Inquiry: Scientific Inference in Qualitative Research*. Princeton University Press. — Diseño de investigación común a enfoques cualitativos y cuantitativos. Leer el capítulo sobre selección de observaciones.
- Page, M. J., McKenzie, J. E., Bossuyt, P. M., et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ. — Estándar de reporte de revisiones. Usar su diagrama de flujo como plantilla.
- Petticrew, M., Roberts, H. (2006). *Systematic Reviews in the Social Sciences: A Practical Guide*. Blackwell. — Guía práctica para ciencias sociales. Consultar para la búsqueda y la extracción.
- Arksey, H., O'Malley, L. (2005). *Scoping studies: towards a methodological framework*. International Journal of Social Research Methodology. — Revisión de alcance. Útil cuando todavía no hay pregunta cerrada.
- Rosenthal, R. (1979). *The file drawer problem and tolerance for null results*. Psychological Bulletin. — Sesgo por resultados nulos no publicados. Artículo breve.
- Franco, A., Malhotra, N., Simonovits, G. (2014). *Publication bias in the social sciences: Unlocking the file drawer*. Science. — Evidencia directa del cajón de archivos. Leer entero.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Series fiscales y económicas chilenas para proyectos del bloque. Revisar cobertura y definiciones antes de escribir el protocolo.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C094 · Pueblos originarios, Wallmapu y soberanía sobre los datos](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C068 · Diseño y construcción del dataset →](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
