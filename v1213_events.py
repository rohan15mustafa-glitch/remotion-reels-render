# v1213 edit plan — RAW timeline (seconds, 8.0/clip).
# ---- script ki jo lines video mein boli nahi gayin: aawaz clone (public/v1213vo/<key>.wav) + full tasveer ----
INSERTS = [
    {"at": 29.85, "key": "vo1", "text": "khaali ho chuka hai", "hi": "ख़ाली हो चुका है।", "img": "pripyat", "title": "Har shehar khaali", "tone": "amber"},
    {"at": 295.95, "key": "vo2", "text": "Parinday offices aur buildings mein ghoslay bana rahe hain, jabke foxes khaali roads ko apne raste ke taur par istemal kar rahe hain",
     "hi": "परिंदे ऑफ़िसों और बिल्डिंग्स में घोंसले बना रहे हैं, जबकि फ़ॉक्सेस ख़ाली रोड्स को अपने रास्ते के तौर पर इस्तेमाल कर रहे हैं।", "img": "fox", "title": "Naye raste", "tone": "teal"},
    {"at": 456.05, "key": "vo3", "text": "ki surat mein baqi reh gayi hogi", "hi": "की सूरत में बाक़ी रह गई होगी।", "img": "ruins", "title": "Purani nishaniyan", "tone": "amber"},
    {"at": 472.05, "key": "vo4", "text": "tabdeel ho chuke honge", "hi": "तब्दील हो चुके होंगे।", "img": "wetland", "title": "Wetlands", "tone": "teal"},
    {"at": 526.4, "key": "vo5", "text": "Hum samajhte hain ke hum duniya ko control karte hain, lekin asal mein", "hi": "हम समझते हैं कि हम दुनिया को कंट्रोल करते हैं, लेकिन असल में", "img": "nightcity", "title": "Control?", "tone": "amber"},
]

AMBER = ["karachi", "london", "tokyo", "york", "earth", "nature", "24", "10,000", "saal", "hafta", "mahina", "mahine", "sadi", "hazaar",
         "jungle", "darakht", "ghaas", "jaanwar", "parinday", "deer", "eiffel", "burj", "statue", "moon", "space", "plastic", "concrete",
         "steel", "zang", "monuments", "civilization", "samundar", "samundaron", "paani", "baarish", "khoobsurat"]
RED = ["ghaib", "khaali", "andhere", "khatre", "khatam", "girne", "gir", "toot", "kamzor", "kharab", "mushkil", "takra", "mit",
       "dararein", "toofanon", "pollution", "risks", "reactors"]

CHAPTERS = [
    {"at": 0, "name": "00 · KHAALI DUNIYA"},
    {"at": 56.03, "name": "01 · PEHLE 24 GHANTE"},
    {"at": 100.87, "name": "02 · EK HAFTA"},
    {"at": 146.47, "name": "03 · EK MAHINA"},
    {"at": 187.91, "name": "04 · CHHE MAHINE"},
    {"at": 232.58, "name": "05 · EK SAAL"},
    {"at": 276.0, "name": "06 · 5 SAAL"},
    {"at": 308.51, "name": "07 · 10 SAAL"},
    {"at": 347.81, "name": "08 · 50 SAAL"},
    {"at": 384.45, "name": "09 · 100 SAAL"},
    {"at": 424.07, "name": "10 · 500 SAAL"},
    {"at": 456.39, "name": "11 · 1000 SAAL"},
    {"at": 482.95, "name": "12 · 10,000 SAAL"},
    {"at": 520.48, "name": "13 · AAKHRI SAWAL"},
]

