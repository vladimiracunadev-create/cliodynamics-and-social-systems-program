# Datos externos reales (no redistribuidos)

La carpeta está vacía intencionalmente. No todas las fuentes permiten redistribución plena. Consulta licencia, versión, codebook y cita antes de descarga; conserva archivos raw sin modificarlos y registra hash y procedencia. No mezclar con panel sintético.

## Banco Mundial (API documentada, conexión voluntaria)

`uv run python scripts/fetch_world_bank.py --country CHL --indicator SP.POP.TOTL --start 1990 --end 2024`

Prueba también PER y MEX. Indicadores disponibles: población total, PIB per cápita real (NY.GDP.PCAP.KD) y desocupación modelada (SL.UEM.TOTL.ZS, distinta de la medición oficial INE). Los valores ausentes quedan vacíos. El script conserva JSON y metadatos; requiere red y puede fallar si el servicio no responde. Ver documentación S07 en docs/FUENTES.md.

## Importación manual

- Seshat: elige un release y su codebook en la página de recursos. Ej. Equinox con condiciones CC BY-NC-SA; revisar licencia exacta del archivo, no subir al repo MIT automáticamente.
- Maddison Project Database 2023: descarga en portal Groningen; cita Bolt y Van Zanden (2024) y fuentes originales según condiciones (gráficos y subconjuntos).
- V-Dem: descarga release documentado y codebook; conserva incertidumbre y condiciones de uso.
- Chile: INE (mercado laboral, demografía, IPC), BDE Banco Central (API exige habilitar credencial), CEPALSTAT. No guardar token en Git, URL pública ni notebooks. Registrar fecha de revisión, unidad, ajustes y quiebres de serie.

Esquema recomendado de importación: identificador unidad, período, variable, valor, unidad, estado (observado/estimado/desconocido), fuente, versión, nota de comparabilidad. Una tabla derivada no modifica el original.
