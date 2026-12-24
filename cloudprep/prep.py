"""Cloud prep: clips/*.mp4 -> raw.mkv (aawaz UNTOUCHED, video lambai par trim, PCM) + joins + ASR segs + silences.
Use: python3 cloudprep/prep.py <vid> <clipsdir> <outdir>"""
import re, subprocess, statistics, json, sys, wave
from pathlib import Path
vid, D, O = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); O.mkdir(parents=True, exist_ok=True)
W = Path("work"); W.mkdir(exist_ok=True)
clips = sorted([p for p in D.glob("*.mp4") if p.stat().st_size > 10000], key=lambda p: int(re.match(r"\d+", p.name).group()))
# cloudprep/<vid>.order.json ho to clips usi tarteeb (script) mein jurti hain, ASR dobara nahi
ORD = Path(f"cloudprep/{vid}.order.json")
if ORD.exists():
    clips = [D / n for n in json.loads(ORD.read_text())]
print("SKIPPED (khaali):", [p.name for p in D.glob("*.mp4") if p.stat().st_size <= 10000], flush=True)
print(len(clips), "clips", flush=True)
def yavg(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", "fps=1,scale=160:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"], capture_output=True, text=True)
    v = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r.stdout + r.stderr)]
    return statistics.mean(v) if v else 0
def vdur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=duration,nb_read_packets,r_frame_rate", "-of", "json", str(p)], capture_output=True, text=True)
    js = json.loads(r.stdout or "{}")
    if not js.get("streams"):
        r2 = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-map", "0:v:0", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True)
        tt = re.findall(r"time=(\d+):(\d+):([\d.]+)", r2.stderr)
        if tt:
            h, m, s_ = tt[-1]; print("ffprobe fail, ffmpeg dur", p.name, r.stderr[:200], flush=True); return int(h) * 3600 + int(m) * 60 + float(s_)
        raise SystemExit("DUR FAIL " + p.name + " | " + r.stderr[:300] + " | " + r2.stderr[-300:])
    st = js["streams"][0]
    try: return float(st["duration"])
    except Exception:
        n, d = st["r_frame_rate"].split("/"); return int(st["nb_read_packets"]) / (float(n) / float(d))
ys = [yavg(c) for c in clips]; target = statistics.median(ys)
lst, t, joins, names = [], 0.0, [], []
for i, (c, y) in enumerate(zip(clips, ys)):
    b = max(-0.08, min(0.08, (target - y) / 255)); d = vdur(c)
    out = W / f"n{i+1:02d}.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(c), "-vf", f"eq=brightness={b:.4f}", "-t", f"{d:.3f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", str(out)], check=True)
    lst.append(f"file '{out.resolve().as_posix()}'"); t += d; joins.append(round(t, 3)); names.append(c.name)
(W / "list.txt").write_text("\n".join(lst))
raw = O / f"{vid}-raw.mkv"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "list.txt"), "-c", "copy", str(raw)], check=True)
(O / f"{vid}.joins.json").write_text(json.dumps({"joins": joins[:-1], "names": names, "dur": t}))
print("concat done", t, flush=True)
# silences
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(raw), "-vn", "-af", "silencedetect=noise=-38dB:d=0.35", "-f", "null", "-"], capture_output=True, text=True)
st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
(O / f"{vid}.sil.json").write_text(json.dumps([[max(s, 0), en[i] if i < len(en) else t] for i, s in enumerate(st)]))
# ASR (onnx whisper small, ur)
if ORD.exists() and not Path(f"cloudprep/{vid}.asr").exists():  # .asr = order ke saath bhi ASR karo
    print("PREPDONE (order)"); sys.exit()
import numpy as np, onnx_asr
wav = W / "v.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)], check=True)
with wave.open(str(wav)) as w: a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
m = onnx_asr.load_model("onnx-community/whisper-small", quantization="int8")
inner = m; tok = getattr(inner, "_tokens", None); pr = getattr(inner, "_transcribe_input", None)
if tok and pr is not None: pr[:, 2] = tok["<|transcribe|>"]
asr = m.with_vad(onnx_asr.load_vad("silero"))
segs = []
for c, o, e in zip(clips, [0.0] + joins[:-1], joins):  # har clip alag: jumla jor ke paar na mile
    for sg in asr.recognize(a[int(o * 16000):int(e * 16000)], sample_rate=16000, language="ur"):
        segs.append([round(o + float(sg.start), 2), round(o + float(sg.end), 2), sg.text.strip(), c.name]); print(segs[-1], flush=True)
(O / f"{vid}.segs.json").write_text(json.dumps(segs, ensure_ascii=False, indent=0), encoding="utf-8")
print("PREPDONE")
