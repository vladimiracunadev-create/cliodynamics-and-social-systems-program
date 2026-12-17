<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C001 · Introducción a la cliodinámica](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C003 · Periodización y escalas temporales →](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C002 · Historia, cliometría y ciencias sociales

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la cuantificación y la teoría explícita han corregido afirmaciones históricas importantes, pero varios de sus resultados más célebres dependen de supuestos contrafactuales y de decisiones de medición que siguen discutiéndose.

![El mismo transporte con ferrocarril y con mulas](../../assets/diagramas/clases/C002.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De quiénes intentaron esto antes: historiadores que armaron series largas de precios, economistas que llevaron la estadística al archivo y sociólogos que compararon revoluciones. La clase revisa qué les resultó y en qué se cayeron, para que no repitas sus tropiezos.
>
> **Piénsalo así.** Es como entrar a trabajar a una panadería con cincuenta años de historia. Antes de inventar tu receta te conviene preguntar qué probaron los anteriores, qué se les quemó y por qué dejaron de hacer ciertas cosas.
>
> **Al terminar vas a poder** reconocer de qué tradición viene un argumento cuantitativo sobre el pasado y qué debilidades típicas trae consigo.
<!-- /intro -->

## 🏛️ Caso de apertura

Cuatro personas leen la misma frase: «La crisis del siglo XVII fue provocada por el derrumbe del comercio».

La primera es una historiadora social. Pregunta quién usa la palabra *derrumbe* y desde dónde. Un mercader sevillano que ve reducirse la Carrera de Indias, un tejedor de Leiden y un arriero de Potosí habitan coyunturas distintas. Sospecha que la frase ha tomado el punto de vista de unas fuentes —las de la fiscalidad y el gran comercio atlántico— y lo ha convertido en el punto de vista del siglo. Su exigencia es de crítica de fuentes y de contexto.

El segundo es un cliómetra. Quiere saber qué proporción del producto representaba ese comercio. Si el comercio de larga distancia equivalía a una fracción pequeña de una economía abrumadoramente agraria, incluso una caída muy fuerte tendría un efecto directo limitado sobre el ingreso total, y quien sostenga la frase debe proponer un multiplicador o un canal fiscal que la rescate. Su exigencia es de magnitudes y de contrafactual: qué habría ocurrido con el comercio intacto. Jan de Vries formuló objeciones de este tipo al revisar medio siglo de debate, subrayando que la imagen de contracción general convive mal con trayectorias regionales muy divergentes (de Vries, 2009).

La tercera es una socióloga comparativista. Le interesa la variación: por qué unas monarquías sufrieron revoluciones y otras absorbieron el golpe. Si el comercio cayó para Francia, para Inglaterra y para otros, la caída común no puede explicar resultados diferentes sin una variable que distinga a los casos. Su exigencia es de diseño comparado. J. H. Elliott, desde la historia, había planteado una advertencia afín: revoluciones y continuidades deben explicarse atendiendo a las condiciones políticas y a lo que los propios actores creían posible (Elliott, 1969).

El cuarto es un cliodinamista. Desconfía de la causa única y quiere saber si el comercio, los precios, la población, la fiscalidad y la competencia entre élites se realimentaban. Le interesa además si la misma configuración aparece en otros siglos, porque entonces el XVII sería una instancia de algo más general (Goldstone, 1991). Su exigencia es de mecanismo dinámico y de generalización contrastable.

Ninguno de los cuatro está confundido. Cada exigencia detecta una manera distinta en que la frase original puede ser falsa. La clase consiste en aprender a hacer las cuatro preguntas y a reconocer cuál es la que manda en un problema dado.

## 🎯 Propósito

Lo incómodo de esa escena es que no puedes resolverla diciendo quién tiene razón. Los cuatro la tienen, porque cada uno contesta una pregunta distinta. Y eso te deja con un problema muy práctico para cuando quieras investigar algo por tu cuenta: **¿cómo sabes qué herramienta pide tu pregunta?** «¿Cuánto importó el ferrocarril?» pide un cálculo. «¿Por qué hubo revolución aquí y no allá?» pide comparar casos. «¿Qué significaba la deuda para un campesino de 1640?» pide leer documentos en su contexto. «¿Se repite un mismo patrón de crisis fiscal en Estados agrarios?» pide un modelo de cómo unas cosas realimentan a otras. Si te equivocas de herramienta puedes trabajar un año con gran cuidado y terminar con cifras que no dicen nada o con páginas que no dicen cuánto.

Nada de esto lo descubrió la cliodinámica. Llegó tarde a una conversación que ya llevaba medio siglo: la historia serial francesa había reconstruido series de precios y diezmos, la cliometría había llevado la economía y la estadística al archivo y la sociología histórica había comparado revoluciones. Cada tradición se equivocó de maneras instructivas, y esos errores son baratos de aprender leyendo y carísimos de aprender repitiéndolos. Por eso vas a recorrerlas con la crisis del XVII en la mano, y vas a calcular tú mismo la pieza más famosa de la cliometría, el *ahorro social* de un ferrocarril, con el detalle suficiente para poder rehacerla y también para atacarla.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Situar** la historia interpretativa, la historia serial, la cliometría, la sociología histórica comparada y la cliodinámica por sus preguntas y sus criterios de prueba.
2. **Reconstruir** el argumento contrafactual de Fogel sobre los ferrocarriles y señalar sus supuestos decisivos.
3. **Calcular** un ahorro social bajo distintas elasticidades de demanda e interpretar el rango resultante.
4. **Explicar** qué enseñó la polémica en torno a *Time on the Cross* sobre la relación entre medición, teoría y juicio moral.
5. **Aplicar** la distinción entre comparar para generalizar, comparar para contrastar contextos y comparar para identificar causas.
6. **Asignar** un diseño de investigación a una pregunta histórica dada y justificar la elección frente a la mejor alternativa.
7. **Redactar** la objeción más fuerte que un historiador haría a un resultado cuantitativo concreto.

**Prerrequisitos:** [C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md). No se requiere formación en economía; la noción de curva de demanda se explica cuando aparece.

## 🧩 Conceptos clave

**Historia serial.** Es seguir una misma cosa a lo largo de muchos años usando documentos que se repiten. Si tienes el precio del trigo anotado cada semana en el mercado de una ciudad durante ochenta años, puedes hacer historia serial: cada anotación se vuelve un punto fechado y comparable con el anterior. Lo que la hace serie es que el punto de 1602 y el de 1681 midan lo mismo. Veinte cifras de «producción» sacadas de autores distintos, con otras medidas, otros territorios y otros impuestos, llenan una columna y engañan a la vista, pero no son una serie.

**Cliometría.** Es historia económica hecha con teoría económica explícita y con cálculo. La diferencia con un libro lleno de tablas está en lo que se hace con las cifras. Si muestras que las exportaciones de plata bajaron, estás describiendo. Si dices «según este modelo de cómo responde la recaudación a la plata, esa caída explica tal parte del déficit» y lo calculas, estás haciendo cliometría. Una buena prueba es preguntar si el argumento se podría reescribir como una fórmula cuyos números se estiman o se acotan con datos históricos.

**Contrafactual calculado.** Un contrafactual es una pregunta de «¿y si no?»: cómo habría sido algo si una condición hubiera sido otra. Se vuelve calculado cuando dices tres cosas: qué cambias, qué dejas igual y con qué relación obtienes la respuesta. «¿Cuánto habría costado llevar este trigo al puerto en mula, con la misma cosecha y los mismos caminos?» se puede calcular. «Sin la plata americana no habría habido capitalismo» suena parecido y no se puede, porque nadie ha dicho qué permanece constante en ese otro mundo.

**Ahorro social.** Es lo que una sociedad se ahorra por tener una tecnología en vez de la mejor alternativa disponible. Imagina que llevar una tonelada te cuesta 10 pesos en tren y 50 en mula, y que mueves mil toneladas: hacer lo mismo sin tren te habría costado 40.000 pesos más. Esa es la versión más simple, cantidad por diferencia de costes, y después se corrige porque con fletes caros se movería menos carga. No la confundas con lo que factura la compañía ferroviaria: buena parte de esa factura paga carbón, rieles y salarios que también se habrían gastado de otro modo.

**Diseño comparativo.** Es elegir los casos de manera que su parecido y su diferencia trabajen para ti. Si sospechas que la derrota militar provoca revoluciones, te sirve poner junto a un país derrotado que se rebeló otro parecido que fue derrotado y no se rebeló, porque ese segundo caso puede contradecirte. Ahí está la señal para reconocerlo: puedes decir de antemano qué explicación quedaría tocada según lo que encuentres. Tres capítulos sobre tres países, cada uno con sus propias preguntas, hacen un buen libro colectivo y ninguna comparación.

**Dependencia del supuesto.** Casi todo cálculo sobre el pasado incluye algún número que nadie observó y que hubo que suponer. La dependencia del supuesto es cuánto se mueve tu conclusión cuando mueves ese número dentro de lo razonable. Se mide de la manera más directa posible: recalculas con el valor bajo y con el alto. Si el ahorro del ferrocarril pasa de 15 % a 4 %, el titular depende del supuesto y hay que decirlo. Publicar «9,27 %» con decimales, sin contar eso, aparenta una precisión que los datos no tienen.

## 📖 Desarrollo

### Origen intelectual: contar antes de la cliometría

La historia con series es anterior a la palabra cliometría. En la primera mitad del siglo XX se construyeron grandes compilaciones de precios y salarios europeos, y en Francia el trabajo de Ernest Labrousse y después la escuela de los *Annales* hicieron de la coyuntura económica un eje de la explicación histórica. Fernand Braudel dio a ese programa su formulación más citada al distinguir el tiempo breve del acontecimiento, el tiempo medio de las coyunturas y la larga duración de las estructuras, en un artículo que era también una propuesta de relación entre historia y ciencias sociales (Braudel, 1958).

El debate sobre la crisis del siglo XVII nació dentro de ese mundo. Hobsbawm argumentó con indicadores de población, producción y comercio, reunidos de la literatura disponible, al servicio de una tesis sobre los obstáculos feudales al desarrollo capitalista (Hobsbawm, 1954). La cuantificación tenía ahí una función ilustrativa y diagnóstica: mostrar que algo se había detenido. Faltaba, en general, el paso que caracterizará a la cliometría, que consiste en usar un modelo para calcular cuánto de un resultado puede atribuirse a una causa.

### El mecanismo cliométrico: teoría, medición, contrafactual

El giro suele fecharse a fines de la década de 1950. Alfred Conrad y John Meyer preguntaron si la esclavitud en el sur de Estados Unidos antes de la guerra civil era rentable para los esclavistas, y contestaron tratándola como un problema de teoría del capital: estimaron flujos de ingreso y los compararon con el precio de compra de personas esclavizadas y con rendimientos de inversiones alternativas (Conrad y Meyer, 1958). La conclusión de que era rentable socavaba la idea de una institución condenada a extinguirse por sí sola. El artículo muestra a la vez la potencia y la incomodidad del método: la pregunta se volvió decidible, y para volverla decidible hubo que escribir a seres humanos como activos en un balance.

Seis años después, Robert Fogel atacó una proposición que parecía obvia: que los ferrocarriles habían sido indispensables para el crecimiento estadounidense. Su movimiento fue contrafactual. Calculó cuánto habría costado transportar la producción agrícola relevante con canales, ríos y caminos, incluyendo extensiones plausibles de la red de canales, y encontró un ahorro social pequeño en relación con el producto nacional de 1890, del orden de unos pocos puntos porcentuales (Fogel, 1964). El ferrocarril había sido importante sin ser indispensable.

La estructura de ese razonamiento se deja dibujar.

```mermaid
flowchart TD
    A["Afirmación: X fue indispensable para Y"] --> B["Traducir a magnitud: cuánto de Y se pierde sin X"]
    B --> C["Especificar la mejor alternativa a X"]
    C --> D["Estimar coste unitario con X y con la alternativa"]
    D --> E["Fijar la respuesta de la demanda"]
    E --> F["Calcular ahorro social"]
    F --> G{"¿Cuánto depende de los supuestos?"}
    G -->|Orden de magnitud estable| H["Conclusión sobre indispensabilidad"]
    G -->|Orden de magnitud inestable| I["Reportar rango y supuesto crítico"]
    I --> J["Buscar evidencia sobre ese supuesto"]
    J --> E
```

Cada flecha es un lugar donde puede entrar una objeción. La alternativa puede estar mal elegida; los costes pueden ignorar calidad, estacionalidad o riesgo; la demanda puede responder; y, sobre todo, puede haber efectos que no pasan por el coste del transporte, como la creación de mercados de capital, la integración política o la relocalización de la industria. El ahorro social mide bien una cosa acotada.

### Medición y polémica: la lección de *Time on the Cross*

Ningún episodio enseña tanto sobre los límites del método como el libro que Fogel publicó con Stanley Engerman en 1974. *Time on the Cross* sostuvo, entre otras tesis, que la agricultura esclavista era más eficiente que la agricultura libre del norte y ofreció estimaciones sobre condiciones materiales y trato de las personas esclavizadas (Fogel y Engerman, 1974). La reacción fue inmensa. Un grupo de historiadores económicos publicó una crítica de libro entero que examinó fuentes, muestreos, índices de productividad e inferencias sobre motivaciones y conductas, y encontró problemas en eslabón tras eslabón (David et al., 1976).

Conviene separar tres niveles de la disputa. El primero es **de medición**: casos en que una fuente se generalizaba más allá de lo que permitía o una cifra se construía con una muestra inadecuada. Ese nivel se resuelve, en principio, con más y mejor archivo. El segundo es **de teoría**: qué significa «eficiencia» cuando la producción se obtiene mediante coacción. Si la intensidad del trabajo se arranca con violencia, un índice de producto por insumo que no cuente el sufrimiento y el esfuerzo forzado como coste registrará la violencia como productividad. Ese nivel no se resuelve con más datos, porque afecta a qué se está midiendo. El tercero es **de autoridad**: la pretensión de que la técnica cuantitativa zanjaba cuestiones sobre la experiencia humana que requerían otros testimonios.

Fogel defendió después, en diálogo con Geoffrey Elton, que la historia «científica» y la tradicional eran modos distintos con campos de validez distintos; el libro que escribieron juntos sigue siendo una buena presentación de ambas posiciones por quienes las sostenían (Fogel y Elton, 1983). Deirdre McCloskey, por su parte, hizo un balance favorable de lo que la escuela cliométrica había aportado tanto a la historia como a la economía, incluida la práctica de someter la teoría a materiales que no fueron producidos para confirmarla (McCloskey, 1978).

### Variantes: instituciones y comparación

Dos desarrollos amplían el cuadro. El primero es la **historia económica institucional**. Douglass North argumentó que explicar el desempeño de largo plazo exige explicar las reglas formales e informales que estructuran los incentivos, y por qué reglas ineficientes pueden persistir (North, 1990). Con ello la política, el derecho y la ideología volvieron al centro de la historia económica, al precio de trabajar con variables mucho más difíciles de medir que una tonelada-kilómetro.

El segundo es la **sociología histórica comparada**. Theda Skocpol comparó Francia, Rusia y China para argumentar que las revoluciones sociales resultan de la conjunción de crisis estatales bajo presión internacional con estructuras agrarias y de clase que facilitan la revuelta campesina (Skocpol, 1979). Su inferencia descansa en la elección de casos positivos y de contraste. Charles Tilly ordenó los usos de la comparación según lo que buscan: mostrar la particularidad de un caso, encontrar una regla común, explicar variaciones o situar casos como partes de un mismo sistema mayor (Tilly, 1984). Y Adam Przeworski y Henry Teune plantearon un ideal más exigente, en el que los nombres propios de los países deberían poder sustituirse por las variables que explican en qué difieren (Przeworski y Teune, 1970).

La distinción tiene consecuencias prácticas para nuestro caso conductor. Si trato la crisis del XVII como un solo sistema conectado por plata, guerra y comercio, Castilla y el Perú son partes de un mismo objeto y no pueden contarse como dos confirmaciones independientes. Si la trato como una muestra de sociedades sometidas a presiones parecidas, puedo comparar variaciones, pero debo responder por la dependencia entre ellas, el problema que desarrolla [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md).

### Frontera: qué añade la cliodinámica y qué hereda

Frente a la cliometría clásica, la cliodinámica cambia tres acentos. Desplaza el centro desde los mercados hacia la estabilidad política y la escala de los Estados. Prefiere sistemas con retroalimentación, en los que la causa de hoy es en parte consecuencia del resultado de ayer (una guerra sube los impuestos y los impuestos preparan la guerra siguiente), a los cálculos llamados de equilibrio parcial, que estudian un solo mercado, el del transporte por ejemplo, suponiendo que todo lo demás se queda quieto. Y aspira a comparar a través de milenios y continentes, mientras que buena parte de la cliometría se ha concentrado en economías modernas con fuentes densas.

De la tradición anterior hereda casi todos los problemas. Hereda el de la dependencia contrafactual, porque un modelo dinámico que afirma que sin sobreproducción de élites no habría habido guerra civil está haciendo un contrafactual. Hereda el de la medición con pérdida de sentido, agravado cuando conceptos como legitimidad o cohesión se convierten en índices. Y hereda el de la autoridad: un gráfico de un modelo puede persuadir más de lo que su evidencia justifica.

Hay también una oportunidad heredada. La cliometría desarrolló, a golpes de polémica, normas útiles: publicar los datos, documentar la construcción de cada serie, invitar a la réplica, separar el resultado robusto del que depende de un parámetro. Un proyecto cliodinámico que adopte esas normas desde el primer día se ahorra la mitad de las críticas merecidas. El bloque [B12](../B12-investigacion-y-proyecto-integrador/README.md) y la clase [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md) vuelven sobre ellas en forma de protocolo.

## 🧮 Ejemplo trabajado

![Ahorro social del ferrocarril según la elasticidad de la demanda](../../assets/diagramas/clases/C002-ejemplo.svg)

Calcularemos el ahorro social de un ferrocarril **ficticio**, el que une el puerto de Santa Inés con la región minera de Cerro Alto. Todas las cifras son inventadas.

**Paso 1. Datos.** En el año de referencia el ferrocarril transporta 60.000 toneladas a lo largo de 300 kilómetros, es decir, $Q_1 = 18$ millones de toneladas-kilómetro. Su coste en recursos es $p_1 = 0{,}10$ pesos por tonelada-kilómetro. La mejor alternativa, recuas de mulas, cuesta $p_0 = 0{,}50$. El producto regional se estima en 48 millones de pesos.

**Paso 2. Cota con demanda perfectamente inelástica.** Si sin ferrocarril se hubiera transportado exactamente lo mismo, el ahorro es

$$
S_0 = (p_0 - p_1)\,Q_1 = 0{,}40 \times 18\,000\,000 = 7\,200\,000 \text{ pesos},
$$

que equivale al 15 % del producto regional. Con esta cifra alguien escribiría que el ferrocarril fue indispensable.

**Paso 3. Permitir que la demanda responda.** El cálculo anterior tiene algo sospechoso: supone que, con un flete cinco veces más caro, la gente habría enviado exactamente la misma carga. A 0,50 pesos parte de ella no se habría movido; los minerales de baja ley se habrían quedado en la montaña, porque llevarlos costaría más de lo que valen. Contar esas toneladas como ahorro completo infla el resultado.

Necesitamos entonces saber cuánto baja la cantidad cuando sube el precio. A esa sensibilidad se la llama *elasticidad* y se escribe $\varepsilon$ (épsilon): con $\varepsilon=0$ la gente envía lo mismo cueste lo que cueste (demanda perfectamente inelástica, el paso 2) y con $\varepsilon=1$ un flete 1 % más caro reduce la carga alrededor de un 1 %. La relación entre precio y cantidad es la curva de demanda; supondremos que tiene elasticidad constante, $Q(p)=Q_1 (p/p_1)^{-\varepsilon}$. El ahorro es la suma de lo que se ahorra en cada tramo de precio, contando en cada uno solo la carga que se habría movido a ese precio. Esa suma es un área bajo la curva, y eso es lo que escribe la integral:

$$
S(\varepsilon)=\int_{p_1}^{p_0} Q_1\left(\frac{p}{p_1}\right)^{-\varepsilon} dp .
$$

No necesitas saber integrar para seguir, porque el resultado tiene fórmula cerrada. Para $\varepsilon \neq 1$ esto da $\frac{Q_1 p_1}{1-\varepsilon}\left[(p_0/p_1)^{1-\varepsilon}-1\right]$, y para $\varepsilon = 1$ da $Q_1 p_1 \ln(p_0/p_1)$.

**Paso 4. Calcular en el rango plausible.** Con $Q_1p_1 = 1{,}8$ millones y $p_0/p_1=5$:

| Elasticidad | Ahorro (millones de pesos) | % del producto regional |
|---|---|---|
| 0 | 7,20 | 15,0 |
| 0,5 | 4,45 | 9,3 |
| 1 | 2,90 | 6,0 |
| 1,5 | 1,99 | 4,1 |

La misma evidencia sobre costes produce un resultado que va del 4 % al 15 % según un parámetro que no hemos observado.

**Paso 5. Buscar evidencia sobre el supuesto crítico.** Supongamos que en el archivo ficticio de la compañía aparece una huelga que interrumpió el servicio durante un año previo a la renovación de tarifas, y que la carga bajada en mula ese año fue de 8 millones de toneladas-kilómetro. Si tomamos ese punto como $Q(p_0)$, la elasticidad implícita es

$$
\varepsilon = \frac{\ln(18/8)}{\ln 5} \approx 0{,}50 .
$$

El episodio es imperfecto —en el corto plazo la gente puede aguantar costes que no soportaría por décadas, lo que sugiere que la elasticidad de largo plazo sería mayor—, pero convierte un parámetro arbitrario en uno acotado por una observación.

**Paso 6. Redactar.** «El ahorro social del ferrocarril ficticio se sitúa en torno al 9 % del producto regional con la elasticidad inferida de la interrupción de servicio; es menor si la respuesta de largo plazo es más elástica. La cifra no incluye efectos sobre localización, fiscalidad ni composición social de la región». La última frase forma parte del resultado. Omitirla convertiría una medida del coste de transporte en un juicio sobre la importancia histórica del ferrocarril.

## 💻 Práctica en código

El programa generaliza el cálculo anterior con un análisis de sensibilidad. En lugar de elegir un valor para cada supuesto, sortea los tres parámetros inciertos (coste de la alternativa, elasticidad y producto regional) miles de veces, cada vez con valores distintos dentro de rangos declarados, y examina la distribución del resultado. Después mide qué parámetro es responsable de la mayor parte de la dispersión, fijando cada uno en su valor central y observando cuánto se estrecha el intervalo.

```python
import math, random

Q1, P1 = 18_000_000, 0.10
rangos = {"p0": (0.35, 0.65), "eps": (0.0, 1.5), "pib": (40e6, 56e6)}

def porcentaje(p0, eps, pib):
    r = p0 / P1
    if abs(1 - eps) < 1e-9:
        s = Q1 * P1 * math.log(r)
    else:
        s = Q1 * P1 * (r ** (1 - eps) - 1) / (1 - eps)
    return 100 * s / pib

def simular(fijar=None, n=40000):
    rng = random.Random(2)
    out = []
    for _ in range(n):
        x = {k: rng.uniform(a, b) for k, (a, b) in rangos.items()}
        if fijar:
            a, b = rangos[fijar]
            x[fijar] = (a + b) / 2
        out.append(porcentaje(**x))
    out.sort()
    return out[n // 20], out[n // 2], out[-n // 20]

lo, med, hi = simular()
base = hi - lo
print(f"Todo incierto : mediana {med:5.1f} %   banda 90 %: {lo:5.1f} - {hi:5.1f}")
for k in rangos:
    l, m, h = simular(fijar=k)
    print(f"Fijando {k:6s}: mediana {m:5.1f} %   banda 90 %: {l:5.1f} - {h:5.1f}"
          f"   reduccion del ancho {100 * (1 - (h - l) / base):5.1f} %")
```

La primera línea de la salida muestra el resultado que debería figurar en un artículo honesto: una mediana acompañada de una banda ancha. Las tres líneas siguientes contestan una pregunta de política de investigación: **en qué conviene gastar el próximo mes de archivo**. Fijar la elasticidad reduce el ancho de la banda mucho más que fijar el coste de las mulas o afinar el producto regional. Un investigador que dedicase ese mes a mejorar la estimación del producto regional trabajaría con gran esfuerzo sobre el parámetro que menos cambia la conclusión.

Ten presente qué significa la banda. No es un intervalo de confianza: proviene de rangos uniformes e independientes que hemos decidido nosotros. Cambia el rango de `eps` a `(0.3, 0.8)`, que sería lo defendible si el episodio de la huelga se considerara fiable, y observa cómo se desplazan mediana y amplitud. Después introduce dependencia, haciendo que la elasticidad sea mayor cuando `p0` es mayor, y razona si la banda debería ensancharse o estrecharse antes de ejecutarlo.

## ⚖️ Qué sostiene la evidencia y qué no

Podemos estar bastante seguros de que calcular ha servido para tumbar afirmaciones que se repetían sin ninguna magnitud detrás. Después de Conrad y Meyer y de la literatura posterior es muy difícil sostener que la esclavitud estadounidense fuera un mal negocio para los esclavistas en vísperas de la guerra civil. Y después de Fogel es difícil sostener que ninguna alternativa habría permitido en Estados Unidos un crecimiento comparable al que se asocia con el ferrocarril. En ambos casos la confianza viene de lo mismo: la afirmación original implicaba una cifra, alguien la calculó y la cifra no estaba donde debía.

La confianza baja cuando pasamos del sentido del resultado a su valor exacto, porque un ahorro social depende de la alternativa que elijas, de la elasticidad y del año de referencia. Donde las alternativas de transporte eran malas, la historia es otra: John Coatsworth estimó para el México porfiriano ahorros sociales grandes en relación con el producto (Coatsworth, 1979), y William Summerhill encontró contribuciones sustanciales en Brasil (Summerhill, 2003). Quien hubiera trasladado la conclusión de Fogel a América Latina se habría equivocado.

Se discute, y con buenas razones, si este tipo de cálculo captura lo importante. Un ferrocarril puede concentrar industrias en una ciudad, dar al Estado la capacidad de mover tropas o reordenar coaliciones políticas, y nada de eso aparece en una diferencia de fletes. Se discute además cuánto sirven palabras como productividad o eficiencia en sociedades basadas en trabajo forzado, sea esclavitud, mita o encomienda. Y la comparación de pocos casos tiene su propio punto débil: a diseños como el de Skocpol se les ha objetado que, con tres casos positivos y muchas causas candidatas, caben varias explicaciones distintas y que la elección de los contrastes influye en cuál gana.

Lo que ninguno de estos trabajos autoriza a decir es que exista un método soberano. Las críticas decisivas a *Time on the Cross* combinaron econometría con crítica de fuentes, y sin la segunda muchos errores habrían pasado inadvertidos. Tampoco autoriza el rechazo en bloque de los números: cualquier historiador que escriba «la mayoría», «aumentó» o «fue excepcional» ya está haciendo una afirmación cuantitativa, ponga o no una tabla.

## 🌎 Desde Chile y América Latina

América Latina no recibió pasivamente estos debates. La crítica estructuralista y la teoría de la dependencia produjeron su propia síntesis de historia, economía y sociología, cuya obra más influyente fue escrita en buena parte en Santiago: Fernando Henrique Cardoso y Enzo Faletto, vinculados al ILPES, propusieron explicar las trayectorias de desarrollo por la articulación entre inserción externa y alianzas internas de clase, sin reducirlas a ninguna de las dos (Cardoso y Faletto, 1969). Poco después, Ciro Cardoso y Héctor Pérez Brignoli sistematizaron para estudiantes de la región los métodos de la historia demográfica, económica y social, incluida la historia serial (Cardoso y Pérez Brignoli, 1976).

La historia económica cuantitativa sobre la región creció después en diálogo con la cliometría, a menudo discutiendo sus conclusiones de origen. El trabajo de Coatsworth sobre los obstáculos al crecimiento en el México del siglo XIX combinó transporte e instituciones como explicación del atraso relativo (Coatsworth, 1978), y ofrece un buen modelo de cómo una magnitud puede servir a un argumento político e institucional sin sustituirlo.

Chile tiene una infraestructura de datos inusualmente buena para este tipo de ejercicios. La compilación de José Díaz, Rolf Lüders y Gert Wagner reúne series históricas de producto, fiscalidad, precios, comercio y población para dos siglos de vida republicana (Díaz et al., 2016). Su existencia abarata mucho la cliometría chilena y crea un riesgo nuevo: usar una serie reconstruida como si fuese observada. Para buena parte del siglo XIX, valores que aparecen en una celda anual son resultado de interpolaciones, empalmes y supuestos documentados por los autores. Antes de estimar un quiebre o una correlación con esas series hay que leer cómo se construyó el tramo pertinente, porque un método de empalme puede fabricar exactamente la suavidad o el salto que se pretende explicar.

## 🛠️ Taller y ejercicios

**Taller: la mesa de los cuatro lectores.** Elige una afirmación causal sobre historia latinoamericana de no más de tres líneas (por ejemplo, sobre la plata, el salitre o las reformas borbónicas). Siéntate a leerla cuatro veces, una con cada personaje del caso de apertura, y escribe para cada uno un párrafo o dos: cuál es su pregunta principal, qué fuente o dato pediría y qué resultado le haría abandonar la afirmación. Con esas cuatro lecturas delante, redacta un único diseño de investigación de dos páginas que satisfaga la objeción más fuerte de al menos tres de ellos, y di por escrito qué objeción queda sin contestar y por qué. Si lo haces con otras personas, tomen un personaje cada una y negocien el diseño final.

**Ejercicio 1 (básico).** Asigna a cada pregunta el enfoque más adecuado: (a) ¿qué entendían por «servicio personal» los indígenas que litigaban en la Audiencia?; (b) ¿cuánto redujo un puerto nuevo el coste de exportar trigo?; (c) ¿por qué unas provincias se levantaron en la década de 1850 y otras no?

<details>
<summary>Solución</summary>

(a) Historia interpretativa y crítica de fuentes judiciales: el objeto es un significado, y cuantificar ocurrencias de la expresión puede ayudar pero no lo resuelve. (b) Cliometría: es una pregunta de magnitud con contrafactual natural, el coste por la mejor ruta alternativa. (c) Sociología histórica comparada: la pregunta es sobre variación entre casos cercanos, y exige medir los mismos rasgos en provincias con y sin levantamiento.

</details>

**Ejercicio 2 (básico-intermedio).** Un ferrocarril transporta 10 millones de toneladas-kilómetro a 0,08 pesos. La alternativa cuesta 0,24. El producto regional es de 20 millones. Calcula el ahorro social con elasticidad 0 y con elasticidad 1.

<details>
<summary>Solución</summary>

Con elasticidad 0: $(0{,}24-0{,}08)\times 10$ millones $=1{,}6$ millones, el 8 % del producto. Con elasticidad 1: $10\text{ millones}\times 0{,}08\times\ln 3\approx 0{,}88$ millones, alrededor del 4,4 %. El cálculo inelástico casi duplica al de elasticidad unitaria.

</details>

**Ejercicio 3 (intermedio).** Explica por qué un índice de productividad definido como producto dividido por insumos valorados a precios de mercado puede mostrar mayor «eficiencia» en una hacienda con trabajo coactivo que en una con trabajo libre, incluso si la técnica es idéntica.

<details>
<summary>Solución</summary>

Si la coacción permite extraer más horas o más esfuerzo por persona y el insumo trabajo se cuenta por número de personas, o se valora al coste de subsistencia impuesto, el denominador no registra el esfuerzo adicional ni su coste para quien lo soporta. El producto sube y el insumo medido no, de modo que el índice sube. La «eficiencia» medida es en parte una transferencia forzada. Una medición alternativa debe valorar el trabajo al salario que habría sido necesario para obtener ese esfuerzo voluntariamente, cantidad que puede ser muy alta.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un estudio compara cinco virreinatos y audiencias del siglo XVII y encuentra que todos los que sufrieron caída de remesas de plata tuvieron conflictos fiscales. Formula dos objeciones de diseño: una relativa a la independencia de los casos y otra a la variación.

<details>
<summary>Solución</summary>

Independencia: las unidades pertenecen a un mismo sistema imperial, comparten rey, guerras y órdenes fiscales, de modo que una decisión tomada en Madrid puede producir conflicto en todas a la vez; el número efectivo de observaciones es mucho menor que cinco. Variación: si todas sufrieron caída de remesas, no hay casos con la causa ausente y no puede saberse si habría habido conflicto igualmente. Se necesitan unidades o décadas sin caída, medidas con la misma regla.

</details>

**Ejercicio 5 (avanzado).** Reformula la tesis «la sobreproducción de élites causó la guerra civil inglesa» como un contrafactual calculable en principio. Indica qué se cambia, qué se mantiene fijo y por qué mantener fijo el resto puede ser problemático en un sistema con retroalimentación.

<details>
<summary>Solución</summary>

Se cambia el número de aspirantes a posiciones de élite por cargo disponible, fijándolo en su nivel de, por ejemplo, 1580. Se intenta mantener fijos el régimen fiscal, la estructura religiosa y la composición de la corona. La dificultad es que en la teoría esas variables dependen de la propia competencia entre élites: menos aspirantes habría cambiado la venta de honores, los ingresos asociados y quizá la política religiosa de facción. Mantenerlas fijas describe un mundo incoherente con el mecanismo, y dejarlas variar exige un modelo completo cuyos parámetros son inciertos. El contrafactual dinámico es legítimo, pero su respuesta es condicional al modelo entero y debe reportarse como distribución bajo varias especificaciones.

</details>

## ⚠️ Errores frecuentes

**Tomar el ahorro social por importancia histórica.** El ahorro social responde cuánto habría costado el mismo servicio por otra vía. Una línea férrea puede tener un ahorro modesto y haber reordenado por completo la geografía política de una región.

**Usar series reconstruidas como observaciones.** Interpolar entre dos censos y después estudiar la varianza anual de la serie resultante es analizar el procedimiento de interpolación.

**Importar el parámetro junto con el método.** Que el ferrocarril tuviera un ahorro bajo en un país con ríos navegables no informa sobre el altiplano. El método viaja; la estimación, no.

**Caricaturizar al rival disciplinar.** «Los historiadores solo cuentan anécdotas» y «los economistas solo cuentan dinero» son frases que ahorran leer la mejor versión del otro campo y garantizan repetir errores que ese campo ya había señalado.

**Comparar casos conectados como si fueran réplicas.** Provincias de un mismo imperio, economías unidas por el mismo metal o Estados que copian sus leyes entre sí comparten historia. Contarlos como experimentos independientes infla la confianza.

**Esconder la decisión moral dentro de la definición.** Elegir qué cuenta como coste, qué como producto y qué como bienestar es una decisión sustantiva. Presentarla como un tecnicismo impide discutirla.

## ✅ Autoevaluación y rúbrica

Imagina que los cuatro lectores del comienzo te toman examen a ti. Con la clase cerrada, escribe qué les contestarías:

1. ¿Qué pregunta contesta el ahorro social y qué pregunta se le suele atribuir indebidamente?
2. ¿Por qué el supuesto de demanda inelástica tiende a exagerar el ahorro cuando la diferencia de costes es grande?
3. Distingue los tres niveles de la polémica sobre *Time on the Cross* e indica cuál no se resuelve con más datos.
4. ¿Qué diferencia hay entre tratar la crisis del XVII como un sistema y tratarla como una muestra de casos?
5. Nombra una norma de trabajo que la cliodinámica debería heredar de la cliometría y un riesgo que hereda con ella.
6. Escribe la objeción más fuerte que un historiador interpretativo haría a tu propio tema de investigación cuantificado.

El diseño del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Ajuste entre pregunta y método | 25 % | Método elegido por familiaridad | Método justificado | Compara con la mejor alternativa y explica qué se pierde |
| Contrafactual o diseño comparado | 25 % | Implícito | Explícito en qué varía y qué se fija | Discute la coherencia de mantener fijo el resto |
| Fuentes y medición | 20 % | Cifras sin procedencia | Procedencia y regla declaradas | Distingue valores observados de reconstruidos |
| Sensibilidad | 15 % | Un solo valor | Rango del resultado | Identifica el supuesto que más conviene investigar |
| Trato de la objeción rival | 15 % | Caricatura | Objeción seria | Objeción que su autor firmaría, con respuesta parcial |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La cliodinámica no partió de cero: se apoya en al menos tres tradiciones anteriores.
> - Una serie exige que los datos midan lo mismo a lo largo del tiempo; juntar cifras sueltas no basta.
> - La cliometría es historia económica con teoría y medición explícitas.
> - Que algo ahorre poca plata no significa que haya importado poco.
> - Un resultado obtenido en un país no se traslada automáticamente a otro.
>
> **Si te quedas con una sola idea:** casi todos los errores caros de este oficio ya los cometió alguien y están por escrito.
>
> 💡 **Tip:** No trates de memorizar autores. Para cada tradición quédate con dos cosas: qué aportó y qué le criticaron.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Conrad, A. H., Meyer, J. R. (1958). *The economics of slavery in the ante bellum South*. Journal of Political Economy. — Texto fundacional de la cliometría. Leer preguntando qué se volvió decidible y qué quedó fuera al escribir la pregunta como problema de inversión.
- Fogel, R. W. (1964). *Railroads and American Economic Growth: Essays in Econometric History*. Johns Hopkins Press. — El contrafactual clásico. Empezar por el planteamiento del axioma de indispensabilidad y seguir la construcción de la alternativa.
- Fogel, R. W., Engerman, S. L. (1974). *Time on the Cross: The Economics of American Negro Slavery*. Little, Brown. — Obra central de la polémica. Leer siempre junto con sus críticos, con atención a cómo se define eficiencia.
- David, P. A., Gutman, H. G., Sutch, R., et al. (1976). *Reckoning with Slavery: A Critical Study in the Quantitative History of American Negro Slavery*. Oxford University Press. — La respuesta crítica. Elegir un capítulo sobre fuentes y otro sobre productividad.
- Fogel, R. W., Elton, G. R. (1983). *Which Road to the Past? Two Views of History*. Yale University Press. — Dos concepciones de la disciplina defendidas por sus protagonistas. Leer como mapa de desacuerdos.
- McCloskey, D. N. (1978). *The achievements of the cliometric school*. The Journal of Economic History. — Balance favorable desde dentro. Útil para ver qué considera logro un cliómetra.
- Braudel, F. (1958). *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations. — Programa de la historia de larga duración. Leer preguntando qué pide la historia a las ciencias sociales y qué les ofrece.
- Hobsbawm, E. J. (1954). *The General Crisis of the European Economy in the 17th Century*. Past & Present. — La crisis argumentada con historia económica previa a la cliometría. Observar la función que cumplen las cifras.
- de Vries, J. (2009). *The economic crisis of the seventeenth century after fifty years*. Journal of Interdisciplinary History. — Revisión desde la historia económica cuantitativa. Leer la discusión sobre divergencia regional.
- Elliott, J. H. (1969). *Revolution and continuity in early modern Europe*. Past & Present. — Advertencia contra explicar las revoluciones sin las concepciones de los actores. Leer como objeción a modelos puramente estructurales.
- North, D. C. (1990). *Institutions, Institutional Change and Economic Performance*. Cambridge University Press. — Marco institucional. Empezar por la definición de institución y preguntar cómo se mediría en el siglo XVII.
- Skocpol, T. (1979). *States and Social Revolutions: A Comparative Analysis of France, Russia, and China*. Cambridge University Press. — Diseño comparativo de pocos casos. Leer la introducción metodológica.
- Tilly, C. (1984). *Big Structures, Large Processes, Huge Comparisons*. Russell Sage Foundation. — Tipología de usos de la comparación. Útil para clasificar el propio proyecto.
- Przeworski, A., Teune, H. (1970). *The Logic of Comparative Social Inquiry*. Wiley-Interscience. — El ideal de sustituir nombres propios por variables. Leer los primeros capítulos.
- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Puente entre sociología histórica y cliodinámica. Leer preguntando en qué se distingue su diseño del de Skocpol.
- Coatsworth, J. H. (1978). *Obstacles to economic growth in nineteenth-century Mexico*. The American Historical Review. — Magnitudes e instituciones en un caso latinoamericano. Leer la descomposición del atraso.
- Coatsworth, J. H. (1979). *Indispensable railroads in a backward economy: The case of Mexico*. The Journal of Economic History. — El contrapunto mexicano a Fogel. Comparar la alternativa de transporte disponible en cada país.
- Summerhill, W. R. (2003). *Order Against Progress: Government, Foreign Investment, and Railroads in Brazil, 1854-1913*. Stanford University Press. — Ahorro social e intervención estatal en Brasil. Leer los capítulos de estimación.
- Cardoso, F. H., Faletto, E. (1969). *Dependencia y desarrollo en América Latina*. Siglo XXI. — Síntesis latinoamericana de historia y ciencias sociales. Leer preguntando qué evidencia contaría contra su tipología.
- Cardoso, C. F. S., Pérez Brignoli, H. (1976). *Los métodos de la historia*. Crítica. — Manual regional de historia demográfica, económica y social. Consultar los capítulos sobre historia serial.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: La República en cifras*. Ediciones UC. — Estadísticas históricas chilenas. Antes de usar una serie, leer la nota sobre su construcción.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C001 · Introducción a la cliodinámica](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C003 · Periodización y escalas temporales →](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
