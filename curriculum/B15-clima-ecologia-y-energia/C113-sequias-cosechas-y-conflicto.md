<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C112 · Energía y la escala de las sociedades](../B15-clima-ecologia-y-energia/C112-energia-y-la-escala-de-las-sociedades.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C114 · Pandemias en la larga duración →](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
<!-- /nav -->

# C113 · Sequías, cosechas y conflicto: qué muestra la evidencia

> **Bloque:** [B15 · Clima, ecología y energía](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — muchos estudios encuentran asociaciones entre anomalías climáticas y violencia, pero su tamaño, su generalidad y sus mecanismos se disputan, y el clima parece ser un factor menor que otros en la mayoría de los conflictos armados.

![Siria y Chile central: dos sequías graves con desenlaces distintos, separados por todo lo que la sequía encuentra](../../assets/diagramas/clases/C113.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una historia muy fácil de contar: no llueve, se pierde la cosecha, sube el pan y la gente se amotina. La clase te muestra qué falta para poder decir que la sequía causó el conflicto, empezando por contar también las sequías en que no pasó nada.
>
> **Piénsalo así.** Imagina que dices que te resfrías cada vez que sales sin chaqueta. Para saberlo no basta acordarte de los resfríos: tienes que contar también los días en que saliste sin chaqueta y no te pasó nada, y las veces que te resfriaste bien abrigado.
>
> **Al terminar vas a poder** diseñar una prueba de si una sequía aumenta el conflicto y reconocer cuándo alguien solo alineó fechas a ojo.
<!-- /intro -->

## 🏛️ Caso de apertura

Entre aproximadamente 2007 y 2010, Siria sufrió una sequía muy severa, que golpeó con fuerza la agricultura del noreste. En marzo de 2011 comenzaron las protestas que derivaron en una de las guerras civiles más destructivas de este siglo. En 2015, Colin Kelley y coautores publicaron un artículo que conectaba las dos cosas: argumentaron que el cambio climático de origen humano había hecho más probable una sequía de esa severidad, y que la sequía, sumada a políticas agrarias y de agua deficientes, había contribuido a la pérdida de medios de vida y a una migración interna hacia las ciudades que alimentó el descontento (Kelley et al., 2015).

El relato tuvo una difusión enorme. Y fue sometido a un examen detallado. Jan Selby, Omar Dahi, Christiane Fröhlich y Mike Hulme revisaron la evidencia eslabón por eslabón y concluyeron que era débil en puntos decisivos: cuestionaron la solidez de la atribución para la zona relevante, el tamaño de la migración inducida por la sequía, con cifras muy repetidas que tenían respaldo frágil, y sobre todo el papel de esos migrantes en el comienzo de las protestas (Selby et al., 2017). La discusión incluyó réplicas, y los autores cuestionados defendieron su argumento en una versión de factor contribuyente.

Este caso es la mejor entrada posible a la clase porque contiene todo. Hay un shock ambiental real y medido. Hay un conflicto real. Hay mecanismos plausibles. Hay políticas públicas que mediaron, incluida la reducción de subsidios. Hay un régimen cuya respuesta a las protestas fue una variable causal de primer orden. Y hay un problema de diseño: se trata de **un caso elegido porque terminó en guerra**. Otros países de la región sufrieron sequías en años cercanos con desenlaces distintos.

El conductor del bloque nos ofrece el contraste natural. Chile central vive desde 2010 una megasequía excepcional. Hubo conflictos por el agua, algunos muy duros, y en 2019 un estallido social de gran magnitud. No hubo guerra civil. ¿Qué frase sobre sequía y conflicto es compatible con ambos casos a la vez? Esa es la pregunta que organiza las tres horas.

## 🎯 Propósito

Siria y Chile central te ponen en un aprieto útil. Si dices que las sequías provocan guerras, tienes que explicar a Chile. Si dices que no tienen nada que ver, tienes que explicar por qué tanta gente seria encuentra más violencia en los años anómalos. La frase que sirve está en algún punto intermedio, y llegar a ella es un trabajo de diseño mucho antes que de opinión.

Lo difícil es que la historia se cuenta sola: no llueve, se pierde la cosecha, sube el pan, la gente se amotina, cae el gobierno. Cada eslabón es plausible. Para saber si la sequía puso algo hay que contar lo que el relato deja fuera, es decir, las sequías sin rebelión y las rebeliones sin sequía, y asegurarse de que no llamaste seco a un año porque ya sabías que había terminado mal.

Vas a empezar con una tabla de dos por dos, de esas que caben en una servilleta, y vas a ir endureciéndola: un intervalo, un placebo con sequías que todavía no han ocurrido, una comparación dentro de la misma década, los mecanismos por separado. Con eso podrás leer la disputa entre Hsiang, Burke y Miguel y Buhaug sin tener que elegir bando por simpatía, y escribir una conclusión que diga cuánto, dónde, con qué incertidumbre y por qué vía.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Construir** un panel región-año que incluya años secos sin conflicto y conflictos en años no secos.
2. **Calcular** riesgo relativo y diferencia de riesgos, y explicar por qué pueden sugerir lecturas distintas.
3. **Estimar** un efecto con desviaciones dentro de región y ejecutar una prueba placebo con sequía futura.
4. **Distinguir** mecanismos de ingreso, de precios, fiscales y de movilidad, con la evidencia propia de cada uno.
5. **Identificar** selección de casos sobre la variable dependiente y sesgo de disponibilidad en la literatura.
6. **Resumir** con equidad la controversia contemporánea sobre clima y conflicto.
7. **Diseñar** un estudio de sequía en Chile con un caso comparable sin crisis.

**Prerrequisitos:** panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), diseños cuasiexperimentales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)) y paleoclima y reconstrucción ambiental ([C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md)). Se apoya en trampas maltusianas ([C111](../B15-clima-ecologia-y-energia/C111-trampas-maltusianas-y-la-respuesta-de-boserup.md)) y dialoga con guerras civiles ([C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md)) y con la predicción de conflicto ([C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md)).

