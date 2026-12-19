import cv2,numpy as np,glob,os,sys
from concurrent.futures import ProcessPoolExecutor
CH="fride dreach bilal scared dead".split()
def one(p):
    cv2.setNumThreads(1);k=os.path.basename(p)[:-4]
    m=cv2.imdecode(np.fromfile(p,np.uint8),1)
    m=cv2.resize(m,(2688,1512),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(m,(0,0),2.2); m=cv2.addWeighted(m,1.4,b,-.4,0)
    if k not in CH: np.save(f"c_{k}.npy",m); return
    f=m.astype(np.float32);ys,xs=np.mgrid[0:1512:12,0:2688:12];s=f[ys,xs].reshape(-1,3);X=np.c_[xs.ravel()/2688,ys.ravel()/1512,np.ones(xs.size)]
    B0=np.median(f[20:200,20:400].reshape(-1,3),0);ok=np.linalg.norm(s-B0,axis=1)<60;C=np.linalg.lstsq(X[ok],s[ok],rcond=None)[0]
    yy,xx=np.mgrid[0:1512,0:2688].astype(np.float32);B=np.dstack([C[0,c]*xx/2688+C[1,c]*yy/1512+C[2,c] for c in range(3)])
    d=np.linalg.norm(f-B,axis=2);a=np.clip((d-32)/(110-32),0,1) if k!='farmer' else np.clip((d-14)/40,0,1)
    n,l,st,_=cv2.connectedComponentsWithStats((d<(26 if k=='farmer' else 55)).astype(np.uint8));big=np.array([i for i in range(1,n) if st[i,4]>(60 if k!='farmer' else 60000)]);bg=np.isin(l,big).astype(np.uint8)
    near=cv2.dilate(bg,np.ones((13,13),np.uint8))>0
    a=np.where(near,a,1.0);a=np.where(bg>0,0,a).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),.8)
    F=np.where(near[...,None],np.clip((f-(1-a[...,None])*B)/np.maximum(a[...,None],.15),0,255),f)
    # pink despill: kinara aur baal
    sp=(F[...,2]>F[...,1]*1.25)&(F[...,0]>F[...,1]*1.12)&(cv2.dilate(bg,np.ones((31,31),np.uint8))>0)
    e=(near&(a<.999))|sp;g=F[...,1]
    F[...,2]=np.where(e,np.minimum(F[...,2],g*1.08+6),F[...,2]);F[...,0]=np.where(e,np.minimum(F[...,0],g*1.05+6),F[...,0])
    # alag tairte dhabbe hatao (chhote)
    n,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8))
    for i in range(1,n):
        if st[i,4]<40:a[l==i]=0
    hp=(F[...,2]>170)&(F[...,1]<105)&(F[...,0]>85)&(F[...,2]>F[...,0]*1.2)&(F[...,0]>F[...,1]*1.25)
    if k in("gback","gcoat"): a=np.where(cv2.dilate(hp.astype(np.uint8),np.ones((5,5),np.uint8))>0,0,a).astype(np.float32)
    if k=="hcoin":   # sikkon se sarkari nishan mitao
        mk=np.zeros(a.shape,np.uint8);OX=0
        for c in((1139,1015),(1294,1147)):cv2.ellipse(mk,(c,(66,80),38),255,-1)
        mk=cv2.GaussianBlur(mk,(0,0),4)[...,None]/255.;F=F*(1-mk)+cv2.GaussianBlur(cv2.medianBlur(F.clip(0,255).astype(np.uint8),61),(0,0),9).astype(np.float32)*mk
    ys,xs=np.where(a>.1);x0,x1,y0,y1=xs.min()-6,xs.max()+7,ys.min()-6,ys.max()+7;x0=max(0,x0);y0=max(0,y0)
    o=np.dstack([F,a*255]).clip(0,255).astype(np.uint8)[y0:y1,x0:x1];np.save(f"c_{k}.npy",o);np.save(f"o_{k}.npy",np.array([x0,y0]))
    return k,(int(x0),int(y0)),o.shape
if __name__=="__main__":
    with ProcessPoolExecutor(3) as p:
        for r in p.map(one,sorted(glob.glob("src9/*.jpg"))):
            if r: print(*r)
    # gaon ka aadmi: wahi banda, barhe hue haath ke baghair
    c=np.load("c_dreach.npy");o=np.load("o_dreach.npy");m=np.zeros(c.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(np.float32([[703,196],[740,205],[915,215],[915,340],[700,290]])*2-o)],255);c[...,3][m>0]=0;np.save("c_vill.npy",c);np.save("o_vill.npy",o)
