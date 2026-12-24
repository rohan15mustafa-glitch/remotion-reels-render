"""KOYLA KHAAN - Part 1: Andar. Hissa 1 (0:00-1:04). Kirdar: Rida (RAIN), Saad (SNOW), Raza (REX) - Blender Studio CC-BY. Ghoul + Lamba Saya khud bane."""
import math,json,os
try:
    _L={l["id"]:l for l in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data.json"),encoding="utf-8"))["lines"]};DUR=round(_L["r2"]["t1"]+1.3,2)
except Exception:_L=None;DUR=72.
def T(L=None):
    """waqt aawaz se: jhatka, title ka khatma"""
    L=L or _L;jh=L["n2"]["t1"]+.35;return dict(jh=jh,te=jh+4.6)
QUALITY=dict(res=(960,540),spp=16,exposure=0.,persistent=True,step=2)
MODELS=[]
TEXTURES=["rock_wall_08","dark_rock","worn_planks","rusty_metal_02","worn_asphalt","aerial_grass_rock","brown_leather"]
HDRIS=["cloudy_cliffside_road"]
SEAT=dict(d=(-.42,.05),a=(.42,.05),p=(0.,.95))
CAST=dict(
 rida=dict(studio="rain",slug="rain/v4",coll="CH-rain",face=dict(jaw=("MSTR-Jaw","X",16))),
 saad=dict(studio="snow",slug="snow/v5",face=dict(neutral="Mouth Default",poses={"aa":"Mouth Openfrown","sm":"Mouth Opensmile","E":"Mouth Teethsmile","O":"Mouth Oo","U":"Mouth Uu","F":"Mouth Ff","P":"Mouth Compressed","nar":"Mouth Narrow","blink":"Eyemask Closed","fear":"Eyemask Scared","eyedef":"Eyemask Default","fist":"Hand Fist","relax":"Hand Relaxed"})),
 raza=dict(studio="rex",slug="rex/v1",face=dict(neutral="mouth_default",poses={"aa":"phon_AA","E":"phon_EE","O":"phon_OO","U":"phon_UU","F":"phon_FF","P":"phon_MM","L":"phon_LL","sm":"mouth_smile2","blink":"fm_closed_eyes","fear":"fm_scared","fist":"hand_fist"})),
 ghoul=dict(ghoul=True),
 saya=dict(saya=True,h=2.7))
VOICES=dict(nar=("hi-IN-MadhurNeural","+3%","-6Hz"),rida=("ur-PK-UzmaNeural","+0%","+0Hz"),saad=("ur-PK-AsadNeural","+6%","+2Hz"),raza=("ur-IN-SalmanNeural","+8%","-2Hz"))
CAPCOL=dict(nar=(235,235,235),rida=(255,215,170),saad=(170,225,255),raza=(255,190,120))
LINES=[
 dict(id="n1",who="nar",at=.4,tts="ज़मीन से तीन सौ फ़ुट नीचे, टॉर्च की रोशनी सिर्फ़ तीन क़दम तक जाती थी। और उस तीसरे क़दम पर... कोई खड़ा था।",ro="Zameen se teen sau foot neeche, torch ki roshni sirf teen qadam tak jaati thi. Aur us teesre qadam par... koi khara tha."),
 dict(id="r1",who="rida",at=None,gap=0.25,tts="سعد... سانس مت لینا۔ وہ سانس سنتا ہے۔",ro="Saad... saans mat lena. Woh saans sunta hai.",fx="sargoshi",gain=1.15),
 dict(id="n2",who="nar",at=None,gap=1.9,tts="फिर अँधेरे में एक आँख खुली। फटी हुई। नारंगी। और वो हमारे बिल्कुल क़रीब थी।",ro="Phir andhere mein ek aankh khuli. Phati hui. Narangi. Aur woh hamare bilkul qareeb thi."),
 dict(id="n3",who="nar",at=None,gap=5.2,tts="तीन दिन पहले, सब कुछ एक मज़ाक़ था। साद का छोटा सा यूट्यूब चैनल था, नाम था, बंद जगह। और उस चैनल को एक बड़ी वीडियो चाहिए थी।",ro="Teen din pehle, sab kuch ek mazaaq tha. Saad ka chhota sa YouTube channel tha, naam tha 'Band Jagah'. Aur us channel ko ek bari video chahiye thi."),
 dict(id="s1",who="saad",at=None,gap=0.3,tts="دوستو! آج ہم جا رہے ہیں کالی دھار کی اس کان میں، جو چالیس سال سے بند ہے۔ لوگ کہتے ہیں، اندر جو گیا، واپس نہیں آیا۔",ro="Doston! Aaj hum ja rahe hain Kalidhar ki us khaan mein jo chalees saal se band hai. Log kehte hain andar jo gaya, wapas nahi aaya."),
 dict(id="z1",who="raza",at=None,gap=0.35,tts="واپس کیسے نہیں آیا؟ میں تو گیا بھی، اور بیٹ کے ساتھ واپس بھی آؤں گا۔ بھوت کا سکسر!",ro="Wapas kaise nahi aaya? Main to gaya bhi aur bat ke saath wapas bhi aaunga. Bhoot ka sixer!"),
 dict(id="r2",who="rida",at=None,gap=0.35,tts="رضا، بیٹ نیچے کرو۔ اور سعد، یہ کان بھوت کی وجہ سے نہیں، گیس کی وجہ سے بند ہوئی تھی۔ میں نے پڑھا ہے۔",ro="Raza, bat neeche karo. Aur Saad, yeh khaan bhoot ki wajah se nahi, gaas ki wajah se band hui thi. Maine parha hai.")]
SITLEG=dict(Left=((0,-1,-.08),(0,-.3,-1)),Right=((0,-1,-.08),(0,-.3,-1)))
WHEEL=dict(Right=((.05,-.62,-.78),(.35,-.93,.1)),Left=((-.05,-.62,-.78),(-.35,-.93,.1)))
TORCH=((-.15,-.75,-.64),(-.05,-1,.05))
def sit(n,clip="18_08",t0=None,**k):
    t0=t0 if t0 is not None else dict(d=2.,a=9.,p=15.)[n]
    x,y=SEAT[n];return dict(clip=clip,t0=t0,at=(x,y),face=0,travel=0,ground=False,sit=.70,legs=SITLEG,**k)
def shots(L):
    return [
 # --- jhalak: surang
 dict(t=(0,L["r1"]["t0"]-.2),act=dict(rida=dict(clip="77_28",t0=1.,speed=.55,at=(0,6.),face=0,travel=.55,arms=dict(Right=TORCH),look=lambda t,p:(0,-2,1.3),expr=dict(fear=.6)),saad=dict(clip="77_28",t0=2.,speed=.55,at=(.55,7.),face=0,travel=.55,expr=dict(fear=.7))),
   set="surang",cam=dict(on="rida",pos=((.32,.62,.12),(.3,.5,.1)),to=((-.05,-3,-.25),(-.05,-3,-.3)),lens=28,f=2.8)),
 dict(t=(L["r1"]["t0"]-.2,L["r1"]["t1"]+.3),act=dict(rida=dict(clip="137_28",t0=1.,at=(-.2,3.4),face=-8,travel=0,arms=dict(Right=((-.2,-.5,-.85),(-.1,-.95,-.3))),look=lambda t,p:(.6,2.4,1.6),lookw=.7,gaze=(.6,.1),extra=dict(Head=(-8,0,0)),expr=dict(fear=.8)),
   saad=dict(clip="137_28",t0=3.,at=(.38,3.55),face=10,travel=0,arms=dict(Right=((-.12,-.8,-.45),(.5,-.6,.5))),look=(-.4,2.,1.55),lookw=.5,expr=dict(fear=1.))),
   set="surang",cam=dict(on="rida",pos=((.32,-1.15,-.06),(.3,-1.0,-.05)),to=((.28,0,-.02),(.27,0,-.02)),lens=35,f=2.)),
 dict(t=(L["r1"]["t1"]+.3,L["n2"]["t0"]+.6),act=dict(rida=dict(clip="137_28",t0=2.,at=(-.2,3.4),face=0,travel=0,arms=dict(Right=((-.12,-.97,-.2),(-.03,-1,.08))),noblink=True,expr=dict(fear=1.)),saad=dict(clip="137_28",t0=4.,at=(.38,3.6),face=0,travel=0,expr=dict(fear=1.)),
   saya=dict(clip="137_41",t0=1.,at=(.1,.4),face=0,travel=0,noblink=True)),
   set="surang",cam=dict(pos=((.05,5.5,1.2),(.05,5.35,1.2)),to=((.05,.4,1.6),(.05,.4,1.6)),lens=24,f=4,focus=5.)),
 dict(t=(L["n2"]["t0"]+.6,T(L)["jh"]+.6),act=dict(ghoul=dict(clip="104_41",t0=1.,speed=.25,at=(0,1.0),face=0,travel=0,lean=25,curl=(50,50),handscale=1.3,noblink=True,
   expr=lambda t,p:dict(eyeBlinkLeft=1-min(1,max(0,(t-T()["jh"]+4.2)/.25)),eyeBlinkRight=1.,jawOpen=2.0*min(1,max(0,(t-T()["jh"]+1.5)/1.1))**1.5,phata=1.6*min(1,max(0,(t-T()["jh"]+1.3)/1.1)),mouthUpperUpLeft=.9,mouthUpperUpRight=.9,mouthLowerDownLeft=1.,mouthLowerDownRight=1.,mouthStretchLeft=.9*min(1,max(0,(t-T()["jh"]+1.5)/1.)),mouthStretchRight=.9*min(1,max(0,(t-T()["jh"]+1.5)/1.)),noseSneerLeft=.8,noseSneerRight=.8,browDownLeft=1,browDownRight=1))),
   set="surang",cam=dict(on="ghoul",pos=((.12,-1.0,.10),(.06,-.78,.06)),to=((.03,-.1,.06),(.0,-.1,0)),lens=42,f=2.8,ease=0)),
 dict(t=(T(L)["jh"]+.6,T(L)["te"]),act={},set="surang",cam=dict(pos=(0,-3,1.4),to=(0,-12,1.4),lens=35,f=8)),
 # --- jeep, din
 dict(t=(T(L)["te"],L["s1"]["t0"]-.1),act=dict(saad=sit("d",arms=WHEEL,expr=dict(sm=.5),look=(-.42,-1.05,1.2),lookw=lambda t,p:.3+.4*(math.sin(t*.9)>0)),rida=sit("a",look=(2,-3,1.3),lookw=.5),raza=sit("p",look=(0,-3,1.3),lookw=.4)),
   set="jeep",cam=dict(pos=((-.42,-1.02,1.42),(-.38,-1.0,1.42)),to=((-.42,.05,1.3),(-.3,.05,1.3)),lens=24,f=4,shake=1.5)),
 dict(t=(L["s1"]["t0"]-.1,L["z1"]["t0"]-.15),act=dict(saad=sit("d",clip="18_08",t0=2.,arms=dict(Right=WHEEL["Right"]),look=(-.42,-1.05,1.2),lookw=.85,expr=lambda t,p:dict(sm=.6,blink=1. if .45<p<.48 else 0)),rida=sit("a",look=(1.5,-3,1.3),lookw=.5),raza=sit("p",look=(-.4,-1,1.4),lookw=.4)),
   set="jeep",cam=dict(pos=((-.42,-1.0,1.42),(-.42,-.95,1.42)),to=((-.42,.05,1.32),(-.42,.05,1.32)),lens=28,f=2.8,shake=1.5)),
 dict(t=(L["z1"]["t0"]-.15,L["r2"]["t0"]-.15),act=dict(raza=sit("p",t0=20.,arms=lambda t,p:dict(Right=((-.3,-.2+.25*math.sin(t*5),.95),(-.1,.1*math.cos(t*5),1.))) if p<.45 else dict(Right=((-.35,-.4,.55),(-.2,-.6,.75))),look=(0,-1,1.6),expr=dict(sm=1.)),saad=sit("d",arms=WHEEL),rida=sit("a",look=(0,1,1.4),lookw=.6)),
   set="jeep",cam=dict(pos=((.08,-.55,1.85),(.06,-.45,1.85)),to=((0,1.0,1.45),(0,1.0,1.5)),lens=30,f=2.8,shake=1.5)),
 dict(t=(L["r2"]["t0"]-.15,DUR+1),act=dict(rida=sit("a",arms=dict(Right=((-.25,-.55,-.8),(.35,-.85,.35)),Left=((.25,-.55,-.8),(-.35,-.85,.35))),look=lambda t,p:(.42,-.9,1.1) if p<.35 else (-.3,1.2,1.5),lookw=.6),saad=sit("d",arms=WHEEL),raza=sit("p",arms=lambda t,p:dict(Right=((-.3,.3,.9),(-.2,.4,.9)) if p<.45 else ((-.3,-.2,-.9),(-.1,-.95,.3))))),
   set="jeep",cam=dict(pos=((1.35,-.75,1.4),(1.3,-.7,1.4)),to=((.42,.05,1.38),(.42,.05,1.38)),lens=38,f=2.4,shake=1.5))]
def face_w(n,v,t):
    """mocap/lip v (viseme_* aur expr) -> kirdar ke pose wazan"""
    w={}
    if n=="rida":
        o=max(v.get(k,0) for k in("viseme_aa","viseme_O","viseme_E","viseme_I","viseme_U"))*.9+.35*max(v.get(k,0) for k in("viseme_kk","viseme_DD","viseme_nn","viseme_RR","viseme_SS","viseme_CH"))
        w["jaw"]=min(1,o);w["act:ACT-Eyelid_Upper.L"]=w["act:ACT-Eyelid_Upper.R"]=max(v.get("eyeBlinkLeft",0),v.get("eyeBlinkRight",0))
        return w
    m=dict(aa=v.get("viseme_aa",0),E=v.get("viseme_E",0)+.8*v.get("viseme_I",0)+.4*v.get("viseme_SS",0)+.4*v.get("viseme_CH",0),O=v.get("viseme_O",0)+.4*v.get("viseme_RR",0),U=v.get("viseme_U",0),F=v.get("viseme_FF",0),P=v.get("viseme_PP",0))
    if n=="raza":m["L"]=.5*v.get("viseme_DD",0)+.5*v.get("viseme_nn",0)
    else:m["aa"]+=.4*v.get("viseme_DD",0)+.3*v.get("viseme_kk",0)
    s=sum(m.values())
    if s>1:m={k:x/s for k,x in m.items()}
    w.update(m);w["blink"]=max(v.get("eyeBlinkLeft",0),v.get("eyeBlinkRight",0),v.get("blink",0))
    for k in("fear","sm","fist","relax"):
        if v.get(k):w[k]=v[k]*(1-.6*s) if k=="sm" else v[k]
    return w
def build_set(m):
    import khaan,bpy;from mathutils import Vector
    T=khaan.tunnel_set(-14,18)
    for o in [o for o in bpy.data.objects]:o["set"]="surang"
    v=bpy.data.materials.new("dhool");v.use_nodes=True;N=v.node_tree.nodes;N.remove(N["Principled BSDF"]);pv=N.new("ShaderNodeVolumePrincipled");pv.inputs["Density"].default_value=.035;pv.inputs["Color"].default_value=(.85,.8,.7,1);pv.inputs["Anisotropy"].default_value=.55;v.node_tree.links.new(pv.outputs[0],N["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,2,1.3));d=bpy.context.object;d.name="dhool_box";d.scale=(3,32,2.6);d.data.materials.append(v);d.visible_shadow=False;d["set"]="surang"
    old=set(bpy.data.objects)
    J,W=khaan.jeep((0,0,0));B=bpy.data.objects
    road=khaan.pbr("worn_asphalt",3.,(.7,.7,.7),bump=.6);terr=khaan.pbr("aerial_grass_rock",9.,(.85,.88,.78),bump=.8)
    import numpy as np;r=np.random.default_rng(5);trees=[(str(r.choice(["pine1","pine2","pine3"])),float(s*r.uniform(6,22)),float(-y+r.uniform(-4,4)),float(r.uniform(7,13)),float(r.uniform(0,360))) for y in range(-20,520,16) for s in(-1,1) if r.random()<.7]
    w=khaan.sarak(600,road,terr,trees)
    for o in set(bpy.data.objects)-old:o["set"]="jeep"
    sun=m.lamp("SUN","dhoop",(5,5,10),.9,(.75,.85,1.),.06,to=(0,0,0));sun["set"]="jeep"
    t=m.lamp("SPOT","torch",(0,0,-9),0,(1.,.86,.62),.025,spot_size=math.radians(55),spot_blend=.55);t["set"]="surang"
    f=m.lamp("POINT","neeli",(0,0,-9),0,(.4,.55,1.),.5);f["set"]="surang"
    u=m.lamp("POINT","neeche_chehra",(0,0,-9),0,(1.,.78,.55),.12);u["set"]="surang"
    bpy.ops.mesh.primitive_cylinder_add(radius=.028,depth=.22);tb=bpy.context.object;tb.name="torch_body";tb.visible_shadow=False;tb.data.materials.append(khaan.plain("torch_m",(.05,.05,.05),.35,.6));tb["set"]="surang"
    bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=.035,location=(0,0,-9));bt=bpy.context.object;bt.name="bat";bt.scale=(.28,.28,24);bt.data.materials.append(khaan.pbr("worn_planks",.3,(.95,.8,.6)));bt["set"]="jeep"
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-9));cm=bpy.context.object;cm.name="camera_prop";cm.scale=(.13,.08,.09);cm.data.materials.append(khaan.plain("cam_m",(.03,.03,.03),.4));cm["set"]="jeep"
def after_build(bpy):
    for o in bpy.data.objects:
        if o.get("k")=="ghoul" or o.get("k")=="saya":o["set2"]="surang"
