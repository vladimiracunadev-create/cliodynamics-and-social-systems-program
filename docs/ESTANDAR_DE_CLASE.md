# Estándar `clase-profunda`

Cada clase es un documento autosuficiente en español de **5.000 palabras o más** (sin contar bloques de código). `scripts/check_class.py` verifica lo verificable.

## Estructura obligatoria, en este orden

Cabecera:

```markdown
# C045 · Sobreproducción de élites

> **Bloque:** [B08 · Teoría estructural-demográfica](README.md) · **Nivel:** Avanzado · **Duración:** 150 min + 120 min de práctica
> **Estado de la evidencia:** `DEBATIDA` — una frase que justifica la etiqueta.

![Mapa de la clase C045](../../assets/diagramas/clases/C045.svg)
```

Etiquetas de evidencia: `ROBUSTA`, `MODERADA`, `DEBATIDA`, `EXPLORATORIA`, `METODO` (técnica formal establecida).

Secciones `##` (títulos exactos) con extensión orientativa:

1. `## 🎯 Propósito` (250) — qué decisión de investigación habilita.
2. `## 📋 Resultados de aprendizaje` (150) — 5 a 7, observables; prerrequisitos.
3. `## 🧭 Agenda` (120) — tabla de tiempos.
4. `## 🏛️ Caso de apertura` (450) — conectado con el caso conductor del bloque (`manifest.json`).
5. `## 🧩 Conceptos clave` (450) — 4 a 6, con definición operacional y contraejemplo.
6. `## 📖 Desarrollo` (1.500) — 4 a 6 subsecciones `###`: origen intelectual, mecanismo, medición, variantes, frontera. Al menos un diagrama ```` ```mermaid ````.
7. `## 🧮 Ejemplo trabajado` (500) — comienza con `![Ejemplo trabajado de C045](../../assets/diagramas/clases/C045-ejemplo.svg)` y sigue paso a paso, con números o con análisis documental. LaTeX con `$$` cuando haya fórmulas.
8. `## 💻 Práctica en código` (300 de prosa) — uno o más bloques ```` ```python ````, **solo biblioteca estándar**, autocontenidos, deterministas, < 5 s, con la salida explicada. En clases históricas, codificación o análisis de un mini-dataset rotulado como ficticio.
9. `## ⚖️ Qué sostiene la evidencia y qué no` (450)
10. `## 🌎 Desde Chile y América Latina` (300)
11. `## 🛠️ Taller y ejercicios` (450) — un taller y 5 ejercicios graduados, soluciones en `<details>`.
12. `## ⚠️ Errores frecuentes` (250)
13. `## ✅ Autoevaluación y rúbrica` (250) — preguntas y rúbrica ponderada en tabla.
14. `## 📗 Lecturas y fuentes` (300) — 6 a 12 obras reales, una por viñeta, en este formato exacto (el cotejo automático lo parsea; título en el idioma original):
    `- Goldstone, J. A. (1991). *Revolution and Rebellion in the Early Modern World*. University of California Press. — Qué aporta a esta clase, qué capítulo o parte leer primero y con qué pregunta en mente.`
    Las afirmaciones sustantivas del texto llevan su cita autor-año dentro del párrafo, por ejemplo (Goldstone, 1991), y toda obra citada en el texto figura aquí.
15. `## 🔗 Navegación` — enlaces a `README.md` del bloque y a `../INDEX.md`.

## Reglas de honestidad

- No inventar obras, autores, citas textuales, páginas, DOI ni URL. Ante la duda, no se cita. Se prefieren autor, año y título sin enlace; no se incluyen DOI salvo certeza.
- No inventar datos históricos. Cifras reales: aproximadas, atribuidas y con su incertidumbre. Cifras didácticas: rotuladas `ficticio` o `sintético`.
- No atribuir a un autor una ecuación simplificada para la clase; se rotula «modelo didáctico».
- Presentar las posiciones rivales en su versión más fuerte.
- Sin relleno: ningún párrafo se repite entre clases ni dentro de una clase.

## Especificación de los diagramas

Cada clase lleva dos SVG (mapa conceptual y ejemplo trabajado), generados desde un solo archivo. Por cada clase, `assets/diagramas/specs/C045.json`:

```json
{
  "pregunta": "¿Qué ocurre cuando crecen los aspirantes y no los cargos? (máx. 90 caracteres)",
  "conceptos": ["Máx. 28 caracteres", "Segundo", "Tercero", "Cuarto"],
  "mecanismo": ["Paso 1, máx. 48 caracteres", "Paso 2", "Paso 3", "Paso 4"],
  "evidencia": "Qué la sostiene (máx. 90 caracteres)",
  "limite": "Qué no permite concluir (máx. 90 caracteres)",
  "ejemplo": {
    "titulo": "Qué se resuelve en el ejemplo trabajado (máx. 90 caracteres)",
    "pasos": ["4 o 5 pasos del ejemplo, con sus cifras, máx. 110 caracteres cada uno"],
    "resultado": "Resultado e interpretación prudente (máx. 140 caracteres)"
  }
}
```

`scripts/generate_diagrams.py` lo convierte en `C045.svg` y `C045-ejemplo.svg`.
