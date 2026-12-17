| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04 · Estadística y causalidad](../B04-estadistica-y-causalidad/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B06 · Economía histórica y fragilidad fiscal →](../B06-economia-historica-y-fragilidad-fiscal/README.md) |

# B05 · Demografía y condiciones materiales

> *Cuántos eran, qué edad tenían, de qué vivían*

**6 clases** · [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.ipynb)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la gente detrás de las grandes explicaciones históricas: cuántos eran, qué edades tenían, dónde vivían, de qué morían, en qué trabajaban y por qué se movían. El caso que lo acompaña es la transición demográfica chilena desde el siglo XIX.
>
> **Piénsalo así.** Es como llegar a administrar un colegio. Antes de opinar por qué van mal las cosas, necesitas saber cuántos alumnos hay, de qué edades, cuántos entraron y cuántos se fueron. Muchas teorías ingeniosas se caen cuando alguien pasa la lista.
>
> **Al terminar vas a poder** leer con criterio una frase demográfica en una explicación histórica y revisar si las cifras la sostienen.
<!-- /intro -->

## 🗺️ Mapa del bloque

![Mapa del bloque B05](../../assets/diagramas/bloques/B05.svg)

## 📋 Las 6 clases

| ID | Clase | Evidencia |
|---|---|---|
| C025 | [Demografía histórica](C025-demografia-historica.md) | `MODERADA` |
| C026 | [Estructura por edades](C026-estructura-por-edades.md) | `DEBATIDA` |
| C027 | [Urbanización y movilidad](C027-urbanizacion-y-movilidad.md) | `MODERADA` |
| C028 | [Salud, epidemias y shocks](C028-salud-epidemias-y-shocks.md) | `MODERADA` |
| C029 | [Trabajo, capital humano y empleo](C029-trabajo-capital-humano-y-empleo.md) | `MODERADA` |
| C030 | [Migración, recursos y adaptación](C030-migracion-recursos-y-adaptacion.md) | `DEBATIDA` |

Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio B05](../../labs/B05.md).

## 📚 Al terminar podrás

1. Cerrar una ecuación compensadora de población
2. Leer una pirámide de edades y evaluar la hipótesis del abultamiento juvenil
3. Medir urbanización distinguiendo crecimiento natural y migración
4. Estimar mortalidad en exceso durante un shock
5. Interpretar tasas de empleo atendiendo a sus denominadores

## 🎯 De qué trata este bloque

Abre cualquier explicación larga de una crisis política y es probable que, a los pocos párrafos, encuentres una frase demográfica. «La tierra ya no alcanzaba». «Una generación de jóvenes sin destino». «La ciudad creció más rápido de lo que podía absorber». «La peste dejó a los campos sin brazos». «La migración desbordó los servicios». Son frases que se leen con facilidad y que rara vez se discuten, porque parecen describir algo físico, anterior a la interpretación: la gente estaba ahí o no estaba, tenía veinte años o tenía sesenta, vivía en el puerto o en la hacienda.

Este bloque parte de la sospecha contraria. Cada una de esas frases contiene un numerador, un denominador, un territorio, un intervalo de tiempo y una definición, y casi siempre uno de esos cinco elementos está haciendo en silencio el trabajo del argumento. «Creció la población urbana» puede significar que llegaron personas, que nacieron más de las que murieron o que alguien cambió la línea que separa lo urbano de lo rural. «Subió la mortalidad» puede significar que la vida se volvió más peligrosa o que la población envejeció. «Bajó el desempleo» puede significar que hay más trabajo o que mucha gente dejó de buscarlo. En los tres casos el número es correcto y la conclusión puede ser falsa.

Aprender demografía histórica es, por eso, aprender una disciplina de la comparación. La regla que atraviesa las seis clases se enuncia en una línea: antes de comparar dos cifras, comprueba numerador, denominador, espacio, período y definición del universo. Parece una obviedad de manual. Verás que aplicarla en serio deshace una parte sorprendente de los argumentos que circulan sobre presión demográfica, incluidos algunos de la propia cliodinámica.

El recorrido está ordenado por capas. Se empieza por la contabilidad: una población cambia porque entra gente y sale gente, y hay solo cuatro puertas, nacimientos, defunciones, inmigración y emigración (C025). Se sigue por la composición, porque dos poblaciones del mismo tamaño con edades distintas son sociedades distintas, con otras demandas sobre la escuela, el empleo y el cuidado (C026). Después viene el espacio: dónde vive esa población y por qué cambia su distribución entre campo y ciudad (C027). La cuarta capa es el riesgo, la enfermedad y los choques que interrumpen todas las series anteriores (C028). La quinta es la relación con la producción: quién trabaja, quién busca trabajo y quién queda fuera de ambas categorías (C029). La última reúne todo en la pregunta por la adaptación, con la migración como caso central (C030).

Ese orden tiene una lógica de dependencia. No puedes interpretar una tasa de mortalidad sin saber de estructura por edades, ni una tasa de urbanización sin saber descomponer el crecimiento, ni una tasa de desempleo sin preguntarte por la población de referencia. Cada clase te entrega un instrumento que la siguiente da por sabido.

