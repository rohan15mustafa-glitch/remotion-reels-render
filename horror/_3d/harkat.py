"""Asli insaan ki record ki hui harkat (CMU mocap BVH) kisi bhi kirdar par. AI nahi: sirf hisaab."""
import numpy as np
from mathutils import Matrix,Quaternion,Vector
MAP=dict(Hips="Hips",Spine="LowerBack",Spine1="Spine",Spine2="Spine1",Neck="Neck1",Head="Head")
for s in("Left","Right"):MAP.update({s+k:s+k for k in("UpLeg","Leg","Foot","ToeBase","Shoulder","Arm","ForeArm","Hand")})
KID={s+a:s+b for s in("Left","Right") for a,b in(("UpLeg","Leg"),("Leg","Foot"),("Arm","ForeArm"),("ForeArm","Hand"))}
A=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
import re as _re
FING=_re.compile(r"(Thumb|Index|Middle|Ring|Little|Pinky)");LEFT=_re.compile(r"(Left|_L_)")
VROID=dict(Hips="C_Hips",Spine="C_Spine",Spine1="C_Chest",Spine2="C_UpperChest",Neck="C_Neck",Head="C_Head")
for _s,_c in(("Left","L"),("Right","R")):VROID.update({_s+a:f"{_c}_{b}" for a,b in(("UpLeg","UpperLeg"),("Leg","LowerLeg"),("Foot","Foot"),("ToeBase","ToeBase"),("Shoulder","Shoulder"),("Arm","UpperArm"),("ForeArm","LowerArm"),("Hand","Hand"))})
def rot(ax,a):
    c,s=np.cos(a),np.sin(a);o,i=np.zeros_like(a),np.ones_like(a)
    m=dict(X=[[i,o,o],[o,c,-s],[o,s,c]],Y=[[c,o,s],[o,i,o],[-s,o,c]],Z=[[c,-s,o],[s,c,o],[o,o,i]])[ax]
    return np.moveaxis(np.array(m),-1,0)
rz=lambda a:rot("Z",np.array([a]))[0]
def axis(v,a):
    v=np.asarray(v,float)/np.linalg.norm(v);K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def align(a,b):
    a=np.asarray(a,float)/np.linalg.norm(a);b=np.asarray(b,float)/np.linalg.norm(b);c=np.cross(a,b);n=np.linalg.norm(c)
    return np.eye(3) if n<1e-6 else axis(c,np.arctan2(n,a@b))
class Clip:
    C={}
    def __init__(s,f):
        L=open(f).read().split("\n");J,st,off,par,ch=[],[],{},{},[];i=0
        while not L[i].startswith("MOTION"):
            w=L[i].split();i+=1
            if not w:continue
            if w[0] in("ROOT","JOINT"):par[w[1]]=st[-1] if st else None;J.append(w[1]);cur=w[1]
            elif w[0]=="End":cur="_e"
            elif w[0]=="{":st.append(cur)
            elif w[0]=="}":st.pop()
            elif w[0]=="OFFSET" and cur!="_e":off[cur]=np.array(w[1:4],float)
            elif w[0]=="CHANNELS":ch+=[(cur,c) for c in w[2:]]
        n=int(L[i+1].split()[1]);s.dt=float(L[i+2].split()[-1]);D=np.array([l.split() for l in L[i+3:i+3+n]],float);s.n=len(D)
        W,P={},{}
        for j in J:
            R=np.tile(np.eye(3),(s.n,1,1));p=np.tile(off[j],(s.n,1))
            for k,(q,c) in enumerate(ch):
                if q!=j:continue
                if c.endswith("position"):p[:,"XYZ".index(c[0])]=D[:,k]+(off[j]["XYZ".index(c[0])] if 0 else 0)
                else:R=R@rot(c[0],np.radians(D[:,k]))
            q=par[j]
            W[j]=R if q is None else W[q]@R;P[j]=p if q is None else P[q]+np.einsum("nij,nj->ni",W[q],np.tile(off[j],(s.n,1)))
        s.R={j:A@(W[j]@W[j][0].T)@A.T for j in J};s.P=P["Hips"]@A.T
        s.dir={a:A@(P[b][0]-P[a][0]) for a,b in KID.items()}
        s.hip=s.P[0,2]-min((P[k][0]@A.T)[2] for k in("LeftFoot","RightFoot"))
    @classmethod
    def get(c,f):
        if f not in c.C:c.C[f]=c(f)
        return c.C[f]
    def at(s,t):
        x=np.clip(t/s.dt+1,1,s.n-1.001);i=int(x);return i,x-i
    def pose(s,t):
        i,u=s.at(t);o={}
        for j,R in s.R.items():
            q=Matrix(R[i]).to_quaternion().slerp(Matrix(R[i+1]).to_quaternion(),u);o[j]=np.array(q.to_matrix())
        return o,s.P[i]*(1-u)+s.P[i+1]*u
    def head(s,t,travel=1.):
        """shuru mein rukh: chal raha ho to chalne ki simt, warna kulhon (seene) ki simt"""
        i,_=s.at(t);e,_=s.at(t+1.2);d=s.P[e]-s.P[i]
        if travel<=.05 or np.hypot(*d[:2])<s.hip*.6:d=s.R["Hips"][i]@np.array([0,-1,0.])
        return np.arctan2(d[0],-d[1])
