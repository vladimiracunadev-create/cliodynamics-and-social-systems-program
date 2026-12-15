"""Descarga voluntaria de indicadores agregados; requiere internet.
No sustituye datos faltantes por cero, ni guarda contenido sin trazabilidad."""
import argparse, csv, hashlib, json, urllib.request, urllib.parse
from pathlib import Path
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
INDICATORS={"SP.POP.TOTL":"population", "NY.GDP.PCAP.KD":"real_gdp_per_capita_constant_usd", "SL.UEM.TOTL.ZS":"unemployment_pct_modelled"}
def fetch(country, indicator, start, end, out):
    if not (country.isalpha() and len(country)==3 and 1900<=start<=end<=2100):
        raise ValueError("Código ISO3 alfabético y fechas válidas")
    country=country.upper()
    base=f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"
    # Consulta paginada; un timeout evita espera indefinida.
    page=1; records=[]; raw=[]
    while True:
        url=base+"?"+urllib.parse.urlencode(dict(format="json",date=f"{start}:{end}",per_page=100,page=page))
        with urllib.request.urlopen(url,timeout=30) as response:
            payload=json.load(response)
        if not isinstance(payload,list) or len(payload)!=2 or not isinstance(payload[0],dict):
            raise RuntimeError(f"Respuesta inesperada: {payload}")
        raw.append(payload)
        records.extend(payload[1] or [])
        if page >= int(payload[0].get("pages",1)): break
        page+=1
    out.mkdir(parents=True,exist_ok=True)
    stem=f"{country}_{indicator}_{start}_{end}"
    raw_path=out/f"{stem}.json"
    raw_path.write_text(json.dumps(raw,ensure_ascii=False,indent=2),encoding="utf-8")
    path=out/f"{stem}.csv"
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow(["country","year","indicator","value","origin"])
        for r in sorted(records,key=lambda r:r["date"]):
            w.writerow([country,r["date"],indicator,r["value"] if r["value"] is not None else "", "WORLD_BANK"])
    metadata={"endpoint":base,"start":start,"end":end,"indicator":indicator,"retrieved_utc":datetime.now(timezone.utc).isoformat(),"rows":len(records),"sha256_csv":hashlib.sha256(path.read_bytes()).hexdigest(),"sha256_raw":hashlib.sha256(raw_path.read_bytes()).hexdigest(),"terms":"https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets"}
    (out/f"{stem}.metadata.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
    return path
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--country",default="CHL");p.add_argument("--start",type=int,default=1990);p.add_argument("--end",type=int,default=2024)
    p.add_argument("--indicator",choices=INDICATORS,default="SP.POP.TOTL")
    p.add_argument("--out",type=Path,default=ROOT/"data/external")
    a=p.parse_args(); print(fetch(a.country,a.indicator,a.start,a.end,a.out))
