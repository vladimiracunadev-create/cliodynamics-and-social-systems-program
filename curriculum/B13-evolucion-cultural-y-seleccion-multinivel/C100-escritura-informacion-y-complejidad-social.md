<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C099 · Tecnología militar y difusión de innovaciones](../B13-evolucion-cultural-y-seleccion-multinivel/C099-tecnologia-militar-y-difusion-de-innovaciones.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C101 · Normas, confianza y colapso de la cooperación →](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
<!-- /nav -->

# C100 · Escritura, información y complejidad social

> **Bloque:** [B13 · Evolución cultural y selección multinivel](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — la asociación entre sistemas de registro y sociedades grandes es fuerte, pero se discute si la escritura fue condición, consecuencia o una de varias tecnologías sustituibles, y el propio registro escrito sesga la medición.

![Un khipu esquemático con cuatro cuerdas: registro, transmisión, procesamiento y autenticación](../../assets/diagramas/clases/C100.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De si la escritura fue lo que permitió gobernar a muchísima gente. Para coordinar millones hay que recordar quién debe qué, cuánto grano queda o qué se prometió. La clase examina esa tesis y el problema de medir capacidad de registrar sin reducirla a tener o no un alfabeto; si no, el Estado inca quedaría fuera.
>
> **Piénsalo así.** En un almacén de barrio se puede llevar el fiado en un cuaderno, con palitos en una pizarra o con fichas de colores. Si decides que solo cuenta el cuaderno, vas a concluir que los otros dos almacenes no llevaban cuentas. Y sí las llevaban.
>
> **Al terminar vas a poder** distinguir escritura, notación y registro, y evaluar con cuidado la afirmación de que la escritura hizo posible la complejidad.
<!-- /intro -->

## 🏛️ Caso de apertura

Hacia comienzos del siglo XVI, el Tawantinsuyu coordinaba poblaciones que las estimaciones sitúan en varios millones de personas, con un margen de incertidumbre amplio, a lo largo de un territorio que iba desde el actual sur de Colombia hasta Chile central. Organizaba turnos de trabajo, mantenía caminos y puentes, abastecía depósitos, movilizaba ejércitos y trasladaba poblaciones enteras. Lo hacía sin moneda general, sin vehículos de rueda y **sin un sistema de escritura sobre superficie del tipo que conocían Europa, China o Mesoamérica**.

Lo que tenía era el *khipu*: cordeles anudados en que la posición, el tipo de nudo, el color, la torsión y la relación jerárquica entre cuerdas codificaban información. Que muchos *khipus* registran cantidades en una notación decimal posicional está establecido. Cuánto más registraban, y si algunos codificaban lenguaje, es materia de investigación activa; Gary Urton ha defendido que el sistema contenía oposiciones binarias capaces de sostener una codificación más rica que la numérica (Urton, 2003). Los especialistas en esos registros, los *khipukamayuq*, siguieron siendo consultados por autoridades coloniales, y Frank Salomon documentó en una comunidad de Huarochirí la conservación de cuerdas ligadas al gobierno local hasta tiempos muy recientes (Salomon, 2004).

El caso rompe dos argumentos a la vez. Si la tesis es «sin escritura no hay Estado grande», el Tawantinsuyu es un contraejemplo, salvo que se amplíe la definición de escritura hasta incluirlo, movimiento que hay que hacer abiertamente. Y si la tesis es «la escritura es irrelevante, porque los incas no la tenían», el caso tampoco la sostiene, porque tenían **una tecnología de registro sofisticada, con especialistas, formación y auditoría**.

Lo que el caso sugiere es cambiar la pregunta. En lugar de «¿tenían escritura?», preguntar qué funciones informacionales necesitaba resolver esa escala de cooperación, con qué combinación de soportes, personas y rutinas se resolvieron y a qué costo. Esa reformulación organiza toda la clase.

## 🎯 Propósito

El Tawantinsuyu acaba de arruinar la pregunta cómoda. Si preguntas «¿tenían escritura?», contestas que no y te quedas sin explicar cómo movían tropas, tributos y turnos de trabajo de millones de personas. Así que cambiaremos de pregunta: **¿qué necesita recordar, mover, calcular y certificar una autoridad para sostener la cooperación a esa escala, y con qué lo resolvió cada sociedad?** La escritura pasa a ser una de las respuestas posibles, al lado de cuerdas, sellos, rutinas y personas entrenadas.

Harás tres cosas con esa pregunta. Vas a descomponer la capacidad informacional en cuatro funciones que se pueden buscar por separado en un archivo. Vas a hacer una cuenta muy sencilla sobre por qué agregar pisos a una jerarquía ahorra canales y a la vez deforma las cifras que suben por ella. Y vas a simular una trampa que es fácil pasar por alto: **la variable explicativa es también el instrumento con que miramos**. Sabemos más de las sociedades que escribieron, así que un índice de complejidad puede salir más alto en ellas aunque no fueran más complejas.

Esa trampa reaparece cada vez que trabajas con datos históricos codificados. Ya la rozaste en [C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md), al ver cómo se construye una base como Seshat, y volverás a ella en [C120](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md), cuando se discuta si la complejidad social cabe en un solo número.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** la capacidad informacional en registro, transmisión, procesamiento y autenticación, con indicadores para cada función.
2. **Calcular** cómo cambian los canales de coordinación al pasar de una red completa a una jerarquía.
3. **Evaluar** el caso del *khipu* como contraejemplo a la identificación entre escritura alfabética y administración compleja.
4. **Contrastar** la tesis de la escritura como habilitadora con la tesis de la escritura como consecuencia y con la de la sustituibilidad.
5. **Simular** el sesgo de observabilidad en la relación entre escritura y complejidad medida.
6. **Criticar** la lectura de umbrales informacionales en series de complejidad a gran escala.
7. **Diseñar** una codificación de capacidad informacional para un Estado latinoamericano.

**Prerrequisitos:** Seshat y codificación histórica ([C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)), valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)), matrices y redes ([C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)) y Estado, instituciones y capacidad ([C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)).

## 🧩 Conceptos clave

**Escritura.** Hay dos sentidos y conviene decir siempre en cuál se habla. En sentido estricto, es un sistema de signos gráficos que representa enunciados de una lengua, de modo que se puede registrar cualquier frase. En sentido amplio, es cualquier sistema convencional de registro visible o táctil, como las cuerdas anudadas andinas. Al codificar una sociedad, los dos sentidos se anotan por separado. Una marca de alfarero que identifica quién hizo una vasija es notación, pero no permite registrar un enunciado nuevo, y contarla como escritura en sentido estricto infla la variable.

**Registro.** Es la función de guardar información fuera de la memoria de una persona, de modo que pueda recuperarse más tarde. La prueba práctica es preguntarse si existe un soporte (tablilla, papel, cuerda anudada) que permita reconstruir un dato mucho después de que se fue la persona que lo produjo. Un heraldo que repite de memoria un mensaje al día siguiente transmite, pero no constituye un registro duradero por sí solo; un colegio de recitadores con verificación cruzada entre ellos podría hacerlo.

**Transmisión.** Es la función de mover información de un lugar a otro sin que se pierda lo esencial. Se mide con dos números: cuánto tarda en ir del centro a la periferia y cuántos errores o alteraciones sufre en el camino. No va unida al registro: un archivo magnífico en la capital, sin correos ni caminos para que sus órdenes lleguen, tiene alto registro y baja transmisión.

**Procesamiento.** Es la función de juntar, comparar y calcular con la información reunida, y obtener algo que ningún papel contenía por separado. La señal de que existe son los productos derivados: totales por provincia, balances, proyecciones. Que se conserven miles de contratos privados no implica que el Estado supiera cuánto se comerciaba; para eso alguien tuvo que sumarlos.

**Autenticación.** Es la función de establecer que un registro viene de quien dice haberlo producido y que nadie lo alteró después. Se manifiesta en sellos, firmas, duplicados, testigos o procedimientos de cotejo, y en un foro donde poder impugnarlos. Una lista tributaria que cualquier funcionario puede reescribir sin dejar huella sirve para informar, pero no para sostener compromisos, porque nadie puede probar que dice lo que decía.

**Legibilidad.** Es qué tanto una autoridad puede ver a su población y su territorio, desde el centro, en categorías manejables: este apellido, esta parcela, este tributo. Es una idea de Scott (1998). Se mide viendo qué proporción de las personas, parcelas o flujos aparece identificada en registros centrales con categorías estandarizadas. Lo ilegible para el Estado no es lo ignorante: una comunidad que conoce perfectamente sus derechos de agua por memoria y uso es informacionalmente rica, aunque el Estado no pueda leer nada de ella.

## 📖 Desarrollo

### Origen intelectual: la gran división y sus críticos

En 1963, Jack Goody e Ian Watt publicaron un ensayo de enorme influencia sobre las consecuencias de la alfabetización, donde atribuían a la escritura alfabética efectos profundos sobre la lógica, la historia crítica y la democracia griega (Goody y Watt, 1963). Goody desarrolló después una versión más institucional del argumento: la escritura transforma religión, economía, administración y derecho porque permite listas, contratos, archivos y normas descontextualizadas (Goody, 1986).

La crítica fue vigorosa. Brian Street objetó lo que llamó un modelo autónomo de la alfabetización, que trata la lectoescritura como una técnica con efectos fijos, independiente de quién la controla, con qué fines y en qué relaciones de poder, y propuso un modelo ideológico (Street, 1984). La objeción es importante para la cliodinámica porque se traduce en una advertencia de modelación: **el coeficiente de la escritura no tiene por qué ser constante entre contextos**. La misma técnica puede ampliar la participación en un lugar y concentrar el poder en otro.

En paralelo, la arqueología reconstruyó orígenes. En Mesopotamia, la escritura cuneiforme temprana emerge ligada a la contabilidad, y Denise Schmandt-Besserat defendió que desciende en parte de un sistema milenario de fichas de arcilla para contar bienes, tesis influyente y discutida en sus detalles (Schmandt-Besserat, 1992). En China, los testimonios tempranos abundantes son adivinatorios; en Mesoamérica tienen fuerte componente calendárico, dinástico y monumental. No hay una única función originaria de la que deducir el resto.

### Mecanismo: por qué la información limitaría la escala

El argumento puede formularse en tres pasos. Primero, los intercambios de información necesarios para coordinar crecen con el tamaño. En un grupo de $n$ personas donde todos deben saber algo de todos, el número de relaciones es $n(n-1)/2$: con 10 personas son 45, con 100 son 4.950, es decir, crece con el cuadrado. Segundo, la jerarquía reduce ese número: si cada persona informa a un superior, y cada superior atiende solo a un número limitado de subordinados (su tramo de control), los canales crecen aproximadamente de forma lineal, a cambio de añadir niveles. Tercero, cada nivel añade retraso, pérdida y oportunidades de manipulación, y el registro duradero con autenticación reduce esos tres costos.

De ahí se siguen predicciones. Las técnicas de registro deberían volverse más valiosas cuando aumenta el número de niveles. Los Estados deberían invertir primero en registrar aquello cuya pérdida es más cara, típicamente obligaciones tributarias y laborales. Y debería existir sustitución parcial: donde falta un soporte, se gasta más en personas especializadas, en redundancia o en tramos de control más cortos.

El argumento tiene también una cara política. El registro que permite a un gobernante vigilar a sus recaudadores le permite vigilar a sus súbditos. James Scott ha insistido en que la legibilidad es condición de la tributación, la conscripción y muchos abusos, y en que la simplificación que exige puede destruir conocimiento local del que dependía el funcionamiento real de las cosas (Scott, 1998). En términos del bloque, **la misma capacidad informacional puede sostener cooperación y extracción**.

```mermaid
flowchart TD
    A["Más población bajo una autoridad"] --> B["Más obligaciones que recordar"]
    B --> C{"¿Cómo se resuelve?"}
    C --> D["Más niveles jerárquicos"]
    C --> E["Soportes de registro"]
    C --> F["Especialistas de memoria"]
    D --> G["Retraso y manipulación"]
    E --> H["Menor costo de cotejar"]
    F --> I["Dependencia de personas"]
    G --> E
    H --> J["Mayor escala sostenible"]
    H --> K["Mayor capacidad extractiva"]
    E --> L["Más huellas para el investigador"]
    L --> M["Complejidad medida mayor"]
```

El último tramo del diagrama, de `E` a `M`, no es un efecto sobre la sociedad sino sobre nuestros datos. Conviene dibujarlo siempre.

### Medición: de una casilla a cuatro funciones

La manera habitual de incorporar la escritura a un panel histórico es una variable binaria o una escala ordinal corta. Es barata y destruye casi toda la información pertinente. Una alternativa es codificar por separado las cuatro funciones definidas arriba, con indicadores observables:

| Función | Indicadores posibles | Fuente típica | Riesgo principal |
|---|---|---|---|
| Registro | Listas tributarias, catastros, *khipus* censales | Archivos, hallazgos, testimonios | Conservación diferencial del soporte |
| Transmisión | Postas, correos, tiempos de viaje | Itinerarios, caminos, correspondencia | Confundir infraestructura con uso |
| Procesamiento | Totales agregados, presupuestos, balances | Cuentas centrales | Documentos normativos sin ejecución |
| Autenticación | Sellos, duplicados, escribanos, pleitos | Protocolos, expedientes | Sobrerrepresentar regímenes litigiosos |

Con esta descomposición, el Tawantinsuyu puntúa alto en registro numérico, alto en transmisión por caminos y corredores, sustantivo en procesamiento y discutido en autenticación, en lugar de recibir un cero en «escritura». John Murra había mostrado mucho antes que comprender la economía política andina exige entender cómo se contabilizaban y movilizaban trabajo y bienes en sus propios términos (Murra, 1975).

Un segundo problema de medición es la **difusión de usos**. Que existan escribas no dice cuántas transacciones pasan por escrito. Bruce Trigger, al comparar civilizaciones tempranas, muestra que la extensión social y funcional de la escritura variaba enormemente entre ellas, y que en muchas permaneció confinada a grupos reducidos (Trigger, 2003). Una variable de presencia trata como iguales a una sociedad con cien escribas de templo y a otra con notarios en cada villa.

### Variantes: habilitadora, consecuencia o sustituible

La tesis **habilitadora** dice que ciertas técnicas de registro son condición para superar un umbral de tamaño. Predice que la técnica precede al aumento de escala y que, sin ella o sin un sustituto funcional, las expansiones son inestables.

La tesis de la **consecuencia** invierte la flecha. Las sociedades que ya son grandes generan la demanda, el excedente para mantener especialistas y los conflictos que hacen valioso escribir. Predice que la escritura aparece tras el crecimiento y que sus usos siguen a los problemas administrativos previos.

La tesis de la **sustituibilidad** dice que lo que importa es la función y que existen varias tecnologías capaces de cumplirla. Predice heterogeneidad en los soportes entre Estados de tamaño parecido y regularidad en la presencia de *alguna* solución de registro. El caso andino es su mejor argumento. Su debilidad es el riesgo de infalsabilidad, esto es, de que ningún dato pueda contradecirla: si después de ver un Estado grande siempre se puede encontrar algún «sustituto», la tesis no prohíbe nada. Para darle contenido hay que fijar de antemano qué cuenta como solución.

Las tres pueden ser ciertas en tramos distintos de una misma trayectoria. Por eso el diseño informativo compara **el orden temporal dentro de casos** y la respuesta a choques: qué ocurre con el tamaño administrable cuando se pierde una capacidad informacional, o cuando se adquiere una desde fuera por razones ajenas al crecimiento local.

### Frontera: umbrales informacionales en la larga duración

La versión cuantitativa más ambiciosa del argumento usa bases de datos globales. Turchin y colaboradores mostraron que un conjunto amplio de variables de organización social, que incluye sistemas de información, textos y dinero junto con población, territorio y jerarquías, se deja resumir en buena parte por un solo componente principal (Turchin et al., 2018), una técnica estadística que busca el eje único que mejor resume muchas variables a la vez. La interpretación y la construcción de esa medida son objeto de [C120](../B16-replicaciones-y-controversias/C120-complejidad-social-en-una-dimension.md).

Sobre esa línea, Shin y colaboradores propusieron que la evolución social del Holoceno muestra umbrales de escala y de procesamiento de información: en su lectura, hay tramos en que las sociedades crecen principalmente en tamaño hasta alcanzar un punto donde seguir requiere desarrollar capacidades informacionales, y otros en que predominan estas últimas (Shin et al., 2020). Es una hipótesis fértil porque predice una **secuencia alternante**, más precisa que una correlación.

Las cautelas son tres. Primera, las variables informacionales forman parte del índice y son a la vez condición de que otras variables se observen, de modo que la estructura encontrada puede reflejar en parte la historia de la documentación. Segunda, los faltantes no son aleatorios, problema cuya gravedad en otra pregunta se estudia en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md). Tercera, las sociedades de la base no son independientes: los alfabetos, las cancillerías y los modelos administrativos se copiaron entre ellas. La frontera del campo consiste en construir modelos de observación explícitos que separen lo que una sociedad podía hacer de lo que nosotros podemos saber que hacía.

