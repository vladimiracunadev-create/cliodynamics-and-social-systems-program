<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C041 · Conflicto, cooperación y prevención](../B07-instituciones-cohesion-y-poder/C041-conflicto-cooperacion-y-prevencion.md) | [Bloque B07](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C043 · Teoría estructural-demográfica →](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) |

🧪 **Práctica del bloque B07:** [Laboratorio](../../labs/B07.md) · [Notebook](../../notebooks/B07.md) · [Evaluación](../../evaluacion/B07.md)
<!-- /nav -->

# C042 · Políticas públicas y evaluación

> **Bloque:** [B07 · Instituciones, cohesión y poder](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — los diseños de evaluación con contrafactual explícito son técnicas establecidas con supuestos conocidos; su aplicación a políticas históricas exige verificar esos supuestos caso por caso.

![Escalera de cuatro peldaños entre una ley escolar y un niño que aprende a leer, con la fuga posible en cada peldaño.](../../assets/diagramas/clases/C042.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta que escuchas todo el tiempo en las noticias: el gobierno hizo algo y después pasó algo, ¿fue gracias a eso? La clase enseña a evaluar una política pública armando la cadena de pasos y buscando con qué compararla, con la expansión de la educación primaria en Chile como caso.
>
> **Piénsalo así.** Empiezas a tomar un jarabe y a la semana se te pasa el resfrío. ¿Fue el jarabe? Los resfríos se pasan solos en una semana. Para saberlo necesitarías a alguien parecido a ti, resfriado igual, que no lo haya tomado.
>
> **Al terminar vas a poder** diseñar la evaluación de una política: qué debía producir, con qué se compara y qué cosas tu análisis no puede asegurar.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1854, alrededor de uno de cada siete habitantes de Chile sabía leer, según el censo de ese año, con todas las cautelas que merece la pregunta censal. Hacia 1920, sabía leer aproximadamente la mitad de la población. Entre ambas fechas, el Estado había creado escuelas normales, dictado una ley que declaraba gratuita la instrucción primaria, organizado cuerpos de visitadores e invertido, en particular durante la bonanza salitrera, en locales y preceptores.

María Loreto Egaña estudió la educación primaria popular del siglo XIX chileno como una práctica de política estatal y mostró la distancia entre la norma y la escuela realmente existente: locales precarios, preceptores mal pagados, asistencia irregular, familias que necesitaban el trabajo de los niños y concepciones de élite sobre qué convenía enseñar a los pobres (Egaña Baraona, 2000). Sol Serrano, Macarena Ponce de León y Francisca Rengifo coordinaron después una historia amplia de la educación en Chile que sitúa la expansión escolar dentro de la construcción del Estado nacional y de sus desigualdades territoriales, sociales y de género (Serrano, Ponce de León y Rengifo, 2012).

Ahora ponte en el lugar de un diputado de 1930 que quiere saber si la ley de obligatoriedad de 1920 funcionó. Un asesor le muestra que la matrícula subió en la década. Otro le recuerda que la matrícula ya subía antes. Un tercero observa que la asistencia efectiva creció menos que la matrícula. Un cuarto, que en esos años hubo migración hacia las ciudades, donde siempre fue más fácil ir a la escuela. Y una inspectora rural le escribe que en su departamento aumentaron los matriculados porque se ordenó a los preceptores inscribir a todos los niños del distrito, asistieran o no.

Los cinco tienen razón, y cada uno ha nombrado un problema distinto de evaluación: el antes-después, la tendencia previa, la diferencia entre producto y resultado, el factor confundente y la corrupción del indicador. Antes de seguir leyendo, escribe qué dato le pedirías a cada uno. Al terminar la clase, compara tu lista con el plan de evaluación que podrías redactar entonces.

## 🎯 Propósito

Si tu lista de datos para los cinco asesores te salió larga, es porque evaluar una política es más difícil que mirar una curva que sube. Las clases anteriores del bloque separaron capacidad, legitimidad, élites, representación y conflicto. Esta las pone a trabajar juntas en la pregunta donde las ideas sobre el Estado se vuelven contrastables: un gobierno hizo algo, después ocurrió algo, ¿lo causó?

Lo que vas a aprender es a diseñar la evaluación de una intervención pública, histórica o actual, con una cadena causal explícita, un contrafactual defendible (es decir, una idea clara de qué habría pasado sin la política) y una declaración de lo que el diseño no puede decir. Eso significa reconstruir la teoría de cambio de la política, separar lo que el Estado entrega de lo que cambia en la gente, elegir entre las comparaciones posibles, comprobar los supuestos de cada método y anticipar cómo se corrompe un indicador cuando se lo convierte en meta. Son herramientas que la economía y la ciencia política usan todos los días y que la historia puede aprovechar con adaptaciones.

El caso es la expansión de la educación primaria en Chile. Entre la fundación de la Escuela Normal de Preceptores en 1842, la ley de instrucción primaria de 1860 y la ley de instrucción primaria obligatoria de 1920, el Estado multiplicó escuelas, formó maestros y terminó por declarar obligatoria la asistencia. En el mismo lapso aumentó la alfabetización, y parece obvio que lo primero produjo lo segundo. Probablemente lo produjo en parte. La clase te enseña a preguntar qué parte, para quiénes, a través de qué eslabón y con qué dato podrías estar equivocado.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Reconstruir** la teoría de cambio de una política y distinguir insumos, actividades, productos y resultados.
2. **Enunciar** el problema fundamental de la inferencia causal en términos de resultados potenciales.
3. **Calcular** e interpretar comparaciones antes-después, transversales y de diferencias en diferencias, identificando el supuesto de cada una.
4. **Examinar** tendencias previas y aplicar una prueba placebo en el tiempo.
5. **Reconocer** situaciones en que el control sintético o la adopción escalonada requieren métodos específicos.
6. **Detectar** la corrupción de un indicador usado como meta y proponer una medición independiente.
7. **Redactar** un plan de evaluación que fije de antemano resultados, comparación y condiciones de fracaso.

**Prerrequisitos:** causalidad histórica y mecanismos ([C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)) y Estado, instituciones y capacidad ([C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)). Es muy recomendable haber visto diseños cuasiexperimentales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)).

