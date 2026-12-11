# v1211 edit plan — RAW timeline (seconds). v1211_plan.py isay cut timeline par le jata hai.
# kinds: side (Layout A) · full (Layout D + bubble) · stageC (Layout C, speaker window asli bg ke saath)
#        chapter · freeze · fact · float · counter · glossary · quote · date · location · minimap · source · dip · flash · end

AMBER = ["karachi", "akram", "bilal", "sooraj", "rehri", "mandi", "orbit", "gravity", "roshni", "jupiter", "minute", "second",
         "mohlat", "2017", "mit", "cronin", "hafte", "mahine", "sitare", "earth", "zameen", "chaand", "samandar", "barf", "oxygen",
         "plants", "volcano", "geothermal", "kilometer", "degree", "minus", "celsius", "solar", "aata", "nasa"]
RED = ["kharab", "aankhein", "garmi", "ghayab", "andhera", "darawni", "bhooke", "toofan", "jamne", "maut", "khatam", "thand",
       "khatra", "lohe"]

CHAPTERS = [
    {"at": 0, "name": "01 · MANDI"},
    {"at": 64.1, "name": "02 · 8 MINUTE"},
    {"at": 125.03, "name": "03 · ANDHERA"},
    {"at": 182.98, "name": "04 · PEHLI RAAT"},
    {"at": 225.31, "name": "05 · TOOFAN"},
    {"at": 313.22, "name": "06 · BHOOK"},
    {"at": 353.89, "name": "07 · DOOSRA HAFTA"},
    {"at": 391.04, "name": "08 · EK MAHINA"},
    {"at": 493.47, "name": "09 · EK SAAL"},
    {"at": 517.0, "name": "10 · ZINDAGI"},
]

