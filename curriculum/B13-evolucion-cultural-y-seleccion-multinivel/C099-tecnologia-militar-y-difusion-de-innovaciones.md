<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C098 · Religión, rituales y dioses moralizantes](../B13-evolucion-cultural-y-seleccion-multinivel/C098-religion-rituales-y-dioses-moralizantes.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C100 · Escritura, información y complejidad social →](../B13-evolucion-cultural-y-seleccion-multinivel/C100-escritura-informacion-y-complejidad-social.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
<!-- /nav -->

# C099 · Tecnología militar y difusión de innovaciones

> **Bloque:** [B13 · Evolución cultural y selección multinivel](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — que las técnicas militares se difunden por redes de contacto y competencia está bien documentado; cuánto explican por sí solas la formación de Estados grandes depende de modelos y de rivales institucionales.

![Escalera de cuatro umbrales de adopción militar, con el caballo llegando arriba y el arcabuz atascado abajo](../../assets/diagramas/clases/C099.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se difunden las técnicas militares y qué papel puede tener la competencia armada en la formación de sociedades que cooperan a gran escala. La clase enseña a modelar la adopción de una innovación y a preguntarse cuándo puede decirse que una sociedad realmente la adoptó.
>
> **Piénsalo así.** Piensa en un hospital que recibe un sistema de fichas electrónicas. El día que llegan los computadores no cambió nada. Cambió el día en que se capacitó al personal, se rehicieron los turnos y hubo presupuesto para mantenerlo. ¿Qué fecha pondrías como «adopción»?
>
> **Al terminar vas a poder** distinguir la adopción empujada desde afuera de la que ocurre por contacto y discutir cuánto de un resultado militar se le puede atribuir a la técnica.
<!-- /intro -->

## 🏛️ Caso de apertura

En América no había caballos a la llegada de los europeos. En las campañas españolas del siglo XVI el caballo fue un arma táctica y psicológica de primer orden en terreno abierto, y la expedición de Pedro de Valdivia llegó a Chile con él. Un observador de 1550 que razonara por dotación tecnológica habría hecho un pronóstico sencillo: una sociedad sin hierro, sin armas de fuego y sin caballos sería sometida en poco tiempo por una que tenía las tres cosas.

Antes de terminar el siglo XVI, grupos mapuches criaban caballos, los montaban en combate y habían desarrollado una caballería ligera con lanzas largas. Incorporaron hierro obtenido por captura, rescate y comercio, adaptaron formaciones, escogieron terreno y convirtieron la movilidad en una ventaja. La frontera se mantuvo durante unos tres siglos. Jara estudió esa guerra como un fenómeno que transformó a ambas sociedades (Jara, 1971), y la apropiación de elementos europeos formó parte de una reorganización mapuche más amplia, estudiada en [C097](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md).

El caso contiene casi todos los problemas de la clase. **¿Qué se difundió?** No solo animales: cría, doma, monta, arreos, tácticas y una economía capaz de sostener caballadas. **¿Por qué canal?** Robo, captura, comercio, fugitivos, personas que habían servido a españoles: transmisión horizontal y hostil a la vez. **¿Por qué se adoptó el caballo con tanta rapidez y las armas de fuego mucho menos?** Un caballo se reproduce en el territorio propio; la pólvora, el plomo y la reparación de arcabuces exigen cadenas de suministro que controlaba el adversario. **¿Y por qué otras sociedades americanas con acceso comparable siguieron trayectorias diferentes?**

Quien responda «porque la tecnología militar se difunde hacia quien la necesita» no ha explicado nada: todos la necesitaban. La pregunta productiva es qué propiedades de la innovación, del receptor y de la red de contacto determinan velocidad y profundidad de adopción. Eso es lo que se puede modelar, codificar y contrastar.

## 🎯 Propósito

El caballo y el arcabuz llegaron en los mismos barcos y tuvieron suertes muy distintas en manos mapuches. Esa diferencia es lo que esta clase quiere que aprendas a explicar, porque desarma la respuesta fácil: si la tecnología fluyera hacia quien la necesita, las dos cosas se habrían adoptado igual.

Lo atacaremos por dos lados. Uno es formal: con una serie de fechas de adopción y un modelo muy simple, el de Bass, verás cómo distinguir lo que se propaga porque alguien lo ofrece desde afuera de lo que se propaga porque el vecino ya lo tiene, y verás también por qué esas dos cosas se confunden con tanta facilidad en tiempos de guerra. El otro es histórico: cada vez que leas «tal arma hizo posible tal imperio», aprenderás a preguntar qué fue exactamente lo que cruzó la frontera. **Un artefacto puede pasar en una temporada; la herrería, los impuestos y el mando que lo vuelven decisivo pueden tardar generaciones o no pasar nunca.**

Para la pregunta del bloque esto pesa mucho, porque la guerra es el candidato más fuerte a producir selección entre sociedades y también el más fácil de contar mal. Vas a reutilizar las reglas de copia de [C095](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md), el término entre grupos de [C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md) y la frontera de [C097](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md). Es un tema de violencia, y lo trataremos sin perder de vista a quién le ocurrió.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** entre innovación, artefacto, técnica de uso y complejo organizativo en un episodio militar concreto.
2. **Escribir y simular** el modelo de Bass, separando los parámetros de influencia externa e imitación.
3. **Calcular** fechas de cruce de umbrales de adopción y comparar trayectorias con parámetros distintos.
4. **Aplicar** la teoría de la capacidad de adopción de Horowitz a un caso anterior al siglo XX.
5. **Criticar** la tesis de la revolución militar con sus objeciones empíricas y geográficas principales.
6. **Diseñar** una codificación de adopción que distinga posesión, uso regular y organización.
7. **Evaluar** explicaciones de la conquista y de la resistencia en América sin caer en determinismo tecnológico.

**Prerrequisitos:** funciones logísticas ([C015](../B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)), ecuaciones diferenciales y Euler ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)), redes y difusión ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)) y herencia cultural ([C095](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md)).

