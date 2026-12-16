<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C002 · Historia, cliometría y ciencias sociales](../B01-fundamentos-y-epistemologia/C002-historia-cliometria-y-ciencias-sociales.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C004 · Causalidad histórica y mecanismos →](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C003 · Periodización y escalas temporales

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la detección de quiebres y los artefactos del suavizado y de la agregación temporal son resultados técnicos establecidos; la validez de periodizaciones históricas concretas es otra cuestión y suele estar en disputa.

![Mapa de la clase C003](../../assets/diagramas/clases/C003.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De algo que parece inocente y no lo es: decidir cuándo empieza y termina lo que estudias, y si lo miras año a año o década a década. La clase muestra que esas decisiones pueden fabricar por sí solas cortes, tendencias o ciclos que después parecen descubrimientos.
>
> **Piénsalo así.** Si te pesas solo de enero a marzo, después de las fiestas, vas a concluir que adelgazas sin parar. Si te pesas de octubre a diciembre, que engordas. Eres la misma persona; cambió el tramo que elegiste mirar.
>
> **Al terminar vas a poder** justificar el periodo y la escala de un estudio, y sospechar cuando un ciclo o un quiebre puede haber sido producido por el método.
<!-- /intro -->

## 🎯 Propósito

Antes de estimar nada, un investigador ya ha tomado dos decisiones que pueden determinar su resultado: **dónde empieza y termina lo que estudia, y en qué unidad de tiempo lo mira**. Llamar «crisis del siglo XVII» a un conjunto de episodios es una periodización. Trabajar con décadas en lugar de años es una elección de escala. Suavizar una serie de precios con una media móvil de once años es otra. Ninguna de esas operaciones es neutral, y varias tienen la desagradable propiedad de producir por sí mismas los patrones que después se presentan como hallazgos: cortes nítidos, ciclos regulares, simultaneidades.

La decisión de investigación que esta clase habilita es **evaluar si un periodo, un quiebre o un ciclo pertenece a los datos o a la manera de mirarlos**. Para eso aprenderás a distinguir periodización heredada, periodización teórica y periodización estimada; a calcular un punto de quiebre simple y a compararlo con una explicación por tendencia; y a reconocer tres artefactos clásicos: el ciclo fabricado por suavizado, la simultaneidad fabricada por ventanas anchas y el quiebre fabricado por un cambio en el registro.

El caso conductor del bloque vuelve aquí en su forma más incómoda. Preguntar si puede explicarse cuantitativamente la crisis general del siglo XVII presupone que hay un siglo, que hay una crisis y que es general. Cada uno de esos tres supuestos es una afirmación sobre el tiempo —sobre límites, sobre discontinuidad y sobre sincronía— y cada uno puede someterse a prueba por separado.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** una periodización como heredada, teórica o estimada, y señalar el riesgo principal de cada una.
2. **Distinguir** resolución, ventana de observación, duración del proceso y retardo causal.
3. **Calcular** a mano la ubicación de un punto de quiebre en la media de una serie corta y compararla con un modelo de tendencia.
4. **Demostrar con código** que suavizar ruido puede generar oscilaciones de apariencia cíclica.
5. **Evaluar** una afirmación de sincronía entre regiones teniendo en cuenta la anchura de la ventana y el error de datación.
6. **Diseñar** un análisis de sensibilidad a los límites del periodo.
7. **Redactar** una nota de periodización para la sección de métodos de un trabajo.

**Prerrequisitos:** C001 y C002. Aritmética de medias y sumas de cuadrados; no se requiere estadística previa.

## 🧭 Agenda

| Tramo | Actividad | Minutos |
|---|---|---|
| 1 | Caso de apertura: ¿cuándo empieza la crisis? | 20 |
| 2 | Conceptos: periodo, resolución, quiebre, sincronía, artefacto | 25 |
| 3 | Desarrollo: historia de la idea, escalas, quiebres, ciclos, sincronía | 45 |
| 4 | Ejemplo trabajado: un quiebre frente a una tendencia | 30 |
| 5 | Balance de evidencia y periodizaciones chilenas | 20 |
| 6 | Cierre: instrucciones del taller | 10 |
| Práctica | Efecto Slutzky en Python, taller y ejercicios | 120 |

## 🏛️ Caso de apertura

Cinco historiadores reciben el encargo de fechar la crisis general del siglo XVII.

El primero, mirando el comercio y la producción europea, propone que el deterioro se hace visible hacia 1620, con la crisis comercial de esos años, y que se prolonga hasta bien entrada la segunda mitad del siglo; es una datación cercana al espíritu de Hobsbawm (1954). La segunda, interesada en la relación entre sociedad y Estado, concentra la mirada en las décadas de 1640 y 1650, cuando coinciden revoluciones y revueltas; es el núcleo del argumento de Trevor-Roper (1959). El tercero, que sigue presiones demográficas y fiscales, necesita empezar mucho antes, en el crecimiento del siglo XVI, porque su causa tarda generaciones en madurar (Goldstone, 1991). La cuarta incorpora clima y catástrofe y trabaja con una ventana global que abarca, según el episodio, desde la década de 1610 hasta la de 1680 o más (Parker, 2013). El quinto contesta que el encargo está mal planteado: la categoría se sostiene seleccionando fechas favorables en cada región, y la forma misma de la cronología condiciona qué historia social puede contarse (Dewald, 2008).

Obsérvese lo que ocurre si cada uno entrega su ventana a un estadístico. Con la primera, el resultado dominante será una variable económica. Con la segunda, el estallido parecerá súbito y se buscarán detonantes. Con la tercera, el mismo estallido será el final de una acumulación lenta y los detonantes parecerán casi intercambiables. Con la cuarta, la coincidencia entre regiones será alta, en parte porque setenta años es un blanco muy grande: en una ventana de esa anchura, muchas sociedades complejas habrán tenido alguna desgracia mayor.

Ninguno ha falsificado un dato. La diferencia está en los límites y en la escala, decisiones tomadas antes del análisis y que raramente figuran entre los supuestos. El objetivo de la clase es traerlas a la sección de métodos, donde pueden discutirse, y disponer de algunas herramientas para averiguar cuánto pesan.

## 🧩 Conceptos clave

**Periodo.** Es un intervalo de tiempo tratado como unidad porque se le atribuye alguna homogeneidad relevante para una pregunta. *Definición operacional:* se enuncian la propiedad que se mantiene dentro y la que cambia en los bordes, junto con un indicador de ambas. *Contraejemplo:* «el siglo XVII» definido por el calendario no es un periodo analítico; nada en la producción de trigo sabe que el año termina en dos ceros.

**Resolución temporal.** Es la duración mínima que la serie permite distinguir. *Definición operacional:* dos sucesos separados por menos que la resolución no pueden ordenarse con esos datos. *Contraejemplo:* una tabla con una fila por año, obtenida interpolando censos decenales, tiene formato anual y resolución aproximadamente decenal.

**Ventana de observación.** Es el intervalo para el que se dispone de datos o que se decide analizar. *Definición operacional:* primera y última fecha incluidas, con la regla que las fijó. *Contraejemplo:* empezar la serie en el año del mínimo y terminarla en el del máximo para estimar una tasa de crecimiento produce una ventana elegida por el resultado.

**Punto de quiebre.** Es una fecha en la que cambia algún parámetro del proceso que genera la serie, como su media o su pendiente. *Definición operacional:* un modelo con parámetros distintos antes y después describe los datos sustancialmente mejor que los modelos sin cambio razonables, teniendo en cuenta que la fecha fue buscada. *Contraejemplo:* dividir por la mitad una serie con tendencia suave produce dos medias muy distintas sin que haya ocurrido ningún quiebre.

**Sincronía.** Es la coincidencia temporal de cambios en unidades distintas, mayor de lo que cabría esperar si fuesen independientes. *Definición operacional:* la frecuencia de coincidencias se compara con la obtenida al desplazar o barajar al azar las fechas, con la misma ventana y el mismo error de datación. *Contraejemplo:* que diez reinos hayan tenido una guerra en algún momento de un mismo medio siglo belicoso no establece sincronía.

**Artefacto temporal.** Es un patrón producido por el procesamiento o por el registro, ausente del proceso histórico. *Definición operacional:* el patrón aparece también al aplicar el mismo procedimiento a datos sintéticos que carecen de él. *Contraejemplo:* una oscilación que persiste en la serie cruda, con varias fuentes independientes y sin suavizado no puede atribuirse sin más a artefacto, aunque todavía requiera explicación.

## 📖 Desarrollo

### Origen intelectual: el tiempo también tiene historia

Dividir el pasado en edades es una práctica con su propia historia. Jacques Le Goff dedicó uno de sus últimos libros a mostrar que divisiones que parecen obvias, como la que separa Edad Media y Renacimiento, fueron construidas en momentos precisos y con propósitos precisos, y a preguntar si es realmente necesario cortar la historia en rebanadas (Le Goff, 2014). Reinhart Koselleck llevó la cuestión más adentro: la propia experiencia del tiempo cambia, y conceptos como *crisis*, *revolución* o *progreso* adquirieron en la modernidad temprana y tardía significados que incluyen una teoría implícita de la aceleración (Koselleck, 1979). Para nuestro caso esto tiene una consecuencia directa: la palabra «crisis» trae incorporada una forma temporal, con un antes relativamente estable, un punto agudo y una resolución. Quien codifica «crisis» ha importado esa forma.

La respuesta más influyente desde la historia fue multiplicar las escalas. Braudel distinguió el acontecimiento, la coyuntura y la larga duración, y defendió que lo que parece explicación en una escala es espuma en otra (Braudel, 1958). William Sewell reabrió después el lugar del acontecimiento, argumentando que ciertos sucesos transforman las estructuras mismas y que una ciencia social histórica necesita una temporalidad capaz de albergar contingencia y secuencia (Sewell, 2005). Y Jo Guldi y David Armitage reclamaron, en un manifiesto polémico, el retorno de las escalas largas a la historiografía, con ayuda de métodos digitales (Guldi y Armitage, 2014). La cliodinámica se sitúa en el extremo largo de ese espectro, y por eso está especialmente expuesta a los problemas de esta clase.

### El mecanismo: cómo una decisión temporal se convierte en resultado

Conviene tener un mapa de los lugares donde el tiempo interviene entre el proceso histórico y la conclusión publicada.

```mermaid
flowchart TD
    A[Proceso historico continuo o discontinuo] --> B[Registro documental con intensidad variable]
    B --> C[Datacion con error]
    C --> D[Eleccion de ventana]
    D --> E[Eleccion de resolucion y agregacion]
    E --> F[Suavizado o eliminacion de tendencia]
    F --> G{Patron observado}
    G --> H[Quiebre]
    G --> I[Ciclo]
    G --> J[Sincronia]
    H --> K{Sobrevive al cambiar ventana, escala y filtro}
    I --> K
    J --> K
    K -->|Si| L[Candidato a explicacion historica]
    K -->|No| M[Posible artefacto: reportar]
```

Cada caja entre el proceso y el patrón puede generar o destruir estructura. Un cambio en la intensidad del registro —un nuevo obispo que exige libros parroquiales, un incendio de archivo— puede producir un quiebre. Un error de datación ensancha los acontecimientos súbitos y los vuelve graduales, y el redondeo de fechas a años terminados en cero puede concentrarlos. La ventana decide qué máximos existen. La agregación promedia fluctuaciones opuestas. El suavizado crea autocorrelación. El rombo final resume la disciplina de trabajo: un patrón se toma en serio cuando sobrevive a variaciones razonables de todas esas decisiones.

### Medición: escalas, resolución y retardos

Cuatro duraciones se confunden con frecuencia y conviene escribirlas por separado. La **resolución** es propiedad de los datos. La **ventana** es propiedad del estudio. La **duración característica** es propiedad del proceso: una epidemia urbana puede desplegarse en meses, una transición en la tenencia de la tierra en generaciones. El **retardo causal** es el tiempo entre el cambio en la causa y la respuesta del resultado.

Entre ellas hay relaciones de viabilidad. Para estimar un retardo de dos años se necesita resolución mejor que dos años; con datos decenales, causa y efecto caerán en la misma fila y la precedencia será invisible. Para afirmar que un proceso oscila con periodo de dos siglos se necesita una ventana que contenga varios periodos; con trescientos años de datos se observa, a lo sumo, una oscilación y media, y una curva con una subida y una bajada es compatible con un ciclo, con un episodio único y con muchas otras cosas. Y para distinguir causa de tendencia compartida se necesita que la causa varíe en escalas distintas de la tendencia.

El error de datación añade otra capa. Si la fecha de un asentamiento abandonado se conoce con un intervalo de ochenta años, la afirmación de que su abandono coincidió con una sequía de diez años es muy débil, por sugestiva que sea la superposición en un gráfico. Una práctica sana consiste en propagar la incertidumbre: sortear fechas dentro de sus intervalos, repetir el análisis muchas veces y reportar en qué fracción de los sorteos se mantiene la conclusión. La clase C053 desarrolla esa técnica y la C110 la aplica a registros paleoclimáticos.

### Variantes: tres maneras de periodizar

La **periodización heredada** adopta los cortes de la historiografía o de la memoria política: reinados, dinastías, constituciones. Tiene la ventaja de conectar con la literatura y el riesgo de que los cortes hayan sido fijados mirando el mismo resultado que se quiere explicar. Si el fin de un periodo se define por una guerra civil, «los periodos terminan en guerras civiles» será verdadero por construcción.

La **periodización teórica** deriva los cortes de un modelo. El ejemplo dominante en este programa es el ciclo secular, con fases de expansión, estanflación, crisis y depresión definidas por configuraciones de indicadores demográficos, económicos y políticos (Turchin y Nefedov, 2009). Su ventaja es que arriesga predicciones sobre qué debe acompañar a qué. Su riesgo es la elasticidad: si las fronteras entre fases pueden moverse unas décadas en cada caso hasta que los indicadores encajen, la prueba pierde dientes. La clase C082 examina ese esquema en detalle.

La **periodización estimada** deja que un procedimiento estadístico localice los cambios. Gregory Chow propuso una prueba clásica para decidir si los coeficientes de una regresión son iguales antes y después de una fecha dada (Chow, 1960). Cuando la fecha no se conoce de antemano y se busca la que maximiza el contraste, los valores críticos habituales dejan de servir, porque se ha elegido el mejor de muchos cortes posibles; Donald Andrews desarrolló pruebas para ese caso (Andrews, 1993), y Jushan Bai y Pierre Perron, métodos para estimar varios quiebres (Bai y Perron, 2003). La ventaja es la explicitud. El riesgo es olvidar que el algoritmo encontrará *algún* mejor corte en cualquier serie.

Las tres se pueden combinar de manera productiva: proponer el corte por teoría, estimarlo de manera independiente y comparar con la fecha heredada. La coincidencia de las tres vale más que cualquiera por separado. La discrepancia es, a menudo, el hallazgo.

### Frontera: ciclos, suavizado y sincronía

El problema más traicionero para una disciplina interesada en ciclos fue señalado hace casi un siglo por Eugen Slutzky: sumar o promediar móvilmente shocks puramente aleatorios produce series con ondulaciones de apariencia regular (Slutzky, 1937). La intuición es simple. Dos valores contiguos de una media móvil comparten casi todos sus términos, de modo que la serie suavizada no puede cambiar de dirección bruscamente; sube durante un rato, baja durante otro, y el ojo ve un ciclo cuyo periodo lo ha puesto, en buena parte, la anchura del filtro. Charles Nelson y Heejoon Kang mostraron un problema emparentado: quitar una tendencia lineal determinista a una serie que en realidad sigue un paseo aleatorio induce periodicidad espuria en los residuos, con periodos ligados a la longitud de la muestra (Nelson y Kang, 1981).

La consecuencia para la investigación cliodinámica es directa. Una curva de inestabilidad construida contando sucesos, suavizada con una ventana ancha y con la tendencia removida mostrará ondas. Para sostener que las ondas son históricas hay que aplicar el mismo tratamiento a series sintéticas sin ciclo y mostrar que la serie real es distinguible de ellas, o hallar la periodicidad antes de suavizar. La clase C086 estudia el caso contrario, en que sí existen mecanismos capaces de generar ciclos endógenos, y la tensión entre ambas clases es deliberada: que un artefacto pueda producir ondas no demuestra que ninguna onda sea real.

La sincronía plantea un problema paralelo. Cuanto más ancha es la ventana dentro de la cual dos sucesos cuentan como simultáneos, más coincidencias habrá por azar. Cuanto más laxa es la definición de suceso, también. La prueba adecuada compara con un modelo nulo que conserve la frecuencia de sucesos de cada región y destruya solo su alineación. Aplicada a la crisis del XVII, la pregunta deja de ser «¿hubo desórdenes en muchos lugares?», cuya respuesta es obviamente afirmativa, y pasa a ser «¿hubo más desórdenes mayores alineados en 1635–1665 que en otras ventanas de treinta años, dado cuántos desórdenes tenía cada región de todos modos?». Esa segunda pregunta es mucho más difícil, requiere catálogos de sucesos construidos con la misma regla dentro y fuera del periodo famoso, y es la que daría contenido al adjetivo *general*.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C003](../../assets/diagramas/clases/C003-ejemplo.svg)

Trabajaremos con doce décadas **ficticias** de revueltas registradas en una provincia imaginaria, Valdemora, numeradas de 1 a 12:

| Década | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Revueltas (ficticio) | 2 | 3 | 2 | 4 | 3 | 2 | 7 | 8 | 6 | 9 | 7 | 8 |

**Paso 1. El modelo sin cambio.** La media global es $61/12 \approx 5{,}08$. Medimos el desajuste con la suma de cuadrados de las desviaciones:

$$
SC_0=\sum_{t=1}^{12}(y_t-\bar y)^2 = 389-\frac{61^2}{12}\approx 78{,}92 .
$$

**Paso 2. Modelos con un quiebre.** Para cada corte posible después de la década $k$ calculamos la media de cada tramo y sumamos sus desajustes:

$$
SC(k)=\sum_{t\le k}(y_t-\bar y_{1:k})^2+\sum_{t>k}(y_t-\bar y_{k+1:12})^2 .
$$

Tres candidatos bastan para ver la forma:

| Corte tras la década | Media anterior | Media posterior | $SC(k)$ |
|---|---|---|---|
| 5 | 2,80 | 6,71 | 34,23 |
| 6 | 2,67 | 7,50 | 8,83 |
| 7 | 3,29 | 7,60 | 24,63 |

El corte tras la década 6 reduce el desajuste de 78,92 a 8,83, es decir, en un 89 %. Obsérvese además lo afilado del mínimo: moverlo una década en cualquier dirección triplica o cuadruplica el error.

**Paso 3. El rival: una tendencia.** Antes de anunciar un quiebre, ajustamos una recta $\hat y_t=a+bt$. Con $\sum(t-\bar t)(y_t-\bar y)=90{,}5$ y $\sum(t-\bar t)^2=143$, la pendiente es $b\approx 0{,}633$ revueltas por década y la suma de cuadrados residual es

$$
SC_{\text{recta}} = 78{,}92-\frac{90{,}5^2}{143}\approx 21{,}64 .
$$

La recta explica bastante, pero el escalón deja un error dos veces y media menor con un número comparable de parámetros (dos medias y una fecha frente a intercepto y pendiente). En estos datos ficticios, el quiebre es la mejor descripción.

**Paso 4. La contraprueba.** Aplicamos el mismo buscador a una serie que crece sin ningún quiebre: $1,2,3,\dots,12$. Su desajuste global es 143. El mejor corte es, por simetría, tras la década 6, y deja $17{,}5+17{,}5=35$. **El algoritmo «explica» el 76 % de la varianza con un quiebre que no existe**, mientras que la recta lo explica todo. Si no hubiésemos ajustado el rival, habríamos encontrado un cambio de régimen en una línea recta.

**Paso 5. Preguntar por el registro.** Supongamos que la nota archivística ficticia dice que en la década 7 se creó una intendencia obligada a informar de todo alboroto. El quiebre estimado coincide con un cambio en la máquina que produce los datos. La evidencia estadística a favor de un escalón sigue intacta; lo que se derrumba es su interpretación como aumento de la conflictividad.

**Paso 6. Redactar.** «La serie de revueltas registradas en Valdemora presenta un cambio de nivel entre las décadas 6 y 7, mejor descrito por un escalón que por una tendencia lineal. El cambio coincide con la creación de una intendencia con obligación de informe, por lo que no puede distinguirse, con esta fuente, un aumento de las revueltas de un aumento de su registro». El siguiente paso de investigación es evidente: buscar una fuente cuya producción no haya cambiado en esa década, por ejemplo causas criminales de un tribunal preexistente.

## 💻 Práctica en código

El programa reproduce el efecto Slutzky. Genera ruido blanco, es decir, valores independientes sin memoria ni ciclo alguno, y le aplica medias móviles de distinta anchura. Para cada versión calcula dos cosas: la autocorrelación de orden uno y la distancia media entre máximos locales, que es una estimación ingenua del «periodo» que vería un observador.

```python
import random

def media_movil(x, w):
    return [sum(x[i:i + w]) / w for i in range(len(x) - w + 1)]

def autocorr(x):
    m = sum(x) / len(x)
    num = sum((a - m) * (b - m) for a, b in zip(x, x[1:]))
    den = sum((a - m) ** 2 for a in x)
    return num / den

def periodo_aparente(x, radio):
    picos = [i for i in range(radio, len(x) - radio)
             if x[i] == max(x[i - radio:i + radio + 1])]
    if len(picos) < 2:
        return float("nan")
    return (picos[-1] - picos[0]) / (len(picos) - 1)

rng = random.Random(3)
ruido = [rng.gauss(0, 1) for _ in range(60000)]

print(f"{'ventana':>7s} {'autocorr':>9s} {'periodo aparente':>17s}")
for w in (1, 5, 11, 25, 51):
    s = media_movil(ruido, w)
    r = max(1, w // 3)
    print(f"{w:7d} {autocorr(s):9.2f} {periodo_aparente(s, r):17.1f}")

# cuatro siglos anuales sin ciclo, suavizados con 25 anos, en caracteres
serie = media_movil([rng.gauss(0, 1) for _ in range(424)], 25)
lo, hi = min(serie), max(serie)
for i in range(0, 400, 10):
    pos = int(50 * (serie[i] - lo) / (hi - lo))
    print(f"{1500 + i} |" + " " * pos + "*")
```

La tabla inicial contiene la lección. Con ventana 1, que equivale a no suavizar, la autocorrelación es prácticamente cero y los máximos locales están muy próximos. A medida que la ventana crece, la autocorrelación se acerca a uno y el periodo aparente se alarga con ella. Nadie puso esos periodos en los datos: los puso el filtro.

Debajo, el programa dibuja cuatro siglos de esa misma materia sin estructura, suavizada a veinticinco años, con fechas de 1500 en adelante. Míralo de lado y es difícil no ver fases de expansión, crisis y recuperación. Haz el ejercicio de ponerles nombre antes de recordar de dónde vienen. Después cambia la semilla: las «crisis» se mudan de siglo. Como extensión, sustituye el ruido blanco por un paseo aleatorio, réstale su recta de ajuste y aplica `periodo_aparente`; obtendrás una versión del resultado de Nelson y Kang.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** los resultados técnicos de la clase. El suavizado induce autocorrelación y puede generar ondulaciones en ruido; la eliminación inadecuada de tendencias puede inducir periodicidad; y buscar la fecha de quiebre que maximiza el ajuste invalida los umbrales de significación pensados para una fecha fijada de antemano. Son propiedades de los procedimientos, demostrables y reproducibles, y valen con independencia del tema histórico.

**Sostiene con firmeza**, también, que varias sociedades del siglo XVII atravesaron episodios de desorden político, guerra y penuria de extrema gravedad. Ninguna de las objeciones de periodización niega la Guerra de los Treinta Años ni la caída de los Ming.

**Sostiene moderadamente** que hubo, en partes importantes de Europa, un cambio de tendencias demográficas y de precios entre el siglo XVI y el XVII, con estancamiento o desaceleración tras una fase expansiva. La fecha del giro y su intensidad varían mucho por región, y algunas economías, notablemente la neerlandesa durante buena parte del periodo, se resisten a la etiqueta (de Vries, 2009).

**Es materia de debate** que exista *una* crisis general, con límites comunes y una sincronía superior a la de otras ventanas de igual anchura. Los argumentos a favor acumulan casos y mecanismos conectores, sobre todo climáticos y fiscales (Parker, 2013). Los argumentos en contra señalan la selección de fechas por región y la carga teórica de la categoría (Dewald, 2008). Ninguno de los dos lados suele presentar la comparación con un modelo nulo que resolvería la parte estadística de la disputa.

**Es materia de debate** la existencia de ciclos seculares con periodicidad y fases comunes. Hay mecanismos propuestos y estudios de caso compatibles (Turchin y Nefedov, 2009); hay también margen en la colocación de fronteras, ventanas cortas en relación con el periodo postulado y riesgo de artefacto en series suavizadas.

**No sostiene** que toda periodización sea arbitraria ni que todo ciclo sea ilusión. De «este procedimiento puede fabricar el patrón» no se sigue «el patrón es falso». Lo que se sigue es una carga de la prueba: mostrar que el patrón sobrevive a la versión del análisis que no puede fabricarlo.

## 🌎 Desde Chile y América Latina

La historiografía chilena ofrece un laboratorio de periodización particularmente claro, porque sus cortes canónicos son en gran parte políticos y constitucionales: 1810, 1833, 1891, 1925, 1973, 1990. Cada uno contiene una tesis. Mario Góngora organizó su ensayo sobre la noción de Estado en torno a la idea de que el Estado dio forma a la nación y que el orden heredado del siglo XIX se descompuso en una época posterior de «planificaciones globales» (Góngora, 1981). Gabriel Salazar y Julio Pinto proponen mirar el mismo lapso desde los sujetos sociales, la legitimidad y la ciudadanía, con lo que fechas que en el relato estatal son fundaciones pasan a ser cierres o derrotas (Salazar y Pinto, 1999). Elegir entre ambos esquemas antes de construir un panel equivale a elegir qué variables mostrarán quiebres.

Un ejercicio cliodinámico honesto puede invertir la operación: tomar series de recaudación, población, precios y conflictividad, estimar los quiebres de cada una por separado y preguntar cuántos coinciden con los cortes constitucionales. La compilación de estadísticas históricas de Díaz, Lüders y Wagner hace viable la primera parte para varias series (Díaz et al., 2016), con la cautela de revisar empalmes y cambios de método, que son quiebres de registro en estado puro.

A escala regional hay un problema adicional de importación. Periodos como «Antiguo Régimen», «modernidad temprana» o «crisis del XVII» fueron definidos mirando Europa. Para los Andes, el colapso demográfico indígena, las reorganizaciones toledanas del trabajo y el tributo y los ciclos de la plata sugieren otros bordes; para el Wallmapu independiente, los cortes de la administración colonial pueden ser irrelevantes o significar otra cosa. La regla práctica es declarar de qué historia proviene cada frontera temporal y probar si el resultado depende de ella.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en parejas): la prueba de los bordes.** Elijan un artículo o capítulo que sostenga una afirmación cuantitativa o semicuantitativa sobre un periodo («entre X e Y aumentó la conflictividad»). En la primera hora, documenten de dónde salen X e Y, qué resolución tienen las fuentes y qué transformaciones se aplicaron a la serie. En la segunda, escriban una nota de periodización de 600 palabras que incluya: la clasificación de cada corte como heredado, teórico o estimado; dos ventanas alternativas defendibles; la predicción de cómo cambiaría la conclusión con cada una; y un posible quiebre de registro dentro del periodo. Cierren con la frase del resumen que ustedes habrían escrito.

