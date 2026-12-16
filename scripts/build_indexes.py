"""Regenera curriculum/INDEX.md, el README de cada bloque y knowledge/corpus.jsonl desde el manifiesto."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
_E = json.loads((ROOT/"curriculum/estado.json").read_text(encoding="utf-8"))
PUB = _E["publicados"]; GUIAS = _E.get("guias", [])
def write(p, t): (ROOT/p).write_text(t, encoding="utf-8")
idx = [f"# Malla del programa\n\n**{len(M['blocks'])} bloques · {len(M['classes'])} clases.** [← README principal](../README.md) · [Rutas de aprendizaje](../docs/RUTAS_DE_APRENDIZAJE.md) · [Guía del estudiante](../docs/GUIA_DEL_ESTUDIANTE.md)\n"]
for b in M["blocks"]:
    cs = [c for c in M["classes"] if c["block"] == b["id"]]
    idx.append(f"\n## [{b['id']} · {b['title']}]({b['dir']}/README.md)\n\n**Caso del bloque:** {b['case']}\n\n")
    pub = b["id"] in PUB
    idx += [f"- [{c['id']} · {c['title']}]({c['path'].removeprefix('curriculum/')})\n" if pub else f"- {c['id']} · {c['title']} — 🚧 en desarrollo\n" for c in cs]
    D = json.loads((ROOT/"curriculum/bloques.json").read_text(encoding="utf-8"))[b["id"]]
    def row(c):
        if not pub: return f"| {c['id']} | {c['title']} | 🚧 en desarrollo |\n"
        ev = re.search(r"Estado de la evidencia:\*\* `(\w+)`", (ROOT/c["path"]).read_text(encoding="utf-8"))
        return f"| {c['id']} | [{c['title']}]({Path(c['path']).name}) | `{ev.group(1)}` |\n"
    rows = "".join(row(c) for c in cs)
    k = M["blocks"].index(b)
    prv = f"[← {M['blocks'][k-1]['id']} · {M['blocks'][k-1]['title']}](../{M['blocks'][k-1]['dir']}/README.md)" if k else "Inicio"
    nxt = f"[{M['blocks'][k+1]['id']} · {M['blocks'][k+1]['title']} →](../{M['blocks'][k+1]['dir']}/README.md)" if k+1 < len(M["blocks"]) else "Fin del programa"
    nav = f"| ⬅️ Anterior | 🧭 Índice | Siguiente ➡️ |\n|:--|:--:|--:|\n| {prv} | [Malla](../INDEX.md) · [README principal](../../README.md) | {nxt} |"
    ps = "\n\n".join(D["trata"])
    res = "\n".join(f"{n}. {x}" for n, x in enumerate(D["resultados"], 1))
    rie = "\n".join(f"- {x}" for x in D["riesgos"])
    short = f"""## 🎯 De qué trata este bloque

{ps}

## 🏛️ Caso del bloque

> {b['case']}

## 📚 Al terminar podrás

{res}

## ⚠️ Riesgos característicos

{rie}

## ✅ Para dar el bloque por cerrado

- [ ] **Producto:** {D['cierre']}"""
    long_ = (ROOT/f"curriculum/bloques/{b['id']}.md").read_text(encoding="utf-8").strip() if b["id"] in GUIAS else None
    intro = ""
    if long_:
        m = re.search(r"<!-- intro -->.*?<!-- /intro -->\n\n", long_, re.S)
        if m: intro = m.group(0); long_ = long_.replace(intro, "")
    body = f"## 📚 Al terminar podrás\n\n{res}\n\n{long_}" if long_ else short
    write(f"curriculum/{b['dir']}/README.md", f"""{nav}

# {b['id']} · {b['title']}

> *{D['lema']}*

**{len(cs)} clases** · [Laboratorio](../../labs/{b['id']}.md) · [Notebook](../../notebooks/{b['id']}.ipynb)

{intro}## 🗺️ Mapa del bloque

![Mapa del bloque {b['id']}](../../assets/diagramas/bloques/{b['id']}.svg)

## 📋 Las {len(cs)} clases

| ID | Clase | Evidencia |
|---|---|---|
{rows}
Qué significa cada etiqueta: [estándares de evidencia](../../docs/ESTANDARES_DE_EVIDENCIA.md). Práctica del bloque: [laboratorio {b['id']}](../../labs/{b['id']}.md).

{body}

---

{nav}
""")
write("curriculum/INDEX.md", "".join(idx))
n = sum(c["block"] in PUB for c in M["classes"])
table = "".join(f"| {b['id']} | [{b['title']}](curriculum/{b['dir']}/README.md) | {sum(c['block']==b['id'] for c in M['classes'])} |\n" for b in M["blocks"])
write("README.md", (ROOT/"scripts/README.plantilla.md").read_text(encoding="utf-8").replace("{{N}}", str(n)).replace("{{B}}", str(len(PUB))).replace("{{TABLA}}", table))
with (ROOT/"knowledge/corpus.jsonl").open("w", encoding="utf-8") as f:
    for c in M["classes"]:
        p = ROOT/c["path"]
        if c["block"] in PUB: f.write(json.dumps({"id":c["id"],"block":c["block"],"source":c["path"],"title":c["title"],"text":p.read_text(encoding="utf-8")}, ensure_ascii=False)+"\n")
print("índices, README de bloques y corpus regenerados")
