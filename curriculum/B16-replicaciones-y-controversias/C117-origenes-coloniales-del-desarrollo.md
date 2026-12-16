<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C116 · Dioses moralizantes: publicación, retractación y debate](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C118 · El gran nivelador: ¿solo la catástrofe reduce la desigualdad? →](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
<!-- /nav -->

# C117 · Orígenes coloniales del desarrollo: Acemoglu, Johnson, Robinson y Albouy

> **Bloque:** [B16 · Replicaciones y controversias](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — que las instituciones importan para el desarrollo tiene apoyo amplio, pero la estimación causal concreta obtenida con la mortalidad de colonos como instrumento es sensible a los datos y sus supuestos de identificación siguen discutidos.

![Mapa de la clase C117](../../assets/diagramas/clases/C117.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De uno de los artículos más citados de la economía, que usa la mortalidad de los colonos europeos para argumentar que las instituciones explican por qué hay países más ricos que otros. Vas a ver cómo funciona su método y por qué se discutió tanto qué número le corresponde a cada país.
>
> **Piénsalo así.** Quieres saber si ir en bici al trabajo mejora la salud, pero la gente sana anda más en bici. Entonces buscas algo externo, como que hayan puesto una ciclovía frente a ciertas casas. El truco funciona solo si esa ciclovía no afecta la salud por ningún otro camino.
>
> **Al terminar vas a poder** explicar qué es una variable instrumental, qué supuestos exige y cómo se audita un resultado que depende de ella.
<!-- /intro -->

## 🏛️ Caso de apertura

Sigamos el recorrido de una sola celda. Un investigador quiere saber cuántos europeos morían, por cada mil y por año, en un territorio tropical determinado durante la primera mitad del siglo XIX. No existe un censo de colonos con sus defunciones. Lo que sí existe, en varios lugares, son informes médicos militares: los ejércitos llevaban cuenta de sus enfermos y sus muertos porque un soldado muerto era un costo. El historiador Philip Curtin trabajó sistemáticamente ese material, en libros como *Death by Migration* (Curtin, 1989), y sus cifras fueron una fuente principal para la variable de Acemoglu, Johnson y Robinson. Para América Latina y otras zonas los autores recurrieron además a otras fuentes, incluidas series sobre mortalidad de eclesiásticos recopiladas por Héctor Gutiérrez.

Ahora aparecen las decisiones. La cifra de una guarnición en tiempo de paz no es comparable con la de una columna en campaña, que marcha, pasa hambre y bebe agua contaminada. La mortalidad de soldados reclutados localmente o traídos de otra colonia no es la de europeos recién llegados. La de obispos, que eran hombres de edad avanzada, no es la de jóvenes en un cuartel, y para hacerlas comparables hay que aplicar algún factor de conversión. Y cuando para un país no hay ninguna cifra, existe la opción de asignarle la de un vecino o la de un territorio considerado de ambiente epidemiológico similar.

Cada una de esas decisiones es defendible en algún caso. La pregunta del árbitro es otra: **¿están tomadas con una regla uniforme, fijada con independencia del resultado, y cambia la conclusión si se toman de otra manera razonable?**

El comentario de Albouy partió de ahí. Su constatación más citada es que, de los 64 países de la muestra base, 36 tenían tasas de mortalidad asignadas a partir de otros países, a menudo sobre la base de argumentos de similitud que consideraba débiles o contradictorios. Además, sostuvo que la mezcla de tasas de campaña y de cuartel no era neutral. Cuando corrigió por esas cuestiones, la relación entre mortalidad y riesgo de expropiación —la primera etapa del modelo— perdía fuerza, a veces hasta dejar de ser estadísticamente distinguible de cero, y con ella se volvían poco fiables las estimaciones del efecto institucional.

Los autores respondieron que esas conclusiones dependían de descartar datos informativos y de codificar de manera discutible las campañas, y que con tratamientos alternativos, incluida la limitación de valores extremos, sus resultados se mantenían. Esta clase no te pedirá elegir bando por simpatía. Te pedirá saber qué tabla habría que construir para decidir.

## 🎯 Propósito

«The Colonial Origins of Comparative Development», publicado por Daron Acemoglu, Simon Johnson y James Robinson en la *American Economic Review* (Acemoglu et al., 2001), es uno de los artículos más citados de la economía contemporánea y parte del cuerpo de trabajo por el que sus tres autores recibieron en 2024 el Premio de Ciencias Económicas en memoria de Alfred Nobel. Su argumento cabe en una línea: donde los europeos morían mucho no se asentaron, donde no se asentaron construyeron instituciones extractivas, esas instituciones persistieron y por eso esos países son hoy más pobres. Su método también: usar la mortalidad de los colonos como variable instrumental para la calidad institucional.

Más tarde la misma revista publicó un comentario de David Albouy (Albouy, 2012) que cuestionaba la construcción de la variable de mortalidad, junto con una respuesta extensa de los autores (Acemoglu et al., 2012). Es, probablemente, la auditoría de datos históricos más instructiva que existe en economía: nadie discute que el código corre; se discute **qué número corresponde a cada país y por qué**.

La decisión de investigación que habilita esta clase es la siguiente: **cómo dictaminar una afirmación causal de larga duración identificada con un instrumento histórico**. Esto incluye saber reconstruir un estimador de variables instrumentales a mano, distinguir un problema de relevancia de uno de exclusión, comprender por qué un instrumento débil infla a la vez la estimación y la falsa sensación de certeza, y auditar el proceso de asignación de valores históricos a unidades modernas. Para la cliodinámica el asunto es de primer orden, porque la mayor parte de nuestras variables explicativas interesantes son endógenas y la tentación de buscar un «experimento de la historia» es permanente.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formular** el modelo de dos etapas del artículo de 2001 e identificar sus tres supuestos: relevancia, independencia y exclusión.
2. **Calcular a mano** un estimador de Wald y explicar por qué es el cociente entre una forma reducida y una primera etapa.
3. **Distinguir** la objeción de medición de Albouy de la objeción de exclusión formulada por otros autores.
4. **Simular** cómo cambian la primera etapa y la estimación cuando varios países comparten el mismo valor imputado.
5. **Interpretar** un conjunto de confianza de Anderson-Rubin y explicar por qué puede ser no acotado.
6. **Diseñar** una tabla de procedencia para una variable histórica asignada a unidades modernas.
7. **Redactar** un dictamen que separe lo que el artículo establece, lo que sugiere y lo que no puede decir.

**Prerrequisitos:** regresión lineal y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), diseños cuasiexperimentales y experimentos naturales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)), Estado, instituciones y capacidad ([C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)). Ayuda conocer el problema de Galton ([C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)) y la clase sobre América Latina, desarrollo y fragilidad ([C065](../B11-historia-comparada-america-latina-y-chile/C065-america-latina-desarrollo-y-fragilidad.md)).