**Ejercicio 1 (básico).** Indica qué duración está en juego en cada caso (resolución, ventana, duración característica o retardo): (a) los censos disponibles son de cada diez años; (b) los salarios responden a una mala cosecha al año siguiente; (c) el estudio cubre de 1590 a 1690; (d) una generación de herederos tarda unos treinta años en alcanzar la edad de disputar cargos.

<details>
<summary>Solución</summary>

(a) Resolución. (b) Retardo causal. (c) Ventana de observación. (d) Duración característica de un proceso, que además implica un retardo potencial entre un aumento de la natalidad en la élite y un aumento de los aspirantes a cargos.

</details>

**Ejercicio 2 (básico-intermedio).** Calcula el mejor punto de quiebre en la media de la serie ficticia $4, 5, 3, 10, 11, 9$ y la reducción porcentual del desajuste.

<details>
<summary>Solución</summary>

La media global es 7 y la suma de cuadrados es $9+4+16+9+16+4=58$. El corte tras el tercer valor da medias 4 y 10, con desajuste $2+2=4$. Los cortes vecinos son mucho peores. La reducción es $1-4/58\approx 93\,\%$. Con seis datos, sin embargo, la estimación es muy frágil y debe acompañarse de una razón externa.

</details>

**Ejercicio 3 (intermedio).** Dos regiones tienen, cada una, rebeliones mayores con probabilidad 0,5 en cualquier ventana de cincuenta años y con probabilidad 0,15 en cualquier ventana de diez, independientemente. ¿Cuál es la probabilidad de que ambas tengan una rebelión en la misma ventana, en cada caso? ¿Qué enseña?

