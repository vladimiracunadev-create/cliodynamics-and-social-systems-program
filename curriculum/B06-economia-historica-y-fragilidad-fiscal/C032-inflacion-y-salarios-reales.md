<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C031 · PIB, productividad y nivel de vida](../B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C033 · Pobreza, desigualdad y movilidad →](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C032 · Inflación y salarios reales

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la técnica de deflactar es estándar y hay series salariales extensas, pero el signo y la magnitud de cambios de largo plazo pueden depender de la canasta, de la ocupación elegida y de supuestos sobre días trabajados.

![Balanza con el jornal en un platillo y la canasta de consumo en el otro, con las preguntas que hay que responder en cada lado para calcular un salario real.](../../assets/diagramas/clases/C032.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se averigua si la gente puede comprar más o menos que antes con su sueldo. «Los salarios reales cayeron» parece un hecho, pero es una división entre dos series, y el resultado depende de qué salario tomas y de qué precios le pones abajo.
>
> **Piénsalo así.** Te suben el sueldo, contento. Llegas a la feria y con un billete te llevas menos que el año pasado. Ahora, cuánto peor estás depende de lo que comes: si subió la carne y tú vives a porotos, tu inflación no es la del vecino.
>
> **Al terminar vas a poder** calcular un salario real sencillo y revisar si una afirmación sobre poder de compra resiste otra canasta u otro índice.
<!-- /intro -->

## 🏛️ Caso de apertura

En octubre de 1905, una manifestación en Santiago contra el impuesto a la importación de ganado argentino, al que se culpaba del precio de la carne, derivó en días de disturbios, saqueos y una represión con un número elevado de muertos. El episodio se conoce como la huelga de la carne. El contexto incluía un alza de precios de los alimentos, una moneda de papel que se depreciaba y organizaciones obreras con capacidad de convocatoria en expansión. Peter DeShazo reconstruyó ese mundo de trabajadores urbanos, sus organizaciones y las condiciones materiales en que se movían (DeShazo, 1983).

La lectura inmediata es casi automática: la inflación destruyó el salario real y la gente salió a la calle. Puede ser correcta. Antes de aceptarla, conviene preguntarse qué tendría que ser verdad para que fuera cierta. Primero, que los salarios nominales de quienes protestaron hubiesen crecido menos que los precios de lo que compraban. Segundo, que el deterioro antecediera a la protesta con un rezago plausible. Tercero, que episodios comparables de deterioro sin protesta, o de protesta sin deterioro, no fueran igual de frecuentes. Esta clase se ocupa de la primera condición; la segunda y la tercera pertenecen a [C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md) y a [C041](../B07-instituciones-cohesion-y-poder/C041-conflicto-cooperacion-y-prevencion.md).

Y la primera condición resulta menos sencilla de lo que parece. Mario Matus, al construir series de precios y salarios para el ciclo salitrero, sostiene que la trayectoria del jornal real chileno no fue un descenso continuo: distingue una fase de mejora, un deterioro prolongado que comienza en torno a mediados de la primera década del siglo XX y una recuperación posterior (Matus González, 2012). Si esa periodización es correcta, la huelga de la carne ocurre cerca de un punto de inflexión, después de años que no fueron todos malos.

Considera ahora a tres trabajadores ficticios de 1905: un estibador de Valparaíso pagado por jornada, con trabajo cuatro días por semana; un empleado público de Santiago con sueldo mensual fijado por ley; y un particular de una oficina salitrera pagado a destajo, con parte en fichas. Escribe, para cada uno, qué le ocurre si el precio de la carne sube 30 %, qué le ocurre si el peso se deprecia 15 % y qué le ocurre si sube el precio internacional del salitre. Comprobarás que no hay *un* salario real chileno en 1905. Hay una distribución de experiencias, y la serie que construyas seleccionará una parte de ella.

## 🎯 Propósito

Mucha teoría sobre malestar social descansa en una frase de apariencia inocente: «los salarios reales cayeron». Está en el corazón de la teoría estructural-demográfica que verás en [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) y [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md), en muchas explicaciones de motines de subsistencia y en casi toda historia de la «cuestión social». Parece describir un hecho, como la temperatura de ayer. Pero es un cociente entre dos series construidas, y cada una esconde decisiones: qué salario, de quién, por cuánto tiempo de trabajo, dividido por el precio de qué cosas, compradas por qué hogar.

Lo que vas a aprender es a abrir esa frase y revisar cada pieza. Armarás un índice de precios con una canasta pequeña, deflactarás un salario (dividirlo por los precios para saber qué compra), verás por qué dos canastas igual de defendibles dan resultados distintos y distinguirás el jornal, que es el pago de un día, del ingreso de un año, que depende de cuántos días hubo trabajo. Al final sabrás diseñar la prueba que pediría un árbitro exigente: ¿la afirmación sobre el poder adquisitivo resiste las elecciones razonables, o es producto de una sola de ellas?

El ciclo salitrero chileno es un terreno exigente para practicarlo. Entre 1878 y 1925 Chile vivió la mayor parte del tiempo con papel moneda inconvertible, es decir, billetes que el banco no estaba obligado a cambiar por oro o plata, con episodios de emisión, depreciación y alza de precios que fueron políticamente explosivos. Los alimentos pesaban muchísimo en el gasto obrero, una parte de la paga en las oficinas del desierto se entregaba en fichas canjeables en la pulpería de la empresa, y el empleo minero subía y bajaba con el mercado mundial. Un descuido en el deflactor o en la unidad salarial puede cambiar la historia que se cuenta.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Construir** índices de precios de Laspeyres y de Paasche con una canasta pequeña y explicar por qué difieren.
2. **Deflactar** una serie de salarios nominales y calcular variaciones reales sin restar porcentajes.
3. **Distinguir** salario por unidad de tiempo, ingreso laboral anual e ingreso del hogar, y decidir cuál corresponde a una hipótesis.
4. **Calcular** una razón de bienestar al estilo de la literatura comparada y enunciar sus supuestos.
5. **Empalmar** dos índices con un año común y detectar cuándo el empalme fabrica un quiebre.
6. **Evaluar** la robustez de una afirmación salarial frente a un abanico de canastas y supuestos de días trabajados.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), normalización e índices ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)) y PIB, productividad y nivel de vida ([C031](../B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md)).

