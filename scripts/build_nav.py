"""Escribe la navegación (anterior, bloque, malla, README, siguiente) arriba y abajo de cada clase publicada."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
PUB = json.loads((ROOT/"curriculum/estado.json").read_text(encoding="utf-8"))["publicados"]
blocks = {b["id"]: b for b in M["blocks"]}
order = [c for b in M["blocks"] for c in M["classes"] if c["block"] == b["id"]]
def link(c, arrow_left):
    b = blocks[c["block"]]; pub = c["block"] in PUB
    target = f"../{b['dir']}/{Path(c['path']).name}" if pub else f"../{b['dir']}/README.md"
    label = f"{c['id']} · {c['title']}" + ("" if pub else " 🚧")
    return f"[← {label}]({target})" if arrow_left else f"[{label} →]({target})"
for i, c in enumerate(order):
    if c["block"] not in PUB: continue
    b = blocks[c["block"]]; p = ROOT/c["path"]
    prev = link(order[i-1], True) if i else "Inicio del programa"
    nxt = link(order[i+1], False) if i+1 < len(order) else "Fin del programa"
    mid = f"[Bloque {b['id']}](README.md) · [Malla](../INDEX.md) · [README principal](../../README.md)"
    table = f"| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |\n|:--|:--:|--:|\n| {prev} | {mid} | {nxt} |"
    k = b["id"]
    table += f"\n\n🧪 **Práctica del bloque {k}:** [Laboratorio](../../labs/{k}.md) · [Notebook](../../notebooks/{k}.md) · [Evaluación](../../evaluacion/{k}.md)"
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"<!-- nav -->.*?<!-- /nav -->\n\n", "", t, flags=re.S)
    head, sep, _ = t.partition("## 🔗 Navegación")
    assert sep, c["id"]
    first, rest = head.split("\n", 1)
    t = f"<!-- nav -->\n{table}\n<!-- /nav -->\n\n" + first + "\n" + rest + sep + "\n\n" + table + "\n"
    title = re.search(r"^# C\d{3} · .*$", t, re.M).group(0)
    t = t.replace(f"<!-- /nav -->\n\n{title}\n", f"<!-- /nav -->\n\n{title}\n", 1)
    p.write_text(t, encoding="utf-8")
print("navegación actualizada")