<details>
<summary>Solución</summary>

Con ventana de cincuenta años, $0{,}5\times0{,}5=0{,}25$. Con ventana de diez, $0{,}15\times0{,}15\approx0{,}023$. Una coincidencia dentro de medio siglo ocurre por puro azar una de cada cuatro veces; dentro de una década, unas dos de cada cien. La fuerza de un argumento de sincronía depende críticamente de la anchura de la ventana, que por eso debe fijarse antes de buscar coincidencias.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un autor cuenta disturbios por año entre 1500 y 1800, aplica una media móvil de 25 años, resta una tendencia lineal y reporta un ciclo de unos sesenta años. Diseña una prueba que pueda ejecutar en una tarde para saber si debe creerse el ciclo.

<details>
<summary>Solución</summary>

Generar muchas series sintéticas sin ciclo que conserven rasgos básicos de la real (longitud, media, varianza y, en una segunda versión, persistencia de corto plazo), aplicarles exactamente el mismo procesamiento y medir en cada una la intensidad del ciclo más fuerte en un rango de periodos. Si la serie real no cae en la cola extrema de esa distribución, el ciclo no es distinguible del artefacto. Debe compararse el máximo sobre todos los periodos buscados, porque el autor no fijó sesenta de antemano, y conviene repetir con la serie sin suavizar.

