"""Genera los SVG del programa (clases, mapas de bloque y portada). Solo biblioteca estándar."""
import json, textwrap
from html import escape
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"assets/diagramas"
M = json.loads((ROOT/"curriculum/manifest.json").read_text(encoding="utf-8"))
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
COLORS = ["#6f4bb8","#1f6f8b","#2e7d5b","#b0562f","#8a5a9e","#a3762a","#3b5fa0","#a8405b",
          "#4f7a28","#00796b","#9a4f96","#5b6b7f","#c0602b","#9c3030","#2b7a9b","#7a5c3e"]

def text(x, y, s, width, size=13, weight=400, fill="#12233a", anchor="middle"):
    lines = textwrap.wrap(s, width) or [""]
    y0 = y - (len(lines)-1)*(size+4)/2
    return "".join(f'<text x="{x}" y="{y0+i*(size+4):.0f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(l)}</text>' for i,l in enumerate(lines))
def box(x, y, w, h, stroke, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
def arrow(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="#8a9bb0" stroke-width="1.6" marker-end="url(#p)"/>'
def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" font-family="{FONT}">'
            f'<title>{escape(title)}</title><defs><marker id="p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#8a9bb0"/></marker></defs>'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="#ffffff" stroke="#d7e0ea"/>{body}</svg>\n')

def class_svg(c, d, color):
    b = box(20,18,840,78,color,color) + text(40,42,f"{c['id']} · {c['title']}",95,12,600,"#ffffff","start") + text(440,72,d["pregunta"],90,16,600,"#ffffff")
    b += text(40,128,"CONCEPTOS",30,11,700,color,"start")
    for i,s in enumerate(d["conceptos"]):
        x = 20+i*213; b += box(x,140,201,58,color,"#f7f8fb") + text(x+100,173,s,24,13,600)
    b += text(40,234,"MECANISMO",30,11,700,color,"start")
    for i,s in enumerate(d["mecanismo"]):
        x = 20+i*217
        b += box(x,246,189,106,"#8a9bb0","#ffffff") + f'<circle cx="{x+22}" cy="268" r="12" fill="{color}"/>' + text(x+22,272,str(i+1),3,12,700,"#ffffff") + text(x+94,315,s,24,12)
        if i < 3: b += arrow(x+190,299,x+216,299)
    b += box(20,378,414,100,"#2e8b57","#e7f6ec") + text(227,404,"QUÉ LA SOSTIENE",30,11,700,"#2e8b57") + text(227,441,d["evidencia"],50,13)
    b += box(446,378,414,100,"#c8811a","#fff3df") + text(653,404,"QUÉ NO PERMITE CONCLUIR",30,11,700,"#9a6212") + text(653,441,d["limite"],50,13)
    return svg(880,498,f"{c['id']} · {c['title']}",b)

def example_svg(c, x, color):
    n = len(x["pasos"]); h = 112 + 74*n + 98
    b = box(20,18,840,66,color,color) + text(40,39,f"{c['id']} · Ejemplo trabajado",60,12,600,"#ffffff","start") + text(440,65,x["titulo"],95,15,600,"#ffffff")
    for i,s in enumerate(x["pasos"]):
        y = 108+74*i
        b += box(70,y,790,56,"#8a9bb0","#f7f8fb") + f'<circle cx="38" cy="{y+28}" r="18" fill="{color}"/>' + text(38,y+33,str(i+1),3,14,700,"#ffffff") + text(465,y+33,s,100,13)
        if i < n-1: b += arrow(38,y+47,38,y+73)
    y = 112+74*n
    b += box(20,y,840,78,"#2e8b57","#e7f6ec") + text(440,y+24,"RESULTADO",30,11,700,"#2e8b57") + text(440,y+53,x["resultado"],100,13,600)
    return svg(880,h,f"Ejemplo trabajado de {c['id']}",b)

def block_svg(blk, classes, color):
    h = 120 + 48*len(classes)
    b = box(20,18,840,66,color,color) + text(440,42,f"{blk['id']} · {blk['title']}",80,16,700,"#ffffff") + text(440,67,blk["case"],112,11,400,"#ffffff")
    b += f'<path d="M58 106 L58 {100+48*len(classes)-18}" stroke="{color}" stroke-width="2" opacity=".35"/>'
    for i,c in enumerate(classes):
        y = 102+48*i
        b += box(30,y,56,36,color,"#ffffff") + text(58,y+23,c["id"],6,12,700,color) + box(104,y,756,36,"#d7e0ea","#f7f8fb") + text(122,y+23,c["title"],105,13,500,"#12233a","start")
    return svg(880,h,f"Mapa del bloque {blk['id']}",b)

def cover():
    b = text(520,58,"Cliodinámica y sistemas sociales",60,30,700) + text(520,96,f"{len(M['blocks'])} bloques · {len(M['classes'])} clases · de la fuente histórica al modelo auditable",100,15,400,"#55657a")
    for i,blk in enumerate(M["blocks"]):
        x = 28+(i%4)*248; y = 134+(i//4)*112
        n = sum(c["block"]==blk["id"] for c in M["classes"])
        b += box(x,y,238,98,COLORS[i],COLORS[i]) + text(x+119,y+27,f"{blk['id']} · {n} clases",30,11,600,"#ffffff") + text(x+119,y+64,blk["title"],26,14,700,"#ffffff")
    return svg(1040,600,"Portada del programa: bloques y clases",b)

if __name__ == "__main__":
    (OUT/"clases").mkdir(parents=True, exist_ok=True); (OUT/"bloques").mkdir(exist_ok=True)
    color = {b["id"]:COLORS[i] for i,b in enumerate(M["blocks"])}
    n = 0
    for c in M["classes"]:
        s = OUT/f"specs/{c['id']}.json"
        if s.exists():
            d = json.loads(s.read_text(encoding="utf-8"))
            (OUT/f"clases/{c['id']}.svg").write_text(class_svg(c, d, color[c["block"]]), encoding="utf-8"); n += 1
            if "ejemplo" in d:
                (OUT/f"clases/{c['id']}-ejemplo.svg").write_text(example_svg(c, d["ejemplo"], color[c["block"]]), encoding="utf-8"); n += 1
    for blk in M["blocks"]:
        (OUT/f"bloques/{blk['id']}.svg").write_text(block_svg(blk,[c for c in M["classes"] if c["block"]==blk["id"]],color[blk["id"]]), encoding="utf-8")
    (OUT/"portada.svg").write_text(cover(), encoding="utf-8")
    print(f"{n} diagramas de clase, {len(M['blocks'])} mapas de bloque y portada")
