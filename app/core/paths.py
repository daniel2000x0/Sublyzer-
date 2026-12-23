from __future__ import annotations

from pathlib import Path

APP_NAME = "linux-ai-video-player"
APP_DISPLAY_NAME = "Reproductor de Video IA"
SUPPORTED_VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov", ".webm", ".m4v"}


def user_config_dir() -> Path:
    return Path.home() / ".config" / APP_NAME


def user_data_dir() -> Path:
    return Path.home() / ".local" / "share" / APP_NAME


def user_cache_dir() -> Path:
    return Path.home() / ".cache" / APP_NAME


def ensure_app_dirs() -> None:
    for path in (user_config_dir(), user_data_dir(), user_cache_dir()):
        path.mkdir(parents=True, exist_ok=True)
