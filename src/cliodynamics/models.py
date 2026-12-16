"""Modelos transparentes y validaciones básicas, sin dependencias externas."""
import math
import random
from collections import defaultdict

def growth(initial, rate, periods):
    """Crecimiento discreto; tasa en fracción por período.

    Pregunta: si algo crece siempre al mismo porcentaje, ¿cuánto habrá
    después de cierto número de períodos?

    Entradas:
        initial: cantidad inicial (no negativa).
        rate: tasa por período como fracción (0.02 significa 2 %).
        periods: número de períodos transcurridos (no negativo).
    Salida:
        La cantidad final, initial * (1 + rate) ** periods.
    Supuestos:
        La tasa es constante y el crecimiento es compuesto: cada período
        crece también lo acumulado en los anteriores. No hay ningún límite.
    """
    # Una tasa de -1 es perderlo todo (-100 %); por debajo de eso no tiene sentido.
    if initial < 0 or rate < -1 or periods < 0:
        raise ValueError("Parámetros de crecimiento inválidos")
    # (1 + rate) es el factor de un período; la potencia lo aplica `periods` veces.
    return initial * (1 + rate) ** periods

def population_balance(population, births, deaths, immigration, emigration):
    """Stock final de población con flujos del mismo intervalo.

    Pregunta: conociendo cuánta gente había y cuánta entró y salió,
    ¿cuánta hay al final?

    Entradas:
        population: personas al comienzo (un stock: se mide en un instante).
        births, deaths, immigration, emigration: flujos, es decir, personas
            contadas a lo largo del intervalo.
    Salida:
        Personas al final del intervalo.
    Supuestos:
        Los cuatro flujos cubren el mismo intervalo y la misma población, y
        no hay otras entradas o salidas (cambios de frontera, por ejemplo).
    """
    # Los flujos se entregan como conteos: el signo lo pone la fórmula, no el dato.
    if min(population, births, deaths, immigration, emigration) < 0:
        raise ValueError("Stocks y flujos deben ser no negativos")
    # Ecuación contable: lo que entra suma y lo que sale resta.
    result = population + births - deaths + immigration - emigration
    # Cada dato puede ser válido por separado y, aun así, ser incoherentes en conjunto.
    if result < 0:
        raise ValueError("Stock final imposible")
    return result

def gini(values):
    """Gini para ingresos no negativos y suma positiva; O(n log n).

    Pregunta: ¿qué tan desigualmente está repartido un total entre personas?

    Entradas:
        values: secuencia de ingresos (u otro recurso), uno por persona.
    Salida:
        Un número desde 0 (todos tienen lo mismo) hasta (n - 1) / n (una sola
        persona lo tiene todo); se acerca a 1 cuando n es grande.
    Supuestos:
        Valores finitos, no negativos y con suma positiva. Todas las personas
        pesan igual. El índice no dice quién tiene más ni por qué.

    O(n log n) es el costo de cómputo: lo más caro es ordenar los n valores.
    """
    # La fórmula de abajo exige los valores ordenados de menor a mayor.
    x = sorted(values)
    # Con suma cero se dividiría por cero; con negativos el índice pierde su interpretación.
    if not x or min(x) < 0 or sum(x) <= 0 or not all(math.isfinite(v) for v in x):
        raise ValueError("Ingresos no negativos, finitos y suma positiva")
    n = len(x)
    # Cada valor se pondera por su posición (i + 1, porque enumerate parte en 0).
    # Si los valores altos concentran mucho, esta suma crece. El término
    # (n + 1) / n se resta para que la igualdad perfecta dé exactamente 0.
    return (2 * sum((i + 1) * v for i, v in enumerate(x))) / (n * sum(x)) - (n + 1) / n

def debt_next(debt, interest, growth_nominal, primary_surplus):
    """Fracciones del PIB; sin ajustes stock-flujo. No es asesoría financiera.

    Pregunta: dada la deuda de hoy como fracción del PIB, ¿cuál será la del
    período siguiente?

    Entradas:
        debt: deuda / PIB actual (0.5 significa 50 % del PIB).
        interest: tasa de interés nominal de la deuda, en fracción.
        growth_nominal: crecimiento del PIB nominal, en fracción.
        primary_surplus: ingresos menos gastos sin contar intereses, como
            fracción del PIB (negativo si hay déficit primario).
    Salida:
        Deuda / PIB del período siguiente.
    Supuestos:
        Nada modifica la deuda fuera de intereses y resultado primario (eso
        significa "sin ajustes stock-flujo"): no hay privatizaciones,
        rescates ni efectos cambiarios.
    """
    # growth_nominal = -1 haría cero el denominador (un PIB que desaparece).
    if debt < 0 or growth_nominal <= -1 or interest <= -1:
        raise ValueError("Parámetros fuera de dominio")
    # El interés agranda el numerador (deuda) y el crecimiento agranda el
    # denominador (PIB): importa la carrera entre ambos. El superávit resta deuda.
    return (1 + interest) / (1 + growth_nominal) * debt - primary_surplus

