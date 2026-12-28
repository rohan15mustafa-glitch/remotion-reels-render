"""Two-bone IK: pair farsh par tikaane, haath kisi cheez par rakhne ke liye."""
import numpy as np

def two_bone(root, target, L1, L2, bend=1):
    """root/target (x,y) -> (a1, a2) deg: pehli haddi ka zaviya (0 = seedha neeche), doosri ka nisbati. bend +1/-1 ghutna/kohni ki taraf"""
    root, target = np.float64(root), np.float64(target)
    d = target - root; n = max(np.hypot(*d), 1e-6); n = np.clip(n, abs(L1 - L2) + 1e-3, L1 + L2 - 1e-3)
    base = np.degrees(np.arctan2(d[0], d[1]))                 # 0 = neeche
    c = (L1 * L1 + n * n - L2 * L2) / (2 * L1 * n); a = np.degrees(np.arccos(np.clip(c, -1, 1)))
    c2 = (L1 * L1 + L2 * L2 - n * n) / (2 * L1 * L2); b = 180 - np.degrees(np.arccos(np.clip(c2, -1, 1)))
    return base + bend * a, -bend * b
