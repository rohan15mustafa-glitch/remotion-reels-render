S_=lambda s:np.arange(int(s*SR))/SR
def ghis(s=.42,g=1.):
    q=S_(s);return nrm(bp(r.normal(size=len(q)),700,5200)*np.sin(np.pi*q/s)**.8*(.7+.3*np.sin(2*np.pi*47*q)))*g
def step(g=1.):return rev(hoof(.12)*g,.6,.15,1800)
def steps(a,b,per,g,pan=0.):
    q=a
    while q<b:add(step(),q,g*r.uniform(.8,1.1),pan);q+=per*r.uniform(.94,1.06)
def hum(s,g=1.,lp=1500):      # lori, apni dhun
    N_=(392,440,392,330,349,330,294,262,294,330,294,262);q=S_(s);y=np.zeros(len(q));d=.62;ph=0.
    f=np.array([N_[int(u/d)%12] for u in q[::480]],float);f=np.interp(np.arange(len(q)),np.arange(len(f))*480,np.convolve(np.pad(f,8,"edge"),np.ones(9)/9,"same")[8:-8]);f=f*.5*(1+.012*np.sin(2*np.pi*5.2*q))
    ph=2*np.pi*np.cumsum(f)/SR;y=np.sin(ph)+.5*np.sin(2*ph)+.22*np.sin(3*ph)+.1*np.sin(4*ph);e=.55+.45*np.abs(np.sin(np.pi*q/d))**.5
    k=int(.5*SR);w=np.ones(len(q));w[:k]=np.linspace(0,1,k);w[-k:]=np.linspace(1,0,k);return rev(nrm(bp(y*e*w,160,lp)),1.3,.3)*g
def ring(g=1.):
    q=S_(1.5);y=sum(np.sin(2*np.pi*f*q) for f in(880,1108,1318))*((q*9%1)<.55)*((q%.75)<.5);return rev(nrm(bp(y,600,4000)),.5,.12)*g
def chirp():
    q=S_(r.uniform(.07,.14));return np.sin(2*np.pi*(r.uniform(2600,4200)*q+r.uniform(-9000,9000)*q*q))*np.sin(np.pi*q/q[-1])
def latch():return rev(nrm(np.r_[hoof(1.),np.zeros(2600),hoof(1.4)]),1.,.3,5000)
buzz=fx("wrong/system-beep-fail.mp3",.9);PAP=fx("slide/paper-slide.mp3");GL=fx("suspense/glass-hit-suspense.mp3",1.6);MB=fx("suspense/mystery-bass.mp3");TK=fx("suspense/tick-tock-clock.mp3");DH=fx("impact/deep-heartbeat-impact.mp3")
def big(q,g=.85):add(HIT,q-.03,g);add(BIG,q,g*.45);add(bp(nrm(np.diff(np.pad(breath(1.1,1.5,.9),(1,0)))),500,6000),q,g*.16)
def hb(a,b,g=.45,per=.95):
    q=a
    while q<b:add(HB,q,g);q+=per;per=max(.5,per*.97)

def tk_(g=1.,f=1.):      # ungli ka pora lakri par: kahani ka ishara
    n=int(.22*SR);q=np.arange(n)/SR
    return rev((np.sin(2*np.pi*430*f*q)*np.exp(-q*55)+.6*np.sin(2*np.pi*1180*f*q)*np.exp(-q*95)+.35*bp(nz(.22)[:n],1800,7000)*np.exp(-q*190)+.5*np.sin(2*np.pi*120*q)*np.exp(-q*40))*g,1.5,.42,3200)
def taks(a,b,per=.62,g=.3,p0=-.8,p1=.8):
    q=a;k=0
    while q<b:
        add(tk_(1,1+.05*(k%3)),q,g,p0+(p1-p0)*min(1,(q-a)/max(.1,b-a)));q+=per;k+=1
def words3(i,g=.42):
    for u in BY[i]["w"][-3:]:add(tk_(),u+.02,g,r.uniform(-.5,.5))
def churi(g=1.):
    y=np.zeros(int(1.6*SR))
    for _ in range(14):
        q=S_(.5);f=r.uniform(2300,5200);x=(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.53*q))*np.exp(-q*r.uniform(14,30));i=int(r.uniform(0,.7)*SR);y[i:i+len(x)]+=x
    return rev(nrm(y),1.2,.3,7000)*g
