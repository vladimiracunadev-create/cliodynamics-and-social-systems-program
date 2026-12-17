<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C083 · La bomba de riqueza y la redistribución del ingreso](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C049 · Dinámica de sistemas →](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
<!-- /nav -->

# C084 · Estados Unidos y el pronóstico de 2010 para 2010–2020

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la inestabilidad aumentó en la dirección anunciada en 2010, pero la formulación admitía márgenes amplios, la evaluación principal fue hecha por el propio autor con un colaborador y un solo acierto no identifica el mecanismo.

![Documento anotado con la frase central del pronóstico de Turchin de 2010: tiene dirección, horizonte y población; la variable es ambigua y faltan magnitud y probabilidad.](../../assets/diagramas/clases/C084.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De un caso poco común: un pronóstico histórico escrito antes de que ocurrieran los hechos. En 2010 Peter Turchin advirtió que la década siguiente sería más inestable en Estados Unidos y Europa occidental. La clase enseña a ponerle nota a ese pronóstico sin dejarse impresionar por lo que pasó después.
>
> **Piénsalo así.** Si en marzo le dices a alguien «este año vas a tener problemas con la casa» y en octubre se le rompe el calefón, parece que acertaste. Pero no dijiste qué problema, ni con qué probabilidad, ni cuántas casas pasan un año entero sin ninguno.
>
> **Al terminar vas a poder** evaluar un pronóstico que ya venció y redactar uno nuevo de manera que después se pueda saber, sin discusión, si se cumplió.
<!-- /intro -->

## 🏛️ Caso de apertura

Haz el esfuerzo de situarte en enero de 2010. La crisis financiera ha producido la recesión más profunda desde la Gran Depresión, el desempleo estadounidense ronda el 10 %, el movimiento Tea Party crece y no han ocurrido todavía Occupy Wall Street, Ferguson, la elección de 2016, la pandemia ni las protestas tras la muerte de George Floyd. Te muestran la frase central del pronóstico: la década siguiente será probablemente un periodo de inestabilidad creciente en Estados Unidos y Europa occidental.

Antes de seguir, contesta tres preguntas por escrito. Primera: ¿qué probabilidad le asignas tú, en enero de 2010, a que esa frase resulte verdadera? Segunda: ¿qué tendría que ocurrir para que, en enero de 2021, la declararas falsa? Tercera: ¿cuánto de tu probabilidad proviene de la teoría y cuánto de saber que acaba de haber una crisis financiera grave?

El ejercicio es difícil porque ya conoces el final, pero deja ver la estructura del problema. El pronóstico tiene una **dirección** clara, al alza. Tiene un **horizonte** razonablemente definido, una década. Tiene una **población** amplia: Estados Unidos y Europa occidental. No tiene una **magnitud** precisa ni una **probabilidad** numérica; «probablemente» es compatible con 55 % y con 90 %. Y la **variable**, inestabilidad política, admite varias mediciones.

El trasfondo de la afirmación era un trabajo más largo. Turchin había reunido una base de datos de episodios de violencia política en Estados Unidos entre 1780 y 2010, en la que identificaba máximos alrededor de 1870, 1920 y 1970, con un componente oscilatorio de unos cincuenta años superpuesto a un movimiento secular más largo; el estudio se publicó en 2012 (Turchin, 2012). Una extrapolación mecánica del componente de cincuenta años situaba el siguiente máximo en torno a 2020. El argumento estructural añadía una razón: los indicadores de presión llevaban décadas subiendo.

El contraste con el caso conductor del bloque es instructivo. Sobre Inglaterra en 1640 y Francia en 1789 la teoría solo puede hablar después. Sobre Estados Unidos en 2020 habló antes. Esa diferencia vale mucho. La clase trata de averiguar exactamente cuánto.

## 🎯 Propósito

Las tres preguntas del caso de apertura, la probabilidad que le habrías dado en enero de 2010, lo que la habría refutado y cuánto debías a la teoría, son las mismas que cualquiera debería hacerle a un pronóstico. En febrero de 2010, *Nature* publicó una carta breve de Peter Turchin, «Political instability may be a contributor in the coming decade». Advertía que la década siguiente sería probablemente un periodo de inestabilidad creciente en Estados Unidos y Europa occidental, y apoyaba la advertencia en indicadores estructural-demográficos: salarios estancados, brecha creciente de riqueza, sobreproducción de jóvenes con títulos avanzados y deuda pública en aumento (Turchin, 2010). Diez años después, con protestas masivas en 2020 y el asalto al Capitolio el 6 de enero de 2021, la carta se había convertido en la pieza de evidencia más citada a favor de la cliodinámica.

Es un caso excepcional para un curso, porque rara vez una teoría histórica pone algo por escrito antes de que ocurra. También es peligroso, porque el desenlace fue tan visible que invita a saltarse lo que habría que preguntarle a cualquier pronóstico: qué se predijo exactamente, con qué probabilidad, contra qué alternativa, medido por quién y con qué datos.

En esta clase vas a evaluar un pronóstico ya vencido con un procedimiento que habría podido darle mala nota, y vas a redactar uno nuevo de manera que su evaluación futura no dependa de la buena voluntad del evaluador. Trabajarás con el texto de 2010, con la evaluación retrospectiva publicada en 2020, con reglas de puntuación y con una simulación sobre el papel del punto de partida. La clase cierra el recorrido del bloque: la teoría, sus componentes, los índices, las críticas, los ciclos y la redistribución se encuentran aquí con un resultado.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** un pronóstico en población, variable, dirección, magnitud, horizonte y probabilidad, e identificar qué elementos faltan.
2. **Reconstruir** la operacionalización estructural-demográfica para Estados Unidos y sus diferencias con la versión agraria.
3. **Evaluar** un pronóstico frente a líneas de base de persistencia, reversión a la media y tasa histórica.
4. **Calcular** puntajes de Brier para pronósticos rivales y explicar qué puede concluirse con muy pocas observaciones.
5. **Demostrar con simulación** cómo la probabilidad de acertar «aumentará» depende del punto de partida.
6. **Distinguir** acierto del pronóstico, validación del índice y confirmación del mecanismo.
7. **Redactar** un pronóstico prerregistrable con criterio de resolución.

**Prerrequisitos:** [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) a [C048](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md), [C083](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md); probabilidad e intervalos ([C022](../B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)); series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)). Se conecta con escenarios e incertidumbre ([C070](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md)) y con aprendizaje automático para conflicto ([C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md)).

