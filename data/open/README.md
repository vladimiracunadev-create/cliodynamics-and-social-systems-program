# Datos abiertos de los casos

Seis series pequeñas descargadas de la API del Banco Mundial para los [casos con datos reales](../../casos/README.md). Los laboratorios siguen usando el [panel sintético](../synthetic/README.md); esta carpeta es aparte.

## Descarga, licencia y atribución

- **Fecha de descarga:** 16 de diciembre de 2026. La API informó `lastupdated` 2026-12-16 para los seis indicadores.
- **Países:** Argentina (ARG), Bolivia (BOL), Brasil (BRA), Chile (CHL), Colombia (COL), México (MEX), Perú (PER) y Uruguay (URY). Ventana solicitada: 1960-2024.
- **Licencia:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), según los [términos de uso de datos del Banco Mundial](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets). Varios indicadores se compilan a partir de otras agencias; revisa la ficha de cada uno antes de reutilizarlo fuera de este curso.
- **Atribución:** «The World Bank: World Development Indicators». El Banco Mundial no avala este programa ni sus análisis.
- **Transformaciones:** se conservaron país, año y valor; se omitieron las celdas sin dato (no se imputó ni se puso cero); los decimales se redondearon a tres cifras; se ordenó por país y año. Nada más.

## Formato

Todos los CSV tienen las columnas `pais` (ISO3), `anio` y `valor`. **Un año ausente es un dato ausente.**

## Indicadores

| Archivo | Código e indicador | Unidad | Filas | Años con algún dato | URL exacta |
|---|---|---|---:|---|---|
| `pib_per_capita.csv` | `NY.GDP.PCAP.KD` GDP per capita | US$ constantes de 2015 | 520 | 1960-2024 | [consulta](https://api.worldbank.org/v2/country/ARG;BOL;BRA;CHL;COL;MEX;PER;URY/indicator/NY.GDP.PCAP.KD?format=json&date=1960:2024&per_page=1000) |
| `esperanza_vida.csv` | `SP.DYN.LE00.IN` Life expectancy at birth, total | años | 520 | 1960-2024 | [consulta](https://api.worldbank.org/v2/country/ARG;BOL;BRA;CHL;COL;MEX;PER;URY/indicator/SP.DYN.LE00.IN?format=json&date=1960:2024&per_page=1000) |
| `gini.csv` | `SI.POV.GINI` Gini index | 0-100 | 232 | 1980-2024 | [consulta](https://api.worldbank.org/v2/country/ARG;BOL;BRA;CHL;COL;MEX;PER;URY/indicator/SI.POV.GINI?format=json&date=1960:2024&per_page=1000) |
| `matricula_terciaria.csv` | `SE.TER.ENRR` School enrollment, tertiary | % bruto | 207 | 1970-2024 | [consulta](https://api.worldbank.org/v2/country/ARG;BOL;BRA;CHL;COL;MEX;PER;URY/indicator/SE.TER.ENRR?format=json&date=1960:2024&per_page=1000) |
| `poblacion.csv` | `SP.POP.TOTL` Population, total | personas | 520 | 1960-2024 | [consulta](https://api.worldbank.org/v2/country/ARG;BOL;BRA;CHL;COL;MEX;PER;URY/indicator/SP.POP.TOTL?format=json&date=1960:2024&per_page=1000) |
| `inflacion_deflactor.csv` | `NY.GDP.DEFL.KD.ZG` Inflation, GDP deflator | % anual | 512 | 1961-2024 | [consulta](https://api.worldbank.org/v2/country/ARG;BOL;BRA;CHL;COL;MEX;PER;URY/indicator/NY.GDP.DEFL.KD.ZG?format=json&date=1960:2024&per_page=1000) |

## SHA-256 de la respuesta cruda (JSON) de cada URL

| Archivo | SHA-256 |
|---|---|
| `pib_per_capita` | `b5e87ea9763b84f7d358ad324d0f42a869f740f4dc32ebb6cf1dff057b9c2bb6` |
| `esperanza_vida` | `a7113f6f807cabfc395a3e5dec973471a7f6a2d11034647a5dd90f06eafa42a1` |
| `gini` | `3c4b10a859613aac182b759aff44c3dce8356e00a6d9924d502369f4e0bc81ae` |
| `matricula_terciaria` | `2551b3b94dbb6b84120092416d8be8a77ae41170687b38d33862b28773de23a4` |
| `poblacion` | `6f61189a2e744f29c511a4d296ffb4177f7ae9030aad1ad311762de340f89348` |
| `inflacion_deflactor` | `f929e7355d34c6b5aef5c1108e40171e598d076e705787f1bfc8ea905d5976da` |

## Advertencias

- **Las series se revisan.** Si vuelves a consultar las URL, puedes obtener cifras distintas (y otro hash). Los resultados citados en los casos corresponden a esta descarga.
- **Gini:** mezcla encuestas con años, cobertura y métodos distintos (ingreso o consumo, urbana o nacional). La cobertura temporal va de 45 % a 91 % según el país. Comparar niveles entre países exige leer la ficha de cada encuesta.
- **Matrícula terciaria bruta:** divide a todos los matriculados por la población del grupo de edad teórico, así que puede superar 100. Brasil solo tiene datos desde 2012 y Chile desde 2002.
- **Población:** son estimaciones de mitad de año; entre censos son salida de un modelo demográfico, y una revisión censal o migratoria puede producir quiebres.
- **Esperanza de vida:** es de período y en parte modelada; la suavidad de la serie no es evidencia de que la realidad fuera suave.
- **PIB per cápita en dólares constantes:** sirve para seguir a un país en el tiempo. No está ajustado por paridad de poder de compra.
- **Deflactor del PIB:** no es el IPC. En hiperinflaciones toma valores de miles por ciento, que dominan cualquier media o correlación de Pearson.
