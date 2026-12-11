"""Clip ko Whisper (ONNX, CPU) se transcribe karke Remotion captions JSON banata hai.

Usage:  python transcribe.py public/a-roll/clip.mp4 [--lang ur] [--model small]
Output: public/a-roll/clip.captions.json  ->  { durationMs, width, height, fps, captions: Caption[] }
(width/height/fps = clip ka apna size; Reel isi size mein render hoti hai)
"""

import argparse
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # editor/ package

from editor.captions import load_asr, transcribe  # noqa: E402
from editor.ffmpeg_tools import extract_audio, probe  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("video")
parser.add_argument("--lang", default=None, help="ur, hi, en ... (default: auto)")
parser.add_argument("--model", default="base", choices=["tiny", "base", "small"])
args = parser.parse_args()

video = Path(args.video)
info = probe(video)
with tempfile.TemporaryDirectory() as tmp:
    wav = Path(tmp) / "speech.wav"
    extract_audio(video, wav)
    words, _ = transcribe(load_asr(args.model), wav, language=args.lang, translate=False, duration=info.duration)

captions = [
    {
        "text": (" " if i else "") + w.text,
        "startMs": round(w.start * 1000),
        "endMs": round(w.end * 1000),
        "timestampMs": round((w.start + w.end) * 500),
        "confidence": None,
    }
    for i, w in enumerate(words)
]
out = video.with_suffix(".captions.json")
out.write_text(json.dumps({"durationMs": round(info.duration * 1000), "width": info.width, "height": info.height, "fps": round(info.fps), "captions": captions}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(captions)} words -> {out}")