EVENTS = [
    # ---------- 01 MANDI ----------
    {"at": 0.1, "dur": 2.2, "kind": "date", "text": "DOPAHAR · 12:04 PM"},
    {"at": 2.31, "dur": 1.35, "kind": "freeze", "title": "KARACHI"},
    {"at": 2.5, "dur": 1.2, "kind": "location", "text": "KARACHI, PAKISTAN"},
    {"at": 3.7, "dur": 4.6, "kind": "minimap", "place": "KARACHI"},
    {"at": 8.51, "dur": 2.5, "img": "mandi", "kind": "side", "side": "R", "title": "Akram bhai ki rehri", "sub": "SABZI MANDI · KARACHI",
     "lines": ["Tamatar tol rahe hain", "Garmi, paseena, shor"], "icon": "thermo", "tone": "amber"},
    {"at": 11.2, "dur": 4.4, "kind": "counter", "value": 8, "label": "SAAL", "sub": "Bilal ki umar", "side": "L", "tone": "amber"},
    {"at": 11.4, "dur": 4.3, "kind": "float", "title": "Bilal", "sub": "Akram bhai ka beta", "icon": "eye", "tone": "teal", "side": "R"},
    {"at": 16.74, "dur": 3.7, "kind": "stageC", "icon": "sun", "side": "L", "title": "Baar baar sooraj ki taraf"},
    {"at": 20.45, "dur": 0.32, "kind": "dip"},
    {"at": 20.77, "dur": 3.0, "kind": "quote", "by": "AKRAM BHAI"},
    {"at": 24.23, "dur": 7.6, "kind": "full", "title": "1 hafta baad", "sub": "Sooraj se nahi, insaanon se chhupana", "icon": "clock", "tone": "amber"},
    {"at": 33.06, "dur": 6.3, "kind": "full", "title": "1 mahina baad", "sub": "Darwaze par lohe ki rod", "icon": "warn", "tone": "red", "side": "L"},
    {"at": 39.78, "dur": 2.4, "kind": "fact", "label": "SHURU", "text": "Sab kuch sirf", "hi": "1 SECOND MEIN"},
    {"at": 43.33, "dur": 0.1, "kind": "flash"},
    {"at": 43.33, "dur": 1.4, "kind": "freeze", "title": "GHAYAB"},
    {"at": 44.77, "dur": 7.6, "img": "karachi", "kind": "side", "side": "R", "title": "Kisi ko pata nahi", "sub": "12:04 PM · MANDI",
     "lines": ["Koi dhamaka nahi", "Zameen nahi hilti", "Dhoop waise hi par rahi hai"], "icon": "question", "tone": "teal"},
    {"at": 56.67, "dur": 5.0, "kind": "side", "side": "L", "title": "Ek ek qadam", "sub": "TIMELINE",
     "lines": ["Pehle 8 minute", "Pehli raat", "Pehla hafta", "Pehla mahina"], "icon": "clock", "tone": "amber"},

    # ---------- 02 8 MINUTE ----------
    {"at": 63.7, "dur": 1.5, "kind": "chapter", "num": "02", "title": "8 minute"},
    {"at": 67.84, "dur": 4.3, "img": "light", "kind": "stageC", "icon": "sun", "side": "R", "title": "8 min 20 sec", "sub": "Sooraj se zameen tak roshni ka safar"},
    {"at": 72.8, "dur": 5.0, "kind": "fact", "text": "Abhi wali dhoop =", "hi": "8 MINUTE PURANI"},
    {"at": 78.85, "dur": 3.9, "img": "sun", "kind": "full", "title": "Aakhri dhoop", "sub": "abhi raste mein hai", "icon": "light", "tone": "amber"},
    {"at": 84.96, "dur": 6.3, "img": "orbit", "kind": "side", "side": "R", "title": "Orbit", "sub": "ZAMEEN KI RASSI",
     "lines": ["Sooraj ki gravity zameen ko baandhe rakhti hai", "Kya yeh rassi foran toot jayegi?"], "icon": "globe", "tone": "teal"},
    {"at": 91.36, "dur": 5.8, "kind": "float", "img": "einstein", "title": "Einstein", "sub": "gravity ki khabar roshni se tez nahi", "icon": "brain", "tone": "teal", "side": "R"},
    {"at": 97.3, "dur": 6.9, "img": "gravwave", "kind": "full", "title": "2017", "sub": "Do mare hue sitare takraye", "icon": "globe", "tone": "amber"},
    {"at": 98.3, "dur": 4.5, "kind": "source", "text": "GW170817 · LIGO / Virgo, 2017"},
    {"at": 104.64, "dur": 5.0, "kind": "counter", "value": 2, "label": "SECOND SE KAM", "sub": "roshni aur gravity lehar ka farq", "side": "L", "tone": "teal"},
    {"at": 109.83, "dur": 4.6, "kind": "fact", "text": "Gravity ki speed =", "hi": "Roshni ki speed"},
    {"at": 118.4, "dur": 4.2, "kind": "glossary", "title": "Timothy Cronin", "sub": "Scientist, MIT", "side": "R"},
    {"at": 122.75, "dur": 1.95, "kind": "full", "title": "8 minute ki mohlat", "icon": "clock", "tone": "amber"},

    # ---------- 03 ANDHERA ----------
    {"at": 125.03, "dur": 1.5, "kind": "date", "text": "12:12 PM"},
    {"at": 126.9, "dur": 0.6, "kind": "dip"},
    {"at": 127.52, "dur": 1.6, "kind": "chapter", "num": "03", "title": "Andhera"},
    {"at": 133.51, "dur": 3.0, "kind": "float", "title": "Bilal", "sub": "abbu ki taang se chipak gaya", "icon": "eye", "tone": "teal", "side": "R"},
    {"at": 140.99, "dur": 3.7, "kind": "quote", "by": "AKRAM BHAI KI ZINDAGI KA PEHLA LAMHA"},
    {"at": 147.78, "dur": 6.2, "img": "earth", "kind": "side", "side": "R", "title": "Patthar aur rassi", "sub": "ORBIT TOOTA",
     "lines": ["Rassi chhodo to patthar seedha nikal jata hai", "Zameen bhi yahi karti hai"], "icon": "globe", "tone": "teal"},
    {"at": 154.47, "dur": 3.8, "kind": "counter", "value": 30, "label": "KM / SECOND", "sub": "zameen ki raftar", "side": "R", "tone": "amber"},
    {"at": 161.03, "dur": 4.5, "kind": "fact", "text": "Jhatka nahi lagta:", "hi": "speed pehle se wahi"},
    {"at": 169.35, "dur": 7.6, "img": "starsky", "kind": "full", "title": "Jupiter", "sub": "Aasmaan ka aakhri chamakta nukta", "icon": "globe", "tone": "amber", "side": "L"},
    {"at": 172.9, "dur": 4.0, "kind": "float", "img": "jupiter", "title": "Jupiter", "sub": "aakhri dhoop ko 1 ghante se zyada", "tone": "amber", "side": "R"},
    {"at": 177.57, "dur": 4.9, "img": "stars", "kind": "side", "side": "L", "title": "Dopahar mein sitare", "sub": "KARACHI KA AASMAAN",
     "lines": ["Itne sitare Bilal ne kabhi nahi dekhe"], "icon": "light", "tone": "teal"},

    # ---------- 04 PEHLI RAAT ----------
    {"at": 182.6, "dur": 1.5, "kind": "chapter", "num": "04", "title": "Pehli raat"},
    {"at": 186.95, "dur": 2.6, "img": "solar", "kind": "float", "title": "Solar panel", "sub": "ab sirf lohe ka tukda", "icon": "warn", "tone": "red", "side": "R"},
    {"at": 191.2, "dur": 5.6, "img": "lightpol", "kind": "side", "side": "R", "title": "Aadhi duniya", "sub": "JAHAN RAAT THI",
     "lines": ["Log so rahe the", "Subah kabhi nahi aayegi"], "icon": "globe", "tone": "red"},
    {"at": 199.46, "dur": 3.4, "kind": "counter", "value": 10, "label": "KILO AATA", "sub": "teen log", "side": "R", "tone": "amber"},
    {"at": 206.56, "dur": 5.0, "kind": "float", "title": "Garam chai ka cup", "sub": "dheere dheere thandi, magar zaroor", "icon": "thermo", "tone": "amber", "side": "R"},
    {"at": 214.79, "dur": 2.7, "kind": "glossary", "title": "Michael Summers", "sub": "Professor, America", "side": "R"},
    {"at": 217.51, "dur": 3.2, "kind": "counter", "value": 20, "label": "DEGREE / DIN", "sub": "garmi kam hogi", "side": "L", "tone": "red"},
    {"at": 220.77, "dur": 4.2, "img": "frost", "kind": "side", "side": "R", "title": "Karachi jamne lagega", "sub": "2-3 DIN MEIN",
     "lines": ["Jahan log garmi se tang aate the"], "icon": "thermo", "tone": "red"},

    # ---------- 05 TOOFAN ----------
    {"at": 225.31, "dur": 1.6, "kind": "date", "text": "TEESRA DIN"},
    {"at": 226.27, "dur": 4.8, "img": "blizzard", "kind": "full", "title": "Toofan", "sub": "Garmi ka farq = tez hawa", "icon": "warn", "tone": "red"},
    {"at": 231.14, "dur": 8.4, "kind": "side", "side": "L", "title": "Hawa kyun chalti hai", "sub": "TOOFAN KA ENGINE",
     "lines": ["Kahin zyada garmi, kahin kam", "Hawa farq barabar karne daudti hai", "Zameen tezi se thandi hogi"], "icon": "globe", "tone": "teal"},
    {"at": 242.05, "dur": 7.0, "img": "seaice", "kind": "stageC", "side": "L", "title": "Saahil", "sub": "Ek taraf barf, doosri taraf garam samandar", "tone": "teal"},
    {"at": 251.87, "dur": 3.2, "kind": "fact", "text": "Hawa ki nami =", "hi": "BARF"},
    {"at": 255.62, "dur": 1.5, "kind": "location", "text": "CLIFTON, KARACHI"},
    {"at": 257.12, "dur": 4.7, "img": "icicle", "kind": "float", "title": "Pipe phat rahe hain", "sub": "paani barf ban kar phailta hai", "icon": "warn", "tone": "teal", "side": "R"},
    {"at": 262.21, "dur": 8.0, "kind": "side", "side": "R", "title": "Bijli ka bojh", "sub": "HAR GHAR, HAR HOSPITAL",
     "lines": ["Har ghar heater chala raha hai", "Bijli baar baar ja rahi hai", "Hospital generator par", "Diesel kitne din chalega?"], "icon": "warn", "tone": "amber"},
    {"at": 270.79, "dur": 2.7, "kind": "full", "title": "Nazar na aane wali maut", "icon": "warn", "tone": "red"},
    {"at": 273.92, "dur": 7.0, "kind": "side", "side": "L", "title": "Band kamra + gas heater", "sub": "CARBON MONOXIDE",
     "lines": ["Har sardi ki khabar", "Ab har ghar ka khatra"], "icon": "warn", "tone": "red"},
    {"at": 285.47, "dur": 2.2, "kind": "float", "title": "Bilal", "sub": "Abbu, zalzala bhi aayega?", "icon": "question", "tone": "teal", "side": "R"},
    {"at": 289.73, "dur": 7.8, "kind": "side", "side": "R", "title": "Tides", "sub": "SOORAJ + CHAAND KA KHINCHAAV",
     "lines": ["Samandar aur zameen upar neeche hote hain", "Sooraj ka khinchaav ab nahi raha"], "icon": "globe", "tone": "teal"},
    {"at": 298.08, "dur": 4.0, "kind": "counter", "value": 1, "label": "PERCENT", "sub": "zalzalon par itna sa asar", "side": "L", "tone": "teal"},
    {"at": 309.44, "dur": 3.4, "kind": "fact", "text": "Zalzala:", "hi": "SIRF DARR"},

    # ---------- 06 BHOOK ----------
    {"at": 312.95, "dur": 1.4, "kind": "chapter", "num": "06", "title": "Bhook"},
    {"at": 314.66, "dur": 4.2, "img": "wheat", "kind": "stageC", "icon": "sun", "side": "R", "title": "Photosynthesis band", "sub": "Paudhe dhoop se khana banate hain"},
    {"at": 319.14, "dur": 7.4, "img": "shop", "kind": "side", "side": "L", "title": "Khana khatam", "sub": "PEHLA HAFTA",
     "lines": ["Gandum, chawal, sabzi, ghaas", "Dukaanein khaali", "Aate ki bori ke liye line"], "icon": "warn", "tone": "red"},
    {"at": 326.75, "dur": 0.1, "kind": "flash"},
    {"at": 330.05, "dur": 7.6, "img": "icicle", "kind": "side", "side": "R", "title": "Paani", "sub": "SAB JAM GAYA",
     "lines": ["Nalke jam chuke", "Nehrein upar se jam rahi", "Paani = barf pighla kar"], "icon": "thermo", "tone": "teal"},
    {"at": 338.08, "dur": 3.8, "kind": "fact", "text": "Gas khatam, lakdi khatam:", "hi": "FURNITURE JAL RAHA"},
    {"at": 345.7, "dur": 2.9, "kind": "full", "title": "Aate ke liye chaaku", "icon": "warn", "tone": "red"},
    {"at": 348.87, "dur": 4.7, "kind": "quote", "by": "EK HAFTE MEIN"},

    # ---------- 07 DOOSRA HAFTA ----------
    {"at": 353.6, "dur": 1.3, "kind": "chapter", "num": "07", "title": "Doosra hafta"},
    {"at": 355.04, "dur": 9.6, "kind": "side", "side": "R", "title": "Jaanwar", "sub": "INSAAN KA AGLA RUKH",
     "lines": ["Murghiyan, bakriyan", "Gaayein, bhainsein", "Kutte, billiyan, kabootar, choohe"], "icon": "warn", "tone": "amber"},
    {"at": 370.43, "dur": 7.5, "img": "leningrad", "kind": "full", "title": "Leningrad · 1941", "sub": "German fauj ka gheraav", "icon": "globe", "tone": "red", "side": "L"},
    {"at": 370.8, "dur": 6.8, "kind": "minimap", "place": "LENINGRAD", "lon": 30.3, "lat": 59.94},
    {"at": 371.5, "dur": 4.0, "kind": "source", "text": "Siege of Leningrad, 1941-1944"},
    {"at": 381.73, "dur": 3.0, "kind": "fact", "text": "Wallpaper ki goond", "hi": "UBAAL KAR PI"},
    {"at": 386.34, "dur": 4.5, "kind": "counter", "value": 800000, "label": "SHEHRI MARE", "sub": "zyada-tar bhook aur thand se", "side": "R", "tone": "red"},

    # ---------- 08 EK MAHINA ----------
    {"at": 390.85, "dur": 1.3, "kind": "chapter", "num": "08", "title": "Ek mahina"},
    {"at": 394.34, "dur": 4.3, "kind": "side", "side": "R", "title": "Nizaam khatam", "sub": "KOI QANOON NAHI",
     "lines": ["Police khud bhooki", "Hukm gali tak nahi pohanchta"], "icon": "shield", "tone": "red"},
    {"at": 399.2, "dur": 0.7, "kind": "dip"},
    {"at": 402.21, "dur": 10.8, "kind": "side", "side": "L", "title": "Pehle kamzor", "sub": "BHOOK KA ASOOL",
     "lines": ["Buzurg, beemar, chhote bachche", "Jism apni charbi jalata hai", "Charbi kam = pehle haar"], "icon": "warn", "tone": "red"},
    {"at": 416.71, "dur": 1.5, "kind": "full", "title": "Sheher = freezer", "icon": "thermo", "tone": "teal"},
    {"at": 420.87, "dur": 5.4, "img": "leningrad", "kind": "full", "title": "Khufiya police reports", "sub": "Leningrad, 1941-44", "icon": "shield", "tone": "red", "side": "L"},
    {"at": 426.34, "dur": 4.7, "kind": "counter", "value": 2000, "label": "LOG PAKDE GAYE", "sub": "taqreeban", "side": "R", "tone": "red"},
    {"at": 436.03, "dur": 3.1, "kind": "counter", "value": 18, "label": "PEHLE MUJRIM", "sub": "baaqi sab aam log", "side": "L", "tone": "amber"},
    {"at": 442.37, "dur": 10.6, "img": "andes", "kind": "full", "title": "Andes · 1972", "sub": "72 din baad: 45 mein se 16 zinda", "icon": "warn", "tone": "teal"},
    {"at": 443.0, "dur": 4.0, "kind": "source", "text": "Uruguayan Air Force Flight 571, 1972"},
    {"at": 461.35, "dur": 11.2, "kind": "side", "side": "R", "title": "Gangs", "sub": "MOHALLON KA QANOON",
     "lines": ["Pehle mare hu-on ki taraf", "Phir taqatwar vs kamzor", "Jo zinda hai, woh khana hai"], "icon": "warn", "tone": "red"},
    {"at": 479.78, "dur": 3.0, "kind": "fact", "label": "KHATRA", "text": "Sardi nahi,", "hi": "PADOSI"},

    # ---------- 09 EK SAAL ----------
    {"at": 483.3, "dur": 6.0, "img": "starsky", "kind": "side", "side": "L", "title": "Khamosh aasmaan", "sub": "HAWA KA ENGINE BAND",
     "lines": ["Na baadal", "Na baarish", "Na hawa"], "icon": "globe", "tone": "teal"},
    {"at": 490.4, "dur": 0.1, "kind": "dip"},
    {"at": 493.2, "dur": 1.3, "kind": "chapter", "num": "09", "title": "Ek saal"},
    {"at": 494.6, "dur": 2.6, "kind": "counter", "value": -73, "label": "DEGREE C", "sub": "zameen ka temperature", "side": "R", "tone": "teal"},
    {"at": 497.1, "dur": 3.9, "img": "stevenson", "kind": "glossary", "title": "David Stevenson", "sub": "Scientist, Caltech", "side": "R"},
    {"at": 501.1, "dur": 5.75, "img": "bunker", "kind": "side", "side": "R", "title": "Zameen ke neeche", "sub": "AAKHRI PANAAH",
     "lines": ["Upar koi insaan zinda nahi", "Gufaon mein nuclear bijli"], "icon": "shield", "tone": "amber"},
    {"at": 507.11, "dur": 2.3, "kind": "fact", "label": "CRONIN", "text": "Phir bhi:", "hi": "EXTINCTION EVENT"},
    {"at": 516.96, "dur": 0.35, "kind": "dip"},
    {"at": 519.04, "dur": 1.5, "kind": "date", "text": "FEBRUARY 1977"},
    {"at": 520.71, "dur": 4.7, "img": "alvin", "kind": "full", "title": "Galapagos", "sub": "Pandubbi Alvin, samandar ke kilometeron neeche", "icon": "globe", "tone": "teal", "side": "L"},
    {"at": 520.9, "dur": 4.4, "kind": "minimap", "place": "GALAPAGOS", "lon": -90.5, "lat": -0.6},
    {"at": 521.5, "dur": 3.6, "kind": "source", "text": "Alvin dive, Galapagos Rift, 1977"},
    {"at": 531.36, "dur": 7.6, "img": "tubeworms", "kind": "side", "side": "R", "title": "Poori basti", "sub": "JAHAN SOORAJ KABHI NAHI PAHUNCHA",
     "lines": ["Bade bade seep", "Lambe keede", "Safaid kekde"], "icon": "eye", "tone": "teal"},
    {"at": 539.11, "dur": 7.9, "img": "vent", "kind": "side", "side": "L", "title": "Chemosynthesis", "sub": "DHOOP KE BAGHAIR KHANA",
     "lines": ["Zameen se garam paani + minerals", "Bacteria unhi se khana banate hain"], "icon": "brain", "tone": "amber"},
    {"at": 547.3, "dur": 5.1, "kind": "fact", "text": "Zameen ka chulha", "hi": "SOORAJ KE BAGHAIR BHI JALTA HAI"},
    {"at": 555.5, "dur": 3.7, "kind": "counter", "value": 1000, "label": "SAAL", "sub": "gehra samandar jamne mein", "side": "R", "tone": "teal"},
    {"at": 563.14, "dur": 7.8, "img": "rogue", "kind": "full", "title": "Rogue planet", "sub": "Awara grah", "icon": "globe", "tone": "teal"},
    {"at": 571.39, "dur": 4.0, "kind": "fact", "label": "NASA", "text": "Galaxy ke zyada-tar grah", "hi": "AWARA HAIN"},
    {"at": 575.78, "dur": 0.1, "kind": "flash"},
    {"at": 577.41, "dur": 1.4, "kind": "freeze", "title": "12:04 PM"},
    {"at": 579.68, "dur": 4.0, "kind": "stageC", "icon": "sun", "side": "L", "title": "Wahi mandi, wahi dhoop"},
    {"at": 584.03, "dur": 3.0, "kind": "quote", "by": ""},
    {"at": 591.7, "dur": 0.4, "kind": "dip"},
    {"at": 592.13, "dur": 7.7, "kind": "quote", "by": "SOORAJ"},
    {"at": 600.16, "dur": 4.9, "kind": "float", "title": "Sirf 8 minute?", "sub": "Comment mein likho, kya karoge", "icon": "clock", "tone": "amber", "side": "R"},
    {"at": 605.22, "dur": 1.7, "kind": "source", "text": "Saare sources description mein"},
    {"at": 607.04, "dur": 12.25, "kind": "end", "lines": ["MANDI", "ANDHERA", "SOORAJ"], "title": "Agar chaand", "sub": "chala jaye?"},
]

