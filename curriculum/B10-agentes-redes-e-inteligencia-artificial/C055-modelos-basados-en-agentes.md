<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C087 · Señales de alerta temprana y puntos de inflexión](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C056 · Redes y difusión →](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
<!-- /nav -->

# C055 · Modelos basados en agentes

> **Bloque:** [B10 · Agentes, redes e inteligencia artificial](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la simulación basada en agentes es una técnica formal establecida para derivar consecuencias de reglas; lo que un modelo concreto diga sobre una sociedad del pasado depende de una validación aparte.

![Dos curvas de población casi iguales, una simulada con hogares que deciden y otra de un modelo sin hogares que solo sigue al clima: el parecido por sí solo no dice cuál fue el mecanismo](../../assets/diagramas/clases/C055.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo poner a prueba frases del tipo «cada persona hizo lo suyo y entre todas salió algo que nadie buscaba». Para eso se programan personajes simples en el computador, con reglas claras, se los deja actuar y se mira qué aparece. Después viene lo difícil: decidir cuánto prueba eso sobre lo que pasó de verdad.
>
> **Piénsalo así.** Imagina un taco en la carretera. Nadie decidió hacer un taco: cada conductor solo frena cuando ve frenar al de adelante. Puedes simular autos con esa única regla y ver aparecer el taco, pero eso no demuestra que el de ayer en la tarde se armó así.
>
> **Al terminar vas a poder** explicar qué es un modelo basado en agentes, distinguir entre comprobar que el programa está bien hecho y comprobar que se parece a la realidad, y desconfiar de una simulación que se ve demasiado bonita.
<!-- /intro -->

## 🏛️ Caso de apertura

El caso conductor de este bloque es un encargo: construir un laboratorio de sociedad artificial que otra persona pueda ejecutar, entender y contradecir. Lo iremos armando durante ocho clases. Esta pone la primera pieza, el modelo mismo; las siguientes le añadirán redes, interacción estratégica, aprendizaje estadístico, textos, disciplina de software, evaluación predictiva y asistencia de modelos de lenguaje.

Antes de construir nada conviene mirar el ejemplo más citado del género aplicado a un pasado real. En Long House Valley, en el noreste de Arizona, vivió durante siglos una población agrícola de tradición ancestral pueblo que abandonó el valle hacia el año 1300. La región es excepcional para un modelador porque existen reconstrucciones anuales de condiciones hídricas, apoyadas en anillos de árboles y geomorfología, y un registro arqueológico relativamente denso de asentamientos. Un equipo encabezado por Robert Axtell, Joshua Epstein, Jeffrey Dean y George Gumerman construyó sobre esa base un ABM en que los hogares cultivan maíz, almacenan, se reproducen, se mudan cuando la cosecha esperada no alcanza y desaparecen cuando no encuentran tierra suficiente (Axtell et al., 2002).

El resultado es visualmente extraordinario. La curva simulada de hogares sube, baja y vuelve a subir en momentos parecidos a los de la curva reconstruida por los arqueólogos, a lo largo de unos quinientos años. Quien ve ambas líneas superpuestas tiene la sensación de haber visto funcionar el pasado.

Ahora hay que hacer las preguntas incómodas. ¿Cuántos parámetros podían moverse hasta que las curvas coincidieran? ¿La coincidencia se debe a las reglas de decisión de los hogares o a la serie ambiental que se introduce desde fuera? ¿Un modelo sin agentes, que simplemente hiciera la población proporcional a la capacidad de carga anual, se ajustaría igual? Cuando Marco Janssen reimplementó y examinó el modelo años después, mostró que buena parte del ajuste agregado dependía de la capacidad de carga reconstruida (cuánta gente podía alimentar el valle cada año, según el clima) y de la calibración de unos pocos parámetros, de modo que la coincidencia de la curva decía bastante menos sobre el comportamiento de los hogares de lo que la imagen sugería (Janssen, 2009). Y los propios autores originales habían señalado que el ambiente, por sí solo, no daba cuenta del abandono total: en la simulación el valle todavía podía sostener a una población reducida.

Esa última observación es la parte más valiosa del ejercicio. El modelo fue útil donde falló, porque su fracaso en vaciar el valle convirtió en pregunta explícita algo que la narración climática daba por resuelto. Toda la clase puede leerse como la respuesta a cómo se diseña una simulación para que sea capaz de fallar de manera informativa.

## 🎯 Propósito

El problema que deja abierto Long House Valley es incómodo porque no se resuelve mirando mejor la figura. Dos curvas pueden superponerse durante quinientos años y, aun así, no decirte si fueron los hogares, el clima o la mano que movió los parámetros. Sin embargo, renunciar a simular tampoco sirve. Cuando escribes que miles de familias, cada una decidiendo con lo que sabía, acabaron vaciando un valle, estás afirmando que ciertas reglas individuales llevan a cierto resultado colectivo, y ese paso casi nunca se puede hacer de cabeza.

Un modelo basado en agentes (ABM, por su sigla en inglés) te obliga a hacerlo a la vista: escribes quiénes son, qué perciben, qué hacen y en qué orden, lo dejas correr y miras qué sale. Aquí vas a aprender los tres oficios que separan ese ejercicio de un videojuego. Especificar, de modo que otra persona lo reimplemente sin llamarte por teléfono. Verificar, es decir, comprobar que el programa hace lo que escribiste. Y validar, que es preguntar si eso se parece al mundo en aspectos que elegiste antes de mirar.

Importa porque de ahí depende la frase que vas a poder firmar. «Estas reglas bastan para vaciar un valle» y «estas reglas vaciaron el valle» se parecen mucho en el papel, y entre una y otra hay años de evidencia. Al final deberías leer un artículo que dice «reproducimos el colapso» y saber qué preguntarle: qué se ajustó, qué modelo sin agentes lo haría igual de bien y qué predicción podría haberle salido mal.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** una explicación histórica verbal en agentes, estados, reglas, entorno y calendario de actualización.
2. **Redactar** una especificación breve según la lógica del protocolo ODD, suficiente para que un tercero reimplemente el modelo.
3. **Implementar** en Python estándar un modelo pequeño con semilla explícita e invariantes comprobados en cada paso.
4. **Distinguir** verificación, calibración y validación, y asignar a cada una la prueba que le corresponde.
5. **Diseñar** un experimento de simulación con réplicas y modelos nulos, reportando distribuciones en lugar de una corrida favorita.
6. **Evaluar** el problema de equifinalidad mediante patrones múltiples y predicciones fuera de la serie calibrada.
7. **Redactar** la frase de alcance de un resultado simulado, separando suficiencia generativa de explicación histórica.

**Prerrequisitos:** dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)), Monte Carlo e incertidumbre ([C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)) y calibración e identificabilidad ([C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md)). Conviene recordar la discusión sobre causalidad y mecanismos de [C004](../B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md). Se requiere Python elemental: listas, diccionarios, bucles y funciones.

## 🧩 Conceptos clave

**Agente.** Es cada uno de los personajes que pones dentro de la simulación: un hogar, una persona, un pueblo, una casilla de territorio. Lo que lo hace agente es que tiene estado propio (por ejemplo, cuánto grano guarda) y una regla que le dice qué hacer según lo que percibe. Si puedes escribir su ficha (qué atributos tiene, qué información ve en cada paso y qué función decide su acción), es un agente. Una ecuación que afirma que la emigración total es el 3 % de la población cuando el salario cae habla de personas, pero no contiene a ninguna: nadie percibe ni decide, solo hay un porcentaje. Esa es la diferencia con los modelos de dinámica de sistemas del bloque anterior.

**Emergencia.** Imagina el taco de la carretera: ningún conductor tiene la orden «forma un taco», y sin embargo aparece. Emergencia es eso, una regularidad del conjunto que no está escrita en ninguna regla individual. Para saber si hay emergencia de verdad, compara con un modelo nulo que tenga los mismos agentes y el mismo tamaño pero sin interacción: si el patrón colectivo es sistemáticamente distinto, la interacción lo produjo. Si tú programas que el 30 % de los agentes se rebele en el paso 100, la rebelión del paso 100 no emergió de nada; es una línea de código que se cumplió, y llamarla emergente sería un abuso de la palabra.

**Verificación.** Pregunta si escribiste bien el programa, no si el programa se parece al mundo. Verificar es comprobar que la implementación hace lo que dice la especificación, y se hace con pruebas: un invariante (el grano total no cambia cuando solo se reparte), un caso límite con respuesta conocida (si nadie tiene hambre, nadie se muda) y la reproducción exacta del resultado con la misma semilla aleatoria. Que la curva final se parezca a la histórica no verifica nada, porque un programa con un error de signo puede, por casualidad, dibujar justo la curva que querías.

**Validación.** Aquí sí se pregunta por el mundo: ¿el modelo se parece a su referente en lo que importa para la pregunta? Antes de mirar los resultados anotas qué patrones observables deberían aparecer, con qué tolerancia, y después cuentas cuántos reproduce el modelo sin retocarlo; lo ideal es que alguno de esos patrones no se haya usado para ajustar los parámetros. Ajustar cinco parámetros hasta que una serie de cincuenta puntos coincida y llamar a eso validación es confundir calibrar con validar: la coincidencia estaba garantizada de antemano.

**Equifinalidad.** Es la situación en que mecanismos distintos llegan al mismo resultado observable, como dos caminos que desembocan en la misma plaza. En un modelo se reconoce cuando hay dos versiones con reglas realmente diferentes (por ejemplo, «los hogares emigran por hambre» y «los hogares siguen a sus parientes») cuyas curvas caen dentro de la misma banda de tolerancia. No hay que confundirla con la variabilidad aleatoria: dos corridas del mismo modelo que difieren solo en la semilla muestran azar, no equifinalidad.

**Suficiencia generativa.** Decir que unas reglas son generativamente suficientes es decir que bastan para producir el patrón: existe un programa con esas reglas que lo genera, en una fracción de réplicas que declaras y para un rango de parámetros que también declaras. Es una afirmación modesta, y conviene verla así. Mostrar que ciertas reglas pueden despoblar un valle no prueba que esas reglas operaran en el valle real; la suficiencia dice «pudo ser así» y no dice «fue así».

## 📖 Desarrollo

### Origen intelectual: de las monedas sobre un tablero a las sociedades artificiales

El ABM de ciencias sociales tiene un acto fundacional que puede reproducirse sin computador. Thomas Schelling dispuso monedas de dos tipos sobre una cuadrícula y les dio una regla: si menos de cierta fracción de tus vecinas es de tu tipo, múdate a una casilla libre donde estés conforme (Schelling, 1971). El hallazgo es que preferencias individuales moderadas, compatibles con vivir en minoría local, pueden producir un tablero marcadamente segregado. La lección metodológica es doble. Por una parte, no se puede inferir la intensidad de las preferencias a partir de la intensidad del patrón agregado. Por otra, que ese mecanismo sea suficiente no dice nada sobre su importancia relativa frente a la discriminación legal, el crédito hipotecario o la violencia, que en ciudades concretas pueden explicar la mayor parte. Ambas advertencias valen para todo lo que sigue.

La segunda estación es el programa de «sociedades artificiales» de Joshua Epstein y Robert Axtell, que puso agentes a recolectar un recurso sobre un paisaje y fue añadiendo metabolismo, herencia, comercio, conflicto y enfermedad (Epstein y Axtell, 1996). De ese trabajo viene una consigna que se ha vuelto lema: explicar un fenómeno social es ser capaz de hacerlo crecer desde abajo. El lema es productivo y discutible a la vez. Es productivo porque exige exhibir el mecanismo entero. Es discutible porque, leído literalmente, confundiría una condición de suficiencia con una explicación, y hay muchas maneras de hacer crecer casi cualquier cosa.

Epstein mismo matizó después para qué sirve modelar. En un texto breve y muy leído enumeró usos distintos de la predicción: iluminar dinámicas centrales, sugerir analogías, descubrir preguntas nuevas, revelar qué datos faltan, disciplinar el diálogo entre quienes discrepan (Epstein, 2008). Esa lista importa para la historia cuantitativa, donde la predicción puntual rara vez es el objetivo y donde el valor de un modelo puede estar en que obliga a dos historiadores a decir en qué supuesto exacto no están de acuerdo.

La tercera estación es el traslado a la larga duración. Además del valle de Arizona, el ejemplo más pertinente para este programa es el modelo de Peter Turchin, Thomas Currie, Edward Turner y Sergey Gavrilets sobre la formación de sociedades grandes en el Viejo Mundo, en que celdas sobre un mapa realista compiten militarmente, difunden tecnología bélica y adquieren o pierden rasgos institucionales costosos; el modelo produce una distribución espacial de grandes Estados que se compara con la histórica (Turchin et al., 2013). Es un caso instructivo porque incluye versiones del modelo sin ciertos componentes (las ablaciones) y muestra cuánto se degrada el ajuste, que es la forma mínima decente de argumentar que un mecanismo hace trabajo.

### Anatomía de un modelo: cinco decisiones

Toda sociedad artificial se define por cinco decisiones, y conviene tomarlas por escrito antes de abrir el editor.

La primera es **quiénes son los agentes**. Puede tratarse de personas, hogares, comunidades, polidades o celdas de territorio. La elección fija la escala causal admisible: si el agente es la polidad, el modelo no puede decir nada sobre conflicto entre facciones internas, por mucho que el texto del artículo hable de élites.

La segunda es **qué estado tienen y qué perciben**. Un hogar que conoce la cosecha esperada de todas las parcelas del valle es un agente muy distinto de uno que conoce solo las parcelas vecinas. La información disponible suele pesar más en el resultado que la regla de decisión, y es la suposición que menos se discute.

La tercera es **cómo deciden**. Las opciones van desde reglas de umbral («si mi reserva cae bajo un año de consumo, emigro») hasta optimización con previsión, pasando por imitación y aprendizaje por refuerzo. No existe una regla neutral. Una regla de optimización importa supuestos sobre racionalidad; una de imitación importa supuestos sobre a quién se observa.

La cuarta es **en qué entorno actúan**: una cuadrícula, un mapa, una red social, un mercado. La clase siguiente, [C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md), muestra que cambiar solo la topología de contacto (quién está conectado con quién) puede invertir conclusiones sobre difusión.

La quinta es **en qué orden ocurren las cosas**. Si todos los agentes actualizan a la vez usando el estado del paso anterior (actualización sincrónica), o uno por uno en orden aleatorio (asincrónica), o siempre en el mismo orden, los resultados pueden diferir cualitativamente. Un orden fijo concede una ventaja sistemática a quien va primero, por ejemplo al hogar que siempre elige parcela antes que los demás, y esa ventaja puede terminar publicada como un hallazgo sobre desigualdad.

El diagrama resume la anatomía y el ciclo de trabajo completo.

```mermaid
flowchart TD
    A[Pregunta histórica y patrones a explicar] --> B[Especificación: agentes, estado, reglas, entorno, calendario]
    B --> C[Implementación con semilla explícita]
    C --> D{Verificación: invariantes y casos límite}
    D -->|Falla| C
    D -->|Pasa| E[Calibración contra patrones declarados]
    E --> F[Réplicas y modelos nulos]
    F --> G{Reproduce patrones no usados para calibrar}
    G -->|No| H[Informar el fracaso y revisar el mecanismo]
    H --> B
    G -->|Sí| I[Comparar con mecanismos rivales]
    I --> J[Frase de alcance: suficiencia, sensibilidad, qué no se afirma]
```

Nótese que la flecha de fracaso vuelve a la especificación y pasa antes por un informe. Si se revisa el mecanismo después de ver que falló, el patrón que lo hizo fallar ya no sirve como prueba del modelo revisado, y hace falta otro.

### Describir para que otro pueda contradecir: el protocolo ODD

Durante años, dos artículos sobre ABM podían usar el mismo vocabulario y describir sus modelos de manera tan incompatible que nadie lograba reimplementarlos. La respuesta de la comunidad, iniciada en ecología, fue el protocolo ODD (*Overview, Design concepts, Details*), cuya segunda actualización incluye orientaciones específicas sobre claridad y replicación (Grimm et al., 2020).

No hace falta memorizar el protocolo completo para beneficiarse de él. Su versión de trabajo cabe en siete preguntas. ¿Cuál es el propósito del modelo y qué patrones se usarán para juzgarlo? ¿Qué entidades hay, con qué variables de estado y en qué escalas de espacio y tiempo? ¿Qué procesos ocurren en cada paso y en qué orden? ¿Qué conceptos de diseño se invocan (emergencia, adaptación, percepción, interacción, estocasticidad) y dónde? ¿Cómo se inicializa el sistema? ¿Qué datos externos entran durante la corrida? ¿Cuáles son las ecuaciones o reglas exactas de cada submodelo?

La prueba de una buena descripción es operativa: se entrega a alguien que no vio el código y se le pide que prediga qué ocurrirá en los tres primeros pasos con una configuración pequeña. Si no puede, la descripción está incompleta. En el taller de esta clase harás exactamente eso.

Hay un beneficio lateral para quien viene de la historia. La sección de datos externos y la de inicialización obligan a declarar qué se tomó de fuentes. Una población inicial de diez mil personas tiene detrás un padrón, una estimación arqueológica o una ocurrencia del modelador, y las tres merecen un trato distinto. El rótulo de procedencia de cada parámetro (observado, estimado por otros, calibrado, supuesto) debería viajar con el modelo.

### Experimentar: réplicas, barridos y modelos nulos

Una corrida de un modelo estocástico, es decir, uno que usa números al azar, es una anécdota. La corrida depende de una semilla, el número inicial que fija toda la secuencia de azar: con la misma semilla el programa repite exactamente su resultado, y con otra obtiene un caso distinto. La unidad de evidencia es la distribución de resultados sobre muchas réplicas, cada una con una semilla distinta y registrada. Cuántas réplicas hagan falta depende de la varianza del estadístico que interesa: una regla práctica es aumentarlas hasta que el intervalo de la media o de la mediana sea estrecho comparado con la diferencia que se quiere interpretar. Cuando la distribución es bimodal, es decir, tiene dos cumbres (la mitad de los valles se vacía y la otra mitad prospera), la media es un resumen engañoso y hay que mostrar ambas modas.

El segundo componente es el **barrido de parámetros**. Un resultado que solo aparece cuando la tasa de fecundidad está entre 0,031 y 0,033 es una afirmación sobre esa ventana. Conviene mostrar el mapa completo en dos o tres parámetros importantes y decir qué región es históricamente plausible. Cuando hay muchos parámetros, los métodos de diseño muestral y de análisis de sensibilidad vistos en [C047](../B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md) y [C053](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) se aplican sin cambios.

El tercer componente, el más descuidado, es el **modelo nulo**. Un nulo conserva todo lo que no es el mecanismo de interés y elimina el mecanismo. En Schelling, el nulo natural coloca a los mismos agentes al azar y no los deja moverse: mide cuánta «segregación» produce el puro azar en una grilla finita, que no es cero. En el valle de Arizona, el nulo natural hace que la población siga a la capacidad de carga con algún retardo, sin decisiones de hogares. Si el nulo se ajusta casi tan bien como el modelo completo, el ajuste no es evidencia a favor de los agentes.

### Validar: patrones múltiples y la trampa de la curva bonita

La respuesta más influyente al problema de la validación en ABM también viene de la ecología. Volker Grimm y colegas propusieron el modelado orientado por patrones: en lugar de exigir que el modelo reproduzca una serie con gran precisión, se le exige que reproduzca simultáneamente varios patrones distintos, idealmente en niveles y escalas diferentes, aunque cada uno sea cualitativo o débil (Grimm et al., 2005). La razón es combinatoria. Muchos mecanismos falsos pueden producir una curva de población; bastantes menos producen a la vez la curva de población, la localización de los asentamientos en el paisaje, la distribución de sus tamaños y el momento en que se abandonan primero las parcelas marginales.

Traducido a práctica histórica, esto sugiere un procedimiento. Antes de calibrar, se listan cuatro o cinco regularidades que la literatura considera establecidas para el caso. Se asigna cada una a uno de dos grupos: patrones de calibración y patrones de prueba. Se ajustan los parámetros solo contra el primer grupo, se congela el modelo y se evalúa contra el segundo. El informe dice cuántos patrones de prueba pasaron, incluidos los que no.

Esta disciplina es el equivalente, para simulaciones, de separar entrenamiento y prueba en aprendizaje automático, tema de [C058](../B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md) y [C088](../B10-agentes-redes-e-inteligencia-artificial/C088-aprendizaje-automatico-para-conflicto.md). Y tiene el mismo modo de fallar: si se prueban veinte versiones del modelo contra los patrones de prueba y se publica la que pasa, los patrones de prueba se han convertido en patrones de calibración sin que nadie lo anote.

El problema que ninguna cantidad de patrones elimina es la equifinalidad. Lo más que puede hacer un estudio es construir de buena fe el mejor rival disponible y buscar la observación en que discrepan. Si el modelo A dice que el valle se vació por agotamiento de suelos y el modelo B dice que se vació por atracción de centros ceremoniales al sur, ambos pueden ajustar la población; difieren en qué parcelas deberían abandonarse primero. Esa discrepancia es una instrucción para el arqueólogo.

### Frontera: modelos grandes, agentes parlantes y el problema de la comprensión

La potencia de cálculo permite hoy simular millones de agentes con decenas de atributos. La pregunta es qué se gana. Los manuales más usados recomiendan partir del modelo más simple que pueda producir los patrones de interés y añadir complejidad solo cuando un patrón lo exija (Railsback y Grimm, 2019). El argumento es epistemológico: un modelo que nadie comprende añade a un mundo que no entendíamos un segundo mundo que tampoco entendemos.

Existe una posición rival que merece su versión fuerte. Para preguntas de política o para reconstrucciones con datos ricos, los modelos minimalistas omiten heterogeneidades que son decisivas, y la elegancia puede ser una manera de decidir de antemano qué causas cuentan. Un modelo de poblamiento del valle central de Chile que ignore la propiedad de la tierra y los derechos de agua sería simple y sería, probablemente, inútil. La síntesis razonable es que la complejidad debe venir acompañada de ablaciones, que es el nombre técnico de apagar una pieza para ver qué se pierde: por cada componente añadido, una corrida sin él.

La novedad reciente es poblar simulaciones con agentes cuyas decisiones genera un modelo de lenguaje. El resultado puede ser muy verosímil a la lectura, y ahí está el riesgo: esos modelos se entrenaron con textos que incluyen la historiografía sobre el caso, de modo que un «campesino» simulado de 1780 puede comportarse como dice un manual escrito dos siglos después. La coincidencia con el relato conocido deja de ser evidencia independiente. Volveremos sobre ello en [C089](../B10-agentes-redes-e-inteligencia-artificial/C089-modelos-de-lenguaje-como-asistentes-de-codificacion-historica.md).

## 🧮 Ejemplo trabajado

![Cuatro aldeas ficticias con las mismas 44 fanegas de grano terminan con 2, 4, 3 o 4 hogares vivos según quién puede pedirle ayuda a quién](../../assets/diagramas/clases/C055-ejemplo.svg)

Antes de programar, conviene ejecutar un modelo a mano. Tomaremos una aldea **ficticia** de cuatro hogares, A, B, C y D, con reservas de grano medidas en fanegas. La pregunta es qué hace una regla de ayuda entre vecinos con la supervivencia de los hogares en un año malo, y el objetivo es ver cómo una decisión de calendario cambia la respuesta.

**Paso 1. Especificación.** Los hogares están en círculo: A es vecino de B y D; B, de A y C; C, de B y D; D, de C y A. Cada hogar necesita 10 fanegas para pasar el año. Tras la cosecha tienen las siguientes reservas ficticias:

| Hogar | A | B | C | D | Total |
|---|---|---|---|---|---|
| Reserva inicial (fanegas, ficticio) | 18 | 6 | 7 | 13 | 44 |

La regla de ayuda dice: un hogar con déficit pide a sus vecinos, en orden alfabético de vecino, y cada vecino entrega lo que le falte al solicitante, hasta el límite de su propio excedente sobre 10. Al final del año, un hogar sobrevive si su reserva es de al menos 10.

**Paso 2. Invariante y cota.** Antes de ejecutar anotamos dos cosas que deben cumplirse. Una es un invariante: algo que ninguna regla puede alterar y que sirve para detectar errores. El grano total se conserva: debe haber 44 fanegas al final, cualquiera sea el orden. Y como cuatro hogares necesitan 40 y hay 44, en principio todos podrían sobrevivir. Esta cota superior nos permitirá distinguir las muertes por escasez agregada de las muertes por fallas de distribución.

**Paso 3. Ejecución sin ayuda (modelo nulo).** Si se apaga la regla, sobreviven A (18) y D (13); B (6) y C (7) caen bajo el umbral. Supervivientes: 2 de 4.

**Paso 4. Ejecución con ayuda, orden B antes que C.** B tiene un déficit de 4. Pide primero a A, que tiene un excedente de 8 y le entrega 4. Quedan A = 14, B = 10. Luego C, con déficit de 3, pide a sus vecinos B y D en ese orden. B ya no tiene excedente. D tiene excedente 3 y le entrega 3. Quedan C = 10, D = 10. Estado final: 14, 10, 10, 10. Suma: 44, el invariante se cumple. Supervivientes: 4 de 4.

**Paso 5. Cambiar solo una condición inicial.** Supongamos que D hubiera cosechado 11 en lugar de 13 y A, 20 en lugar de 18. El total sigue siendo 44. Con el mismo orden, B recibe 4 de A (A queda en 16). C pide a B, que no tiene excedente, y a D, que tiene excedente 1 y le entrega 1. C termina en 8. Estado final: 16, 10, 8, 10. Supervivientes: 3 de 4, aunque en la aldea sobran 6 fanegas en manos de A. C muere porque no es vecino de quien tiene el grano.

**Paso 6. Cambiar solo el calendario.** Volvamos a las reservas originales (18, 6, 7, 13), pero hagamos que C actúe antes que B. C tiene déficit 3 y pide primero a B, que tiene 6 y ningún excedente, y luego a D, que le entrega 3. Después B, con déficit 4, pide a A y recibe 4. El resultado es idéntico al del paso 4. Con la configuración del paso 5, en cambio, permitamos además que un hogar ya socorrido pueda pedir por encima de su necesidad para reenviar a un vecino (una regla de intermediación). Entonces B pide 4 para sí y 2 para C, A entrega 6, y B traslada 2 a C: estado final 14, 10, 10, 10 y cuatro supervivientes.

**Paso 7. Leer el resultado.** Tres configuraciones con el mismo grano total dan 2, 4 y 3 supervivientes, y una cuarta recupera 4 cambiando únicamente si la ayuda puede pasar por intermediarios. Si hubiéramos observado solo el desenlace «murió una familia en un año en que había grano suficiente», habría al menos tres explicaciones generativas: ausencia de ayuda, ayuda restringida a vecinos directos o un propietario que retuvo. Distinguirlas exige otro patrón, por ejemplo qué hogares aparecen como deudores en registros posteriores.

**Paso 8. La frase de alcance.** «En este modelo ficticio de cuatro hogares, la existencia de excedente agregado no garantiza la supervivencia cuando la ayuda se limita a vecinos directos. El resultado muestra que ese mecanismo es suficiente para producir muertes con grano disponible; no muestra que operara en ninguna aldea histórica».

## 💻 Práctica en código

El programa implementa el modelo de Schelling con tres cuidados que deben volverse hábito en el laboratorio del bloque: semilla explícita, invariante comprobado en cada paso (nadie desaparece ni se duplica) y comparación contra un modelo nulo. El estadístico de interés es la fracción media de vecinos del mismo tipo. Para cada nivel de exigencia se corren varias réplicas y se informa la media junto con el mínimo y el máximo.

```python
import random
from statistics import mean

L, VACIAS, PASOS = 20, 0.10, 40

def inicial(rng):
    n = L * L
    v = int(n * VACIAS)
    celdas = [0] * v + [1] * ((n - v) // 2) + [2] * (n - v - (n - v) // 2)
    rng.shuffle(celdas)
    return celdas

def vecinos(i):
    x, y = divmod(i, L)
    return [((x + a) % L) * L + (y + b) % L
            for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]

VEC = [vecinos(i) for i in range(L * L)]

def afinidad(g, i, tipo):
    ocupados = [g[j] for j in VEC[i] if g[j]]
    return 1.0 if not ocupados else ocupados.count(tipo) / len(ocupados)

def indice(g):
    return mean(afinidad(g, i, t) for i, t in enumerate(g) if t)

def correr(umbral, semilla):
    rng = random.Random(semilla)
    g = inicial(rng)
    censo = sorted(g)
    nulo = indice(g)
    for _ in range(PASOS):
        inconformes = [i for i, t in enumerate(g) if t and afinidad(g, i, t) < umbral]
        if not inconformes:
            break
        rng.shuffle(inconformes)
        libres = [i for i, t in enumerate(g) if not t]
        for i in inconformes:
            k = rng.randrange(len(libres))
            j = libres[k]
            g[j], g[i] = g[i], 0
            libres[k] = i
        assert sorted(g) == censo, "invariante roto: cambio el censo"
    return nulo, indice(g)

print("umbral  nulo   final   minimo  maximo")
for umbral in (0.0, 0.2, 0.3, 0.4, 0.5):
    res = [correr(umbral, s) for s in range(12)]
    fin = [r[1] for r in res]
    print(f"{umbral:5.1f}  {mean(r[0] for r in res):5.3f}  {mean(fin):5.3f}  "
          f"{min(fin):6.3f}  {max(fin):6.3f}")

assert correr(0.3, 7) == correr(0.3, 7), "misma semilla, distinto resultado"
print("reproducible con la misma semilla")
```

Lee la tabla por filas. Con umbral cero nadie está disconforme y el índice final coincide con el nulo, que ronda 0,5: esa es la «segregación» que produce el azar con dos grupos del mismo tamaño, y cualquier interpretación debe descontarla. A medida que el umbral sube, el índice final se separa del nulo y termina bastante por encima de la fracción de semejantes que los agentes exigían. Ese desfase entre lo exigido y lo obtenido es el hallazgo de Schelling. Las columnas de mínimo y máximo muestran cuánto habría variado tu relato si hubieras publicado una sola corrida.

Las dos aserciones hacen trabajos distintos. La primera es un invariante del modelo y detectaría, por ejemplo, un error en el intercambio de casillas. La segunda comprueba la reproducibilidad bajo semilla fija. Ninguna dice nada sobre ciudades.

Tres extensiones para el taller. Sustituye la mudanza aleatoria por una mudanza a la casilla libre más cercana y compara. Haz que uno de los grupos sea el 20 % de la población y recalcula el nulo, que ya no será el mismo. Y añade un tope de mudanzas por agente, que puede leerse como un costo de reubicación, para ver si la desigualdad en la capacidad de moverse cambia quién termina concentrado.

## ⚖️ Qué sostiene la evidencia y qué no

Sobre lo primero estamos bastante seguros, porque es un resultado matemático y computacional más que empírico: la simulación basada en agentes sirve para derivar las consecuencias agregadas de reglas individuales, y esas consecuencias a veces contradicen la intuición. Dado el programa, el patrón se sigue; el ejemplo de Schelling se ha reproducido en innumerables implementaciones.

Lo que esas simulaciones han aportado al conocimiento de casos históricos concretos es más modesto, y vale la pena precisar dónde. Los aportes más sólidos han sido por vía negativa o comparativa: mostrar que un factor ambiental no bastaba por sí solo en Long House Valley, o que quitar un componente del modelo del Viejo Mundo degrada de forma notable el ajuste espacial. Cuánto crédito merece cada uno depende de cuántos patrones independientes se evaluaron y de cuántos rivales serios se construyeron, y en muchos estudios ambos números son bajos.

Donde la discusión sigue viva es en cuánto peso debe tener la suficiencia generativa como criterio de explicación. Sus defensores sostienen que una explicación social que nadie puede hacer funcionar queda incompleta en un sentido grave. Sus críticos, entre ellos muchos historiadores y científicos sociales de orientación empírica, responden que generar un patrón con reglas plausibles es tan fácil que la suficiencia discrimina poco, y que la carga de la prueba debería estar en la evidencia directa sobre las reglas. Ambas posturas pueden sostenerse a la vez: la suficiencia es un filtro útil y, al mismo tiempo, un filtro débil.

Lo que no sabemos es si los modelos grandes, con muchos parámetros, pueden validarse en sentido estricto con datos históricos escasos. Con diez patrones disponibles y treinta parámetros libres, el problema de identificabilidad de [C054](../B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md) reaparece en toda su fuerza.

Y hay inferencias que la evidencia no autoriza, aunque abunden en la divulgación: que un patrón emergente en la simulación tenga la misma causa en el mundo; que un buen ajuste de la serie agregada valide las reglas de decisión; que los agentes describan la psicología de personas reales; o que un modelo calibrado para un valle sirva para predecir otro. Tampoco se sigue lo contrario, que porque un modelo simple sea insuficiente su mecanismo sea irrelevante: podría ser necesario en combinación con otros.

## 🌎 Desde Chile y América Latina

El valle central chileno y los valles transversales del Norte Chico son candidatos naturales para esta herramienta, porque combinan agua escasa y variable, redes de riego, propiedad desigual y episodios de sequía documentados. Una pregunta modelable sería: ¿bajo qué reglas de reparto de turnos de agua una sequía de varios años produce concentración de tierra por venta forzada de pequeños regantes? Los agentes serían predios, el entorno un canal con orden de tomas, el dato externo una serie de caudales o de precipitación reconstruida (materia de [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md)) y los patrones de prueba podrían salir de registros notariales o de conservadores de bienes raíces.

El ejercicio obliga a tomar en serio algo que los modelos importados suelen omitir: las reglas de interacción aquí son jurídicas y políticas. Quién puede moverse, quién puede pedir ayuda y a quién se le puede negar el agua dependieron en distintos momentos de la encomienda, la hacienda, el inquilinaje, la reforma agraria o el Código de Aguas de 1981. Un agente «hogar campesino» con movilidad libre, copiado de un modelo de otro continente, contrabandea un supuesto institucional falso para buena parte de la historia rural chilena.

Hay una segunda advertencia, para modelos sobre poblaciones indígenas. Representar comunidades mapuche, aymara o diaguitas como agentes que optimizan calorías puede reproducir, con apariencia de neutralidad técnica, viejas descripciones coloniales de esas sociedades como reacciones a la escasez. Cuando el modelo trata de un pueblo vivo, la elección de variables de estado es también una decisión sobre qué se considera su historia, y los principios de soberanía de datos discutidos en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md) aplican al diseño tanto como a las fuentes.

