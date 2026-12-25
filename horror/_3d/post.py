"""python post.py <film folder> <out.mp4>: fr/*.png -> chamak, kinare andhere, daana, jhatke (horror_fx), captions"""
import sys,os,json,glob,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
Z=os.path.dirname(os.path.abspath(__file__));d=os.path.abspath(sys.argv[1]);sys.path[:0]=[os.path.join(Z,"..","_fx"),d];os.chdir(d);import film,horror_fx as fx
D=json.load(open("data.json",encoding="utf-8"));L={l["id"]:l for l in D["lines"]};F=sorted(glob.glob("fr/*.png"));H,W=cv2.imread(F[0]).shape[:2];k=H/1080;yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1));VG=(1-.5*ss(.55,1.3,np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)*.85)))[...,None];GR=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32),(0,0),.7)[...,None]*2.6
R=np.random.default_rng(3).uniform(0,1,(70,5));fnt=ImageFont.truetype(os.environ.get("CAPFONT","C:/Windows/Fonts/segoeuib.ttf"),int(52*k));C={};SC=film.scares(L);SH=film.shots(L)
def cap(f,t):
    for l in D["lines"]:
        if not l["t0"]<=t<l["t1"]+.12:continue
        if l["id"] not in C:
            import textwrap;c=film.CAPCOL.get(l["who"],(255,255,255));tx="\n".join(textwrap.wrap(l["ro"],58));nl=tx.count("\n")+1;h=int((90+62*nl)*k);m=[]
            for sw in(int(6*k),0):im=Image.new("L",(W,h));ImageDraw.Draw(im).multiline_text((W/2,h/2),tx,font=fnt,fill=255,anchor="mm",align="center",stroke_width=sw,spacing=int(8*k));m.append(np.array(im).astype(np.float32)/255)
            C[l["id"]]=(cv2.GaussianBlur(m[0],(0,0),3*k)[...,None],m[1][...,None],np.float32(c[::-1]))
        s,m,c=C[l["id"]];h=len(s);y=min(int(H-h-20*k),int(900*k));q=min(1,(t-l["t0"])/.12+.2);r=f[y:y+h]*(1-.85*q*s);f[y:y+h]=r*(1-m*q)+c*m*q
    return f
P=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","24","-i","-",*(["-i","mix.flac","-c:a","aac","-b:a","256k","-shortest"] if os.path.exists("mix.flac") and "--mute" not in sys.argv else []),"-vf","scale=1920:1080:flags=lanczos","-c:v","libx264","-preset","medium","-crf","15","-pix_fmt","yuv420p","-movflags","+faststart",sys.argv[2]],stdin=subprocess.PIPE)
ST=int(getattr(film,"QUALITY",{}).get("step",1));NF=int(film.DUR*24)
for i in range(NF):
    p=f"fr/{i-i%ST:05d}.png";t=i/24;f=cv2.imread(p).astype(np.float32)
    b=cv2.GaussianBlur(cv2.resize(np.clip(f-150,0,255),(W//4,H//4)),(0,0),10*k);f=f+cv2.resize(b,(W,H))*.45
    m=np.zeros((H,W),np.float32)
    for x,y,z,a,q in R:                                    # hawa mein garda
        X,Y=((x+.012*t*(z-.5)+.01*np.sin(t*.7+a*9))%1)*W,((y-.01*t*q+.01*np.sin(t*.9+q*9))%1)*H;cv2.circle(m,(int(X),int(Y)),max(1,int((1+2*z)*k)),float(.10+.16*a),-1,cv2.LINE_AA)
    lum=cv2.resize(cv2.GaussianBlur(cv2.resize(f.mean(2),(W//8,H//8)),(0,0),14*k),(W,H))/255;f=f+(cv2.GaussianBlur(m,(0,0),1.6*k)*lum*420)[...,None]*np.float32((.8,.92,1))
    for q,s in SC:
        if 0<q-t<1.6:f=fx.dread(f,q-t)
        if 0<=t-q<.9:f=fx.scare(f,t-q,s)
    if hasattr(film,"grade"):f=film.grade(t,np.asarray(f,np.float32))
    f=np.asarray(f,np.float32)*VG*film.fade(t,L);f=f+GR*(.3+.7*np.clip(f.mean(2,keepdims=True)/60,0,1))
    for tx,sz,yy_,al,col in (film.titles(t) if hasattr(film,"titles") else []):
        key=(tx,sz)
        if key not in C:
            ft=ImageFont.truetype(os.environ.get("TITLEFONT",os.environ.get("CAPFONT","C:/Windows/Fonts/impact.ttf")),int(sz*k));im=Image.new("L",(W,int(sz*k*1.6)));ImageDraw.Draw(im).text((W/2,im.size[1]/2),tx,font=ft,fill=255,anchor="mm");C[key]=np.array(im).astype(np.float32)[...,None]/255
        m=C[key];y0=int(yy_*H-m.shape[0]/2);gl=cv2.GaussianBlur(m,(0,0),10*k)[...,None] if m.ndim==3 else m
        f[y0:y0+m.shape[0]]=f[y0:y0+m.shape[0]]*(1-m*al)+(m*al)*np.float32(col[::-1])+gl.reshape(m.shape)*al*np.float32(col[::-1])*.5
    f=cap(f.clip(0,255),t)
    try:P.stdin.write(f.clip(0,255).astype(np.uint8).tobytes())
    except BrokenPipeError:break
try:P.stdin.close()
except BrokenPipeError:pass
sys.exit(P.wait())
