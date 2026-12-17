<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C060 · Reproducibilidad, software y auditoría](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C089 · Modelos de lenguaje como asistentes de codificación histórica →](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C088 · Aprendizaje automático para conflicto: validación y fuga de información

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — existe capacidad de ordenar países por riesgo de conflicto, pero la predicción de inicios nuevos es débil y la superioridad de los algoritmos complejos sobre modelos simples se ha cuestionado tras corregir errores de validación.

![Diez años de un país dibujados como casillas de paz y de guerra: acertar que la guerra continúa es fácil y acertar el año en que empieza es el problema](../../assets/diagramas/clases/C088.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De la promesa de anticipar una guerra civil con un par de años de ventaja, y de lo fácil que es engañarse intentándolo. Toma lo que viste sobre predicción y lo aplica a un tema donde los casos son pocos, se arrastran en el tiempo y se registran tarde.
>
> **Piénsalo así.** Piensa en un sismógrafo que solo suena cuando el temblor ya lleva un minuto. Acertaría siempre que dice «está temblando» y no serviría de nada como alarma. Avisar antes y constatar después son trabajos distintos.
>
> **Al terminar vas a poder** revisar un estudio que promete alerta temprana de conflictos y armar la lista de comprobaciones que dicen cuánto de su resultado te puedes creer.
<!-- /intro -->

## 🏛️ Caso de apertura

En 2016 la revista *Political Analysis* publicó una comparación que parecía zanjar un asunto. David Muchlinski y coautores tomaron datos anuales de países usados habitualmente para estudiar el inicio de guerras civiles y compararon un bosque aleatorio con varias regresiones logísticas de la literatura. El bosque aleatorio aparecía como enormemente superior, capaz de identificar inicios que los modelos logísticos no veían (Muchlinski et al., 2016). La lectura natural era que décadas de modelos lineales habían dejado sobre la mesa estructura predictiva abundante.

Otros investigadores intentaron entender de dónde venía la diferencia. Marcel Neunhoeffer y Sebastian Sternberg mostraron que el procedimiento de validación cruzada estaba mal ejecutado, de manera que el desempeño reportado del algoritmo flexible resultaba inflado (Neunhoeffer y Sternberg, 2019). Años después, Sayash Kapoor y Arvind Narayanan revisaron este y otros artículos de predicción de guerras civiles como caso central de su estudio sobre fuga de información: entre los problemas encontrados estaban formas de imputación y de partición que permitían que información de los datos de prueba llegara al entrenamiento, y al corregirlas la ventaja de los modelos complejos sobre una regresión logística convencional dejaba de ser sustantiva (Kapoor y Narayanan, 2023).

El episodio tiene la estructura moral de [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md): materiales disponibles permitieron detectar el problema, y nadie necesita suponer mala fe para explicarlo. Los errores eran de una clase que cualquiera de nosotros puede cometer un viernes por la tarde, imputar antes de partir es lo que hace por defecto un flujo de trabajo ingenuo, y un resultado espectacular reduce las ganas de buscarle defectos.

Para el laboratorio de sociedad artificial del bloque, el caso sugiere el experimento de esta semana. Fabricaremos un mundo de países sintéticos cuya guerra civil es persistente y cuyos inicios son casi impredecibles *por construcción*. Luego evaluaremos un modelo de dos maneras. Si la evaluación descuidada nos dice que hemos aprendido a anticipar guerras en un mundo donde eso es imposible, habremos aprendido algo sobre la evaluación.

## 🎯 Propósito

La historia del bosque aleatorio deja una pregunta que es peor que «¿había un error?»: ¿lo habrías visto tú? El artículo estaba publicado en una buena revista, la cifra era espléndida y la técnica, razonable. Lo que fallaba estaba en el orden de unas operaciones y en qué se le permitió saber al modelo antes de examinarlo.

La guerra civil es casi el peor lugar para descuidarse con eso. Es un evento raro, de modo que no hacer nada acierta mucho. Cuando empieza suele durar, de modo que repetir el año anterior acierta todavía más. Se contagia a los vecinos, se registra con retraso y la codifican personas que ya saben cómo terminó la historia. Y la promesa al otro lado es enorme: avisar con dos años de anticipación cambiaría dónde se pone la ayuda humanitaria o la mediación.

En esta clase vas a tomar los principios de [C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) y llevarlos a ese terreno, para **diseñar una evaluación cuyo resultado se parezca al que el modelo habría tenido en uso real**. Aprenderás a separar inicios de continuaciones, a poner la persistencia como rival obligatorio, a pronosticar origen por origen con los datos congelados en cada fecha y a buscar el futuro escondido en una imputación. Con eso podrás leer un artículo que anuncia un área bajo la curva de 0,95 y saber qué preguntarle antes de creerle, y también decir, sin cinismo, qué sí logran sistemas como ViEWS (Hegre et al., 2019).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** la predicción de incidencia de la predicción de inicio de conflicto y construir correctamente cada variable de resultado.
2. **Implementar** una validación de origen móvil, con ventana de entrenamiento que avanza en el tiempo.
3. **Identificar** fugas específicas del dominio: persistencia, imputación conjunta, vecindad espacial, revisiones retrospectivas y variables codificadas ex post.
4. **Calcular** el desempeño de la línea base de persistencia y compararlo con el de un modelo.
5. **Evaluar** discriminación, calibración y utilidad operativa como tres propiedades separadas.
6. **Redactar** un informe de auditoría de un estudio predictivo de conflicto.
7. **Argumentar** sobre los riesgos de uso de sistemas de alerta temprana y proponer salvaguardas.

**Prerrequisitos:** series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)), ciencia de datos e IA ([C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md)) y reproducibilidad ([C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md)). Conviene haber visto medición de la guerra ([C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md)); las teorías sustantivas de la guerra civil se discuten en [C104](../B14-guerra-revolucion-y-colapso/C104-guerras-civiles.md).