## 🛠️ Taller y ejercicios

**Taller: la especificación ciega.** Elige un proceso histórico chileno o latinoamericano que puedas contar en un párrafo, por ejemplo el despoblamiento de una oficina salitrera. Escribe una especificación de una página con las siete preguntas de la versión breve de ODD. Déjala reposar un día y vuelve a ella en el papel de otra persona: impleméntala en Python estándar obedeciendo solo lo que está escrito, y anota cada punto en que tengas que inventar una decisión. Termina con un informe breve en tres apartados: decisiones no especificadas, invariantes que faltan y un modelo nulo propuesto. El entregable es la especificación revisada, la primera carpeta del laboratorio auditable del bloque. Si lo haces con otras personas, que quien implemente no sea quien escribió.

**Ejercicio 1 (básico).** Clasifica cada prueba como verificación, calibración o validación: (a) comprobar que la población total no cambia cuando natalidad y mortalidad son cero; (b) elegir la tasa de emigración que minimiza el error contra un padrón de 1813; (c) comprobar, con parámetros ya fijados, si el modelo reproduce la distribución de tamaños de pueblos observada en 1854.

<details>
<summary>Solución</summary>

(a) Verificación: es un caso límite con respuesta conocida por construcción. (b) Calibración: se ajusta un parámetro contra un dato. (c) Validación, siempre que la distribución de 1854 no se haya usado, directa o indirectamente, para elegir parámetros o reglas. Si el modelador probó varias reglas y conservó la que mejor daba 1854, (c) se ha convertido en calibración.

