"""Aawaz: vo + khud bane sfx (numpy) + library sfx + piano -> mix.flac, data.json"""
import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;DUR=21.5;N=int(SR*DUR);P="../../public/"
rng=np.random.default_rng(7)
def rd(f):
    b=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).astype(np.float64)
def flt(x,k,f):return sosfilt(butter(2,f,k,fs=SR,output="sos"),x)
env=lambda pts,n:np.interp(np.arange(n)/SR,*zip(*pts))
def rev(x,T=1.1,mix=.3,lp=5000):
    n=int(T*SR);h=rng.normal(size=n)*np.exp(-6.9*np.arange(n)/n);h=flt(h,"lowpass",lp);h/=np.sqrt((h**2).sum());y=fftconvolve(x,h);y[:len(x)]*=1;o=y*mix;o[:len(x)]+=x;return o
L=json.load(open("vo/lines.json"));T0=dict(zip("1234567",(.7,3.45,5.65,9.65,11.55,14.1,16.4)))
A=np.zeros((N,2));VO=np.zeros(N);out=[]
def put(x,t,g=1,pan=0,buf=A):
    i=int(t*SR);x=x[:max(0,N-i)]
    if buf is A:A[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414;A[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
    else:buf[i:i+len(x)]+=x*g
for l in L:
    x=rd(f"vo/{l['id']}.mp3");s=l["w"][0][0];e=sum(l["w"][-1]);x=x[int(max(0,s-.06)*SR):int((e+.12)*SR)].copy()
    k=int(.012*SR);x[:k]*=np.linspace(0,1,k);k=int(.07*SR);x[-k:]*=np.linspace(1,0,k)
    x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2))/.13;t=T0[l["id"]];put(x,t,buf=VO)
    d=len(x)/SR;out.append(dict(id=l["id"],s=l["s"],t0=t,t1=t+d,ro=l["ro"],w=[t+.06+w[0]-s for w in l["w"]]))
    if l["id"] in "14":y=rev(x,.8,.18)
    elif l["id"]=="5":y=rev(flt(x,"lowpass",1700)*1.25,.5,.25)      # darwaze ke peeche se
    elif l["id"]=="7":                                        # bhoot: asal + neeche ka sur + saans
        n=len(x);r=.72;lo=np.interp(np.arange(n)*r,np.arange(n),x);m=np.abs(sosfilt(butter(1,18,fs=SR,output="sos"),np.abs(x)));br=flt(rng.normal(size=n),"bandpass",(900,4200))*m*.55
        am=1+.45*np.sin(2*np.pi*47*np.arange(n)/SR);y=rev(x*.75*am+lo*.55+br,1.9,.5)
    else:y=rev(x,.45,.12)
    put(y,t,1.0)
    print(l["id"],round(t,2),round(t+d,2))
# --- khud bane sfx
def modal(fs,ds,gs,n):
    q=np.arange(int(n*SR))/SR;return sum(g*np.sin(2*np.pi*f*q)*np.exp(-q/d) for f,d,g in zip(fs,ds,gs))
def knock(v=1):
    y=modal((112,187,318,540,905),(.075,.06,.04,.025,.014),(1,.8,.55,.35,.2),.4)*v;c=rng.normal(size=len(y))*np.exp(-np.arange(len(y))/SR/.004);return rev(y+.4*flt(c,"lowpass",3000),.4,.25)
for t,v in ((.08,.8),(.28,.9),(.48,1.),(13.55,1.),(13.78,1.1),(14.0,1.2)):put(knock(v),t,.34,.15)
def wind(n):
    x=flt(rng.normal(size=n),"bandpass",(160,900));q=np.arange(n)/SR;g=.55+.25*np.sin(q*.9)+.2*np.sin(q*2.3+1);w=flt(rng.normal(size=n),"bandpass",(610,650))*2.2*g**3;return x*g+w
rain=flt(rng.normal(size=N),"bandpass",(1400,9000))*.5
O=env(((0,1),(3.2,1),(3.3,.22),(9.35,.22),(9.45,1),(11.35,1),(11.45,.22),(14.2,.2),(15,.0),(21.5,0)),N)   # bahar tez, andar dheema
put(wind(N)*(.4+.6*O),0,.10,-.1);put(rain*O,0,.035,.2)
def thunder():
    n=int(3*SR);q=np.arange(n)/SR;return flt(rng.normal(size=n),"lowpass",170)*(np.exp(-q/.9)*(1-np.exp(-q/.04)))*2.6
