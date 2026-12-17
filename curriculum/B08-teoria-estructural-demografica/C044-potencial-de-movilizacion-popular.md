<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C043 · Teoría estructural-demográfica](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C045 · Sobreproducción de élites →](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
<!-- /nav -->

# C044 · Potencial de movilización popular

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — está bien documentado que carestía y deterioro material acompañan a muchas protestas, pero se disputan tanto las series que miden ese deterioro como el paso desde el agravio agregado hasta la movilización efectiva.

![Dos episodios franceses dibujados como puertas con tres candados: en 1775 hay agravio y capacidad pero no oportunidad; en 1789 se abren los tres.](../../assets/diagramas/clases/C044.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo medir la presión que viene desde la gente común. La respuesta fácil es mirar el precio del pan, pero vivir mal, vivir peor de lo que esperabas, quedarte atrás de otros y poder organizarte son cosas distintas. La clase te enseña a separarlas y a armar un indicador honesto.
>
> **Piénsalo así.** Te suben el sueldo un poco y estás contento, hasta que sabes que a todos tus compañeros se lo subieron seis veces más. No eres más pobre que ayer y, sin embargo, te quedaste atrás. Según qué midas, la historia es de mejora o de deterioro.
>
> **Al terminar vas a poder** construir un indicador de presión popular para un caso, justificar cómo lo calculaste y decir qué permite y qué no permite concluir sobre la protesta.
<!-- /intro -->

## 🏛️ Caso de apertura

En la primavera de 1775, una ola de disturbios por subsistencias recorrió la cuenca de París. Multitudes en mercados, caminos y molinos detuvieron convoyes de grano, registraron graneros y en muchos casos impusieron la venta de trigo, harina o pan a un precio que consideraban justo, a menudo pagándolo. El episodio, conocido como la Guerra de las Harinas, siguió a una cosecha mediocre y a la liberalización del comercio interior de cereales impulsada por Turgot. Cynthia Bouton, que lo estudió con detalle, mostró la importancia de las mujeres, de las redes de mercado y de las tensiones de clase en el interior de las propias comunidades (Bouton, 1993).

La explicación inmediata es el precio. Sin embargo, el episodio plantea tres problemas a quien quiera convertirla en un indicador.

El primer problema es de nivel. Francia había conocido en generaciones anteriores carestías mucho peores; las de 1693-1694 y 1709-1710 produjeron crisis de mortalidad de una magnitud sin comparación con 1775. Si la movilización fuera función creciente del hambre, el orden de los episodios de protesta debería parecerse al orden de los episodios de privación. No se parece.

El segundo es de significado. Lo que encendió muchos tumultos fue la percepción de que autoridades y comerciantes incumplían obligaciones reconocidas sobre el abasto. E. P. Thompson había propuesto para Inglaterra la noción de «economía moral de la multitud»: el motín de subsistencias sería una acción disciplinada, sostenida por ideas compartidas sobre precios y deberes legítimos, y reducirla a una respuesta del estómago sería no entenderla (Thompson, 1971). Si Thompson tiene razón, un mismo precio puede tener efectos opuestos según la regla que se crea violada.

El tercero es de escala. La Guerra de las Harinas fue extensa y fue reprimida. No derribó nada. Catorce años después, otra crisis de subsistencias coincidió con una crisis fiscal y con una fractura abierta entre la Corona y sectores de las élites, y el precio del pan en París alcanzó un máximo en torno al 14 de julio de 1789. La diferencia entre ambos episodios difícilmente está en el componente popular tomado por separado.

Antes de seguir, haz un ejercicio breve. Dispones de fondos para reconstruir una sola serie anual para Francia entre 1700 y 1790 con el fin de anticipar protesta popular. ¿Cuál eliges: precio del pan en París, salario nominal de un peón, razón entre salario y renta de la tierra o proporción de población entre 15 y 29 años? Escribe la elección y el mecanismo que la justifica. La clase mostrará que cada opción compromete con una teoría distinta.

## 🎯 Propósito

En el caso de apertura elegiste una serie para anticipar la protesta popular en Francia, y es probable que dudaras entre un precio, un salario, una razón o una edad. Esa duda es el problema de la clase. De los tres componentes de la teoría estructural-demográfica que viste en [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md), el popular parece el más fácil de medir y es el que más a menudo se mide mal. Parece fácil porque el sentido común responde antes de abrir una fuente: la gente se rebela cuando tiene hambre, luego basta con el precio del pan. Se mide mal porque esa respuesta mezcla cosas distintas: cuánto se tiene, cuánto se esperaba tener, cómo se está respecto de otros y si hay alguna posibilidad de actuar en común.

La literatura llama a esa disposición *potencial de movilización popular* (MMP, por *mass mobilization potential*) y la aproxima combinando un indicador de ingreso del trabajo, uno de concentración urbana y uno de juventud. En esta clase vas a construir uno para una sociedad y un periodo concretos, y a hacerlo con las cuentas a la vista: qué deflactor usas para descontar la subida de precios, entre qué lo divides y cómo juntas las tres piezas. Importa porque esas decisiones, que parecen técnicas, deciden la conclusión. Con los mismos jornales y los mismos precios se puede mostrar un deterioro del 50 % o del 15 %, y esa diferencia basta para que un estudio confirme o desmienta la teoría.

Trabajaremos con el caso conductor del bloque, Inglaterra y Francia modernas, porque ahí están algunas de las mejores series y algunas de las controversias más instructivas sobre ellas. Al terminar sabrás qué puede afirmarse sobre protesta a partir de un indicador así y qué queda fuera de lo que autoriza.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** ingreso real, ingreso relativo e ingreso familiar, y decir qué mecanismo de movilización presupone cada uno.
2. **Construir** un índice de salario real con dos canastas distintas y cuantificar la diferencia entre ambos resultados.
3. **Combinar** ingreso, urbanización y juventud en un indicador multiplicativo y descomponer su cambio.
4. **Criticar** una serie salarial preindustrial identificando a quién representa, qué días supone trabajados y qué pagos en especie omite.
5. **Separar** agravio, capacidad organizativa y oportunidad política como eslabones distintos entre el indicador y la protesta.
6. **Diseñar** una comparación con episodios de carestía sin protesta grave.

**Prerrequisitos:** teoría estructural-demográfica ([C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md)), normalización e índices ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)), inflación y salarios reales ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)). Son útiles estructura por edades ([C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)) y urbanización y movilidad ([C027](../B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md)).