</details>

**Ejercicio 5 (avanzado).** Una teoría predice que la fase de crisis de un ciclo secular comienza cuando el salario real ha caído y los ingresos estatales per cápita se han deteriorado. Un equipo fecha el inicio de la crisis en cada país «en la década en que se hace evidente el colapso político» y comprueba después que los salarios habían caído antes. Identifica el problema y propón un protocolo que lo evite.

<details>
<summary>Solución</summary>

La fecha de la fase se fijó mirando el resultado político, y la prueba se redujo a verificar un antecedente en casos ya seleccionados por haber colapsado. Faltan los periodos con salarios en caída y sin colapso. Protocolo: definir de antemano una regla que marque el inicio de la fase solo con indicadores económicos y fiscales, aplicarla a ciegas a todas las décadas de todos los países elegibles, registrar las fechas resultantes y solo entonces revelar la serie de colapsos políticos. Reportar la proporción de alarmas seguidas de colapso, la proporción de colapsos precedidos de alarma y la tasa base de colapso.

</details>

## ⚠️ Errores frecuentes

**Suavizar y después buscar ciclos.** Es la vía más corta hacia un hallazgo espurio. Si el suavizado es necesario para visualizar, la inferencia debe hacerse sobre la serie cruda o contra un nulo que haya pasado por el mismo filtro.

