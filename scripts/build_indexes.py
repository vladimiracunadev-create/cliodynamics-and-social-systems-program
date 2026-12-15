"""Regenera curriculum/INDEX.md, el README de cada bloque y knowledge/corpus.jsonl desde el manifiesto."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
PUB = json.loads((ROOT/"curriculum/estado.json").read_text(encoding="utf-8"))["publicados"]
def write(p, t): (ROOT/p).write_text(t, encoding="utf-8")
idx = [f"# Malla del programa\n\n**{len(M['blocks'])} bloques · {len(M['classes'])} clases.** Cada clase publicada supera las 5.000 palabras e incluye dos diagramas SVG, ejemplo trabajado, práctica en código, ejercicios con solución y fuentes. Ver el [estándar de clase](../docs/ESTANDAR_DE_CLASE.md).\n"]
for b in M["blocks"]:
    cs = [c for c in M["classes"] if c["block"] == b["id"]]
    idx.append(f"\n## [{b['id']} · {b['title']}]({b['dir']}/README.md)\n\n**Caso conductor:** {b['case']}\n\n")
    pub = b["id"] in PUB
    idx += [f"- [{c['id']} · {c['title']}]({c['path'].removeprefix('curriculum/')})\n" if pub else f"- {c['id']} · {c['title']} — 🚧 en desarrollo\n" for c in cs]
    rows = "".join(f"| {c['id']} | " + (f"[{c['title']}]({Path(c['path']).name})" if pub else f"{c['title']} 🚧") + " |\n" for c in cs)
    write(f"curriculum/{b['dir']}/README.md", f"""# {b['id']} · {b['title']}

![Mapa del bloque {b['id']}](../../assets/diagramas/bloques/{b['id']}.svg)

**Caso conductor:** {b['case']}

**{len(cs)} clases** · [Laboratorio {b['id']}](../../labs/{b['id']}.md) · [Notebook](../../notebooks/{b['id']}.ipynb) · [Malla completa](../INDEX.md)

| ID | Clase |
|---|---|
{rows}""")
write("curriculum/INDEX.md", "".join(idx))
n = sum(c["block"] in PUB for c in M["classes"])
table = "".join(f"| {b['id']} | [{b['title']}](curriculum/{b['dir']}/README.md) | {sum(c['block']==b['id'] for c in M['classes'])} | {'✅ publicado' if b['id'] in PUB else '🚧 en desarrollo'} |\n" for b in M["blocks"])
write("README.md", (ROOT/"docs/README.plantilla.md").read_text(encoding="utf-8").replace("{{N}}", str(n)).replace("{{B}}", str(len(PUB))).replace("{{TABLA}}", table))
with (ROOT/"knowledge/corpus.jsonl").open("w", encoding="utf-8") as f:
    for c in M["classes"]:
        p = ROOT/c["path"]
        if c["block"] in PUB: f.write(json.dumps({"id":c["id"],"block":c["block"],"source":c["path"],"title":c["title"],"text":p.read_text(encoding="utf-8")}, ensure_ascii=False)+"\n")
print("índices, README de bloques y corpus regenerados")
