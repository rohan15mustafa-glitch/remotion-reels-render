import json,subprocess,re,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;FPS=24;P="../../public/";r=np.random.default_rng(5)
def load(p):return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(np.float64)
def bp(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,"hp",fs=SR,output="sos"),x)
    if hi:x=sosfilt(butter(o,hi,"lp",fs=SR,output="sos"),x)
    return x
nz=lambda s:r.normal(size=int(s*SR))
nrm=lambda x:x/(np.abs(x).max()+1e-9)
_ir={}
def rev(x,s=1.2,w=.25,lp=4000):
    k=(s,lp)
    if k not in _ir:
        n=int(s*SR);i=bp(nz(s)*np.exp(-np.arange(n)/SR*5/s),150,lp);_ir[k]=i/np.sqrt((i**2).sum())
    i=_ir[k];return np.pad(x,(0,len(i)-1))*(1-w*.4)+fftconvolve(x,i)*w
fx=lambda p,s=None:nrm(load(P+"sfx-library/"+p))[:int(s*SR) if s else None]
# ---------- aawazein
def knock(g=1.):
    n=int(.5*SR);q=np.arange(n)/SR;e=lambda a:np.exp(-q*a)
    return rev((np.sin(2*np.pi*(88+40*np.exp(-q*60))*q)*e(16)+.5*np.sin(2*np.pi*235*q)*e(30)+.28*np.sin(2*np.pi*610*q)*e(60)+.5*bp(nz(.5),None,1800)*e(90))*g,1.3,.4,2500)
def hoof(hard=.5):
    n=int(.16*SR);q=np.arange(n)/SR;f=r.uniform(.92,1.08)
    return (np.sin(2*np.pi*105*f*q)*np.exp(-q*38)+hard*.55*np.sin(2*np.pi*720*f*q)*np.exp(-q*75)+.5*bp(nz(.16)[:n],300,2600)*np.exp(-q*42))*r.uniform(.8,1.1)
HOOF=[]
def ride(a,b,kind="walk",g0=.2,g1=None,hard=.5,lp=None,pan=0.):
    g1=g0 if g1 is None else g1;pat,per=((0,.27,.5,.77),1.08) if kind=="walk" else ((0,.16,.30),.52);y=np.zeros(int((b-a+.6)*SR));q=0.
    while q<b-a:
        for p in pat:
            u=q+p*(per if kind=="walk" else 1)
            if u<b-a:
                h=hoof(hard)*np.interp(u,[0,b-a],[g0,g1]);i=int(u*SR);y[i:i+len(h)]+=h[:len(y)-i]
                HOOF.append(round(a+u,3))
        q+=per
    if lp:y=bp(y,None,lp)
    add(rev(y,1.1,.2,2500),a,1.,pan)
def bell(g=1.):
    n=int(4.5*SR);q=np.arange(n)/SR;return nrm(sum(a*np.sin(2*np.pi*311*f*q+p)*np.exp(-q*d) for f,a,d,p in((.5,.6,.7,0),(1,1,1.0,.3),(1.19,.7,1.3,1),(1.5,.5,1.6,2),(2.02,.6,2.1,.5),(2.74,.35,3,.2),(3.76,.22,4.4,1))))*g
def crack(g=1.,s=.35):
    n=int(s*SR);q=np.arange(n)/SR;y=bp(nz(s)[:n],500,5200)*np.exp(-q*26)+.8*np.sin(2*np.pi*140*q)*np.exp(-q*22)
    for _ in range(7):
        i=int(r.uniform(0,.2)*SR);m=min(n-i,900);y[i:i+m]+=bp(r.normal(size=m),900,7000)*np.exp(-np.arange(m)/140)*r.uniform(.3,.9)
    return rev(nrm(y)*g,.9,.25)
def creak(s=1.1,f=170):
    n=int(s*SR);q=np.arange(n)/SR;ph=np.cumsum(f*(1+.5*np.sin(q*3.1)+.18*np.sin(q*17)))/SR;y=((ph%1)-.5)*(np.sin(np.pi*q/s)**.7);return rev(nrm(bp(y,350,2600)),.9,.3)
def splash(s=2.2):
    n=int(s*SR);q=np.arange(n)/SR;return rev(nrm(bp(nz(s)[:n],200,3800)*np.minimum(1,q/.02)*np.exp(-q*2.4)+.8*np.sin(2*np.pi*60*q)*np.exp(-q*5)),1.2,.3)
def rip(s=.7):
    n=int(s*SR);q=np.arange(n)/SR;return nrm(bp(nz(s)[:n],1200,9000)*(.4+.6*(np.sin(2*np.pi*(55+40*q)*q)>0))*np.sin(np.pi*q/s)**.5)
def breath(s,f=.62,rough=.6):
    n=nz(s);q=np.arange(len(n))/SR;e=np.sin(np.pi*np.clip(q/s,0,1)**.55)**1.6;x=(bp(n,380*f,900*f)+bp(n,1300*f,2300*f)*.8+bp(n,3200*f,6500)*.28)*e;return nrm(x*(1+rough*np.sign(np.sin(2*np.pi*28*q))*.5))
def rumble(s):
    n=int(s*SR);q=np.arange(n)/SR;return nrm(bp(nz(s)[:n],35,170)*np.sin(np.pi*q/s)**.6)
def fire(a,b,g=.05):
    n=int((b-a)*SR);y=bp(r.normal(size=n),200,900)*.05
    for _ in range(int((b-a)*9)):
        i=r.integers(0,max(1,n-700));y[i:i+600]+=bp(r.normal(size=600),1500,7000)*np.exp(-np.arange(600)/70)*r.uniform(.1,.7)
    k=int(.6*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);add(y,a,g*5)
HB=fx("impact/single-heart-beat.mp3");HIT=fx("impact/hard-horror-hit.mp3");BIG=fx("impact/big-cinematic-impact.mp3");SW=fx("suspense/suspense-swell.mp3");COIN=fx("money/clinking-coins.mp3",1.3);RISE=fx("riser/drama-riser.mp3");BASS=fx("impact/short-bass-hit.mp3");WH=fx("whoosh/windy-swoosh.mp3")
sw=lambda a,g=.16,s=3.5:add(SW[:int(s*SR)]*np.linspace(1,.0,len(SW[:int(s*SR)]))**.4,a,g)
def rise(b,s,g):x=RISE[:int(s*SR)];add(x*np.linspace(0,1,len(x))**1.5,b-len(x)/SR,g)

exec(open('cues30.py',encoding='utf-8').read())
