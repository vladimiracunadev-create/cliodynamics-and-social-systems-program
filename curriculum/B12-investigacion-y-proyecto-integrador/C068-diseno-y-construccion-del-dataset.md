<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C067 · Pregunta, revisión sistemática y protocolo](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C069 · Proyecto comparativo y modelos rivales →](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
<!-- /nav -->

# C068 · Diseño y construcción del dataset

> **Bloque:** [B12 · Investigación y proyecto integrador](README.md) · **Nivel:** Aplicado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — los principios de organización, documentación y control de calidad de datos están bien establecidos; la validez de cada variable histórica concreta sigue dependiendo de fuentes y decisiones que deben argumentarse caso por caso.

![El recorrido de un valor desde el folio de hacienda hasta la celda del dataset, y el camino de vuelta](../../assets/diagramas/clases/C068.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se arma la base de datos con la que vas a trabajar. Entre lo que dice un libro antiguo y el número que entra a tu planilla hay muchas decisiones: qué sumar, en qué moneda, qué hacer con el año que falta. La clase enseña a tomarlas de modo que queden a la vista y alguien más pueda revisarlas.
>
> **Piénsalo así.** Es como pasar en limpio la receta de la abuela. Conviene guardar su papel tal cual, anotar aparte que «un tazón» lo entendiste como 250 gramos y recién después escribir la versión para cocinar. Si mezclas todo, nadie sabrá qué dijo ella y qué pusiste tú.
>
> **Al terminar vas a poder** organizar tus datos en capas (lo copiado, lo clasificado, lo calculado), definir cada columna y volver desde cualquier celda hasta su fuente.
<!-- /intro -->

## 🏛️ Caso de apertura

En 2010 Carmen Reinhart y Kenneth Rogoff publicaron un artículo breve que relacionaba la deuda pública con el crecimiento económico en la larga duración (Reinhart y Rogoff, 2010). Uno de sus resultados tuvo una vida política extraordinaria: en economías avanzadas, los años con deuda superior al 90 % del producto aparecían asociados a un crecimiento promedio marcadamente bajo, de −0,1 % en la cifra más citada. El número circuló en ministerios, parlamentos y editoriales durante los debates sobre austeridad.

Tres años más tarde, Thomas Herndon, entonces estudiante de doctorado en la Universidad de Massachusetts Amherst, intentó reproducir el cálculo para un curso. No pudo, hasta que obtuvo la planilla de los autores. Junto con Michael Ash y Robert Pollin documentó lo que encontró (Herndon et al., 2014): un rango de celdas que dejaba fuera del promedio a cinco países por un error de selección; la exclusión de años de posguerra disponibles para algunos países; y un esquema de ponderación que daba a un episodio de un solo año en un país el mismo peso que a casi dos décadas en otro, sin justificarlo. Con sus correcciones, el crecimiento promedio en la categoría superior pasaba a **2,2 %**.

Conviene leer el episodio con precisión. No hubo acusación fundada de fraude. Reinhart y Rogoff reconocieron el error de planilla y disputaron la importancia de las otras decisiones. La asociación negativa entre deuda alta y crecimiento no desapareció; desapareció el umbral dramático. Y la discusión sobre la dirección causal era independiente de todo ello.

Mira ahora qué tipo de cosas fallaron. Una operación de selección invisible dentro de una fórmula. Una regla de inclusión que no estaba escrita en un lugar donde pudiera revisarse. Una decisión de ponderación indistinguible de un detalle. **Ninguno de los tres problemas es estadístico en el sentido de un curso de econometría. Los tres son de construcción del dataset.** Antes de seguir, escribe qué validación automática de tres líneas habría detectado el primero.

## 🎯 Propósito

Herndon tuvo que conseguir la planilla para descubrir qué se había hecho. Esa es la situación que quieres evitarle a quien revise tu trabajo, incluida la persona que serás tú dentro de un año, cuando alguien te pregunte por qué Perú no tiene dato en 1881 y no te acuerdes. La pregunta de esta clase es muy concreta: ¿cómo se construye una base de datos en la que los tres accidentes de Reinhart y Rogoff se habrían visto a tiempo?

Un dataset histórico se fabrica. Entre el folio de un libro de hacienda y la celda `ingresos_reales` hay una veintena de decisiones: qué ramos sumar, en qué moneda, con qué deflactor, qué hacer con el año que falta, qué territorio contar. Cualquiera de ellas puede mover el resultado más que la elección del modelo estadístico, y casi ninguna deja rastro si no te ocupas de que lo deje. Para eso vas a separar lo transcrito de lo derivado, definir cada columna en un diccionario, anotar el linaje, escribir validaciones que fallen cuando algo se rompa y medir si otra persona codifica lo mismo que tú.

Lo harás sobre la pregunta que dejaste protocolizada en [C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md): caídas fiscales y golpes de Estado. Los datos de los ejemplos y del código son sintéticos; sirven para aprender el procedimiento y ninguno es evidencia sobre ningún país. Sabrás que lo lograste cuando puedas entregar la base a alguien que no te conoce sin tener que acompañarla de una llamada telefónica.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Diseñar** un esquema de datos en capas: transcripción, codificación y tabla analítica.
2. **Organizar** variables en formato ordenado, con claves únicas y unidades explícitas.
3. **Escribir** un diccionario de datos y un registro de linaje que conecten cada valor con su fuente.
4. **Implementar** validaciones automáticas de claves, dominios, unidades y coherencia temporal.
5. **Medir** el acuerdo entre dos codificadores con kappa de Cohen e interpretar sus límites.
6. **Codificar** por separado valor, ausencia, desconocimiento y desacuerdo.
7. **Redactar** la ficha del dataset con composición, procedimientos, licencias y usos desaconsejados.

**Prerrequisitos:** protocolo de investigación ([C067](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md)), paneles sociedad-tiempo ([C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)), valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)), ETL, calidad y licencias ([C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md)). Son afines Seshat ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)) y la soberanía sobre los datos ([C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md)).

