<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C101 · Normas, confianza y colapso de la cooperación](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C103 · La distribución de tamaños de las guerras →](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C102 · Medir la guerra: bases de datos y conteo de muertes

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — las definiciones de las grandes bases y las técnicas de estimación por sistemas múltiples están formalizadas; sus resultados en conflictos concretos pueden diferir mucho según definiciones y supuestos.

![Cuatro círculos muestran qué muertes ve cada definición: documentadas con nombre, en batalla, violentas y de más por la guerra](../../assets/diagramas/clases/C102.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se cuentan los muertos de una guerra. Cada número fue una persona, y aun así hay que construirlo con cuidado, porque «muertes en batalla», «muertes violentas» y «muertes de más por el conflicto» son cosas distintas y pueden dar cifras muy diferentes.
>
> **Piénsalo así.** Si se pregunta cuántas personas se atendieron por una epidemia en una comuna, la respuesta cambia según se cuente a quien llegó a urgencias, a quien tuvo diagnóstico o a quien se enfermó en su casa. Ninguna cifra es falsa por eso, pero compararlas sin decir qué cuenta cada una sí induce a error.
>
> **Al terminar vas a poder** elegir y reportar una estimación de muertes diciendo qué incluye, cómo se obtuvo y qué incertidumbre tiene.
<!-- /intro -->

## 🏛️ Caso de apertura

El caso conductor de este bloque son las independencias hispanoamericanas, que fueron a la vez guerra internacional, guerra civil, revolución y colapso imperial. Hagamos la primera pregunta: ¿cuántas personas murieron?

Tomemos Venezuela y la Nueva Granada entre 1810 y 1823. Hubo batallas entre formaciones regulares, de las que se conservan partes de oficiales con cifras de bajas propias y enemigas, redactados por quien tenía razones para reducir unas y aumentar otras. Hubo ejecuciones de prisioneros y de civiles por ambos bandos, en particular durante la fase abierta por el decreto de guerra a muerte firmado por Bolívar en 1813. Hubo saqueos, levas forzadas, marchas en las que se murió de hambre, frío o enfermedad, epidemias favorecidas por los desplazamientos, un terremoto en 1812 en plena guerra y una caída de la producción que golpeó la alimentación. Hubo deserción y huida, que hacen desaparecer personas de los padrones sin que hayan muerto. Clément Thibaud ha mostrado cuánto cambiaron además los propios ejércitos, de milicias locales a fuerzas profesionalizadas, con composiciones y mortalidades muy distintas según el momento (Thibaud, 2003).

Ahora supón que un manual afirma que «la guerra costó a Venezuela una cuarta parte de su población». Esa clase de cifra suele obtenerse comparando recuentos o estimaciones demográficas anteriores y posteriores. Hazle preguntas. ¿Es pérdida de población, que incluye emigración y nacimientos que no ocurrieron, o son muertes? ¿Se atribuye a la guerra la mortalidad del terremoto? ¿Qué cobertura tenía cada recuento? ¿Se compara el mismo territorio?

Y supón que otro autor, sumando partes de batalla, obtiene una cifra muchas veces menor y concluye que la guerra fue poco letal. Tampoco miente necesariamente: está contando otra cosa, con una fuente que solo ve soldados en días de combate.

Antes de seguir, escribe las cuatro cifras que querrías tener para este conflicto, definidas con precisión, y junto a cada una la fuente con la que intentarías estimarla. Marca cuáles crees que no podrán estimarse nunca. Esa marca también es un resultado.

## 🎯 Propósito

Si hiciste la lista de las cuatro cifras, probablemente notaste algo incómodo: el manual de la «cuarta parte de la población» y el autor que suma partes de batalla pueden tener razón a la vez, porque no están contando lo mismo. «¿Cuántos murieron?» esconde al menos cuatro preguntas: cuántos en combate, cuántos por violencia directa de cualquier actor, cuántos por el hambre, la enfermedad o la huida que trajo la guerra y cuántos están documentados con nombre. Entre la primera respuesta y la tercera puede haber un orden de magnitud.

En esta clase vas a aprender a no mezclarlas. Leerás cómo definen una muerte de guerra Correlates of War y UCDP, calcularás con dos listas incompletas cuántas víctimas podrían faltar en ambas y verás, con una simulación, cómo esa cuenta se equivoca mucho cuando las listas tienden a encontrar a las mismas personas. También leerás una disputa real, la de las cifras peruanas, para localizar en qué supuesto discrepan quienes la sostienen.

Importa por dos razones. Casi todo el bloque usa estas cifras como materia prima, desde la forma de la distribución de tamaños hasta la evaluación de una paz. Y porque cada unidad de la tabla fue una persona: la cifra que publiques puede servir para reconocerla, para repararla o para negarla. Conviene aprender a escribirla de modo que un estadístico y un familiar la lean sin sentirse engañados.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** muertes en batalla, muertes violentas, exceso de mortalidad y víctimas documentadas.
2. **Comparar** los criterios de inclusión de Correlates of War y de UCDP y prever cómo afectan a una serie.
3. **Calcular** una estimación de captura y recaptura con dos listas y enunciar sus supuestos.
4. **Simular** la dirección del sesgo cuando las listas son dependientes.
5. **Evaluar** una controversia publicada sobre estimación de víctimas identificando qué se disputa exactamente.
6. **Aplicar** la distinción entre tipos de muerte a las guerras de independencia hispanoamericanas.
7. **Redactar** una cifra con su definición, su rango, su método y su fuente.

**Prerrequisitos:** fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)), valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)), probabilidad, inferencia e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)) y la discusión sobre soberanía y daño en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

