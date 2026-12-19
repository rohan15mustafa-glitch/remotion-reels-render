"""Kirdaron ki acting: har frame ke parameter -> rig/<k>/<k>_act.r2d.json. Waqt shot ke andar (sec)."""
import json, subprocess, sys
import numpy as np
FPS = 24
TL = dict(s1=0., s2=6.0, s3=9.4, s4=12.8, s5=17.0, s6=20.2, s7=23.8, blk=25.5, s8=26.2, end=30.8)
VO = dict(n1=1.0, n2=6.35, d1=13.65, h1=17.55, n3=26.75)


def ss(a, b, x):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


def keys(t, K):
    """K = [(t, v, andaz)]: s = naram, o = overshoot, f = jhat se, h = thehra"""
    y = np.full(len(t), float(K[0][1]))
    for (a, v0, *_), (b, v1, *m) in zip(K, K[1:]):
        i = (t >= a) & (t <= b)
        q = (t[i] - a) / (b - a)
        m = m[0] if m else "s"
        if m == "o":                         # tayyari + aage nikal kar wapas
            e = 1 - np.exp(-6.2 * q) * np.cos(7.4 * q) - .07 * np.sin(np.pi * np.clip(q / .16, 0, 1)) * (q < .16)
            e = e / (1 - np.exp(-6.2) * np.cos(7.4)) if abs(1 - np.exp(-6.2) * np.cos(7.4)) > .5 else e
        elif m == "f":
            e = 1 - (1 - q) ** 3
        elif m == "h":
            e = np.where(q < 1, 0, 1)
        else:
            e = q * q * (3 - 2 * q)
        y[i] = v0 + (v1 - v0) * e
        y[t > b] = v1
    return y


def wob(t, a, f, s):
    return a * (np.sin(2 * np.pi * f * t + s) + .6 * np.sin(2 * np.pi * f * 1.73 * t + s * 2.1)) / 1.6


def blink(t, ts, w=.2):
    y = np.ones(len(t))
    for q in ts:
        d = (t - q) / w
        y = np.minimum(y, np.where((d > 0) & (d < 1), np.abs(np.clip(d * 2.6, 0, 1) - 1) + np.clip((d - .5) * 2, 0, 1), 1))
    return y.clip(0, 1)


def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32)


def mouth(t, k, at, top=.75):
    x = load(f"vo/{k}.mp3")
    e = np.array([np.sqrt((x[max(0, int((u - at - .03) * 24000)):max(1, int((u - at + .03) * 24000))] ** 2).mean()) if 0 <= u - at < len(x) / 24000 else 0 for u in t])
    e = (e / (np.percentile(e[e > 0], 95) + 1e-6)).clip(0, 1) ** .75
    return np.convolve(e, [.2, .6, .2], "same") * top


def dadi():
    n = int((TL["s5"] - TL["s4"]) * FPS) + 2
    t = np.arange(n) / FPS
    v = VO["d1"] - TL["s4"]
    P = dict(
        AngleX=keys(t, [(0, -16), (.35, -18), (1.0, 17, "o"), (2.4, 14), (2.9, -4), (3.5, -10), (4.3, -12)]) + wob(t, 1.0, 1.1, 0),
        AngleY=keys(t, [(0, -20), (.35, -23), (.95, 6, "o"), (v + .9, 2), (v + 1.3, -8), (v + 1.8, 3), (3.4, -12), (4.3, -14)]) + wob(t, .8, 1.4, 1),
        AngleZ=keys(t, [(0, 9), (.4, 11), (1.05, -8, "o"), (2.5, -3), (3.3, 8), (4.3, 9)]) + wob(t, .7, .9, 2),
        BodyAngleX=keys(t, [(0, -3), (.45, -4), (1.2, 5, "o"), (3.0, 3), (4.3, -2)]),
        EyeBallX=keys(t, [(0, -.4), (.22, -.4), (.3, 1, "f"), (2.7, .9), (2.78, -.8, "f"), (4.3, -.9)]) + wob(t, .05, 6, 0),
        EyeBallY=keys(t, [(0, -.9), (.22, -.9), (.3, .1, "f"), (2.7, .1), (2.78, -1, "f"), (4.3, -1)]),
        BrowLY=keys(t, [(0, -.3), (.35, -.4), (.8, 1, "o"), (3.0, .6), (3.4, 1), (4.3, 1)]),
        Breath=.5 + .5 * np.sin(2 * np.pi * t * .85 - 1))
    P["BrowRY"] = P["BrowLY"] * .85
    lid = keys(t, [(0, .55), (.28, .5), (.5, 1, "f"), (4.3, 1)]) * blink(t, [.2, 1.95])
    P["EyeLOpen"] = P["EyeROpen"] = lid
    m = mouth(t, "d1", v, .62)
    P["MouthOpen"], P["MouthForm"] = m, np.clip(np.sin(t * 9) * .5, -1, 1) * (m > .05)
    return P


