"""lines.txt -> <id>.mp3 + <id>.json. Har line ka lehja audio_lib.styles se (rate/pitch/volume). py -3.12 vo.py [id..]"""
import asyncio, json, os, sys
sys.path.insert(0, "..")
import edge_tts
from audio_lib import styles as ST
V = dict(R=("hi-IN-MadhurNeural", -6, -10), N=("ur-PK-UzmaNeural", 2, 4), T=("ur-PK-UzmaNeural", -8, -16),
         S=("ur-PK-UzmaNeural", -18, -30), J=("ur-PK-AsadNeural", -6, -8), O=("ur-PK-UzmaNeural", -10, -10), W=("ur-PK-UzmaNeural", -6, 0))
L = []
for x in open("lines.txt", encoding="utf-8"):
    x = x.strip()
    if x and not x.startswith(("#", "PAUSE")):
        i, s, ro, t, st = x.split("|"); L.append((i, s, ro, t, st))
ONLY = set(sys.argv[1:]); sem = asyncio.Semaphore(2)

async def one(i, s, ro, t, st):
    if ONLY and i not in ONLY: return
    if not ONLY and os.path.exists(f"{i}.mp3") and os.path.exists(f"{i}.json"): return
    v, r0, p0 = V[s]; a = ST.tts_args(st, r0, p0)
    async with sem:
        for k in range(6):
            try:
                ws, b = [], b""
                async for q in edge_tts.Communicate(t, v, boundary="WordBoundary", **a).stream():
                    if q["type"] == "audio": b += q["data"]
                    elif q["type"] == "WordBoundary": ws.append((q["offset"] / 1e7, q["duration"] / 1e7, q["text"]))
                assert b and ws
                open(f"{i}.mp3", "wb").write(b); json.dump(ws, open(f"{i}.json", "w", encoding="utf-8"), ensure_ascii=False); return
            except Exception as e:
                err = e; await asyncio.sleep(2 + 3 * k)
        raise RuntimeError(f"{i} {err!r}")

async def main(): await asyncio.gather(*[one(*l) for l in L])
asyncio.run(main())
tot = sum((lambda w: w[-1][0] + w[-1][1])(json.load(open(f"{l[0]}.json", encoding="utf-8"))) for l in L)
print(len(L), "lines, sec", round(tot, 1))