GRADE=dict(surang=(.05,.055,.07),jeep=None)
def lights(bpy,R,t,p,s):
    from mathutils import Vector
    O=bpy.data.objects;st=s.get("set","surang")
    for o in O:
        g=o.get("set")
        if g:o.hide_render=g!=st
    W=bpy.context.scene.world
    if st=="jeep":
        import khaan
        if not W or W.name!="hdri":khaan.hdri("cloudy_cliffside_road",.45,0.4)
        O["duniya"].location.y=(t-T()["te"])*13.;[setattr(w,"rotation_euler",(w.rotation_euler[0]-.0,w.rotation_euler[1],w.rotation_euler[2])) for w in []]
        O["jeep"].location.z=.012*math.sin(t*9)+.008*math.sin(t*23);O["jeep"].rotation_euler=(.006*math.sin(t*7),.008*math.sin(t*5.3),0)
    else:
        if not W or W.name!="andhera":
            w=bpy.data.worlds.get("andhera") or bpy.data.worlds.new("andhera");w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.002,.002,.003,1);bpy.context.scene.world=w
        tl,tb,nl=O["torch"],O["torch_body"],O["neeli"];tl.data.energy=0;nl.data.energy=6;nl.location=(0,-6,2.2)
        if "rida" in s["act"]:
            X=R["rida"].X;h=Vector(X["RightHand"].tolist());fa=Vector(X["RightForeArm"].tolist());d=(h-fa).normalized()
            fl=1+.05*math.sin(t*31)
            if s["t"][0]>=_L["r1"]["t1"]:fl*=.55+.45*math.sin(t*60)**2
            tl.location=h+d*.2;tl.rotation_euler=(d+Vector((0,0,-.08))).to_track_quat("-Z","Y").to_euler();tl.data.energy=(700 if s["t"][0]>=_L["r1"]["t1"] else 380)*fl;tb.location=h+d*.05;tb.rotation_euler=d.to_track_quat("Z","Y").to_euler()
        u=O["neeche_chehra"];u.data.energy=0
        if s["t"][0]==_L["r1"]["t0"]-.2:                                   # do chehre: torch neeche se
            X=R["rida"].X;u.location=Vector(((X["Head"]+R["saad"].X["Head"])/2).tolist())+Vector((0,-.45,-.55));u.data.energy=22
        if "ghoul" in s["act"]:
            hd=Vector(R["ghoul"].X["Head"].tolist());tl.location=hd+Vector((.35,-1.4,-.45));tl.rotation_euler=(hd-tl.location).to_track_quat("-Z","Y").to_euler();tl.data.energy=140*(1 if t<T()["jh"] else 3.5 if t<T()["jh"]+.45 else 0)
        if s["t"][0]>=T()["jh"]+.5:tl.data.energy=0;nl.data.energy=1.5
        if "saya" in s["act"]:                                            # saye ke peeche thandi roshni: kaala bair dikhe
            nl.location=(.1,-1.8,1.6);nl.data.energy=40
    if st=="jeep":
        b,cp=O["bat"],O["camera_prop"]
        if "raza" in s["act"]:
            X=R["raza"].X;h=Vector(X["RightHand"].tolist());fa=Vector(X["RightForeArm"].tolist());d=(h-fa).normalized();b.location=h+d*.42;b.rotation_euler=d.to_track_quat("Z","Y").to_euler()
        if "rida" in s["act"]:
            X=R["rida"].X;cp.location=(Vector(X["RightHand"].tolist())+Vector(X["LeftHand"].tolist()))/2+Vector((0,-.04,.02))
