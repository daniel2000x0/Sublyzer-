from __future__ import annotations

import logging
from typing import Any, Callable

from app.player.base import PlaybackBackend

logger = logging.getLogger(__name__)


class MpvBackend(PlaybackBackend):
    """Adaptador delgado sobre python-mpv/libmpv.

    Mantiene la dependencia de mpv aislada del UI.
    """

    def __init__(self, wid: int | None = None) -> None:
        self._mpv = self._create_mpv(wid=wid)

    def _create_mpv(self, wid: int | None = None) -> Any:
        try:
            import mpv  # type: ignore
        except Exception as exc:  # pragma: no cover - depende del entorno
            raise RuntimeError(
                "No se pudo importar python-mpv. Instala la dependencia 'python-mpv' y libmpv."
            ) from exc

        options: dict[str, Any] = {
            "osc": False,
            "terminal": False,
            "keep_open": "yes",
            "idle": "yes",
        }
        if wid is not None:
            options["wid"] = str(wid)
        player = mpv.MPV(**options)
        return player

    @property
    def mpv(self) -> Any:
        return self._mpv

    def observe_property(self, name: str, handler: Callable[[Any], None]) -> None:
        # python-mpv llama al handler con (name, value) o (value) según versión; normalizamos.
        def _cb(*args: Any) -> None:
            value = args[-1] if args else None
            try:
                handler(value)
            except Exception:
                logger.exception("Error en observer de mpv para propiedad %s", name)

        self._mpv.observe_property(name, _cb)

    def load(self, path: str) -> None:
        self._mpv.play(path)

    def play(self) -> None:
        self._mpv.pause = False

    def pause(self) -> None:
        self._mpv.pause = True

    def toggle_pause(self) -> None:
        self._mpv.pause = not bool(self._mpv.pause)

    def seek(self, seconds: float, reference: str = "absolute") -> None:
        self._mpv.seek(seconds, reference=reference)

    def set_volume(self, volume: int) -> None:
        self._mpv.volume = max(0, min(150, int(volume)))

    def stop(self) -> None:
        self._mpv.command("stop")

    def shutdown(self) -> None:
        try:
            self._mpv.terminate()
        except Exception:
            logger.exception("Error al cerrar mpv")
