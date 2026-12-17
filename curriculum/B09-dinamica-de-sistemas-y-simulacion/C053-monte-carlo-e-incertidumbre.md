<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C052 · No linealidad, bifurcación y caos](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C054 · Calibración e identificabilidad →](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C053 · Monte Carlo e incertidumbre

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la propagación de incertidumbre por muestreo y el análisis de sensibilidad global son técnicas consolidadas; la credibilidad de sus resultados está acotada por la de las distribuciones de entrada, que en historia suelen ser juicios.

![Abanico de trayectorias de un tesoro ficticio: la línea central se agota en seis años, pero dentro de los rangos admitidos puede agotarse en 1,9 o durar 22,5](../../assets/diagramas/clases/C053.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué hacer cuando no conoces bien los números que le metes a un modelo. En vez de correrlo una vez y mostrar una línea, lo corres miles de veces con valores distintos y miras el abanico de resultados. Eso es Monte Carlo.
>
> **Piénsalo así.** Quieres saber cuánto te demoras en llegar a la pega. No es un número: depende de la micro, de los semáforos, de si llueve. Si imaginas mil mañanas combinando esas cosas, puedes decir algo mucho más útil, como «casi siempre entre tanto y tanto».
>
> **Al terminar vas a poder** ver si la conclusión de un modelo aguanta la incertidumbre de sus datos y, si no aguanta, decir qué convendría medir mejor.
<!-- /intro -->

## 🏛️ Caso de apertura

Un equipo **ficticio** presenta un modelo fiscal de una provincia colonial. La pregunta es cuántos años habría resistido el tesoro provincial tras perder su principal ramo de ingresos. El modelo es transparente: hay unas reservas iniciales, un déficit anual y la respuesta es el cociente. Con los valores centrales —reservas de 600 mil pesos, déficit de 100 mil pesos anuales— el tesoro dura seis años. El informe concluye: «la provincia podía sostenerse seis años sin reformas».

Un revisor pide los rangos. Las reservas provienen de un arqueo incompleto y los autores admiten que podrían estar entre 300 y 900 mil. El déficit se reconstruye a partir de cartas de pago y podría estar entre 40 y 160 mil. Ambos rangos están centrados en los valores usados. ¿Cambia algo la conclusión?

La intuición habitual dice que no mucho: si los valores centrales son correctos, seis años debería seguir siendo la respuesta típica y la incertidumbre lo correría un poco hacia arriba o hacia abajo. Haz la cuenta en los extremos. Con 300 mil de reservas y 160 mil de déficit, el tesoro dura menos de dos años. Con 900 mil y 40 mil, dura veintidós años y medio. El intervalo de respuestas va de 1,9 a 22,5, y **no es simétrico alrededor de seis**: hacia abajo hay cuatro años de margen y hacia arriba, dieciséis.

Si se sortean ambas entradas uniformemente en sus rangos y se calcula el cociente miles de veces, la mediana queda cerca de seis, pero el promedio queda apreciablemente por encima, y alrededor de cuatro de cada diez corridas caen fuera del tramo entre cuatro y diez años. La frase «podía sostenerse seis años» era el resultado de evaluar el modelo en un punto. Sam Savage dio a esta familia de errores un nombre pegadizo, la falacia de los promedios, y dedicó un libro a sus variantes (Savage, 2009).

Fíjate en qué cambia la pregunta útil. Ya no es cuántos años resistía el tesoro. Es algo como: ¿con qué fracción de las combinaciones razonables el tesoro se agotaba antes de que pudiera llegar auxilio desde la capital, digamos en tres años?, ¿y qué deberíamos ir a buscar al archivo para estrechar esa fracción, las reservas o el déficit? Esas dos preguntas estructuran la clase.

## 🎯 Propósito

«La provincia podía sostenerse seis años» no contiene ningún error de cálculo. Seiscientos dividido por cien es seis. Lo que hace daño es lo que la frase calla: que con los mismos documentos, leídos con la prudencia que los propios autores admiten, el tesoro podía vaciarse en menos de dos años o durar más de veinte.

El remedio es casi decepcionante de simple. En vez de elegir un valor para cada cosa que conoces mal, escribes el rango, sorteas una combinación, corres el modelo y repites miles de veces. Eso es Monte Carlo, y cabe en quince líneas. Lo interesante está alrededor: de dónde sacas los rangos, qué entradas se mueven juntas, cuántas corridas bastan, por qué el promedio puede no parecerse a ningún mundo posible y qué significa de verdad la banda sombreada que vas a ver en tantos artículos.

Antes de soltar al computador resolverás una versión con nueve combinaciones que se enumeran en una servilleta, para que sepas qué está haciendo cuando lo haga él. Y terminarás con la pregunta que más le sirve a alguien que trabaja con archivos: si solo pudieras pasar un mes buscando un documento, ¿cuál de tus números inciertos conviene ir a medir? Es también lo que le debemos al modelo de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md), que hasta ahora ha corrido con cifras que inventamos nosotros.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** fuentes de incertidumbre en numérica, paramétrica, de condiciones iniciales y estructural.
2. **Especificar** distribuciones de entrada a partir de evidencia y de juicio, documentando cuál es cuál.
3. **Implementar** una propagación por Monte Carlo con semilla fija y muestreo por hipercubo latino.
4. **Calcular** el error estándar de una probabilidad estimada por simulación y decidir el número de corridas.
5. **Explicar** por qué el resultado con parámetros promedio no es el promedio de los resultados.
6. **Ordenar** parámetros por importancia con un análisis de sensibilidad global y contrastarlo con la variación de uno en uno.
7. **Redactar** la leyenda y la frase de conclusión de un gráfico de incertidumbre simulada sin atribuirle cobertura que no tiene.

**Prerrequisitos:** probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)), dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)), integración numérica ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)). Son afines los procesos estocásticos ([C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md)) y los índices compuestos con sensibilidad ([C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md)).

