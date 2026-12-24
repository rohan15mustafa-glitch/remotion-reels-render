"""KOYLA KHAAN P1 - hissa 5 (7:16-9:42): wapsi, daraar se haath, Saad ki pindli, toota pinjra, chabaya taar."""
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","_3d"))
from koyla import *
from koyla import grade as _grade,music as _music
_L,DUR=load(os.path.dirname(os.path.abspath(__file__)));DUR=DUR or 150.
MODELS=[];TEXTURES=["rock_wall_08","dark_rock","worn_planks","rusty_metal_02"];HDRIS=[]
CAST={k:CAST[k] for k in("rida","saad","raza","baba","ghoul")}
def ln(i,who,tts,ro,gap=.35,**k):return dict(id=i,who=who,at=.4 if i=="d" else None,gap=gap,tts=tts,ro=ro,**k)
LINES=[ln("d","nar","पहली दफ़ा रज़ा की आवाज़ में दिखावा नहीं था। वो वापस पिंजरे की तरफ़ चल पड़े। तेज़। बहुत तेज़। मगर खान का रास्ता अब वो नहीं लग रहा था जो आते वक़्त था।","Pehli dafa Raza ki awaz mein dikhawa nahi tha. Woh wapas pinjre ki taraf chal pade. Tez. Bohat tez. Magar khaan ka raasta ab woh nahi lag raha tha jo aate waqt tha."),
 ln("e","saad","یہ موڑ آتے وقت تھا؟","Yeh mor aate waqt tha?"),
 ln("f","baba","سیدھا چلو۔ پیچھے مت دیکھنا۔","Seedha chalo. Peeche mat dekhna."),
 ln("g","nar","सुरंग इतनी तंग हो गई कि उन्हें एक क़तार में चलना पड़ा। आगे बाबा, फिर रज़ा, फिर रिदा। और सबसे पीछे साद, कैमरा अभी भी चल रहा था।","Surang itni tang ho gayi ke unhe ek qataar mein chalna para. Aage Baba, phir Raza, phir Rida. Aur sab se peeche Saad, camera abhi bhi chal raha tha.",gap=.6),
 ln("h","nar","दीवार में एक दरार थी। पतली, लंबी, स्याह। साद उसके पास से गुज़रा...","Deewar mein ek daraar thi. Patli, lambi, siyah. Saad us ke paas se guzra..."),
 ln("i","nar","और दरार से लंबी, पतली, हड्डियों जैसी उंगलियाँ निकलीं, और साद की पिंडली में गड़ गईं।","Aur daraar se lambi, patli, haddiyon jaisi ungliyan nikleen, aur Saad ki pindli mein gar gayin.",gap=1.9),
 ln("j","saad","آآآہ! چھوڑو! چھوڑو مجھے!","Aaaah! Chhoro! Chhoro mujhe!",gap=.2),
 ln("k","nar","नाख़ून पिंडली के गोश्त को चीरते हुए नीचे उतरे। ख़ून की गरम धार कोयले पर फैल गई। और दरार के अंदर से एक भूखी, ख़ुशी भरी साँस आई।","Nakhun pindli ke gosht ko cheerte hue neeche utre. Khoon ki garam dhaar koyle par phail gayi. Aur daraar ke andar se ek bhookhi, khushi bhari saans aayi."),
 ln("l","raza","چھوڑ اسے!","Chhor use!",gap=.2),
 ln("m","nar","बैट हाथ पर लगा। हड्डी की आवाज़ आई। और वो हाथ, चीख़ता हुआ, वापस दरार में ग़ायब हो गया।","Bat haath par laga. Haddi ki awaz aayi. Aur woh haath, chheekhta hua, wapas daraar mein ghaib ho gaya."),
 ln("n","rida","سعد! سعد، مجھے دیکھو۔ سانس لو۔","Saad! Saad, mujhe dekho. Saans lo."),
 ln("o","saad","وہ... وہ مجھے لے جا رہا تھا، رِدا۔ اندر۔ دیوار کے اندر۔ اس کی انگلیاں برف جیسی ٹھنڈی تھیں۔","Woh... woh mujhe le ja raha tha, Rida. Andar. Deewar ke andar. Us ki ungliyan barf jaisi thandi theen."),
 ln("p","nar","रज़ा ने बैट को देखा। बैट पर गोरा सुरमई चमड़ा चिपका हुआ था। मुर्दे जैसा। और उसमें एक पीला, नुकीला दाँत फँसा था।","Raza ne bat ko dekha. Bat par gora surmayi chamra chipka hua tha. Murde jaisa. Aur us mein ek peela, nukeela daant phansa tha."),
 ln("q","raza","یہ... یہ کس کا دانت ہے، بابا؟","Yeh... yeh kis ka daant hai, Baba?"),
 ln("r","baba","اس کا جو بھوکا ہے۔ اٹھاؤ اسے۔ پنجرے تک پہنچنا ہے۔","Us ka jo bhooka hai. Uthao ise. Pinjre tak pahunchna hai."),
 ln("s","nar","वो घसीटते हुए पिंजरे तक पहुँचे। मगर पिंजरा वहाँ नहीं था। वो नीचे गिरा पड़ा था, टूटा हुआ। और जो मोटा तार उसे थामता था...","Woh ghaseet te hue pinjre tak pahunche. Magar pinjra wahan nahi tha. Woh neeche gira para tha, toota hua. Aur jo mota taar use thaamta tha...",gap=.8),
 ln("t","rida","یہ کٹا نہیں ہے۔ یہ... چبایا گیا ہے۔","Yeh kata nahi hai. Yeh... chabaya gaya hai."),
 ln("u","nar","मोटे लोहे के तार पर दाँतों के निशान थे। गहरे। पीले। और तार के सिरे पर अभी तक गीला लाल रंग लगा था।","Mote lohe ke taar par daanton ke nishan the. Gehre. Peele. Aur taar ke sire par abhi tak geela laal rang laga tha."),
 ln("v","saad","فون... کسی کے فون میں سگنل ہے؟","Phone... kisi ke phone mein signal hai?"),
 ln("w","raza","تین سو فٹ نیچے سگنل؟ تم پاگل ہو؟ بابا، دوسرا راستہ بتاؤ! ابھی!","Teen sau foot neeche signal? Tum pagal ho? Baba, doosra raasta batao! Abhi!"),
 ln("x","baba","ہوا کی سرنگ۔ پرانی۔ وہاں سے اوپر کی طرف سیڑھی جاتی ہے۔ اگر وہ اب بھی ہے۔","Hawa ki surang. Purani. Wahan se oopar ki taraf seedhi jaati hai. Agar woh ab bhi hai."),
 ln("y","rida","اگر وہ ہے؟ اور اگر وہاں بھی وہ ہوا تو؟","Agar woh hai? Aur agar wahan bhi woh hua to?"),
 ln("z","raza","تو اس دفعہ میں اس کا سر اڑا دوں گا۔ بس میرے پیچھے رہنا، سب۔","To is dafa main us ka sar uda doonga. Bas mere peeche rehna, sab.")]
