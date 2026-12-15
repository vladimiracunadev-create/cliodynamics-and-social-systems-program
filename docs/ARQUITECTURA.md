# Arquitectura modular

Diseño local-first y reproducible, sin servicios externos obligatorios.

![Diagrama de arquitectura](../diagrams/architecture.svg)

## Capas
1. **Currículo:** clases, índices de navegación y manifiesto con identificadores estables.
2. **Evidencia:** datos sintéticos originales separados de fuentes externas; registro de licencias, código de fuente, versión, raw y datos derivados.
3. **Modelo:** funciones matemáticas puras en src/cliodynamics/models.py. Índices educativos, no ecuaciones oficiales de la teoría estructural-demográfica.
4. **Experimentos:** un runner Python y 12 guías/notebooks consumen datos y funciones. Script R base cubre prácticas seleccionadas.
5. **Salidas:** gráficos PNG y métricas, almacenados en outputs/ ignorado por Git; no alertas automáticas ni datos personales.
6. **Calidad:** unittest, validación del currículo, regeneración determinista, CI, revisión de fuentes y casos límite.

## Flujo de actualización de evidencias reales
Adquirir bajo términos aplicables → almacenar raw + hash → validar esquema, unidad, claves y cobertura → transformar a panel derivado versionado → análisis descriptivo → validación temporal → revisión humana → informe. No mezclar con dataset sintético.

## Compatibilidad y extensiones
Python 3.11+, uv recomendado, R base opcional, Jupyter/Colab. El módulo matemático central usa biblioteca estándar. Extensiones posibles: conectores oficiales adicionales, parquet/SQLite, simulación ABM avanzada, visualización web y embeddings locales. Añadir sin romper IDs ni archivos existentes; requiere pruebas y nuevas versiones. No se implementa un backend web ni un agente autónomo en 0.1.0.
