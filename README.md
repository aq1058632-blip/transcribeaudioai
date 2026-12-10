# TranscribeAudio AI — Official MCP Server & Subtitle Toolkit

Official Model Context Protocol (MCP) server (`com.transcribeaudioai/transcribe`) and subtitle CLI toolkit for **[TranscribeAudio AI](https://transcribeaudioai.com)** — an NVIDIA A100 audio & MP4 video transcription workbench powered by Cohere Transcribe 2.0 (2B) with 10ms SRT/VTT alignment and FFmpeg speech denoising.

## Quick Connect: Zero-Install Remote MCP Server

Connect Claude Desktop, Cursor, Windsurf, or VS Code Copilot directly to our stateless Streamable HTTP MCP endpoint (`https://transcribeaudioai.com/api/mcp`) — no local API keys or Python packages required:

```json
{
  "mcpServers": {
    "transcribeaudioai": {
      "type": "streamable-http",
      "url": "https://transcribeaudioai.com/api/mcp"
    }
  }
}
```

### Included MCP Tools

1. **`transcribe_public_audio_url`** — Transcribes any public HTTPS audio clip (`.mp3`, `.wav`, `.m4a`, `.ogg`, WhatsApp `.opus` up to 10 MB) on NVIDIA A100 GPUs using `CohereLabs/cohere-transcribe-2.0` with optional FFmpeg speech denoising, returning clean text and 10ms-aligned `.SRT` subtitles.
2. **`validate_srt_subtitles`** — Audits `.SRT` files for non-monotonic timestamps (`end <= start`), overlapping cues, reading speed (`> 20 CPS`), and broadcast line-length limits (`> 42 chars`) for Premiere Pro, DaVinci Resolve, and CapCut.
3. **`convert_srt_to_llm_markdown`** — Converts raw `.SRT` or `.VTT` subtitles into filler-cleaned, token-compact timestamped Markdown (saving 15%–22% of Claude & ChatGPT context tokens).
4. **`recommend_transcription_workflow`** — Estimates A100 GPU decoding speed and returns direct deep-links for long 4-hour video/audio files.

## Live Web Workbenches (Up to 4-Hour HD Video & Long Audio)

- **Transcribe Audio to Text (Free Browser Trial)**: https://transcribeaudioai.com
- **MP4 to 10ms SRT Subtitle Generator**: https://transcribeaudioai.com/mp4-to-srt
- **Audio to TXT Converter**: https://transcribeaudioai.com/audio-to-txt
- **Podcast Transcription & Show Notes**: https://transcribeaudioai.com/podcast-transcription
- **WhatsApp `.opus` Voice Note Transcriber**: https://transcribeaudioai.com/transcribe-whatsapp-audio
- **Transcribe Audio for Claude & ChatGPT**: https://transcribeaudioai.com/can-claude-transcribe-audio

## Offline Python CLI (`srt_toolkit.py`)

```bash
python srt_toolkit.py check episode-48.srt
python srt_toolkit.py to-md episode-48.srt > episode-48-claude.md
```

## License

MIT © Yuanhang Ren ([TranscribeAudio AI](https://transcribeaudioai.com))
