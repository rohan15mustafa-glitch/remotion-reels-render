import cv2,numpy as np,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);FPS=24;N=240;W,H,BAR=1920,816,132
HERE=os.path.dirname(os.path.abspath(__file__));FT=os.path.join(HERE,"..","..","fonts","impact.ttf")
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);FOG=cv2.imread("fog.png",-1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
lerp=lambda a,b,t:a+(b-a)*t
def pm(k):
    c=np.load(f"c_{k}.npy").astype(np.float32);c[...,:3]*=c[...,3:]/255;return c
def sil(k,col=(11,7,5)):
    a=np.load(f"c_{k}.npy")[...,3];cs,_=cv2.findContours((a>120).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m=np.zeros_like(a)
    cv2.drawContours(m,[c for c in cs if cv2.contourArea(c)>3000],-1,255,-1,cv2.LINE_AA);m=m.astype(np.float32)
    rim=np.clip(m-cv2.GaussianBlur(np.roll(m,(10,0),(0,1)),(0,0),5),0,255)/255
    o=np.dstack([m]*4)/255;o[...,:3]*=np.float32(col)+rim[...,None]*np.float32((105,75,48));o[...,3]*=255;return o
DEAD=pm("dead");G=sil("gback");FM=sil("farmer")[:,::-1];SH=sil("dfull",(5,3,3));PATH=np.load("c_path.npy")
Y,X=np.mgrid[0:DEAD.shape[0],0:DEAD.shape[1]].astype(np.float32)
def fbm(seed,h=1024,w=2048):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for n in(4,8,16,32,64):
        g=r.random((n,2*n),np.float32);g=np.pad(g,2,mode="wrap");q=cv2.resize(g,(w+4*w//(2*n),h+4*h//n),interpolation=cv2.INTER_CUBIC);q=q[2*h//n:2*h//n+h,w//n:w//n+w];o+=a*q;t+=a;a*=.58
    o/=t;return (o-o.min())/(o.max()-o.min())
NA,NB=fbm(1),fbm(2)
def smoke(t,sp=60,k=1.):   # behti hui dhund ki banawat
    a=np.roll(NA,(int(t*sp*.6),int(t*sp*.5)),(0,1))[:H,:W];b=np.roll(NB,(int(t*sp*1.1),-int(t*sp*.4)),(0,1))[:H,:W]
    return np.clip((a*b*4-.62)*k,0,1)
def over(f,m,col): m=m[...,None];return f*(1-m)+np.float32(col)*m
def puff(f,t,t0,x,y,vx,vy,size=1.,a=.9,dur=1.7):
    d=t-t0
    if not 0<d<dur: return f
    r=(26+150*(1-np.exp(-d*1.9)))*size;cx=x+vx*(1-np.exp(-d*1.6));cy=y+vy*d
    m=np.exp(-(((xx-cx)/(r*1.35))**2+((yy-cy)/r)**2));n=.12+1.15*smoke(t*1.5+t0*7,80)
    return over(f,np.clip(m*n*a*ss(0,.16,d)*(1-ss(dur*.3,dur,d)),0,1)**1.15*.72,(250,228,205))
def glow(f,x,y,r,col,a): return f+np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))[...,None]*np.float32(col)*a
def eyes(f,x,y,gap,s,a,op=1.):
    for e in(-1,1):
        ex=x+e*gap/2;f=glow(f,ex,y,60*s,(40,25,235),.75*a)
        m=np.exp(-((xx-ex)/(15*s))**4-((yy-y-e*(xx-ex)*-.12)/(6.5*s*max(op,.05)))**4)[...,None]*a;f=f+m*np.float32((170,165,255))*1.3
    return f
def put(f,c,x,y,s,light=1.,al=1.):
    c=cv2.warpAffine(c,np.float32([[s,0,x],[0,s,y]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR);return c[...,:3].clip(0,255)*np.float32(light)*al+f*(1-c[...,3:].clip(0,255)/255*al)
def cam(b,cx,cy,w):
    s=W/w;return cv2.warpAffine(b,np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def fog(f,t,a,y,h,sp=50,col=(120,92,66)):
    o=cv2.resize(np.roll(FOG,-int(t*sp)%1920,1),(W,h))[:H-y,:,3]/255.*a;f[y:y+h]=over(f[y:y+h],o,col);return f
RS=np.random.default_rng(3);SN=RS.uniform(0,1,(190,4))
def snow(f,t,a=1.):
    o=np.zeros((H,W),np.uint8)
    for x,y,z,p in SN:
        z=.4+z;X_=(x*W+70*np.sin(t*.9+p*6)-t*70*z)%W;Y_=(y*H+t*150*z)%H;cv2.circle(o,(int(X_*8),int(Y_*8)),int(8*(1+2.2*z)),int(90+110*z),-1,cv2.LINE_AA,3)
    return over(f,cv2.GaussianBlur(o,(0,0),.9)/255.*a,(255,240,225))
VG=1-.72*ss(.42,1.12,np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)*.8))[...,None]
GR=np.random.default_rng(1).normal(0,5,(H+200,W+200,1)).astype(np.float32)
def face(t,mouth=0,tilt=0):
    w=1-ss(600,820,Y[:,:1]);a=np.deg2rad(tilt);mx=X+w*(Y-760)*np.sin(a);my=Y-w*(X-625)*np.sin(a)
    hw=ss(120,330,np.abs(X-625))*ss(330,560,Y)*(1-ss(640,760,Y));mx=mx+hw*7*np.sin(Y/60+t*3)
    if mouth>0:
        d=125*mouth;u=(mx-625)/62;pr=np.sqrt(np.clip(1-u*u,0,1));ll=583+5*u*u;jp=np.clip(1-((mx-625)/175)**2,0,1);q=ss(0,60,my-ll)
        gap=(my>ll)&(my<ll+d*pr);below=my>=ll+d*pr;sh=d*(pr*(1-q)+jp*q)*(1-ss(760,960,my));my=np.where(below,my-sh,my)
        br=26*mouth*np.exp(-((my-350)/40)**2)*np.exp(-((mx-625)/150)**4);my=my-br*ss(0,60,np.abs(mx-625))
    o=cv2.remap(DEAD,mx.astype(np.float32),my.astype(np.float32),1,borderMode=cv2.BORDER_CONSTANT)
    if mouth>0:
        g=cv2.GaussianBlur(gap.astype(np.float32),(0,0),1.6)[...,None];o=np.float32((14,6,20,255))*g+o*(1-g)
    return o
def big(f,t,cx,cy,s,light,ey,mouth=0,tilt=0,op=1.):   # cx,cy = aankhon ke beech
    f=put(f,face(t,mouth,tilt),cx-625*s,cy-398*s,s,light);return eyes(f,cx,cy,175*s,s*1.15,ey,op) if ey>0 else f
def mktitle():
    S=2;im=Image.new("L",(W*S,H*S));d=ImageDraw.Draw(im);fo=ImageFont.truetype(FT,225*S);sp=10*S;txt="TEESRI SAANS";w=sum(d.textlength(c,font=fo)+sp for c in txt)-sp;x=(W*S-w)/2;r=np.random.default_rng(6);bx=[]
    for c in txt:
        dy=r.uniform(-9,9)*S;d.text((x,565*S+dy),c,font=fo,fill=255,anchor="ls")
        l=d.textlength(c,font=fo)
        if c!=" ":bx.append((x/S,(x+l)/S))
        x+=l+sp
    m=np.array(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
    n=NA[:H,:W];n2=cv2.resize(np.random.default_rng(9).random((H//5,W//5),np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    m=cv2.remap(m,np.float32(xx+(n2-.5)*9),np.float32(yy+(np.roll(n2,50,0)-.5)*9),1);return np.clip((cv2.GaussianBlur(m,(0,0),1.6)-.36-.22*(n2>.72))*5,0,1),bx
TM,TB=mktitle();_r=np.random.default_rng(12);DR=[]
for a,b in TB:
    for _ in range(_r.integers(1,3)):DR.append((_r.uniform(a+12,b-12),_r.uniform(35,135),_r.uniform(0,.7),_r.uniform(3.5,7)))
def title(f,t,t0):
    d=t-t0;k=ss(0,.75,d);bl=lerp(34,0,k);n=smoke(t*1.4,90)
    dx=(NA[:H,:W]-.5)*340*(1-k);dy=(NB[:H,:W]-.5)*300*(1-k)
    m=cv2.remap(TM,np.float32(xx+dx),np.float32(yy+dy),1) if k<1 else TM.copy()
    if bl>.6:m=cv2.GaussianBlur(m,(0,0),bl)*1.25
    if d>.7:
        o=np.zeros((H,W),np.uint8)
        for x,L,w0,th in DR:
            q=ss(w0,w0+1.9,d-.7)*L
            if q>2:
                y0=0;col=TM[:,int(x)];ys=np.where(col>.6)[0]
                if len(ys)==0:continue
                y0=ys.max()-4;cv2.line(o,(int(x*8),int(y0*8)),(int(x*8),int((y0+q)*8)),255,int(th*.75)+1,cv2.LINE_AA,3);cv2.circle(o,(int(x*8),int((y0+q)*8)),int(th*.62*8),255,-1,cv2.LINE_AA,3)
        m=np.maximum(m,cv2.GaussianBlur(o,(0,0),.8)/255.)
    m=np.clip(m,0,1)
    f=over(f,cv2.GaussianBlur(TM,(0,0),26)*.75*k,(10,4,40)) ;f=f+cv2.GaussianBlur(TM,(0,0),40)[...,None]*np.float32((22,14,130))*k*(.85+.15*np.sin(t*17))
    sh=.72+.42*np.clip((565-yy)/190,0,1)+.22*(NA[:H,:W]-.5)
    col=np.float32((215,195,178))*(1-k)+np.float32((30,24,214))*k;f=f*(1-m[...,None])+col*sh[...,None]*m[...,None]
    res=np.exp(-((yy-470)/190)**2)*n*(1-ss(.5,1.9,d))*ss(0,.1,d)*.62;return over(f,res,(245,225,205))
def scene(i):
    t=i/FPS;z=np.random.default_rng(i)
    if t<3.95:
        p=t/3.95;w=lerp(1750,1250,ss(0,1,p));f=cam(PATH,1344,800,w)*np.float32((.62,.52,.46))*ss(0,.5,t)*(1-.45*ss(2.6,3.4,t));f=fog(f,t,.5,300,516)
        s=lerp(1,1.22,ss(0,1,p));fy=lerp(742,800,p);q=ss(2.95,3.5,t)
        if q>0:
            h=600*s/1421;f=put(f,SH,960-296*h,fy-70-1421*h,h,1,q*.96);hy=fy-70-1421*h+199*h
            if t>3.4:f=eyes(f,960,hy,62*h*1.35,.42*s,ss(3.4,3.46,t),ss(3.4,3.62,t))
        sw=3*np.sin(t*1.3);a=440*s/1315;b=475*s/1402;gx,fx=960-200*s,960+205*s
        f=put(f,G,gx-257*a+sw*.4,fy-1315*a,a);f=put(f,FM,fx-233*b-sw*.4,fy-1402*b,b)
        f=puff(f,t,.45,gx-12,fy-1315*a+95*a,-150,-46,.72);f=puff(f,t,1.5,fx+18,fy-1402*b+230*b,150,-46,.72);f=puff(f,t,2.85,960,fy-70-600*s+165*s,0,40,1.15,1.1,1.15)
        f=fog(f,t+7,.55,470,346,-35);f=snow(f,t,ss(0,.6,t)*.8)
    elif t<6.45:
        p=(t-3.95)/2.5;f=np.zeros((H,W,3),np.float32);f=over(f,smoke(t,40)*.35*ss(.2,1,p),(70,44,28))
        lit=lerp(.0,.62,ss(.22,.95,p))*(1 if not(.42<p<.47 or .6<p<.63 or .74<p<.76) else .15);j=ss(.6,1,p)*z.normal(0,2.2,2)
        op=1 if not 4.62<t<4.75 else .08
        f=big(f,t,960+j[0],lerp(375,350,p)+j[1],lerp(1.25,1.95,p**1.5),np.float32((1.0,.82,.78))*lit+.03,1.,0,3*np.sin(t*1.4)+lerp(-4,4,p),op)
        f=puff(f,t,4.0,960,640,0,-25,2.2,.6,1.9);f=f+np.float32((6,4,26))*ss(.5,1,p)
    elif t<6.8: return np.zeros((H,W,3),np.float32)
    elif t<7.3:
        d=t-6.8;p=d/.5;sh=z.normal(0,26*(1-p*.5),2);f=np.zeros((H,W,3),np.float32)+np.float32((18,10,70))*(1+.6*(i%2));s=lerp(1.2,2.35,ss(0,1,p**.6))
        f=big(f,t,960+sh[0],lerp(290,215,p)+sh[1],s,(1.15,1.0,1.1),1.15,ss(0,.13,d),z.normal(0,2))
        if i%3==0:f=np.dstack([np.roll(f[...,0],-22,1),f[...,1],np.roll(f[...,2],22,1)])
        if d<.05:f=f+120
        return f*VG**.5+GR[:H,:W]*1.5
    else:
        d=t-7.3;f=np.zeros((H,W,3),np.float32);a=ss(.1,1.0,d);f=big(f,t,960,170,1.75,np.float32((.34,.22,.24))*a*(.92+.08*np.sin(t*19)),a*(.85+.15*np.sin(t*9)),0,1.5*np.sin(t*1.1))
        f*=(1-.75*ss(300,600,yy))[...,None];f=title(f,t,7.35);f=fog(f,t,.4*a,520,296,60,(60,36,40));f=snow(f,t,.35*a)
        if d<.12:f=f+np.float32((60,50,190))*(1-d/.12)
        f=f*(1-ss(9.6,9.96,t))
    g=z.integers(0,200,2);return f*VG+GR[g[0]:g[0]+H,g[1]:g[1]+W]*(1-ss(9.6,9.96,t))
def full(i):
    o=np.zeros((1080,W,3),np.uint8);o[BAR:BAR+H]=scene(i).clip(0,255).astype(np.uint8);return o
if __name__=="__main__":
    if sys.argv[1]=="test":
        T=[cv2.resize(full(int(float(x)*FPS)),(640,360),interpolation=3)[40:320] for x in sys.argv[3:]];T+=[T[0]*0]*(-len(T)%3);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[a:a+3]) for a in range(0,len(T),3)]))
    else:
        k,n=int(sys.argv[1]),int(sys.argv[2]);a,b=N*k//n,N*(k+1)//n;p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-threads","1","-preset","medium","-crf","16","-pix_fmt","yuv420p",f"seg{k}.mp4"],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(full(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
