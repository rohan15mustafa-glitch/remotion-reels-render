"""waqt, camera, laltain: shader aur composite dono yahin se lete hain"""
import numpy as np
FPS,W,H,DUR=24,1920,816,20.0;N=int(FPS*DUR)
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
S=[("A",0,3.4),("B",3.4,8.8),("C",8.8,11.6),("D",11.6,14.0),("E1",14.0,15.5),("E2",15.5,17.4),("F",17.4,18.5),("G",18.5,20.01)]
def shot(t):
    for n,a,b in S:
        if a<=t<b:return n,a,b,(t-a)/(b-a)
def lamp(t):
    v=1+.07*np.sin(t*21)+.05*np.sin(t*13.7+1)+.04*np.sin(t*37)
    if 7.0<t<8.8:v*=1-.45*np.exp(-((t-7.25)/.07)**2)-.35*np.exp(-((t-7.9)/.09)**2)
    K=[(11.6,1),(12.1,1),(12.2,.35),(12.3,.9),(12.42,0),(12.72,0),(12.78,.95),(13.14,.8),(13.2,0),(13.44,0),(13.5,1.05),(13.86,.9),(13.92,0),(14.0,0),(14.02,.6),(14.35,.85),(18.15,.8),(18.24,.25),(18.3,.6),(18.38,0),(18.5,0),(18.56,1),(19.5,1)]
    if t>=11.6:v*=np.interp(t,*zip(*K))
    return float(max(v,0))
def cam(t):
    n,a,b,p=shot(t);e=ss(0,1,p);hx,hy=.012*np.sin(t*1.3),.010*np.sin(t*1.9+1)
    if n=="A":ro=(-.35+.25*p,1.25+.12*p,3.4-2.6*p);ta=(.15,1.55,-8);f=1.35
    elif n=="B":ro=(.35-.12*p,1.6,1.6-.35*p);ta=(-.35,1.62,-8);f=1.9
    elif n=="C":ro=(-.5+.18*p,1.62,1.1-.2*p);ta=(.7,1.65,-8);f=2.3
    elif n=="D":ro=(.05,1.5,1.2-.5*p);ta=(0,1.5,-8);f=1.55
    elif n=="E1":ro=(.2,1.55,1.4-.2*p);ta=(-.2,1.7,-8);f=1.9
    elif n=="E2":ro=(-.3+.1*p,1.7,.6-.2*p);ta=(.5,1.9,-8);f=2.2
    elif n=="F":ro=(-.4,1.6,1.0-.2*p);ta=(.6,1.65,-8);f=2.4
    else:ro=(0,1.6,.8);ta=(0,1.7,-8);f=1.6
    return (ro[0]+hx,ro[1]+hy,ro[2]),ta,f
def basis(t):
    ro,ta,f=cam(t);ro=np.array(ro,float);w=np.array(ta,float)-ro;w/=np.linalg.norm(w);u=np.cross(w,(0,1,0));u/=np.linalg.norm(u);return ro,u,np.cross(u,w),w,f
def proj(t,P):
    ro,u,v,w,f=basis(t);d=np.array(P,float)-ro;z=d@w;s=f*H/2/z;return W/2+(d@u)*s,H/2-(d@v)*s,s
def lampx(t):return (.38+.10*np.sin(t*1.25),2.42,-2.6+.05*np.sin(t*1.7))
