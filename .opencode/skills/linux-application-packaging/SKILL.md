---
name: linux-application-packaging
description: "Trigger: Linux packaging/runtime for PySide6+mpv+FFmpeg app, Ubuntu/Debian/Mint/Fedora compatibility, dependency checks, release artifacts. Use when preparing builds or installation docs."
license: MIT
metadata:
  author: project
  version: "1.0"
---

## When to Use

Use when defining runtime dependencies, packaging, startup checks, or distro-specific instructions.

## Runtime Dependencies

- System: `ffmpeg`, `mpv`/libmpv, Qt/PySide6 platform deps, Python 3.12+.
- Python: PySide6, python-mpv (or equivalent), faster-whisper, ctranslate2, pysubs2, pytest (dev).
- CPU-only: do not require CUDA; document optional GPU acceleration as future/off by default.

## Packaging Guidance

- Prefer a Python package layout (`pyproject.toml`) with console/gui entry point.
- For Linux distribution, evaluate: pip + venv (dev), PyInstaller (bundle), Flatpak/AppImage (desktop distro) — choose based on libmpv/FFmpeg bundling complexity.
- Do not bundle secrets or model weights unless explicitly requested; prefer model download/cache on first use with user-visible location.
- Include desktop entry/icon metadata when building distributable.

## Compatibility Checks

- On startup, check for `ffmpeg` and libmpv availability; show actionable install hints per distro family.
- Verify Wayland/X11 behavior for embedded mpv; document known limitations.
- Keep paths XDG-friendly (`~/.config`, `~/.local/share`, `~/.cache`) for config/models/temp.

## Distro Notes

- Debian/Ubuntu/Mint: `apt` packages for ffmpeg/mpv/libmpv dev/runtime as needed.
- Fedora: `dnf` equivalents; note RPM Fusion may be needed for codecs on some setups.
- Do not run install commands automatically; provide commands for the user to run.
