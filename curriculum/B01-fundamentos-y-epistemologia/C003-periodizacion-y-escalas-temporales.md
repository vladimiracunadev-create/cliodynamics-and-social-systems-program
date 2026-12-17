<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C002 · Historia, cliometría y ciencias sociales](../B01-fundamentos-y-epistemologia/C002-historia-cliometria-y-ciencias-sociales.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C004 · Causalidad histórica y mecanismos →](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C003 · Periodización y escalas temporales

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la detección de quiebres y los artefactos del suavizado y de la agregación temporal son resultados técnicos establecidos; la validez de periodizaciones históricas concretas es otra cuestión y suele estar en disputa.

![Una misma curva de conflictividad leída con tres ventanas temporales distintas](../../assets/diagramas/clases/C003.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De algo que parece inocente y no lo es: decidir cuándo empieza y termina lo que estudias, y si lo miras año a año o década a década. La clase muestra que esas decisiones pueden fabricar por sí solas cortes, tendencias o ciclos que después parecen descubrimientos.
>
> **Piénsalo así.** Si te pesas solo de enero a marzo, después de las fiestas, vas a concluir que adelgazas sin parar. Si te pesas de octubre a diciembre, que engordas. Eres la misma persona; cambió el tramo que elegiste mirar.
>
> **Al terminar vas a poder** justificar el periodo y la escala de un estudio, y sospechar cuando un ciclo o un quiebre puede haber sido producido por el método.
<!-- /intro -->

## 🏛️ Caso de apertura

Cinco historiadores reciben el encargo de fechar la crisis general del siglo XVII.

El primero, mirando el comercio y la producción europea, propone que el deterioro se hace visible hacia 1620, con la crisis comercial de esos años, y que se prolonga hasta bien entrada la segunda mitad del siglo; es una datación cercana al espíritu de Hobsbawm (1954). La segunda, interesada en la relación entre sociedad y Estado, concentra la mirada en las décadas de 1640 y 1650, cuando coinciden revoluciones y revueltas; es el núcleo del argumento de Trevor-Roper (1959). El tercero, que sigue presiones demográficas y fiscales, necesita empezar mucho antes, en el crecimiento del siglo XVI, porque su causa tarda generaciones en madurar (Goldstone, 1991). La cuarta incorpora clima y catástrofe y trabaja con una ventana global que abarca, según el episodio, desde la década de 1610 hasta la de 1680 o más (Parker, 2013). El quinto contesta que el encargo está mal planteado: la categoría se sostiene seleccionando fechas favorables en cada región, y la forma misma de la cronología condiciona qué historia social puede contarse (Dewald, 2008).

Obsérvese lo que ocurre si cada uno entrega su ventana a un estadístico. Con la primera, el resultado dominante será una variable económica. Con la segunda, el estallido parecerá súbito y se buscarán detonantes. Con la tercera, el mismo estallido será el final de una acumulación lenta y los detonantes parecerán casi intercambiables. Con la cuarta, la coincidencia entre regiones será alta, en parte porque setenta años es un blanco muy grande: en una ventana de esa anchura, muchas sociedades complejas habrán tenido alguna desgracia mayor.

Ninguno ha falsificado un dato. La diferencia está en los límites y en la escala, decisiones tomadas antes del análisis y que raramente figuran entre los supuestos. El objetivo de la clase es traerlas a la sección de métodos, donde pueden discutirse, y disponer de algunas herramientas para averiguar cuánto pesan.

## 🎯 Propósito

Lo inquietante de esos cinco historiadores es que podrían trabajar con la misma caja de documentos y entregarte cinco conclusiones distintas sin que ninguno haya mentido. Cada uno tomó, antes de calcular nada, dos decisiones que parecen de puro trámite: **dónde empieza y termina lo que estudia, y en qué unidad de tiempo lo mira**. A la primera la llamamos periodización y a la segunda, elección de escala.

El problema que vas a aprender a resolver es cómo saber si un periodo, un quiebre o un ciclo está en la historia o lo pusiste tú con la manera de mirarla. No es una sospecha abstracta. Vas a ver una línea recta en la que un algoritmo encuentra un «cambio de época», números sacados al azar que después de promediarlos parecen cuatro siglos de auges y crisis, y un salto en las revueltas de una provincia que coincide con la llegada de un funcionario obligado a anotarlas. Cada uno se desarma con una prueba concreta, y las tres pruebas las puedes hacer tú.

Esto pega de lleno en el caso del bloque. Cuando preguntas si puede explicarse la crisis general del siglo XVII ya diste por supuestas tres cosas: que hay un *siglo* (unos límites), que hay una *crisis* (una discontinuidad) y que es *general* (una simultaneidad entre lugares). Al terminar deberías poder separarlas y decir cómo pondrías a prueba cada una.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** una periodización como heredada, teórica o estimada, y señalar el riesgo principal de cada una.
2. **Distinguir** resolución, ventana de observación, duración del proceso y retardo causal.
3. **Calcular** a mano la ubicación de un punto de quiebre en la media de una serie corta y compararla con un modelo de tendencia.
4. **Demostrar con código** que suavizar ruido puede generar oscilaciones de apariencia cíclica.
5. **Evaluar** una afirmación de sincronía entre regiones teniendo en cuenta la anchura de la ventana y el error de datación.
6. **Diseñar** un análisis de sensibilidad a los límites del periodo.
7. **Redactar** una nota de periodización para la sección de métodos de un trabajo.

**Prerrequisitos:** [C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) y [C002](../B01-fundamentos-y-epistemologia/C002-historia-cliometria-y-ciencias-sociales.md). Aritmética de medias y sumas de cuadrados; no se requiere estadística previa.

## 🧩 Conceptos clave

**Periodo.** Es un tramo de tiempo que tratamos como una unidad porque dentro de él algo importante se mantiene parecido y en sus bordes cambia. «Los años en que el tributo se cobraba por comunidad» es un periodo útil si tu pregunta es fiscal: puedes decir qué se conserva dentro y qué se rompe al final. «El siglo XVII», así sin más, es solo calendario; a la producción de trigo le da lo mismo que el año termine en dos ceros.

**Resolución temporal.** Es lo más fino que tus datos te dejan ver, igual que los píxeles de una foto. Si tienes censos cada diez años no puedes saber si la peste llegó antes o después de la revuelta de 1643: ambas caen en el mismo píxel. Y ojo con un disfraz frecuente: una tabla con una fila por año, rellenada calculando valores intermedios entre censos (interpolando), parece anual y sigue teniendo resolución de una década.

**Ventana de observación.** Es desde cuándo hasta cuándo miras. Parece inocente hasta que haces la prueba: toma cualquier serie de precios, empieza en su año más barato, termina en el más caro y habrás «descubierto» una inflación enorme. Por eso una ventana se declara con su primera fecha, su última fecha y, sobre todo, con la razón por la que elegiste esas dos.

**Punto de quiebre.** Es la fecha en que el proceso pasa a comportarse de otra manera: cambia su nivel habitual o el ritmo al que crece. Si una provincia tenía unas tres revueltas por década y de pronto tiene ocho, y así se queda, hay un candidato a quiebre. Se confunde fácilmente con una subida pareja: corta por la mitad una escalera regular y la mitad de arriba tendrá un promedio mucho mayor que la de abajo sin que en el medio haya pasado nada.

**Sincronía.** Decimos que hay sincronía cuando cosas que ocurren en lugares distintos coinciden en el tiempo *más de lo que coincidirían por azar*. Todo el peso está en esa última parte. Que diez reinos hayan tenido una guerra dentro del mismo medio siglo no impresiona si en esa época casi todos guerreaban todo el tiempo. La manera de medirla es barajar al azar las fechas de cada región, muchas veces, y ver con qué frecuencia salen coincidencias como la observada.

**Artefacto temporal.** Es un patrón que fabricó tu procedimiento o la forma en que se llevaban los registros, y que no estaba en lo que pasó. Lo reconoces con un truco de laboratorio: dale a tu método datos inventados que sabes que no tienen el patrón. Si el ciclo aparece igual, era del método. Lo contrario no es automático: que una oscilación resista sin suavizado y en varias fuentes independientes la hace creíble, y todavía falta explicarla.

## 📖 Desarrollo

### Origen intelectual: el tiempo también tiene historia

Dividir el pasado en edades es una práctica con su propia historia. Jacques Le Goff dedicó uno de sus últimos libros a mostrar que divisiones que parecen obvias, como la que separa Edad Media y Renacimiento, fueron construidas en momentos precisos y con propósitos precisos, y a preguntar si es realmente necesario cortar la historia en rebanadas (Le Goff, 2014). Reinhart Koselleck llevó la cuestión más adentro: la propia experiencia del tiempo cambia, y conceptos como *crisis*, *revolución* o *progreso* adquirieron en la modernidad temprana y tardía significados que incluyen una teoría implícita de la aceleración (Koselleck, 1979). Para nuestro caso esto tiene una consecuencia directa: la palabra «crisis» trae incorporada una forma temporal, con un antes relativamente estable, un punto agudo y una resolución. Quien codifica «crisis» ha importado esa forma.

La respuesta más influyente desde la historia fue multiplicar las escalas. Braudel distinguió el acontecimiento, la coyuntura y la larga duración, y defendió que lo que parece explicación en una escala es espuma en otra (Braudel, 1958). William Sewell reabrió después el lugar del acontecimiento, argumentando que ciertos sucesos transforman las estructuras mismas y que una ciencia social histórica necesita una temporalidad capaz de albergar contingencia y secuencia (Sewell, 2005). Y Jo Guldi y David Armitage reclamaron, en un manifiesto polémico, el retorno de las escalas largas a la historiografía, con ayuda de métodos digitales (Guldi y Armitage, 2014). La cliodinámica se sitúa en el extremo largo de ese espectro, y por eso está especialmente expuesta a los problemas de esta clase.

### El mecanismo: cómo una decisión temporal se convierte en resultado

Conviene tener un mapa de los lugares donde el tiempo interviene entre el proceso histórico y la conclusión publicada.

```mermaid
flowchart TD
    A["Proceso histórico continuo o discontinuo"] --> B["Registro documental con intensidad variable"]
    B --> C["Datación con error"]
    C --> D["Elección de ventana"]
    D --> E["Elección de resolución y agregación"]
    E --> F["Suavizado o eliminación de tendencia"]
    F --> G{"Patrón observado"}
    G --> H["Quiebre"]
    G --> I["Ciclo"]
    G --> J["Sincronía"]
    H --> K{"¿Sobrevive al cambiar ventana, escala y filtro?"}
    I --> K
    J --> K
    K -->|Sí| L["Candidato a explicación histórica"]
    K -->|No| M["Posible artefacto: reportar"]
```

Cada caja entre el proceso y el patrón puede generar o destruir estructura. Un cambio en la intensidad del registro —un nuevo obispo que exige libros parroquiales, un incendio de archivo— puede producir un quiebre. Un error de datación ensancha los acontecimientos súbitos y los vuelve graduales, y el redondeo de fechas a años terminados en cero puede concentrarlos. La ventana decide qué máximos existen. La agregación, que es juntar varios años o varias regiones en una sola cifra, promedia subidas y bajadas hasta borrarlas. El suavizado, que es reemplazar cada valor por el promedio de él y sus vecinos, hace que cada año se parezca al anterior aunque no tuviera por qué (eso se llama *autocorrelación*). El rombo final resume la disciplina de trabajo: un patrón se toma en serio cuando sobrevive a variaciones razonables de todas esas decisiones.

### Medición: escalas, resolución y retardos

Cuatro duraciones se confunden con frecuencia y conviene escribirlas por separado. La **resolución** es propiedad de los datos. La **ventana** es propiedad del estudio. La **duración característica** es propiedad del proceso: una epidemia urbana puede desplegarse en meses, una transición en la tenencia de la tierra en generaciones. El **retardo causal** es el tiempo entre el cambio en la causa y la respuesta del resultado.

Entre ellas hay relaciones de viabilidad. Para estimar un retardo de dos años se necesita resolución mejor que dos años; con datos decenales, causa y efecto caerán en la misma fila y la precedencia será invisible. Para afirmar que un proceso oscila con periodo de dos siglos se necesita una ventana que contenga varios periodos; con trescientos años de datos se observa, a lo sumo, una oscilación y media, y una curva con una subida y una bajada es compatible con un ciclo, con un episodio único y con muchas otras cosas. Y para distinguir causa de tendencia compartida se necesita que la causa varíe en escalas distintas de la tendencia.

El error de datación añade otra capa. Si la fecha de un asentamiento abandonado se conoce con un intervalo de ochenta años, la afirmación de que su abandono coincidió con una sequía de diez años es muy débil, por sugestiva que sea la superposición en un gráfico. Una práctica sana consiste en propagar la incertidumbre: sortear fechas dentro de sus intervalos, repetir el análisis muchas veces y reportar en qué fracción de los sorteos se mantiene la conclusión. La clase [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) desarrolla esa técnica y la [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) la aplica a registros paleoclimáticos.

### Variantes: tres maneras de periodizar

La **periodización heredada** adopta los cortes de la historiografía o de la memoria política: reinados, dinastías, constituciones. Tiene la ventaja de conectar con la literatura y el riesgo de que los cortes hayan sido fijados mirando el mismo resultado que se quiere explicar. Si el fin de un periodo se define por una guerra civil, «los periodos terminan en guerras civiles» será verdadero por construcción.

La **periodización teórica** deriva los cortes de un modelo. El ejemplo dominante en este programa es el ciclo secular, con fases de expansión, estanflación, crisis y depresión definidas por configuraciones de indicadores demográficos, económicos y políticos (Turchin y Nefedov, 2009). Su ventaja es que arriesga predicciones sobre qué debe acompañar a qué. Su riesgo es la elasticidad: si las fronteras entre fases pueden moverse unas décadas en cada caso hasta que los indicadores encajen, la prueba pierde dientes. La clase [C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md) examina ese esquema en detalle.

La **periodización estimada** deja que un procedimiento estadístico localice los cambios. Gregory Chow propuso una prueba clásica para decidir si la recta que mejor describe los datos antes de una fecha dada es la misma que los describe después (Chow, 1960; técnicamente, si los coeficientes de una regresión son iguales en los dos tramos). Cuando la fecha no se conoce de antemano y se busca la que maximiza el contraste, los umbrales habituales para decir «esto no es casualidad» dejan de servir, porque se ha elegido el mejor de muchos cortes posibles: es como tirar un dado diez veces y anunciar solo el seis. Donald Andrews desarrolló pruebas para ese caso (Andrews, 1993), y Jushan Bai y Pierre Perron, métodos para estimar varios quiebres (Bai y Perron, 2003). La ventaja es la explicitud. El riesgo es olvidar que el algoritmo encontrará *algún* mejor corte en cualquier serie.

Las tres se pueden combinar de manera productiva: proponer el corte por teoría, estimarlo de manera independiente y comparar con la fecha heredada. La coincidencia de las tres vale más que cualquiera por separado. La discrepancia es, a menudo, el hallazgo.

### Frontera: ciclos, suavizado y sincronía

El problema más traicionero para una disciplina interesada en ciclos fue señalado hace casi un siglo por Eugen Slutzky: sumar o promediar móvilmente shocks puramente aleatorios produce series con ondulaciones de apariencia regular (Slutzky, 1937). La intuición es simple. Dos valores contiguos de una media móvil comparten casi todos sus términos, de modo que la serie suavizada no puede cambiar de dirección bruscamente; sube durante un rato, baja durante otro, y el ojo ve un ciclo cuyo periodo lo ha puesto, en buena parte, la anchura del filtro. Charles Nelson y Heejoon Kang mostraron un problema emparentado. Hay series que se mueven como alguien que da cada paso hacia arriba o hacia abajo tirando una moneda (se llaman *paseos aleatorios*). Si a una serie así le trazas una recta y te quedas con lo que sobra, los residuos, aparecen en ellos ondas falsas cuyo periodo depende de lo larga que sea tu muestra (Nelson y Kang, 1981).

La consecuencia para la investigación cliodinámica es directa. Una curva de inestabilidad construida contando sucesos, suavizada con una ventana ancha y con la tendencia removida mostrará ondas. Para sostener que las ondas son históricas hay que aplicar el mismo tratamiento a series sintéticas sin ciclo y mostrar que la serie real es distinguible de ellas, o hallar la periodicidad antes de suavizar. La clase [C086](../B09-dinamica-de-sistemas-y-simulacion/C086-retardos-oscilaciones-y-ciclos-endogenos.md) estudia el caso contrario, en que sí existen mecanismos capaces de generar ciclos endógenos, y la tensión entre ambas clases es deliberada: que un artefacto pueda producir ondas no demuestra que ninguna onda sea real.

La sincronía plantea un problema paralelo. Cuanto más ancha es la ventana dentro de la cual dos sucesos cuentan como simultáneos, más coincidencias habrá por azar. Cuanto más laxa es la definición de suceso, también. La prueba adecuada compara con un *modelo nulo*, que es un mundo de control fabricado a propósito para que no tenga lo que quieres probar: cada región conserva la misma cantidad de sucesos, pero sus fechas se barajan, de modo que solo se destruye la coincidencia entre regiones. Aplicada a la crisis del XVII, la pregunta deja de ser «¿hubo desórdenes en muchos lugares?», cuya respuesta es obviamente afirmativa, y pasa a ser «¿hubo más desórdenes mayores alineados en 1635–1665 que en otras ventanas de treinta años, dado cuántos desórdenes tenía cada región de todos modos?». Esa segunda pregunta es mucho más difícil, requiere catálogos de sucesos construidos con la misma regla dentro y fuera del periodo famoso, y es la que daría contenido al adjetivo *general*.

## 🧮 Ejemplo trabajado

![Doce décadas ficticias de revueltas en Valdemora con un escalón tras la década 6 y una recta rival](../../assets/diagramas/clases/C003-ejemplo.svg)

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

Lo más firme de esta clase es lo técnico. Que suavizar puede producir ondas en puro ruido, que quitar mal una tendencia puede producir periodicidad y que los umbrales pensados para una fecha fijada de antemano no valen para una fecha buscada son propiedades de los procedimientos. Estamos seguros porque se demuestran matemáticamente y porque tú mismo puedes reproducirlas con veinte líneas de código, hablen tus datos de los Ming o de la venta de helados.

Igual de firme es que varias sociedades del siglo XVII pasaron por desorden político, guerra y penuria de extrema gravedad. Conviene decirlo porque a veces se oye la crítica a la periodización como si negara los hechos: ninguna objeción de esta clase hace desaparecer la Guerra de los Treinta Años ni la caída de los Ming.

Con algo más de reserva podemos afirmar que en partes importantes de Europa cambiaron las tendencias de población y de precios entre el siglo XVI y el XVII, con estancamiento o desaceleración después de una fase de crecimiento. La reserva viene de que la fecha del giro y su fuerza varían mucho según la región, y de que algunas economías, sobre todo la neerlandesa durante buena parte del periodo, se resisten a la etiqueta (de Vries, 2009).

Lo que sigue en disputa es que haya existido *una* crisis general, con límites comunes y más simultaneidad que otros tramos del mismo largo. A favor se acumulan casos y mecanismos que los conectan, sobre todo climáticos y fiscales (Parker, 2013). En contra se señala que las fechas se eligen región por región y que la categoría trae una teoría dentro (Dewald, 2008). Lo curioso es que ninguno de los dos lados suele presentar la comparación con fechas barajadas, que resolvería la parte estadística de la pelea. Algo parecido ocurre con los ciclos seculares de periodo y fases comunes: hay mecanismos propuestos y estudios de caso compatibles (Turchin y Nefedov, 2009), pero también fronteras que se pueden correr, ventanas cortas para un ciclo tan largo y series suavizadas.

Lo que no puedes concluir es que toda periodización sea arbitraria o que todo ciclo sea una ilusión. De «este procedimiento podría fabricar el patrón» no se sigue «el patrón es falso». Lo que se sigue es una tarea: mostrar que el patrón sobrevive a una versión del análisis que no pueda fabricarlo.

## 🌎 Desde Chile y América Latina

La historiografía chilena ofrece un laboratorio de periodización particularmente claro, porque sus cortes canónicos son en gran parte políticos y constitucionales: 1810, 1833, 1891, 1925, 1973, 1990. Cada uno contiene una tesis. Mario Góngora organizó su ensayo sobre la noción de Estado en torno a la idea de que el Estado dio forma a la nación y que el orden heredado del siglo XIX se descompuso en una época posterior de «planificaciones globales» (Góngora, 1981). Gabriel Salazar y Julio Pinto proponen mirar el mismo lapso desde los sujetos sociales, la legitimidad y la ciudadanía, con lo que fechas que en el relato estatal son fundaciones pasan a ser cierres o derrotas (Salazar y Pinto, 1999). Elegir entre ambos esquemas antes de construir un panel equivale a elegir qué variables mostrarán quiebres.

Un ejercicio cliodinámico honesto puede invertir la operación: tomar series de recaudación, población, precios y conflictividad, estimar los quiebres de cada una por separado y preguntar cuántos coinciden con los cortes constitucionales. La compilación de estadísticas históricas de Díaz, Lüders y Wagner hace viable la primera parte para varias series (Díaz et al., 2016), con la cautela de revisar empalmes y cambios de método, que son quiebres de registro en estado puro.

A escala regional hay un problema adicional de importación. Periodos como «Antiguo Régimen», «modernidad temprana» o «crisis del XVII» fueron definidos mirando Europa. Para los Andes, el colapso demográfico indígena, las reorganizaciones toledanas del trabajo y el tributo y los ciclos de la plata sugieren otros bordes; para el Wallmapu independiente, los cortes de la administración colonial pueden ser irrelevantes o significar otra cosa. La regla práctica es declarar de qué historia proviene cada frontera temporal y probar si el resultado depende de ella.

## 🛠️ Taller y ejercicios

**Taller: la prueba de los bordes.** Elige un artículo o capítulo que sostenga algo sobre un periodo, con cifras o casi («entre X e Y aumentó la conflictividad»). Empieza haciendo de detective: averigua de dónde salen X e Y, qué resolución tienen las fuentes y qué le hicieron a la serie antes de mostrártela. Con eso, escribe una nota de periodización de 600 palabras que incluya: la clasificación de cada corte como heredado, teórico o estimado; dos ventanas alternativas defendibles; la predicción de cómo cambiaría la conclusión con cada una; y un posible quiebre de registro dentro del periodo. Termina con la frase de resumen que habrías escrito tú en lugar del autor. Si lo haces con otras personas, predigan por separado cómo cambiará la conclusión antes de comparar.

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

La próxima vez que un libro te diga «a partir de entonces todo cambió», vas a querer preguntarle algunas cosas. Comprueba, con la clase cerrada, que ya sabes cuáles:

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
