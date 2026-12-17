<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C040 · Distribución de poder y representación](../B07-instituciones-cohesion-y-poder/C040-distribucion-de-poder-y-representacion.md) | [Bloque B07](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C042 · Políticas públicas y evaluación →](../B07-instituciones-cohesion-y-poder/C042-politicas-publicas-y-evaluacion.md) |

🧪 **Práctica del bloque B07:** [Laboratorio](../../labs/B07.md) · [Notebook](../../notebooks/B07.md) · [Evaluación](../../evaluacion/B07.md)
<!-- /nav -->

# C041 · Conflicto, cooperación y prevención

> **Bloque:** [B07 · Instituciones, cohesión y poder](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — existen teorías sólidas sobre por qué fracasa la negociación y por qué se sostiene la cooperación, pero la predicción de episodios concretos es débil y los datos de eventos tienen sesgos de cobertura importantes.

![Un iceberg: arriba los conflictos visibles que dejan documentos y bajo el agua la cooperación que no deja rastro.](../../assets/diagramas/clases/C041.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De por qué algunos conflictos terminan en violencia y muchísimos otros no. La clase enseña a registrar episodios de conflicto sin dejarse llevar por lo que la prensa cubrió o por las palabras de quien escribió, y a no dar por prevenido algo solo porque no ocurrió.
>
> **Piénsalo así.** Si quisieras saber cómo se llevan los vecinos de una cuadra leyendo solo los reclamos que llegan a la municipalidad, creerías que viven peleando. Las cien veces que arreglaron algo conversando no dejaron ningún papel.
>
> **Al terminar vas a poder** armar un registro histórico de conflictos, comparar explicaciones de por qué escalan o se contienen y evaluar con cuidado una afirmación sobre prevención.
<!-- /intro -->

## 🏛️ Caso de apertura

Durante más de dos siglos, la frontera del Biobío combinó violencia e instituciones de negociación. Hubo malocas, campañas militares y alzamientos, y hubo también parlamentos: reuniones solemnes entre autoridades hispanas, y después republicanas, y representantes mapuches, con discursos, intérpretes, regalos y acuerdos sobre paso, comercio, cautivos y misiones. Alrededor de ellas existieron intermediarios, capitanes de amigos, comisarios de naciones y un comercio denso. La frontera fue, por largos periodos, un sistema que administraba el conflicto sin eliminarlo.

Ese arreglo terminó con la ocupación estatal chilena de la Araucanía, desarrollada por etapas desde comienzos de la década de 1860 y completada hacia 1883, en coordinación temporal con la campaña argentina al otro lado de la cordillera. José Bengoa reconstruyó ese proceso dando lugar central a la historia y a la memoria mapuches, y mostró lo que la palabra «pacificación» ocultaba: guerra, destrucción de ganados y sementeras, hambre, epidemias y reducción a una fracción pequeña de las tierras (Bengoa, 1985).

El caso plantea preguntas que ordenan la clase. Primera: ¿por qué fue posible durante tanto tiempo negociar, y por qué dejó de serlo? Una respuesta mira el equilibrio de fuerzas: ferrocarril, telégrafo, fusiles de repetición y un Estado con recursos cambiaron lo que cada parte podía esperar de una guerra. Otra mira los compromisos: un acuerdo con una sociedad políticamente descentralizada era difícil de sostener para ambos lados, y una promesa estatal de respetar tierras cada vez más valiosas era poco creíble. Una tercera mira el valor del objeto en disputa: cuando la tierra cerealera se volvió un negocio, lo que se ganaba conquistándola aumentó.

Segunda pregunta: ¿qué contaríamos? Si construyes una base de «eventos violentos en la frontera, 1800-1900» con documentos estatales y prensa, obtendrás muchos malones y pocas quemas de sementeras por columnas del ejército descritas como tales. El vocabulario de la fuente clasifica antes que tú. Antes de seguir, escribe la definición de episodio que usarías para este caso, de manera que la violencia de cualquiera de las partes entre con la misma regla. Comprobarás que la definición es ya la mitad de la investigación.

## 🎯 Propósito

Si al escribir tu definición de episodio notaste que de ella dependía casi todo lo que podrías concluir después, vas bien. El conflicto es visible y la cooperación no lo es. Una huelga general deja prensa, partes policiales y memoria; diez mil disputas por agua resueltas entre vecinos no dejan casi nada. Si estudias el orden social solo a partir de sus rupturas, terminas con una teoría de por qué hay conflicto que ignora la pregunta simétrica: por qué la mayoría de los conflictos posibles no llega a ser violenta.

Esta clase te enseña a construir y a evaluar un registro histórico de episodios de conflicto, a contrastar explicaciones de por qué escalan o se contienen, y a hablar de prevención sin confundir «no pasó nada» con «lo evitamos». Trabajarás en tres planos. El de los datos, donde decides qué cuenta como episodio, cómo evitas contarlo dos veces y qué hace la cobertura de la prensa con tus cifras. El de la teoría, donde te preguntas por qué actores que perderían peleando no negocian y cómo se sostiene la cooperación sin un árbitro presente en todas partes. Y el de la inferencia, donde aprendes a evaluar algo raro y a entender qué significaría haberlo prevenido.

El caso del bloque incluye conflictos de naturaleza muy distinta: guerras civiles entre élites, huelgas y represión en la era salitrera, y una guerra de ocupación contra la sociedad mapuche precedida por siglos en que la frontera alternó guerra, parlamentos y comercio. Esa variedad te obliga a no meter todo en una columna llamada «conflicto». Una advertencia desde ya: la clase trata de episodios colectivos y de instituciones, y no enseña a identificar ni a vigilar personas.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Definir** una unidad de episodio conflictivo con criterios de inclusión, fechas de inicio y término y regla de deduplicación.
2. **Estimar** cómo un cambio en la cobertura de las fuentes puede producir una tendencia espuria en el número de eventos.
3. **Exponer** la explicación racionalista del fracaso negociador y sus tres mecanismos principales.
4. **Identificar** condiciones institucionales asociadas a la cooperación sostenida en torno a recursos comunes.
5. **Evaluar** un modelo de predicción de eventos raros con métricas adecuadas y tasa base.
6. **Formular** una afirmación de prevención con contrafactual explícito y resultado observable.

**Prerrequisitos:** series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)), legitimidad, confianza y cohesión ([C038](../B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md)) y distribución de poder y representación ([C040](../B07-instituciones-cohesion-y-poder/C040-distribucion-de-poder-y-representacion.md)).

