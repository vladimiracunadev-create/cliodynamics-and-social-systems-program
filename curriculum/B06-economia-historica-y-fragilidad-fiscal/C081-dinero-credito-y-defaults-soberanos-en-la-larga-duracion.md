<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C036 · Crisis y ciclos económicos](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C037 · Estado, instituciones y capacidad →](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C081 · Dinero, crédito y defaults soberanos en la larga duración

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la recurrencia de los incumplimientos soberanos está ampliamente documentada, pero se disputa qué sostiene el crédito a un deudor que no puede ser ejecutado y cuál es el costo real de incumplir.

![Línea de tiempo en dos carriles: Chile incumple y luego paga con regularidad su deuda en libras hasta 1931, mientras entre 1878 y 1925 deprecia su moneda de papel.](../../assets/diagramas/clases/C081.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo es posible prestarle plata a un Estado, que no se puede embargar y que puede cambiar la moneda en que debe. La clase muestra que «no pagar» puede significar cosas muy distintas, desde atrasarse unos meses hasta desconocer la deuda.
>
> **Piénsalo así.** Un amigo te debe cien lucas. No es lo mismo que te diga «te pago en marzo», «te pago sesenta y quedamos a mano», «te las paso en puntos del supermercado» o «no sé de qué me hablas». En todas te falló, pero tú pierdes cantidades muy distintas.
>
> **Al terminar vas a poder** reconstruir un episodio de incumplimiento soberano distinguiendo su forma, quién perdió cuánto y qué explicaciones compiten.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1822 se colocó en Londres un empréstito a nombre de Chile por un millón de libras. No estaba solo: en el primer lustro de los años veinte, varias repúblicas recién formadas o en formación, además del Imperio de Brasil, levantaron dinero en la City en medio de una euforia por valores latinoamericanos que incluyó compañías mineras y hasta títulos de un territorio inexistente. Tras el pánico financiero de 1825, casi todos esos deudores dejaron de pagar. Frank Griffith Dawson reconstruyó esa primera crisis de deuda latinoamericana, con sus intermediarios, sus comisiones y sus bonistas (Dawson, 1990). Chile estuvo entre los que suspendieron el servicio.

En 1842 Chile llegó a un arreglo con sus acreedores y, en las décadas siguientes, sirvió su deuda externa con una regularidad poco común en la región. Volvió al mercado repetidas veces para financiar ferrocarriles y otras necesidades. Incluso el episodio de la Guerra del Pacífico, con interrupciones y renegociación, terminó con la reputación reforzada por el acceso a la renta salitrera. Carlos Marichal, en su historia de las crisis de deuda latinoamericanas, sitúa esas trayectorias nacionales dentro de oleadas regionales de préstamo y de incumplimiento ligadas al ciclo de los mercados centrales (Marichal, 1989).

Al mismo tiempo, entre 1878 y 1925 Chile vivió la mayor parte de los años con papel moneda inconvertible, con intentos fallidos de retorno al metal y una depreciación prolongada del peso. El mismo Estado que cuidaba con celo sus obligaciones en libras permitió que se erosionara el valor de sus obligaciones en pesos. Frank Whitson Fetter vio en esa historia el peso de coaliciones internas favorables a la depreciación, incluidos deudores hipotecarios (Fetter, 1931).

Y en julio de 1931, con las exportaciones desplomándose y el crédito cerrado, Chile suspendió el servicio de su deuda externa. La normalización tomó años e incluyó arreglos con recortes.

Antes de leer el resto, formula tres explicaciones de por qué un mismo Estado pagaría puntualmente en libras, envilecería su moneda y finalmente suspendería pagos externos. Para cada una, escribe qué debería observarse en los precios de sus bonos, en el comportamiento del comercio o en quién gobernaba. Guarda la hoja: al final de la clase deberías poder decir cuál de tus explicaciones era una de reputación, cuál de sanciones y cuál de economía política interna.

## 🎯 Propósito

Un Estado soberano es un deudor extraño. No se le puede embargar el territorio, no hay tribunal que liquide sus activos y puede cambiar por ley la unidad en que debe. Y sin embargo se le presta, a veces durante siglos y después de incumplimientos repetidos. Tus tres explicaciones del caso intentaban resolver esa paradoja, y la clase te la pone en forma ordenada con sus dos instrumentos: el dinero, que el soberano emite, y el crédito, que otros le conceden.

Para reconstruir un episodio de incumplimiento sin quedarte en la palabra «default» necesitas tres cosas. Primero, saber que ese término nombra cosas distintas: suspender el pago de un cupón (el interés periódico de un bono), reestructurar plazos, pagar en una moneda envilecida, licuar la deuda con inflación o repudiarla. Segundo, saber calcular cuánto perdió un acreedor, que puede ser mucho menos, o mucho más, de lo que sugiere el titular, porque una promesa de pagar todo veinte años después no vale lo mismo que pagarlo hoy. Tercero, conocer las teorías que compiten por explicar por qué se paga o no se paga: reputación, sanciones e información.

El caso del bloque aporta un arco completo. Chile contrajo un empréstito en Londres en los primeros años de su vida independiente y dejó de servirlo, reanudó y construyó después una de las mejores reputaciones de pago de la región durante el siglo XIX, convivió a la vez con décadas de papel moneda inconvertible y terminó suspendiendo pagos en 1931, cuando la base salitrera y el crédito mundial se hundieron juntos. Buen pagador externo y emisor de moneda poco confiable: esa combinación obliga a pensar, y es la que vas a desarmar.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Clasificar** episodios de incumplimiento según su forma jurídica y económica.
2. **Calcular** el recorte sufrido por un acreedor mediante valores presentes y discutir la tasa de descuento.
3. **Inferir** una probabilidad de incumplimiento implícita en el precio de un bono bajo supuestos explícitos.
4. **Exponer** las explicaciones por reputación, por sanciones y por información, con una predicción distintiva de cada una.
5. **Analizar** la relación entre régimen monetario y crédito soberano, incluida la inflación como incumplimiento de deuda en moneda propia.
6. **Criticar** conteos de defaults atendiendo a definición, población en riesgo y dependencia entre episodios.

**Prerrequisitos:** inflación y salarios reales ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)), fragilidad fiscal y deuda ([C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md)) y crisis y ciclos económicos ([C036](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md)). Es útil haber visto análisis de supervivencia ([C079](../B04-estadistica-y-causalidad/C079-analisis-de-supervivencia.md)).

