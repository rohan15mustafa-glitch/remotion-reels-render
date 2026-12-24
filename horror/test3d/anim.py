import cv2,numpy as np,sys,subprocess,json,os
import tl;tl.H=1080
import rig,horror_fx as fx
from rig import warp,light,over,eyes,xx,yy
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,N=1920,1080,24,480;ss=tl.ss;cv2.setNumThreads(2)
LP=json.load(open("lip2.json"))
# (shuru, khatam, clip, clip ka waqt)
S=[("c1",0,5.2,.45),("K",5.2,10.0,0),("c2",10.0,14.9,1.6),("G",14.9,16.75,0),("c3",16.75,20.01,4.72)]
CAP=[(2.35,3.5,"Kabir...",(225,70,70)),(5.45,7.35,"Yeh ghar bees saal se band hai.",(255,220,175)),(7.6,9.95,"To phir... mera naam kaun pukaar raha hai?",(255,220,175)),(13.75,14.9,"Main to bees saal se...",(235,80,80)),(14.9,16.6,"tumhare peeche khadi hoon.",(235,80,80))]
FO=ImageFont.truetype(os.environ.get("CAPFONT","C:/Windows/Fonts/segoeuib.ttf"),54)
C={}
def clip(k,t,small=False):
    j=int(np.clip(round(t*24),0,191))
    if (k,j) not in C:
        if len(C)>40:C.clear()
        v=C.get(k+"cap") or cv2.VideoCapture(k+".mp4");
        if int(v.get(1))!=j:v.set(1,j)
        ok,m=v.read();C[k+"cap"]=v;C[(k,j)]=m
    return C[(k,j)]
def up(m,z=1.,cx=.5,cy=.5):
    s=1.5*z;M=np.float32([[s,0,W/2-cx*1280*s],[0,s,H/2-cy*720*s]]);M[0,2]=np.clip(M[0,2],W-1280*s,0);M[1,2]=np.clip(M[1,2],H-720*s,0)
    o=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);return cv2.addWeighted(o,1.45,cv2.GaussianBlur(o,(0,0),1.8),-.45,0)
def plate(t,z,cx,cy,r):
    m=up(clip("c3",t),z,cx,cy).clip(0,255);m=cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA);k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype(np.float32);k/=k.sum()
    return cv2.resize(cv2.filter2D((m/255)**2.2,-1,k,borderType=cv2.BORDER_REFLECT)**(1/2.2)*255,(W,H),interpolation=cv2.INTER_CUBIC)
def sk(t,*K):
    for (a,u),(b,v) in zip(K,K[1:]):
        if t<b:return u+(v-u)*float(ss(a,b,t))
    return K[-1][1]
def bk(t,T):return max([float(np.interp(t-q,(0,.05,.10,.24),(0,1,1,0))) if 0<=t-q<.24 else 0 for q in T])
grade=lambda f,g=1.:np.clip(f,0,255)*np.float32((1.0,.95,.96))*g
def scene(i):
    t=i/FPS;n,a,b,c=next(s for s in S if s[1]<=t<s[2]);d=t-a;p=d/(b-a)
    if n=="c1":f=grade(up(clip(n,c+d),1.05+.10*p,.5,.40),.86)
    elif n=="c2":
        f=grade(up(clip(n,c+d),1.0+.04*p,.45,.45),.88)
        fl=1-.55*np.exp(-((t-11.1)/.06)**2)-.4*np.exp(-((t-11.35)/.05)**2)-.55*np.exp(-((t-12.9)/.06)**2);f=f*float(fl)
    elif n=="c3":
        f=up(clip(n,c+d),1.0+.03*p,.5,.45);q=t-18.55;f=grade(f,.92)
        if 0<=q<.9:f=fx.scare(f,q,.75)
        f=f*float(ss(16.75,16.95,t))*float(1-ss(19.62,19.72,t))
    elif n=="K":
        f=grade(plate(.2+d*.42,1.25,.5,.47,11),.80);m=LP["k"][i];hx,hy=5*np.sin(t*1.3),4*np.sin(t*1.9+1);far=ss(7.3,8.6,t)
        s=2.25+.28*ss(0,1,p);o=warp('man',s,(692,205),(960+hx,470+hy),t,yaw=sk(t,(5.2,-5),(6.1,2),(7.3,1),(7.8,-4.5),(8.8,-5),(9.35,4.5),(10,5.5)),pitch=1.6*m[0]+sk(t,(5.2,2),(7,-1.5),(8,1.5),(10,-1)),roll=sk(t,(5.2,2),(6.8,-1.8),(8.2,2.2),(10,-1.5)),mo=m,blink=bk(t,(6.05,7.45,9.3)),gaze=(sk(t,(5.2,-.6),(5.9,.2),(7.3,.1),(7.5,-.95),(8.9,-.8),(9.05,.95),(10,.95)),.05),fear=.3+.75*far)
        f=over(f,light(o,(1.0,.93,.98),.85,.75,13))
    else:
        f=grade(plate(1.2+d*.4,1.3,.30,.42,12),.72);m=LP["g"][i];hx,hy=4*np.sin(t*1.3),4*np.sin(t*1.9);tw=2.*np.sin(t*47)*max(0,np.sin(t*3.3))**6;s=3.55+.6*ss(0,1,p)
        A=(960+hx+tw,455+hy);g=warp('ghost',s,(702,128),A,t,yaw=5*np.sin(t*1.5),pitch=-2*m[0],roll=sk(t,(14.9,-8),(15.8,5),(16.7,13))+1.5*m[0],mo=(m[0]*1.05+.25*ss(16.45,16.7,t),m[1]*.4))
        f=over(f,light(g,(1.12,1.02,.98),.7,.85,14));f=eyes(f,s,(702,128),A,.6+.3*p)
        f=f*float(1-ss(16.62,16.73,t))
    return f
