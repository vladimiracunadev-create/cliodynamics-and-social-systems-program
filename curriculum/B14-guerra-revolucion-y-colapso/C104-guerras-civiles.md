<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C103 · La distribución de tamaños de las guerras](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C105 · Teorías de la revolución en cuatro generaciones →](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C104 · Guerras civiles: codicia, agravio y oportunidad

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la asociación entre pobreza, debilidad estatal y guerra civil es robusta; su interpretación causal, el papel de los agravios colectivos y la capacidad predictiva de los modelos se disputan.

![Una misma mina de oro leída por tres teorías: botín para comprar fusiles, despojo de tierras o un lugar adonde no llega el Estado](../../assets/diagramas/clases/C104.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De por qué personas que comparten un país terminan enfrentándose con armas. Hay tres grandes respuestas: porque se les ha tratado injustamente (agravio), porque rebelarse se puede financiar o rinde (codicia) y porque el Estado no puede impedirlo (oportunidad). La clase enseña a compararlas sin cargar los dados.
>
> **Piénsalo así.** Cuando un grupo de socios rompe una empresa, se puede decir que se sentían estafados, que veían negocio en irse o que el contrato no los amarraba. Si decides de antemano qué papel mirar, vas a encontrar la razón que buscabas. El mismo cuidado hace falta aquí, con consecuencias mucho más graves.
>
> **Al terminar vas a poder** distinguir las tres explicaciones, pensar con qué indicador se mediría cada una y notar cuándo el indicador ya decidió quién gana.
<!-- /intro -->

## 🏛️ Caso de apertura

En el suroccidente de la actual Colombia, entre 1809 y comienzos de la década de 1820, uno de los obstáculos más tenaces para los ejércitos republicanos fue una coalición realista en la que tuvieron un papel central comunidades indígenas de Pasto y personas esclavizadas y afrodescendientes de la costa pacífica y de la región de Popayán. Marcela Echeverri ha estudiado por qué poblaciones que parecían tener todas las razones para rebelarse contra el orden colonial combatieron en nombre del rey (Echeverri, 2016).

Pásale al caso las tres teorías. Una lectura ingenua del **agravio** predice que los grupos más subordinados se alinearán contra el régimen que los subordina, y el caso la contradice. Una lectura informada del agravio responde que lo relevante era la amenaza sobre derechos concretos: para comunidades indígenas, la legislación colonial, con todo su peso, reconocía tierras comunales y autoridades propias que un liberalismo republicano prometía disolver; para personas esclavizadas, las élites locales patriotas podían ser sus propios amos, mientras que la justicia del rey ofrecía una vía de apelación y la guerra, una oportunidad de negociar la libertad.

Una lectura por **codicia** o por incentivos selectivos subraya salarios, botín, exenciones, ascensos y promesas de manumisión, y encuentra apoyo en cómo se reclutó y se negoció. Una lectura por **oportunidad** pone el acento en el colapso de la autoridad central después de 1808, en la geografía montañosa y selvática que hacía sostenible la resistencia y en la existencia de estructuras locales capaces de movilizar.

Las tres encuentran algo. Ese es precisamente el problema: si un caso bien documentado puede ser narrado por las tres, narrar no discrimina. Antes de seguir, escribe para cada teoría **un hecho que no podría acomodar**. Por ejemplo, ¿qué deberían haber hecho las comunidades de Pasto en 1820-1822, cuando la promesa monárquica cambió con la restauración de la Constitución de Cádiz, según cada una? Guarda tus respuestas para el taller.

## 🎯 Propósito

Lo desconcertante de Pasto es que ninguna de las tres teorías se quedó sin qué decir. Las comunidades defendían tierras y autoridades propias, y ahí está el **agravio**. Hubo salarios, exenciones y promesas de libertad, y ahí están la **codicia** y los incentivos. Había montañas y un centro que se había derrumbado, y ahí está la **oportunidad**. Si las tres pueden narrar el mismo caso después de conocido, haberlo narrado no prueba ninguna.

Esta clase trata de cómo salir de ese empate. La herramienta es obligar a cada explicación a arriesgar algo que las otras no predicen: quién debería tomar las armas, en qué lugar, en qué momento y contra quién. El obstáculo es que una misma variable admite lecturas opuestas. Un ingreso por habitante bajo puede significar que reclutar es barato, que la privación es grande o que no hay policía; una mina puede ser botín, motivo de despojo o razón para que lleguen tropas. Por eso verás diseños que aprovechan cambios de precios o de lluvias, y por qué separan mejor los mecanismos que una regresión entre países.

Importa porque la explicación elegida suele decidir la política que viene después: reformar, cortar el financiamiento o reforzar la coerción. Y porque de estas teorías salen modelos de alerta que señalan países y poblaciones como riesgosos. Vas a aprender a leer uno y a calcular cuántas de sus alarmas son falsas antes de que alguien actúe sobre ellas.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Formular** predicciones discriminantes de las explicaciones por codicia, agravio y oportunidad.
2. **Criticar** indicadores que sirven a la vez a teorías rivales.
3. **Interpretar** diseños que explotan shocks de precios o de lluvia, incluidos sus supuestos.
4. **Simular** cómo un mismo auge de precios puede aumentar o reducir la violencia según la intensidad de trabajo del sector.
5. **Calcular** el valor predictivo positivo de un modelo de riesgo para un evento raro.
6. **Distinguir** explicaciones del inicio, de la organización rebelde y de la violencia contra civiles.
7. **Analizar** el realismo popular en las independencias como caso para las tres teorías.

**Prerrequisitos:** regresión y residuos ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), panel y efectos fijos ([C023](../B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)), diseños cuasiexperimentales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)) de manera recomendable y la clase de medición de guerras ([C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md)). Para la evaluación predictiva, ayuda [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md).