## 🧩 Conceptos clave

**Salario real.** Es lo que alcanza a comprar una paga, no cuánto dice el papel. Si tu sueldo sube 10 % y los precios 30 %, tu salario real bajó. Se calcula dividiendo la remuneración nominal por el costo, en el mismo lugar y año, de una canasta de consumo explícita, con las ponderaciones a la vista. Hay un atajo que engaña: dividir el jornal por el precio del trigo da un «salario en trigo», que exagera cuánto sube y baja el nivel de vida de los hogares que sustituían cereales, cultivaban parte de su comida o gastaban mucho en alquiler y combustible.

**Salario relativo.** Es lo que gana el trabajo en proporción a lo que produce el país. Puedes vivir mejor que tus abuelos y aun así sentir que te quedas atrás, si los demás subieron mucho más. Se calcula dividiendo el salario típico por el producto nominal por habitante, o por alguna aproximación documentada de ese cociente. Un salario real que crece 10 % mientras el producto por persona crece 60 % es una mejora absoluta y un deterioro relativo muy fuerte, y un índice de privación absoluta no lo vería.

**Privación relativa.** Es la brecha entre lo que un grupo cree merecer y lo que obtiene. La clave está en «cree»: depende de con quién se compara y de qué conoció antes. La formulación clásica en ciencia política es de Gurr (1970). Medirla exige expectativas, que casi nunca están registradas, o una referencia defendible, como el ingreso de la misma cohorte a la edad de sus padres. Una comunidad pobre cuyos miembros no conocen ni imaginan algo mejor para gente como ellos tiene privación absoluta alta y puede tener privación relativa baja. No son sinónimos.

**Peso juvenil.** Responde a una pregunta sencilla: ¿qué parte de los adultos son jóvenes? Los jóvenes asumen más riesgos, tienen menos que perder y son quienes llenan las calles. Se mide con los habitantes de 15 a 24 años, o de 20 a 29, divididos por la población de 15 años o más, con el intervalo declarado. Cuidado con un error frecuente: la proporción de menores de 15 años puede ser altísima en una población que crece rápido y no mide el concepto, porque los niños no forman las multitudes que la hipótesis tiene en mente.

**Concentración urbana.** Una ciudad funciona como un amplificador: junta personas que comparten un agravio, les permite hablar y las deja a pocas cuadras de quienes deciden. Se mide con la proporción de la población que vive en localidades sobre un tamaño fijo, complementada con el peso de la capital. El indicador tiene un punto ciego: una región de aldeas densas unidas por mercados semanales puede aparecer como poco urbana y tener una gran capacidad de coordinación, como mostraron muchas revueltas campesinas.

**Capacidad de acción colectiva.** Es lo que transforma el malestar en conducta: gremios, comunidades con instituciones propias, congregaciones, redes de trabajo, liderazgos, recursos y la memoria de haberlo hecho antes. Se rastrea buscando esas organizaciones o experiencias recientes de movilización. Sin ella, el resto no basta: una población con salario relativo en caída, joven y urbana, pero vigilada de cerca y sin organizaciones autónomas, puede permanecer quieta durante décadas.

## 📖 Desarrollo

### Origen intelectual: tres respuestas a por qué protesta la gente

La pregunta tiene al menos tres genealogías y el MMP toma algo de cada una. La primera es **economicista**. Desde la historia de precios hasta buena parte de la economía política contemporánea, el supuesto es que el deterioro de las condiciones materiales eleva la disposición a protestar, sea porque aumenta el agravio o porque reduce el costo de oportunidad de hacerlo.

La segunda es **psicosocial**. Ted Gurr sostuvo en *Why Men Rebel* que el motor es la discrepancia entre expectativas y capacidades percibidas de satisfacerlas (Gurr, 1970). Esta versión explica por qué una recesión después de un periodo de mejora puede ser más explosiva que una pobreza estable, y explica también por qué es tan difícil de contrastar con datos históricos: las expectativas de un jornalero de 1630 rara vez quedaron registradas.

