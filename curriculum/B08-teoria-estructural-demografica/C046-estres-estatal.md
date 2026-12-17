<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C045 · Sobreproducción de élites](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C047 · Índices compuestos y sensibilidad →](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
<!-- /nav -->

# C046 · Estrés estatal

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la relación entre crisis fiscales graves y vulnerabilidad política está bien documentada en la Europa moderna, pero su origen demográfico y la medición del componente de legitimidad son bastante menos firmes.

![Árbol de decisión para diagnosticar el estrés estatal: insolvencia, bloqueo político o iliquidez, con el remedio de cada una.](../../assets/diagramas/clases/C046.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cuándo un Estado está en problemas de plata, que es más complicado que mirar cuánto debe. La clase parte de un enigma: Gran Bretaña debía más que Francia y fue la monarquía francesa la que cayó. Te enseña a distinguir entre no poder pagar nunca, no poder pagar hoy y no conseguir permiso para cobrar.
>
> **Piénsalo así.** Tres personas no llegan a fin de mes. Una debe más de lo que ganará en su vida. Otra tiene un buen sueldo que le depositan recién en dos semanas. La tercera tiene la plata en una cuenta compartida y su socio se niega a firmar. El síntoma es el mismo y el remedio es totalmente distinto.
>
> **Al terminar vas a poder** diagnosticar el estrés fiscal de un Estado histórico y argumentar si su problema es de insolvencia, de liquidez o de bloqueo político.
<!-- /intro -->

## 🏛️ Caso de apertura

El 20 de agosto de 1786, Charles-Alexandre de Calonne, controlador general de finanzas, entregó a Luis XVI un plan de reforma cuyo diagnóstico era alarmante. El déficit ordinario rondaba los cien millones de libras sobre ingresos del orden de cuatrocientos cincuenta a quinientos millones, una parte sustancial de la recaudación futura estaba ya anticipada y expiraban impuestos extraordinarios. Su remedio incluía un impuesto territorial general, sin las exenciones habituales de los privilegiados, asambleas provinciales y otras medidas. Para darle autoridad propuso someterlo a una Asamblea de Notables, que se reunió en febrero de 1787.

Los notables no aceptaron. Cuestionaron las cuentas, atacaron al ministro, que fue destituido, y empujaron el problema hacia instancias cada vez más amplias. Su sucesor, Loménie de Brienne, chocó con los parlamentos. En agosto de 1788 la Corona, sin poder colocar más crédito en condiciones aceptables, suspendió parte de sus pagos y confirmó la convocatoria de los Estados Generales para 1789.

Compárese con Gran Bretaña en los mismos años. Había perdido la guerra americana que Francia ayudó a ganar y salió de ella con una deuda de [unos 240 millones de libras esterlinas](https://en.wikipedia.org/wiki/History_of_the_English_fiscal_system), una magnitud que, con la gran imprecisión de las estimaciones del producto para esos años, era del orden del producto anual del país o superior. Pagó. El gobierno de William Pitt reorganizó impuestos, mantuvo el servicio de la deuda y conservó el acceso a crédito a tasas moderadas. John Brewer llamó «Estado fiscal-militar» a la máquina que lo hacía posible: una administración de impuestos indirectos profesional y extensa, un Parlamento que autorizaba y garantizaba la recaudación y un mercado de deuda que confiaba en ambos (Brewer, 1989).

Inglaterra había vivido antes su propia versión del bloqueo. En 1640, Carlos I poseía una economía capaz de pagar mucho más impuesto del que él podía cobrar, como demostrarían pocos años después tanto el Parlamento en guerra como los regímenes posteriores. Lo que no tenía era un procedimiento aceptado para cobrarlo sin conceder poder político.

Así pues, antes de leer el desarrollo, intenta clasificar tres situaciones: la Inglaterra de 1640, la Gran Bretaña de 1784 y la Francia de 1788. Para cada una decide si el problema principal era de insolvencia, de liquidez o de consentimiento, y escribe qué documento te haría cambiar de opinión.

## 🎯 Propósito

Tu clasificación de las tres situaciones, la Inglaterra de 1640, la Gran Bretaña de 1784 y la Francia de 1788, habrá chocado con un hecho incómodo: en 1788 la deuda pública británica era, en proporción al tamaño de la economía, bastante mayor que la francesa, y un año después fue la monarquía francesa la que se deshizo. Cualquier indicador de estrés estatal que se quede en la razón entre deuda y producto se equivoca en el caso más famoso de la disciplina, y por eso ese caso es un buen lugar para aprender.

El tercer componente de la teoría estructural-demográfica es la pérdida de capacidad del Estado para financiar lo que necesita para sostenerse: coerción, patronazgo, guerra, administración y, en alguna medida, abasto y socorro. La literatura lo abrevia SFD, por *state fiscal distress*, y en sus formulaciones habituales combina una medida de carga financiera con otra de confianza o legitimidad.

Lo que vas a aprender es a diagnosticar el estrés fiscal de un Estado histórico con unas pocas magnitudes y a distinguir tres situaciones que pueden mostrar el mismo déficit. Un Estado insolvente no puede pagar sus obligaciones en ningún escenario razonable y necesita reducirlas. Uno ilíquido podría pagarlas con el tiempo, pero hoy no tiene caja, y necesita crédito puente. Uno bloqueado políticamente tiene una economía capaz de pagar y carece del consentimiento para cobrar. No es una distinción escolástica: cada una pide remedios distintos y conduce a conflictos distintos.

Trabajaremos con la aritmética de la deuda, con la comparación anglo-francesa que organiza el bloque y con una pregunta que la teoría no siempre enfrenta de frente: cuánto del estrés viene de la presión demográfica interna y cuánto de la guerra. [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md) estudió la fragilidad fiscal desde la economía histórica, sobre todo en [C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md) y [C081](../B06-economia-historica-y-fragilidad-fiscal/C081-dinero-credito-y-defaults-soberanos-en-la-larga-duracion.md); aquí la integramos en el mecanismo de [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular** servicio de la deuda sobre ingresos, deuda sobre ingresos y la dinámica de la razón deuda-producto a partir de tasa de interés, crecimiento y saldo primario.
2. **Distinguir** insolvencia, iliquidez y bloqueo del consentimiento con evidencia documental.
3. **Explicar** por qué Gran Bretaña pudo sostener más deuda que Francia en el siglo XVIII.
4. **Construir** un indicador de estrés fiscal con un término de carga y uno de confianza, y criticar ambos.
5. **Simular** la sensibilidad de dos Estados con igual deuda a un mismo choque de tasas.
6. **Evaluar** explicaciones bélicas, institucionales y demográficas de una crisis fiscal concreta.

**Prerrequisitos:** [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md); fragilidad fiscal y deuda ([C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md)); Estado, instituciones y capacidad ([C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)). Son útiles magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)) y legitimidad, confianza y cohesión ([C038](../B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md)).

## 🧩 Conceptos clave

**Carga de la deuda.** Es cuánto pesan las obligaciones financieras frente a lo que el Estado puede pagar. Piensa en una familia: no importa solo cuánto debe, sino qué parte de su sueldo se va cada mes en cuotas. Se mide con dos razones que se complementan: el servicio anual de la deuda (lo que se paga por intereses y amortización) sobre los ingresos ordinarios, y el saldo de la deuda sobre esos mismos ingresos. La deuda sobre PIB, en cambio, informa sobre la base económica y puede no decir nada del problema inmediato de un tesoro que solo logra recaudar el 8 % de ese PIB.

**Iliquidez.** Es no tener cómo pagar *hoy* aunque a la larga sí se podría. Es la situación de quien tiene una casa valiosa y no le alcanza para la cuota de este mes. Se reconoce cuando los vencimientos de corto plazo superan la caja más el crédito accesible en ese periodo, y, al mismo tiempo, los ingresos futuros bastarían bajo supuestos razonables de crecimiento. Se confunde con la insolvencia, que es otra cosa: un Estado cuyo servicio de la deuda supera de forma permanente lo que podría recaudar incluso con consentimiento pleno no está ilíquido, está insolvente.

**Bloqueo del consentimiento.** Es cuando el Estado podría recaudar más y no puede porque quienes deben autorizar los impuestos, o pueden obstruirlos, no están de acuerdo. Es como una comunidad de copropietarios que necesita arreglar el techo y no logra reunir los votos para subir los gastos comunes. Se reconoce por una brecha entre lo que se recauda y lo que razonablemente se podría recaudar, junto con intentos de reforma documentados y derrotados por actores identificables. No es lo mismo que recaudar poco por debilidad: una sociedad devastada por una epidemia puede aportar poco sin que nadie obstruya nada.

**Legitimidad fiscal.** Es cuánto aceptan contribuyentes y acreedores la manera en que el Estado obtiene y gasta el dinero. Es difícil de observar directamente, y se la rastrea por huellas: evasión, resistencia fiscal registrada, primas de riesgo en el crédito (el sobreprecio que piden los prestamistas para arriesgarse) o quejas sistemáticas en fuentes representativas. Una advertencia: que no haya protesta contra un impuesto pequeño y mal cobrado no significa que la legitimidad sea alta; puede que no valga la pena protestar.

**Saldo primario.** Es lo que le queda al Estado después de pagar sus gastos corrientes, sin contar los intereses de la deuda: ingresos ordinarios menos gasto excluido el servicio de intereses. Sirve para ver si el Estado, antes de pagarle a los acreedores, genera un excedente que pueda destinarse a ellos. Un superávit conseguido vendiendo tierras de la Corona no cuenta como superávit primario sostenible, porque agota el activo que lo producía.

**Expediente.** Es un recurso de emergencia que consigue dinero ahora a costa de ingresos, reputación o capacidad en el futuro: vender cargos, entregar monopolios, adelantar recaudaciones, alterar la moneda o cobrar impuestos de legalidad discutida. Es como pagar una deuda con otra tarjeta. Lo que lo distingue del endeudamiento ordinario es que gasta el dinero de mañana sin el consentimiento amplio que respalda la recaudación regular. Un impuesto nuevo aprobado por el procedimiento reconocido, y destinado a servir deuda de largo plazo, no es un expediente, aunque sea impopular.

## 📖 Desarrollo

### Origen intelectual: el Estado como organización que debe pagarse

La idea de que los Estados se forman y se rompen alrededor del problema de financiar la guerra es un eje de la sociología histórica. Charles Tilly lo condensó en la relación entre coerción y capital: los gobernantes europeos necesitaron recursos para competir militarmente y las maneras de obtenerlos modelaron tipos distintos de Estado (Tilly, 1990). Skocpol situó la crisis fiscal inducida por la competencia internacional en el origen de la revolución francesa, con una clase dominante capaz de bloquear la respuesta (Skocpol, 1979). Y la historia institucional inglesa produjo una de las tesis más discutidas de la economía política: North y Weingast argumentaron que los arreglos posteriores a 1688 hicieron creíble el compromiso de la Corona con sus acreedores y con ello abarataron el crédito (North y Weingast, 1989).

Goldstone incorpora esa tradición y le añade un motor propio. En su versión, el estrés estatal tiene una raíz demográfica: el crecimiento de la población impulsa la inflación; la inflación eleva los costos del Estado más deprisa que unos ingresos rígidos; la expansión de las élites eleva la demanda de patronazgo; y el deterioro popular estrecha el margen para nuevos impuestos (Goldstone, 1991). La guerra es entonces un acelerador que golpea a un Estado ya debilitado. Esa jerarquía causal, con la demografía antes que la guerra, es la aportación específica y también el punto más discutible.

### Mecanismo: la espiral de los expedientes

El proceso tiene una forma reconocible. Aparece una brecha entre gasto e ingreso. El gobierno intenta primero cerrarla con los instrumentos que no requieren consentimiento amplio: préstamos, anticipos, ventas, derechos antiguos reinterpretados. Cada uno resuelve el presente y empeora algo del futuro. Los préstamos elevan el servicio; las ventas reducen el patrimonio; los anticipos comprometen la recaudación de años venideros; los impuestos de legalidad dudosa consumen legitimidad. Cuando los expedientes se agotan, el gobierno debe acudir a quienes pueden autorizar ingresos ordinarios, y lo hace desde una posición de debilidad que esos actores conocen.

```mermaid
flowchart TD
    A["Inflación, guerra o patronazgo"] --> B["Brecha entre gasto e ingreso"]
    B --> C["Expedientes sin consentimiento amplio"]
    C --> D["Más servicio de deuda"]
    C --> E["Menos patrimonio y menos ingreso futuro"]
    C --> F["Menos legitimidad fiscal"]
    D --> B
    E --> B
    D --> G["Acreedores exigen mayor tasa"]
    G --> D
    F --> H{"¿Se pide consentimiento?"}
    G --> H
    H -->|"Las élites cooperan"| I["Reforma e ingresos nuevos"]
    H -->|"Las élites bloquean y exigen poder"| J["Crisis constitucional"]
    J --> K["Menor capacidad coercitiva"]
    I --> L["El estrés disminuye"]
```

Sigue el diagrama desde arriba: algo abre una brecha entre lo que se gasta y lo que se cobra; el gobierno la tapa con expedientes; cada expediente agrava la brecha o la desconfianza; y al final hay que pedir consentimiento, con dos desenlaces posibles. El diagrama contiene dos bucles de refuerzo, el del servicio de la deuda y el de la tasa exigida por los acreedores, y un nodo de bifurcación. Ese nodo conecta el componente fiscal con el de élites de [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md). Con élites relativamente unidas, la petición de consentimiento puede terminar en reforma. Con élites fracturadas, la misma petición abre una disputa sobre quién gobierna. La interacción multiplicativa propuesta en [C043](../B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md) encuentra aquí su justificación más clara.

Falta un eslabón: la coerción. Un Estado que puede pagar a su ejército sobrevive a mucha impopularidad. Cuando la tropa no cobra o duda de a quién obedecer, el costo de desafiar al gobierno cae de golpe. Parte de lo que distingue una crisis fiscal grave de una revolución ocurre en ese punto.

### Medición: la aritmética y sus fuentes

La herramienta básica para pensar la carga es la ecuación de acumulación de la deuda. Si $d_t$ es la deuda sobre producto, $r$ la tasa de interés nominal media, $g$ el crecimiento nominal del producto y $s_t$ el saldo primario sobre producto:

$$
d_{t+1}=\frac{1+r}{1+g}\,d_t-s_t.
$$

De ella sale el saldo primario que estabiliza la razón de deuda:

$$
s^*=\frac{r-g}{1+g}\,d.
$$

La lectura es inmediata. Si la tasa supera al crecimiento, hace falta un superávit proporcional a la deuda solo para que la razón no suba. Dos puntos adicionales de interés sobre una deuda grande pueden exigir un esfuerzo fiscal que ningún acuerdo político disponible entregue.

Una aclaración sobre qué dividir entre qué. Para un Estado moderno temprano el denominador relevante suele ser el ingreso fiscal, porque el producto era desconocido para los contemporáneos y la capacidad de extraer fracciones de él era precisamente lo disputado. La razón entre servicio de la deuda (lo que se paga al año por intereses y devolución del capital) e ingresos es por eso el indicador más informativo. Hacia 1788 el servicio de la deuda absorbía aproximadamente la mitad del gasto de la monarquía francesa, con diferencias entre reconstrucciones según qué se cuente. El servicio británico después de 1783 representaba también una fracción muy alta, del orden de la mitad o más del gasto en tiempo de paz. **Las dos cifras eran comparables; la diferencia estaba en la capacidad de elevar ingresos y en el precio al que se renovaba el crédito.** François Velde y Thomas Sargent han analizado la situación fiscal francesa en esos términos, incluyendo la credibilidad y las opciones de repudio (declarar que la deuda no se pagará), inflación y reforma (Sargent y Velde, 1995), y Eugene White estudió la economía política de esas finanzas entre 1770 y 1815 (White, 1995).

Para el componente de legitimidad las opciones son peores. Se han usado primas de riesgo, resistencia fiscal registrada, frecuencia de conflictos con asambleas y, en aplicaciones contemporáneas, encuestas de confianza en el gobierno. Cada una mide algo distinto: la prima de riesgo recoge la opinión de acreedores, la resistencia fiscal la de contribuyentes con capacidad de resistir y el conflicto parlamentario la de élites representadas. Un índice que las promedie debe decir qué teoría justifica la mezcla. [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md) vuelve sobre esto.

Las fuentes tienen trampas propias. Los presupuestos del Antiguo Régimen no eran cuentas consolidadas; había cajas múltiples, gastos asignados en origen y recaudadores que eran a la vez prestamistas. Cifras de déficit producidas por un ministro que quiere una reforma, o por un adversario que quiere su caída, son documentos políticos.

### Variantes: tres Estados estresados

**El Estado rígido.** Sus ingresos están fijados en términos nominales o por costumbre, y la inflación lo empobrece. Es el caso más próximo al mecanismo demográfico original y describe aspectos importantes de la Corona inglesa antes de 1640, cuyas rentas tradicionales perdieron valor durante el largo alza de precios. Michael Braddick ha mostrado, sin embargo, que la formación estatal inglesa dependió de una densa red de cargos locales y que la capacidad fiscal se transformó enormemente en las décadas centrales del siglo XVII, lo que matiza la imagen de un Estado simplemente débil (Braddick, 2000).

**El Estado privilegiado.** Su economía puede pagar, pero la distribución de exenciones protege a quienes tienen más capacidad de hacerlo y más capacidad de obstruir. Es la imagen clásica de Francia. Michael Kwass ha complicado esa imagen mostrando que la monarquía sí había logrado gravar a los privilegiados con impuestos universales en el siglo XVIII, y que precisamente la experiencia de ser gravados contribuyó a politizarlos en un lenguaje de representación y derechos (Kwass, 2000). El matiz es teóricamente relevante: el estrés de legitimidad puede *aumentar* porque la capacidad fiscal aumentó.

**El Estado dependiente.** Sus ingresos provienen en gran parte de una fuente cuyo valor se determina fuera: plata americana, aduanas, un producto de exportación. Puede pasar de la holgura a la crisis sin ningún cambio demográfico interno. Esta variante es central para América Latina y es la que más tensiona la raíz endógena de la teoría.

### Frontera: guerra, instituciones o población

La pregunta abierta más importante es la de la causa del estrés. Hay tres candidatas.

La **guerra** tiene a su favor una regularidad poderosa: los grandes saltos de la deuda pública moderna temprana coinciden con conflictos armados. Francia en 1788 cargaba con la guerra de los Siete Años y la americana; Carlos I se quebró con las guerras de los obispos. Desde esta posición, la demografía es un factor de fondo de segundo orden.

Las **instituciones** tienen a su favor la comparación transversal: ante guerras comparables, los Estados difirieron en su capacidad de financiarlas. Mark Dincecco, con datos de varios países europeos, argumenta que la combinación de centralización fiscal y gobierno limitado se asocia con mayor recaudación y menor riesgo crediticio (Dincecco, 2011). Desde esta posición, el estrés es sobre todo un síntoma de arreglos políticos.

La **población** tiene a su favor el calendario de largo plazo: los periodos de presión de precios sostenida, el largo siglo XVI y la segunda mitad del XVIII, coinciden con dificultades fiscales y políticas en muchos Estados a la vez. Desde esta posición, guerra e instituciones explican quién cae y la demografía explica por qué tantos están frágiles al mismo tiempo.

Un diseño capaz de arbitrar necesita variación independiente en las tres: Estados con presión demográfica parecida y distinta exposición bélica, o choques de precios de origen no demográfico, como la llegada de metales. La inflación del siglo XVI es un recordatorio incómodo, porque tuvo un componente monetario además del demográfico, y atribuirla entera a la población regala a la teoría parte de lo que debe demostrar.

## 🧮 Ejemplo trabajado

![Gráfico de mariposa: dos coronas ficticias con 80 % de deuda sobre producto difieren en intereses sobre ingresos (20 % y 53 %) y en vencimientos (25 % y 222 %).](../../assets/diagramas/clases/C046-ejemplo.svg)

Dos coronas **ficticias**, Albión Sintética y Galia Sintética, tienen economías del mismo tamaño, 1.000 unidades, y la misma deuda, 800 unidades. Todas las cifras son inventadas y están elegidas para aislar tres diferencias: recaudación, tasa de interés y estructura de vencimientos.

| Magnitud (ficticia) | Albión | Galia |
|---|---|---|
| Ingreso fiscal anual | 160 | 90 |
| Tasa media sobre la deuda | 4 % | 6 % |
| Fracción que vence cada año | 5 % | 25 % |
| Crecimiento nominal del producto | 2 % | 2 % |
| Gasto primario | 120 | 55 |

**Paso 1. La razón que no discrimina.** Deuda sobre producto es $800/1000=80$ % en ambas. Quien mirara solo esto declararía dos Estados igualmente estresados.

**Paso 2. Carga sobre ingresos.** Los intereses son 32 en Albión y 48 en Galia. Sobre ingresos:

$$
\frac{32}{160}=20\,\%,\qquad \frac{48}{90}\approx53\,\%.
$$

Galia dedica a intereses más de la mitad de lo que recauda.

**Paso 3. Solvencia.** El saldo primario de Albión es $160-120=40$, un 4 % del producto. El de Galia es $90-55=35$, un 3,5 %. El superávit que estabiliza la razón de deuda es

$$
s^*_{A}=\frac{0{,}04-0{,}02}{1{,}02}\times0{,}80\approx1{,}57\,\%,\qquad s^*_{G}=\frac{0{,}06-0{,}02}{1{,}02}\times0{,}80\approx3{,}14\,\%.
$$

Ambas superan su umbral: Albión con 2,4 puntos de holgura y Galia con apenas 0,4. **En este año, ninguna es insolvente en el sentido de la razón de deuda.**

**Paso 4. Liquidez.** Galia debe refinanciar $0{,}25\times800=200$ unidades este año, más de dos veces su ingreso fiscal. Albión debe refinanciar 40, la cuarta parte del suyo. Si los acreedores se niegan a renovar durante doce meses, Albión puede cubrir su vencimiento con el superávit primario menos intereses ya pagados y algún ajuste; Galia necesita 200 que no existen en ninguna caja. Galia es solvente sobre el papel y extremadamente vulnerable a una pérdida de confianza.

**Paso 5. El choque.** Supongamos que una derrota eleva cuatro puntos la tasa exigida, aplicable solo a la deuda que se renueva. En Albión, el costo adicional del primer año es $40\times0{,}04=1{,}6$ unidades, un 1 % de su ingreso. En Galia, $200\times0{,}04=8$ unidades, casi un 9 % del suyo. Al cabo de cuatro años Galia ha renovado toda su deuda, su tasa media es 10 % y sus intereses son 80: el 89 % de su ingreso fiscal actual. Su nuevo superávit estabilizador sería $(0{,}08/1{,}02)\times0{,}80\approx6{,}3$ % del producto, es decir unas 63 unidades, frente a las 35 que genera. **La iliquidez, a través de la tasa, se ha convertido en insolvencia.**

**Paso 6. El consentimiento.** ¿Puede Galia recaudar 28 unidades más? Son apenas 2,8 % de su producto, y Albión recauda 16 % de una economía igual. La restricción económica no parece vinculante. Si los cuerpos que deben autorizar el impuesto exigen a cambio control sobre el gasto, el problema final de Galia es constitucional.

**Paso 7. Redactar.** «Con igual deuda sobre producto, Galia Sintética presenta una carga de intereses sobre ingresos 2,6 veces mayor y una exposición de refinanciación cinco veces mayor. Un choque de cuatro puntos en la tasa la vuelve insolvente a política fiscal constante en unos cuatro años. La brecha podría cerrarse con menos de tres puntos de producto en recaudación adicional, por lo que el diagnóstico principal es de bloqueo del consentimiento con vulnerabilidad de liquidez». La frase nombra los tres mecanismos y los ordena.

## 💻 Práctica en código

El programa extiende el paso 5. Simula diez años para los dos Estados ficticios, dejando que la deuda que vence cada año se renueve a la tasa nueva, y compara tres tamaños de choque. Reporta la razón de intereses sobre ingresos en el año 1, en el 5 y en el 10, además de la razón final de deuda sobre producto. Es un **modelo didáctico**, sin respuesta endógena de la política fiscal.

```python
def simular(ingreso, gasto, tasa, vence, choque, anos=10, g=0.02):
    pib, deuda, tasa_media = 1000.0, 800.0, tasa
    salida = {}
    for t in range(1, anos + 1):
        tasa_media = (1 - vence) * tasa_media + vence * (tasa + choque)
        intereses = tasa_media * deuda
        rec = ingreso * (1 + g) ** (t - 1)
        gto = gasto * (1 + g) ** (t - 1)
        salida[t] = 100 * intereses / rec
        deuda = max(0.0, deuda + intereses - (rec - gto))
        pib *= 1 + g
    return salida, 100 * deuda / pib

estados = {"Albion": (160, 120, 0.04, 0.05),
           "Galia":  (90,  55,  0.06, 0.25)}
print("estado  choque  int/ing_a1  int/ing_a5  int/ing_a10  deuda/pib_a10")
for nombre, pars in estados.items():
    for choque in (0.00, 0.02, 0.04):
        s, d = simular(*pars, choque)
        print(f"{nombre:7s}  {choque:4.2f}   {s[1]:7.0f} %   {s[5]:7.0f} %"
              f"   {s[10]:7.0f} %    {d:8.0f} %")
```

Compara primero las filas sin choque: la razón de deuda de Albión desciende con claridad y la de Galia se mueve mucho menos. Compara después las filas con choque de cuatro puntos. En Albión, el deterioro es gradual, porque solo una vigésima parte de la deuda se reprecia cada año. En Galia, la razón de intereses sobre ingresos escala en pocos años y la deuda sobre producto termina en un nivel muy superior al inicial.

Dos ejercicios de extensión. Primero, cambia solo la estructura de vencimientos de Galia a 5 % y observa cuánto del desastre se debía al plazo corto. Segundo, añade una regla de reforma: en el año 4 el ingreso fiscal salta un 30 %. Busca el último año en que esa reforma todavía devuelve la deuda sobre producto a menos de 90 % en el año 10. Ese año es una manera de cuantificar el costo del bloqueo político.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos cosas que se pueden afirmar con mucha confianza. La primera es que las crisis de 1640 en Inglaterra y de 1787-1789 en Francia fueron precedidas por problemas fiscales que obligaron a la Corona a solicitar consentimiento, y que esa solicitud abrió el proceso político que terminó en ruptura. La secuencia está documentada y la aceptan historiadores de orientaciones muy distintas. La segunda es que el nivel de deuda por sí solo ordena mal los casos: la comparación anglo-francesa del siglo XVIII basta para mostrarlo, y la historia larga de los impagos soberanos enseña que hay Estados que dejan de pagar con deudas moderadas y otros que sostienen deudas enormes.

Con menos firmeza, pero con respaldo importante, la credibilidad institucional explica parte de la diferencia de costos de financiamiento. La tesis de North y Weingast (1989) ha recibido críticas serias sobre el calendario y sobre el peso relativo de la capacidad administrativa, y la línea de Brewer (1989) sugiere que, sin una maquinaria recaudadora eficaz, la credibilidad formal habría valido poco.

Lo discutido es sobre todo el origen del estrés. Que la inflación asociada al crecimiento de la población erosionara ingresos rígidos es plausible para la Inglaterra de los primeros Estuardo. Que ese canal domine sobre la guerra y sobre la inflación de origen monetario está lejos de haberse demostrado, y la objeción bélico-institucional, en su versión fuerte, dice que se puede predecir qué monarquías quebraron conociendo sus guerras y sus reglas de consentimiento, sin consultar ninguna serie de población. Se discute también cómo medir la legitimidad. Con frecuencia se infiere de la propia resistencia que se quiere explicar, lo que produce circularidad: un término de desconfianza que sube porque hubo conflicto no puede usarse después para explicar ese conflicto.

Y hay cosas que no se pueden decir. No existe un umbral universal de deuda o de servicio a partir del cual un Estado colapsa. Tampoco se sigue que la austeridad reduzca el estrés estructural, porque comprimir el gasto puede elevar el potencial de movilización popular de [C044](../B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md) o expulsar clientelas de élite. Y el impago no equivale a la ruptura política: la monarquía hispánica suspendió pagos repetidas veces entre mediados del siglo XVI y mediados del XVII y siguió existiendo.

## 🌎 Desde Chile y América Latina

El Estado dependiente tiene en Chile un caso de manual. Tras la guerra del Pacífico, los derechos de exportación sobre el salitre llegaron a aportar [aproximadamente la mitad de los ingresos fiscales](https://es.wikipedia.org/wiki/Historia_económica_de_Chile) en años típicos, lo que permitió financiar ferrocarriles, educación y burocracia con una tributación interna liviana, y ató esa expansión a un precio internacional. El desplome del mercado tras la Primera Guerra Mundial y, de manera terminal, la Gran Depresión quebraron el arreglo. Chile [anunció la suspensión del servicio de su deuda externa en julio de 1931](https://es.wikipedia.org/wiki/Pedro_Blanquier), el gobierno de Ibáñez cayó en julio de ese año y siguió un periodo de gobiernos de muy corta duración. Carlos Marichal sitúa ese episodio dentro de los ciclos latinoamericanos de endeudamiento e impago (Marichal, 1989); el caso conductor de [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md) lo desarrolla.

Aplicado con la aritmética de esta clase, el caso enseña que el numerador puede permanecer quieto mientras el denominador se derrumba. La razón de servicio sobre ingresos explotó sobre todo porque los ingresos cayeron. Ninguna presión demográfica interna es necesaria para explicar ese salto, y un SFD construido para Chile en 1931 que se presente como confirmación de la TED debe declarar qué fracción corresponde al choque externo.

La comparación regional añade el factor bélico por contraste. Miguel Ángel Centeno argumenta que en América Latina las guerras del siglo XIX tendieron a financiarse con deuda, aduanas y rentas de recursos, sin construir la capacidad de tributación interna que la tesis de Tilly asocia a la guerra europea (Centeno, 2002). Si es así, los Estados de la región habrían llegado al siglo XX con una vulnerabilidad particular: capacidad de gasto sin capacidad equivalente de obtener consentimiento fiscal. Esa es una hipótesis contrastable con series de composición tributaria, y sugiere que el componente de bloqueo del consentimiento debe medirse en la región por la dificultad de crear impuestos directos, algo visible en la historia del impuesto a la renta chileno desde la década de 1920.

## 🛠️ Taller y ejercicios

**Taller: memorándum al ministro.** Ponte en el papel de asesora o asesor de un ministro de Hacienda, en un país latinoamericano y un año elegidos entre tres opciones: Chile 1930, México 1861 o Perú 1875. Con literatura secundaria, escribe dos páginas con: estimación aproximada de ingresos, servicio y vencimientos, con fuente para cada cifra o la marca «no disponible»; diagnóstico entre insolvencia, iliquidez y bloqueo, ordenados; dos medidas posibles y el actor que vetaría cada una; y un recuadro final titulado «Qué diría el diagnóstico rival». No uses información posterior al año elegido en el cuerpo del memorándum; puede ir en un apéndice de evaluación. Si lo haces con otras personas, que una defienda el diagnóstico y otra el del rival.

**Ejercicio 1 (básico).** Un Estado recauda 250, paga 75 en intereses y tiene deuda de 1.250. Calcula servicio de intereses sobre ingresos, deuda sobre ingresos y tasa media.

<details>
<summary>Solución</summary>

Intereses sobre ingresos: $75/250=30$ %. Deuda sobre ingresos: $1250/250=5$, es decir cinco años de recaudación. Tasa media: $75/1250=6$ %. Sin conocer vencimientos no puede decirse nada sobre liquidez.

</details>

**Ejercicio 2 (básico-intermedio).** Clasifica: (a) un rey tiene rentas futuras suficientes y debe pagar a la tropa en tres semanas; (b) una asamblea ofrece duplicar los impuestos a cambio de nombrar a los ministros y el rey se niega; (c) los intereses equivalen al 130 % de la recaudación máxima históricamente alcanzada.

<details>
<summary>Solución</summary>

(a) Iliquidez. (b) Bloqueo del consentimiento: la capacidad existe y la disputa es sobre el precio político. (c) Insolvencia, con la reserva de que la recaudación máxima histórica es una estimación de la capacidad y puede subestimarla.

</details>

**Ejercicio 3 (intermedio).** Con $d=1{,}2$, $r=5$ % y $g=1$ %, calcula el superávit primario estabilizador. Repite con $g=4$ % y comenta.

<details>
<summary>Solución</summary>

Con $g=1$ %: $s^*=(0{,}04/1{,}01)\times1{,}2\approx4{,}75$ % del producto. Con $g=4$ %: $s^*=(0{,}01/1{,}04)\times1{,}2\approx1{,}15$ % del producto. Tres puntos de crecimiento reducen el esfuerzo requerido a la cuarta parte. El mismo Estado, con la misma deuda y tasa, puede parecer condenado o manejable según la coyuntura de crecimiento.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un artículo construye un SFD como deuda sobre ingresos multiplicada por un índice de desconfianza, y codifica la desconfianza contando motines antifiscales. Luego muestra que el SFD predice episodios de violencia política en el mismo año. Explica el problema y propone dos correcciones.

<details>
<summary>Solución</summary>

El predictor contiene el resultado, porque los motines antifiscales son violencia política; la asociación es en parte definicional. Primera corrección: excluir del índice todo evento que pueda contarse en la variable dependiente y usar una medida de desconfianza de otra fuente, como la prima de la deuda. Segunda: rezagar el índice de modo que se construya solo con información anterior al año del resultado, y evaluar su capacidad predictiva frente a un modelo que use únicamente la violencia pasada.

</details>

**Ejercicio 5 (avanzado).** Diseña una comparación que permita distinguir la explicación bélica de la demográfica para crisis fiscales europeas entre 1550 y 1800. Indica unidad, variables, variación que explotarías y un resultado desfavorable para cada teoría.

<details>
<summary>Solución</summary>

Unidad: Estado-década. Resultado: inicio de crisis fiscal con regla externa (suspensión de pagos o expediente mayor definido). Variables: años de guerra entre grandes potencias y participación en ellas; crecimiento de población y de precios de alimentos en la década previa. Variación: Estados con presión de precios similar y distinta participación bélica, y décadas de guerra con y sin presión demográfica. Desfavorable para la explicación demográfica: que, condicional a la guerra, la presión de precios no eleve la tasa de crisis. Desfavorable para la bélica: que Estados en paz bajo presión alta presenten crisis a tasas comparables a los beligerantes. Amenaza: la participación en guerras puede ser endógena a la presión interna, de modo que convendría usar guerras iniciadas por terceros.

</details>

## ⚠️ Errores frecuentes

**Usar deuda sobre PIB como sinónimo de estrés.** Para un tesoro, lo que aprieta es la relación entre obligaciones que vencen y lo que puede cobrar o pedir prestado.

**Confundir pobreza del Estado con pobreza del país.** Una monarquía puede estar quebrada en una economía en crecimiento. La Francia de la década de 1780 es el ejemplo estándar.

**Leer cifras de déficit como datos neutrales.** Muchas fueron producidas en medio de luchas políticas. Hay que decir quién hizo la cuenta, cuándo y para qué.

**Medir legitimidad con el conflicto posterior.** Es la vía más corta hacia un índice que explica revoluciones por definición.

**Atribuir a la demografía toda la inflación.** Envilecimientos monetarios, flujos de metales y emisión de papel también mueven precios. El canal demográfico debe estimarse descontándolos.

**Suponer que el ajuste baja la tensión total.** Cerrar el déficit puede trasladar el estrés desde el componente fiscal hacia el popular o el de élites. La evaluación debe hacerse sobre los tres.

## ✅ Autoevaluación y rúbrica

Imagina que debes explicarle a un ministro por qué mirar solo la deuda sobre producto lo llevaría a decidir mal. Antes de redactarlo, responde estas preguntas sin mirar la clase:

1. ¿Por qué Gran Bretaña pudo sostener en la década de 1780 una deuda proporcionalmente mayor que la francesa?
2. ¿De qué manera puede una crisis de liquidez convertirse en una de solvencia?
3. ¿Qué evidencia distingue un Estado incapaz de recaudar de uno impedido de hacerlo?
4. ¿Por qué el hallazgo de Kwass complica la imagen del Estado privilegiado?
5. Vuelve a tu clasificación inicial de 1640, 1784 y 1788. ¿Cuál cambiarías?
6. ¿Qué fracción de la crisis chilena de 1931 atribuirías a dinámica interna y con qué método intentarías estimarla?

El memorándum se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Cifras y fuentes | 25 % | Cifras sin origen | Fuente por cifra y vacíos declarados | Contrasta dos reconstrucciones |
| Diagnóstico | 30 % | «Crisis fiscal» genérica | Distingue y ordena los tres tipos | Muestra qué dato cambiaría el orden |
| Economía política | 25 % | Medidas sin actores | Veto identificado por medida | Explica qué pediría el actor a cambio |
| Disciplina temporal | 20 % | Usa el desenlace | Cuerpo sin información posterior | El apéndice evalúa su propio error |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Deber mucho no es, por sí solo, estar en crisis.
> - Insolvencia es no poder pagar nunca; iliquidez es no poder pagar ahora.
> - Un país puede tener con qué pagar y un gobierno sin acuerdo para cobrarlo.
> - Un Estado puede estar quebrado mientras su economía crece.
> - Arreglar la caja puede trasladar la presión a la gente o a las élites.
>
> **Si te quedas con una sola idea:** antes de decir que un Estado está quebrado, averigua si le falta plata, tiempo o permiso.
>
> 💡 **Tip:** Arma una tablita de tres columnas (plata, tiempo, permiso) y ve poniendo cada ejemplo de la clase en la suya.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — El componente fiscal dentro de la teoría. Leer la sección sobre las finanzas de los primeros Estuardo preguntando qué se atribuye a precios y qué a guerra.
- Tilly, C. (1990). *Coercion, Capital, and European States, AD 990–1990*. Basil Blackwell. — Marco general sobre guerra y extracción. Empezar por los capítulos iniciales.
- Skocpol, T. (1979). *States and Social Revolutions: A Comparative Analysis of France, Russia and China*. Cambridge University Press. — La crisis fiscal en una explicación estatista. Leer la parte francesa junto al caso de apertura.
- Brewer, J. (1989). *The Sinews of Power: War, Money and the English State, 1688–1783*. Unwin Hyman. — El Estado fiscal-militar británico. Leer lo relativo a la administración de impuestos indirectos.
- North, D. C., Weingast, B. R. (1989). *Constitutions and commitment: The evolution of institutions governing public choice in seventeenth-century England*. The Journal of Economic History. — La tesis del compromiso creíble. Leer preguntando qué predice sobre el calendario de la caída de tasas.
- Sargent, T. J., Velde, F. R. (1995). *Macroeconomic features of the French Revolution*. Journal of Political Economy. — Las opciones fiscales francesas en términos analíticos. Leer primero el planteamiento del problema presupuestario.
- White, E. N. (1995). *The French Revolution and the politics of government finance, 1770–1815*. The Journal of Economic History. — Finanzas y economía política a ambos lados de 1789. Leer lo anterior a la Revolución.
- Braddick, M. J. (2000). *State Formation in Early Modern England, c. 1550–1700*. Cambridge University Press. — Capacidad estatal inglesa más allá de la Corona. Leer la parte sobre el Estado fiscal-militar.
- Kwass, M. (2000). *Privilege and the Politics of Taxation in Eighteenth-Century France: Liberté, Égalité, Fiscalité*. Cambridge University Press. — Impuestos universales y politización. Leer con la pregunta de cómo medirías legitimidad.
- Dincecco, M. (2011). *Political Transformations and Public Finances: Europe, 1650–1913*. Cambridge University Press. — Contraste comparado de la explicación institucional. Leer el diseño antes que los resultados.
- Marichal, C. (1989). *A Century of Debt Crises in Latin America: From Independence to the Great Depression, 1820–1930*. Princeton University Press. — Ciclos de deuda en la región. Leer los capítulos finales para situar 1931.
- Centeno, M. A. (2002). *Blood and Debt: War and the Nation-State in Latin America*. Pennsylvania State University Press. — Guerra y tributación latinoamericanas. Leer el capítulo sobre impuestos.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C045 · Sobreproducción de élites](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) | [Bloque B08](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C047 · Índices compuestos y sensibilidad →](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md) |

🧪 **Práctica del bloque B08:** [Laboratorio](../../labs/B08.md) · [Notebook](../../notebooks/B08.md) · [Evaluación](../../evaluacion/B08.md)
