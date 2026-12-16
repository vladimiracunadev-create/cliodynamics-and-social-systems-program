# Caso D · ¿Cuál es el techo demográfico de Chile?

**Etapa:** D, Simular (B09–B10). **Tiempo estimado:** 2 horas. **Datos:** [población total, Banco Mundial](../data/open/README.md). **Código:** [d-poblacion-logistica.py](d-poblacion-logistica.py).

[Volver al índice de casos](README.md) · [Volver al programa](../README.md)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De preguntarle a un modelo clásico de crecimiento cuál es el techo de población de Chile. Lo vas a ajustar como si estuvieras en distintos años del pasado y a comparar lo que habría pronosticado con lo que ocurrió.
>
> **Piénsalo así.** Es como predecir la estatura final de un adolescente mirando solo cómo ha crecido hasta hoy. Si le preguntas a distintas edades, te va a dar adultos muy distintos, aunque uses la misma fórmula.
>
> **Al terminar vas a poder** ajustar una curva logística, evaluarla con años que no vio y explicar por qué un buen ajuste puede dar un mal pronóstico.
<!-- /intro -->

## La pregunta

Tienes el modelo de crecimiento con límite más famoso que existe, la curva logística, y una serie de población excelente. **Si hubieras ajustado el modelo en 1980, en 1990, en 2000 o en 2010, ¿qué techo demográfico le habrías anunciado a Chile y cuánto te habrías equivocado sobre 2024?**

Antes de seguir, apuesta: ¿crees que los cuatro techos estimados van a diferir en 5 %, en 20 % o en más de 100 %? ¿Y crees que el ajuste que mejor reproduce su propio pasado será el que mejor pronostique?

## Por qué importa

Una simulación que reproduce una serie histórica es persuasiva. La curva pasa por los puntos y es muy difícil no sentir que el modelo «capturó» algo. Este caso está hecho para que experimentes, con datos reales y en diez minutos, la diferencia entre **ajustar**, **identificar** y **pronosticar**.

- *Ajustar* es encontrar parámetros con los que la curva se parece a los datos.
- *Identificar* es que los datos determinen esos parámetros, es decir, que no haya valores muy distintos que ajusten casi igual de bien.
- *Pronosticar* es acertar fuera de la muestra.

Puedes tener lo primero sin lo segundo ni lo tercero. Es el tema central de [C054, calibración e identificabilidad](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md), se apoya en [C015, funciones logísticas y límites](../curriculum/B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md), [C050, ecuaciones diferenciales y Euler](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md) y [C053, Monte Carlo e incertidumbre](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md), y reaparece en [C060, reproducibilidad, software y auditoría](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md). Te conviene haber hecho los laboratorios [B09](../labs/B09.md) y [B10](../labs/B10.md).

## Los datos y sus límites

`poblacion.csv` contiene la población total estimada a mitad de año, 1960-2024. Para Chile son 65 puntos, y el último es de 19,76 millones.

Tres advertencias:

- **No son 65 mediciones.** Chile levanta censos aproximadamente cada década o más. Entre censos, la serie es la salida de un modelo demográfico de componentes (nacimientos, muertes, migración). Parte de su suavidad la puso otro modelo, así que ajustarle una curva suave es en parte fácil por construcción.
- **La serie fue revisada con información posterior.** La cifra que hoy figura para 1980 no es necesariamente la que alguien tenía en 1980. Por eso el ejercicio de «pronosticar desde 1980» es más benévolo que un pronóstico hecho de verdad en esa fecha.
- **Hay un tramo anómalo.** Alrededor de 2017-2020 la serie sube más rápido que en los años previos y después se frena. Es un período de inmigración excepcional, y ninguna logística de tres parámetros tiene dónde poner eso.

## El modelo

La logística supone que la tasa de crecimiento por persona cae linealmente a medida que la población se acerca a un techo $K$:

$$
\frac{dP}{dt} = rP\left(1 - \frac{P}{K}\right)
$$

Su solución se puede escribir como

