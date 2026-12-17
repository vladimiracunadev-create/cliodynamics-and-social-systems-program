<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C014 · Crecimiento exponencial](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C016 · Normalización e índices →](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C015 · Funciones logísticas y límites

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Inicial-intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la función logística y su análisis de equilibrios son matemática establecida; la existencia de un techo fijo y estimable en una sociedad concreta es una hipótesis mucho más débil.

![Arriba, una curva logística esquemática que se aplana bajo un techo K; abajo, la velocidad de crecimiento en forma de colina, máxima cuando la población llega a la mitad del techo.](../../assets/diagramas/clases/C015.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué pasa cuando el crecimiento se topa con un techo: parte lento, acelera y después se frena. Esa forma de S se llama curva logística. La clase enseña a reconocerla y, sobre todo, a no creerle demasiado al techo que uno calcula.
>
> **Piénsalo así.** Piensa en cómo se corre la voz de una serie nueva en tu curso. Primero la ven tres, después todos se la recomiendan, y al final se frena porque ya casi no queda nadie a quien contarle.
>
> **Al terminar vas a poder** explicar la curva en S, distinguirla del crecimiento exponencial y decir cuánta incertidumbre tiene un techo estimado.
<!-- /intro -->

## 🏛️ Caso de apertura

El archivo municipal de Puerto Ejemplo —ciudad **ficticia**, con datos inventados para este bloque— conserva cinco informes técnicos sobre la misma pregunta: ¿cuánta gente llegará a vivir aquí? Los firman cinco ingenieros de cinco generaciones. Todos usaron la curva logística y el mismo procedimiento: tomar los tres censos más convenientes, separados por cincuenta años, y calcular el techo implícito.

El primero, escrito en 1925 con los censos de 1825, 1875 y 1925, concluye que el método «no da resultado». En rigor, da un techo de unos **menos 137.000 habitantes**. El ingeniero atribuyó el absurdo a un error de imprenta en sus tablas y archivó el cálculo.

El segundo, de 1950, usa 1850, 1900 y 1950, y obtiene un techo de unos **411.000** habitantes. Recomienda reservar suelo urbano hasta la línea de cerros orientales.

El tercero, de 1975, con 1875, 1925 y 1975, obtiene unos **309.000** y acusa a su antecesor de imprudencia.

El cuarto, de 2000, con 1900, 1950 y 2000, obtiene unos **299.000** y celebra la convergencia de la estimación.

El quinto, de 2025, con 1925, 1975 y 2025, obtiene unos **283.000**, cuando la ciudad tiene ya 272.000 habitantes, y escribe que la saturación está prácticamente consumada.

Es la misma ciudad, el mismo método y, en gran parte, los mismos censos. El techo pasó de no existir a valer 411.000 y luego a bajar paso a paso. Hay dos lecturas posibles. Según la primera, el techo siempre estuvo ahí y los ingenieros lo fueron estimando cada vez mejor a medida que llegaban datos informativos. Según la segunda, no había ningún techo que descubrir: la ciudad dejó de crecer por una combinación de caída de la fecundidad, emigración y pérdida de funciones portuarias, y la logística se limitó a llamar $K$ al nivel en que eso ocurrió.

Antes de seguir, decide cuál de las dos lecturas te parece más plausible y escribe **qué observación futura las distinguiría**. Si no se te ocurre ninguna, ese es ya un hallazgo sobre el modelo.

## 🎯 Propósito

Los cinco ingenieros del caso no se equivocaron al hacer las cuentas. Lo que hicieron, sin decirlo, fue tomar una historia que ya conocemos de la clase anterior (la tasa de crecimiento de Puerto Ejemplo subió, alcanzó un máximo y cayó casi a cero, algo que ninguna exponencial puede describir) y taparla con la hipótesis más barata que existe: que hay un techo, y que el crecimiento se frena a medida que se le acerca. Escrita con símbolos, esa hipótesis es la función logística, la curva en S, probablemente la segunda forma funcional más usada en las ciencias sociales después de la recta.

Esa curva te va a servir para tres cosas. La primera es reconocer cuándo una idea dicha con palabras («esto se va a saturar») puede escribirse como modelo, y qué compromete a quien la escribe. La segunda es estimar el techo y averiguar si los datos realmente lo determinan: es perfectamente posible ajustar una logística y publicar un valor de $K$ con cuatro cifras que es, en el fondo, arbitrario. La tercera es distinguir entre rivales, porque varias historias muy distintas producen curvas en S casi idénticas, y la forma de la curva, por sí sola, no te dice qué la causó.

Al terminar, una frase como «la urbanización siguió una trayectoria logística con capacidad de carga de 300.000 habitantes» te va a provocar tres preguntas que casi siempre quedan sin respuesta: ¿con datos hasta qué fecha se estimó ese techo?, ¿cuánto se mueve si cambias una sola observación?, ¿qué proceso concreto se supone que frena el crecimiento?

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Escribir** la ecuación logística e interpretar cada término con sus unidades.
2. **Localizar** los equilibrios del modelo y clasificar su estabilidad por el signo del cambio a cada lado.
3. **Calcular** el punto de inflexión y explicar por qué la velocidad máxima ocurre a la mitad del techo.
4. **Estimar** el techo con el método de tres puntos equiespaciados y detectar cuándo el método no tiene solución admisible.
5. **Demostrar** numéricamente que $K$ está mal identificado antes de la inflexión.
6. **Comparar** la logística con modelos rivales que producen curvas en S por otros mecanismos.
7. **Argumentar** cuándo un techo debe tratarse como variable y no como parámetro.

**Prerrequisitos:** tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)) y crecimiento exponencial ([C014](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)). Se usa la idea de derivada como velocidad de cambio; no hace falta integrar. La resolución numérica general se estudia en [C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) y la estabilidad de sistemas con más de una variable en [C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md).

