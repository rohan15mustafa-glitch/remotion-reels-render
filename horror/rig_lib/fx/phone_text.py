"""Aakhri Order (2026-12-29): phone ki khaali screen (insert tasveer) par likhai, ek ek line ubharti (order, missed call, naam).
from rig_lib.fx.phone_text import phone  ->  act = phone(["Flat 4-C", "Paani + Maggi"], t0, head="NAYA ORDER", x=405, y=250)
x,y = screen ka upar-baayan kona (bg px). font = CAPFONT env ya segoeuib."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .. import camera as C
FONT = os.environ.get("CAPFONT", "C:/Windows/Fonts/segoeuib.ttf")
def phone(lines, t0, step=.7, col=(30, 30, 30), x=405, y=250, dy=42, size=28, head=None, head_col=(40, 40, 200)):
    def act(f, M, t):
        s = float(np.hypot(M[0, 0], M[1, 0]))
        u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
        F = ImageFont.truetype(FONT, int(size * s)); Fh = ImageFont.truetype(FONT, int(size * 1.15 * s))
        if head: d.text(C.to_screen(M, x, y - 10), head, font=Fh, fill=head_col)
        for k, s_ in enumerate(lines):
            if t < t0 + k * step: break
            d.text(C.to_screen(M, x, y + (k + (1 if head else 0)) * dy), s_, font=F, fill=col)
        return np.array(u)[..., ::-1].astype(np.float32)
    return act