## 🧩 Conceptos clave

**Shock climático.** Es un año en que el tiempo se aparta de lo habitual en ese mismo lugar: mucho menos lluvia de lo que suele caer allí, no menos lluvia que en otra región. Se mide como una anomalía estandarizada, que significa restar el promedio de la propia región en un periodo de referencia declarado y dividir por su variabilidad habitual, para la estación que importa. La confusión más frecuente es llamar shock a la aridez. Una región árida no sufre un shock por serlo, y comparar regiones áridas con húmedas mezcla el efecto de la sequía con todo lo demás que distingue a esos lugares.

**Selección sobre la variable dependiente.** Es elegir los casos por el desenlace que se quiere explicar; por ejemplo, estudiar solo las sociedades que terminaron en guerra para averiguar qué causa las guerras. En un análisis cuantitativo se detecta preguntando si la probabilidad de que una región-año entre al análisis depende de que haya habido conflicto. Estudiar a fondo un motín para reconstruir cómo ocurrió es perfectamente legítimo; lo que ese motín solo no puede decir es cuánto aumentó la sequía la probabilidad de amotinarse.

**Prueba placebo con adelantos.** Es un chequeo de honestidad: se estima el «efecto» de una sequía que todavía no ha ocurrido sobre un conflicto que ya ocurrió. Si el método encuentra un efecto donde no puede haberlo, algo anda mal en el método. En la práctica, se reemplaza la sequía del año $t$ por la del año $t+k$, con $k$ lo bastante grande como para excluir que la gente haya anticipado el problema, y se verifica que el coeficiente sea cercano a cero. Si el desenlace fuese el precio de los futuros agrícolas, una sequía prevista sí podría afectarlo por anticipación, y ahí el placebo no sirve.

**Mecanismo de costo de oportunidad.** Es la idea de que cuando el ingreso agrícola cae, a una persona le cuesta menos tomar las armas o robar, porque pierde menos al hacerlo. Si el mecanismo opera, el shock reduce ingresos o empleo y el aumento de la violencia se concentra justo donde esa reducción es mayor. Pero puede fallar: si la sequía también reduce lo que hay para saquear y los caminos por donde se mueve una fuerza armada, la violencia puede bajar aun cuando el costo de oportunidad haya caído.

**Multiplicador de amenazas.** Es la expresión que se usa para decir que el clima no origina los conflictos pero agrava riesgos que ya venían de otras causas. Lo serio de la idea es que se pueda contrastar: el efecto del shock debe depender de algo medido antes, como la exclusión política de un grupo, un conflicto previo o la dependencia de la agricultura, y eso se prueba con una interacción entre ese factor y la sequía. Si se llama multiplicador a cualquier caso en que la sequía fue seguida de problemas, la hipótesis se vuelve irrefutable y deja de decir algo.

**Riesgo relativo y diferencia de riesgos.** Son dos maneras de decir cuánto cambia la probabilidad de algo. El riesgo relativo es el cociente entre la probabilidad con shock y sin él; la diferencia de riesgos es su resta. Informar que la sequía «duplica el riesgo» sin decir que lo lleva de 1 % a 2 % hace imaginar un fenómeno muy distinto del estimado: el relativo se ve grande, la diferencia, pequeña. Por eso conviene dar siempre las dos.

## 📖 Desarrollo

### Origen intelectual: de la subsistencia al panel

Que el hambre produzca desorden es una idea tan antigua como la política de abastos. En la historiografía del siglo XX, el motín de subsistencia se volvió objeto central, con una advertencia temprana de la historia social: la escasez por sí sola no explica quién protesta ni cómo, porque median ideas sobre el precio justo, sobre las obligaciones de la autoridad y sobre lo que es tolerable. Esa advertencia sigue siendo la mejor crítica de muchas regresiones.