put(thunder(),.28,.28);put(thunder(),9.75,.2)
def creak(n,f0,f1):
    n=int(n*SR);f=np.linspace(f0,f1,n)*(1+.12*np.interp(np.arange(n),np.arange(0,n,900),rng.normal(size=len(range(0,n,900)))));ph=np.cumsum(f/SR);p=(np.diff(np.floor(ph),prepend=0)>0)*1.;y=flt(p,"bandpass",(380,2600));return rev(y/np.abs(y).max()*np.hanning(n)**.4,.7,.35)
put(creak(.9,28,62),5.2,.14,-.4);put(creak(1.5,60,18),15.1,.20,.2)
def crack():
    n=int(.09*SR);return flt(rng.normal(size=n)*np.exp(-np.arange(n)/SR/.011),"highpass",500)
for t in (15.42,15.58,15.71,15.95,16.08,16.2):put(rev(crack(),.3,.3),t,.17,rng.uniform(-.4,.4))
q=np.arange(N)/SR;dr=np.sin(2*np.pi*41*q)+.6*np.sin(2*np.pi*43.3*q)+.35*np.sin(2*np.pi*61.5*q);put(dr*env(((0,.2),(9,.4),(14.2,1),(14.3,.0),(15,.2),(18.3,1.2),(18.95,1.2),(19,0),(21.5,0)),N),0,.06)
def scream(n=1.0):
    n=int(n*SR);q=np.arange(n)/SR;f=np.interp(q,(0,.12,.7,1),(520,1180,980,560))*(1+.03*np.sin(2*np.pi*31*q));ph=2*np.pi*np.cumsum(f)/SR;y=sum(np.sin(k*ph)/k**.7 for k in range(1,9))*(1+.8*np.sin(2*np.pi*68*q));y=np.tanh(y*1.3)+.7*flt(rng.normal(size=n),"bandpass",(1500,6500));return rev(y*env(((0,0),(.015,1),(.6,.9),(1,0)),n),1.2,.35)
put(scream(),19.5,.20)
# --- library
S=P+"sfx-library/";hit=rd(S+"impact/hard-horror-hit.mp3");put(hit/np.abs(hit).max(),19.5,.62)
hb=rd(S+"impact/single-heart-beat.mp3");hb/=np.abs(hb).max()
for t,g in ((11.6,.2),(12.5,.25),(13.3,.3),(14.95,.35),(15.6,.4),(16.2,.45)):put(hb,t,g)
sw=rd(S+"suspense/metallic-sweep-suspense.mp3");put(sw[:int(2.2*SR)]/np.abs(sw).max()*env(((0,1),(1.6,1),(2.2,0)),min(len(sw),int(2.2*SR))),14.95,.16)
m=rd(P+"music/mixkit/horror-piano.mp3")[:N];m=m/np.abs(m).max();duck=1-.45*np.clip(flt(np.abs(VO),"lowpass",3)*14,0,1)
put(m*env(((0,.0),(.8,1),(13.9,1),(14.25,.0),(14.9,.0),(15.3,.9),(18.5,.9),(18.95,0),(21.5,0)),N)*duck,0,.20)
A[int(19.1*SR):int(19.49*SR)]*=.02                                  # jhatke se pehle khamoshi
A*=env(((0,1),(20.9,1),(21.48,0)),N)[:,None]
f=[];r=int(SR/24)
for i in range(int(DUR*24)):
    f.append(float(np.sqrt(np.mean(VO[max(0,i*r-r//2):i*r+r]**2))))
f=np.clip((np.array(f)-.012)/.17,0,1)**.7
cap=[[l["t0"],l["t1"]+.15,l["s"],l["ro"]] for l in out]
json.dump(dict(dur=DUR,hook=0,lines=out,cue=dict(s0=19.5),hoof=[],cap=cap,lip=[round(float(x),3) for x in f]),open("data.json","w"))
import re
m_=subprocess.run(["ffmpeg","-hide_banner","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128","-f","null","-"],input=A.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
GAIN=round(-15.6-float(re.findall(r"I:\s+(-?[\d.]+)",m_)[-1]),2)
p=subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af",f"volume={GAIN}dB,alimiter=limit=0.84:attack=2:release=80:level=false","-ar","48000","-sample_fmt","s16","mix.flac"],input=A.astype(np.float32).tobytes(),check=True)