</details>

**Ejercicio 2 (básico-intermedio).** En la aldea ficticia del ejemplo trabajado, con reservas (20, 6, 7, 11) para A, B, C y D y ayuda solo entre vecinos directos, ¿cuál es el número máximo de supervivientes que puede alcanzarse eligiendo libremente el orden de B y C? Justifica.

<details>
<summary>Solución</summary>

Tres. B puede recibir de A y de C; C no tiene excedente, de modo que B depende de A, que tiene 10 de excedente y le entrega 4. C puede recibir de B y de D; B nunca tiene excedente propio y D tiene excedente 1. Por tanto, C alcanza a lo sumo 8, cualquiera sea el orden. Sobreviven A, B y D. El límite es topológico: ningún calendario lo remedia sin intermediación.

</details>

**Ejercicio 3 (intermedio).** Un artículo reporta que su ABM reproduce una caída de población del 40 % «en la corrida mostrada». Escribe las tres solicitudes mínimas que harías como árbitro.

<details>
<summary>Solución</summary>

Primero, la distribución de la caída sobre un número suficiente de réplicas con semillas registradas, incluida la fracción de corridas en que no hay caída. Segundo, el resultado de un modelo nulo que conserve el forzamiento externo y elimine la interacción entre agentes, para saber cuánto de la caída viene dado desde fuera. Tercero, un barrido de al menos los dos parámetros de mayor influencia, con indicación del rango históricamente defendible. Una cuarta solicitud valiosa sería un patrón de prueba no usado en la calibración.