## 🧩 Conceptos clave

**Episodio conflictivo.** Es la unidad con la que contamos: una secuencia acotada de acciones colectivas contenciosas que decides tratar como un solo hecho. Para delimitarla, fijas qué acciones cuentan (mismos actores y mismo reclamo), cuántos días de silencio como máximo pueden separarlas y desde qué tamaño o daño entran al registro. El error típico es contar como diez episodios una huelga de diez días porque apareció en diez ediciones del diario.

**Sesgo de cobertura.** Dice que no todos los episodios tienen la misma probabilidad de quedar registrados, y que esa diferencia depende de cómo es el episodio o de dónde ocurrió. Un diario de la capital cubre mejor lo que pasa cerca de la capital y lo que es violento. Se detecta comparando la tasa de inclusión entre lugares, periodos o tipos de evento con fuentes independientes. No toda pérdida de datos es sesgo: si se pierde al azar el 5 % de los ejemplares de un periódico por humedad, la muestra se reduce pero no se inclina hacia ningún lado.

**Problema de compromiso.** Imagina dos partes que acuerdan algo hoy, pero una de ellas sabe que mañana será mucho más fuerte y podría romper el pacto sin consecuencias. Eso es un problema de compromiso: la imposibilidad de sostener un acuerdo porque alguien tendrá incentivos para incumplirlo, sin un tercero que lo impida. Se identifica cuando se prevé un cambio en la fuerza relativa que haría rentable revisar por la fuerza lo acordado. Se confunde con el problema de información, que es distinto: una negociación que fracasa porque ambas partes ignoraban cuántos soldados tenía la otra no fracasa por falta de compromiso.

**Institución de cooperación.** Es el conjunto de reglas que mantiene conductas beneficiosas para todos cuando cada participante saldría ganando si se desviara, como el reparto de agua de un canal. Se reconoce cuando hay límites de pertenencia, reglas de uso, vigilancia por los propios participantes, sanciones graduadas y un mecanismo para resolver disputas, y todo eso se documenta funcionando. Distínguela del orden por simple coacción: un canal que funciona porque un hacendado amenaza con expulsar a quien saque agua de más no es una institución de cooperación, aunque el agua fluya.

**Tasa base.** Es la frecuencia con que ocurre el evento en la población que estudias, sin condicionar a nada. Se calcula dividiendo las unidades-periodo con evento por el total de unidades-periodo en riesgo. Importa porque protege de un espejismo: un modelo que acierta el 97 % de las veces no vale nada si el evento ocurre en solo el 3 % de los casos, porque quien prediga siempre «no pasa nada» acierta lo mismo.

**Prevención.** Es la reducción de la probabilidad o de la gravedad de un episodio que se puede atribuir a una acción o a una institución. Como el éxito produce una ausencia, solo se puede medir contra algo: la diferencia entre lo observado y lo esperado sin la intervención, con el contrafactual construido por un método declarado. Que no hubiera motines tras crear una guardia municipal no prueba prevención si tampoco los hubo en ciudades parecidas sin guardia.

