"""Aakhri Order (2026-12-29): bazu aur kamar ke beech BAND pink tukda (andhera pink) key nahi hota aur render mein pink dhabba banta hai.
Is video ke kirdaron ke kapre pink na hon tab hi chalao: py -3.12 -m rig_lib.tools.pinkfix src9/*.jpg  (andar ka pink -> background pink)"""
import sys
import cv2, numpy as np
def fix(p):
    im = cv2.imread(p); h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
    if not (abs(np.median(h[:20, :20, 0]) - 167) < 14 and np.median(h[:20, :20, 1]) > 70): return 0
    d = np.minimum(abs(h[..., 0] - 167), 180 - abs(h[..., 0] - 167))
    m = (d < 13) & (h[..., 1] > 60) & (h[..., 2] > 110)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    im[m] = np.median(im[:20, :20].reshape(-1, 3), 0); cv2.imwrite(p, im, [1, 97]); return int(m.sum())
if __name__ == "__main__":
    for p in sys.argv[1:]: fix(p)
