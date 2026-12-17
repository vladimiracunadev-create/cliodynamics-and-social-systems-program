<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C071 · Replicación crítica y publicación](../B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C095 · Herencia cultural y modelos de transmisión →](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
<!-- /nav -->

# C072 · Capstone: investigación cliodinámica

> **Bloque:** [B12 · Investigación y proyecto integrador](README.md) · **Nivel:** Aplicado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — esta clase integra procedimientos de diseño, documentación y defensa de una investigación; la solidez sustantiva de cada capstone depende de sus fuentes y de sus resultados, y se juzga caso por caso.

![Tres maneras de contestar una objeción en la defensa: derrumbarse, negar o delimitar](../../assets/diagramas/clases/C072.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** Del cierre del proyecto. Ya tienes protocolo, datos, comparación de modelos, comunicación y réplica; ahora hay que convertirlos en un solo informe con un argumento y defenderlo de viva voz ante gente que va a buscar por dónde se rompe.
>
> **Piénsalo así.** Es como preparar una mudanza y después recibir a quien te ayuda a revisar la casa nueva. No basta con haber trasladado todas las cajas: tienes que saber qué hay en cada una, de dónde vino y poder abrir la que te pidan.
>
> **Al terminar vas a poder** ensamblar un informe en el que cada afirmación se pueda seguir hasta su fuente y defenderlo en veinte minutos, incluidas sus debilidades.
<!-- /intro -->

## 🏛️ Caso de apertura

Camila, una estudiante **ficticia**, defiende su capstone sobre sequías y conflictos por aguas de riego en un valle del norte chico entre 1900 y 1950. El trabajo es bueno. Codificó cuatrocientos expedientes, encontró que los pleitos aumentan en años secos, comparó su modelo contra la tasa base y contra la persistencia, y documentó todo.

La primera pregunta de la comisión es sobre el dataset y la contesta con la ficha. La segunda es sobre la validación temporal y la contesta con la tabla. La tercera la hace una historiadora del derecho: «En 1951 entró en vigor el primer Código de Aguas, pero ya antes hubo años en que cambió la manera de llevar estos pleitos, qué se litigaba ante la justicia y qué se resolvía en otra parte. **¿Cómo sabe que en los años secos había más conflicto, y no que en los años secos el conflicto llegaba más al tribunal?**»

Hay tres maneras de contestar, y las tres ocurren en defensas reales.

La primera es **negar**: «Los expedientes son la mejor fuente disponible y la relación es muy robusta». Es cierto y no contesta. La comisión entiende que la estudiante no distinguió entre el fenómeno y su registro, o que no quiere hacerlo.

La segunda es **derrumbarse**: «Tiene razón, no lo había pensado, supongo que entonces el resultado no vale». También es falso. El resultado sobre pleitos registrados sigue en pie.

La tercera es la que esta clase enseña: «No lo sé con esta fuente. Lo que establecí es que los pleitos *registrados* aumentan en años secos. Eso es compatible con más conflicto y con más judicialización de un conflicto constante. Se podrían separar con las actas de las asociaciones de canalistas, que no revisé: la primera hipótesis predice que suben también allí y la segunda, que bajan o no cambian. Mi resumen dice "los conflictos aumentan" y debería decir "los litigios aumentan". Lo voy a corregir».

Treinta segundos. Contiene una delimitación, una hipótesis rival, una predicción discriminante, una fuente y una corrección. Camila no sabía la respuesta y la defensa mejoró con la pregunta. **Una defensa se prepara para poder dar la tercera respuesta.**

## 🎯 Propósito

Lo que salvó a Camila fue saber con exactitud hasta dónde llegaba su trabajo. Tenía cuatrocientos expedientes, así que podía hablar de pleitos; no tenía las actas de los canalistas, así que no podía hablar de conflicto en general. Cuando tienes trazada esa frontera antes de entrar a la sala, la pregunta más difícil de la tarde se vuelve contestable. Cuando no la tienes, te quedan las otras dos respuestas.

Si hiciste los entregables de las cinco clases anteriores, casi todo está ya hecho: un protocolo fechado, un dataset documentado, un torneo de modelos, una página que la gente entiende y una réplica con sus correcciones. El problema que queda es de junturas. Esas piezas se escribieron en meses distintos, y es fácil que la conclusión conteste una pregunta algo más favorable que la del protocolo, o que el resumen diga «conflictos» donde el diccionario de variables decía «expedientes».

Por eso esta última clase tiene dos movimientos. Primero ensamblas: recorres tu informe frase por frase con una matriz de afirmaciones y bajas, corriges o eliminas todo lo que sea más fuerte que su evidencia. A veces, en esa revisión, descubres que lo mejor que encontraste estaba enterrado en la página 22. Después preparas la defensa de veinte minutos: qué mostrar, qué objeciones esperar y cómo decir «no lo sé con esta fuente» sin disculparte. Si tu hipótesis no se sostuvo, ese es tu resultado y se defiende igual: un nulo bien obtenido y bien documentado aprueba con la nota máxima.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Ensamblar** protocolo, datos, análisis, comunicación y réplica en un informe único con trazabilidad completa.
2. **Auditar** cada afirmación del informe con una matriz que la vincule a su evidencia y califique su fuerza.
3. **Verificar** automáticamente la coherencia entre las cifras del texto y las salidas del código.
4. **Anticipar** objeciones mediante un análisis de fallo previo a la defensa.
5. **Estructurar** y ejecutar una exposición oral de veinte minutos con presupuesto de tiempo.
6. **Responder** preguntas distinguiendo entre lo establecido, lo analizado, lo conjeturado y lo desconocido.
7. **Declarar** autoría, contribuciones, uso de herramientas y límites éticos de la difusión.

**Prerrequisitos:** [C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md) a [C071](../B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) con sus entregables. Sustantivamente, el programa entero; en particular, epistemología y predicción ([C005](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md)), ética ([C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md)), calibración e identificabilidad ([C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md)) y el bloque de replicaciones y controversias ([B16](../B16-replicaciones-y-controversias/README.md)).

## 🧩 Conceptos clave

**Trazabilidad.** Un informe es trazable cuando cada afirmación empírica puede seguirse hasta la fuente que la sostiene. La prueba es concreta: un lector elige al azar una cifra del resumen y, con tu paquete, llega en menos de diez minutos a la salida que la produjo, al código y a los datos. Un informe cuyas cifras se copiaron a mano desde una consola hace tres meses no es trazable, aunque todas sean correctas, porque nadie puede comprobarlo.

**Matriz de afirmaciones.** Es una tabla en que cada frase del resumen y de las conclusiones tiene su fila, con la evidencia que la sostiene, su tipo, su fuerza y su principal rival no excluido. Su gracia es que obliga a mirar frase por frase. Una sección genérica de «limitaciones» al final, en cambio, no te dice qué afirmación queda afectada por qué límite.

**Escalera de inferencia.** Es una manera de ordenar una afirmación según cuánto se aleja de lo observado. El primer peldaño es lo que dice la fuente; después, lo que se mide, lo que se asocia, lo que se predice, lo que se atribuye causalmente y, arriba, lo que se generaliza. Cada peldaño exige un tipo de evidencia adicional. Pasar de «los pleitos registrados aumentan» a «la escasez genera violencia» sube tres peldaños en una sola frase, y es el tipo de salto que la escalera sirve para detectar.

**Análisis de fallo previo.** Consiste en imaginar que el proyecto ya fracasó y escribir por qué; Gary Klein lo difundió con el nombre de *premortem* (Klein, 2007). Es distinto de preguntarle a un amigo si «se ve bien»: aquí escribes, antes de la defensa, el informe lapidario que redactaría un evaluador informado, y preparas una respuesta a cada punto. Funciona porque es más fácil encontrar fallas cuando se te autoriza a darlas por seguras.

**Presupuesto de defensa.** Es repartir de antemano los veinte minutos de exposición entre sus partes, y tener lista una versión reducida. Sabes que lo tienes cuando puedes decir qué diapositiva debe estar en pantalla en el minuto 10 y qué omitirías si te quitaran cinco. Cuarenta diapositivas y la esperanza de ir rápido no son un presupuesto.

**Declaración de contribuciones.** Dice quién hizo qué en el trabajo, incluidas tareas como codificar, programar, revisar y conseguir fuentes; taxonomías como CRediT ofrecen un vocabulario estándar (Brand et al., 2015). Toda persona y toda herramienta que produjo contenido material del trabajo figura con su función. Agradecer «al equipo» a quien codificó entera la variable de resultado no cuenta como declaración.

## 📖 Desarrollo

### Qué es una contribución

Antes de ensamblar conviene contestar una pregunta de fondo: ¿qué aporta esto? En cliodinámica hay al menos cinco respuestas respetables, y tu capstone necesita elegir una.

Puede aportar **un dato**: una serie que no existía, construida y documentada de modo que otros la usen. Puede aportar **una prueba**: una hipótesis conocida contrastada por primera vez en una región o con un diseño más exigente. Puede aportar **un nulo**: la demostración de que, con estos datos y esta potencia, una relación que se daba por supuesta no aparece. Puede aportar **una corrección**: la réplica que muestra que un resultado dependía de una decisión. O puede aportar **un límite**: la demostración de que cierta pregunta no puede contestarse con las fuentes disponibles, con la indicación de cuáles harían falta.

Wayne Booth, Gregory Colomb y Joseph Williams proponen, en un manual que sigue siendo de lo mejor sobre el oficio, formular la investigación en tres movimientos: estoy estudiando tal tema, porque quiero averiguar tal cosa, para que mi lector entienda tal otra (Booth et al., 2008). La tercera cláusula es la contribución. Si no puedes escribirla en una frase, el problema no se arregla con diapositivas. Umberto Eco daba hace medio siglo un consejo convergente a quien escribía su tesis: acotar el tema hasta poder dominarlo, porque sobre un objeto modesto se puede hacer un trabajo científico y sobre uno inabarcable, no (Eco, 1977).

Peter Turchin presentó la cliodinámica a un público general con la tesis de que la historia podía tener teorías que se contrastan con datos (Turchin, 2008). Un capstone del programa es una instancia minúscula de esa apuesta: una afirmación sobre el pasado que podría haber salido mal.

### Ensamblar el informe

La estructura recomendada tiene ocho partes y unas treinta páginas, apéndices aparte:

1. **Resumen** de 250 palabras, con pregunta, diseño, resultado con su incertidumbre y alcance.
2. **Pregunta y antecedentes**, desde [C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md): el problema, la matriz de evidencia en versión breve, hipótesis y rivales.
3. **Fuentes y datos**, desde [C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md): procedencia, construcción, faltantes, acuerdo entre codificadores.
4. **Diseño**, desde el protocolo: análisis principal, criterios y desviaciones.
5. **Resultados**, desde [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md): contendientes, desempeño, intervalos, predicciones auxiliares.
6. **Robustez**, desde [C071](../B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md): curva de especificaciones y resultado de la réplica.
7. **Discusión**: interpretación histórica, rivales no excluidos, qué se haría después.
8. **Alcance y ética**: qué no autoriza a concluir, a quién podría afectar, qué se devuelve.

La página para público general de [C070](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md) va como anexo. El paquete de replicación va como depósito aparte, enlazado.

```mermaid
flowchart TD
    A[C067 Protocolo fechado] --> F[Informe único]
    B[C068 Dataset congelado] --> F
    C[C069 Torneo de modelos] --> F
    D[C070 Página pública] --> F
    E[C071 Réplica y respuesta] --> F
    F --> G[Matriz de afirmaciones]
    G --> H{"¿Alguna frase supera su evidencia?"}
    H -->|Sí| I[Bajar la frase o añadir análisis declarado]
    I --> G
    H -->|No| J[Verificación automática de cifras]
    J --> K["Análisis de fallo previo y ensayo"]
    K --> L[Defensa oral de 20 minutos]
    L --> M[Versión final con correcciones de la comisión]
```

### La matriz de afirmaciones

Antes de dar por terminado el texto, se extraen del resumen y de las conclusiones todas las frases que afirman algo sobre el mundo y se ponen en una tabla con cinco columnas: **la frase**, **el peldaño** de la escalera de inferencia en que está, **la evidencia** que la sostiene con su ubicación, **la fuerza** (firme, parcial o débil, con razón) y **el rival principal no excluido**.

El ejercicio produce casi siempre tres descubrimientos. Hay frases cuyo peldaño es más alto que su evidencia: causales sostenidas por asociaciones. Hay frases sin fila de evidencia, heredadas de un borrador anterior o de la literatura. Y hay un resultado sólido y modesto escondido en la página 19 que debería estar en el resumen. La corrección es mecánica: bajar las primeras, borrar o citar las segundas, subir el tercero.

### Verificar las cifras

Una fracción sorprendente de los errores de una tesis es de copia: el análisis cambió en marzo y el resumen conserva el número de enero. La solución es que ninguna cifra del texto se escriba a mano sin comprobarse. En su forma mínima, un script produce un archivo con los resultados citados y otro verifica que el texto los contenga. Geir Kjetil Sandve y colaboradores formularon diez reglas breves para investigación computacional reproducible que incluyen registrar cómo se produjo cada resultado (Sandve et al., 2013), y Greg Wilson y colaboradores ofrecen un estándar de prácticas suficientes, alcanzable por una persona sin formación en ingeniería de software (Wilson et al., 2017). Ambos artículos caben en una tarde.

### El análisis de fallo previo

Una semana antes de la defensa, dedica una hora a lo siguiente. Imagina que estás leyendo el acta: reprobaste. Escribe, en primera persona del evaluador, el párrafo que lo justifica. Después escribe otros cuatro, cada uno con una causa distinta. Para orientarte, recorre los cinco lugares donde se rompe este tipo de trabajo:

- **Medición**: la variable registra la atención del archivo y no el fenómeno.
- **Selección**: los casos con fuentes no son como los casos sin fuentes.
- **Dirección**: el resultado puede causar la exposición.
- **Escala**: la conclusión está formulada para una población mayor que la estudiada.
- **Fragilidad**: el hallazgo depende de un caso, un año o un umbral.

Para cada párrafo, prepara una respuesta de cuarenta segundos con la estructura de Camila: qué está establecido, qué no, qué lo distinguiría. Y para el más dañino, decide si hay un análisis de una tarde que lo conteste. Si lo hay, hazlo, e infórmalo como posterior.

### Veinte minutos

La defensa oral tiene un presupuesto. Una distribución que funciona:

| Minutos | Contenido | Diapositivas |
|---|---|---|
| 0-2 | Pregunta y por qué importa, con un caso concreto | 2 |
| 2-5 | Hipótesis, rival principal y qué habría contado en contra | 2 |
| 5-9 | Fuentes y datos, con una imagen de una fuente real | 3 |
| 9-15 | Resultado principal, comparación con rivales e incertidumbre | 4 |
| 15-18 | Qué no se puede concluir y por qué | 2 |
| 18-20 | Qué se sabe ahora que no se sabía antes | 1 |

Tres consejos sobre esa tabla. **El resultado se dice en el primer minuto**, aunque se muestre en el noveno: la comisión escucha mejor sabiendo hacia dónde va. **Cada gráfico se explica antes de interpretarse**: qué hay en cada eje, qué es un punto, y solo después qué se ve. **Los límites no van al final de una carrera contra el reloj**: tienen tres minutos asignados, porque es allí donde la comisión decide cuánto confiar en el resto.

Ten preparada la versión de doce minutos. Las defensas empiezan tarde.

### Cómo se contestan preguntas

Casi toda pregunta cae en una de cuatro clases, y cada una tiene su respuesta adecuada. A la **pregunta de aclaración** se contesta corto y con el dato. A la **pregunta por algo que analizaste** se contesta con la diapositiva de respaldo; conviene tener diez después de la última. A la **pregunta por algo que no analizaste** se contesta diciéndolo, seguido de qué esperarías encontrar y cómo se averiguaría. Y a la **objeción que tiene razón** se contesta concediéndola con precisión: qué frase del trabajo cambia y cuál no.

Dos técnicas menores ayudan. Repetir la pregunta con tus palabras antes de contestar da tiempo y evita contestar otra. Y ante una pregunta doble o triple, anotar las partes en un papel y contestarlas en orden.

Lo único que no tiene arreglo es inventar. Una cifra improvisada bajo presión, una fuente que «creo que dice eso», un análisis que «hicimos y daba lo mismo» y que no se hizo. «No lo sé» es siempre una respuesta disponible.

### Después de la defensa

La comisión pedirá cambios. Se registran en una tabla —petición, decisión, ubicación del cambio— igual que la respuesta a un replicador. Se congela la versión final, se deposita el paquete, se completa la declaración de contribuciones, incluido el uso de asistentes automatizados en redacción, código o codificación de fuentes con la verificación humana que se les aplicó ([C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md)), y se devuelve el trabajo a los archivos y comunidades que corresponda.

Y queda una última decisión, opcional y recomendable: elegir una afirmación de tu trabajo que implique algo comprobable en los próximos años, escribirla con probabilidad y criterio de resolución como en [C070](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md), fecharla y guardarla. Es la manera más barata de seguir aprendiendo de una investigación terminada.

## 🧮 Ejemplo trabajado

![El resumen del capstone anotado frase por frase según la evidencia que sostiene cada una](../../assets/diagramas/clases/C072-ejemplo.svg)

Auditemos el resumen del capstone de Camila, **ficticio**, antes y después de pasarlo por la matriz. Todas las cifras son inventadas.

**Paso 1. El resumen original.**

> Este trabajo demuestra que la escasez hídrica generó un aumento de la conflictividad rural en el valle entre 1900 y 1950. A partir de 412 expedientes, se muestra que los conflictos aumentan un 40 % en años secos. El modelo predice exitosamente la conflictividad. Los resultados sugieren que el cambio climático producirá mayor conflicto por el agua en Chile.

**Paso 2. Extraer las afirmaciones.** Hay cuatro: A1, la escasez generó un aumento del conflicto; A2, los conflictos aumentan 40 % en años secos; A3, el modelo predice exitosamente; A4, el cambio climático producirá más conflicto en Chile.

**Paso 3. Llenar la matriz.**

| | Peldaño | Evidencia disponible | Fuerza | Rival no excluido |
|---|---|---|---|---|
| A1 | Atribución causal | Asociación temporal en un valle | Débil para lo causal | Judicialización diferencial |
| A2 | Medición y asociación | 412 expedientes; tasa anual de 7,0 en años normales y 9,8 en secos | Firme para *pleitos registrados*; intervalo de 15 % a 68 % | Cambios en la conservación de expedientes |
| A3 | Predicción | Habilidad de 6 % sobre persistencia fuera de muestra, intervalo de −3 % a 14 % | Débil | El desempeño es compatible con ninguna mejora |
| A4 | Generalización y proyección | Ninguna | Sin sustento | Otros valles, otras instituciones, otro siglo |

**Paso 4. Comprobar la aritmética de A2.** De 7,0 a 9,8 pleitos por año el aumento es $(9{,}8-7{,}0)/7{,}0=0{,}40$: la cifra es correcta. El intervalo, que iba de 15 % a 68 %, no estaba en el resumen.

**Paso 5. Decidir fila por fila.** A1 baja dos peldaños, a asociación. A2 se mantiene, con el objeto correcto («pleitos registrados») y su intervalo. A3 se reescribe como lo que es, un resultado no concluyente. A4 se elimina del resumen; puede aparecer en la discusión como pregunta para investigación futura.

**Paso 6. Buscar lo que estaba escondido.** En la página 22 del informe hay un resultado que Camila trataba como secundario: en años secos cambia la composición de los pleitos, y los que enfrentan a comuneros con grandes propietarios pasan del 18 % al 34 %. Estaba preespecificado en el protocolo como predicción auxiliar de su hipótesis frente al rival de judicialización general. Es, probablemente, su mejor contribución. Sube al resumen.

**Paso 7. El resumen auditado.**

> Este trabajo examina 412 expedientes por aguas de riego de un valle entre 1900 y 1950. En años secos se registran un 40 % más de pleitos que en años normales (intervalo de 15 % a 68 %), y la proporción de pleitos entre comuneros y grandes propietarios pasa de 18 % a 34 %, como anticipaba el protocolo. Incorporar información de sequía no mejora de manera distinguible la predicción anual respecto de un modelo de persistencia. Con esta fuente no es posible separar un aumento del conflicto de un aumento de su judicialización; se identifica en las actas de asociaciones de canalistas la documentación que permitiría hacerlo.

**Paso 8. Comparar.** El segundo resumen es unas líneas más largo, no contiene la palabra «demuestra» y hace menos afirmaciones. Es mucho más difícil de atacar en una defensa, y es más interesante: un lector sale sabiendo una cosa nueva sobre ese valle y sabiendo cuál es la siguiente pregunta.

## 💻 Práctica en código

El programa es un verificador mínimo de entrega. Recibe los resultados calculados, el texto de un resumen y una lista de términos que exigen revisión, y comprueba tres cosas: que las cifras citadas existan entre los resultados, que no haya cifras huérfanas y que las palabras de fuerza causal estén localizadas. Textos y cifras **ficticios**, solo biblioteca estándar.

```python
import re

resultados = {                      # en un proyecto real, esto lo escribe el script de analisis
    "expedientes": 412,
    "aumento_pct": 40,
    "ic_bajo_pct": 15,
    "ic_alto_pct": 68,
    "comuneros_normal_pct": 18,
    "comuneros_seco_pct": 34,
}

resumenes = {
    "borrador": """Este trabajo demuestra que la escasez genero un aumento de la
conflictividad. A partir de 421 expedientes, los conflictos aumentan un 40 % en anios secos.
El modelo predice exitosamente la conflictividad.""",
    "auditado": """Se examinan 412 expedientes. En anios secos se registran un 40 % mas de
pleitos (intervalo de 15 % a 68 %) y la proporcion de pleitos entre comuneros y grandes
propietarios pasa de 18 % a 34 %. No se distingue mejora predictiva respecto de persistencia.""",
}

FUERTES = ("demuestra", "prueba que", "genero", "causa", "produce", "producira",
           "exitosamente", "sin duda")

def cifras(texto):
    return [int(x) for x in re.findall(r"(?<![\d,.])\d+(?![\d,.])", texto)]

def auditar(texto):
    informe = []
    citadas = cifras(texto)
    validas = set(resultados.values())
    for c in citadas:
        if c not in validas:
            cercanas = [k for k, v in resultados.items()
                        if sorted(str(v)) == sorted(str(c))]
            pista = f" (tiene los mismos digitos que '{cercanas[0]}')" if cercanas else ""
            informe.append(f"cifra {c} no figura en los resultados{pista}")
    bajo = texto.lower()
    for termino in FUERTES:
        if re.search(r"\b" + re.escape(termino) + r"\b", bajo):
            informe.append(f"revisar peldanio de inferencia: '{termino}'")
    if "%" in texto and "intervalo" not in bajo:
        informe.append("hay porcentajes de resultado y ningun intervalo")
    sin_usar = [k for k, v in resultados.items() if v not in citadas]
    return informe, sin_usar

for nombre, texto in resumenes.items():
    informe, sin_usar = auditar(texto)
    print(f"== {nombre}: {len(informe)} observaciones")
    for linea in informe:
        print("   -", linea)
    print("   resultados calculados y no citados:", ", ".join(sin_usar) or "ninguno")
```

Sobre el borrador, el verificador debe encontrar un 421 que era 412, varias palabras que afirman más de lo que un diseño observacional sostiene y la ausencia de intervalo; además lista resultados calculados que el resumen no usa, entre ellos el hallazgo sobre comuneros. Sobre el texto auditado no debe encontrar nada. El programa es deliberadamente simple: la lista de términos produce falsos positivos y no entiende negaciones. Su función es obligarte a mirar cada uno.

Extensiones. Primera: haz que lea los resultados desde el archivo JSON que produce tu análisis de [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) y el texto desde tu informe. Segunda: admite decimales con coma, tolerando el redondeo declarado. Tercera: añade una comprobación de que la huella del dataset citada en el informe coincide con la del dataset congelado en [C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md).

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es que separar las afirmaciones preespecificadas de las posteriores, trazar las cifras y disponer del código permite detectar errores que de otro modo pasan a la versión final; las clases anteriores del bloque reunieron los casos y la evidencia.

Que las listas de verificación, el análisis de fallo previo y el ensayo adversarial mejoran las entregas complejas es muy razonable, con argumentos sólidos y mucha experiencia profesional detrás; sobre tesis de historia cuantitativa, en cambio, casi no hay evidencia controlada.

Se discute qué debe contar como contribución suficiente en un posgrado. La valoración de los resultados nulos, de los datasets y de las réplicas varía mucho entre departamentos y disciplinas, y el estudiante hace bien en conocer los criterios de su institución antes de diseñar. Este programa toma posición: se evalúan igual que los hallazgos positivos.

Lo más débil es inferir un buen resultado a partir de una buena defensa. La fluidez oral, la seguridad y la calidad de las diapositivas se relacionan solo imperfectamente con la solidez del trabajo, y por eso una comisión debería mirar el paquete además de escuchar. Y un capstone aprobado no establece la verdad de sus conclusiones: establece que una persona hizo una investigación competente y la expuso a crítica. El estado de la afirmación sustantiva seguirá cambiando con réplicas, fuentes nuevas y mejores argumentos.

## 🌎 Desde Chile y América Latina

Un capstone cliodinámico hecho en Chile o en la región se defiende ante al menos tres públicos con exigencias distintas, y cada uno hace preguntas de otro tipo.

El primero es el de **los historiadores del caso**. Sus preguntas serán sobre fuentes, categorías y contexto, y serán con frecuencia las mejores. Preguntarán qué era exactamente un «comunero» en ese valle y en esa década, por qué el corte es 1950, qué historiografía regional no está citada. Llevar a la defensa la imagen de un expediente y poder leer en voz alta tres líneas de él comunica más sobre la seriedad del trabajo que cualquier tabla. Y conviene haber leído a quienes trabajaron ese archivo antes.

El segundo es el de **los metodólogos**. Preguntarán por identificación, potencia y fugas. Con ellos la mejor defensa es la modestia precisa: decir qué peldaño de la escalera se alcanzó y no defender ninguno más arriba. Las series de referencia para contextualizar cifras nacionales, como la compilación de Díaz, Lüders y Wagner (Díaz et al., 2016), ayudan a contestar preguntas de magnitud.

El tercero es el de **quienes viven con el tema**. Aguas, tierra, minería, represión, pueblos originarios: muchas preguntas cliodinámicas interesantes en la región se refieren a conflictos abiertos. Es posible que en la sala, o después en la comunidad, haya personas para quienes el expediente número 214 es su abuelo. Las preguntas pertinentes pasan a ser quién se beneficia del trabajo, qué se devuelve, qué se anonimiza y cómo podría usarse una conclusión en un litigio en curso. Los criterios de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md) y [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) se defienden con la misma seriedad que la validación cruzada.

Hay, por último, una recomendación de oficio para quien trabaja en universidades con pocos recursos. Un capstone que deja **un dataset regional limpio, documentado y depositado** puede ser la contribución más duradera posible: el modelo se discutirá unos años y la serie de pleitos de agua de ese valle la seguirán usando personas que todavía no empiezan a estudiar. Si tienes que elegir dónde poner el último mes, considera ponerlo allí.

## 🛠️ Taller y ejercicios

**Taller: ensayo general.** Escribe seis preguntas en tarjetas: dos como las haría quien mejor conoce la historia de tu caso, dos como las haría alguien que desconfía de tu método y dos como las haría una persona de la localidad o comunidad de la que habla tu trabajo. Grábate dando la defensa completa de veinte minutos, sin detenerte. Después saca las tarjetas de a una, al azar, y contesta en voz alta, todavía grabando. Mira la grabación con tu matriz de afirmaciones al lado y marca cada momento en que dijiste algo más fuerte que lo que la matriz permite, y cada pregunta a la que respondiste negando o derrumbándote. Reescribe esas respuestas y repite con esas. **Entregable del bloque, pieza 6 y final:** informe completo, paquete de datos y código depositado, matriz de afirmaciones, registro de cambios posteriores al ensayo y defensa oral de 20 minutos. Si lo haces con otras personas, repárteles los tres papeles y pídeles que traigan sus propias preguntas.

**Ejercicio 1 (básico).** Sitúa cada frase en la escalera de inferencia: (a) «El libro de cargo registra 3.210 pesos por alcabalas en 1788»; (b) «Los años de malas cosechas tienen más motines registrados»; (c) «Las malas cosechas provocaron los motines»; (d) «La escasez produce rebelión en las sociedades agrarias».

<details>
<summary>Solución</summary>

(a) Lo que dice la fuente. (b) Asociación entre variables medidas, con la salvedad de que la segunda es registro. (c) Atribución causal en un caso: exige diseño o argumento que excluya causa común, causalidad inversa y registro diferencial. (d) Generalización causal: exige además evidencia en otras sociedades y períodos, incluidos casos de escasez sin rebelión.

</details>

**Ejercicio 2 (básico-intermedio).** Reescribe esta conclusión para que no supere su evidencia, sabiendo que el diseño fue una comparación antes y después en dos provincias: «Queda demostrado que la llegada del ferrocarril redujo la conflictividad campesina en Chile».

<details>
<summary>Solución</summary>

Una versión: «En las dos provincias estudiadas, los conflictos campesinos registrados fueron menos frecuentes en la década posterior a la llegada del ferrocarril que en la anterior. El diseño no permite separar el efecto del ferrocarril de otros cambios simultáneos, como la expansión de la presencia policial, ni extender el resultado a otras provincias». Cambian el objeto (registrados), el verbo (fueron menos frecuentes en lugar de redujo) y el alcance (dos provincias en lugar de Chile).

</details>

**Ejercicio 3 (intermedio).** Te quedan doce minutos en lugar de veinte porque la sesión empezó tarde. Con la tabla de presupuesto del desarrollo, propón la versión reducida y justifica qué no recortarías.

<details>
<summary>Solución</summary>

Una distribución: minuto y medio para pregunta y resultado anunciado; minuto y medio para hipótesis y rival; dos minutos para fuentes, con una sola imagen; cuatro minutos para el resultado principal con su intervalo, en dos diapositivas; dos minutos para lo que no se puede concluir; un minuto para el cierre. Se recortan antecedentes, detalles de construcción y análisis secundarios, que pasan a diapositivas de respaldo. No se recortan la incertidumbre del resultado ni los límites, porque sin ellos la versión corta afirma más que la larga.

</details>

**Ejercicio 4 (intermedio-avanzado).** Escribe la respuesta oral, de no más de cien palabras, a esta objeción: «Su curva de especificaciones muestra que el efecto pasa de 1 a 11 puntos según el umbral. ¿No significa eso que usted no ha encontrado nada?».

<details>
<summary>Solución</summary>

Una respuesta: «Significa que no he encontrado una magnitud única, y por eso no la informo en el resumen. Sí encontré dos cosas: el signo es positivo en todas las especificaciones que declaré antes de correrlas, y la magnitud crece con la severidad de la caída, que es lo que predice el mecanismo de impago a la guarnición. Esa segunda observación podría también deberse a que las caídas extremas coinciden con guerras. Para distinguirlo separaría los años de guerra, cosa que no hice y que añadiría como trabajo pendiente». Concede, delimita, nombra un rival y propone la prueba.

</details>

**Ejercicio 5 (avanzado).** Haz el análisis de fallo previo del proyecto conductor (caídas fiscales y golpes, ocho repúblicas, 1870-1960): escribe una objeción por cada uno de los cinco lugares de ruptura e indica, para cada una, si existe un análisis de una tarde que la conteste.

<details>
<summary>Solución</summary>

Medición: los años de crisis tienen cuentas peores, y la caída puede ser de registro; en una tarde se puede cruzar la marca de cuentas provisorias con la exposición. Selección: los ocho países se eligieron por tener series fiscales, que correlaciona con capacidad estatal; no se resuelve en una tarde, se declara y se describe a los excluidos. Dirección: conspiraciones en curso pueden hundir la recaudación antes del golpe; con datos anuales no se resuelve, pero puede excluirse de la exposición el año inmediatamente anterior como sensibilidad, en una tarde. Escala: hablar de América Latina desde ocho repúblicas sudamericanas o mayores; se corrige la redacción en minutos. Fragilidad: un país con muchos golpes puede sostener todo; dejar un país fuera por vez toma una tarde o menos con el código de [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md).

</details>

## ⚠️ Errores frecuentes

**Ensamblar por yuxtaposición.** Pegar los cinco entregables uno tras otro produce cien páginas con cinco introducciones. El informe tiene un argumento y las piezas se reescriben para servirlo.

**Redactar el resumen al final y deprisa.** Es la parte que más personas leerán y la que concentra las sobreafirmaciones. Pásalo por la matriz, frase por frase.

**Dedicar la defensa a mostrar cuánto trabajaste.** La comisión evalúa qué se puede concluir. Los cuatro meses de archivo se notan en la calidad de la tercera respuesta, sin necesidad de contarlos.

**Esconder el resultado nulo bajo resultados secundarios.** Si el análisis principal no encontró la relación, ese es el hallazgo y va primero. Rodearlo de exploraciones favorables deshace el valor del protocolo.

**Improvisar datos en la ronda de preguntas.** Ninguna cifra de memoria que no puedas respaldar. Di que la buscas y envíala después.

**Dar por terminada la responsabilidad con la nota.** El trabajo depositado seguirá circulando. Mantén una dirección de contacto, responde a quien encuentre errores y corrige en público.

## ✅ Autoevaluación y rúbrica

La comisión sale a deliberar y tú te quedas solo en la sala. Antes de que llegue ese día, comprueba por escrito que podrías contestar con calma a esto:

1. ¿Cuál es, en una frase, la contribución de tu trabajo y de cuál de los cinco tipos es?
2. Elige una cifra de tu resumen: ¿cuántos minutos te toma llegar de ella a los datos?
3. ¿Qué frase de tus conclusiones está en el peldaño más alto de la escalera, y qué la sostiene?
4. ¿Cuál es la objeción más dañina que se te ocurre y cuál es tu respuesta de cuarenta segundos?
5. ¿Qué dirías si la comisión te pregunta qué resultado te habría hecho abandonar tu hipótesis?
6. ¿Qué devuelves, a quién y en qué formato?

El capstone se evalúa con esta rúbrica. La dirección del resultado, positiva o nula, no es un criterio.

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Pregunta y diseño | 15 % | Pregunta abierta, sin rival | Protocolo cumplido o desviaciones declaradas | Diseño que podía refutar la hipótesis con claridad |
| Fuentes y datos | 20 % | Origen incierto | Linaje, diccionario y faltantes tratados | Dataset reutilizable por terceros |
| Análisis | 20 % | Modelo sin línea de base | Rivales, validación e intervalos | Predicción auxiliar discriminante |
| Reproducibilidad | 15 % | No corre | Paquete que un tercero ejecuta | Cifras del texto verificadas por código |
| Alcance y ética | 10 % | Sobreafirma | Conclusiones acordes a la evidencia | Límites de uso y devolución planificada |
| Defensa oral | 20 % | Lee o excede el tiempo | 20 minutos claros y respuestas pertinentes | Convierte una objeción fuerte en un diseño mejor |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Pegar los entregables uno tras otro no hace un informe; hay que reescribirlos al servicio de un argumento.
> - Cada afirmación debe poder seguirse hacia atrás: análisis, dato, fuente.
> - Una matriz de afirmaciones es una tabla que pone cada frase fuerte junto a su evidencia y su rival pendiente.
> - Si no encontraste la relación que buscabas, ese es el hallazgo y va primero.
> - En la defensa se evalúa qué se puede concluir, no cuánto trabajaste.
>
> **Si te quedas con una sola idea:** ninguna frase de tu informe debería ser más fuerte que la evidencia que la sostiene.
>
> 💡 **Tip:** Elige una cifra de tu resumen y cronometra cuánto te demoras en llegar hasta su fuente.
>
> 💡 **Tip:** Para ensayar la defensa, pídele a alguien que solo te pregunte «¿y cómo sabes eso?».
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Booth, W. C., Colomb, G. G., Williams, J. M. (2008). *The Craft of Research*. University of Chicago Press. — Manual sobre pregunta, argumento y escritura de investigación. Leer la parte sobre afirmaciones y evidencia antes de ensamblar.
- Eco, U. (1977). *Come si fa una tesi di laurea*. Bompiani. — Clásico sobre hacer una tesis, con traducción al castellano. Leer el capítulo sobre elección y acotación del tema.
- Klein, G. (2007). *Performing a project premortem*. Harvard Business Review. — Origen de la difusión del análisis de fallo previo. Dos páginas.
- Sandve, G. K., Nekrutenko, A., Taylor, J., Hovig, E. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology. — Diez reglas aplicables a cualquier capstone. Usar como lista de verificación.
- Wilson, G., Bryan, J., Cranston, K., et al. (2017). *Good enough practices in scientific computing*. PLoS Computational Biology. — Prácticas alcanzables de datos, código y colaboración. Leer antes de depositar el paquete.
- Brand, A., Allen, L., Altman, M., Hlava, M., Scott, J. (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. — Presentación de la taxonomía de contribuciones CRediT. Consultar para la declaración.
- Turchin, P. (2008). *Arise 'cliodynamics'*. Nature. — Manifiesto breve del campo. Releerlo al final del programa, preguntando qué parte de la promesa sostiene tu propio trabajo.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Referencia para contextualizar magnitudes chilenas. Citar cuadro y página.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C071 · Replicación crítica y publicación](../B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C095 · Herencia cultural y modelos de transmisión →](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
