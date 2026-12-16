# Caso C · ¿Hay sobreproducción de aspirantes a élite?

**Etapa:** C, Explicar (B05–B08). **Tiempo estimado:** 2 horas. **Datos:** [matrícula terciaria y PIB per cápita, Banco Mundial](../data/open/README.md). **Código:** [c-aspirantes-y-posiciones.py](c-aspirantes-y-posiciones.py).

[Volver al índice de casos](README.md) · [Volver al programa](../README.md)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De poner a prueba con datos reales una idea de la teoría estructural-demográfica: que se forman muchos más aspirantes a la élite que puestos para ellos. Vas a construir un indicador aproximado y, sobre todo, a ver qué parte de la idea no alcanza a medir.
>
> **Piénsalo así.** Si en tu ciudad se multiplican las academias de fútbol, sabes que hay más chicos queriendo ser profesionales. Para decir que sobran, todavía te falta saber cuántos cupos hay en los equipos.
>
> **Al terminar vas a poder** construir un indicador sustituto, aplicarlo con las mismas reglas a varios países y escribir con honestidad qué no demuestra.
<!-- /intro -->

## La pregunta

La teoría estructural-demográfica propone un mecanismo sugerente: cuando el número de personas que se prepara para ocupar posiciones de élite crece mucho más rápido que el número de esas posiciones, se acumulan aspirantes frustrados, la competencia se endurece y aumenta el riesgo de inestabilidad. En Chile es difícil leer esa frase sin pensar en la expansión universitaria de este siglo.

La pregunta de este caso es más modesta y más contestable: **¿creció la matrícula terciaria más rápido que el producto por habitante? Y si lo hizo, ¿cuánto del mecanismo acabas de demostrar?**

Antes de seguir, dibuja el mecanismo completo con flechas, desde «más matriculados» hasta «más inestabilidad». Cuenta los eslabones. Al final del caso vas a marcar cuántos tocaste con datos.

## Por qué importa

Explicar es comprometerse con un mecanismo, y un mecanismo tiene partes. El riesgo típico, en esta etapa del programa, es medir un eslabón con un proxy disponible, encontrar que se mueve en la dirección esperada y redactar como si se hubiera verificado la cadena entera.

Vas a usar lo que aprendiste en [C043, teoría estructural-demográfica](../curriculum/B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md), [C045, sobreproducción de élites](../curriculum/B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) y [C048, críticas y alternativas teóricas](../curriculum/B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md), junto con [C029, trabajo, capital humano y empleo](../curriculum/B05-demografia-y-condiciones-materiales/C029-trabajo-capital-humano-y-empleo.md), [C031, PIB, productividad y nivel de vida](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md) y [C039, élites, movilidad y competencia](../curriculum/B07-instituciones-cohesion-y-poder/C039-elites-movilidad-y-competencia.md). Los laboratorios vecinos son [B05](../labs/B05.md), [B06](../labs/B06.md), [B07](../labs/B07.md) y [B08](../labs/B08.md).

## Los datos y sus límites

Cruzamos dos archivos:

- `matricula_terciaria.csv`: matrícula terciaria **bruta**, en porcentaje. Divide a todas las personas matriculadas en educación superior, de cualquier edad, por la población del grupo de cinco años que sigue a la secundaria. Por eso puede superar el 100 %.
- `pib_per_capita.csv`: PIB por habitante en dólares constantes de 2015.

Ninguna de las dos es la variable teórica. Conviene escribir la distancia explícitamente:

| Lo que dice la teoría | Lo que tenemos | Lo que se pierde |
|---|---|---|
| Aspirantes a posiciones de élite | Matrícula terciaria de todo tipo | Una carrera técnica de dos años y un doctorado cuentan igual; no sabemos qué espera cada persona |
| Número de posiciones de élite | PIB per cápita | El producto puede crecer sin crear cargos, y los cargos pueden crecer sin producto |
| Frustración | Nada | Todo el eslabón |
| Competencia intraélite | Nada | Todo el eslabón |
| Inestabilidad | Nada | Todo el eslabón |

Además, **la cobertura es desigual**. En esta descarga Chile tiene dato desde 2002, Colombia y México desde 2000, Brasil recién desde 2012, mientras Argentina y Perú tienen valores desde 1970 con huecos.

## El análisis, paso a paso

### Paso 1. Construir un proxy con una definición de una línea

Para un país y una ventana de años calculamos tres números: el factor por el que se multiplicó la matrícula bruta, el factor por el que se multiplicó el PIB per cápita y **la razón entre ambos factores**. Una razón de 1 significa que crecieron al mismo ritmo proporcional. Sobre 1, la matrícula corrió más.

