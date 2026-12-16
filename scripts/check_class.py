"""Verifica clases contra docs/ESTANDAR_DE_CLASE.md. Uso: check_class.py [B08 | C045 ...] (sin argumentos: todas)."""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
SECTIONS = ["🎯 Propósito","📋 Resultados de aprendizaje","🧭 Agenda","🏛️ Caso de apertura","🧩 Conceptos clave","📖 Desarrollo","🧮 Ejemplo trabajado","💻 Práctica en código","⚖️ Qué sostiene la evidencia y qué no","🌎 Desde Chile y América Latina","🛠️ Taller y ejercicios","⚠️ Errores frecuentes","✅ Autoevaluación y rúbrica","📗 Lecturas y fuentes","🔗 Navegación"]
MIN_WORDS = 5000
def check(c):
    p = ROOT/c["path"]
    if not p.exists(): return 0, ["no existe"]
    t = re.sub(r"<!-- nav -->.*?<!-- /nav -->\n\n", "", p.read_text(encoding="utf-8"), flags=re.S); e = []
    prose = re.sub(r"```.*?```", "", t, flags=re.S)
    body = prose.split("## 🔗 Navegación")[0]
    n = len(re.findall(r"[^\W_]+(?:[-'’.,][^\W_]+)*", body))
    if n < MIN_WORDS: e.append(f"{n} palabras (< {MIN_WORDS})")
    if re.findall(r"^## (.+)$", prose, re.M) != SECTIONS: e.append("secciones ## distintas del estándar o desordenadas")
    if not t.startswith(f"# {c['id']} · "): e.append("título sin ID")
    if not re.search(r"Estado de la evidencia:\*\* `(ROBUSTA|MODERADA|DEBATIDA|EXPLORATORIA|METODO)`", t): e.append("sin etiqueta de evidencia")
    if "```mermaid" not in t: e.append("sin diagrama mermaid")
    if t.count("<details>") < 3 or t.count("<details>") != t.count("</details>"): e.append("soluciones <details> insuficientes o mal cerradas")
    paras = [x.strip() for x in prose.split("\n\n") if len(x.split()) > 25]
    if len(paras) != len(set(paras)): e.append("párrafos duplicados")
    refs = re.findall(r"^- .+\(\d{3,4}[a-z]?\)\. \*[^*]+\*", prose.split("## 📗 Lecturas y fuentes")[-1], re.M)
    if len(refs) < 6: e.append(f"solo {len(refs)} fuentes en formato verificable (mín. 6)")
    cites = re.findall(r"\([^()]*\b\d{3,4}[a-z]?\b[^()]*\)", prose.split("## 📗 Lecturas y fuentes")[0])
    if len(cites) < 8: e.append(f"solo {len(cites)} citas autor-año en el texto (mín. 8)")
    if f"clases/{c['id']}.svg" not in t or f"clases/{c['id']}-ejemplo.svg" not in t: e.append("faltan los dos SVG incrustados")
    code = re.findall(r"```python\n(.*?)```", t, re.S)
    if not code: e.append("sin bloque python")
    for i, src in enumerate(code, 1):
        try:
            r = subprocess.run([sys.executable, "-I", "-c", src], capture_output=True, text=True, timeout=30)
            if r.returncode: e.append(f"python #{i} falla: {r.stderr.strip()[-300:]}")
        except subprocess.TimeoutExpired: e.append(f"python #{i} excede 30 s")
    for link in re.findall(r"\]\(([^)\s]+)\)", prose):
        if link.startswith(("http://","https://","#")) or link.endswith((".svg","README.md","INDEX.md")) or re.search(r"/C\d{3}-[^/]+\.md$", link): continue
        if not (p.parent/link.split("#")[0]).exists(): e.append(f"enlace roto: {link}")
    s = ROOT/f"assets/diagramas/specs/{c['id']}.json"
    try:
        d = json.loads(s.read_text(encoding="utf-8"))
        assert len(d["conceptos"]) == 4 and len(d["mecanismo"]) == 4 and all(d[k] for k in ("pregunta","evidencia","limite"))
        x = d["ejemplo"]; assert x["titulo"] and x["resultado"] and 4 <= len(x["pasos"]) <= 5
    except Exception as x: e.append(f"spec de diagrama inválida: {type(x).__name__}")
    return n, e
sel = sys.argv[1:]; bad = 0; total = 0
if not sel:  # sin argumentos: solo los bloques ya publicados
    sel = json.loads((ROOT/"curriculum/estado.json").read_text(encoding="utf-8"))["publicados"] or ["-"]
for c in M["classes"]:
    if sel and c["id"] not in sel and c["block"] not in sel: continue
    n, e = check(c); total += n
    print(c["id"], n, "OK" if not e else " | ".join(e)); bad += bool(e)
print(f"--- {total} palabras · {bad} clases con observaciones"); sys.exit(bool(bad))
