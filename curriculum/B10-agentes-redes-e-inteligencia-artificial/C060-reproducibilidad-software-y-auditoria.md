<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C059 · Procesamiento de textos y evidencia](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C088 · Aprendizaje automático para conflicto: validación y fuga de información →](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C060 · Reproducibilidad, software y auditoría

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — el control de versiones, las pruebas, la verificación de integridad y la documentación del entorno son prácticas técnicas establecidas; garantizan que un resultado se pueda rehacer y examinar, no que sea verdadero.

![Tres cerrojos distintos sobre una misma cifra publicada: ejecutar, entender y contradecir, cada uno con lo que hay que entregar para abrirlo](../../assets/diagramas/clases/C060.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De una pregunta que todo lector serio te va a hacer: ¿de dónde salió esta cifra y cómo la compruebo? Esta clase te enseña qué entregar junto con un resultado para que otra persona pueda correrlo, entenderlo y llevarte la contraria sin tener que llamarte.
>
> **Piénsalo así.** Es como pasarle a alguien la receta de la torta de tu abuela. «Harina al ojo y horno hasta que esté» funciona solo contigo en la cocina. Con cantidades, temperatura y el orden de los pasos, la puede hacer otra persona, y también descubrir que le sobra azúcar.
>
> **Al terminar vas a poder** ordenar un proyecto para que otro lo ejecute con un comando, rastrear un dato hasta su fuente y distinguir un resultado repetible de uno firme.
<!-- /intro -->

## 🏛️ Caso de apertura

En 2010 Carmen Reinhart y Kenneth Rogoff publicaron un artículo breve que relacionaba la deuda pública con el crecimiento a lo largo de una base histórica de países, algunos con series que se remontan a dos siglos. El mensaje que circuló fue que el crecimiento caía de manera notable cuando la deuda superaba el 90 % del producto; para la categoría de deuda más alta en la muestra de economías avanzadas de posguerra, el artículo reportaba un crecimiento medio levemente negativo (Reinhart y Rogoff, 2010). La cifra se citó en debates de política fiscal en varios continentes durante los años de la austeridad.

Thomas Herndon, entonces estudiante de doctorado, intentó reproducir el resultado como ejercicio de curso y no pudo. Cuando obtuvo de los autores la planilla de trabajo, encontró tres clases de problema: un error de selección de celdas que dejaba fuera del promedio a cinco países, la exclusión de determinados años disponibles para algunos países y un esquema de ponderación que daba a un solo año de un país el mismo peso que a casi dos décadas de otro. Con esas tres cosas corregidas, el crecimiento medio en la categoría alta era de alrededor de 2,2 % en lugar de −0,1 % (Herndon, Ash y Pollin, 2014).

El caso se suele contar como una historia sobre Excel, y esa versión desperdicia lo mejor. Hubo tres cosas de naturaleza distinta. La primera fue un **error** en sentido estricto: nadie quería excluir esos países por un rango mal seleccionado. La segunda fue una **decisión sobre los datos** que no estaba suficientemente documentada para el lector. La tercera fue una **decisión metodológica** defendible y discutible, el esquema de pesos. Una prueba automática habría detectado la primera. Un registro de decisiones habría expuesto la segunda. Solo un análisis de robustez habría informado sobre la tercera. Y por encima de las tres queda la pregunta causal, que ninguna de esas prácticas resuelve: si la deuda alta frena el crecimiento o el crecimiento bajo eleva la deuda.

El laboratorio de sociedad artificial que hemos ido armando en este bloque se cierra aquí. Tiene un modelo ([C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md)), una red ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)), interacción estratégica ([C057](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md)), evaluación predictiva ([C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md)) y producción de textos ([C059](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md)). Esta clase le pone la carcasa que lo vuelve auditable.

## 🎯 Propósito

En el caso de Reinhart y Rogoff se mezclaron una planilla con un rango mal seleccionado, datos que quedaron fuera y una manera discutible de promediar. Lo más instructivo es cómo se supo: alguien de fuera tuvo en sus manos el archivo de trabajo y pudo mirar. Sin ese archivo, la cifra habría seguido circulando con la misma autoridad.

A ti te va a pasar en pequeño y bastante antes. Dentro de seis meses un evaluador, una colega o tú mismo preguntará de dónde salió el 118 % de la tabla tres, y habrá dos futuros posibles: ejecutar un comando y mostrarlo, o pasar una semana investigándote. Esta clase es el eje del bloque porque todo lo anterior (agentes, redes, juegos, clasificadores, textos) termina en una cifra o en una figura, y todo lo que viene después la va a necesitar auditable.