## 🧩 Conceptos clave

**Difusión.** Es el proceso por el cual una novedad (un arma, una semilla, una costumbre) se comunica por ciertos canales, a lo largo del tiempo, entre los miembros de un sistema social; es la formulación clásica de Rogers (2003). Para poder hablar de difusión necesitas una serie de adoptantes con fechas, saber quiénes podían adoptar y tener alguna información sobre el contacto entre ellos. Se confunde con la convergencia: dos sociedades sin ningún contacto que levantan por separado fortificaciones en colinas muestran que el problema tiene la misma solución, no que una la copió de la otra.

**Influencia externa e imitación.** Son las dos fuentes de adopción que separa el modelo de Bass (1969). La primera no depende de cuántos hayan adoptado ya: un proveedor que ofrece el producto, un decreto, una noticia general. La segunda crece con la proporción de adoptantes: contacto, emulación, la presión de no quedarse atrás. En el modelo se llaman $p$ y $q$, y para cada una se pregunta qué parte de la adopción de quienes aún no han adoptado es constante y qué parte aumenta con la fracción que ya adoptó. Cuidado con las curvas empinadas: si un emperador ordena la misma reforma en todas sus provincias a la vez, la adopción es simultánea, pero eso no revela una imitación fuerte.

**Complejo militar-organizativo.** Es el paquete completo que hace falta para que una técnica rinda: el artefacto, pero también las habilidades, la doctrina, la logística y el dinero que lo sostienen. Piensa en el fusil sin pólvora, sin armeros y sin oficiales que sepan usarlo. Se identifica haciendo una lista de componentes y preguntando cuál, al faltar, reduce mucho la eficacia. Tomar cañones al enemigo sin pólvora ni artilleros es tener el artefacto sin el complejo.

**Capacidad de adopción.** Es lo fácil o difícil que le resulta a un actor incorporar una novedad dados su dinero y sus rigideces internas. Horowitz distingue dos cosas: cuánto cuesta en relación con el presupuesto (intensidad financiera) y cuánto obliga a reorganizar la institución (capital organizativo) (Horowitz, 2010). Conviene medirlas por separado y antes del resultado, porque el error típico es decir después que quien adoptó «tenía capacidad» y quien no, «carecía de ella», lo que no explica nada.

**Revolución militar.** Es la tesis de que, en la Europa moderna temprana, los cambios en armas de fuego, fortificación, táctica y tamaño de los ejércitos transformaron a los Estados y habilitaron la expansión occidental; la versión de referencia es la de Parker (1988). Para ponerla a prueba hay que predecir cambios medibles en el tamaño de los ejércitos, el gasto, las fortificaciones y los resultados frente a adversarios no europeos, en ventanas con fechas. Una mejora táctica sin consecuencias fiscales ni organizativas no es una revolución en este sentido, aunque haya sido ingeniosa.

**Ventaja erosionable.** Es una ventaja militar que se va gastando a medida que los rivales adoptan la misma técnica o aprenden a contrarrestarla. Si tener la técnica ayuda cada vez menos a ganar a medida que más adversarios la tienen, la ventaja es erosionable. Una ventaja que viene de la posición geográfica, como la de una isla, no se erosiona porque otros aprendan.

## 📖 Desarrollo

### Origen intelectual: maíz, refrigeradores y cañones

El estudio cuantitativo de la difusión no nació mirando guerras. Zvi Griliches mostró en 1957 que la adopción del maíz híbrido en regiones de Estados Unidos seguía curvas logísticas cuya fecha de inicio, pendiente y techo variaban de modo explicable por la rentabilidad y por el tamaño del mercado para los proveedores de semilla (Griliches, 1957). La lección perdura: **los parámetros de una curva de difusión son variables dependientes**, algo que se explica, y no constantes de la naturaleza.

La sociología rural y de la comunicación desarrolló en paralelo el marco sintetizado por Everett Rogers: atributos de la innovación (ventaja relativa, compatibilidad, complejidad, posibilidad de ensayo, visibilidad), canales, categorías de adoptantes y agentes de cambio (Rogers, 2003). Frank Bass dio a la versión agregada su forma matemática más usada, pensando en bienes de consumo durables (Bass, 1969).