La tercera es **política y organizativa**. Tilly argumentó que el agravio es abundante y relativamente constante, mientras que la capacidad de actuar y las oportunidades para hacerlo varían mucho, de modo que son estas las que explican cuándo hay movilización (Tilly, 1978). Desde esta posición, un índice de miseria es casi irrelevante como predictor.

Goldstone adoptó una síntesis particular. El potencial popular combina deterioro salarial, urbanización y juventud: una variable de agravio, una de capacidad de concentración y una de disponibilidad biográfica para asumir riesgos (Goldstone, 1991). La organización entra por otra puerta, la de las alianzas con élites disidentes, que aportan recursos, liderazgo y cobertura. Así, la teoría concede a Tilly que el agravio no basta, pero traslada buena parte de la variación organizativa al componente de élites.

### Mecanismo: de la tierra escasa a la plaza llena

El mecanismo agrario tiene una secuencia reconocible. Cuando la población crece sobre una base de tierra que se amplía poco, aumenta la oferta de trabajo, baja su producto marginal (lo que añade cada trabajador adicional), suben los precios de los alimentos y suben las rentas. Los hogares responden trabajando más días, incorporando a mujeres y niños al trabajo remunerado, retrasando el matrimonio, migrando. Una parte de la migración se dirige a ciudades, donde la mortalidad es alta y el empleo irregular. Y el propio crecimiento demográfico rejuvenece la estructura por edades. De este modo un único proceso de fondo mueve a la vez los tres indicadores del MMP.

```mermaid
flowchart LR
    A["Crecimiento demográfico"] --> B["Exceso de mano de obra"]
    A --> C["Cohortes jóvenes más numerosas"]
    B --> D["Caída del salario relativo"]
    B --> E["Migración a ciudades"]
    D --> F["Agravio"]
    E --> G["Capacidad de concentración"]
    C --> H["Disponibilidad biográfica"]
    F --> I["Potencial de movilización"]
    G --> I
    H --> I
    I --> J{"¿Organización y oportunidad?"}
    J -->|"Presentes"| K["Protesta sostenida"]
    J -->|"Ausentes"| L["Protesta dispersa, evasión o quietud"]
    R["Economía moral: regla percibida como violada"] --> F
```

El diagrama muestra dos cosas que suelen omitirse. La primera es que los tres indicadores **no son independientes**, porque comparten causa. Multiplicarlos y luego celebrar que el producto se mueve mucho puede equivaler a contar tres veces el crecimiento demográfico. La segunda es que entre el potencial y la protesta hay un nodo de decisión que el índice no contiene. Por eso la palabra «potencial» debe tomarse en serio: el MMP es una variable de disposición, y su validación contra recuentos de protestas está mediada por represión, organización y registro.

Hay además un mecanismo de salida. La presión puede disiparse sin conflicto a través de emigración, colonización de tierras nuevas, expansión de la protoindustria (talleres artesanales dispersos en el campo, como el hilado y el tejido a domicilio) o transferencias. La Inglaterra isabelina y Estuardo desarrolló un sistema de socorro parroquial a los pobres de alcance considerable, que junto con los mercados y el cambio agrario contribuyó a separar en Inglaterra la escasez de la mortalidad masiva antes que en Francia. Una sociedad puede por tanto tener salarios en caída y válvulas eficaces.

### Medición: qué hay dentro de una serie salarial

Una serie salarial parece un dato, y en realidad es una cadena de decisiones: a quién se mide, qué se cuenta como pago, cuántos días se supone que trabajaba, con qué se descuentan los precios. Cuando alguien cambia una, la historia cambia. La serie que ha organizado gran parte de la discusión inglesa es la de Phelps Brown y Hopkins, que divide jornales de trabajadores de la construcción por el costo de una canasta de consumibles (Phelps Brown y Hopkins, 1956). En ella, el poder de compra del jornal cae del orden de la mitad o más entre fines del siglo XV y comienzos del XVII. Es una caída espectacular, muy compatible con la teoría. Antes de usarla hay que hacerle cinco preguntas.

¿A quién representa? Los trabajadores de la construcción contratados por día en ciudades y por instituciones que llevaban cuentas no son una muestra de la población trabajadora, que era mayoritariamente rural.

¿Qué se pagaba realmente? El jornal registrado puede incluir la ganancia de un contratista, o excluir comida, bebida y alojamiento entregados en especie. Ambos errores tienen signo distinto.

¿Cuántos días se trabajaban? Convertir un jornal en ingreso anual exige suponer un número de días. Si las familias respondieron al encarecimiento trabajando más, el ingreso anual cayó menos que el jornal, a costa de tiempo y esfuerzo. Jane Humphries y Jacob Weisdorf compararon jornales con la remuneración de trabajadores contratados por año y obtuvieron una trayectoria del ingreso que se aparta de forma sustancial de la que sugieren los jornales en varios periodos (Humphries y Weisdorf, 2019).

¿Con qué canasta se deflacta? La literatura comparada construye por eso canastas con supuestos explícitos sobre calorías, proteínas, combustible y vestimenta. Cambiar pan de trigo por preparaciones de cereales más baratos puede alterar mucho el nivel y algo la tendencia.

