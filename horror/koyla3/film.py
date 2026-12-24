"""KOYLA KHAAN P1 - hissa 3 (2:58-5:00): pinjra neeche, pehli surang, lamba saya."""
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","_3d"))
from koyla import *
from koyla import grade as _grade,music as _music
_L,DUR=load(os.path.dirname(os.path.abspath(__file__)));DUR=DUR or 125.
MODELS=[];TEXTURES=["rock_wall_08","dark_rock","worn_planks","rusty_metal_02"];HDRIS=[]
CAST={k:CAST[k] for k in("rida","saad","raza","baba","saya")}
def ln(i,who,tts,ro,gap=.35,**k):return dict(id=i,who=who,at=.4 if i=="p" else None,gap=gap,tts=tts,ro=ro,**k)
LINES=[ln("p","nar","खान का मुँह पहाड़ में एक काले ज़ख़्म जैसा था। अंदर उतरने का सिर्फ़ एक रास्ता था। ज़ंग लगा लोहे का एक पिंजरा, जो एक मोटे तार से लटक रहा था।","Khaan ka munh pahar mein ek kaale zakhm jaisa tha. Andar utarne ka sirf ek raasta tha. Zang laga lohe ka ek pinjra, jo ek mote taar se latak raha tha."),
 ln("q","rida","یہ تار کتنا پرانا ہے، بابا؟","Yeh taar kitna purana hai, Baba?"),
 ln("r","baba","مجھ سے کم۔","Mujh se kam."),
 ln("s","nar","पिंजरा नीचे जाने लगा। ऊपर का दिन छोटा होता गया, एक सिक्का, फिर एक सुई, फिर कुछ नहीं। और अँधेरे में रिदा ने सुना, बाबा इलियास अपनी साँस के नीचे गिन रहा था। एक। दो। तीन।","Pinjra neeche jaane laga. Oopar ka din chhota hota gaya, ek sikka, phir ek sui, phir kuch nahi. Aur andhere mein Rida ne suna, Baba Ilyas apni saans ke neeche gin raha tha. Ek. Do. Teen.",gap=.6),
 ln("t","rida","کیا گن رہے ہیں؟","Kya gin rahe hain?",fx="sargoshi"),
 ln("u","baba","سیڑھیاں۔ پرانی عادت ہے۔","Seedhiyan. Purani aadat hai."),
 ln("v","raza","بابا، آپ یہاں کب سے چوکیدار ہیں؟ اتنی سنسان جگہ پر اکیلے ڈر نہیں لگتا؟","Baba, aap yahan kab se chowkidar hain? Itni sunsaan jagah par akele darr nahi lagta?",gap=.6),
 ln("w","baba","ڈر انہیں لگتا ہے جن کے پاس کھونے کو کچھ ہو، بیٹا۔ میرے پاس اب صرف یہ ہاتھ بچا ہے۔","Darr unhe lagta hai jin ke paas khone ko kuch ho, beta. Mere paas ab sirf yeh haath bacha hai."),
 ln("x","nar","नीचे एक लंबी सुरंग थी। ज़मीन पर कोयला ढोने वाली गाड़ियों की पुरानी पटरियाँ। दीवारों पर काला पसीना, और हवा में एक अजीब बू। जैसे किसी ने चालीस साल से खिड़की नहीं खोली।","Neeche ek lambi surang thi. Zameen par koyla dhone wali gaariyon ki purani patriyan. Deewaron par kaala paseena, aur hawa mein ek ajeeb boo. Jaise kisi ne chalees saal se khidki nahi kholi.",gap=.8),
 ln("y","saad","دوستو، یہ دیکھو، اصلی کان! رضا، کچھ بولو کیمرے کے لیے۔","Doston, yeh dekho, asli khaan! Raza, kuch bolo camera ke liye."),
 ln("z","raza","سنو بھوت بھائی! رضا آ گیا ہے۔ ہمت ہے تو سامنے آؤ۔","Suno bhoot bhai! Raza aa gaya hai. Himmat hai to saamne aao.",fx="bahar"),
 ln("A","nar","गूँज सुरंग में दूर तक गई... और वापस नहीं आई। जैसे किसी ने रास्ते में उसे पकड़ लिया हो।","Gonj surang mein door tak gayi... aur wapas nahi aayi. Jaise kisi ne raste mein use pakar liya ho.",gap=.8),
 ln("B","nar","और रोशनी के बिल्कुल किनारे, जहाँ टॉर्च का दायरा ख़त्म होता था, एक लंबा, पतला, काला साया खड़ा था। छत को छूता हुआ।","Aur roshni ke bilkul kinare, jahan torch ka daira khatam hota tha, ek lamba, patla, kaala saya khara tha. Chhat ko chhoota hua.",gap=1.9),
 ln("C","raza","وہاں! وہاں کوئی ہے!","Wahan! Wahan koi hai!",gap=.5),
 ln("D","nar","रोशनी पड़ी। वहाँ कोई नहीं था। सिर्फ़ दीवार थी।","Roshni padi. Wahan koi nahi tha. Sirf deewar thi."),
 ln("E","baba","میں نے کہا تھا، روشنی مت ڈالنا۔ اب وہ جانتا ہے تم کہاں ہو۔","Maine kaha tha, roshni mat daalna. Ab woh jaanta hai tum kahan ho."),
 ln("F","rida","وہ کون، بابا؟","Woh kaun, Baba?"),
 ln("G","nar","बाबा ने जवाब नहीं दिया। बस आगे चल पड़ा। और वो रिदा का पहला सवाल था जिसका जवाब इस खान ने कभी नहीं दिया।","Baba ne jawab nahi diya. Bas aage chal pada. Aur woh Rida ka pehla sawal tha jis ka jawab is khaan ne kabhi nahi diya.")]