## 🧩 Conceptos clave

**Incumplimiento soberano.** Es que un Estado no cumpla los términos originales de una deuda. Puede tomar muchas formas, de la mora de unos meses al repudio total, y por eso se define con cuidado: impago de capital o intereses más allá del periodo de gracia, o canje en condiciones menos favorables que las pactadas bajo amenaza de impago, con fecha de inicio y de resolución. No toda modificación lo es. La conversión voluntaria de un bono al 6 % por otro al 4 %, cuando el Estado puede rescatar a la par (devolver el valor nominal) y los tenedores que lo deseen cobran en efectivo, es gestión de pasivos, no incumplimiento.

**Recorte.** Es lo que pierde el acreedor en una reestructuración, medido en valor, no en cifras nominales. Se calcula como uno menos el cociente entre el valor presente de los flujos recibidos y el de los flujos prometidos, descontados ambos con la misma tasa, que debe declararse. El valor presente responde a la pregunta de cuánto vale hoy una plata que se cobrará más adelante. Por eso decir que el recorte fue nulo porque se reconoció todo el nominal es engañoso: ese nominal se pagará veinte años más tarde y a menor cupón.

**Probabilidad implícita.** Es la probabilidad de incumplimiento que dejaría contento a un inversionista que paga el precio de mercado de un bono. Se obtiene buscando el valor que iguala el precio observado con el valor esperado descontado de los pagos, dados una tasa libre de riesgo, una recuperación supuesta y neutralidad ante el riesgo (que al inversionista le dé igual una apuesta que su valor esperado). Se malinterpreta con facilidad: leer un diferencial de cinco puntos como «5 % de probabilidad de default» omite la tasa de recuperación y la prima por riesgo.

**Reputación.** Es lo que los acreedores creen sobre la disposición futura del deudor a pagar, a partir de cómo se ha comportado. No se observa; se infiere de cambios en las condiciones de crédito después de conductas informativas, como pagar en una crisis o incumplir en una bonanza, controlando por los fundamentos que se pueden ver. Por eso no basta con comparar tasas: que un país rico pague menos interés que uno pobre no demuestra reputación; puede reflejar simplemente capacidad.

**Señoreaje e impuesto inflacionario.** Son las dos caras de crear dinero. El señoreaje es lo que gana el emisor al crearlo y se mide con la variación de la base monetaria deflactada por precios. El impuesto inflacionario es lo que pierde quien lo guarda, porque cada billete compra menos, y se mide como la tasa de inflación por los saldos reales mantenidos. No siempre van juntas: una emisión que acompaña un aumento de la demanda de dinero, en una economía que se monetiza, puede rendir señoreaje sin inflación.

**Población en riesgo.** Es el conjunto de unidades que podrían haber incumplido en un periodo; en este caso, los Estados con deuda pendiente del tipo considerado en ese año. Parece un detalle y cambia las tasas. Calcular la frecuencia de defaults dividiendo por todos los países existentes incluye a quienes no tenían deuda externa y subestima el riesgo de los que sí.

## 📖 Desarrollo

### Origen intelectual: la paradoja del deudor inejecutable

