"""Dieciséis laboratorios. Ejecutar desde cualquier directorio con Python 3.11+."""
from pathlib import Path
import sys, argparse
# Las rutas se calculan desde la ubicación de este archivo (y no desde la
# carpeta actual) para que el script funcione se lance desde donde se lance.
# parents[2] sube de labs/python/run.py hasta la raíz del proyecto.
ROOT=Path(__file__).resolve().parents[2]
# Permite importar el paquete `cliodynamics`, que vive dentro de src/.
sys.path.insert(0,str(ROOT/"src"))
import numpy as np
import pandas as pd
import matplotlib
# "Agg" dibuja directamente a archivo, sin abrir ventanas. Debe elegirse
# antes de importar pyplot.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cliodynamics.models import *
DATA=ROOT/"data/synthetic/panel.csv"
OUT=ROOT/"outputs"

def panel():
    """Carga el panel sintético, verificado y ordenado.

    Pregunta: ¿con qué datos trabajan los laboratorios y son los esperados?

    Entradas: ninguna (lee DATA).
    Salida: DataFrame ordenado por sociedad y paso.
    Supuestos: hay una sola fila por (sociedad, paso) y todo dato es inventado.
    """
    df=pd.read_csv(DATA)
    # Una clave repetida contaría dos veces la misma observación.
    assert not df.duplicated(["society","step"]).any()
    # Resguardo: estos ejercicios no deben mezclarse con datos reales.
    assert (df.origin=="SYNTHETIC").all()
    # El orden temporal importa para shift() y para dibujar líneas.
    # drop=True descarta el índice antiguo en vez de guardarlo como columna.
    return df.sort_values(["society","step"]).reset_index(drop=True)

def save(fig,name):
    """Guarda una figura en la carpeta de resultados.

    Pregunta: ninguna; es una utilidad para no repetir código.

    Entradas: fig, la figura de matplotlib; name, el nombre del archivo.
    Salida: nada; escribe OUT/name.
    Supuestos: se puede escribir en la raíz del proyecto.
    """
    OUT.mkdir(exist_ok=True)
    # Ajusta márgenes para que no se corten títulos ni etiquetas.
    fig.tight_layout()
    fig.savefig(OUT/name,dpi=130)
    # Cerrar libera memoria; importa al correr los 16 laboratorios seguidos.
    plt.close(fig)

def lab01():
    """Hipótesis rivales: asociación simulada no implica causalidad.

    Pregunta: si dos variables se mueven juntas, ¿podemos decir que una causa la otra?

    Entradas: el panel sintético.
    Salida: imprime una matriz de correlaciones.
    Supuestos: corr() mide solo asociación lineal (Pearson) y aquí mezcla
    todas las sociedades y todos los pasos.
    """
    df=panel()
    # Cada celda va de -1 a 1; la diagonal es 1 (cada variable consigo misma).
    corr=df[["real_wage_index","unemployment_pct","pressure_simulated"]].corr()
    # Tres decimales bastan para leer la tabla.
    print(corr.round(3))
    # Dos series con tendencia en el tiempo pueden correlacionar sin influirse:
    # por eso se enuncia una hipótesis rival.
    print("H1: presión asociada a salario; H2: trayectoria común. No identificar causalidad.")

def lab02():
    """Comparar políticas de faltantes y garantizar clave.

    Pregunta: ¿cuánto cambia una proporción según qué hagamos con los datos que faltan?

    Entradas: un ejemplo mínimo de 4 casos y el panel.
    Salida: imprime tres formas de resumir el ejemplo y el número de filas válidas.
    Supuestos: la variable es binaria (1 = presente, 0 = ausente, NaN = no se sabe).
    """
    # Un sí, un no y dos desconocidos: lo mínimo para que las políticas difieran.
    known=pd.Series([1.,0.,np.nan,np.nan])
    # mean() ignora los NaN (usa 2 casos). fillna(0) convierte "no sé" en "no"
    # (usa 4 casos) y por eso baja la proporción artificialmente.
    print("casos conocidos:",known.mean(),"recodificar NA incorrectamente:",known.fillna(0).mean())
    # Límite inferior: todos los desconocidos eran 0. Superior: todos eran 1.
    # La verdad tiene que estar entre ambos, sin suponer nada más.
    print("límites sin supuestos:",known.sum()/len(known),(known.sum()+known.isna().sum())/len(known))
    # Llamar a panel() ejecuta además sus comprobaciones de clave y de origen.
    print("Filas válidas:",len(panel()))