La versión cuantitativa moderna tiene dos raíces. Una es económica. Edward Miguel, Shanker Satyanath y Ernest Sergenti usaron variaciones en la lluvia como instrumento para el crecimiento económico en países de África subsahariana y estimaron que caídas del ingreso aumentan de manera considerable la probabilidad de conflicto civil (Miguel, Satyanath y Sergenti, 2004). El artículo definió una plantilla: usar la variación de la lluvia de un año a otro como fuente de variación plausiblemente exógena, es decir, que no depende de lo que hagan las sociedades, dentro de cada país. La estrategia instrumental (usar la lluvia como palanca para llegar al ingreso, que no se puede variar a voluntad) requiere que la lluvia afecte al conflicto solo a través del ingreso, supuesto que después se cuestionó, entre otras razones porque la lluvia afecta directamente a caminos y operaciones.

La otra raíz es de larga duración. David Zhang y coautores correlacionaron reconstrucciones de temperatura con series de guerras, precios y población durante varios siglos y argumentaron que los periodos fríos se asociaron con más guerra y con declive demográfico, por la vía de la producción agrícola (Zhang et al., 2007). Es cliodinámica en sentido pleno, con sus virtudes y con sus riesgos: series muy agregadas, suavizadas y autocorrelacionadas, en las que dos curvas pueden parecerse por muchas razones.

### La controversia contemporánea

En 2009, Marshall Burke y coautores reportaron que los años más cálidos se asociaban con mayor incidencia de guerra civil en África y proyectaron aumentos sustanciales con el calentamiento futuro (Burke et al., 2009). Halvard Buhaug respondió al año siguiente mostrando que el resultado era sensible a la definición del conflicto, a la muestra y a la especificación, y sostuvo que la guerra civil africana se explica por factores políticos y económicos, con poca señal climática robusta (Buhaug, 2010).

En 2013, Solomon Hsiang, Marshall Burke y Edward Miguel publicaron en *Science* un metaanálisis, es decir, un estudio que reúne y combina los resultados de muchos estudios, de decenas de estudios cuantitativos, desde violencia interpersonal hasta colapso institucional, y concluyeron que desviaciones climáticas de una desviación estándar (un apartamiento típico respecto de lo habitual) se asocian con aumentos apreciables tanto de la violencia interpersonal como, con mayor magnitud, del conflicto entre grupos (Hsiang, Burke y Miguel, 2013). La respuesta fue un comentario firmado por un grupo amplio de investigadores, que cuestionó la selección de estudios, la mezcla de desenlaces y escalas heterogéneas, la dependencia entre muestras y la interpretación de un efecto promedio único (Buhaug et al., 2014).

Años después, Katharine Mach y coautores organizaron un ejercicio en que se interrogó de manera estructurada, por separado y con reglas comunes, a especialistas de posiciones opuestas. El resultado es probablemente la mejor fotografía disponible del estado de la cuestión: acuerdo en que la variabilidad y el cambio climático han influido en el riesgo de conflicto armado dentro de los países, juicio de que esa influencia ha sido pequeña en comparación con otros factores, como capacidad estatal baja o desarrollo insuficiente, y mucha incertidumbre sobre los mecanismos (Mach et al., 2019).

Hay un problema adicional sobre qué se estudia. Courtland Adams y coautores mostraron que la literatura sobre clima y conflicto se concentra desproporcionadamente en lugares que ya tienen conflicto, en países accesibles en inglés y en pocas regiones, mientras que sitios muy vulnerables al clima y pacíficos reciben poca atención (Adams et al., 2018). Es selección sobre la variable dependiente a escala de un campo entero.

### Mecanismos: cuatro vías y sus firmas

Que un coeficiente exista no dice por qué. Conviene separar al menos cuatro vías, porque cada una deja huellas distintas.

La vía del **ingreso agrícola** predice que el efecto se concentre en la estación de crecimiento de los cultivos relevantes, en regiones de secano y en población dependiente de la agricultura. La vía de los **precios urbanos** predice protesta en ciudades, fechada después de alzas del pan o del grano, y atenuada donde hay importación o control de precios. La vía **fiscal** predice que el conflicto siga a intentos de mantener la recaudación en un año malo: la violencia aparece cuando llega el cobrador. La vía de la **movilidad** predice tensión en los lugares de destino de población desplazada o en corredores pastoriles, con retardo.

El diagrama ordena las vías y añade los moderadores que deciden si se activan.

```mermaid
flowchart TD
    S[Sequía en la estación relevante] --> C[Caída de la cosecha]
    R[Riego, existencias, importación] -->|amortiguan| C
    C --> I[Menor ingreso rural]
    C --> P[Alza de precios urbanos]
    C --> F[Menor base tributaria]
    I --> M[Desplazamiento de población]
    I --> V1[Costo de oportunidad menor]
    P --> V2[Motín de subsistencia]
    F --> V3[Conflicto en torno a la recaudación]
    M --> V4[Tensión en lugares de destino]
    V1 --> X{Capacidad estatal, representacion y conflicto previo}
    V2 --> X
    V3 --> X
    V4 --> X
    X -->|Respuesta eficaz| N[Malestar sin violencia organizada]
    X -->|Represión o ausencia| K[Violencia colectiva]
```