## 🧩 Conceptos clave

**Inicio de conflicto.** Es el momento en que un país o región pasa de la paz a la guerra, y solo ese momento. Para construir la variable se declara una definición (por ejemplo, cierto número de muertes en combate) y se marca con 1 la unidad-periodo en que la violencia supera ese umbral después de haber estado por debajo durante un número fijado de periodos. Los periodos con el conflicto ya en curso salen del conjunto en riesgo, es decir, del grupo de casos donde un inicio todavía era posible. El quinto año de una guerra civil no es un inicio, y contarlo como caso positivo convierte la tarea de anticipar en la de constatar.

**Incidencia.** En cambio, la incidencia pregunta solo si hay conflicto en un periodo, sea nuevo o continuado: vale 1 siempre que la violencia supere el umbral. Parece una variación menor y es una pregunta distinta, mucho más fácil, porque casi todos los unos son continuaciones. Un modelo de incidencia con excelente desempeño puede no identificar ningún inicio, y presentar su área bajo la curva como capacidad de alerta temprana es cambiar de pregunta sin avisar.

**Línea base de persistencia.** Es el pronóstico del perezoso: asignar a cada unidad el estado que tuvo en el periodo anterior, o una función simple de su historia de conflicto. Lo característico es que usa exclusivamente valores pasados de la propia variable de resultado. Es el rival que cualquier modelo debe superar. La tasa global de conflicto, igual para todos los países, también es una línea base válida, pero tan débil que superarla no demuestra casi nada en un modelo de incidencia.

**Validación de origen móvil.** Es la forma de probar un modelo como se usaría de verdad, parado en una fecha sin conocer el futuro. Se entrena con datos hasta el año $t$, se predice $t+h$ y luego el origen $t$ avanza un paso, y se repite. Lo esencial es que, para cada predicción evaluada, ningún dato de entrenamiento o preprocesamiento sea posterior a $t$, incluido el periodo de maduración del resultado (el tiempo que pasa hasta que se sabe si un episodio fue grave). Una validación cruzada de diez pliegues sobre país-años barajados hace lo contrario: entrena con 2005 para predecir 1998.

**Fuga por imputación.** Imputar es rellenar los valores que faltan, y ahí se puede colar el futuro. Ocurre cuando el modelo de imputación se ajustó con filas que después se usan para evaluar, o usó la variable de resultado de esas filas: la información de la prueba viaja hacia el entrenamiento a través de los huecos rellenados. Imputar con la mediana calculada solo sobre el entrenamiento de cada origen no produce esta fuga, aunque pueda ser una imputación mediocre; mediocre y honesta es preferible a precisa y contaminada.

**Utilidad operativa.** Es la pregunta de para qué sirve una predicción en manos de quien debe decidir algo. Se evalúa fijando una regla de acción, la capacidad de respuesta de quien decide y los costos relativos de una falsa alarma y de una omisión, y midiendo el modelo bajo esa regla. Un área bajo la curva alta no implica utilidad: si quien decide solo puede actuar en cinco países y entre los cinco primeros del ranking no hay ningún inicio, el modelo no le sirvió de nada.

## 📖 Desarrollo

### Origen intelectual: de explicar guerras civiles a pronosticarlas

Durante la primera década de este siglo, la literatura cuantitativa sobre guerra civil se organizó alrededor de regresiones sobre paneles de países. El artículo de James Fearon y David Laitin fijó muchos de los términos: el inicio se asocia más con condiciones que favorecen la insurgencia, como pobreza, inestabilidad, terreno difícil y población grande, que con la diversidad étnica o religiosa como tal (Fearon y Laitin, 2003). Era un programa explicativo, y su criterio de éxito eran coeficientes con signo esperado y significación estadística.

Michael Ward, Brian Greenhill y Kristin Bakke formularon la objeción que cambió la conversación. Tomaron modelos influyentes y preguntaron cómo predecían fuera de muestra: variables estadísticamente muy significativas aportaban poco o nada a la capacidad de anticipar qué países entrarían en guerra (Ward, Greenhill y Bakke, 2010). Su conclusión era que guiar políticas por valores p es peligroso, y que la predicción fuera de muestra debía ser un criterio rutinario de evaluación.

