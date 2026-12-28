import sys; sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib.core.puppet import key_alpha
im = cv2.imread(sys.argv[1]); a = key_alpha(im) > .3
ys = np.where(a.any(1))[0]; print("shape", im.shape, "top", ys.min(), "bot", ys.max())
for y in range(ys.min(), ys.max() + 1, int(sys.argv[2]) if len(sys.argv) > 2 else 20):
    r = a[y].astype(np.int8); d = np.diff(np.r_[0, r, 0]); s = np.where(d == 1)[0]; e = np.where(d == -1)[0]
    print(y, [(int(p), int(q)) for p, q in zip(s, e) if q - p > 2])
