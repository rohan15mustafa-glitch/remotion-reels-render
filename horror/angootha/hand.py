"""cut.py ke baad: haath andar wala bistar, khaali form, insaan se bhoot"""
import cv2,numpy as np,morph
b=np.load("c_bedhand.npy");m=np.zeros(b.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([(1030,850),(1095,802),(1170,826),(1140,900),(1112,960),(1112,1125),(945,1125),(950,1040),(990,920)])],255)
m=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.;s=np.roll(b,-185,1);np.save("c_bedin.npy",(b*(1-m)+s*m).astype(np.uint8))
f=np.load("c_form.npy");s=cv2.resize(f,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);h=s[...,0].astype(int)-s[...,2].astype(int);B=(h>6).astype(np.uint8);B[:, :]=cv2.dilate(B,np.ones((9,9),np.uint8))
def wipe(x0,x1):
    k=np.zeros(B.shape,np.uint8);k[125:265,x0:x1]=B[125:265,x0:x1]*255;k=cv2.dilate(k,np.ones((5,5),np.uint8));q=cv2.inpaint(s,k,9,cv2.INPAINT_TELEA);K=cv2.GaussianBlur(cv2.resize(k,(2688,1512)),(0,0),6)[...,None]/255.
    return lambda a:(a*(1-K)+cv2.resize(q,(2688,1512),interpolation=cv2.INTER_CUBIC)*K).clip(0,255).astype(np.uint8)
R=wipe(322,425)(f);np.save("c_form1.npy",R);np.save("c_form0.npy",wipe(225,322)(R))
morph.main("kmorph","karam","kb1","497,380,655,373","708,418,893,411",36);morph.main("amorph","ammi","ammib","409,281,564,281","405,293,563,293",36)
