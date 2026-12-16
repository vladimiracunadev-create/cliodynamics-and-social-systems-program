<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C073 · De Ibn Jaldún a Turchin: genealogía de las leyes de la historia](../B01-fundamentos-y-epistemologia/C073-de-ibn-jaldun-a-turchin.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C008 · Seshat y codificación histórica →](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C007 · Fuentes primarias y secundarias

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la crítica de fuentes es un procedimiento establecido del oficio histórico; lo que se discute en cada caso es su aplicación, sobre todo cuando el resultado es una cifra.

![Mapa de la clase C007](../../assets/diagramas/clases/C007.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cuánto le puedes creer a una cifra del pasado. Antes de llegar a tu planilla, ese número pasó por alguien que lo anotó con sus propios intereses, y por copias, ediciones y resúmenes. La clase te enseña a recorrer esa cadena hacia atrás.
>
> **Piénsalo así.** Es como una receta de la bisabuela que te llegó por un audio de tu tía, que se la escuchó a tu mamá. Antes de echarle «tres tazas» de algo, quieres saber quién midió, con qué taza y quién pudo haberse equivocado al repetirla.
>
> **Al terminar vas a poder** mirar una cifra histórica y decir quién la produjo, qué contaba, a quién dejaba fuera y para qué sirve.
<!-- /intro -->

## 🎯 Propósito

Toda base de datos histórica comienza con alguien que escribió algo por razones propias. Entre ese acto y la celda de una hoja de cálculo median un escribano, un intérprete, un archivo, un incendio que no ocurrió o que sí ocurrió, un editor del siglo XX, un historiador que resumió y un investigador con prisa que copió el resumen. Esta clase enseña a recorrer esa cadena en sentido inverso y a decidir, con criterios explícitos, qué puede sostener un número que viene del pasado.

La decisión de investigación que habilita es la siguiente: **dada una cifra histórica que quieres incorporar a un análisis cuantitativo, establecer qué contó quien la produjo, a quién dejó fuera, con qué interés lo hizo y por cuántas manos pasó antes de llegar a ti, y convertir esas cuatro respuestas en campos de tu base de datos**. La última parte es la que distingue a un curso de cliodinámica de un curso general de método histórico. Un historiador puede llevar la crítica de fuentes en la prosa, con matices y notas al pie. Un analista que alimenta un modelo pierde toda la prosa en el momento de ejecutar el código. Si la advertencia no viaja como variable, no viaja.

El material de trabajo será el caso conductor del bloque: la población y el tributo de los Andes centrales en los siglos XVI y XVII. Es un caso privilegiado para aprender porque reúne fuentes administrativas ricas, productores con intereses opuestos, registros indígenas en cuerdas anudadas, ediciones modernas de calidad desigual y una literatura secundaria que ha producido estimaciones de población separadas por un orden de magnitud. Al final de la clase deberías poder mirar la frase «la población andina cayó un tanto por ciento» y preguntar, antes de discutirla, de qué dos documentos salen el numerador y el denominador.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** un documento como fuente primaria o secundaria *respecto de una pregunta determinada*, y justificar por qué la misma obra puede ser ambas cosas.
2. **Aplicar** la crítica externa y la crítica interna a un registro tributario colonial, produciendo una ficha de procedencia completa.
3. **Trazar** la cadena de transmisión de una cifra desde su producción hasta una publicación actual e identificar los eslabones donde pudo alterarse.
4. **Distinguir** testimonios independientes de testimonios dependientes y calcular cuántas observaciones efectivas aporta un conjunto de citas.
5. **Separar** población contada, población obligada a tributar y población residente, y escribir los factores de conversión que se asumen al pasar de una a otra.
6. **Implementar** en Python un registro de afirmaciones con procedencia que detecte dependencia entre testimonios.
7. **Redactar** una nota metodológica que declare qué uso cuantitativo admite una fuente y cuál no.

**Prerrequisitos:** ninguno de carácter técnico. Ayuda haber cursado la introducción a la cliodinámica (C001) y la clase sobre historia, cliometría y ciencias sociales (C002). Para la práctica basta saber leer un programa corto en Python.

## 🧭 Agenda

| Tramo | Actividad | Minutos |
|---|---|---|
| 1 | Caso de apertura: dos números para una misma provincia | 20 |
| 2 | Conceptos: procedencia, críticas externa e interna, dependencia | 25 |
| 3 | Desarrollo: oficio, cadena de transmisión, registros andinos, frontera | 45 |
| 4 | Ejemplo trabajado: de tributarios a habitantes | 25 |
| 5 | Balance de evidencia y lectura desde Chile | 20 |
| 6 | Cierre: preparación del taller de fichas | 15 |
| Práctica | Registro de procedencia en Python y taller documental | 120 |

## 🏛️ Caso de apertura

En 1567 el funcionario Garci Diez de San Miguel recorrió por encargo del gobierno colonial la provincia de Chucuito, en la orilla occidental del lago Titicaca, territorio del antiguo señorío lupaqa. Su misión tenía un propósito fiscal explícito: averiguar cuánta gente había, de qué vivía y cuánto podía tributar a la Corona. Interrogó a autoridades indígenas, a religiosos, a españoles residentes, y levantó un documento extenso que fue publicado en Lima en 1964 en la edición de Waldemar Espinoza Soriano (Diez de San Miguel, 1964). John Murra hizo de esa visita una de las piezas centrales de la etnohistoria andina (Murra, 1975).

Entre lo que la visita recoge hay un contraste que sirve para abrir el bloque entero. Por un lado aparece el recuerdo de un recuento de época inca, conservado en quipu y declarado ante el visitador, que atribuía a la provincia del orden de veinte mil unidades tributarias. Por otro, el conteo colonial arroja una cifra sensiblemente menor, del orden de quince mil, con totales que cambian según qué partidas y qué grupos se sumen: que el total dependa de a quién se incluya ya es parte del problema. Trabajamos aquí con magnitudes redondeadas a propósito: la lección no depende del último dígito, y antes de usar un dígito habría que ir a la edición.

Un analista apresurado hace la resta y escribe: «la población de Chucuito cayó alrededor de un 25 % entre el fin del dominio inca y 1567». Detengámonos a enumerar lo que esa frase supone. Supone que la unidad contada por el quipucamayoc y la unidad contada por el escribano son la misma. Supone que la provincia tenía el mismo perímetro, cuando los lupaqa mantenían gente en valles de la costa y en tierras bajas orientales. Supone que el testimonio oral sobre el contenido de un quipu, traducido décadas después por un intérprete y puesto por escrito por un tercero, transmite el número sin alteración. Supone que quienes declararon no tenían motivo para inflar la cifra antigua o deprimir la presente, cuando una población presente pequeña era un argumento para pagar menos. Y supone que la diferencia, si fuese real, corresponde a muertes, cuando puede corresponder a huidas, a ocultamientos o a cambios en quién estaba obligado.

Nada de esto vuelve inútil el documento. Lo vuelve interesante. La visita es evidencia excelente de que en 1567 había una negociación fiscal en la que el tamaño de la población era objeto de disputa, evidencia buena de las categorías con que se contaba y evidencia más débil del número de personas vivas. Aprender a graduar así, pregunta por pregunta, es el contenido de la clase.

## 🧩 Conceptos clave

**Fuente primaria relativa a una pregunta.** Un testimonio es primario cuando fue producido por quien tuvo acceso directo a aquello sobre lo que se pregunta, o dentro del proceso que se estudia. *Definición operacional:* se puede nombrar el acto de observación o de registro que conecta al productor con el hecho. *Contraejemplo:* la crónica de un autor que escribe en 1613 sobre la demografía de 1520 es fuente primaria para estudiar qué se pensaba en 1613 y fuente secundaria para la población de 1520.

**Procedencia.** Es la historia del documento como objeto: quién lo produjo, para quién, dónde se conservó, por qué manos pasó y en qué forma lo consultas. *Definición operacional:* se pueden llenar los campos productor, fecha de producción, institución destinataria, repositorio y versión consultada. *Contraejemplo:* «según los censos coloniales» no es una procedencia, porque no permite a otra persona llegar al mismo papel.

**Crítica externa.** Evalúa la autenticidad y la integridad del testimonio antes de interpretar lo que dice: si es original, copia o resumen, si está completo, si la fecha es la que declara. *Definición operacional:* se comparan soporte, firmas, referencias cruzadas y, cuando existen, otras copias. *Contraejemplo:* que un documento sea auténtico no dice nada sobre si sus cifras son correctas; un original impecable puede contener un fraude fiscal impecable.

**Crítica interna.** Evalúa la credibilidad del contenido: qué podía saber el productor, qué le convenía decir y si el texto es coherente consigo mismo. *Definición operacional:* para cada afirmación cuantitativa se identifican capacidad de observación, interés y controles aritméticos disponibles. *Contraejemplo:* descartar todas las cifras de un funcionario porque tenía intereses no es crítica interna; la crítica estima la dirección probable del sesgo y busca un testigo con el interés opuesto.

**Dependencia entre testimonios.** Dos fuentes son dependientes cuando una toma la información de la otra o ambas la toman de una tercera. *Definición operacional:* se dibuja el grafo de derivación y se cuentan las raíces; el número de raíces distintas acota el número de testimonios independientes. *Contraejemplo:* cinco manuales que dan la misma cifra para la población del Tawantinsuyu pueden remitir todos a una sola estimación, de modo que su coincidencia no la confirma.

**Universo de registro.** Es el conjunto de personas, bienes o eventos que el procedimiento estaba diseñado para captar. *Definición operacional:* se escribe la regla de inclusión en una frase que permita decidir, para una persona hipotética, si aparecería en el documento. *Contraejemplo:* un padrón de tributarios no es un censo de población: una mujer viuda de sesenta años existía, podía trabajar y podía no figurar en la columna que se suma.

## 📖 Desarrollo

### Origen intelectual: del documento auténtico al documento interrogado

La crítica de fuentes moderna desciende de dos tradiciones. La primera es filológica y jurídica: desde el humanismo del siglo XV y la diplomática del XVII se desarrollaron técnicas para establecer si un texto era lo que decía ser. La segunda es la historiografía profesional del siglo XIX, que convirtió esas técnicas en la base de una disciplina y confió, a veces en exceso, en que el archivo estatal depurado entregaría los hechos.

El giro que más importa para un analista de datos lo formuló con claridad Marc Bloch en su libro póstumo sobre el oficio del historiador (Bloch, 1949). Bloch distingue entre los testimonios voluntarios, escritos para informar o convencer, y los testigos a pesar suyo, producidos para otro fin y que revelan cosas que su autor no pretendía contar. Un registro de tributos fue escrito para cobrar; nosotros lo leemos para saber cuántos hermanos solían convivir en un hogar, qué edades se redondeaban o qué pueblos cambiaron de lugar. Esta lectura a contrapelo es la que hace posible la historia cuantitativa. Y trae su propia regla: cuanto más se aleja nuestra pregunta del propósito original del documento, más supuestos hay que declarar.

La fuente, además, no precede a la pregunta: un mismo objeto se vuelve fuente de cosas diferentes según qué se le pida. De ahí que la distinción entre primario y secundario sea relacional. La introducción de Cook a su edición de la tasa de Toledo es literatura secundaria sobre la visita general de la década de 1570 y es fuente primaria para una historia de la demografía histórica peruana en los años setenta del siglo XX.

### Mecanismo: cómo se produce un número

Conviene pensar la cifra histórica como la salida de un proceso generador con cinco etapas. En la primera, una institución define una categoría: tributario, indio originario, forastero, reservado. En la segunda, unos agentes aplican la categoría sobre el terreno, con información parcial y frente a personas que reaccionan a ser contadas. En la tercera, un escribano fija el resultado por escrito, suma, resume y copia. En la cuarta, el papel sobrevive o no, y si sobrevive queda en un archivo cuya lógica de ordenación hace más fácil encontrar unas cosas que otras. En la quinta, un investigador moderno transcribe, edita, agrega y publica.

Cada etapa tiene su patología característica. La primera produce discontinuidades falsas cuando la categoría cambia. La segunda produce subregistro diferencial, mayor donde esconderse es más fácil o más rentable. La tercera produce errores de copia y de suma, con una firma reconocible: dígitos trocados, totales que no cierran, renglones repetidos. La cuarta produce sesgo de supervivencia. La quinta produce errores de edición y, sobre todo, pérdida de las advertencias.

```mermaid
flowchart TD
    A[Poblacion residente] --> B[Categoria fiscal aplicada]
    B --> C[Conteo sobre el terreno]
    K[Intereses de caciques, encomenderos y funcionarios] --> C
    C --> D[Padron original]
    D --> E[Copias y resumenes]
    E --> F{Sobrevive}
    F -->|No| G[Laguna documental]
    F -->|Si| H[Archivo]
    H --> I[Edicion moderna]
    I --> J[Sintesis historiografica]
    J --> L[Cifra en tu base de datos]
    I -->|Cita directa| L
    L --> M[Modelo]
```

El diagrama enseña algo que la prosa suele diluir: hay dos caminos hasta la celda `L`, uno por la edición y otro por la síntesis, y el segundo hereda todos los errores del primero y añade los propios. Cuando puedas elegir, acorta el camino. Cuando no puedas, registra cuál tomaste.

### Los registros andinos y sus productores

El corpus para el caso conductor puede ordenarse en cuatro familias, cada una con un perfil de sesgo distinto.

La primera son las **visitas**, inspecciones administrativas con interrogatorio y conteo. Además de la de Chucuito, es fundamental la que Iñigo Ortiz de Zúñiga hizo en 1562 en la región de Huánuco, que describe unidades domésticas con un detalle excepcional (Ortiz de Zúñiga, 1967). Su fuerza es la granularidad. Su debilidad, la cobertura: conocemos bien algunos lugares porque sus visitas sobrevivieron, y nada garantiza que esos lugares sean representativos.

La segunda son las **tasas y retasas**, que fijan la obligación fiscal. La visita general ordenada por el virrey Francisco de Toledo entre 1570 y 1575 produjo el conjunto más amplio, del que Noble David Cook editó una parte importante, sin la región situada al norte de Lima (Cook, 1975). Su fuerza es la cobertura y la relativa homogeneidad del procedimiento. Su debilidad es que la variable de interés para el productor era la obligación, y la población aparece en función de ella.

La tercera son los **registros parroquiales y las revisitas** posteriores, que permiten seguir cambios pero están atravesados por la movilidad: un indígena que abandonaba su pueblo podía pasar a la categoría de forastero y salir de la base tributaria de origen sin salir del mundo de los vivos (Sánchez-Albornoz, 1978).

La cuarta son los **quipus** y los testimonios basados en ellos. Los quipus eran instrumentos de registro en cuerdas anudadas con notación decimal, y el análisis de conjuntos hallados en Puruchuco, cerca de Lima, muestra cuerdas cuyos valores se agregan jerárquicamente de un quipu a otro (Urton y Brezine, 2005). Su uso se insertaba además en prácticas de autoridad y de rendición de cuentas que no se dejan reducir a un libro de contabilidad. Para el analista, la consecuencia es que una cifra «de quipu» suele ser en realidad la cifra de una lectura oral de un quipu, hecha en un momento colonial y por personas con posición en esa coyuntura.

A estas cuatro familias se suman las **crónicas**, que aportan totales llamativos y deben usarse con la mayor cautela para fines cuantitativos. Sus autores se copiaban con frecuencia unos a otros y proyectaban categorías europeas sobre lo que describían. Que tres cronistas den una magnitud parecida para un ejército inca puede significar que dos leyeron al tercero.

### Medición: de la ficha a los campos

La crítica se vuelve operativa cuando produce columnas. Proponemos un esquema mínimo de nueve campos para cualquier afirmación cuantitativa histórica que entre a una base:

1. `valor` y `unidad`, con la unidad en el vocabulario de la fuente («tributarios», no «personas»).
2. `fecha_referencia`, el momento al que se refiere la cifra, distinto de `fecha_produccion`, el momento en que se escribió.
3. `lugar`, con el topónimo original y, aparte, la correspondencia moderna propuesta.
4. `productor` e `institucion`.
5. `universo`, la regla de inclusión en una frase.
6. `interes`, la dirección en la que al productor le convenía errar, con los valores «al alza», «a la baja», «ambigua» o «desconocida».
7. `tipo_testimonio`: observación, declaración de tercero, copia, resumen, estimación retrospectiva o estimación moderna.
8. `deriva_de`, el identificador de la afirmación de la que depende, o vacío si es raíz.
9. `version_consultada`, con la edición o la signatura.

Dos campos hacen la mayor parte del trabajo estadístico. El campo `deriva_de` permite contar testimonios independientes, y por tanto evitar que la redundancia bibliográfica se confunda con precisión. Si promedias cinco cifras que descienden de una misma raíz, el error estándar de tu promedio será ficticio: tienes una observación repetida cinco veces. El campo `interes` permite formar cotas. Cuando dispones de una cifra producida por alguien que ganaba inflando y otra por alguien que ganaba reduciendo, la verdad relativa a ese universo tiene razones para estar entre ambas. No es un teorema, porque los dos pueden errar en la misma dirección por otras causas, pero es un supuesto declarable y falsable.

### Variantes: qué cambia con el tipo de pregunta

No todas las preguntas exigen la misma calidad de fuente, y conviene distinguir tres usos. Para **niveles** (¿cuánta gente había?) se necesitan universo conocido y factor de cobertura, y es el uso más exigente. Para **razones internas** (¿qué fracción de los varones adultos estaba reservada por edad?) basta con que el subregistro afecte de modo parecido a numerador y denominador, lo cual es menos exigente aunque no trivial. Para **cambios** (¿cayó o subió?) se necesita que el procedimiento de medición se haya mantenido entre dos fechas, o que se pueda modelar cómo cambió; un sesgo constante se cancela en la razón, un sesgo que evoluciona se disfraza de historia.

Esta tipología explica por qué una misma fuente puede ser excelente y pésima. La visita de Ortiz de Zúñiga es muy buena para composición de hogares en los pueblos visitados, mediocre para el nivel de población de la región y casi inútil, por sí sola, para una tasa de cambio demográfico.

### Frontera: poder, silencio y lectura automatizada

Dos discusiones actuales tensan el método. La primera es sobre el poder en el archivo. Michel-Rolph Trouillot argumentó que los silencios se introducen en cuatro momentos: al hacer las fuentes, al reunirlas en archivos, al recuperarlas en narrativas y al asignarles significado retrospectivo (Trouillot, 1995). En su versión fuerte, el argumento advierte que corregir el subregistro con un factor multiplicativo puede dar apariencia de neutralidad a un archivo cuya forma misma es resultado de una relación de dominación. La respuesta cuantitativa razonable consiste en modelar la producción del registro como parte del objeto de estudio y en reportar qué poblaciones no admiten estimación con ese corpus.

La segunda discusión es técnica. El reconocimiento de texto manuscrito y los modelos de lenguaje permiten extraer cifras de miles de folios en poco tiempo (véase C089 para su evaluación). La ganancia es real y el riesgo también: un sistema que normaliza «tributarios», «indios de tasa» y «ánimas» a una columna llamada `poblacion` comete a escala industrial el error que esta clase intenta prevenir. La regla es la misma de siempre, trasladada: la extracción automática produce transcripciones candidatas con su localización en la imagen, y la asignación de unidad y universo sigue siendo una decisión auditada.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C007](../../assets/diagramas/clases/C007-ejemplo.svg)

Trabajaremos con un repartimiento **ficticio**, San Pedro de Ejemplo, para que todas las cifras puedan manipularse sin atribuir nada a un documento real. La pregunta es: ¿cuántos habitantes tenía en 1575?

Disponemos de cuatro afirmaciones:

| ID | Afirmación (ficticia) | Tipo | Deriva de |
|---|---|---|---|
| A | Retasa de 1575: 800 tributarios | Observación administrativa | — |
| B | Relación de un corregidor, 1586: «había ochocientos indios de tasa» | Copia | A |
| C | Padrón parroquial de 1576: 3.900 «ánimas de confesión» | Observación eclesiástica | — |
| D | Manual de 1990: 4.000 habitantes hacia 1575 | Estimación moderna | A |

**Paso 1. Contar raíces.** Hay cuatro afirmaciones y dos raíces: A y C. B repite A y D multiplica A por cinco. Citar «cuatro fuentes concordantes» sería falso: hay dos testimonios independientes.

**Paso 2. Fijar universos.** A cuenta varones obligados a tributar, grosso modo entre 18 y 50 años y no exentos. C cuenta personas en edad de confesarse, lo que excluye a los niños pequeños. Ninguno de los dos cuenta habitantes. Se necesita un factor de conversión para cada uno.

**Paso 3. Convertir con rangos, no con puntos.** Modelo didáctico: sea $H$ la población residente, $T$ los tributarios registrados, $c$ la fracción de tributarios efectivos que el padrón captó y $m$ el número de habitantes por tributario efectivo. Entonces

$$
H_A=\frac{T}{c}\cdot m.
$$

Tomemos $c$ entre 0,80 y 0,95 y $m$ entre 4,0 y 5,5, ambos rangos ficticios. Con $T=800$, la cota inferior es

$$
\frac{800}{0{,}95}\cdot 4{,}0\approx 3.368,
$$

y la superior es

$$
\frac{800}{0{,}80}\cdot 5{,}5 = 5.500.
$$

Para C, sea $s$ la fracción de la población en edad de confesión, ficticiamente entre 0,70 y 0,82, y supongamos cobertura parroquial entre 0,90 y 1. Entonces $H_C = 3.900/(s\cdot k)$, con $k$ la cobertura. El mínimo se alcanza con $s=0{,}82$ y $k=1$, unos 4.756 habitantes; el máximo, con $s=0{,}70$ y $k=0{,}90$, unos 6.190.

**Paso 4. Intersecar.** Si ambos modelos de conversión son correctos, la población debe pertenecer a los dos intervalos:

$$
[3.368;\ 5.500]\cap[4.756;\ 6.190]=[4.756;\ 5.500].
$$

El segundo testimonio independiente ha reducido el intervalo desde un ancho de unos 2.100 habitantes a uno de unos 740. La afirmación D, con sus 4.000 habitantes, queda fuera de la intersección: su multiplicador de cinco, aplicado sin corrección por subregistro, es incompatible con el padrón parroquial bajo nuestros supuestos.

**Paso 5. Identificar qué sostiene la conclusión.** La cota inferior de la intersección depende enteramente de $s\le 0{,}82$ y de $k\le 1$. Si el párroco hubiese incluido a niños, por ejemplo porque cobraba en función de las ánimas declaradas e infló la lista, $k$ podría ser mayor que uno y la cota inferior bajaría. El campo `interes` de C debe registrar «al alza» como posibilidad, y el análisis debe repetirse con $k$ hasta 1,10, lo que lleva la cota inferior a unos 4.324.

**Paso 6. Redactar.** «San Pedro de Ejemplo tenía en 1575-76 entre unos 4.300 y 5.500 habitantes, a partir de dos testimonios independientes y bajo los rangos de conversión declarados en la tabla de supuestos. La cifra de 4.000 que circula en la literatura secundaria deriva de la retasa y no constituye evidencia adicional». La frase es más larga que «tenía 4.000 habitantes». Contiene todo lo que un lector necesita para discrepar con fundamento.

## 💻 Práctica en código

El programa implementa los pasos 1 a 4. Representa cada afirmación con su campo `deriva_de`, resuelve recursivamente la raíz de cada una, cuenta testimonios independientes y propaga los rangos de conversión por aritmética de intervalos. Incluye un control de ciclos, porque en una base real es posible codificar por error que A deriva de B y B de A, algo que además ocurre en la historiografía cuando dos autores se citan mutuamente.

```python
afirmaciones = {
    "A": {"desc": "Retasa 1575, 800 tributarios", "deriva_de": None},
    "B": {"desc": "Relacion de corregidor 1586", "deriva_de": "A"},
    "C": {"desc": "Padron parroquial 1576, 3900 animas", "deriva_de": None},
    "D": {"desc": "Manual 1990, 4000 habitantes", "deriva_de": "A"},
    "E": {"desc": "Articulo 2005 que cita el manual", "deriva_de": "D"},
}

def raiz(clave):
    vistos = []
    while afirmaciones[clave]["deriva_de"] is not None:
        if clave in vistos:
            raise ValueError(f"ciclo de citas: {vistos}")
        vistos.append(clave)
        clave = afirmaciones[clave]["deriva_de"]
    return clave, len(vistos)

grupos = {}
for k in afirmaciones:
    r, saltos = raiz(k)
    grupos.setdefault(r, []).append((k, saltos))
    print(f"{k}: {afirmaciones[k]['desc']:<38} raiz={r}  eslabones={saltos}")
print(f"\nAfirmaciones: {len(afirmaciones)}   Testimonios independientes: {len(grupos)}")

def intervalo_tributo(t, c=(0.80, 0.95), m=(4.0, 5.5)):
    return t / c[1] * m[0], t / c[0] * m[1]

def intervalo_animas(a, s=(0.70, 0.82), k=(0.90, 1.00)):
    return a / (s[1] * k[1]), a / (s[0] * k[0])

for kmax in (1.00, 1.10, 1.25):
    ia = intervalo_tributo(800)
    ic = intervalo_animas(3900, k=(0.90, kmax))
    bajo, alto = max(ia[0], ic[0]), min(ia[1], ic[1])
    estado = f"{bajo:7.0f} a {alto:5.0f}" if bajo <= alto else "incompatibles"
    print(f"k_max={kmax:.2f}  retasa=[{ia[0]:.0f}, {ia[1]:.0f}]  "
          f"parroquia=[{ic[0]:.0f}, {ic[1]:.0f}]  interseccion: {estado}")
```

La primera parte de la salida asigna a cada afirmación su raíz y el número de eslabones que la separan de ella. El artículo de 2005 está a dos pasos de la retasa: parece bibliografía reciente y es la misma observación de 1575. El recuento final dice cinco afirmaciones y dos testimonios.

La segunda parte hace un análisis de sensibilidad sobre la cobertura máxima del padrón parroquial. Con `k_max` igual a 1,00 se obtiene la intersección del paso 4; al permitir inflación del 10 % o del 25 % la cota inferior desciende, mientras que la superior, que proviene de la retasa, no se mueve. Esa asimetría es información útil: indica que para afinar el extremo alto hay que investigar $c$ y $m$, y para afinar el bajo hay que investigar la práctica del párroco. Prueba a cambiar `m` a `(3.0, 3.8)` y observa cuándo aparece el mensaje de incompatibilidad. Dos testimonios que no se intersecan no son un fracaso del método: avisan de que al menos un supuesto de conversión es falso.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la población indígena de los Andes centrales sufrió una caída muy grande durante el primer siglo posterior a la invasión española. La conclusión no depende de una fuente ni de una familia de fuentes: aparece en la comparación de tasas y revisitas, en series regionales construidas con documentos distintos y en el testimonio coincidente de productores con intereses diversos, y fue sistematizada para el Perú por Cook (1981).

**Sostiene moderadamente** la forma regional de esa caída, con un colapso más severo en buena parte de la costa que en la sierra alta. El patrón es consistente con lo que se sabe de ecología de enfermedades y de presión colonial, pero la cobertura documental difiere entre regiones, de modo que parte del contraste puede reflejar diferencias en la calidad del registro.

**Es materia de debate** la magnitud total. Las estimaciones de población en vísperas de la invasión han variado enormemente: Rowe propuso una cifra del orden de seis millones para el conjunto del dominio inca (Rowe, 1946), Cook trabajó con alrededor de nueve millones para el territorio del Perú y Dobyns defendió para el área andina valores superiores a los treinta millones (Dobyns, 1966). Buena parte de la divergencia procede de supuestos sobre tasas de despoblación aplicados hacia atrás desde conteos coloniales, es decir, de factores de conversión. Cuando alguien te ofrezca un porcentaje de caída con dos cifras significativas, pregunta cuál de estos denominadores usó.

**También se debate** qué parte de la disminución registrada corresponde a mortalidad, qué parte a migración y cambio de categoría y qué parte a ocultamiento. Los trabajos sobre forasteros muestran que la salida de la condición de originario fue un fenómeno masivo en algunas regiones y periodos (Wightman, 1990). Esto no convierte la catástrofe en un artefacto. Cambia la descomposición del cambio observado, que es justamente lo que un modelo estructural-demográfico querría usar.

**No sostiene** que un padrón tributario pueda leerse como censo aplicando un multiplicador único para todo el virreinato; que la coincidencia de cifras en la literatura secundaria constituya confirmación; ni que las cifras atribuidas a quipus sean registros incaicos directos. Tampoco sostiene la posición escéptica extrema, según la cual de fuentes interesadas no puede extraerse ninguna magnitud. El ejemplo trabajado muestra lo contrario: con universos explícitos y rangos declarados se obtienen intervalos informativos, y se sabe qué los haría cambiar.

## 🌎 Desde Chile y América Latina

Para Chile el problema tiene una geografía propia. En el valle central y el Norte Chico existen visitas, tasas y registros de encomienda que permiten algunos ejercicios análogos a los peruanos. Al sur del Biobío, durante la mayor parte del periodo colonial no hubo un aparato fiscal hispano capaz de empadronar a la población mapuche, porque no la gobernaba. Lo que existe son informes militares, cartas de gobernadores, relaciones de misioneros y actas de parlamentos, producidos por actores que con frecuencia tenían razones para exagerar el número de enemigos, de convertidos o de aliados. Cruzar ese tipo de documentación con testimonios y memoria mapuche es la manera de incorporar productores distintos del Estado.

La consecuencia para una base de datos chilena es concreta: la disponibilidad de cifras está correlacionada con el control estatal. Un panel que relacione «capacidad fiscal» con «población registrada» encontrará una asociación positiva en parte por construcción, porque donde no había Estado no había quien contara. El campo `universo` debe distinguir entre población sometida a registro y población estimada desde fuera.

En el resto de América Latina la lección se repite con variantes: matrículas de tributarios en Nueva España, padrones de misiones en el Paraguay, listas de esclavizados en Brasil, cuyo productor contaba propiedad. En todos los casos la primera pregunta es la misma que en Chucuito, y la segunda también: qué le convenía a quien escribió. Cuando los descendientes de quienes fueron contados son comunidades vivas, se agrega una tercera, sobre quién decide el uso de esos registros, que se trata en C094 y, desde el ángulo de las licencias, en C012.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, grupos de tres): la biografía de una cifra.** Cada grupo elige una cifra de población, tributo, precios o bajas militares anterior a 1850 que aparezca en un manual universitario o en una enciclopedia. La tarea es reconstruir su biografía hacia atrás: seguir las notas al pie hasta donde sea posible, dibujar el grafo de derivación y llenar los nueve campos del esquema para cada nodo. El entregable tiene tres partes: el grafo; una tabla con los campos; y un párrafo de no más de 150 palabras que diga qué uso cuantitativo admite la cifra (nivel, razón interna, cambio o ninguno). Si la cadena se corta porque una obra no cita su fuente, ese corte es un resultado y se reporta. Al final, cada grupo presenta en cinco minutos el eslabón que más alteró la cifra o sus advertencias.

