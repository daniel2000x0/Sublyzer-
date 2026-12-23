from __future__ import annotations

from dataclasses import dataclass


class DependencyError(RuntimeError):
    pass


@dataclass(slots=True)
class DependencyStatus:
    ffmpeg: bool
    ffprobe: bool
    mpv: bool
    libmpv: bool

    @property
    def missing(self) -> list[str]:
        missing: list[str] = []
        if not self.ffmpeg:
            missing.append("ffmpeg")
        if not self.ffprobe:
            missing.append("ffprobe")
        if not self.mpv and not self.libmpv:
            missing.append("mpv/libmpv")
        return missing