## 🧩 Conceptos clave

**Variable instrumental.** Una variable $Z$ sirve como instrumento para estimar el efecto de $X$ sobre $Y$ si mueve $X$, es independiente de los determinantes omitidos de $Y$ y afecta a $Y$ únicamente a través de $X$. *Definición operacional:* se estima el efecto como el cociente entre la asociación de $Z$ con $Y$ y la asociación de $Z$ con $X$. *Contraejemplo:* la latitud se correlaciona con las instituciones, pero tiene demasiadas vías plausibles hacia el ingreso (agricultura, enfermedades, comercio) para servir como instrumento de ellas.

**Restricción de exclusión.** Es el supuesto de que no existe ningún camino de $Z$ a $Y$ que no pase por $X$. *Definición operacional:* no es contrastable de forma completa con los mismos datos en un modelo exactamente identificado; se defiende con historia, con controles por canales rivales y con poblaciones placebo. *Contraejemplo:* si los lugares mortíferos para europeos en 1830 siguen teniendo alta carga de malaria y la malaria reduce la productividad actual, hay un camino directo y la exclusión falla.

**Instrumento débil.** Un instrumento es débil cuando su asociación con $X$ es pequeña respecto del ruido. *Definición operacional:* un estadístico $F$ de primera etapa bajo; la regla práctica de 10, asociada a Staiger y Stock (1997), es una guía histórica que la literatura posterior ha refinado. *Contraejemplo:* una correlación de primera etapa «significativa al 5 %» puede corresponder a un $F$ cercano a 4 y ser del todo insuficiente para confiar en intervalos convencionales.

**Conjunto de Anderson-Rubin.** Es el conjunto de valores del efecto causal que no se rechazan al contrastar si, descontado ese efecto de $Y$, el residuo queda sin relación con $Z$. *Definición operacional:* para cada candidato $\beta_0$ se regresa $Y-\beta_0 X$ sobre $Z$ y se conserva $\beta_0$ si el coeficiente no es significativo. Su cobertura no depende de la fuerza del instrumento. *Contraejemplo:* el intervalo «coeficiente más o menos dos errores estándar» sí depende de ella, y puede ser estrecho justamente cuando no debería.

**Procedencia del dato.** Es la cadena documentada que une un valor en la matriz con una fuente, una población, un periodo y una transformación. *Definición operacional:* un tercero puede reconstruir el valor sin consultar a los autores. *Contraejemplo:* «mortalidad: 280 por mil, Curtin» no es procedencia si no dice qué unidad militar, qué años, qué situación operativa y si el valor es propio o prestado de otro territorio.

**Persistencia.** Es la afirmación de que un estado pasado condiciona un estado presente por mecanismos que se reproducen en el tiempo. *Definición operacional:* se especifican los eslabones intermedios y se observan en fechas intermedias. *Contraejemplo:* una correlación entre 1800 y 1995 sin ningún dato sobre 1900 es compatible con persistencia, con una causa común que actuó dos veces o con reversiones y reencuentros.

## 📖 Desarrollo

### Origen intelectual: geografía, cultura o instituciones

A fines de la década de 1990 la pregunta por las causas profundas de la desigualdad entre naciones tenía tres familias de respuesta. La geográfica, representada entre otros por Jeffrey Sachs y en otra clave por Jared Diamond, enfatizaba clima, enfermedades, suelos y acceso a mercados. La cultural apelaba a valores, confianza o religión. La institucional, heredera de Douglass North y de la nueva historia económica, sostenía que las reglas que protegen la propiedad y limitan la arbitrariedad del poder determinan la inversión en capital físico, humano y tecnológico.

El obstáculo empírico era evidente: los países ricos pueden permitirse mejores instituciones, de modo que la correlación entre ambas cosas no dice en qué dirección corre la causa. Robert Hall y Charles Jones habían intentado resolverlo con instrumentos vinculados a la influencia europea occidental. Stanley Engerman y Kenneth Sokoloff (véase Engerman y Sokoloff, 2012) habían propuesto, con énfasis en las Américas, que la dotación de factores (cultivos de plantación, minería, población indígena sometible) generó sociedades desiguales cuyas élites diseñaron instituciones excluyentes. El aporte de Acemoglu, Johnson y Robinson fue unir un mecanismo histórico de ese tipo con un instrumento concreto y cuantificable.