El nodo de la última bifurcación es la razón por la que Siria y Chile pueden figurar en la misma teoría. La misma caída de recursos pasa por Estados con capacidades, coaliciones y repertorios de respuesta muy distintos.

### Evidencia histórica con buen diseño

La historia ofrece algunos de los mejores diseños, porque permite observar mediadores que cambian. Ruixue Jia estudió revueltas campesinas en China durante varios siglos y preguntó si el efecto de los shocks meteorológicos cambió con la introducción del camote, un cultivo más resistente a la sequía. Encontró que las sequías aumentaban la probabilidad de revuelta y que ese efecto se redujo de manera sustancial donde y cuando el camote estaba disponible (Jia, 2014).

El diseño merece atención porque contrasta el mecanismo. Una correlación entre sequía y revuelta podría deberse a muchas cosas. Que la correlación se debilite precisamente con una tecnología que protege la cosecha en años secos es difícil de explicar sin la vía agrícola. Es el tipo de predicción arriesgada que un estudio histórico debería buscar: un moderador que la teoría señala de antemano y cuya variación es observable.

### Medición: seis decisiones que cambian el resultado

Quien construya un estudio propio tomará, lo quiera o no, seis decisiones. La **unidad espacial**: provincias grandes diluyen sequías locales y municipios pequeños multiplican errores de asignación. La **estación**: la lluvia anual puede ser normal y haber fallado el mes decisivo. El **umbral o la forma funcional**: déficit continuo, decil seco, duración acumulada. El **rezago**: conflicto en el mismo año, en el siguiente o tras varios años. El **desenlace**: motín, pleito por agua, bandolerismo y guerra civil no son intensidades de una misma cosa. Y la **fuente del desenlace**: actas judiciales, prensa o correspondencia militar registran violencias distintas y con distinta probabilidad.

Cada decisión tiene alternativas razonables; con seis decisiones y tres opciones en cada una hay 729 especificaciones posibles. Un investigador que pruebe veinte y publique la mejor encontrará un efecto del clima en datos sin ninguno. Las defensas son las de [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) y [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md): registro de decisiones con fecha, especificación principal fijada antes de ver el desenlace y multiverso reportado.

### Frontera: duración, adaptación y lo que no ocurrió

Tres preguntas abiertas interesan especialmente a la cliodinámica. La primera es la **duración**. La mayor parte de los diseños de panel identifica efectos de años anómalos. Una megasequía de diez o quince años es otro tratamiento: agota amortiguadores, induce adaptación, cambia la propiedad y puede seleccionar quién se queda. No es obvio que su efecto sea la suma de diez efectos anuales, ni siquiera que tenga el mismo signo.

La segunda es la **interacción con ciclos seculares**. Una hipótesis estructural-demográfica diría que la misma sequía tiene consecuencias distintas en una fase de expansión y en una fase de presión alta con élites en competencia y fisco débil ([C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md)). Es contrastable en principio con un moderador medido antes del shock, y muy fácil de arruinar clasificando la fase después de conocer el desenlace.

La tercera es el **archivo de los no eventos**. Las sequías sin crisis dejan menos literatura que las sequías con crisis. Encontrarlas exige partir de la reconstrucción climática y después ir a preguntar qué pasó, en ese orden. Buena parte del valor de un historiador en este campo está ahí: documentar cómo se evitó algo.

## 🧮 Ejemplo trabajado

![Cien años ficticios en cuadros: motines en 8 de 25 años secos y en 12 de 75 años no secos](../../assets/diagramas/clases/C113-ejemplo.svg)

Partamos como suele partir la investigación: con una lista de motines. Los datos son **ficticios** y corresponden a cien años de una provincia imaginaria.

**Paso 1. La evidencia seductora.** Un archivo registra 20 años con motín de subsistencia. Se revisa la reconstrucción climática y resulta que 8 de esos 20 años fueron secos. Titular provisional: «El 40 % de los motines ocurrió en años de sequía».

**Paso 2. Completar la tabla.** La cifra no significa nada hasta saber cuántos años secos hubo en total. Se cuenta: 25 de los 100 años fueron secos.

| (ficticio) | Con motín | Sin motín | Total |
|---|---|---|---|
| Año seco | 8 | 17 | 25 |
| Año no seco | 12 | 63 | 75 |
| Total | 20 | 80 | 100 |

**Paso 3. Calcular riesgos.** La probabilidad de motín en año seco es $8/25=32\%$ y en año no seco, $12/75=16\%$. El riesgo relativo es 2 y la diferencia de riesgos, 16 puntos porcentuales.

**Paso 4. Leer las dos magnitudes.** «La sequía duplica el riesgo de motín» es verdadero en esta tabla. También es verdadero que dos de cada tres años secos pasaron sin motín y que la mayoría de los motines ocurrió en años no secos. Una redacción honesta contiene las tres frases.

**Paso 5. Poner un intervalo.** El error estándar aproximado del logaritmo del riesgo relativo es

$$
\sqrt{\frac1{8}-\frac1{25}+\frac1{12}-\frac1{75}}\approx\sqrt{0{,}155}\approx 0{,}394.
$$