## 🧩 Conceptos clave

**Agravio colectivo.** Es la sensación compartida por un grupo de que se le trata injustamente, con responsables identificables y la disposición a actuar. Para medirlo no sirve preguntar «¿están enojados?» después de la guerra; se recurre a señales registradas antes: desigualdades entre grupos (las llamadas horizontales, como la brecha de ingresos entre una región indígena y el resto), exclusión del poder ejecutivo o pérdida reciente de autonomía o de estatus. No es lo mismo que la desigualdad en general: el coeficiente de Gini, que resume la desigualdad de ingresos entre individuos, puede ser altísimo sin que la brecha siga líneas de grupo, y entonces no dice nada sobre agravio colectivo.

**Codicia o viabilidad económica.** Esta explicación sostiene que la rebelión ocurre donde se puede financiar y donde sus ganancias privadas superan sus costos. Se observa mirando qué rentas puede capturar un grupo armado (un aluvión de oro, una plantación de coca) y cuánto cuesta reclutar, es decir, qué haría un joven si no se uniera, lo que los economistas llaman costo de oportunidad. Importa que la renta sea capturable: un yacimiento submarino operado desde plataformas enriquece al país exportador sin ofrecer botín a una guerrilla de la misma manera que lo hace un río con oro. Y «codicia» es una etiqueta de la teoría, no un diagnóstico de la personalidad de los rebeldes.

**Oportunidad por debilidad estatal.** Aquí la pregunta es qué hace posible una insurgencia, sea cual sea su motivación: un Estado que no tiene información, caminos ni administración para detectarla y contenerla. Se aproxima con capacidad administrativa y policial, terreno, distancia a la capital, inestabilidad reciente del régimen e independencia reciente. Hay una trampa lógica que conviene tener a mano: deducir que el Estado era débil porque estalló una guerra es razonamiento circular, la debilidad tiene que medirse antes y por otra vía.

**Escisión maestra.** Es la línea que da nombre público a una guerra: nación, clase, religión, etnia. Para saber si esa línea explica de verdad lo que pasó, se contrasta el discurso de los actores principales con cómo se distribuyen localmente los alineamientos y la violencia. Si no se hace, es fácil leer como «étnica» toda muerte ocurrida en una guerra llamada étnica, cuando muchos homicidios pudieron deberse a disputas de tierras o a venganzas privadas que aprovecharon el desorden.

**Tasa base.** Es qué tan frecuente es el evento en la población de referencia, antes de usar cualquier información adicional. Para el inicio de guerras civiles se calcula dividiendo los inicios por los país-años en riesgo (cada país en cada año cuenta una vez), y en las bases habituales ronda el uno o dos por ciento. Es el dato que más se olvida: un modelo que clasifica bien el 98 % de los país-años puede parecer excelente y no serlo, porque predecir «nunca hay guerra» logra lo mismo.

## 📖 Desarrollo

### Origen: de la privación relativa a la economía de la rebelión

La explicación por agravio tuvo su formulación clásica en Ted Robert Gurr: la violencia política se vuelve probable cuando crece la brecha entre lo que las personas creen merecer y lo que pueden obtener, mediada por la justificación de la violencia y por el balance coercitivo (Gurr, 1970). La objeción clásica es la del problema de la acción colectiva: los agravios están en todas partes y duran décadas, las rebeliones son raras, y participar es peligroso mientras que los beneficios de ganar se reparten también a quien se quedó en casa. Quien razona con frialdad prefiere dejar que otros arriesguen la vida. Algo más debe explicar la movilización.