**Ejercicio 1 (básico).** Indica para qué pregunta es primaria y para qué pregunta es secundaria cada obra: (a) la visita de Chucuito de 1567; (b) el libro de Cook de 1981; (c) un manual escolar peruano de 1950.

<details>
<summary>Solución</summary>

(a) Primaria para el procedimiento y la negociación fiscal de 1567; respecto de la población de la época inca es, en el mejor caso, un testimonio retrospectivo. (b) Secundaria para la demografía de 1520-1620; primaria para estudiar la demografía histórica como disciplina en torno a 1980. (c) Secundaria, y probablemente de tercer grado, para el siglo XVI; primaria para una investigación sobre cómo se enseñaba la conquista en el Perú de mediados del siglo XX.

</details>

**Ejercicio 2 (básico-intermedio).** Seis libros dan la cifra de 12.000 soldados para una batalla. Cuatro citan al quinto, el quinto cita a un cronista y el sexto cita a otro cronista que, según su editor, copió capítulos enteros del primero. ¿Cuántos testimonios independientes hay?

<details>
<summary>Solución</summary>

A lo sumo uno, si el pasaje de la batalla está entre los capítulos copiados; dos, si no lo está. Los seis libros no aportan seis observaciones. Lo correcto es registrar «una raíz segura y una posible, pendiente de cotejar el pasaje» y correr el análisis de ambas maneras si el resultado depende de ello.