Por esas mismas fechas se publicó el modelo desarrollado en torno a la *Political Instability Task Force*. Jack Goldstone y coautores reportaron que un modelo con muy pocas variables, en el que el tipo de régimen ocupaba el lugar central, distinguía con alrededor de 80 % de acierto los países que sufrirían un episodio de inestabilidad grave dos años después de los que no, en un diseño de casos y controles, que compara cada caso con países parecidos que no lo fueron (Goldstone et al., 2010). El resultado dio credibilidad al pronóstico y contiene una lección doble: la parsimonia puede rendir mucho, y un porcentaje de acierto obtenido sobre casos emparejados no es la precisión que tendría una lista de alarmas sobre todos los países.

### Construir la variable de resultado

La primera fuente de resultados inflados está antes del algoritmo. Tomemos un país pacífico hasta 1979, en guerra civil de 1980 a 1992 y pacífico después. En una variable de incidencia tiene trece unos consecutivos. En una variable de inicio tiene un uno en 1980 y los años 1981 a 1992 salen del conjunto en riesgo.

La diferencia para la evaluación es enorme. Con incidencia, doce de los trece unos pueden predecirse perfectamente diciendo «lo mismo que el año pasado». Un modelo que incluya, directa o indirectamente, información sobre el conflicto en $t$ obtendrá un desempeño espléndido para predecir $t+1$ y habrá fallado en el único año que importaba para prevenir.

Hay decisiones adicionales que mueven los resultados: el umbral de muertes que define conflicto, el número de años de paz requeridos para considerar nuevo un episodio, el tratamiento de conflictos simultáneos en un mismo país y el de Estados que nacen en guerra. Cada combinación produce una lista distinta de inicios. Un estudio serio reporta el resultado bajo al menos dos definiciones establecidas.

Y hay un problema menos visible: la **fecha de conocimiento**. Las bases de conflicto se revisan. Un episodio puede ser reclasificado años después como guerra civil con inicio en 1996, una vez que se sabe que escaló en 1998. Si el modelo «predice» 1996 con variables de 1995 y con una codificación que solo existió tras 1998, la etiqueta misma incorpora futuro. Para evaluaciones históricas suele ser inevitable; para afirmar capacidad de alerta en tiempo real, hay que usar versiones de los datos fechadas en su momento o evaluar prospectivamente.

### Validar con el tiempo y con el espacio

Los país-años no son intercambiables. Están correlacionados dentro del país a lo largo del tiempo y entre países vecinos en el mismo año. David Roberts y coautores, desde la ecología, ofrecen el tratamiento general: cuando los datos tienen estructura temporal, espacial o jerárquica, la validación cruzada aleatoria subestima sistemáticamente el error de predicción, y los bloques de validación deben diseñarse según el tipo de extrapolación que se pretende (Roberts et al., 2017).

Traducido a conflicto, hay tres preguntas y tres diseños. Si la pregunta es «¿qué pasará el próximo año en los países que conozco?», corresponde origen móvil. Si es «¿funcionaría en una región para la que no tengo historia?», corresponde dejar fuera regiones enteras. Si es «¿serviría para estudiar otro siglo?», corresponde dejar fuera periodos largos completos. Un mismo modelo puede aprobar la primera y suspender las otras dos.

El diagrama resume el procedimiento para un origen móvil y marca dónde se cuelan las fugas típicas.

```mermaid
flowchart TD
    A[Fijar definición de inicio y conjunto en riesgo] --> B[Elegir origen t]
    B --> C[Congelar datos conocidos hasta t]
    C --> D[Imputar, escalar y seleccionar solo con esos datos]
    D --> E[Entrenar modelo y línea base de persistencia]
    E --> F[Emitir probabilidades para t más h]
    F --> G[Guardar predicciones antes de abrir el resultado]
    G --> H{Quedan orígenes}
    H -->|Sí| B
    H -->|No| I[Evaluar: discriminación, calibración, utilidad]
    I --> J[Desagregar: inicios frente a continuaciones, por región]
    X[Fuga: etiqueta revisada después] -.-> C
    Y[Fuga: imputación conjunta] -.-> D
    Z[Fuga: elegir modelo mirando todos los orígenes] -.-> I
```

La última flecha punteada merece comentario. Si se prueban cuarenta configuraciones, se evalúan todas sobre los mismos orígenes y se publica la mejor, el conjunto de evaluación se ha usado para seleccionar. Se necesita un tramo final de años que no haya intervenido en ninguna elección.

### Medir: discriminación, calibración y decisión

El área bajo la curva ROC (AUC, por su sigla en inglés) responde a esta pregunta: tomando un caso positivo y uno negativo al azar, ¿con qué probabilidad el modelo asigna mayor riesgo al positivo? Es una medida de ordenamiento, insensible a la prevalencia y a la escala de las probabilidades. Esas dos insensibilidades explican por qué puede ser muy alta en problemas donde el sistema es inútil: ordenar a Noruega por debajo de un país en guerra desde hace una década aporta muchos pares correctos y ninguna información nueva.