Paul Collier y Anke Hoeffler llevaron esa objeción hasta el final. Contrastaron indicadores de motivos —desigualdad, falta de derechos políticos, fraccionamiento étnico y religioso— contra indicadores de viabilidad —dependencia de exportaciones primarias, ingreso, escolaridad masculina secundaria, financiamiento de diásporas, población, geografía— y concluyeron que los segundos explicaban mucho mejor los inicios de guerra civil en la segunda mitad del siglo XX (Collier y Hoeffler, 2004). La etiqueta «codicia versus agravio» convirtió el artículo en el eje de la discusión.

Casi simultáneamente, James Fearon y David Laitin llegaron a un conjunto parecido de correlaciones con otra interpretación. Lo que predice la guerra civil serían las condiciones que favorecen la insurgencia como tecnología militar: pobreza entendida sobre todo como debilidad estatal, terreno difícil, población grande, inestabilidad e independencia reciente, mientras que la diversidad étnica o religiosa por sí misma aportaría poco (Fearon y Laitin, 2003). La coincidencia de resultados con divergencia de interpretación es la lección metodológica: **la regresión no eligió la teoría; la eligió la lectura de los indicadores**.

### El regreso del agravio

Lars-Erik Cederman, Kristian Skrede Gleditsch y Halvard Buhaug argumentaron que el agravio había perdido porque se lo había medido mal. Si la teoría habla de grupos, las variables deben ser de grupos. Con datos sobre acceso de grupos étnicos al poder y sobre desigualdades económicas entre ellos, encontraron que la exclusión política y las desigualdades horizontales se asocian con mayor probabilidad de rebelión por parte de los grupos afectados (Cederman et al., 2013).

El resultado cambió el estado del debate y tiene sus propias dificultades. Los Estados pueden excluir a grupos que ya consideran propensos a rebelarse, lo que invierte la flecha. Qué cuenta como grupo políticamente relevante se codifica a veces con conocimiento de conflictos posteriores. Y la operacionalización étnica encaja mejor en unas regiones que en otras, con América Latina como caso frecuentemente incómodo.

### Diseños con shocks

Una salida al problema de la endogeneidad (que la causa y el efecto se influyan entre sí y no se pueda saber quién empuja a quién) ha sido buscar variación ajena al conflicto, algo que cambie por razones externas, como la lluvia o el precio de un producto. Edward Miguel, Shanker Satyanath y Ernest Sergenti usaron la variación en lluvias como fuente de variación del crecimiento económico en África subsahariana y encontraron que caídas del crecimiento aumentaban la probabilidad de conflicto civil (Miguel et al., 2004). El diseño es elegante y su supuesto de exclusión es atacable (el diseño exige que la lluvia influya en la violencia solo a través del ingreso): la lluvia puede afectar a la violencia por vías distintas, como la transitabilidad de los caminos.

Oeindrila Dube y Juan Vargas llevaron la idea a municipios colombianos y obtuvieron un resultado que ilumina la ambigüedad de la palabra codicia. Cuando cayó el precio del café, un producto intensivo en trabajo, la violencia aumentó más en los municipios cafetaleros, compatible con un efecto de costo de oportunidad sobre los salarios. Cuando subió el precio del petróleo, intensivo en capital, la violencia aumentó más en los municipios petroleros, compatible con un efecto de botín (Dube y Vargas, 2013). El signo del efecto de un auge depende de a quién enriquece y de qué se puede capturar.

```mermaid
flowchart TD
    A[Shock de precio en un producto] --> B{¿Intensivo en trabajo o en capital?}
    B -->|Trabajo| C[Cambian los salarios locales]
    B -->|Capital| D[Cambia la renta capturable]
    C -->|Sube el precio| E[Sube el costo de oportunidad de reclutarse]
    E --> F[Menos violencia]
    C -->|Baja el precio| G[Reclutar se abarata]
    G --> H[Más violencia]
    D -->|Sube el precio| I[Más botín y más extorsión posible]
    I --> H
    J[Capacidad estatal local] --> K{¿Puede el Estado proteger la renta?}
    D --> K
    K -->|Sí| F
    K -->|No| I
```

Christopher Blattman y Edward Miguel revisaron esta literatura y señalaron sus debilidades comunes: modelos teóricos poco conectados con los tests, regresiones entre países con identificación débil y escasa atención a explicaciones por fallas de negociación (Blattman y Miguel, 2010). Sigue siendo la mejor puerta de entrada crítica.

### Dentro de la guerra

Explicar por qué empieza una guerra civil no explica quién mata a quién una vez empezada. Stathis Kalyvas mostró, con una teoría y una investigación detallada de la guerra civil griega, que la violencia selectiva contra civiles depende del grado de control territorial de los bandos y de la colaboración de civiles que denuncian, a menudo por razones privadas; predice más violencia selectiva en zonas de control dominante pero incompleto, y poca donde el control es total o donde ambos bandos se equilibran (Kalyvas, 2006). La escisión maestra da el idioma, y las disputas locales dan muchos de los nombres en las listas.