## 🧮 Ejemplo trabajado

![Gobernar 4.096 hogares de boca en boca deja intacto el 66 % de las cifras; con registro cotejado, el 98 %](../../assets/diagramas/clases/C100-ejemplo.svg)

Calcularemos el costo informacional de gobernar una provincia **ficticia** de 4.096 hogares tributarios bajo distintas soluciones. Es un modelo didáctico.

**Paso 1. Sin jerarquía.** Si cada hogar debiera poder verificar el cumplimiento de cada otro, el número de relaciones bilaterales sería

$$
\frac{n(n-1)}{2}=\frac{4096\cdot4095}{2}=8.386.560 .
$$

Más de ocho millones. Ninguna comunidad de ese tamaño funciona por vigilancia mutua completa.

**Paso 2. Jerarquía con tramo de control 8.** Agrupamos hogares de a 8 bajo un cabecilla, cabecillas de a 8 bajo un jefe, y así sucesivamente. Como $4096=8^4$, se necesitan cuatro niveles por encima de los hogares, con $512+64+8+1=585$ cargos. Los canales de informe son uno por cada unidad subordinada: $4096+512+64+8=4.680$. Pasamos de ocho millones de relaciones a menos de cinco mil canales.

**Paso 3. El precio de los niveles.** Supongamos que en cada traspaso oral la cifra informada llega intacta con probabilidad 0,90, por error o por conveniencia de quien informa. Una cifra que sube cuatro niveles llega intacta con probabilidad