## 🧩 Conceptos clave

**Techo o capacidad de carga.** Es el nivel $K$ al que el modelo deja de crecer. Dicho con precisión, es un valor positivo, medido en las mismas unidades que la variable, por debajo del cual la cantidad sube y por encima del cual baja. Conviene no confundirlo con el máximo histórico: una ciudad puede alcanzar su récord de habitantes justo el año anterior a un terremoto sin que ese número tenga nada que ver con su capacidad de carga.

**Tasa intrínseca.** Piensa en la tasa $r$ como la velocidad a la que crecería la población si estuviera sola en un continente vacío, sin nada que la frene. Se mide en 1/tiempo y es el valor al que se acerca la tasa proporcional cuando $N$ es pequeño frente a $K$. No es la tasa media entre dos censos cualesquiera: si la población ya ocupa la mitad del techo, la tasa proporcional que observas ronda $r/2$.

**Equilibrio estable e inestable.** Un equilibrio es un valor en el que la cantidad deja de cambiar. La diferencia entre estable e inestable es la de una bolita en el fondo de un valle y una bolita en la cima de un cerro: si la empujas un poco, la primera vuelve y la segunda se aleja. Para saber cuál es cuál basta mirar el signo de $dN/dt$ justo a ambos lados. Una serie que se queda plana porque dejó de medirse, o porque dos shocks opuestos se compensaron, no ha demostrado tener un equilibrio estable.

**Punto de inflexión.** Es el instante en que la curva deja de acelerarse y empieza a frenarse, el codo de la S. En la logística simétrica ocurre cuando $N = K/2$, y ahí la cantidad crece a su velocidad absoluta máxima, $rK/4$. Que no se te mezcle con el año de mayor crecimiento *porcentual*: en la logística, el porcentaje es más alto al comienzo, cuando todavía hay mucho espacio libre.

**Identificabilidad.** Un parámetro está identificado cuando los datos permiten distinguir entre valores distintos de él. Si dos conjuntos de parámetros muy diferentes producen trayectorias que se alejan de los datos menos de lo que mide el error de medición, no hay manera de elegir entre ellos, y el parámetro no está identificado en la práctica. Ojo: que un programa te devuelva un único número no demuestra lo contrario, porque ese número puede ser un punto cualquiera dentro de un valle casi plano de soluciones igual de buenas.

**Dependencia de densidad.** Es la hipótesis de que la tasa de cambio de una población depende de cuántos son o de cuántos recursos hay por cabeza: a mayor tamaño, más difícil encontrar tierra, empleo o alimento, y por tanto menos natalidad o más mortalidad o más emigración. Para sostenerla hay que poder señalar el canal concreto (salarios, alquileres, enfermedad, edad al matrimonio). Que la tasa baje con el tiempo mientras la población crece no es suficiente, porque el tiempo arrastra muchas otras cosas, como la escolarización.

## 📖 Desarrollo

### Origen intelectual: una curva descubierta tres veces

Pierre-François Verhulst, matemático belga que trabajaba en la órbita de Adolphe Quetelet, propuso en 1838 modificar el crecimiento geométrico añadiendo un término de resistencia que aumentaba con la población (Verhulst, 1838). La propuesta tuvo poco eco durante décadas. En 1920, Raymond Pearl y Lowell Reed llegaron a la misma curva ajustando los censos de Estados Unidos desde 1790 y extrapolaron un techo de alrededor de 197 millones de habitantes (Pearl y Reed, 1920). Estados Unidos superó esa cifra en la década de 1960 y hoy la excede con holgura.

Pearl convirtió la logística en una campaña científica: la ajustó a moscas, levaduras, países y ciudades, y la presentó como ley del crecimiento. Sharon Kingsland ha reconstruido esa historia y la polémica que generó, en la que los críticos señalaron pronto el problema central: una función flexible con varios parámetros libres ajustará muchas series en S sin que el ajuste diga nada sobre la causa (Kingsland, 1985).

La tercera vida de la curva fue la difusión de innovaciones. Zvi Griliches ajustó logísticas a la adopción del maíz híbrido en regiones de Estados Unidos y, esto es lo importante, intentó después **explicar** las diferencias entre regiones en fecha de inicio, velocidad y techo mediante variables económicas (Griliches, 1957). Everett Rogers generalizó la curva de adopción como marco para estudiar la difusión de prácticas y tecnologías (Rogers, 1962). El giro de Griliches es el modelo de uso que recomienda esta clase: los parámetros de la curva como variables a explicar, en lugar de la curva como explicación.

### Mecanismo: un freno proporcional a lo ocupado

Parte de la exponencial, $dN/dt = rN$, y multiplica la tasa por la fracción de techo todavía disponible:

$$
\frac{dN}{dt} = rN\left(1 - \frac{N}{K}\right).
$$

Revisemos las unidades, como se aprendió en [C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md). $N$ y $K$ se miden en personas, de modo que $N/K$ es adimensional y el paréntesis también. $r$ se mide en 1/año. El lado derecho tiene unidades de personas/año, igual que el izquierdo.

