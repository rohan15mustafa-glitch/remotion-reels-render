"""zip_raw -> src9 (naam). Sheets ko alag tasveeron mein kaat'ta hai (har tukda apne pink canvas par)."""
import glob, os, sys
sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib.core.puppet import key_alpha
Z = {int(os.path.basename(p)[:3]): p for p in glob.glob("zip_raw/*")}
ONE = {98: "kabir_khara", 95: "kabir_peeth", 92: "kabir_bike", 91: "kabir_helmet", 90: "kabir_hatheli", 89: "bunty_khara", 86: "bunty_peeth",
       82: "bunty_bike", 81: "ramzan_khara", 78: "ramzan_peeth", 75: "sonu_khara", 73: "sonu_bike", 72: "imran_khara", 69: "imran_B",
       66: "imran_close1", 65: "imran_close2", 64: "imran_haath", 63: "imran_phone", 62: "imran_lamba", 61: "imran_sil", 60: "imran_badtar",
       59: "khokha", 58: "khokha_close", 57: "khokha_subah", 56: "gali_side", 55: "sadak_side", 54: "pul", 53: "kamra", 52: "kamra_chhat", 51: "chulha",
       50: "gulmohar", 49: "gate", 48: "gate_subah", 47: "seedhi", 46: "stairwell", 45: "corridor", 44: "darwaza", 43: "jhiri", 42: "pehle_4c",
       41: "dhuan_4c", 40: "khirki", 39: "aaj_4c", 38: "naya_kamra", 37: "cu_chaabi", 36: "cu_chaabi_garam", 35: "cu_taala", 34: "cu_phone",
       33: "cu_radio", 32: "cu_chai", 31: "cu_pair", 30: "cu_visor", 29: "cu_thaila", 28: "cu_joota", 27: "cu_ghari", 26: "cu_sonu_phone",
       25: "cu_chhat_nishan", 24: "cu_missed", 23: "sc_chai", 22: "sc_thaila", 21: "sc_gate", 20: "sc_sonu_chheen", 19: "kh_sonu", 18: "sc_chhat",
       17: "sc_visor", 16: "sc_bunty_pehle", 15: "sc_bunty_ghutne", 14: "kh_bunty", 13: "sc_kheench", 12: "sc_ghaseet", 11: "sc_seedhi",
       10: "sc_chipka", 9: "kh_haath", 8: "sc_gala", 7: "sc_sukoon", 6: "sc_raakh", 5: "sc_taala_lagana", 4: "sc_call_kaat", 3: "sc_imran_order",
       2: "kh_imran_pehle", 1: "sc_aakhir", 0: "sc_ramzan"}
# sheets: naam, tukdon ki tarteeb ke naam (row-major)
SHEET = {97: ["kabir_walk_%d" % i for i in range(1, 5)], 96: ["kabir_run_%d" % i for i in range(1, 5)],
         88: ["bunty_walk_%d" % i for i in range(1, 5)], 87: ["bunty_run_%d" % i for i in range(1, 5)],
         80: ["ramzan_walk_%d" % i for i in range(1, 5)], 79: ["ramzan_run_%d" % i for i in range(1, 5)],
         94: "kabir_f", 84: "bunty_f", 77: "ramzan_f", 74: "sonu_f", 71: "imran_f", 67: "imranB_f",
         93: "kabir_s", 83: "bunty_s", 76: "ramzan_s", 70: "imran_s", 68: "imranB_s"}
W, H = 1344, 756
os.makedirs("src9", exist_ok=True); os.makedirs("sheets", exist_ok=True)
def rs(im): return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
for k, n in ONE.items(): cv2.imwrite(f"src9/{n}.jpg", rs(cv2.imread(Z[k])), [1, 95])
def pieces(im):
    a = key_alpha(im); m = (a > .1).astype(np.uint8)
    m = cv2.dilate(m, np.ones((15, 15), np.uint8))
    q, lb, st, _ = cv2.connectedComponentsWithStats(m)
    big = st[1:, 4].max(); bx = [st[i] for i in range(1, q) if st[i, 4] > .08 * big]
    return bx
for k, n in SHEET.items():
    im = rs(cv2.imread(Z[k])); bx = pieces(im)
    hs = np.median([b[3] for b in bx]); bx.sort(key=lambda b: (round((b[1] + b[3] / 2) / (hs * .8)), b[0]))
    names = n if isinstance(n, list) else [f"{n}{i + 1}" for i in range(len(bx))]
    dbg = im.copy()
    for i, (x, y, w, h, _) in enumerate(bx):
        if i >= len(names): break
        pad = 12; x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
        cv = np.full((H, W, 3), im[2, 2], np.uint8); c = im[y0:y1, x0:x1]
        s = min(1., (H - 40) / c.shape[0], (W - 40) / c.shape[1]) if isinstance(n, list) else min((H - 40) / c.shape[0], (W - 40) / c.shape[1])
        c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
        # pair/neeche ka kinara same line par (cycle ke liye): neeche se 20px upar
        oy = H - 20 - c.shape[0]; ox = (W - c.shape[1]) // 2
        cv[oy:oy + c.shape[0], ox:ox + c.shape[1]] = c
        cv2.imwrite(f"src9/{names[i]}.jpg", cv, [1, 95])
        cv2.rectangle(dbg, (x, y), (x + w, y + h), (0, 255, 255), 2); cv2.putText(dbg, names[i][-9:], (x, y + 20), 0, .6, (0, 255, 255), 2)
    cv2.imwrite(f"sheets/{k}.jpg", cv2.resize(dbg, (672, 378)))
    print(k, len(bx), "tukde")