## 🧩 Conceptos clave

**Teoría de cambio.** Es la explicación, paso a paso, de cómo una intervención debería producir un resultado. Se escribe como una cadena de insumos, actividades, productos, resultados intermedios y resultados finales, con un indicador en cada eslabón y un supuesto que se pueda verificar. Para reconocer si lo que tienes es una teoría de cambio o solo un deseo, pregunta qué podría fallar entre un eslabón y el siguiente: «más presupuesto educativo mejora la educación» no es una teoría de cambio, porque no dice a través de qué acciones ni qué podría fallar.

**Producto y resultado.** Lo que una organización entrega es un producto; lo que cambia en la población es un resultado. La diferencia es de control: el producto puede lograrse por decisión administrativa, y el resultado además exige que otras personas actúen o que cambie su situación. Escuelas inauguradas es un producto; niños que leen con comprensión a los diez años es un resultado, y puede no moverse aunque el primero se duplique.

**Contrafactual.** Es lo que habría ocurrido con las mismas personas o unidades, en el mismo periodo, sin la intervención. Nunca se observa, así que se aproxima con un grupo o periodo de comparación acompañado de un supuesto explícito que lo vuelva informativo. El atajo más tentador es tomar como contrafactual la situación anterior a la política, lo que supone que nada más habría cambiado, y eso en periodos largos casi siempre es falso.

**Tendencias paralelas.** Es el supuesto de que, sin la intervención, el resultado habría evolucionado igual en el grupo tratado y en el de comparación. Para el periodo posterior no se puede verificar, de modo que se evalúa su plausibilidad: se mira cómo evolucionaron ambos grupos en varios periodos anteriores y se argumenta que no hubo otros cambios que afectaran de manera distinta a cada uno. Comparar provincias mineras en auge con provincias agrícolas estancadas viola el supuesto antes de que exista política alguna.

**Validez externa.** Pregunta hasta dónde se puede llevar un efecto estimado a otro lugar, momento o población. Para argumentarla hay que identificar qué condiciones de apoyo necesitaba el mecanismo para funcionar y comprobar si están presentes en el destino. Que la obligatoriedad escolar elevara la asistencia en ciudades con escuelas cercanas no predice que lo hiciera en distritos sin caminos.

**Corrupción del indicador.** Ocurre cuando una medida pierde validez porque de ella dependen premios o sanciones, y quienes son evaluados aprenden a mejorar el número y no la realidad. Se detecta cuando el indicador administrado por los evaluados se separa cada vez más de una medición independiente del mismo resultado. Si la matrícula sube y un censo levantado por otra oficina muestra un aumento similar de lectores, no hay señales de corrupción.

## 📖 Desarrollo

### Origen intelectual: de la reforma como experimento a los resultados potenciales

La idea de tratar las reformas públicas como ocasiones para aprender tuvo en Donald T. Campbell a uno de sus defensores más influyentes. Campbell propuso una «sociedad experimental» que ensayara políticas y evaluara sus efectos con diseños cuasiexperimentales, y formuló a la vez la advertencia que lleva su nombre: cuanto más se use un indicador cuantitativo para tomar decisiones sociales, más sometido estará a presiones corruptoras y más tenderá a distorsionar los procesos que pretendía vigilar (Campbell, 1979). Entusiasmo por evaluar y desconfianza de la métrica nacieron juntos.