El comportamiento se lee sin resolver nada. Si $N$ es pequeño frente a $K$, el paréntesis vale casi 1 y el crecimiento es casi exponencial. Si $N = K/2$, la tasa proporcional se ha reducido a $r/2$. Si $N = K$, el cambio es cero. Si $N > K$, el paréntesis es negativo y la cantidad disminuye. Hay dos equilibrios: $N = 0$, inestable, porque cualquier población positiva pequeña crece y se aleja, y $N = K$, estable, porque se regresa a él desde ambos lados.

La solución explícita es

$$
N(t) = \frac{K}{1 + A e^{-rt}}, \qquad A = \frac{K - N_0}{N_0}.
$$

La velocidad absoluta $dN/dt$, vista como función de $N$, es una parábola que se anula en 0 y en $K$, y su máximo está a mitad de camino: en $N = K/2$, con valor $rK/4$. Ese es el punto de inflexión. Una ciudad logística con $K = 300.000$ y $r = 0{,}04$ por año ganaría como máximo $0{,}04 \times 300.000/4 = 3.000$ habitantes por año, y lo haría cuando tuviera 150.000.

```mermaid
flowchart TD
    A["Población N"] --> B["Crecimiento proporcional: r por N"]
    A --> C["Ocupación: N sobre K"]
    D["Techo K"] --> C
    C --> E["Freno: 1 menos N sobre K"]
    B --> F["Cambio neto dN/dt"]
    E --> F
    F --> A
    G["Tecnología y comercio"] -.-> D
    H["Instituciones y distribución"] -.-> D
    I["Clima y degradación"] -.-> D
```

El diagrama contiene dos bucles. Uno de refuerzo: más población produce más crecimiento. Otro de compensación: más población produce más ocupación, y más ocupación produce más freno. Al comienzo domina el primero; después de la inflexión, el segundo. Las flechas punteadas señalan lo que el modelo básico deja fuera: todo aquello que puede mover $K$.

### Medición: estimar un techo que no se ve

Hay varias maneras de ajustar una logística. La más transparente para trabajar a mano usa tres observaciones $N_0$, $N_1$, $N_2$ separadas por intervalos iguales. No hace falta que la deduzcas; lo que hay que saber es de dónde sale la idea: en una logística, la distancia entre $1/N$ y $1/K$ se reduce por un mismo factor en cada intervalo igual de tiempo, y de esa regularidad se despeja el techo,

$$
\hat K = \frac{2N_0N_1N_2 - N_1^2(N_0+N_2)}{N_0N_2 - N_1^2}.
$$

(El sombrerito sobre la $K$ indica que es una estimación calculada con datos, no el valor verdadero.)

El método tiene una virtud pedagógica: falla a la vista. Para que exista un techo positivo mayor que los datos es necesario que la tasa proporcional de crecimiento haya sido menor en el segundo intervalo que en el primero, es decir, que $N_1^2 > N_0N_2$. Si los datos todavía se están acelerando en escala logarítmica, el denominador cambia de signo y la fórmula devuelve un número negativo. No es un fallo de cálculo: es la forma en que el método dice que **esos datos no contienen evidencia alguna de un techo**. Es exactamente lo que le ocurrió al primer ingeniero.

El segundo problema es más insidioso porque no avisa. Cuando los tres puntos están antes o cerca de la inflexión, el denominador $N_0N_2 - N_1^2$ es una resta entre dos números grandes y parecidos, cuyo resultado es pequeño; en esas restas un error mínimo en cualquiera de los dos números se vuelve enorme en relación con lo que queda. Los matemáticos dicen que el problema está «mal condicionado». El segundo ingeniero obtuvo 411.000 con un censo de 1900 de 52.000 habitantes. Si ese censo hubiera contado un 5 % menos, el techo estimado sería de unos 625.000; con un 5 % más, de unos 324.000. **Un error censal ordinario mueve la respuesta en un factor cercano a dos.**

La recomendación práctica es no publicar nunca un $\hat K$ sin una prueba de este tipo. Hay dos versiones baratas: perturbar cada observación dentro de su error plausible y reportar el rango resultante, o reestimar con la serie cortada en fechas sucesivas y graficar el techo estimado contra la fecha de corte. Si el techo sigue moviéndose con cada dato nuevo, el techo no está estimado todavía.

Existe también una linealización útil. Dividiendo la ecuación por $N$ se obtiene

$$
\frac{1}{N}\frac{dN}{dt} = r - \frac{r}{K}N,
$$

que dice que la tasa proporcional debe caer **en línea recta** al graficarla contra $N$, con ordenada en el origen $r$ y cruce con el eje horizontal en $K$. Es un diagnóstico visual valioso. Si la nube de puntos sube primero y baja después, o baja con una curvatura marcada, la logística simple no es la forma adecuada, por mucho que la curva en S parezca ajustar en el gráfico de niveles.

### Variantes: muchas maneras de hacer una S

La logística es simétrica respecto de su inflexión: tarda lo mismo en pasar del 10 % al 50 % del techo que del 50 % al 90 %. Muchas series no lo son. La curva de Gompertz, procedente del estudio actuarial de la mortalidad, tiene la inflexión en torno al 37 % del techo y una cola superior más larga. Elegir una u otra puede cambiar bastante el techo estimado con datos incompletos.

