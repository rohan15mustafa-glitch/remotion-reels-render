"""Timeline: shot ke andar harkaton ki list, har ek apne waqt par aaye aur jaaye.
    tl = Timeline([("walk", 0, 2.5, {}), ("hand_raise", 1.2, 3, {"side": "r"})]); pose = tl(t)"""
from .ease import window
from .pose import add

class Timeline:
    def __init__(s, items, base=("breathe", "blink", "idle", "gaze")):
        s.items = list(items); s.base = base
    def __call__(s, t, **ctx):
        from .. import motions as M
        o = {}
        for n in s.base:
            o = add(o, getattr(M, n).pose(t, **{k: v for k, v in ctx.items() if k in getattr(M, n).KW}))
        for it in s.items:
            n, t0, t1, kw = (list(it) + [{}])[:4]
            w = window(t, t0, t1, kw.get("fi", .2), kw.get("fo", .25))
            if w <= 0: continue
            m = getattr(M, n); kk = {k: v for k, v in {**ctx, **kw}.items() if k in m.KW}
            o = add(o, m.pose(t, t0=t0, t1=t1, **kk) if "t0" in m.KW else m.pose(t, **kk), w)
        return o
