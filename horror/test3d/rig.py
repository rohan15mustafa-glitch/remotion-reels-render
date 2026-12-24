import cv2,numpy as np
from tl import W,H,ss
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
TX={k:np.load(k+'.npy') for k in('man','ghost')}
TX1={k:cv2.resize(v,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for k,v in TX.items()}
TX2={k:cv2.resize(v,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for k,v in TX.items()}
R=dict(man=dict(c=(692,195),r=(104,150),dep=100,nose=(692,232,13,24,20),piv=(692,322),nk=(298,356),m=(664,275.6,691,271.4,718,275.6),d=19,jaw=60,chin=317,eye=((654,192,17.5,182,202.5),(726,191,19,181,202.5)),brow=((650,165),(735,165))),
 ghost=dict(c=(702,122),r=(46,80),dep=44,nose=(705,142,8,16,12),piv=(702,205),nk=(196,262),m=(662,141,703,163,739,150),d=30,jaw=45,chin=194,eye=(),brow=((680,103),(726,110))))
g2=lambda x,y,cx,cy,a,b:np.exp(-((x-cx)/a)**2-((y-cy)/b)**2)
def warp(k,s,anc,at,t,yaw=0,pitch=0,roll=0,mo=(0,0),blink=0,gaze=(0,0),fear=0,sway=1.,body=0.):
    """asal image px anc -> screen at; s = px/px. premultiplied BGRA float deta hai"""
    r=R[k];x=(xx-at[0])/s+anc[0];y=(yy-at[1])/s+anc[1]
    if body:a=np.deg2rad(body);dx,dy=x-690,y-745;x,y=690+dx*np.cos(a)+dy*np.sin(a),745-dx*np.sin(a)+dy*np.cos(a)
    # saans
    br=np.sin(t*2.1);sh=ss(320,430,y) if k=='man' else ss(120,260,y)*(1-ss(500,700,y))
    y=y+1.7*br*sh*(1-ss(560,768,y));x=x+(x-692)*(-.006*br)*sh
    if k=='ghost':
        lo=ss(300,745,y);x=x+sway*(lo*9*np.sin(t*1.7+y/85)+lo*4*np.sin(t*3.1+x/28))
        arm=ss(75,110,np.abs(x-690))*ss(150,560,y);x=x+sway*arm*7*np.sin(t*1.5+np.sign(x-690)*.8);y=y+sway*arm*4*np.sin(t*1.9+1)
        hr=ss(26,44,np.abs(x-702))*ss(70,300,y)*(1-ss(330,420,y))*(1-ss(70,95,np.abs(x-702)));x=x+sway*hr*5*np.sin(t*2.3+y/42)
    else:
        cl=ss(380,768,y)*ss(60,200,x-692);x=x+cl*3*np.sin(t*1.6+y/70)
    # sar: jhukna + 3D ghoomna
    wt=1-ss(*r['nk'],y);a=np.deg2rad(roll)*wt;px,py=r['piv'];dx,dy=x-px,y-py;x=px+dx*np.cos(a)+dy*np.sin(a);y=py-dx*np.sin(a)+dy*np.cos(a)
    cx,cy=r['c'];rx,ry=r['r'];x0,y0=x,y
    for _ in range(2):
        u,v=(x-cx)/rx,(y-cy)/ry;q=np.clip(1-u*u-v*v,0,1);z=r['dep']*np.sqrt(q)*ss(0,.25,q)+r['nose'][4]*g2(x,y,*r['nose'][:4])
        x=x0-z*np.sin(np.deg2rad(yaw))*wt;y=y0-z*np.sin(np.deg2rad(pitch))*wt
    if k=='man':h=(1-ss(60,125,y));x=x+h*1.6*np.sin(t*2.6+y/20+x/40)
    # bhawein
    for bx,by in r['brow']:y=y+fear*(5 if k=='man' else 3)*g2(x,y,bx,by,34 if k=='man' else 20,14 if k=='man' else 9)
    # nazar + palak
    for ex,ey,hw,tp,bt in r['eye']:
        q=1-ss(.45,1.,np.sqrt(((x-ex)/hw)**2+((y-(tp+bt)/2)/((bt-tp)/2+1))**2));gx,gy=x-gaze[0]*8*q,y-gaze[1]*4.5*q
        if fear>0:q2=g2(x,y,ex,ey,24,15);gy=gy-(y-ey)*.10*fear*q2
        if blink>.02:
            u=np.clip((x-ex)/(hw+1.5),-1,1);c=np.sqrt(1-u*u);yt=ey-(ey-tp)*c-1.2;yb=ey+(bt-ey)*c;yl=yt+(yb-yt)*blink;top=yt-7;on=(np.abs(x-ex)<hw+1.5)&(y>top)&(y<yl)
            gy=np.where(on,top+(y-top)/np.maximum(yl-top,1)*8.2,gy);gx=np.where(on,x,gx)
        x,y=gx.astype(np.float32),gy.astype(np.float32)
    # munh
    op,wd=mo;xa,ya,xm,ym,xb,yb=r['m'];mc=(xa+xb)/2;hw0=(xb-xa)/2;gap=None
    if abs(wd)>.02 or op>.02:
        q=g2(x,y,mc,ym+3,hw0*1.35,22 if k=='man' else 26);x=mc+(x-mc)*(1-(.17 if wd<0 else .10)*wd*q)
    if op>.03:
        d=op*r['d'];hw=hw0*.93;uu=(x-mc)/hw;pr=np.sqrt(np.clip(1-uu*uu,0,1))**.85;jp=np.clip(1-((x-mc)/r['jaw'])**2,0,1)
        ll=np.where(x<xm,ya+(ym-ya)*(1-np.clip((xm-x)/(xm-xa),0,1)**2),yb+(ym-yb)*(1-np.clip((x-xm)/(xb-xm),0,1)**2)).astype(np.float32)
        up=.14*d*pr;y=y+up*np.exp(-((ll-y)/9)**2)*(y<ll);tp=ll-up*.0
        q=ss(0,34,y-ll);sf=d*(pr*(1-q)+jp*q)*(1-ss(r['chin']-4,r['chin']+(46 if k=='man' else 60)+d,y))
        gap=((y>ll)&(y<ll+d*pr)).astype(np.float32);rel=np.clip((y-ll)/np.maximum(d*pr,.6),0,1);dpx=y-ll
        xi=x-mc;y=np.where(y>=ll+d*pr,y-sf,y)
    T,z=(TX,2) if s>.85 else (TX1,1) if s>.4 else (TX2,.5)
    o=cv2.remap(T[k],((x+.5)*z-.5).astype(np.float32),((y+.5)*z-.5).astype(np.float32),cv2.INTER_CUBIC if s>1.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    if gap is not None:
        bl=lambda m:cv2.GaussianBlur(m.astype(np.float32),(0,0),max(.6,.42*s))[...,None]
        if k=='man':
            c=np.zeros((H,W,3),np.float32)+np.float32((14,10,30));c+=np.float32((14,14,46))*(rel**1.5)[...,None]
            th=6.2;tt=(dpx<th*(1-.35*(xi/hw)**2))&(np.abs(xi)<hw*.80);tv=(150-38*(np.abs(xi)/hw)-22*np.clip(1-dpx/3.2,0,1)-16*(np.abs((xi+100)%6.6-3.3)>3.0))
            c=c*(1-bl(tt))+bl(tt)*tv[...,None]*np.float32((.80,.93,1.))
            tg=((xi/(hw*.62))**2+((rel-1.02)/.40)**2)<1;tc=np.float32((58,54,122))*(.55+.6*np.clip((1.02-rel)/.4,0,1))[...,None];c=c*(1-bl(tg))+bl(tg)*tc
            c*=(.42+.58*np.clip(dpx/4.5,0,1))[...,None]
        else:
            c=np.zeros((H,W,3),np.float32)+np.float32((5,4,9));c+=np.float32((8,8,38))*np.exp(-((rel-.72)/.22)**2)[...,None]
            f=lambda p,w,h,j:np.maximum(0,1-np.abs(((xi+200+j)%w)/w-.5)*2)*h*(.65+.35*np.sin(np.floor((xi+200+j)/w)*2.7+p))
            hh=min(op*9,13);t1=(dpx<f(0,5.6,hh,0)*pr)&(np.abs(uu)<.86);t2=((d*pr-dpx)<f(2,6.3,hh*.8,2)*pr)&(np.abs(uu)<.8)
            tm=bl(t1|t2);c=c*(1-tm)+tm*np.float32((92,112,118))*(.75+.25*np.sin(xi*1.9))[...,None]
        G=bl(gap);o[...,3:]=np.maximum(o[...,3:],255*G);o[...,:3]=o[...,:3]*(1-G)+c*G
    return o
def light(o,col,rimW=0,rimC=0,rad=9):
    """rang + kinaron ki roshni: daayen laltain, baayen chaand"""
    a=o[...,3]/255;b=cv2.GaussianBlur(cv2.resize(a,(W//2,H//2)),(0,0),rad/2);gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)
    n=rad*.28;gx,gy=cv2.resize(gx,(W,H))*n,cv2.resize(gy,(W,H))*n;w=np.clip(-gx*.8+gy*.55,0,1)*a;c=np.clip(gx*.9+gy*.35,0,1)*a
    lum=np.minimum(.35+o[...,:3].mean(2)/90,1.05)[...,None]
    o=o.copy();o[...,:3]=o[...,:3]*np.float32(col)+lum*(w[...,None]*np.float32((52,132,235))*rimW+c[...,None]*np.float32((190,140,80))*rimC);return o
def over(f,o,al=1.):return f*(1-o[...,3:]/255*al)+o[...,:3]*al
def glow(f,x,y,r,c,a):
    R_=int(r*3.2);x0,x1,y0,y1=max(0,int(x)-R_),min(W,int(x)+R_),max(0,int(y)-R_),min(H,int(y)+R_)
    if x1<=x0 or y1<=y0:return f
    s=np.s_[y0:y1,x0:x1];f[s]+=(np.exp(-((xx[s]-x)**2+(yy[s]-y)**2)/(2*r*r))*a)[...,None]*np.float32(c);return f
def eyes(f,s,anc,at,a,dx=0,dy=0):
    for ex,ey in((681.6,115),(724.3,123)):
        X,Y=(ex-anc[0]+dx)*s+at[0],(ey-anc[1]+dy)*s+at[1];f=glow(f,X,Y,9*s,(22,14,190),.55*a);f=glow(f,X,Y,1.9*s,(90,80,255),1.0*a)
    return f
