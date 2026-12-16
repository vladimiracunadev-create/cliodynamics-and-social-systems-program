# Caso A · ¿Vive más la gente cuando su país se enriquece?

**Etapa:** A, Preguntar (B01–B02). **Tiempo estimado:** 90 minutos. **Datos:** [PIB per cápita y esperanza de vida, Banco Mundial](../data/open/README.md). **Código:** [a-riqueza-y-esperanza-de-vida.py](a-riqueza-y-esperanza-de-vida.py).

[Volver al índice de casos](README.md) · [Volver al programa](../README.md)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta que parece obvia: ¿vive más la gente cuando su país se enriquece? Con datos reales del Banco Mundial vas a ver que en realidad son varias preguntas, y que la respuesta cambia según cuál hagas.
>
> **Piénsalo así.** Si comparas a un niño año a año, mientras más alto está, más palabras sabe. Pero el año en que pegó el estirón más grande no tiene por qué ser el año en que aprendió más palabras. Los dos simplemente van creciendo.
>
> **Al terminar vas a poder** distinguir entre dos series que suben juntas y dos cambios que ocurren juntos, y calcular ambas cosas.
<!-- /intro -->

## La pregunta

«¿Vive más la gente cuando su país se enriquece?» parece una sola pregunta. Son por lo menos tres, y te conviene separarlas antes de mirar ningún número:

1. **¿Los años y lugares con mayor ingreso son también los de mayor esperanza de vida?** Es una pregunta sobre *niveles*. Es descriptiva.
2. **¿Las décadas en que un país creció más son las décadas en que ganó más años de vida?** Es una pregunta sobre *cambios*. Sigue siendo descriptiva, pero compara otra cosa.
3. **Si un país hubiera crecido más de lo que creció, ¿su población habría vivido más?** Es una pregunta *causal y contrafactual*. Ninguna de las dos cuentas anteriores la responde.

Antes de seguir, toma un papel. Escribe qué signo y qué tamaño esperas para la correlación en la pregunta 1 y en la pregunta 2. Hazlo de verdad: el caso funciona mucho mejor si puedes equivocarte por escrito.

## Por qué importa

Buena parte de la historia cuantitativa trabaja con dos series largas que suben. Población y complejidad estatal, urbanización y alfabetización, ingreso y salud. Cuando dos cosas crecen durante sesenta años, su correlación en niveles será alta casi con independencia de si tienen algo que ver entre sí. Si no aprendes a desconfiar de ese número aquí, con 520 observaciones modernas y bien documentadas, va a ser muy difícil que desconfíes de él con treinta observaciones codificadas del siglo XIV.

Este caso es la versión con datos reales de lo que trabajas en [C004, causalidad histórica y mecanismos](../curriculum/B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md), en [C005, epistemología, falsación y predicción](../curriculum/B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md) y en el [laboratorio B01](../labs/B01.md). La parte sobre cómo se arma la tabla conecta con [C009, paneles sociedad-tiempo](../curriculum/B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md) y con el [laboratorio B02](../labs/B02.md).

## Los datos y sus límites

Usamos dos archivos de [`data/open/`](../data/open/README.md):

- `pib_per_capita.csv`: PIB por habitante en dólares constantes de 2015.
- `esperanza_vida.csv`: esperanza de vida al nacer, en años, ambos sexos.

Ambos cubren ocho países (Argentina, Bolivia, Brasil, Chile, Colombia, México, Perú y Uruguay) entre 1960 y 2024. Son 65 años por país y 520 pares país-año, sin huecos.

Que no haya huecos debería llamarte la atención. En 1960 ninguno de estos países tenía estadísticas vitales impecables. Una serie completa es, en parte, una serie **reconstruida**: los organismos que la producen interpolan entre censos y usan tablas de vida modeladas. No la invalida, pero significa que su suavidad la puso en alguna medida el método.

Tres límites más:

- **La esperanza de vida de período** resume la mortalidad de un año como si durara toda una vida. Un terremoto, una guerra o una pandemia la hunden y al año siguiente rebota. No es «cuánto va a vivir quien nació ese año».
- **El PIB por habitante es un promedio.** No dice quién recibió el ingreso. El [caso B](b-desigualdad-con-huecos.md) se ocupa de eso.
- **Ocho países no son América Latina.** Faltan, entre otros, Centroamérica, el Caribe, Venezuela, Ecuador y Paraguay. Se eligieron por ser un conjunto manejable, no por muestreo.

## El análisis, paso a paso

### Paso 1. Juntar las dos series

