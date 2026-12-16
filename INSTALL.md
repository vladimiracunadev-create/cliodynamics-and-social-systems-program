# Instalación

[← README principal](README.md)

Para **leer** el programa no hay que instalar nada. Esta guía es para ejecutar laboratorios y notebooks. Requiere Python 3.11 o superior.

## Con uv (recomendado)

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

Los gráficos quedan en `outputs/`. Para un solo laboratorio: `uv run python labs/python/run.py 8`.

## Con pip

```bash
python3 -m venv .venv
```

Activa el entorno: `source .venv/bin/activate` en Linux, macOS y Chromebook; `.venv\Scripts\activate` en Windows.

```bash
python -m pip install "numpy>=1.26,<3" "pandas>=2.1,<4" "matplotlib>=3.8,<4"
```

## Chromebook

Activa el entorno Linux en Configuración → Desarrolladores, abre la Terminal y sigue los pasos de arriba. No hace falta Docker ni GPU.

## Notebooks

```bash
uv sync --extra notebooks
```

```bash
uv run jupyter lab
```

Abre cualquier archivo de `notebooks/`. En Google Colab, clona primero el repositorio en la sesión.

## R

Desde la raíz del repositorio, con R instalado:

```bash
Rscript labs/r/laboratorios.R
```
