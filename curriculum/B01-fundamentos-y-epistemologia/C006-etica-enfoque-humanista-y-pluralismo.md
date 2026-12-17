<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C005 · Epistemología, falsación y predicción](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C073 · De Ibn Jaldún a Turchin: genealogía de las leyes de la historia →](../B01-fundamentos-y-epistemologia/C073-de-ibn-jaldun-a-turchin.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
<!-- /nav -->

# C006 · Ética, enfoque humanista y pluralismo

> **Bloque:** [B01 · Fundamentos y epistemología](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la falacia ecológica y los sesgos de registro están firmemente establecidos, pero qué papel legítimo tienen los valores en la investigación y qué usos de un modelo de inestabilidad son aceptables son cuestiones normativas en disputa.

![Bucle de retroalimentación: un mapa de riesgo atrae vigilancia, la vigilancia produce registros y los registros confirman el mapa](../../assets/diagramas/clases/C006.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** Del cuidado que hay que tener al medir conflictos y sufrimiento. Un índice de riesgo de rebelión puede terminar usándose para vigilar a personas, y los archivos dejan fuera a mucha gente. La clase te enseña a ver esos riesgos antes de publicar un número.
>
> **Piénsalo así.** Piensa en un profesor que solo pasa lista en la mañana. Si después informa que los alumnos de la tarde nunca faltan, el problema no está en los alumnos: está en lo que su registro no puede ver. Y alguien podría tomar decisiones sobre ellos con ese dato.
>
> **Al terminar vas a poder** detectar a quién puede dañar un análisis, qué voces faltan en sus fuentes y qué conclusiones sobre personas no se pueden sacar de datos por territorio.
<!-- /intro -->

## 🏛️ Caso de apertura

Haz un experimento mental. Es 1630 y eres asesor de un virrey en Lima. Por algún milagro dispones de las herramientas de este programa: regresiones, índices compuestos, modelos estructural-demográficos. El virrey te pide un mapa que ordene los corregimientos del Perú según su riesgo de alboroto en los próximos diez años.

Te pones a trabajar con lo que hay. Los tumultos que conoces son los que alguna autoridad registró, y registran más los distritos con más funcionarios, más curas y más pleitos. La «presión» la mides con tributo adeudado, que es alto donde la población huyó y la tasa no se ajustó. La «cohesión de élites» la conoces por las cartas de españoles, de modo que la política de los caciques entra solo cuando inquieta a un español. Incluyes la proporción de población indígena porque mejora el ajuste.

El mapa queda listo y es bastante bueno prediciendo el registro. El virrey lo agradece y actúa: más visitas, más guarniciones y revisitas tributarias en los distritos rojos. En esos distritos aparecen, por consiguiente, más incidentes registrados. Cinco años después repites el ejercicio y el modelo se confirma.

Detente y enumera qué ha ocurrido. Has inferido peligrosidad de personas a partir de tasas de distritos. Has convertido la densidad de vigilancia en riesgo. Has tratado el punto de vista del acreedor fiscal como medida neutral de presión. Has producido un instrumento cuyo uso altera los datos con que será evaluado. Y has contestado, con gran competencia técnica, la pregunta del virrey, sin preguntar qué habría querido saber una madre de un ayllu sujeto a la mita de Potosí, para quien la variable relevante quizá era cuántos de los hombres que se iban volvían.

El ejercicio es anacrónico a propósito, pero ninguno de sus problemas lo es. Cada uno tiene una versión actual en sistemas de alerta temprana, índices de fragilidad estatal y modelos policiales predictivos. La clase les pone nombre y propone qué hacer.

## 🎯 Propósito

Lo perturbador de esa historia es que en ningún momento hizo falta ser mala persona ni calcular mal. Hiciste bien tu trabajo, y el resultado fue una lista de pueblos que vigilar. Cualquiera que aprenda a medir presión social o riesgo de inestabilidad está aprendiendo, lo quiera o no, a construir instrumentos de ese tipo, y por eso esta clase va en el primer bloque y antes de tus primeros datos.

Lo que vas a practicar es **preguntarte qué puede salir mal antes de empezar**, y hacerlo por separado en tres lugares. Puede fallar lo que *sabes*: creer algo sobre las personas cuando tus datos solo hablan de provincias, o tomar por realidad lo que le interesó anotar a quien llevaba el registro. Puede fallar lo que les haces a las personas *descritas*: quién queda fuera de la tabla, quién queda expuesto en ella. Y puede fallar el *uso*: qué hará con tu índice alguien con poder. Separarlos importa porque se arreglan distinto. Borrar los nombres de una base de datos no corrige una inferencia falsa, y corregir la inferencia no impide que un gobierno use el mapa para mandar tropas.

Vas a llevar una idea más, que se malentiende con facilidad: el pluralismo. Una misma crisis admite varias descripciones verdaderas. Que bajara la recaudación pudo ser un desastre para la hacienda real y, para una comunidad andina, un respiro o una catástrofe, según qué se le estuviera cobrando. Admitir eso no te obliga a aceptar cualquier cosa, y en el ejemplo trabajado vas a encontrar una conclusión con aspecto científico que es, sencillamente, falsa.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** riesgos epistémicos, humanos y de uso en un diseño cliodinámico concreto.
2. **Explicar y calcular** un caso de falacia ecológica con una tabla de agregados e individuos.
3. **Simular** un bucle de retroalimentación entre vigilancia y registro, e interpretar su resultado.
4. **Reconstruir** el argumento del riesgo inductivo sobre el papel de los valores en la ciencia y su mejor objeción.
5. **Aplicar** los principios FAIR y CARE a un conjunto de datos históricos, señalando dónde entran en tensión.
6. **Identificar** silencios de archivo en una fuente y proponer qué puede y qué no puede hacerse con ellos.
7. **Redactar** una ficha de uso responsable para un índice o modelo propio.

**Prerrequisitos:** [C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md) a [C005](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md). La soberanía sobre datos de pueblos originarios se profundiza en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) y la construcción de índices en [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md).

## 🧩 Conceptos clave

**Falacia ecológica.** Es atribuirles a las personas algo que solo sabes de los grupos o territorios donde viven. Si las provincias con más inmigrantes tienen más delitos, no se sigue que los inmigrantes delincan más: puede que vivan en provincias donde delinque más todo el mundo. William Robinson mostró con censos estadounidenses que la relación entre lugares y la relación entre personas pueden ser muy distintas e incluso de signo opuesto (Robinson, 1950). La alarma debe sonarte cuando la conclusión habla de gente y la tabla solo tiene porcentajes por provincia. Decir «las provincias con pan caro tuvieron más motines» está bien, porque empieza y termina en provincias.

**Silencio de archivo.** Es la ausencia *sistemática* de ciertas personas o hechos en las fuentes y en los relatos hechos con ellas. Piensa en una hacienda cuyos libros anotan cada fanega de trigo durante un siglo y ni una vez lo que dijeron quienes la cosecharon. Para reconocer uno, pregúntate en qué momento se produjo (al escribir, al archivar, al buscar o al contar) y a quién le tocó. Eso lo distingue de una simple laguna: si una inundación se llevó un legajo sin importarle qué decía, hay un hueco, pero nadie fue silenciado.

**Riesgo inductivo.** Con evidencia incompleta siempre puedes equivocarte en dos sentidos, dando por cierto lo falso o por falso lo cierto, y los dos errores no le cuestan lo mismo a la misma gente. Si publicas que en un valle viene violencia étnica y te equivocas, lo pagan quienes quedaron marcados; si callas y viene, lo pagan quienes no fueron protegidos. Tomar eso en cuenta para decidir *cuánta evidencia vas a exigir* es razonar sobre riesgo inductivo. Es muy distinto de creer un resultado porque te gusta, que es simple sesgo.

**Retroalimentación de vigilancia.** Es un círculo: el modelo dice que un barrio es peligroso, se manda más policía, la policía registra más delitos porque está ahí para verlos y esos registros le dan la razón al modelo. Se reconoce preguntando si la probabilidad de que un hecho *entre en los datos* depende de lo que se predijo antes para ese lugar. Con un modelo de sequías no ocurre: por mucho que mires una región, no va a llover menos en ella.

**Gobernanza de datos.** Es la respuesta a la pregunta «¿quién decide sobre estos datos?»: quién puede autorizar que se recojan, quién puede limitar un uso, quién puede pedir que algo se retire. Imagina los expedientes de tierras de una comunidad mapuche, con nombres de abuelos de gente viva. Ponerles una licencia abierta resuelve si un investigador los puede copiar y deja intacta la otra cuestión, si esa comunidad tenía algo que decir.

**Uso dual.** Un mismo resultado puede servir para prevenir y para reprimir, como un mapa de lugares con riesgo de protesta, que le sirve a quien planifica ambulancias y a quien planifica detenciones. De casi cualquier conocimiento se puede imaginar un mal uso, así que la pregunta útil tiene que ser concreta: qué usuario verosímil, haciendo qué, causaría qué daño, y qué parte de tu producto, con ese nivel de detalle, se lo facilita.

## 📖 Desarrollo

### Origen intelectual: ver como un Estado

La estadística social nació en gran medida como saber de Estado, y esa procedencia importa. Alain Desrosières reconstruyó cómo la producción de categorías y promedios fue inseparable de la construcción de administraciones capaces de actuar sobre poblaciones: contar exige convenir equivalencias, y convenir equivalencias es un acto a la vez técnico y político (Desrosières, 1993). James C. Scott generalizó el argumento con su noción de legibilidad: los Estados simplifican prácticas locales complejas para poder gravarlas, reclutarlas y gobernarlas, y algunas de sus peores catástrofes provienen de actuar sobre la simplificación como si fuese la realidad (Scott, 1998).

Para la cliodinámica la consecuencia es incómoda y útil. Sus datos de larga duración son, en proporción abrumadora, subproductos de la legibilidad estatal: censos, tributos, causas criminales, crónicas de corte, registros militares. Un modelo entrenado con ellos tenderá a ver como un Estado. Verá con nitidez la recaudación y borrosamente la economía doméstica; verá la rebelión armada y apenas la evasión, la huida o la negociación; y tratará como orden la ausencia de incidentes registrados.

Theodore Porter añade la otra cara. La autoridad de los números creció en parte porque permiten a funcionarios con poder débil o contestado decidir de manera que parezca impersonal: la objetividad mecánica es una tecnología de confianza entre extraños (Porter, 1995). Esto explica por qué un índice cuantitativo puede tener más consecuencias que un ensayo que diga lo mismo. Se le puede obedecer sin hacerse responsable.

### El mecanismo: dónde entra el daño

Es útil recorrer la cadena completa de un proyecto y marcar en cada eslabón el riesgo característico.

```mermaid
flowchart TD
    A["Vida social"] --> B["Fuente producida por algún actor"]
    B -->|Silencio de origen| C["Archivo conservado"]
    C -->|Silencio de archivo| D["Codificación en variables"]
    D -->|Categorías del codificador| E["Modelo o índice"]
    E -->|Falacia ecológica| F["Publicación"]
    F -->|Pérdida de matices| G["Uso por terceros"]
    G -->|Uso dual| H["Decisiones sobre personas"]
    H -->|Retroalimentación| B
    I["Comunidades descritas"] -.->|Consulta y gobernanza| D
    I -.->|Derecho a objetar| F
    J["Revisión externa"] -.->|Auditoría| E
```

Dos rasgos del diagrama merecen atención. El primero es que la mayor parte de los daños ocurre lejos del momento de estimar el modelo, que es donde se concentra la formación técnica habitual. El segundo es la flecha que cierra el circuito: cuando el producto se usa para decidir, las decisiones se vuelven parte del proceso generador de las fuentes futuras. Kristian Lum y William Isaac mostraron este mecanismo para la policía predictiva: un algoritmo alimentado con registros policiales de drogas tendía a devolver a la policía a los barrios ya sobrevigilados, aunque estimaciones independientes situaban el consumo de manera mucho más repartida (Lum e Isaac, 2016).

### Medición: silencios que no se arreglan con imputación

Michel-Rolph Trouillot distinguió cuatro momentos en que se producen silencios: al crear los hechos en fuentes, al reunirlas en archivos, al recuperarlas en narraciones y al asignarles significado retrospectivo en la historia (Trouillot, 1995). La tipología es directamente operativa para quien construye un conjunto de datos, porque cada momento admite un remedio distinto.

Contra el silencio de fuente se puede, a veces, triangular con materiales producidos por otros actores o por ningún actor: peticiones, litigios iniciados desde abajo, arqueología, restos óseos, toponimia. Contra el silencio de archivo se puede documentar qué fondos se consultaron y cuáles existen sin consultar. Contra el silencio de recuperación se puede revisar el vocabulario de búsqueda: quien rastrea «rebelión» no encontrará lo que la autoridad llamó «embriaguez». Y contra el silencio de significado solo cabe explicitar la pregunta desde la que se cuenta.

Lo que no resuelve ninguno de esos problemas es la imputación, que es el nombre estadístico de rellenar los huecos de una tabla con valores estimados. Rellenar valores faltantes con un modelo entrenado sobre los valores observados reproduce para los ausentes la experiencia de los presentes. Si las provincias sin registro de violencia carecen de él porque no quedaba nadie que denunciara, asignarles la media de las provincias con escribano es lo contrario de corregir el sesgo. El tratamiento técnico de los faltantes ocupa [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md).

### Variantes: qué lugar tienen los valores

Sobre el papel de los valores en la investigación hay al menos tres posiciones serias, y conviene conocer cada una en su forma fuerte.

La primera defiende un **ideal de neutralidad**: los valores pueden guiar qué preguntas se hacen y qué métodos son moralmente permisibles, pero no deben intervenir en la evaluación de si la evidencia sostiene una hipótesis. Su mejor argumento es la confianza pública: si los científicos ajustan sus estándares de prueba según los resultados que consideran deseables, nadie que no comparta sus valores tiene razones para creerles.

La segunda es la del **riesgo inductivo**, desarrollada con especial claridad por Heather Douglas. Toda aceptación de una hipótesis con evidencia incierta implica elegir cuánto riesgo de error tolerar, y cuando los errores dañan a personas, los científicos tienen la responsabilidad moral ordinaria de considerarlo; los valores actúan legítimamente en un papel indirecto, fijando cuánta evidencia basta, y nunca directo, sustituyendo a la evidencia (Douglas, 2009). Aplicado aquí: el umbral para publicar que cierta región tiene alto riesgo de violencia étnica debería ser más exigente que el umbral para publicar que tuvo un invierno frío.

La tercera es la **objetividad social** de Helen Longino. Ningún individuo puede depurar por introspección los supuestos que comparte con su entorno; la objetividad es una propiedad de comunidades que tienen foros de crítica, estándares públicos, receptividad real a las objeciones y una distribución de la autoridad intelectual suficientemente igualitaria (Longino, 1990). De ahí se sigue que incluir a investigadores y conocedores situados de otra manera mejora la calidad epistémica, además de ser más justo. Este es el fundamento del pluralismo que propone la clase.

La mejor objeción conjunta a la segunda y la tercera posición es que proporcionan coartadas. Quien no quiera aceptar un resultado incómodo siempre podrá elevar su umbral o alegar que falta una perspectiva. La respuesta razonable es exigir simetría: los umbrales y los requisitos de inclusión se declaran antes de conocer el signo del resultado, con la misma lógica del preregistro de [C005](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md).

### Frontera: gobernanza, apertura y prevención

El movimiento de ciencia abierta ha formulado los principios FAIR, que piden datos localizables, accesibles, interoperables y reutilizables (Wilkinson et al., 2016). Para la cliodinámica son valiosísimos: sin datos abiertos no habría sido posible la corrección estudiada en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md). Desde los movimientos de soberanía de datos indígenas se respondió que un marco centrado en facilitar la circulación ignora relaciones de poder e historias de extracción, y se propusieron los principios CARE: beneficio colectivo, autoridad para controlar, responsabilidad y ética (Carroll et al., 2020). Linda Tuhiwai Smith había dado antes a esa crítica su formulación más influyente, al mostrar la investigación misma como una práctica ligada al colonialismo para muchos pueblos que fueron su objeto (Smith, 1999).

FAIR y CARE no son incompatibles, pero entran en tensión en casos concretos: coordenadas de sitios sagrados, genealogías, registros de personas perseguidas con descendientes vivos. Un protocolo maduro puede publicar metadatos abiertos con acceso mediado a los microdatos, agregar a una resolución que impida localizar comunidades y establecer un procedimiento de objeción.

El último problema de frontera es el de la prevención. La justificación habitual de modelar la inestabilidad es evitarla. Es una buena justificación y es incompleta, porque «estabilidad» no es un valor neutro: una dictadura puede ser estable y muchas conquistas de derechos pasaron por momentos de inestabilidad alta. Un modelo que optimiza la ausencia de protesta recomienda, sin decirlo, represión eficaz. Por eso la variable objetivo merece más escrutinio ético que cualquier otra: anticipar muertes por violencia política es una finalidad distinta de anticipar movilización. Cathy O'Neil ha mostrado en otros dominios cómo modelos opacos, de gran escala y sin mecanismo de corrección convierten elecciones de este tipo en daño sostenido (O'Neil, 2016), y propuestas como las fichas de modelo de Margaret Mitchell y coautoras ofrecen un formato práctico para declarar usos previstos, usos desaconsejados y desempeño por subgrupos (Mitchell et al., 2019).

