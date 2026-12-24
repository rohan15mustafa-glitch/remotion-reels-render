"""Koyla Khaan: mushtarka kirdar, aawazein, chehra, set aur roshni. Har minute ki film.py isay import karti hai."""
import math,json,os
try:
    import numpy as np
except ImportError:np=None
SEAT=dict(d=(-.42,.05),a=(.42,.05),p=(0.,.95))
CAST=dict(
 rida=dict(studio="rain",slug="rain/v4",coll="CH-rain",hide=["eye_dots"],face=dict(jaw=("MSTR-Jaw","X",16))),
 saad=dict(studio="snow",slug="snow/v5",face=dict(neutral="Mouth Default",poses={"aa":"Mouth Openfrown","sm":"Mouth Opensmile","E":"Mouth Teethsmile","O":"Mouth Oo","U":"Mouth Uu","F":"Mouth Ff","P":"Mouth Compressed","nar":"Mouth Narrow","blink":"Eyemask Closed","fear":"Eyemask Scared","eyedef":"Eyemask Default","fist":"Hand Fist","relax":"Hand Relaxed"})),
 raza=dict(studio="rex",slug="rex/v1",face=dict(neutral="mouth_default",poses={"aa":"phon_AA","E":"phon_EE","O":"phon_OO","U":"phon_UU","F":"phon_FF","P":"phon_MM","L":"phon_LL","sm":"mouth_smile2","blink":"fm_closed_eyes","fear":"fm_scared","fist":"hand_fist"})),
 baba=dict(studio="einar",slug="einar/v1",face=dict(neutral="Face_default",poses={"blink":"Face_eyes_closed","fear":"Face_scared","angry":"Face_angry","sad":"Face_sad1","squint":"Face_squint"},jaw=("Jaw","X",14))),
 ghoul=dict(ghoul=True),
 saya=dict(saya=True,h=2.7))
VOICES=dict(nar=("hi-IN-MadhurNeural","+3%","-6Hz"),rida=("ur-PK-UzmaNeural","+0%","+0Hz"),saad=("ur-PK-AsadNeural","+6%","+2Hz"),raza=("ur-IN-SalmanNeural","+8%","-2Hz"),baba=("ur-PK-AsadNeural","-14%","-22Hz"))
CAPCOL=dict(nar=(235,235,235),rida=(255,215,170),saad=(170,225,255),raza=(255,190,120),baba=(200,200,160))
QUALITY=dict(res=(960,540),spp=16,exposure=0.,persistent=True,step=2)
SITLEG=dict(Left=((0,-1,-.08),(0,-.3,-1)),Right=((0,-1,-.08),(0,-.3,-1)))
WHEEL=dict(Right=((.05,-.62,-.78),(.35,-.93,.1)),Left=((-.05,-.62,-.78),(-.35,-.93,.1)))
TORCH=((-.15,-.75,-.64),(-.05,-1,.05))
FEAR=dict(fear=.8)
def load(here):
    try:
        L={l["id"]:l for l in json.load(open(os.path.join(here,"data.json"),encoding="utf-8"))["lines"]}
        return L,round(max(l["t1"] for l in L.values())+1.3,2)
    except Exception:return None,None
def sit(n,clip="18_08",t0=None,**k):
    t0=t0 if t0 is not None else dict(d=2.,a=9.,p=15.)[n];x,y=SEAT[n];return dict(clip=clip,t0=t0,at=(x,y),face=0,travel=0,ground=False,sit=.70,legs=SITLEG,**k)