## 🧩 Conceptos clave

**Propagación de incertidumbre.** Es averiguar cuán dispersa queda la respuesta de un modelo cuando sus entradas son inciertas. Se hace dándole al modelo muchísimas versiones plausibles de las entradas y mirando la distribución de lo que sale: $Y=f(X)$ evaluado sobre muchas realizaciones de $X$. Presentar tres corridas, «optimista, central y pesimista», no es propagar incertidumbre, porque no dice cuán frecuentes son los valores intermedios ni qué pasa cuando las entradas se combinan de maneras cruzadas.

**Incertidumbre paramétrica.** Es la duda sobre el valor de los coeficientes dentro de una estructura que se da por buena: no sabemos si las reservas eran 400 o 800 mil pesos, pero sabemos que se gastan con un déficit anual. En principio desaparecería si midiéramos esos coeficientes con precisión perfecta, sin tocar las ecuaciones. No saber si el déficit se financiaba con deuda en vez de reservas es otra cosa: eso cambia las ecuaciones.

**Incertidumbre estructural.** Es la duda sobre la forma misma del modelo: qué variables entran, qué bucles existen, qué función los une. No se resuelve sorteando parámetros, porque hacerlo deja intacta la estructura que uno eligió; se explora corriendo especificaciones alternativas. Un millón de corridas de Monte Carlo sobre un único modelo no ha reducido nada de esta incertidumbre.

**Error de Monte Carlo.** Es la imprecisión que arrastra cualquier resumen por haber usado un número finito de corridas. Para una probabilidad estimada $\hat p$ con $n$ corridas independientes, el error estándar es $\sqrt{\hat p(1-\hat p)/n}$, y por eso cuatro veces más corridas dividen el error a la mitad. No lo confundas con la anchura de la banda del 90 % de los resultados, que mide la dispersión real de lo que el modelo produce y no se estrecha por correr más veces.

**Hipercubo latino.** Es una manera de sortear que reparte mejor las muestras. Divide el rango de cada entrada en $n$ tramos de igual probabilidad y usa exactamente un valor de cada tramo, de modo que ninguna zona del rango queda vacía por azar (McKay et al., 1979). Una grilla regular también cubre todo el rango, pero crece exponencialmente con el número de parámetros: con diez entradas y diez valores cada una, ya son diez mil millones de combinaciones.

**Sensibilidad global.** Responde a la pregunta de cuánto de la variabilidad de la salida se debe a cada entrada, mirando todo el espacio de entradas a la vez. El índice de primer orden de $X_i$ es $\mathrm{Var}(E[Y\mid X_i])/\mathrm{Var}(Y)$: la fracción de la varianza que desaparecería si conociéramos esa entrada con certeza. Es distinta de la sensibilidad local, que mueve un parámetro un 10 % con los demás en su valor central, y que en un modelo no lineal puede ordenar mal los parámetros.

## 📖 Desarrollo

### Origen: cartas, neutrones y un nombre de casino

El método tomó forma en Los Álamos después de la Segunda Guerra Mundial. Stanisław Ulam, John von Neumann y otros necesitaban calcular cómo se difunden neutrones en materiales, un problema intratable analíticamente, y propusieron simular historias individuales de partículas con números aleatorios. Nicholas Metropolis y Ulam publicaron la presentación general del método en 1949 (Metropolis y Ulam, 1949), con un nombre que aludía al casino de Mónaco.

Desde entonces el término cubre cosas distintas: integración numérica por muestreo, algoritmos para inferencia bayesiana y propagación de incertidumbre en modelos. Esta clase trata de lo último. Christian Robert y George Casella ofrecen el tratamiento estadístico general (Robert y Casella, 2004), y M. Granger Morgan y Max Henrion siguen siendo una guía excelente para el uso que nos interesa, el análisis cuantitativo de políticas con entradas inciertas (Morgan y Henrion, 1990).

### Por qué el punto central engaña

La razón de fondo del caso de apertura es la no linealidad. Si $f$ es lineal, el promedio de $f(X)$ es $f$ del promedio de $X$. Si no lo es, en general no. Para una función convexa vale la desigualdad de Jensen:

$$
E[f(X)]\ge f(E[X]).
$$