Más importante que la asimetría es la diversidad de mecanismos. Considera cuatro historias que producen una curva en S para la proporción de personas alfabetizadas de una ciudad. En la primera, la alfabetización se contagia: quien sabe leer enseña, y el freno es que van quedando menos personas por enseñar. En la segunda, no hay contagio: el Estado abre escuelas y la proporción sube por reemplazo de cohortes, con un techo dado por la cobertura escolar. En la tercera, cada familia escolariza a sus hijos cuando su ingreso supera un umbral, el ingreso crece de forma sostenida y la S refleja la distribución de ingresos. En la cuarta, lo que cambia es la definición censal de saber leer. Las cuatro dan curvas parecidas y tienen implicancias opuestas para la política.

Distinguirlas exige datos que no están en la curva agregada: perfiles por cohorte, diferencias entre barrios con y sin escuela, microdatos de ingreso, instrucciones a los empadronadores. La regla general es que **la forma funcional agregada subdetermina el mecanismo**.

Hay además una variante matemática que sorprende. Si el ajuste ocurre en pasos discretos, con la población de una generación determinando la de la siguiente, la versión en tiempo discreto de la logística puede producir oscilaciones regulares e incluso caos determinista cuando la tasa es alta. Robert May llamó la atención sobre ello en un artículo muy influyente (May, 1976). La misma idea —un freno— puede generar convergencia suave o inestabilidad violenta según la rapidez con que actúe. Ese terreno se recorre en [C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md) y, con retardos, en [C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md).

### Frontera: techos que se mueven

La objeción más profunda a $K$ en historia humana es que las sociedades producen su propio techo. Ester Boserup argumentó que la presión demográfica induce intensificación agrícola: más gente por hectárea genera la adopción de técnicas que permiten alimentar a más gente por hectárea (Boserup, 1965). Si eso es correcto, $K$ es función de $N$, y la logística con techo fijo pone como parámetro lo que debería ser variable endógena.

Existen extensiones formales que permiten techos variables. Meyer y Ausubel estudiaron un modelo en el que la propia capacidad de carga sigue una trayectoria logística, de modo que la población recorre pulsos de crecimiento asociados a cambios tecnológicos (Meyer y Ausubel, 1999), y Marchetti, Meyer y Ausubel discutieron cuánto de la dinámica de poblaciones humanas puede modelarse y predecirse con esta familia de curvas (Marchetti et al., 1996). La ganancia en flexibilidad tiene un costo evidente: con suficientes pulsos, casi cualquier serie puede ajustarse, y un modelo que puede ajustar cualquier cosa prohíbe poco.

Joel Cohen ha argumentado, a propósito del planeta entero, que la capacidad de carga humana no es una constante natural, porque depende de elecciones sobre nivel de vida, tecnología, instituciones y valores, además de restricciones físicas (Cohen, 1995). La posición no niega que existan límites; niega que puedan expresarse como un número independiente de esas elecciones.

En cliodinámica la idea reaparece con un desplazamiento interesante. En los modelos de ciclos seculares, el techo relevante para la estabilidad no es el nivel en que la gente muere de hambre, sino aquel en que caen los salarios, suben las rentas y se deteriora la capacidad fiscal, mucho antes de cualquier límite biológico (Turchin y Nefedov, 2009). Lo que satura puede ser la capacidad de una configuración institucional para absorber personas. Esa hipótesis se estudia en [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md).

## 🧮 Ejemplo trabajado

![Cinco techos logísticos estimados para la misma ciudad ficticia según los tres censos usados: menos 137.000, 411.000, 309.000, 299.000 y 283.000 habitantes.](../../assets/diagramas/clases/C015-ejemplo.svg)

Vamos a reproducir a mano el informe del tercer ingeniero y a someterlo a las pruebas que no hizo. Los datos son **ficticios**, en miles de habitantes.

| Año | 1825 | 1850 | 1875 | 1900 | 1925 | 1950 | 1975 | 2000 | 2025 |
|---|---|---|---|---|---|---|---|---|---|
| Población (miles) | 8,0 | 13,1 | 24,5 | 52 | 98 | 160 | 221 | 258 | 272 |

**Paso 1. Comprobar que la pregunta tiene respuesta.** Se toman 1875, 1925 y 1975: $N_0 = 24{,}5$, $N_1 = 98$, $N_2 = 221$. La condición es $N_1^2 > N_0N_2$. Tenemos $98^2 = 9.604$ y $24{,}5 \times 221 = 5.414{,}5$. Se cumple: en el segundo medio siglo la población se multiplicó por 2,26, menos que el factor 4 del primero.

**Paso 2. Estimar el techo.** Se sustituye en la fórmula:

$$
\hat K = \frac{2(24{,}5)(98)(221) - 9.604\,(245{,}5)}{5.414{,}5 - 9.604} = \frac{1.061.242 - 2.357.782}{-4.189{,}5} \approx 309{,}5.
$$

Unos 309.000 habitantes.

**Paso 3. Estimar la tasa intrínseca y la inflexión.** La cantidad $(K-N)/N$ compara el espacio que queda libre con lo que ya está ocupado, y en una logística decae como $e^{-rt}$, es decir, se achica por el mismo factor cada año. En 1875 vale $(309{,}5-24{,}5)/24{,}5 = 11{,}63$ y en 1925 vale $(309{,}5-98)/98 = 2{,}158$. Por tanto

$$
\hat r = \frac{\ln(11{,}63/2{,}158)}{50} = \frac{1{,}684}{50} \approx 0{,}0337 \text{ por año}.
$$

