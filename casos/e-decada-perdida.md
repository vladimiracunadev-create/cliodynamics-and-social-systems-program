# Caso E · ¿Fue la «década perdida» una misma crisis?

**Etapa:** E, Comparar (B11, B13–B15). **Tiempo estimado:** 2 horas. **Datos:** [PIB per cápita, Banco Mundial](../data/open/README.md). **Código:** [e-decada-perdida.py](e-decada-perdida.py).

[Volver al índice de casos](README.md) · [Volver al programa](../README.md)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De comparar cómo vivieron ocho países la crisis de los años ochenta. Vas a aplicarles exactamente la misma regla para medir cuánto cayó cada uno, cuándo tocó fondo y cuándo se recuperó, y ver si de verdad fue una misma crisis.
>
> **Piénsalo así.** Es como decir que todo el curso «tuvo gripe ese invierno». Cuando revisas, uno faltó unos días, otro estuvo en cama mucho tiempo y otro venía enfermo desde antes. El nombre común tapa historias distintas.
>
> **Al terminar vas a poder** definir una regla de comparación, aplicarla sin excepciones y comprobar cuánto cambian los resultados si la modificas.
<!-- /intro -->

## La pregunta

«La década perdida» nombra la crisis latinoamericana de los años ochenta como si fuera un solo acontecimiento con una sola duración. **Si mides con exactamente la misma regla a ocho países, ¿cuánto cayó cada uno, cuándo tocó fondo y cuántos años tardó en volver a donde estaba? ¿Fue una década?**

Antes de seguir, ordena de memoria los ocho países (Argentina, Bolivia, Brasil, Chile, Colombia, México, Perú, Uruguay) de la caída más profunda a la más leve, y anota cuántos años crees que tardó Chile en recuperarse.

## Por qué importa

Comparar es el método con el que la historia cuantitativa sustituye al experimento que no puede hacer. Pero una comparación vale lo que valga su regla de equivalencia: qué cuenta como «el mismo» evento, dónde empieza, dónde termina y con qué vara se mide. Si la regla se ajusta país por país, el resultado lo pones tú.

El caso conecta directamente con [C065, América Latina: desarrollo y fragilidad](../curriculum/B11-historia-comparada-america-latina-y-chile/C065-america-latina-desarrollo-y-fragilidad.md) y [C066, Chile, caso longitudinal](../curriculum/B11-historia-comparada-america-latina-y-chile/C066-chile-caso-longitudinal.md). Desde B14 dialoga con [C107, colapso](../curriculum/B14-guerra-revolucion-y-colapso/C107-colapso.md), [C108, contagio regional y olas de protesta](../curriculum/B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md) y [C109, salidas de la crisis](../curriculum/B14-guerra-revolucion-y-colapso/C109-salidas-de-la-crisis.md). El problema de tratar como independientes a sociedades vecinas lo viste en [C080, autocorrelación espacial y el problema de Galton](../curriculum/B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md). Laboratorios afines: [B11](../labs/B11.md), [B13](../labs/B13.md), [B14](../labs/B14.md) y [B15](../labs/B15.md).

## Los datos y sus límites

Usamos solo `pib_per_capita.csv`: producto por habitante en dólares constantes de 2015, anual, 1960-2024, sin huecos para los ocho países.

Límites que importan para esta pregunta:

- **Como comparamos a cada país consigo mismo** (índice respecto de su propio máximo), no nos afecta demasiado que el nivel en dólares no esté en paridad de poder de compra. Esa es una razón para diseñar la medida así.
- **Las cuentas nacionales en hiperinflación son frágiles.** Bolivia, Perú, Argentina y Brasil tuvieron episodios en los que deflactar el producto es un problema serio. Las profundidades de esos años tienen más error del que sugiere un decimal.
- **El PIB por habitante no es bienestar.** Salarios reales, desempleo y pobreza pudieron caer mucho más, y recuperarse en otras fechas.
- **El dato es anual.** Una caída y un rebote dentro del mismo año son invisibles.

## El análisis, paso a paso

### Paso 1. Escribir la regla antes de mirar

Para cada país:

1. **Pico:** el año de mayor PIB per cápita entre 1970 y 1982.
2. **Valle:** el año de menor PIB per cápita entre el pico y 1995.
3. **Caída:** la variación porcentual del pico al valle.
4. **Recuperación:** el primer año, a partir del valle, en que el PIB per cápita iguala o supera el del pico.

Son cuatro líneas de pandas dentro de la función `episodio`. Que la definición quepa en una función es una virtud: cualquiera puede discutirla sin adivinar qué hiciste.

### Paso 2. Aplicarla a los ocho sin excepciones

Ningún país recibe un trato especial, aunque conozcas su historia y te parezca que «su» crisis empezó en otra fecha.

### Paso 3. Atacar la regla

La decisión más discutible es la ventana del pico. Permitir picos desde 1970 puede enganchar crisis anteriores a la de la deuda. Por eso el script repite el cálculo exigiendo que el pico esté entre 1978 y 1982, y te muestra ambas versiones.

### Paso 4. Ver las trayectorias

La tabla resume cada episodio en cuatro números. La figura te devuelve lo que ese resumen borra: la forma.

## Resultados

```bash
MPLBACKEND=Agg uv run python casos/e-decada-perdida.py
```

Salida con la descarga del 16 de diciembre de 2026:

```text
país  pico  valle   caída   recupera  años bajo el pico
ARG   1979  1990   -21.1 %      1994      15
BOL   1977  1986   -26.9 %      2006      29
BRA   1980  1983   -12.5 %      1986       6
CHL   1981  1983   -18.3 %      1989       8
COL   1980  1983    -2.2 %      1986       6
MEX   1981  1988   -13.7 %      1998      17
PER   1975  1992   -32.9 %      2006      31
URY   1981  1984   -21.0 %      1992      11

Sensibilidad: mismo cálculo exigiendo que el pico esté en 1978-1982
ARG   1979  1990   -21.1 %  1994
BOL   1978  1986   -26.7 %  2006
BRA   1980  1983   -12.5 %  1986
CHL   1981  1983   -18.3 %  1989
COL   1980  1983    -2.2 %  1986
MEX   1981  1988   -13.7 %  1998
PER   1981  1992   -32.5 %  2006
URY   1981  1984   -21.0 %  1992
Figura: outputs/caso-e-decada-perdida.png
```

**La figura** es una grilla de ocho paneles con la misma escala, uno por país, de 1970 a 2015. En cada uno, el PIB per cápita está expresado con su pico previo igual a 100, hay una línea horizontal en 100 y una vertical en el año del pico. Chile, en rojo, dibuja una V y después se dispara hasta más de 250. Colombia apenas se despega de la línea de 100. México cruza hacia abajo y pasa años pegado por debajo. Bolivia traza una U ancha, y Perú se hunde hasta cerca de 67 y no vuelve a su máximo hasta bien entrados los años 2000.

## Cómo leerlo

**No fue una década en casi ningún sentido uniforme.** El tiempo bajo el pico va de 6 años (Brasil, Colombia) a 31 (Perú). La profundidad va de 2,2 % (Colombia) a 32,9 % (Perú).

**Profundidad y duración no son lo mismo.** Chile cayó 18,3 % y volvió en 8 años. México cayó menos, 13,7 %, y tardó 17. Si hubieras elegido solo una de las dos medidas, habrías ordenado distinto a estos dos países.

**Hay algo parecido a familias de trayectorias**: caídas rápidas con rebote (Chile, Uruguay en menor medida), episodios leves (Colombia, Brasil en la primera mitad de la década) y depresiones largas (Bolivia, Perú). Esa tipología es una hipótesis para investigar con historia: estructura exportadora, régimen cambiario, momento y forma de la renegociación de la deuda, conflicto armado, régimen político.

**La sensibilidad es informativa.** Con la ventana 1978-1982, el pico peruano se mueve de 1975 a 1981 y el boliviano de 1977 a 1978, pero las caídas cambian menos de medio punto y los años de recuperación no cambian. Sí cambiaría la frase «Perú estuvo 31 años bajo su pico»: contados desde 1981 son 25. La duración es más sensible a la regla que la profundidad.

## Qué NO se puede concluir

