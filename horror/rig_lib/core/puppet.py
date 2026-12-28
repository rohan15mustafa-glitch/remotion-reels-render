"""Kathputli (Puppet): ek poore kirdar ki tasveer (ya alag hisson ki tasveerein) -> hisse + jor.
Har hissa RIGID ghoomta hai (affine), koi warp/khinchaav nahi. Palak, munh, putli = upar se banai layer, khaal nahi hilti.

rig.json (points tasveer ke px; _l = screen ka baayan):
{ "src": "nargis_khara.jpg", "key": "pink",
  "joints": {"neck":[x,y], "pelvis":[x,y], "sh_l":..,"el_l":..,"wr_l":..,"tip_l":.., same _r, "hip_l","kn_l","an_l","toe_l", same _r},
  "r": {"arm":26, "fore":24, "hand":22, "thigh":34, "shin":30, "foot":28},   # hisson ki motai (px)
  "hem": 545,                                                                # kurta/coat ka kinara: taang is se neeche
  "eyes": [[x,y,hw,hh], [x,y,hw,hh]], "iris": 9, "mouth": [x,y,w] }
Alag hisson ki files bhi chalti hain: "parts_dir": "parts/" (head.png, torso.png, arm_up_l.png ... wahi naam, poori tasveer ke naap par)."""
import json, os
import cv2, numpy as np

ORDER = ["hand_l", "fore_l", "arm_up_l", "hand_r", "fore_r", "arm_up_r", "foot_l", "shin_l", "thigh_l", "foot_r", "shin_r", "thigh_r", "head", "torso"]
BONE = dict(arm_up=("sh", "el", "arm"), fore=("el", "wr", "fore"), hand=("wr", "tip", "hand"), thigh=("hip", "kn", "thigh"), shin=("kn", "an", "shin"), foot=("an", "toe", "foot"))
# hissa -> (parent, pivot jor, pose key)
TREE = dict(torso=(None, "pelvis", "torso"), head=("torso", "neck", "head"),
            arm_up_l=("torso", "sh_l", "sh_l"), fore_l=("arm_up_l", "el_l", "el_l"), hand_l=("fore_l", "wr_l", "wr_l"),
            arm_up_r=("torso", "sh_r", "sh_r"), fore_r=("arm_up_r", "el_r", "el_r"), hand_r=("fore_r", "wr_r", "wr_r"),
            thigh_l=(None, "hip_l", "hip_l"), shin_l=("thigh_l", "kn_l", "kn_l"), foot_l=("shin_l", "an_l", "an_l"),
            thigh_r=(None, "hip_r", "hip_r"), shin_r=("thigh_r", "kn_r", "kn_r"), foot_r=("shin_r", "an_r", "an_r"))
# kaun aage (bara z = upar)
ZDEF = dict(thigh_l=1, shin_l=1.1, foot_l=1.2, thigh_r=1, shin_r=1.1, foot_r=1.2, torso=3, head=5, arm_up_l=4, fore_l=4.1, hand_l=4.2, arm_up_r=4, fore_r=4.1, hand_r=4.2)