## 📖 Desarrollo

### Origen intelectual: por qué no se negocia

Si la guerra es costosa, debería existir casi siempre un acuerdo que ambas partes prefieran a pelear: el resultado esperado de la guerra, sin sus costos. James Fearon formuló con claridad esa paradoja y mostró que, para actores racionales, su fracaso requiere algún mecanismo específico. Identificó principalmente tres: **información privada** sobre capacidad o resolución, con incentivos para exagerarla; **problemas de compromiso**, cuando no puede creerse que lo acordado se respete tras un cambio de fuerzas; e **indivisibilidad** del objeto en disputa, que consideró menos convincente como causa general (Fearon, 1995).

El valor del marco para la historia está en sus huellas. La información privada predice guerras que se acortan a medida que el combate revela la fuerza real. Los problemas de compromiso predicen guerras largas, o preventivas, en momentos de cambio rápido del poder relativo, y acuerdos que fracasan aun con buena información. Un historiador puede buscar en la correspondencia de los actores qué temían: ser engañados sobre el presente o ser atacados en el futuro.

Charles Tilly aportó una perspectiva complementaria, menos centrada en la decisión y más en los mecanismos relacionales. Mostró que formas muy distintas de violencia colectiva, desde riñas de taberna hasta guerras, pueden ordenarse según el grado de coordinación entre los participantes y la relevancia de la violencia en la interacción, y que procesos recurrentes como la activación de fronteras entre «nosotros» y «ellos» o la acción de especialistas en coerción atraviesan esas formas (Tilly, 2003). La consecuencia metodológica es que el número de muertos no basta para clasificar un episodio.

### Mecanismo: cómo se sostiene la cooperación

La pregunta inversa tiene su propia tradición. Robert Axelrod mostró, con torneos computacionales del dilema del prisionero iterado (un juego en que dos personas pueden cooperar o traicionarse y que se repite muchas veces), que estrategias simples de reciprocidad pueden sostener cooperación entre actores interesados cuando la interacción se repite y el futuro pesa lo suficiente (Axelrod, 1984). El resultado es elegante y frágil: depende de poder observar la conducta del otro, de seguir encontrándolo y de que los errores no desencadenen represalias en cadena.

Elinor Ostrom estudió cómo comunidades reales resuelven esos problemas en torno a bosques, pesquerías, pastos y sistemas de riego, algunos durante siglos, sin privatización ni mando estatal directo. De los casos duraderos extrajo principios de diseño: límites claros, correspondencia entre reglas y condiciones locales, participación en la modificación de las reglas, vigilancia responsable ante los usuarios, sanciones graduadas, instancias baratas de resolución de conflictos, reconocimiento externo del derecho a organizarse y anidamiento en sistemas mayores (Ostrom, 1990). Su trabajo convirtió la cooperación en un objeto empírico.

Ambas tradiciones sugieren dónde puede romperse el orden: cuando se acorta el horizonte temporal, cuando entran actores que no volverán, cuando cae la capacidad de observar o cuando una autoridad externa anula las reglas locales sin reemplazar sus funciones. Los modelos formales de cooperación se desarrollan en [C057](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md) y su erosión, en [C101](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md).

```mermaid
flowchart TD
    A["Disputa latente"] --> B{"¿Existe una institución de resolución reconocida?"}
    B -->|"Sí"| C["Negociación o arbitraje"]
    B -->|"No"| D["Negociación directa"]
    C --> E{"¿Acuerdo creíble?"}
    D --> E
    E -->|"Sí"| F["Cooperación vigilada"]
    F -->|"Las sanciones graduadas funcionan"| F
    E -->|"No, por información"| G["Prueba de fuerza limitada"]
    G --> H["Se revela la capacidad"]
    H --> E
    E -->|"No, por compromiso"| I["Escalada"]
    I --> J{"¿Hay garante externo?"}
    J -->|"Sí"| K["Acuerdo garantizado"]
    J -->|"No"| L["Violencia prolongada o imposición"]
```

### Medición: datos de eventos

La base empírica de buena parte de la investigación cuantitativa sobre conflicto son los datos de eventos: registros de quién hizo qué, contra quién, dónde y cuándo, extraídos de prensa y otras fuentes. Para el periodo contemporáneo, ACLED es un ejemplo mayor, diseñado para registrar episodios con fecha, localización y actores a escala subnacional (Raleigh et al., 2010). Para periodos anteriores, los investigadores construyen sus propias bases con hemerotecas y archivos.

Los problemas están bien catalogados. Jennifer Earl y colaboradores revisaron el uso de prensa en el estudio de la acción colectiva y distinguieron dos sesgos: de **selección**, porque se cubren preferentemente eventos grandes, violentos, cercanos al medio o ligados a temas en agenda, y de **descripción**, porque lo que se dice del evento, número de participantes, quién inició la violencia, qué se pedía, puede estar sesgado aun cuando el evento se registre. Encuentran que los hechos básicos tienden a ser más fiables que las interpretaciones (Earl et al., 2004).

