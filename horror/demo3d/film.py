"""Demo 3D (10 sec): Hamza lalten le kar purane kamre mein. Isi file ko copy kar ke nayi 3D film banti hai."""
import math
DUR=10.0
QUALITY=dict(res=(1280,720),spp=16,exposure=1.1)
MODELS=["old_bed_frame","Lantern_01","hanging_picture_frame_02","wooden_stool_01","vintage_grandfather_clock_01","brass_pot_01"]
TEXTURES=["worn_plaster_wall","dirt_floor","dark_wooden_planks"]
CAST=dict(
 hamza=dict(gender=1.,age=.46,weight=.42,muscle=.45,height=.55,skin="young_asian_male",tint=(.80,.63,.52),hair=["hair/short02"],hairtint=(.10,.08,.07),brow="eyebrow006",kameez=(.23,.31,.38),shalwar=(.50,.50,.47),dheela=.7),
 dadi=dict(gender=0.,age=.97,weight=.45,muscle=.3,height=.35,skin="old_asian_female",tint=(.80,.64,.53),hair=["hair/bob02"],brow="eyebrow002",kameez=(.30,.24,.22),shalwar=(.40,.38,.35),hairtint=(.62,.60,.57)),
 bhoot=dict(gender=.2,age=.95,weight=.05,muscle=.2,height=.8,scale=1.0,skin="old_african_female",tint=(.16,.14,.14),rough=.30,sss=.05,skinbump=.5,pore=90,hair=["hair/long01"],hairtint=(.03,.03,.03),brow=None,eyeglow=(.95,.92,.80,1.6),kameez=(.035,.03,.03),dirt=.6,dheela=1.3,
  targets={"cheek/*-cheek-volume-decr":1.,"cheek/*-cheek-bones-incr":.9,"eyes/*-eye-scale-incr":.7,"mouth/mouth-scale-horiz-incr":1.,"chin/chin-height-incr":.6,"head/head-scale-vert-incr":.5}))
VOICES=dict(hamza=("ur-PK-AsadNeural","+4%","+4Hz"),dadi=("hi-IN-SwaraNeural","-8%","-26Hz"))
CAPCOL=dict(hamza=(255,220,175),dadi=(235,80,80))
LINES=[dict(id="1",who="hamza",tts="دادی؟ آپ کمرے میں ہیں؟",ro="Dadi? Aap kamre mein hain?",at=2.65),
 dict(id="2",who="dadi",tts="मैं तो... तेरे पीछे हूँ बेटा।",ro="Main to... tere peeche hoon beta.",at=5.1,fx="sargoshi",gain=1.25)]
