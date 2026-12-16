# El hilo conductor: una sola investigación de B01 al capstone

[← README principal](../../README.md) · [Malla](../../curriculum/INDEX.md) · [Proyecto integrador](../CAPSTONE.md) · [Bitácora copiable](bitacora.md)

Puedes hacer este programa como dieciséis bloques sueltos. También puedes hacerlo como una sola investigación, tuya, que crece un poco con cada bloque. Esta página describe la segunda manera. Si la sigues, cuando abras el [proyecto integrador](../CAPSTONE.md) no estarás buscando tema: tendrás pregunta, hipótesis rival, fuentes criticadas, un dataset documentado, una línea base, objeciones serias ya escritas y un historial de lo que cambiaste de opinión. Es decir, la mitad hecha.

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De hacer el programa entero con una sola investigación tuya. Eliges una pregunta sobre un lugar y un período en el primer bloque y la vas trabajando con la herramienta de cada bloque, hasta llegar al proyecto final con buena parte del camino hecho.
>
> **Piénsalo así.** Es como aprender carpintería haciendo una misma mesa. Con cada herramienta nueva vuelves a ella: primero la mides, después la cortas, después la lijas. Al final sabes usar las herramientas y además tienes mesa.
>
> **Al terminar vas a poder** elegir una pregunta investigable, llevar una bitácora y entregar un hito por bloque que se acumula hasta el proyecto integrador.
<!-- /intro -->

## Cómo funciona

El mecanismo tiene cuatro reglas.

**Una pregunta, dieciséis pasadas.** En B01 eliges una pregunta sobre un lugar y un período. En cada bloque siguiente la miras con la herramienta de ese bloque. La pregunta puede estrecharse, corregirse o incluso caer; lo que no puede es cambiar sin que quede escrito cuándo y por qué.

**Cada bloque deja un entregable.** Son documentos cortos: una página, una tabla, un gráfico con su nota. Se guardan todos en una misma carpeta y se anotan en la [bitácora](bitacora.md). Ningún hito pide «reflexionar sobre»: todos piden algo que otra persona podría abrir y leer.

**Primero el laboratorio, después el hito.** Los [laboratorios](../../labs/B01.md) del programa trabajan casi siempre con datos sintéticos o acotados, donde es fácil ver si la técnica está bien aplicada. El hito consiste en llevar esa técnica a tu pregunta, donde nada está acotado. Ese orden importa: si algo falla, sabrás si el problema es la técnica o tu material. Los números de un laboratorio nunca se citan como evidencia sobre tu caso.

**«No se puede» es un resultado.** Habrá hitos en los que la herramienta del bloque no sea aplicable a tu caso: no hay serie para un modelo dinámico, no hay episodios suficientes para hablar de colas. El entregable entonces es la demostración de que no se puede, con la razón precisa y el dato que haría falta. Ese párrafo vale lo mismo que un análisis y suele acabar siendo la mejor parte de la sección de límites.

### Qué carpeta usar

Trabaja fuera del repositorio del programa o en un repositorio tuyo. Una estructura que aguanta hasta el final:

```text
mi-hilo/
  bitacora.md
  hitos/          un archivo por bloque: B01.md, B02.md, ...
  datos/
    crudos/       tal como llegaron; no se editan nunca
    derivados/    todo lo que produce tu código
  fuentes/        fichas, referencias, licencias
  codigo/
  figuras/
```

Si usas Git, haz un commit al cerrar cada hito. La fecha de ese commit te servirá más adelante para demostrar qué decidiste antes de ver qué.

### Cuánto toma

Cada hito trae un tiempo orientativo, **adicional** a las clases y al laboratorio del bloque. La suma ronda las 110 horas, repartidas a lo largo de todo el programa. El hito de B12 se solapa con las 30 horas del capstone: es el mismo trabajo. Si un hito te está tomando el doble, casi siempre la pregunta es demasiado grande. Recorta territorio, período o número de variables antes de añadir horas.

