"""src9 ki pink tasveerein -> c_<naam>.npy (premultiplied RGBA crop) + m_<naam>.json (bbox, pair). Background jaisi hain waisi.
rig_lib.core.puppet ka key_alpha/despill (kinare kaale, pink jhalak nahi). Cloud par workflow pehle yahi chalata hai."""
import glob, json, os, re, sys
sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib.core.puppet import key_alpha, despill

for p in sorted(glob.glob("src9/*.jpg")):
    n = os.path.basename(p)[:-4]
    im = cv2.imread(p); hsv = cv2.cvtColor(im[:20, :20], cv2.COLOR_BGR2HSV)
    if not (abs(int(np.median(hsv[..., 0])) - 167) < 14 and np.median(hsv[..., 1]) > 70):
        continue                                    # background
    a = key_alpha(im); f = despill(im, a)
    m = (a > .03).astype(np.uint8); q, lb, st, _ = cv2.connectedComponentsWithStats(m)
    if q > 2:
        big = st[1:, 4].max()
        for i in range(1, q):
            if st[i, 4] < .02 * big: a[lb == i] = 0
    ys, xs = np.where(a > .03); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    if re.search(r"_(walk|run|wb)_\d$", n): y0, y1 = 0, a.shape[0]          # cycle: poori row ki unchai, pair ek line par (size jhatka nahi)
    c = np.dstack([f[y0:y1, x0:x1] * a[y0:y1, x0:x1, None], a[y0:y1, x0:x1] * 255]).astype(np.float32)
    np.save(f"c_{n}.npy", c.astype(np.float16))
    json.dump(dict(box=[int(x0), int(y0), int(x1), int(y1)]), open(f"m_{n}.json", "w"))
print("cut ok")