</details>

**Ejercicio 4 (intermedio-avanzado).** Diseña dos modelos equifinales para la concentración de población en una ciudad puerto y una observación que permita discriminarlos.

<details>
<summary>Solución</summary>

Modelo A: los migrantes se mueven por diferencial salarial percibido. Modelo B: los migrantes se mueven hacia donde ya viven parientes o paisanos, con independencia del salario. Ambos pueden producir crecimiento acelerado del puerto. Discriminan en la composición de origen: B predice que los inmigrantes provendrán desproporcionadamente de pocas localidades y que esa concentración persistirá aunque el salario caiga; A predice orígenes más repartidos según distancia y una respuesta rápida a la caída salarial. Registros parroquiales, censos con lugar de nacimiento o listas de embarque podrían decidir.

</details>

**Ejercicio 5 (avanzado).** Demuestra que, en el modelo de Schelling con dos grupos del mismo tamaño colocados al azar en una grilla grande, el valor esperado de la fracción de vecinos ocupados del mismo tipo es aproximadamente 0,5. Luego calcula el valor análogo cuando el grupo minoritario es el 20 % de los ocupados, promediando sobre todos los agentes.

<details>
<summary>Solución</summary>

Con asignación aleatoria en una grilla grande, cada vecino ocupado pertenece a un grupo con probabilidad aproximadamente igual a la proporción de ese grupo, con independencia del tipo del agente focal. Con grupos iguales, la probabilidad de coincidencia es 0,5. Con proporciones 0,2 y 0,8, un agente de la minoría espera 0,2 de semejantes y uno de la mayoría espera 0,8. El promedio sobre agentes pondera por tamaño:

$$
E[s]=0{,}2\cdot 0{,}2+0{,}8\cdot 0{,}8=0{,}68.
$$

En una ciudad con esa composición, un índice de 0,68 es compatible con ausencia total de segregación conductual. Reportarlo sin el nulo llevaría a una conclusión falsa.

</details>

## ⚠️ Errores frecuentes

**Publicar la corrida bonita.** Entre cientos de réplicas siempre hay una que se parece a la serie histórica. Mostrarla como «el resultado del modelo» es elegir según el desenlace, igual que citar solo la encuesta que te da la razón. Lo honesto es mostrar la distribución completa, incluidas las corridas en que no ocurre nada.

**Llamar validación al ajuste.** Si un patrón te sirvió para escoger parámetros, reglas o versiones del modelo, ya no puede servir para validarlo, porque el modelo fue moldeado para pasarlo. Conviene llevar un registro fechado de qué datos miraste y cuándo, para poder responder esa pregunta sin depender de la memoria.

**Omitir el nulo.** Sin un modelo que conserve la composición y los forzamientos y elimine el mecanismo, no sabes cuánto del patrón habría aparecido de todos modos. En Schelling, por ejemplo, el puro azar ya da un índice cercano a 0,5, y quien no lo sabe cree haber encontrado segregación donde no la hay.

