"""Genera un panel ficticio reproducible. Años son pasos, no historia real."""
from pathlib import Path
import random, csv, math
ROOT=Path(__file__).resolve().parents[1]
def generate(path, seed=2027):
    rng=random.Random(seed)
    rows=[]
    for society in range(1,9):
        p=80000+society*9000
        prev=0.30
        debt=0.35+society*0.025
        for year in range(1,61):
            cycle=math.sin(year/8+society/3)
            unemployment=max(2, 8+2.5*cycle+rng.gauss(0,1))
            salary=100-10*cycle+year*.25+rng.gauss(0,2)
            competition=max(0.1,1.2+society*.08+0.25*cycle+rng.gauss(0,.08))
            debt=max(.05,min(.95,debt+.005*cycle+rng.gauss(0,.012)))
            material=min(1,max(0,(unemployment/20+(125-salary)/50)/2))
            fiscal=debt
            pressure=min(1,max(0,.60*prev+.40*(.45*material+.30*competition/3+.25*fiscal)+rng.gauss(0,.035)))
            prev=pressure
            p*=1.009+rng.gauss(0,.003)
            rows.append(dict(society=f"FIC-{society:02}",step=year,population=round(p),unemployment_pct=round(unemployment,3),real_wage_index=round(salary,3),competition_ratio=round(competition,4),debt_gdp=round(debt,5),pressure_simulated=round(pressure,5),origin="SYNTHETIC"))
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    return rows
if __name__=="__main__":
    print("Registros:",len(generate(ROOT/"data/synthetic/panel.csv")))
