"""Etapa E (Comparar): la caída de los años ochenta en ocho países, con la misma regla
de medición: máximo previo (1970-1982), valle y año de recuperación. Sin red."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
d = pd.read_csv(ROOT / "data/open/pib_per_capita.csv").pivot(index="anio", columns="pais", values="valor")

def episodio(s, desde=1970, hasta=1982, fin_valle=1995):
    s = s.dropna()
    previo = s.loc[desde:hasta]
    if previo.empty:
        return None
    pico = int(previo.idxmax())
    valle = int(s.loc[pico:fin_valle].idxmin())
    rec = s.loc[valle:][s.loc[valle:] >= s[pico]]
    rec = int(rec.index[0]) if valle > pico and len(rec) else None
    return pico, valle, 100 * (s[valle] / s[pico] - 1), rec

print("país  pico  valle   caída   recupera  años bajo el pico")
for p in d:
    r = episodio(d[p])
    if r is None:
        print(f"{p}   sin datos en la ventana"); continue
    pico, valle, caida, rec = r
    print(f"{p}   {pico}  {valle}  {caida:6.1f} %  {rec or 'nunca':>8}  {rec - pico if rec else '--':>6}")

print("\nSensibilidad: mismo cálculo exigiendo que el pico esté en 1978-1982")
for p in d:
    r = episodio(d[p], desde=1978)
    if r:
        print(f"{p}   {r[0]}  {r[1]}  {r[2]:6.1f} %  {r[3] or 'nunca'}")

fig, axs = plt.subplots(2, 4, figsize=(13, 5.5), sharex=True, sharey=True)
for ax, p in zip(axs.flat, d):
    s = d[p].loc[1970:2015].dropna()
    r = episodio(d[p])
    if r:
        i = 100 * s / d[p][r[0]]
        ax.plot(i.index, i, color="#c0392b" if p == "CHL" else "#52616b")
        ax.axvline(r[0], color="#cccccc", lw=1)
    ax.axhline(100, color="#cccccc", lw=1)
    ax.set_title(p)
fig.suptitle("PIB per cápita real, pico previo = 100")
fig.tight_layout()
(ROOT / "outputs").mkdir(exist_ok=True)
fig.savefig(ROOT / "outputs/caso-e-decada-perdida.png", dpi=110)
print("Figura: outputs/caso-e-decada-perdida.png")