La formulación moderna de la paradoja es de Jonathan Eaton y Mark Gersovitz. Si el soberano puede repudiar sin ser ejecutado, ¿por qué pagaría? Y si no pagaría, ¿por qué alguien le prestaría? Su respuesta es que incumplir tiene un costo futuro: la pérdida de acceso al crédito, que es valioso para suavizar el consumo frente a ingresos fluctuantes. Mientras el valor de conservar ese acceso supere lo que se ahorra incumpliendo, el soberano paga, y de ahí se deriva un límite al endeudamiento (Eaton y Gersovitz, 1981).

El argumento es elegante y genera una objeción inmediata. Si después de incumplir el soberano puede usar lo ahorrado para autoasegurarse, o encontrar a otros prestamistas, la amenaza de exclusión se debilita. Por eso la literatura ha desarrollado mecanismos alternativos o complementarios: **sanciones directas** (intervención militar, represalias comerciales, embargo de activos en el extranjero, ocupación de aduanas), **costos internos** (bancos nacionales que poseen la deuda, grupos acreedores con poder político) y **revelación de información** (incumplir dice algo sobre qué clase de gobierno es este).

Cada mecanismo predice cosas distintas, lo que vuelve la historia un campo de prueba excelente. La reputación predice que el trato futuro dependa de la conducta pasada y de las circunstancias en que ocurrió. Las sanciones predicen que el deudor pague más a quienes pueden castigarlo, y que esos mismos le presten más. Los costos internos predicen que la decisión siga a la distribución doméstica de la deuda y del poder.

### Mecanismos en contraste: Castilla, Londres y Nueva York

Dos grandes reconstrucciones históricas muestran cómo se contrastan estas ideas. Mauricio Drelichman y Hans-Joachim Voth estudiaron los préstamos a Felipe II, célebre por sus repetidas suspensiones de pagos. Con contratos de archivo, es decir, con los documentos originales de cada préstamo, argumentan que la relación entre la Corona y sus banqueros era rentable en conjunto para estos, que las suspensiones eran en parte contingencias anticipadas por ambas partes y que la coalición de banqueros podía sostener el arreglo cortando el crédito durante la suspensión (Drelichman y Voth, 2014). Leída así, la suspensión funciona como una cláusula de seguro, cara pero compatible con un crédito sostenido.

Michael Tomz examinó siglos posteriores, con atención al mercado de Londres y a episodios del siglo XX, y defendió una teoría reputacional afinada: los inversionistas distinguen entre deudores que pagan incluso en malos tiempos (los fiables), deudores que incumplen solo en malos tiempos y deudores que incumplen pudiendo pagar, y ajustan su trato en consecuencia. Sostiene además que la «diplomacia de cañoneras» explica menos de lo que se suele creer (Tomz, 2007). La predicción distintiva es la contingencia: un incumplimiento en una catástrofe compartida debería castigarse menos que uno idéntico en tiempos normales.

Para Chile, esa lente es sugerente. La suspensión de 1931 ocurre en una crisis global que arrastra a muchos deudores; la de los años veinte del siglo XIX, en el colapso de un mercado entero. Ninguna de las dos se parece al repudio oportunista de un deudor próspero.

### El dinero: la otra deuda

El papel moneda es un pasivo del emisor que no paga interés y cuyo valor real puede reducirse sin declarar nada. Cuando un Estado tiene deuda nominal en su propia moneda (un compromiso por un número fijo de pesos), la inflación no anticipada transfiere recursos desde acreedores hacia el fisco con un efecto económico análogo al de un recorte. Carmen Reinhart y Kenneth Rogoff insisten en tratar conjuntamente incumplimiento externo, incumplimiento interno e inflación, y argumentan que la deuda pública interna ha sido un componente muy subestimado de la historia de las crisis soberanas (Reinhart y Rogoff, 2009).

Los regímenes monetarios pueden leerse entonces como maneras de comprometerse: cada uno es un modo de decirle al acreedor «no podré hacerte trampa». Adherir al patrón oro a una paridad fija ata las manos del emisor y, según la hipótesis de Michael Bordo y Hugh Rockoff, funcionaba como un sello de buena conducta que abarataba el crédito externo de los países periféricos antes de 1914 (Bordo y Rockoff, 1996). El reverso lo documenta Barry Eichengreen para entreguerras: el mismo compromiso transmitía la deflación e impedía respuestas monetarias, y los países que abandonaron antes el oro tendieron a recuperarse antes (Eichengreen, 1992).

