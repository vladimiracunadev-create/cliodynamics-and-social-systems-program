<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C028 · Salud, epidemias y shocks](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C030 · Migración, recursos y adaptación →](../B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
<!-- /nav -->

# C029 · Trabajo, capital humano y empleo

> **Bloque:** [B05 · Demografía y condiciones materiales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — las identidades entre tasas laborales son exactas y la expansión educativa está bien documentada, pero las series históricas de ocupación son muy sensibles a definiciones y el efecto de la escolaridad sobre el crecimiento está en discusión.

![Mapa de la clase C029](../../assets/diagramas/clases/C029.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De lo que esconden frases como «bajó el desempleo» o «subió la educación». Pueden venir con cifras correctas y contar una historia falsa, porque depende de a quién se cuenta, a qué se le llama trabajo y quiénes forman el total.
>
> **Piénsalo así.** Imagina que en un grupo de amigos había tres buscando pareja sin suerte, y este año dos se aburrieron y dejaron de buscar. Bajó muchísimo la cantidad de gente buscando sin encontrar. Nadie diría que les fue mejor.
>
> **Al terminar vas a poder** elegir el indicador laboral o educativo que responde tu pregunta y notar cuándo una serie salta porque cambió la definición.
<!-- /intro -->

## 🏛️ Caso de apertura

Entre fines del siglo XIX y las primeras décadas del XX, los censos chilenos registran algo desconcertante: la proporción de mujeres a las que se atribuye una ocupación cae de manera pronunciada, precisamente durante un periodo de urbanización, expansión fabril y visibilidad creciente de las obreras en la prensa, los sindicatos y el debate público. Si la serie se toma al pie de la letra, la modernización chilena habría expulsado a las mujeres del trabajo en masa.

Elizabeth Quay Hutchison examinó ese problema en su historia del género, el trabajo y la política en el Chile urbano entre 1900 y 1930. Su análisis muestra que la caída registrada no puede leerse directamente como un retiro: el trabajo femenino realizado en el hogar o a domicilio —costura, lavado, otras labores a destajo— era especialmente vulnerable a ser clasificado fuera de la población ocupada, y las categorías estadísticas se construyeron en diálogo con ideas sobre qué labores eran apropiadas para cada sexo. A la vez, hubo transformaciones reales en la composición del empleo femenino, con retroceso de ciertos oficios y avance de otros (Hutchison, 2001).

El caso no es una rareza chilena. Jane Humphries y Carmen Sarasúa, revisando la evidencia europea, argumentan que las fuentes censales subregistraron sistemáticamente el trabajo de las mujeres, sobre todo el agrícola, el familiar, el estacional y el domiciliario, y que la reconstrucción con fuentes alternativas puede elevar mucho las tasas de participación históricas (Humphries y Sarasúa, 2012). Claudia Goldin había mostrado para Estados Unidos que la historia de la participación femenina cambia de forma cuando se incorporan las trabajadoras en granjas, en casas de huéspedes y en manufactura doméstica (Goldin, 1990).

Ahora lee esta frase, que podría pertenecer a una investigación cliodinámica: «Usamos la tasa de participación laboral censal como indicador de presión sobre el mercado de trabajo entre 1875 y 1930». Escribe antes de seguir qué ocurriría con esa variable si el manual censal cambió la clasificación de las costureras a domicilio en la mitad del periodo. La respuesta es incómoda: el modelo encontraría un quiebre, le asignaría un coeficiente y lo atribuiría a la economía.

## 🎯 Propósito

«Bajó el desempleo», «las mujeres se incorporaron al trabajo», «la educación formó una fuerza laboral moderna». Son tres frases habituales en la historia social y económica, y las tres pueden ser falsas siendo verdaderas las cifras que las acompañan. La tasa de desocupación puede caer porque la gente dejó de buscar empleo. La participación femenina puede subir porque un censo empezó a contar como trabajo lo que el anterior llamaba quehaceres domésticos. Y la escolaridad media puede aumentar sin que ningún adulto haya estudiado un día más, solo porque murieron cohortes mayores menos escolarizadas.

La decisión de investigación que esta clase habilita es **elegir el indicador laboral o educativo que corresponde a una pregunta histórica, con su numerador, su denominador y su definición de trabajo explícitos, y reconstruir una serie comparable cuando la definición cambió**. Es una destreza poco glamorosa y con consecuencias grandes: buena parte de los modelos que en bloques posteriores usan salarios, empleo o educación como predictores de estabilidad heredan sin avisar las decisiones de un jefe de censo.

En el caso conductor del bloque, la transición demográfica chilena, el trabajo es la articulación entre población y condiciones materiales. La estructura por edades de [C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md) determina cuántas personas *podrían* trabajar; la urbanización de [C027](../B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md) cambia en qué; la mortalidad de [C028](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md), cuántos años rinde la formación de una persona. Al terminar la clase deberías poder mirar una serie chilena de ocupación o de alfabetismo y decir qué mide, qué deja fuera y qué parte de su movimiento es aritmética.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Calcular** tasas de participación, ocupación y desocupación y explicitar la identidad que las vincula.
2. **Explicar** cómo una caída de la desocupación puede coexistir con una caída del empleo.
3. **Reconstruir** una tasa de participación histórica bajo definiciones estrecha y amplia de trabajo, con cotas.
4. **Distinguir** escolaridad, alfabetismo, habilidades y credenciales, y relacionarlas con las teorías del capital humano y de la señalización.
5. **Separar** el cambio en un promedio educativo debido a reemplazo de cohortes del debido a cambios dentro de cada cohorte.
6. **Evaluar** el modelo de oferta ilimitada de trabajo y sus predicciones sobre salarios en economías con un gran sector de subsistencia.
7. **Redactar** una conclusión laboral histórica que declare universo, definición y alcance.

**Prerrequisitos:** demografía histórica ([C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)), estructura por edades ([C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)), magnitudes, tasas y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)) y fuentes primarias y secundarias ([C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)). Los salarios reales se estudian después, en [C032](../B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md).

## 🧩 Conceptos clave

**Población en edad de trabajar.** Personas por encima de una edad mínima convencional. *Definición operacional:* se fija la edad de corte (por ejemplo, 15 años) y se mantiene constante en toda la serie. *Contraejemplo:* comparar un censo que pregunta ocupación desde los 10 años con otro que pregunta desde los 15 cambia a la vez numerador y denominador, en sociedades donde el trabajo infantil era considerable.

**Fuerza de trabajo y participación.** La fuerza de trabajo $L$ es la suma de personas ocupadas $E$ y desocupadas $U$; la tasa de participación la divide por la población en edad de trabajar $P$. *Definición operacional:* $p=(E+U)/P$, con criterios explícitos de qué es estar ocupado y qué es buscar empleo. *Contraejemplo:* llamar participación a la proporción de personas con oficio declarado. Un oficio puede ser una identidad estable de alguien que hace años no trabaja en él.

**Tasa de desocupación y tasa de ocupación.** *Definición operacional:* la desocupación es $u=U/(E+U)$, con la fuerza de trabajo como denominador; la ocupación es $e=E/P$, con la población en edad de trabajar. Están ligadas por la identidad $e=p(1-u)$. *Contraejemplo:* dividir los desocupados por la población total y comparar el resultado con una tasa oficial de desocupación.

**Frontera de producción y definición de trabajo.** Regla que decide qué actividades cuentan como trabajo. *Definición operacional:* una lista de actividades y condiciones —remuneración, horas mínimas, destino del producto, relación con el jefe de hogar— que permite clasificar casos. *Contraejemplo:* una campesina que cultiva, hila y vende excedentes dos meses al año puede ser ocupada, inactiva o ayudante familiar según el manual, sin que cambie un minuto de su jornada.

**Capital humano.** Conjunto de conocimientos, habilidades y salud incorporados en las personas y capaces de elevar su productividad. La formulación clásica trata la educación como inversión (Schultz, 1961; Becker, 1964). *Definición operacional:* ningún indicador lo mide entero; se usan años de escolaridad, alfabetismo, numeracia o pruebas, cada uno con su alcance. *Contraejemplo:* atribuir capital humano nulo a una sociedad de baja alfabetización, ignorando saberes agrícolas, mineros, textiles o náuticos transmitidos fuera de la escuela.

**Señalización.** Mecanismo por el cual una credencial educativa eleva el salario porque revela atributos que la persona ya tenía, sin que la educación los haya producido. El modelo de referencia es de Michael Spence (Spence, 1973). *Definición operacional:* bajo señalización pura, ampliar la credencial a todos no eleva la productividad agregada. *Contraejemplo:* un curso de soldadura que permite soldar lo que antes no se podía soldar tiene un componente de capital humano que ninguna teoría de la señal explica.

## 📖 Desarrollo

### Origen intelectual: tres maneras de contar brazos

La estadística laboral moderna combina tres herencias. La primera es **censal y ocupacional**: preguntar a cada persona cuál es su profesión u oficio. Es la herencia de los censos del siglo XIX y produce fotografías de identidades laborales, filtradas por el enumerador y por el jefe de hogar que suele responder.

La segunda es la del **mercado de trabajo**, que se consolidó en el siglo XX en torno al problema del desempleo industrial. Su pregunta es qué hizo cada persona durante un periodo de referencia breve: trabajó, buscó trabajo o ninguna de las dos cosas. De ahí provienen la fuerza de trabajo y la tasa de desocupación. Es una arquitectura pensada para asalariados urbanos, y se aplica con incomodidad a economías campesinas, a trabajos familiares y a la informalidad.

La tercera es la del **desarrollo y el excedente de trabajo**. W. Arthur Lewis propuso pensar muchas economías como la coexistencia de un sector capitalista y un sector de subsistencia con trabajo tan abundante que el primero puede expandirse durante mucho tiempo sin que suban los salarios; los beneficios se reinvierten y el proceso continúa hasta que el excedente se agota (Lewis, 1954). Aquí la variable decisiva deja de ser el desempleo abierto, que puede ser bajo, y pasa a ser la cantidad de personas subocupadas que estarían disponibles a un salario poco superior al de subsistencia.

Cada herencia responde una pregunta diferente. Un historiador que quiera saber en qué se ganaba la vida la gente necesita la primera; uno que quiera medir una crisis cíclica en una ciudad industrial, la segunda; uno que quiera explicar décadas de salarios estancados con producción creciente, la tercera.

### Mecanismo: del número de personas al trabajo disponible

La cadena que va de la demografía al empleo tiene varios pasos, y en cada uno hay un cociente. Es útil escribir el producto por habitante como

$$
\frac{Y}{N}=\frac{Y}{E}\times\frac{E}{L}\times\frac{L}{P}\times\frac{P}{N},
$$

donde $N$ es la población total. De izquierda a derecha: producto por persona ocupada, uno menos la tasa de desocupación, participación y proporción de población en edad de trabajar. La identidad obliga a localizar cualquier explicación. Si alguien dice que el país se enriqueció porque se educó, está hablando principalmente del primer factor; si dice que se enriqueció por el bono demográfico, del último; si dice que la crisis lo empobreció vía desempleo, del segundo.

```mermaid
flowchart TD
    A[Poblacion total] --> B[Poblacion en edad de trabajar]
    B --> C{Hace algo que la definicion llama trabajo}
    C -->|Si| D[Ocupados]
    C -->|No| E{Busca empleo}
    E -->|Si| F[Desocupados]
    E -->|No| G[Inactivos: cuidado, estudio, desaliento, trabajo no reconocido]
    D --> H[Fuerza de trabajo]
    F --> H
    H --> I[Tasa de desocupacion]
    D --> J[Tasa de ocupacion]
    H --> K[Tasa de participacion]
    L[Cambio de manual censal] --> C
    M[Perspectivas de encontrar empleo] --> E
```

Los dos nodos inferiores son los que producen la mayor parte de los malentendidos. `L` mueve personas entre `D` y `G` por decisión administrativa. `M` mueve personas entre `F` y `G` por desaliento: cuando buscar parece inútil, se deja de buscar, y la tasa de desocupación mejora. Por eso la tasa de ocupación suele ser un indicador más robusto del estado del mercado de trabajo que la de desocupación, aunque siga expuesta a `L`.

### Medición: qué fuente ve qué trabajo

Los **censos** ven bien el empleo asalariado urbano con denominación reconocible y ven mal el trabajo familiar, estacional, múltiple o a domicilio. Registran por lo general una ocupación principal, de modo que borran la pluriactividad, que fue la norma para gran parte de la población rural.

Las **planillas de empresa** dan salarios, días y dotaciones con detalle, para empresas que sobrevivieron y conservaron archivos. Sobrerrepresentan firmas grandes, mineras, ferroviarias y estatales. No ven a quien nunca fue contratado.

Las **estadísticas de conflictos, accidentes y organizaciones** ven a los trabajadores cuando hicieron algo que interesó al Estado o a la prensa. Peter DeShazo reconstruyó la historia de los trabajadores urbanos y los sindicatos chilenos entre 1902 y 1927 combinando prensa obrera, prensa comercial, registros oficiales y archivos, y ese cruce es precisamente lo que le permite discutir condiciones de vida, composición de la fuerza laboral y movilización en un mismo argumento (DeShazo, 1983).

Las **fuentes judiciales, notariales y de beneficencia** ven trabajos de manera incidental: una testigo que declara qué hacía cuando vio el incendio, una solicitante de auxilio que describe cómo se mantiene. Son valiosas porque no fueron diseñadas para clasificar ocupaciones, y son difíciles porque la probabilidad de aparecer en ellas no es aleatoria.

La regla práctica es triangular y documentar. Cuando dos fuentes discrepan en la participación femenina por un factor de dos, el promedio de ambas no es una estimación mejor. Lo que corresponde es reconstruir qué actividades cuenta cada una y reportar la serie bajo cada definición.

### Capital humano: cuatro cosas distintas

Bajo la palabra educación se miden al menos cuatro objetos. La **exposición escolar** (matrícula, asistencia, años aprobados) mide tiempo en una institución. El **alfabetismo** mide una competencia mínima, a menudo autodeclarada, con umbrales que van desde firmar hasta leer un texto. Las **habilidades** (numeracia, comprensión, oficio) se miden con pruebas o con indicadores indirectos como la atracción por dígitos vista en [C026](../B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md). Y las **credenciales** (certificados, títulos) miden un reconocimiento institucional con valor de cambio.

Los cuatro pueden divergir. Una expansión de matrícula con escuelas sin maestros eleva la exposición y poco las habilidades. Una inflación de títulos eleva credenciales sin elevar productividad, como predeciría la señalización. Lant Pritchett planteó el problema en su forma más incómoda: en comparaciones entre países en desarrollo, el crecimiento acelerado de la escolaridad no mostraba la asociación con el crecimiento del producto por trabajador que la teoría simple haría esperar, y propuso explicaciones que van desde la baja calidad escolar hasta instituciones que dirigen a las personas educadas hacia actividades redistributivas en lugar de productivas (Pritchett, 2001).

La última hipótesis conecta directamente con la cliodinámica. Si el número de personas con credenciales crece más deprisa que el número de posiciones que esas credenciales prometen, el resultado puede ser una masa de aspirantes frustrados. Esa es una de las piezas de la teoría de la sobreproducción de élites, que [C045](../B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md) somete a examen. Para contrastarla hacen falta dos series independientes, credenciales y posiciones, y ambas tienen los problemas de definición de esta clase.

### Variantes: trabajo coercido, trabajo familiar, trabajo itinerante

El modelo implícito en la tasa de desocupación es una persona libre de aceptar o rechazar un empleo asalariado. Para gran parte de la historia ese modelo es falso. Bajo esclavitud, servidumbre, deudas de enganche o leyes de vagancia, la tasa de ocupación puede ser altísima precisamente porque no trabajar está prohibido. Una ocupación «plena» obtenida por coerción y una obtenida por demanda de trabajo producen la misma cifra.

En el Chile del siglo XIX, Gabriel Salazar mostró hasta qué punto la formación de una fuerza de trabajo disciplinada fue un proceso conflictivo: campesinos que perdían acceso a la tierra, peones que se desplazaban evitando la sujeción, mujeres que sostenían economías propias en ranchos y arrabales, y autoridades y patrones que legislaban y vigilaban para convertirlos en asalariados estables (Salazar, 1985). Un indicador de «oferta de trabajo» calculado sobre ese periodo mide, en parte, el éxito de esa presión.

La consecuencia metodológica es agregar siempre una variable o, como mínimo, un párrafo sobre el régimen de trabajo: qué podía hacer la persona si rechazaba el empleo. Sin eso, comparar tasas entre periodos con regímenes distintos es comparar el mismo cociente aplicado a relaciones sociales diferentes.

### Frontera: reconstrucción con texto, microdatos y trabajo no remunerado

Tres líneas amplían hoy lo que puede saberse. La primera es el uso de **microdatos censales** digitalizados, que permite reclasificar ocupaciones con criterios uniformes en vez de heredar las tabulaciones publicadas. La segunda es la **extracción sistemática de actividades desde texto**: en lugar de buscar el sustantivo (costurera, peón), se buscan verbos (cosió, acarreó, lavó) en expedientes judiciales y otras fuentes, lo que recupera trabajo que no tenía nombre de oficio. Es un terreno natural para las técnicas de [C059](../B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md), con la obligación de validar contra lectura humana. La tercera son las reconstrucciones del **trabajo no remunerado de cuidado y domésticos** mediante supuestos de uso del tiempo, que reintroducen en la contabilidad una masa de horas que la frontera de producción convencional deja fuera.

Ninguna elimina el problema de fondo, que es conceptual. No existe la tasa verdadera de participación de 1907 esperando ser descubierta: existen varias tasas, correspondientes a varias definiciones defendibles de trabajo. Lo que sí puede exigirse es que una comparación en el tiempo mantenga constante la definición, o que muestre cuánto de su resultado depende de no hacerlo.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C029](../../assets/diagramas/clases/C029-ejemplo.svg)

