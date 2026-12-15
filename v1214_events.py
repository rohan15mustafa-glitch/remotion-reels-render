# v1214 edit plan — RAW timeline (seconds, 8.0/clip; clip 27 = 4s; clip 28 nahi, clip 37 khaali)
from v1214_inserts import INSERTS

AMBER = ["87", "7", "minute", "gamma", "waves", "2013", "2018", "2019", "2020", "2022", "2023", "second", "20", "30", "4", "6", "crore",
         "oxygen", "yaadein", "eeg", "michigan", "berlin", "charité", "yale", "brainex", "dmt", "aware", "cpr", "consciousness", "zindagi", "khwab"]
RED = ["maut", "daura", "ruk", "ruka", "rukne", "flat", "khatam", "leher", "death", "andhera", "behosh", "nuqsaan", "afwah", "toofan", "marte", "mareez"]

CHAPTERS = [
    {"at": 0, "name": "00 · HOSPITAL KA KAMRA"},
    {"at": 72.4, "name": "01 · 7 MINUTE KI AFWAH"},
    {"at": 128.29, "name": "02 · GHADI SHURU"},
    {"at": 188.9, "name": "03 · 2013 MICHIGAN"},
    {"at": 228.48, "name": "04 · CHAAR MAREEZ"},
    {"at": 268.29, "name": "05 · 2018 BERLIN"},
    {"at": 340.29, "name": "06 · 7 MINUTE — SACH?"},
    {"at": 372.42, "name": "07 · AWARE II"},
    {"at": 432.29, "name": "08 · 2020 CANADA"},
    {"at": 493.6, "name": "09 · 2019 YALE"},
    {"at": 516.07, "name": "10 · DMT THEORY"},
    {"at": 542.3, "name": "11 · WAPSI: 87 SAAL"},
    {"at": 580.0, "name": "12 · MAUT EK SAFAR"},
]