## 🧩 Conceptos clave

**Índice de precios de Laspeyres.** Responde a esta pregunta: ¿cuánto más cuesta hoy lo que la familia compraba al principio? Se toma la canasta del periodo inicial (14 kilos de pan, 4 de porotos, 4 de carne, por ejemplo) y se compara su costo en dos momentos. En fórmula, $\sum p_t q_0 / \sum p_0 q_0$, con precios $p$ y cantidades $q$ del periodo base. Su límite se ve cuando la carne se encarece mucho y los hogares la reemplazan por porotos: el índice sigue cobrándoles la carne que ya no compran y exagera el aumento del costo de mantener un nivel de consumo dado.

**Índice de precios de Paasche.** Es el espejo del anterior: mira la canasta del periodo final y pregunta cuánto habría costado al principio. Su fórmula es $\sum p_t q_t / \sum p_0 q_t$. Como la canasta final ya incorpora las sustituciones, tiende a registrar menos inflación que Laspeyres, y tiene su propia trampa: si la canasta final es pobre porque la crisis obligó a los hogares a abandonar bienes, el índice puede mostrar una inflación moderada justo cuando el nivel de vida se desplomó.

**Salario real.** Es cuánto compra una remuneración, no cuántos pesos trae. Se calcula dividiendo la remuneración nominal de una ocupación y de una unidad de tiempo declaradas (un jornal, que es lo que se paga por un día de trabajo, o un sueldo mensual) por un índice de precios que corresponda a quien la recibe. La última condición es la que más se olvida. El sueldo de un ministro dividido por el precio del pan es un cociente que se puede calcular, pero el pan es una fracción ínfima de lo que gasta, así que el resultado no mide su poder adquisitivo.

**Razón de bienestar.** Cuenta cuántas veces el ingreso de un trabajador cubre el costo de una canasta de referencia para su hogar: con un valor de 1 alcanza justo, con 3 sobra el doble. Se obtiene dividiendo el ingreso anual por el costo anual de la canasta, multiplicado por un factor de tamaño del hogar y con un recargo por vivienda, con todos los parámetros publicados para que otro pueda cambiarlos. Se vuelve «bienestar de papel» cuando se la calcula multiplicando un jornal por 250 días para una población que rara vez encontraba más de 150 días de trabajo.

**Empalme.** Es el pegado de dos índices que cubren periodos distintos para tener una sola serie larga. Se reescala uno para que coincida con el otro en un periodo de solapamiento, y lo prudente es comprobar que ambos se muevan de forma parecida en varios periodos comunes, no en uno. Con un único punto el riesgo es serio: unir un índice mayorista que termina en un año de guerra con un índice de consumo que empieza ese mismo año traslada a toda la serie anterior la anomalía de un año excepcional.

**Inflación.** Es el aumento sostenido del nivel general de precios, es decir, que casi todo suba durante varios periodos seguidos. Se reconoce porque lo mide un índice amplio, y se distingue de un cambio de precios relativos, en que algo se encarece respecto de lo demás. Una mala cosecha que duplica el precio del trigo durante una temporada, con el resto de los precios quietos, es un cambio de precio relativo, y puede ser devastadora para quien vive de pan sin que haya inflación en sentido estricto.

## 📖 Desarrollo

### Origen intelectual: de la revolución de los precios a las razones de bienestar

La historia de precios como programa cuantitativo se formó en buena medida alrededor de una pregunta hispanoamericana. Earl J. Hamilton reunió precios españoles de los siglos XVI y XVII y los puso en relación con la llegada de plata americana, dando su forma clásica a la tesis de la revolución de los precios (Hamilton, 1934). El argumento combinaba archivo y teoría cuantitativa del dinero (la idea de que, si circula más metal y los bienes no aumentan igual, los precios suben), y generó décadas de discusión sobre el peso relativo del metal, la población, la velocidad de circulación y la propia calidad de los precios institucionales que Hamilton usó.

