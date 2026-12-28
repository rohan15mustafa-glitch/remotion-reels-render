"""kathputli test sheet: seedha, bazu upar, kohni mod, palak band, munh khula + fear, nazar side. py -3.12 rigtest.py out.jpg naam.."""
import sys
sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib import Puppet
out = sys.argv[1]; rows = []
for n in sys.argv[2:]:
    p = Puppet.load(f"../rig_lib/chars/{n}/rig.json")
    P = [{}, {"sh_l": -70, "sh_r": 70}, {"sh_l": -150, "sh_r": 150}, {"el_l": -90, "el_r": 90, "sh_l": -20, "sh_r": 20}, {"eyes": 0., "mood": "neutral"},
         {"mouth": .9, "mood": "fear", "gaze": (.9, 0)}, {"head": 12, "torso": -4, "gaze": (-.9, .2), "mood": "sad"}]
    T = []
    for q in P:
        f = np.full((760, 520, 3), (60, 70, 80), np.float32); q.setdefault("mood", "smile")
        f = p.draw(f, q, 260, 740, 700); T.append(f)
    rows.append(np.hstack(T))
cv2.imwrite(out, np.clip(np.vstack(rows), 0, 255).astype(np.uint8), [1, 90])