EVENTS = [
    # ---------- 00 KHAALI DUNIYA ----------
    {"at": 0.4, "dur": 3.4, "kind": "date", "text": "EK AAM SUBAH"},
    {"at": 4.77, "dur": 1.3, "kind": "freeze", "title": "AJEEB"},
    {"at": 6.34, "dur": 6.2, "img": "highway", "kind": "full", "title": "Khaali sadkein", "sub": "Na gaari, na jahaz, na awaaz", "icon": "eye", "tone": "teal"},
    {"at": 13.25, "dur": 5.6, "img": "tv", "kind": "side", "side": "R", "title": "Koi signal nahi", "sub": "TV · MOBILE",
     "lines": ["TV on — koi news nahi", "Mobile — koi phone nahi"], "icon": "question", "tone": "amber"},
    {"at": 19.3, "dur": 4.3, "img": "pripyat", "kind": "full", "title": "Poora shehar khaali", "icon": "warn", "tone": "red", "side": "L"},
    {"at": 24.45, "dur": 0.95, "img": "karachi", "kind": "full", "title": "Karachi", "tone": "amber"},
    {"at": 25.4, "dur": 0.84, "img": "london", "kind": "full", "title": "London", "tone": "amber"},
    {"at": 26.24, "dur": 0.8, "img": "newyork", "kind": "full", "title": "New York", "tone": "amber"},
    {"at": 27.04, "dur": 0.9, "img": "tokyo", "kind": "full", "title": "Tokyo", "tone": "amber"},
    {"at": 30.0, "dur": 1.9, "kind": "fact", "text": "Na jang, na tabahi:", "hi": "BAS EK PAL"},
    {"at": 32.1, "dur": 0.1, "kind": "flash"},
    {"at": 33.35, "dur": 1.5, "kind": "freeze", "title": "GHAIB"},
    {"at": 35.46, "dur": 10.5, "img": "ruins", "kind": "side", "side": "L", "title": "Hamare baghair?", "sub": "SAWAL",
     "lines": ["Buildings gir jayengi?", "Jaanwar shehron par qabza?", "Nature Earth wapas le legi?"], "icon": "question", "tone": "teal"},
    {"at": 46.11, "dur": 2.0, "kind": "fact", "label": "WAQT KA SAFAR", "text": "24 ghante se", "hi": "10,000 SAAL"},
    {"at": 48.45, "dur": 6.4, "img": "earth", "kind": "stageC", "side": "R", "title": "10,000 saal", "sub": "Hamare baghair Earth"},

    # ---------- 01 PEHLE 24 GHANTE ----------
    {"at": 55.95, "dur": 1.3, "kind": "chapter", "num": "01", "title": "Pehle 24 ghante"},
    {"at": 57.3, "dur": 6.4, "img": "traffic", "kind": "side", "side": "R", "title": "Transportation", "sub": "DRIVERS KE BAGHAIR",
     "lines": ["Gaariyan control kho dengi", "Kuch takra jayengi"], "icon": "warn", "tone": "red"},
    {"at": 68.03, "dur": 5.0, "img": "plane", "kind": "full", "title": "Bina pilot", "sub": "Commercial jahaz mushkil mein", "icon": "warn", "tone": "amber"},
    {"at": 73.3, "dur": 6.5, "img": "cockpit", "kind": "float", "title": "Autopilot", "sub": "kuch der... phir insaan chahiye", "tone": "teal", "side": "R"},
    {"at": 80.2, "dur": 7.7, "img": "factory", "kind": "side", "side": "L", "title": "Factories · Power", "sub": "AUTOMATIC — KUCH WAQT",
     "lines": ["Maintenance wala koi nahi", "Problems shuru"], "icon": "warn", "tone": "amber"},
    {"at": 88.48, "dur": 7.4, "img": "darkcity", "kind": "full", "title": "Andhere shehar", "sub": "Roshni se khamosh dhaanchon tak", "icon": "light", "tone": "teal", "side": "L"},
    {"at": 96.45, "dur": 4.2, "kind": "fact", "label": "AGLAY DIN", "text": "Ek masla jo", "hi": "HAR GHAR TAK"},

    # ---------- 02 EK HAFTA ----------
    {"at": 100.75, "dur": 1.35, "kind": "chapter", "num": "02", "title": "Ek hafta"},
    {"at": 104.39, "dur": 7.5, "img": "supermarket", "kind": "side", "side": "R", "title": "Bijli band", "sub": "EK HAFTA BAAD",
     "lines": ["Fridge band", "Supermarket ka khana kharab"], "icon": "warn", "tone": "red"},
    {"at": 112.55, "dur": 3.7, "img": "dog", "kind": "float", "title": "Ghar ke pets", "sub": "khana dene wala koi nahi", "tone": "amber", "side": "R"},
    {"at": 116.96, "dur": 5.8, "img": "cat", "kind": "stageC", "side": "L", "title": "Survival", "sub": "Kuch rasta dhoond lenge"},
    {"at": 123.04, "dur": 2.9, "img": "lion", "kind": "full", "title": "Zoo", "sub": "Dekh bhaal karne wala koi nahi", "icon": "warn", "tone": "red"},
    {"at": 126.1, "dur": 3.0, "img": "elephant", "kind": "float", "title": "Haathi", "sub": "zoo mein band", "tone": "amber", "side": "R"},
    {"at": 131.14, "dur": 4.8, "img": "deer", "kind": "side", "side": "R", "title": "Jungle → shehar", "sub": "KHAALI SADKEIN",
     "lines": ["Deer", "Foxes", "Parinday"], "icon": "eye", "tone": "teal"},
    {"at": 136.13, "dur": 4.9, "img": "fox", "kind": "full", "title": "Azaadi", "sub": "Jahan gaariyon ka shor tha", "icon": "eye", "tone": "teal", "side": "L"},
    {"at": 141.25, "dur": 5.0, "kind": "quote", "by": "NATURE KA PEHLA ASAR"},

    # ---------- 03 EK MAHINA ----------
    {"at": 146.35, "dur": 1.35, "kind": "chapter", "num": "03", "title": "Ek mahina"},
    {"at": 149.83, "dur": 5.4, "img": "pollution", "kind": "side", "side": "L", "title": "Shor khatam", "sub": "FACTORIES · TRAFFIC · FLIGHTS",
     "lines": ["Factories band", "Traffic khatam", "Aasman khamosh"], "icon": "globe", "tone": "teal"},
    {"at": 155.46, "dur": 4.4, "kind": "fact", "text": "Pollution ke naye sources:", "hi": "BOHAT KAM"},
    {"at": 160.29, "dur": 3.8, "kind": "float", "title": "Purana pollution", "sub": "foran khatam nahi hoga", "icon": "warn", "tone": "amber", "side": "R"},
    {"at": 164.55, "dur": 3.3, "kind": "fact", "label": "NATURE", "text": "Shehron mein", "hi": "APNI JAGAH"},
    {"at": 168.03, "dur": 4.9, "img": "weed", "kind": "full", "title": "Dararon se ghaas", "sub": "Deewaron par belain", "icon": "eye", "tone": "teal"},
    {"at": 173.09, "dur": 3.2, "img": "nest", "kind": "float", "title": "Ghoslay", "sub": "khaali balconies par", "tone": "amber", "side": "R"},
    {"at": 176.6, "dur": 7.3, "kind": "side", "side": "R", "title": "Paani jama", "sub": "DRAINAGE BAND",
     "lines": ["Baarish ka paani ruk gaya", "Underground parking bhar rahi"], "icon": "thermo", "tone": "teal"},
    {"at": 184.16, "dur": 3.5, "kind": "quote", "by": "BUNYAAD"},

    # ---------- 04 CHHE MAHINE ----------
    {"at": 187.8, "dur": 1.35, "kind": "chapter", "num": "04", "title": "Chhe mahine"},
    {"at": 189.38, "dur": 2.7, "img": "vine", "kind": "full", "title": "Jangli parks", "sub": "Ghani ghaas, jangli paude", "icon": "eye", "tone": "teal"},
    {"at": 192.16, "dur": 8.3, "img": "overgrown", "kind": "side", "side": "L", "title": "Ghar toot rahe", "sub": "DEKH BHAAL KHATAM",
     "lines": ["Khirkiyan toot rahi", "Lakri ke darwaze kharab"], "icon": "warn", "tone": "amber"},
    {"at": 200.6, "dur": 3.0, "img": "fishing", "kind": "float", "title": "Fishing ruk gayi", "sub": "samundar khamosh", "tone": "teal", "side": "R"},
    {"at": 203.7, "dur": 4.3, "img": "whale", "kind": "full", "title": "Samundar ko sukoon", "sub": "Insani shor se nijaat", "icon": "globe", "tone": "teal", "side": "L"},
    {"at": 208.29, "dur": 7.6, "img": "zoo", "kind": "side", "side": "R", "title": "Har jaanwar ke liye nahi", "sub": "SURVIVAL",
     "lines": ["Pets: struggle", "Zoo ke jaanwar: khatra"], "icon": "warn", "tone": "red"},
    {"at": 216.1, "dur": 7.7, "img": "wolf", "kind": "side", "side": "L", "title": "Jangli jaanwar phail rahe", "sub": "NAYE ILAAQE",
     "lines": ["Na traffic", "Na insaan"], "icon": "eye", "tone": "teal"},
    {"at": 224.42, "dur": 3.4, "kind": "fact", "label": "ABHI", "text": "Buildings par", "hi": "MAUSAM KA ASAR"},
    {"at": 228.03, "dur": 3.8, "kind": "float", "title": "1 saal baad?", "sub": "halat aur kharab", "icon": "clock", "tone": "amber", "side": "R"},

    # ---------- 05 EK SAAL ----------
    {"at": 232.45, "dur": 1.35, "kind": "chapter", "num": "05", "title": "Ek saal"},
    {"at": 234.15, "dur": 5.6, "img": "chernobyl", "kind": "full", "title": "Paude → darakht", "sub": "Sadkon ke darmiyan", "icon": "eye", "tone": "teal"},
    {"at": 240.13, "dur": 7.8, "img": "subway", "kind": "side", "side": "R", "title": "Underground mein paani", "sub": "DRAINAGE FAIL",
     "lines": ["Buildings ke andar baarish", "Stations mein paani jama"], "icon": "thermo", "tone": "teal"},
    {"at": 248.42, "dur": 10.8, "img": "nuclear", "kind": "side", "side": "L", "title": "Nuclear plants", "sub": "ENVIRONMENTAL RISK",
     "lines": ["Maintenance nahi", "Automatic safety: kuch reactors band", "Har plant ka anjaam alag"], "icon": "warn", "tone": "red"},
    {"at": 259.59, "dur": 4.3, "img": "dog", "kind": "stageC", "side": "R", "title": "Khaali shehar", "sub": "Azaad jaanwar"},
    {"at": 268.8, "dur": 3.1, "img": "burj", "kind": "float", "title": "Badi buildings", "sub": "ab bhi khari", "tone": "amber", "side": "R"},
    {"at": 272.03, "dur": 3.6, "kind": "quote", "by": "AGLAY 10 SAAL"},

    # ---------- 06 5 SAAL ----------
    {"at": 275.85, "dur": 1.35, "kind": "chapter", "num": "06", "title": "Paanch saal"},
    {"at": 277.51, "dur": 7.4, "img": "rust", "kind": "side", "side": "R", "title": "Zang aur gal", "sub": "5 SAAL",
     "lines": ["Chhatain kamzor", "Lakri gal gayi", "Metal par zang"], "icon": "warn", "tone": "amber"},
    {"at": 285.19, "dur": 7.9, "img": "bridge", "kind": "full", "title": "Bridges · roads", "sub": "Mazbooti khatam, gehri dararein", "icon": "warn", "tone": "red", "side": "L"},
    {"at": 293.47, "dur": 2.3, "img": "rainforest", "kind": "float", "title": "Park → jungle", "tone": "teal", "side": "R"},
    {"at": 296.23, "dur": 4.7, "img": "tree_temple", "kind": "full", "title": "Jarain vs concrete", "sub": "Darakht deewarein tod rahe", "icon": "eye", "tone": "teal"},
    {"at": 301.19, "dur": 3.0, "kind": "fact", "label": "NATURE", "text": "Ab", "hi": "SHEHAR KE ANDAR"},
    {"at": 304.4, "dur": 3.9, "kind": "float", "title": "Monuments", "sub": "abhi bhi kharay", "icon": "shield", "tone": "amber", "side": "R"},

    # ---------- 07 10 SAAL ----------
    {"at": 308.4, "dur": 1.35, "kind": "chapter", "num": "07", "title": "Das saal"},
    {"at": 309.95, "dur": 7.4, "img": "angkor", "kind": "full", "title": "Shehar = jungle", "sub": "Highways ghaas ke neeche", "icon": "globe", "tone": "teal"},
    {"at": 317.6, "dur": 5.7, "img": "overgrown", "kind": "side", "side": "R", "title": "Andar tak darakht", "sub": "TOOTI KHIRKIYAN",
     "lines": ["Baarish andar", "Dhoop andar"], "icon": "eye", "tone": "teal"},
    {"at": 323.39, "dur": 1.6, "img": "eiffel", "kind": "full", "title": "Eiffel Tower", "tone": "amber"},
    {"at": 325.0, "dur": 1.6, "img": "burj", "kind": "full", "title": "Burj Khalifa", "tone": "amber"},
    {"at": 326.6, "dur": 1.6, "img": "liberty", "kind": "full", "title": "Statue of Liberty", "tone": "amber"},
    {"at": 328.35, "dur": 3.6, "kind": "fact", "text": "Maintenance nahi:", "hi": "HALAT KHARAB"},
    {"at": 332.23, "dur": 3.6, "img": "concrete", "kind": "float", "title": "Hisse gir rahe", "tone": "red", "side": "R"},
    {"at": 336.45, "dur": 5.0, "img": "station", "kind": "side", "side": "L", "title": "Airports · stations", "sub": "PURANE DHAANCHE",
     "lines": ["Khaali runways", "Khamosh platforms"], "icon": "globe", "tone": "amber"},
    {"at": 341.7, "dur": 6.0, "kind": "quote", "by": "ASAL TABDEELI"},

    # ---------- 08 50 SAAL ----------
    {"at": 347.7, "dur": 1.35, "kind": "chapter", "num": "08", "title": "Aadhi sadi"},
    {"at": 349.44, "dur": 2.5, "kind": "counter", "value": 50, "label": "SAAL", "sub": "shehar pehchane nahi jaate", "side": "R", "tone": "amber"},
    {"at": 352.07, "dur": 3.5, "img": "tacoma", "kind": "full", "title": "Steel bridges gir rahe", "icon": "warn", "tone": "red"},
    {"at": 355.84, "dur": 4.3, "img": "ruins", "kind": "float", "title": "Dararein", "sub": "structures toot gaye", "tone": "amber", "side": "R"},
    {"at": 360.42, "dur": 3.5, "img": "flood", "kind": "full", "title": "Coastal cities", "sub": "Lehrein aur toofan", "icon": "globe", "tone": "teal", "side": "L"},
    {"at": 364.13, "dur": 3.6, "img": "storm", "kind": "stageC", "side": "R", "title": "Paani + jungle ka qabza"},
    {"at": 368.48, "dur": 5.5, "img": "plastic", "kind": "side", "side": "R", "title": "Plastic", "sub": "MICROPLASTIC",
     "lines": ["Ab bhi environment mein", "Chhote particles"], "icon": "warn", "tone": "amber"},
    {"at": 374.11, "dur": 4.7, "img": "rainforest", "kind": "full", "title": "Malls ki jagah jungle", "icon": "eye", "tone": "teal"},
    {"at": 378.91, "dur": 4.9, "kind": "quote", "by": "50 SAAL BAAD"},

    # ---------- 09 100 SAAL ----------
    {"at": 384.35, "dur": 1.35, "kind": "chapter", "num": "09", "title": "Ek sadi"},
    {"at": 386.0, "dur": 2.7, "kind": "counter", "value": 100, "label": "SAAL", "sub": "modern buildings khatam", "side": "R", "tone": "red"},
    {"at": 389.09, "dur": 5.2, "img": "kolman", "kind": "side", "side": "L", "title": "Naam-o-nishan", "sub": "100 SAAL",
     "lines": ["Lakri ke ghar: mit gaye", "Metal: zang"], "icon": "warn", "tone": "red"},
    {"at": 394.4, "dur": 6.6, "img": "pripyat", "kind": "full", "title": "Jungle ke neeche", "sub": "Highways, airports, stations", "icon": "globe", "tone": "teal"},
    {"at": 401.2, "dur": 6.2, "img": "stonehenge", "kind": "side", "side": "R", "title": "Jo bachega", "sub": "STONE · GLASS · UNDERGROUND",
     "lines": ["Stone monuments", "Glass", "Underground structures"], "icon": "shield", "tone": "amber"},
    {"at": 408.13, "dur": 7.8, "img": "elephant", "kind": "full", "title": "Naya balance", "sub": "Jaanwar wahan jahan insaan the", "icon": "globe", "tone": "teal", "side": "L"},
    {"at": 416.32, "dur": 5.9, "kind": "quote", "by": "HAZAAR SAAL"},

    # ---------- 10 500 SAAL ----------
    {"at": 424.1, "dur": 1.35, "kind": "chapter", "num": "10", "title": "500 saal"},
    {"at": 425.6, "dur": 6.3, "img": "angkor", "kind": "side", "side": "L", "title": "Civilization ke nishan", "sub": "500 SAAL",
     "lines": ["Zyada tar khatam", "Shehar → ghane jungle"], "icon": "globe", "tone": "teal"},
    {"at": 432.1, "dur": 3.8, "kind": "float", "title": "Toot kar zameen mein", "icon": "warn", "tone": "amber", "side": "R"},
    {"at": 436.32, "dur": 5.0, "img": "sunken", "kind": "full", "title": "Paani ke neeche", "sub": "Samundar ke qareeb ke shehar", "icon": "globe", "tone": "teal"},
    {"at": 441.5, "dur": 4.5, "kind": "fact", "label": "SABOOT", "text": "Sirf", "hi": "CONCRETE + STONE"},
    {"at": 446.5, "dur": 6.7, "img": "deer", "kind": "side", "side": "R", "title": "Jaanwar badal gaye", "sub": "NAYA ENVIRONMENT",
     "lines": ["Kuch species khatam", "Kuch naye ilaqon mein"], "icon": "eye", "tone": "amber"},

    # ---------- 11 1000 SAAL ----------
    {"at": 456.4, "dur": 1.6, "kind": "chapter", "num": "11", "title": "Hazaar saal"},
    {"at": 458.27, "dur": 5.8, "img": "strata", "kind": "side", "side": "L", "title": "Agar koi dhoonde", "sub": "1000 SAAL BAAD",
     "lines": ["Dafan roads", "Concrete", "Metal · plastic"], "icon": "brain", "tone": "amber"},
    {"at": 464.19, "dur": 4.0, "kind": "fact", "text": "Modern shehar:", "hi": "PEHCHAN MUSHKIL"},
    {"at": 468.3, "dur": 3.7, "img": "river", "kind": "full", "title": "Nadiyon ke raste badle", "icon": "globe", "tone": "teal"},
    {"at": 472.16, "dur": 2.8, "img": "stonehenge", "kind": "float", "title": "Stone structures", "sub": "ab bhi kahani suna rahe", "tone": "amber", "side": "R"},
    {"at": 475.49, "dur": 4.5, "kind": "fact", "text": "Aam ilaqon mein:", "hi": "KOI NISHAN NAHI"},
    {"at": 480.13, "dur": 2.7, "kind": "quote", "by": "AAKHRI MARHALA"},

    # ---------- 12 10,000 SAAL ----------
    {"at": 483.0, "dur": 1.7, "kind": "chapter", "num": "12", "title": "10,000 saal"},
    {"at": 485.54, "dur": 7.1, "img": "earth", "kind": "side", "side": "R", "title": "Nayi Earth", "sub": "10,000 SAAL",
     "lines": ["Climate badla", "Nadiyon ke raste badle", "Shehar = nature"], "icon": "globe", "tone": "teal"},
    {"at": 492.74, "dur": 5.4, "img": "pyramids", "kind": "full", "title": "Buildings khatam", "sub": "Sirf chand nishaniyan", "icon": "globe", "tone": "amber"},
    {"at": 498.4, "dur": 4.0, "kind": "fact", "label": "SABOOT", "text": "Zameen mein:", "hi": "CHEMICAL TRACES"},
    {"at": 502.6, "dur": 9.3, "img": "apollo", "kind": "full", "title": "Chaand par nishan", "sub": "Koi baarish, koi erosion nahi", "icon": "globe", "tone": "amber", "side": "L"},
    {"at": 503.6, "dur": 4.0, "kind": "source", "text": "Apollo 11, 1969 · NASA"},
    {"at": 512.23, "dur": 7.6, "img": "moon", "kind": "side", "side": "R", "title": "Space mein saboot", "sub": "HAMARI KAHANI",
     "lines": ["Earth par: bohat kam nishan", "Space mein: ab bhi baqi"], "icon": "light", "tone": "teal"},

    # ---------- 13 AAKHRI SAWAL ----------
    {"at": 520.15, "dur": 0.3, "kind": "dip"},
    {"at": 521.79, "dur": 4.4, "img": "bluemarble", "kind": "stageC", "side": "L", "title": "Hamara ghar", "sub": "Hamare baghair bhi safar jari"},
    {"at": 526.6, "dur": 1.3, "kind": "fact", "text": "Hum sirf", "hi": "EK CHHOTA HISSA"},
    {"at": 528.45, "dur": 7.3, "img": "earthrise", "kind": "full", "title": "Karoron saal ka safar", "sub": "Hum se pehle, humare baad", "icon": "globe", "tone": "teal"},
    {"at": 536.26, "dur": 4.3, "img": "tokyo", "kind": "side", "side": "R", "title": "Mit jayega?", "sub": "NAAM-O-NISHAN",
     "lines": ["Buildings", "Technology", "Shehar"], "icon": "warn", "tone": "red"},
    {"at": 540.93, "dur": 3.1, "kind": "quote", "by": "NATURE"},
    {"at": 544.42, "dur": 0.1, "kind": "flash"},
    {"at": 544.42, "dur": 5.7, "img": "bluemarble", "kind": "full", "title": "Zyada khoobsurat?", "sub": "Agar kal subah tamam insaan ghaib ho jayein", "icon": "question", "tone": "amber"},
    {"at": 550.4, "dur": 1.6, "kind": "float", "title": "Aapki rai?", "sub": "Comments mein zaroor batayein", "icon": "question", "tone": "amber", "side": "R"},
]

SILENCE_HITS = [34.85, 100.67, 231.81, 347.68, 422.27, 482.81, 519.87]
END_AT = 552.0
DROPS = [(102.15, 104.0), (422.35, 424.0)]  # retakes: "electricity band ho chuki hai" (clip 13/14), "500 saal guzar chuke hain" (clip 53/54)
MUSIC = [
    {"at": 0, "dur": 56.0, "file": "mystery-echoes.mp3", "vol": 0.09},
    {"at": 55.5, "dur": 45.5, "file": "dark-vampires-in-the-city.mp3", "vol": 0.08},
    {"at": 100.5, "dur": 87.5, "file": "sad-fallen.mp3", "vol": 0.09},
    {"at": 187.5, "dur": 89.0, "file": "curiosity-staring-at-night-sky.mp3", "vol": 0.09},
    {"at": 275.5, "dur": 109.0, "file": "documentary-discover.mp3", "vol": 0.08},
    {"at": 384.0, "dur": 99.0, "file": "mystery-fragments-of-bangkok.mp3", "vol": 0.08},
    {"at": 482.5, "dur": 99999, "file": "dreamy-feedback-dreams.mp3", "vol": 0.09},
]
