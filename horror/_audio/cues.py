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
# 0 jhalak
hb(.1,end("0.4"),.42);sw(at("0.2"),.15,6);add(breath(1.2),end("0.3")+.1,.16,.4)
CUE["s0"]=end("0.5")+.05;rise(CUE["s0"],2.2,.2);big(CUE["s0"],.8)
# 1
for _ in range(16):add(chirp(),at("1.1")+r.uniform(0,9),.025,r.uniform(-.7,.7))
steps(at("1.3"),end("1.3"),.5,.12);add(ring(.5),at("1.3")+3.4,.12);sw(at("1.6"),.12);add(BASS,at("1.8")+1.2,.35);sw(at("1.8")+1,.14)
# 2 ghis = ishara
q=wd("2.1","ghis")-.05
while q<end("2.2")+.25:add(ghis(),q,.2,.25);q+=.62
add(HB,at("2.3")+.2,.45);add(HB,end("2.3")+.5,.5);add(HB,end("2.3")+1.4,.55);CUE["s1"]=at("2.4")-.02;big(CUE["s1"],.8)
sw(at("2.7"),.1);add(BASS,at("2.10"),.3);steps(at("2.13"),at("2.13")+2.4,.62,.1)
CUE["s2"]=wd("2.14","qadam")+.1;add(rumble(2.6),CUE["s2"]-1.4,.35);big(CUE["s2"],.72);add(step(3.),CUE["s2"],.4)
for k in range(3):add(latch(),at("2.15")+3.1+k*1.,.16)
# 3
steps(at("3.1")-.5,at("3.1")+3.5,.5,.12);CUE["b1"]=wd("3.2","laal");add(buzz,CUE["b1"],.16)
CUE["b2"]=[wd("3.3","laal")]+[wd("3.3","paanch")+.5*k for k in range(5)]
for u in CUE["b2"]:add(buzz,u,.13)
add(PAP,at("3.7"),.2);CUE["st1"]=wd("3.7","dadi");CUE["st2"]=wd("3.7","gawah")
for u in(CUE["st1"],CUE["st2"]):add(step(2.),u,.25)
sw(at("3.8"),.14);add(BASS,at("3.11"),.4);sw(at("3.11"),.14)
add(ring(),at("3.12")-.9,.1);add(MB,at("3.13"),.16);sw(at("3.14"),.16,6);add(BASS,wd("3.15","dadi"),.5);sw(wd("3.15","dadi"),.2)
# 4
fire(at("4.1")-.5,end("4.4"),.03);add(GL,wd("4.3","teen"),.1);add(GL[:int(.8*SR)],at("4.4")+.6,.06);add(creak(1.1,140),wd("4.5","darwaza"),.2);fire(at("4.5"),end("4.17"),.018)
sw(at("4.7"),.12,6);add(PAP,wd("4.8","khaali") ,.2);add(BASS,end("4.8"),.4);add(WH,end("4.10")-1.4,.18);sw(at("4.12"),.14,5);sw(at("4.14"),.16,6);add(BASS,at("4.15"),.35);add(BASS,at("4.17")+1.2,.35);sw(at("4.17"),.15,7)
CUE["nakhun"]=at("4.18")-.6;x=nrm(bp(nz(3.4),1800,6500)*(.5+.5*(np.sin(2*np.pi*17*S_(3.4))>0)));add(x*np.hanning(len(x)),CUE["nakhun"],.09,.3);hb(at("4.18"),at("4.19")-.1,.4)
add(knock(.5),at("4.19")-.5,.35)
# 5
add(TK[:int(min(len(TK)/SR,end("5.3")-at("5.2"))*SR)],at("5.2")+1,.09);hb(at("5.4"),at("5.6")-.2,.42);sw(at("5.4"),.16,5)
CUE["s3"]=wd("5.7","laltain")-.05;rise(CUE["s3"],2.4,.18);big(CUE["s3"],.7);add(WH,at("5.8")+2.4,.14)
steps(at("5.10")+.5,end("5.10")+.4,.27,.2);add(breath(.8),at("5.10")+1.5,.1);add(creak(.8,170),wd("5.10","darwaza"),.25)
add(BASS,at("5.11")-.2,.5);add(rumble(5),at("5.11"),.16);add(rip(1.3),wd("5.12","parat"),.1);add(rip(1.1),wd("5.12","dheere"),.08);add(rip(.9),at("5.13"),.1)
add(DH,at("5.14")-.1,.4);sw(at("5.14"),.2,5);add(BASS,wd("5.15","muskuraya"),.6)
CUE["khara"]=at("5.16");add(rumble(end("5.16")-at("5.16")),at("5.16"),.4);CUE["s4"]=wd("5.16","jabra")+.1;rise(CUE["s4"],3,.28);big(CUE["s4"],1.);CUE["s4b"]=end("5.16")+.2;add(nrm(bp(breath(2.2,1.2,1.)+breath(2.2,.8,1.),300,5000)),CUE["s4b"]-.1,.35);add(HIT,CUE["s4b"],.6)
# 6
for _ in range(34):add(chirp(),at("6.1")-.6+r.uniform(0,at("6.5")-at("6.1")),.035,r.uniform(-.8,.8))
CUE["lori"]=wd("6.4","gungunayi");add(hum(6.),CUE["lori"],.1);fire(at("6.4"),end("6.8"),.016);sw(at("6.8"),.14,6);add(BASS,end("6.8")-.4,.4)
add(creak(1.,150),end("6.10")-.8,.2);steps(at("6.11"),at("6.11")+1.6,.7,.08);sw(at("6.11")+2,.16,6);steps(end("6.12")-1.4,end("6.12"),.7,.07);add(BASS,at("6.13")+2,.4);add(HB,at("6.15")-.6,.6);add(BASS,at("6.15"),.6);sw(at("6.15"),.18);steps(at("6.16")-.2,end("6.16"),.42,.15)
# 7
add(WH,at("7.1"),.14);steps(at("7.3"),end("7.3"),.75,.1);add(BASS,at("7.4")+1.6,.6);sw(at("7.4")+1.6,.18,5);add(BASS,at("7.6"),.35);sw(at("7.6"),.14,7);add(creak(1.6,110),at("7.9")-1.1,.3);CUE["kundi"]=wd("7.9","kundi");add(latch(),CUE["kundi"],.5);add(BIG,CUE["kundi"]+.15,.25)
CUE["neeche"]=end("7.12")+.1;add(rumble(3.4),end("7.12")-.8,.3);hb(end("7.12")-.4,at("8.1")-.4,.5);add(breath(1.2),CUE["neeche"]+.3,.2)
# 8
for k in(0,1):add(ring(),at("8.1")-1.2+k*1.5,.13)
CUE["palta"]=at("8.4");add(DH,wd("8.4","gawah")-.05,.5);CUE["yaad"]=at("8.5");add(BASS,at("8.5")-.1,.6);CUE["s5"]=at("8.6")-.03;big(CUE["s5"],.75)
add(rip(.9),wd("8.7","parat"),.14);add(rip(.8),wd("8.7","parat",1),.12);sw(wd("8.7","parat"),.18,6);add(BASS,at("8.9"),.4)
# 9
steps(at("9.1")-.3,at("9.1")+2.,.27,.18);add(latch(),wd("9.1","kundi"),.2);add(creak(1.4,120),end("9.1")-1.4,.28);sw(at("9.2"),.15,6);add(BASS,at("9.3"),.3);add(buzz,wd("9.4","nahi"),.16);CUE["b3"]=wd("9.4","nahi");add(BASS,CUE["b3"]+.1,.5)
add(creak(1.,150),wd("9.5","darwaza"),.2);add(BASS,wd("9.5","ammi"),.5);sw(wd("9.5","ammi"),.16,6)
CUE["cut96"]=[at("9.6")]+[wd("9.6","phir",k) for k in range(5)]
for u in CUE["cut96"][1:]:add(BASS,u-.05,.35)
add(DH,at("9.7")+1.6,.3);sw(at("9.8"),.12);add(WH,at("9.9"),.16);add(BASS,wd("9.9","khaali"),.5);sw(wd("9.9","khaali"),.18,5)
CUE["hum"]=end("9.10")-2.2;add(hum(at("9.12")-CUE["hum"]+1.5,1.,650),CUE["hum"],.15);CUE["s6"]=at("9.11")+.9;add(MB,at("9.11"),.25);add(breath(1.5),at("9.12")+3.6,.14);add(BASS,at("9.14")-.1,.45)
# 10
add(MB,at("10.1")+5,.14);CUE["b4"]=[wd("10.2","paanch")+.42*k for k in range(5)]
for u in CUE["b4"]:add(buzz,u,.12)
add(BASS,end("10.2"),.5);sw(at("10.3"),.16,6);add(BASS,at("10.4"),.4);sw(at("10.5"),.18,7);hb(at("10.5")+2,end("10.6"),.4)
CUE["s7"]=end("10.6")+.55;rise(CUE["s7"],3.,.22);big(CUE["s7"],1.)
# mahol
def env(pts):p=sorted(pts);return np.interp(t,[a for a,_ in p],[b for _,b in p])
w=bp(r.normal(size=N),160,700);w*=.65+.35*np.sin(2*np.pi*t/7.3);w=nrm(w);e=lambda i,d=0:at(i)+d;Q=CUE
def seg(L_,f=.5):      # (shuru, aakhir, taqat)
    y=np.zeros(N)
    for a,b,g in L_:y=np.maximum(y,g*np.clip(np.minimum((t-a)/f+1e-9,(b-t)/f),0,1))
    return y