```mermaid
flowchart TD
    A["Necesidad de gasto o shock de ingresos"] --> B{"Cómo financiar"}
    B --> C["Impuestos"]
    B --> D["Deuda externa en moneda ajena"]
    B --> E["Deuda interna nominal"]
    B --> F["Emisión de dinero"]
    D --> G{"Se puede servir"}
    G -->|"No"| H["Suspensión o reestructuración"]
    H --> I["Costo reputacional o sanciones"]
    E --> J{"Se puede servir"}
    J -->|"No"| K["Licuación por inflación o canje forzoso"]
    F --> L["Inflación y depreciación"]
    L --> K
    L --> M["Sube el costo en moneda local de la deuda externa"]
    M --> G
    K --> N["Pérdida para ahorristas y asalariados residentes"]
```
El diagrama sugiere una pregunta de economía política: cada salida tiene perdedores distintos. La suspensión externa carga sobre bonistas en otro país; la licuación interna, sobre residentes. Qué puerta se elige depende, entre otras cosas, de quién está dentro de la coalición gobernante.

### Medición: contar defaults y medir pérdidas

Las listas de incumplimientos parecen datos simples y contienen al menos cuatro decisiones. La **definición**: si cuenta una reestructuración preventiva, una mora breve o la inflación alta. La **unidad**: si un Estado que renegocia tres veces en una década tiene uno o tres defaults. La **continuidad del sujeto**: si la deuda de una federación disuelta o de un régimen derrocado se atribuye a su sucesor. Y la **población en riesgo**, ya definida. Con decisiones distintas, el mismo país puede aparecer como incumplidor serial o como deudor con dos episodios largos.

La medición de pérdidas tiene sus propios problemas. El recorte depende de la tasa de descuento, que es un supuesto. El rendimiento *realizado* por los inversionistas a lo largo de todo el ciclo, incluidos los años de cupones altos antes y después, puede ser positivo en episodios que incluyen impagos. Y la distribución entre tenedores es desigual: quien vendió en pánico realizó la pérdida y quien compró barato pudo obtener ganancias grandes con el arreglo.

Para series de precios, la prensa financiera de Londres ofrece cotizaciones regulares de bonos latinoamericanos durante el siglo XIX. Con ellas se calculan rendimientos y probabilidades implícitas, con la advertencia de que un precio es información sobre creencias y preferencias de riesgo conjuntamente, y de que la liquidez de algunos títulos era baja.

### Variantes: oleadas y contagio

Los incumplimientos latinoamericanos se agrupan en el tiempo: los años veinte del siglo XIX, los setenta, los noventa en algunos casos, los treinta del XX, los ochenta del XX. Ese agrupamiento admite tres lecturas. Puede deberse a **shocks comunes**, como una caída de precios de materias primas o un alza de tasas en el centro. A **ciclos de oferta de crédito**, con fases de préstamo poco discriminante seguidas de paradas súbitas. O a **contagio**, cuando el impago de uno cambia la información o la liquidez disponible para otros. Marichal (1989) documenta la sincronía; decidir entre mecanismos requiere comparar países con distinta exposición a cada canal.

Para la estadística, la consecuencia es severa. Si doce países dejan de pagar entre 1931 y 1933, esos doce defaults no son doce observaciones independientes sobre los determinantes del incumplimiento. Tratarlos así produce intervalos demasiado estrechos y atribuye a características nacionales lo que fue un evento compartido (véase [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md)).

### Frontera: deuda, soberanía y cliodinámica

Tres líneas conectan esta clase con el resto del programa. La primera es la **duración de regímenes**: si el incumplimiento o la inflación elevan el riesgo de caída de gobiernos es una pregunta natural para modelos de supervivencia, con el problema de que la anticipación de una caída también provoca impagos. La segunda es la **capacidad estatal**: el acceso fácil al crédito externo puede sustituir a la construcción de capacidad tributaria, hipótesis que se retoma en [C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md). La tercera es la **pérdida de soberanía**: en varios casos latinoamericanos y de otras regiones, los arreglos de deuda incluyeron control extranjero de aduanas o de ingresos, con lo que el crédito se vuelve un canal de construcción o de erosión del propio Estado.

Queda abierta, por último, la pregunta normativa que la historia no resuelve pero sí informa: qué deudas obligan a qué poblaciones, en particular cuando fueron contraídas por gobiernos sin representación. Conviene separar esa discusión de la positiva sobre por qué se paga, y decir en cada párrafo en cuál se está.

## 🧮 Ejemplo trabajado

![Flujos de caja de un bono ficticio antes y después del arreglo: cupones de 6 por cinco años valen 100; dos años sin pago, cupones de 3 y el principal en el año 10 valen 72,42.](../../assets/diagramas/clases/C081-ejemplo.svg)

Una república **ficticia** debe un bono con nominal de 100 libras, cupón anual de 6 libras y cinco años restantes. Suspende pagos y, tras negociar, ofrece: ningún pago en los años 1 y 2, cupón de 3 libras en los años 3 a 10 y devolución del nominal completo en el año 10. Queremos saber cuánto perdió el tenedor.

**Paso 1. Flujos prometidos.** Con tasa de descuento de 6 %, igual al cupón, el valor presente del bono original es exactamente su nominal: 100 libras.

**Paso 2. Flujos del arreglo, a la misma tasa.** Los ocho cupones de 3 entre los años 3 y 10 valen