La historia militar tenía, por su parte, su propia gran narrativa de cambio técnico, y la ciencia política empezó más tarde a preguntar por qué ciertas innovaciones militares se difunden y otras no. La confluencia reciente con la cliodinámica viene de bases de datos que permiten codificar tecnologías militares a lo largo de milenios. Turchin y colaboradores usaron Seshat para estudiar la evolución de esas tecnologías desde el Neolítico hasta la Revolución Industrial, y reportan que la población mundial, la conectividad entre regiones y avances habilitantes como la metalurgia del hierro y la equitación predicen el cambio tecnológico militar, mientras que características de cada polidad por separado, como su población o su territorio, tienen un papel menor (Turchin et al., 2021). Es un resultado que pone la **red** por delante de la unidad.

### Mecanismo: el modelo de Bass

Sea $F(t)$ la fracción de unidades que podrían adoptar y que ya adoptaron en el tiempo $t$. La idea de Bass es simple: de quienes aún no han adoptado, en cada instante adopta una fracción $p+qF(t)$, que tiene una parte fija ($p$, lo que llega de afuera) y otra que crece con la proporción de adoptantes ($qF$, lo que llega por contacto). Eso se escribe así:

$$
\frac{dF}{dt}=\left(p+qF\right)\left(1-F\right),
$$

donde $p$ es el coeficiente de innovación o influencia externa y $q$ el de imitación. Con $F(0)=0$, la solución es

$$
F(t)=\frac{1-e^{-(p+q)t}}{1+\frac{q}{p}e^{-(p+q)t}} .
$$

Antes de usarla, miremos dos casos límite que ordenan la intuición. Con $q=0$, la curva es cóncava desde el comienzo: la mayor cantidad de adopciones ocurre al principio y luego se agotan los no adoptantes. Con $p$ muy pequeño y $q$ grande, la curva es casi logística, con un arranque largo y una aceleración brusca. Cuando $q>p$, el máximo de adopciones por unidad de tiempo ocurre en

$$
t^*=\frac{\ln(q/p)}{p+q}.
$$

Para la guerra, el término $qF$ tiene una interpretación adicional a la imitación: **presión competitiva**. Si mis vecinos adoptan, no hacerlo me expone. Esa doble lectura es un problema de identificación (no se puede saber qué parte del efecto viene de cada causa), porque aprender de otros y verse forzado por otros producen el mismo término. Separarlas exige variación en una cosa sin la otra: contacto sin amenaza o amenaza sin contacto informativo.

El diagrama ordena la cadena completa, desde la aparición de una técnica hasta su posible efecto político.

```mermaid
flowchart TD
    A["Innovación disponible en algún punto"] --> B{"¿Hay contacto?"}
    B -->|No| C["No hay difusión"]
    B -->|Sí| D{"¿Artefacto obtenible?"}
    D -->|Depende del adversario| E["Adopción frágil"]
    D -->|Reproducible localmente| F{"¿Complejo organizativo alcanzable?"}
    F -->|No| G["Posesión sin efecto sostenido"]
    F -->|Sí| H["Adopción profunda"]
    H --> I["Erosión de la ventaja inicial"]
    H --> J["Cambio fiscal y organizativo"]
    J --> K["Posible escalamiento estatal"]
    J --> L["Posible crisis por costo"]
```

### Medición: qué cuenta como haber adoptado

La variable «fecha de adopción» es menos inocente de lo que parece. Entre la primera pieza capturada y un ejército reorganizado alrededor de ella pueden pasar siglos. Una codificación útil distingue por lo menos cuatro umbrales: **presencia** del artefacto, **uso regular** en combate, **producción o reparación local** y **reorganización** de unidades, doctrina o finanzas. Cada umbral tiene fuentes distintas. La presencia puede atestiguarla la arqueología, el uso regular las crónicas y partes, la producción los inventarios y talleres, la reorganización los presupuestos y ordenanzas.

Hay tres sesgos específicos que un proyecto debe anticipar. El primero es de **conservación**: el metal se conserva mejor que la madera, el cuero o la fibra, de modo que arcos compuestos, escudos textiles o arreos aparecen tarde en el registro material por razones ajenas a su historia. El segundo es de **visibilidad narrativa**: los cronistas registran la tecnología que les sorprende o que explica una derrota propia, y callan la rutinaria. El tercero es de **selección por éxito**: conocemos mejor las adopciones que terminaron en Estados duraderos, y eso infla la asociación entre adopción y escalamiento.

A ellos se suma la dependencia espacial. Si veinte polidades vecinas adoptaron el estribo o la pólvora por contacto entre sí, no son veinte observaciones independientes de la relación entre adopción y tamaño estatal. El problema de Galton, visto en [C080](../B04-estadistica-y-causalidad/C080-autocorrelacion-espacial-y-el-problema-de-galton.md), aquí es el fenómeno mismo, y los errores estándar ingenuos serán absurdamente pequeños.

### Variantes: por qué no todos adoptan

Si la competencia castiga a los rezagados, ¿por qué hay rezagados durante tanto tiempo? Hay cuatro respuestas serias.

La primera es **financiera y organizativa**. Horowitz argumenta que la difusión de una innovación militar mayor depende de cuánto dinero exige y de cuánto obliga a transformar la organización adoptante. Cuando ambas exigencias son altas, la difusión es lenta y el orden internacional puede alterarse porque potencias establecidas quedan atrapadas en sus propias rutinas (Horowitz, 2010). Aunque su material principal es moderno, el marco viaja bien a ejércitos señoriales o a corporaciones de guerreros para quienes la innovación amenaza el estatus.