Trabajaremos con San Hilario, una ciudad **ficticia** con dos censos separados por veinte años. El primero contaba como ocupadas a las costureras y lavanderas a domicilio y a las ayudantes familiares; el segundo las clasificó como dedicadas a quehaceres del hogar. Todas las cifras son inventadas.

| Mujeres de 15 años o más (ficticio) | Censo A | Censo B |
|---|---|---|
| Población | 10.000 | 11.000 |
| Registradas como ocupadas | 3.200 | 1.430 |
| De ellas, a domicilio o ayudantes familiares | 1.900 | 0 (no se cuentan) |
| Evidencia externa sobre trabajo a domicilio y familiar en B | — | entre 900 y 2.100 |

La última fila resume, supongamos, lo que permiten inferir una matrícula municipal de talleres y una muestra de expedientes. No se registra desocupación femenina en ninguno de los dos censos, de modo que participación y ocupación coinciden.

**Paso 1. La lectura literal.**

$$
p_A=\frac{3\,200}{10\,000}=32{,}0\,\%,\qquad p_B=\frac{1\,430}{11\,000}=13{,}0\,\%.
$$

El titular sería: la participación femenina cayó 19 puntos porcentuales en veinte años, un desplome de casi 60 %.

**Paso 2. Definición estrecha constante.** Aplicamos al censo A la regla del censo B, excluyendo a las 1.900 trabajadoras a domicilio y familiares:

$$
p_A^{\text{estrecha}}=\frac{3\,200-1\,900}{10\,000}=13{,}0\,\%.
$$

Con la misma regla en ambas fechas, la participación es 13,0 % y 13,0 %. **El cambio es cero.** Los diecinueve puntos eran, en su totalidad, el cambio de manual.

**Paso 3. Definición amplia constante.** Ahora aplicamos al censo B la regla del censo A, usando las cotas de la evidencia externa:

$$
p_B^{\text{amplia}}\in\left[\frac{1\,430+900}{11\,000};\;\frac{1\,430+2\,100}{11\,000}\right]=[21{,}2\,\%;\;32{,}1\,\%].
$$

Bajo la definición amplia, la participación pasó de 32,0 % a algún valor entre 21,2 % y 32,1 %. El cambio está entre una caída de 10,8 puntos y una estabilidad completa.

**Paso 4. Separar composición.** Obsérvese que la definición estrecha no cambió y la amplia pudo caer. Ambas cosas son compatibles con una transformación real: si la producción fabril desplazó parte de la costura a domicilio, habría menos trabajo femenino amplio sin que se moviera el trabajo femenino en establecimientos. Para saberlo, la magnitud que interesa es el número dentro del intervalo 900–2.100, y eso señala dónde invertir el esfuerzo de archivo.