def JH(L=None):L=L or _L;return L["B"]["t1"]-.6
C4=dict(rida=(-.45,.3),baba=(.45,.4),saad=(-.35,-.45),raza=(.45,-.4))
W4=lambda y:dict(rida=(-.4,y),saad=(.45,y+.9),raza=(-.3,y+1.7),baba=(.35,y-.8))
def shots(L):
    a=lambda i,d=0:L[i]["t0"]+d;e=lambda i,d=0:L[i]["t1"]+d;jh=JH(L)
    inc=lambda **k:{n:stand(C4[n],f,t0=t0,**k.get(n,{})) for n,f,t0 in(("rida",200,1.),("baba",160,2.),("saad",-30,3.),("raza",30,5.))}
    S=[dict(t=(0,a("q",-.2)),act=inc(rida=dict(look=(0,0,6),lookw=.6,expr=FEAR)),set="pinjra",din=False,torch=["rida","baba"],fill=(0,0,6,400),drop=0.,cam=wide(((2.4,-2.6,3.2),(2.2,-2.4,3.0)),((0,0,1.2),(0,0,1.1)),lens=24)),
     dict(t=(a("q",-.2),a("r",-.1)),act=inc(rida=dict(look=(0,0,6),lookw=.8,expr=FEAR)),set="pinjra",din=False,torch=["rida","baba"],fill=(0,0,6,350),drop=0.,cam=dict(on="rida",pos=((.4,-.8,-.4),(.35,-.7,-.38)),to=(0,0,.15),lens=32,f=2.4)),
     dict(t=(a("r",-.1),a("s",-.3)),act=inc(baba=dict(arms=dict(Left=((.15,-.6,-.6),(0,-.75,.2))))),set="pinjra",din=False,torch=["rida","baba"],fill=(0,0,6,300),drop=lambda t,p:p*1.5,cam=dict(on="baba",bone="LeftHand",pos=((.3,-.4,.1),(.28,-.36,.1)),to=(0,0,0),lens=45,f=2.)),
     dict(t=(a("s",-.3),a("t",-.2)),act=inc(rida=dict(look=lambda t,p:(0,0,6) if p<.5 else (.45,.4,1.6),lookw=.7,expr=FEAR)),set="pinjra",din=False,torch=["rida","baba"],fill=lambda t,p:(0,0,6,300*(1-p)**2),drop=lambda t,p:1.5+p*30,cam=wide(((0,0,1.4),(.1,0,1.5)),((0,.05,9),(0,.05,9)),lens=22,f=4)),
     dict(t=(a("t",-.2),a("v",-.3)),act=inc(rida=dict(look=(.45,.4,1.6),lookw=.8,expr=FEAR)),set="pinjra",din=False,torch=["rida","baba"],drop=lambda t,p:31.5+p*6,cam=wide(((-.05,-.7,1.5),(-.05,-.65,1.5)),((0,.35,1.5),(0,.35,1.5)),lens=30,f=2.4)),
     dict(t=(a("v",-.3),a("w",-.2)),act=inc(raza=dict(look=(.45,.4,1.6),lookw=.7)),set="pinjra",din=False,torch=["rida","baba"],drop=lambda t,p:37.5+p*6,cam=dict(on="raza",pos=((-.35,-.85,-.05),(-.32,-.78,-.05)),to=(0,0,-.05),lens=38,f=2.4)),
     dict(t=(a("w",-.2),a("x",-.6)),act=inc(baba=dict(arms=dict(Left=((.25,-.55,-.4),(.1,-.65,.7))),look=(.45,-.4,1.5),lookw=.6)),set="pinjra",din=False,torch=["rida","baba"],drop=lambda t,p:43.5+p*6,cam=dict(on="baba",bone="LeftHand",pos=((.25,-.45,.05),(.22,-.4,.05)),to=(0,0,0),lens=48,f=2.)),
     dict(t=(a("x",-.6),a("y",-.2)),act={**{n:walk(W4(4.5)[n],0,t0=1.+i,speed=.55,travel=.55) for i,n in enumerate(("rida","saad","raza","baba"))}},set="surang",torch=["rida","baba","raza"],cam=wide(((.2,-1.5,1.7),(.2,-1.2,1.7)),((0,6,1.4),(0,6,1.4)),lens=24,f=4)),
     dict(t=(a("y",-.2),a("z",-.2)),act=dict(saad=talk((.45,3.),180,t0=4.,arms=dict(Right=((-.3,-.6,-.2),(.2,-.95,.3))),look=(-.2,4.,1.6),lookw=.6,expr=dict(sm=.7)),raza=stand((-.25,4.2),0,t0=3.,look=(.4,3.,1.6),lookw=.5)),set="surang",torch=["raza"],fill=(.4,2.5,1.4,25),cam=dict(on="saad",pos=((.3,-.9,-.05),(.28,-.8,-.05)),to=(0,0,-.05),lens=38,f=2.4)),
     dict(t=(a("z",-.2),a("A",-.2)),act=dict(raza=talk((-.25,4.2),0,t0=20.,arms=dict(Right=((-.3,-.5,.6),(-.2,-.7,.6))),look=(0,-6,1.7),lookw=.6,expr=dict(sm=.9))),set="surang",torch=[],bat="raza",fill=(.3,3.2,1.2,40),cam=dict(on="raza",pos=((.25,-1.,-.4),(.22,-.9,-.38)),to=(0,0,-.05),lens=30,f=2.8)),
     dict(t=(a("A",-.2),a("B",-1.9)),act={},set="surang",fill=(0,1,1.3,6),cam=wide(((0,2.6,1.35),(0,1.6,1.35)),((0,-12,1.3),(0,-12,1.3)),lens=30,f=5)),
     dict(t=(a("B",-1.9),a("C",-.3)),act=dict(rida=stand((-.3,3.0),0,arms=dict(Right=((-.1,-.97,-.25),(-.03,-1,.05))),noblink=True,expr=dict(fear=1.)),saad=stand((.45,3.6),0,t0=3.,expr=dict(fear=1.)),saya=stand((.2,-1.2),0,clip="137_41",noblink=True)),set="surang",torch=["rida"],tpow=650,neeli=(.2,-2.6,1.7,40),cam=wide(((.05,5.2,1.2),(.05,5.05,1.2)),((.1,-1.2,1.6),(.1,-1.2,1.6)),lens=24,f=5)),
     dict(t=(a("C",-.3),a("D",-.1)),act=dict(raza=stand((-.25,3.6),0,t0=4.,arms=dict(Right=((-.05,-.9,.3),(0,-1,.25))),look=(.2,-1.2,1.8),lookw=.8,expr=dict(fear=1.))),set="surang",torch=["raza"],tpow=800,cam=dict(on="raza",pos=((.35,-.75,0),(.32,-.68,0)),to=(0,0,-.05),lens=40,f=2.2)),
     dict(t=(a("D",-.1),a("E",-.2)),act={},set="surang",fill=(.2,-.2,1.5,180),cam=wide(((.1,2.2,1.6),(.1,1.6,1.6)),((.2,-1.4,1.7),(.2,-1.4,1.7)),lens=40,f=5)),
     dict(t=(a("E",-.2),a("F",-.2)),act=dict(baba=stand((.35,2.8),0,clip="137_32",t0=4.,arms=dict(Left=((.35,-.6,-.5),(-.2,-.9,.1))),look=(-.25,3.6,1.6),lookw=.7,expr=dict(squint=.7)),raza=stand((-.25,3.6),180,t0=4.,look=(.35,2.8,1.6),lookw=.6,expr=dict(fear=.8))),set="surang",torch=["raza"],fill=(.4,2.,1.4,20),cam=wide(((1.25,3.2,1.55),(1.2,3.25,1.55)),((0,3.2,1.55),(0,3.2,1.55)),lens=32,f=2.8)),
     dict(t=(a("F",-.2),a("G",-.2)),act=dict(rida=stand((-.3,3.0),180,look=(.35,2.8,1.6),lookw=.8,expr=FEAR)),set="surang",torch=[],fill=(-.2,2.5,1.2,22),cam=cu("rida",1,d=.8,lens=45)),
     dict(t=(a("G",-.2),DUR+1),act={n:walk((x,2.8+dy),0,t0=2.+i,speed=.5,travel=.5) for i,(n,x,dy) in enumerate((("baba",.3,0),("rida",-.35,1.),("saad",.4,1.8),("raza",-.2,2.6)))},set="surang",torch=["rida","baba","raza"],cam=wide(((0,7.5,1.9),(0,7.2,1.9)),((0,0,1.0),(0,0,1.0)),lens=28,f=5))]
    return S
