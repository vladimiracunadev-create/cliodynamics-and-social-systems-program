"""Verifica la práctica: guía de laboratorio, guía de notebook, comentarios en el código y ejecución real de cada notebook."""
import json, os, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
LAB = ["🎯 Pregunta","🧭 Antes de empezar","📖 La teoría necesaria","💻 El código, paso a paso","▶️ Cómo ejecutarlo","📊 Cómo leer los resultados","⚠️ Errores típicos","🛠️ Ejercicios","✅ Entrega y rúbrica","🔗 Para seguir"]
NB = ["🎯 Qué vas a hacer","🧰 Cómo abrirlo","🧩 Celda por celda","📊 Qué deberías ver","🧪 Experimenta","⚠️ Si algo falla","🔗 Para seguir"]
# Ejecuta las celdas de código en orden, en un mismo espacio de nombres, como haría Jupyter.
RUNNER = "import json,sys\ng={'__name__':'__main__'}\nfor c in json.load(open(sys.argv[1],encoding='utf-8'))['cells']:\n    if c['cell_type']=='code': exec(compile(''.join(c['source']),sys.argv[1],'exec'),g)\n"
def doc(path, sections, minimum, errors):
    text = path.read_text(encoding="utf-8")
    words = len(re.findall(r"[^\W_]+", text))
    if words < minimum: errors.append(f"{path.name}: {words} palabras (< {minimum})")
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    found = re.findall(r"^## (.+)$", prose, re.M)
    missing = [s for s in sections if s not in found]
    if missing: errors.append(f"{path.parent.name}/{path.name}: faltan secciones {missing}")
failed = 0
for i in range(1, 17):
    b, e = f"B{i:02}", []
    doc(ROOT/f"labs/{b}.md", LAB, 1800, e)
    doc(ROOT/f"notebooks/{b}.md", NB, 1500, e)
    nb = ROOT/f"notebooks/{b}.ipynb"
    code = [c for c in json.loads(nb.read_text(encoding="utf-8"))["cells"] if c["cell_type"] == "code"]
    lines = [l for c in code for l in "".join(c["source"]).splitlines() if l.strip()]
    ratio = sum(l.lstrip().startswith("#") for l in lines) / max(len(lines), 1)
    if len(code) < 8: e.append(f"notebook con {len(code)} celdas de código (< 8)")
    if ratio < .2: e.append(f"notebook con {ratio:.0%} de líneas comentadas (< 20 %)")
    r = subprocess.run([sys.executable, "-c", RUNNER, str(nb)], cwd=ROOT, env={**os.environ, "MPLBACKEND": "Agg"}, capture_output=True, text=True, timeout=180)
    if r.returncode: e.append("el notebook no corre:\n" + r.stderr[-1200:])
    print(b, "OK" if not e else " | ".join(e), flush=True); failed += bool(e)
# Los casos con datos reales también se ejecutan: leen data/open/, sin red.
scripts = sorted((ROOT/"casos").glob("*.py"))
if len(scripts) != 6: print(f"se esperaban 6 casos ejecutables y hay {len(scripts)}"); failed += 1
for s in scripts:
    r = subprocess.run([sys.executable, str(s)], cwd=ROOT, env={**os.environ, "MPLBACKEND": "Agg"}, capture_output=True, text=True, timeout=180)
    print(s.name, "OK" if not r.returncode else "no corre:\n" + r.stderr[-1200:], flush=True); failed += bool(r.returncode)
# Toda página de estudio abre con una introducción sencilla y cierra con un resumen.
manifest = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
pages = [ROOT/c["path"] for c in manifest["classes"]] + [ROOT/"projects/hilo-conductor/README.md", *(ROOT/"casos").glob("[a-f]-*.md")]
for d in ("curriculum/bloques", "labs", "notebooks", "evaluacion"): pages += sorted((ROOT/d).glob("B[0-9][0-9].md"))
bare = [str(p.relative_to(ROOT)) for p in pages if any(p.read_text(encoding="utf-8").count(f"<!-- {m} -->") != 1 for m in ("intro", "resumen"))]
print(f"introducción y resumen: {len(pages)-len(bare)}/{len(pages)} páginas", *bare, sep="\n"); failed += bool(bare)
sys.exit(bool(failed))