def lab03():
    """Fórmulas, conservación de unidades, crecimiento y Gini.

    Pregunta: ¿sabemos calcular e interpretar las medidas básicas sin confundir unidades?

    Entradas: números de ejemplo fijos.
    Salida: imprime un crecimiento, un Gini y la comparación entre % y puntos porcentuales.
    Supuestos: las tasas se escriben como fracción (.02 = 2 %).
    """
    # 10 000 unidades al 2 % durante 10 períodos; y tres ingresos, uno mayor que los otros.
    print("P(10):",growth(10000,.02,10),"Gini:",gini([10,10,30]))
    # Pasar de 8 % a 10 % es subir 2 puntos porcentuales, pero un 25 % en
    # términos relativos. Son afirmaciones distintas sobre el mismo cambio.
    print("Tasa % frente a pp:",(10-8)/8*100,10-8)

def make_forecast():
    """Test cronológico; y siguiente solo se usa como etiqueta, nunca entrada.

    Pregunta: con lo que se sabe en el paso t, ¿se puede predecir la presión en t+1?

    Entradas: ninguna directa (lee el panel).
    Salida: (held, coefficients). held son las filas de prueba con la
    predicción lineal y la de persistencia; coefficients son el intercepto
    seguido de un coeficiente por variable.
    Supuestos: relación lineal, igual para todas las sociedades y estable en el tiempo.
    """
    df=panel().copy()
    # shift(-1) trae a cada fila el valor del paso siguiente. El groupby impide
    # que la última fila de una sociedad tome el primer valor de otra.
    df["target"]=df.groupby("society").pressure_simulated.shift(-1)
    # El último paso de cada sociedad no tiene "siguiente": se descarta.
    df=df.dropna(subset=["target"])
    # Se corta por fecha y no al azar: se entrena con el pasado y se evalúa en
    # el futuro. Un corte aleatorio dejaría que el modelo espiara el futuro.
    train=df[df.step<=40]
    test=df[df.step>=41]
    # Solo variables medidas en t. `target` no puede estar aquí (sería fuga de información).
    features=["pressure_simulated","unemployment_pct","real_wage_index","competition_ratio","debt_gdp"]
    # La columna de unos permite estimar el intercepto (el término constante).
    X=np.column_stack([np.ones(len(train)),train[features].to_numpy()])
    # lstsq busca los coeficientes que minimizan la suma de errores al cuadrado.
    # Devuelve varias cosas; [0] son los coeficientes. rcond=None usa el umbral
    # numérico recomendado por numpy.
    coefficients=np.linalg.lstsq(X,train.target.to_numpy(),rcond=None)[0]
    # Se aplican a los datos de prueba los coeficientes aprendidos en el
    # entrenamiento, sin reajustar nada. @ es el producto matricial.
    predictions=np.column_stack([np.ones(len(test)),test[features].to_numpy()])@coefficients
    # baseline es la predicción de persistencia: "mañana será igual que hoy".
    held=test.assign(linear_prediction=predictions,baseline=test.pressure_simulated)
    return held,coefficients

def lab04():
    """Regresión por mínimos cuadrados, con baseline de persistencia.

    Pregunta: ¿la regresión predice mejor que simplemente repetir el último valor?

    Entradas: el resultado de make_forecast().
    Salida: imprime el MAE de ambos métodos y los coeficientes.
    Supuestos: los de make_forecast().
    """
    held,beta=make_forecast()
    # Un error solo es "bajo" en comparación con algo; el baseline es ese algo.
    print("MAE persistencia:",mae(held.target.tolist(),held.baseline.tolist()))
    print("MAE lineal:",mae(held.target.tolist(),held.linear_prediction.tolist()))
    # El primero es el intercepto. No deben leerse como efectos causales.
    print("coeficientes:",beta)

