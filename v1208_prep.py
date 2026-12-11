"""v1208: raw timeline par silence (saaf vocals) + Whisper segments -> analysis/ (retakes main khud chunta hoon)."""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import detect_silences, keep_segments, probe, run_ffmpeg
from editor.captions import load_asr, _read_wav, _set_task

A = Path("public/a-roll")
video, vocals = A / "v1208-raw.mp4", A / "v1208-raw.vocals.wav"
info = probe(video)
sil = detect_silences(vocals, -40, 0.3, info.duration)
keep = keep_segments(sil, info.duration, 0.1)
Path("analysis/v1208.silkeep.json").write_text(json.dumps(keep))
print("kept", round(sum(b - a for a, b in keep), 1), "of", round(info.duration, 1), flush=True)
with tempfile.TemporaryDirectory() as tmp:
    wav = Path(tmp) / "v.wav"
    run_ffmpeg(["-i", str(vocals), "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)])
    asr = load_asr("small"); _set_task(asr, False)
    segs = []
    for sg in asr.recognize(_read_wav(wav), sample_rate=16000, language="ur"):
        segs.append([round(float(sg.start), 2), round(float(sg.end), 2), sg.text.strip()])
        print(segs[-1], flush=True)
Path("analysis/v1208.segs.json").write_text(json.dumps(segs, ensure_ascii=False, indent=0), encoding="utf-8")