$$
\frac{3}{1{,}06^2}\cdot\frac{1-1{,}06^{-8}}{0{,}06}\approx 2{,}670\times 6{,}210\approx 16{,}58,
$$

y el principal en el año 10 vale $100/1{,}06^{10}\approx 55{,}84$. El total es 72,42 libras.

**Paso 3. El recorte.**

$$
\text{recorte} = 1-\frac{72{,}42}{100}\approx 27{,}6\,\%.
$$

El gobierno puede decir con verdad que reconoció «el cien por ciento del capital». El tenedor puede decir con verdad que perdió más de la cuarta parte.

**Paso 4. Sensibilidad al descuento.** Si se descuentan ambos flujos a 10 %, el bono original vale $6\times 3{,}791+100\times 0{,}621\approx 84{,}84$. El arreglo vale $\frac{3}{1{,}21}\times 5{,}335+38{,}55\approx 13{,}23+38{,}55 = 51{,}78$. El recorte sube a $1-51{,}78/84{,}84\approx 39{,}0\,\%$. Cuanto más impaciente el acreedor, más le cuesta la prórroga.

**Paso 5. Lo que descontaba el mercado.** Supongamos que, un año antes de la suspensión, un bono a un año de esa república que prometía 106 cotizaba a 92, con tasa de referencia de 4 %. Si en caso de impago se esperaba recuperar 60 en valor del año 1 y los inversionistas fueran neutrales al riesgo,

$$
92 = \frac{(1-p)\,106 + p\,60}{1{,}04}\;\Rightarrow\; 95{,}68 = 106 - 46p\;\Rightarrow\; p\approx 22{,}4\,\%.
$$

Si la recuperación esperada fuera 30, la misma cotización implicaría $p=10{,}32/76\approx 13{,}6\,\%$. Un precio no entrega una probabilidad hasta que se supone una recuperación.

**Paso 6. Redactar.** «El arreglo implicó un recorte en valor presente de entre 28 % y 39 % para tasas de descuento de 6 % a 10 %, pese al reconocimiento íntegro del nominal. Un año antes, el precio de mercado era compatible con probabilidades de impago entre 14 % y 22 % según la recuperación supuesta. Para evaluar si la suspensión fue “excusable” en el sentido reputacional se requieren, además, la trayectoria de ingresos fiscales y la conducta de deudores comparables en el mismo año».

## 💻 Práctica en código

El programa simula una versión didáctica de la teoría reputacional con deudores **sintéticos**. Hay dos tipos de gobierno: uno que solo incumple en años malos y otro que incumple también en años buenos con cierta probabilidad. Los acreedores no observan el tipo, sí observan si el año fue bueno o malo y actualizan sus creencias con la regla de Bayes, que es la forma matemática de cambiar de opinión según la evidencia nueva. El programa muestra cómo cambia la probabilidad de estar ante un gobierno fiable después de distintas historias. No es el modelo de Tomz; es un modelo mínimo para ver su predicción central.

```python
def actualizar(creencia, ano, pago, p):
    """creencia = probabilidad de que el gobierno sea fiable; p = P(impago | tipo, ano)."""
    f = p["fiable"][ano] if not pago else 1 - p["fiable"][ano]
    o = p["oportunista"][ano] if not pago else 1 - p["oportunista"][ano]
    return creencia * f / (creencia * f + (1 - creencia) * o)

p = {
    "fiable":      {"bueno": 0.02, "malo": 0.45},
    "oportunista": {"bueno": 0.35, "malo": 0.75},
}

historias = {
    "paga 10 anos buenos":            [("bueno", True)] * 10,
    "paga 10 buenos y 2 malos":       [("bueno", True)] * 10 + [("malo", True)] * 2,
    "paga 10 buenos, impago en malo": [("bueno", True)] * 10 + [("malo", False)],
    "paga 10 buenos, impago en bueno":[("bueno", True)] * 10 + [("bueno", False)],
    "impago en bueno, luego paga 10": [("bueno", False)] + [("bueno", True)] * 10,
}

print(f"{'historia':34s} creencia final")
for nombre, eventos in historias.items():
    c = 0.50
    for ano, pago in eventos:
        c = actualizar(c, ano, pago, p)
    print(f"{nombre:34s} {c:6.3f}")

c = 0.50
for _ in range(10):
    c = actualizar(c, "bueno", True, p)
anos, rep = 0, actualizar(c, "bueno", False, p)
while rep < c:
    rep = actualizar(rep, "bueno", True, p)
    anos += 1
print(f"\nanos buenos de pago para recuperar la reputacion tras un impago en ano bueno: {anos}")
```