## 🧩 Conceptos clave

**Arquitectura en capas.** Es separar tu dataset en tres tablas según cuánto las has tocado: primero la transcripción, que copia la fuente tal cual; luego la codificación, donde asignas categorías; y al final la tabla analítica, que se calcula a partir de las anteriores. La prueba de que las capas existen es que puedes borrar la tabla analítica y regenerarla entera ejecutando código. Una planilla única, donde alguien pegó cifras, corrigió unas a mano y calculó promedios en la columna de al lado, mezcla todo y no tiene capas: cuando algo no cuadra, ya no hay forma de saber en qué momento se coló el problema.

**Formato ordenado.** Es una manera de organizar tablas en que cada variable ocupa una columna, cada observación una fila y cada tipo de unidad su propia tabla; la formulación es de Hadley Wickham (Wickham, 2014). Un buen indicio: si llega un año nuevo, agregas filas y no columnas. La forma típica de romperlo es la hoja con una columna por año (`1891`, `1892`, `1893`), que guarda el valor de una variable en los nombres de las columnas y hace incómodo casi cualquier cálculo.

**Clave.** Es la columna, o la combinación mínima de columnas, que identifica una fila sin ambigüedad: en nuestro proyecto, país más año. Dos filas no pueden compartirla y ninguna puede tenerla incompleta. Suele fallar por cosas pequeñas: si el país aparece a veces como «Perú» y a veces como «Peru», para el computador son dos países y tu clave ya no sirve.

**Linaje.** Es el rastro que une cada valor de tu tabla con su fuente y con las transformaciones que sufrió en el camino. Lo reconoces porque, dada cualquier celda de la tabla analítica, puedes responder tres preguntas: de qué documento viene, en qué folio o página, y qué pasos de código la calcularon. No es lo mismo que la bibliografía final de un informe, que nombra fuentes pero no te dice de cuál salió una cifra concreta.

**Acuerdo entre codificadores.** Mide cuánto coinciden dos personas que aplican el mismo manual a los mismos casos sin consultarse. La condición clave es la independencia: se codifica a ciegas una muestra y se calcula un coeficiente que descuenta las coincidencias que habría por puro azar, como la kappa de Cohen (Cohen, 1960). Que una segunda persona revise lo que hizo la primera, viéndolo, no es una medida de acuerdo: la revisión tiende a aprobar.

**Ficha del dataset.** Es el documento que cuenta de dónde viene una base y qué se puede esperar de ella: motivación, composición, cómo se recolectó, qué preprocesamiento sufrió, usos previstos y mantenimiento, en la línea propuesta por Timnit Gebru y colaboradores (Gebru et al., 2021). Su sección más reveladora es la que responde para qué no debe usarse la base. Un `README` que solo explica cómo abrir los archivos es un manual de instrucciones, no una ficha.

## 📖 Desarrollo

### Empezar por la tabla final, construir desde la primera

El diseño se hace hacia atrás. Del protocolo sale la tabla que el análisis principal necesita: en el proyecto conductor, una fila por país y año con exposición, resultado y las variables de sensibilidad. De esa tabla sale la lista de lo que hay que codificar, y de esa lista, lo que hay que transcribir. La construcción se hace hacia adelante: primero transcribir, después codificar, al final derivar.

```mermaid
flowchart TD
    A["Fuente: folio, página o archivo"] -->|transcribir sin corregir| B["Capa 1: transcripción"]
    B -->|manual de codificación| C["Capa 2: codificación"]
    M[Manual versionado] --> C
    C -->|doble codificación de una muestra| K[Informe de acuerdo]
    C -->|script de derivación| D["Capa 3: tabla analítica"]
    V[Validaciones automáticas] --> D
    D --> E{"¿Pasan todas?"}
    E -->|No| F[Corregir en la capa donde está el error]
    F --> C
    E -->|Sí| G[Congelar versión con huella]
    G --> H[Análisis del protocolo]
```

