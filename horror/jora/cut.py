"""up/*.jpg (4x saaf) -> sp/*.png. Sheet se pose aur ek jagah milaye hue chehre. Kuch khincha nahi jata: sirf kaatna."""
import os, sys, cv2, numpy as np
os.makedirs("sp", exist_ok=True)
Z = 4
PX = dict(std=[66, 152, 225, 287, 356, 445, 563, 662, 765, 850, 930, 1010, 1092, 1180, 1280])
SHEET = dict(
    sameer=dict(y=(56, 316), x=PX["std"], n="front q left right back walk run stepb hands lookb sit cover frozen tape phone".split(),
                hy=(552, 730), hx=85, dx=107, hn="neu smi fear yell worry cry angry sus shut talk oo tired".split(), eye=(85, 625, 34, 9.5), mouth=(85, 659, 20, 13), neck=(66, 109), hneck=684, r=2.7),
    ustad=dict(y=(56, 316), x=PX["std"], n="front q left right back walk run stepb hands lookb sit cover frozen sew weep".split(),
               hy=(554, 730), hx=85, dx=107, hn="neu smi fear yell worry cry angry sus shut talk oo tired".split(), eye=(85, 626, 34, 10), mouth=(85, 659, 15, 10), neck=(66, 110), hneck=684, r=2.7),
    hina=dict(y=(52, 326), x=[75, 158, 236, 300, 376, 470, 585, 685, 778, 868, 950, 1025, 1107, 1187, 1275], n="front q left right back walk run stepb hands lookb sit cover frozen listen phone".split(),
              hy=(584, 722), hx=84, dx=107, hn="neu smi fear yell worry cry angry sus shut talk oo tired".split(), eye=(82, 643, 30, 10), mouth=(82, 672, 14, 9.5), neck=(75, 110), hneck=688, r=2.35),
    dulhan=dict(y=(62, 312), x=[66, 155, 228, 285, 357, 445, 560, 662, 765, 845, 925, 1010, 1097, 1190, 1278], n="front q left right back walk run stepb tiltr arms sit raise still tilt clasp".split(),
                hy=(562, 724), hx=82, dx=107.2, hn="neu smi grin sidel sider shut tear cry talk tiltf black crack".split(), eye=(82, 629, 32, 9.5), mouth=(80, 660, 13, 8), neck=(66, 117), hneck=690, r=2.75),
    bride=dict(y=(118, 324), x=[67, 148, 220, 290, 360, 447, 545, 640, 722, 790, 868, 937, 1006, 1110, 1212, 1283], n="front q left right back walk run stepb hands lookb sit cover frozen sofa turn tilt".split(),
               hy=(568, 726), hx=85, dx=106.6, hn="neu smi cold grin shut cry tear black bgrin talk side terror".split(), eye=(85, 630, 32, 10), mouth=(84, 657, 14, 9), neck=(67, 168), hneck=692, r=2.8))
PROP = dict(sameer=dict(hside=(1085, 425), pad=(1275, 430)), ustad=dict(hside=(1085, 430), bhand=(730, 440)), hina=dict(hside=(1055, 430), burn=(822, 455), hbackh=(1155, 460)), dulhan=dict(hside=(1085, 435), bhand=(728, 440), palm=(885, 382), burn=(888, 472)), bride=dict(hside=(1040, 440), palm=(842, 450)))
kk = lambda: None