El script une las tablas por `pais` y `anio`. Esa línea, que parece trámite, es una decisión: define la unidad de observación como el país-año. Después toma el logaritmo del PIB per cápita, porque nos interesa más comparar aumentos proporcionales (pasar de 2.000 a 4.000 dólares) que aumentos absolutos (de 12.000 a 14.000).

### Paso 2. La correlación en niveles, todo junto

Se calcula Pearson entre log PIB y esperanza de vida con las 520 filas. Esta es la cifra que verías en una presentación titulada «la riqueza compra salud».

### Paso 3. La misma correlación, país por país

Una correlación agrupada puede salir solo de que los países ricos están arriba a la derecha y los pobres abajo a la izquierda. Por eso se repite dentro de cada país. Si sigue alta, descartas esa explicación en particular. Ojo: no descartas la tendencia común, porque dentro de cada país ambas series siguen subiendo con el calendario.

### Paso 4. Cambiar la pregunta: cambios por década

Ahora se toman cinco décadas que no se traslapan (1960-70, 1970-80, 1980-90, 1990-2000, 2000-10) y para cada país se calculan dos números: cuánto creció su log PIB per cápita y cuántos años de esperanza de vida ganó. Quedan 40 pares. Y se correlacionan.

Esta operación quita buena parte de lo que las dos series tienen en común por el solo hecho de avanzar en el tiempo.

### Paso 5. Mirar la década rara

Por último se imprime la mediana de crecimiento y de ganancia por década. Los años ochenta son un experimento de lectura: si el crecimiento fuera el motor principal de corto plazo, una década de estancamiento debería ser una década mala para la salud.

## Resultados

Ejecuta desde la raíz:

```bash
MPLBACKEND=Agg uv run python casos/a-riqueza-y-esperanza-de-vida.py
```

Con los datos descargados el 16 de diciembre de 2026, la salida es:

```text
Observaciones país-año: 520 (1960-2024)
r en niveles, muestra agrupada: +0.789
  ARG: r en niveles = +0.828  (n=65)
  BOL: r en niveles = +0.812  (n=65)
  BRA: r en niveles = +0.943  (n=65)
  CHL: r en niveles = +0.905  (n=65)
  COL: r en niveles = +0.983  (n=65)
  MEX: r en niveles = +0.961  (n=65)
  PER: r en niveles = +0.704  (n=65)
  URY: r en niveles = +0.942  (n=65)
r entre cambios por década: -0.017  (n=40)
        crecimiento  ganancia
inicio                       
1960          22.81      3.97
1970          19.84      4.98
1980          -5.21      4.02
1990          18.79      3.49
2000          25.76      2.53
Figura: outputs/caso-a-riqueza-y-esperanza-de-vida.png
```

**La figura** tiene dos paneles. A la izquierda, cada país es una línea que recorre el plano log PIB contra esperanza de vida (Chile en rojo): todas van, con zigzags, desde abajo a la izquierda hacia arriba a la derecha, y la impresión de una relación fuerte es inmediata. A la derecha, cada punto es una década de un país: crecimiento en el eje horizontal, años de vida ganados en el vertical. La diagonal desapareció. Hay décadas con caídas de ingreso de más de 20 puntos log que ganaron entre 3 y 5 años de vida, y décadas de crecimiento fuerte que ganaron 2.

## Cómo leerlo

La respuesta a la pregunta 1 es sí, con claridad: +0,79 en conjunto y entre +0,70 y +0,98 dentro de cada país.

La respuesta a la pregunta 2, en esta muestra, es que **no se ve asociación**: −0,02. Los años ochenta lo muestran sin estadística: el crecimiento mediano fue negativo y la ganancia mediana fue de 4,0 años, prácticamente la misma que en los sesenta, cuando el ingreso creció con fuerza.

¿Cómo pueden ser ciertas las dos cosas? Hay varias lecturas compatibles con estos números, y el ejercicio intelectual es no casarte con la primera:

- **Difusión de tecnología sanitaria.** Vacunas, rehidratación oral, antibióticos y agua potable llegaron en parte con independencia del ciclo económico. Esta es, en esencia, la línea que abrió Samuel Preston en 1975 al mostrar que la curva ingreso-esperanza de vida se desplazaba hacia arriba con el tiempo.
- **Rezagos.** El ingreso podría afectar la salud con veinte o treinta años de demora, a través de educación e infraestructura. Una correlación contemporánea por décadas no lo vería.
- **Causalidad inversa o común.** Población más sana puede producir más; un Estado más capaz puede producir ambas.
- **Ruido y poca potencia.** Cuarenta puntos, agrupados en ocho países y cinco décadas que comparten choques, son muchos menos que cuarenta observaciones independientes.

## Qué NO se puede concluir

