<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C062 · Imperios, transformaciones y resiliencia](../B11-historia-comparada-america-latina-y-chile/C062-imperios-transformaciones-y-resiliencia.md) | [Bloque B11](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C064 · Industrialización y mundo contemporáneo →](../B11-historia-comparada-america-latina-y-chile/C064-industrializacion-y-mundo-contemporaneo.md) |

🧪 **Práctica del bloque B11:** [Laboratorio](../../labs/B11.md) · [Notebook](../../notebooks/B11.md) · [Evaluación](../../evaluacion/B11.md)
<!-- /nav -->

# C063 · Sociedades medievales y modernas tempranas

> **Bloque:** [B11 · Historia comparada, América Latina y Chile](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — existen series fiscales y salariales comparadas de calidad desigual pero auditables; la interpretación de qué produjo la divergencia en capacidad fiscal sigue abierta.

![Cadena de cuatro eslabones, de la moneda del libro de cuentas a los días de trabajo, con la pregunta que amenaza cada conversión](../../assets/diagramas/clases/C063.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo comparar cuántos impuestos cobraban gobiernos de hace siglos, cuando cada uno tenía su moneda, sus precios y ningún censo confiable. El truco principal es traducir todo a días de trabajo de una persona corriente, sabiendo qué se pierde en cada paso.
>
> **Piénsalo así.** Si un amigo en otro país te dice que su arriendo cuesta mil, no sabes si es caro. Si te dice que le cuesta diez días de pega, entiendes al tiro. Aunque después tengas que preguntarle qué pega, y si además le dan almuerzo.
>
> **Al terminar vas a poder** armar la cadena de conversiones para comparar la carga fiscal de dos economías antiguas y decir cuándo una diferencia es firme y cuándo la fabricaron los supuestos.
<!-- /intro -->

## 🏛️ Caso de apertura

Hacia la década de 1780, ¿qué gobierno era fiscalmente más capaz, el británico o el otomano? La respuesta intuitiva es inmediata y probablemente correcta. El interés está en lo que hace falta para convertirla en una afirmación con número.

Kıvanç Karaman y Şevket Pamuk reconstruyeron los ingresos del gobierno central otomano entre comienzos del siglo XVI y la Primera Guerra Mundial y los situaron junto a los de Estados europeos, expresándolos en plata y en relación con salarios urbanos (Karaman y Pamuk, 2010). El resultado muestra una brecha grande entre los Estados noroccidentales y el otomano hacia el siglo XVIII, con ingresos por habitante, medidos en días de jornal de un trabajador urbano no calificado, varias veces mayores en Inglaterra o en las Provincias Unidas.

Ahora desarma la cifra. El numerador (lo que se divide) es el ingreso **que llegaba al centro**. En el sistema otomano, una parte sustantiva de lo extraído quedaba en manos de arrendatarios de impuestos, notables provinciales y titulares de diversos derechos, y parte de la provisión militar se hacía localmente. Si la pregunta es cuánto pagaba un campesino, el ingreso central la subestima; si la pregunta es cuánto podía movilizar Estambul para una guerra, la aproxima mejor. El denominador incluye una estimación de población, con márgenes amplios. Y el deflactor es un salario urbano aplicado a sociedades abrumadoramente rurales, donde la mayoría de la gente no vivía de un jornal.

Nada de esto invalida la comparación. La brecha es tan grande que sobrevive a errores considerables. Pero el mismo procedimiento aplicado a dos Estados separados por un 30 % produciría un ordenamiento sin valor. La primera destreza de esta clase es saber en cuál de las dos situaciones estás. Antes de continuar, anota: ¿qué error porcentual en la población otomana haría falta para cerrar una brecha de cinco a uno? Si tu respuesta es «ninguno plausible», ya estás razonando con sensibilidad.

## 🎯 Propósito

La brecha entre el fisco británico y el otomano era tan grande que aguantaba errores considerables. Pero la mayoría de las comparaciones interesantes no son así, y ahí empieza tu problema. Entre 1300 y 1800 aparecen por fin tesorerías, aduanas, libros de obras y cuentas de hospitales que dejan preguntar algo que para Uruk era impensable: **cuántos días de trabajo de una persona corriente se llevaba el gobierno central en un año**.

Responder suena a aritmética y es, en realidad, una cadena de decisiones. Para pasar de libras tornesas a gramos de plata tienes que conocer la ley de la moneda. Para pasar de plata a jornales tienes que creer que un albañil urbano representa a alguien. Para dividir por población necesitas un censo que no existía. Cuando la tabla llega terminada parece precisa, y esa apariencia es la que hace que un ordenamiento entre países se cite durante décadas sin que nadie revise los eslabones.

Vas a armar esa cadena con tus manos para dos economías preindustriales, arrastrar la incertidumbre hasta el final y decidir cuándo puedes decir «este gravaba más que aquel» y cuándo lo honesto es decir que no se sabe. Con eso podrás poner a prueba tres explicaciones del crecimiento fiscal (la guerra, la representación y la integración territorial) sin usar a Inglaterra como la regla con la que se mide al resto del mundo (Karaman y Pamuk, 2010).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Construir** un indicador de carga fiscal en días de salario a partir de ingreso nominal, contenido metálico, salario y población.
2. **Propagar** intervalos de incertidumbre a través de un cociente de varias magnitudes estimadas.
3. **Explicar** por qué los salarios diarios pueden engañar sobre el ingreso anual de los hogares.
4. **Contrastar** las explicaciones bélica, representativa y jurisdiccional del crecimiento de la capacidad fiscal.
5. **Distinguir** ingreso del gobierno central de extracción total, incluyendo cobro local, señorial y eclesiástico.
6. **Evaluar** comparaciones euroasiáticas e hispanoamericanas identificando supuestos eurocéntricos en las categorías.
7. **Documentar** una tabla de equivalencias reproducible.

**Prerrequisitos:** magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)), inflación y salarios reales ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)), fragilidad fiscal y deuda ([C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md)) y la discusión sobre imperios de [C062](../B11-historia-comparada-america-latina-y-chile/C062-imperios-transformaciones-y-resiliencia.md). Es útil haber visto ciclos seculares ([C082](../B08-teoria-estructural-demografica/C082-ciclos-seculares.md)).

