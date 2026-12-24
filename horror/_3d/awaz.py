"""python awaz.py <film folder>: edge-tts aawazein + khud bane sfx + library + ek music -> mix.flac, data.json (lines, lips = munh ki shaklein lafz ke waqt par)"""
import sys,os,json,re,asyncio,subprocess,numpy as np,edge_tts
from scipy.signal import butter,sosfilt,fftconvolve
Z=os.path.dirname(os.path.abspath(__file__));d=os.path.abspath(sys.argv[1]);sys.path.insert(0,d);os.chdir(d);import film
PUB=os.path.join(Z,"..","..","public");SR=48000;DUR=film.DUR;N=int(SR*DUR);rng=np.random.default_rng(7);os.makedirs("vo",exist_ok=True)
def rd(f):return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(np.float64)
flt=lambda x,k,f:sosfilt(butter(2,f,k,fs=SR,output="sos"),x)
env=lambda pts,n:np.interp(np.arange(n)/SR,*zip(*pts))
def rev(x,T=1.1,mix=.3,lp=5000):
    n=int(T*SR);h=flt(rng.normal(size=n)*np.exp(-6.9*np.arange(n)/n),"lowpass",lp);h/=np.sqrt((h**2).sum());o=fftconvolve(x,h)*mix;o[:len(x)]+=x;return o
async def one(l):
    v,r,p=film.VOICES[l["who"]]
    for k in range(6):
        try:
            b=b"";w=[]
            async for x in edge_tts.Communicate(l["tts"],v,rate=l.get("rate",r),pitch=p,boundary="WordBoundary").stream():
                if x["type"]=="audio":b+=x["data"]
                elif x["type"]=="WordBoundary":w.append((x["offset"]/1e7,x["duration"]/1e7))
            assert b and w;open(f"vo/{l['id']}.mp3","wb").write(b);return w
        except Exception as e:err=e;await asyncio.sleep(3+3*k)
    raise err
async def al():
    sem=asyncio.Semaphore(4)
    async def g(l):
        async with sem:return await one(l)
    return await asyncio.gather(*[g(l) for l in film.LINES])
VIS=[("aa","viseme_aa",1.7),("ee","viseme_I",1.6),("oo","viseme_U",1.6),("ai","viseme_E",1.6),("au","viseme_O",1.6),("ch","viseme_CH",1),("sh","viseme_CH",1),("ph","viseme_FF",1),("th","viseme_DD",.8),("dh","viseme_DD",.8),("kh","viseme_kk",.9),("gh","viseme_kk",.9),("bh","viseme_PP",1),("ng","viseme_nn",.8),
 *[(c,"viseme_"+v,w) for cs,v,w in(("a","aa",1.2),("e","E",1.3),("iy","I",1.2),("o","O",1.4),("uw","U",1.2),("pbm","PP",.9),("fv","FF",.9),("td","DD",.7),("kgqhx","kk",.6),("nl","nn",.7),("r","RR",.7),("sz","SS",.9),("jc","CH",.9)) for c in cs]]
G={"viseme_aa":1.,"viseme_O":.95,"viseme_E":.85,"viseme_I":.8,"viseme_U":.95,"viseme_PP":1.}
def vis(w):
    o=[];w=re.sub(r"[^a-z]","",w.lower())
    while w:
        for k,v,x in VIS:
            if w.startswith(k):o.append((v,x));w=w[len(k):];break
        else:w=w[1:]
    return o