def stand(at,face=0,clip="137_28",t0=1.,**k):return dict(clip=clip,t0=t0,at=at,face=face,travel=0,**k)
def walk(at,face=0,clip="77_28",t0=1.,speed=.7,travel=.7,**k):return dict(clip=clip,t0=t0,speed=speed,at=at,face=face,travel=travel,**k)
def talk(at,face=0,t0=2.,**k):return dict(clip="18_08",t0=t0,at=at,face=face,travel=0,**k)
def cu(n,side=1,d=.85,lens=45,h=0.,f=2.2,**k):return dict(on=n,pos=((.28*side,-d,h),(.25*side,-d*.9,h)),to=(.06*side,0,-.02),lens=lens,f=f,**k)
def ms(n,side=1,d=1.6,lens=35,f=2.8,**k):return dict(on=n,pos=((.45*side,-d,-.15),(.4*side,-d*.93,-.15)),to=(.1*side,0,-.25),lens=lens,f=f,**k)
def wide(pos,to,lens=26,f=5,**k):return dict(pos=pos,to=to,lens=lens,f=f,**k)
def face_w(n,v,t):
    w={}
    if n=="rida":
        o=max(v.get(k,0) for k in("viseme_aa","viseme_O","viseme_E","viseme_I","viseme_U"))*.9+.35*max(v.get(k,0) for k in("viseme_kk","viseme_DD","viseme_nn","viseme_RR","viseme_SS","viseme_CH"))
        w["jaw"]=min(1,o)
        return w
    m=dict(aa=v.get("viseme_aa",0),E=v.get("viseme_E",0)+.8*v.get("viseme_I",0)+.4*v.get("viseme_SS",0)+.4*v.get("viseme_CH",0),O=v.get("viseme_O",0)+.4*v.get("viseme_RR",0),U=v.get("viseme_U",0),F=v.get("viseme_FF",0),P=v.get("viseme_PP",0))
    if n=="baba":
        o=max(m.values())+.3*max(v.get(k,0) for k in("viseme_kk","viseme_DD","viseme_nn"));w["jaw"]=min(1,o*.9)
        w["blink"]=max(v.get("eyeBlinkLeft",0),v.get("eyeBlinkRight",0))
        for k in("fear","angry","sad","squint"):
            if v.get(k):w[k]=v[k]
        return w
    if n=="raza":m["L"]=.5*v.get("viseme_DD",0)+.5*v.get("viseme_nn",0)
    else:m["aa"]+=.4*v.get("viseme_DD",0)+.3*v.get("viseme_kk",0)
    s=sum(m.values())
    if s>1:m={k:x/s for k,x in m.items()}
    w.update(m);w["blink"]=max(v.get("eyeBlinkLeft",0),v.get("eyeBlinkRight",0),v.get("blink",0))
    for k in("fear","sm","fist","relax"):
        if v.get(k):w[k]=v[k]*(1-.6*s) if k=="sm" else v[k]
    return w