El intervalo de 95 % es $\exp(\ln 2\pm 1{,}96\cdot 0{,}394)$, es decir, aproximadamente **de 0,92 a 4,3**. Con un siglo de datos, el intervalo incluye la ausencia de efecto y también un efecto de cuadruplicación. Además, este cálculo trata los años como independientes, lo que probablemente lo hace demasiado estrecho.

**Paso 6. Hacer el placebo.** Se repite la tabla usando la sequía de tres años *después* de cada año. Supongamos que el riesgo de motín resulta 28 % cuando tres años más tarde habrá sequía y 17 % cuando no. Una sequía futura no puede causar un motín presente. Que el placebo dé un riesgo relativo de 1,6 advierte que hay algo más: quizá décadas enteras con más sequías y más motines por razones comunes.

**Paso 7. Comparar dentro de décadas.** Se calcula la diferencia de riesgos dentro de cada década y se promedia. Supongamos que baja de 16 a 7 puntos y que el placebo dentro de décadas cae a 1 punto. La parte de la asociación que se debía a que ciertas décadas fueron a la vez secas y turbulentas ha desaparecido.

**Paso 8. Redactar.** «En esta provincia ficticia, dentro de una misma década, la probabilidad de motín de subsistencia es unos 7 puntos mayor en años secos, con gran incertidumbre. La asociación bruta de 16 puntos incluye variación entre décadas que un placebo con sequías futuras también detecta. La mayoría de los años secos transcurrió sin motín». Comparada con el titular del paso 1, esta frase contiene menos drama y bastante más conocimiento.

## 💻 Práctica en código

El programa fabrica un panel sintético de 40 provincias durante 120 años en el que la sequía tiene un efecto verdadero conocido: suma 5 puntos a la probabilidad de motín. Hay además un confusor: épocas de crisis política que elevan el riesgo de motín y coinciden con periodos más secos. Se comparan tres estimaciones y se ejecuta un placebo con la sequía de tres años después.

```python
import random
from statistics import mean

rng = random.Random(113)
EFECTO, P, T = 0.05, 40, 120
epoca_mala = [1 if (t // 15) % 3 == 1 else 0 for t in range(T)]
datos = []
for p in range(P):
    base = rng.uniform(0.03, 0.15)
    for t in range(T):
        seco = 1 if rng.random() < (0.40 if epoca_mala[t] else 0.17) else 0
        prob = base + EFECTO * seco + 0.12 * epoca_mala[t]
        motin = 1 if rng.random() < prob else 0
        datos.append({"p": p, "t": t, "seco": seco, "motin": motin})

indice = {(d["p"], d["t"]): d for d in datos}
for d in datos:
    f = indice.get((d["p"], d["t"] + 3))
    d["seco_futuro"] = f["seco"] if f else None

def diferencia(filas, x):
    a = [d["motin"] for d in filas if d[x] == 1]
    b = [d["motin"] for d in filas if d[x] == 0]
    return (mean(a) - mean(b), len(filas)) if a and b else (None, 0)

def dentro(filas, x, clave):
    grupos = {}
    for d in filas:
        grupos.setdefault(clave(d), []).append(d)
    num = den = 0.0
    for g in grupos.values():
        dif, n = diferencia(g, x)
        if dif is not None:
            share = mean(d[x] for d in g)
            w = n * share * (1 - share)        # peso de efectos fijos
            num += w * dif; den += w
    return num / den

con_futuro = [d for d in datos if d["seco_futuro"] is not None]
assert len(datos) == P * T and len(con_futuro) == P * (T - 3), "panel incompleto"

esp = [
    ("diferencia bruta",        lambda f, x: diferencia(f, x)[0]),
    ("dentro de provincia",     lambda f, x: dentro(f, x, lambda d: d["p"])),
    ("dentro de periodo (15)",  lambda f, x: dentro(f, x, lambda d: d["t"] // 15)),
]
print(f"efecto verdadero: {100*EFECTO:4.1f} puntos")
print(f"{'especificacion':24s} {'sequia':>7s} {'placebo t+3':>12s}")
for nombre, est in esp:
    print(f"{nombre:24s} {100*est(datos, 'seco'):7.1f} {100*est(con_futuro, 'seco_futuro'):12.1f}")
```

Lee la tabla por filas. La diferencia bruta sobrestima con claridad el efecto verdadero, porque atribuye a la sequía parte de lo que hicieron las épocas de crisis. Comparar dentro de provincia apenas ayuda: el confusor es temporal y común a todas, de modo que los efectos fijos de provincia no lo tocan. Comparar dentro de periodos de quince años lleva la estimación mucho más cerca de los 5 puntos.

La columna del placebo cuenta la misma historia de otra manera. Donde la sequía futura «explica» motines presentes, la especificación está captando algo que no es sequía. Donde el placebo se acerca a cero, hay más razones para confiar. El placebo no coincidirá exactamente con cero en ninguna fila, porque hay ruido muestral, y por eso en un trabajo real se lo acompaña de su intervalo.

