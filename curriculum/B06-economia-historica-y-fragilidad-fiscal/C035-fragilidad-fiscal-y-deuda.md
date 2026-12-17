<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C034 · Producción, recursos y comercio](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C036 · Crisis y ciclos económicos →](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C035 · Fragilidad fiscal y deuda

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la contabilidad de la dinámica de la deuda es exacta y la asociación entre crisis fiscales e inestabilidad está bien documentada, pero no existe un umbral general de endeudamiento peligroso ni una regla fiable para anticipar la insolvencia.

![La deuda pública dibujada como una tina: entran intereses y déficit primario, sale por el crecimiento del producto, y alrededor las cuatro preguntas de nivel, dinámica, liquidez y base de ingresos.](../../assets/diagramas/clases/C035.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De por qué un Estado puede quedarse sin caja aunque su economía crezca, o deber mucho por largo tiempo sin problemas. Vas a aprender a separar cuánto debe, cómo evoluciona esa deuda, si tiene plata a mano y de dónde saca sus ingresos.
>
> **Piénsalo así.** Dos personas deben diez millones. Una tiene sueldo estable, tasa baja y veinte años para pagar. La otra tiene pega a honorarios y le vence todo en marzo. El monto es el mismo y su situación no se parece en nada.
>
> **Al terminar vas a poder** diagnosticar la situación fiscal de un Estado distinguiendo iliquidez de insolvencia y sin juzgar solo por el tamaño de la deuda.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1878 el fisco chileno era el de una república agraria y minera en apuros. La depresión internacional de los años setenta había golpeado sus exportaciones, ese mismo año se decretó la inconvertibilidad del billete bancario y la recaudación dependía en gran medida de la aduana de importación. Un año después el país estaba en guerra con Bolivia y Perú. William Sater ha mostrado hasta qué punto la conducción de esa guerra fue también un problema de financiamiento, improvisación administrativa y política interna (Sater, 1986).

La guerra se financió con emisión de papel, con endeudamiento, con nuevos tributos y, cada vez más, con lo que rendían los territorios ocupados. El derecho de exportación sobre el salitre convirtió la conquista en flujo fiscal. Richard Sicotte, Catalina Vizcarra y Kirsten Wandschneider estudiaron el impacto fiscal de ese episodio y la manera en que alteró la posición de Chile frente a sus acreedores, en contraste con la de Perú (Sicotte, Vizcarra y Wandschneider, 2008).

Con la paz, ese ingreso permitió algo políticamente muy atractivo: gastar más y cobrar menos a los residentes con capacidad de resistirse. Se eliminaron o redujeron tributos internos, y los impuestos directos sobre patrimonios e ingresos locales tuvieron un papel menor durante décadas. En muchos años del periodo que va de la década de 1890 a la Primera Guerra Mundial, los derechos sobre salitre y yodo aportaron del orden de la mitad de los ingresos fiscales ordinarios, con oscilaciones fuertes (Mamalakis, 1976). El impuesto a la renta solo se estableció en 1924. Cuando la base salitrera se derrumbó con la sustitución técnica y la Depresión, la recaudación cayó de manera dramática y en 1931 Chile suspendió el servicio de su deuda externa.

Plantéate ahora cuatro fechas: 1879, 1895, 1913 y 1928. Para cada una, escribe si llamarías «frágil» al fisco chileno y con qué indicador. En 1879 hay guerra y emisión, pero detrás viene una expansión de ingresos. En 1895 hay superávits posibles y un intento de volver a la convertibilidad. En 1913 la recaudación es alta y está concentrada en un producto para el que se desarrolla un sustituto. En 1928 el gobierno de Carlos Ibáñez financia un programa de obras con crédito externo abundante y las cifras de actividad se ven bien.

Es probable que tu indicador de fragilidad ordene las fechas de manera distinta según mires el déficit, la deuda, la concentración de ingresos o la dependencia del crédito nuevo. Ese desacuerdo entre indicadores es el objeto de la clase.

## 🎯 Propósito

Los Estados mueren pocas veces de pobreza y con cierta frecuencia de falta de caja. Un gobierno puede presidir una economía que crece y no tener con qué pagar a sus soldados el mes que viene; puede deber poco y depender de acreedores que mañana no renovarán; puede deber mucho durante un siglo sin sobresaltos. Los cuatro indicadores de tu ejercicio de fechas se contradecían por una razón: cada uno mira un problema distinto. Separarlos es indispensable para cualquier teoría que le dé al estrés fiscal un papel en la inestabilidad política, desde Ibn Jaldún hasta la teoría estructural-demográfica.

En esta clase vas a diagnosticar la posición fiscal de un Estado separando cuatro problemas: cuánto debe (el nivel), cómo evoluciona esa deuda (la dinámica), si tiene caja para los pagos que vencen (la liquidez) y de dónde saca sus ingresos (la base). Y lo harás con indicadores que se pueden calcular con fuentes históricas. El instrumento central es una identidad contable de pocas variables, una especie de balanza con cuatro platillos, que permite repartir un cambio en la deuda como porcentaje del producto entre intereses, crecimiento, resultado primario y todo lo demás. Alrededor de esa identidad se ordenan las preguntas que ella no responde: quién presta, en qué moneda, a qué plazo, con qué ingresos se paga y qué coalición soporta el ajuste.

El caso conductor es casi didáctico. Tras la Guerra del Pacífico, el Estado chileno adquirió una fuente de ingresos extraordinaria, el derecho de exportación sobre salitre y yodo, redujo su dependencia de otros tributos y construyó sobre ella una parte grande de su presupuesto y de su crédito externo. Cuando esa base se hundió, entre los años veinte y comienzos de los treinta, el país llegó a la suspensión de pagos. Al terminar deberías poder decir en qué año, y con qué indicador, habrías llamado frágil a ese fisco.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Derivar** la ecuación de movimiento de la razón deuda/producto a partir de la restricción presupuestaria.
2. **Descomponer** un cambio histórico en esa razón en contribuciones de interés, crecimiento, resultado primario y ajuste stock-flujo.
3. **Calcular** el resultado primario que estabiliza la deuda y su sensibilidad al diferencial entre tasa de interés y crecimiento.
4. **Distinguir** insolvencia, iliquidez y fragilidad de la base tributaria con ejemplos históricos.
5. **Medir** la concentración de los ingresos fiscales y someterla a una prueba de estrés.
6. **Evaluar** críticamente afirmaciones sobre umbrales universales de deuda.
7. **Formular** una variable de estrés fiscal para un modelo de inestabilidad sin definirla por el desenlace.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), PIB, productividad y nivel de vida ([C031](../B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md)) y producción, recursos y comercio ([C034](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md)).

## 🧩 Conceptos clave

**Resultado primario.** Es lo que le queda al Estado después de pagar sus gastos corrientes y de inversión, sin contar los intereses de la deuda: ingresos públicos menos gasto público sin intereses. Sirve porque separa lo que el gobierno decide hoy de lo que heredó de deudas pasadas. Para calcularlo hay que declarar el perímetro institucional, es decir, qué entidades se cuentan como Estado. Y hay que desconfiar de los ingresos de una sola vez: vender un ferrocarril fiscal y anotar el precio como ingreso ordinario mejora el resultado aparente sin mejorar la capacidad permanente de pago.

**Diferencial interés-crecimiento.** Es la comparación entre lo que cuesta la deuda y lo que crece la economía que la sostiene. Si la deuda crece a la tasa de interés y el producto a la de crecimiento, la razón deuda/producto sube cuando la primera supera a la segunda. Con $i$ la tasa nominal y $g$ el crecimiento nominal, el factor $(i-g)/(1+g)$ multiplica la deuda heredada. Las dos tasas deben estar en la misma unidad: comparar el cupón en libras de un bono con el crecimiento del producto en pesos de papel mezcla monedas, y hay que incorporar la variación cambiaria.

**Solvencia.** Es la capacidad de pagar la deuda con superávits primarios futuros que sean factibles. No se observa directamente: se juzga preguntando si el resultado primario responde de manera sistemática cuando la deuda crece, y si el superávit requerido es alcanzable política y administrativamente. Por eso ningún nivel de deuda la prueba. Una deuda de 100 % del producto no demuestra insolvencia, y una de 25 % no demuestra solvencia.

**Iliquidez.** Es no poder pagar lo que vence ahora, aunque a largo plazo el Estado sea solvente. Es el problema de quien tiene casa y herencia pero no efectivo para la cuota de este mes. Se reconoce porque los vencimientos y gastos ineludibles de los próximos doce meses superan la caja disponible más el financiamiento al que razonablemente se puede acceder. Un gobierno con activos cuantiosos e ingresos futuros altos puede atrasar sueldos en un pánico bancario, y eso no lo vuelve insolvente.

**Ajuste stock-flujo.** Es la parte del cambio en la deuda que el déficit no explica. Si la deuda subió más (o menos) que lo que el déficit registrado pagó, la diferencia se anota aquí: revaluación por tipo de cambio, rescates a bancos, reconocimiento de obligaciones antes ocultas, compras de activos. Es la partida que desmiente las historias simples. Atribuir a «irresponsabilidad presupuestaria» un salto de la deuda causado por la depreciación de la moneda en que se miden los ingresos es leer mal el cajón.

**Fragilidad de la base.** Es cuánto cae la recaudación total cuando se sacude la fuente principal. Para medirla se imagina una perturbación estándar en esa fuente y se calcula la caída porcentual de ingresos totales, junto con el tiempo que tomaría sustituirla. Es una propiedad distinta del déficit: un superávit obtenido gracias a un impuesto extraordinario sobre un producto en máximos de precio es compatible con una fragilidad muy alta.

## 📖 Desarrollo

### Origen intelectual: guerra, crédito y compromiso

La historia del Estado fiscal europeo moderno se ha escrito en buena medida alrededor de la guerra. John Brewer mostró que la capacidad militar inglesa del siglo XVIII descansó sobre una administración de impuestos indirectos relativamente profesional y sobre la posibilidad de endeudarse a largo plazo contra esa recaudación (Brewer, 1989). La lección es que deuda e impuestos se refuerzan: se puede pedir prestado mucho cuando se puede recaudar de manera creíble para pagar.

Douglass North y Barry Weingast añadieron una tesis institucional influyente: los arreglos posteriores a 1688 en Inglaterra habrían hecho creíble el compromiso de la Corona de honrar sus obligaciones, al otorgar poder de veto a quienes representaban a contribuyentes y acreedores, y eso explicaría la expansión de su crédito (North y Weingast, 1989). La tesis ha sido discutida en cronología y en mecanismo, pero fijó la pregunta: el costo de endeudarse depende de quién puede castigar un incumplimiento.

Desde la macroeconomía llegó la otra mitad. Robert Barro argumentó que un gobierno que minimiza el costo de distorsión de los impuestos debería suavizar las tasas tributarias en el tiempo y usar deuda para absorber gastos temporales, como una guerra, y caídas temporales de ingresos (Barro, 1979). Esa idea normativa ofrece un punto de referencia para leer la historia: endeudarse en una guerra es esperable; endeudarse de manera persistente en paz y en bonanza requiere otra explicación.

### Mecanismo: la identidad

La deuda de este año es la del año pasado más los intereses que devengó, menos lo que el Estado ahorró antes de intereses, más lo que se anota aparte. Con símbolos: sea $B_t$ la deuda al final del periodo $t$, $PB_t$ el resultado primario y $A_t$ el ajuste stock-flujo. La restricción contable es

$$
B_t = (1+i_t)B_{t-1} - PB_t + A_t.
$$

Dividiendo por el producto nominal $Y_t = (1+g_t)Y_{t-1}$ y usando minúsculas para razones al producto,

$$
d_t = \frac{1+i_t}{1+g_t}\,d_{t-1} - pb_t + a_t,
$$

y por tanto

$$
\Delta d_t = \underbrace{\frac{i_t}{1+g_t}d_{t-1}}_{\text{intereses}} \;-\; \underbrace{\frac{g_t}{1+g_t}d_{t-1}}_{\text{crecimiento}} \;-\; \underbrace{pb_t}_{\text{primario}} \;+\; \underbrace{a_t}_{\text{stock-flujo}}.
$$

Leída en palabras: la deuda sube por los intereses, baja por el crecimiento del producto (porque la misma deuda pesa menos en una economía mayor), baja por el superávit primario y sube por los ajustes. No hay teoría en esta ecuación; es aritmética. Su utilidad está en obligar a repartir un cambio entre cuatro cajones. El resultado primario que mantiene constante la razón, con ajuste nulo, es el que compensa justo el diferencial:

$$
pb^* = \frac{i-g}{1+g}\,d.
$$

Si la tasa supera al crecimiento, se requiere superávit, tanto mayor cuanto mayor la deuda. Si el crecimiento supera a la tasa, la razón puede estabilizarse con un déficit primario. Olivier Blanchard recordó que esta segunda situación ha sido históricamente frecuente en Estados Unidos y discutió sus implicaciones para el costo de la deuda, con advertencias sobre riesgos y cambios de régimen (Blanchard, 2019). Para un país periférico que se endeuda en moneda ajena, el diferencial puede saltar de signo en un año, porque una depreciación encarece de golpe lo que debe.

```mermaid
flowchart TD
    A["Base de ingresos concentrada"] --> B["Resultado primario sensible a un precio"]
    B --> C{"Cae el precio o la cantidad"}
    C -->|"Sí"| D["Déficit primario"]
    D --> E["Mayor necesidad de financiamiento"]
    E --> F{"Acreedores renuevan"}
    F -->|"Sí, más caro"| G["Sube el diferencial interés-crecimiento"]
    G --> H["Crece la razón de deuda"]
    H --> E
    F -->|"No"| I["Crisis de liquidez"]
    I --> J["Emisión o atrasos"]
    I --> K["Ajuste tributario o de gasto"]
    I --> L["Suspensión de pagos"]
    J --> M["Inflación y conflicto distributivo"]
    K --> N["Costo para una coalición concreta"]
```
### Medición: qué se puede calcular con fuentes históricas

Para el siglo XIX latinoamericano suelen existir memorias de Hacienda, leyes de presupuesto y cuentas de inversión, además de cotizaciones de bonos externos en la prensa financiera europea. Con ellas es posible construir un tablero razonable, con advertencias.

El **perímetro** es la primera decisión. Gobierno central no es lo mismo que sector público: municipalidades, ferrocarriles fiscales, garantías a bancos hipotecarios o a empresas pueden contener obligaciones grandes. La **diferencia entre presupuesto y ejecución** es la segunda: la ley dice lo que se planeó. La **moneda** es la tercera: un fisco que recauda derechos en oro y paga sueldos en papel tiene una posición que cambia con el tipo de cambio de una manera que la suma en una sola unidad esconde. Y el **denominador** es la cuarta: la razón deuda/producto hereda todo el error de la serie de producto discutido en [C031](../B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md). Para muchos años conviene usar como denominador alterno los ingresos ordinarios o las exportaciones, que se observan mejor.

Un tablero mínimo para un Estado histórico, es decir, un conjunto de indicadores que se leen juntos, contiene cinco: deuda sobre ingresos ordinarios; servicio de la deuda sobre ingresos ordinarios; resultado primario sobre ingresos; participación de la fuente tributaria principal; y diferencial de rendimiento de sus bonos frente a una referencia de bajo riesgo (cuánto más pagaba por endeudarse que un Estado considerado seguro). Los cuatro primeros describen la posición; el quinto registra qué creían los acreedores, que es información distinta y puede estar equivocada.

### Variantes: tres maneras de ser frágil

Conviene distinguir tres configuraciones, porque sus trayectorias políticas difieren.

La primera es la **fragilidad por flujo**: déficits primarios persistentes por compromisos de gasto que la coalición gobernante no puede recortar ni financiar con impuestos. La deuda sube de manera gradual y la crisis llega cuando el financiamiento se encarece. La segunda es la **fragilidad por base**: cuentas equilibradas o superavitarias sostenidas por una fuente volátil. No se ve en el déficit; se ve en la concentración de ingresos. El Chile salitrero es el ejemplo de manual. La tercera es la **fragilidad por estructura de la deuda**: vencimientos cortos o denominación en moneda ajena. Una depreciación o un pánico pueden convertir una posición aceptable en impagable en meses.

Las tres se combinan. Un fisco con base concentrada que se endeuda en libras durante la bonanza acumula la segunda y la tercera, y cuando el producto exportado cae, se deprecia la moneda al mismo tiempo que caen los ingresos. Esa correlación entre shocks es lo que vuelve insuficiente una prueba de estrés que mueva una variable por vez.

### Controversia: ¿hay un umbral?

En 2010, Carmen Reinhart y Kenneth Rogoff publicaron un análisis según el cual el crecimiento era notablemente menor cuando la deuda pública superaba el 90 % del producto (Reinhart y Rogoff, 2010). La cifra tuvo una vida política intensa en los debates sobre austeridad. Thomas Herndon, Michael Ash y Robert Pollin reexaminaron los datos y encontraron un error de hoja de cálculo (una fórmula que dejaba fuera filas), exclusiones de observaciones y una ponderación discutible; con esas cuestiones corregidas, la asociación seguía siendo negativa pero mucho más débil y sin un quiebre marcado en 90 % (Herndon, Ash y Pollin, 2014). Los autores originales reconocieron el error de planilla y defendieron la conclusión cualitativa.

El episodio enseña tres cosas. Que un umbral nítido obtenido con categorías gruesas merece una prueba de sensibilidad antes que un titular. Que la causalidad puede correr del bajo crecimiento a la deuda alta, algo que la propia identidad hace esperable. Y que la capacidad de sostener deuda depende de quién la debe, en qué moneda y con qué historial, de modo que un umbral común para Inglaterra en 1820 y Perú en 1875 carece de base.

Una alternativa más defendible es preguntar por la **reacción**: no a qué nivel de deuda se rompe todo, sino qué hace el Estado cuando la deuda sube. Henning Bohn propuso examinar, con la llamada función de reacción fiscal, si el superávit primario aumenta sistemáticamente cuando sube la razón de deuda, y mostró que así ocurrió en la historia fiscal estadounidense que estudió; esa respuesta es evidencia a favor de la sostenibilidad (Bohn, 1998). Para el historiador, la versión cualitativa es muy fértil: después de que sube la deuda, ¿logra el Estado crear o elevar impuestos? ¿A quién? ¿Cuánto tarda?

### Frontera: estrés fiscal como variable cliodinámica

En la teoría estructural-demográfica, el estrés estatal es uno de los componentes de la inestabilidad (véase [C046](../B08-teoria-estructural-demografica/C046-estres-estatal.md)). El riesgo metodológico es la circularidad: llamar fiscalmente estresado al Estado que después cayó. Para evitarla, la variable debe cumplir tres condiciones. Debe construirse con información anterior al desenlace. Debe calcularse igual para episodios sin crisis política. Y debe separar el componente exógeno, como una caída de precios mundiales, del endógeno, como la huida de acreedores ante la propia inestabilidad que se quiere predecir.

Queda además una pregunta abierta de mecanismo. Los problemas fiscales se vuelven políticos a través de decisiones concretas de ajuste: a quién se deja de pagar primero. Atrasar sueldos militares, gravar a terratenientes, emitir o suspender el servicio externo producen coaliciones opositoras diferentes. Un modelo que trate el déficit como un escalar pierde esa información, que probablemente es la parte más predictiva.

## 🧮 Ejemplo trabajado

![Columnas de la razón deuda/producto: 40 %, 37,9 % en la bonanza y 56,7 % en la crisis, con el salto descompuesto en contracción del producto, depreciación, intereses y déficit primario.](../../assets/diagramas/clases/C035-ejemplo.svg)

Una república **ficticia** llega a una crisis exportadora con deuda de 40 % del producto. Seguimos dos años. Todas las cifras son inventadas.

| Variable (ficticia) | Año 1, bonanza | Año 2, crisis |
|---|---|---|
| Deuda inicial / producto, $d_{t-1}$ | 0,400 | la final del año 1 |
| Tasa de interés nominal efectiva, $i$ | 5 % | 7 % |
| Crecimiento nominal del producto, $g$ | 8 % | −15 % |
| Resultado primario / producto, $pb$ | +1,0 % | −3,0 % |
| Ajuste stock-flujo / producto, $a$ | 0 | +6,0 % |

**Paso 1. Año de bonanza.** El término de intereses es $0{,}05/1{,}08\times 0{,}400\approx 0{,}0185$. El de crecimiento es $-0{,}08/1{,}08\times 0{,}400\approx -0{,}0296$. El primario resta 0,010. Sumando,

$$
\Delta d_1 \approx 0{,}0185 - 0{,}0296 - 0{,}0100 = -0{,}0211,
$$

y la razón cae a $d_1\approx 0{,}379$.

**Paso 2. Año de crisis.** Ahora $g=-0{,}15$, de modo que $1+g = 0{,}85$. Intereses: $0{,}07/0{,}85\times 0{,}379\approx 0{,}0312$. Crecimiento: $-(-0{,}15)/0{,}85\times 0{,}379\approx +0{,}0669$. Primario: $+0{,}030$. Stock-flujo, por revaluación de la deuda en moneda extranjera tras una depreciación: $+0{,}060$. Entonces

$$
\Delta d_2 \approx 0{,}0312+0{,}0669+0{,}0300+0{,}0600 = 0{,}1881,
$$

y la razón salta a $d_2 \approx 0{,}567$.

**Paso 3. Atribución.** Del aumento de 18,8 puntos, alrededor de 6,7 provienen de la contracción del denominador, 6,0 de la revaluación cambiaria, 3,1 de los intereses y 3,0 del déficit primario. Un parlamentario que atribuyera el salto al «despilfarro» estaría señalando un componente que explica cerca de la sexta parte.

**Paso 4. El primario estabilizador.** Si en el año siguiente se esperan $i=7\,\%$ y $g=2\,\%$, el resultado primario que mantiene la razón en 0,567 es

$$
pb^* = \frac{0{,}07-0{,}02}{1{,}02}\times 0{,}567\approx 0{,}0278,
$$

un superávit de 2,8 % del producto. Partiendo de un déficit de 3,0 %, el ajuste requerido es de unos 5,8 puntos.

**Paso 5. Traducirlo a política.** Supongamos que los ingresos fiscales equivalen a 12 % del producto. Cerrar 5,8 puntos solo con impuestos exigiría aumentar la recaudación cerca de 48 %. Solo con gasto, si el gasto primario es 15 % del producto, exigiría recortarlo cerca de 39 %. Ninguna de las dos cifras es plausible en un año. La tercera opción, renegociar o suspender el servicio, deja de parecer una anomalía moral y empieza a parecer el resultado probable.

**Paso 6. Redactar el diagnóstico.** «Antes de la crisis, la razón de deuda era moderada y decreciente. La fragilidad no era visible en ese indicador y sí lo habría sido en la concentración de ingresos y en la denominación de la deuda. El salto posterior se debió principalmente a la contracción del producto y a la revaluación cambiaria. La estabilización exige un ajuste primario de casi seis puntos, políticamente improbable en el plazo disponible». Esta es la forma de un diagnóstico útil: atribuye, cuantifica y señala la restricción.

## 💻 Práctica en código

El programa implementa una prueba de estrés sobre un fisco **sintético** que se parece, en estructura, a un Estado monoexportador. Proyecta cinco años bajo tres diseños de ingresos (con la fuente exportadora aportando 10 %, 30 % o 50 % de la recaudación) y los somete al mismo shock: el ingreso exportador cae 60 %. Para cada diseño calcula la razón de deuda al quinto año con y sin correlación cambiaria, es decir, suponiendo o no que la moneda se deprecia junto con la caída y revalúa la parte externa de la deuda.

```python
def proyectar(peso, caida=0.60, depreciacion=0.0, anos=5):
    d, externa = 0.40, 0.70
    ingresos_base, gasto = 0.12, 0.115
    i, g_normal = 0.05, 0.03
    senda = []
    for t in range(1, anos + 1):
        g = -0.08 if t == 1 and caida > 0 else g_normal
        ingresos = ingresos_base * (1 - peso * caida)
        gasto_t = gasto * (0.97 ** t)          # ajuste gradual del gasto
        pb = ingresos - gasto_t
        ajuste = d * externa * depreciacion if t == 1 else 0.0
        d = (1 + i) / (1 + g) * d - pb + ajuste
        senda.append(d)
    return senda

print("peso exportador  sin depreciacion  depreciacion 30 %  maximo con depreciacion")
for peso in (0.10, 0.30, 0.50):
    sin = proyectar(peso)
    con = proyectar(peso, depreciacion=0.30)
    print(f"{100*peso:8.0f} %        {sin[-1]:8.2f}          {con[-1]:8.2f}            {max(con):8.2f}")

print("\nsin shock, peso 50 %:", [round(x, 2) for x in proyectar(0.50, caida=0.0)])
```

La última línea muestra la situación antes del golpe: sin shock, el fisco que obtiene la mitad de sus ingresos de la exportación tiene una razón de deuda contenida, e incluso mejora con el ajuste gradual del gasto. Un analista que mirase solo déficit y deuda lo declararía sano.

La tabla muestra lo que ese analista no veía. Con el mismo shock externo, la razón a cinco años crece de manera marcada con el peso de la fuente exportadora. La segunda columna añade la depreciación simultánea: con 70 % de la deuda en moneda extranjera, una depreciación de 30 % suma más de ocho puntos desde el primer año y esos puntos devengan intereses después. La fragilidad por base y la fragilidad por estructura se multiplican.

Para extender el ejercicio, haz que la tasa de interés suba con la razón de deuda, por ejemplo un punto por cada diez puntos sobre 0,50, y observa si aparecen trayectorias explosivas. Luego añade un fondo de estabilización equivalente a 5 % del producto, utilizable durante los primeros años, y calcula cuánto tiempo compra para cada diseño.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es la contabilidad: los cambios en la razón de deuda se descomponen en intereses, crecimiento, resultado primario y ajustes stock-flujo, y de ella se sigue que una depreciación con deuda en moneda extranjera, o una contracción del producto, puede elevar la razón de manera abrupta sin que medie una expansión del gasto.

Con menos seguridad se afirma que la dependencia fiscal chilena del salitre fue una fuente mayor de vulnerabilidad en 1914-1932. La cronología, el peso tributario del nitrato y la magnitud de la caída son coherentes con esa lectura (Mamalakis, 1976; Cariola y Sunkel, 1982). Lo que no sabemos es hasta qué punto otra estructura tributaria habría evitado la suspensión de 1931, en medio de una crisis mundial que arrastró a gran parte de la región. Algo parecido ocurre con la idea de que la credibilidad institucional y la capacidad de recaudación afectan el costo de endeudarse: el mecanismo tiene apoyo histórico amplio, aunque episodios concretos invocados a su favor, incluida la cronología inglesa de North y Weingast, se discuten.

Donde hay disputa abierta es en la relación causal entre deuda alta y crecimiento bajo, y en la existencia de no linealidades importantes, es decir, de puntos donde la relación cambia de golpe. También se discute cuánto del estrés fiscal observado antes de crisis políticas es causa de ellas y cuánto es anticipación de ellas por parte de acreedores y contribuyentes.

Lo que la evidencia no permite concluir es que exista un umbral universal de deuda peligrosa, que un superávit implique solidez o que una suspensión de pagos demuestre mala fe o incapacidad administrativa. Tampoco autoriza a trasladar de forma directa diagnósticos históricos a recomendaciones de política fiscal o de inversión actuales: esta clase enseña a leer episodios, y las decisiones contemporáneas requieren otra información y otras responsabilidades.

## 🌎 Desde Chile y América Latina

La trayectoria chilena permite ver la economía política de la base tributaria con nitidez. Un impuesto de exportación cobrado en pocos puertos a unas compañías, muchas extranjeras, es administrativamente barato y políticamente cómodo. No exige catastrar la tierra, ni conocer el ingreso de los notables, ni negociar con ellos. La consecuencia de largo plazo puede ser una capacidad de extracción interna atrofiada: cuando la renta desaparece, no existe el aparato para reemplazarla deprisa. Esta hipótesis conecta directamente con la discusión sobre capacidad estatal de [C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md).

El contraste con Perú es obligado. Décadas antes, el Estado peruano había obtenido ingresos enormes del guano, se había endeudado contra ellos y llegó a la década de 1870 en crisis de pagos, antes de perder en la guerra el salitre de Tarapacá. Dos rentas exportadoras, dos fiscos dependientes, desenlaces inmediatos muy distintos, en los que la guerra misma fue decisiva. Para Bolivia, la pérdida del litoral reordenó su economía hacia la plata y después hacia el estaño, con un fisco dependiente de otra manera.

Para el conjunto de la región, Miguel Ángel Centeno ha argumentado que las guerras latinoamericanas del siglo XIX tendieron a financiarse con deuda, emisión y rentas aduaneras o de recursos, y que por eso no produjeron, en general, el efecto de construcción de capacidad tributaria interna asociado al modelo europeo (Centeno, 2002). Es una hipótesis comparada fuerte, con contraejemplos y matices nacionales que se discuten en [C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md).

Finalmente, Chile ofrece también el reverso institucional posterior. Frente a la renta del cobre, el país adoptó a comienzos del siglo XXI una regla de balance estructural y fondos soberanos de ahorro. Leídos históricamente, son una respuesta al problema de esta clase: separar el gasto permanente del ingreso transitorio. Su evaluación es materia de investigación contemporánea y excede este bloque.

## 🛠️ Taller y ejercicios

**Taller: diagnóstico fiscal de una década.** Elige un Estado latinoamericano y una década entre 1850 y 1940. Con fuentes secundarias académicas y, si es posible, una fuente primaria digitalizada, construye el tablero de cinco indicadores de la clase para al menos dos años. Para cada celda indica fuente, unidad y calidad; las celdas imposibles de llenar se declaran como tales. Escribe luego dos páginas con: tipo de fragilidad dominante, episodio de estrés que lo pondría a prueba y una explicación rival no fiscal de la inestabilidad posterior, si la hubo. Este taller es el ensayo del producto de cierre del bloque. Si lo haces con otra persona, repártanse los años y discutan al final si ambos tableros cuentan la misma historia.

**Ejercicio 1 (básico).** Un Estado ficticio tiene deuda de 60 % del producto, paga 6 % de interés nominal y su producto nominal crece 4 %. ¿Qué resultado primario estabiliza la razón?

<details>
<summary>Solución</summary>

$pb^*=(0{,}06-0{,}04)/1{,}04\times 0{,}60\approx 0{,}0115$, es decir, un superávit primario cercano a 1,15 % del producto. Con ese superávit el Estado puede seguir teniendo déficit total, porque los intereses equivalen a alrededor de 3,5 % del producto del año.

</details>

**Ejercicio 2 (básico-intermedio).** El mismo Estado vive cinco años de inflación alta: el producto nominal crece 25 % anual y la tasa efectiva de su deuda, contratada antes a tasa fija en moneda local, sigue en 6 %. Con resultado primario nulo y sin ajustes, ¿cuál es la razón después de cinco años? ¿Quién pagó la reducción?

<details>
<summary>Solución</summary>

Cada año la razón se multiplica por $1{,}06/1{,}25 = 0{,}848$. Tras cinco años, $0{,}60\times 0{,}848^5\approx 0{,}263$. La razón cae a menos de la mitad sin superávit. Pagaron los tenedores de deuda nominal a tasa fija, cuyo activo perdió valor real. Es una forma de incumplimiento parcial por inflación, y no funciona si la deuda está indexada o en moneda extranjera.

</details>

**Ejercicio 3 (intermedio).** La deuda de un país ficticio pasó de 50 % a 68 % del producto en un año. Se sabe que $i=8\,\%$, $g=-5\,\%$ y $pb=-2\,\%$. Calcula el ajuste stock-flujo implícito.

<details>
<summary>Solución</summary>

Intereses: $0{,}08/0{,}95\times 0{,}50\approx 0{,}0421$. Crecimiento: $0{,}05/0{,}95\times 0{,}50\approx 0{,}0263$. Primario: $+0{,}020$. La suma de los tres es 0,0884. El cambio observado es 0,180, de modo que $a\approx 0{,}0916$: unos nueve puntos, la mitad del aumento, no se explican por déficit, intereses ni producto. Lo siguiente es buscar una depreciación, un rescate o un reconocimiento de obligaciones.

</details>

**Ejercicio 4 (intermedio-avanzado).** Dos fiscos ficticios tienen ingresos de 100. El A obtiene 55 de un derecho de exportación y 45 de fuentes internas. El B obtiene 15 de la exportación y 85 de fuentes internas. En una crisis, la recaudación exportadora cae 70 % y la interna 15 %. Calcula la caída total en cada uno y el aumento porcentual de la recaudación interna poscrisis necesario para recuperar 100.

<details>
<summary>Solución</summary>

A: queda $16{,}5+38{,}25 = 54{,}75$, una caída de 45,25 %. Recuperar 100 exige añadir 45,25 sobre una base interna de 38,25: un aumento de 118 %. B: queda $4{,}5+72{,}25 = 76{,}75$, una caída de 23,25 %, y recuperar 100 exige subir la recaudación interna 32 %. A igualdad de shocks, el fisco concentrado sufre el doble de caída y enfrenta un problema de sustitución casi cuatro veces mayor en términos relativos.

</details>

**Ejercicio 5 (avanzado).** Un artículo construye una variable de «crisis fiscal» codificada como 1 cuando el Estado suspendió pagos o fue derrocado con motivos financieros invocados, y encuentra que predice fuertemente la caída de regímenes. Critica el diseño y propón una alternativa.

<details>
<summary>Solución</summary>

La variable incorpora el desenlace: los derrocamientos con motivos financieros invocados cuentan como crisis fiscal, de modo que la asociación está garantizada en parte por definición. Además, qué motivos se invocan depende de quién escribe después del golpe. Una alternativa usa indicadores calculados con información anterior, por ejemplo servicio de la deuda sobre ingresos y concentración de la recaudación en $t-1$, medidos igual en años con y sin caída. Para atender la endogeneidad por anticipación puede añadirse una variable de exposición exógena, como la interacción entre peso previo de un producto en la recaudación y su precio mundial. Y se debe reportar la tasa de falsas alarmas.

</details>

## ⚠️ Errores frecuentes

**Juzgar por el nivel de deuda.** Sin tasa, crecimiento, moneda, plazo y base de ingresos, el nivel dice poco sobre fragilidad. Es el equivalente fiscal de diagnosticar por el peso de una persona.

**Atribuir todo cambio al déficit.** La identidad tiene cuatro cajones. En crisis con depreciación, el primario puede ser uno de los componentes menores.

**Confundir iliquidez con insolvencia.** Atrasar pagos durante un pánico y carecer de superávits futuros factibles son situaciones distintas, con salidas distintas. Las fuentes de época tienden a fundirlas, y cada parte del conflicto tenía interés en elegir una palabra.

**Sumar monedas.** Agregar obligaciones en libras, pesos oro y pesos papel a un tipo de cambio de un solo año oculta precisamente el riesgo que se quiere medir.

**Mover una variable por vez en la prueba de estrés.** En una economía exportadora, precio, producto, tipo de cambio y recaudación caen juntos. Los escenarios deben respetar esa correlación.

**Leer el rendimiento de los bonos como verdad.** Los precios de mercado resumen creencias de acreedores con información limitada y, a veces, con garantías implícitas. Son evidencia sobre expectativas; la solvencia es otra cosa.

## ✅ Autoevaluación y rúbrica

Tu amiga cree que el fisco chileno de 1913 era sólido porque recaudaba mucho y casi no tenía déficit. Escribe cómo le responderías, usando estas preguntas como guía, y revisa después en la clase lo que no pudiste explicar:

1. Deriva, en tres líneas, la ecuación de movimiento de la razón deuda/producto.
2. ¿Puede caer la razón de deuda con déficit primario? ¿Bajo qué condición?
3. ¿Por qué el fisco chileno de 1913 podía ser frágil con recaudación alta?
4. ¿Qué información añade la función de reacción de Bohn respecto de un umbral de deuda?
5. ¿Qué tres condiciones debe cumplir una variable de estrés fiscal para no ser circular?
6. ¿Qué coalición opositora esperarías ante un ajuste basado en atrasar sueldos públicos y cuál ante uno basado en gravar la tierra?

El diagnóstico fiscal del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Tablero de indicadores | 25 % | Cifras sin unidad | Cinco indicadores con fuente | Declara calidad y celdas faltantes |
| Uso de la identidad | 25 % | No descompone | Atribuye el cambio a componentes | Discute el ajuste stock-flujo con evidencia |
| Tipo de fragilidad | 20 % | Etiqueta genérica | Distingue flujo, base y estructura | Muestra cómo se combinan en el caso |
| Explicación rival | 15 % | Ausente | Una rival no fiscal | Indica qué observación decidiría |
| Prudencia inferencial | 15 % | Define por el desenlace | Usa información anterior | Compara con un año o Estado sin crisis |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - El resultado primario es ingresos menos gastos, sin contar los intereses.
> - La deuda como porcentaje del PIB depende también de la tasa de interés y del crecimiento.
> - No tener plata hoy (iliquidez) no es lo mismo que no poder pagar nunca (insolvencia).
> - La moneda en que se debe puede ser el riesgo principal.
> - En una crisis, varias variables empeoran juntas.
>
> **Si te quedas con una sola idea:** el tamaño de la deuda dice poco si no sabes a qué tasa, en qué moneda y con qué ingresos se paga.
>
> 💡 **Tip:** Hay una identidad con letras: antes de despejarla, di en palabras qué empuja la deuda hacia arriba y qué hacia abajo.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Barro, R. J. (1979). *On the determination of the public debt*. Journal of Political Economy. — Teoría del suavizamiento tributario. Leer como punto de referencia: cuándo endeudarse es lo esperable.
- Blanchard, O. (2019). *Public debt and low interest rates*. American Economic Review. — Discusión moderna del diferencial interés-crecimiento. Leer prestando atención a las condiciones bajo las que el argumento deja de valer.
- Bohn, H. (1998). *The behavior of U.S. public debt and deficits*. The Quarterly Journal of Economics. — Sostenibilidad como respuesta del superávit a la deuda. Leer preguntando cómo se haría la prueba cualitativa en un Estado latinoamericano.
- Brewer, J. (1989). *The Sinews of Power: War, Money and the English State, 1688–1783*. Unwin Hyman. — Historia del Estado fiscal-militar inglés. Empezar por la parte sobre administración de impuestos indirectos.
- North, D. C., Weingast, B. R. (1989). *Constitutions and commitment: The evolution of institutions governing public choice in seventeenth-century England*. The Journal of Economic History. — Tesis del compromiso creíble. Leer junto con la pregunta de qué cronología la refutaría.
- Sater, W. F. (1986). *Chile and the War of the Pacific*. University of Nebraska Press. — La guerra desde la política interna y el financiamiento chilenos. Leer los capítulos sobre economía y hacienda.
- Sicotte, R., Vizcarra, C., Wandschneider, K. (2008). *The fiscal impact of the War of the Pacific*. Cliometrica. — Análisis cliométrico del episodio central del bloque. Leer comparando las posiciones de Chile y Perú.
- Mamalakis, M. J. (1976). *The Growth and Structure of the Chilean Economy: From Independence to Allende*. Yale University Press. — Estructura sectorial y fiscal de largo plazo. Leer lo relativo al excedente salitrero y su captación pública.
- Reinhart, C. M., Rogoff, K. S. (2010). *Growth in a time of debt*. American Economic Review. — Origen de la discusión sobre el umbral de 90 %. Leer junto con la réplica que sigue.
- Herndon, T., Ash, M., Pollin, R. (2014). *Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff*. Cambridge Journal of Economics. — Reexamen de datos y métodos. Atender a qué parte del resultado sobrevive.
- Centeno, M. A. (2002). *Blood and Debt: War and the Nation-State in Latin America*. Pennsylvania State University Press. — Hipótesis comparada sobre guerra, deuda y capacidad. Leer el capítulo fiscal.
- Cariola, C., Sunkel, O. (1982). *Un siglo de historia económica de Chile, 1830-1930: dos ensayos y una bibliografía*. Ediciones Cultura Hispánica. — Contexto de la dependencia fiscal salitrera. Leer en paralelo con Mamalakis.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C034 · Producción, recursos y comercio](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C036 · Crisis y ciclos económicos →](../B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