</details>

**Ejercicio 3 (intermedio).** Un padrón ficticio registra 1.200 tributarios en 1575 y otro, del mismo lugar, 900 en 1600. La cobertura fue de 0,95 en la primera fecha. Calcula la variación porcentual de tributarios efectivos si la cobertura en 1600 fue (a) 0,95 y (b) 0,75. ¿Qué concluyes?

<details>
<summary>Solución</summary>

(a) Con cobertura constante, el sesgo se cancela: $900/1200-1=-25\,\%$. (b) Los tributarios efectivos pasan de $1200/0{,}95\approx 1263$ a $900/0{,}75=1200$, una caída de alrededor del 5 %. El mismo par de documentos es compatible con una caída del 25 % o del 5 %. Para afirmar un cambio hay que defender la estabilidad de la cobertura o medirla.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña el campo `interes` para tres productores de cifras sobre un mismo repartimiento: un cacique que negocia la tasa, un encomendero que percibe el tributo antes de una retasa y un funcionario que debe demostrar celo recaudador. Indica la dirección esperada del sesgo en el número de tributarios y qué par de productores daría las cotas más informativas.

<details>
<summary>Solución</summary>

Cacique: a la baja, porque menos tributarios registrados significan menos obligación colectiva, aunque puede tener interés al alza si el número de sujetos sostiene su rango. Encomendero: al alza, porque una base mayor sostiene una tasa mayor. Funcionario: al alza, con posible tope en lo que pueda efectivamente cobrar, ya que responder por una deuda incobrable también tiene costos. El par cacique-encomendero es el más informativo porque sus intereses principales se oponen. El interés «ambiguo» del cacique debe quedar anotado.

