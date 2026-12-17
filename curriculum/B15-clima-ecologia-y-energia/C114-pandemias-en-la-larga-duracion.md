<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C113 · Sequías, cosechas y conflicto: qué muestra la evidencia](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C115 · Desastres, terremotos y capacidad estatal en Chile →](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
<!-- /nav -->

# C114 · Pandemias en la larga duración

> **Bloque:** [B15 · Clima, ecología y energía](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — que algunas pandemias causaron mortalidades enormes está sólidamente establecido; sus magnitudes regionales y sus consecuencias económicas y políticas de largo plazo tienen apoyo muy desigual según el episodio.

![Tras una epidemia faltan trabajadores: si pueden irse suben los salarios y si no pueden se endurece la coacción](../../assets/diagramas/clases/C114.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo evaluar la afirmación de que una epidemia cambió la historia. Para eso hay que estimar cuánta gente murió, entender cómo se mueve un contagio por sí solo y separar lo que produjo la enfermedad de lo que produjeron las decisiones humanas.
>
> **Piénsalo así.** Piensa en un curso que termina el año con muchos menos alumnos que en marzo. Antes de explicarlo tienes que saber cuántos se cambiaron de colegio, cuántos dejaron de matricularse y cómo era un año normal. La lista más corta, por sí sola, no dice qué pasó.
>
> **Al terminar vas a poder** revisar una afirmación sobre los efectos de una pandemia, distinguiendo sus distintas tasas y preguntando qué dependió de las instituciones.
<!-- /intro -->

## 🏛️ Caso de apertura

¿Cuánta gente murió en Chile por la pandemia de influenza de 1918? La pregunta parece de consulta y es de investigación. Los certificados de defunción atribuían causas con criterios inestables, muchas personas morían sin atención médica, la influenza se confundía con neumonías y bronquitis y, en esos mismos años, circulaban otras enfermedades graves, entre ellas el tifus exantemático. Contar muertes «por influenza» según el registro subestimaría de manera desconocida.

La salida metodológica es contar de otro modo, y es la que ordena toda la clase: comparar las muertes observadas con las que cabría esperar en ausencia de la pandemia. Gerardo Chowell y coautores hicieron ese ejercicio con estadísticas vitales chilenas, complementadas con certificados individuales de defunción de Concepción y con prensa de la época. Encontraron que la pandemia se desplegó en varias oleadas entre 1918 y 1921, con un máximo de exceso de muertes hacia mediados de 1919, es decir, más tarde que en buena parte de Europa y de Estados Unidos; estimaron un exceso de mortalidad nacional cercano al 0,9 % de la población, con diferencias muy grandes entre provincias, del orden de diez veces (Chowell et al., 2014).

Cada uno de esos resultados plantea preguntas históricas. ¿Por qué el máximo llegó tarde? ¿Qué explica una variación provincial de ese tamaño: densidad, clima, pobreza, conectividad por ferrocarril y cabotaje, calidad del registro? ¿Cuánto del exceso atribuido a la influenza corresponde a otras crisis simultáneas, incluida la que vivía la economía salitrera tras el fin de la Primera Guerra Mundial?

El caso entra en el conductor del bloque por dos puertas. La primera es comparativa: tenemos herramientas para medir un shock de sequía ([C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md)) y ahora necesitamos las de un shock de mortalidad, con su propia línea base, sus propios faltantes y sus propias sequías-sin-crisis, que aquí son las provincias que sufrieron poco. La segunda es la interacción: hambre, migración y hacinamiento asociados a malos años agrícolas o a cierres de faenas pueden agravar una epidemia, de modo que clima, economía y enfermedad rara vez llegan por separado.

## 🎯 Propósito

Para saber cuántos chilenos mató la influenza, Chowell y sus coautores tuvieron que imaginar primero cuántos habrían muerto sin ella. Ese rodeo es la primera lección de la clase: en una epidemia, la cifra que parece un dato es casi siempre una comparación, y quien elige la línea base elige parte del resultado.

La segunda lección viene después de contar. Una sequía se lleva la cosecha y deja a la gente; una pandemia se lleva a la gente y deja la tierra, las casas y las deudas. De golpe hay menos brazos para los mismos campos, y es fácil deducir que los sobrevivientes ganarán poder. A veces ocurrió. Otras veces quienes mandaban respondieron reteniéndolos por la fuerza o cobrándoles la parte de los muertos. La misma mortalidad puede terminar en mejores salarios o en más coacción.

Por eso vas a trabajar en tres frentes: estimar un exceso de mortalidad con su rango, correr un modelo de contagio lo bastante simple como para saber qué curvas salen solas sin necesidad de ninguna causa adicional, y separar lo que se sigue de la demografía de lo que decidieron personas con poder. Lo probarás contra la peste de Justiniano, la Peste Negra, las epidemias americanas y la influenza de 1918 en Chile. Es material duro, hecho de muertes reales, y conviene tratarlo con esa conciencia.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular** exceso de mortalidad con una línea base declarada y mostrar su sensibilidad a esa elección.
2. **Implementar** un modelo SIR discreto e interpretar el número reproductivo básico y el tamaño final.
3. **Distinguir** letalidad, tasa de ataque y mortalidad poblacional.
4. **Derivar** predicciones maltusianas sobre salarios tras una pandemia y contrastarlas con respuestas institucionales.
5. **Evaluar** la evidencia sobre el impacto de la peste de Justiniano y sobre la heterogeneidad de la Peste Negra.
6. **Criticar** explicaciones de la catástrofe demográfica americana que reducen la causalidad a la biología.
7. **Construir** una estimación de exceso de mortalidad para un episodio chileno con fuentes parciales.

**Prerrequisitos:** salud, epidemias y shocks ([C028](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md)), ecuaciones diferenciales y Euler ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)) y trampas maltusianas ([C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md)). Conecta con la discusión sobre desigualdad y catástrofes de [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md).

## 🧩 Conceptos clave

**Exceso de mortalidad.** Es la diferencia entre las personas que murieron durante una crisis y las que habrían muerto en esos mismos meses si la crisis no hubiera ocurrido. Se evita así depender de qué causa anotó cada registro: se construye una línea base con los años de referencia, la tendencia y las estaciones del año, y se resta de lo observado. Toda la dificultad está en esa línea base. Comparar las muertes de 1919 con las de 1918, que ya fue un año afectado por la pandemia, produce una línea contaminada y un exceso que se ve más pequeño de lo que fue.

**Letalidad, tasa de ataque y mortalidad poblacional.** Son tres cocientes distintos que suelen confundirse. La letalidad responde a cuántos de los que se enfermaron murieron: muertes sobre infectados. La tasa de ataque, a cuántos de los habitantes se infectaron: infectados sobre población. Y la mortalidad poblacional, a cuántos de los habitantes murieron, que es el producto de las dos anteriores: muertes sobre población. Si alguien dice que una enfermedad «mató al 30 %» sin aclarar de los enfermos o de los habitantes, la magnitud puede variar varias veces.

**Número reproductivo básico.** Es el número de personas que, en promedio, contagia un enfermo cuando nadie a su alrededor ha tenido la enfermedad antes. Se escribe $R_0$. Si es mayor que 1, la epidemia crece; si es menor, se apaga sola. En el modelo SIR simple vale $R_0=\beta/\gamma$, el cociente entre la tasa de transmisión y la de recuperación. No es una constante del microbio: depende de los contactos, de la vivienda, de los viajes y de la conducta, así que la misma enfermedad tiene un $R_0$ distinto en un campamento minero y en estancias dispersas.

**Epidemia en suelo virgen.** Se dice así cuando un patógeno llega a una población en que prácticamente nadie, de ninguna edad, lo había enfrentado antes y, por lo tanto, nadie tiene defensas adquiridas. Se infiere de que no hay noticia de circulación anterior. Es una condición inmunológica, y no una explicación completa: una mortalidad catastrófica en gente sometida a trabajo forzado y desplazamiento no queda explicada por la falta de inmunidad, aunque esta exista.

**Sesgo de reporte en crisis.** Es la alteración, causada por la propia crisis, de la probabilidad de que una muerte quede anotada. Cuando muere el párroco, huyen los funcionarios o se entierra de prisa en fosas comunes, faltan los registros justo donde más se necesitan. No es lo mismo que un descuido administrativo constante en el tiempo: ese subestima el nivel de mortalidad, pero no distorsiona del mismo modo la comparación entre años, y la comparación es lo que importa.

**Efecto de desplazamiento o cosecha.** Es la baja de la mortalidad después de un pico, porque parte de quienes murieron habría fallecido poco después de todos modos: personas muy ancianas o muy enfermas. Se reconoce por un periodo con muertes por debajo de la línea base tras el exceso. Si el evento mata sobre todo a adultos jóvenes y sanos, el desplazamiento de corto plazo será pequeño, y por eso la forma del rebote dice algo sobre a quién mató la crisis.

## 📖 Desarrollo

### Origen intelectual: la enfermedad como actor histórico

Que las epidemias cambian la historia lo sabían ya los cronistas. Su incorporación como factor explicativo general de la historia mundial debe mucho a William McNeill, quien propuso leer la expansión y contracción de civilizaciones a la luz de dos parasitismos: el de los microorganismos sobre los cuerpos y el de gobernantes y guerreros sobre los productores (McNeill, 1976). El libro abrió un programa fértil y estableció también un riesgo, el de la explicación epidemiológica que crece hasta ocupar el lugar de todas las demás.

En las últimas décadas el campo se ha transformado por dos lados. La paleogenética, que lee el ADN antiguo, ha permitido identificar patógenos en restos humanos, confirmando por ejemplo la presencia de *Yersinia pestis* en enterramientos asociados a la primera y la segunda pandemias de peste. Y la historia económica y la demografía han construido series que permiten poner a prueba afirmaciones antes sostenidas con testimonios. El resultado combinado ha reforzado algunas narrativas y debilitado seriamente otras.

### La dinámica mínima: qué se sigue del contagio por sí solo

Antes de buscar causas sociales de la forma de una epidemia conviene saber qué forma tendría sin ellas. El modelo compartimental de William Kermack y Anderson McKendrick divide la población en susceptibles $S$, infectados $I$ y removidos $R$ (Kermack y McKendrick, 1927). En su versión elemental, con fracciones de la población (los puntos sobre las letras indican cuánto cambia cada grupo en un instante),

$$
\dot S=-\beta SI,\qquad \dot I=\beta SI-\gamma I,\qquad \dot R=\gamma I.
$$

De aquí se siguen tres resultados con valor histórico, y los tres sorprenden a quien cree que una epidemia solo termina por una causa externa. Primero, la epidemia crece mientras $\beta S/\gamma>1$ y empieza a declinar cuando los susceptibles caen por debajo de $1/R_0$, **sin que nadie haya hecho nada**. Un cronista que atribuya el fin del brote a la procesión del domingo puede estar fechando bien y explicando mal. Segundo, la epidemia termina antes de infectar a todos: el tamaño final $z$ satisface

$$
z=1-e^{-R_0 z},
$$

de modo que con $R_0=2$ se infecta alrededor del 80 % y queda un 20 % que nunca enfermó, sin necesidad de virtud ni de inmunidad especial. Tercero, la heterogeneidad en contactos tiende a reducir el tamaño final respecto de una población homogénea con el mismo $R_0$ inicial, porque los más conectados se infectan primero y salen de circulación.

El modelo es deliberadamente pobre. No tiene reservorios animales ni vectores, que son esenciales para la peste; no tiene edad, ni espacio, ni conducta. Su función aquí es de modelo nulo, es decir, de punto de partida con el que comparar para saber qué hay que explicar de más, en el sentido de [C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md).

### Tres casos en tensión

El primero es la **peste de Justiniano**, desde 541 y con recurrencias durante unos dos siglos. La historiografía le ha atribuido mortalidades de decenas de millones y un papel central en la transformación del mundo tardoantiguo. Lee Mordechai y coautores pusieron esa imagen frente a un conjunto amplio de series independientes (inscripciones, papiros, monedas, legislación, polen, enterramientos) y argumentaron que no muestran la ruptura que una catástrofe demográfica de esa escala haría esperar (Mordechai et al., 2019). La tesis ha recibido réplicas de especialistas que defienden un impacto mayor y critican la sensibilidad de esas series. El estado honesto es de disputa abierta.

El segundo es la **Peste Negra** de 1347-1352, donde la evidencia de una mortalidad enorme en buena parte de Europa occidental y del Mediterráneo es muy sólida, con estimaciones habituales de entre un tercio y la mitad de la población. Aun aquí hay heterogeneidad. Adam Izdebski y coautores examinaron cambios en polen fósil, como indicador de actividad agrícola, en sitios de numerosos lugares de Europa y encontraron retrocesos fuertes en algunas regiones y continuidad o expansión del cultivo en otras, lo que cuestiona extender una tasa de mortalidad uniforme a todo el continente (Izdebski et al., 2022).

El tercero son las **epidemias americanas** posteriores a 1492: viruela, sarampión, tifus y otras, en oleadas sucesivas sobre poblaciones sin exposición previa a varias de ellas. Noble David Cook reconstruyó la magnitud y la secuencia de esas epidemias y defendió que la enfermedad fue la causa principal del colapso demográfico (Cook, 1998). Massimo Livi-Bacci ha argumentado que la enfermedad es indispensable e insuficiente: la recuperación demográfica que cabría esperar tras una epidemia fue impedida por guerra, trabajo forzado, despojo, desplazamiento y desorganización de las uniones y de la producción, con pesos distintos en el Caribe, México y los Andes (Livi-Bacci, 2006). La diferencia entre ambas formulaciones es, en términos del modelo maltusiano de [C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md), la diferencia entre un shock a $N$ y un shock persistente a las condiciones de reproducción.

### Del cuerpo a las consecuencias: salarios, poder y divergencia

¿Qué debería ocurrir después de una mortalidad grande? La predicción maltusiana elemental es nítida: menos trabajadores sobre la misma tierra elevan el producto marginal del trabajo, de modo que suben los salarios y caen las rentas, hasta que la población se recupere. La síntesis de Remi Jedwab, Noel Johnson y Mark Koyama sobre la Peste Negra muestra que la historia es más complicada: efectos negativos en el corto plazo, aumentos de ingreso por persona en varias regiones después, y trayectorias de largo plazo que dependieron de instituciones, geografía y capacidad de coordinación de propietarios y trabajadores (Jedwab, Johnson y Koyama, 2022).

El contraste clásico es entre regiones donde la escasez de brazos coincidió con la erosión de la servidumbre y regiones donde los señores respondieron endureciendo las obligaciones. El mismo cambio en la razón entre tierra y trabajadores hace más valioso coaccionar a un trabajador y, a la vez, le da más poder para negociar; cuál efecto domina depende de si puede irse.

```mermaid
flowchart TD
    A[Introducción del patógeno] --> B[Transmisión: contactos, rutas, vectores]
    Q[Hambre, hacinamiento, desplazamiento] --> B
    B --> C[Mortalidad]
    C --> D[Cae la razon trabajadores sobre tierra]
    D --> E[Sube el valor del trabajo]
    E --> F{"¿Puede el trabajador irse o negociar?"}
    F -->|Sí| G[Suben salarios, se debilita la coacción]
    F -->|No| H[Se endurecen obligaciones]
    C --> I[Cae la base fiscal y militar]
    I --> J{Respuesta del gobierno}
    J -->|Negocia o reforma| K[Cambio institucional]
    J -->|Extrae mas de menos personas| L[Sobrecarga y conflicto]
    G --> M[Recuperacion demográfica posterior puede revertir las ganancias]
```

Walter Scheidel incorporó las pandemias letales a una tesis más general, según la cual las grandes reducciones de desigualdad material en la historia han estado asociadas sobre todo a shocks violentos: guerras de movilización masiva, revoluciones, colapsos estatales y pandemias (Scheidel, 2017). La tesis se audita en [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md). Y Nico Voigtländer y Hans-Joachim Voth propusieron una versión de crecimiento: en Europa, el alza de ingresos tras la Peste Negra habría sostenido urbanización, y ciudades insalubres, guerra y comercio mantuvieron después una mortalidad alta que ayudó a preservar ingresos elevados, frenando el retorno maltusiano (Voigtländer y Voth, 2013).

### Medición: contar muertos que no fueron contados

Las fuentes para mortalidad epidémica antes de la estadística moderna son listas de entierros, registros parroquiales, padrones antes y después, documentos fiscales, testamentos y testimonios. Cada una falla a su manera. Los entierros pierden a quienes fueron enterrados fuera del circuito parroquial, que en una crisis pueden ser muchos. Los padrones antes y después confunden muerte con huida. Los tributos registran contribuyentes, y una caída puede reflejar evasión, fuga o renegociación. Los testamentos aumentan con la muerte y también con el miedo. Los testimonios usan cifras con función retórica.

Guido Alfani y Tommy Murphy, en un panorama de la investigación sobre epidemias preindustriales, insisten en que la mortalidad, su distribución social y territorial y sus consecuencias deben estudiarse por separado, porque epidemias de severidad parecida tuvieron efectos muy distintos (Alfani y Murphy, 2017). De ahí se derivan tres reglas. Reportar rangos construidos a partir de fuentes con sesgos de signo opuesto cuando sea posible. Separar siempre la pregunta por la caída de población local de la pregunta por la mortalidad. Y tratar la selección de sitios documentados como parte del estimador: las tasas de mortalidad conocidas para una pandemia antigua suelen provenir de lugares que dejaron registro, a menudo urbanos, y extrapolarlas al campo es un supuesto.

Para periodos con estadísticas vitales, el método de exceso de mortalidad resuelve buena parte del problema de la causa de muerte y traslada la discusión a la línea base. La práctica recomendable es informar el resultado bajo dos o tres líneas base defendibles.

### Frontera: interacción de shocks y lecciones que no se trasladan

Tres direcciones de trabajo interesan al programa. La primera es la **interacción entre shocks**. Una epidemia después de tres años de sequía encuentra cuerpos desnutridos, gente en movimiento y fiscos exhaustos. Estimar esa interacción exige casos con sequía sin epidemia, epidemia sin sequía y ambas, lo que en historia obliga a la comparación regional cuidadosa.

La segunda es la **relación con ciclos seculares**. En los modelos de Turchin y Nefedov, las epidemias son más probables y más graves en fases de alta presión demográfica y urbanización, y a la vez alteran la fase. Contrastar eso requiere clasificar la fase con información anterior al brote.

La tercera es el **uso de la analogía**. La pandemia de covid-19 produjo una oleada de comparaciones con 1348 y con 1918. Son útiles para formular preguntas sobre medición, adaptación y desigualdad del impacto. Son malas guías para pronosticar salarios o revoluciones, porque difieren en letalidad, en el perfil de edad de las víctimas y en la capacidad estatal y médica. Una pandemia que mata sobre todo a personas fuera de la edad de trabajar no produce la escasez de brazos sobre la que descansa el argumento maltusiano.

## 🧮 Ejemplo trabajado

![Defunciones ficticias de un puerto entre 1914 y 1920: el exceso va de 720 a 860 muertes según la línea base](../../assets/diagramas/clases/C114-ejemplo.svg)

Estimemos el exceso de mortalidad de una epidemia en una ciudad portuaria **ficticia** de 40.000 habitantes. Todas las cifras son didácticas.

**Paso 1. Los datos.**

| Año (ficticio) | 1914 | 1915 | 1916 | 1917 | 1918 | 1919 | 1920 |
|---|---|---|---|---|---|---|---|
| Defunciones registradas | 1.160 | 1.140 | 1.120 | 1.100 | 1.080 | 1.720 | 1.240 |
| De ellas, causa «influenza» | 30 | 28 | 35 | 32 | 40 | 310 | 90 |

**Paso 2. El conteo por causa.** Sumando las muertes atribuidas a influenza en 1919 y 1920 se obtienen 400. Si se descuenta la media de 1914-1917, unas 31 al año, el «exceso por causa» es de alrededor de 338.

**Paso 3. Línea base A: media simple.** El promedio de defunciones totales de 1914 a 1918 es $5.600/5=1.120$. El exceso en 1919 es 600 y en 1920, 120: **720 en total**, más del doble de lo que sugería el conteo por causa.

**Paso 4. Línea base B: tendencia.** Las defunciones venían cayendo 20 por año. Prolongando esa tendencia, lo esperado es 1.060 en 1919 y 1.040 en 1920. El exceso es $660+200=860$.

**Paso 5. Expresar como tasa.** Sobre 40.000 habitantes, el exceso va de 1,80 % con la línea A a 2,15 % con la B. La elección de línea base mueve el resultado en alrededor de un 19 %, y ambas son defendibles.

**Paso 6. Sesgo de reporte.** Un informe municipal indica que el registro civil estuvo cerrado tres semanas en julio de 1919. Si en esas semanas habrían debido anotarse unas 150 defunciones y se inscribió posteriormente solo la mitad, faltan 75. El exceso corregido va de 795 a 935, es decir, de 1,99 % a 2,34 %.

**Paso 7. Separar mortalidad y población.** El censo ficticio de 1920 encuentra 37.500 habitantes, 2.500 menos. Atribuir toda la caída a la epidemia daría 6,25 %. Pero el exceso de muertes explica alrededor de 800 o 900 personas; el resto puede ser emigración por el cierre de oficinas salitreras que se abastecían por el puerto, menor natalidad o error censal. Confundir caída de población con mortalidad habría triplicado la estimación.

**Paso 8. Redactar.** «Estimamos entre 800 y 940 muertes en exceso en 1919-1920, alrededor de 2,0 % a 2,3 % de la población, según la línea base y tras corregir un cierre documentado del registro. El conteo de muertes atribuidas a influenza captura menos de la mitad. La caída intercensal de 6 % no debe usarse como medida de mortalidad epidémica».

## 💻 Práctica en código

El programa implementa un modelo SIR en tiempo discreto y lo corre en dos ciudades sintéticas con el mismo número reproductivo medio inicial: una homogénea y otra dividida en un grupo minoritario de contactos intensos (piénsese en conventillos, faenas y cuarteles) y una mayoría de contactos escasos. Informa tasa de ataque y día del máximo, comprueba la conservación de la población y compara el caso homogéneo con la ecuación de tamaño final.

```python
import math

def sir(grupos, R0, gamma=0.2, dt=0.1, dias=900):
    """grupos: lista de (fraccion_poblacion, actividad relativa); mezcla proporcional."""
    media = sum(f * a for f, a in grupos)
    segundo = sum(f * a * a for f, a in grupos)
    beta = R0 * gamma * media / segundo
    S = [f * (1 - 1e-5) for f, _ in grupos]
    I = [f * 1e-5 for f, _ in grupos]
    R = [0.0] * len(grupos)
    pico, dia_pico = 0.0, 0.0
    for paso in range(int(dias / dt)):
        fuerza = beta * sum(a * i for (_, a), i in zip(grupos, I)) / media
        for k, (_, a) in enumerate(grupos):
            nuevos = S[k] * (1 - math.exp(-a * fuerza * dt))
            sale = I[k] * (1 - math.exp(-gamma * dt))
            S[k] -= nuevos; I[k] += nuevos - sale; R[k] += sale
        if sum(I) > pico:
            pico, dia_pico = sum(I), paso * dt
    assert abs(sum(S) + sum(I) + sum(R) - 1) < 1e-6, "no se conserva la poblacion"
    ataque = [1 - S[k] / f for k, (f, _) in enumerate(grupos)]
    return 1 - sum(S), pico, dia_pico, ataque

def tamano_final(R0):
    z = 0.9
    for _ in range(500):
        z = 1 - math.exp(-R0 * z)
    return z

ciudades = {"homogenea": [(1.0, 1.0)], "heterogenea": [(0.2, 3.0), (0.8, 0.5)]}
for R0 in (1.5, 2.0, 3.0):
    print(f"R0 = {R0}   tamano final teorico homogeneo: {100*tamano_final(R0):5.1f} %")
    for nombre, g in ciudades.items():
        z, pico, dia, ataque = sir(g, R0)
        detalle = "  ".join(f"{100*x:5.1f}%" for x in ataque)
        print(f"   {nombre:12s} infectados {100*z:5.1f} %   maximo simultaneo {100*pico:5.1f} %"
              f"   dia {dia:5.0f}   ataque por grupo: {detalle}")
```

Para cada valor de $R_0$, la primera línea da el tamaño final predicho por la ecuación $z=1-e^{-R_0z}$ y la ciudad homogénea debe reproducirlo de cerca. Esa coincidencia es la verificación del código contra un resultado conocido.

Compara después las dos ciudades. Con el mismo $R_0$, la heterogénea termina con bastantes menos infectados en total, porque el grupo de contactos intensos se infecta masivamente, se agota como combustible y deja a la mayoría menos expuesta. La última columna muestra la otra cara: la tasa de ataque del grupo minoritario es muy superior a la del mayoritario. Una tasa agregada moderada puede convivir con una catástrofe en conventillos o campamentos.

Hay dos lecciones para la lectura de fuentes. Una cifra de mortalidad obtenida en un cuartel, un hospital o un barrio obrero no se extrapola a una provincia. Y una diferencia grande de mortalidad entre grupos sociales no requiere ninguna diferencia biológica: aquí solo cambió la tasa de contacto. Como extensión, añade una letalidad distinta por grupo y calcula la mortalidad poblacional, o reduce $\beta$ a la mitad en el día 60 y observa qué le habría atribuido un cronista a la cuarentena.

## ⚖️ Qué sostiene la evidencia y qué no

Hay tres afirmaciones de las que se puede estar seguro. La Peste Negra produjo una mortalidad enorme en buena parte de Europa occidental y del Mediterráneo. Las epidemias fueron un componente mayor del colapso demográfico indígena en América. Y la pandemia de 1918-1921 causó en Chile un exceso de mortalidad considerable.

Menos firme es lo que vino después. En varios contextos, grandes mortalidades elevaron el valor del trabajo y tuvieron efectos sobre los salarios, el uso del suelo y las relaciones laborales, pero la dirección y la duración de esos efectos dependieron de las instituciones, y las series salariales antiguas tienen problemas propios.

Siguen en disputa la magnitud y las consecuencias de la peste de Justiniano; cómo se repartió la mortalidad de la Peste Negra entre regiones; cuánto pesaron la enfermedad y la dominación colonial en distintas regiones americanas; y las tesis que conectan pandemias con trayectorias de crecimiento o de desigualdad de varios siglos. La base es débil para muchas cifras puntuales de mortalidad anteriores a la estadística, sobre todo cuando se expresan como porcentajes de poblaciones imperiales o continentales cuyo tamaño inicial también se desconoce.

Hay conclusiones que no se desprenden de nada de esto. Una pandemia no produce por sí misma igualdad, libertad o crecimiento. La catástrofe americana no fue un accidente biológico sin responsables. Que un brote termine no prueba que la medida tomada en su punto máximo haya sido eficaz. Y los episodios históricos no permiten pronosticar las consecuencias políticas de una pandemia actual.

## 🌎 Desde Chile y América Latina

Chile ofrece una secuencia epidémica bien situada para la investigación: viruela recurrente durante la Colonia y el siglo XIX, con efectos devastadores sobre poblaciones indígenas y urbanas pobres y con disputas largas en torno a la vacunación; cólera a fines de la década de 1880; tifus; la influenza de 1918-1921; y, en la segunda mitad del siglo XX, la transición hacia un perfil de enfermedades crónicas acompañada de la construcción de un sistema público de salud. Hay estadísticas vitales, registros parroquiales, prensa, informes médicos y memorias ministeriales.

Para el análisis cuantitativo, la historia estatal es parte del dato. El Registro Civil chileno fue creado en la década de 1880, en medio de la disputa entre Estado e Iglesia, y su cobertura mejoró gradualmente. Una serie de defunciones que empalme libros parroquiales y registro civil puede mostrar quiebres administrativos con aspecto de crisis o de mejora sanitaria. Y la mortalidad en territorios de incorporación estatal reciente, como la Araucanía tras la ocupación militar, está subregistrada precisamente donde la combinación de guerra, despojo y epidemia fue más grave.

En la región, la pregunta por la interacción de shocks tiene casos fuertes. En el México central del siglo XVI, grandes epidemias coincidieron con encomienda, congregaciones forzadas y, según reconstrucciones paleoclimáticas, con sequías severas, de modo que atribuir la mortalidad a un solo factor es indefendible. En los Andes, la caída de población tributaria combina muerte, fuga y cambio de categoría fiscal, por lo que un descenso en una visita puede ser en parte una estrategia indígena frente a la mita, tema que conecta con el caso conductor de [B02](../B02-fuentes-historia-y-datos/README.md).

El ejercicio comparativo del bloque se puede hacer aquí con ventaja: dos provincias chilenas con exceso de mortalidad muy distinto en 1918-1921 constituyen un shock con su caso comparable. La pregunta es qué tenían de diferente antes.

## 🛠️ Taller y ejercicios

**Taller: la línea base importa.** Consigue una serie anual o mensual de defunciones de una localidad chilena que incluya un episodio epidémico, en anuarios estadísticos o en literatura publicada (si no la encuentras, genera una sintética y dilo). Antes de calcular nada, marca los posibles quiebres administrativos: cambios de registro, de límites, meses sin actas. Estima después el exceso con tres líneas base, que sean la media, una tendencia lineal y la mediana de años sin crisis, y fíjate en cuánto se mueve la cifra. Busca una fuente cualitativa que te diga algo sobre el subregistro durante el episodio. Cierra redactando la estimación con su rango y un párrafo sobre qué localidad poco golpeada serviría de comparación. Acompaña el script con pruebas, según [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md). Si lo haces con otras personas, pásense la serie sin decir qué línea base usó cada una.

**Ejercicio 1 (básico).** En una villa de 8.000 habitantes enferma el 45 % de la población y muere el 12 % de los enfermos. Calcula la mortalidad poblacional y el número de muertes.

<details>
<summary>Solución</summary>

La mortalidad poblacional es $0{,}45\cdot 0{,}12=5{,}4\%$, es decir, 432 muertes. Decir que la epidemia «mató al 12 % de la villa» habría más que duplicado la cifra, por confundir letalidad con mortalidad poblacional.

</details>

**Ejercicio 2 (básico-intermedio).** Con $R_0=2{,}5$ en el modelo SIR homogéneo, ¿qué fracción de susceptibles queda cuando la epidemia alcanza su máximo? Explica por qué esto importa para interpretar una medida sanitaria decretada en esa fecha.

<details>
<summary>Solución</summary>

El número de infectados deja de crecer cuando $R_0S=1$, es decir, con $S=1/2{,}5=40\%$. A partir de ese punto la epidemia declina por agotamiento de susceptibles aunque no se haga nada. Una cuarentena decretada en el máximo será seguida de un descenso en cualquier caso, de modo que la secuencia temporal no basta para atribuirle eficacia; se necesita un lugar comparable sin la medida o evidencia sobre cambios en contactos.

</details>

**Ejercicio 3 (intermedio).** Las defunciones de una parroquia ficticia en los cinco años previos a una epidemia fueron 90, 95, 210, 100 y 105, donde el valor de 210 corresponde a un brote de viruela. En el año epidémico hubo 400. Calcula el exceso con la media y con la mediana de los cinco años, y comenta.

<details>
<summary>Solución</summary>

La media es $600/5=120$ y el exceso, 280. La mediana es 100 y el exceso, 300. El brote anterior infla la media y reduce el exceso estimado. Si la pregunta es cuántas muertes hubo por encima de un año sin crisis, la mediana o la media sin el año de viruela (97,5, con exceso de 302,5) es más adecuada. Si la pregunta es cuánto se apartó del régimen habitual, que incluye brotes periódicos, la media puede ser defendible.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un autor argumenta: «Tras la epidemia, los salarios nominales en la ciudad subieron 30 %; esto confirma que la escasez de brazos fortaleció a los trabajadores». Formula tres comprobaciones necesarias.

<details>
<summary>Solución</summary>

Primera: deflactar, porque tras una crisis los precios de alimentos y manufacturas pueden subir tanto o más que el salario nominal. Segunda: examinar composición y forma de pago, porque pueden haber muerto o emigrado trabajadores de baja remuneración, o haberse sustituido raciones por dinero, lo que eleva el promedio sin mejorar a nadie. Tercera: comparar con ciudades de mortalidad baja en los mismos años, para descartar un movimiento general de salarios o de moneda. Convendría además observar si aumentaron las normas o acciones coactivas sobre la movilidad laboral.

</details>

**Ejercicio 5 (avanzado).** Demuestra que en el modelo SIR homogéneo, con $S(0)\approx 1$ y $R(0)=0$, el tamaño final $z$ satisface $z=1-e^{-R_0z}$. Muestra además que existe una solución con $z>0$ solo si $R_0>1$.

<details>
<summary>Solución</summary>

De $\dot S=-\beta SI$ y $\dot R=\gamma I$ se obtiene $dS/dR=-(\beta/\gamma)S=-R_0S$, cuya solución con $S=1$ cuando $R=0$ es $S=e^{-R_0R}$. Cuando $t\to\infty$, $I\to 0$, de modo que $R_\infty=1-S_\infty$. Llamando $z=R_\infty$ se tiene $1-z=e^{-R_0z}$.

Para la existencia, sea $g(z)=1-e^{-R_0z}-z$. Se cumple $g(0)=0$, $g(1)=-e^{-R_0}<0$ y $g''(z)=-R_0^2e^{-R_0z}<0$, de modo que $g$ es estrictamente cóncava. Si $R_0>1$, $g'(0)=R_0-1>0$: la función sube desde cero y termina negativa, así que cruza exactamente una vez en $(0,1)$. Si $R_0\le 1$, $g'(0)\le 0$ y por concavidad $g(z)<0$ para todo $z>0$: la única solución es $z=0$.

</details>

## ⚠️ Errores frecuentes

**Contar por causa declarada.** En crisis con diagnóstico inestable, las muertes atribuidas a la enfermedad pueden ser menos de la mitad del exceso real. Cuando hay series totales, se estima exceso.

**Confundir despoblación con mortalidad.** Huida, emigración, caída de natalidad y reclasificación fiscal reducen la población registrada. Son procesos distintos con implicaciones distintas.

**Extrapolar desde los sitios documentados.** Ciudades, cuarteles y hospitales suelen tener tasas de ataque atípicas. Su mortalidad no es la del país.

**Atribuir el descenso a la medida.** Toda epidemia del tipo simple termina cayendo. Evaluar una intervención requiere un contrafactual.

**Aplicar la predicción salarial sin instituciones.** La escasez de trabajo puede producir salarios altos o coacción intensificada. Hay que preguntar quién podía irse.

**Biologizar la conquista.** «Suelo virgen» describe una condición inmunológica. Usado como explicación completa, borra guerra, trabajo forzado y despojo.

## ✅ Autoevaluación y rúbrica

Tienes entre manos un libro de defunciones con meses en blanco y alguien te pregunta «¿cuántos murieron por la peste?». Prueba a contestar esto antes de darle un número:

1. ¿Qué diferencia hay entre letalidad, tasa de ataque y mortalidad poblacional?
2. ¿Por qué una epidemia puede declinar sin ninguna intervención y con susceptibles restantes?
3. Resume la tesis de Mordechai y coautores y di qué tipo de evidencia la debilitaría.
4. ¿En qué se diferencian los énfasis de Cook y de Livi-Bacci sobre América?
5. ¿Qué dos efectos opuestos tiene la escasez de trabajadores sobre la relación laboral?
6. ¿Qué datos pedirías para sostener que una sequía agravó una epidemia en una provincia chilena?

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Línea base | 30 % | Año anterior | Dos líneas base | Tres líneas base con justificación y rango |
| Crítica del registro | 25 % | Ausente | Quiebres señalados | Quiebres documentados y corregidos con supuesto explícito |
| Separación de conceptos | 20 % | Mezcla población y muertes | Los distingue | Cuantifica otros componentes de la caída |
| Comparación | 15 % | Sin caso de contraste | Propone uno | Caso de bajo impacto con diferencias previas descritas |
| Reproducibilidad | 10 % | Planilla manual | Script | Script con pruebas y fuente de cada serie |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El exceso de mortalidad compara las muertes observadas con las que se esperaban sin la epidemia.
> - No es lo mismo el porcentaje de enfermos que muere que el porcentaje de habitantes que muere.
> - Una población registrada que cae puede incluir huida, emigración o menos nacimientos.
> - Una epidemia puede bajar sola, así que atribuir el descenso a una medida exige comparar.
> - La misma mortalidad puede terminar en mejores salarios o en más coacción.
>
> **Si te quedas con una sola idea:** la enfermedad explica una parte; lo que vino después dependió también de quién tenía el poder.
>
> 💡 **Tip:** Cada vez que leas un porcentaje de muertes, pregunta: ¿de quiénes?
>
> 💡 **Tip:** Ten a mano los casos que nombra el propósito; te ayudan a aterrizar los conceptos.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- McNeill, W. H. (1976). *Plagues and Peoples*. Anchor Press. — Obra que situó la enfermedad en la historia mundial. Leer el marco de los dos parasitismos, preguntando qué podría refutarlo.
- Kermack, W. O., McKendrick, A. G. (1927). *A contribution to the mathematical theory of epidemics*. Proceedings of the Royal Society of London. Series A. — Origen del modelo compartimental. Leer la discusión del umbral epidémico.
- Cook, N. D. (1998). *Born to Die: Disease and New World Conquest, 1492–1650*. Cambridge University Press. — Secuencia de epidemias americanas. Leer los capítulos andinos atendiendo a la crítica de fuentes.
- Livi-Bacci, M. (2006). *The depopulation of Hispanic America after the conquest*. Population and Development Review. — Argumento multicausal. Leer a continuación de Cook y comparar el papel de la recuperación demográfica.
- Chowell, G., Simonsen, L., Flores, J., et al. (2014). *Death patterns during the 1918 influenza pandemic in Chile*. Emerging Infectious Diseases. — El caso de apertura. Leer los métodos de línea base y la variación provincial.
- Mordechai, L., Eisenberg, M., Newfield, T. P., et al. (2019). *The Justinianic Plague: An inconsequential pandemic?* Proceedings of the National Academy of Sciences. — Revisión escéptica del impacto de la primera pandemia de peste. Leer preguntando qué sensibilidad tiene cada serie.
- Izdebski, A., Guzowski, P., Poniat, R., et al. (2022). *Palaeoecological data indicates land-use changes across Europe linked to spatial heterogeneity in mortality during the Black Death pandemic*. Nature Ecology & Evolution. — Heterogeneidad regional a partir de polen. Leer con atención al supuesto que liga polen y población.
- Jedwab, R., Johnson, N. D., Koyama, M. (2022). *The economic impact of the Black Death*. Journal of Economic Literature. — Síntesis de consecuencias económicas. Leer la distinción entre corto y largo plazo.
- Voigtländer, N., Voth, H.-J. (2013). *The three horsemen of riches: Plague, war, and urbanization in early modern Europe*. Review of Economic Studies. — Modelo de salida parcial de la trampa maltusiana por mortalidad alta. Leer junto con [C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md).
- Scheidel, W. (2017). *The Great Leveler: Violence and the History of Inequality from the Stone Age to the Twenty-First Century*. Princeton University Press. — Pandemias como uno de los grandes niveladores. Leer la parte sobre pestes antes de [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md).
- Alfani, G., Murphy, T. E. (2017). *Plague and lethal epidemics in the pre-industrial world*. Journal of Economic History. — Panorama de la investigación sobre epidemias preindustriales y sus efectos. Buena puerta de entrada bibliográfica.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C113 · Sequías, cosechas y conflicto: qué muestra la evidencia](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C115 · Desastres, terremotos y capacidad estatal en Chile →](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
