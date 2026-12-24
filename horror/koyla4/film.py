"""KOYLA KHAAN P1 - hissa 4 (5:00-7:16): Raza ka zakhm, geeli aawaz, helmet wala kamra, night vision ghoul."""
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","_3d"))
from koyla import *
from koyla import grade as _grade,music as _music
_L,DUR=load(os.path.dirname(os.path.abspath(__file__)));DUR=DUR or 140.
MODELS=[];TEXTURES=["rock_wall_08","dark_rock","worn_planks","rusty_metal_02"];HDRIS=[]
CAST={k:CAST[k] for k in("rida","saad","raza","baba","ghoul")}
def ln(i,who,tts,ro,gap=.35,**k):return dict(id=i,who=who,at=.4 if i=="H" else None,gap=gap,tts=tts,ro=ro,**k)
LINES=[ln("H","nar","सुरंग आगे तंग होती गई। पटरियों के किनारे तेज़, ज़ंग खाए हुए थे। और रज़ा, जो हर चीज़ पर हाथ मारता था, उसने एक टूटी गाड़ी को धक्का दिया।","Surang aage tang hoti gayi. Patriyon ke kinare tez, zang khaye hue the. Aur Raza, jo har cheez par hath maarta tha, us ne ek tooti gaari ko dhakka diya."),
 ln("I","raza","آہ! یار!","Aah! Yaar!",gap=.2),
 ln("J","nar","हथेली बीच से चिर गई थी। गरम ख़ून काले कोयले पर गिरा, और देखते ही देखते उसमें जज़्ब हो गया। जैसे ज़मीन प्यासी हो।","Hatheli beech se chir gayi thi. Garam khoon kaale koyle par gira, aur dekhte hi dekhte us mein jazb ho gaya. Jaise zameen pyaasi ho."),
 ln("K","rida","رکو، ہاتھ دو۔ رومال نہیں ہے، شرٹ سے باندھ دیتی ہوں۔","Ruko, haath do. Rumaal nahi hai, shirt se baandh deti hoon."),
 ln("L","nar","और तब, सुरंग के अँधेरे से, एक आवाज़ आई। गीली। धीमी। जैसे कोई ज़मीन से कुछ चाट रहा हो।","Aur tab, surang ke andhere se, ek awaz aayi. Geeli. Dheemi. Jaise koi zameen se kuch chaat raha ho.",gap=.7),
 ln("M","saad","کوئی... جانور ہے شاید۔","Koi... janwar hai shayad.",fx="sargoshi"),
 ln("N","baba","اس کان میں چالیس سال سے کوئی جانور نہیں۔","Is khaan mein chalees saal se koi janwar nahi."),
 ln("O","nar","थोड़ी दूर एक चौड़ा कमरा आया। और वहाँ दीवार पर, एक क़तार में, मज़दूरों के पुराने हेलमेट लटके हुए थे। साफ़। सीधे। जैसे किसी ने रोज़ उन्हें सजा के रखा हो।","Thodi door ek chaura kamra aaya. Aur wahan deewar par, ek qataar mein, mazdooron ke purane helmet latke hue the. Saaf. Seedhe. Jaise kisi ne roz unhe saja ke rakha ho.",gap=.8),
 ln("P","rida","ایک، دو، تین... بارہ۔ بارہ ہیلمٹ۔","Ek, do, teen... baarah. Baarah helmet."),
 ln("Q","baba","تیرہ تھے۔","Terah the.",gap=.6),
 ln("R","rida","تو تیرہواں کہاں ہے؟","To terahwan kahan hai?"),
 ln("S","nar","बाबा इलियास ने अपने धात के हाथ को मुट्ठी में बंद किया। टिक। और कुछ नहीं बोला।","Baba Ilyas ne apne dhaat ke haath ko mutthi mein band kiya. Tik. Aur kuch nahi bola."),
 ln("T","saad","یہ تو کمال ہے، دوستو۔ بارہ ہیلمٹ، تیرہ مزدور۔ کمنٹ میں بتاؤ، تیرہواں کہاں گیا؟","Yeh to kamaal hai, doston. Baarah helmet, terah mazdoor. Comment mein batao, terahwan kahan gaya?"),
 ln("U","nar","साद ने कैमरे को नाइट मोड पर किया, ताकि अँधेरा साफ़ दिखे। स्क्रीन पर सब हरा हरा था। रज़ा। बाबा। और रिदा। और रिदा के पीछे...","Saad ne camera ko night mode par kiya, taake andhera saaf dikhe. Screen par sab hara hara tha. Raza. Baba. Aur Rida. Aur Rida ke peeche..."),
 ln("V","nar","एक झुका हुआ, गंजा सर। लंबी गर्दन। और रिदा के बालों से सिर्फ़ एक उंगली दूर, एक खुला हुआ मुँह।","Ek jhuka hua, ganja sar. Lambi gardan. Aur Rida ke baalon se sirf ek ungli door, ek khula hua munh.",gap=1.9),
 ln("W","saad","رِدا! پیچھے!","Rida! Peeche!",gap=.3),
 ln("X","nar","रिदा घूमी। पीछे सिर्फ़ दीवार थी। और दीवार पर, तेरह हेलमेटों की जगह, अब सिर्फ़ ग्यारह थे।","Rida ghoomi. Peeche sirf deewar thi. Aur deewar par, terah helmeton ki jagah, ab sirf gyarah the."),
 ln("Y","rida","میں نے گنا تھا۔ بارہ تھے۔ اب گیارہ ہیں۔","Maine gina tha. Baarah the. Ab gyarah hain."),
 ln("Z","raza","بس یار، بہت ہو گیا۔ ویڈیو بن گئی۔ واپس چلو۔","Bas yaar, bohat ho gaya. Video ban gayi. Wapas chalo."),
 ln("a","saad","رضا ٹھیک کہہ رہا ہے۔ فوٹیج کافی ہے۔ رِدا، چلو۔","Raza theek keh raha hai. Footage kaafi hai. Rida, chalo."),
 ln("b","rida","بابا، سچ بتائیں۔ یہ ہیلمٹ کون اتار رہا ہے؟ یہاں اور کون ہے؟","Baba, sach batayein. Yeh helmet kaun utaar raha hai? Yahan aur kaun hai?"),
 ln("c","baba","جو تیرہواں ہیلمٹ نہیں پہن سکا۔ اب چلو، اس کے جاگنے سے پہلے۔","Jo terahwan helmet nahi pehen saka. Ab chalo, us ke jaagne se pehle.")]
