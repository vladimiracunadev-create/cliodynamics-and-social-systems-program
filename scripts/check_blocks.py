"""Verifica la explicación larga de cada bloque (curriculum/bloques/Bxx.md). Uso: check_blocks.py [B01 ...]; sin argumentos, las publicadas."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
SECTIONS = ["🎯 De qué trata este bloque","🧭 De dónde viene el problema","🏛️ El caso del bloque","📖 Capítulo por capítulo","⚖️ Debates abiertos","🛠️ Cómo estudiar este bloque","⚠️ Riesgos característicos","✅ Para dar el bloque por cerrado","📗 Fuentes del bloque"]
sel = sys.argv[1:] or json.loads((ROOT/"curriculum/estado.json").read_text(encoding="utf-8")).get("guias", [])
bad = 0
for b in sel:
    p = ROOT/f"curriculum/bloques/{b}.md"; e = []; n = 0
    if not p.exists(): e.append("no existe")
    else:
        t = p.read_text(encoding="utf-8")
        body, _, refs = t.partition("## 📗 Fuentes del bloque")
        n = len(re.findall(r"[^\W_]+(?:[-'’.,][^\W_]+)*", body))
        if n < 5000: e.append(f"{n} palabras (< 5000, sin contar la bibliografía)")
        if re.findall(r"^## (.+)$", t, re.M) != SECTIONS: e.append("secciones ## distintas o desordenadas")
        ids = [c["id"] for c in M["classes"] if c["block"] == b]
        missing = [i for i in ids if not re.search(rf"^### {i} · ", t, re.M)]
        if missing: e.append("capítulos sin explicar: " + ", ".join(missing))
        r = re.findall(r"^- .+\(\d{3,4}[a-z]?\)\. \*[^*]+\*", refs, re.M)
        if len(r) < 10: e.append(f"solo {len(r)} fuentes en formato verificable (mín. 10)")
        c = re.findall(r"\([^()]*\b\d{3,4}[a-z]?\b[^()]*\)", body)
        if len(c) < 12: e.append(f"solo {len(c)} citas autor-año en el texto (mín. 12)")
        paras = [x.strip() for x in t.split("\n\n") if len(x.split()) > 25]
        if len(paras) != len(set(paras)): e.append("párrafos duplicados")
        if re.search(r"\]\((?!https?://)", t): e.append("contiene enlaces relativos (los agrega el generador)")
    print(b, n, "OK" if not e else " | ".join(e)); bad += bool(e)
sys.exit(bool(bad))
