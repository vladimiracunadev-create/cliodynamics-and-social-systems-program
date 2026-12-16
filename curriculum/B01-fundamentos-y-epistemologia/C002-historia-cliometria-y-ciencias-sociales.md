<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C001 · Introducción a la cliodinámica](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C003 · Periodización y escalas temporales →](../B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C002 · Historia, cliometría y ciencias sociales

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la cuantificación y la teoría explícita han corregido afirmaciones históricas importantes, pero varios de sus resultados más célebres dependen de supuestos contrafactuales y de decisiones de medición que siguen discutiéndose.

![Mapa de la clase C002](../../assets/diagramas/clases/C002.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De quiénes intentaron esto antes: historiadores que armaron series largas de precios, economistas que llevaron la estadística al archivo y sociólogos que compararon revoluciones. La clase revisa qué les resultó y en qué se cayeron, para que no repitas sus tropiezos.
>
> **Piénsalo así.** Es como entrar a trabajar a una panadería con cincuenta años de historia. Antes de inventar tu receta te conviene preguntar qué probaron los anteriores, qué se les quemó y por qué dejaron de hacer ciertas cosas.
>
> **Al terminar vas a poder** reconocer de qué tradición viene un argumento cuantitativo sobre el pasado y qué debilidades típicas trae consigo.
<!-- /intro -->

## 🎯 Propósito

La cliodinámica llegó tarde a una conversación que ya tenía medio siglo. Antes de que alguien escribiera ciclos seculares como sistemas de ecuaciones, la cliometría había llevado la teoría económica y la estadística al archivo, la historia serial francesa había construido series de precios y diezmos, y la sociología histórica había comparado revoluciones con métodos explícitos. Cada una de esas tradiciones resolvió algunos problemas, creó otros y sostuvo polémicas cuyas lecciones son baratas de aprender leyendo y muy caras de aprender cometiéndolas de nuevo.

La decisión de investigación que esta clase habilita es **elegir el diseño adecuado al tipo de pregunta**. Ante «¿cuánto importó el ferrocarril?», «¿por qué hubo revolución aquí y no allá?», «¿qué significaba la deuda para un campesino de 1640?» y «¿existe un patrón recurrente de crisis fiscal en Estados agrarios?», la herramienta correcta es distinta. Las cuatro son preguntas legítimas. Aplicar a la tercera el aparato de la primera produce cifras sin objeto, y aplicar a la primera el aparato de la tercera produce prosa sin magnitud.

El hilo conductor sigue siendo la crisis general del siglo XVII. Veremos cómo la interrogan un historiador interpretativo, un cliómetra, un sociólogo comparativista y un cliodinamista, qué considera cada uno una respuesta y qué le reprocharía a los otros tres. Aprenderás además una técnica central de la cliometría, el cálculo contrafactual de ahorro social, con suficiente detalle para rehacerla y para atacarla.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Situar** la historia interpretativa, la historia serial, la cliometría, la sociología histórica comparada y la cliodinámica por sus preguntas y sus criterios de prueba.
2. **Reconstruir** el argumento contrafactual de Fogel sobre los ferrocarriles y señalar sus supuestos decisivos.
3. **Calcular** un ahorro social bajo distintas elasticidades de demanda e interpretar el rango resultante.
4. **Explicar** qué enseñó la polémica en torno a *Time on the Cross* sobre la relación entre medición, teoría y juicio moral.
5. **Aplicar** la distinción entre comparar para generalizar, comparar para contrastar contextos y comparar para identificar causas.
6. **Asignar** un diseño de investigación a una pregunta histórica dada y justificar la elección frente a la mejor alternativa.
7. **Redactar** la objeción más fuerte que un historiador haría a un resultado cuantitativo concreto.

**Prerrequisitos:** C001. No se requiere formación en economía; la noción de curva de demanda se explica cuando aparece.

## 🧭 Agenda

| Tramo | Actividad | Minutos |
|---|---|---|
| 1 | Caso de apertura: cuatro lectores de la misma crisis | 20 |
| 2 | Conceptos: serie, contrafactual, comparación, dependencia del supuesto | 25 |
| 3 | Desarrollo: historia serial, cliometría, polémicas, comparación, síntesis | 45 |
| 4 | Ejemplo trabajado: ahorro social de un ferrocarril ficticio | 30 |
| 5 | Balance de evidencia y tradición latinoamericana | 20 |
| 6 | Cierre: asignación del taller | 10 |
| Práctica | Sensibilidad en Python, taller y ejercicios | 120 |

## 🏛️ Caso de apertura

Cuatro personas leen la misma frase: «La crisis del siglo XVII fue provocada por el derrumbe del comercio».

La primera es una historiadora social. Pregunta quién usa la palabra *derrumbe* y desde dónde. Un mercader sevillano que ve reducirse la Carrera de Indias, un tejedor de Leiden y un arriero de Potosí habitan coyunturas distintas. Sospecha que la frase ha tomado el punto de vista de unas fuentes —las de la fiscalidad y el gran comercio atlántico— y lo ha convertido en el punto de vista del siglo. Su exigencia es de crítica de fuentes y de contexto.

El segundo es un cliómetra. Quiere saber qué proporción del producto representaba ese comercio. Si el comercio de larga distancia equivalía a una fracción pequeña de una economía abrumadoramente agraria, incluso una caída muy fuerte tendría un efecto directo limitado sobre el ingreso total, y quien sostenga la frase debe proponer un multiplicador o un canal fiscal que la rescate. Su exigencia es de magnitudes y de contrafactual: qué habría ocurrido con el comercio intacto. Jan de Vries formuló objeciones de este tipo al revisar medio siglo de debate, subrayando que la imagen de contracción general convive mal con trayectorias regionales muy divergentes (de Vries, 2009).

La tercera es una socióloga comparativista. Le interesa la variación: por qué unas monarquías sufrieron revoluciones y otras absorbieron el golpe. Si el comercio cayó para Francia, para Inglaterra y para otros, la caída común no puede explicar resultados diferentes sin una variable que distinga a los casos. Su exigencia es de diseño comparado. J. H. Elliott, desde la historia, había planteado una advertencia afín: revoluciones y continuidades deben explicarse atendiendo a las condiciones políticas y a lo que los propios actores creían posible (Elliott, 1969).

El cuarto es un cliodinamista. Desconfía de la causa única y quiere saber si el comercio, los precios, la población, la fiscalidad y la competencia entre élites se realimentaban. Le interesa además si la misma configuración aparece en otros siglos, porque entonces el XVII sería una instancia de algo más general (Goldstone, 1991). Su exigencia es de mecanismo dinámico y de generalización contrastable.

Ninguno de los cuatro está confundido. Cada exigencia detecta una manera distinta en que la frase original puede ser falsa. La clase consiste en aprender a hacer las cuatro preguntas y a reconocer cuál es la que manda en un problema dado.

## 🧩 Conceptos clave

**Historia serial.** Es la construcción y el análisis de series largas de una magnitud homogénea obtenida de documentos repetitivos. *Definición operacional:* existe una regla explícita que convierte cada documento (un registro de mercado, un libro de diezmos) en una observación fechada y comparable con las anteriores. *Contraejemplo:* veinte cifras de «producción» tomadas de autores distintos, con medidas, territorios e impuestos diferentes, forman una columna y todavía no forman una serie.

**Cliometría.** Es la historia económica que usa teoría económica explícita, medición sistemática e inferencia cuantitativa, incluida la evaluación de contrafactuales. *Definición operacional:* el argumento puede reescribirse como un modelo cuyos parámetros se estiman o se acotan con datos históricos. *Contraejemplo:* un libro de historia económica con abundantes tablas descriptivas y ninguna relación teórica sometida a cálculo es historia cuantitativa, sin ser cliometría en este sentido.

**Contrafactual calculado.** Es la estimación de una magnitud en un mundo que difiere del observado en una condición declarada. *Definición operacional:* se especifica qué se cambia, qué se mantiene fijo y con qué relación se calcula la respuesta. *Contraejemplo:* «sin la plata americana no habría habido capitalismo» no es un contrafactual calculado, porque no dice qué permanece constante ni ofrece procedimiento alguno para derivar la consecuencia.

**Ahorro social.** Es el coste adicional en recursos que una economía habría soportado para obtener el mismo servicio con la mejor tecnología alternativa. *Definición operacional:* cantidad transportada multiplicada por la diferencia de coste unitario entre alternativas, con o sin ajuste por la respuesta de la demanda. *Contraejemplo:* los ingresos totales de una compañía ferroviaria no miden su ahorro social, porque incluyen el pago por recursos que se habrían gastado igualmente.

**Diseño comparativo.** Es la elección deliberada de casos para que sus semejanzas y diferencias hagan un trabajo inferencial. *Definición operacional:* puede decirse qué explicación quedaría debilitada si el segundo caso mostrara cierto valor. *Contraejemplo:* yuxtaponer capítulos sobre tres países sin una pregunta común ni variables medidas de la misma forma produce un volumen colectivo, sin diseño comparativo.

**Dependencia del supuesto.** Es el grado en que la conclusión cambia cuando un supuesto no observado se mueve dentro de su rango plausible. *Definición operacional:* se recalcula el resultado en los extremos del rango y se reporta si cambia el signo o el orden de magnitud. *Contraejemplo:* reportar tres decimales de un resultado que se duplica al cambiar una elasticidad desconocida comunica una precisión que los datos no poseen.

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
    A[Afirmacion: X fue indispensable para Y] --> B[Traducir a magnitud: cuanto de Y se pierde sin X]
    B --> C[Especificar la mejor alternativa a X]
    C --> D[Estimar coste unitario con X y con la alternativa]
    D --> E[Fijar la respuesta de la demanda]
    E --> F[Calcular ahorro social]
    F --> G{Sensibilidad a supuestos}
    G -->|Orden de magnitud estable| H[Conclusion sobre indispensabilidad]
    G -->|Orden de magnitud inestable| I[Reportar rango y supuesto critico]
    I --> J[Buscar evidencia sobre ese supuesto]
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

La distinción tiene consecuencias prácticas para nuestro caso conductor. Si trato la crisis del XVII como un solo sistema conectado por plata, guerra y comercio, Castilla y el Perú son partes de un mismo objeto y no pueden contarse como dos confirmaciones independientes. Si la trato como una muestra de sociedades sometidas a presiones parecidas, puedo comparar variaciones, pero debo responder por la dependencia entre ellas, el problema que desarrolla C080.

### Frontera: qué añade la cliodinámica y qué hereda

Frente a la cliometría clásica, la cliodinámica cambia tres acentos. Desplaza el centro desde los mercados hacia la estabilidad política y la escala de los Estados. Prefiere sistemas con retroalimentación, en los que la causa de hoy es en parte consecuencia del resultado de ayer, a cálculos de equilibrio parcial. Y aspira a comparar a través de milenios y continentes, mientras que buena parte de la cliometría se ha concentrado en economías modernas con fuentes densas.

De la tradición anterior hereda casi todos los problemas. Hereda el de la dependencia contrafactual, porque un modelo dinámico que afirma que sin sobreproducción de élites no habría habido guerra civil está haciendo un contrafactual. Hereda el de la medición con pérdida de sentido, agravado cuando conceptos como legitimidad o cohesión se convierten en índices. Y hereda el de la autoridad: un gráfico de un modelo puede persuadir más de lo que su evidencia justifica.

Hay también una oportunidad heredada. La cliometría desarrolló, a golpes de polémica, normas útiles: publicar los datos, documentar la construcción de cada serie, invitar a la réplica, separar el resultado robusto del que depende de un parámetro. Un proyecto cliodinámico que adopte esas normas desde el primer día se ahorra la mitad de las críticas merecidas. El bloque B12 y la clase C060 vuelven sobre ellas en forma de protocolo.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C002](../../assets/diagramas/clases/C002-ejemplo.svg)

Calcularemos el ahorro social de un ferrocarril **ficticio**, el que une el puerto de Santa Inés con la región minera de Cerro Alto. Todas las cifras son inventadas.

**Paso 1. Datos.** En el año de referencia el ferrocarril transporta 60.000 toneladas a lo largo de 300 kilómetros, es decir, $Q_1 = 18$ millones de toneladas-kilómetro. Su coste en recursos es $p_1 = 0{,}10$ pesos por tonelada-kilómetro. La mejor alternativa, recuas de mulas, cuesta $p_0 = 0{,}50$. El producto regional se estima en 48 millones de pesos.

**Paso 2. Cota con demanda perfectamente inelástica.** Si sin ferrocarril se hubiera transportado exactamente lo mismo, el ahorro es

$$
S_0 = (p_0 - p_1)\,Q_1 = 0{,}40 \times 18\,000\,000 = 7\,200\,000 \text{ pesos},
$$

que equivale al 15 % del producto regional. Con esta cifra alguien escribiría que el ferrocarril fue indispensable.

**Paso 3. Permitir que la demanda responda.** A 0,50 pesos parte de la carga no se habría movido: minerales de baja ley se habrían quedado en la montaña. Supongamos una demanda de elasticidad constante, $Q(p)=Q_1 (p/p_1)^{-\varepsilon}$. El ahorro pertinente es el área bajo la curva de demanda entre los dos precios:

$$
S(\varepsilon)=\int_{p_1}^{p_0} Q_1\left(\frac{p}{p_1}\right)^{-\varepsilon} dp .
$$

Para $\varepsilon \neq 1$ esto da $\frac{Q_1 p_1}{1-\varepsilon}\left[(p_0/p_1)^{1-\varepsilon}-1\right]$, y para $\varepsilon = 1$ da $Q_1 p_1 \ln(p_0/p_1)$.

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

El programa generaliza el cálculo anterior con un análisis de sensibilidad. En lugar de elegir un valor para cada supuesto, sortea los tres parámetros inciertos —coste de la alternativa, elasticidad y producto regional— dentro de rangos declarados y examina la distribución del resultado. Después mide qué parámetro es responsable de la mayor parte de la dispersión, fijando cada uno en su valor central y observando cuánto se estrecha el intervalo.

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

**Sostiene con firmeza** que la cuantificación explícita ha refutado o acotado afirmaciones históricas que se repetían sin magnitud. La idea de que la esclavitud estadounidense fuese un mal negocio para los esclavistas en vísperas de la guerra civil es muy difícil de sostener después de Conrad y Meyer y de la literatura posterior. La tesis de que ninguna alternativa habría permitido un crecimiento comparable al asociado al ferrocarril en Estados Unidos quedó seriamente debilitada por Fogel.

**Sostiene moderadamente** los valores concretos que producen esos ejercicios. Un ahorro social depende de la tecnología alternativa elegida, de la elasticidad y del año de referencia. En economías con malas alternativas de transporte el resultado puede ser muy distinto: para México, John Coatsworth estimó ahorros sociales grandes en relación con el producto durante el Porfiriato (Coatsworth, 1979), y para Brasil William Summerhill encontró también contribuciones sustanciales (Summerhill, 2003). Exportar la conclusión de Fogel a América Latina habría sido un error.

**Es materia de debate** hasta qué punto los contrafactuales de equilibrio parcial capturan la importancia de una innovación o de una institución. Quienes ponen el acento en economías de aglomeración, capacidad estatal o coaliciones políticas sostienen que los efectos principales pueden estar fuera de lo que el cálculo mide. También se discute cuánto pueden viajar categorías como productividad o eficiencia a sociedades basadas en trabajo coactivo, sea esclavitud, mita o encomienda.

**Es materia de debate**, asimismo, la fuerza inferencial de la comparación de pocos casos. Los diseños como el de Skocpol han recibido la objeción de que con tres casos positivos y muchas variables candidatas pueden sostenerse varias configuraciones causales, y de que la elección de los contrastes influye en la respuesta.

**No sostiene** que exista un método soberano. Ninguno de los resultados citados permite concluir que la historia interpretativa sea prescindible: las críticas decisivas a *Time on the Cross* combinaron econometría con crítica de fuentes, y sin la segunda muchos errores habrían pasado inadvertidos. Tampoco sostiene la conclusión opuesta, que toda cuantificación del pasado sea ilegítima. Cualquier historiador que escriba «la mayoría», «aumentó» o «fue excepcional» está haciendo afirmaciones cuantitativas, con o sin tabla.

## 🌎 Desde Chile y América Latina

América Latina no recibió pasivamente estos debates. La crítica estructuralista y la teoría de la dependencia produjeron su propia síntesis de historia, economía y sociología, cuya obra más influyente fue escrita en buena parte en Santiago: Fernando Henrique Cardoso y Enzo Faletto, vinculados al ILPES, propusieron explicar las trayectorias de desarrollo por la articulación entre inserción externa y alianzas internas de clase, sin reducirlas a ninguna de las dos (Cardoso y Faletto, 1969). Poco después, Ciro Cardoso y Héctor Pérez Brignoli sistematizaron para estudiantes de la región los métodos de la historia demográfica, económica y social, incluida la historia serial (Cardoso y Pérez Brignoli, 1976).

La historia económica cuantitativa sobre la región creció después en diálogo con la cliometría, a menudo discutiendo sus conclusiones de origen. El trabajo de Coatsworth sobre los obstáculos al crecimiento en el México del siglo XIX combinó transporte e instituciones como explicación del atraso relativo (Coatsworth, 1978), y ofrece un buen modelo de cómo una magnitud puede servir a un argumento político e institucional sin sustituirlo.

Chile tiene una infraestructura de datos inusualmente buena para este tipo de ejercicios. La compilación de José Díaz, Rolf Lüders y Gert Wagner reúne series históricas de producto, fiscalidad, precios, comercio y población para dos siglos de vida republicana (Díaz et al., 2016). Su existencia abarata mucho la cliometría chilena y crea un riesgo nuevo: usar una serie reconstruida como si fuese observada. Para buena parte del siglo XIX, valores que aparecen en una celda anual son resultado de interpolaciones, empalmes y supuestos documentados por los autores. Antes de estimar un quiebre o una correlación con esas series hay que leer cómo se construyó el tramo pertinente, porque un método de empalme puede fabricar exactamente la suavidad o el salto que se pretende explicar.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en grupos de cuatro): la mesa de los cuatro lectores.** Cada grupo recibe o elige una afirmación causal sobre historia latinoamericana de no más de tres líneas (por ejemplo, sobre la plata, el salitre o las reformas borbónicas). Se asignan los cuatro roles del caso de apertura. Durante cuarenta minutos cada integrante redacta una página con su pregunta principal, la fuente o el dato que pediría y el resultado que le haría abandonar la afirmación. En la segunda hora el grupo debe producir un único diseño de investigación de dos páginas que satisfaga la objeción más fuerte de al menos tres roles, y declarar por escrito qué objeción queda sin contestar y por qué.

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

Responde por escrito, sin consultar la clase:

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