Para la cliodinámica, el bloque cumple una función precisa. La teoría estructural-demográfica, que estudiarás en B08, sitúa en el crecimiento de la población uno de sus motores iniciales y usa la proporción de jóvenes y la urbanización como componentes del potencial de movilización popular. Los modelos de ciclos seculares dependen de reconstrucciones de población de siglos anteriores a los censos modernos. Si no sabes cómo se fabrican esas series, cuánto error toleran y qué no pueden decir, cuando llegues a esos modelos solo tendrás dos opciones: creerlos o rechazarlos en bloque. Este bloque existe para darte la tercera, que es revisarlos.

Hay además una cuestión de trato. Las unidades de la demografía son personas: una defunción infantil en un libro parroquial fue un hijo de alguien, y una columna de «inmigrantes» agrupa a gente que tuvo razones, miedos y proyectos. El lenguaje del campo tiende a convertir a la población en recurso cuando falta y en amenaza cuando sobra. Esa deriva tiene una historia política fea, de políticas coercitivas de natalidad y de estigmatización de migrantes, y tiene también un costo científico, porque borra la agencia que explica buena parte de lo que las series muestran. A lo largo del bloque se te pedirá precisión con los números y sobriedad con los sustantivos.

Al terminar deberías poder tomar una afirmación del tipo «la presión demográfica produjo X» y devolverla convertida en tres o cuatro preguntas contestables, cada una con su fuente probable y su margen de error. Eso es menos vistoso que una gran tesis y es bastante más útil.

## 🧭 De dónde viene el problema

![Ocho obras en orden cronológico, de Malthus en 1798 a Urdal en 2006, agrupadas en cuatro hilos: población y alimentos, transiciones, fuentes y método, población y conflicto.](../../assets/diagramas/bloques/B05-origen.svg)

La forma clásica del problema la fijó Thomas Robert Malthus a fines del siglo XVIII. Su ensayo sostiene que la población tiende a crecer más rápido que la capacidad de producir alimentos y que el ajuste ocurre por un aumento de la mortalidad o por frenos a la natalidad (Malthus, 1798). La fuerza del argumento está en su estructura: convierte la pobreza y la crisis en consecuencias de una relación entre dos tasas. Su peligro está en el mismo lugar, porque invita a leer cualquier miseria como exceso de gente y a dejar fuera de la pregunta quién posee la tierra, quién cobra impuestos y quién decide.

Contra el pesimismo de esa relación se levantó, mucho después, una respuesta influyente. Ester Boserup argumentó que en la agricultura la causalidad puede correr en sentido inverso: la presión de población induce a intensificar el cultivo, a acortar barbechos y a adoptar técnicas que elevan lo que la tierra rinde, a menudo al precio de más trabajo por persona (Boserup, 1965). Entre Malthus y Boserup queda planteada una tensión que reaparecerá en la última clase del bloque: cuándo una presión es un techo y cuándo es un estímulo para adaptarse.

El siglo XX aportó el esquema que organiza nuestro caso. A partir de la experiencia europea, autores como Frank Notestein dieron forma a la teoría de la transición demográfica: sociedades con natalidad y mortalidad altas pasan a un régimen con ambas bajas, y como la mortalidad suele caer antes, en el intervalo la población crece con fuerza (Notestein, 1945). La teoría nació ligada a una expectativa de modernización y a preocupaciones de política internacional de posguerra, y ha sido corregida muchas veces: los calendarios varían enormemente, la fecundidad bajó en algunos lugares antes de la industrialización y no hay un punto final estable de reemplazo. Como descripción de una secuencia amplia sigue siendo indispensable, y la síntesis de Ronald Lee es la mejor puerta de entrada a lo que hoy puede afirmarse sobre ella (Lee, 2003).

En paralelo, Abdel Omran propuso mirar la misma transformación desde las causas de muerte. Su transición epidemiológica describe el desplazamiento desde un perfil dominado por infecciones y crisis epidémicas hacia otro dominado por enfermedades crónicas y degenerativas (Omran, 1971). Ese marco permite entender por qué la caída de la mortalidad beneficia primero, y en mayor medida, a niños pequeños, con consecuencias directas sobre la estructura por edades décadas después.

La otra mitad de la historia intelectual es la de las fuentes y los métodos. Durante mucho tiempo se supuso que la población anterior a los censos era casi incognoscible. La demografía histórica francesa mostró que los registros parroquiales de bautismos, matrimonios y entierros permitían reconstruir familias, y en Inglaterra el trabajo de E. A. Wrigley y R. S. Schofield convirtió los registros de cientos de parroquias en una historia nacional de la población desde 1541, con técnicas de retroproyección y una discusión pormenorizada de sus supuestos (Wrigley y Schofield, 1981). Esa obra cambió el estándar: desde entonces, una afirmación demográfica sobre el pasado debe poder decir de qué registro sale y qué se corrigió.

El último hilo lleva directamente a la cliodinámica. Si la población tiene estructura, y la estructura tiene efectos políticos, entonces la demografía puede entrar en modelos de conflicto. Jack Goldstone lo hizo para las crisis de la época moderna, insistiendo en que el crecimiento actúa a través de precios, finanzas estatales, carreras de élite y condiciones populares (Goldstone, 1991). Henrik Urdal lo puso a prueba para el mundo contemporáneo con la hipótesis del abultamiento juvenil (Urdal, 2006). Ambos trabajos heredan la promesa de Malthus, explicar política con población, y ambos tienen que responder a su riesgo, explicar demasiado con ella. El bloque se sitúa exactamente en esa discusión.

## 🏛️ El caso del bloque