Una segunda ola puso los salarios en el centro y los hizo comparables entre ciudades. Robert Allen construyó, para numerosas ciudades europeas desde la Baja Edad Media hasta la Primera Guerra Mundial, series de jornales de trabajadores de la construcción deflactadas por el costo de una canasta de consumo estandarizada, y mostró una divergencia temprana entre el noroeste europeo y el resto del continente (Allen, 2001). El método se extendió a otras regiones. Para la Hispanoamérica colonial, Leticia Arroyo Abad, Elwyn Davies y Jan Luiten van Zanden compilaron salarios y precios y relacionaron su evolución con el cambio demográfico posterior a la conquista (Arroyo Abad, Davies y van Zanden, 2012).

La fuerza del programa está en la disciplina que impone. Obliga a escribir qué come el hogar de referencia, cuánto cuesta y cuántos días trabaja el perceptor, de manera que cualquier desacuerdo puede localizarse en un parámetro. Su debilidad es la otra cara de lo mismo: la estandarización que permite comparar Londres con Potosí supone equivalencias que pueden no existir.

### Mecanismo: cómo llega la inflación al bolsillo

Para una economía como la chilena del periodo salitrero conviene distinguir cuatro canales, porque predicen cosas distintas.

El primero es **monetario y fiscal**. Cuando el gasto público o el rescate de bancos se financia con emisión de papel inconvertible, la cantidad de dinero crece por encima de lo que la gente quiere tener en el bolsillo y los precios suben. Frank Whitson Fetter estudió con detalle esa historia chilena y la trató como un caso de inflación monetaria con fuertes determinantes políticos, incluidos los intereses de deudores que ganaban con la depreciación (Fetter, 1931). En su forma extrema, el mecanismo conduce a la dinámica hiperinflacionaria que modeló Phillip Cagan, donde la huida del dinero acelera los precios por encima de la emisión; el Chile salitrero estuvo muy lejos de ese régimen.

El segundo es **cambiario**. Si el peso se deprecia, es decir, si se necesitan más pesos para comprar una libra o un dólar, suben en moneda local los bienes importados y también los exportables que pueden venderse fuera. El tercero es de **precios relativos por política comercial u oferta**: un arancel al ganado, una sequía, un cierre de rutas. El cuarto es de **costos y conflicto distributivo**: empresas que trasladan aumentos salariales a precios y trabajadores que reclaman aumentos para recuperar lo perdido.

Los canales difieren en quién pierde. La inflación monetaria redistribuye de acreedores a deudores y de quienes tienen ingresos fijados en nominal hacia quienes pueden reajustar. Un arancel a la carne redistribuye de consumidores urbanos a ganaderos nacionales. Una depreciación beneficia a quien cobra en libras y paga salarios en pesos, que es una descripción bastante precisa de ciertos negocios exportadores. El diagrama muestra cómo confluyen los canales en el costo de la canasta y cómo se enfrentan, en el poder adquisitivo del hogar, con lo que entra por jornal, por días trabajados y por otros miembros de la familia. Por eso la pregunta «¿hubo inflación?» es menos informativa que la pregunta «¿qué precios, por qué canal y contra qué ingresos?».

```mermaid
flowchart TD
    A["Emisión de papel"] --> D["Nivel general de precios"]
    B["Depreciación cambiaria"] --> E["Precio de transables"]
    C["Arancel o mala cosecha"] --> F["Precio de alimentos"]
    D --> G["Costo de la canasta obrera"]
    E --> G
    F --> G
    H["Negociación y demanda de trabajo"] --> I["Jornal nominal"]
    J["Días de empleo disponibles"] --> K["Ingreso anual"]
    I --> K
    K --> L["Poder adquisitivo del hogar"]
    G --> L
    M["Pago en fichas y precios de pulpería"] --> L
    N["Trabajo de otros miembros"] --> L
```

### Medición I: la canasta

Toda deflactación contiene una teoría del consumo: al elegir qué precios entran y cuánto pesan, se está diciendo qué compra la gente. Los índices modernos resuelven el problema con encuestas de presupuestos familiares, muestreo de establecimientos y un aparato de reglas sobre calidad, bienes nuevos y sustitución. El historiador dispone, con suerte, de precios mayoristas, licitaciones de hospitales o cuarteles, avisos de prensa y alguna encuesta obrera aislada.

De ahí salen sesgos previsibles. Los **precios institucionales** corresponden a compras a granel, a veces con contratos plurianuales que suavizan la serie. Los **precios mayoristas** excluyen márgenes minoristas, que pueden crecer en una ciudad en expansión. Los **precios de la capital** pueden estar lejos de los de un campamento en el desierto donde casi todo, incluida el agua, llega desde fuera. La **vivienda** falta con frecuencia, y en ciudades que crecen deprisa el alquiler puede ser el precio que más sube. Y las **ponderaciones** importan tanto como los precios: en hogares que gastan la mitad o más de su ingreso en alimentos, un índice general de importaciones es un deflactor casi irrelevante.

