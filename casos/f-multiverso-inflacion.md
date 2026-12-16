# Caso F · ¿Se asocia la inflación con menos crecimiento? Treinta y seis respuestas

**Etapa:** F, Investigar (B12, B16). **Tiempo estimado:** 3 horas. **Datos:** [deflactor del PIB y PIB per cápita, Banco Mundial](../data/open/README.md). **Código:** [f-multiverso-inflacion.py](f-multiverso-inflacion.py).

[Volver al índice de casos](README.md) · [Volver al programa](../README.md)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un encargo que parece simple: decir si la inflación se asocia con menos crecimiento en América Latina. En vez de hacer un solo análisis, vas a hacer todas las versiones razonables y ver cuánto cambia la respuesta.
>
> **Piénsalo así.** Es como preguntar cuál es el camino más rápido a la pega. Depende de la hora, del día y de si cuentas el tiempo de estacionar. Si reportas solo la combinación que te favorece, ganas la discusión y no informas nada.
>
> **Al terminar vas a poder** declarar tus decisiones de análisis, correr todas las combinaciones y redactar una conclusión que muestre el rango completo.
<!-- /intro -->

## La pregunta

Te encargan una nota de dos páginas: **«¿Se asocia la inflación con menor crecimiento en América Latina?»**. Tienes ocho países y más de sesenta años de datos. Antes de escribir la primera línea de código vas a tener que decidir qué años usar, qué hacer con las hiperinflaciones, qué correlación calcular y si comparar entre países o dentro de cada uno.

La pregunta de investigación real del caso es esta: **¿cuánto de tu respuesta lo ponen los datos y cuánto lo ponen esas decisiones?**

Antes de seguir, escribe la especificación que habrías elegido si te hubieran pedido *una* sola regresión o correlación. Período, tratamiento de extremos, método. Al final vas a buscar dónde cayó.

## Por qué importa

Dos equipos competentes, con los mismos datos, pueden llegar a conclusiones opuestas sin que ninguno cometa un error. Cada análisis recorre un «jardín de senderos que se bifurcan», en la expresión que Andrew Gelman y Eric Loken tomaron de Borges. Una respuesta a ese problema es el **análisis multiverso** (Steegen y coautores, 2016) o la **curva de especificaciones** (Simonsohn, Simmons y Nelson, 2020): declarar el conjunto de decisiones razonables, correrlas todas y reportar la distribución completa.

Es una herramienta de la etapa final porque sirve para las dos cosas que aprendes en ella: hacer una investigación propia y arbitrar las ajenas. Revisa [C067, pregunta, revisión sistemática y protocolo](../curriculum/B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md), [C069, proyecto comparativo y modelos rivales](../curriculum/B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md), [C071, replicación crítica y publicación](../curriculum/B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) y, para ver controversias donde esto fue decisivo, [C116, dioses moralizantes](../curriculum/B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) y [C117, orígenes coloniales del desarrollo](../curriculum/B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md). Los laboratorios correspondientes son [B12](../labs/B12.md) y [B16](../labs/B16.md).

## Los datos y sus límites

Dos archivos:

- `inflacion_deflactor.csv`: variación anual del deflactor del PIB, en porcentaje, 1961-2024, 64 años por país.
- `pib_per_capita.csv`: con él se calcula el crecimiento anual del PIB per cápita.

Unidos dan 512 observaciones país-año. Lo que debes saber de ellas:

- **El deflactor no es el IPC.** Mide precios de todo lo producido, no de la canasta de los hogares. Lo usamos porque su cobertura es larga y completa en esta muestra.
- **La distribución es salvaje.** El máximo es Bolivia en 1985, con más de 12.000 %; Perú en 1990 supera el 6.000 %. Una correlación de Pearson con valores así puede depender de un puñado de filas.
- **Las dos variables comparten ingredientes.** El PIB real se obtiene deflactando el nominal. Un error en el deflactor de un año mueve la inflación hacia un lado y el crecimiento hacia el otro, y puede fabricar por sí solo algo de correlación negativa.
- **Las observaciones no son independientes**: hay persistencia dentro de cada país y choques comunes entre países. Por eso el script no calcula valores p. Serían engañosos.

## El análisis, paso a paso

### Paso 1. Construir la tabla base

