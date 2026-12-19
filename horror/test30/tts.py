"""OmniVoice (Apache-2.0) CPU par: har line ki 3 koshishein, Whisper se jaanch"""
import json,time,torch,numpy as np,soundfile as sf,os
from omnivoice import OmniVoice
L=dict(n1=("उस रात... हमारे घर के पीछे, कोई खड़ा था।","male, middle-aged, very low pitch"),n2=("और मेरा हाथ, रज़ाई से बाहर था।","male, middle-aged, very low pitch"),
 d1=("हमज़ा... हाथ अंदर कर।","female, elderly, low pitch, whisper"),d2=("हमज़ा... हाथ अंदर कर।","female, elderly, low pitch"),h1=("दादी... नीचे कौन है?","male, young adult, whisper"),h2=("दादी... नीचे कौन है?","male, young adult, moderate pitch"),
 n3=("आज रात... हाथ, अंदर रखना।","male, middle-aged, very low pitch, whisper"))
os.makedirs("out",exist_ok=True);m=OmniVoice.from_pretrained("k2-fsa/OmniVoice",device_map="cpu",dtype=torch.float32);R={}
for k,(t,ins) in L.items():
    for s in range(3):
        torch.manual_seed(s*11+3);t0=time.time()
        try:a=m.generate(text=t,instruct=ins,language="hi",num_step=24,speed=.88)[0]
        except TypeError:a=m.generate(text=t,instruct=ins,num_step=24,speed=.88)[0]
        sf.write(f"out/{k}_{s}.wav",np.asarray(a).squeeze(),24000);R[f"{k}_{s}"]=dict(text=t,sec=len(np.asarray(a).squeeze())/24000,took=round(time.time()-t0,1));print(k,s,R[f"{k}_{s}"],flush=True)
del m
from transformers import pipeline
p=pipeline("automatic-speech-recognition","openai/whisper-small",device="cpu")
for k in R:R[k]["asr"]=p(f"out/{k}.wav",generate_kwargs=dict(language="hindi",task="transcribe"))["text"];print(k,R[k]["asr"],flush=True)
json.dump(R,open("out/r.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