## Cómo elegir la pregunta

Una buena pregunta para este recorrido cumple seis condiciones. Compruébalas antes de enamorarte de ella.

1. **Tiene unidad.** Puedes decir qué es una fila de tu tabla: una provincia en un año, un puerto en un quinquenio, un gobierno en un ejercicio fiscal.
2. **Tiene ventana.** Hay un inicio y un final que puedes justificar sin mirar dónde queda mejor la curva.
3. **Tiene variación.** Algo ocurrió en unos lugares o momentos y no en otros. Si solo tienes casos en que hubo crisis, no puedes preguntar qué produce crisis.
4. **Tiene fuentes que puedes abrir esta semana.** No «debe existir en algún archivo»: un anuario, una serie oficial, una base académica con licencia clara, una colección digitalizada. Ábrela antes de decidir.
5. **Tiene un rival.** Existe al menos otra explicación que una persona informada defendería. Si no se te ocurre ninguna, todavía no has leído bastante.
6. **Se puede perder.** Puedes describir un resultado que te obligaría a decir que estabas equivocado.

Y una condición negativa, que viene del capstone: la pregunta no debe consistir en pronosticar un evento político, etiquetar grupos de personas ni exigir datos personales.

### Tres preguntas modelo

Puedes adoptar una tal cual, deformarla o usarlas solo para calibrar el tamaño de la tuya. Ninguna presupone su respuesta.

#### Modelo 1. Dependencia fiscal y ajuste en Chile

> Durante el ciclo salitrero, ¿las caídas de la recaudación por exportaciones se tradujeron en recortes del gasto público o se absorbieron con deuda y emisión?

- **Unidad:** el fisco chileno por año.
- **Dónde empezar a buscar:** memorias y cuentas de Hacienda, anuarios estadísticos, Memoria Chilena y la Biblioteca Nacional Digital, historiografía económica sobre el período.
- **Rival:** el gasto respondió a calendarios políticos o militares y la coincidencia con la recaudación es secundaria.
- **Se pierde si:** el gasto no se mueve de manera distinguible tras las caídas, o se mueve antes que ellas.
- **Ventajas y riesgos:** conecta de forma natural con B06, B07 y B08. El riesgo está en los cambios de clasificación contable y en la conversión entre monedas.

#### Modelo 2. Sequía y respuesta estatal en Chile central

> Ante sequías de severidad comparable en Chile central, ¿qué distingue a las que fueron seguidas de medidas estatales extraordinarias de las que no?

- **Unidad:** episodio de sequía, o región por año.
- **Dónde empezar a buscar:** reconstrucciones paleoclimáticas publicadas, registros meteorológicos oficiales, legislación en la Biblioteca del Congreso Nacional, prensa digitalizada.
- **Rival:** la respuesta depende de la coyuntura política o fiscal del momento y la severidad apenas importa.
- **Se pierde si:** la severidad por sí sola ordena las respuestas, o si no logras codificar «medida extraordinaria» de forma que otra persona coincida contigo.
- **Ventajas y riesgos:** obliga a incluir casos sin crisis, que es una virtud. Encaja con B15 y B02. El riesgo es construir la lista de sequías a partir de las que dejaron escándalo.

#### Modelo 3. Recursos y orden en América Latina

> Entre países sudamericanos exportadores de materias primas, ¿los desplomes de los términos de intercambio fueron seguidos de cambios irregulares de gobierno con más frecuencia allí donde la recaudación dependía más del comercio exterior?

- **Unidad:** país por año.
- **Dónde empezar a buscar:** CEPAL, bases históricas académicas de series latinoamericanas, bases publicadas sobre golpes y cambios de gobierno, cuentas fiscales nacionales.
- **Rival:** contagio regional, intervención externa o historia previa de golpes.
- **Se pierde si:** la frecuencia no difiere según dependencia, o la diferencia desaparece al sacar uno o dos países.
- **Ventajas y riesgos:** es la más ambiciosa y la que mejor usa B04, B11 y B14. El riesgo es la armonización y la falta de independencia entre casos. Se trabaja de forma retrospectiva; no se convierte en un pronóstico sobre ningún gobierno.