La regla práctica es construir al menos tres deflactores (uno solo de alimentos básicos, uno amplio con vivienda o una aproximación a ella y uno con ponderaciones de otra fecha) y reportar el abanico. Si la conclusión cambia de signo dentro del abanico, ese es el resultado.

### Medición II: el numerador

El numerador suele recibir menos atención y puede ser más problemático. Un **jornal** es el precio de un día de trabajo cuando hay trabajo. El **ingreso anual** es jornal por días efectivamente empleados. El **ingreso del hogar** suma a otros perceptores, incluidos mujeres y niños cuyo trabajo asalariado o a domicilio aparece mal en las fuentes.

La distinción está en el centro de una controversia metodológica influyente. Las series clásicas inglesas, basadas en jornales, parecen mostrar salarios reales medievales altos y un estancamiento prolongado, algo difícil de reconciliar con otras evidencias de crecimiento. Jane Humphries y Jacob Weisdorf construyeron series con trabajadores contratados por año, cuya remuneración no depende de suponer días trabajados, y obtuvieron una trayectoria de largo plazo muy distinta (Humphries y Weisdorf, 2019). Una lección posible es que parte de lo que se leía como cambio en el precio del trabajo era cambio en la relación entre contrato diario y ocupación efectiva.

A eso se agregan la **composición** (si en una crisis se despide primero a los peor pagados, el salario medio de quienes conservan el empleo sube), el **pago en especie** (comida, alojamiento) y el **pago en medios cautivos**, que solo sirven en un lugar determinado. Las fichas salitreras ilustran el último: una ficha de valor nominal de un peso vale menos que un peso si solo se canjea en una pulpería con precios superiores a los del mercado o si convertirla en dinero implica un descuento.

### Variantes: la razón de bienestar y sus críticos

La razón de bienestar traduce todo lo anterior a una pregunta: ¿alcanza el ingreso de un trabajador para sostener a su hogar en un umbral definido? Un valor de 1 significa que alcanza justo para la canasta de referencia; un valor de 3, que la cubre tres veces. Es comparable entre lugares sin tipos de cambio, porque numerador y denominador están en la misma moneda.

Sus críticos objetan tres cosas. Que la canasta de subsistencia sea históricamente plausible en cada lugar, porque el alimento calórico más barato varía y con él todo el resultado. Que el supuesto de un número fijo de días y un solo perceptor impone un modelo de hogar. Y que los jornales urbanos de la construcción representen mal a sociedades campesinas. La respuesta de sus defensores es que cada objeción puede convertirse en un análisis de sensibilidad. Es cierto, con un matiz: cuando todos los parámetros razonables se mueven a la vez, el intervalo resultante puede ser lo bastante ancho como para incluir las dos tesis en disputa.

### Frontera: qué pide un modelo cliodinámico de una serie salarial

Cuando el salario real entra como variable en un modelo de inestabilidad, surgen exigencias adicionales. La primera es de **independencia de la construcción**: la canasta, la ocupación y el periodo base deben fijarse antes de mirar la relación con el conflicto, porque con suficientes combinaciones siempre hay una serie que cae antes de la crisis conocida. La segunda es de **comparabilidad de la serie consigo misma**: un cambio de fuente en mitad del periodo puede producir un «empobrecimiento» que es un empalme. La tercera es de **variable relevante**: algunas teorías predicen respuesta al nivel, otras a la tasa de cambio y otras a la distancia respecto de lo esperado. Son tres series distintas derivadas del mismo dato, y probarlas todas sin declararlo multiplica los falsos positivos, esto es, relaciones que parecen reales y son casualidad.

Existe además una frontera menos técnica. El malestar por precios se articula a menudo como reclamo moral sobre quién es responsable y qué sería un precio justo. Una serie de salario real puede establecer que hubo deterioro; no establece que el deterioro fuese percibido como injusto, que es parte del mecanismo que conduce a la acción colectiva. Esa parte se retoma en [C038](../B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md).

## 🧮 Ejemplo trabajado

![Recta numérica con la pérdida de poder de compra de un portuario ficticio: 6,7 % con Paasche, 9,6 % con Fisher, 12,4 % con Laspeyres y 24,7 % al incluir los días sin trabajo.](../../assets/diagramas/clases/C032-ejemplo.svg)

Un trabajador portuario **ficticio** ganaba 2,00 pesos por jornada en el año inicial y gana 2,60 en el año final. Disponemos de precios, también ficticios, de tres bienes.

| Bien | Precio inicial | Precio final | Cantidad semanal inicial | Cantidad semanal final |
|---|---|---|---|---|
| Pan (kg) | 0,20 | 0,28 | 14 | 14 |
| Porotos (kg) | 0,25 | 0,30 | 4 | 8 |
| Carne (kg) | 0,60 | 1,02 | 4 | 2 |

**Paso 1. El jornal nominal.** Sube de 2,00 a 2,60, un 30 %.