## 🧩 Conceptos clave

**Muertes en batalla.** Son las personas que mueren a causa de las operaciones de combate entre las partes de un conflicto: un asalto, un bombardeo, una emboscada. Entran combatientes y también civiles que quedaron en medio del combate. Se reconocen porque hay un enfrentamiento con fecha y lugar al que se las puede atribuir. Se confunden con cualquier muerte violenta, y no lo son: los doscientos prisioneros fusilados una semana después de la batalla quedan, bajo las definiciones habituales, fuera de esta categoría.

**Muertes violentas.** Esta categoría es más ancha, porque cuenta también lo que ocurre lejos del frente: masacres, ejecuciones, desapariciones que terminaron en muerte y otras formas de violencia letal que se atribuyen a los actores del conflicto, haya habido combate o no. Cada base de datos debe decidir además qué hace con la violencia criminal que se mezcla con la política, y esa regla tiene que estar escrita. Lo que sigue quedando fuera es la muerte que la guerra causa sin que nadie dispare: un niño que muere de diarrea en un campamento de desplazados es, en un sentido razonable, una víctima de la guerra y, sin embargo, no una muerte violenta.

**Exceso de mortalidad.** Piensa en cuántas personas habrían muerto en ese lugar y ese periodo si la guerra no hubiera ocurrido; el exceso es la diferencia entre eso y lo que realmente pasó. Recoge, por tanto, los muertos por hambre, enfermedad y desplazamiento que las categorías anteriores no ven. Se estima contra una mortalidad de referencia que el autor tiene que declarar, y se informa junto con el periodo, la población expuesta y cuánto cambia el resultado si se cambia esa referencia. Es fácil confundirlo con la pérdida de población, y no es lo mismo: restar los resultados de dos censos mezcla muertes con emigración, nacimientos que no ocurrieron y cambios en la cobertura del recuento.

**Umbral de inclusión.** Antes de que un episodio aparezca en una base de datos tiene que alcanzar un mínimo, y ese mínimo decide qué vemos. Se formula en muertes por año o por conflicto y con requisitos sobre quiénes combaten. El conflicto armado estatal de UCDP, por ejemplo, exige al menos 25 muertes en batalla en un año calendario, mientras que la base de Correlates of War pide mil para hablar de guerra. El error clásico es leer la ausencia como paz: un país que no figura en una base con umbral de mil muertes puede haber vivido un conflicto muy duro, solo que más pequeño que el mínimo.

**Estimación por sistemas múltiples.** Imagina varias listas de víctimas, hechas por la prensa, por una organización de derechos humanos y por un registro del Estado, cada una incompleta. Si se enlaza cada nombre entre listas, el grado en que se solapan dice algo sobre cuántas personas no aparecen en ninguna, igual que el reencuentro de peces marcados informa sobre el tamaño de un lago. De ahí sale una estimación del total, incluidas las víctimas no registradas, con un modelo para la probabilidad de aparecer en cada combinación de listas. No es lo mismo que sumar los tamaños de las listas: sin enlazar los registros, esa suma cuenta varias veces a las personas más visibles y nada dice de las invisibles.

## 📖 Desarrollo

### Origen: por qué existen las bases de guerras

La aspiración de tabular todas las guerras es anterior a la computadora y tomó forma institucional en los años sesenta con el proyecto Correlates of War, iniciado por J. David Singer y Melvin Small. Su versión consolidada para 1816-2007 distingue guerras interestatales, extraestatales, intraestatales y entre actores no estatales, con un umbral central de mil muertes relacionadas con el combate (Sarkees y Wayman, 2010). La arquitectura refleja una pregunta de origen: la guerra entre Estados soberanos, con ejércitos identificables. Aplicada a guerras coloniales, a independencias o a conflictos con actores fluidos, obliga a decisiones de clasificación que no son neutrales.

El programa de Uppsala, en colaboración con el instituto PRIO de Oslo, construyó una base de conflictos armados desde 1946 con un umbral mucho más bajo, 25 muertes en batalla por año, lo que hace visibles conflictos pequeños y permite seguir inicios y términos con mayor detalle (Gleditsch et al., 2002). Más tarde, UCDP desarrolló una base georreferenciada de eventos individuales de violencia organizada, con fecha, lugar, actores y estimaciones baja, alta y preferida de muertes (Sundberg y Melander, 2013). Bethany Lacina y Nils Petter Gleditsch compilaron en paralelo series de muertes en batalla para el periodo posterior a la Segunda Guerra Mundial, con rangos y documentación por conflicto (Lacina y Gleditsch, 2005).

