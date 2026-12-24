"""Gali (10 sec): anime 3D larka raat ki blocky gali mein, dhund mein laal aankhon wala saya. Andaz: user ka reference (sirf dekh kar)."""
import math
DUR=10.0
QUALITY=dict(res=(1280,720),spp=20,exposure=0.)
MODELS=[];TEXTURES=[]
CAST=dict(
 rehan=dict(vrm="Sakurada_Fumiriya",scale=1.0,tint=dict(Tops=(.035,.035,.04),Bottoms=(.03,.03,.035),Shoes=(.05,.05,.05),HAIR=(.05,.05,.06),AccessoryNeck=(.9,.08,.06),FaceBrow=(.3,.3,.3)),rough=.6),
 saya=dict(vrm="Sakurada_Fumiriya",scale=1.6,black=True,shaggy=.06,glow=dict(EyeIris=(1.,.04,.02,40),EyeWhite=(1.,.06,.03,8))))
VOICES=dict(rehan=("ur-PK-AsadNeural","+6%","+10Hz"),saya=("hi-IN-MadhurNeural","-12%","-20Hz"))
CAPCOL=dict(rehan=(255,225,190),saya=(240,60,60))
LINES=[dict(id="1",who="rehan",tts="کوئی... ہے وہاں؟",ro="Koi... hai wahan?",at=3.55),
 dict(id="2",who="saya",tts="मैं... तेरे पीछे हूँ।",ro="Main... tere peeche hoon.",at=5.75,fx="bhoot",gain=1.2)]
JH=8.75
FACEMAP=dict(viseme_aa=(("MTH_A",1.),),viseme_O=(("MTH_O",1.),),viseme_E=(("MTH_E",1.),),viseme_I=(("MTH_I",1.),),viseme_U=(("MTH_U",1.),),viseme_CH=(("MTH_I",.6),),viseme_SS=(("MTH_I",.5),),viseme_DD=(("MTH_E",.4),),viseme_nn=(("MTH_E",.3),),viseme_kk=(("MTH_A",.35),),viseme_RR=(("MTH_O",.4),),viseme_FF=(("MTH_U",.4),),viseme_TH=(("MTH_E",.3),),viseme_PP=(),
 eyeBlinkLeft=(("EYE_Close_L",1.),),eyeBlinkRight=(("EYE_Close_R",1.),),jawOpen=(("MTH_A",.6),),browInnerUp=(("BRW_Sorrow",.8),))