Vas a aprender **qué entregar junto con un resultado para que otra persona pueda ejecutarlo, entenderlo y contradecirlo**, que son tres exigencias distintas. Ejecutar pide código, datos, entorno y un comando. Entender pide que las decisiones discrecionales estén escritas. Contradecir pide poder cambiar una de esas decisiones y ver qué le pasa a la conclusión sin reescribir el proyecto. En historia hay una vuelta más, porque entre la fuente y la tabla alguien leyó, interpretó y descartó, y la cadena tiene que llegar hasta ahí. Lo harás con la biblioteca estándar de Python y hábitos modestos, del tipo que recomiendan Sandve et al. (2013).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** reproducibilidad computacional, robustez y replicación, y asignar a cada una la prueba correspondiente.
2. **Estructurar** un proyecto pequeño que se ejecute de principio a fin con un solo comando.
3. **Verificar** la integridad de los datos de entrada con sumas criptográficas y registrar la procedencia.
4. **Escribir** pruebas de invariantes, de casos límite y de regresión para un análisis histórico.
5. **Documentar** decisiones discrecionales de modo que un tercero pueda revertirlas.
6. **Conducir** una auditoría cruzada de dos horas sobre el proyecto de otra persona y redactar su informe.
7. **Diseñar** un paquete de reproducción para datos que no pueden publicarse.

**Prerrequisitos:** ETL, calidad y licencias ([C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md)), Monte Carlo e incertidumbre ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)) y las clases [C055](../B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md) a [C059](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md) de este bloque. No se requiere experiencia previa con integración continua.

## 🧩 Conceptos clave

**Reproducibilidad computacional.** Significa que otra persona, con tus mismos datos y tu mismo código, obtiene tus mismas cifras. La prueba práctica es simple: alguien distinto, en otra máquina, ejecuta el comando que documentaste y obtiene los números publicados dentro de una tolerancia que declaraste de antemano. No hay que confundirla con la replicación. Llegar a una conclusión parecida con datos nuevos, recolectados en otro archivo, es replicar, y es un logro diferente y más exigente.

**Robustez.** Pregunta si la conclusión sobrevive cuando cambias, de manera razonable, alguna de las decisiones de análisis: cómo se pondera, qué años se excluyen, cómo se define el evento. Se evalúa enumerando las especificaciones defendibles y mirando cómo se distribuye el resultado entre ellas. Un resultado puede ser perfectamente reproducible y no ser robusto: si desaparece al cambiar la ponderación por país, cualquiera puede obtenerlo con tu código, pero depende de una elección que nadie justificó.

**Procedencia.** Es la historia de cada dato: de dónde viene y qué le pasó en el camino. Se reconoce cuando, ante cualquier valor de la tabla de análisis, puedes indicar la fuente, la regla de extracción o codificación y los pasos que lo modificaron. La nota «fuente: archivo nacional» al pie de una tabla no es procedencia, porque no permite llegar a ningún documento.

**Prueba automática.** Es un pequeño programa que verifica algo que debe cumplirse y avisa con claridad si no se cumple, sin que nadie tenga que mirarlo. Corre sola y devuelve éxito o error. Mirar la gráfica y constatar que «se ve bien» es inspección, que sirve el día en que la haces pero no se repite sola cuando alguien cambia una línea seis meses después.

**Semilla.** Los números «al azar» de un computador salen de una fórmula, y la semilla es el valor inicial que decide toda la secuencia: con la misma semilla, el mismo azar. Para que sirva se declara en el código, se pasa explícitamente a cada componente que usa azar y se guarda con los resultados. Y cuidado con la trampa: probar semillas hasta encontrar la que produce la figura más favorable y fijar esa es reproducible, pero es deshonesto.

**Entorno.** Es todo lo que rodea al código y de lo que depende que funcione: la versión del lenguaje, de cada biblioteca y algunos parámetros del sistema. Se documenta con un archivo que permita reconstruirlo o, como mínimo, con un registro de las versiones usadas cuando se obtuvieron los resultados. «Corre en mi computador» describe un hecho sobre un computador y nada más.

## 📖 Desarrollo

### Origen intelectual: el artículo como anuncio de la investigación

La idea de fondo se formuló en la ciencia computacional hace décadas: un artículo que describe resultados obtenidos por cómputo es apenas el anuncio de la investigación, y la investigación misma es el código y los datos que los generan. Roger Peng sistematizó el argumento para un público amplio proponiendo la reproducibilidad como estándar mínimo, un punto en un espectro que va desde la publicación sola hasta la replicación independiente completa (Peng, 2011). La ventaja de pensarlo como espectro es que permite mejorar por pasos: publicar el código ya es mejor que no hacerlo, publicar código y datos es mejor, publicar ambos con un comando que regenera todo es mejor aún.

Sobre esa base se construyó una literatura de prácticas. Geir Kjetil Sandve y colegas propusieron diez reglas que siguen siendo una buena lista de control, entre ellas registrar cómo se produjo cada resultado, evitar pasos manuales de manipulación de datos y anotar las semillas cuando hay azar (Sandve et al., 2013). Greg Wilson y coautores escribieron una versión deliberadamente modesta para investigadores sin formación en ingeniería de software, organizada en torno a datos, software, colaboración, organización del proyecto, seguimiento de cambios y manuscrito (Wilson et al., 2017).