Si es tu primera investigación, elige algo del tamaño del modelo 1: un solo Estado, una sola unidad, una serie anual.

## Los dieciséis hitos

El orden es el del programa. Cada hito tiene la misma forma: qué hacer, qué entregas, cuánto toma, cuándo está listo y en qué se suele fallar.

### Hito 01 · La apuesta

[Bloque B01](../../curriculum/B01-fundamentos-y-epistemologia/README.md) · [Laboratorio B01](../../labs/B01.md)

- **Qué hacer.** Escribe tu pregunta, una hipótesis con unidad y horizonte, su rival más fuerte y la observación que te haría abandonar cada una. Dibuja ambas como un grafo de flechas. Añade un párrafo sobre quién podría resultar afectado por cómo cuentes esto.
- **Entregable.** `hitos/B01.md`, una página.
- **Tiempo.** 4 horas.
- **Listo cuando** se la lees a alguien que no sigue el programa y esa persona puede decirte qué resultado te daría la razón y cuál te la quitaría.
- **Error típico.** Meter el desenlace en la definición: «la fragilidad fiscal causó la crisis», donde llamas frágil al fisco porque hubo crisis.

### Hito 02 · El inventario de fuentes

[Bloque B02](../../curriculum/B02-fuentes-historia-y-datos/README.md) · [Laboratorio B02](../../labs/B02.md)

- **Qué hacer.** Localiza entre tres y seis fuentes. De cada una registra autoría, propósito original, cobertura, licencia y sesgo probable. Escribe un codebook para tus tres variables principales y transcribe a mano una muestra pequeña.
- **Entregable.** `hitos/B02.md` con el inventario y el codebook, más la muestra en `datos/crudos/` con fuente por celda.
- **Tiempo.** 8 horas.
- **Listo cuando** otra persona codifica diez registros con tu codebook y puedes mostrar en cuáles coincidieron, en cuáles no y qué regla reescribiste.
- **Error típico.** Poner cero donde la fuente calla. Un año sin registro de motines y un año sin motines son cosas distintas.

### Hito 03 · Las medidas

[Bloque B03](../../curriculum/B03-matematicas-para-sistemas-sociales/README.md) · [Laboratorio B03](../../labs/B03.md)

- **Qué hacer.** Define cómo se calcula cada variable: numerador, denominador, unidad, transformación. Si construyes un índice, calcúlalo de dos maneras razonables. Dibuja la serie principal.
- **Entregable.** `hitos/B03.md` con la tabla de definiciones y un gráfico en `figuras/`.
- **Tiempo.** 5 horas.
- **Listo cuando** puedes reproducir a mano, con calculadora, tres valores cualesquiera de tu tabla.
- **Error típico.** Cambiar de denominador a mitad de la serie sin notarlo: población total en unos años, población adulta en otros.

### Hito 04 · La línea base

[Bloque B04](../../curriculum/B04-estadistica-y-causalidad/README.md) · [Laboratorio B04](../../labs/B04.md)

- **Qué hacer.** Antes de cruzar tu explicación con el resultado, escribe qué análisis harás, qué período reservas para evaluar y cuál es la predicción tonta que hay que superar (persistencia, media histórica, frecuencia base). Fecha el documento. Lista tres amenazas a una lectura causal.
- **Entregable.** `hitos/B04.md`, un preanálisis de dos páginas con commit fechado.
- **Tiempo.** 6 horas.
- **Listo cuando** está escrito qué número o qué patrón contaría como «no encontré nada».
- **Error típico.** Mirar el período reservado «solo para ver cómo viene». Desde ese momento ya no es de evaluación.

### Hito 05 · El suelo demográfico

