<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C082 · Ciclos seculares: fases agrarias de expansión, estanflación y crisis](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C084 · Estados Unidos y el pronóstico de 2010 para 2010–2020 →](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
<!-- /nav -->

# C083 · La bomba de riqueza y la redistribución del ingreso

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la redistribución hacia arriba en ciertos periodos está documentada, pero su magnitud reciente se disputa entre equipos que usan datos tributarios, y su vínculo causal con la inestabilidad política no está establecido.

![Mapa de la clase C083](../../assets/diagramas/clases/C083.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta directa: si los de arriba se enriquecen mucho más rápido de lo que crece la economía, ¿de dónde sale esa plata? Turchin llama a ese traspaso la bomba de riqueza. La clase enseña la aritmética para medirlo y separa lo que los números muestran de lo que se les hace decir.
>
> **Piénsalo así.** Cuatro amigos se reparten una pizza. La próxima semana compran una un poco más grande, pero uno se lleva la mitad. Los otros tres pueden terminar con una tajada de tamaño parecido y, al mismo tiempo, con una parte bastante menor de la pizza.
>
> **Al terminar vas a poder** calcular cómo cambió el reparto del ingreso entre grupos, proponer causas posibles y distinguir qué parte del argumento está probada.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1549, mientras un levantamiento en el suroeste protestaba contra la reforma religiosa, miles de personas se congregaron en Mousehold Heath, a las afueras de Norwich, encabezadas por Robert Kett. Entre sus agravios figuraban cercamientos, rentas, el uso de los comunales por señores que los sobrecargaban con su propio ganado y abusos de funcionarios locales. La rebelión fue aplastada en agosto y Kett, ahorcado.

El episodio ocurre dentro de un movimiento de fondo. Durante el siglo XVI y la primera mitad del XVII, la población inglesa creció con fuerza, los precios de los alimentos se multiplicaron y la tierra se volvió un activo mucho más valioso. Los propietarios que podían ajustar rentas, convertir tenencias consuetudinarias en arrendamientos a precio de mercado o cercar terrenos captaron gran parte de esa valorización. Quienes vivían sobre todo de jornales vieron caer el poder de compra de su jornada, con las reservas sobre magnitud discutidas en [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md).

Véase el proceso como lo vería un contador. Sea una aldea cuyo producto agrícola crece 20 % en medio siglo mientras su población crece 50 %. El producto por habitante ya ha caído. Si, además, la fracción del producto que se paga como renta pasa de un cuarto a algo más de un tercio, el ingreso por habitante de quienes trabajan la tierra cae mucho más que el promedio, y el ingreso total de los propietarios sube mucho más que el producto. **Dos procesos distintos, saturación demográfica y cambio en la participación, se suman sobre la misma gente.** La bomba de riqueza es el segundo.

Qué movió esa participación es la pregunta disputada. Una respuesta es que la abundancia de brazos eleva por sí sola la renta de la tierra. Otra es que los señores usaron poder jurídico y político para reescribir derechos. Robert Allen, estudiando los cercamientos en los Midlands del sur, argumentó que buena parte de su efecto consistió en redistribuir ingreso desde agricultores hacia propietarios, con ganancias de eficiencia menores de lo que la historiografía optimista suponía (Allen, 1992). Si Allen tiene razón para su región, hubo bomba en sentido estricto: transferencia, más que creación.

La Francia del siglo XVIII ofrece otra combinación, con presión sobre la tierra, renta en alza, derechos señoriales, diezmos e impuestos con exenciones para los privilegiados. Antes de seguir, escribe qué tres columnas necesitarías en una hoja de cálculo para decidir, en una provincia francesa entre 1730 y 1789, cuánto del deterioro campesino se debió a la población y cuánto a la redistribución.

## 🎯 Propósito

[C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) estudió qué ocurre cuando hay demasiados aspirantes para las posiciones disponibles y dejó pendiente una pregunta: ¿con qué se paga el crecimiento de una élite? Una familia no se vuelve rica por decreto. Si el producto total crece poco y la porción de la cima crece mucho, alguien está recibiendo una porción menor.

Turchin ha dado a ese proceso un nombre memorable, la **bomba de riqueza** (*wealth pump*): un conjunto de condiciones bajo las cuales el ingreso se transfiere de forma sostenida desde quienes viven de su trabajo hacia quienes viven de la propiedad o de posiciones de mando (Turchin, 2023). La imagen une dos componentes de la teoría estructural-demográfica que hasta aquí hemos tratado por separado. La misma transferencia deprime el ingreso popular, lo que eleva el potencial de movilización de [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md), y enriquece a la cima, lo que multiplica a los aspirantes de [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md). Un solo flujo alimenta dos presiones.

La decisión de investigación que esta clase habilita es: **cuantificar una redistribución del ingreso entre grupos a partir de identidades contables, atribuirla entre causas candidatas y determinar qué parte del argumento político se sigue de ella y qué parte requiere evidencia adicional**. Para eso hay que dominar tres cosas: la aritmética de participaciones, la disputa sobre su medición y la diferencia entre describir quién ganó y explicar por qué hubo conflicto.

El caso conductor del bloque aporta la versión preindustrial, con rentas, salarios y cercamientos en Inglaterra y derechos señoriales e impuestos en Francia. La discusión contemporánea sobre Estados Unidos y Chile aporta la versión industrial y sus controversias de datos.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** el cambio en el ingreso de un grupo en crecimiento del producto, cambio de participación y cambio del tamaño del grupo.
2. **Explicar** cómo una misma transferencia afecta a la vez al potencial popular y a la sobreproducción de élites.
3. **Distinguir** mecanismos de oferta de trabajo, poder de negociación, régimen de propiedad y política fiscal como causas rivales.
4. **Comparar** estimaciones de concentración que difieren por concepto de ingreso, unidad de análisis e imputación.
5. **Simular** un modelo didáctico de bomba con retroalimentación y localizar el parámetro que decide su estabilidad.
6. **Formular** qué evidencia se necesita para pasar de «hubo redistribución» a «la redistribución aumentó el riesgo político».

**Prerrequisitos:** [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md), [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md) y [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md); desigualdad y concentración ([C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md)); inflación y salarios reales ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)); pobreza, desigualdad y movilidad ([C033](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md)).