VG=(1-.55*ss(.5,1.3,np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)*.85)))[...,None]
GR=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32),(0,0),.7)[...,None]*3.2
CI={}
def full(i):
    t=i/FPS;f=scene(i)
    for (_,a,_,_) in S[1:3]:          # narm jor
        if a<=t<a+.17:
            k=(t-a+.04)/.21;f=f*k+scene(int(a*FPS)-1 if (a*FPS)%1==0 else int(a*FPS))*(1-k)
    if 17.3<t<18.55:f=fx.dread(f,18.55-t)
    f=f.clip(0,255);b=cv2.GaussianBlur(cv2.resize(np.clip(f-165,0,255),(W//4,H//4)),(0,0),9);f=(f+cv2.resize(b,(W,H))*.3)*VG*float(ss(0,.5,t) if t<.5 else 1)
    x=np.clip(f/255,0,1);x=x+.16*(x*x*(3-2*x)-x);x=x**1.08;f=x*255;f=f+GR*(.3+.7*np.clip(f.mean(2,keepdims=True)/60,0,1));o=f.clip(0,255).astype(np.uint8)
    for a,b,x,c in CAP:
        if a<=t<b:
            if x not in CI:
                im=Image.new("RGB",(W,150));ImageDraw.Draw(im).text((W/2,75),x,font=FO,fill=c,anchor="mm",stroke_width=0);sm=Image.new("L",(W,150));ImageDraw.Draw(sm).text((W/2,75),x,font=FO,fill=255,anchor="mm",stroke_width=5)
                tm=Image.new("L",(W,150));ImageDraw.Draw(tm).text((W/2,75),x,font=FO,fill=255,anchor="mm");CI[x]=(np.array(im)[...,::-1].astype(np.float32),cv2.GaussianBlur(np.array(sm).astype(np.float32)/255,(0,0),3)[...,None],np.array(tm).astype(np.float32)[...,None]/255)
            im,sm,tm=CI[x];k=min(1,(t-a)/.12+.2,(b-t)/.12+.2);r=o[905:1055].astype(np.float32);r=r*(1-.85*k*sm);r=r*(1-tm*k)+im*k;o[905:1055]=r.clip(0,255)
    return o
if __name__=="__main__":
    if sys.argv[1]=="t":
        for q in sys.argv[2:]:cv2.imwrite(f"uu_{float(q):05.2f}.jpg",cv2.resize(full(int(float(q)*FPS+.5)),(960,540),interpolation=cv2.INTER_AREA))
    else:
        k,n=map(int,sys.argv[1:3]);a,b=N*k//n,N*(k+1)//n;p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-threads","2","-preset","medium","-crf","15","-pix_fmt","yuv420p",f"seg{k}.mp4"],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(full(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
