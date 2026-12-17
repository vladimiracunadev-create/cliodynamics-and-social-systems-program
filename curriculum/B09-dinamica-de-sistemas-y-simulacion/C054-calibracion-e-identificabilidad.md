<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C053 · Monte Carlo e incertidumbre](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C085 · Depredador-presa y modelos de población y Estado →](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C054 · Calibración e identificabilidad

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la teoría de la identificabilidad y sus diagnósticos están establecidos; la mayoría de los modelos dinámicos de procesos históricos se enfrenta a problemas de identificación que un buen ajuste no resuelve.

![Tres paneles con la misma curva de población sobre los mismos diez censos, atribuida por tres investigadores a la tierra, a los impuestos y a los microbios](../../assets/diagramas/clases/C054.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De ajustar un modelo a los datos, y de la trampa que viene con eso: que la curva calce no significa que los números encontrados sean los verdaderos. La clase enseña a preguntarse si los datos disponibles alcanzaban para conocer cada parámetro.
>
> **Piénsalo así.** Te dicen que un rectángulo tiene 24 metros cuadrados y te piden el largo. Puede ser 6 por 4, 8 por 3 o 12 por 2. Todas las respuestas calzan perfecto con el dato, y el dato no te permite elegir entre ellas.
>
> **Al terminar vas a poder** ajustar un modelo pequeño, comprobar si sus parámetros se podían conocer con esos datos y decir qué se puede afirmar cuando no se podían.
<!-- /intro -->

## 🏛️ Caso de apertura

Tienes una serie **ficticia** de población para una región agraria: diez mediciones, una cada veinte años, a lo largo de la fase de expansión de un ciclo secular. La población se duplicó con creces y la tasa de crecimiento comenzó a declinar hacia el final. Tres investigadores te envían modelos.

La primera sostiene que la región se acercaba a su **capacidad de carga agraria**. Ajusta una logística con tasa intrínseca $r$ y techo $K$, y la curva pasa casi por encima de los diez puntos. Informa que la tierra podía sostener a unos 1,3 millones de personas y concluye que la crisis posterior fue maltusiana.

El segundo sostiene que el freno fue **fiscal**: la presión tributaria creció con la población y redujo la fecundidad. Ajusta un modelo en que la tasa de crecimiento cae linealmente con la carga impositiva por habitante, que a su vez crece linealmente con la población. Su curva pasa por encima de los mismos diez puntos, con el mismo error hasta el tercer decimal. Informa la elasticidad de la fecundidad al impuesto y concluye que la crisis fue de origen estatal.

La tercera sostiene que el freno fue **epidémico**: la mortalidad por enfermedades de densidad aumentó en proporción a la población. Su curva es la misma. Informa un coeficiente de transmisión y concluye que la crisis fue sanitaria.

Antes de seguir, escribe las tres ecuaciones. El primer modelo es $dN/dt=rN(1-N/K)$. El segundo es $dN/dt=N(b-\beta\tau N)$, con $\tau$ la carga por habitante adicional. El tercero es $dN/dt=N(a-\kappa N)$. **Son la misma ecuación**, con los coeficientes rebautizados: todos tienen la forma $dN/dt=c_1N-c_2N^2$. Los datos de población pueden fijar $c_1$ y $c_2$, y no contienen absolutamente ninguna información sobre si $c_2$ es tierra, impuestos o microbios.

Peor aún, el segundo investigador no puede separar $\beta$ de $\tau$: solo su producto aparece en la ecuación. Su «elasticidad al impuesto» depende enteramente del valor de $\tau$ que haya fijado, y podría haber obtenido cualquier otra cifra con el mismo ajuste. Tres historias, tres conclusiones históricas incompatibles, tres gráficos idénticos. Esta clase enseña a ver eso antes de publicar.

## 🎯 Propósito

Lo perturbador del caso es que ninguno de los tres investigadores hizo trampa. Cada uno tenía una historia razonable, la escribió, la ajustó con cuidado y obtuvo una curva preciosa. Si te hubiera llegado solo uno de los tres correos, probablemente lo habrías creído.

Ajustar los parámetros de un modelo hasta que su curva se parezca a la serie se llama calibrar, y es el momento más peligroso del bloque porque es el más satisfactorio. La pregunta que conviene hacerse antes tiene un nombre algo largo, **identificabilidad**, y un contenido muy llano: ¿estos datos podrían haberme dicho que estaba equivocado sobre este número? A veces la respuesta es no por la forma de las ecuaciones, y entonces da igual cuántos censos aparezcan. A veces es no porque la serie es corta, ruidosa o cubre justo la fase en que el parámetro no se nota.

Vas a aprender a descubrirlo a tiempo: dibujando la superficie de error, perfilando un parámetro y escondiéndote a ti mismo los valores verdaderos de una serie sintética para ver si los recuperas. Y vas a ver algo que a un historiador le debería alegrar: con un tesoro ficticio cuya tasa de impuesto podía ser del 5 % o del 40 %, lo que la acota entre márgenes útiles es un libro de gastos y un catastro. Saber qué no está identificado es, muchas veces, saber qué legajo pedir.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formular** un problema de calibración: parámetros libres, función de pérdida, datos y rango admisible.
2. **Distinguir** no identificabilidad estructural, no identificabilidad práctica y discrepancia del modelo.
3. **Demostrar** analíticamente la no identificabilidad de una combinación de parámetros en modelos simples.
4. **Construir** una superficie de error y un perfil por parámetro, e interpretar valles y mesetas.
5. **Ejecutar** una prueba de recuperación de parámetros con datos sintéticos antes de tocar datos reales.
6. **Evaluar** un modelo calibrado fuera de muestra y contra un rival más simple.
7. **Redactar** conclusiones sobre combinaciones identificadas y parámetros no identificados.

**Prerrequisitos:** regresión y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)), integración numérica ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)), Monte Carlo ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)). Es afín la inferencia bayesiana para datos escasos ([C077](../B04-estadistica-y-causalidad/C077-inferencia-bayesiana-para-datos-historicos-escasos.md)).