La segunda es **de incentivos para innovar sostenidamente**. Philip Hoffman explica la ventaja europea en la tecnología de la pólvora con un modelo de torneo: gobernantes que guerrean con frecuencia por premios valiosos, que pueden movilizar recursos con costos políticos bajos, que combaten sobre todo con esa tecnología y no con otras más antiguas, y que enfrentan pocos obstáculos para adoptar innovaciones militares, incluso las del adversario, invierten en ella y aprenden haciendo (Hoffman, 2015). En su argumento, otras regiones podían poseer armas de fuego y no reunir las cuatro condiciones a la vez.

La tercera es **de ajuste al adversario y al terreno**. Una técnica excelente contra infantería densa puede ser irrelevante contra jinetes dispersos. La no adopción puede ser racional. Por eso las formas de guerra deben leerse junto con la ecología y la organización social de quienes las practican.

La cuarta es **de acceso**. El contacto puede existir y el suministro estar vedado. Embargos, prohibiciones de vender armas a indígenas, monopolios y distancias hacen que la curva de adopción registre la política del proveedor tanto como la disposición del receptor. Hämäläinen muestra cómo el poder comanche en los siglos XVIII y XIX se construyó combinando caballos, comercio y acceso diplomático a armas y mercados, de manera que el control de la red fue en sí mismo un recurso político (Hämäläinen, 2008).

### La disputa sobre la revolución militar

La tesis de Parker (1988) ha organizado décadas de investigación y de objeciones. Su forma fuerte dice que la artillería volvió obsoleta la fortificación medieval, que la fortificación abaluartada respondió a la artillería, que sitiar esas fortalezas exigió ejércitos mucho mayores, que pagar esos ejércitos exigió Estados fiscalmente capaces y que el conjunto explica una parte sustancial de la expansión europea.

Las objeciones son de varios tipos. Una es cronológica: los cambios se distribuyen a lo largo de tres siglos, y una revolución tan lenta explica mal acontecimientos fechados. Otra es de dirección causal: es posible que el crecimiento fiscal y demográfico permitiera los grandes ejércitos, y no al revés. Una tercera es geográfica y compara con Asia: Tonio Andrade sostiene que China no quedó rezagada de manera continua en la tecnología de la pólvora, que hubo periodos de paridad y de adopción rápida de modelos europeos y que la brecha decisiva se abrió en ventanas particulares, relacionadas con la intensidad de la guerra (Andrade, 2016). Esta comparación es valiosa porque convierte una diferencia «civilizatoria» en una serie con variación interna.

La cuarta objeción viene de América. En la conquista, las armas de fuego eran pocas, lentas y de uso limitado, y una explicación centrada en ellas deja fuera a los ejércitos indígenas aliados, que formaban la mayor parte de las fuerzas en campañas decisivas, a las epidemias y a las fracturas políticas previas. Restall desmonta con detalle el relato de una victoria de pocos hombres por superioridad técnica (Restall, 2003). Para la evolución cultural la implicación es fuerte: **lo que escaló fue en buena medida una capacidad de formar coaliciones**, con la tecnología como uno de sus insumos.

### Frontera: de la difusión a la selección

El paso final es el más difícil. Difundir una técnica es una cosa y que la competencia militar seleccione sociedades más grandes y cooperativas es otra. El modelo espacial discutido en [C097](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md) une ambas: la tecnología ecuestre se difunde desde la estepa, eleva la intensidad de la guerra y esa intensidad favorece rasgos institucionales que permiten integrar poblaciones mayores (Turchin et al., 2013). Es un argumento coherente y con ajuste notable a la geografía de los imperios afroeurasiáticos.

Para que pase de coherente a establecido faltan cosas identificables. Hace falta mostrar variación en la llegada de la tecnología que no dependa de que ya hubiera Estados capaces de atraerla. Hace falta medir los rasgos institucionales antes del aumento de escala. Y hace falta explicar los casos en que la misma presión produjo quiebra, fragmentación o confederaciones flexibles. El término «posible crisis por costo» en el diagrama no es un adorno: la misma innovación que construye un Estado puede arruinar a otro, asunto que se retoma en [B14](../B14-guerra-revolucion-y-colapso/README.md) con la guerra y el colapso y que [C035](../B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md) trató desde la fragilidad fiscal.

## 🧮 Ejemplo trabajado

![Difusión de una lanza y de una pieza de artillería entre 40 señoríos ficticios: la que iba atrás en el año 5 va delante en el año 25](../../assets/diagramas/clases/C099-ejemplo.svg)

Compararemos dos innovaciones **ficticias** ofrecidas a un mismo conjunto de 40 señoríos en una región imaginaria: una lanza de caballería que cualquier herrero puede reproducir tras verla, y una pieza de artillería que se compra a mercaderes extranjeros.

**Paso 1. Parámetros.** Para la lanza suponemos poca influencia externa y mucha imitación: $p=0{,}005$ y $q=0{,}30$ por año. Para la artillería, más influencia externa (los mercaderes la ofrecen activamente) y menos imitación (cada señor debe poder pagarla): $p=0{,}03$ y $q=0{,}08$.