## 🧩 Conceptos clave

**Criterio de resolución.** Es la regla que, llegada la fecha, dice si el pronóstico se cumplió o no. Se escribe al emitir el pronóstico e incluye la fuente de datos, la variable, el umbral, la fecha de corte y qué hacer si la fuente se revisa. «Habrá mayor turbulencia política» no tiene criterio de resolución: casi cualquier década ofrece material para declararlo cumplido.

**Línea de base.** Es lo que pronosticaría una regla simple, sin usar la teoría que se evalúa. Sirve para saber si acertar fue mérito de la teoría o habría salido gratis. Las más usadas son la tasa histórica del evento, la persistencia (que mañana sea igual que hoy) y la reversión hacia la media de largo plazo, siempre calculadas con la información disponible el día en que se emitió el pronóstico. Compararse con «no saber nada», cuando existía una regla trivial mejor, infla el mérito.

**Calibración.** Es que las probabilidades anunciadas coincidan con las frecuencias reales. Si dijiste «70 %» en cien ocasiones, debería haber ocurrido en cerca de setenta. Por eso es una propiedad de una serie de pronósticos y no de uno solo: quien acertó una vez diciendo 95 % no ha demostrado estar calibrado.

**Acierto direccional.** Es acertar el signo del cambio: dijiste que subiría y subió. Se comprueba comparando el valor de la variable en una ventana final con el de una ventana de referencia, ambas definidas antes. Cuidado con elegir la ventana de referencia después, por ejemplo el año más tranquilo que haya, porque entonces el acierto puede ser producto de la elección.

**Indicador de tensión política.** Es el índice compuesto que combina potencial de movilización popular, competencia de élites y estrés fiscal. Para ser algo más que un dibujo, debe poder reproducirse: la función, las series y la normalización con que se calcula tienen que estar a disposición de un tercero (véase [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md)). Una curva publicada sin datos ni código se puede mirar, pero no auditar.

**Confirmación del mecanismo.** Es el apoyo que recibe la explicación causal, que es distinto del que recibe la predicción. Se necesita que los componentes se movieran como decía la teoría, en el orden temporal predicho, y que las rivales hubieran dado menos probabilidad a lo observado. Una protesta que sube por un choque sanitario sin precedente puede cumplir la predicción y aportar poco al mecanismo.

## 📖 Desarrollo

### Origen intelectual: pronosticar la política

La ambición de pronosticar la política con métodos explícitos tiene una historia anterior a la cliodinámica y una advertencia célebre. Philip Tetlock siguió durante años decenas de miles de predicciones de expertos políticos y encontró que su desempeño promedio era modesto, con frecuencia superado por reglas estadísticas simples, y que el estilo de razonamiento importaba más que la reputación (Tetlock, 2005). Cualquier pronóstico basado en una gran teoría debe leerse con ese resultado en mente.

En paralelo, la ciencia política desarrolló sistemas de alerta. El modelo global del Political Instability Task Force, en cuya elaboración participó Goldstone, mostró que pocas variables, con el tipo de régimen en un lugar central, discriminaban inicios de inestabilidad con dos años de antelación (Goldstone et al., 2010). Turchin, Gavrilets y Goldstone argumentaron después que la predicción de quiebras estatales requiere articular modelos de escalas distintas: presiones estructurales de largo plazo, dinámicas de coalición de plazo medio y procesos de movilización de corto plazo (Turchin et al., 2017). Esa distinción será útil para evaluar 2010, porque el pronóstico pertenece a la primera escala y varios de los sucesos que se citan a su favor pertenecen a la tercera.