Jeremy Weinstein conectó el financiamiento con la conducta: organizaciones rebeldes que nacen con abundantes recursos materiales atraen reclutas oportunistas y tienden a abusar más de la población, mientras que las que dependen de compromisos sociales deben seleccionar y disciplinar mejor y negociar con los civiles (Weinstein, 2007). Aquí «codicia» reaparece como variable de composición organizacional y no como motivo del inicio.

### La negociación que falta

Las tres palabras del título omiten una pregunta previa. Aun con agravios, recursos y un Estado débil, gobierno y opositores tendrían razones para pactar antes de combatir, porque la guerra destruye parte de lo que se disputa. Una explicación completa debe decir por qué no lo hacen, y la teoría de la negociación ofrece dos respuestas de especial peso en conflictos internos. La primera es la información privada: el gobierno no sabe cuántos hombres puede movilizar un movimiento que todavía es clandestino, y el movimiento no sabe cuánto está dispuesto a gastar el gobierno. La segunda es el problema de compromiso: una concesión hecha hoy a un grupo armado puede revocarse mañana, cuando ese grupo se haya desarmado, de modo que ninguna promesa basta.

Estas dos respuestas generan predicciones que las variables habituales de un panel no contienen. Si domina la información, deberían ser más probables las guerras tras cambios súbitos que vuelven opaca la fuerza relativa —la caída de un patrón externo, la fractura del ejército, una sucesión disputada— y deberían terminar relativamente pronto, una vez que el combate revela quién puede qué. Si domina el compromiso, deberían ser más probables donde faltan árbitros capaces de hacer cumplir acuerdos y donde se espera que el equilibrio de fuerzas cambie con rapidez, y deberían ser largas, porque combatir no resuelve el problema que las inició.

El caso de 1808 en la monarquía hispánica encaja de manera sugerente en la segunda descripción. La abdicación forzada y la crisis de autoridad eliminaron al árbitro que hacía creíbles los pactos entre cabildos, audiencias, comunidades, castas y corporaciones; después, cada oferta podía ser anulada por el siguiente cambio en la península, como ocurrió en 1814 con la restauración absolutista. Esto ayuda a entender la duración de la guerra mejor que una lista de agravios, que ya existían antes, o que la disponibilidad de botín, que no explica por qué fracasaron los armisticios. La misma lógica reaparece, en sentido inverso, cuando se estudia cómo se sale de una guerra en [C109](../B14-guerra-revolucion-y-colapso/C109-salidas-de-la-crisis.md).

### Medición y predicción

Un modelo puede tener coeficientes muy significativos y servir de poco para anticipar guerras. Michael Ward, Brian Greenhill y Kristin Bakke lo mostraron reexaminando modelos influyentes: variables con valores p pequeños aportaban poco o nada a la predicción fuera de muestra, y los modelos anticipaban mal los inicios (Ward et al., 2010). Significación y capacidad predictiva responden preguntas diferentes, y con eventos raros la distancia se agranda, como muestra el ejemplo trabajado.

Esto no vuelve inútiles a las teorías. Sugiere que identifican condiciones de fondo que cambian despacio, mientras que el calendario del inicio depende de desencadenantes, decisiones y fallas de negociación que esas variables no capturan.

### Frontera: combinar sin disolver

La posición de trabajo más razonable hoy es secuencial. Los agravios ayudan a explicar **quién** podría querer rebelarse y contra qué; la oportunidad, **dónde y cuándo** es viable; los recursos y la organización, **cómo** se sostiene y **qué clase de violencia** produce. El riesgo de esa síntesis es volverse infalsable: con tres etapas y tres teorías, todo encaja. El antídoto es exigir que cada eslabón haga una predicción propia en datos producidos antes del desenlace y que el texto diga qué combinación de observaciones sería incompatible con la cadena.

## 🧮 Ejemplo trabajado

![De 1.090 alarmas emitidas por un modelo ficticio de guerra civil, solo 105 aciertan; una regla simple rinde casi lo mismo](../../assets/diagramas/clases/C104-ejemplo.svg)

Una organización internacional quiere usar un modelo **ficticio** de alerta de inicio de guerra civil. El equipo que lo construyó informa que detecta el 70 % de los inicios (sensibilidad) y que clasifica correctamente el 90 % de los país-años sin inicio (especificidad). La tasa base es de 1,5 % de país-años. ¿Qué significa que suene la alarma?