$$
P(t) = \frac{K}{1 + e^{a + bt}}
$$

con $b<0$. Hay tres parámetros: el techo $K$, la velocidad $-b$ y la posición $a$.

## El análisis, paso a paso

### Paso 1. Volver lineal lo que se puede

Si **fijas** $K$, una línea de álgebra da $\log(K/P - 1) = a + bt$. Es una recta, y $a$ y $b$ salen con `np.polyfit`. No hace falta ningún optimizador ni scipy.

### Paso 2. Buscar $K$ en una grilla

El script prueba 3.000 valores de $K$ en escala geométrica, desde un poco más que la población máxima observada hasta 500 millones. Para cada uno ajusta $a$ y $b$, reconstruye la curva **en unidades de población** y calcula la raíz del error cuadrático medio (RMSE). Se queda con el mejor. Es un método poco elegante y muy transparente: puedes leer cada paso. Si el óptimo cayera en el borde de la grilla, el script lo avisaría, porque eso significaría que los datos no acotan $K$.

### Paso 3. Repetir con cinco fechas de corte

Todo lo anterior se hace usando solo los datos hasta 1980, hasta 1990, hasta 2000, hasta 2010 y hasta 2024. **El código, el modelo y el país son idénticos. Solo cambia cuánto pasado se le muestra.**

### Paso 4. Evaluar fuera de muestra

Para cada corte anterior a 2024 se calcula la diferencia entre lo que la curva predice para 2024 y lo que la serie dice de 2024. Esos años no participaron del ajuste.

## Resultados

```bash
MPLBACKEND=Agg uv run python casos/d-poblacion-logistica.py
```

Salida con la descarga del 16 de diciembre de 2026:

```text
Serie 1960-2024; población en 2024: 19.76 millones
corte 1980: K =   18.8 M  RMSE dentro = 0.008 M  error en 2024:  -3.15 M
corte 1990: K =   28.8 M  RMSE dentro = 0.035 M  error en 2024:  -0.32 M
corte 2000: K =   45.4 M  RMSE dentro = 0.045 M  error en 2024:  +1.34 M
corte 2010: K =   29.9 M  RMSE dentro = 0.073 M  error en 2024:  +0.08 M
corte 2024: K =   30.2 M  RMSE dentro = 0.095 M  error en 2024:    --  M
Figura: outputs/caso-d-poblacion-logistica.png
```

**La figura** muestra los puntos observados en negro, de 8 a casi 20 millones, y cinco curvas prolongadas hasta 2060. Sobre el tramo que cada una vio, todas son prácticamente indistinguibles de los datos. Después se abren en abanico: la ajustada hasta 1980 se aplana hacia los 18 millones, la ajustada hasta 2000 sigue subiendo casi recta hasta cerca de 30 millones en 2060, y las de 1990, 2010 y 2024 quedan entre ambas, las dos últimas casi superpuestas.

## Cómo leerlo

**El techo estimado va de 18,8 a 45,4 millones**: un factor de 2,4, con el mismo método aplicado al mismo país.

**El mejor ajuste dentro de muestra dio el peor pronóstico.** El corte de 1980 tiene un RMSE de 8.000 personas, extraordinario, y se equivoca en 3,15 millones para 2024. Su techo de 18,8 millones ya fue superado por la población observada.

**Más datos no mejoran de forma monótona.** Pasar de 1990 a 2000 empeora el pronóstico en valor absoluto, de 0,32 a 1,34 millones, y dispara $K$ a 45,4. Los años noventa crecieron de una forma que el modelo leyó como evidencia de un techo lejano.

**El buen pronóstico de 2010 no lo certifica.** Acertó 2024 por 80.000 personas. Con cuatro intentos, que uno salga muy bien no es sorprendente, y en 2010 no habrías sabido cuál de tus cortes era el afortunado.

La razón de fondo es geométrica. Mientras la población está lejos de $K$, el término $(1 - P/K)$ se parece a 1 y la curva informa poco sobre dónde se va a detener. El parámetro que más te interesa es el que los datos tempranos menos determinan.

