"""kathputli test sheet: seedha, bazu upar, kohni mod, palak band + munh khula, nazar side, mood fear. py -3.12 rigtest.py <naam> out.jpg"""
import sys; sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib import Puppet
p = Puppet.load(f"../rig_lib/chars/pt_{sys.argv[1]}/rig.json")
P = [dict(), {"sh_l": -70, "sh_r": 70}, {"sh_l": -150, "sh_r": 150, "el_l": -10, "el_r": 10}, {"el_l": -90, "el_r": 90, "sh_l": -20, "sh_r": 20},
     {"eyes": 0, "mouth": 1., "mood": "fear"}, {"look": (1, 0), "gaze": (1, 0), "mood": "angry", "head": 8}]
T = []
for q in P:
    f = np.full((900, 700, 3), (70, 80, 90), np.float32)
    f = p.draw(f, q, 350, 860, 820, shadow=0)
    T.append(f.clip(0, 255).astype(np.uint8))
o = np.hstack(T); cv2.imwrite(sys.argv[2], o, [1, 90])
# chehra zoom
f = np.full((900, 700, 3), (70, 80, 90), np.float32); f = p.draw(f, {"eyes": 0, "mouth": 1, "mood": "fear"}, 350, 860, 820, shadow=0)
g = np.full((900, 700, 3), (70, 80, 90), np.float32); g = p.draw(g, {"mood": "neutral"}, 350, 860, 820, shadow=0)
cv2.imwrite(sys.argv[2][:-4] + "_face.jpg", np.hstack([cv2.resize(x[40:300, 200:500], None, fx=2, fy=2) for x in (f, g)]).clip(0, 255).astype(np.uint8))