**Paso 1. Poner números en una población.** Tomemos 10.000 país-años. Con tasa base de 1,5 %, hay 150 inicios y 9.850 país-años sin inicio.

**Paso 2. Aplicar sensibilidad y especificidad.** Entre los 150 inicios, el modelo alerta en $0{,}70\times150=105$ y falla en 45. Entre los 9.850 sin inicio, alerta falsamente en $0{,}10\times9\,850=985$.

**Paso 3. Calcular el valor predictivo positivo.** De las $105+985=1\,090$ alarmas, son verdaderas 105:

$$
\text{VPP}=\frac{105}{1\,090}\approx9{,}6\,\%.
$$

Nueve de cada diez alarmas son falsas. Y, sin embargo, el modelo aporta información: la probabilidad de inicio pasó de 1,5 % a 9,6 %, se multiplicó por más de seis.

**Paso 4. Comparar con un modelo trivial.** Un modelo que nunca alerta acierta en 9.850 de 10.000 casos: 98,5 % de exactitud. El modelo del equipo acierta en $105+8\,865=8\,970$: 89,7 %. **Por exactitud, el modelo útil parece peor que no hacer nada.** La exactitud es la métrica equivocada.

**Paso 5. Preguntar por la línea de base informada.** Antes de celebrar el factor seis hay que compararlo con un predictor simple: «alertar si hubo conflicto en los últimos cinco años». Supongamos que ese predictor, en los mismos datos ficticios, tiene sensibilidad de 60 % y especificidad de 91 %. Detecta 90 inicios con 886 falsas alarmas: VPP de $90/976\approx9{,}2\,\%$. El modelo completo, con todas sus variables de codicia, agravio y oportunidad, mejora el VPP en menos de medio punto y detecta 15 inicios más a cambio de 99 falsas alarmas adicionales.

**Paso 6. Redactar.** «El modelo eleva la probabilidad de inicio de 1,5 % en general a cerca de 10 % entre los país-años alertados, con nueve falsas alarmas por cada acierto. Su ventaja sobre una regla basada solo en conflicto reciente es pequeña. No debe usarse para justificar medidas coercitivas sobre países o grupos; puede servir para asignar atención analítica». La última frase forma parte del resultado: el costo de un falso positivo depende de qué se haga con él.

## 💻 Práctica en código

El programa construye un panel **sintético** de municipios en el espíritu del contraste entre café y petróleo. La mitad produce un bien intensivo en trabajo y la mitad uno intensivo en capital. La violencia depende negativamente del salario local y positivamente de la renta capturable. Sometemos ambos tipos al mismo ciclo de precios y estimamos la pendiente de la violencia respecto del precio: por separado y, después, juntando todos los municipios como si fueran iguales.

```python
import random

def pendiente(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return num / sum((a - mx) ** 2 for a in x)

def panel(prop_trabajo, rng, municipios=300, anios=25):
    datos = {"trabajo": ([], []), "capital": ([], [])}
    for i in range(municipios):
        tipo = "trabajo" if i < prop_trabajo * municipios else "capital"
        for _ in range(anios):
            precio = rng.gauss(0, 1)
            if tipo == "trabajo":
                salario, renta = 0.8 * precio, 0.1 * precio
            else:
                salario, renta = 0.1 * precio, 0.8 * precio
            violencia = 5 - 1.5 * salario + 1.2 * renta + rng.gauss(0, 2)
            datos[tipo][0].append(precio)
            datos[tipo][1].append(violencia)
    return datos

for prop in [0.2, 0.5, 0.8]:
    d = panel(prop, random.Random(104))
    xt, yt = d["trabajo"]
    xc, yc = d["capital"]
    print(f"{int(100*prop):2d} % de municipios intensivos en trabajo | "
          f"trabajo {pendiente(xt, yt):+5.2f}   capital {pendiente(xc, yc):+5.2f}   "
          f"todos juntos {pendiente(xt + xc, yt + yc):+5.2f}")
```

Las dos primeras pendientes de cada línea recuperan los efectos construidos: cercano a −1,1 para los municipios intensivos en trabajo, donde domina el salario, y cercano a +0,8 para los intensivos en capital, donde domina la renta. La tercera columna es la que un estudio agregado habría publicado. Con pocos municipios de trabajo es positiva y apoyaría la conclusión de que los auges alimentan la guerra; con mitad y mitad es pequeña y apoyaría la conclusión de que los precios no importan; con mayoría de trabajo es negativa y apoyaría la conclusión de que la prosperidad pacifica.

