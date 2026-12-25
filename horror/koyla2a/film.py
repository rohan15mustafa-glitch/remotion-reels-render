"""KOYLA KHAAN P1 - hissa 2a, 1 minute (script 1:04 se, Baba Ilyas tak): sunsaan sarak, jeep, gate, Baba Ilyas."""
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","_3d"))
from koyla import *
_L,DUR=load(os.path.dirname(os.path.abspath(__file__)));DUR=DUR or 62.
MODELS=[];TEXTURES=["rock_wall_08","dark_rock","worn_planks","rusty_metal_02","worn_asphalt","aerial_grass_rock","brown_leather"];HDRIS=["cloudy_cliffside_road"]
CAST={k:CAST[k] for k in("rida","saad","raza","baba")}
def ln(i,who,tts,ro,gap=.35,**k):return dict(id=i,who=who,at=.4 if i=="a" else None,gap=gap,tts=tts,ro=ro,**k)
LINES=[ln("a","nar","रिदा हिम्मत वाली थी, और सबसे ज़्यादा सवाल वही पूछती थी। मगर उस दिन किसी ने उसका एक सवाल नहीं सुना: खान की तरफ़ जाने वाली सड़क पर कोई गाड़ी, कोई इंसान, कोई परिंदा क्यों नहीं था?","Rida himmat wali thi, aur sab se zyada sawal wohi poochti thi. Magar us din kisi ne us ka ek sawal nahi suna: khaan ki taraf jaane wali sarak par koi gaari, koi insaan, koi parinda kyun nahi tha?"),
 ln("b","saad","رِدا، تم ہر چیز کو اتنا سنجیدہ کیوں لیتی ہو؟ کبھی کبھی بس مزا بھی کر لیا کرو۔","Rida, tum har cheez ko itna sanjeeda kyun leti ho? Kabhi kabhi bas maza bhi kar liya karo."),
 ln("c","rida","مزا میں کر لوں گی، سعد۔ تم بس واپسی کا راستہ یاد رکھنا۔ مجھے یہ جگہ اچھی نہیں لگ رہی۔","Maza main kar loongi, Saad. Tum bas wapsi ka raasta yaad rakhna. Mujhe yeh jagah achhi nahi lag rahi."),
 ln("d","nar","गेट पर ज़ंग लगा एक बोर्ड था। खान नंबर चार। बंद: उन्नीस सौ छियासी।","Gate par zang laga ek board tha. Khaan Number Chaar. Band: unees sau chhiyasi.",gap=.8),
 ln("e","raza","لو جی، دروازہ بھی ہمارا انتظار کر رہا ہے۔","Lo ji, darwaza bhi hamara intezar kar raha hai."),
 ln("f","nar","ताले के अंदर से किसी ने जवाब दिया। टिक। टिक। टिक। जैसे धात पर धात की उंगली मारी जा रही हो।","Taale ke andar se kisi ne jawab diya. Tik. Tik. Tik. Jaise dhaat par dhaat ki ungli maari ja rahi ho."),
 ln("g","nar","और एक ठंडा, सख़्त हाथ साद के कंधे पर आ गिरा।","Aur ek thanda, sakht haath Saad ke kandhe par aa gira.",gap=1.9),
 ln("h","baba","یہاں کیا لینے آئے ہو، بچو؟","Yahan kya lene aaye ho, bacho?",gap=1.0),
 ln("i","nar","वो खान का पुराना चौकीदार था। बाबा इलियास। उसका बायाँ हाथ गोश्त का नहीं था, धात का था। हर दफ़ा उंगली मुड़ती तो एक आवाज़ आती। टिक।","Woh khaan ka purana chowkidar tha. Baba Ilyas. Us ka baayan haath gosht ka nahi tha, dhaat ka tha. Har dafa ungli mudti to ek awaz aati. Tik.")]