## 🧩 Conceptos clave

**Participación factorial.** Es la fracción del ingreso total que remunera a un factor o grupo de factores. *Definición operacional:* masa salarial, incluida la remuneración en especie y una imputación declarada para trabajadores por cuenta propia, dividida por el ingreso total en el mismo periodo. *Contraejemplo:* la razón entre el salario de un albañil y el precio de la tierra indica un precio relativo y no es una participación, porque ignora cantidades.

**Salario relativo.** Es la remuneración típica del trabajo dividida por el ingreso por habitante. *Definición operacional:* salario mediano o de un oficio de referencia sobre producto o ingreso nacional per cápita, con la fuente de ambos. *Contraejemplo:* un salario relativo que cae porque entran a trabajar muchas personas con menos experiencia puede reflejar un cambio de composición sin que ningún trabajador concreto haya perdido posición.

**Ingreso de élite por cabeza.** Es el ingreso total del grupo superior dividido por su número de miembros. *Definición operacional:* participación del grupo en el ingreso, por el ingreso total, sobre el tamaño del grupo definido por una regla estable. *Contraejemplo:* la participación del 1 % superior no informa sobre este concepto en una sociedad donde la élite jurídica pasó del 1 % al 3 % de la población.

**Bomba de riqueza.** Es un proceso sostenido de transferencia de ingreso o riqueza desde la población trabajadora hacia la cima, mantenido por condiciones de mercado, reglas o ambas. *Definición operacional:* caída del salario relativo durante al menos una década, acompañada de aumento de la participación superior, no atribuible por completo a cambios de composición. *Contraejemplo:* un auge bursátil de tres años que eleva la participación superior y se revierte no constituye una bomba.

**Poder de negociación.** Es la capacidad de una parte de obtener una fracción mayor del excedente por sus opciones externas, su organización o el respaldo estatal. *Definición operacional:* se aproxima con tasas de sindicalización, legislación sobre trabajo y movilidad, concentración de empleadores o derechos de tenencia. *Contraejemplo:* un aumento de salarios por escasez súbita de brazos tras una epidemia puede ocurrir sin ningún cambio en la organización de los trabajadores.

**Nivelación.** Es una reducción sustancial de la concentración del ingreso o la riqueza. *Definición operacional:* caída sostenida de la participación superior o de un índice de desigualdad, medida con el mismo concepto antes y después. *Contraejemplo:* una guerra que destruye viviendas de ricos y pobres por igual reduce la riqueza y puede no nivelar.

## 📖 Desarrollo

### Origen intelectual: de la renta ricardiana a las series tributarias

La idea de que el crecimiento demográfico redistribuye hacia los propietarios de la tierra está en la economía política clásica: con tierra fija, cada unidad adicional de población empuja el cultivo hacia suelos peores, eleva la renta diferencial y comprime el resto. Es el esqueleto del mecanismo agrario de la TED, desarrollado históricamente por Turchin y Nefedov en sus ciclos, donde salarios, rentas e ingresos de élite se mueven de forma acoplada (Turchin y Nefedov, 2009).

Una segunda línea es la medición moderna de la concentración con registros tributarios. Thomas Piketty y Emmanuel Saez reconstruyeron para Estados Unidos la participación de los ingresos más altos desde 1913 y mostraron una curva en U: alta antes de la Segunda Guerra, baja durante las décadas de posguerra y de nuevo en ascenso desde alrededor de 1980 (Piketty y Saez, 2003). Esa curva se convirtió en uno de los hechos organizadores de la discusión pública y es una de las entradas empíricas de la versión estadounidense de la TED (Turchin, 2016).

