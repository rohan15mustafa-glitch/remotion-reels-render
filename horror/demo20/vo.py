import asyncio, edge_tts, json
V=dict(A=("ur-PK-UzmaNeural","+4%","+6Hz"),H=("ur-PK-AsadNeural","+2%","+6Hz"),D=("hi-IN-SwaraNeural","+7%","-22Hz"))
L=[("1","A","حمزہ! دروازہ کھولو بیٹا!","Hamza! Darwaza kholo beta!"),
("2","H","امی؟ آپ باہر ہیں؟","Ammi? Aap bahar hain?"),
("3","D","मत खोलना बेटा... वो तेरी अम्मी नहीं है।","Mat kholna beta... woh teri Ammi nahi hai."),
("4","A","بیٹا، اندر کس سے بات کر رہے ہو؟","Beta, andar kis se baat kar rahe ho?"),
("5","A","دادی کو تو مرے ہوئے دس سال ہو گئے!","Dadi ko to mare hue das saal ho gaye!"),
("6","H","دادی...؟","Dadi...?"),
("7","D","दरवाज़ा... बंद है।","Darwaza... band hai.")]
async def one(i,s,t,ro):
    v,r,p=V[s]
    for k in range(5):
        try:
            b=b"";ws=[]
            async for x in edge_tts.Communicate(t,v,rate=r,pitch=p,boundary="WordBoundary").stream():
                if x["type"]=="audio":b+=x["data"]
                elif x["type"]=="WordBoundary":ws.append((x["offset"]/1e7,x["duration"]/1e7))
            open(f"vo/{i}.mp3","wb").write(b);return dict(id=i,s=s,ro=ro,w=ws)
        except Exception as e:err=e;await asyncio.sleep(2)
    raise err
async def m():return await asyncio.gather(*[one(*l) for l in L])
R=asyncio.run(m());json.dump(R,open("vo/lines.json","w"))
for r in R:print(r["id"],round(r["w"][0][0],2),round(sum(r["w"][-1]),2),r["ro"])