La regla de oro está en la flecha de `F`: **los errores se corrigen en la capa donde se originan**. Si una cifra fue mal transcrita, se corrige en la transcripción y se vuelve a derivar. Editar a mano la tabla analítica rompe el linaje y garantiza que el error vuelva la próxima vez que se ejecute el código.

### Capa 1: transcribir sin mejorar

La tabla de transcripción dice lo que dice la fuente, incluso cuando la fuente está equivocada. Si el libro de hacienda suma mal, se transcribe la suma errónea y se anota. Si la cifra está en pesos de 18 peniques, se guarda en esa unidad y se escribe la unidad. Si hay una mancha y se lee «4?.310», se transcribe así.

Cada fila lleva como mínimo: identificador de la fuente, localizador dentro de ella, texto o cifra tal como aparece, unidad tal como aparece, quién transcribió, en qué fecha y una columna de observaciones. Karl Broman y Kara Woo reunieron una lista breve de reglas para organizar datos en planillas que evita buena parte de los desastres habituales: un dato por celda, fechas en formato ISO, nada de información codificada en colores, nombres consistentes, ninguna celda vacía ambigua (Broman y Woo, 2018). Parecen triviales hasta que se ve qué ocurre sin ellas: Mark Ziemann, Yotam Eren y Assam El-Osta encontraron que aproximadamente una quinta parte de los artículos de genómica revisados con listas de genes en archivos suplementarios de Excel contenía nombres de genes convertidos por el programa en fechas o números (Ziemann et al., 2016). Un localizador de folio como `12-3` puede correr la misma suerte.

### Capa 2: codificar con un manual

Codificar es asignar categorías: este episodio fue un golpe intentado, este otro un motín de cuartel sin pretensión de gobierno. El instrumento es un manual con, para cada variable, definición, valores posibles, regla de decisión, tres ejemplos claros, tres casos límite resueltos y fuentes admisibles. El manual tiene número de versión, y cada celda codificada registra con qué versión lo fue.

La codificación de la exposición y la del resultado deben hacerla personas distintas siempre que sea posible, o la misma persona en momentos separados y sin tener la otra variable delante. Es la ceguera parcial prometida en el protocolo. Quien sabe que en 1924 hubo un golpe leerá de otra manera una cuenta fiscal ambigua de 1923.

El proyecto Seshat es un ejemplo a gran escala de esta capa: asistentes e investigadores traducen literatura especializada a variables codificadas, con referencias, revisión de expertos y códigos para incertidumbre y desacuerdo (Turchin et al., 2015). La controversia que se estudia en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) muestra a la vez el valor de ese aparato y lo que ocurre cuando una decisión posterior de procesamiento borra distinciones que la codificación había conservado.

### Cuatro cosas distintas que parecen una celda vacía

Una celda vacía puede significar al menos cuatro cosas, y confundirlas es uno de los errores más caros del oficio:

- **Ausencia argumentada**: hay evidencia suficiente para afirmar que no ocurrió. Valor: `0`, con justificación.
- **Desconocido**: no hay información que permita decidir. Valor: `NA_desconocido`.
- **Desacuerdo**: hay fuentes o especialistas que afirman cosas incompatibles. Valor: `NA_desacuerdo`, con ambas versiones en la capa 2.
- **No aplica**: la pregunta no tiene sentido para esa unidad, por ejemplo golpes en un año en que el país no existía como Estado. Valor: `NA_no_aplica`, y normalmente la fila no debería entrar en el denominador.

La distinción importa porque cada categoría admite un tratamiento diferente. Donald Rubin formalizó la idea de que la validez de ignorar valores faltantes depende del mecanismo que los produjo (Rubin, 1976). Si los años sin cuentas fiscales son los años de guerra civil, eliminar esas filas elimina precisamente los episodios que el estudio quiere explicar. La regla para faltantes —qué se hace con cada tipo en el análisis principal y en la sensibilidad— se escribe en el protocolo o en una adenda fechada antes de mirar el resultado.

### Capa 3: derivar con código

Deflactar, calcular variaciones, construir la indicadora de caída del 15 %, unir exposición y resultado: todo esto lo hace un script, de principio a fin, sin pasos manuales. El script es la documentación más fiel del procedimiento, y su existencia convierte preguntas difíciles («¿qué pasa si el umbral es 10 %?») en cambios de una línea.

Dos decisiones de esta capa merecen atención histórica. La **deflactación**: una caída nominal de ingresos en un año de deflación puede ser un aumento real, y viceversa; el índice de precios elegido tiene su propia incertidumbre ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)). Y el **territorio**: si el país ganó o perdió provincias, la variación de ingresos mezcla fisco y geografía, y conviene o bien reconstruir a territorio constante o bien marcar esos años.

### Validar como quien espera encontrar errores

Una validación es una afirmación que el computador puede comprobar sola sobre lo que debe ser cierto en tus datos («los ingresos son positivos»), y que corre cada vez que reconstruyes la tabla. Hay cinco familias que cubren la mayor parte de los accidentes:

1. **Claves**: no hay duplicados y no faltan combinaciones país-año esperadas.
2. **Dominios**: los ingresos son positivos, las indicadoras valen 0, 1 o un código de faltante, los años están dentro del rango.
3. **Unidades**: ninguna variación interanual supera un factor declarado sin estar marcada; los saltos de tres órdenes de magnitud suelen ser miles que se volvieron unidades.
4. **Coherencia**: si hay golpe consumado, hay golpe intentado o consumado; la suma de ramos coincide con el total dentro de una tolerancia.
5. **Conteos**: el número de filas y de países en la tabla analítica es el que debe ser. Esta es la validación que habría detectado el rango de celdas del caso de apertura.

Cuando una validación falla, hay tres salidas legítimas: corregir un error, documentar una excepción real o corregir la validación. Comentar la línea para que el script termine no figura entre ellas.

### Medir el acuerdo

Para las variables que requieren juicio se codifica dos veces, de manera independiente, una muestra de casos. El porcentaje de coincidencias engaña cuando una categoría es muy frecuente: si el 90 % de los países-año no tiene golpe, dos personas que respondieran «no» siempre coincidirían en todo. La kappa de Cohen compara el acuerdo observado $p_o$ con el esperado por azar $p_e$, calculado a partir de las frecuencias de cada codificador:

$$
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

Vale 1 con acuerdo perfecto y 0 con acuerdo igual al del azar. Tiene limitaciones conocidas, entre ellas su dependencia de la prevalencia, y para diseños con más codificadores, escalas ordinales o datos faltantes existen alternativas como el alfa de Krippendorff, que su autor expone en su manual de análisis de contenido (Krippendorff, 2004). El coeficiente es el comienzo de la conversación. Lo más valioso es la **lista de desacuerdos**, que muestra dónde el manual es ambiguo.

### Congelar, describir y entregar

Antes de correr el análisis principal se congela una versión: se calcula una huella criptográfica de la tabla analítica (una cadena corta de letras y números que cambia por completo si se altera un solo carácter del archivo), se anota con fecha y se archiva. Si después aparece un error, se publica una versión nueva con su registro de cambios; la anterior no se sobrescribe.

La entrega incluye la ficha, el diccionario, el manual, el informe de acuerdo y una licencia explícita. Los principios FAIR —datos encontrables, accesibles, interoperables y reutilizables— ofrecen la lista de verificación estándar (Wilkinson et al., 2016). Cuando los datos se refieren a pueblos indígenas o provienen de ellos, esos principios deben leerse junto con los principios CARE, que ponen en el centro el beneficio colectivo, la autoridad para controlar, la responsabilidad y la ética (Carroll et al., 2020). Que algo pueda compartirse técnicamente no contesta si debe compartirse.

## 🧮 Ejemplo trabajado

![Dos cuadrículas de 100 países-año que muestran los desacuerdos entre dos codificadoras antes y después de corregir el manual](../../assets/diagramas/clases/C068-ejemplo.svg)

El manual del proyecto conductor define «golpe intentado o consumado». Antes de codificar la serie completa, dos asistentes **ficticias**, Ana y Berta, codifican de manera independiente los mismos 100 países-año. Calculemos su acuerdo y decidamos qué hacer. Todas las cifras son inventadas.

**Paso 1. Tabla de contingencia.**

| | Berta: sí | Berta: no | Total Ana |
|---|---|---|---|
| **Ana: sí** | 9 | 7 | 16 |
| **Ana: no** | 3 | 81 | 84 |
| **Total Berta** | 12 | 88 | 100 |

**Paso 2. Acuerdo observado.** Coinciden en $9+81=90$ casos: $p_o=0{,}90$. A primera vista, excelente.

**Paso 3. Acuerdo esperado por azar.** Ana dice sí en el 16 % de los casos y Berta en el 12 %. Si respondieran independientemente con esas frecuencias, coincidirían en

$$
p_e=0{,}16\cdot 0{,}12+0{,}84\cdot 0{,}88=0{,}0192+0{,}7392=0{,}7584.
$$

**Paso 4. Kappa.**

$$
\kappa=\frac{0{,}90-0{,}7584}{1-0{,}7584}=\frac{0{,}1416}{0{,}2416}\approx 0{,}59.
$$

El 90 % de coincidencias se ha convertido en un acuerdo moderado.

**Paso 5. Mirar la clase que importa.** El estudio trata sobre los síes. Hay 19 países-año que al menos una codificadora marcó como golpe ($9+7+3$) y coinciden en 9: **menos de la mitad**. Si el resultado final depende de diferencias de diez episodios, la codificación actual no lo sostiene.

**Paso 6. Leer los desacuerdos.** Se revisan los diez casos discordantes. Seis son movimientos de guarniciones provinciales que exigieron la renuncia de un ministro sin pedir la del presidente. Tres son renuncias presidenciales bajo presión militar sin movilización de tropas. Uno es un error de año. El problema tiene dos causas identificables, y el manual no resolvía ninguna.