![La transición demográfica chilena desde 1854, con cuatro cosas que el promedio nacional esconde: el territorio cambió, las ciudades crecieron por migrantes, la brecha persiste y la cohorte joven coincidió con la movilización.](../../assets/diagramas/bloques/B05-caso.svg)

El caso es la transición demográfica chilena desde el siglo XIX. Se ha elegido porque permite ver la secuencia completa en un solo país, con una serie de censos larga para los estándares latinoamericanos, un registro civil establecido por ley en 1884 y compilaciones estadísticas modernas que puedes consultar, entre ellas la de Mamalakis para demografía y fuerza de trabajo (Mamalakis, 1980) y la de Díaz, Lüders y Wagner para dos siglos de series republicanas (Díaz, Lüders y Wagner, 2016).

A grandes rasgos, la historia es esta. El censo de 1854 contó alrededor de un millón cuatrocientos mil habitantes. Hacia 1907 la cifra censada superaba los tres millones. Durante buena parte de ese período Chile combinó una natalidad alta con una mortalidad también muy alta, con epidemias de viruela, tifus y cólera, y con una mortalidad infantil que a comienzos del siglo XX rondaba los trescientos fallecidos por cada mil nacidos vivos en muchos años. La mortalidad descendió de manera sostenida sobre todo a partir de las décadas centrales del siglo XX, con saneamiento, vacunación, antibióticos, programas materno-infantiles y mejoras en nutrición y educación. La fecundidad se mantuvo elevada hasta comienzos de los años sesenta, por encima de cinco hijos por mujer, y luego cayó con rapidez. En años recientes se ha situado entre las más bajas de América, bastante por debajo del nivel de reemplazo.

Dicho así, parece una confirmación ordenada del esquema de Notestein. El valor del caso está en lo que ocurre cuando lo miras de cerca. Primero, la serie de población depende de censos con coberturas distintas, de estimaciones de omisión y de un territorio que cambió: la incorporación de Tarapacá y Antofagasta tras la Guerra del Pacífico, la ocupación de la Araucanía y la expansión hacia el extremo sur modifican quién es contado como población chilena. Parte de ese «crecimiento» es anexión, y parte es la entrada en la estadística de personas que ya vivían ahí, entre ellas población mapuche sometida por la fuerza.

Segundo, la urbanización tiene su propia cronología. Hacia el censo de 1940 la población clasificada como urbana superaba la mitad del total. Pero durante décadas las ciudades chilenas tuvieron una mortalidad severa, de modo que su crecimiento descansó en gran medida en la llegada de migrantes del campo, además de en reclasificaciones de localidades. La descomposición entre esos componentes cambia según el período, y con ella cambia la historia social que se puede contar.

Tercero, la transición no fue igual para todos. Los promedios nacionales esconden diferencias grandes entre provincias, entre campo y ciudad, entre barrios de Santiago y entre grupos sociales. Una tasa nacional de mortalidad infantil que baja es compatible con una brecha territorial que se mantiene o se amplía.

Cuarto, la secuencia tiene una cola política. Una fecundidad alta seguida de una mortalidad infantil en descenso produce cohortes juveniles grandes hacia los años sesenta y comienzos de los setenta, un período de intensa movilización en Chile. La coincidencia es tentadora. El bloque te pedirá resistirla: formular qué más tendría que ser cierto para atribuirle un papel a la edad, qué rivales explican esa movilización y qué dicen otros momentos de alta conflictividad con estructuras de edad diferentes.

## 📖 Capítulo por capítulo

### C025 · Demografía histórica

![Demografía histórica, en un dibujo](../../assets/diagramas/clases/C025.svg)

*[Abrir la clase C025 completa →](C025-demografia-historica.md)*

La pregunta de la primera clase es la más elemental: ¿por qué cambió el número de personas que viven en un lugar entre dos fechas? La respuesta es una identidad contable, la ecuación compensadora: la población al final del intervalo es igual a la población inicial más nacimientos, menos defunciones, más inmigración, menos emigración. No es una teoría ni puede ser falsa. Su utilidad está en que obliga a que cualquier explicación del cambio pase por una de esas cuatro puertas.

El primer ejercicio de la clase es deliberadamente simple. Una población de 100.000 personas registra 2.000 nacimientos, 1.000 defunciones, 600 llegadas y 400 salidas: termina en 101.200. Si las salidas hubieran sido 1.200, terminaría en 100.400. Con los mismos nacimientos y las mismas muertes, el crecimiento se reduce de 1,2 % a 0,4 %, es decir, a un tercio. Fíjate en la lección escondida: el componente que suele estar peor registrado en el pasado, la migración, puede decidir la historia que se cuenta.

De ahí se sigue el uso historiográfico más valioso de la identidad, que es como prueba de consistencia. Si tienes dos censos y registros de bautismos y entierros para los años intermedios, puedes preguntar si todo cierra. Cuando no cierra, el residuo mezcla migración neta con errores: subregistro de párvulos fallecidos antes del bautizo, omisión censal de población móvil, cambios de límites. Llamar «migración» a ese residuo sin discutir los errores es uno de los vicios más comunes del oficio. Piensa en un departamento minero chileno del siglo XIX, con peones que entran y salen según la faena: el día en que pasa el censista puede alterar el total tanto como una década de nacimientos.

