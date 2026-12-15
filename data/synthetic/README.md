# Panel de práctica, 100 % ficticio

480 registros = 8 sociedades abstractas × 60 pasos. La etiqueta FIC-01 etc. no corresponde a un país; los pasos no son años históricos. Generador determinista: `python scripts/generate_data.py`, semilla 2027. No usar para estimar ni afirmar hechos sociales reales.

| Campo | Tipo/unidad | Interpretación |
|---|---|---|
| society | texto | ID de unidad ficticia |
| step | entero 1–60 | paso temporal abstracto |
| population | entero | población simulada |
| unemployment_pct | porcentaje 0–100 | desocupación ficticia |
| real_wage_index | índice | salario real ficticio, referencia conceptual 100 |
| competition_ratio | razón | aspirantes/posiciones hipotéticos |
| debt_gdp | fracción | deuda/PIB ficticia |
| pressure_simulated | fracción 0–1 | objetivo artificial, no probabilidad de crisis |
| origin | texto | SYNTHETIC |

La presión se genera como combinación con persistencia y ruido; la regresión puede detectar la regla artificial, lo que no constituye evidencia de teoría histórica. Datos originales del proyecto bajo MIT; no incorporan datos externos.
