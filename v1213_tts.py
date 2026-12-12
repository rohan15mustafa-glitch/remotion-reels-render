import sys, json, torch, torchaudio as ta
sys.path.insert(0, r"C:\Users\Muhammad Rohan\OneDrive\Desktop\pic\Ai video editer\remotion-reels")
from v1213_events import INSERTS
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_local(r"C:\Users\Muhammad Rohan\OneDrive\Desktop\pic\Ai video editer\tools\cbmodel", "cpu")
out = r"C:\Users\Muhammad Rohan\OneDrive\Desktop\pic\Ai video editer\remotion-reels\public\v1213vo"
only = sys.argv[1:] or [i["key"] for i in INSERTS]
for it in INSERTS:
    if it["key"] not in only: continue
    wav = m.generate(it["hi"], language_id="hi", audio_prompt_path=r"C:\Users\Muhammad Rohan\OneDrive\Desktop\pic\Ai video editer\tools\voice_ref.wav", exaggeration=0.5, cfg_weight=0.5)
    ta.save(out + "\\" + it["key"] + ".wav", wav, m.sr)
    print(it["key"], round(wav.shape[-1] / m.sr, 2), flush=True)
print("TTSDONE")