## 🧩 Conceptos clave

**Carga fiscal en jornales.** Es una manera de contar cuánto se llevaba el gobierno que no depende del dinero de cada época: en vez de libras o ducados, expresas el ingreso público por habitante en días de trabajo de un obrero de referencia. Si en una ciudad un jornal vale 10 monedas y el gobierno recauda 50 por persona al año, la carga es de cinco jornales. Se calcula dividiendo el ingreso nominal anual por la población y por el salario diario del mismo lugar y periodo, ambos en la misma moneda. El error clásico es dividir la recaudación de todo un reino por el salario de la capital, que suele ser más alto: la carga sale artificialmente baja.

**Extracción total.** Es todo lo que los productores entregaban por obligación, sin importar quién lo cobrara: el rey, el señor local, la Iglesia o el recaudador que se quedaba con una parte. El ingreso del gobierno central es solo uno de esos canales. Para estimarla se enumeran los canales, se calcula cada uno o se marca como no estimado, y se informa el ingreso central como un componente más. Eso evita un tropiezo frecuente: si un rey absorbe derechos que antes cobraba un señor, su ingreso sube, pero los campesinos pueden no haber pagado un grano más; cambió el cobrador, no la presión.

**Deflactor.** Es la vara con que conviertes valores nominales de distintos lugares o fechas a algo comparable. Puede ser un peso de plata, el precio de una canasta de consumo o un salario, y cada elección responde a una pregunta distinta (el peso de plata te dice cuánto metal, el salario cuánto trabajo). Por eso se declara cuál se usó y se repite el análisis con al menos dos. Ignorar esto lleva a errores como comparar ingresos en gramos de plata entre 1500 y 1650 sin advertir que, en ese intervalo, la plata compraba bastante menos.

**Año laboral.** Es cuántos días pagados trabajaba realmente una persona en un año. Importa porque casi todas las series dan salario por día y la gente vive de ingresos por año. Se estima con contratos, registros de obras o comparando jornales con contratos anuales, y se entrega como rango, no como una cifra única. Si simplemente multiplicas el jornal por 250 días para todos los siglos, puedes tomar por estable un ingreso que subió porque la gente trabajaba más días, o al revés.

**Fragmentación jurisdiccional.** Es el grado en que peajes, fueros, monopolios urbanos y privilegios territoriales le impiden a un Estado aplicar las mismas reglas en todo su territorio. Imagina un monarca de título absoluto cuyas provincias tienen sus propias asambleas, aduanas interiores y exenciones: sobre el papel manda en todo, pero en la práctica cada barrera encarece comerciar y recaudar. Se reconoce contando o describiendo cuántas barreras interiores y regímenes fiscales distintos hay. Un poder concentrado en lo simbólico no mide integración.

## 📖 Desarrollo

### El punto de partida: una sacudida demográfica

La peste de mediados del siglo XIV y sus recurrencias redujeron la población de gran parte de Europa en proporciones que las estimaciones suelen situar entre un tercio y la mitad, con variación regional y debate sobre ambos extremos. Bruce Campbell ha situado ese episodio en una conjunción más amplia de cambio climático, enfermedad y desorganización comercial (Campbell, 2016). Para la pregunta fiscal, esta sacudida es interesante porque alteró a la vez la base, el precio del trabajo y el poder de negociación de quienes pagaban.

