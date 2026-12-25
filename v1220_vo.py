"""clone wavs: float -> s16, aage/peeche/beech ki khamoshi chhoti. python v1220_vo.py [key=maxsec ...]"""
import sys,glob,os,wave,subprocess,numpy as np
CUT=dict((k,float(v)) for k,v in (x.split("=") for x in sys.argv[1:]))
O="../workspace/v1220/vo_orig/";os.makedirs(O,exist_ok=True)
for f in sorted(glob.glob("public/v1220vo/*.wav")):
    o=O+os.path.basename(f);k=os.path.basename(f)[:-4]
    if not os.path.exists(o): os.replace(f,o)
    sr=int(subprocess.run(["ffprobe","-v","error","-show_entries","stream=sample_rate","-of","csv=p=0",o],capture_output=True,text=True).stdout)
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",o,"-ac","1","-f","s16le","-"],capture_output=True).stdout,np.int16)
    if k in CUT:a=a[:int(CUT[k]*sr)]
    h=sr//100;r=20*np.log10(np.sqrt((a[:len(a)//h*h].astype(float).reshape(-1,h)**2).mean(1))/32768+1e-6);x=r>r.max()-38
    e=np.flatnonzero(np.diff(np.r_[0,x.astype(int),0]))/100;m=[]
    for s,t in zip(e[::2],e[1::2]):
        if m and s-m[-1][1]<.2:m[-1][1]=t
        else:m.append([s,t])
    m=[q for q in m if q[1]-q[0]>.06]
    out=np.concatenate([a[int(max(0,s-.05)*sr):int((t+.08)*sr)] for s,t in m])
    with wave.open(f,"wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(out.tobytes())
    print(k,round(len(a)/sr,2),"->",round(len(out)/sr,2)," ".join(f"{s:.2f}-{t:.2f}" for s,t in m))
