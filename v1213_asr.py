"""v1213 (77 clips combined) -> Whisper small (Urdu) segments, raw timeline par."""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import run_ffmpeg
from editor.captions import load_asr, _read_wav, _set_task
with tempfile.TemporaryDirectory() as tmp:
    wav = Path(tmp) / "v.wav"
    run_ffmpeg(["-i", "public/a-roll/v1213-raw.mkv", "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)])
    asr = load_asr("small"); _set_task(asr, False)
    segs = []
    for sg in asr.recognize(_read_wav(wav), sample_rate=16000, language="ur"):
        segs.append([round(float(sg.start), 2), round(float(sg.end), 2), sg.text.strip()])
        print(segs[-1], flush=True)
Path("analysis/v1213.segs.json").write_text(json.dumps(segs, ensure_ascii=False, indent=0), encoding="utf-8")
print("DONE")