def lab05():
    """Balance demográfico y trayectorias de población.

    Pregunta: ¿cómo cambia una población según sus entradas y salidas, y qué
    trayectorias tienen las sociedades del panel?

    Entradas: un ejemplo numérico y el panel.
    Salida: imprime la población final del ejemplo y guarda 05_population.png.
    Supuestos: los del balance demográfico. Este código no calcula tasas
    laborales; ese tema queda para la discusión.
    """
    # En orden: población inicial, nacimientos, muertes, inmigración, emigración.
    print("P final:",population_balance(100000,2000,1000,600,400))
    df=panel()
    fig,ax=plt.subplots(figsize=(8,4))
    # Una línea por sociedad; sin agrupar, se unirían puntos de sociedades distintas.
    for society,g in df.groupby("society"): ax.plot(g.step,g.population,label=society)
    ax.set(xlabel="Paso ficticio",ylabel="Población simulada",title="Trayectorias demográficas sintéticas")
    # Dos columnas y letra chica para que la leyenda no tape el gráfico.
    ax.legend(ncol=2,fontsize=8)
    save(fig,"05_population.png")

def lab06():
    """Sensibilidad de deuda/PIB y salarios reales, no proyección económica.

    Pregunta: manteniendo todo lo demás igual, ¿cuánto cambia la trayectoria
    de la deuda según cuánto crezca la economía?

    Entradas: parámetros hipotéticos fijos.
    Salida: imprime un salario real y un paso de deuda; guarda 06_debt.png.
    Supuestos: interés, crecimiento y déficit constantes durante 20 pasos.
    """
    # Salario real = salario nominal (630) / índice de precios (1.32).
    # La deuda parte en 50 % del PIB, interés 6 %, crecimiento 4 %, déficit primario 2 %.
    print("Salario real:",630/1.32, "Deuda siguiente:",debt_next(.5,.06,.04,-.02))
    fig,ax=plt.subplots(figsize=(8,4))
    # Tres crecimientos: muy por debajo del interés (1 %), algo por debajo (4 %) y por encima (7 %).
    # Es lo único que cambia entre curvas, así que las diferencias se le atribuyen.
    for g in [.01,.04,.07]:
        # Cada escenario parte de la misma deuda inicial.
        d=[.5]
        # d[-1] es el último valor: cada paso se calcula a partir del anterior.
        for _ in range(20): d.append(debt_next(d[-1],.06,g,-.01))
        # 21 puntos (el inicial más 20 pasos); *100 para mostrar porcentajes.
        ax.plot(range(21),np.array(d)*100,label=f"g={g:.0%}")
    ax.set(xlabel="Paso hipotético",ylabel="Deuda / PIB (%)",title="Escenarios condicionales de deuda")
    ax.legend()
    save(fig,"06_debt.png")

def lab07():
    """Comparar proxies institucionales ficticios, sin rankings.

    Pregunta: ¿qué estamos midiendo realmente cuando usamos una variable en lugar de otra?

    Entradas: el panel.
    Salida: imprime estadísticos descriptivos.
    Supuestos: ninguno defendible sobre el proxy; está elegido para criticarlo.
    """
    df=panel()
    # Un proxy es un sustituto de algo que no observamos. Este es malo a
    # propósito: poca deuda no implica un Estado capaz.
    df["proxy_capacity"]=1-df.debt_gdp
    # describe() resume distribución (media, dispersión, cuartiles) sin ordenar sociedades.
    print(df[["proxy_capacity","real_wage_index"]].describe().round(3))
    print("1-deuda es una aproximación arbitraria, no medida de capacidad estatal.")

def lab08():
    """Índice didáctico: sensibilidad a pesos; no PSI oficial.

    Pregunta: ¿cambia la historia que cuenta un índice si cambiamos los pesos de sus componentes?

    Entradas: la sociedad ficticia FIC-01 del panel.
    Salida: guarda 08_weights.png con una curva por combinación de pesos.
    Supuestos: los topes de normalización (20 y 3) son elecciones didácticas.
    """
    # Una sola sociedad, para que lo único que distinga las curvas sean los pesos.
    df=panel().query("society == 'FIC-01'").copy()
    # El índice exige entradas en [0,1]: clip recorta a un rango y luego se divide por el tope.
    m=df.unemployment_pct.clip(0,20)/20
    e=df.competition_ratio.clip(0,3)/3
    # La deuda se usa tal cual; si saliera de [0,1], educational_pressure daría error.
    f=df.debt_gdp
    fig,ax=plt.subplots(figsize=(8,4))
    # Pesos iguales, luego énfasis en lo material y luego en lo fiscal.
    for w in [(1/3,1/3,1/3),(.6,.2,.2),(.2,.2,.6)]:
        scores=[educational_pressure(a,b,c,w) for a,b,c in zip(m,e,f)]
        # El redondeo es solo para que la leyenda sea legible.
        ax.plot(df.step,scores,label=str(tuple(round(x,2) for x in w)))
    ax.set(xlabel="Paso ficticio",ylabel="Puntuación 0–1",title="Sensibilidad a pesos arbitrarios")
    ax.legend()
    save(fig,"08_weights.png")