La tercera es la historia de la nivelación. Claudia Goldin y Robert Margo documentaron la «gran compresión» de la estructura salarial estadounidense hacia mediados del siglo XX (Goldin y Margo, 1992). Walter Scheidel sostuvo, para la larga duración, que las reducciones grandes de la desigualdad han estado asociadas sobre todo a guerra de masas, revolución, colapso estatal y pandemias (Scheidel, 2017), una tesis que [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md) audita. Para la TED la pregunta es directa: si la bomba solo se detiene con catástrofes, el ciclo termina mal por construcción; si puede detenerse con reformas, hay salida, que es el tema de [C109](../B14-guerra-revolucion-y-colapso/C109-salidas-de-la-crisis.md).

### Mecanismo: un flujo, dos presiones y un bucle

Escribamos la contabilidad mínima. Sea $Y$ el ingreso total, $s$ la participación del trabajo, $L$ el número de trabajadores y $E$ el número de miembros de la élite. El ingreso por trabajador y el ingreso por miembro de la élite son

$$
w=\frac{sY}{L},\qquad e=\frac{(1-s)Y}{E}.
$$

Tres cosas pueden deprimir $w$: que $Y$ crezca menos que $L$, que es saturación; que $s$ caiga, que es bomba; o ambas. Y tres cosas determinan $e$: el producto, la participación y el número de comensales. De ahí sale la dinámica característica. Mientras $(1-s)Y$ crece más deprisa que $E$, la élite prospera y atrae aspirantes por movilidad ascendente. Cuando $E$ alcanza y supera ese ritmo, el ingreso por cabeza de la élite se estanca o cae, **incluso con la bomba funcionando**, y la competencia interna se agudiza.

```mermaid
flowchart TD
    A[Exceso de trabajo o menor poder de negociacion] --> B[Cae la participacion del trabajo]
    R[Reglas fiscales y de propiedad favorables a la cima] --> B
    B --> C[Cae el ingreso por trabajador]
    B --> D[Sube el ingreso de la cima]
    C --> E[Potencial de movilizacion popular]
    D --> F[Movilidad ascendente y mas aspirantes]
    F --> G[Mas miembros de elite]
    G -->|diluye| H[Ingreso por miembro de elite]
    G -->|presionan por mantener renta| R
    H -->|cae| I[Competencia intraelite]
    E --> J[Coalicion entre contraelites y sectores populares]
    I --> J
    J -->|reforma| K[Correccion de reglas: la bomba se detiene]
    J -->|ruptura| L[Depuracion violenta]
```

El bucle decisivo es el que va de `G` a `R`. Una élite más numerosa, cuyos miembros defienden un nivel de vida, tiene incentivos para usar su influencia en favor de reglas que sostengan su participación: límites a salarios, debilitamiento de sindicatos, traslado de la carga tributaria, conversión de derechos comunales. Si ese bucle existe, la bomba se refuerza a sí misma. Un antecedente histórico claro es la legislación laboral inglesa posterior a la peste negra, que intentó fijar salarios y restringir la movilidad cuando la escasez de brazos empujaba la participación del trabajo hacia arriba. Muestra también el límite del bucle: a la larga, esos intentos no impidieron un periodo prolongado de salarios altos.

### Medición: la misma década, dos historias

La versión contemporánea del argumento depende de series que están en disputa, y esa disputa merece conocerse en detalle porque enseña método.

La serie de Piketty y Saez (2003) mide ingreso fiscal declarado antes de impuestos, por unidad tributaria y sin transferencias. Ese concepto excluye partes grandes del ingreso nacional, como beneficios no distribuidos y muchas prestaciones. Para cerrar la brecha, Piketty, Saez y Zucman construyeron cuentas nacionales distributivas, que asignan el ingreso nacional completo entre personas, y mantuvieron la conclusión de un aumento fuerte de la participación del 1 % superior desde 1980 (Piketty et al., 2018).

Gerald Auten y David Splinter, también con datos tributarios, llegaron a un resultado muy distinto. Con otro tratamiento de cambios en la ley tributaria, de la composición de los hogares y de la imputación del ingreso no declarado, estiman que la participación del 1 % en el ingreso nacional antes de impuestos subió unos pocos puntos entre 1979 y 2019, y que después de impuestos y transferencias subió bastante menos, del orden de uno a dos puntos (Auten y Splinter, 2024). Buena parte de la distancia entre ambos equipos proviene de supuestos sobre cómo se distribuye un ingreso que no se observa directamente, en particular el subdeclarado.

Para un usuario de la TED, la moraleja tiene cuatro partes. Primera: **«antes o después de impuestos y transferencias» es una elección teórica**. Si el mecanismo pasa por el poder de mercado, interesa el ingreso antes de redistribución estatal; si pasa por el agravio material, interesa el disponible. Segunda: **la unidad importa**, porque cambios en matrimonio y tamaño de hogares mueven las participaciones por unidad tributaria. Tercera: **lo imputado debe propagarse como incertidumbre**, con ambas series dentro del análisis de sensibilidad de [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md). Cuarta: **el salario relativo y la participación superior no son intercambiables**, porque la redistribución dentro de la masa salarial, hacia directivos por ejemplo, eleva la segunda sin reducir la participación total del trabajo.