**Paso 5. Preguntar qué dato compraría una conclusión.** Supón que se querría afirmar que la participación amplia cayó *al menos cinco puntos*. Eso exige $p_B^{\text{amplia}}\le 27\,\%$, es decir, un total de ocupadas no mayor que $0{,}27\times 11\,000=2\,970$ y por tanto un trabajo a domicilio y familiar no superior a 1.540. La pregunta de archivo queda formulada con exactitud: ¿puede establecerse que en la fecha B había menos de unas 1.540 mujeres en esas actividades?

**Paso 6. Comprobar la sensibilidad al denominador.** Si el censo B hubiese preguntado ocupación desde los 12 años, con 900 niñas de 12 a 14 en el denominador y ninguna contada como ocupada, la tasa publicada habría sido $1\,430/11\,900\approx 12{,}0\,\%$: un punto menos, sin cambio alguno en la conducta de nadie.

**Paso 7. Redactar.** «La tasa censal de ocupación femenina de San Hilario pasa de 32 % a 13 %, pero la caída coincide con la exclusión del trabajo a domicilio y familiar. Con definición estrecha constante no hay cambio. Con definición amplia, la tasa final se sitúa entre 21 % y 32 %, lo que admite desde una caída de unos 11 puntos hasta la estabilidad. Afirmar una caída de al menos cinco puntos requeriría establecer que esas actividades ocupaban a menos de unas 1.540 mujeres».