## 🧩 Conceptos clave

**Calibración.** Es elegir los valores de los parámetros para que la salida del modelo se parezca a lo observado. En términos concretos, se define una función de pérdida $L(\theta)$, por ejemplo la suma de los errores al cuadrado, y se busca el $\theta$ que la hace mínima dentro de un rango declarado de antemano. Si un parámetro se toma de la literatura sin ajustarlo a tus datos, no lo calibraste: lo fijaste, y hay que informarlo aparte.

**Identificabilidad estructural.** Un parámetro es estructuralmente identificable si valores distintos suyos producen salidas distintas, suponiendo datos perfectos y continuos. Dicho al revés: si dos juegos de parámetros dan exactamente la misma curva, ningún dato, por bueno que sea, podrá decidir entre ellos. Es una propiedad de las ecuaciones, no de cuántas observaciones tengas, y se formuló para sistemas dinámicos con Bellman y Åström (Bellman y Åström, 1970). No hay que confundirla con un parámetro mal estimado porque solo hay cinco observaciones; ese puede ser perfectamente identificable, y su problema es práctico.

**Identificabilidad práctica.** Es la posibilidad de encerrar un parámetro en un intervalo útil con los datos que de verdad se tienen: su cantidad, su precisión y la fase de la dinámica que cubren. Se reconoce mirando el perfil de la pérdida: si sube por encima de un umbral declarado a ambos lados del óptimo, el parámetro está acotado. El hecho de que un optimizador entregue un número con seis decimales no dice nada de esto.

**Equifinalidad.** Es la situación en que muchos conjuntos de parámetros, o muchos modelos distintos, reproducen los datos de manera aceptable. El término lo reivindicó en hidrología Keith Beven como la condición normal de la modelación ambiental (Beven, 2006). Se constata cuando el conjunto de configuraciones con pérdida bajo un umbral de aceptación resulta extenso. Dos ajustes que se ven parecidos pero difieren mucho en pérdida no son equifinales; lo son los que empatan de verdad.

**Perfil de un parámetro.** Es la curva que, para cada valor fijado de un parámetro, entrega la menor pérdida que se puede alcanzar reoptimizando todos los demás: $P(\theta_i)=\min_{\theta_{-i}}L(\theta_i,\theta_{-i})$. La diferencia con un simple corte es decisiva. En un corte se mueve el parámetro y se dejan los demás clavados en su óptimo; eso suele dar una curva mucho más estrecha y exagera la precisión, porque no deja que los otros parámetros compensen.

**Discrepancia del modelo.** Es la diferencia sistemática entre el proceso real y el mejor ajuste que cabe dentro de la familia de modelos elegida. Se nota en residuos con estructura (patrones, tendencias, ondas) que no desaparecen por más que se reoptimice. No es lo mismo que el error aleatorio de medición de un censo: ese se promedia, la discrepancia no.

## 📖 Desarrollo

### Qué se hace exactamente al calibrar

Sea $y_1,\dots,y_T$ la serie observada y $f(t;\theta)$ la salida del modelo con parámetros $\theta$. La pérdida más común es

$$
L(\theta)=\sum_{t=1}^{T}w_t\,\big(y_t-f(t;\theta)\big)^2,
$$

donde los pesos $w_t$ expresan cuánto se confía en cada observación. Tres decisiones se esconden en esa línea. La primera es la **escala**: minimizar errores en habitantes da todo el peso a los siglos populosos, y minimizar errores en el logaritmo de los habitantes trata por igual errores porcentuales. La segunda son los **pesos**: una cifra de un padrón minucioso y una reconstrucción a partir de cerámica no merecen lo mismo ([C074](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md)). La tercera es la **variable observada**: un modelo de dos variables calibrado solo contra una de ellas deja la otra libre para hacer lo que sea necesario, incluido lo absurdo.