def lab09():
    """Convergencia de Euler y Monte Carlo de parámetros hipotéticos.

    Pregunta: ¿se reduce el error de una simulación al achicar el paso? Y si
    no conocemos bien la tasa, ¿cuánta incertidumbre hay en la trayectoria?

    Entradas: parámetros fijos (inicio 100, capacidad 1000) y una semilla.
    Salida: imprime el error para tres pasos y guarda 09_monte_carlo.png.
    Supuestos: la tasa es uniforme entre 0.1 y 0.3; la banda depende de esa elección.
    """
    # Cada h es la mitad del anterior. En Euler, el error debería bajar aproximadamente a la mitad.
    for h in [.5,.25,.125]:
        # 10/h pasos, para llegar siempre al mismo tiempo final t=10; [-1] es el último valor.
        y=logistic_euler(100,.25,1000,int(10/h),h)[-1]
        print("h",h,"error",abs(y-logistic_exact(100,.25,1000,10)))
    # Semilla fija para que todos obtengan lo mismo. Se sortean 200 tasas posibles.
    rng=np.random.default_rng(42)
    rates=rng.uniform(.1,.3,200)
    # Tiempos enteros de 0 a 40 (arange excluye el extremo derecho).
    t=np.arange(0,41)
    # Monte Carlo: una trayectoria completa por cada tasa (filas = tasas, columnas = tiempos).
    trajectories=np.array([[logistic_exact(100,r,1000,float(i)) for i in t] for r in rates])
    # axis=0 calcula los cuantiles entre trayectorias, por separado en cada tiempo.
    # Entre Q05 y Q95 queda el 90 % central de las simulaciones.
    lo,mid,hi=np.quantile(trajectories,[.05,.5,.95],axis=0)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(t,mid,label="Mediana")
    # alpha es la transparencia de la banda.
    ax.fill_between(t,lo,hi,alpha=.2,label="Q05–Q95 simulados")
    ax.set(xlabel="Paso",ylabel="Stock",title="Incertidumbre condicionada a tasa supuesta")
    ax.legend()
    save(fig,"09_monte_carlo.png")

def lab10():
    """Agentes, conservación de recursos y topologías.

    Pregunta: ¿genera desigualdad el puro azar? ¿Importa la forma de una red
    para la velocidad con que algo se difunde?

    Entradas: valores por defecto de transfer_agents y dos redes de 4 nodos.
    Salida: imprime un Gini y dos difusiones; guarda 10_agents.png.
    Supuestos: los de transfer_agents y diffuse.
    """
    holdings=transfer_agents()
    # 40 agentes * 10 unidades = 400. Comprobar lo que debe conservarse es
    # una buena forma de detectar errores en una simulación.
    assert sum(holdings)==400 and min(holdings)>=0
    print("Gini",gini(holdings))
    # Mismos nodos y mismo número de aristas, distinta forma: en la cadena D
    # está a 3 pasos de A; en la estrella, todos están a 1.
    print("Cadena:",diffuse([("A","B"),("B","C"),("C","D")],"A"))
    print("Estrella:",diffuse([("A","B"),("A","C"),("A","D")],"A"))
    fig,ax=plt.subplots(figsize=(8,4))
    # bins es el número de barras del histograma.
    ax.hist(holdings,bins=12)
    ax.set(xlabel="Unidades",ylabel="Agentes",title="Intercambio ficticio, recursos conservados")
    save(fig,"10_agents.png")