## 💻 Práctica en código

El programa trabaja con poblaciones **sintéticas** y muestra dos artefactos. El primero es el del desaliento: se compara un mercado de trabajo antes y después de una crisis en la que se destruyen empleos y una parte de los desocupados deja de buscar. El segundo es el del reemplazo de cohortes: se calcula la escolaridad media de los adultos en tres fechas en un mundo donde nadie estudia después de los veinte años.

```python
def tasas(ocupados, desocupados, inactivos):
    fuerza = ocupados + desocupados
    edad = fuerza + inactivos
    return 100*fuerza/edad, 100*ocupados/edad, 100*desocupados/fuerza

print("escenario                 particip.  ocupacion  desocupacion")
E, U, I, perdidos = 8000, 1000, 6000, 700
casos = [("antes", E, U, I)]
for salida in (0.0, 0.5, 0.8):
    u = U + perdidos
    fuera = round(salida * u)
    casos.append((f"crisis, deja de buscar {salida:.0%}", E - perdidos, u - fuera, I + fuera))
for nombre, e, u, i in casos:
    p, o, d = tasas(e, u, i)
    print(f"{nombre:26s} {p:7.1f}   {o:7.1f}    {d:7.1f}")
    assert abs(o - p * (1 - d/100)) < 1e-9          # identidad e = p(1-u)

# Reemplazo de cohortes: cada cohorte fija su escolaridad a los 20 anios.
def escolaridad(nacimiento):
    return 2.0 + 0.11 * (nacimiento - 1880)

def peso(edad):
    return 0.975 ** (edad - 20)

print("\nanio   media adultos 20-69   cohorte de 20 anios")
for anio in (1930, 1950, 1970):
    edades = range(20, 70)
    w = sum(peso(a) for a in edades)
    media = sum(peso(a) * escolaridad(anio - a) for a in edades) / w
    print(f"{anio}        {media:5.2f}                 {escolaridad(anio-20):5.2f}")
```

Lee la primera tabla por columnas. La ocupación cae exactamente lo mismo en los tres escenarios de crisis, porque se destruyeron los mismos empleos. La desocupación, en cambio, depende por completo de cuántas personas dejan de buscar: sube con fuerza si nadie se retira, queda ya *por debajo* de la tasa anterior a la crisis si se retira la mitad y, con un retiro de 80 %, cae a menos de la mitad de esa tasa. Un ministro, o un historiador con una sola serie, podría anunciar una mejora. La línea con `assert` comprueba en cada caso que la identidad $e=p(1-u)$ se cumple.

La segunda tabla muestra la inercia educativa. Cada cohorte tiene más escolaridad que la anterior y nadie cambia después de los veinte años, de modo que la media adulta sube de fecha en fecha solo porque entran personas más escolarizadas y salen otras menos. Además, la media adulta está siempre muy por detrás de la cohorte joven. De ahí dos advertencias: una reforma escolar puede tardar décadas en verse en el promedio nacional, y un aumento del promedio en cierta década puede ser obra de políticas de treinta años antes. Atribuirlo al gobierno de turno es un error de fechas.

Como extensión, agrega a la segunda simulación una mortalidad menor para las personas con más escolaridad y calcula qué parte del aumento de la media se debe entonces a supervivencia selectiva. Compara el resultado con la descomposición de Kitagawa presentada en [C028](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md), que se aplica sin cambios a promedios.

## ⚖️ Qué sostiene la evidencia y qué no

