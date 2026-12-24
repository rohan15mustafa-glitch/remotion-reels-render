"""Blender Studio (CloudRig) kirdar: append, IK->FK, mocap FK controls par, chehra pose-library / ACT controls se."""
import bpy,re,os,math,numpy as np
from mathutils import Matrix,Vector,Euler,Quaternion
import harkat
PAT=dict(Hips=[r"^MSTR-Spine_Torso$",r"^MSTR-Pelvis$",r"^TORSO-Spine$",r"^MSTR-Torso$"],Spine=[r"^FK-Spine$"],Spine1=[r"^FK-RibCage$",r"^FK-Belly$"],Spine2=[r"^FK-Chest$"],Neck=[r"^FK-Neck$"],Head=[r"^FK-Head$"])
for s,c in(("Left","L"),("Right","R")):
    PAT.update({s+"Shoulder":[rf"^FK-Shoulder\.{c}$",rf"^MSTR-Clavicle\.{c}$"],s+"Arm":[rf"^FK-Upper[aA]rm\.{c}$"],s+"ForeArm":[rf"^FK-Forearm\.{c}$"],s+"Hand":[rf"^FK-Wrist\.{c}$",rf"^FK-Hand\.{c}$"],
      s+"UpLeg":[rf"^FK-Thigh\.{c}$"],s+"Leg":[rf"^FK-Shin\.{c}$",rf"^FK-Knee\.{c}$"],s+"Foot":[rf"^FK-Foot\.{c}$"],s+"ToeBase":[rf"^FK-Toes?\.{c}$"]})
class VB:
    def __init__(s,name,parent,ml,head):s.name=name;s.parent=parent;s.matrix_local=ml;s.head_local=head
    @property
    def parent_recursive(s):
        o=[];p=s.parent
        while p:o.append(p);p=p.parent
        return o
def fcurves(a):
    if getattr(a,"fcurves",None) is not None and len(a.fcurves):return list(a.fcurves)
    o=[]
    for L in getattr(a,"layers",[]):
        for st in L.strips:
            for cb in st.channelbags:o+=list(cb.fcurves)
    return o
def pose_of(a):
    """pose asset -> {bone:{prop:[v..]}}"""
    P={}
    for fc in fcurves(a):
        m=re.match(r'pose\.bones\["(.+?)"\]\.(\w+)',fc.data_path)
        if not m:continue
        b,p=m.groups();v=fc.evaluate(fc.range()[0]);d=P.setdefault(b,{}).setdefault(p,{});d[fc.array_index]=v
    return P
class Studio:
    def __init__(s,name,d,blend):
        """d: coll (CH-xyz), scale, face (dict), hide (list of object name fragments)"""
        s.name,s.d=name,d;old=set(bpy.data.objects)
        with bpy.data.libraries.load(blend,link=False) as (src,dst):
            dst.collections=[c for c in src.collections if c==d.get("coll") or (not d.get("coll") and c.startswith("CH-"))]
            dst.actions=list(src.actions);dst.texts=[t for t in src.texts if t.endswith(".py")]
        for c in dst.collections:bpy.context.scene.collection.children.link(c)
        for t in dst.texts:                                     # kirdar ki apni scripts (aankh ke shader driver waghera)
            if t and t.name.endswith(".py") and "cloudrig" not in t.name:
                t.use_module=True
                try:exec(compile(t.as_string(),t.name,"exec"),{"__name__":"__main__"});print("SCRIPT chali",t.name)
                except Exception as e:print("SCRIPT masla",t.name,e)
        s.objs=[o for o in bpy.data.objects if o not in old];s.arm=max((o for o in s.objs if o.type=="ARMATURE"),key=lambda o:len(o.data.bones))
        bd=os.path.dirname(os.path.abspath(blend))
        for im in bpy.data.images:                               # library ke relative raaste theek
            fp=im.filepath
            if fp.startswith("//") and not im.packed_file:
                q=os.path.normpath(os.path.join(bd,fp[2:]))
                if os.path.exists(q):im.filepath=q
        for o in s.objs:
            if "dart" in o.name.lower():o.hide_render=True
        for o in s.objs:
            o["k"]=name
            if any(f in o.name for f in d.get("hide",())):o.hide_render=True
            if "cornea" in o.name.lower():o.visible_shadow=False          # sheeshe jaisi cornea: roshni iris tak jaye
            cn=" ".join(c.name.lower() for c in o.users_collection)
            if any(w in cn for w in("viewport","widget","helper","wgt")) or any(w in o.name.lower() for w in("viewport","nomask","wgt-")):o.hide_render=True;print("CHHUPA",o.name)
            if o.type=="ARMATURE" and o is not s.arm:o.hide_render=True
            if o.type=="MESH" and o.name.startswith(("WGT","VIS","GEO-") ) and "WGT" in o.name:o.hide_render=True
        s.arm["kirdar"]=name;s.arm["studio"]=name;s.arm.scale=(d.get("scale",1.),)*3
        for pb in s.arm.pose.bones:                                     # IK -> FK, quality ooncha
            for k in list(pb.keys()):
                if re.match(r"^ik_(left|right|arm|leg|spine|fingers)",k) and not re.search("stretch|pole|parents",k):pb[k]=0.
                if k in d.get("props",{}):pb[k]=d["props"][k]
        bpy.context.view_layer.update();print("STUDIO",name,len(s.objs),"bones",len(s.arm.pose.bones))
    @staticmethod
    def rigify(arm):
        """FK controls ka virtual dhaancha (Rig ko dene ke liye)"""
        nm=[b.name for b in arm.data.bones];N={}
        for k,ps in PAT.items():
            for p in ps:
                h=[n for n in nm if re.match(p,n)]
                if h:N[k]=h[0];break
        V={};bones=arm.data.bones
        def anc(n):
            b=bones[n].parent
            while b and b.name not in N.values():b=b.parent
            return b.name if b else None
        order=sorted(N.items(),key=lambda kv:len(bones[kv[1]].parent_recursive))
        for k,n in order:
            p=anc(n);V[n]=VB(n,V.get(p),bones[n].matrix_local.copy(),bones[n].head_local.copy())
        return [V[n] for _,n in order],N