**Paso 2. Laspeyres.** La canasta inicial costaba $14(0{,}20)+4(0{,}25)+4(0{,}60)=2{,}80+1{,}00+2{,}40=6{,}20$. Esa misma canasta cuesta al final $14(0{,}28)+4(0{,}30)+4(1{,}02)=3{,}92+1{,}20+4{,}08=9{,}20$. El índice es

$$
L=\frac{9{,}20}{6{,}20}\approx 1{,}484.
$$

El salario real por jornada varió $1{,}30/1{,}484-1\approx -12{,}4\,\%$.

**Paso 3. Paasche.** La canasta final, con más porotos y menos carne, cuesta al final $14(0{,}28)+8(0{,}30)+2(1{,}02)=3{,}92+2{,}40+2{,}04=8{,}36$ y habría costado al inicio $2{,}80+2{,}00+1{,}20=6{,}00$. Por tanto

$$
P=\frac{8{,}36}{6{,}00}\approx 1{,}393,
$$

y el salario real varió $1{,}30/1{,}393-1\approx -6{,}7\,\%$. El mismo trabajador, con los mismos precios, perdió 12 % o 7 % según la canasta.

**Paso 4. Fisher.** La media geométrica de ambos es $\sqrt{1{,}484\times 1{,}393}\approx 1{,}438$, con una pérdida real cercana a 9,6 %. Es un compromiso con buenas propiedades, pero sigue sin decir si el hogar que cambió carne por porotos está igual de bien.

**Paso 5. Incorporar los días.** Supongamos que en el año inicial encontró 240 jornadas y en el final 200, por una contracción del comercio exterior. El ingreso nominal anual pasa de 480 a 520 pesos: sube 8,3 %. Deflactado por Fisher, el ingreso real anual varía

$$
\frac{520/480}{1{,}438}-1\approx -24{,}7\,\%.
$$

El efecto de los días perdidos es bastante mayor que toda la diferencia entre índices.

**Paso 6. Redactar.** «El jornal real del portuario cayó entre 7 % y 12 % según la ponderación de la canasta. Si se incorpora la reducción de 240 a 200 jornadas anuales, su ingreso laboral real cayó alrededor de 25 %. La afirmación de que se empobreció es robusta a la elección de índice; su magnitud depende sobre todo del supuesto de ocupación, para el que se requiere una fuente propia». El ejercicio enseña dónde conviene gastar las horas de archivo: en este caso, en los días trabajados antes que en afinar el precio de los porotos.

## 💻 Práctica en código

El programa generaliza el ejemplo. Toma un mini-dataset **ficticio** de dos años y recorre todas las combinaciones de tres ponderaciones de canasta, tres supuestos de jornadas en el año final y dos tratamientos del pago en fichas (valor nominal o con descuento). Para cada combinación calcula la variación del ingreso real anual y luego atribuye la dispersión a cada decisión.

```python
from itertools import product
from statistics import mean

p0 = {"pan": 0.20, "porotos": 0.25, "carne": 0.60}
p1 = {"pan": 0.28, "porotos": 0.30, "carne": 1.02}
canastas = {
    "inicial":   {"pan": 14, "porotos": 4, "carne": 4},
    "final":     {"pan": 14, "porotos": 8, "carne": 2},
    "alimentos": {"pan": 18, "porotos": 9, "carne": 1},
}
jornadas1 = {"sin caida": 240, "caida leve": 220, "caida fuerte": 200}
fichas = {"nominal": 1.00, "con descuento": 0.93}

def indice(q):
    return sum(p1[b] * q[b] for b in q) / sum(p0[b] * q[b] for b in q)

res = {}
for c, j, f in product(canastas, jornadas1, fichas):
    ingreso0 = 2.00 * 240
    ingreso1 = 2.60 * jornadas1[j] * fichas[f]
    res[(c, j, f)] = 100 * ((ingreso1 / ingreso0) / indice(canastas[c]) - 1)

v = sorted(res.values())
print(f"{len(v)} especificaciones; variacion real de {v[0]:6.1f} % a {v[-1]:6.1f} %")
print(f"especificaciones con caida: {sum(x < 0 for x in v)} de {len(v)}\n")

for pos, nombre, opciones in ((0, "canasta", canastas), (1, "jornadas", jornadas1), (2, "fichas", fichas)):
    medias = {o: mean(x for k, x in res.items() if k[pos] == o) for o in opciones}
    amplitud = max(medias.values()) - min(medias.values())
    detalle = "  ".join(f"{o}: {m:6.1f}" for o, m in medias.items())
    print(f"{nombre:9s} amplitud {amplitud:5.1f} pts   {detalle}")
```

La primera línea de la salida da el rango completo: desde una pérdida moderada hasta una superior a la cuarta parte del ingreso. La segunda responde a la pregunta cualitativa, y en este dataset todas las especificaciones coinciden en el signo. Las tres últimas líneas descomponen la dispersión comparando promedios condicionales: el supuesto de jornadas mueve el resultado más que ninguna otra decisión, seguido por la canasta y por el tratamiento de las fichas.