**Paso 2. Fecha del máximo ritmo de adopción.** Para la lanza,

$$
t^*=\frac{\ln(0{,}30/0{,}005)}{0{,}305}=\frac{\ln 60}{0{,}305}\approx\frac{4{,}094}{0{,}305}\approx 13{,}4 \text{ años}.
$$

Para la artillería,

$$
t^*=\frac{\ln(0{,}08/0{,}03)}{0{,}11}\approx\frac{0{,}981}{0{,}11}\approx 8{,}9 \text{ años}.
$$

**Paso 3. Adopción temprana.** A los 5 años, con la solución cerrada, la lanza da

$$
F(5)=\frac{1-e^{-1{,}525}}{1+60e^{-1{,}525}}\approx\frac{0{,}782}{14{,}06}\approx 0{,}056,
$$

unos 2 señoríos de 40. La artillería da

$$
F(5)=\frac{1-e^{-0{,}55}}{1+2{,}667e^{-0{,}55}}\approx\frac{0{,}423}{2{,}539}\approx 0{,}167,
$$

unos 7 señoríos. Un cronista que escribiera en el año 5 diría que la artillería se está imponiendo y que la lanza es una rareza.

**Paso 4. Adopción a los 25 años.** Para la lanza, $e^{-7{,}625}\approx0{,}000488$ y

$$
F(25)=\frac{0{,}9995}{1{,}0293}\approx 0{,}971,
$$

es decir, 39 de 40. Para la artillería, $e^{-2{,}75}\approx0{,}0639$ y

$$
F(25)=\frac{0{,}936}{1{,}170}\approx 0{,}80,
$$

unos 32 de 40. **El orden se invirtió.** La innovación que iba atrás termina por delante, porque su motor es la imitación.

**Paso 5. Ventana de ventaja.** Supongamos que un señorío adopta la lanza en el año 2. Su ventaja depende de la fracción de rivales que aún no la tiene. En el año 10, $F\approx(1-e^{-3{,}05})/(1+60e^{-3{,}05})\approx0{,}953/3{,}84\approx0{,}248$: tres cuartas partes de sus rivales siguen sin ella. En el año 18, $F\approx0{,}80$: solo una quinta parte. La ventana en que un adoptante temprano puede conquistar aprovechando la técnica es de una década y poco más.

**Paso 6. Lectura histórica.** La predicción contrastable es que, para técnicas de $q$ alto, las conquistas atribuibles a la técnica deberían concentrarse en una ventana estrecha y los Estados resultantes deberían sobrevivir a la erosión solo si convirtieron la ventaja temporal en algo que no se copia fácilmente: administración, alianzas, fortalezas, legitimidad. Para técnicas cuyo suministro puede monopolizarse, la ventaja puede durar más, y entonces el objeto de estudio se desplaza hacia el control de la red comercial.

## 💻 Práctica en código

El programa plantea un problema de identificación. Genera adopciones en una red de 400 polidades dispuestas en anillo, en dos mundos. En el primero la adopción es por contacto: la probabilidad depende de cuántos vecinos inmediatos adoptaron. En el segundo no hay ningún contacto: cada polidad adopta por influencia externa, con una tasa que varía suavemente según su posición (por ejemplo, su distancia a una ruta comercial). Para ambos se calcula la curva agregada y la proporción de pares vecinos que coinciden en haber adoptado cuando la mitad del sistema lo ha hecho.

```python
import math, random

N = 400

def contacto(rng):
    ado = [False] * N
    for i in rng.sample(range(N), 8):
        ado[i] = True
    hist = [ado[:]]
    while sum(ado) < N and len(hist) < 2000:
        nuevo = ado[:]
        for i in range(N):
            if not ado[i]:
                k = ado[i - 1] + ado[(i + 1) % N]
                if rng.random() < 0.001 + 0.06 * k:
                    nuevo[i] = True
        ado = nuevo
        hist.append(ado[:])
    return hist

def externo(rng):
    tasa = [0.004 + 0.05 * (0.5 + 0.5 * math.cos(2 * math.pi * 6 * i / N)) ** 3
            for i in range(N)]
    ado = [False] * N
    hist = [ado[:]]
    while sum(ado) < N and len(hist) < 4000:
        ado = [a or rng.random() < r for a, r in zip(ado, tasa)]
        hist.append(ado[:])
    return hist

def resumen(nombre, hist):
    frac = [sum(h) / N for h in hist]
    t10 = next(t for t, f in enumerate(frac) if f >= 0.10)
    t50 = next(t for t, f in enumerate(frac) if f >= 0.50)
    h = hist[t50]
    f = frac[t50]
    igual = sum(h[i] == h[(i + 1) % N] for i in range(N)) / N
    azar = f * f + (1 - f) * (1 - f)
    print(f"{nombre:9s} t10={t10:4d}  t50={t50:4d}  vecinos iguales={igual:5.3f}  "
          f"esperado sin estructura={azar:5.3f}")

resumen("contacto", contacto(random.Random(99)))
resumen("externo", externo(random.Random(99)))
```