Para el taller, cambia tres cosas por separado. Pon `EFECTO` en cero y comprueba qué habría publicado quien use la diferencia bruta. Desalinea los bloques de estimación, usando periodos de 25 años en lugar de 15, y observa cuánto confusor vuelve a entrar. Y conserva en el panel solo las diez provincias con más motines, que es lo que hace un investigador atraído por los casos famosos.

## ⚖️ Qué sostiene la evidencia y qué no

Hay un punto de partida firme: las sequías severas reducen las cosechas donde se cultiva de secano y pueden causar un daño económico y humano grave, y en algunos contextos históricos específicos formaron parte de la cadena que terminó en motines y revueltas. Un escalón más abajo, con evidencia sólida pero menos general, está que la variabilidad climática se asocia con más riesgo de violencia colectiva en sociedades agrarias con poca capacidad de amortiguación. Los estudios históricos con un moderador bien definido, como la llegada de un cultivo resistente, refuerzan la lectura causal por la vía agrícola en sus contextos.

Todo cambia cuando se pregunta por un efecto general del clima sobre el conflicto armado contemporáneo. Aquí se discute cuánto pesa, si tiene sentido promediar desenlaces y escalas tan distintas y qué mecanismos predominan. El juicio de especialistas de posiciones distintas es que su contribución ha sido pequeña frente a otros determinantes, con incertidumbre considerable. También es frágil la evidencia sobre las cadenas largas que pasan por migración causada por la sequía hasta el inicio de una guerra civil concreta; el caso sirio muestra la distancia entre algo plausible y algo demostrado. Y sigue abierta la pregunta por sequías de muy larga duración, de las que hay pocos casos comparables y mucha adaptación de la propia sociedad.

Lo que no puede decirse con esta evidencia es lo siguiente. Que una sequía anterior a una crisis la explique, solo por ser anterior. Que la ausencia de conflicto en una sequía demuestre que el clima es irrelevante. Que las poblaciones de regiones secas sean propensas a la violencia. Ni que invocar el clima reduzca la responsabilidad de gobiernos y actores armados por lo que decidieron.

## 🌎 Desde Chile y América Latina

La megasequía chilena ha estado acompañada de conflictos por agua con nombres propios. La provincia de Petorca se volvió símbolo nacional de la disputa entre comunidades sin agua para consumo, agricultura intensiva de exportación y un régimen de derechos de aprovechamiento transables. La reforma al Código de Aguas promulgada en 2022 reforzó la prioridad del consumo humano tras una larga discusión legislativa. Estos conflictos han tomado formas sobre todo judiciales, administrativas, electorales y de protesta, con episodios de violencia, y muy lejos de una guerra interna.

Para esta clase, el valor del caso está en la estructura comparativa. La sequía cubrió muchas cuencas, mientras que los conflictos intensos se concentraron en algunas. Eso permite preguntar por moderadores observables: concentración de derechos, superficie de frutales en laderas, existencia de juntas de vigilancia operativas, cobertura de agua potable rural. Un diseño razonable compararía provincias con déficits de precipitación similares y distinta estructura de derechos. Ese es el «caso comparable sin crisis» que exige el producto del bloque.

Hacia atrás, el archivo chileno permite ejercicios análogos con sequías coloniales y decimonónicas, combinando reconstrucciones dendroclimáticas con actas de cabildos, pleitos por turnos de agua y registros de precios. La precaución principal es la producción documental: un cabildo conflictivo genera más papeles en años secos *y* más papeles sobre desórdenes.

En el resto de América Latina hay casos que presionan la teoría en direcciones distintas. Las grandes sequías del nordeste brasileño produjeron mortalidad, migración masiva, bandolerismo y movimientos religiosos, con respuestas estatales que incluyeron campos de concentración de retirantes. En México, los años de mala cosecha en torno a 1785-1786 y a 1809 se han discutido en relación con la tensión social anterior a la independencia. En ambos, la pregunta productiva es por qué la misma clase de shock tomó esa forma en ese régimen de propiedad y de autoridad.

## 🛠️ Taller y ejercicios

**Taller: diseñar antes de mirar.** Elige una región chilena y un periodo y, antes de abrir ninguna cronología de conflictos, escribe un protocolo de una página que fije unidad, variable de sequía, estación, rezago, desenlace, fuente y especificación principal. Para cada decisión anota dos alternativas que también te habrían parecido razonables. Después adapta el programa de la práctica para que corra tu especificación sobre datos sintéticos y comprueba que recupera un efecto plantado por ti. Termina buscando un año o una provincia con sequía comparable y sin crisis, y escribe qué fuente consultarías para documentar cómo se evitó. Pon fecha al protocolo y no lo retoques: es el plan de tu estudio de shock ambiental del bloque. Si lo haces con otras personas, que alguien intente obtener el resultado opuesto usando solo tus alternativas razonables.

**Ejercicio 1 (básico).** En 200 años hay 40 secos. Hubo revuelta en 10 años secos y en 24 no secos. Calcula el riesgo de revuelta en cada grupo, el riesgo relativo y la diferencia de riesgos.

