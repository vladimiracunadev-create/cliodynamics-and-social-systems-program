<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C027 · Urbanización y movilidad](../B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C029 · Trabajo, capital humano y empleo →](../B05-demografia-y-condiciones-materiales/C029-trabajo-capital-humano-y-empleo.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
<!-- /nav -->

# C028 · Salud, epidemias y shocks

> **Bloque:** [B05 · Demografía y condiciones materiales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la estimación de mortalidad en exceso es un procedimiento establecido y el descenso secular de la mortalidad es indiscutible, pero la magnitud de muchos episodios históricos depende de la línea de base y las causas del descenso siguen en debate.

![Curva esquemática de defunciones mensuales con un pico sobre la línea de base esperada y un valle posterior.](../../assets/diagramas/clases/C028.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se estima cuánta gente murió por una epidemia, una hambruna o un desastre. No basta contar los certificados que nombran la causa: hay que calcular cuántas muertes habría habido sin la crisis, y tener cuidado al comparar poblaciones de edades distintas.
>
> **Piénsalo así.** Para saber cuánto te subió la cuenta del agua por una filtración, no sumas las gotas que viste caer. Comparas la cuenta de ese mes con lo que normalmente pagas en ese mismo mes. Y la conclusión depende mucho de qué consideraste normal.
>
> **Al terminar vas a poder** estimar la mortalidad en exceso con una línea de base explícita y evitar comparaciones engañosas entre poblaciones de distinta edad.
<!-- /intro -->

## 🏛️ Caso de apertura

La pandemia de influenza que asociamos a 1918 tuvo en Chile una cronología propia. Gerardo Chowell y colaboradores reconstruyeron su impacto a partir de registros mensuales de defunciones por provincia, comparando las muertes observadas con una línea de base estacional de las muertes esperadas en ausencia de pandemia. Estimaron un exceso acumulado del orden de 0,9 % de la población del país a lo largo de varias oleadas, con diferencias muy grandes entre provincias, y situaron el pico principal en el invierno de 1919 (Chowell et al., 2014).

Detente en tres rasgos de ese resultado. El primero es la fecha. Quien buscara «la gripe de 1918» mirando solo el año calendario 1918 perdería una parte sustantiva de la mortalidad chilena. La ventana del episodio es una decisión, y aquí la decisión ingenua es mala.

El segundo es la heterogeneidad. Una cifra nacional cercana al 1 % resume provincias donde el exceso medido fue muchas veces mayor o menor. Esa variación puede deberse a diferencias reales de exposición y de condiciones de vida, a diferencias en la calidad del registro o a ambas cosas. Una provincia que aparece casi indemne obliga a preguntar primero si allí se estaban anotando los muertos.

El tercero es el método. Los autores no contaron certificados que dijeran «influenza». Contaron muertes por encima de lo esperado. La diferencia es fundamental, porque en 1919 no existía diagnóstico virológico y porque una epidemia respiratoria mata también a personas cuyo certificado dirá neumonía, bronquitis, tuberculosis o nada. La mortalidad en exceso esquiva el problema de la causa a cambio de crear otro: depende enteramente de qué se suponga que habría ocurrido.

Ahora considera un manuscrito que afirma: «La pandemia agudizó la cuestión social y contribuyó a la crisis política de comienzos de los años veinte». Puede ser cierto. Para sostenerlo haría falta más que la magnitud del golpe: por ejemplo, evidencia de que las provincias más afectadas cambiaron más su conducta política o laboral que provincias comparables menos afectadas, con atención a que esas provincias podían diferir de antemano en pobreza y organización. Antes de seguir, escribe cuál sería el grupo de comparación que propondrías y qué podría arruinarlo.

## 🎯 Propósito

La pregunta que abre cualquier estudio de una epidemia, una hambruna o un desastre es cuánta gente murió, y casi nunca tiene una respuesta directa. Los certificados de defunción atribuyen causas con el conocimiento y los incentivos de su época; muchos muertos no reciben certificado; otros mueren de algo distinto de la enfermedad nombrada, pero a causa de la crisis, porque no hubo cama, ni comida, ni quien los cuidara; y algunos de los que mueren durante el episodio habrían muerto pocas semanas después de todos modos. La cifra que llega a los libros de historia resume decisiones sobre todo eso.

Por eso, la pregunta que le harás a un manuscrito como el del caso no es «¿cuántos certificados dicen influenza?», sino «¿cuántas personas murieron de más, comparadas con las que habrían muerto si la epidemia no hubiera ocurrido?». Esa comparación con un mundo que no se observó se llama contrafactual, y construirlo con cuidado es la mitad del trabajo. La otra mitad llega cuando quieres comparar la mortalidad de dos poblaciones o de dos fechas: hay que separar un cambio en el riesgo de morir de un cambio en la composición por edades, dos cosas que la tasa bruta mezcla. Ambas operaciones son aritméticamente sencillas y se hacen mal con frecuencia.

En el caso del bloque, la enfermedad ocupa un lugar central. La transición demográfica chilena empieza, por el lado de la mortalidad, en un país donde el cólera, la viruela, el tifus, la tuberculosis y las infecciones de la infancia eran parte del régimen normal de la muerte, y donde la gripe de 1918 fue una de las grandes crisis del siglo XX. Al terminar sabrás distinguir mortalidad de fondo de mortalidad de crisis, calcular ambas sobre una serie mensual y decir qué se le puede atribuir a la medicina, a la salud pública o al nivel de vida, y qué no.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Definir** mortalidad en exceso y distinguirla de las defunciones atribuidas por causa.
2. **Construir** una línea de base estacional a partir de años previos y calcular exceso bruto y neto de desplazamiento.
3. **Evaluar** la sensibilidad de una estimación a la elección de años de referencia, de ventana y de denominador.
4. **Estandarizar** tasas por edad y descomponer una diferencia de tasas brutas en componente de composición y componente de riesgo.
5. **Reconstruir** el esquema de la transición epidemiológica y el debate McKeown–Szreter sobre las causas del descenso de la mortalidad.
6. **Separar** exposición, susceptibilidad y capacidad de respuesta en la explicación de un shock sanitario.
7. **Redactar** una estimación de mortalidad histórica con su contrafactual, su rango y sus exclusiones.

**Prerrequisitos:** demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)), estructura por edades ([C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)), estadística descriptiva ([C019](../B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md)) y series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Las pandemias en la larga duración se estudian con más amplitud en [C114](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md).

## 🧩 Conceptos clave

**Mortalidad en exceso.** Son las muertes que ocurrieron de más: la diferencia entre las defunciones observadas durante un episodio y las que se esperaban si el shock no hubiera ocurrido. Se escribe $E=\sum_t (D_t-\hat{D}_t)$, sumando mes a mes sobre una ventana declarada, donde $\hat{D}_t$ viene de un modelo de línea de base también declarado. Es tentador restar sin más las muertes del año epidémico menos las del año anterior, y a veces sale una cifra razonable por casualidad. Pero si el año anterior ya fue raro, o si la población creció, esa resta está midiendo otra cosa.

**Línea de base.** Es tu estimación de cuántas personas habrían muerto en cada mes sin la crisis, es decir, el contrafactual. En su versión más simple es el promedio, o la mediana, de ese mismo mes en unos años de referencia, de modo que respeta la estacionalidad (en Chile se muere más en invierno que en verano). Una versión más fina es un modelo de regresión con términos estacionales, como el que propuso Serfling para neumonía e influenza (Serfling, 1963). Cuidado con los años de referencia: si incluyes otro año epidémico, la línea de base sube y borra parte del exceso que querías medir.

**Desplazamiento de la mortalidad.** A veces, tras una crisis grave, las muertes caen por debajo de lo esperado, porque murieron antes quienes habrían muerto poco después; la literatura lo llama también efecto de cosecha. Se mide sumando los residuos negativos en una ventana posterior fijada antes de mirar los datos. Antes de interpretar una caída así, descarta la explicación más prosaica: que el registro civil haya colapsado en esos meses y no se estén anotando las defunciones.

**Estandarización por edad.** Imagina dos ciudades con la misma salud, pero una joven y otra envejecida: la segunda tendrá más muertes por cada mil habitantes. Estandarizar es calcular qué tasa tendría una población si, conservando sus riesgos por edad, tuviera la estructura de edades de una población de referencia. La fórmula es $\sum_a m_a w_a$, con $m_a$ la tasa de mortalidad de la edad $a$ y $w_a$ la proporción de esa edad en la referencia. Sin ella, comparar la provincia minera de adultos jóvenes con la agrícola envejecida por emigración lleva a concluir, sin razón, que la primera es más sana.

**Exposición, susceptibilidad y capacidad de respuesta.** Son tres preguntas que conviene separar cuando alguien dice que un shock sanitario «golpeó más» a un lugar. Exposición es qué tan probable era encontrarse con el agente (transporte, densidad, tipo de trabajo). Susceptibilidad es qué tan probable era enfermar gravemente o morir dado el contacto (edad, nutrición, enfermedad previa). Capacidad de respuesta es lo que personas e instituciones podían hacer durante el episodio (camas, abastecimiento, aislamiento). Cada una necesita su propio indicador. Decir que un barrio murió más «porque era vulnerable» cuando la única prueba de vulnerabilidad es que murió más es dar vueltas en círculo.

**Transición epidemiológica.** Es el cambio de largo plazo desde un régimen donde mandan las enfermedades infecciosas, las carencias y las crisis recurrentes hacia otro donde dominan las enfermedades crónicas y degenerativas, formulado por Abdel Omran (Omran, 1971). Se reconoce por un cambio sostenido en la distribución de las defunciones por causa y por edad. No es una escalera de un solo sentido: una sociedad con muchas enfermedades crónicas puede sufrir igualmente una crisis infecciosa de gran escala, como mostró la pandemia de COVID-19.

## 📖 Desarrollo

### Origen intelectual: de las listas de muertos a los contrafactuales

La preocupación por contar a los muertos de una epidemia es muy anterior a la estadística. Ciudades europeas modernas tempranas llevaron listas de mortalidad en tiempos de peste, y esas listas permiten hoy reconstrucciones como las que sintetizan Guido Alfani y Tommy Murphy en su revisión de la peste y otras epidemias letales del mundo preindustrial, donde subrayan tanto la enorme variación geográfica de los impactos como los límites de la documentación (Alfani y Murphy, 2017).

El paso conceptual decisivo fue abandonar la suma de casos atribuidos y preguntar por la desviación respecto de lo normal. Los epidemiólogos ingleses del siglo XIX ya razonaban así con la influenza, y en el siglo XX el procedimiento se formalizó: Robert Serfling propuso ajustar una curva estacional a la serie de muertes por neumonía e influenza y medir los excesos sobre ella (Serfling, 1963). El mismo esquema, con variantes, sostuvo las estimaciones globales de la pandemia de 1918–1920 hechas a partir de registros vitales (Murray et al., 2006) y las estimaciones de la Organización Mundial de la Salud para la pandemia de COVID-19, que situaron el exceso mundial de 2020 y 2021 en torno a 15 millones de muertes, cerca del triple de las defunciones notificadas por esa causa (Msemburi et al., 2023).

La continuidad es instructiva. Con un siglo de distancia y medios incomparables, el problema tiene la misma forma: series incompletas, un contrafactual que no se observa e intervalos que dependen de modelos para los países o provincias sin datos.

### Mecanismo: del contacto a la muerte

Una epidemia no golpea a una población homogénea. La cadena que va del agente a la cifra de muertos tiene varios eslabones, y cada uno puede ser el lugar donde una política, una desigualdad o un accidente histórico hacen la diferencia.

```mermaid
flowchart TD
    A["Introducción del agente"] --> B["Exposición: transporte, densidad, trabajo"]
    B --> C["Infección"]
    C --> D["Susceptibilidad: edad, nutrición, enfermedad previa, inmunidad"]
    D --> E["Enfermedad grave"]
    E --> F["Respuesta: cuidado, camas, abastecimiento, aislamiento"]
    F --> G["Defunción"]
    G --> H{"¿Se registra?"}
    H -->|"Sí"| I["Serie observada"]
    H -->|"No"| J["Subregistro"]
    K["Muertes indirectas por la crisis"] --> G
    I --> L["Exceso sobre la línea de base"]
    M["Modelo contrafactual"] --> L
    L --> N["Estimación con rango y ventana declarados"]
```

Léelo de arriba abajo, como el camino de una persona desde el contacto hasta la estadística. Dos consecuencias se siguen del diagrama. La primera es que la mortalidad en exceso mide el efecto *conjunto* de todos los eslabones, incluidas las muertes indirectas, de modo que no es un estimador de la letalidad del agente. La segunda es que el nodo `H` puede responder al propio shock: una crisis suficientemente grave desorganiza el registro, y entonces el subregistro es mayor exactamente cuando la mortalidad es mayor. El sesgo tiende a achatar los peores episodios.

### Medición: la línea de base es la estimación

Cuatro decisiones determinan casi toda estimación de exceso, y en cada una el resultado cambia según lo que elijas; por eso hay que declararlas.

**Los años de referencia.** Pocos años dan una línea de base ruidosa; muchos años mezclan regímenes distintos, sobre todo en periodos de mortalidad descendente. Si la mortalidad venía cayendo, un promedio de años anteriores sobreestima lo esperado (los años pasados eran más mortíferos que el presente) y por eso subestima el exceso. Incluir una tendencia corrige ese problema e introduce otro, porque una tendencia estimada con pocos puntos puede extrapolarse mal.

**La ventana.** Si defines el episodio como el período en que la serie supera un umbral, vas a encontrar exceso siempre, incluso en puro ruido, porque eliges la ventana mirando el resultado. Definirla por el calendario puede partir una epidemia en dos, como mostró el caso chileno. La práctica razonable es fijarla con información externa a la serie de muertes cuando exista y reportar ventanas alternativas.

**La población expuesta.** Comparar números absolutos de muertes supone población constante. Si la ciudad creció 15 % desde los años de referencia o si la mitad de sus habitantes huyó al comenzar la epidemia, el esperado debe reescalarse. La huida es un problema clásico: reduce el denominador urbano y traslada muertes al campo.

**El desplazamiento.** El exceso bruto suma los meses por encima; el neto descuenta un déficit posterior. No hay una respuesta correcta única: para la carga sobre los servicios durante la crisis interesa el bruto, y para los años de vida perdidos importa saber cuánto se adelantó cada muerte.

### Comparar riesgos: estandarización y descomposición

El segundo problema de medición aparece al comparar tasas. La tasa bruta de mortalidad de una población es un promedio de sus tasas por edad ponderado por su propia estructura. Dos poblaciones pueden diferir en la tasa bruta porque difieren en los riesgos, porque difieren en las edades o por ambas razones, y los dos componentes pueden tener signos opuestos.

Evelyn Kitagawa dio a esta intuición una forma exacta: la diferencia entre dos tasas brutas puede escribirse como la suma de un término de composición y un término de tasas específicas, sin residuo, usando promedios de ambas poblaciones como ponderadores (Kitagawa, 1955). Si $c_a$ es la proporción en la edad $a$ y $m_a$ la tasa específica,

$$
T_2-T_1=\sum_a (c_{2a}-c_{1a})\frac{m_{1a}+m_{2a}}{2}+\sum_a (m_{2a}-m_{1a})\frac{c_{1a}+c_{2a}}{2}.
$$

El primer sumando es cuánto de la diferencia se debe a que las poblaciones tienen edades distintas (composición) y el segundo cuánto a que los riesgos por edad son distintos. Para la historia, esta identidad resuelve muchas paradojas aparentes: ciudades que «empeoran» mientras cada grupo de edad mejora, o provincias mineras «sanas» que solo son jóvenes. El manual de Preston, Heuveline y Guillot desarrolla la estandarización y sus alternativas (Preston, Heuveline y Guillot, 2001).

### Variantes: ¿por qué dejó de morir la gente?

El debate causal más conocido de la demografía histórica de la salud enfrenta, en su forma canónica, a Thomas McKeown y Simon Szreter. McKeown argumentó que la medicina clínica llegó demasiado tarde para explicar la mayor parte del descenso de la mortalidad en Inglaterra, puesto que muchas infecciones importantes habían retrocedido antes de que existieran tratamientos eficaces, y atribuyó por eliminación un papel principal al mejoramiento del nivel de vida, en particular de la nutrición (McKeown, 1976).

La primera parte del argumento ha resistido bien. La segunda fue atacada con fuerza. Szreter sostuvo que el orden y la composición del descenso por enfermedad no encajan con una explicación nutricional y que la intervención pública —agua, alcantarillado, vivienda, inspección, administración sanitaria local— tuvo un papel central, lo que devuelve la política y los conflictos locales a la explicación (Szreter, 1988). Fíjate en la estructura del desacuerdo: McKeown razonaba por descarte («no fue la medicina, luego fue la nutrición»), y la conclusión de un argumento por descarte es tan buena como la lista de alternativas que se consideraron.

A escala internacional, Samuel Preston añadió una pieza que complica ambas posiciones. Graficando esperanza de vida contra ingreso por habitante en distintas décadas del siglo XX, mostró que la curva completa se desplazó hacia arriba: para un mismo ingreso, la gente vivía más en los años sesenta que en los treinta. De ahí que una parte grande de la ganancia no pueda atribuirse al crecimiento del ingreso y deba buscarse en factores como conocimiento, tecnología sanitaria y políticas (Preston, 1975). Para América Latina, donde el descenso fue rápido a mediados de siglo, esta lectura es especialmente pertinente.

### Frontera: epidemias, Estado y orden

Para la cliodinámica, los shocks sanitarios interesan también por lo que hacen a la sociedad. Las hipótesis tiran en direcciones distintas. Una mortalidad grande puede encarecer el trabajo y redistribuir poder hacia los sobrevivientes; puede destruir ingresos fiscales y debilitar al Estado; puede justificar una expansión de la capacidad estatal en nombre de la higiene; puede alimentar persecuciones contra grupos señalados como culpables; y puede no dejar ninguna huella política distinguible. Todas tienen ejemplos, lo que significa que un ejemplo no prueba ninguna.

La historia de la salud ofrece un diseño particularmente fértil: estudiar el mismo lugar ante episodios sucesivos. Charles Rosenberg lo hizo con las epidemias de cólera de 1832, 1849 y 1866 en Estados Unidos, usando la repetición del mismo agente para observar cómo cambiaban las explicaciones, desde el castigo moral hacia la higiene pública, y con ellas las instituciones (Rosenberg, 1962). El agente se mantiene aproximadamente constante y varía la sociedad que responde.

La frontera metodológica actual combina reconstrucción de series vitales a escala fina, modelos de línea de base con incertidumbre explícita y diseños cuasiexperimentales del tipo visto en [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md). El riesgo correspondiente es la sobreinterpretación de la variación geográfica en la severidad como si fuera asignada al azar, cuando suele estar correlacionada con pobreza, conectividad y calidad del registro.

## 🧮 Ejemplo trabajado

![Tres cálculos del exceso de mortalidad en Puerto Lenga: 221, 188 y 286 muertes según población y subregistro.](../../assets/diagramas/clases/C028-ejemplo.svg)

Estimaremos el exceso de mortalidad de una epidemia en Puerto Lenga, una ciudad **ficticia**. Se conocen las defunciones mensuales del año epidémico y el promedio de cada mes en los cinco años anteriores. Todas las cifras son inventadas.

| Mes | Jun | Jul | Ago | Sep | Oct | Nov | Dic |
|---|---|---|---|---|---|---|---|
| Promedio de 5 años (ficticio) | 82 | 84 | 88 | 80 | 75 | 70 | 66 |
| Año epidémico (ficticio) | 95 | 160 | 190 | 110 | 60 | 50 | 56 |

**Paso 1. Fijar la ventana.** La prensa local informa de los primeros casos en junio y la junta de sanidad levanta las medidas al terminar septiembre. Tomamos junio–septiembre como ventana de crisis y octubre–diciembre como ventana de desplazamiento, ambas fijadas con esa información externa.

**Paso 2. Calcular el exceso bruto.** Restamos mes a mes:

$$
E_{\text{bruto}}=(95-82)+(160-84)+(190-88)+(110-80)=13+76+102+30=221.
$$

Se esperaban 334 defunciones y ocurrieron 555: la mortalidad de la ventana fue 66 % superior a lo esperado.

**Paso 3. Examinar el periodo posterior.** En octubre, noviembre y diciembre los residuos son $-15$, $-20$ y $-10$, con suma $-45$. Si se interpretan íntegramente como desplazamiento, el exceso neto es

$$
E_{\text{neto}}=221-45=176.
$$

Cerca de una quinta parte del exceso bruto correspondería a muertes adelantadas en pocos meses. Antes de aceptarlo hay que descartar que el registro funcionara peor en el último trimestre.

**Paso 4. Corregir por población.** Un recuento municipal sugiere que la ciudad tenía 40.000 habitantes en promedio durante los años de referencia y 44.000 al comenzar la epidemia. Con riesgos iguales, lo esperado debe multiplicarse por 1,10. El esperado de la ventana sube de 334 a 367,4 y el exceso bruto baja a

$$
555-367{,}4=187{,}6.
$$

Ignorar un 10 % de crecimiento poblacional habría inflado el exceso en unas 33 muertes, alrededor de 18 %. El exceso es la diferencia entre dos números mayores que él, y por eso amplifica los errores del esperado.

**Paso 5. Admitir subregistro.** Supón que la cobertura del registro fue de 90 % en los años normales y cayó a 80 % durante la crisis, cuando hubo entierros colectivos sin inscripción. Las muertes verdaderas en la ventana serían $555/0{,}80=693{,}75$ y el esperado verdadero $367{,}4/0{,}90\approx 408{,}2$. El exceso bruto pasa a

$$
693{,}75-408{,}2\approx 286.
$$

El mismo episodio, con los mismos libros, da 221, 188 o 286 muertes en exceso según el tratamiento de población y cobertura.

**Paso 6. Expresar como tasa.** Sobre 44.000 habitantes, 188 muertes son 4,3 por mil y 286 son 6,5 por mil. Para comparar con otras ciudades conviene la tasa, acompañada de la advertencia sobre estructura por edades: si la epidemia mató sobre todo a lactantes, una ciudad con fecundidad alta mostrará tasas mayores a igual riesgo por edad.

**Paso 7. Redactar.** «Entre junio y septiembre se registraron en Puerto Lenga 555 defunciones, frente a unas 367 esperadas según el promedio estacional de cinco años ajustado por crecimiento poblacional: un exceso de unas 190 muertes (4,3 por mil habitantes). Si la cobertura del registro cayó de 90 % a 80 % durante la crisis, el exceso sería cercano a 290. En el trimestre siguiente se observa un déficit de defunciones compatible con desplazamiento de la mortalidad o con fallas de registro».

## 💻 Práctica en código

El programa crea diez años **sintéticos** de defunciones mensuales con tres ingredientes conocidos: una tendencia descendente, una estacionalidad con máximo invernal y ruido. En el último año inyecta una epidemia de tamaño conocido. Después estima el exceso con cuatro líneas de base y compara cada respuesta con la verdad.

```python
import random
from math import cos, pi
from statistics import mean, median

rng = random.Random(28)
ANIOS, EPI = 10, {5: 40, 6: 120, 7: 150, 8: 50}   # meses 0-11; exceso verdadero
serie = []
for a in range(ANIOS):
    for m in range(12):
        esperado = (220 - 6 * a) * (1 + 0.18 * cos(2 * pi * (m - 6) / 12))
        muertes = rng.gauss(esperado, esperado ** 0.5)
        if a == 4:                                  # una epidemia anterior
            muertes += 0.6 * EPI.get(m, 0)
        if a == ANIOS - 1:
            muertes += EPI.get(m, 0)
        serie.append(round(muertes))

obs = serie[-12:]
prev = [serie[12*a:12*a+12] for a in range(ANIOS - 1)]
ventana = sorted(EPI)

def exceso(base):
    return sum(obs[m] - base[m] for m in ventana)

def por_mes(anios, f):
    return [f([y[m] for y in anios]) for m in range(12)]

def con_tendencia(anios, idx, destino):
    out = []
    for m in range(12):
        ys = [y[m] for y in anios]
        mx, my = mean(idx), mean(ys)
        b = sum((x-mx)*(y-my) for x, y in zip(idx, ys)) / sum((x-mx)**2 for x in idx)
        out.append(my + b * (destino - mx))
    return out

sin4 = [i for i in range(9) if i != 4]
bases = {
    "promedio de 9 anios":        por_mes(prev, mean),
    "mediana de 9 anios":         por_mes(prev, median),
    "promedio de 3 anios":        por_mes(prev[-3:], mean),
    "tendencia, sin anio 4":      con_tendencia([prev[i] for i in sin4], sin4, 9),
}
verdad = sum(EPI.values())
print(f"exceso verdadero: {verdad}")
for nombre, b in bases.items():
    e = exceso(b)
    print(f"{nombre:24s} {e:7.0f}   error {100*(e/verdad-1):+6.1f} %")
```

La mortalidad de fondo desciende cada año, de modo que el promedio de los nueve años previos está anclado en un pasado en que moría más gente: su línea de base es demasiado alta y subestima con claridad el exceso, además de cargar con la epidemia del quinto año. La mediana resiste mejor el año epidémico incluido y no corrige la tendencia. El promedio de los tres años más recientes reduce el problema de la tendencia a cambio de más ruido. La regresión con tendencia, excluido el año anómalo, se acerca más a la verdad porque su estructura coincide con la del proceso que generó los datos.

Esa última frase contiene la advertencia principal. En un archivo real no sabes cuál es el proceso generador. Lo que puedes hacer es reportar varias líneas de base defendibles y mostrar el abanico, y validar cada una prediciendo años normales que no se usaron para ajustarla, con la lógica de [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md).

Como extensión, haz que la cobertura del registro mejore de 70 % en el primer año a 95 % en el último. La tendencia observada puede volverse plana o ascendente aunque la mortalidad real caiga. Comprueba qué le ocurre a cada línea de base y redacta la advertencia que pondrías en un informe.

## ⚖️ Qué sostiene la evidencia y qué no

Lo mejor establecido es que la mortalidad descendió de manera enorme en los dos últimos siglos, con especial intensidad en la infancia y en las causas infecciosas, y que ese descenso es el origen de la primera fase de la transición demográfica. Igual de firme es que las pandemias de 1918–1920 y de COVID-19 produjeron una mortalidad en exceso de gran magnitud, muy superior a lo que muestran las defunciones atribuidas directamente. Y es seguro también que la línea de base, la ventana y la cobertura afectan materialmente cualquier estimación de exceso: una cifra histórica de muertos por una epidemia que no dice esas tres cosas no puede compararse con otra.

Con una confianza más moderada se sostienen las estimaciones provinciales y nacionales de episodios como la gripe en Chile. Se hicieron con métodos apropiados sobre registros de calidad desigual, de modo que el orden de magnitud merece bastante confianza y las diferencias finas entre provincias, bastante menos. Con la misma cautela se afirma que la intervención sanitaria pública contribuyó de manera sustantiva al descenso de la mortalidad urbana e infecciosa: la evidencia es amplia, aunque saneamiento, ingreso, educación y capacidad administrativa crecieron juntos en muchos lugares y es difícil separarlos.

Lo que sigue en disputa es el peso relativo de la nutrición, el ingreso, la salud pública, la medicina y los cambios en los propios agentes infecciosos a lo largo del descenso, con respuestas distintas según el período, la enfermedad y la región. Se discute además si el esquema de etapas de Omran describe bien trayectorias fuera de Europa occidental, donde en muchos países han convivido durante décadas cargas altas de enfermedad infecciosa y crónica. Y la evidencia sobre efectos políticos generales de las epidemias es débil o mixta: hay casos convincentes de cambios institucionales y casos de continuidad, y como se estudian sobre todo los episodios famosos, el balance parece más favorable a los cambios de lo que quizá sea.

Lo que no se puede concluir es que la mortalidad en exceso mida la letalidad de un patógeno; que un barrio con más muertos fuera necesariamente más pobre; que la tasa bruta de mortalidad compare la salud de dos poblaciones; ni que de un modelo poblacional se deriven recomendaciones clínicas para personas. Esta clase trata de inferencia histórica y demográfica, y nada en ella es consejo médico.

## 🌎 Desde Chile y América Latina

América Latina obliga a empezar la historia epidemiológica antes del registro. El derrumbe de la población indígena tras la invasión europea combinó epidemias de agentes introducidos con guerra, trabajo forzado, desplazamiento, hambre y destrucción de formas de vida. Su magnitud es objeto de estimaciones muy dispares, según se trate la población inicial, que no fue contada. Presentarlo como un fenómeno solo microbiano borra la parte de la mortalidad que pasó por decisiones humanas, es decir, por los eslabones de susceptibilidad y respuesta del diagrama. Los problemas de reconstrucción demográfica andina se tratan en [B02](../B02-fuentes-historia-y-datos/README.md) y [C093](../B11-historia-comparada-america-latina-y-chile/C093-mesoamerica-y-los-andes-antes-de-la-conquista.md).

En el Chile republicano, las grandes crisis epidémicas fueron también episodios de construcción y de disputa estatal. El cólera de 1886–1888 motivó cordones sanitarios, juntas y polémicas sobre su eficacia y sobre a quién recaían sus costos; la viruela sostuvo una larga discusión sobre vacunación obligatoria; y la mortalidad infantil fue uno de los argumentos centrales de médicos, organizaciones obreras y reformadores en torno a la cuestión social. La historia de Santiago que ofrece De Ramón permite situar esas crisis en la geografía de conventillos, acequias y arrabales (De Ramón, 1992), y el estudio de Romero muestra cómo la élite asoció enfermedad, pobreza y amenaza moral (Romero, 1997). Esa asociación está inscrita en las fuentes sanitarias: un informe higienista es evidencia sobre muertes y es, a la vez, evidencia sobre la mirada de quien lo escribió.

Para quien quiera trabajar con datos chilenos, el registro civil desde 1885 y los anuarios estadísticos hacen posibles series de defunciones por provincia, y el estudio de Chowell y colaboradores es un modelo de lo que puede hacerse con ellas. Tres precauciones locales: reconstruir los límites provinciales antes de calcular tasas; verificar si las defunciones están asignadas por lugar de ocurrencia, por los hospitales; y recordar que Chile es también un país de terremotos, de modo que una línea de base puede contener desastres de otra naturaleza, tema de [C115](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md).

## 🛠️ Taller y ejercicios

**Taller: la cifra y su abanico.** Consigue o construye una serie mensual de defunciones de una localidad en torno a un episodio de crisis; si usas datos inventados, rotúlalos como ficticios. El producto es una nota de dos páginas con: ventana de crisis fijada con información externa a la serie; tres líneas de base alternativas y el exceso que produce cada una; un ajuste por población; un escenario de subregistro diferencial; un gráfico o tabla con el abanico completo; y una frase final que comunique la magnitud sin esconder el rango. Agrega a la ficha demográfica de [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) un apartado sobre la mayor crisis de mortalidad conocida entre sus dos fechas censales, o la constancia de que no pudiste documentarla. Si lo haces con otras personas, que cada una construya su línea de base por separado y comparen después cuánto difieren los excesos.

**Ejercicio 1 (básico).** En una villa ficticia se esperaban 40, 42 y 45 defunciones en tres meses y se observaron 70, 95 y 58. En los dos meses siguientes se esperaban 41 y 39 y se observaron 33 y 35. Calcula exceso bruto, déficit posterior y exceso neto.

<details>
<summary>Solución</summary>

Exceso bruto: $(70-40)+(95-42)+(58-45)=30+53+13=96$. Déficit posterior: $(33-41)+(35-39)=-12$. Exceso neto, atribuyendo todo el déficit a desplazamiento: 84. La atribución es un supuesto: con dos meses y déficits de este tamaño, parte podría ser variación ordinaria.

</details>

**Ejercicio 2 (básico-intermedio).** La población A tiene 80 % de personas jóvenes con tasa de mortalidad de 10 por mil y 20 % de mayores con tasa de 60 por mil. La población B tiene 50 % de jóvenes con tasa de 8 por mil y 50 % de mayores con tasa de 50 por mil. Calcula las tasas brutas y las estandarizadas con una referencia de 65 % de jóvenes y 35 % de mayores. ¿Cuál es más sana?

<details>
<summary>Solución</summary>

Brutas: $T_A=0{,}8\cdot10+0{,}2\cdot60=20$ por mil y $T_B=0{,}5\cdot8+0{,}5\cdot50=29$ por mil. Estandarizadas: $A=0{,}65\cdot10+0{,}35\cdot60=27{,}5$ y $B=0{,}65\cdot8+0{,}35\cdot50=22{,}7$. B tiene menor riesgo de morir en *ambos* grupos de edad y una tasa bruta 45 % mayor, únicamente porque es más vieja. B es la de menor mortalidad.

</details>

**Ejercicio 3 (intermedio).** Aplica la descomposición de Kitagawa a las poblaciones del ejercicio anterior, tomando A como población 1 y B como población 2. Verifica que los dos componentes suman la diferencia de tasas brutas.

<details>
<summary>Solución</summary>

Componente de composición: $(0{,}5-0{,}8)\cdot\frac{10+8}{2}+(0{,}5-0{,}2)\cdot\frac{60+50}{2}=-0{,}3\cdot9+0{,}3\cdot55=13{,}8$.

Componente de tasas: $(8-10)\cdot\frac{0{,}8+0{,}5}{2}+(50-60)\cdot\frac{0{,}2+0{,}5}{2}=-2\cdot0{,}65-10\cdot0{,}35=-4{,}8$.

Suma: $13{,}8-4{,}8=9$ por mil, igual a $29-20$. La composición elevaría la tasa de B en 13,8 puntos y sus menores riesgos la reducen en 4,8. Los componentes tienen signos opuestos, que es precisamente el caso en que la tasa bruta engaña.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un historiador compara veinte provincias ficticias y encuentra que las que tuvieron mayor exceso de mortalidad en una epidemia registraron más huelgas en los cinco años siguientes. Concluye que la epidemia radicalizó a los trabajadores. Propón dos explicaciones rivales, un placebo y un resultado que te haría abandonar su conclusión.

<details>
<summary>Solución</summary>

Rivales: (a) las provincias portuarias y mineras estaban más conectadas, lo que elevaba la exposición, y eran a la vez las que tenían más trabajadores organizados; (b) la calidad administrativa producía tanto un registro más completo de muertos como un registro más completo de huelgas. Placebo: regresar las huelgas de los cinco años *anteriores* a la epidemia sobre el exceso de mortalidad posterior; si la asociación ya existe, la epidemia no puede haberla causado. Resultado que llevaría a abandonar la conclusión: que la asociación desaparezca al comparar provincias con niveles previos similares de huelgas y conectividad, o que el placebo dé un coeficiente de tamaño parecido.

</details>

**Ejercicio 5 (avanzado).** Deduce cuánto se sesga el exceso estimado cuando la cobertura del registro es $c_0$ en los años de referencia y $c_1$ durante la crisis. Expresa el exceso registrado en función de las muertes esperadas verdaderas $B$ y del exceso verdadero $X$, y encuentra la caída de cobertura que haría *invisible* una crisis con $X=0{,}25B$ si $c_0=0{,}90$.

<details>
<summary>Solución</summary>

Lo registrado durante la crisis es $c_1(B+X)$ y la línea de base registrada es $c_0B$. El exceso medido es

$$
\hat{X}=c_1(B+X)-c_0B=c_1X-(c_0-c_1)B.
$$

Es cero cuando $c_1(B+X)=c_0B$. Con $X=0{,}25B$: $c_1\cdot1{,}25=0{,}90$, así que $c_1=0{,}72$. Una caída de cobertura de 90 % a 72 % haría desaparecer de los libros una crisis que elevó la mortalidad en 25 %. Por eso la ausencia de exceso en una provincia con administración colapsada no es evidencia de que no hubiera crisis.

</details>

## ⚠️ Errores frecuentes

**Contar certificados y llamarlo impacto.** Las defunciones atribuidas a una causa dependen de diagnóstico, categorías e incentivos. Para el impacto total de un episodio la pregunta correcta es el exceso.

**Presentar el exceso sin su línea de base.** El contrafactual es la mitad de la resta. Una estimación que no dice con qué años se construyó lo esperado no es verificable.

**Comparar tasas brutas entre poblaciones de distinta edad.** El error invierte conclusiones con facilidad, como en el ejercicio 2.

**Leer el silencio del registro como salud.** Cero exceso en un lugar donde la crisis destruyó la capacidad de anotar muertos es un dato sobre la oficina.

**Explicar la mortalidad por una vulnerabilidad definida a partir de la mortalidad.** Es circular. La susceptibilidad debe medirse con indicadores anteriores al episodio.

**Naturalizar la muerte.** Hablar de una epidemia como «ajuste» de una población excedente cuela un juicio de valor disfrazado de mecanismo. Quién estaba expuesto, quién podía huir y quién recibió cuidado fueron, en buena medida, resultados de decisiones.

## ✅ Autoevaluación y rúbrica

Alguien te cuenta que en su pueblo «la gripe mató a doscientas personas porque así lo dicen los certificados». Pregúntate qué le dirías y pon a prueba tu respuesta contestando con tus palabras:

1. ¿Por qué la mortalidad en exceso de una epidemia puede ser varias veces mayor que las muertes atribuidas a ella, y por qué puede ser menor?
2. ¿En qué dirección se sesga el exceso si la mortalidad venía descendiendo y se usa el promedio de diez años anteriores?
3. ¿Qué diferencia hay entre exceso bruto y neto, y para qué pregunta sirve cada uno?
4. Construye de memoria un ejemplo de dos poblaciones en que la de menores riesgos por edad tenga mayor tasa bruta.
5. Expón la posición de McKeown y la de Szreter en su versión fuerte, y di qué tipo de dato favorecería a cada una.
6. ¿Por qué una caída de la cobertura registral durante la crisis puede borrar una epidemia de la serie?

La nota del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Ventana | 15 % | Elegida mirando el pico | Fijada con información externa | Reporta una ventana alternativa |
| Línea de base | 30 % | Implícita | Tres alternativas declaradas | Valida contra años normales |
| Población y cobertura | 25 % | Ignoradas | Un ajuste razonado | Escenario de cobertura diferencial |
| Comunicación del rango | 20 % | Una cifra exacta | Rango con supuestos | Rango legible para un público general |
| Lenguaje y alcance | 10 % | Atribuye causas sin diseño | Conclusión proporcionada | Distingue muertes directas e indirectas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La mortalidad en exceso es la diferencia entre las muertes observadas y las esperadas sin la crisis.
> - Lo esperado se construye, y hay que decir con qué años y con qué método.
> - Los certificados por causa dejan fuera parte del impacto.
> - Una población más vieja puede tener más muertes por habitante sin ser menos sana.
> - Que un lugar no registre muertes puede significar que dejó de registrarlas.
>
> **Si te quedas con una sola idea:** para saber cuántas vidas costó una crisis, primero hay que decir qué habría pasado sin ella.
>
> 💡 **Tip:** Ante cualquier cifra de muertes por un episodio, pregunta: ¿comparada con qué?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Chowell, G., Simonsen, L., Flores, J., et al. (2014). *Death patterns during the 1918 influenza pandemic in Chile*. Emerging Infectious Diseases. — Estudio central del caso de apertura. Leer primero cómo se construye la línea de base y después la tabla provincial, preguntando qué variación podría ser de registro.
- Serfling, R. E. (1963). *Methods for current statistical analysis of excess pneumonia-influenza deaths*. Public Health Reports. — Formulación clásica de la línea de base estacional. Leer con la pregunta de qué supone sobre los años sin epidemia.
- Murray, C. J. L., Lopez, A. D., Chin, B., et al. (2006). *Estimation of potential global pandemic influenza mortality on the basis of vital registry data from the 1918–20 pandemic: a quantitative analysis*. The Lancet. — Uso comparativo de registros vitales de 1918–1920. Leer la selección de poblaciones con datos suficientes.
- Msemburi, W., Karlinsky, A., Knutson, V., et al. (2023). *The WHO estimates of excess mortality associated with the COVID-19 pandemic*. Nature. — Versión contemporánea del mismo problema. Leer cómo se trata a los países sin datos.
- Kitagawa, E. M. (1955). *Components of a difference between two rates*. Journal of the American Statistical Association. — Descomposición de diferencias entre tasas brutas. Leer junto con los ejercicios 2 y 3.
- Preston, S. H., Heuveline, P., Guillot, M. (2001). *Demography: Measuring and Modeling Population Processes*. Blackwell. — Referencia técnica para tasas, estandarización y tablas de vida.
- Omran, A. R. (1971). *The epidemiologic transition: A theory of the epidemiology of population change*. The Milbank Memorial Fund Quarterly. — Formulación original de la transición epidemiológica. Leer preguntando qué trayectorias latinoamericanas encajan mal.
- McKeown, T. (1976). *The Modern Rise of Population*. Edward Arnold. — Argumento del nivel de vida. Leer localizando qué parte se establece con evidencia directa y qué parte por descarte.
- Szreter, S. (1988). *The importance of social intervention in Britain's mortality decline c.1850–1914: A re-interpretation of the role of public health*. Social History of Medicine. — La réplica desde la salud pública. Leer inmediatamente después de McKeown.
- Preston, S. H. (1975). *The changing relation between mortality and level of economic development*. Population Studies. — La curva que se desplaza. Leer preguntando qué puede y qué no puede atribuirse al ingreso.
- Alfani, G., Murphy, T. E. (2017). *Plague and lethal epidemics in the pre-industrial world*. The Journal of Economic History. — Revisión de epidemias preindustriales y de sus fuentes. Útil antes de generalizar desde un episodio.
- Rosenberg, C. E. (1962). *The Cholera Years: The United States in 1832, 1849, and 1866*. University of Chicago Press. — Diseño histórico de episodios sucesivos. Leer comparando cómo cambia la explicación dominante entre epidemias.
- De Ramón, A. (1992). *Santiago de Chile (1541-1991): historia de una sociedad urbana*. MAPFRE. — Contexto urbano de las crisis sanitarias santiaguinas. Leer los capítulos sobre el periodo 1850–1930.
- Romero, L. A. (1997). *¿Qué hacer con los pobres? Elite y sectores populares en Santiago de Chile, 1840-1895*. Sudamericana. — Enfermedad, pobreza y mirada de la élite. Leer preguntando cómo se producen las fuentes higienistas.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C027 · Urbanización y movilidad](../B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C029 · Trabajo, capital humano y empleo →](../B05-demografia-y-condiciones-materiales/C029-trabajo-capital-humano-y-empleo.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
