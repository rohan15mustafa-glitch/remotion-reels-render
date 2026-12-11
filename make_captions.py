"""Roman Urdu lines (Whisper segment timings) -> Remotion captions JSON."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.captions import _spread_words  # noqa: E402
from editor.ffmpeg_tools import probe  # noqa: E402

VIDEO = Path("public/a-roll/part1-30s.mp4")
LINES = [
    (0.48, 1.05, "Socho..."),
    (1.25, 3.65, "Tum is waqt apni screen par ye video dekh rahe ho"),
    (4.10, 8.03, "Tumhein apna kamra nazar aa raha hai, aas paas ki awazein sunai de rahi hain"),
    (8.26, 9.60, "Tumhare haath mein phone hai"),
    (9.76, 11.20, "Tumhein poora yaqeen hai"),
    (11.36, 12.83, "ke ye sab haqeeqat hai"),
    (12.96, 14.37, "Lekin agar main tum se kahoon"),
    (14.69, 20.41, "ke mumkin hai tumhari ye poori duniya asal mein kisi advanced computer ke andar chalne wali simulation ho?"),
    (20.51, 22.33, "Tumhara jism, tumhari yaadein"),
    (22.47, 28.64, "Aasman ke sitare, zameen, hatta ke waqt ka guzarna bhi kisi aise system ka hissa ho jise tum dekh nahi sakte?"),
    (28.80, 30.00, "Aur sab se hairat ki baat..."),
]

info = probe(VIDEO)
words = [w for a, b, text in LINES for w in _spread_words(a, b, text)]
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
data = {"durationMs": round(info.duration * 1000), "width": info.width, "height": info.height, "fps": round(info.fps), "captions": captions}
VIDEO.with_suffix(".captions.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(captions), "words")