Conviene presentar el argumento en su versión más fuerte. No dice que el colonialismo «bueno» enriqueciera a nadie. Dice que el colonialismo adoptó estrategias distintas según las condiciones de asentamiento, que donde se asentaron muchos europeos estos exigieron para sí derechos y contrapesos, y que donde el negocio consistía en extraer con pocos europeos se construyeron aparatos de coerción que los gobiernos posteriores a la independencia encontraron rentable conservar. Las poblaciones indígenas y esclavizadas pagaron el costo en ambos escenarios, de formas diferentes.

### Mecanismo y modelo

La cadena causal tiene cinco eslabones y el diagrama los separa junto con los puntos de ataque de las distintas críticas.

```mermaid
flowchart TD
    A[Entorno epidemiologico] --> B[Mortalidad de europeos]
    B --> C[Volumen de asentamiento]
    C --> D[Instituciones tempranas]
    D --> E[Instituciones actuales: riesgo de expropiacion]
    E --> F[Ingreso por habitante en 1995]
    M[Critica de medicion: Albouy] -.-> B
    H[Critica de capital humano: Glaeser et al.] -.-> C
    G[Critica geografica: enfermedades hoy] -.-> A
    A -.->|Camino directo posible| F
    C -.->|Camino directo posible| F
```

En forma estadística hay dos ecuaciones. La segunda etapa relaciona ingreso e instituciones:

$$
\log y_i=\mu+\alpha R_i+\gamma' W_i+\varepsilon_i,
$$

donde $y_i$ es el ingreso por habitante ajustado por paridad de poder de compra, $R_i$ un índice de protección contra el riesgo de expropiación y $W_i$ un vector de controles. La primera etapa relaciona instituciones y mortalidad:

$$
R_i=\zeta+\beta \log M_i+\delta' W_i+\nu_i.
$$

La predicción es $\beta<0$. El efecto de interés es $\alpha$. Sin controles y con un solo instrumento, el estimador es el cociente entre el coeficiente de la forma reducida ($\log y$ sobre $\log M$) y $\beta$. Esta trivialidad algebraica es la clave de toda la controversia: **el denominador es la primera etapa**. Cualquier cosa que acerque $\beta$ a cero vuelve inestable $\hat\alpha$.

En la muestra base de 2001 la estimación por mínimos cuadrados ordinarios del coeficiente institucional rondaba 0,5 y la estimación por variables instrumentales se situaba alrededor de 0,9 o algo más, con una primera etapa en torno a $-0{,}6$. Que el coeficiente instrumental fuese mayor que el ordinario fue interpretado por los autores como consistente con error de medición en el índice institucional. También es lo que puede producir una violación de la exclusión que empuje en el mismo sentido, de modo que ese contraste por sí solo no arbitra entre lecturas.

### Medición: qué hay dentro de cada variable

El índice de protección contra la expropiación proviene de evaluaciones de riesgo para inversionistas (Political Risk Services), promediadas para años entre mediados de los ochenta y mediados de los noventa. Es, en rigor, una medida de percepción de riesgo contemporánea. Edward Glaeser, Rafael La Porta, Florencio López-de-Silanes y Andrei Shleifer observaron (Glaeser et al., 2004) que este tipo de indicadores mide resultados de política y conducta gubernamental más que restricciones constitucionales duraderas: un dictador que decide respetar la propiedad obtiene buena nota. Si es así, el regresor no es «instituciones» en el sentido que la teoría necesita.

El ingreso se mide en un año, 1995. Es razonable como resumen, pero hace invisible la trayectoria. Un país puede haber sido relativamente rico en 1913 y haber divergido después, y la historia del Cono Sur hace que esto no sea un detalle.

La mortalidad es la variable más frágil. Cabe distinguir cuatro fuentes de error. Primera, **la población de referencia**: soldados, trabajadores, eclesiásticos. Segunda, **la situación**: paz o campaña. Tercera, **el periodo**: tasas de décadas distintas, antes o después de mejoras como el uso sistemático de la quinina. Cuarta, **la asignación geográfica**: valores de un territorio atribuidos a otro. El error clásico, aleatorio e independiente, en un instrumento tiende a debilitar la primera etapa sin sesgar necesariamente el estimador en muestras grandes. Pero un error *correlacionado con lo que se sabe del país hoy* —por ejemplo, asignar mortalidades altas con más facilidad a países que el codificador percibe como institucionalmente débiles— puede fabricar primera etapa. No hay evidencia de que los autores hicieran tal cosa deliberadamente; el punto es que el procedimiento de asignación debe poder excluir esa posibilidad.

### Variantes de la crítica: Albouy, exclusión y capital humano

La **crítica de Albouy** es de medición e inferencia. Tiene tres componentes: el gran número de valores prestados, que además hace que observaciones distintas compartan un mismo valor y por tanto no sean independientes (lo que pide errores estándar agrupados); la heterogeneidad entre tasas de campaña, de cuartel y de otras poblaciones, que propone controlar; y la consiguiente debilidad de la primera etapa, que propone tratar con inferencia robusta del tipo Anderson-Rubin. Bajo varias de sus especificaciones, los conjuntos de confianza para $\alpha$ se vuelven muy anchos o no acotados.