En el plano de los datos, los principios FAIR fijaron un vocabulario compartido: que los datos sean localizables, accesibles, interoperables y reutilizables, por personas y por máquinas (Wilkinson et al., 2016). Y en el plano institucional, el informe de las Academias Nacionales de Estados Unidos ordenó la terminología que usamos en esta clase, separando reproducibilidad, entendida en sentido computacional, de replicabilidad, entendida como obtención de resultados consistentes en estudios nuevos (National Academies of Sciences, Engineering, and Medicine, 2019).

### Anatomía de un paquete auditable

Un proyecto pequeño no necesita infraestructura sofisticada. Necesita una estructura que un extraño entienda en cinco minutos. La que recomendamos para el laboratorio del bloque tiene seis piezas.

Un archivo `LEEME` con la pregunta, el comando para ejecutar todo, el tiempo esperado de ejecución y la lista de resultados que se obtendrán. Una carpeta de **datos crudos** que nunca se modifica, acompañada de un manifiesto con la suma criptográfica de cada archivo (una huella corta, calculada a partir del contenido, que cambia si se altera un solo carácter). Una carpeta de **código** con los pasos numerados o encadenados. Una carpeta de **resultados** que puede borrarse entera y regenerarse. Un archivo de **decisiones**, del que hablaremos más abajo. Y una carpeta de **pruebas**.

La regla estructural más valiosa es la dirección única: los datos crudos alimentan al código, el código produce los resultados y nada fluye en sentido contrario. En cuanto alguien corrige a mano un valor en la tabla de resultados, o «limpia» el archivo crudo en una planilla, la cadena se rompe. Las correcciones a los datos se escriben como código o como un archivo de parches con su justificación.

```mermaid
flowchart LR
    A[Fuentes históricas] -->|Manual de codificación| B[Datos crudos con manifiesto]
    B --> C{Verificar sumas}
    C -->|No coinciden| X[Detener y explicar]
    C -->|Coinciden| D[Limpieza por código y parches documentados]
    D --> E{Pruebas de invariantes}
    E -->|Fallan| X
    E -->|Pasan| F[Análisis con semilla explícita]
    F --> G[Resultados regenerables]
    G --> H{Prueba de regresión contra cifras publicadas}
    H -->|Difieren| X
    H -->|Coinciden| I[Informe, figuras y registro de la corrida]
    J[Registro de decisiones] --> D
    J --> F
```

Obsérvese que hay tres puntos en que el proceso puede detenerse por sí solo. Esa es la propiedad que se busca: un análisis que se niega a producir una figura cuando sus supuestos dejaron de cumplirse es mucho más seguro que uno que siempre produce algo.

### Pruebas para historiadores: qué comprobar

La palabra «prueba» evoca ingeniería, pero buena parte de las pruebas útiles en un proyecto histórico son crítica de fuentes escrita en código. Conviene distinguir cuatro tipos.

Las **pruebas de invariantes** comprueban propiedades que deben valer siempre: que ninguna población sea negativa, que la suma de los departamentos coincida con el total provincial, que ninguna persona tenga fecha de entierro anterior a la de bautizo, que los porcentajes de una tabla sumen cien dentro de una tolerancia. Cuando fallan, a veces revelan un error de programación y a veces revelan algo interesante sobre la fuente.

Las **pruebas de casos límite** ejecutan el análisis sobre entradas mínimas cuya respuesta se conoce: una serie constante debe dar crecimiento cero, una red sin lazos debe dar difusión nula, un índice de Gini de ingresos iguales debe ser cero. Son baratas y detectan una proporción sorprendente de errores de fórmula.

Las **pruebas de regresión** guardan el resultado de una corrida aceptada y avisan si cambia. Sirven para que una modificación inocente en la limpieza no altere en silencio la tabla principal del artículo. Cuando una prueba de regresión falla, hay dos salidas legítimas: corregir el código o actualizar la cifra de referencia escribiendo por qué cambió.

Las **pruebas de recuperación** son las más exigentes. Se generan datos sintéticos con parámetros conocidos, se les aplica el análisis completo y se comprueba que recupera esos parámetros. En [C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) y [C059](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md) ya lo hicimos sin darle nombre. Un estimador que no encuentra lo que nosotros mismos escondimos no merece confianza con lo que escondió un archivo.

Hay un detalle numérico que merece aviso. Las comparaciones de números en coma flotante no deben hacerse con igualdad exacta, porque la aritmética binaria redondea y la suma no es asociativa; el texto clásico de David Goldberg explica por qué (Goldberg, 1991). En la práctica, se compara con una tolerancia declarada, por ejemplo con `math.isclose`.

### El registro de decisiones y el multiverso

Entre una fuente y una conclusión histórica hay decenas de decisiones que ningún compilador juzga: dónde se corta el periodo, qué se hace con un año sin datos, si las provincias creadas después de 1880 se agregan a sus matrices, qué codificación recibe un testimonio ambiguo. El código registra *qué* se hizo. Falta registrar *por qué* y *qué más se pudo haber hecho*.