**Tratar la fecha de máximo ajuste como fecha de un suceso.** Un estimador de quiebre devuelve una fecha con incertidumbre, a veces de décadas. Atribuirla a un decreto concreto porque cae cerca es razonar hacia atrás.

**Confundir formato anual con información anual.** Una celda por año no garantiza una observación por año. Conviene añadir al conjunto de datos una columna que distinga valores observados, interpolados y empalmados.

**Elegir inicio y final por los extremos.** Tasas de crecimiento calculadas de valle a cima, o de cima a valle, exageran cualquier tendencia. La sensibilidad a mover cada borde unos años debe reportarse.

**Contar coincidencias sin contar oportunidades.** Diez regiones en crisis dentro de setenta años impresionan hasta que se pregunta cuántas regiones estaban en crisis en otros tramos de setenta años.

**Descartar un patrón porque podría ser artefacto.** El escepticismo tiene que terminar en una prueba. Decir que un filtro puede crear ondas es el comienzo de la objeción; correr el nulo es el final.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. ¿Por qué una periodización heredada puede volver verdadera por construcción la hipótesis que se quiere probar?
2. Explica con tus palabras por qué una media móvil de ruido blanco parece cíclica.
3. ¿Qué modelo rival hay que ajustar siempre antes de anunciar un quiebre en la media?
4. ¿Qué dos decisiones inflan con más facilidad una estimación de sincronía?
5. En el ejemplo de Valdemora, ¿qué parte de la conclusión sobrevivió a la nota sobre la intendencia y qué parte no?
6. Enuncia qué evidencia te haría aceptar que hubo una crisis *general* en el siglo XVII, y qué evidencia te haría rechazarlo.