De ahí sale un protocolo mínimo. Documentar qué fuentes se usaron en cada año, porque abrir o cerrar un diario cambia la serie. Deduplicar por episodio conservando la trazabilidad hacia cada nota. Codificar por separado hechos (fecha, lugar) y atribuciones (iniciador, motivo). Contrastar una submuestra con una segunda fuente de signo político distinto. Y, cuando existan dos fuentes independientes, usar el solapamiento entre ellas para estimar cuántos episodios no registró ninguna, con la lógica de captura y recaptura que aparece en el ejemplo trabajado.

### Variantes: predecir lo raro

Los episodios graves son raros, y eso cambia la estadística. Gary King y Langche Zeng mostraron que la regresión logística estándar (la técnica habitual para estimar la probabilidad de que algo ocurra o no) puede subestimar la probabilidad de eventos raros en muestras finitas y propusieron correcciones, además de discutir diseños que muestrean todos los eventos y una fracción de los no eventos (King y Zeng, 2001).

Más fundamental es la diferencia entre significación y capacidad predictiva. Michael Ward, Brian Greenhill y Kristin Bakke tomaron modelos influyentes de inicio de guerra civil y mostraron que variables estadísticamente significativas aportaban muy poco a la predicción fuera de muestra, es decir, sobre datos que el modelo no había usado para ajustarse, con consecuencias serias si esos coeficientes se usaban para orientar políticas (Ward, Greenhill y Bakke, 2010). Para la cliodinámica, que aspira a identificar condiciones de inestabilidad, la lección es directa: toda variable propuesta debe evaluarse por cuánto mejora la anticipación sobre la tasa base y sobre modelos triviales, como «habrá conflicto donde hubo conflicto reciente».

Las métricas acompañan. Con eventos raros se reportan sensibilidad (qué fracción de los episodios se anticipó), precisión (qué fracción de las alarmas acertó) y calibración (si donde se dijo 10 % ocurrió alrededor de una de cada diez veces). La exactitud global no informa. Estos temas se amplían en [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md).

### Frontera: prevención, uso y límites

Evaluar prevención es especialmente difícil porque el éxito produce una ausencia. Tres diseños ayudan. Comparar lugares que adoptaron una institución de mediación en fechas distintas, con sus tendencias previas. Estudiar resultados intermedios que la teoría predice, como disputas llevadas a arbitraje o duración de los episodios ya iniciados. Y examinar la severidad condicional: quizá la institución no reduce el número de huelgas y sí la proporción que termina con muertos.

Hay además una cuestión de uso. Los modelos de riesgo de conflicto pueden servir para asignar mediadores, ayuda o atención sanitaria, y pueden servir a gobiernos para anticiparse a una protesta legítima y sofocarla. El mismo mapa de calor es compatible con ambos destinos. La práctica responsable trabaja con unidades agregadas, evita cualquier producto que puntúe personas o identifique organizadores, publica métodos y errores y discute quién tendrá acceso a los resultados. Esta discusión continúa la de ética de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md).

Un último límite afecta a la forma misma de las bases. Un registro de episodios organiza el pasado en filas con fecha de inicio y de término, y esa estructura favorece conflictos que estallan y se cierran. Las formas lentas, como la pérdida gradual de tierras por deudas, litigios y cercos, o el hostigamiento sostenido a una organización, pueden producir más daño que muchos motines y no generar ninguna fila. Quien use datos de eventos para hablar del nivel de conflicto de una sociedad debería añadir, al menos, una fuente sensible a procesos: expedientes judiciales por tierras, series de desalojos, peticiones reiteradas ante una misma autoridad.

## 🧮 Ejemplo trabajado

![Diagrama de Venn de huelgas registradas por un diario y por la policía, con tres estimaciones del total.](../../assets/diagramas/clases/C041-ejemplo.svg)

Queremos contar las huelgas de un año en un puerto **ficticio**. Disponemos de dos fuentes: un diario comercial y los libros de partes de la policía portuaria. Todos los datos son inventados.

**Paso 1. De notas a episodios.** El diario contiene 74 notas que mencionan huelgas. Aplicamos la regla: mismas empresas o gremio, mismo reclamo y menos de siete días sin actividad entre menciones forman un episodio. Las 74 notas se agrupan en 30 episodios. Un conteo de notas habría multiplicado las huelgas por 2,5.

**Paso 2. La segunda fuente.** Los partes policiales, procesados con la misma regla, arrojan 24 episodios.