def hamza():
    n = int((TL["s6"] - TL["s5"]) * FPS) + 2
    t = np.arange(n) / FPS
    v = VO["h1"] - TL["s5"]
    P = dict(
        AngleX=keys(t, [(0, -8), (.12, -10), (.55, 18, "o"), (1.35, 13), (1.95, -22, "s"), (3.3, -25)]) + wob(t, 1.3, 2.3, 0),
        AngleY=keys(t, [(0, -18), (.12, -22), (.5, 12, "o"), (1.35, 6), (2.0, -24), (3.3, -28)]) + wob(t, 1.2, 2.9, 1),
        AngleZ=keys(t, [(0, 8), (.5, -9, "o"), (1.4, -5), (2.1, 12), (3.3, 14)]) + wob(t, 1., 2.6, 2),
        BodyAngleX=keys(t, [(0, 4), (.14, 6), (.6, -6, "o"), (1.5, -3), (2.2, 6), (3.3, 8)]) + wob(t, .35, 5, 0),
        EyeBallX=keys(t, [(0, 0), (.3, .9, "f"), (1.25, .8), (1.33, -.9, "f"), (3.3, -.9)]) + wob(t, .07, 7, 0),
        EyeBallY=keys(t, [(0, -.3), (.3, .2, "f"), (1.25, .1), (1.33, -1, "f"), (3.3, -1)]),
        BrowLY=keys(t, [(0, -.5), (.4, 1, "o"), (2.0, .7), (2.6, 1), (3.3, 1)]),
        Breath=.5 + .5 * np.sin(2 * np.pi * t * 1.7))
    P["BrowRY"] = P["BrowLY"]
    P["EyeLOpen"] = P["EyeROpen"] = keys(t, [(0, .25), (.1, .2), (.32, 1, "f"), (3.3, 1)]) * blink(t, [.62, 1.28], .17)
    m = mouth(t, "h1", v, .7)
    P["MouthOpen"], P["MouthForm"] = np.maximum(m, .12 * ss(2.3, 2.8, t)), np.zeros(n)
    return P


def grin():
    n = int(1.1 * FPS) + 2
    t = np.arange(n) / FPS
    P = dict(AngleX=keys(t, [(0, -14), (.16, 16, "f"), (.3, -10, "f"), (.5, 8, "f"), (1.1, 0)]) + wob(t, 2.5, 9, 0),
             AngleY=keys(t, [(0, -26), (.35, 18, "o"), (1.1, 24)]) + wob(t, 2, 8, 1),
             AngleZ=keys(t, [(0, 24), (.2, -16, "f"), (.45, 12, "f"), (1.1, -6)]),
             BodyAngleX=keys(t, [(0, 8), (.3, -8, "f"), (.7, 6), (1.1, 0)]),
             EyeBallX=wob(t, .25, 7, 0), EyeBallY=wob(t, .2, 8, 1), Breath=t * 0 + .5)
    return P


if __name__ == "__main__":
    for k, f in dict(dadi3=dadi, hamz3=hamza, grin=grin).items():
        if len(sys.argv) > 1 and k not in sys.argv[1:]:
            continue
        P = f()
        n = len(P["AngleX"])
        d = json.load(open(f"rig/{k}/{k}.r2d.json", encoding="utf-8"))
        R = {q["id"]: (q["min"], q["max"]) for q in d["parameters"]}
        d["animations"] = [dict(id="act", duration=round((n - 1) / FPS, 4), loop=False, tracks=[
            dict(target=f"param:{p}", keys=[dict(t=round(i / FPS, 4), v=round(float(np.clip(x, *R[p])), 4)) for i, x in enumerate(y)]) for p, y in P.items() if p in R])]
        for ph in d["physics"]:          # baalon ki uchhal qudrati had mein
            for o in ph.get("outputs", []):
                o["scale"] = o.get("scale", 1) * (.055 if ph["id"].startswith("att") else .3)
        json.dump(d, open(f"rig/{k}/{k}_act.r2d.json", "w", encoding="utf-8"))
        print(k, n, "frames")