El cociente reservas/déficit es convexo en el déficit, de modo que promediar sobre déficits inciertos **eleva** la duración promedio respecto de la duración calculada con el déficit promedio. Un umbral es un caso extremo: si el Estado colapsa cuando las reservas tocan cero, el modelo evaluado en los valores centrales puede decir «no colapsa» mientras un tercio de las combinaciones razonables dice que sí.

Esto tiene una consecuencia para la lectura de trabajos ajenos. Siempre que un modelo contenga divisiones por cantidades inciertas, umbrales, máximos, mínimos o bucles reforzadores, la trayectoria «con parámetros centrales» no es la trayectoria central. Y el promedio de muchas trayectorias oscilantes con períodos distintos puede ser una línea plana que ninguna de ellas siguió.

### Diseñar el experimento en seis decisiones

Un experimento de Monte Carlo defendible resuelve, por escrito y antes de correr, seis cuestiones.

```mermaid
flowchart TD
    A[1. Fijar la pregunta y la salida de interés] --> B[2. Listar entradas inciertas]
    B --> C[3. Asignar distribuciones con su procedencia]
    C --> D[4. Declarar correlaciones y restricciones]
    D --> E["5. Elegir muestreo, semilla y número de corridas"]
    E --> F[Correr el modelo]
    F --> G["6. Resumir: cuantiles, probabilidades, sensibilidad"]
    G --> H{"¿Cambia la conclusión con otras distribuciones razonables?"}
    H -->|Sí| I["La conclusión depende del juicio de entrada: decirlo"]
    H -->|No| J[La conclusión es robusta a esa incertidumbre]
    J --> K{"¿Cambia con otra estructura razonable?"}
    I --> K
    K -->|Sí| L[Informar modelos en paralelo]
    K -->|No| M[Informar con alcance acotado]
```

**La pregunta y la salida.** Conviene que la salida sea un escalar con significado: años hasta el agotamiento, máximo de población, si hubo o no un ciclo en dos siglos. Fijarla antes evita elegir después la que mejor se ve.

**Las entradas inciertas.** Incluye parámetros, condiciones iniciales y, cuando exista, error de medición en series que alimentan el modelo. Lo que se deja fijo debe figurar en una lista: es incertidumbre que decidiste no propagar.

**Las distribuciones.** Cada una lleva su procedencia. Puede venir de datos (la dispersión entre estimaciones publicadas), de restricciones físicas (una fracción está entre cero y uno) o de juicio experto. La distribución uniforme entre un mínimo y un máximo es popular porque parece no asumir nada, y asume bastante: que los extremos son seguros y que todos los valores intermedios son igual de plausibles. Para cantidades positivas conocidas «salvo un factor», la log-uniforme o la lognormal suelen representar mejor lo que se sabe.

**Las correlaciones.** Sortear independientemente dos entradas que en el mundo se mueven juntas puede inflar o desinflar la incertidumbre del resultado. Si las reservas altas solían acompañar a déficits bajos, porque ambos reflejan una buena década minera, el muestreo debe respetarlo.

**Muestreo, semilla y número de corridas.** La semilla se fija y se informa, de modo que otra persona obtenga exactamente las mismas cifras. El generador importa menos de lo que se teme: el Mersenne Twister que usa el módulo `random` de Python fue diseñado para simulación (Matsumoto y Nishimura, 1998). Para el número de corridas, decide la precisión que necesita la conclusión. Si vas a informar una probabilidad cercana a 0,30 con un error estándar de un punto porcentual, necesitas $n\approx 0{,}3\cdot 0{,}7/0{,}01^2=2.100$ corridas. Si vas a informar la probabilidad de un evento que ocurre una vez en mil, necesitas muchísimas más.

**El resumen.** Cuantiles (5, 25, 50, 75, 95), probabilidades de eventos relevantes para la pregunta y, siempre que la distribución pueda ser bimodal, un histograma. El promedio con desviación estándar es casi siempre la peor opción para salidas asimétricas.

### Sensibilidad: qué entrada manda

Una vez propagada la incertidumbre, la pregunta siguiente es de dónde viene. La respuesta más común en trabajos aplicados es el diagrama de tornado: se mueve cada parámetro de su mínimo a su máximo con los demás en el valor central y se ordenan por el efecto. Es útil como primera mirada y puede fallar gravemente, porque ignora interacciones. Si un parámetro solo importa cuando otro es alto, y el otro está fijado en un valor central bajo, el primero aparecerá como irrelevante. Andrea Saltelli y Paola Annoni llamaron a este hábito análisis de sensibilidad superficial y argumentaron por qué no debería aceptarse en modelos no lineales (Saltelli y Annoni, 2010).

La alternativa son los métodos globales. Uno económico, apropiado para cribar muchos parámetros, es el de efectos elementales de Max Morris, que mide cambios de uno en uno pero desde muchos puntos de partida distintos (Morris, 1991). El estándar para cuantificar son los índices de Ilya Sobol', basados en descomponer la varianza de la salida (Sobol', 2001). El índice de primer orden de una entrada responde: ¿qué fracción de la varianza desaparecería, en promedio, si conociéramos esta entrada con certeza? El índice total añade todas sus interacciones con las demás. Saltelli y colaboradores ofrecen la introducción práctica a ambos (Saltelli et al., 2008).