**Paso 3. El solapamiento.** Cotejando fecha, lugar y gremio, 18 episodios aparecen en ambas fuentes. El total de episodios distintos observados es $30+24-18 = 36$.

**Paso 4. Estimar los no observados.** La idea viene de la ecología: para saber cuántos peces hay en un estanque se marca una muestra, se vuelve a pescar, y la proporción de peces marcados en la segunda pesca indica cuántos hay en total. Aquí cada fuente hace de «pesca». Si la probabilidad de aparecer en una fuente fuera independiente de la de aparecer en la otra y todos los episodios fueran igualmente detectables, el estimador de Lincoln-Petersen daría

$$
\hat N = \frac{n_1 n_2}{m} = \frac{30\times 24}{18} = 40.
$$

Habría unos 4 episodios que no registró ninguna de las dos. La cobertura estimada del diario sería $30/40 = 75\,\%$ y la de la policía, 60 %.

**Paso 5. Cuestionar la independencia.** Los dos supuestos son dudosos. Las huelgas grandes tienden a aparecer en ambas fuentes, lo que genera dependencia positiva, y con dependencia positiva el estimador **subestima** el total. Estratificamos por tamaño. Entre las huelgas grandes, el diario tiene 16, la policía 15 y comparten 15: estimación $16\times 15/15 = 16$. Entre las pequeñas, el diario tiene 14, la policía 9 y comparten 3: estimación $14\times 9/3 = 42$. El total estratificado es $16+42 = 58$, frente a 40 sin estratificar.

**Paso 6. Redactar.** «Dos fuentes registran 36 episodios distintos de huelga. Un estimador de captura y recaptura sin estratificar sugiere 40, pero la detección depende fuertemente del tamaño; estratificando, la estimación sube a 58 y es inestable, porque el estrato pequeño descansa sobre solo tres coincidencias. Puede afirmarse que hubo al menos 36 episodios y que la omisión se concentra en huelgas pequeñas. No debe compararse el conteo de este año con el de años en que existía una sola de las dos fuentes». El número más seguro del informe es la cota inferior.

## 💻 Práctica en código

El programa muestra cómo el crecimiento de la prensa puede fabricar una ola de conflicto. Genera cuarenta años **sintéticos** en los que la tasa verdadera de episodios es constante, con un 70 % de episodios pequeños y un 30 % de grandes. La probabilidad de registrar un episodio grande es alta desde el principio; la de registrar uno pequeño crece con el número de periódicos. Luego compara la tendencia verdadera con la observada, para todos los episodios y para los grandes por separado.

```python
import random
from statistics import linear_regression, mean

rng = random.Random(41)
anos = list(range(1880, 1920))
verdad, obs_total, obs_grandes = [], [], []

for t, ano in enumerate(anos):
    n = sum(rng.random() < 0.25 for _ in range(240))      # tasa verdadera constante
    p_pequeno = 0.15 + 0.60 * t / (len(anos) - 1)         # cobertura que mejora
    tot = grandes = 0
    for _ in range(n):
        if rng.random() < 0.30:
            visto = rng.random() < 0.92
            grandes += visto
        else:
            visto = rng.random() < p_pequeno
        tot += visto
    verdad.append(n); obs_total.append(tot); obs_grandes.append(grandes)

def resumen(nombre, serie):
    m, _ = linear_regression(anos, serie)
    ini, fin = mean(serie[:10]), mean(serie[-10:])
    print(f"{nombre:22s} 1880s {ini:5.1f}   1910s {fin:5.1f}   cambio {100 * (fin / ini - 1):+6.1f} %   pendiente {m:+5.2f}/ano")

resumen("episodios verdaderos", verdad)
resumen("episodios registrados", obs_total)
resumen("solo grandes", obs_grandes)
```

La primera fila muestra lo que ocurrió: ninguna tendencia más allá de la variación aleatoria. La segunda muestra lo que vería un investigador que cuente episodios en la prensa: un aumento fuerte entre la primera y la última década, con una pendiente claramente positiva. Ese historiador escribiría sobre el ascenso de la conflictividad obrera y tendría un gráfico para probarlo. La tercera fila sugiere el remedio parcial: restringida a episodios grandes, cuya probabilidad de registro es estable, la pendiente se vuelve muy pequeña. El cambio porcentual entre décadas no es exactamente cero, porque son menos eventos y el ruido de muestreo pesa más, pero está lejos del aumento aparente de la segunda fila.