<details>
<summary>Solución</summary>

Riesgo en años secos: $10/40=25\%$. En años no secos: $24/160=15\%$. Riesgo relativo: $1{,}67$. Diferencia de riesgos: 10 puntos porcentuales. Tres cuartas partes de los años secos no tuvieron revuelta, y 24 de las 34 revueltas ocurrieron en años no secos.

</details>

**Ejercicio 2 (básico-intermedio).** Un libro estudia siete colapsos políticos y muestra que seis estuvieron precedidos por una sequía en la década anterior. Las sequías, según la misma fuente, ocurren en promedio una vez cada doce años de manera aproximadamente independiente. ¿Qué probabilidad hay de que una década cualquiera contenga al menos una sequía? Comenta.

<details>
<summary>Solución</summary>

Con probabilidad anual $1/12$, la probabilidad de ninguna sequía en diez años es $(11/12)^{10}\approx 0{,}42$, de modo que la de al menos una es alrededor de 58 %. Se esperarían unos cuatro colapsos de siete precedidos por sequía aunque no hubiera ninguna relación. Observar seis es sugerente y débil, y la debilidad aumenta si la definición de sequía o la longitud de la ventana se eligieron después de conocer las fechas.

</details>

**Ejercicio 3 (intermedio).** Dos provincias tienen 50 años de datos cada una. En la provincia A hay 30 años secos con 15 motines y 20 no secos con 10. En la B hay 10 años secos con 1 motín y 40 no secos con 4. Calcula la diferencia de riesgos agregando ambas y dentro de cada una.

<details>
<summary>Solución</summary>

Agregado: en años secos, $16/40=40\%$; en no secos, $14/60\approx 23\%$; diferencia de unos 17 puntos. Dentro de A: $15/30-10/20=0$. Dentro de B: $1/10-4/40=0$. No hay ninguna asociación dentro de las provincias. La diferencia agregada se debe por completo a que A es a la vez más seca y más conflictiva. Es el argumento a favor de efectos fijos por unidad, en su versión mínima.

</details>

**Ejercicio 4 (intermedio-avanzado).** Para la hipótesis «la sequía produce motines por la vía del precio urbano del pan», formula tres predicciones que la distinguirían de la vía fiscal y señala qué hallazgo te haría abandonarla.

<details>
<summary>Solución</summary>

Primera: los motines se concentran en ciudades y villas con mercado de grano y siguen, con semanas o meses de retardo, a alzas documentadas del precio. Segunda: el efecto es menor en puertos que pudieron importar o en ciudades con pósito abastecido. Tercera: los blancos son panaderos, molinos, acaparadores o autoridades de abastos, mientras que en la vía fiscal serían cobradores, estancos o padrones. Se abandonaría la hipótesis si los motines ocurrieran sobre todo en el campo, coincidieran con fechas de cobro tributario y no mostraran relación con el precio.

</details>

**Ejercicio 5 (avanzado).** Un investigador prueba 20 especificaciones independientes sobre datos en los que la sequía no tiene ningún efecto, con nivel de significación de 5 %, y publica si alguna resulta significativa. Calcula la probabilidad de que publique. ¿Qué nivel por prueba mantendría esa probabilidad en 5 %? Comenta el supuesto de independencia.

<details>
<summary>Solución</summary>

La probabilidad de que ninguna sea significativa es $0{,}95^{20}\approx 0{,}358$, de modo que publica con probabilidad aproximada de 64 %. Para mantener la tasa conjunta en 5 % con pruebas independientes se requiere un nivel $1-0{,}95^{1/20}\approx 0{,}00256$ por prueba, cercano al $0{,}05/20=0{,}0025$ de Bonferroni. En la práctica, las especificaciones de un mismo estudio están correlacionadas, lo que reduce el número efectivo de pruebas; la probabilidad de falso hallazgo sería menor que 64 % y todavía muy superior a 5 %.

</details>

## ⚠️ Errores frecuentes

**Partir de la lista de crisis.** Si la muestra se construye desde los conflictos, faltan los años secos tranquilos, que son la mitad de la información. El orden correcto va del clima a lo que ocurrió después.

**Informar solo el riesgo relativo.** Sin la tasa base, «duplica» puede significar cualquier cosa. Se reportan ambos riesgos.

**Elegir ventana y umbral después.** Una sequía «en la década anterior», con umbral flexible, precede a casi todo. Las definiciones se fijan antes.

**Tratar todos los conflictos como uno.** Motines, pleitos, bandolerismo y guerras civiles responden a mecanismos distintos. Sumarlos puede producir un coeficiente sin interpretación.

**Confundir mecanismo plausible con mecanismo demostrado.** Cada eslabón requiere evidencia propia, fechada y localizada. Que la historia cierre no es evidencia.

**Naturalizar la crisis.** Atribuir al clima una hambruna o una guerra puede borrar decisiones de exportación, de cobro o de represión. El diseño debe incluir la respuesta institucional como parte de lo que se explica.

## ✅ Autoevaluación y rúbrica

