---
name: linux-video-player-architecture
description: "Trigger: PySide6 desktop app structure, mpv/faster-whisper integration boundaries, dependency injection, background workers. Use when designing or refactoring the Linux AI video player architecture."
license: MIT
metadata:
  author: project
  version: "1.0"
---

## When to Use

Use this skill when creating or changing modules, wiring services, adding UI features, or integrating playback/transcription/persistence in this project.

## Architecture Rules

- Keep strict boundaries: `ui/` (Qt widgets only), `playback/` (mpv/libmpv), `transcription/` (FFmpeg + faster-whisper), `storage/` (SQLite), `domain/` (models/use-cases), `services/` (orchestration).
- GUI code never calls FFmpeg, whisper, or SQLite directly on the UI thread. Route through services/workers.
- Use dependency injection at composition root (`main.py` / app bootstrap). Pass interfaces/protocols, not concrete singletons, into widgets.
- Domain models are plain Python dataclasses/Pydantic-free unless justified; no Qt imports in domain/storage logic.
- All long-running work (probe media, extract audio, transcribe, write DB) runs in `QThread`/`QObject` workers or a controlled thread pool exposed via signals.
- Emit typed signals for progress, completion, error (`str`/structured error object), and cancellation state.

## Suggested Layout

```text
src/video_player/
  app.py                # bootstrap, DI wiring
  main.py               # entrypoint
  domain/               # entities, value objects, ports
  services/             # use-cases/orchestration
  playback/             # mpv adapter
  transcription/        # ffmpeg + faster-whisper adapters
  storage/              # sqlite repositories, migrations
  ui/                   # windows, widgets, view-model adapters
  workers/              # QObject workers/tasks
tests/
```

## Concurrency & UI Responsiveness

- One worker = one job; cancel via cooperative flag checked between chunks/segments.
- Never block the Qt event loop (`wait()`, long loops, subprocess.run without timeout on UI thread).
- Marshal UI updates only through queued Qt signals/slots.
- Keep mpv rendering embedded via widget handle; isolate mpv callbacks from direct widget mutation.

## Error Handling

- Normalize external failures (FFmpeg exit code, missing codec, mpv load failure, model download/load failure, DB lock) into domain/service errors.
- Log technical detail; show user-safe messages in UI.
- Ensure temp audio files are cleaned in `finally` blocks.

## Decision Checklist

- New feature: which layer owns it? If unclear, define a port in `domain/` and implement adapter.
- Needs background work: define request/response DTO + worker + signals.
- Needs persistence: add repository method + migration; no SQL in widgets.
- Needs config: centralize in settings object, injectable and testable.
