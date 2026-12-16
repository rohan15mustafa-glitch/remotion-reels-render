"""v1215 edit plan — RAW timeline (script order, 8.0s/clip)."""
from v1215_lines import DROPS as _D
AMBER = ["2000","80","1876","1896","100","60","70","25","98","1870","1894","2004","24","280","2018","2019","23","2014","33","94","2023","15","yaad","yaadon","naqsha","chowkidar","officer","jawab","raaz","entorhinal","hippocampus","deja-ville"]
RED = ["ghalat","ghayab","kharabi","daura","daure","mirgi","inteqal","dhoka","jhoota","ghabrahat","behoshi","dementia","ajnabi","darawna","tukka","anjaan"]
CHAPTERS = [(0,"00 · BATH, ENGLAND"),(43.9,"01 · DÉJÀ VU KYA HAI"),(101.4,"02 · DOCTOR Z"),(172.6,"03 · FRANCE 2004"),(247.4,"04 · DEJA-VILLE"),(330.0,"05 · MUSTAQBIL KA IMTIHAN"),(394.2,"06 · PHANSA HUA NAUJAWAN"),(463.2,"07 · KHUD AZMAO"),(534.7,"08 · RAAZ KHULA"),(580.1,"09 · AAKHRI BAAT")]
CHAPTERS = [{"at": a, "name": n} for a, n in CHAPTERS]
def E(a, b, kind, **k): return {"at": a, "dur": round(b - a, 3), "kind": kind, **k}
def ch(a, n, t): return E(a, a + 1.15, "chapter", num=n, title=t)
def side(a, b, img, s, title, sub, *lines, tone="teal", icon="brain"): return E(a, b, "side", img=img, side=s, title=title, sub=sub, lines=list(lines), tone=tone, icon=icon)
def full(a, b, img, title, sub=None, tone="amber", s="R"): return E(a, b, "full", img=img, title=title, sub=sub, tone=tone, side=s)
def slam(a, b, lines, hi, sub, label): return E(a, b, "cnslam", lines=lines, hi=hi, sub=sub, label=label)
def fact(a, b, label, text, hi): return E(a, b, "fact", label=label, text=text, hi=hi)
def echo(a, b, t="YEH PEHLE HO CHUKA HAI"): return E(a, b, "echo", title=t)
def meter(a, b, title, *st): return E(a, b, "meter", title=title, states=[list(x) for x in st])
def num(a, b, v, label, sub, tone="amber"): return E(a, b, "counter", value=v, label=label, sub=sub, tone=tone, side="R")
def q(a, b, by): return E(a, b, "quote", by=by)
EVENTS = [
 E(0.1,1.35,"date",text="SAAL 2000"), full(1.44,2.9,"bath","Bath","England"),
 E(3.04,7.9,"face",img="en_face",title="80 saal ke engineer",sub="Retired · Bath, England",side="R"),
 full(8.32,12.3,"en_clinic","Pehle hi ja chuka hoon","Memory clinic? Saaf inkaar"),
 slam(14.15,16.95,["ZINDAGI MEIN KABHI","GAYE HI NAHI"],"kabhi nahi","MEMORY CLINIC","BATH · 2000"),
 E(17.28,23.85,"stageC",img="en_face",side="L",title="Kahan mile, kab mile",sub="Sab tafseel se bataya"),
 fact(24.16,26.2,"SACH","Yeh sab","GHALAT THA"), echo(29.7,33.3),
 full(34.34,35.5,"brain","Dimagh ki kharabi?",tone="red"), full(35.55,36.8,"deja","Pichla janam?",tone="teal",s="L"), full(36.87,38.4,"crystal","Mustaqbil?"),
 q(40.32,43.5,"AAJ KA JAWAB"),
 ch(43.97,"01","Déjà vu kya hai"), E(46.31,49.0,"glossary",img="deja",title="Déjà vu",sub="French: pehle se dekha hua",side="L"),
 side(49.19,54.4,"boirac","R","Émile Boirac","FRANCE · 1876","Philosophy teacher","Magazine mein khat"),
 full(56.03,58.9,"paris","Pehli baar dekha...",tone="teal",s="L"), echo(59.3,61.25,"ISE TO DEKH CHUKA HOON"),
 E(61.76,64.7,"date",text="1896 · FRANCE · DR. ARNAUD"), fact(64.83,68.5,"1896","Naam rakha gaya:","DÉJÀ VU"),
 num(72.48,75.9,70,"FISAD TAK","har 100 mein se 60 se 70 log"),
 side(76.16,81.1,"lecture","L","25 saal, ek sawal","RUSSIA · MEDICAL UNIVERSITY","Medical students se","Kya déjà vu hua hai?"),
 num(81.35,85.3,98,"FISAD SE ZYADA","haan, hamare saath hua hai","teal"),
 slam(85.6,88.0,["SCIENCE KE LIYE","DARAWNA KHWAB"],"darawna","KAISE PAKDEIN?","DÉJÀ VU"),
 full(90.18,91.9,"clock","Chand second","Aur ghayab",tone="red",s="L"), fact(92.0,93.95,"SABOOT","Nishan, saboot:","KUCH NAHI"),
 q(94.15,97.85,"SAWAL"), E(98.24,101.3,"face",img="dz_face",title="Doctor Z",sub="Doctor bhi, mareez bhi",side="R"),
 ch(101.41,"02","Doctor Z"), side(102.7,108.1,"jackson","R","John Hughlings Jackson","LONDON · 1870 KI DAHAI","Mashhoor neurologist","Ek khaas mareez aaya"),
 full(108.35,112.9,"dz_notes","Doctor Z","Asal naam: chhupa diya gaya",s="L"),
 E(113.31,117.7,"glossary",img="eeg",title="Mirgi · Epilepsy",sub="Lekin daure khamosh thay",side="L"),
 side(120.42,127.95,"dz_face","L","Khamosh daure","KOI PURANI YAAD?","Yaad wapas aane ka ehsaas","Magar yaad kya thi? Pata nahi",tone="amber",icon="question"),
 E(128.16,129.5,"freeze",title="HAD HO GAYI"), full(129.89,134.0,"dz_exam","Muaina... aur daura","Doctor Z khud mareez",tone="red"),
 slam(134.37,137.15,["HOSH AAYA","MAREEZ GHAYAB"],"ghayab","LONDON","DOCTOR Z"),
 side(137.6,142.3,"pneumonia","R","Namoniya","DIAGNOSIS LIKHI JA CHUKI THI","Muaina: ho chuka","Yaad: kuch nahi",tone="red",icon="warn"),
 fact(145.63,147.95,"CHECK","Diagnosis:","BILKUL SAHI"), E(148.16,151.9,"date",text="1894 · DIMAGH KA MUAINA"),
 side(152.1,157.4,"temporal","L","Temporal lobe","KAAN KE QAREEB","Gehrai mein","Chhota sa kharab hissa",tone="red"),
 echo(160.23,163.2,"ZINDAGI REPEAT HO RAHI HAI"), q(167.23,172.1,"ASAL SAWAL"),
 ch(172.61,"03","France · 2004"), num(177.35,179.5,24,"MAREEZ","mirgi · hospital, France","red"),
 side(179.59,184.5,"eeg","L","Daure kahan se?","SURGERY SE PEHLE","Dimagh ka kaun sa kona?",icon="question"),
 side(184.74,192.5,"ieeg","R","Bareek taarein","DIMAGH KE ANDAR","Halki si bijli","Mareez batata hai: kya laga?",tone="amber"),
 E(192.77,196.75,"ledger",label="BIJLI DI GAYI",value=280,**{"from":0},hi="BAAR",sub="24 mareez · France 2004"),
 echo(197.06,199.95), full(200.16,204.0,"brain","Halka sa current","Naya lamha purana ban gaya",s="L"),
 side(204.48,209.1,"entorhinal","L","Entorhinal cortex","SAB SE ZYADA DÉJÀ VU YAHAN","Naam mushkil","Kaam aasaan"),
 full(211.39,213.3,"gd_alone","Chowkidar","Entorhinal cortex"), full(213.35,218.2,"vaultmem","Hippocampus","Yaadon ka bada godaam",tone="teal",s="L"),
 meter(223.07,229.6,"CHOWKIDAR KI REPORT",(223.07,1,1),(227.78,0,0)),
 full(229.76,233.6,"gd_stranger","Ajnabi ko salaam?","Chowkidar ki ghalti",tone="red"),
 meter(234.05,238.25,"DÉJÀ VU",(234.05,1,1),(236.29,1,0)),
 slam(240.07,241.6,["PEHCHAN MAUJOOD","YAAD GHAYAB"],"pehchan yaad","BAS, YEHI DÉJÀ VU HAI","CHOWKIDAR"), q(242.66,247.15,"AAP"),
 ch(247.43,"04","Deja-ville"), side(249.54,255.5,"brain","R","Anne Cleary","COLORADO STATE UNIVERSITY · USA","Psychologist","Déjà vu ko lab mein qaid karo"),
 full(256.03,261.55,"vrtown","Deja-ville","The Sims se bana virtual gaon",tone="teal"),
 side(261.63,266.5,"vr","L","Virtual reality","HEADSET PEHNO","Gaon mein ghoomo","Jagahein dekho",icon="eye"),
 fact(269.25,270.95,"CHAAL","Nayi jagahon mein","KUCH CHHUPA THA"),
 E(272.03,283.0,"blueprint",imgs=["garden","junkyard"],lines=["BAGH","KABAADKHANA"],cellsAt=[273.41,277.38],title="EK HI NAQSHA"),
 meter(284.26,290.2,"DÉJÀ VU SAB SE ZYADA",(284.26,1,1),(285.6,1,0)),
 full(296.0,300.4,"roomA","Dost ka ghar","Sofa · khirki · lamp",s="L"), echo(300.74,302.4,"MAIN YAHAN AA CHUKA HOON"),
 E(304.58,311.6,"blueprint",imgs=["roomA","roomB"],lines=["DOST KA GHAR · AAJ","KHALA KA GHAR · 10 SAAL PEHLE"],cellsAt=[305.6,307.52],title="EK HI NAQSHA"),
 fact(315.43,317.55,"RUKO","Sab se ajeeb hissa","ABHI BAAQI HAI"),
 full(322.75,326.4,"crystal","Agla second pata hai?"), q(326.72,329.65,"SAWAL"),
 ch(330.08,"05","2018 ka imtihan"), side(331.4,336.45,"road","R","Virtual raaste","ANNE CLEARY · 2018","Naye raaste","Naqsha purana wala",tone="amber",icon="eye"),
 E(341.31,352.0,"fork",img="road",title="AGLA MOR?",cellsAt=[344.03,351.43]),
 num(353.67,356.4,50,"FISAD","sikka uchhalne ke barabar","red"), full(356.51,360.0,"coin","Sirf tukka","Mustaqbil nahi",tone="red"),
 q(361.47,365.25,"AAP"), E(371.78,372.6,"freeze",title="DHOKA"),
 side(377.92,383.1,"cricket","L","Maine to kaha tha!","MATCH KHATAM HONE KE BAAD","Pehle: khamosh","Baad mein: mujhe pata tha",tone="amber",icon="eye"),
 E(384.23,388.35,"cnsplit",imgs=["crystal","coin"],vals=["0%","50/50"],tags=["DAAWA","SACH"],lines=["mustaqbil ki khirki","yaqeen ka jhoota ehsaas"],label="DÉJÀ VU"),
 full(390.31,393.6,"ym_loop","Kabhi band hi na ho?",tone="red"),
 ch(394.21,"06","Phansa hua naujawan"), E(396.48,399.8,"face",img="ym_face",title="23 saal ka naujawan",sub="Britain · asal case",side="R"),
 full(400.1,404.1,"library","University ke din","Aur déjà vu shuru",tone="teal",s="L"), echo(404.42,407.1,"KABHI KABHI... PHIR HAR WAQT"),
 full(407.49,411.9,"ym_tv","Sab dekha hua","TV · Radio"), full(412.26,413.9,"newspaper","Parha hua","Akhbar",s="L"),
 side(416.0,418.9,"clock","L","Waqt ka chakkar","PHANS GAYA","Har lamha: repeat",tone="red",icon="warn"),
 side(419.27,427.4,"mri","R","Report: normal","MRI · EEG","Zakham: nahi","Mirgi: nahi","Yaad-dasht: theek"),
 E(428.83,432.0,"date",text="2014 · CASE REPORT"), E(433.06,433.85,"freeze",title="GHABRAHAT"),
 side(433.95,436.85,"anxiety","L","Shadeed anxiety","PEHLE SE","Ghabrahat ka shikar",tone="red",icon="warn"),
 E(437.22,443.0,"loop",lines=["DÉJÀ VU","GHABRAHAT"],title="CHAKKAR"), fact(443.33,448.0,"DHYAN","Ek case se baat","SABIT NAHI HOTI"),
 fact(450.21,452.7,"NORMAL","Kabhi kabhar:","BILKUL THEEK"),
 side(452.96,462.4,"doctor","R","Doctor ke paas jao","AGAR BAAR BAAR HO","Behoshi","Kuch der gum ho jaana","Jinn ya jaadu nahi",tone="red",icon="warn"),
 ch(463.23,"07","Khud azmao"), q(468.16,471.95,"AAJ HI, GHAR BAITHE"),
 E(472.96,480.55,"cd",label="LIKHNE KA TAJURBA",title="DARWAZA",speed=9.2,imgs=["writing","student","brain"],cellsAt=[474.2,475.6,477.25],**{"from":0}),
 num(480.99,487.3,70,"FISAD STUDENTS","ajeeb laga, is liye ruk gaye","red"),
 E(488.0,492.75,"glossary",title="Jamais vu",sub="Kabhi nahi dekha: jaani cheez, achanak anjaan",side="L"),
 E(492.93,499.25,"side",side="R",title="Ig Nobel Prize",sub="2023",lines=["Pehle hansata hai","Phir sochne par majboor"],tone="amber",icon="light"),
 meter(500.51,506.4,"DO ALAG CHEEZEIN",(500.51,1,1),(504.32,1,0)), slam(506.56,508.2,["AB AATA HAI","ASLI RAAZ"],"raaz","KAHANI ULAT JAYEGI","DÉJÀ VU"),
 side(512.03,519.2,"dementia","L","Budhape mein zyada?","MANTIQ YEHI KEHTI HAI","Umar ke saath yaad-dasht kamzor","To déjà vu zyada... theek?",tone="amber",icon="question"),
 E(521.0,533.4,"agecurve",title="DÉJÀ VU AUR UMAR",cellsAt=[522.5,528.29]),
 ch(534.6,"08","Raaz khula"), side(536.23,541.65,"mriscan","R","Akira O'Connor","RESEARCHER · SCOTLAND","Lab mein déjà vu jaisi haalat","Dimagh ka scan"),
 side(541.92,546.6,"frontal","L","Dimagh ka agla hissa","YEH BHI SHAMIL NIKLA","Takrao pakadta hai",tone="amber"),
 slam(549.03,552.4,["GHALTI NAHI","GHALTI PAKDI GAYI"],"nahi pakdi","ZABARDAST KHAYAL","RAAZ"),
 full(552.61,554.3,"gd_stranger","Ghalat salaam",tone="red",s="L"), full(554.4,558.4,"of_stop","Ruko!","Hum yahan kabhi nahi aaye",tone="teal"),
 E(558.69,562.0,"face",img="en_face",title="Yaad hain?",sub="Bath wale buzurg",side="R"),
 full(565.67,569.35,"gd_alone","Officer khamosh","Dementia",tone="red",s="L"),
 side(569.83,573.3,"gd_gate","R","Rokne wala koi nahi","CHOWKIDAR AKELA","Ghalat salaam jaari",tone="red",icon="warn"),
 fact(573.6,575.5,"FARQ","Shak nahi,","YAQEEN THA"),
 E(576.1,579.6,"cnsplit",imgs=["deja","en_face"],vals=["CHAUNKE","NAHI"],tags=["AAP","WO"],lines=["officer jaag raha hai","officer khamosh hai"],label="YEHI FARQ HAI"),
 echo(582.85,584.0), E(587.01,590.3,"float",img="mriscan",title="Hisaab check",sub="Dimagh kharab nahi",side="R"),
]
SILENCE_HITS = []
END_AT = 592.0
DROPS = _D + [(142.36, 144.2)]
MUSIC = [(0,44,"mystery-echoes.mp3",.08),(43.5,58,"documentary-discover.mp3",.075),(101,72,"dark-vampires-in-the-city.mp3",.065),(172.3,75.5,"tech-cyberpunk-city-2.mp3",.06),(247.2,83,"curiosity-staring-at-night-sky.mp3",.08),(330,64.5,"mystery-fragments-of-bangkok.mp3",.08),(394,69.5,"horror-piano.mp3",.07),(463,72,"documentary-discover.mp3",.075),(534.5,46,"dark-unforgiven.mp3",.065),(580,99999,"dreamy-feedback-dreams.mp3",.09)]
MUSIC = [{"at": a, "dur": d, "file": f, "vol": v} for a, d, f, v in MUSIC]
def I(at, key, text, **k): return {"at": at, "key": key, "text": text, "vs": min(at, 560.0), **k}
INSERTS = [
 I(368.0,"vo1","To 2019 mein Cleary ka ek aur tajurba saamne aaya.",kind="full",img="vr",title="2019: naya tajurba",tone="teal"),
 I(368.0,"vo2","Is baar mor bilkul random rakha gaya, yani koi pehle se jaan hi nahi sakta tha. Phir bhi, mor dekhne ke baad,",kind="full",img="road",title="Random mor",sub="Koi jaan hi nahi sakta",tone="amber"),
 I(472.4,"vo3","Ek kaghaz lo. Ek aam sa lafz chuno. Jaise, darwaza.",kind="satiate",n0=1,n1=4),
 I(472.4,"vo4","Aur ise likhte jao. Baar baar. Bina ruke.",kind="satiate",n0=4,n1=33),
 I(472.4,"vo5","Researchers ne yehi kaam 94 students se karwaya.",kind="full",img="student",title="94 students",sub="Yehi tajurba",tone="teal"),
 I(592.0,"vo6","Kyunke déjà vu dimagh ki ghalti nahi. Yeh us ghalti ke pakde jaane ki awaaz hai.",kind="full",img="of_stop",title="Ghalti pakdi gayi",tone="amber"),
 I(592.0,"vo7","Aapko aakhri baar déjà vu kab aur kahan hua tha? Comment mein zaroor batana.",kind="full",img="deja",title="Aapko kab hua?",sub="Comment mein batao",tone="teal"),
 I(592.0,"vo8","Video achi lagi ho to like karo, aur channel ko subscribe kar lo. Apna khayal rakhna.",kind="full",img="bath",title="Apna khayal rakhna",sub="Like · Subscribe",tone="red"),
]
BG = {"side","full","stageC","chapter","freeze","cnslam","cnsplit","cd","blueprint","satiate","agecurve","loop","fork"}
if __name__ == "__main__":
    import os
    ev = sorted(EVENTS, key=lambda e: e["at"])
    for a, b in zip(ev, ev[1:]):
        if a["at"] + a["dur"] > b["at"] + .001: print("OVERLAP", a["kind"], a["at"], a["dur"], b["kind"], b["at"])
    for e in ev + INSERTS:
        for i in [e.get("img")] + e.get("imgs", []):
            if i and not os.path.exists(f"public/v1215img/{i}.jpg"): print("NO IMG", i)
    bgt = sum(e["dur"] for e in ev if e["kind"] in BG); print(len(ev), "events; bg share", round(bgt / 512, 2))