$$
0{,}90^4 \approx 0{,}656 .
$$

Aproximadamente **una de cada tres cifras llega alterada** a la cúspide.

**Paso 4. Acortar la jerarquía.** Con tramo de control 64, bastan dos niveles ($64^2=4096$), con 65 cargos, y la fidelidad sube a $0{,}90^2=0{,}81$. Pero un jefe que debe recordar de memoria las obligaciones de 64 subordinados y detectar discrepancias está sobrecargado. Sin soporte de registro, ese tramo probablemente no es viable.

**Paso 5. Introducir un registro autenticado.** Supongamos un soporte con duplicado (un *khipu* cotejado, una tablilla sellada o un libro con contrarregistro) que eleva la fidelidad por traspaso a 0,99 y permite tramos de 64. Con dos niveles,

$$
0{,}99^2\approx 0{,}980 ,
$$

y con 65 cargos en lugar de 585. La técnica compra simultáneamente menos funcionarios y más fidelidad.

**Paso 6. Escalar.** Un imperio de $64^4\approx16{,}8$ millones de hogares necesita cuatro niveles con tramo 64 y obtiene fidelidad $0{,}99^4\approx0{,}961$. El mismo imperio con tramo 8 necesita ocho niveles ($8^8=64^4$) y, sin registro, entrega cifras intactas con probabilidad $0{,}90^8\approx0{,}430$. **Más de la mitad de la información tributaria llegaría alterada.**