## 🧮 Ejemplo trabajado

![Participación en tumultos por grupo en cuatro provincias ficticias: la tasa indígena es menor en todas aunque el agregado sube con la población indígena](../../assets/diagramas/clases/C006-ejemplo.svg)

Un analista quiere saber si la población indígena tuvo mayor propensión a participar en tumultos en un reino **ficticio**. Dispone primero de agregados provinciales. Todas las cifras son inventadas, y las cuatro provincias tienen 100.000 adultos cada una.

**Paso 1. Lo que ve con agregados.**

| Provincia | % indígena (ficticio) | % que participó en tumultos (ficticio) |
|---|---|---|
| Alta | 10 | 3,8 |
| Media | 30 | 8,8 |
| Baja | 50 | 13,0 |
| Costa | 70 | 16,4 |

A más población indígena, más participación, sin excepción.

**Paso 2. La regresión ecológica.** Lo que haría casi cualquier analista es trazar la recta que mejor pasa por esos cuatro puntos (el método de mínimos cuadrados de [C001](../B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md)). Se la llama *ecológica* porque sus puntos son territorios. Con $x$ el porcentaje indígena e $y$ el de participación, se obtiene

$$
\hat y = 2{,}1 + 0{,}21\,x .
$$

Si el analista lee la recta como conducta individual, la extrapola a sus extremos: una población sin indígenas participaría al 2,1 % y una enteramente indígena al 23,1 %. El titular estaría escrito: «los indígenas tenían once veces más probabilidad de amotinarse».