El marco formal dominante es el de los resultados potenciales, asociado a Donald Rubin. Cada unidad tiene un resultado con tratamiento, $Y_i(1)$, y otro sin él, $Y_i(0)$; el efecto individual es la diferencia; y el problema fundamental es que solo se observa uno de los dos (Rubin, 1974). Toda estrategia de evaluación es una manera de reemplazar el dato que falta, y por tanto un conjunto de supuestos sobre por qué el reemplazo es razonable. Cuando la asignación es aleatoria, el supuesto lo garantiza el diseño. Cuando la asignación la hizo un ministro, hay que argumentarlo.

En paralelo, la tradición de investigación evaluativa asociada, entre otras, a Carol Weiss insistió en mirar dentro de la caja: reconstruir la teoría del programa, documentar su implementación y atender al contexto político en que se produce y se usa la evaluación (Weiss, 1998). Sin esa parte, un efecto nulo es ininteligible, porque no se sabe si falló la idea o si la política nunca llegó a ejecutarse.

### Mecanismo: la cadena y dónde se rompe

Para la obligatoriedad escolar, la teoría de cambio puede escribirse así. La ley crea un deber y sanciones. Si hay inspectores capaces de aplicarlas y escuelas con vacantes, aumenta la matrícula. Si las familias pueden prescindir del trabajo infantil o temen la sanción, la matrícula se convierte en asistencia. Si hay preceptores competentes, tiempo suficiente y materiales, la asistencia se convierte en aprendizaje. Si el aprendizaje se sostiene, años después aumenta la alfabetización adulta, con posibles efectos sobre salarios, participación electoral o salud.

```mermaid
flowchart TD
    A["Ley de obligatoriedad"] --> B{"¿Hay escuelas y vacantes?"}
    B -->|"No"| X["Norma sin efecto"]
    B -->|"Sí"| C["Matrícula"]
    D["Capacidad inspectora"] --> C
    C --> E{"¿Las familias pueden prescindir del trabajo infantil?"}
    E -->|"No"| Y["Matrícula sin asistencia"]
    E -->|"Sí"| F["Asistencia efectiva"]
    F --> G{"¿Hay preceptores y materiales?"}
    G -->|"No"| Z["Asistencia sin aprendizaje"]
    G -->|"Sí"| H["Lectura y escritura"]
    H --> I["Alfabetización adulta"]
    J["Urbanización e ingresos"] --> F
    J --> I
```

La figura hace tres trabajos. Muestra qué indicadores intermedios hay que buscar. Muestra que capacidad estatal ([C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)) y condiciones materiales (bloques [B05](../B05-demografia-y-condiciones-materiales/README.md) y [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md)) son moderadores del efecto (factores que lo hacen mayor o menor según el lugar), de modo que se debería esperar heterogeneidad territorial. Y muestra un confundente, `J`: algo que mueve el resultado sin pasar por la política y que puede hacerse pasar por su efecto.

### Diseños: cuatro maneras de reemplazar el dato que falta

La comparación **antes-después** reemplaza el contrafactual por el pasado de la misma unidad. Supone que sin política no habría habido cambio. Es aceptable en horizontes muy cortos y con resultados estables, y muy mala para variables con tendencia, como la alfabetización entre 1900 y 1930.

La comparación **transversal** reemplaza el contrafactual por otras unidades en el mismo momento. Supone que tratadas y no tratadas eran equivalentes. Falla cuando la política se dirige a donde hay más necesidad o más facilidad, que es lo habitual.

Las **diferencias en diferencias** combinan ambas: restan al cambio en las tratadas el cambio en las de comparación, eliminando las diferencias de nivel que ya existían y los choques que afectan a todas las unidades por igual. Su supuesto son las tendencias paralelas. El ejemplo que popularizó el diseño en la economía aplicada es el estudio de David Card y Alan Krueger sobre el salario mínimo en restaurantes de comida rápida de Nueva Jersey, comparados con los de la vecina Pensilvania (Card y Krueger, 1994). Cuando distintas unidades adoptan la política en años diferentes, la extensión ingenua con efectos fijos (la regresión de panel de [C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md), que controla por separado cada unidad y cada año) puede usar unidades ya tratadas como controles y dar resultados engañosos si el efecto cambia con el tiempo; Andrew Goodman-Bacon mostró cómo se descompone ese estimador y por qué (Goodman-Bacon, 2021).

El **control sintético** sirve cuando hay una sola unidad tratada, un país o una provincia, y una serie previa larga. Construye el contrafactual como una combinación ponderada de unidades no tratadas que reproduce la trayectoria anterior de la tratada. Alberto Abadie, Alexis Diamond y Jens Hainmueller lo desarrollaron y lo aplicaron a un programa de control del tabaco en California, con pruebas placebo que asignan la intervención ficticiamente a otras unidades (Abadie, Diamond y Hainmueller, 2010). Es un diseño atractivo para historia política y exigente en datos.

