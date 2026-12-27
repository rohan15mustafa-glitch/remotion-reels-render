"""Chalne ka asal motion: har taang mein haddi (koolha, ghutna, takhna, panja), sirf CPU, numpy + opencv.
cut.py ke baad: python walk.py  -> w_<naam>_<00..>.npy (ek poora qadam chakkar). Rig walk_rig.json mein, points 1344x756 image ke.
Tareeqa Meta AnimatedDrawings jaisa (haddi + mesh), code apna hai."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
S_, G, PAD = 2, 14, 150
ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
rad = np.deg2rad

def angles(kind, ph, amp):
    """haddiyon ke asal zaviye (0 = seedha neeche, + = aage). ph 0 = panja sab se aage, pi = sab se peeche"""
    c, s = np.cos(ph), np.sin(ph)
    F = max(0., -s) ** 1.3                       # hawa mein: taang muri hui
    if kind == "front":                          # ghore ki agli taang
        U = 8 + 36 * amp * c + 14 * amp * F; L = U * .75 - 6 - 78 * amp * F; T = L - 8 - 38 * F
    elif kind == "hind":                         # pichhli
        U = -22 + 26 * amp * c - 12 * amp * F; L = 6 + 32 * amp * c + 16 * amp * F; T = L + 8 - 50 * F
    else:                                        # insaan
        U = 3 + 22 * amp * c + 12 * amp * F; L = U - 4 - 46 * amp * F; T = 78 + 14 * amp * c - 26 * amp * F
    return [U, L, T]

def legmesh(leg, off):
    J = np.float32(leg["j"]) * S_ - off; P = np.float32(leg["poly"]) * S_ - off
    x0, y0 = P.min(0) - G; x1, y1 = P.max(0) + G
    gx, gy = np.arange(x0, x1 + G, G), np.arange(y0, y1 + G, G)
    V = np.stack(np.meshgrid(gx, gy), -1).astype(np.float32)
    # har nuqta haddi ki zanjeer par kahan hai
    d = np.diff(J, axis=0); n = np.linalg.norm(d, axis=1); cum = np.r_[0, np.cumsum(n)]
    best = np.full(V.shape[:2], 1e9); arc = np.zeros(V.shape[:2])
    for i in range(len(d)):
        q = ((V - J[i]) @ d[i]) / n[i] ** 2
        qc = np.clip(q, None if i == 0 else 0, None if i == len(d) - 1 else 1)
        D = np.linalg.norm(V - J[i] - qc[..., None] * d[i], axis=2); m = D < best
        best[m] = D[m]; arc[m] = cum[i] + qc[m] * n[i]
    b0 = leg.get("root", 60); w = [1 - ss(-b0 * .3, b0, arc)] if not leg.get("loose") else [np.zeros_like(arc)]
    b = leg.get("soft", 34)
    k1, k2 = ss(cum[1] - b, cum[1] + b, arc), ss(cum[2] - b * .6, cum[2] + b * .6, arc)
    r = 1 - w[0]
    return J, V, np.stack([w[0], r * (1 - k1), r * k1 * (1 - k2), r * k1 * k2], -1).astype(np.float32)

def pose(J, V, Wt, A):
    d = np.diff(J, axis=0); src = np.degrees(np.arctan2(d[:, 0], d[:, 1])); n = np.linalg.norm(d, axis=1)
    out = V * Wt[..., :1]; p = J[0].copy()
    for i in range(3):
        a = rad(A[i] - src[i]); R = np.float32([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        out = out + Wt[..., i + 1:i + 2] * ((V - J[i]) @ R.T + p)
        p = p + n[i] * np.float32([np.sin(rad(A[i])), np.cos(rad(A[i]))])
    return out, p

def raster(tex, V, Q, shape):
    """mesh -> map -> remap. tex premultiplied"""
    hh, ww = shape; mx = np.full((hh, ww), -999, np.float32); my = mx.copy()
    al = tex[..., 3]; gh, gw = V.shape[:2]
    for i in range(gh - 1):
        for j in range(gw - 1):
            a, b = V[i, j], V[i + 1, j + 1]
            if not al[max(0, int(a[1])):max(0, int(b[1])) + 1, max(0, int(a[0])):max(0, int(b[0])) + 1].any(): continue
            for tri in (((i, j), (i, j + 1), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i + 1, j))):
                q = np.float32([Q[k] for k in tri]); v = np.float32([V[k] for k in tri])
                x0, y0 = np.floor(q.min(0)).astype(int); x1, y1 = np.ceil(q.max(0)).astype(int) + 1
                x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, ww), min(y1, hh)
                if x1 <= x0 or y1 <= y0: continue
                det = (q[1, 1] - q[2, 1]) * (q[0, 0] - q[2, 0]) + (q[2, 0] - q[1, 0]) * (q[0, 1] - q[2, 1])
                if abs(det) < 1e-3: continue
                Y, X = np.mgrid[y0:y1, x0:x1]
                l0 = ((q[1, 1] - q[2, 1]) * (X - q[2, 0]) + (q[2, 0] - q[1, 0]) * (Y - q[2, 1])) / det
                l1 = ((q[2, 1] - q[0, 1]) * (X - q[2, 0]) + (q[0, 0] - q[2, 0]) * (Y - q[2, 1])) / det; l2 = 1 - l0 - l1
                m = (l0 >= -.01) & (l1 >= -.01) & (l2 >= -.01)
                mx[y0:y1, x0:x1][m] = (l0 * v[0, 0] + l1 * v[1, 0] + l2 * v[2, 0])[m]; my[y0:y1, x0:x1][m] = (l0 * v[0, 1] + l1 * v[1, 1] + l2 * v[2, 1])[m]
    return cv2.remap(tex, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)

def pm(poly, off, shape, soft=1.2):
    m = np.zeros(shape, np.uint8); cv2.fillPoly(m, [np.int32((np.float32(poly) * S_ - off) * 16)], 255, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(m, (0, 0), soft).astype(np.float32) / 255

def layers(k, r):
    c = np.load(f"c_{k}.npy").astype(np.float32); o = np.load(f"o_{k}.npy") - PAD
    c = cv2.copyMakeBorder(c, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT); sh = c.shape[:2]
    body = c.copy(); legs = []
    for L in r["legs"]:
        t = c.copy(); t[..., 3] *= pm(L["poly"], o, sh)
        if "extend" in L:                        # coat ke neeche chhupi taang: upar ki taraf kapra dohrao
            y = int(L["extend"] * S_ - o[1]); n = L.get("ext_len", 60) * S_; b = t[y:y + n // 3].copy()
            for q in range(3): t[max(0, y - (q + 1) * len(b)):y - q * len(b)] = b[::-1] if q % 2 == 0 else b
        body[..., 3] *= 1 - pm(L.get("cut", L["poly"]), o, sh)
        t[..., :3] *= t[..., 3:] / 255; legs.append((L, t, legmesh(L, o)))
    q, l, st, _ = cv2.connectedComponentsWithStats((body[..., 3] > 25).astype(np.uint8))   # kaatne se bache tukre
    for i in range(1, q):
        if st[i, 4] < r.get("crumb", 900) and st[i, 1] + st[i, 3] / 2 > r.get("crumb_y", .6) * sh[0]: body[l == i] = 0
    body[..., :3] *= body[..., 3:] / 255
    fill = np.zeros_like(body)
    for f in r.get("fill", []):                  # taang ke peeche ka andhera (coat ka andar)
        m = pm(f["poly"], o, sh)[..., None]; fill = fill * (1 - m) + m * np.float32(f["col"] + [255])
    return o, sh, body, legs, fill

def frame(k, r, i, n, L_=None):
    o, sh, body, legs, fill = L_ or layers(k, r); u = 2 * np.pi * i / n
    out = fill.copy(); over = lambda a, b: b + a * (1 - b[..., 3:] / 255)
    feet = []
    for back in (1, 0):
        if not back: out = over(out, body)
        for L, t, (J, V, Wt) in legs:
            if bool(L.get("back")) != bool(back): continue
            A = angles(L["kind"], u + 2 * np.pi * L["ph"], r.get("amp", 1)); Q, p = pose(J, V, Wt, A); feet.append(p[1])
            x = raster(t, V, Q, sh)
            if "dark" in L: x[..., :3] *= L["dark"]
            out = over(out, x)
    # jism: oopar neeche, sar, dum, baal, coat
    Y, X = np.mgrid[0:sh[0], 0:sh[1]].astype(np.float32); mx, my = X.copy(), Y.copy()
    for s in r.get("sway", []):
        cx, cy = np.float32(s["c"]) * S_ - o; g = np.exp(-(((X - cx) / (s["r"][0] * S_)) ** 2 + ((Y - cy) / (s["r"][1] * S_)) ** 2))
        w = np.sin(u * s.get("f", 1) + s.get("p", 0) + (X * s.get("kx", 0) + Y * s.get("ky", 0)) / S_)
        mx -= g * s["a"][0] * S_ * w; my -= g * s["a"][1] * S_ * w
    my -= r.get("bob", 0) * S_ * np.sin(u * r.get("bobf", 2) + r.get("bobp", 0))
    return cv2.remap(out, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).clip(0, 255).astype(np.uint8)

def backframe(k, r, i, n):
    """peeth wala kirdar (surang ke andar chalta): baari baari ek paon uthta, ghutna camera ki taraf mur kar taang chhoti, koolhe ka jhool"""
    c = np.load(f"c_{k}.npy").astype(np.float32); o = np.load(f"o_{k}.npy") - PAD
    c = cv2.copyMakeBorder(c, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT); sh = c.shape[:2]
    c[..., :3] *= c[..., 3:] / 255
    hy, fy = r["hip"] * S_ - o[1], r["foot"] * S_ - o[1]; L = fy - hy
    a = c[..., 3]; band = a[int(fy - .45 * L):int(fy - .12 * L)]
    xs = np.where(band.sum(0) > 0)[0]; x0, x1 = xs.min(), xs.max(); cols = band[:, x0:x1 + 1].sum(0)
    m0, m1 = int(len(cols) * .3), int(len(cols) * .7); sx = x0 + m0 + int(np.argmin(cols[m0:m1]))   # dono taangon ke beech
    Y, X = np.mgrid[0:sh[0], 0:sh[1]].astype(np.float32); u = 2 * np.pi * i / n
    leg = ss(hy - .05 * L, hy + .12 * L, Y); ramp = np.clip((Y - hy) / L, 0, 1) ** 1.4
    side = ss(sx - 10, sx + 10, X)                      # 0 = baayan, 1 = daayan
    lift = r.get("lift", .09) * L
    lL, lR = max(0., np.sin(u)) ** 1.2 * lift, max(0., -np.sin(u)) ** 1.2 * lift
    up = leg * ramp * (lL * (1 - side) + lR * side)
    mx = X - r.get("sway", 4) * S_ * np.sin(u) * (1 - leg * ramp)          # koolha idhar udhar, zameen wala paon tika
    my = Y + up - 3 * S_ * abs(np.cos(u)) * (1 - leg)                       # jism: qadam ke beech oopar
    out = cv2.remap(c, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    return out.clip(0, 255).astype(np.uint8)

def job(a):
    cv2.setNumThreads(1); k, r, I, n = a
    if r.get("view") == "back":
        for i in I: np.save(f"w_{k}_{i:02d}.npy", backframe(k, r, i, n))
        return k
    L_ = layers(k, r)
    for i in I: np.save(f"w_{k}_{i:02d}.npy", frame(k, r, i, n, L_))
    return k

if __name__ == "__main__":
    R = json.load(open("walk_rig.json", encoding="utf-8")); P = min(3, os.cpu_count() or 1)
    jobs = [(k, r, list(range(p, r.get("n", 24), P)), r.get("n", 24)) for k, r in R.items() if os.path.exists(f"c_{k}.npy") and (len(sys.argv) < 2 or k in sys.argv[1:]) for p in range(P)]
    with ProcessPoolExecutor(P) as p: print("motion:", sorted(set(p.map(job, jobs))))