wg=seg([(0,Q["s0"],.12),(e("1.1")-1,e("1.8"),.06),(e("2.1")-1,e("2.13")+1.4,.12),(e("2.15"),end("2.15"),.12),(e("3.12"),end("3.15"),.1),(e("4.6"),end("4.10"),.12),(e("5.8"),end("5.9"),.14),(e("5.10"),e("5.16")+3,.2),(e("6.10"),end("6.14"),.06),(e("7.1")-1,e("7.12"),.18),(e("9.1")-.8,end("9.3"),.2),(e("9.8"),end("9.14")+.6,.18),(e("10.5"),Q["s7"],.1)])
Lc+=w*wg;Rc+=np.roll(w,4000)*wg
# jheengur (raat)
jn=np.sin(2*np.pi*4100*t)*(np.sin(2*np.pi*31*t)>0)*(np.clip(np.sin(2*np.pi*.83*t)*3,0,1))*.5+np.sin(2*np.pi*3650*t)*(np.sin(2*np.pi*27*t+1)>0)*(np.clip(np.sin(2*np.pi*.61*t+2)*3,0,1))*.4
jg=seg([(e("2.1")-1,e("2.3"),.014),(e("2.5"),e("2.13")+1.,.012),(e("2.15"),end("2.15"),.012),(e("3.12"),end("3.15")-2,.01),(e("4.1"),e("4.18")-.6,.008),(e("5.1"),e("5.4"),.01),(e("6.10"),end("6.12"),.007),(e("7.10"),e("7.12"),.01),(e("9.5"),end("9.7"),.007)]);Lc+=jn*jg;Rc+=np.roll(jn,900)*jg
dr=(np.sin(2*np.pi*52*t)+.7*np.sin(2*np.pi*55.3*t+.4)+.4*np.sin(2*np.pi*78*t))/2.1
dg=seg([(0,Q["s0"],.13),(e("1.6"),end("1.8"),.06),(e("2.2"),e("2.3"),.08),(e("2.7"),Q["s2"]-.7,.07),(e("3.8"),end("3.11"),.08),(e("3.13"),end("3.15"),.09),(e("4.6"),e("4.18")-.5,.08),(e("5.1"),e("5.5")-.1,.11),(e("5.8"),e("5.14")-1,.12),(e("5.15"),Q["s4"]-.5,.14),(e("6.6"),end("6.8"),.07),(e("6.10"),end("6.14"),.09),(e("7.4"),e("7.9")-.5,.08),(e("7.12"),Q["neeche"]+2,.12),(e("8.7"),end("8.9"),.11),(e("9.1"),end("9.5"),.1),(e("9.8"),end("9.14"),.12),(e("10.2"),Q["s7"]-.6,.12)],.4);Lc+=dr*dg;Rc+=dr*dg
du=np.convolve(VO[::480],np.ones(40)/40,"same");du=np.interp(np.arange(N),np.arange(len(du))*480,1-.6*np.clip(du/.05,0,1))
def mus(f,a,b,g,fi=1.5,fo=1.2):
    x=load(P+"music/mixkit/"+f+".mp3");x/=np.sqrt((x**2).mean())/.12;n=int((b-a)*SR);k=int(2*SR)
    while len(x)<n:
        y=x.copy();z=np.zeros(len(x)+len(y)-k);z[:len(x)]=x;z[len(x)-k:len(x)]*=np.linspace(1,0,k);y[:k]*=np.linspace(0,1,k);z[len(x)-k:]+=y;x=z
    x=x[:n].copy();i,o=int(fi*SR),int(fo*SR);x[:i]*=np.linspace(0,1,i);x[-o:]*=np.linspace(1,0,o);s=int(a*SR);x=x[:N-s]*g;d=du[s:s+len(x)];Lc[s:s+len(x)]+=x*d;Rc[s:s+len(x)]+=x*d