La inflexión ocurre cuando $(K-N)/N = 1$, es decir, $\ln(2{,}158)/0{,}0337 \approx 23$ años después de 1925: hacia 1948, con unos 155.000 habitantes y una ganancia máxima de $rK/4 \approx 2.600$ personas por año.

**Paso 4. Predecir lo que no se usó.** Los censos de 1900 y 2000 no intervinieron en el cálculo. Para 1900, a mitad de camino entre los dos primeros puntos, $(K-N)/N$ es la media geométrica de 11,63 y 2,158 (la raíz cuadrada de su producto, el punto medio cuando se avanza por factores y no por sumas), unos 5,01, lo que da $N = 309{,}5/6{,}01 \approx 51{,}5$ mil, contra 52 observados. Excelente. Para 2000, $(K-N)/N$ es $2{,}158\,e^{-0{,}0337 \times 75} \approx 0{,}172$, lo que da $N \approx 264$ mil contra 258 observados: un error de 2 %. Para 2025 la predicción es de unos 288 mil contra 272: un 6 % por encima.

**Paso 5. Preguntar de qué depende.** Se repite el cálculo con cada una de las cinco ternas disponibles separadas por cincuenta años.

| Terna | Techo estimado (miles) | Lectura |
|---|---|---|
| 1825, 1875, 1925 | −137 | Sin evidencia de techo |
| 1850, 1900, 1950 | 411 | Mal identificado |
| 1875, 1925, 1975 | 309 | Razonable |
| 1900, 1950, 2000 | 299 | Razonable |
| 1925, 1975, 2025 | 283 | Domina el tramo final |

Las tres últimas estimaciones caen en un intervalo de unos 26.000 habitantes, pero no oscilan en torno a un valor: **descienden de manera monótona**. Si el modelo fuera correcto y los errores fuesen solo ruido, no se esperaría esa deriva. Es un indicio de que la forma simétrica con techo fijo no es exactamente la de esta serie.

**Paso 6. Redactar la conclusión.** «Desde aproximadamente 1975, los datos de Puerto Ejemplo son compatibles con una saturación en el entorno de 280.000 a 310.000 habitantes. Antes de 1950 el techo no era estimable con utilidad. La deriva descendente de las estimaciones sucesivas sugiere que $K$ no fue constante o que la trayectoria no es simétrica. Nada en este ajuste identifica qué proceso frenó el crecimiento». Esa última frase es la que separa un informe de un eslogan.

## 💻 Práctica en código

El programa aplica el estimador de tres puntos a todas las ternas de la serie **ficticia** y después mide su fragilidad: perturba la observación central de cada terna en −5 % y +5 % y recalcula. Devuelve «sin techo» cuando la fórmula no produce un valor positivo mayor que las observaciones.

```python
anios = [1825, 1850, 1875, 1900, 1925, 1950, 1975, 2000, 2025]
pob = [8.0, 13.1, 24.5, 52, 98, 160, 221, 258, 272]   # miles, ficticio

def techo(n0, n1, n2):
    den = n0 * n2 - n1 * n1
    if den >= 0:
        return None
    k = (2 * n0 * n1 * n2 - n1 * n1 * (n0 + n2)) / den
    return k if k > n2 else None

def texto(k):
    return "sin techo" if k is None else f"{k:8.0f}"

print("terna                 K(-5%)     K base     K(+5%)")
for i in range(len(anios) - 4):
    n0, n1, n2 = pob[i], pob[i + 2], pob[i + 4]
    fila = [techo(n0, n1 * f, n2) for f in (0.95, 1.00, 1.05)]
    nombre = f"{anios[i]}-{anios[i+2]}-{anios[i+4]}"
    print(f"{nombre}   " + "  ".join(f"{texto(k):>9}" for k in fila))

# Diagnostico lineal: tasa proporcional frente al nivel medio de cada tramo
import math
print("\ntramo        N medio   tasa % anual")
for i in range(len(anios) - 1):
    tasa = 100 * math.log(pob[i + 1] / pob[i]) / 25
    medio = math.sqrt(pob[i] * pob[i + 1])
    print(f"{anios[i]}-{anios[i+1]}  {medio:7.1f}   {tasa:6.2f}  " + "#" * round(tasa * 12))
```

La primera tabla reproduce los cinco informes del caso de apertura en la columna central. Las columnas laterales cuentan la historia que los ingenieros no contaron. En la terna de 1850-1900-1950, mover el censo central un 5 % lleva el techo desde poco más de 320.000 hasta más de 600.000. En la terna de 1925-1975-2025, la misma perturbación lo mueve mucho menos. **La fragilidad de la estimación depende de cuánta saturación hayan visto ya los datos.**

La segunda tabla es el diagnóstico lineal, dibujado con caracteres. Si la logística simple describiera toda la serie, la tasa proporcional debería ser máxima en el primer tramo y caer en línea recta con $N$. Lo que se observa es que sube durante tres tramos, hasta alrededor de 3 % en 1875-1900, y solo después baja. La primera mitad de la historia de Puerto Ejemplo no es logística, aunque la curva de niveles tenga una S impecable. Ese contraste entre lo que muestra el gráfico de niveles y lo que muestra el gráfico de tasas es la principal enseñanza de la práctica.

Como extensión, sustituye la serie por una logística exacta generada por ti y añade ruido del 3 % a cada censo. Comprueba con qué frecuencia la terna temprana devuelve «sin techo» aun cuando el techo existe por construcción.