El relato clásico dice que la escasez de trabajadores elevó los salarios reales. Las series de Robert Allen muestran, en efecto, jornales reales altos en el siglo XV en muchas ciudades y una divergencia posterior entre el noroeste europeo, que los sostuvo mejor, y gran parte del resto (Allen, 2001). Pamuk discutió cómo las respuestas institucionales al shock contribuyen a explicar esa diferencia regional (Pamuk, 2007). Jane Humphries y Jacob Weisdorf introdujeron una complicación importante: para Inglaterra, los pagos a trabajadores con contratos anuales dibujan una trayectoria distinta de la de los jornales, de modo que inferir ingreso anual a partir del salario diario puede dar una historia equivocada (Humphries y Weisdorf, 2019).

La lección metodológica es general. Un deflactor es también una teoría sobre quién trabajaba cómo. Si ese supuesto cambia, cambian todos los indicadores construidos sobre él, incluida la carga fiscal en jornales.

### Primera explicación: la guerra

La tesis más influyente sostiene que la competencia militar empujó a los gobernantes a construir aparatos de extracción y de crédito. Tilly la formuló distinguiendo trayectorias intensivas en coerción, intensivas en capital y combinadas (Tilly, 1990). John Brewer mostró para Gran Bretaña un «Estado fiscal-militar» con una administración de impuestos al consumo notablemente profesional y una capacidad de endeudamiento que sostuvo guerras muy por encima de lo que el ingreso corriente permitía (Brewer, 1989).

La versión fuerte predice que mayor exposición bélica produce mayor capacidad. Tiene contraejemplos obvios: Estados destruidos por la guerra, y el caso polaco-lituano, expuesto durante mucho tiempo y finalmente repartido. La versión condicionada añade que el efecto depende de la base disponible, del tipo de recursos gravables y de si la derrota elimina al Estado antes de que aprenda. Esa versión es más verdadera y más difícil de refutar, lo que obliga a especificar de antemano qué condiciones se esperan.

### Segunda explicación: representación y compromiso

Una segunda familia sostiene que los gobernantes recaudan y se endeudan más cuando quienes pagan pueden controlar el uso del dinero. El artículo de Douglass North y Barry Weingast sobre la Inglaterra posterior a 1688 es la formulación canónica: instituciones que limitan a la Corona vuelven creíble el pago de la deuda (North y Weingast, 1989). Ha recibido críticas empíricas y cronológicas sustantivas, entre ellas que muchos rendimientos y prácticas no cambiaron cuando el argumento predice.

David Stasavage precisó el mecanismo: la representación facilita el crédito cuando incluye a los acreedores y cuando es geográficamente practicable reunir y sostener asambleas activas, algo más fácil en ciudades-Estado y unidades pequeñas (Stasavage, 2011). Mark Dincecco, con un panel de Estados europeos, argumentó que la combinación relevante es la de centralización fiscal y gobierno limitado, separando ambas dimensiones (Dincecco, 2011). Esa separación es valiosa: un parlamento fuerte sobre un sistema fragmentado puede bloquear la recaudación en lugar de facilitarla.

### Tercera explicación: soberanía jurisdiccional e integración

Stephan Epstein desplazó el foco. A su juicio, el obstáculo principal al crecimiento premoderno fue la fragmentación de la soberanía, que multiplicaba peajes, monopolios y problemas de coordinación; la integración jurisdiccional, lograda por vías políticas diversas, habría reducido esos costos (Epstein, 2000). Desde esta perspectiva, el absolutismo no es necesariamente el polo opuesto al parlamento: ambos pueden ser débiles si no integran. La predicción distintiva es que la capacidad fiscal debería moverse con medidas de integración de mercados y de reducción de barreras interiores, controlando por el tipo de régimen.

El diagrama sitúa las tres explicaciones sobre la misma cadena.

```mermaid
flowchart TD
    A["Presión de gasto: guerra"] --> B["Demanda de ingreso"]
    B --> C{"¿Qué limita la respuesta?"}
    C -->|"Credibilidad ante pagadores y acreedores"| D["Representación y compromiso"]
    C -->|"Barreras y privilegios internos"| E["Integración jurisdiccional"]
    C -->|"Base gravable escasa"| F["Comercio, ciudades y monetización"]
    D --> G["Deuda de largo plazo"]
    E --> H["Impuestos uniformes"]
    F --> I["Aduanas y consumo"]
    G --> J["Capacidad fiscal central"]
    H --> J
    I --> J
    J -->|"Financia"| A
```

La flecha de retorno importa. La capacidad fiscal financia guerras, de modo que la exposición bélica observada es en parte consecuencia de la capacidad. Toda regresión (el análisis estadístico que relaciona ingresos con guerras) hereda esa simultaneidad: no sabes cuál empuja a cuál.

### Otras Eurasias

Una comparación que solo mueva casos europeos convierte la competencia entre Estados de tamaño medio en condición natural. Victor Lieberman mostró que el sudeste asiático continental experimentó ciclos de consolidación administrativa y territorial con una sincronía llamativa respecto de Francia y Rusia, incluyendo interregnos que se hacen más breves con el tiempo (Lieberman, 2003). El hallazgo tensiona las explicaciones que dependen de instituciones específicamente europeas y sugiere causas compartidas, entre ellas comercio, armas de fuego, clima y aprendizaje administrativo.

