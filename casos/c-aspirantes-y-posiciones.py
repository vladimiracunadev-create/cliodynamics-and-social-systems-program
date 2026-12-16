"""Etapa C (Explicar): ¿creció la matrícula terciaria más rápido que la economía?
Un proxy, deliberadamente discutible, de la sobreproducción de aspirantes a élite. Sin red."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
leer = lambda n: pd.read_csv(ROOT / f"data/open/{n}.csv")
d = leer("matricula_terciaria").merge(leer("pib_per_capita"), on=["pais", "anio"], suffixes=("_mat", "_pib"))

def razon(g, ini, fin):
    """Factores de crecimiento de matrícula y PIB pc entre dos años observados."""
    g = g.set_index("anio")
    if ini not in g.index or fin not in g.index:
        return None
    m, y = g.valor_mat[fin] / g.valor_mat[ini], g.valor_pib[fin] / g.valor_pib[ini]
    return m, y, m / y

# 1. Misma ventana para todos; quien no tiene ambos extremos queda fuera, y se dice.
for ini, fin in [(1990, 2015), (2000, 2015), (2000, 2019), (2005, 2019)]:
    print(f"Ventana {ini}-{fin}")
    for p, g in d.groupby("pais"):
        r = razon(g, ini, fin)
        print(f"  {p}: sin dato en algún extremo" if r is None else
              f"  {p}: matrícula x{r[0]:5.2f}   PIB pc x{r[1]:4.2f}   razón {r[2]:5.2f}")

# 2. Figura: índice de Chile con base en su primer año común desde 1990.
ch = d[(d.pais == "CHL") & (d.anio >= 1990)].sort_values("anio").set_index("anio")
base = ch.index[0]
rng = range(base, ch.index[-1] + 1)
idx = (100 * ch[["valor_mat", "valor_pib"]] / ch[["valor_mat", "valor_pib"]].iloc[0]).reindex(rng)
ult = ch.index[-1]
print(f"\nChile {base}-{ult}: matrícula {ch.valor_mat[base]:.1f} % -> {ch.valor_mat[ult]:.1f} %; "
      f"índice matrícula {idx.valor_mat[ult]:.0f}, índice PIB pc {idx.valor_pib[ult]:.0f}")
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.plot(idx.index, idx.valor_mat, marker="o", ms=3, color="#7d3c98", label="Matrícula terciaria bruta")
ax.plot(idx.index, idx.valor_pib, marker="o", ms=3, color="#52616b", label="PIB per cápita real")
ax.set(title=f"Chile: dos índices, {base} = 100", xlabel="Año", ylabel="Índice")
ax.legend(frameon=False)
fig.tight_layout()
(ROOT / "outputs").mkdir(exist_ok=True)
fig.savefig(ROOT / "outputs/caso-c-aspirantes-y-posiciones.png", dpi=110)
print("Figura: outputs/caso-c-aspirantes-y-posiciones.png")
