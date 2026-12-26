# l2m21 avatar insert v2: HeyGen take as is (no gaze fix, no blink replacement) -> partial head stabilisation -> 4:5 crop.
# Fast head jerks/tilts are damped by K (slow drift is kept), so the face reads calmer; the crop is wider than v1
# (shoulders + mic in frame), so the face is not a tight close-up.
# usage: FACE_TASK=face_landmarker.task python3 prep_av21.py in.mp4 out_dir
import sys, os, json, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src, out = sys.argv[1], sys.argv[2]
K, KR, SIG = 0.6, 0.5, 10.0          # share of fast translation / roll removed; reference = gaussian-smoothed track (frames)
BOX = (150, 240, 1050, 1365)         # 900x1125 (4:5) crop of the 1080x1920 frame
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=os.environ['FACE_TASK']), num_faces=1))
cap = cv2.VideoCapture(src); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
P = []
for f in fr:
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    L = r.face_landmarks[0]; h, w = f.shape[:2]
    e1 = np.mean([[L[i].x * w, L[i].y * h] for i in (33, 133)], 0); e2 = np.mean([[L[i].x * w, L[i].y * h] for i in (362, 263)], 0)
    c = (e1 + e2) / 2; th = np.degrees(np.arctan2(e2[1] - e1[1], e2[0] - e1[0])); P.append((c[0], c[1], th))
P = np.array(P)
def smooth(x):
    n = len(x); i = np.arange(n); out_ = np.empty(n)
    for k in range(n):
        g = np.exp(-0.5 * ((i - k) / SIG) ** 2); out_[k] = (g * x).sum() / g.sum()
    return out_
ref = np.stack([smooth(P[:, j]) for j in range(3)], 1)
os.makedirs(out, exist_ok=True)
for n, f in enumerate(fr):
    cx, cy, th = P[n]; dx, dy = K * (ref[n, 0] - cx), K * (ref[n, 1] - cy); dth = -KR * (th - ref[n, 2])
    M = cv2.getRotationMatrix2D((cx, cy), -dth, 1.0); M[0, 2] += dx; M[1, 2] += dy
    g = cv2.warpAffine(f, M, (f.shape[1], f.shape[0]), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    x0, y0, x1, y1 = BOX
    cv2.imwrite(f'{out}/f{n+1:04d}.jpg', g[y0:y1, x0:x1], [cv2.IMWRITE_JPEG_QUALITY, 95])
res = P[:, :2] + 0  # report residual motion
corr = np.array([[K * (ref[n, 0] - P[n, 0]), K * (ref[n, 1] - P[n, 1])] for n in range(len(P))])
print(json.dumps(dict(frames=len(fr), head_sd_before=[round(float(s), 1) for s in P[:, :2].std(0)],
                      head_sd_after=[round(float(s), 1) for s in (P[:, :2] + corr).std(0)],
                      roll_sd_before=round(float(P[:, 2].std()), 2), roll_sd_after=round(float((P[:, 2] - KR * (P[:, 2] - ref[:, 2])).std()), 2))))