# ---------------- set
def tunnel(m,tag,y0=-14,y1=22,w=2.7,h=2.6,dust=.035,seed=2,helmets=0,crack=False,light_end=False,carve=None):
    import khaan,bpy
    old=set(bpy.data.objects);rock=khaan.pbr("rock_wall_08",2.2,(.55,.52,.5),bump=1.6,wet=1.);coal=khaan.pbr("dark_rock",1.5,(.35,.34,.34),bump=1.2,wet=1.)
    wood=khaan.pbr("worn_planks",1.,(.6,.5,.4),bump=.8);metal=khaan.pbr("rusty_metal_02",1.,(.8,.7,.6),bump=.6)
    s=khaan.surang(y0,y1,w,h,seed=seed);s.data.materials.append(rock);s.data.materials.append(coal)
    for p in s.data.polygons:p.material_index=1 if p.center.z<.5 or (khaan.fbm((p.center.x,p.center.y*.4,p.center.z*3),2)>.12) else 0
    khaan.shehteer(y0,y1,w=w,h=h,wood=wood,seed=seed+2);khaan.patriyan(y0,y1,metal,wood) if w>2 else None;khaan.pathar(int(6*(y1-y0)),y0,y1,w*.9,coal,seed=seed+5)
    if helmets:
        hm=khaan.plain("helmet",(.55,.48,.20),.55)
        for i in range(helmets):
            y=-1.8+i*.32;bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(-w/2+.22,y,1.55));o=bpy.context.object;o.scale.z=.75;o.name=f"helmet{i}";o.data.materials.append(hm)
            bpy.ops.mesh.primitive_cylinder_add(radius=.16,depth=.012,location=(-w/2+.22,y,1.5));b=bpy.context.object;b.name=f"brim{i}";b.data.materials.append(hm)
            bpy.ops.mesh.primitive_cylinder_add(radius=.012,depth=.25,location=(-w/2+.08,y,1.62),rotation=(0,math.radians(90),0));p=bpy.context.object;p.name=f"khoonti{i}";p.data.materials.append(metal)
    if crack:
        blk=khaan.plain("daraar",(0,0,0),1.);khaan.box("daraar",(w/2-.18,crack-.05,.15),(w/2+.2,crack+.05,1.9),blk)
    if light_end:
        e=bpy.data.materials.new("din_roshni");e.use_nodes=True;b=e.node_tree.nodes["Principled BSDF"];b.inputs["Emission Color"].default_value=(1,.95,.85,1);b.inputs["Emission Strength"].default_value=25
        khaan.box("roshni_munh",(-.25,y0+.1,.4),(.25,y0+.15,2.0),e);khaan.lamp("SPOT","din_beam",(0,y0-.5,1.6),900,(1,.95,.85),.3,to=(0,y0+6,.2),spot_size=math.radians(30),spot_blend=.4)
    if carve:
        bpy.ops.object.text_add(location=(w/2-.08,carve[0],1.55),rotation=(math.radians(90),0,math.radians(-90)));t=bpy.context.object;t.data.body=carve[1];t.data.size=.13;t.data.align_x="CENTER";t.data.extrude=.004;t.name="khuday";t.data.materials.append(khaan.plain("khuda",(.03,.03,.03),.9))
    v=bpy.data.materials.new("dhool_"+tag);v.use_nodes=True;N=v.node_tree.nodes;N.remove(N["Principled BSDF"]);pv=N.new("ShaderNodeVolumePrincipled");pv.inputs["Density"].default_value=dust;pv.inputs["Color"].default_value=(.85,.8,.7,1);pv.inputs["Anisotropy"].default_value=.55;v.node_tree.links.new(pv.outputs[0],N["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,(y0+y1)/2,h/2));d=bpy.context.object;d.name="dhool_"+tag;d.scale=(w+.4,y1-y0,h+.2);d.data.materials.append(v);d.visible_shadow=False
    for o in set(bpy.data.objects)-old:o["set"]=tag
def gate(m,tag="gate"):
    import khaan,bpy
    old=set(bpy.data.objects);terr=khaan.pbr("aerial_grass_rock",9.,(.75,.78,.7),bump=.8);rock=khaan.pbr("rock_wall_08",4.,(.55,.53,.5),bump=1.4);metal=khaan.pbr("rusty_metal_02",1.,(.85,.7,.55),bump=.7);wood=khaan.pbr("worn_planks",1.,(.6,.5,.4))
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=120,y_subdivisions=120,size=1);g=bpy.context.object;g.name="zameen";g.scale=(80,80,1)
    for v_ in g.data.vertices:
        X,Y=v_.co.x*80,v_.co.y*80;v_.co.z=max(0,Y-2)**1.3*.18+khaan.fbm((X*.05,Y*.05,0),4)*1.2*min(1,max(0,Y)/6)
    g.data.materials.append(terr)
    for p in g.data.polygons:p.use_smooth=True
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=80,y_subdivisions=40,size=1);c=bpy.context.object;c.name="pahar_deewar";c.scale=(40,1,14);c.rotation_euler=(math.radians(90),0,0);c.location=(0,5,6)
    bpy.context.view_layer.update()
    for v_ in c.data.vertices:v_.co.z+=khaan.fbm((v_.co.x*3,v_.co.y*3,0),5)*.08
    c.data.materials.append(rock)
    blk=khaan.plain("andhera",(0,0,0),1.);khaan.box("khaan_munh",(-1.4,4.4,0),(1.4,6,2.6),blk)
    for x in(-1.55,1.45):khaan.box(f"chokhat{x}",(x,4.2,0),(x+.12,4.4,2.8),wood,.02)
    khaan.box("chokhat_t",(-1.6,4.2,2.7),(1.6,4.4,2.9),wood,.02)
    for i in range(14):khaan.box(f"jangla{i}",(-1.4+i*.2,4.0,0),(-1.37+i*.2,4.05,2.4),metal,.005)
    for z in(.3,1.2,2.2):khaan.box(f"jangla_p{z}",(-1.45,3.98,z),(1.45,4.07,z+.06),metal,.005)
    khaan.box("taala",(-.08,3.9,1.1),(.08,3.97,1.26),metal,.01)
    khaan.box("board",(1.8,3.6,1.3),(3.2,3.66,2.1),wood,.01);khaan.box("board_khamba",(2.45,3.66,0),(2.55,3.72,1.4),wood)
    bpy.ops.object.text_add(location=(2.5,3.58,1.78),rotation=(math.radians(90),0,0));t=bpy.context.object;t.data.body="KHAAN NO. 4\nBAND: 1986";t.data.size=.2;t.data.align_x="CENTER";t.data.align_y="CENTER";t.data.materials.append(khaan.plain("rang",(.55,.08,.05),.6))
    J,W=khaan.jeep((-3.5,-3,0));J.rotation_euler=(0,0,math.radians(30))
    for o in set(bpy.data.objects)-old:o["set"]=tag