### Mecanismo: la teoría trasladada a una economía industrial

La versión estadounidense de la TED, desarrollada por extenso en *Ages of Discord*, conserva la arquitectura de tres componentes y cambia sus materiales (Turchin, 2016). El potencial popular se apoya en el salario relativo, la urbanización y el peso de los adultos jóvenes. La competencia de élites se apoya en la relación entre el ingreso de la cima, el tamaño del estrato superior y la producción de credenciales avanzadas. El estrés estatal combina deuda pública y desconfianza en el gobierno. La bomba de riqueza de [C083](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md) es el flujo que conecta los dos primeros.

```mermaid
flowchart TD
    A["Desde fines de los 70: cae el salario relativo"] --> B["Potencial de movilización popular"]
    A --> C["Sube el ingreso de la cima"]
    C --> D["Más aspirantes con credenciales y fortunas"]
    D --> E["Competencia dentro de la élite y polarización"]
    F["Deuda pública en alza y confianza en baja"] --> G["Estrés estatal"]
    B --> H["Indicador de tensión política"]
    E --> H
    G --> H
    H --> I["Pronóstico 2010: inestabilidad creciente en la década"]
    J["Choques de corto plazo: pandemia, casos de violencia policial, elecciones"] --> K["Episodios observados 2020-2021"]
    I -.->|"fija el riesgo de fondo"| K
    L["Rivales: polarización, redes sociales, reacción cultural"] -.-> K
```

Léelo de izquierda a derecha: los tres componentes alimentan el indicador, y el indicador sustenta el pronóstico. El diagrama separa con líneas punteadas lo que la teoría no produce por sí sola. El pronóstico fija, en el mejor caso, un riesgo de fondo. Los episodios concretos pasan por choques de corto plazo y son compatibles con mecanismos rivales: polarización partidista con causas propias, cambios en la tecnología de comunicación, reacción cultural a la diversificación demográfica. Parte de esos rivales puede reinterpretarse como consecuencia de la competencia de élites. Cuando esa reinterpretación se hace después del hecho, no añade apoyo a la teoría.

### Medición: la evaluación retrospectiva

En 2020, Turchin y Andrey Korotayev publicaron en *PLOS ONE* una evaluación del pronóstico (Turchin y Korotayev, 2020). Usaron el Cross-National Time-Series Data Archive, una base de eventos de uso extendido (se construye a partir de prensa y registra, año por año y país por país, manifestaciones, disturbios y otros sucesos), y examinaron indicadores como manifestaciones antigubernamentales y disturbios para Estados Unidos, el Reino Unido y varios países grandes de Europa occidental. Informan que esas medidas aumentaron con fuerza durante la década de 2010 en los países estudiados, y subrayan que el pronóstico no era una extrapolación de la tendencia inmediata, porque en los años previos a 2010 varias de esas series venían a la baja.

El ejercicio tiene méritos claros. Se hizo, cosa poco habitual. Usó una fuente externa a los autores. Y el argumento sobre la tendencia previa es pertinente: una regla de persistencia ingenua no habría anunciado un aumento.

Un árbitro pediría, además, seis cosas. Primero, **independencia**: la evaluación fue realizada por el autor del pronóstico con un colaborador cercano al programa, y la elección de variables y ventanas después de conocer la década es un grado de libertad. Segundo, **cobertura mediática**: las bases de eventos construidas a partir de prensa son sensibles a cambios en la producción y digitalización de noticias, que fueron grandes en ese periodo. Tercero, **pluralidad de medidas**: manifestaciones, disturbios, violencia política letal, terrorismo doméstico y crisis constitucionales no tienen por qué moverse juntos, y conviene informar todas. Cuarto, **línea de base de reversión** (la tendencia de una serie a volver hacia su promedio de largo plazo): si las series partían de niveles bajos para su historia, un aumento tenía probabilidad alta por razones puramente estadísticas. Quinto, **casos de control**: cuánto aumentó la protesta en países donde los indicadores estructurales no anunciaban tensión, porque la década de 2010 fue de movilización elevada en muchas regiones del mundo. Sexto, **el índice mismo**: acertar en la dirección de la inestabilidad no valida la curva del indicador de tensión salvo que se muestre que sus variaciones entre países o subperiodos ordenan las variaciones de la inestabilidad.

### Variantes: qué cuenta como «acertó»

Del mismo pronóstico pueden derivarse afirmaciones de exigencia creciente, y conviene evaluarlas por separado.