[Bloque B05](../../curriculum/B05-demografia-y-condiciones-materiales/README.md) · [Laboratorio B05](../../labs/B05.md)

- **Qué hacer.** Averigua cuánta gente vivía en tu unidad de análisis y cómo cambió su composición: edad, residencia, ocupación, lo que la fuente permita. Comprueba si algún movimiento de tus variables es en realidad un movimiento de la población o de la frontera administrativa.
- **Entregable.** `hitos/B05.md`, una ficha demográfica en dos fechas con los cambios de definición declarados.
- **Tiempo.** 6 horas.
- **Listo cuando** puedes decir cuáles de tus series deben ir per cápita, cuáles no, y por qué.
- **Error típico.** Interpolar entre censos y después tratar los años interpolados como observaciones.

### Hito 06 · La base material y fiscal

[Bloque B06](../../curriculum/B06-economia-historica-y-fragilidad-fiscal/README.md) · [Laboratorio B06](../../labs/B06.md)

- **Qué hacer.** Separa tres cosas en tu caso: qué pasaba con la producción, qué pasaba con el nivel de vida y qué pasaba con las cuentas de quien gobernaba. Elige un indicador para cada una o declara que falta. Documenta deflactor y moneda.
- **Entregable.** `hitos/B06.md`, un diagnóstico material de dos páginas.
- **Tiempo.** 7 horas.
- **Listo cuando** cada serie monetaria dice si es nominal o real y con qué se deflactó.
- **Error típico.** Leer una bonanza exportadora como mejora del nivel de vida.

### Hito 07 · Quién podía hacer qué

[Bloque B07](../../curriculum/B07-instituciones-cohesion-y-poder/README.md) · [Laboratorio B07](../../labs/B07.md)

- **Qué hacer.** Identifica a los actores con capacidad de decidir sobre tu resultado. Operacionaliza un constructo institucional relevante (capacidad, legitimidad, representación) con dos indicadores que no usen el desenlace para medirse.
- **Entregable.** `hitos/B07.md`, con mapa de actores y matriz de indicadores, fuentes y desacuerdos.
- **Tiempo.** 6 horas.
- **Listo cuando** puedes imaginar un caso que puntúe alto en tu indicador y aun así termine mal.
- **Error típico.** La circularidad: el Estado cayó porque era débil, y era débil porque cayó.

### Hito 08 · La prueba de la teoría central

[Bloque B08](../../curriculum/B08-teoria-estructural-demografica/README.md) · [Laboratorio B08](../../labs/B08.md)

- **Qué hacer.** Escribe qué esperaría ver en tu caso alguien que defienda la teoría estructural-demográfica y qué esperaría tu rival. Haz una tabla de predicciones divergentes y contrástala con lo que ya reuniste.
- **Entregable.** `hitos/B08.md`, un dictamen de dos páginas: qué explica, qué no, qué predecía que no ocurrió.
- **Tiempo.** 6 horas.
- **Listo cuando** hay al menos una fila en la que la teoría y tu rival predicen cosas opuestas.
- **Error típico.** Elegir componentes, pesos o rezagos después de saber cuándo fue la crisis.

### Hito 09 · El mecanismo en movimiento

[Bloque B09](../../curriculum/B09-dinamica-de-sistemas-y-simulacion/README.md) · [Laboratorio B09](../../labs/B09.md)

- **Qué hacer.** Traduce tu hipótesis a dos o tres stocks con sus flujos. Simúlala con parámetros supuestos, barre los dos que menos conozcas y observa qué conclusiones sobreviven. Haz lo mismo, aunque sea en esbozo, con el rival.
- **Entregable.** `hitos/B09.md` con el diagrama, el código en `codigo/` y una figura rotulada como simulación.
- **Tiempo.** 8 horas.
- **Listo cuando** tienes escrita la lista de lo que este modelo no puede decidir.
- **Error típico.** Ajustar hasta que la curva simulada se parezca a la histórica y contarlo como confirmación. El rival probablemente también puede parecerse.