El algoritmo de minimización es el menor de los problemas. Con dos o tres parámetros, una búsqueda en grilla seguida de refinamiento es suficiente, transparente y tiene la ventaja de mostrar la superficie entera. Los optimizadores sofisticados son útiles con más dimensiones y peligrosos cuando entregan un punto sin mostrar el valle en que está.

### No identificabilidad estructural: cuando la culpa es de las ecuaciones

El caso de apertura contiene las dos formas elementales. La primera es el **producto inseparable**: si dos parámetros solo aparecen multiplicados, como $\beta\tau$, ningún dato sobre la salida puede separarlos. La segunda es la **reparametrización entre teorías**: dos modelos con historias distintas pueden ser la misma familia de ecuaciones.

El diagnóstico analítico consiste en reescribir el modelo con el menor número posible de combinaciones de parámetros. Adimensionalizar ayuda. En la logística, medir la población en unidades de $K$ y el tiempo en unidades de $1/r$ elimina ambos parámetros de la ecuación, lo que muestra que la forma de la curva no tiene información sobre nada más que dos escalas.

Cuando el modelo es más complejo, un diagnóstico numérico aproximado consiste en perturbar cada parámetro, registrar cómo cambia la salida en todos los tiempos observados y comprobar si el efecto de uno puede imitarse con una combinación de los efectos de los otros. Si puede, hay una dirección en el espacio de parámetros por la que se puede caminar sin que los datos lo noten.

### No identificabilidad práctica: cuando la culpa es de los datos

Un parámetro puede ser identificable en principio e inalcanzable en la práctica. El ejemplo canónico es el techo $K$ de una logística observada solo en su fase temprana. Mientras $N\ll K$, la curva es casi exponencial y cualquier $K$ suficientemente grande ajusta igual. **La información sobre un parámetro está concentrada en las regiones de la trayectoria donde ese parámetro actúa.** Para conocer el techo hay que ver el frenado.

Para un historiador esto tiene consecuencias de diseño. Una serie de doscientos años de expansión puede decir mucho sobre la tasa de crecimiento y nada sobre el mecanismo de la crisis. Veinte años de datos buenos alrededor del punto de giro pueden valer más que dos siglos de datos buenos antes de él.

Andreas Raue y colaboradores sistematizaron el uso del perfil de verosimilitud para diagnosticar ambos tipos de problema en modelos dinámicos parcialmente observados (Raue et al., 2009). La lectura es visual: un perfil completamente plano sugiere no identificabilidad estructural; uno que sube por un lado y se aplana por el otro sugiere no identificabilidad práctica, con una cota en una sola dirección; uno en forma de valle con dos paredes indica un parámetro acotado.

El fenómeno es general. Ryan Gutenkunst y colaboradores examinaron una colección de modelos de biología de sistemas y encontraron de manera sistemática que unas pocas combinaciones de parámetros estaban bien determinadas y la mayoría de las direcciones estaba muy mal determinada, una propiedad que llamaron *sloppiness* (Gutenkunst et al., 2007). No hay razón para esperar que los modelos cliodinámicos, con menos datos, estén mejor.

### Discrepancia: cuando la culpa es del modelo

Hay un tercer problema, más insidioso. Si el modelo está mal especificado, la calibración no falla de manera visible: los parámetros se deforman para absorber lo que falta. Si hubo una epidemia que el modelo no contiene, la tasa de crecimiento calibrada bajará para compensarla, y alguien la interpretará como baja fecundidad.

Marc Kennedy y Anthony O'Hagan propusieron incluir explícitamente un término de discrepancia en la calibración bayesiana de modelos computacionales (Kennedy y O'Hagan, 2001), y Jenný Brynjarsdóttir y O'Hagan mostraron después que, sin información previa sobre la forma de esa discrepancia, los valores de parámetros físicos pueden estimarse con sesgo y con una confianza injustificada (Brynjarsdóttir y O'Hagan, 2014). La moraleja para esta clase es directa: **un parámetro calibrado hereda el significado de su nombre solo en la medida en que el modelo sea correcto**. George Box lo había dicho en términos generales: todos los modelos son aproximaciones y la tarea es saber qué errores importan (Box, 1976).

### La prueba de recuperación

Existe una prueba barata que debería preceder a toda calibración con datos reales. Se eligen parámetros conocidos, se simula el modelo, se añade ruido y se muestrea la salida con la misma frecuencia, duración y precisión que la serie histórica. Después se calibra el modelo contra esos datos sintéticos como si no se conociera la verdad. Se repite con muchas realizaciones del ruido. Si el procedimiento no recupera los parámetros con los que se generaron los datos, **no hay ninguna razón para creer lo que diga sobre los datos reales**.

La prueba tiene que ver con la suficiencia de los datos y del método, y es ciega a la discrepancia, porque los datos sintéticos fueron generados por el propio modelo. Superarla es necesario y dista de ser suficiente. Simon Wood mostró, además, que con dinámicas no lineales y ruidosas la comparación punto a punto entre trayectorias puede fallar por completo y propuso ajustar contra estadísticos resumen de la conducta, como autocorrelaciones (Wood, 2010); es una advertencia pertinente para modelos con ciclos, donde un pequeño error de fase produce errores puntuales enormes.