Nada cambió en los mecanismos entre las tres líneas: cambió la composición de la muestra. Esta es una razón concreta por la que la literatura entre países sobre «recursos naturales y guerra» ha producido resultados inestables. Como extensión, añade una variable de capacidad estatal que anule la mitad del efecto de la renta cuando es alta y comprueba qué diseño necesitarías para detectarla.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es el perfil de los países donde estallan guerras civiles: ingreso bajo, población grande, inestabilidad política reciente y conflictos anteriores. Esas asociaciones aparecen en bases de datos y especificaciones muy diversas, y sobre ellas hay poca discusión.

Con menos firmeza se sostiene que la exclusión política de grupos y las desigualdades horizontales aumentan el riesgo de rebelión de los grupos afectados, y que los shocks de ingreso afectan a la violencia con un signo que depende del tipo de actividad económica. Hay evidencia seria en ambos casos, pero cada una arrastra su amenaza: en la primera, una codificación que puede ser endógena, esto es, influida por el propio conflicto; en la segunda, la duda de si lo hallado en un país vale para otros. Parecido es el caso de la violencia contra civiles, que parece condicionada por el control territorial y por la forma de financiamiento; allí la evidencia combina estudios de caso profundos con trabajos cuantitativos posteriores de resultados mixtos.

Sigue discutiéndose cuánto pesan los motivos frente a la viabilidad en el inicio, qué papel juega la diversidad étnica, si existe una «maldición de los recursos» general para la guerra y si los modelos de alerta temprana sirven para algo más que una regla simple basada en la historia de conflicto.

Hay lecturas que los datos no permiten. Que los rebeldes sean, en general, delincuentes motivados por lucro es una conclusión que circuló a partir de la etiqueta «codicia» y que conviene a gobiernos interesados en negar causas políticas. Tampoco puede afirmarse que toda rebelión responda a una injusticia, ni que la justicia de una causa informe sobre la conducta de quien la invoca. Y un puntaje de riesgo por país o por región no autoriza intervenciones preventivas sobre poblaciones: con las tasas base y el desempeño disponibles, la mayoría de los señalados serían falsos positivos.

## 🌎 Desde Chile y América Latina

América Latina incomoda a la versión étnica de la teoría del agravio y es terreno fértil para casi todo lo demás. Colombia ha sido uno de los laboratorios principales de la literatura, con datos municipales sobre violencia, coca, café, petróleo y presencia estatal, y con una guerra en la que control territorial, financiamiento ilícito y disputas por tierra se combinan de formas que ninguna etiqueta única recoge.

El Perú de Sendero Luminoso plantea otro problema: una organización con una ideología extremadamente rígida, surgida desde una universidad regional en Ayacucho, que encontró apoyos iniciales en agravios campesinos reales, ejerció una violencia masiva contra el propio campesinado y enfrentó la resistencia de comunidades organizadas en rondas, además de una represión estatal con crímenes graves. El volumen editado por Steve Stern sigue siendo una buena entrada a esa complejidad (Stern, 1998). Es un caso excelente para la distinción entre inicio, organización y violencia contra civiles: la respuesta a cada pregunta es diferente.

Chile ofrece sobre todo guerras civiles decimonónicas breves entre élites con participación popular, en 1829-1830, 1851, 1859 y 1891, y un siglo XX sin guerra civil en el sentido en que la historiografía suele usar el término (cómo codifica 1973 cada base debe revisarse en su libro de códigos), aunque con un golpe y una dictadura cuya violencia fue estatal y unilateral. Esa distinción tiene consecuencias públicas. Describir 1973 como el desenlace de una «guerra interna» fue parte de la justificación de la dictadura; codificarlo como guerra civil en una base de datos reproduciría esa afirmación. La pregunta por si había dos partes armadas organizadas en combate sostenido tiene respuesta empírica, y la respuesta importa. El golpe se estudia en [C106](../B14-guerra-revolucion-y-colapso/C106-golpes-de-estado-y-quiebre-democratico.md).

## 🛠️ Taller y ejercicios

**Taller: la matriz de predicciones.** Toma un conflicto de las independencias hispanoamericanas o uno latinoamericano del siglo XX documentado por al menos dos monografías. Antes de abrirlas, arma una matriz con las tres teorías en filas y cuatro columnas: quién debería movilizarse, dónde, cuándo y qué clase de violencia debería producirse. En cada celda escribe una predicción y el hecho que la contradiría. Solo entonces lee y marca cada celda como apoyada, contradicha o indecidible, con página. Cierra con una página sobre qué teoría arriesgó más, cuál acomodó más y qué fuente de archivo volvería decidible una celda que no lo es. Si lo haces con otras personas, que cada una defienda una teoría y llene la fila de una rival.

**Ejercicio 1 (básico).** Indica qué teoría privilegiaría cada observación y da una lectura alternativa: (a) la rebelión se concentra en zonas montañosas; (b) empieza dos años después de que se aboliera la autonomía de una provincia; (c) se financia con extorsión a una mina.