Geoffrey Parker, por su parte, leyó el siglo XVII como una crisis de escala global en la que anomalías climáticas, guerra y rigidez fiscal se combinaron en muchas sociedades a la vez (Parker, 2013). La tesis es discutida en su atribución causal al clima y es útil para el diseño: si hay un shock común, la variación interesante está en la respuesta. Ese es el caso conductor de [B01](../B01-fundamentos-y-epistemologia/README.md) visto desde el ángulo comparado.

El caso chino, con ingresos centrales por habitante que parecen bajos para un Estado de gran sofisticación administrativa, se estudia en [C091](../B11-historia-comparada-america-latina-y-chile/C091-asia-oriental.md). Conviene adelantar la pregunta que plantea: una recaudación baja puede indicar incapacidad de cobrar o decisión de no hacerlo, y esas dos situaciones predicen reacciones distintas ante una guerra.

### Frontera: de la recaudación a la capacidad

Queda un problema que ninguna conversión resuelve. El ingreso observado es el resultado conjunto de lo que un gobierno *podía* cobrar, de lo que *quería* cobrar y de lo que ocurrió ese año. La capacidad es un concepto contrafáctico, es decir, habla de lo que no ocurrió: lo que se habría obtenido de haberse intentado. Dos gobiernos con la misma recaudación en tiempos de paz pueden tener capacidades muy diferentes, y la diferencia solo se revela cuando algo los obliga a usarla.

De ahí se sigue una estrategia empírica: medir la respuesta a una demanda súbita. Si ante guerras de magnitud comparable un Estado duplica su ingreso en tres años sin rebeliones generalizadas y otro apenas lo mueve y recurre a devaluar la moneda, confiscar o suspender pagos, hay información sobre capacidad que las medias de paz no contenían. La composición de la respuesta también informa. Financiar con deuda de largo plazo a tasas moderadas, con préstamos forzosos, con venta de cargos o con envilecimiento monetario (acuñar monedas con menos metal) son puntos distintos de un repertorio, y el recurso a los últimos suele indicar que los primeros se agotaron o nunca existieron.

Una segunda estrategia mira la infraestructura de información: catastros, padrones, registros parroquiales usados con fines fiscales, frecuencia con que se revisan las bases imponibles. Un impuesto territorial repartido durante un siglo según una valoración que nadie actualiza puede recaudar de manera estable y revelar, por lo mismo, un Estado que ha dejado de ver a sus contribuyentes. Esta dimensión conecta con la noción de capacidad administrativa de [C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md) y tiene la ventaja de poder documentarse aun cuando las cuentas se hayan perdido.

La tercera cautela es de agregación. Los promedios por Estado esconden que la carga se distribuía de forma muy desigual entre ciudad y campo, entre provincias antiguas y conquistadas, entre estamentos exentos y pecheros (quienes pagaban el impuesto directo). Para preguntas sobre orden, la distribución puede importar más que el nivel: un aumento modesto concentrado en un grupo con capacidad de coordinarse puede producir una rebelión que un aumento mayor y difuso no produce. Por eso una ficha comparativa debe incluir, junto a la carga media, quién estaba exento y sobre quién recayó el último incremento antes del episodio que se quiere explicar.

## 🧮 Ejemplo trabajado

![Dos reinos ficticios cambian de orden según la medida usada, y sus intervalos de carga fiscal en jornales se solapan](../../assets/diagramas/clases/C063-ejemplo.svg)

Compararemos dos reinos **ficticios**, Almara y Borealia, en una década de paz. Queremos saber cuál imponía una mayor carga fiscal central.

| Magnitud (ficticia) | Almara | Borealia |
|---|---|---|
| Ingreso central anual | 3.000.000 ducados | 1.800.000 táleros |
| Plata por unidad monetaria | 25 g | 20 g |
| Población (punto central) | 5.000.000 | 2.000.000 |
| Jornal urbano no calificado | 3,0 g de plata | 4,5 g de plata |

**Paso 1. Convertir a plata.** Almara recauda $3\,000\,000\times25=75$ toneladas de plata. Borealia recauda $1\,800\,000\times20=36$ toneladas. En bruto, Almara duplica a su vecino.

**Paso 2. Dividir por población.** Almara obtiene $75\,000\,000/5\,000\,000=15$ g por habitante. Borealia obtiene $36\,000\,000/2\,000\,000=18$ g. El ordenamiento ya se invirtió.

**Paso 3. Dividir por el jornal.** Almara extrae $15/3{,}0=5{,}0$ jornales por habitante; Borealia, $18/4{,}5=4{,}0$ jornales. El ordenamiento se ha invertido otra vez: en esfuerzo laboral equivalente, Almara grava más. Tres indicadores razonables han producido tres frases distintas: Almara es más grande, Borealia recauda más plata por persona y Almara impone más carga.