El **experimento aleatorizado** resuelve la asignación por diseño y por eso ocupa un lugar central en la evaluación contemporánea; manuales como el de Paul Gertler y colaboradores ordenan su uso junto con el de los demás métodos (Gertler et al., 2016). No está disponible para el pasado, y tampoco es infalible en el presente. Angus Deaton y Nancy Cartwright recuerdan que la aleatorización equilibra en expectativa, es decir, en promedio sobre muchas repeticiones y no en cada muestra concreta, que estima un promedio para una población particular y que no dice por sí sola por qué funcionó algo ni si funcionará en otra parte (Deaton y Cartwright, 2018).

### Medición: indicadores que se defienden

Un plan de evaluación histórico debería elegir sus indicadores con tres preguntas. **¿Quién produjo el dato y qué ganaba con un valor alto?** La matrícula declarada por un preceptor cuyo sueldo depende del número de alumnos no es neutral. **¿Existe una medición independiente?** Los censos de población preguntaron por lectura y escritura con independencia del ministerio; los registros matrimoniales permiten contar firmas; las listas de conscriptos pueden informar sobre hombres jóvenes. **¿En qué momento debería verse el efecto?** Una ley que actúa sobre niños de siete años no puede mover la alfabetización de adultos de treinta en el censo siguiente, de modo que el resultado adecuado se mide por cohortes.

Esta última idea es de las más productivas. Comparar, dentro de un mismo censo, a cohortes que tenían edad escolar antes y después de una reforma, en lugares con distinta exposición a ella, construye una diferencia en diferencias con una sola fuente. Sus amenazas son la migración entre la infancia y el censo, la mortalidad diferencial y la declaración errónea de edad, todas examinables.

### Frontera: efectos políticos de las políticas

Las políticas públicas modifican también las condiciones bajo las que se decide la política siguiente, y aquí la evaluación se une con el resto del bloque. Una expansión escolar crea un cuerpo de maestros con intereses y organización, amplía el electorado cuando el sufragio exige saber leer, produce aspirantes a posiciones medias y altas ([C039](../B07-instituciones-cohesion-y-poder/C039-elites-movilidad-y-competencia.md)) y puede alterar la legitimidad atribuida al Estado ([C038](../B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md)). Algunos de esos efectos pueden ser mayores que el resultado buscado y aparecer veinte años después.

Para la cliodinámica esto plantea un problema de horizonte. Los diseños más creíbles identifican efectos locales y de plazo corto o medio. Las preguntas más interesantes son sistémicas y de plazo largo, cuando ya no quedan unidades de comparación que no hayan sido afectadas por la propia política. No hay una solución general. Lo que sí hay es una regla de honestidad: decir en qué parte de la afirmación se está identificando un efecto con un diseño y en qué parte se está argumentando un mecanismo con evidencia histórica de otro tipo.

Un instrumento modesto ayuda a sostener esa regla: el cuaderno de decisiones. Consiste en registrar, con fecha, cada elección de diseño antes de conocer su efecto sobre el resultado: qué unidades se excluyeron y por qué, qué año se tomó como inicio, qué fuente se prefirió cuando dos discrepaban, qué especificación se declaró principal. En investigación de archivo esas elecciones son decenas y la mayoría es legítima. Lo que el cuaderno impide es que se acumulen, sin intención, en la dirección del resultado esperado, y permite a un árbitro rehacer el análisis con la alternativa que le parezca más dudosa.

## 🧮 Ejemplo trabajado

![Asistencia escolar en provincias del sur con ley y del centro sin ley, con la trayectoria contrafactual del sur.](../../assets/diagramas/clases/C042-ejemplo.svg)

Una república **ficticia** aplicó en 1910 una ley de obligatoriedad escolar solo en sus provincias del sur, con plan de extenderla después. Medimos la asistencia efectiva de niños de 7 a 12 años, en porcentaje, según inspecciones levantadas por una oficina independiente del ministerio. Los datos son inventados.

| Provincias (ficticio) | 1900 | 1905 | 1910 | 1915 |
|---|---|---|---|---|
| Sur, con ley desde 1910 | 24 | 29 | 34 | 48 |
| Centro, sin ley | 36 | 41 | 46 | 52 |

**Paso 1. Antes-después.** En el sur, la asistencia pasó de 34 a 48: 14 puntos. Atribuirlos a la ley supone que sin ella no habría subido nada, pero venía subiendo 5 puntos por quinquenio.

**Paso 2. Comparación transversal.** En 1915, el sur tenía 48 y el centro 52. Un lector apresurado concluiría que la ley se asocia con 4 puntos **menos** de asistencia. El sur partía 12 puntos por debajo; la comparación de niveles confunde la política con esa diferencia previa.