Un registro de decisiones es una tabla con cinco columnas: identificador, decisión tomada, alternativas consideradas, razón y fecha. Escribirla toma minutos por decisión y cambia la conversación con un árbitro, que deja de tener que adivinar. La fecha importa: una decisión de excluir 1891 tomada antes de ver los resultados no es la misma que tomada después.

Con el registro hecho, el paso siguiente es casi gratuito: convertir las alternativas en parámetros y correr el análisis bajo todas las combinaciones razonables. Es el análisis de multiverso que aparece en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) a propósito de la polémica sobre dioses moralizantes. El informe deja de decir «el efecto es 0,42» y pasa a decir «el efecto es positivo en 29 de las 32 especificaciones; las tres en que se anula comparten la exclusión de la década de guerra». Esta segunda frase contiene bastante más conocimiento.

La economía ha recorrido este camino de manera explícita, con políticas de revistas que exigen paquetes de reproducción, registro de planes de análisis y síntesis sobre qué funciona; la revisión de Garret Christensen y Edward Miguel es un buen punto de entrada a esa discusión, incluidas sus tensiones (Christensen y Miguel, 2018).

### Cuando los datos no se pueden publicar

La objeción más seria a la reproducibilidad estricta en historia es que muchos datos no pueden circular. Puede tratarse de imágenes con derechos de un archivo, de expedientes con datos de víctimas de represión, de registros médicos, de materiales sobre los que una comunidad indígena reclama autoridad o de bases comerciales con licencia restrictiva. Exigir publicación total en esos casos sería inviable o dañino.

Hay una escalera de soluciones. En el primer peldaño se publica el código con datos sintéticos que tienen la misma estructura, de modo que un tercero puede ejecutar y leer todo aunque no obtenga las cifras. En el segundo se publica el manifiesto de integridad y las instrucciones para solicitar el material en origen, con signaturas; quien lo obtenga puede comprobar que tiene los mismos archivos. En el tercero se ofrecen agregados suficientes para rehacer las tablas principales, con revisión del riesgo de reidentificación. En el cuarto se acuerda que un auditor independiente, bajo compromiso de confidencialidad, ejecute el paquete completo y firme un informe.

Lo que ninguna restricción justifica es la opacidad sobre el procedimiento. Que no pueda mostrar el expediente no impide mostrar el manual con que lo codifiqué.

### Frontera: software que escribe software y resultados generados

Cada vez más código de investigación se escribe con asistencia de modelos de lenguaje, y cada vez más pasos de análisis incluyen llamadas a esos modelos. Esto introduce dos problemas distintos. El primero es que el código generado puede ser plausible y erróneo; la respuesta es la misma que para el código humano, con más razón: pruebas de casos límite y de recuperación escritas por quien entiende la pregunta. El segundo es más difícil: un servicio remoto puede cambiar o retirarse, y su salida puede variar entre llamadas idénticas. Un paso de codificación hecho por un modelo de lenguaje no es reproducible en el sentido estricto de esta clase. La práctica razonable es tratar sus salidas como datos crudos, guardarlas íntegras con la versión del modelo y la instrucción empleada, y hacer reproducible todo lo que viene después. [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md) desarrolla el protocolo.

## 🧮 Ejemplo trabajado

![Auditoría de una tasa de ocupación carcelaria ficticia: la misma cárcel da 118 %, 115 %, 124,2 % o 125 % según filas, denominador y fórmula](../../assets/diagramas/clases/C060-ejemplo.svg)

Una investigadora **ficticia** publicó que la tasa media de ocupación de una cárcel provincial entre 1871 y 1875 fue de 118 %. Un estudiante ejecuta su repositorio y obtiene 115 %. Sigamos la auditoría de esos tres puntos. Todos los datos son didácticos.

**Paso 1. Comprobar que se trata de los mismos datos.** El manifiesto publicado declara una suma SHA-256 para `ocupacion.csv`. El estudiante calcula la suma de su copia: coincide. La discrepancia no está en el archivo de entrada.

**Paso 2. Mirar los datos.** El archivo tiene cinco filas, con internos a fin de año y plazas disponibles:

| Año | 1871 | 1872 | 1873 | 1874 | 1875 |
|---|---|---|---|---|---|
| Internos (ficticio) | 110 | 126 | 135 | 260 | 144 |
| Plazas (ficticio) | 100 | 100 | 100 | 200 | 120 |
| Ocupación anual | 110 % | 126 % | 135 % | 130 % | 120 % |

**Paso 3. Reconstruir la cifra del estudiante.** El código actual calcula el cociente entre la suma de internos y la suma de plazas:

$$
\frac{110+126+135+260+144}{100+100+100+200+120}=\frac{775}{620}=125\%.
$$

Esto no da 115. Antes de seguir, el estudiante revisa qué filas entran al cálculo y encuentra un filtro que descarta los años con más de 200 internos, introducido «para eliminar errores de digitación». Sin 1874, el cociente agregado es $515/420\approx 122{,}6\%$. Tampoco es 115.