Por eso conviene reportar tres familias de medidas. Para **discriminación**, la curva de precisión contra exhaustividad sobre inicios, además de la ROC. Para **calibración**, el puntaje de Brier, propuesto originalmente para evaluar pronósticos meteorológicos (Brier, 1950), acompañado de un gráfico de frecuencias observadas por tramos de probabilidad. Para **decisión**, la precisión en los $k$ primeros puestos, con $k$ igual a la capacidad de respuesta del usuario previsto.

Ninguna de las tres sustituye a la línea base. La comparación relevante es siempre contra la persistencia y contra un modelo simple con historia de conflicto, población e ingreso. Una mejora de 0,02 en AUC sobre ese modelo simple puede ser real y puede no justificar un sistema opaco.

### Sistemas en operación y sus límites

Existe hoy pronóstico de conflicto en operación y con evaluación pública. El ejemplo académico más desarrollado es ViEWS, un sistema de alerta temprana de violencia política que emite pronósticos mensuales a escala de país y de celdas geográficas (para África en la versión descrita en 2019, y hoy con cobertura mundial), combinando muchos modelos en conjuntos y documentando su evaluación fuera de muestra (Hegre et al., 2019). Publicar pronósticos antes de conocer el resultado es la validación más severa que existe, porque elimina de raíz casi todas las fugas.

Lo que esos sistemas hacen bien es señalar dónde continuará o se intensificará la violencia ya existente y ordenar el riesgo estructural. Lo que hacen mucho peor es anticipar estallidos en lugares pacíficos. Lars-Erik Cederman y Nils Weidmann argumentaron en un texto breve que conviene ajustar las expectativas: la heterogeneidad de los conflictos, la escasez de eventos, el comportamiento estratégico de los actores y los quiebres históricos ponen límites a lo que más datos y mejores algoritmos pueden lograr (Cederman y Weidmann, 2017).

La posición contraria, en su versión fuerte, replica que los límites se conocerán intentándolo, que la predicción imperfecta puede salvar vidas si la alternativa es la intuición no evaluada de un funcionario y que la disciplina de pronosticar en público mejora también la teoría. Ambas posiciones coinciden en el procedimiento: líneas base, evaluación prospectiva y publicación de los fracasos.

### Frontera: reflexividad, usos y pasado profundo

Tres problemas abiertos cierran el desarrollo. El primero es la **reflexividad**. Si una alarma provoca una misión de mediación y la guerra no ocurre, la alarma se contabiliza como falso positivo. Si provoca un despliegue represivo que precipita la guerra, se contabiliza como acierto. Los datos posteriores al uso de un sistema no permiten evaluarlo ingenuamente.

El segundo es el **uso**. Un modelo de riesgo de protesta o de rebelión es una herramienta de doble filo en manos de un gobierno que quiera anticiparse a sus opositores. Las salvaguardas razonables incluyen resolución espacial y temporal que no permita identificar personas o grupos pequeños, exclusión de variables de afiliación étnica o política a nivel individual, documentación de usos desaconsejados y gobernanza externa. En este programa no se construyen modelos sobre individuos.

El tercero es el **pasado profundo**, que es el terreno de la cliodinámica. Aplicar estas técnicas a revueltas de la era moderna temprana o a guerras civiles del siglo XIX añade a todo lo anterior la supervivencia selectiva de registros. El uso más defendible allí es retrodictivo y teórico: preguntar si las variables que una teoría estructural-demográfica considera centrales ([C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md)) mejoran la predicción fuera de muestra respecto de la persistencia, con bloques temporales completos reservados. Es una prueba de la teoría, y debe presentarse como tal.

## 🧮 Ejemplo trabajado

![En diez países ficticios, la regla de repetir el año pasado y un modelo sofisticado obtienen el mismo AUC de 0,875, y sobre inicios el modelo cae a 0,50 salvo que se le cuele el futuro](../../assets/diagramas/clases/C088-ejemplo.svg)

Vamos a calcular a mano cómo un AUC alto puede convivir con capacidad nula de anticipación. El panel es **ficticio**: diez países evaluados en un año $t+1$.

**Paso 1. Los datos.**

| País (ficticio) | En guerra en $t$ | En guerra en $t+1$ | ¿Inicio en $t+1$? |
|---|---|---|---|
| A | sí | sí | fuera de riesgo |
| B | sí | sí | fuera de riesgo |
| C | sí | sí | fuera de riesgo |
| D | no | sí | **sí** |
| E | no | no | no |
| F | no | no | no |
| G | no | no | no |
| H | no | no | no |
| I | no | no | no |
| J | no | no | no |

Hay cuatro países en guerra en $t+1$. Tres ya lo estaban. Uno, D, es un inicio.

**Paso 2. El pronóstico de persistencia.** Asignamos riesgo 1 a quien estaba en guerra en $t$ y 0 al resto. Para calcular el AUC de incidencia comparamos cada uno de los 4 positivos con cada uno de los 6 negativos: 24 pares. Los positivos A, B y C tienen riesgo 1 y ganan a todos los negativos: 18 pares correctos. El positivo D tiene riesgo 0 y empata con los 6 negativos; los empates cuentan medio: 3 puntos. 

$$
AUC_{\text{incidencia}}=\frac{18+3}{24}=0{,}875.
$$