## ⚖️ Qué sostiene la evidencia y qué no

Lo que no se discute es el análisis matemático: los equilibrios, su estabilidad, la inflexión en $K/2$ y la velocidad máxima $rK/4$ son propiedades de la ecuación tal como está escrita.

También hay bastante acuerdo en que muchas series sociales tienen perfiles aproximadamente sigmoides (con forma de S), sobre todo cuando se trata de proporciones que no pueden pasar de 100 %: adopción de una técnica, alfabetización, urbanización. La literatura sobre difusión de innovaciones, desde Griliches, ha documentado el patrón en contextos muy variados (Griliches, 1957; Rogers, 1962). Y hay otro punto igual de firme, que va en contra del uso ingenuo: los techos estimados con datos anteriores o cercanos a la inflexión son poco fiables. El caso de Pearl y Reed es el ejemplo histórico clásico de un techo publicado y después ampliamente superado (Pearl y Reed, 1920), y la razón es algebraica, no mala suerte: el estimador depende de una resta mal condicionada.

Donde sí hay controversia es en qué significa $K$ para poblaciones humanas. Una posición, cercana a la ecología de poblaciones, sostiene que la dependencia de densidad es real en sociedades agrarias y que un techo lento pero finito es una buena aproximación durante siglos. La posición boserupiana (por Ester Boserup) responde que la presión sobre el techo es una de las causas de que el techo suba (Boserup, 1965). Una tercera, institucionalista, plantea que lo que satura depende de cómo se reparten los recursos, y que hablar de un techo agregado oculta quién lo encuentra primero. Se han propuesto síntesis, con techos que dependen de tecnología y organización, pero cuánto pesa cada factor sigue abierto.

Lo que el ajuste no demuestra es el mecanismo: que una curva logística calce bien no revela contagio, competencia por recursos ni ninguna otra causa, porque el reemplazo generacional, las distribuciones de umbrales y los cambios en la medición producen la misma forma. Tampoco demuestra que la saturación sea permanente. El modelo básico trata a $K$ como un punto al que la cantidad siempre regresa, de modo que lleva incorporada la conclusión de que, una vez alcanzado el techo, la población se queda ahí. Una ciudad minera cuya veta se agota o un puerto desplazado por un canal interoceánico pueden pasar de la meseta al declive sin que ninguna logística ajustada lo anuncie.

## 🌎 Desde Chile y América Latina

El ciclo del salitre ofrece a Chile un ejemplo mayor de techo que se derrumba. La producción y la exportación de nitrato crecieron con fuerza desde las últimas décadas del siglo XIX, sostuvieron a ciudades, puertos y oficinas en el desierto y financiaron una parte sustantiva del Estado; la competencia del nitrato sintético y la crisis de 1929 destruyeron esa capacidad en pocos años. Patricio Meller ofrece una narración económica del periodo y de sus consecuencias (Meller, 1996). Un ingeniero que hubiera ajustado una logística a la población de un cantón salitrero antes de la Primera Guerra Mundial habría estimado un techo. La trayectoria verdadera terminó cerca de cero, en pueblos abandonados. El $K$ relevante dependía de un precio internacional y de un laboratorio en otro continente. El caso se desarrolla en [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md).

La urbanización latinoamericana aporta la versión acotada del problema. El porcentaje de población urbana no puede superar el 100 %, de modo que algún aplanamiento está garantizado por aritmética, y en varios países de la región, Chile incluido, la proporción supera hoy el 80 %. Ajustar una logística a esa proporción funciona bien y enseña poco. Las preguntas interesantes son las de Griliches: por qué unos países iniciaron antes, por qué unos subieron más rápido y qué determinó el nivel en que se aplanaron, incluidas las definiciones censales de lo urbano, que difieren entre países.

Hay una advertencia política que la región conoce bien. El lenguaje de la capacidad de carga se ha usado para presentar como límite natural lo que era una distribución de la tierra. Afirmar que un valle «no admite más familias» puede ser un enunciado agronómico o la descripción de un régimen de hacienda en el que la mayor parte del suelo está fuera del alcance de esas familias. Antes de escribir $K$, pregunta: techo para quién, con qué técnica y bajo qué derechos de propiedad.

## 🛠️ Taller y ejercicios

**Taller: tres curvas para una serie.** Elige una serie histórica citable con forma aproximada de S —matrícula, kilómetros de ferrocarril, proporción de viviendas con electricidad— y produce: (1) el gráfico de niveles y el gráfico de tasa proporcional contra nivel; (2) una estimación del techo con tres puntos y su rango al perturbar el punto central; (3) la misma estimación con la serie cortada antes de la inflexión; (4) tres mecanismos rivales que producirían la curva, cada uno con un dato adicional que lo favorecería. El producto es un informe de dos páginas cuya primera frase debe declarar si el techo está identificado. Si lo haces con otras personas, comparen qué mecanismo rival defendió cada una y qué dato las haría cambiar de idea.

**Ejercicio 1 (básico).** Una proporción de hogares con alumbrado de gas sigue una logística con $K = 0{,}80$ y $r = 0{,}10$ por año (modelo didáctico). Calcula la velocidad de cambio, en puntos porcentuales por año, cuando la proporción es 0,10, 0,40 y 0,70.

<details>
<summary>Solución</summary>