**Paso 7. Corregir el manual.** La versión 2 establece: cuenta como golpe la acción o amenaza explícita de fuerza por parte de actores estatales dirigida a remover al jefe del Ejecutivo; la exigencia de cambios ministeriales se codifica en una variable aparte; las renuncias bajo presión documentada sin movilización se marcan con un indicador que permitirá incluirlas y excluirlas en sensibilidad.

**Paso 8. Volver a medir en casos nuevos.** Con el manual 2 codifican otros 100 países-año, distintos de los anteriores. Resultado: ambas sí en 13, solo Ana en 2, solo Berta en 1, ambas no en 84. Entonces $p_o=0{,}97$; $p_e=0{,}15\cdot 0{,}14+0{,}85\cdot 0{,}86=0{,}752$; y

$$
\kappa=\frac{0{,}97-0{,}752}{0{,}248}\approx 0{,}88.
$$

**Paso 9. Documentar.** La ficha informa ambos valores, el cambio de manual, los tres casos límite y la decisión de recodificar con la versión 2 los primeros 100 países-año. No se informa solo el 0,88: el lector debe saber que la definición se ajustó, y que se ajustó **antes de cruzar la variable con la exposición**.

## 💻 Práctica en código

El programa construye una tabla analítica **sintética** con cinco defectos plantados, le aplica un validador de treinta líneas, calcula la kappa del ejemplo trabajado y produce la huella que identificaría la versión congelada. Solo biblioteca estándar.

```python
import hashlib

paises, anios = ["AAA", "BBB", "CCC"], range(1900, 1910)
tabla = [{"pais": p, "anio": a, "ingresos": 1000.0 + 10 * (a - 1900), "golpe": "0"}
         for p in paises for a in anios]

# Defectos plantados
tabla.pop(14)                                  # falta una fila
tabla.append(dict(tabla[3]))                   # fila duplicada
tabla[6]["ingresos"] = 1_060_000.0             # miles convertidos en unidades
tabla[20]["golpe"] = ""                        # vacio ambiguo
tabla[25]["ingresos"] = -950.0                 # ingreso negativo

CODIGOS = {"0", "1", "NA_desconocido", "NA_desacuerdo", "NA_no_aplica"}

def validar(filas, salto_max=3.0):
    errores, vistas = [], {}
    for f in filas:
        k = (f["pais"], f["anio"])
        if k in vistas:
            errores.append(f"clave duplicada: {k}")
        vistas[k] = f
        if f["golpe"] not in CODIGOS:
            errores.append(f"codigo invalido en golpe {k}: {f['golpe']!r}")
        if f["ingresos"] <= 0:
            errores.append(f"ingreso no positivo {k}: {f['ingresos']}")
    for p in paises:
        for a in anios:
            if (p, a) not in vistas:
                errores.append(f"falta la fila {(p, a)}")
            previo = vistas.get((p, a - 1))
            actual = vistas.get((p, a))
            if previo and actual and previo["ingresos"] > 0 and actual["ingresos"] > 0:
                razon = actual["ingresos"] / previo["ingresos"]
                if razon > salto_max or razon < 1 / salto_max:
                    errores.append(f"salto sospechoso {(p, a)}: factor {razon:.3g}")
    return errores

errores = validar(tabla)
print(f"{len(errores)} observaciones del validador")
for e in errores:
    print("  -", e)

def kappa(ss, sn, ns, nn):
    n = ss + sn + ns + nn
    po = (ss + nn) / n
    pa, pb = (ss + sn) / n, (ss + ns) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe)

for nombre, celdas in (("manual 1", (9, 7, 3, 81)), ("manual 2", (13, 2, 1, 84))):
    po, k = kappa(*celdas)
    print(f"{nombre}: acuerdo bruto {po:.2f}   kappa {k:.2f}")

def huella(filas):
    lineas = sorted(f"{f['pais']}|{f['anio']}|{f['ingresos']:.2f}|{f['golpe']}" for f in filas)
    return hashlib.sha256("\n".join(lineas).encode()).hexdigest()[:16]

print("huella original:   ", huella(tabla))
tabla[0]["ingresos"] += 0.01
print("huella tras tocar: ", huella(tabla))
```

Lee la lista de observaciones y empareja cada una con su defecto. Fíjate en que un solo error de unidades produce dos avisos, uno al entrar y otro al salir del valor anómalo, y en que la fila que falta no habría sido detectada por ninguna validación que mirase solo las filas presentes: hace falta declarar qué filas **deberían** existir. Las dos últimas líneas muestran que un cambio de un centavo en una celda cambia la huella por completo, que es exactamente lo que se le pide.

Extensiones. Primera: añade una validación de coherencia territorial con una tabla de años en que cada país cambió de superficie. Segunda: haz que el validador reciba las excepciones documentadas desde un diccionario con justificación y falle si una excepción carece de ella. Tercera: calcula la kappa para una tabla en que la prevalencia de golpes sea del 2 % con el mismo porcentaje bruto de acuerdo del manual 2 y explica qué ocurre.

## ⚖️ Qué sostiene la evidencia y qué no