*Nivel 1, direccional.* La inestabilidad en Estados Unidos fue mayor en la segunda mitad de la década de 2010 y en 2020 que en la década anterior, según medidas de protesta y disturbios. Esta afirmación recibe apoyo sólido.

*Nivel 2, de magnitud.* El aumento fue excepcional respecto de la historia de la propia serie, comparable a máximos anteriores. Depende de la medida: en participación en protestas, 2020 fue extraordinario; en muertes por violencia política interna, la comparación con fines de la década de 1860 o incluso con otros máximos históricos es muy distinta.

*Nivel 3, de localización temporal.* El máximo estaría en torno a 2020. Esta lectura combina la carta con la extrapolación del componente de cincuenta años. Un máximo, sin embargo, solo puede identificarse años después, cuando se sabe que la serie bajó y no volvió a superar ese nivel. A la fecha de redacción de esta clase, esa resolución sigue siendo prematura.

*Nivel 4, comparativo.* Los países o periodos con mayor tensión estructural medida tuvieron mayores aumentos de inestabilidad. Este es el contraste que más informaría sobre la teoría y el que menos ha sido hecho.

*Nivel 5, causal.* El aumento se produjo por los canales propuestos: salario relativo, competencia de élites, estrés fiscal. Requiere evidencia sobre los eslabones y descarte relativo de rivales. Está abierto.

La mayor parte de la discusión pública pasa del nivel 1 al nivel 5 en una frase.

### Frontera: pronósticos reflexivos, raros y únicos

Tres dificultades afectan a cualquier sucesor del pronóstico de 2010. La primera es la **rareza**. Los eventos que más interesan, guerra civil o quiebre constitucional en una democracia rica, tienen tasas base muy bajas, de modo que se necesitarían muchísimos casos para evaluar si un 15 % anunciado estaba bien calibrado. Con un país y una década, la información es mínima.

La segunda es la **reflexividad**. Un pronóstico político publicado puede alterar la conducta que predice, movilizando a quienes lo temen o a quienes lo desean. Turchin ha sostenido explícitamente que el objetivo de identificar la trayectoria es poder desviarla (Turchin, 2023). Esa es una posición razonable que crea un problema de evaluación: si la crisis no llega, habrá que distinguir entre error y prevención.

La tercera es el **techo de predictibilidad**. Incluso en la predicción de conflictos con datos contemporáneos abundantes, la capacidad de anticipar inicios es limitada, y modelos con variables significativas pueden predecir mal fuera de muestra (Ward et al., 2010; Cederman y Weidmann, 2017). La respuesta constructiva es emitir muchos pronósticos pequeños, con probabilidades y criterios de resolución, sobre horizontes y unidades donde puedan acumularse aciertos y errores. El trabajo posterior de Tetlock con torneos de predicción muestra que ese formato permite medir habilidad y mejorarla (Tetlock y Gardner, 2015).

## 🧮 Ejemplo trabajado

![Recta con el puntaje de Brier de cuatro pronosticadores ficticios: reversión a la media 0,079, estructural 0,136, tasa histórica 0,210 y persistencia 0,390.](../../assets/diagramas/clases/C084-ejemplo.svg)

Construiremos un torneo **ficticio** para aprender a puntuar. Cuatro pronosticadores asignan, al comienzo de una década, la probabilidad de que la protesta antigubernamental aumente en cada uno de ocho países sintéticos. Las probabilidades y los resultados son inventados; ninguna cifra corresponde a Turchin ni a países reales.

| País | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| Resultado (1 = aumentó) | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| Estructural | 0,85 | 0,80 | 0,70 | 0,60 | 0,75 | 0,65 | 0,55 | 0,70 |
| Tasa histórica | 0,60 | 0,60 | 0,60 | 0,60 | 0,60 | 0,60 | 0,60 | 0,60 |
| Reversión a la media | 0,80 | 0,75 | 0,80 | 0,35 | 0,70 | 0,75 | 0,30 | 0,65 |
| Persistencia ingenua | 0,30 | 0,30 | 0,30 | 0,30 | 0,30 | 0,30 | 0,30 | 0,30 |

**Paso 1. El recuento de aciertos.** Aumentó en 6 de 8 países, un 75 %. El pronosticador estructural asignó más de 0,5 a los ocho, de modo que «acertó» seis. Dicho así, parece muy bueno. Pero alguien que dijera «aumentará» en todos habría acertado lo mismo.

**Paso 2. Brier del estructural.** Los errores cuadrados son

$$
0{,}0225;\ 0{,}04;\ 0{,}09;\ 0{,}36;\ 0{,}0625;\ 0{,}1225;\ 0{,}3025;\ 0{,}09,
$$

cuya suma es $1{,}09$, de modo que

$$
B_{estr}=\frac{1{,}09}{8}\approx0{,}136.
$$

