# l2m21: the HeyGen line (look 54172d7a, gaze-fixed) blinks 3x in 3.8 s; frames 11-14 land exactly when the live print drops in.
# Paste open eyes from a neighbour frame: similarity transform fitted on blink-stable landmarks (eye corners, nose bridge, brows),
# blended inside feathered ellipses around both eye openings. Usage: FACE_TASK=... python3 fixblink21.py DIR SRC:F1,F2,... [SRC:...]
import sys, os, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
det=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=os.environ['FACE_TASK']),num_faces=1))
STABLE=[33,133,362,263,168,6,197,70,300,105,334,46,276]
EYE={'R':[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246],'L':[362,382,381,380,374,373,390,249,263,466,388,387,386,385,384,398]}
def lms(img):
    h,w=img.shape[:2]; r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)))
    return np.array([[p.x*w,p.y*h] for p in r.face_landmarks[0]],np.float32)
D=sys.argv[1].rstrip('/')+'/'
for job in sys.argv[2:]:
    s,fl=job.split(':'); s=int(s); src=cv2.imread(f'{D}f{s:04d}.jpg'); Ps=lms(src)
    for i in map(int,fl.split(',')):
        dst=cv2.imread(f'{D}f{i:04d}.jpg'); Pd=lms(dst); H,W=dst.shape[:2]
        M,_=cv2.estimateAffinePartial2D(Ps[STABLE],Pd[STABLE],method=cv2.LMEDS)
        warp=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        Pw=(np.c_[Ps,np.ones(len(Ps))]@M.T).astype(np.float32)
        m=np.zeros((H,W),np.float32)
        for k,idx in EYE.items():
            pts=np.r_[Pw[idx],Pd[idx]]; c=pts.mean(0); ew=np.ptp(pts[:,0]); eh=max(np.ptp(pts[:,1]),ew*0.35)
            cv2.ellipse(m,(int(c[0]),int(c[1]-eh*0.15)),(int(ew*0.80),int(eh*1.35)),0,0,360,1.0,-1)
        m=cv2.GaussianBlur(m,(0,0),9)[...,None]
        out=dst.astype(np.float32)*(1-m)+warp.astype(np.float32)*m
        cv2.imwrite(f'{D}f{i:04d}.jpg',np.clip(out,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
        print(i,'<-',s,'scale %.3f rot %.2f deg t %.1f %.1f'%(np.hypot(M[0,0],M[1,0]),np.degrees(np.arctan2(M[1,0],M[0,0])),M[0,2],M[1,2]),flush=True)