## Qué NO se puede concluir

- **No se puede concluir que Chile llegará a 30 millones.** Ese $K$ es una propiedad de la familia de curvas elegida. Con la fecundidad chilena actual, muy por debajo del reemplazo, lo esperable es que la población alcance un máximo y después *disminuya*, algo que una logística no puede hacer por construcción.
- **No se puede concluir que exista una «capacidad de carga»** en sentido ecológico o maltusiano. Que una curva con techo ajuste no demuestra que haya un recurso limitante.
- **No se puede concluir que la logística sea inútil.** Es útil para pensar y como modelo de referencia contra el cual comparar otros.
- **No se puede tratar el RMSE dentro de muestra como medida de credibilidad** de un pronóstico. Acabas de ver el contraejemplo.

## Ejercicios

**1. Un corte intermedio.** Predice $K$ para un ajuste con datos hasta 1995, sabiendo que en 1990 dio 28,8 y en 2000 dio 45,4. Luego agrega 1995 a la lista de cortes o llama a `ajustar` con esa máscara.

<details>
<summary>Solución</summary>

Con datos hasta 1995 el óptimo es **K ≈ 45,6 millones** (RMSE dentro de muestra de unas 46.000 personas), y la curva predice 21,11 millones para 2024, unos 1,35 millones de más. Cinco años adicionales de datos, de 1990 a 1995, movieron el techo estimado en casi 17 millones. Un parámetro que hace eso no está identificado por esta serie, por mucho que el ajuste se vea bien.

</details>

**2. El mismo modelo en otro país.** Ajusta la logística a Uruguay con la serie completa (`pais == 'URY'`). ¿Es razonable el techo? ¿Por qué podría ser este un caso más fácil?

<details>
<summary>Solución</summary>

Con 1960-2024 sale **K ≈ 3,58 millones**, con un RMSE de unas 16.000 personas; la curva da 3,42 millones para 2024, frente a 3,39 observados. Es más fácil porque Uruguay ya recorrió casi toda la parte curva de su transición: la serie *contiene* la desaceleración, que es la información que identifica $K$. Aun así, una población que empieza a bajar volverá a poner en aprietos al modelo.

</details>

**3. Extiende y critica.** Con el ajuste chileno completo (hasta 2024), ¿cuánto predice la curva para 2050? Escribe qué supuesto del modelo te parece menos creíble para ese horizonte y qué modelo usarías en su lugar.

<details>
<summary>Solución</summary>

La curva da **23,82 millones en 2050**, unos cuatro millones más que hoy. El supuesto menos creíble es que el crecimiento sea siempre no negativo y dependa solo del tamaño actual. La dinámica futura depende de la estructura por edades, de la fecundidad y de la migración. El reemplazo natural es un modelo de cohortes y componentes (ver [C026, estructura por edades](../curriculum/B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)), con escenarios explícitos y bandas de incertidumbre como en [C053](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md).

</details>

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La curva logística supone un crecimiento que se frena al acercarse a un techo.
> - Buscas ese techo probando muchos valores posibles.
> - Repites lo mismo cortando los datos en distintas fechas.
> - El techo estimado cambia mucho según cuánto pasado le muestres.
> - La prueba que importa es cómo le va con años que no participaron del ajuste.
>
> **Si te quedas con una sola idea:** que una curva pase bonito por los datos pasados no quiere decir que sepa hacia dónde van.
>
> 💡 **Tip:** Antes de ver los resultados, anota qué corte crees que va a pronosticar mejor.
>
> 💡 **Tip:** La ecuación se puede saltar al principio: quédate con la idea de la curva en S con techo.
<!-- /resumen -->

## Para seguir

- [C086, retardos, oscilaciones y ciclos endógenos](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md): qué ocurre si el freno llega con demora.
- [C055, modelos basados en agentes](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md): otra manera de generar trayectorias agregadas.
- Etapa anterior: [caso C](c-aspirantes-y-posiciones.md). Siguiente: [caso E, la década perdida](e-decada-perdida.md).
