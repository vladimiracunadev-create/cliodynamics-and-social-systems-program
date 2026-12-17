<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C026 · Estructura por edades](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C028 · Salud, epidemias y shocks →](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
<!-- /nav -->

# C027 · Urbanización y movilidad

> **Bloque:** [B05 · Demografía y condiciones materiales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — el aumento secular de la fracción urbana está bien establecido, pero su descomposición entre migración, crecimiento natural y reclasificación, y sus efectos sobre bienestar y conflicto, dependen de definiciones y de fuentes desiguales.

![Mapa esquemático de una provincia con tres caminos hacia más población urbana: migración, crecimiento natural y reclasificación de un pueblo.](../../assets/diagramas/clases/C027.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué significa que un país «se urbanice». Parece obvio que la gente se fue del campo a la ciudad, pero el porcentaje urbano puede subir sin que nadie se mueva: porque en la ciudad crecen más, o porque alguien cambió la definición de ciudad.
>
> **Piénsalo así.** Es como decir que en tu casa ahora hay más adultos. Puede que haya llegado un tío a vivir, pero también puede ser que tu hijo cumplió dieciocho. Nadie se mudó: cambió de categoría.
>
> **Al terminar vas a poder** descomponer un aumento de la población urbana en sus causas posibles y revisar si dos cifras urbanas se pueden comparar.
<!-- /intro -->

## 🏛️ Caso de apertura

Santiago tenía [unos 115.000 habitantes en 1865](https://es.wikipedia.org/wiki/Historia_de_Santiago_de_Chile); hacia 1875, en un [país de poco más de dos millones](https://es.wikipedia.org/wiki/Censo_chileno_de_1875), era probablemente una ciudad del orden de 150.000 (orden de magnitud, sin cifra censal cotejada). En [1907 superaba los 300.000](https://es.wikipedia.org/wiki/Censo_chileno_de_1907); hacia 1930, entre el [medio millón de 1920](https://es.wikipedia.org/wiki/Historia_de_Santiago_de_Chile) y el [casi millón de 1940](https://www.memoriachilena.gob.cl/602/w3-article-3414.html), su orden de magnitud eran los 700.000, y la región que hoy la contiene reúne alrededor de cuatro de cada diez habitantes de Chile. En paralelo, la fracción urbana nacional pasó de aproximadamente la mitad o algo menos hacia 1920 a alrededor de 60 % a mediados de siglo, unos tres cuartos hacia 1970 y cerca de 88 % en el censo de 2017. Todas estas cifras son aproximadas y dependen del perímetro de ciudad y de la definición censal empleados.

La historiografía ha descrito con detalle la primera parte de ese proceso. Armando de Ramón reconstruye la formación de Santiago como sociedad urbana desde la fundación colonial hasta fines del siglo XX, con atención a los arrabales, la propiedad del suelo y la segregación (De Ramón, 1992). Luis Alberto Romero estudia a los sectores populares santiaguinos entre 1840 y 1895 y la manera en que la élite pasó de verlos como un paisaje conocido a percibirlos como un problema de orden, higiene y moral (Romero, 1997). La «cuestión social» chilena de fines de siglo tiene en esa ciudad uno de sus escenarios principales.

Ahora supón que lees lo siguiente en un manuscrito: «Entre 1930 y 1970 la proporción urbana chilena subió unos veinticinco puntos porcentuales, lo que demuestra un éxodo rural masivo que desbordó la capacidad del Estado y explica la radicalización política del periodo». La frase contiene cuatro afirmaciones encadenadas. Que la proporción subió: razonablemente seguro, sujeto a definiciones. Que la causa fue un éxodo rural: posible en parte, pero en esas décadas las ciudades tenían además un crecimiento natural muy alto, porque su mortalidad caía y su fecundidad seguía elevada. Que ese movimiento desbordó la capacidad estatal: exige una medida de capacidad y de demanda, no solo de población. Que el desborde explica la radicalización: exige una comparación con ciudades o periodos de presión similar y política distinta.

Antes de seguir, anota qué tabla pedirías para evaluar la segunda afirmación, que es la única estrictamente demográfica. Si tu respuesta incluye nacimientos y defunciones urbanos, población de las localidades que cruzaron el umbral entre ambos censos y alguna fuente sobre lugar de nacimiento de los residentes, ya tienes el programa de esta clase.

## 🎯 Propósito

Pocas series históricas parecen tan fáciles de leer como la proporción de gente que vive en ciudades. Sube, y el relato se escribe solo: la gente dejó el campo, llegó a la ciudad, se hacinó en barrios precarios, se organizó y presionó al sistema político. Pero cada verbo de esa cadena es una afirmación distinta, y la serie de urbanización no demuestra ninguno. La fracción urbana puede subir sin que nadie se mueva de casa: basta con que los urbanos tengan más hijos que sobreviven que los rurales, o que un manual censal declare urbano un pueblo que antes no lo era.

Así que el manuscrito de tu caso de apertura necesita otra cosa antes de hablar de éxodo rural: separar el cambio urbano en sus piezas. Una parte es **crecimiento natural** dentro de las ciudades, otra es **migración** y otra es pura **reclasificación**, o sea, vocabulario administrativo. Sin esa descomposición, las frases sobre «éxodo», «macrocefalia» o «crisis urbana» descansan sobre un cociente cuyo numerador cambió de significado sin avisar. Tendrás que decidir también si la definición de «urbano» aguanta la comparación que quieres hacer.

El caso del bloque pone el material sobre la mesa. En la transición demográfica chilena el país pasó de ser mayoritariamente rural a tener cerca de nueve de cada diez habitantes en localidades urbanas, con una concentración excepcional en Santiago, y ese proceso se cruzó con la caída de la mortalidad de [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) y con los cambios de edades de [C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md). Al terminar, con dos censos en la mano podrás decir qué parte del cambio es movimiento de personas, qué parte es reproducción y qué parte es cambio de etiqueta. Así queda preparada la discusión sobre epidemias ([C028](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md)), trabajo ([C029](../B05-demografia-y-condiciones-materiales/C029-trabajo-capital-humano-y-empleo.md)) y migración ([C030](../B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md)).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular** la fracción urbana, el cambio en puntos porcentuales y la tasa de urbanización, sin confundirlos.
2. **Descomponer** el crecimiento de una población urbana en crecimiento natural, reclasificación y saldo migratorio residual.
3. **Recalcular** una serie de urbanización bajo definición constante y bajo umbrales alternativos.
4. **Distinguir** urbanización (proporción), crecimiento urbano (número) y primacía (concentración en la ciudad mayor).
5. **Presentar** el debate sobre la mortalidad urbana excesiva y su relación con la necesidad de inmigración.
6. **Comparar** explicaciones de empuje rural, atracción urbana e incremento natural urbano, y decir qué evidencia discrimina entre ellas.
7. **Redactar** una conclusión urbana que declare definición, territorio y método de atribución.

**Prerrequisitos:** demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)), estructura por edades ([C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)), territorios, mapas y fronteras ([C011](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md)) y desigualdad y concentración ([C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md)). Es útil haber visto leyes de potencia y escalamiento ([C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md)).

## 🧩 Conceptos clave

**Fracción urbana.** Es la parte de la población total que vive en localidades que el censo llama urbanas. Se calcula como $U_t=P^{u}_t/P_t$, y para que sirva hay que declarar con qué definición de urbano, en qué territorio y en qué fecha. Con ella se cometen errores de comparación fáciles: un país que llama urbana a toda localidad de 2.000 habitantes no está necesariamente más urbanizado que otro que exige 20.000; simplemente cuenta distinto.

**Definición de urbano.** Es la regla que decide qué localidades entran en la categoría. Puede mirar el tamaño, la densidad, cuánta gente trabaja fuera de la agricultura, si hay funciones administrativas, si las casas forman una mancha continua, o combinaciones de eso. Una buena definición se reconoce porque, dándole la lista de localidades con sus atributos, cualquiera reproduce la clasificación publicada. La respuesta «urbano es lo que el censo llama urbano» sirve para citar una cifra, no para comparar censos cuyos manuales cambiaron.

**Reclasificación.** Es el aumento (o la disminución) de la población urbana que ocurre porque una localidad cambia de categoría, aunque nadie se haya movido. Un pueblo de 1.900 habitantes que en el siguiente censo llega a 2.100 y cruza el umbral suma de golpe 2.100 «urbanos» sin que haya llegado un solo migrante. Se mide con la población final de las unidades que eran rurales al comienzo y pasaron a urbanas, menos la de las que hicieron el camino contrario. El error típico es contar como inmigrantes de la capital a los habitantes de un pueblo que el municipio capitalino se anexó.

**Crecimiento natural urbano.** Son los nacimientos menos las defunciones de la gente que reside en áreas urbanas. La palabra clave es *reside*: los eventos tienen que asignarse al lugar de residencia habitual y no al lugar donde ocurrieron. Si cuentas en la ciudad los partos de mujeres rurales que viajaron a la maternidad urbana, el crecimiento natural urbano sube de manera artificial y la migración que calculas por residuo baja.

**Primacía.** Mide cuánto domina la ciudad mayor al resto del sistema de ciudades. Se puede expresar como la razón entre la población de la primera ciudad y la de la segunda, o entre la primera y la suma de las tres siguientes, con perímetros comparables. Que la capital gane habitantes no prueba que la primacía crezca: si todas las ciudades crecen al mismo ritmo, la capital suma gente y su peso relativo no cambia.

**Movilidad.** Son todos los desplazamientos de personas, que pueden ser diarios, estacionales, circulares o definitivos. Para estudiarla hay que fijar qué distancia y cuánto tiempo fuera de casa cuentan como movimiento. Una pregunta censal sobre dónde vivía la persona en una sola fecha la mide mal: los peones que alternaban cosecha, obra pública y mina aparecen donde estaban ese día y el circuito entero se pierde.

## 📖 Desarrollo

### Origen intelectual: la ciudad como problema y como motor

Dos tradiciones han pensado la urbanización histórica. La primera la trata como **motor**. En un ensayo influyente, E. A. Wrigley propuso que el crecimiento de Londres entre 1650 y 1750 transformó a la sociedad inglesa entera: generó demanda de alimentos y combustible, estimuló el transporte y la agricultura comercial, y expuso a una fracción apreciable de la población, que pasaba alguna parte de su vida allí, a otras pautas de consumo y de trabajo (Wrigley, 1967). Jan de Vries dio a esa intuición una base comparativa, con una base de datos de ciudades europeas de 10.000 o más habitantes entre 1500 y 1800 que permite estudiar sistemas urbanos y no solo ciudades célebres (De Vries, 1984).

La segunda tradición la trata como **problema**: hacinamiento, enfermedad, desarraigo, desorden. Es la mirada de higienistas, filántropos, policías y buena parte de la prensa del siglo XIX, y produjo una masa enorme de fuentes. Esa abundancia tiene un sesgo: se escribió más sobre los barrios que asustaban y sobre los momentos de crisis. Un historiador que mida la conflictividad urbana con fuentes generadas por el temor a la ciudad encontrará que la ciudad es conflictiva.

Kingsley Davis, escribiendo a mediados de la década de 1960, unió ambas preocupaciones con una precisión analítica que sigue siendo útil: distinguió entre urbanización, que es un cambio en la proporción y tiene un techo, y crecimiento de las ciudades, que es un cambio en el número y puede continuar indefinidamente. Y observó que en los países pobres de su época el crecimiento urbano se alimentaba en gran medida del incremento natural de la población (Davis, 1965). Esa distinción organiza el resto de la clase.

### Mecanismo: tres maneras de volverse urbano

Escribamos la población urbana en dos fechas. Su cambio se descompone en

$$
P^{u}_{t+n}-P^{u}_t = N^{u}+R+M^{u},
$$

donde $N^u$ es el crecimiento natural urbano, $R$ la reclasificación neta y $M^u$ el saldo migratorio neto hacia áreas urbanas, ya sea desde el campo o desde el extranjero. Es la ecuación compensadora de [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) con un término adicional para el cambio de fronteras de la categoría. Los tres términos suenan parecido y responden a causas muy distintas, que el diagrama separa: lo que ocurre dentro de las ciudades (nacer y morir), lo que ocurre entre el campo y la ciudad (mudarse) y lo que ocurre en los papeles (cambiar de categoría).

```mermaid
flowchart TD
    A["Sube la población urbana"] --> B["Crecimiento natural urbano"]
    A --> C["Saldo migratorio hacia ciudades"]
    A --> D["Reclasificación de localidades"]
    B --> E["Caída de la mortalidad urbana"]
    B --> F["Fecundidad urbana sostenida"]
    C --> G["Empuje rural: tierra, salarios, violencia"]
    C --> H["Atracción urbana: empleo, servicios, redes"]
    D --> I["Cruce del umbral de tamaño"]
    D --> J["Cambio de definición censal"]
    D --> K["Anexión administrativa"]
    E --> L{"La fracción urbana sube solo si la población urbana crece más que la total"}
    G --> L
    H --> L
    I --> L
```

El rombo final recuerda algo que se olvida con facilidad. Para que suba la *fracción* urbana, la población urbana debe crecer más deprisa que la total. Un crecimiento natural urbano igual al rural hace crecer las ciudades sin urbanizar el país. Por eso hay dos descomposiciones legítimas y distintas: la del aumento del número de urbanos y la del aumento de la proporción. Con las mismas cifras puedes escribir «la mitad del crecimiento urbano fue incremento natural» y también «casi toda la urbanización fue migración y reclasificación», y ninguna contradice a la otra: una habla del número de urbanos y la otra de su proporción.

Remi Jedwab, Luc Christiaensen y Marina Gindelsky han insistido en este punto para los países en desarrollo del siglo XX: junto al empuje rural y la atracción urbana proponen un «empuje urbano» endógeno, en que ciudades con alto incremento natural crecen por sí mismas, con consecuencias de congestión diferentes de las que tendría un crecimiento tirado por el empleo (Jedwab, Christiaensen y Gindelsky, 2017). Es un buen ejemplo de cómo la descomposición contable cambia la teoría.

### Medición: umbrales, perímetros y fuentes

La primera decisión es el **umbral**. De Vries trabaja con 10.000 habitantes; otros historiadores usan 5.000; muchos censos latinoamericanos han combinado tamaños menores con criterios de servicios o de funciones administrativas. Con umbral fijo aparece un artefacto conocido. Imagina que todos los pueblos de un país crecen un 2 % al año, de manera pareja: ninguno se vuelve más importante que otro, pero poco a poco van cruzando la línea de los 2.000 habitantes y la fracción urbana sube, aunque el orden entre asentamientos no haya cambiado en nada. La práctica en código lo mostrará.

La segunda es el **perímetro**. «Santiago» puede ser la comuna histórica, el conjunto de comunas contiguas edificadas, la provincia o la región metropolitana. Una serie que empiece con una definición y termine con otra atribuirá a la ciudad el crecimiento del mapa. Las soluciones habituales son reconstruir hacia atrás con el perímetro final, reconstruir hacia adelante con el inicial o trabajar con un perímetro funcional en cada fecha. Ninguna es neutral: la primera incluye como santiaguinos a campesinos de 1875, y la segunda deja fuera a la mayor parte de la ciudad de 2017.

La tercera es la **fuente sobre movimiento**. El saldo residual (lo que sobra al restar) hereda todos los errores de los otros términos, por las razones vistas en [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md). La alternativa es la pregunta censal sobre lugar de nacimiento o sobre residencia cinco años antes, que observa stocks de personas nacidas en otro lugar. Esa fuente tiene sus propios límites: no ve a quien llegó y murió, a quien llegó y volvió, ni a quien se movió varias veces entre censos.

La cuarta es la **asignación de eventos vitales**. Las defunciones en hospitales urbanos de personas residentes fuera de la ciudad pueden elevar de manera apreciable la mortalidad urbana registrada. Los nacimientos en maternidades tienen el efecto análogo. Antes de calcular crecimiento natural urbano hay que saber si el registro civil anotaba por ocurrencia o por residencia en ese periodo.

### Variantes: el debate sobre la mortalidad urbana

Uno de los debates más instructivos de la demografía urbana histórica trata de una afirmación que parece puramente contable. Para muchas ciudades europeas preindustriales, los registros muestran más entierros que bautismos durante periodos prolongados. La interpretación clásica es que esas ciudades eran sumideros demográficos: el hacinamiento, el agua contaminada y el contacto con el comercio elevaban la mortalidad de tal modo que la población urbana solo podía mantenerse o crecer con inmigración continua desde el campo.

Allan Sharlin propuso una lectura rival, que conviene conocer en su versión más fuerte. El déficit natural, argumentó, podría ser en gran parte un efecto de composición producido por los propios migrantes: sirvientes, aprendices y jornaleros llegaban solteros, a menudo con restricciones para casarse, de modo que aportaban defunciones a la ciudad y muy pocos nacimientos. La población establecida y casada podía reproducirse con normalidad, y el déficit agregado sería consecuencia de la migración en vez de su causa (Sharlin, 1978).

El intercambio es valioso porque las dos hipótesis producen el mismo agregado —más muertes que nacimientos, más inmigración— con flechas causales opuestas. Para decidir hay que desagregar los datos, es decir, calcular las tasas por separado según edad, estado civil y condición de residencia. Buena parte de los trabajos posteriores encontró que la mortalidad urbana de la infancia era efectivamente alta, lo que da sustento a la interpretación clásica, sin que ello elimine el componente de composición. La lección general es que una diferencia entre tasas brutas de dos poblaciones con composiciones distintas no informa sobre riesgos hasta que se descompone, asunto al que volveremos en [C028](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md).

### Frontera: movilidad, escala y política

Wilbur Zelinsky propuso, en paralelo a la transición demográfica, una transición de la movilidad: a medida que las sociedades se modernizan cambiaría la mezcla de desplazamientos, con un auge de la migración del campo a la ciudad en la fase de crecimiento y un peso posterior de la movilidad entre ciudades y de la circulación cotidiana (Zelinsky, 1971). Como la teoría de la transición demográfica, es más sólida como inventario de regularidades que como secuencia obligada. En América Latina, la movilidad circular de trabajadores fue masiva mucho antes de la urbanización del siglo XX.

El modelo económico que dominó la discusión sobre migración a ciudades es el de Harris y Todaro: las personas se desplazan comparando el ingreso rural con el ingreso urbano *esperado*, es decir, el salario urbano multiplicado por la probabilidad de conseguir empleo (un sueldo alto que solo consigue uno de cada cuatro vale, para quien decide, la cuarta parte). De ahí se sigue un resultado incómodo: crear empleos urbanos bien pagados puede aumentar el desempleo urbano, porque atrae a más personas que puestos crea (Harris y Todaro, 1970). Sea o no correcto en un caso dado, el modelo enseña que la coexistencia de inmigración y desempleo no prueba irracionalidad de los migrantes.

Para la cliodinámica, la urbanización entra sobre todo por dos vías. La primera es la capacidad de movilización: personas concentradas pueden coordinarse a menor costo, argumento que reaparece en la teoría estructural-demográfica ([B08](../B08-teoria-estructural-demografica/README.md)) y en los modelos de redes y difusión de [C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md). La segunda es la relación entre tamaño urbano y magnitudes que escalan con él, que [C075](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md) trata formalmente. En ambas, la variable relevante rara vez es la fracción urbana nacional. Para que haya coordinación importa el tamaño y la densidad de ciudades concretas, su distancia a la sede del poder y la existencia de organizaciones. Usar $U_t$ como sustituto de todo eso es cómodo, y es un mal indicador.

## 🧮 Ejemplo trabajado

![Cascada de la fracción urbana de Los Copihues: de 40,0 % sube 7,6 puntos con definición constante y 4,1 por reclasificación hasta 51,7 %.](../../assets/diagramas/clases/C027-ejemplo.svg)

Consideremos una provincia **ficticia**, Los Copihues, observada en dos censos separados por diez años. Todas las cifras son inventadas.

| Magnitud (ficticia) | Censo inicial | Censo final |
|---|---|---|
| Población total | 250.000 | 290.000 |
| Población urbana publicada | 100.000 | 150.000 |
| Nacimientos menos defunciones urbanos del decenio | — | 15.000 |
| Población final de localidades que pasaron de rurales a urbanas | — | 12.000 |

**Paso 1. Describir.** La fracción urbana pasa de $100/250=40{,}0\,\%$ a $150/290\approx 51{,}7\,\%$: un aumento de 11,7 puntos porcentuales. La población urbana crece 50 % y la total 16 %. Son tres frases distintas y solo la primera se refiere a urbanización en sentido estricto.

**Paso 2. Descomponer el aumento del número de urbanos.** El aumento es de 50.000 personas. Conocemos dos términos y obtenemos el tercero por residuo:

$$
M^u=50\,000-15\,000-12\,000=23\,000.
$$

El incremento natural explica 30 % del crecimiento urbano, la reclasificación 24 % y el saldo migratorio residual 46 %. Un titular de «éxodo rural» sería aplicable, a lo sumo, a menos de la mitad.

**Paso 3. Recalcular con definición constante.** Si excluimos las localidades reclasificadas, la población urbana final con la definición inicial es $150\,000-12\,000=138\,000$, y la fracción

$$
U'=\frac{138\,000}{290\,000}\approx 47{,}6\,\%.
$$

A definición constante, la urbanización fue de 7,6 puntos. De los 11,7 puntos publicados, 4,1 —alrededor de un tercio— se deben a que la categoría se ensanchó.

**Paso 4. Construir el contrafactual sin migración.** ¿Cuánto se habría urbanizado la provincia solo con crecimiento natural, a definición constante? La población urbana habría llegado a $100\,000+15\,000=115\,000$. Para el denominador hay que decidir qué habría pasado con los migrantes; suponemos que todos venían del campo de la misma provincia, de modo que la población total no cambia. Entonces

$$
U''=\frac{115\,000}{290\,000}\approx 39{,}7\,\%.
$$

El incremento natural urbano, por sí solo, habría dejado la fracción urbana prácticamente donde estaba (40,0 %), porque el crecimiento natural urbano de 15 % fue ligeramente inferior al crecimiento total de 16 %. Este es el resultado que suele sorprender: **30 % del crecimiento urbano fue natural y, sin embargo, ese componente no aportó nada a la urbanización**.

**Paso 5. Probar la sensibilidad al residuo.** Supón que el 30 % de los nacimientos anotados en la ciudad corresponde a madres rurales que parieron en el hospital, y que eso infló el crecimiento natural urbano en 6.000 personas. El crecimiento natural corregido es 9.000 y el saldo migratorio residual sube de 23.000 a 29.000, de 46 % a 58 % del crecimiento urbano. Un detalle de práctica registral movió doce puntos la participación atribuida a la migración.

**Paso 6. Probar el supuesto sobre el origen.** En el paso 4 supusimos migrantes de la misma provincia. Si los 23.000 hubieran llegado desde fuera, sin ellos la población total final sería 267.000 y el contrafactual sería $115\,000/267\,000\approx 43{,}1\,\%$. La conclusión sobre cuánto urbanizó la migración depende de dónde venían los migrantes, algo que el residuo no dice y que la pregunta censal por lugar de nacimiento sí podría informar.

**Paso 7. Redactar.** «La fracción urbana publicada de Los Copihues subió de 40,0 % a 51,7 %. A definición constante, el aumento fue de 7,6 puntos. Del aumento de 50.000 residentes urbanos, 15.000 corresponden a incremento natural registrado, 12.000 a reclasificación y 23.000 a un residuo compatible con migración neta, sensible a la asignación de nacimientos hospitalarios. No disponemos de evidencia directa sobre el origen de los migrantes».

## 💻 Práctica en código

El programa construye un sistema **sintético** de 400 localidades cuyos tamaños iniciales son muy desiguales, y hace crecer a todas exactamente a la misma tasa durante cuarenta años. No hay migración, no hay diferencias de fecundidad, no hay ciudades que atraigan a nadie. Después mide la fracción urbana con tres umbrales, con umbral móvil y con definición congelada.

```python
import random

rng = random.Random(27)
inicial = sorted((int(300 * rng.paretovariate(1.05)) for _ in range(400)), reverse=True)
inicial = [min(p, 400_000) for p in inicial]
TASA, ANIOS = 0.018, 40
factor = (1 + TASA) ** ANIOS
final = [p * factor for p in inicial]

def urbana_pct(pob, umbral):
    return 100 * sum(p for p in pob if p >= umbral) / sum(pob)

print(f"Todas las localidades crecen {100*TASA:.1f} % anual; factor {factor:.2f}")
print("umbral   inicial   final   cambio (pp)")
for u in (2_000, 5_000, 20_000):
    a, b = urbana_pct(inicial, u), urbana_pct(final, u)
    print(f"{u:6d}   {a:6.1f}   {b:6.1f}   {b-a:+7.1f}")

u = 5_000
a = urbana_pct(inicial, u)
movil = urbana_pct(final, u * factor)
urbanas = [i for i, p in enumerate(inicial) if p >= u]
congelada = 100 * sum(final[i] for i in urbanas) / sum(final)
print(f"umbral movil (5.000 x factor): {movil:6.1f}   cambio {movil-a:+6.1f} pp")
print(f"definicion congelada:          {congelada:6.1f}   cambio {congelada-a:+6.1f} pp")

orden_i = sorted(inicial, reverse=True)
orden_f = sorted(final, reverse=True)
print(f"primacia inicial {orden_i[0]/orden_i[1]:.3f}   final {orden_f[0]/orden_f[1]:.3f}")
```

La primera tabla muestra urbanización positiva con los tres umbrales, en magnitudes distintas. Sin embargo, en este mundo no ha ocurrido nada que un historiador querría llamar urbanización: cada localidad conserva exactamente su participación en la población total. Todo el aumento es reclasificación automática, producida por localidades que cruzan una línea fija al crecer.

Las dos líneas siguientes muestran las correcciones. Con un umbral que se desplaza al ritmo de la población general, el cambio es cero. Con la definición congelada —las mismas localidades que eran urbanas al comienzo— el cambio también es cero. En el mundo real ambas correcciones divergen, porque las tasas de crecimiento difieren entre localidades, y la elección entre ellas es sustantiva: el umbral móvil pregunta por la concentración relativa y la definición congelada pregunta por el destino de un conjunto fijo de lugares.

La última línea muestra que la primacía es invariante a un crecimiento proporcional. La ciudad mayor multiplicó su población por el mismo factor que todas las demás, ganó muchísimos más habitantes en términos absolutos y la razón entre primera y segunda no se movió.

Como extensión, haz que las diez localidades mayores crezcan a 2,6 % anual y el resto a 1,4 %. Recalcula las cuatro medidas y decide cuál de ellas describe mejor la frase «el país se concentró». Después introduce un cambio de definición en el año 20, de 5.000 a 2.000 habitantes, y observa qué clase de quiebre produce en la serie.

## ⚖️ Qué sostiene la evidencia y qué no

Hay una parte que no se discute: la proporción de población urbana aumentó enormemente en los últimos dos siglos, en el mundo y en Chile, por cualquier definición razonable. La distancia entre un país donde la mayoría trabaja la tierra y uno donde cerca de nueve de cada diez personas viven en localidades urbanas no es un artefacto de umbrales. Y es igual de firme, porque se puede demostrar, que la magnitud medida depende de la definición y que una parte del cambio registrado en cualquier período puede ser reclasificación, como mostró la práctica.

Con algo menos de firmeza se sostienen dos cosas. La primera, que el crecimiento natural urbano fue un componente importante del crecimiento de las ciudades en muchos países en desarrollo durante el siglo XX, incluida buena parte de América Latina: el argumento tiene apoyo comparativo, pero cuantificarlo caso por caso depende de la calidad de los eventos vitales urbanos y de cómo se asignaron. La segunda, que las grandes ciudades preindustriales y del siglo XIX tuvieron con frecuencia mortalidad más alta que su entorno rural, en particular infantil, aunque esa penalización varió mucho entre lugares y se redujo o se invirtió con el saneamiento.

Lo que sigue discutiéndose es *por qué* esas ciudades tenían tanta mortalidad en el agregado, donde compiten el riesgo ambiental y el efecto de composición por migración. Se discute también cuánto pesaron el empuje rural y la atracción urbana en episodios concretos, algo que no puede leerse del saldo migratorio, y qué efecto tiene la primacía sobre el desarrollo, con defensores de signos opuestos: economías de aglomeración por un lado, costos de congestión y captura política por otro.

Lo que estos datos no permiten afirmar es que la urbanización cause por sí misma inestabilidad; que un aumento de la fracción urbana demuestre un éxodo rural; que los migrantes que llegaron a ciudades con desempleo se hayan equivocado; ni que dos países con la misma cifra de urbanización tengan sistemas urbanos parecidos.

De ahí sale un estándar de escritura simple. Toda cifra de urbanización debe ir con su definición; toda comparación en el tiempo, con una versión a definición constante o con una advertencia; y toda atribución a la migración, con la palabra «residuo» cuando lo sea.

## 🌎 Desde Chile y América Latina

América Latina se urbanizó temprano en relación con su nivel de ingreso. Hacia fines del siglo XX su fracción urbana era comparable a la de regiones considerablemente más ricas, con una red marcada por capitales muy dominantes. José Luis Romero ofreció una de las grandes interpretaciones de ese proceso, leyendo la historia regional a través de sucesivos tipos de ciudad —fundacional, hidalga, criolla, patricia, burguesa, masificada— y de las ideas que cada una alojó (Romero, 1976). Su libro es un buen contrapeso al enfoque contable, porque recuerda que «ciudad» nombra también una forma de vida y un proyecto político.

El caso chileno tiene particularidades que conviene tener a la vista. La primera es la existencia de una urbanización minera: oficinas salitreras, campamentos y puertos del norte concentraron población clasificable como urbana, con composición masculina y joven, y muchos de esos lugares se vaciaron cuando cayó la industria. Una serie nacional agregada esconde ciudades que desaparecieron.

La segunda es el papel de la movilidad popular decimonónica. Gabriel Salazar reconstruyó la formación y la crisis de la sociedad popular chilena del siglo XIX siguiendo a labradores, peones y trabajadoras que se desplazaban entre campos, minas, obras y arrabales, y mostró la densidad de políticas estatales y patronales dirigidas a fijar o disciplinar a esa población móvil (Salazar, 1985). Para un demógrafo urbano la consecuencia es directa: una foto censal de «residentes urbanos» captura mal a quienes vivían en circuito.

La tercera es la urbanización por tomas de terreno y poblaciones autoconstruidas a mediados del siglo XX. Allí los habitantes urbanizaron el suelo antes de que el Estado lo reconociera como urbano, de modo que la reclasificación administrativa fue, en parte, el resultado de una lucha política. En esos casos el término $R$ de nuestra ecuación tiene historia propia y actores con nombre.

Para trabajo de archivo, De Ramón ofrece la entrada santiaguina y Luis Alberto Romero la de los sectores populares. Para ciudades regionales conviene empezar por los censos provinciales, las memorias de intendentes y la prensa local, reconstruyendo siempre los límites antes que las series.

## 🛠️ Taller y ejercicios

**Taller: la ciudad en dos definiciones.** Elige una provincia o región chilena, de preferencia la misma de tu ficha demográfica de [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md), y dos censos. Reúne: la fracción urbana publicada en ambas fechas, con la definición de urbano de cada censo copiada de su documentación; la lista de localidades que cambiaron de categoría, o una declaración de que no pudiste reconstruirla; la fracción urbana a definición constante o sus cotas; la descomposición del crecimiento urbano en los tres componentes, con cada término rotulado como observado, supuesto o residual; y un párrafo final de no más de 120 palabras. Para ponerlo a prueba, intenta escribir un titular falso a partir de tus mismos datos; si lo logras sin violar ninguna frase de tu informe, el informe necesita otra advertencia. Si lo haces con otras personas, que sea una de ellas quien intente escribir ese titular.

**Ejercicio 1 (básico).** Un territorio ficticio pasa de 60 % a 70 % de población urbana. Su población total crece de 500.000 a 600.000. ¿Cuántos habitantes urbanos ganó, en qué porcentaje creció la población urbana y en qué porcentaje la rural?

<details>
<summary>Solución</summary>

Urbanos iniciales: 300.000; finales: 420.000. Ganancia: 120.000 personas, un crecimiento de 40 %. Rurales iniciales: 200.000; finales: 180.000, una caída de 10 %. Obsérvese que «subió diez puntos», «los urbanos crecieron 40 %» y «los rurales cayeron 10 %» describen la misma tabla. La caída rural no prueba por sí sola emigración rural: podría deberse a reclasificación de pueblos.

</details>

**Ejercicio 2 (básico-intermedio).** Enumera tres explicaciones distintas de la migración rural-urbana que produzcan el aumento de diez puntos del ejercicio 1, e indica para cada una la fuente que la pondría a prueba.

<details>
<summary>Solución</summary>

Primera, crecimiento natural urbano superior al rural: registro civil con eventos asignados por residencia. Segunda, reclasificación de localidades por cruce de umbral o por cambio de manual: listados de localidades en ambos censos y documentación censal. Tercera, inmigración internacional dirigida a ciudades: pregunta censal por país de nacimiento o registros de entrada. Una cuarta posible es la emigración rural hacia fuera del territorio, que sube la fracción urbana reduciendo el denominador sin que nadie llegue a sus ciudades.

</details>

**Ejercicio 3 (intermedio).** En Los Copihues, supón que se descubre que la reclasificación fue de 20.000 personas y no de 12.000. Recalcula el saldo migratorio residual, la fracción urbana a definición constante y los puntos de urbanización atribuibles al ensanchamiento de la categoría.

<details>
<summary>Solución</summary>

Saldo residual: $50\,000-15\,000-20\,000=15\,000$, es decir, 30 % del crecimiento urbano. Población urbana con definición inicial: 130.000; fracción: $130/290\approx 44{,}8\,\%$. La urbanización a definición constante es de 4,8 puntos y el ensanchamiento de la categoría explica $51{,}7-44{,}8\approx 6{,}9$ puntos, más de la mitad del aumento publicado. Un error de 8.000 personas en un término revierte cuál es la historia principal.

</details>

**Ejercicio 4 (intermedio-avanzado).** En una ciudad preindustrial ficticia viven 8.000 personas de familias establecidas, con natalidad de 38 por mil y mortalidad de 34 por mil, y 2.000 sirvientes y jornaleros solteros inmigrados, con natalidad de 3 por mil y mortalidad de 30 por mil. Calcula las tasas brutas agregadas. ¿Es la ciudad un sumidero?

<details>
<summary>Solución</summary>

Nacimientos: $8\,000\times0{,}038+2\,000\times0{,}003=304+6=310$, o 31 por mil. Defunciones: $8\,000\times0{,}034+2\,000\times0{,}030=272+60=332$, o 33,2 por mil. La ciudad muestra déficit natural de 2,2 por mil aunque su población establecida crece a 4 por mil y los inmigrantes mueren a una tasa *menor* que los establecidos. El déficit agregado es aquí un efecto de composición, en la línea de Sharlin. Con otras cifras de mortalidad de los establecidos (por ejemplo, 42 por mil) la ciudad sería un sumidero en el sentido clásico. El agregado no decide entre ambas.

</details>

**Ejercicio 5 (avanzado).** En el modelo de Harris y Todaro en su forma más simple, la migración se detiene cuando el ingreso rural $w_r$ iguala el ingreso urbano esperado $w_u\cdot E/L_u$, donde $E$ es el empleo urbano y $L_u$ la fuerza de trabajo urbana. Con $w_r=40$, $w_u=100$ y $E=20\,000$ (unidades ficticias), calcula la tasa de desempleo urbano de equilibrio. Después supón que se crean 4.000 empleos urbanos y recalcula el número de desempleados.

<details>
<summary>Solución</summary>

La condición es $40=100\cdot E/L_u$, así que $E/L_u=0{,}4$ y la tasa de desempleo de equilibrio es 60 %. Con $E=20\,000$, $L_u=50\,000$ y hay 30.000 desempleados. Con $E=24\,000$, $L_u=60\,000$ y hay 36.000 desempleados: crear 4.000 empleos aumentó el desempleo en 6.000 personas. La tasa no cambió porque está fijada por el cociente de ingresos. La magnitud es exagerada porque el modelo omite sector informal, costos de migrar y aversión al riesgo; el signo es la lección.

</details>

## ⚠️ Errores frecuentes

**Leer urbanización como migración.** Es el error central. La fracción urbana es un cociente afectado por tres procesos en el numerador y por todos los del denominador.

**Mezclar puntos porcentuales y porcentajes.** Pasar de 40 % a 50 % es subir diez puntos y es subir 25 % la fracción. En textos históricos ambas expresiones se intercambian con frecuencia y alteran la impresión de magnitud.

**Ignorar el cambio de perímetro.** Comparar la población de una comuna en 1875 con la de un área metropolitana en 1970 mide, en buena parte, la expansión del objeto.

**Tomar el umbral del censo como constante de la naturaleza.** Los umbrales son decisiones administrativas fechadas. Antes de unir dos puntos de una serie hay que leer cómo se definió cada uno.

**Confundir crecimiento de la capital con primacía.** La primacía es relativa. Requiere mirar a la segunda ciudad y a las siguientes.

**Creerle el tono a la fuente alarmada.** Los informes de higiene, policía y beneficencia describen a los habitantes pobres desde quienes querían administrarlos. Los necesitas, porque casi no hay otras fuentes, pero sus adjetivos («miseria», «inmoralidad») no son datos.

## ✅ Autoevaluación y rúbrica

Un amigo ve que la fracción urbana de su región subió veinte puntos y concluye que «todo el mundo se fue a la ciudad». Para ver si ya puedes ayudarlo, intenta responder con tus propias palabras:

1. ¿Cómo puede subir la fracción urbana de un país en el que nadie ha cambiado de residencia? Da dos maneras.
2. ¿Por qué un componente puede explicar 30 % del crecimiento urbano y 0 % de la urbanización?
3. ¿Qué artefacto produce un umbral fijo en una población que crece, y cuáles son dos correcciones posibles?
4. Expón la hipótesis de Sharlin y di qué desagregación de los datos la pondría a prueba.
5. ¿Por qué la asignación de nacimientos por lugar de ocurrencia sesga la estimación de la migración hacia ciudades, y en qué dirección?
6. Te piden usar la fracción urbana nacional como indicador de capacidad de movilización popular. ¿Qué objetas y qué propones?

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Definiciones | 25 % | No las consigna | Cita la definición de cada censo | Recalcula a definición constante |
| Descomposición | 30 % | Atribuye todo a migración | Tres componentes con unidades | Separa número de proporción |
| Trazabilidad | 20 % | Cifras sueltas | Fuente por cifra | Rotula observado, supuesto y residual |
| Sensibilidad | 15 % | Ninguna | Varía un supuesto | Identifica el supuesto que cambia la historia |
| Redacción | 10 % | Titular causal | Párrafo proporcionado | Resiste el intento de titular falso |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La fracción urbana sube por crecimiento propio, por migración o por reclasificación.
> - Cada censo puede definir «urbano» de otra manera.
> - Urbanización no es sinónimo de éxodo rural.
> - Subir diez puntos porcentuales no es lo mismo que subir diez por ciento.
> - Comparar ciudades cuyos límites cambiaron mide en parte esa expansión.
>
> **Si te quedas con una sola idea:** que haya más gente contada como urbana no prueba que alguien se haya mudado.
>
> 💡 **Tip:** Antes de unir dos puntos de una serie, pregunta cómo definió «urbano» cada censo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- De Vries, J. (1984). *European Urbanization, 1500–1800*. Harvard University Press. — Modelo de estudio cuantitativo de un sistema de ciudades. Leer primero las decisiones sobre umbral y base de datos, preguntando qué deja fuera.
- Wrigley, E. A. (1967). *A simple model of London's importance in changing English society and economy 1650–1750*. Past & Present. — La ciudad como motor. Leer preguntando qué observaciones refutarían el modelo.
- Davis, K. (1965). *The urbanization of the human population*. Scientific American. — Exposición clara de la diferencia entre urbanización y crecimiento urbano. Lectura breve y adecuada para iniciar.
- Sharlin, A. (1978). *Natural decrease in early modern cities: A reconsideration*. Past & Present. — La hipótesis de composición frente a la del sumidero urbano. Leer primero el argumento contable.
- Zelinsky, W. (1971). *The hypothesis of the mobility transition*. Geographical Review. — Propuesta de una transición de las formas de movilidad. Leer preguntando qué movilidades latinoamericanas no encajan.
- Harris, J. R., Todaro, M. P. (1970). *Migration, unemployment and development: A two-sector analysis*. The American Economic Review. — Modelo de ingreso urbano esperado. Leer el planteamiento y contrastarlo con el ejercicio 5.
- Jedwab, R., Christiaensen, L., Gindelsky, M. (2017). *Demography, urbanization and development: Rural push, urban pull and… urban push?*. Journal of Urban Economics. — Incorpora el incremento natural urbano a la explicación. Leer la contabilidad antes que las regresiones.
- De Ramón, A. (1992). *Santiago de Chile (1541-1991): historia de una sociedad urbana*. MAPFRE. — Historia de referencia de la capital chilena. Leer los capítulos del periodo de interés con atención a los perímetros de la ciudad.
- Romero, L. A. (1997). *¿Qué hacer con los pobres? Elite y sectores populares en Santiago de Chile, 1840-1895*. Sudamericana. — Sectores populares y mirada de la élite en la ciudad decimonónica. Leer preguntando quién produjo cada fuente sobre los pobres.
- Romero, J. L. (1976). *Latinoamérica: las ciudades y las ideas*. Siglo XXI. — Interpretación de larga duración de la ciudad latinoamericana. Leer la introducción y el capítulo sobre las ciudades masificadas.
- Salazar, G. (1985). *Labradores, peones y proletarios: formación y crisis de la sociedad popular chilena del siglo XIX*. Ediciones Sur. — Movilidad popular y control estatal en el Chile del siglo XIX. Leer las secciones sobre el peonaje itinerante.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C026 · Estructura por edades](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C028 · Salud, epidemias y shocks →](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
