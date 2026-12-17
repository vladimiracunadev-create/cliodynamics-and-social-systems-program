<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C108 · Contagio regional y olas de protesta](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C110 · Paleoclima y reconstrucción ambiental →](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C109 · Salidas de la crisis: reforma, pactos y paz duradera

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — hay asociaciones replicadas entre garantías, reparto de poder, operaciones de paz y duración de la paz; la selección de qué conflictos reciben cada arreglo impide leerlas como efectos con la misma seguridad.

![Sin garante, romper el acuerdo sale gratis en cuanto la guerrilla se desarma; con un tercero y reparto de poder, incumplir sigue siendo caro](../../assets/diagramas/clases/C109.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se sale de una crisis política o de una guerra: por victoria, por acuerdo, por reforma, o sin salir del todo. La pregunta es qué hace que una salida dure, sabiendo que los acuerdos no se reparten al azar y que durar no es lo mismo que ser buena.
>
> **Piénsalo así.** Si las parejas que van a terapia se separan más, no significa que la terapia separe: es que van las que ya estaban peor. Con los acuerdos de paz y las misiones internacionales pasa algo parecido, porque se aplican a conflictos elegidos por algo.
>
> **Al terminar vas a poder** explicar el problema de compromiso y evaluar un acuerdo teniendo en cuenta por qué se aplicó ahí, si se cumplió y a qué costo.
<!-- /intro -->

## 🏛️ Caso de apertura

Las guerras de independencia hispanoamericanas terminaron de maneras distintas. En México, el Plan de Iguala de febrero de 1821 reunió a un jefe que había combatido por la Corona con jefes insurgentes alrededor de un programa que prometía algo a casi todos: independencia, monarquía constitucional, preservación de la religión católica y unión entre europeos y americanos. Fue, en lo esencial, una salida por coalición y pacto. En el Perú, la batalla de Ayacucho, en diciembre de 1824, fue seguida de una capitulación que fijó condiciones para los vencidos: una victoria militar con términos. En Venezuela, por contraste, la guerra incluyó desde 1813 la proclamación de guerra a muerte por Bolívar, y solo en 1820 los armisticios y el tratado de regularización de la guerra firmados con Morillo en Trujillo restablecieron reglas sobre prisioneros y población.

Ahora mira lo que vino después. La coalición de Iguala se deshizo en muy poco tiempo: el imperio de Iturbide cayó en 1823 y México vivió décadas de inestabilidad. El Perú posterior a Ayacucho tampoco conoció una paz interna prolongada. Chile, que consolidó la independencia con victorias y campañas largas en el sur contra realistas y guerrillas, tuvo en 1829-1830 una guerra civil resuelta en Lircay por la victoria de una coalición que construyó después un orden relativamente estable y marcadamente excluyente.

El caso sugiere tres preguntas que ordenan la clase. Primera, ¿qué se entiende por «terminar»? La guerra de independencia puede haber concluido mientras comenzaba otra entre quienes la ganaron. Segunda, ¿qué hace creíble lo prometido? El Plan de Iguala prometía garantías cuyo cumplimiento dependía de actores que, una vez desmovilizados los rivales, ya no tenían razones para cumplir. Tercera, ¿para quién hubo paz? El orden posterior a Lircay fue estable para la élite que lo diseñó y supuso otra cosa para vencidos políticos, sectores populares y, más tarde, para el pueblo mapuche, sobre quien el mismo Estado llevó una guerra de ocupación estudiada en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

Antes de seguir, escribe cómo codificarías «éxito» en cada uno de esos finales. Si tu respuesta depende de a cuántos años mires, ya encontraste el problema de censura.

## 🎯 Propósito

Iguala prometió algo a casi todos y se deshizo en muy poco tiempo; Lircay dejó un orden estable y lo pagaron otros. Con esos dos finales ya tienes la dificultad de la clase, porque «salió bien» puede querer decir que la paz duró, que fue justa o que fue buena para quien escribió el balance. Después de estudiar cómo se rompe un orden —guerra, revolución, golpe, colapso, contagio—, toca la pregunta que más le importa a quien vive dentro: **cómo se sale**.

El centro teórico es un problema simple de enunciar. Firmar la paz suele exigir que una parte entregue las armas, y desde ese día no tiene cómo castigar a la otra si incumple. Como lo sabe de antemano, puede preferir seguir peleando aunque el acuerdo le convenga. De ahí se entienden los garantes, el reparto de poder y buena parte de lo que se negocia en una mesa.

Luego vendrá el problema empírico. Quieres saber qué hace durar una salida, pero los arreglos no se asignan al azar: una misión internacional puede parecer inútil porque la mandaron a los casos peores, o milagrosa porque solo fue adonde ya se esperaba éxito. Y muchas paces siguen vigentes cuando se cierra la base, así que hay que aprender a contar años de algo que no ha terminado. Con curvas de supervivencia, una simulación del sesgo de selección y la anatomía completa de un conflicto, esta clase cierra el bloque.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** terminaciones de conflicto y de crisis políticas con criterios explícitos.
2. **Explicar** el problema de compromiso y el papel de garantías y reparto de poder.
3. **Contrastar** reforma preventiva, transición pactada, acuerdo de paz y victoria.
4. **Estimar** una curva de supervivencia de Kaplan-Meier con datos censurados.
5. **Demostrar con simulación** cómo la asignación selectiva invierte el signo aparente de un efecto.
6. **Evaluar** la paz por su duración, su calidad y la distribución de sus costos.
7. **Elaborar** la anatomía de un conflicto con cronología, cifras con rangos, dos teorías y su salida.

**Prerrequisitos:** medición de la guerra ([C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md)), guerras civiles ([C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md)), revoluciones ([C105](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md)), golpes ([C106](../B14-guerra-revolucion-y-colapso/C106-golpes-de-estado-y-quiebre-democratico.md)) y análisis de supervivencia ([C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md)).

## 🧩 Conceptos clave

**Problema de compromiso.** Dos partes pueden preferir un acuerdo a seguir peleando y, aun así, no firmarlo, porque una de ellas no puede prometer de manera creíble que no aprovechará después su posición. El caso típico es el desarme: quien entrega las armas queda a merced del otro, y prever esa traición puede bastar para no firmar. Se identifica preguntando qué cambia en el poder relativo después de firmar y qué podría hacer la otra parte con eso. Barbara Walter lo puso en el centro de la terminación de las guerras civiles (Walter, 2002). Es distinto de un problema de preferencias: si las partes siguen peleando porque valoran la victoria por encima de cualquier reparto, ninguna garantía lo resuelve.

**Reparto de poder.** Son las disposiciones que distribuyen el acceso a recursos de poder entre antiguos adversarios: cargos, mandos, territorio, economía. Caroline Hartzell y Matthew Hoddie proponen codificar por separado cada una de esas cuatro dimensiones, la política, la militar, la territorial y la económica, y distinguir lo pactado de lo implementado (Hartzell y Hoddie, 2007). Se reparte poder entre partes, no entre personas: un ministerio ofrecido a un jefe rebelde para cooptarlo no lo es.

**Transición pactada.** Es el paso desde un régimen autoritario mediante acuerdos entre sectores del régimen y de la oposición, que acotan qué se disputará y qué no. Se documenta con las garantías recíprocas, explícitas o tácitas, y con la lista de actores que quedaron fuera de ellas, en la línea de Guillermo O'Donnell y Philippe Schmitter (O'Donnell y Schmitter, 1986). Si un régimen cae tras una derrota militar externa y es reemplazado sin negociar, no hubo transición pactada.

**Censura por la derecha.** Ocurre cuando, al cerrar la observación, el evento que interesa todavía no ha ocurrido. Una paz que lleva ocho años al momento de codificar nos informa que duró **al menos** ocho años, nada más, y debe tratarse con métodos de supervivencia, la rama de la estadística hecha para este tipo de datos. Hay dos errores opuestos que conviene evitar: codificar esa paz como «exitosa» y promediar su duración como si hubiera terminado a los ocho años.

**Calidad de la paz.** La ausencia de guerra no basta para decir que hay paz. La calidad es el grado en que esa ausencia va acompañada de seguridad para la población, participación, derechos y atención de los daños. Se mide con indicadores separados de la duración: homicidio de civiles y de líderes sociales, desplazamiento, represión y cumplimiento de las disposiciones para las víctimas. Treinta años sin guerra civil bajo una dictadura que tortura puntúan alto en duración y no en calidad.

## 📖 Desarrollo

### Cómo terminan las guerras civiles

Roy Licklider planteó de manera sistemática la comparación entre guerras civiles terminadas por victoria y por acuerdo negociado, y encontró que las terminadas por acuerdo recaían con mayor frecuencia, con la observación incómoda de que las victorias podían ir asociadas a violencia posterior de gran escala contra los vencidos (Licklider, 1995). Monica Duffy Toft defendió después que las victorias, en particular las rebeldes, produjeron paces más duraderas y argumentó que el mecanismo clave era el control del sector de seguridad (Toft, 2010). La base de terminaciones de UCDP, presentada por Joakim Kreutz, amplió el cuadro: muchos conflictos no terminan ni por victoria ni por acuerdo de paz, sino por ceses al fuego o por caída de la actividad bajo el umbral de codificación, y esas terminaciones son particularmente frágiles (Kreutz, 2010).

De ahí una advertencia metodológica. Si la categoría «terminado» incluye conflictos que simplemente bajaron de 25 muertes en batalla al año, una parte de las «recaídas» es el mismo conflicto oscilando alrededor de un umbral. Es la lección de [C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md) reapareciendo al final del bloque.

### Hacer creíble lo prometido

El argumento de Walter parte del desarme. Para que termine una guerra civil, al menos una parte debe entregar su capacidad de defenderse y quedar dentro de un Estado que controlará la otra. Ese es el momento de máxima vulnerabilidad, y prever la traición puede bastar para no firmar. De allí dos predicciones: las negociaciones tienen mayor probabilidad de desembocar en acuerdos cumplidos cuando un tercero está dispuesto a garantizar la seguridad durante la transición y cuando el acuerdo incluye reparto de poder.

Virginia Page Fortna estudió las operaciones de paz de Naciones Unidas enfrentando de manera directa el problema de selección: mostró que tienden a enviarse a casos difíciles, de modo que la comparación bruta subestima su contribución, y encontró que, una vez considerada esa asignación, se asocian con paces sustancialmente más duraderas (Fortna, 2008). Su trabajo anterior sobre ceses al fuego entre Estados había mostrado que el contenido de los acuerdos —zonas desmilitarizadas, comisiones conjuntas, especificidad— también se relaciona con su duración (Fortna, 2004).

La implementación es la otra mitad. Aila Matanock ha estudiado disposiciones que permiten a grupos armados participar en elecciones, con el argumento de que las elecciones repetidas crean ocasiones periódicas en las que actores externos pueden observar el cumplimiento y condicionar apoyo (Matanock, 2017).

```mermaid
flowchart TD
    A[Crisis o guerra en curso] --> B{¿Una parte puede imponerse?}
    B -->|Sí| C[Victoria, con o sin términos]
    B -->|No| D{¿Es creíble lo que se prometería?}
    D -->|No| E[Sigue o baja de intensidad]
    D -->|"Sí: garantías y reparto"| F[Acuerdo negociado]
    F --> G{¿Se implementa?}
    G -->|Sí| H[Paz duradera, de calidad variable]
    G -->|No| I[Recaída o violencia por otros actores]
    C --> J{¿Cómo se trata a los vencidos?}
    J -->|Términos cumplidos| H
    J -->|Persecución| K[Orden represivo]
    E --> I
```

### Cuándo se puede negociar

Queda una pregunta anterior a todas las garantías: por qué un acuerdo que fue imposible durante años se vuelve posible en cierto momento. I. William Zartman propuso la idea de madurez (la ocasión en que un conflicto está «maduro» para resolverse): las partes negocian en serio cuando perciben un estancamiento doloroso, en el que ninguna espera ganar escalando y continuar resulta costoso para ambas, y cuando perciben además que existe una salida negociada (Zartman, 1989). La formulación ha sido muy influyente entre mediadores y ha recibido una objeción conocida: corre el riesgo de ser circular, porque la madurez suele diagnosticarse después de que la negociación prosperó.

La manera de salvarla es medir sus componentes con independencia del resultado. El estancamiento puede aproximarse con la estabilidad del control territorial durante un periodo fijado de antemano. El dolor, con bajas, pérdida de financiamiento y deserciones. La percepción de salida, con contactos exploratorios documentados o con cambios en las demandas públicas. Con esas tres series se puede preguntar si la probabilidad de abrir conversaciones sube cuando coinciden, incluyendo todos los periodos en que coincidieron y no se abrió nada.

En el caso conductor, el tratado de regularización de Trujillo de 1820 se deja leer con estas categorías: años de guerra sin decisión final, agotamiento de ambos lados y, del lado español, un cambio político en la península que ordenaba buscar un entendimiento. El armisticio no produjo la paz y la guerra se reanudó en 1821, hasta Carabobo. Eso recuerda que la madurez es, en el mejor de los casos, una condición para negociar, mientras que el contenido negociable es otra cuestión: entre una parte que exigía independencia y otra que no podía concederla, no había reparto que ofrecer.

### Transiciones desde dictaduras

El problema de compromiso reaparece sin guerra civil. Un régimen autoritario que entrega el poder teme juicios, expropiaciones y revancha; una oposición que acepta reglas heredadas teme que esas reglas la dejen gobernando sin poder. O'Donnell y Schmitter describieron la dinámica entre duros y blandos en el régimen, moderados y maximalistas en la oposición, y la función de los pactos como reducción recíproca de la incertidumbre sobre lo más temido.

Terry Lynn Karl examinó los dilemas resultantes en América Latina y advirtió que los mismos pactos que hacen posible la transición pueden congelar privilegios, excluir actores y limitar por décadas lo que la democracia puede decidir (Karl, 1990). Esa tensión no es un defecto de implementación. Las garantías que vuelven aceptable la salida para quien tiene las armas son, por construcción, restricciones para quien llega.

### Reformar antes de la ruptura

La tercera salida es no llegar. Daron Acemoglu y James Robinson formalizaron la idea de que élites enfrentadas a una amenaza revolucionaria creíble pueden extender derechos políticos porque las promesas de redistribución sin cambio institucional no son creíbles: la democratización funciona como dispositivo de compromiso (Acemoglu y Robinson, 2006). Es el mismo problema de Walter, visto antes de que empiece la guerra.

La hipótesis tiene contraevidencia y competidores. Muchas ampliaciones del sufragio respondieron a competencia entre élites, a guerras externas o a cálculos partidistas sin amenaza revolucionaria visible. Ben Ansell y David Samuels, por ejemplo, argumentan que la democratización es con frecuencia empujada por grupos en ascenso que buscan protección frente a la expropiación por una élite autoritaria, lo que predice relaciones con la desigualdad distintas de las del modelo de Acemoglu y Robinson (Ansell y Samuels, 2014). Para la teoría estructural-demográfica de [B08](../B08-teoria-estructural-demografica/README.md), la pregunta equivalente es qué reformas reducen de verdad la presión —acceso de contraélites, alivio popular, solvencia fiscal— y cuáles solo la desplazan en el tiempo.

### Verdad, justicia y reparación

Una salida incluye decidir qué se hace con lo ocurrido: comisiones de verdad, juicios, amnistías, reparaciones, reformas de fuerzas de seguridad. Kathryn Sikkink documentó la expansión de los procesamientos por violaciones de derechos humanos, con América Latina como región protagonista, y argumentó contra la tesis de que esos juicios desestabilizan de manera sistemática a las democracias (Sikkink, 2011). Tricia Olsen, Leigh Payne y Andrew Reiter, con una base amplia de mecanismos, encontraron que ciertas combinaciones se asocian con mejoras mientras que instrumentos aislados pueden no hacerlo (Olsen et al., 2010).

Aquí la selección vuelve a ser severa: se juzga donde se puede juzgar, y poder juzgar es ya indicio de que los perpetradores han perdido fuerza. Y hay un punto que ninguna estimación resuelve: que una amnistía fuera compatible con la estabilidad no establece que fuera justa ni que fuera lícita frente a crímenes que el derecho internacional excluye de ella.

### Medición: duración, umbral y censura

Tres decisiones gobiernan casi cualquier resultado sobre paz duradera. **Cuándo empieza** el reloj: en la firma, en el cese de hostilidades o en el fin del desarme. **Qué lo detiene**: la recaída del mismo par de actores, cualquier conflicto en el territorio o cualquier violencia organizada por sobre un umbral. **Qué se hace con las paces vigentes** al cierre de los datos. Un acuerdo seguido de la violencia de grupos sucesores puede contarse como éxito con la primera definición y como fracaso con la tercera. Todo informe debería mostrar su resultado principal bajo al menos dos combinaciones.

### Frontera: paz para quién

La agenda más activa desagrega. La guerra puede terminar mientras sube el asesinato de líderes comunitarios, mientras la violencia contra mujeres continúa en el hogar o mientras la tierra despojada no vuelve. Datos subnacionales sobre implementación permiten preguntar qué disposiciones se cumplen, dónde y con qué efecto. La dificultad es que los indicadores de calidad se observan peor precisamente donde la calidad es peor: donde denunciar es peligroso, la serie de denuncias baja.

## 🧮 Ejemplo trabajado

![Curva de supervivencia de diez paces ficticias: el 48 % supera los diez años, frente al 30 % que daría contar solo tres de diez](../../assets/diagramas/clases/C109-ejemplo.svg)

Tenemos diez paces **ficticias** posteriores a acuerdos negociados. Duración en años; un signo + indica que seguía vigente al cerrar la base:

$$
2,\; 3,\; 3,\; 5,\; 6+,\; 8,\; 9+,\; 12,\; 15+,\; 20+.
$$

¿Cuál es la probabilidad de que una paz de este tipo supere los diez años?

**Paso 1. Dos respuestas incorrectas.** Contar cuántas pasan de diez: 12, 15+ y 20+, o sea $3/10=30\,\%$. Esto trata a 6+ y 9+ como si hubieran fracasado antes de los diez. La otra: descartar las censuradas menores de diez y calcular $3/8=37{,}5\,\%$, que tira información válida.

**Paso 2. Kaplan-Meier.** En cada año con recaídas, se multiplica por la fracción que sobrevive entre quienes seguían en riesgo.

| Año | En riesgo | Recaídas | Factor | $S(t)$ |
|---|---|---|---|---|
| 2 | 10 | 1 | $9/10$ | 0,900 |
| 3 | 9 | 2 | $7/9$ | 0,700 |
| 5 | 7 | 1 | $6/7$ | 0,600 |
| 8 | 5 | 1 | $4/5$ | 0,480 |
| 12 | 3 | 1 | $2/3$ | 0,320 |

**Paso 3. Leer.** Antes del año 8, la observación censurada en 6 ya salió del conjunto en riesgo, por eso quedan cinco. Entre el año 8 y el 12 no hay recaídas, de modo que

$$
\hat S(10)=0{,}48.
$$

La estimación es **48 %**, considerablemente mayor que las dos cuentas ingenuas.

**Paso 4. Incertidumbre.** Con la fórmula de Greenwood, la varianza es $\hat S^2\sum d_i/[n_i(n_i-d_i)]$. Hasta el año 8 la suma es $\tfrac{1}{90}+\tfrac{2}{63}+\tfrac{1}{42}+\tfrac{1}{20}\approx0{,}117$. El error estándar es $0{,}48\sqrt{0{,}117}\approx0{,}164$. Un intervalo aproximado de 95 % va de **0,16 a 0,80**. Con diez casos, casi cualquier comparación con otro grupo será inconcluyente.

**Paso 5. Sensibilidad a la definición.** Supongamos que la paz censurada en 15 tuvo, en el año 4, una recaída protagonizada por una facción disidente. Con la definición «cualquier conflicto en el territorio», esa observación pasa de 15+ a 4. Se añade una recaída temprana y $\hat S(10)$ baja hasta 0,375. **Una sola decisión de codificación mueve la cifra más de diez puntos.**

**Paso 6. Redactar.** «En esta muestra ficticia de diez acuerdos, la probabilidad estimada de que la paz supere diez años es 0,48 (IC aproximado de 95 %: 0,16 a 0,80), contando solo recaídas entre las partes firmantes. Si se cuentan recaídas protagonizadas por facciones disidentes, la estimación baja a alrededor de 0,38. La cifra describe estos casos y no estima el efecto de negociar frente a alcanzar la victoria, porque los conflictos que se negocian no son los mismos que se ganan».

## 💻 Práctica en código

El programa construye 4.000 posguerras **sintéticas**. Cada una tiene una dificultad, entre 0 y 1, que eleva el riesgo de recaída. Por construcción, desplegar una misión de paz **reduce a la mitad** ese riesgo. Comparamos tres políticas de asignación: al azar, hacia los casos difíciles y hacia los casos fáciles. Para cada una calculamos la tasa de recaída con y sin misión, la diferencia bruta y la diferencia tras comparar dentro de quintiles de dificultad.

```python
import random

def simular(politica, rng, n=4000):
    casos = []
    for _ in range(n):
        d = rng.random()
        if politica == "al azar":
            p_mision = 0.5
        elif politica == "a los dificiles":
            p_mision = 0.05 + 0.90 * d
        else:
            p_mision = 0.95 - 0.90 * d
        m = rng.random() < p_mision
        riesgo = (0.10 + 0.80 * d) * (0.5 if m else 1.0)
        casos.append((d, m, rng.random() < riesgo))
    return casos

def tasa(xs):
    return 100 * sum(xs) / len(xs)

def diferencia(casos):
    con = [r for _, m, r in casos if m]
    sin = [r for _, m, r in casos if not m]
    return tasa(con), tasa(sin)

print("asignacion        con mision  sin mision  diferencia bruta  dentro de quintiles")
for politica in ["al azar", "a los dificiles", "a los faciles"]:
    rng = random.Random(109)
    casos = simular(politica, rng)
    a, b = diferencia(casos)
    ajustada = 0.0
    for q in range(5):
        sub = [c for c in casos if q / 5 <= c[0] < (q + 1) / 5]
        x, y = diferencia(sub)
        ajustada += (x - y) * len(sub) / len(casos)
    print(f"{politica:16s}   {a:6.1f} %    {b:6.1f} %      {a-b:+7.1f}           {ajustada:+7.1f}")
```

Con asignación al azar, la diferencia bruta recupera el efecto verdadero, una reducción de unos 25 puntos en promedio. Cuando las misiones van a los casos difíciles, la diferencia bruta se achica de manera drástica: un evaluador desprevenido concluiría que las misiones sirven de poco. Cuando van a los fáciles, la diferencia se infla muy por encima del efecto real y el mismo evaluador escribiría un informe triunfal. En ambos casos, comparar dentro de quintiles de dificultad devuelve una cifra cercana a la del mundo aleatorizado.

El ajuste funciona aquí porque la dificultad es observable. Esa es la parte que la vida real no concede: diplomáticos y organismos saben cosas sobre la voluntad de las partes que no están en ninguna base. Como extensión, haz que la asignación dependa de una segunda variable que no entregas al analista y que también afecte la recaída, y mide cuánto sesgo sobrevive al ajuste.

## ⚖️ Qué sostiene la evidencia y qué no

Hay hechos firmes sobre la fragilidad de los finales: la recaída en conflicto armado es frecuente, el riesgo es mayor en los primeros años tras la terminación y las terminaciones por simple caída de intensidad son frágiles.

Con menos certidumbre, pero con apoyo, se sostiene que las operaciones de paz, las garantías de terceros y el reparto de poder en varias dimensiones se asocian con paces más duraderas. La asociación ha resistido esfuerzos serios por considerar la selección, es decir, que esos instrumentos se aplican a casos distintos de los demás, aunque quedan dudas sobre las magnitudes y sobre qué componentes importan.

Se discute si las victorias producen paces más estables que los acuerdos una vez descontado qué guerras se ganan; los efectos de juicios y amnistías sobre la estabilidad y los derechos; la validez general de la democratización como respuesta a una amenaza revolucionaria; y si los diseños se pueden transferir de una región a otra.

Hay afirmaciones que de esta evidencia no se siguen. No existe una fórmula de acuerdo. Paz duradera no equivale a paz justa, y la estabilidad de un orden no legitima la violencia con que se fundó. Pedir a las víctimas que renuncien a verdad o justicia no es un precio técnicamente necesario. Y la victoria no resulta recomendable solo porque algunas fueron seguidas de ausencia de guerra: esa serie incluye paces obtenidas mediante masacres y persecución, que la variable de duración no registra.

## 🌎 Desde Chile y América Latina

Centroamérica ofrece tres salidas negociadas comparables. En El Salvador, los Acuerdos de Chapultepec de 1992 combinaron desmovilización, verificación de Naciones Unidas, reforma policial y conversión de la guerrilla en partido, que llegó a gobernar en 2009. En Guatemala, los acuerdos de 1996 cerraron una guerra cuya comisión de esclarecimiento documentó actos de genocidio contra población maya, con implementación muy débil de sus componentes socioeconómicos. Nicaragua salió de la guerra de los años ochenta a través de elecciones en 1990. Los tres evitaron la reanudación de la guerra entre las partes originales por largos periodos, y difieren mucho en homicidios posteriores, derechos y trayectoria de régimen.

Colombia es el laboratorio más documentado. El Frente Nacional, desde 1958, fue un reparto de poder entre los dos partidos tradicionales que redujo la violencia partidista y excluyó a otros. El acuerdo de 2016 con las FARC fue rechazado en plebiscito, renegociado y ratificado por el Congreso, e incluyó un sistema de verdad, justicia y reparación. Su posguerra muestra a la vez desarme masivo del grupo firmante, disidencias, otros actores armados y asesinatos de excombatientes y líderes sociales: según qué reloj se use, es paz o no lo es.

Chile aporta una transición pactada en sentido amplio. El plebiscito del 5 de octubre de 1988 siguió el itinerario de la Constitución de 1980, las reformas de 1989 fueron negociadas y la dictadura entregó el gobierno en 1990 conservando enclaves: senadores designados, inamovilidad de comandantes en jefe, un sistema electoral diseñado para sobrerrepresentar a la segunda fuerza y una ley de amnistía de 1978 vigente. Buena parte de esos enclaves políticos fue removida con las reformas de 2005 y el sistema binominal fue reemplazado en 2015. En paralelo, la Comisión Rettig informó en 1991, la Comisión Valech sobre prisión política y tortura en 2004 y los tribunales, con avances y retrocesos, procesaron a cientos de agentes. Leído con esta clase, el caso permite preguntar por cada garantía qué compromiso hacía posible, cuánto duró, a quién costó y qué habría ocurrido sin ella, sabiendo que la última pregunta se responde solo con contrafácticos discutibles.

## 🛠️ Taller y ejercicios

**Taller final del bloque: la anatomía de un conflicto.** Elige un conflicto armado o una crisis de régimen, idealmente de América Latina, y escribe un informe de unas seis páginas con: una cronología de no más de una página, con fuentes; cifras de muertes u otros daños con sus rangos, la definición detrás de cada una y ninguna comparación entre definiciones distintas; la clasificación del episodio como guerra, revolución, golpe, colapso o combinación, con sujeto preciso; dos teorías del bloque aplicadas, cada una con una predicción que podría fallar en el caso; la salida, con la fecha en que echas a andar el reloj, tu definición de recaída y duración y calidad evaluadas por separado, y un párrafo final sobre qué dirían del informe dos personas que vivieron el conflicto en lados distintos, y qué parte de esa objeción aceptas. Tómate las sesiones que necesites. Si lo haces con otras personas, pide que lo lea alguien que simpatice con el bando que a ti menos te simpatiza.

**Ejercicio 1 (básico).** Clasifica como victoria, acuerdo, transición pactada o caída de intensidad: (a) un ejército rebelde toma la capital; (b) los combates entre un grupo y el Estado bajan de 25 muertes anuales sin firmarse nada; (c) partidos de oposición y sectores de una dictadura acuerdan elecciones y garantías.

<details>
<summary>Solución</summary>

(a) Victoria, a lo que conviene añadir qué trato recibieron los vencidos. (b) Terminación por caída de intensidad, con riesgo alto de ser una oscilación alrededor del umbral. (c) Transición pactada, con la tarea adicional de identificar qué actores quedaron fuera del pacto.

</details>

**Ejercicio 2 (básico-intermedio).** Calcula la estimación de Kaplan-Meier de sobrevivir más de 5 años con los datos ficticios: 1, 4, 4+, 6, 7+.

<details>
<summary>Solución</summary>

Año 1: cinco en riesgo, una recaída, factor $4/5$. Año 4: cuatro en riesgo, una recaída, factor $3/4$; por convención, la censura en 4 se considera posterior a la recaída del mismo año. No hay más recaídas hasta el año 6. Entonces $\hat S(5)=0{,}8\times0{,}75=0{,}60$.

</details>

**Ejercicio 3 (intermedio).** En una base ficticia, 40 % de las posguerras con misión recae y 38 % de las posguerras sin misión recae. Un titular dice que las misiones no sirven. Construye una tabla con dos niveles de dificultad en la que la misión reduzca la recaída 15 puntos en cada nivel y el agregado sea aproximadamente el descrito.

<details>
<summary>Solución</summary>

Supón que entre los casos difíciles la recaída es 60 % sin misión y 45 % con misión, y entre los fáciles 29 % sin y 14 % con. Si las posguerras sin misión son en 29 % difíciles, su recaída agregada es $0{,}29\times60+0{,}71\times29\approx38\,\%$. Si las que reciben misión son en 84 % difíciles, su agregado es $0{,}84\times45+0{,}16\times14\approx40\,\%$. En cada estrato la misión reduce 15 puntos y el agregado sugiere un leve aumento. Es la paradoja de Simpson generada por asignación a casos difíciles.

</details>

**Ejercicio 4 (intermedio-avanzado).** Para un acuerdo de paz que conozcas, identifica el momento de máxima vulnerabilidad de la parte que se desarma, la garantía prevista y una observación que mostraría que la garantía no era creíble.

<details>
<summary>Solución</summary>

Ejemplo con el acuerdo colombiano de 2016: el momento crítico fue la concentración de combatientes en zonas transitorias y la entrega de armas. Entre las garantías estuvieron la verificación de Naciones Unidas, esquemas de seguridad y participación política garantizada por un periodo. Mostrarían falta de credibilidad una tasa de homicidio de excombatientes sustancialmente mayor que la de poblaciones comparables, salidas de mandos hacia disidencias tras incumplimientos identificables y correlación entre incumplimiento local y rearme local. Cada observación requiere fuente y denominador.

</details>

**Ejercicio 5 (avanzado).** Formula predicciones divergentes del modelo de Acemoglu y Robinson y del argumento de Ansell y Samuels sobre qué tipo de desigualdad debería preceder a una democratización.

<details>
<summary>Solución</summary>

En el modelo de Acemoglu y Robinson, la democratización es más probable con desigualdad intermedia: con poca no hay demanda suficiente y con mucha la élite prefiere reprimir; el actor que presiona es la mayoría que espera redistribución. En Ansell y Samuels, importa distinguir: la desigualdad de ingreso asociada al ascenso de grupos industriales y medios puede favorecer la democratización, porque esos grupos quieren protección frente al Estado, mientras que la desigualdad en la tierra la dificulta. Un caso con desigualdad de ingreso creciente, sector exportador o industrial en ascenso y baja amenaza revolucionaria que democratice favorecería la segunda lectura. Uno con movilización popular amenazante e inmediata anterior a la reforma favorecería la primera.

</details>

## ⚠️ Errores frecuentes

**Evaluar arreglos sin modelar su asignación.** Comparar recaídas con y sin misión, o con y sin acuerdo, mezcla el efecto con la razón por la que se eligió: las misiones van a los casos difíciles.

**Ignorar la censura.** Una paz vigente no es un éxito definitivo ni un caso descartable; es un caso que todavía no se resolvió.

**Confundir firma con implementación.** Lo que puede sostener la paz son disposiciones cumplidas, y la codificación debe separar ambas cosas.

**Medir solo duración.** Sin indicadores de calidad, el orden represivo más eficaz aparece como el mejor resultado.

**Cambiar de reloj según la tesis.** La definición de recaída debe fijarse antes de ver qué le hace a la conclusión.

**Cerrar el relato en el acuerdo.** La pregunta por quién pagó la salida forma parte del análisis y suele tener respuesta documentada.

## ✅ Autoevaluación y rúbrica

Ponte en la silla de quien tiene que decidir mañana si entrega su fusil. Desde ahí, y con lo que aprendiste, escribe:

1. ¿Por qué el desarme crea un problema de compromiso?
2. ¿Qué encontró Fortna sobre la asignación de operaciones de paz y por qué importa?
3. ¿Qué advierte Karl sobre las transiciones pactadas?
4. En el ejemplo trabajado, ¿por qué la estimación de Kaplan-Meier fue mayor que las cuentas ingenuas?
5. En la práctica en código, ¿qué ocurre con la diferencia bruta bajo cada política de asignación?
6. Da un caso en que duración y calidad de la paz ordenen de manera opuesta dos salidas.

La anatomía del conflicto se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Cronología y fuentes | 15 % | Sin fuentes | Fuentes por hecho central | Discrepancias entre fuentes señaladas |
| Cifras con rangos | 25 % | Puntos únicos | Rangos y definiciones | Explica por qué difieren |
| Clasificación | 15 % | Etiqueta suelta | Con criterio | Con sujeto institucional y casos de frontera |
| Dos teorías | 25 % | Enumeradas | Aplicadas | Con predicción que podría fallar |
| Salida y calidad | 20 % | Solo fecha final | Duración y calidad | Distribución de costos y objeción situada |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un acuerdo puede no sostenerse porque una parte no puede prometer de forma creíble que no abusará después.
> - Comparar casos con y sin acuerdo mezcla su efecto con la razón por la que se firmó.
> - Firmar no es lo mismo que implementar.
> - Una paz que sigue vigente hoy todavía puede romperse.
> - Si solo mides duración, el orden más represivo puede parecer el mejor.
>
> **Si te quedas con una sola idea:** antes de decir que una salida funcionó, pregunta cuánto duró, para quién y quién la pagó.
>
> 💡 **Tip:** Lee primero el problema de compromiso; casi todo lo demás se ordena desde ahí.
>
> 💡 **Tip:** Elige un acuerdo que conozcas y pásalo por los errores frecuentes del final.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Acemoglu, D., Robinson, J. A. (2006). *Economic Origins of Dictatorship and Democracy*. Cambridge University Press. — Democratización como compromiso ante amenaza. Leer los primeros capítulos.
- Ansell, B. W., Samuels, D. J. (2014). *Inequality and Democratization: An Elite-Competition Approach*. Cambridge University Press. — Argumento rival sobre desigualdad y democratización. Leer el capítulo teórico.
- Fortna, V. P. (2004). *Peace Time: Cease-Fire Agreements and the Durability of Peace*. Princeton University Press. — Contenido de acuerdos y duración. Leer el diseño.
- Fortna, V. P. (2008). *Does Peacekeeping Work? Shaping Belligerents' Choices after Civil War*. Princeton University Press. — Operaciones de paz con atención a la selección. Lectura central.
- Hartzell, C. A., Hoddie, M. (2007). *Crafting Peace: Power-Sharing Institutions and the Negotiated Settlement of Civil Wars*. Pennsylvania State University Press. — Dimensiones del reparto de poder. Leer la tipología.
- Karl, T. L. (1990). *Dilemmas of Democratization in Latin America*. Comparative Politics. — Costos de los pactos. Leer completo.
- Kreutz, J. (2010). *How and when armed conflicts end: Introducing the UCDP Conflict Termination dataset*. Journal of Peace Research. — Categorías de terminación. Leer las definiciones.
- Licklider, R. (1995). *The Consequences of Negotiated Settlements in Civil Wars, 1945–1993*. American Political Science Review. — Comparación clásica entre victoria y acuerdo. Leer con sus advertencias.
- Matanock, A. M. (2017). *Electing Peace: From Civil Conflict to Political Participation*. Cambridge University Press. — Elecciones como mecanismo de cumplimiento. Leer el argumento.
- O'Donnell, G., Schmitter, P. C. (1986). *Transitions from Authoritarian Rule: Tentative Conclusions about Uncertain Democracies*. Johns Hopkins University Press. — Texto clásico sobre transiciones y pactos. Leer completo, es breve.
- Olsen, T. D., Payne, L. A., Reiter, A. G. (2010). *Transitional Justice in Balance: Comparing Processes, Weighing Efficacy*. United States Institute of Peace Press. — Evaluación comparada de mecanismos de justicia transicional. Leer el diseño de la base.
- Sikkink, K. (2011). *The Justice Cascade: How Human Rights Prosecutions Are Changing World Politics*. W. W. Norton. — Juicios por violaciones de derechos humanos. Leer los capítulos latinoamericanos.
- Toft, M. D. (2010). *Securing the Peace: The Durable Settlement of Civil Wars*. Princeton University Press. — Defensa del papel del sector de seguridad. Leer junto con Fortna.
- Walter, B. F. (2002). *Committing to Peace: The Successful Settlement of Civil Wars*. Princeton University Press. — Problema de compromiso y garantías. Lectura central.
- Zartman, I. W. (1989). *Ripe for Resolution: Conflict and Intervention in Africa*. Oxford University Press. — Estancamiento doloroso y madurez para negociar. Leer el capítulo conceptual.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C108 · Contagio regional y olas de protesta](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C110 · Paleoclima y reconstrucción ambiental →](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