def key_alpha(im, key="pink"):
    """pink background hatao. Kinare se jura pink = background (dheela); andar ka pink sirf jab rang bilkul background jaisa ho
    (kirdar ke PINK kapre bach jayen: Tulsi wali ghalti 2026-12-28)"""
    if im.shape[2] == 4: return im[..., 3].astype(np.float32) / 255
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
    if key == "pink":
        d = np.minimum(abs(h[..., 0] - 167), 180 - abs(h[..., 0] - 167))
        loose = np.clip((14 - d) / 5, 0, 1) * np.clip((h[..., 1] - 55) / 25, 0, 1) * np.clip((h[..., 2] - 130) / 30, 0, 1)
        corner = np.concatenate([h[:12, :12].reshape(-1, 3), h[:12, -12:].reshape(-1, 3), h[-12:, :12].reshape(-1, 3), h[-12:, -12:].reshape(-1, 3)])
        bs, bv = np.median(corner[:, 1]), np.median(corner[:, 2])
        strict = (d < 7) & (abs(h[..., 1] - bs) < 28) & (abs(h[..., 2] - bv) < 28)
        n, lb = cv2.connectedComponents((loose > .5).astype(np.uint8))
        edge = np.unique(np.r_[lb[0], lb[-1], lb[:, 0], lb[:, -1]]); edge = edge[edge > 0]
        border = np.isin(lb, edge)
        bg = np.where(border, loose, loose * strict)
    else:
        g = np.float32(key); bg = np.clip(1 - np.linalg.norm(im.astype(np.float32) - g, axis=2) / 60, 0, 1)
    a = 1 - bg
    a = cv2.morphologyEx((a > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32) * a
    return cv2.GaussianBlur(a, (0, 0), .7)


def despill(bgr, a, key=None):
    """pink kinara saaf: cartoon ki bahari lakeer kaali hoti hai, is liye kinare ke pixel kaale kar do (hara/pink jhalak nahi)"""
    f = bgr.astype(np.float32)
    ring = (a > .005) & (a < .92)
    ring |= cv2.dilate((a < .5).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (a > .005)
    f[ring] = np.minimum(f[ring], 34) * .9 + 4
    return f


def capsule(shape, p, q, r):
    m = np.zeros(shape, np.uint8)
    cv2.line(m, tuple(int(v) for v in p), tuple(int(v) for v in q), 255, int(2 * r), cv2.LINE_AA)
    cv2.circle(m, tuple(int(v) for v in p), int(r), 255, -1, cv2.LINE_AA); cv2.circle(m, tuple(int(v) for v in q), int(r), 255, -1, cv2.LINE_AA)
    return m > 127


def rot(a, c):
    """c ke gird a deg (screen par ghari ki ulti) -> 3x3"""
    M = np.eye(3); M[:2] = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), float(a), 1.); return M


class Part:
    def __init__(s, name, rgba, a):
        ys, xs = np.where(a > .01)
        if len(xs) == 0: s.img = None; return
        x0, x1, y0, y1 = max(xs.min() - 3, 0), xs.max() + 4, max(ys.min() - 3, 0), ys.max() + 4
        s.name, s.off = name, np.float32([x0, y0])
        c = rgba[y0:y1, x0:x1].astype(np.float32).copy(); c[..., 3] = a[y0:y1, x0:x1] * 255
        c[..., :3] *= c[..., 3:] / 255            # premultiplied
        s.img = c