JH=8.75                                             # bara jhatka
LAMP=((-.30,-.35,-.88),(-.10,-.93,.10))              # daayan haath lalten uthaye: baazu, kalai ki simt
FEAR=dict(browInnerUp=.9,eyeWideLeft=.7,eyeWideRight=.7,mouthStretchLeft=.25,mouthStretchRight=.25)
def shots(L):
    return [
 dict(t=(0,2.4),act=dict(hamza=dict(clip="77_25",t0=2.,at=(.45,2.0),face=0,travel=1.,arms=dict(Right=LAMP,Left=((.12,-.1,-.98),(.08,-.35,-.93))),curl=(20,65),look=lambda t,p:(-1.5+3*p,-2.5,1.5),expr=FEAR),
   dadi=dict(clip="137_32",at=(-2.35,2.35),face=25,expr={},noblink=True)),cam=dict(pos=((1.0,-3.0,1.0),(.75,-2.6,1.1)),to=((-.1,1.2,1.15),(-.1,.9,1.2)),lens=27,f=4,focus=4.2)),
 dict(t=(2.4,4.9),act=dict(hamza=dict(clip="137_28",t0=1.,at=(.4,.3),face=0,travel=.3,arms=dict(Right=((-.35,-.30,-.88),(-.05,-.75,.62))),curl=(20,65),tremble=.8,look=lambda t,p:(.4+.9*math.sin(t*1.9),-2,1.6),gaze=lambda t,p:(.35*math.sin(t*2.6),0),expr=FEAR)),
   cam=dict(on="hamza",hold=.85,pos=((.28,-1.10,.08),(.20,-.86,.08)),to=(0,0,.06),lens=50,f=2.)),
 dict(t=(4.9,7.3),act=dict(dadi=dict(clip="137_32",t0=2.,at=(-1.7,1.9),face=15,travel=0,extra=lambda t,p:dict(Head=(-8,-18*max(0,p-.35)/.65,0),Neck=(-6,0,0)),gaze=lambda t,p:(0,.15),noblink=True,
   expr=lambda t,p:dict(mouthSmileLeft=.9*max(0,p-.55)/.45,mouthSmileRight=.9*max(0,p-.55)/.45,browDownLeft=.7,browDownRight=.7,eyeWideLeft=.5*p,eyeWideRight=.5*p))),
   cam=dict(on="dadi",pos=((-.30,-1.45,-.10),(-.15,-1.05,-.04)),to=(0,0,-.08),lens=45,f=2.2)),
 dict(t=(7.3,JH-.05),act=dict(hamza=dict(clip="137_28",t0=3.,at=(-.25,-.6),face=0,travel=.2,arms=dict(Right=((-.35,-.30,-.88),(-.05,-.75,.62))),curl=(20,65),tremble=1.6,look=lambda t,p:(-.25+2.2*p,-1.6+1.6*p,1.6),gaze=lambda t,p:(.9*p,0),expr=dict(FEAR,jawOpen=.2)),
   bhoot=dict(clip="104_41",t0=1.5,at=(.35,.75),face=-5,travel=.35,arms=dict(Left=((.5,-.2,-.8),(.25,-.75,-.3))),curl=(35,35),handscale=1.35,look=(-.2,-1.2,1.6),noblink=True,expr=dict(jawOpen=.35))),
   cam=dict(pos=((.25,-2.0,1.52),(.22,-1.75,1.55)),to=((.02,0,1.58),(.05,0,1.62)),lens=38,f=2.8,focus=1.25)),
 dict(t=(JH-.05,DUR+1),act=dict(bhoot=dict(clip="104_41",t0=3.,at=lambda t,p:(0,.9-2.05*min(1,(t-JH+.05)/.55)**.6),face=0,travel=0,lean=22,arms=dict(Left=((.45,-.85,-.12),(-.1,-.98,-.05)),Right=((-.45,-.85,-.12),(.1,-.98,-.05))),curl=(40,40),handscale=1.5,look=(0,-3,1.55),noblink=True,tremble=3,
   expr=dict(jawOpen=1.7,mouthStretchLeft=.8,mouthStretchRight=.8,browDownLeft=1,browDownRight=1,eyeWideLeft=1,eyeWideRight=1,mouthUpperUpLeft=.8,mouthUpperUpRight=.8,noseSneerLeft=1,noseSneerRight=1))),
   cam=dict(pos=(0,-2.6,1.5),to=(0,0,1.55),lens=30,f=4,focus=1.3,shake=6,ease=0))]
def build_set(m):
    global K;m.kamra();m.world((.10,.16,.28),.12)
    m.prop("old_bed_frame",(-2.1,-.2,0),0,w=2.0);c=m.bpy.data.materials.new("gadda");c.use_nodes=True;c.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.20,.17,.14,1)
    m.prop("hanging_picture_frame_02",(-1.4,2.96,1.55),0,h=.55);m.prop("vintage_grandfather_clock_01",(2.3,2.7,0),0,h=2.05);m.prop("wooden_stool_01",(1.9,1.1,0),20,h=.45);m.prop("brass_pot_01",(1.9,1.1,.45),0,h=.22)
    m.prop("Lantern_01",(0,0,0),0,h=.34,tag="lalten")
    m.lamp("POINT","lau",(0,0,1),70,(1.,.50,.18),.03);m.lamp("SUN","chaand",(5,0,5),1.6,(.55,.72,1.),.012,to=(1.2,-.4,1.2))
    m.lamp("AREA","khirki",(3.6,0,1.7),110,(.45,.65,1.),1.2,to=(0,.4,.8));m.lamp("POINT","neeche",(0,0,-5),0,(.45,1.,.55),.15);m.lamp("AREA","kinara",(0,0,-5),0,(.5,.7,1.),.6)