SILENCE_HITS = [54.34, 143.62, 270.79, 399.97, 518.15, 592.13]
END_AT = 607.04
DROPS = [(239.75, 241.75)]  # retake: "lekin samandar ka paani" clip 30/31 ke jor par do baar
MUSIC = [
    {"at": 0, "dur": 64.0, "file": "curiosity-staring-at-night-sky.mp3", "vol": 0.09},
    {"at": 63.0, "dur": 63.5, "file": "documentary-discover.mp3", "vol": 0.08},
    {"at": 125.5, "dur": 100.0, "file": "mystery-echoes.mp3", "vol": 0.09},
    {"at": 224.8, "dur": 88.6, "file": "dark-unforgiven.mp3", "vol": 0.08},
    {"at": 312.6, "dur": 78.8, "file": "sad-fallen.mp3", "vol": 0.09},
    {"at": 390.6, "dur": 92.5, "file": "horror-piano.mp3", "vol": 0.08},
    {"at": 482.4, "dur": 99999, "file": "dreamy-feedback-dreams.mp3", "vol": 0.09},
]

# ---- script ki jo lines video mein boli nahi gayin: aawaz clone (public/v1211vo/<key>.wav) + full tasveer ----
# at = purani raw time jiske BAAD line aayegi
INSERTS = [
    {"at": 36.99, "key": "vo1", "text": "Kyunke bahar log bhookhe honge, aur woh sirf roti nahi dhoond rahe honge", "hi": "क्योंकि बाहर लोग भूखे होंगे, और वो सिर्फ़ रोटी नहीं ढूँढ रहे होंगे।", "img": "shop", "title": "Bhook", "tone": "red"},
    {"at": 63.52, "key": "vo2", "text": "Aapke ghar ki bhi kahani hai", "hi": "आपके घर की भी कहानी है।", "img": "karachi", "title": "Aapka ghar", "tone": "amber"},
    {"at": 337.47, "key": "vo3", "text": "aur barf pighlane ko aag chahiye", "hi": "और बर्फ़ पिघलाने को आग चाहिए।", "img": "icicle", "title": "Aag chahiye", "tone": "teal"},
    {"at": 401.73, "key": "vo4", "text": "jis par koi baat nahi karna chahta", "hi": "जिस पर कोई बात नहीं करना चाहता।", "img": "leningrad", "title": "Khamosh sach", "tone": "red"},
    {"at": 506.85, "key": "vo5", "text": "Nuclear bijli aur nakli roshni ke sahare", "hi": "न्यूक्लियर बिजली और नक़ली रोशनी के सहारे।", "img": "bunker", "title": "Nakli roshni", "tone": "amber"},
    {"at": 525.41, "key": "vo6", "text": "Ek chhoti si gol pandubbi Alvin mein", "hi": "एक छोटी सी गोल पनडुब्बी, ऐल्विन में।", "img": "alvin", "title": "Alvin", "tone": "teal"},
]