def lab11():
    """Preparación de caso Chile: esquema externo sin inventar observaciones.

    Pregunta: ¿tenemos datos reales para este caso y qué tan completos están?

    Entradas: los archivos data/external/CHL_*.csv, si existen.
    Salida: imprime observaciones y faltantes por archivo, o instrucciones si no hay archivos.
    Supuestos: cada CSV externo tiene una columna `value`.
    """
    # sorted hace que el orden de salida sea el mismo en cualquier sistema.
    files=sorted((ROOT/"data/external").glob("CHL_*.csv"))
    # Sin datos no se fabrica nada: se explica cómo obtenerlos y se sale.
    if not files:
        print("No hay datos reales instalados. Consulta data/external/README.md o ejecuta scripts/fetch_world_bank.py --country CHL.")
        print("Práctica offline: comparar sociedades ficticias, no identificarlas con países reales.")
        print(panel().groupby("society").population.agg(["min","max"]))
        return
    for file in files:
        df=pd.read_csv(file)
        # Antes de analizar nada, conviene saber cuánto hay y cuánto falta.
        print(file.name,"observaciones",len(df),"faltantes",df.value.isna().sum())

def lab12():
    """Evaluación final con métricas por sociedad, test temporal y gráfico.

    Pregunta: ¿la ventaja (o desventaja) del modelo lineal se mantiene en cada sociedad?

    Entradas: el resultado de make_forecast().
    Salida: imprime el MAE por sociedad y guarda 12_validation.png (FIC-01).
    Supuestos: los de make_forecast().
    """
    # El guion bajo indica que aquí no usamos los coeficientes.
    held,_=make_forecast()
    print("Test (pasos 41–59; target paso siguiente):")
    # Un promedio global puede esconder sociedades donde el modelo falla: se desagrega.
    for s,g in held.groupby("society"):
        print(s, "MAE persistencia",round(mae(g.target.tolist(),g.baseline.tolist()),4),"MAE lineal",round(mae(g.target.tolist(),g.linear_prediction.tolist()),4))
    g=held.query("society=='FIC-01'")
    fig,ax=plt.subplots(figsize=(8,4))
    # step+1 en el eje x: cada valor se dibuja en el paso que se quería predecir,
    # no en el paso desde el que se hizo la predicción.
    ax.plot(g.step+1,g.target,label="Objetivo simulado")
    ax.plot(g.step+1,g.baseline,label="Persistencia")
    ax.plot(g.step+1,g.linear_prediction,label="Lineal")
    ax.set(xlabel="Paso objetivo",ylabel="Puntuación educativa",title="Prueba futura exclusivamente sintética")
    ax.legend()
    save(fig,"12_validation.png")

def lab13():
    """Ecuación de Price con grupos ficticios: selección entre y dentro de grupos.

    Pregunta: ¿puede aumentar la cooperación en el total aunque cooperar
    perjudique a quien coopera dentro de su grupo?

    Entradas: tres grupos inventados y un costo de cooperar.
    Salida: imprime la descomposición de Price y guarda 13_price.png.
    Supuestos: los grupos más cooperadores crecen más (está puesto en los
    datos) y dentro de cada grupo la cooperación cae en cost * z * (1 - z).
    """
    groups=[(100,.8,1.30),(100,.5,1.10),(100,.2,.90)]  # tamaño, frecuencia cooperadora, crecimiento
    # Intensidad con que la cooperación retrocede dentro de cada grupo.
    cost=.05
    # Se separan en tres vectores: n = tamaños, z = frecuencias, w = crecimientos.
    n=np.array([g[0] for g in groups],float)
    z=np.array([g[1] for g in groups])
    w=np.array([g[2] for g in groups])
    # z*(1-z) es máximo con mitad y mitad, y nulo si todos o nadie cooperan:
    # sin variación interna no hay nada que seleccionar.
    z_next=z-cost*z*(1-z)
    # Crecimiento medio. Se pondera por n porque un grupo grande pesa más.
    W=np.average(w,weights=n)
    # Entre grupos: covarianza entre crecer y ser cooperador, dividida por W.
    between=np.average((w-W)*(z-np.average(z,weights=n)),weights=n)/W
    # Dentro de grupos: cambio interno de z, ponderado por cuánto crece cada grupo.
    within=np.average(w*(z_next-z),weights=n)/W
    # Cambio total calculado directamente: frecuencia final (con los nuevos
    # tamaños, n*w) menos frecuencia inicial.
    total=np.average(z_next,weights=n*w)-np.average(z,weights=n)
    # La ecuación de Price es una identidad: ambas partes deben sumar el total.
    # isclose tolera el redondeo de los decimales.
    assert np.isclose(between+within,total)
    print(f"entre grupos {between:+.4f}  dentro de grupos {within:+.4f}  cambio total {total:+.4f}")
    # 61 valores de 0 a 0.6 (de centésima en centésima) para ver dónde cambia el signo.
    costs=np.linspace(0,.6,61)
    # El término entre grupos no depende del costo; solo se recalcula el interno.
    change=[between+np.average(w*(-c*z*(1-z)),weights=n)/W for c in costs]
    fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(costs,change)
    # Línea en cero: sobre ella la cooperación aumenta, bajo ella disminuye.
    ax.axhline(0,lw=.8,color="gray")
    ax.set(xlabel="Intensidad de selección interna (supuesta)",ylabel="Cambio en cooperación",title="Price: cuándo gana el nivel de grupo")
    save(fig,"13_price.png")