### Hito 10 · Que corra en otra máquina

[Bloque B10](../../curriculum/B10-agentes-redes-e-inteligencia-artificial/README.md) · [Laboratorio B10](../../labs/B10.md)

- **Qué hacer.** Ordena todo lo que llevas para que se regenere desde `datos/crudos/` con un comando o una secuencia corta. Fija versiones y semillas. Si usaste un modelo de lenguaje para transcribir o codificar, audita a mano una muestra y reporta el error. Un modelo de agentes o de redes es opcional: solo si tu hipótesis trata de interacción.
- **Entregable.** `hitos/B10.md` con las instrucciones de ejecución y, si corresponde, la auditoría.
- **Tiempo.** 6 horas.
- **Listo cuando** clonas tu proyecto en una carpeta vacía, sigues solo tus instrucciones y obtienes las mismas cifras.
- **Error típico.** Un paso manual en una hoja de cálculo que nadie recuerda haber hecho.

### Hito 11 · Los otros casos

[Bloque B11](../../curriculum/B11-historia-comparada-america-latina-y-chile/README.md) · [Laboratorio B11](../../labs/B11.md)

- **Qué hacer.** Elige dos casos de comparación: uno donde tu explicación debería funcionar igual y otro donde debería fallar. Escribe el criterio de selección antes de investigarlos en detalle. Construye una tabla de equivalencias y otra de diferencias irreductibles.
- **Entregable.** `hitos/B11.md`, tres páginas.
- **Tiempo.** 9 horas.
- **Listo cuando** hay un caso incluido que podría arruinarte la tesis.
- **Error típico.** Buscar dos casos que se parecen al tuyo también en el desenlace.

### Hito 12 · El protocolo

[Bloque B12](../../curriculum/B12-investigacion-y-proyecto-integrador/README.md) · [Laboratorio B12](../../labs/B12.md)

- **Qué hacer.** Aquí el hilo se convierte en capstone. Reúne B01 a B11 en un protocolo según [C067](../../curriculum/B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md): revisión de lo que se sabe, pregunta final, hipótesis, rivales, línea base, criterios de exclusión. Cierra la versión del dataset según [C068](../../curriculum/B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md) y ejecuta la comparación según [C069](../../curriculum/B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md).
- **Entregable.** `hitos/B12.md`: protocolo fechado, dataset v1 con su ficha y primera tabla de resultados contra la línea base.
- **Tiempo.** 12 horas, compartidas con las del capstone.
- **Listo cuando** toda diferencia entre lo que preanalizaste en B04 y lo que haces ahora figura en una lista de desviaciones, con su razón.
- **Error típico.** Reescribir la hipótesis para que coincida con lo que salió y presentarla como la original.

### Hito 13 · El canal cultural

[Bloque B13](../../curriculum/B13-evolucion-cultural-y-seleccion-multinivel/README.md) · [Laboratorio B13](../../labs/B13.md)

- **Qué hacer.** Pregúntate qué normas, saberes o formas de organización tuvieron que transmitirse para que los actores de tu caso cooperaran como lo hicieron. Formula una explicación cultural y el dato que la distinguiría de una explicación por incentivos materiales.
- **Entregable.** `hitos/B13.md`, un ensayo de dos páginas.
- **Tiempo.** 5 horas.
- **Listo cuando** tu explicación cultural prohíbe algún resultado.
- **Error típico.** El funcionalismo libre: si la práctica existió, servía para cohesionar; si desapareció, había dejado de servir.

### Hito 14 · La violencia y su medida

[Bloque B14](../../curriculum/B14-guerra-revolucion-y-colapso/README.md) · [Laboratorio B14](../../labs/B14.md)