**Paso 3. Abrir las provincias.** Aparece después un padrón de procesados que permite calcular tasas por grupo dentro de cada provincia:

| Provincia | Tasa indígena | Tasa no indígena |
|---|---|---|
| Alta | 2 % | 4 % |
| Media | 6 % | 10 % |
| Baja | 10 % | 16 % |
| Costa | 14 % | 22 % |

Se puede verificar que reproducen los agregados. En Media, por ejemplo, $0{,}30\times 6 + 0{,}70\times 10 = 8{,}8$. **En las cuatro provincias la tasa indígena es menor que la no indígena.**

**Paso 4. Agregar a individuos.** Hay $160\,000$ adultos indígenas. Entre ellos participaron $200+1\,800+5\,000+9\,800=16\,800$, el 10,5 %. Hay $240\,000$ adultos no indígenas y participaron $3\,600+7\,000+8\,000+6\,600=25\,200$, también el 10,5 %. En el conjunto del reino las dos tasas coinciden exactamente.

**Paso 5. Explicar la discrepancia.** Hay algo en las provincias con más población indígena que eleva la participación de *todos* sus habitantes: en nuestro mundo ficticio, una mita minera y la guarnición que la acompaña. La composición étnica está correlacionada con ese factor contextual, y la regresión ecológica le atribuye a la etnia lo que corresponde al régimen de trabajo. Tenemos tres respuestas a tres preguntas: entre provincias, asociación fuertemente positiva; entre personas del reino, ninguna diferencia; entre personas de una misma provincia, diferencia negativa.