FEAR=dict(BRW_Sorrow=.9,EYE_Surprised=.55,MTH_Sorrow=.35)
SCARE=dict(BRW_Surprised=1.,EYE_Surprised=1.,MTH_Surprised=.6,MTH_A=.3)
G=(1.5,9.5)                                         # saya ki jagah
def shots(L):
    return [
 dict(t=(0,3.0),act=dict(rehan=dict(clip="91_18",t0=1.,at=(.1,4.6),face=0,travel=1.,look=lambda t,p:(-2+4*p,-3,1.4),expr=dict(BRW_Sorrow=.5),curl=(6,6))),
   cam=dict(pos=((.9,-1.6,.55),(.7,-1.1,.6)),to=((0,4.,1.15),(0,3.2,1.2)),lens=24,f=2.8,focus=4.6)),
 dict(t=(3.0,5.6),act=dict(rehan=dict(clip="137_28",t0=1.,at=(.1,2.2),face=-12,travel=.2,look=lambda t,p:(3.,1.2,1.7) if p>.15 else (0,-4,1.5),lookw=.9,gaze=lambda t,p:(.8,.05) if p>.15 else (0,0),extra=dict(Head=(-9,0,0)),arms=dict(Right=((-.35,-.25,-.9),(-.1,-.75,-.65)),Left=((.3,-.2,-.93),(.15,-.7,-.7))),expr=lambda t,p:{k:v*min(1,p/.25) for k,v in FEAR.items()},curl=(6,6),tremble=.6),
   saya=dict(clip="137_41",t0=1.,at=G,face=-8,travel=0,look=(0,0,1.4),noblink=True)),
   cam=dict(on="rehan",pos=((-.55,-1.55,-.35),(-.48,-1.30,-.30)),to=((.15,0,-.12),(.12,0,-.1)),lens=35,f=2.4)),
 dict(t=(5.6,7.3),act=dict(rehan=dict(clip="137_28",t0=4.,at=(.1,2.2),face=-12,travel=.2,look=(3.,1.0,1.7),lookw=.75,extra=dict(Head=(9,0,0)),gaze=lambda t,p:(.7+.2*math.sin(t*9),0),arms=dict(Right=((-.35,-.25,-.9),(-.1,-.75,-.65)),Left=((.3,-.2,-.93),(.15,-.7,-.7))),expr=dict(FEAR,EYE_Surprised=.9,MTH_A=.15),curl=(6,6),tremble=1.3)),
   cam=dict(on="rehan",pos=((.42,-.62,.0),(.36,-.52,.01)),to=(.02,0,.0),lens=55,f=2.)),
 dict(t=(7.3,JH-.05),act=dict(saya=dict(clip="104_41",t0=1.5,at=(1.5,8.2),face=-8,travel=.45,look=(.3,2.,1.6),noblink=True,curl=(40,40),handscale=1.3,expr=dict(MTH_A=.15))),
   cam=dict(pos=((.6,3.2,1.35),(.65,3.5,1.4)),to=((1.4,8.,2.0),(1.4,7.8,2.05)),lens=42,f=2.8,focus=4.7)),
 dict(t=(JH-.05,DUR+1),act=dict(saya=dict(clip="104_41",t0=3.,at=lambda t,p:(.2,5.2-3.6*min(1,(t-JH+.05)/.4)**.6),face=0,travel=0,lean=18,arms=dict(Left=((.45,-.85,-.05),(-.1,-.98,0)),Right=((-.45,-.85,-.05),(.1,-.98,0))),curl=(45,45),handscale=1.5,look=(.2,-.5,1.5),noblink=True,tremble=3,
   expr=dict(MTH_A=1.,HA_Fung1=1.,EYE_Surprised=1.,BRW_Angry=1.))),
   cam=dict(pos=(.2,-.7,1.35),to=(.2,4,2.45),lens=24,f=4,focus=2.,shake=6,ease=0))]
