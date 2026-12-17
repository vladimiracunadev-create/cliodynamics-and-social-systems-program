<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C017 · Desigualdad y concentración](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C075 · Leyes de potencia, colas pesadas y escalamiento →](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
<!-- /nav -->

# C018 · Matrices y redes sociales

> **Bloque:** [B03 · Matemáticas para sistemas sociales](README.md) · **Nivel:** Intermedio · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la representación matricial y las medidas de centralidad son técnicas formales establecidas; interpretar una posición en una red histórica reconstruida como poder, influencia o vulnerabilidad requiere supuestos adicionales.

![Tres escenas en fila: un libro de matrimonios con siete bodas, la matriz de seis por seis con unos donde hubo boda y la red resultante, dos triángulos unidos por un solo lazo.](../../assets/diagramas/clases/C018.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De lo que ocurre entre las personas o los grupos: quién se casa con quién, quién le debe a quién, qué puerto comercia con cuál. La clase enseña a anotar esos vínculos en una tabla, verlos como red y preguntar quién está bien conectado y en qué sentido.
>
> **Piénsalo así.** Piensa en los grupos de WhatsApp de tu vida. Puede haber alguien que no habla mucho, pero que es la única persona que está a la vez en el grupo de la pega y en el del fútbol. Si algo tiene que pasar de un grupo al otro, pasa por ahí.
>
> **Al terminar vas a poder** representar relaciones como una red, leer distancias y puentes, y elegir una medida de centralidad según qué circula por ella.
<!-- /intro -->

## 🏛️ Caso de apertura

Hacia 1850, el cabildo y el comercio de Puerto Ejemplo —nuestra ciudad **ficticia**— están en manos de seis familias: Arce, Brito, Cano, Dávila, Escala y Fuentealba. Una tesista ha revisado los libros parroquiales de matrimonios de la catedral entre 1830 y 1860 y ha registrado qué familias se unieron por al menos un matrimonio. Encuentra siete vínculos:

| Familia | Vinculada por matrimonio con |
|---|---|
| Arce | Brito, Cano |
| Brito | Arce, Cano |
| Cano | Arce, Brito, Dávila |
| Dávila | Cano, Escala, Fuentealba |
| Escala | Dávila, Fuentealba |
| Fuentealba | Dávila, Escala |

Cuando lo dibuja, la estructura salta a la vista: dos triángulos de tres familias cada uno, unidos por un solo lazo, el de Cano con Dávila. Arce, Brito y Cano son familias de comerciantes; Dávila, Escala y Fuentealba, de hacendados. La tesista escribe el capítulo central de su trabajo alrededor de esa imagen. La estabilidad de la ciudad, argumenta, dependía de un puente: Cano y Dávila eran los intermediarios obligados entre comercio y tierra, y la crisis municipal de 1858, que siguió a la muerte de la matriarca Cano, se explica por la ruptura de ese puente.

Es una buena hipótesis. Tiene mecanismo, tiene actores y tiene una cronología. Antes de la defensa, sin embargo, aparece un expediente en el archivo de una parroquia rural que no había sido revisado: en 1841, un hijo de los Arce se casó con una hija de los Fuentealba, en la capilla de la hacienda de la novia, como era costumbre.

Un vínculo más, de ocho. Con él, ya no hay puente: entre comercio y tierra existen dos caminos independientes. La intermediación de Cano, que era máxima, cae a un tercio de su valor y queda empatada con la de otras tres familias. La explicación de 1858 por ruptura del puente deja de sostenerse.

Antes de seguir, escribe tu respuesta a tres preguntas. ¿Cometió la tesista un error? ¿Había alguna señal, **antes** del hallazgo, de que su conclusión era frágil? ¿Y qué frase habría podido escribir que siguiera siendo verdadera después de él?

## 🎯 Propósito

Lo que le pasó a la tesista es un caso extremo de algo que ocurre todo el tiempo en el trabajo con fuentes: una frase sobre «quién era el centro» descansa sobre un cálculo, y el cálculo descansa sobre lo que se alcanzó a documentar. Hasta aquí el bloque midió atributos: cuánta gente, a qué ritmo, con qué ingreso. Pero buena parte de lo que importa a la historia social ocurre **entre** las unidades: quién se casa con quién, quién le debe a quién, qué puerto comercia con cuál, qué oficial sirvió bajo qué general. Dos ciudades con la misma población y la misma distribución de la riqueza pueden tener élites radicalmente distintas si en una todas las familias ricas están emparentadas y en la otra forman dos bandos que solo se tocan en un punto.

Vas a aprender a pasar de una lista de vínculos documentados a una matriz, a calcular sobre ella caminos, grados y tres o cuatro nociones distintas de centralidad, y a traducir cada cálculo de vuelta a una frase sobre personas. Y, sobre todo, a preguntar qué le pasa a esa frase cuando falta un vínculo, porque en una red histórica siempre faltan.

Al terminar, la afirmación «esta familia era el intermediario central de la élite» te va a mover a averiguar qué cálculo la sostiene, qué tipo de vínculo se contó, qué se supone que circulaba por él y cuántos documentos perdidos bastarían para que fuera falsa. La difusión por redes y sus modelos dinámicos quedan para [C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md); aquí construimos el instrumental estático y el álgebra mínima, que además se reutiliza en [C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Traducir** una lista de vínculos históricos a una matriz de adyacencia, declarando nodos, tipo de vínculo, dirección y ventana temporal.
2. **Multiplicar** matrices pequeñas a mano e interpretar las entradas de $A^2$ como recorridos de dos pasos.
3. **Calcular** grado, distancia, cercanía e intermediación en una red de seis a diez nodos.
4. **Distinguir** qué concepto de importancia captura cada medida de centralidad y elegir según el proceso hipotetizado.
5. **Proyectar** una tabla de pertenencias en una red entre personas y señalar qué se pierde.
6. **Evaluar** la sensibilidad de una conclusión a la adición o eliminación de un solo vínculo.
7. **Documentar** una red histórica de modo que la ausencia de vínculo y la ausencia de registro no se confundan.

**Prerrequisitos:** magnitudes y unidades ([C013](../B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)) y normalización ([C016](../B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)). Conviene haber visto valores faltantes y certeza ([C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)). No se supone álgebra lineal previa: el producto de matrices se introduce aquí.

## 🧩 Conceptos clave

**Matriz de adyacencia.** Es la libreta de contactos de una red convertida en tabla: una fila y una columna por nodo (familia, puerto, persona), y en el cruce de la fila $i$ con la columna $j$ el valor $a_{ij}$ dice si hay vínculo de $i$ hacia $j$. En una red simple se anota 1 si lo hay y 0 si no; si el vínculo no tiene dirección, la tabla sale simétrica; si tiene intensidad, se pueden usar pesos. Una tabla de familias por cargos ocupados no es una matriz de adyacencia, porque sus filas y columnas son cosas distintas (se llama matriz de afiliación, y la verás más abajo).

**Camino y distancia.** Un camino es una sucesión de vínculos que lleva de un nodo a otro sin repetir nodos, como ir de una casa a otra pasando por conocidos. La distancia es el número de vínculos del camino más corto, y se encuentra explorando primero los vecinos, después los vecinos de los vecinos, y así sucesivamente (lo que en informática se llama búsqueda en anchura). No hay que confundirla con la distancia geográfica: dos familias pueden ser vecinas de calle y no tener camino alguno que las una en la red.

**Grado.** Es simplemente el número de contactos de un nodo: la suma de su fila en la matriz. En redes dirigidas se separan el grado de salida (cuántos vínculos parten de él, suma de la fila) y el de entrada (cuántos llegan, suma de la columna). Ojo con el matrimonio repetido: si una familia celebró varios matrimonios con la misma familia y la red es binaria, el grado cuenta una sola vez a esa familia; para contar los matrimonios hace falta una red con pesos.

**Intermediación.** Mide cuánto está un nodo «en el medio»: la frecuencia con que aparece en los caminos más cortos entre otros dos. Para cada par de nodos distintos de $v$ se toma la fracción de sus caminos más cortos que pasan por $v$, y se suman esas fracciones. Cuidado con lo que la medida no ve: un notario que redactó contratos para todas las familias pudo ser un intermediario histórico decisivo y tener intermediación cero en la red de matrimonios, simplemente porque no está en ella.

**Cercanía.** Dice qué tan corta es, en promedio, la distancia de un nodo a todos los demás, o sea, qué tan rápido le llega lo que circula. En una red conexa de $n$ nodos se calcula como $(n-1)$ dividido por la suma de las distancias desde el nodo al resto. Si la red está partida en dos componentes, algunas distancias son infinitas y la fórmula no está definida: calcularla ignorando esos pares premiaría a quien vive en un componente diminuto.

**Puente.** Es un vínculo cuya eliminación parte la red en más pedazos: la única pasarela entre dos orillas. Se comprueba borrándolo y mirando si sus dos extremos siguen conectados por algún otro camino. Un vínculo entre dos familias muy importantes no es un puente si existe cualquier ruta alternativa, por larga que sea.

## 📖 Desarrollo

### Origen intelectual: de los sociogramas a la historia

La idea de dibujar relaciones y después calcular sobre el dibujo se consolidó en la sociometría de los años treinta (el estudio cuantitativo de las relaciones entre personas dentro de un grupo), en la antropología social británica y en la sociología matemática de la posguerra. El manual de Stanley Wasserman y Katherine Faust fijó buena parte del vocabulario técnico que todavía se usa (Wasserman y Faust, 1994), y la obra posterior de Mark Newman integra esa tradición con la física y la informática de redes (Newman, 2010).

Dos resultados de esa historia son especialmente fértiles para el historiador. El primero es el argumento de Mark Granovetter sobre la fuerza de los vínculos débiles: los lazos poco intensos, con conocidos, tienen más probabilidad de conectar círculos que de otro modo estarían separados y, por tanto, de transportar información nueva (Granovetter, 1973). Es un argumento sobre estructura que invierte una intuición, y explica por qué una fuente que solo registra los vínculos fuertes puede perder precisamente los puentes.

El segundo es un caso histórico convertido en clásico. John Padgett y Christopher Ansell reconstruyeron redes de matrimonio, negocios y patronazgo entre familias florentinas y propusieron que el ascenso de los Medici hacia 1434 se entiende por su posición: conectaban grupos que entre sí estaban desconectados, y esa posición les permitía actuar como referencia para partidarios con intereses incompatibles (Padgett y Ansell, 1993). El artículo es también un modelo de cuidado, porque no lee la centralidad como poder de manera mecánica: distingue tipos de vínculo y reconstruye cómo se formaron.

Charles Wetherell revisó tempranamente qué podía ofrecer el análisis de redes a la historia social y cuáles eran sus exigencias, con especial atención a la definición de fronteras y a la naturaleza fragmentaria de las fuentes (Wetherell, 1998). Esas dos exigencias organizan la última parte de este desarrollo.

### Mecanismo: el álgebra de estar conectado

Numeremos las seis familias del caso en orden alfabético. Su matriz de adyacencia, antes del hallazgo, es

$$
A = \begin{pmatrix}
0 & 1 & 1 & 0 & 0 & 0\\
1 & 0 & 1 & 0 & 0 & 0\\
1 & 1 & 0 & 1 & 0 & 0\\
0 & 0 & 1 & 0 & 1 & 1\\
0 & 0 & 0 & 1 & 0 & 1\\
0 & 0 & 0 & 1 & 1 & 0
\end{pmatrix}.
$$

La diagonal es cero porque una familia no se cuenta como aliada de sí misma, y la matriz es simétrica porque el matrimonio, tal como lo hemos codificado, une en ambos sentidos. Esa segunda frase contiene ya una decisión: si nos interesara quién entregaba hijas a quién, con la dote que ello implica, la red sería dirigida.

Multiplicar una matriz por sí misma tiene aquí un significado concreto. Para obtener la entrada $(i,j)$ del producto se recorre la fila $i$ y la columna $j$ a la vez, se multiplican los valores que van quedando frente a frente y se suman. Es decir, la entrada $(i,j)$ de $A^2$ es

$$
(A^2)_{ij} = \sum_{k} a_{ik}a_{kj},
$$

y cada sumando $a_{ik}a_{kj}$ vale 1 exactamente cuando $k$ está vinculado con $i$ y con $j$ (y 0 en cualquier otro caso). Por tanto, **$(A^2)_{ij}$ cuenta los recorridos de dos pasos entre $i$ y $j$**, es decir, los aliados comunes. Entre Arce y Brito hay uno, Cano. Entre Arce y Dávila hay uno, también Cano. Entre Arce y Escala no hay ninguno. En la diagonal, $(A^2)_{ii}$ es el grado de $i$: ir a un aliado y volver.

La regla se generaliza: $(A^m)_{ij}$ cuenta los recorridos de $m$ pasos, con posibles repeticiones de nodos. Elevar una matriz a potencias es preguntar qué alcanza qué y por cuántas vías. Este mismo mecanismo, con probabilidades en lugar de unos, es el que hará funcionar las cadenas de Markov en [C076](../B03-matematicas-para-sistemas-sociales/C076-procesos-estocasticos-y-cadenas-de-markov.md).

```mermaid
flowchart TD
    A["Documentos: partidas, contratos, actas"] --> B["Regla de codificación del vínculo"]
    B --> C["Lista de aristas con fuente y fecha"]
    C --> D["Matriz de adyacencia"]
    D --> E["Grado y caminos"]
    E --> F["Centralidades"]
    F --> G{"¿Qué circula por la red?"}
    G -->|"Favores directos"| H["Grado"]
    G -->|"Información urgente"| I["Cercanía"]
    G -->|"Acceso controlable"| J["Intermediación"]
    G -->|"Prestigio por asociación"| K["Centralidad de vector propio"]
    H --> L["Prueba: añadir o quitar un vínculo"]
    I --> L
    J --> L
    K --> L
    L --> M["Frase histórica con alcance declarado"]
```

El rombo del centro es el paso que más a menudo se salta. No hay una centralidad por defecto. La medida se elige después de decir qué se supone que viaja por los vínculos.

### Medición: cuatro maneras de ser central

Linton Freeman puso orden en la proliferación de índices distinguiendo tres intuiciones: tener muchos contactos, estar cerca de todos y estar en medio de otros (Freeman, 1978). A ellas se suma una cuarta, la de estar conectado con quienes están bien conectados.

El **grado** responde a la primera. En nuestra red, Cano y Dávila tienen grado 3 y las otras cuatro familias, grado 2. Es adecuado si la hipótesis trata de recursos obtenibles directamente: a cuántas casas se puede pedir un préstamo o un voto.

La **cercanía** responde a la segunda. Desde Cano, las distancias a Arce, Brito y Dávila son 1 y a Escala y Fuentealba son 2: suman 7, y su cercanía es $5/7 \approx 0{,}71$. Desde Arce, las distancias son 1, 1, 2, 3 y 3, suman 10, y su cercanía es 0,50. Es adecuada si lo que importa es el tiempo que tarda en llegar algo, por ejemplo la noticia de un embargo.

La **intermediación** responde a la tercera:

$$
C_B(v) = \sum_{\{s,t\},\, s,t \neq v} \frac{\sigma_{st}(v)}{\sigma_{st}},
$$

donde $\sigma_{st}$ es el número de caminos más cortos entre $s$ y $t$ y $\sigma_{st}(v)$ el número de ellos que pasan por $v$. Es adecuada si ocupar el paso permite cobrar, demorar o filtrar lo que circula.

La **centralidad de vector propio** responde a la cuarta, la de estar conectado con quienes están bien conectados: la importancia $c_i$ de un nodo es proporcional a la suma de las importancias de sus vecinos, $\lambda c_i = \sum_j a_{ij}c_j$, o en forma matricial $Ac = \lambda c$ (en álgebra lineal, $c$ se llama vector propio y $\lambda$ valor propio; no necesitas más que esa idea). Parece circular, porque mi importancia depende de la tuya y la tuya de la mía, y se resuelve por iteración: se parte de valores iguales, se aplica la matriz, se reescala y se repite hasta que los valores se estabilizan. Phillip Bonacich estudió esta familia y mostró un punto de gran interés histórico: en relaciones de negociación, estar conectado con actores **débiles**, que no tienen otras opciones, puede dar más poder que estar conectado con actores fuertes, y la medida puede parametrizarse para reflejar ambos casos (Bonacich, 1987).

Stephen Borgatti generalizó la advertencia: cada índice de centralidad contiene supuestos implícitos sobre cómo fluye aquello que fluye, si lo hace solo por caminos mínimos, si se copia o se traslada, si puede pasar dos veces por el mismo sitio. Aplicar intermediación a un rumor, que no viaja por rutas óptimas ni se agota al transmitirse, puede dar resultados sin sentido (Borgatti, 2005). Para el historiador, la regla operativa es escribir una frase del tipo «supongo que por estos vínculos circula X de la manera Y» antes de calcular nada.

### Variantes: personas, grupos y la dualidad

Muchas fuentes históricas no registran vínculos entre personas, sino **pertenencias**: quién integraba el directorio de un banco, quién firmó un acta, quién era socio de un club. Eso produce una matriz rectangular $B$, con personas en las filas y organizaciones en las columnas.

Ronald Breiger mostró que de esa matriz salen dos redes a la vez (Breiger, 1974). El producto $BB^{\top}$, donde $B^{\top}$ es la traspuesta (la misma tabla con filas y columnas intercambiadas), da una red entre personas en la que la entrada $(i,j)$ cuenta cuántas organizaciones comparten $i$ y $j$. El producto $B^{\top}B$ da una red entre organizaciones en la que cada entrada cuenta cuántos miembros comparten. Personas unidas por grupos y grupos unidos por personas son dos proyecciones del mismo dato.

La proyección es útil y engañosa. Un club con cuarenta socios genera 780 pares «vinculados», aunque la mayoría de esos señores no se dirigiera la palabra. Un solo registro de una organización grande puede dominar la densidad de toda la red. Las precauciones habituales son ponderar cada copertenencia por el inverso del tamaño de la organización, separar por tipo de organización y conservar siempre la matriz original.

Otra variante es la red **con varias capas**: matrimonio, crédito, compadrazgo y litigio entre las mismas familias. Sumar las capas en una sola matriz es rara vez defendible —un pleito y una boda no son dos unidades del mismo vínculo— y compararlas es casi siempre informativo. Que dos familias unidas por matrimonio aparezcan litigando diez años después es un hallazgo que la suma borraría.

Por último está el tiempo. Una matriz que acumula treinta años de matrimonios puede mostrar un camino entre dos familias formado por un vínculo de 1831 y otro de 1859, por el que nunca pudo circular nada. Cuando la hipótesis es sobre transmisión, el orden temporal de los vínculos forma parte del dato.

### Frontera: nodos ausentes, vínculos ausentes y fronteras

Toda red histórica es una muestra de una red mayor, seleccionada por la conservación documental y por las decisiones del investigador. Hay tres problemas distintos.

El primero es la **frontera**. Decidir que la red son «las seis familias de la élite» excluye por definición a la séptima, a los notarios, a los párrocos y a los mayordomos que pudieron ser los intermediarios efectivos. Toda medida de centralidad es relativa a esa decisión.

El segundo es el **vínculo no registrado**. Es el del caso de apertura, y es asimétrico entre tipos de fuente: un matrimonio en la catedral deja huella donde se busca; uno en una capilla de hacienda, donde no se buscó. Gueorgi Kossinets estudió de manera sistemática cómo distintas formas de dato faltante —límites de la red, falta de respuesta, topes en el número de contactos declarables— distorsionan estadísticas estructurales, y encontró que los efectos pueden ser grandes y de signo distinto según la medida (Kossinets, 2006).

El tercero es la **identidad de los nodos**. Decidir si el «José María Arce» de una partida de 1838 es el mismo que el «J. M. de Arce» de un contrato de 1851 es un problema de enlace de registros. Fundir dos homónimos crea un superconector inexistente; partir a una persona en dos rompe caminos reales. Como la intermediación premia a quien une partes de la red, **los errores de fusión de homónimos fabrican intermediarios**.

De los tres se sigue una práctica mínima. Cada vínculo lleva fuente y fecha. Se distingue entre ausencia verificada (se revisó la fuente pertinente y no está) y ausencia de registro (no se revisó o no se conserva), con la misma lógica de [C010](../B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md). Y toda afirmación basada en una medida de centralidad se acompaña de una prueba de sensibilidad: qué ocurre al añadir cada uno de los vínculos posibles que faltan y al quitar cada uno de los observados.

## 🧮 Ejemplo trabajado

![Dos versiones de la red de seis familias, con círculos de tamaño proporcional a la intermediación: con siete bodas Cano y Dávila valen 6; con una octava boda entre Arce y Fuentealba, Arce, Cano, Dávila y Fuentealba valen 2.](../../assets/diagramas/clases/C018-ejemplo.svg)

Calculemos a mano la intermediación en la red **ficticia** de Puerto Ejemplo, antes y después del expediente de la capilla. Abreviamos las familias por su inicial.

**Paso 1. Lista de vínculos inicial.** Siete aristas: A-B, A-C, B-C, C-D, D-E, D-F y E-F. Con seis nodos hay $6 \times 5/2 = 15$ pares posibles, de modo que la densidad es $7/15 \approx 0{,}47$.

**Paso 2. Caminos mínimos.** Los siete pares vinculados directamente no tienen nodos intermedios y no aportan intermediación a nadie. Quedan ocho pares, cada uno con un único camino mínimo.

| Par | Camino mínimo | Intermedios |
|---|---|---|
| A-D | A, C, D | C |
| B-D | B, C, D | C |
| A-E | A, C, D, E | C, D |
| A-F | A, C, D, F | C, D |
| B-E | B, C, D, E | C, D |
| B-F | B, C, D, F | C, D |
| C-E | C, D, E | D |
| C-F | C, D, F | D |

**Paso 3. Sumar.** Cano aparece como intermedio en seis pares y Dávila en otros seis. Las otras cuatro familias, en ninguno. Por tanto $C_B(C) = C_B(D) = 6$ y el resto tiene 0. Comprobación: la suma de intermediaciones debe igualar la suma, sobre todos los pares, del número de nodos intermedios de sus caminos mínimos (cuando el camino es único). La tabla tiene $1+1+2+2+2+2+1+1 = 12$ intermedios, y $6 + 6 = 12$.

**Paso 4. Identificar puentes.** Si se borra C-D, no queda camino alguno entre los dos triángulos: es un puente. Cualquier otra arista pertenece a un triángulo y tiene ruta alternativa. La red tiene exactamente un puente.

**Paso 5. Añadir el vínculo A-F.** Ahora hay ocho aristas y siete pares no vinculados directamente. Se recalculan sus caminos, y aparecen pares con dos caminos mínimos, cada uno de los cuales vale medio.

| Par | Caminos mínimos | Aporte |
|---|---|---|
| A-D | A, C, D y A, F, D | C: ½, F: ½ |
| A-E | A, F, E | F: 1 |
| B-D | B, C, D | C: 1 |
| B-E | B, A, F, E y B, C, D, E | A: ½, F: ½, C: ½, D: ½ |
| B-F | B, A, F | A: 1 |
| C-E | C, D, E | D: 1 |
| C-F | C, A, F y C, D, F | A: ½, D: ½ |

**Paso 6. Sumar de nuevo.** Arce: 2. Brito: 0. Cano: 2. Dávila: 2. Escala: 0. Fuentealba: 2. **Cano pasó de 6 a 2 y quedó empatada con otras tres familias**, incluida Arce, que antes tenía intermediación nula. La arista C-D dejó de ser puente.

**Paso 7. Qué se pudo ver antes.** La prueba de sensibilidad era calculable con los datos originales. Había $15 - 7 = 8$ vínculos posibles no observados. De ellos, todos los que cruzan entre un triángulo y el otro —A-D, A-E, A-F, B-D, B-E, B-F, C-E y C-F, es decir, **los ocho**— destruyen la condición de puente de C-D. La conclusión central dependía de que ni uno solo de esos ocho matrimonios hubiera ocurrido sin dejar rastro en la catedral. Formulada así, la tesista habría buscado en las parroquias rurales antes de escribir el capítulo.

**Paso 8. La frase que sobrevive.** «En los matrimonios registrados en la catedral entre 1830 y 1860, comerciantes y hacendados aparecen unidos principalmente a través de Cano y Dávila. Un solo matrimonio no registrado entre ambos grupos bastaría para eliminar esa posición de intermediación, por lo que el patrón debe contrastarse con otros libros parroquiales y con contratos de dote». Era verdadera antes del hallazgo y sigue siéndolo después.

## 💻 Práctica en código

El programa implementa desde cero, con la biblioteca estándar, las cuatro medidas sobre la red **ficticia**. La intermediación se calcula enumerando los caminos mínimos de cada par, un método transparente y suficiente para redes pequeñas; para miles de nodos se usan algoritmos más eficientes. Después ejecuta la prueba de sensibilidad completa: añade, uno por uno, cada vínculo no observado y registra la intermediación resultante de Cano.

```python
from itertools import combinations
from collections import deque

nodos = ["Arce", "Brito", "Cano", "Davila", "Escala", "Fuentealba"]
base = {("Arce","Brito"), ("Arce","Cano"), ("Brito","Cano"), ("Cano","Davila"),
        ("Davila","Escala"), ("Davila","Fuentealba"), ("Escala","Fuentealba")}

def vecinos(aristas):
    g = {n: set() for n in nodos}
    for a, b in aristas:
        g[a].add(b); g[b].add(a)
    return g

def caminos_minimos(g, s, t):
    cola, mejores, largo = deque([[s]]), [], None
    while cola:
        c = cola.popleft()
        if largo is not None and len(c) > largo:
            break
        if c[-1] == t:
            largo = len(c); mejores.append(c); continue
        for v in sorted(g[c[-1]]):
            if v not in c:
                cola.append(c + [v])
    return mejores

def medidas(aristas):
    g = vecinos(aristas)
    inter = {n: 0.0 for n in nodos}
    suma_dist = {n: 0 for n in nodos}
    for s, t in combinations(nodos, 2):
        cs = caminos_minimos(g, s, t)
        d = len(cs[0]) - 1
        suma_dist[s] += d; suma_dist[t] += d
        for c in cs:
            for v in c[1:-1]:
                inter[v] += 1 / len(cs)
    ev = {n: 1.0 for n in nodos}
    for _ in range(500):
        nuevo = {n: ev[n] + sum(ev[m] for m in g[n]) for n in nodos}
        tope = max(nuevo.values())
        ev = {n: x / tope for n, x in nuevo.items()}
    cerc = {n: (len(nodos) - 1) / suma_dist[n] for n in nodos}
    return g, cerc, inter, ev

for titulo, ar in (("Catedral", base), ("Con la capilla", base | {("Arce","Fuentealba")})):
    g, cerc, inter, ev = medidas(ar)
    print(f"\n{titulo}\n{'familia':11s} grado  cercania  intermed.  vector")
    for n in nodos:
        print(f"{n:11s} {len(g[n]):3d}    {cerc[n]:6.2f}   {inter[n]:6.1f}   {ev[n]:6.2f}")

print("\nIntermediacion de Cano al anadir cada vinculo no observado")
ausentes = [p for p in combinations(nodos, 2) if p not in base]
for p in ausentes:
    print(f"  + {p[0]}-{p[1]}: {medidas(base | {p})[2]['Cano']:4.1f}")
```

La primera tabla reproduce los cálculos a mano: grado 3 para Cano y Dávila, cercanía 0,71 para ambas e intermediación 6. Fíjate en que las cuatro medidas coinciden en señalar a esas dos familias, pero discrepan en la magnitud de su ventaja: en grado la diferencia con el resto es de un solo vínculo y en intermediación es la diferencia entre todo y nada.

La segunda tabla muestra la red tras el hallazgo: la intermediación se reparte en partes iguales entre cuatro familias. El bloque final es la prueba de sensibilidad. Recorre la lista y observa que la posición de Cano depende mucho de **cuál** sea el vínculo faltante: la mayoría la reduce a un tercio o a un cuarto de su valor, mientras que un vínculo que la involucre directamente con Escala o con Fuentealba la deja intacta, aunque también en esos casos C-D deja de ser un puente. Como extensión, haz la prueba inversa, eliminando cada vínculo observado, y maneja el caso en que la red se desconecta: el programa tal como está fallará con el puente, y decidir qué debe devolver la cercanía en ese caso es parte del ejercicio.

El vector propio se calcula sumando en cada iteración el valor propio anterior del nodo al de sus vecinos. Ese término adicional equivale a trabajar con $A + I$, que tiene los mismos vectores propios que $A$ y evita que la iteración oscile en ciertas redes.

## ⚖️ Qué sostiene la evidencia y qué no

La parte formal no se discute: las potencias de la matriz de adyacencia cuentan recorridos, las medidas descritas calculan lo que sus definiciones dicen y la eliminación de un puente desconecta la red.

También hay bastante firmeza en que las medidas estructurales son sensibles a datos faltantes y a cómo se defina la frontera de la red, con distorsiones que dependen del mecanismo de omisión (Kossinets, 2006). Para fuentes históricas, donde la omisión casi nunca es aleatoria, esta es la advertencia principal. Un paso más allá, las explicaciones históricas basadas en posición de red resultan convincentes cuando se apoyan en varios tipos de vínculo, en cronología y en evidencia cualitativa sobre cómo se usaban esos vínculos: el análisis de los Medici es persuasivo porque combina las tres cosas (Padgett y Ansell, 1993). La tesis de los vínculos débiles tiene un apoyo empírico amplio en contextos contemporáneos (Granovetter, 1973), pero trasladarla a sociedades con parentesco corporativo, donde un matrimonio puede ser a la vez un lazo fuerte y el único puente, requiere argumento propio.

Hay una discusión abierta sobre la dirección causal entre posición y resultado. Una lectura estructuralista sostiene que ocupar un lugar de intermediación genera poder. La réplica es que los actores que ya eran poderosos por otras razones atraen los vínculos que después los hacen parecer centrales, de modo que la centralidad sería en parte consecuencia. Con una red observada en un solo corte temporal, ambas historias producen el mismo dibujo; separarlas exige redes fechadas o variación externa en la formación de vínculos.

Lo que la evidencia no autoriza es identificar centralidad con poder: un nodo muy central puede estar sobrecargado de obligaciones, ser rehén de dos bandos o ser simplemente el mejor documentado. Bonacich muestra que incluso dentro del formalismo la relación entre estar bien conectado y tener poder de negociación puede invertirse (Bonacich, 1987). Tampoco autoriza a predecir colapsos por eliminación de nodos. Borrar a Cano de la matriz es una operación algebraica; cuando muere una matriarca, las familias reaccionan: conciertan otro matrimonio, buscan un socio, litigan o se apoyan en alguien que no figuraba en la red. La pregunta contrafactual sobre qué habría ocurrido sin un actor necesita un modelo de recomposición que la matriz estática no contiene.

## 🌎 Desde Chile y América Latina

La historia latinoamericana de las élites se ha contado durante décadas, con o sin álgebra, como una historia de redes familiares. Diana Balmori, Stuart Voss y Miles Wortman estudiaron la formación de redes de familias notables a lo largo de varias generaciones en distintos países de la región, con una secuencia característica que va del comercio y la tierra hacia la política y vuelve a entrelazarse por matrimonio (Balmori et al., 1984). Larissa Adler de Lomnitz y Marisol Pérez-Lizaur siguieron a una familia empresarial mexicana a lo largo de más de siglo y medio y mostraron que el parentesco funcionaba como infraestructura de crédito, información y empleo (Lomnitz y Pérez-Lizaur, 1987). Ambos libros son canteras de hipótesis de red contrastables.

Para Chile, la materia prima es abundante: libros parroquiales y después registro civil, escrituras notariales, conservadores de bienes raíces y de comercio, directorios de sociedades anónimas, nóminas parlamentarias. La abundancia tiene un sesgo definido. Están sobrerrepresentados quienes firmaban contratos, se casaban por la Iglesia en parroquias urbanas y dejaban testamento. Una red de la élite santiaguina del siglo XIX se puede reconstruir con cierto detalle; la red de crédito entre inquilinos de una hacienda o entre familias de un lof mapuche deja otras huellas, o ninguna escrita. Comparar la «densidad» de ambas a partir del archivo mediría sobre todo el archivo.

Hay además dos dificultades técnicas muy locales. La primera es onomástica: con dos apellidos, partículas variables, repetición sistemática de nombres de pila dentro de una familia y homonimia frecuente, el enlace de registros exige reglas escritas y revisión manual, y es el lugar donde se fabrican intermediarios inexistentes. La segunda es el compadrazgo, un vínculo de enorme peso social en gran parte de la región, que une a personas de posición muy desigual y que está registrado en las partidas de bautismo como padrinazgo. Codificarlo como capa separada del matrimonio puede cambiar por completo qué parece conectado con qué.

## 🛠️ Taller y ejercicios

**Taller: de la fuente a la matriz.** Elige una fuente pública con vínculos entre al menos ocho actores: firmantes de actas fundacionales, socios de una compañía, coautores de un periódico, embajadas entre ciudades en una crónica. Produce: (1) una regla de codificación de media página que otra persona pueda aplicar; (2) la lista de aristas con fuente por arista; (3) la matriz y el cálculo de grado e intermediación; (4) la frase sobre qué se supone que circula; (5) la prueba de sensibilidad con los tres vínculos faltantes más plausibles. Si lo haces solo, vuelve a codificar la fuente unos días después aplicando únicamente tu regla y compara las dos matrices: cada celda que cambió te indica una ambigüedad de la regla. Si lo haces con otras personas, intercambien regla y fuente y discutan cada celda en desacuerdo.

**Ejercicio 1 (básico).** En una red dirigida ficticia de préstamos, Arce presta a Brito y a Cano, Brito presta a Cano y Cano no presta a nadie. Escribe la matriz con el orden A, B, C y calcula grados de entrada y de salida.

<details>
<summary>Solución</summary>

Con $a_{ij} = 1$ si $i$ presta a $j$, las filas son (0, 1, 1), (0, 0, 1) y (0, 0, 0). Los grados de salida, sumas por fila, son 2, 1 y 0. Los de entrada, sumas por columna, son 0, 1 y 2. La suma de salidas es igual a la de entradas, 3, porque cada préstamo sale de alguien y llega a alguien. La matriz no es simétrica. Si se la simetrizara se perdería la distinción entre acreedor y deudor.

</details>

**Ejercicio 2 (básico-intermedio).** Calcula $A^2$ para la matriz del ejercicio 1 e interpreta la única entrada distinta de cero.

<details>
<summary>Solución</summary>

$(A^2)_{AC} = a_{AA}a_{AC} + a_{AB}a_{BC} + a_{AC}a_{CC} = 0 + 1 + 0 = 1$, y todas las demás entradas son 0. Hay un recorrido dirigido de dos pasos: Arce presta a Brito y Brito presta a Cano. Si la hipótesis es sobre contagio de quiebras, esta entrada registra una exposición indirecta: un incumplimiento de Cano puede impedir a Brito pagarle a Arce.

</details>

**Ejercicio 3 (intermedio).** Cinco puertos ficticios están unidos por rutas sin dirección en forma de estrella: P1 con P2, P3, P4 y P5. Calcula grado, cercanía e intermediación de P1 y de P2. Luego añade las rutas P2-P3 y P4-P5 y recalcula la intermediación de P1.

<details>
<summary>Solución</summary>

En la estrella, P1 tiene grado 4, cercanía $4/4 = 1$ e intermediación 6, porque los seis pares de puertos periféricos pasan por él. P2 tiene grado 1, cercanía $4/7 \approx 0{,}57$ e intermediación 0. Al añadir P2-P3 y P4-P5, esos dos pares quedan conectados directamente y dejan de necesitar a P1; los otros cuatro pares (P2-P4, P2-P5, P3-P4, P3-P5) siguen teniendo como único camino mínimo el que pasa por P1. Su intermediación baja de 6 a 4 sin que haya perdido ningún vínculo propio.

</details>

**Ejercicio 4 (intermedio-avanzado).** Tres personas ficticias pertenecen a tres sociedades: Ana al banco y al club, Blas al club y a la compañía de vapores, Celia a la compañía de vapores. Escribe la matriz de afiliación $B$, calcula $BB^{\top}$ e interpreta. ¿Qué afirmación sobre Ana y Blas autoriza el resultado y cuál no?

<details>
<summary>Solución</summary>

Con columnas banco, club y vapores, las filas de $B$ son (1, 1, 0), (0, 1, 1) y (0, 0, 1). El producto $BB^{\top}$ tiene filas (2, 1, 0), (1, 2, 1) y (0, 1, 1). La diagonal cuenta a cuántas sociedades pertenece cada persona. Fuera de ella, Ana y Blas comparten una sociedad (el club), Blas y Celia comparten una (los vapores) y Ana y Celia ninguna. Autoriza a decir que Ana y Blas tuvieron una ocasión institucional de contacto. No autoriza a decir que se conocieran, que confiaran uno en el otro ni siquiera que su pertenencia al club fuera simultánea, salvo que las fechas lo muestren.

</details>

**Ejercicio 5 (avanzado).** Demuestra que en una red formada por dos grupos completamente conectados por dentro, de tamaños $p$ y $q$, unidos por un único puente entre los nodos $u$ (del primero) y $v$ (del segundo), la intermediación de $u$ es $(p-1)q$. Verifica con el caso de Puerto Ejemplo y discute qué ocurre con esta cifra cuando crecen los grupos.

<details>
<summary>Solución</summary>

Los pares dentro de un mismo grupo están vinculados directamente y no usan intermediarios. Todo camino entre un nodo del primer grupo y uno del segundo pasa por el puente. Para que $u$ sea intermedio, el extremo de su lado debe ser distinto de $u$, lo que deja $p - 1$ opciones, y el otro extremo puede ser cualquiera de los $q$ nodos del segundo grupo, incluido $v$. En cada caso el camino mínimo es único, de modo que $C_B(u) = (p-1)q$. Con $p = q = 3$ da 6, como en el ejemplo. Con dos grupos de 30 familias daría 870: la intermediación de quien ocupa un puente crece aproximadamente con el producto de los tamaños, y por eso un solo vínculo mal codificado en una red grande puede fabricar al actor más central de todo el estudio.

</details>

## ⚠️ Errores frecuentes

**Elegir la centralidad por disponibilidad.** Calcular todas las que ofrece un programa y escribir sobre la que da el resultado más vistoso es ajustar la medida a la conclusión. Primero se dice qué circula, después se calcula.

**Leer el dibujo en lugar de la matriz.** Los programas que dibujan redes colocan los nodos por comodidad visual. Que un nodo aparezca en el centro de la figura no es un resultado.

**Sumar vínculos heterogéneos.** Una arista que puede significar matrimonio, pleito o mención en una carta no significa nada. Cada tipo va en su propia capa.

**Ignorar el tiempo.** Al acumular vínculos de varias décadas aparecen caminos por los que nada pudo viajar, porque el primer tramo se había extinguido antes de que existiera el segundo.

**Tratar la falta de registro como falta de vínculo.** Es el error del caso de apertura. Cada celda con cero debería poder responder a la pregunta: ¿se buscó?

**Comparar centralidades brutas entre redes de distinto tamaño.** Una intermediación de 6 es la máxima en la red de seis familias e insignificante en una de doscientas. Para comparar hay que normalizar, por ejemplo por el número de pares posibles que no incluyen al nodo, y recordar que ni así se corrigen diferencias de cobertura.

## ✅ Autoevaluación y rúbrica

Cuéntale la historia de la tesista a alguien en menos de un minuto y luego responde por escrito, sin releer:

1. ¿Qué cuenta la entrada $(i,j)$ de $A^2$ y por qué?
2. Da una pregunta histórica para la que el grado sea la medida adecuada y otra para la que lo sea la intermediación.
3. ¿Por qué la fusión errónea de dos homónimos tiende a fabricar intermediarios?
4. ¿Qué se pierde al proyectar una matriz de afiliación en una red entre personas?
5. ¿Qué señal, calculable antes del hallazgo, indicaba que la conclusión de la tesista era frágil?
6. Reescribe la frase «la muerte de la matriarca Cano rompió el puente que sostenía la ciudad» de modo que sea defendible con la red de la catedral.

Para valorar el producto del taller puedes usar esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Regla de codificación | 25 % | Vínculo sin definir | Otra persona puede aplicarla | El desacuerdo entre codificaciones se mide y se explica |
| Trazabilidad | 20 % | Aristas sin fuente | Fuente por arista | Distingue ausencia verificada de no buscada |
| Cálculo | 20 % | Errores en caminos | Grado e intermediación correctos | Verificados a mano y por programa |
| Elección de medida | 15 % | Sin justificación | Declara qué circula | Discute por qué otra medida sería inadecuada |
| Sensibilidad y redacción | 20 % | Conclusión sin prueba | Tres vínculos alternativos | La frase final sobrevive a las tres alternativas |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una red son nodos (personas, familias, puertos) unidos por vínculos.
> - La misma red se puede escribir como una tabla cuadrada, llamada matriz de adyacencia.
> - La distancia es la cantidad de pasos del camino más corto.
> - Hay varias formas de ser central, y la correcta depende de qué circula.
> - No se suman vínculos de distinta naturaleza, como un matrimonio y un pleito.
>
> **Si te quedas con una sola idea:** a veces lo que explica una historia está en cómo están conectados los actores, más que en cómo es cada uno.
>
> 💡 **Tip:** Dibuja a mano una red de seis personas que conozcas y prueba cada concepto ahí antes de mirar la versión con matrices.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Balmori, D., Voss, S. F., Wortman, M. (1984). *Notable Family Networks in Latin America*. University of Chicago Press. — Redes familiares de élite en perspectiva comparada. Leer la introducción y un caso nacional buscando hipótesis formalizables.
- Bonacich, P. (1987). *Power and Centrality: A Family of Measures*. American Journal of Sociology. — Por qué estar conectado con débiles puede dar poder. Leer los ejemplos de redes pequeñas antes que las fórmulas.
- Borgatti, S. P. (2005). *Centrality and network flow*. Social Networks. — Qué supone cada medida sobre lo que circula. Leer la tipología de flujos con un problema histórico propio en mente.
- Breiger, R. L. (1974). *The Duality of Persons and Groups*. Social Forces. — Origen del tratamiento matricial de pertenencias. Leer el ejemplo y rehacer a mano los dos productos.
- Freeman, L. C. (1978). *Centrality in social networks conceptual clarification*. Social Networks. — La clasificación clásica de grado, cercanía e intermediación. Leer preguntando qué intuición corresponde a cada índice.
- Granovetter, M. S. (1973). *The Strength of Weak Ties*. American Journal of Sociology. — Argumento sobre puentes y vínculos débiles. Leer la primera mitad, con la pregunta de qué fuentes históricas registran lazos débiles.
- Kossinets, G. (2006). *Effects of missing data in social networks*. Social Networks. — Análisis sistemático de la distorsión por datos faltantes. Leer la tipología de omisiones antes que los resultados.
- Lomnitz, L. A., Pérez-Lizaur, M. (1987). *A Mexican Elite Family, 1820-1980: Kinship, Class, and Culture*. Princeton University Press. — El parentesco como infraestructura económica. Leer los capítulos sobre empresa preguntando qué capas de vínculo aparecen.
- Newman, M. E. J. (2010). *Networks: An Introduction*. Oxford University Press. — Manual de referencia para la matemática. Consultar los capítulos sobre matrices y medidas cuando haga falta una definición precisa.
- Padgett, J. F., Ansell, C. K. (1993). *Robust Action and the Rise of the Medici, 1400-1434*. American Journal of Sociology. — El caso histórico clásico. Leer primero la descripción de tipos de vínculo y fuentes.
- Wasserman, S., Faust, K. (1994). *Social Network Analysis: Methods and Applications*. Cambridge University Press. — Manual clásico del campo. Los capítulos sobre centralidad y afiliaciones amplían esta clase.
- Wetherell, C. (1998). *Historical Social Network Analysis*. International Review of Social History. — Puente entre el método y la historia social. Leer la discusión sobre fronteras de la red y fuentes.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C017 · Desigualdad y concentración](../B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md) | [Bloque B03](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C075 · Leyes de potencia, colas pesadas y escalamiento →](../B03-matematicas-para-sistemas-sociales/C075-leyes-de-potencia-colas-pesadas-y-escalamiento.md) |

🧪 **Práctica del bloque B03:** [Laboratorio](../../labs/B03.md) · [Notebook](../../notebooks/B03.md) · [Evaluación](../../evaluacion/B03.md)
