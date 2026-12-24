"""blender -b scene.blend -P render.py -- <film folder> <hissa> <kul> | t <sec> <sec> ...   -> fr/00000.png"""
import sys,os,json,math,re
Z=os.path.dirname(os.path.abspath(__file__));a=sys.argv[sys.argv.index("--")+1:];d=os.path.abspath(a[0]);sys.path[:0]=[Z,d];os.chdir(d)
import bpy,numpy as np
from mathutils import Vector
import harkat,film
from harkat import Clip,Rig,face
D=json.load(open("data.json",encoding="utf-8"));FPS=24;N=int(film.DUR*FPS);L={l["id"]:l for l in D["lines"]};SH=film.shots(L);S=bpy.context.scene
Q=dict(res=(1920,1080),spp=40,**{});Q.update(getattr(film,"QUALITY",{}));test=a[1]=="t"
if os.environ.get("PREVIEW"):Q.update(res=(640,360),spp=8)
S.render.engine="CYCLES";c=S.cycles;c.device="CPU"
GPU=os.environ.get("CYCLES_GPU")
if GPU:                                              # Colab/Kaggle: NVIDIA GPU par
    pr=bpy.context.preferences.addons["cycles"].preferences;pr.compute_device_type=GPU;pr.get_devices()
    for d_ in pr.devices:d_.use=d_.type!="CPU"
    c.device="GPU";print("GPU",[d_.name for d_ in pr.devices if d_.use])
c=S.cycles;c.samples=Q["spp"];c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser="OPENIMAGEDENOISE";c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=2;c.transparent_max_bounces=12;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False
S.render.use_persistent_data=True;S.render.resolution_x,S.render.resolution_y=Q["res"];S.render.resolution_percentage=50 if test and Q["res"][0]>1000 else 100;S.render.image_settings.file_format="PNG";S.view_settings.view_transform="AgX";S.view_settings.look="AgX - Medium High Contrast";S.view_settings.exposure=Q.get("exposure",0)
for t in bpy.data.texts:                             # kirdar scripts (driver functions) har job mein
    if t.name.endswith(".py") and "cloudrig" not in t.name and t.use_module:
        try:exec(compile(t.as_string(),t.name,"exec"),{"__name__":"__main__"})
        except Exception as e:print("SCRIPT masla",t.name,e)
tot=0
for o in bpy.data.objects:                           # memory: subsurf/baal halke
    for m in o.modifiers:
        if m.type=="SUBSURF":m.render_levels=min(m.render_levels,Q.get("subsurf",1))
        if m.type=="PARTICLE_SYSTEM":
            ps=m.particle_system.settings;ps.rendered_child_count=min(ps.rendered_child_count,Q.get("hairchild",8));ps.display_step=min(ps.display_step,3)
    if o.type=="MESH":tot+=len(o.data.polygons)
print("POLYS",tot);S.render.use_persistent_data=Q.get("persistent",False)
O={};R={}
for o in bpy.data.objects:
    if "k" in o:O.setdefault(o["k"],[]).append(o)
    if "studio" in o:import studio_rig;R[o["kirdar"]]=studio_rig.setup_rig(o)
    elif "kirdar" in o:R[o["kirdar"]]=Rig(o)
FC={}
for n,k in film.CAST.items():
    if "face" in k and n in R:import studio_rig;FC[n]=studio_rig.Face(R[n].o,k["face"])
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam"));S.collection.objects.link(cam);S.camera=cam
if hasattr(film,"comp"):film.comp(bpy,S)
rng=np.random.default_rng(5);BL={n:np.cumsum(rng.uniform(1.6,3.6,400))-rng.uniform(0,2) for n in R}
ev=lambda v,t,p:v(t,p) if callable(v) else v
def lips(n,t):
    v={};e=0.
    for a_,b,k,g in D["lips"].get(n,()):
        w=min((t-a_+.045)/.07,(b+.045-t)/.07,1.)
        if w>0:v[k]=max(v.get(k,0),g*w*w*(3-2*w));e=max(e,g*w if k in("viseme_aa","viseme_O","viseme_E") else 0)
    s=sum(v.values())
    if s>1.15:v={k:x*1.15/s for k,x in v.items()}
    return v,e