**Paso 6. Añadir la capa del registro y redactar.** El padrón es de *procesados*. Si la justicia perseguía con distinto celo a unos y a otros, incluso las tasas del paso 3 miden en parte la conducta de los jueces. La formulación responsable es: «En el reino ficticio, la participación procesada fue mayor en provincias con mita minera. Los datos no sostienen que la población indígena fuese más propensa a participar; dentro de cada provincia sus tasas de procesamiento fueron menores, y no puede separarse conducta de persecución con esta fuente». Publicada solo la recta del paso 2, el mismo proyecto habría puesto en circulación un estereotipo con aspecto de hallazgo.

## 💻 Práctica en código

El programa simula la retroalimentación de vigilancia del caso de apertura. Cinco distritos tienen **exactamente la misma tasa verdadera** de incidentes. El primer año, uno de ellos tiene algo más de funcionarios que los otros. Cada año la autoridad reparte sus agentes según los incidentes registrados el año anterior, y un incidente solo se registra con una probabilidad que crece con los agentes presentes. El programa compara esa política con otra que reparte los agentes por igual.

```python
import random

D, AGENTES, INCIDENTES = 5, 100, 400

def registrar(rng, agentes):
    obs = []
    for a in agentes:
        p = min(0.95, 0.02 * a)
        obs.append(sum(rng.random() < p for _ in range(INCIDENTES)))
    return obs

def repartir(obs, sensibilidad):
    pesos = [(o + 1) ** sensibilidad for o in obs]
    total = sum(pesos)
    return [AGENTES * w / total for w in pesos]

def correr(sensibilidad, anos=15, semilla=6):
    rng = random.Random(semilla)
    agentes = [28, 18, 18, 18, 18]          # ventaja inicial del distrito A
    historia = []
    for _ in range(anos):
        obs = registrar(rng, agentes)
        historia.append(obs)
        agentes = repartir(obs, sensibilidad)
    return historia

for nombre, s in [("reparto igualitario", 0.0),
                  ("reparto proporcional", 1.0),
                  ("reparto reactivo", 1.6)]:
    h = correr(s)
    print(f"--- {nombre} (tasa verdadera identica en A..E)")
    for ano in (0, 4, 9, 14):
        tot = sum(h[ano])
        partes = "  ".join(f"{d}:{100 * o / tot:5.1f}%" for d, o in zip("ABCDE", h[ano]))
        print(f"  ano {ano + 1:2d}  {partes}")
```

