"""Valida la estructura del repositorio: manifiesto, archivos, diagramas, laboratorios y notebooks."""
import csv, json, xml.dom.minidom
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
ids = [c["id"] for c in M["classes"]]
assert ids == [f"C{i:03}" for i in range(1,121)], "IDs de clase"
assert [b["id"] for b in M["blocks"]] == [f"B{i:02}" for i in range(1,17)], "IDs de bloque"
for b in M["blocks"]:
    for p in (f"labs/{b['id']}.md", f"curriculum/{b['dir']}/README.md", f"assets/diagramas/bloques/{b['id']}.svg"):
        assert (ROOT/p).is_file(), p
    nb = json.loads((ROOT/f"notebooks/{b['id']}.ipynb").read_text(encoding="utf-8"))
    for cell in nb["cells"]:
        if cell["cell_type"] == "code": compile("".join(cell["source"]), b["id"], "exec")
PUB = json.loads((ROOT/"curriculum/estado.json").read_text(encoding="utf-8"))["publicados"]
done = [c for c in M["classes"] if c["block"] in PUB]
for c in done:
    assert (ROOT/c["path"]).is_file(), c["path"]
    for suffix in ("", "-ejemplo"):
        xml.dom.minidom.parse(str(ROOT/f"assets/diagramas/clases/{c['id']}{suffix}.svg"))
corpus = [json.loads(l)["id"] for l in (ROOT/"knowledge/corpus.jsonl").read_text(encoding="utf-8").splitlines()]
assert corpus == [c["id"] for c in done], "corpus desactualizado: ejecutar scripts/build_indexes.py"
with (ROOT/"data/synthetic/panel.csv").open(encoding="utf-8") as f: data = list(csv.DictReader(f))
assert len(data) == 480 and all(r["origin"] == "SYNTHETIC" for r in data)
import re
broken = []
for md in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("curriculum/**/*.md"), *ROOT.glob("labs/*.md"), *ROOT.glob("notebooks/*.md"), *ROOT.glob("projects/**/*.md"), *ROOT.glob("casos/*.md"), *ROOT.glob("evaluacion/*.md")]:
    if md.name in ("PROMPT-MAESTRO.md", "PROGRAMA-ACADEMICO.md", "ESTANDAR_DE_CLASE.md"): continue
    if md.parent.parent.name == "curriculum" and md.name.startswith("C") and not any(str(md).endswith(c["path"]) for c in done): continue
    prose = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", prose):
        if link.startswith(("http://", "https://", "#", "mailto:")): continue
        if not (md.parent/link.split("#")[0]).exists(): broken.append(f"{md.relative_to(ROOT)} -> {link}")
assert not broken, "enlaces rotos:\n" + "\n".join(broken[:40])
print(f"OK: {len(PUB)}/16 bloques publicados, {len(done)}/120 clases, {2*len(done)} diagramas de clase, 16 laboratorios, 16 notebooks, 480 registros sintéticos.")