class Rig:
    def __init__(s,arm,vbones=None,nmap=None):
        s.o=arm;s.virtual=vbones is not None;s.B=list(vbones) if s.virtual else [b for b in arm.data.bones];nm={b.name for b in s.B}
        if nmap:s.N=dict(nmap)
        elif "J_Bip_C_Hips" in nm:s.N={k:"J_Bip_"+v for k,v in VROID.items()}
        else:s.N={k:"mixamorig:"+k for k in [*MAP,*KID,"LeftHand","RightHand","LeftToeBase","RightToeBase"]}
        s.K={v:k for k,v in s.N.items()};s.FG={b.name for b in s.B if FING.search(b.name)};s.EY=[n for n in nm if n in("J_Adj_L_FaceEye","J_Adj_R_FaceEye")]
        s.B.sort(key=lambda b:len(b.parent_recursive));s.rest={b.name:np.array(b.matrix_local.to_3x3()) for b in s.B};s.hd={b.name:np.array(b.head_local) for b in s.B}
        for p in ([] if s.virtual else arm.pose.bones):p.rotation_mode="QUATERNION"
        s.W={};s.X={}
    def h(s,k):return s.hd[s.N[k]]
    def r(s,k):return s.rest[s.N[k]]
    def apply(s,clip,t,at=(0,0),face=0.,speed=1.,t0=0.,travel=1.,ground=True,look=None,lookw=1.,arms=None,curl=(18,18),handscale=1.,extra=None,z=0.,lean=0.,mix=None,eyes=(0,0),legs=None,sit=None,turn=0.,calm=.75,upright=.5):
        """clip ko kirdar par: at/face = jagah aur rukh (0 = -Y), look = duniya ka nuqta jise sar dekhe, arms={'Right':(upar,agla)} simt kirdar ke apne nazariye se, extra={'Head':(x,y,z deg)}"""
        o=s.o;sc=o.scale[0];D,P=clip.pose(t0+t*speed);h0=clip.head(t0+t*speed if travel<=.05 else t0,travel);Y=rz(np.radians(face)-h0+0.)
        if turn:Y=rz(np.radians(turn))@Y
        if mix:
            c2,q0,w=mix;D2,_=c2.pose(q0+t*speed);Y2=rz(np.radians(face)-c2.head(q0));Yi=Y.T
            for j in D:
                a,b=Matrix(D[j]).to_quaternion(),Matrix(Yi@Y2@D2[j]).to_quaternion();D[j]=np.array(a.slerp(b,w).to_matrix())
        f=s.h("Hips")[2]/(clip.hip+1e-9)*.93;p0=clip.pose(t0)[1];tr=Y@((P-p0)*np.array([travel,travel,0]))*f
        F=rz(np.radians(face));R={};rel={}
        want={}
        for b,j in MAP.items():
            C=align(s.dirn(b),clip.dir[b]) if b in KID else (align(s.dirn(b[:-4]+"ForeArm"),clip.dir[b[:-4]+"ForeArm"]) if b.endswith("Hand") else np.eye(3))
            want[b]=Y@D[j]@C@s.r(b)
        if calm or upright:                                       # mocap ka jhukna/sar ghoomna kam: seedha baitha/khara
            for b_,pa in([("Spine1","Spine"),("Spine2","Spine1")] if upright else [])+([("Neck","Spine2"),("Head","Neck")] if calm else []):
                if b_ not in want or pa not in want:continue
                nt=want[pa]@s.r(pa).T@s.r(b_);q=Matrix(want[b_]).to_quaternion();qn=Matrix(nt).to_quaternion()
                want[b_]=np.array(q.slerp(qn,calm if b_ in("Neck","Head") else upright).to_matrix())
        if lean:want["Spine2"]=axis(F@[1,0,0],np.radians(lean))@want["Spine2"];want["Spine1"]=axis(F@[1,0,0],np.radians(lean*.5))@want["Spine1"]
        for sd,v in(arms or {}).items():
            w=v[2] if len(v)>2 else 1.
            for b,d in((sd+"Arm",v[0]),(sd+"ForeArm",v[1])):
                r=align(want[b][:,1],F@np.asarray(d,float));q=Quaternion().slerp(Matrix(r).to_quaternion(),w);want[b]=np.array(q.to_matrix())@want[b]
            want[sd+"Hand"]=want[sd+"ForeArm"]@s.r(sd+"ForeArm").T@s.r(sd+"Hand")
        for sd,v in(legs or {}).items():
            for b,d in((sd+"UpLeg",v[0]),(sd+"Leg",v[1])):
                r=align(want[b][:,1],F@np.asarray(d,float));want[b]=r@want[b]
            want[sd+"Foot"]=want[sd+"Leg"]@s.r(sd+"Leg").T@s.r(sd+"Foot")
        for b,e in(extra or {}).items():
            q=[np.radians(k) for k in e];want[b]=F@axis([1,0,0],q[0])@axis([0,1,0],q[1])@axis([0,0,1],q[2])@F.T@want[b]
        pos={}
        def fk():
            for b in s.B:
                n=b.name;k=s.K.get(n,"-");pn=b.parent.name if b.parent else None
                rel[n]=s.rest[pn].T@s.rest[n] if pn else s.rest[n];base=R[pn]@rel[n] if pn else rel[n]
                pos[n]=pos[pn]+R[pn]@(s.rest[pn].T@(s.hd[n]-s.hd[pn])) if pn else s.hd[n]
                if k in want:R[n]=want[k]
                elif n in s.FG:
                    c=curl[0 if LEFT.search(n) else 1]*(.45 if "Thumb" in n else 1.);R[n]=base@axis([1,0,0],np.radians(c))
                elif n in s.EY:R[n]=axis(F@[0,0,1],np.radians(-18*eyes[0]))@axis(F@[1,0,0],np.radians(12*eyes[1]))@base
                else:R[n]=base
        fk()
        if look is not None:
            hp=pos[s.N["Head"]]*sc+np.array([*at,z])+tr*sc;d=np.asarray(look,float)-hp;d/=np.linalg.norm(d)
            fw=want["Head"]@s.r("Head").T@np.array([0,-1,0.])
            yw=np.clip(np.arctan2(d[0],-d[1])-np.arctan2(fw[0],-fw[1]),-np.pi,np.pi);yw=np.clip((yw+np.pi)%(2*np.pi)-np.pi,-np.radians(80),np.radians(80))*lookw
            pt=np.clip(np.arcsin(np.clip(d[2],-1,1))-np.arcsin(np.clip(fw[2],-1,1)),-np.radians(40),np.radians(40))*lookw
            Rz=lambda q:axis([0,0,1],-q);side=np.cross(fw,[0,0,1]);side=side/(np.linalg.norm(side)+1e-9)
            for b_,w_ in(("Neck",.4),("Head",.6)):want[b_]=axis(side,-pt*w_)@Rz(yw*w_)@want[b_]
            fk()
        hz=0.
        if sit is not None:hz=(sit-z)/sc-pos[s.N["Hips"]][2]-tr[2]
        elif ground:hz=-min(pos[s.N[k]][2]-s.h(k)[2] for k in [q for q in("LeftFoot","RightFoot","LeftToeBase","RightToeBase") if q in s.N])
        else:hz=(P[2]-clip.P[0,2])*f
        s.hipoff=tr+np.array([0,0,hz]);s.Rw=R
        for b in ([] if s.virtual else s.B):
            n=b.name;pb=o.pose.bones[n];base=R[b.parent.name]@rel[n] if b.parent else rel[n];pb.rotation_quaternion=Matrix(base.T@R[n]).to_quaternion()
            if n==s.N["Hips"]:pb.location=Vector(s.rest[n].T@(tr+np.array([0,0,hz])))
            if s.K.get(n,"").endswith("Hand"):pb.scale=(handscale,)*3
        o.location=(at[0],at[1],z);s.R=R
        s.X={s.K.get(n,n):(pos[n]+tr+np.array([0,0,hz]))*sc+np.array([at[0],at[1],z]) for n in pos};s.F=F;return s
    def dirn(s,b):return s.h(KID[b])-s.h(b)
FACE=__import__("re").compile(r"(viseme_|(brow|cheek|eye|jaw|mouth|nose|tongue)[A-Z]|.*Fcl_|phata$)")
def face(objs,v):
    """munh, aankh, taasurat: {'viseme_aa':.8,'eyeBlinkLeft':1}"""
    for o in objs:
        k=getattr(o.data,"shape_keys",None) if o.type=="MESH" else None
        for q in (k.key_blocks if k else ()):
            if FACE.match(q.name):q.slider_max=2;q.value=float(v.get(q.name.split("Fcl_")[-1],0))
