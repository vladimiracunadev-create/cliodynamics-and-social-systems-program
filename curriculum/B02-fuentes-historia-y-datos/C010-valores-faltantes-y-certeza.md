<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C009 · Paneles sociedad-tiempo](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C011 · Territorios, mapas y fronteras →](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
<!-- /nav -->

# C010 · Valores faltantes y certeza

> **Bloque:** [B02 · Fuentes, historia y datos](README.md) · **Nivel:** Inicial · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — la teoría estadística de datos faltantes está establecida desde hace décadas; lo discutible en cada aplicación histórica es qué supuesto sobre el mecanismo resulta creíble.

![Mapa de la clase C010](../../assets/diagramas/clases/C010.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué hacer con las casillas vacías, que en historia son lo normal. La clase propone no inventar ni paralizarse: mirar qué falta, pensar por qué falta y ver cuánto se puede concluir antes de suponer nada.
>
> **Piénsalo así.** Preguntas en la oficina quién está contento con su sueldo y la mitad no contesta. Si justo callan los más enojados, el promedio de los que respondieron te va a pintar una oficina feliz que no existe.
>
> **Al terminar vas a poder** elegir y defender qué hacer con los datos que faltan, y mostrar cuánto depende tu conclusión de esa elección.
<!-- /intro -->

## 🏛️ Caso de apertura

Una historiadora trabaja con un corregimiento andino **ficticio** de doce repartimientos. Tiene el conteo de tributarios de todos ellos hacia 1575, porque la tasa de ese momento está completa. Quiere estimar qué fracción de la base tributaria se había perdido hacia 1610. Para esa segunda fecha encuentra revisitas de ocho repartimientos. En esos ocho, la caída media fue del 20 %.

Su primer borrador dice: «hacia 1610 los repartimientos del corregimiento habían perdido en promedio un 20 % de sus tributarios». Antes de enviarlo, ordena los doce por altitud y nota algo: las cuatro revisitas que faltan corresponden a los cuatro repartimientos más altos y más alejados de la cabecera. Entonces se le ocurren, en diez minutos, cuatro historias sobre esas ausencias.

Primera: un legajo se perdió en un traslado de archivo, y le tocó a esos cuatro como le pudo tocar a otros. Segunda: los visitadores llegaban menos a la puna porque el viaje era caro, con independencia de cómo le fuera a la población allí. Tercera: los visitadores no fueron porque ya no quedaba a quién cobrar, de modo que la ausencia de revisita es consecuencia de una caída muy grande. Cuarta: no fueron porque allí la población había crecido con gente huida de otros lados, que las autoridades locales tenían buenas razones para no mostrar.

Con la primera historia, el 20 % es una estimación razonable. Con la segunda, es razonable siempre que se ajuste por altitud o distancia y que a igual altitud la caída fuera parecida. Con la tercera, el 20 % subestima la pérdida, quizá gravemente. Con la cuarta, la sobrestima. Los ocho documentos conservados son idénticos en los cuatro mundos. **Ninguna operación realizada sobre ellos puede decir en cuál de los cuatro estamos.**

Ese es el problema central de la clase. No se disuelve con un algoritmo mejor. Se trabaja combinando conocimiento sobre cómo se produjeron los documentos (por qué se hacía una revisita, quién la pedía, quién la pagaba) con herramientas que muestran cuánto depende la conclusión de cada historia. Los estudios sobre forasteros en el Cuzco colonial, por ejemplo, dan motivos para tomar en serio la cuarta posibilidad en algunas regiones (Wightman, 1990), y la historia demográfica general de la región da motivos para tomar en serio la tercera (Cook, 1981).

## 🎯 Propósito

Quédate un momento con lo desconcertante del caso: la historiadora hizo bien su cuenta, los ocho documentos son buenos y, sin embargo, el 20 % puede ser correcto, quedarse muy corto o pasarse de largo. Todo depende de por qué faltan los otros cuatro papeles. En historia esto no es un accidente ocasional. La celda vacía es lo normal, así que o aprendes a trabajar con ella o no trabajas.

Hay dos malas salidas. Una es rellenar para que el programa corra, con ceros, con promedios o con lo que haga la función por defecto, y entonces has inventado datos, a veces sin enterarte. La otra es paralizarte y declarar que nada puede saberse. Esta clase te enseña una tercera. Primero miras qué falta y escribes por qué podría faltar. Después calculas qué puedes afirmar sin suponer nada sobre los ausentes. Luego agregas supuestos de a uno, con su argumento, y miras cuánto se estrecha la respuesta con cada uno. Verás que un supuesto modesto, como «ninguno de esos pueblos creció», puede bastar para decir algo firme.

La segunda mitad del título, *certeza*, trata de lo que hay entre la celda vacía y la celda exacta. «1.200 tributarios contados casa por casa» y «unos mil indios, según el cura» son dos datos, pero no se saben igual de bien. Vas a aprender a guardar esa diferencia en la tabla, para que nadie promedie después un conteo con un rumor.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** mecanismos de faltantes completamente al azar (MCAR), al azar (MAR) y no al azar (MNAR), y ejemplificar cada uno con fuentes coloniales.
2. **Explicar** por qué la distinción entre MAR y MNAR no puede resolverse solo con los datos observados.
3. **Calcular** cotas sin supuestos para una proporción y para una media de una variable acotada.
4. **Comparar** eliminación de casos, imputación simple, imputación múltiple y análisis de sensibilidad, indicando qué supone cada procedimiento.
5. **Demostrar con una simulación** en Python el sesgo de la media de casos completos bajo distintos mecanismos.
6. **Diseñar** un esquema de codificación de certeza que separe valor, intervalo, estado y tipo de evidencia.
7. **Aplicar** un análisis de punto de quiebre: cuánto tendrían que diferir los casos no observados para revertir una conclusión.

**Prerrequisitos:** [C007](../B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md), [C008](../B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md) y [C009](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md). Se usan proporciones, medias ponderadas y la noción intuitiva de probabilidad condicional. La estadística inferencial formal llega en [B04](../B04-estadistica-y-causalidad/README.md).

## 🧩 Conceptos clave

**MCAR, faltante completamente al azar.** Las siglas vienen del inglés *missing completely at random*, y es el caso bondadoso: que falte un dato no tiene relación con nada. Imagina que se te cae café sobre tres páginas cualesquiera de un libro de cuentas. Lo que te queda es una muestra al azar de lo que había, así que pierdes precisión pero no te engañas. En cuanto lo que falta son sobre todo los pueblos lejanos, ya no estás aquí, por muy fortuito que haya parecido cada viaje cancelado.

**MAR, faltante al azar.** El nombre confunde, porque aquí la ausencia sí tiene un patrón. Lo que ocurre es que el patrón se explica por algo que tú ves. Supón que los visitadores subían menos a la puna porque era caro, sin importar cómo le fuera a la gente. Faltan más pueblos altos, pero entre dos pueblos a la misma altura, que uno tenga revisita y el otro no es cuestión de suerte, y eso permite corregir comparando por altura. Si, a igual altura, se visitaban menos los que se habían vaciado, la corrección ya no alcanza.

**MNAR, faltante no al azar.** Es el caso difícil: el dato falta por culpa de su propio valor. «No hicieron revisita porque ya no quedaba a quién cobrar.» Los pueblos que más cayeron son justo los que no tienen cifra de caída. Para sostener que estás en esta situación tienes que poder contar el proceso, el camino por el que un valor alto o bajo produjo su ausencia. Que un tema sea delicado no basta por sí solo.

**Identificación parcial.** Es responder con un rango en lugar de con un número. Si de diez amigos ocho te dijeron que van a tu cumpleaños y dos no contestaron, no sabes cuántos irán, pero sabes que entre 8 y 10. Con datos históricos se hace igual: rellenas los huecos con lo peor y con lo mejor que podría haber sido y reportas ambos extremos. No hay que confundir ese rango con un intervalo de confianza, que mide cuánto podría variar el resultado por azar de muestreo y no dice nada sobre por qué faltan los que faltan.

**Imputación múltiple.** *Imputar* es rellenar una celda vacía con un valor estimado. Si la rellenas una vez y sigues adelante, el programa tratará tu invento como si lo hubieras leído en el archivo. La versión múltiple rellena muchas veces, con valores plausibles distintos, hace el análisis con cada tabla y junta los resultados. Lo que cambia de una tabla a otra es información: es la parte de la respuesta que depende de lo que no viste, y entra en el error que se reporta.

**Código de certeza.** Es una columna que viaja al lado del dato y dice cómo se sabe. Sus valores salen de una lista cerrada: observado directamente, estimado con intervalo, inferido de otra cosa, desconocido, no aplicable. Así, el 1.213 de una visita casa por casa y el «más de mil» de un cura dejan de parecer lo mismo. Una columna «calidad» del 1 al 5 puesta a ojo parece hacer ese trabajo y no lo hace, porque otra persona no puede saber por qué pusiste un 3.

## 📖 Desarrollo

### Origen intelectual: modelar la ausencia

Durante buena parte del siglo XX los datos faltantes se trataron como una molestia administrativa. El cambio conceptual decisivo fue formular la ausencia misma como una variable aleatoria, con su propia distribución. Donald Rubin lo hizo en un artículo de 1976, donde estableció bajo qué condiciones es legítimo ignorar el proceso que produce los faltantes al hacer inferencia (Rubin, 1976). La tipología MCAR, MAR y MNAR se consolidó en esa tradición y se expone de manera sistemática en el tratado de Roderick Little y el propio Rubin (Little y Rubin, 2019).

Esa idea se puede escribir en una línea, y antes de verla conviene saber leer un símbolo: $P(A\mid B)$ significa «la probabilidad de $A$ sabiendo $B$», por ejemplo, la probabilidad de que un pueblo tenga revisita sabiendo que está en la puna. Ahora sí. Sea $Y$ la variable de interés, $X$ lo que se observa siempre y $R$ un indicador que vale 1 si $Y$ está observada. Entonces:

$$
\text{MCAR: } P(R=1\mid X,Y)=P(R=1),\qquad \text{MAR: } P(R=1\mid X,Y)=P(R=1\mid X).
$$

Traducidas: MCAR dice que saber la altura del pueblo ($X$) y cuánto cayó ($Y$) no te ayuda en nada a adivinar si tiene revisita; MAR dice que, una vez que sabes la altura, enterarte además de cuánto cayó no te ayudaría. MNAR es el caso en que ninguna de las dos igualdades se cumple. La notación deja ver por qué el problema es duro: la condición MAR habla de la dependencia entre $R$ e $Y$, y los valores de $Y$ con $R=0$ son justamente los que no tenemos. Con los datos observados se puede refutar MCAR, mostrando que $R$ se asocia con $X$. No se puede confirmar MAR.

Casi en paralelo se desarrolló otra tradición, asociada en economía a Charles Manski, que invierte el orden habitual: primero preguntar qué se sabe sin supuestos sobre los faltantes, y después qué añade cada supuesto (Manski, 2003). Esta clase usa ambas. La primera aporta el vocabulario del mecanismo; la segunda, la disciplina de las cotas.

### Mecanismo: de dónde salen los vacíos en un archivo colonial

Antes de elegir un método conviene hacer un inventario de causas. Para series tributarias andinas, al menos seis procesos producen celdas vacías, y cada uno sugiere un mecanismo distinto.

Que **no se haya producido** el documento, porque nadie ordenó una revisita: depende de la política fiscal, que puede responder al valor mismo de la población. Que se produjera y **no se conserve**: puede aproximarse a MCAR en un incendio, pero no cuando ciertos archivos locales tenían peores condiciones que los centrales. Que se conserve y **no esté catalogado o editado**: depende de intereses historiográficos, que han privilegiado unas regiones. Que esté editado y **la variable no figure**, porque el formato no la pedía: depende del tipo documental y de la fecha. Que figure y sea **ilegible**: más cercano a MCAR, con excepciones como los márgenes, donde suelen ir los totales. Y que la categoría **no fuera aplicable**: preguntar por tributarios en mita minera en un repartimiento exento no produce un faltante, produce un «no aplicable», que jamás debe imputarse.

```mermaid
flowchart TD
    A[Celda sin valor] --> B{"¿La categoría aplica?"}
    B -->|No| C[No aplicable, no imputar]
    B -->|Sí| D{"¿Se produjo un registro?"}
    D -->|No| E{"¿La decisión dependió del valor?"}
    E -->|Plausiblemente sí| F[Tratar como MNAR]
    E -->|Plausiblemente no| G[MAR condicional a covariables]
    D -->|Sí| H{"¿Se conserva y es legible?"}
    H -->|No, por causa ajena al contenido| I["Aproximadamente MCAR"]
    H -->|No, por causa ligada al contenido| F
    F --> J["Cotas y análisis de punto de quiebre"]
    G --> K["Ponderación o imputación múltiple, más sensibilidad"]
    I --> L["Casos completos, con pérdida de precisión"]
```

El árbol no decide por nadie: cada rombo se responde con conocimiento histórico. Su utilidad es obligar a escribir esas respuestas.

### Medición: diagnosticar antes de tratar

El diagnóstico tiene tres tablas mínimas. La primera es la **tasa de ausencia por variable**, que dice cuánto falta. La segunda es la **tasa de ausencia por unidad y por periodo**, que suele revelar que lo que falta está concentrado: regiones enteras, décadas enteras. La tercera es la **comparación de covariables entre casos con y sin dato**: altitud, distancia a la cabecera, tamaño inicial, presencia de mita. Si los casos sin revisita eran ya más pequeños en 1575, MCAR queda descartado y hay una pista sobre la dirección del problema.

A esas tres conviene añadir un recuento que rara vez se hace: **cuántas filas sobreviven a la intersección de las variables del modelo**. Con cinco variables, cada una observada en el 80 % de los casos y con ausencias independientes, los casos completos son $0{,}8^5\approx 33\,\%$. Es posible que un análisis anunciado sobre trescientas unidades se haya estimado sobre cien, sin que nadie lo haya decidido.

### Variantes: cuatro familias de tratamiento

El **análisis de casos completos** descarta toda fila con algún vacío. Para estimar una media es insesgado (es decir, no se equivoca sistemáticamente hacia un lado) bajo MCAR, y en general sesgado bajo MAR o MNAR. Su virtud es la transparencia, siempre que se reporte quiénes quedaron fuera.

La **imputación simple** rellena cada vacío con un valor: la media, el valor anterior, la predicción de un modelo. Es la familia más peligrosa por lo natural que parece. Rellenar con la media comprime la varianza: si a cuatro pueblos les pones a todos 20 %, la región parecerá mucho más homogénea de lo que era. Arrastrar el último valor inventa estabilidad. Rellenar con cero afirma ausencia del fenómeno, operación cuyas consecuencias en datos de Seshat documentaron Beheim y coautores (Beheim et al., 2021) y que se estudia en [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md). En todos los casos, los intervalos calculados después fingen una certeza que no existe.

La **imputación múltiple** corrige ese último defecto al generar varios rellenos plausibles y propagar su dispersión; el procedimiento y sus reglas de combinación se deben a Rubin (Rubin, 1987), y Stef van Buuren ofrece una exposición aplicada (van Buuren, 2018). Para paneles hay desarrollos que aprovechan la estructura temporal y permiten incorporar información previa de especialistas sobre celdas concretas (Honaker y King, 2010). Su supuesto de trabajo habitual es MAR. Bajo MNAR produce respuestas sesgadas con intervalos de aspecto respetable. Cercana a ella está la **ponderación por probabilidad inversa**, que no rellena: da más peso a los casos observados que se parecen a los ausentes, bajo el mismo supuesto.

La cuarta familia es el **análisis de sensibilidad**, que incluye cotas, escenarios y puntos de quiebre. No entrega un número único, entrega la relación entre supuestos y conclusiones. En historia suele ser la familia principal, con las otras tres como casos particulares dentro de ella.

### Certeza: entre el vacío y el dato exacto

El mismo razonamiento se extiende a lo observado imperfectamente. Proponemos cuatro columnas para toda variable cuantitativa histórica: `valor_min`, `valor_max`, `estado` y `evidencia`. Un conteo casa por casa de 1.213 tributarios tiene mínimo y máximo iguales, estado `observado` y evidencia `visita`. Un «más de mil indios» escrito por un cura tiene mínimo 1.000, máximo abierto o acotado con un argumento, estado `intervalo` y evidencia `relacion`. Un vacío tiene ambos extremos abiertos y estado `desconocido`.

La ventaja es que el faltante deja de ser una categoría aparte: es el caso límite de un intervalo muy ancho, y la misma aritmética de cotas sirve para todo. Hay además una señal de calidad que puede leerse en los propios números. Cuando las edades declaradas en un padrón se amontonan en múltiplos de diez, o los conteos terminan en cero con una frecuencia muy superior al 10 % esperable, estamos ante redondeo o estimación presentada como conteo. Ese amontonamiento es un diagnóstico barato que puede alimentar la columna `estado`.

### Frontera: MNAR profundo y silencios estructurales

Hay situaciones en las que ni siquiera se conoce la lista de unidades que debería tener fila. Un panel construido a partir de repartimientos registrados no contiene celdas vacías para las comunidades que nunca fueron repartidas. Esas poblaciones faltan sin dejar un `NA`. Michel-Rolph Trouillot llamó la atención sobre cómo el silencio puede introducirse ya en el momento de producir las fuentes, antes de que exista archivo alguno (Trouillot, 1995), y ese es el caso que la teoría estándar de datos faltantes cubre peor, porque presupone una matriz con filas conocidas.

Dos herramientas ayudan parcialmente. La primera es la captura y recaptura: si dos registros independientes enumeran pueblos de una región, el solapamiento entre ambos permite estimar cuántos no aparecen en ninguno, bajo supuestos de independencia y de igual probabilidad de registro que en archivos coloniales son frágiles. Es el truco con que se cuentan peces en una laguna: marcas algunos, los sueltas, vuelves a pescar y miras qué fracción viene marcada; si es poca, es que hay muchos peces que no has visto. La segunda es traer evidencia de otra naturaleza, como la arqueológica, cuyos faltantes obedecen a procesos distintos; [C074](../B02-fuentes-historia-y-datos/C074-proxies-arqueologicos-y-paleodemograficos.md) se dedica a ella. Cuando ninguna es aplicable, lo correcto es redefinir la población objetivo: las conclusiones se predican de la población registrada, y se dice así en el resumen.

## 🧮 Ejemplo trabajado

![Ejemplo trabajado de C010](../../assets/diagramas/clases/C010-ejemplo.svg)

Volvemos al corregimiento **ficticio** de doce repartimientos. Para simplificar, todos tenían el mismo número de tributarios en 1575, de manera que la caída del corregimiento es la media simple de las caídas. Definimos $y_i$ como la fracción perdida por el repartimiento $i$ entre 1575 y 1610. En los ocho revisitados:

$$
0{,}08,\ 0{,}12,\ 0{,}15,\ 0{,}18,\ 0{,}21,\ 0{,}24,\ 0{,}28,\ 0{,}34.
$$

**Paso 1. Casos completos.** La suma es 1,60 y la media observada $\bar{y}_{obs}=0{,}20$. Esta es la cifra del primer borrador, válida para el corregimiento solo bajo MCAR.

**Paso 2. Cotas sin supuestos sobre el mecanismo.** Necesitamos el rango admisible de $y$. Admitamos que un repartimiento pudo perder entre el 100 % de sus tributarios ($y=1$) y ganar un 50 % por inmigración ($y=-0{,}5$). Con 4 de 12 ausentes, la media verdadera es $\bar{y}=(1{,}60+\sum_{aus} y_i)/12$, y sus extremos son

$$
\bar{y}_{min}=\frac{1{,}60+4\cdot(-0{,}5)}{12}\approx -0{,}033,\qquad \bar{y}_{max}=\frac{1{,}60+4\cdot 1}{12}\approx 0{,}467.
$$

Sin supuestos, la caída del corregimiento está entre $-3{,}3\,\%$ y $46{,}7\,\%$. Ni siquiera el signo está identificado.

**Paso 3. Añadir un supuesto histórico.** Supongamos que la documentación parroquial y la historia regional permiten argumentar que ninguno de los cuatro repartimientos de puna creció en el periodo, es decir, $y_i\ge 0$. El intervalo pasa a

$$
\left[\frac{1{,}60}{12};\ \frac{5{,}60}{12}\right]\approx[13{,}3\,\%;\ 46{,}7\,\%].
$$

Un solo supuesto, escrito y discutible, establece que hubo caída y que fue de al menos un 13 %.

**Paso 4. Añadir otro.** Supongamos además que ninguno perdió más del 60 %, porque un diezmo de la década de 1610 muestra producción campesina en los cuatro. Entonces la suma de ausentes está entre 0 y 2,40 y la media en $[13{,}3\,\%;\ 33{,}3\,\%]$.

**Paso 5. Punto de quiebre.** Un colega sostiene que la caída del corregimiento superó el 25 %. ¿Qué tendría que haber ocurrido en los cuatro ausentes para que tenga razón? Se necesita

$$
\frac{1{,}60+4m}{12}>0{,}25\ \Longrightarrow\ m>0{,}35,
$$

donde $m$ es la caída media en los ausentes. Es decir, los cuatro repartimientos de puna deberían haber perdido en promedio más del 35 %, por encima del máximo observado entre los ocho revisitados (34 %). La pregunta abstracta se convirtió en una pregunta de archivo: ¿hay razones para creer que la puna perdió más que el peor de los repartimientos documentados?

**Paso 6. Redactar.** «La caída media observada en los ocho repartimientos con revisita es del 20 %. Para el corregimiento completo, y suponiendo que los cuatro sin revisita no crecieron ni perdieron más del 60 %, la caída está entre el 13 % y el 33 %. Superar el 25 % requiere una pérdida media en los ausentes mayor que la máxima observada». Esa redacción separa lo observado, lo supuesto y lo que decidiría la disputa.

## 💻 Práctica en código

El programa crea una población sintética de repartimientos en la que conocemos la caída verdadera de cada uno y la altitud. Luego borra revisitas con tres mecanismos, ajustados para que falte aproximadamente un tercio en todos, y compara tres estimadores: casos completos, ajuste por estrato de altitud (que es correcto bajo MAR) y cotas con caída acotada entre 0 y 1.

```python
import random

def poblacion(rng, n=300):
    casos = []
    for _ in range(n):
        alto = rng.random() < 0.5
        y = min(0.95, max(0.0, rng.gauss(0.34 if alto else 0.18, 0.12)))
        casos.append((alto, y))
    return casos

def observado(rng, alto, y, mecanismo):
    if mecanismo == "MCAR":
        p = 0.33
    elif mecanismo == "MAR":
        p = 0.55 if alto else 0.11
    else:
        p = min(0.95, 1.25 * y)
    return rng.random() > p

def estimar(casos, visto):
    obs = [c for c, v in zip(casos, visto) if v]
    completos = sum(y for _, y in obs) / len(obs)
    ajustado = 0.0
    for estrato in (False, True):
        peso = sum(a == estrato for a, _ in casos) / len(casos)
        ys = [y for a, y in obs if a == estrato]
        ajustado += peso * sum(ys) / len(ys)
    suma, falta = sum(y for _, y in obs), len(casos) - len(obs)
    return completos, ajustado, suma / len(casos), (suma + falta) / len(casos)

rng = random.Random(10)
R = 600
print(f"{'mecanismo':<9} {'faltan':>7} {'sesgo completos':>16} {'sesgo ajustado':>15} {'cotas':>16} {'contienen':>10}")
for mec in ("MCAR", "MAR", "MNAR"):
    f = sc = sa = lo = hi = ok = 0.0
    for _ in range(R):
        casos = poblacion(rng)
        visto = [observado(rng, a, y, mec) for a, y in casos]
        verdad = sum(y for _, y in casos) / len(casos)
        c, a, b0, b1 = estimar(casos, visto)
        f += 1 - sum(visto) / len(casos)
        sc += c - verdad
        sa += a - verdad
        lo += b0
        hi += b1
        ok += b0 <= verdad <= b1
    print(f"{mec:<9} {100*f/R:6.1f}% {100*sc/R:+15.1f} {100*sa/R:+15.1f}"
          f"   [{100*lo/R:4.1f}, {100*hi/R:4.1f}] {100*ok/R:8.0f}%")
```

Lee la tabla por filas. Bajo MCAR, ambos estimadores tienen sesgo prácticamente nulo: perder un tercio de las revisitas cuesta precisión y nada más. Bajo MAR, la media de casos completos subestima la caída en varios puntos porcentuales, porque faltan sobre todo los repartimientos altos, que cayeron más, mientras que el ajuste por altitud devuelve el sesgo a cerca de cero. Bajo MNAR, ambos subestiman: faltan los repartimientos que más perdieron *dentro de cada estrato*, y ajustar por altitud corrige solo la parte que la altitud explica.

La última columna es la contrapartida. Las cotas contienen la caída verdadera en el 100 % de las réplicas y bajo los tres mecanismos, al precio de ser anchas. Un buen ejercicio de extensión es añadir el supuesto «ningún ausente perdió más del 70 %», recalcular el extremo superior y comprobar en cuántas réplicas deja de contener la verdad: así se ve, en un entorno controlado, qué riesgo se asume a cambio de un intervalo más estrecho.

## ⚖️ Qué sostiene la evidencia y qué no

Hay una parte que es teorema. Que un método para datos faltantes funcione o falle depende de por qué faltan, y con los datos que tienes no puedes comprobar que estés en el caso MAR, porque para comprobarlo necesitarías ver justamente los valores ausentes. Esto está establecido desde el trabajo de Rubin y no depende de gustos metodológicos.

También hay consenso amplio sobre rellenar una vez y seguir como si nada: hace que los resultados parezcan más precisos de lo que son. Las revisiones metodológicas en psicología y ciencias sociales llevan décadas desaconsejándolo como procedimiento principal y recomendando métodos que arrastran la incertidumbre hasta el final (Schafer y Graham, 2002).

De ahí no se sigue que la imputación múltiple resuelva cualquier caso. Suele mejorar respecto de borrar filas cuando tienes otras variables que predicen bien tanto quién falta como cuánto valdría lo que falta. Piensa ahora en doce repartimientos y dos columnas pobres: el modelo tendría tan poco de dónde agarrarse que la mayor parte de lo que «encontraría» serían sus propios supuestos.

Lo que se discute de verdad es cuánto puede rellenar un especialista con su conocimiento. A favor: una historiadora que lleva veinte años en esa región sabe cosas, y tirar esa información sería absurdo. En contra: lo que ella sabe pudo formarse con la misma hipótesis que se quiere poner a prueba, y entonces los datos terminan confirmando lo que ya se creía. Hay un arreglo parcial, que es registrar esos juicios antes del análisis, con autor y razones, y mostrar los resultados con ellos y sin ellos.

Y conviene cuidarse de tres atajos. No existe un porcentaje de faltantes que por sí solo vuelva aceptable o inaceptable un análisis: un 5 % concentrado en los casos decisivos puede dar vuelta una conclusión, y un 40 % perdido completamente al azar puede no mover un promedio. Tampoco es cierto que con muchos huecos no se pueda decir nada, porque en el ejemplo trabajado faltaba un tercio y aun así se llegó a algo útil. Y entregar cotas no te libra de defender tus supuestos: un intervalo vale lo que valgan el rango admisible y los argumentos con que lo cerraste.

## 🌎 Desde Chile y América Latina

La historia estadística latinoamericana ofrece ejemplos de casi todos los mecanismos. En Chile, los censos del siglo XIX tienen omisiones reconocidas por sus propios organizadores, desiguales entre zonas urbanas y rurales y mucho mayores en territorios sin control estatal efectivo. Tratar la población mapuche anterior a la ocupación de la Araucanía como una celda imputable a partir de tasas de provincias centrales sería suponer MAR donde el mecanismo de ausencia es, precisamente, la falta de soberanía sobre quienes no fueron contados.

Los registros de víctimas de la violencia estatal de la segunda mitad del siglo XX plantean la versión más grave. En Chile, la Comisión Nacional de Verdad y Reconciliación y la Comisión Nacional sobre Prisión Política y Tortura trabajaron con casos presentados o documentados; en el Perú, la Comisión de la Verdad y Reconciliación recurrió a métodos de estimación con listas múltiples para aproximar el total de muertos del conflicto interno, y esa estimación ha sido objeto de debate técnico. La probabilidad de que una víctima figure en un registro depende de si quedaron familiares para denunciar, de la distancia a una oficina, de la lengua y del miedo. Es MNAR con consecuencias morales: llamar «no hubo» a «no fue registrado» reproduce el silencio. [C102](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md) retoma el conteo de muertes en conflictos.

De estos casos sale una regla de redacción para cualquier trabajo sobre la región: nunca escribir un cero donde la fuente tiene un silencio, nunca presentar un total registrado como total ocurrido y, cuando se publique un intervalo, explicar en lenguaje corriente qué personas o lugares viven dentro de la diferencia entre sus dos extremos.

## 🛠️ Taller y ejercicios

**Taller: el protocolo de faltantes.** Arma una tabla ficticia de veinte pueblos con cuatro columnas (tributarios en 1575, tributarios en 1610, altitud, presencia de mita), completa. Guarda una copia y, en la otra, borra un tercio de los valores de 1610 con un mecanismo que tú elijas y dejes anotado. Trabaja sobre la tabla con huecos, como si no conocieras la otra, y produce: (1) las tres tablas de diagnóstico de la clase; (2) una lista de al menos tres historias sobre el mecanismo, cada una con la dirección de sesgo que implica; (3) la caída media bajo casos completos, bajo cotas sin supuestos y bajo dos supuestos históricos elegidos y justificados por ti; (4) un punto de quiebre para la afirmación «la mita duplicó la caída»; (5) un párrafo de resultados de no más de 120 palabras que un historiador sin formación estadística pueda leer. Al final abre la tabla completa y escribe qué parte de tus conclusiones resistió y qué parte no. Si lo haces con otras personas, intercambien tablas con huecos sin decirse el mecanismo: es bastante más difícil, y más parecido a la realidad.

**Ejercicio 1 (básico).** Clasifica: (a) se borró por error una fila de cada diez al digitalizar, escogidas por su posición en la hoja, que era alfabética por nombre de escribano; (b) faltan precios del maíz para pueblos sin mercado, y la presencia de mercado está registrada; (c) no hay conteo de cosecha en los años en que la cosecha fue tan mala que se suspendió el diezmo.

<details>
<summary>Solución</summary>

(a) Aproximadamente MCAR, siempre que el nombre del escribano no se relacione con región o periodo; conviene comprobarlo, porque un escribano puede haber trabajado una sola provincia. (b) MAR condicional a la presencia de mercado, con la salvedad de que en un pueblo sin mercado el precio puede ser «no aplicable», en cuyo caso no debe imputarse. (c) MNAR: el valor bajo produce su propia ausencia. Los promedios de casos completos sobrestimarán la cosecha.

</details>

**Ejercicio 2 (básico-intermedio).** De 40 pueblos, 25 tienen información sobre si pagaron tributo en plata y 15 no. Entre los 25 informados, 20 pagaron en plata. Calcula la proporción de casos completos y las cotas sin supuestos para los 40.

<details>
<summary>Solución</summary>

Casos completos: $20/25=80\,\%$. Cota inferior, con ninguno de los 15 pagando en plata: $20/40=50\,\%$. Cota superior, con los 15 pagando: $35/40=87{,}5\,\%$. El ancho del intervalo, 37,5 puntos, es exactamente la proporción de faltantes, como ocurre siempre con una variable binaria sin supuestos adicionales.

</details>

**Ejercicio 3 (intermedio).** Cinco variables se observan cada una en el 85 % de 400 unidades, con ausencias independientes entre variables. ¿Cuántos casos completos esperas? Si además las ausencias de tres de ellas ocurren siempre juntas, por depender de un mismo documento, ¿cuántos?

<details>
<summary>Solución</summary>

Con independencia: $400\cdot 0{,}85^5\approx 400\cdot 0{,}444\approx 177$. Si tres variables faltan siempre juntas, cuentan como un solo evento de ausencia y hay tres eventos independientes: $400\cdot 0{,}85^3\approx 246$. La estructura conjunta de los faltantes importa tanto como sus tasas marginales, y por eso conviene tabular patrones y no solo columnas.

</details>

**Ejercicio 4 (intermedio-avanzado).** En el ejemplo trabajado, supón que aparece la revisita de uno de los cuatro repartimientos de puna, con una caída del 40 %. Recalcula la media observada y el intervalo bajo los supuestos del paso 4 para los tres ausentes restantes. ¿Qué pasa con el punto de quiebre para el 25 %?

<details>
<summary>Solución</summary>

La suma observada pasa a 2,00 sobre nueve casos, con media $22{,}2\,\%$. Con tres ausentes entre 0 y 0,60, la media del corregimiento queda en $[2{,}00/12;\ 3{,}80/12]\approx[16{,}7\,\%;\ 31{,}7\,\%]$: el intervalo se estrecha de 20 a 15 puntos. Para superar el 25 % se requiere $2{,}00+3m>3{,}00$, es decir, $m>33{,}3\,\%$. Ese valor ya no excede lo observado, puesto que hay un caso con 40 %. Un solo documento convirtió una afirmación poco plausible en una afirmación abierta.

</details>

**Ejercicio 5 (avanzado).** Dos listas independientes de pueblos de una región contienen 60 y 50 nombres, y 40 nombres aparecen en ambas. Estima el total de pueblos con el estimador de Lincoln-Petersen, $\hat{N}=n_1n_2/m$, y discute la dirección del sesgo si los pueblos grandes tienen mayor probabilidad de figurar en ambas listas.

<details>
<summary>Solución</summary>

$\hat{N}=60\cdot 50/40=75$. Las listas contienen $60+50-40=70$ pueblos distintos, de modo que se estiman unos cinco que no aparecen en ninguna. Si la probabilidad de captura es heterogénea, con pueblos grandes muy visibles para ambas listas y pueblos pequeños poco visibles para ambas, el solapamiento $m$ se infla respecto de lo que daría la independencia y $\hat{N}$ subestima el total. En archivos coloniales esta es la situación probable, por lo que 75 debe leerse, con suerte, como una estimación a la baja.

</details>

## ⚠️ Errores frecuentes

**Codificar el vacío como cero.** Es probablemente el error más destructivo, porque convierte «no sé cuántos tributarios había» en «no había tributarios». Ese pueblo entrará en tu promedio como un colapso total. Un control barato es contar cuántos ceros hay antes y después de cada paso de limpieza y preguntar si aparecieron nuevos.

**Usar centinelas numéricos.** Un *centinela* es un número raro que se escribe para marcar «falta», como `-99` o `9999`. Funciona hasta que alguien calcula una media y obtiene pueblos con tributarios negativos, o peor, una media que parece plausible. La ausencia se guarda como nulo, y la razón de la ausencia en su propia columna.

**Imputar lo no aplicable.** Si un repartimiento estaba exento de mita, la pregunta «¿cuántos mitayos enviaba?» no tiene una respuesta desconocida: no tiene respuesta. Si el programa le rellena 140, le acabas de inventar una institución a ese pueblo.

**Creer que un test valida MAR.** Puedes probar que la ausencia se asocia con la altitud. Pero que no encuentres asociación con lo que mediste no dice que no dependa de lo que no mediste, que es precisamente el valor que falta.

**Elegir el tratamiento después de ver los resultados.** Pruebas cinco maneras de rellenar, cuatro no dan nada y una confirma tu hipótesis. Si publicas esa sola, lo que encontraste es la manera de rellenar. Decide el tratamiento principal antes y muestra todos los demás.

**Reportar cotas sin interpretarlas.** Entregar $[-3\,\%;\ 47\,\%]$ y detenerse es dejar al lector solo. La frase que falta es la útil: qué supuesto, o qué legajo concreto que se pueda ir a buscar, estrecharía más ese intervalo.

## ✅ Autoevaluación y rúbrica

Ponte en el lugar de la historiadora del corregimiento, el día en que alguien le pregunta en un congreso «¿y los cuatro que faltan?». Ensaya por escrito cómo saldrías de estas preguntas:

1. Escribe las condiciones MCAR y MAR en notación de probabilidad y tradúcelas a una frase sobre revisitas.
2. ¿Por qué no es posible confirmar MAR con los datos observados?
3. ¿Qué determina el ancho de las cotas sin supuestos para una proporción?
4. ¿Qué diferencia hay entre imputación simple y múltiple en lo que respecta a los errores estándar?
5. ¿Qué es un análisis de punto de quiebre y por qué es especialmente útil para dialogar con historiadores?
6. Da un ejemplo de unidad que falta sin dejar una celda vacía y propón cómo declararla.

El protocolo de faltantes del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Diagnóstico | 20 % | Solo tasa global | Tres tablas completas | Identifica patrones conjuntos de ausencia |
| Historias de mecanismo | 25 % | Una sola, sin dirección | Tres, con dirección de sesgo | Cada una ligada a evidencia sobre la producción del documento |
| Cotas y supuestos | 25 % | Un solo número imputado | Cotas con dos supuestos | Atribuye a cada supuesto su aporte al estrechamiento |
| Punto de quiebre | 15 % | Ausente | Bien calculado | Traducido a una búsqueda de archivo concreta |
| Redacción | 15 % | Mezcla observado y supuesto | Los separa | Comprensible sin vocabulario estadístico |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una casilla vacía no es un cero.
> - Importa más por qué falta un dato que cuántos faltan.
> - Puede faltar por azar, por algo que sí observas o por el propio valor que falta.
> - A lo que no aplica no se le inventa un número.
> - Conviene calcular primero entre qué mínimo y qué máximo podría estar la respuesta.
>
> **Si te quedas con una sola idea:** lo que falta casi nunca falta por casualidad, y rellenarlo es siempre suponer algo.
>
> 💡 **Tip:** Las siglas MCAR y MAR asustan más de lo que valen. Tradúcelas cada vez a la pregunta: ¿por qué no tengo este dato?
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Rubin, D. B. (1976). *Inference and missing data*. Biometrika. — Artículo fundacional sobre el mecanismo de ausencia. Leer la introducción y los ejemplos, preguntando qué significa poder ignorar un proceso.
- Little, R. J. A., Rubin, D. B. (2019). *Statistical Analysis with Missing Data*. Wiley. — Tratado de referencia. Leer el primer capítulo para la tipología; el resto puede esperar a [B04](../B04-estadistica-y-causalidad/README.md).
- Rubin, D. B. (1987). *Multiple Imputation for Nonresponse in Surveys*. Wiley. — Fuente del procedimiento y de sus reglas de combinación. Consultar la exposición inicial con la pregunta de qué añade la varianza entre imputaciones.
- van Buuren, S. (2018). *Flexible Imputation of Missing Data*. CRC Press. — Guía aplicada y accesible. Leer los dos primeros capítulos y el tratamiento de análisis de sensibilidad.
- Manski, C. F. (2003). *Partial Identification of Probability Distributions*. Springer. — Fundamento de las cotas. Leer el capítulo inicial sobre resultados faltantes y rehacer sus desigualdades con repartimientos.
- Schafer, J. L., Graham, J. W. (2002). *Missing data: our view of the state of the art*. Psychological Methods. — Revisión comparativa de procedimientos. Útil como mapa antes de elegir método.
- Honaker, J., King, G. (2010). *What to do about missing values in time-series cross-section data*. American Journal of Political Science. — Imputación para paneles con información previa. Leer preguntando cómo entraría el juicio de un historiador.
- Beheim, B., Atkinson, Q. D., Bulbulia, J., et al. (2021). *Treatment of missing data determined conclusions regarding moralizing gods*. Nature. — Caso cliodinámico en el que la recodificación decide el resultado. Leer antes de [C116](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md).
- Trouillot, M.-R. (1995). *Silencing the Past: Power and the Production of History*. Beacon Press. — Para las ausencias que no dejan celda. Leer el primer capítulo con la pregunta de qué filas faltan en tu panel.
- Cook, N. D. (1981). *Demographic Collapse: Indian Peru, 1520–1620*. Cambridge University Press. — Contexto para evaluar la historia de la caída en lugares sin revisita. Leer las discusiones regionales sobre cobertura.
- Wightman, A. M. (1990). *Indigenous Migration and Social Change: The Forasteros of Cuzco, 1570–1720*. Duke University Press. — Contexto para evaluar la historia alternativa de población oculta o desplazada. Leer los capítulos sobre registro de forasteros.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C009 · Paneles sociedad-tiempo](../B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md) | [Bloque B02](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C011 · Territorios, mapas y fronteras →](../B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md) |

🧪 **Práctica del bloque B02:** [Laboratorio](../../labs/B02.md) · [Notebook](../../notebooks/B02.md) · [Evaluación](../../evaluacion/B02.md)