def lights(bpy,R,t,p,s):
    O=bpy.data.objects;a=s["act"];l,u,n,k=O["lalten"],O["lau"],O["neeche"],O["kinara"]
    fl=1+.10*math.sin(t*21)+.07*math.sin(t*13.7+1)+.05*math.sin(t*37)
    for a_,b_ in((7.75,.08),(8.05,.06),(8.3,.10)):fl*=1-.8*math.exp(-((t-a_)/b_)**2)
    if t>=JH-.35:fl=0
    n.data.energy=0;k.data.energy=0
    show="hamza" in a;l.hide_render=not show
    for c in l.children_recursive:c.hide_render=not show
    if show:
        h=R["hamza"].X["RightHandMiddle1"];l.location=(h[0],h[1],h[2]-.33);l.rotation_euler=(.12*math.sin(t*3.1),.10*math.sin(t*2.6),0);u.location=(h[0],h[1],h[2]-.20);u.data.energy=70*fl
    else:u.data.energy=0;u.location=(0,0,-5)
    if s["t"][0]==4.9:                               # Dadi: neeche se bimaar roshni, peeche se neeli
        h=R["dadi"].X["Head"];f=R["dadi"].F;q=h+f@[.25,-.55,-.45];n.location=q.tolist();n.data.energy=5*(1+.12*math.sin(t*19));n.data.color=(1.,.62,.34);q=h+f@[-.7,.6,.5];k.location=q.tolist();k.data.energy=14;k.rotation_euler=(__import__("mathutils").Vector((h-q).tolist())).to_track_quat("-Z","Y").to_euler()
    if "bhoot" in a:
        h=R["bhoot"].X["Head"];q=h+R["bhoot"].F@[-.6,.55,.5];k.location=q.tolist();k.data.energy=45;k.rotation_euler=(__import__("mathutils").Vector((h-q).tolist())).to_track_quat("-Z","Y").to_euler()
        if t>=JH-.05:
            q=h+R["bhoot"].F@[.1,-.75,-.55];n.location=q.tolist();n.data.color=(.55,1.,.60);n.data.energy=(26 if t>=JH else 0)*(1+.35*math.sin(t*60));k.data.energy=40 if t>=JH else 0
def sfx(L):
    return [(0,"wind",.10,-.1),(0,"drone",.05),*[(.25+.62*i,"step",.30,.1) for i in range(4)],(1.1,"creak",.16,-.4),(L["1"]["t1"]+.1,"breath",.10),(4.9,"impact/single-heart-beat",.3),(5.9,"impact/single-heart-beat",.3),(6.9,"impact/single-heart-beat",.38),(7.3,"suspense/metallic-sweep-suspense",.16,0,1.3),
     (7.55,"crack",.17,.3),(7.75,"crack",.17,.4),(8.05,"crack",.2,.2),(JH,"scream",.22),(JH,"impact/hard-horror-hit",.62)]
def music(L):return "horror-piano.mp3",.20,((0,0),(.6,1),(7.2,1),(8.2,.2),(8.35,0),(DUR,0))
def silence(L):return [(JH-.35,JH-.01)]
def scares(L):return [(JH,1.)]
def fade(t,L):return min(1,t/.5)*(1 if t<9.55 else max(0,1-(t-9.55)/.12))