def educational_pressure(material, competition, fiscal, weights=(1/3, 1/3, 1/3)):
    """Índice didáctico [0,1], no fórmula canónica ni probabilidad.

    Pregunta: ¿cómo se resumen tres señales de tensión en un solo número, y
    cuánto depende ese número de la importancia que damos a cada una?

    Entradas:
        material, competition, fiscal: las tres señales, ya llevadas a [0, 1].
        weights: tres pesos en [0, 1] que suman 1, en ese mismo orden. Por
            defecto, las tres señales valen lo mismo.
    Salida:
        Promedio ponderado de las señales, también en [0, 1].
    Supuestos:
        Las señales son comparables y se compensan entre sí (una alta puede
        cubrir otra baja). Los pesos son una decisión de quien modela, no algo
        estimado a partir de datos.
    """
    vals = (material, competition, fiscal)
    # isclose en vez de == porque los decimales en el computador se redondean:
    # tres tercios podrían no sumar exactamente 1.
    if len(weights) != 3 or any(not 0 <= x <= 1 for x in (*vals, *weights)) or not math.isclose(sum(weights), 1):
        raise ValueError("Valores y pesos en [0,1]; pesos suman uno")
    # zip empareja cada señal con su peso.
    return sum(v*w for v,w in zip(vals, weights))

def logistic_euler(initial, rate, capacity, steps, h=0.1):
    """Euler explícito; comprueba si el paso produce estados no físicos.

    Pregunta: ¿cómo se simula, paso a paso, algo que crece rápido al principio
    y se frena al acercarse a un techo?

    Entradas:
        initial: valor inicial, entre 0 y capacity.
        rate: tasa de crecimiento cuando todavía hay mucho espacio.
        capacity: techo o capacidad de carga (K), positivo.
        steps: cuántos pasos se calculan.
        h: tiempo que dura cada paso. Más pequeño es más preciso, pero hacen
            falta más pasos para cubrir el mismo período.
    Salida:
        Lista con steps + 1 valores: el inicial y el de después de cada paso.
    Supuestos:
        Tasa y capacidad constantes. El resultado es una aproximación de la
        ecuación dP/dt = r P (1 - P/K); compárese con logistic_exact.
    """
    if not 0 <= initial <= capacity or capacity <= 0 or rate < 0 or steps < 0 or h <= 0:
        raise ValueError("Parámetros inválidos")
    x = initial
    # El valor inicial forma parte de la trayectoria.
    result = [x]
    for _ in range(steps):
        # Idea de Euler: nuevo = actual + duración * velocidad actual.
        # (1 - x/capacity) es la fracción de espacio libre: hace de freno.
        x += h * rate * x * (1 - x/capacity)
        # La solución verdadera nunca sale de [0, K]. Si la nuestra sale, es un
        # error del método (h muy grande), así que avisamos en vez de seguir.
        if not 0 <= x <= capacity:
            raise ValueError("Paso demasiado grande; prueba h menor")
        result.append(x)
    return result

def logistic_exact(initial, rate, capacity, t):
    """Solución exacta para K>0, 0 <= P0 <= K, r >=0, t>=0.

    Pregunta: ¿cuánto vale el crecimiento logístico en el tiempo t, sin tener
    que simular los pasos intermedios?

    Entradas:
        initial: valor inicial P0.
        rate: tasa de crecimiento r.
        capacity: capacidad de carga K.
        t: tiempo en que se evalúa.
    Salida:
        P(t) = K / (1 + (K/P0 - 1) e^(-r t)).
    Supuestos:
        Los mismos del modelo logístico (r y K constantes). Sirve de
        referencia para medir el error de logistic_euler.
    """
    if not 0 <= initial <= capacity or capacity <= 0 or rate < 0 or t < 0:
        raise ValueError("Parámetros inválidos")
    # Caso aparte: la fórmula divide por initial. Y si no hay nada, nada crece.
    if initial == 0:
        return 0.0
    # exp(-r t) tiende a 0 al pasar el tiempo, así que el cociente tiende a K.
    return capacity / (1 + (capacity/initial - 1)*math.exp(-rate*t))

