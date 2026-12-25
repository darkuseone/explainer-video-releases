# Engine of l2m28 / l2m29: kit.py of l2m26 + the 3D iPhone (docs/phone3d) instead of the old flat phone + the new end card (docs/footage/endcard.mp4).
import os,sys,json,math,functools,importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw
Q=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(Q+'../../l2m26/b'))
from kit import *
import kit
P3=os.path.abspath(Q+'../../../phone3d')+'/'; PH=os.environ.get('PH3D',P3); sp=importlib.util.spec_from_file_location('comp3',P3+'comp.py'); CP=importlib.util.module_from_spec(sp); sp.loader.exec_module(CP)
S3=Q+'shots/'; M3=json.load(open(S3+'meta.json')); R.SHD.insert(0,S3); R.META.update(M3); META.update(M3)
kit._end=functools.lru_cache(maxsize=4)(lambda i: Image.open(f'{S3}end3d/f{max(1,min(M3["end3d"],i)):04d}.jpg').convert('RGB'))
L26=os.path.abspath(Q+'../../l2m26/b/gen')+'/'; L22=os.path.abspath(Q+'../../l2m22/b/gen')+'/'; L27=os.path.abspath(Q+'../../l2m27/b/gen')+'/'
def fit(g): return cv2.resize(g[:,(g.shape[1]-g.shape[0]*4//3)//2:][:,:g.shape[0]*4//3],(1200,900),interpolation=cv2.INTER_CUBIC)
def still(name,t,t0,t1,a,b_,k=1.2): im,M=push(name,t,t0,t1,a,b_); return shot(im,M,k),M

# ---------- the phone ----------
_ph=functools.lru_cache(maxsize=4)(lambda n: CP.Phone(PH+n if PH.endswith('/') else PH+'/'+n))
def scr(name,rel,src=0.0,crop=None):
    """frame of a phone recording, RGB 2000x920; crop=(zoom,cx,cy) enlarges a part of the screen"""
    g=np.asarray(mob(name,rel,src))
    if crop and crop[0]>1.001:
        z,x,y=crop; h,w_=g.shape[:2]; X=min(max(x*w_,w_/2/z),w_-w_/2/z); Y=min(max(y*h,h/2/z),h-h/2/z); g=cv2.warpAffine(g,np.array([[z,0,w_/2-z*X],[0,z,h/2-z*Y]],np.float32),(w_,h),flags=cv2.INTER_CUBIC)
    return g
def ring(g,x,y,q,rx=210,ry=190):
    """hand-drawn amber oval on the recording"""
    if q<=0: return g
    g=g.copy(); n=int(200*min(1,q)); p=[(x+rx*(1+0.03*math.sin(3*a))*math.cos(a),y+ry*(1+0.02*math.cos(2*a))*math.sin(a)) for a in np.linspace(-1.9,-1.9+2*math.pi*1.04,200)[:max(2,n)]]
    cv2.polylines(g,[np.int32(np.array(p)*8)],False,(20,12,6),17,cv2.LINE_AA,3); cv2.polylines(g,[np.int32(np.array(p)*8)],False,AMB,10,cv2.LINE_AA,3); return g
def ph(name,t,t0,t1,g,a=(1.0,0.5,0.5),b_=(1.08,0.5,0.45),gain=1.6,spill=1.6,amb=1.0):
    """one photo of the 3D phone with recording g on the screen; slow push a->b = (zoom,cx,cy). Linear RGB"""
    f=_ph(name)(g[...,::-1],gain=gain,spill=spill,amb=amb)[...,::-1]; u=ease((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(p,q,u) for p,q in zip(a,b_)]
    X=min(max(x*W,W/2/z),W-W/2/z); Y=min(max(y*H,H/2/z),H-H/2/z); M=np.array([[z,0,W/2-z*X],[0,z,H/2-z*Y]],np.float32)
    return np.maximum(0,cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)),M
def out(f): return Image.fromarray(CP.enc(f)).convert('RGBA')

# ---------- air ----------
@functools.lru_cache(None)
def _smoke():
    r=np.random.RandomState(4); o=np.zeros((512,256),np.float32)
    for s,k in ((8,.5),(16,.3),(32,.2)): n=r.rand(512//s*2,256//s*2).astype(np.float32); o+=cv2.resize(np.tile(n[:512//s],(1,1)),(256,512),interpolation=cv2.INTER_CUBIC)*k
    return np.clip((o-0.45)*3,0,1)
_yy=np.mgrid[0:H,0:W].astype(np.float32)
def steam(f,t,X,Y,rx,ry,k=0.10):
    n=np.roll(_smoke(),-int(t*42)%512,0)[:160,:90]; n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC); wob=26*np.sin(_yy[0]/150+t*1.3)
    m=np.exp(-(((_yy[1]-X-wob)/rx)**2+((_yy[0]-Y)/ry)**2)*1.6); return f+(np.clip(n,0,1)*m*k)[...,None]*np.array((1,.96,.9),np.float32)
def stone(a,k=1.0):
    """living picture -> carved stone: no colour, cold grey, local contrast, dust grain. a = RGB uint8 array, k 1 stone .. 0 alive"""
    if k<=0.003: return a
    x=a.astype(np.float32); g=x@np.array((0.36,0.50,0.14),np.float32); l=g-cv2.GaussianBlur(g,(0,0),14); g=np.clip(g*0.92+l*0.65+8,0,255)
    s=(np.clip(g/255,0,1)**0.92)[...,None]*np.array((196,190,180),np.float32); s*=(0.93+0.14*_rock())[...,None]; return np.clip(x*(1-k)+s*k,0,255).astype(np.uint8)
@functools.lru_cache(None)
def _rock():
    r=np.random.RandomState(9); o=np.zeros((H,W),np.float32)
    for s,k in ((3,.5),(9,.3),(40,.2)): o+=cv2.resize(r.rand(H//s,W//s).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*k
    return o
def full(a,t,t0,t1,p=(1.0,0.5,0.4),q=(1.08,0.5,0.35),k=1.0,shake=0.0):
    """full-frame game shot 1080x1920 with a slow push"""
    u=ease((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(i,j,u) for i,j in zip(p,q)]; X=min(max(x*W,W/2/z),W-W/2/z); Y=min(max(y*H,H/2/z),H-H/2/z)
    M=np.array([[z,0,W/2-z*X+shake*math.sin(t*61)],[0,z,H/2-z*Y+shake*math.sin(t*47)]],np.float32); return C.dec(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT))*k
def keyed(path,thr=1.35):
    """a photo with a flat blue screen -> (picture, mask, quad) at 1440 px"""
    a=np.asarray(gen(path)).astype(np.float32); k=np.clip((a[...,2]-np.maximum(a[...,0],a[...,1])*thr-30)/50,0,1); m=(k>0.5).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(m); i=1+int(np.argmax(st[1:,4])); m=cv2.morphologyEx((l==i).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); ys,xs=np.nonzero(m)
    q=np.array([(xs[j.argmin()],ys[j.argmin()]) for j in (xs+ys,ys-xs,-xs-ys,xs-ys)],np.float32); return a,m,q
