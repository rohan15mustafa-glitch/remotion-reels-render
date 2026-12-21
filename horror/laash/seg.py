"""sheet -> hisse: pehle qataarein (alpha ki ufuqi khali lakeer), phir har qataar mein sutoon (amudi khali lakeer)."""
import sys,cv2,numpy as np,json
sys.path.insert(0,'../_safed');from safed_cut import cut
def runs(v,gap):
    on=v>0;R=[];s=None;z=0
    for i,o in enumerate(on):
        if o:
            if s is None:s=i
            z=0;e=i
        elif s is not None:
            z+=1
            if z>=gap:R.append((s,e+1));s=None
    if s is not None:R.append((s,e+1))
    return R
def boxes(a,rg=6,cg=2,minw=12):
    m=(a>60).astype(np.uint8);e=cv2.erode(m,np.ones((5,5),np.uint8))
    k,l,st,_=cv2.connectedComponentsWithStats(e);B=[]
    for i in range(1,k):
        if st[i,4]<250:continue
        x,y,w,h=st[i,:4];B.append((int(x)-3,int(y)-3,int(w)+6,int(h)+6))
    # chhote tukre (aankh, ungli) qareebi bare mein milao
    big=[b for b in B if b[2]*b[3]>2500];sm=[b for b in B if b[2]*b[3]<=2500]
    for b in sm:
        cx,cy=b[0]+b[2]/2,b[1]+b[3]/2
        for j,g in enumerate(big):
            if g[0]-8<cx<g[0]+g[2]+8 and g[1]-8<cy<g[1]+g[3]+8:break
        else:big.append(b)
    big.sort(key=lambda r:(r[1]//150,r[0]));return big
def boxes_old(a,rg=6,cg=2,minw=12):
    m=(a>60).astype(np.uint8);B=[]
    for y0,y1 in runs(m.sum(1)>2,rg):
        if y1-y0<15:continue
        for x0,x1 in runs(m[y0:y1].sum(0)>0,cg):
            if x1-x0<minw:continue
            ys=np.where(m[y0:y1,x0:x1].sum(1)>0)[0];B.append(tuple(int(q) for q in (x0,y0+ys[0],x1-x0,ys[-1]-ys[0]+1)))
    return B
if __name__=="__main__":
    out={}
    for n in sys.argv[1:]:
        m=cv2.imread(f'src9/{n}.jpg');a=cut(m)[...,3];bx=boxes(a);out[n]=bx;v=m.copy()
        for j,(x,y,w,h) in enumerate(bx):cv2.rectangle(v,(x,y),(x+w,y+h),(0,0,255),1);cv2.putText(v,str(j),(x+2,y+14),0,.5,(255,0,0),2)
        cv2.imwrite(f'seg/{n}.jpg',v);print(n,len(bx))
    json.dump(out,open('seg/boxes.json','w'))
