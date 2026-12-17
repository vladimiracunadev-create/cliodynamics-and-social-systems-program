<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C100 · Escritura, información y complejidad social](../B13-evolucion-cultural-y-seleccion-multinivel/C100-escritura-informacion-y-complejidad-social.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C102 · Medir la guerra: bases de datos y conteo de muertes →](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
<!-- /nav -->

# C101 · Normas, confianza y colapso de la cooperación

> **Bloque:** [B13 · Evolución cultural y selección multinivel](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — la cooperación condicional y su deterioro sin sanción están bien documentados en experimentos, y los modelos de umbral son sólidos como lógica; su extensión a quiebres de cooperación en sociedades enteras es menos segura.

![Paisaje con dos valles: en uno casi todos pagan y en el otro casi nadie, separados por una loma](../../assets/diagramas/clases/C101.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De cómo se deshace la cooperación, a veces de golpe. Mucha gente cumple mientras cree que los demás también cumplen. Si eso es así, las expectativas importan tanto como los valores, y la misma sociedad puede quedarse en una situación buena o en una mala con las mismas personas.
>
> **Piénsalo así.** Piensa en la cocina compartida de una oficina. Mientras está limpia, casi todos lavan su taza. Cuando aparecen tres tazas sucias, aparecen diez. Nadie cambió de opinión sobre la limpieza: cambió lo que cada uno espera de los demás.
>
> **Al terminar vas a poder** explicar la cooperación condicional, por qué puede haber más de un equilibrio y por qué quitar la causa de un deterioro no siempre lo revierte.
<!-- /intro -->

## 🏛️ Caso de apertura

Pagar el pasaje en un bus urbano es un problema de cooperación casi puro. El servicio se financia en parte con lo que pagan los usuarios. Cada usuario individual que deja de pagar no altera perceptiblemente el servicio y ahorra dinero. La fiscalización es cara e intermitente. Si el razonamiento de cada uno fuera solo ese, nadie pagaría. Durante mucho tiempo y en muchas ciudades, la gran mayoría paga.

En Santiago de Chile, la evasión en los buses del sistema de transporte público ha sido alta y muy variable desde la implementación de Transantiago en 2007. Las mediciones del Directorio de Transporte Público Metropolitano han registrado durante años tasas del orden de un cuarto de los pasajeros o más (por ejemplo, [23,7 % a fines de 2017](https://www.t13.cl/noticia/nacional/la-evasion-del-transantiago-baja-109-puntos-2017-y-se-ubica-237), [32,7 % a fines de 2019](https://www.pauta.cl/actualidad/2020/02/27/ministerio-transportes-evasion-transantiago-32-7-por-ciento-estallido-18-o.html) y [44 % en el segundo semestre de 2022](https://www.emol.com/noticias/Nacional/2023/03/28/1090543/evasion-buses-llego-al-44.html)), con fluctuaciones considerables: a fines de 2016 había llegado a 34,6 %, antes del estallido social de octubre de 2019 y de la pandemia. En octubre de 2019, además, las evasiones colectivas del pasaje del Metro protagonizadas por estudiantes secundarios, tras un alza de tarifa, fueron el preludio de una de las crisis políticas más profundas de la historia reciente del país.

El episodio admite al menos cuatro lecturas. **Incentivos:** subió el precio o bajó la probabilidad efectiva de sanción, y más personas encontraron conveniente no pagar. **Preferencias:** cambió lo que la gente considera justo, y pagar por un servicio percibido como malo o por un orden percibido como abusivo dejó de parecer obligatorio. **Expectativas:** ver a otros evadir sin consecuencias cambió lo que cada persona cree que hacen y esperan los demás, sin que cambiaran mucho sus valores. **Coordinación política:** la evasión colectiva dejó de ser ahorro y pasó a ser un acto de protesta, cuyo valor aumenta precisamente cuando lo hacen muchos.

Cada lectura recomienda políticas distintas: fiscalizar, mejorar el servicio o la tarifa, restaurar la visibilidad del cumplimiento, o negociar. Un analista que no pueda separarlas elegirá según su temperamento. La clase construye las herramientas para hacerlo mejor, y conecta con la pregunta del bloque por su reverso: si millones de personas cooperan en parte porque creen que las demás lo harán, **la cooperación a gran escala es también una creencia a gran escala**.

## 🎯 Propósito

Cuatro lecturas de la misma evasión, y cada una manda a hacer algo diferente: fiscalizar, bajar la tarifa, hacer visible que la gente paga o sentarse a negociar. Equivocarse de lectura sale caro. Por eso la última clase del bloque le da la vuelta a la pregunta. Hasta aquí vimos cómo la cooperación a gran escala podría llegar a existir; ahora veremos **cómo puede dejar de existir, y por qué a veces lo hace de golpe después de años de parecer firme**.

La pieza central es simple: mucha gente cumple mientras cree que suficientes otros cumplen. Con esa sola condición, una sociedad puede tener dos estados estables, uno en el que casi todos pagan y otro en el que casi nadie lo hace, habitados por personas muy parecidas. Lo calcularás con cuatro tipos de pasajeros y verás algo que cuesta creer hasta que se hace la cuenta: se pueden revertir por completo los golpes que iniciaron la caída y que la evasión se quede arriba.

Con eso en la mano podrás tomar un episodio real (una corrida, un canal de riego abandonado, una ola de no pago) y preguntar si cambiaron las **preferencias**, los **incentivos** o las **expectativas**, qué se vería en cada caso, y si «se perdió la confianza» está explicando algo o solo le puso nombre al resultado. Es también el cierre del caso que te acompañó en todo B13 y la puerta hacia la guerra, la revolución y el colapso de [B14](../B14-guerra-revolucion-y-colapso/README.md).

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Distinguir** entre regularidad de conducta, norma descriptiva, norma social en el sentido de Bicchieri y regla legal.
2. **Interpretar** la evidencia de juegos de bienes públicos con y sin castigo, incluido el castigo antisocial.
3. **Resolver** un modelo de umbral de Granovetter y localizar sus equilibrios.
4. **Simular** cascadas y mostrar que distribuciones casi idénticas de umbrales pueden producir resultados opuestos.
5. **Aplicar** los principios de diseño de Ostrom al diagnóstico de una institución de uso común.
6. **Detectar** circularidad en explicaciones por pérdida de confianza o de capital social.
7. **Redactar** un diagnóstico de un episodio latinoamericano separando preferencias, incentivos y expectativas.

**Prerrequisitos:** legitimidad, confianza y cohesión ([C038](../B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md)), teoría de juegos y cooperación ([C057](../B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md)), no linealidad y bifurcación ([C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md)) y las clases [C095](../B13-evolucion-cultural-y-seleccion-multinivel/C095-herencia-cultural-y-modelos-de-transmision.md) y [C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md) de este bloque.

## 🧩 Conceptos clave

**Norma social.** Es una regla de conducta que una persona sigue con una condición: que crea que suficientes otros también la siguen y que crea que esperan que ella la siga, con posibilidad de sanción si no lo hace. Así la define Cristina Bicchieri (2006). Para saber si algo es una norma y no solo una costumbre, se miden por separado qué cree la persona que hace la gente (expectativas empíricas) y qué cree que la gente espera de ella (expectativas normativas), y se comprueba que su conducta cambia cuando se manipulan esas creencias. Que todos usen paraguas cuando llueve es una regularidad, no una norma: nadie condiciona su paraguas a lo que hagan los demás.

**Cooperación condicional.** Es la disposición a contribuir más a un bien común cuanto más contribuyen los otros: «si tú pones, yo pongo». En un experimento se detecta pidiendo a cada persona cuánto pondría para cada posible contribución media del resto; si la respuesta crece al subir la media, es condicional. Quien dona lo mismo hagan lo que hagan los demás es un cooperador incondicional, y justamente por eso no transmite el deterioro: no se contagia de los otros.

**Castigo altruista y castigo antisocial.** Son dos caras de sancionar a otros a costa propia. El castigo altruista castiga, pagando un costo y sin ganar nada material, a quien contribuye poco al bien común. El antisocial castiga a quien contribuye igual o más que uno, como un vecino que hostiga a quien organiza la limpieza del canal. Para clasificar cada acto se compara la contribución del castigador con la del castigado. Una multa impuesta por un funcionario pagado para eso no es castigo altruista, porque nadie paga un costo personal por ponerla.

**Umbral de participación.** Es cuántos otros (en número o en proporción) tienen que haber adoptado una conducta para que una persona determinada la adopte. Cada quien tiene el suyo: algunos se sumarían a un disturbio al ver a tres personas, otros solo si ya hay mil. Se describe a toda la población por la distribución de sus umbrales, siguiendo a Granovetter (1978). Si cada persona decidiera solo según el precio, sin mirar a nadie, no habría umbrales sociales y el agregado respondería gradualmente en vez de saltar.

**Confianza generalizada.** Es la expectativa de que personas desconocidas no se aprovecharán de uno cuando tengan la ocasión. Se observa en conductas como entregar algo valioso a un desconocido cuando perderlo sería costoso, y también con preguntas de encuesta, que tienen problemas conocidos. No hay que confundirla con cumplir un contrato porque existe un juez eficaz y barato: eso es compatible con muy poca confianza en la contraparte.

## 📖 Desarrollo

### Origen intelectual: de la tragedia a los comunes gobernados

La formulación que dominó durante décadas es la de Garrett Hardin: un recurso de acceso común será sobreexplotado, porque cada usuario captura el beneficio de añadir un animal al pastizal y comparte con todos el costo (Hardin, 1968). De ahí se derivaban dos salidas, privatizar o someter a una autoridad externa.

Elinor Ostrom cambió la pregunta. Reunió casos de pastos, bosques, pesquerías y sistemas de riego gobernados por sus usuarios, algunos durante siglos, y también casos de fracaso, y preguntó qué distinguía a unos de otros. De esa comparación salieron sus principios de diseño: límites claros del recurso y de la membresía, correspondencia entre reglas y condiciones locales, participación de los afectados en modificarlas, monitoreo por personas responsables ante los usuarios, sanciones graduadas, mecanismos baratos de resolución de conflictos, reconocimiento externo del derecho a organizarse y, para sistemas grandes, organización en capas anidadas (Ostrom, 1990).

En paralelo, la ciencia política había planteado una versión histórica y regional del problema. Robert Putnam argumentó que las diferencias de desempeño entre gobiernos regionales italianos se explicaban por tradiciones de asociación y confianza de larga duración, lo que puso en circulación el concepto de capital social (Putnam, 1993). Su tesis ha recibido críticas importantes, entre ellas la de leer hacia atrás, desde el resultado, qué tradiciones contaban como cívicas. Esa crítica reaparecerá más abajo como problema general.

### Mecanismo I: cooperación condicional y erosión

El juego de bienes públicos es el instrumento básico. Un grupo pequeño de personas recibe una dotación; cada una decide cuánto poner en un fondo común; el fondo se multiplica por un factor mayor que uno y menor que el tamaño del grupo y se reparte por igual. Contribuir todo maximiza el total y no contribuir maximiza el pago propio.

El resultado típico, repetido en muchos laboratorios, es que las contribuciones empiezan en un nivel intermedio y **decaen con la repetición**. Fehr y Gächter mostraron que, cuando se permite a los participantes castigar a otros pagando un costo, lo hacen y la cooperación se sostiene en niveles altos, incluso cuando los grupos se recomponen de modo que castigar no trae beneficio futuro claro (Fehr y Gächter, 2000).

¿Por qué el decaimiento sin castigo? Una explicación elegante combina dos hechos. Fischbacher, Gächter y Fehr midieron la función de contribución condicional de los participantes y encontraron que aproximadamente la mitad eran cooperadores condicionales y alrededor de un tercio, polizones (Fischbacher, Gächter y Fehr, 2001). Si los condicionales ajustan hacia la contribución media pero con un sesgo a la baja, y los polizones bajan la media, **cada ronda revela menos cooperación de la esperada y la siguiente responde a esa revelación**. No hace falta que nadie cambie de carácter. El deterioro es un proceso de actualización de expectativas.

### Mecanismo II: umbrales y cascadas

Mark Granovetter dio a la intuición su forma más económica. Supón que cada persona participa en una conducta colectiva (un disturbio, en su ejemplo clásico) cuando el número de participantes alcanza su umbral personal. Ordena a la población por umbrales y pregunta dónde se detiene la cadena (Granovetter, 1978).

Si $F(x)$ es la proporción de personas cuyo umbral es menor o igual que $x$, y $r_t$ la proporción que participa en el periodo $t$, la dinámica es

$$
r_{t+1}=F(r_t),
$$

y los equilibrios son los puntos fijos $r=F(r)$, esto es, los niveles de participación que, una vez alcanzados, ya no cambian. Un equilibrio es estable (el sistema vuelve a él si se lo perturba un poco) si $F$ cruza la diagonal con pendiente menor que uno, e inestable (cualquier empujón lo aleja) si la cruza con pendiente mayor que uno. Con una $F$ en forma de S puede haber tres: uno bajo estable, uno intermedio inestable y uno alto estable.

De ahí salen tres consecuencias que la historia social conoce bien. La primera: **el agregado no revela las preferencias**; dos poblaciones con distribuciones de umbrales casi idénticas pueden terminar una en calma y otra en rebelión. La segunda: cambios pequeños y graduales pueden eliminar el equilibrio bajo y producir un salto, que es la bifurcación de pliegue, el punto en que un equilibrio estable desaparece de golpe, estudiada en [C052](../B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md). La tercera: **histéresis**, que significa que el sistema «recuerda» el camino recorrido: revertir la causa que provocó el salto no devuelve al sistema a su estado anterior.

```mermaid
flowchart TD
    A["Choque: precio, escándalo o sanción fallida"] --> B["Algunas personas de umbral bajo incumplen"]
    B --> C["Otros observan el incumplimiento"]
    C --> D{"¿Se cruza el equilibrio inestable?"}
    D -->|No| E["Retorno al cumplimiento alto"]
    D -->|Sí| F["Cascada de incumplimiento"]
    F --> G["La sanción se diluye entre más infractores"]
    G --> H["Baja el costo esperado de incumplir"]
    H --> F
    F --> I["Histéresis: quitar el choque no basta"]
```

El lazo entre `G` y `H` merece atención. Con capacidad de fiscalización fija, la probabilidad de ser sancionado cae cuando aumenta el número de infractores. Es un segundo mecanismo de refuerzo, de incentivos, que opera junto al de expectativas y que produce una curva parecida.

### Mecanismo III: el castigo no es siempre cooperativo

Sería cómodo concluir que la solución es permitir sancionar. Herrmann, Thöni y Gächter repitieron el juego con castigo en dieciséis poblaciones de participantes de distintos países y encontraron algo menos cómodo: en algunas era frecuente el **castigo antisocial**, dirigido contra quienes contribuían mucho, y donde eso ocurría la posibilidad de castigar no elevaba la cooperación o la perjudicaba. La prevalencia del castigo antisocial se asociaba con normas cívicas débiles y con un estado de derecho débil (Herrmann, Thöni y Gächter, 2008).

El resultado tiene una lectura institucional inmediata. Una capacidad de sanción es un recurso que puede usarse contra los cumplidores: el funcionario honesto hostigado, el vecino que denuncia y sufre represalias, el dirigente que organiza la limpieza del canal y es amenazado. La pregunta deja de ser cuánta sanción hay y pasa a ser **quién la controla y ante quién responde**, que es uno de los principios de Ostrom.

Hay un matiz adicional. Los incentivos externos pueden desplazar motivaciones cooperativas. Cárdenas, Stranlund y Willis realizaron experimentos de extracción de un recurso común con habitantes de zonas rurales de Colombia y encontraron que una regulación externa con fiscalización imperfecta podía empeorar la conducta, en comparación con la posibilidad de comunicarse cara a cara, volviendo a los participantes más orientados a su interés propio (Cárdenas, Stranlund y Willis, 2000). Una política que informa a todos de que la relación es ahora de policía e infractor puede destruir la norma que pretendía apoyar.

### Medición: qué se puede observar

La cooperación deja mejores huellas que la confianza. Tasas de evasión, mora, asistencia a faenas, contribuciones voluntarias, devolución de préstamos grupales y abandono de cargos son conductas fechables. La confianza se mide habitualmente con encuestas, cuya pregunta estándar mezcla creencias sobre otros, disposición a asumir riesgos y radio de personas en que piensa quien responde. Para la historia, las encuestas sencillamente no existen antes del siglo XX y hay que recurrir a indicadores indirectos: tasas de interés en préstamos sin garantía, uso de fianzas, litigiosidad, extensión del crédito a desconocidos.

La cautela transcultural es indispensable. El proyecto de Henrich y colaboradores con juegos económicos en quince sociedades de pequeña escala mostró una variación en la conducta mucho mayor que la observada entre poblaciones universitarias, asociada con la importancia de la cooperación en la producción y con la integración al mercado (Henrich et al., 2001). Los parámetros de un laboratorio no son constantes humanas.

Hay además un problema de circularidad. «La cooperación colapsó porque se perdió la confianza» suele ser una paráfrasis: la pérdida de confianza se infiere del colapso. La explicación adquiere contenido cuando las expectativas se miden antes del desenlace, o cuando se identifica un choque que cambió lo que la gente sabía sobre los demás sin cambiar sus costos y beneficios materiales.

### Variantes, rivales y frontera

La posición rival más fuerte viene de dos lados. Desde la economía institucional se puede sostener que la llamada cooperación condicional es, fuera del laboratorio, interés propio bajo interacción repetida, reputación y sanción esperada, y que hablar de normas añade poco. Desde la propia economía experimental, Guala ha argumentado que la evidencia de castigo costoso en el laboratorio se ha extrapolado en exceso a la cooperación real: en los registros etnográficos e históricos la sanción material costosa e individual parece rara, y la cooperación se sostiene con mecanismos de bajo costo como el chisme, la exclusión y la delegación (Guala, 2012). La distinción importa para la historia, porque cambia qué hay que buscar en el archivo.

Una segunda variante desplaza el foco hacia **los choques que aumentan la cooperación**: guerras o desastres que elevan la participación comunitaria. Ello conecta con [C096](../B13-evolucion-cultural-y-seleccion-multinivel/C096-la-ecuacion-de-price-y-la-seleccion-multinivel.md) y [C097](../B13-evolucion-cultural-y-seleccion-multinivel/C097-asabiya-y-la-teoria-de-la-frontera-metaetnica.md), porque un mismo choque puede elevar la cooperación hacia adentro y destruirla hacia afuera, de modo que «más cooperación» no es un resultado completo sin decir entre quiénes. Un diseño que solo mida la conducta hacia miembros del propio grupo puede contar como ganancia lo que es un cierre de filas.

La frontera del campo está en pasar de modelos a predicciones. La literatura de señales de alerta temprana, tratada en [C087](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md), sugiere que la cercanía a una bifurcación podría detectarse por recuperación cada vez más lenta tras perturbaciones pequeñas. Aplicado a series de cumplimiento, eso es una hipótesis atractiva y todavía poco validada. El riesgo de reconocer cascadas solo después de ocurridas, y de no contar las veces en que los mismos indicadores se encendieron sin que pasara nada, es alto.

## 🧮 Ejemplo trabajado

![Evasión del pasaje en una ciudad ficticia: sube de 10 a 75 % con dos golpes pequeños y no baja al revertirlos](../../assets/diagramas/clases/C101-ejemplo.svg)

Trabajaremos con una ciudad **ficticia** y un problema de pago de pasaje. La población se divide en cuatro tipos según su umbral de evasión, es decir, la proporción de evasores observada a partir de la cual dejan de pagar.

| Tipo | Proporción de la población | Deja de pagar si la evasión observada es al menos |
|---|---|---|
| A: oportunistas | 10 % | 0 % |
| B: sensibles | 15 % | 15 % |
| C: condicionales | 50 % | 35 % |
| D: firmes | 25 % | nunca |

**Paso 1. La función de respuesta.** $F(r)$ suma los tipos cuyo umbral es menor o igual que $r$: vale 0,10 para $r<0{,}15$; 0,25 para $0{,}15\le r<0{,}35$; y 0,75 para $r\ge0{,}35$.

**Paso 2. Equilibrio inicial.** Partimos con $r_0=0$. Entonces $r_1=F(0)=0{,}10$ y $r_2=F(0{,}10)=0{,}10$. El sistema se detiene: **la evasión es del 10 %** y es estable. Los sensibles necesitan ver 15 % para moverse.

**Paso 3. Un choque pequeño.** Un alza de tarifa convierte en oportunistas a 6 puntos porcentuales de los sensibles. Ahora el tipo A es el 16 % y el B, el 9 %. Recalculamos desde el equilibrio anterior:

$$
r_1 = 0{,}16,\qquad r_2=F(0{,}16)=0{,}16+0{,}09=0{,}25 .
$$

Con 25 % de evasión observada, los condicionales (umbral 35 %) no se mueven. **Nuevo equilibrio: 25 %.** Un choque de 6 puntos produjo un aumento de 15.

**Paso 4. Un segundo choque, igual de pequeño.** Un escándalo de corrupción en la empresa baja el umbral de los condicionales de 35 % a 24 %. Desde $r=0{,}25$:

$$
r_1=F(0{,}25)=0{,}16+0{,}09+0{,}50=0{,}75 .
$$

La evasión salta a **75 %** y se queda allí. Nadie de tipo C cambió sus valores sobre la tarifa; cambió en 11 puntos la evasión que estaba dispuesto a tolerar antes de sumarse.

**Paso 5. Histéresis.** La autoridad revierte por completo ambos choques: baja la tarifa y sanciona a los responsables del escándalo, de modo que vuelven la tabla y los umbrales originales. Partiendo de $r=0{,}75$,

$$
F(0{,}75)=0{,}10+0{,}15+0{,}50=0{,}75 .
$$

**La evasión sigue en 75 %.** Las mismas personas, con las mismas reglas del comienzo, están ahora en otro equilibrio. Para salir es preciso llevar la evasión *observada* por debajo del umbral de los condicionales, 35 %, por ejemplo con una campaña de fiscalización transitoria e intensa.

**Paso 6. Dimensionar la intervención.** Si la fiscalización logra que, temporalmente, solo evadan oportunistas y sensibles, la evasión baja a 25 %. Como $F(0{,}25)=0{,}25$, **la fiscalización puede retirarse y el sistema permanece en 25 %**. No vuelve al 10 % original, porque 25 % sostiene a los sensibles, cuyo umbral es 15 %. Para recuperar el 10 % habría que empujar la evasión observada por debajo de 15 %.

**Paso 7. Lectura.** Tres explicaciones políticas distintas («subió la tarifa», «se perdió la confianza», «falta fiscalización») contienen cada una una parte, en momentos distintos. El modelo no dice cuál es la distribución real de umbrales en ninguna ciudad. Dice qué habría que medir: conducta condicional a la evasión percibida, antes y después.

## 💻 Práctica en código

El programa muestra la fragilidad de predecir desde las preferencias. Genera 2.000 ciudades sintéticas de 400 personas cada una. Todas extraen los umbrales de sus habitantes **de la misma distribución**, de modo que en promedio son idénticas. Luego deja correr la dinámica de Granovetter desde una evasión inicial nula y mira dónde termina cada ciudad.

```python
import bisect, random

def umbrales(rng, n=400):
    u = []
    for _ in range(n):
        x = rng.random()
        if x < 0.14:
            u.append(0.0 if x < 0.08 else rng.uniform(0.0, 0.20))
        elif x < 0.80:
            u.append(rng.gauss(0.255, 0.07))
        else:
            u.append(2.0)          # nunca evade
    return sorted(u)

def equilibrio(u):
    n, r = len(u), 0.0
    while True:
        nuevo = bisect.bisect_right(u, r) / n
        if nuevo <= r:
            return r
        r = nuevo

rng = random.Random(101)
finales, tempranos = [], []
for _ in range(2000):
    u = umbrales(rng)
    finales.append(equilibrio(u))
    tempranos.append(bisect.bisect_right(u, 0.05) / len(u))

bajos = [f for f in finales if f < 0.40]
altos = [f for f in finales if f >= 0.40]
print(f"Ciudades que se quedan en evasion baja: {len(bajos):4d}")
print(f"Ciudades que caen en evasion alta:      {len(altos):4d}")
for nombre, grupo in (("baja", bajos), ("alta", altos)):
    if grupo:
        print(f"Evasion final media en el grupo de evasion {nombre}: "
              f"{100*sum(grupo)/len(grupo):5.1f} %")
ta = [t for t, f in zip(tempranos, finales) if f >= 0.40]
tb = [t for t, f in zip(tempranos, finales) if f < 0.40]
if ta and tb:
    print(f"Personas con umbral <= 5 %: {100*sum(tb)/len(tb):4.1f} % en las bajas, "
          f"{100*sum(ta)/len(ta):4.1f} % en las altas")
```

Lee la salida en orden. Alrededor de un tercio de las ciudades se estabiliza cerca del 10 % de evasión y los otros dos tercios terminan cerca del 80 %, a pesar de haber sido generadas con la misma regla. La última línea compara la proporción de personas con umbral muy bajo en ambos grupos: la diferencia es de unos dos puntos porcentuales, frente a unos setenta puntos de distancia entre los resultados finales. Esa es la lección: **pequeñas diferencias de muestreo en la cola que inicia el proceso pueden decidir el equilibrio**, y por eso una encuesta de valores puede predecir mal una cascada. Cambia `n` a 40 y a 4.000 para ver cómo el tamaño de la población altera el papel del azar.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más sólido viene de los juegos de bienes públicos, repetidos en muchos laboratorios: muchas personas cooperan de manera condicional, la cooperación tiende a decaer con la repetición cuando no hay instituciones, y la posibilidad de sancionar puede sostenerla. Está igual de bien documentado que el efecto de la sanción depende del contexto, hasta el punto de producir castigo antisocial donde las normas cívicas son débiles.

Con menos firmeza podemos decir que los rasgos institucionales identificados por Ostrom se asocian con la persistencia de sistemas de uso común. La evidencia sale en gran parte de estudios de caso comparados, con riesgos de selección y de codificación a la luz del resultado.

La teoría de umbrales tiene un estatus curioso: es sólida como lógica y débil como estimación. Sabemos qué se sigue de cualquier distribución de umbrales, pero casi nunca conocemos esa distribución antes de un episodio real, de modo que el modelo explica bien después y predice mal antes.

Se disputan varias cosas. Una es la relevancia fuera del laboratorio del castigo altruista. Otra es el poder explicativo del capital social como tradición de larga duración. Y otra es cuánto de la covariación entre confianza y buen gobierno va en cada dirección: ¿la confianza produce buen gobierno, o el buen gobierno produce confianza?

Hay un límite al que conviene prestar atención. No todo incumplimiento masivo es un fallo de cooperación que deba corregirse: la desobediencia civil, la huelga o el boicot a una institución injusta son también cooperación, entre quienes desobedecen. Un modelo que codifica obediencia como «cooperar» ha metido un juicio político en el nombre de la variable. Tampoco se sigue que la solución general sea más castigo, ni que las sociedades con baja confianza medida tengan un defecto cultural: la desconfianza puede ser una inferencia correcta acerca de instituciones que han fallado o abusado.

## 🌎 Desde Chile y América Latina

La región ha sido productora de teoría sobre este problema además de proveedora de casos. Larissa Adler de Lomnitz, antropóloga de larga trayectoria entre Chile y México, mostró con trabajo de campo en una barriada de Ciudad de México que la supervivencia de hogares sin seguridad económica descansaba en redes de intercambio recíproco, sostenidas por cercanía y por una **confianza** que ella trató como categoría analítica central, susceptible de construirse y de agotarse (Lomnitz, 1975). Su hallazgo anticipa una distinción crucial: cooperación densa hacia adentro y confianza escasa hacia instituciones y extraños pueden coexistir sin contradicción.

Para Chile hay al menos tres campos de aplicación con datos. El primero es el **cumplimiento cotidiano**: evasión en transporte, licencias médicas impugnadas, mora en créditos, pago de cuotas en comités de agua potable rural. Estos últimos son instituciones de uso común en sentido estricto, miles de ellas, con variación en tamaño, edad y desempeño, y se prestan a un diagnóstico con los principios de Ostrom. El segundo es la **cooperación en emergencia**: ollas comunes en la crisis de los años ochenta y de nuevo en la pandemia, organización vecinal tras el terremoto de 2010, asuntos que conectan con [C115](../B15-clima-ecologia-y-energia/C115-desastres-terremotos-y-capacidad-estatal-en-chile.md). El tercero es el **quiebre político**: la secuencia de 1970 a 1973 y el estallido de 2019 invitan a la modelación por umbrales y exigen la máxima cautela, porque en el primer caso hubo actores armados, intervención extranjera y un golpe de Estado, hechos que una cascada de expectativas no explica.

En el resto de la región, las rondas campesinas peruanas, las juntas de acción comunal colombianas y los sistemas de cargos en comunidades mexicanas y andinas ofrecen variación en sanción, escala y relación con el Estado. Los experimentos de campo colombianos citados arriba muestran además que es posible llevar el instrumento del laboratorio a usuarios reales de recursos comunes, con resultados que corrigen la teoría.

## 🛠️ Taller y ejercicios

**Taller: diagnostica un quiebre.** Elige un episodio latinoamericano de cooperación que se deshizo y que puedas documentar con fuentes secundarias serias: una corrida bancaria, un sistema de riego comunitario abandonado, una ola de no pago de servicios. En unas cuatro páginas, reconstruye la cronología de la conducta con sus lagunas a la vista; escribe una explicación por preferencias, otra por incentivos y otra por expectativas, cada una tan fuerte como la escribiría quien cree en ella, y anota qué observación la contradiría. Aplica los principios de Ostrom que vengan al caso y di cuáles no vienen. Termina con un párrafo sobre si llamar «no cooperación» a lo que hizo esa gente ya es tomar partido. Al releer, busca tú la circularidad; si lo haces con otras personas, dales ese encargo a ellas.

**Ejercicio 1 (básico).** Cuatro personas reciben 20 fichas cada una. El fondo común se multiplica por 1,6 y se reparte por igual. Calcula el pago de cada una si todas aportan 20 y el pago de una persona que aporta 0 mientras las otras tres aportan 20.

<details>
<summary>Solución</summary>

Si todas aportan 20, el fondo es $80\cdot1{,}6=128$ y cada una recibe 32. Si una no aporta, el fondo es $60\cdot1{,}6=96$ y cada una recibe 24: quien no aportó termina con $20+24=44$ y cada contribuyente con 24. Cada ficha aportada devuelve 0,4 a quien la pone, por lo que no aportar domina individualmente aunque el óptimo grupal sea aportar todo.

</details>

**Ejercicio 2 (básico-intermedio).** Cien personas tienen umbrales $0,1,2,\dots,99$: cada una participa cuando ve participar al menos a ese número de otras. ¿Cuántas terminan participando? ¿Qué ocurre si la persona de umbral 1 se reemplaza por otra de umbral 2?

<details>
<summary>Solución</summary>

En el primer caso participan las 100: la de umbral 0 inicia, activa a la de umbral 1, esta a la de umbral 2 y así hasta el final. En el segundo, inicia la de umbral 0 y con un solo participante no hay nadie cuyo umbral sea 1; las dos de umbral 2 no se mueven. Participa una persona. Es el ejemplo de Granovetter: un cambio en un solo individuo transforma el resultado de disturbio total a incidente aislado.

</details>

**Ejercicio 3 (intermedio).** En la ciudad del ejemplo trabajado, con la tabla original y la evasión atrapada en 75 %, la autoridad puede lograr transitoriamente una evasión observada de 40 % o de 30 %. ¿Qué ocurre en cada caso cuando retira la campaña?

<details>
<summary>Solución</summary>

Con 40 %, $F(0{,}40)=0{,}75$, porque se supera el umbral de 35 % de los condicionales: el sistema vuelve a 75 % y la campaña se desperdició. Con 30 %, $F(0{,}30)=0{,}25$ y luego $F(0{,}25)=0{,}25$: el sistema se estabiliza en 25 %. La diferencia de diez puntos en el alcance de la campaña decide entre fracaso completo y éxito permanente.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un informe afirma que la mora en un banco comunal ficticio se disparó «porque se erosionó el capital social». Propón tres mediciones que darían contenido a la frase y una explicación alternativa que no lo mencione.

<details>
<summary>Solución</summary>

Mediciones: expectativas declaradas sobre la probabilidad de pago de los demás, tomadas antes del alza de mora; asistencia a reuniones y uso de avales cruzados en los meses previos; respuesta de la mora de cada socio al incumplimiento de socios de su mismo grupo, controlando por choques comunes. Explicación alternativa: una caída del precio del principal producto local redujo simultáneamente la capacidad de pago de todos; la correlación entre incumplimientos sería alta sin ningún contagio de expectativas.

</details>

**Ejercicio 5 (avanzado).** Sea $F(r)=a+(1-a-b)\,r^2(3-2r)$, con $a$ la proporción que evade siempre y $b$ la que nunca evade. Con $a=0$ y $b=0$, halla los puntos fijos en $[0,1]$ y determina su estabilidad.

<details>
<summary>Solución</summary>

La ecuación es $r=3r^2-2r^3$, es decir $2r^3-3r^2+r=0$, que factoriza como $r(2r-1)(r-1)=0$. Los puntos fijos son 0, $1/2$ y 1. La derivada es $F'(r)=6r(1-r)$: vale 0 en $r=0$ y en $r=1$, que son estables, y $1{,}5$ en $r=1/2$, que es inestable. El punto $1/2$ separa las cuencas de atracción. Al aumentar $a$, la curva sube y el equilibrio bajo se aproxima al inestable hasta colisionar con él y desaparecer: una bifurcación de pliegue.

</details>

## ⚠️ Errores frecuentes

**Explicar el colapso con su propio nombre.** «Dejaron de cooperar porque se perdió la confianza» es una tautología si la única señal de que se perdió la confianza es que dejaron de cooperar. Hace falta una medición de la confianza que sea independiente del desenlace.

**Inferir valores desde equilibrios.** Una tasa alta de incumplimiento no prueba que la población valore poco cumplir: puede ser que el sistema haya caído al otro equilibrio. El ejemplo trabajado muestra a las mismas personas, con las mismas preferencias, en 10 %, 25 % y 75 %.

**Suponer que revertir la causa revierte el efecto.** Con histéresis, deshacer el choque inicial puede no hacer nada, y una política evaluada solo por esa reversión parecerá inútil.

**Recetar castigo sin preguntar quién castiga.** La evidencia sobre castigo antisocial y sobre desplazamiento de motivaciones muestra que la sanción puede empeorar el problema.

**Extrapolar coeficientes de laboratorio.** Proporciones de cooperadores condicionales medidas con estudiantes europeos no son parámetros para calibrar una comunidad de regantes del siglo XIX.

**Llamar cooperación a la obediencia.** El signo normativo de «cumplir» depende de qué se cumple. Un análisis que no lo discute puede terminar describiendo como patología la resistencia a un abuso.

## ✅ Autoevaluación y rúbrica

Acuérdate de la última vez que hiciste algo solo porque «todo el mundo lo hace», o dejaste de hacerlo por lo mismo, y responde:

1. ¿Qué dos creencias exige la definición de norma social de Bicchieri?
2. ¿Por qué decaen las contribuciones en un juego de bienes públicos aunque la mitad de los participantes sean cooperadores condicionales?
3. Dibuja una función de respuesta con tres equilibrios y señala cuál es inestable.
4. ¿Qué es la histéresis y qué implica para evaluar una política de fiscalización?
5. Formula la objeción de Guala y di qué buscarías en un archivo de regantes para evaluarla.
6. Volviendo al caso conductor del bloque: escribe en menos de 200 palabras por qué cooperan sociedades de millones de personas, usando al menos tres clases de B13 y señalando qué parte de tu respuesta está peor sostenida.

El diagnóstico del taller se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Documentación de la conducta | 20 % | Relato sin fechas | Cronología con fuentes | Cronología con lagunas y sesgos declarados |
| Explicaciones rivales | 30 % | Una sola | Tres explicaciones | Tres en su versión fuerte y con predicción propia |
| Refutabilidad | 25 % | Sin observaciones contrarias | Una por explicación | Observaciones factibles con fuentes existentes |
| Análisis institucional | 15 % | Lista de principios | Principios aplicados | Declara cuáles no aplican y por qué |
| Juicio normativo explícito | 10 % | Ausente | Mencionado | Examina quién define qué es cooperar |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Una norma social depende de lo que crees que otros hacen y de lo que crees que esperan de ti.
> - Cooperación condicional es aportar más cuando los otros aportan más.
> - Un nivel alto de incumplimiento no prueba que a la gente le importe poco cumplir.
> - Histéresis es que deshacer el golpe inicial no devuelva las cosas a como estaban.
> - Castigar puede ayudar o empeorar el problema, según quién castigue y cómo.
>
> **Si te quedas con una sola idea:** la cooperación puede caerse sin que la gente se haya vuelto peor, solo porque dejó de confiar en que el resto cumple.
>
> 💡 **Tip:** Haz el ejemplo trabajado con calma: muestra a las mismas personas llegando a resultados muy distintos.
>
> 💡 **Tip:** Si alguien explica algo con «se perdió la confianza», pregúntale cómo la midió.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Hardin, G. (1968). *The Tragedy of the Commons*. Science. — La formulación que la clase toma como punto de partida. Leer preguntando qué instituciones locales quedan fuera del argumento.
- Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press. — Principios de diseño y casos de riego, bosques y pesca. Leer el capítulo sobre instituciones perdurables y uno sobre fracasos.
- Granovetter, M. (1978). *Threshold Models of Collective Behavior*. American Journal of Sociology. — Fuente del modelo de umbral. Leer reproduciendo a mano el ejemplo de los cien individuos.
- Putnam, R. D. (1993). *Making Democracy Work: Civic Traditions in Modern Italy*. Princeton University Press. — Tesis del capital social de larga duración. Leer atendiendo a cómo se codifica el pasado cívico.
- Fehr, E., Gächter, S. (2000). *Cooperation and Punishment in Public Goods Experiments*. American Economic Review. — Experimento central sobre sanción. Leer primero el diseño con recomposición de grupos.
- Fischbacher, U., Gächter, S., Fehr, E. (2001). *Are people conditionally cooperative? Evidence from a public goods experiment*. Economics Letters. — Medición de tipos de contribuyentes. Artículo breve; leer la elicitación condicional.
- Henrich, J., Boyd, R., Bowles, S., et al. (2001). *In Search of Homo Economicus: Behavioral Experiments in 15 Small-Scale Societies*. American Economic Review. — Variación transcultural. Leer preguntando qué parámetros no pueden trasladarse.
- Herrmann, B., Thöni, C., Gächter, S. (2008). *Antisocial Punishment Across Societies*. Science. — Muestra que la sanción puede dirigirse contra cooperadores. Leer la asociación con normas cívicas y estado de derecho.
- Bicchieri, C. (2006). *The Grammar of Society: The Nature and Dynamics of Social Norms*. Cambridge University Press. — Definición operativa de norma social. Leer el primer capítulo antes de diseñar una encuesta.
- Cárdenas, J. C., Stranlund, J., Willis, C. (2000). *Local Environmental Control and Institutional Crowding-Out*. World Development. — Experimentos de campo en Colombia. Leer la comparación entre regulación externa y comunicación.
- Guala, F. (2012). *Reciprocity: Weak or strong? What punishment experiments do (and do not) demonstrate*. Behavioral and Brain Sciences. — Crítica de la extrapolación desde el laboratorio. Leer con los comentarios que acompañan el artículo.
- Lomnitz, L. A. (1975). *Cómo sobreviven los marginados*. Siglo XXI. — Redes de reciprocidad y confianza en una barriada mexicana. Leer los capítulos sobre intercambio y confianza con [C038](../B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md) al lado.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C100 · Escritura, información y complejidad social](../B13-evolucion-cultural-y-seleccion-multinivel/C100-escritura-informacion-y-complejidad-social.md) | [Bloque B13](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C102 · Medir la guerra: bases de datos y conteo de muertes →](../B14-guerra-revolucion-y-colapso/C102-medir-la-guerra.md) |

🧪 **Práctica del bloque B13:** [Laboratorio](../../labs/B13.md) · [Notebook](../../notebooks/B13.md) · [Evaluación](../../evaluacion/B13.md)