El remedio tiene un costo, porque cambia la pregunta: ya no se habla de conflictividad en general, sino de episodios grandes. Prueba dos extensiones. Introduce censura gubernamental durante diez años que reduzca a la mitad la cobertura de episodios grandes y observa la «pacificación» aparente. Después añade un aumento verdadero de 30 % en la tasa hacia el final y comprueba si puedes distinguirlo de la mejora de cobertura sin información adicional.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas bien establecidas. La primera es que los conteos de eventos basados en prensa están afectados por selección ligada al tamaño, a la violencia, a la cercanía y a la atención pública del momento, de modo que sus tendencias no pueden leerse sin examinar la cobertura (Earl et al., 2004). La segunda es que comunidades humanas han mantenido durante periodos muy largos instituciones de cooperación en torno a recursos comunes, y que ni la privatización ni el mando estatal son condiciones necesarias para ello (Ostrom, 1990).

Con menos firmeza se sostienen los principios de diseño institucional asociados a esa persistencia, que se derivaron de casos comparados y arrastran el riesgo de selección: si buscas rasgos comunes en las instituciones que sobrevivieron, no sabes si las que fracasaron también los tenían. Lo mismo vale para el marco de información y compromiso, útil para ordenar explicaciones de guerras concretas pero no una prueba de que fueran esas las causas.

Se discute sobre todo la capacidad de predecir el inicio de conflictos graves con variables estructurales. El desempeño fuera de muestra ha sido modesto y depende mucho de incluir la historia reciente de conflicto (Ward, Greenhill y Bakke, 2010). También se discute cuánto explican los modelos racionalistas cuando los actores no son unitarios o cuando la violencia misma produce a los bandos.

Lo que la evidencia no permite es afirmar que un periodo sin episodios registrados haya sido pacífico, que la represión que acorta un episodio haya prevenido el conflicto, ni que un modelo de riesgo agregado diga algo sobre la conducta de una persona. Tampoco que la cooperación sea siempre deseable: también se coopera para excluir y para ejercer violencia contra terceros.

## 🌎 Desde Chile y América Latina

La historia chilena del conflicto social de fines del siglo XIX y comienzos del XX permite trabajar casi todos los problemas de la clase. Sergio Grez reconstruyó la trayectoria del movimiento popular urbano desde el mutualismo y los proyectos de «regeneración del pueblo» hasta la huelga general de 1890, que se inició en el norte salitrero y se extendió a otros lugares, mostrando que la protesta visible descansaba sobre décadas de organización mucho menos visible (Grez Toso, 1997). Peter DeShazo siguió después a trabajadores y sindicatos urbanos entre 1902 y 1927 (DeShazo, 1983).

La represión forma parte del objeto. Valparaíso en 1903, Santiago en 1905, Iquique en 1907: en episodios como esos, el número de muertos ha sido materia de estimaciones muy dispares, con cifras oficiales bajas y cifras de testigos o de organizaciones obreras mucho mayores. Un registro responsable reporta el rango y la procedencia de cada extremo y no promedia. Elegir una cifra única es tomar partido por una fuente sin decirlo.

El lado cooperativo también tiene archivo: mutuales, con sus reglamentos, cuotas, auxilios por enfermedad y sanciones internas; asociaciones de canalistas en el valle central, con reglas de reparto de agua y jueces propios; comités y ollas comunes en las crisis. Son casos chilenos para aplicar las preguntas de Ostrom, incluida la incómoda de quién quedaba fuera de los límites de pertenencia.

En América Latina, la agenda de prevención tiene además una tradición propia de comisiones de verdad, desde la argentina de 1983-1984 hasta la chilena de 1990-1991, la peruana y la colombiana. Sus informes son a la vez fuentes de datos sobre violencia, con metodologías de documentación que incluyen estimación de casos no registrados en algunos de ellos, e instituciones cuya contribución a prevenir recurrencias es objeto de estudio. Trabajar con esos materiales exige recordar que cada registro es una persona y que hay familiares vivos.

## 🛠️ Taller y ejercicios

**Taller: un registro de episodios.** Elige una ciudad latinoamericana, un año anterior a 1930 y un tipo de episodio. Primero escribe el codebook, el manual del registro: regla de inclusión, regla de deduplicación, campos de hecho y campos de atribución. Después codifica un mes a partir de una hemeroteca digital o de una fuente secundaria con cronología detallada. Finalmente, contrasta con una segunda fuente y reporta: episodios en cada una, solapamiento y diferencias de descripción en un caso coincidente. El producto es la tabla, el codebook y una página titulada «Lo que este registro no permite decir». Si lo haces con otras personas, codifiquen el mismo mes por separado y comparen cuántos episodios cuenta cada una.

**Ejercicio 1 (básico).** Con la regla «mismo gremio y mismo reclamo, con menos de siete días sin menciones», agrupa en episodios: estibadores por salario, menciones los días 2, 3, 5 y 20 del mes; panaderos por descanso dominical, días 4 y 9; estibadores por un despido, día 6.

<details>
<summary>Solución</summary>

