"""4x saaf (RealESRGAN anime6b). Cloud par hi chalao"""
import os, time, cv2, numpy as np, onnxruntime as ort
s = ort.InferenceSession("anime6b.onnx", providers=["CPUExecutionProvider"]); T, P = 256, 16
def up(m):
    h, w = m.shape[:2]; a = cv2.copyMakeBorder(m, P, P + T, P, P + T, cv2.BORDER_REFLECT).astype(np.float32)[..., ::-1] / 255; R = np.zeros((h * 4, w * 4, 3), np.uint8)
    for y in range(0, h, T):
        for x in range(0, w, T):
            r = s.run(None, {"input": a[y:y + T + 2 * P, x:x + T + 2 * P].transpose(2, 0, 1)[None].copy()})[0][0].transpose(1, 2, 0)[4 * P:4 * (P + T), 4 * P:4 * (P + T), ::-1]
            R[y * 4:(y + T) * 4, x * 4:(x + T) * 4] = (r.clip(0, 1) * 255).round().astype(np.uint8)[:min(T, h - y) * 4, :min(T, w - x) * 4]
    return R
os.makedirs("up", exist_ok=True); t = time.time()
m = up(cv2.imread("sheet.png")); cv2.imwrite("up/sheet.png", m); print("sheet", time.time() - t, flush=True)
cv2.imwrite("up/body.png", up(m[8 * 4:180 * 4, 24 * 4:142 * 4])); print("body", time.time() - t, flush=True)       # asal (24,8)-(142,180), 16x
cv2.imwrite("up/room.png", up(cv2.imread("room.jpg"))); print("room", time.time() - t, flush=True)
