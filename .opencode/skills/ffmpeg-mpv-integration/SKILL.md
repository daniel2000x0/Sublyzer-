---
name: ffmpeg-mpv-integration
description: "Trigger: FFmpeg audio extraction/probing, mpv/libmpv embedding, subtitle/audio track handling, playback architecture on Linux. Use when integrating media processing or playback."
license: MIT
metadata:
  author: project
  version: "1.0"
---

## When to Use

Use when implementing media probing, audio extraction, mpv playback, subtitle loading/selection, or audio track switching.

## FFmpeg Rules

- Use `ffmpeg`/`ffprobe` via `subprocess` with argument lists (never shell strings).
- Set explicit timeouts; capture stdout/stderr; check return code.
- Probe first (`ffprobe -v error -print_format json -show_streams -show_format`) to detect audio/subtitle streams and duration.
- For transcription audio extraction, prefer deterministic output: PCM WAV 16 kHz mono.
- Keep FFmpeg commands isolated in an adapter (e.g., `FfmpegAdapter`) with injectable executable path for tests.

## mpv / libmpv Rules

- Prefer `python-mpv`/libmpv embedding for playback control; keep mpv API behind a `PlaybackBackend` interface.
- Embed in PySide6 using the native window id (`wid`) as appropriate for the platform; handle lifecycle (create before load, shutdown cleanly).
- Do not call blocking mpv operations on the UI thread.
- Handle common properties/events: time-pos, duration, pause, track-list, sub-tracks, audio-tracks, end-file.
- Subtitle handling: support loading external `.srt/.vtt/.ass`; allow selecting subtitle/audio tracks; refresh track list after load.

## Linux Packaging/Runtime

- Document runtime deps: `mpv`/libmpv, `ffmpeg`. Detect missing binaries/libs at startup with clear diagnostics.
- Use X11/Wayland-safe embedding assumptions cautiously; test on Ubuntu/Debian/Mint/Fedora targets.

## Testing

- Mock subprocess for FFmpeg adapter tests (command, args, timeout, error path).
- Mock mpv backend for UI/service tests; do not require real media device in CI.
- Use tiny generated fixtures for integration tests when ffmpeg is available; skip otherwise.