Un pronóstico que no sabe nada excepto el titular del año pasado obtiene 0,875.

**Paso 3. El modelo sofisticado.** Un equipo presenta un modelo con estas probabilidades: A 0,95; B 0,92; C 0,90; E 0,30; F 0,25; G 0,22; D 0,15; H 0,12; I 0,08; J 0,05. A, B y C ganan a todos los negativos: 18 pares. D, con 0,15, supera a H, I y J y pierde con E, F y G: 3 pares.

$$
AUC_{\text{incidencia}}=\frac{18+3}{24}=0{,}875.
$$

Exactamente lo mismo que la persistencia.

**Paso 4. Evaluar sobre inicios.** Restringimos al conjunto en riesgo, es decir, los siete países en paz en $t$: D, E, F, G, H, I, J. Hay un positivo y seis negativos. El modelo asigna a D un riesgo mayor que a tres de los seis:

$$
AUC_{\text{inicio}}=\frac{3}{6}=0{,}50.
$$

Para la pregunta que motivaba el sistema, el modelo equivale a lanzar una moneda.

**Paso 5. Evaluar la decisión.** Supongamos que una agencia puede enviar equipos de prevención a tres países en paz. El modelo le indica E, F y G. Ninguno tuvo inicio. La precisión en los tres primeros puestos es cero.

**Paso 6. Introducir una fuga.** Supongamos ahora que el equipo incluyó la variable «personas desplazadas internamente», imputada para los faltantes con un modelo ajustado sobre toda la serie, incluido $t+1$. Para D, el valor imputado refleja los desplazamientos causados por la guerra que aún no comenzaba, y su probabilidad sube de 0,15 a 0,60. Ahora D supera a los seis negativos en riesgo:

$$
AUC_{\text{inicio, con fuga}}=\frac{6}{6}=1{,}00,
$$

y la precisión en los tres primeros puestos en paz incluye a D. El sistema parece haber anticipado la guerra.

**Paso 7. El informe.** «El AUC de incidencia de 0,875 es idéntico al de la línea base de persistencia. Sobre inicios, el AUC fuera de fuga es 0,50 en una muestra con un único evento, insuficiente para cualquier conclusión sobre capacidad. El desempeño perfecto reportado en una versión anterior depende de una variable imputada con información posterior a la fecha de pronóstico». Obsérvese la segunda frase: con un solo inicio, tampoco puede afirmarse que el modelo sea inútil. La escasez de eventos limita los veredictos en ambas direcciones.

## 💻 Práctica en código

El programa fabrica 150 países sintéticos durante 60 años. La guerra es muy persistente y los inicios ocurren con una probabilidad que depende débilmente de una variable de fragilidad observable. Se calculan AUC sobre los últimos 20 años para tres pronósticos: persistencia, un índice que combina guerra previa y fragilidad, y el mismo índice contaminado con una variable de desplazamiento medida en el año del resultado. Cada uno se evalúa dos veces: sobre incidencia y sobre inicios.

```python
import random

def auc(pares):
    pares = sorted(pares)
    n = len(pares)
    suma_rangos, pos, i = 0.0, 0, 0
    while i < n:
        j = i
        while j < n and pares[j][0] == pares[i][0]:
            j += 1
        rango = (i + j + 1) / 2                      # rango medio en empates
        k = sum(y for _, y in pares[i:j])
        suma_rangos += rango * k
        pos += k
        i = j
    neg = n - pos
    return (suma_rangos - pos * (pos + 1) / 2) / (pos * neg)

assert auc([(0.1, 0), (0.9, 1)]) == 1.0
assert auc([(0.5, 0), (0.5, 1)]) == 0.5

rng = random.Random(88)
filas = []
for pais in range(150):
    fragil = rng.gauss(0, 1)
    guerra = 0
    for anio in range(60):
        fragil = 0.9 * fragil + rng.gauss(0, 0.45)
        previa = guerra
        if previa:
            guerra = 1 if rng.random() < 0.88 else 0
        else:
            p = min(0.25, 0.015 * (2.0 ** fragil))
            guerra = 1 if rng.random() < p else 0
        desplazados = 2.0 * guerra + rng.gauss(0, 0.7)   # se mide en el anio del resultado
        filas.append((anio, previa, fragil, desplazados, guerra))

test = [f for f in filas if f[0] >= 40]
paz = [f for f in test if f[1] == 0]
modelos = {
    "persistencia":      lambda f: f[1],
    "previa+fragilidad": lambda f: 3 * f[1] + 0.7 * f[2],
    "con fuga":          lambda f: 3 * f[1] + 0.7 * f[2] + f[3],
}
print(f"anios-pais de prueba: {len(test)}   en riesgo de inicio: {len(paz)}   "
      f"inicios: {sum(f[4] for f in paz)}")
print(f"{'pronostico':19s} AUC incidencia   AUC inicio")
for nombre, m in modelos.items():
    a = auc([(m(f), f[4]) for f in test])
    b = auc([(m(f), f[4]) for f in paz])
    print(f"{nombre:19s}     {a:6.3f}        {b:6.3f}")
```

