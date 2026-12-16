"""Genera docs/GLOSARIO.md desde la sección «Conceptos clave» de las 120 clases."""
import json, re, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
def key(s):
    # Clave de orden y de fusión: sin tildes, sin mayúsculas, sin lo que va entre paréntesis.
    s = re.sub(r"\([^)]*\)", "", s)
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
terms = {}
for c in M["classes"]:
    t = (ROOT/c["path"]).read_text(encoding="utf-8")
    sec = re.search(r"^## 🧩 Conceptos clave\n(.*?)(?=^## )", t, re.M | re.S)
    if not sec: continue
    for m in re.finditer(r"^(?:[-*] )?\*\*(.+?)\*\*[.:]?\s+(.+)$", sec.group(1), re.M):
        name = m.group(1).strip().rstrip(".:")
        body = re.split(r"\*Definición operacional", m.group(2))[0].strip()
        body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body).replace("|", "\\|")
        first = re.match(r"(.+?[.!?])(?:\s|$)", body)
        d = first.group(1) if first else body
        if not key(name) or not d: continue
        e = terms.setdefault(key(name), {"name": name, "def": d, "classes": []})
        if c["id"] not in [x["id"] for x in e["classes"]]: e["classes"].append(c)
out = [f"# Glosario\n\n[← README principal](../README.md) · [Malla](../curriculum/INDEX.md)\n\n**{len(terms)} términos**, tomados de la sección «Conceptos clave» de las 120 clases. Cada definición es la de la primera clase que introduce el término; los enlaces llevan a todas las clases que lo trabajan. Se regenera con `python3 scripts/build_glossary.py`.\n"]
letter = None
for k in sorted(terms):
    l = k[0].upper() if k[0].isalpha() else "#"
    if l != letter:
        letter = l; out.append(f"\n## {l}\n\n| Término | Definición | Clases |\n|---|---|---|\n")
    e = terms[k]
    links = " · ".join(f"[{x['id']}](../{x['path']})" for x in e["classes"])
    out.append(f"| **{e['name'].replace('|','/')}** | {e['def']} | {links} |\n")
(ROOT/"docs/GLOSARIO.md").write_text("".join(out), encoding="utf-8")
print(len(terms), "términos")