Para un curso, hay un estimador del índice de primer orden que se programa en diez líneas: se sortean muchas corridas, se agrupan según el valor de $X_i$ en intervalos, se calcula el promedio de $Y$ en cada intervalo y se divide la varianza de esos promedios por la varianza total de $Y$. Es aproximado, está sesgado con pocos datos por intervalo y basta para ordenar tres o cuatro parámetros con diferencias claras.

### Valor de la información: de la sensibilidad al archivo

Para un historiador, el análisis de sensibilidad tiene una traducción inmediata: es un plan de trabajo en archivos. Si el 70 % de la varianza en la duración del tesoro se debe al déficit, dos meses leyendo cartas de pago valen más que dos meses buscando otro arqueo de reservas.

La traducción tiene matices. Una entrada puede dominar la varianza y ser irreducible porque las fuentes no existen. Otra puede contribuir poco a la varianza de la salida continua y mucho a la probabilidad de cruzar el umbral que decide la conclusión. Conviene calcular la sensibilidad respecto de **la cantidad que aparece en la frase final del informe** y multiplicar mentalmente por la factibilidad de medir.

### Incertidumbre estructural: lo que el sorteo no toca

Edward Leamer escribió en 1983 un ataque célebre contra la práctica econométrica de su tiempo: los investigadores probaban muchas especificaciones y publicaban los intervalos de una sola, como si la elección de la especificación no formara parte de la incertidumbre (Leamer, 1983). La advertencia se traslada sin cambios a la simulación. Una banda del 90 % calculada dentro de un modelo de reservas sin crédito puede ser estrecha y estar enteramente en el lugar equivocado si el Estado podía endeudarse.

No hay algoritmo que resuelva esto, pero hay una práctica: correr dos o tres estructuras defendidas por personas distintas, propagar la incertidumbre paramétrica dentro de cada una y **mostrar las bandas por separado**. Promediarlas en una sola exige asignar probabilidades a los modelos, cosa que rara vez puede justificarse, y oculta justo el desacuerdo que interesa.

### Qué significa la banda

Cuando un gráfico muestra la mediana simulada y una franja entre los cuantiles 5 y 95, la franja significa esto: **bajo este modelo y con estas distribuciones de entrada, el 90 % de las corridas produjo valores en esta región**. No significa que haya un 90 % de probabilidad de que la historia real haya estado allí. No es un intervalo de confianza, porque no se derivó de propiedades de un estimador sobre muestras repetidas. Y no tiene cobertura calibrada, porque nadie comprobó que, en casos con resultado conocido, el 90 % de tales bandas contenga el resultado.

Hay además una trampa gráfica. Una banda de cuantiles calculados año por año no es una trayectoria: su borde superior puede estar formado por corridas distintas en años distintos. Si los ciclos tienen fases diferentes, la banda será ancha y lisa, y sugerirá una historia de crecimiento suave con incertidumbre cuando todas las corridas eran de auges y caídas bruscas. Superponer diez o veinte trayectorias individuales, con línea fina, evita el malentendido.

## 🧮 Ejemplo trabajado

![Matriz con las nueve combinaciones de reservas y déficit del ejemplo: duraciones de 2 a 18 años, con dos casillas en las que el tesoro no alcanza a esperar el auxilio](../../assets/diagramas/clases/C053-ejemplo.svg)

Resolvamos a mano una versión discreta del caso de apertura, **ficticia**, lo bastante pequeña como para enumerar todas las combinaciones. Así veremos qué hace Monte Carlo antes de dejarle hacerlo.

Las reservas $S$ pueden valer 300, 600 o 900 (miles de pesos), cada valor con probabilidad $1/3$. El déficit anual $D$ puede valer 50, 100 o 150 (miles de pesos por año), cada uno con probabilidad $1/3$, independiente de $S$. La salida es la duración $Y=S/D$ en años.

**Paso 1. Evaluar en el centro.** Con $S=600$ y $D=100$, $Y=6$ años.

**Paso 2. Enumerar.** Hay nueve combinaciones igualmente probables.

| | $D=50$ | $D=100$ | $D=150$ |
|---|---|---|---|
| $S=300$ | 6 | 3 | 2 |
| $S=600$ | 12 | 6 | 4 |
| $S=900$ | 18 | 9 | 6 |

**Paso 3. Resumir.** Ordenadas, las duraciones son 2, 3, 4, 6, 6, 6, 9, 12 y 18. La mediana es 6. El promedio es $66/9\approx 7{,}33$ años, **un 22 % por encima del valor calculado en el centro**, aunque las distribuciones de ambas entradas son simétricas. Es la desigualdad de Jensen actuando por la convexidad en $D$.

**Paso 4. Contestar la pregunta relevante.** Supón que el auxilio desde la capital tardaba tres años o más, de modo que el tesoro se considera en peligro si $Y\le 3$. Hay dos combinaciones de nueve que lo cumplen: la probabilidad condicional al modelo es $2/9\approx 0{,}22$. El cálculo en el punto central habría dicho: ningún peligro.