**Confundir parámetros sin fuente con parámetros neutrales.** Un valor «por defecto» de movilidad, fecundidad o aversión al riesgo parece un detalle técnico, pero es una afirmación empírica sobre cómo era la gente. Por eso cada parámetro debe llevar su rótulo de procedencia: observado, estimado por otros, calibrado o supuesto.

**Dejar el calendario implícito.** El orden en que actúan los agentes, la manera de desempatar y lo que ocurre en los bordes de la grilla son parte del mecanismo, como se vio con los hogares que piden ayuda antes o después. Si no están en la especificación, el lector no sabe qué se simuló y no puede reproducirlo.

**Narrar a los agentes.** Escribir que los campesinos simulados «desconfiaron del Estado», cuando en el modelo hay una variable que cruzó un umbral, mete por la prosa una explicación que el programa no contiene. Para describir resultados conviene usar el vocabulario de las variables: «la variable de confianza cayó por debajo de su umbral».

## ✅ Autoevaluación y rúbrica

Imagina que un amigo te muestra entusiasmado una simulación que «explica» la caída de un imperio. Estas preguntas son lo que deberías poder conversarle, por escrito y con la clase cerrada.

1. ¿Qué distingue un patrón emergente de uno programado? Da un ejemplo de cada uno en un modelo de revuelta urbana.
2. ¿Por qué la reimplementación de Janssen debilita la lectura fuerte del modelo de Long House Valley sin volver inútil el modelo original?
3. ¿Qué es un patrón de prueba y de qué manera puede contaminarse sin que nadie actúe de mala fe?
4. Enumera las cinco decisiones de anatomía de un ABM e indica cuál crees que se documenta peor.
5. ¿Qué índice de vecinos semejantes esperarías por puro azar con grupos de 30 % y 70 %?
6. Escribe la frase de alcance para un modelo que reproduce el vaciamiento de un campamento minero con una regla de emigración por salario.