- **No se puede concluir que las políticas chilenas causaran su recuperación más rápida.** Chile difería de Perú o Bolivia en muchísimas cosas a la vez, y con ocho casos hay más explicaciones candidatas que observaciones.
- **No se puede concluir que sean ocho experimentos independientes.** Compartieron el alza de tasas en Estados Unidos, precios de materias primas, acreedores y contagio. Es el problema de Galton.
- **No se puede concluir que una dictadura o una democracia gestione mejor las crisis.** La regla no controla nada de eso y la muestra se presta para elegir los casos que confirmen cualquiera de las dos frases.
- **No se puede decir cuándo se recuperó la gente.** El año en que el PIB per cápita vuelve a su pico puede estar muy lejos del año en que vuelven los salarios o baja la pobreza.

## Ejercicios

**1. Ablanda la definición de recuperación.** Considera recuperado a un país cuando alcanza el 95 % de su pico. Predice antes qué países se adelantan más. ¿Qué te dice sobre la palabra «recuperación»?

<details>
<summary>Solución</summary>

Con umbral de 95 % los años pasan a ser: Argentina 1993, Bolivia 2004, Brasil 1985, Chile 1988, Colombia 1983, México 1994, Perú 2005, Uruguay 1991. La mayoría se adelanta uno o dos años, pero **México se adelanta cuatro** (de 1998 a 1994) y **Colombia tres** (de 1986 a 1983). El umbral pesa más donde la serie pasó tiempo rondando el pico. «Recuperarse» es una variable construida: decláralo siempre.

</details>

**2. El problema de la base.** Chile cayó 18,3 %. ¿Cuánto tenía que crecer desde el valle para volver al pico? Haz lo mismo con Perú (32,9 %) y explica por qué la respuesta no es el mismo porcentaje.

<details>
<summary>Solución</summary>

Chile: $1/(1-0{,}183) - 1 \approx 22{,}4\%$. Perú: $1/(1-0{,}329) - 1 \approx 49{,}0\%$. Después de caer, la base sobre la que se crece es menor. La asimetría se acelera con la profundidad: una caída de 50 % exige crecer 100 %. Por eso las depresiones profundas tienden a ser desproporcionadamente largas aun con tasas de crecimiento normales a la salida.

</details>

**3. Transporta la regla.** Aplica el mismo procedimiento a la pandemia: pico entre 2010 y 2019, valle entre el pico y 2022, recuperación hasta donde llega la serie. ¿Qué países no habían vuelto a su pico en 2024? ¿Es correcto atribuirles a todos una «crisis pandémica»?

<details>
<summary>Solución</summary>

Valle en 2020 para los ocho. **En 2024 no habían recuperado su máximo Argentina (pico 2011), Bolivia (pico 2019) ni México (pico 2018).** Brasil lo recuperó en 2024 (pico 2013), Chile y Colombia en 2021, Perú y Uruguay en 2022. Pero el pico argentino es de 2011 y el brasileño de 2013: la regla les está atribuyendo a la pandemia estancamientos o recesiones que venían de antes. Es el mismo problema que tenía Perú con la ventana desde 1970, y la solución es la misma: estrechar la ventana del pico y reportar ambas versiones.

</details>

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Escribes la regla de pico, valle y recuperación antes de mirar.
> - La aplicas igual a los ocho países.
> - Atacas la regla cambiando la ventana donde se busca el pico.
> - Profundidad y duración de una caída son cosas distintas.
> - Con pocos casos no puedes atribuir una recuperación a una política concreta.
>
> **Si te quedas con una sola idea:** un mismo nombre para una crisis no garantiza que haya sido la misma crisis.
>
> 💡 **Tip:** Mira la figura además de la tabla: la forma de cada caída cuenta cosas que cuatro números borran.
<!-- /resumen -->

## Para seguir

- [C112, energía y la escala de las sociedades](../curriculum/B15-clima-ecologia-y-energia/C112-energia-y-la-escala-de-las-sociedades.md) y [C115, desastres y capacidad estatal en Chile](../curriculum/B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md): otras comparaciones de choques.
- [C101, normas, confianza y colapso de la cooperación](../curriculum/B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md): lo que el PIB no ve de una crisis.
- Etapa anterior: [caso D](d-poblacion-logistica.md). Siguiente: [caso F, multiverso de la inflación](f-multiverso-inflacion.md).