Esta forma de reportar es un análisis de multiverso en miniatura: en lugar de elegir una sola especificación, se corren todas las razonables y se mira qué queda en pie. Su valor está en que separa dos frases que suelen fundirse: «el signo es robusto» y «la magnitud es conocida». Prueba a subir el jornal final de 2,60 a 3,00 y observa cómo aparecen especificaciones con signos opuestos; en ese mundo, dos historiadores honestos podrían publicar conclusiones contrarias con los mismos documentos.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas de las que estamos bastante seguros. Una es que un episodio de inflación rápida, con salarios nominales rígidos, reduce el poder adquisitivo de quienes viven de ingresos fijados en moneda, al menos durante el tiempo que tardan los reajustes. La otra es que, a muy largo plazo, los salarios reales de las economías industrializadas se multiplicaron desde el siglo XIX, cualquiera sea el deflactor razonable que se use.

Con menos firmeza se sostienen las diferencias grandes de poder adquisitivo entre regiones en épocas preindustriales. La ventaja del noroeste europeo en la época moderna que documenta Allen (2001) resiste varias revisiones en su dirección, pero los niveles y las fechas de divergencia son más sensibles a las decisiones de construcción. Para Chile ocurre algo parecido: la trayectoria salarial del ciclo salitrero no puede resumirse en un deterioro lineal y hubo fases distintas, según la periodización de Matus González (2012), que es la referencia cuantitativa principal, aunque ciudades, ocupaciones y campamentos pudieron seguir sendas diferentes.

Donde la discusión sigue abierta es en la trayectoria de largo plazo de los salarios reales preindustriales cuando se corrige por días trabajados y por tipo de contrato. La brecha entre las series de jornal y las de contrato anual, que abren trabajos como el de Humphries y Weisdorf (2019), toca interpretaciones maltusianas enteras. También se discute cuánto pesó el metal americano en la revolución de los precios europea frente a factores reales.

Y hay un salto que la evidencia no permite dar: que una caída del salario real produzca por sí sola protesta, rebelión o cambio de régimen. Es un enunciado causal distinto, con un historial mixto, porque hay deterioros severos sin respuesta colectiva visible y movilizaciones importantes en fases de mejora. Tampoco se puede decir que el salario real de una ocupación urbana masculina describa el nivel de vida de «la población», ni que la estabilidad de un índice general excluya una crisis de subsistencia localizada.

El estándar mínimo para publicar una afirmación salarial en este campo debería incluir: ocupación y unidad de tiempo, fuente de precios, ponderaciones, supuesto de días, tratamiento de pagos en especie o cautivos y un abanico de resultados bajo variantes fijadas de antemano.

## 🌎 Desde Chile y América Latina

El caso chileno tiene una particularidad que lo vuelve pedagógicamente valioso: la inflación fue durante décadas un tema de disputa pública en tiempo real, y esa disputa produjo fuentes. Debates parlamentarios sobre la conversión, prensa obrera que publicaba precios, informes de comisiones y, desde comienzos del siglo XX, estadísticas laborales crecientes. Ninguna es neutral. Quien defendía la conversión metálica tenía razones para exagerar el daño del papel; quien se beneficiaba de la depreciación, para minimizarlo. La crítica de fuentes de [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md) es parte de la construcción del índice.

La segunda particularidad es espacial. Un deflactor de Santiago aplicado a un trabajador de Tarapacá puede errar de manera sistemática, porque la provincia salitrera importaba sus alimentos por mar o desde el sur y tenía un comercio en parte controlado por las propias compañías. Las comparaciones entre salarios mineros «altos» y salarios agrícolas «bajos» deben hacerse con precios locales o declarar que no se hicieron así. Edward Melillo ha mostrado, además, que la economía del nitrato combinó mercado mundial con formas de enganche y endeudamiento de los trabajadores, lo que obliga a preguntar cuánto del salario contratado llegaba a ser ingreso disponible (Melillo, 2012).

Para el resto de la región, el terreno es desigual. El periodo colonial dispone de series para varias ciudades gracias a archivos fiscales y eclesiásticos, con el problema añadido del trabajo coactivo: un «salario» de un trabajador de mita no es el precio de equilibrio de nada. Para el siglo XX, los episodios de alta inflación en Argentina, Bolivia, Brasil, Perú y el propio Chile de 1972 a 1976 plantean el problema inverso: abundan los índices, pero con controles de precios y mercados paralelos el precio oficial puede corresponder a un bien que no se encontraba. Un deflactor basado en precios de lista subestima entonces la pérdida.

## 🛠️ Taller y ejercicios

**Taller: auditar una frase.** Busca en un libro o artículo de historia latinoamericana una frase que afirme que los salarios reales subieron o bajaron en un periodo. Reconstruye de qué serie sale, completa una tabla con ocupación, unidad de tiempo, fuente de precios, ponderaciones, año base y supuesto de días, y marca qué casillas la obra no te permite llenar. Después propón tres especificaciones alternativas que podrían cambiar el resultado y anota, antes de calcular nada, en qué dirección crees que lo moverían. El producto es un informe de dos páginas con una recomendación: la frase puede citarse tal cual, debe citarse con salvedades o no debería citarse. Si lo haces con otras personas, comparen sus predicciones antes de calcular y discutan dónde discreparon.