**Paso 5. Sensibilidad de primer orden para $D$.** Calculamos el promedio de $Y$ para cada valor de $D$: con $D=50$ es $(6+12+18)/3=12$; con $D=100$, $(3+6+9)/3=6$; con $D=150$, $(2+4+6)/3=4$. La varianza de estos tres promedios alrededor de $7{,}33$ es

$$
\frac{(12-7{,}33)^2+(6-7{,}33)^2+(4-7{,}33)^2}{3}\approx 11{,}56.
$$

La varianza total de $Y$ es $E[Y^2]-E[Y]^2$. La suma de cuadrados de las nueve duraciones es 686, de modo que $E[Y^2]\approx 76{,}22$ y la varianza es $76{,}22-53{,}78\approx 22{,}44$. El índice de primer orden es $11{,}56/22{,}44\approx 0{,}51$.

**Paso 6. Sensibilidad de primer orden para $S$.** Los promedios condicionados a $S$ son $11/3\approx 3{,}67$, $22/3\approx 7{,}33$ y $33/3=11$. Su varianza es $\approx 8{,}96$ y el índice, $8{,}96/22{,}44\approx 0{,}40$.

**Paso 7. Leer lo que falta.** Los dos índices suman $0{,}91$. El 9 % restante es interacción: cuánto importan las reservas depende de cuál sea el déficit. Un diagrama de tornado no habría mostrado esa parte. Con los demás en su valor central, mover $S$ cambia $Y$ de 3 a 9 y mover $D$ lo cambia de 4 a 12; la ordenación coincide aquí, pero la magnitud del efecto de $S$ cuando $D=50$, de 6 a 18, queda oculta.

**Paso 8. Decidir qué medir.** Si pudiéramos eliminar la incertidumbre sobre una sola entrada, el déficit es la mejor candidata para estrechar la duración. Para la pregunta de peligro, comprueba: conocer $D$ convierte la probabilidad $2/9$ en $0$, $1/3$ o $1/3$ según el valor, mientras que conocer $S$ la convierte en $2/3$, $0$ o $0$. El déficit manda en la varianza de la duración y las reservas discriminan mejor el peligro: el orden de prioridades en el archivo depende de cuál de las dos frases se quiera escribir.

**Paso 9. Escribir la conclusión.** «Bajo el modelo de reservas sin crédito y con los rangos declarados, la duración mediana del tesoro es de 6 años y en 2 de 9 combinaciones no supera los 3. El déficit explica alrededor de la mitad de la varianza. Un modelo con acceso a crédito podría alterar sustancialmente ambos resultados.»

## 💻 Práctica en código

El experimento pasa del caso discreto al continuo: compara muestreo simple e hipercubo latino, informa cuantiles, estima índices de primer orden por agrupamiento y mide el error de Monte Carlo entre semillas. Datos **sintéticos**, solo biblioteca estándar.

```python
import random
import statistics as st

def duracion(S, D):
    return S / D

def muestra_simple(rng, n):
    return [(rng.uniform(300, 900), rng.uniform(40, 160)) for _ in range(n)]

def hipercubo(rng, n):
    cols = []
    for lo, hi in ((300, 900), (40, 160)):
        u = [(i + rng.random()) / n for i in range(n)]
        rng.shuffle(u)
        cols.append([lo + (hi - lo) * x for x in u])
    return list(zip(*cols))

def cuantil(v, q):
    return v[min(len(v) - 1, int(q * len(v)))]

def indice_primer_orden(x, y, grupos=25):
    pares = sorted(zip(x, y))
    k = len(pares) // grupos
    medias = [st.fmean(p[1] for p in pares[i * k:(i + 1) * k]) for i in range(grupos)]
    return st.pvariance(medias) / st.pvariance(y)

rng = random.Random(53)
X = muestra_simple(rng, 20000)
Y = [duracion(S, D) for S, D in X]
o = sorted(Y)
print(f"valor en el centro: {duracion(600, 100):5.2f} anios")
print(f"promedio simulado:  {st.fmean(Y):5.2f} anios")
for q in (0.05, 0.25, 0.50, 0.75, 0.95):
    print(f"  cuantil {int(q*100):2d}: {cuantil(o, q):5.2f}")
p = sum(y <= 3 for y in Y) / len(Y)
ee = (p * (1 - p) / len(Y)) ** 0.5
print(f"P(duracion <= 3) = {p:.3f}  (error de Monte Carlo {ee:.3f})")

print("\nindices de primer orden")
print(f"  reservas: {indice_primer_orden([x[0] for x in X], Y):.2f}")
print(f"  deficit:  {indice_primer_orden([x[1] for x in X], Y):.2f}")

print("\nvariabilidad del promedio entre 300 semillas, n = 100")
for nombre, metodo in (("simple", muestra_simple), ("hipercubo", hipercubo)):
    medias = []
    for s in range(300):
        r = random.Random(1000 + s)
        medias.append(st.fmean(duracion(S, D) for S, D in metodo(r, 100)))
    print(f"  {nombre:10s} desviacion: {st.pstdev(medias):.3f}")
```

