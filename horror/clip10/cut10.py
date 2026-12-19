"""character sheet -> alag alag pose aur ek naap ke chehre. Koi warp nahi: sirf kaatna, jagah milana, uniform naap"""
import cv2, numpy as np
S = cv2.imread("up/sheet.png").astype(np.float32)


def key(m):
    b, g, r = m[..., 0], m[..., 1], m[..., 2]
    p = (np.minimum(r, b) - g) / np.maximum(r, 70)
    pb = np.median(p[p > .3])
    a = 1 - np.clip((p - .1) / (pb * .8 - .1), 0, 1)
    B = np.median(m[p > pb * .93], 0)
    c = np.clip((m - (1 - a[..., None]) * B) / np.maximum(a[..., None], .12), 0, 255)
    c[..., 0] = np.minimum(c[..., 0], c[..., 1] * 1.06 + 4)
    e = a < .97
    c[..., 2] = np.where(e, np.minimum(c[..., 2], c[..., 1] * 1.65 + 8), c[..., 2])
    n, l, st, _ = cv2.connectedComponentsWithStats((a > .35).astype(np.uint8))
    k = 1 + np.argmax(st[1:, 4])
    near = cv2.dilate((l == k).astype(np.uint8), np.ones((5, 5), np.uint8))
    return np.dstack([c, a * near * 255])


def save(n, o):
    o = o.clip(0, 255).astype(np.uint8)
    o[o[..., 3] < 3] = 0
    cv2.imwrite(n + ".png", o)
    return o


P = dict(sit=(734, 345, 886, 516), clasp=(1395, 12, 1502, 276), back=(868, 15, 1026, 292), runa=(1020, 26, 1220, 284), runb=(1184, 62, 1398, 292), laugh=(593, 10, 740, 290), point=(8, 292, 216, 518), run2=(1496, 292, 1660, 514))
out = {k: save("p_" + k, key(S[a * 4:c * 4, x * 4:y * 4])) for k, (x, a, y, c) in P.items()}
# chehre: aankhon ke beech (300,360) par
Hd = dict(calm=(8, 152, 79, 829, 1.), fear=(448, 597, 522.5, 828, 1.), yell=(598, 750, 675, 828, 1.), worry=(1160, 1300, 1231, 830.5, 1.14), tired=(1412, 1545, 1479, 838, 1.04), grin=(1300, 1412, 1354, 829, 1.14))
for k, (x0, x1, ex, ey, s) in Hd.items():
    q = key(S[736 * 4:938 * 4, x0 * 4:x1 * 4])
    q[..., :3] *= q[..., 3:] / 255
    M = np.float32([[s, 0, 300 - (ex - x0) * 4 * s], [0, s, 360 - (ey - 736) * 4 * s]])
    o = cv2.warpAffine(q, M, (600, 840), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC).clip(0, 255)
    Y, X = np.mgrid[0:840, 0:600]
    o[(Y > 672) & (np.abs(X - 300) > 168)] = 0
    a = o[..., 3:] / 255
    o[..., :3] = o[..., :3] / np.maximum(a, .02)
    out[k] = save("h_" + k, o)
b = key(cv2.imread("up/body.png").astype(np.float32))         # 16x, asal (24,8) se
b[:int((62.5 - 8) * 16)] = 0
b = cv2.resize(b, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
out["body"] = save("p_body", b)
T = []
for k, o in out.items():
    a = o[..., 3:] / 255.
    m = (o[..., :3] * a + np.float32((150, 170, 110)) * (1 - a)).astype(np.uint8)
    f = 330 / m.shape[0]
    m = cv2.resize(m, (int(m.shape[1] * f), 330), interpolation=cv2.INTER_AREA)
    T.append(cv2.copyMakeBorder(m, 0, 0, 0, max(0, 360 - m.shape[1]), cv2.BORDER_CONSTANT)[:, :360])
T += [T[0] * 0] * (-len(T) % 5)
cv2.imwrite("sprites.jpg", np.vstack([np.hstack(T[i:i + 5]) for i in range(0, len(T), 5)]))
