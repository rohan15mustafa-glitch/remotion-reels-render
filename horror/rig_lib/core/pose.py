"""Pose = dict. Jor ke naam -> zaviya (deg, + = ghari ki ulti), aur khaas keys:
 root=(dx,dy,rot,scale), head_view='front|3q|side|back', eyes=0..1 (1 khuli), gaze=(gx,gy) -1..1,
 mouth=0..1 (khulna), mshape='A|E|O|M|rest', brow=(-1..1), face='normal|scared|...' (chehre ki tasveer), alpha, tint.
Jor: torso, neck, head, sh_l, el_l, wr_l, sh_r, el_r, wr_r, hip_l, kn_l, an_l, hip_r, kn_r, an_r (+ extra kisi bhi naam ke)."""
ADD_KEYS = {"root"}
SET_KEYS = {"head_view", "face", "mshape", "body"}

def empty(): return {}

def add(a, b, w=1.):
    """b ko a par jodo (w wazan). zaviye jud'te, root jud'ta, baqi w>.5 par b ka"""
    o = dict(a)
    for k, v in b.items():
        if k == "root":
            r0 = o.get("root", (0, 0, 0, 1)); o["root"] = (r0[0] + v[0] * w, r0[1] + v[1] * w, r0[2] + v[2] * w, r0[3] * (1 + (v[3] - 1) * w))
        elif k in SET_KEYS or isinstance(v, str):
            if w > .5: o[k] = v
        elif k in ("eyes", "alpha"):
            o[k] = min(o.get(k, 1.), 1 - (1 - v) * w)
        elif k == "gaze":
            g = o.get("gaze", (0, 0)); o[k] = (g[0] + v[0] * w, g[1] + v[1] * w)
        elif k == "mouth":
            o[k] = max(o.get(k, 0.), v * w)
        elif isinstance(v, (int, float)):
            o[k] = o.get(k, 0.) + v * w
        else:
            if w > .5: o[k] = v
    return o

def mix(*poses):
    """kai harkatein ek saath (har ek apna wazan khud deti hai)"""
    o = {}
    for p in poses:
        if p: o = add(o, p)
    return o

def mirror(p):
    """baayan <-> daayan"""
    o = {}
    for k, v in p.items():
        n = k[:-2] + ("_r" if k.endswith("_l") else "_l") if k.endswith(("_l", "_r")) else k
        o[n] = -v if isinstance(v, (int, float)) and n != k else v
    return o

def scale(p, w):
    return add({}, p, w)