Lee primero la distancia entre el valor en el centro y el promedio simulado: es la falacia de los promedios en tus datos. Después compara los cuantiles 5 y 95 con la mediana y observa la asimetría. La probabilidad de durar tres años o menos viene acompañada de su error de Monte Carlo, que es pequeño con veinte mil corridas; ese error no dice nada sobre si los rangos eran correctos. Los índices reparten la varianza entre reservas y déficit, con el resto para la interacción y el error de estimación. El último bloque repite trescientas veces un experimento de cien corridas con cada esquema de muestreo: el hipercubo latino da promedios notablemente menos variables de semilla a semilla por el mismo costo.

Tres extensiones. Primera: sustituye la uniforme del déficit por una log-uniforme entre los mismos extremos y anota qué conclusiones cambian. Segunda: introduce correlación negativa entre reservas y déficit ordenando una columna al revés respecto de la otra con probabilidad 0,7, y mide el efecto sobre la probabilidad de peligro. Tercera: toma la función `simular` de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md), sortea `r`, `muerte` y `gasto` en un rango de ±40 % y estima en qué fracción de las corridas la población tiene al menos dos máximos separados en seiscientos años: esa fracción es lo que honestamente puedes decir sobre «el modelo produce ciclos».

## ⚖️ Qué sostiene la evidencia y qué no

Lo seguro es matemática elemental: evaluar un modelo no lineal en los valores centrales de sus entradas puede dar respuestas engañosas, tanto sobre lo que es típico como, sobre todo, sobre la probabilidad de cruzar un umbral. El ejemplo trabajado lo comprueba. También es firme que el error de Monte Carlo decrece con la raíz del número de corridas y que esquemas estratificados como el hipercubo latino suelen reducirlo cuando la salida es razonablemente suave.

Algo menos definitivo es que los métodos de sensibilidad global sean mejores que variar los parámetros de uno en uno cuando el modelo tiene interacciones. El argumento es sólido y está muy ilustrado, aunque en modelos casi aditivos la diferencia práctica puede ser pequeña.

Se discute cómo asignar distribuciones cuando la única fuente es el juicio. Hay autores que defienden las distribuciones subjetivas explícitas como la representación honesta de lo que se sabe; otros prefieren intervalos sin distribución o análisis de cotas, del tipo visto en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md), porque una distribución inventada introduce una precisión que nadie posee. Las dos posiciones tienen casos a favor, y lo prudente es comprobar si la conclusión depende de la elección.

Lo que no se puede sostener es que una banda de simulación sea una probabilidad sobre el pasado real: faltan la incertidumbre estructural, los errores en las series de calibración y cualquier comprobación de cobertura. Tampoco que más corridas compensen peores supuestos, que un resultado robusto a la incertidumbre paramétrica sea verdadero, ni que el parámetro con mayor índice de sensibilidad sea la causa histórica más importante. La sensibilidad es una propiedad del modelo y de los rangos que se eligieron, no de la historia.

## 🌎 Desde Chile y América Latina

La historia cuantitativa latinoamericana trabaja con entradas cuya incertidumbre suele ser grande y, a la vez, está desigualmente documentada. Las estimaciones de población indígena en el momento de la conquista difieren entre autores por factores muy grandes; las series coloniales de producción de plata dependen de cuánto contrabando se suponga; los productos internos brutos del siglo XIX son reconstrucciones con métodos indirectos. Un modelo dinámico que tome cualquiera de esas cantidades como entrada y la use en su valor central está heredando una decisión historiográfica sin mostrarla.

Para Chile, la compilación de Díaz, Lüders y Wagner (Díaz et al., 2016) es un punto de partida valioso precisamente porque documenta fuentes y procedimientos de construcción, lo que permite asignar incertidumbres diferenciadas: estrechas para series de comercio exterior registradas en aduana, más anchas para producto sectorial reconstruido en décadas tempranas. Un ejercicio de tesis que se limitara a clasificar diez series chilenas del siglo XIX según la anchura de incertidumbre que merecen, con argumentos, sería un aporte.

El caso del salitre, que organiza [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md), muestra por qué importan las correlaciones. Los ingresos fiscales por derechos de exportación, el valor de las exportaciones y el nivel de actividad interna se movían juntos porque compartían una causa externa, el mercado mundial de nitratos. Un Monte Carlo que sortease de manera independiente la recaudación y el producto de 1919 generaría combinaciones de auge fiscal con depresión exportadora que el sistema no podía producir, y subestimaría la probabilidad de que todo fallara a la vez. La regla general es que **la diversificación ficticia produce tranquilidad ficticia**.

Hay también un uso cívico. En Chile, el riesgo sísmico, la sequía prolongada de la zona central y la dependencia del precio del cobre hacen que buena parte de la discusión pública sobre política sea, o debiera ser, discusión sobre distribuciones de resultados. Una estudiante que aprende aquí a escribir «en uno de cada cinco supuestos razonables el fondo se agota antes de tres años», en lugar de «el fondo dura seis años», ha aprendido algo que sirve fuera de la historia.

## 🛠️ Taller y ejercicios