¿Qué unidad es el hogar? Un salario masculino estable es compatible con un ingreso familiar en caída si desaparecen el hilado doméstico o los derechos comunales.

La consecuencia práctica es una regla: **todo MMP debe calcularse al menos con dos series de ingreso construidas con supuestos distintos, y la conclusión debe enunciarse para ambas**.

Las otras dos variables tienen problemas más modestos. La urbanización depende del umbral de tamaño y de los límites administrativos. La estructura por edades preindustrial suele provenir de retroproyección o de reconstitución de familias, por lo que su suavidad temporal puede ser en parte un producto del método: una reconstrucción que estira unas pocas observaciones sobre décadas enteras produce curvas lisas aunque la realidad no lo fuera.

### Variantes: agrario, industrial, contemporáneo

En la versión agraria, el indicador de ingreso es un salario real o relativo y la saturación ocurre en la tierra. Turchin y Nefedov usan esa versión a lo largo de sus ciclos, combinando salarios, precios de granos, tamaño de tenencias e indicios de migración, con la flexibilidad que imponen fuentes muy desiguales (Turchin y Nefedov, 2009).

En la versión industrial, la saturación ocurre en el mercado de trabajo y el indicador preferido es el salario relativo al producto por persona. La aplicación a Estados Unidos lo combina con la proporción urbana y con el peso de la población de 20 a 29 años, como se verá en [C084](../B08-teoria-estructural-demografica/C084-estados-unidos-y-el-pronostico-de-2010-para-la-decada-de-2020.md). La elección del salario relativo tiene una consecuencia teórica fuerte: permite que el potencial suba en una economía donde casi nadie se ha empobrecido en términos absolutos. Eso amplía el alcance de la teoría y, a la vez, la expone a la objeción de que un índice que puede subir en la abundancia y en la escasez prohíbe menos cosas.

En aplicaciones contemporáneas aparecen sustitutos adicionales: desempleo juvenil, informalidad, costo de la vivienda, endeudamiento de los hogares, expectativas de movilidad medidas por encuesta. Aquí la oferta de datos es abundante y el riesgo se invierte, porque con cuarenta candidatos siempre habrá tres que subieron antes de la última protesta.

Sobre el componente juvenil existe además evidencia comparada fuera de la TED. Henrik Urdal encontró, en un panel internacional de la segunda mitad del siglo XX, una asociación entre cohortes juveniles grandes y mayor riesgo de varias formas de violencia política (Urdal, 2006). El resultado es compatible con el uso de la variable, con la advertencia de que la estructura por edades está correlacionada con ingreso, régimen y capacidad estatal.

### Frontera: validar un potencial

¿Cómo se valida una variable de disposición? Hay tres estrategias, de calidad creciente.

La primera es la **coincidencia de curvas**: se dibuja el MMP junto a un recuento de disturbios. Es débil, porque dos series que suben o bajan con el tiempo se parecerán por motivos triviales (como dos plantas que crecen en el mismo jardín, no porque una cause a la otra) y porque los recuentos de disturbios dependen de la intensidad del registro, que crece con la prensa y la policía.

La segunda es la **variación de corto plazo alrededor de la tendencia**. Se pregunta si los años con deterioro inusual tienen más protesta que sus vecinos. John Bohstedt, estudiando los motines ingleses y galeses en torno a 1790-1810, mostró que la probabilidad y la forma del motín dependían mucho del tipo de comunidad y de las relaciones políticas locales, incluso bajo presiones de precios compartidas (Bohstedt, 1983). Ese tipo de diseño es el que permite separar agravio y capacidad.

La tercera es la **interacción condicional**. La TED predice que el potencial popular alto se traduce en crisis sobre todo cuando coincide con fractura de élites y estrés fiscal. El contraste exige comparar episodios de MMP alto con élites unidas contra episodios de MMP alto con élites divididas. La Guerra de las Harinas frente a 1789 es exactamente esa comparación, con el inconveniente de que se trata de dos observaciones elegidas sabiendo el resultado.

La frontera abierta está en construir paneles regionales donde precios, edades, organización y protesta se midan para muchas unidades con reglas fijadas de antemano, incluyendo las muchas regiones-año en que no pasó nada.

## 🧮 Ejemplo trabajado

![Barras apiladas: con la canasta de trigo el 59 % del aumento se atribuye al ingreso; con la canasta barata y más días trabajados, el 56 % se atribuye a la urbanización.](../../assets/diagramas/clases/C044-ejemplo.svg)

Trabajaremos con un condado **ficticio**, Westmarch, observado en 1580 y en 1630. Todas las cifras son inventadas. El objetivo es calcular el cambio del potencial de movilización con dos medidas de ingreso y ver qué parte de la conclusión depende de la elección.

| Variable (ficticia) | 1580 | 1630 |
|---|---|---|
| Jornal nominal (peniques) | 6,0 | 9,0 |
| Costo de la canasta A, intensiva en trigo (índice) | 100 | 250 |
| Costo de la canasta B, con cereales baratos (índice) | 100 | 200 |
| Días remunerados al año | 210 | 250 |
| Proporción urbana | 0,10 | 0,13 |
| Población de 15 a 29 sobre adultos | 0,40 | 0,44 |