class Puppet:
    @classmethod
    def load(cls, path):
        R = json.load(open(path, encoding="utf-8")); R["_dir"] = os.path.dirname(os.path.abspath(path)); return cls(R)

    def __init__(s, R):
        s.R = R; J = {k: np.float32(v) for k, v in R["joints"].items()}; s.J = J
        d = R["_dir"]
        src = R["src"] if os.path.isabs(R["src"]) else os.path.join(d, R["src"])
        im = cv2.imread(src, cv2.IMREAD_UNCHANGED)
        if im.shape[2] == 3 and R.get("key", "pink"): a = key_alpha(im, R.get("key", "pink")); bgr = despill(im, a)
        else: a = im[..., 3].astype(np.float32) / 255; bgr = im[..., :3].astype(np.float32)
        H_, W_ = a.shape; s.shape = a.shape
        rgba = np.dstack([bgr, a * 255]).astype(np.float32)
        own = np.zeros(a.shape, np.int16) - 1; solid = a > .03; rr = R.get("r", {})
        masks = {}
        for i, n in enumerate(ORDER):
            if n in ("head", "torso"): continue
            b, side = n[:-2], n[-1]; j0, j1, rk = BONE[b]
            m = capsule(a.shape, J[f"{j0}_{side}"], J[f"{j1}_{side}"], rr.get(rk, 26))
            if b in ("thigh", "shin", "foot") and "hem" in R: m[:int(R["hem"])] = False
            masks[n] = m
        for n in ORDER:
            if n in masks: own[(own < 0) & masks[n] & solid] = ORDER.index(n)
        ny = J["neck"][1]
        head = (own < 0) & solid & (np.arange(H_)[:, None] < ny); own[head] = ORDER.index("head")
        own[(own < 0) & solid] = ORDER.index("torso")
        s.parts = {}
        for n in ORDER:
            m = (own == ORDER.index(n)).astype(np.float32)
            par, pj, _ = TREE[n]
            if par and n != "head":                   # jor par goal topi (cap): parent ke pixel dohrao taake ghoomte waqt daraar na dikhe
                cap = np.zeros(a.shape, np.uint8); r_ = rr.get(BONE[n[:-2]][2], 26) * 1.2
                cv2.circle(cap, tuple(int(v) for v in J[pj]), int(r_), 1, -1, cv2.LINE_AA); m = np.maximum(m, (cap > 0) * solid * (own == ORDER.index(par)))
            if n == "head":
                cap = np.zeros(a.shape, np.uint8); cv2.ellipse(cap, (int(J["neck"][0]), int(ny)), (int(rr.get("neckw", 30)), 14), 0, 0, 180, 1, -1)
                m = np.maximum(m, (cap > 0) * solid)
            if n == "torso":                         # bazu ke peeche ki bharaai: SIRF dhar ki asal kinara line ke andar (kabhi bahar nahi phaile)
                arm = np.zeros(a.shape, bool)
                for sd, sg in (("l", 1), ("r", -1)):
                    am = np.isin(own, [ORDER.index(q + "_" + sd) for q in ("arm_up", "fore", "hand")])
                    if not am.any(): continue
                    ys_ = np.where(am.any(1))[0]; ya, yb = int(J["sh_" + sd][1]), int(ys_.max())
                    tor = own == ORDER.index("torso")
                    # kinara: kandhe ke jor se (bazu ki motai ka andar) seedha neeche, jahan dhar khud dikhti hai wahan us ki asal kinara
                    x_sh = J["sh_" + sd][0] + sg * rr.get("arm", 26) * .55
                    ed = {}
                    for y in range(ya, min(yb + 1, H_)):
                        xs = np.where(tor[y])[0]
                        if len(xs) and not am[y].any(): ed[y] = xs.min() if sg > 0 else xs.max()
                    ky = sorted(ed)
                    for y in range(ya, min(yb + 1, H_)):
                        if ky: xe = float(np.interp(y, [ya] + ky, [x_sh] + [ed[k] for k in ky]))
                        else: xe = x_sh
                        row = am[y]; xs_ = np.arange(W_)
                        arm[y] |= row & ((xs_ >= xe) if sg > 0 else (xs_ <= xe))
                if arm.any():
                    hole = cv2.dilate((arm | (a < .98)).astype(np.uint8), np.ones((3, 3), np.uint8))
                    src_ = np.clip(rgba[..., :3], 0, 255).astype(np.uint8)
                    fill = cv2.inpaint(src_, hole * 255, 11, cv2.INPAINT_TELEA).astype(np.float32)
                    rgba[..., :3] = np.where(arm[..., None], fill, rgba[..., :3])
                    m = np.maximum(m, arm.astype(np.float32))
            m = (m > .5).astype(np.float32)
            q_, lb, st, _ = cv2.connectedComponentsWithStats((m * (a > .03)).astype(np.uint8))      # bache reshe/tukre hatao
            if q_ > 2:
                big = st[1:, 4].max()
                for i_ in range(1, q_):
                    if st[i_, 4] < max(60, .04 * big): m[lb == i_] = 0
            if n == "torso" and arm.any():                                                    # bhare hisse ke kinare par asal jaisi kaali lakeer
                tm = ((m > 0) & (a > .3)) | arm; er = cv2.erode(tm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
                ln = tm & ~er & cv2.dilate(arm.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool) & (~solid | arm | True)
                ln &= ~cv2.erode(solid.astype(np.uint8) & ~arm.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) | arm
                rgba[ln, :3] = (22, 18, 24)
            s.parts[n] = Part(n, rgba, m * np.maximum(a, (n == "torso") * m))     # andar ke jor par blur nahi: daraar/gol lakeer na bane
        ys = np.where(solid.any(1))[0]; s.top, s.bot = float(ys.min()), float(ys.max())
        s.feet = np.float32([(J["toe_l"][0] + J["toe_r"][0]) / 2 if "toe_l" in J else J["pelvis"][0], s.bot])
        s._fc = {}

    # ---------------- chehra (upar ki layer, rigid)
    def _head_img(s, P):
        hp = s.parts["head"]; R = s.R
        eyes, gz, mo, ms = float(P.get("eyes", 1.)), P.get("gaze", (0, 0)), float(P.get("mouth", 0.)), P.get("mshape", "A")
        mood = P.get("mood", "smile")
        key = (round(eyes, 2), round(gz[0], 2), round(gz[1], 2), round(mo, 2), ms, mood)
        if key in s._fc: return s._fc[key]
        if len(s._fc) > 300: s._fc.clear()
        c = hp.img.copy(); o = hp.off
        if "eyes" in R:
            ir = R.get("iris", 9)
            for x, y, hw, hh in R["eyes"]:
                x, y = x - o[0], y - o[1]
                if abs(gz[0]) + abs(gz[1]) > .02:          # putli rigid khiske, safedi bhar do
                    X0, Y0 = int(x - hw), int(y - hh); X1, Y1 = int(x + hw + 1), int(y + hh + 1)
                    roi = c[Y0:Y1, X0:X1].copy(); m = np.zeros(roi.shape[:2], np.uint8)
                    cv2.ellipse(m, (int(x - X0), int(y - Y0)), (int(hw * .92), int(hh * .85)), 0, 0, 360, 1, -1)
                    ih = np.zeros_like(m); cv2.circle(ih, (int(x - X0), int(y - Y0)), int(ir * 1.25), 1, -1); ih &= m
                    wh = roi[(m > 0) & (ih == 0)]; white = np.median(wh, 0) if len(wh) else np.float32((235, 235, 235, 255))
                    iris = roi * ih[..., None]
                    base = roi * (1 - m[..., None]) + white * m[..., None]
                    dx, dy = gz[0] * hw * .5, gz[1] * hh * .35
                    M = np.float32([[1, 0, dx], [0, 1, dy]]); ish = cv2.warpAffine(iris, M, (roi.shape[1], roi.shape[0])); imk = cv2.warpAffine(ih.astype(np.float32), M, (roi.shape[1], roi.shape[0]))
                    imk *= m
                    c[Y0:Y1, X0:X1] = base * (1 - imk[..., None]) + ish * imk[..., None]
                if eyes < .98:                             # palak upar se neeche
                    sk = R.get("lid", None)
                    if sk is None:
                        pr = c[int(y - hh * 2.2):int(y - hh * 1.5), int(x - hw * .5):int(x + hw * .5)].reshape(-1, 4)
                        pr = pr[pr[:, 3] > 200]; sk = (np.median(pr[:, :3], 0) if len(pr) else np.float32((90, 120, 170))).tolist()
                    u = np.linspace(-1, 1, 30); yl = y - hh * 1.15 + (1 - eyes) * hh * 2.25
                    top = np.c_[x + u * hw * 1.12, y - hh * 1.25 - 0 * u]; low = np.c_[x + u * hw * 1.12, yl + (y - yl) * 0 + hh * .25 * (1 - u * u) * (1 - eyes)]
                    P_ = np.int32(np.vstack([top, low[::-1]]) * 16)
                    cv2.fillPoly(c, [P_], (*sk, 255), cv2.LINE_AA, 4)
                    cv2.polylines(c, [np.int32(low * 16)], False, (18, 14, 20, 255), max(2, int(hw / 7)), cv2.LINE_AA, 4)
        if "mouth" in R and mood != "smile":               # jazba: asal muskurahat ko khaal ke rang se dhako, nayi munh ki lakeer (rigid layer)
            x, y, w = R["mouth"]; x, y = x - o[0], y - o[1]
            pr = np.r_[c[int(y - w * .1):int(y + w * .1), int(x - w * 1.15):int(x - w * .8)].reshape(-1, 4), c[int(y - w * .1):int(y + w * .1), int(x + w * .8):int(x + w * 1.15)].reshape(-1, 4)]
            pr = pr[pr[:, 3] > 200]; sk = np.median(pr[:, :3], 0) if len(pr) else np.float32(R.get("lid", (90, 120, 170)))
            m_ = np.zeros(c.shape[:2], np.float32); cv2.ellipse(m_, (int(x), int(y)), (int(w * .78), int(w * .34)), 0, 0, 360, 1., -1, cv2.LINE_AA)
            m_ = cv2.GaussianBlur(m_, (0, 0), max(1, w / 14))[..., None] * (c[..., 3:] > 200)
            c[..., :3] = c[..., :3] * (1 - m_) + np.float32(sk) * m_
            lw = max(2, int(w / 11)); K = (24, 16, 22, 255)
            if mood == "neutral": cv2.line(c, (int((x - w * .3) * 16), int(y * 16)), (int((x + w * .3) * 16), int(y * 16)), K, lw, cv2.LINE_AA, 4)
            elif mood == "sad": cv2.ellipse(c, (int(x * 16), int((y + w * .22) * 16)), (int(w * .32 * 16), int(w * .18 * 16)), 0, 200, 340, K, lw, cv2.LINE_AA, 4)
            elif mood == "fear":
                cv2.ellipse(c, (int(x * 16), int((y + w * .04) * 16)), (int(w * .2 * 16), int(w * .15 * 16)), 0, 0, 360, (40, 22, 70, 255), -1, cv2.LINE_AA, 4)
                cv2.ellipse(c, (int(x * 16), int((y + w * .04) * 16)), (int(w * .2 * 16), int(w * .15 * 16)), 0, 0, 360, K, lw, cv2.LINE_AA, 4)
            elif mood == "angry": cv2.ellipse(c, (int(x * 16), int((y + w * .2) * 16)), (int(w * .3 * 16), int(w * .1 * 16)), 0, 195, 345, K, lw + 1, cv2.LINE_AA, 4)
        if "mouth" in R and mo > .04:                      # munh: andar ka andhera + daant, honth apni jagah
            x, y, w = R["mouth"]; x, y = x - o[0], y - o[1]
            sx, sy = dict(A=(1., 1.), E=(1.15, .55), O=(.62, 1.05), M=(.9, .12), U=(.5, .7)).get(ms, (1, 1))
            ax, ay = w * .5 * sx * (.7 + .3 * mo), w * .42 * sy * mo
            cv2.ellipse(c, (int(x * 16), int((y + ay * .35) * 16)), (int(ax * 16), int(max(ay, 1) * 16)), 0, 0, 360, (40, 22, 70, 255), -1, cv2.LINE_AA, 4)
            if ay > 3: cv2.ellipse(c, (int(x * 16), int((y - ay * .45) * 16)), (int(ax * .8 * 16), int(ay * .35 * 16)), 0, 0, 180, (225, 232, 238, 255), -1, cv2.LINE_AA, 4)
            cv2.ellipse(c, (int(x * 16), int((y + ay * .35) * 16)), (int(ax * 16), int(max(ay, 1) * 16)), 0, 0, 360, (25, 18, 30, 255), max(1, int(w / 22)), cv2.LINE_AA, 4)
        c[..., :3] = np.minimum(c[..., :3], c[..., 3:])     # premult theek
        s._fc[key] = c; return c

    # ---------------- jor ki zanjeer
    def mats(s, P):
        out = {}
        for n in ["torso", "head", "arm_up_l", "fore_l", "hand_l", "arm_up_r", "fore_r", "hand_r", "thigh_l", "shin_l", "foot_l", "thigh_r", "shin_r", "foot_r"]:
            par, pj, pk = TREE[n]
            M = out[par] if par else np.eye(3)
            out[n] = M @ rot(P.get(pk, 0.), s.J[pj])
        return out

    def joint_world(s, P, name):
        """kisi jor ki asal (pose ke baad) jagah, tasveer ke px mein"""
        M = s.mats(P); owner = dict(neck="torso", sh_l="torso", sh_r="torso", el_l="arm_up_l", wr_l="fore_l", tip_l="hand_l", el_r="arm_up_r", wr_r="fore_r", tip_r="hand_r",
                                    kn_l="thigh_l", an_l="shin_l", toe_l="foot_l", kn_r="thigh_r", an_r="shin_r", toe_r="foot_r", hip_l="torso", hip_r="torso", pelvis="torso")[name]
        p = M[owner] @ np.r_[s.J[name], 1]; return p[:2]

    def draw(s, f, P, x, y, h, flip=False, light=(1, 1, 1), shadow=.6, alpha=1., z=None):
        """f = frame float32 BGR. x,y = screen par pairon ka darmiyan; h = kirdar ki poori unchai (px)"""
        P = P or {}
        r = P.get("root", (0, 0, 0, 1)); sc = h / (s.bot - s.top) * r[3]
        Sx = -sc if flip else sc
        S = np.float32([[Sx, 0, x - Sx * s.feet[0]], [0, sc, y - sc * s.feet[1]], [0, 0, 1]])
        S = S @ np.float64([[1, 0, r[0]], [0, 1, r[1]], [0, 0, 1]]) @ rot(r[2], s.J["pelvis"])
        alpha = alpha * float(P.get("alpha", 1.))
        if shadow and alpha > 0:
            H_, W_ = f.shape[:2]; X, Y = x + r[0] * sc, y + 2; a = (s.J["toe_r"][0] - s.J["toe_l"][0] + 60) * sc * .62 if "toe_l" in s.J else 80 * sc
            lift = max(0., -r[1] * sc)
            y0, y1, x0, x1 = int(max(0, Y - a * .3)), int(min(H_, Y + a * .3)), int(max(0, X - 2 * a)), int(min(W_, X + 2 * a))
            if y1 > y0 and x1 > x0:
                yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
                g = np.exp(-(((xx - X) / max(a, 1)) ** 2 + ((yy - Y) / max(a * .12, 1)) ** 2) * 1.6) * shadow * alpha / (1 + lift / 40)
                f[y0:y1, x0:x1] *= (1 - g)[..., None]
        M = s.mats(P); zz = dict(ZDEF); zz.update(s.R.get("z", {})); zz.update(z or {}); zz.update({k[2:]: v for k, v in P.items() if k.startswith("z_")})
        L = np.float32(light)
        for n in sorted(s.parts, key=lambda q: zz.get(q, 3)):
            pt = s.parts[n]
            if pt.img is None: continue
            img = s._head_img(P) if n == "head" else pt.img
            A = (S @ M[n] @ np.float64([[1, 0, pt.off[0]], [0, 1, pt.off[1]], [0, 0, 1]]))[:2]
            hh, ww = img.shape[:2]; cr = A @ np.float64([[0, ww, 0, ww], [0, 0, hh, hh], [1, 1, 1, 1]])
            x0, y0 = np.floor(cr.min(1)).astype(int) - 2; x1, y1 = np.ceil(cr.max(1)).astype(int) + 2
            x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, f.shape[1]), min(y1, f.shape[0])
            if x1 <= x0 or y1 <= y0: continue
            A2 = A.copy(); A2[:, 2] -= (x0, y0)
            o = cv2.warpAffine(img, A2.astype(np.float32), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR if abs(sc) > .6 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT)
            a_ = o[..., 3:] / 255 * alpha
            f[y0:y1, x0:x1] = o[..., :3] * L * alpha + f[y0:y1, x0:x1] * (1 - a_)
        return f