Hay cuatro episodios. Estibadores por salario, días 2 a 5: uno. Estibadores por salario, día 20: otro, porque pasaron quince días sin menciones. Panaderos, días 4 y 9: uno, con cinco días entre menciones. Estibadores por un despido, día 6: uno distinto, porque el reclamo es diferente. Con otra regla de reclamo el conteo cambiaría, por lo que la regla debe publicarse.

</details>

**Ejercicio 2 (básico-intermedio).** Dos fuentes registran 50 y 40 episodios y comparten 25. Calcula el número de episodios distintos observados y la estimación de Lincoln-Petersen. ¿En qué dirección se sesga si los episodios violentos son más visibles para ambas?

<details>
<summary>Solución</summary>

Observados: $50+40-25 = 65$. Estimación: $50\times 40/25 = 80$, es decir, unos 15 episodios no registrados por ninguna. Si la violencia aumenta la probabilidad de aparecer en ambas fuentes, hay dependencia positiva, el solapamiento está inflado respecto del caso independiente y la estimación subestima el total.

</details>

**Ejercicio 3 (intermedio).** Un modelo evalúa 1.000 municipios-año, de los cuales 40 tuvieron un episodio grave. Emite 100 alarmas y 24 de ellas corresponden a episodios. Calcula sensibilidad, precisión y exactitud, y compara la exactitud con la de no emitir ninguna alarma.

<details>
<summary>Solución</summary>

Sensibilidad: $24/40 = 60\,\%$. Precisión: $24/100 = 24\,\%$. Exactitud: hay 24 verdaderos positivos y $960-76 = 884$ verdaderos negativos, de modo que $908/1.000 = 90{,}8\,\%$. No emitir ninguna alarma tendría exactitud de 96 %. El modelo es «menos exacto» que no hacer nada y a la vez multiplica por seis la tasa base entre sus alarmas, de 4 % a 24 %. Por eso la exactitud no sirve aquí.

</details>

**Ejercicio 4 (intermedio-avanzado).** Aplica el marco de Fearon a la guerra civil chilena de 1891. Formula una hipótesis de información y una de compromiso, e indica qué documento buscarías para cada una.

<details>
<summary>Solución</summary>

Hipótesis de información: cada bando sobrestimaba su capacidad, en particular respecto de la lealtad del ejército y de la posibilidad de sostener una campaña desde el norte con la renta salitrera. Buscaría correspondencia anterior a enero de 1891 con evaluaciones de fuerza y ver si el conflicto se volvió negociable a medida que se revelaba la real. Hipótesis de compromiso: la oposición parlamentaria no podía creer que, pasada la crisis, el Ejecutivo renunciara a controlar la elección siguiente y la sucesión, de modo que ninguna promesa bastaba. Buscaría propuestas de arreglo rechazadas y los motivos aducidos, en especial referencias a garantías electorales futuras. Ambas pueden operar en fases distintas.

</details>

**Ejercicio 5 (avanzado).** Un gobierno municipal afirma que su oficina de mediación laboral previno huelgas, porque estas cayeron 30 % en los tres años posteriores a su creación. Diseña una evaluación y nombra tres explicaciones rivales.

<details>
<summary>Solución</summary>

Rivales: reversión a la media, si la oficina se creó tras un máximo de conflicto; cambio macroeconómico, porque en recesión con desempleo alto se hace menos huelga; y cambio en el registro, si la propia oficina clasifica paros como disputas en mediación. Un diseño razonable compara con municipios similares sin oficina, con series de varios años anteriores para examinar tendencias, usa una fuente de conteo ajena a la oficina y añade resultados intermedios, como proporción de disputas resueltas sin paro y duración de los paros ocurridos. Debe fijarse de antemano qué patrón contaría como ausencia de efecto.

</details>

## ⚠️ Errores frecuentes

**Contar menciones como eventos.** Sin deduplicación, la serie mide la atención del periodismo y no los hechos. Un episodio célebre puede pesar más que un año entero.

**Leer una ola donde creció la prensa.** La expansión de periódicos, telégrafos o digitalización produce aumentos de eventos registrados aunque la conflictividad no cambie. Documenta siempre la cobertura por año.

**Heredar el vocabulario de la fuente.** Palabras como «desorden», «malón», «pacificación» o «restablecimiento del orden» ya asignan responsabilidad. Los campos de hecho deben poder llenarse sin ellas.

**Elegir una cifra de muertos.** Cuando hay estimaciones incompatibles, se reporta el rango con su procedencia. Promediar una cifra oficial y una testimonial no produce una tercera cifra válida.

**Evaluar con exactitud global.** Con eventos raros premia al modelo que nunca avisa. Lo correcto es reportar sensibilidad, precisión y calibración contra la tasa base.

**Atribuir la calma a la última medida.** Las intervenciones se adoptan con frecuencia en los máximos de conflicto, y después de un máximo lo habitual es bajar. Sin comparación, la prevención es solo una conjetura.