def build_set(m):
    tunnel(m,"surang");cage(m);base_lights(m)
    import bpy,khaan;e=bpy.data.materials.new("aasmaan");e.use_nodes=True;b=e.node_tree.nodes["Principled BSDF"];b.inputs["Emission Color"].default_value=(.9,.95,1,1);b.inputs["Emission Strength"].default_value=6
    bpy.ops.mesh.primitive_circle_add(vertices=32,radius=1.9,fill_type="NGON",location=(0,0,9.8));c=bpy.context.object;c.name="aasmaan_disk";c.data.materials.append(e);c["set"]="pinjra";c.parent=bpy.data.objects["shaft"];c.matrix_parent_inverse=bpy.data.objects["shaft"].matrix_world.inverted()
_lights=lights
def lights(bpy,R,t,p,s):
    s2=dict(s);f=s.get("fill")
    if callable(f):s2["fill"]=f(t,p)
    _lights(bpy,R,t,p,s2)
    if s.get("set")=="pinjra":
        d=s.get("drop",0.);d=d(t,p) if callable(d) else d;bpy.data.objects["shaft"].location.z=-20+d
def titles(t):return []
def comp(bpy,S):pass
def grade(t,f):return _grade(t,f,dark=False)
def sfx(L):
    jh=JH(L);a=lambda i,d=0:L[i]["t0"]+d
    return [(0,"drone",.07),(0,"wind",.05),(a("r",.6),"clank",.4),(a("s"),"creak",.16),(a("s",.5),"creak",.12),*[(a("x",.5+.9*i),"step",.15) for i in range(10)],*[(a("x",1+2.3*i),"drip",.12) for i in range(5)],(jh,"impact/deep-heartbeat-impact",.6),(jh,"impact/big-cinematic-impact",.3),(a("C",.1),"click/" if 0 else "tik",.3),(a("E",3.),"tik",.35)]
def music(L):return _music(L,DUR,quiet=[(L["A"]["t1"],JH(L)+.4)])
def silence(L):return [(L["A"]["t1"]+.1,L["B"]["t0"]-.1)]
def scares(L):return [(JH(L),.7)]
def fade(t,L):return min(1,t/.6)