**Paso 7. Qué no muestra el cálculo.** No muestra que la técnica causara el imperio: un Estado que ya recauda mucho puede pagar mejores registros. Tampoco distingue entre soportes: cualquier combinación que logre 0,99 sirve, que es precisamente la tesis de la sustituibilidad. Y supone errores independientes; si los funcionarios coluden, el duplicado vale mucho menos.

## 💻 Práctica en código

El programa construye sociedades sintéticas con diez rasgos organizativos. La complejidad verdadera de cada una es la proporción de rasgos que posee, y **la escritura se asigna al azar, sin ninguna relación con esa complejidad**. Después, un investigador observa: cada rasgo presente queda atestiguado con probabilidad alta si la sociedad escribía y baja si no, y lo no atestiguado se codifica como ausente. Comparamos la diferencia de complejidad verdadera y la diferencia de complejidad medida entre sociedades con y sin escritura, para varias capacidades de detección.

```python
import random

def media(xs):
    return sum(xs) / len(xs)

def experimento(detec_sin, detec_con=0.95, n=20000, rasgos=10, semilla=100):
    rng = random.Random(semilla)
    real = {True: [], False: []}
    medida = {True: [], False: []}
    for _ in range(n):
        escribe = rng.random() < 0.5
        k = sum(rng.random() < 0.6 for _ in range(rasgos))
        p = detec_con if escribe else detec_sin
        visto = sum(rng.random() < p for _ in range(k))
        real[escribe].append(k / rasgos)
        medida[escribe].append(visto / rasgos)
    return (media(real[True]) - media(real[False]),
            media(medida[True]) - media(medida[False]))

print("deteccion sin escritura | brecha verdadera | brecha medida")
for d in (0.30, 0.50, 0.70, 0.95):
    verdad, obs = experimento(d)
    print(f"{d:23.2f} | {verdad:+16.3f} | {obs:+13.3f}")
```