Lo que cuesta entender aquí es la diferencia entre existencias y flujos. La población es una existencia, se mide en una fecha; nacimientos y muertes son flujos, se miden a lo largo de un intervalo. Sumar flujos de períodos que no coinciden con las fechas de las existencias, o dividir defunciones de un año por la población de un censo tomado nueve años antes, produce tasas sin sentido que pueden parecer hallazgos. Cuesta también aceptar que una identidad no explica: saber que el crecimiento vino de una caída de defunciones deja intacta la pregunta por qué cayeron.

Esta clase abre el bloque y se apoya en lo que aprendiste en B02 sobre crítica de fuentes. Deja planteada la pregunta de la siguiente: dos poblaciones de 100.000 personas pueden tener tasas de nacimiento y muerte muy distintas por el solo hecho de tener edades distintas. Para verlo hay que abrir el total.

### C026 · Estructura por edades

![Estructura por edades, en un dibujo](../../assets/diagramas/clases/C026.svg)

*[Abrir la clase C026 completa →](C026-estructura-por-edades.md)*

¿Quiénes componen esa población, en términos de edad, y qué consecuencias tiene? El instrumento básico es la pirámide de población, y el concepto que la vuelve histórica es el de cohorte: el conjunto de personas nacidas en un mismo intervalo, que atraviesa junto la infancia, la entrada al trabajo y la vejez. Una cohorte grande es una ola que se desplaza por la sociedad. Primero presiona sobre las escuelas, veinte años después sobre el empleo y la vivienda, sesenta años después sobre pensiones y cuidados.

El indicador que la clase te enseña a calcular es la razón de dependencia convencional: personas de 0 a 14 años más personas de 65 o más, divididas por la población de 15 a 64. Con 20.000 menores, 10.000 mayores y 50.000 personas en edad activa, la razón es 60 por cada 100. Si la población en edad activa fuera 60.000, sería 50 por cada 100. El cálculo toma un minuto. Lo difícil es no hacerle decir lo que no dice: no mide quién depende económicamente de quién, porque hay niños que trabajan, ancianos que sostienen hogares y adultos en edad activa sin ingreso alguno. En el Chile del siglo XIX, suponer que la vida laboral empezaba a los quince años sería un anacronismo evidente.

La clase es también el lugar para mirar de frente la hipótesis del abultamiento juvenil. La idea es que una proporción alta de jóvenes entre los adultos aumenta el riesgo de violencia política, porque abarata el reclutamiento y satura los canales de integración. Urdal encontró una asociación de ese tipo en comparaciones entre países contemporáneos (Urdal, 2006). Esa evidencia es seria y tiene límites que debes saber enunciar: es una asociación agregada, depende de cómo se define el denominador, convive con muchos países jóvenes y pacíficos y no autoriza ninguna afirmación sobre la peligrosidad de una persona joven.

Lo que cuesta aquí es pensar simultáneamente en edad, período y cohorte. Si quienes tenían veinte años en 1970 se movilizaron mucho, puede ser porque los jóvenes se movilizan, porque en 1970 se movilizaba todo el mundo o porque esa generación en particular vivió algo que la marcó. Las tres variables están ligadas por una identidad aritmética, cohorte es período menos edad, y por eso separarlas exige supuestos que hay que declarar.

La clase prolonga la anterior, porque la pirámide es la huella acumulada de nacimientos, muertes y migraciones pasadas. Y prepara la siguiente: como los migrantes suelen ser adultos jóvenes, moverse entre campo y ciudad rejuvenece un lugar y envejece otro. Edad y territorio se explican juntos.

### C027 · Urbanización y movilidad

![Urbanización y movilidad, en un dibujo](../../assets/diagramas/clases/C027.svg)

*[Abrir la clase C027 completa →](C027-urbanizacion-y-movilidad.md)*

¿Qué significa que una sociedad se urbanice, y cómo se sabe por qué lo hizo? La medida básica es la fracción urbana, población urbana dividida por población total. Su aparente sencillez descansa sobre la palabra «urbana», que cada oficina estadística define a su manera: por umbral de habitantes, por funciones administrativas, por continuidad de lo construido, por proporción de empleo no agrícola o por decreto.

La idea central es que un aumento de esa fracción tiene al menos tres fuentes distintas. La primera es la migración desde áreas rurales. La segunda es un crecimiento natural mayor en las ciudades que en el campo. La tercera es la reclasificación: un pueblo cruza el umbral, o un municipio absorbe comunas rurales dentro de su perímetro. El primer ejercicio de la clase apunta a eso: la fracción urbana de un territorio ficticio sube de 60 % a 70 %, y la caída de su población rural podría deberse a pueblos reclasificados. Antes de escribir «éxodo rural», tienes que descartar que nadie se haya movido.

Cada fuente implica una historia social distinta. Si domina la migración, preguntarás por la hacienda, los salarios, el ferrocarril y la vivienda de llegada. Si domina el crecimiento natural, por la salud urbana y la fecundidad. Si domina la reclasificación, por decisiones del Estado. Jan de Vries, en su estudio de las ciudades europeas entre 1500 y 1800, mostró cuánto se gana al trabajar con un criterio de tamaño uniforme y al mirar el sistema de ciudades completo en lugar de una capital aislada (De Vries, 1984). La noción de red es la segunda mitad de la clase: un puerto, una capital y un centro minero crecen por razones conectadas, y lo que uno gana puede ser lo que otro pierde.

