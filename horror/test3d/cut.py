import cv2,numpy as np
for n in('man','ghost'):
    m=cv2.imread('src9/'+n+'.jpg').astype(np.float32);h,w=m.shape[:2]
    bgm=((m[...,2]-m[...,1]>85)&(m[...,2]>190)).astype(np.float32);k=cv2.GaussianBlur(bgm,(0,0),25)+1e-3
    B=np.dstack([cv2.GaussianBlur(m[...,c]*bgm,(0,0),25)/k for c in range(3)])
    M=cv2.resize(m,(w*2,h*2),interpolation=cv2.INTER_LANCZOS4);B=cv2.resize(B,(w*2,h*2))
    # pink pan = (R-G) ka hissa
    pk=np.clip((M[...,2]-M[...,1]*1.0)/np.maximum(B[...,2]-B[...,1],1),0,1);pb=np.clip((M[...,0]-M[...,1])/np.maximum(B[...,0]-B[...,1],1),0,1)
    q=np.minimum(pk,pb*1.15);a=1-np.clip((q-.05)/.87,0,1)
    core=cv2.erode((a>.9).astype(np.uint8),np.ones((9,9)));n_,l,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));j=1+np.argmax(st[1:,4]);keep=cv2.dilate((l==j).astype(np.uint8),np.ones((9,9)));a*=keep;a=np.where(core>0,1,a)
    n_,l,st,_=cv2.connectedComponentsWithStats((a<.97).astype(np.uint8));sm=np.isin(l,[i for i in range(1,n_) if st[i,4]<(2500 if n=='ghost' else 400)]);pinky=cv2.dilate((q>.6).astype(np.uint8),np.ones((5,5)))>0;a=np.where(sm&~pinky,1,a);a=np.clip((a-.10)/.86,0,1)
    if n=='ghost':a[100:470,1310:1500]=1
    F=np.clip((M-(1-a[...,None])*B)/np.maximum(a[...,None],.2),0,255);g=F[...,1]
    e=(cv2.dilate((a<.98).astype(np.uint8),np.ones((9,9)))>0);lim=1.12 if n=='man' else 1.0
    F[...,2]=np.where(e,np.minimum(F[...,2],g*lim+5),F[...,2]);F[...,0]=np.where(e,np.minimum(F[...,0],g*1.12+5),F[...,0])
    e2=cv2.GaussianBlur(cv2.dilate((a<.98).astype(np.uint8),np.ones((13,13))).astype(np.float32),(0,0),2)[...,None];F=F*e2+(1-e2)*cv2.addWeighted(F,1.6,cv2.GaussianBlur(F,(0,0),1.7),-.6,0).clip(0,255)
    np.save(n+'.npy',np.dstack([F*a[...,None],a*255]).clip(0,255).astype(np.uint8));print(n,F.shape)