**Paso 3. Brier de la tasa histórica.** Con 0,60 en todos, los seis aumentos aportan $0{,}16$ cada uno y los dos no aumentos $0{,}36$:

$$
B_{hist}=\frac{6\times0{,}16+2\times0{,}36}{8}=\frac{1{,}68}{8}=0{,}210.
$$

El estructural supera con claridad a la tasa histórica.

**Paso 4. Brier de la persistencia ingenua.** Con 0,30, es decir «lo tranquilo seguirá tranquilo»: $(6\times0{,}49+2\times0{,}09)/8=3{,}12/8=0{,}390$. Ganarle a este rival es fácil, y por eso haberlo elegido como única comparación habría sido engañoso.

**Paso 5. Brier de la reversión a la media.** Este pronosticador no sabe nada de élites ni de salarios. Solo mira cuán bajo estaba cada país respecto de su promedio histórico. Sus errores cuadrados son

$$
0{,}04;\ 0{,}0625;\ 0{,}04;\ 0{,}1225;\ 0{,}09;\ 0{,}0625;\ 0{,}09;\ 0{,}1225,
$$

que suman $0{,}63$, con lo que $B_{rev}\approx0{,}079$. **Gana el torneo.** La mayor parte de su ventaja viene de D y G, los dos países sin aumento, que ya estaban altos y a los que asignó probabilidades bajas.

**Paso 6. Puntaje de habilidad.** Respecto de la tasa histórica, la habilidad $1-B/B_{hist}$ es $1-0{,}136/0{,}210\approx0{,}35$ para el estructural y $1-0{,}079/0{,}210\approx0{,}62$ para la reversión. La misma cuenta contra la persistencia daría al estructural $1-0{,}136/0{,}390\approx0{,}65$. **La elección de la línea de base casi duplica el mérito aparente.**

**Paso 7. Cuánto pesa la muestra.** Eliminemos el país G. El Brier estructural pasa a $(1{,}09-0{,}3025)/7\approx0{,}113$ y el de reversión a $(0{,}63-0{,}09)/7\approx0{,}077$. Un solo país mueve el primero en más de dos centésimas. Además, si los ocho países comparten un choque global, no son ocho observaciones independientes; en el extremo, son una.

**Paso 8. Redactar.** «En el torneo ficticio, el pronóstico estructural supera a la tasa histórica (habilidad 0,35) y queda por detrás de una regla de reversión a la media. Con ocho países posiblemente dependientes, ninguna de las diferencias debe tratarse como estable. El resultado es compatible con que la teoría identificara un periodo de riesgo y es insuficiente para atribuir el acierto a sus variables».

## 💻 Práctica en código

El programa aísla el problema del punto de partida. Genera series de «inestabilidad por década» que no tienen ninguna estructura más allá de una persistencia moderada alrededor de una media, sin salarios, élites ni fisco. Después calcula con qué frecuencia el pronóstico «la década siguiente será más inestable» resulta verdadero según lo bajo o alto que esté el nivel en el momento de emitirlo.

```python
import random

def simular(rng, n=200_000, rho=0.5):
    x, out = 0.0, []
    s = (1 - rho ** 2) ** 0.5
    for _ in range(n):
        x = rho * x + s * rng.gauss(0, 1)
        out.append(x)
    return out

cortes = [(-9, -1.0, "muy bajo"), (-1.0, -0.3, "bajo"), (-0.3, 0.3, "medio"),
          (0.3, 1.0, "alto"), (1.0, 9, "muy alto")]

for rho in (0.0, 0.5, 0.9):
    serie = simular(random.Random(84), rho=rho)
    pares = list(zip(serie, serie[1:]))
    total = sum(b > a for a, b in pares) / len(pares)
    print(f"persistencia rho={rho:.1f}   P(aumenta), sin condicionar: {100*total:5.1f} %")
    for lo, hi, nombre in cortes:
        sub = [(a, b) for a, b in pares if lo <= a < hi]
        p = sum(b > a for a, b in sub) / len(sub)
        print(f"   punto de partida {nombre:9s} P(la decada siguiente es peor) = {100*p:5.1f} %")
```

La línea sin condicionar ronda el 50 % en los tres casos, como debe ser en una serie estacionaria. El desglose es lo importante. Partiendo de un nivel muy bajo, la probabilidad de que la década siguiente sea peor es muy alta; partiendo de uno muy alto, es muy baja. El efecto es máximo con persistencia nula y se atenúa a medida que la serie se vuelve más persistente, pero no desaparece.

La consecuencia para el caso es directa. **Un pronóstico de aumento emitido desde un nivel históricamente bajo recibe crédito estadístico gratis.** El argumento de que la tendencia previa era descendente, usado para mostrar que el pronóstico no era trivial, es compatible con esto: derrota a la extrapolación de tendencia y deja en pie a la reversión a la media. Saber cuál es el caso requiere situar el nivel de 2010 en la distribución histórica de cada medida.

