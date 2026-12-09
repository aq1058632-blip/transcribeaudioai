#!/usr/bin/env python3
"""Zero-dependency SRT validator & LLM Markdown converter by TranscribeAudio AI (https://transcribeaudioai.com)."""
import pathlib
import re
import sys

CUE_RE = re.compile(
    r"(\d+)\s+([0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]{3})\s*-->\s*([0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]{3})\s+([\s\S]*?)(?=\n\n|\Z)"
)

def to_ms(ts: str) -> int:
    hms, ms = ts.split(",")
    h, m, s = (int(x) for x in hms.split(":"))
    return ((h * 3600) + (m * 60) + s) * 1000 + int(ms)

def parse_srt(text: str):
    cues = []
    for m in CUE_RE.finditer(text.strip()):
        cues.append((int(m.group(1)), m.group(2), m.group(3), to_ms(m.group(2)), to_ms(m.group(3)), m.group(4).strip()))
    return cues

def cmd_check(path: pathlib.Path) -> int:
    cues = parse_srt(path.read_text(encoding="utf-8"))
    issues = 0
    prev_end = 0
    for idx, s_raw, e_raw, s_ms, e_ms, body in cues:
        if e_ms <= s_ms:
            print(f"[ERROR] Cue #{idx} ({s_raw} -> {e_raw}): end <= start")
            issues += 1
        if s_ms < prev_end:
            print(f"[WARN]  Cue #{idx} ({s_raw}): overlaps previous cue by {prev_end - s_ms}ms")
            issues += 1
        prev_end = e_ms
    print(f"Checked {len(cues)} cues in {path.name}: {issues} timing issue(s).")
    return 1 if issues else 0

def cmd_to_md(path: pathlib.Path) -> int:
    cues = parse_srt(path.read_text(encoding="utf-8"))
    print(f"# Transcript: {path.stem}\n")
    for _, s_raw, _, _, _, body in cues:
        clean = " ".join(line.strip() for line in body.splitlines())
        print(f"- **[{s_raw.split(',')[0]}]** {clean}")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in {"check", "to-md"}:
        print("Usage: python srt_toolkit.py <check|to-md> <file.srt>")
        sys.exit(1)
    target = pathlib.Path(sys.argv[2])
    sys.exit(cmd_check(target) if sys.argv[1] == "check" else cmd_to_md(target))
