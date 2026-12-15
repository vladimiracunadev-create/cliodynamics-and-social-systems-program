"""Modelos transparentes y validaciones básicas, sin dependencias externas."""
import math
import random
from collections import defaultdict

def growth(initial, rate, periods):
    """Crecimiento discreto; tasa en fracción por período."""
    if initial < 0 or rate < -1 or periods < 0:
        raise ValueError("Parámetros de crecimiento inválidos")
    return initial * (1 + rate) ** periods

def population_balance(population, births, deaths, immigration, emigration):
    """Stock final de población con flujos del mismo intervalo."""
    if min(population, births, deaths, immigration, emigration) < 0:
        raise ValueError("Stocks y flujos deben ser no negativos")
    result = population + births - deaths + immigration - emigration
    if result < 0:
        raise ValueError("Stock final imposible")
    return result

def gini(values):
    """Gini para ingresos no negativos y suma positiva; O(n log n)."""
    x = sorted(values)
    if not x or min(x) < 0 or sum(x) <= 0 or not all(math.isfinite(v) for v in x):
        raise ValueError("Ingresos no negativos, finitos y suma positiva")
    n = len(x)
    return (2 * sum((i + 1) * v for i, v in enumerate(x))) / (n * sum(x)) - (n + 1) / n

def debt_next(debt, interest, growth_nominal, primary_surplus):
    """Fracciones del PIB; sin ajustes stock-flujo. No es asesoría financiera."""
    if debt < 0 or growth_nominal <= -1 or interest <= -1:
        raise ValueError("Parámetros fuera de dominio")
    return (1 + interest) / (1 + growth_nominal) * debt - primary_surplus

def educational_pressure(material, competition, fiscal, weights=(1/3, 1/3, 1/3)):
    """Índice didáctico [0,1], no fórmula canónica ni probabilidad."""
    vals = (material, competition, fiscal)
    if len(weights) != 3 or any(not 0 <= x <= 1 for x in (*vals, *weights)) or not math.isclose(sum(weights), 1):
        raise ValueError("Valores y pesos en [0,1]; pesos suman uno")
    return sum(v*w for v,w in zip(vals, weights))

def logistic_euler(initial, rate, capacity, steps, h=0.1):
    """Euler explícito; comprueba si el paso produce estados no físicos."""
    if not 0 <= initial <= capacity or capacity <= 0 or rate < 0 or steps < 0 or h <= 0:
        raise ValueError("Parámetros inválidos")
    x = initial
    result = [x]
    for _ in range(steps):
        x += h * rate * x * (1 - x/capacity)
        if not 0 <= x <= capacity:
            raise ValueError("Paso demasiado grande; prueba h menor")
        result.append(x)
    return result

def logistic_exact(initial, rate, capacity, t):
    """Solución exacta para K>0, 0 <= P0 <= K, r >=0, t>=0."""
    if not 0 <= initial <= capacity or capacity <= 0 or rate < 0 or t < 0:
        raise ValueError("Parámetros inválidos")
    if initial == 0:
        return 0.0
    return capacity / (1 + (capacity/initial - 1)*math.exp(-rate*t))

def logistic_map(initial, rate, steps):
    if not 0 <= initial <= 1 or not 0 <= rate <= 4 or steps < 0:
        raise ValueError("Dominio del mapa logístico")
    x = initial
    result = [x]
    for _ in range(steps):
        x = rate*x*(1-x)
        result.append(x)
    return result

def transfer_agents(n=40, rounds=3000, seed=42):
    """Agentes abstractos intercambian unidades; conserva recursos."""
    if n < 2 or rounds < 0:
        raise ValueError("Se requieren al menos dos agentes")
    rng = random.Random(seed)
    holdings = [10] * n
    for _ in range(rounds):
        donor, recipient = rng.sample(range(n), 2)
        if holdings[donor] > 0:
            holdings[donor] -= 1
            holdings[recipient] += 1
    return holdings

def diffuse(edges, start):
    """Difusión abstracta determinista por aristas dirigidas."""
    adjacency = defaultdict(list)
    for source, target in edges:
        adjacency[source].append(target)
    reached = {start: 0}
    queue = [start]
    for node in queue:
        for other in adjacency[node]:
            if other not in reached:
                reached[other] = reached[node]+1
                queue.append(other)
    return reached

def mae(actual, predicted):
    if len(actual) != len(predicted) or not len(actual):
        raise ValueError("Longitudes deben ser iguales y no vacías")
    return sum(abs(a-p) for a,p in zip(actual,predicted))/len(actual)