En el terreno preindustrial los problemas son otros: rentas conocidas solo para propiedades que llevaban cuentas, pagos en especie, autoconsumo, derechos de uso sin precio. Las tablas sociales, que asignan ingresos estimados a grupos ocupacionales o estamentales, son el instrumento habitual. Su precisión aparente debe tomarse con cautela, porque el número de grupos y el ingreso asignado a cada uno son en parte supuestos.

### Variantes: cuatro motores para la misma bomba

**Demográfico.** La participación del trabajo cae porque sobran brazos respecto de tierra o capital. Predice que la bomba se invierte con escasez de trabajo, sea por epidemia, emigración o cierre de la inmigración, con independencia de cambios políticos.

**Institucional.** La participación cae porque cambian reglas: tenencia, cercamientos, legislación sindical, estructura tributaria, desregulación. Predice quiebres en las series fechables con cambios normativos, y divergencias entre países con demografía parecida.

**Tecnológico y comercial.** La participación cae porque la técnica sustituye trabajo o la integración comercial expone a ciertos trabajadores a competencia externa. Predice movimientos comunes en economías abiertas y heterogeneidad por sector y calificación. Es la rival que la TED tiende a discutir menos y que la economía laboral discute más.

**Político-distributivo.** La participación cae porque se debilita la coalición que la sostenía. Lindert y Williamson, en su historia de la desigualdad estadounidense desde la época colonial, subrayan la combinación de demografía, educación, finanzas y política, con episodios de ascenso y descenso que no se dejan reducir a un solo motor (Lindert y Williamson, 2016). Predice que la composición de coaliciones gobernantes anticipará los giros.

Un trabajo serio no elige motor por preferencia. Deriva la predicción distintiva de cada uno para su caso y busca la variación que los separa.

### Frontera: de la redistribución a la inestabilidad

El paso más débil del argumento es el último. Que haya habido una redistribución grande hacia arriba no establece que ella haya elevado la inestabilidad política. Hay sociedades muy desiguales y estables durante generaciones, y hay crisis políticas en sociedades de desigualdad moderada o decreciente.

La versión contrastable de la hipótesis tiene que incluir la interacción: la bomba elevaría el riesgo sobre todo cuando ha funcionado el tiempo suficiente para multiplicar aspirantes y cuando el Estado carece de margen para compensar. Esa formulación predice un **rezago** largo entre el inicio de la transferencia y la inestabilidad, del orden de la maduración de una cohorte de aspirantes, y predice que el ingreso por miembro de la élite, o la razón de aspirantes por posición, anticipará el conflicto mejor que la participación superior por sí sola. Hasta donde alcanza la evidencia publicada, ese contraste con muchos países, reglas previas y evaluación fuera de muestra está por hacerse.

Hay además un problema de causalidad inversa. La inestabilidad redistribuye. Guerras civiles, confiscaciones e hiperinflaciones mueven participaciones, y la expectativa de conflicto mueve capitales. Una correlación entre desigualdad y crisis política, sin fechas finas, puede contener flechas en ambos sentidos.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C083](../../assets/diagramas/clases/C083-ejemplo.svg)

Haremos la contabilidad de un país **ficticio**, Lusitania Sintética, en dos fechas separadas por cuarenta años. Todas las cifras son inventadas y están en unidades reales.

| Magnitud (ficticia) | Año 0 | Año 40 |
|---|---|---|
| Ingreso total $Y$ | 1.000 | 1.800 |
| Trabajadores $L$ | 980 | 1.420 |
| Miembros de la élite $E$ | 20 | 80 |
| Participación del trabajo $s$ | 0,75 | 0,62 |

**Paso 1. Ingreso por trabajador.**

$$
w_0=\frac{0{,}75\times1000}{980}\approx0{,}765,\qquad w_{40}=\frac{0{,}62\times1800}{1420}\approx0{,}786.
$$

El ingreso por trabajador subió alrededor de 2,7 %. Nadie puede decir que se hayan empobrecido en términos absolutos.

**Paso 2. Salario relativo.** El ingreso por habitante pasa de $1000/1000=1{,}00$ a $1800/1500=1{,}20$. El salario relativo pasa de $0{,}765/1{,}00=0{,}765$ a $0{,}786/1{,}20\approx0{,}655$: cae 14 %. Casi todo el crecimiento del ingreso por habitante se les escapó.

**Paso 3. Descomponer el cambio de $w$.** En logaritmos,

$$
\Delta\ln w=\Delta\ln s+\Delta\ln Y-\Delta\ln L.
$$