Como extensión, sustituye el proceso por una sinusoide de periodo cinco décadas más ruido y comprueba cuánto acierta un pronosticador que conoce solo la fase. Después pregúntate qué parte de la carta de 2010 podría haber escrito ese pronosticador.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas firmes. El pronóstico fue emitido y publicado antes de los hechos, en una revista de alta visibilidad, con dirección y horizonte reconocibles (Turchin, 2010), y en un campo donde casi todo el ajuste es retrospectivo eso es un activo real. Y varias medidas de protesta y disturbios en Estados Unidos fueron marcadamente más altas hacia el final de la década que a su comienzo o que en la década anterior: Turchin y Korotayev (2020) lo documentan con una base externa, y el dato es congruente con lo ampliamente registrado sobre 2020.

Con menos seguridad, el pronóstico contenía información no trivial: no se seguía de extrapolar la tendencia inmediata. Falta cuantificar cuánto se seguía de reglas simples alternativas, como la reversión desde niveles bajos, el antecedente de una crisis financiera grave o una tendencia de polarización ya visible en 2010.

La discusión empieza al preguntar si el acierto valida la teoría estructural-demográfica. La objeción, en su versión fuerte, dice que se evaluó una proposición direccional y amplia en una década que resultó de movilización elevada en buena parte del mundo, incluidos países con perfiles estructurales muy distintos; una predicción que muchas teorías habrían hecho, o que un choque global habría cumplido por ellas, discrimina poco. La defensa, en su versión fuerte, responde que la teoría dio *razones* específicas antes de los hechos y que los componentes señalados siguieron deteriorándose. Se discute también la localización de un máximo en torno a 2020 y la existencia de un componente regular de cincuenta años: la serie estadounidense contiene muy pocas oscilaciones de esa longitud, con los problemas estadísticos de [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md).

Lo que no se puede concluir es que la violencia política siga un calendario, que el indicador de tensión permita estimar la probabilidad de una guerra civil en Estados Unidos, ni que el episodio autorice pronósticos de fecha para otros países. Tampoco se puede decir que el pronóstico haya fracasado porque su autor lo evaluó o porque fuera poco preciso: la falta de precisión reduce cuánto puede aprenderse de él, lo que es distinto de mostrar que era falso.

## 🌎 Desde Chile y América Latina

El contraste chileno es casi un experimento de pensamiento para esta clase. A comienzos de la década de 2010, Chile era presentado con frecuencia como el caso de éxito regional: ingreso en la OCDE en 2010, crecimiento, reducción de la pobreza e instituciones estables. En octubre de 2019 vivió la mayor crisis de orden público desde el retorno a la democracia, seguida de dos procesos constituyentes cuyas propuestas fueron rechazadas en plebiscito, en 2022 y 2023.

¿Habría dado alarma un indicador estructural-demográfico en 2010? Es posible construir el argumento: concentración del ingreso muy alta, expansión acelerada de la matrícula superior con endeudamiento, movilizaciones estudiantiles en 2006 y 2011, confianza en instituciones políticas en descenso. Es posible construir también el contrario: estrés fiscal mínimo, con deuda pública bajísima y ahorro soberano acumulado durante el auge del cobre, lo que en una versión multiplicativa debería haber mantenido el producto en niveles moderados. El informe del PNUD de 2017 sobre desigualdad describió con detalle malestar por trato, privilegios y distancia entre élites y ciudadanía, dos años antes del estallido (PNUD, 2017), y aun así sería abusivo llamarlo un pronóstico.

Ese par de argumentos es la lección. **Después de octubre de 2019, cualquiera de los dos índices puede ser presentado como el que la teoría habría construido, o como prueba de que la teoría falla.** Lo que habría resuelto la cuestión es un documento fechado en 2010 que dijera qué componentes, con qué fuentes, qué umbral y qué resultado. Ese documento puede escribirse hoy para 2036.

Para la región hay además una advertencia sobre datos. Las bases internacionales de eventos construidas con prensa en inglés cubren de manera desigual a América Latina, y en particular a sus ciudades intermedias y zonas rurales. Un pronóstico regional cuyo criterio de resolución dependa de una sola de esas bases heredará sus puntos ciegos, de modo que conviene prerregistrar al menos una fuente en castellano junto a la internacional.

## 🛠️ Taller y ejercicios

**Taller: el sobre cerrado.** Redacta un pronóstico estructural-demográfico a cinco años para un país latinoamericano. El documento, de dos páginas, debe contener: variable de resultado con fuente y umbral; probabilidad numérica; componentes medidos hoy, con fuentes; probabilidad que asignarían tres líneas de base (tasa histórica, persistencia y reversión); la predicción de una teoría rival; regla de resolución, incluido qué hacer si la fuente deja de publicarse; y una cláusula sobre reflexividad. Después deja pasar unos días y ponte en el papel de árbitro: inventa tres desenlaces ambiguos para comprobar si tu texto permite decidirlos, y reescribe lo que haga falta. Guarda el documento revisado con fecha, por ejemplo en el repositorio del curso. Si lo haces con otras personas, intercambien los documentos para que el árbitro sea alguien que no los escribió.