def JH(L=None):L=L or _L;return L["i"]["t1"]-.4
CR=1.2
def shots(L):
    a=lambda i,d=0:L[i]["t0"]+d;e=lambda i,d=0:L[i]["t1"]+d;jh=JH(L)
    Q=lambda y:{"baba":(.05,y),"raza":(-.05,y+1.),"rida":(.05,y+2.),"saad":(-.05,y+3.)}
    S=[dict(t=(0,a("e",-.2)),act={n:walk((x,6.+i*1.),0,t0=1.+i,speed=.75,travel=.75) for i,(n,x) in enumerate((("baba",.3),("raza",-.3),("rida",.35),("saad",-.2)))},set="surang",torch=["rida","baba","raza"],cam=wide(((.6,-.5,1.3),(.5,0,1.3)),((0,8,1.3),(0,8,1.3)),lens=26,f=4,shake=2)),
     dict(t=(a("e",-.2),a("f",-.2)),act=dict(saad=stand((.4,3.4),0,t0=3.,arms=dict(Right=((-.2,-.8,-.2),(.1,-.95,.3))),look=lambda t,p:(-1.5,2,1.5) if p<.5 else (1.5,2,1.5),lookw=.7,expr=FEAR)),set="surang",torch=["saad"],cam=cu("saad",1,d=.9)),
     dict(t=(a("f",-.2),a("g",-.4)),act=dict(baba=stand((.2,2.4),180,clip="137_32",t0=3.,arms=dict(Left=((.15,-.85,-.2),(.05,-1,.1))),look=(.4,3.4,1.6),lookw=.6,expr=dict(squint=.7))),set="surang",torch=["baba"],cam=cu("baba",1,d=.9)),
     dict(t=(a("g",-.4),a("h",-.2)),act={n:walk(Q(1.)[n],0,t0=1.+i*1.3,speed=.6,travel=.55) for i,n in enumerate(("baba","raza","rida","saad"))},set="tang",torch=["baba","rida","raza"],cam=wide(((.1,6.6,1.5),(.1,6.4,1.5)),((0,0,1.2),(0,0,1.2)),lens=26,f=4)),
     dict(t=(a("h",-.2),a("i",-1.9)),act=dict(saad=walk((-.05,4.3),0,t0=5.,speed=.45,travel=.35,arms=dict(Right=((-.2,-.8,-.2),(.1,-.95,.3))),look=(.6,CR,1.3),lookw=lambda t,p:.6*p)),set="tang",torch=["saad"],tpow=300,cam=wide(((-.5,CR+.9,1.0),(-.5,CR+.7,1.0)),((.7,CR,1.0),(.7,CR,1.0)),lens=32,f=3)),
     dict(t=(a("i",-1.9),jh+.8),act=dict(saad=stand((-.05,CR+.2),0,t0=6.,arms=dict(Right=((-.2,-.8,-.2),(.1,-.95,.3))),expr=dict(fear=1.)),ghoul=dict(clip="104_41",t0=2.,speed=.2,at=(1.75,CR+.25),face=-90,travel=0,lean=10,arms=lambda t,p:dict(Right=((-.15,-.55,-.82),(-.25,-.6,-.75))) if t>a("i",1.) else dict(Right=((0,-.2,-.98),(0,-.2,-.98))),curl=(70,70),handscale=1.5,noblink=True)),set="tang",torch=["saad"],tpow=320,cam=wide(((-.75,CR-.3,.35),(-.75,CR-.25,.35)),((.4,CR+.15,.3),(.4,CR+.15,.3)),lens=28,f=2.8)),
     dict(t=(jh+.8,a("l",-.2)),act=dict(saad=dict(clip="77_16",t0=1.5,speed=.6,at=lambda t,p:(-.05,CR+.2-.0+.3*p),face=-90,travel=0,expr=dict(fear=1.)),ghoul=dict(clip="104_41",t0=2.,speed=.2,at=(1.75,CR+.25),face=-90,travel=0,arms=dict(Right=((-.15,-.55,-.82),(-.25,-.6,-.75))),curl=(80,80),handscale=1.5,noblink=True)),set="tang",torch=["saad"],blood=("saad","LeftFoot"),cam=wide(((-.9,CR-.8,1.6),(-.85,CR-.7,1.55)),((.1,CR+.3,.3),(.1,CR+.3,.3)),lens=28,f=3,shake=3)),
     dict(t=(a("l",-.2),a("n",-.2)),act=dict(raza=stand((-.3,CR-.5),-60,t0=5.,arms=lambda t,p:dict(Right=((-.3,.2,.93),(-.2,.3,.93))) if t<a("m",.3) else dict(Right=((-.1,-.95,-.2),(0,-.9,-.4))),look=(.8,CR+.2,.3),lookw=.7,expr=dict(angry=1.,fear=.3))),set="tang",torch=[],fill=(-.3,CR-1.,1.2,40),bat="raza",cam=wide(((-1.0,CR-1.6,1.0),(-.95,CR-1.5,1.0)),((-.1,CR-.4,1.0),(-.1,CR-.4,1.0)),lens=30,f=2.8,shake=3)),
     dict(t=(a("n",-.2),a("o",-.2)),act=dict(rida=stand((-.1,CR+.8),180,t0=3.,lean=25,look=(-.05,CR+.2,.6),lookw=.8,expr=dict(fear=1.))),set="tang",torch=[],fill=(-.1,CR+.2,1.,30),cam=cu("rida",-1,d=.85)),
     dict(t=(a("o",-.2),a("p",-.2)),act=dict(saad=stand((-.05,CR+.2),180,t0=6.,look=(-.1,CR+.8,1.4),lookw=.7,tremble=.8,expr=dict(fear=1.))),set="tang",torch=[],fill=(-.1,CR+.6,1.3,26),cam=cu("saad",1,d=.8,lens=50)),
     dict(t=(a("p",-.2),a("q",-.2)),act=dict(raza=stand((-.3,CR-.5),0,t0=5.,arms=dict(Right=((-.2,-.55,-.8),(.1,-.95,.3))),look=(-.3,CR-1.2,1.2),lookw=.8,expr=dict(fear=1.))),set="tang",torch=[],fill=(-.3,CR-1.1,1.2,30),bat="raza",tooth=True,cam=dict(on="raza",bone="RightHand",pos=((.1,-.45,.15),(.09,-.42,.14)),to=(0,-.35,0),lens=45,f=2.2)),
     dict(t=(a("q",-.2),a("r",-.2)),act=dict(raza=talk((-.3,CR-.5),20,t0=30.,look=(.3,CR-1.3,1.6),lookw=.6,expr=dict(fear=1.))),set="tang",torch=["raza"],bat="raza",cam=cu("raza",1,d=.9)),
     dict(t=(a("r",-.2),a("s",-.6)),act=dict(baba=stand((.3,CR-1.3),200,clip="137_32",t0=9.,look=(-.3,CR-.5,1.6),lookw=.6,expr=dict(squint=.7))),set="tang",torch=["baba"],cam=cu("baba",-1,d=.9)),
     dict(t=(a("s",-.6),a("t",-.2)),act={n:walk((x,3.5+i*.7),0,t0=2.+i,speed=.45,travel=.4) for i,(n,x) in enumerate((("baba",.4),("rida",-.3),("raza",.2),("saad",-.35)))},set="gira",torch=["baba","rida","raza"],cam=wide(((1.4,-1.8,2.6),(1.3,-1.6,2.5)),((0,0,.6),(0,0,.6)),lens=24,f=4)),
     dict(t=(a("t",-.2),a("u",-.2)),act=dict(rida=stand((-.3,1.6),180,arms=dict(Right=((-.15,-.85,.3),(-.05,-.9,.4))),look=(.3,.6,1.9),lookw=.8,expr=FEAR)),set="gira",torch=["rida"],cam=cu("rida",1,d=.85)),
     dict(t=(a("u",-.2),a("v",-.2)),act={},set="gira",fill=(.4,.2,2.4,60),cam=wide(((.25,.35,2.15),(.22,.38,2.1)),((0,0,2.0),(0,0,1.95)),lens=60,f=2)),
     dict(t=(a("v",-.2),a("w",-.2)),act=dict(saad=stand((.4,2.4),180,t0=6.,arms=dict(Right=((-.15,-.85,-.3),(.1,-.6,.8))),look=(.4,1.9,1.2),lookw=.8,expr=FEAR)),set="gira",torch=[],fill=(.4,2.,1.2,30),cam=cu("saad",-1,d=.85)),
     dict(t=(a("w",-.2),a("x",-.2)),act=dict(raza=talk((.1,2.2),180,t0=40.,look=(.6,3.,1.6),lookw=.6,expr=dict(angry=1.)),baba=stand((.6,3.0),0,clip="137_32",t0=11.,look=(.1,2.2,1.6),lookw=.6)),set="gira",torch=["baba"],bat="raza",cam=wide(((1.5,2.6,1.55),(1.45,2.62,1.55)),((.35,2.6,1.55),(.35,2.6,1.55)),lens=32,f=2.8)),
     dict(t=(a("x",-.2),a("y",-.2)),act=dict(baba=stand((.6,3.0),0,clip="137_32",t0=13.,arms=dict(Right=((-.1,-.95,.1),(0,-1,.12))),look=(-2,-4,2),lookw=.5,expr=dict(squint=.6))),set="gira",torch=["baba"],cam=cu("baba",1,d=.95)),
     dict(t=(a("y",-.2),a("z",-.2)),act=dict(rida=stand((-.3,2.6),180,t0=5.,look=(.6,3.0,1.6),lookw=.7,expr=FEAR)),set="gira",torch=[],fill=(-.3,2.,1.3,26),cam=cu("rida",-1,d=.85)),
     dict(t=(a("z",-.2),DUR+1),act=dict(raza=stand((.1,2.2),0,t0=6.,arms=dict(Right=((-.3,-.5,.6),(-.2,-.7,.6))),look=(0,-4,1.7),lookw=.6,tremble=.6,expr=dict(angry=.7,fear=.4))),set="gira",torch=["raza"],bat="raza",cam=dict(on="raza",pos=((.3,-1.,-.45),(.27,-.9,-.42)),to=(0,0,-.05),lens=30,f=2.8))]
    return S