La nota de periodización del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Procedencia de los cortes | 25 % | Se dan por obvios | Clasificados y atribuidos | Identifica qué tesis contiene cada corte |
| Resolución y transformaciones | 20 % | No se mencionan | Descritas | Relaciona cada una con un artefacto posible |
| Sensibilidad a la ventana | 25 % | Una sola ventana | Dos alternativas defendibles | Predice antes de recalcular cómo cambia el resultado |
| Quiebres de registro | 15 % | Ignorados | Se nombra uno | Propone una fuente de control |
| Redacción de la conclusión | 15 % | Afirma más que los datos | Ajustada | Distingue resultado estadístico e interpretación histórica |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un siglo del calendario no es por eso un periodo con sentido.
> - Tener una fila por año no significa tener información de cada año.
> - Suavizar una serie puede crear ciclos donde no los había.
> - La fecha de un quiebre estimado tiene incertidumbre, a veces grande.
> - Conviene probar si el resultado aguanta con otros cortes.
>
> **Si te quedas con una sola idea:** dónde cortas el tiempo puede decidir lo que vas a encontrar.
>
> 💡 **Tip:** Cada vez que veas un gráfico en la clase, mira primero en qué año empieza y pregúntate qué pasaría si empezara en otro.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Braudel, F. (1958). *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations. — La formulación clásica de la pluralidad de tiempos. Leer preguntando qué datos requiere cada escala.
- Le Goff, J. (2014). *Faut-il vraiment découper l'histoire en tranches?*. Seuil. — Ensayo breve sobre la historia de la periodización. Buena primera lectura antes de adoptar cortes heredados.
- Koselleck, R. (1979). *Vergangene Zukunft: Zur Semantik geschichtlicher Zeiten*. Suhrkamp. — Historia de los conceptos temporales. Leer pensando qué forma temporal importa la palabra crisis.
- Sewell, W. H. (2005). *Logics of History: Social Theory and Social Transformation*. University of Chicago Press. — Teoría del acontecimiento y de la temporalidad. Empezar por los capítulos sobre eventos.
- Guldi, J., Armitage, D. (2014). *The History Manifesto*. Cambridge University Press. — Defensa polémica de las escalas largas. Leer preguntando qué costes de la larga duración quedan sin discutir.
- Slutzky, E. (1937). *The summation of random causes as the source of cyclic processes*. Econometrica. — El artículo sobre ciclos generados por promediar ruido. Mirar primero las figuras y después la definición del procedimiento.
- Nelson, C. R., Kang, H. (1981). *Spurious periodicity in inappropriately detrended time series*. Econometrica. — Periodicidad inducida al quitar tendencias. Leer antes de analizar residuos de series históricas.
- Chow, G. C. (1960). *Tests of equality between sets of coefficients in two linear regressions*. Econometrica. — Prueba clásica de cambio estructural con fecha conocida. Fijarse en qué se supone conocido.
- Andrews, D. W. K. (1993). *Tests for parameter instability and structural change with unknown change point*. Econometrica. — Inferencia cuando la fecha se busca. Leer la introducción para entender por qué cambian los valores críticos.
- Bai, J., Perron, P. (2003). *Computation and analysis of multiple structural change models*. Journal of Applied Econometrics. — Estimación de varios quiebres. Útil como referencia operativa para trabajos propios.
- Turchin, P., Nefedov, S. A. (2009). *Secular Cycles*. Princeton University Press. — Periodización teórica por fases. Leer un capítulo de caso anotando cómo se fija cada frontera.
- Hobsbawm, E. J. (1954). *The General Crisis of the European Economy in the 17th Century*. Past & Present. — Una datación desde la economía. Comparar sus fechas con las de Trevor-Roper.
- Trevor-Roper, H. R. (1959). *The General Crisis of the Seventeenth Century*. Past & Present. — Una datación desde la política. Preguntar qué forma temporal supone.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Causas lentas y estallidos breves. Leer atendiendo a los retardos.
- Parker, G. (2013). *Global Crisis: War, Climate Change and Catastrophe in the Seventeenth Century*. Yale University Press. — La ventana global. Útil para discutir qué se necesitaría para probar sincronía.
- Dewald, J. (2008). *Crisis, chronology, and the shape of European social history*. The American Historical Review. — Crítica de la cronología de la crisis. Leer como objeción al explanandum.
- de Vries, J. (2009). *The economic crisis of the seventeenth century after fifty years*. Journal of Interdisciplinary History. — Heterogeneidad regional de la contracción. Leer junto con Parker.
- Góngora, M. (1981). *Ensayo histórico sobre la noción de Estado en Chile en los siglos XIX y XX*. Ediciones La Ciudad. — Periodización de Chile desde el Estado. Leer preguntando qué series mostrarían sus quiebres.
- Salazar, G., Pinto, J. (1999). *Historia contemporánea de Chile*. LOM Ediciones. — Periodización desde sujetos sociales y legitimidad. Contrastar con Góngora en torno a una misma fecha.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras*. Ediciones UC. — Series largas para poner a prueba cortes chilenos. Revisar empalmes antes de estimar quiebres.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C002 · Historia, cliometría y ciencias sociales](../B01-fundamentos-y-epistemologia/C002-historia-cliometria-y-ciencias-sociales.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C004 · Causalidad histórica y mecanismos →](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
