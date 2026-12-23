from __future__ import annotations

import shutil
from ctypes.util import find_library

from app.core.dependencies import DependencyStatus


def check_dependencies() -> DependencyStatus:
    mpv_bin = shutil.which("mpv") is not None
    libmpv = find_library("mpv") is not None
    return DependencyStatus(
        ffmpeg=shutil.which("ffmpeg") is not None,
        ffprobe=shutil.which("ffprobe") is not None,
        mpv=mpv_bin,
        libmpv=libmpv,
    )


def format_missing_dependencies(status: DependencyStatus) -> str:
    if not status.missing:
        return ""
    hints = [
        "Dependencias faltantes: " + ", ".join(status.missing),
        "Ubuntu/Debian: sudo apt install -y ffmpeg mpv libmpv2 libmpv-dev",
        "Fedora: sudo dnf install -y ffmpeg mpv mpv-libs mpv-devel",
    ]
    return "\n".join(hints)