Las dos aserciones iniciales verifican la función de AUC en casos de respuesta conocida, incluido el empate. Sin ellas, un error en el manejo de rangos podría producir por sí solo el resultado interesante.

Lee la tabla por columnas. En incidencia, la persistencia ya obtiene un valor alto y el índice con fragilidad se mueve en torno a esa región: la mayor parte del desempeño estaba en saber quién estaba en guerra. En inicios, la persistencia vale exactamente 0,5, porque dentro del conjunto en riesgo todos tienen el mismo valor, y la fragilidad aporta una discriminación real y moderada, que es la que el generador puso ahí. La última fila salta muy arriba en inicios. En este mundo sabemos que ese salto es imposible con información legítima: la variable de desplazamiento se midió en el año del resultado.

Para el taller conviene modificar el programa de tres maneras: rezagar `desplazados` un año y comprobar que la ventaja desaparece; reducir a 40 países y repetir con diez semillas para ver cuánto oscila el AUC de inicio con pocos eventos; y añadir precisión en los diez primeros puestos de cada año, que es lo que vería un usuario con capacidad limitada.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas bien establecidas. La historia reciente de conflicto es un predictor muy potente del conflicto futuro, de modo que el desempeño en tareas de incidencia debe juzgarse siempre contra la persistencia. Y la fuga de información ha inflado resultados publicados en este dominio, con ejemplos documentados.

Con apoyo algo menor, variables estructurales como el tipo de régimen, el ingreso, la mortalidad infantil o el conflicto en países vecinos permiten ordenar el riesgo de inestabilidad mejor que el azar fuera de muestra. Eso lo han encontrado varios equipos, con bases y periodos distintos, aunque la magnitud depende de cómo se definió el resultado y de cómo se evaluó.

Lo que se discute es cuánto añaden los algoritmos flexibles sobre modelos simples bien construidos. Hay resultados favorables a conjuntos de modelos y a métodos no lineales en sistemas con evaluación prospectiva, y resultados en que la ventaja desaparece al corregir la validación. La respuesta puede diferir entre paneles anuales de países, con pocos eventos, y datos subnacionales mensuales, con muchos más.

Lo que no sabemos es si pueden predecirse los inicios en lugares sin historia reciente de violencia. Es la tarea de mayor valor preventivo y la de peor evidencia de éxito, y no está establecido si el límite es de datos, de métodos o del fenómeno mismo.

Fuera de lo que la evidencia respalda quedan varias inferencias tentadoras: que un modelo predictivo identifique las causas de la guerra, que un AUC elevado autorice decisiones coercitivas sobre poblaciones, que un sistema validado en la posguerra fría funcione en el siglo XIX, o que los pronósticos puedan evaluarse sin más después de haber influido en decisiones. Tampoco se sigue que el fracaso de un estudio concreto invalide el pronóstico de conflicto como programa.

## 🌎 Desde Chile y América Latina

América Latina es un caso incómodo para los modelos entrenados con paneles globales de guerra civil. Desde fines del siglo XX, algunos de los países con tasas más altas de muertes violentas de la región no registran guerra civil en las definiciones usuales, porque la violencia asociada a organizaciones criminales, a fuerzas de seguridad y a disputas territoriales urbanas no encaja en la categoría de incompatibilidad política con un grupo organizado que emplean varias bases. Un sistema puede acertar al asignar riesgo bajo de guerra civil a un país y no decir nada sobre una crisis de homicidios. La primera tarea de un proyecto regional es elegir la variable de resultado que corresponde a la pregunta.

Para el siglo XIX hispanoamericano el problema es distinto: hay abundancia de guerras civiles, pronunciamientos y revoluciones, y escasez de covariables anuales comparables. Chile aporta episodios conocidos, como las guerras civiles de 1829-1830, 1851, 1859 y 1891, además de una serie larga de estados de sitio y motines. Con tan pocos inicios nacionales, ningún algoritmo debe entrenarse sobre Chile solo. Un diseño razonable usaría un panel de repúblicas, reservaría décadas enteras para evaluar y trataría cada resultado como prueba débil de una hipótesis, con la codificación hecha sin que quien codifica vea las predicciones.

Hay, por último, una memoria institucional que debe pesar en el diseño. Las doctrinas de seguridad nacional de la segunda mitad del siglo XX organizaron aparatos estatales enteros en torno a anticipar la subversión, con consecuencias criminales. Cualquier proyecto latinoamericano de predicción de conflicto interno debe declarar quién podrá usar sus salidas, con qué resolución y bajo qué controles, y debe estar dispuesto a no construir ciertas versiones técnicamente posibles.

## 🛠️ Taller y ejercicios

**Taller: arbitrar un 0,97.** Te llega a revisión el resumen de este manuscrito ficticio: «Con un modelo de potenciación de gradiente sobre 180 países entre 1960 y 2015 predecimos guerra civil con AUC de 0,97 en validación cruzada de diez pliegues; faltantes imputados con un bosque aleatorio antes de la partición; la variable más importante es el número de refugiados originados en el país». Antes de tocar código, escribe la lista de problemas potenciales ordenada por el tamaño que esperas que tenga cada sesgo. Después reproduce los dos más importantes modificando el programa de la práctica, y comprueba si tu orden era el correcto. Termina con un informe de dos páginas con tu recomendación, incluido qué resultado te haría aceptar el artículo. El guion modificado se archiva en el laboratorio del bloque con sus pruebas, según [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md). Si lo haces con otras personas, comparen las listas antes de programar.

