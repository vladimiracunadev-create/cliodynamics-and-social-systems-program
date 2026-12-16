"""Etapa B (Medir): ¿cuánto bajó la desigualdad? La respuesta depende de los huecos
de la serie y de los años que elijas como extremos. Sin red."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
d = pd.read_csv(ROOT / "data/open/gini.csv")

# 1. Cobertura: cuántos años tienen dato entre el primero y el último.
print("Cobertura del índice de Gini por país")
for p, g in d.groupby("pais"):
    largo = g.anio.max() - g.anio.min() + 1
    print(f"  {p}: {g.anio.min()}-{g.anio.max()}  {len(g):2d} datos de {largo:2d} años ({100*len(g)/largo:5.1f} %)")

# 2. Chile: todos los pares de años observados separados por al menos 10 años.
ch = d[d.pais == "CHL"].sort_values("anio")
cambios = [(a.anio, b.anio, b.valor - a.valor) for a in ch.itertuples() for b in ch.itertuples()
           if b.anio - a.anio >= 10]
v = np.array([x[2] for x in cambios])
lo, hi = min(cambios, key=lambda x: x[2]), max(cambios, key=lambda x: x[2])
print(f"\nChile: {len(v)} comparaciones posibles a 10 años o más")
print(f"  mediana {np.median(v):+.1f} puntos; mayor baja {lo[2]:+.1f} ({lo[0]}-{lo[1]}); máximo cambio {hi[2]:+.1f} ({hi[0]}-{hi[1]})")
print(f"  proporción con baja: {100*(v < 0).mean():.1f} %")

# 3. Pendiente por década con todos los puntos, y dejando fuera uno cada vez.
pend = lambda t: 10 * np.polyfit(t.anio, t.valor, 1)[0]
loo = [pend(ch.drop(i)) for i in ch.index]
print(f"  pendiente MCO: {pend(ch):+.2f} puntos por década; dejando uno fuera: {min(loo):+.2f} a {max(loo):+.2f}")

# 4. Figura: puntos observados; la línea solo une años consecutivos.
fig, ax = plt.subplots(figsize=(9, 4.2))
completa = ch.set_index("anio").valor.reindex(range(ch.anio.min(), ch.anio.max() + 1))
ax.plot(completa.index, completa, color="#c0392b")
ax.scatter(ch.anio, ch.valor, color="#c0392b", zorder=3)
ax.set(title="Chile: índice de Gini, solo años observados", xlabel="Año", ylabel="Gini (0-100)")
fig.tight_layout()
(ROOT / "outputs").mkdir(exist_ok=True)
fig.savefig(ROOT / "outputs/caso-b-desigualdad-con-huecos.png", dpi=110)
print("Figura: outputs/caso-b-desigualdad-con-huecos.png")
