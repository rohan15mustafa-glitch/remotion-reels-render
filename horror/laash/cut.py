"""cut/ (laptop par prep.py se kata hua) -> npy. b_* manzar 2688x1512, c_* RGBA cutout."""
import glob, os, cv2, numpy as np
for f in sorted(glob.glob("cut/*")):
    n = os.path.splitext(os.path.basename(f))[0]
    m = cv2.imread(f, -1)
    if n.startswith("b_"):
        m = cv2.resize(m[..., :3], (2688, 1512), interpolation=cv2.INTER_AREA)
    np.save(f"{n}.npy", m)
print("npy", len(glob.glob("*.npy")))
