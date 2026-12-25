"""src9/*.jpg -> c_<naam>.npy. P = (image, x0,y0,x1,y1) pink wale; BG = poore manzar, HB = aadhi image wale"""
import cv2,numpy as np,sys
from concurrent.futures import ProcessPoolExecutor
F=(0,0,1344,756)
P={k:(k,*F) for k in ['mehak', 'mscared', 'mposs', 'mtaal', 'simran', 'sphone', 'scry', 'sposs', 'kamla', 'klamp', 'kscream', 'kdance', 'ramdeen', 'rkneel', 'pinky', 'pbed', 'ammaold', 'amma', 'gula', 'guladance', 'gulcry', 'gulb', 'gfull', 'gface', 'gmouth', 'gfeet', 'ghand', 'gworse', 'gdust', 'rai', 'raihookah', 'gulfall', 'ramyoung', 'mehak_khara', 'mehak_chalna', 'mehak_peeth', 'mehak_daurna', 'mehak_dara', 'mehak_cheekh', 'mehak_mudna', 'mehak_hamla', 'mehak_zakhmi', 'mehak_gussa', 'simran_khara', 'simran_chalna', 'simran_peeth', 'simran_daurna', 'simran_dara', 'simran_cheekh', 'simran_mudna', 'simran_hamla', 'simran_zakhmi', 'simran_gussa', 'kamla_khara', 'kamla_chalna', 'kamla_peeth', 'kamla_daurna', 'kamla_dara', 'kamla_cheekh', 'kamla_mudna', 'kamla_hamla', 'kamla_zakhmi', 'kamla_gussa', 'ramdeen_khara', 'ramdeen_chalna', 'ramdeen_peeth', 'ramdeen_daurna', 'ramdeen_dara', 'ramdeen_cheekh', 'ramdeen_mudna', 'ramdeen_hamla', 'ramdeen_zakhmi', 'ramdeen_gussa', 'gulbadan_khara', 'gulbadan_chalna', 'gulbadan_peeth', 'gulbadan_daurna', 'gulbadan_dara', 'gulbadan_cheekh', 'gulbadan_mudna', 'gulbadan_hamla', 'gulbadan_zakhmi', 'gulbadan_gussa']}
BG=['gate', 'aangan', 'aanganr', 'aangans', 'corridor', 'gap', 'office', 'room9', 'room9n', 'pinkyroom', 'kdoor', 'kroom', 'khaat', 'ngdoor', 'ngin', 'ngwall', 'sickbay', 'mess', 'washroom', 'stairs', 'fire', 'police', 'hospital', 'home', 'mehfil', 'palm', 'tie', 'photo', 'phone', 'register', 'kscar', 'raiphoto', 'skeleton', 'bloodsteps', 'wetsteps', 'plates', 'mirror', 'almari', 'dust', 'scissors', 'corrwalk', 'window', 'underbed', 'phonevid', 'doorfinger', 'puppet', 'pfeet', 'cutankle', 'aftermath', 'rhands', 'kwall', 'stairceil', 'circle', 'gulkamla']
HB={}
sharp=lambda m:cv2.addWeighted(m,1.4,cv2.GaussianBlur(m,(0,0),2.2),-.4,0)
rd=lambda n:cv2.imread(f"src9/{n}.jpg")
def one(k):
    cv2.setNumThreads(1)
    if k in BG:np.save(f"c_{k}.npy",sharp(cv2.resize(rd(k),(2688,1512),interpolation=cv2.INTER_LANCZOS4)));return
    if k in HB:
        n,a,b,c,d=HB[k];m=rd(n)[b:d,a:c];np.save(f"c_{k}.npy",sharp(cv2.resize(m,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)));return
    n,x0,y0,x1,y1=P[k];s=rd(n)[y0:y1,x0:x1];B0=np.median(s[6:60,6:60].reshape(-1,3),0)
    m=np.full((756,1344,3),B0,np.uint8);oy,ox=756-s.shape[0],(1344-s.shape[1])//2;m[oy:,ox:ox+s.shape[1]]=s
    if ox and 0:pass
    m=sharp(cv2.resize(m,(2688,1512),interpolation=cv2.INTER_LANCZOS4));f=m.astype(np.float32);B=np.float32(B0)
    sm=cv2.GaussianBlur(f,(0,0),40);near0=np.linalg.norm(f-B,axis=2)
    w=(near0<45).astype(np.float32);ww=cv2.GaussianBlur(w,(0,0),60)+1e-3;B=np.dstack([cv2.GaussianBlur(f[...,c]*w,(0,0),60)/ww for c in range(3)])*np.clip(ww*8,0,1)[...,None]+B*(1-np.clip(ww*8,0,1)[...,None])
    d=np.linalg.norm(f-B,axis=2);a=np.clip((d-34)/78,0,1)
    n_,l,st,_=cv2.connectedComponentsWithStats((d<55).astype(np.uint8));big=np.array([i for i in range(1,n_) if st[i,4]>90]);bg=np.isin(l,big).astype(np.uint8)
    near=cv2.dilate(bg,np.ones((13,13),np.uint8))>0;a=np.where(near,a,1.);a=np.where(bg>0,0,a).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),.8)
    G=np.where(near[...,None],np.clip((f-(1-a[...,None])*B)/np.maximum(a[...,None],.15),0,255),f)
    sp=(G[...,2]>G[...,1]*1.25)&(G[...,0]>G[...,1]*1.12)&(cv2.dilate(bg,np.ones((31,31),np.uint8))>0)
    if k.startswith(("gul","g")) and k not in ("gula","guladance","gulcry"):sp[:]=False
    e=(near&(a<.999))|sp;g=G[...,1];G[...,2]=np.where(e,np.minimum(G[...,2],g*1.08+6),G[...,2]);G[...,0]=np.where(e,np.minimum(G[...,0],g*1.05+6),G[...,0])
    if 0:
        hp=(G[...,2]>110)&(G[...,1]<70)&(G[...,0]>45)&(G[...,2]>G[...,0]*1.1);a=np.where(cv2.dilate(hp.astype(np.uint8),np.ones((7,7),np.uint8))>0,0,a).astype(np.float32)
    n_,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8));j=1+int(np.argmax(st[1:,4]))
    for i in range(1,n_):
        if st[i,4]<(400 if k!="dog" else 900):a[l==i]=0
    ys,xs=np.where(a>.1);x0,x1,y0,y1=max(0,xs.min()-6),xs.max()+7,max(0,ys.min()-6),ys.max()+7
    np.save(f"c_{k}.npy",np.dstack([G,a*255]).clip(0,255).astype(np.uint8)[y0:y1,x0:x1]);np.save(f"o_{k}.npy",np.array([x0,y0]));return k,(int(x0),int(y0)),(int(x1-x0),int(y1-y0))
if __name__=="__main__":
    K=sys.argv[1:] or [*P,*BG,*HB]
    with ProcessPoolExecutor(3) as p:
        for r in p.map(one,K):
            if r:print(*r)