Compara la columna de vecinos iguales con lo que se esperaría si los adoptantes estuvieran repartidos al azar. En el mundo de contacto la coincidencia es muy alta, porque la adopción avanza en manchas. Lo incómodo es el segundo mundo: **también muestra agrupamiento espacial por encima del azar**, sin que ninguna polidad haya aprendido de otra, porque la exposición externa está correlacionada en el espacio. Un mapa con manchas de adopción no prueba contagio. Como extensión, construye un estadístico que use el orden temporal (¿la probabilidad de adoptar salta justo después de que adopta un vecino?) y comprueba si separa mejor ambos mundos.

## ⚖️ Qué sostiene la evidencia y qué no

Sobre lo más sólido hay poca duda: las técnicas militares se difunden por redes de contacto, incluido el contacto hostil, y adoptarlas a fondo exige componentes organizativos, logísticos y fiscales además del artefacto. Los casos documentados abarcan regiones y épocas muy distintas.

Con apoyo moderado puede afirmarse que la conectividad entre regiones y ciertos avances habilitantes, como la metalurgia del hierro y la equitación, predicen el ritmo del cambio tecnológico militar en el registro preindustrial codificado. Aquí la evidencia depende de una base de datos con decisiones de codificación, datos faltantes y sesgos de conservación discutibles, y sus resultados deben leerse junto con análisis de sensibilidad.

Donde hay disputa de verdad es en cuánto pesó la tecnología militar en la formación de Estados grandes frente a causas fiscales, demográficas y coalicionales, y en qué dirección va la causalidad entre capacidad estatal y adopción. Se discute incluso la cronología y la utilidad del concepto de revolución militar.

Lo que aún no sabemos hacer bien es estimar los parámetros $p$ y $q$ con fechas históricas de adopción. Con decenas de unidades, fechas inciertas en décadas y un conjunto de potenciales adoptantes definido a posteriori, los parámetros estimados son frágiles, y el par está mal identificado cuando solo se observa la parte inicial de la curva.

Quedan por fuera de lo que la evidencia permite decir dos ideas muy repetidas. La primera es que la sociedad con mejores armas vence, o que la derrota de un pueblo mide su capacidad de innovar: las sociedades americanas que perdieron soberanía innovaron y adaptaron con intensidad, y los desenlaces dependieron de demografía, epidemias, alianzas y, en el siglo XIX, de una diferencia de escala industrial y estatal acumulada. La segunda es que la guerra haya sido necesaria para la cooperación a gran escala o que sus efectos netos sobre el bienestar fueran positivos. Que la competencia militar haya podido seleccionar Estados mayores es compatible con que sus costos humanos fueran inmensos y recayeran sobre quienes menos decidían.

## 🌎 Desde Chile y América Latina

La trayectoria del Biobío admite una lectura precisa con las herramientas de la clase. El **caballo** tenía alta ventaja relativa, era reproducible localmente y compatible con una sociedad móvil y sin administración central: difusión rápida y profunda. El **hierro** para puntas y filos era obtenible por comercio y captura y trabajable en parte: adopción intermedia. Las **armas de fuego** dependían de pólvora, munición y reparación controladas por el adversario: posesión sin adopción profunda durante gran parte del periodo. Tres innovaciones, el mismo receptor y tres curvas distintas. Esa variación dentro de un caso es más informativa que la comparación entre continentes.

Hacia el final del proceso cambia la naturaleza de la brecha. En la segunda mitad del siglo XIX, el Estado chileno dispuso de fusiles de retrocarga, telégrafo, barcos a vapor, ferrocarril en avance y un ejército que en esos mismos años libró también la Guerra del Pacífico. Lo que se volvió decisivo fue un **complejo entero**, de financiamiento, comunicaciones y abastecimiento, que no podía adoptarse por captura. El paralelo con la campaña argentina al otro lado de la cordillera es evidente y permite comparación.

Hay otros materiales regionales con gran potencial. Las guerras de independencia difundieron doctrina y personal a través de veteranos europeos y de ejércitos que cruzaban fronteras, tema que conecta con [B14](../B14-guerra-revolucion-y-colapso/README.md). La Guerra del Pacífico y la del Paraguay permiten estudiar compras de armamento en el mercado internacional, con contratos, precios y plazos. Y la literatura sobre guerra y fiscalidad discutida en [C097](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md) ofrece la advertencia general para la región: adquirir medios militares con deuda o con rentas de exportación puede desacoplar la modernización militar de la construcción de capacidad fiscal interna, de modo que la flecha «adopción, luego escalamiento estatal» se corta.

## 🛠️ Taller y ejercicios

**Taller: la biografía de una adopción.** Elige una innovación militar adoptada en América del Sur entre 1530 y 1930 y síguele la pista por los cuatro umbrales. Primero define qué significan, para esa innovación en particular, presencia, uso regular, producción o reparación local y reorganización. Luego ponle fecha o intervalo a cada umbral en al menos tres actores distintos, con la fuente secundaria que lo sostiene y «desconocido» donde no sepas; una celda vacía vale más que una fecha inventada. Agrega qué recursos y qué organización tenía cada actor antes de adoptar, y termina con dos explicaciones, una por contacto y otra por un empujón externo común, junto con la observación que las separaría. Si lo haces con otras personas, intercambien las fichas y cacen fechas sin respaldo.