def cage(m,tag="pinjra"):
    import khaan,bpy
    old=set(bpy.data.objects);rock=khaan.pbr("rock_wall_08",2.,(.5,.48,.45),bump=1.5,wet=1.);metal=khaan.pbr("rusty_metal_02",.8,(.8,.68,.55),bump=.7)
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=2.0,depth=60,location=(0,0,-20));s=bpy.context.object;s.name="shaft";s.data.materials.append(rock)
    bpy.ops.object.mode_set(mode="EDIT");bpy.ops.mesh.flip_normals();bpy.ops.object.mode_set(mode="OBJECT")
    for v_ in s.data.vertices:
        n=khaan.fbm((v_.co.x*1.2,v_.co.y*1.2,v_.co.z*.8),4)*.25;r=math.hypot(v_.co.x,v_.co.y) or 1;v_.co.x+=v_.co.x/r*n;v_.co.y+=v_.co.y/r*n
    P=bpy.data.objects.new("pinjra",None);bpy.context.collection.objects.link(P)
    parts=[khaan.box("pinjra_farsh",(-1,-1,-.05),(1,1,.05),metal,.01),khaan.box("pinjra_chhat",(-1,-1,2.35),(1,1,2.42),metal,.01)]
    for i in range(11):
        for sd in(-1,1):
            x=-1+i*.2;parts.append(khaan.box(f"sl{i}{sd}",(x-.012,sd*1-.012,0),(x+.012,sd*1+.012,2.4),metal));parts.append(khaan.box(f"sm{i}{sd}",(sd*1-.012,x-.012,0),(sd*1+.012,x+.012,2.4),metal))
    parts.append(khaan.box("taar",(-.02,-.02,2.4),(.02,.02,40),metal));parts.append(khaan.box("lever",(.8,.85,.9),(.85,.9,1.4),metal,.01))
    for o in parts:o.parent=P
    for o in set(bpy.data.objects)-old:o["set"]=tag
    return P
def jeep_road(m,tag="jeep"):
    import khaan,bpy
    old=set(bpy.data.objects);J,W=khaan.jeep((0,0,0));road=khaan.pbr("worn_asphalt",3.,(.7,.7,.7),bump=.6);terr=khaan.pbr("aerial_grass_rock",9.,(.85,.88,.78),bump=.8)
    r=np.random.default_rng(5);trees=[(str(r.choice(["pine1","pine2","pine3"])),float(s*r.uniform(6,22)),float(-y+r.uniform(-4,4)),float(r.uniform(7,13)),float(r.uniform(0,360))) for y in range(-20,900,16) for s in(-1,1) if r.random()<.7]
    khaan.sarak(980,road,terr,trees)
    for o in set(bpy.data.objects)-old:o["set"]=tag
