import os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np,json,sys
def dec(a): a=a.astype(np.float32)/255; return np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4).astype(np.float32)
def enc(a): a=np.clip(a,0,None); a=np.where(a>0.8,0.8+0.2*(1-np.exp(-(a-0.8)/0.2)),a); return (np.where(a<=0.0031308,a*12.92,1.055*a**(1/2.4)-0.055)*255).clip(0,255).astype(np.uint8)
class Phone:
    def __init__(s,p,W=1080,H=1920):
        Z=np.load(p+'.npz'); r=lambda k:cv2.resize(Z[k].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC) if Z[k].shape[1]!=W else Z[k].astype(np.float32)
        s.off,s.lit=r('off'),r('lit'); m=r('mask'); s.m=np.clip(m if m.ndim==2 else m[...,0],0,1)[...,None]; s.q=np.array(json.load(open(p+'.json')),np.float32); s.W,s.H=W,H
    def __call__(s,g,gain=1.6,spill=1.6,amb=1.0):
        """g: 2000x920 BGR frame -> linear BGR photo of the phone showing it"""
        h,w=g.shape[:2]; M=cv2.getPerspectiveTransform(np.array([(0,0),(w,0),(w,h),(0,h)],np.float32),s.q)
        g=cv2.GaussianBlur(g,(0,0),0.55*w/np.linalg.norm(s.q[1]-s.q[0])*0.5)
        P=cv2.warpPerspective(dec(g),M,(s.W,s.H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); av=dec(g).mean((0,1))
        o=s.off*amb+s.lit*(1-s.m)*av*spill*1.6+np.clip(P,0,1)*s.m*gain
        return o+cv2.GaussianBlur(np.clip(P,0,1)*s.m,(0,0),26)*0.05
if __name__=='__main__':
    c=cv2.VideoCapture(os.path.dirname(os.path.abspath(__file__))+'/../footage/rec1218/'+sys.argv[1]); c.set(cv2.CAP_PROP_POS_MSEC,float(sys.argv[2])*1000); g=c.read()[1]
    out=[enc(Phone(p)(g)) for p in sys.argv[4:]]; cv2.imwrite(sys.argv[3],np.hstack(out))