En los tres escenarios el primer año muestra al distrito A con más incidentes registrados, únicamente porque tenía más agentes. Con reparto igualitario, la diferencia desaparece desde el segundo año y las cinco proporciones oscilan alrededor del 20 %. Con reparto proporcional, la ventaja inicial no se corrige: el sistema carece de fuerza que lo devuelva a la verdad y la distribución deriva. Con reparto reactivo, que sobrerresponde a los distritos que encabezan la tabla, la concentración se amplifica hasta que un distrito acapara la mayor parte de los incidentes registrados. **Un analista que recibiera solo esos registros concluiría, con excelente ajuste, que ese distrito es intrínsecamente conflictivo.**

Haz tres variaciones. Cambia la semilla y comprueba si el distrito que termina dominando es siempre A. Añade una auditoría que cada cinco años mida la tasa verdadera con una muestra independiente y reinicie el reparto. Y discute qué columna habría que añadir a un conjunto de datos histórico para que un investigador futuro pudiese detectar este proceso.

## ⚖️ Qué sostiene la evidencia y qué no

Podemos estar seguros de que una relación entre provincias no autoriza, por sí sola, a concluir nada sobre personas. El resultado de Robinson tiene más de setenta años (Robinson, 1950) y no depende de su país ni de su época: es aritmética, como comprobaste con las cuatro provincias, y afecta de lleno a cualquier panel de provincias o de Estados.

También estamos bastante seguros del mecanismo del bucle. Lo que se registra depende de dónde miran las instituciones, y si una predicción decide dónde miran, la predicción puede fabricar su propia confirmación. Se ve con toda claridad en la simulación y hay evidencia empírica para sistemas actuales (Lum e Isaac, 2016). Lo que no sabemos de antemano es cuánto pesó en *tu* archivo del siglo XVII o del XIX; eso hay que investigarlo cada vez.

La confianza es más moderada cuando decimos que equipos diversos y conocedores locales detectan mejor los errores de codificación y de categorías. Hay un argumento filosófico fuerte (Longino, 1990) y muchos ejemplos de historiadores que encontraron algo nuevo solo al cambiar de fuentes y de preguntas, pero hay muy poca medición sistemática de cuánto mejora por esa vía una base de datos cliodinámica.