### Paso 2. Fijar ventanas iguales para todos

Sería fácil elegir para cada país el período que más favorece a la historia que quieres contar. El script usa cuatro ventanas fijas (1990-2015, 2000-2015, 2000-2019 y 2005-2019) y las aplica a todos. Cuando un país no tiene dato en alguno de los dos extremos, **lo dice en pantalla en lugar de desaparecer**.

Las ventanas principales terminan antes de la pandemia para no mezclar la caída del PIB de 2020 con la pregunta. La de 2005 está para que Chile pueda entrar.

### Paso 3. Mirar Chile completo

Por último se grafican para Chile dos índices con base 100 en 2002, su primer año con dato: matrícula bruta y PIB per cápita.

## Resultados

```bash
MPLBACKEND=Agg uv run python casos/c-aspirantes-y-posiciones.py
```

Salida con la descarga del 16 de diciembre de 2026:

```text
Ventana 1990-2015
  ARG: sin dato en algún extremo
  BRA: sin dato en algún extremo
  CHL: sin dato en algún extremo
  COL: sin dato en algún extremo
  MEX: sin dato en algún extremo
  PER: sin dato en algún extremo
  URY: matrícula x 1.92   PIB pc x2.06   razón  0.93
Ventana 2000-2015
  ARG: matrícula x 1.55   PIB pc x1.29   razón  1.20
  BRA: sin dato en algún extremo
  CHL: sin dato en algún extremo
  COL: matrícula x 2.15   PIB pc x1.56   razón  1.38
  MEX: matrícula x 1.56   PIB pc x1.05   razón  1.49
  PER: sin dato en algún extremo
  URY: matrícula x 1.71   PIB pc x1.54   razón  1.11
Ventana 2000-2019
  ARG: matrícula x 1.76   PIB pc x1.20   razón  1.47
  BRA: sin dato en algún extremo
  CHL: sin dato en algún extremo
  COL: matrícula x 2.22   PIB pc x1.60   razón  1.39
  MEX: matrícula x 2.10   PIB pc x1.06   razón  1.98
  PER: sin dato en algún extremo
  URY: matrícula x 1.83   PIB pc x1.60   razón  1.14
Ventana 2005-2019
  ARG: matrícula x 1.50   PIB pc x1.14   razón  1.31
  BRA: sin dato en algún extremo
  CHL: matrícula x 1.84   PIB pc x1.35   razón  1.36
  COL: matrícula x 1.76   PIB pc x1.44   razón  1.22
  MEX: matrícula x 1.78   PIB pc x1.07   razón  1.67
  PER: sin dato en algún extremo
  URY: matrícula x 1.40   PIB pc x1.60   razón  0.88

Chile 2002-2024: matrícula 40.2 % -> 108.3 %; índice matrícula 270, índice PIB pc 166
Figura: outputs/caso-c-aspirantes-y-posiciones.png
```

(Bolivia no aparece porque no tiene ningún valor de matrícula terciaria en esta descarga.)

**La figura** muestra dos líneas que parten juntas en 100 en 2002. La gris, PIB per cápita, sube hasta cerca de 150 en 2013, se aplana, cae en 2020 y termina en 166. La morada, matrícula terciaria, acompaña a la gris los primeros años, se despega con claridad desde 2009-2010 y termina en 270. El área que se abre entre ambas es, visualmente, la tesis.

## Cómo leerlo

En las ventanas posteriores a 2000 el patrón es frecuente: la matrícula creció más rápido que el producto por habitante en Argentina, Chile, Colombia y México. Entre 2005 y 2019, la razón chilena es 1,36.

Pero hay tres cosas que deberías notar antes de entusiasmarte.

**Uruguay.** En 2005-2019 su razón es 0,88 y en 1990-2015 es 0,93. El patrón no es universal, y el signo para un mismo país depende de la ventana (en 2000-2019 da 1,14).

**México tiene la razón más alta**, 1,98 en 2000-2019, y eso se debe tanto al denominador como al numerador: su PIB per cápita apenas creció 6 %. El mismo valor del proxy puede significar «explosión de aspirantes» o «estancamiento económico». Son mecanismos distintos, con políticas distintas.

**La razón subiría en casi cualquier proceso normal de masificación.** Pasar de educar a una minoría a educar a la mitad de una cohorte multiplica la matrícula por un factor que ninguna economía iguala en el mismo plazo. Si el proxy se enciende tanto en sociedades que terminan en crisis como en sociedades que no, discrimina poco. Esa es una de las críticas serias que revisaste en [C048](../curriculum/B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md).