Lee primero las dos primeras filas. Diez años de pago puntual en años buenos llevan la creencia muy cerca de uno, porque el oportunista habría incumplido con bastante probabilidad. Pagar además en años malos la refuerza. Compara ahora la tercera y la cuarta: un impago en un año malo daña la reputación, pero uno idéntico en un año bueno la daña bastante más. Esa diferencia es la contingencia que predice la teoría reputacional y que una teoría de exclusión automática no predice.

La quinta fila y la última línea muestran otra propiedad: en un modelo bayesiano con tipos fijos el orden de los eventos no importa para la creencia final, y la reputación perdida puede reconstruirse con un número finito de años de buena conducta. Si crees que en la historia real el orden sí importa, por ejemplo porque los acreedores olvidan o porque los gobiernos cambian, introduce una probabilidad de cambio de tipo entre periodos y compara. Tendrás entonces una hipótesis distinguible con datos de diferenciales.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas firmes. El incumplimiento soberano ha sido recurrente durante siglos, se agrupa en oleadas internacionales y ha coexistido con la continuidad del crédito a muchos deudores que incumplieron (Marichal, 1989; Reinhart y Rogoff, 2009). Y la inflación no anticipada reduce el valor real de la deuda nominal en moneda propia: que se la llame o no default es una decisión de definición, pero la transferencia existe.

Con menos seguridad se afirma que la reputación importa y que es contingente, es decir, que los acreedores parecen distinguir circunstancias. La evidencia de Tomz (2007) y la interpretación de Drelichman y Voth (2014) apuntan en esa dirección con materiales muy distintos, pero la reputación se infiere y compite con capacidad observable, sanciones e intereses internos.

Siguen en disputa la magnitud del efecto del patrón oro sobre el costo del crédito periférico, sensible a muestras y controles, y la importancia de las sanciones coercitivas. También se discute cuánto de la trayectoria chilena de buen pagador debe atribuirse a instituciones y cuánto a la disponibilidad de una renta aduanera y salitrera que hacía barato pagar.

Y hay conclusiones que la evidencia no autoriza: que exista un país «genéticamente» incumplidor, que el número de defaults pasados determine por sí solo el riesgo futuro, o que incumplir sea gratuito. Tampoco permite inferencias sobre deudas soberanas actuales ni sobre decisiones de inversión: los marcos jurídicos, los acreedores y los instrumentos han cambiado, y esta clase es historia económica.

## 🌎 Desde Chile y América Latina

El contraste entre deuda externa bien servida y moneda mal cuidada es la gran pregunta chilena de este periodo. Una lectura institucional subraya la continuidad de un Estado relativamente ordenado y de una élite que valoraba el acceso a Londres. Una lectura de economía política subraya que los perdedores de la depreciación, asalariados urbanos entre ellos, tenían poco poder, mientras que los beneficiados, deudores propietarios y sectores exportadores, tenían mucho. Ambas pueden ser ciertas, y predicen cosas distintas sobre qué ocurre cuando se amplía la participación política.

La región ofrece variación. Perú pasó de la opulencia del guano al incumplimiento en los años setenta del siglo XIX, y su arreglo posterior con los bonistas, el contrato Grace, incluyó la cesión de los ferrocarriles estatales por un plazo largo. México acumuló suspensiones durante el siglo XIX, y una disputa de deuda formó parte del contexto de la intervención europea y francesa de los años sesenta. Venezuela sufrió en 1902-1903 un bloqueo naval por potencias acreedoras. En la República Dominicana, la administración de aduanas pasó a control estadounidense. Argentina vivió en 1890 la crisis Baring y, en cambio, evitó una suspensión general comparable en los años treinta del XX. Esta diversidad de desenlaces es el material para contrastar reputación, sanciones y economía política.

Una advertencia de fuentes. La historia de estos episodios se escribió en gran medida con archivos de acreedores, prensa financiera europea y corporaciones de tenedores de bonos. Esas fuentes registran con detalle la perspectiva de quien cobra. Las memorias de Hacienda, los debates parlamentarios y la prensa local registran otra. Un expediente sobre un default latinoamericano que use solo una de las dos familias debería decirlo en la primera página.

## 🛠️ Taller y ejercicios

**Taller: el expediente.** Elige un incumplimiento soberano latinoamericano entre 1820 y 1940 y prepara un expediente de tres páginas con: cronología con fechas de inicio y resolución; forma del incumplimiento; términos originales y del arreglo, con cálculo del recorte si las fuentes lo permiten o declaración de qué falta; conducta de al menos dos deudores comparables en el mismo quinquenio; tres explicaciones rivales con una predicción distintiva cada una; y un veredicto sobre cuál queda mejor parada y con qué grado de confianza. La última página debe incluir una fuente producida del lado deudor y otra del lado acreedor. Si lo haces con otra persona, que cada una defienda una explicación rival y comparen al final cuál resistió mejor las preguntas de la otra.