def frame(i,out):
    t=i/FPS;s=next((s for s in SH if s["t"][0]<=t<s["t"][1]),SH[-1]);p=(t-s["t"][0])/(s["t"][1]-s["t"][0])
    for n,ob in O.items():
        for o in ob:o.hide_render=n not in s["act"]
    for n,A in s["act"].items():
        A={k:ev(v,t,p) if k not in("expr",) else v for k,v in A.items()};cl=Clip.get(f"lib/{A.pop('clip')}.bvh");ex=A.pop("expr",{});gz=A.pop("gaze",(0,0));nob=A.pop("noblink",False);sh=A.pop("tremble",0.);mx=A.pop("mix",None)
        if mx:A["mix"]=(Clip.get(f"lib/{mx[0]}.bvh"),mx[1],mx[2])
        v={k:float(ev(x,t,p)) for k,x in ev(ex,t,p).items()};lp,e=lips(n,t);et=dict(A.pop("extra",{}) or {});h=et.get("Head",(0,0,0));et["Head"]=(h[0]+4*e+sh*math.sin(t*51)*.8,h[1]+sh*math.sin(t*43+1)*.6,h[2]+sh*math.sin(t*47+2));A["extra"]=et
        for k,x in lp.items():v[k]=v.get(k,0)+x
        v["jawOpen"]=v.get("jawOpen",0)+.10*e;v["browInnerUp"]=v.get("browInnerUp",0)+.15*e
        if not nob:
            b=max([0]+[float(np.interp(t-q,(0,.07,.11,.22),(0,1,1,0))) for q in BL[n]]);v["eyeBlinkLeft"]=max(v.get("eyeBlinkLeft",0),b);v["eyeBlinkRight"]=max(v.get("eyeBlinkRight",0),b)
        x,y=gz;x+=.05*math.sin(t*2.3)+.04*math.sin(t*5.1)
        R[n].gaze=(x,y)
        if R[n].EY:A["eyes"]=(x,y)
        else:
            for sd,q in(("Left",x),("Right",-x)):v["eyeLookOut"+sd]=max(0,q);v["eyeLookIn"+sd]=max(0,-q);v["eyeLookUp"+sd]=max(0,y);v["eyeLookDown"+sd]=max(0,-y)
        FM=getattr(film,"FACEMAP",None)
        if FM and R[n].EY:
            u={}
            for k,x_ in v.items():
                for kk,w in FM.get(k,((k,1.),)):u[kk]=min(1.,u.get(kk,0)+x_*w)
            v=u
        R[n].apply(cl,t-s["t"][0],**A)
        if getattr(R[n],"studio",False):
            import studio_rig;studio_rig.write(R[n])
            if n in FC:FC[n].apply(film.face_w(n,v,t))
            bpy.context.view_layer.update()
        else:face(O[n],v)
    C=s["cam"];q=p if C.get("ease")==0 else p*p*(3-2*p)*.6+p*.4;lp3=lambda u:np.asarray(u[0],float)*(1-q)+np.asarray(u[1],float)*q if isinstance(u[0],(tuple,list)) else np.asarray(u,float)
    w=C.get("shake",.6);hh=np.array([math.sin(t*1.3)+.5*math.sin(t*2.9),0,math.sin(t*1.7+1)+.5*math.sin(t*3.7)])*.006*w
    if "on" in C:
        r=R[C["on"]];b=np.array(r.X[C.get("bone","Head")]);F=r.F
        if C.get("hold"):
            if s.get("_b") is None:s["_b"]=b0(s,C);
            b=b*(1-C["hold"])+s["_b"]*C["hold"]
        pos,to=b+F@lp3(C["pos"]),b+F@lp3(C["to"])
    else:pos,to=lp3(C["pos"]),lp3(C["to"])
    pos=pos+hh;cam.location=pos;d_=Vector((to-pos+hh*.5).tolist());cam.rotation_euler=d_.to_track_quat("-Z","Y").to_euler();cam.rotation_euler.rotate_axis("Z",math.radians(ev(C.get("roll",0),t,p)))
    cam.data.lens=float(lp3((C["lens"],)*2 if not isinstance(C["lens"],(tuple,list)) else ([C["lens"][0]],[C["lens"][1]])).ravel()[0]) if isinstance(C["lens"],(tuple,list)) else C["lens"]
    cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=C.get("f",2.8);cam.data.dof.focus_distance=C.get("focus") or max(.2,(np.linalg.norm(np.array(R[C["on"]].X[C.get("bone","Head")])-pos) if "on" in C else np.linalg.norm(to-pos)));cam.data.clip_start=.02
    film.lights(bpy,R,t,p,s);S.render.filepath=out;bpy.ops.render.render(write_still=True)
def b0(s,C):
    A=s["act"][C["on"]];A={k:ev(v,s["t"][0],0) for k,v in A.items() if k in("clip","at","face","t0","travel","ground","z","speed")};cl=Clip.get(f"lib/{A.pop('clip')}.bvh");r=R[C["on"]];o=dict(r.X);f=r.F;r.apply(cl,0,**A);b=np.array(r.X[C.get("bone","Head")]);r.X=o;r.F=f;return b
os.makedirs("fr",exist_ok=True)
if test:F=[int(float(x)*FPS) for x in a[2:]]
else:k,n=int(a[1]),int(a[2]);F=range(N*k//n,N*(k+1)//n)
ST=int(Q.get("step",1))
for i in F:
    if i%ST and not test:continue                    # "twos": har doosra frame, baqi post mein dohraya
    frame(i,os.path.abspath(f"fr/{i:05d}.png"));print("FRAME",i,flush=True)