def key(m, pick=None, all_=False):
    m = m.astype(np.float32)
    b, g, r = m[..., 0], m[..., 1], m[..., 2]
    p = (np.minimum(r, b) - g) / np.maximum(r, 70)
    pb = np.median(p[p > .3])
    a = 1 - np.clip((p - .12) / (pb * .8 - .12), 0, 1)
    B = np.median(m[p > pb * .93], 0)
    c = np.clip((m - (1 - a[..., None]) * B) / np.maximum(a[..., None], .12), 0, 255)
    near = cv2.dilate((a < .5).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    e = near & (p > .05)
    c[..., 0] = np.where(e, np.minimum(c[..., 0], c[..., 1] * 1.05 + 4), c[..., 0])
    c[..., 2] = np.where(e, np.minimum(c[..., 2], c[..., 1] * 1.5 + 8), c[..., 2])
    if not all_:
        n, l, st, _ = cv2.connectedComponentsWithStats((a > .35).astype(np.uint8))
        if pick:
            x, y = pick
            w = l[max(0, y - 60):y + 60, max(0, x - 40):x + 40]
            q = np.bincount(w[w > 0].ravel(), minlength=n)
            k = int(np.argmax(q)) if q.sum() else 1 + int(np.argmax(st[1:, 4]))
        else:
            k = 1 + int(np.argmax(st[1:, 4]))
        a = a * cv2.dilate((l == k).astype(np.uint8), np.ones((5, 5), np.uint8))
    return np.dstack([c, a * 255])


def save(n, o, crop=True):
    o = o.clip(0, 255).astype(np.uint8)
    o[o[..., 3] < 4] = 0
    if crop:
        ys, xs = np.where(o[..., 3] > 20)
        o = o[max(0, ys.min() - 4):ys.max() + 5, max(0, xs.min() - 4):xs.max() + 5]
    cv2.imwrite(f"sp/{n}.png", o, [cv2.IMWRITE_PNG_COMPRESSION, 2])
    return o


def up2(m):
    import onnxruntime as ort
    s = up2.s = getattr(up2, "s", None) or ort.InferenceSession("anime6b.onnx", providers=["CPUExecutionProvider"])
    h, w = m.shape[:2]
    T, P = 128, 16
    a = cv2.copyMakeBorder(m, P, P + T, P, P + T, cv2.BORDER_REFLECT).astype(np.float32)[..., ::-1] / 255
    R = np.zeros((h * 4, w * 4, 3), np.uint8)
    for y in range(0, h, T):
        for x in range(0, w, T):
            r = s.run(None, {"input": a[y:y + T + 2 * P, x:x + T + 2 * P].transpose(2, 0, 1)[None].copy()})[0][0].transpose(1, 2, 0)[4 * P:4 * (P + T), 4 * P:4 * (P + T), ::-1]
            R[y * 4:(y + T) * 4, x * 4:(x + T) * 4] = (r.clip(0, 1) * 255).round().astype(np.uint8)[:min(T, h - y) * 4, :min(T, w - x) * 4]
    return R


def one(ch):
    C, S, out = SHEET[ch], cv2.imread(f"up/s_{ch}.jpg"), []
    PK = np.median(S[:40, :400].reshape(-1, 3), 0)

    def only(n):                                             # jo do pose aapas mein jure hue hain
        q = S.copy()
        if ch == "hina" and n == "sit":
            q[:178 * Z], q[:, 1003 * Z:], q[178 * Z:238 * Z, 985 * Z:] = PK, PK, PK
        elif ch == "hina" and n == "cover":
            q[:, :986 * Z], q[186 * Z:, :1001 * Z] = PK, PK
        elif ch == "bride" and n == "sofa":
            q[:, :1037 * Z], q[:203 * Z, :1060 * Z] = PK, PK
        else:
            return S
        return q
    y0, y1 = C["y"]
    X = C["x"]
    for i, (n, x) in enumerate(zip(C["n"], X)):
        a, b = max(0, x - 110), min(1344, x + 110)
        o = key(only(n)[y0 * Z:y1 * Z, a * Z:b * Z], ((x - a) * Z, (170 if n not in ("sit",) else 250) * Z - y0 * Z if ch != "bride" else ((215 if n != "sit" else 265) - y0) * Z))
        out.append((n, save(f"{ch}_{n}", o)))
    for n, (x, y) in PROP[ch].items():
        a, b, c, d = max(0, x - 62), min(1344, x + 62), y - 95, y + 95
        out.append((n, save(f"{ch}_{n}", key(S[c * Z:d * Z, a * Z:b * Z], ((x - a) * Z, (y - c) * Z)))))
    # chehre
    hy0, hy1 = C["hy"]
    W2, ref = 53, None
    for i, n in enumerate(C["hn"]):
        cx = C["hx"] + C["dx"] * i
        a = int(round((cx - W2 - 5) * Z))
        raw = S[hy0 * Z:hy1 * Z, max(0, a):a + (2 * W2 + 10) * Z]
        if a < 0:
            raw = cv2.copyMakeBorder(raw, 0, 0, -a, 0, cv2.BORDER_REPLICATE)
        g = cv2.cvtColor(raw, cv2.COLOR_BGR2GRAY)
        hh = int((C["eye"][1] - hy0 - 12) * Z)                 # baal aur maathe ka hissa: har chehre mein ek jaisa
        dx = dy = 0
        if ref is None:
            ref = g[:hh + 60].copy()
        else:
            t = ref[24:hh, 60:-60]
            r = cv2.matchTemplate(g[:hh + 60], t, cv2.TM_CCOEFF_NORMED)
            _, v, _, (mx, my) = cv2.minMaxLoc(r)
            if v > .45:
                dx, dy = mx - 60, my - 24
            if ch == "hina" and n == "tired":
                dx, dy = -15, 26
            print(ch, n, dx, dy, round(v, 2))
        M = np.float32([[1, 0, -dx], [0, 1, -dy]])
        raw = cv2.warpAffine(raw, M, (raw.shape[1], raw.shape[0]), borderMode=cv2.BORDER_REPLICATE)
        k = raw[:, 5 * Z:-5 * Z]
        o = key(k, (k.shape[1] // 2, k.shape[0] // 2))
        out.append((n, save(f"h_{ch}_{n}", o, False)))
    # qareeb wale scene ka jism: 16x
    nx, ny = C["neck"]
    a, b, c, d = max(0, nx - 62), nx + 62, ny - 6, ny + 110
    o = key(up2(S[c * Z:d * Z, a * Z:b * Z]), ((nx - a) * 16, 50 * 16))
    o = cv2.resize(o, None, fx=.625, fy=.625, interpolation=cv2.INTER_AREA)       # 10x
    save(f"b_{ch}", o, False)
    out.append(("jism", o.clip(0, 255).astype(np.uint8)))
    return ch, out


def mons(n):
    m = cv2.imread(f"up/{n}.jpg")
    o = key(m)
    if max(o.shape[:2]) > 3400:
        o = cv2.resize(o, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)
    return "bhoot", [(n, save(n, o))]


def grid(R, f):
    T = []
    for ch, L in R:
        for n, o in L:
            a = o[..., 3:] / 255.
            m = (o[..., :3] * a + np.float32((120, 170, 110)) * (1 - a)).astype(np.uint8)
            k = min(250 / m.shape[0], 230 / m.shape[1])
            m = cv2.resize(m, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
            m = cv2.copyMakeBorder(m, 20, 250 - m.shape[0], 0, 232 - m.shape[1], cv2.BORDER_CONSTANT)
            cv2.putText(m, f"{ch[:3]} {n}", (3, 15), 0, .5, (0, 255, 255), 1, cv2.LINE_AA)
            T.append(m)
    T += [T[0] * 0] * (-len(T) % 15)
    cv2.imwrite(f, np.vstack([np.hstack(T[i:i + 15]) for i in range(0, len(T), 15)]), [1, 85])


if __name__ == "__main__":
    R = [one(c) for c in SHEET]
    R2 = [mons(n) for n in ("m_full", "m_ceil", "m_grin", "m_jaw", "m_arm", "m_walk")]
    grid(R, "grid1.jpg")
    T = []
    for _, L in R2:
        n, o = L[0]
        a = o[..., 3:] / 255.
        m = (o[..., :3] * a + np.float32((120, 170, 110)) * (1 - a)).astype(np.uint8)
        k = 620 / max(m.shape[:2])
        m = cv2.resize(m, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        m = cv2.copyMakeBorder(m, 0, 640 - m.shape[0], 0, 640 - m.shape[1], cv2.BORDER_CONSTANT)
        cv2.putText(m, f"{n} {o.shape[1]}x{o.shape[0]} k={k:.4f}", (4, 634), 0, .55, (0, 255, 255), 1, cv2.LINE_AA)
        T.append(m)
    cv2.imwrite("grid2.jpg", np.vstack([np.hstack(T[:3]), np.hstack(T[3:])]), [1, 88])