A=np.zeros((N,2));VO=np.zeros(N);out=[];lips={}
def put(x,t,g=1,pan=0,buf=None):
    i=int(max(0,t)*SR);x=x[:max(0,N-i)]
    if buf is None:A[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414;A[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
    else:buf[i:i+len(x)]+=x*g
def ghost(x):
    n=len(x);lo=np.interp(np.arange(n)*.72,np.arange(n),x);m=np.abs(sosfilt(butter(1,18,fs=SR,output="sos"),np.abs(x)));br=flt(rng.normal(size=n),"bandpass",(900,4200))*m*.55
    return rev(x*.75*(1+.45*np.sin(2*np.pi*47*np.arange(n)/SR))+lo*.55+br,1.9,.5)
FXV=dict(saaf=lambda x:rev(x,.45,.12),bahar=lambda x:rev(x,.8,.18),peeche=lambda x:rev(flt(x,"lowpass",1700)*1.25,.5,.25),bhoot=ghost,sargoshi=lambda x:rev(x*.6+flt(rng.normal(size=len(x)),"bandpass",(1500,6000))*np.abs(sosfilt(butter(1,20,fs=SR,output="sos"),np.abs(x)))*1.1,.7,.25))
W=asyncio.run(al());T=0.
for l,w in zip(film.LINES,W):
    x=rd(f"vo/{l['id']}.mp3");s=w[0][0];e=sum(w[-1]);x=x[int(max(0,s-.06)*SR):int((e+.12)*SR)].copy();k=int(.012*SR);x[:k]*=np.linspace(0,1,k);k=int(.07*SR);x[-k:]*=np.linspace(1,0,k)
    x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2))/.13;t=l["at"] if l.get("at") is not None else T+l.get("gap",.35);T=t+len(x)/SR;put(x,t,buf=VO);put(FXV[l.get("fx","saaf")](x),t,l.get("gain",1.))
    ws=[(t+.06+a-s,b) for a,b in w];ro=re.findall(r"[A-Za-z']+",l["ro"]);out.append(dict(id=l["id"],who=l["who"],t0=t,t1=T,ro=l["ro"],w=[a for a,_ in ws]))
    E=np.sqrt(np.maximum(flt(x**2,"lowpass",14),0));E/=np.percentile(E,92)+1e-9
    for j,(a,b) in enumerate(ws):
        rr=ro[len(ro)*j//len(ws):max(len(ro)*j//len(ws)+1,len(ro)*(j+1)//len(ws))];v=[q for r in rr for q in vis(r)];tot=sum(q[1] for q in v) or 1;u=a
        for n,g in v:
            z=b*g/tot;q=E[int(np.clip((u+z/2-t)*SR,0,len(E)-1))];lips.setdefault(l["who"],[]).append([round(u,3),round(u+z,3),n,round(float(G.get(n,.7)*np.clip(.35+.75*q,.3,1.1)),3)]);u+=z
    print("LINE",l["id"],round(t,2),round(T,2),l["ro"])
ld={l["id"]:l for l in out}
# ---- khud bane sfx
def modal(fs,ds,gs,n):q=np.arange(int(n*SR))/SR;return sum(g*np.sin(2*np.pi*f*q)*np.exp(-q/x) for f,x,g in zip(fs,ds,gs))
def knock():y=modal((112,187,318,540,905),(.075,.06,.04,.025,.014),(1,.8,.55,.35,.2),.4);return rev(y+.4*flt(rng.normal(size=len(y))*np.exp(-np.arange(len(y))/SR/.004),"lowpass",3000),.4,.25)
def step():y=modal((68,121,210),(.05,.035,.02),(1,.5,.25),.25);n=len(y);return rev(y+.5*flt(rng.normal(size=n)*np.exp(-np.arange(n)/SR/.03),"bandpass",(250,2600)),.4,.2)
def creak(n=1.2,f0=60,f1=18):
    n=int(n*SR);f=np.linspace(f0,f1,n)*(1+.12*np.interp(np.arange(n),np.arange(0,n,900),rng.normal(size=len(range(0,n,900)))));p=(np.diff(np.floor(np.cumsum(f/SR)),prepend=0)>0)*1.;y=flt(p,"bandpass",(380,2600));return rev(y/np.abs(y).max()*np.hanning(n)**.4,.7,.35)
def crack():n=int(.09*SR);return rev(flt(rng.normal(size=n)*np.exp(-np.arange(n)/SR/.011),"highpass",500),.3,.3)
def wind(n=None):n=int((n or DUR)*SR);x=flt(rng.normal(size=n),"bandpass",(160,900));q=np.arange(n)/SR;g=.55+.25*np.sin(q*.9)+.2*np.sin(q*2.3+1);return x*g+flt(rng.normal(size=n),"bandpass",(610,650))*2.2*g**3
def rain(n=None):return flt(rng.normal(size=int((n or DUR)*SR)),"bandpass",(1400,9000))*.5
def thunder():n=int(3*SR);q=np.arange(n)/SR;return flt(rng.normal(size=n),"lowpass",170)*(np.exp(-q/.9)*(1-np.exp(-q/.04)))*2.6
def breath(n=1.1):n=int(n*SR);return flt(rng.normal(size=n),"bandpass",(500,2600))*np.hanning(n)*.8
def drone(n=None):q=np.arange(int((n or DUR)*SR))/SR;return np.sin(2*np.pi*41*q)+.6*np.sin(2*np.pi*43.3*q)+.35*np.sin(2*np.pi*61.5*q)
def scream(n=1.):
    n=int(n*SR);q=np.arange(n)/SR;f=np.interp(q,(0,.12,.7,1),(520,1180,980,560))*(1+.03*np.sin(2*np.pi*31*q));ph=2*np.pi*np.cumsum(f)/SR;y=sum(np.sin(k*ph)/k**.7 for k in range(1,9))*(1+.8*np.sin(2*np.pi*68*q));return rev((np.tanh(y*1.3)+.7*flt(rng.normal(size=n),"bandpass",(1500,6500)))*env(((0,0),(.015,1),(.6,.9),(1,0)),n),1.2,.35)
def tik():y=modal((2400,3900,6100),(.012,.008,.005),(1,.6,.4),.08);return rev(y+.3*flt(rng.normal(size=len(y))*np.exp(-np.arange(len(y))/SR/.002),"highpass",3000),.25,.2)
def clank():y=modal((310,520,890,1450,2300),(.3,.22,.15,.1,.06),(1,.8,.6,.4,.3),1.);return rev(y,1.,.35)
def drip():y=modal((1800,2600),(.03,.02),(1,.5),.12);return rev(y,1.4,.4)
SYN=dict(tik=tik,clank=clank,drip=drip,knock=knock,step=step,creak=creak,crack=crack,wind=wind,rain=rain,thunder=thunder,breath=breath,drone=drone,scream=scream)
for t,n,g,*o in film.sfx(ld):
    if n in SYN:x=SYN[n]()
    else:x=rd(f"{PUB}/sfx-library/{n}.mp3");x=x/np.abs(x).max()
    if len(o)>1:k=min(len(x),int(o[1]*SR));x=x[:k]*env(((0,1),(o[1]*.75,1),(o[1],0)),k)
    put(x,t,g,o[0] if o else 0)
f,g,pts=film.music(ld);m=rd(f"{PUB}/music/mixkit/{f}");m=np.tile(m,int(np.ceil(N/len(m))))[:N];m/=np.abs(m).max();put(m*env(pts,N)*(1-.45*np.clip(flt(np.abs(VO),"lowpass",3)*14,0,1)),0,g)
for a,b in getattr(film,"silence",lambda L:[])(ld):A[int(a*SR):int(b*SR)]*=.02
A*=env(((0,0),(.05,1),(DUR-.35,1),(DUR,0)),N)[:,None]
json.dump(dict(dur=DUR,lines=out,lips=lips),open("data.json","w"))
raw=A.astype(np.float32).tobytes();I=["-f","f32le","-ar",str(SR),"-ac","2","-i","-"];r=subprocess.run(["ffmpeg","-hide_banner",*I,"-af","ebur128","-f","null","-"],input=raw,capture_output=True).stderr.decode();gn=-15.6-float(re.findall(r"I:\s+(-?[\d.]+)",r)[-1])
subprocess.run(["ffmpeg","-y","-v","error",*I,"-af",f"volume={gn:.2f}dB,alimiter=limit=0.84:attack=2:release=80:level=false","-ar","48000","-sample_fmt","s16","mix.flac"],input=raw,check=True);print("AWAZ OK")