**Paso 4. Leer la historia de cambios.** El control de versiones muestra que, después de la publicación, alguien sustituyó la columna de plazas por una columna de capacidad máxima de emergencia en un paso de limpieza, con valores 100, 110, 120, 200 y 120. El cociente agregado con esa columna y todas las filas es $775/650\approx 119{,}2\%$. Con esa columna y el filtro activo es $515/450\approx 114{,}4\%$, que se imprime, redondeado sin decimales por otra rutina que trunca hacia arriba, como 115.

**Paso 5. Reconstruir la cifra publicada.** Revirtiendo ambos cambios, con plazas ordinarias y los cinco años, la media simple de las tasas anuales es 124,2 %. Tampoco se parece a 118. La versión etiquetada con la fecha del artículo resuelve el enigma: calculaba la media simple de las cinco tasas, pero tomaba la capacidad de emergencia como denominador en 1872 y 1873. El resultado es $(110+114{,}5+112{,}5+130+120)/5\approx 117{,}4\%$, que la rutina de presentación redondeaba hacia arriba a 118.

**Paso 6. Clasificar los hallazgos.** Hay cuatro, de naturaleza distinta. Un filtro no documentado que elimina un año real por parecer un error: **error**. Una mezcla de dos definiciones de capacidad en la misma serie: **decisión inconsistente**. La elección entre media simple de tasas y cociente agregado: **decisión metodológica** legítima que debe declararse. Y un redondeo hacia arriba: **defecto de presentación**.

**Paso 7. Escribir las pruebas que lo habrían impedido.** Primera: el número de filas analizadas es igual a cinco, y toda exclusión figura en el registro de decisiones. Segunda: la columna usada como denominador tiene una sola definición, comprobada por un campo `tipo_capacidad`. Tercera: una prueba de regresión compara la cifra principal con la publicada, con tolerancia de 0,1 puntos.

**Paso 8. Redactar la conclusión de la auditoría.** «Con plazas ordinarias y todos los años, la ocupación es 124,2 % como media simple de tasas anuales y 125,0 % como cociente agregado. La cifra publicada de 118 % mezcla dos definiciones de capacidad. La conclusión cualitativa de sobreocupación persistente se mantiene en todas las especificaciones examinadas; su magnitud debe corregirse». La última distinción, entre lo que cae y lo que sigue en pie, es la parte más útil del informe.

## 💻 Práctica en código

El programa implementa en menos de sesenta líneas el núcleo de un paquete auditable: crea datos en memoria, calcula su suma SHA-256, verifica integridad, comprueba invariantes, ejecuta un análisis con semilla explícita (un intervalo por remuestreo para la media) y produce un registro de corrida. Después simula que alguien altera un solo carácter del archivo y muestra que el proceso se detiene.

```python
import csv, hashlib, io, json, math, platform, random
from statistics import mean

CRUDO = """anio,internos,plazas
1871,110,100
1872,126,100
1873,135,100
1874,260,200
1875,144,120
"""
MANIFIESTO = hashlib.sha256(CRUDO.encode()).hexdigest()   # en un proyecto real, va en un archivo

def cargar(texto, esperado):
    obtenido = hashlib.sha256(texto.encode()).hexdigest()
    if obtenido != esperado:
        raise ValueError(f"integridad: esperaba {esperado[:12]}, obtuve {obtenido[:12]}")
    return [{k: int(v) for k, v in f.items()} for f in csv.DictReader(io.StringIO(texto))]

def invariantes(filas):
    anios = [f["anio"] for f in filas]
    assert anios == sorted(set(anios)), "anios repetidos o desordenados"
    assert all(f["plazas"] > 0 and f["internos"] >= 0 for f in filas), "valores imposibles"
    assert len(filas) == 5, "faltan o sobran filas"

def analizar(filas, semilla, B=4000):
    tasas = [100 * f["internos"] / f["plazas"] for f in filas]
    rng = random.Random(semilla)
    medias = sorted(mean(rng.choices(tasas, k=len(tasas))) for _ in range(B))
    return {"media_tasas": round(mean(tasas), 2),
            "cociente_agregado": round(100 * sum(f["internos"] for f in filas)
                                       / sum(f["plazas"] for f in filas), 2),
            "banda_90": [round(medias[int(.05 * B)], 1), round(medias[int(.95 * B)], 1)]}

filas = cargar(CRUDO, MANIFIESTO)
invariantes(filas)
r1, r2 = analizar(filas, semilla=60), analizar(filas, semilla=60)

# Pruebas
assert r1 == r2, "misma semilla, distinto resultado"
assert math.isclose(r1["media_tasas"], 124.2, abs_tol=0.05), "regresion: cambio la cifra principal"
assert math.isclose(r1["cociente_agregado"], 125.0, abs_tol=0.05), "regresion: cambio el agregado"
constante = [{"anio": a, "internos": 50, "plazas": 100} for a in range(5)]
assert analizar(constante, 1)["banda_90"] == [50.0, 50.0], "caso limite fallido"

registro = {"datos_sha256": MANIFIESTO[:16], "semilla": 60,
            "python": platform.python_version(), "resultados": r1}
print(json.dumps(registro, indent=2))

alterado = CRUDO.replace("260", "160")
try:
    cargar(alterado, MANIFIESTO)
except ValueError as e:
    print("\ncorrida detenida ->", e)
```