**Ejercicio 1 (básico).** Clasifica por umbral alcanzado: (a) un cacique recibe dos fusiles como regalo diplomático; (b) un ejército mantiene una maestranza que repara su artillería; (c) una provincia crea un impuesto permanente para sostener un regimiento de caballería de línea.

<details>
<summary>Solución</summary>

(a) Presencia. No hay evidencia de uso regular. (b) Producción o reparación local, que normalmente presupone uso regular. (c) Reorganización, en su dimensión fiscal: la estructura financiera cambió para sostener la técnica. Convendría comprobar que el regimiento existió efectivamente además del impuesto.

</details>

**Ejercicio 2 (básico-intermedio).** Una técnica tiene $p=0{,}01$ y $q=0{,}19$ por año. ¿En qué año alcanza su máximo ritmo de adopción y qué fracción ha adoptado en ese momento?

<details>
<summary>Solución</summary>

$t^*=\ln(19)/0{,}20\approx 2{,}944/0{,}20\approx14{,}7$ años. En ese punto $e^{-0{,}20t^*}=1/19$, de modo que $F(t^*)=(1-1/19)/(1+19/19)=(18/19)/2\approx0{,}474$. En general, $F(t^*)=1/2-p/(2q)$, que aquí da $0{,}5-0{,}026=0{,}474$.

</details>

**Ejercicio 3 (intermedio).** Un investigador ajusta Bass a la adopción de la fortificación abaluartada en 25 ciudades y obtiene $q$ alto. Concluye que las ciudades se imitaban. Da dos procesos alternativos y el dato que ayudaría a distinguirlos.

<details>
<summary>Solución</summary>

Alternativa 1: presión competitiva sin aprendizaje, en que la técnica era conocida por todos y cada ciudad fortifica cuando su vecino adquiere artillería de sitio. Ayudaría fechar por separado la adquisición de artillería por los adversarios. Alternativa 2: un soberano común que ordena y financia por tramos. Ayudarían las cuentas y órdenes centrales. En ambos casos la curva agregada puede ser idéntica a la de imitación.

</details>

**Ejercicio 4 (intermedio-avanzado).** Aplica el marco de Horowitz a la adopción mapuche del caballo y a una hipotética adopción mapuche de artillería de campaña en 1650. Puntúa intensidad financiera y capital organizativo requerido, y deriva predicciones.

<details>
<summary>Solución</summary>

Caballo: intensidad financiera baja a media, porque el activo se captura y se reproduce, y exigencia organizativa media, compatible con unidades políticas descentralizadas. Predicción: difusión rápida. Artillería de campaña: intensidad financiera muy alta, con dependencia externa de pólvora y piezas, y exigencia organizativa muy alta, con logística permanente, especialistas y alguna autoridad fiscal. Predicción: no adopción profunda, incluso con capturas ocasionales. La puntuación debe justificarse con información sobre 1650 y no con el hecho de que no ocurrió.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, para $q>p$, la fracción acumulada en el momento de máxima adopción es $F^*=\frac12-\frac{p}{2q}$ sin usar la solución explícita de $F(t)$. Explica qué ocurre cuando $q\le p$.

<details>
<summary>Solución</summary>

El ritmo de adopción como función de $F$ es $g(F)=(p+qF)(1-F)=p+(q-p)F-qF^2$. Es una parábola cóncava con máximo donde $g'(F)=(q-p)-2qF=0$, es decir, $F^*=(q-p)/(2q)=\frac12-\frac{p}{2q}$. Si $q\le p$, ese punto es no positivo: como $F$ parte en 0 y crece, el ritmo es máximo al comienzo y disminuye desde entonces, y la curva acumulada es cóncava, sin forma de S.

</details>

## ⚠️ Errores frecuentes

**Fechar la adopción por la primera mención del artefacto.** Entre posesión y reorganización puede mediar más de un siglo. Una correlación entre «adopción» y tamaño estatal cambia por completo según el umbral elegido.

**Leer manchas en un mapa como contagio.** Si una causa externa llega a todo un sector del mapa (un proveedor que abastece una costa, un decreto que rige una región), las unidades cercanas adoptan juntas y forman un racimo sin que nadie haya aprendido de nadie, como muestra la simulación.

**Atribuir victorias a la técnica sin contar a los aliados.** En numerosas campañas coloniales, la mayor parte de los combatientes del bando «europeo» era indígena. Omitirlos asigna a la tecnología lo que corresponde a la coalición.

**Tratar la no adopción como atraso.** Puede ser respuesta racional al terreno, al adversario, al costo o a un suministro controlado por otros. La inferencia de incapacidad requiere descartar esas opciones.

**Estimar Bass con la mitad inicial de la curva.** Antes del punto de inflexión (donde la curva deja de acelerar), combinaciones muy distintas de $p$ y $q$ ajustan casi igual de bien los datos disponibles. Si después se extrapola hacia el techo o el ritmo final, el resultado depende de cuál combinación se eligió, y no vale nada.

**Olvidar la fecha de definición del universo.** Si el conjunto de «potenciales adoptantes» se arma con quienes terminaron adoptando, la fracción final es 1 por construcción y los parámetros quedan sesgados.

## ✅ Autoevaluación y rúbrica