def setup_rig(arm):
    vb,N=Studio.rigify(arm);r=harkat.Rig(arm,vb,N);r.order=[n for n in (b.name for b in vb)];r.studio=True;return r
def write(r):
    """Rig.Rw (duniya rotations) -> FK controls ke pose matrix, darja ba darja"""
    arm=r.o;P=arm.pose.bones;depth={}
    for n in r.order:depth.setdefault(len(arm.data.bones[n].parent_recursive),[]).append(n)
    for pb in P:
        if pb.name in r.order:pb.rotation_mode="QUATERNION";pb.rotation_quaternion=(1,0,0,0);pb.location=(0,0,0)
    bpy.context.view_layer.update();hp=r.N["Hips"]
    for dl in sorted(depth):
        for n in depth[dl]:
            M=P[n].matrix.copy();R3=Matrix(np.asarray(r.Rw[n]).tolist());new=R3.to_4x4()
            sc=M.to_scale();new=new@Matrix.Diagonal((*sc,1.))
            new.translation=Vector((np.array(arm.data.bones[n].head_local)+r.hipoff).tolist()) if n==hp else M.translation
            P[n].matrix=new
        bpy.context.view_layer.update()
    hd=P[r.N["Head"]];F=r.F;g=getattr(r,"gaze",(0,0))                       # aankhon ka nishana chehre ke saamne
    fw=Vector((F@np.array([.35*g[0],-1.,.25*g[1]])).tolist());hp=arm.matrix_world@hd.head
    for tn in("MSTR-TGT-Eyes","TGT-Eyes","MSTR-Eyes_Target","Eyes_Target"):
        if tn in P and not len(P[tn].constraints):
            M=P[tn].matrix.copy();M.translation=arm.matrix_world.inverted()@(hp+fw*1.2);P[tn].matrix=M;bpy.context.view_layer.update();break
    r.X={k:np.array(arm.matrix_world@P[n].head) for k,n in r.N.items()};r.X.update({k+"_tail":np.array(arm.matrix_world@P[n].tail) for k,n in r.N.items()})
class Face:
    """chehra: pose assets ka mel (Snow/Rex/Einar) ya ACT/jaw controls (Rain)"""
    def __init__(s,arm,spec):
        s.arm=arm;s.spec=spec;s.P={};s.base={}
        names={a.name:a for a in bpy.data.actions if a.asset_data}
        for key,act in spec.get("poses",{}).items():
            if act in names:s.P[key]=pose_of(names[act])
        if "neutral" in spec and spec["neutral"] in names:s.base=pose_of(names[spec["neutral"]])
        bones=set().union(*[set(p) for p in s.P.values()]) if s.P else set();s.bones=bones
        s.rest={b:dict(location=tuple(arm.pose.bones[b].location),rotation_quaternion=tuple(arm.pose.bones[b].rotation_quaternion),rotation_euler=tuple(arm.pose.bones[b].rotation_euler),scale=tuple(arm.pose.bones[b].scale)) for b in bones if b in arm.pose.bones}
        s.act={}
        for pb in arm.pose.bones:                                       # ACT control -> action constraint ki had
            for c in pb.constraints:
                if c.type=="ACTION" and getattr(c,"subtarget",""):s.act.setdefault(c.subtarget,(c.transform_channel,c.min,c.max,c.target_space))
        print("FACE poses",list(s.P),"act",sorted(s.act)[:40])
    def apply(s,w):
        """w: {pose key: wazan, 'jaw':0-1, 'act:<bone>':-1..1}"""
        A=s.arm.pose.bones
        for b,r in s.rest.items():
            pb=A[b]
            for p,v in r.items():setattr(pb,p,v)
        for b in s.bones:
            if b not in A:continue
            pb=A[b];bs=s.base.get(b,{})
            for p in("location","rotation_quaternion","rotation_euler","scale"):
                cur=list(getattr(pb,p));base=[bs.get(p,{}).get(i,cur[i]) for i in range(len(cur))];acc=list(base)
                for k,wt in w.items():
                    q=s.P.get(k,{}).get(b,{}).get(p)
                    if q and wt:
                        for i,v in q.items():acc[i]+=wt*(v-base[i])
                setattr(pb,p,acc)
        for k,v in w.items():
            if k.startswith("act:") and k[4:] in A and k[4:] in s.act:
                ch,lo,hi,_=s.act[k[4:]];pb=A[k[4:]];x=hi*v if v>=0 else -lo*v
                ax="XYZ".index(ch[-1])
                if ch.startswith("LOCATION"):l=list(pb.location);l[ax]=x;pb.location=l
                elif ch.startswith("ROTATION"):pb.rotation_mode="XYZ";e=list(pb.rotation_euler);e[ax]=math.radians(x) if abs(x)>3.2 else x;pb.rotation_euler=e
                else:q=list(pb.scale);q[ax]=x;pb.scale=q
        j=s.spec.get("jaw")
        if j and "jaw" in w:
            pb=A[j[0]];pb.rotation_mode="XYZ";e=list(pb.rotation_euler);e["XYZ".index(j[1])]=math.radians(j[2])*w["jaw"];pb.rotation_euler=e
