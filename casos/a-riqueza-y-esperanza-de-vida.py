"""Etapa A (Preguntar): ¿se mueven juntos el PIB per cápita y la esperanza de vida?
Compara la misma asociación en niveles y en cambios por década. Sin red."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
leer = lambda n: pd.read_csv(ROOT / f"data/open/{n}.csv")
d = leer("pib_per_capita").merge(leer("esperanza_vida"), on=["pais", "anio"], suffixes=("_pib", "_ev")).dropna()
d["log_pib"] = np.log(d["valor_pib"])

# 1. Niveles: todos los países y años en una sola nube.
print(f"Observaciones país-año: {len(d)} ({d.anio.min()}-{d.anio.max()})")
print(f"r en niveles, muestra agrupada: {d.log_pib.corr(d.valor_ev):+.3f}")

# 2. Dentro de cada país: sigue pesando la tendencia común.
for p, g in d.groupby("pais"):
    print(f"  {p}: r en niveles = {g.log_pib.corr(g.valor_ev):+.3f}  (n={len(g)})")

# 3. Cambios en décadas que no se traslapan: quitamos gran parte de la tendencia.
filas = []
for p, g in d.groupby("pais"):
    g = g.set_index("anio")
    for ini in range(1960, 2010, 10):
        fin = ini + 10
        if ini in g.index and fin in g.index:
            filas.append(dict(pais=p, inicio=ini,
                              crecimiento=100 * (g.log_pib[fin] - g.log_pib[ini]),
                              ganancia=g.valor_ev[fin] - g.valor_ev[ini]))
c = pd.DataFrame(filas)
print(f"r entre cambios por década: {c.crecimiento.corr(c.ganancia):+.3f}  (n={len(c)})")
print(c.groupby("inicio")[["crecimiento", "ganancia"]].median().round(2).to_string())

# 4. Figura: la misma pregunta, dos operacionalizaciones.
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2))
for p, g in d.groupby("pais"):
    chile = p == "CHL"
    a.plot(g.log_pib, g.valor_ev, color="#c0392b" if chile else "#9aa5ab", lw=2 if chile else 1)
a.set(title="Niveles (Chile en rojo)", xlabel="log PIB per cápita", ylabel="Esperanza de vida (años)")
b.scatter(c.crecimiento, c.ganancia, color=np.where(c.pais == "CHL", "#c0392b", "#52616b"))
b.axvline(0, color="#cccccc", lw=1)
b.set(title="Cambios por década", xlabel="Crecimiento (puntos log x 100)", ylabel="Años de vida ganados")
fig.tight_layout()
(ROOT / "outputs").mkdir(exist_ok=True)
fig.savefig(ROOT / "outputs/caso-a-riqueza-y-esperanza-de-vida.png", dpi=110)
print("Figura: outputs/caso-a-riqueza-y-esperanza-de-vida.png")