<details>
<summary>Solución</summary>

(a) Oportunidad por terreno; alternativamente agravio, si las zonas montañosas coinciden con poblaciones excluidas. (b) Agravio por pérdida de estatus; alternativamente oportunidad, si la abolición desmanteló la administración local que contenía la violencia. (c) Codicia o viabilidad; alternativamente, la mina puede ser fuente de agravio por despojo y la extorsión, un medio posterior a una decisión tomada por otras razones.

</details>

**Ejercicio 2 (básico-intermedio).** Recalcula el valor predictivo positivo del modelo del ejemplo trabajado si se aplica a una región donde la tasa base es de 6 %.

<details>
<summary>Solución</summary>

En 10.000 país-años hay 600 inicios. Alarmas verdaderas: $0{,}70\times600=420$. Alarmas falsas: $0{,}10\times9\,400=940$. El VPP es $420/1\,360\approx31\,\%$. El mismo modelo triplica su valor predictivo positivo por aplicarse a una población de mayor riesgo, lo que muestra que el VPP no es una propiedad del modelo por sí solo.

</details>

**Ejercicio 3 (intermedio).** En el diseño de lluvias, enuncia la restricción de exclusión y propón un mecanismo que la viole, junto con un dato que permitiría evaluarlo.

<details>
<summary>Solución</summary>

La restricción afirma que la lluvia afecta a la probabilidad de conflicto solo a través del crecimiento económico. Un mecanismo que la viola: lluvias intensas vuelven intransitables los caminos y dificultan tanto las ofensivas rebeldes como la respuesta estatal. Puede evaluarse comparando el efecto en zonas con alta y baja densidad de caminos pavimentados pero dependencia agrícola similar, o examinando el efecto de la lluvia durante temporadas sin relevancia para los cultivos.

</details>

**Ejercicio 4 (intermedio-avanzado).** Aplica la teoría de Kalyvas a tres pueblos ficticios: A, controlado por completo por el ejército; B, controlado de día y de modo dominante por el ejército, con presencia guerrillera nocturna; C, disputado en partes iguales. Predice el nivel de violencia selectiva y justifica.

<details>
<summary>Solución</summary>

En A se espera poca violencia selectiva, porque la guerrilla no tiene acceso para castigar y el ejército no la necesita tanto, con escasa colaboración rival. En B se espera la mayor violencia selectiva por parte del ejército: tiene capacidad para actuar y los civiles se atreven a denunciar, mientras que la presencia nocturna hace que haya a quién denunciar. En C se espera poca violencia selectiva, porque denunciar es demasiado peligroso ante la posibilidad de represalia, aunque puede haber violencia indiscriminada o combate.

</details>

**Ejercicio 5 (avanzado).** En la práctica en código, deriva analíticamente las dos pendientes por tipo y la proporción de municipios intensivos en trabajo que haría nula la pendiente agregada, suponiendo igual varianza de precios.

<details>
<summary>Solución</summary>

Para trabajo, la pendiente es $-1{,}5\times0{,}8+1{,}2\times0{,}1=-1{,}08$. Para capital, $-1{,}5\times0{,}1+1{,}2\times0{,}8=0{,}81$. Como la media del precio es la misma en ambos tipos y también su varianza, la pendiente agregada es aproximadamente $q(-1{,}08)+(1-q)(0{,}81)$, con $q$ la proporción de trabajo. Se anula en $q=0{,}81/1{,}89\approx0{,}43$. Con 43 % de municipios cafetaleros, un estudio agregado concluiría que los precios no afectan a la violencia mientras la afectan en todos los municipios.

</details>

## ⚠️ Errores frecuentes

**Leer una etiqueta como un motivo.** Que la dependencia de exportaciones primarias prediga guerras no muestra que los rebeldes sean codiciosos; muestra que esos países tienen algo que se puede capturar o un Estado que vive de eso.

**Medir agravios de grupo con variables individuales.** La desigualdad entre personas y la desigualdad entre grupos son objetos distintos, y la teoría del agravio habla de la segunda.

**Confundir inicio y violencia.** Una teoría del comienzo de la guerra no explica la geografía de las masacres, que depende de otras cosas, como quién controla cada zona.

**Evaluar con exactitud.** Con eventos raros, no predecir nada produce exactitudes altísimas. Hay que reportar sensibilidad, valor predictivo y comparación con reglas simples.

**Agregar mecanismos de signo opuesto.** Un coeficiente nulo puede ser el promedio de dos efectos grandes: el café y el petróleo de la práctica en código lo muestran.

**Heredar la categoría de un bando.** «Bandidos», «terroristas», «guerra interna» son con frecuencia afirmaciones de parte. La codificación debe justificarse con hechos observables.

