<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C032 · Inflación y salarios reales](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C034 · Producción, recursos y comercio →](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
<!-- /nav -->

# C033 · Pobreza, desigualdad y movilidad

> **Bloque:** [B06 · Economía histórica y fragilidad fiscal](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — las medidas están bien definidas y la existencia de desigualdades históricas grandes es sólida, pero los niveles anteriores a las encuestas se reconstruyen con supuestos fuertes y la movilidad de largo plazo es objeto de disputa.

![Tres escenas: la pobreza cuenta personas bajo una línea, la desigualdad muestra cómo se reparte una torta y la movilidad sigue a personas que cambian de peldaño (formas esquemáticas).](../../assets/diagramas/clases/C033.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De tres cosas que se suelen meter en el mismo saco: pobreza, desigualdad y movilidad. Una pregunta cuántos no alcanzan, otra cómo se reparte el total y la tercera si se puede cambiar de lugar. Cada una necesita datos y medidas distintas.
>
> **Piénsalo así.** Piensa en una maratón. Puedes preguntar cuántos no lograron llegar, cuánta distancia hay entre los primeros y los últimos, o si los que iban atrás el año pasado van adelante este año. Con la respuesta a una no sabes las otras dos.
>
> **Al terminar vas a poder** elegir entre medidas de pobreza, desigualdad y movilidad según lo que quieras averiguar, y saber qué datos exige cada una.
<!-- /intro -->

## 🏛️ Caso de apertura

Imagina tres informes sobre Chile entre 1885 y 1920, escritos por tres investigadores competentes.

La primera investigadora sigue el consumo de la mitad inferior de la población urbana. Encuentra que en varios rubros, como tejidos baratos o transporte, el acceso mejoró, mientras que la vivienda siguió siendo miserable y la mortalidad muy alta. Su informe se titula «Pobreza persistente con mejoras parciales».

El segundo estudia la parte alta. Documenta fortunas vinculadas a la banca, la tierra, el comercio y los negocios asociados al nitrato, una arquitectura residencial nueva en Santiago y un tren de vida orientado hacia París. Su informe se titula «Una época de concentración».

La tercera sigue carreras. Encuentra preceptores, empleados de ferrocarriles, funcionarios de aduana, oficiales, profesionales salidos de los liceos públicos y de la Universidad de Chile, muchos de ellos hijos de artesanos o de pequeños propietarios. Su informe se titula «La apertura de la estructura social».

Los tres informes pueden ser verdaderos a la vez. La historia social chilena ha trabajado cada uno de esos planos. Gabriel Salazar reconstruyó para el siglo XIX la experiencia de labradores, peones y trabajadores populares, con una tesis fuerte sobre la destrucción de sus proyectos autónomos (Salazar, 1985). Javier Rodríguez Weber estimó la desigualdad de ingresos en el largo plazo mediante tablas sociales dinámicas y argumentó que su trayectoria no sigue una curva simple asociada al desarrollo, sino fases de aumento y de reducción vinculadas a la economía política (Rodríguez Weber, 2017). Y la sociología ha mostrado, para el Chile del cambio de siglo XX al XXI, una combinación que resulta iluminadora también hacia atrás: desigualdad muy alta con fluidez social considerable fuera del tramo superior (Torche, 2005).

Antes de seguir, haz el siguiente ejercicio. Para cada informe, escribe el título que habría recibido si los datos hubiesen salido al revés. Después pregúntate si la versión invertida de un informe es incompatible con los títulos originales de los otros dos. Descubrirás que casi nunca lo es. Esa independencia lógica es la razón por la que la frase «la situación social empeoró» no puede funcionar como variable explicativa en un modelo hasta que se diga cuál de las tres cosas empeoró.

## 🎯 Propósito

Los tres informes del caso muestran algo que se pasa por alto con facilidad: pobreza, desigualdad y movilidad se usan como si fueran grados de una misma cosa, y son tres preguntas distintas. La pobreza pregunta cuántas personas están por debajo de un umbral y a qué distancia. La desigualdad pregunta cómo se reparte el total entre todos. La movilidad pregunta si quienes ocupan una posición en un momento, o sus hijos, ocupan la misma después. Una sociedad puede reducir su pobreza mientras aumenta su desigualdad, mantener constante su desigualdad con mucha rotación interna, o mostrar alta movilidad con una distancia enorme entre peldaños.

Esto importa de manera especial en cliodinámica, porque cada teoría de la inestabilidad predice algo sobre una parte distinta de la sociedad. Si la explicación es el empobrecimiento popular, lo que debería moverse es la cola inferior. Si es la captura del Estado, la participación del tramo superior. Si es la frustración de expectativas, las trayectorias de personas y cohortes. Contrastar las tres con un coeficiente de Gini es no contrastar ninguna. La tarea que te espera es elegir la medida que corresponde al mecanismo que quieres poner a prueba, y reconocer qué estructura de datos hace falta para poder calcularla.

El ciclo del salitre ofrece el material. La bonanza creó fortunas, expandió capas medias de empleados y profesionales ligados al Estado y concentró en el norte a una población trabajadora sometida a un empleo violentamente cíclico. ¿Aumentó la desigualdad? ¿Disminuyó la pobreza? ¿Se abrió la estructura social? Al terminar deberías poder decir qué fuente y qué medida requiere cada pregunta, y por qué la respuesta a una no autoriza la respuesta a las otras.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular** incidencia, brecha y severidad de la pobreza con la familia Foster-Greer-Thorbecke.
2. **Comparar** medidas de desigualdad que dan peso distinto a partes diferentes de la distribución.
3. **Construir** una tabla social a partir de grupos ocupacionales y estimar con ella una cota inferior de la desigualdad.
4. **Leer** una matriz de transición y distinguir movilidad absoluta de movilidad relativa.
5. **Explicar** por qué dos cortes transversales idénticos son compatibles con movilidades opuestas.
6. **Seleccionar** la medida pertinente para una hipótesis cliodinámica dada y declarar qué dejaría fuera.

**Prerrequisitos:** desigualdad y concentración ([C017](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md)), inflación y salarios reales ([C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)). Es útil haber visto matrices y redes sociales ([C018](../B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)) para la parte de transiciones.

## 🧩 Conceptos clave

**Línea de pobreza.** Es el umbral de recursos por debajo del cual una persona o un hogar se clasifica como pobre. Hay dos maneras de trazarla. La absoluta es el valor de una canasta declarada, lo que cuesta comer y vivir de forma mínima; la relativa es una fracción de algo que depende de la distribución, como la mitad de la mediana. En ambos casos se expresa por persona o por adulto equivalente, que es un ajuste que cuenta a un niño como menos de un adulto para comparar hogares de distinto tamaño. Cuidado con confundirla con un percentil: llamar pobres al 20 % inferior garantiza un 20 % de pobreza en cualquier sociedad y cualquier año, es un quintil y no puede registrar progreso.

**Brecha de pobreza.** Si la incidencia cuenta cuántos están bajo la línea, la brecha mide además qué tan lejos. Es la distancia promedio a la línea, como fracción de ella, contando cero para quienes no son pobres, y corresponde al índice Foster-Greer-Thorbecke con parámetro 1. Su utilidad se ve en un caso concreto: la incidencia puede bajar porque personas situadas justo bajo la línea la cruzan por poco, mientras los más pobres pierden la mitad de su ingreso; el conteo celebra, la brecha delata. Con parámetro 2 el mismo índice da la severidad, que pesa más a los más alejados de la línea.

**Coeficiente de Gini.** Es un número entre 0 y 1 que resume cuán desigual es un reparto: 0 si todos tienen lo mismo, cerca de 1 si casi todo lo tiene una persona. Se calcula como la mitad de la diferencia absoluta media entre todos los pares de unidades, dividida por el ingreso medio, y exige declarar la unidad (persona, hogar, perceptor) y el concepto de ingreso. Es cómodo y engaña por lo mismo: dos distribuciones con el mismo Gini pueden tener una el problema concentrado en el 1 % superior y la otra en el 30 % inferior.

**Tabla social.** Es una reconstrucción de la distribución del ingreso a partir de grupos, de los que se conoce cuántas personas hay y cuánto gana en promedio cada uno. Para que lo sea, la lista de categorías debe ser exhaustiva y excluyente (que cada persona caiga en una sola), su población debe sumar la total, su ingreso debe sumar el agregado, y cada celda necesita su fuente. Una lista de oficios con salarios conocidos que omite a campesinos sin salario y a rentistas no es una tabla social, y la desigualdad calculada con ella no habla de la sociedad.

**Movilidad absoluta y relativa.** La movilidad absoluta es la proporción de personas cuya posición cambia entre dos momentos: se lee en la diagonal de una tabla origen-destino. La relativa compara las oportunidades de alcanzar un destino entre personas de orígenes distintos, una vez descontado el cambio en la estructura, y se resume con razones de momios (cuántas veces mayor es la probabilidad relativa de llegar para unos que para otros). Se confunden con facilidad: si la agricultura se reduce a la mitad, muchísimos hijos de campesinos dejarán el campo aunque la ventaja de los hijos de profesionales para ser profesionales no haya cambiado nada.

**Elasticidad intergeneracional.** Responde a esta pregunta: si el padre ganaba 10 % más, ¿cuánto más gana en promedio el hijo? Es la pendiente de la regresión del logaritmo del ingreso del hijo sobre el del padre, con edades comparables y ventanas de observación declaradas. Es fácil subestimarla: calcularla con un solo año de ingreso paterno en una economía minera volátil la atenúa hacia cero por error de medición y fabrica una sociedad abierta que no existe.

## 📖 Desarrollo

### Origen intelectual: de contar pobres a medir distribuciones

Contar pobres es una práctica administrativa antigua, ligada a la caridad, a la policía y a la tributación. Convertir ese conteo en una medida con propiedades defendibles es obra reciente. Amartya Sen mostró con claridad que la proporción de personas bajo la línea viola requisitos elementales: no cambia si un pobre se empobrece más, y puede *bajar* si se transfieren recursos de un muy pobre a un casi no pobre de manera que este cruce la línea (Sen, 1976). James Foster, Joel Greer y Erik Thorbecke propusieron después una familia de índices, aditivamente descomponible por subgrupos, que incluye incidencia, brecha y una medida de severidad sensible a la distribución entre los pobres (Foster, Greer y Thorbecke, 1984). Es la herramienta estándar y la que usaremos.

En el frente de la desigualdad, Anthony Atkinson formuló la advertencia central: toda medida sintética incorpora un juicio sobre cuánto importan las diferencias en distintas partes de la distribución, y conviene hacer explícito ese juicio mediante un parámetro de aversión a la desigualdad en lugar de esconderlo en la elección del índice (Atkinson, 1970). La consecuencia para un historiador es directa. Decir que la desigualdad aumentó puede ser verdad con una aversión baja, que mira sobre todo arriba, y falso con una alta, que mira sobre todo abajo.

Lo que une ambos desarrollos es una idea sencilla: todo número que resume una distribución decide de antemano qué mirar y qué dejar en la sombra. Elegir el índice es elegir qué injusticias se quieren ver.

### Mecanismo: cómo se producen y se deshacen las distancias

Para una economía primario-exportadora en bonanza se pueden enumerar al menos cuatro mecanismos, con huellas diferentes.

El primero es la **renta del recurso**. Si un factor escaso y de propiedad concentrada se revaloriza, sube la participación de sus dueños. La huella está en la cola superior y en la razón entre renta de la propiedad y salarios. El segundo es la **demanda de trabajo por sector**. Si el sector en expansión paga más que la agricultura y absorbe migrantes, algunos ingresos bajos suben, con efecto ambiguo sobre el Gini: depende de cuántos se muevan y de dónde partan. Es el razonamiento asociado a la curva de Kuznets, la idea de que la desigualdad primero sube y después baja a medida que una economía se desarrolla. El tercero es **fiscal**. Un Estado que grava la exportación, reduce impuestos internos y gasta en empleo público, educación urbana y obras redistribuye hacia algunos grupos, a menudo capas medias y propietarios cuyos tributos se alivian. El cuarto es **monetario**, visto en [C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md): inflación y depreciación mueven ingresos entre deudores, exportadores y asalariados.

La investigación comparada sobre sociedades preindustriales añade una idea útil. Branko Milanovic, Peter Lindert y Jeffrey Williamson observaron que la desigualdad posible depende del excedente por encima de la subsistencia: en una sociedad muy pobre, el Gini no puede ser alto sin que una parte de la población muera de hambre. Propusieron por ello comparar la desigualdad observada con la máxima factible, lo que llamaron razón de extracción (qué fracción de lo extraíble por encima de la subsistencia se lo queda la élite), sobre un conjunto de tablas sociales de distintas épocas (Milanovic, Lindert y Williamson, 2011). Un mismo Gini de 0,45 significa cosas muy diferentes en una economía apenas por encima de la subsistencia y en otra cinco veces más rica.

### Medición I: la desigualdad sin encuestas

Antes de las encuestas de hogares, la distribución se reconstruye. Hay tres vías principales. Las **tablas sociales** combinan censos de ocupaciones con salarios, sueldos, rentas y utilidades por grupo. Las **fuentes fiscales y notariales** (catastros, contribuciones, inventarios de herencias) informan sobre riqueza y sobre la parte alta, con sesgos de evasión y de umbral. Y los **cocientes funcionales**, como la razón entre renta de la tierra y salario, sirven de indicador de tendencia cuando no hay nada mejor.

Cada vía tiene un error con dirección conocida. La tabla social supone ingreso idéntico dentro de cada grupo, de modo que borra la desigualdad intragrupo y entrega, a igualdad de otras cosas, una cota inferior. Las fuentes de herencias observan a quienes dejaron algo que inventariar, lo que excluye a la mayoría. Los catastros registran propiedad declarada, con incentivos a subvaluar. Y los cocientes funcionales pueden moverse por razones ajenas a la distribución personal, por ejemplo si cambia quién posee la tierra.

Jeffrey Williamson discutió, para América Latina, qué puede inferirse sobre cinco siglos de desigualdad con este tipo de materiales, y cuestionó la idea de que la región haya sido excepcionalmente desigual desde la colonia (Williamson, 2010). La tesis provocó discusión precisamente porque depende de reconstrucciones y de comparaciones cuyos márgenes son anchos. Es un buen ejemplo de afirmación `DEBATIDA` dentro de una literatura seria.

### Medición II: la movilidad exige seguir a alguien

Dos censos idénticos, separados treinta años, con la misma proporción de personas en cada estrato, son compatibles con inmovilidad perfecta y con un reordenamiento completo. Este es el punto lógico más importante de la clase: **la movilidad no se deduce de cortes transversales**. Se necesita vincular al mismo individuo en dos momentos, o a padres con hijos.

La historia cuantitativa lo ha conseguido de varias maneras. El enlace nominal, que empareja por nombre a la misma persona en registros censales distintos, permite seguir personas entre censos; Jason Long y Joseph Ferrie lo usaron para comparar la movilidad ocupacional intergeneracional en Gran Bretaña y Estados Unidos desde 1850 (Long y Ferrie, 2013). Gregory Clark usó apellidos poco frecuentes asociados a posiciones altas o bajas para seguir estatus a lo largo de muchas generaciones, y sostuvo que la persistencia de largo plazo es mucho mayor de lo que sugieren las correlaciones entre padres e hijos (Clark, 2014). Con registros administrativos contemporáneos, Raj Chetty y colaboradores mostraron que dentro de un mismo país la movilidad varía fuertemente entre territorios (Chetty et al., 2014), un recordatorio de que «la movilidad de un país» ya es un promedio.

Cada método compra algo con un supuesto. El enlace nominal sobrerrepresenta a hombres con nombres distintivos y vidas estables, y pierde a mujeres que cambian de apellido en muchos regímenes. El método de apellidos mide la persistencia de grupos, que puede diferir de la de familias, por ejemplo cuando hay etnicidad o segregación compartidas. Y los datos administrativos modernos no existen para 1890.

```mermaid
flowchart TD
    A["Pregunta histórica"] --> B{"Qué se quiere saber"}
    B -->|"Cuántos viven bajo un umbral"| C["Línea de pobreza y canasta"]
    B -->|"Cómo se reparte el total"| D["Distribución completa"]
    B -->|"Quién cambia de posición"| E["Observaciones vinculadas"]
    C --> F["FGT: incidencia, brecha, severidad"]
    D --> G["Tabla social o fuente fiscal"]
    G --> H["Gini, Atkinson, participaciones"]
    E --> I["Enlace nominal, apellidos, genealogías"]
    I --> J["Matriz de transición"]
    J --> K["Movilidad absoluta"]
    J --> L["Movilidad relativa"]
    F --> M["Contraste con mecanismo declarado"]
    H --> M
    K --> M
    L --> M
```
### Variantes: qué medida para qué teoría

Conviene traducir algunas hipótesis frecuentes en cliodinámica a la medida que les corresponde.

La hipótesis de **inmiseración popular** predice deterioro en el ingreso o consumo de grupos amplios no privilegiados. Le corresponden salario relativo al producto por trabajador, brecha de pobreza o razón de bienestar. El Gini le sirve poco, porque puede subir por movimientos que solo ocurren arriba. La hipótesis de **bomba de riqueza**, que se desarrolla en [C083](../B08-teoria-estructural-demografica/C083-la-bomba-de-riqueza-y-la-redistribucion-del-ingreso.md), predice transferencia sostenida hacia el tramo superior: le corresponden participaciones de ingreso o riqueza de ese tramo. La hipótesis de **sobreproducción de élites** de [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) predice bloqueo del acceso a posiciones altas para una población creciente de aspirantes: le corresponden razones de aspirantes por cargo y tasas de acceso por cohorte, que son medidas de movilidad hacia arriba. Y la hipótesis de **privación relativa** predice que importa la distancia entre lo esperado y lo obtenido: le corresponden trayectorias de cohortes y, cuando existen, fuentes sobre expectativas.

Esta correspondencia debe fijarse antes del análisis. De lo contrario, con seis o siete medidas disponibles, alguna habrá empeorado en la década anterior a cualquier crisis.

### Frontera: dimensiones que el ingreso no ve

La literatura reciente empuja en tres direcciones. La primera es la **riqueza**, que está mucho más concentrada que el ingreso y que responde a precios de activos, incluida la tierra. La segunda es la **desigualdad categórica**: por género, etnicidad o estatuto jurídico. En una sociedad con trabajo coactivo, el hecho decisivo puede ser quién puede marcharse, algo que ninguna distribución de ingresos registra. La tercera es la **desigualdad en la muerte**: diferencias de mortalidad entre grupos pueden alterar la propia distribución observada, porque si los más pobres mueren más, la desigualdad medida entre supervivientes disminuye. Esa paradoja conecta con la discusión sobre nivelación por catástrofe que se audita en [C118](../B16-replicaciones-y-controversias/C118-el-gran-nivelador.md).

Queda abierta, además, la pregunta por la agregación temporal. Una tasa de pobreza anual de 30 % puede corresponder a un 30 % de personas permanentemente pobres o a un 70 % que pasa parte de su vida bajo la línea. En una economía de ciclos salitreros, con paralizaciones masivas y recontrataciones, la segunda situación es muy plausible y sus consecuencias políticas pueden ser distintas.

## 🧮 Ejemplo trabajado

![Cintas que conectan la proporción de personas de cada grupo de San Caliche con su parte del ingreso: el 60 % recibe 24 % y el 2 % recibe 30 %.](../../assets/diagramas/clases/C033-ejemplo.svg)

Construiremos una tabla social **ficticia** de una provincia minera llamada San Caliche, con 1.000 perceptores de ingreso agrupados en cuatro categorías.

| Grupo (ficticio) | Perceptores | Ingreso anual por perceptor | Ingreso total |
|---|---|---|---|
| Peones y jornaleros | 600 | 200 | 120.000 |
| Trabajadores calificados | 250 | 400 | 100.000 |
| Empleados y comerciantes | 130 | 1.000 | 130.000 |
| Administradores y propietarios | 20 | 7.500 | 150.000 |
| **Total** | **1.000** | **500** | **500.000** |

**Paso 1. Participaciones.** El 2 % superior recibe $150/500 = 30\,\%$ del ingreso. El 60 % inferior recibe $120/500 = 24\,\%$. Veinte personas obtienen más que seiscientas.

**Paso 2. Gini entre grupos.** Con grupos ordenados de menor a mayor ingreso, la curva de Lorenz pasa por los puntos de población acumulada 0; 0,60; 0,85; 0,98; 1 y de ingreso acumulado 0; 0,24; 0,44; 0,70; 1. La curva de Lorenz dibuja qué fracción acumulada del ingreso reciben las fracciones acumuladas de la población, de la más pobre a la más rica; cuanto más se aleja de la diagonal, más desigual el reparto. El área bajo la curva, por trapecios, es

$$
\tfrac12\left[0{,}60(0{,}24)+0{,}25(0{,}68)+0{,}13(1{,}14)+0{,}02(1{,}70)\right]=\tfrac12(0{,}4962)=0{,}2481,
$$

y por tanto $G = 1 - 2(0{,}2481) \approx 0{,}504$. Como supone igualdad dentro de cada grupo, es una cota inferior de la desigualdad entre perceptores.

**Paso 3. Pobreza.** Fijamos una línea de 300. Solo los peones están debajo, con ingreso 200. La incidencia es $H = 0{,}60$. La brecha es

$$
FGT_1 = \frac{600}{1000}\cdot\frac{300-200}{300} = 0{,}20,
$$

y la severidad, $FGT_2 = 0{,}60\times(1/3)^2 \approx 0{,}067$.

**Paso 4. Una bonanza.** El precio del nitrato sube. Los propietarios pasan a percibir 12.500 cada uno; los peones, 240; los demás no cambian. El ingreso total es ahora $144.000+100.000+130.000+250.000=624.000$. El 2 % superior recibe $250/624\approx 40\,\%$. La pobreza, con la misma línea, mantiene la incidencia en 0,60, pero la brecha baja a $0{,}60\times 60/300=0{,}12$ y la severidad a $0{,}60\times 0{,}04=0{,}024$.

**Paso 5. Leer el conjunto.** Durante la bonanza, la participación superior subió diez puntos, la brecha de pobreza cayó en 40 % y la incidencia no se movió. Tres investigadores podrían titular «aumenta la concentración», «disminuye la pobreza» o «la pobreza se estanca», y cada uno citaría correctamente una fila del mismo cálculo.

**Paso 6. Preguntar por la movilidad.** ¿Cuántos peones del primer año eran trabajadores calificados en el segundo? La tabla no lo dice. Si 100 peones ascendieron y 100 calificados descendieron, ambas tablas serían idénticas a las que tenemos. La frase correcta es: «con estas fuentes podemos describir cambios en la distribución por grupos; no tenemos información sobre trayectorias individuales, y para obtenerla habría que vincular listas de raya, registros parroquiales o inscripciones electorales entre ambas fechas».

## 💻 Práctica en código

El programa hace visible el punto lógico central con datos **sintéticos**. Construye tres sociedades que parten de la misma distribución en cinco estratos y terminan exactamente en la misma distribución, pero con matrices de transición distintas: una inmóvil, una de movilidad por pasos cortos y una de sorteo completo. Para cada una calcula el Gini inicial y final, la proporción de personas que cambió de estrato y la correlación entre posición de origen y de destino.

```python
import random
from statistics import correlation

ingresos = [100, 200, 350, 600, 1500]
n_por = 4000

def gini(xs):
    xs = sorted(xs)
    n, total = len(xs), sum(xs)
    acumulado = sum((2 * i - n - 1) * x for i, x in enumerate(xs, 1))
    return acumulado / (n * total)

def inmovil(origen, rng):
    return list(origen)

def pasos_cortos(origen, rng):
    d = list(origen)
    for a in range(4):
        arriba = [i for i, s in enumerate(origen) if s == a and d[i] == a]
        abajo = [i for i, s in enumerate(origen) if s == a + 1 and d[i] == a + 1]
        k = int(0.25 * n_por)
        for i, j in zip(rng.sample(arriba, k), rng.sample(abajo, k)):
            d[i], d[j] = a + 1, a
    return d

def sorteo(origen, rng):
    d = list(origen)
    rng.shuffle(d)
    return d

origen = [s for s in range(5) for _ in range(n_por)]
g0 = gini([ingresos[s] for s in origen])
print("sociedad       Gini t0  Gini t1  cambia de estrato  corr(origen, destino)")
for nombre, regla in (("inmovil", inmovil), ("pasos cortos", pasos_cortos), ("sorteo", sorteo)):
    destino = regla(origen, random.Random(33))
    g1 = gini([ingresos[s] for s in destino])
    movidos = 100 * sum(a != b for a, b in zip(origen, destino)) / len(origen)
    r = correlation(origen, destino)
    print(f"{nombre:13s}  {g0:6.3f}   {g1:6.3f}   {movidos:10.1f} %      {r:6.2f}")
```

Las dos columnas de Gini son idénticas en las tres filas, por construcción: cada regla permuta posiciones sin crear ni destruir ninguna. Un observador con dos censos vería tres sociedades indistinguibles. Las dos últimas columnas cuentan otra historia: en la primera nadie se mueve y la correlación es 1; en la segunda cambia de estrato una parte sustancial de la población, pero el origen sigue prediciendo bien el destino; en la tercera se mueve alrededor del 80 % y la correlación es prácticamente nula.

El 80 % de la sociedad del sorteo merece atención. No es 100 % porque, con cinco estratos iguales, una de cada cinco personas vuelve a caer por azar en el suyo. Extiende el ejercicio haciendo que el estrato superior quede excluido del sorteo y se herede siempre: obtendrás una versión estilizada de una sociedad fluida en el medio y cerrada arriba. Luego borra al azar al 30 % de las personas, con mayor probabilidad si cambiaron de estrato, y observa cómo un enlace de registros selectivo sobrestima la persistencia.

## ⚖️ Qué sostiene la evidencia y qué no

Hay una afirmación que no es empírica sino lógica, y por eso es la más sólida: incidencia de la pobreza, desigualdad y movilidad pueden moverse en direcciones distintas, porque son propiedades diferentes de una distribución. Del lado de los datos, estamos bastante seguros de que las sociedades estatales preindustriales y primario-exportadoras mostraron con frecuencia desigualdades muy grandes de ingreso y mayores aún de riqueza, y de que la propiedad de la tierra y de otros recursos fue un componente central; fuentes independientes de tipos distintos coinciden en el orden de magnitud.

Con menos firmeza se sostiene que la desigualdad de ingresos en Chile tuvo fases marcadas de aumento y de reducción a lo largo de siglo y medio, ligadas a ciclos exportadores, inflación y configuraciones políticas, según la reconstrucción de Rodríguez Weber (2017). Los niveles en años concretos dependen de tablas sociales con supuestos por celda, así que el decimal importa menos que la forma de la trayectoria.

Aquí empieza el terreno discutido. Se debate si América Latina ha sido excepcionalmente desigual desde la época colonial o si su excepcionalidad es más reciente, y la posición de Williamson (2010) es una de las partes. También se disputa la magnitud de la persistencia social de muy largo plazo: los resultados con apellidos de Clark (2014) han recibido la objeción de que mezclan persistencia familiar con persistencia de grupo.

Lo que la evidencia no autoriza es una cadena de inferencias que se ve a menudo. Un Gini alto no produce por sí mismo inestabilidad política: hay sociedades muy desiguales con órdenes duraderos y crisis severas en sociedades menos desiguales. Tampoco puede inferirse movilidad de la expansión de una ocupación, ni compararse desigualdad entre épocas sin aclarar la unidad (persona, hogar, perceptor) y el concepto de ingreso.

Para un trabajo cliodinámico, el estándar razonable es reportar como mínimo una medida de la cola inferior, una de la superior y la estructura de los datos, y no afirmar nada sobre trayectorias sin observaciones vinculadas.

## 🌎 Desde Chile y América Latina

Chile ofrece una combinación instructiva de tradiciones. La historia social del bajo pueblo, con Salazar (1985) como referencia mayor, aporta categorías construidas desde la experiencia de los trabajadores y una desconfianza fundada hacia agregados que los hacen desaparecer. La historia económica cuantitativa aporta series y tablas sociales. La sociología de la estratificación aporta tablas de movilidad y un resultado que conviene retener: en la medición de Torche (2005), Chile combinaba una desigualdad muy alta con una fluidez relativa elevada en comparación internacional, con la barrera principal situada alrededor del vértice.

Ese perfil plantea una pregunta histórica interesante. Un orden con movimiento en los tramos medios y bajos y cierre en la cima podría ser políticamente más estable que uno uniformemente rígido, porque ofrece trayectorias visibles de mejora, o menos estable, porque produce aspirantes que chocan contra un techo. Las dos conjeturas son coherentes. Decidir entre ellas requiere cohortes, y esa es una agenda de archivo: matrículas de liceos y de la universidad, escalafones, registros electorales, guías profesionales.

En el resto de la región, tres advertencias pesan especialmente. La primera es la **etnicidad y el estatuto**: en los Andes o en Mesoamérica, categorías fiscales como tributario definían obligaciones distintas para personas con ingresos similares. La segunda es la **esclavitud**: en Brasil o en el Caribe, una tabla social que trate a personas esclavizadas como perceptores con ingreso de subsistencia describe mal la relación central, porque esas personas figuraban como riqueza de otros. La tercera es la **informalidad** contemporánea, que hace que las encuestas subestimen ingresos bajos irregulares y, a la vez, capturen muy mal los ingresos superiores.

## 🛠️ Taller y ejercicios

**Taller: la nota de medición.** Elige una frase de la forma «en el país X, durante la década Y, la situación social se deterioró». Escribe una nota de dos páginas con: tres reformulaciones de la frase, una como hipótesis de pobreza, una de desigualdad y una de movilidad; para cada una, la medida, la fuente que haría falta y su sesgo principal; un resultado hipotético que la refutaría; y la identificación de la versión que mejor corresponde a una teoría de inestabilidad nombrada. Para terminar, ponte en el lugar de un árbitro y busca un caso imaginario en que las tres reformulaciones tengan respuestas distintas. Si lo haces con otras personas, intercambien las notas y que cada una haga de árbitro de la ajena.

**Ejercicio 1 (básico).** En un pueblo ficticio de cinco hogares con ingresos 50, 80, 120, 200 y 550 y línea de pobreza 100, calcula incidencia y brecha.

<details>
<summary>Solución</summary>

Hay dos hogares pobres, de modo que $H = 2/5 = 0{,}40$. Las brechas relativas son $50/100 = 0{,}5$ y $20/100 = 0{,}2$. La brecha de pobreza es $(0{,}5+0{,}2)/5 = 0{,}14$. Se divide por cinco y no por dos: los no pobres entran con cero.

</details>

**Ejercicio 2 (básico-intermedio).** En el mismo pueblo, se transfieren 25 unidades del hogar de 50 al hogar de 80. ¿Qué ocurre con la incidencia y con la brecha? ¿Qué lección ilustra?

<details>
<summary>Solución</summary>

Los ingresos pasan a 25 y 105. Solo queda un hogar pobre: la incidencia baja de 0,40 a 0,20. La brecha relativa de ese hogar es 0,75, de modo que la brecha de pobreza sube de 0,14 a 0,15. Una transferencia regresiva entre pobres «redujo la pobreza» según el conteo. Es la objeción de Sen (1976) a usar la incidencia como única medida.

</details>

**Ejercicio 3 (intermedio).** En la tabla de San Caliche antes de la bonanza, supón que dentro del grupo de administradores y propietarios hay en realidad 18 personas con ingreso 3.000 y 2 con ingreso 48.000. Comprueba que el total no cambia y explica qué le ocurre al Gini calculado por grupos y al Gini verdadero.

<details>
<summary>Solución</summary>

El total es $18(3.000)+2(48.000)=54.000+96.000=150.000$, igual que antes. El Gini calculado con cuatro grupos no cambia, porque solo usa la media del grupo. El Gini entre perceptores sube, porque ahora existe dispersión intragrupo: dos personas concentran $96/500\approx 19\,\%$ del ingreso total. Por eso la tabla social entrega una cota inferior y es especialmente débil para la cola superior.

</details>

**Ejercicio 4 (intermedio-avanzado).** Una sociedad ficticia tiene 100 hijos de origen profesional, de los cuales 60 son profesionales, y 900 de otros orígenes, de los cuales 90 son profesionales. Una generación después, tras una expansión educativa, los números son 75 de 100 y 270 de 900. Calcula la razón de momios en ambas generaciones y comenta.

<details>
<summary>Solución</summary>

En la primera, los momios son $60/40 = 1{,}5$ y $90/810 \approx 0{,}111$, con razón 13,5. En la segunda, $75/25 = 3$ y $270/630 \approx 0{,}429$, con razón 7. La movilidad absoluta hacia la profesión se triplicó para los otros orígenes (de 10 % a 30 %) y la desigualdad relativa de oportunidades se redujo aproximadamente a la mitad. Si la segunda generación hubiese tenido 85 de 100 y 270 de 900, la razón habría sido $5{,}67/0{,}429\approx 13{,}2$: mucha movilidad absoluta nueva sin cambio apreciable en la relativa.

</details>

**Ejercicio 5 (avanzado).** Quieres contrastar la hipótesis de que el cierre del acceso a empleos públicos tras 1920 radicalizó a jóvenes de capas medias en Chile. Diseña la medición de la variable explicativa e identifica dos explicaciones rivales que producirían el mismo patrón.

<details>
<summary>Solución</summary>

Una medición razonable construye cohortes de egresados de liceos y de la universidad y estima, para cada cohorte, la proporción que accede a un puesto del escalafón público dentro de un plazo fijo, usando anuarios y nóminas; la variable es la caída de esa tasa respecto de cohortes anteriores. Primera rival: la inflación o los atrasos en el pago de sueldos deterioraron el ingreso de quienes *sí* accedieron; predice radicalización también entre empleados en funciones. Segunda rival: la difusión internacional de ideas tras 1917 y la reforma universitaria de Córdoba radicalizó a estudiantes con independencia de sus perspectivas laborales; predice un patrón similar en carreras con buena colocación. Comparar carreras o provincias con distinta exposición al cierre permite discriminar, sujeto a la selección en quién elige cada carrera.

</details>

## ⚠️ Errores frecuentes

**Usar el Gini como termómetro universal.** Es poco sensible a cambios en los extremos en comparación con medidas diseñadas para ellos, y no informa sobre pobreza ni sobre movilidad.

**Inferir movilidad de dos cortes.** Que haya más profesionales en 1920 que en 1890 no dice quiénes llegaron a serlo. Pudieron ser hijos de profesionales, inmigrantes o ambas cosas.

**Olvidar la unidad.** Pasar de ingreso por perceptor a ingreso por hogar o por adulto equivalente puede cambiar tanto el nivel como la tendencia, en particular cuando cambia el tamaño de los hogares.

**Comparar líneas de pobreza incomparables.** Una línea absoluta de 1900 y una relativa de 2000 miden conceptos diferentes. Encadenarlas en un mismo gráfico fabrica una historia.

**Tratar la tabla social como observación.** Muchas de sus celdas son supuestos. Sin fuente por celda y sin análisis de sensibilidad en las más débiles, el decimal del Gini resultante es decorativo.

**Atribuir a las personas la propiedad del promedio.** Que un grupo tenga movilidad baja no describe la capacidad ni el esfuerzo de sus miembros. Las tablas describen estructuras de oportunidad, y la redacción debe evitar convertirlas en rasgos de la gente.

## ✅ Autoevaluación y rúbrica

Imagina que alguien te dice que «la situación social empeoró» en el Chile del centenario y te pide tu opinión. Escribe, sin mirar la clase, cómo lo someterías a prueba con estas preguntas, y luego revisa dónde dudaste:

1. ¿Qué defecto de la incidencia corrige la brecha y qué defecto de la brecha corrige la severidad?
2. ¿Por qué una tabla social tiende a entregar una cota inferior de la desigualdad?
3. Construye dos matrices de transición distintas compatibles con la misma distribución final.
4. ¿Qué añade la razón de extracción a la comparación de coeficientes de Gini entre épocas?
5. ¿Qué medida pedirías para contrastar la bomba de riqueza y cuál para contrastar la sobreproducción de élites?
6. ¿En qué dirección sesga la elasticidad intergeneracional el uso de un solo año de ingreso paterno en una economía volátil, y por qué?

La nota de medición se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Separación de conceptos | 25 % | Mezcla pobreza y desigualdad | Formula las tres hipótesis | Construye un caso en que divergen |
| Elección de medida | 25 % | Usa Gini para todo | Medida pertinente para cada una | Justifica con el mecanismo teórico |
| Fuente y sesgo | 20 % | No nombra fuentes | Fuente y sesgo por hipótesis | Indica la dirección probable del sesgo |
| Refutabilidad | 15 % | Ningún resultado adverso | Un resultado que la refutaría | Añade una explicación rival |
| Redacción | 15 % | Esencializa grupos | Neutral y precisa | Distingue dato, estimación e interpretación |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La pobreza se mide contra un umbral; importa cuántos están debajo y también qué tan lejos.
> - La desigualdad mira cómo se reparte el total.
> - El Gini resume desigualdad, pero no informa sobre pobreza ni movilidad.
> - Para hablar de movilidad hay que seguir a personas o a familias.
> - Muchas cifras históricas de distribución contienen celdas que son supuestos.
>
> **Si te quedas con una sola idea:** menos pobreza no significa menos desigualdad, y ninguna de las dos te dice si se puede subir.
>
> 💡 **Tip:** Ante cada medida, pregúntate qué podría empeorar sin que ese número se entere.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Sen, A. (1976). *Poverty: An ordinal approach to measurement*. Econometrica. — Crítica fundacional del conteo de pobres. Leer primero los axiomas y construir un contraejemplo propio para cada uno.
- Foster, J., Greer, J., Thorbecke, E. (1984). *A class of decomposable poverty measures*. Econometrica. — La familia de índices usada en el ejemplo trabajado. Atender a la propiedad de descomposición por subgrupos.
- Atkinson, A. B. (1970). *On the measurement of inequality*. Journal of Economic Theory. — Explicita el juicio normativo contenido en todo índice. Leer preguntando qué parte de la distribución pesa en el propio argumento histórico.
- Milanovic, B., Lindert, P. H., Williamson, J. G. (2011). *Pre-industrial inequality*. The Economic Journal. — Tablas sociales comparadas y razón de extracción. Leer la construcción de las tablas antes que la comparación.
- Williamson, J. G. (2010). *Five centuries of Latin American income inequality*. Revista de Historia Económica / Journal of Iberian and Latin American Economic History. — Tesis discutida sobre la desigualdad latinoamericana de largo plazo. Leer separando qué es dato y qué es inferencia.
- Rodríguez Weber, J. E. (2017). *Desarrollo y desigualdad en Chile (1850-2009): historia de su economía política*. Centro de Investigaciones Diego Barros Arana. — Referencia central para el caso chileno. Empezar por la metodología de tablas sociales dinámicas.
- Salazar, G. (1985). *Labradores, peones y proletarios: formación y crisis de la sociedad popular chilena del siglo XIX*. Ediciones Sur. — Historia social desde abajo. Leer preguntando qué experiencias quedarían invisibles en un índice.
- Torche, F. (2005). *Unequal but fluid: Social mobility in Chile in comparative perspective*. American Sociological Review. — Desigualdad alta con fluidez considerable. Leer la distinción entre movilidad absoluta y relativa aplicada al caso.
- Long, J., Ferrie, J. (2013). *Intergenerational occupational mobility in Great Britain and the United States since 1850*. American Economic Review. — Ejemplo de enlace censal. Atender a quiénes se pierden en el enlace y leer también el debate posterior.
- Clark, G. (2014). *The Son Also Rises: Surnames and the History of Social Mobility*. Princeton University Press. — Tesis de alta persistencia con apellidos. Leer preguntando qué distingue persistencia familiar de persistencia de grupo.
- Chetty, R., Hendren, N., Kline, P., et al. (2014). *Where is the land of opportunity? The geography of intergenerational mobility in the United States*. The Quarterly Journal of Economics. — Variación territorial de la movilidad. Leer los mapas con la pregunta de qué significa un promedio nacional.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C032 · Inflación y salarios reales](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md) | [Bloque B06](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C034 · Producción, recursos y comercio →](../B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md) |

🧪 **Práctica del bloque B06:** [Laboratorio](../../labs/B06.md) · [Notebook](../../notebooks/B06.md) · [Evaluación](../../evaluacion/B06.md)
