---
name: ffmpeg-video-command-recipes
description: "Trigger: FFmpeg command recipes for cut/convert/compress/extract audio/subtitles/thumbnails in this Linux video player project. Use when generating or validating media commands, especially for audio extraction and subtitle workflows."
license: MIT
metadata:
  author: project (adapted from sundial-org/awesome-openclaw-skills ffmpeg-video-editor)
  version: "1.0"
---

## When to Use

Use this skill when you need concrete FFmpeg command patterns for media probing, audio extraction, format conversion, trimming, thumbnails, or subtitle burn-in while working on this project.

Project context: native Linux desktop video player (PySide6 + mpv + faster-whisper). Prefer commands that are deterministic, scriptable, and safe to run via subprocess argument lists.

## Project-Specific Rules

- Run FFmpeg/ffprobe with argument lists (no shell interpolation).
- Always set timeouts and check exit codes in code.
- For transcription input, normalize audio to 16 kHz mono PCM WAV:
  ```bash
  ffmpeg -y -hide_banner -i "INPUT" -vn -ac 1 -ar 16000 -c:a pcm_s16le "audio_16k_mono.wav"
  ```
- Probe before processing:
  ```bash
  ffprobe -v error -print_format json -show_format -show_streams "INPUT"
  ```
- Prefer `-c copy` only when stream compatibility is confirmed; re-encode when needed.
- Use temp files for intermediate audio; clean up on success/failure.

## Common Recipes

### Trim/cut (stream copy when compatible)
```bash
ffmpeg -y -hide_banner -i "INPUT" -ss START -to END -c copy "OUTPUT"
```

### Extract audio (MP3)
```bash
ffmpeg -y -hide_banner -i "INPUT" -vn -acodec libmp3lame "OUTPUT.mp3"
```

### Extract audio for Whisper (preferred in this project)
```bash
ffmpeg -y -hide_banner -i "INPUT" -vn -ac 1 -ar 16000 -c:a pcm_s16le "OUTPUT.wav"
```

### Screenshot/thumbnail
```bash
ffmpeg -y -hide_banner -i "INPUT" -ss TIMESTAMP -frames:v 1 "frame.jpg"
```

### Burn subtitles (re-encodes video)
```bash
ffmpeg -y -hide_banner -i "INPUT" -vf "subtitles='subtitles.srt'" -c:a copy "OUTPUT.mp4"
```

### Re-encode to widely compatible MP4
```bash
ffmpeg -y -hide_banner -i "INPUT" -c:v libx264 -c:a aac "OUTPUT.mp4"
```

## Notes

- Time formats: `HH:MM:SS`, `MM:SS`, `SS`, `HH:MM:SS.mmm`.
- For long jobs, report progress and allow cancellation in the app layer.
- Validate output file existence/size after command success.