El caso chileno ofrece un ejemplo nítido. Santiago, Valparaíso y los centros del norte salitrero crecieron en la segunda mitad del siglo XIX y comienzos del XX con lógicas diferentes, y la llegada de peones y familias a los márgenes de la capital produjo formas de habitación precaria, ranchos y conventillos, que se convirtieron en el núcleo de la llamada cuestión social. La obra de Gabriel Salazar permite ver a esa población como sujeto con estrategias propias, además de como flujo (Salazar, 1985).

Lo que cuesta entender es la comparabilidad. Es muy fácil construir una tabla con la fracción urbana de ocho países en 1930 y muy difícil que las ocho cifras midan lo mismo. Acostúmbrate a poner una columna con la definición usada por cada fuente. Si la columna queda vacía, la comparación todavía no existe.

Esta clase toma de la anterior la selectividad por edad de la migración y entrega a la siguiente un problema: durante mucho tiempo juntar gente fue juntar contagio. La historia de la ciudad y la de la mortalidad son en buena parte la misma.

### C028 · Salud, epidemias y shocks

![Salud, epidemias y shocks, en un dibujo](../../assets/diagramas/clases/C028.svg)

*[Abrir la clase C028 completa →](C028-salud-epidemias-y-shocks.md)*

¿Cómo se mide lo que una epidemia, una hambruna o un desastre le hace a una población, y de qué depende la magnitud del daño? La clase separa tres conceptos que el lenguaje corriente mezcla. La exposición es cuánta gente entra en contacto con la amenaza. La vulnerabilidad es cuán probable es que ese contacto produzca daño, y depende de condiciones previas: nutrición, vivienda, agua, ingreso, acceso a atención. La recuperación es la velocidad y la forma en que la población vuelve, o no, a su trayectoria, y depende de infraestructura e instituciones.

El punto técnico central es la estandarización por edad. La tasa bruta de mortalidad divide todas las defunciones por toda la población, de modo que mezcla dos cosas: el riesgo de morir a cada edad y cuánta gente hay en cada edad. Una población envejecida puede tener una tasa bruta mayor que una población joven aunque en cada grupo de edad su riesgo sea menor. Para compararlas se aplican las tasas específicas de ambas a una misma estructura de referencia. Evelyn Kitagawa formalizó la operación general de descomponer la diferencia entre dos tasas en un componente de composición y otro de tasas propiamente dichas, y vale la pena aprenderla porque sirve mucho más allá de la mortalidad (Kitagawa, 1955).

Sobre esa base se construye la mortalidad en exceso: la diferencia entre las muertes observadas durante un choque y las que se habrían esperado sin él. Toda la dificultad está en la segunda cantidad, que es un contrafactual. Puedes estimarla con el promedio de años anteriores, con una tendencia o con un modelo estacional, y obtendrás cifras distintas. Piensa en la influenza de 1918 y 1919 en Chile, que llegó a un país con tifus, con registro imperfecto de causas y con una mortalidad de base ya muy alta. Atribuir muertes por la causa anotada subestima o confunde; comparar contra una línea de base es más defendible y exige declarar cuál.

La clase se inscribe en el marco más amplio de la transición epidemiológica de Omran, que da sentido de largo plazo a estos episodios: los choques epidémicos pierden peso relativo a medida que la mortalidad se concentra en edades avanzadas y en causas crónicas (Omran, 1971).

Lo que cuesta es renunciar a la causa única. Después de una crisis de mortalidad siempre hay un candidato evidente, un patógeno o una sequía, y suele ser verdadero a medias. También cuesta recordar el límite de competencia: aquí se hace inferencia poblacional e histórica, y nada de lo que aprendes autoriza conclusiones clínicas.

Viniendo de la urbanización, esta clase explica por qué crecer como ciudad pudo ser mortal. Yendo hacia la siguiente, deja una pregunta: cuando mueren o enferman adultos, lo que se altera es la capacidad de trabajar. Hay que aprender a medirla.

### C029 · Trabajo, capital humano y empleo

![Trabajo, capital humano y empleo, en un dibujo](../../assets/diagramas/clases/C029.svg)

*[Abrir la clase C029 completa →](C029-trabajo-capital-humano-y-empleo.md)*

¿Qué parte de la población participa en la producción, en qué condiciones y con qué capacidades? Toda la clase descansa sobre la disciplina del denominador. La tasa de participación divide la fuerza de trabajo, que suma a quienes trabajan y a quienes buscan trabajo, por la población en edad de trabajar. La tasa de desocupación divide a quienes buscan por la fuerza de trabajo. Son preguntas distintas y pueden moverse en direcciones opuestas.

El ejemplo te lo muestra con números pequeños. Trabajan 80 personas, 20 buscan empleo y 100 no participan. La desocupación es 20 de 100, un 20 %; la participación es 100 de 200, un 50 %. Supón ahora que diez de quienes buscaban se desalientan y dejan de buscar, sin que se haya creado un solo puesto. La desocupación cae a 10 de 90, un 11,11 %, y la participación baja a 45 %. Un titular celebraría una mejora de casi nueve puntos. Si retienes solo una cosa de la clase, que sea esta: ninguna tasa de desempleo se interpreta sin su tasa de participación al lado.