**Paso 3. Diferencias en diferencias.** Restamos al cambio del sur el cambio del centro, que nos dice cuánto subió la asistencia por razones ajenas a la ley.

$$
\widehat{\tau} = (48-34) - (52-46) = 14 - 6 = 8 \text{ puntos.}
$$

Bajo tendencias paralelas, sin ley el sur habría llegado a $34+6 = 40$, y la ley añadió 8.

**Paso 4. Examinar tendencias previas.** Entre 1900 y 1905 ambas subieron 5 puntos; entre 1905 y 1910, otra vez 5 cada una. La brecha se mantuvo en 12. Es compatible con el supuesto.

**Paso 5. Placebo en el tiempo.** Aplicamos el mismo estimador fingiendo que la ley se dictó en 1905 y usando solo datos hasta 1910: $(34-29)-(46-41) = 0$. No aparece efecto donde no debía aparecer. Si hubiera salido un «efecto» de 6 puntos, el diseño estaría en problemas.

**Paso 6. Traducir y acotar.** Supongamos que la ley costó 400.000 pesos ficticios y que en el sur había 50.000 niños en edad escolar. Ocho puntos son 4.000 niños adicionales asistiendo, a 100 pesos por niño. Pero si en los mismos años llegó un ferrocarril al sur, parte de los 8 puntos puede deberse a él, y ninguna prueba de tendencias previas lo detectaría. La redacción correcta es: «La asistencia en las provincias tratadas aumentó 8 puntos más que en las de comparación, con tendencias previas paralelas y placebo nulo. La interpretación causal requiere descartar otros cambios diferenciales posteriores a 1910, en particular en transporte. El diseño mide asistencia; no informa sobre aprendizaje».

## 💻 Práctica en código

El programa compara estimadores en un mundo **sintético** donde conocemos el efecto verdadero, que es de 8 puntos. Genera miles de paneles de 40 provincias y aplica tres estimadores: antes-después, transversal y diferencias en diferencias. Lo hace en tres escenarios. En el primero se cumplen las tendencias paralelas. En el segundo, el gobierno eligió para la ley provincias que ya venían creciendo más deprisa. En el tercero, hay un shock posterior que afecta solo a las tratadas, como un ferrocarril.

```python
import random
from statistics import mean

EFECTO = 8.0

def panel(rng, tendencia_extra=0.0, shock=0.0, n=20):
    filas = []
    for tratada in (0, 1):
        for _ in range(n):
            base = rng.gauss(36 - 12 * tratada, 4)
            pend = 5 + tendencia_extra * tratada
            antes = base + 2 * pend + rng.gauss(0, 2)
            despues = base + 3 * pend + 1 + (EFECTO + shock) * tratada + rng.gauss(0, 2)
            filas.append((tratada, antes, despues))
    return filas

def estimar(filas):
    t = [(a, d) for g, a, d in filas if g == 1]
    c = [(a, d) for g, a, d in filas if g == 0]
    ad = mean(d - a for a, d in t)
    tr = mean(d for _, d in t) - mean(d for _, d in c)
    dd = ad - mean(d - a for a, d in c)
    return ad, tr, dd

escenarios = {
    "tendencias paralelas":  dict(),
    "seleccion por dinamica": dict(tendencia_extra=4.0),
    "ferrocarril en 1910":   dict(shock=6.0),
}
print(f"efecto verdadero: {EFECTO:.1f}\n")
print(f"{'escenario':24s} antes-despues  transversal  dif-en-dif")
for nombre, kw in escenarios.items():
    rng = random.Random(42)
    res = [estimar(panel(rng, **kw)) for _ in range(2000)]
    ad, tr, dd = (mean(x[i] for x in res) for i in range(3))
    print(f"{nombre:24s} {ad:9.1f}     {tr:9.1f}    {dd:8.1f}")
```

Lee la tabla por filas. En la primera, diferencias en diferencias recupera el valor verdadero, el antes-después lo sobrestima porque se apropia de la tendencia común y la comparación transversal da una respuesta completamente distinta porque las tratadas partían más abajo. En la segunda fila, la selección de provincias dinámicas infla también a diferencias en diferencias: el estimador no sabe que esas provincias habrían crecido más de todos modos. En la tercera, el ferrocarril se suma íntegro al efecto atribuido a la ley.

La enseñanza es que ningún estimador es seguro por sí mismo: cada uno es correcto bajo su supuesto. La segunda fila es detectable examinando periodos anteriores; la tercera no lo es, y solo se resuelve con conocimiento histórico de qué más ocurrió. Extiende el programa añadiendo un periodo previo adicional y calculando el placebo temporal en los tres escenarios para comprobar cuál de los dos problemas descubre.

## ⚖️ Qué sostiene la evidencia y qué no

