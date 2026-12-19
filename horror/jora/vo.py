import asyncio,edge_tts,json,os
Q=[l.split("|") for l in open("script.txt",encoding="utf-8").read().splitlines()];L=[q[:3] for q in Q];T=[q[3] for q in Q]
V=dict(R=("hi-IN-MadhurNeural","-8%","-14Hz"),S=("hi-IN-MadhurNeural","+4%","+4Hz"),H=("hi-IN-SwaraNeural","-4%","+4Hz"),D=("hi-IN-SwaraNeural","-30%","-14Hz"),U=("ur-PK-AsadNeural","-16%","-24Hz"))
os.makedirs("vo",exist_ok=True);sem=asyncio.Semaphore(6)
async def one(l,t):
    i,s,_=l;v,r,p=V[s];f=f"vo/{i}.mp3"
    if i[:3]=="10.":r="-13%"
    if i in("7.5","7.7","5.2"):r,p="+14%","+14Hz"
    if i=="7.2" or i=="7.4":r="-12%"
    if os.path.exists(f) and os.path.exists(f[:-3]+"json"):return
    async with sem:
        for k in range(6):
            try:
                ws=[];b=b""
                async for x in edge_tts.Communicate(t,v,rate=r,pitch=p,boundary="WordBoundary").stream():
                    if x["type"]=="audio":b+=x["data"]
                    elif x["type"]=="WordBoundary":ws.append((x["offset"]/1e7,x["duration"]/1e7,x["text"]))
                assert b and ws;open(f,"wb").write(b);json.dump(ws,open(f[:-3]+"json","w",encoding="utf-8"),ensure_ascii=False);return
            except Exception as e:err=e;await asyncio.sleep(2+3*k)
        raise RuntimeError(f"{i} {err!r}")
async def main():await asyncio.gather(*[one(l,t) for l,t in zip(L,T)])
asyncio.run(main());tot=0
for l,t in zip(L,T):
    w=json.load(open(f"vo/{l[0]}.json",encoding="utf-8"));tot+=w[-1][0]+w[-1][1];a,b=len(l[2].split()),len(w)
    if abs(a-b)>max(3,a*.2):print("farq",l[0],a,b)
print("kul sec",round(tot,1))
