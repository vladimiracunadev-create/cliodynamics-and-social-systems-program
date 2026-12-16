# Auditoría de licencias

[← README principal](README.md)

**Fecha de corte:** 15 de diciembre de 2026. Revisión técnica de procedencia y marcado; no es un dictamen jurídico.

## Resultado
MIT para el software y CC BY-NC-SA 4.0 para la expresión pedagógica original. Datos y terceros se documentan por separado.

## Mapa de alcance

| Ruta o elemento | Licencia o tratamiento |
|---|---|
| `src/`, `scripts/`, `tests/`, `labs/python/`, `labs/r/`, workflows y configuración | MIT |
| Celdas de código de `notebooks/` y bloques de código dentro de las clases | MIT |
| Prosa de `curriculum/`, `docs/`, `labs/*.md`, `projects/`, `README.md` | CC BY-NC-SA 4.0 |
| SVG de `assets/diagramas/` y `diagrams/` | CC BY-NC-SA 4.0; el código que los genera, MIT |
| `knowledge/corpus.jsonl` | CC BY-NC-SA 4.0, por derivar del texto de las clases |
| `data/synthetic/` | Original, MIT junto con su generador |
| Obras citadas en las clases | Solo citas; no se redistribuyen ni se relicencian |
| `data/open/` | CC BY 4.0 del Banco Mundial; ver [DATA_LICENSES.md](DATA_LICENSES.md) |

## Comprobaciones
- Los únicos datos de terceros versionados son los extractos del Banco Mundial en `data/open/` (CC BY 4.0, con atribución); `data/external/` está excluido por `.gitignore`.
- No hay fotografías, mapas, tipografías ni figuras de terceros: todas las imágenes son SVG generados en el repositorio.
- Las dependencias no están vendorizadas.
- El historial Git público comienza con este esquema de licencias; ver [historial](docs/LICENSING_HISTORY.md).

## Alcance medido
- 120 clases y 16 explicaciones de bloque.
- Registro bibliográfico: 1041 obras consultadas; 993 encontradas en Crossref u Open Library, 34 confirmadas a mano y 14 sin respuesta del servicio al momento del corte.

## Límites
El cotejo bibliográfico verifica la existencia de las obras, no constituye un análisis de similitud textual frente a ellas.
