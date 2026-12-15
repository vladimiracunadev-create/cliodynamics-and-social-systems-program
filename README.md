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
pasan la verificación. Ahora mismo: **0 de 16 bloques · 0 de 120 clases publicadas.**

| # | Bloque | Clases | Estado |
|---|---|---:|---|
| B01 | [Fundamentos y epistemología](curriculum/B01-fundamentos-y-epistemologia/README.md) | 7 | 🚧 en desarrollo |
| B02 | [Fuentes, historia y datos](curriculum/B02-fuentes-historia-y-datos/README.md) | 7 | 🚧 en desarrollo |
| B03 | [Matemáticas para sistemas sociales](curriculum/B03-matematicas-para-sistemas-sociales/README.md) | 8 | 🚧 en desarrollo |
| B04 | [Estadística y causalidad](curriculum/B04-estadistica-y-causalidad/README.md) | 10 | 🚧 en desarrollo |
| B05 | [Demografía y condiciones materiales](curriculum/B05-demografia-y-condiciones-materiales/README.md) | 6 | 🚧 en desarrollo |
| B06 | [Economía histórica y fragilidad fiscal](curriculum/B06-economia-historica-y-fragilidad-fiscal/README.md) | 7 | 🚧 en desarrollo |
| B07 | [Instituciones, cohesión y poder](curriculum/B07-instituciones-cohesion-y-poder/README.md) | 6 | 🚧 en desarrollo |
| B08 | [Teoría estructural-demográfica](curriculum/B08-teoria-estructural-demografica/README.md) | 9 | 🚧 en desarrollo |
| B09 | [Dinámica de sistemas y simulación](curriculum/B09-dinamica-de-sistemas-y-simulacion/README.md) | 9 | 🚧 en desarrollo |
| B10 | [Agentes, redes e inteligencia artificial](curriculum/B10-agentes-redes-e-inteligencia-artificial/README.md) | 8 | 🚧 en desarrollo |
| B11 | [Historia comparada, América Latina y Chile](curriculum/B11-historia-comparada-america-latina-y-chile/README.md) | 11 | 🚧 en desarrollo |
| B12 | [Investigación y proyecto integrador](curriculum/B12-investigacion-y-proyecto-integrador/README.md) | 6 | 🚧 en desarrollo |
| B13 | [Evolución cultural y selección multinivel](curriculum/B13-evolucion-cultural-y-seleccion-multinivel/README.md) | 7 | 🚧 en desarrollo |
| B14 | [Guerra, revolución y colapso](curriculum/B14-guerra-revolucion-y-colapso/README.md) | 8 | 🚧 en desarrollo |
| B15 | [Clima, ecología y energía](curriculum/B15-clima-ecologia-y-energia/README.md) | 6 | 🚧 en desarrollo |
| B16 | [Replicaciones y controversias](curriculum/B16-replicaciones-y-controversias/README.md) | 5 | 🚧 en desarrollo |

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