## ✅ Autoevaluación y rúbrica

Piensa en un conflicto que conozcas y en cómo lo contarías a alguien que nunca oyó hablar de él. Escribe tus respuestas a estas preguntas, sin mirar la clase, y luego verifica con ella:

1. ¿Por qué, según Fearon, la guerra entre actores racionales requiere una explicación específica?
2. Distingue sesgo de selección y sesgo de descripción en datos de prensa con un ejemplo de cada uno.
3. ¿Qué supuestos necesita el estimador de Lincoln-Petersen y qué ocurre con dependencia positiva?
4. Nombra cuatro principios de diseño de Ostrom y aplícalos a una asociación de canalistas.
5. ¿Qué mostró el trabajo de Ward, Greenhill y Bakke sobre significación y predicción?
6. ¿Qué diferencia hay entre prevenir un episodio y reducir su severidad, y cómo se mediría cada cosa?

El registro de episodios se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Codebook | 25 % | Sin reglas escritas | Inclusión y deduplicación explícitas | Aplica igual a la violencia de todas las partes |
| Trazabilidad | 20 % | Conteos sin origen | Cada episodio enlaza a sus notas | Separa hecho y atribución |
| Contraste de fuentes | 25 % | Una sola fuente | Dos fuentes y solapamiento | Discute dependencia entre ellas |
| Límites | 15 % | No declarados | Cobertura descrita | Indica dirección probable del sesgo |
| Cuidado ético | 15 % | Expone personas sin necesidad | Trabajo a nivel de episodio | Trata cifras de víctimas con rango y procedencia |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El conflicto deja documentos; la cooperación casi nunca.
> - Diez noticias sobre una misma huelga son un episodio, no diez.
> - Si aparece más prensa, parecerá que hay más conflicto.
> - A veces no se negocia porque nadie puede garantizar que la otra parte cumpla después.
> - Que haya calma tras una medida no prueba que la medida la produjera.
>
> **Si te quedas con una sola idea:** contar conflictos es también contar quién los registró, cómo y con qué palabras.
>
> 💡 **Tip:** El caso incluye violencia contra personas y comunidades reales. Fíjate en palabras como «pacificación»: muchas veces traen la versión de una de las partes.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Fearon, J. D. (1995). *Rationalist explanations for war*. International Organization. — Marco de información, compromiso e indivisibilidad. Leer primero el planteamiento de la paradoja.
- Tilly, C. (2003). *The Politics of Collective Violence*. Cambridge University Press. — Mecanismos relacionales a través de formas de violencia. Empezar por la tipología inicial.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books. — Reciprocidad en interacción repetida. Leer preguntando qué condiciones faltan en un caso histórico concreto.
- Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press. — Instituciones de recursos comunes y principios de diseño. Leer los casos de riego con un canal chileno en mente.
- Raleigh, C., Linke, A., Hegre, H., et al. (2010). *Introducing ACLED: An armed conflict location and event dataset*. Journal of Peace Research. — Diseño de una base contemporánea de eventos. Atender a la definición de evento y a las fuentes.
- Earl, J., Martin, A., McCarthy, J. D., et al. (2004). *The use of newspaper data in the study of collective action*. Annual Review of Sociology. — Revisión de sesgos de selección y descripción. Lectura obligada antes del taller.
- King, G., Zeng, L. (2001). *Logistic regression in rare events data*. Political Analysis. — Estimación con eventos raros. Leer la intuición del problema antes de las correcciones.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Significación frente a capacidad predictiva. Atender a la evaluación fuera de muestra.
- Bengoa, J. (1985). *Historia del pueblo mapuche: siglos XIX y XX*. Ediciones Sur. — Historia de la frontera, la ocupación y sus consecuencias. Lectura central para el caso de apertura.
- Grez Toso, S. (1997). *De la “regeneración del pueblo” a la huelga general: génesis y evolución histórica del movimiento popular en Chile (1810-1890)*. DIBAM. — Organización y protesta popular en el siglo XIX chileno. Leer los capítulos finales sobre 1890.
- DeShazo, P. (1983). *Urban Workers and Labor Unions in Chile, 1902–1927*. University of Wisconsin Press. — Conflicto laboral urbano en la era salitrera. Útil para construir definiciones de episodio.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C040 · Distribución de poder y representación](../B07-instituciones-cohesion-y-poder/C040-distribucion-de-poder-y-representacion.md) | [Bloque B07](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C042 · Políticas públicas y evaluación →](../B07-instituciones-cohesion-y-poder/C042-politicas-publicas-y-evaluacion.md) |

🧪 **Práctica del bloque B07:** [Laboratorio](../../labs/B07.md) · [Notebook](../../notebooks/B07.md) · [Evaluación](../../evaluacion/B07.md)
