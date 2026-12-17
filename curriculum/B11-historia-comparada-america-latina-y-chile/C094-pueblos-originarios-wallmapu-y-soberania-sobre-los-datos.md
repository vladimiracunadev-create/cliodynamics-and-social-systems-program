<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C093 · Mesoamérica y los Andes antes de la conquista](../B11-historia-comparada-america-latina-y-chile/C093-mesoamerica-y-los-andes-antes-de-la-conquista.md) | [Bloque B11](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C067 · Pregunta, revisión sistemática y protocolo →](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md) |

🧪 **Práctica del bloque B11:** [Laboratorio](../../labs/B11.md) · [Notebook](../../notebooks/B11.md) · [Evaluación](../../evaluacion/B11.md)
<!-- /nav -->

# C094 · Pueblos originarios, Wallmapu y soberanía sobre los datos

> **Bloque:** [B11 · Historia comparada, América Latina y Chile](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la historia del despojo territorial mapuche por los Estados chileno y argentino está ampliamente documentada y los principios de gobernanza indígena de datos están formulados; su traducción a protocolos de investigación cuantitativa está en desarrollo y es discutida.

![Los datos de una investigación sobre la Araucanía repartidos en tres destinos: publicar abierto, guardar con acceso acordado o no guardar, con la pregunta de quién decide](../../assets/diagramas/clases/C094.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** Del pueblo mapuche, de cómo sostuvo orden, justicia y defensa sin un Estado centralizado y de lo que le ocurrió cuando dos Estados tomaron su territorio. Y de una pregunta dirigida a quien investiga: quién tiene derecho a decidir qué se cuenta sobre un pueblo, dónde se guarda y para qué se usa.
>
> **Piénsalo así.** Piensa en la ficha médica de tu familia. Que exista en algún archivo no autoriza a cualquiera a cruzarla con tu dirección y publicarla en un mapa. Y esperarías que te preguntaran antes de hacer el estudio, no que te avisen cuando ya salió.
>
> **Al terminar vas a poder** diseñar un proyecto con datos que involucren a pueblos indígenas, con reglas explícitas sobre quién aprueba su uso, qué se publica y qué riesgos hay.
<!-- /intro -->

## 🏛️ Caso de apertura

Una estudiante de magíster ha hecho un trabajo excelente. Digitalizó mapas de radicación, títulos de merced, remates de tierras y prensa regional de la Araucanía entre 1880 y 1930; los cruzó con coordenadas actuales, con un registro de conflictos territoriales contemporáneos construido a partir de noticias y con información de sitios ceremoniales tomada de tesis antropológicas y de entrevistas propias. Obtiene un resultado interesante: la intensidad del despojo temprano predice la frecuencia de conflictos un siglo después. Quiere publicar el artículo con los datos y el código en un repositorio abierto, como exigen la revista y, con buenas razones, este mismo programa en [C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md).

Recorre el paquete de replicación con otros ojos. Contiene la ubicación precisa de lugares que algunas comunidades no desean hacer públicos. Contiene una capa que permite identificar qué comunidades aparecen asociadas a conflictos recientes, en un contexto de militarización, estados de excepción, causas penales y violencia que ha dejado víctimas mapuches y no mapuches. Contiene fragmentos de entrevistas cuyos participantes consintieron en hablar con ella, sin haber consentido en la reutilización indefinida por terceros. Y contiene un modelo que, con un cambio trivial, se convierte en un mapa predictivo de «dónde habrá conflicto».

Ninguna de esas piezas fue obtenida de mala fe. Cada principio invocado —apertura, reproducibilidad, rigor— es legítimo. Y el resultado conjunto podría servir para vigilar comunidades, profanar lugares o fijar en la literatura una ecuación entre ser mapuche y ser un riesgo.

El caso conductor del bloque pregunta por capacidad fiscal y orden. Aquí el producto de la investigación puede volverse él mismo un instrumento de orden. Antes de seguir leyendo, haz tres listas con el contenido del paquete: qué publicarías en abierto, qué depositarías con acceso controlado y qué no guardarías en absoluto. Después escribe a quién le preguntarías antes de dar por buena tu clasificación. Si en la segunda respuesta solo figuran un comité universitario y la revista, anota eso también.

## 🎯 Propósito

La estudiante del caso no hizo nada de mala fe, y eso es lo que vuelve difícil esta clase. Durante todo el bloque preguntaste cómo obtiene recursos quien gobierna y cómo sostiene el orden. Ahora esa pregunta se da vuelta dos veces. Primero la harás desde el otro lado: cómo sostuvo orden, justicia y defensa el pueblo mapuche durante siglos sin un Estado centralizado, y qué le ocurrió cuando dos Estados consiguieron recursos tomando su territorio (Bengoa, 1985).

Después te la harás a ti, que investigas: **quién tiene derecho a decidir qué se cuenta, cómo se codifica, dónde se guarda y para qué se usa la información sobre ese pueblo**. Sería cómodo tratarla como un párrafo de ética que se agrega al final, pero cambia decisiones técnicas desde el primer día: qué variables construyes, con qué categorías, con cuánto detalle publicas y qué va a un repositorio abierto. Un mapa con sitios sagrados o un índice de «riesgo» por comuna puede dañar a personas vivas, sea cual sea la intención de su autora.

Vas a aprender a escribir un protocolo de gobernanza de datos que ponga a trabajar juntos los principios FAIR y CARE (Carroll et al., 2020), a detectar cuándo una tabla permite reidentificar a alguien y a dejar por escrito quién puede detener el proyecto. Y también a reconocer los proyectos que es mejor no hacer.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Describir** formas de organización política mapuche anteriores a la ocupación estatal y sus respuestas a la pregunta por orden y recursos.
2. **Reconstruir** a grandes rasgos la incorporación forzada de Wallmapu a Chile y Argentina y sus instrumentos fiscales, militares y jurídicos.
3. **Explicar** la soberanía de datos indígenas y distinguir los principios FAIR de los principios CARE.
4. **Detectar** riesgos de reidentificación por celdas pequeñas y por diferencias entre tablas.
5. **Implementar** una regla de supresión y demostrar sus límites.
6. **Evaluar** categorías censales y archivísticas según quién las produjo y con qué efectos.
7. **Redactar** un protocolo de gobernanza de datos con consentimiento colectivo, control de acceso y condiciones de detención.

**Prerrequisitos:** ética, enfoque humanista y pluralismo ([C006](../B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md)), ETL, calidad y licencias ([C012](../B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md)), reproducibilidad, software y auditoría ([C060](../B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md)) y el resto del bloque B11, en particular [C066](../B11-historia-comparada-america-latina-y-chile/C066-chile-caso-longitudinal.md) y [C093](../B11-historia-comparada-america-latina-y-chile/C093-mesoamerica-y-los-andes-antes-de-la-conquista.md).

## 🧩 Conceptos clave

**Wallmapu.** Es el nombre mapuche del territorio histórico del pueblo mapuche, a ambos lados de la cordillera: Ngulumapu al oeste y Puelmapu al este. Hoy se usa a la vez como término geográfico, histórico y político. En un proyecto de datos hay que declarar qué delimitación espacial se usa, para qué fecha y según qué fuente. No equivale a la región administrativa de La Araucanía: tratarlas como sinónimos deja fuera Puelmapu, otros territorios y la diáspora urbana, incluida la gran población mapuche de Santiago.

**Soberanía de datos indígenas.** Es el derecho de los pueblos indígenas a gobernar cómo se recogen los datos sobre sus comunidades, territorios y conocimientos, de quién son y para qué se usan. La señal de que existe en la práctica es que hay mecanismos reconocidos por la propia comunidad o pueblo para aprobar, condicionar y revocar usos, y que el proyecto los incorpora antes de recolectar o combinar datos; el volumen editado por Tahu Kukutai y John Taylor es la referencia central (Kukutai y Taylor, 2016). Informar a una comunidad de los resultados de un estudio ya cerrado es devolución, y no constituye gobernanza.

**Principios FAIR.** Son orientaciones para que los datos científicos se puedan encontrar, acceder, combinar con otros y reutilizar (en inglés, *findable, accessible, interoperable, reusable*; Wilkinson et al., 2016). En la práctica significan identificadores persistentes, metadatos ricos, protocolos de acceso definidos, formatos estándar y licencia explícita. Un malentendido común es creer que exigen abrirlo todo: un conjunto con metadatos públicos y acceso sujeto a autorización puede ser plenamente FAIR.

**Principios CARE.** Son orientaciones complementarias que ponen el foco en la gobernanza: beneficio colectivo, autoridad para controlar, responsabilidad y ética (Carroll et al., 2020). FAIR mira los datos; CARE mira a las personas a quienes pertenecen. Un protocolo que los aplica nombra qué beneficio recibe la comunidad, quién ejerce el control, ante quién responde el equipo y cómo se evalúan los daños durante toda la vida de los datos. Agregar un párrafo de agradecimiento a las comunidades no satisface ninguno de los cuatro.

**Reidentificación.** Es recuperar la identidad de personas o grupos a partir de datos publicados sin nombres. Ocurre cuando una combinación de atributos, sola o cruzada con información externa, singulariza a un individuo o a un grupo pequeño: no hace falta el nombre si solo hay una persona de cierta edad, comuna y oficio. El criterio de k-anonimato exige que cada combinación la compartan al menos $k$ personas (Sweeney, 2002). Borrar nombres y RUT de una tabla que conserva comuna, edad exacta y oficio no la vuelve anónima.

## 📖 Desarrollo

### Orden sin Estado centralizado

La sociedad mapuche organizó su vida política alrededor de unidades de parentesco y residencia, con autoridades —*lonkos* y otras— cuyo poder dependía de prestigio, redistribución, capacidad oratoria y alianzas, y con niveles de agregación mayores que se activaban para la guerra, la diplomacia o la ceremonia. La pregunta por cómo obtenía recursos quien gobernaba tiene aquí una respuesta reveladora: en gran medida no los obtenía mediante tributo regular. La riqueza se construía con ganado, comercio, trabajo familiar y redes, y debía circular para convertirse en autoridad.

Esa forma política no fue estática. Guillaume Boccara ha estudiado cómo, durante el periodo colonial, la guerra, el comercio y la diplomacia con la monarquía hispánica transformaron identidades y estructuras, en un proceso de etnogénesis (la formación de una identidad colectiva nueva) en que se consolidó una identidad mapuche amplia (Boccara, 2007). Los parlamentos con autoridades hispanas, el comercio de ganado, sal, textiles y plata y la expansión hacia Puelmapu formaron parte de un orden interétnico que duró generaciones.

Historiadores mapuches han insistido en leer ese periodo como historia de un pueblo con soberanía propia y categorías propias. El volumen colectivo de Pablo Marimán, Sergio Caniuqueo, José Millalén y Rodrigo Levil es un hito de esa historiografía (Marimán et al., 2006), y la Comunidad de Historia Mapuche ha desarrollado una crítica sostenida al modo en que la academia chilena ha conceptualizado colonialismo, resistencia y agencia (Nahuelpan et al., 2012). Citar estas obras como fuentes de análisis, y no solo como «voces», es parte del método.

### La ocupación: fisco, ejército y catastro

En la segunda mitad del siglo XIX, el Estado chileno incorporó por la fuerza el territorio mapuche al sur del Biobío en un proceso que culminó a comienzos de la década de 1880 y que la historiografía oficial llamó durante mucho tiempo «Pacificación de la Araucanía». En paralelo, el Estado argentino condujo las campañas conocidas como «Conquista del Desierto». José Bengoa reconstruyó la historia chilena del proceso combinando archivos y memoria mapuche (Bengoa, 1985), y Jorge Pinto Rodríguez ha estudiado su relación con la construcción del Estado, la nación y las ideas sobre progreso e inmigración (Pinto Rodríguez, 2003).

Vista con las herramientas del bloque, la ocupación fue una operación fiscal además de militar. Convirtió tierra mapuche en tierra fiscal; la remató, la concedió a empresas colonizadoras y a colonos; radicó a familias mapuches en reducciones mediante títulos de merced que cubrieron del orden de medio millón de hectáreas, una fracción pequeña del territorio que habían controlado; y construyó ferrocarriles, ciudades y registros sobre ese nuevo orden. Más tarde, la división de comunidades, incluida la impulsada por decretos leyes durante la dictadura, continuó el proceso.

Esto tiene una consecuencia directa para quien trabaja con datos. **El catastro, el plano de radicación, el censo y el registro de propiedad, que son las fuentes más tabulables, fueron instrumentos del propio despojo.** Sus categorías —tierra baldía, ocupante, indígena radicado, comunidad de tal nombre— hicieron cosas. Tomarlas como variables neutrales incorpora al modelo el punto de vista del aparato que las creó.

### Categorías que cuentan y categorías que borran

El número de personas indígenas en Chile ha variado entre censos en magnitudes que ninguna demografía podría producir. La pregunta por pertenencia en 1992 y la de 2002, con universos y categorías distintos, arrojaron cifras muy diferentes ([cerca de un millón de personas entre los mayores de 14 años en 1992 y unas 692.000 en toda la población en 2002](https://es.wikipedia.org/wiki/Pueblos_indígenas_en_Chile)), y el Censo de 2017 registró alrededor de 2,2 millones de personas que se consideraban pertenecientes a un pueblo indígena u originario, [alrededor de 1,75 millones de ellas mapuches](https://www.ine.gob.cl/sala-de-prensa/prensa/general/noticia/2020/10/12/d%C3%ADa-del-encuentro-entre-dos-mundos-los-pueblos-originarios-en-chile-seg%C3%BAn-el-censo-2017). Parte de la variación responde a la redacción, parte a cambios en la disposición a identificarse en contextos de mayor o menor discriminación y reconocimiento.

Maggie Walter y Chris Andersen han mostrado que este no es solo un problema de error de medición. Las estadísticas sobre pueblos indígenas suelen organizarse alrededor de disparidad, privación, disfunción y diferencia respecto de la población no indígena, y esa selección de variables produce un retrato de déficit incluso cuando cada cifra es correcta (Walter y Andersen, 2013). Un panel que mide pobreza, delito y conflicto, y no mide lengua, organización propia, tierra recuperada o instituciones de cuidado, ha tomado una decisión teórica antes de estimar nada.

Linda Tuhiwai Smith formuló la crítica general a la investigación como práctica históricamente entrelazada con el imperio y propuso preguntas que funcionan bien como lista de control: de quién es la investigación, a quién sirve, quién la diseñó, quién la escribirá y cómo se difundirán sus resultados (Smith, 1999).

### Gobernanza: del principio al protocolo

Los principios se vuelven prácticos cuando cada fase del proyecto tiene un punto de decisión con un responsable.

```mermaid
flowchart TD
    A["Idea de investigación"] --> B{"¿Involucra pueblos, territorios o saberes indígenas?"}
    B -->|"No"| C["Protocolo general de datos"]
    B -->|"Sí"| D["Identificar autoridades y organizaciones pertinentes"]
    D --> E{"¿Hay consentimiento para formular el proyecto?"}
    E -->|"No"| F["No se realiza o se rediseña"]
    E -->|"Sí"| G["Acordar preguntas, categorías y beneficios"]
    G --> H["Clasificar datos: abierto, controlado, no recolectar"]
    H --> I["Evaluar reidentificación y usos duales"]
    I --> J["Revisión de resultados antes de publicar"]
    J --> K["Depósito con metadatos públicos y acceso acordado"]
    K --> L{"¿Aparece un daño o se retira el consentimiento?"}
    L -->|"Sí"| M["Suspender acceso y revisar"]
    L -->|"No"| N["Rendición periódica de cuentas"]
```

El marco jurídico acompaña y no sustituye. El Convenio 169 de la Organización Internacional del Trabajo, vigente en Chile desde 2009, establece deberes de consulta respecto de medidas susceptibles de afectar directamente a pueblos indígenas, y la Declaración de las Naciones Unidas sobre los derechos de los pueblos indígenas reconoce derechos sobre su patrimonio y sus conocimientos. Cumplir un formulario de consentimiento individual aprobado por un comité universitario no agota esas obligaciones ni equivale a la autoridad colectiva que plantea CARE.

### Medición del riesgo

El riesgo de un conjunto de datos tiene al menos cuatro componentes. **Reidentificación individual**: celdas pequeñas, combinaciones raras. **Daño grupal**: una estadística perfectamente anónima puede estigmatizar a todos los miembros de una comunidad nombrada. **Exposición territorial**: ubicaciones de sitios, recursos o reivindicaciones. Y **uso dual**: la posibilidad de que el producto sirva para vigilancia, represión o especulación. El k-anonimato atiende parcialmente al primero y no dice nada de los otros tres.

Conviene evaluar cada componente con una pregunta incómoda: suponiendo que el archivo llega mañana a manos del actor que más podría dañar a estas personas, ¿qué puede hacer con él que no podía hacer ayer? Si la respuesta es «ubicar», «singularizar» o «priorizar para intervención policial», el diseño debe cambiar.

### Frontera: tensiones que no se disuelven

Sería cómodo terminar con un protocolo que resuelva todo. Hay tensiones reales. La primera es entre **control comunitario y crítica independiente**: si toda publicación requiere aprobación, ¿puede publicarse un hallazgo que incomode a una autoridad indígena? Las respuestas serias distinguen entre controlar datos sensibles y vetar conclusiones, y acuerdan de antemano espacios de disenso escrito.

La segunda es **quién representa**. Ninguna organización habla por todo el pueblo mapuche, que incluye comunidades rurales, organizaciones urbanas, posiciones políticas opuestas y personas que no desean ser interpeladas como colectivo. Identificar interlocutores es parte del diseño y puede hacerse mal de modo interesado, eligiendo al que dice que sí.

La tercera es **reproducibilidad**. Si los datos no pueden ser abiertos, la verificación debe organizarse de otro modo: código abierto con datos sintéticos, auditoría por un tercero con acceso acordado, resultados agregados reproducibles. Es más caro. Es también lo que ya se hace con registros sanitarios o tributarios, sin que se concluya que esa investigación es imposible.

### Cierre del bloque: la comparación de tres casos

El bloque B11 termina con un producto: una comparación de tres casos de regiones distintas sobre capacidad fiscal, con tabla de equivalencias y de diferencias irreductibles. Esta clase agrega a ese producto una fila y una columna.

La fila es la de un caso que no es un Estado centralizado. Incluir a la sociedad mapuche anterior a la ocupación, a una confederación africana sin centro tributario o a otra configuración semejante obliga a que las variables admitan la respuesta «el orden se sostenía sin extracción regular». Si la tabla solo puede representar esa situación como un cero en capacidad fiscal, la tabla ha decidido de antemano que hay una sola manera de resolver el problema. Conviene que tenga, al menos, campos separados para recursos movilizados por obligación, recursos movilizados por redistribución o alianza y mecanismos de resolución de conflictos.

La columna es la de procedencia política del dato: quién produjo la categoría, con qué finalidad de gobierno y quién puede hoy objetar su uso. Se aplica a todos los casos y no solo a los indígenas. El registro de hogares Qing, la caja real hispanoamericana, el manifiesto de un barco negrero y el catastro otomano también fueron producidos para gobernar, cobrar o vender. Ver esa columna completa de arriba abajo es, probablemente, el mejor resumen del bloque: la evidencia con la que estudiamos cómo se obtienen recursos y se sostiene el orden es, en una proporción muy alta, un subproducto de obtener recursos y sostener el orden.

## 🧮 Ejemplo trabajado

![Tres pasos de un ataque por diferencia en una comuna ficticia: se tapa la celda con tres estudiantes y un vecino la recupera restando del total](../../assets/diagramas/clases/C094-ejemplo.svg)

Un equipo quiere publicar, con fines legítimos, la matrícula en programas de educación intercultural en una comuna **ficticia**, Puerto Ejemplo Sur, desagregada por localidad. Todas las cifras son inventadas.

**Paso 1. La tabla original.**

| Localidad (ficticia) | Estudiantes en el programa |
|---|---|
| Los Boldos | 48 |
| El Maqui | 37 |
| Alto Coigüe | 3 |
| La Vega | 62 |
| Total comunal | 150 |

**Paso 2. Aplicar una regla de supresión.** La regla del equipo es no publicar celdas con menos de 5 personas. Alto Coigüe se reemplaza por «s». La tabla parece segura.

**Paso 3. Atacar por diferencia.** Cualquiera puede calcular

$$
150-(48+37+62)=3.
$$

La supresión no ocultó nada. Con tres estudiantes en una localidad pequeña, un vecino sabe quiénes son sus familias.

**Paso 4. Supresión complementaria.** Para que la resta no funcione, hay que suprimir al menos otra celda de la misma suma. Si ocultamos El Maqui (37), el lector solo conoce $150-110=40$ para ambas localidades juntas. Puede inferir que Alto Coigüe está entre 0 y 40, pero si además sabe que las celdas suprimidas por regla primaria tienen menos de 5, deduce que Alto Coigüe tiene de 0 a 4 y El Maqui, de 36 a 40. El intervalo para la celda sensible sigue siendo estrecho.

**Paso 5. Atacar con una segunda publicación.** Un año después, otro departamento publica: «el programa atiende a 147 estudiantes en las localidades de Los Boldos, El Maqui y La Vega». La resta contra el total comunal vuelve a dar 3. **Dos tablas seguras por separado son inseguras juntas.** La gobernanza debe cubrir el conjunto de salidas en el tiempo.

**Paso 6. Decidir con la pregunta delante.** ¿Para qué se necesitaba la desagregación? Si la finalidad es evaluar el financiamiento comunal, basta publicar el total. Si es que las propias comunidades planifiquen, la tabla completa puede entregarse a ellas con acceso controlado. Si es un análisis académico de cobertura, pueden publicarse dos grupos amplios, por ejemplo «sector norte: 85» y «sector sur: 65», definidos de manera que ninguna combinación con fuentes previsibles aísle menos de un umbral acordado. Y hay una pregunta previa a todas: si la comunidad de Alto Coigüe quiere figurar. Puede querer precisamente ser visible para exigir recursos. **La regla estadística protege contra un riesgo; la decisión sobre visibilidad pertenece a la gobernanza.**

## 💻 Práctica en código

El programa automatiza el ataque del ejemplo sobre una comuna **ficticia**. Recibe una serie de publicaciones, cada una de las cuales informa la suma de estudiantes de un subconjunto de localidades, y busca qué valores individuales pueden deducirse combinándolas por sumas y restas. Usa eliminación gaussiana con fracciones exactas, de la biblioteca estándar.

```python
from fractions import Fraction

loc = ["Los Boldos", "El Maqui", "Alto Coigue", "La Vega"]
real = [48, 37, 3, 62]

def publicar(subconjunto):
    fila = [Fraction(int(l in subconjunto)) for l in loc]
    return fila + [Fraction(sum(v for l, v in zip(loc, real) if l in subconjunto))]

def deducibles(publicaciones):
    m = [publicar(s) for s in publicaciones]
    r = 0
    for c in range(len(loc)):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    hallados = {}
    for fila in m:
        coef = fila[:-1]
        if coef.count(0) == len(loc) - 1 and 1 in coef:
            hallados[loc[coef.index(1)]] = int(fila[-1])
    return hallados

escenarios = {
    "solo el total": [set(loc)],
    "total + tres celdas": [set(loc), {"Los Boldos"}, {"El Maqui"}, {"La Vega"}],
    "total + dos celdas": [set(loc), {"Los Boldos"}, {"La Vega"}],
    "total + informe posterior": [set(loc), {"Los Boldos", "El Maqui", "La Vega"}],
    "dos sectores": [{"Los Boldos", "El Maqui"}, {"Alto Coigue", "La Vega"}],
}
for nombre, pubs in escenarios.items():
    print(f"{nombre:26s} -> {deducibles(pubs) or 'ninguna localidad queda expuesta'}")
```

La primera línea de la salida no expone nada. La segunda revela las cuatro localidades, incluida la que se había «suprimido». La tercera, con supresión complementaria, solo devuelve los dos valores que ya se habían publicado: Alto Coigüe y El Maqui quedan a salvo de una deducción exacta. La cuarta expone Alto Coigüe aunque ninguna publicación la mencione por separado. Y la quinta, la agregación en sectores, resiste.

Ahora rompe la quinta: añade a ese escenario la publicación de `{"La Vega"}` y vuelve a correrlo. Basta una tabla adicional, perfectamente inocente, para exponer a la localidad pequeña. Ten presente además lo que este programa no detecta: intervalos estrechos como el del paso 4, deducciones con información externa no tabular y daños grupales que no requieren identificar a nadie. Una salida que diga «ninguna localidad queda expuesta» certifica solo que no hay deducción lineal exacta a partir de esas publicaciones.

## ⚖️ Qué sostiene la evidencia y qué no

Hay dos bases firmes. La primera es histórica: los Estados chileno y argentino incorporaron el territorio mapuche mediante guerra, ocupación y despojo en la segunda mitad del siglo XIX, con pérdida de la mayor parte de la tierra, muertes, desplazamiento y empobrecimiento, y los instrumentos fiscales, catastrales y jurídicos fueron parte central del proceso. La segunda es técnica: las cifras de población indígena son muy sensibles a cómo se pregunta y al contexto de autoidentificación, y combinar tablas agregadas puede revelar valores que se habían suprimido, un resultado bien establecido en el control de divulgación estadística.

Con menos seguridad se puede decir que los procesos de gobernanza indígena de datos mejoran la pertinencia de las preguntas y reducen ciertos daños. Hay experiencias documentadas en Aotearoa Nueva Zelanda, Canadá, Australia y otros lugares, pero la evaluación sistemática de sus resultados es todavía limitada y los contextos latinoamericanos son distintos.

Se discute la relación causal entre patrones específicos de despojo histórico y conflictos actuales, hasta dónde llega el control comunitario sobre las conclusiones de una investigación, cómo determinar una representación legítima y cómo aplicar los principios a archivos históricos públicos producidos por el Estado.

Y hay cosas que la evidencia no permite decir. Que la investigación cuantitativa sobre pueblos indígenas sea ilegítima en sí misma: organizaciones indígenas la producen y la exigen. Que el anonimato estadístico equivalga a ausencia de daño. Que un modelo cliodinámico pueda o deba pronosticar movilización o violencia de comunidades concretas. Y que la violencia actual en el territorio se explique por una disposición del pueblo mapuche: esa frase convierte el resultado de una historia política en un atributo de las personas.

## 🌎 Desde Chile y América Latina

Toda la clase está situada en Chile, pero el problema es continental. En México, Guatemala, Perú, Bolivia, Ecuador y Colombia, las estadísticas sobre población indígena han oscilado entre el borramiento en categorías mestizas o campesinas y la clasificación por lengua, traje o residencia, con efectos sobre presupuesto, representación y derechos territoriales. En Bolivia, la proporción de población que se identificó con un pueblo indígena cayó de manera muy pronunciada entre los censos de 2001 y 2012, en medio de una discusión sobre la pregunta, sus categorías y el contexto político. Comparar esas series entre censos sin leer los cuestionarios repite, con costos mayores, el error de empalme de [C066](../B11-historia-comparada-america-latina-y-chile/C066-chile-caso-longitudinal.md).

Los archivos plantean otra dimensión. Las comisiones de verdad de Guatemala y del Perú documentaron que la violencia estatal e insurgente recayó de forma desproporcionada sobre población maya en el primer caso ([83 % de las víctimas](https://es.wikipedia.org/wiki/Comisión_para_el_Esclarecimiento_Histórico)) y sobre población quechuahablante y rural en el segundo ([75 % tenía el quechua u otra lengua nativa como idioma materno y 79 % vivía en zonas rurales](https://www.cverdad.org.pe/ifinal/conclusiones.php)). Esos datos han sido fundamentales para reconocimiento y justicia, y contienen testimonios cuya reutilización exige cuidados que un repositorio genérico no provee. El vínculo con la medición de muertes en conflicto se retoma en [C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md).

Para quien estudia en una universidad chilena, la recomendación práctica es modesta y exigente: antes de diseñar, leer historiografía producida por autores del pueblo sobre el que se quiere trabajar; averiguar qué organizaciones, comunidades o centros propios tienen protocolos; presupuestar tiempo y dinero para que la coautoría, la traducción y la devolución sean reales; y considerar la posibilidad de que la contribución más útil sea poner habilidades técnicas al servicio de una pregunta formulada por otros.

## 🛠️ Taller y ejercicios

**Taller: el protocolo.** Toma el paquete del caso de apertura y redacta su protocolo de gobernanza en unas cuatro páginas: inventario de datos, con fuente y productor de cada uno; clasificación en abierto, controlado o no recolectar, con razones; a quién habría que acudir y qué riesgos tiene elegir mal a ese interlocutor; evaluación de los cuatro componentes de riesgo; régimen de acceso y de verificación científica; espacio para el disenso sobre las conclusiones, y condiciones de detención, incluido quién puede invocarlas y qué pasa con los datos. Cuando lo tengas, cámbiate de silla: intenta dañar a una comunidad usando únicamente lo que clasificaste como abierto, y corrige el protocolo con lo que encuentres. Si lo haces con otras personas, que ese ataque lo haga otra.

**Ejercicio 1 (básico).** Clasifica como FAIR, CARE, ambos o ninguno: (a) asignar un identificador persistente a un conjunto de datos; (b) acordar con una organización mapuche quién autoriza el acceso a entrevistas; (c) publicar metadatos completos y licencia de un archivo de acceso controlado por decisión comunitaria; (d) agradecer a las comunidades en una nota al pie.

<details>
<summary>Solución</summary>

(a) FAIR, localizabilidad. (b) CARE, autoridad para controlar. (c) Ambos: los metadatos y la licencia responden a FAIR y el régimen de acceso decidido por la comunidad, a CARE. (d) Ninguno.

</details>

**Ejercicio 2 (básico-intermedio).** Una tabla ficticia informa un total de 90 personas en tres localidades: 41, 2 y 47. Se suprime la celda de 2. Muestra el ataque y propone una publicación alternativa.

<details>
<summary>Solución</summary>

El ataque es $90-41-47=2$. Alternativas: publicar solo el total; fusionar la localidad pequeña con otra y publicar 43 y 47; o entregar la desagregación bajo acceso acordado. La fusión sigue siendo vulnerable si alguna fuente publica 41 por separado, de modo que debe revisarse qué más existe o se publicará.

</details>

**Ejercicio 3 (intermedio).** La población que se identifica como indígena en una región ficticia pasa de 120.000 a 210.000 en diez años, con un crecimiento vegetativo estimado de 15 %. Descompón el cambio y enumera dos hipótesis para el resto.

<details>
<summary>Solución</summary>

El crecimiento vegetativo llevaría la cifra a $120\,000\times1{,}15=138\,000$. Quedan 72.000 personas, el 80 % del aumento total de 90.000, sin explicar por nacimientos y muertes. Hipótesis: cambio en la redacción o en el orden de la pregunta censal, y cambio en la disposición a identificarse por reconocimiento público o por acceso a derechos. La migración es una tercera posibilidad que se contrasta con matrices de origen y destino. Ninguna autoriza a calificar de falsas las nuevas identificaciones.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un investigador propone entrenar un clasificador que prediga, por comuna y trimestre, la probabilidad de ataques incendiarios en la macrozona sur con datos públicos, «para mejorar la prevención». Escribe tu dictamen.

<details>
<summary>Solución</summary>

El dictamen debería recomendar no realizarlo en esa forma. El uso previsible es priorizar despliegue coercitivo sobre territorios definidos en buena medida por su población indígena; la variable de resultado depende de quién denuncia y de cómo se atribuyen los hechos; los errores falsos positivos recaen sobre comunidades concretas; y el sistema puede retroalimentarse, porque más vigilancia produce más eventos registrados. Que los datos sean públicos no elimina el uso dual. Preguntas alternativas y legítimas, formulables con actores locales, incluyen evaluar tiempos de respuesta de servicios de emergencia o la implementación de compromisos de restitución de tierras.

</details>

**Ejercicio 5 (avanzado).** Sean cuatro localidades con valores desconocidos $x_1,\dots,x_4$. Se publican $x_1+x_2$, $x_2+x_3$, $x_3+x_4$ y $x_1+x_4$. ¿Puede deducirse algún valor individual? ¿Y si se añade el valor de $x_1+x_2+x_3$?

<details>
<summary>Solución</summary>

Con las cuatro primeras, no: la suma de la primera y la tercera es igual a la suma de la segunda y la cuarta, de modo que solo hay tres ecuaciones independientes para cuatro incógnitas, y puede sumarse $t,-t,t,-t$ al vector sin alterar ninguna publicación. Al añadir $x_1+x_2+x_3$ se obtiene $x_3=(x_1+x_2+x_3)-(x_1+x_2)$, y desde ahí $x_2$, $x_4$ y $x_1$. Una sola publicación adicional expone las cuatro localidades.

</details>

## ⚠️ Errores frecuentes

**Hablar de un pueblo vivo en pasado.** Decir «los mapuches eran» sobre instituciones, lengua o espiritualidad vigentes reproduce la narrativa de la desaparición.

**Tomar la categoría estatal por la realidad.** Reducción, comunidad registrada o indígena censado son productos administrativos y deben codificarse como tales.

**Confundir público con utilizable.** Que un dato esté en internet o en un archivo estatal no responde qué pasa cuando se lo recombina y se lo ubica en un mapa.

**Confundir anónimo con inocuo.** Una estadística sin individuos identificables puede estigmatizar a una comunidad entera o servir para dirigir la coerción.

**Consultar al final.** Si la pregunta, las variables y el financiamiento ya están cerrados, lo que se le ofrece a la comunidad es elegir el color del informe.

**Elegir al interlocutor conveniente.** Obtener la firma de quien estaba dispuesto a darla no establece una autoridad colectiva.

## ✅ Autoevaluación y rúbrica

Imagina que la estudiante del caso de apertura te escribe la noche antes de subir su repositorio y te pregunta qué hace. Antes de contestarle, piensa:

1. ¿Cómo responde la organización política mapuche precedente a la ocupación a la pregunta por los recursos de quien gobierna?
2. ¿En qué sentido la ocupación de la Araucanía fue una operación fiscal?
3. ¿Qué añade CARE que FAIR no contiene?
4. ¿Por qué suprimir celdas pequeñas puede no proteger nada?
5. ¿Qué crítica hacen Walter y Andersen a paneles compuestos solo por indicadores de privación?
6. Nombra un proyecto técnicamente factible que no debería realizarse y explica por qué.

El protocolo del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Inventario y procedencia | 20 % | Incompleto | Cada dato con productor | Señala categorías producidas por el despojo |
| Autoridad y consentimiento | 25 % | Solo comité universitario | Consentimiento colectivo previsto | Trata disputas de representación |
| Evaluación de riesgos | 25 % | Solo anonimización | Cuatro componentes | Resiste el ataque del grupo adversario |
| Verificación científica | 15 % | Ignorada o todo abierto | Régimen alternativo | Ejecutable por un tercero |
| Condiciones de detención | 15 % | Ausentes | Definidas | Con responsables, plazos y destino de los datos |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Wallmapu es el territorio histórico mapuche a ambos lados de la cordillera y no equivale a La Araucanía.
> - Soberanía de datos es el derecho de un pueblo a decidir sobre la información que se produce sobre él.
> - FAIR pide que los datos se puedan encontrar y reutilizar; CARE agrega para quién y bajo la autoridad de quién.
> - Que un dato sea público o anónimo no lo hace inofensivo.
> - Consultar cuando el proyecto ya está cerrado no es consultar.
>
> **Si te quedas con una sola idea:** que puedas acceder a un dato no significa que te corresponda decidir qué se hace con él.
>
> 💡 **Tip:** Fíjate en los tiempos verbales: se trata de un pueblo vivo.
>
> 💡 **Tip:** Lee pensando en una decisión concreta: si tuvieras un mapa con estos datos, ¿qué capa no publicarías?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Bengoa, J. (1985). *Historia del pueblo mapuche: siglo XIX y XX*. Ediciones Sur. — Reconstrucción de la ocupación y sus consecuencias. Leer los capítulos sobre guerra y radicación.
- Boccara, G. (2007). *Los vencedores: historia del pueblo mapuche en la época colonial*. Línea Editorial IIAM, Universidad Católica del Norte. — Transformaciones políticas e identitarias coloniales. Leer preguntando qué cambia en la unidad de análisis.
- Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). *The CARE Principles for Indigenous Data Governance*. Data Science Journal. — Formulación de los principios CARE. Texto breve que conviene leer completo antes del taller.
- Kukutai, T., Taylor, J. (2016). *Indigenous Data Sovereignty: Toward an Agenda*. ANU Press. — Volumen de referencia, de acceso abierto. Leer la introducción y un capítulo sobre censos.
- Marimán, P., Caniuqueo, S., Millalén, J., et al. (2006). *¡...Escucha, winka...! Cuatro ensayos de historia nacional mapuche y un epílogo sobre el futuro*. LOM Ediciones. — Historia escrita por autores mapuches. Leer al menos un ensayo completo.
- Nahuelpan, H., Huinca, H., Marimán, P., et al. (2012). *Ta iñ fijke xipa rakizuameluwün: historia, colonialismo y resistencia desde el país Mapuche*. Ediciones Comunidad de Historia Mapuche. — Crítica historiográfica desde la investigación mapuche. Leer la introducción.
- Pinto Rodríguez, J. (2003). *La formación del Estado y la nación, y el pueblo mapuche: de la inclusión a la exclusión*. Centro de Investigaciones Diego Barros Arana. — Relación entre construcción estatal y ocupación. Leer con la pregunta fiscal del bloque.
- Smith, L. T. (1999). *Decolonizing Methodologies: Research and Indigenous Peoples*. Zed Books. — Crítica general a la investigación y agenda alternativa. Leer los capítulos iniciales y su lista de preguntas.
- Sweeney, L. (2002). *k-anonymity: A model for protecting privacy*. International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems. — Definición técnica del k-anonimato. Leer preguntando qué riesgos quedan fuera.
- Walter, M., Andersen, C. (2013). *Indigenous Statistics: A Quantitative Research Methodology*. Left Coast Press. — Crítica y propuesta para la estadística sobre pueblos indígenas. Leer los dos primeros capítulos.
- Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. — Formulación de FAIR. Leer distinguiendo accesible de abierto.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C093 · Mesoamérica y los Andes antes de la conquista](../B11-historia-comparada-america-latina-y-chile/C093-mesoamerica-y-los-andes-antes-de-la-conquista.md) | [Bloque B11](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C067 · Pregunta, revisión sistemática y protocolo →](../B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md) |

🧪 **Práctica del bloque B11:** [Laboratorio](../../labs/B11.md) · [Notebook](../../notebooks/B11.md) · [Evaluación](../../evaluacion/B11.md)