La columna de brecha verdadera se mantiene pegada a cero en todas las filas, porque así construimos el mundo. La brecha medida, en cambio, es grande cuando la detección sin escritura es de 0,30 (cerca de 0,39 en una escala de 0 a 1) y se reduce a medida que mejora la detección, hasta desaparecer cuando ambas probabilidades se igualan. Un investigador que corriera una regresión sobre la primera fila encontraría que la escritura se asocia con un aumento enorme de complejidad social, con un valor p diminuto y con veinte mil observaciones. Ningún aumento del tamaño muestral corregiría el resultado. Extiende el programa haciendo que la escritura tenga un efecto verdadero de 0,10 y estima ese efecto usando solo rasgos con huella material robusta, para los cuales la detección no dependa de textos.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más firme es algo bastante general: los Estados grandes y duraderos han contado con alguna tecnología organizada para registrar obligaciones y recursos, mantenida por especialistas, y la escritura en sentido estricto se inventó de manera independiente en más de una región, con usos iniciales distintos (contables, adivinatorios, monumentales).

Menos firme es la idea de que la capacidad informacional va junto con otras dimensiones de la organización social en las bases comparadas. Esa covariación existe en los datos, pero está expuesta al sesgo de observabilidad que la simulación de esta clase pone a la vista (vemos más de lo que dejó textos), así que su magnitud no debe leerse como tamaño de efecto.

