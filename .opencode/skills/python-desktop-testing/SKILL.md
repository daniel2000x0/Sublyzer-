---
name: python-desktop-testing
description: "Trigger: pytest for PySide6 apps, QThread/worker tests, mocking FFmpeg/mpv/faster-whisper/SQLite, integration tests. Use when writing or reviewing tests for this desktop project."
license: MIT
metadata:
  author: project
  version: "1.0"
---

## When to Use

Use when adding tests, debugging flaky GUI/worker tests, or defining test strategy.

## Rules

- Use `pytest`; organize `tests/unit`, `tests/integration`, `tests/ui` as needed.
- Test behavior/state transitions, not implementation trivia.
- Mock external boundaries: subprocess (FFmpeg), mpv, faster-whisper model/segments, filesystem where appropriate, network/model download.
- Use real SQLite in temp DB (`tmp_path`) for repository tests; no production DB.
- Keep GUI tests minimal and deterministic; prefer service/worker unit tests over end-to-end GUI tests.

## Patterns

- **Workers/QThread**: test worker logic directly (call method / signal emission via `qtbot.waitSignal`) before testing full thread wiring.
- **Qt signals**: use `pytest-qt`'s `qtbot` to assert emitted signals, args, and timeouts.
- **FFmpeg adapter**: assert command args include required flags; test nonzero exit/stderr/timeout.
- **Transcription**: fake Whisper segments (objects with `start/end/text`) to test SRT/VTT generation and ordering.
- **Playback**: fake backend implementing interface; assert UI/service reacts to position/end/error events.

## Integration Tests

- Mark slow/external as `@pytest.mark.integration`; skip when deps missing (`shutil.which("ffmpeg")`).
- Never require GPU; default CI/local path must be CPU-only.
- For media fixtures, generate tiny files during test setup when possible.

## Quality Gates

- Add regression test for every bug fix.
- Cover cancellation, cleanup of temp files, and error propagation.
- Avoid sleeps; use `qtbot.waitUntil`/signal waits with tight timeouts.
