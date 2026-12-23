from __future__ import annotations

from pathlib import Path


def test_project_structure_exists() -> None:
    expected = [
        Path('main.py'),
        Path('pyproject.toml'),
        Path('README.md'),
        Path('app/main.py'),
        Path('app/ui/main_window.py'),
        Path('app/player/mpv_backend.py'),
    ]
    missing = [str(p) for p in expected if not p.exists()]
    assert not missing, f"Faltan archivos: {missing}"