def titles(t):
    q=T();a0=q["jh"]+.9
    if a0<t<q["te"]:
        a=min(1,(t-a0)/.4,(q["te"]-t)/.35);return [("KOYLA KHAAN",150,.45,a,(40,40,225)),("PART 1: ANDAR",60,.62,a*min(1,max(0,(t-a0-.7)/.4)),(220,220,220))]
    return []
def comp(bpy,S):pass
def sfx(L):
    q=T(L);r1=L["r1"];n2=L["n2"];a0=q["jh"]+.9
    return [(0,"drone",.07),(0,"wind",.05,-.2),*[(.6+.95*i,"step",.16,.1) for i in range(int((r1["t0"]-1)/.95))],*[(r1["t0"]+i*1.,"impact/single-heart-beat",.3+.02*i) for i in range(5)],
     (n2["t0"]+.3,"breath",.12),(q["jh"]-1.6,"suspense/metallic-sweep-suspense",.15,0,1.3),(q["jh"],"scream",.24),(q["jh"],"impact/hard-horror-hit",.65),(a0,"impact/deep-heartbeat-impact",.55),(a0,"impact/big-cinematic-impact",.35)]
def music(L):
    q=T(L);return "dark-unforgiven.mp3",.16,((0,0),(.5,.55),(L["r1"]["t1"],.55),(L["r1"]["t1"]+.2,0),(q["te"],0),(q["te"]+.5,.5),(71.5,.5),(72,0))
