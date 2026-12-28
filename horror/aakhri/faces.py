import glob, os, sys
sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib.core.puppet import key_alpha
Z = {int(os.path.basename(p)[:3]): p for p in glob.glob("zip_raw/*")}
G = {94: ("kabir_f", [3, 3, 3]), 84: ("bunty_f", [3, 3, 3]), 77: ("ramzan_f", [4, 4, 4]), 74: ("sonu_f", [4]), 71: ("imran_f", [4, 3]), 67: ("imranB_f", [3, 3])}
W, H = 1344, 756
for k, (n, rows) in G.items():
    im = cv2.resize(cv2.imread(Z[k]), (W, H), interpolation=cv2.INTER_AREA); a = key_alpha(im) > .1
    pr = a.any(1).astype(int); ys = np.where(np.diff(np.r_[0, pr, 0]))[0].reshape(-1, 2)
    ys = [y for y in ys if y[1] - y[0] > 40]
    if len(ys) != len(rows):   # barabar hisse
        ys = [(int(H * i / len(rows)), int(H * (i + 1) / len(rows))) for i in range(len(rows))]
    c = 0; dbg = im.copy()
    for (y0, y1), nc in zip(ys, rows):
        band = a[y0:y1]; pc = band.any(0).astype(int); xs = np.where(np.diff(np.r_[0, pc, 0]))[0].reshape(-1, 2); xs = [x for x in xs if x[1] - x[0] > 40]
        if len(xs) != nc: xs = [(int(W * i / nc), int(W * (i + 1) / nc)) for i in range(nc)]
        for x0, x1 in xs:
            c += 1; cr = im[max(0, y0 - 6):y1 + 6, max(0, x0 - 6):x1 + 6]
            s = min((H - 60) / cr.shape[0], (W - 60) / cr.shape[1]); cr = cv2.resize(cr, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
            cv = np.full((H, W, 3), im[2, 2], np.uint8); oy = H - 30 - cr.shape[0]; ox = (W - cr.shape[1]) // 2; cv[oy:oy + cr.shape[0], ox:ox + cr.shape[1]] = cr
            cv2.imwrite(f"src9/{n}{c}.jpg", cv, [1, 95]); cv2.rectangle(dbg, (x0, y0), (x1, y1), (0, 255, 255), 2); cv2.putText(dbg, str(c), (x0 + 4, y0 + 24), 0, .8, (0, 255, 255), 2)
    cv2.imwrite(f"sheets/{k}.jpg", cv2.resize(dbg, (672, 378))); print(n, c)