En 0,10: $0{,}10 \times 0{,}10 \times (1 - 0{,}125) = 0{,}00875$, unos 0,9 puntos por año. En 0,40, que es $K/2$: $0{,}10 \times 0{,}40 \times 0{,}5 = 0{,}020$, 2 puntos por año, el máximo ($rK/4$). En 0,70: $0{,}10 \times 0{,}70 \times 0{,}125 = 0{,}00875$, otra vez 0,9 puntos. La simetría de la parábola hace que la velocidad sea igual a la misma distancia del punto medio.

</details>

**Ejercicio 2 (básico-intermedio).** Tres censos ficticios de un pueblo, separados por veinte años, registran 2.000, 4.000 y 6.000 habitantes. Comprueba si admiten un techo logístico y, en ese caso, calcúlalo.

<details>
<summary>Solución</summary>

La condición es $N_1^2 > N_0N_2$: $16.000.000 > 12.000.000$, se cumple. Trabajando en miles, $\hat K = [2(2)(4)(6) - 16(8)]/(12 - 16) = (96 - 128)/(-4) = 8$. El techo sería de 8.000 habitantes. Fíjate en que la serie es perfectamente lineal: ganó 2.000 en cada intervalo. El método encontró un techo porque el crecimiento lineal implica tasa proporcional decreciente. Que exista $\hat K$ no demuestra que haya saturación.

</details>

**Ejercicio 3 (intermedio).** Con los datos del ejercicio 2, recalcula el techo si el censo intermedio fue en realidad 3.700 y si fue 4.300. Interpreta.

<details>
<summary>Solución</summary>

Con 3,7: numerador $2(2)(3{,}7)(6) - 13{,}69(8) = 88{,}8 - 109{,}52 = -20{,}72$; denominador $12 - 13{,}69 = -1{,}69$; $\hat K \approx 12{,}3$, unos 12.300 habitantes. Con 4,3: numerador $103{,}2 - 147{,}92 = -44{,}72$; denominador $12 - 18{,}49 = -6{,}49$; $\hat K \approx 6{,}9$, unos 6.900. Una variación de ±7,5 % en un solo censo mueve el techo entre 6.900 y 12.300. El informe debe entregar el rango, y la frase «capacidad de carga de 8.000» sería indefendible.

</details>

**Ejercicio 4 (intermedio-avanzado).** Considera la versión con extracción constante: $dN/dt = rN(1 - N/K) - h$, con $r = 0{,}4$, $K = 1.000$ y $h = 75$ unidades por año (por ejemplo, un recurso renovable del que se cobra un tributo fijo). Encuentra los equilibrios y clasifica su estabilidad. ¿Qué ocurre si $h = 110$?

<details>
<summary>Solución</summary>

Hay que resolver $0{,}4N(1 - N/1.000) = 75$, es decir, $0{,}0004N^2 - 0{,}4N + 75 = 0$. Las raíces son $N = 250$ y $N = 750$. Entre ellas el cambio es positivo y fuera de ellas negativo, de modo que 750 es estable y 250 es inestable: por debajo de 250 el recurso se agota. El máximo crecimiento posible es $rK/4 = 100$. Con $h = 110$ no hay equilibrio alguno: el cambio es negativo para todo $N$ y el recurso colapsa desde cualquier nivel inicial. Un tributo fijo introduce un umbral que la logística simple no tiene.

</details>

**Ejercicio 5 (avanzado).** Demuestra que en la logística el tiempo para pasar del 10 % al 50 % del techo es igual al tiempo para pasar del 50 % al 90 %, y calcúlalo para $r = 0{,}05$ por año. ¿Cómo usarías este resultado para poner a prueba la forma simétrica con datos?

<details>
<summary>Solución</summary>

La cantidad $u = (K-N)/N$ decae como $e^{-rt}$. Vale 9 en el 10 %, 1 en el 50 % y $1/9$ en el 90 %. El primer tramo requiere que $u$ se divida por 9 y el segundo también, de modo que ambos duran $\ln 9/r$. Con $r = 0{,}05$, unos 43,9 años. Para contrastar, se toma un techo estimado o conocido por construcción (por ejemplo, 100 % en una proporción sin exclusiones), se fechan los cruces del 10 %, 50 % y 90 % y se comparan las dos duraciones. Una diferencia mayor que la incertidumbre de fechado es evidencia contra la simetría y motivo para probar una curva de Gompertz u otra.

</details>

## ⚠️ Errores frecuentes

**Publicar $K$ sin rango.** Es el error más común y el más caro. Durante la mayor parte de la trayectoria, el techo es el parámetro peor determinado de todo el modelo.

**Juzgar el ajuste en el gráfico de niveles.** Casi cualquier serie que sube y se aplana parece logística cuando se la dibuja en niveles. El diagnóstico que de verdad informa es el de la tasa proporcional contra $N$.

**Tratar $K$ como una cosa y no como un parámetro.** $K$ es el nivel en que la ecuación se detiene. Decir después que la población dejó de crecer «porque alcanzó su capacidad de carga» es un argumento circular si $K$ se estimó justamente a partir de que dejó de crecer.

**Suponer que desde arriba se regresa suavemente.** El modelo dice que una población por encima de $K$ baja con calma hacia $K$. En una sociedad real el exceso puede resolverse por emigración, guerra, innovación o hambre, con consecuencias muy distintas, y puede además degradar el recurso y bajar el propio techo.