El crecimiento se calcula uniendo cada año con el año anterior **por número de año**, no con `pct_change()` sobre filas. Si faltara un año, `pct_change()` calcularía en silencio un crecimiento bienal. Aquí no faltan, pero es el tipo de hábito que quieres tener cuando sí falten.

### Paso 2. Declarar el multiverso

Cuatro decisiones, cada una con alternativas que un árbitro razonable aceptaría:

| Decisión | Alternativas | Argumento |
|---|---|---|
| Período | todo; hasta 1990; desde 1991 | Puede haber un cambio de régimen con las estabilizaciones y la autonomía de los bancos centrales |
| Inflaciones extremas | sin tope; solo < 100 %; solo < 40 % | La hiperinflación puede ser otro fenómeno |
| Método | Pearson; Spearman | Spearman usa rangos y resiste valores extremos |
| Comparación | agrupada; dentro de cada país | Quitar la media de cada país elimina diferencias permanentes entre ellos |

Son $3 \times 3 \times 2 \times 2 = 36$ especificaciones.

### Paso 3. Correrlas todas

Un `itertools.product` recorre las combinaciones. Spearman se calcula como Pearson sobre rangos, de modo que no hace falta scipy. Para la versión «dentro de cada país» se resta a cada variable (o a su rango) la media de su país, la misma idea de los efectos fijos de [C023](../curriculum/B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md).

### Paso 4. Resumir sin elegir

Se reporta el rango, la mediana, cuántas son negativas, los extremos y la mediana de $r$ según cada decisión. Esto último te dice **qué decisiones mandan**.

## Resultados

```bash
MPLBACKEND=Agg uv run python casos/f-multiverso-inflacion.py
```

Salida con la descarga del 16 de diciembre de 2026:

```text
Especificaciones: 36; observaciones país-año disponibles: 512
r mínimo -0.434; mediana -0.031; máximo +0.205; negativas: 21 de 36

Tres más negativas
   periodo     tope   metodo  dentro_pais   n      r
hasta 1990 sin tope Spearman         True 240 -0.434
hasta 1990 sin tope Spearman        False 240 -0.381
hasta 1990 sin tope  Pearson        False 240 -0.260

Tres menos negativas
   periodo   tope   metodo  dentro_pais   n     r
desde 1991 <100 % Spearman         True 263 0.139
desde 1991  <40 % Spearman        False 249 0.164
desde 1991  <40 % Spearman         True 249 0.205

Mediana de r según periodo
periodo
desde 1991    0.094
hasta 1990   -0.216
todo         -0.031

Mediana de r según tope
tope
<100 %     -0.031
<40 %       0.060
sin tope   -0.169

Mediana de r según metodo
metodo
Pearson    -0.057
Spearman   -0.004

Mediana de r según dentro_pais
dentro_pais
False   -0.030
True    -0.031
Figura: outputs/caso-f-multiverso-inflacion.png
```

**La figura** es la curva de especificaciones: 36 puntos ordenados de menor a mayor correlación, grises para Pearson y rojos para Spearman, con una línea horizontal en cero. La curva parte en −0,43, cruza el cero después de la mitad y termina en +0,21. Los puntos rojos ocupan *ambos* extremos: el mismo método produce los resultados más negativos y los más positivos, según con qué otras decisiones se combine.

## Cómo leerlo

Con estos datos puedes escribir, sin falsear ningún cálculo, «la inflación se asocia con menor crecimiento (ρ = −0,43)» o «la inflación se asocia con mayor crecimiento (ρ = +0,21)». Si publicas cualquiera de las dos sola, el lector no tiene manera de saber que existe la otra.

La lectura de las medianas es más útil:

- **El período es la decisión que más pesa**: −0,22 hasta 1990, +0,09 desde 1991.
- **El tope es la segunda**: −0,17 con todo incluido, +0,06 si solo miras inflaciones bajo 40 %. La asociación negativa vive en buena medida en los episodios de inflación alta.
- **Quitar la media por país casi no mueve la mediana.** Esa decisión, que podrías haber discutido durante una hora, aquí importa poco.

Una conclusión defendible para tu nota de dos páginas sería: *«En estos ocho países, la asociación negativa entre inflación y crecimiento anual se concentra antes de 1991 y depende de incluir episodios de inflación alta. Con inflaciones moderadas o después de 1990 no se observa una asociación negativa estable»*. Es menos vistosa que un coeficiente y resiste mucho mejor a un árbitro hostil.