def silence(L):q=T(L);return [(L["r1"]["t1"]+.3,L["n2"]["t0"]-.1),(q["jh"]-.35,q["jh"]-.01)]
def scares(L):return [(T(L)["jh"],1.)]
def fade(t,L):
    q=T(L);k=min(1,t/.6)
    if q["jh"]+.35<t<q["te"]:k=0.
    if q["te"]<=t<q["te"]+.5:k*=(t-q["te"])/.5
    return k

def grade(t,f):
    """poori video ek jaisa udaas, thanda, andhera mahol: jeep (din) wale hisse bhi dhundle aur neele"""
    import numpy as np
    if _L and t>=T()["te"]:
        g=f.mean(2,keepdims=True);f=f*.55+g*.45;f=f*np.float32((1.12,.98,.86))*.72
        f=f+(np.float32((38,30,26))-f)*.10
    return f

def after_char(n,c):
    if n!="rida":return
    import bpy
    for o in c.objs:
        if o.type=="MESH" and ("eye" in o.name.lower() or "cornea" in o.name.lower()):
            print("RAINEYE",o.name,"render",not o.hide_render,"cols",[x.name for x in o.users_collection],"mats",[(m.name,[n.type for n in m.node_tree.nodes][:12]) for m in o.data.materials if m and m.use_nodes])