def build_set(m):
    import voxel;bpy=m.bpy;V=voxel.Vox(.5,3);s=.25
    for x in range(-14,14):                                     # sarak + footpath
        for y in range(-10,70):
            X=x*.5+.25;Y=y*.5+.25
            if abs(X)<2.:V.add(X,Y,-.25,(.10,.11,.14),(.5,.5,.5),.25)
            else:V.add(X,Y,-.12,(.16,.16,.18),(.5,.5,.5),.18)
    V.make("sarak",voxel.vmat("geela",.3,wet=True))
    W=voxel.Vox(s,5)                                            # ghar (baayen)
    for y in range(-8,40):
        for z in range(0,22):
            Y=y*s+s/2;Z=z*s+s/2
            win=any(a<=Y<b for a,b in((-.2,1.4),(3.2,4.8),(6.6,8.2))) and 1.0<=Z<2.4
            if not win:W.add(-3.0,Y,Z,(.22,.20,.27) if (y+z)%7 else (.17,.15,.21),(s,s,s),.15)
    for a,b in((-.2,1.4),(3.2,4.8),(6.6,8.2)):
        for z in(.875,2.525):
            for y in range(int(a/s)-1,int(b/s)+1):W.add(-2.9,y*s+s/2,z,(.10,.07,.06))
        for y in(a-s/2,b+s/2,(a+b)/2):
            for z in range(4,10):W.add(-2.9,y,z*s+s/2,(.10,.07,.06))
    for y in range(-9,41):W.add(-2.75,y*s+s/2,5.6,(.12,.10,.12),(s*3,s,s))
    W.make("ghar",voxel.vmat("eent",.85))
    E=voxel.Vox(s,6)
    for a,b in((-.2,1.4),(3.2,4.8),(6.6,8.2)):E.add(-3.05,(a+b)/2,1.7,(1.,.06,.04),(.05,b-a,1.4),.05)
    E.make("khirki",voxel.vmat("laal_kanch",.4,emit=9))
    T=voxel.Vox(s,7);Lf=voxel.Vox(s,8);rng=T.r
    def tree(x,y,h=3.5,r=1.6):
        for z in range(int(h/s)):T.add(x,y,z*s+s/2,(.13,.08,.05),(s*1.6,s*1.6,s))
        for i in range(-7,8):
            for j in range(-7,8):
                for k in range(-4,6):
                    d=(i*s)**2+(j*s)**2+((k*s)*1.3)**2
                    if d<r*r and rng.random()<.82:Lf.add(x+i*s,y+j*s,h+k*s,(.05,.13,.07) if rng.random()<.7 else (.08,.18,.09),(s,s,s),.25)
    tree(-2.4,-1.,3.4,1.5);tree(3.6,6.5,3.8,1.7);tree(-2.2,13,3.6,1.6);tree(4.0,16,4,1.8)
    for k in range(10):tree(rng.uniform(-9,9),rng.uniform(22,34),rng.uniform(3.5,6),rng.uniform(1.6,2.4))
    T.make("tanay",voxel.vmat("lakri",.8));Lf.make("patte",voxel.vmat("patta",.75))
    F=voxel.Vox(s,9)                                            # jangla (daayen)
    for y in range(-4,48,3):
        for z in range(5):F.add(3.1,y*s,z*s+s/2,(.16,.08,.07))
    for y in range(-16,192):
        for z in(.55,.95):F.add(3.1,y*s/4,z,(.18,.09,.08),(.12,s/4,.1),.05)
    for y in(-1.4,-1.1,-.8):F.add(-2.3,y+1.5,.45,(.16,.10,.07),(.35,.28,.08))      # bench
    for y in(.15,.85):
        F.add(-2.3,y,.2,(.10,.07,.06),(.3,.08,.4))
    F.add(-2.45,.5,.8,(.16,.10,.07),(.06,.9,.35))
    for z in range(13):F.add(2.6,3.,z*s+s/2,(.06,.05,.06),(.15,.15,s))    # khamba
    F.add(2.45,3.,3.15,(.06,.05,.06),(.4,.1,.1));F.add(2.25,3.,3.35,(.08,.06,.06),(.42,.42,.08));F.add(2.25,3.,2.75,(.08,.06,.06),(.36,.36,.06))
    F.make("jangla",voxel.vmat("lohe",.6))
    Lm=voxel.Vox(s,10);Lm.add(2.25,3.,3.05,(1.,.05,.03),(.32,.32,.52),.02);Lm.make("lalten",voxel.vmat("laal_batti",.3,emit=30))
    M=voxel.Vox(.6,11)                                          # chaand + baadal
    for i in range(-5,6):
        for k in range(-5,6):
            if i*i+k*k<=27:M.add(-2.+i*.6,45,13+k*.6,(.85,.9,1.) if M.r.random()<.7 else (.65,.72,.85),(.6,.6,.6),.08)
    M.make("chaand",voxel.vmat("chaand_m",1,emit=6))
    C=voxel.Vox(1.,12)
    for cx,cz,w in((-12,16,7),(6,18,9),(14,15,6)):
        for i in range(w):
            for k in range(2):
                if C.r.random()<.8:C.add(cx+i,58,cz+k*.7-(i%3==0)*.6,(.10,.12,.2),(1.,1.,.7),.1)
    C.make("baadal",voxel.vmat("baadal_m",1))
    for o in("chaand","baadal"):bpy.data.objects[o].visible_shadow=False
    m.world((.015,.025,.07),1.)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,12,3));f=bpy.context.object;f.name="dhund";f.scale=(14,36,6);v=bpy.data.materials.new("dhund_m");v.use_nodes=True;N=v.node_tree.nodes;N.remove(N["Principled BSDF"]);pv=N.new("ShaderNodeVolumePrincipled");pv.inputs["Density"].default_value=.016;pv.inputs["Color"].default_value=(.45,.55,1.,1);pv.inputs["Anisotropy"].default_value=.35;v.node_tree.links.new(pv.outputs[0],N["Material Output"].inputs["Volume"]);f.data.materials.append(v);f.visible_shadow=False
    m.lamp("SUN","chaandni",(0,50,20),2.2,(.45,.6,1.),.03,to=(0,0,0));m.lamp("POINT","batti",(2.25,3.,3.05),220,(1.,.10,.05),.15)
    for i,(a,b) in enumerate(((-.2,1.4),(3.2,4.8),(6.6,8.2))):m.lamp("AREA",f"khirki{i}",(-2.7,(a+b)/2,1.7),70,(1.,.1,.06),1.4,to=(1,(a+b)/2,1.2))
    m.lamp("AREA","chehra",(0,0,-9),0,(1.,.78,.72),.9);m.lamp("POINT","laal_neeche",(0,0,-9),0,(1.,.08,.05),.2)
