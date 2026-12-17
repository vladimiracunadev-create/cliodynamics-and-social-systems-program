<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C095 · Herencia cultural y modelos de transmisión](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C097 · Asabiya y la teoría de la frontera metaétnica →](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
<!-- /nav -->

# C096 · La ecuación de Price y la selección multinivel

> **Bloque:** [B13 · Evolución cultural y selección multinivel](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la descomposición de Price es una identidad matemática establecida; su interpretación causal y su aplicación a la selección cultural de grupos en la historia están en disputa.

![Balanza con la selección dentro de los grupos en un plato y la selección entre grupos en el otro](../../assets/diagramas/clases/C096.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una aparente contradicción: dentro de cada grupo, al que coopera le va peor que al que se aprovecha, pero a los grupos con más cooperadores les va mejor. ¿Sube o baja la cooperación en total? La ecuación de Price es una cuenta que separa esas dos fuerzas, y la clase enseña a hacerla y a no pedirle de más.
>
> **Piénsalo así.** En un taller de costura que reparte las ganancias por igual, la que se queda hasta tarde se cansa más y gana lo mismo que las demás. Pero si los talleres con gente así consiguen más pedidos y crecen, al final puede haber más costureras de ese tipo trabajando.
>
> **Al terminar vas a poder** calcular a mano qué parte de un cambio viene de la competencia entre grupos y qué parte de lo que pasa dentro de ellos, y decir qué no prueba esa cuenta.
<!-- /intro -->

## 🏛️ Caso de apertura

Imagina un sistema de riego. Hay muchos canales secundarios y cada uno es mantenido por los regantes que dependen de él. En cada temporada, algunos acuden a la limpieza de la acequia y otros no. Quien no acude ahorra jornales y recibe casi la misma agua que sus vecinos, de modo que dentro de cada canal le va mejor. Pero los canales donde acude mucha gente conducen más agua, dan mejores cosechas, sostienen a más familias y, con el tiempo, abren ramales nuevos cuyos regantes heredan las costumbres del canal de origen.

Supón ahora que un investigador mide la proporción de regantes cumplidores en el valle a lo largo de dos generaciones y encuentra que subió. A continuación mide canal por canal y encuentra que **bajó en todos y cada uno de los canales originales**. Su asistente le sugiere que hay un error en la base de datos. No lo hay. Los canales con muchos cumplidores crecieron tanto que pesan mucho más en el promedio final, y ese cambio de pesos más que compensa la erosión interna.

El ejemplo es ficticio, pero su estructura es la del problema central del bloque. ¿Por qué cooperan sociedades de millones de personas, si en cada interacción local existe un incentivo para aprovecharse? Una familia de respuestas dice que las disposiciones y normas cooperativas pueden perder dentro de cada comunidad y ganar en la competencia entre comunidades: por supervivencia en la guerra, por crecimiento demográfico, por atracción de migrantes o por imitación de sus instituciones. Turchin construye sobre esa idea una lectura de la historia de los Estados grandes (Turchin, 2016), y Bowles y Gintis una teoría general de la cooperación humana (Bowles y Gintis, 2011).

Esas respuestas pueden ser verdaderas o falsas, pero no se pueden ni siquiera discutir bien sin la herramienta que separa los dos efectos. El caso de los canales es la forma más pequeña del problema. Volveremos a él con números en el ejemplo trabajado, y al final de la clase deberías poder decir qué habría que encontrar en un archivo de aguas para pasar del cuento a una afirmación.

## 🎯 Propósito

Lo que acabas de leer parece un truco: ¿cómo va a bajar algo en todas las partes y subir en el total? Antes de sospechar de la base de datos, conviene formular bien la tensión. Dentro de un canal, a quien limpia le va peor que al vecino que no limpia. Entre canales, a los que tienen más gente limpiando les va mejor. Las dos frases son ciertas a la vez, de modo que la pregunta es **cuál de las dos pesa más**. La ecuación de Price (Price, 1970) es la manera de hacer esa cuenta, y la vamos a construir desde cero, calcularla a mano y después programarla.

Aprenderla te da sobre todo un juego de preguntas. Cuando alguien escriba que una institución, una norma o un tipo de ejército se expandió «por selección de grupos», vas a poder responderle: ¿cuáles son los grupos?, ¿qué se hereda?, ¿qué cuenta como tener descendencia?, ¿cuánto difieren los grupos entre sí y cuánto difieren por dentro? Y vas a poder notar cuándo, después de contestar todo eso, lo que queda es una contabilidad correcta que todavía no explica nada.

Vale la pena detenerse aquí porque tres clases que vienen se apoyan en el mismo término entre grupos: la asabiya ([C097](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md)), parte de los argumentos sobre religión ([C098](../B13-evolucion-cultural-y-seleccion-multinivel/C098-religion-rituales-y-dioses-moralizantes.md)) y la idea de que la guerra seleccionó Estados grandes ([C099](../B13-evolucion-cultural-y-seleccion-multinivel/C099-tecnologia-militar-y-difusion-de-innovaciones.md)). Si ahora entiendes la acequia, después podrás discutir imperios.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Derivar** la ecuación de Price a partir de la definición de media ponderada, sin recurrir a supuestos biológicos.
2. **Calcular** los componentes entre grupos y dentro de grupos en una población pequeña, a mano y con código.
3. **Reproducir** un caso en que la cooperación baja en todos los grupos y sube en el total, y explicar por qué no hay contradicción.
4. **Formular** la condición de varianza y selección bajo la cual prevalece el término entre grupos.
5. **Distinguir** la equivalencia contable entre selección de parentesco y selección multinivel de la pregunta causal acerca de qué proceso operó.
6. **Traducir** una afirmación histórica sobre competencia entre Estados a una lista de variables medibles.
7. **Objetar** con precisión un uso de la ecuación de Price que confunda identidad con evidencia.

**Prerrequisitos:** correlación y covarianza ([C020](../B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)), regresión lineal ([C021](../B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)), teoría de juegos y cooperación ([C057](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md)) y herencia cultural ([C095](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md)).

## 🧩 Conceptos clave

**Aptitud.** Es la cuenta de cuántas copias de sí misma deja una unidad en la población siguiente. Lo importante es elegir bien qué se cuenta: en una familia son los hijos, en un canal de riego los ramales nuevos, en una constitución las provincias o países que adoptan su código. Se reconoce porque, antes de calcular, uno debe poder decir qué es un «descendiente» en el caso concreto. Se confunde con éxito a secas: medir la aptitud de un Estado por su PIB es un error de categoría si la pregunta es cuántas sociedades posteriores heredan sus instituciones, porque un Estado rico puede no dejar ninguna.

**Covarianza entre rasgo y aptitud.** Mide si las unidades que tienen más de un rasgo tienden también a dejar más descendientes. Si cada vez que miras un canal los que más limpian son los que más crecen, la covarianza es positiva; si es al revés, negativa; si no hay relación, cercana a cero. Se calcula multiplicando, para cada unidad, cuánto se aleja del promedio en el rasgo por cuánto se aleja en la aptitud, y promediando esos productos con el peso de cada unidad. La trampa clásica es mirar solo a los exitosos: que el Estado más grande del panel tuviera burocracia no establece una covarianza positiva, porque también hay que contar a los burocratizados que desaparecieron.

**Término de transmisión.** Es la parte del cambio que no viene de quién se reproduce más, sino de que los descendientes no salen idénticos a quienes los originaron. Un ramal nuevo de la acequia puede heredar la costumbre de limpiar, o perderla en el camino. Se mide comparando, con el peso de cada progenitor, el valor del rasgo en sus descendientes con el que tenía él. Si todos los ramales reproducen exactamente la tasa de cumplimiento de su canal de origen, este término vale cero aunque la media de la población haya cambiado; ese cambio vino entonces de otra parte.

**Componente entre grupos.** Es la porción del efecto de selección que se debe a que los grupos difieren entre sí: los grupos con más cooperadores dejan más descendientes que los que tienen menos. Para obtenerlo se resume cada grupo en un solo punto (su rasgo medio y su aptitud media) y se calcula la covarianza entre esos puntos, ponderando por tamaño. Si todos los grupos tienen la misma proporción de cooperadores, este componente es cero aunque unos grupos crezcan más que otros por tener mejor suelo: la diferencia de crecimiento existe, pero no está ligada al rasgo.

**Componente dentro de grupos.** Es la porción del efecto de selección que ocurre entre vecinos del mismo grupo: quién de nuestro canal sale mejor parado, el que limpia o el que no. Se obtiene calculando la covarianza rasgo-aptitud dentro de cada grupo por separado y promediando con el peso de cada uno. Para la cooperación suele ser negativo, porque cooperar cuesta, pero eso es un supuesto sobre los pagos y no una ley: una multa efectiva a quien no limpia puede volverlo positivo.

**Equivalencia contable.** Es la situación en que dos maneras de describir el mismo proceso, con vocabularios distintos, dan siempre el mismo resultado numérico. Por ejemplo, el lenguaje de la aptitud inclusiva (que cuenta el beneficio a parientes) y el lenguaje multinivel (que cuenta grupos) pueden predecir exactamente el mismo cambio de la media. Si ambos coinciden, se está ante una elección de conveniencia. Si ante una misma intervención predicen cambios distintos, ya no son equivalentes: son teorías rivales y hay algo que averiguar.

## 📖 Desarrollo

### Origen intelectual: una identidad encontrada por un forastero

George R. Price llegó a la biología evolutiva desde fuera, con formación en química y una carrera errática, y llegó en parte perturbado por la teoría de William D. Hamilton sobre la evolución del altruismo entre parientes (Hamilton, 1964). Publicó su resultado general en una nota breve en *Nature* en 1970 (Price, 1970) y una extensión, que incluye la aplicación a niveles anidados, en 1972 (Price, 1972).

El contexto era hostil a la selección de grupos. George C. Williams había publicado en 1966 una crítica demoledora de las explicaciones que apelaban al «bien de la especie» o del grupo sin mostrar cómo un rasgo costoso para el individuo podía sobrevivir a la competencia interna (Williams, 1966). Durante años, invocar la selección de grupos fue en biología una señal de descuido. La recuperación posterior del concepto, en una versión disciplinada, se apoyó precisamente en la partición de Price; Sober y Wilson ofrecen la defensa más conocida (Sober y Wilson, 1998) y Okasha el análisis filosófico más cuidadoso de qué significa que la selección actúe en un nivel (Okasha, 2006).

Para quien viene de la historia, lo relevante es que la ecuación **no contiene biología**. Vale para cualquier población de unidades con un valor de algún rasgo y alguna relación de descendencia: genes, empresas, parroquias, constituciones. Esa generalidad es su virtud y, como veremos, la fuente de su límite.

### Mecanismo: la derivación en seis líneas

Pensemos en una población de $n$ unidades (personas, canales, Estados), numeradas $i=1,\dots,n$. De cada una conocemos tres cosas: qué fracción de la población inicial representa, $q_i$; cuánto vale su rasgo, $z_i$ (por ejemplo 1 si coopera y 0 si no); y su aptitud, $w_i$, el número de descendientes que deja. La media inicial es $\bar z=\sum_i q_i z_i$ y la aptitud media es $\bar w=\sum_i q_i w_i$. En la población siguiente, los descendientes de $i$ tienen frecuencia $q_i w_i/\bar w$ y valor medio $z_i' = z_i+\Delta z_i$. La nueva media es

$$
\bar z' = \sum_i \frac{q_i w_i}{\bar w}\,(z_i+\Delta z_i).
$$

Restando $\bar z$ y multiplicando por $\bar w$:

$$
\bar w\,\Delta\bar z = \sum_i q_i w_i z_i - \bar w\bar z + \sum_i q_i w_i \Delta z_i .
$$

Los dos primeros sumandos son, juntos, la definición de covarianza entre aptitud y rasgo, y el tercero es un promedio ponderado (lo que en estadística se llama esperanza). Por tanto,

$$
\bar w\,\Delta\bar z = \operatorname{Cov}(w,z) + \operatorname{E}(w\,\Delta z).
$$

Eso es todo. El primer término suele llamarse **selección** y el segundo **transmisión**. No se ha supuesto nada sobre genes, sexo, mutación ni racionalidad; solo que las cantidades están definidas y que sabemos quién desciende de quién. Steven Frank desarrolla sistemáticamente el uso de esta identidad como andamiaje para la teoría evolutiva social (Frank, 1998).

### La partición en niveles

Ahora agrupemos a los individuos en grupos $g$, con peso $q_g$ proporcional a su tamaño, rasgo medio $Z_g$ y aptitud media $W_g$. La covarianza total se puede partir en dos piezas, una que mira las diferencias entre los promedios de los grupos y otra que mira las diferencias dentro de cada grupo (es la llamada ley de la covarianza total):

$$
\operatorname{Cov}(w,z) = \underbrace{\operatorname{Cov}_g(W_g,Z_g)}_{\text{entre grupos}} + \underbrace{\operatorname{E}_g\!\left[\operatorname{Cov}_{i\in g}(w,z)\right]}_{\text{dentro de grupos}} .
$$

Si $z$ vale 1 para cooperadores y 0 para aprovechados, y cooperar es individualmente costoso, el segundo término es negativo. Si los grupos con más cooperadores producen más, el primero es positivo. La cooperación se expande cuando el primero supera en valor absoluto al segundo.

Cada covarianza se puede escribir como una pendiente de regresión (cuánto sube la aptitud por cada punto del rasgo) multiplicada por una varianza (cuán dispares son las unidades en ese rasgo). Así se obtiene la forma más útil para pensar históricamente:

$$
\beta_{\text{entre}}\operatorname{Var}_{\text{entre}}(z) + \beta_{\text{dentro}}\operatorname{Var}_{\text{dentro}}(z) > 0 .
$$

Hay cuatro palancas. La cooperación se favorece si aumenta el rendimiento grupal de cooperar ($\beta_{\text{entre}}$), si se reduce la penalización interna ($\beta_{\text{dentro}}$ menos negativa), si aumenta la varianza entre grupos o si disminuye la varianza dentro de ellos. Cada palanca tiene correlatos institucionales: la guerra intensa toca la primera; el castigo, la reputación y el reparto igualitario tocan la segunda; el conformismo y las fronteras culturales nítidas tocan la tercera y la cuarta. Bowles (2006) argumenta, para poblaciones humanas ancestrales, que la nivelación reproductiva dentro de los grupos combinada con competencia entre ellos puede abrir un espacio para el altruismo.

```mermaid
flowchart TD
    A["Cambio en la frecuencia de cooperadores"] --> B["Selección"]
    A --> C["Transmisión"]
    B --> D["Componente entre grupos"]
    B --> E["Componente dentro de grupos"]
    D --> D1["Rendimiento grupal de cooperar"]
    D --> D2["Varianza entre grupos"]
    E --> E1["Penalización interna por cooperar"]
    E --> E2["Varianza dentro de grupos"]
    C --> C1["Asimilación de migrantes"]
    C --> C2["Erosión o reforzamiento de normas"]
    D2 -."conformismo y fronteras".-> D
    E1 -."castigo y reputación".-> E
```

### Medición: por qué la cultura cambia la aritmética

La objeción clásica a la selección genética de grupos es cuantitativa: la migración mezcla a los grupos y deja muy poca varianza genética entre ellos, de modo que la tercera palanca es débil. Un índice estándar para esto es la fracción de la varianza total que ocurre entre grupos, el $F_{ST}$ de la genética de poblaciones.

El argumento de la selección **cultural** de grupos es que esa restricción se relaja. Los migrantes pueden adoptar en años las normas del lugar de llegada, el conformismo estudiado en [C095](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) sostiene diferencias entre comunidades vecinas y la sanción homogeneiza el interior. Bell, Richerson y McElreath compararon medidas de diferenciación cultural, construidas con respuestas a encuestas de valores, con medidas de diferenciación genética entre poblaciones vecinas y encontraron que la primera era aproximadamente un orden de magnitud mayor, de donde concluyen que la cultura ofrece mucho más margen para este proceso (Bell, Richerson y McElreath, 2009).

Para un trabajo cliodinámico, la lista de mediciones necesarias es exigente y conviene verla entera:

- **Unidades.** Qué es un grupo y dónde están sus bordes en cada fecha. Una polidad que se fragmenta en tres obliga a decidir si hubo muerte o reproducción.
- **Rasgo.** Qué variable se hereda, con qué codificación y con qué error.
- **Descendencia.** Qué grupos posteriores derivan de cuáles. Sin genealogía institucional no hay $w_g$.
- **Censo de perdedores.** Las unidades que desaparecieron deben estar en la base. Un panel construido con los Estados que dejaron archivo tiene selección en la variable dependiente.
- **Nivel interno.** Alguna medida de cómo les fue a portadores y no portadores dentro de los grupos. Es la pieza que casi siempre falta.

Cuando falta la última, lo que se puede estimar es una asociación entre rasgos grupales y éxito grupal. Eso puede ser valioso, pero no es una descomposición multinivel y no debe llamarse así.

### Variantes y controversia: ¿selección de grupos o de parientes?

Existe una disputa larga y a veces áspera sobre si la selección multinivel añade algo a la teoría de la aptitud inclusiva de Hamilton. West, Griffin y Gardner defienden que los modelos de selección de grupos en su forma moderna son reformulaciones de la selección de parentesco y que la multiplicación de vocabulario ha generado confusión (West, Griffin y Gardner, 2007). Desde el flanco opuesto, otros autores han cuestionado la utilidad empírica de la aptitud inclusiva misma, sobre todo cuando costos y beneficios no son aditivos.

Conviene presentar cada posición en su versión fuerte. El defensor de la aptitud inclusiva dice: la condición para que se expanda un rasgo altruista es que sus beneficios recaigan suficientemente sobre otros portadores; agrupar es solo una de las maneras de producir esa asociación, y describirla por niveles oculta qué es lo que hace el trabajo. El defensor multinivel responde: en sociedades humanas, lo que produce la asociación son instituciones con propiedades grupales, y una descripción que las deja fuera de foco es peor para generar hipótesis históricas, aunque la contabilidad cierre igual.

Para el cliodinamista, la disputa se puede pasar por un tamiz sencillo. Si dos descripciones predicen lo mismo ante toda intervención concebible, elegir entre ellas es cuestión de conveniencia. Si predicen cosas distintas ante una intervención (cerrar la frontera, abolir la sanción interna, repartir el botín de otro modo), entonces hay una pregunta empírica, y esa es la que merece tiempo de archivo.

### Frontera: identidad no es explicación

La ecuación de Price es verdadera para cualquier conjunto de números que cumpla sus definiciones. De ahí se sigue que **no puede ser confirmada ni refutada por datos históricos**. Encontrar que el término entre grupos es positivo y grande no muestra que la pertenencia al grupo haya causado nada.

El contraejemplo canónico, discutido por Okasha (2006), es el de un efecto espurio de agrupación, una asociación que parece causada por el grupo y no lo es. Supón que la aptitud de cada individuo depende únicamente de su propio rasgo y que no hay ningún efecto de sus compañeros. Si los individuos con rasgo alto resultan estar concentrados en ciertos grupos, esos grupos tendrán mayor aptitud media y el término entre grupos será positivo. La contabilidad registra selección entre grupos donde causalmente solo hubo selección individual. El caso inverso también existe: un efecto puramente grupal puede aparecer repartido entre términos según cómo se definan las unidades.

La salida consiste en tratar la partición como el comienzo de un problema causal. Eso significa escribir un diagrama causal, preguntar si el rasgo medio del grupo afecta la aptitud individual **manteniendo fijo** el rasgo del individuo (lo que se llama análisis contextual) y buscar variación que no haya sido producida por el propio resultado, con las herramientas de [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md). En historia, donde los grupos se forman por conquista, migración selectiva y secesión, la composición casi nunca es exógena. Esa es la razón principal por la que la selección cultural de grupos sigue siendo, como explicación de episodios concretos, una hipótesis difícil de establecer.

## 🧮 Ejemplo trabajado

![La proporción de cumplidores baja en los dos canales y sube en el valle porque el canal cumplidor pasa de 100 a 228 regantes](../../assets/diagramas/clases/C096-ejemplo.svg)

Volvamos a la acequia con dos canales **ficticios**. El canal Alto tiene 100 regantes, de los cuales 80 cumplen. El canal Bajo tiene 100 regantes, de los cuales 20 cumplen. Supondremos transmisión fiel (cada descendiente conserva el tipo de su progenitor), de modo que el término de transmisión es cero.

**Paso 1. Aptitudes.** Modelo didáctico: un regante en un canal con proporción $Z$ de cumplidores tiene aptitud base $1+2Z$, y si cumple paga un costo de 0,4.

| Canal | $Z$ | Aptitud de quien cumple | Aptitud de quien no | Aptitud media $W_g$ |
|---|---|---|---|---|
| Alto | 0,80 | 2,20 | 2,60 | 2,28 |
| Bajo | 0,20 | 1,00 | 1,40 | 1,32 |

En ambos canales cumplir es peor que no cumplir, por exactamente 0,4.

**Paso 2. Cambio dentro de cada canal.** En Alto, la nueva proporción de cumplidores es

$$
Z'_{A}=\frac{0{,}80\cdot 2{,}20}{2{,}28}\approx 0{,}772,
$$

y en Bajo,

$$
Z'_{B}=\frac{0{,}20\cdot 1{,}00}{1{,}32}\approx 0{,}152 .
$$

La cooperación bajó 2,8 puntos en Alto y 4,8 puntos en Bajo.

**Paso 3. Cambio en el total.** Alto pasa a tener $100\cdot2{,}28=228$ regantes y Bajo, $100\cdot1{,}32=132$. Los cumplidores totales son $80\cdot2{,}20+20\cdot1{,}00=196$. Por tanto,

$$
\bar z' = \frac{196}{360}\approx 0{,}544,
$$

frente a $\bar z=0{,}50$ al inicio. **La cooperación subió 4,4 puntos en el valle habiendo bajado en los dos canales.** Es una instancia de la paradoja de Simpson: un patrón que se cumple en cada subgrupo puede invertirse al juntarlos, porque los subgrupos pesan distinto.

**Paso 4. La descomposición.** La aptitud media es $\bar w=1{,}80$. El componente entre grupos es

$$
\operatorname{Cov}_g(W_g,Z_g)=\tfrac12(0{,}48)(0{,}30)+\tfrac12(-0{,}48)(-0{,}30)=0{,}144 .
$$

Dentro de cada canal, la covarianza es $-0{,}4\cdot Z_g(1-Z_g)$, es decir $-0{,}4\cdot0{,}16=-0{,}064$ en ambos, así que el componente interno es $-0{,}064$. La suma da $0{,}080$, y

$$
\Delta\bar z=\frac{0{,}144-0{,}064}{1{,}80}\approx 0{,}0444,
$$

que coincide con los 4,4 puntos del paso 3. La contabilidad cierra.

**Paso 5. ¿Cuánto costo soporta el sistema?** Si el costo de cumplir es $c$, el componente interno es $-0{,}16c$. Para estas composiciones, la aptitud media de cada canal es $1+(2-c)Z_g$ y el componente entre grupos es $0{,}09(2-c)$. El cambio es nulo cuando $0{,}09(2-c)=0{,}16c$, esto es, $c=0{,}72$. Con un costo mayor, la cooperación cae también en el total.

**Paso 6. ¿Y si los canales fueran iguales?** Si ambos partieran con 50 % de cumplidores, la varianza entre grupos sería cero, el primer término desaparecería y el interno valdría $-0{,}4\cdot0{,}25=-0{,}10$. Con los mismos pagos y el mismo promedio inicial, la cooperación caería. **Lo que la sostenía en los pasos anteriores era la desigualdad de composición entre canales**, y por eso cualquier proceso que mezcle regantes entre canales es, en este modelo, enemigo de la cooperación.

## 💻 Práctica en código

El programa generaliza el ejemplo a veinte grupos y agrega migración. En cada generación se calcula la descomposición de Price, se verifica que coincide con el cambio observado, los grupos crecen según su aptitud y luego una fracción $m$ de cada grupo se reemplaza por personas tomadas del promedio poblacional. Comparamos tres niveles de migración.

```python
import random

def correr(m, generaciones=10, G=20, c=0.20, b=2.0, semilla=96):
    rng = random.Random(semilla)
    z = [rng.choice([rng.uniform(0.05, 0.25), rng.uniform(0.75, 0.95)]) for _ in range(G)]
    n = [1 / G] * G
    z0 = sum(a * x for a, x in zip(n, z))
    error_max = 0.0
    for _ in range(generaciones):
        W = [1 + (b - c) * x for x in z]
        wbar = sum(a * v for a, v in zip(n, W))
        zbar = sum(a * x for a, x in zip(n, z))
        entre = sum(a * (v - wbar) * (x - zbar) for a, v, x in zip(n, W, z))
        dentro = sum(a * (-c) * x * (1 - x) for a, x in zip(n, z))
        z_sel = [x * (1 + b * x - c) / v for x, v in zip(z, W)]
        n = [a * v / wbar for a, v in zip(n, W)]
        observado = sum(a * x for a, x in zip(n, z_sel)) - zbar
        error_max = max(error_max, abs((entre + dentro) / wbar - observado))
        media = sum(a * x for a, x in zip(n, z_sel))
        z = [(1 - m) * x + m * media for x in z_sel]
    final = sum(a * x for a, x in zip(n, z))
    mz = final
    var = sum(a * (x - mz) ** 2 for a, x in zip(n, z))
    fst = var / (mz * (1 - mz)) if 0 < mz < 1 else 0.0
    return z0, final, fst, error_max

for m in (0.00, 0.05, 0.40):
    z0, final, fst, err = correr(m)
    print(f"m={m:4.2f}  inicio={z0:5.3f}  final={final:5.3f}  "
          f"varianza entre grupos / total={fst:5.3f}  error de cierre={err:.1e}")
```

Lee primero la última columna: el error de cierre es del orden de la precisión de máquina en los tres casos, como debe ser con una identidad. Si alguna vez no lo es, hay un error en tu código o en tus definiciones, nunca un descubrimiento. Después compara la columna final. Partiendo de 62,5 % de cooperadores y tras diez generaciones, sin migración se llega a cerca del 79 %, con migración de 5 % a cerca del 75 % y con migración de 40 % se termina alrededor del 57 %, por debajo del punto de partida: la mezcla agota la varianza entre grupos y el término interno pasa a dominar. Sube después `generaciones` a 40 y observa que la ganancia se revierte incluso sin migración, porque los grupos se erosionan por dentro y nada vuelve a generar diferencias entre ellos. Para terminar, añade fisión de grupos, o una sanción que reduzca el costo de cooperar solo donde `z` supere 0,6, y comprueba cuál de las dos sostiene mejor la conducta.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es matemática y no necesita archivo: el cambio en la media de un rasgo se parte en selección y transmisión, y la selección se parte a su vez en un componente entre grupos y otro dentro de ellos. También está demostrado que hay parametrizaciones en las que un rasgo individualmente costoso se expande gracias al primer componente, como en nuestro ejemplo de los canales.

Un escalón más abajo está la premisa cultural: la diferenciación entre poblaciones humanas vecinas parece considerablemente mayor en lo cultural que en lo genético. Es una conclusión razonable, pero las medidas dependen de qué ítems de encuesta se usen para representar la cultura y de cómo se corrija el error de medición, así que la magnitud exacta no debe citarse como una constante.

Donde el desacuerdo es genuino es en si la selección cultural de grupos fue una causa principal de la cooperación a gran escala. Hay explicaciones rivales serias. Una es que los Estados extractivos construyeron el orden por coerción. Otra, que la cooperación se sostuvo por interés propio bajo instituciones de reciprocidad y reputación. Una tercera, que las élites imitaron deliberadamente instituciones ajenas, lo que produce el mismo patrón agregado sin que ningún grupo se reproduzca más que otro. Se discute además si el marco multinivel aporta predicciones propias frente a la aptitud inclusiva.

Y en lo que respecta a la historia, casi todo está por hacer. Casi ninguna estimación de términos de Price con datos históricos pasa de ejercicio exploratorio, porque faltan genealogías de polidades, censos de unidades desaparecidas y mediciones dentro de los grupos.

Queda un límite que conviene dejar claro. De nada de esto se sigue que los grupos que se expandieron fueran moralmente mejores. «Cooperación» en estos modelos designa una conducta que beneficia a los miembros del propio grupo, y es perfectamente compatible con la conquista, la esclavización o el exterminio de otros. Tampoco se sigue que las políticas de homogeneización interna o de cierre de fronteras sean recomendables porque en un modelo aumenten un término. Deducir prescripciones de una identidad contable es un error lógico antes que ético.

## 🌎 Desde Chile y América Latina

América Latina tiene una riqueza inusual de unidades pequeñas con reglas propias y documentación prolongada, que es justamente el tipo de material que esta clase pide: asociaciones de canalistas en Chile central, comunidades agrícolas del Norte Chico con tierras de uso común, comunidades campesinas andinas con faenas colectivas, juntas de acción comunal en Colombia. En muchas de ellas hay actas, listas de asistencia, registros de multas y eventos de fisión o fusión.

Las asociaciones de regantes ilustran bien tanto la oportunidad como la trampa. La oportunidad es que un libro de multas por inasistencia a la limpia de canales es casi una medición del término dentro de grupos: registra quién no cooperó y qué le costó. La trampa es que la aptitud de un canal chileno en el siglo XX dependió de derechos de agua, de la posición aguas arriba o aguas abajo, de la legislación (incluido el Código de Aguas de 1981) y de la concentración de la propiedad. Si los canales que prosperaron eran los de grandes propietarios con peones obligados a trabajar, la «cooperación» observada era en parte trabajo coaccionado, y un término entre grupos positivo estaría registrando poder.

La historia estatal ofrece una segunda cautela. Las repúblicas hispanoamericanas del siglo XIX copiaron códigos, constituciones y ordenanzas unas de otras y de Europa. El Código Civil de Andrés Bello fue adoptado o usado como modelo en varios países. Ese proceso produce la expansión de un rasgo institucional asociado a una unidad exitosa sin que dicha unidad se haya reproducido en sentido demográfico ni territorial. Antes de hablar de selección de grupos conviene preguntar si lo que se observa es imitación entre élites, que es transmisión horizontal en el vocabulario de [C095](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) y tiene otra dinámica.

## 🛠️ Taller y ejercicios

**Taller: traduce una frase grande a algo que se pueda contar.** Toma una frase como «los Estados con servicio militar universal desplazaron a los que dependían de mercenarios», o una parecida que hayas leído. Escribe unas tres páginas con: qué es una unidad y dónde termina; el rasgo, codificado en cuatro valores o menos; qué contaría como descendencia; qué unidades perdedoras deberían estar en la base y dónde las buscarías; qué fuente mediría lo que pasa dentro de cada unidad; un diagrama causal con al menos un confusor. Termina reescribiendo la frase original para que no afirme más de lo que ese diseño puede establecer, y ensaya contra ella una explicación por imitación y otra por coerción. Si lo haces con otras personas, repártanse esas dos réplicas.

**Ejercicio 1 (básico).** Tres ciudades ficticias de igual tamaño tienen valores del rasgo 0, 1 y 2 y aptitudes 1, 1 y 2. Con transmisión fiel, calcula $\Delta\bar z$ con la ecuación de Price y verifica calculando la nueva media directamente.

<details>
<summary>Solución</summary>

$\bar z=1$ y $\bar w=4/3$. La covarianza es $\frac13[(1-\tfrac43)(-1)+(1-\tfrac43)(0)+(2-\tfrac43)(1)]=\frac13[\tfrac13+\tfrac23]=\tfrac13$. Entonces $\Delta\bar z=(1/3)/(4/3)=0{,}25$. Directamente: las nuevas frecuencias son $1/4$, $1/4$ y $1/2$, con media $0\cdot\frac14+1\cdot\frac14+2\cdot\frac12=1{,}25$.

</details>

**Ejercicio 2 (básico-intermedio).** En el ejemplo de la acequia, se establece una multa que cuesta 0,5 a cada no cumplidor, sin otros cambios. Calcula el signo del componente dentro de grupos.

<details>
<summary>Solución</summary>

Quien cumple pierde 0,4 respecto de la aptitud base y quien no cumple pierde 0,5, de modo que cumplir supera a no cumplir por 0,1. La covarianza interna en cada canal es $0{,}1\cdot0{,}16=0{,}016>0$. Con sanción suficiente, ambos componentes empujan en la misma dirección y ya no hace falta la competencia entre grupos para sostener la conducta. Queda pendiente explicar quién paga por administrar la multa.

</details>

**Ejercicio 3 (intermedio).** Con los dos canales originales y costo $c=0{,}4$, supón composiciones iniciales de 0,60 y 0,40 en lugar de 0,80 y 0,20. ¿Sube o baja la cooperación total?

<details>
<summary>Solución</summary>

Las aptitudes medias son $1+1{,}6Z$: 1,96 y 1,64, con media 1,80. El componente entre grupos es $\tfrac12(0{,}16)(0{,}10)+\tfrac12(-0{,}16)(-0{,}10)=0{,}016$. El interno es $-0{,}4\cdot0{,}24=-0{,}096$. La suma es $-0{,}080$ y $\Delta\bar z\approx-0{,}044$. Baja. Al reducir la diferencia entre canales, la varianza entre grupos cayó nueve veces y además aumentó la varianza interna.

</details>

**Ejercicio 4 (intermedio-avanzado).** Construye un ejemplo en que la aptitud de cada individuo dependa solo de su propio rasgo y, sin embargo, el componente entre grupos sea positivo. Explica qué análisis lo desenmascararía.

<details>
<summary>Solución</summary>

Sean $w=1+z$ para todos, sin efecto grupal, con un grupo compuesto por 90 % de portadores y otro por 10 %. Las aptitudes medias grupales son 1,9 y 1,1, el rasgo medio 0,9 y 0,1, y la covarianza entre grupos es $0{,}4\cdot0{,}4=0{,}16>0$. Una regresión contextual de $w$ sobre $z$ individual y $Z$ grupal da coeficiente 1 para el primero y 0 para el segundo, lo que muestra que la pertenencia no aporta. Si la composición grupal está correlacionada con variables omitidas, ni siquiera esa regresión basta.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, con transmisión fiel, pendiente entre grupos $\beta_e>0$ y pendiente interna $\beta_d<0$, la condición para $\Delta\bar z>0$ puede escribirse en términos de $F=\operatorname{Var}_{\text{entre}}/\operatorname{Var}_{\text{total}}$, y halla el valor mínimo de $F$ para $\beta_e=1{,}6$ y $\beta_d=-0{,}4$.

<details>
<summary>Solución</summary>

La condición es $\beta_e V_e+\beta_d V_d>0$. Dividiendo por la varianza total y usando $V_d/V_T=1-F$, queda $\beta_e F+\beta_d(1-F)>0$, es decir

$$
F>\frac{-\beta_d}{\beta_e-\beta_d}.
$$

Con los valores dados, $F>0{,}4/2{,}0=0{,}20$. Al menos un quinto de la varianza debe estar entre grupos. En el ejemplo original, $V_e=0{,}09$ y $V_T=0{,}25$, de modo que $F=0{,}36$ y la condición se cumple.

</details>

## ⚠️ Errores frecuentes

**Presentar la ecuación como prueba.** «Los datos confirman la ecuación de Price» es una frase sin contenido. Lo que puede confirmarse es un modelo causal sobre de dónde vienen sus términos.

**Olvidar a los muertos.** Calcular la aptitud solo con las polidades que sobrevivieron hasta dejar archivos equivale a truncar la distribución de la variable dependiente. El resultado típico es atribuir el éxito a rasgos que también tenían los desaparecidos.

**Confundir éxito grupal con selección de grupos.** Que un Estado venza a otro es competencia. Para que haya selección cultural de grupos debe aumentar la frecuencia de un rasgo heredable por una vía que dependa del resultado.

**Ignorar el término de transmisión.** En historia humana los grupos cambian mientras compiten: asimilan conquistados, reforman sus ejércitos, abandonan normas. Suponer $\Delta z=0$ puede borrar la mayor parte del proceso.

**Elegir los grupos después de ver el resultado.** Si los bordes de las unidades se trazan de manera que los ganadores sean homogéneos en el rasgo de interés, la varianza entre grupos se fabrica en la codificación.

**Deslizarse de lo descriptivo a lo normativo.** Que la varianza entre grupos favorezca la cooperación interna en un modelo no es un argumento a favor de la homogeneidad étnica ni del nacionalismo. Quien cite esta clase para eso la ha leído mal.

## ✅ Autoevaluación y rúbrica

Imagina que un amigo te dice «eso es matemáticamente imposible» frente al caso de la acequia. Con esa conversación en mente, contesta:

1. Deriva la ecuación de Price partiendo de la definición de la media en la generación siguiente.
2. Explica a alguien sin formación matemática cómo puede bajar la cooperación en cada pueblo y subir en la región.
3. ¿Por qué la migración es un problema para la selección de grupos, y por qué menos grave en el caso cultural?
4. ¿Qué significa que dos teorías sean contablemente equivalentes y qué tipo de dato rompería la equivalencia?
5. Da un ejemplo de selección entre grupos aparente sin ningún efecto grupal causal.
6. Nombra la medición que más falta en los argumentos históricos sobre selección cultural de grupos y una fuente latinoamericana que podría aportarla.

El documento del taller se evalúa así:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Unidades y descendencia | 25 % | Grupos sin bordes | Bordes y regla de descendencia | Regla explícita para fisiones, fusiones y conquistas |
| Censo de perdedores | 20 % | Solo ganadores | Lista de desaparecidos | Fuentes para codificar a los desaparecidos |
| Nivel interno | 20 % | No se considera | Se declara que falta | Se identifica una fuente que lo mide |
| Modelo causal | 25 % | Correlación narrada | Diagrama con confusor | Diagrama con rivales por imitación y por coerción |
| Calibración del lenguaje | 10 % | Afirma selección de grupos | Matiza | Afirma exactamente lo que el diseño permite |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Aptitud es cuántas «copias» deja algo en la ronda siguiente: hijos, aprendices, imitadores.
> - Entre grupos puede ganar la cooperación mientras dentro de cada uno pierde.
> - El resultado total depende de cuánto pesa cada fuerza.
> - La ecuación es una identidad: siempre cuadra, así que no confirma ninguna teoría por sí sola.
> - Si cuentas solo a las sociedades que sobrevivieron, puedes atribuirles méritos que también tenían las que desaparecieron.
>
> **Si te quedas con una sola idea:** la ecuación te dice de qué depende el resultado, no por qué ocurrió.
>
> 💡 **Tip:** Haz el ejemplo numérico con lápiz antes de mirar la fórmula general.
>
> 💡 **Tip:** Si te pierdes en los símbolos, vuelve a dos preguntas: ¿qué pasa dentro de cada grupo? y ¿qué grupos crecen?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Price, G. R. (1970). *Selection and Covariance*. Nature. — La nota original. Dos páginas; leer derivando cada paso por cuenta propia.
- Price, G. R. (1972). *Extension of covariance selection mathematics*. Annals of Human Genetics. — Desarrolla el término de transmisión y la aplicación a niveles anidados. Leer con la partición de esta clase al lado.
- Hamilton, W. D. (1964). *The genetical evolution of social behaviour. I*. Journal of Theoretical Biology. — Origen de la aptitud inclusiva. Leer la introducción preguntando qué problema quería resolver.
- Williams, G. C. (1966). *Adaptation and Natural Selection: A Critique of Some Current Evolutionary Thought*. Princeton University Press. — La crítica clásica a la selección de grupos. Leer antes que a sus defensores.
- Sober, E., Wilson, D. S. (1998). *Unto Others: The Evolution and Psychology of Unselfish Behavior*. Harvard University Press. — Defensa de la selección multinivel. Leer la primera parte y reconstruir sus ejemplos numéricos.
- Frank, S. A. (1998). *Foundations of Social Evolution*. Princeton University Press. — Uso sistemático de Price en teoría social evolutiva. Para quien quiera la versión técnica.
- Okasha, S. (2006). *Evolution and the Levels of Selection*. Oxford University Press. — El tratamiento indispensable de la distinción entre contabilidad y causalidad. Leer los capítulos sobre Price y sobre análisis contextual.
- Bowles, S. (2006). *Group Competition, Reproductive Leveling, and the Evolution of Human Altruism*. Science. — Aplicación cuantitativa a poblaciones humanas ancestrales. Leer preguntando de dónde sale cada parámetro.
- West, S. A., Griffin, A. S., Gardner, A. (2007). *Social semantics: altruism, cooperation, mutualism, strong reciprocity and group selection*. Journal of Evolutionary Biology. — La crítica terminológica desde la aptitud inclusiva. Útil para limpiar el vocabulario propio.
- Bell, A. V., Richerson, P. J., McElreath, R. (2009). *Culture rather than genes provides greater scope for the evolution of large-scale human prosociality*. Proceedings of the National Academy of Sciences. — Comparación de diferenciación cultural y genética. Leer primero cómo se mide la cultura.
- Bowles, S., Gintis, H. (2011). *A Cooperative Species: Human Reciprocity and Its Evolution*. Princeton University Press. — Teoría general que integra competencia entre grupos e instituciones. Leer los capítulos sobre guerra con las alternativas coercitivas en mente.
- Turchin, P. (2016). *Ultrasociety: How 10,000 Years of War Made Humans the Greatest Cooperators on Earth*. Beresta Books. — Aplicación del marco a la historia de los Estados grandes. Leer marcando dónde hay medición y dónde hay narración.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C095 · Herencia cultural y modelos de transmisión](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C097 · Asabiya y la teoría de la frontera metaétnica →](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
