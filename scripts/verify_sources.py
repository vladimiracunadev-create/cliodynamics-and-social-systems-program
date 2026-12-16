"""Coteja la bibliografía de las clases contra Crossref y Open Library (requiere red).
Uso: verify_sources.py [B08 | C045 ...]. Guarda resultados en sources/verificacion.json y reutiliza lo ya encontrado."""
import json, re, sys, time, unicodedata, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
CACHE = ROOT/"sources/verificacion.json"
PAT = re.compile(r"^- (?P<authors>.+?)\((?P<year>\d{3,4})[a-z]?\)\. \*(?P<title>[^*]+)\*(?P<rest>.*)$", re.M)
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9]+"," ",s).split())
def score(a, b):
    a, b = norm(a), norm(b)
    if not a or not b: return 0
    short, long_ = sorted((a, b), key=len)
    if len(short.split()) >= 3 and long_.startswith(short): return 1
    return SequenceMatcher(None, a, b).ratio()
def get(url):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"bibliography-check/1.0"})
            with urllib.request.urlopen(req, timeout=25) as r: return json.load(r)
        except Exception: time.sleep(2*(i+1))
    return None
def lookup(item):
    authors, title = item
    best = {"estado":"no_encontrada"}; top = 0; errors = 0
    q = urllib.parse.urlencode({"query.bibliographic":f"{title} {authors}","rows":5,"select":"title,DOI,subtitle"})
    d = get("https://api.crossref.org/works?"+q)
    if d is None: errors += 1
    else:
        for it in d["message"]["items"]:
            t = (it.get("title") or [""])[0]; full = t+" "+" ".join(it.get("subtitle") or [])
            s = max(score(title,t), score(title,full))
            if s > top: top = s; best = {"estado":"encontrada","via":"crossref","id":"https://doi.org/"+it["DOI"],"titulo":t}
    if top < .88:
        main = re.split(r"[:.]", title)[0]
        d = get("https://openlibrary.org/search.json?"+urllib.parse.urlencode({"q":f"{main} {authors.split(',')[0]}","limit":5,"fields":"title,key"}))
        if d is None: errors += 1
        else:
            for it in d.get("docs",[]):
                s = max(score(title,it.get("title","")), score(main,it.get("title","")))
                if s > top: top = s; best = {"estado":"encontrada","via":"openlibrary","id":"https://openlibrary.org"+it["key"],"titulo":it["title"]}
    if top < .88: best = {"estado":"error_de_red" if errors else "no_encontrada", "mejor":best.get("titulo","")}
    return title, best
sel = sys.argv[1:]; refs = {}
for c in M["classes"]:
    p = ROOT/c["path"]
    if (sel and c["id"] not in sel and c["block"] not in sel) or not p.exists(): continue
    tail = p.read_text(encoding="utf-8").split("## 📗 Lecturas y fuentes")
    if len(tail) < 2: continue
    for m in PAT.finditer(tail[-1]):
        r = refs.setdefault(norm(m["title"]), {"title":m["title"],"authors":m["authors"].strip(),"clases":[]})
        r["clases"].append(c["id"])
for g in sorted((ROOT/"curriculum/bloques").glob("B*.md")):
    if sel and g.stem not in sel: continue
    tail = g.read_text(encoding="utf-8").split("## 📗 Fuentes del bloque")
    if len(tail) < 2: continue
    for m in PAT.finditer(tail[-1]):
        r = refs.setdefault(norm(m["title"]), {"title":m["title"],"authors":m["authors"].strip(),"clases":[]})
        r["clases"].append(g.stem)
cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
todo = [(r["authors"], r["title"]) for k,r in refs.items() if cache.get(k,{}).get("estado") not in ("encontrada","verificada_a_mano")]
with ThreadPoolExecutor(3) as ex:
    for title, res in ex.map(lookup, todo): cache[norm(title)] = {"referencia":title, **res}
CACHE.parent.mkdir(exist_ok=True)
CACHE.write_text(json.dumps(dict(sorted(cache.items())), ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
count = {}
for k,r in refs.items():
    e = cache[k]["estado"]; count[e] = count.get(e,0)+1
    if e not in ("encontrada","verificada_a_mano"): print(f"{e}: [{', '.join(r['clases'])}] {r['authors']} — {r['title']}   (parecido: {cache[k].get('mejor','')})")
print(f"--- {len(refs)} obras distintas · {count}")
