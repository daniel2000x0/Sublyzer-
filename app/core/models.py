from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class PlaybackState:
    media_path: str | None = None
    duration: float = 0.0
    position: float = 0.0
    paused: bool = True
    volume: int = 100
