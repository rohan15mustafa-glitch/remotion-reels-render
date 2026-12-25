"""Kirdar ki 10-pose sheet (pink background, 2 qataar x 5) -> har pose alag pink image, taake cut.py waisa hi chale.
src9/<naam>_sheet.jpg  ->  src9/<naam>_<pose>.jpg (1344x756, figure neeche beech mein).  python sheet.py
Pose tarteeb (prompt mein bhi yahi): 1 khara 2 chalna (side, daayen) 3 peeth (andar chalta) 4 daurna 5 dara 6 cheekh 7 mudna (kandhe se peeche dekhna) 8 hamla 9 zakhmi 10 gussa"""
import glob, os
import cv2, numpy as np
POSES = "khara chalna peeth daurna dara cheekh mudna hamla zakhmi gussa".split()

def split(p):
    m = cv2.imread(p); B = np.median(np.r_[m[:8].reshape(-1, 3), m[-8:].reshape(-1, 3)], 0)
    fg = (np.linalg.norm(m.astype(np.float32) - B, axis=2) > 60).astype(np.uint8)
    for cl, dl in ((15, 9), (9, 5), (5, 3), (3, 1)):      # jore hue pose ho to kam jorna
        g = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((cl, cl), np.uint8))
        n, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(g, np.ones((dl, dl), np.uint8)))
        box = [st[i, :4] for i in range(1, n) if st[i, 4] > fg.size * .004]
        if len(box) >= 10:
            break
    if len(box) < 10:          # aakhri hal: 2 x 5 ka seedha grid
        H_, W_ = fg.shape; box = [np.array([c * W_ // 5, r * H_ // 2, W_ // 5, H_ // 2]) for r in range(2) for c in range(5)]
    assert len(box) >= 10, f"{p}: sirf {len(box)} pose mile (10 chahiye)"
    box = sorted(box, key=lambda b: -b[2] * b[3])[:10]
    rows = sorted(box, key=lambda b: b[1] + b[3] / 2); top, bot = rows[:5], rows[5:]
    box = sorted(top, key=lambda b: b[0]) + sorted(bot, key=lambda b: b[0])
    base = os.path.basename(p)[:-len("_sheet.jpg")]
    for name, (x, y, w, h) in zip(POSES, box):
        c = m[max(0, y - 6):y + h + 6, max(0, x - 6):x + w + 6]
        s = min(700 / c.shape[0], 1200 / c.shape[1]); c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)
        out = np.full((756, 1344, 3), B, np.uint8); oy, ox = 740 - c.shape[0], (1344 - c.shape[1]) // 2
        out[oy:oy + c.shape[0], ox:ox + c.shape[1]] = c
        cv2.imwrite(f"src9/{base}_{name}.jpg", out, [1, 96])
    print(base, "->", len(box), "pose")

if __name__ == "__main__":
    for p in sorted(glob.glob("src9/*_sheet.jpg")): split(p)
