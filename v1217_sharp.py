"""v1217: chhoti tasveerein (<1800px) Lanczos se 1920 tak + halka sharpen, taake 1080p render par blur na ho. Asal file .orig mein."""
import glob, os, shutil
from PIL import Image, ImageFilter
O = "../workspace/v1217/img_orig/"; os.makedirs(O, exist_ok=True)
for f in sorted(glob.glob("public/v1217img/*.jpg")):
    im = Image.open(f).convert("RGB"); w, h = im.size
    if max(w, h) >= 1800 or os.path.exists(O + os.path.basename(f)): continue
    shutil.copy(f, O + os.path.basename(f)); k = 1920 / max(w, h)
    im.resize((round(w * k), round(h * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2)).save(f, quality=95)
    print(os.path.basename(f), w, "->", round(w * k))
