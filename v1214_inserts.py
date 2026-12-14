# v1214: script ki jo lines video mein nahi (clip 28 nahi diya, clip 37 khaali, Yale tukda, aakhri hissa) -> clone aawaz + full tasveer
# at = RAW timeline (8.0/clip). vs = video source (sirf jab at video ke end par ho; tasveer se dhaka hota hai)
INSERTS = [
 {"at": 212.0, "key": "vo1", "text": "Dimagh ke alag alag hisse ek saath, ek taal par chalne lage. Jaise koi orchestra achanak poore zor se baj utha ho. Aur sab se hairani ki baat?",
  "hi": "दिमाग़ के अलग अलग हिस्से एक साथ, एक ताल पर चलने लगे। जैसे कोई ऑर्केस्ट्रा अचानक पूरे ज़ोर से बज उठा हो। और सब से हैरानी की बात?", "img": "orchestra", "title": "Ek saath, ek taal", "tone": "teal"},
 {"at": 276.0, "key": "vo2", "text": "jinke bachne ki koi umeed nahi thi, aur jinke ghar walon ne ilaaj band karne ka faisla kar liya tha.",
  "hi": "जिनके बचने की कोई उम्मीद नहीं थी, और जिनके घर वालों ने इलाज बंद करने का फ़ैसला कर लिया था।", "img": "icu", "title": "Koi umeed nahi", "tone": "red"},
 {"at": 504.0, "key": "vo3", "text": "Unhone qasai ki dukaan se suaron ke kate hue sar liye, maut ke chaar ghante baad. Phir un dimaghon mein ek khaas mehlool chalaya gaya,",
  "hi": "उन्होंने क़साई की दुकान से सुअरों के कटे हुए सर लिए, मौत के चार घंटे बाद। फिर उन दिमाग़ों में एक ख़ास महलूल चलाया गया,", "img": "pig", "title": "Maut ke 4 ghante baad", "tone": "red"},
 {"at": 580.0, "vs": 560.0, "key": "vo4", "text": "Phir bhi, socho. Shayad wahi poori zindagi aankhon ke saamne wali baat, sirf kahani nahi.",
  "hi": "फिर भी, सोचो। शायद वही पूरी ज़िंदगी आँखों के सामने वाली बात, सिर्फ़ कहानी नहीं।", "img": "ch_memories", "title": "Sirf kahani nahi?", "tone": "amber"},
 {"at": 580.0, "vs": 560.0, "key": "vo5", "text": "To ye hai aakhri minuton ki asal kahani. Koi jaadui 7 minute nahi, balke ek dheema safar:",
  "hi": "तो ये है आख़िरी मिनटों की असल कहानी। कोई जादुई सात मिनट नहीं, बल्कि एक धीमा सफ़र:", "img": "clock", "title": "Ek dheema safar", "tone": "amber"},
 {"at": 580.0, "vs": 560.0, "key": "vo6", "text": "pehle andhera, phir ek toofan, phir maut ki leher, aur aakhir tak jaagti hui sunne ki hiss.",
  "hi": "पहले अंधेरा, फिर एक तूफ़ान, फिर मौत की लहर, और आख़िर तक जागती हुई सुनने की हिस्स।", "img": "eegwave", "title": "Andhera · Toofan · Leher · Hiss", "tone": "teal"},
 {"at": 580.0, "vs": 560.0, "key": "vo7", "text": "Maut ek pal nahi, ek safar hai. Aur us safar ki aakhri manzil par shayad aap ko sab se pehle apni yaadein hi milengi.",
  "hi": "मौत एक पल नहीं, एक सफ़र है। और उस सफ़र की आख़िरी मंज़िल पर शायद आप को सब से पहले अपनी यादें ही मिलेंगी।", "img": "dream", "title": "Maut ek safar hai", "tone": "amber"},
 {"at": 580.0, "vs": 560.0, "key": "vo8", "text": "To aaj apne pyaron ko woh yaadein do jo aakhri lamhe mein bhi chalne ke qabil hon.",
  "hi": "तो आज अपने प्यारों को वो यादें दो जो आख़िरी लम्हे में भी चलने के क़ाबिल हों।", "img": "ch_hand", "title": "Yaadein do", "tone": "amber"},
 {"at": 580.0, "vs": 560.0, "key": "vo9", "text": "Agli video mein ek aur afwah ka sach kholenge: kya maut ke baad bhi baal aur nakhun badhte rehte hain?",
  "hi": "अगली वीडियो में एक और अफ़वाह का सच खोलेंगे: क्या मौत के बाद भी बाल और नाख़ून बढ़ते रहते हैं?", "img": "hair", "title": "Agli video", "tone": "teal"},
 {"at": 580.0, "vs": 560.0, "key": "vo10", "text": "Channel subscribe kar lo, taake woh video miss na ho.",
  "hi": "चैनल सब्सक्राइब कर लो, ताकि वो वीडियो मिस न हो।", "img": "ch_memories", "title": "Subscribe", "tone": "red", "end": True},
]