La salida tiene dos partes. La primera es el registro de corrida: identifica los datos por el comienzo de su suma, guarda la semilla y la versión del intérprete y contiene los resultados. Si dentro de un año alguien obtiene otra cifra, este bloque de texto permite empezar a preguntar por qué. Fíjate en que la media de tasas y el cociente agregado difieren: son dos estimandos, y el programa los nombra por separado. La banda por remuestreo está calculada sobre cinco observaciones y debe leerse como ilustración del mecanismo, con muy poco valor inferencial.

La segunda parte es la corrida detenida. Cambiar 260 por 160, el tipo de «corrección» que alguien haría convencido de estar arreglando un error de digitación, altera por completo la suma y el programa se niega a continuar. El mensaje no dice que el cambio esté mal. Dice que los datos ya no son los del manifiesto, y obliga a que la corrección, si procede, pase por un parche con nombre y razón.

Para el taller, separa este guion en tres archivos, mueve el CSV y el manifiesto a disco y añade una prueba de recuperación: genera cien años sintéticos con ocupación media conocida y comprueba que el análisis la encuentra.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas firmes. La primera es que los errores de procesamiento existen en trabajos publicados, pueden afectar conclusiones influyentes y se detectan mucho más fácilmente cuando datos y código están disponibles; el caso de la deuda y el crecimiento, y el de los dioses moralizantes que se estudia en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md), están documentados. La segunda es que las herramientas concretas hacen lo que prometen: una suma criptográfica detecta alteraciones de un archivo, una prueba de regresión detecta cambios en una cifra, y una semilla fija vuelve repetible una simulación en el mismo entorno.

Menos claro es el efecto de las políticas editoriales. Las exigencias de disponibilidad de datos y código han aumentado con claridad la disponibilidad de materiales; que esos materiales reproduzcan de verdad los resultados ocurre con frecuencia desigual, y depende de que alguien se tome el trabajo de verificarlo.

Se discute cuánto exigir en disciplinas interpretativas y con datos sensibles. Algunos historiadores sostienen que trasladar estándares computacionales a la historia privilegia lo codificable y encarece la investigación de quienes trabajan sin equipos ni financiamiento. Otros responden que la nota al pie verificable es una tecnología de reproducibilidad inventada por los propios historiadores. Ambos argumentos tienen peso, y un estándar escalonado intenta atender al primero sin renunciar al segundo.

Lo que nada de esto garantiza es que un resultado reproducible sea correcto, que uno robusto sea causal, ni que un paquete impecable compense una codificación deficiente de las fuentes. Tampoco autoriza a inferir mala fe a partir de un error: en el caso de apertura no hay base para atribuir fraude, y los incentivos para compartir materiales dependen de que encontrar errores no se trate como encontrar delitos.

## 🌎 Desde Chile y América Latina

En Chile existe una base favorable. La Ley 20.285 sobre acceso a la información pública, vigente desde 2009, permite solicitar datos a organismos del Estado, el Instituto Nacional de Estadísticas y el Banco Central publican series extensas y hay portales de datos abiertos. Para un proyecto reproducible, esto resuelve la disponibilidad y abre otro problema: las series oficiales se revisan. El producto de 1998 publicado hoy puede diferir del que se publicó en 2005 por cambios de año base o de metodología. Un análisis que descarga «la serie» cada vez que corre deja de ser reproducible sin que nadie toque el código. La regla es guardar la versión descargada, con fecha y suma.

La investigación sobre violaciones de derechos humanos en la dictadura muestra el otro extremo. Los informes de las comisiones Rettig y Valech son insumos ineludibles para cualquier análisis cuantitativo del periodo, y parte del material testimonial de la segunda quedó sujeta a una reserva legal prolongada. Un proyecto serio sobre esos temas tendrá que trabajar en los peldaños intermedios de la escalera: código público, fuentes públicas citadas con precisión, agregados con control de reidentificación y ninguna base nominal en un repositorio.

A escala regional hay un problema de continuidad. Muchas bases históricas latinoamericanas se construyeron con proyectos de financiamiento corto y viven en la página personal o institucional de alguien. Cuando el enlace muere, muere la reproducibilidad de todo lo que se hizo con ellas. Depositar en repositorios con compromiso de preservación y con identificador persistente es, en este contexto, una forma de política científica. Y para materiales de pueblos originarios, la apertura debe decidirse junto con los principios de autoridad y beneficio colectivo tratados en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

## 🛠️ Taller y ejercicios