## Qué NO se puede concluir

- **No se puede concluir que haya sobreproducción de élites.** «Sobre» exige comparar con el número de posiciones de élite, que no medimos.
- **No se puede explicar el estallido social chileno de 2019 con esta figura.** Un solo caso, elegido sabiendo el desenlace, sin grupo de comparación y sin medir frustración ni movilización, no puede sostener esa afirmación.
- **No se puede concluir que expandir la educación superior sea dañino.** Ni siquiera miramos sus beneficios.
- **No se pueden ordenar países por «riesgo»** con la razón: la tasa inicial, la composición de la matrícula y la ventana mueven el resultado.

Vuelve ahora a tu dibujo del mecanismo. Este análisis tocó, con un proxy imperfecto, el primer eslabón. Una redacción honesta sería: *«En varios países de la muestra la matrícula terciaria creció más rápido que el PIB per cápita después de 2000; esto es compatible con la premisa inicial de la hipótesis de sobreproducción de aspirantes y no informa sobre sus eslabones posteriores»*.

## Ejercicios

**1. Mueve la ventana.** Calcula la razón para Chile entre 2010 y 2019. Antes de hacerlo, predice si será mayor o menor que la de 2005-2019 mirando la figura. ¿Qué te dice sobre reportar «la» razón chilena?

<details>
<summary>Solución</summary>

Entre 2010 y 2019 la matrícula bruta pasó de 67,0 % a 93,4 % (factor 1,39) y el PIB per cápita se multiplicó por 1,17: la razón es **1,19**, contra 1,36 en 2005-2019. No existe «la» razón chilena; existe la razón para una ventana. Cuando la reportes, la ventana forma parte del resultado, igual que la unidad.

</details>

**2. Cambia la forma funcional.** En vez de dividir factores, mide el aumento de la matrícula en puntos porcentuales entre 2000 y 2019 para México y Uruguay. ¿Se mantiene el contraste entre ambos?

<details>
<summary>Solución</summary>

México pasó de 20,5 % a 43,0 %: **+22,5 puntos**. Uruguay pasó de 33,8 % a 62,0 %: **+28,1 puntos**. Con la razón de factores México parecía mucho más extremo (1,98 contra 1,14); en puntos porcentuales, Uruguay expandió *más*. Una base baja infla los factores y un PIB estancado infla la razón. Antes de elegir la forma, pregúntate qué dice la teoría: ¿importa la cantidad de personas nuevas compitiendo o la velocidad relativa?

</details>

**3. Diseña la prueba que falta.** Elige uno de los eslabones no medidos y propón: una variable observable, una fuente plausible para Chile y el resultado que te haría abandonar la hipótesis.

<details>
<summary>Solución posible</summary>

Eslabón: frustración de aspirantes. Variable: proporción de titulados de 25 a 34 años que trabaja en ocupaciones que no requieren título, por cohorte. Fuentes a examinar: la encuesta CASEN o la Encuesta Nacional de Empleo del INE, verificando antes que la codificación de ocupaciones sea comparable en el tiempo. Resultado que debilitaría seriamente la hipótesis: que esa proporción se haya mantenido estable o haya bajado mientras la matrícula se expandía. Tu respuesta puede ser otra; es buena si la tercera parte, la que dice cuándo pierdes, está escrita con la misma precisión que las dos primeras.

</details>

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Cruzas matrícula en educación superior con producto por habitante.
> - Calculas cuánto creció una cosa en relación con la otra.
> - Usas las mismas ventanas de años para todos los países.
> - Miras la trayectoria completa de Chile.
> - El indicador no mide posiciones de élite, así que no prueba que sobren aspirantes.
>
> **Si te quedas con una sola idea:** medir un eslabón de un mecanismo no es haber demostrado el mecanismo entero.
>
> 💡 **Tip:** Lee la sección de lo que no se puede concluir antes de redactar tu propia conclusión.
<!-- /resumen -->

## Para seguir

- [C047, índices compuestos y sensibilidad](../curriculum/B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md): qué pasa cuando combinas varios proxies como este.
- [C084, el pronóstico de 2010 para Estados Unidos](../curriculum/B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md): la versión ambiciosa de esta pregunta.
- Etapa anterior: [caso B](b-desigualdad-con-huecos.md). Siguiente: [caso D, población logística](d-poblacion-logistica.md).