- **Qué hacer.** Revisa toda variable tuya que cuente conflicto, represión, muertes o rupturas. Compara al menos dos definiciones o dos fuentes y repite tu análisis principal con cada una. Si tu caso no tiene violencia política, haz la prueba con la categoría de «crisis» que uses.
- **Entregable.** `hitos/B14.md`, una tabla de sensibilidad a la definición del resultado.
- **Tiempo.** 6 horas.
- **Listo cuando** puedes decir si tu conclusión depende de dónde pusiste el umbral.
- **Error típico.** Empalmar cifras de fuentes que cuentan cosas distintas en una sola serie continua.

### Hito 15 · La explicación desde fuera

[Bloque B15](../../curriculum/B15-clima-ecologia-y-energia/README.md) · [Laboratorio B15](../../labs/B15.md)

- **Qué hacer.** Haz la lista de shocks ambientales o sanitarios que caen en tu ventana, construida desde fuentes independientes de tu resultado. Evalúa si alguno explica lo que atribuyes a tu mecanismo e incluye los shocks que no fueron seguidos de nada.
- **Entregable.** `hitos/B15.md`, dos páginas con la lista completa y el contraste.
- **Tiempo.** 6 horas.
- **Listo cuando** la tabla tiene shocks sin crisis y crisis sin shock, o explicas por qué no los hay.
- **Error típico.** Partir de la crisis y buscar hacia atrás la sequía, el terremoto o la epidemia más cercana.

### Hito 16 · Tu propio árbitro

[Bloque B16](../../curriculum/B16-replicaciones-y-controversias/README.md) · [Laboratorio B16](../../labs/B16.md)

- **Qué hacer.** Escribe el informe de arbitraje contra tu propio trabajo, como si lo firmara alguien que no te debe nada: faltantes, selección de casos, decisiones de las que depende la conclusión. Ejecuta las dos objeciones más graves. Si puedes, pide a otra persona que haga lo mismo.
- **Entregable.** `hitos/B16.md`, informe de dos páginas y respuesta punto por punto.
- **Tiempo.** 8 horas.
- **Listo cuando** cada objeción termina en una de tres etiquetas: corregida, declarada como límite o rebatida con evidencia.
- **Error típico.** Arbitrarse con objeciones cómodas: «sería deseable contar con más datos».

## Cómo desemboca en el capstone

El [proyecto integrador](../CAPSTONE.md) ofrece dos opciones. El hilo conductor alimenta directamente la **opción B**, investigación histórica sobre Chile o América Latina. Comprueba desde B02 que tu núcleo descriptivo incluya tres indicadores agregados de fuentes oficiales, como pide esa opción. Si vas a hacer la opción A, con panel sintético, el hilo te sigue sirviendo por el método (línea base, corte temporal, sensibilidad, reproducibilidad), pero tus datos históricos no entran en ella.

Así se reparte lo que ya tienes entre los criterios de la rúbrica:

| Criterio del capstone | De dónde sale | Qué te queda por hacer |
|---|---|---|
| Pregunta y marco histórico | Hitos 01, 07, 08, 11 y 13 | Sintetizar y completar la revisión de literatura |
| Fuente, calidad, licencia | Hitos 02, 05, 06 y 14 | Cerrar diccionario, inventario y diagnóstico de faltantes |
| Método y supuestos | Hitos 03, 04, 09 y 12 | Ejecutar la versión final y justificarla |
| Validación y sensibilidad | Hitos 04, 14, 15 y 16 | Cuantificar incertidumbre sobre el resultado final |
| Reproducibilidad | Hitos 10 y 12 | Una prueba de ejecución por otra persona, con [C071](../../curriculum/B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) |
| Comunicación y ética | Hitos 01 y 16, más la bitácora | Informe, gráficos según [C070](../../curriculum/B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md) y defensa según [C072](../../curriculum/B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md) |

Fíjate en que los hitos 13 a 16 vienen después de B12 en la numeración. Si sigues el programa en orden, llega a B12 con el protocolo, haz B13 a B16 y **deja el informe final y la defensa para después del hito 16**. Si necesitas defender al terminar B12, hazlo y trata los cuatro últimos hitos como la revisión previa a publicar.

