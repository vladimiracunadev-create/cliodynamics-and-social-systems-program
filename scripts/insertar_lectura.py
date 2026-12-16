"""Inserta (o reemplaza) la introducción y el resumen sencillos de clases, bloques, prácticas, casos y evaluaciones.

Uso: insertar_lectura.py textos.json [...]
Cada JSON es {ruta: {"trata", "ejemplo", "podras", "resumen": [..], "frase", "tips": [..]}}.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
# El resumen va antes de la primera de estas secciones que exista en el archivo.
ANTES_DE = ["## 📗 Lecturas y fuentes", "## 📗 Fuentes del bloque", "## 🔗 Para seguir", "## Para seguir"]
def bloques(d):
    intro = ("<!-- intro -->\n> ### 👋 Antes de empezar\n>\n"
             f"> **De qué se trata.** {d['trata']}\n>\n> **Piénsalo así.** {d['ejemplo']}\n>\n"
             f"> **Al terminar vas a poder** {d['podras']}\n<!-- /intro -->\n\n")
    fin = ("<!-- resumen -->\n> ### 🎒 En pocas palabras\n>\n" + "".join(f"> - {x}\n" for x in d["resumen"]) +
           f">\n> **Si te quedas con una sola idea:** {d['frase']}\n>\n" +
           "\n>\n".join(f"> 💡 **Tip:** {x}" for x in d["tips"]) + "\n<!-- /resumen -->\n\n")
    return intro, fin
def poner(t, d):
    t = re.sub(r"<!-- (intro|resumen) -->.*?<!-- /\1 -->\n\n", "", t, flags=re.S)
    intro, fin = bloques(d)
    i = re.search(r"^## ", t, re.M).start()
    t = t[:i] + intro + t[i:]
    for marca in ANTES_DE:
        m = re.search("^" + re.escape(marca) + "$", t, re.M)
        if m: return t[:m.start()] + fin + t[m.start():]
    return t.rstrip() + "\n\n" + fin
def celda(texto):
    limpio = "\n".join(re.sub(r"^> ?", "", l) for l in texto.splitlines() if not l.startswith("<!--"))
    return {"cell_type": "markdown", "metadata": {"tags": ["lectura"]}, "source": limpio.strip().splitlines(keepends=True)}
n = 0
for f in sys.argv[1:]:
    for ruta, d in json.loads(Path(f).read_text(encoding="utf-8")).items():
        p = ROOT/ruta
        p.write_text(poner(p.read_text(encoding="utf-8"), d), encoding="utf-8"); n += 1
        # La guía de un notebook presta su introducción y su resumen al propio .ipynb.
        if p.parent.name == "notebooks":
            q = p.with_suffix(".ipynb"); nb = json.loads(q.read_text(encoding="utf-8"))
            c = [x for x in nb["cells"] if "lectura" not in x.get("metadata", {}).get("tags", [])]
            a, b = (celda(x) for x in bloques(d))
            if nb.get("nbformat_minor", 0) >= 5: a["id"], b["id"] = "lectura-intro", "lectura-resumen"
            nb["cells"] = [c[0], a, *c[1:], b]
            q.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(n, "archivos")