**Taller: ponle dudas a tu modelo.** Toma el modelo de dos stocks de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md). Antes de correr nada, escribe para tres parámetros tu mínimo, tu máximo y tu valor más plausible, con una frase que justifique cada rango, y guárdalos con fecha. Después adopta el papel de un colega desconfiado y escribe otros rangos que también podrías defender. Propaga ambos juegos con mil corridas, estima los índices de primer orden y compara qué conclusiones aguantan el cambio. Entrega una página: un gráfico, su leyenda honesta y un párrafo titulado «Qué iría a buscar al archivo». Si lo haces con otras personas, pidan a cada una sus rangos por separado antes de conversar; la discrepancia inicial es un dato.

**Ejercicio 1 (básico).** Se estima por simulación que un tesoro se agota antes de cinco años con probabilidad 0,12, usando 400 corridas. Calcula el error de Monte Carlo y el número de corridas necesario para reducirlo a 0,005.

<details>
<summary>Solución</summary>

El error estándar es $\sqrt{0{,}12\cdot 0{,}88/400}\approx 0{,}0162$, algo más de un punto y medio porcentual. Para que sea 0,005 se necesita $n=0{,}12\cdot 0{,}88/0{,}005^2\approx 4.224$ corridas. Obsérvese que dividir el error por unas 3,25 exigió multiplicar el trabajo por unas 10,6.

</details>

**Ejercicio 2 (básico-intermedio).** Una población crece durante 50 años a una tasa constante que puede ser 0,5 % o 1,5 % anual con igual probabilidad. Compara el factor de crecimiento esperado con el factor calculado a la tasa promedio.

<details>
<summary>Solución</summary>

Con 0,5 % el factor es $1{,}005^{50}\approx 1{,}283$ y con 1,5 % es $1{,}015^{50}\approx 2{,}105$. El promedio es 1,694. A la tasa promedio de 1 %, el factor es $1{,}01^{50}\approx 1{,}645$. El resultado esperado supera en un 3 % al calculado en el centro, por la convexidad del crecimiento compuesto en la tasa. Con horizontes más largos la brecha crece.

</details>

**Ejercicio 3 (intermedio).** En el ejemplo trabajado, supón que un hallazgo en el archivo establece que $D$ no puede ser 50 y que 100 y 150 son igualmente probables. Recalcula mediana, promedio y probabilidad de que $Y\le 3$.

<details>
<summary>Solución</summary>

Quedan seis combinaciones equiprobables, con duraciones 3, 2, 6, 4, 9 y 6. Ordenadas: 2, 3, 4, 6, 6, 9. La mediana es 5, el promedio es $30/6=5$ años y la probabilidad de durar tres años o menos es $2/6\approx 0{,}33$. Eliminar el extremo benigno redujo el promedio en más de dos años y elevó la probabilidad de peligro de 0,22 a 0,33. El dato nuevo no hizo más estable al tesoro ni menos: cambió lo que sabemos.

</details>

**Ejercicio 4 (intermedio-avanzado).** Construye un modelo de dos entradas en el que un diagrama de tornado con valores centrales asigne efecto nulo a una entrada que, sin embargo, explica una parte grande de la varianza.

<details>
<summary>Solución</summary>

Basta $Y=X_1X_2$ con $X_1$ y $X_2$ independientes, uniformes entre −1 y 1. Con $X_2$ en su valor central, 0, mover $X_1$ de −1 a 1 no cambia $Y$, y lo mismo al revés: el tornado declara irrelevantes a ambas. Sin embargo, juntas generan toda la varianza de $Y$. Sus índices de primer orden son cero y sus índices totales valen uno. Un ejemplo menos artificial: la severidad de una sequía solo importa fiscalmente si el Estado depende del tributo agrícola.

</details>

**Ejercicio 5 (avanzado).** Un informe ficticio muestra la mediana y la banda 5-95 de mil corridas de un modelo de ciclos y concluye: «la población crece de manera sostenida hasta estabilizarse en torno a 0,65». Explica cómo esa frase puede ser falsa para cada una de las mil corridas y qué gráfico pedirías.

<details>
<summary>Solución</summary>

Si cada corrida oscila con período o fase distintos, la mediana calculada año por año promedia máximos de unas con mínimos de otras. Al comienzo todas suben a la vez, porque comparten condición inicial, y después se desfasan, de modo que la mediana se aplana en torno al valor medio del ciclo aunque ninguna corrida se estabilice. Se pide superponer veinte trayectorias individuales, informar la distribución del período y de la amplitud y calcular la fracción de corridas que converge a un valor constante.

</details>

## ⚠️ Errores frecuentes

**Llamar intervalo de confianza a una banda de simulación.** Son objetos distintos. Escribe «rango central del 90 % de las corridas bajo los supuestos declarados».

**Sortear independientemente lo que está correlacionado.** Infla la sensación de que los riesgos se compensan. Antes de correr, pregúntate qué pares de entradas comparten causa.

**Elegir los rangos mirando el resultado.** Si se estrecha un rango porque los valores extremos producían trayectorias incómodas, la conclusión está incorporada en la entrada. Los rangos se fijan antes y se registran.

**Descartar en silencio las corridas que fallan.** Las combinaciones que producen poblaciones negativas o desbordamientos numéricos suelen concentrarse en una región del espacio de parámetros. Informa cuántas fueron y por qué, y revisa primero el integrador con lo aprendido en [C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md).