## Rutas cortas

No todo el mundo hará los dieciséis. Estas rutas conservan lo imprescindible de cada propósito. Los tiempos son la suma de los hitos incluidos.

| Ruta | Para quién | Hitos | Tiempo orientativo | Con qué terminas | Qué sacrificas |
|---|---|---|---:|---|---|
| Mínima | Quieres saber si tu pregunta es investigable | 01, 02, 04 | 18 h | Pregunta, fuentes y preanálisis | Todo el análisis |
| Historiadora | Vienes de humanidades y te importa el argumento | 01, 02, 07, 11, 16 | 35 h | Un ensayo comparado y auditado | Modelación y validación cuantitativa |
| De datos | Vienes de programación o estadística | 01, 02, 03, 04, 10, 14, 16 | 43 h | Un análisis reproducible con sensibilidad | Profundidad institucional y comparada |
| Fiscal y material | Te interesan economía y Estado | 01, 02, 03, 04, 05, 06, 08, 12 | 54 h | Un borrador de capstone | Cultura, ambiente, simulación |
| Ambiental | Te interesan clima y desastres | 01, 02, 04, 07, 11, 15, 16 | 47 h | Un estudio de shocks con casos de contraste | Economía detallada y modelación |

Dos hitos no se saltan en ninguna ruta: el 01, porque sin rival no hay investigación, y el 02, porque sin crítica de fuentes no sabes qué estás analizando. Si eliges una ruta corta y después quieres hacer el capstone completo, añade como mínimo 03, 04, 10 y 12. Para combinar esto con un recorrido por las clases, mira las [rutas de aprendizaje](../../docs/RUTAS_DE_APRENDIZAJE.md).

## Un ejemplo de principio a fin

> **Ejemplo ilustrativo.** Todo lo que sigue está inventado para mostrar la forma del trabajo: la provincia, la estudiante, las fuentes, los hallazgos y los tropiezos. No describe ningún lugar real y nada de aquí puede citarse.

Amanda quiere saber si, en la imaginaria provincia de Río Manso, los años de malas cosechas fueron seguidos de más conflictos por el agua de riego.

**B01.** Su primera versión dice: «la escasez genera conflicto». No tiene unidad ni horizonte. La segunda dice: «en los distritos de Río Manso, un año de cosecha bajo lo habitual aumenta los litigios por agua en los dos años siguientes». Su rival: los litigios suben cuando se instala un juzgado cerca, porque litigar se abarata. Abandonará la primera si los litigios no suben tras malas cosechas en distritos cuyo acceso a tribunales no cambió.

**B02.** Encuentra libros de un juzgado y registros de diezmos. Descubre que faltan los libros de varios años. Su planilla inicial tenía ceros ahí; los reemplaza por faltantes. Una amiga codifica diez expedientes con su codebook y discrepan en tres, todos sobre deslindes que mencionan una acequia. Añade la regla: cuenta como litigio de agua solo si el petitorio pide caudal, turno u obra hidráulica.

**B03.** Define su resultado como litigios por cada cien predios regables, no como litigios totales, porque los distritos son de tamaños muy distintos.

**B04.** Escribe el preanálisis antes de cruzar series. Reserva el último tercio del período. Línea base: cada distrito tendrá el año próximo lo mismo que tuvo este. Anota que «no encontré nada» significará no mejorar esa línea base en el tramo reservado.

**B05.** Ve que uno de los distritos se partió en dos a mitad del período. El «salto» de litigios que la había entusiasmado era, en buena parte, un cambio de denominador. Reconstruye la unidad antigua.

**B06.** El diezmo mide lo que se declaró para cobrar, no lo que se cosechó. Lo conserva como indicador indirecto y busca precios locales como segundo indicador.