### El protocolo completo

```mermaid
flowchart TD
    A[Modelo y datos] --> B[Reducir a combinaciones mínimas de parámetros]
    B --> C{"¿Hay productos o reparametrizaciones?"}
    C -->|Sí| D[Fijar con evidencia externa o informar la combinación]
    C -->|No| E[Prueba de recuperación con datos sintéticos]
    D --> E
    E --> F{"¿Se recuperan los parámetros?"}
    F -->|No| G["No calibrar: cambiar datos, modelo o pregunta"]
    F -->|Sí| H[Calibrar y calcular perfiles]
    H --> I[Examinar residuos]
    I --> J{"¿Residuos con estructura?"}
    J -->|Sí| K["Discrepancia: revisar estructura"]
    J -->|No| L[Validar fuera de muestra contra un rival simple]
    L --> M["Informar intervalos, combinaciones y límites"]
```

### Validar fuera de muestra, y contra quién

El error dentro de muestra premia la flexibilidad. La comprobación mínima consiste en calibrar con una parte de la serie y evaluar con otra, respetando el orden temporal: se ajusta con el pasado y se evalúa con lo que vino después. Y la comparación debe incluir un rival humilde: persistencia, tendencia lineal o logaritmo lineal. Un modelo estructural de seis parámetros que no predice mejor que una recta puede seguir siendo útil para pensar, y no puede invocar su ajuste como evidencia del mecanismo.

Peter Turchin y Sergey Nefedov, en *Secular Cycles*, son relativamente explícitos sobre este punto de diseño: su contraste se apoya en que varias series independientes —población, precios, salarios, indicadores de competencia entre élites, inestabilidad— se comporten conjuntamente como la teoría predice (Turchin y Nefedov, 2009). Esa estrategia de **múltiples salidas** es la respuesta correcta a la equifinalidad. Los tres investigadores del caso de apertura no pueden separarse con la serie de población y pueden separarse con series de tierra cultivada, de recaudación por habitante y de mortalidad por causa.

### Qué escribir cuando no se puede identificar

No identificable no significa inútil. Hay cuatro conclusiones legítimas. La primera es informar la **combinación identificada**: «los datos fijan el producto $\beta\tau$ entre tales valores». La segunda es informar una **cota en una dirección**: «el techo demográfico no era inferior a un millón». La tercera es informar una **predicción robusta**: si todas las configuraciones aceptables coinciden en que el crecimiento se detiene antes de cierta fecha, esa afirmación puede hacerse aunque ningún parámetro esté fijado. La cuarta es informar un **plan de medición**: qué serie adicional rompería el empate. Lo que no es legítimo es escoger un punto del valle y narrarlo.

## 🧮 Ejemplo trabajado

![Intervalos de la tasa impositiva compatible con el tesoro ficticio: cualquiera con la serie sola, 10 a 14 % con gasto y catastro, 9,3 a 15 % si se admite duda en el gasto](../../assets/diagramas/clases/C054-ejemplo.svg)

Tomemos un caso **ficticio** que se resuelve con lápiz. Un historiador tiene la serie de reservas de un tesoro en cinco años consecutivos, en miles de pesos: 1.000, 1.120, 1.240, 1.360, 1.480. Su modelo dice que cada año entra la recaudación, igual a la tasa impositiva $\tau$ por la base imponible $B$, y sale un gasto fijo $G$:

$$
S_{t+1}=S_t+\tau B-G.
$$

Quiere estimar la tasa impositiva efectiva, que es el dato que le interesa para su argumento sobre presión fiscal.

**Paso 1. Qué dicen los datos.** Los incrementos anuales son 120, 120, 120 y 120. El ajuste perfecto exige

$$
\tau B-G=120.
$$

**Paso 2. Cuántas soluciones hay.** Una ecuación, tres incógnitas. Algunas soluciones exactas:

| $\tau$ | $B$ (miles) | $G$ (miles) | $\tau B-G$ | Error de ajuste |
|---|---|---|---|---|
| 0,05 | 8.000 | 280 | 120 | 0 |
| 0,10 | 5.000 | 380 | 120 | 0 |
| 0,20 | 2.100 | 300 | 120 | 0 |
| 0,40 | 1.050 | 300 | 120 | 0 |

La presión fiscal podría ser del 5 % o del 40 %. El ajuste es perfecto en todos los casos.

**Paso 3. El perfil de $\tau$.** Para cada valor de $\tau$ entre 0 y 1 podemos elegir $B$ y $G$ que den error cero. El perfil es idénticamente nulo: **$\tau$ no es estructuralmente identificable**. Ningún alargamiento de la serie de reservas cambiará esto.