**Paso 1. Jornal real con la canasta A.** El jornal nominal se multiplicó por 1,5 y la canasta por 2,5, de modo que

$$
w_A=\frac{9/6}{250/100}=\frac{1{,}5}{2{,}5}=0{,}60.
$$

El jornal real cayó 40 %.

**Paso 2. Ingreso anual real con la canasta B.** Ahora incorporamos la sustitución de consumo y el aumento de días trabajados:

$$
w_B=\frac{(9\times250)/(6\times210)}{200/100}=\frac{2250/1260}{2}\approx0{,}893.
$$

El ingreso anual real cayó alrededor de 11 %. Son el mismo condado, los mismos años y los mismos jornales. La diferencia entre 40 % y 11 % proviene de dos supuestos defendibles.

**Paso 3. Construir el potencial.** Usaremos un modelo didáctico en que el potencial es proporcional a la inversa del ingreso, a la proporción urbana y al peso juvenil, todos expresados como razones respecto de 1580:

$$
\text{MMP}=\frac{1}{w}\times\frac{u_{1630}}{u_{1580}}\times\frac{j_{1630}}{j_{1580}}.
$$

El factor urbano es $0{,}13/0{,}10=1{,}30$ y el juvenil $0{,}44/0{,}40=1{,}10$. Entonces

$$
\text{MMP}_A=\frac{1}{0{,}60}\times1{,}30\times1{,}10\approx2{,}38,\qquad \text{MMP}_B=\frac{1}{0{,}893}\times1{,}30\times1{,}10\approx1{,}60.
$$

**Paso 4. Descomponer.** En logaritmos, $\ln 2{,}38\approx0{,}869$ se reparte en 0,511 por ingreso (59 %), 0,262 por urbanización (30 %) y 0,095 por juventud (11 %). En cambio $\ln 1{,}60\approx0{,}471$ se reparte en 0,113 por ingreso (24 %), 0,262 por urbanización (56 %) y 0,095 por juventud (20 %). Con la medida A, la historia de Westmarch es una historia de empobrecimiento. Con la medida B, es ante todo una historia de urbanización.

**Paso 5. Preguntar por la unidad de la urbanización.** El factor urbano pesa mucho porque se expresa como razón sobre una base pequeña: tres puntos porcentuales adicionales son un aumento del 30 %. Si hubiéramos usado la proporción no urbana inversa, $(1-0{,}10)/(1-0{,}13)\approx1{,}034$, el mismo cambio demográfico aportaría apenas 3 %. No hay una respuesta neutral; debe haber una justificación del mecanismo por el cual la concentración actúa.

**Paso 6. Redactar.** «En Westmarch (ficticio), el potencial de movilización popular aumentó entre 1580 y 1630 bajo ambas especificaciones, en un factor de 1,6 a 2,4. El signo es robusto a la elección de canasta y a la inclusión de días trabajados. La atribución del aumento al empobrecimiento no lo es: su participación varía entre 24 % y 59 %». Obsérvese la forma del enunciado. Separa lo que sobrevive a ambos supuestos de lo que depende de uno.

## 💻 Práctica en código

El programa generaliza el paso de dos canastas a todo un continuo. Parte de tres precios ficticios (cereal caro, cereal barato y bienes no alimentarios), recorre las ponderaciones posibles de la canasta y el número de días trabajados en la fecha final, y reporta el rango de la caída del ingreso real. La pregunta es cuántas de las especificaciones razonables superan un umbral de «deterioro grave», fijado aquí en 25 %.

```python
precio = {"trigo": 2.70, "avena": 2.05, "otros": 1.60}   # veces el nivel inicial
jornal, dias0 = 1.50, 210

resultados = []
for alim in (0.60, 0.65, 0.70, 0.75, 0.80):
    for parte_trigo in (0.20, 0.40, 0.60, 0.80, 1.00):
        cereal = parte_trigo * precio["trigo"] + (1 - parte_trigo) * precio["avena"]
        canasta = alim * cereal + (1 - alim) * precio["otros"]
        for dias1 in (210, 230, 250, 270):
            w = jornal * (dias1 / dias0) / canasta
            resultados.append((w, alim, parte_trigo, dias1))

resultados.sort()
caidas = [100 * (1 - r[0]) for r in resultados]
graves = sum(c > 25 for c in caidas)
print(f"especificaciones evaluadas: {len(resultados)}")
print(f"caida maxima:  {caidas[0]:5.1f} %  (alimentos, trigo, dias = {resultados[0][1:]})")
print(f"caida minima:  {caidas[-1]:5.1f} %  (alimentos, trigo, dias = {resultados[-1][1:]})")
print(f"caida mediana: {caidas[len(caidas)//2]:5.1f} %")
print(f"deterioro grave (>25 %): {graves} de {len(resultados)} "
      f"({100*graves/len(resultados):.0f} %)")
for d in (210, 230, 250, 270):
    sub = [100 * (1 - r[0]) for r in resultados if r[3] == d]
    print(f"  dias={d}: caida media {sum(sub)/len(sub):5.1f} %")
```

