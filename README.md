<div align="center">

# 🏛️ Programa de Cliodinámica y Sistemas Sociales

![Portada del programa: 16 bloques y 120 clases](assets/diagramas/portada.svg)

## **120 clases · 16 bloques · 16 laboratorios · de la fuente histórica al modelo auditable**

**Un programa abierto en español para estudiar cómo cambian, se sostienen y se rompen las sociedades
en la larga duración, con historia, matemática, estadística, simulación y crítica de la evidencia.**

[![CI](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program/actions/workflows/ci.yml)

[![Clases](https://img.shields.io/badge/clases-120%20·%2016%20bloques-7c5cff?style=for-the-badge)](curriculum/INDEX.md)
[![Laboratorios](https://img.shields.io/badge/laboratorios-16%20·%20Python-e67e22?style=for-the-badge)](labs/)
[![Evidencia](https://img.shields.io/badge/evidencia-declarada%20por%20clase-2e8b57?style=for-the-badge)](docs/ESTANDARES_DE_EVIDENCIA.md)
[![Licencias](https://img.shields.io/badge/licencias-MIT%20%2B%20CC%20BY--NC--SA%204.0-3fb950?style=for-the-badge)](#-licencias)

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Jupyter](https://img.shields.io/badge/Jupyter-16%20notebooks-F37626?style=flat-square&logo=jupyter&logoColor=white)](notebooks/)
[![Chile y América Latina](https://img.shields.io/badge/mirada-Chile%20y%20América%20Latina-c9382c?style=flat-square)](curriculum/INDEX.md)

[📋 Malla](curriculum/INDEX.md) ·
[🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) ·
[🎓 Guía del estudiante](docs/GUIA_DEL_ESTUDIANTE.md) ·
[🧑‍🏫 Guía del formador](docs/GUIA_DEL_FORMADOR.md) ·
[📐 Metodología](docs/METODOLOGIA.md) ·
[📖 Glosario](docs/GLOSARIO.md) ·
[📚 Fuentes](docs/FUENTES.md) ·
[❓ Preguntas frecuentes](docs/PREGUNTAS_FRECUENTES.md) ·
[🗺️ Roadmap](ROADMAP.md) ·
[🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> **Formación, no oráculo.** Este programa no predice crisis, no otorga certificación y no ha pasado
> por revisión experta ni por pares. El material fue elaborado con asistencia de IA: contrasta las
> fuentes antes de citarlo en un trabajo propio.

## 🎯 Qué es esto

La **cliodinámica** intenta escribir explicaciones históricas con suficiente precisión como para que
los datos puedan contradecirlas. Es un campo fértil y discutido: tiene resultados interesantes,
errores famosos y críticos con muy buenos argumentos.

Este programa enseña las tres cosas. Parte de qué significa explicar el pasado, sigue por fuentes,
matemática y estadística, atraviesa demografía, economía e instituciones, llega a la teoría
estructural-demográfica, la simulación y la IA, compara regiones del mundo con atención a Chile y
América Latina, y termina auditando resultados famosos del propio campo.

## 🧭 Empieza aquí

| Si tú… | Empieza por |
|---|---|
| Vienes de historia o ciencias sociales | [B01 · Fundamentos](curriculum/B01-fundamentos-y-epistemologia/README.md), luego [B02](curriculum/B02-fuentes-historia-y-datos/README.md) |
| Vienes de ingeniería o ciencia de datos | [B02 · Fuentes](curriculum/B02-fuentes-historia-y-datos/README.md), luego [B08](curriculum/B08-teoria-estructural-demografica/README.md) |
| Quieres ver enseguida de qué va | [B16 · Replicaciones y controversias](curriculum/B16-replicaciones-y-controversias/README.md) |
| Quieres tocar código | [Laboratorios](labs/) |
| Vas a enseñarlo | [Guía del formador](docs/GUIA_DEL_FORMADOR.md) |

## ✅ Estado verificable

El programa se está publicando bloque a bloque. **Hoy: 1 de 16 bloques y 5 de 120 clases.**

| Superficie | Estado |
|---|---|
| 📚 Clases | 5 de 120 publicadas; el resto en desarrollo |
| 🗺️ Diagramas | 2 SVG por clase publicada, 16 mapas de bloque y portada |
| 🧪 Laboratorios | 16 de 16, deterministas, ejecutados en CI |
| 📓 Notebooks | 16 de 16 |
| 🧭 Explicación pedagógica de bloques | 16 de 16 |
| 📗 Bibliografía | cotejada contra Crossref, Open Library o catálogo ([registro](sources/verificacion.json)) |
| 👩‍🔬 Revisión experta | ⚪ no realizada |

## 🌟 Qué lo hace distinto

- **Cada clase declara qué tan sólida es su evidencia**, y dedica una sección a lo que no se puede concluir.
- **Cada bloque trabaja sobre un caso**, de la crisis del siglo XVII al salitre chileno.
- **Los ejemplos se calculan**: hay números, pasos y código que se ejecuta.
- **Las teorías rivales aparecen en su versión fuerte.** Incluida la crítica a la cliodinámica.
- **Chile y América Latina no son un apéndice**: cada clase tiene su lectura desde aquí.
- **Termina auditándose a sí mismo**: un bloque entero sobre resultados famosos que fueron cuestionados.

## 🧠 Contrato pedagógico

Todas las clases siguen la misma anatomía, para que sepas siempre dónde está cada cosa.

| Momento | Sección | Qué obtienes |
|---|---|---|
| Antes | 🎯 Propósito · 📋 Resultados · 🧭 Agenda | Para qué sirve la clase y cuánto toma |
| Entrar | 🏛️ Caso de apertura · 🧩 Conceptos clave | Un problema concreto y el vocabulario mínimo |
| Entender | 📖 Desarrollo · 🧮 Ejemplo trabajado | La teoría y su aplicación paso a paso, con diagrama |
| Hacer | 💻 Práctica en código · 🛠️ Taller y ejercicios | Código ejecutable y cinco ejercicios con solución |
| Criticar | ⚖️ Qué sostiene la evidencia · 🌎 Desde Chile y América Latina · ⚠️ Errores frecuentes | Los límites y el contexto |
| Cerrar | ✅ Autoevaluación y rúbrica · 📗 Lecturas y fuentes | Cómo saber si aprendiste y por dónde seguir |

## 🗺️ El recorrido en 6 etapas

```mermaid
flowchart LR
    A["🟢 A · Preguntar<br/>B01 · B02"] --> B["🔵 B · Medir<br/>B03 · B04"]
    B --> C["🟣 C · Explicar<br/>B05 · B06 · B07 · B08"]
    C --> D["🟠 D · Simular<br/>B09 · B10"]
    D --> E["🔴 E · Comparar<br/>B11 · B13 · B14 · B15"]
    E --> F["🟤 F · Investigar<br/>B12 · B16"]
```

| Etapa | Bloques | Competencia que construye |
|---|---|---|
| 🟢 **A · Preguntar** | B01–B02 | formular una hipótesis histórica y producir su evidencia |
| 🔵 **B · Medir** | B03–B04 | calcular e inferir sin exceder los datos |
| 🟣 **C · Explicar** | B05–B08 | usar demografía, economía e instituciones como mecanismos |
| 🟠 **D · Simular** | B09–B10 | construir modelos dinámicos y computacionales auditables |
| 🔴 **E · Comparar** | B11, B13–B15 | poner a prueba explicaciones entre regiones, épocas y ambientes |
| 🟤 **F · Investigar** | B12, B16 | hacer una investigación propia y arbitrar las ajenas |

## 🗂️ Los 16 bloques

Cada bloque tiene su propio README: de qué trata, caso, resultados, clases, riesgos y producto de cierre.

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
| B16 | [Replicaciones y controversias](curriculum/B16-replicaciones-y-controversias/README.md) | 5 | ✅ publicado |

➡️ **[Ver la malla completa con las 120 clases](curriculum/INDEX.md)**

## 🔬 Evidencia declarada, clase por clase

| Etiqueta | Significa |
|---|---|
| `ROBUSTA` | Resultado replicado por equipos y métodos distintos |
| `MODERADA` | Evidencia razonable, con alcance o mecanismo abiertos |
| `DEBATIDA` | Especialistas competentes sostienen conclusiones incompatibles |
| `EXPLORATORIA` | Propuesta sugerente con poca contrastación |
| `METODO` | Técnica formal establecida; lo discutible es su aplicación |

Criterios completos en [Estándares de evidencia](docs/ESTANDARES_DE_EVIDENCIA.md).

## 🧪 Práctica, laboratorios y proyecto

| Formato | Dónde | Qué haces |
|---|---|---|
| 💻 Práctica de clase | dentro de cada clase | Ejecutas y modificas un programa corto, sin dependencias |
| 🛠️ Taller y ejercicios | dentro de cada clase | Resuelves antes de abrir la solución |
| 🧪 Laboratorios | [labs/](labs/) | Un experimento por bloque, con datos sintéticos |
| 📓 Notebooks | [notebooks/](notebooks/) | Lo mismo, en Jupyter |
| 📊 R | [labs/r/](labs/r/laboratorios.R) | Versión en R base de prácticas seleccionadas |
| 🎓 Proyecto final | [Capstone](projects/CAPSTONE.md) | Una investigación completa y su defensa |

## 🏆 Cómo se evalúa

Cada clase publica su rúbrica antes del trabajo. Un bloque se da por cerrado con su **producto**
(está al final del README de cada bloque) y el programa, con el [capstone](projects/CAPSTONE.md).
Un resultado nulo bien documentado vale lo mismo que uno llamativo.

## 🚀 Inicio rápido

Para leer no necesitas instalar nada: entra a la [malla](curriculum/INDEX.md). Para ejecutar los laboratorios:

```bash
git clone https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program.git
```

```bash
cd cliodynamics-and-social-systems-program
```

```bash
uv sync
```

```bash
uv run python labs/python/run.py all
```

Sin `uv`, en Chromebook, Windows o macOS: [INSTALL.md](INSTALL.md).

## 👩‍🏫 Para instructores

| Formato | Duración orientativa | Qué cubre |
|---|---|---|
| 🎯 Sesión única | 150 min | Una clase con su ejemplo y su taller |
| 📦 Curso corto | 6–10 semanas | Un bloque completo con su laboratorio |
| 🎓 Semestre | 16 semanas | Una ruta por perfil |
| 🏛️ Programa completo | ~540 horas | Las 120 clases con práctica y capstone |

Detalles en la [Guía del formador](docs/GUIA_DEL_FORMADOR.md).

## 📚 Sobre qué está construido

| Obra | Qué aporta |
|---|---|
| Ibn Jaldún (1377). *Muqaddima* | El antecedente mayor: solidaridad de grupo y ciclo dinástico |
| Goldstone, J. (1991). *Revolution and Rebellion in the Early Modern World* | La formulación estructural-demográfica |
| Turchin, P. (2003). *Historical Dynamics* | El programa matemático de la cliodinámica |
| Turchin, P. y Nefedov, S. (2009). *Secular Cycles* | Los ciclos seculares con casos |
| Tilly, C. (1990). *Coercion, Capital, and European States* | Guerra, recursos y formación estatal |
| Scheidel, W. (2017). *The Great Leveler* | Violencia, catástrofe y desigualdad |

Cada clase trae además sus propias lecturas, con qué leer primero. Ver [Fuentes](docs/FUENTES.md).

## 🎯 Qué es y qué no es este programa

<table>
<tr>
<td valign="top" width="50%">

### ✅ Lo que sí es

- 📚 un currículo **secuencial y completo** de 120 clases, de la fuente histórica a la investigación propia;
- 📐 un método donde **cada clase declara qué tan sólida es su evidencia** y qué no permite concluir;
- 🧪 práctica **verificable**: código en cada clase y 16 laboratorios deterministas que el CI ejecuta;
- 🇨🇱 historia comparada **leída desde Chile y América Latina**, no con ellos como apéndice;
- 🌐 material **abierto, en español y offline-friendly**, con los críticos del campo adentro.

</td>
<td valign="top" width="50%">

### ❌ Lo que no es

- 🚫 un sistema de alerta ni de predicción de crisis, golpes o guerras;
- 🚫 asesoría financiera, política ni de seguridad;
- 🚫 una fuente de conclusiones sobre países reales a partir de simulaciones: los datos de laboratorio son **sintéticos**;
- 🚫 una herramienta para perfilar personas, comunidades o pueblos;
- 🚫 un título, un diploma, una certificación ni material con revisión por pares.

</td>
</tr>
</table>

## ⚖️ Límites honestos

- Los datos de laboratorio son **sintéticos**: ninguna salida dice algo sobre un país real.
- El cotejo bibliográfico comprueba que **la obra existe**, no que cada interpretación de ella sea la mejor.
- No hay revisión de historiadores, economistas ni demógrafos externos.
- El material tiene un punto de vista construido desde Chile y en español, con lo que eso ilumina y deja fuera.

## 💡 Idea fuerza

> Un modelo histórico no vale por lo bien que cuenta lo que pasó,
> sino por lo claro que dice qué habría tenido que pasar para que estuviera equivocado.

## 📁 Estructura

```text
curriculum/   malla, 16 bloques y sus clases
assets/       diagramas SVG
labs/         guías y código de los 16 laboratorios
notebooks/    16 notebooks
projects/     proyecto final
data/         panel sintético e instrucciones para datos externos
docs/         guías, metodología, glosario, fuentes, ética
sources/      registro del cotejo bibliográfico
scripts/      generadores y validadores
src/ tests/   modelos en Python y sus pruebas
```

## 🔁 Cómo se regenera

```bash
python3 scripts/generate_diagrams.py
```

```bash
python3 scripts/build_nav.py
```

```bash
python3 scripts/build_indexes.py
```

## ✅ Calidad y CI

Cada push a `main` corre en GitHub Actions: pruebas unitarias, validación de estructura y enlaces,
verificación de cada clase publicada (incluida la ejecución de su código) y los 16 laboratorios.
Ver [ci.yml](.github/workflows/ci.yml) y [Arquitectura](docs/ARQUITECTURA.md).

## 📖 Documentación

| Documento | Para qué |
|---|---|
| [Guía del estudiante](docs/GUIA_DEL_ESTUDIANTE.md) | Cómo estudiar una clase y llevar el ritmo |
| [Guía del formador](docs/GUIA_DEL_FORMADOR.md) | Cómo dictarlo |
| [Rutas de aprendizaje](docs/RUTAS_DE_APRENDIZAJE.md) | Qué leer según tu perfil |
| [Metodología](docs/METODOLOGIA.md) | Cómo está construido el programa |
| [Estándares de evidencia](docs/ESTANDARES_DE_EVIDENCIA.md) | Qué significa cada etiqueta |
| [Ética y uso responsable](docs/ETICA_Y_USO_RESPONSABLE.md) | Qué no se hace con este material |
| [Glosario](docs/GLOSARIO.md) · [Fuentes](docs/FUENTES.md) · [FAQ](docs/PREGUNTAS_FRECUENTES.md) | Consulta |
| [Arquitectura](docs/ARQUITECTURA.md) · [Instalación](INSTALL.md) | Parte técnica |
| [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) | Qué viene y qué cambió |
| [Contribuir](CONTRIBUTING.md) · [Soporte](SUPPORT.md) · [Seguridad](SECURITY.md) · [Conducta](CODE_OF_CONDUCT.md) | Comunidad |

## 🔍 Programas hermanos

- [🧮 Matemática computacional](https://github.com/vladimiracunadev-create/computational-mathematics-program), para profundizar en B03 y B09
- [🎓 Ciencia de datos con Python](https://github.com/vladimiracunadev-create/python-data-science-program), para B04 y B10
- [🧠 Evolución de la inteligencia artificial](https://github.com/vladimiracunadev-create/artificial-intelligence-evolution-program), para B10
- [🏦 Finanzas y banca](https://github.com/vladimiracunadev-create/finance-and-banking-evolution-program), para B06
- [🧭 Ecosistema de aprendizaje permanente](https://github.com/vladimiracunadev-create/lifelong-learning-ecosystem), el mapa de todos los programas

## 🤝 Contribuir

Correcciones históricas, fuentes mejores y objeciones bien argumentadas son lo más valioso. Lee [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 Licencias

| Material | Licencia o tratamiento |
|---|---|
| Código, scripts, tests, configuración, celdas y bloques de código | [MIT](LICENSE) |
| Clases, ejercicios, soluciones, malla, diagramas y contenido pedagógico original | [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) |
| Datos | [DATA_LICENSES.md](DATA_LICENSES.md) |
| Libros, papers, bases de datos y material de terceros | Conservan sus derechos: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |
| Teorías, hechos, fórmulas y métodos | No se reivindican como propiedad exclusiva |

Alcance completo en la [auditoría de licencias](LICENSING_AUDIT.md) y el [historial](docs/LICENSING_HISTORY.md).

---

<div align="center">

**Pregunta · mide · modela · contrasta · corrige**

[⬆️ Empezar por el bloque 01](curriculum/B01-fundamentos-y-epistemologia/README.md) · [🧭 ¿No sabes por dónde entrar?](docs/RUTAS_DE_APRENDIZAJE.md)

**[Malla](curriculum/INDEX.md)** · **[Rutas](docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](docs/GLOSARIO.md)** · **[Fuentes](docs/FUENTES.md)** ·
**[Roadmap](ROADMAP.md)** · **[Cambios](CHANGELOG.md)** ·
**[Contribuir](CONTRIBUTING.md)** · **[Seguridad](SECURITY.md)** ·
**[Soporte](SUPPORT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/cliodynamics-and-social-systems-program?style=social)](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/cliodynamics-and-social-systems-program?style=social)](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🏛️ y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