**Ejercicio 1 (básico).** Un salario nominal sube 45 % y los precios suben 60 %. ¿Cuánto varió el salario real? Explica por qué la respuesta no es −15 %.

<details>
<summary>Solución</summary>

El salario real varió $1{,}45/1{,}60-1 = -9{,}4\,\%$. Restar tasas da −15 % porque trata el cambio de precios como si se descontara del salario inicial, cuando divide al salario final. La aproximación por resta solo es aceptable con tasas pequeñas, y en contextos inflacionarios produce errores grandes.

</details>

**Ejercicio 2 (básico-intermedio).** Un índice A vale 100 en 1890 y 180 en 1910. Un índice B vale 100 en 1910 y 150 en 1925. Construye un índice de 1890 a 1925 con base 1890 y señala el supuesto que acabas de hacer.

<details>
<summary>Solución</summary>

Reescalando B por 1,80, el índice en 1925 es $180\times 1{,}50 = 270$. El supuesto es que ambos índices miden el mismo concepto y que 1910 es un año representativo para unirlos. Con un solo punto común no puede comprobarse; si hubiera datos de ambos para 1905-1915, habría que verificar que sus variaciones coinciden y, si no, reportar empalmes alternativos.

</details>

**Ejercicio 3 (intermedio).** Una oficina salitrera ficticia paga 120 pesos mensuales, la mitad en dinero y la mitad en fichas. Los precios de la pulpería están 15 % por encima de los del pueblo más cercano y el trabajador gasta allí todas sus fichas. ¿Cuál es su salario equivalente en precios de pueblo?

<details>
<summary>Solución</summary>

Las fichas, 60 pesos nominales, compran lo que en el pueblo costaría $60/1{,}15\approx 52{,}2$ pesos. El salario equivalente es $60+52{,}2\approx 112{,}2$ pesos, un 6,5 % menos que el nominal. Si además el precio del pueblo difiere del de Santiago, hace falta una segunda corrección antes de compararlo con un obrero capitalino.

</details>

**Ejercicio 4 (intermedio-avanzado).** En una fábrica ficticia trabajan 100 personas ganando 2 pesos y 100 ganando 4. En una crisis se despide a 60 del primer grupo y todos los que quedan sufren un recorte nominal de 5 %, con precios constantes. ¿Qué ocurre con el salario medio? ¿Qué concluiría quien solo vea ese promedio?

<details>
<summary>Solución</summary>

Antes, el promedio es 3,00. Después quedan 40 personas a 1,90 y 100 a 3,80, con promedio $(76+380)/140\approx 3{,}26$. El salario medio sube casi 9 % aunque a cada persona que conservó el empleo se le redujo el salario 5 % y 60 perdieron todo ingreso laboral. Quien lea solo el promedio concluiría que la crisis mejoró el salario real. Es el sesgo de composición.

</details>

**Ejercicio 5 (avanzado).** Se te pide probar la hipótesis «las caídas del salario real anteceden a las olas de huelgas en Chile, 1900-1925». Escribe un protocolo de media página que limite los grados de libertad del investigador en la construcción de la variable explicativa.

<details>
<summary>Solución</summary>

Un protocolo aceptable fija antes de ver la serie de huelgas: la ocupación u ocupaciones de referencia; un deflactor principal y dos alternativos nombrados; la transformación (por ejemplo, variación porcentual en doce meses) y el rezago máximo admitido; la regla de empalme; el tratamiento de años sin dato; y la medida de resultado, incluida la definición de ola. Declara cuántas combinaciones se estimarán y compromete reportarlas todas. Reserva un subperiodo o un conjunto de ciudades para validación. Y especifica qué patrón contaría en contra, por ejemplo coeficientes de signo inestable entre deflactores o efectos de igual tamaño con adelantos en lugar de rezagos.

</details>

## ⚠️ Errores frecuentes

**Restar inflación de aumento salarial.** Con inflación de dos dígitos la resta puede errar por muchos puntos. El salario real es un cociente.

**Deflactar con lo que haya.** Un índice mayorista de importaciones o un tipo de cambio son series disponibles, lo que no las vuelve pertinentes para el gasto de un hogar obrero. La disponibilidad no es un criterio de validez.

**Confundir jornal con ingreso.** Es posible que el jornal real suba mientras el ingreso real cae, si se trabaja menos. En economías exportadoras con empleo muy cíclico esta combinación no es rara.

**Ignorar la composición.** Promedios salariales calculados sobre plantillas cambiantes mezclan variación de salarios con variación de quién trabaja. Siempre que sea posible, se sigue una categoría constante.

**Elegir la base después de mirar.** Fijar el año base en un máximo local produce una caída posterior vistosa. El año base debe justificarse por calidad de datos o por una regla anterior al análisis.

