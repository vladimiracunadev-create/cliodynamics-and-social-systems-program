"""Dieciséis laboratorios. Ejecutar desde cualquier directorio con Python 3.11+."""
from pathlib import Path
import sys, argparse
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src"))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cliodynamics.models import *
DATA=ROOT/"data/synthetic/panel.csv"
OUT=ROOT/"outputs"
def panel():
    df=pd.read_csv(DATA)
    assert not df.duplicated(["society","step"]).any()
    assert (df.origin=="SYNTHETIC").all()
    return df.sort_values(["society","step"]).reset_index(drop=True)
def save(fig,name):
    OUT.mkdir(exist_ok=True)
    fig.tight_layout(); fig.savefig(OUT/name,dpi=130); plt.close(fig)
def lab01():
    """Hipótesis rivales: asociación simulada no implica causalidad."""
    df=panel()
    corr=df[["real_wage_index","unemployment_pct","pressure_simulated"]].corr()
    print(corr.round(3))
    print("H1: presión asociada a salario; H2: trayectoria común. No identificar causalidad.")
def lab02():
    """Comparar políticas de faltantes y garantizar clave."""
    known=pd.Series([1.,0.,np.nan,np.nan])
    print("casos conocidos:",known.mean(),"recodificar NA incorrectamente:",known.fillna(0).mean())
    print("límites sin supuestos:",known.sum()/len(known),(known.sum()+known.isna().sum())/len(known))
    print("Filas válidas:",len(panel()))
def lab03():
    """Fórmulas, conservación de unidades, crecimiento y Gini."""
    print("P(10):",growth(10000,.02,10),"Gini:",gini([10,10,30]))
    print("Tasa % frente a pp:",(10-8)/8*100,10-8)
def make_forecast():
    """Test cronológico; y siguiente solo se usa como etiqueta, nunca entrada."""
    df=panel().copy()
    df["target"]=df.groupby("society").pressure_simulated.shift(-1)
    df=df.dropna(subset=["target"])
    train=df[df.step<=40]; test=df[df.step>=41]
    features=["pressure_simulated","unemployment_pct","real_wage_index","competition_ratio","debt_gdp"]
    X=np.column_stack([np.ones(len(train)),train[features].to_numpy()])
    coefficients=np.linalg.lstsq(X,train.target.to_numpy(),rcond=None)[0]
    predictions=np.column_stack([np.ones(len(test)),test[features].to_numpy()])@coefficients
    held=test.assign(linear_prediction=predictions,baseline=test.pressure_simulated)
    return held,coefficients
def lab04():
    """Regresión por mínimos cuadrados, con baseline de persistencia."""
    held,beta=make_forecast()
    print("MAE persistencia:",mae(held.target.tolist(),held.baseline.tolist()))
    print("MAE lineal:",mae(held.target.tolist(),held.linear_prediction.tolist()))
    print("coeficientes:",beta)
def lab05():
    """Balance y tasas laborales; cuidado con denominadores."""
    print("P final:",population_balance(100000,2000,1000,600,400))
    df=panel()
    fig,ax=plt.subplots(figsize=(8,4))
    for society,g in df.groupby("society"): ax.plot(g.step,g.population,label=society)
    ax.set(xlabel="Paso ficticio",ylabel="Población simulada",title="Trayectorias demográficas sintéticas")
    ax.legend(ncol=2,fontsize=8);save(fig,"05_population.png")
def lab06():
    """Sensibilidad de deuda/PIB y salarios reales, no proyección económica."""
    print("Salario real:",630/1.32, "Deuda siguiente:",debt_next(.5,.06,.04,-.02))
    fig,ax=plt.subplots(figsize=(8,4))
    for g in [.01,.04,.07]:
        d=[.5]
        for _ in range(20): d.append(debt_next(d[-1],.06,g,-.01))
        ax.plot(range(21),np.array(d)*100,label=f"g={g:.0%}")
    ax.set(xlabel="Paso hipotético",ylabel="Deuda / PIB (%)",title="Escenarios condicionales de deuda")
    ax.legend();save(fig,"06_debt.png")
def lab07():
    """Comparar proxies institucionales ficticios, sin rankings."""
    df=panel()
    df["proxy_capacity"]=1-df.debt_gdp
    print(df[["proxy_capacity","real_wage_index"]].describe().round(3))
    print("1-deuda es una aproximación arbitraria, no medida de capacidad estatal.")
