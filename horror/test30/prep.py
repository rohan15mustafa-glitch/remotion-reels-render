"""kb7 (saya) ka pink hatao"""
import cv2,numpy as np
m=cv2.resize(cv2.imread("../angootha/src9/kb7.jpg"),(2688,1512),interpolation=cv2.INTER_CUBIC).astype(np.float32);B=np.median(m[8:80,8:80].reshape(-1,3),0);d=np.linalg.norm(m-B,axis=2);a=np.clip((d-34)/78,0,1)
n,l,s,_=cv2.connectedComponentsWithStats((d<60).astype(np.uint8));bg=np.isin(l,[i for i in range(1,n) if s[i,4]>90]).astype(np.uint8);a=np.where(cv2.dilate(bg,np.ones((11,11),np.uint8))>0,a,1.);a=np.where(bg>0,0,a);g=m[...,1];e=a<.999
m[...,2]=np.where(e,np.minimum(m[...,2],g*1.1+6),m[...,2]);m[...,0]=np.where(e,np.minimum(m[...,0],g*1.1+6),m[...,0]);cv2.imwrite("kb7.png",np.dstack([m,a*255]).clip(0,255).astype(np.uint8)[44:1512,258:2442])