Lo mejor establecido es que los errores de construcción de datos pueden cambiar resultados publicados e influyentes, como muestra el caso de apertura, y que la separación en capas, la derivación por código y las validaciones automáticas atrapan clases enteras de esos errores. Los casos están documentados con detalle y la lógica se puede verificar uno mismo.

Con la doble codificación pasa algo parecido, pero con una salvedad. Es práctica estándar en análisis de contenido y mejora la fiabilidad de las variables que requieren juicio. Aun así, un acuerdo alto puede lograrse con un manual que codifica de manera consistente la cosa equivocada: que dos personas coincidan muestra que miden lo mismo, no que midan lo que importa. Fiabilidad y validez son propiedades distintas.

Se discute cuánto conviene estandarizar la codificación histórica. Los proyectos comparativos grandes ganan alcance al imponer categorías comunes; muchos especialistas replican que esas categorías aplanan diferencias que eran justamente el objeto de estudio. Ninguna ficha zanja la disputa, aunque sí puede dejar escrito qué se aplanó.

Y hay un punto donde la evidencia es floja: corregir faltantes que no son aleatorios imputando valores a partir de las variables observadas. Cuando la ausencia depende del valor que falta, ningún procedimiento automático recupera esa información sin suponer algo más. Por último, un dataset bien documentado no es por eso representativo, que sea abierto no lo hace correcto, y los datos sintéticos, por bien construidos que estén, no dicen nada del pasado: sirven para probar código.

## 🌎 Desde Chile y América Latina

Construir series históricas en la región te hará toparte con cinco problemas recurrentes; conviene tenerlos en el manual desde la primera semana.

**Monedas y unidades de cuenta.** Un proyecto chileno de larga duración atraviesa pesos de distinta paridad, el escudo introducido en 1960 y el retorno al peso en 1975, con conversiones de mil a uno; uno argentino o peruano encontrará varias cadenas de reemplazos monetarios. La capa de transcripción guarda la unidad original y la conversión ocurre en la capa 3, con una tabla de conversiones que cita su fuente. Un error de tres ceros en esa tabla es exactamente el tipo de salto que la validación de unidades debe atrapar.

**Territorio.** La Guerra del Pacífico cambió de manos provincias enteras y con ellas la base fiscal de tres países. Un panel que trate «ingresos fiscales de Chile» en 1878 y en 1884 como la misma variable registrará un auge que es en buena parte geográfico, y lo mismo, con signo contrario, para Perú y Bolivia.

**Fuentes compiladas.** La compilación de Díaz, Lüders y Wagner ahorra años de trabajo para Chile y documenta sus procedimientos (Díaz et al., 2016). Usar una compilación no exime de la capa 1: se registra edición, cuadro y página, y se anota para cada serie qué tramos son observados y cuáles reconstruidos. Para varios países existen además compilaciones regionales o nacionales; cuando dos discrepan, la discrepancia es un dato y va a `NA_desacuerdo` o a un análisis de sensibilidad.

**Archivos fotografiados.** Buena parte del trabajo de tesis actual parte de miles de fotografías tomadas en archivos. El linaje debe incluir el nombre de la imagen y la signatura, y la política de entrega debe revisar qué permite la institución: con frecuencia se pueden publicar los datos transcritos y no las imágenes.

**Personas en los registros.** Expedientes judiciales, listas de detenidos o fichas policiales pueden contener nombres de personas cuyos descendientes, o ellas mismas, viven. La legislación chilena de protección de datos personales y los criterios éticos de [C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md) aplican antes de subir nada a un repositorio. Para datos sobre comunidades mapuche, aymara, rapanui u otras, la conversación sobre autoridad y beneficio de [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) ocurre antes del diseño del esquema, porque decide qué columnas deben existir.

## 🛠️ Taller y ejercicios

**Taller: sé tu propio desconocido.** Arma una primera versión de tu dataset, real o sintético, de al menos cien filas, con diccionario y script de validación. Cierra todo durante un par de días. Al volver, abre solo esos archivos, sin tus notas, y contesta por escrito: qué es una fila, de dónde sale un valor elegido al azar (usa un generador de números para elegirlo) y qué significa una celda vacía. Después sabotea una copia: introduce tres errores de tipos distintos, como una unidad cambiada, un año duplicado y un país omitido, y comprueba cuántos detecta tu validador sin que le digas dónde mirar. Corrige lo que no pudiste contestar y lo que se le escapó. **Entregable del bloque, pieza 2:** dataset congelado con huella, diccionario, manual de codificación, informe de acuerdo sobre al menos una variable (puede ser entre dos codificaciones tuyas separadas en el tiempo, declarándolo) y ficha de dos páginas. Si lo haces con otras personas, intercambien bases sin explicación oral.

**Ejercicio 1 (básico).** Una planilla tiene las columnas `pais`, `ingresos_1900`, `ingresos_1901`, `ingresos_1902`. Reorganízala en formato ordenado y di cuál es la clave.

<details>
<summary>Solución</summary>