def lab14():
    """Colas pesadas: estimador de máxima verosimilitud sobre tamaños sintéticos.

    Pregunta: ¿cuántos eventos hay que observar para estimar bien el exponente
    de una ley de potencias?

    Entradas: un alfa verdadero conocido y una semilla.
    Salida: imprime el rango de estimaciones según n y guarda 14_tails.png.
    Supuestos: ley de potencias (Pareto) continua, con tamaño mínimo 1 conocido.
    """
    # Fijamos nosotros el alfa verdadero: así podemos saber cuánto se equivoca el estimador.
    rng=np.random.default_rng(42)
    alpha=2.5
    # Tres tamaños de muestra, cada uno diez veces mayor que el anterior.
    for n in [50,500,5000]:
        # (1-U)**(-1/(alpha-1)), con U uniforme en [0,1), genera valores Pareto
        # (método de la transformada inversa; 1-U nunca es 0).
        # El estimador de máxima verosimilitud es 1 + n / suma(log x), con mínimo 1.
        # Se repite con 500 muestras para ver cuánto varía la estimación.
        est=[1+n/np.log((1-rng.random(n))**(-1/(alpha-1))).sum() for _ in range(500)]
        # Intervalo que contiene el 90 % central de esas 500 estimaciones.
        lo,hi=np.quantile(est,[.05,.95])
        print(f"n={n:5d}  alfa verdadero {alpha}  90% de estimaciones en [{lo:.2f}, {hi:.2f}]")
    # Una muestra nueva para el gráfico, ordenada de menor a mayor.
    x=np.sort((1-rng.random(2000))**(-1/(alpha-1)))
    fig,ax=plt.subplots(figsize=(8,4))
    # Con los datos ordenados, 1 - posición/N es la proporción que es >= x.
    # En escala log-log, una ley de potencias se ve aproximadamente como una recta.
    ax.loglog(x,1-np.arange(len(x))/len(x),".",ms=3)
    ax.set(xlabel="Tamaño del evento sintético",ylabel="P(X ≥ x)",title="Función de supervivencia en escala log-log")
    save(fig,"14_tails.png")