**Ejercicio 1 (básico).** Un país está en paz de 1960 a 1974, en guerra de 1975 a 1979, en paz de 1980 a 1989 y en guerra de 1990 a 1991. Con una regla que exige dos años de paz para considerar nuevo un episodio, ¿cuántos unos tiene la variable de incidencia y cuántos la de inicio entre 1960 y 1991?

<details>
<summary>Solución</summary>

Incidencia: cinco años (1975 a 1979) más dos (1990 y 1991), siete unos. Inicio: dos unos, en 1975 y 1990, porque antes de cada uno hubo al menos dos años de paz. Los años 1976 a 1979 y 1991 salen del conjunto en riesgo.

</details>

**Ejercicio 2 (básico-intermedio).** Cuatro países en riesgo reciben probabilidades 0,40, 0,30, 0,20 y 0,10. Solo el tercero tiene un inicio. Calcula el AUC.

<details>
<summary>Solución</summary>

Hay tres pares positivo-negativo. El positivo (0,20) supera al país con 0,10 y pierde con los de 0,40 y 0,30. AUC $=1/3\approx 0{,}33$, por debajo del azar. Con un solo evento, el AUC solo puede tomar cuatro valores (0, 1/3, 2/3 o 1), lo que muestra cuán poco informa.

</details>

**Ejercicio 3 (intermedio).** Una agencia puede actuar en 10 países por año. Hay 150 países en riesgo y 3 inicios anuales en promedio. ¿Qué exhaustividad esperada tiene una selección al azar? Si un modelo logra, en promedio, incluir 0,9 inicios entre sus 10 primeros, ¿cuáles son su precisión y su exhaustividad?

<details>
<summary>Solución</summary>

Al azar, cada inicio tiene probabilidad $10/150$ de quedar seleccionado, de modo que la exhaustividad esperada es $6{,}7\%$ (0,2 inicios). El modelo tiene precisión $0{,}9/10=9\%$ y exhaustividad $0{,}9/3=30\%$: unas 4,5 veces mejor que el azar, con nueve de cada diez actuaciones dirigidas a países donde no habrá inicio. Que eso sea bueno depende del costo de actuar en vano.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un estudio usa como predictor el «índice de capacidad estatal» estimado con un modelo de variables latentes sobre todo el periodo 1946-2010, y evalúa pronósticos de origen móvil desde 1990. ¿Hay fuga? Argumenta y propón un arreglo.

<details>
<summary>Solución</summary>

Sí, potencialmente. Un índice latente estimado con toda la serie usa información posterior a cada origen, tanto en sus parámetros como, según el modelo, en el suavizado de los valores de cada año; si entre sus indicadores hay algo afectado por la guerra, el valor de 1994 puede reflejar una guerra de 1996. El arreglo es reestimar el índice en cada origen con datos hasta $t$, o sustituirlo por sus indicadores crudos rezagados. Conviene además reportar la diferencia de desempeño entre ambas versiones.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, para cualquier predictor que dependa únicamente del estado de conflicto en $t$, el AUC evaluado sobre el conjunto en riesgo de inicio en $t+1$ es exactamente 0,5, siempre que haya al menos un inicio y un no inicio. ¿Qué implica para interpretar mejoras sobre la persistencia?

<details>
<summary>Solución</summary>

Por definición, todas las unidades en riesgo tienen el mismo estado en $t$, a saber, paz. Un predictor función solo de ese estado les asigna a todas el mismo valor, de modo que todo par positivo-negativo es un empate. Con la convención de contar empates como medio, el AUC es $0{,}5$. La implicación es que «superar a la persistencia en inicios» es una vara trivial: cualquier variable con algo de información la supera. Para inicios, la línea base exigente debe incluir historia más larga, vecindad y unas pocas variables estructurales.

</details>

## ⚠️ Errores frecuentes

**Reportar incidencia y hablar de alerta temprana.** Es el desplazamiento más común, y el que más favorece al modelo. Si el título promete anticipar guerras, la evaluación principal debe hacerse sobre inicios.

**Validar con pliegues aleatorios.** Barajar país-años permite que el modelo entrene con el futuro de cada país. El diseño por defecto es el origen móvil.

**Imputar antes de partir.** Todo relleno de faltantes, índice latente o normalización que aprenda de los datos se reestima dentro de cada ventana de entrenamiento, no una vez para todo el panel.

**Olvidar el periodo de maduración.** Si el resultado se define mirando los dos años posteriores (por ejemplo, «episodio que alcanzó mil muertes»), las filas de entrenamiento más recientes todavía no tenían etiqueta conocida en el origen. Usarlas es entrenar con una respuesta que en esa fecha nadie sabía.

