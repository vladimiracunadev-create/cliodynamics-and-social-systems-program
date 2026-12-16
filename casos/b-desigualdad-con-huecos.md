# Caso B · ¿Cuánto bajó la desigualdad en Chile?

**Etapa:** B, Medir (B03–B04). **Tiempo estimado:** 90 minutos. **Datos:** [índice de Gini, Banco Mundial](../data/open/README.md). **Código:** [b-desigualdad-con-huecos.py](b-desigualdad-con-huecos.py).

[Volver al índice de casos](README.md) · [Volver al programa](../README.md)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De dos titulares opuestos sobre la desigualdad en Chile que citan la misma fuente. Vas a trabajar con la serie real, que tiene años sin dato, y a descubrir cuánto depende la historia de qué año eliges para empezar y cuál para terminar.
>
> **Piénsalo así.** Es como contar cómo te ha ido corriendo. Si partes de tu peor marca y terminas en la mejor, eres una revelación; si eliges otras dos fechas, llevas años estancado. Los tiempos del cronómetro son los mismos.
>
> **Al terminar vas a poder** reportar un cambio en el tiempo sin escoger a dedo los extremos y comprobar cuánto depende de un solo dato.
<!-- /intro -->

## La pregunta

Dos columnas de opinión, el mismo día. Una dice: «la desigualdad en Chile se desplomó más de 14 puntos». La otra: «la desigualdad en Chile estuvo estancada más de una década». Ambas citan al Banco Mundial. **¿Puede ser que ninguna esté mintiendo? Y si es así, ¿qué número deberías reportar tú?**

Antes de seguir, escribe cuál crees que es la baja del Gini chileno desde fines de los años ochenta y con cuánta confianza lo dices. Después escribe qué información le pedirías a alguien que te diera esa cifra.

## Por qué importa

Medir es elegir. Cuando reportas «X cambió tanto», has elegido un indicador, un año inicial, un año final, una manera de tratar los años sin dato y un resumen. Cada elección es defendible por separado, y la combinación puede producir titulares opuestos.

La cliodinámica depende de series de desigualdad para argumentos centrales, como la bomba de riqueza de [C083](../curriculum/B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md). Si esas series modernas, producidas con encuestas de hogares y equipos profesionales, ya son delicadas, imagina una serie de desigualdad reconstruida con inventarios notariales.

Este caso pone en práctica [C017, desigualdad y concentración](../curriculum/B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md), [C016, normalización e índices](../curriculum/B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md), [C021, regresión lineal y residuos](../curriculum/B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md) y [C022, probabilidad, inferencia e intervalos](../curriculum/B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md). El tratamiento de los huecos viene de [C010, valores faltantes y certeza](../curriculum/B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md). Puedes hacerlo después de los laboratorios [B03](../labs/B03.md) y [B04](../labs/B04.md).

## Los datos y sus límites

El archivo `gini.csv` trae el indicador `SI.POV.GINI` para ocho países, con 232 observaciones entre 1980 y 2024. El índice va de 0 (todas las personas tienen lo mismo) a 100 (una persona lo tiene todo).

Lo primero que tienes que saber es que **no es una serie anual**. Se calcula cuando hay una encuesta de hogares utilizable. En Chile eso significa sobre todo la encuesta CASEN, que se levanta cada dos o tres años: hay 17 valores en un período de 38 años.

Lo segundo es que **no todos los puntos miden exactamente lo mismo**. Cambian los cuestionarios, el tratamiento de ingresos no declarados, la cobertura geográfica (en algunos países y años la encuesta es solo urbana) y el concepto de bienestar (ingreso o consumo). Por eso este caso hace casi todo el análisis *dentro de Chile* y evita ordenar países por su nivel.

Lo tercero: **las encuestas de hogares captan mal la parte más alta de la distribución**. Las personas muy ricas responden menos y declaran menos. Un Gini de encuesta puede bajar mientras la participación del 1 % superior, medida con datos tributarios, se mantiene. Este archivo no puede decirte nada sobre eso.

## El análisis, paso a paso

### Paso 1. Contar antes de calcular

Para cada país se imprime primer año, último año, cuántos años tienen dato y qué porcentaje del período representa. Es la tabla más aburrida del caso y la que más errores evita. Si vas a comparar dos países, necesitas saber si tienen datos en los mismos años.

