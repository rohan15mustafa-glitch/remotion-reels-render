"""Camera: har shot mein halki harkat (research: 70% shots mein dheema push/pan; jhatke par hard cut; shake sirf impact par).
Cam = (zoom, cx, cy, rot) : manzar ke kis nuqte par, kitna qareeb. apply(img, cam, out_wh) frame banata hai.
Sab functions (t, t0, t1, ...) -> Cam. Dheemi raftaar: push 1-3%/sec."""
import numpy as np, cv2
from ..core.ease import in_out, ss, noise1, lerp, out_cubic

def hold(t, t0=0, t1=1, z=1., c=(.5, .5)): return (z, c[0], c[1], 0.)
def push_in(t, t0=0, t1=3, z0=1., z1=1.08, c=(.5, .45)):
    """dheere qareeb (dread). Har agla push pichhle se thora aur qareeb khatam ho"""
    return (lerp(z0, z1, in_out((t - t0) / (t1 - t0))), c[0], c[1], 0.)
def pull_back(t, t0=0, t1=3, z0=1.25, z1=1., c=(.5, .45)):
    """peeche hat kar dikhana jo frame ke bahar tha (reveal)"""
    return (lerp(z0, z1, in_out((t - t0) / (t1 - t0))), c[0], c[1], 0.)
def drift(t, t0=0, t1=3, z=1.06, c0=(.46, .5), c1=(.54, .5)):
    """halka side pan, nazar tasveer mein ghalat cheez dhoondhe"""
    e = in_out((t - t0) / (t1 - t0)); return (z, lerp(c0[0], c1[0], e), lerp(c0[1], c1[1], e), 0.)
def pan_reveal(t, t0=0, t1=4, z=1.3, c0=(.3, .5), c1=(.7, .5)):
    """dheema pan jo aakhir mein bhoot/cheez dikhaye"""
    e = in_out((t - t0) / (t1 - t0)) ** 1.3; return (z, lerp(c0[0], c1[0], e), lerp(c0[1], c1[1], e), 0.)
def zoom_face(t, t0=0, t1=1.5, face=(.5, .3), z1=2.2):
    """chehre par jaana (bolte waqt 1-2%/sec, darr par tez)"""
    e = in_out((t - t0) / (t1 - t0)); return (lerp(1, z1, e), lerp(.5, face[0], e), lerp(.5, face[1], e), 0.)
def dutch(t, t0=0, t1=3, z=1.08, ang=6., c=(.5, .5)):
    """tedha frame (kuch ghalat hai). 4-8 deg"""
    return (z, c[0], c[1], ang * in_out((t - t0) / .8))
def handheld(cam, t, amt=1., seed=0):
    """haath mein camera: narm noise (POV, bhaagna). amt 1 = 0.3% pos, 0.3 deg"""
    z, x, y, r = cam
    return (z, x + .003 * amt * noise1(t * .8, seed), y + .003 * amt * noise1(t * .8, seed + 9), r + .3 * amt * noise1(t * .6, seed + 3))
def shake(cam, t, hits=(), amp=1.):
    """sirf jhatke par: damp hilna 0.6s"""
    z, x, y, r = cam; v = 0.; w = 0.
    for h in hits:
        d = t - h
        if 0 <= d < .7: e = np.exp(-d * 6) * amp; v += e * np.sin(d * 70); w += e * np.sin(d * 53 + 1)
    return (z * (1 + .02 * abs(v)), x + .006 * v, y + .006 * w, r + .8 * w)
def whip(t, t0, dur=.18, c0=(.5, .5), c1=(.5, .5), z=1.):
    """tez pan (scene badalna); motion blur fx.smear ke saath"""
    e = in_out((t - t0) / dur); return (z, lerp(c0[0], c1[0], e), lerp(c0[1], c1[1], e), 0.)
def vertigo(t, t0=0, t1=2, z0=1., z1=1.3):
    """dolly zoom ka 2D jhoot: manzar bara, kirdar wahi (kirdar ko 1/z se draw karo)"""
    return (lerp(z0, z1, in_out((t - t0) / (t1 - t0))), .5, .5, 0.)

def apply(img, cam, wh=(1920, 816)):
    """img (H,W,3 float) ko cam ke hisaab se frame mein. cx,cy img ke 0..1 mein. zoom 1 = poori tasveer frame bhare"""
    z, cx, cy, r = cam; H, W = img.shape[:2]; ow, oh = wh
    s = max(ow / W, oh / H) * z
    M = cv2.getRotationMatrix2D((cx * W, cy * H), r, s); M[0, 2] += ow / 2 - cx * W; M[1, 2] += oh / 2 - cy * H
    return cv2.warpAffine(img, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), M

def to_screen(M, x, y):
    """manzar (img px) -> screen px, kirdar ko camera ke saath chalane ke liye"""
    return M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2]