Para la historia el problema es más hondo, porque las categorías mismas son posteriores a gran parte del pasado que interesa. «Desocupado» presupone un mercado de trabajo asalariado donde se busca empleo de manera reconocible; aplicado a un inquilino de hacienda, a una lavandera a domicilio o a un peón itinerante, encaja mal. Y los censos decidieron quién tenía ocupación con criterios que borraron sistemáticamente trabajo femenino, infantil y familiar. Elizabeth Hutchison mostró, para el Chile urbano de 1900 a 1930, cómo el trabajo de las mujeres fue a la vez central, políticamente disputado y mal captado por la estadística de la época (Hutchison, 2001). Una caída en la participación femenina censada puede ser un cambio en la economía o un cambio en el cuestionario. Las series largas de Mamalakis son un buen lugar para practicar esa lectura, con sus notas abiertas (Mamalakis, 1980).

La segunda mitad del título, capital humano, pide la misma cautela. Alfabetización, años de escolaridad o títulos son indicadores de capacidades adquiridas, útiles y parciales. No miden habilidades aprendidas en el oficio y no se traducen automáticamente en productividad ni en empleo. Informalidad, subempleo y salarios requieren mediciones propias; ninguna se deduce de la tasa de desocupación.

Lo que cuesta entender es que una cifra pueda estar bien calculada y ser una mala descripción. El error suele estar antes de la división, en quién fue admitido al numerador.

Esta clase se conecta con la de salud por la capacidad de trabajar y con la de estructura por edades por el tamaño de la población activa. Abre la última: cuando en un lugar faltan empleo, tierra o seguridad, una de las respuestas disponibles es irse.

### C030 · Migración, recursos y adaptación

![Migración, recursos y adaptación, en un dibujo](../../assets/diagramas/clases/C030.svg)

*[Abrir la clase C030 completa →](C030-migracion-recursos-y-adaptacion.md)*

¿Cómo responden las personas y los territorios a un desajuste entre población y recursos, y qué determina que la respuesta termine bien o mal? La clase organiza la pregunta con tres conceptos: presión, resiliencia y restricción. Presión es el desajuste. Resiliencia es la capacidad de absorberlo sin ruptura. Restricción es el conjunto de cosas que limitan las respuestas posibles: falta de tierra, de capital, de derechos, de información o de permiso.

La idea central es que la migración es una respuesta entre varias, decidida por personas que combinan oportunidades, preferencias y restricciones, y que sus efectos dependen de lo que ocurre alrededor. Frente a la misma presión se puede intensificar el trabajo de la tierra, como en el argumento de Boserup (Boserup, 1965); postergar el matrimonio o tener menos hijos; diversificar ocupaciones; reclamar colectivamente, o marcharse. Albert Hirschman dejó una distinción que ordena muy bien el último par: salida frente a voz (Hirschman, 1970). Irse puede desactivar un conflicto local porque se llevan la queja quienes la habrían formulado, y puede también agravarlo si la salida está bloqueada o si vacía de recursos a quienes quedan.

Piensa en dos territorios que reciben flujos parecidos. Uno expande vivienda y servicios; el otro no. Sus trayectorias de salud, empleo y conflictividad pueden divergir por completo. Si correlacionaras inmigración con conflicto a través de muchos territorios de ambos tipos, podrías obtener cualquier signo, porque la variable que decide es la capacidad de adaptación. El ejercicio te pide proponer indicadores de esa capacidad, con denominadores y definiciones: oferta de vivienda, cobertura de agua y alcantarillado, plazas escolares, empleo disponible. Y te pide mirar sus efectos distributivos, porque un territorio puede adaptarse en promedio a costa de un grupo.

El enganche chileno es directo. El norte salitrero atrajo a trabajadores del centro del país, además de peruanos, bolivianos y otros extranjeros, y cuando la industria se desplomó, decenas de miles de personas fueron trasladadas o se desplazaron hacia el sur. El mismo mecanismo que había aliviado presiones rurales se convirtió en una presión urbana. Volverás a ese episodio desde el lado fiscal en B06.

Lo que cuesta aquí es la inferencia ecológica. Que las comunas con más migrantes tengan más de algún problema no dice que los migrantes lo causen ni que lo protagonicen. Pasar de datos agregados a conductas de personas es un error lógico, y en este tema es además una fuente conocida de estigma.

La clase cierra el bloque reuniendo sus cinco instrumentos: un flujo que entra en la ecuación compensadora, selectivo por edad, que redistribuye entre campo y ciudad, modifica exposiciones sanitarias y altera la fuerza de trabajo. Con ella estás en condiciones de preguntar, en B06, de qué vivía esa población.

## ⚖️ Debates abiertos

![Cuatro debates abiertos del bloque, cada uno con dos polos: presión demográfica frente a instituciones, qué hizo caer la fecundidad, cuánto predice el abultamiento juvenil y cuánta precisión toleran las reconstrucciones.](../../assets/diagramas/bloques/B05-debate.svg)

El primer debate es el más antiguo: si la presión demográfica tiene poder explicativo propio o si es el nombre que damos a los efectos de instituciones que distribuyen mal. Un malthusiano dirá que hay regularidades de salarios, rentas y mortalidad difíciles de explicar sin la relación entre gente y tierra. Un crítico institucional responderá que sociedades con densidades parecidas tuvieron destinos opuestos según quién controlaba la tierra y qué podía hacer el campesino para defenderse. La posición de Boserup complica a ambos, porque convierte la presión en causa de cambio técnico. Para avanzar no basta con elegir bando; hay que encontrar casos donde las dos explicaciones predigan cosas distintas, por ejemplo territorios con igual presión y distinta estructura de propiedad.