## ✅ Autoevaluación y rúbrica

Vuelve un momento a Pasto y supón que tienes que explicarle el caso a alguien convencido de que «la gente se rebela por plata». Estas preguntas te dirán si ya puedes:

1. ¿Por qué Collier y Hoeffler y Fearon y Laitin pudieron obtener resultados parecidos con teorías distintas?
2. ¿Qué cambió Cederman y sus coautores en la medición del agravio?
3. Explica en tres frases el resultado de Dube y Vargas.
4. ¿Dónde predice Kalyvas la mayor violencia selectiva?
5. ¿Por qué un modelo con 89,7 % de exactitud podía ser más útil que uno con 98,5 %?
6. ¿Qué pregunta empírica hay que responder antes de codificar un episodio como guerra civil?

La matriz del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Predicciones previas | 30 % | Escritas tras leer el caso | Previas y concretas | Cada una con hecho refutador |
| Uso de fuentes | 20 % | Sin páginas | Celdas con página | Contrasta historiografías |
| Separación de preguntas | 20 % | Todo es «causa» | Inicio y violencia separados | Incluye organización |
| Evaluación comparada | 20 % | Declara ganadora | Juzga riesgo y acomodación | Propone test discriminante |
| Lenguaje | 10 % | Categorías de parte | Neutral | Justifica cada categoría disputada |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Agravio colectivo es injusticia percibida hacia un grupo, y no se mide con la desigualdad entre individuos.
> - La explicación por codicia mira si la rebelión puede financiarse.
> - La de oportunidad mira la capacidad del Estado para impedirla.
> - Que una variable prediga guerras no revela los motivos de quienes pelean.
> - Explicar cómo empieza una guerra no explica dónde ocurren las masacres.
>
> **Si te quedas con una sola idea:** una variable que predice una guerra no te dice qué quería la gente que la peleó.
>
> 💡 **Tip:** Fíjate en las palabras con que se nombra a cada bando; heredar esas etiquetas ya es tomar partido.
>
> 💡 **Tip:** Lleva las tres preguntas en paralelo: ¿qué les hicieron?, ¿con qué se paga?, ¿quién podía frenarlo?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Blattman, C., Miguel, E. (2010). *Civil War*. Journal of Economic Literature. — Revisión crítica del campo. Leer las secciones sobre teoría e identificación.
- Cederman, L.-E., Gleditsch, K. S., Buhaug, H. (2013). *Inequality, Grievances, and Civil War*. Cambridge University Press. — Reformulación del agravio con datos de grupos. Leer los capítulos teóricos y el de inicio.
- Collier, P., Hoeffler, A. (2004). *Greed and grievance in civil war*. Oxford Economic Papers. — Artículo que fijó los términos del debate. Leer la justificación de cada indicador.
- Dube, O., Vargas, J. F. (2013). *Commodity Price Shocks and Civil Conflict: Evidence from Colombia*. The Review of Economic Studies. — Diseño con café y petróleo. Leer la estrategia empírica.
- Echeverri, M. (2016). *Indian and Slave Royalists in the Age of Revolution: Reform, Revolution, and Royalism in the Northern Andes, 1780–1825*. Cambridge University Press. — Base del caso de apertura. Leer la introducción y un capítulo sobre Pasto o la costa pacífica.
- Fearon, J. D., Laitin, D. D. (2003). *Ethnicity, Insurgency, and Civil War*. American Political Science Review. — Explicación por condiciones de insurgencia. Leer en paralelo con Collier y Hoeffler.
- Gurr, T. R. (1970). *Why Men Rebel*. Princeton University Press. — Formulación clásica de la privación relativa. Leer los primeros capítulos.
- Kalyvas, S. N. (2006). *The Logic of Violence in Civil War*. Cambridge University Press. — Teoría de la violencia selectiva. Leer los capítulos sobre control y colaboración.
- Miguel, E., Satyanath, S., Sergenti, E. (2004). *Economic Shocks and Civil Conflict: An Instrumental Variables Approach*. Journal of Political Economy. — Diseño con lluvias. Leer preguntando por la restricción de exclusión.
- Stern, S. J. (1998). *Shining and Other Paths: War and Society in Peru, 1980–1995*. Duke University Press. — Volumen colectivo sobre la guerra en el Perú. Leer la introducción y un capítulo regional.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Crítica predictiva a modelos influyentes. Texto breve, leer completo.
- Weinstein, J. M. (2007). *Inside Rebellion: The Politics of Insurgent Violence*. Cambridge University Press. — Recursos, reclutamiento y conducta rebelde. Leer la teoría y el caso peruano.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C103 · La distribución de tamaños de las guerras](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C105 · Teorías de la revolución en cuatro generaciones →](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