**Paso 4. Propagar la incertidumbre.** Supongamos que la población se conoce con un error de ±20 % y el jornal representativo con ±15 %. La carga es $C=R/(P\cdot w)$. Su valor mínimo se obtiene con población y jornal máximos, y su máximo con ambos mínimos:

$$
C_{\min}=\frac{C_0}{1{,}20\times1{,}15}=\frac{C_0}{1{,}38},\qquad C_{\max}=\frac{C_0}{0{,}80\times0{,}85}=\frac{C_0}{0{,}68}.
$$

Para Almara, $C\in[3{,}62;\,7{,}35]$. Para Borealia, $C\in[2{,}90;\,5{,}88]$.

**Paso 5. Decidir si hay ordenamiento.** Los intervalos se solapan ampliamente. Para que Borealia grave más bastaría, por ejemplo, que la población de Almara estuviera subestimada en un 15 % y la de Borealia sobrestimada en un 10 %: $5{,}0/1{,}15\approx4{,}35$ frente a $4{,}0/0{,}90\approx4{,}44$. Son errores completamente ordinarios en demografía preindustrial.

**Paso 6. Redactar.** «La carga fiscal central estimada es de 5 jornales por habitante en Almara (rango 3,6 a 7,4) y de 4 en Borealia (rango 2,9 a 5,9). Con la incertidumbre declarada en población y salario, la evidencia no permite ordenar ambos reinos». Si la relación puntual hubiese sido de 5 a 1, los intervalos habrían sido disjuntos y la frase sería otra. El rango usado aquí es conservador, porque supone que los errores pueden conspirar; la práctica en código muestra qué ocurre cuando se los trata como independientes.

## 💻 Práctica en código

El ejemplo trabajado usó el peor y el mejor caso. Una alternativa es simular los errores y preguntar con qué frecuencia se mantiene el ordenamiento puntual. El programa toma los mismos valores **ficticios**, sortea población y jornal dentro de sus rangos y repite la comparación veinte mil veces. Lo hace dos veces: con errores independientes entre los dos reinos y con un error salarial compartido, como ocurriría si ambos jornales provinieran del mismo método de reconstrucción.

```python
import random

def carga(rng, ingreso_g, pob, jornal, shock_salario=None):
    p = pob * rng.uniform(0.80, 1.20)
    s = rng.uniform(0.85, 1.15) if shock_salario is None else shock_salario
    return ingreso_g / (p * jornal * s)

def experimento(compartido, razon=1.0, n=20000, semilla=63):
    rng = random.Random(semilla)
    gana = 0
    for _ in range(n):
        comun = rng.uniform(0.85, 1.15) if compartido else None
        a = carga(rng, 75e6 * razon, 5e6, 3.0, comun)
        b = carga(rng, 36e6, 2e6, 4.5, comun)
        gana += a > b
    return 100 * gana / n

print("ingreso de Almara   errores independientes   error salarial compartido")
for razon in [1.0, 1.2, 1.4, 1.6, 2.0]:
    i = experimento(False, razon)
    c = experimento(True, razon)
    print(f"{75 * razon:8.0f} t          {i:6.1f} %                 {c:6.1f} %")
```

La primera fila reproduce el ejemplo. Almara aparece como el reino de mayor carga en alrededor del 85 % de los sorteos cuando los errores son independientes, y con mayor frecuencia cuando el error salarial es compartido, porque ese error multiplica ambos cocientes por lo mismo y se cancela en la comparación. A medida que el ingreso de Almara crece, la proporción sube hacia el 100 %.

Hay dos ideas que llevarse. La primera es que la incertidumbre de una comparación no es la suma de las incertidumbres de sus términos: los errores comunes se cancelan y los independientes no. Comparar dos países con series construidas por el mismo equipo y el mismo método puede ser más seguro que comparar cada uno con la «mejor» fuente disponible. La segunda es que un 85 % de sorteos favorables no es una probabilidad sobre el pasado: depende de que hayamos elegido distribuciones uniformes y esos anchos. Cambia los rangos de población a ±40 % y vuelve a correr la tabla antes de citar ningún porcentaje.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más seguro es el hecho que hay que explicar: entre los siglos XVI y XVIII se abrió una brecha grande en el ingreso central por habitante entre algunos Estados del noroeste europeo y muchos otros, europeos y otomano. Aparece con distintos deflactores y sobrevive a errores amplios en la población, que es justamente lo que se vio en el caso de apertura.

Con respecto a las causas, la confianza baja. Hay respaldo razonable para pensar que la guerra, la capacidad de endeudarse, la centralización de la administración tributaria y ciertas formas de representación contribuyeron a esa brecha. La evidencia mezcla historia administrativa detallada con paneles de países, y esos paneles tienen pocas unidades, fuerte dependencia entre países vecinos y una simultaneidad incómoda entre guerra e ingreso (se gasta más porque se puede, y se puede porque se ingresa más). Por eso los coeficientes no deben leerse como efectos causales limpios.