Antes de seguir, imagina que alguien te dice que «conquistaron porque tenían armas de fuego». Mira cuánto puedes contestarle:

1. ¿Qué significan $p$ y $q$ en el modelo de Bass y por qué $q$ es ambiguo en contextos de guerra?
2. ¿Por qué una innovación que va detrás en el año 5 puede ir delante en el año 25?
3. Nombra cuatro umbrales de adopción y una fuente apropiada para cada uno.
4. Resume la tesis de Parker y una objeción cronológica, una causal y una geográfica.
5. ¿Qué añade el caso comanche a una teoría de la difusión basada solo en atributos de la innovación?
6. Enuncia qué tendría que mostrarse para pasar de «la técnica se difundió» a «la competencia militar seleccionó sociedades más cooperativas».

La codificación del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Definición de umbrales | 25 % | Una sola fecha de adopción | Cuatro umbrales definidos | Umbrales con regla para casos dudosos |
| Trazabilidad | 25 % | Fechas sin fuente | Fuente por celda | Fuente, intervalo de incertidumbre y desconocidos explícitos |
| Capacidad medida ex ante | 20 % | Inferida del resultado | Indicadores previos | Indicadores previos con sus límites |
| Mecanismos rivales | 20 % | Solo contagio | Contagio y exposición común | Con observación discriminante factible |
| Tratamiento de actores | 10 % | Solo vencedores | Incluye receptores indígenas o rivales | Incluye proveedores y control del suministro |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Difusión es cómo una innovación pasa entre miembros de un sistema a lo largo del tiempo.
> - Se puede adoptar por una fuente externa o por imitar a quienes ya adoptaron.
> - Tener un arma y reorganizarse en torno a ella pueden estar separados por mucho tiempo.
> - Manchas en un mapa no prueban contagio: varios pueden haber recibido el mismo empujón.
> - Atribuir victorias a la técnica sin contar aliados, terreno o costos distorsiona la historia.
>
> **Si te quedas con una sola idea:** tener una técnica no es lo mismo que haberla adoptado.
>
> 💡 **Tip:** Al ver cada serie de fechas, pregúntate quiénes podían adoptar y no lo hicieron.
>
> 💡 **Tip:** Las ecuaciones de difusión se entienden mejor mirando primero sus gráficos.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Griliches, Z. (1957). *Hybrid Corn: An Exploration in the Economics of Technological Change*. Econometrica. — Modelo de cómo explicar parámetros de difusión. Leer preguntando qué equivaldría a la rentabilidad en un caso militar.
- Bass, F. M. (1969). *A New Product Growth for Model Consumer Durables*. Management Science. — Fuente del modelo usado en la clase. Leer la derivación y los supuestos sobre el mercado potencial.
- Rogers, E. M. (2003). *Diffusion of Innovations*. Free Press. — Síntesis general, quinta edición. Leer los capítulos sobre atributos de la innovación y sobre el sesgo proinnovación.
- Horowitz, M. C. (2010). *The Diffusion of Military Power: Causes and Consequences for International Politics*. Princeton University Press. — Teoría de la capacidad de adopción. Leer el capítulo teórico y un caso.
- Parker, G. (1988). *The Military Revolution: Military Innovation and the Rise of the West, 1500-1800*. Cambridge University Press. — Formulación de referencia de la tesis. Leer preguntando qué observación la contradiría.
- Hoffman, P. T. (2015). *Why Did Europe Conquer the World?*. Princeton University Press. — Modelo de torneo aplicado a la pólvora. Leer los capítulos iniciales y listar sus cuatro condiciones.
- Andrade, T. (2016). *The Gunpowder Age: China, Military Innovation, and the Rise of the West in World History*. Princeton University Press. — Comparación sino-europea con variación temporal. Leer como correctivo de la narrativa de rezago continuo.
- Turchin, P., Hoyer, D., Korotayev, A., et al. (2021). *Rise of the war machines: Charting the evolution of military technologies from the Neolithic to the Industrial Revolution*. PLoS ONE. — Análisis con Seshat. Leer primero la construcción de la variable de tecnología militar.
- Turchin, P., Currie, T. E., Turner, E. A. L., Gavrilets, S. (2013). *War, space, and the evolution of Old World complex societies*. Proceedings of the National Academy of Sciences. — Une difusión ecuestre y selección de Estados grandes. Leer distinguiendo supuestos de resultados.
- Restall, M. (2003). *Seven Myths of the Spanish Conquest*. Oxford University Press. — Crítica del relato de superioridad técnica. Leer los capítulos sobre aliados y sobre armas.
- Hämäläinen, P. (2008). *The Comanche Empire*. Yale University Press. — Caballos, comercio y poder indígena en América del Norte. Leer preguntando quién controla la red de suministro.
- Jara, Á. (1971). *Guerra y sociedad en Chile*. Editorial Universitaria. — La guerra de Arauco como transformación social. Leer buscando indicadores de adopción en ambos lados.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C098 · Religión, rituales y dioses moralizantes](../B13-evolucion-cultural-y-seleccion-multinivel/C098-religion-rituales-y-dioses-moralizantes.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C100 · Escritura, información y complejidad social →](../B13-evolucion-cultural-y-seleccion-multinivel/C100-escritura-informacion-y-complejidad-social.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