Los términos son $\ln(0{,}62/0{,}75)\approx-0{,}190$, $\ln1{,}8\approx0{,}588$ y $-\ln(1420/980)\approx-0{,}371$. Suman $0{,}027$. La lectura: el crecimiento del producto habría elevado mucho el ingreso, el aumento de trabajadores se llevó algo menos de dos tercios de ese impulso y **la caída de la participación se llevó casi todo el resto**.

**Paso 4. El contrafáctico sin bomba.** Con $s=0{,}75$ en el año 40, el ingreso por trabajador habría sido $0{,}75\times1800/1420\approx0{,}951$, un 24 % más que en el año 0. La transferencia total en el año 40 es $(0{,}75-0{,}62)\times1800=234$ unidades, unas 0,165 por trabajador. Este contrafáctico es contable: supone que $Y$ y $L$ habrían sido los mismos con otra participación, un supuesto que un economista puede rechazar con razones.

**Paso 5. La élite.** El ingreso del grupo superior pasa de $0{,}25\times1000=250$ a $0{,}38\times1800=684$, multiplicándose por 2,74. Pero sus miembros se cuadruplicaron:

$$
e_0=\frac{250}{20}=12{,}5,\qquad e_{40}=\frac{684}{80}=8{,}55.
$$

**El ingreso por miembro de la élite cayó 32 % en plena bomba.** La razón entre $e$ y $w$ pasó de unas 16 veces a unas 11. Un observador que mirara esa razón diría que la desigualdad entre grupos se redujo, mientras la participación de la cima subía 13 puntos. Las dos cosas son ciertas.

**Paso 6. ¿Cuántos caben?** Para que cada miembro de la élite conservara su ingreso inicial de 12,5 con 684 unidades disponibles, la élite debería tener $684/12{,}5\approx55$ miembros. Hay 80. El excedente, unas 25 personas, es una medida contable de sobreproducción *relativa a expectativas de ingreso*. Alternativamente, para sostener a 80 miembros a 12,5 haría falta un ingreso de élite de 1.000, es decir $1-s\approx0{,}556$: la participación del trabajo tendría que bajar hasta 0,444. Ahí está el incentivo del bucle de `G` a `R`.

**Paso 7. Redactar.** «En Lusitania Sintética, la caída de la participación del trabajo de 0,75 a 0,62 redujo el ingreso por trabajador respecto de su contrafáctico contable en cerca de 17 %, sin producir empobrecimiento absoluto. La élite captó más ingreso total y, por haberse cuadruplicado, menos por cabeza. La contabilidad es compatible con presión simultánea en los dos componentes y no contiene información sobre conducta política». El 17 % sale de $1-0{,}786/0{,}951$.

## 💻 Práctica en código

El programa convierte la contabilidad en dinámica con un **modelo didáctico**, escrito para esta clase y no atribuible a Turchin. La élite tiene un crecimiento vegetativo de 2,2 % anual, superior al del producto, se acelera cuando su ingreso por cabeza supera un nivel de aspiración y se frena en caso contrario; la participación del trabajo baja cuando la élite está por debajo de su aspiración, con una intensidad `captura`, y tiende a recuperarse con una intensidad `contrapeso`. Variamos esos dos parámetros y miramos dónde termina el sistema después de ciento veinte años.

```python
def correr(captura, contrapeso, anos=120):
    y, L, E, s = 1000.0, 980.0, 20.0, 0.75
    asp = 0.95 * (1 - s) * y / E           # aspiracion inicial de ingreso de elite
    s_min = s
    for _ in range(anos):
        e = (1 - s) * y / E
        brecha = (e - asp) / asp
        E *= 1.022 + 0.06 * max(brecha, 0) + 0.004 * min(brecha, 0)
        s -= captura * max(-brecha, 0) * s
        s += contrapeso * (0.75 - s)
        s = min(max(s, 0.30), 0.80)
        s_min = min(s_min, s)
        y *= 1.012
        L *= 1.008
        asp *= 1.008
    e = (1 - s) * y / E
    return s, s_min, E, s * y / L, e / asp

print("captura contrapeso  s_final  s_min  elite  w_final  e/aspiracion")
for captura in (0.000, 0.020, 0.060):
    for contrapeso in (0.000, 0.030):
        s, smin, E, w, r = correr(captura, contrapeso)
        print(f" {captura:5.3f}   {contrapeso:5.3f}    {s:5.2f}   {smin:5.2f}"
              f"  {E:5.0f}   {w:6.2f}     {r:5.2f}")
```

Lee primero las dos filas con captura cero: la participación permanece en su valor inicial y todo lo que ocurre proviene del crecimiento del producto y del número de élites. Compara después las filas con captura alta. Sin contrapeso, la participación del trabajo desciende de manera sostenida y puede acercarse al piso impuesto en el código; con contrapeso, se estabiliza en un nivel intermedio. El ingreso por trabajador al final difiere de forma considerable entre ambas, con el mismo crecimiento económico.

