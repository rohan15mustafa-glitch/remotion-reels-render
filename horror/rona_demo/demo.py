"""Laptop demo: py -3.12 demo.py <k> <n> <sec>  -> dseg<k>.mp4 (720p)"""
import subprocess, sys
import cv2
import anim
k, n, sec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
N = int(sec * anim.FPS); a, b = N * k // n, N * (k + 1) // n
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1280x720", "-r", "24", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"dseg{k}.mp4"], stdin=subprocess.PIPE)
for i in range(a, b):
    p.stdin.write(cv2.resize(anim.full(i), (1280, 720), interpolation=cv2.INTER_AREA).tobytes())
p.stdin.close(); sys.exit(p.wait())
