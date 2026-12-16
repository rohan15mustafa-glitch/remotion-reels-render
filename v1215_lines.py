"""v1215 captions: clip -> script text ('|' = ASR tukde). Timing = ASR seg + asli aawaz (cut list)."""
import json
O = json.load(open("cloudprep/v1215.order.json"))
T = {
"1_":"Saal 2000.|England ka shehar Bath.|Ek 80 saal ke retired engineer ko doctor kehta hai|ke aap memory clinic jaa kar apna check-up karwa lein.",
"2_":"Wo saaf inkaar kar dete hain.|Kehte hain,|Main wahan pehle hi ja chuka hoon.|Masla sirf ek tha.|Wo zindagi mein kabhi us clinic",
"3_":"gaye hi nahi thay.|Jab aakhirkar unki mulaqat doctor se hui,|to unhone yeh tak bata diya|ke hum pehle kahan aur kab mile thay.",
"4_":"Aur yeh sab ghalat tha.|Ab zara socho.|Yehi ehsaas,|chand second ke liye, aapko bhi hua hai.|Nayi jagah, naye log, aur achanak dil kehta hai:",
"5_":"yeh sab pehle ho chuka hai.|To yeh kya hai?|Dimagh ki kharabi?|Pichle janam ki yaad?|Ya mustaqbil ki ek jhalak?|Aaj iska jawab milega.",
"6_":"Aur wo jawab apne dimagh ke bare mein aapki soch badal dega.|Is ehsaas ka naam hai déjà vu.|French zabaan ka lafz, matlab",
"7_":"pehle se dekha hua.|1876 mein France ke ek philosophy teacher,|Émile Boirac, ka khat ek magazine mein chhapa.|Usne likha ke kabhi kabhi",
"8_":"main koi imarat ya koi chehra pehli baar dekhta hoon,|aur lagta hai ke ise to main dekh chuka hoon.|Phir 1896 mein ek French doctor,",
"9_":"Arnaud,|ne tajweez di ke is ehsaas ka naam déjà vu hi rakha jaye.|Aur yeh koi anokhi bimari nahi.|Aam andaza hai ke",
"10_":"har 100 mein se 60 se 70 log ise mehsoos kar chuke hain.|Russia ki ek university ne 25 saal tak apne medical students se",
"11_":"yehi sawal pucha.|Haal ke saalon mein 98 fisad se zyada ne kaha: haan, hamare saath hua hai.|Lekin science ke liye yeh ek darawna khwab tha.",
"12_":"Kyunke déjà vu bata kar nahi aata.|Chand second rukta hai, aur ghayab.|Na koi nishan,|na koi saboot.|To jo cheez palak jhapakte hi ghayab",
"13_":"ho jaye,|use pakda kaise jaye?|Pehla suraagh ek aise doctor se mila, jo khud apna mareez tha.|London, 1870 ki dahai. Mashhoor neurologist",
"14_":"John Hughlings Jackson ke paas ek mareez aata hai,|jo khud bhi doctor hai.|Pehchan chhupane ke liye record mein uska naam sirf|Doctor Z",
"15_":"likha jaata hai.|Doctor Z ko mirgi thi.|Lekin uske aksar daure filmon wale nahi thay,|jahan insaan zameen par gir jaata hai.",
"16_":"Wo khamosh thay.|Achanak lagta jaise koi purani yaad wapas aa rahi ho.|Magar wo yaad kya thi,|yeh wo kabhi pakad nahi paata tha.",
"17_":"Ek din to had hi ho gayi.|Doctor Z ek mareez ka muaina karne laga|ke daura aa gaya.|Jab hosh aaya,|to mareez",
"18_":"kamre mein tha hi nahi.|Baad mein pata chala ke wo muaina kar chuka hai,|aur namoniya ki diagnosis bhi likh chuka hai.",
"19_":"Use kuch yaad nahi tha!|Usne dobara check kiya. Diagnosis wohi nikli.|1894 mein Doctor Z ka inteqal ho gaya. Uske dimagh ka muaina hua.",
"20_":"Temporal lobe mein,|yani kaan ke qareeb wale hisse ki gehrai mein, ek chhota sa kharab hissa mila.|Socho zara.|Itna sa nishan,",
"21_":"aur insaan ko lagne lage ke uski zindagi repeat ho rahi hai.|Suraagh mil chuka tha.|Lekin ek mareez se baat sabit nahi hoti.|Asal sawal",
"22_":"yeh tha:|kya déjà vu|button daba kar paida kiya ja sakta hai?|Ek sadi se zyada guzar gayi.|Ab chalte hain France, saal",
"23_":"2004.|Hospital mein mirgi ke 24 mareez hain.|Surgery se pehle doctors ko pata lagana hai ke daure dimagh ke kis kone se shuru",
"24_":"hote hain.|Is ke liye dimagh mein bareek taarein daal kar halki si bijli guzari jaati hai,|aur mareez batata hai ke use kya mehsoos",
"25_":"hua.|Kul 280 baar bijli di gayi.|Aur phir kuch ajeeb hua.|Kuch mareezon ne achanak kaha,|yeh to pehle ho chuka hai!",
"26_":"Sirf ek halka sa current,|aur bilkul naya lamha purana ban gaya.|Sab se zyada déjà vu ek khaas hisse se aaya,|jise entorhinal",
"27_":"cortex kehte hain.|Naam mushkil hai, kaam aasaan hai.|Isay apni gali ka chowkidar samajh lo.|Yaadon ka bada godaam dimagh mein uske bilkul",
"28_":"saath hai, jise hippocampus kehte hain.|Har cheez pehle is chowkidar ke saamne se guzarti hai.|Uska kaam tafseel batana nahi.|Uska kaam sirf",
"29_":"itna kehna hai:|Haan bhai, yeh banda jaana pehchana hai.|Ya phir,|Isay pehle nahi dekha.|Ab agar yehi chowkidar ek ajnabi ko dekh kar",
"30_":"salaam kar de,|to?|Aapko lagega ke yeh to apna aadmi hai.|Magar godaam mein uska koi record nahi.|Bas, yehi déjà vu hai.",
"32_":"Pehchan maujood, yaad ghayab. Lekin ruko.|Aap kahoge, mere dimagh mein to koi taar nahi lagi.|To mera chowkidar ghalti kyun karta hai?|Iska jawab",
"31_":"ek video game se mila.|America ki Colorado State University mein psychologist Anne Cleary déjà vu ko lab mein qaid karna chahti thi.|To unki",
"33_":"team ne mashhoor game The Sims se ek poora virtual gaon bana diya.|Naam rakha:|Deja-ville.|Log virtual reality ka headset pehen kar is gaon",
"34_":"mein ghoomte.|Pehle wo kuch jagahein dekhte.|Phir unhe bilkul nayi jagahein dikhayi jaatin.|Lekin nayi jagahon mein ek chaal thi.|Maslan, pehle aapne",
"35_":"ek bagh dekha.|Baad mein aap ek kabaadkhane mein khade ho.|Dekhne mein koi rishta nahi.|Magar dono ka naqsha ek hi tha.|Jahan",
"36_":"bagh mein jhaadi thi,|theek wahin yahan kabaad ka dher.|Nateeja?|Jab naqsha milta tha|aur logon ko purani jagah yaad nahi aati thi,",
"37_":"tab déjà vu sab se zyada hota tha.|Ab ise apni zindagi mein rakh kar dekho.|Aap pehli baar kisi dost ke ghar jaate ho.",
"38_":"Darwaza,|baayen taraf sofa, saamne khirki,|kone mein lamp.|Aur jhatka lagta hai: main yahan aa chuka hoon! Asal mein aap yahan nahi aaye.",
"39_":"Ho sakta hai das saal pehle kisi khala ke ghar gaye ho,|jahan samaan isi tarah rakha tha.|Chowkidar ne naqsha pehchan liya.",
"40_":"Magar yeh batana bhool gaya|ke dekha kahan tha.|Lekin abhi sab se ajeeb hissa baaqi hai.|Kyunke bohot se log kehte hain,",
"41_":"Bhai,|mujhe sirf purana nahi lagta.|Mujhe yeh bhi pata hota hai|ke agle second mein kya hone wala hai.|To kya déjà vu",
"42_":"waqai mustaqbil dikhata hai?|2018 mein Anne Cleary ne is dawe ko seedha imtihan mein bitha diya.|Logon ko virtual raaston par ghumaya",
"43_":"gaya.|Baad mein naye raaste dikhaye gaye,|jinka naqsha chupke se purane raaston wala tha.|Aur theek aakhri mor se pehle,|video rok di gayi.",
"44_":"Sawal pucha gaya:|batao, agla mor kis taraf hoga?|Déjà vu ke dauran taqreeban aadhe logon ko zabardast yaqeen tha.|Mujhe pata hai!|Baayen!",
"45_":"Phir jawab check kiye gaye.|Aur nateeja tha,|sikka uchhalne ke barabar.|Jinhe mustaqbil nazar aa raha tha,|wo asal mein tukka laga rahe thay.",
"46_":"Aap soch rahe hoge,|Lekin mere saath to waqai sach hua tha.|Maine socha,|aur wohi hua.|*To 2019 mein Cleary ka ek aur tajurba",
"48_":"déjà vu wale log kehte rahe:|haan, mujhe yehi umeed thi.|Dekha dhoka?|Dimagh pehle se nahi jaanta.|Wo baad mein kehta hai ke",
"49_":"mujhe pehle se pata tha.|Bilkul us rishtedaar ki tarah jo match khatam hone ke baad kehta hai,|Maine to pehle hi bol diya tha.",
"50_":"Yani déjà vu mustaqbil ki khirki nahi.|Sirf yaqeen ka jhoota ehsaas hai.|Magar ab zara yeh socho.|Agar yeh ehsaas shuru ho,",
"51_":"aur phir kabhi band hi na ho?|Yeh kisi film ki kahani nahi.|Yeh Britain ke ek 23 saal ke naujawan ki asal zindagi hai.",
"52_":"University shuru kiye zyada arsa nahi hua tha ke use déjà vu hone laga.|Pehle kabhi kabhi.|Aur phir taqreeban har waqt.|Wo TV",
"53_":"lagata, to lagta yeh dekha hua hai.|Radio chalata,|to suna hua.|Akhbar kholta, to parha hua.|Aakhir usne yeh sab chhor diya.",
"54_":"Use lagta tha jaise wo waqt ke ek chakkar mein phans gaya ho.|Doctors ne dimagh ka MRI kiya.|EEG kiya.|Aur report?|Bilkul normal.",
"55_":"Na koi zakham, na mirgi.|Yaad-dasht ke test bhi theek.|To phir masla kya tha?|2014 mein uska case chhapa,|aur researchers ki nazar",
"56_":"ek cheez par gayi:|ghabrahat.|Yeh naujawan pehle se shadeed anxiety ka shikar tha.|Unka khayal hai ke shayad ek chakkar ban gaya.|Déjà",
"57_":"vu se ghabrahat,|aur ghabrahat se aur déjà vu.|Researchers khud kehte hain ke ek case se baat sabit nahi hoti, lekin ishara gehra hai.",
"58_":"Aur yahan ek zaroori baat.|Kabhi kabhar ka déjà vu bilkul normal hai.|Lekin agar yeh baar baar ho,|aur saath mein behoshi ya phir",
"59_":"kuch der ke liye gum ho jaana bhi ho,|to ise jinn ya jaadu mat samajhna.|Seedha doctor ke paas jaana.|Ab tak humne",
"60_":"dekha ke ajnabi cheez apni lagti hai.|Lekin iska ulta bhi hota hai.|Aur wo aap aaj hi, ghar baithe,|khud par azma sakte ho.",
"62_1":"*se karwaya.|Taqreeban ek minute baad, yani 33 baar likhne ke qareeb, ajeeb cheez shuru hui.|Lafz ajnabi lagne laga.|Jaise yeh koi lafz",
"63_9":"hi na ho.|Taqreeban 70 fisad students kam se kam ek baar sirf isi liye ruk gaye ke unhe kuch ajeeb mehsoos hua.|Ise",
"64_9":"kehte hain jamais vu.|Yani kabhi nahi dekha.|Jaani pehchani cheez, achanak anjaan.|Is tajurbe ko 2023 mein Ig Nobel Prize mila, wo inaam",
"65_e":"jo pehle hansata hai,|phir sochne par majboor karta hai.|Matlab saaf hai.|Pehchan ka ehsaas aur asal yaad, dimagh mein do alag cheezein hain.",
"66_":"Aur dono ka rishta kabhi bhi toot sakta hai.|Lekin ab aata hai wo raaz|jo poori kahani ulat deta hai.|Agar déjà vu",
"67_":"yaad-dasht ki kharabi hai,|to yeh budhape mein sab se zyada hona chahiye.|Theek?|Kyunke umar ke saath yaad-dasht kamzor hoti hai.|Magar hota",
"68_":"iska ulta hai.|Déjà vu sab se zyada 15 se 25 saal ki umar mein hota hai. Jab dimagh sab se tez hota hai.",
"69_":"Aur phir umar ke saath kam hota jaata hai.|Kharabi jawani mein zyada,|aur budhape mein kam?|Yeh kaisi kharabi hai? Scotland ke researcher",
"70_":"Akira O'Connor ki team ne lab mein déjà vu jaisi haalat paida ki,|aur dimagh ko scan kiya.|Is mein dimagh ka agla hissa",
"61_":"bhi shamil nikla,|jo takrao pakadta hai.|Is se ek zabardast khayal saamne aaya.|Déjà vu shayad ghalti nahi hai.|Yeh ghalti ka pakda jaana",
"62_7":"hai.|Chowkidar ne ghalat salaam kiya,|aur andar baithe officer ne foran kaha:|Ruko!|Hum yahan kabhi nahi aaye.|Yaad hai shuru wale buzurg?",
"63_1":"Jo kehte thay main clinic ja chuka hoon?|Researchers ke mutabiq wo aam déjà vu tha hi nahi.|Yun samjho ke dementia ne us officer ko",
"64_0":"khamosh kar diya tha.|Chowkidar ghalat salaam karta raha,|aur rokne wala koi nahi tha.|Isi liye unhe shak nahi, yaqeen tha. Aap",
"65_8":"chaunk jaate ho.|Wo nahi chaunke.|Bas yehi farq hai.|To agli baar jab kisi nayi jagah dil kahe,|yeh pehle ho chuka hai,",
"76_":"to ghabrana mat.|Bas muskura dena.|Aapka dimagh kharab nahi ho raha.|Wo apna hisaab check kar raha hai.|*Kyunke déjà vu dimagh ki",
}
SEG = json.load(open("../workspace/v1215/segs_new.json", encoding="utf8"))
LINES, DROPS = [], []
for i, n in enumerate(O):
    key = [k for k in T if n.startswith(k)]; assert len(key) == 1, (n, key)
    tx = T[key[0]].split("|"); sg = [s for s in SEG if i * 8 <= (s[0] + s[1]) / 2 < i * 8 + 8]
    assert len(tx) == len(sg), (n, len(tx), len(sg))
    for q, (t, s) in enumerate(zip(tx, sg)):
        if t[0] == "*":  # adhoora jumla: poora jumla clone bolegi
            DROPS.append((i * 8.0 if q == 0 else (sg[q - 1][1] + s[0]) / 2, (s[1] + sg[q + 1][0]) / 2 if q + 1 < len(sg) else i * 8 + 8.0)); continue
        LINES.append((s[0], s[1], t, n.split("_")[0]))
if __name__ == "__main__":
    print(len(LINES), DROPS)
    for l in LINES: print(*l[:3])