## Qué NO se puede concluir

- **No se puede concluir nada sobre causalidad.** Guerras, defaults y colapsos fiscales producen a la vez inflación y recesión.
- **No se puede recomendar tolerar inflación porque algunas correlaciones sean positivas.** En economías que crecen con fuerza la demanda puede empujar los precios: la flecha puede ir al revés.
- **«21 de 36 negativas» no es una votación ni una probabilidad.** Las especificaciones comparten datos y el conteo cambia si agregas o quitas alternativas al menú.
- **El multiverso no te inmuniza.** Solo cubre las decisiones que se te ocurrió declarar. No variamos rezagos, ni el índice de precios, ni la lista de países.

## Ejercicios

**1. Restringe la pregunta.** De las doce especificaciones con período «desde 1991», ¿cuántas dan una correlación negativa? Predice antes de contar. Después escribe el titular que correspondería a ese subconjunto.

<details>
<summary>Solución</summary>

**Solo 1 de 12**, y es −0,002 (Pearson agrupada, tope de 100 %), indistinguible de cero. Las demás van de +0,006 a +0,205. Un titular correcto: «Después de 1990, en estos ocho países no se observa correlación negativa entre inflación anual y crecimiento del mismo año». Fíjate en que el titular incluye período, muestra y que la relación es contemporánea.

</details>

**2. Influencia de un país.** La observación más extrema es boliviana. Calcula la correlación de Pearson agrupada, todo el período y sin tope, con y sin Bolivia. Antes, apuesta: ¿quitarla acercará $r$ a cero o la alejará?

<details>
<summary>Solución</summary>

Con los ocho países, $r = -0{,}189$ (n = 512). Sin Bolivia, **$r = -0{,}243$** (n = 448): se *aleja* de cero. La intuición de que el caso más extremo «produce» la correlación falla, porque en 1985 Bolivia combinó una inflación de más de 12.000 % con una caída del producto per cápita de apenas 3,7 %. Un punto muy lejano en $x$ y moderado en $y$ aplana la relación lineal. Los diagnósticos de influencia se calculan, no se adivinan.

</details>

**3. Arbitra un artículo imaginario.** Recibes un manuscrito que concluye: «en Chile la inflación perjudica el crecimiento (r = −0,33, 1961-2024)». Haz la comprobación más importante que se te ocurra y redacta dos frases de informe de arbitraje.

<details>
<summary>Solución</summary>

El número es correcto: la correlación de Pearson para Chile en 1961-2024 es **−0,331** (n = 64). La comprobación clave es excluir 1971-1977, años de inflación extrema (hasta 686 % en 1974) en medio de una crisis política, un golpe de Estado y un shock externo. Sin esos siete años, **r = +0,059** (n = 57).

Informe posible: «El coeficiente reportado depende por completo de siete de sesenta y cuatro años, en los que inflación y actividad respondieron a una ruptura política e institucional común. Solicito que los autores muestren el resultado con y sin 1971-1977 y que acoten la conclusión a episodios de crisis, o bien que presenten un diseño capaz de separar el efecto de la inflación del de sus causas».

Excluir esos años tampoco es «la especificación correcta». El punto es que el lector necesita ver ambas.

</details>

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Equipos competentes pueden llegar a respuestas opuestas con los mismos datos.
> - Un multiverso es correr todas las combinaciones de decisiones defendibles.
> - Resumes con el rango y la mediana, sin elegir la versión más vistosa.
> - Miras qué decisiones son las que más mueven el resultado.
> - Ninguna de estas correlaciones permite hablar de causalidad.
>
> **Si te quedas con una sola idea:** si tu conclusión cambia con una decisión razonable, esa decisión es parte del resultado.
>
> 💡 **Tip:** Antes de correr el código, anota qué decisión crees que va a mandar más.
<!-- /resumen -->

## Para seguir

- [C070, escenarios, incertidumbre y comunicación](../curriculum/B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md): cómo contarle un abanico a alguien que quería un número.
- [C072, capstone](../curriculum/B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md): incluye un multiverso, aunque sea de ocho especificaciones, en tu proyecto final.
- [C118, el gran nivelador](../curriculum/B16-replicaciones-y-controversias/C118-el-gran-nivelador.md): otra tesis para someter a este tratamiento.
- Etapa anterior: [caso E](e-decada-perdida.md). Volver al [índice de casos](README.md).
