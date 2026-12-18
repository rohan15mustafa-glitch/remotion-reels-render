import cv2,numpy as np,glob
K=dict(phone="phone",hand="hand",room="room",house="house",ghost="ghost",scared="scared",ammi="ammi",bilal="bilal")
for k,p in K.items():
    m=cv2.imdecode(np.fromfile(glob.glob(f"src9/{p}*")[0],np.uint8),1)
    m=cv2.resize(m,(2688,1512),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(m,(0,0),2.2); m=cv2.addWeighted(m,1.45,b,-.45,0)
    if k in("phone","ghost","scared","ammi","bilal"):
        f=m.astype(np.float32)
        # local background (gradient): fit plane on border pixels
        ys,xs=np.mgrid[0:1512:12,0:2688:12]; s=f[ys,xs].reshape(-1,3); X=np.c_[xs.ravel()/2688,ys.ravel()/1512,np.ones(xs.size)]
        B0=np.median(f[20:200,20:400].reshape(-1,3),0); ok=np.linalg.norm(s-B0,axis=1)<60; C,_,_,_=np.linalg.lstsq(X[ok],s[ok],rcond=None)
        yy,xx=np.mgrid[0:1512,0:2688].astype(np.float32); B=np.dstack([C[0,c]*xx/2688+C[1,c]*yy/1512+C[2,c] for c in range(3)])
        d=np.linalg.norm(f-B,axis=2); a=np.clip((d-32)/(110-32),0,1)
        n,l,st,_=cv2.connectedComponentsWithStats((d<60).astype(np.uint8)); bg=np.isin(l,[i for i in range(1,n) if st[i,4]>25]).astype(np.uint8)
        near=(cv2.dilate(bg,np.ones((13,13),np.uint8))>0)|(k=='ghost')
        a=np.where(near,a,1.0); a=np.where(bg>0,0,a).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),.8)
        F=np.where(near[...,None],np.clip((f-(1-a[...,None])*B)/np.maximum(a[...,None],.15),0,255),f)
        g=F[...,1]; e=near&((a<.999)|(k=='ghost'))
        F[...,2]=np.where(e,np.minimum(F[...,2],g*1.05+6),F[...,2]); F[...,0]=np.where(e,np.minimum(F[...,0],g*1.05+6),F[...,0])
        np.save(f"c_{k}.npy",np.dstack([F,a*255]).clip(0,255).astype(np.uint8))
        x=F*a[...,None]+np.array([70,50,40])*(1-a[...,None]); cv2.imwrite(f"p_{k}.png",x.astype(np.uint8))
    else: np.save(f"c_{k}.npy",m)