### Paso 2. Todas las comparaciones posibles

En vez de elegir un año inicial y uno final, el script toma **todos los pares de años observados en Chile separados por diez años o más** y calcula el cambio del Gini en cada par. Así ves la población completa de titulares que alguien podría escribir honestamente con esta serie, incluidos el más espectacular y el más decepcionante.

### Paso 3. Un resumen que usa todos los puntos

Después se ajusta una recta por mínimos cuadrados a los 17 puntos y se reporta su pendiente en puntos de Gini por década. Este resumen depende menos de los extremos que una resta entre dos años.

### Paso 4. Preguntar cuánto manda cada punto

La recta se vuelve a ajustar 17 veces, dejando fuera una encuesta distinta cada vez (*leave one out*). Si la pendiente cambiara mucho al quitar un solo año, tu conclusión sería en realidad una conclusión sobre esa encuesta.

### Paso 5. Dibujar solo lo que se observó

La figura marca los años con dato. El código reindexa la serie al calendario completo antes de trazar la línea, de modo que matplotlib **no une años separados por un hueco**. Como Chile no tiene dos encuestas en años consecutivos, el resultado son puntos sueltos, y está bien que se vea así.

## Resultados

```bash
MPLBACKEND=Agg uv run python casos/b-desigualdad-con-huecos.py
```

Salida con la descarga del 16 de diciembre de 2026:

```text
Cobertura del índice de Gini por país
  ARG: 1980-2024  36 datos de 45 años ( 80.0 %)
  BOL: 1990-2024  27 datos de 35 años ( 77.1 %)
  BRA: 1981-2024  40 datos de 44 años ( 90.9 %)
  CHL: 1987-2024  17 datos de 38 años ( 44.7 %)
  COL: 1980-2024  30 datos de 45 años ( 66.7 %)
  MEX: 1984-2024  20 datos de 41 años ( 48.8 %)
  PER: 1985-2024  30 datos de 40 años ( 75.0 %)
  URY: 1981-2024  32 datos de 44 años ( 72.7 %)

Chile: 82 comparaciones posibles a 10 años o más
  mediana -8.6 puntos; mayor baja -14.2 (1990-2024); máximo cambio -0.4 (2009-2020)
  proporción con baja: 100.0 %
  pendiente MCO: -4.08 puntos por década; dejando uno fuera: -4.28 a -3.99
Figura: outputs/caso-b-desigualdad-con-huecos.png
```

**La figura** muestra 17 puntos rojos, con el año en el eje horizontal y el Gini en el vertical. Entre 1987 y 1998 oscilan entre 55 y 57 sin dirección clara. De 1998 a 2006 bajan con fuerza, de 55,5 a 47,7. De 2006 a 2017 descienden despacio hasta 45,3. En 2020 hay un salto hacia arriba, a 47,0, y en 2022 y 2024 la serie cae a 43,2 y 43,0. No parece una recta, y eso es parte de la lección: la pendiente es un resumen útil de una trayectoria que tuvo tramos muy distintos.

## Cómo leerlo

Las dos columnas de opinión tenían de dónde agarrarse. De 1990 a 2024 el Gini bajó **14,2 puntos**. De 2009 a 2020, once años, bajó **0,4**. Ambas restas son correctas. La primera parte en el máximo de la serie y termina en el mínimo; la segunda termina en un año de pandemia.

Ahora mira lo que sí es estable. **Las 82 comparaciones a diez años o más son bajas.** El signo no depende de qué par elijas. La magnitud mediana es de 8,6 puntos, y la pendiente de unos 4 puntos por década se mueve muy poco (entre −3,99 y −4,28) al quitar cualquier encuesta individual.

Eso sugiere una jerarquía para reportar:

1. **La dirección** es un hallazgo firme en esta serie.
2. **El ritmo promedio** es razonablemente firme como resumen.
3. **La baja entre dos años particulares** es frágil y nunca debería ir sola.

Esta jerarquía es transferible. Con series históricas peores, muchas veces podrás defender el signo, con suerte el orden de magnitud y casi nunca la cifra puntual.

Fíjate también en la tabla de cobertura. Chile tiene la cobertura más baja de los ocho (44,7 %) y Brasil la más alta (90,9 %). Cualquier afirmación del tipo «la desigualdad bajó antes en un país que en otro» tiene que sobrevivir primero a que uno fue observado el doble de seguido.