def lab08():
    """Índice didáctico: sensibilidad a pesos; no PSI oficial."""
    df=panel().query("society == 'FIC-01'").copy()
    m=df.unemployment_pct.clip(0,20)/20
    e=df.competition_ratio.clip(0,3)/3
    f=df.debt_gdp
    fig,ax=plt.subplots(figsize=(8,4))
    for w in [(1/3,1/3,1/3),(.6,.2,.2),(.2,.2,.6)]:
        scores=[educational_pressure(a,b,c,w) for a,b,c in zip(m,e,f)]
        ax.plot(df.step,scores,label=str(tuple(round(x,2) for x in w)))
    ax.set(xlabel="Paso ficticio",ylabel="Puntuación 0–1",title="Sensibilidad a pesos arbitrarios")
    ax.legend();save(fig,"08_weights.png")
def lab09():
    """Convergencia de Euler y Monte Carlo de parámetros hipotéticos."""
    for h in [.5,.25,.125]:
        y=logistic_euler(100,.25,1000,int(10/h),h)[-1]
        print("h",h,"error",abs(y-logistic_exact(100,.25,1000,10)))
    rng=np.random.default_rng(42); rates=rng.uniform(.1,.3,200)
    t=np.arange(0,41)
    trajectories=np.array([[logistic_exact(100,r,1000,float(i)) for i in t] for r in rates])
    lo,mid,hi=np.quantile(trajectories,[.05,.5,.95],axis=0)
    fig,ax=plt.subplots(figsize=(8,4));ax.plot(t,mid,label="Mediana");ax.fill_between(t,lo,hi,alpha=.2,label="Q05–Q95 simulados")
    ax.set(xlabel="Paso",ylabel="Stock",title="Incertidumbre condicionada a tasa supuesta");ax.legend();save(fig,"09_monte_carlo.png")
def lab10():
    """Agentes, conservación de recursos y topologías."""
    holdings=transfer_agents()
    assert sum(holdings)==400 and min(holdings)>=0
    print("Gini",gini(holdings))
    print("Cadena:",diffuse([("A","B"),("B","C"),("C","D")],"A"))
    print("Estrella:",diffuse([("A","B"),("A","C"),("A","D")],"A"))
    fig,ax=plt.subplots(figsize=(8,4));ax.hist(holdings,bins=12);ax.set(xlabel="Unidades",ylabel="Agentes",title="Intercambio ficticio, recursos conservados");save(fig,"10_agents.png")
def lab11():
    """Preparación de caso Chile: esquema externo sin inventar observaciones."""
    files=sorted((ROOT/"data/external").glob("CHL_*.csv"))
    if not files:
        print("No hay datos reales instalados. Consulta data/external/README.md o ejecuta scripts/fetch_world_bank.py --country CHL.")
        print("Práctica offline: comparar sociedades ficticias, no identificarlas con países reales.")
        print(panel().groupby("society").population.agg(["min","max"]))
        return
    for file in files:
        df=pd.read_csv(file)
        print(file.name,"observaciones",len(df),"faltantes",df.value.isna().sum())
def lab12():
    """Evaluación final con métricas por sociedad, test temporal y gráfico."""
    held,_=make_forecast()
    print("Test (pasos 41–59; target paso siguiente):")
    for s,g in held.groupby("society"):
        print(s, "MAE persistencia",round(mae(g.target.tolist(),g.baseline.tolist()),4),"MAE lineal",round(mae(g.target.tolist(),g.linear_prediction.tolist()),4))
    g=held.query("society=='FIC-01'")
    fig,ax=plt.subplots(figsize=(8,4));ax.plot(g.step+1,g.target,label="Objetivo simulado");ax.plot(g.step+1,g.baseline,label="Persistencia");ax.plot(g.step+1,g.linear_prediction,label="Lineal")
    ax.set(xlabel="Paso objetivo",ylabel="Puntuación educativa",title="Prueba futura exclusivamente sintética");ax.legend();save(fig,"12_validation.png")
