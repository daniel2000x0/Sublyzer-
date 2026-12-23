---
name: faster-whisper-subtitles
description: "Trigger: faster-whisper transcription, CTranslate2 CPU/INT8 config, Silero VAD, timestamps, SRT/VTT/ASS subtitle generation. Use when implementing or debugging AI subtitle generation."
license: MIT
metadata:
  author: project
  version: "1.0"
---

## When to Use

Use when adding or changing speech-to-text, model selection, VAD filtering, subtitle timing, or subtitle export.

## Target Constraints

- CPU-only by default (Intel i7-8700T class, 16 GB RAM, no NVIDIA assumed).
- Prefer `faster-whisper` with CTranslate2 `compute_type="int8"` (or `int8_float16` only when justified). Default `device="cpu"`.
- Models: expose `small`/`medium` as user choices; default to `small` for this hardware. Document RAM/speed tradeoff.

## Transcription Pipeline

1. Validate input media path and readability.
2. Extract/normalize audio with FFmpeg to 16 kHz mono PCM WAV (temporary file). Example: `ffmpeg -y -i <input> -ac 1 -ar 16000 -vn -c:a pcm_s16le <tmp.wav>`.
3. Run faster-whisper with explicit settings:
   - `vad_filter=True` (Silero VAD) for noisy/silent segments.
   - `beam_size` modest (1-5); start at 1 for speed on CPU.
   - `word_timestamps=False` unless word-level needed (costs more).
   - capture language (auto-detect or user-selected).
4. Stream segments; emit progress (segment end / audio duration).
5. Generate subtitles from segments; never guess timestamps.
6. Clean temp files on success/failure.

## Timestamp & Subtitle Rules

- Use segment `start`/`end` seconds from Whisper; do not drift-correct unless explicitly requested.
- SRT format: `HH:MM:SS,mmm` (comma). VTT: `HH:MM:SS.mmm` (dot). ASS: `H:MM:SS.cc`.
- Ensure monotonic, non-overlapping cues; clamp end >= start + minimum duration (e.g. 200 ms).
- Preserve UTF-8 text; normalize newlines; avoid empty cues.
- Use `pysubs2` for writing SRT/VTT/ASS when practical; verify round-trip in tests.

## Performance

- Run transcription off the UI thread; support cancellation between segments.
- Avoid loading model per request; cache/reuse loaded model per (model_name, compute_type, device).
- Log model/device/compute_type and transcription duration.

## Error Cases

- Missing FFmpeg/model file/download failure -> actionable error.
- Unsupported/corrupt media -> surface FFmpeg stderr summary.
- OOM/CPU thrash risk -> recommend smaller model.