def click(g=1.):return rev(nrm(np.r_[hoof(1.)[:2400],np.zeros(900),hoof(1.2)[:2600]]),.5,.2,5000)*g
def shutter(s=1.4):return nrm(bp(nz(s)*(.4+.6*(np.sin(2*np.pi*23*S_(s)[:len(nz(s))])>0)),200,3200)*np.hanning(int(s*SR)))
def match_():q=S_(.9);return nrm(bp(nz(.9)[:len(q)],1800,8000)*(np.exp(-((q-.12)/.07)**2)+.35*np.exp(-np.maximum(0,q-.2)*5)*(q>.2)))
def dhol(a,b,g=.3):
    q=a;k=0;P_=(1,0,.6,.6,1,0,.7,0)
    while q<b:
        h=P_[k%8]
        if h:
            z=S_(.35);lo=np.sin(2*np.pi*(75+45*np.exp(-z*30))*z)*np.exp(-z*13);hi=np.sin(2*np.pi*310*z)*np.exp(-z*36)+.5*bp(nz(.35)[:len(z)],900,5000)*np.exp(-z*60)
            add(rev((lo if k%4==0 else .5*lo+.7*hi)*h,.5,.15),q,g,.15*(-1)**k)
        q+=.21;k+=1
# 0
add(TK[:int(min(len(TK)/SR,4)*SR)],.1,.08);taks(wd("0.2","mera"),end("0.2")+.2,.55,.2);hb(at("0.3"),end("0.5"),.42);sw(at("0.4"),.16,5);add(breath(1.2),end("0.5")-.2,.2,.4)
CUE["s0"]=end("0.6")+.12;rise(CUE["s0"],2.4,.22);big(CUE["s0"],.9)
# 1
add(PAP,at("1.12"),.2);add(BASS,at("1.8")+1.6,.35);sw(at("1.7"),.12,5);sw(at("1.8")+1.,.15);add(creak(1.1,150),at("1.9")-.7,.2);taks(wd("1.13","tak"),wd("1.13","tak",2)+.3,.42,.3);sw(at("1.15"),.15,6)
CUE["s1"]=wd("1.16","chooriyan")-.12;add(churi(),CUE["s1"],.5);big(CUE["s1"],.6)
# 2
add(shutter(),at("2.1")-.9,.22);add(click(),at("2.1")+1.2,.2);add(PAP,at("2.3")+.5,.18);sw(at("2.3b"),.1,5);add(BASS,at("2.4"),.25);words3("2.5",.5)
CUE["t1"]=BY["2.5"]["w"][:3];taks(at("2.6"),end("2.6")+.3,.8,.2);add(tk_(),end("2.7")-.2,.55,.4);add(buzz,at("2.8"),.07)
CUE["lo1"]=end("2.8")+.05;CUE["s2"]=CUE["lo1"]+.84;add(click(),CUE["lo1"]+.42,.35);rise(CUE["s2"],1.6,.14);big(CUE["s2"],.95);sw(at("2.9")+2,.18,6);add(breath(1.6,.5,.9),wd("2.9","haath"),.2)
CUE["lo2"]=at("2.10")-.15;add(click(),CUE["lo2"]+.42,.3);add(BASS,at("2.11")+1.,.4);sw(wd("2.11","andar"),.17)
# 3
add(shutter(1.),at("3.1")-1.1,.2);add(PAP,at("3.4")+.2,.16);add(BASS,end("3.4")-.4,.35);taks(at("3.7")+2,end("3.7"),.16,.06);add(BASS,at("3.8")+1,.35);add(hoof(1.)*.6,end("3.8")-.5,.3);sw(at("3.9"),.15,7)
for k in(0,1):add(ring(),at("3.11")-1.5+k*.75,.08)
add(BASS,at("3.13")+2,.25);sw(at("3.13"),.1,5);add(click(),at("3.15")+.2,.15);CUE["s3"]=BY["3.15"]["w"][-1];add(tk_(1.2),CUE["s3"],.8);add(HIT,CUE["s3"]+.02,.25)
# 4  (2 dafa khaali tayyari, phir asal)
add(TK[:int(min(len(TK)/SR,end("4.2")-at("4.1"))*SR)],at("4.1")+1,.07);hb(at("4.2"),end("4.2")+.4,.45);rise(end("4.2")+.5,3.,.2);x=bp(nz(1.),200,900)*(np.sin(2*np.pi*34*S_(1.))>0);add(nrm(x)*np.hanning(len(x)),at("4.3")-.1,.1)
add(BASS,at("4.5"),.4);sw(at("4.5"),.15,6);hb(at("4.6"),wd("4.7","nabz"),.4,1.1);CUE["s4"]=wd("4.7","nabz")-.03;add(HB,CUE["s4"],1.);add(HB,CUE["s4"]+.5,1.);big(CUE["s4"],.65);add(step(3.),at("4.8")+.2,.5)
taks(end("4.8")+.3,at("4.9")-.1,.45,.35,0,0);sw(at("4.10"),.17,6);taks(at("4.10")+2,end("4.11")+.4,.5,.3,0,0)
CUE["s5"]=at("4.12")-.1;big(CUE["s5"],1.);sw(at("4.12")+1.5,.2,6);add(rumble(5),at("4.12")+1,.25);CUE["hand"]=at("4.13")+1.8;add(creak(1.4,120),CUE["hand"],.3);add(creak(.9,160),CUE["hand"]+1.8,.25);taks(wd("4.13","baalisht"),end("4.13")+.2,.5,.3);add(WH,at("4.14"),.2);add(WH,at("4.14")+1,.18)
# 5
add(WH,at("5.1")-.2,.2);add(step(2.),end("5.1")-.2,.3);add(BASS,at("5.3")-.1,.5);sw(at("5.3"),.15,6);add(DH,at("5.4")+.6,.35);CUE["yaad"]=at("5.5")-.7;add(WH,CUE["yaad"],.14)
add(TK[:int(min(len(TK)/SR,end("5.9")-at("5.8"))*SR)],at("5.8"),.06);add(BASS,end("5.9")+.2,.6);hb(at("5.10"),end("5.10"),.3,1.2);add(DH,at("5.12")-.2,.4);add(TK[:int(min(len(TK)/SR,4)*SR)],at("5.13"),.1);sw(at("5.15"),.16,7);add(BASS,at("5.16")+2,.3)
# 6
steps(at("6.1")-.2,end("6.1"),.3,.14);steps(wd("6.2","main"),end("6.2"),.6,.11);add(BASS,at("6.2c"),.3);sw(at("6.4"),.16,7);add(creak(1.2,130),wd("6.4","sar"),.2);add(BASS,at("6.5b")+.3,.25)
add(shutter(1.3),at("6.6")+.6,.22);CUE["s6"]=wd("6.6","khaali")-.05;add(BIG,CUE["s6"],.45);add(HIT,CUE["s6"],.35);sw(at("6.7"),.16,7)
CUE["lo3"]=at("6.8")-.1;add(click(),CUE["lo3"]+.42,.35);taks(wd("6.8","tak")-.5,end("6.8")+.6,.3,.4,-.9,.9);taks(at("6.9"),at("6.10")-1.2,.43,.22,.9,-.9);steps(at("6.9"),end("6.9"),.36,.12);hb(at("6.9"),end("6.9"),.35)
add(breath(1.4,.5,1.),end("6.10")-.1,.3);add(HB,at("6.11"),.5);add(HB,at("6.11")+1.2,.5)
add(match_(),wd("6.12","pehli")+.3,.22);add(match_(),wd("6.12","doosri")+.3,.22);CUE["fire"]=wd("6.12","jal")-.05;add(match_(),CUE["fire"]-.15,.4)
CUE["s7"]=at("6.13")-.05;big(CUE["s7"],.85);CUE["jaw"]=wd("6.13","khulta")-.1;add(creak(2.4,90),CUE["jaw"]-.4,.5);add(nrm(bp(breath(3.,1.1,1.)+breath(3.,.7,1.),200,5000)),CUE["jaw"],.35);rise(end("6.13")+.4,3.,.25);CUE["out"]=end("6.13")+.5;add(HIT,CUE["out"],.8);add(BIG,CUE["out"],.4)
# 7
for k in range(3):add(ring(),at("7.1")-1.2+k*1.5,.13)
add(BASS,end("7.1")-.5,.45);sw(at("7.2"),.16,6);taks(at("7.4")+1.5,end("7.4")+.4,.6,.16,-.6,.2);hb(at("7.4"),end("7.8"),.42,.85);CUE["mat"]=at("7.8");add(DH,at("7.8")-.1,.5);words3("7.9",.3)
taks(end("7.8")+.3,at("7.9")-.1,.4,.3);q=S_(1.6);add(np.sin(2*np.pi*420*q)*((q*2.2%1)<.5)*.5,end("7.9")+.1,.06)
# 8
steps(at("8.1")-.3,end("8.1"),.27,.22);add(breath(.8),at("8.1")+3,.12);add(breath(.8),at("8.1")+6,.12);add(creak(1.2,140),at("8.2")+.2,.25);add(BASS,wd("8.2","seedhi"),.35);sw(wd("8.2","seedhi"),.12,4);add(knock(.5),at("8.5")+3.5,.25);add(BASS,end("8.5")-1.2,.25)
# 9
dhol(at("9.1")-1.4,at("9.2"),.3);dhol(at("9.2"),at("9.3"),.13);dhol(at("9.3"),at("9.4")-.25,.34)
CUE["s8"]=wd("9.5","foran")-.02;add(DH,CUE["s8"],.7);add(HIT,CUE["s8"],.55)
CUE["fl"]=[end("9.5")+2.0+.85*k for k in range(3)]
for u in CUE["fl"]:add(BASS,u,.55);add(tk_(),u,.6)
add(DH,at("9.6")+.3,.6);sw(end("9.6"),.2,6);add(breath(1.4,.5,.9),end("9.7")-.3,.2);x=rumble(6);add(x,at("9.8")-.3,.28);words3("9.8",.6)
# 10
add(BASS,at("10.1")+4,.3);add(BASS,end("10.1")-1.4,.45);sw(at("10.2"),.17,7);add(BASS,wd("10.2","jhuka"),.45);q=S_(.6);add(rev(np.sin(2*np.pi*(1100+700*np.exp(-q*30))*q)*np.exp(-q*22),1.8,.5),end("10.3")-.3,.2);add(PAP,at("10.4")+1.5,.2)
taks(wd("10.6","meri"),end("10.6"),.17,.08);sw(at("10.8"),.17,8);add(BASS,wd("10.8","muft"),.5);hb(at("10.10")-1,end("10.11"),.45);taks(at("10.10")-.9,at("10.10")-.1,.28,.3)
add(BASS,at("10.10")+1.5,.4);taks(end("10.10")+.3,at("10.11")-.2,.45,.5,.8,-.2);CUE["s9"]=end("10.11")+.75;rise(CUE["s9"],2.6,.24);big(CUE["s9"],1.)
# mahol
def env(pts):p=sorted(pts);return np.interp(t,[a for a,_ in p],[b for _,b in p])
w=bp(r.normal(size=N),160,700);w*=.65+.35*np.sin(2*np.pi*t/7.3);w=nrm(w);e=lambda i,d=0:at(i)+d;Q=CUE
def seg(L_,f=.5):      # (shuru, aakhir, taqat)
    y=np.zeros(N)
    for a,b,g in L_:y=np.maximum(y,g*np.clip(np.minimum((t-a)/f+1e-9,(b-t)/f),0,1))
    return y