def lights(bpy,R,t,p,s):
    from mathutils import Vector
    O=bpy.data.objects;fl=1+.06*math.sin(t*17)
    for a_,w in((6.2,.05),(6.5,.08),(7.0,.05),(7.9,.07),(8.2,.05),(8.45,.09)):fl*=1-.85*math.exp(-((t-a_)/w)**2)
    if t>=JH:fl=1.6
    O["batti"].data.energy=160*fl
    for o in("lalten",):
        for sl in O[o].material_slots:sl.material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=30*fl
    k=O["chehra"];k.data.energy=0;n=O["laal_neeche"];n.data.energy=0
    if "rehan" in s["act"]:
        h=Vector(R["rehan"].X["Head"].tolist());F=R["rehan"].F;q=h+Vector((F@[.9,-1.3,.25]).tolist());k.location=q;k.rotation_euler=(h-q).to_track_quat("-Z","Y").to_euler();k.data.energy=22*(1 if s["t"][0]<5.6 else .8)
    if "saya" in s["act"] and t>=JH-.05:
        h=Vector(R["saya"].X["Head"].tolist());n.location=h+Vector((0,-.7,-.6));n.data.energy=30 if t>=JH else 0
def comp(bpy,S):
    S.use_nodes=True;T=S.node_tree;N,K=T.nodes,T.links;rl=N.get("Render Layers") or N.new("CompositorNodeRLayers");co=N.get("Composite") or N.new("CompositorNodeComposite")
    g=N.new("CompositorNodeGlare");g.glare_type="FOG_GLOW"
    for a,v in(("quality","HIGH"),("threshold",.9),("size",8),("mix",-.55)):
        try:setattr(g,a,v)
        except Exception:pass
    for a,v in(("Threshold",.9),("Highlights Threshold",.9),("Strength",.45),("Size",.6)):
        if a in g.inputs:g.inputs[a].default_value=v
    K.new(rl.outputs["Image"],g.inputs["Image"]);K.new(g.outputs["Image"],co.inputs["Image"])
def sfx(L):
    return [(0,"wind",.10,-.1),(0,"drone",.06),*[(.3+.55*i,"step",.26,.1) for i in range(5)],(L["1"]["t1"]+.1,"breath",.11),(5.6,"impact/single-heart-beat",.32),(6.5,"impact/single-heart-beat",.34),(7.3,"impact/single-heart-beat",.4),(7.3,"suspense/metallic-sweep-suspense",.16,0,1.3),
     (7.5,"crack",.15,.3),(7.9,"crack",.15,.4),(JH,"scream",.22),(JH,"impact/hard-horror-hit",.62)]
def music(L):return "horror-piano.mp3",.20,((0,0),(.6,1),(7.2,1),(8.2,.2),(8.35,0),(DUR,0))
def silence(L):return [(JH-.35,JH-.01)]
def scares(L):return [(JH,1.)]
def fade(t,L):return min(1,t/.5)*(1 if t<9.55 else max(0,1-(t-9.55)/.12))