**Paso 4. Añadir evidencia sobre el gasto.** El historiador encuentra un libro de data que establece $G=300$ con seguridad razonable. Ahora $\tau B=420$. Ha identificado la recaudación, 420 mil pesos, y sigue sin identificar la tasa: 5 % sobre 8,4 millones o 20 % sobre 2,1 millones.

**Paso 5. Añadir evidencia sobre la base.** Un catastro sitúa la base imponible entre 3.000 y 4.200 miles. Entonces

$$
\tau=\frac{420}{B}\in\left[\frac{420}{4200},\;\frac{420}{3000}\right]=[0{,}10;\;0{,}14].
$$

La tasa queda acotada entre el 10 % y el 14 %. Obsérvese de dónde vino la información: **ni un dígito provino de mejorar el ajuste**. Provino de dos fuentes externas a la serie.

**Paso 6. Propagar la incertidumbre del libro de data.** Si el gasto no es exactamente 300 sino que está entre 270 y 330, la recaudación está entre 390 y 450, y la tasa entre $390/4200\approx 0{,}093$ y $450/3000=0{,}150$. El intervalo se ensancha a 9,3-15 %.

**Paso 7. Comprobar la discrepancia.** Cuatro incrementos idénticos deberían inquietar. Una recaudación colonial o republicana fluctúa con cosechas y precios. Antes de interpretar nada, hay que preguntar si la serie fue observada o si alguien la interpoló entre 1.000 y 1.480. Si fue interpolada, hay **dos** observaciones y no cinco, y la constancia del gasto, que parecía confirmada, no ha sido puesta a prueba.

**Paso 8. Redactar.** «La serie de reservas identifica únicamente el saldo anual, 120 mil pesos. Combinada con un gasto de 270-330 mil según el libro de data y una base de 3,0-4,2 millones según el catastro, es compatible con una tasa impositiva efectiva de entre 9,3 % y 15 %. La serie no permite contrastar el supuesto de tasa constante.»

## 💻 Práctica en código

El laboratorio hace una prueba de recuperación sobre la logística. Genera datos **sintéticos** con $r$ y $K$ conocidos, los observa en dos ventanas distintas —solo la fase temprana, o la trayectoria con frenado— y calcula el perfil de $K$ en cada caso. Solo biblioteca estándar.

```python
import math
import random

def logistica(t, r, K, n0=50.0):
    return K / (1 + (K / n0 - 1) * math.exp(-r * t))

R_REAL, K_REAL = 0.030, 1000.0

def observar(tiempos, semilla, cv=0.03):
    rng = random.Random(semilla)
    return [logistica(t, R_REAL, K_REAL) * math.exp(rng.gauss(0, cv)) for t in tiempos]

def perdida(tiempos, datos, r, K):
    return sum((math.log(y) - math.log(logistica(t, r, K))) ** 2
               for t, y in zip(tiempos, datos))

rs = [0.020 + 0.0002 * i for i in range(101)]
Ks = [300 * 1.04 ** i for i in range(90)]

def perfil(tiempos, datos):
    return [(K, min(perdida(tiempos, datos, r, K) for r in rs)) for K in Ks]

def informar(nombre, tiempos):
    datos = observar(tiempos, semilla=54)
    p = perfil(tiempos, datos)
    K_opt, L_opt = min(p, key=lambda x: x[1])
    umbral = L_opt + 3.84 * 0.03 ** 2
    dentro = [K for K, L in p if L <= umbral]
    techo = max(dentro)
    abierto = "  (tope de la grilla: sin cota superior)" if techo == Ks[-1] else ""
    print(f"{nombre}")
    print(f"  K optimo: {K_opt:7.0f}   intervalo de perfil: {min(dentro):6.0f} a {techo:6.0f}{abierto}")

temprana = [4 * i for i in range(16)]      # 0 a 60: antes del frenado
completa = [12 * i for i in range(16)]     # 0 a 180: incluye el frenado
print(f"verdad: r = {R_REAL}, K = {K_REAL:.0f}\n")
informar("16 observaciones, fase temprana", temprana)
informar("16 observaciones, con frenado", completa)

print("\nrecuperacion de K en 12 realizaciones del ruido")
for nombre, ts in (("temprana", temprana), ("con frenado", completa)):
    estimados = []
    for s in range(12):
        d = observar(ts, semilla=100 + s)
        estimados.append(min(perfil(ts, d), key=lambda x: x[1])[0])
    print(f"  {nombre:12s} minimo {min(estimados):7.0f}   maximo {max(estimados):7.0f}")
```

Los dos conjuntos tienen el mismo número de observaciones y el mismo ruido. Lo único que cambia es la ventana. Con la fase temprana, el intervalo de perfil para el techo es muy ancho y los óptimos saltan de una realización del ruido a otra: dos historiadores con dos copias igualmente buenas del mismo archivo habrían informado capacidades de carga muy distintas. Con datos que incluyen el frenado, el intervalo se reduce a unos pocos puntos porcentuales en torno al valor verdadero; como la grilla avanza en saltos del 4 %, el propio valor verdadero puede quedar justo en el borde o apenas fuera. El umbral usado, 3,84 veces la varianza del error, es el habitual para un intervalo aproximado del 95 % con un parámetro cuando la varianza se conoce, como aquí.