Se discute con razón la dirección causal entre registro y escala (¿permitió crecer o es consecuencia de haber crecido?), cuánto pueden sustituirse unos soportes por otros, y si existen umbrales informacionales bien definidos. También es materia de debate qué codificaban los *khipus* más allá de cantidades; cualquier afirmación categórica en uno u otro sentido excede la evidencia disponible.

Y hay algo que todavía es terreno de exploración: aplicar medidas cuantitativas de capacidad de procesar información a sociedades antiguas mediante índices compuestos. Los índices pueden orientar preguntas, pero todavía no miden bits.

De todo esto no se sigue que las sociedades sin escritura alfabética fueran menos inteligentes, menos históricas o incapaces de abstracción: la versión fuerte de la gran división fue criticada con razón. Tampoco que más información en manos del Estado equivalga a más cooperación, porque puede equivaler a más extracción, más conscripción y una persecución más eficaz. Ni que la ausencia de documentos pruebe ausencia de administración.

La mejor posición rival merece una formulación limpia. Un historiador de orientación política puede decir que el factor limitante nunca fue poder registrar, sino poder obligar: listas perfectas sin coerción ni legitimidad no recaudan nada, y ejércitos fuertes con registros mediocres recaudan mucho. La objeción es poderosa. Predice que mejoras exógenas de la tecnología de registro tendrán efectos pequeños donde la autoridad es débil, y esa es una predicción contrastable.

## 🌎 Desde Chile y América Latina

América Latina permite estudiar algo infrecuente: **el encuentro entre tecnologías de registro distintas dentro de un mismo aparato de gobierno**. Durante parte del periodo colonial temprano, declaraciones basadas en *khipus* fueron leídas ante funcionarios y vertidas a documentos alfabéticos en pleitos, visitas y tasaciones. Esos expedientes son a la vez fuente sobre el registro andino y producto de su traducción. Para un proyecto como el de [B02](../B02-fuentes-historia-y-datos/README.md) sobre población y tributo andinos, la cadena cuerda, lector, intérprete, escribano es parte del modelo de medición.

El orden colonial e hispanoamericano hizo de la escritura una forma de poder con carácter propio. Ángel Rama describió una ciudad letrada: un grupo de administradores, juristas, clérigos y escritores cuyo control de la escritura los situaba como intermediarios indispensables entre la autoridad y una sociedad mayoritariamente no letrada (Rama, 1984). La tesis es un correctivo directo a la lectura puramente funcional, porque sugiere que un grupo puede tener interés en que la capacidad informacional sea alta **y esté mal distribuida**.

Para Chile, la construcción de capacidad informacional estatal en los siglos XIX y XX es un objeto medible: censos de población de regularidad creciente, una oficina de estadística, registro civil desde la década de 1880, catastros, anuarios, padrones electorales y, después, cédula de identidad y sistemas tributarios con identificador único. Cada función de la clase tiene indicadores fechables por provincia. Eso permite preguntas concretas: si la llegada del registro civil o del telégrafo a un departamento precedió o siguió a cambios en recaudación, vacunación o conscripción. En territorio mapuche, la misma legibilidad estuvo ligada a la radicación en reducciones mediante títulos de merced y a la pérdida masiva de tierras, un recordatorio de que ser hecho legible puede ser el primer paso de ser despojado.

## 🛠️ Taller y ejercicios

**Taller: dos fotos de un mismo Estado.** Elige un Estado latinoamericano y dos momentos separados por unos cincuenta años. Para cada momento llena una ficha con las cuatro funciones, dos indicadores por función, su valor, la fuente y cuánto confías en él. Después escribe cuatro párrafos: qué cambió más; qué parte del cambio podría ser solo que se conservan mejor los papeles del segundo momento; qué choque externo entre ambos te dejaría discutir la dirección causal, y a quién benefició y a quién perjudicó volverse más legible para el Estado. Antes de cerrarla, revisa si algún indicador mide que una norma existía en vez de que se cumplía. Si lo haces con otras personas, esa revisión funciona mejor sobre la ficha ajena.

**Ejercicio 1 (básico).** Asigna cada elemento a registro, transmisión, procesamiento o autenticación: (a) un servicio de postas; (b) un presupuesto nacional con totales por ministerio; (c) un protocolo notarial; (d) un sello de cera en una real provisión.

<details>
<summary>Solución</summary>

(a) Transmisión. (b) Procesamiento, porque los totales son información derivada. (c) Registro, con un componente importante de autenticación por la fe pública del notario. (d) Autenticación. Que (c) caiga en dos funciones es normal; la codificación debe permitirlo.

</details>

**Ejercicio 2 (básico-intermedio).** Una administración ficticia tiene $10^6$ hogares y tramo de control 10. ¿Cuántos niveles necesita sobre los hogares y con qué probabilidad llega intacta una cifra si la fidelidad por traspaso es 0,95?