La primera parte de la salida da los extremos. La mayor caída corresponde a la combinación de mucho gasto alimentario, todo en trigo y sin aumento de días; la menor, a poco gasto alimentario, predominio del cereal barato y muchos más días de trabajo. La distancia entre ambas es de varias decenas de puntos porcentuales con los mismos precios y el mismo jornal.

Las últimas cuatro líneas aíslan el supuesto de días. Verás que pasar de 210 a 270 días reduce la caída media de forma sustancial, por sí solo. Ese resultado tiene una lectura incómoda para cualquier índice de bienestar: un hogar que mantiene su ingreso trabajando casi 30 % más puede aparecer como no deteriorado. Si tu concepto es el agravio, quizá quieras medir ingreso por hora o por día; si es la capacidad de subsistir, ingreso anual.

Como extensión, añade una columna de alquiler con su propio precio y su propia ponderación, y comprueba si alguna conclusión sobre el signo del cambio se invierte. Después reemplaza el umbral de 25 % por 15 % y 35 % y anota cuánto se mueve la fracción de especificaciones «graves».

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido es el patrón de las crisis de subsistencias. En la Europa moderna fueron ocasiones recurrentes de acción colectiva, con formas reconocibles, objetivos con frecuencia limitados y una relación estrecha con ideas sobre cuál era un abasto legítimo. La historiografía del motín, de Thompson (1971) a Bouton (1993) y Bohstedt (1983), es amplia y converge en este punto, así que podemos darlo por bastante firme.

Con menos seguridad, pero con apoyo razonable, el crecimiento demográfico del largo siglo XVI se acompañó en buena parte de Europa de un deterioro del poder de compra del trabajo pagado por día. La dirección general aparece en muchas series; la magnitud es otra cuestión, y su traducción a ingreso familiar anual está abierta tras trabajos como el de Humphries y Weisdorf (2019). Algo parecido ocurre con la asociación entre cohortes juveniles grandes y violencia política, que se observa en paneles contemporáneos (Urdal, 2006). Llevarla hacia atrás, a sociedades con otra estructura de edades, otra mortalidad y otro significado de la juventud, es un paso adicional que no está demostrado.

La discusión empieza en dos lugares. El primero es si la combinación de ingreso, urbanización y juventud mide algo mejor que cada pieza. Como las tres comparten una causa demográfica, su producto puede comportarse como una transformación no lineal del tamaño de la población. Un defensor de la teoría responderá, con razón, que la predicción relevante es la interacción con los otros dos componentes; un crítico preguntará entonces por qué no se exhibe esa interacción en un panel con casos negativos. El segundo es el orden entre agravio y organización: la posición de Tilly (1978), en su versión fuerte, sostiene que, controlando por capacidad organizativa y oportunidad, el deterioro material añade poco. Como los datos históricos rara vez permiten medir ambas cosas con calidad comparable, la disputa suele decidirse según cuál variable está mejor documentada en el caso.

Hay cosas que la evidencia no permite decir. No hay un umbral de salario real por debajo del cual las sociedades se rebelen. Que no haya protesta registrada no indica ausencia de agravio, porque la resistencia cotidiana, la evasión fiscal y la emigración dejan otras huellas o ninguna. Un MMP alto tampoco permite atribuir intenciones a grupos o personas, y no autoriza a leer toda protesta como un síntoma patológico: muchas movilizaciones populares fueron demandas de derechos con contenido propio, y describirlas solo como descarga de presión borra lo que sus participantes querían, un problema discutido en [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md).

## 🌎 Desde Chile y América Latina

La historia chilena ofrece episodios que ponen a prueba cada eslabón del indicador. La huelga portuaria de Valparaíso de 1903, la «huelga de la carne» en Santiago en 1905 y la movilización salitrera que terminó en la matanza de la Escuela Santa María de Iquique en 1907 ocurrieron en ciudades o puertos, con poblaciones trabajadoras concentradas y en gran parte jóvenes, con organizaciones en formación y con conflictos sobre precios, moneda y condiciones de pago. Un MMP construido solo con salario real captaría una parte. La concentración en faenas y campamentos, que la proporción urbana nacional mide mal, y el pago en fichas canjeables en pulperías de las compañías serían centrales.

El mundo rural plantea la objeción inversa. Durante largos periodos, inquilinos y peones del valle central vivieron en condiciones muy duras con niveles de protesta abierta relativamente bajos. Arnold Bauer examinó la sociedad rural chilena atendiendo a la abundancia de mano de obra, la estructura de la hacienda y la capacidad de los propietarios para captar los beneficios de los ciclos exportadores (Bauer, 1975), y Gabriel Salazar siguió las trayectorias del peonaje, incluidas formas de fuga, bandolerismo e insubordinación que no se parecen a una huelga (Salazar, 1985). Un recuento de protestas urbanas tomado como variable dependiente declararía quieto un campo que tenía otros repertorios.

El estallido de octubre de 2019 es el caso contemporáneo obligado. Ocurrió tras décadas de reducción fuerte de la pobreza por ingresos y con un detonante de poca magnitud aparente, el alza de la tarifa del metro de Santiago. Es incompatible con un MMP de privación absoluta. Puede ser compatible con uno de posición relativa y expectativas, en línea con diagnósticos anteriores sobre trato, desigualdad y percepción de privilegios en el país. La cautela necesaria: esa compatibilidad se establece después del hecho. Para que cuente como evidencia habría que mostrar que la misma regla de medición no anunciaba estallidos equivalentes en años o países donde no ocurrieron.