</details>

**Ejercicio 5 (avanzado).** Tienes $n$ cifras para una magnitud, agrupadas en $r$ raíces, y dentro de cada raíz las cifras son copias exactas. Un colega calcula la media de las $n$ cifras y su error estándar con $\sigma/\sqrt{n}$. Explica los dos errores que comete y propón una alternativa.

<details>
<summary>Solución</summary>

Primer error: la media simple pondera cada raíz por su número de copias, es decir, por su éxito bibliográfico, que no tiene relación necesaria con su fiabilidad. Segundo error: divide por $\sqrt{n}$ cuando la información independiente corresponde, como máximo, a $r$ observaciones, lo que subestima el error en un factor de hasta $\sqrt{n/r}$. Alternativa: colapsar a un valor por raíz, reportar el rango entre raíces y, si $r$ es muy pequeño, abstenerse de calcular un error estándar y presentar intervalos bajo supuestos de conversión, como en el ejemplo trabajado.

</details>

## ⚠️ Errores frecuentes

**Llamar censo a un padrón.** Es el error fundacional. Un registro diseñado para cobrar a una categoría de personas no cuenta a las personas. La corrección es escribir la unidad original en la columna y hacer explícito todo multiplicador.

**Citar la edición como si fuera el documento.** Una edición moderna incorpora decisiones de transcripción, selección y suma. Si usaste la edición, la versión consultada es la edición.

