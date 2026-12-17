<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C070 · Escenarios, incertidumbre y comunicación](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C072 · Capstone: investigación cliodinámica →](../B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
<!-- /nav -->

# C071 · Replicación crítica y publicación

> **Bloque:** [B12 · Investigación y proyecto integrador](README.md) · **Nivel:** Aplicado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — hay evidencia sistemática de que una fracción apreciable de resultados publicados en ciencias sociales no se replica y de que los materiales abiertos facilitan detectar errores; la evidencia específica sobre investigación histórica cuantitativa es más fragmentaria.

![Los mismos datos entregados a 29 equipos: veinte encuentran un efecto y nueve no](../../assets/diagramas/clases/C071.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la prueba antes de publicar: que otra persona, sin tu ayuda, intente obtener lo que dices haber obtenido. Vas a estar en los dos lados, preparando tu trabajo para que funcione en un computador ajeno y revisando el trabajo de otro con criterio y con respeto.
>
> **Piénsalo así.** Es como dejarle instrucciones a quien va a cuidar tu gato mientras viajas. Para ti todo es obvio, hasta que te llaman porque nadie sabía que la comida está en otro mueble. Los pasos que tienes en la cabeza no existen para el resto.
>
> **Al terminar vas a poder** armar un paquete que otra persona pueda ejecutar, rehacer un análisis ajeno y escribir un informe que diga con precisión qué falló, si algo falló.
<!-- /intro -->

## 🏛️ Caso de apertura

Raphael Silberzahn, Eric Uhlmann y un grupo grande de colegas hicieron un experimento sobre los propios investigadores. Entregaron **el mismo conjunto de datos y la misma pregunta** a 29 equipos independientes. La pregunta era sencilla de enunciar: ¿los árbitros de fútbol sacan más tarjetas rojas a jugadores de piel oscura que a jugadores de piel clara? Los datos cubrían jugadores de ligas europeas y sus interacciones con árbitros.

Los equipos eligieron modelos distintos, covariables distintas y maneras distintas de tratar la dependencia entre observaciones. Los resultados publicados muestran la consecuencia: las razones de probabilidades estimadas fueron desde **0,89 hasta 2,93**. Veinte equipos encontraron un efecto positivo estadísticamente significativo y nueve no. Las diferencias no se explicaban bien por la experiencia de los analistas ni por sus expectativas previas, y la revisión por pares entre equipos no las eliminó (Silberzahn et al., 2018).

Piensa en qué habría ocurrido en el curso normal de las cosas. Uno de esos equipos, cualquiera, habría escrito el artículo. Si le tocaba estar en un extremo, tendríamos en la literatura «los árbitros triplican las tarjetas contra jugadores de piel oscura» o «no hay evidencia de sesgo arbitral». Ambos textos habrían sido honestos. Ambos habrían tenido código que corre. **Una reproducción computacional perfecta de cualquiera de los dos habría tenido éxito y no habría revelado nada del problema.**

El caso ordena la clase. Hay una pregunta barata —¿salen los números?— y una cara —¿depende la conclusión de decisiones que otra persona razonable tomaría distinto?—. Antes de seguir, anota tres decisiones de tu propio proyecto en las que un colega competente podría haber hecho otra cosa. Esas tres serán las primeras variaciones que le pidas a tu replicador.

## 🎯 Propósito

Lo inquietante del caso es que no hay villano. Ninguno de los 29 equipos hizo trampa y cualquiera habría pasado la revisión que solemos pedir: entregar el código y comprobar que da lo que dice dar. Por eso, antes de publicar, a tu trabajo hay que hacerle dos preguntas distintas. La primera es barata: ¿salen los números? La segunda es cara: ¿seguirías concluyendo lo mismo si hubieras tomado otra de las decisiones razonables que tenías a mano?

Hasta aquí todo tu proyecto ha pasado por una sola cabeza, la tuya, que sabe en qué orden correr los archivos, qué fila era rara y por qué se excluyó aquel país. Esta clase saca ese conocimiento de tu cabeza. Como autora o autor vas a preparar un paquete que funcione en un computador ajeno sin que estés al lado. Como replicador vas a aprender a no mezclar cuatro situaciones: que el código no corra, que corra y dé otros números, que dé los mismos números pero la conclusión cuelgue de una decisión frágil y que la conclusión sobreviva. Cada una exige un informe y una respuesta diferentes.

El final es lo menos entrenado y lo que más vas a usar: qué se cambia en el texto cuando la réplica encuentra algo, cómo se le contesta a quien lo encontró y qué se hace si el error aparece después de publicar. [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) lo muestra a escala pública, con retractación incluida. Aquí lo practicas en casa, donde equivocarse todavía es barato.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** reproducción computacional, verificación, reanálisis de robustez y replicación con datos nuevos.
2. **Preparar** un paquete de replicación con datos, código, entorno, instrucciones y correspondencia entre salidas y afirmaciones.
3. **Ejecutar** una réplica ciega y registrar tiempos, fallos y discrepancias.
4. **Construir** una curva de especificaciones y leer qué parte de una conclusión depende de qué decisión.
5. **Interpretar** una replicación fallida sin inferir de ella fraude ni falsedad de la hipótesis.
6. **Redactar** un informe de replicación y una respuesta de autor.
7. **Planificar** la publicación: declaraciones, depósito, licencia, preimpresión y procedimiento de corrección.

**Prerrequisitos:** protocolo ([C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md)), dataset ([C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md)), modelos rivales ([C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md)), comunicación ([C070](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md)) y reproducibilidad de software ([C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md)). Muy recomendable: [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) y [C117](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md) como casos.

## 🧩 Conceptos clave

**Reproducción computacional.** Es obtener los mismos resultados partiendo de los mismos datos y el mismo código, y Roger Peng la propuso como estándar mínimo para la ciencia computacional cuando replicar todo el estudio sale demasiado caro (Peng, 2011). Lo que la hace valiosa es que la haga otra persona: un tercero ejecuta tu paquete y obtiene tablas y figuras idénticas, o iguales dentro de una tolerancia declarada. Que tú vuelvas a correr tu código en tu propio computador solo prueba que no cambió nada.

**Verificación.** Es comprobar que el procedimiento descrito es de verdad el que se ejecutó, y que no hay errores en la implementación. Se hace poniendo lado a lado el texto de métodos, el código y los datos, y siguiéndolos línea por línea en los puntos críticos. Es distinta de la reproducción, porque un paquete puede reproducir exactamente un resultado que sale de un error de indexación; reproducir y verificar responden preguntas diferentes.

**Reanálisis de robustez.** Es estimar la misma cantidad con los mismos datos, pero tomando otras decisiones igual de razonables que las del autor: otro umbral, otro horizonte, otra definición del evento. Para que cuente como robustez, la lista de variaciones se declara antes de correrlas y se informan todas. Buscar la única especificación en la que el efecto se desvanece e informar solo esa es lo contrario.

**Replicación con datos nuevos.** Es poner a prueba la misma hipótesis con una muestra distinta, reunida o construida de manera independiente, con el plan fijado antes de verla. Sumar cinco años a la misma serie no lo es, porque comparte casi toda su información con el original.

**Curva de especificaciones.** Es un gráfico que ordena las estimaciones obtenidas al combinar todas las decisiones analíticas razonables de un conjunto declarado, indicando qué decisión corresponde a cada punto; es pariente del análisis de multiverso (Steegen et al., 2016). Sirve porque te deja leer cuánto varía la respuesta y a qué decisiones se debe esa variación. Tres columnas de «controles adicionales» elegidas por el autor no hacen una curva.

**Corrección del registro.** Son los actos públicos con que se enmienda un resultado ya difundido: una versión nueva, una fe de erratas o una retractación. Lo que los distingue de un simple arreglo es que la versión anterior sigue localizable y la nueva dice qué cambió y por qué. Reemplazar en silencio un PDF en una página personal no es corregir el registro, es borrarlo.

## 📖 Desarrollo

### Qué sabemos sobre cuánto se replica

La referencia más conocida es el proyecto de la Open Science Collaboration, que intentó replicar 100 estudios publicados en revistas de psicología: 97 % de los originales había informado resultados significativos, y solo alrededor del 36 % de las replicaciones lo hizo, con tamaños de efecto en promedio cercanos a la mitad de los originales (Open Science Collaboration, 2015). Colin Camerer y colaboradores hicieron un ejercicio similar con 21 experimentos de ciencias sociales publicados en *Nature* y *Science* entre 2010 y 2015: 13 se replicaron en la misma dirección con resultado significativo (Camerer et al., 2018).

Esos números se refieren sobre todo a experimentos, donde es posible recolectar datos nuevos. La historia cuantitativa suele estar en otra situación: hay un solo siglo XIX. Sus formas disponibles de replicación son la reproducción, la verificación, el reanálisis, la reconstrucción independiente de variables desde las fuentes y el contraste en otra región o período. Los casos auditados en [B16](../B16-replicaciones-y-controversias/README.md) —dioses moralizantes en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md), orígenes coloniales del desarrollo en [C117](../B16-replicaciones-y-controversias/C117-origenes-coloniales-del-desarrollo.md)— muestran que esas formas pueden cambiar sustancialmente el estado de una afirmación.

### Vocabulario: qué cuenta como replicar

Las palabras «replicar», «reproducir» y «reanalizar» se usan de manera muy desordenada, y eso tiene consecuencias. Michael Clemens propuso distinguir con cuidado entre pruebas que reestiman sobre la misma población con las mismas especificaciones, que pueden establecer que el original contenía un error, y pruebas de robustez que cambian población o especificación, cuyo resultado distinto **no demuestra que el original estuviera mal hecho** (Clemens, 2017). Llamar «replicación fallida» a lo segundo atribuye un defecto donde puede haber solo un límite de generalidad.

Brian Nosek y Timothy Errington ofrecieron después una formulación que desplaza el foco: una replicación es un estudio cuyo resultado, cualquiera que sea, se consideraría diagnóstico de la afirmación original (Nosek y Errington, 2020). La pregunta útil pasa a ser qué habría aceptado el autor, antes de conocer el resultado, como prueba en contra. Es la misma pregunta del criterio de abandono de [C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md).

### El paquete

Un paquete de replicación mínimo tiene siete piezas:

1. Un archivo `LEEME` con el orden de ejecución, el tiempo esperado y la versión del lenguaje.
2. Los datos analíticos congelados, con su huella, o el procedimiento exacto para obtenerlos si no pueden redistribuirse.
3. El diccionario y la ficha de [C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md).
4. El código completo, desde la capa de transcripción o desde los datos congelados hasta cada tabla y figura, ejecutable con un comando.
5. La especificación del entorno: versiones de dependencias, semillas aleatorias.
6. Una **tabla de correspondencia** que diga qué archivo de salida sostiene qué frase del texto.
7. El protocolo fechado y su sección de desviaciones.

La pieza 6 es la que casi siempre falta y la que más tiempo ahorra. Garret Christensen, Jeremy Freese y Edward Miguel reúnen las prácticas de transparencia y reproducibilidad para ciencias sociales en un manual que sirve como referencia para todo lo anterior (Christensen et al., 2019).

La prueba de que el paquete funciona es simple: se copia a una carpeta nueva, en otro computador o en otra cuenta, y se sigue el `LEEME` al pie de la letra. Todo lo que haya que saber y no esté escrito es un defecto.

### El protocolo del replicador

```mermaid
flowchart TD
    A[Recibir paquete] --> B["Fijar por escrito qué contaría como éxito y qué variaciones se harán"]
    B --> C[Ejecutar sin contactar al autor]
    C --> D{"¿Corre?"}
    D -->|No| E["Registrar el fallo, pedir ayuda una vez y documentar"]
    E --> C
    D -->|Sí| F{"¿Coinciden los números?"}
    F -->|No| G[Localizar la discrepancia y clasificarla]
    F -->|Sí| H["Verificar: texto de métodos contra código"]
    G --> H
    H --> I[Correr la curva de especificaciones declarada]
    I --> J{"¿La conclusión se mantiene en la mayoría?"}
    J -->|Sí| K["Informe: resultado robusto en este conjunto"]
    J -->|No| L["Informe: conclusión condicionada a decisiones identificadas"]
    K --> M[Respuesta del autor]
    L --> M
    M --> N[Texto revisado y paquete actualizado]
```

Dos reglas de conducta acompañan al diagrama. La primera: **el replicador declara sus variaciones antes de correrlas**. También él dispone de un jardín de senderos, con el incentivo de encontrar algo. La segunda: **el informe se dirige al trabajo**. «La especificación depende de excluir 1891» es una observación; «los autores excluyeron 1891 porque les arruinaba el resultado» es una atribución de intenciones para la que el replicador casi nunca tiene evidencia.

### Clasificar discrepancias

Cuando los números no coinciden, la causa suele caer en una de cinco categorías, de menor a mayor consecuencia:

- **Entorno**: versiones distintas, orden de filas no determinista, semilla no fijada. Se corrige el paquete.
- **Transcripción al texto**: el código da 0,14 y el manuscrito dice 0,41. Se corrige el texto.
- **Descripción incompleta**: el código hace algo que los métodos no mencionan, como excluir observaciones. Se corrige el texto y se evalúa la decisión.
- **Error de implementación**: el código no hace lo que sus autores querían, como en la planilla de [C068](../B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md). Se corrige, se reestima y se revisan las conclusiones.
- **Error de concepto**: el código hace lo que se quería y lo que se quería no estima la cantidad que el texto dice estimar. Puede exigir reescribir el artículo.

### La curva de especificaciones

Para la pregunta cara, la herramienta es enumerar. Se listan las decisiones razonables —umbral de la exposición, horizonte, definición del evento, inclusión de cada período discutible—, se cruzan, se estima el parámetro en cada combinación y se ordenan los resultados. La lectura tiene tres partes: **qué rango** cubren las estimaciones, **qué fracción** tiene el signo de la conclusión y **qué decisión** separa las altas de las bajas.

La tercera suele ser la más valiosa. Si todas las estimaciones grandes comparten un umbral del 15 % y todas las pequeñas uno del 10 %, el debate deja de ser sobre la hipótesis en general y pasa a ser sobre qué es una crisis fiscal, que es una discusión sustantiva que un historiador puede tener con fuentes.

No toda combinación merece el mismo peso. Una especificación que todos consideran mala no debe entrar para engordar el denominador. El conjunto se argumenta.

### Cuánto replicar cuando el tiempo es poco

Un replicador rara vez dispone de semanas, y conviene saber ordenar el esfuerzo. Con dos horas, lo más rentable es ejecutar el paquete y comparar la tabla principal, porque detecta los fallos de entorno, las cifras mal copiadas y los pasos manuales. Con un día, se añade la verificación de los tres puntos donde se concentran los errores graves: la unión entre exposición y resultado, el manejo de los retardos temporales y el tratamiento de los valores faltantes. Basta elegir cinco filas al azar y reconstruirlas a mano desde la capa anterior para descubrir, con sorprendente frecuencia, un desplazamiento de un año o una categoría invertida.

Con una semana tiene sentido la curva de especificaciones completa. Y con un semestre se vuelve posible lo más caro y más informativo en historia: reconstruir la variable principal desde las fuentes, sin mirar la codificación original, para una submuestra sorteada. La comparación entre ambas codificaciones mide algo que ningún paquete de replicación contiene, a saber, cuánto del resultado vive en el juicio de quien leyó los documentos.

El informe debe decir a qué nivel se llegó. «Se reprodujo la tabla 2; no se revisó la construcción de la variable de resultado» es una frase valiosa, porque impide que un lector posterior tome una comprobación de dos horas por una auditoría del trabajo entero.

### Publicar

El texto publicable se arma con lo que ya existe. La estructura estándar —pregunta, datos, diseño, resultados, límites— recibe directamente los entregables del bloque. A ello se añaden declaraciones: disponibilidad de datos y código, con enlace a un depósito que asigne identificador persistente; licencia; contribución de cada autor; financiamiento y conflictos de interés; desviaciones del protocolo; y uso de herramientas automatizadas cuando la revista lo pida.

Tres decisiones de estrategia. **La preimpresión** permite recibir críticas antes de la versión definitiva y fija la fecha del trabajo; hay que comprobar la política de la revista de destino. **La elección de revista** incluye el idioma: un resultado sobre historia chilena puede necesitar dos textos, uno para la discusión internacional y otro para que lo lean quienes conocen el archivo. **El resultado nulo** se envía igual, con su intervalo y su cálculo de qué habría podido detectarse; existen revistas que lo aceptan y formatos de informe registrado en que la decisión editorial se toma sobre el diseño.

### Cuando el error aparece después

Aparecerá. La secuencia razonable es: confirmar el error y su alcance con el código; avisar a coautores; avisar a la revista o al depósito; publicar la corrección con los números anteriores y los nuevos; y agradecer por escrito a quien lo encontró. Si la conclusión principal se sostiene, basta una fe de erratas o una versión nueva. Si no se sostiene, corresponde la retractación.

Lo que decide cómo se vive ese proceso es, en buena medida, lo hecho antes. Con protocolo, linaje, paquete y desviaciones registradas, un error es un evento técnico. Sin ellos, cada error abre la sospecha sobre todo lo demás. Gary King argumentó hace tres décadas que la disponibilidad de materiales para replicar debía ser norma en ciencia política precisamente porque protege la acumulación de conocimiento (King, 1995).

## 🧮 Ejemplo trabajado

![Mediana y rango de la estimación de Valentina bajo distintos umbrales y exclusiones, con la cifra del resumen marcada](../../assets/diagramas/clases/C071-ejemplo.svg)

Diego replica el proyecto de Valentina, de [C069](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md). Ambos son **ficticios**, como todas las cifras. El manuscrito afirma: «una caída fiscal de 15 % o más se asocia con un aumento de 9 puntos porcentuales en la probabilidad de golpe en los dos años siguientes».

**Paso 1. Declaración previa.** Diego escribe antes de abrir nada: consideraré reproducido el resultado si obtengo entre 8,9 y 9,1 puntos. Haré después doce variaciones: tres umbrales (10, 15 y 20 %), dos horizontes (uno y dos años) y dos definiciones de golpe (intentados o consumados; solo consumados).

**Paso 2. Primera ejecución.** El código falla porque lee un archivo desde una ruta del computador de Valentina. Corrige la ruta, lo registra: 25 minutos, categoría *entorno*.

**Paso 3. Segunda ejecución.** El código corre y da **6,2 puntos**. No coincide.

**Paso 4. Localizar.** Comparando tablas intermedias, Diego ve que su muestra tiene 728 filas y la del manuscrito informa 703. En el historial encuentra que Valentina eliminó a mano, en una sesión interactiva, 25 países-año marcados como «cuentas provisorias». La exclusión no está en el código ni en los métodos. Aplicándola, obtiene **9,0**.

**Paso 5. Clasificar.** Es una *descripción incompleta*, con un paso manual. El número del manuscrito es reproducible condicional a una decisión no declarada, y esa decisión mueve la estimación de 6,2 a 9,0. Diego pregunta a Valentina por la razón: las cuentas provisorias tenían errores conocidos. Es una razón defendible y no figuraba en el protocolo.

**Paso 6. Curva de especificaciones.** Corre las doce variaciones, con y sin la exclusión: 24 estimaciones.

| Decisión | Estimación mediana (puntos) | Rango |
|---|---|---|
| Umbral 10 % | 3,1 | 1,2 a 5,0 |
| Umbral 15 % | 6,8 | 4,1 a 9,0 |
| Umbral 20 % | 7,4 | 3,6 a 11,2 |
| Con cuentas provisorias | 4,9 | 1,2 a 8,3 |
| Sin cuentas provisorias | 6,6 | 2,0 a 11,2 |
| Todas | 5,7 | 1,2 a 11,2 |

**Paso 7. Leer la curva.** Las 24 estimaciones son positivas, lo que es informativo. La cifra destacada en el resumen, 9,0, está en la parte alta. La decisión que más mueve el resultado es el umbral, seguida de la exclusión.

**Paso 8. Informe.** Diego escribe: «El resultado principal se reproduce con una exclusión manual de 25 países-año no documentada; sin ella, la estimación es de 6,2 puntos. El signo es estable en las 24 especificaciones declaradas; la magnitud varía entre 1,2 y 11,2 y depende sobre todo del umbral de caída. Solicito: incorporar la exclusión al código, declararla como desviación, informar ambas estimaciones en la tabla principal y sustituir la cifra única del resumen por el rango».

**Paso 9. Respuesta de la autora.** Valentina acepta las tres primeras peticiones. Sobre la cuarta argumenta que el análisis preespecificado era el del umbral 15 % y que debe seguir siendo el principal, con la curva como sensibilidad. Tiene razón. Acuerdan esta frase: «En el análisis preespecificado la asociación es de 6,2 puntos (9,0 excluyendo cuentas provisorias, decisión posterior al protocolo); es positiva en todas las especificaciones examinadas y su magnitud es sensible a la definición de caída fiscal».

## 💻 Práctica en código

El programa construye una curva de especificaciones sobre un panel **sintético** con un efecto verdadero moderado que solo actúa tras caídas grandes. Cruza umbral, horizonte y período, estima la diferencia de riesgo en cada combinación y resume qué decisión explica la dispersión. Solo biblioteca estándar.

```python
import itertools
import random
import statistics as st

rng = random.Random(71)
panel = []
for pais in range(30):
    previa = [0.0, 0.0]
    for t in range(100):
        cambio = rng.gauss(0.02, 0.13)
        riesgo = 0.06
        if previa[-1] <= -0.18:
            riesgo += 0.12
        elif previa[-2] <= -0.18:
            riesgo += 0.07
        panel.append(dict(pais=pais, t=t, cambio=cambio, golpe=int(rng.random() < riesgo)))
        previa.append(cambio)

indice = {(f["pais"], f["t"]): f for f in panel}

def estimar(umbral, horizonte, desde):
    a = n1 = b = n0 = 0
    for f in panel:
        if f["t"] < desde or f["t"] + horizonte >= 100:
            continue
        y = any(indice[f["pais"], f["t"] + h]["golpe"] for h in range(1, horizonte + 1))
        if f["cambio"] <= -umbral:
            n1 += 1; a += y
        else:
            n0 += 1; b += y
    return 100 * (a / n1 - b / n0), n1

decisiones = {"umbral": (0.10, 0.15, 0.20), "horizonte": (1, 2, 3), "desde": (0, 25, 50)}
curva = []
for u, h, d in itertools.product(*decisiones.values()):
    e, n = estimar(u, h, d)
    curva.append(dict(umbral=u, horizonte=h, desde=d, efecto=e, n=n))
curva.sort(key=lambda c: c["efecto"])

ef = [c["efecto"] for c in curva]
print(f"{len(curva)} especificaciones   mediana {st.median(ef):5.1f} puntos   "
      f"rango {ef[0]:5.1f} a {ef[-1]:5.1f}   positivas: {sum(e > 0 for e in ef)}")

print("\nextremos de la curva")
for c in curva[:3] + curva[-3:]:
    print(f"  {c['efecto']:6.1f}   umbral {c['umbral']:.2f}  horizonte {c['horizonte']}"
          f"  desde {c['desde']:2d}  expuestos {c['n']}")

total = st.pvariance(ef)
print("\nfraccion de la dispersion asociada a cada decision")
for nombre, valores in decisiones.items():
    medias = [st.fmean(c["efecto"] for c in curva if c[nombre] == v) for v in valores]
    detalle = "  ".join(f"{v}: {m:5.1f}" for v, m in zip(valores, medias))
    print(f"  {nombre:10s} {100 * st.pvariance(medias) / total:5.1f} %   ({detalle})")
```

Lee la salida en tres tiempos. Primero el resumen: rango y cuántas estimaciones son positivas. Después los extremos: fíjate en qué comparten las especificaciones más altas y cuántos casos expuestos tienen, porque las estimaciones más llamativas suelen apoyarse en menos observaciones. Por último la descomposición: indica qué decisión concentra la dispersión. Como en este mundo sintético conoces el mecanismo —el efecto solo existe tras caídas de 18 % o más—, puedes comprobar que la curva te está señalando el lugar correcto.

Extensiones. Primera: cambia el mecanismo para que no haya ningún efecto y observa qué aspecto tiene la curva; guarda esa imagen mental para cuando alguien te muestre su mejor especificación. Segunda: añade una exclusión de países decidida después de ver los datos, por ejemplo quitar los tres con menor asociación, y mide cuánto sube la mediana. Tercera: empaqueta este programa como si fuera a entregarlo a un replicador, con `LEEME` y tabla de correspondencia, y pide a alguien que lo ejecute.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas bien establecidas. Analistas competentes pueden obtener estimaciones muy distintas con los mismos datos y la misma pregunta, como mostró el experimento de los 29 equipos; y en psicología experimental y en experimentos destacados de ciencias sociales, una fracción importante de los resultados no se replicó con la magnitud original. Hay proyectos sistemáticos que lo documentan.

Que exigir materiales de replicación ayuda a detectar errores es muy plausible: existen casos influyentes que solo pudieron corregirse gracias al acceso a archivos y código. Medir el efecto de las políticas editoriales sobre la calidad general es, en cambio, mucho más difícil.

Se discute cómo interpretar una replicación con resultado distinto. Las diferencias de población, de contexto y de implementación pueden explicar la discrepancia; esa defensa es a veces legítima y a veces no tiene límite. Un criterio razonable es preguntar si la condición que se invoca fue declarada como relevante antes de conocer el resultado.

De lo que menos sabemos es de la historia cuantitativa y la cliodinámica: no hay evidencia sistemática sobre qué fracción de sus resultados se replica, solo casos, algunos muy instructivos, que no permiten estimar una frecuencia. Y conviene no sacar de ellos más de lo que dan. Un resultado no replicado no es por eso fraudulento, uno reproducido computacionalmente no es por eso correcto, y que exista una especificación contraria no basta para descartar una conclusión. Tampoco es siempre obligatorio publicar los datos: hay restricciones legales y éticas legítimas, y se declaran.

## 🌎 Desde Chile y América Latina

Replicar y publicar desde la región tiene condiciones propias: unas ayudan y otras estorban.

Entre las favorables está una **infraestructura de acceso abierto** con tradición: SciELO, nacido en Brasil a fines de los años noventa y con participación chilena temprana, y Redalyc, impulsado desde México, hicieron del acceso abierto sin barreras para el lector una práctica extendida antes de que fuera exigencia en buena parte del mundo. En Chile, la agencia pública de investigación y desarrollo ha promovido políticas de ciencia abierta. Un estudiante del programa puede publicar texto y materiales sin pagar por que otros los lean.

Entre las adversas está la **asimetría de incentivos**. Los sistemas de evaluación académica suelen premiar publicaciones en índices internacionales en inglés, y una réplica de un trabajo sobre historia regional publicado en una revista nacional rara vez suma. El resultado es que buena parte de la historia cuantitativa latinoamericana no ha sido nunca reproducida por un tercero. Eso hace que un seminario de magíster que replique sistemáticamente un artículo por semestre sea una contribución real.

Está también el problema de los **datos que no pueden viajar**. Registros con personas identificables, archivos de derechos humanos, series compradas, fotografías de archivo con restricciones institucionales. La respuesta es un paquete en capas: código completo, datos sintéticos con la misma estructura para comprobar que el código corre, instrucciones para solicitar los originales y, cuando exista, un tercero de confianza que ejecute el código sobre los datos restringidos. Para archivos vinculados a las violaciones de derechos humanos de la dictadura chilena, la consideración por víctimas y familiares antecede a cualquier argumento sobre transparencia.

Por último, **devolver**. Un resultado sobre una región, una comunidad o un archivo debería llegar a quienes lo custodian y a quienes aparecen en él. Entregar al archivo provincial el dataset depurado con su diccionario, o presentar el trabajo en la localidad, somete además el resultado a la réplica de personas que saben cosas que el autor ignora.

## 🛠️ Taller y ejercicios

**Taller: réplica en frío.** Consigue un paquete de replicación que no hayas hecho tú: el material de un artículo publicado con código y datos abiertos sirve perfectamente. Antes de abrirlo, escribe qué resultado contarás como reproducido y tres variaciones que vas a probar. Luego intenta obtener la tabla principal sin escribirle a nadie, con una bitácora de cada tropiezo, corre tus tres variaciones y redacta un informe de dos páginas que clasifique las discrepancias. Después haz la operación inversa con lo tuyo: copia tu paquete a una carpeta vacía o a otro computador, síguelo usando solo tu `LEEME` y anota cada cosa que supiste por memoria y no por el documento. **Entregable del bloque, pieza 5:** el informe sobre el paquete ajeno, la lista de defectos del tuyo con lo que hiciste ante cada uno, el paquete corregido y el manuscrito revisado. Si lo haces con otras personas, intercambien paquetes y respóndanse el informe punto por punto.

**Ejercicio 1 (básico).** Clasifica como reproducción, verificación, robustez o replicación con datos nuevos: (a) correr el código de un artículo y comparar la tabla 2; (b) codificar golpes en seis países africanos para contrastar la misma hipótesis; (c) repetir el análisis con umbral de 10 % en lugar de 15 %; (d) comprobar que la variable descrita como «ingresos reales» fue efectivamente deflactada.

<details>
<summary>Solución</summary>

(a) Reproducción computacional. (b) Replicación con datos nuevos, además en otra población, por lo que un resultado distinto puede indicar un límite de generalidad. (c) Reanálisis de robustez. (d) Verificación: se contrasta la descripción con lo que el código hace.

</details>

**Ejercicio 2 (básico-intermedio).** Asigna cada discrepancia a una de las cinco categorías: (a) los intervalos cambian ligeramente en cada ejecución; (b) el texto dice «1870-1960» y el código filtra hasta 1950; (c) una unión de tablas duplica los años de elecciones; (d) se informa como efecto causal la diferencia entre países que eligieron devaluar y países que no.

<details>
<summary>Solución</summary>

(a) Entorno: probablemente falta fijar la semilla del remuestreo. (b) Puede ser transcripción al texto o descripción incompleta, según cuál fuera la intención; en ambos casos hay que corregir y comprobar qué muestra sostiene la conclusión. (c) Error de implementación. (d) Error de concepto: el código puede ser impecable y la cantidad calculada no estima el efecto de devaluar, porque la decisión es endógena.

</details>

**Ejercicio 3 (intermedio).** Un autor tiene cuatro decisiones discutibles, con tres opciones, dos opciones, dos opciones y cuatro opciones. ¿Cuántas especificaciones tiene la curva completa? Si cada una tarda tres minutos en correr, ¿cuánto toma? Propón qué hacer si fueran demasiadas.

<details>
<summary>Solución</summary>

Son $3\cdot 2\cdot 2\cdot 4=48$ especificaciones, que toman 144 minutos, algo menos de dos horas y media. Si fueran demasiadas, se puede muestrear combinaciones al azar con semilla fija e informar el tamaño de la muestra, o eliminar opciones que se argumente de antemano que no son razonables. No es admisible recortar el conjunto después de ver qué combinaciones dan resultados incómodos.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un equipo replica en Centroamérica un resultado obtenido en el Cono Sur y no lo encuentra. Publica con el título «Fracasa la replicación del efecto fiscal». El autor original responde que su teoría se refería a Estados con ejércitos profesionalizados. Evalúa ambas posiciones.

<details>
<summary>Solución</summary>

El título sobreafirma: se trata de una prueba en otra población, y en el vocabulario de Clemens un resultado distinto no establece que el original estuviera mal. La defensa del autor es legítima en la medida en que la condición sobre ejércitos profesionalizados figurara en el trabajo original o en su protocolo antes de conocer la réplica; en ese caso, la réplica informa sobre el alcance. Si la condición se introduce después, es una hipótesis nueva que necesita su propio contraste, por ejemplo comparando dentro de cada región Estados con y sin esa característica. Un título adecuado sería «El efecto fiscal no se observa en Centroamérica».

</details>

**Ejercicio 5 (avanzado).** Seis meses después de publicar tu tesis, un lector te escribe: en tu script, el horizonte de dos años incluye por error el propio año de la caída. Corrigiéndolo, tu estimación principal pasa de 7,1 a 2,0 puntos, con un intervalo que incluye el cero. Escribe el plan de acción para las 48 horas siguientes y el primer párrafo de la nota pública.

<details>
<summary>Solución</summary>

Plan: reproducir el error y la corrección en una copia del paquete; comprobar si afecta otras tablas; avisar a director, coautores y repositorio o revista; no retirar la versión anterior, sino preparar una nueva que la enlace; agradecer al lector y preguntar si acepta ser nombrado. Primer párrafo posible: «La versión del 12 de marzo contiene un error de programación: el resultado se medía incluyendo el año de la exposición. Corregido, la asociación principal disminuye de 7,1 a 2,0 puntos porcentuales y su intervalo incluye el cero. La conclusión del trabajo, que afirmaba un aumento del riesgo de golpe, deja de estar respaldada por estos datos. Publico hoy el código corregido y ambas versiones de las tablas. Agradezco a quien detectó el error». Dado que cae la conclusión principal, corresponde discutir con la institución o la revista una retractación o reemplazo formal.

</details>

## ⚠️ Errores frecuentes

**Entregar código que solo corre en tu computador.** Rutas absolutas, paquetes no declarados, pasos manuales. Prueba el paquete en una carpeta limpia antes de entregarlo.

**Dejar un paso en la memoria.** Toda exclusión, corrección o recodificación hecha a mano es una discrepancia futura. Si ocurrió, está en el código o no ocurrió.

**Confundir reproducir con validar.** Que salgan los mismos números no dice nada sobre si eran los números adecuados.

**Replicar para ganar.** El replicador que busca variaciones hasta que el efecto desaparece comete el mismo error que denuncia. Declara antes e informa todo.

**Atribuir intenciones.** El informe describe qué hace el código y qué consecuencias tiene. Sospechar mala fe exige evidencia de otro tipo y corresponde a otras instancias.

**Responder a una réplica defendiendo cada línea.** Parte de las observaciones será correcta. Conceder pronto lo que corresponde da credibilidad a la defensa de lo que sí se sostiene.

## ✅ Autoevaluación y rúbrica

Ponte en los zapatos de Valentina la mañana en que le llega el informe de Diego. Antes de contestarle, comprueba por escrito que tienes claro lo siguiente:

1. ¿Por qué el estudio de los 29 equipos muestra un problema que la reproducción computacional no detecta?
2. ¿Qué siete piezas componen tu paquete y cuál te falta hoy?
3. ¿Qué debe escribir un replicador antes de abrir el paquete ajeno, y por qué?
4. Da un ejemplo de resultado distinto que no constituya evidencia de error en el original.
5. En el ejemplo trabajado, ¿qué parte del reclamo de Diego era correcta y qué parte de la respuesta de Valentina también?
6. ¿Qué harías en la primera hora después de encontrar un error en un trabajo tuyo ya publicado?

El entregable se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Paquete propio | 25 % | No corre en otra máquina | Corre siguiendo el `LEEME` | Incluye correspondencia entre salidas y frases |
| Réplica ajena | 25 % | Solo ejecuta | Reproduce y clasifica discrepancias | Variaciones declaradas de antemano |
| Informe | 20 % | Juicio global | Observaciones verificables | Peticiones priorizadas y neutrales |
| Respuesta de autor | 20 % | Defensiva o ausente | Punto por punto | Concede y argumenta con evidencia |
| Manuscrito revisado | 10 % | Sin cambios | Incorpora correcciones | Conclusión reformulada según la robustez |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Reproducir es obtener los mismos resultados con los mismos datos y el mismo código.
> - Que salgan los mismos números no prueba que fueran los números adecuados.
> - No es lo mismo que el código no corra, que dé otra cosa o que la conclusión dependa de una sola decisión.
> - Todo paso hecho a mano y no registrado es una discrepancia esperando aparecer.
> - Al replicar se describen hechos y consecuencias; no se le atribuyen intenciones al autor.
>
> **Si te quedas con una sola idea:** tu resultado empieza a valer cuando alguien más puede obtenerlo sin llamarte.
>
> 💡 **Tip:** Antes de entregar, copia tu proyecto a una carpeta vacía e intenta correrlo desde cero.
>
> 💡 **Tip:** Si te toca replicar, anota qué variaciones vas a probar antes de probar la primera.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Silberzahn, R., Uhlmann, E. L., Martin, D. P., et al. (2018). *Many analysts, one data set: Making transparent how variations in analytic choices affect results*. Advances in Methods and Practices in Psychological Science. — El estudio del caso de apertura. Lectura central.
- Open Science Collaboration (2015). *Estimating the reproducibility of psychological science*. Science. — Replicación sistemática de 100 estudios. Leer los criterios de éxito utilizados.
- Camerer, C. F., Dreber, A., Holzmeister, F., et al. (2018). *Evaluating the replicability of social science experiments in Nature and Science between 2010 and 2015*. Nature Human Behaviour. — Replicación de experimentos destacados. Leer la comparación de tamaños de efecto.
- Peng, R. D. (2011). *Reproducible research in computational science*. Science. — La reproducción computacional como estándar mínimo. Dos páginas.
- Clemens, M. A. (2017). *The meaning of failed replications: A review and proposal*. Journal of Economic Surveys. — Vocabulario para distinguir error y falta de robustez. Muy útil para redactar informes.
- Nosek, B. A., Errington, T. M. (2020). *What is replication?* PLoS Biology. — Replicación como contraste diagnóstico. Ensayo breve.
- Steegen, S., Tuerlinckx, F., Gelman, A., Vanpaemel, W. (2016). *Increasing transparency through a multiverse analysis*. Perspectives on Psychological Science. — Base conceptual de la curva de especificaciones. Leer el ejemplo trabajado.
- Christensen, G., Freese, J., Miguel, E. (2019). *Transparent and Reproducible Social Science Research: How to Do Open Science*. University of California Press. — Manual de prácticas. Referencia para preparar el paquete.
- King, G. (1995). *Replication, replication*. PS: Political Science and Politics. — Argumento clásico por el estándar de replicación en ciencia política. Leer entero.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C070 · Escenarios, incertidumbre y comunicación](../B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C072 · Capstone: investigación cliodinámica →](../B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