def JH(L=None):L=L or _L;return L["V"]["t1"]-.3
HR=dict(rida=(.2,-.4),saad=(.9,1.4),raza=(.6,.6),baba=(.95,-.6))
def shots(L):
    a=lambda i,d=0:L[i]["t0"]+d;e=lambda i,d=0:L[i]["t1"]+d;jh=JH(L)
    S=[dict(t=(0,a("I",-.1)),act=dict(raza=walk((-.25,6.5),0,t0=2.,speed=.5,travel=.4,arms=lambda t,p:dict(Right=((-.25,-.85,-.3),(-.05,-1,-.1))) if p>.7 else {}),rida=walk((.4,7.6),0,t0=3.,speed=.5,travel=.4)),set="surang",torch=["rida","raza"],cam=wide(((1.0,3.2,1.2),(.9,3.4,1.2)),((-.2,6.,1.0),(-.2,5.8,1.0)),lens=28,f=3.5)),
     dict(t=(a("I",-.1),a("J",-.1)),act=dict(raza=stand((-.25,5.6),0,t0=3.,arms=dict(Right=((-.25,-.6,-.75),(.2,-.5,.84))),look=(-.1,5.3,1.2),lookw=.8,expr=dict(fear=1.))),set="surang",torch=["raza"],blood="raza",cam=dict(on="raza",pos=((.3,-.75,-.1),(.28,-.68,-.1)),to=(0,0,-.15),lens=38,f=2.4)),
     dict(t=(a("J",-.1),a("K",-.2)),act=dict(raza=stand((-.25,5.6),0,t0=3.,arms=dict(Right=((-.25,-.6,-.75),(.2,-.5,.84))),expr=dict(fear=1.))),set="surang",torch=["raza"],blood="raza",cam=dict(on="raza",bone="RightHand",pos=((.15,-.35,-.05),(.13,-.3,-.05)),to=(0,0,-.05),lens=50,f=2.)),
     dict(t=(a("K",-.2),a("L",-.3)),act=dict(rida=stand((.3,5.3),210,arms=dict(Right=((-.2,-.7,-.6),(.3,-.95,0)),Left=((.2,-.7,-.6),(-.3,-.95,0))),look=(-.25,5.6,1.1),lookw=.8),raza=stand((-.25,5.6),30,t0=3.,arms=dict(Right=((-.25,-.6,-.75),(.2,-.5,.84))),look=(.3,5.3,1.5),lookw=.6)),set="surang",torch=[],fill=(.0,5.45,.8,35),blood="raza",cam=wide(((1.25,5.0,1.5),(1.2,5.05,1.5)),((0,5.45,1.35),(0,5.45,1.35)),lens=32,f=2.4)),
     dict(t=(a("L",-.3),a("M",-.2)),act={},set="surang",fill=(0,2.,1.0,5),cam=wide(((0,3.6,1.1),(0,2.6,1.1)),((0,-10,1.0),(0,-10,1.0)),lens=30,f=5)),
     dict(t=(a("M",-.2),a("N",-.2)),act=dict(saad=stand((.45,6.0),0,t0=3.,arms=dict(Right=((-.2,-.8,-.2),(.1,-.95,.3))),look=(0,-4,1.5),lookw=.6,expr=dict(fear=.9))),set="surang",torch=[],fill=(.45,5.3,1.3,22),cam=cu("saad",1,d=.85)),
     dict(t=(a("N",-.2),a("O",-.6)),act=dict(baba=stand((-.3,6.5),0,clip="137_32",t0=3.,look=(0,-4,1.6),lookw=.7,expr=dict(squint=.8))),set="surang",torch=["baba"],cam=cu("baba",-1,d=.9)),
     dict(t=(a("O",-.6),a("P",-.2)),act={**{n:walk((HR[n][0]+.1,HR[n][1]+3.5),0,t0=1.+i,speed=.45,travel=.45) for i,n in enumerate(("rida","saad","raza","baba"))}},set="kamra",torch=["rida","baba","raza"],cam=wide(((1.6,-1.6,1.5),(1.5,-1.0,1.5)),((-2.3,1.2,1.5),(-2.3,.0,1.5)),lens=24,f=4)),
     dict(t=(a("P",-.2),a("Q",-.3)),act=dict(rida=stand(HR["rida"],-90,arms=dict(Right=((-.2,-.85,.3),(-.1,-.9,.35))),look=lambda t,p:(-2.2,-1.8+3.5*p,1.55),lookw=.8)),set="kamra",torch=[],fill=(-.6,-.4,2.,60),cam=wide(((-.5,-2.2,1.55),(-.5,-2.0,1.55)),((-2.2,0,1.5),(-2.2,.4,1.5)),lens=30,f=3)),
     dict(t=(a("Q",-.3),a("R",-.2)),act=dict(baba=stand(HR["baba"],-90,clip="137_32",t0=5.,look=(-2.2,0,1.5),lookw=.6)),set="kamra",torch=["baba"],cam=dict(on="baba",pos=((.1,.7,.05),(.1,.65,.05)),to=(0,0,-.05),lens=40,f=2.4)),
     dict(t=(a("R",-.2),a("S",-.2)),act=dict(rida=stand(HR["rida"],160,look=(.95,-.6,1.6),lookw=.8,expr=FEAR)),set="kamra",torch=[],fill=(.6,-.2,1.4,30),cam=cu("rida",-1,d=.85)),
     dict(t=(a("S",-.2),a("T",-.2)),act=dict(baba=stand(HR["baba"],-90,clip="137_32",t0=6.,arms=dict(Left=((.25,-.55,-.4),(.1,-.65,.7))),curl=(90,30))),set="kamra",torch=["baba"],cam=dict(on="baba",bone="LeftHand",pos=((.22,-.42,.06),(.2,-.38,.06)),to=(0,0,0),lens=50,f=2.)),
     dict(t=(a("T",-.2),a("U",-.2)),act=dict(saad=talk(HR["saad"],180,t0=6.,arms=dict(Right=((-.3,-.6,-.2),(.2,-.95,.3))),look=(.9,.3,1.6),lookw=.5,expr=dict(sm=.4))),set="kamra",torch=["saad"],cam=dict(on="saad",pos=((.25,-.85,-.05),(.23,-.78,-.05)),to=(0,0,-.05),lens=38,f=2.4)),
     dict(t=(a("U",-.2),a("W",-.2)),act=dict(rida=stand(HR["rida"],180,look=(.6,.6,1.5),lookw=.4,noblink=True),raza=stand(HR["raza"],200,t0=4.),baba=stand(HR["baba"],200,clip="137_32",t0=7.),ghoul=dict(clip="104_41",t0=1.,speed=.2,at=lambda t,p:(.25,-.85-.25*max(0,(t-a("V"))/2.)),face=180,travel=0,lean=40,curl=(55,55),handscale=1.3,noblink=True,
       expr=lambda t,p:dict(jawOpen=1.8*min(1,max(0,(t-a("V",1.))/1.)),phata=1.5*min(1,max(0,(t-a("V",1.))/1.)),eyeBlinkRight=1.,browDownLeft=1,browDownRight=1))),set="kamra",torch=[],fill=(.9,1.3,1.5,90),nvghoul=True,cam=wide(((.9,1.6,1.5),(.75,1.2,1.48)),((.25,-.6,1.55),(.25,-.7,1.6)),lens=(30,60),f=8)),
     dict(t=(a("W",-.2),a("X",-.1)),act=dict(saad=stand(HR["saad"],180,t0=6.,arms=dict(Right=((-.15,-.6,.75),(-.05,-.5,.85))),look=(.2,-.4,1.5),lookw=.8,expr=dict(fear=1.))),set="kamra",torch=["saad"],tpow=700,cam=dict(on="saad",pos=((-.3,-.7,0),(-.28,-.62,0)),to=(0,0,0),lens=32,f=2.4,shake=4)),
     dict(t=(a("X",-.1),a("Y",-.2)),act=dict(rida=stand(HR["rida"],-60,t0=4.,look=(-2.2,0,1.6),lookw=.8,expr=dict(fear=1.))),set="kamra",torch=["rida"],h11=True,cam=wide(((-.4,-2.4,1.55),(-.4,-2.2,1.55)),((-2.2,0,1.55),(-2.2,0,1.55)),lens=26,f=3)),
     dict(t=(a("Y",-.2),a("Z",-.2)),act=dict(rida=stand(HR["rida"],160,t0=4.,look=(.6,.6,1.6),lookw=.7,expr=dict(fear=1.),tremble=.8)),set="kamra",torch=[],h11=True,fill=(.6,0,1.4,30),cam=cu("rida",1,d=.75,lens=50)),
     dict(t=(a("Z",-.2),a("a",-.2)),act=dict(raza=talk(HR["raza"],200,t0=24.,look=(.2,-.4,1.5),lookw=.6,expr=dict(fear=.9))),set="kamra",torch=["raza"],h11=True,cam=cu("raza",1,d=.9)),
     dict(t=(a("a",-.2),a("b",-.2)),act=dict(saad=talk(HR["saad"],200,t0=8.,look=(.2,-.4,1.5),lookw=.6,expr=dict(fear=.9))),set="kamra",torch=["saad"],h11=True,cam=cu("saad",-1,d=.9)),
     dict(t=(a("b",-.2),a("c",-.2)),act=dict(rida=talk((.55,-.5),90,t0=6.,look=(.95,-.6,1.6),lookw=.8,expr=FEAR),baba=stand(HR["baba"],-90,clip="137_32",t0=8.,look=(.55,-.5,1.5),lookw=.6)),set="kamra",torch=["baba"],h11=True,cam=wide(((.75,-1.9,1.55),(.75,-1.8,1.55)),((.75,-.55,1.5),(.75,-.55,1.5)),lens=35,f=2.4)),
     dict(t=(a("c",-.2),DUR+1),act=dict(baba=walk((.95,-.6),180,clip="137_32",t0=8.,travel=0,look=(.95,3,1.6),lookw=.5,expr=dict(squint=.6))),set="kamra",torch=["baba"],h11=True,cam=dict(on="baba",pos=((.3,1.,.0),(.3,1.2,.05)),to=(0,0,-.1),lens=38,f=2.8))]
    return S