La tabla ordenada tiene tres columnas, `pais`, `anio` e `ingresos`, con una fila por combinación de país y año. La clave es el par (`pais`, `anio`). La unidad de `ingresos` debe figurar en el diccionario, o en una columna `unidad` si varía. Añadir 1903 agrega una fila por país y no modifica la estructura.

</details>

**Ejercicio 2 (básico-intermedio).** Clasifica cada caso como ausencia argumentada, desconocido, desacuerdo o no aplica, para la variable «golpe en el año»: (a) se revisaron prensa diaria, debates parlamentarios y dos historias generales y no hay mención alguna; (b) el archivo del período se quemó y no hay otra fuente; (c) una historia lo llama golpe y otra, renuncia voluntaria; (d) el territorio era entonces parte de otro Estado.

<details>
<summary>Solución</summary>

(a) Ausencia argumentada, con la lista de fuentes revisadas como justificación: se trata de un evento que esas fuentes habrían registrado. (b) Desconocido. (c) Desacuerdo, conservando ambas versiones con sus referencias. (d) No aplica; esa fila no debe contar en el denominador de países-año en riesgo de golpe.

</details>

**Ejercicio 3 (intermedio).** Dos codificadores clasifican 200 episodios: ambos sí en 30, solo el primero en 20, solo el segundo en 10, ambos no en 140. Calcula el acuerdo bruto y la kappa.

<details>
<summary>Solución</summary>

El acuerdo bruto es $170/200=0{,}85$. El primero dice sí en $50/200=0{,}25$ y el segundo en $40/200=0{,}20$, de modo que $p_e=0{,}25\cdot 0{,}20+0{,}75\cdot 0{,}80=0{,}05+0{,}60=0{,}65$. La kappa es $(0{,}85-0{,}65)/(1-0{,}65)=0{,}20/0{,}35\approx 0{,}57$. Conviene leer los 30 desacuerdos antes de seguir codificando.

</details>

**Ejercicio 4 (intermedio-avanzado).** En el proyecto conductor faltan los ingresos fiscales de 40 países-año, y 25 de ellos corresponden a años de guerra civil. Explica qué sesgo introduce eliminar esas filas y propone un tratamiento para el análisis principal y dos de sensibilidad.

<details>
<summary>Solución</summary>

Los faltantes están asociados al desorden político, que es el fenómeno estudiado, de modo que eliminar las filas selecciona la muestra por una variable relacionada con el resultado: se perderían muchos episodios, posiblemente precedidos por caídas fiscales, y la asociación estimada podría quedar muy sesgada. Análisis principal: mantener la exposición como desconocida, informar el resultado sobre países-año con exposición observada y publicar junto a él la tasa de golpes en los años con exposición faltante. Sensibilidad: calcular cotas asignando a los 40 años primero exposición 1 y luego 0, o la combinación más desfavorable para la hipótesis; y buscar para esos años un indicador alternativo, como recaudación aduanera registrada por socios comerciales, informando su calidad.

</details>

**Ejercicio 5 (avanzado).** Escribe la especificación, en prosa precisa, de cuatro validaciones automáticas que habrían dificultado cada uno de estos accidentes: un promedio calculado omitiendo países; fechas fiscales asignadas al año equivocado; una serie en miles unida a otra en unidades; dos filas para el mismo país-año provenientes de fuentes distintas.

<details>
<summary>Solución</summary>

Primero: comparar el conjunto de identificadores de país que entra en cada agregación con una lista declarada en el manual y fallar si difieren. Segundo: exigir una columna con la fecha de inicio y de cierre del ejercicio fiscal y comprobar que la regla de asignación al año calendario se aplicó, con prueba sobre tres casos conocidos de años fiscales partidos. Tercero: exigir columna de unidad en cada fuente, prohibir uniones entre unidades distintas sin conversión explícita y marcar variaciones interanuales superiores a un factor fijado. Cuarto: comprobar unicidad de la clave país-año en la tabla analítica y obligar a que la elección entre fuentes rivales se haga en la capa 2, con la fuente descartada conservada y la regla registrada.

</details>

## ⚠️ Errores frecuentes

**Corregir en la tabla analítica.** La corrección a mano desaparece en la siguiente derivación o, peor, sobrevive sin que nadie sepa por qué ese número es distinto. Corrige siempre en la capa donde nació el error.

**Usar cero para «no sé».** Así conviertes ignorancia en evidencia de ausencia: el cero afirma que no ocurrió, y tú solo sabías que no había información. Es el error que organiza la controversia de [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md).

**Codificar la exposición mirando el resultado.** Cuando una celda es ambigua, sin mala fe la resuelves en la dirección que cuadra con lo que sabes que pasó después. Por eso las dos tareas las hacen personas distintas, o la misma en momentos separados.

**Informar solo el acuerdo bruto.** Con eventos raros, un 95 % de coincidencia puede convivir con desacuerdo en la mitad de los eventos. Informa la tabla completa.

**Seguir mejorando los datos después de ver el resultado.** Cada ronda de limpieza posterior al análisis es una oportunidad de limpiar a favor de lo que esperabas. Congela antes; si hay correcciones después, versiona e informa ambos resultados.