def lab15():
    """Modelo maltusiano didáctico con y sin respuesta tecnológica de tipo Boserup.

    Pregunta: ¿qué le pasa a una población limitada por la comida si la propia
    presión demográfica impulsa mejoras técnicas?

    Entradas: parámetros inventados, sin calibrar.
    Salida: imprime población y técnica finales y guarda 15_malthus.png.
    Supuestos: rendimientos decrecientes del trabajo, y una técnica que mejora
    más rápido cuanta más gente hay (hasta un tope).
    """
    fig,ax=plt.subplots(figsize=(8,4))
    # Dos corridas idénticas salvo por `response`: con 0 la técnica queda fija (Malthus);
    # con 0.004 puede mejorar hasta 0,4 % por paso (Boserup).
    for label,response in [("Sin respuesta",0.0),("Con respuesta",0.004)]:
        # Mismo punto de partida: 50 personas y técnica igual a 1.
        pop=[50.0]
        tech=1.0
        for _ in range(400):
            # Comida por persona. La producción es técnica * 100 * población^0.6;
            # como el exponente es menor que 1, al dividir por la población
            # a cada persona le toca menos cuando son más.
            food=tech*100*pop[-1]**.6/pop[-1]
            # min(..., 1) pone el tope: desde 500 personas la mejora es la máxima.
            tech*=1+response*min(pop[-1]/500,1)
            # La población crece si food > 10 (umbral de subsistencia) y cae si
            # food < 10. tanh acota la variación a menos de 3 % por paso.
            pop.append(pop[-1]*(1+.03*np.tanh(food/10-1)))
        print(f"{label}: población final {pop[-1]:.0f}, técnica {tech:.2f}")
        ax.plot(pop,label=label)
    ax.set(xlabel="Paso ficticio",ylabel="Población",title="Trampa maltusiana y respuesta de Boserup (didáctico)")
    ax.legend()
    save(fig,"15_malthus.png")

def lab16():
    """Cómo recodificar faltantes como ausencia puede fabricar un resultado (sintético).

    Pregunta: ¿puede aparecer una relación entre complejidad y un rasgo que en
    realidad no existe, solo por cómo se registraron los datos?

    Entradas: 4000 casos sintéticos y una semilla.
    Salida: imprime tres curvas por quintil y guarda 16_missing.png.
    Supuestos: el rasgo es independiente de la complejidad, pero la
    probabilidad de que quede registrado aumenta con ella.
    """
    rng=np.random.default_rng(7)
    # n grande para que lo que se vea no sea ruido de una muestra chica.
    n=4000
    # complexity es uniforme en [0,1); trait es verdadero en ~60 % de los casos.
    complexity=rng.random(n)
    trait=rng.random(n)<.6  # el rasgo NO depende de la complejidad
    # La probabilidad de registro va de 10 % (complejidad 0) a 95 % (complejidad 1).
    observed=rng.random(n)<(.1+.85*complexity)        # pero su registro sí
    # Cuatro cortes definen cinco tramos iguales de complejidad, numerados de 0 a 4.
    bins=np.digitize(complexity,[.2,.4,.6,.8])
    x=np.arange(5)
    # La media de valores verdadero/falso es la proporción de verdaderos.
    # truth: usa todos los casos (solo posible porque los datos son simulados).
    truth=[trait[bins==b].mean() for b in x]
    # complete: usa solo los casos registrados.
    complete=[trait[(bins==b)&observed].mean() for b in x]
    # zero: mantiene a todos en el denominador y cuenta lo no registrado como
    # "no tiene el rasgo". Aquí se fabrica la relación creciente.
    zero=[(trait&observed)[bins==b].mean() for b in x]
    for name,v in [("verdad",truth),("casos observados",complete),("NA tratado como 0",zero)]: print(f"{name:18s}",np.round(v,2))
    fig,ax=plt.subplots(figsize=(8,4))
    for name,v in [("Verdad",truth),("Casos observados",complete),("NA = 0",zero)]: ax.plot(x,v,marker="o",label=name)
    # ylim fijo de 0 a 1: un eje recortado exageraría o escondería diferencias.
    ax.set(xlabel="Quintil de complejidad",ylabel="Frecuencia del rasgo",ylim=(0,1),title="Un resultado fabricado por la codificación")
    ax.legend()
    save(fig,"16_missing.png")

# El orden de esta lista define el número de cada laboratorio.
LABS=[lab01,lab02,lab03,lab04,lab05,lab06,lab07,lab08,lab09,lab10,lab11,lab12,lab13,lab14,lab15,lab16]
# Este bloque corre solo al ejecutar el archivo, no al importarlo.
if __name__=="__main__":
    p=argparse.ArgumentParser()
    # Acepta "all" o un número del 1 al 16; nargs="?" lo hace opcional (por defecto, all).
    p.add_argument("lab",choices=["all"]+[str(i) for i in range(1,17)],default="all",nargs="?")
    a=p.parse_args()
    # int(a.lab)-1 porque las listas parten en 0 y los laboratorios en 1.
    for fn in LABS if a.lab=="all" else [LABS[int(a.lab)-1]]:
        print("\n",fn.__name__,fn.__doc__)
        fn()