El segundo debate es sobre la transición demográfica misma. Como descripción, pocos la discuten. Como teoría causal, está en disputa qué hizo caer la fecundidad: la caída previa de la mortalidad infantil, el aumento del costo de criar hijos escolarizados, la educación y el trabajo de las mujeres, la difusión de ideas y de anticonceptivos, los programas públicos. El caso chileno es interesante precisamente porque varios de esos candidatos coinciden en los años sesenta, lo que dificulta atribuir. Lee ofrece una síntesis que da peso a varios mecanismos sin fingir que la cuestión esté cerrada (Lee, 2003). A eso se añade una pregunta nueva: el esquema no anticipaba fecundidades muy por debajo del reemplazo durante décadas, y no hay acuerdo sobre si es una fase o un régimen.

El tercero toca directamente a la cliodinámica: cuánto vale el abultamiento juvenil como predictor de inestabilidad. La asociación contemporánea tiene respaldo, pero las objeciones son de peso. La proporción de jóvenes está correlacionada con pobreza, baja escolaridad y debilidad estatal, de modo que puede estar trabajando por otras variables. Su traslado a sociedades anteriores a la transición es dudoso, porque en ellas casi todas las poblaciones eran jóvenes por los estándares actuales y lo que habría que explicar es la variación dentro de ese régimen. Y en la versión de Goldstone la juventud nunca actúa sola: opera junto con salarios, urbanización, élites y finanzas (Goldstone, 1991). Citarla como factor aislado es atribuirle a la teoría algo más simple de lo que dice.

El cuarto es metodológico: cuánta precisión toleran las reconstrucciones. La retroproyección de Wrigley y Schofield produce series anuales que se leen con enorme comodidad, y esas series dependen de tasas de corrección y de supuestos sobre migración y mortalidad. Cuando un modelo cliodinámico ajusta curvas a reconstrucciones, parte de la regularidad que encuentra puede haber sido introducida por el método de reconstrucción. Es un problema de circularidad que no se resuelve con más decimales. La práctica razonable es propagar la incertidumbre: repetir el análisis con la estimación alta y con la baja y ver qué conclusiones sobreviven.

Por último hay un debate normativo que no conviene separar del científico: qué categorías de población debe reproducir un investigador. Los censos clasificaron por raza, nacionalidad, estado civil y ocupación con criterios cargados de poder. Usarlos sin más reproduce esas decisiones; descartarlos deja sin evidencia a quienes solo aparecen ahí.

## 🛠️ Cómo estudiar este bloque

Estudia con papel y con una hoja de cálculo abierta. Los conceptos del bloque son fáciles de reconocer y difíciles de aplicar, así que leer sin calcular te dará una sensación falsa de dominio. Rehaz a mano cada ejemplo antes de mirar su resultado, y después cambia un número y anticipa en qué dirección se moverá la respuesta antes de recalcular.

Sigue las clases en orden. Si vienes de historia, probablemente C025 y C026 te parezcan áridas y C030 natural; haz lo contrario de lo que te pide el cuerpo e invierte el tiempo en las dos primeras. Si vienes de disciplinas cuantitativas, los cálculos te tomarán minutos y tu riesgo estará en las categorías: dedica ese tiempo sobrante a leer notas metodológicas de censos.

Desde la primera semana, elige una provincia o región chilena y dos fechas censales. Úsala como tu laboratorio personal: con C025 intenta cerrar su ecuación compensadora, con C026 dibuja sus dos pirámides, con C027 averigua qué se llamó urbano en cada censo, con C028 busca un choque intermedio, con C029 revisa a quién se contó como trabajador y con C030 pregunta quién llegó y quién se fue. Al final tendrás hecho casi todo el producto de cierre.

Lleva un cuaderno de definiciones con cuatro columnas: cifra, fuente, definición del universo y duda abierta. Parece burocrático y es el hábito que más diferencia a quien sabe usar estadística histórica.

Como lectura de acompañamiento, empieza por Lee para tener el mapa general, sigue con Hutchison para ver cómo se discute una fuente chilena por dentro y deja a Wrigley y Schofield como obra de consulta.

## ⚠️ Riesgos característicos

El primer riesgo es deducir conflicto de la edad. Encontrar muchos jóvenes antes de una crisis es fácil, porque en la mayor parte de la historia había muchos jóvenes siempre. Antes de concederle un papel, busca los períodos con la misma estructura y sin crisis.

El segundo es comparar lo incomparable. Dos fracciones urbanas, dos tasas de ocupación femenina o dos tasas de mortalidad pueden diferir solo por la definición, el cuestionario o la composición por edades. La señal de alarma es un salto brusco que coincide con un censo nuevo o con un cambio de límites.

El tercero es llenar residuos con relatos. Cuando una ecuación no cierra, la diferencia tiende a bautizarse «migración» porque es el componente que mejor se deja narrar. Puede ser subregistro.

El cuarto es pasar del agregado a la persona. De una correlación entre comunas no se sigue nada sobre la conducta de quienes viven en ellas, y en temas de juventud y migración ese salto produce daño real.