**Ejercicio 1 (básico).** Descompón en población, variable, dirección, magnitud, horizonte y probabilidad la frase: «Es muy posible que en los próximos años Europa oriental viva convulsiones importantes». Indica qué falta.

<details>
<summary>Solución</summary>

Población: Europa oriental, sin lista de países. Variable: «convulsiones», sin definición. Dirección: implícitamente al alza. Magnitud: «importantes», sin umbral. Horizonte: «los próximos años», sin fecha. Probabilidad: «muy posible», sin número. Falta además fuente y regla de resolución. En esta forma, el pronóstico no puede resultar falso.

</details>

**Ejercicio 2 (básico-intermedio).** Un pronosticador asigna 0,90 a un evento que ocurre y 0,90 a otro que no ocurre. Otro asigna 0,60 a ambos. Calcula sus puntajes de Brier y comenta.

<details>
<summary>Solución</summary>

Primero: $(0{,}01+0{,}81)/2=0{,}41$. Segundo: $(0{,}16+0{,}36)/2=0{,}26$. El segundo obtiene mejor puntaje. Con un acierto y un error, la confianza alta se castiga más de lo que se premia. La regla de Brier desincentiva exagerar la certeza.

</details>

**Ejercicio 3 (intermedio).** En el torneo ficticio, ¿qué puntaje de Brier obtendría un pronosticador que asignara a todos los países la frecuencia observada *ex post*, 0,75? ¿Por qué no es una línea de base legítima?

<details>
<summary>Solución</summary>

$(6\times0{,}0625+2\times0{,}5625)/8=(0{,}375+1{,}125)/8=0{,}1875$. No es legítima porque usa información que solo se conoce al final de la década: la proporción de países donde hubo aumento. Las líneas de base deben calcularse con lo disponible al emitir el pronóstico.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo muestra que las manifestaciones registradas en una base de prensa se triplicaron entre 2009 y 2019 en un país donde se había pronosticado inestabilidad. Propón tres comprobaciones antes de contar esto como acierto.

<details>
<summary>Solución</summary>

Primera: verificar si cambió la cobertura de la base, por ejemplo comparando con el volumen total de noticias o con eventos cuya frecuencia real no debería haber cambiado. Segunda: situar 2009 en la distribución histórica, para saber si se partía de un mínimo y cuánto aumento predecía la reversión. Tercera: comparar con países de la misma región sin alarma estructural previa, para separar un movimiento global de uno atribuible a las condiciones del país. Conviene añadir una fuente independiente de la prensa, como registros policiales o de autorizaciones.

</details>

**Ejercicio 5 (avanzado).** Argumenta cómo debería evaluarse un pronóstico que dice: «Con probabilidad 0,30 habrá un quiebre constitucional antes de 2040 salvo que se adopten reformas redistributivas». Identifica dos problemas y propón una reformulación evaluable.

<details>
<summary>Solución</summary>

Primer problema: es condicional a una intervención cuya ocurrencia es endógena y cuya definición es vaga; cualquier reforma parcial puede invocarse si no hay quiebre. Segundo: un evento único con probabilidad 0,30 apenas informa sobre calibración, ocurra o no. Reformulación: definir reforma con umbrales observables y emitir dos probabilidades, una para cada rama; definir quiebre constitucional con una fuente externa; y acompañar el evento raro con indicadores intermedios resolubles cada dos años, a los que también se asignen probabilidades, de modo que se acumule un historial de puntuaciones.

</details>

## ⚠️ Errores frecuentes

**Contar el acierto direccional como validación del modelo.** Que la inestabilidad subiera es compatible con muchos modelos. Validar el índice exige que sus variaciones ordenen resultados.

**Comparar solo contra la línea de base más débil.** La persistencia desde un nivel bajo es un rival fácil. La reversión a la media suele ser el rival pertinente.

**Atribuir al pronóstico los detalles del desenlace.** La carta de 2010 no anticipó una pandemia, un caso específico de violencia policial ni el asalto al Capitolio. Citar esos hechos como si hubieran sido predichos confunde riesgo de fondo y acontecimiento.

**Mezclar el texto de 2010 con trabajos posteriores.** La carta, el artículo de 2012, el libro de 2016 y el de 2023 contienen afirmaciones de distinta fecha y precisión. Cada una debe evaluarse con lo que se sabía cuando fue escrita.

**Declarar un máximo en tiempo real.** Que un año haya sido el peor hasta ahora no lo convierte en el pico de un ciclo.

