# TranscribeAudio AI — Open Subtitle & Transcript Toolkit

Official companion utilities for **[TranscribeAudio AI](https://transcribeaudioai.com)** — an NVIDIA A100 online audio & MP4 video transcription workbench powered by Cohere Transcribe 2.0 (2B) with 10ms SRT/VTT alignment and FFmpeg speech denoising.

## Live Web Workbench

- **Transcribe Audio to Text (Free Browser Trial)**: https://transcribeaudioai.com
- **MP4 to 10ms SRT Subtitle Generator**: https://transcribeaudioai.com/mp4-to-srt
- **Audio to TXT Converter**: https://transcribeaudioai.com/audio-to-txt
- **Podcast Transcription & Show Notes**: https://transcribeaudioai.com/podcast-transcription
- **WhatsApp `.opus` Voice Note Transcriber**: https://transcribeaudioai.com/transcribe-whatsapp-audio

## Local CLI Utilities (`srt_toolkit.py`)

Zero-dependency Python 3 utility to validate `.srt` timestamp monotonicity, detect subtitle cue overlaps before importing into Premiere Pro / DaVinci Resolve / CapCut, and convert `.srt` files into token-compact Markdown for Claude or ChatGPT.

```bash
# Check an SRT file for timing overlaps or >42-char caption lines
python srt_toolkit.py check episode-48.srt

# Convert SRT subtitles into clean timestamped Markdown for LLM prompts
python srt_toolkit.py to-md episode-48.srt > episode-48-claude.md
```

## License

MIT © Yuanhang Ren ([TranscribeAudio AI](https://transcribeaudioai.com))