**Sostiene con firmeza** las identidades contables entre participación, ocupación y desocupación, y por tanto la posibilidad de que la desocupación baje mientras el empleo cae. Sostiene también que la escolaridad y el alfabetismo se expandieron de manera muy grande en Chile a lo largo del siglo XX: hacia 1920, año de la ley de instrucción primaria obligatoria, alrededor de la mitad de la población no sabía leer, y a fines de siglo el analfabetismo adulto se medía en cifras de un dígito.

**Sostiene con firmeza, asimismo,** que las estadísticas censales históricas subregistraron el trabajo de las mujeres. La dirección del sesgo está documentada en varios países con fuentes independientes, incluido Chile. Su magnitud varía por lugar, fecha y sector y debe estimarse caso a caso.

**Sostiene moderadamente** que la educación eleva ingresos individuales a través de una combinación de capital humano y señalización. La asociación individual entre escolaridad e ingreso es muy regular; el reparto entre ambos mecanismos es más difícil de identificar.

**Es materia de debate** el efecto de la expansión educativa sobre el crecimiento agregado, donde la comparación entre países ha producido resultados decepcionantes que admiten explicaciones de medición, de calidad e institucionales. Es materia de debate también la utilidad del modelo de oferta ilimitada de trabajo para periodos concretos: describe bien ciertos episodios de salarios estancados con producción creciente y compite con explicaciones basadas en poder de negociación y coerción, que predicen el mismo estancamiento por otra vía.

**Es materia de debate** la forma de largo plazo de la participación femenina. La hipótesis de una curva en U a lo largo del desarrollo tiene apoyo, y una parte del tramo descendente puede estar producida o exagerada por el subregistro que esta clase estudia.

**No sostiene** que una tasa de desocupación baja indique bienestar; que la ausencia de ocupación registrada indique ausencia de trabajo; que los años de escolaridad midan habilidades comparables entre épocas; ni que un aumento simultáneo de educación y conflicto demuestre sobreproducción de élites. Para esto último faltan, como mínimo, la serie de posiciones disponibles y una comparación con periodos donde la brecha creció sin conflicto.

## 🌎 Desde Chile y América Latina

La historia laboral chilena ofrece tres problemas de medición que son, a la vez, problemas sustantivos. El primero es el **ciclo exportador**. En una economía salitrera, la demanda de trabajo en el norte dependía del precio internacional y de decisiones de los productores, con paralizaciones que arrojaban de golpe a miles de trabajadores a los puertos y a la zona central. Michael Monteón estudió esa economía y sus consecuencias políticas (Monteón, 1982). Para nuestras tasas, la implicación es que una fotografía censal tomada en un año de auge y otra en un año de crisis difieren por coyuntura, y unirlas con una línea recta fabrica una tendencia.

El segundo es la **informalidad**, término posterior para un fenómeno antiguo. En gran parte de América Latina, una fracción grande de los ocupados ha trabajado por cuenta propia, en unidades familiares o sin protección legal. En esas condiciones la desocupación abierta puede ser baja porque casi nadie puede permitirse no trabajar, y la variable informativa es la calidad del empleo. Exportar a la región la tasa de desocupación como termómetro principal importa un supuesto sobre seguros de desempleo y ahorro que no se cumple.

El tercero es el **género de las categorías**, del que trata el caso de apertura. Las leyes de protección del trabajo de mujeres y niños, el ideal del salario familiar masculino y la estadística laboral se desarrollaron juntos. Que una mujer figure como inactiva puede ser, simultáneamente, un error de medición y una huella de un proyecto político. La investigación debe conservar ambas lecturas.

Para construir series chilenas, la compilación de Díaz, Lüders y Wagner reúne indicadores de largo plazo con documentación de fuentes (Díaz, Lüders y Wagner, 2016). Para interpretarlas, DeShazo, Hutchison y Salazar son lecturas que conviene hacer antes de correr la primera regresión.

## 🛠️ Taller y ejercicios

**Taller (120 minutos, en parejas): la misma ciudad, dos manuales.** Tomen dos censos chilenos, o dos tabulaciones ocupacionales cualesquiera separadas por al menos quince años, o bien construyan un par ficticio rotulado como tal. Elaboren: una tabla de correspondencia entre categorías de ambos, con las ambiguas marcadas; la tasa de ocupación por sexo bajo una definición estrecha y una amplia; una lista de tres fuentes que permitirían acotar las categorías ambiguas; la conclusión más fuerte que sobrevive a ambas definiciones, y la conclusión llamativa que no sobrevive. Añadan a la ficha demográfica de [C025](../B05-demografia-y-condiciones-materiales/C025-demografia-historica.md) la estructura ocupacional de su provincia en la fecha final, con la definición usada.

**Ejercicio 1 (básico).** En una localidad ficticia trabajan 80 personas, 20 buscan trabajo y 100 personas en edad de trabajar no participan. Calcula participación, ocupación y desocupación. Después supón que 10 desocupados dejan de buscar y recalcula.

<details>
<summary>Solución</summary>

Inicialmente: participación $100/200=50\,\%$; ocupación $80/200=40\,\%$; desocupación $20/100=20\,\%$. Tras el retiro: participación $90/200=45\,\%$; ocupación $80/200=40\,\%$; desocupación $10/90\approx 11{,}1\,\%$. La desocupación cayó casi nueve puntos y nadie consiguió empleo.

