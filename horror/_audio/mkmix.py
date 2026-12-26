import sys
s=open(sys.argv[1]+"/mix_long.py",encoding="utf-8").read()
a,b=s.split("# ---------- aawazein");d,_=b.split("CUE={}\n",1);_,t=b.split("# ---------- hawa, drone, music\n");tail=t[t.index("m=np.stack"):]
i,j=a.index("PRE={"),a.index("T=0.;M=[]")
a=a[:i]+'PA=json.load(open("pre.json"));PRE={"0.1":.5,"0.5":.5,"1.1":1.6,"2.1":1.4,"3.1":1.2,"4.1":1.2,"5.1":1.2,"5.9":.6,"5.10":.5,"5.11":1.0,"5.14":.0,"5.16":1.3,"6.1":2.6,"7.1":1.2,"8.1":1.6,"9.1":1.0,"9.14":1.3,"10.1":1.8,"10.6":.9,"4.19":1.2,"3.12":1.1,"6.9":.9,"9.4":.8,"9.9":.9,"2.14":.9,"5.7":.35};PRE={k:PRE.get(k,.3)*(k in PRE or k in PA)+PA.get(k,0) for k in {*PRE,*PA}}\n'+a[j:]
a=a.replace('k=1.13 if s=="R" and not i.startswith("12.") else 1.07 if s in "RGTB" else 1.0','k=1.0 if s=="W" else 1.06 if i.startswith("10.") else 1.15 if s=="R" else 1.08 if s in "HYA" else 1.04')
a=a.replace('1.5 if prev and prev[0]!=sc else (.5 if prev and prev[1]!=s else .38)','1.2 if prev and prev[0]!=sc else (.42 if prev and prev[1]!=s else .32)').replace("DUR=round(T+7.,2)","DUR=round(T+3.4,2)")
p=a.index('    if s=="S":x=rev');q=a.index("    add(x,m[\"t0\"]")
a=a[:p]+'''    if s=="W":x=whisper(x)
    elif i=="9.14":x=rev(bp(x,120,900,3),1.2,.3,1200)*1.5
    elif i=="8.5":x=rev(x,2.2,.5,2600)
    elif s=="Y" and i[:2] in("8.",) or i in("3.13","3.14"):x=np.tanh(bp(x,380,3000)*2.2)*.5
    elif s=="R":x=rev(bp(x,65),.5,.07)
    else:x=rev(x,.6,.14)*1.04
'''+a[q:]
a=a.replace("lip=np.zeros(",'''def whisper(x):
    from scipy.signal import stft,istft
    f,tt,Z=stft(x,SR,nperseg=1024,noverlap=768);m=np.abs(Z);k=np.ones(9)/9;m=np.apply_along_axis(lambda c:np.convolve(c,k,"same"),0,m)
    _,y=istft(m*np.exp(2j*np.pi*r.random(m.shape)),SR,nperseg=1024,noverlap=768);y=bp(y,500,7500);y=y[:len(x)];y/=np.sqrt((y[np.abs(y)>.01]**2).mean())/.15
    return rev(y,1.,.22,6000)
lip=np.zeros(''',1)
open("mix.py","w",encoding="utf-8").write(a+"# ---------- aawazein"+d+"CUE={}\nexec(open('cues.py',encoding='utf-8').read())\n"+tail.replace("horror/nadi","horror/angootha").replace("for s in range(1,13)","for s in range(0,11)").replace("json.dump(dict(dur=DUR,","json.dump(dict(dur=DUR,hook=round(at('1.1')-.55,2),"))