EVENTS = [
    # ---------- 00 HOSPITAL KA KAMRA ----------
    {"at": 0.95, "dur": 5.3, "img": "ch_room", "kind": "full", "title": "Ek hospital ka kamra", "sub": "87 saal ke buzurg", "icon": "eye", "tone": "teal"},
    {"at": 1.1, "dur": 3.4, "kind": "date", "text": "HOSPITAL · EEG TEST"},
    {"at": 6.4, "dur": 4.9, "img": "bz_face", "kind": "face", "title": "87 saal ke buzurg", "sub": "Mareez · dimagh ka EEG test", "side": "R"},
    {"at": 11.39, "dur": 4.4, "img": "eeg", "kind": "side", "side": "R", "title": "EEG recording", "sub": "DIMAGH KI HAR HARKAT",
     "lines": ["Sar par taaron ka jaal", "Machine record kar rahi"], "icon": "brain", "tone": "teal"},
    {"at": 17.2, "dur": 4.9, "img": "epilepsy", "kind": "glossary", "title": "Mirgi · Epilepsy", "sub": "Doctors ko shak tha — isliye EEG test", "side": "L"},
    {"at": 25.44, "dur": 3.4, "img": "ch_doctors", "kind": "full", "title": "Kisi ko andaza nahi tha", "icon": "question", "tone": "amber", "side": "L"},
    {"at": 29.6, "dur": 2.6, "img": "ch_flat", "kind": "full", "title": "Beep!", "sub": "Monitor par alarm", "icon": "warn", "tone": "red"},
    {"at": 32.29, "dur": 3.0, "kind": "cnslam", "lines": ["DIL KA DAURA", "DHADKAN RUK GAYI"], "hi": "daura ruk", "sub": "CARDIAC ARREST", "label": "87 SAAL KA MAREEZ"},
    {"at": 35.84, "dur": 3.8, "img": "eeg", "kind": "side", "side": "L", "title": "Machine chalti rahi", "sub": "RECORDING JAARI",
     "lines": ["Dil ruk gaya", "EEG band nahi hui"], "icon": "warn", "tone": "amber"},
    {"at": 40.9, "dur": 5.9, "img": "brain", "kind": "stageC", "side": "R", "title": "Pehli baar", "sub": "Marte dimagh ki recording"},
    {"at": 49.06, "dur": 5.5, "kind": "quote", "by": "SAWAL"},
    {"at": 56.51, "dur": 3.1, "img": "dream", "kind": "full", "title": "Poori zindagi aankhon ke saamne?", "icon": "question", "tone": "amber"},
    {"at": 60.07, "dur": 3.4, "kind": "fact", "label": "AFWAH?", "text": "7 minute wali baat:", "hi": "SACH YA JHOOT?"},
    {"at": 64.6, "dur": 3.1, "img": "bz_face", "kind": "float", "title": "Aakhir mein", "sub": "Us recording ka raaz", "tone": "amber", "side": "R"},
    {"at": 68.77, "dur": 1.1, "kind": "freeze", "title": "GHADI"},

    # ---------- 01 7 MINUTE KI AFWAH ----------
    {"at": 72.4, "dur": 1.2, "kind": "chapter", "num": "01", "title": "7 minute ki afwah"},
    {"at": 73.6, "dur": 1.8, "img": "socialmedia", "kind": "full", "title": "Viral post", "icon": "eye", "tone": "teal"},
    {"at": 75.5, "dur": 8.7, "img": "rumor", "kind": "side", "side": "L", "title": "Internet ka daawa", "sub": "VIRAL POST",
     "lines": ["Dimagh 7 minute zinda", "Poori zindagi ki yaadein"], "icon": "warn", "tone": "amber"},
    {"at": 84.71, "dur": 3.0, "img": "ch_memories", "kind": "float", "title": "Khoobsurat bhi", "sub": "aur darawna bhi", "tone": "amber", "side": "R"},
    {"at": 89.67, "dur": 6.2, "kind": "ledger", "label": "HAR SAAL MAUTEIN", "value": 6, "from": 0, "hi": "CRORE", "sub": "Har din hazaron — hospitals mein"},
    {"at": 96.6, "dur": 5.3, "img": "hospital", "kind": "full", "title": "Science ka sab se andhera kamra", "icon": "question", "tone": "teal", "side": "L"},
    {"at": 104.45, "dur": 7.4, "img": "ventilator", "kind": "side", "side": "R", "title": "Tajurba mumkin nahi", "sub": "MARTE INSAAN PAR?",
     "lines": ["Akhlaqi tor par ghalat", "Mumkin bhi nahi"], "icon": "warn", "tone": "red"},
    {"at": 112.16, "dur": 7.6, "img": "rat", "kind": "side", "side": "L", "title": "Jo data hai", "sub": "SIRF TUKDE",
     "lines": ["Choohon par tajurbe", "Ittefaqi recordings"], "icon": "brain", "tone": "teal"},
    {"at": 120.1, "dur": 7.9, "img": "neuron", "kind": "stageC", "side": "L", "title": "Tukde jodo", "sub": "Second-by-second"},

    # ---------- 02 GHADI SHURU (V3 Live Countdown) ----------
    {"at": 128.15, "dur": 1.1, "kind": "chapter", "num": "02", "title": "Ghadi shuru"},
    {"at": 129.28, "dur": 22.6, "kind": "cd", "from": 2.2, "label": "DIL RUKNE KE BAAD", "title": "T+0",
     "imgs": ["ecg", "blood", "oxygen", "brain"], "cellsAt": [132.61, 134.47, 141.0, 147.52]},
    {"at": 155.4, "dur": 2.0, "kind": "fact", "label": "DIMAGH", "text": "Battery · backup:", "hi": "ZERO"},
    {"at": 160.26, "dur": 3.4, "kind": "counter", "value": 20, "label": "SECOND", "sub": "aur insaan behosh", "side": "R", "tone": "red"},
    {"at": 163.87, "dur": 3.3, "img": "flatline", "kind": "full", "title": "Seedhi line", "sub": "EEG par lehrein khatam", "icon": "warn", "tone": "red"},
    {"at": 167.2, "dur": 1.2, "kind": "freeze", "title": "FLAT LINE"},
    {"at": 168.48, "dur": 7.3, "img": "switch", "kind": "side", "side": "R", "title": "Main switch gir gaya", "sub": "MISAAL",
     "lines": ["Saari batiyan bujh gayi", "Bahar se: sab khatam"], "icon": "light", "tone": "amber"},
    {"at": 176.19, "dur": 5.3, "img": "ch_doctors", "kind": "float", "title": "Doctors ka khayal", "sub": "Flat line = kahani khatam", "tone": "teal", "side": "L"},
    {"at": 181.89, "dur": 6.8, "kind": "quote", "by": "LEKIN..."},

    # ---------- 03 2013 MICHIGAN ----------
    {"at": 188.8, "dur": 1.2, "kind": "chapter", "num": "03", "title": "2013 · Michigan"},
    {"at": 190.2, "dur": 9.6, "img": "michigan", "kind": "side", "side": "L", "title": "Dr. Jimo Borjigin", "sub": "UNIVERSITY OF MICHIGAN · USA",
     "lines": ["Choohon par tajurba", "Sensor lagaye, dil roka"], "icon": "brain", "tone": "teal"},
    {"at": 201.06, "dur": 2.4, "img": "rat", "kind": "float", "title": "Scientists hil gaye", "tone": "amber", "side": "R"},
    {"at": 203.62, "dur": 2.0, "kind": "counter", "value": 30, "label": "SECOND", "sub": "dil rukne ke andar", "side": "R", "tone": "amber"},
    {"at": 205.67, "dur": 5.0, "img": "eegwave", "kind": "full", "title": "Dimagh mein toofan", "sub": "Gamma waves achanak tez", "icon": "brain", "tone": "teal"},
    {"at": 212.0, "dur": 3.7, "kind": "fact", "label": "HAIRAT", "text": "Zinda chooh se bhi", "hi": "ZYADA ACTIVITY"},
    {"at": 216.1, "dur": 9.0, "img": "memory", "kind": "side", "side": "R", "title": "Gamma waves", "sub": "KAB CHALTI HAIN?",
     "lines": ["Gehra dhyan", "Yaad wapas", "Khwab"], "icon": "brain", "tone": "teal"},
    {"at": 225.76, "dur": 2.4, "img": "mouse", "kind": "float", "title": "Chooh ≠ insaan", "tone": "amber", "side": "L"},

    # ---------- 04 2023 CHAAR MAREEZ ----------
    {"at": 228.4, "dur": 1.2, "kind": "chapter", "num": "04", "title": "2023 · Chaar mareez"},
    {"at": 233.6, "dur": 5.6, "img": "ventilator", "kind": "side", "side": "L", "title": "4 mareez · coma", "sub": "INSAANON KA DATA",
     "lines": ["Ghar walon ki ijazat", "Ventilator hataya"], "icon": "warn", "tone": "red"},
    {"at": 239.71, "dur": 4.2, "kind": "counter", "value": 2, "label": "4 MEIN SE", "sub": "wahi toofan aaya", "side": "R", "tone": "red"},
    {"at": 244.32, "dur": 6.0, "img": "ncc", "kind": "stageC", "side": "R", "title": "Hot zone", "sub": "Consciousness ka hissa"},
    {"at": 252.16, "dur": 3.9, "img": "visual", "kind": "side", "side": "R", "title": "Dekhna · sunna · mehsoos", "sub": "PEECHE KA HISSA",
     "lines": ["Senses ko jodta hai"], "icon": "eye", "tone": "teal"},
    {"at": 256.45, "dur": 2.9, "img": "ch_memories", "kind": "full", "title": "Zindagi ki film?", "icon": "question", "tone": "amber"},
    {"at": 260.13, "dur": 2.75, "img": "bz_face", "kind": "float", "title": "Hadsati recording", "sub": "jawab yahin chhupa", "tone": "amber", "side": "R"},

    # ---------- 05 2018 BERLIN ----------
    {"at": 268.15, "dur": 1.2, "kind": "chapter", "num": "05", "title": "2018 · Berlin"},
    {"at": 269.5, "dur": 6.4, "img": "berlin", "kind": "side", "side": "R", "title": "Charité hospital", "sub": "BERLIN · 2018",
     "lines": ["Dr. Jens Dreier", "Neurologist"], "icon": "brain", "tone": "teal"},
    {"at": 276.03, "dur": 7.7, "img": "neuron", "kind": "side", "side": "L", "title": "Neurons", "sub": "OXYGEN BAND",
     "lines": ["Foran nahi marte", "Pehle khaamosh", "Saans rok kar intezar"], "icon": "eye", "tone": "amber"},
    {"at": 284.39, "dur": 3.4, "img": "candle", "kind": "float", "title": "Bachi hui energy", "tone": "amber", "side": "R"},
    {"at": 292.1, "dur": 6.2, "img": "depol", "kind": "full", "title": "Aakhri bijli ki leher", "sub": "Hisse se hissa", "icon": "warn", "tone": "red"},
    {"at": 303.0, "dur": 3.1, "kind": "glossary", "title": "Spreading depolarization", "sub": "Neurons ka andar ka balance toot jata hai", "side": "L"},
    {"at": 307.95, "dur": 2.6, "kind": "cnslam", "lines": ["WAVE OF DEATH", "MAUT KI LEHER"], "hi": "death leher", "sub": "SPREADING DEPOLARIZATION", "label": "BERLIN · 2018"},
    {"at": 310.88, "dur": 8.1, "img": "blackout", "kind": "side", "side": "L", "title": "Mohalla ba mohalla", "sub": "MISAAL",
     "lines": ["Bijli ja rahi", "Andhera phail raha"], "icon": "light", "tone": "amber"},
    {"at": 324.48, "dur": 4.7, "kind": "fact", "label": "TWIST", "text": "Khoon wapas aaye to:", "hi": "NEURONS JAAG SAKTE"},
    {"at": 332.29, "dur": 6.8, "kind": "quote", "by": "MAUT KI LEHER"},

    # ---------- 06 7 MINUTE — SACH? ----------
    {"at": 340.15, "dur": 1.2, "kind": "chapter", "num": "06", "title": "7 minute — sach?"},
    {"at": 343.9, "dur": 0.9, "kind": "freeze", "title": "NAHI"},
    {"at": 348.5, "dur": 6.9, "kind": "cnsplit", "from": 7, "value": 4, "hi": "4-6", "imgs": ["socialmedia", "hypoxia"], "label": "7 MINUTE",
     "lines": ["minute zinda — afwah", "minute mein pakka nuqsaan shuru"]},
    {"at": 356.26, "dur": 7.5, "img": "cpr", "kind": "side", "side": "R", "title": "CPR", "sub": "JITNI JALDI, UTNA BEHTAR",
     "lines": ["Har minute = neurons kam"], "icon": "warn", "tone": "red"},
    {"at": 365.28, "dur": 2.1, "img": "socialmedia", "kind": "float", "title": "Gol kar ke: 7", "tone": "amber", "side": "L"},
    {"at": 367.87, "dur": 3.8, "kind": "fact", "text": "Asal kahani:", "hi": "AUR BHI HAIRAN KUN"},

    # ---------- 07 AWARE II ----------
    {"at": 372.3, "dur": 1.2, "kind": "chapter", "num": "07", "title": "AWARE II"},
    {"at": 374.15, "dur": 9.8, "img": "defib", "kind": "side", "side": "L", "title": "AWARE II · 2023", "sub": "DR. SAM PARNIA",
     "lines": ["Maut ke kinare ke tajurbe", "US + UK hospitals"], "icon": "brain", "tone": "teal"},
    {"at": 384.58, "dur": 8.4, "img": "heartattack", "kind": "full", "title": "Dil ruka · CPR jaari", "icon": "warn", "tone": "red", "side": "L"},
    {"at": 397.15, "dur": 6.5, "kind": "counter", "value": 1, "label": "GHANTA", "sub": "CPR shuru hone ke baad bhi activity", "side": "R", "tone": "teal"},
    {"at": 405.35, "dur": 10.7, "img": "dream", "kind": "side", "side": "R", "title": "Jo bach gaye", "sub": "YAADEIN",
     "lines": ["Kuch cheezein yaad", "Pura safar", "Bas ek ehsaas"], "icon": "eye", "tone": "amber"},
    {"at": 416.58, "dur": 6.3, "img": "switch", "kind": "full", "title": "Switch nahi...", "icon": "light", "tone": "red"},
    {"at": 423.07, "dur": 3.8, "img": "dimmer", "kind": "stageC", "side": "L", "title": "...ek dimmer", "sub": "Roshni dheere dheere kam"},
    {"at": 428.23, "dur": 3.8, "kind": "quote", "by": "AAKHRI HISS"},

    # ---------- 08 2020 CANADA ----------
    {"at": 432.15, "dur": 1.2, "kind": "chapter", "num": "08", "title": "2020 · Canada"},
    {"at": 433.83, "dur": 8.0, "img": "ubc", "kind": "side", "side": "L", "title": "Univ. of British Columbia", "sub": "CANADA · 2020",
     "lines": ["Zindagi ke aakhri din", "Hospice mareez"], "icon": "brain", "tone": "teal"},
    {"at": 444.35, "dur": 4.4, "img": "ch_room", "kind": "float", "title": "Bilkul behosh", "sub": "Na bol sakte, na jawab", "tone": "red", "side": "R"},
    {"at": 448.96, "dur": 4.5, "img": "hearing", "kind": "full", "title": "Khaas awazein", "icon": "eye", "tone": "teal"},
    {"at": 453.92, "dur": 8.5, "img": "eeg", "kind": "side", "side": "R", "title": "Nateeja", "sub": "BEHOSHI MEIN BHI",
     "lines": ["Sehatmand jaisa jawab"], "icon": "brain", "tone": "teal"},
    {"at": 462.98, "dur": 7.2, "kind": "fact", "label": "SUNNA", "text": "Kaan + dimagh:", "hi": "AAKHIR TAK"},
    {"at": 470.91, "dur": 3.4, "img": "hospice", "kind": "full", "title": "Hospice nurses", "icon": "light", "tone": "amber"},
    {"at": 474.66, "dur": 11.2, "img": "ch_hand", "kind": "full", "title": "Haath pakdo", "sub": "Unhe batao aap kitna pyar karte ho", "icon": "light", "tone": "amber", "side": "L"},
    {"at": 486.18, "dur": 3.9, "kind": "quote", "by": "SOCHO"},

    # ---------- 09 2019 YALE ----------
    {"at": 493.45, "dur": 1.2, "kind": "chapter", "num": "09", "title": "2019 · Yale"},
    {"at": 494.8, "dur": 5.1, "img": "yale", "kind": "side", "side": "R", "title": "Yale University", "sub": "2019",
     "lines": ["Ek tajurba", "Duniya chaunk gayi"], "icon": "question", "tone": "amber"},
    {"at": 500.07, "dur": 5.2, "img": "blood", "kind": "stageC", "side": "L", "title": "BrainEx", "sub": "Khoon jaisa mehlool"},
    {"at": 505.44, "dur": 4.6, "kind": "counter", "value": 4, "label": "GHANTE BAAD", "sub": "cells phir kaam karne lage", "side": "R", "tone": "red"},
    {"at": 510.59, "dur": 5.2, "img": "neuron", "kind": "side", "side": "L", "title": "Cells: haan · Hosh: nahi", "sub": "BRAINEX",
     "lines": ["Hosh wapas nahi", "Cells zinda jaise"], "icon": "warn", "tone": "amber"},

    # ---------- 10 DMT ----------
    {"at": 515.95, "dur": 1.1, "kind": "chapter", "num": "10", "title": "DMT theory"},
    {"at": 519.36, "dur": 7.8, "img": "dmt", "kind": "side", "side": "R", "title": "DMT", "sub": "SIRF THEORY",
     "lines": ["Marte waqt kemikal?", "Tunnel + roshni"], "icon": "question", "tone": "amber"},
    {"at": 527.55, "dur": 4.2, "kind": "fact", "label": "SABOOT", "text": "Insaanon mein:", "hi": "ABHI NAHI"},
    {"at": 532.16, "dur": 5.8, "kind": "quote", "by": "ASAL LINE KAHAN?"},

    # ---------- 11 WAPSI ----------
    {"at": 542.2, "dur": 1.3, "kind": "chapter", "num": "11", "title": "Wapsi"},
    {"at": 544.1, "dur": 4.9, "img": "bz_face", "kind": "face", "title": "87 saal ke buzurg", "sub": "Wahi recording · 2022", "side": "R"},
    {"at": 549.35, "dur": 6.4, "img": "ch_doctors", "kind": "side", "side": "L", "title": "Dr. Ajmal Zemmar", "sub": "2022 STUDY",
     "lines": ["30 sec pehle", "30 sec baad"], "icon": "brain", "tone": "teal"},
    {"at": 556.32, "dur": 3.7, "kind": "cnslam", "lines": ["WAHI MILA", "GAMMA WAVES KA UCHHAL"], "hi": "gamma uchhal", "sub": "JO CHOOHON MEIN MILA THA", "label": "87 SAAL KA MAREEZ"},
    {"at": 560.42, "dur": 4.8, "img": "memory", "kind": "full", "title": "Yaadein · khwab · dhyan", "icon": "brain", "tone": "teal"},
    {"at": 565.86, "dur": 6.8, "kind": "quote", "by": "DR. AJMAL ZEMMAR"},
    {"at": 572.99, "dur": 6.5, "kind": "fact", "label": "LEKIN", "text": "Sirf ek mareez:", "hi": "AUR RESEARCH CHAHIYE"},
]

SILENCE_HITS = [28.77, 46.75, 69.82, 188.67, 310.46, 339.13, 371.71, 432.03, 541.98]
END_AT = 579.6
DROPS = [(0.0, 0.95), (71.0, 72.35)]  # shuru ka "bhai" + "hmm" awaz
MUSIC = [
    {"at": 0, "dur": 72.0, "file": "horror-piano.mp3", "vol": 0.07},
    {"at": 71.5, "dur": 57.0, "file": "dark-unforgiven.mp3", "vol": 0.07},
    {"at": 128.0, "dur": 61.0, "file": "tech-cyberpunk-city-2.mp3", "vol": 0.065},
    {"at": 188.5, "dur": 152.0, "file": "documentary-discover.mp3", "vol": 0.08},
    {"at": 340.0, "dur": 92.5, "file": "mystery-fragments-of-bangkok.mp3", "vol": 0.08},
    {"at": 432.0, "dur": 61.5, "file": "sad-fallen.mp3", "vol": 0.09},
    {"at": 493.4, "dur": 86.6, "file": "curiosity-staring-at-night-sky.mp3", "vol": 0.08},
    {"at": 579.9, "dur": 99999, "file": "dreamy-feedback-dreams.mp3", "vol": 0.09},
]