Extensiones. Primera: cuadruplica el número de observaciones en la ventana temprana y compara con la ganancia de desplazar la ventana. Segunda: genera los datos con una logística que sufre una caída del 20 % en el año 90, calibra la logística simple y observa qué les ocurre a $r$ y a $K$; es la discrepancia en acción. Tercera: añade un tercer parámetro, la población inicial `n0`, déjalo libre y mira cuánto se ensanchan los perfiles.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es que un buen ajuste dentro de la muestra no identifica ni los parámetros ni el mecanismo. La prueba es analítica, como en el caso de apertura, y se reproduce numéricamente al instante. Igual de firme es que la información sobre un parámetro depende de qué fase de la dinámica se observe.

Con menos seguridad se puede decir que combinar perfiles, pruebas de recuperación y validación fuera de muestra mejora la fiabilidad de las conclusiones. Es práctica recomendada en varios campos de la modelación y tiene justificación sólida, pero su eficacia específica en historia cuantitativa no ha sido evaluada de manera sistemática.

Se discute cómo tratar la equifinalidad. La posición asociada a Beven acepta conjuntos de modelos «conductualmente aceptables», con umbrales definidos por quien analiza. Desde la estadística bayesiana se le reprocha que carece de una función de verosimilitud coherente, y desde el otro lado se responde que una verosimilitud formal bajo un modelo mal especificado produce intervalos falsamente estrechos. Lo importante, para quien estudia esto, es poder explicar las dos objeciones.

Donde falta apoyo es en la interpretación causal de parámetros calibrados sobre una sola serie agregada histórica: reparametrización entre teorías, discrepancia y series cortas se suman para dejarla sin sustento suficiente en la mayoría de los casos. Pero cuidado con el error inverso. Que un parámetro no sea identificable no refuta el modelo, que puede ser verdadero y simplemente no contrastable con esos datos; y tampoco significa que todo parámetro deba estimarse, porque fijar algunos con evidencia independiente suele ser la mejor decisión disponible, siempre que se informe.

## 🌎 Desde Chile y América Latina

La historia fiscal y demográfica latinoamericana está llena de situaciones que reproducen el ejemplo trabajado. Las cajas reales coloniales llevaron contabilidad de cargo y data que permite reconstruir ingresos y gastos por ramos, mientras que la base imponible —cuántas personas tributaban efectivamente, cuánta plata se extraía de verdad— se conoce mucho peor. La consecuencia es estructural: **la recaudación puede estar razonablemente identificada y la presión fiscal no**. Cualquier argumento que pase de «la recaudación subió» a «la presión subió» ha cruzado, sin decirlo, el paso 4 del ejemplo.

El caso de [B02](../B02-fuentes-historia-y-datos/README.md), la reconstrucción de población y tributo en los Andes centrales entre fuentes coloniales, es el ejemplo mayor. Una caída en el número de tributarios registrados puede reflejar mortalidad, huida hacia categorías exentas, migración o negociación local de los padrones. Un modelo demográfico calibrado contra el número de tributarios atribuirá a la mortalidad todo lo que no tenga otro lugar adonde ir. La respuesta es la de las múltiples salidas: registros parroquiales donde existan, visitas, composición por edad y sexo de los padrones, pleitos por categoría tributaria.

En Chile hay un caso de manual para la discrepancia. La población registrada por los censos del siglo XIX y comienzos del XX combina crecimiento demográfico, cambios de cobertura y **cambios de territorio**: la incorporación de Tarapacá y Antofagasta tras la Guerra del Pacífico y la ocupación de la Araucanía. Calibrar una logística contra la serie nacional sin tratar esos saltos produce una tasa de crecimiento inflada y un techo sin significado. Las series de Díaz, Lüders y Wagner documentan criterios que permiten empezar a separar esos componentes (Díaz et al., 2016).

Hay, por último, una cuestión de economía de la investigación. Con presupuestos modestos, la prueba de recuperación es la herramienta más rentable de esta clase: antes de financiar un año de digitalización de libros de caja, un grupo puede simular en una tarde qué parámetros podría estimar con la serie que obtendría. Si la respuesta es «ninguno de los que me interesan», ha ahorrado un año, y quizá ha descubierto qué otro fondo documental debía pedir.

## 🛠️ Taller y ejercicios

**Taller: recupera antes de calibrar.** Toma el modelo de dos variables de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) o de [C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md) e imagina una fuente **ficticia** bastante típica: doce observaciones de una sola variable, una cada diez años, con un 10 % de error. Fabrica tú los datos con parámetros conocidos. Reduce el modelo a sus combinaciones mínimas de parámetros, intenta recuperarlos con veinte realizaciones del ruido y dibuja el perfil del que más te interese históricamente. Luego elige una observación adicional y comprueba con otra simulación si de verdad lo estrecha. Escribe el párrafo de conclusiones y reléelo como árbitro hostil, buscando una frase que afirme más de lo que el perfil permite. Si lo haces con otras personas, intercambien series sin revelar los parámetros.

