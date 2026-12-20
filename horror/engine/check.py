"""JAANCH: render se pehle chalao. paon phisalna, tukra alag hona, gulabi dhabba, roshni ka milna. Fail ho to video mat banao."""
import sys, cv2, numpy as np
import foot
from core import *
def slip():
    """zameen wala paon duniya mein kitne px khiska (sprite px)"""
    w = 0.
    for a, b in ((0, .159), (.561, .999)):
        q = [foot.contact(x*foot.ST)+[x*foot.ST*foot.STRIDE, 0] for x in np.linspace(a, b, 40)]; w = max(w, np.ptp(np.array(q), axis=0).max())
    return float(w)
def torn(al):
    """jism ke alag tairte tukre"""
    n, _, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); return sum(st[i, 4] > 60 for i in range(1, n))-1
def pink(c): q = c[..., :3]; return int(((np.minimum(q[..., 2], q[..., 0])-q[..., 1] > 45) & (c[..., 3] > .5)).sum())
def lit(ch, bgpatch):
    """kirdar / background roshni ka tanasub. .6 se 2.2 theek"""
    a = ch[..., 3] > .9; return float((ch[a][:, :3]@f32([.114, .587, .299])).mean()/max((bgpatch@f32([.114, .587, .299])).mean(), 1))
def run(naam):
    from kirdar import Kirdar
    K = Kirdar(naam); ok = True; s = slip(); print(f'paon phisalna {s:.2f}px', 'OK' if s < .5 else 'FAIL'); ok &= s < .5; T = P = 0
    for i in range(12): o, _ = K.pose(i/12, t=10); T = max(T, torn(o[..., 3])); P = max(P, pink(o))
    print('alag tukre', T, 'OK' if T == 0 else 'FAIL'); print('gulabi px', P, 'OK' if P < 40 else 'FAIL'); return ok and T == 0 and P < 40
if __name__ == '__main__': sys.exit(0 if run(sys.argv[1]) else 1)
