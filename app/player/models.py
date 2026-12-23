from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MediaTrack:
    track_id: int
    kind: str
    title: str = ""
    lang: str = ""
    selected: bool = False