## 🛠️ Taller y ejercicios

**Taller: auditoría de una serie salarial.** Toma una serie de remuneraciones publicada para alguna región latinoamericana antes de 1930, de un libro o artículo que puedas conseguir en una biblioteca. Produce una ficha de dos páginas con: población de trabajadores representada; unidad de pago y componentes en especie; deflactor y ponderaciones; supuesto sobre días trabajados; años faltantes y método de relleno; dos especificaciones alternativas razonables; y un párrafo final titulado «Qué puedo afirmar sobre presión popular con esta serie». Si la fuente no permite completar un campo, escribe «no informado» y no lo infieras. Si lo haces con otra persona, comparen sus fichas y discutan dónde difieren.

**Ejercicio 1 (básico).** El salario nominal sube de 20 a 30, la canasta de 100 a 125 y el producto nominal por persona de 200 a 420. Calcula el cambio del salario real y el del salario relativo.

<details>
<summary>Solución</summary>

El salario real se multiplica por $(30/20)/(125/100)=1{,}5/1{,}25=1{,}20$: sube 20 %. El salario relativo pasa de $20/200=0{,}100$ a $30/420\approx0{,}071$: cae cerca de 29 %. Un indicador de privación absoluta leería mejora y uno de posición relativa leería deterioro fuerte.

</details>

**Ejercicio 2 (básico-intermedio).** Asigna cada hallazgo de archivo al eslabón que informa (agravio, capacidad u oportunidad): (a) un gremio de tejedores mantiene un fondo común; (b) la guarnición de la ciudad ha sido enviada a una guerra exterior; (c) el cabildo suspende la regulación tradicional del precio del pan.

<details>
<summary>Solución</summary>

(a) Capacidad de acción colectiva: aporta organización y recursos. (b) Oportunidad: reduce la probabilidad o la rapidez de la represión. (c) Agravio, en el sentido de la economía moral, porque viola una regla percibida como legítima; puede elevar la disposición a protestar incluso antes de que el precio suba.

</details>

**Ejercicio 3 (intermedio).** Con los datos de Westmarch, calcula el MMP usando el jornal real (sin días) y la canasta B. Ubica el resultado entre los dos ya obtenidos.

<details>
<summary>Solución</summary>

El jornal real con canasta B es $1{,}5/2{,}0=0{,}75$. Entonces $\text{MMP}=(1/0{,}75)\times1{,}30\times1{,}10\approx1{,}91$. Queda entre 1,60 y 2,38. El ejercicio permite separar los dos supuestos: cambiar de canasta lleva el índice de 2,38 a 1,91, y añadir los días trabajados lo lleva de 1,91 a 1,60.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un investigador muestra que, en una provincia, el número anual de motines registrados y su MMP crecieron juntos entre 1780 y 1880, con correlación de 0,85. Da dos explicaciones de esa correlación que no impliquen que el MMP cause motines y propón un análisis para cada una.

<details>
<summary>Solución</summary>

Primera: ambas series tienen tendencia; se analiza la asociación entre desviaciones respecto de la tendencia o entre primeras diferencias. Segunda: el registro mejora con la prensa y la policía, que crecen con la urbanización, componente del propio MMP; se usa como placebo otro suceso cuya frecuencia real no debería depender del MMP pero cuyo registro sí dependa de la prensa, por ejemplo incendios accidentales reportados. Si el placebo también correlaciona con fuerza, el registro es un confusor serio.

</details>

**Ejercicio 5 (avanzado).** Diseña un contraste de la proposición «un MMP alto produce crisis solo en presencia de élites divididas» con regiones francesas entre 1760 y 1795. Indica unidades, variables, qué resultado contaría en contra y la principal amenaza a la validez.

<details>
<summary>Solución</summary>

Unidades: regiones-año. Variables: desviación del precio real del pan y peso urbano para el componente popular; conflictos documentados entre autoridades o cuerpos privilegiados locales para la división de élites, codificados sin mirar la protesta; episodios de protesta de escala definida como resultado. Contaría en contra que el efecto del componente popular fuese igual con élites unidas que divididas, o nulo en ambos casos. La amenaza principal es la causalidad inversa: la protesta misma puede dividir a las autoridades locales, por lo que la división debe medirse con rezago y con fuentes anteriores al episodio.

</details>

## ⚠️ Errores frecuentes

**Tomar el jornal por el ingreso.** Sin supuestos sobre días, pagos en especie y trabajo del resto del hogar, un jornal real es el precio de una jornada de ciertos trabajadores.

**Cambiar de concepto según el caso.** Usar salario absoluto cuando cayó y salario relativo cuando el absoluto subió garantiza encontrar deterioro antes de casi cualquier protesta. El concepto se fija antes.

**Tratar los tres indicadores como evidencia independiente.** Ingreso, urbanización y juventud responden en parte al mismo crecimiento demográfico. Que los tres suban no equivale a tres confirmaciones.