La **respuesta de Acemoglu, Johnson y Robinson** (2012) sostiene, en lo esencial, que eliminar o neutralizar observaciones de la manera propuesta descarta información valiosa; que la clasificación de qué tasas son «de campaña» es ella misma discutible y, en algunos casos, errónea; que hay fuentes adicionales que corroboran el ordenamiento general de mortalidades; y que sus resultados son robustos cuando se limita la influencia de valores muy altos de mortalidad, que consideran poco representativos de lo que enfrentaban colonos en tiempos normales. El intercambio deja un aprendizaje incómodo: dos conjuntos de decisiones defendibles producen lecturas bastante distintas de la fuerza de la evidencia.

La **crítica de exclusión geográfica** dice que el ambiente de enfermedades persiste. Los autores replicaron que las principales causas de muerte de europeos (malaria y fiebre amarilla) afectaban mucho menos a adultos de poblaciones locales con inmunidad adquirida y que controlar por medidas actuales de salud o malaria no elimina el resultado. El contraargumento es que esos controles están medidos con error y pueden ser a su vez consecuencias de las instituciones.

La **crítica del capital humano**, de Glaeser y coautores, dice que los colonos trajeron consigo algo más que instituciones: educación, redes comerciales, conocimientos. Si la baja mortalidad atrajo europeos y esos europeos aportaron capital humano que se acumuló, la exclusión falla por el eslabón `C` del diagrama. Es la objeción teóricamente más difícil, porque opera por el mismo mecanismo de asentamiento que el artículo necesita.

### La evidencia complementaria: reversión y persistencia subnacional

Sería injusto reducir el programa a una regresión. En «Reversal of Fortune» (Acemoglu et al., 2002) los mismos autores muestran que entre territorios colonizados, los que eran relativamente más urbanizados o densos hacia 1500 tienden a ser relativamente más pobres hoy. El patrón es difícil de reconciliar con un determinismo geográfico simple, porque la geografía no se invirtió. No usa la variable de mortalidad como pieza central, de modo que sobrevive a buena parte del comentario de Albouy, aunque tiene sus propios problemas: estimaciones de población y urbanización de 1500 muy inciertas y la catástrofe demográfica americana en medio.

Otra línea baja la escala. Melissa Dell (Dell, 2010) estudia la mita minera de Potosí con una discontinuidad geográfica en el actual Perú y encuentra efectos negativos persistentes sobre consumo de los hogares y otros resultados, con evidencia sobre canales intermedios como la tenencia de la tierra y la provisión de caminos. Este tipo de diseño tiene supuestos propios y también ha recibido críticas, en particular sobre el uso de polinomios geográficos y la autocorrelación espacial. Morgan Kelly ha argumentado de manera general que muchos resultados de persistencia presentan residuos espacialmente correlacionados en un grado que puede producir significación espuria. La discusión conecta directamente con [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

### Frontera: cómo se arbitraría hoy

Un manuscrito equivalente enviado hoy encontraría un estándar distinto. Se le pediría reportar un $F$ efectivo robusto, del tipo propuesto por Montiel Olea y Pflueger (Montiel Olea y Pflueger, 2013), y acompañar la estimación puntual con conjuntos robustos a debilidad. Se le pediría un análisis de sensibilidad a violaciones de la exclusión, por ejemplo en la línea de «exogeneidad plausible» (Conley et al., 2012), que pregunta cuán grande tendría que ser el efecto directo de $Z$ sobre $Y$ para anular la conclusión. Se le pediría corregir por correlación espacial. Y, con suerte, se le pediría una tabla de procedencia con una fila por país y un multiverso de reglas de asignación.

La frontera sustantiva es otra: pasar de «¿importan las instituciones?», pregunta cuya respuesta difícilmente es no, a «¿qué institución, por qué canal, en qué plazo y bajo qué coalición política?». Esas preguntas son menos apropiadas para una regresión entre 64 países y más apropiadas para comparaciones históricas densas, diseños subnacionales y modelos dinámicos en los que las instituciones también responden a la economía, que es el terreno natural de la cliodinámica.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C117](../../assets/diagramas/clases/C117-ejemplo.svg)

Trabajemos con seis países **ficticios**. El instrumento es binario: $Z=1$ si la mortalidad histórica fue alta. $R$ es un índice de protección institucional de 0 a 10 y $L$ es el logaritmo natural del ingreso por habitante.

| País (ficticio) | $Z$ | $R$ | $L$ | Origen del valor de mortalidad |
|---|---|---|---|---|
| Austral | 0 | 8 | 9,8 | propio |
| Boreal | 0 | 7 | 9,2 | propio |
| Cordillera | 0 | 6 | 8,8 | prestado |
| Delta | 1 | 6 | 8,6 | prestado |
| Estero | 1 | 4 | 7,9 | propio |
| Fiordo | 1 | 3 | 7,5 | propio |

**Paso 1. Primera etapa.** La media de $R$ es $7{,}00$ cuando $Z=0$ y $4{,}33$ cuando $Z=1$:

$$
\hat\beta=4{,}33-7{,}00=-2{,}67.
$$

**Paso 2. Forma reducida.** La media de $L$ es $9{,}27$ cuando $Z=0$ y $8{,}00$ cuando $Z=1$:

$$
\hat\pi=8{,}00-9{,}27=-1{,}27.
$$

**Paso 3. Estimador de Wald.**

$$
\hat\alpha=\frac{\hat\pi}{\hat\beta}=\frac{-1{,}27}{-2{,}67}\approx 0{,}475.
$$