El entregable del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Completitud de la especificación | 30 % | Requiere conversar con el autor | Permite implementar con pocas dudas | Un tercero predice los primeros pasos sin error |
| Verificación | 20 % | Sin pruebas | Invariantes y semilla fija | Invariantes, casos límite y una prueba que falla si se introduce un error conocido |
| Modelo nulo | 20 % | Ausente | Nulo definido | Nulo implementado y comparado con réplicas |
| Procedencia de parámetros | 15 % | Valores sin origen | Cada valor rotulado | Valores con fuente o rango defendido |
| Frase de alcance | 15 % | Afirma que así ocurrió | Se limita a suficiencia | Añade qué rival no se descartó y qué dato lo haría |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Un agente es un individuo simulado, con su propio estado y sus propias reglas.
> - Emergente es un patrón colectivo que no estaba escrito en ninguna regla individual.
> - Verificar es ver que el programa hace lo que dijiste; validar es ver si eso se parece al mundo.
> - Lo que usaste para ajustar el modelo ya no sirve para validarlo.
> - Hay que correrlo muchas veces y compararlo con una versión sin el mecanismo, no mostrar la corrida más bonita.
>
> **Si te quedas con una sola idea:** que unas reglas puedan producir un patrón no prueba que esas reglas lo hayan producido.
>
> 💡 **Tip:** Ante cualquier simulación, pregunta: ¿qué habría salido si le saco el mecanismo?
>
> 💡 **Tip:** Cuando describas resultados, habla de variables. Si escribes que los agentes «desconfiaron», le estás agregando una historia que el modelo no contiene.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Schelling, T. C. (1971). *Dynamic models of segregation*. Journal of Mathematical Sociology. — Texto fundacional del género. Leer los primeros modelos con monedas a mano, preguntando qué se puede y qué no se puede inferir sobre preferencias a partir del patrón final.
- Epstein, J. M., Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press. — Programa de las sociedades artificiales. Leer los dos primeros capítulos con la pregunta de qué añade cada regla nueva y cómo se sabría que sobra.
- Epstein, J. M. (2008). *Why model?* Journal of Artificial Societies and Social Simulation. — Defensa breve de los usos no predictivos del modelado. Leer antes del taller y elegir cuál de esos usos tiene tu propio modelo.
- Axtell, R. L., Epstein, J. M., Dean, J. S., et al. (2002). *Population growth and collapse in a multiagent model of the Kayenta Anasazi in Long House Valley*. Proceedings of the National Academy of Sciences. — El caso de apertura. Leer mirando primero la figura de población y después preguntando qué entra desde fuera.
- Janssen, M. A. (2009). *Understanding Artificial Anasazi*. Journal of Artificial Societies and Social Simulation. — Reimplementación y examen crítico. Leer como modelo de informe de auditoría, con atención a qué produce el ajuste.
- Turchin, P., Currie, T. E., Turner, E. A. L., et al. (2013). *War, space, and the evolution of Old World complex societies*. Proceedings of the National Academy of Sciences. — Aplicación cliodinámica con ablaciones. Leer comparando el modelo completo con las versiones sin algún componente.
- Grimm, V., Revilla, E., Berger, U., et al. (2005). *Pattern-oriented modeling of agent-based complex systems: Lessons from ecology*. Science. — Fundamento de la validación por patrones múltiples. Leer preguntando qué tres patrones usarías en tu caso.
- Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020). *The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism*. Journal of Artificial Societies and Social Simulation. — Norma de descripción. Leer el cuerpo del protocolo y usarlo como lista de control en el taller.
- Railsback, S. F., Grimm, V. (2019). *Agent-Based and Individual-Based Modeling: A Practical Introduction*. Princeton University Press. — Manual de trabajo. Consultar los capítulos sobre análisis y sobre modelado orientado por patrones cuando empieces un proyecto propio.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C087 · Señales de alerta temprana y puntos de inflexión](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md) | [Bloque B10](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C056 · Redes y difusión →](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md) |

🧪 **Práctica del bloque B10:** [Laboratorio](../../labs/B10.md) · [Notebook](../../notebooks/B10.md) · [Evaluación](../../evaluacion/B10.md)