**Leer un índice oficial bajo controles de precios como precio pagado.** Con racionamiento, colas o mercado negro, el precio de lista deja de medir el costo de obtener el bien, y el salario real calculado con él puede subir durante una crisis de abastecimiento.

## ✅ Autoevaluación y rúbrica

Imagina que debes decidir si una nota de prensa que dice «los obreros ganaban menos cada año» merece citarse. Antes de abrir tus apuntes, escribe cómo responderías a estas preguntas y revisa después lo que se te escapó:

1. ¿Por qué el índice de Laspeyres tiende a registrar más inflación que el de Paasche cuando los hogares sustituyen bienes encarecidos?
2. ¿Qué problema intentan resolver las series basadas en trabajadores contratados por año?
3. Enumera dos grupos que pueden ganar con una depreciación de la moneda y dos que pueden perder en una economía salitrera.
4. ¿Cómo puede subir el salario medio durante una crisis en la que se recortan todos los salarios?
5. ¿Qué información adicional necesita una serie de salario real para sostener una hipótesis sobre protesta?
6. ¿Qué reportarías si tu conclusión cambia de signo entre dos canastas igualmente defendibles?

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reconstrucción de la serie | 25 % | No identifica la fuente | Completa la tabla de decisiones | Distingue lo documentado de lo supuesto |
| Manejo aritmético | 20 % | Resta porcentajes | Deflacta correctamente | Descompone precio, jornal y días |
| Análisis de sensibilidad | 25 % | No propone alternativas | Tres alternativas pertinentes | Predice dirección y jerarquiza su importancia |
| Pertinencia social | 15 % | Habla de «la población» | Delimita ocupación y lugar | Señala quién queda fuera de la serie |
| Recomendación | 15 % | No se sigue del análisis | Coherente con la evidencia | Indica qué fuente cambiaría el dictamen |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El salario real es el salario dividido por los precios.
> - Restar la inflación al aumento de sueldo da mal, sobre todo cuando la inflación es alta.
> - La canasta elegida cambia el resultado, porque la gente sustituye productos.
> - El pago por día puede subir y el ingreso caer si se trabajan menos días.
> - El año base se justifica antes de mirar qué gráfico sale más vistoso.
>
> **Si te quedas con una sola idea:** no importa cuánto ganas sino qué alcanzas a comprar con eso.
>
> 💡 **Tip:** No memorices Laspeyres y Paasche: recuerda que uno usa la canasta del comienzo y el otro la del final.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Allen, R. C. (2001). *The great divergence in European wages and prices from the Middle Ages to the First World War*. Explorations in Economic History. — Referencia central del método de salarios deflactados por canasta. Leer primero la construcción de la canasta y preguntarse qué supuesto sería menos trasladable a Chile.
- Arroyo Abad, L., Davies, E., van Zanden, J. L. (2012). *Between conquest and independence: Real wages and demographic change in Spanish America, 1530–1820*. Explorations in Economic History. — Aplicación a Hispanoamérica colonial. Leer con la pregunta de cómo se trata el trabajo coactivo.
- Cagan, P. (1956). *The monetary dynamics of hyperinflation*. En M. Friedman (ed.), Studies in the Quantity Theory of Money. University of Chicago Press. — Modelo clásico de la relación entre emisión, expectativas y precios. Útil como caso extremo con el cual contrastar la inflación chilena.
- DeShazo, P. (1983). *Urban Workers and Labor Unions in Chile, 1902–1927*. University of Wisconsin Press. — Historia social del mundo obrero urbano del periodo. Leer las partes sobre condiciones de vida y movilización de la primera década.
- Fetter, F. W. (1931). *Monetary Inflation in Chile*. Princeton University Press. — Estudio clásico del régimen de papel moneda chileno y de su economía política. Leer preguntando quién ganaba con la depreciación.
- Hamilton, E. J. (1934). *American Treasure and the Price Revolution in Spain, 1501–1650*. Harvard University Press. — Obra fundacional de la historia cuantitativa de precios hispánicos. Atender al origen institucional de los precios.
- Humphries, J., Weisdorf, J. (2019). *Unreal wages? Real income and economic growth in England, 1260–1850*. The Economic Journal. — Muestra cómo el tipo de contrato cambia la historia salarial de largo plazo. Leer la discusión sobre días trabajados.
- Matus González, M. (2012). *Crecimiento sin desarrollo: precios y salarios reales durante el ciclo salitrero en Chile (1880-1930)*. Editorial Universitaria. — Serie y periodización central para el caso del bloque. Leer primero la canasta y después las fases del jornal real.
- Melillo, E. D. (2012). *The first green revolution: Debt peonage and the making of the nitrogen fertilizer trade, 1840–1930*. The American Historical Review. — Sitúa el trabajo del nitrato en relaciones de enganche y deuda. Leer preguntando qué parte del salario era ingreso disponible.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C031 · PIB, productividad y nivel de vida](../B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C033 · Pobreza, desigualdad y movilidad →](../B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