- **No se puede concluir que el ingreso no importe para la salud.** Una correlación cercana a cero entre cambios contemporáneos es compatible con un efecto grande y rezagado.
- **No se puede concluir que el ingreso cause la mayor esperanza de vida** a partir del +0,79. Ese número lo produciría también la pura coincidencia de dos tendencias.
- **No se puede extrapolar** a sociedades preindustriales, donde la relación entre ingreso, alimento y mortalidad pudo ser muy distinta.
- **No se puede ordenar a los países por «eficiencia sanitaria»** mirando quién tiene la línea más alta en la figura: el PIB no está en paridad de poder de compra y las series están en parte modeladas.

Una frase que sí podrías firmar: *«En ocho países latinoamericanos entre 1960 y 2024, ingreso y esperanza de vida aumentaron conjuntamente en el largo plazo, pero las décadas de mayor crecimiento no fueron sistemáticamente las de mayores ganancias de esperanza de vida»*. Fíjate en lo que no dice: no tiene ningún «porque».

## Ejercicios

**1. ¿Depende de la pandemia?** La serie llega a 2024 e incluye el desplome de esperanza de vida de 2020-2021. Antes de calcular, predice: si cortas en 2019, ¿la correlación agrupada en niveles sube, baja mucho o casi no cambia? Compruébalo agregando un filtro `d = d[d.anio <= 2019]` después del merge y del logaritmo.

<details>
<summary>Solución</summary>

Quedan 480 observaciones y la correlación agrupada es **+0,781**, contra +0,789 con la serie completa. Casi no cambia: la correlación en niveles la domina la tendencia de seis décadas, y unos pocos años anómalos al final pesan poco. Que un resultado sea robusto a quitar la pandemia no lo vuelve causal; robustez y validez son cosas distintas.

</details>

**2. ¿Y si el −0,02 es culpa de los ochenta?** Alguien objeta: «la década perdida es una anomalía; sin ella la relación aparece». Formula qué resultado le daría la razón y luego excluye las filas con `inicio == 1980` de la tabla `c`.

<details>
<summary>Solución</summary>

Con 32 pares, la correlación pasa de −0,017 a **+0,014**. Sigue siendo cero a todos los efectos. La objeción era razonable y comprobable, y no se sostiene en esta muestra. Nota el orden: primero dijiste qué le daría la razón (una correlación claramente positiva) y después miraste.

</details>

**3. Lee un solo país.** Calcula crecimiento y ganancia por década solo para Chile. ¿Cuál fue la década de mayor crecimiento y cuál la de mayor ganancia de esperanza de vida? Escribe dos explicaciones rivales del desajuste y, para cada una, una observación que la debilitaría.

<details>
<summary>Solución</summary>

| Década | Crecimiento (puntos log) | Años ganados |
|---|---:|---:|
| 1960-70 | 22,6 | 5,42 |
| 1970-80 | 13,6 | 6,84 |
| 1980-90 | 13,4 | 4,20 |
| 1990-2000 | 47,0 | 3,45 |
| 2000-10 | 31,9 | 1,97 |

La mayor ganancia (6,84 años, en los setenta) ocurrió en una de las dos décadas de menor crecimiento; la década de mayor crecimiento (los noventa) ganó la mitad.

Dos rivales posibles. *Rendimientos decrecientes:* cuanto más alta es la esperanza de vida de partida, más cuesta sumar un año. La debilitaría encontrar países que partían igual de alto y ganaron mucho más. *Políticas sanitarias acumuladas:* los programas materno-infantiles y de nutrición iniciados antes de 1970 rindieron en los setenta. La debilitaría que la mortalidad infantil ya cayera al mismo ritmo antes de esos programas. Si escribiste «la causa fue X» sin una observación que pudiera contradecirte, vuelve a [C005](../curriculum/B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md).

</details>

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Primero separas la pregunta en preguntas distintas.
> - Unes ingreso y esperanza de vida por país y año.
> - Miras la relación en niveles, junta y país por país.
> - Después miras cambios por década, que es otra pregunta.
> - Cierras mirando una década rara y diciendo qué se puede concluir.
>
> **Si te quedas con una sola idea:** dos cosas que suben durante décadas van a parecer relacionadas aunque una no empuje a la otra.
>
> 💡 **Tip:** Escribe tu respuesta intuitiva antes de correr el script y compárala al final.
<!-- /resumen -->

## Para seguir

- [C003, periodización y escalas temporales](../curriculum/B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md): por qué «por década» también es una decisión.
- [C012, ETL, calidad y licencias](../curriculum/B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md): qué documentar cuando traes datos ajenos.
- Siguiente etapa: [caso B, desigualdad con huecos](b-desigualdad-con-huecos.md).