mus("mystery-fragments-of-bangkok",e("1.1")-.4,e("2.1")-.6,.45);mus("mystery-echoes",e("2.5"),e("2.13"),.45);mus("mystery-fragments-of-bangkok",e("3.1")-.5,e("3.8"),.42);mus("horror-piano",e("3.8"),e("3.15"),.42);mus("mystery-echoes",e("4.1"),e("4.6"),.4);mus("sad-fallen",e("4.6")-.6,e("4.13"),.5);mus("dark-unforgiven",e("4.13"),e("4.18")-.6,.45,1,.3)
mus("horror-piano",e("5.1"),e("5.4"),.4);mus("dark-unforgiven",e("5.8"),e("5.11")-.3,.6,.4,.3);mus("mystery-echoes",e("5.11"),e("5.14")-1.4,.45);mus("dark-vampires-in-the-city",e("5.15")+2,Q["s4"]-.4,.5,1,.1);mus("sad-fallen",e("6.1")-.5,e("6.6"),.42);mus("horror-piano",e("6.6"),e("6.15")-.9,.42);mus("sad-fallen",e("6.16"),e("7.9")-.9,.55);mus("mystery-echoes",e("7.10")+.5,e("7.12")+2,.3)
mus("horror-piano",e("8.7")-.3,end("8.9"),.5,.3,.5);mus("dark-unforgiven",e("9.1")-.6,e("9.4"),.48);mus("sad-fallen",e("9.5")+3,end("9.8"),.6);mus("mystery-echoes",e("9.9"),Q["hum"]+.5,.45);mus("sad-fallen",e("9.12"),end("9.14")+1.,.5);mus("mystery-fragments-of-bangkok",e("10.1")-.4,e("10.4")-.5,.4);mus("horror-piano",e("10.4"),Q["s7"]-1.2,.45,1,.2)