**Taller: contradícete desde cero.** Toma la carpeta que has acumulado en el laboratorio del bloque y ordénala según la anatomía de seis piezas. Después cópiala a un directorio limpio (mejor aún, a otro computador) y compórtate como alguien que no te conoce, sin usar nada que solo esté en tu memoria: (a) ejecútala desde cero, (b) explica en cinco frases qué hace apoyándote solo en lo escrito y (c) cambia una decisión del registro y reporta qué le ocurre a la conclusión principal. Cierra con un informe de auditoría de una página en tres secciones: qué se pudo reproducir, qué no y por qué, y de qué decisión depende más el resultado. Este es el cierre del bloque: un repositorio pequeño que se ejecuta desde cero y devuelve las mismas cifras. Si lo haces con otras personas, entrégales la carpeta y no les contestes ninguna pregunta de viva voz.

**Ejercicio 1 (básico).** Clasifica cada caso como reproducción, análisis de robustez o replicación: (a) ejecutar el código de un artículo sobre salarios coloniales con sus mismos datos; (b) repetir el análisis excluyendo los años de guerra; (c) reunir salarios de otro obispado y estimar el mismo modelo.

<details>
<summary>Solución</summary>

(a) Reproducción computacional. (b) Robustez: mismos datos de base, una decisión de análisis distinta. (c) Replicación: datos nuevos y la misma pregunta. Los tres pueden dar resultados distintos entre sí sin contradicción lógica.

</details>

**Ejercicio 2 (básico-intermedio).** Escribe tres invariantes comprobables para una base de matrimonios parroquiales con columnas `fecha`, `edad_novia`, `edad_novio`, `parroquia` y `id`.

<details>
<summary>Solución</summary>

Por ejemplo: los valores de `id` son únicos; toda `fecha` cae dentro del rango de años en que la parroquia tiene libros conservados, según una tabla auxiliar; las edades, cuando no están vacías, están en un intervalo plausible y los casos fuera de él aparecen en una lista de excepciones revisadas contra el documento. La última formulación es preferible a borrar valores extremos, porque conserva lo inusual verdadero.

</details>

**Ejercicio 3 (intermedio).** Dos países tienen episodios de deuda alta. El país A tiene 19 años con crecimiento medio de 2,4 % y el país B, un solo año con crecimiento de −7,6 %. Calcula la media ponderando por país y ponderando por país-año. ¿Qué debe decir el artículo?

<details>
<summary>Solución</summary>

Por país: $(2{,}4-7{,}6)/2=-2{,}6\%$. Por país-año: $(19\cdot 2{,}4-7{,}6)/20=(45{,}6-7{,}6)/20=1{,}9\%$. El signo cambia. Ninguna ponderación es correcta en abstracto: la primera trata cada país como una observación y la segunda, cada año. El artículo debe declarar la elegida, justificarla, mostrar la otra y señalar que la conclusión depende de ella.

</details>

**Ejercicio 4 (intermedio-avanzado).** Trabajas con 3.000 expedientes judiciales que el archivo permite consultar pero no redistribuir, y que contienen nombres de menores. Diseña el paquete de reproducción.

<details>
<summary>Solución</summary>

Público: código completo, manual de codificación, registro de decisiones, lista de signaturas de series (sin nombres de personas), manifiesto de sumas de la base de trabajo y un conjunto sintético con la misma estructura para ejecutar todo. Público con revisión: agregados por año y tribunal con supresión de celdas pequeñas. Restringido: la base codificada, disponible para un auditor bajo acuerdo compatible con las condiciones del archivo. Nunca: nombres de menores, tampoco cifrados con claves recuperables ni reemplazados por sumas de sus nombres, que son atacables por diccionario.

</details>

**Ejercicio 5 (avanzado).** Un análisis tiene seis decisiones binarias en su registro, codificadas 0 o 1. El efecto es negativo exactamente en las especificaciones que combinan D3 = 1 y D5 = 1, y positivo en el resto. ¿Cuántas especificaciones tiene el multiverso y en cuántas es negativo? ¿Qué concluiría una auditora que partiera de todas las decisiones en 0 y cambiara solo una cada vez?

<details>
<summary>Solución</summary>

El multiverso tiene $2^6=64$ especificaciones. Fijar D3 = 1 y D5 = 1 deja libres cuatro decisiones, de modo que el efecto es negativo en $2^4=16$, una cuarta parte. La auditora que cambia una decisión cada vez desde el origen examina siete especificaciones (la base y seis variantes) y ninguna tiene D3 y D5 en 1 a la vez: encontraría el efecto positivo en las siete y lo declararía robusto. El ejercicio muestra que el análisis de una decisión a la vez no detecta interacciones, y que un informe de multiverso debe decir qué combinaciones invierten el signo además de en qué porcentaje ocurre.

</details>

## ⚠️ Errores frecuentes

**Editar datos crudos.** La corrección hecha a mano en una planilla desaparece de la historia del proyecto: nadie sabrá después qué cambió ni por qué. Toda modificación va en código o en un archivo de parches con su justificación.

**Dejar la reproducibilidad para el final.** Ordenar un proyecto de dos años la semana antes de enviarlo es caro y suele fracasar. La estructura se crea el primer día, cuando cuesta diez minutos.