Los resultados metodológicos son sólidos: la comparación antes-después confunde política y tendencia, la transversal confunde política y diferencias previas, y las diferencias en diferencias identifican un efecto solo bajo tendencias paralelas y ausencia de otros choques diferenciales. También está bien documentado, en ámbitos muy distintos desde la formulación de Campbell (1979), que los indicadores usados como meta tienden a perder validez.

Para Chile hay un hecho firme: la escolarización primaria y la alfabetización se expandieron mucho entre mediados del siglo XIX y mediados del XX, con desigualdades territoriales y sociales persistentes (Serrano, Ponce de León y Rengifo, 2012). Que la acción estatal fuera un componente importante de esa expansión es muy plausible por la cronología, la composición de la oferta escolar y el mecanismo, pero está menos asegurado. Lo que falta saber es qué proporción se debe a políticas específicas y cuánta a la urbanización, a los cambios de ingreso, a la iniciativa eclesiástica y privada y a la demanda de las propias familias.

Se discute hasta dónde sirve la evidencia experimental para orientar política en otros contextos (Deaton y Cartwright, 2018) y, en historia, hasta dónde pueden interpretarse causalmente diseños cuasiexperimentales con datos decimonónicos.

Hay cosas que la evaluación no permite decir. Una política que funcionó no debe replicarse sin más; una que no mostró efecto en el plazo medido no carece necesariamente de efectos; y la ausencia de un diseño creíble no autoriza a concluir que la política fue inútil. Tampoco resuelve qué objetivos debería perseguir un Estado: la evaluación informa sobre consecuencias, y elegir entre fines es una discusión política y normativa.

## 🌎 Desde Chile y América Latina

América Latina ha sido a la vez objeto y productora de evaluación de políticas. Los programas de transferencias condicionadas, con el mexicano Progresa, iniciado en 1997, como referencia mundial por haber incorporado una evaluación con asignación aleatoria de localidades en su despliegue inicial, marcaron una generación de trabajo. En Chile, la Dirección de Presupuestos desarrolló desde fines de los años noventa un sistema de evaluación de programas públicos, y reformas como la del sistema de pensiones de 1981, la subvención escolar por asistencia o el plan AUGE en salud han generado literaturas extensas y disputadas.

La subvención por asistencia merece una mención particular porque conecta con la advertencia de Campbell. Cuando el financiamiento de una escuela depende de la asistencia que ella misma registra, la serie de asistencia deja de ser solo una medición del resultado. Ese problema tiene antecedentes decimonónicos en la relación entre remuneración de preceptores y matrícula declarada, y es un buen ejemplo de pregunta que puede estudiarse con las mismas herramientas en dos siglos distintos.

Para la historia de políticas en la región, tres cautelas. La primera es la distancia entre ley y ejecución, que puede ser de décadas y varía por territorio: la fecha de tratamiento debe ser la de implementación efectiva. La segunda es la asignación política: programas y obras se dirigieron con frecuencia a clientelas, lo que liga la selección al resultado electoral y a la conflictividad. La tercera es quién es contado. Poblaciones indígenas, rurales dispersas y mujeres aparecen peor en muchas fuentes, de modo que un efecto promedio puede describir sobre todo a quienes el Estado ya veía. Las políticas escolares aplicadas a niñas y niños mapuches, además, tuvieron entre sus efectos la presión hacia el abandono de su lengua, un resultado que ninguna tasa de alfabetización en castellano registra como costo.

## 🛠️ Taller y ejercicios

**Taller: el plan de evaluación.** Elige una política pública chilena o latinoamericana anterior a 1970: una campaña de vacunación, una ley laboral, la llegada de un ferrocarril fiscal, una reforma escolar. Escribe un plan de tres páginas, antes de mirar resultados, con: teoría de cambio en un diagrama; resultado principal y fuente independiente; unidad tratada y unidades de comparación; supuesto de identificación; dos pruebas que podrían hacerte abandonarlo; heterogeneidad esperada; y el patrón de resultados que contaría como fracaso de la política. Después léelo como si fueras otra persona e intenta encontrar un factor confundente que el plan no haya considerado. Si lo haces con alguien más, intercámbienlo y háganse de árbitros.

**Ejercicio 1 (básico).** Clasifica como insumo, actividad, producto o resultado, para una campaña de vacunación contra la viruela: (a) dosis compradas; (b) visitas de vacunadores a conventillos; (c) personas vacunadas; (d) muertes por viruela evitadas.

<details>
<summary>Solución</summary>

(a) Insumo. (b) Actividad. (c) Producto, con la cautela de verificar quién contó a los vacunados. (d) Resultado final, que no se observa directamente: se observan muertes, y las evitadas requieren un contrafactual.

</details>