**Confundir autenticidad con veracidad.** Superar la crítica externa solo establece que el papel es lo que dice ser. Las cifras de un original auténtico pueden ser falsas desde el primer día.

**Contar copias como confirmaciones.** La acumulación de citas produce una sensación de solidez proporcional a la popularidad de la cifra. Dibuja el grafo antes de promediar.

**Descartar por sesgo en lugar de modelar el sesgo.** Si exigimos productores desinteresados no queda historia posible. Lo que se pide es estimar la dirección del interés y buscar el testigo opuesto.

**Perder la advertencia al pasar a código.** Una nota en un documento de trabajo no condiciona ninguna regresión. Si el universo o la dependencia importan, tienen que ser columnas, y el código tiene que leerlas.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué la distinción entre primario y secundario es relativa a la pregunta? Da un ejemplo que no aparezca en la clase.
2. ¿Qué cinco etapas median entre una población y una cifra en tu base, y qué patología introduce cada una?
3. ¿En qué condición un subregistro del 20 % no afecta a la estimación de un cambio porcentual?
4. ¿Qué aporta un segundo testimonio independiente que no aportan diez copias del primero?
5. ¿Qué es exactamente una cifra «de quipu» tal como llega en una visita colonial?
6. Enuncia el argumento fuerte de Trouillot contra la corrección mecánica del subregistro y una respuesta metodológica posible.