def lab13():
    """Ecuación de Price con grupos ficticios: selección entre y dentro de grupos."""
    groups=[(100,.8,1.30),(100,.5,1.10),(100,.2,.90)]  # tamaño, frecuencia cooperadora, crecimiento
    cost=.05
    n=np.array([g[0] for g in groups],float); z=np.array([g[1] for g in groups]); w=np.array([g[2] for g in groups])
    z_next=z-cost*z*(1-z)
    W=np.average(w,weights=n)
    between=np.average((w-W)*(z-np.average(z,weights=n)),weights=n)/W
    within=np.average(w*(z_next-z),weights=n)/W
    total=np.average(z_next,weights=n*w)-np.average(z,weights=n)
    assert np.isclose(between+within,total)
    print(f"entre grupos {between:+.4f}  dentro de grupos {within:+.4f}  cambio total {total:+.4f}")
    costs=np.linspace(0,.6,61)
    change=[between+np.average(w*(-c*z*(1-z)),weights=n)/W for c in costs]
    fig,ax=plt.subplots(figsize=(8,4));ax.plot(costs,change);ax.axhline(0,lw=.8,color="gray")
    ax.set(xlabel="Intensidad de selección interna (supuesta)",ylabel="Cambio en cooperación",title="Price: cuándo gana el nivel de grupo");save(fig,"13_price.png")
def lab14():
    """Colas pesadas: estimador de máxima verosimilitud sobre tamaños sintéticos."""
    rng=np.random.default_rng(42); alpha=2.5
    for n in [50,500,5000]:
        est=[1+n/np.log((1-rng.random(n))**(-1/(alpha-1))).sum() for _ in range(500)]
        lo,hi=np.quantile(est,[.05,.95]); print(f"n={n:5d}  alfa verdadero {alpha}  90% de estimaciones en [{lo:.2f}, {hi:.2f}]")
    x=np.sort((1-rng.random(2000))**(-1/(alpha-1)))
    fig,ax=plt.subplots(figsize=(8,4));ax.loglog(x,1-np.arange(len(x))/len(x),".",ms=3)
    ax.set(xlabel="Tamaño del evento sintético",ylabel="P(X ≥ x)",title="Función de supervivencia en escala log-log");save(fig,"14_tails.png")
def lab15():
    """Modelo maltusiano didáctico con y sin respuesta tecnológica de tipo Boserup."""
    fig,ax=plt.subplots(figsize=(8,4))
    for label,response in [("Sin respuesta",0.0),("Con respuesta",0.004)]:
        pop=[50.0];tech=1.0
        for _ in range(400):
            food=tech*100*pop[-1]**.6/pop[-1]
            tech*=1+response*min(pop[-1]/500,1)
            pop.append(pop[-1]*(1+.03*np.tanh(food/10-1)))
        print(f"{label}: población final {pop[-1]:.0f}, técnica {tech:.2f}");ax.plot(pop,label=label)
    ax.set(xlabel="Paso ficticio",ylabel="Población",title="Trampa maltusiana y respuesta de Boserup (didáctico)");ax.legend();save(fig,"15_malthus.png")
def lab16():
    """Cómo recodificar faltantes como ausencia puede fabricar un resultado (sintético)."""
    rng=np.random.default_rng(7); n=4000
    complexity=rng.random(n); trait=rng.random(n)<.6  # el rasgo NO depende de la complejidad
    observed=rng.random(n)<(.1+.85*complexity)        # pero su registro sí
    bins=np.digitize(complexity,[.2,.4,.6,.8]); x=np.arange(5)
    truth=[trait[bins==b].mean() for b in x]
    complete=[trait[(bins==b)&observed].mean() for b in x]
    zero=[(trait&observed)[bins==b].mean() for b in x]
    for name,v in [("verdad",truth),("casos observados",complete),("NA tratado como 0",zero)]: print(f"{name:18s}",np.round(v,2))
    fig,ax=plt.subplots(figsize=(8,4))
    for name,v in [("Verdad",truth),("Casos observados",complete),("NA = 0",zero)]: ax.plot(x,v,marker="o",label=name)
    ax.set(xlabel="Quintil de complejidad",ylabel="Frecuencia del rasgo",ylim=(0,1),title="Un resultado fabricado por la codificación");ax.legend();save(fig,"16_missing.png")
LABS=[lab01,lab02,lab03,lab04,lab05,lab06,lab07,lab08,lab09,lab10,lab11,lab12,lab13,lab14,lab15,lab16]
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("lab",choices=["all"]+[str(i) for i in range(1,17)],default="all",nargs="?")
    a=p.parse_args()
    for fn in LABS if a.lab=="all" else [LABS[int(a.lab)-1]]:
        print("\n",fn.__name__,fn.__doc__);fn()