**Ejercicio 2 (básico-intermedio).** Tras una ley ficticia de descanso dominical, los accidentes laborales en la ciudad A pasan de 120 a 90. En la ciudad B, sin ley, pasan de 80 a 68. Calcula diferencias en diferencias en niveles y en cambios porcentuales. ¿Por qué difieren?

<details>
<summary>Solución</summary>

En niveles: $(90-120)-(68-80) = -30+12 = -18$ accidentes. En porcentajes: A cae 25 % y B cae 15 %, con diferencia de 10 puntos porcentuales, equivalente sobre la base de A a unos 12 accidentes. Difieren porque el supuesto de tendencias paralelas en niveles y el de tendencias paralelas en tasas de cambio son supuestos distintos; no pueden cumplirse ambos cuando los niveles iniciales difieren. Hay que elegir y justificar antes de calcular.

</details>

**Ejercicio 3 (intermedio).** Con la tabla del ejemplo trabajado, supón que aparece un dato nuevo: en 1905 la asistencia en el sur era 26 y no 29. Recalcula la tendencia previa entre 1905 y 1910 y comenta.

<details>
<summary>Solución</summary>

Entre 1905 y 1910, el sur habría subido 8 puntos y el centro 5: ya venía creciendo 3 puntos más por quinquenio. Un placebo con intervención ficticia en 1905 daría $(34-26)-(46-41) = 3$. Si esa dinámica diferencial hubiera continuado, 3 de los 8 puntos estimados para 1910-1915 no serían atribuibles a la ley y el efecto rondaría los 5. Convendría además investigar por qué el dato de 1900 a 1905 se comporta distinto.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un ministerio ficticio premia a los intendentes según la caída de delitos registrados por la policía provincial, y los delitos registrados bajan 35 % en tres años. Diseña dos comprobaciones de corrupción del indicador.

<details>
<summary>Solución</summary>

Primera: comparar con una serie producida por un organismo sin premio asociado, por ejemplo ingresos hospitalarios por lesiones o defunciones por homicidio en el registro civil; si no bajan, o bajan mucho menos, hay indicio de subregistro. Segunda: comparar delitos de registro discrecional, como hurtos menores, con delitos difíciles de no registrar, como homicidios; una caída concentrada en los primeros es la huella esperable de la manipulación. Puede añadirse un examen de acumulación de casos justo por debajo de los umbrales que activan el premio.

</details>

**Ejercicio 5 (avanzado).** Quieres estimar el efecto de la llegada del ferrocarril sobre la conflictividad en departamentos de un país ficticio. El ferrocarril llegó a distintos departamentos entre 1860 y 1900. Identifica tres problemas de diseño y propón cómo tratar cada uno.

<details>
<summary>Solución</summary>

Primero, adopción escalonada con efectos que pueden crecer en el tiempo: la regresión estándar con efectos fijos usaría departamentos ya conectados como control, de modo que conviene comparar solo con los aún no conectados y estimar efectos por tiempo desde la llegada, atendiendo a Goodman-Bacon (2021). Segundo, ubicación endógena: la línea fue a donde había carga o problemas de orden; puede restringirse a departamentos conectados solo por estar en la ruta entre dos terminales elegidos por otras razones. Tercero, medición: el ferrocarril trae prensa y telégrafo, que aumentan la probabilidad de registrar episodios, como se vio en [C041](../B07-instituciones-cohesion-y-poder/C041-conflicto-cooperacion-y-prevencion.md); conviene usar episodios grandes o una fuente de cobertura estable.

</details>

## ⚠️ Errores frecuentes

**Confundir producto con resultado.** Informar escuelas inauguradas como evidencia de mejora educativa responde a qué hizo el ministerio y deja intacta la pregunta de qué cambió en los niños.

**Usar el antes-después en variables con tendencia.** Casi todo mejoraba en algunas décadas y empeoraba en otras. Sin comparación, la política se lleva el mérito o la culpa del periodo, como los 14 puntos del sur en el ejemplo.

**Elegir el grupo de control después de ver los resultados.** Con suficientes unidades posibles, alguna produce el efecto deseado. La comparación se fija y se justifica antes de mirar.

**Tratar las tendencias previas paralelas como prueba.** Aumentan la credibilidad del supuesto, pero no lo demuestran, y un choque diferencial posterior es invisible para ellas.

**Fechar el tratamiento con la ley.** Si la norma tardó quince años en aplicarse en una provincia, codificarla como tratada desde su promulgación diluye o distorsiona el efecto.

**Evaluar solo el promedio.** Una política puede ayudar a unos y perjudicar a otros con un efecto medio cercano a cero. La heterogeneidad que anticipa la teoría de cambio forma parte del resultado.

## ✅ Autoevaluación y rúbrica

Ponte otra vez en el lugar del diputado de 1930 y piensa qué le dirías hoy, después de la clase. Escribe tus respuestas sin mirar el texto y luego revisa si coinciden con él:

