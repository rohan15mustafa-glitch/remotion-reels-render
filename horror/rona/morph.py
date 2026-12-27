"""Insaan se bhoot, 2D cutout par. cut.py ke baad:
python morph.py <naam> <insaan> <bhoot> ax1,ay1,ax2,ay2 bx1,by1,bx2,by2 [frames]   (dono aankhon ke darmiyan, cutout px)
-> w_<naam>_00.. ; anim mein C/B_("<naam>", ..., mp=(0,1)). Tabdeeli aankhon se shuru ho kar phati jild ki tarah phailti hai."""
import sys
import cv2, numpy as np
PAD = 150
ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))

def main(nm, a, b, pa, pb, n=30):
    A, B = (np.load(f"c_{k}.npy").astype(np.float32) for k in (a, b)); pa, pb = (np.float32(p.split(",")).reshape(2, 2) for p in (pa, pb))
    for c in (A, B): c[..., :3] *= c[..., 3:] / 255
    h, w = A.shape[:2]; H, W = h + 2 * PAD, w + 2 * PAD; pa = pa + PAD
    A = cv2.copyMakeBorder(A, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT)
    d, e = pa[1] - pa[0], pb[1] - pb[0]; s = np.hypot(*d) / np.hypot(*e); t = np.arctan2(d[1], d[0]) - np.arctan2(e[1], e[0])
    M = np.float32([[s * np.cos(t), -s * np.sin(t), 0], [s * np.sin(t), s * np.cos(t), 0]]); M[:, 2] = pa.mean(0) - M[:, :2] @ pb.mean(0)
    B = cv2.warpAffine(B, M, (W, H), flags=cv2.INTER_AREA if s < .8 else cv2.INTER_LINEAR)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); u = np.hypot(*d)
    D = np.minimum(*[np.hypot(x - p[0], (y - p[1]) * .9) for p in pa]) / u
    r = np.random.default_rng(4); N = np.zeros((H, W), np.float32)
    for k, g in ((6, 1.), (14, .6), (34, .35), (80, .2)): N += g * cv2.resize(r.random((k, k), np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    N = (N - N.mean()) / N.std(); ridge = np.exp(-(N / .16) ** 2)                      # patli daraarein
    F = D + .34 * N; top = np.percentile(F[(A[..., 3] > 0) | (B[..., 3] > 0)], 99.8)
    for i in range(n):
        p = i / (n - 1); e_ = -1.1 + (top + 1.6) * p ** 1.7
        m = ss(0, .22, e_ - F)[..., None]; o = A * (1 - m) + B * m
        edge = np.exp(-((e_ - F) / .16) ** 2)[..., None] * np.sin(np.pi * p); cr = (ridge * ss(-1.1, 0, e_ - F))[..., None] * np.sin(np.pi * p)   # kinara kaala, aage aage daraarein
        o[..., :3] *= 1 - .62 * edge - .6 * cr * (1 - m)
        q = 5 * np.sin(np.pi * p); dx = q * np.sin(y / 37 + i * 1.9) * np.exp(-D * .5); o = cv2.remap(o, (x + dx).astype(np.float32), (y + .5 * dx).astype(np.float32), cv2.INTER_LINEAR)
        np.save(f"w_{nm}_{i:02d}.npy", o.clip(0, 255).astype(np.uint8))

if __name__ == "__main__": main(*sys.argv[1:6], *(int(v) for v in sys.argv[6:7]))