**Confundir semilla fija con resultado estable.** Fijar la semilla vuelve repetible una corrida, pero no la vuelve representativa. Si la conclusión cambia con otra semilla, el hallazgo es la varianza, y hay que reportarla.

**Probar solo que corre.** Un código que termina sin errores puede estar calculando otra cosa. Se necesitan pruebas sobre valores, con casos cuya respuesta se conozca de antemano.

**Borrar valores atípicos por regla silenciosa.** Un filtro que elimina lo inverosímil puede eliminar la epidemia, la amnistía o el año del motín, que es justo lo que se quería estudiar. Toda exclusión se cuenta y se lista.

**Entregar sin comando.** Once scripts que deben correrse en un orden que solo conoce su autora no son un paquete. El `LEEME` debe contener una línea que lo haga todo.

## ✅ Autoevaluación y rúbrica

Piensa en un trabajo tuyo de hace un año, con su carpeta llena de archivos llamados «final». Con la clase cerrada, contesta por escrito pensando en qué le habría faltado a esa carpeta.

1. ¿Qué tres clases de problema conviven en el caso de Reinhart y Rogoff y qué práctica atiende a cada una?
2. ¿Por qué un resultado puede ser reproducible y no robusto?
3. Escribe una prueba de invariante, una de caso límite y una de recuperación para el torneo de [C057](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md).
4. ¿Qué información debe contener un registro de decisiones y por qué importa la fecha?
5. ¿Qué harías para que sea auditable un paso que llama a un servicio remoto no determinista?
6. Describe la escalera de soluciones para datos que no pueden publicarse.

El cierre del bloque se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Ejecución desde cero | 30 % | Requiere ayuda oral | Corre con las instrucciones | Corre con un comando en menos del tiempo declarado |
| Integridad y procedencia | 15 % | Datos sin origen | Manifiesto y fuentes | Trazabilidad hasta documento o generador sintético |
| Pruebas | 20 % | Ninguna | Invariantes y regresión | Incluye una prueba de recuperación |
| Registro de decisiones | 20 % | Ausente | Decisiones con razones | Decisiones reversibles por parámetro |
| Informe de auditoría recibido | 15 % | Sin respuesta | Objeciones contestadas | Objeciones convertidas en pruebas nuevas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Reproducible: otra persona, con tus datos y tu código, obtiene tus mismas cifras.
> - Robusto: la conclusión aguanta si cambias decisiones razonables del análisis.
> - Cada dato necesita procedencia: de qué documento salió y qué se le hizo después.
> - Los datos originales no se corrigen a mano; los cambios van en código o en un archivo aparte.
> - Fijar la semilla hace que la corrida se repita, pero no vuelve estable la conclusión.
>
> **Si te quedas con una sola idea:** si nadie más puede llegar a tu cifra, por ahora es solo tu palabra.
>
> 💡 **Tip:** Esta es la clase eje del bloque: si vas a leer una con calma, que sea esta.
>
> 💡 **Tip:** Haz la prueba con un trabajo tuyo: ¿podrías rehacer un gráfico de hace seis meses hoy mismo?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Reinhart, C. M., Rogoff, K. S. (2010). *Growth in a time of debt*. American Economic Review. — El artículo del caso de apertura. Leer identificando cuántas decisiones median entre la base histórica y la cifra del resumen.
- Herndon, T., Ash, M., Pollin, R. (2014). *Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff*. Cambridge Journal of Economics. — La reproducción crítica. Leer clasificando cada hallazgo como error, decisión sobre datos o decisión metodológica.
- Peng, R. D. (2011). *Reproducible research in computational science*. Science. — Argumento breve a favor de la reproducibilidad como estándar mínimo. Leer primero.
- Sandve, G. K., Nekrutenko, A., Taylor, J., et al. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology. — Lista de control. Usar para revisar tu carpeta antes del taller.
- Wilson, G., Bryan, J., Cranston, K., et al. (2017). *Good enough practices in scientific computing*. PLoS Computational Biology. — Prácticas alcanzables sin formación en ingeniería. Leer las secciones sobre datos y organización del proyecto.
- Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Vocabulario para hablar de datos reutilizables. Leer preguntando cuáles principios puede cumplir un dato de archivo restringido.
- National Academies of Sciences, Engineering, and Medicine (2019). *Reproducibility and Replicability in Science*. National Academies Press. — Informe de referencia sobre conceptos y políticas. Leer el capítulo de definiciones.
- Christensen, G., Miguel, E. (2018). *Transparency, reproducibility, and the credibility of economics research*. Journal of Economic Literature. — Revisión de prácticas y políticas en economía. Leer la discusión sobre materiales de reproducción.
- Goldberg, D. (1991). *What every computer scientist should know about floating-point arithmetic*. ACM Computing Surveys. — Por qué no se comparan decimales con igualdad. Basta con las primeras secciones para el trabajo de este programa.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C059 · Procesamiento de textos y evidencia](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C088 · Aprendizaje automático para conflicto: validación y fuga de información →](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