**Dejar la documentación para el final.** El diccionario escrito seis meses más tarde describe lo que el autor recuerda, no lo que hizo. Se escribe a medida que se crean las columnas.

## ✅ Autoevaluación y rúbrica

Abre tu propia base de datos y elige la celda que menos ganas tengas de que te pregunten. Con ella delante, intenta contestar esto de memoria, por escrito:

1. ¿Qué tres decisiones de construcción estaban detrás de la diferencia entre −0,1 % y 2,2 % en el caso de apertura?
2. ¿Por qué la transcripción debe conservar los errores de la fuente?
3. ¿Qué cuatro situaciones distintas puede esconder una celda vacía?
4. ¿Por qué un 90 % de acuerdo puede corresponder a una kappa de 0,59?
5. Toma un valor cualquiera de tu dataset y escribe su linaje completo.
6. ¿Para qué uso desaconsejarías tu dataset en su ficha?

El entregable se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Esquema y capas | 20 % | Planilla única | Tres capas, derivación por código | Regenerable desde cero con un comando |
| Diccionario y linaje | 20 % | Columnas sin definir | Definiciones y fuentes por valor | Un tercero rastrea un valor sin ayuda |
| Faltantes | 20 % | Vacíos o ceros | Cuatro códigos aplicados | Regla de tratamiento fechada con sensibilidad |
| Validación y acuerdo | 25 % | Ausentes | Validador y kappa | Desacuerdos analizados y manual revisado |
| Ficha y licencia | 15 % | Ausentes | Ficha completa | Usos desaconsejados y revisión ética |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un conjunto de datos histórico se fabrica, y cada decisión puede mover el resultado.
> - Lo que transcribes de la fuente se guarda separado de lo que interpretas y de lo que calculas.
> - Los errores se corrigen en la capa de origen y la tabla final se vuelve a generar con código.
> - «No sé» no es lo mismo que cero.
> - Seguir limpiando datos después de ver el resultado es una forma de inclinarlo.
>
> **Si te quedas con una sola idea:** de cualquier número tuyo deberías poder volver caminando hasta la fuente.
>
> 💡 **Tip:** Toma una sola celda de tu planilla e intenta explicar de dónde salió. Lo que no puedas explicar es lo que falta documentar.
>
> 💡 **Tip:** Ten a mano un color o una marca distinta para «dato faltante»; te va a ahorrar confundirlo con cero.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Reinhart, C. M., Rogoff, K. S. (2010). *Growth in a time of debt*. American Economic Review. — El artículo del caso de apertura. Leer preguntando qué regla de inclusión y qué ponderación hay detrás de cada promedio.
- Herndon, T., Ash, M., Pollin, R. (2014). *Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff*. Cambridge Journal of Economics. — La reconstrucción crítica. Leer la sección que separa los tres problemas.
- Wickham, H. (2014). *Tidy data*. Journal of Statistical Software. — Formulación del formato ordenado. Leer las primeras secciones con los ejemplos.
- Broman, K. W., Woo, K. H. (2018). *Data organization in spreadsheets*. The American Statistician. — Reglas prácticas para planillas. Aplicar como lista de verificación.
- Ziemann, M., Eren, Y., El-Osta, A. (2016). *Gene name errors are widespread in the scientific literature*. Genome Biology. — Un accidente silencioso de software a escala. Artículo breve.
- Turchin, P., Brennan, R., Currie, T. E., et al. (2015). *Seshat: The global history databank*. Cliodynamics. — Diseño de una base histórica codificada a gran escala. Leer el procedimiento de codificación.
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika. — Fundamento de la distinción entre mecanismos de faltantes. Lectura técnica y opcional.
- Cohen, J. (1960). *A coefficient of agreement for nominal scales*. Educational and Psychological Measurement. — Definición original de kappa. Breve.
- Krippendorff, K. (2004). *Content Analysis: An Introduction to Its Methodology*. Sage. — Manual de referencia sobre codificación y fiabilidad. Consultar los capítulos de fiabilidad.
- Gebru, T., Morgenstern, J., Vecchione, B., et al. (2021). *Datasheets for datasets*. Communications of the ACM. — Plantilla para la ficha. Usar sus preguntas en el taller.
- Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Principios de entrega y reutilización. Leer la tabla de principios.
- Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). *The CARE Principles for Indigenous Data Governance*. Data Science Journal. — Gobernanza de datos indígenas. Obligatoria para proyectos sobre pueblos originarios.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras*. Ediciones UC. — Compilación de series chilenas con documentación de fuentes. Ejemplo de linaje a gran escala.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C067 · Pregunta, revisión sistemática y protocolo](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md) | [Bloque B12](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C069 · Proyecto comparativo y modelos rivales →](../B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md) |

🧪 **Práctica del bloque B12:** [Laboratorio](../../labs/B12.md) · [Notebook](../../notebooks/B12.md) · [Evaluación](../../evaluacion/B12.md)