**Ejercicio 1 (básico).** En el modelo $dx/dt=-(a+b)x$ con $x$ observado sin error, ¿qué es identificable? ¿Cambia algo si además se observa, por separado, el flujo de salida $ax$?

<details>
<summary>Solución</summary>

Solo es identificable la suma $a+b$, porque la trayectoria es $x_0e^{-(a+b)t}$. Cualquier par con la misma suma produce exactamente la misma curva. Si además se observa el flujo $ax$ y se conoce $x$, el cociente da $a$, y por diferencia se obtiene $b$. Es el caso de una guarnición que pierde efectivos por deserción y por muerte: con la dotación sola no se separan, y con un registro de desertores sí.

</details>

**Ejercicio 2 (básico-intermedio).** Muestra que la logística $dN/dt=rN(1-N/K)$ y el modelo $dN/dt=N(a-\kappa N)$ son equivalentes y da la correspondencia entre parámetros.

<details>
<summary>Solución</summary>

Desarrollando la primera se obtiene $rN-(r/K)N^2$, y la segunda es $aN-\kappa N^2$. Coinciden con $a=r$ y $\kappa=r/K$, o en sentido inverso $r=a$ y $K=a/\kappa$. Ambas tienen dos parámetros identificables. La elección entre interpretar el freno como techo de tierras o como mortalidad dependiente de la densidad no puede hacerse con la serie de $N$.

</details>

**Ejercicio 3 (intermedio).** En el ejemplo trabajado, un investigador propone fijar $\tau=0{,}10$ «porque era el diezmo» y estimar $B$. Con $G=300$, ¿qué obtiene? ¿Qué riesgo corre su conclusión de que «la base imponible era de 4,2 millones»?

<details>
<summary>Solución</summary>

Obtiene $B=420/0{,}10=4.200$ miles. El riesgo es que toda la conclusión sobre $B$ es el supuesto sobre $\tau$ leído al revés: si la tasa efectiva, descontadas exenciones, evasión y costos de cobro, fue del 7 %, la misma serie da $B=6.000$ miles. Fijar un parámetro es legítimo, pero entonces hay que informar la sensibilidad de lo estimado a ese valor y no presentar $B$ como hallazgo de los datos.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un modelo ficticio de ciclos se calibra minimizando errores año por año y obtiene mejor ajuste con amplitud casi nula, aunque los datos oscilan claramente. Explica por qué y propón una función de pérdida mejor.

<details>
<summary>Solución</summary>

Si el período o la fase del modelo difieren un poco de los datos, una oscilación de amplitud correcta acaba en contrafase y produce errores puntuales mayores que una línea plana en la media: el criterio premia no oscilar. Una alternativa es comparar estadísticos de la conducta, como período dominante, amplitud, autocorrelación a distintos retrasos y asimetría entre ascensos y descensos, ponderados por su incertidumbre. Otra es incluir la fase inicial como parámetro y evaluar por tramos. En ambos casos conviene repetir la prueba de recuperación con la nueva pérdida.

</details>

**Ejercicio 5 (avanzado).** Diseña un conjunto mínimo de tres series observables que permita discriminar entre los tres investigadores del caso de apertura, e indica qué predice cada teoría para cada serie durante la fase de frenado.

<details>
<summary>Solución</summary>

Series: superficie cultivada o renta de la tierra, carga tributaria por habitante y mortalidad por enfermedades infecciosas. La teoría agraria predice agotamiento de la expansión de cultivos y renta creciente, sin exigir cambios en la carga por habitante. La fiscal predice carga por habitante creciente antes y durante la caída de la fecundidad, incluso con tierra disponible. La epidémica predice aumento de la mortalidad infecciosa, mayor en zonas densas, con fecundidad relativamente estable. Las tres pueden operar a la vez, de modo que el resultado razonable puede ser una ponderación. Y cada serie trae su propio modelo de medición: la mortalidad por causa anterior a la medicina moderna es particularmente difícil.

</details>

## ⚠️ Errores frecuentes

**Mostrar el ajuste como prueba del mecanismo.** El gráfico de datos y curva superpuestos informa que la familia de ecuaciones es suficientemente flexible. No informa que la historia asociada a esas ecuaciones sea cierta.

**Informar el óptimo sin el perfil.** Un punto sin la forma del valle que lo rodea puede ser una elección arbitraria del optimizador dentro de una región enorme.

**Confundir corte con perfil.** Variar un parámetro con los demás clavados en su óptimo produce intervalos estrechos y engañosos cuando los parámetros se compensan entre sí.

**Calibrar contra datos interpolados.** Los puntos inventados entre dos censos cuentan como observaciones para el algoritmo y multiplican artificialmente la precisión.