La consecuencia práctica es inmediata. Una afirmación como «el número de guerras civiles aumentó después de 1960» puede ser verdadera con un umbral y falsa con otro. Antes de comparar dos estudios hay que comparar dos libros de códigos.

### Cómo se produce un registro

Entre una muerte y una fila hay una cadena. Alguien debe saber de la muerte; alguien debe registrarla o contarla; el registro debe sobrevivir; un codificador debe encontrarlo, atribuirlo a un conflicto y a un actor y decidir que cumple la definición. Cada eslabón depende de variables que interesan al investigador: la presencia de prensa, la densidad urbana, la seguridad de los testigos, la identidad de la víctima, el interés del perpetrador en ocultar.

```mermaid
flowchart TD
    A[Muerte relacionada con la guerra] --> B{¿Alguien lo sabe?}
    B -->|No| X[Invisible para todas las fuentes]
    B -->|Sí| C{¿Se registra?}
    C -->|No| Y[Visible solo por encuesta o demografía]
    C -->|Sí| D["Lista 1: prensa"]
    C -->|Sí| E["Lista 2: organización de derechos"]
    C -->|Sí| F["Lista 3: registro estatal"]
    D --> G[Enlace de registros]
    E --> G
    F --> G
    G --> H[Conteo documentado]
    G --> I[Modelo de solapamiento]
    I --> J[Estimación del total con intervalo]
    Y --> K[Exceso de mortalidad]
```

El diagrama muestra por qué no existe «la» fuente. Los conteos documentados responden por lo que pasó el filtro. Los modelos de solapamiento infieren parte de lo que no pasó. Las encuestas y la demografía alcanzan otra parte. Y hay un resto que ninguna técnica recupera.

### Encuestas y demografía

Una alternativa a los registros es preguntar a una muestra de hogares por las muertes de sus miembros. Ziad Obermeyer, Christopher Murray y Emmanuela Gakidou usaron datos sobre muertes de hermanos en encuestas de salud para estimar muertes violentas de guerra en trece países y concluyeron que eran sustancialmente mayores que las estimaciones basadas en recuentos (Obermeyer et al., 2008). Michael Spagat y coautores respondieron con una crítica detallada de ese uso de las encuestas, de su potencia para conflictos concretos y de la inferencia sobre tendencias (Spagat et al., 2009).

La disputa es pedagógica porque ambas partes señalan problemas reales. Los recuentos pasivos subregistran. Las encuestas retrospectivas tienen error muestral grande cuando la violencia está concentrada en el espacio, pierden hogares que murieron enteros o emigraron, y dependen de la memoria y de la seguridad de quien responde. Ninguna domina a la otra en general.

### Sistemas múltiples y sus supuestos

La idea básica viene de la ecología. Si capturo y marco 200 peces, vuelvo otro día, capturo 150 y 30 de ellos están marcados, infiero que los 200 eran la quinta parte del lago y que hay unos 1.000 peces. Con listas de víctimas: si una comisión documentó 200 personas, una organización de familiares 150 y 30 figuran en ambas, el total estimado es del orden de 1.000.

Con dos listas, el estimador requiere cuatro supuestos fuertes: población cerrada (nadie entra ni sale del universo que se cuenta), enlace correcto de registros (el «Juan Pérez» de una lista es el mismo de la otra), igual probabilidad de captura para todas las víctimas en cada lista e **independencia entre listas** (aparecer en una no cambia la probabilidad de aparecer en la otra). Los dos últimos fallan de manera típica. Las víctimas urbanas y conocidas tienden a figurar en todas partes y las rurales en ninguna, lo que induce dependencia positiva: las listas se solapan más de lo que el azar explicaría, parece que cubren casi todo y la estimación queda **por debajo** del total verdadero. Con tres o más listas, los modelos log-lineales, que describen con ecuaciones qué combinaciones de listas son más frecuentes de lo esperado, permiten estimar algunas dependencias. Kristian Lum, Megan Price y David Banks presentan estas aplicaciones en derechos humanos junto con sus límites, incluida la sensibilidad a la elección del modelo (Lum et al., 2013).

### Una controversia que conviene conocer

El caso latinoamericano central es el Perú. Para la Comisión de la Verdad y Reconciliación, un equipo encabezado por Patrick Ball estimó mediante sistemas múltiples alrededor de 69.000 muertes y desapariciones entre 1980 y 2000, con un intervalo aproximado de 61.000 a 78.000, muy por encima de lo documentado con nombre, y atribuyó la mayor proporción a Sendero Luminoso (Ball et al., 2003). Parte del procedimiento fue indirecta, por la forma en que las fuentes identificaban perpetradores.