**Ejercicio 1 (básico).** Clasifica: (a) un gobierno atrasa dos años los cupones de sus bonos en libras y luego paga todo con intereses moratorios; (b) un gobierno con deuda en pesos a tasa fija tolera cinco años de inflación de 40 % anual; (c) un gobierno rescata anticipadamente a la par un bono cuyo contrato lo permite.

<details>
<summary>Solución</summary>

(a) Incumplimiento por mora; el recorte depende de si el interés moratorio compensa la tasa de descuento del acreedor y puede ser pequeño. (b) No hay incumplimiento jurídico; hay licuación: con 40 % anual, el nivel de precios se multiplica por 5,38 en cinco años y un principal nominal conserva cerca de 19 % de su valor real inicial. Algunas bases lo registran como crisis inflacionaria. (c) No es incumplimiento: el Estado ejerce una opción pactada.

</details>

**Ejercicio 2 (básico-intermedio).** Un bono de nominal 100 sin cupón vence hoy. El Estado ofrece a cambio 100 pagaderos en ocho años, sin interés. Calcula el recorte con descuento de 5 % y de 12 %.

<details>
<summary>Solución</summary>

El valor prometido es 100. A 5 %, lo ofrecido vale $100/1{,}05^8\approx 67{,}7$: recorte de 32,3 %. A 12 %, vale $100/1{,}12^8\approx 40{,}4$: recorte de 59,6 %. El mismo arreglo puede describirse como una pérdida de un tercio o de casi dos tercios. Ninguna cifra de recorte debería citarse sin su tasa.

</details>

**Ejercicio 3 (intermedio).** Un bono a un año que promete 105 cotiza a 80. La tasa de referencia es 3 % y la recuperación esperada en caso de impago, 40. Calcula la probabilidad implícita neutral al riesgo y explica en qué dirección se sesga como estimación de la probabilidad real si los inversionistas exigen prima por riesgo.

<details>
<summary>Solución</summary>

$80\times 1{,}03 = 82{,}4 = 105 - 65p$, de donde $p = 22{,}6/65\approx 34{,}8\,\%$. Si los inversionistas son aversos al riesgo, parte del descuento del precio es prima y no probabilidad esperada, de modo que la probabilidad neutral al riesgo tiende a sobrestimar la que ellos consideran real.

</details>

**Ejercicio 4 (intermedio-avanzado).** En una base ficticia de 30 países durante 50 años hay 45 episodios de default. Un autor reporta una frecuencia de 3 % por país-año. Se sabe que, en promedio, solo 18 países tenían deuda externa pendiente y no estaban ya en incumplimiento en cada año. Recalcula la tasa y comenta.

<details>
<summary>Solución</summary>

El autor dividió 45 por $30\times 50 = 1.500$ país-años. La población en riesgo es de $18\times 50 = 900$ país-años, de modo que la tasa de inicio de defaults es $45/900 = 5\,\%$. Incluir países sin deuda y años en que ya se estaba en mora diluye la tasa en 40 %. Faltaría además examinar el agrupamiento temporal: si 25 de los 45 episodios empiezan en tres años, la incertidumbre sobre la tasa es mucho mayor de lo que sugiere un intervalo binomial.

</details>

**Ejercicio 5 (avanzado).** Diseña una prueba histórica que discrimine entre la hipótesis reputacional y la de sanciones comerciales para la oleada de defaults latinoamericanos de los años treinta del siglo XX.

<details>
<summary>Solución</summary>

La reputación contingente predice que, a igualdad de severidad del shock, los deudores que incumplieron sean tratados después según si su impago era excusable, y que quienes pagaron en plena crisis obtengan una mejora diferencial de condiciones. Las sanciones comerciales predicen que la propensión a incumplir disminuya con la dependencia respecto del mercado del país acreedor, donde podrían tomarse represalias o bloquearse saldos. Se construye entonces, por país, la severidad del shock exportador y la participación del principal mercado acreedor en sus exportaciones, ambas medidas antes de 1929. Si la decisión sigue a la primera y no a la segunda, pierde peso la tesis de sanciones; el caso argentino, con fuerte dependencia del mercado británico, es crucial y a la vez peligroso, porque un solo caso influyente puede producir el resultado.

</details>

## ⚠️ Errores frecuentes

**Usar «default» como categoría única.** Una mora de meses, un canje con recorte de la mitad y un repudio total tienen causas y consecuencias distintas. Agregarlos sin distinguir arruina la variable.

**Citar un recorte sin tasa de descuento.** El porcentaje es función de la tasa. Sin ella, la cifra no es reproducible.

**Leer el diferencial como probabilidad.** Faltan recuperación, prima por riesgo y liquidez. Con supuestos distintos, el mismo precio admite probabilidades muy diferentes.

**Ignorar la deuda interna y la inflación.** Un Estado puede exhibir un historial externo impecable mientras traslada el ajuste a residentes. La foto de Londres no es la foto completa.

