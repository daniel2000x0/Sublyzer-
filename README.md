# Reproductor de Video IA para Linux

Aplicación de escritorio nativa (Linux/Ubuntu) para reproducir video, detectar subtítulos faltantes, generar subtítulos automáticamente con `faster-whisper` (CPU/INT8) y traducirlos opcionalmente con Argos Translate.

## Estado

Fase 1 en progreso: estructura base + integración inicial de reproductor con mpv/libmpv y UI PySide6.

## Requisitos (objetivo Ubuntu/Debian)

- Python 3.12+
- FFmpeg
- mpv / libmpv

Ejemplo (Ubuntu/Debian):

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip ffmpeg mpv libmpv2 libmpv-dev
```

> No ejecutes instalación de paquetes del sistema automáticamente desde scripts del proyecto; instala dependencias manualmente.

## Ejecución (desarrollo)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
python main.py
```

## Pruebas

```bash
pytest
```

## Notas

- Procesamiento de IA local (sin subir medios).
- Los modelos de Whisper y paquetes de traducción se descargarán solo con confirmación del usuario (cuando esas fases estén implementadas).
- Hardware objetivo: CPU Intel i7-8700T, 16 GB RAM, sin GPU NVIDIA dedicada.
