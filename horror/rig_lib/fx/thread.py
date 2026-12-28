"""Putla (2026-12-29): dhaaga/sui/chingaari wale effects. Screen px mein (manzar se C.to_screen kar ke do).
hang_thread: chhat se latakta dhaaga + sire par jhoolti sui (dheere thamta). needle: chamakdar sui ki lakeer. embers: jalti cheez se upar udti chingaariyan."""
import cv2, numpy as np

def hang_thread(f, x, y0, L, t, t0, s=1.):
    a = .25 * np.sin((t - t0) * 2.2) * np.exp(-(t - t0) * .15); xe, ye = x + L * np.sin(a), y0 + L * np.cos(a)
    cv2.line(f, (int(x), int(y0)), (int(xe), int(ye)), (30, 26, 30), max(2, int(4 * s)), cv2.LINE_AA)
    cv2.line(f, (int(xe), int(ye)), (int(xe), int(ye + 46 * s)), (215, 220, 230), max(3, int(7 * s)), cv2.LINE_AA)
    return f

def needle(f, x, y, s=1., ang=-118., L=125, col=(200, 205, 215)):
    dx, dy = L * s * np.cos(np.radians(ang)), L * s * np.sin(np.radians(ang))
    cv2.line(f, (int(x), int(y)), (int(x + dx), int(y + dy)), (40, 40, 44), max(2, int(5 * s)), cv2.LINE_AA)
    cv2.line(f, (int(x), int(y)), (int(x + dx), int(y + dy)), col, max(1, int(3 * s)), cv2.LINE_AA)
    return f

def embers(f, t, t0, x, y, n=40, s=1., seed=7):
    r = np.random.default_rng(seed)
    for k in range(n):
        q = t - t0 - k * .04
        if q < 0: continue
        X_ = x + (r.uniform(-160, 160) + 30 * np.sin(q * 3 + k)) * s; Y_ = y - (r.uniform(0, 200) + q * 90) * s
        cv2.circle(f, (int(X_), int(Y_)), max(1, int(3 * s)), (60, 150, 255), -1, cv2.LINE_AA)
    return f
