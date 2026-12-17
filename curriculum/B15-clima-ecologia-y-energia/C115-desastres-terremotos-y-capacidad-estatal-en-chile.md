<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C114 · Pandemias en la larga duración](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C116 · Dioses moralizantes: publicación, retractación y debate →](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
<!-- /nav -->

# C115 · Desastres, terremotos y capacidad estatal en Chile

> **Bloque:** [B15 · Clima, ecología y energía](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `MODERADA` — está bien establecido que el daño de un terremoto depende de la vulnerabilidad construida además de la amenaza física; la relación causal entre desastres chilenos y expansión de la capacidad estatal es plausible y está menos identificada.

![Línea de tiempo de un terremoto: exposición y vulnerabilidad se forman décadas antes; respuesta y reformas vienen después](../../assets/diagramas/clases/C115.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De qué nos dicen los terremotos sobre la capacidad del Estado chileno. Para leerlos bien hay que separar varias cosas: qué tan fuerte fue el evento, cuánta gente estaba ahí, qué tan preparada estaba y qué hizo el Estado antes y después.
>
> **Piénsalo así.** Es parecido a evaluar un servicio de urgencia. No basta mirar cómo terminó la noche: importa cuántas personas llegaron, en qué estado venían, con qué equipo contaba el turno y qué se había preparado meses antes.
>
> **Al terminar vas a poder** usar un desastre como prueba de capacidad estatal sin confundir la fuerza del evento con la calidad de la respuesta.
<!-- /intro -->

## 🏛️ Caso de apertura

En la noche del 24 de enero de 1939, un terremoto destruyó Chillán y causó daños graves en Concepción y en numerosas localidades del centro-sur. Fue la catástrofe más mortífera de la historia republicana chilena. Cuántas personas murieron es, sintomáticamente, materia de discusión: las cifras que circulan van desde algo más de cinco mil hasta alrededor de treinta mil. Quien escriba un número sin decir de dónde viene habrá tomado partido sin saberlo.

El gobierno de Pedro Aguirre Cerda, elegido pocas semanas antes de asumir a fines de 1938 con el Frente Popular, envió al Congreso un proyecto que vinculó dos cosas. La ley aprobada en abril de 1939 creó la Corporación de Reconstrucción y Auxilio y, junto con ella, la Corporación de Fomento de la Producción, la CORFO. Esta última se convertiría durante décadas en el instrumento central de la industrialización dirigida por el Estado: electricidad, acero, petróleo y una lista larga de empresas.

La secuencia invita a una tesis fuerte: un terremoto produjo el Estado desarrollista chileno. Antes de aceptarla conviene ordenar lo que sabemos en contra. El fomento estatal de la producción tenía antecedentes en las décadas anteriores, en instituciones de crédito y en propuestas técnicas y gremiales. La Gran Depresión había golpeado a Chile con una violencia excepcional y había desacreditado la dependencia exportadora. Y la coalición gobernante traía el fomento en su programa. El terremoto pudo ser causa necesaria, acelerador de algo probable o moneda de negociación parlamentaria para algo ya decidido. Son tres afirmaciones distintas.

El caso es el cierre natural del bloque. Con la sequía aprendimos que el mismo shock puede o no producir conflicto según lo que encuentre ([C113](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md)). Con las pandemias, que la misma mortalidad puede producir salario o coacción ([C114](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md)). Ahora preguntamos si el mismo tipo de desastre produce más Estado, menos Estado o nada, y qué tendría que observarse para decidir.

## 🎯 Propósito

Chillán y la CORFO forman una historia tan redonda que invita a aceptarla sin examen: se cae una ciudad y de los escombros sale un Estado nuevo. Quizá fue así. Pero «el terremoto fue necesario», «el terremoto apuró algo probable» y «el terremoto sirvió para conseguir votos en el Congreso» son tres tesis distintas, y la misma cronología es compatible con las tres. Aprender a separarlas es el problema de esta última clase del bloque.

Chile se presta como pocos países para hacerlo, porque tiene casi cinco siglos de registro escrito de sus sismos y porque nadie decide cuándo se rompe la zona de subducción. Lo que sí se decide, a lo largo de décadas, es cómo se construye, quién vive dónde, qué se inspecciona y qué se hace a la mañana siguiente. Por eso contar muertos no alcanza para juzgar a un gobierno: pocas víctimas pueden deberse a un Estado competente o a un epicentro despoblado, y muchas, a una fiscalización que no existió veinte años antes.

Vas a descomponer un desastre en amenaza, exposición, vulnerabilidad y respuesta, a comparar terremotos sin mezclar esas cuatro cosas y a usar diferencias en diferencias para preguntar si una reforma posterior habría llegado igual. Al terminar tendrás todas las piezas para el trabajo de cierre: un shock ambiental en Chile junto a un caso comparable sin crisis.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Descomponer** el daño de un desastre en amenaza, exposición y vulnerabilidad, con un indicador para cada componente.
2. **Interpretar** correctamente la escala de magnitud de momento y distinguirla de la intensidad.
3. **Construir** tasas de mortalidad comparables entre eventos y señalar sus límites.
4. **Estimar** un efecto de diferencias en diferencias sobre un indicador de capacidad estatal y enunciar su supuesto de identificación.
5. **Evaluar** la tesis de la coyuntura crítica frente a la de aceleración de procesos en curso.
6. **Criticar** fuentes sobre terremotos históricos, incluidas sus cifras de víctimas.
7. **Diseñar** un estudio de shock ambiental con un caso comparable sin crisis.

**Prerrequisitos:** Estado, instituciones y capacidad ([C037](../B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)), diseños cuasiexperimentales ([C078](../B04-estadistica-y-causalidad/C078-disenos-cuasiexperimentales-y-experimentos-naturales.md)) y las clases anteriores del bloque, en particular [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) y [C113](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md). El caso de construcción estatal de [B07](../B07-instituciones-cohesion-y-poder/README.md) es un complemento natural.

## 🧩 Conceptos clave

**Amenaza.** Es el fenómeno físico capaz de hacer daño, descrito sin mirar quién está debajo: en un terremoto, su magnitud, su profundidad, su mecanismo y, para un lugar dado, la aceleración del suelo o la intensidad de la sacudida. Su definición excluye el desenlace. Decir «un terremoto que dejó miles de muertos» no describe la amenaza, porque ya incorporó lo que ocurrió con las personas y con las casas.

**Exposición.** Es cuánta gente, cuántas construcciones y cuánta actividad había en el lugar donde la amenaza actuó. Se mide con la población y el stock construido dentro de una isosista (la línea que une los puntos donde la sacudida tuvo la misma intensidad) o de un umbral de aceleración, y en la fecha y hora del evento. Un sismo nocturno de enero no expone igual que uno de mediodía en un día de feria. El error habitual es usar la población nacional como denominador para un sismo que afectó a dos provincias, lo que diluye la tasa hasta volverla ininterpretable.

**Vulnerabilidad.** Es qué tan propenso es a dañarse aquello que está expuesto. Se mide con indicadores anteriores al evento: la proporción de viviendas de adobe sin refuerzo, si se cumplían o no las normas, el nivel de pobreza, la distancia al hospital más cercano. Es fácil caer en un círculo: inferir la vulnerabilidad del daño observado y luego «explicar» el daño con la vulnerabilidad.

**Capacidad estatal frente a desastres.** Es lo que el Estado efectivamente puede hacer para reducir la vulnerabilidad antes del evento, responder mientras ocurre y reconstruir después. Conviene medirla fase por fase: la tasa de inspección de obras (antes), el tiempo hasta restablecer servicios (durante), la proporción de viviendas repuestas en un plazo dado (después). Un solo número engaña. El gasto en reconstrucción, por ejemplo, puede ser enorme precisamente porque la prevención fue inexistente.

**Coyuntura crítica.** Es un periodo breve en que se abre el abanico de opciones institucionales y en que la elección que se haga deja huella duradera. Para sostener que algo lo fue hay que mostrar tres cosas: que existían alternativas viables, que el shock cambió su probabilidad relativa y que el resultado persistió por mecanismos identificables. Una ley aprobada después de un desastre que habría sido aprobada igualmente ese año no la configura.

**Tendencias paralelas.** Es el supuesto que sostiene toda comparación de «antes y después» entre un grupo afectado y otro que no lo fue: que sin el shock ambos habrían evolucionado de la misma manera. Se examina mirando varios periodos previos, para comprobar que la diferencia entre los grupos era más o menos estable. Si la provincia afectada venía urbanizándose mucho más rápido, su mayor crecimiento posterior del empleo público no puede atribuirse al terremoto.

## 📖 Desarrollo

### Origen intelectual: desnaturalizar el desastre

La proposición organizadora de los estudios sociales del desastre tiene una formulación breve y muy citada. Phil O'Keefe, Ken Westgate y Ben Wisner observaron que la frecuencia de desastres aumentaba sin que hubiera evidencia de un aumento equivalente de los fenómenos físicos que los desencadenan, y argumentaron que la explicación estaba en la creciente vulnerabilidad de poblaciones empujadas a condiciones precarias: había que quitarle lo natural a los desastres naturales (O'Keefe, Westgate y Wisner, 1976).

La economía política comparada llevó esa idea a datos. Matthew Kahn examinó muertes por desastres en decenas de países durante varias décadas y encontró que, ante eventos de la misma clase, países más ricos y con mejores instituciones sufrían menos muertes, sin que ello se explicara por experimentar menos eventos (Kahn, 2005). El resultado convierte la mortalidad condicional en un indicador potencial de capacidad.

Una tercera línea pregunta por las consecuencias. Sobre crecimiento, Eduardo Cavallo, Sebastian Galiani, Ilan Noy y Juan Pantano construyeron contrafactuales para países golpeados por desastres muy grandes y encontraron que, una vez considerados los casos en que el desastre fue seguido de revoluciones políticas, no se observaban efectos negativos persistentes sobre el producto (Cavallo et al., 2013). Sobre conflicto, Dawn Brancati argumentó que los terremotos pueden aumentar el riesgo de conflicto interno, sobre todo donde la escasez es mayor (Brancati, 2007). Y sobre incentivos, Andrew Healy y Neil Malhotra mostraron para Estados Unidos que el electorado premia el gasto en ayuda posterior al desastre y no premia el gasto en preparación, aunque este último sea mucho más eficaz (Healy y Malhotra, 2009). Este resultado ilumina una paradoja de la capacidad estatal: su parte más valiosa es la menos visible.

### Medir la amenaza: magnitud, intensidad y el registro chileno

Antes de comparar Estados hay que comparar sacudidas. La **magnitud de momento** ($M_w$) mide el tamaño de la ruptura en la fuente y es logarítmica, es decir, cada paso de la escala multiplica el valor anterior en lugar de sumarle una cantidad fija. La energía liberada crece aproximadamente con $10^{1{,}5M_w}$: una unidad más de magnitud equivale a unas 32 veces más energía, y dos unidades, a unas mil. La **intensidad** describe los efectos o la sacudida en un lugar concreto, y depende de distancia, profundidad y suelo. Dos terremotos de igual magnitud pueden producir intensidades muy distintas en la ciudad que interesa.

Chillán 1939 lo ilustra: fue bastante menor en magnitud que el terremoto del Maule de 2010 y muchísimo más mortífero. El de 2010, de magnitud 8,8, rompió varios cientos de kilómetros del contacto entre placas y fue uno de los grandes sismos mejor registrados con geodesia satelital (Vigny et al., 2011). El de Valdivia en 1960, de magnitud alrededor de 9,5, es el mayor medido instrumentalmente en el mundo, con un número de muertes que se estima habitualmente entre uno y algunos miles. Ordenar estos eventos por magnitud no los ordena por muertes.

Hacia atrás, la magnitud se infiere de efectos descritos. Cinna Lomnitz compiló un catálogo clásico de los grandes terremotos y tsunamis chilenos entre 1535 y 1955, con estimaciones de epicentro y magnitud construidas en buena medida a partir de fuentes históricas (Lomnitz, 1970). Y la geología ha añadido un testigo independiente: Marco Cisternas y coautores identificaron en suelos hundidos y depósitos de tsunami del área de Maullín la huella de predecesores del terremoto de 1960 a lo largo de unos dos mil años, y mostraron que no todos los grandes sismos registrados por escrito en la zona tuvieron ese tamaño (Cisternas et al., 2005). Es el mismo principio de triangulación entre archivo natural y archivo documental de [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md).

### La historia larga: ciudades que se vuelven a levantar

El periodo colonial ofrece una serie de pruebas tempranas. El [terremoto del 13 de mayo de 1647](https://es.wikipedia.org/wiki/Terremoto_de_Santiago_de_1647) destruyó Santiago y abrió discusiones sobre trasladar la ciudad, sobre tributos, censos y obligaciones que gravaban propiedades arruinadas, y sobre la interpretación religiosa de lo ocurrido. Mauricio Onetto ha estudiado cómo los temblores participaron en la construcción de una representación de Chile como tierra de catástrofes y de una memoria e identidad asociadas a ella, entre los siglos XVI y XVIII (Onetto Pavez, 2017). Para un cliodinamista, el trabajo aporta una advertencia de medición: las fuentes sobre desastres coloniales fueron producidas en parte para conseguir algo, como exenciones, socorros o perdón de deudas, y la magnitud del daño descrito tenía consecuencias fiscales para quien lo describía.

Esa advertencia sugiere también una oportunidad. Las solicitudes de exención, los acuerdos de cabildo y las cuentas de reconstrucción son indicadores de capacidad: muestran qué podía conceder la autoridad, cuánto tardaba y de dónde sacaba los recursos. Una serie de respuestas a terremotos sucesivos a lo largo de tres siglos sería una historia de la capacidad estatal vista desde sus momentos de máxima exigencia.

En el siglo XX, la secuencia incluye el terremoto de Valparaíso de 1906, el de Talca de 1928, Chillán en 1939, Valdivia en 1960, la zona central en 1985 y Maule en 2010. Varios fueron seguidos de cambios en normas de construcción, planificación urbana u organización de la emergencia. Con el tiempo se consolidó un régimen de diseño sismorresistente que explica buena parte de por qué un sismo de magnitud 8,8 causó en 2010 alrededor de medio millar de muertes, mientras que en Haití, ese mismo año, un sismo de magnitud 7,0 cercano a Puerto Príncipe causó una mortalidad de otro orden.

### Del shock al Estado: mecanismos y sus rivales

¿Por qué un desastre aumentaría la capacidad estatal? Hay al menos cuatro mecanismos. El de **demanda**: la población exige protección y revela su disposición a financiarla. El de **información**: el desastre expone fallas que antes eran invisibles o negables. El de **ventana política**: se abaratan reformas que tenían oponentes con poder de veto. El de **aprendizaje organizacional**: rutinas creadas para la emergencia se vuelven permanentes.

Y hay mecanismos en contra. El desastre destruye base tributaria. Desvía recursos desde la inversión hacia la reposición. Concentra poder discrecional que puede capturarse. Y puede deslegitimar a la autoridad cuya respuesta fracasa, con efectos sobre el orden. El diagrama ordena ambas familias.

```mermaid
flowchart TD
    A[Amenaza sísmica] --> D[Daño]
    E[Exposición] --> D
    V[Vulnerabilidad previa] --> D
    C0[Capacidad estatal previa] -->|normas e inspección| V
    D --> M1[Demanda de protección]
    D --> M2[Información sobre fallas]
    D --> M3[Ventana política]
    D --> N1[Pérdida de base tributaria]
    D --> N2[Pérdida de legitimidad]
    M1 --> C1[Capacidad estatal posterior]
    M2 --> C1
    M3 --> C1
    N1 -->|resta| C1
    N2 -->|resta o redirige| C1
    R[Proyectos ya en curso y coalicion gobernante] -->|rival: habría ocurrido igual| C1
    C1 -->|siguiente evento| V
```

La última flecha cierra un bucle que interesa a la cliodinámica: la capacidad construida después de un terremoto reduce la vulnerabilidad ante el siguiente. Un país con sismos frecuentes puede entrar en una dinámica de aprendizaje que uno con sismos raros no experimenta, porque en este último la memoria se disuelve entre eventos.

### Identificación: coyuntura crítica o aceleración

Para evaluar la tesis de Chillán y la CORFO, o cualquier otra de su forma, hay tres diseños complementarios, cada uno con una pregunta distinta.

El primero es el **rastreo de procesos**, que consiste en seguir la secuencia de decisiones con fuentes: debates parlamentarios, borradores, correspondencia, prensa. La pregunta es qué estaba propuesto antes del 24 de enero, qué coalición lo apoyaba, qué votos faltaban y qué cambió. Si el vínculo entre reconstrucción y fomento fue lo que reunió la mayoría, el terremoto tiene un papel causal preciso sobre el momento y la forma de la institución, aun cuando algo parecido fuera probable más tarde.

El segundo es la **comparación entre eventos**: otros terremotos grandes que no fueron seguidos de grandes innovaciones institucionales, y grandes innovaciones que no fueron precedidas por terremotos. Si solo se estudian los desastres seguidos de reformas, se selecciona sobre el desenlace.

El tercero es la **comparación entre lugares** afectados y no afectados dentro del país, con diferencias en diferencias, una comparación que resta del cambio en los lugares afectados el cambio en los no afectados. Sea $Y$ un indicador de capacidad local, por ejemplo funcionarios técnicos por cada diez mil habitantes. El estimador es

$$
\widehat{DD}=(\bar Y_{A,\text{después}}-\bar Y_{A,\text{antes}})-(\bar Y_{C,\text{después}}-\bar Y_{C,\text{antes}}),
$$

donde $A$ denota localidades afectadas y $C$, de comparación. Su interpretación causal exige tendencias paralelas. Y tiene un límite importante para este problema: identifica diferencias locales. Si el terremoto produjo una institución *nacional* que actúa en todo el país, ese efecto se cancela en la resta.

### Frontera: desastres compuestos y memoria

Tres preguntas abiertas cierran el desarrollo. La primera son los **desastres compuestos**. Un terremoto seguido de tsunami, una sequía larga seguida de incendios forestales, una inundación sobre suelos quemados. Los incendios del centro-sur chileno en 2017 y los de la región de Valparaíso en febrero de 2024 ocurrieron en territorios marcados por la megasequía, por plantaciones y por urbanización en quebradas. Atribuir el daño a una sola amenaza es cada vez menos defendible.

La segunda es la **decadencia de la memoria institucional**. La capacidad para amenazas frecuentes se ejercita y la capacidad para amenazas raras se oxida. El tsunami de 2010, con fallas graves en la alerta a la población costera, ocurrió en un país excelente para construir edificios resistentes, y contribuyó después a la reorganización del sistema de protección civil, hoy a cargo de SENAPRED. Modelar esa depreciación selectiva es un problema abierto y abordable con las herramientas de [C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md).

La tercera es la **distribución**. Un promedio nacional de desempeño puede ocultar que la reconstrucción repuso viviendas en periferias sin servicios, desplazó a arrendatarios o favoreció a propietarios. Si el indicador de capacidad es el número de soluciones habitacionales entregadas, esas diferencias no aparecen. Qué se mide decide qué cuenta como Estado capaz.

## 🧮 Ejemplo trabajado

![Diferencias en diferencias ficticias: los inspectores municipales aumentan 0,7 por 10.000 habitantes más de lo que habrían subido sin el sismo](../../assets/diagramas/clases/C115-ejemplo.svg)

Construyamos la evaluación con dos provincias **ficticias**, Norte Alto y Valle Bajo, golpeadas por el mismo sismo imaginario. Todas las cifras son didácticas.

**Paso 1. El dato ingenuo.** En Norte Alto murieron 120 personas y en Valle Bajo, 60. Un titular diría que la catástrofe fue el doble de grave en la primera.

**Paso 2. Ajustar por exposición.** Dentro de la zona de intensidad alta vivían 400.000 personas en Norte Alto y 100.000 en Valle Bajo. Las tasas son 30 y 60 muertes por cada 100.000 expuestos. El orden se invierte: Valle Bajo tuvo el doble de mortalidad entre los expuestos.

**Paso 3. Mirar la vulnerabilidad previa.** El censo anterior registra 15 % de viviendas de adobe sin refuerzo en Norte Alto y 45 % en Valle Bajo. Supongamos, a partir de eventos anteriores, que la mortalidad en ese tipo de vivienda es de 110 por 100.000 ocupantes y en el resto, de 15. Las tasas esperadas serían

$$
0{,}15\cdot 110+0{,}85\cdot 15\approx 29{,}3 \quad\text{y}\quad 0{,}45\cdot 110+0{,}55\cdot 15\approx 57{,}8.
$$

Las tasas observadas, 30 y 60, están muy cerca de las esperadas. Con esta información, la diferencia entre provincias se explica casi enteramente por el stock de viviendas y no requiere suponer una respuesta de emergencia peor en Valle Bajo.

**Paso 4. Preguntar de dónde viene el stock.** Valle Bajo no tuvo inspección municipal de obras hasta poco antes del sismo. La capacidad relevante operaba, o dejaba de operar, veinte años antes del evento. Evaluar al Estado por lo que hizo la semana del terremoto habría mirado en el lugar equivocado.

**Paso 5. Consecuencias institucionales.** Queremos saber si el sismo aumentó la dotación de inspectores municipales. Se comparan las comunas afectadas con comunas similares fuera de la zona, en inspectores por cada 10.000 habitantes.

| Inspectores por 10.000 hab. (ficticio) | 10 años antes | 1 año antes | 5 años después |
|---|---|---|---|
| Comunas afectadas | 1,0 | 1,2 | 2,3 |
| Comunas de comparación | 1,4 | 1,6 | 2,0 |

**Paso 6. Examinar tendencias previas.** Entre diez años antes y un año antes, ambos grupos aumentaron 0,2. La diferencia se mantuvo en $-0{,}4$. Es compatible con tendencias paralelas, con la modestia que impone tener solo dos puntos previos.

**Paso 7. Estimar.**

$$
\widehat{DD}=(2{,}3-1{,}2)-(2{,}0-1{,}6)=1{,}1-0{,}4=0{,}7\text{ inspectores por 10.000 habitantes}.
$$

De un aumento de 1,1 en comunas afectadas, 0,4 habría ocurrido de todos modos y 0,7 es atribuible al sismo bajo el supuesto de identificación.

**Paso 8. Revisar el denominador.** Las comunas afectadas perdieron 10 % de su población por emigración tras el sismo. Con la población anterior como denominador fijo, la dotación posterior sería $2{,}3\cdot 0{,}9\approx 2{,}07$ y el efecto, $(2{,}07-1{,}2)-0{,}4\approx 0{,}47$. Cerca de un tercio del efecto estimado provenía de dividir por menos habitantes.

**Paso 9. Redactar.** «En este ejercicio ficticio, la mayor mortalidad relativa de Valle Bajo es coherente con su stock previo de viviendas vulnerables. Cinco años después, la dotación de inspectores en comunas afectadas había aumentado entre 0,5 y 0,7 por 10.000 habitantes más que en comunas de comparación, según el denominador. El diseño no informa sobre instituciones nacionales creadas a raíz del evento».

## 💻 Práctica en código

El programa fabrica 120 comunas sintéticas observadas durante 20 años. Un sismo en el año 12 afecta a un tercio de ellas y eleva su capacidad administrativa en 0,6 unidades de manera permanente. Se estiman tres cosas: el efecto por diferencias en diferencias cuando se cumplen las tendencias paralelas, el mismo estimador cuando las comunas afectadas ya venían creciendo más rápido y un placebo que finge que el sismo ocurrió en el año 6.

```python
import random
from statistics import mean

def panel(tendencia_extra, efecto=0.6, semilla=115, n=120, T=20, golpe=12):
    rng = random.Random(semilla)
    filas = []
    for c in range(n):
        afectada = c % 3 == 0
        nivel = rng.gauss(2.0, 0.5) - (0.4 if afectada else 0.0)
        for t in range(T):
            y = nivel + 0.04 * t + rng.gauss(0, 0.25)
            if afectada:
                y += tendencia_extra * t + (efecto if t >= golpe else 0.0)
            filas.append((c, t, afectada, y))
    assert len(filas) == n * T, "panel incompleto"
    return filas

def dd(filas, corte, hasta=20):
    def media(af, despues):
        return mean(y for _, t, a, y in filas if a == af and t < hasta and (t >= corte) == despues)
    return (media(True, True) - media(True, False)) - (media(False, True) - media(False, False))

def brecha_previa(filas, golpe=12):
    g = lambda t: (mean(y for _, s, a, y in filas if a and s == t)
                   - mean(y for _, s, a, y in filas if not a and s == t))
    temprano = mean(g(t) for t in range(0, golpe // 2))
    tardio = mean(g(t) for t in range(golpe // 2, golpe))
    return tardio - temprano

sin_ruido = [(c, t, c == 0, 1.0 + (0.6 if c == 0 and t >= 12 else 0)) for c in range(2) for t in range(20)]
assert abs(dd(sin_ruido, 12) - 0.6) < 1e-9, "el estimador falla en un caso conocido"

print("efecto verdadero: 0.60")
print(f"{'escenario':28s} {'DD':>6s} {'placebo anio 6':>15s} {'cambio brecha previa':>21s}")
for nombre, extra, ef in (("tendencias paralelas", 0.00, 0.6),
                          ("afectadas ya crecian mas", 0.05, 0.6),
                          ("sin efecto, con tendencia", 0.05, 0.0)):
    f = panel(extra, ef)
    print(f"{nombre:28s} {dd(f, 12):6.2f} {dd(f, 6, hasta=12):15.2f} {brecha_previa(f):21.2f}")
```

Antes de mirar resultados, el programa comprueba el estimador en un panel de dos comunas sin ruido cuya respuesta se conoce. Después imprime tres filas.

En la primera, con tendencias paralelas, el estimador recupera un valor cercano a 0,60, el placebo está cerca de cero y la brecha entre grupos apenas cambió antes del sismo. Esa es la configuración que autoriza una lectura causal. En la segunda, el efecto verdadero es el mismo pero las comunas afectadas ya crecían más rápido: el estimador se infla considerablemente. El placebo y el cambio en la brecha previa lo delatan, porque encuentran «efecto» antes de que hubiera terremoto. La tercera es la más instructiva: **no hay ningún efecto del sismo** y el estimador produce un coeficiente positivo apreciable. Quien no hubiera mirado los años previos habría publicado que el desastre construyó Estado.

Para el taller, prueba tres extensiones. Haz que el efecto decaiga a razón de 15 % anual para representar memoria institucional que se oxida. Elimina del panel, después del golpe, al 10 % de las comunas afectadas con menor capacidad, como si hubieran dejado de informar. Y reduce el número de comunas a 12 y repite con veinte semillas para ver cuánto oscila el placebo por puro ruido.

## ⚖️ Qué sostiene la evidencia y qué no

Lo más seguro es que el daño humano de un terremoto no depende solo de su magnitud, sino sobre todo de cuánta gente y cuántas construcciones había en el camino de la sacudida y de qué tan bien estaban construidas. El contraste entre eventos chilenos de distintas épocas, y entre Chile y Haití en 2010, es difícil de entender de otro modo.

Con algo menos de certeza puede decirse que Chile desarrolló capacidades específicas frente a los sismos a través de ciclos de evento, revisión de las normas y organización, y que varios desastres aceleraron o dieron forma a cambios institucionales. La comparación internacional es coherente con un papel del ingreso y de las instituciones en la reducción de la mortalidad por desastres.

Donde se discute es en cuánto de una institución mayor como la CORFO debe atribuirse a un terremoto y cuánto a procesos que ya estaban en marcha. La coincidencia legislativa está documentada; lo que no se puede observar es qué habría ocurrido sin el sismo, y sobre ese contrafactual hay discusión razonable. También se discuten los efectos generales de los desastres sobre el crecimiento y el conflicto, con resultados sensibles al diseño y a la muestra. Y es frágil la base de muchas cifras de víctimas anteriores a mediados del siglo XX, más aún las coloniales: deben citarse como rangos y con su origen.

La evidencia no permite concluir que los desastres fortalezcan en general a los Estados. Tampoco que un país con pocas muertes haya respondido bien en todas las dimensiones, ni que el buen desempeño frente a sismos se traslade a otras amenazas como tsunamis, incendios o sequías, ni que la reconstrucción medida en viviendas entregadas capture quién recuperó su vida y quién no.

## 🌎 Desde Chile y América Latina

La región permite comparar respuestas estatales a terremotos en regímenes muy distintos. Charles Walker estudió el terremoto y tsunami de 1746 en Lima y Callao, y mostró cómo el plan de reconstrucción del virrey se convirtió en un intento de reordenar la ciudad y la sociedad colonial, que encontró resistencias de propietarios, órdenes religiosas y sectores populares (Walker, 2008). Es un caso ejemplar de ventana política con actores capaces de cerrarla.

Mark Healey reconstruyó lo ocurrido tras el terremoto de San Juan, en Argentina, en enero de 1944: la movilización para socorrer a la ciudad fue parte del ascenso político de Perón, y la reconstrucción se volvió un campo de disputa prolongado entre arquitectos, élites provinciales, trabajadores y el gobierno nacional sobre qué ciudad debía levantarse (Healey, 2011). El contraste con Chillán, apenas cinco años antes y al otro lado de la cordillera, es casi un diseño: sismos destructivos, adobe, gobiernos que buscan refundar algo y resultados institucionales diferentes.

Otros casos presionan la hipótesis del fortalecimiento. El [terremoto de Managua de 1972](https://en.wikipedia.org/wiki/1972_Nicaragua_earthquake) fue seguido de acusaciones de apropiación de la ayuda por el régimen de Somoza, que suelen contarse entre los factores que erosionaron su legitimidad. El de Ciudad de México en 1985 expuso la debilidad de la respuesta oficial y alimentó organización social autónoma. El de Guatemala en 1976 ocurrió en medio de un conflicto armado. Ninguno cabe en la frase «los desastres construyen Estado».

Para Chile, una agenda de investigación abordable incluiría series comunales de permisos, inspecciones y personal técnico en torno a 1960, 1985 y 2010; la historia del financiamiento de la reconstrucción y su efecto fiscal, puente con [B06](../B06-economia-historica-y-fragilidad-fiscal/README.md); y la comparación entre localidades con sacudida similar y distinta capacidad municipal previa. En territorios mapuche afectados por 1960, donde hubo también respuestas rituales, desplazamientos y pérdida de tierras, la investigación debe construirse con las comunidades y con las condiciones discutidas en [C094](../B11-historia-comparada-america-latina-y-chile/C094-pueblos-originarios-wallmapu-y-soberania-sobre-los-datos.md).

## 🛠️ Taller y ejercicios

**Taller: cerrar el bloque.** Arma el esquema completo de tu estudio de un shock ambiental en Chile con un caso comparable sin crisis. Empieza por el par: dos localidades o dos episodios con amenaza parecida y desenlace distinto, sea sismo, sequía o epidemia, aprovechando lo que hiciste de [C110](../B15-clima-ecologia-y-energia/C110-paleoclima-y-reconstruccion-ambiental.md) a [C114](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md). Llena la matriz de amenaza, exposición, vulnerabilidad y respuesta con un indicador y una fuente por celda y por caso. Adapta el programa de la práctica, o uno anterior, para mostrar con datos sintéticos que tu estimador recupera un efecto plantado y que tu placebo funciona. Termina con dos páginas: pregunta, diseño, la explicación rival en su versión fuerte, el resultado que te haría abandonar la hipótesis y lo que el diseño no puede decir. Si lo haces con otras personas, pídele a una que lo arbitre como si quisiera rechazarlo.

**Ejercicio 1 (básico).** ¿Cuántas veces más energía libera, aproximadamente, un sismo de $M_w$ 9,0 que uno de $M_w$ 7,0?

<details>
<summary>Solución</summary>

La energía crece aproximadamente con $10^{1{,}5M_w}$, de modo que la razón es $10^{1{,}5\cdot 2}=10^3$, unas mil veces. La diferencia de daño puede ser mucho mayor o mucho menor que eso, según distancia, profundidad, exposición y vulnerabilidad.

</details>

**Ejercicio 2 (básico-intermedio).** Un sismo ficticio causa 200 muertes entre 2.000.000 de expuestos en el país A y 90 entre 150.000 expuestos en el país B. Calcula las tasas y enumera dos informaciones necesarias antes de concluir que A tiene mayor capacidad estatal.

<details>
<summary>Solución</summary>

A: 10 por 100.000. B: 60 por 100.000. Antes de atribuir la diferencia a capacidad estatal hace falta, por ejemplo: la distribución de intensidades dentro de cada población expuesta, porque «expuesto» puede abarcar sacudidas muy distintas, y la hora del evento, que cambia cuántas personas están dentro de viviendas. También serían pertinentes el tipo de construcción y si hubo tsunami o remociones en masa.

</details>

**Ejercicio 3 (intermedio).** El empleo técnico municipal por 10.000 habitantes era de 3,0 en comunas afectadas y 4,0 en comunas de comparación antes de un sismo, y de 4,5 y 4,8 después. Calcula el estimador de diferencias en diferencias. Si en la década anterior las comunas afectadas ya reducían la brecha en 0,3, ¿cómo cambia tu lectura?

<details>
<summary>Solución</summary>

$\widehat{DD}=(4{,}5-3{,}0)-(4{,}8-4{,}0)=1{,}5-0{,}8=0{,}7$. Si la brecha ya se cerraba a razón de 0,3 en un lapso comparable, las tendencias no eran paralelas. Extrapolando esa convergencia, unos 0,3 de los 0,7 habrían ocurrido sin sismo y el efecto sería del orden de 0,4. Esa corrección supone que la convergencia habría continuado linealmente, supuesto que debe declararse.

</details>

**Ejercicio 4 (intermedio-avanzado).** Formula la tesis «el terremoto de 1939 causó la creación de la CORFO» en tres versiones de distinta fuerza e indica qué evidencia refutaría cada una.

<details>
<summary>Solución</summary>

Versión de necesidad: sin terremoto no se habría creado una agencia de fomento de ese tipo en esos años ni en los inmediatamente posteriores. La debilitaría mostrar un proyecto maduro con mayoría probable antes de enero. Versión de momento y forma: algo similar era probable, y el terremoto determinó que naciera en abril de 1939, con ese financiamiento y unida a la reconstrucción. La debilitaría que el vínculo con la reconstrucción no alterara votos ni diseño. Versión de ocasión retórica: el terremoto aportó urgencia y justificación a una decisión ya asegurada. La refutaría evidencia de que el proyecto carecía de mayoría y la obtuvo por el paquete conjunto.

</details>

**Ejercicio 5 (avanzado).** Demuestra que si un desastre induce la creación de una institución nacional que aumenta en $\tau$ la capacidad de *todas* las localidades por igual, y además en $\delta$ la de las localidades afectadas, el estimador de diferencias en diferencias bajo tendencias paralelas identifica $\delta$ y no $\tau+\delta$. ¿Qué implica para estudiar 1939?

<details>
<summary>Solución</summary>

Sea $g$ el cambio que habría ocurrido sin desastre en ambos grupos. El cambio observado en localidades afectadas es $g+\tau+\delta$ y en las de comparación, $g+\tau$. Su diferencia es $\delta$: el componente nacional se cancela exactamente junto con la tendencia común. Para 1939 implica que comparar provincias afectadas y no afectadas puede informar sobre efectos locales de la reconstrucción y no puede contestar si el terremoto causó la CORFO, cuyo alcance era nacional. Esa pregunta requiere rastreo de procesos o comparación entre momentos y países.

</details>

## ⚠️ Errores frecuentes

**Comparar muertes sin denominador.** El número absoluto mezcla amenaza, exposición y vulnerabilidad. Se necesitan tasas sobre población expuesta, con la intensidad descrita.

**Ordenar desastres por magnitud.** La magnitud describe la fuente. Lo que sintió una ciudad es intensidad.

**Evaluar al Estado solo por la emergencia.** La mayor parte de la capacidad relevante se ejerció, o no, años antes, en normas, inspecciones y uso del suelo.

**Citar una cifra de víctimas única.** Para Chillán, y con mayor razón para 1647, hay rangos amplios y cifras con historias distintas. Se cita el rango y su origen.

**Inferir coyuntura crítica de la secuencia.** Que una reforma siga a un desastre es el comienzo de la investigación. Hay que mostrar alternativas, cambio en sus probabilidades y persistencia.

**Confiar en diferencias en diferencias sin mirar antes.** Un coeficiente puede ser enteramente tendencia previa. Placebos y gráficos de años anteriores forman parte del estimador.

## ✅ Autoevaluación y rúbrica

Ponte en el lugar de quien tiene que informar, un año después de un terremoto, si el Estado lo hizo bien. Estas son las preguntas que ese informe debería resistir:

1. ¿Qué aporta cada uno de los conceptos de amenaza, exposición y vulnerabilidad a la explicación de por qué Chillán 1939 fue más mortífero que Maule 2010?
2. ¿Qué encontraron Healy y Malhotra y qué implica para los incentivos de invertir en prevención?
3. Nombra dos mecanismos por los que un desastre puede aumentar la capacidad estatal y dos por los que puede reducirla.
4. ¿Qué supone el diseño de diferencias en diferencias y cómo lo examinarías?
5. ¿Por qué las fuentes coloniales sobre daños sísmicos pueden estar sesgadas en una dirección conocida?
6. Propón un caso comparable sin crisis para un shock ambiental chileno de tu elección y justifica la comparabilidad.

El estudio de cierre del bloque se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Medición del shock | 20 % | Descripción por sus daños | Amenaza medida aparte | Amenaza con incertidumbre y fuente natural o instrumental |
| Caso sin crisis | 25 % | Ausente | Caso propuesto | Caso con amenaza similar y diferencias previas documentadas |
| Exposición y vulnerabilidad | 20 % | Mezcladas con el daño | Indicadores previos | Indicadores previos con fuente y sesgo |
| Identificación | 20 % | Secuencia temporal | Diseño explícito | Diseño con placebo o rastreo de procesos y rival fuerte |
| Alcance | 15 % | Generaliza a «los desastres» | Limita al par estudiado | Declara qué no puede decir y qué dato lo cambiaría |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - Amenaza es el fenómeno físico; exposición, quiénes estaban ahí; vulnerabilidad, qué tan frágiles estaban.
> - Las muertes se comparan en relación con la población expuesta.
> - La magnitud describe el sismo en su origen; la intensidad, lo que se sintió en cada lugar.
> - Buena parte de la capacidad del Estado se juega años antes de la emergencia.
> - Que una reforma venga después de un desastre no prueba que el desastre la causara.
>
> **Si te quedas con una sola idea:** pocas víctimas pueden deberse a un buen Estado o a que había poca gente; hay que averiguar cuál.
>
> 💡 **Tip:** Haz cuatro columnas (amenaza, exposición, vulnerabilidad, respuesta) y ubica ahí cada dato que leas.
>
> 💡 **Tip:** Cuando aparezca una cifra de víctimas, fíjate en su rango y en de dónde sale.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- O'Keefe, P., Westgate, K., Wisner, B. (1976). *Taking the naturalness out of natural disasters*. Nature. — Formulación breve del enfoque de vulnerabilidad. Leer entero, preguntando qué datos harían falsa la tesis.
- Kahn, M. E. (2005). *The death toll from natural disasters: The role of income, geography, and institutions*. Review of Economics and Statistics. — Comparación internacional de mortalidad condicional. Leer cómo separa frecuencia de eventos y muertes por evento.
- Cavallo, E., Galiani, S., Noy, I., et al. (2013). *Catastrophic natural disasters and economic growth*. Review of Economics and Statistics. — Efectos sobre el producto con contrafactuales sintéticos. Leer la parte sobre desastres seguidos de cambios políticos radicales.
- Brancati, D. (2007). *Political aftershocks: The impact of earthquakes on intrastate conflict*. Journal of Conflict Resolution. — Terremotos y conflicto interno. Leer junto con [C113](../B15-clima-ecologia-y-energia/C113-sequias-cosechas-y-conflicto.md) y comparar mecanismos.
- Healy, A., Malhotra, N. (2009). *Myopic voters and natural disaster policy*. American Political Science Review. — Incentivos electorales para ayuda frente a preparación. Leer preguntando qué cambiaría en un régimen sin elecciones.
- Lomnitz, C. (1970). *Major earthquakes and tsunamis in Chile during the period 1535 to 1955*. Geologische Rundschau. — Catálogo clásico. Consultar para construir cronologías, atendiendo a cómo se infieren magnitudes históricas.
- Cisternas, M., Atwater, B. F., Torrejón, F., et al. (2005). *Predecessors of the giant 1960 Chile earthquake*. Nature. — Triangulación entre geología y documentos. Leer como modelo de contraste entre archivos.
- Vigny, C., Socquet, A., Peyrat, S., et al. (2011). *The 2010 Mw 8.8 Maule megathrust earthquake of central Chile, monitored by GPS*. Science. — Caracterización física del sismo de 2010. Leer el resumen y la figura de la ruptura.
- Onetto Pavez, M. (2017). *Temblores de tierra en el jardín del Edén. Desastre, memoria e identidad. Chile, siglos XVI-XVIII*. Centro de Investigaciones Diego Barros Arana. — Historia de temblores, memoria e identidad en el Chile colonial. Leer la parte sobre 1647 con la pregunta por los usos de la descripción del daño.
- Walker, C. F. (2008). *Shaky Colonialism: The 1746 Earthquake-Tsunami in Lima, Peru, and Its Long Aftermath*. Duke University Press. — Reconstrucción y conflicto en la Lima borbónica. Leer los capítulos sobre el plan de reconstrucción y sus opositores.
- Healey, M. A. (2011). *The Ruins of the New Argentina: Peronism and the Remaking of San Juan after the 1944 Earthquake*. Duke University Press. — Terremoto, reconstrucción y peronismo. Leer en paralelo con el caso de Chillán.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C114 · Pandemias en la larga duración](../B15-clima-ecologia-y-energia/C114-pandemias-en-la-larga-duracion.md) | [Bloque B15](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C116 · Dioses moralizantes: publicación, retractación y debate →](../B16-replicaciones-y-controversias/C116-dioses-moralizantes.md) |

🧪 **Práctica del bloque B15:** [Laboratorio](../../labs/B15.md) · [Notebook](../../notebooks/B15.md) · [Evaluación](../../evaluacion/B15.md)
