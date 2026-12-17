<!-- nav -->
| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C051 · Sistemas acoplados y equilibrio](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C053 · Monte Carlo e incertidumbre →](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
<!-- /nav -->

# C052 · No linealidad, bifurcación y caos

> **Bloque:** [B09 · Dinámica de sistemas y simulación](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `METODO` — bifurcaciones y caos determinista son resultados matemáticos firmes; la afirmación de que un episodio histórico concreto fue una bifurcación o que la historia es caótica es, en general, una hipótesis mal contrastada.

![Dos plazas con los umbrales de Granovetter: en la primera se suma toda la gente en cadena y en la segunda, por cambiar a una sola persona de umbral 1 a 2, solo sale una](../../assets/diagramas/clases/C052.svg)

<!-- intro -->
> ### 👋 Antes de empezar
>
> **De qué se trata.** De tres palabras que se usan mucho y casi siempre mal: no lineal, bifurcación y caos. La clase explica qué significa cada una de verdad y qué tendrías que observar para poder usarla al hablar de un cambio histórico brusco.
>
> **Piénsalo así.** Le vas cargando libros a una repisa. El primero no hace nada, el décimo la curva un poco y el vigésimo la parte en dos. El último libro no era distinto de los otros: cambió lo que la repisa podía aguantar.
>
> **Al terminar vas a poder** evaluar si alguien que explica una crisis con «se cruzó un umbral» o «fue caótico» está diciendo algo comprobable.
<!-- /intro -->

## 🏛️ Caso de apertura

En 1991 Timur Kuran publicó un artículo sobre una pregunta que atormentaba a la ciencia política del momento: por qué la caída de los regímenes de Europa del Este en 1989 había tomado por sorpresa a casi todos, incluidos especialistas, gobernantes y los propios manifestantes (Kuran, 1991). Su respuesta combinaba la falsificación de preferencias —la gente oculta en público su rechazo al régimen— con un mecanismo de umbrales que Mark Granovetter había formalizado años antes (Granovetter, 1978).

El ejemplo de Granovetter es de una economía notable. Cien personas están en una plaza. Cada una se sumará a un disturbio si ya participan al menos tantas otras como indica su umbral personal. Si los umbrales son 0, 1, 2, 3, y así hasta 99, el primero empieza solo, el segundo se suma porque hay uno, el tercero porque hay dos, y en poco tiempo participan los cien. Ahora cambia **una sola persona**: la que tenía umbral 1 pasa a tener umbral 2. El primero empieza, nadie más cumple su condición y el disturbio consiste en un individuo rompiendo una vidriera.

Las dos poblaciones son casi indistinguibles. Tienen prácticamente el mismo umbral promedio, la misma dispersión, el mismo grado de descontento. Un periódico informaría, en el primer caso, que una multitud de radicales saqueó la plaza y, en el segundo, que un desequilibrado causó daños ante ciudadanos pacíficos. La inferencia desde el resultado agregado hacia las disposiciones de la gente falla por completo.

El caso plantea la promesa y el peligro del bloque. La promesa: hay mecanismos que generan discontinuidades enormes a partir de diferencias pequeñas, de modo que no hace falta postular una causa del tamaño del efecto. El peligro: una vez que se admite esto, **cualquier** acontecimiento brusco puede explicarse después de ocurrido diciendo que se cruzó un umbral que nadie observó. Si el umbral solo se conoce porque hubo estallido, la explicación no prohíbe nada.

Antes de seguir, escribe qué dato, obtenido *antes* de 1989 en cualquier país de la región, habría contado a favor o en contra de que ese país estuviera cerca de un umbral. Si no se te ocurre ninguno, has encontrado el problema central de la clase.

## 🎯 Propósito

Si no se te ocurrió ningún dato anterior a 1989 que hubiera contado a favor o en contra, estás en buena compañía, y tienes delante el problema de la clase. La idea de umbral explica demasiado bien. Permite que una diferencia minúscula produzca una revolución, y por eso mismo permite explicar cualquier revolución después de verla.

Para salir de ahí hay que devolverles el significado a tres palabras que se gastan mucho. Un sistema es **no lineal** cuando dos causas juntas no dan la suma de cada una por separado. Hay una **bifurcación** cuando mover un poco un parámetro cambia qué conductas de largo plazo son posibles. Y hay **caos** cuando un sistema determinista y acotado agranda exponencialmente diferencias ínfimas en el punto de partida. «Sorprendió», «fue un año importante» y «estaba todo desordenado» no quieren decir ninguna de las tres cosas.

Vas a construir con tus manos una ciudad donde la protesta estalla de golpe cuando el agravio sube apenas, y donde después una concesión veinte veces mayor es lo que hace falta para vaciar la calle. Esa asimetría, la histéresis, es valiosa porque prohíbe cosas: se puede ir a buscar y no encontrarla. Al terminar deberías poder leer «el país cruzó un punto de no retorno» y preguntar qué modelo tendría que ser cierto, qué observación lo desmentiría y contra qué explicación más aburrida hay que compararlo.

## 📋 Resultados de aprendizaje

Al finalizar la clase podrás:

1. **Reconocer** no linealidad en una ecuación y en un argumento verbal, incluidos umbrales, saturaciones e interacciones.
2. **Calcular** los equilibrios de un modelo de una variable en función de un parámetro y localizar una bifurcación silla-nodo.
3. **Demostrar** histéresis mediante un barrido ascendente y descendente del parámetro.
4. **Construir** el diagrama de bifurcación del mapa logístico e interpretar la cascada de duplicación de período.
5. **Estimar** un exponente de Lyapunov en un sistema unidimensional y traducirlo a un horizonte de predictibilidad.
6. **Contrastar** la hipótesis de bifurcación con los rivales de choque grande, tendencia acelerada y artefacto de medición.
7. **Redactar** una afirmación histórica sobre umbrales con sus condiciones de refutación.

**Prerrequisitos:** dinámica de sistemas ([C049](../B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)), integración numérica ([C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)) y equilibrios y estabilidad ([C051](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md)). Es útil haber visto series temporales y validación ([C024](../B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)).

## 🧩 Conceptos clave

**No linealidad.** Una relación es no lineal cuando el efecto de un cambio depende de dónde se parte o de lo que valgan otras variables: la segunda hora extra no rinde igual que la primera, y un descontento que se suma a otro puede multiplicar en vez de sumar. Se reconoce en las ecuaciones por productos entre variables, potencias, saturaciones o umbrales, y en términos formales porque la función no cumple $f(x+y)=f(x)+f(y)$. Ojo con la confusión más común: una serie que crece muchísimo no es por eso no lineal en sus causas, porque puede estar respondiendo de manera lineal a una causa que creció muchísimo.

**Bifurcación.** Es el momento en que, al mover un parámetro, el repertorio de conductas posibles del sistema cambia de naturaleza: aparecen o desaparecen equilibrios, o uno estable se vuelve inestable. Lo decisivo es que exista un valor crítico del parámetro a cuyos lados el mapa de trayectorias es distinto. La caída de un gobierno, por decisiva que haya sido, no es una bifurcación por ese solo hecho; lo sería si un parámetro lento hubiese eliminado el equilibrio en que ese gobierno se sostenía.

**Bifurcación silla-nodo (pliegue).** Es la forma más simple y más útil para pensar colapsos: un equilibrio estable y uno inestable se acercan, se funden y desaparecen. Se reconoce porque en el punto crítico se anulan a la vez la tasa de cambio y su derivada respecto del estado ($f(x,\mu)=0$ y $\partial f/\partial x=0$). No es lo mismo que un equilibrio que se mueve con el parámetro, por rápido que lo haga: el pliegue lo hace desaparecer, no desplazarse.

**Histéresis.** Es la dependencia del camino: con el mismo valor del parámetro, el sistema está en un estado si llegó subiendo y en otro si llegó bajando. Se detecta barriendo el parámetro en los dos sentidos y comparando; si hay un intervalo donde los estados difieren, hay histéresis. No es la simple lentitud en recuperarse: una economía que tarda en volver por pura inercia acaba en el mismo estado si se le da tiempo, y eso no es histéresis en sentido estricto.

**Caos determinista.** Es una conducta que nunca se repite, que permanece acotada, y que sin embargo sale de reglas completamente deterministas, porque diferencias mínimas en el punto de partida se agrandan sin freno. La prueba formal es que el mayor exponente de Lyapunov sea positivo. Una serie irregular producida por choques aleatorios sobre un sistema estable puede parecer caótica sin serlo: su desorden viene de fuera y no de la estructura.

**Exponente de Lyapunov.** Mide con qué rapidez se separan dos trayectorias que partieron casi juntas. Si una diferencia inicial $\delta_0$ crece como $\delta_0e^{\lambda t}$, ese $\lambda$ es el exponente: positivo, y las trayectorias se alejan exponencialmente; negativo, y se juntan. No sirve para describir cualquier divergencia: que dos economías se separen durante un siglo no es un exponente de Lyapunov, porque no partieron del mismo sistema ni recibieron los mismos choques.

## 📖 Desarrollo

### De dónde vienen estas ideas

En 1963 Edward Lorenz, meteorólogo del MIT, publicó el análisis de un sistema de tres ecuaciones diferenciales que simplificaba la convección atmosférica (Lorenz, 1963). El sistema era determinista, sus soluciones permanecían acotadas y, sin embargo, nunca se repetían, y dos corridas que partían de estados casi idénticos terminaban sin relación alguna entre sí. Doce años después, Tien-Yien Li y James Yorke dieron nombre matemático al fenómeno en un artículo sobre funciones de un intervalo en sí mismo (Li y Yorke, 1975), y en 1976 Robert May mostró a un público amplio de científicos que una ecuación de crecimiento poblacional de una línea contenía equilibrios, ciclos y caos (May, 1976). Mitchell Feigenbaum descubrió poco después que el camino hacia el caos por duplicación de período obedece constantes numéricas compartidas por familias enteras de ecuaciones (Feigenbaum, 1978).

El impacto intelectual fue romper una asociación que parecía obvia: determinismo implicaba predictibilidad. Para los historiadores, la idea resonó con una preocupación antigua sobre contingencia y pequeñas causas. John Lewis Gaddis la incorporó a su reflexión sobre el método histórico en *The Landscape of History* (Gaddis, 2002). Esa resonancia es legítima como analogía y peligrosa como argumento; la sección sobre si la historia es caótica explica por qué.

### Silla-nodo: cómo desaparece un orden

La bifurcación más útil para pensar colapsos es también la más simple. Sea

$$
\frac{dx}{dt}=\mu-x^2.
$$

Si $\mu>0$, hay dos equilibrios: $x=+\sqrt{\mu}$, estable, y $x=-\sqrt{\mu}$, inestable. Si $\mu$ disminuye, ambos se acercan. En $\mu=0$ se funden. Para $\mu<0$ no hay ningún equilibrio y $x$ cae sin detenerse.

Lee lo que esto implica si $x$ es la capacidad de un Estado y $\mu$ una base fiscal que se erosiona lentamente. Durante décadas, $\mu$ baja y la capacidad de equilibrio baja poco a poco, sin nada alarmante. Luego, en un intervalo pequeño de $\mu$, el equilibrio deja de existir y la capacidad se desploma. **La causa fue gradual y el efecto fue súbito**, sin ningún choque. Además, la velocidad de retorno al equilibrio estable es $2\sqrt{\mu}$, que tiende a cero al acercarse al pliegue: el sistema se vuelve perezoso antes de caer. Ese hecho es la base de las señales de alerta temprana de [C087](../B09-dinamica-de-sistemas-y-simulacion/C087-senales-de-alerta-temprana-y-puntos-de-inflexion.md).

Un ejemplo clásico con más estructura es el modelo de brotes del gusano del abeto de Ludwig, Jones y Holling (Ludwig et al., 1978), donde el bosque crece lentamente y, al cruzar cierta madurez, la población del insecto salta de un equilibrio bajo a uno de plaga. Marten Scheffer y colaboradores reunieron después evidencia de cambios de régimen de este tipo en lagos, arrecifes, desiertos y otros ecosistemas (Scheffer et al., 2001). En ecología, donde hay experimentos y réplicas, el concepto ha podido contrastarse de maneras que en historia rara vez están disponibles.

### Histéresis: por qué deshacer la causa no deshace el efecto

Cuando un sistema tiene dos pliegues, aparece un intervalo del parámetro con dos equilibrios estables, uno alto y uno bajo, separados por uno inestable. El ejemplo estándar es

$$
\frac{dx}{dt}=\mu+x-x^3,
$$

que tiene tres equilibrios cuando $|\mu|<2/(3\sqrt{3})\approx 0{,}385$ y uno solo fuera de ese intervalo. Si se parte del equilibrio bajo y se sube $\mu$ lentamente, el sistema permanece abajo hasta $\mu\approx 0{,}385$ y entonces salta. Si después se baja $\mu$, no vuelve en 0,385: permanece arriba hasta $\mu\approx -0{,}385$.

La traducción política es potente: revertir la política que precedió a una crisis puede no revertir la crisis, y restaurar las condiciones económicas anteriores a una guerra civil puede no restaurar la paz. También es contrastable en principio: la histéresis predice que, al mismo valor de la variable causal, el estado del sistema dependerá de si se llegó subiendo o bajando. Esa predicción puede buscarse en paneles.

### La cascada: el mapa logístico

Para ver el caos basta una recurrencia:

$$
x_{t+1}=r\,x_t(1-x_t),\qquad x_t\in[0,1],\quad 0<r\le 4.
$$

Para $1<r<3$ la sucesión converge a $x^*=1-1/r$. En $r=3$ ese equilibrio pierde estabilidad y aparece un ciclo de período 2. Cerca de $r\approx 3{,}449$ el ciclo se duplica a período 4, cerca de $3{,}544$ a período 8, y las duplicaciones se acumulan hacia $r\approx 3{,}5699$. Más allá hay regiones caóticas intercaladas con ventanas periódicas, la más ancha de período 3, que comienza en $r=1+\sqrt{8}\approx 3{,}828$.

Dos observaciones para quien estudia lo social. La primera: la relación entre parámetro y predictibilidad no es monótona, porque dentro del régimen caótico reaparecen ciclos ordenados. La segunda: esta riqueza se obtiene en tiempo discreto con una variable; en tiempo continuo se necesitan al menos tres variables, o un retraso, para tener caos. Trasladar la conducta del mapa a un proceso que se ha modelado en tiempo continuo con dos variables es un error.

### Medir la divergencia

El exponente de Lyapunov de un mapa $x_{t+1}=f(x_t)$ se estima promediando a lo largo de una trayectoria el logaritmo del factor local de estiramiento:

$$
\lambda=\lim_{n\to\infty}\frac{1}{n}\sum_{t=0}^{n-1}\ln|f'(x_t)|.
$$

Para el mapa logístico, $f'(x)=r(1-2x)$. Con $r=4$ el valor exacto es $\lambda=\ln 2\approx 0{,}693$: en promedio, la incertidumbre se duplica en cada paso.

De $\lambda$ sale un horizonte. Si el estado inicial se conoce con error $\delta_0$ y la predicción deja de ser útil cuando el error alcanza $\Delta$, el horizonte es aproximadamente

$$
T\approx\frac{1}{\lambda}\ln\frac{\Delta}{\delta_0}.
$$

La dependencia logarítmica es la mala noticia: **mejorar la medición inicial en un factor mil añade unos diez pasos** cuando $\lambda=\ln 2$. En un sistema caótico, la inversión en datos compra horizonte muy lentamente.

### ¿Es caótica la historia?

No lo sabemos, y hay razones para pensar que la pregunta, así formulada, no puede contestarse con los datos disponibles. Distinguir caos de dinámica estable con ruido requiere, en la práctica, series largas, de una misma variable bien medida, en un sistema cuyas reglas no cambien. La ecología, con mejores series que la historia para este propósito, ha discutido durante décadas si las poblaciones naturales son caóticas; la revisión de Hastings y colaboradores, entre ellos Peter Turchin antes de su giro hacia la historia, es una buena muestra de lo difícil que resulta incluso allí (Hastings et al., 1993). Una serie histórica de dos siglos con cambios de definición, de territorio y de régimen de registro no permite estimar un exponente de Lyapunov creíble.

Conviene añadir un punto lógico. Si la historia fuera caótica, la predicción puntual a largo plazo sería imposible, pero de la imposibilidad de predecir no se infiere el caos. Los choques exógenos, la reflexividad de los actores y el simple desconocimiento de los mecanismos bastan para hacer impredecible un proceso.

### Cuatro rivales para un salto

Cuando una serie histórica muestra un cambio brusco, la bifurcación es una de al menos cuatro explicaciones, y el trabajo consiste en ponerlas a competir.

```mermaid
flowchart TD
    A[Cambio brusco observado] --> B{"¿Cambió la forma de medir?"}
    B -->|Sí| C[Artefacto de medición]
    B -->|No| D{"¿Hubo un choque externo de gran magnitud?"}
    D -->|Sí| E[Respuesta a choque grande]
    D -->|No| F{"¿Se movió una causa lenta antes del salto?"}
    F -->|No| G[Mecanismo no identificado]
    F -->|Sí| H{"¿Al revertir la causa vuelve el estado?"}
    H -->|Vuelve en el mismo valor| I[Respuesta no lineal reversible]
    H -->|No vuelve o vuelve mucho después| J[Candidato a bifurcación con histéresis]
    J --> K[Buscar bimodalidad y pérdida de resiliencia]
```

El **artefacto de medición** es el más humilde y uno de los más frecuentes: cambió la definición de desempleo, se creó una oficina de estadística, se abrió un archivo. El **choque grande** no necesita no linealidad: una invasión explica un colapso fiscal sin pliegue alguno. La **respuesta no lineal reversible** —una función empinada pero de valor único— produce saltos aparentes sin histéresis. La **bifurcación con histéresis** es la hipótesis más fuerte y hace las predicciones más arriesgadas: estados intermedios raros, dependencia del camino y pérdida de velocidad de recuperación antes del salto.

### Frontera: modelos con umbrales y datos

La investigación actual sobre protesta, contagio y colapso usa extensamente modelos de umbral sobre redes ([C056](../B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md), [C108](../B14-guerra-revolucion-y-colapso/C108-contagio-regional-y-olas-de-protesta.md)), y la cuestión empírica se ha desplazado hacia cómo medir umbrales sin inferirlos del resultado. Hay estrategias prometedoras: encuestas que preguntan por disposición condicional a participar, registros de adopción con información sobre cuántos contactos habían adoptado antes, experimentos en plataformas. Cada una tiene problemas serios —homofilia, choques comunes, validez externa— y ninguna autoriza hoy a anunciar que un país está «cerca de su punto crítico». Esa frase, pronunciada sobre un caso vivo, debería venir siempre acompañada de la pregunta por la tasa de falsas alarmas.

## 🧮 Ejemplo trabajado

![Curva de histéresis de la ciudad ficticia: la protesta salta cuando el agravio sube a 0,013 y solo vuelve a la calma cuando baja hasta menos 0,255](../../assets/diagramas/clases/C052-ejemplo.svg)

Construyamos la versión continua más simple del argumento de umbrales y encontremos su pliegue a mano. Todo es **ficticio**. Sea $x$ la fracción de la población de una ciudad que participa en protestas y $\mu$ el nivel de agravio, un parámetro lento. La participación deseada tiene un componente directo por agravio y uno de imitación que se activa con fuerza cuando ya participa bastante gente. La participación efectiva se ajusta hacia la deseada:

$$
\frac{dx}{dt}=F(x,\mu)=\mu+\frac{0{,}8\,x^2}{x^2+0{,}04}-x.
$$

El término fraccionario vale cero sin participantes, 0,4 cuando participa el 20 % y se acerca a 0,8 con participación masiva.

**Paso 1. Reescribir la condición de equilibrio.** $F=0$ equivale a

$$
\mu=h(x)\equiv x-\frac{0{,}8\,x^2}{x^2+0{,}04}.
$$

Este truco evita resolver una cúbica: para cada participación $x$, $h(x)$ da el agravio que la sostendría como equilibrio.

**Paso 2. Tabular $h(x)$.**

| $x$ | 0,02 | 0,05 | 0,08 | 0,10 | 0,15 | 0,20 | 0,30 | 0,50 | 0,70 | 0,80 | 0,90 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $h(x)$ | 0,012 | 0,003 | −0,030 | −0,060 | −0,138 | −0,200 | −0,254 | −0,190 | −0,040 | 0,048 | 0,138 |

**Paso 3. Leer los equilibrios.** Para $\mu=0$, la recta horizontal corta la curva cerca de $x=0$, otra vez entre 0,05 y 0,08 y otra entre 0,70 y 0,80. Las soluciones exactas salen de $x(x^2-0{,}8x+0{,}04)=0$: son $x=0$, $x\approx 0{,}054$ y $x\approx 0{,}746$. Hay calma, un umbral inestable y movilización masiva.

**Paso 4. Determinar estabilidad.** Un equilibrio es estable cuando $\partial F/\partial x<0$, es decir, cuando $h'(x)>0$. Las ramas crecientes de la tabla son estables y la decreciente, inestable. Así, $x=0$ es estable, $x\approx 0{,}054$ es inestable y $x\approx 0{,}746$ es estable. Para $\mu=0$, una protesta que reúna de golpe a más del 5,4 % de la ciudad escala hasta el 75 %; una que reúna al 4 % se disuelve.

**Paso 5. Localizar los pliegues.** Ocurren donde $h'(x)=0$. Como

$$
h'(x)=1-\frac{0{,}064\,x}{(x^2+0{,}04)^2},
$$

hay que resolver $(x^2+0{,}04)^2=0{,}064x$. Por tanteo, se anula cerca de $x\approx 0{,}026$ y de $x\approx 0{,}309$. Los valores correspondientes del parámetro son $h(0{,}026)\approx 0{,}013$ y $h(0{,}309)\approx -0{,}255$.

**Paso 6. Interpretar el intervalo.** Para $\mu$ entre aproximadamente $-0{,}255$ y $0{,}013$ coexisten la calma y la movilización. Si el agravio sube lentamente desde valores bajos, la ciudad permanece en calma hasta $\mu\approx 0{,}013$ y entonces la participación salta de cerca del 3 % a cerca del 76 %.

**Paso 7. Intentar deshacer.** El gobierno cede y reduce el agravio a $\mu=0$, por debajo del valor que desencadenó el salto. La participación baja apenas, a 0,746. Incluso con $\mu=-0{,}15$ sigue por encima de la mitad. Solo vuelve a la calma cuando $\mu$ cae bajo $-0{,}255$. **Para terminar la movilización hizo falta una concesión unas veinte veces mayor que el agravio que la inició.**

**Paso 8. Escribir qué refutaría el modelo aplicado a un caso.** Tres observaciones: participación estable y prolongada en niveles intermedios, alrededor del 20 o 30 %, con agravio constante, que el modelo declara inestables; desmovilización inmediata y completa tras una concesión pequeña, que contradice la histéresis; y episodios de igual agravio inicial que escalan siempre o nunca, independientemente del tamaño de la convocatoria inicial, que contradicen la existencia del umbral inestable.

## 💻 Práctica en código

El laboratorio hace el barrido de ida y vuelta del ejemplo trabajado y después calcula el exponente de Lyapunov del mapa logístico para varios valores de $r$. Datos **sintéticos**, solo biblioteca estándar.

```python
import math

def F(x, mu):
    return mu + 0.8 * x * x / (x * x + 0.04) - x

def relajar(x, mu, h=0.05, pasos=40000):
    for _ in range(pasos):
        dx = F(x, mu)
        nuevo = min(1.0, max(0.0, x + h * dx))
        if abs(nuevo - x) < 1e-11:
            break
        x = nuevo
    return x

agravios = [i / 100 for i in range(-32, 9, 2)]
x, subida = 0.0, {}
for mu in agravios:
    x = relajar(x, mu)
    subida[mu] = x
bajada = {}
for mu in reversed(agravios):
    x = relajar(x, mu)
    bajada[mu] = x

print("agravio   subiendo   bajando")
for mu in agravios:
    marca = "  <- dos estados" if abs(subida[mu] - bajada[mu]) > 0.05 else ""
    print(f"{mu:6.2f}   {subida[mu]:7.3f}   {bajada[mu]:7.3f}{marca}")

def lyapunov(r, x=0.2137, descarte=2000, n=20000):
    for _ in range(descarte):
        x = r * x * (1 - x)
    s = 0.0
    for _ in range(n):
        s += math.log(max(abs(r * (1 - 2 * x)), 1e-300))
        x = r * x * (1 - x)
    return s / n

print("\n   r    lyapunov   regimen")
for r in (2.8, 3.2, 3.5, 3.7, 3.835, 4.0):
    l = lyapunov(r)
    print(f"{r:6.3f}  {l:8.3f}   {'caotico' if l > 0.01 else 'ordenado'}")

a, b, t = 0.3, 0.3 + 1e-10, 0
while abs(a - b) < 0.1:
    a, b, t = 4 * a * (1 - a), 4 * b * (1 - b), t + 1
print(f"\nerror inicial 1e-10 -> error 0,1 en {t} pasos; "
      f"prediccion teorica ~ {math.log(0.1 / 1e-10) / math.log(2):.0f}")
```

En la primera tabla, busca el tramo marcado con dos estados: es el intervalo de histéresis. Con agravios idénticos, la columna de subida muestra una ciudad en calma y la de bajada una ciudad movilizada. En la segunda, el exponente es negativo en los regímenes de equilibrio o ciclo y positivo en los caóticos; fíjate en $r=3{,}835$, que cae dentro de la ventana de período 3 y vuelve a ser ordenado aunque sea mayor que 3,7. La última línea compara el horizonte observado de predictibilidad con la fórmula logarítmica.

Extensiones. Primera: repite el barrido con el 0,8 del término de imitación reducido a 0,3 y comprueba que la histéresis desaparece: la misma forma funcional, con imitación débil, da una respuesta de valor único. Segunda: añade ruido pequeño en cada paso de `relajar` y observa cómo se adelanta el salto de subida. Tercera: genera una serie estable con ruido, $x_{t+1}=0{,}7x_t+\varepsilon_t$, ponla junto a una caótica de $r=3{,}7$ y pide a un compañero que diga, mirando solo los gráficos, cuál es cuál.

## ⚖️ Qué sostiene la evidencia y qué no

Sobre los hechos matemáticos no hay duda: existen las bifurcaciones silla-nodo, hay histéresis en sistemas con dos pliegues, el mapa logístico es caótico y un exponente positivo hace perder la predictibilidad puntual. También está bien establecido que un mecanismo de umbral puede producir resultados agregados muy distintos a partir de poblaciones casi idénticas, como en la plaza de Granovetter.

Lo que se sabe del mundo es más modesto. Hay evidencia sólida de cambios de régimen en ecosistemas, y evidencia sugerente de complementariedades fuertes en la participación política, de modo que algunos sistemas socioecológicos y algunos procesos de movilización son compatibles con equilibrios múltiples. «Compatible con» es la expresión exacta, porque en historia rara vez se puede descartar a los rivales: el choque grande o la causa omitida.

Se discute cuánto aporta la teoría de umbrales a explicar revoluciones concretas. Sus defensores dicen que resuelve la paradoja de la sorpresa. Sus críticos responden que, sin una medición independiente de los umbrales, explica igual que haya revolución y que no la haya, y que puede desviar la atención de las organizaciones, las coaliciones y las fuerzas armadas, que sí son observables ([C105](../B14-guerra-revolucion-y-colapso/C105-teorias-de-la-revolucion-en-cuatro-generaciones.md)).

Donde la evidencia es más débil es en el caos: las series históricas o sociales agregadas son cortas, ruidosas y no estacionarias, y las pruebas disponibles tienen poco poder en esas condiciones. De ahí no se sigue que la historia sea impredecible porque sea caótica, ni que toda crisis brusca sea una bifurcación, ni que la sensibilidad a las condiciones iniciales vuelva decisivo cualquier detalle anecdótico. Tampoco autoriza a diagnosticar, por analogía, que un país actual está cerca de un punto crítico.

## 🌎 Desde Chile y América Latina

El estallido social chileno de octubre de 2019 es, para muchos estudiantes del programa, el caso que vuelve urgente esta clase. Un alza de treinta pesos en la tarifa del metro de Santiago fue seguida de evasiones masivas organizadas por estudiantes secundarios, de una escalada en pocos días y, el 25 de octubre, de una de las manifestaciones más grandes de la historia del país. La desproporción aparente entre detonante y respuesta invita a la lectura de umbral, y la consigna que circuló —no eran treinta pesos, eran treinta años— invita a la lectura de parámetro lento.

Practica con el diagrama de rivales antes de adherir. ¿Cambió la medición? No en lo esencial: las movilizaciones están documentadas por fuentes múltiples. ¿Hubo un choque externo grande? El alza fue pequeña, pero la respuesta policial y la declaración de estado de emergencia fueron choques considerables y posteriores al inicio, de modo que parte de la escalada puede ser reacción a la represión. ¿Se movió una causa lenta? Hay candidatos documentados con anterioridad, entre ellos percepciones de desigualdad de trato y de abuso recogidas por el informe *Desiguales* del PNUD (Programa de las Naciones Unidas para el Desarrollo, 2017). ¿Hubo histéresis? La pregunta es empíricamente difícil, porque la pandemia de 2020 intervino sobre la movilización. Un peritaje honesto concluye que la lectura de umbral es compatible con los hechos y que los datos agregados no la separan de una combinación de causa lenta, represión y coordinación.

La historia chilena anterior ofrece otro terreno para la discusión sobre puntos sin retorno. Arturo Valenzuela analizó el quiebre democrático de 1973 como un proceso en el que la erosión del centro político y una secuencia de decisiones fueron estrechando las salidas institucionales, con insistencia explícita en que el desenlace no estaba determinado de antemano (Valenzuela, 1978). Es un buen texto para preguntar qué parte de su argumento se dejaría escribir como un pliegue —la desaparición gradual de un equilibrio de compromiso— y qué parte es agencia en momentos concretos, que un parámetro lento no captura.

A escala regional, las hiperinflaciones latinoamericanas de los años ochenta plantean la versión económica del problema de la histéresis. Tras episodios extremos, la dolarización de contratos y ahorros persistió en varios países mucho después de que la inflación bajara. Esa persistencia tras revertir la causa es exactamente la firma que la teoría predice, y también admite explicaciones rivales, como la credibilidad baja de la política futura, que es una variable y no un equilibrio. Elegir entre ambas es un proyecto de tesis razonable.

## 🛠️ Taller y ejercicios

**Taller: el peritaje de un umbral.** Encuentra un ensayo, un artículo o una columna que explique un cambio brusco en América Latina hablando de umbrales, puntos de quiebre o caos, y hazle un peritaje de unas tres páginas. Reescribe la afirmación sin metáforas. Di qué modelo mínimo tendría que ser cierto. Recorre los cuatro rivales del diagrama con la evidencia que puedas reunir, formula dos predicciones arriesgadas de la versión con bifurcación y propón una redacción del párrafo original que sí defenderías. La última línea es la fuente concreta que irías a buscar primero. Si lo haces con otras personas, peritan el mismo texto por separado y comparan en qué nodo del diagrama se separaron.

**Ejercicio 1 (básico).** Para $dx/dt=\mu-x^2$, calcula los equilibrios y su estabilidad con $\mu=4$, $\mu=0{,}25$ y $\mu=-1$. ¿Cuál es el tiempo característico de retorno en los dos primeros casos?

<details>
<summary>Solución</summary>

Con $\mu=4$ hay equilibrios en $x=2$ (estable, porque la derivada $-2x$ vale $-4$) y $x=-2$ (inestable); el tiempo de retorno es $1/4=0{,}25$. Con $\mu=0{,}25$ los equilibrios son $0{,}5$ (estable, derivada $-1$) y $-0{,}5$ (inestable); el tiempo de retorno es 1. Con $\mu=-1$ no hay equilibrios. Al acercarse al pliegue, el retorno se hizo cuatro veces más lento: es el enlentecimiento crítico.

</details>

**Ejercicio 2 (básico-intermedio).** En el ejemplo de los cien umbrales de Granovetter, supón que los umbrales son 0, 1, 2, …, 99, salvo que la persona de umbral 50 pasa a tener umbral 60. ¿Cuántas personas participan al final?

<details>
<summary>Solución</summary>

La cascada avanza normalmente hasta que participan las 50 personas con umbrales 0 a 49. La siguiente persona disponible tiene umbral 51, porque la de 50 ahora exige 60. Con 50 participantes, nadie más cumple su condición, así que el proceso se detiene en 50. Obsérvese que la misma modificación aplicada a la persona de umbral 98, cambiándola a 99, detendría la cascada en 98: el efecto de un cambio individual depende de dónde cae en la distribución.

</details>

**Ejercicio 3 (intermedio).** Verifica a mano que para el mapa logístico con $r=2{,}5$ el equilibrio es estable y calcula el exponente de Lyapunov.

<details>
<summary>Solución</summary>

El equilibrio es $x^*=1-1/2{,}5=0{,}6$. La derivada allí es $r(1-2x^*)=2{,}5\cdot(-0{,}2)=-0{,}5$, con módulo menor que 1, de modo que es estable, con acercamiento alternante. Como la trayectoria converge a $x^*$, el promedio de $\ln|f'(x_t)|$ tiende a $\ln 0{,}5\approx -0{,}693$. El exponente es negativo: las diferencias iniciales se reducen a la mitad en cada paso.

</details>

**Ejercicio 4 (intermedio-avanzado).** Un sistema caótico tiene $\lambda=0{,}4$ por año. Se considera inútil una predicción con error superior a 0,2. Calcula el horizonte con error inicial 0,01 y con error inicial 0,0001, e interpreta para una política de inversión en datos.

<details>
<summary>Solución</summary>

Con $\delta_0=0{,}01$, $T\approx\ln(20)/0{,}4\approx 7{,}5$ años. Con $\delta_0=0{,}0001$, $T\approx\ln(2000)/0{,}4\approx 19$ años. Mejorar la medición cien veces multiplicó el horizonte por unas 2,5. Si el sistema fuera realmente caótico, a partir de cierto punto convendría invertir en seguimiento frecuente, que reinicia el reloj, antes que en precisión inicial.

</details>

**Ejercicio 5 (avanzado).** Diseña, con un panel hipotético de ciudades, una prueba que distinga histéresis de inercia simple en la participación en protestas tras una reducción del desempleo. Indica la predicción de cada hipótesis y un factor de confusión.

<details>
<summary>Solución</summary>

Se comparan ciudades que alcanzan el mismo nivel de desempleo por dos caminos: subiendo desde abajo o bajando desde un máximo. La inercia simple predice que la diferencia de participación entre ambos grupos se reduce hacia cero a medida que se deja pasar más tiempo en ese nivel, a una tasa estimable. La histéresis predice que la diferencia persiste con magnitud apreciable para horizontes largos y que la distribución de participación es bimodal. Un factor de confusión serio es que las ciudades que tuvieron un máximo de desempleo pueden haber desarrollado organizaciones sindicales o barriales permanentes, o diferir desde antes en ellas; habría que medir densidad organizativa previa o usar variación exógena en el desempleo.

</details>

## ⚠️ Errores frecuentes

**Llamar bifurcación a cualquier fecha importante.** La palabra designa un cambio en la estructura de equilibrios producido por un parámetro. Sin parámetro identificado ni equilibrios descritos, es un sinónimo decorativo de coyuntura.

**Inferir el umbral desde el estallido.** Si la única evidencia de que se cruzó un umbral es que ocurrió aquello que el umbral debía explicar, el argumento es circular.

**Confundir irregularidad con caos.** Un proceso lineal y estable golpeado por choques produce series tan irregulares como se quiera. La irregularidad visual no tiene valor diagnóstico.

**Trasladar resultados de tiempo discreto a tiempo continuo.** La cascada del mapa logístico no tiene análogo en una ecuación diferencial de una variable. Antes de citar el mapa, comprueba qué clase de modelo corresponde al proceso, con la disciplina de [C050](../B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md).

**Buscar la bifurcación con un solo barrido.** Partir siempre de la misma condición inicial puede ocultar el segundo equilibrio. Barre en ambos sentidos y desde varias condiciones iniciales.

**Concluir fatalismo o voluntarismo.** Que exista un pliegue no implica que la caída fuera inevitable, porque el parámetro lento puede responder a decisiones; que exista sensibilidad no implica que cualquier actor pudiera cambiarlo todo.

## ✅ Autoevaluación y rúbrica

Piensa en la última vez que leíste que algo «estalló». Con ese episodio en mente, prueba si puedes resolver lo siguiente:

1. Distingue no linealidad, bifurcación y caos con un ejemplo que tenga la primera propiedad y ninguna de las otras dos.
2. ¿Por qué en una bifurcación silla-nodo una causa gradual puede producir un efecto súbito?
3. En el ejemplo trabajado, ¿por qué la concesión necesaria para desmovilizar es mucho mayor que el agravio que movilizó?
4. ¿Qué significa que el horizonte de predicción dependa logarítmicamente del error inicial?
5. Enumera los cuatro rivales para explicar un salto en una serie histórica y la evidencia que descartaría cada uno.
6. Reescribe la frase «el país llegó a un punto de no retorno» de manera que pueda ser falsa.

El peritaje se evalúa con esta rúbrica:

| Criterio | Peso | Insuficiente | Logrado | Destacado |
|---|---|---|---|---|
| Reconstrucción del modelo mínimo | 25 % | Conserva la metáfora | Identifica variable, parámetro y equilibrios | Escribe la ecuación y su intervalo biestable |
| Comparación con rivales | 30 % | No considera alternativas | Recorre los cuatro rivales | Asigna fuentes concretas a cada uno |
| Predicciones arriesgadas | 20 % | Predicciones compatibles con todo | Dos predicciones refutables | Indica dónde buscar el dato |
| Uso técnico del vocabulario | 10 % | Sinónimos de sorpresa | Uso correcto | Señala los límites de cada término |
| Redacción final | 15 % | Sobreafirma | Defendible | Defendible y legible para un público amplio |

<!-- resumen -->
> ### 🎒 En pocas palabras
>
> - No lineal: el efecto de una causa depende de dónde partes o de qué más está pasando.
> - Bifurcación: un cambio gradual en una condición cambia los finales posibles.
> - Caos: diferencias minúsculas al inicio terminan en trayectorias muy distintas.
> - Que una serie se vea desordenada no prueba que sea caótica.
> - Si la única prueba del umbral es el estallido, el argumento es circular.
>
> **Si te quedas con una sola idea:** importante, sorprendente y desordenado no son sinónimos de bifurcación, no lineal y caótico.
>
> 💡 **Tip:** Hazte una tarjeta con las tres palabras y un ejemplo tuyo para cada una. Si puedes inventar el ejemplo, ya entendiste.
<!-- /resumen -->

## 📗 Lecturas y fuentes

- Kuran, T. (1991). *Now out of never: The element of surprise in the East European revolution of 1989*. World Politics. — El argumento de falsificación de preferencias y umbrales aplicado a 1989. Leer preguntando qué se podría haber medido antes.
- Granovetter, M. (1978). *Threshold models of collective behavior*. American Journal of Sociology. — Formulación clásica de los modelos de umbral. Leer el ejemplo del disturbio y la discusión sobre inferir preferencias desde resultados.
- Lorenz, E. N. (1963). *Deterministic nonperiodic flow*. Journal of the Atmospheric Sciences. — Artículo fundacional sobre caos en un sistema de tres variables. La introducción es accesible.
- Li, T.-Y., Yorke, J. A. (1975). *Period three implies chaos*. The American Mathematical Monthly. — Resultado matemático que dio nombre al fenómeno. Lectura opcional para quien tenga formación matemática.
- May, R. M. (1976). *Simple mathematical models with very complicated dynamics*. Nature. — La mejor introducción breve al mapa logístico. Leer entero antes del laboratorio.
- Feigenbaum, M. J. (1978). *Quantitative universality for a class of nonlinear transformations*. Journal of Statistical Physics. — Universalidad en la cascada de duplicación de período. Lectura avanzada.
- Ludwig, D., Jones, D. D., Holling, C. S. (1978). *Qualitative analysis of insect outbreak systems: The spruce budworm and forest*. Journal of Animal Ecology. — Ejemplo modelo de pliegues e histéresis con variable lenta. Muy recomendable.
- Scheffer, M., Carpenter, S., Foley, J. A., et al. (2001). *Catastrophic shifts in ecosystems*. Nature. — Síntesis de evidencia sobre cambios de régimen. Leer preguntando qué tipo de evidencia tendría análogo histórico.
- Hastings, A., Hom, C. L., Ellner, S., Turchin, P., Godfray, H. C. J. (1993). *Chaos in ecology: Is mother nature a strange attractor?* Annual Review of Ecology and Systematics. — Revisión de las dificultades para detectar caos en datos. Leer la parte metodológica.
- Gaddis, J. L. (2002). *The Landscape of History: How Historians Map the Past*. Oxford University Press. — Un historiador ante la complejidad y el caos. Leer con atención a dónde termina la analogía.
- Valenzuela, A. (1978). *The Breakdown of Democratic Regimes: Chile*. Johns Hopkins University Press. — Análisis del quiebre de 1973. Leer separando causas lentas de decisiones.
- Programa de las Naciones Unidas para el Desarrollo (2017). *Desiguales: orígenes, cambios y desafíos de la brecha social en Chile*. Uqbar Editores. — Diagnóstico de la desigualdad chilena publicado antes del estallido. Leer los capítulos sobre percepciones y trato.

## 🔗 Navegación

| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |
|:--|:--:|--:|
| [← C051 · Sistemas acoplados y equilibrio](../B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md) | [Bloque B09](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md) | [C053 · Monte Carlo e incertidumbre →](../B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md) |

🧪 **Práctica del bloque B09:** [Laboratorio](../../labs/B09.md) · [Notebook](../../notebooks/B09.md) · [Evaluación](../../evaluacion/B09.md)