def base_lights(m):
    import bpy,khaan
    t=[m.lamp("SPOT",f"torch{i}",(0,0,-9),0,(1.,.86,.62),.025,spot_size=math.radians(55),spot_blend=.55) for i in range(4)]
    for i in range(4):
        bpy.ops.mesh.primitive_cylinder_add(radius=.028,depth=.22,location=(0,0,-9));tb=bpy.context.object;tb.name=f"torch_body{i}";tb.visible_shadow=False;tb.data.materials.append(khaan.plain("torch_m",(.05,.05,.05),.35,.6))
    m.lamp("POINT","neeli",(0,0,-9),0,(.4,.55,1.),.5);m.lamp("POINT","fill",(0,0,-9),0,(1.,.78,.55),.15);m.lamp("SUN","dhoop",(5,5,10),0,(.75,.85,1.),.06,to=(0,0,0))
    bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=.035,location=(0,0,-9));bt=bpy.context.object;bt.name="bat";bt.scale=(.28,.28,24);bt.data.materials.append(khaan.pbr("worn_planks",.3,(.95,.8,.6)))
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-9));cm=bpy.context.object;cm.name="camera_prop";cm.scale=(.13,.08,.09);cm.data.materials.append(khaan.plain("cam_m",(.03,.03,.03),.4))
def world(bpy,kind):
    W=bpy.context.scene.world
    if kind=="din":
        import khaan
        if not W or W.name!="hdri":khaan.hdri("cloudy_cliffside_road",.45,0.4)
    else:
        if not W or W.name!="andhera":
            w=bpy.data.worlds.get("andhera") or bpy.data.worlds.new("andhera");w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.002,.002,.003,1);bpy.context.scene.world=w
def lights(bpy,R,t,p,s):
    """shot: set, torch=[naam..], fill=(x,y,z,taqat), neeli=(x,y,z,taqat), din=True, bat=naam, flicker=True"""
    from mathutils import Vector
    O=bpy.data.objects;st=s.get("set","surang")
    for o in O:
        g=o.get("set")
        if g:o.hide_render=g!=st
    din=s.get("din",st in("jeep","gate"));world(bpy,"din" if din else "andhera")
    O["dhoop"].data.energy=.9 if din else 0
    if st=="jeep" and "duniya" in O:
        O["duniya"].location.y=(t-s.get("road0",0))*13.;O["jeep"].location.z=.012*math.sin(t*9)+.008*math.sin(t*23);O["jeep"].rotation_euler=(.006*math.sin(t*7),.008*math.sin(t*5.3),0)
    for i in range(4):O[f"torch{i}"].data.energy=0;O[f"torch_body{i}"].location=(0,0,-9)
    fl=1+.05*math.sin(t*31)
    if s.get("flicker"):fl*=max(0,.55+.45*math.sin(t*23)*math.sin(t*7.3)) if (t*3)%1<.5 else 1
    for i,n in enumerate(s.get("torch",[])):
        if n not in R or n not in s["act"]:continue
        X=R[n].X;h=Vector(X["RightHand"].tolist());fa=Vector(X["RightForeArm"].tolist());d=(h-fa).normalized();tl=O[f"torch{i}"];tb=O[f"torch_body{i}"]
        tl.location=h+d*.2;tl.rotation_euler=(d+Vector((0,0,-.08))).to_track_quat("-Z","Y").to_euler();tl.data.energy=s.get("tpow",380)*fl;tb.location=h+d*.05;tb.rotation_euler=d.to_track_quat("Z","Y").to_euler()
    for k in("fill","neeli"):
        q=s.get(k);L=O[k]
        if q:L.location=q[:3];L.data.energy=q[3]
        else:L.data.energy=0;L.location=(0,0,-9)
    b=O["bat"];b.location=(0,0,-9)
    bn=s.get("bat")
    if bn and bn in s["act"]:
        X=R[bn].X;h=Vector(X["RightHand"].tolist());fa=Vector(X["RightForeArm"].tolist());d=(h-fa).normalized();b.location=h+d*.42;b.rotation_euler=d.to_track_quat("Z","Y").to_euler()
def grade(t,f,dark=True,nv=()):
    """din wale hisse bhi udaas/thande; nv = night vision (hara) waqt"""
    for a,b in nv:
        if a<=t<b:
            g=f.mean(2,keepdims=True)*1.6;f=np.concatenate([g*.15,g,g*.25],2)+np.random.default_rng(int(t*24)).normal(0,10,f.shape[:2])[...,None];return f
    if dark:
        g=f.mean(2,keepdims=True);f=f*.55+g*.45;f=f*np.float32((1.12,.98,.86))*.72;f=f+(np.float32((38,30,26))-f)*.10
    return f
def music(L,DUR,f="dark-unforgiven.mp3",g=.15,quiet=()):
    pts=[(0,0),(.5,1)]
    for a,b in quiet:pts+=[(a,1),(a+.2,0),(b,0),(b+.4,1)]
    pts+=[(DUR-.6,1),(DUR,0)];return f,g,tuple(pts)
