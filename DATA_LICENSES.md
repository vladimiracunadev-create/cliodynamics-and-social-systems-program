# Licencias de datos

Inventario a **15 de diciembre de 2026**.

## Datos incluidos en el repositorio

| Archivo | Origen | Contenido | Tratamiento |
|---|---|---|---|
| `data/synthetic/panel.csv` | Generado por `scripts/generate_data.py` | 480 filas de 8 sociedades ficticias, marcadas `origin=SYNTHETIC` | Material original, ofrecido bajo MIT junto con su generador. No describe ninguna sociedad real |

Los únicos datos de terceros versionados son los extractos del Banco Mundial en `data/open/` (CC BY 4.0); ningún otro dataset de terceros se versiona. `data/external/` está excluido por `.gitignore`,
salvo su README.

## Fuentes externas referidas, no redistribuidas

Cada persona descarga por su cuenta y bajo los términos vigentes del proveedor. La columna
de términos apunta a la fuente oficial: **verifícalos en la versión que descargues**, porque
cambian entre releases y pueden diferir entre variables.

| Fuente | Dónde revisar sus términos | Precaución |
|---|---|---|
| Seshat: Global History Databank | https://seshat-global-history-databank.github.io/seshat/ | Hay releases con restricción no comercial; revisar el release concreto |
| Maddison Project Database 2023 | https://www.rug.nl/ggdc/historicaldevelopment/maddison/ | Exige cita; revisar atribución de fuentes subyacentes |
| V-Dem | https://www.v-dem.net/data/ | Citar versión y codebook |
| Banco Mundial | https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets | Algunos indicadores provienen de terceros con condiciones propias |
| Banco Central de Chile (BDE) | https://si3.bcentral.cl/siete | La API requiere registro; nunca versionar credenciales |
| INE Chile | https://www.ine.gob.cl/ | Citar producto, fecha y ficha metodológica |
| CEPALSTAT | https://statistics.cepal.org/portal/cepalstat/ | Citar indicador y fecha de consulta |

## Regla para incorporar datos

| Campo | Requisito |
|---|---|
| Nombre y versión | Identificación inequívoca del conjunto |
| Proveedor y URL canónica | Fuente primaria comprobable |
| Licencia | Identificador y enlace al texto aplicable |
| Alcance incorporado | Archivos, filas, columnas o transformación incluidos |
| Atribución | Texto exigido por el proveedor |
| Cambios | Limpieza, filtrado, agregación o imputación |
| Restricciones | Uso comercial, redistribución, privacidad u otras |
| Trazabilidad | Fecha de descarga y SHA-256 del archivo crudo |

Una URL pública no equivale a permiso de redistribución. MIT y CC BY-NC-SA 4.0 no alcanzan
a los datos de terceros.

## Datos abiertos incluidos

`data/open/` contiene extractos de indicadores del Banco Mundial bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicadores, URL, fecha de descarga y atribución en `data/open/README.md`. No quedan cubiertos por la licencia MIT ni por la CC BY-NC-SA del programa.