Dos cuestiones siguen abiertas entre gente seria. Una es qué lugar pueden tener los valores al aceptar una hipótesis: el argumento del riesgo inductivo está muy extendido en la filosofía de la ciencia reciente (Douglas, 2009), y sus críticos temen que borre la diferencia entre establecer un hecho y decidir una política. La otra es cómo equilibrar apertura y control. FAIR y CARE se pueden combinar en muchos casos y chocan en otros (Wilkinson et al., 2016; Carroll et al., 2020), y nadie tiene una regla general para cuando una comunidad restringe justo los materiales que harían falta para replicar un resultado publicado.

Y conviene no llevarse de aquí tres conclusiones que la evidencia no permite. Cuantificar no es de por sí deshumanizador: contar muertos, desaparecidos o personas esclavizadas ha sido muchas veces un acto de memoria y de justicia. Una ficha ética no arregla un diseño malo. Y que las fuentes estén sesgadas no vuelve iguales todas las interpretaciones: la lectura ingenua de la recta, la de «once veces más», es falsa, y decirlo forma parte de un pluralismo responsable.

## 🌎 Desde Chile y América Latina

En Chile, la relación entre números, Estado y personas tiene una densidad particular. La ocupación de la Araucanía fue también una empresa de legibilidad: mensuras, títulos de merced, censos y cartografía que convirtieron un territorio gobernado de otro modo en predios y población contables. José Bengoa reconstruyó ese proceso y sus consecuencias para el pueblo mapuche, haciendo un uso extenso de testimonios y memoria además de la documentación estatal (Bengoa, 1985). Un panel cliodinámico sobre conflictividad en la región que tomara como fuente única partes militares y prensa de la época codificaría la resistencia como desorden y el despojo como pacificación.

La segunda referencia obligada es la violencia de la dictadura iniciada en 1973. Allí el recuento —nombres, fechas, lugares, modos— fue obra de organismos de derechos humanos, de familiares y después de comisiones de verdad, contra una política activa de producción de silencio. Es el mejor contraejemplo disponible a la idea de que contar sea una operación de dominación por naturaleza. Y enseña a la vez los límites de una serie: una cifra de víctimas es un piso documentado bajo reglas de calificación, y su distribución regional refleja también dónde hubo quién denunciara.

Para el caso conductor del bloque, el siglo XVII americano obliga a preguntar de quién era la crisis. John TePaske y Herbert Klein leyeron la coyuntura novohispana desde las cuentas de las cajas reales (TePaske y Klein, 1981), una fuente excelente para preguntas fiscales. Una caída de remesas a la metrópoli y un aumento de la retención local de recursos son el mismo movimiento contable visto desde dos lugares, y ninguno de los dos informa por sí solo sobre la carga de trabajo de una comunidad tributaria. Declarar el punto de vista de cada indicador es, en historia colonial, un requisito de validez antes que un gesto de cortesía.

## 🛠️ Taller y ejercicios

**Taller: la ficha de uso responsable.** Inventa un índice, por ejemplo «índice de tensión comunal por provincia, 1880–1930». Antes de escribir nada sobre él, míralo desde cuatro sillas, una después de otra: la de quien lo construyó, la de una persona de una comunidad descrita, la del funcionario que quiere usarlo y la de un revisor metodológico. Anota desde cada una qué te preocupa y qué pedirías. Con esas notas, redacta una ficha de dos páginas con siete campos: pregunta y variable objetivo; fuentes y quién las produjo; inferencias autorizadas y prohibidas; sesgos de registro conocidos y su dirección probable; resolución a la que se publicará; usos desaconsejados con un ejemplo concreto de daño; procedimiento de objeción y corrección. La ficha debe incluir al menos una decisión de diseño que cambiaste después de sentarte en otra silla. Si lo haces con otras personas, que cada una ocupe una silla distinta.

**Ejercicio 1 (básico).** Clasifica cada problema como epistémico, humano o de uso: (a) se infiere que los mineros eran más violentos porque los distritos mineros tuvieron más homicidios registrados; (b) una base de datos publica los nombres de familias procesadas por idolatría, con descendientes identificables; (c) una policía adopta un índice académico de riesgo de protesta para asignar fuerzas especiales.

<details>
<summary>Solución</summary>

(a) Epistémico: falacia ecológica, con posible sesgo de registro añadido. (b) Humano, con dimensión de gobernanza: afecta la dignidad y la privacidad de personas vinculadas, incluso si la inferencia estadística es impecable. (c) De uso: el índice se emplea para una finalidad que puede dañar derechos y que, además, generará retroalimentación en los datos futuros.

</details>

**Ejercicio 2 (básico-intermedio).** Dos provincias tienen igual número de adultos. En la primera, 20 % son migrantes, con tasa de arresto de 3 % para migrantes y 5 % para nativos. En la segunda, 80 % son migrantes, con tasas de 12 % y 18 %. Calcula la tasa provincial de cada una y la tasa de cada grupo en el conjunto. ¿Qué inferencia sugerirían los agregados?

<details>
<summary>Solución</summary>