La biografía de una cifra, producto del taller, se evalúa así:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Grafo de derivación | 25 % | Lista de citas sin relaciones | Raíces y copias identificadas | Distingue además dependencias probables de demostradas |
| Ficha de procedencia | 25 % | Campos vacíos o genéricos | Nueve campos completos | Universo e interés argumentados con evidencia del documento |
| Tratamiento de conversiones | 20 % | Multiplicadores implícitos | Multiplicadores declarados | Rangos propagados y análisis de sensibilidad |
| Juicio de uso admisible | 20 % | «Es confiable» o «no sirve» | Distingue nivel, razón y cambio | Indica qué dato ampliaría el uso admisible |
| Trazabilidad | 10 % | No se puede repetir la búsqueda | Ediciones identificadas | Otra persona llega al mismo pasaje en minutos |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una fuente es primaria o secundaria según la pregunta que le hagas.
> - Un padrón hecho para cobrar no es un censo de la población.
> - Importa la historia del documento: quién lo hizo, para quién y por dónde pasó.
> - Si usaste una edición moderna, eso es lo que consultaste.
> - Que un documento sea auténtico no significa que sus cifras sean ciertas.
>
> **Si te quedas con una sola idea:** antes de usar un número del pasado, averigua quién lo contó y para qué.
>
> 💡 **Tip:** Quédate con cuatro preguntas: ¿qué contaron?, ¿a quién dejaron fuera?, ¿qué interés tenían?, ¿por cuántas manos pasó?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bloch, M. (1949). *Apologie pour l'histoire ou métier d'historien*. Armand Colin. — Formulación clásica de la crítica del testimonio. Leer primero el capítulo sobre la observación histórica, preguntando qué es un testigo a pesar suyo en tu propio corpus. Hay traducciones al castellano.
- Trouillot, M.-R. (1995). *Silencing the Past: Power and the Production of History*. Beacon Press. — Argumento sobre la producción de silencios. Leer el primer capítulo con la pregunta de qué silencio no se arregla con un multiplicador.
- Diez de San Miguel, G. (1964). *Visita hecha a la provincia de Chucuito por Garci Diez de San Miguel en el año 1567*. Casa de la Cultura del Perú. — Fuente del caso de apertura, en edición de Waldemar Espinoza Soriano. Leer un interrogatorio completo y preguntar quién responde y qué gana con cada respuesta.
- Ortiz de Zúñiga, I. (1967). *Visita de la provincia de León de Huánuco en 1562*. Universidad Nacional Hermilio Valdizán. — Visita con gran detalle doméstico, editada por John V. Murra. Leer el registro de un pueblo y escribir su regla de inclusión.
- Cook, N. D. (1975). *Tasa de la visita general de Francisco de Toledo*. Universidad Nacional Mayor de San Marcos. — Edición del principal conjunto tributario de la década de 1570. Empezar por la introducción y anotar qué regiones faltan.
- Cook, N. D. (1981). *Demographic Collapse: Indian Peru, 1520–1620*. Cambridge University Press. — Síntesis demográfica de referencia. Leer primero los capítulos sobre métodos de estimación, separando observaciones de supuestos.
- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Lectura etnohistórica de las visitas. Leer los ensayos sobre los lupaqa preguntando qué cambia en el conteo si la gente vive en varios pisos ecológicos.
- Urton, G., Brezine, C. J. (2005). *Khipu accounting in ancient Peru*. Science. — Análisis de agregación numérica entre quipus. Leer qué puede inferirse de la estructura sin conocer qué se contaba.
- Sánchez-Albornoz, N. (1978). *Indios y tributos en el Alto Perú*. Instituto de Estudios Peruanos. — Tributo, forasteros y movilidad. Útil para el problema de salir del padrón sin morir.
- Wightman, A. M. (1990). *Indigenous Migration and Social Change: The Forasteros of Cuzco, 1570–1720*. Duke University Press. — Migración y cambio de categoría en el Cuzco. Leer los capítulos cuantitativos preguntando cómo se descompone una caída registrada.
- Rowe, J. H. (1946). *Inca culture at the time of the Spanish conquest*. En J. H. Steward (ed.), Handbook of South American Indians, vol. 2. — Estimación clásica a la baja de la población incaica. Leer la sección demográfica y localizar sus multiplicadores.
- Dobyns, H. F. (1966). *Estimating aboriginal American population: an appraisal of techniques with a new hemispheric estimate*. Current Anthropology. — Estimación muy alta y discutida. Leer junto a los comentarios publicados, preguntando qué hace la tasa de despoblación supuesta.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C073 · De Ibn Jaldún a Turchin: genealogía de las leyes de la historia](../B01-fundamentos-y-epistemologia/C073-de-ibn-jaldun-a-turchin.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C008 · Seshat y codificación histórica →](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