def JH(L=None):L=L or _L;return L["g"]["t1"]+.2
G3=dict(rida=(-.75,1.9),saad=(0,1.7),raza=(.75,1.95))
def shots(L):
    a=lambda i,d=0:L[i]["t0"]+d;e=lambda i,d=0:L[i]["t1"]+d;jh=JH(L);face_g=180
    S=[dict(t=(0,a("b",-.2)),act=dict(saad=sit("d",arms=WHEEL),rida=sit("a",look=(3,-1,1.3),lookw=.5),raza=sit("p")),set="jeep",road0=0,cam=wide(((5,9,7),(4,7,6.5)),((0,-2,.8),(0,-3,.8)),lens=28)),
     dict(t=(a("b",-.2),a("c",-.15)),act=dict(saad=sit("d",arms=dict(Right=WHEEL["Right"]),look=(.42,.05,1.35),lookw=.8,expr=dict(sm=.6)),rida=sit("a",look=(3,-1,1.3),lookw=.5),raza=sit("p")),set="jeep",road0=0,cam=wide(((0,-1.05,1.45),(0,-1.0,1.45)),((0,.05,1.3),(0,.05,1.3)),lens=24,f=2.8,shake=1.5)),
     dict(t=(a("c",-.15),a("d",-.4)),act=dict(rida=sit("a",look=lambda t,p:(-.42,.05,1.35) if p<.4 else (3,-1,1.3),lookw=.7),saad=sit("d",arms=WHEEL),raza=sit("p")),set="jeep",road0=0,cam=wide(((1.35,-.75,1.4),(1.3,-.7,1.4)),((.42,.05,1.38),(.42,.05,1.38)),lens=38,f=2.4,shake=1.5)),
     dict(t=(a("d",-.4),a("e",-.2)),act=dict(rida=stand(G3["rida"],face_g,look=(2.5,3.6,1.7),lookw=.7,expr=FEAR),saad=stand(G3["saad"],face_g,t0=3.,look=(2.5,3.6,1.7),lookw=.6),raza=stand(G3["raza"],face_g,t0=5.,look=(2.5,3.6,1.7),lookw=.6)),set="gate",cam=wide(((-2.6,-1.4,1.6),(-2.4,-1.0,1.6)),((1.2,3.4,1.6),(1.4,3.4,1.6)),lens=28)),
     dict(t=(a("e",-.2),a("f",-.1)),act=dict(raza=stand((0,3.3),face_g,arms=dict(Right=((-.2,-.8,.2),(0,-.95,.2))),look=(0,3.95,1.2),lookw=.6,expr=dict(sm=.8)),rida=stand(G3["rida"],face_g),saad=stand(G3["saad"],face_g)),set="gate",bat="raza",cam=wide(((1.4,2.6,1.35),(1.35,2.7,1.35)),((0,3.5,1.45),(0,3.5,1.45)),lens=35,f=2.8)),
     dict(t=(a("f",-.1),a("g",-1.9)),act={},set="gate",cam=wide(((0,1.8,1.35),(0,3.2,1.3)),((0,8,1.2),(0,8,1.2)),lens=30,f=4)),
     dict(t=(a("g",-1.9),jh),act=dict(saad=stand((0,3.1),face_g,t0=4.,lean=lambda t,p:12*p,look=(0,4.5,1.4),lookw=.6,expr=FEAR),baba=stand((.15,2.55),face_g,clip="137_32",t0=2.,arms=lambda t,p:dict(Left=((.15,-.85,-.2),(.05,-1,.1))) if t>a("g",.9) else {},look=(0,3.2,1.6),lookw=.5)),set="gate",cam=dict(on="saad",pos=((.5,-.75,-.02),(.45,-.62,-.02)),to=(.05,0,-.05),lens=40,f=2.2)),
     dict(t=(jh,a("i",-.2)),act=dict(baba=stand((.15,2.55),face_g,clip="137_32",t0=2.,look=(0,3.,1.6),lookw=.6,expr=dict(squint=.6)),saad=stand((0,3.1),0,t0=4.,look=(.15,2.5,1.7),lookw=.8,expr=dict(fear=1.))),set="gate",cam=dict(on="baba",pos=((.35,-1.25,-.55),(.3,-1.1,-.5)),to=(0,0,-.05),lens=30,f=2.8)),
     dict(t=(a("i",-.2),DUR+1),act=dict(baba=stand((.15,2.55),face_g,clip="137_32",t0=4.,arms=dict(Left=((.3,-.6,-.45),(.1,-.75,.6))),look=lambda t,p:(.4,1.9,1.4),lookw=.6)),set="gate",cam=dict(on="baba",bone="LeftHand",pos=((.25,-.45,.08),(.22,-.4,.08)),to=(0,0,0),lens=50,f=2.))]
    return S
def build_set(m):jeep_road(m);gate(m);base_lights(m)
def titles(t):return []
def comp(bpy,S):pass
def grade(t,f):return globals()["_grade"](t,f)
from koyla import grade as _grade
def sfx(L):
    jh=JH(L);a=lambda i,d=0:L[i]["t0"]+d
    return [(0,"wind",.08,-.1),(0,"drone",.05),(a("d"),"creak",.14,-.3),*[(a("f",1.4+.55*i),"tik",.35,.1) for i in range(3)],(jh-.05,"clank",.3),(jh,"impact/hard-horror-hit",.5),(jh+.05,"scream",.12),(a("i",9.),"tik",.4)]
def music(L):return globals()["_music"](L,DUR,quiet=[(L["f"]["t1"],JH(L)+.3)])
from koyla import music as _music
def silence(L):return [(L["f"]["t1"]+.1,L["g"]["t0"]-.1),(JH(L)-.3,JH(L)-.02)]
def scares(L):return [(JH(L),.8)]
def fade(t,L):return min(1,t/.6)