Hay dos discusiones que siguen abiertas. La primera es la de los niveles de vida: los jornales reales y los ingresos anuales reconstruidos cuentan historias diferentes para Inglaterra, y la comparación entre Europa y las regiones avanzadas de Asia antes de 1800 sigue en disputa; también se discute cuánto pesar 1688 en la credibilidad fiscal inglesa. La segunda es la tesis de una crisis global del siglo XVII con causa climática importante: que muchas crisis coincidieran en el tiempo está documentado, pero atribuirlas a un mismo forzamiento exige más que la coincidencia, por ejemplo examinar sociedades igualmente expuestas que no entraron en crisis.

Y quedan conclusiones que los datos no permiten: que un ingreso central bajo signifique una población poco gravada, que la trayectoria inglesa fuera el camino normal del que las demás se desviaron, o que mayor capacidad fiscal equivalga a mayor bienestar. Buena parte del ingreso adicional financió guerras, incluida la conquista de otras sociedades y la protección de economías esclavistas. Un indicador de capacidad no trae signo moral incorporado, y el informe debe decir en qué se gastó.

## 🌎 Desde Chile y América Latina

La América hispánica es un laboratorio fiscal excepcionalmente documentado. Las cartas cuenta de las cajas reales registran ingresos y gastos por ramo y por distrito durante largos periodos, y Herbert Klein y colaboradores construyeron a partir de ellas series para México, el Perú y Charcas (Klein, 1998). Pero la partida contable no se deja leer sola. Un mismo peso puede aparecer en varias cajas al transferirse, de modo que sumar ingresos brutos cuenta dos veces; los saldos arrastrados pueden confundirse con recaudación; y ramos enteros cambian de nombre tras una reforma. Antes de calcular una carga en jornales hay que depurar el numerador.

El problema del canal de extracción es todavía más agudo que en el caso otomano. En los Andes, una parte decisiva de la transferencia desde comunidades indígenas tomó la forma de trabajo forzado por turnos para la minería, de tributo en manos de encomenderos en la etapa temprana, de repartos de mercancías por corregidores y de derechos eclesiásticos. La mita de Potosí es el ejemplo conocido, y Melissa Dell ha estudiado sus efectos de largo plazo con un diseño que compara a quienes quedaron justo a un lado y al otro del límite de la mita, y que se discute en [B16](../B16-replicaciones-y-controversias/README.md) y en [C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md) (Dell, 2010). Un indicador basado solo en el ingreso de la caja omitiría el canal más gravoso para quienes lo soportaron.

En Chile colonial, la guerra, el servicio personal y la esclavización de cautivos mapuches formaron parte de la economía política, como estudió Álvaro Jara (Jara, 1971), mientras el financiamiento del ejército dependía en buena medida de remesas desde Lima. Un ejercicio honesto sobre capacidad fiscal en Chile antes de 1810 debe reportar por separado ingreso local, situado externo y prestaciones coactivas no monetarias. Sumarlos en una cifra ocultaría quién pagaba y con qué.

## 🛠️ Taller y ejercicios

**Taller: la tabla de equivalencias.** Elige dos gobiernos preindustriales de regiones distintas para los que exista una reconstrucción fiscal publicada. Arma una tabla con estas columnas: magnitud, valor o rango, unidad original, conversión aplicada, fuente y supuesto. Luego calcula la carga en jornales con dos deflactores o con dos estimaciones de población y escribe un párrafo corto que diga si los dos gobiernos pueden ordenarse. Agrega una sección de «canales no incluidos». Antes de darla por lista, recórrela como árbitro hostil buscando tres cosas: un doble conteo, una unidad mal convertida y un rango omitido, y corrige lo que encuentres. Si lo haces con otras personas, intercambien tablas para esa cacería.

**Ejercicio 1 (básico).** Un reino ficticio recauda 40 toneladas de plata, tiene 4 millones de habitantes y el jornal de referencia es de 2,5 g. Calcula la carga en jornales por habitante.

<details>
<summary>Solución</summary>

El ingreso por habitante es $40\,000\,000/4\,000\,000=10$ g de plata. Dividido por el jornal, $10/2{,}5=4$ jornales por habitante y año. Para interpretarlo por hogar de cinco personas habría que decir veinte jornales y añadir que se trata solo del ingreso central.

</details>

**Ejercicio 2 (básico-intermedio).** En dos fechas, el jornal real de un peón no cambia, pero los días trabajados por año pasan de 180 a 270. ¿Qué concluiría un analista que asume 250 días en ambas fechas y qué ocurrió con el ingreso laboral anual?

<details>
<summary>Solución</summary>

El analista concluiría que el ingreso anual se mantuvo constante. En realidad aumentó $270/180-1=50\,\%$. El nivel de vida material pudo mejorar mientras se reducía el tiempo no trabajado, de modo que ni «estancamiento» ni «mejora de 50 % en bienestar» serían descripciones suficientes.

</details>

