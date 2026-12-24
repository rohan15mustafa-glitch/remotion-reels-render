# LAASH GAARI ki aawazein. mix.py ise exec karta hai (add, at, end, wd, CUE, knock, crack, creak, splash, breath, rumble, fire, big, hb, sw, rise ...)
S_=lambda s:np.arange(int(s*SR))/SR
def tap(g=1.):          # ISHARA: shishe par ungli ke jor ki thapki (har dafa wahi)
    q=S_(.45);y=np.sin(2*np.pi*(210+90*np.exp(-q*50))*q)*np.exp(-q*28)+.6*np.sin(2*np.pi*1150*q)*np.exp(-q*70)+.35*bp(nz(.45)[:len(q)],1500,6000)*np.exp(-q*110)
    return rev(nrm(y),.8,.3,4200)*g
def taps(q0,g=.7,per=.62,n=3,pan=.3):
    for k in range(n):add(tap(),q0+k*per,g,pan)
def tapw(i,frag,nth=0,g=.75,pan=.3):add(tap(),wd(i,frag,nth)-.04,g,pan)
def engine(a,b,g=.06,f=38):
    n=int((b-a)*SR);q=np.arange(n)/SR;y=np.sin(2*np.pi*f*q+1.4*np.sin(2*np.pi*.7*q))*(1+.3*np.sin(2*np.pi*f/2*q))+.5*bp(r.normal(size=n),40,260)
    k=min(n//2,int(1.2*SR));y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);add(nrm(y),a,g)
def chain(g=1.,s=1.6):
    y=np.zeros(int(s*SR))
    for k in range(int(s*9)):
        i=int(r.uniform(0,s-.1)*SR);q=S_(.09);f=r.uniform(1800,3800);x=np.sin(2*np.pi*f*q)*np.exp(-q*55)+.4*np.sin(2*np.pi*f*1.7*q)*np.exp(-q*80);y[i:i+len(x)]+=x[:len(y)-i]*r.uniform(.3,1)
    return rev(nrm(y),1.,.3,6000)*g
def horn(s=1.8,g=1.):
    q=S_(s);y=sum(np.sign(np.sin(2*np.pi*f*q))*a for f,a in((330,1),(415,.8)));k=int(.05*SR);e=np.ones(len(q));e[:k]=np.linspace(0,1,k);e[-k:]=np.linspace(1,0,k)
    return rev(nrm(bp(y*e,300,3500)),1.,.25)*g
def scream(s=1.6,g=1.):
    q=S_(s);f=520+260*np.sin(np.pi*q/s)-180*q/s;y=np.sin(2*np.pi*np.cumsum(f)/SR)+.6*bp(nz(s)[:len(q)],600,3000)
    return rev(nrm(y*np.sin(np.pi*q/s)**.4),1.,.3)*g
def thud(g=1.):
    q=S_(.6);return nrm(np.sin(2*np.pi*(60+50*np.exp(-q*25))*q)*np.exp(-q*9)+.4*bp(nz(.6)[:len(q)],80,900)*np.exp(-q*20))*g
def drips(a,b,g=.2):
    q=a
    while q<b:
        x=S_(.3);y=np.sin(2*np.pi*np.cumsum(1300+700*np.exp(-x*40))/SR)*np.exp(-x*22);add(rev(nrm(y),1.,.4),q,g*r.uniform(.6,1));q+=r.uniform(.5,.9)
def water(a,b,g=.12):
    n=int((b-a)*SR);y=bp(r.normal(size=n),150,1200)*(.6+.4*np.sin(2*np.pi*.4*np.arange(n)/SR));k=min(n//2,SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);add(nrm(y),a,g)
def chirp():
    q=S_(r.uniform(.07,.14));return np.sin(2*np.pi*(r.uniform(2600,4200)*q+r.uniform(-9000,9000)*q*q))*np.sin(np.pi*q/q[-1])
def coo(g=1.):
    y=np.zeros(int(1.6*SR))
    for a in(0,.5,.8):
        q=S_(.38);x=np.sin(2*np.pi*(330+40*np.sin(np.pi*q/.38))*q)*np.sin(np.pi*q/.38);i=int(a*SR);y[i:i+len(x)]+=x
    return rev(nrm(bp(y,200,2000)),.8,.2)*g
def buzzl(s=1.):  # tube light ki bhanbhanahat
    q=S_(s);return nrm(bp(np.sign(np.sin(2*np.pi*100*q))*(.7+.3*(r.random(len(q))>.97)),200,3000))*np.hanning(len(q))
HB=fx("impact/single-heart-beat.mp3");HIT=fx("impact/hard-horror-hit.mp3");BIG=fx("impact/big-cinematic-impact.mp3");SW=fx("suspense/suspense-swell.mp3");RISE=fx("riser/drama-riser.mp3");BASS=fx("impact/short-bass-hit.mp3");WH=fx("whoosh/windy-swoosh.mp3")
ST=fx("glitch/glitch-static.mp3");PAP=fx("slide/paper-slide.mp3");DH=fx("impact/deep-heartbeat-impact.mp3");GL=fx("suspense/glass-hit-suspense.mp3",1.6)
sw=lambda a,g=.16,s=3.5:add(SW[:int(s*SR)]*np.linspace(1,.0,len(SW[:int(s*SR)]))**.4,a,g)
def rise(b,s,g):x=RISE[:int(s*SR)];add(x*np.linspace(0,1,len(x))**1.5,b-len(x)/SR,g)
def big(q,g=.85):add(HIT,q-.03,g);add(BIG,q,g*.45)
def hb(a,b,g=.45,per=.95):
    q=a
    while q<b:add(HB,q,g);q+=per;per=max(.5,per*.97)
CUE["tap"]=[]
def T3(q0,**k):CUE["tap"].append(q0);taps(q0,**k)
# 0 JHALAK
engine(0,end("0.4")+1,.05);tapw("0.2","thak",0);tapw("0.2","thak",1);tapw("0.2","thak",2);CUE["tap"]+=[wd("0.2","thak",0)]
hb(at("0.3"),end("0.3"),.35);CUE["s0"]=end("0.4")+.1;rise(CUE["s0"],2,.2);big(CUE["s0"],.7)
# 1 USTAD
add(PAP,at("1.4")+1,.12);add(chain(.5,1.),wd("1.4","taboot"),.25)
for k,i in enumerate(("1.6","1.7","1.8")):add(BASS,at(i)-.1,.15)
add(BASS,end("1.10")+.1,.4);sw(end("1.10"),.14,4)
# 2 PEHLI WAPSI
engine(at("2.1")-.5,end("2.9")+1,.07);add(chain(.4,1.2),wd("2.2","taboot"),.2)
tapw("2.3","thak");tapw("2.4","thak",0);tapw("2.4","thak",1);CUE["tap"]+=[at("2.3")]
CUE["s1"]=wd("2.5","haath")-.05;big(CUE["s1"],.85);hb(at("2.6"),end("2.7"),.42,.8)
add(BASS,at("2.8")-.2,.4);CUE["radio"]=wd("2.9","radio");add(ST[:int(2.5*SR)],CUE["radio"],.12)
CUE["subah1"]=at("2.10");drips(at("2.11"),end("2.11"),.15);add(chain(.4,1.),at("2.13")-.2,.2)
add(tap(),wd("2.15","thapki")-.05,.4,-.4);add(tap(),wd("2.15","thapki")+.55,.4,-.4);add(tap(),wd("2.15","thapki")+1.1,.4,-.4)
# 3 MIRROR
engine(at("3.1")+2,end("3.10")+.5,.07);sw(at("3.2"),.12,5)
T3(at("3.3")+.05);add(BASS,at("3.4")-.2,.4);hb(at("3.5"),end("3.5"),.45,.85)
CUE["s2"]=at("3.6")-.05;rise(CUE["s2"],2.2,.22);big(CUE["s2"],1.)
drips(at("3.7"),end("3.8"),.12);CUE["mukka"]=wd("3.9","mukka");add(thud(),CUE["mukka"],.6);add(GL[:int(1.4*SR)],CUE["mukka"]+.05,.35);CUE["s3"]=CUE["mukka"]
# 4 GAAMA
add(DH,at("4.2")+1.5,.25);CUE["daraaz"]=wd("4.8","daraaz");add(creak(.9,140),CUE["daraaz"],.35)
# 5 TEEN RAATEIN
add(BASS,end("5.5")+.1,.35);add(PAP,wd("5.6","note"),.2);add(DH,at("5.7"),.3)
engine(at("5.10"),end("5.14")+1,.07);T3(at("5.10")+.3,g=.5,pan=0.)
CUE["s4"]=at("5.11")-.05;big(CUE["s4"],.9);taps(at("5.12")+.2,.6);hb(at("5.13"),end("5.13"),.45,.8)
# 6 MURDA-GHAR
add(buzzl(3.),at("6.1"),.06);CUE["lo0"]=wd("6.3","tube")+.3
add(chain(.9,1.8),at("6.4")+.2,.4);CUE["kat"]=[wd("6.4","kat",k) for k in range(3)]
for u in CUE["kat"]:add(crack(1.,.4),u,.5)
CUE["s5"]=at("6.5")-.05;rise(CUE["s5"],2.4,.25);big(CUE["s5"],1.);add(chain(.6,2.),at("6.5")+1.5,.25)
CUE["lo1"]=at("6.8")-.1;CUE["khoon"]=wd("6.8","moRne") if "moRne" in BY["6.8"]["ro"] else wd("6.8","morne");add(crack(1.2,.6),CUE["khoon"],.5)
CUE["cheekh"]=at("6.9");add(scream(1.0),CUE["cheekh"]+.2,.5);add(thud(),CUE["cheekh"]+1.2,.7);CUE["blk"]=CUE["cheekh"]+1.25
drips(at("6.10")+1,end("6.10"),.18)
# 7 REGISTER
add(PAP,at("7.1")+1.5,.2);add(PAP,at("7.2"),.15);add(BASS,at("7.3"),.35);sw(at("7.7"),.12,5)
water(at("7.9"),end("7.12"),.05);add(BASS,wd("7.10","khambe"),.3)
# 8 JHOOTI JEET
add(chain(.5,1.),at("8.3"),.25);fire(wd("8.4","aag")-.2,wd("8.4","shaam"),.07)
for k in range(10):add(chirp(),at("8.5")+k*.9,.05,.4)
CUE["khirki"]=at("8.6");add(DH,at("8.6")+.5,.3);add(WH,at("8.7"),.15)
CUE["horn"]=wd("8.8","horn");add(horn(1.8),CUE["horn"],.35,-.3);engine(at("8.9"),end("9.4")+.5,.08)
CUE["s6"]=at("8.9")-.05;big(CUE["s6"],.85)
# 9 AAKHRI SAFAR
CUE["s7"]=wd("9.3","aur")-.05;rise(CUE["s7"],2,.2);big(CUE["s7"],1.);hb(at("9.4"),end("9.4")+1,.45,.8)
CUE["pul"]=at("9.5");add(thud(.7),wd("9.5","jhatke"),.5);add(PAP,wd("9.6","note"),.15)
CUE["palta"]=at("9.8");add(BASS,end("9.8")+.3,.6);CUE["sab"]=[end("9.8")+.4+.6*k for k in range(3)]
for u in CUE["sab"]:add(BASS,u,.4);add(tap(),u,.3)
water(at("9.10"),end("9.12")+1,.06)
# 10 NEHAR
water(at("10.1"),end("10.13"),.08);add(splash(2.),wd("10.4","paani"),.4);add(chain(.4,1.2),wd("10.4","zanjeer"),.35)
CUE["bike"]=wd("10.5","motorcycle");engine(CUE["bike"],end("10.8"),.05,62)
CUE["s8"]=at("10.9")-.05;big(CUE["s8"],.9);add(splash(1.5),wd("10.9","kooda"),.4);CUE["under"]=at("10.10");hb(at("10.10"),end("10.10"),.5,.7)
add(splash(1.2),wd("10.11","saans"),.35);add(BASS,wd("10.11","saya"),.45);taps(wd("10.12","thapki")+.1,.6,.62,3,.0)
# 11 BASTI LAL SHAH
engine(at("11.1"),end("11.2")+1,.06);for_=None
for k in range(6):add(chirp(),at("11.3")+k*1.2,.04,-.3)
CUE["amma"]=wd("11.5","cheekh");add(scream(1.4,.6),CUE["amma"]+.25,.25)
CUE["khamosh"]=end("11.6")+.05
CUE["roshni"]=wd("11.10","roshni")-.1;add(fx("magic/magic-transition-sweep.mp3"),CUE["roshni"],.3);add(fx("magic/fairy-magic-sparkle.mp3"),wd("11.10","aankhein"),.2)
add(coo(),wd("11.11","kabootar"),.35)
for k in range(8):add(chirp(),at("11.11")+k*.7,.05,.3)
# 12 QEEMAT
water(at("12.1"),end("12.1"),.05);add(BASS,at("12.2")+3,.3);add(DH,end("12.2")-1.5,.25);CUE["end"]=end("12.5")
# ---- mahol: hawa + drone
w=bp(r.normal(size=N),160,700);w*=.65+.35*np.sin(2*np.pi*t/7.3);w=nrm(w)
def seg(L_,f=.5):
    y=np.zeros(N)
    for a,b,g in L_:y=np.maximum(y,g*np.clip(np.minimum((t-a)/f+1e-9,(b-t)/f),0,1))
    return y
e=at;Q=CUE
wg=seg([(0,Q["s0"],.1),(e("2.1"),end("2.9"),.08),(e("3.1"),end("3.10"),.1),(e("5.10"),end("5.15"),.08),(e("6.3"),end("6.10"),.1),(e("8.6"),end("9.12"),.1),(e("10.1"),end("10.13"),.06)])
Lc+=w*wg;Rc+=np.roll(w,4000)*wg
dr=(np.sin(2*np.pi*52*t)+.7*np.sin(2*np.pi*55.3*t+.4)+.4*np.sin(2*np.pi*78*t))/2.1
dg=seg([(0,Q["s0"],.12),(e("3.5"),end("3.9"),.13),(e("5.10"),end("5.13"),.12),(e("6.4"),end("6.9"),.15),(e("8.8"),end("9.4"),.13),(e("10.9"),end("10.12"),.12)],.4);Lc+=dr*dg;Rc+=dr*dg
# ---- EK background music poori video mein (copyright-free mixkit), dialogue par neeche, khooni lamhe aur khatme se pehle band
du=np.convolve(VO[::480],np.ones(40)/40,"same");du=np.interp(np.arange(N),np.arange(len(du))*480,1-.55*np.clip(du/.05,0,1))
x=load(P+"music/mixkit/dark-unforgiven.mp3");x/=np.sqrt((x**2).mean())/.12;k=int(3*SR)
while len(x)<N:
    y=load(P+"music/mixkit/dark-unforgiven.mp3");y/=np.sqrt((y**2).mean())/.12;z=np.zeros(len(x)+len(y)-k);z[:len(x)]=x;z[len(x)-k:len(x)]*=np.linspace(1,0,k);y[:k]*=np.linspace(0,1,k);z[len(x)-k:]+=y;x=z
x=x[:N].copy()
mg=.34*(1-seg([(Q["s1"]-1.6,Q["s1"]+.4,1),(Q["s2"]-1.8,Q["s2"]+.6,1),(Q["lo0"]-.3,Q["blk"]+2.5,1),(Q["s6"]-1.6,Q["s6"]+.4,1),(Q["palta"]-.5,Q["sab"][-1]+1,1),(Q["khamosh"]-.5,Q["roshni"]-1,.8)],.6))
fi=np.minimum(1,t/2.);fo=np.clip((DUR-t)/2.5,0,1)
Lc+=x*mg*du*fi*fo;Rc+=x*mg*du*fi*fo