def build_set(m):
    tunnel(m,"surang",seed=5);tunnel(m,"tang",-4,9,w=1.8,h=2.2,seed=7,crack=CR);P=cage(m,"gira")
    import bpy,math;P.rotation_euler=(math.radians(22),math.radians(8),0);P.location=(0,0,-.3)
    for o in bpy.data.objects:
        if o.name=="taar":o.scale.z=.05;o.location.z=2.0
    base_lights(m)
    M=bpy.data.materials.new("khoon");M.use_nodes=True;q=M.node_tree.nodes["Principled BSDF"];q.inputs["Base Color"].default_value=(.25,0,0,1);q.inputs["Roughness"].default_value=.15
    for i in range(14):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.014,location=(0,0,-9));o=bpy.context.object;o.name=f"khoon{i}";o.scale.z=1.8;o.data.materials.append(M)
    Y=bpy.data.materials.new("daant1");Y.use_nodes=True;Y.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.4,.26,.06,1)
    bpy.ops.mesh.primitive_cone_add(radius1=.012,depth=.05,location=(0,0,-9));t=bpy.context.object;t.name="daant_bat";t.data.materials.append(Y)
_lights=lights
def lights(bpy,R,t,p,s):
    _lights(bpy,R,t,p,s);O=bpy.data.objects
    for i in range(14):O[f"khoon{i}"].location=(0,0,-9)
    O["daant_bat"].location=(0,0,-9)
    b=s.get("blood")
    if b and b[0] in R and b[0] in s["act"]:
        h=R[b[0]].X[b[1]]
        for i in range(14):
            q=((t*1.4+i*.11)%1.);O[f"khoon{i}"].location=(h[0]+.04*math.sin(i*3)+q*.15*math.cos(i),h[1]+.04*math.cos(i*5),max(.01,h[2]+.15-q*q*.4))
    if s.get("tooth"):O["daant_bat"].location=O["bat"].location;O["daant_bat"].rotation_euler=O["bat"].rotation_euler
def titles(t):return []
def comp(bpy,S):pass
def grade(t,f):return _grade(t,f,dark=False)
def sfx(L):
    jh=JH(L);a=lambda i,d=0:L[i]["t0"]+d
    return [(0,"drone",.07),*[(a("d",.4+.55*i),"step",.18) for i in range(14)],(jh,"impact/hard-horror-hit",.6),(jh+.05,"crack",.25),(a("k",1.),"breath",.2),(a("m",.1),"crack",.4),(a("m",.15),"impact/short-bass-hit",.4),(a("m",1.),"scream",.12),(a("s",3.),"creak",.2),(a("t",1.),"clank",.15),(a("u",4.),"drip",.25),(a("x",2.),"tik",.3)]
def music(L):return _music(L,DUR,quiet=[(L["h"]["t0"],JH(L)+.4)])
def silence(L):return [(L["h"]["t1"]+.1,L["i"]["t0"]-.1)]
def scares(L):return [(JH(L),1.),(L["m"]["t0"]+.1,.6)]
def fade(t,L):return min(1,t/.6)