**Ejercicio 3 (intermedio).** Un monarca suprime peajes señoriales que rendían 500 unidades a sus titulares y crea un impuesto central que rinde 600, indemnizando a los señores con 200 anuales. ¿Cuánto cambió el ingreso central neto y cuánto la extracción total sobre los contribuyentes?

<details>
<summary>Solución</summary>

El ingreso central neto aumenta $600-200=400$. La extracción sobre contribuyentes pasa de 500 a 600, es decir, aumenta 100. Una serie central habría mostrado un salto de capacidad cuatro veces mayor que el cambio en la presión efectiva. La indemnización es una transferencia desde el centro y no debe sumarse de nuevo a la extracción.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña una comparación que ayude a distinguir la explicación por representación de la explicación por integración jurisdiccional.

<details>
<summary>Solución</summary>

Se buscan casos en que ambas variables se separen: Estados con asambleas fuertes y alta fragmentación interna frente a Estados con asambleas débiles que abolieron barreras interiores. Si manda la representación, el primer grupo debería endeudarse a menor costo y recaudar más; si manda la integración, el segundo debería mostrar mayor crecimiento de ingresos indirectos y mayor convergencia de precios entre ciudades. La clasificación de los casos debe hacerse antes de mirar los ingresos, y la guerra debe tratarse como covariable simultánea, no como control inocuo.

</details>

**Ejercicio 5 (avanzado).** La carga es $C=R/(Pw)$. Si los errores multiplicativos en $R$, $P$ y $w$ son independientes, con desviaciones estándar de sus logaritmos de 0,10, 0,20 y 0,15, calcula la desviación estándar de $\log C$ y la de la diferencia $\log C_A-\log C_B$ cuando el error en $w$ es idéntico en ambos países y los demás son independientes.

<details>
<summary>Solución</summary>

Para un país, $\operatorname{Var}(\log C)=0{,}01+0{,}04+0{,}0225=0{,}0725$, con desviación 0,269. En la diferencia con error salarial idéntico, el término de $w$ se cancela: $\operatorname{Var}=2(0{,}01+0{,}04)=0{,}10$, con desviación 0,316. Si los errores salariales fueran independientes, sería $2\times0{,}0725=0{,}145$, con desviación 0,381. Compartir método reduce la incertidumbre de la comparación, aunque no la de cada nivel.

</details>

## ⚠️ Errores frecuentes

**Comparar en moneda de cuenta.** Libras, ducados y táleros eran unidades de cuenta con historias propias de manipulación. Sin saber cuánto metal contenían en una fecha dada, no puedes convertir de una a otra.

**Sumar cajas.** Cuando las tesorerías se transferían dinero entre sí, el mismo peso aparece en varias cuentas, y sumar los ingresos brutos lo cuenta varias veces. Antes de comparar hay que consolidar.

**Tomar el jornal por el ingreso.** El salario diario es un precio. Lo que entra a un hogar depende de cuántos días trabaja, de cuántos miembros aportan, del autoconsumo y de los pagos en especie.

**Olvidar lo que no pasa por el centro.** El trabajo forzado, el alojamiento de tropas, los diezmos y lo que retenían los recaudadores pueden superar lo que registra la tesorería.

**Leer el desenlace hacia atrás.** Saber que Gran Bretaña dominó en el siglo XIX hace parecer inevitables instituciones que en 1700 eran contingentes y discutidas.

**Reportar decimales.** Una carga de 4,37 jornales construida con una población conocida con un 20 % de error comunica una precisión que no existe.

## ✅ Autoevaluación y rúbrica

Piensa que tienes que explicarle a alguien de economía por qué no puede simplemente dividir recaudación por población y listo. Prueba a hacerlo con estas preguntas:

1. ¿Qué tres conversiones separan una cifra de tesorería de una carga en jornales, y qué supone cada una?
2. ¿Por qué la brecha anglo-otomana puede afirmarse con seguridad y la comparación Almara-Borealia no?
3. ¿Qué aporta Humphries y Weisdorf al uso de salarios como deflactor?
4. ¿En qué difiere la predicción de Epstein de la de North y Weingast?
5. ¿Por qué la guerra no puede tratarse como variable exógena en una regresión de ingresos?
6. ¿Qué partidas deberían reportarse por separado para el Chile colonial y por qué?