wg=seg([(0,Q["s0"],.12),(e("2.1")-1,e("2.11"),.07),(e("4.1"),e("4.12"),.07),(e("4.13"),end("4.15"),.16),(e("6.1")-.5,end("6.2c"),.12),(e("6.6"),end("6.15"),.1),(e("7.1")-1,end("7.9"),.12),(e("8.1")-.8,e("8.2"),.2),(e("9.8"),end("10.3"),.14),(e("10.6"),Q["s9"],.09)])
Lc+=w*wg;Rc+=np.roll(w,4000)*wg
hz=(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.3*np.sin(2*np.pi*300*t))*(.8+.2*np.sin(2*np.pi*.7*t));hg=seg([(e("2.1"),Q["lo1"]+.4,.012),(e("2.10")+.5,end("2.11"),.012),(e("3.8"),end("3.9"),.01),(e("4.1"),e("4.12")-1.4,.013),(e("6.3"),Q["lo3"]+.3,.012)],.1);Lc+=hz*hg;Rc+=hz*hg
dr=(np.sin(2*np.pi*52*t)+.7*np.sin(2*np.pi*55.3*t+.4)+.4*np.sin(2*np.pi*78*t))/2.1
dg=seg([(0,Q["s0"],.13),(e("1.7"),end("1.8"),.07),(e("1.13"),end("1.15"),.08),(e("2.4"),Q["lo1"],.1),(e("2.9"),end("2.11"),.13),(e("3.8"),end("3.9"),.1),(e("4.4"),e("4.12")-1.7,.11),(e("4.12"),end("4.15"),.15),(e("5.3"),e("5.5"),.07),(e("5.10"),end("5.12"),.08),(e("6.3"),end("6.5b"),.1),(e("6.6"),end("6.12"),.13),(e("6.13"),Q["out"],.18),(e("7.1"),end("7.9"),.13),(e("8.2"),end("8.4"),.06),(e("9.5"),end("9.8"),.13),(e("10.1"),end("10.3"),.1),(e("10.8"),Q["s9"]-.7,.13)],.4);Lc+=dr*dg;Rc+=dr*dg
du=np.convolve(VO[::480],np.ones(40)/40,"same");du=np.interp(np.arange(N),np.arange(len(du))*480,1-.6*np.clip(du/.05,0,1))
def mus(f,a,b,g,fi=1.5,fo=1.2):
    x=load(P+"music/mixkit/"+f+".mp3");x/=np.sqrt((x**2).mean())/.12;n=int((b-a)*SR);k=int(2*SR)
    while len(x)<n:
        y=x.copy();z=np.zeros(len(x)+len(y)-k);z[:len(x)]=x;z[len(x)-k:len(x)]*=np.linspace(1,0,k);y[:k]*=np.linspace(0,1,k);z[len(x)-k:]+=y;x=z
    x=x[:n].copy();i,o=int(fi*SR),int(fo*SR);x[:i]*=np.linspace(0,1,i);x[-o:]*=np.linspace(1,0,o);s=int(a*SR);x=x[:N-s]*g;d=du[s:s+len(x)];Lc[s:s+len(x)]+=x*d;Rc[s:s+len(x)]+=x*d