Cada punto adicional de protección institucional se asocia, bajo los supuestos, con unos 0,475 puntos logarítmicos de ingreso, es decir, un ingreso aproximadamente 61 % mayor, puesto que $e^{0{,}475}\approx 1{,}61$. Conviene hacer siempre esta traducción: un coeficiente sobre logaritmos que parece modesto puede implicar efectos enormes, y preguntarse si la magnitud es creíble forma parte del arbitraje.

**Paso 4. Una decisión de codificación.** Supón que un revisor examina Delta y concluye que su valor prestado proviene de una columna en campaña, y que con una tasa de cuartel Delta quedaría en el grupo de mortalidad baja. Cambiamos un único dígito: $Z_{\text{Delta}}=0$. Ahora el grupo $Z=0$ tiene cuatro países con media de $R$ igual a $6{,}75$ y media de $L$ igual a $9{,}10$; el grupo $Z=1$ tiene dos, con medias $3{,}50$ y $7{,}70$:

$$
\hat\beta'=-3{,}25,\qquad \hat\pi'=-1{,}40,\qquad \hat\alpha'=\frac{-1{,}40}{-3{,}25}\approx 0{,}431.
$$

En este caso la primera etapa se fortaleció. **Una corrección puede mover el resultado en cualquier dirección**; suponer que auditar equivale a debilitar es un sesgo del auditor.

**Paso 5. Otra decisión.** Supón, en cambio, que el valor prestado de Cordillera era demasiado bajo y que con la fuente adecuada Cordillera pasa a $Z=1$ (Delta queda como al principio). El grupo $Z=0$ queda con Austral y Boreal: $R=7{,}5$, $L=9{,}50$. El grupo $Z=1$ tiene cuatro: $R=4{,}75$, $L=8{,}20$. Entonces $\hat\beta''=-2{,}75$, $\hat\pi''=-1{,}30$ y $\hat\alpha''\approx 0{,}473$. Casi no cambió.

**Paso 6. El dictamen sobre estos datos.** Con seis unidades, reclasificar una sola mueve la estimación entre 0,43 y 0,48 en estos dos ensayos, y la inferencia convencional carece de sentido. La frase correcta sería: «la estimación puntual es positiva bajo las tres codificaciones examinadas; no hemos examinado el conjunto completo de reclasificaciones y la muestra no permite inferencia». Obsérvese que la columna de origen del valor guio dónde mirar. Sin tabla de procedencia, el revisor no habría sabido que Delta y Cordillera eran los casos a discutir.

## 💻 Práctica en código

El programa construye un mundo sintético de 64 países en el que hay un confusor no observado y en el que controlamos la fuerza del instrumento. Compara mínimos cuadrados ordinarios con variables instrumentales en 3.000 repeticiones para tres valores de la primera etapa, y calcula la frecuencia con que el intervalo convencional y la prueba de Anderson-Rubin cubren el valor verdadero.

```python
import random
from math import sqrt
from statistics import mean, median

def cov(a, b):
    ma, mb = mean(a), mean(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / len(a)

def ensayo(rng, pi, alfa=0.5, n=64):
    z = [rng.gauss(0, 1) for _ in range(n)]
    u = [rng.gauss(0, 1) for _ in range(n)]          # confusor
    x = [pi * a + b + rng.gauss(0, 0.6) for a, b in zip(z, u)]
    y = [alfa * a + 0.8 * b + rng.gauss(0, 0.6) for a, b in zip(x, u)]
    vz, czx = cov(z, z), cov(z, x)
    mco = cov(x, y) / cov(x, x)
    iv = cov(z, y) / czx
    e = [b - iv * a for a, b in zip(x, y)]
    ee = sqrt(cov(e, e) * vz / (n * czx ** 2))
    cubre = abs(iv - alfa) <= 2 * ee
    r = [b - alfa * a for a, b in zip(x, y)]          # Anderson-Rubin
    k = cov(z, r) / vz
    res = [b - k * a for a, b in zip(z, r)]
    t = k / sqrt(cov(res, res) / ((n - 2) * vz))
    b1 = czx / vz
    rx = [b - b1 * a for a, b in zip(z, x)]
    F = b1 ** 2 / (cov(rx, rx) / ((n - 2) * vz))
    return mco, iv, cubre, abs(t) <= 2, F

print("primera etapa   F med.   MCO    VI med.   VI p10   VI p90   cob. conv.   cob. AR")
for pi in (1.0, 0.35, 0.12):
    rng = random.Random(117)
    res = [ensayo(rng, pi) for _ in range(3000)]
    ivs = sorted(r[1] for r in res)
    print(f"{pi:10.2f} {median(r[4] for r in res):10.1f}"
          f" {mean(r[0] for r in res):6.2f} {median(ivs):8.2f}"
          f" {ivs[300]:8.2f} {ivs[2700]:8.2f}"
          f" {100*mean(r[2] for r in res):9.1f} % {100*mean(r[3] for r in res):8.1f} %")
```

El efecto verdadero es 0,50. Con instrumento fuerte (primera fila), MCO queda claramente sesgado hacia arriba por el confusor, la estimación instrumental se concentra cerca de 0,50 y ambas formas de inferencia tienen coberturas razonables. En la segunda fila el $F$ mediano cae a la zona de la regla de 10 y el rango entre los percentiles 10 y 90 se ensancha mucho. En la tercera, con $F$ mediano muy bajo, la mediana del estimador instrumental se desplaza hacia el valor de MCO —es decir, hacia el sesgo que se quería eliminar— y las colas se disparan. La cobertura de Anderson-Rubin se mantiene cercana al nivel nominal en las tres filas, porque la prueba nunca divide por la primera etapa.