La tabla del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Trazabilidad de conversiones | 30 % | Cifras finales sin cadena | Cada paso con unidad y fuente | Un tercero reproduce el resultado sin preguntar |
| Incertidumbre | 25 % | Valores puntuales | Rangos por magnitud | Distingue errores compartidos e independientes |
| Canales no incluidos | 20 % | Omitidos | Enumerados | Estima la dirección del sesgo que producen |
| Contraste de explicaciones | 15 % | Una sola | Dos | Propone el dato que las separaría |
| Redacción de la conclusión | 10 % | Ordena sin reservas | Condiciona | Dice qué error invertiría el ordenamiento |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Medir impuestos en jornales es preguntar cuántos días de trabajo por persona se llevaba el fisco.
> - Deflactar es pasar cifras de épocas o lugares distintos a una unidad comparable.
> - Lo que llegaba al rey no es todo lo que pagaba la gente: había diezmos, señores y recaudadores.
> - Cada conversión tiene incertidumbre y esa incertidumbre se arrastra hasta el final.
> - Dar decimales con una población mal conocida aparenta una precisión que no existe.
>
> **Si te quedas con una sola idea:** una tabla fiscal antigua es una cadena de supuestos, y es tan firme como su eslabón más débil.
>
> 💡 **Tip:** Sigue un solo ejemplo de principio a fin: moneda, después jornal, después población.
>
> 💡 **Tip:** Cuando veas un ranking de países, prueba mentalmente si cambiaría con otra manera de convertir.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Allen, R. C. (2001). *The Great Divergence in European Wages and Prices from the Middle Ages to the First World War*. Explorations in Economic History. — Series salariales comparadas por ciudad. Leer la construcción de la canasta antes que los gráficos.
- Brewer, J. (1989). *The Sinews of Power: War, Money and the English State, 1688–1783*. Unwin Hyman. — El Estado fiscal-militar británico. Leer los capítulos sobre impuestos al consumo y administración.
- Campbell, B. M. S. (2016). *The Great Transition: Climate, Disease and Society in the Late-Medieval World*. Cambridge University Press. — Síntesis sobre la crisis del siglo XIV. Leer preguntando cómo se combinan proxies ambientales y fuentes escritas.
- Dell, M. (2010). *The Persistent Effects of Peru's Mining Mita*. Econometrica. — Efectos de largo plazo de una extracción en trabajo. Leer la sección de identificación y sus supuestos.
- Dincecco, M. (2011). *Political Transformations and Public Finances: Europe, 1650–1913*. Cambridge University Press. — Panel europeo sobre centralización y gobierno limitado. Leer cómo se fechan ambas transformaciones.
- Epstein, S. R. (2000). *Freedom and Growth: The Rise of States and Markets in Europe, 1300–1750*. Routledge. — Argumento de la integración jurisdiccional. Empezar por el capítulo inicial.
- Humphries, J., Weisdorf, J. (2019). *Unreal Wages? Real Income and Economic Growth in England, 1260–1850*. The Economic Journal. — Crítica al uso de jornales como medida de ingreso anual. Leer la comparación entre contratos.
- Jara, Á. (1971). *Guerra y sociedad en Chile*. Editorial Universitaria. — Economía política de la guerra y del trabajo coactivo en Chile colonial. Leer con la pregunta por los canales no monetarios.
- Karaman, K. K., Pamuk, Ş. (2010). *Ottoman State Finances in European Perspective, 1500–1914*. The Journal of Economic History. — Comparación fiscal de referencia. Leer primero el apéndice o sección de fuentes.
- Klein, H. S. (1998). *The American Finances of the Spanish Empire: Royal Income and Expenditures in Colonial Mexico, Peru, and Bolivia, 1680–1809*. University of New Mexico Press. — Series de cajas reales. Leer el tratamiento de transferencias y saldos.
- Lieberman, V. (2003). *Strange Parallels: Southeast Asia in Global Context, c. 800–1830. Volume 1: Integration on the Mainland*. Cambridge University Press. — Comparación euroasiática desde el sudeste asiático. Leer la introducción.
- North, D. C., Weingast, B. R. (1989). *Constitutions and Commitment: The Evolution of Institutions Governing Public Choice in Seventeenth-Century England*. The Journal of Economic History. — Formulación canónica del compromiso creíble. Leer preguntando qué fechas predice.
- Pamuk, Ş. (2007). *The Black Death and the origins of the 'Great Divergence' across Europe, 1300–1600*. European Review of Economic History. — Respuestas regionales al shock demográfico. Leer junto con Allen.
- Parker, G. (2013). *Global Crisis: War, Climate Change and Catastrophe in the Seventeenth Century*. Yale University Press. — Versión global de la crisis del siglo XVII. Leer buscando los casos que resistieron.
- Stasavage, D. (2011). *States of Credit: Size, Power, and the Development of European Polities*. Princeton University Press. — Representación, geografía y deuda pública. Leer el capítulo teórico.
- Tilly, C. (1990). *Coercion, Capital, and European States, AD 990–1990*. Basil Blackwell. — Trayectorias coercitivas y capitalistas. Leer los capítulos sobre guerra y extracción.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C062 · Imperios, transformaciones y resiliencia](../B11-historia-comparada-america-latina-y-chile/C062-imperios-transformaciones-y-resiliencia.md) | [Bloque B11](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C064 · Industrialización y mundo contemporáneo →](../B11-historia-comparada-america-latina-y-chile/C064-industrializacion-y-mundo-contemporaneo.md) |

🧪 **Práctica del bloque B11:** [Laboratorio](../../labs/B11.md) · [Notebook](../../notebooks/B11.md) · [Evaluación](../../evaluacion/B11.md)
