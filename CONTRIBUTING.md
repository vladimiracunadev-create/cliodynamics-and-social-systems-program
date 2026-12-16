# Cómo contribuir

[← README principal](README.md)

## Qué ayuda más

1. **Errores históricos o factuales.** Indica clase, frase y la fuente que lo corrige.
2. **Referencias mal atribuidas.** Que una obra exista no garantiza que diga lo que se le atribuye.
3. **Voces y literatura que faltan**, en especial latinoamericanas e indígenas.
4. **Objeciones de fondo** a cómo se presenta una teoría o una controversia.
5. **Errores en código, ejercicios o soluciones.**

## Cómo

- Algo puntual: abre un issue con el ID de la clase (por ejemplo, C118).
- Un cambio: abre un pull request pequeño, sobre un solo tema, y explica por qué.

Antes de enviar:

```bash
uv run python -m unittest discover -s tests -v
```

```bash
uv run python scripts/check_class.py
```

## Criterios

- No se aceptan obras, citas ni cifras que no se puedan verificar.
- Los datos inventados para enseñar se rotulan como ficticios o sintéticos.
- El código se aporta bajo MIT y el contenido pedagógico bajo CC BY-NC-SA 4.0. Ver [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