Dos ejercicios de extensión. Primero, haz que grupos de cuatro países compartan el mismo valor de $z$ (valores prestados) y observa que la información efectiva se parece a la de 16 países, no a la de 64. Segundo, agrega a la ecuación de $y$ un término `0.2 * z` que viole la exclusión: verás que un instrumento fuerte produce entonces una respuesta precisa y equivocada, y que Anderson-Rubin no ofrece ninguna protección contra ese problema.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con solidez** que hay una asociación fuerte entre medidas de calidad institucional e ingreso por habitante entre países, y que la experiencia colonial estuvo lejos de ser homogénea. También sostiene, por una acumulación de trabajos con diseños distintos, que arreglos coercitivos coloniales específicos han dejado huellas detectables a escala subnacional en varios lugares.

**Sostiene de manera moderada** la proposición de que parte de la relación entre instituciones e ingreso es causal en la dirección instituciones-ingreso. Los argumentos proceden de fuentes diversas: casos de divergencia institucional en territorios geográficamente parecidos, reformas, discontinuidades. La estimación entre países de 2001 es una pieza de esa evidencia y no su fundamento único.

**Está en disputa** la fuerza de la primera etapa con la variable de mortalidad, y por tanto la precisión y aun la informatividad de la estimación instrumental. Albouy muestra que decisiones plausibles de codificación e inferencia pueden debilitarla mucho; los autores muestran que otras decisiones plausibles la sostienen. Un lector neutral no debería citar el coeficiente cercano a 0,9 como «el efecto de las instituciones».

**Está en disputa también** la restricción de exclusión. Capital humano de los colonos, persistencia del ambiente de enfermedades, integración comercial y cercanía cultural o política a potencias posteriores son canales rivales que ninguna prueba disponible cierra por completo.

**No sostiene** que el colonialismo de asentamiento fuese benigno. El ingreso medio actual de una sociedad construida sobre el desplazamiento o la muerte de su población originaria no mide el bienestar de esa población ni el de sus descendientes, y el diseño no contiene ninguna variable que permita hablar de ello. Tampoco sostiene que el destino de un país quedara fijado en el siglo XIX, ni autoriza recetas de trasplante institucional: el artículo estima, en el mejor de los casos, el efecto de una variación histórica de larga duración, no el de adoptar mañana una ley.

El dictamen razonable hoy: contribución de primera importancia en la formulación del problema, evidencia instrumental frágil, programa general parcialmente corroborado por diseños independientes. Las tres cláusulas tienen que aparecer juntas.

## 🌎 Desde Chile y América Latina

América Latina es a la vez central e incómoda para este argumento. Central, porque la región ofrece los ejemplos canónicos de instituciones extractivas: encomienda, mita, repartimiento, esclavitud de plantación. Incómoda, porque su variación interna no se deja ordenar fácilmente por la mortalidad de europeos. Buena parte de la minería de plata y de la extracción de trabajo indígena se organizó en tierras altas relativamente salubres para los europeos, donde lo decisivo parece haber sido la existencia de poblaciones densas y previamente tributarias y de recursos valiosos. Ese es el énfasis de Engerman y Sokoloff, y de la propia «reversión de la fortuna», más que el del instrumento de 2001.

Chile es un caso de prueba interesante para cualquier estudiante del programa. Chile central tenía un clima benigno para europeos y, sin embargo, desarrolló un orden rural de hacienda e inquilinaje marcadamente jerárquico, mientras que la frontera sur fue durante siglos un espacio de guerra, parlamento y comercio con el pueblo mapuche, incorporado por la fuerza al Estado chileno recién en la segunda mitad del siglo XIX. Asignarle al país *un* valor de mortalidad y *un* tipo institucional borra la variación que un historiador consideraría central. Los trabajos de Mario Góngora sobre encomenderos y estancieros y la historiografía sobre la Araucanía, por ejemplo la de José Bengoa, muestran por qué la unidad «país actual» puede ser la equivocada.

Para quien quiera trabajar empíricamente desde la región, la recomendación es bajar de escala y documentar la procedencia. Registros parroquiales, hospitalarios y militares, matrículas de tributarios, visitas y catastros permiten construir variables subnacionales con fuente identificable. Las series recopiladas en *Chile 1810-2010: la República en cifras*, (Díaz et al., 2016), sirven para observar fechas intermedias, que es exactamente lo que falta en la mayoría de los argumentos de persistencia. Una correlación entre 1780 y hoy debe poder decir qué se veía en 1875 y en 1930.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en grupos de tres): la tabla de procedencia.** Cada grupo recibe la tarea de construir un instrumento ficticio: «distancia histórica a un puerto habilitado» para doce provincias imaginarias. Antes de inventar ningún número, escriban el protocolo: qué cuenta como puerto habilitado, en qué año se mide, qué se hace cuando el puerto cambió de estatus, qué se hace con una provincia sin dato. Luego rellenen una tabla con valor, fuente hipotética, periodo, transformación y marca de propio o prestado. Intercambien el protocolo (sin la tabla) con otro grupo, que debe codificar las mismas doce provincias a partir de la misma descripción. Calculen la tasa de desacuerdo y escriban media página: qué regla faltaba y cuánto habría cambiado una primera etapa.

**Ejercicio 1 (básico).** Un coeficiente de forma reducida es $-0{,}54$ y el de primera etapa es $-0{,}60$. Calcula el estimador instrumental. Luego recalcúlalo si la primera etapa fuese $-0{,}20$ con la misma forma reducida. ¿Qué muestra la comparación?