**Interpretar la variable más importante como causa.** Refugiados, desplazados, gasto militar y declaraciones de emergencia suelen ser síntomas o consecuencias de la violencia. Su poder predictivo puede ser precisamente la señal de una fuga.

**Ignorar la incertidumbre con pocos eventos.** Diferencias de AUC calculadas sobre quince inicios pueden invertirse con otra década. Se reportan intervalos construidos remuestreando por bloques de años, para respetar la dependencia en el tiempo.

## ✅ Autoevaluación y rúbrica

Supón que un ministerio te llama porque va a comprar un sistema de alerta de conflictos y quiere tu opinión esta semana. Cierra la clase y escribe lo que necesitarías tener claro para esa reunión.

1. ¿Por qué la persistencia logra un AUC alto en incidencia y exactamente 0,5 en inicios?
2. Describe tres formas de fuga que no se corrigen con una partición temporal simple.
3. ¿Qué encontraron Ward, Greenhill y Bakke sobre la relación entre significación y predicción?
4. ¿Qué ventaja probatoria tiene un sistema que publica pronósticos antes de conocer el resultado?
5. Explica el problema de reflexividad con un ejemplo en que la alarma sea correcta y se registre como error.
6. Menciona dos salvaguardas que exigirías antes de entregar un modelo de riesgo de conflicto interno a una institución pública.

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Diagnóstico de fugas | 30 % | Menciona sobreajuste en general | Identifica imputación y partición | Identifica además etiqueta, variable consecuencia y predice direcciones |
| Reproducción | 25 % | No corre | Reproduce una fuga | Reproduce dos y mide su tamaño con varias semillas |
| Línea base y resultado | 20 % | Acepta incidencia sin comentario | Exige evaluación sobre inicios | Propone línea base exigente para inicios |
| Recomendación | 15 % | Rechazo o aceptación sin condiciones | Revisión con solicitudes | Declara qué resultado cambiaría la recomendación |
| Consideración de usos | 10 % | Ausente | Menciona riesgos | Propone resolución, exclusiones y gobernanza |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Que empiece un conflicto y que haya un conflicto son preguntas distintas.
> - Decir «el próximo año será como este» es un rival muy difícil de superar.
> - Barajar los años al azar le permite al modelo entrenar con el futuro.
> - Variables como refugiados o gasto militar pueden ser consecuencias de la guerra que ya viene.
> - Con muy pocos casos, una diferencia entre modelos puede ser pura suerte.
>
> **Si te quedas con una sola idea:** un modelo que reconoce guerras en curso no ha demostrado que pueda anticipar ninguna.
>
> 💡 **Tip:** Cuando leas «alerta temprana», busca si evaluaron inicios o solo presencia de conflicto.
>
> 💡 **Tip:** Te conviene tener fresca la clase C058: esta es la misma idea en un terreno más difícil.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Muchlinski, D., Siroky, D., He, J., et al. (2016). *Comparing random forest with logistic regression for predicting class-imbalanced civil war onset data*. Political Analysis. — El artículo del caso de apertura. Leer el diseño de validación antes que los resultados.
- Neunhoeffer, M., Sternberg, S. (2019). *How cross-validation can go wrong and what to do about it*. Political Analysis. — Crítica del procedimiento de validación. Leer a continuación del anterior, con el código propio al lado.
- Kapoor, S., Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. — Taxonomía de fugas con la predicción de guerras civiles como estudio de caso. Leer esa sección.
- Ward, M. D., Greenhill, B. D., Bakke, K. M. (2010). *The perils of policy by p-value: Predicting civil conflicts*. Journal of Peace Research. — Argumento a favor de evaluar modelos explicativos fuera de muestra. Leer preguntando qué variables sobreviven.
- Fearon, J. D., Laitin, D. D. (2003). *Ethnicity, insurgency, and civil war*. American Political Science Review. — Referencia central del programa explicativo. Leer la construcción de la variable de inicio.
- Goldstone, J. A., Bates, R. H., Epstein, D. L., et al. (2010). *A global model for forecasting political instability*. American Journal of Political Science. — Pronóstico parsimonioso. Leer el diseño de casos y controles y lo que implica para interpretar el porcentaje de acierto.
- Hegre, H., Allansson, M., Basedau, M., et al. (2019). *ViEWS: A political violence early-warning system*. Journal of Peace Research. — Sistema operativo con evaluación documentada. Leer las secciones de evaluación y de limitaciones.
- Cederman, L.-E., Weidmann, N. B. (2017). *Predicting armed conflict: Time to adjust our expectations?* Science. — Texto breve sobre límites. Leer antes de redactar la sección de alcance de cualquier proyecto.
- Roberts, D. R., Bahn, V., Ciuti, S., et al. (2017). *Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure*. Ecography. — Guía general de validación por bloques. Leer los ejemplos espaciales y temporales.
- Brier, G. W. (1950). *Verification of forecasts expressed in terms of probability*. Monthly Weather Review. — Origen del puntaje de calibración usado en la clase. Es breve y se lee entero.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C060 · Reproducibilidad, software y auditoría](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C089 · Modelos de lenguaje como asistentes de codificación histórica →](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
