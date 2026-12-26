"""Desk('<name>')(footage RGB 4:3, off, day, glow) -> linear RGB photo of the 3D desk with the footage on the tube. Layers: board.py -> npz.py"""
import cv2,numpy as np,json
def dec(a): a=a.astype(np.float32)/255; return np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4).astype(np.float32)
_y,_x=np.mgrid[0:900,0:1200].astype(np.float32); VG=((1-0.45*np.clip(np.hypot((_x-600)/600,(_y-450)/450)-0.5,0,1)**1.6)*(0.90+0.10*np.sin(_y*np.pi/1.5)))[...,None]
class Desk:
    def __init__(s,p,W=1080,H=1920,blur=0.0):
        Z=np.load(p+'.npz'); r=lambda k:cv2.resize(Z[k].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC) if Z[k].shape[1]!=W else Z[k].astype(np.float32)
        s.L={k:np.maximum(0,r(k)) for k in Z.files if k!='mask'}; m=r('mask'); s.m=np.clip(m if m.ndim==2 else m[...,0],0,1)[...,None]; J=json.load(open(p+'.json')); s.q=np.array(J['tube'],np.float32); s.f1=J['f1']; s.W,s.H,s.blur=W,H,blur
    def __call__(s,g=None,off=1.0,day=0.0,power=1.0,gain=1.5,spill=1.0,blur=None,M=None):
        """M: 2x3 camera move over the photo; the picture on the tube is warped straight into the moved frame, so it stays sharp in a close push"""
        w_=(lambda a:a) if M is None else (lambda a:cv2.warpAffine(a,M,(s.W,s.H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)); z=1 if M is None else M[0,0]
        o=w_(s.L['off'])*off
        if day>0 and 'day' in s.L: o=o+w_(s.L['day'])*day
        o=np.maximum(0,o)
        if g is None or power<=0: return o
        G=dec(cv2.resize(g,(1200,900),interpolation=cv2.INTER_AREA))*VG; b=s.blur if blur is None else blur
        P=cv2.warpPerspective(G,cv2.getPerspectiveTransform(np.array([(0,0),(1200,0),(1200,900),(0,900)],np.float32),s.q if M is None else (s.q@M[:,:2].T+M[:,2]).astype(np.float32)),(s.W,s.H),flags=cv2.INTER_AREA if np.linalg.norm(s.q[1]-s.q[0])<1200 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if b>0: P=cv2.GaussianBlur(P,(0,0),b*z)
        # the light of the tube is not white: colour of the picture, pulled a little to the grey of the average
        av=G.mean((0,1)); av=av*0.75+av.mean()*0.25; m=w_(s.m); m=np.clip(m if m.ndim==3 else m[...,None],0,1); T=np.clip(P,0,1)*m*gain
        o=o+np.maximum(0,w_(s.L['lit']))*(1-m)*av*spill*power*5.0+T*power
        return o+cv2.GaussianBlur(T,(0,0),30)*0.10*power