Primera provincia: $0{,}2\times3+0{,}8\times5=4{,}6\,\%$. Segunda: $0{,}8\times12+0{,}2\times18=13{,}2\,\%$. Los agregados sugieren que más migración va con muchos más arrestos, aunque en ambas provincias los migrantes son arrestados menos. En el conjunto, la tasa de migrantes es $(0{,}2\times3+0{,}8\times12)/1=10{,}2\,\%$ y la de nativos $(0{,}8\times5+0{,}2\times18)/1=7{,}6\,\%$. Aquí incluso la comparación agrupada invierte la relación intraprovincial, porque los migrantes se concentran en la provincia donde se arresta mucho a todos: es la paradoja de Simpson.

</details>

**Ejercicio 3 (intermedio).** Toma la frase de una fuente colonial imaginaria: «En el pueblo no hubo novedad alguna este año, fuera de haberse huido cuarenta indios tributarios». Localiza silencios de al menos dos de los cuatro tipos de Trouillot y propón qué fuente adicional buscarías.

<details>
<summary>Solución</summary>

Silencio de fuente: el documento registra la huida como pérdida de tributarios y calla sus causas, a las mujeres y los niños que pudieron irse y la voz de quienes se fueron. Silencio de recuperación o de codificación: un investigador que filtre por «rebelión» o «tumulto» clasificará el año como tranquilo, cuando la huida puede ser una forma mayor de resistencia. Fuentes adicionales: registros parroquiales de los lugares de destino, pleitos sobre rebaja de tasa, peticiones de caciques y padrones posteriores.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un equipo estima que cierta región tiene 60 % de probabilidad de violencia intercomunitaria grave en cinco años. Aplica el argumento del riesgo inductivo para decidir entre publicar un mapa municipal nominativo, publicar un informe metodológico sin mapa o no publicar. Explica qué parte de tu respuesta es empírica y cuál valorativa.

<details>
<summary>Solución</summary>

Es empírico estimar la incertidumbre del 60 %, la calibración del modelo, quién accedería al mapa y si existen antecedentes de usos estigmatizantes. Es valorativo ponderar un falso positivo que marca municipios, desvía inversión o justifica represión frente a un falso negativo que deja sin preparar una respuesta humanitaria. Una solución defendible es el informe metodológico público con resultados territoriales entregados bajo protocolo a organismos con mandato preventivo y control externo. No publicar nada también tiene riesgo inductivo, de modo que no puede presentarse como la opción neutral.

</details>

**Ejercicio 5 (avanzado).** Diseña una política de publicación para una base de datos de litigios de tierras mapuche de 1880 a 1930 que satisfaga razonablemente FAIR y CARE. Identifica un punto en que no pueden satisfacerse por completo a la vez y di cómo decidirías.

<details>
<summary>Solución</summary>

Metadatos abiertos con identificadores persistentes, diccionario de variables y código público (FAIR); convenio previo con organizaciones y comunidades pertinentes, acuerdo sobre categorías, devolución de resultados y comité con capacidad real de restringir campos (CARE). El punto de tensión: la geolocalización precisa y los nombres de linajes son necesarios para replicar el emparejamiento de expedientes y pueden exponer reclamaciones vivas o información reservada. Una decisión razonable es el acceso mediado a esos campos, con solicitud evaluada por el comité y un entorno seguro para replicadores, aceptando por escrito que ello reduce la reutilización.

</details>

## ⚠️ Errores frecuentes

**Leer coeficientes territoriales como psicología de grupos.** Pasar de «las provincias con más X tuvieron más Y» a «las personas X hacen más Y» es la falacia ecológica, y es especialmente dañina cuando X es una categoría étnica, religiosa o migratoria.

**Tomar la ausencia de registro por ausencia de conflicto.** Regiones sin escribanos, sin prensa o bajo censura aparecen pacíficas. El cero debe distinguirse del no observado desde la codificación.

**Optimizar la estabilidad sin preguntar de qué orden.** Elegir «ausencia de protesta» como resultado deseable incorpora una posición política sustantiva en la función objetivo.

**Dejar la ética para la sección final.** La mayor parte de las decisiones con consecuencias se toma al elegir fuentes, categorías y resolución. Cuando se llega a redactar las limitaciones, ya están tomadas.

**Confundir pluralismo con relativismo.** Admitir varias descripciones verdaderas de una crisis no obliga a tratar como aceptable una inferencia inválida o una fuente falsificada.

**Creer que anonimizar es agregar nombres falsos.** En comunidades pequeñas, la combinación de fecha, lugar y oficio identifica a una persona. La protección se evalúa sobre la combinación de campos.

## ✅ Autoevaluación y rúbrica

Vuelve por un momento a ser el asesor del virrey, ahora sabiendo lo que sabes. Sin releer, escribe qué contestarías si te preguntaran esto:

1. Explica con los números del ejemplo trabajado cómo puede ser positiva la asociación entre provincias y negativa la diferencia dentro de ellas.
2. ¿Por qué imputar valores faltantes puede agravar un silencio de archivo?
3. Reconstruye el argumento del riesgo inductivo en tres premisas y formula su mejor objeción.
4. ¿Qué pregunta contestan los principios CARE que los principios FAIR dejan abierta?
5. ¿Qué habría que registrar, año a año, para poder detectar más tarde una retroalimentación de vigilancia como la de la práctica?
6. Propón una variable objetivo alternativa a «número de protestas» para un modelo de prevención y justifica el cambio.