mus("horror-piano",e("1.1")-.6,e("1.6"),.4);mus("mystery-fragments-of-bangkok",e("1.6"),Q["s1"]-.1,.45,1.5,.2);mus("mystery-echoes",e("2.1")-.6,e("2.4"),.42);mus("dark-unforgiven",e("2.9")+2,end("2.11")+.8,.45);mus("mystery-fragments-of-bangkok",e("3.1")-.5,e("3.8"),.42);mus("dark-unforgiven",e("3.8"),e("3.10"),.42);mus("sad-fallen",e("3.10"),e("3.15"),.4)
mus("mystery-echoes",e("4.1"),end("4.2")+.2,.45,1.5,.3);mus("horror-piano",e("4.4"),Q["s4"]-.5,.42,1.5,.3);mus("dark-vampires-in-the-city",e("4.12")+1.5,end("4.15")+.8,.5);mus("sad-fallen",e("5.4"),e("5.10")-1.2,.55);mus("horror-piano",e("5.10"),e("5.12")-1.3,.45,.6,.4);mus("sad-fallen",e("5.13")+2,end("5.16")+.6,.48)
mus("dark-unforgiven",e("6.1")-.6,e("6.3"),.46);mus("mystery-echoes",e("6.3"),e("6.6"),.45);mus("horror-piano",e("6.6")+3,Q["lo3"],.42,1,.2);mus("dark-unforgiven",e("6.8")+1,end("6.9")+.3,.5,1,.4);mus("dark-vampires-in-the-city",e("6.13")+.3,Q["out"],.55,.3,.1);mus("sad-fallen",e("6.14")+2,end("6.15")+.7,.42)
mus("mystery-echoes",e("7.1")+.5,e("7.5"),.45);mus("dark-vampires-in-the-city",e("7.5"),e("7.8")-.3,.5,.4,.2);mus("dark-unforgiven",e("8.1")-.8,e("8.2"),.6);mus("sad-fallen",e("8.3"),end("8.9b")+.8,.5);mus("sad-fallen",e("9.6")+.5,end("9.8")+.8,.6,.6,1.);mus("horror-piano",e("10.1")-.3,e("10.6"),.46);mus("mystery-fragments-of-bangkok",e("10.6"),e("10.8"),.45);mus("dark-unforgiven",e("10.8"),e("10.10")-.9,.5,1,.6)
