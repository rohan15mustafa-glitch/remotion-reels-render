"""SAFED BACKGROUND se kaatna (user ka hukm 2026-12-21: har image prompt pure white background).
Kinare se judi safedi = background. Andar ke safed kapre (moti kaali lakeer ke andar) bache rehte hain.
python safed_cut.py <image ya folder> <naya folder>   ->  <naam>.png (BGRA)
Python se: from safed_cut import cut; rgba = cut(bgr)"""
import sys, os, glob, cv2, numpy as np


def cut(m, thr=232, sat=22, close=5):
    m = m[..., :3]; h, w = m.shape[:2]
    mn, mx = m.min(2).astype(np.int16), m.max(2).astype(np.int16)
    white = ((mn > thr) & (mx - mn < sat)).astype(np.uint8)
    ink = cv2.morphologyEx(1 - white, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))   # lakeer ke chhote chhed band
    free = (1 - ink).astype(np.uint8)
    pad = cv2.copyMakeBorder(free, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1)
    ff = np.zeros((h + 4, w + 4), np.uint8); cv2.floodFill(pad, ff, (0, 0), 2)
    bg = (pad[1:-1, 1:-1] == 2).astype(np.uint8)
    bg = cv2.dilate(bg, np.ones((3, 3), np.uint8)) & (mn > thr - 40).astype(np.uint8)        # kinare ki halki safedi bhi
    a = 1 - bg.astype(np.float32)
    lum = mn.astype(np.float32)                                                         # anti-alias: kinare par roshni se aadha alpha
    edge = cv2.dilate(bg, np.ones((3, 3), np.uint8)) & (1 - bg)
    a = np.where(edge > 0, np.clip((255 - lum) / (255 - 150), .25, 1), a)
    a = cv2.GaussianBlur(a, (3, 3), .6) * (1 - bg)
    c = m.astype(np.float32)
    c = np.where(edge[..., None] > 0, np.minimum(c, 90), c)                              # kinare ki patti ink jaisi, safed haala nahi
    return np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8)


if __name__ == "__main__":
    src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
    fs = sorted(glob.glob(os.path.join(src, "*.*"))) if os.path.isdir(src) else [src]
    for f in fs:
        m = cv2.imread(f)
        if m is None: continue
        o = cut(m); ys, xs = np.where(o[..., 3] > 20)
        if len(ys): o = o[max(0, ys.min() - 6):ys.max() + 7, max(0, xs.min() - 6):xs.max() + 7]
        cv2.imwrite(os.path.join(out, os.path.splitext(os.path.basename(f))[0] + ".png"), o); print(os.path.basename(f), o.shape)