**Dar por irrefutable lo reflexivo.** Si toda crisis confirma la teoría y toda ausencia de crisis se atribuye a la prevención, el programa deja de aprender. La salida son indicadores intermedios con resolución propia.

## ✅ Autoevaluación y rúbrica

Imagina que alguien afirma «la teoría lo predijo en 2010, así que funciona». Escribe tu respuesta sin mirar la clase, apoyándote en estas preguntas:

1. ¿Qué elementos de un pronóstico evaluable tenía la carta de 2010 y cuáles le faltaban?
2. ¿Qué muestra la evaluación de Turchin y Korotayev y qué pediría un árbitro para darla por sólida?
3. ¿Por qué la reversión a la media es una línea de base más exigente que la persistencia en este caso?
4. ¿Qué diferencia hay entre los niveles direccional, comparativo y causal de la afirmación «acertó»?
5. ¿Cómo complica la reflexividad la evaluación y qué diseño la mitiga?
6. Vuelve a la probabilidad que escribiste situándote en enero de 2010. ¿Qué puntaje de Brier te corresponde según tu propio criterio de resolución, y qué aprendes de haberlo fijado conociendo el final?

El pronóstico del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Criterio de resolución | 30 % | Interpretativo | Fuente, umbral y fecha | Resiste los tres desenlaces ambiguos |
| Probabilidad y líneas de base | 25 % | Sin número | Número y una línea de base | Número y tres líneas de base justificadas |
| Vínculo con la teoría | 25 % | Invoca la TED en general | Componentes medidos con fuente | Predicción divergente de una rival |
| Reflexividad y contingencias | 20 % | No se mencionan | Cláusula explícita | Indicadores intermedios resolubles |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un pronóstico útil dice de antemano cómo se va a decidir si acertó.
> - Hay que compararlo con lo que habría dicho una regla simple.
> - Acertar la dirección no valida todo el modelo.
> - No se le pueden atribuir hechos concretos que nunca anticipó.
> - Cada texto se juzga con lo que se sabía cuando fue escrito.
>
> **Si te quedas con una sola idea:** un pronóstico que se puede declarar cumplido pase lo que pase no pronostica nada.
>
> 💡 **Tip:** Antes de leer la evaluación, anota qué nota le pondrías tú hoy. Compárala al final y fíjate qué te hizo cambiar.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Turchin, P. (2010). *Political instability may be a contributor in the coming decade*. Nature. — El pronóstico original, de una página. Leer antes que cualquier comentario y subrayar qué está afirmado y qué no.
- Turchin, P. (2012). *Dynamics of political instability in the United States, 1780–2010*. Journal of Peace Research. — La base histórica y el componente de cincuenta años. Leer la construcción de la base de episodios antes que el análisis espectral.
- Turchin, P. (2016). *Ages of Discord: A Structural-Demographic Analysis of American History*. Beresta Books. — Operacionalización completa para Estados Unidos. Leer los capítulos sobre el indicador de tensión con la plantilla de [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md).
- Turchin, P., Korotayev, A. (2020). *The 2010 structural-demographic forecast for the 2010–2020 decade: A retrospective assessment*. PLoS ONE. — La evaluación principal. Leer los métodos preguntando cuándo se eligió cada variable y cada ventana.
- Turchin, P., Gavrilets, S., Goldstone, J. A. (2017). *Linking "micro" to "macro" models of state breakdown to improve methods for political forecasting*. Cliodynamics. — Distinción de escalas temporales en la predicción. Leer para ubicar qué parte del problema aborda cada modelo.
- Turchin, P. (2023). *End Times: Elites, Counter-Elites, and the Path of Political Disintegration*. Penguin Press. — La lectura del autor después de los hechos. Leer separando afirmaciones anteriores y posteriores a 2020.
- Tetlock, P. E. (2005). *Expert Political Judgment: How Good Is It? How Can We Know?* Princeton University Press. — Cómo se evalúan pronósticos políticos. Leer el método de puntuación.
- Tetlock, P. E., Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown. — Torneos de predicción y mejora de la calibración. Leer como guía para el taller.
- Goldstone, J. A., Bates, R. H., Epstein, D. L., et al. (2010). *A global model for forecasting political instability*. American Journal of Political Science. — Alternativa de corto plazo con pocas variables. Leer qué discrimina y con qué diseño.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Evaluación fuera de muestra. Leer antes de dar por validado un índice.
- Cederman, L.-E., Weidmann, N. B. (2017). *Predicting armed conflict: Time to adjust our expectations?* Science. — Techo de predictibilidad. Leer con la pregunta de qué precisión sería razonable exigir a la TED.
- PNUD (2017). *Desiguales: orígenes, cambios y desafíos de la brecha social en Chile*. Uqbar. — Diagnóstico chileno anterior a 2019. Leer distinguiendo diagnóstico de pronóstico.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C083 · La bomba de riqueza y la redistribución del ingreso](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C049 · Dinámica de sistemas →](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