**Ajustar la estructura hasta que ajuste la serie.** Añadir un término tras mirar los residuos es legítimo como exploración. Evaluar después el modelo con los mismos datos es circular; se necesita una serie o un período que no haya participado.

**Heredar el nombre del parámetro.** Llamar «presión fiscal» a un coeficiente de freno cuadrático convierte una etiqueta en un hallazgo. Si ninguna serie fiscal entró en la calibración, ninguna conclusión fiscal puede salir.

## ✅ Autoevaluación y rúbrica

Un amigo te muestra, muy contento, una curva simulada que pasa por encima de todos sus puntos. Antes de felicitarlo, asegúrate de que podrías resolver esto:

1. ¿Por qué los tres modelos del caso de apertura producen exactamente la misma curva?
2. Distingue no identificabilidad estructural y práctica, con un ejemplo de cada una y el remedio correspondiente.
3. ¿Qué forma tiene el perfil de un parámetro que solo está acotado por debajo, y qué frase se puede escribir con él?
4. ¿Qué detecta una prueba de recuperación y qué no puede detectar?
5. En el ejemplo trabajado, ¿de dónde provino la información que acotó la tasa impositiva?
6. ¿Por qué comparar contra una tendencia simple fuera de muestra?

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reducción de parámetros | 20 % | No se intenta | Combinaciones mínimas correctas | Adimensionalización explicada |
| Prueba de recuperación | 30 % | Ausente | Veinte realizaciones informadas | Identifica en qué condiciones falla |
| Perfil | 20 % | Solo un óptimo o un corte | Perfil correcto con umbral declarado | Interpretación de su forma |
| Valor de nueva evidencia | 15 % | Genérico | Propone una serie concreta | Comprueba la mejora por simulación |
| Redacción | 15 % | Narra un punto del valle | Informa combinaciones y cotas | Incluye predicción robusta y plan de medición |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Calibrar es buscar los valores con que el modelo se parece más a lo observado.
> - Identificar es poder distinguir un valor de otro con los datos que hay.
> - A veces no se puede por cómo están escritas las ecuaciones; otras, porque faltan datos.
> - Una buena prueba es inventar datos con la respuesta conocida y ver si la recuperas.
> - Un parámetro no mide la presión fiscal solo porque le pusiste ese nombre.
>
> **Si te quedas con una sola idea:** que la curva calce no quiere decir que hayas descubierto algo.
>
> 💡 **Tip:** Ten presente el rectángulo cuando llegues a la superficie de error: un valle largo y plano es exactamente ese problema.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bellman, R., Åström, K. J. (1970). *On structural identifiability*. Mathematical Biosciences. — Formulación clásica del concepto. Leer los ejemplos iniciales.
- Raue, A., Kreutz, C., Maiwald, T., et al. (2009). *Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood*. Bioinformatics. — El uso de perfiles para diagnosticar ambos tipos de problema. Leer mirando primero las figuras.
- Gutenkunst, R. N., Waterfall, J. J., Casey, F. P., et al. (2007). *Universally sloppy parameter sensitivities in systems biology models*. PLoS Computational Biology. — Evidencia de que la mala determinación de parámetros es la norma en modelos dinámicos. Leer la introducción y la discusión.
- Beven, K. (2006). *A manifesto for the equifinality thesis*. Journal of Hydrology. — Defensa de la equifinalidad como condición normal. Leer junto con sus críticas en mente.
- Kennedy, M. C., O'Hagan, A. (2001). *Bayesian calibration of computer models*. Journal of the Royal Statistical Society: Series B. — Marco para calibrar con término de discrepancia. Lectura técnica.
- Brynjarsdóttir, J., O'Hagan, A. (2014). *Learning about physical parameters: the importance of model discrepancy*. Inverse Problems. — Muestra cómo la discrepancia sesga los parámetros. El ejemplo introductorio es accesible.
- Box, G. E. P. (1976). *Science and statistics*. Journal of the American Statistical Association. — Ensayo sobre modelos, errores e iteración científica. Leer entero.
- Wood, S. N. (2010). *Statistical inference for noisy nonlinear ecological dynamic systems*. Nature. — Por qué ajustar punto a punto falla con dinámicas no lineales ruidosas. Pertinente para modelos de ciclos.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Contraste de la teoría con múltiples series por caso. Leer el capítulo de planteamiento y un caso completo.
- Turchin, P. (2003). *Historical Dynamics: Why States Rise and Fall*. Princeton University Press. — Modelos dinámicos de Estados y su confrontación con datos. Útil para elegir un modelo del taller.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Series chilenas con documentación de cambios de cobertura y territorio. Consultar antes de calibrar contra cualquier serie nacional.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C053 · Monte Carlo e incertidumbre](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C085 · Depredador-presa y modelos de población y Estado →](../B09-dinamica-de-sistemas-y-simulacion/C085-depredador-presa-y-modelos-de-poblacion-y-estado.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