**Tratar oleadas como observaciones independientes.** Los incumplimientos comparten shocks y acreedores. Contarlos uno a uno como experimentos separados fabrica precisión.

**Moralizar el vocabulario.** Llamar «irresponsable» a todo deudor que incumple o «usurero» a todo acreedor que cobra decide la explicación antes de examinarla.

## ✅ Autoevaluación y rúbrica

Recupera la hoja con tus tres explicaciones de la apertura. Antes de revisarla, escribe cómo responderías ahora a estas preguntas, y luego contrasta qué explicación tuya era de reputación, cuál de sanciones y cuál de economía política interna:

1. Formula la paradoja del deudor soberano en tres frases y la respuesta de Eaton y Gersovitz en dos.
2. ¿Qué predicción distingue a la teoría reputacional contingente de una teoría de exclusión automática?
3. ¿Por qué puede considerarse la inflación no anticipada una forma de incumplimiento?
4. ¿Qué supuestos hacen falta para extraer una probabilidad de impago del precio de un bono?
5. ¿En qué sentido el patrón oro fue a la vez una tecnología de compromiso y un canal de transmisión de la crisis?
6. ¿Qué habría que observar para atribuir la reputación chilena del siglo XIX a la renta aduanera y salitrera antes que a sus instituciones?

El expediente del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Caracterización del episodio | 20 % | Dice solo «default» | Forma, fechas y términos | Distingue efectos sobre acreedores externos y residentes |
| Cálculo y supuestos | 20 % | Cifra sin método | Recorte con tasa declarada | Muestra sensibilidad a la tasa |
| Comparación | 20 % | Caso aislado | Dos comparables | Trata la dependencia entre casos |
| Explicaciones rivales | 25 % | Una sola | Tres rivales | Predicción distintiva contrastada con evidencia |
| Balance de fuentes | 15 % | Una sola perspectiva | Lado deudor y acreedor | Discute cómo cambia el relato entre ambas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - «Default» agrupa cosas diferentes: mora, reestructuración, pago en moneda devaluada, inflación o repudio.
> - La pérdida del acreedor depende también de cuándo le pagan.
> - Toda cifra de recorte necesita declarar la tasa de descuento (cuánto vale hoy la plata futura).
> - Un Estado puede cumplir afuera y trasladar el costo adentro con inflación.
> - Los incumplimientos vienen en oleadas y no son casos independientes.
>
> **Si te quedas con una sola idea:** antes de explicar por qué un Estado no pagó, aclara qué fue exactamente lo que hizo.
>
> 💡 **Tip:** Si te enredas con el valor presente, piensa solo esto: cobrar lo mismo veinte años más tarde es cobrar menos.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Eaton, J., Gersovitz, M. (1981). *Debt with potential repudiation: Theoretical and empirical analysis*. The Review of Economic Studies. — Formulación clásica de la paradoja y de la respuesta por exclusión. Leer primero el planteamiento intuitivo.
- Tomz, M. (2007). *Reputation and International Cooperation: Sovereign Debt across Three Centuries*. Princeton University Press. — Teoría reputacional contingente con evidencia histórica. Leer el capítulo teórico y luego un caso de crisis.
- Drelichman, M., Voth, H.-J. (2014). *Lending to the Borrower from Hell: Debt, Taxes, and Default in the Age of Philip II*. Princeton University Press. — Reconstrucción archivística del crédito a un deudor serial. Atender al argumento sobre suspensiones como contingencias.
- Reinhart, C. M., Rogoff, K. S. (2009). *This Time Is Different: Eight Centuries of Financial Folly*. Princeton University Press. — Panorama de larga duración con deuda interna, externa e inflación. Leer las definiciones antes que los conteos.
- Marichal, C. (1989). *A Century of Debt Crises in Latin America: From Independence to the Great Depression, 1820–1930*. Princeton University Press. — Historia regional de oleadas de préstamo e impago. Lectura central para el taller.
- Dawson, F. G. (1990). *The First Latin American Debt Crisis: The City of London and the 1822–25 Loan Bubble*. Yale University Press. — Estudio del primer auge y colapso, con el empréstito chileno. Leer pensando en intermediarios y comisiones.
- Fetter, F. W. (1931). *Monetary Inflation in Chile*. Princeton University Press. — El régimen de papel moneda chileno y sus coaliciones. Leer preguntando quién prefería la depreciación.
- Bordo, M. D., Rockoff, H. (1996). *The gold standard as a “Good Housekeeping Seal of Approval”*. The Journal of Economic History. — Hipótesis del oro como señal de compromiso. Atender a la muestra y a los controles.
- Eichengreen, B. (1992). *Golden Fetters: The Gold Standard and the Great Depression, 1919–1939*. Oxford University Press. — El reverso del compromiso metálico en entreguerras. Leer los capítulos sobre 1931.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C036 · Crisis y ciclos económicos](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C037 · Estado, instituciones y capacidad →](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