Años después, Silvio Rendón publicó un reanálisis que cuestionó ese método indirecto y obtuvo un total menor, [del orden de 48.000 muertes](https://en.wikipedia.org/wiki/Internal_conflict_in_Peru), y concluyó que la proporción atribuible al Estado peruano era considerablemente mayor que la de Sendero Luminoso (Rendón, 2019). Daniel Manrique-Vallier y Ball replicaron defendiendo la estimación original y argumentando que el reanálisis descansaba en supuestos insostenibles (Manrique-Vallier y Ball, 2019).

Lo que conviene aprender de esta disputa es a localizar el desacuerdo. Nadie en esa discusión sostiene que no hubiera decenas de miles de víctimas. Se disputa cómo estimar la parte no documentada cuando la información sobre perpetrador falta de forma no aleatoria. Esa precisión impide dos usos abusivos: presentar la cifra original como un conteo y presentar la controversia como prueba de que la violencia fue inventada o exagerada.

### Frontera: comparar en el tiempo

Las series largas de muertes en guerra agregan un problema. La cobertura de las fuentes mejora con el tiempo, las definiciones se diseñaron mirando ciertos siglos y el denominador, la población mundial o nacional, es a su vez una reconstrucción. Una tendencia descendente en muertes por habitante puede combinar pacificación, mejora de la medicina militar —que convierte muertos en heridos— y cambios en qué se llama guerra. El debate sobre la disminución de la violencia se audita en [C119](../B16-replicaciones-y-controversias/C119-ha-disminuido-la-violencia-pinker-cirillo-y-taleb-y-sus-criticos.md), y la forma de la distribución de tamaños, en [C103](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md). Ambos heredan todo lo visto aquí.

Una última frontera es el uso de modelos de lenguaje y de extracción automática para codificar eventos desde prensa. Aumentan la cobertura y pueden aumentar los sesgos de la prensa a escala industrial. La validación contra una muestra codificada por personas con conocimiento local, discutida en [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md), deja de ser opcional.

### Combatientes, civiles y la frontera entre ambos

Casi todas las bases y muchas teorías quieren además separar combatientes de civiles, y esa separación es en sí misma un problema de medición. Depende de una distinción jurídica, la del derecho internacional humanitario, aplicada a guerras en las que puede no haber uniformes, en las que el reclutamiento es forzado, en las que niñas y niños cargan armas y en las que la misma persona cultiva de día y combate de noche. Depende también de quién atribuye el estatus. Un ejército tiene incentivos para registrar como combatiente enemigo a quien mató; un grupo armado, para registrar como civil a quien perdió.

Hay tres prácticas que ayudan. La primera es conservar la categoría «estatus desconocido» en lugar de forzar una dicotomía, y reportar su tamaño. La segunda es registrar por separado atributos observables —edad, sexo, lugar, circunstancia de la muerte, si la persona estaba detenida— que permiten a otros aplicar reglas distintas. La tercera es tratar la proporción civil como un resultado con análisis de sensibilidad: calcularla asignando todos los desconocidos a una categoría y luego a la otra. Si la conclusión sobre el carácter de la violencia cambia entre esos extremos, el dato no la sostiene.

El caso conductor muestra por qué la frontera importa históricamente. En las guerras de independencia, milicianos llamados por semanas, esclavizados incorporados a cambio de una promesa de libertad, indígenas movilizados por sus autoridades, arrieros, vivanderas y mujeres que acompañaban a las tropas estuvieron expuestos a la violencia en posiciones que ninguna de las dos categorías modernas describe bien. Imponer la dicotomía hacia atrás produce cifras de apariencia comparable con las de un conflicto del siglo XXI y contenido distinto. En esos casos puede ser preferible reportar por modo de exposición —en formación, en guarnición, en marcha, en población ocupada— y dejar explícito que la proporción civil no es estimable.

## 🧮 Ejemplo trabajado

![Dos listas de 240 y 180 nombres comparten 72; el total estimado pasa de 600 a 852 y a 1.104 según cuánto dependan una de otra](../../assets/diagramas/clases/C102-ejemplo.svg)

En una provincia **ficticia** hubo una guerra civil breve. Disponemos de dos listas de personas muertas por violencia: la de una parroquia, con 240 nombres, y la de una comisión posterior, con 180. Tras el enlace de registros, 72 personas figuran en ambas.

**Paso 1. El conteo documentado.** El número de personas distintas con nombre es

$$
240+180-72=348.
$$

Esta es una cifra mínima, sujeta a que el enlace y la atribución sean correctos. No es una estimación del total.

**Paso 2. Estimador de Lincoln-Petersen.** Si las listas son independientes, la fracción de la lista de la comisión que aparece en la parroquial estima la cobertura de esta última: $72/180=40\,\%$. El total estimado es

$$
\hat N=\frac{n_1 n_2}{m}=\frac{240\times180}{72}=600.
$$

**Paso 3. Corrección de Chapman.** Para reducir el sesgo en muestras finitas se usa

$$
\hat N_C=\frac{(n_1+1)(n_2+1)}{m+1}-1=\frac{241\times181}{73}-1\approx596{,}5.
$$

**Paso 4. Incertidumbre muestral.** Una aproximación a la varianza del estimador de Chapman es

$$
\widehat{V}=\frac{(n_1+1)(n_2+1)(n_1-m)(n_2-m)}{(m+1)^2(m+2)}=\frac{241\cdot181\cdot168\cdot108}{73^2\cdot74}\approx2\,007.
$$

El error estándar es unos 45 y un intervalo aproximado de 95 % va de **509 a 684**. Ese intervalo solo contiene incertidumbre muestral, condicional a todos los supuestos.

**Paso 5. Incertidumbre por dependencia.** Supongamos ahora que la comisión tomó testimonios sobre todo en pueblos con parroquia activa, de modo que aparecer en una lista hace más probable aparecer en la otra. Parametrizamos con una razón de momios $\theta$ entre listas: la celda no observada se estima como $\theta\,(n_1-m)(n_2-m)/m$. Con $\theta=1$ (independencia), la celda oculta es $168\times108/72=252$ y el total $348+252=600$. Con $\theta=2$, la celda oculta es 504 y el total, **852**. Con $\theta=3$, 756 ocultos y un total de **1.104**. Una dependencia moderada duplica o casi duplica la estimación, muy por fuera del intervalo muestral. Con dos listas, $\theta$ no puede estimarse con los datos.

**Paso 6. Redactar.** «Se documentaron con nombre al menos 348 muertes violentas. Bajo independencia entre las dos fuentes, el total se estima en unas 600 (intervalo muestral aproximado de 510 a 685). Existen razones para esperar dependencia positiva, bajo la cual el total sería mayor: entre 850 y 1.100 para razones de momios de 2 a 3. Estas cifras no incluyen muertes por enfermedad o hambre asociadas a la guerra». Cuatro frases: mínimo, estimación condicional, sensibilidad y alcance.

## 💻 Práctica en código

El programa verifica por simulación la afirmación del paso 5. Crea poblaciones **sintéticas** de 1.000 víctimas en las que sabemos el total verdadero. Cada víctima es «visible» o «poco visible»; la visibilidad afecta a la probabilidad de aparecer en ambas listas. Aplicamos el estimador de Chapman y comparamos con la verdad. En todos los escenarios la probabilidad media de aparecer en cada lista es la misma.

```python
import random

def experimento(brecha, semilla, N=1000, R=800):
    rng = random.Random(semilla)
    ests, cubre = [], 0
    for _ in range(R):
        n1 = n2 = m = 0
        for i in range(N):
            signo = 1 if i % 2 else -1
            p1 = 0.30 + signo * brecha
            p2 = 0.25 + signo * brecha
            a = rng.random() < p1
            b = rng.random() < p2
            n1 += a
            n2 += b
            m += a and b
        est = (n1 + 1) * (n2 + 1) / (m + 1) - 1
        var = (n1 + 1) * (n2 + 1) * (n1 - m) * (n2 - m) / ((m + 1) ** 2 * (m + 2))
        ests.append(est)
        cubre += abs(est - N) <= 1.96 * var ** 0.5
    return sum(ests) / R, 100 * cubre / R

print("brecha de visibilidad   estimacion media   cobertura del IC 95 %")
for brecha in [0.00, 0.05, 0.10, 0.15, 0.20]:
    media, cob = experimento(brecha, semilla=102)
    print(f"        {brecha:4.2f}               {media:7.0f}            {cob:6.1f} %")
```

Con brecha cero, todas las víctimas tienen la misma probabilidad de ser registradas: el estimador acierta en promedio y su intervalo contiene el valor verdadero cerca del 95 % de las veces. A medida que crece la diferencia entre víctimas visibles y poco visibles, la estimación media cae, porque las dos listas encuentran repetidamente a las mismas personas y el solapamiento alto se interpreta como alta cobertura. Lo más instructivo es la tercera columna: la cobertura del intervalo se desploma. **El intervalo se mantiene estrecho mientras deja de contener la verdad**, porque mide ruido muestral y el problema es de supuesto.

Prueba dos variaciones. Haz que la brecha tenga signos opuestos en las dos listas —una que ve mejor a víctimas urbanas y otra especializada en zonas rurales— y observa que el sesgo cambia de dirección. Y aumenta `N` a 20.000 con brecha 0,10: la estimación no mejora y la cobertura empeora, lo que muestra que más datos no corrigen un supuesto falso.

## ⚖️ Qué sostiene la evidencia y qué no

Hay una conclusión sólida y casi mecánica: las cifras de muertes de un mismo conflicto pueden diferir en órdenes de magnitud según se cuenten muertes en batalla, muertes violentas o exceso de mortalidad. Además, los recuentos que se arman con registros pasivos, es decir, con lo que alguien anotó sin que nadie lo buscara, suelen dejar fuera una parte considerable de las muertes violentas. Sobre ambos puntos hay acuerdo amplio.

También es firme algo que el lector puede comprobar por sí mismo con la práctica en código: la captura y recaptura con dos listas es sensible a que las fuentes dependan una de otra y a que unas víctimas sean más fáciles de registrar que otras, y esos sesgos no aparecen en los intervalos convencionales. No es una opinión, es un resultado matemático.

Con más cautela puede confiarse en las estimaciones por sistemas múltiples hechas con varias listas, enlace cuidadoso y análisis de sensibilidad. Muchas veces son la mejor información disponible sobre el orden de magnitud, aunque siguen dependiendo de decisiones de modelización que otro equipo podría tomar de otra manera.

Donde sí hay discusión abierta es en tres puntos: cuánto sesgo tienen, en cada contexto, los recuentos frente a las encuestas; cómo estimar los totales por perpetrador cuando la información sobre quién mató falta de forma no aleatoria; y hasta dónde son comparables las series de muertes a lo largo de siglos.

Hay inferencias que la evidencia no autoriza. Que un conflicto no figure en una base no significa que hubiera paz. Una cifra documentada no es el total, y un intervalo estrecho no equivale a conocimiento preciso. Tampoco se sigue de que una estimación sea controvertida que las atrocidades no ocurrieron: esa inferencia es un recurso habitual del negacionismo y un análisis responsable la anticipa en su propia redacción. Y no todo puede estimarse: para muchos conflictos anteriores al siglo XX, la respuesta honesta a ciertas preguntas es un rango muy amplio o ninguna cifra.

## 🌎 Desde Chile y América Latina

América Latina ha sido uno de los lugares donde se inventó la práctica de contar víctimas contra la voluntad de Estados que las ocultaban. En Chile, el trabajo de la Vicaría de la Solidaridad construyó durante la propia dictadura un archivo de casos que fue base de la investigación posterior. La Comisión Nacional de Verdad y Reconciliación, su organismo continuador y la comisión calificadora reabierta más tarde reconocieron en conjunto algo más de 3.200 víctimas fatales entre 1973 y 1990: personas ejecutadas, desaparecidas o muertas por violencia política (el [informe Rettig](https://en.wikipedia.org/wiki/Rettig_Report), por ejemplo, separa 2.115 víctimas de violaciones de derechos humanos y 164 de violencia política); las comisiones sobre prisión política y tortura calificaron a alrededor de 38.000 personas como víctimas de esas prácticas. Son cifras de personas **calificadas** según mandatos, plazos y criterios definidos, y así deben citarse.

La distinción importa en el debate público. Una cifra de calificación es un piso con propiedades jurídicas. No es una estimación estadística del universo y tampoco puede «corregirse hacia abajo» porque sus criterios sean discutibles en un caso particular. En Argentina, la tensión entre la cifra documentada por la CONADEP y sucesivos registros, por un lado, y la cifra de 30.000 sostenida por organismos de derechos humanos, por otro, muestra qué ocurre cuando un número documental, una estimación y un símbolo político comparten la misma oración.

Volviendo a las independencias, la guerra en Chile ofrece un ejercicio accesible: entre las campañas de 1813-1814, el cruce de los Andes, Chacabuco y Maipú y la prolongada guerra en el sur conocida también como Guerra a Muerte, cambian por completo las fuentes disponibles. Las batallas tienen partes; la guerra irregular, con montoneras, poblaciones desplazadas y participación mapuche en ambos bandos, tiene mucho menos. Una serie construida con partes haría parecer que la guerra terminó en 1818, cuando para buena parte del sur continuó durante años.

## 🛠️ Taller y ejercicios

**Taller: anatomía de una cifra.** Elige un conflicto latinoamericano de los siglos XIX o XX y localiza tres cifras de muertes publicadas por fuentes distintas. Para cada una anota qué cuenta, en qué territorio y fechas, con qué método, con qué fuentes y con qué rango. Después dibuja qué parte del universo ve cada cifra, decide si se contradicen o solo son distintas y redacta un párrafo de unas 120 palabras apto para un manual universitario. Déjalo reposar y léelo dos veces: una como estadístico que busca un supuesto oculto y otra como familiar de una víctima que busca una frase hiriente o negadora. Corrige lo que cada lectura encuentre. Si lo haces con otras personas, intercambien los párrafos y que cada una haga esas dos lecturas del texto ajeno.

**Ejercicio 1 (básico).** Clasifica cada muerte como muerte en batalla, muerte violenta fuera de batalla o muerte indirecta: (a) un soldado abatido durante el asalto a un fuerte; (b) veinte campesinos fusilados por sospecha de colaborar; (c) una anciana que muere de cólera durante un sitio.

<details>
<summary>Solución</summary>

(a) Muerte en batalla. (b) Muerte violenta fuera de batalla, violencia unilateral contra civiles. (c) Muerte indirecta, que podría entrar en una estimación de exceso de mortalidad si se argumenta que el sitio la hizo probable. Una comparación entre conflictos que sume (a) en uno y (a)+(b)+(c) en otro no es válida.

</details>

**Ejercicio 2 (básico-intermedio).** Dos listas tienen 120 y 100 nombres, con 40 coincidencias. Calcula el conteo documentado y el estimador de Lincoln-Petersen.

<details>
<summary>Solución</summary>

El conteo documentado es $120+100-40=180$. El estimador es $120\times100/40=300$. Bajo independencia, se estima que unas 120 personas no figuran en ninguna de las dos listas.

</details>

**Ejercicio 3 (intermedio).** En el ejercicio anterior, se descubre que 15 de las 40 coincidencias eran homónimos mal enlazados. Recalcula ambas cifras y comenta la dirección del cambio.

<details>
<summary>Solución</summary>

Las coincidencias verdaderas son 25. El conteo documentado sube a $120+100-25=195$ y el estimador, a $120\times100/25=480$. Los falsos enlaces reducen la estimación porque simulan una cobertura mayor. Los enlaces omitidos tendrían el efecto contrario. Por eso la tasa de error de enlace debe reportarse y entrar en el análisis de sensibilidad.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una provincia tenía 200.000 habitantes antes de una guerra de cinco años y 170.000 después. La tasa bruta de mortalidad de referencia es 30 por mil y se estima que emigraron 18.000 personas y que la caída de nacimientos fue de 5.000. ¿Qué puede decirse del exceso de muertes por balance demográfico, suponiendo que sin guerra la población se habría mantenido en 200.000?

<details>
<summary>Solución</summary>

La pérdida observada es de 30.000. Si la emigración explica 18.000 y los nacimientos no ocurridos 5.000, quedan 7.000 atribuibles, por residuo, a muertes en exceso. Como referencia, sin guerra habrían muerto aproximadamente $0{,}030\times200\,000\times5=30\,000$ personas, de modo que el exceso sería del orden de 23 %. El residuo absorbe todos los errores: si la emigración fuera 24.000, el exceso estimado caería a 1.000, y si fuera 12.000, subiría a 13.000. Debe reportarse como rango.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, con dos listas y heterogeneidad en la probabilidad de captura positivamente correlacionada entre listas, el estimador $n_1n_2/m$ tiende a subestimar $N$.

<details>
<summary>Solución</summary>

Sean $p_{1i}$ y $p_{2i}$ las probabilidades de que la víctima $i$ figure en cada lista, independientes dado $i$. En esperanza, $n_1\approx N\bar p_1$, $n_2\approx N\bar p_2$ y $m\approx N\,\overline{p_1p_2}$. Por definición de covarianza, $\overline{p_1p_2}=\bar p_1\bar p_2+\operatorname{Cov}(p_1,p_2)$. Entonces

$$
\frac{n_1n_2}{m}\approx N\,\frac{\bar p_1\bar p_2}{\bar p_1\bar p_2+\operatorname{Cov}(p_1,p_2)},
$$

que es menor que $N$ si la covarianza es positiva y mayor si es negativa. Con brecha $b$ en la práctica, la covarianza es $b^2$; para $b=0{,}10$ la razón es $0{,}075/0{,}085\approx0{,}88$.

</details>

## ⚠️ Errores frecuentes

**Comparar cifras con definiciones distintas.** Es el riesgo principal del bloque. Si un manual dice 20.000 y otro 200.000, lo primero que corresponde preguntar es qué cuenta cada uno. Antes de poner dos números en la misma frase, pon sus definiciones.

**Leer el umbral como ausencia.** Un conflicto de 900 muertes no existe para una base con umbral de mil y sí existió para quienes lo vivieron.

**Presentar estimaciones como conteos.** «Murieron 69.000 personas» y «se estiman unas 69.000 muertes, con un intervalo aproximado de 61.000 a 78.000 bajo tal método» son afirmaciones diferentes: la primera finge una certeza que nadie tiene.

**Confiar en el intervalo.** Los intervalos convencionales miden solo el ruido del muestreo. No incluyen la dependencia entre fuentes, los errores de enlace ni los errores de atribución, que suelen pesar más.

**Restar censos.** La pérdida de población no es un número de muertos, porque también cuenta a quienes emigraron y a quienes nunca nacieron.

**Escribir como si nadie lo hubiera vivido.** Expresiones como «evento de alta letalidad» pueden ser correctas en una tabla y no deberían ser la única forma en que el texto nombre una masacre. Detrás de cada fila hubo una persona y, probablemente, alguien que hoy la recuerda.

## ✅ Autoevaluación y rúbrica

Imagina que alguien te pregunta en la sobremesa cuántos murieron en una guerra y no tienes la clase a mano. Escribe qué le contestarías, pasando por estas preguntas:

1. ¿Qué cuatro preguntas distintas esconde «cuántos murieron»?
2. ¿Por qué Correlates of War y UCDP pueden discrepar sobre si un país estuvo en guerra en un año dado?
3. ¿Qué dirección de sesgo produce la dependencia positiva entre listas y por qué?
4. ¿Qué se disputa exactamente en la controversia entre Rendón y Manrique-Vallier y Ball?
5. ¿Por qué aumentar el tamaño muestral no corrige el problema de la práctica en código?
6. ¿Cómo citarías la cifra de víctimas calificadas por las comisiones chilenas?

El párrafo del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Definición | 25 % | Cifra sin objeto | Qué, dónde y cuándo | Señala lo excluido |
| Método y fuente | 25 % | Ausentes | Identificados | Explica la cadena de registro |
| Incertidumbre | 20 % | Punto | Rango | Distingue error muestral y de supuesto |
| Comparación | 15 % | Mezcla definiciones | Separa cifras | Explica por qué difieren |
| Cuidado del lenguaje | 15 % | Hiriente o negador | Sobrio | Preciso sobre hechos y responsables documentados |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Muertes en batalla, muertes violentas y exceso de mortalidad responden preguntas distintas.
> - Dos cifras solo se comparan después de comparar sus definiciones.
> - Un conflicto bajo el umbral de una base de datos existió igual para quienes lo vivieron.
> - Una estimación no es un conteo, y sus intervalos no capturan todos los errores posibles.
> - Restar la población de dos censos no da un número de muertos.
>
> **Si te quedas con una sola idea:** nunca des una cifra de muertos sin decir qué se contó y cómo.
>
> 💡 **Tip:** Es una clase dura por su tema. Puedes leerla por partes y a tu ritmo.
>
> 💡 **Tip:** Haz una tabla de tres columnas con las definiciones; la vas a consultar durante todo el bloque.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Ball, P., Asher, J., Sulmont, D., et al. (2003). *How Many Peruvians Have Died? An Estimate of the Total Number of Victims Killed or Disappeared in the Armed Internal Conflict Between 1980 and 2000*. American Association for the Advancement of Science. — Informe de estimación para la comisión peruana. Leer la sección de fuentes antes que la de resultados.
- Gleditsch, N. P., Wallensteen, P., Eriksson, M., et al. (2002). *Armed Conflict 1946-2001: A New Dataset*. Journal of Peace Research. — Presentación de la base UCDP/PRIO. Leer las definiciones y el umbral.
- Lacina, B., Gleditsch, N. P. (2005). *Monitoring Trends in Global Combat: A New Dataset of Battle Deaths*. European Journal of Population. — Series de muertes en batalla. Leer la distinción con muertes de guerra en sentido amplio.
- Lum, K., Price, M. E., Banks, D. (2013). *Applications of Multiple Systems Estimation in Human Rights Research*. The American Statistician. — Introducción técnica y crítica a sistemas múltiples. Leer la discusión de supuestos.
- Manrique-Vallier, D., Ball, P. (2019). *Reality and risk: A refutation of S. Rendón's analysis of the Peruvian Truth and Reconciliation Commission's conflict mortality study*. Research & Politics. — Réplica en la controversia peruana. Leer en paralelo con Rendón.
- Obermeyer, Z., Murray, C. J. L., Gakidou, E. (2008). *Fifty years of violent war deaths from Vietnam to Bosnia: analysis of data from the world health survey programme*. BMJ. — Estimación con encuestas de hermanos. Leer los supuestos muestrales.
- Rendón, S. (2019). *Capturing correctly: A reanalysis of the indirect capture–recapture methods in the Peruvian Truth and Reconciliation Commission*. Research & Politics. — Reanálisis crítico. Leer preguntando qué supuesto cambia.
- Sarkees, M. R., Wayman, F. W. (2010). *Resort to War: A Data Guide to Inter-State, Extra-State, Intra-State, and Non-State Wars, 1816–2007*. CQ Press. — Guía de Correlates of War. Leer el capítulo de definiciones.
- Spagat, M., Mack, A., Cooper, T., et al. (2009). *Estimating War Deaths: An Arena of Contestation*. Journal of Conflict Resolution. — Crítica al uso de encuestas para revisar cifras de guerra. Leer junto con Obermeyer.
- Sundberg, R., Melander, E. (2013). *Introducing the UCDP Georeferenced Event Dataset*. Journal of Peace Research. — Base de eventos. Leer cómo se codifican estimaciones baja, alta y preferida.
- Thibaud, C. (2003). *Repúblicas en armas: los ejércitos bolivarianos en la guerra de Independencia en Colombia y Venezuela*. Planeta. — Historia de los ejércitos del caso conductor. Leer preguntando qué fuentes de bajas existen.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C101 · Normas, confianza y colapso de la cooperación](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C103 · La distribución de tamaños de las guerras →](../B14-guerra-revolucion-y-colapso/C103-la-distribucion-de-tamanos-de-las-guerras.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
