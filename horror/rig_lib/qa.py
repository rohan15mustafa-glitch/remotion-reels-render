"""LAZMI JAANCH (user ka most important hukm): render ke baad 2 pass, har second ke 3 frame.
  py -3.12 -m rig_lib.qa sheets video.mp4 out_dir      -> har 10 sec ka tile sheet (3 fps) dekhne ke liye
  py -3.12 -m rig_lib.qa still video.mp4 x0 y0 x1 y1 a b -> a..b sec mein us dabbe mein pixel farq (kirdar saakit hona chahiye to ~0)
Code mein: still_check(render_fn, t, box) -> 0.5s ke faasle par 2 frame ka farq; bila wajah harkat pakarta hai."""
import os, subprocess, sys
import numpy as np, cv2

def sheets(video, out, fps=3, per=30):
    os.makedirs(out, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps={fps},scale=384:-1,tile=6x5", os.path.join(out, "s%03d.jpg")], check=True)
    return sorted(os.listdir(out))

def frames(video, times):
    o = []
    for t in times:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
        o.append(cv2.imdecode(np.frombuffer(r.stdout, np.uint8), 1))
    return o

def still(video, box, a, b, step=.5):
    x0, y0, x1, y1 = box; F = frames(video, np.arange(a, b, step)); d = []
    for p, q in zip(F, F[1:]):
        d.append(float(np.abs(p[y0:y1, x0:x1].astype(np.float32) - q[y0:y1, x0:x1]).mean()))
    return d

def still_check(render, t, box, gap=.5):
    A, B = render(t), render(t + gap); x0, y0, x1, y1 = box
    return float(np.abs(A[y0:y1, x0:x1] - B[y0:y1, x0:x1]).mean())

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "sheets": print(sheets(sys.argv[2], sys.argv[3]))
    elif c == "still": print(still(sys.argv[2], tuple(map(int, sys.argv[3:7])), float(sys.argv[7]), float(sys.argv[8])))