**Extrapolar la meseta.** Quien aprendió a no extrapolar la exponencial suele sentirse a salvo extrapolando la logística. Pero que $K$ siga igual en el futuro es un supuesto tan fuerte como que $r$ siga igual.

**Elegir la terna conveniente.** Cuando hay muchas combinaciones posibles de tres censos, quedarse con la que da el techo que uno esperaba es ajustar el resultado a la hipótesis. O se reportan todas, o se fija la regla de selección antes de calcular.

## ✅ Autoevaluación y rúbrica

Imagina que el quinto ingeniero te muestra su informe y te pregunta si puede confiar en su techo. Sin mirar la clase, escribe lo que le dirías y apóyate en estas preguntas:

1. ¿Por qué la velocidad máxima de crecimiento logístico ocurre en $K/2$?
2. ¿Qué significa que el estimador de tres puntos devuelva un techo negativo?
3. Da dos mecanismos distintos que produzcan una curva en S para la matrícula escolar y un dato que los distinga.
4. ¿Por qué la deriva monótona de las tres últimas estimaciones de Puerto Ejemplo es más preocupante que una dispersión sin patrón?
5. Explica la objeción boserupiana en términos de qué variable depende de cuál.
6. Vuelve a las dos lecturas del caso de apertura. ¿Qué observación posterior a 2025 te haría preferir una?

Para valorar tu informe del taller puedes usar esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Uso correcto del modelo | 20 % | Errores en unidades o equilibrios | Ecuación e interpretación correctas | Explicita qué deja fuera |
| Identificabilidad | 30 % | Un solo $K$ sin rango | Rango por perturbación | Añade estimación por fecha de corte |
| Diagnóstico de forma | 20 % | Solo gráfico de niveles | Gráfico de tasa contra nivel | Contrasta simetría u otra implicancia |
| Mecanismos rivales | 20 % | Uno, inferido de la curva | Tres rivales | Tres rivales con dato discriminante |
| Redacción del límite | 10 % | Techo presentado como hecho | Techo condicional | Indica para quién, con qué técnica y hasta cuándo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La logística agrega un techo al crecimiento exponencial.
> - El crecimiento se hace más lento, en proporción, a medida que se acerca al techo.
> - El máximo visto en los datos no es necesariamente el techo.
> - Mientras la curva no se ha aplanado, el techo se estima muy mal.
> - Decir que dejó de crecer «porque llegó al techo» puede ser un argumento circular.
>
> **Si te quedas con una sola idea:** es fácil dibujar una curva que se frena y muy difícil saber de antemano dónde se va a frenar.
>
> 💡 **Tip:** Mira los gráficos antes que las ecuaciones. Cuando tengas la forma en la cabeza, las fórmulas se leen mucho mejor.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Boserup, E. (1965). *The Conditions of Agricultural Growth*. Allen & Unwin. — La objeción clásica al techo exógeno. Leer los primeros capítulos preguntando qué causa qué entre población y técnica.
- Cohen, J. E. (1995). *Population growth and Earth's human carrying capacity*. Science. — Síntesis breve sobre por qué la capacidad de carga humana depende de elecciones. Leer la revisión de estimaciones históricas y observar su dispersión.
- Griliches, Z. (1957). *Hybrid Corn: An Exploration in the Economics of Technological Change*. Econometrica. — Modelo de buen uso: los parámetros de la curva se convierten en variables a explicar. Leer primero cómo se definen inicio, pendiente y techo.
- Kingsland, S. E. (1985). *Modeling Nature: Episodes in the History of Population Ecology*. University of Chicago Press. — Historia de la logística y de la campaña de Pearl. Leer los capítulos sobre la curva y sus críticos.
- Marchetti, C., Meyer, P. S., Ausubel, J. H. (1996). *Human population dynamics revisited with the logistic model: How much can be modeled and predicted?*. Technological Forecasting and Social Change. — Defensa del alcance de la familia logística. Leer con la pregunta de qué serie no podría ajustarse.
- May, R. M. (1976). *Simple mathematical models with very complicated dynamics*. Nature. — Qué ocurre con la versión discreta. Leer las primeras secciones y reproducir una trayectoria oscilante a mano.
- Meller, P. (1996). *Un siglo de economía política chilena (1890-1990)*. Andrés Bello. — Contexto para pensar un techo dependiente de un producto de exportación. Leer la parte dedicada al periodo salitrero.
- Meyer, P. S., Ausubel, J. H. (1999). *Carrying capacity: A model with logistically varying limits*. Technological Forecasting and Social Change. — Extensión con techo variable. Leer preguntando cuántos parámetros se añadieron.
- Pearl, R., Reed, L. J. (1920). *On the Rate of Growth of the Population of the United States since 1790 and Its Mathematical Representation*. Proceedings of the National Academy of Sciences. — El ajuste clásico. Leer buscando la frase en que se interpreta el techo.
- Rogers, E. M. (1962). *Diffusion of Innovations*. Free Press. — La curva de adopción como marco general. Leer los capítulos sobre categorías de adoptantes y contrastar con la explicación por umbrales.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Techos socioeconómicos en sociedades agrarias. Leer la introducción teórica como anticipo de [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md).
- Verhulst, P.-F. (1838). *Notice sur la loi que la population suit dans son accroissement*. Correspondance mathématique et physique. — Texto fundacional, breve. Leer con la pregunta de qué datos tenía el autor para elegir la forma del freno.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C014 · Crecimiento exponencial](../B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C016 · Normalización e índices →](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