La lección está en qué decide el resultado. El parámetro `captura` representa la capacidad de la élite de traducir su insatisfacción en reglas favorables, y `contrapeso`, todo lo que empuja en sentido contrario: sindicatos, competencia electoral, escasez de trabajo, miedo a la revuelta. Ninguno se observa directamente. Antes de atribuir a una sociedad real una bomba autosostenida habría que estimar al menos el signo de `captura`, por ejemplo preguntando si las reformas regresivas se vuelven más probables después de periodos de dilución del ingreso de élite. Como extensión, introduce en el año 60 una caída del 25 % en `L` y observa si el modelo reproduce una nivelación por catástrofe.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** la aritmética. Una caída de la participación del trabajo puede coexistir con salarios reales crecientes, y un aumento de la participación superior puede coexistir con una caída del ingreso por miembro de la élite. Estas son identidades, y conocerlas evita muchas discusiones vacías.

**Sostiene con firmeza también** que en el siglo XX hubo en Estados Unidos una compresión importante de ingresos hacia mediados de siglo (Goldin y Margo, 1992) y que la concentración de ingresos fiscales antes de impuestos aumentó desde alrededor de 1980 (Piketty y Saez, 2003).

**Sostiene moderadamente** que episodios preindustriales de presión sobre la tierra estuvieron acompañados de redistribución hacia los propietarios, y que en algunos casos estudiados, como ciertos cercamientos ingleses, el componente redistributivo fue grande respecto del de eficiencia (Allen, 1992). La generalización desde regiones bien documentadas requiere cautela.

**Es materia de debate** la magnitud del aumento reciente de la concentración en Estados Unidos, sobre todo después de impuestos y transferencias. La distancia entre Piketty et al. (2018) y Auten y Splinter (2024) es grande y depende de supuestos que personas competentes resuelven de modo distinto. Citar una sola de las dos series como «el dato» es un error.

**Es materia de debate asimismo** el motor. Demografía, instituciones, técnica, comercio y política tienen cada uno evidencia a favor en episodios particulares. El rótulo de bomba de riqueza describe un resultado sostenido y no resuelve su causa; en su uso menos cuidadoso, sugiere un operador intencional donde puede haber varios procesos sin coordinación.

**Es exploratoria** la afirmación de que la bomba causa inestabilidad política con un rezago generacional. Es una hipótesis coherente con la teoría, ilustrada con casos, y sin una prueba comparativa sistemática fuera de muestra.

**No sostiene** que exista un nivel de desigualdad a partir del cual una sociedad se desestabiliza, que solo las catástrofes puedan nivelar ni que la identificación de una transferencia implique por sí misma un juicio de ilegitimidad sobre quienes la recibieron. Esos pasos requieren, respectivamente, evidencia de umbral, evidencia histórica exhaustiva y argumentos normativos.

## 🌎 Desde Chile y América Latina

América Latina es, por nivel y persistencia de la concentración, un terreno central para esta discusión. Chile en particular ofrece series de larga duración y una controversia de medición instructiva. Javier Rodríguez Weber reconstruyó la distribución del ingreso entre 1850 y 2009 con tablas sociales y encontró una historia de ciclos de aumento y reducción de la desigualdad, ligada a coyunturas económicas y a la economía política de cada periodo, sin la forma de una U invertida simple (Rodríguez Weber, 2017). Para la TED es un material valioso: permite preguntar si las fases de ascenso preceden a las grandes crisis políticas chilenas o, por el contrario, si las crisis producen los giros.

Para el último medio siglo, Ignacio Flores, Claudia Sanhueza, Jorge Atria y Ricardo Mayer estimaron la participación de los ingresos altos entre 1964 y 2017 combinando declaraciones tributarias y cuentas nacionales. Encuentran un aumento fuerte durante la dictadura y niveles muy altos en democracia, y muestran que la trayectoria posterior a 1990 se ve distinta según se incluyan o no los beneficios retenidos en las empresas (Flores et al., 2020). Es la versión chilena de la lección estadounidense: el concepto de ingreso cambia la historia.

El caso admite una lectura de bomba institucional. Tras 1973 cambiaron en pocos años la legislación laboral, la propiedad de empresas públicas, el régimen de pensiones y la estructura tributaria, bajo un gobierno que había suprimido por la fuerza los contrapesos sindicales y electorales. En los términos del modelo de la práctica, sería un aumento exógeno de `captura` con `contrapeso` llevado cerca de cero. Obsérvese que esa secuencia invierte el orden canónico de la teoría: la ruptura política precede a la transferencia. Un análisis estructural-demográfico de Chile debe poder acomodar que la violencia estatal fue causa de la redistribución antes que su consecuencia, y decir qué predice para lo que vino después, incluido octubre de 2019, sin ajustar el rezago a la fecha ya conocida.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en parejas): la doble estimación.** Cada pareja elige un país latinoamericano para el que existan dos estimaciones publicadas de concentración del ingreso que difieran, por ejemplo una basada en encuestas de hogares y otra corregida con datos tributarios. Debe producir: una tabla con concepto de ingreso, unidad, periodo, fuente e imputaciones de cada una; un párrafo que explique qué parte de la diferencia es de concepto y cuál de datos; y una respuesta argumentada a la pregunta «¿cuál de las dos usaría para el componente popular de la TED y cuál para el componente de élites?». Se cierra con una frase sobre una conclusión que cambiaría de signo o de magnitud al cambiar de serie.