1. Enuncia el problema fundamental de la inferencia causal con el ejemplo de una provincia y una ley.
2. ¿Qué elimina diferencias en diferencias y qué no puede eliminar?
3. ¿Qué es un placebo temporal y qué tipo de problema detecta?
4. ¿Por qué un resultado sobre alfabetización adulta puede no verse en el censo siguiente a una reforma escolar?
5. Formula la advertencia de Campbell y da un ejemplo latinoamericano en que sea pertinente.
6. ¿Qué parte de la afirmación «la educación pública democratizó Chile» podría identificarse con un diseño y qué parte requeriría otro tipo de argumento?

El plan de evaluación se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Teoría de cambio | 20 % | Objetivo general | Cadena con indicadores | Señala dónde puede romperse cada eslabón |
| Contrafactual | 30 % | Antes-después sin discusión | Comparación con supuesto explícito | Pruebas que podrían invalidarla |
| Medición | 20 % | Usa la fuente del ejecutor | Fuente independiente | Analiza incentivos de quien registra |
| Heterogeneidad y distribución | 15 % | Solo promedio | Prevé grupos | Incluye costos sobre quienes no eran el objetivo |
| Criterio de fracaso | 15 % | Ausente | Declarado | Fijado con magnitud y plazo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Inaugurar escuelas es un producto; que los niños aprendan es un resultado.
> - Toda evaluación necesita imaginar qué habría pasado sin la política.
> - Comparar antes y después engaña cuando las cosas ya venían cambiando.
> - Una ley puede tardar años en aplicarse, y la fecha que importa es la de su aplicación.
> - Un promedio puede esconder que a unos les fue bien y a otros mal.
>
> **Si te quedas con una sola idea:** para decir que una política funcionó tienes que poder decir qué habría pasado sin ella.
>
> 💡 **Tip:** Escribe la cadena en una línea (plata, escuela, maestro, asistencia, lectura) y pregúntate en qué eslabón se podría cortar.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Campbell, D. T. (1979). *Assessing the impact of planned social change*. Evaluation and Program Planning. — Defensa de la evaluación de reformas y formulación de la corrupción de indicadores. Leer ambas partes juntas.
- Rubin, D. B. (1974). *Estimating causal effects of treatments in randomized and nonrandomized studies*. Journal of Educational Psychology. — Texto central de los resultados potenciales. Leer preguntando qué reemplaza al dato que falta en cada diseño.
- Weiss, C. H. (1998). *Evaluation: Methods for Studying Programs and Policies*. Prentice Hall. — Manual atento a teoría del programa e implementación. Empezar por los capítulos sobre teoría del programa.
- Card, D., Krueger, A. B. (1994). *Minimum wages and employment: A case study of the fast-food industry in New Jersey and Pennsylvania*. American Economic Review. — Aplicación clásica de diferencias en diferencias. Leer atendiendo a la elección del grupo de comparación.
- Abadie, A., Diamond, A., Hainmueller, J. (2010). *Synthetic control methods for comparative case studies: Estimating the effect of California's tobacco control program*. Journal of the American Statistical Association. — Método para una unidad tratada. Atender a las pruebas placebo.
- Goodman-Bacon, A. (2021). *Difference-in-differences with variation in treatment timing*. Journal of Econometrics. — Problemas de la adopción escalonada. Leer la intuición gráfica antes que la derivación.
- Deaton, A., Cartwright, N. (2018). *Understanding and misunderstanding randomized controlled trials*. Social Science & Medicine. — Alcances y límites de la aleatorización. Leer la discusión sobre traslado de resultados.
- Gertler, P. J., Martinez, S., Premand, P., et al. (2016). *Impact Evaluation in Practice*. World Bank. — Manual aplicado de diseños de evaluación, en su segunda edición. Útil como referencia durante el taller.
- Egaña Baraona, M. L. (2000). *La educación primaria popular en el siglo XIX en Chile: una práctica de política estatal*. DIBAM. — La política escolar chilena entre norma y práctica. Lectura central para el caso.
- Serrano, S., Ponce de León, M., Rengifo, F. (2012). *Historia de la educación en Chile (1810-2010)*. Taurus. — Síntesis de largo plazo de la expansión escolar. Empezar por el tomo dedicado a la construcción del sistema nacional y a la primaria.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C041 · Conflicto, cooperación y prevención](../B07-instituciones-cohesion-y-poder/C041-conflicto-cooperacion-y-prevencion.md) | [Bloque B07](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C043 · Teoría estructural-demográfica →](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) |

🧪 **Práctica del bloque B07:** [Laboratorio](../../labs/B07.md) · [Notebook](../../notebooks/B07.md) · [Evaluación](../../evaluacion/B07.md)