</details>

**Ejercicio 2 (básico-intermedio).** Entre dos fechas, el producto por habitante de un país ficticio sube 32 %. En el mismo intervalo, la proporción de población en edad de trabajar sube 10 %, la participación sube 20 % y la tasa de ocupados sobre fuerza de trabajo ($E/L$) no cambia. ¿Cuánto cambió el producto por persona ocupada? Interpreta.

<details>
<summary>Solución</summary>

Por la identidad multiplicativa, $1{,}32=g\times 1{,}00\times 1{,}20\times 1{,}10$, de donde $g=1{,}32/1{,}32=1$. El producto por persona ocupada no cambió. Todo el aumento del producto por habitante se debe a que hay más personas en edad de trabajar y a que una fracción mayor de ellas participa. Un relato de «milagro de productividad» sería incorrecto. Si parte del aumento de participación fuese reclasificación censal de trabajadoras, incluso el producto por habitante atribuido a la participación merecería otra lectura.

</details>

**Ejercicio 3 (intermedio).** En San Hilario, supón que la evidencia externa mejora y acota el trabajo a domicilio y familiar en B entre 1.200 y 1.400 mujeres. Recalcula el intervalo de participación amplia y el del cambio respecto de A. ¿Puede afirmarse ahora una caída de al menos cinco puntos?

<details>
<summary>Solución</summary>

Participación amplia en B: entre $2\,630/11\,000\approx 23{,}9\,\%$ y $2\,830/11\,000\approx 25{,}7\,\%$. El cambio respecto de 32,0 % es una caída de entre 6,3 y 8,1 puntos. Sí puede afirmarse una caída de al menos cinco puntos bajo definición amplia, condicional a la validez de las nuevas cotas. Bajo definición estrecha el cambio sigue siendo cero: ambas frases son verdaderas y deben publicarse juntas.

</details>

**Ejercicio 4 (intermedio-avanzado).** En una economía ficticia, los egresados universitarios pasan de 2.000 a 6.000 por década y su prima salarial cae de 80 % a 50 %. Un autor concluye que la universidad enseña peor. Formula la predicción de tres explicaciones rivales y propón una observación que ayude a separar al menos dos.

<details>
<summary>Solución</summary>

Explicación de calidad: cayeron las habilidades de los egresados; predice peor desempeño en pruebas comparables a igual origen. Explicación de composición: la expansión incorporó a personas con características previas distintas; predice que la prima se mantiene para subgrupos comparables a quienes habrían ingresado antes. Explicación de oferta relativa o señalización: la credencial se volvió más común frente a una demanda que creció menos; predice caída de la prima incluso con habilidades constantes y aumento de egresados en ocupaciones que antes no exigían título. Comparar pruebas de habilidad de egresados con antecedentes similares en ambas décadas ayuda a separar la primera de las otras dos.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, si la ocupación $E$ y la población en edad de trabajar $P$ se mantienen fijas, la tasa de desocupación es estrictamente creciente en la participación. Después encuentra qué fracción $s$ de desocupados debe dejar de buscar para que, tras perderse $k$ empleos, la tasa de desocupación vuelva exactamente a su valor inicial $u_0=U/(E+U)$.

<details>
<summary>Solución</summary>

Con $E$ y $P$ fijos, $p=(E+U)/P$, de modo que $E+U=pP$ y $u=1-E/(pP)$. La derivada respecto de $p$ es $E/(p^2P)>0$.