def logistic_map(initial, rate, steps):
    """Mapa logístico: versión en tiempo discreto del crecimiento con freno.

    Pregunta: ¿puede una regla muy simple y sin azar producir ciclos o un
    comportamiento que parece aleatorio (caos)?

    Entradas:
        initial: estado inicial como fracción del máximo, en [0, 1].
        rate: parámetro de crecimiento, en [0, 4]. Con valores bajos la serie
            se estabiliza; más arriba oscila y cerca de 4 puede ser caótica.
        steps: cuántas veces se aplica la regla.
    Salida:
        Lista con steps + 1 valores, incluido el inicial.
    Supuestos:
        Regla fija y determinista: x_siguiente = rate * x * (1 - x).
    """
    # El tope de 4 no es arbitrario: con rate <= 4 el estado nunca sale de [0, 1].
    if not 0 <= initial <= 1 or not 0 <= rate <= 4 or steps < 0:
        raise ValueError("Dominio del mapa logístico")
    x = initial
    result = [x]
    for _ in range(steps):
        # x empuja el crecimiento y (1 - x) lo frena.
        x = rate*x*(1-x)
        result.append(x)
    return result

def transfer_agents(n=40, rounds=3000, seed=42):
    """Agentes abstractos intercambian unidades; conserva recursos.

    Pregunta: si todos parten iguales y los intercambios son puro azar,
    ¿puede aparecer desigualdad?

    Entradas:
        n: número de agentes (al menos 2, para que haya con quién intercambiar).
        rounds: número de intentos de intercambio.
        seed: semilla del azar. Con la misma semilla se repite el mismo resultado.
    Salida:
        Lista con las unidades que tiene cada agente al final.
    Supuestos:
        Todos parten con 10 unidades, cualquier par tiene la misma probabilidad
        de encontrarse, nadie se endeuda y no se crea ni se destruye nada.
    """
    if n < 2 or rounds < 0:
        raise ValueError("Se requieren al menos dos agentes")
    # Generador propio: hace el experimento reproducible sin alterar el azar global.
    rng = random.Random(seed)
    # Igualdad inicial a propósito: toda desigualdad final la produjo el proceso.
    holdings = [10] * n
    for _ in range(rounds):
        # sample elige sin reposición, así que donante y receptor son distintos.
        donor, recipient = rng.sample(range(n), 2)
        # Sin deudas: quien no tiene unidades pierde su turno (la ronda cuenta igual).
        if holdings[donor] > 0:
            # Lo que uno pierde el otro lo gana: la suma total no cambia.
            holdings[donor] -= 1
            holdings[recipient] += 1
    return holdings

def diffuse(edges, start):
    """Difusión abstracta determinista por aristas dirigidas.

    Pregunta: si algo (una noticia, una técnica) parte en un nodo de una red,
    ¿a quiénes llega y en cuántos pasos?

    Entradas:
        edges: pares (origen, destino). La conexión solo funciona en ese sentido.
        start: nodo donde comienza la difusión.
    Salida:
        Diccionario {nodo alcanzado: mínimo de pasos desde start}. Los nodos
        inalcanzables no aparecen.
    Supuestos:
        La transmisión siempre ocurre y tarda un paso por arista. Solo importa
        la forma de la red.
    """
    # Lista de adyacencia: para cada nodo, a quiénes puede transmitir.
    # defaultdict entrega una lista vacía si el nodo no tiene salidas.
    adjacency = defaultdict(list)
    for source, target in edges:
        adjacency[source].append(target)
    # reached guarda la distancia y, a la vez, recuerda quién ya fue visitado.
    reached = {start: 0}
    queue = [start]
    # Búsqueda en anchura (BFS). La lista crece mientras se recorre, a
    # propósito: así se atienden primero los nodos a 1 paso, luego a 2, etc.
    for node in queue:
        for other in adjacency[node]:
            # Solo cuenta la primera llegada, que es la más corta. Esto también
            # evita dar vueltas para siempre si la red tiene ciclos.
            if other not in reached:
                reached[other] = reached[node]+1
                queue.append(other)
    return reached

def mae(actual, predicted):
    """Error absoluto medio (MAE) entre valores observados y predichos.

    Pregunta: en promedio, ¿por cuánto se equivoca una predicción?

    Entradas:
        actual: valores que efectivamente ocurrieron.
        predicted: valores predichos, en el mismo orden.
    Salida:
        Promedio de |actual - predicho|, en las mismas unidades que los datos.
        0 es una predicción perfecta; menor es mejor.
    Supuestos:
        Todos los casos pesan igual y pasarse es tan malo como quedarse corto.
    """
    # zip cortaría en silencio la lista más larga, por eso se comprueba antes.
    if len(actual) != len(predicted) or not len(actual):
        raise ValueError("Longitudes deben ser iguales y no vacías")
    # Valor absoluto para que los errores positivos y negativos no se cancelen.
    return sum(abs(a-p) for a,p in zip(actual,predicted))/len(actual)