<details>
<summary>Solución</summary>

Se necesitan 6 niveles: seis divisiones sucesivas por 10 reducen $10^6$ hogares a una sola unidad. La probabilidad de llegada intacta es $0{,}95^6\approx0{,}735$. Algo más de una de cada cuatro cifras llega alterada, a pesar de una fidelidad por traspaso que parece alta.

</details>

**Ejercicio 3 (intermedio).** Formula una predicción que separe la tesis habilitadora de la tesis de la consecuencia para un Estado que pierde súbitamente su cuerpo de escribanos por una epidemia.

<details>
<summary>Solución</summary>

La tesis habilitadora predice que, tras la pérdida, disminuye la capacidad de sostener la escala: cae la recaudación por habitante sobreviviente, se descentralizan funciones o se fragmenta el territorio, en mayor medida que lo atribuible a la caída general de población. La tesis de la consecuencia predice que los escribanos se reponen mientras persista la demanda y que la escala administrada cambia poco más allá del efecto demográfico. Hace falta un grupo de comparación con mortalidad similar y menor pérdida de personal letrado.

</details>

**Ejercicio 4 (intermedio-avanzado).** En la simulación, deduce analíticamente la brecha medida esperada cuando la detección es $d_c=0{,}95$ con escritura y $d_s=0{,}50$ sin ella, y cada rasgo está presente con probabilidad 0,6.

<details>
<summary>Solución</summary>

La proporción medida esperada en cada grupo es la probabilidad de presencia por la de detección: $0{,}6\cdot0{,}95=0{,}57$ con escritura y $0{,}6\cdot0{,}50=0{,}30$ sin ella. La brecha esperada es $0{,}6(d_c-d_s)=0{,}27$, aunque la brecha verdadera es cero. La fórmula muestra que el sesgo es proporcional a la diferencia de detección y no depende del tamaño muestral.

</details>

**Ejercicio 5 (avanzado).** Con $N$ hogares, tramo de control $s$ y fidelidad por traspaso $f$, escribe la probabilidad de llegada intacta como función de $N$. Demuestra que es una función potencia de $N$ e interpreta el exponente.

<details>
<summary>Solución</summary>

El número de niveles es $L=\ln N/\ln s$. La probabilidad de llegada intacta es

$$
f^{L}=\exp\!\left(\ln f\cdot\frac{\ln N}{\ln s}\right)=N^{\ln f/\ln s}.
$$

Como $\ln f<0$, el exponente es negativo y la fidelidad decae como potencia del tamaño. Mejorar $f$ acerca el exponente a cero y ampliar $s$ también. Con $f=0{,}90$ y $s=8$ el exponente es aproximadamente $-0{,}051$; con $f=0{,}99$ y $s=64$ es aproximadamente $-0{,}0024$, unas veinte veces menor en valor absoluto.

</details>

## ⚠️ Errores frecuentes

**Codificar «escritura: sí o no».** La casilla mezcla notación contable, escritura monumental, administración cotidiana y alfabetización extendida. Casi ninguna hipótesis interesante se refiere a esa mezcla.

**Usar el índice que contiene la variable explicativa.** Si el índice de complejidad ya incluye sistemas de información y lo comparas con la presencia de escritura, parte de la asociación aparece por construcción: estás midiendo lo mismo dos veces. Hay que excluir los componentes compartidos.

**Tratar lo no atestiguado como ausente.** Es el mecanismo que reproduce la simulación: si no quedó un texto que lo mencione, parece que la cosa no existía. Lo correcto es mantener el valor desconocido, modelar la detección o restringir el análisis a rasgos con huella independiente de los textos.

**Leer normas como prácticas.** Una ordenanza que manda llevar libros prueba que alguien quiso que se llevaran. La capacidad se mide con libros llevados, cuentas cerradas y discrepancias resueltas.

**Resolver el caso inca por definición.** Declarar que el *khipu* es escritura para salvar la tesis habilitadora, o que no lo es para refutarla, decide con palabras una pregunta empírica. Codificar por funciones evita la trampa.

**Olvidar la economía política del archivo.** Lo que se registró fue lo que interesaba a quien mandaba registrar. Un archivo tributario rico informa poco sobre la cooperación que ocurría fuera de la vista fiscal.

## ✅ Autoevaluación y rúbrica

Con el khipu en la cabeza, que es el mejor examinador de esta clase, prueba a contestar:

1. ¿Qué cuatro funciones componen la capacidad informacional en esta clase y por qué conviene separarlas?
2. ¿Qué objetó Street al modelo autónomo de la alfabetización y qué implica para estimar un coeficiente?
3. ¿Por qué la jerarquía resuelve un problema de canales y crea uno de fidelidad?
4. Formula la tesis de la sustituibilidad de manera que prohíba alguna observación.
5. Explica cómo puede aparecer una correlación fuerte entre escritura y complejidad medida en un mundo donde no hay ninguna relación verdadera.
6. Da un caso latinoamericano en que aumentar la legibilidad estatal haya perjudicado a la población hecha legible.

La ficha del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Cobertura funcional | 25 % | Solo alfabetización | Cuatro funciones | Cuatro funciones con indicadores de uso efectivo |
| Fuentes y certeza | 25 % | Valores sin fuente | Fuente por valor | Fuente, certeza y desconocidos explícitos |
| Sesgo de observación | 20 % | No se menciona | Se identifica | Se propone un análisis que lo acote |
| Razonamiento causal | 20 % | Secuencia narrada | Choque identificado | Choque con grupo de comparación |
| Economía política | 10 % | Ausente | Ganadores y perdedores | Ganadores, perdedores y fuente que lo documenta |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Escritura en sentido estricto representa enunciados de una lengua; registrar es algo más amplio.
> - Una casilla de «escritura: sí o no» mezcla cosas muy distintas.
> - Si el índice de complejidad ya incluye la escritura, encontrar que se asocian es en parte trampa.
> - Que algo no esté atestiguado no significa que no existiera.
> - Una norma que manda llevar libros no prueba que se llevaran.
>
> **Si te quedas con una sola idea:** pregunta qué información podía guardar y recuperar esa sociedad, no solo si escribía.
>
> 💡 **Tip:** Ten presente el caso inca mientras lees: sirve para poner a prueba cada definición.
>
> 💡 **Tip:** Cuando veas una correlación, revisa primero con qué partes se armó cada variable.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Goody, J., Watt, I. (1963). *The Consequences of Literacy*. Comparative Studies in Society and History. — Versión fuerte de los efectos de la escritura. Leer preguntando qué se atribuye al alfabeto y qué a la sociedad griega.
- Goody, J. (1986). *The Logic of Writing and the Organization of Society*. Cambridge University Press. — Versión institucional del argumento. Leer los capítulos sobre economía y sobre Estado.
- Street, B. V. (1984). *Literacy in Theory and Practice*. Cambridge University Press. — Crítica del modelo autónomo. Leer la primera parte junto con Goody y Watt.
- Schmandt-Besserat, D. (1992). *Before Writing*. University of Texas Press. — Tesis sobre fichas contables y origen del cuneiforme. Leer distinguiendo el corpus de la interpretación.
- Trigger, B. G. (2003). *Understanding Early Civilizations: A Comparative Study*. Cambridge University Press. — Comparación sistemática de siete civilizaciones tempranas. Leer lo relativo a conocimiento y escritura, atendiendo a la difusión social de su uso.
- Urton, G. (2003). *Signs of the Inka Khipu: Binary Coding in the Andean Knotted-String Records*. University of Texas Press. — Hipótesis sobre la estructura codificadora del *khipu*. Leer preguntando qué está demostrado y qué propuesto.
- Salomon, F. (2004). *The Cord Keepers: Khipus and Cultural Life in a Peruvian Village*. Duke University Press. — Etnografía e historia de *khipus* comunitarios. Leer pensando en qué función informacional cumplían.
- Murra, J. V. (1975). *Formaciones económicas y políticas del mundo andino*. Instituto de Estudios Peruanos. — Economía política andina en sus propios términos. Leer los ensayos sobre control vertical y sobre fuentes administrativas.
- Rama, Á. (1984). *La ciudad letrada*. Ediciones del Norte. — La escritura como poder de un grupo intermediario. Leer preguntando quién gana con la escasez de alfabetización.
- Scott, J. C. (1998). *Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed*. Yale University Press. — Teoría de la legibilidad. Leer la primera parte antes de codificar catastros o censos.
- Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018). *Quantitative historical analysis uncovers a single dimension of complexity that structures global variation in human social organization*. Proceedings of the National Academy of Sciences. — Medida sintética con componentes informacionales. Leer primero la lista de variables que entran.
- Shin, J., Price, M. H., Wolpert, D. H., et al. (2020). *Scale and information-processing thresholds in Holocene social evolution*. Nature Communications. — Hipótesis de umbrales alternantes. Leer preguntando qué le haría a la figura principal un modelo de observación.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C099 · Tecnología militar y difusión de innovaciones](../B13-evolucion-cultural-y-seleccion-multinivel/C099-tecnologia-militar-y-difusion-de-innovaciones.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C101 · Normas, confianza y colapso de la cooperación →](../B13-evolucion-cultural-y-seleccion-multinivel/C101-normas-confianza-y-colapso-de-la-cooperacion.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