def build_set(m):
    tunnel(m,"surang",seed=3);tunnel(m,"kamra",-3,6,w=5.,h=3.,seed=9,helmets=12);base_lights(m)
    import bpy;M=bpy.data.materials.new("khoon");M.use_nodes=True;q=M.node_tree.nodes["Principled BSDF"];q.inputs["Base Color"].default_value=(.25,0,0,1);q.inputs["Roughness"].default_value=.15
    for i in range(10):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.012,location=(0,0,-9));o=bpy.context.object;o.name=f"khoon{i}";o.scale.z=1.8;o.data.materials.append(M)
_lights=lights
def lights(bpy,R,t,p,s):
    s2=dict(s)
    for k in("fill",):
        if callable(s.get(k)):s2[k]=s[k](t,p)
    _lights(bpy,R,t,p,s2);O=bpy.data.objects
    for i in range(12):
        hid=s.get("h11") and i==5;O[f"helmet{i}"].hide_render=hid or s.get("set")!="kamra";O[f"brim{i}"].hide_render=hid or s.get("set")!="kamra"
    for i in range(10):O[f"khoon{i}"].location=(0,0,-9)
    bn=s.get("blood")
    if bn and bn in R and bn in s["act"]:
        h=R[bn].X["RightHand"]
        for i in range(10):
            q=((t*1.7+i*.137)%1.);O[f"khoon{i}"].location=(h[0]+.01*math.sin(i*3),h[1]+.01*math.cos(i*5),max(.03,h[2]-.05-q*q*1.2))
def titles(t):return []
def comp(bpy,S):pass
def grade(t,f):
    L=_L;nv=[(L["U"]["t0"]+1.2,L["W"]["t0"]-.2)] if L else []
    return _grade(t,f,dark=False,nv=nv)
def sfx(L):
    jh=JH(L);a=lambda i,d=0:L[i]["t0"]+d
    return [(0,"drone",.07),(0,"wind",.04),(a("H",6.),"creak",.2),(a("I",-.15),"crack",.2),(a("J",3.),"drip",.2),(a("J",4.),"drip",.18),(a("L",1.),"breath",.15),(a("L",2.5),"breath",.14),(a("S",4.5),"tik",.4),(a("U",3.),"tik",.25),
     (jh,"impact/hard-horror-hit",.55),(jh,"scream",.16),(a("X",6.5),"clank",.22),(a("X",7.2),"clank",.14)]
def music(L):return _music(L,DUR,quiet=[(L["U"]["t1"],JH(L)+.4)])
def silence(L):return [(L["U"]["t1"]+.1,L["V"]["t0"]-.1)]
def scares(L):return [(JH(L),.9)]
def fade(t,L):return min(1,t/.6)