**B07.** Mapea actores: hacendados, comunidades, juez, subdelegado. Se da cuenta de que las comunidades casi no aparecen como demandantes. Su variable mide conflicto judicializado por quienes podían judicializar, y cambia el nombre de la variable para que lo diga.

**B08.** La teoría estructural-demográfica le sugiere mirar la competencia entre hacendados. Aparece una fila divergente: si es escasez, los litigios deberían concentrarse aguas abajo; si es competencia entre élites, entre predios grandes sin importar su posición.

**B09.** Simula un stock de agua disponible y otro de agravios acumulados. Con parámetros distintos obtiene rezagos de uno o de varios años. Concluye que su ventana de «dos años» era una elección, no una predicción del mecanismo, y lo anota.

**B10.** Intenta correr todo desde cero y falla: había reordenado expedientes a mano. Convierte ese paso en código.

**B11.** Elige una provincia inventada vecina con riego parecido y otra de secano, donde su mecanismo no debería operar. En la de secano también suben los litigios rotulados como de agua. Revisa y eran por abrevaderos. Decide reportarlo en vez de excluirlos.

**B12.** Cierra protocolo y dataset. Su modelo mejora la línea base en los distritos aguas abajo y no la mejora en el conjunto. Tiene dos desviaciones respecto del preanálisis, ambas listadas: la reunificación del distrito partido y la redefinición del resultado.

**B13.** Los turnos de riego consuetudinarios podrían haber absorbido conflictos sin pasar por el juzgado. Predice que donde haya evidencia de turnos estables, la relación cosecha-litigio será más débil. Solo puede comprobarlo en dos distritos y lo presenta como indicio.

**B14.** Repite el análisis contando también denuncias policiales por rotura de compuertas. El signo se mantiene; la magnitud cambia mucho. Deja ambas columnas.

**B15.** Construye la lista de sequías desde una fuente climática, sin mirar los litigios. Encuentra sequías sin alza de litigios, que no habría visto partiendo de los años conflictivos.

**B16.** Su árbitro interno objeta que los libros faltantes no faltan al azar: coinciden con años de desorden. Hace un análisis con supuestos pesimistas sobre esos años. La conclusión aguas abajo se debilita pero no desaparece, y la del conjunto sigue siendo nula.

**Capstone.** Su frase final es: «En los distritos de aguas abajo de Río Manso, las malas cosechas anticiparon conflicto judicializado por agua mejor que la persistencia; para la provincia en conjunto no encontré mejora, y la conclusión es sensible a los años sin registro». Es menos vistosa que «la escasez genera conflicto» y, a diferencia de aquella, puede defenderla durante veinte minutos ante alguien que quiera derribarla. Casi todo lo que responde en la defensa lo saca de su bitácora.

## Empieza hoy

1. Copia [bitacora.md](bitacora.md) a tu carpeta de trabajo.
2. Lee el [bloque B01](../../curriculum/B01-fundamentos-y-epistemologia/README.md) y haz su [laboratorio](../../labs/B01.md).
3. Dedica una tarde a abrir de verdad las fuentes de dos preguntas candidatas.
4. Quédate con la que puedas perder, y escribe el hito 01.

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Es una sola pregunta, mirada dieciséis veces.
> - La pregunta puede estrecharse o corregirse en el camino.
> - Cada hito dice qué hacer, qué entregar, cuándo está listo y en qué se suele fallar.
> - Hay tres preguntas modelo por si no quieres partir de cero.
> - Se trabaja en una carpeta o repositorio tuyo, fuera del repositorio del programa.
>
> **Si te quedas con una sola idea:** elige una pregunta chica y con datos al alcance, y deja que crezca contigo.
>
> 💡 **Tip:** No leas los dieciséis hitos de una vez: lee cómo elegir la pregunta y después solo el hito que te toca.
>
> 💡 **Tip:** Antes de enamorarte de una pregunta, pásala por las seis condiciones.
<!-- /resumen -->

