import cv2,numpy as np,json,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
HERE=os.path.dirname(os.path.abspath(__file__));FONT=os.environ.get("CAPFONT","C:/Windows/Fonts/segoeuib.ttf")
FPS=24;N=1080;W,H=1920,816;BAR=132
D=json.load(open("data.json"));LIP=D["lip"];M=D["meta"]
C={k:np.load(f"c_{k}.npy") for k in("bilal","ammi","ghost","phone")};BG={k:np.load(f"c_{k}.npy") for k in("room","house","hand")};X0,X1=690,1990;HBG=np.load("c_handbg.npy");HFG=np.load("c_handfg.npy").astype(np.float32)
FOG=cv2.imread("fog.png",-1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
lerp=lambda a,b,t:a+(b-a)*t
# premultiply characters
def pm(c):
    c=c.astype(np.float32);c[...,:3]*=c[...,3:]/255;return c
# phone hand composite onto bilal
def mkphone():
    p=C["phone"].copy();m=np.zeros(p.shape[:2],np.uint8)
    cv2.fillPoly(m,[np.array([(1588,505),(1660,518),(1700,540),(1740,600),(1815,655),(1868,760),(1868,880),(1975,950),(2140,1300),(2140,1512),(1700,1512),(1728,1060),(1690,978),(1590,838),(1543,735),(1556,690),(1562,600)])],255,cv2.LINE_AA)
    h=cv2.cvtColor(p[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32);sl=(h[...,0]>95)&(h[...,0]<130)&(h[...,1]>60);sl&=(np.mgrid[0:1512,0:2688][0]>930)
    q=p[...,:3].astype(np.float32);v=q.max(2);t=np.dstack([v*1.28,v*1.27,v*.72]);q[sl]=t[sl];p[...,:3]=q.clip(0,255)
    p[...,3]=(p[...,3].astype(np.float32)*m/255).astype(np.uint8);x=pm(p);s=.74
    return cv2.warpAffine(x,np.float32([[s,0,1497-1590*s],[0,s,420-560*s]]),(2688,1512),flags=cv2.INTER_AREA)
P={k:pm(C[k])[:,X0:X1] for k in("bilal","ammi","ghost")};HANDP=mkphone()[:,X0:X1]
FY,FX=np.mgrid[0:1512,0:2688].astype(np.float32);YY,XX=FY[:,X0:X1],FX[:,X0:X1]
def q2(a,b,c,n=18):
    t=np.linspace(0,1,n)[:,None];a,b,c=map(np.float32,(a,b,c));return (1-t)**2*a+2*t*(1-t)*b+t*t*c
RIG=dict(
 bilal=dict(eyes=[((1224,434),(1264,389),(1307,438),(1262,474)),((1377,438),(1420,389),(1460,434),(1422,474))],pup=[(1267,430),(1419,430)],lid=(62,92,140),mouth=(1290,593,1345,586,1400,593),jaw=150,chin=695,neck=(1345,735)),
 ammi=dict(eyes=[((1211,490),(1245,438),(1293,484),(1250,508)),((1389,474),(1425,424),(1472,464),(1430,492))],lid=(72,104,150),mouth=(1274,645,1350,648,1432,632),jaw=150,chin=745,neck=(1340,780)),
 ghost=dict(mouth=(1272,540,1345,566,1420,540),jaw=120,chin=640,neck=(1345,680)))
def lipline(r,x):
    x0,y0,xm,ym,x1,y1=r["mouth"];return np.where(x<xm,lerp(y0,ym,1-((xm-x)/(xm-x0)).clip(0,1)**2),lerp(y1,ym,1-((x-xm)/(x1-xm)).clip(0,1)**2))
def Q(a,b,c): return q2(a,b,c)-np.float32((X0,0))
def char(k,t,mouth=0,blink=0,gaze=(0,0),pup=1.,tilt=0,breath=0,brow=0,phone=False,hair=0):
    im=P[k].copy().clip(0,255).astype(np.uint8);r=RIG[k]
    if k=="bilal":
        for e,c in zip(r["eyes"],r["pup"]):
            poly=np.vstack([Q(e[0],e[1],e[2]),Q(e[2],e[3],e[0])]);lay=im.copy();cv2.fillPoly(lay,[np.int32(poly*16)],(226,238,244,255),cv2.LINE_AA,4)
            cv2.circle(lay,(int((c[0]-X0+gaze[0]*17)*16),int((c[1]+gaze[1]*8)*16)),int(15.5*pup*16),(14,10,10,255),-1,cv2.LINE_AA,4)
            m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(poly*16)],255,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),1.1);x0,y0=np.int32(poly.min(0))-4;x1,y1=np.int32(poly.max(0))+4
            a=m[y0:y1,x0:x1,None]/255.;im[y0:y1,x0:x1]=lay[y0:y1,x0:x1]*a+im[y0:y1,x0:x1]*(1-a);cv2.polylines(im,[np.int32(Q(e[0],(e[1][0],e[1][1]-3),e[2])*16)],False,(12,10,12,255),8,cv2.LINE_AA,4);cv2.polylines(im,[np.int32(Q(e[0],e[3],e[2])*16)],False,(14,14,20,255),4,cv2.LINE_AA,4)
    if blink>.02 and "eyes" in r:
        for e in r["eyes"]:
            top=Q(e[0],(e[1][0],e[1][1]-6),e[2]);low=Q(e[0],(e[3][0],lerp(e[1][1],e[3][1]+4,blink)),e[2])
            cv2.fillPoly(im,[np.int32(np.vstack([top,low[::-1]])*16)],(*r["lid"],255),cv2.LINE_AA,4);cv2.polylines(im,[np.int32(low*16)],False,(12,12,16,255),8,cv2.LINE_AA,4)
    nx,ny=r["neck"];w=1-ss(ny-120,ny+60,YY[:,:1]);a=np.deg2rad(tilt)
    mx=XX+w*((YY-ny)*np.sin(a)*1);my=YY-w*((XX-nx)*np.sin(a)*1)-breath*(1-ss(ny+100,1512,YY))
    if hair:
        hw=ss(140,420,np.abs(XX-1345))*ss(250,700,YY)*(1-ss(1000,1300,YY));mx+=hw*hair*np.sin(YY/90+t*2.6);my+=hw*hair*.4*np.sin(XX/70+t*2)
    if brow: my=my+brow*np.exp(-((my-375)/42)**2)*(np.abs(mx-1345)<190)
    if mouth>.02:
        d=mouth*(58 if k=="ghost" else 40);x0,_,xm,_,x1,_=r["mouth"];hw=(x1-x0)/2*(.97 if k=="ghost" else .82);cx=(x0+x1)/2
        u=((mx-cx)/hw);pr=np.sqrt(np.clip(1-u*u,0,1));jp=np.clip(1-((mx-cx)/r["jaw"])**2,0,1);ll=lipline(r,mx);s=ss(0,70,my-ll)
        sh=d*(pr*(1-s)+jp*s)*(1-ss(r["chin"]-20,r["chin"]+110,my));gap=(my>ll)&(my<ll+d*pr);rel=np.clip((my-ll)/np.maximum(d*pr,1),0,1);below=my>=ll+d*pr
        my=np.where(below,my-sh,my)
    out=cv2.remap(im,(mx-X0).astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    if mouth>.02:
        g=cv2.GaussianBlur(gap.astype(np.float32),(0,0),1.1)[...,None];col=np.zeros_like(out);col[...]=(26,16,52,255) if k!="ghost" else (10,6,16,255)
        if k!="ghost":
            th=(np.abs(u)<.8)&(my>ll+3)&(my<ll+3+min(11,d*.32));col[th]=(214,228,236,255)
            tg=(((mx-cx)/(hw*.62))**2+((rel-1.05)/.42)**2<1);col[tg]=(72,66,150,255)
        edge=gap&((rel<.06)|(rel>.93)|(np.abs(u)>.93));col[edge]=(12,10,16,255)
        out=col*g+out*(1-g)
    if phone:
        h=HANDP; hm=cv2.warpAffine(h,np.float32([[1,0,np.sin(t*2)*2-tilt*3],[0,1,breath]]),(X1-X0,1512));out=hm+out*(1-hm[...,3:]/255)
    return out
def cam(img,cx,cy,w,rot=0):
    s=W/w;a=np.deg2rad(rot);c,n=np.cos(a)*s,np.sin(a)*s;A=np.float32([[c,-n,W/2-c*cx+n*cy],[n,c,H/2-n*cx-c*cy]])
    return cv2.warpAffine(img,A,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def put(fr,ch,cx,cy,s,light=(1,1,1),rot=0):   # char world point (1345,700) -> screen cx,cy
    A=np.float32([[s,0,cx-(1345-X0)*s],[0,s,cy-700*s]]);c=cv2.warpAffine(ch,A,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR)
    return c[...,:3].clip(0,255)*np.float32(light)+fr*(1-c[...,3:]/255)
y2,x2=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.62*ss(.45,1.15,np.hypot((x2-W/2)/(W/2),(y2-H/2)/(H/2)*.8))[...,None]
GR=np.random.default_rng(1).normal(0,4.2,(H+200,W+200,1)).astype(np.float32)
def fog(fr,t,a,sp=40,y=300,h=516,col=(150,120,100)):
    o=int(t*sp)%1920;f=np.roll(FOG,-o,1);f=cv2.resize(f,(W,h))[...,3:]/255.*a;z=fr[y:y+h];z[:]=z*(1-f[:H-y])+np.float32(col)*f[:H-y];return fr
def glow(fr,x,y,r,col,a): return fr+np.exp(-((x2-x)**2+(y2-y)**2)/(2*r*r))[...,None]*np.float32(col)*a
def dust(fr,t,t0,n=46):
    d=t-t0
    if 0<d<1.1:
        r=np.random.default_rng(int(t0*100))
        for i in range(n):
            x=r.uniform(100,1820);y=r.uniform(-40,300)+(120+r.uniform(0,260))*d*(1+d);cv2.circle(fr,(int(x+r.normal()*40*d),int(y)),int(r.integers(1,5)),(90,110,130),-1,cv2.LINE_AA)
    return fr
rb=cv2.GaussianBlur(BG["room"],(0,0),9)
bk=np.zeros((1512,2688,3),np.uint8);bk[:]=(46,28,24)
_r=np.random.default_rng(8)
for i in range(70):
    o=np.zeros_like(bk);c=[(60,150,240),(120,190,250),(200,150,90),(80,90,230)][_r.integers(4)];cv2.circle(o,(int(_r.uniform(0,2688)),int(_r.uniform(500,1400))),int(_r.uniform(18,60)),c,-1,cv2.LINE_AA);bk=cv2.add(bk,(o*.3).astype(np.uint8))
bk=cv2.GaussianBlur(bk,(0,0),7)
def blink(t,off=0):
    p=(t+off)%2.7;return float(np.clip(1-abs(p-.1)/.1,0,1))
def lip(i): return float(min(1,LIP[min(i,len(LIP)-1)]*1.05))
def hit(t,t0,a=14): 
    d=t-t0;return a*np.exp(-d*9)*np.sin(d*70) if d>=0 else 0
def flick(t): return 1+.06*np.sin(t*21)+.05*np.sin(t*13.7+1)
WARM=(.72,.81,.92);COLD=(.95,.72,.6)
HB=(27.85,28.55,29.15)
rs=1/(1+np.exp(-(FX[:1000,:1150]*0+(900-FY[:1000,:1150]))/120))*(1-ss(900,1100,FX[:1000,:1150]))
def house(t,cx,cy,w,amp=1):
    b=BG["house"];d=amp*(7*np.sin(t*1.3)+3*np.sin(t*3.1))
    o=b.copy();o[:1000,:1150]=cv2.remap(b,(FX[:1000,:1150]+rs*d*(.6+.4*np.sin(FY[:1000,:1150]/90+t))).astype(np.float32),FY[:1000,:1150],1);return cam(o,cx,cy,w)
def bats(f,t,t0,n=6,y0=170):
    d=t-t0
    if 0<d<3.2:
        r=np.random.default_rng(4)
        for q in range(n):
            x=2050-d*(620+r.uniform(0,180))+q*70+r.uniform(0,60);y=y0+r.uniform(-60,90)-d*25+18*np.sin(d*5+q);s=r.uniform(13,24);w=np.sin(t*24+q*1.7)
            P_=np.float32([(-2.2,-.9*w),(-1.1,-.5-.5*w),(-.3,-.1),(0,-.35),(.3,-.1),(1.1,-.5-.5*w),(2.2,-.9*w),(1.0,.25-.2*w),(0,.5),(-1.0,.25-.2*w)])*s+(x,y)
            cv2.fillPoly(f,[np.int32(P_*16)],(16,10,8),cv2.LINE_AA,4)
    return f
LX,LY=1530,120
def room(t,cx,cy,w,src="room",sw=1):
    b=BG["room"];th=np.deg2rad(4.2*sw*np.sin(t*1.7));y0,y1,x0,x1=0,620,1280,1780;xx,yy=FX[y0:y1,x0:x1],FY[y0:y1,x0:x1]
    wt=ss(30,150,yy)*(1-ss(500,600,yy))*(1-ss(110,230,np.abs(xx-LX)));o=b.copy()
    o[y0:y1,x0:x1]=cv2.remap(b,(xx-x0+LX*0+np.sin(th)*(yy-LY)*wt+x0).astype(np.float32),(yy-np.sin(th)*(xx-LX)*wt).astype(np.float32),1)
    return cam(o,cx,cy,w),LX-np.sin(th)*300
def shadow(f,ch,cx,cy,s,a=.42):
    z=.25;A=np.float32([[s*z,0,(cx-(1345-X0)*s)*z],[0,s*z,(cy-700*s)*z]]);m=cv2.warpAffine(ch[...,3],A,(W//4,H//4),flags=cv2.INTER_AREA);m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(W,H))[...,None]/255
    return f*(1-m*a)
def sil(f,t,cx,cy,w,al=1):
    s=1920/w;g=P["ghost"]*(1-ss(1180,1490,YY))[...,None]*al;g[...,:3]=np.float32((20,13,11))*(g[...,3:]/255);return put(f,g,960+(1748-cx)*s,408+(985-cy)*s+np.sin(t*2)*1.5,.19*s)
def scene(i):
    t=i/FPS
    if t<1.1 or 11.0<=t<12.9:
        ks=(.3,) if t<2 else (11.3,12.2);j=sum(hit(t,k,24 if t<2 else 13) for k in ks);p=t/1.1 if t<2 else (t-11)/1.9
        f=cam(BG["hand"],2070+j*.5,745+j,lerp(1235,1130,p),j*.05)*.95
        for k in ks: f=dust(f.copy(),t,k)
        if t<.25: f*=t/.25
    elif t<3.6:
        p=ss(1.1,3.6,t);cx,cy,w=1745,985,lerp(1000,1500,p);f=house(t,cx,cy,w)*.75;f=sil(f,t,cx,cy,w,1-ss(2.7,3.4,t));f=fog(f,t,.75,50,360,456);s=1920/w;f=glow(f,960+(1470-cx)*s,408+(900-cy)*s,110*s,(30,110,240),.22*flick(t))
    elif t<8.1:
        p=ss(3.6,8.1,t);cx,cy,w=lerp(1344,1560,p),lerp(720,810,p),lerp(2600,2050,p);f=house(t,cx,cy,w)*.95;s=1920/w
        f=bats(f,t,4.3);f=glow(f,960+(1470-cx)*s,408+(900-cy)*s,120,(40,120,255),.35*flick(t));f=fog(f,t,.55,60,330,486);f=fog(f,t+9,.4,-35,420,396)
    elif t<11.0:
        p=(t-8.1)/2.9;cx,w=lerp(1300,1380,p),lerp(2600,2350,p);f,lx=room(t,cx,800,w);f=f*np.float32((.9,.88,.9))*(.94+.06*flick(t));s=1920/w
        g=np.sin((t-8.1)*1.7)*.8;ch=char("bilal",t,blink=blink(t,.4),gaze=(g,0),tilt=np.sin(t*1.1)*1.2+g,breath=np.sin(t*2.4)*3);X,Y,K=lerp(1000,985,p),lerp(560,575,p),lerp(.66,.72,p)
        f=shadow(f,ch,X-95-(lx-LX)*1.5,Y+10,K*1.12);f=glow(f,960+(lx-cx)*s,408+(370-800)*s,300,(25,90,190),.38*flick(t));f=put(f,ch,X,Y,K,WARM);f=fog(f,t,.12,30)
    elif t<16.6:
        p=ss(12.9,16.6,t);cx,cy,w=lerp(1640,1745,p),lerp(930,985,p),lerp(1700,1050,p);f=house(t,cx,cy,w)*.8;s=1920/w;f=sil(f,t,cx,cy,w);f=fog(f,t,.75,50,360,456);f=glow(f,960+(1470-cx)*s,408+(900-cy)*s,110*s,(30,110,240),.22*flick(t))
    elif t<18.3:
        p=(t-16.6)/1.7;f=cam(rb,1500,620,lerp(1900,1800,p))*.75;f=glow(f,1150+30*np.sin(t*1.7),-20,330,(25,90,190),.5*flick(t))
        f=put(f,char("bilal",t,mouth=lip(i),blink=blink(t,1.1),gaze=(.3,0),tilt=2*np.sin(t*2),breath=np.sin(t*3)*3,brow=8),960,lerp(760,775,p),lerp(1.38,1.46,p),WARM)
    elif t<22.5:
        p=ss(18.3,22.2,t);r=t>21.5 and (t-21.5)%.6<.5;cx,cy,w=lerp(1300,1500,p),lerp(770,745,p)+(np.sin(t*60)*2 if r else 0),lerp(2350,1600,p);f=cam(HBG,cx,cy,w)
        jk=ss(21.48,21.7,t);dx=lerp(-620,62,ss(18.5,21.4,t))-210*jk+np.sin(t*21)*2.2;dy=lerp(150,0,ss(18.5,21.2,t))+45*jk+np.sin(t*17)*2;s=1920/w
        sh=cv2.warpAffine(HFG[...,3],np.float32([[s/4,0,(960+(dx-30-cx)*s)/4],[0,s/4,(408+(dy+45-cy)*s)/4]]),(W//4,H//4));sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),5),(W,H))[...,None]/255;f=f*(1-.5*sh)
        h=cv2.warpAffine(HFG,np.float32([[s,0,960+(dx-cx)*s],[0,s,408+(dy-cy)*s]]),(W,H),flags=1);f=h[...,:3]+f*(1-h[...,3:]/255)
        if r: f=glow(f,-60,700,620,(210,160,70),.45*(.7+.3*np.sin(t*50)))
    elif t<25.35:
        p=(t-22.5)/2.85;e=ss(22.5,22.8,t);A_=cam(rb,1400,650,2000)*.7
        A_=put(A_,char("bilal",t,blink=blink(t,.2),gaze=(.55,0),tilt=1.5*np.sin(t*1.7),breath=np.sin(t*2.6)*3,brow=6,phone=True),lerp(440,455,p),600,1.02,WARM)
        b=cam(bk,1344+60*p,760,2200);b=put(b,char("ammi",t,mouth=lip(i),blink=blink(t,1.5),tilt=1.6*np.sin(t*2.1),breath=np.sin(t*2)*3),1440,lerp(560,555,p),1.0,(.86,.9,.97))
        ed=1010-(y2-408)*.22+(1-e)*1000;m=ss(-1.5,1.5,x2-ed)[...,None];f=A_*(1-m)+b*m;f=np.where((np.abs(x2-ed)<6)[...,None],np.float32((12,12,12)),f)
    elif t<27.82:
        p=(t-25.35)/2.35;f=cam(rb,1500,620,lerp(1850,1650,p))*lerp(.7,.5,p);g=ss(26.0,26.5,t)
        f=put(f,char("bilal",t,mouth=lip(i),blink=blink(t,.55),gaze=(lerp(.3,-.95,g),0),pup=lerp(1,.72,g),tilt=-2*g+.6*np.sin(t*3),breath=np.sin(t*4)*3,brow=lerp(6,13,g),phone=True),lerp(930,950,p),lerp(720,745,p),lerp(1.3,1.45,p),lerp(np.float32(WARM),np.float32((.72,.74,.82)),p))
    elif t<29.5:
        p=(t-27.7)/1.8;hb=sum(np.exp(-(t-q)*7) for q in HB if t>=q);f=cam(rb,1500,620,1500)*.35
        f=put(f,char("bilal",t,gaze=(-.5+np.sin(t*40)*.05,0),pup=lerp(.8,.45,ss(27.8,28.6,t)),brow=lerp(8,16,p),tilt=np.sin(t*30)*.12,mouth=.12+.05*np.sin(t*25)),960,1120+40*p,lerp(2.5,2.8,p)+.05*hb,(.8,.74,.76))
    elif t<31.8:
        j=hit(t,29.55,34);rt=3*np.exp(-max(0,t-29.55)*2.2)*np.sin(t*55) if t>29.55 else 0;p=(t-29.5)/2.3
        f=cam(BG["hand"],1980+j*.6+rt,800+j+rt*.6,lerp(800,980,p),-9+j*.12)*np.float32((.95,.66,.6));f=dust(f.copy(),t,29.55,90);f=fog(f,t,.3,40,420,396)
    elif t<33.3:
        p=(t-31.8)/1.5;l=.55 if (t*9)%1<.8 else .2;l*=1-.45*p;f,_=room(t,1500,760,lerp(2300,1900,p),sw=1.5);f=f*np.float32((1,.85,.8))*l;f=fog(f,t,.35,40,300)
    elif t<36.6:
        p=(t-33.3)/3.3;f=cam(rb,1450,640,lerp(1950,1750,p))*np.float32((.62,.46,.42))*(1-.25*ss(35.4,35.6,t));up=ss(33.7,35.5,t);dk=lerp(.015,.07,up)+.27*ss(35.6,36.3,t);gx,gy,s=1385-30*p,lerp(1330,610,up),1.12
        f=put(f,char("ghost",t,tilt=lerp(14,6,up),hair=14),gx,gy,s,(dk*1.15,dk,dk));k=ss(35.55,35.75,t)
        if k>0:
            for ex in(1269,1417):
                ey=gy-289*s+(ex-1345)*.12;f=glow(f,gx+(ex-1345+18)*s,ey,15,(255,255,255),k*1.3);f=glow(f,gx+(ex-1345+18)*s,ey,60,(150,110,90),.5*k)
        z=ss(35.95,36.25,t);f=put(f,char("bilal",t,gaze=(z,0),pup=lerp(.8,.55,z),brow=lerp(9,15,z),tilt=np.sin(t*28)*.15+1.5*z,breath=np.sin(t*6)*3,mouth=.06+.1*z),lerp(690,670,p),690,1.22,(.6,.62,.7))
    elif t<40.8:
        p=(t-36.6)/3.6;z=ss(40.15,40.65,t);f=cam(rb,1450,640,lerp(1800,1500,p))*np.float32((.5,.36,.33));sh=np.random.default_rng(i).normal(0,9,2)*z
        m=max(lip(i)*.8,z);k=lerp(1.2,1.5,p)*(1+1.8*z);fl=(1-.5*(int(t*12)%7==0)) if z==0 else 1+.35*z
        f=put(f,char("ghost",t,mouth=m,tilt=lerp(-5,6,ss(0,1,p))+2*np.sin(t*3),breath=np.sin(t*2)*4,hair=16),960+sh[0],lerp(lerp(720,790,p),408+215*k,z)+sh[1],k,np.float32((1.02,.9,.86))*fl);f=fog(f,t,.35*(1-z),60,330)
    elif t<41.05: return np.zeros((H,W,3),np.float32)
    else:
        a=ss(41.05,41.5,t)*(1-ss(44.4,44.95,t));f=cam(BG["hand"],2070,745,1500-30*(t-41.05))*.2*a;f=fog(f,t,.3*a,40);q=ss(41.75,42.1,t);return f+(TITLE+QUE*q)*a
    g=np.random.default_rng(i).integers(0,200,2);return f*VG+GR[g[0]:g[0]+H,g[1]:g[1]+W]
def font(s,b=True): return ImageFont.truetype(FONT,s)
def tx(s,y,fo,c):
    im=Image.new("RGB",(W,H));ImageDraw.Draw(im).text((W/2,y),s,font=fo,fill=c,anchor="mm");return np.array(im)[...,::-1].astype(np.float32)
TITLE=tx("TEESRI DASTAK",320,ImageFont.truetype(os.path.join(HERE,"..","..","fonts","impact.ttf"),190),(205,28,28));QUE=tx("Aap darwaza kholte?  HAAN ya NAHI, comment mein batayein",500,font(54),(240,232,215))
CAP=dict(n1=["Gaon ka ek hi usool tha...","raat ko, teesri dastak par...","darwaza mat kholna!"],n2=["Us raat, Bilal ghar mein akela tha."],a1=["Bilal beta!","Darwaza kholo...","main hoon, Ammi."],b1=["Ammi?","Aap aa gayin?"],n3=["Woh kundi ki taraf barha hi tha...","ke phone baj utha."],a2=["Beta, main to shehar mein hoon.","Kal subah aaungi."],b2=["Ammi...","to phir","BAHAR kaun hai?"],n5=["Kya aap darwaza kholte?"],n4=["Phir teesri dastak hui...","magar is baar...","darwaze ke ANDAR se."],g1=["Shukriya beta...","main to kab se andar hoon."])
COL=dict(n=(245,240,228),a=(255,196,160),b=(130,225,225),g=(255,70,60));CC=[]
for k,v in CAP.items():
    if k=='n5': continue
    if len(v)!=len(M[k]):
        if len(M[k])==2 and k=='b2': v=['Ammi...','to phir BAHAR kaun hai?']
        else: v=[' '.join(v)];M[k]=[[M[k][0][0],M[k][-1][1]]]
    for txx,(a,b) in zip(v,M[k]):
        im=Image.new("RGB",(W,BAR));ImageDraw.Draw(im).text((W/2,58),txx,font=font(54),fill=COL[k[0]],anchor="mm");CC.append((a-.05,b+.3,np.array(im)[...,::-1]))
def full(i):
    o=np.zeros((1080,W,3),np.uint8);o[BAR:BAR+H]=scene(i).clip(0,255).astype(np.uint8);t=i/FPS
    c=[c for c in CC if c[0]<=t<c[1]]
    if c:o[BAR+H:]=(c[-1][2]*min(1,(t-c[-1][0])/.12)).astype(np.uint8)
    return o
if __name__=="__main__":
    if sys.argv[1]=="test":
        T=[full(int(float(x)*FPS)) for x in sys.argv[3:]];T=[cv2.resize(x,(960,540),interpolation=3) for x in T];T+=[T[0]*0]*(len(T)%2);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[a:a+2]) for a in range(0,len(T),2)]))
    else:
        k,n=int(sys.argv[1]),int(sys.argv[2]);a,b=N*k//n,N*(k+1)//n;p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-threads","1","-preset","fast","-crf","22","-pix_fmt","yuv420p",f"seg{k}.mp4"],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(full(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
