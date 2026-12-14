"""Cloud TTS (Chatterbox multilingual, aawaz clone). Use: python3 cloudprep/tts.py <list.json> <voice_ref.wav> <outdir>"""
import json, sys, torch, torchaudio as ta
from pathlib import Path
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
items, ref, out = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2], Path(sys.argv[3]); out.mkdir(exist_ok=True)
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for it in items:
    torch.manual_seed(1214)
    wav = m.generate(it["hi"], language_id="hi", audio_prompt_path=ref, exaggeration=0.5, cfg_weight=0.5)
    ta.save(str(out / (it["key"] + ".wav")), wav, m.sr)
    print(it["key"], round(wav.shape[-1] / m.sr, 2), flush=True)
print("TTSDONE")
