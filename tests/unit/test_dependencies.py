from __future__ import annotations

from app.core.dependency_check import format_missing_dependencies
from app.core.dependencies import DependencyStatus


def test_dependency_status_missing_reports_expected_names() -> None:
    status = DependencyStatus(ffmpeg=False, ffprobe=False, mpv=False, libmpv=False)
    assert status.missing == ["ffmpeg", "ffprobe", "mpv/libmpv"]


def test_format_missing_dependencies_empty_when_ok() -> None:
    status = DependencyStatus(ffmpeg=True, ffprobe=True, mpv=True, libmpv=True)
    assert format_missing_dependencies(status) == ""