La ficha de uso responsable se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Inferencias autorizadas y prohibidas | 25 % | No se distinguen | Lista explícita | Incluye el nivel de agregación y un contraejemplo |
| Sesgos de registro | 20 % | Mención genérica | Sesgos concretos | Dirección probable y forma de comprobarla |
| Variable objetivo | 15 % | Se da por neutral | Se justifica | Se compara con una alternativa menos riesgosa |
| Usos y daños | 25 % | Advertencia retórica | Usuario y daño concretos | Cambia una decisión de diseño a raíz de ello |
| Gobernanza y corrección | 15 % | Ausente | Procedimiento de objeción | Define quién puede restringir o retirar, y cómo |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Lo que se mide de una provincia no dice cómo se comporta cada persona que vive ahí.
> - Que no haya registro de un conflicto no significa que no lo hubiera.
> - Un índice de riesgo puede convertirse en una herramienta contra la gente medida.
> - Querer «estabilidad» obliga a preguntar de qué orden y para quién.
> - Detrás de una serie de muertes hay personas, y la forma de contarla importa.
>
> **Si te quedas con una sola idea:** ningún número sobre personas es solo un número: pregúntate quién falta y quién podría usarlo.
>
> 💡 **Tip:** Frente a cada ejemplo, hazte dos preguntas: ¿quién produjo este registro? y ¿qué le pasa a la gente descrita si esto se publica?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Robinson, W. S. (1950). *Ecological correlations and the behavior of individuals*. American Sociological Review. — El artículo fundacional sobre la falacia ecológica. Rehacer mentalmente su primer ejemplo antes de seguir.
- Scott, J. C. (1998). *Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed*. Yale University Press. — Legibilidad y simplificación estatal. Leer la primera parte pensando en un conjunto de datos propio.
- Desrosières, A. (1993). *La politique des grands nombres: Histoire de la raison statistique*. La Découverte. — Historia de la estadística como práctica de Estado y ciencia. Ir a los capítulos sobre categorías.
- Porter, T. M. (1995). *Trust in Numbers: The Pursuit of Objectivity in Science and Public Life*. Princeton University Press. — Por qué los números tienen autoridad. Leer preguntando quién se exime de responsabilidad al usar un índice.
- Trouillot, M. R. (1995). *Silencing the Past: Power and the Production of History*. Beacon Press. — Los cuatro momentos del silencio. Empezar por el primer capítulo.
- Douglas, H. E. (2009). *Science, Policy, and the Value-Free Ideal*. University of Pittsburgh Press. — Riesgo inductivo y papeles directo e indirecto de los valores. Leer antes de escribir un umbral de decisión.
- Longino, H. E. (1990). *Science as Social Knowledge: Values and Objectivity in Scientific Inquiry*. Princeton University Press. — Objetividad como propiedad de comunidades críticas. Ir al capítulo sobre valores y objetividad.
- Smith, L. T. (1999). *Decolonizing Methodologies: Research and Indigenous Peoples*. Zed Books. — Crítica de la investigación desde los pueblos investigados. Leer la primera parte con un proyecto concreto en mente.
- Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Principios de datos reutilizables. Usar como lista de comprobación técnica.
- Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). *The CARE Principles for Indigenous Data Governance*. Data Science Journal. — El complemento desde la soberanía indígena. Leer junto con el anterior y buscar los puntos de fricción.
- Lum, K., Isaac, W. (2016). *To predict and serve?*. Significance. — Retroalimentación en policía predictiva, explicada con claridad. Leer antes de la práctica en código.
- O'Neil, C. (2016). *Weapons of Math Destruction: How Big Data Increases Inequality and Threatens Democracy*. Crown. — Daños de modelos opacos a escala. Leer preguntando qué criterios aplicarían a un índice de inestabilidad.
- Mitchell, M., Wu, S., Zaldivar, A., et al. (2019). *Model Cards for Model Reporting*. Proceedings of the Conference on Fairness, Accountability, and Transparency. — Formato para documentar usos y límites. Adaptarlo en el taller.
- Bengoa, J. (1985). *Historia del pueblo mapuche: Siglos XIX y XX*. Ediciones Sur. — Despojo, ocupación y memoria. Leer preguntando qué vería y qué no vería un panel construido con fuentes estatales.
- TePaske, J. J., Klein, H. S. (1981). *The seventeenth-century crisis in New Spain: Myth or reality?*. Past & Present. — La crisis vista desde las cuentas reales. Preguntar de quién es la crisis que ese indicador puede registrar.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C005 · Epistemología, falsación y predicción](../B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md) | [Bloque B01](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C073 · De Ibn Jaldún a Turchin: genealogía de las leyes de la historia →](../B01-fundamentos-y-epistemologia/C073-de-ibn-jaldun-a-turchin.md) |

🧪 **Práctica del bloque B01:** [Laboratorio](../../labs/B01.md) · [Notebook](../../notebooks/B01.md) · [Evaluación](../../evaluacion/B01.md)
