"""Etapa F (Investigar): ¿se asocia la inflación con menor crecimiento? En vez de una
regresión, corremos todas las combinaciones de un conjunto declarado de decisiones. Sin red."""
from itertools import product
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
leer = lambda n: pd.read_csv(ROOT / f"data/open/{n}.csv")
y = leer("pib_per_capita").sort_values(["pais", "anio"])
previo = y.assign(anio=y.anio + 1)
y = y.merge(previo, on=["pais", "anio"], suffixes=("", "_ant"))
y["crec"] = 100 * (y.valor / y.valor_ant - 1)
d = y[["pais", "anio", "crec"]].merge(leer("inflacion_deflactor"), on=["pais", "anio"]).rename(columns={"valor": "infl"})

periodos = {"todo": (1961, 2024), "hasta 1990": (1961, 1990), "desde 1991": (1991, 2024)}
topes = {"sin tope": np.inf, "<100 %": 100, "<40 %": 40}
metodos = ["Pearson", "Spearman"]
dentro = [False, True]
res = []
for (pn, (a, b)), (tn, tope), met, fe in product(periodos.items(), topes.items(), metodos, dentro):
    s = d[d.anio.between(a, b) & (d.infl < tope)].copy()
    x, z = s.infl, s.crec
    if met == "Spearman":            # Spearman = Pearson sobre rangos (no hace falta scipy)
        x, z = x.rank(), z.rank()
    if fe:                           # quitar la media de cada país
        x = x - x.groupby(s.pais).transform("mean")
        z = z - z.groupby(s.pais).transform("mean")
    res.append(dict(periodo=pn, tope=tn, metodo=met, dentro_pais=fe, n=len(s), r=x.corr(z)))
r = pd.DataFrame(res).sort_values("r").reset_index(drop=True)
print(f"Especificaciones: {len(r)}; observaciones país-año disponibles: {len(d)}")
print(f"r mínimo {r.r.min():+.3f}; mediana {r.r.median():+.3f}; máximo {r.r.max():+.3f}; negativas: {(r.r < 0).sum()} de {len(r)}")
print("\nTres más negativas\n" + r.head(3).round(3).to_string(index=False))
print("\nTres menos negativas\n" + r.tail(3).round(3).to_string(index=False))
for col in ["periodo", "tope", "metodo", "dentro_pais"]:
    print(f"\nMediana de r según {col}\n" + r.groupby(col).r.median().round(3).to_string())

fig, ax = plt.subplots(figsize=(9, 4.2))
for met, color in zip(metodos, ["#52616b", "#c0392b"]):
    q = r[r.metodo == met]
    ax.scatter(q.index, q.r, label=met, color=color)
ax.axhline(0, color="#cccccc", lw=1)
ax.set(title="Curva de especificaciones: inflación y crecimiento", xlabel="Especificación, ordenada por r", ylabel="Correlación")
ax.legend(frameon=False)
fig.tight_layout()
(ROOT / "outputs").mkdir(exist_ok=True)
fig.savefig(ROOT / "outputs/caso-f-multiverso-inflacion.png", dpi=110)
print("Figura: outputs/caso-f-multiverso-inflacion.png")
