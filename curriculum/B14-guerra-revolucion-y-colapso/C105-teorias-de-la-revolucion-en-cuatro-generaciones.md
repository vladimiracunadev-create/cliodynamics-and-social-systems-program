<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C104 · Guerras civiles: codicia, agravio y oportunidad](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C106 · Golpes de Estado y quiebre democrático →](../B14-guerra-revolucion-y-colapso/C106-golpes-de-estado-y-quiebre-democratico.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
<!-- /nav -->

# C105 · Teorías de la revolución en cuatro generaciones

> **Bloque:** [B14 · Guerra, revolución y colapso](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — hay acuerdo amplio en que crisis estatal, división de élites y movilización importan; no lo hay sobre una teoría general ni sobre la capacidad de anticipar estallidos concretos.

![Escalera de cuatro generaciones de teorías de la revolución, cada peldaño con su pregunta y la grieta que motivó al siguiente](../../assets/diagramas/clases/C105.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se ha explicado por qué ocurren las revoluciones, en cuatro generaciones de teorías donde cada una intenta resolver lo que la anterior dejó pendiente. El problema de fondo es que si estudias solo revoluciones que ocurrieron, no sabes en cuántos lugares se daba lo mismo y no pasó nada.
>
> **Piénsalo así.** Si entrevistas solo a parejas que se separaron, vas a encontrar que todas discutían por plata. Para saber si eso separa, tienes que mirar también a las parejas que discuten por plata y siguen juntas.
>
> **Al terminar vas a poder** recorrer las grandes teorías de la revolución y diseñar una comparación que incluya los casos en que no la hubo.
<!-- /intro -->

## 🏛️ Caso de apertura

El 18 de septiembre de 1810, un cabildo abierto reunido en Santiago formó una junta de gobierno que juró fidelidad a Fernando VII. En Caracas, en Buenos Aires y en Bogotá, ese mismo año, se habían formado o se formaban juntas con fórmulas emparentadas. Ninguna de esas ceremonias se presentó, en su origen inmediato, como el comienzo de un orden social nuevo. Quince años después, la monarquía había perdido casi todo su imperio continental americano, la soberanía se predicaba de naciones, se habían redactado constituciones, abolido títulos y tribunales, iniciado procesos de abolición de la esclavitud y arruinado o reconfigurado una parte considerable de las élites coloniales.

¿Fue una revolución? François-Xavier Guerra sostuvo que sí, y en un sentido profundo: una mutación en los lenguajes políticos, en la idea de soberanía y en las formas de sociabilidad, desencadenada por la crisis de 1808 y común a España y América (Guerra, 1992). Quien mida revolución por la transformación de la estructura de clases y de la propiedad responderá con mucha más cautela: en gran parte del continente, la tierra siguió concentrada, el tributo indígena reapareció bajo otros nombres en varios países y la servidumbre rural persistió. Y quien la mida por la toma violenta del poder por actores excluidos encontrará que, con excepciones importantes, fueron élites criollas y jefes militares quienes terminaron gobernando.

Ahora pon el caso bajo presión comparativa. La crisis de autoridad de 1808 fue común a todos los dominios. Sin embargo, el virreinato del Perú se mantuvo en lo sustancial bajo control realista hasta la llegada de ejércitos desde el sur y desde el norte, y Cuba siguió siendo española durante el resto de la vida de casi todos los protagonistas. Cualquier teoría que explique Caracas y Buenos Aires por la crisis imperial debe explicar Lima y La Habana con la misma crisis presente.

Antes de seguir, escribe qué variable o combinación de variables propondrías para separar esos casos, y marca si la conocías antes de saber cómo terminaron. Esa marca es el problema central de la clase.

## 🎯 Propósito

Caracas y Lima recibieron la misma crisis de la monarquía y no hicieron lo mismo. Esa asimetría es un buen antídoto contra la forma más cómoda de teorizar sobre revoluciones, que consiste en mirar Francia, Rusia o China, anotar lo que tenían en común —deudas, élites peleadas, gente en la calle— y llamar causa a la coincidencia. Mientras no sepas cuántas veces esas mismas cosas estuvieron presentes y no pasó nada, no sabes si explican algo.

Vas a recorrer un siglo de intentos de responder qué hace caer un orden político entero. Conviene leerlos como una conversación: la primera generación describió bien cómo se desarrolla una revolución y no supo decir por qué empieza; la segunda propuso tensiones sociales y descubrió que el malestar abunda; la tercera miró el quiebre del Estado y dejó fuera ideas y decisiones; la cuarta las reintrodujo y carga ahora con el riesgo de explicarlo todo. Saber qué problema resolvía cada una te permite reconocer de qué generación es un argumento que leas hoy, y cuál es su punto débil.

El trabajo concreto será diseñar una comparación que incluya casos negativos, calcular cuánto eleva el riesgo una combinación de condiciones y entender, con un modelo de umbrales, cómo dos sociedades casi idénticas pueden terminar en desenlaces opuestos. Al final podrás volver a 1810 y preguntar en qué sentido hubo revolución sin haber decidido la respuesta antes de mirar.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Caracterizar** las cuatro generaciones por su pregunta, su método y su problema abierto.
2. **Distinguir** situación revolucionaria, resultado revolucionario y revolución social.
3. **Explicar** el argumento de Skocpol y la teoría estructural-demográfica de Goldstone, con sus críticas.
4. **Demostrar** el sesgo de selección sobre la variable dependiente con una tabla de casos.
5. **Simular** un modelo de umbrales de participación y analizar su sensibilidad.
6. **Evaluar** qué puede pronosticarse sobre inestabilidad política y qué no.
7. **Argumentar** en qué sentidos las independencias hispanoamericanas fueron revolución.

**Prerrequisitos:** causalidad y mecanismos ([C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md)), teoría estructural-demográfica ([C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md)), críticas y alternativas ([C048](../B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md)) y la clase sobre guerras civiles ([C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md)).

## 🧩 Conceptos clave

**Situación revolucionaria.** Es el momento en que dos o más bloques sostienen a la vez que ellos son quienes deben gobernar, y una parte importante de la población respalda al desafiante. Charles Tilly lo llamó soberanía múltiple: coaliciones rivales que reclaman autoridad, gente que obedece en parte a la alternativa y un gobierno que no puede o no quiere aplastarla (Tilly, 1978). Se reconoce porque el reclamo es por el poder mismo. Una huelga general enorme que exige cambios de política, pero no el gobierno, no alcanza esta definición.

**Resultado revolucionario.** Es lo que ocurre si el desafiante gana: el poder del Estado pasa de quienes lo tenían a una coalición nueva por vías que el orden vigente no preveía. Se verifica con dos señales, que cambie el grupo gobernante y las reglas de acceso al poder, y que la movilización popular haya sido parte del proceso. Se confunde con el golpe palaciego, donde cambian los gobernantes sin movilización y por lo tanto no hay resultado revolucionario.

**Revolución social.** Es la categoría más exigente: una transformación rápida y básica del Estado y de la estructura de clases, acompañada y en parte hecha por levantamientos desde abajo. Es la definición de Theda Skocpol y pide que coincidan el cambio político y el cambio en las relaciones entre clases (Skocpol, 1979). Un cambio de régimen con constitución nueva y propiedad intacta puede ser una revolución política y no una social, y por eso la misma pregunta («¿fue una revolución?») recibe respuestas distintas.

**Umbral de participación.** Pregúntate cuántas personas tendrían que salir a la calle para que tú también salieras. Esa cifra, expresada como proporción de los demás, es tu umbral. Mark Granovetter propuso describir una población por la distribución de esos umbrales y calcular el resultado agregado como punto fijo, el nivel de participación en el que nadie más cambia de decisión (Granovetter, 1978). Un detalle importante: dos poblaciones casi idénticas pueden producir resultados opuestos. Lo que no se puede hacer es medir umbrales después del estallido diciendo que «la gente estaba lista»: eso no los mide, los reconstruye desde el resultado.

**Caso negativo.** Es una unidad donde el resultado era posible y no ocurrió. Sin ellos no se puede estimar riesgo, porque solo se ve a quienes ganaron la lotería. Para incluir un caso negativo se justifica que tenía al menos parte de las condiciones que la teoría considera relevantes, con criterios fijados antes de saber el desenlace. Comparar Francia en 1789 con una sociedad de cazadores-recolectores entrega un caso sin revolución y ninguna información útil.

## 📖 Desarrollo

### Primera generación: historias naturales

En las primeras décadas del siglo XX, un grupo de sociólogos e historiadores intentó describir la secuencia típica de una revolución. Lyford Edwards propuso fases que incluían la deserción de los intelectuales, el colapso, el gobierno de moderados y el ascenso de radicales (Edwards, 1927). Crane Brinton, en la obra más leída de esa generación, comparó Inglaterra, Estados Unidos, Francia y Rusia y usó la metáfora de una fiebre con incubación, crisis, delirio y convalecencia (Brinton, 1938).

El aporte fue reconocer regularidades de secuencia, algunas todavía útiles: la importancia de la defección de sectores de élite, la inestabilidad de los primeros gobiernos posrevolucionarios. El problema abierto era doble. Los casos se eligieron porque fueron grandes revoluciones, y la descripción de cómo se desarrollan no explica **por qué empiezan allí y entonces**.

### Segunda generación: modernización y tensión

Entre los años cincuenta y setenta, la respuesta se buscó en desequilibrios sociales y psicológicos producidos por el cambio. James Davies formuló la curva en J: la revolución sería probable cuando un periodo prolongado de mejora es seguido por una reversión brusca que abre una brecha entre expectativas y realidad (Davies, 1962). Chalmers Johnson la pensó como respuesta a una desincronización entre valores y entorno en un sistema social (Johnson, 1966). Gurr, visto en [C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md), generalizó la privación relativa.

Tilly formuló la objeción decisiva desde dentro del periodo: el descontento es mucho más común que la revolución, y lo que distingue a los episodios es la capacidad de grupos organizados para movilizar recursos y disputar el poder, junto con la estructura de oportunidades y de represión (Tilly, 1978). El problema abierto de esta generación fue que sus variables centrales (frustración, desajuste de valores) se inferían con facilidad del resultado: si hubo revolución, es que había frustración. Y no explicaban ni la organización ni el Estado.

### Tercera generación: el Estado en el centro

Theda Skocpol reordenó el campo. Comparó Francia, Rusia y China, con casos de contraste donde no hubo revolución social, y argumentó que las revoluciones sociales no se «hacen»: ocurren cuando un Estado agrario sometido a presión militar internacional no puede extraer recursos adicionales porque clases dominantes con capacidad de veto se lo impiden, el aparato se quiebra y campesinados con autonomía organizativa pueden rebelarse (Skocpol, 1979). La capacidad del Estado para obtener recursos de quienes tienen el dinero y las armas, es decir, cómo se financia quien gobierna, se vuelve aquí el eje causal.

Jack Goldstone añadió la demografía y la sincronía. En su modelo, el crecimiento sostenido de la población en sociedades agrarias poco flexibles produce a la vez inflación y tensión fiscal, competencia entre élites por posiciones escasas y empobrecimiento popular urbano y rural; la ruptura sobreviene cuando los tres procesos coinciden (Goldstone, 1991). Es la base de la teoría estructural-demográfica estudiada en [B08](../B08-teoria-estructural-demografica/README.md).

Las críticas fueron de tres tipos: la exclusión de la agencia, de las ideas y de la cultura; la dificultad de aplicar el modelo a revoluciones urbanas o contra Estados que no eran agrarios; y un problema de diseño que Barbara Geddes hizo explícito, al mostrar que elegir los casos en función del resultado puede sostener conclusiones que se debilitan cuando se amplía la muestra con países que cumplían las condiciones (Geddes, 1990).

### Cuarta generación: coyuntura, redes e ideas

En una síntesis programática, Goldstone describió la agenda de una cuarta generación: tratar la estabilidad como algo que debe explicarse, incorporar liderazgo, identidad, ideología, redes e influencias internacionales y estudiar un universo de casos mucho mayor, incluidas revoluciones fallidas, no violentas y democratizadoras (Goldstone, 2001).

Esa agenda se ha desplegado en varias direcciones. Timur Kuran explicó por qué las revoluciones de 1989 sorprendieron a casi todos: bajo regímenes represivos, las personas ocultan sus preferencias, de modo que la disposición a oponerse es inobservable hasta que una cascada la revela (Kuran, 1991). Erica Chenoweth y Maria Stephan compararon campañas violentas y no violentas y argumentaron que las segundas tuvieron éxito con mayor frecuencia, en parte por su capacidad de atraer participación amplia y de inducir defecciones (Chenoweth y Stephan, 2011). George Lawson propuso entender las revoluciones como procesos relacionales e internacionales con trayectorias, sin leyes invariantes (Lawson, 2019). Y Mark Beissinger documentó, con una base amplia de episodios, un desplazamiento histórico desde revoluciones rurales y sociales hacia revoluciones urbanas y cívicas, con otras tácticas, coaliciones y resultados (Beissinger, 2022).

El diagrama organiza las cuatro generaciones por la pregunta que cada una intentó responder.

```mermaid
flowchart TD
    A["Primera: cómo se desarrolla una revolución"] -->|"Problema: por qué empieza"| B["Segunda: qué tensión la produce"]
    B -->|"Problema: el descontento es ubicuo"| C["Tercera: cuándo se quiebra el Estado"]
    C -->|"Problema: agencia, ideas y casos elegidos"| D["Cuarta: qué interacciones la producen"]
    D -->|Problema abierto| E[Demasiadas variables y poca refutación]
    E --> F[Universos amplios con casos negativos]
    E --> G[Modelos explícitos de interacción]
    E --> H[Evaluación predictiva fuera de muestra]
```

### Medición y pronóstico

¿Puede anticiparse la inestabilidad política? El proyecto conocido como Political Instability Task Force publicó un modelo que clasificaba con considerable acierto, con dos años de anticipación, inicios de episodios de inestabilidad grave —guerras civiles, quiebres de régimen, genocidios— usando pocas variables, entre las que destacaba el tipo de régimen, en particular democracias parciales con faccionalismo, junto a mortalidad infantil, conflictos en países vecinos y discriminación estatal (Goldstone et al., 2010).

Hay que leer ese resultado con la disciplina de [C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md). El objeto pronosticado es una categoría amplia, no «una revolución». Buena parte del desempeño se obtiene en comparaciones entre países muy distintos, y distinguir qué año estallará un país ya clasificado como vulnerable es más difícil. Y los modelos estructurales identifican riesgo de fondo, mientras que las cascadas de Kuran sitúan el momento en variables que no se observan de antemano. Ambas cosas pueden ser verdaderas.

### El eslabón coercitivo

Si hubiera que elegir una sola variable en la que convergen las generaciones tercera y cuarta, sería la conducta de quienes tienen las armas. Una situación revolucionaria puede sostenerse semanas o años; se convierte en resultado, con mucha frecuencia, cuando unidades militares o policiales se niegan a disparar, se dividen o cambian de lado. Skocpol lo trata como quiebre del aparato represivo, a menudo por derrota en una guerra externa. Chenoweth y Stephan lo tratan como defección inducida por la amplitud de la participación. El modelo de umbrales puede leerse también desde dentro del cuartel: cada oficial o soldado decide en función de cuántos espera que obedezcan.

Ponerlo en el centro tiene tres ventajas empíricas. Es observable con cierta precisión temporal: órdenes incumplidas, deserciones, unidades acuarteladas, declaraciones de mandos. Admite variación dentro de un mismo caso, entre regimientos, armas o guarniciones, lo que multiplica las observaciones disponibles sin inventar revoluciones nuevas. Y genera predicciones arriesgadas, por ejemplo que la desobediencia sea mayor en unidades reclutadas localmente y enviadas a reprimir a su propia región que en unidades traídas de fuera.

El caso conductor se deja leer así. Los ejércitos realistas en América estuvieron compuestos en gran proporción por americanos, de modo que la cuestión de su lealtad fue la cuestión misma de la guerra. El pronunciamiento de Rafael del Riego en enero de 1820, con tropas concentradas en Andalucía para embarcarse hacia el Río de la Plata, fue una defección en la península que alteró de manera decisiva el equilibrio americano: la gran expedición no zarpó y el retorno de la Constitución reordenó los cálculos de oficiales realistas en México, donde Agustín de Iturbide pasó en 1821 de combatir la insurgencia a encabezar la independencia. Una teoría que solo mida condiciones estructurales en América no puede fechar ese giro. Una que solo mida decisiones de oficiales no puede explicar por qué esas decisiones encontraron un imperio tan poco capaz de sustituirlos. La clase sobre golpes, [C106](../B14-guerra-revolucion-y-colapso/C106-golpes-de-estado-y-quiebre-democratico.md), estudia qué ocurre cuando la defección se vuelve ella misma la forma de tomar el poder.

### Frontera: qué contaría como progreso

Con cuatro generaciones acumuladas, el riesgo actual es la teoría que lo incluye todo. Una explicación que menciona Estado, élites, demografía, redes, ideas, emociones, liderazgo y contexto internacional no puede perder contra ningún caso. El progreso tendría tres señales: predicciones que excluyan combinaciones observables; desempeño fuera de la muestra con que se construyó la teoría; y mecanismos que funcionen en otra escala, por ejemplo que un modelo de defección de fuerzas armadas prediga qué unidades concretas desobedecerán. Esta última dirección conecta con la clase siguiente sobre golpes y con la de contagio, [C108](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md).

## 🧮 Ejemplo trabajado

![Cuadrícula ficticia de 400 países-década: crisis fiscal y élites divididas coinciden en 110, pero solo 11 terminan en situación revolucionaria](../../assets/diagramas/clases/C105-ejemplo.svg)

Una investigadora propone que la conjunción de **crisis fiscal (F)** y **división de élites (E)** causa situaciones revolucionarias. Los datos que siguen son **ficticios**.

**Paso 1. La evidencia original.** Reúne doce revoluciones célebres y codifica que en once estaban presentes F y E. Informa: «la conjunción aparece en el 92 % de las revoluciones».

**Paso 2. Qué probabilidad se ha estimado.** Lo calculado es $P(F\wedge E\mid \text{revolución})$. Lo que la teoría afirma concierne a $P(\text{revolución}\mid F\wedge E)$ y a su comparación con $P(\text{revolución}\mid\neg(F\wedge E))$. Con solo revoluciones en la muestra, ninguna de las dos es estimable.

**Paso 3. Completar la tabla.** Se define un universo de 400 periodos país-década fijado antes de codificar. Resulta:

| Universo ficticio | Situación revolucionaria | Sin situación revolucionaria | Total |
|---|---|---|---|
| F y E presentes | 11 | 99 | 110 |
| Resto | 1 | 289 | 290 |
| Total | 12 | 388 | 400 |

**Paso 4. Calcular.** $P(\text{rev}\mid F\wedge E)=11/110=10\,\%$. $P(\text{rev}\mid\text{resto})=1/290\approx0{,}34\,\%$. La razón de riesgos es

$$
\frac{0{,}10}{0{,}0034}\approx29.
$$

La conjunción multiplica fuertemente el riesgo y, a la vez, **en nueve de cada diez ocasiones en que está presente no ocurre nada**. Funciona como condición casi necesaria en estos datos y está muy lejos de ser suficiente.

**Paso 5. Comparar con una variable trivial.** Supongamos que la prevalencia de F y E fuera de 92 % en el universo completo, porque se codificaron con criterios laxos («alguna tensión fiscal», «algún desacuerdo entre notables»). Entonces encontrarlas en 11 de 12 revoluciones sería exactamente lo esperable bajo independencia, y la razón de riesgos sería cercana a 1. **El mismo 92 % del paso 1 es compatible con una causa potente y con ninguna relación.** La diferencia está en la prevalencia entre los casos negativos, que era el dato ausente.

**Paso 6. Volver a la pregunta.** Dentro de los 110 periodos con F y E, la pregunta interesante es qué separa a los 11 de los 99. Aquí entran las variables de cuarta generación: lealtad de las fuerzas armadas, redes organizativas, respuesta represiva. La redacción defendible: «La conjunción de crisis fiscal y división de élites eleva el riesgo de situación revolucionaria de 0,3 % a 10 % por década en este universo. No explica cuál de los periodos expuestos deriva en ruptura, y esa segunda pregunta requiere variables distintas».

## 💻 Práctica en código

El programa implementa el modelo de umbrales de Granovetter con poblaciones **sintéticas**. Cada persona tiene un umbral: la fracción de la población que necesita ver movilizada para sumarse. La protesta se inicia con quienes tienen umbral cero y se itera hasta un punto fijo. Sorteamos muchas poblaciones desde **la misma distribución** de umbrales y preguntamos en cuántas la movilización se vuelve masiva. Después modificamos una sola cosa: el umbral medio, como si el régimen perdiera capacidad represiva.

```python
import random

def movilizacion(umbrales):
    n, activos = len(umbrales), 0
    orden = sorted(umbrales)
    i = 0
    while i < n and orden[i] <= activos / n:
        i += 1
        activos = i
    return activos / n

def experimento(media, sigma=0.15, n=400, R=2000, semilla=105):
    rng = random.Random(semilla)
    masivas, finales = 0, []
    for _ in range(R):
        u = [max(0.0, rng.gauss(media, sigma)) for _ in range(n)]
        f = movilizacion(u)
        finales.append(f)
        masivas += f > 0.5
    finales.sort()
    return 100 * masivas / R, 100 * finales[R // 2]

print("umbral medio   % de sociedades con movilizacion masiva   movilizacion mediana")
for media in [0.34, 0.30, 0.28, 0.26, 0.24, 0.20]:
    masivas, mediana = experimento(media)
    print(f"    {media:4.2f}                  {masivas:6.1f} %                        {mediana:6.1f} %")
```

Recorre la tabla de arriba abajo. Con umbrales medios altos, casi ninguna sociedad llega a una movilización masiva y la protesta mediana es pequeña. Al bajar el umbral medio unas pocas centésimas se atraviesa una zona en la que sociedades extraídas de la misma distribución tienen destinos opuestos: en unas la cadena se corta por un hueco en la distribución de umbrales y en otras se completa. Más abajo, casi todas estallan.

El modelo ilustra tres ideas del campo. Condiciones estructurales similares pueden producir resultados distintos por diferencias minúsculas de composición. Cambios graduales en una variable de fondo pueden producir cambios discontinuos en el resultado. Y un observador que midiera la opinión media antes del estallido podría no distinguir a la sociedad que estalló de la que no. Como extensión, añade redes: haz que cada persona observe solo a veinte vecinas en lugar de a toda la población y comprueba si la zona de incertidumbre se ensancha.

## ⚖️ Qué sostiene la evidencia y qué no

El núcleo más compartido entre las generaciones tercera y cuarta es razonablemente sólido, aunque no definitivo: la debilidad o crisis del Estado, la división de las élites y la defección o neutralidad de sectores de las fuerzas coercitivas están asociadas con que una situación revolucionaria termine en resultado revolucionario. De modo parecido, los procesos de cascada, con preferencias ocultas y umbrales que dependen unos de otros, ayudan a explicar la brusquedad y lo impredecible de muchos estallidos. El mecanismo es teóricamente sólido y difícil de medir de manera directa.

Aquí hay más discusión. Se debate si la ventaja de la resistencia no violenta es un efecto causal, porque los movimientos pueden elegir sus tácticas según sus probabilidades de éxito, y porque su desempeño parece haber variado en años recientes. También se discuten el papel de la demografía, la existencia de una secuencia típica de las revoluciones y si se pueden comparar las revoluciones sociales agrarias con las urbanas contemporáneas.

La curva en J, en cambio, tiene poco respaldo como ley general. Describe algunos episodios, falla en muchos otros y es fácil de ajustar a posteriori, eligiendo a conveniencia el periodo de referencia.

Y hay cosas que nada de esto autoriza. No permite pronosticar la fecha de una revolución en un país concreto. No permite pensar que las condiciones estructurales exculpan o anulan las decisiones: la represión de una protesta es elegida por alguien. No dice que las revoluciones, como clase, mejoren o empeoren la vida de sus poblaciones: la dispersión de resultados es enorme e incluye emancipaciones y catástrofes. Y no justifica que estas teorías se usen como manual para vigilar o neutralizar movimientos sociales a partir de indicadores de riesgo.

## 🌎 Desde Chile y América Latina

América Latina contiene casi todo el repertorio. Haití ofrece una revolución de personas esclavizadas que destruyó un orden racial y productivo, caso mayor que la comparación canónica dejó fuera durante mucho tiempo. México en 1910, Bolivia en 1952, Cuba en 1959 y Nicaragua en 1979 permiten discutir combinaciones distintas de crisis estatal, organización armada, movilización campesina u obrera y contexto internacional. Y la región abunda en casos negativos valiosos: países con crisis fiscal, desigualdad alta y élites divididas donde no hubo ruptura revolucionaria.

Chile es particularmente útil como caso negativo y como caso de frontera conceptual. La crisis de 1891 fue una guerra civil con cambio en el equilibrio institucional y sin revolución social. La crisis de los años veinte y la República Socialista de doce días en 1932 contienen soberanía disputada y desembocaron en reincorporación institucional. El gobierno de la Unidad Popular intentó una transformación profunda por vías constitucionales, algo que incomoda a definiciones que exigen ruptura, y fue terminado por un golpe. La dictadura llamó a su propio programa, en ocasiones, revolución, lo que plantea qué hacer con las transformaciones radicales impuestas desde arriba. Y octubre de 2019 tuvo movilización masiva y súbita, con rasgos de cascada, violencia y violaciones de derechos humanos por agentes estatales, y fue canalizado hacia procesos constituyentes cuyas dos propuestas fueron rechazadas en plebiscitos.

Cada uno de esos episodios se clasifica de manera distinta según se use la definición de situación revolucionaria, de resultado revolucionario o de revolución social. Ese es un buen ejercicio de cierre: la mayor parte de los desacuerdos públicos sobre si algo «fue una revolución» son desacuerdos sobre cuál de las tres preguntas se está respondiendo.

## 🛠️ Taller y ejercicios

**Taller: arbitrar una teoría.** Parte de esta afirmación: «las revoluciones de independencia hispanoamericanas fueron causadas por la crisis fiscal de la monarquía borbónica». Escribe un dictamen de unas tres páginas que la desagregue según los tres conceptos de resultado; defina un universo de unidades territoriales en 1808 que incluya casos negativos, con criterios fijados antes de clasificar; proponga indicadores de crisis fiscal local con fuentes existentes; complete, con bibliografía, al menos seis celdas de la tabla de cuatro casillas, y recomiende aceptar, revisar o rechazar la afirmación, con una reformulación. Antes de darlo por terminado, relee tus clasificaciones buscando alguna que haya dependido de saber cómo acabó. Si lo haces con otras personas, intercambien dictámenes y busquen esa clasificación en el ajeno.

**Ejercicio 1 (básico).** Asigna cada argumento a su generación: (a) las revoluciones pasan por una fase moderada y otra radical; (b) estallan cuando una depresión sigue a años de prosperidad; (c) ocurren cuando la presión militar quiebra un Estado que no puede gravar a su clase dominante; (d) sorprenden porque la oposición estaba oculta.

<details>
<summary>Solución</summary>

(a) Primera, en la línea de Brinton. (b) Segunda, la curva en J de Davies. (c) Tercera, Skocpol. (d) Cuarta, o al menos la ampliación asociada a ella, con el argumento de falsificación de preferencias de Kuran.

</details>

**Ejercicio 2 (básico-intermedio).** En un universo ficticio de 500 país-décadas hay 20 revoluciones. La condición X está presente en 16 de ellas y en 360 de los 480 casos sin revolución. Calcula la razón de riesgos.

<details>
<summary>Solución</summary>

Con X hay $16+360=376$ casos y riesgo $16/376\approx4{,}26\,\%$. Sin X hay $124$ casos, con 4 revoluciones y riesgo $4/124\approx3{,}23\,\%$. La razón de riesgos es aproximadamente 1,32. Aunque X esté presente en 80 % de las revoluciones, apenas distingue, porque está presente en 75 % de los casos negativos.

</details>

**Ejercicio 3 (intermedio).** En el modelo de umbrales, una población de 10 personas tiene umbrales 0; 0,1; 0,2; 0,3; 0,4; 0,5; 0,6; 0,7; 0,8; 0,9. Calcula la movilización final. Luego cambia el umbral 0,1 por 0,2 y recalcula.

<details>
<summary>Solución</summary>

En la primera población, la persona con umbral 0 sale; con 10 % movilizado sale la de 0,1; con 20 %, la de 0,2, y así sucesivamente hasta que salen las diez: movilización de 100 %. En la segunda, sale la persona con umbral 0, lo que produce 10 %, pero ya nadie tiene umbral menor o igual a 0,1: la cadena se detiene en 10 %. Un cambio en una sola persona separa una revuelta total de un incidente aislado, con umbrales medios casi idénticos.

</details>

**Ejercicio 4 (intermedio-avanzado).** Se observa que las campañas no violentas tienen éxito con mayor frecuencia que las armadas. Escribe el problema de selección táctica y propón una evidencia que ayude.

<details>
<summary>Solución</summary>

Si los movimientos recurren a la vía armada sobre todo cuando enfrentan regímenes más cerrados o más dispuestos a matar, o cuando la vía no violenta ya fracasó, la diferencia en tasas de éxito mezcla el efecto de la táctica con la dificultad del caso. Ayudan comparaciones dentro de un mismo país y régimen, el control por tácticas e intentos previos y, con más fuerza, episodios en que la militarización de una campaña fue precipitada por un evento ajeno a sus perspectivas de éxito. Ninguna solución es completa, por lo que la conclusión debe formularse como asociación robusta o no, con sus amenazas.

</details>

**Ejercicio 5 (avanzado).** Propón una predicción de la teoría estructural-demográfica que excluya un resultado observable en las independencias hispanoamericanas y discute qué dato la contrastaría.

<details>
<summary>Solución</summary>

Una predicción es que la intensidad y precocidad de la ruptura entre territorios debería crecer con la presión conjunta previa a 1808: competencia criolla por cargos en relación con su disponibilidad, caída de salarios o de acceso a tierra y tensión fiscal local. Excluiría, por ejemplo, que los territorios con ruptura más temprana fueran sistemáticamente los de menor presión conjunta. Se contrastaría con ramos de cajas reales, listas de aspirantes a cargos y series de precios y salarios regionales, codificados sin conocer la cronología de la ruptura. Un confusor central es la distancia militar a las fuerzas realistas, que puede ordenar la cronología por razones de oportunidad.

</details>

## ⚠️ Errores frecuentes

**Seleccionar por el desenlace.** Es el error fundacional. Si solo estudias las revoluciones que ocurrieron, todas se parecen en algo, pero no sabes cuántos países con esos mismos rasgos siguieron tranquilos. Sin casos negativos, no hay estimación de riesgo.

**Confundir situación con resultado.** Explicar por qué hubo soberanía múltiple y explicar por qué ganó el desafiante son tareas distintas.

**Reconstruir umbrales o agravios desde el estallido.** Lo que se infiere del resultado no puede usarse para explicarlo.

**Tratar la definición como hallazgo.** Si revolución exige cambio de clases, la afirmación de que las independencias no fueron revoluciones puede ser verdadera por definición, y no porque los datos lo muestren.

**Acumular variables hasta no poder perder.** Una teoría compatible con cualquier desenlace no ha explicado ninguno.

**Pronosticar por analogía.** Parecerse a la Francia de 1788 en tres rasgos no es evidencia de estar en vísperas de nada.

## ✅ Autoevaluación y rúbrica

Toma una hoja e intenta contar esta historia de cuatro generaciones como se la contarías a alguien que nunca la oyó. Que tu relato alcance a contestar esto:

1. ¿Qué problema de cada generación motivó a la siguiente?
2. ¿Por qué la frecuencia de una condición entre las revoluciones no informa sobre su efecto?
3. Explica el argumento de Skocpol usando la pregunta por cómo obtiene recursos quien gobierna.
4. ¿Cómo puede el modelo de umbrales producir resultados opuestos desde distribuciones casi idénticas?
5. ¿Qué pronostica y qué no pronostica el modelo de Goldstone y coautores de 2010?
6. ¿En qué sentido fueron y en qué sentido no fueron revoluciones las independencias hispanoamericanas?

El dictamen del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Desagregación conceptual | 20 % | Usa «revolución» sin precisar | Tres conceptos | Muestra cómo cambia la respuesta con cada uno |
| Universo y casos negativos | 30 % | Solo rupturas | Incluye negativos | Criterios fijados antes del desenlace |
| Indicadores y fuentes | 20 % | Genéricos | Identificados | Ejecutables con archivos concretos |
| Tabla e inferencia | 20 % | Ausente | Seis celdas | Calcula riesgos y discute incertidumbre |
| Recomendación | 10 % | Opinión | Fundada | Con reformulación contrastable |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Cada generación de teorías nació de una pregunta que la anterior no contestaba.
> - Que haya dos bandos reclamando gobernar (situación revolucionaria) es distinto de que el desafiante gane (resultado).
> - Sin casos negativos no se puede estimar el riesgo.
> - Deducir los agravios a partir del estallido y después explicarlo con ellos es circular.
> - Parecerse en unos pocos rasgos a una revolución famosa no es un pronóstico.
>
> **Si te quedas con una sola idea:** para saber qué produce una revolución, hay que mirar también dónde no la hubo.
>
> 💡 **Tip:** Haz una línea de tiempo con las cuatro generaciones y, bajo cada una, la pregunta que dejó abierta.
>
> 💡 **Tip:** No intentes memorizar los casos históricos; úsalos para entender el argumento.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Beissinger, M. R. (2022). *The Revolutionary City: Urbanization and the Global Transformation of Rebellion*. Princeton University Press. — Análisis de largo plazo con una base amplia de episodios. Leer la introducción.
- Brinton, C. (1938). *The Anatomy of Revolution*. W. W. Norton. — Clásico de la primera generación. Leer preguntando cómo se eligieron los cuatro casos.
- Chenoweth, E., Stephan, M. J. (2011). *Why Civil Resistance Works: The Strategic Logic of Nonviolent Conflict*. Columbia University Press. — Comparación de campañas violentas y no violentas. Leer el capítulo de diseño.
- Davies, J. C. (1962). *Toward a Theory of Revolution*. American Sociological Review. — Formulación de la curva en J. Leer preguntando qué periodo de referencia permite.
- Edwards, L. P. (1927). *The Natural History of Revolution*. University of Chicago Press. — Secuencia de fases de la primera generación. Lectura histórica opcional.
- Geddes, B. (1990). *How the Cases You Choose Affect the Answers You Get: Selection Bias in Comparative Politics*. Political Analysis. — Texto central sobre selección por la variable dependiente. Leer la reexaminación de revoluciones.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Modelo estructural-demográfico. Leer el primer capítulo.
- Goldstone, J. A. (2001). *Toward a Fourth Generation of Revolutionary Theory*. Annual Review of Political Science. — Síntesis y agenda. Es la mejor lectura única para esta clase.
- Goldstone, J. A., Bates, R. H., Epstein, D. L., et al. (2010). *A Global Model for Forecasting Political Instability*. American Journal of Political Science. — Evaluación predictiva. Leer la definición del resultado antes que las cifras de acierto.
- Granovetter, M. (1978). *Threshold Models of Collective Behavior*. American Journal of Sociology. — Modelo usado en la práctica. Leer el ejemplo de la multitud.
- Guerra, F.-X. (1992). *Modernidad e independencias: ensayos sobre las revoluciones hispánicas*. MAPFRE. — Interpretación de las independencias como revolución política y cultural. Leer el capítulo inicial.
- Johnson, C. (1966). *Revolutionary Change*. Little, Brown. — Versión sistémica de la segunda generación. Lectura complementaria.
- Kuran, T. (1991). *Now Out of Never: The Element of Surprise in the East European Revolution of 1989*. World Politics. — Preferencias ocultas y cascadas. Leer completo.
- Lawson, G. (2019). *Anatomies of Revolution*. Cambridge University Press. — Enfoque relacional e internacional. Leer la primera parte.
- Skocpol, T. (1979). *States and Social Revolutions: A Comparative Analysis of France, Russia, and China*. Cambridge University Press. — Obra central de la tercera generación. Leer la introducción y el capítulo sobre crisis de los antiguos regímenes.
- Tilly, C. (1978). *From Mobilization to Revolution*. Addison-Wesley. — Movilización y soberanía múltiple. Leer el capítulo sobre revolución.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C104 · Guerras civiles: codicia, agravio y oportunidad](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md) | [Bloque B14](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C106 · Golpes de Estado y quiebre democrático →](../B14-guerra-revolucion-y-colapso/C106-golpes-de-estado-y-quiebre-democratico.md) |

🧪 **Práctica del bloque B14:** [Laboratorio](../../labs/B14.md) · [Notebook](../../notebooks/B14.md) · [Evaluación](../../evaluacion/B14.md)
