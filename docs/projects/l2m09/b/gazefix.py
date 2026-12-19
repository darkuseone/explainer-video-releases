# l2m09 v3: Avatar 6 renders the old look (54172d7a…) with the irises ~0.04 eye-widths lower than in the source photo, where
# Markus looks straight into the lens -> "looks below the camera". Prompts don't change it. Fix: per frame, MediaPipe face
# landmarks -> move each iris (local warp inside the feathered eye-opening mask, lids untouched) to the iris position measured
# on the source photo. Usage: python3 gazefix.py in.mp4 out.mp4 [photo.png]
import sys, numpy as np, cv2, mediapipe as mp, subprocess, os
from mediapipe.tasks.python import vision, BaseOptions
MODEL=os.environ.get('FACE_TASK','/tmp/face_landmarker.task')
det=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=MODEL),num_faces=1))
EYES={'R':dict(iris=468,ring=(469,470,471,472),c=(33,133),cont=[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246]),
      'L':dict(iris=473,ring=(474,475,476,477),c=(362,263),cont=[362,382,381,380,374,373,390,249,263,466,388,387,386,385,384,398])}
def lms(img):
    h,w=img.shape[:2]
    r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)))
    return None if not r.face_landmarks else np.array([[p.x*w,p.y*h] for p in r.face_landmarks[0]])
def frame_axes(P,e):
    a,b=P[e['c'][0]],P[e['c'][1]]; ew=np.linalg.norm(b-a); u=(b-a)/ew; n=np.array([-u[1],u[0]]); return (a+b)/2,u,n,ew
def rel(P,e):
    mid,u,n,ew=frame_axes(P,e); i=P[e['iris']]; return np.array([(i-mid)@u/ew,(i-mid)@n/ew])
inp,out=sys.argv[1],sys.argv[2]; photo=sys.argv[3] if len(sys.argv)>3 else None
EXTRA=float(os.environ.get('GAZE_EXTRA_UP','0'))   # extra lift (eye-widths) to compensate the clip's stronger head pitch
Pp=lms(cv2.imread(photo)); TGT={k:rel(Pp,e)-np.array([0,EXTRA]) for k,e in EYES.items()}
cap=cv2.VideoCapture(inp); fps=cap.get(cv2.CAP_PROP_FPS); frames=[]
while True:
    ok,f=cap.read()
    if not ok: break
    frames.append(f)
H,W=frames[0].shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
Ls=[lms(f) for f in frames]
# temporal smoothing of the correction (not of the landmarks themselves)
D={k:[] for k in EYES}
for P in Ls:
    for k,e in EYES.items():
        if P is None: D[k].append(np.zeros(2)); continue
        mid,u,n,ew=frame_axes(P,e); cur=rel(P,e)
        op=np.linalg.norm(P[e['cont'][12]]-P[e['cont'][4]])/ew           # 159-145 / 386-374
        g=np.clip((op-0.12)/0.1,0,1)                                      # no correction while blinking
        dv=(TGT[k]-cur); dv[0]*=float(os.environ.get('GAZE_X','0.5')); dv=np.clip(dv,-0.1,0.1)            # mostly vertical; half of horizontal
        D[k].append(g*(dv[0]*u+dv[1]*n)*ew)
for k in EYES:
    a=np.array(D[k]); s=a.copy()
    for i in range(1,len(a)): s[i]=0.6*s[i-1]+0.4*a[i]
    D[k]=s
sh=[]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',inp,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-c:a','copy',out],stdin=subprocess.PIPE)
for i,(f,P) in enumerate(zip(frames,Ls)):
    if P is None: p.stdin.write(f.tobytes()); continue
    mx=np.zeros((H,W),np.float32); my=np.zeros((H,W),np.float32)
    for k,e in EYES.items():
        d=D[k][i]; c=P[e['iris']]; r=np.mean([np.linalg.norm(P[j]-c) for j in e['ring']])
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[P[e['cont']].astype(np.int32)],255)
        m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),max(1.0,r*0.18))
        g=np.exp(-((xx-c[0])**2+(yy-c[1])**2)/(2*(1.6*r)**2))*m
        mx+=d[0]*g; my+=d[1]*g; sh.append(np.linalg.norm(d))
    o=cv2.remap(f,xx-mx,yy-my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait()
print('frames',len(frames),'target',{k:np.round(v,3).tolist() for k,v in TGT.items()},'mean shift px',round(float(np.mean(sh)),2),'max',round(float(np.max(sh)),2))
