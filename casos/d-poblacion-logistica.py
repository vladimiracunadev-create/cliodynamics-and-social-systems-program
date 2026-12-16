"""Etapa D (Simular): ajustar una logística a la población de Chile con datos hasta
distintos años de corte y ver qué pasa con el techo K y con el pronóstico. Sin red."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
d = pd.read_csv(ROOT / "data/open/poblacion.csv").query("pais == 'CHL'").sort_values("anio")
t, P = d.anio.to_numpy(), d.valor.to_numpy() / 1e6

def ajustar(t, P):
    """Para un K fijo, log(K/P - 1) es lineal en t. Recorremos una grilla de K y
    nos quedamos con el menor error cuadrático medido en población."""
    mejor = None
    for K in np.geomspace(P.max() * 1.005, 500, 3000):
        b, a = np.polyfit(t - 1960, np.log(K / P - 1), 1)
        e = np.sqrt(np.mean((K / (1 + np.exp(a + b * (t - 1960))) - P) ** 2))
        if mejor is None or e < mejor[0]:
            mejor = (e, K, a, b)
    return mejor

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.scatter(t, P, s=12, color="black", label="Serie del Banco Mundial")
T = np.arange(1960, 2061)
ult = t.max()
print(f"Serie {t.min()}-{ult}; población en {ult}: {P[-1]:.2f} millones")
for corte in [1980, 1990, 2000, 2010, ult]:
    m = t <= corte
    e, K, a, b = ajustar(t[m], P[m])
    f = lambda x: K / (1 + np.exp(a + b * (x - 1960)))
    borde = "  (tope de la grilla: K no identificado)" if K > 499 else ""
    fuera = f"{f(ult) - P[-1]:+6.2f}" if corte < ult else "   -- "
    print(f"corte {corte}: K = {K:6.1f} M  RMSE dentro = {e:.3f} M  error en {ult}: {fuera} M{borde}")
    ax.plot(T, f(T), lw=1.2, label=f"ajuste hasta {corte}")
ax.set(title="Chile: el techo de la logística depende de dónde cortas", xlabel="Año", ylabel="Millones de personas")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
(ROOT / "outputs").mkdir(exist_ok=True)
fig.savefig(ROOT / "outputs/caso-d-poblacion-logistica.png", dpi=110)
print("Figura: outputs/caso-d-poblacion-logistica.png")
