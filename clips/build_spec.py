"""Clip plan -> clips/<vid>.json (har tukre ka start/end word boundary par snap).
Use: python clips/build_spec.py   (remotion-reels folder se)"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (slug, hook line 1, hook line 2, [(a, b), ...])  a/b = transcript times, snap neeche hota hai
PLANS = {
    "v1212": {
        "mode": "final", "src": "FINAL_EDIT_v1212.mp4", "tag": "render-v1212",
        "clips": [
            ("intro_baap_beta", "EK BAAP APNE BETE KO", "SOORAJ SE BACHA RAHA HAI", [("Dopahar ke", "ghayab ho-jata hai", 0)]),
            ("8_minute_kisi_ko_pata_nahi", "SOORAJ GHAYAB HUA", "AUR KISI KO PATA NAHI CHALA", [("Aur yeh sab ek second", "kuch pata nahi chalta", 40), ("Aap pehle yeh samjho", "abhi raste mein hai", 63), ("Main isko 8 minute", "switch gira diya ho.", 122)]),
            ("einstein_gravity", "EINSTEIN NE YE SAWAL", "PEHLE HI SOCH LIYA THA", [("Ab kahoge roshni", "koi andaza nahi hoga", 82)]),
            ("zameen_ki_rassi_toot_gayi", "ZAMEEN KI RASSI", "TOOT JAYEGI", [("Isi lamhe zameen", "zindagi mein nahi dekhe", 144)]),
            ("subah_kabhi_nahi_aayegi", "WOH UTHENGE AUR", "SUBAH KABHI NAHI AAYEGI", [("Phone par ek", "jamne lagega", 186)]),
            ("clifton_par_barf", "KARACHI KE CLIFTON", "PAR BARF GIREGI", [("Clifton ke saahil", "par barf", 247), ("Teesra din toofan", "ban kar girti hai", 222), ("Ghar ke paani", "kitne din chalega?", 249)]),
            ("nazar_na_aane_wali_maut", "EK MAUT AISI HAI", "JO NAZAR NAHI AATI", [("Aur ek maut aisi", "aur se aayega Bhook.", 262)]),
            ("bhook_pehla_hafta", "ASAL MASLA", "BHOOK HOGA", [("Asal masla kahin", "insaanon se chhupa raha hai", 303)]),
            ("jaanwar_leningrad", "INSAAN JAANWARON KI", "TARAF MUDEGA", [("Doosra hafta Insaan", "bhook aur thand se", 347)]),
            ("woh_hissa_jis_par_baat_nahi", "WOH SACH JIS PAR", "KOI BAAT NAHI KARTA", [("Aur yahan se woh hissa", "aap aur mere jaise", 395)]),
            ("andes_plane_crash", "72 DIN BARF MEIN", "16 LOG KAISE BACHE?", [("1972 mein Andes", "nahi padosi hai", 437)]),
            ("minus_73_degree", "EK SAAL BAAD", "MINUS 73 DEGREE", [("Aasmaan bhi khamosh", "To sab khatam?", 479)]),
            ("samandar_ke_neeche_basti", "JAHAN SOORAJ KABHI", "NAHI PAHUNCHA", [("To sab khatam?", "jaane se nahi bujhta", 514)]),
            ("awara_grah", "ZAMEEN AWARA GRAH", "BAN JAYEGI", [("Ek saal baad zameen", "insaan zinda nahi hoga", 489), ("Samandar ke upar barf", "aise hi awara hain", 553)]),
            ("8_minute_hon_to_kya_karoge", "AGAR SIRF 8 MINUTE HON", "TO KYA KAROGE?", [("Batao, agar aap", "kya karoge?", 601), ("Sooraj se roshni", "abhi raste mein hai", 70), ("Zameen ko bhi", "koi andaza nahi hoga", 112), ("Main isko 8 minute", "switch gira diya ho.", 122)]),
            ("andhera_insaan_ke_andar", "SOORAJ GAYA TO", "INSAAN BHI BADAL GAYA", [("Log ek doosre", "ab hai hi nahi", 131), ("Akram bhai Bilal ka sar", "kya karoge?", 581)]),
            ("sooraj_roti_chalata_hai", "SOORAJ SIRF DIN", "NAHI DETA", [("Hamein lagta hai", "insaaniyat dono chalata hai", 590), ("Pehla hafta Paudha", "aag chahiye", 305), ("Sooraj bujhta hai", "andar bhi utarta hai", 596)]),
        ],
    },
    "v1213": {
        "mode": "aroll", "src": "FINAL_EDIT_v1213.mp4", "aroll": "v1213.mp4", "tag": "render-v1213",
        "clips": [
            ("duniya_khaali", "AGAR SAB INSAAN", "GHAIB HO JAYEIN?", [("Sochiye, aap subah", "duniya ka kya hoga?", 0)]),
            ("burj_khalifa_10_saal", "BURJ KHALIFA", "10 SAAL BAAD?", [("Lekin ek saal ke baad bhi", "khari reh sakengi?", 266), ("Das saal guzar", "apni jagah kharay honge.", 312)]),
            ("pehle_24_ghante", "PEHLE 24 GHANTE", "KYA HOGA?", [("Insaanon ke ghaib hote hi", "ghar ko mutasir karega.", 57)]),
            ("ek_hafta_jaanwar", "1 HAFTE BAAD", "JAANWARON KA KYA HOGA?", [("Ek hafta guzar", "bara asar dikhayegi.", 101)]),
            ("ek_mahina_nature", "1 MAHINE MEIN", "NATURE WAPAS AAYEGI", [("Ek mahina guzar", "bunyaad banengi.", 145)]),
            ("chhe_mahine", "6 MAHINE BAAD", "SHEHAR KAISE HONGE?", [("Chhe mahine guzar", "kharab ho chuki hogi.", 186)]),
            ("ek_saal_nuclear", "1 SAAL BAAD", "NUCLEAR PLANTS KA KYA?", [("Ek saal guzar chuka", "khari reh sakengi?", 230)]),
            ("paanch_saal", "5 SAAL BAAD", "GHAR GIRNE LAGENGE", [("Paanch saal guzar", "abhi bhi kharay honge.", 273)]),
            ("das_saal_jungle", "10 SAAL MEIN", "SHEHAR JUNGLE BAN JAYENGE", [("Das saal guzar", "sadi guzar jayegi.", 312)]),
            ("50_saal_pehchan_nahi", "50 SAAL BAAD", "APNA SHEHAR PEHCHAN NAHI PAOGE", [("Aadhi sadi", "pehchan na sake.", 351)]),
            ("100_saal", "100 SAAL BAAD", "KYA BACHEGA?", [("Ek sadi guzar chuki", "bohat lamba hota hai.", 387)]),
            ("500_saal", "500 SAAL BAAD", "SHEHAR PAANI MEIN", [("Paanch sau saal", "baqi reh gayi hogi", 425)]),
            ("1000_saal_koi_dhoonde", "1000 SAAL BAAD", "KOI HUMEIN DHOONDE TO?", [("Ek hazaar saal", "nature ka hissa ban chuke honge.", 459)]),
            ("10000_saal_chaand", "10,000 SAAL BAAD", "SIRF CHAAND PAR NISHAN", [("Das hazaar saal", "abhi mojood hon.", 488)]),
            ("earth_behtar", "KYA EARTH HAMARE BAGHAIR", "BEHTAR HAI?", [("Ab zara sochiye", "comments mein zaroor batayein.", 525)]),
            ("jaanwar_shehar_par_qabza", "KYA JAANWAR SHEHRON", "PAR QABZA KAR LENGE?", [("Kya jangli jaanwar", "qabza kar lenge?", 41), ("Lekin jungle ke jaanwaron", "azaadi se ghoom rahe honge.", 127), ("Doosri taraf jangli jaanwar ab", "azaadi se ghoom rahe hain.", 256), ("Parks ab ghane", "kamzor kar rahi hongi.", 290)]),
            ("nature_qabza", "KYA NATURE EARTH", "WAPAS LE LEGI?", [("Aur kya nature", "qabze mein le legi?", 43), ("Ab nature shehron", "bharna shuru ho gaya.", 163), ("Ab shehar jungle", "se dhak gayi hain.", 314), ("Jahan kabhi factories", "pehchan na sake.", 377)]),
        ],
    },
    "v1214": {
        "mode": "aroll", "src": "FINAL_EDIT_v1214.mp4", "aroll": "v1214.mp4", "tag": "render-v1214",
        "clips": [
            ("marte_dimagh_ki_recording", "PEHLI BAAR MARTE HUE", "DIMAGH KI RECORDING", [("Ek hospital ka", "recording ho gayi.", 0)]),
            ("7_minute_sach_ya_afwah", "MARNE KE BAAD DIMAGH", "7 MINUTE ZINDA?", [("Marne ke baad insaan", "dobara dekhta hai.", 71), ("To kya dimagh exactly", "shuru ho jata hai.", 346), ("Isi liye doctors", "bana diya.", 361)]),
            ("dil_ruka_20_second", "DIL RUKNE KE", "SIRF 20 SECOND BAAD", [("Ab ek ajeeb", "bujh gayi.", 130)]),
            ("marte_dimagh_mein_toofan", "MARTE DIMAGH MEIN", "ACHANAK TOOFAN", [("Saal 2013.", "bhi zyada thi.", 181)]),
            ("coma_ke_4_mareez", "COMA KE 4 MAREEZ", "2 MEIN YE HUA", [("Isliye 2023 mein", "film hai?", 229)]),
            ("wave_of_death", "MAUT KI LEHER", "WAVE OF DEATH", [("Phir kuch minute baad", "ja raha ho.", 295)]),
            ("neurons_foran_nahi_marte", "OXYGEN BAND HUI", "NEURONS PHIR BHI ZINDA", [("Saal 2018.", "leher uthti hai.", 268)]),
            ("cpr_ke_ek_ghante_baad", "DIL RUKA THA", "1 GHANTE BAAD BHI...", [("Saal 2023 mein", "ek ehsaas.", 377)]),
            ("maut_switch_nahi", "MAUT EK SWITCH NAHI", "DIMMER HAI", [("Iska matlab ye", "jalti rehti hai.", 416), ("Yani jab aankhein", "sun rahe hon.", 457)]),
            ("behosh_insaan_sunta_hai", "KYA BEHOSH INSAAN", "SUN SAKTA HAI?", [("Saal 2020.", "reh sakta hai.", 430)]),
            ("aakhri_awaaz", "AAKHRI WAQT MEIN", "WOH SUN RAHE HOTE HAIN?", [("Yani jab aankhein", "awaaz ho sakti hai.", 457), ("To aaj apne", "ke qabil hon.", 604)]),
            ("yale_brainex", "MAUT KE 4 GHANTE BAAD", "DIMAGH KE CELLS CHAL PADE", [("Saal 2019.", "kaam kar rahe the.", 486)]),
            ("dmt_theory", "MARTE WAQT ROSHNI", "KYUN DIKHTI HAI?", [("To sawal ye hai:", "sirf afwah?", 46), ("Ek aur theory", "Ya kahin aur?", 516)]),
            ("87_saal_ke_buzurg", "MAUT SE 30 SECOND PEHLE", "AUR 30 SECOND BAAD", [("Woh 87 saal", "research chahiye.", 544)]),
            ("science_ka_andhera_kamra", "MAUT KA RAAZ SCIENCE", "KYUN NAHI JAANTI?", [("Duniya mein har", "chal rahi thi.", 85)]),
            ("zindagi_ki_film", "ZINDAGI KI FILM", "AANKHON KE SAAMNE?", [("Dil ka daura.", "recording ho gayi.", 29), ("Aur unhe wahi", "baar chalata ho.", 556)]),
            ("flat_line_ke_peeche", "FLAT LINE KE BAAD BHI", "KUCH CHAL RAHA THA", [("Bahut arse tak", "paa rahi thin.", 168), ("Jo hua, usne", "bhi zyada thi.", 193)]),
        ],
    },
    "v1215": {
        "mode": "aroll", "src": "FINAL_EDIT_v1215.mp4", "aroll": "v1215.mp4", "tag": "render-v1215",
        "clips": [
            ("clinic_kabhi_gaye_hi_nahi", "WOH CLINIC KABHI GAYE HI NAHI", "PHIR BHI SAB YAAD THA", [("Saal 2000.", "Aaj iska jawab milega.", 0)]),
            ("deja_vu_kya_hai", "YE SAB PEHLE HO CHUKA HAI?", "98% LOGON KE SAATH HUA", [("Nayi jagah, naye", "pehle ho chuka hai.", 25), ("Is ehsaas ka", "saath hua hai.", 38)]),
            ("doctor_z_apna_mareez", "EK DOCTOR JO", "KHUD APNA MAREEZ THA", [("Pehla suraagh ek", "Diagnosis wohi nikli.", 87)]),
            ("dimagh_ka_chhota_nishan", "DIMAGH KA EK CHHOTA NISHAN", "AUR ZINDAGI REPEAT", [("Doctor Z ko mirgi", "pakad nahi paata tha.", 100), ("1894 mein Doctor", "paida kiya ja sakta hai?", 129)]),
            ("bijli_se_deja_vu", "BIJLI KA EK JHATKA", "AUR DEJA VU SHURU", [("Asal sawal yeh tha:", "entorhinal cortex kehte hain.", 146)]),
            ("dimagh_ka_chowkidar", "DIMAGH KA CHOWKIDAR", "JO GHALTI KARTA HAI", [("Naam mushkil hai,", "video game se mila.", 182)]),
            ("the_sims_deja_ville", "EK VIDEO GAME NE", "DEJA VU PAKAR LIYA", [("Iska jawab ek video", "sab se zyada hota tha.", 216)]),
            ("dost_ka_ghar", "PEHLI BAAR AAYE HO", "PHIR BHI SAB YAAD?", [("Nayi jagah, naye", "pehle ho chuka hai.", 25), ("Har cheez pehle is", "yaad ghayab.", 190), ("Ab ise apni zindagi", "dekha kahan tha.", 254)]),
            ("kya_mustaqbil_dikhta_hai", "KYA DEJA VU", "MUSTAQBIL DIKHATA HAI?", [("Lekin abhi sab se", "tukka laga rahe thay.", 274)]),
            ("dimagh_ka_dhoka", "DIMAGH AAPKO", "DHOKA DE RAHA HAI", [("Mujhe yeh bhi pata", "kya hone wala hai.", 281), ("Aap soch rahe hoge,", "jhoota ehsaas hai.", 313)]),
            ("waqt_ke_chakkar_mein", "23 SAAL KA LARKA", "WAQT KE CHAKKAR MEIN PHANSA", [("Agar yeh ehsaas shuru", "chakkar ban gaya.", 346)]),
            ("jamais_vu_test", "YE TEST ABHI KARO", "LAFZ AJNABI BAN JAYEGA", [("Ab tak humne dekha", "sochne par majboor karta hai.", 407)]),
            ("jawani_mein_zyada", "DEJA VU JAWANI MEIN", "ZYADA KYUN HOTA HAI?", [("Lekin ab aata hai", "Hum yahan kabhi nahi aaye.", 455)]),
            ("ghalti_nahi_awaaz", "DEJA VU DIMAGH KI", "GHALTI NAHI HAI", [("Is se ek zabardast", "pakde jaane ki awaaz hai.", 490)]),
            ("buzurg_ko_yaqeen_kyun", "BUZURG KO SHAK NAHI", "YAQEEN KYUN THA?", [("Saal 2000.", "Aur yeh sab ghalat tha.", 0), ("Yaad hai shuru wale", "Bas yehi farq hai.", 501)]),
            ("pichle_janam_ki_yaad", "PICHLE JANAM KI YAAD?", "YA MUSTAQBIL KI JHALAK?", [("Ab zara socho.", "soch badal dega.", 22), ("Lekin science ke liye", "pakda kaise jaye?", 75), ("To agli baar jab", "pakde jaane ki awaaz hai.", 519)]),
        ],
    },

}


def norm(t):
    return re.sub(r"[^a-z0-9-]", "", t.lower())


def find(words, phrase, near, after=None, window=12):
    ph = [norm(x) for x in phrase.split()]
    best = None
    for k in range(len(words) - len(ph) + 1):
        if after is not None and k < after:
            continue
        if [norm(w["text"]) for w in words[k:k + len(ph)]] == ph:
            d = abs(words[k]["s"] - near)
            if after is not None:
                return k
            if d <= window and (best is None or d < best[0]):
                best = (d, k)
    if best is None:
        raise SystemExit(f"phrase nahi mila: {phrase!r} @ {near}")
    return best[1]


def snap(words, sp, ep, near):
    i = find(words, sp, near)
    j = find(words, ep, near, after=i) + len(ep.split()) - 1
    s = words[i]["s"] - 0.06
    if i > 0:
        s = max(s, words[i - 1]["e"] + 0.02)
    e = words[j]["e"] + 0.15
    if j + 1 < len(words):
        e = min(e, words[j + 1]["s"] - 0.02)
    return round(max(0.0, s), 3), round(e, 3), " ".join(w["text"] for w in words[i:j + 1])


import sys
for vid, p in PLANS.items():
    if sys.argv[1:] and vid not in sys.argv[1:]:
        continue
    words = json.loads((ROOT / f"src/{vid}Caps.json").read_text(encoding="utf-8"))
    clips = []
    for n, (slug, l1, l2, segs) in enumerate(p["clips"], 1):
        rs = [snap(words, sp, ep, near) for sp, ep, near in segs]
        dur = sum(e - s for s, e, _ in rs)
        clips.append({"n": n, "slug": slug, "hook": [l1, l2], "segs": [[s, e] for s, e, _ in rs],
                      "dur": round(dur, 1), "text": [t for _, _, t in rs]})
        print(f"{vid} #{n:02d} {dur:5.1f}s {slug}")
    out = {k: v for k, v in p.items() if k != "clips"}
    out.update(vid=vid, clips=clips)
    (ROOT / f"clips/{vid}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