**Validar contra los episodios famosos.** Comprobar que el índice era alto en 1789 no informa sobre su tasa de falsas alarmas. Hay que mirar 1775 y todos los años altos sin crisis.

**Leer quietud como conformidad.** La ausencia de motines en un registro puede reflejar represión, repertorios no registrados o falta de archivo.

**Convertir un indicador poblacional en perfil de riesgo.** El peso juvenil de una región no autoriza ninguna inferencia sobre la peligrosidad de sus jóvenes. Hacerla es una falacia ecológica con consecuencias políticas graves.

## ✅ Autoevaluación y rúbrica

Imagina que una amiga te cuenta que «los salarios cayeron, así que habrá protestas». Intenta contestarle por escrito, sin mirar la clase, con ayuda de estas preguntas:

1. ¿Qué mecanismo de movilización presupone cada uno: salario real, salario relativo y privación relativa?
2. ¿Por qué el supuesto sobre días trabajados puede cambiar la conclusión sobre deterioro, y qué medida elegirías según el concepto?
3. ¿Qué añade la noción de economía moral que un índice de precios no puede captar?
4. ¿Por qué es un problema que los tres componentes del MMP compartan causa?
5. ¿Qué comparación mínima necesitarías para sostener que el potencial popular importa en interacción con la división de élites?
6. Vuelve a la serie que elegiste en el caso de apertura. ¿La mantendrías? ¿Qué dejaría de ver?

La ficha del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Población representada | 20 % | No la identifica | Describe oficio, lugar y periodo | Estima qué grupos quedan fuera y con qué sesgo probable |
| Deflactor y unidades | 30 % | Copia el índice sin abrirlo | Reconstruye canasta y ponderaciones | Recalcula con una canasta alternativa |
| Supuestos sobre trabajo | 20 % | Los omite | Explicita días y pagos en especie | Muestra cómo cambia la tendencia |
| Alcance de la conclusión | 30 % | Infiere protesta desde salario | Limita a presión material | Separa agravio, capacidad y oportunidad |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - No es lo mismo ganar poco que ganar menos en comparación con el resto.
> - Un jornal es el pago de un día; no es el ingreso de una familia.
> - Hay que elegir qué se va a medir antes de mirar qué dato confirma la historia.
> - Un índice alto antes de una crisis famosa no dice cuántas veces estuvo alto sin que pasara nada.
> - Que haya muchos jóvenes en un lugar no dice nada sobre la peligrosidad de esos jóvenes.
>
> **Si te quedas con una sola idea:** la gente puede estar mejor que antes y, a la vez, mucho peor que el resto.
>
> 💡 **Tip:** Fija en la cabeza la diferencia entre salario real (qué puedo comprar) y salario relativo (qué parte me toca). Media clase sale de ahí.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Origen de la combinación de salario, urbanización y juventud. Leer la construcción del potencial popular para Inglaterra preguntando qué serie sostiene cada término.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Uso del componente popular en ciclos agrarios. Leer los ciclos inglés y francés comparando qué indicador se emplea en cada uno.
- Gurr, T. R. (1970). *Why Men Rebel*. Princeton University Press. — Formulación clásica de la privación relativa. Leer los primeros capítulos con la pregunta de cómo se medirían expectativas históricas.
- Tilly, C. (1978). *From Mobilization to Revolution*. Addison-Wesley. — La objeción organizativa en su versión fuerte. Leer el modelo de movilización antes de interpretar cualquier índice de agravio.
- Thompson, E. P. (1971). *The moral economy of the English crowd in the eighteenth century*. Past & Present. — Texto fundamental sobre el motín de subsistencias. Leer entero y preguntar qué variable faltaría en un panel de precios.
- Bouton, C. A. (1993). *The Flour War: Gender, Class, and Community in Late Ancien Régime French Society*. Pennsylvania State University Press. — Estudio del caso de apertura. Leer la geografía de los disturbios y la composición de las multitudes.
- Phelps Brown, E. H., Hopkins, S. V. (1956). *Seven centuries of the prices of consumables, compared with builders' wage-rates*. Economica. — La serie clásica. Leer la construcción de la canasta antes de mirar el gráfico.
- Humphries, J., Weisdorf, J. (2019). *Unreal wages? Real income and economic growth in England, 1260–1850*. The Economic Journal. — Crítica desde contratos anuales. Leer la comparación entre jornales e ingresos.
- Urdal, H. (2006). *A clash of generations? Youth bulges and political violence*. International Studies Quarterly. — Evidencia comparada sobre juventud. Leer la definición de la variable y sus controles.
- Salazar, G. (1985). *Labradores, peones y proletarios*. Ediciones Sur. — Repertorios populares chilenos del siglo XIX. Leer preguntando qué formas de conflicto perdería un recuento de motines.
- Bauer, A. J. (1975). *Chilean Rural Society from the Spanish Conquest to 1930*. Cambridge University Press. — Estructura agraria y oferta de trabajo en el valle central. Leer los capítulos sobre el siglo XIX.
- Bohstedt, J. (1983). *Riots and Community Politics in England and Wales, 1790–1810*. Harvard University Press. — Variación local del motín. Leer la tipología de comunidades.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C043 · Teoría estructural-demográfica](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C045 · Sobreproducción de élites →](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