**Ejercicio 1 (básico).** El ingreso total pasa de 500 a 700, los trabajadores de 400 a 500 y la participación del trabajo de 0,70 a 0,65. Calcula el cambio porcentual del ingreso por trabajador.

<details>
<summary>Solución</summary>

Inicial: $0{,}70\times500/400=0{,}875$. Final: $0{,}65\times700/500=0{,}910$. El ingreso por trabajador sube 4 %, a pesar de la caída de cinco puntos en la participación. Con participación constante habría subido 12 %.

</details>

**Ejercicio 2 (básico-intermedio).** Indica qué motor de la bomba sugiere cada observación: (a) la participación del trabajo cae de golpe dos años después de una ley que prohíbe la negociación por rama; (b) cae de forma simultánea en diez economías abiertas con legislaciones distintas; (c) se recupera tras una epidemia que mata a un quinto de la población adulta.

<details>
<summary>Solución</summary>

(a) Institucional, con la reserva de comprobar que no coincida otro choque. (b) Tecnológico o comercial, porque un movimiento común bajo reglas distintas apunta a una causa compartida. (c) Demográfico: la escasez de brazos eleva la remuneración del trabajo.

</details>

**Ejercicio 3 (intermedio).** En Lusitania Sintética, ¿cuál debería haber sido el número de miembros de la élite en el año 40 para que la razón entre ingreso por miembro de la élite e ingreso por trabajador se mantuviera en su valor inicial?

<details>
<summary>Solución</summary>

La razón inicial es $12{,}5/0{,}765\approx16{,}3$. Con $w_{40}\approx0{,}786$ se requiere $e_{40}\approx12{,}8$, y entonces $E=684/12{,}8\approx53$. Con 53 miembros, la razón entre grupos se habría mantenido; con 80, cae a unas 11 veces por dilución.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un ensayo afirma: «La participación del 1 % superior se duplicó en treinta años; por tanto, la sobreproducción de élites se duplicó». Explica por qué no se sigue y qué dato pedirías.

<details>
<summary>Solución</summary>

La participación del 1 % superior mide cuánto recibe un grupo de tamaño fijo por definición. La sobreproducción se refiere a la relación entre aspirantes y posiciones, o al menos entre miembros con expectativas de élite y el ingreso disponible para ellos. La participación podría duplicarse con menos aspirantes o con muchos más. Se pide el número de personas que compiten por posiciones definidas, el inventario de esas posiciones o, como aproximación, el número de hogares sobre un umbral absoluto de riqueza y la dispersión dentro de la cima.

</details>

**Ejercicio 5 (avanzado).** Diseña un contraste de la proposición «una caída prolongada del salario relativo eleva el riesgo de inestabilidad política con un rezago de 15 a 30 años». Especifica muestra, variables, placebo y tratamiento de la causalidad inversa.

<details>
<summary>Solución</summary>

Muestra: panel de países con series de salario relativo o participación del trabajo de al menos sesenta años, elegido por disponibilidad de datos y antes de mirar la inestabilidad. Explicativa: cambio acumulado en ventanas de quince años. Resultado: episodios de inestabilidad de una fuente externa, en la ventana de 15 a 30 años posterior. Placebo: el mismo modelo con adelantos en lugar de rezagos; si la inestabilidad futura «predice» tanto como la pasada, hay tendencias comunes o confusión. Causalidad inversa: excluir o controlar ventanas con inestabilidad previa e instrumentar o explotar choques de participación de origen externo, como cambios de precios de exportación. Se fija de antemano la mejora fuera de muestra que se considerará relevante.

</details>

## ⚠️ Errores frecuentes

**Confundir participación con nivel.** «La parte de los trabajadores cayó» no equivale a «los trabajadores se empobrecieron». Ambas cosas pueden importar políticamente y hay que decir cuál se afirma.

**Citar una serie disputada como hecho único.** En concentración reciente, el concepto de ingreso y las imputaciones cambian la magnitud de forma sustancial. La banda entre estimaciones es parte del dato.

**Olvidar el denominador de la élite.** El ingreso total de la cima puede crecer mientras el ingreso por miembro cae. El argumento de competencia depende del segundo.

**Personificar la bomba.** La metáfora mecánica invita a imaginar un operador. Algunas transferencias fueron decisiones deliberadas y otras, resultados de mercado sin coordinación. Cada caso debe documentarse.