El quinto es de lenguaje: tratar a la población como recurso o como amenaza. Palabras como «excedente», «masa» u «oleada» traen una teoría incorporada. Si tu argumento necesita que la gente aparezca como un fluido, revisa qué decisiones humanas has dejado fuera. Un buen control es releer tu párrafo imaginando que lo lee un descendiente de las personas descritas y preguntarte si reconocería en él a alguien.

## ✅ Para dar el bloque por cerrado

El producto de cierre es una ficha demográfica de una provincia o región chilena en dos fechas. Debe caber en unas cuatro páginas y contener: población en ambas fechas con su fuente; un intento de ecuación compensadora, con el residuo declarado y discutido; dos pirámides o, en su defecto, razones de dependencia; la fracción urbana con la definición usada en cada censo; una medida de participación laboral con una nota sobre a quién deja fuera, y una lista explícita de cambios de definición y de límites entre ambas fechas.

Sabrás que dominas el bloque si puedes responder sin apuntes a cinco preguntas. ¿Por qué puede subir la tasa bruta de mortalidad mientras mejora la salud? ¿Cómo puede bajar el desempleo sin que se cree un solo puesto? ¿Qué tres procesos pueden elevar la fracción urbana? ¿Qué supuesto contiene toda estimación de mortalidad en exceso? ¿Qué evidencia te haría rechazar que un abultamiento juvenil contribuyó a una crisis concreta?

La última página de la ficha debe decir qué no pudiste averiguar. Una ficha sin esa página no está terminada.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La población cambia por nacimientos, muertes, llegadas y partidas.
> - La composición por edades importa tanto como el total.
> - La urbanización puede subir por razones distintas de la migración.
> - Mortalidad, empleo y educación dependen mucho de denominadores y definiciones.
> - La presión demográfica por sí sola no explica una crisis: hay que mostrar cómo actúa.
>
> **Si te quedas con una sola idea:** antes de interpretar una cifra de población, pregúntate sobre quiénes está calculada.
>
> 💡 **Tip:** Estudia con una hoja de cálculo abierta y rehaz los ejemplos.
>
> 💡 **Tip:** Sigue las clases en orden: la cuenta de C025 reaparece en las siguientes.
<!-- /resumen -->

## 📗 Fuentes del bloque

- Malthus, T. R. (1798). *An Essay on the Principle of Population*. J. Johnson. — La formulación original del problema población-recursos; leer los primeros capítulos, en cualquier edición crítica.
- Notestein, F. W. (1945). *Population: The long view*. En T. W. Schultz (ed.), Food for the World, University of Chicago Press. — Texto clásico de la teoría de la transición; leer atendiendo a sus supuestos de modernización.
- Kitagawa, E. M. (1955). *Components of a difference between two rates*. Journal of the American Statistical Association. — La técnica para separar composición y tasas; leer la exposición inicial y rehacer el ejemplo.
- Boserup, E. (1965). *The Conditions of Agricultural Growth: The Economics of Agrarian Change under Population Pressure*. Allen & Unwin. — La respuesta antimalthusiana desde la intensificación agraria; es breve y puede leerse entero.
- Hirschman, A. O. (1970). *Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States*. Harvard University Press. — Marco para pensar la migración frente a la protesta; leer los primeros capítulos.
- Omran, A. R. (1971). *The epidemiologic transition: A theory of the epidemiology of population change*. The Milbank Memorial Fund Quarterly. — El marco de cambio en causas de muerte; leer la definición de las fases.
- Mamalakis, M. J. (1980). *Historical Statistics of Chile: Demography and Labor Force*. Greenwood Press. — Series chilenas de población y trabajo; leer primero las notas metodológicas de cada cuadro que uses.
- Wrigley, E. A., Schofield, R. S. (1981). *The Population History of England, 1541–1871: A Reconstruction*. Edward Arnold. — El modelo de reconstrucción desde registros parroquiales; consultar la discusión de correcciones y retroproyección.
- De Vries, J. (1984). *European Urbanization, 1500–1800*. Methuen. — Cómo medir urbanización con un criterio comparable; leer los capítulos de definición y de sistema urbano.
- Salazar, G. (1985). *Labradores, peones y proletarios*. Ediciones Sur. — Historia social de la población popular chilena del siglo XIX; leer lo relativo a peonaje y movilidad.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — El uso de la demografía en una teoría de la crisis estatal; leer el capítulo teórico inicial.
- Hutchison, E. Q. (2001). *Labors Appropriate to Their Sex: Gender, Labor, and Politics in Urban Chile, 1900–1930*. Duke University Press. — Trabajo femenino y crítica de la estadística laboral chilena; leer los capítulos iniciales.
- Lee, R. (2003). *The demographic transition: Three centuries of fundamental change*. Journal of Economic Perspectives. — La mejor síntesis breve; es la primera lectura recomendada del bloque.
- Urdal, H. (2006). *A clash of generations? Youth bulges and political violence*. International Studies Quarterly. — Evidencia comparada sobre juventud y violencia; leer la definición de la variable antes que los resultados.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810–2010: La República en cifras. Historical Statistics*. Ediciones Universidad Católica de Chile. — Compilación de dos siglos de series chilenas; usar para el producto de cierre.

---

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04 · Estadística y causalidad](../B04-estadistica-y-causalidad/README.md) | [Malla](../INDEX.md) · [README principal](../../README.md) | [B06 · Economía histórica y fragilidad fiscal →](../B06-economia-historica-y-fragilidad-fiscal/README.md) |