**Informar solo el promedio.** Para salidas asimétricas o bimodales, el promedio puede corresponder a una situación que casi nunca ocurre en las corridas.

**Creer que se ha tratado la incertidumbre.** Tras un análisis impecable queda intacta la pregunta de si las ecuaciones son las correctas. La última frase de todo informe de Monte Carlo debería nombrar al menos una estructura rival no explorada.

## ✅ Autoevaluación y rúbrica

El funcionario que leyó «seis años» te llama por teléfono y quiere saber si puede dormir tranquilo. Para contestarle tendrías que tener claro esto:

1. ¿Por qué, con distribuciones simétricas de reservas y déficit, la duración promedio del tesoro supera a la calculada en el centro?
2. ¿Qué se estrecha y qué no se estrecha al pasar de mil a cien mil corridas?
3. ¿Qué pregunta responde el índice de Sobol' de primer orden?
4. ¿Por qué una mediana año por año puede no parecerse a ninguna trayectoria simulada?
5. Da un ejemplo de incertidumbre estructural en un modelo fiscal que ningún sorteo de parámetros revelaría.
6. Escribe la leyenda de un gráfico con mediana y banda 5-95 para el modelo de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md).

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Procedencia de las distribuciones | 25 % | Rangos sin justificar | Cada rango con su fuente o juicio | Desacuerdos registrados y propagados |
| Ejecución reproducible | 20 % | Sin semilla | Semilla y número de corridas informados | Error de Monte Carlo informado |
| Resumen de resultados | 20 % | Solo promedio | Cuantiles y probabilidad relevante | Trayectorias individuales visibles |
| Sensibilidad | 20 % | Ausente | Ordenación de parámetros | Interacciones discutidas |
| Alcance de la conclusión | 15 % | Probabilidades sobre el pasado real | Condicional al modelo | Nombra una estructura rival |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Cada dato dudoso se reemplaza por un rango de valores posibles.
> - El modelo se corre muchas veces y se describe el conjunto de resultados.
> - Cosas que van juntas en la realidad no se sortean por separado.
> - El promedio puede describir una situación que casi nunca ocurre.
> - Ninguna cantidad de corridas te dice si las ecuaciones eran las correctas.
>
> **Si te quedas con una sola idea:** mostrar una sola línea es decir que sabes más de lo que sabes.
>
> 💡 **Tip:** Cada vez que veas una banda en un gráfico, pregúntate qué se sorteó y qué se dejó fijo. Lo fijo es lo que nadie puso en duda.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Metropolis, N., Ulam, S. (1949). *The Monte Carlo method*. Journal of the American Statistical Association. — Presentación original del método. Breve y legible.
- Robert, C. P., Casella, G. (2004). *Monte Carlo Statistical Methods*. Springer. — Referencia estadística general. Consultar los capítulos introductorios.
- Morgan, M. G., Henrion, M. (1990). *Uncertainty: A Guide to Dealing with Uncertainty in Quantitative Risk and Policy Analysis*. Cambridge University Press. — La mejor guía para distinguir tipos de incertidumbre y elicitar distribuciones. Lectura principal para el taller.
- McKay, M. D., Beckman, R. J., Conover, W. J. (1979). *A comparison of three methods for selecting values of input variables in the analysis of output from a computer code*. Technometrics. — Origen del muestreo por hipercubo latino. Leer la definición y la comparación.
- Morris, M. D. (1991). *Factorial sampling plans for preliminary computational experiments*. Technometrics. — Método de efectos elementales para cribar parámetros. Útil con modelos de diez o más entradas.
- Sobol', I. M. (2001). *Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates*. Mathematics and Computers in Simulation. — Índices basados en descomposición de varianza. Lectura técnica.
- Saltelli, A., Ratto, M., Andres, T., et al. (2008). *Global Sensitivity Analysis: The Primer*. Wiley. — Introducción práctica con ejemplos. Empezar por el primer capítulo.
- Saltelli, A., Annoni, P. (2010). *How to avoid a perfunctory sensitivity analysis*. Environmental Modelling & Software. — Por qué variar de uno en uno no basta. Leer entero.
- Savage, S. L. (2009). *The Flaw of Averages: Why We Underestimate Risk in the Face of Uncertainty*. Wiley. — Exposición accesible de los errores de planificar con valores promedio. Buena lectura para estudiantes sin formación matemática.
- Leamer, E. E. (1983). *Let's take the con out of econometrics*. The American Economic Review. — Sobre la incertidumbre de especificación. Leer trasladando cada argumento a la simulación.
- Matsumoto, M., Nishimura, T. (1998). *Mersenne twister: a 623-dimensionally equidistributed uniform pseudo-random number generator*. ACM Transactions on Modeling and Computer Simulation. — El generador detrás del módulo `random` de Python. Lectura opcional.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Series con documentación de fuentes, útiles para asignar incertidumbres diferenciadas. Revisar los apéndices metodológicos.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C052 · No linealidad, bifurcación y caos](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C054 · Calibración e identificabilidad →](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
