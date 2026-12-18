import cv2,numpy as np
m=np.load("c_hand.npy");s=.5;a=cv2.resize(m,None,fx=s,fy=s,interpolation=3);h,w=a.shape[:2]
g=np.full((h,w),cv2.GC_BGD,np.uint8)
q=lambda P:np.int32([(x*4.2*s,y*4.2*s) for x,y in P])
# sheet coords (640x360) 
cv2.fillPoly(g,[q([(0,140),(60,150),(160,170),(200,135),(290,125),(348,145),(345,170),(335,200),(318,212),(312,238),(250,245),(168,245),(130,275),(0,292)])],cv2.GC_PR_FGD)
cv2.fillPoly(g,[q([(0,170),(90,175),(160,185),(170,235),(120,260),(0,272)])],cv2.GC_FGD);cv2.fillPoly(g,[q([(170,185),(215,155),(270,145),(275,165),(250,200),(280,215),(230,232),(175,230)])],cv2.GC_FGD)
cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK)
k=((g==1)|(g==3)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(k);k=(l==1+st[1:,4].argmax()).astype(np.uint8)
k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));K=cv2.resize(k*255,(2688,1512),interpolation=cv2.INTER_CUBIC);K=cv2.GaussianBlur(K,(0,0),2)
K=np.clip((K.astype(np.float32)-90)*1.8,0,255).astype(np.uint8)
hd=np.dstack([m,K]).astype(np.float32);hd[...,:3]*=hd[...,3:]/255;np.save("c_handfg.npy",hd.clip(0,255).astype(np.uint8))
D=cv2.dilate(K,np.ones((45,45),np.uint8));bg=m.copy();Y0=540
for y in range(Y0,1260): bg[y]=m[max(0,2*Y0-y if y<2*Y0 else y-2*Y0)]
W=cv2.GaussianBlur(D,(0,0),9).astype(np.float32)[...,None]/255;bg=(bg*W+m*(1-W)).astype(np.uint8);np.save("c_handbg.npy",bg)
t=bg.astype(np.float32).copy();M=np.float32([[1,0,-230],[0,1,40]]);f=cv2.warpAffine(hd,M,(2688,1512));t=f[...,:3]+t*(1-f[...,3:]/255)
cv2.imwrite("hh.jpg",cv2.resize(np.hstack([bg,t.astype(np.uint8)]),None,fx=.35,fy=.35,interpolation=3))