<details>
<summary>Solución</summary>

En el primer caso $\hat\alpha=0{,}90$; en el segundo, $\hat\alpha=2{,}70$. El mismo patrón entre instrumento y resultado produce un efecto tres veces mayor cuando el denominador se divide por tres. Una primera etapa débil no hace que el estimador se acerque a cero; puede hacerlo crecer de manera inverosímil.

</details>

**Ejercicio 2 (básico-intermedio).** Clasifica cada objeción como problema de relevancia, de independencia o de exclusión: (a) la mortalidad histórica apenas predice el índice institucional una vez agrupados los valores prestados; (b) la malaria sigue reduciendo la productividad actual; (c) los lugares de alta mortalidad estaban también más lejos de Europa y la distancia afecta por separado instituciones e ingreso.

<details>
<summary>Solución</summary>

(a) Relevancia: la relación entre $Z$ y $X$ es débil o su precisión estaba sobreestimada. (b) Exclusión: hay un camino de $Z$ (o de su causa persistente) a $Y$ que no pasa por $X$. (c) Independencia: existe una causa común de $Z$ y de $Y$; se podría intentar controlar por distancia, y entonces el supuesto pasa a ser de independencia condicional.

</details>

**Ejercicio 3 (intermedio).** En una muestra de 60 países, 30 tienen valor de mortalidad propio y los otros 30 comparten valores en 6 grupos de 5 países, prestados de territorios que no están en la muestra. ¿Cuántos valores distintos del instrumento hay como máximo? ¿Qué le ocurre a un error estándar que trata los 60 como independientes?

<details>
<summary>Solución</summary>

Hay como máximo $30+6=36$ valores distintos. Como los residuos de los países que comparten valor pueden estar correlacionados y el instrumento es idéntico dentro del grupo, el error estándar que supone 60 observaciones independientes tiende a ser demasiado pequeño. Corresponde agrupar por origen del valor. El número efectivo de observaciones depende de la correlación intragrupo, pero para la variación del instrumento se parece más a 36 que a 60.

</details>

**Ejercicio 4 (intermedio-avanzado).** Supón que el efecto verdadero de $X$ sobre $Y$ es cero, que la primera etapa es $\beta=-0{,}6$ y que $Z$ tiene un efecto directo sobre $Y$ de $\theta=-0{,}3$ por capital humano. ¿Qué estimará el método instrumental en muestras grandes?

<details>
<summary>Solución</summary>

La forma reducida es $\alpha\beta+\theta=0-0{,}3=-0{,}3$, de modo que el estimador converge a $-0{,}3/-0{,}6=0{,}5$. En general converge a $\alpha+\theta/\beta$. Se obtendría un «efecto institucional» sustancial donde no existe ninguno. La expresión muestra además que una misma violación $\theta$ produce más sesgo cuanto más débil es la primera etapa.

</details>

**Ejercicio 5 (avanzado).** Escribe, en no más de 200 palabras, los tres requerimientos que harías como árbitro a un manuscrito que usa «número de misiones religiosas en 1750» como instrumento del nivel educativo municipal actual en un país latinoamericano.

<details>
<summary>Solución</summary>

Respuesta modelo. Primero, procedencia y selección: documentar qué catálogo de misiones se usó, qué misiones desaparecieron del registro y cómo se asignaron a municipios actuales; las misiones no se ubicaron al azar, sino según población indígena, rutas y recursos. Segundo, exclusión: las misiones pudieron afectar salud, propiedad de la tierra, lengua, redes comerciales y despoblamiento; pedir resultados en variables placebo y un análisis de sensibilidad al efecto directo. Tercero, inferencia: reportar $F$ efectivo, conjuntos robustos a debilidad y errores que admitan correlación espacial, además de evidencia educativa en fechas intermedias (por ejemplo, censos de fines del siglo XIX) que permita observar la persistencia en lugar de suponerla.

</details>

## ⚠️ Errores frecuentes

**Creer que un instrumento ingenioso es un instrumento válido.** La originalidad de la fuente de variación no dice nada sobre la exclusión. Cuanto más profundo en la historia está el instrumento, más caminos ha tenido tiempo de abrir hacia el presente.

**Leer el coeficiente instrumental mayor que el ordinario como confirmación.** Es compatible con error de medición en el regresor, con efectos heterogéneos, con debilidad y con violación de la exclusión.

**Reducir la controversia a «los datos estaban mal».** El problema es que varias codificaciones son defendibles. Por eso la salida es un multiverso documentado y no la sustitución de una matriz definitiva por otra.

**Contar países como observaciones independientes.** Valores prestados, fronteras coloniales compartidas y difusión regional reducen la información efectiva. El tamaño nominal de la muestra es el dato menos informativo del artículo.

**Confundir robustez a controles con robustez a confusores.** Que el coeficiente sobreviva a agregar latitud o una medida de malaria no implica que sobreviva a la variable que nadie midió, ni a los controles medidos con ruido.

**Personalizar el intercambio.** Que un resultado premiado tenga una pieza frágil no desacredita a sus autores, y que un comentario encuentre fragilidad no lo convierte en la última palabra. El dictamen evalúa afirmaciones.

## ✅ Autoevaluación y rúbrica

Responde sin consultar la clase:

1. ¿Por qué el estimador instrumental se vuelve inestable cuando la primera etapa se acerca a cero?
2. ¿Qué parte de la crítica de Albouy es de medición y qué parte es de inferencia?
3. ¿Por qué la objeción del capital humano es especialmente difícil de contestar con este instrumento?
4. ¿Qué evidencia del programa de Acemoglu, Johnson y Robinson no depende centralmente de la variable de mortalidad, y qué problemas propios tiene?
5. ¿Qué información debe contener una fila de una tabla de procedencia para que un tercero pueda reconstruir el valor?
6. ¿Qué afirmación sobre Chile quedaría mal respaldada por una regresión en que Chile es una sola observación?

Rúbrica para el dictamen escrito (dos páginas, sobre el artículo de 2001 con el intercambio de 2012):

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Formulación de supuestos | 20 % | Menciona «causalidad» en general | Enuncia relevancia, independencia y exclusión | Asocia cada supuesto a un hecho histórico que podría violarlo |
| Auditoría de la variable | 25 % | Da por buena la matriz | Identifica valores prestados y poblaciones distintas | Propone reglas alternativas fijadas antes de estimar |
| Inferencia | 20 % | Cita valores $p$ | Discute debilidad y agrupamiento | Explica qué añade y qué no añade Anderson-Rubin |
| Trato de ambas partes | 20 % | Caricaturiza a una | Resume ambas con justicia | Formula cada posición de modo que sus autores la suscribirían |
| Conclusión calibrada | 15 % | Veredicto binario | Gradúa la confianza | Indica qué evidencia nueva cambiaría el dictamen |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un instrumento es algo externo que mueve la causa que te interesa y sirve para medir su efecto.
> - Debe afectar el resultado solo a través de esa causa: eso es la restricción de exclusión.
> - Si mueve poco la causa, es débil y la estimación se vuelve poco confiable.
> - En esta controversia se discute cómo se armaron los datos, con varias codificaciones defendibles.
> - Encontrar una pieza frágil no desacredita a los autores ni cierra el debate.
>
> **Si te quedas con una sola idea:** un instrumento ingenioso no es lo mismo que un instrumento válido.
>
> 💡 **Tip:** Dibuja tres cajas (instrumento, instituciones, ingreso) y pregúntate qué otras flechas podrían existir.
>
> 💡 **Tip:** Si las fórmulas te frenan, sigue primero la historia de la controversia.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Acemoglu, D., Johnson, S., Robinson, J. A. (2001). *The colonial origins of comparative development: An empirical investigation*. American Economic Review. — El artículo auditado. Leer primero la sección de datos de mortalidad y luego la tabla principal, preguntando de dónde sale cada valor del instrumento.
- Albouy, D. Y. (2012). *The colonial origins of comparative development: An empirical investigation: Comment*. American Economic Review. — Crítica de codificación e inferencia. Empezar por el tratamiento de los valores prestados.
- Acemoglu, D., Johnson, S., Robinson, J. A. (2012). *The colonial origins of comparative development: An empirical investigation: Reply*. American Economic Review. — La respuesta. Leer junto al comentario, anotando en qué decisiones concretas discrepan.
- Acemoglu, D., Johnson, S., Robinson, J. A. (2002). *Reversal of fortune: Geography and institutions in the making of the modern world income distribution*. Quarterly Journal of Economics. — Evidencia complementaria del mismo programa. Leer preguntando cuán fiables son urbanización y densidad hacia 1500.
- Glaeser, E., La Porta, R., López-de-Silanes, F., et al. (2004). *Do institutions cause growth?*. Journal of Economic Growth. — Crítica de las medidas institucionales y argumento del capital humano. Leer primero la discusión sobre qué miden los índices.
- Curtin, P. D. (1989). *Death by Migration: Europe's Encounter with the Tropical World in the Nineteenth Century*. Cambridge University Press. — Fuente histórica central de la mortalidad militar. Leer preguntando qué población y qué situación operativa describe cada tasa.
- Dell, M. (2010). *The persistent effects of Peru's mining mita*. Econometrica. — Diseño subnacional andino sobre persistencia. Leer primero el contexto histórico y después los canales.
- Staiger, D., Stock, J. H. (1997). *Instrumental variables regression with weak instruments*. Econometrica. — Referencia básica sobre instrumentos débiles. Leer la motivación con la simulación de esta clase al lado.
- Montiel Olea, J. L., Pflueger, C. (2013). *A robust test for weak instruments*. Journal of Business & Economic Statistics. — El F efectivo que hoy pediría un árbitro. Leer qué cambia con errores agrupados o heterocedásticos.
- Conley, T. G., Hansen, C. B., Rossi, P. E. (2012). *Plausibly exogenous*. Review of Economics and Statistics. — Sensibilidad a violaciones de la exclusión. Leer preguntando qué efecto directo anularía el resultado colonial.
- Engerman, S. L., Sokoloff, K. L. (2012). *Economic Development in the Americas since 1500: Endowments and Institutions*. Cambridge University Press. — El argumento de dotaciones, central para América Latina. Empezar por los capítulos sobre desigualdad e instituciones.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras. Historical statistics*. Ediciones UC. — Series para observar fechas intermedias en el caso chileno. Consultar con una variable y dos fechas de control en mente.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C116 · Dioses moralizantes: publicación, retractación y debate](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) | [Bloque B16](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C118 · El gran nivelador: ¿solo la catástrofe reduce la desigualdad? →](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) |

🧪 **Práctica del bloque B16:** [Laboratorio](../../labs/B16.md) · [Notebook](../../notebooks/B16.md) · [Evaluación](../../evaluacion/B16.md)