Tras perder $k$ empleos hay $E-k$ ocupados y $U+k$ desocupados antes de retiros. Queremos $U'$ tal que $U'/(E-k+U')=U/(E+U)$, lo que equivale a $U'/(E-k)=U/E$, o sea $U'=U(E-k)/E$. La fracción que se retira es

$$
s=1-\frac{U(E-k)}{E(U+k)}.
$$

Con $E=8\,000$, $U=1\,000$ y $k=700$: $s=1-\frac{1\,000\cdot 7\,300}{8\,000\cdot 1\,700}\approx 0{,}463$. Basta que se retire algo menos de la mitad de los desocupados para que la tasa oficial no muestre crisis alguna.

</details>

## ⚠️ Errores frecuentes

**Usar la tasa de desocupación sin mirar la de ocupación.** La primera puede mejorar por desaliento. Las dos deben leerse juntas, con la participación.

**Encadenar censos con manuales distintos.** Un quiebre de definición produce escalones que un modelo interpretará como eventos históricos. Antes de unir puntos hay que leer las instrucciones a los enumeradores.

**Leer inactiva como ociosa.** La categoría reúne cuidado, estudio, enfermedad, desaliento y trabajo no reconocido. En series históricas de mujeres, este error invierte el sentido de procesos enteros.

**Confundir escolaridad con habilidad.** Seis años de escuela rural con un maestro para cuatro cursos y seis años en un liceo urbano suman lo mismo en la tabla.

**Atribuir al presente el promedio educativo.** El nivel medio de los adultos es el residuo de décadas de política escolar. Responde con retardo a cualquier reforma.

**Ignorar el régimen de trabajo.** Ocupación alta bajo coerción y ocupación alta bajo demanda fuerte producen la misma tasa. Sin información sobre la posibilidad de rechazar el empleo, la tasa no dice nada sobre bienestar ni sobre poder.

## ✅ Autoevaluación y rúbrica

Responde por escrito, sin consultar la clase:

1. Escribe la identidad que liga participación, ocupación y desocupación y construye un ejemplo en que la desocupación baje y la ocupación también.
2. ¿Por qué el subregistro del trabajo femenino no puede corregirse con un factor único aplicado a toda la serie?
3. ¿Qué predice la señalización pura sobre el efecto agregado de duplicar el número de titulados?
4. ¿En qué tipo de economía esperarías desocupación abierta baja y gran excedente de trabajo al mismo tiempo?
5. Explica cómo puede subir la escolaridad media adulta en una década en la que se cerraron escuelas.
6. ¿Qué dos series harían falta, como mínimo, para hablar de sobreproducción de personas con credenciales?

El informe del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Correspondencia de categorías | 25 % | Une totales publicados | Tabla de equivalencias | Marca y acota las ambiguas |
| Definición y denominador | 25 % | Implícitos | Declarados y constantes | Resultados bajo dos definiciones |
| Fuentes complementarias | 15 % | Ninguna | Tres fuentes pertinentes | Indica el sesgo de cada una |
| Conclusión robusta | 25 % | Repite el titular | Identifica qué sobrevive | Formula qué dato decidiría el resto |
| Contexto social | 10 % | Ausente | Describe el régimen de trabajo | Lo integra en la interpretación |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - La desocupación puede bajar porque la gente dejó de buscar trabajo.
> - Por eso se lee junto con la ocupación y la participación.
> - Cambiar la definición de trabajo entre censos crea saltos que no ocurrieron.
> - «Inactiva» no quiere decir ociosa: incluye cuidado, estudio y trabajo no reconocido.
> - Los años de escuela promedio no miden lo mismo que la habilidad.
>
> **Si te quedas con una sola idea:** antes de creerle a una tasa, averigua quién quedó contado y quién quedó fuera.
>
> 💡 **Tip:** Para cada indicador, di en voz alta su numerador y su denominador: qué se cuenta y entre cuántos.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Hutchison, E. Q. (2001). *Labors Appropriate to Their Sex: Gender, Labor, and Politics in Urban Chile, 1900–1930*. Duke University Press. — Base del caso de apertura. Leer primero el tratamiento de los censos, preguntando qué trabajos se vuelven invisibles y por qué.
- Humphries, J., Sarasúa, C. (2012). *Off the record: Reconstructing women's labor force participation in the European past*. Feminist Economics. — Panorama del subregistro y de métodos de reconstrucción. Leer con la pregunta de qué fuente serviría en un caso chileno.
- Goldin, C. (1990). *Understanding the Gender Gap: An Economic History of American Women*. Oxford University Press. — Reconstrucción de largo plazo para Estados Unidos. Leer el capítulo sobre la evolución de la fuerza de trabajo femenina.
- Lewis, W. A. (1954). *Economic development with unlimited supplies of labour*. The Manchester School. — Modelo dual con excedente de trabajo. Leer preguntando qué observación indicaría que el excedente se agotó.
- Schultz, T. W. (1961). *Investment in human capital*. The American Economic Review. — Formulación programática de la educación y la salud como inversión. Lectura breve de entrada.
- Becker, G. S. (1964). *Human Capital: A Theoretical and Empirical Analysis, with Special Reference to Education*. National Bureau of Economic Research. — Tratamiento de referencia. Leer la distinción entre formación general y específica.
- Spence, M. (1973). *Job market signaling*. The Quarterly Journal of Economics. — El modelo rival. Leer el ejemplo numérico y contrastarlo con Becker.
- Pritchett, L. (2001). *Where has all the education gone?* The World Bank Economic Review. — El problema agregado. Leer las tres familias de explicación y preguntar cuál es pertinente para América Latina.
- DeShazo, P. (1983). *Urban Workers and Labor Unions in Chile, 1902–1927*. University of Wisconsin Press. — Historia laboral urbana con cruce de fuentes. Leer los capítulos sobre condiciones de vida antes que los de movilización.
- Salazar, G. (1985). *Labradores, peones y proletarios: formación y crisis de la sociedad popular chilena del siglo XIX*. Ediciones Sur. — Coerción y formación de la fuerza de trabajo. Leer preguntando qué significa «oferta de trabajo» en ese régimen.
- Monteón, M. (1982). *Chile in the Nitrate Era: The Evolution of Economic Dependence, 1880–1930*. University of Wisconsin Press. — Contexto del ciclo exportador. Leer con atención a las paralizaciones y sus efectos sobre el empleo.
- Díaz, J., Lüders, R., Wagner, G. (2016). *Chile 1810-2010: la República en cifras. Historical statistics*. Ediciones Universidad Católica de Chile. — Series históricas chilenas. Revisar las notas de construcción de las series laborales y educativas.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C028 · Salud, epidemias y shocks](../B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md) | [Bloque B05](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C030 · Migración, recursos y adaptación →](../B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md) |

🧪 **Práctica del bloque B05:** [Laboratorio](../../labs/B05.md) · [Notebook](../../notebooks/B05.md) · [Evaluación](../../evaluacion/B05.md)