**Deducir inestabilidad de desigualdad.** Sin rezago declarado, interacción y casos de alta desigualdad sin crisis, la inferencia es retórica.

**Ajustar contrafácticos contables como si fueran causales.** Calcular qué habría ganado un trabajador con la participación antigua supone que el producto no habría cambiado. Ese supuesto debe decirse.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué la misma transferencia puede elevar a la vez el potencial de movilización popular y la competencia de élites?
2. ¿Cómo puede caer el ingreso por miembro de la élite mientras sube la participación de la cima?
3. Nombra tres decisiones que separan las estimaciones de Piketty, Saez y Zucman de las de Auten y Splinter.
4. ¿Qué predicción distingue un motor demográfico de uno institucional?
5. ¿Por qué el caso chileno posterior a 1973 invierte el orden canónico entre ruptura y redistribución?
6. Vuelve a las tres columnas que propusiste para la provincia francesa. ¿Bastan para la descomposición logarítmica del ejemplo?

El taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Comparabilidad de series | 25 % | Compara cifras sin conceptos | Tabla completa de conceptos | Armoniza al menos una dimensión |
| Atribución de la diferencia | 30 % | «Metodologías distintas» | Separa concepto y datos | Cuantifica cada parte aproximadamente |
| Vínculo con la TED | 25 % | Elige por conveniencia | Justifica serie por mecanismo | Muestra cómo cambia cada componente |
| Alcance | 20 % | Infiere conflicto | Se limita a distribución | Formula el contraste que faltaría |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Importa qué parte del ingreso total se lleva cada grupo.
> - Que baje la parte de los trabajadores no significa automáticamente que se hayan empobrecido.
> - El mismo traspaso puede presionar por abajo y multiplicar aspirantes por arriba.
> - Si la élite crece en número, su ingreso total puede subir y el de cada miembro bajar.
> - Que haya desigualdad no basta para deducir que vendrá una crisis.
>
> **Si te quedas con una sola idea:** una cosa es cuán grande es la torta y otra es qué parte te toca.
>
> 💡 **Tip:** Haz las cuentas con números chicos inventados, tipo una economía de 100, antes de meterte con las series reales.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Turchin, P. (2023). *End Times: Elites, Counter-Elites, and the Path of Political Disintegration*. Penguin Press. — Presentación de la bomba de riqueza. Leer los capítulos correspondientes separando definición, ilustración y evidencia.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Versión agraria del acoplamiento entre salarios, rentas y élites. Leer el ciclo Tudor-Estuardo.
- Turchin, P. (2016). *Ages of Discord: A Structural-Demographic Analysis of American History*. Beresta Books. — Uso de salario relativo y élites en una economía industrial. Leer la construcción de ambas series.
- Allen, R. C. (1992). *Enclosure and the Yeoman: The Agricultural Development of the South Midlands, 1450–1850*. Clarendon Press. — Redistribución y eficiencia en los cercamientos. Leer los capítulos sobre rentas.
- Piketty, T., Saez, E. (2003). *Income inequality in the United States, 1913–1998*. The Quarterly Journal of Economics. — La curva en U fundacional. Leer la definición del concepto de ingreso antes que los gráficos.
- Piketty, T., Saez, E., Zucman, G. (2018). *Distributional national accounts: Methods and estimates for the United States*. The Quarterly Journal of Economics. — Asignación del ingreso nacional completo. Leer lo relativo a imputaciones.
- Auten, G., Splinter, D. (2024). *Income inequality in the United States: Using tax data to measure long-term trends*. Journal of Political Economy. — La estimación rival. Leer la conciliación con las series anteriores.
- Goldin, C., Margo, R. A. (1992). *The Great Compression: The wage structure in the United States at mid-century*. The Quarterly Journal of Economics. — Un episodio de nivelación salarial. Leer preguntando qué parte fue política.
- Scheidel, W. (2017). *The Great Leveler: Violence and the History of Inequality from the Stone Age to the Twenty-First Century*. Princeton University Press. — La tesis de la nivelación violenta. Leer la introducción y contrastar con [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md).
- Lindert, P. H., Williamson, J. G. (2016). *Unequal Gains: American Growth and Inequality since 1700*. Princeton University Press. — Explicación multicausal de largo plazo. Leer los capítulos sobre el siglo XX.
- Flores, I., Sanhueza, C., Atria, J., et al. (2020). *Top incomes in Chile: A historical perspective on income inequality, 1964–2017*. Review of Income and Wealth. — Series chilenas de ingresos altos. Leer la comparación con y sin beneficios retenidos.
- Rodríguez Weber, J. E. (2017). *Desarrollo y desigualdad en Chile (1850–2009): historia de su economía política*. Centro de Investigaciones Diego Barros Arana. — Ciclos chilenos de desigualdad. Leer la periodización con la cronología política al lado.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C082 · Ciclos seculares: fases agrarias de expansión, estanflación y crisis](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C084 · Estados Unidos y el pronóstico de 2010 para 2010–2020 →](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
