# Arquitectura

[← README principal](../README.md)

Repositorio estático, sin servicios ni backend. Todo se lee en GitHub y se ejecuta en local.

![Diagrama de arquitectura](../diagrams/architecture.svg)

| Capa | Dónde | Qué contiene |
|---|---|---|
| Currículo | `curriculum/` | `manifest.json` (bloques y clases), `bloques.json` (explicación pedagógica), `estado.json` (qué está publicado) y las clases |
| Diagramas | `assets/diagramas/` | Fichas JSON en `specs/` y los SVG generados desde ellas |
| Práctica | `labs/`, `notebooks/`, `projects/` | 16 laboratorios, 16 notebooks y el capstone |
| Modelos | `src/`, `tests/` | Funciones matemáticas y sus pruebas |
| Datos | `data/` | Panel sintético; los datos externos no se versionan |
| Procedencia | `sources/` | Resultado del cotejo bibliográfico |
| Herramientas | `scripts/` | Generadores de diagramas, navegación e índices; validadores |

## Qué se genera
- `assets/diagramas/`: SVG dibujados uno a uno para cada clase y bloque; se editan a mano, no se generan.
- `scripts/build_nav.py`: navegación anterior/siguiente en las clases.
- `scripts/build_indexes.py`: README principal, malla, README de bloques y `knowledge/corpus.jsonl`.

## Qué se comprueba en CI
Pruebas unitarias, estructura del repositorio, cada clase publicada (secciones, extensión, fuentes, diagramas y ejecución de su código) y los 16 laboratorios.