## Qué NO se puede concluir

- **No se puede atribuir la baja a ningún gobierno, reforma o política.** No hay contrafactual ni grupo de comparación. Para eso necesitarías un diseño como los de [C078](../curriculum/B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md).
- **No se puede concluir que la concentración en la cima haya bajado.** El Gini de encuesta es poco sensible y está mal medido justo ahí.
- **No se puede decir qué pasó en 1999 o en 2019.** No hay dato. Interpolar produce un número, no una observación.
- **No se puede concluir que la desigualdad percibida o el malestar hayan bajado.** Es otra variable.
- **El 100 % de comparaciones con baja no es un valor p.** Los 82 pares comparten los mismos 17 puntos y están lejos de ser independientes.

## Ejercicios

**1. ¿Qué te regala la interpolación?** Toma la serie chilena, reindéxala a todos los años entre 1987 y 2024 y rellena con `.interpolate()`. ¿Cuántos puntos tienes ahora? ¿Cuál es la pendiente por década? Predice antes qué pasará con el error estándar de esa pendiente y explica por qué no deberías creerle.

<details>
<summary>Solución</summary>

Pasas de 17 a **38 puntos** y la pendiente queda en **−4,07 por década**, prácticamente la misma que con los datos originales (−4,08). Pero un software de regresión te daría un error estándar menor, porque creería que tiene 38 observaciones. No las tiene: 21 son promedios ponderados de sus vecinas y no aportan información nueva. La interpolación dejó igual la estimación e infló la confianza. Ese es su peligro.

</details>

**2. ¿Es Chile un caso especial?** Calcula la pendiente por década para México con todos sus años disponibles y compárala con la de Chile. Antes de escribir «Chile redujo la desigualdad el doble de rápido que México», enumera dos comprobaciones que harías.

<details>
<summary>Solución</summary>

México tiene 20 observaciones entre 1984 y 2024 y una pendiente de **−2,13 por década**, aproximadamente la mitad de la chilena. Pero la trayectoria mexicana *sube* de 48,5 en 1984 a 53,4 en 1994 y baja después hasta 42,6: una recta resume mal una serie que cambia de dirección, y el resultado depende de cuánto del tramo ascendente entra en la ventana. Dos comprobaciones razonables: recalcular ambos países en una ventana común (por ejemplo desde 2000) y leer la ficha metodológica para saber si el concepto de ingreso y la cobertura de las encuestas son comparables.

</details>

**3. El panel balanceado.** Un colega quiere comparar el Gini de los ocho países «solo en los años en que todos tienen dato, para que sea justo». Calcula cuántos años sobreviven y decide si su propuesta es buena idea.

<details>
<summary>Solución</summary>

Con `d.pivot(index="anio", columns="pais", values="valor").dropna()` sobreviven **tres años: 2020, 2022 y 2024**. La regla que parecía más justa borra cuatro décadas y deja una ventana que empieza en plena pandemia. Exigir un panel balanceado no es neutral: selecciona años según la capacidad y el calendario estadístico de los países. Alternativas mejores: comparar de a pares, usar ventanas con tolerancia declarada (la encuesta más cercana dentro de dos años) o reportar cada país por separado con su cobertura a la vista.

</details>

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Antes de calcular, cuentas qué años tienen dato en cada país.
> - Comparas todos los pares de años separados por un buen trecho, no uno elegido.
> - Resumes con una recta que usa todos los puntos.
> - Quitas una encuesta por vez para ver si alguna manda sola.
> - Graficas sin unir con una línea lo que no se observó.
>
> **Si te quedas con una sola idea:** dos titulares opuestos pueden ser ciertos a la vez si cada uno eligió sus años.
>
> 💡 **Tip:** La primera tabla parece la más aburrida; no te la saltes, es la que evita más errores.
<!-- /resumen -->

## Para seguir

- [C019, estadística descriptiva](../curriculum/B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md) para elegir resúmenes.
- [C047, índices compuestos y sensibilidad](../curriculum/B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md) para llevar esta misma desconfianza a índices con varios componentes.
- Etapa anterior: [caso A](a-riqueza-y-esperanza-de-vida.md). Siguiente: [caso C, aspirantes y posiciones](c-aspirantes-y-posiciones.md).
