<div align="center">

# 🏛️ Programa de Cliodinámica y Sistemas Sociales

![Portada del programa: 16 bloques y 120 clases](assets/diagramas/portada.svg)

## **120 clases · 16 bloques · de la fuente histórica al modelo auditable**

[![CI](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program/actions/workflows/ci.yml)
[![Malla](https://img.shields.io/badge/clases-120%20·%2016%20bloques-7c5cff?style=for-the-badge)](curriculum/INDEX.md)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![Licencias](https://img.shields.io/badge/licencias-MIT%20%2B%20CC%20BY--NC--SA%204.0-3fb950?style=for-the-badge)](#-licencias)

[📋 Malla](curriculum/INDEX.md) · [📏 Estándar de clase](docs/ESTANDAR_DE_CLASE.md) · [📗 Fuentes](docs/FUENTES.md) · [📖 Glosario](docs/GLOSARIO.md) · [🏗️ Arquitectura](docs/ARQUITECTURA.md)

</div>

> [!IMPORTANT]
> Programa de autoformación, **sin revisión experta ni por pares**, escrito con asistencia de IA.
> No es un instrumento de predicción de crisis ni otorga certificación.

## 🚧 Estado

El programa se publica **bloque a bloque**: un bloque entra a `main` solo cuando todas sus clases
pasan la verificación. Ahora mismo: **{{B}} de 16 bloques · {{N}} de 120 clases publicadas.**

| # | Bloque | Clases | Estado |
|---|---|---:|---|
{{TABLA}}
## 🎯 Qué tiene cada clase

- 📏 5.000 palabras o más, verificadas en CI
- 🗺️ Dos diagramas SVG: mapa conceptual y ejemplo trabajado
- 🏛️ Caso de apertura y 🧮 ejemplo resuelto paso a paso
- 💻 Práctica en Python (biblioteca estándar) que el CI ejecuta
- ⚖️ Qué sostiene la evidencia y qué no, con su grado declarado
- 🌎 Lectura desde Chile y América Latina
- 🛠️ Taller, ejercicios con solución y rúbrica
- 📗 Fuentes con citas en el texto, cotejadas contra Crossref y Open Library
  ([resultado](sources/verificacion.json)). El cotejo comprueba que la obra existe; no sustituye leerla

## 🚀 Laboratorios

16 laboratorios deterministas con datos sintéticos, con guía en [labs/](labs/) y notebook en [notebooks/](notebooks/).

```bash
uv sync
```

```bash
uv run python labs/python/run.py all
```

## 📄 Licencias

| Material | Licencia o tratamiento |
|---|---|
| Código, scripts, tests, configuración, celdas de código y bloques de código de las clases | [MIT](LICENSE) |
| Clases, ejercicios, soluciones, malla, diagramas y demás contenido pedagógico original | [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) |
| Datos | [DATA_LICENSES.md](DATA_LICENSES.md) |
| Libros, papers, bases de datos y demás material de terceros | Conservan sus derechos: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |
| Teorías, hechos, fórmulas y métodos | No se reivindican como propiedad exclusiva |

Historial: [docs/LICENSING_HISTORY.md](docs/LICENSING_HISTORY.md).