Mañana lees el titular «La sequía provocó la revuelta». Estas preguntas son lo que deberías poder pensar antes de compartirlo o de indignarte:

1. ¿Qué cuatro celdas necesita, como mínimo, una afirmación de que la sequía aumenta el riesgo de motín?
2. ¿Qué detecta una prueba placebo con sequías futuras?
3. Resume en un párrafo la posición de Hsiang, Burke y Miguel y la objeción de Buhaug y coautores, cada una en su versión fuerte.
4. ¿Por qué el hallazgo de Jia informa sobre el mecanismo y no solo sobre la asociación?
5. ¿Qué sesgo documentan Adams y coautores y cómo afectaría a un metaanálisis?
6. Formula una frase sobre sequía y conflicto que sea compatible a la vez con lo que se sabe de Siria y con lo que se sabe de Chile central.

El protocolo del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Definición previa | 30 % | Decisiones abiertas | Seis decisiones fijadas | Fijadas, fechadas y con alternativas registradas |
| Construcción de la muestra | 25 % | Parte de los conflictos | Panel completo | Incluye plan para documentar no eventos |
| Identificación | 20 % | Correlación bruta | Comparación dentro de unidad o periodo | Añade placebo y prueba de efecto plantado |
| Mecanismo | 15 % | Narrativo | Una vía con predicción | Dos vías con predicciones que difieren |
| Redacción del alcance | 10 % | Causalidad plena | Magnitud con incertidumbre | Magnitud, tasa base y papel de la respuesta institucional |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Hay que partir del clima y mirar qué vino después, no de la lista de crisis.
> - Los años secos y tranquilos son la mitad de la información.
> - Un «duplica el riesgo» no dice nada sin saber cuál era el riesgo normal.
> - Una prueba placebo revisa que una sequía futura no «cause» un conflicto de hoy.
> - Lo que hicieron autoridades e instituciones es parte de la explicación.
>
> **Si te quedas con una sola idea:** para decir que la sequía causó una crisis tienes que mirar también las sequías sin crisis.
>
> 💡 **Tip:** Dibuja la tabla de cuatro casillas (con y sin sequía, con y sin conflicto) y tenla al lado mientras lees.
>
> 💡 **Tip:** Si un método te cuesta, quédate con la pregunta que responde y vuelve a la técnica después.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Miguel, E., Satyanath, S., Sergenti, E. (2004). *Economic shocks and civil conflict: An instrumental variables approach*. Journal of Political Economy. — Plantilla moderna del diseño con lluvia. Leer la defensa de la restricción de exclusión y pensar cómo podría fallar.
- Zhang, D. D., Brecke, P., Lee, H. F., et al. (2007). *Global climate change, war, and population decline in recent human history*. Proceedings of the National Academy of Sciences. — Versión de larga duración. Leer atendiendo al suavizado y la autocorrelación de las series.
- Burke, M. B., Miguel, E., Satyanath, S., et al. (2009). *Warming increases the risk of civil war in Africa*. Proceedings of the National Academy of Sciences. — Resultado influyente sobre temperatura y guerra civil. Leer junto con la respuesta siguiente.
- Buhaug, H. (2010). *Climate not to blame for African civil wars*. Proceedings of the National Academy of Sciences. — Réplica sobre robustez. Leer identificando qué decisiones cambia.
- Hsiang, S. M., Burke, M., Miguel, E. (2013). *Quantifying the influence of climate on human conflict*. Science. — Metaanálisis de referencia. Leer preguntando qué desenlaces se agregan.
- Buhaug, H., Nordkvelle, J., Bernauer, T., et al. (2014). *One effect to rule them all? A comment on climate and conflict*. Climatic Change. — Crítica colectiva al metaanálisis. Leer los argumentos sobre selección e independencia de estudios.
- Mach, K. J., Kraan, C. M., Adger, W. N., et al. (2019). *Climate as a risk factor for armed conflict*. Nature. — Juicio estructurado de especialistas con posiciones opuestas. Buena primera lectura del campo.
- Adams, C., Ide, T., Barnett, J., et al. (2018). *Sampling bias in climate–conflict research*. Nature Climate Change. — Selección de lugares estudiados. Leer antes de escoger un caso propio.
- Jia, R. (2014). *Weather shocks, sweet potatoes and peasant revolts in historical China*. Economic Journal. — Diseño histórico con moderador tecnológico. Leer como modelo para el taller.
- Kelley, C. P., Mohtadi, S., Cane, M. A., et al. (2015). *Climate change in the Fertile Crescent and implications of the recent Syrian drought*. Proceedings of the National Academy of Sciences. — Tesis del caso sirio. Leer separando la parte climática de la parte social del argumento.
- Selby, J., Dahi, O. S., Fröhlich, C., et al. (2017). *Climate change and the Syrian civil war revisited*. Political Geography. — Examen eslabón por eslabón. Leer como ejemplo de auditoría de una cadena causal.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C112 · Energía y la escala de las sociedades](../B15-clima-ecologia-y-energia/C112-energia-y-la-escala-de-las-sociedades.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C114 · Pandemias en la larga duración →](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
