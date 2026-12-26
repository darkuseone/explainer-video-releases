# Engine of l2m30 / l2m31 / l2m32: kit3.py (l2m29) + full-frame characters with name plates, any photographed CRT, the chat window of the game, things drawn on photos.
import os,sys,json,math,functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Q4=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(Q4+'../../l2m29/b'))
from kit3 import *
import kit,kit3
S4=Q4+'shots/'; M4=json.load(open(S4+'meta.json')); R.SHD.insert(0,S4); R.META.update(M4); META.update(M4)
FNT=os.path.abspath(Q4+'../../../fonts')+'/'; ui=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def hand(s): f=ImageFont.truetype(FNT+'Caveat-Variable.ttf',s); f.set_variation_by_axes([700]); return f

# ---------- full-frame game shot; returns the matrix too ----------
def fm(a,t,t0,t1,p,q,k=1.35,shake=0.0,sat=1.0,rot=0.0):
    u=ease((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(i,j,u) for i,j in zip(p,q)]; X=min(max(x*W,W/2/z),W-W/2/z); Y=min(max(y*H,H/2/z),H-H/2/z)
    M=np.array([[z,0,W/2-z*X+shake*math.sin(t*61)],[0,z,H/2-z*Y+shake*math.sin(t*47)]],np.float32)
    if rot: M=(np.vstack([cv2.getRotationMatrix2D((W/2,H/2),rot,1.0),[0,0,1]])@np.vstack([M,[0,0,1]]))[:2].astype(np.float32)
    f=C.dec(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT))*k
    if sat<1: l=f.mean(2,keepdims=True); f=f*sat+l*(1-sat)
    return np.maximum(0,f),M
def at(M,x,y): p=M@np.array([x*W,y*H,1.0]); return float(p[0]),float(p[1])                        # 0..1 of the shot -> frame

@functools.lru_cache(maxsize=64)
def _plate(nick,clan,s,hn,hc):
    f=ui(s); g=ui(int(s*0.86)); w1=f.getlength(nick); w2=g.getlength(clan) if clan else 0; ww=int(max(w1,w2)+80); hh=int(s*2.9); P=Image.new('RGBA',(ww,hh),(0,0,0,0)); d=ImageDraw.Draw(P); y1,y2=s*0.85,s*2.05
    def box(y,wd,sz): d.rounded_rectangle((ww/2-wd/2-20,y-sz*0.72,ww/2+wd/2+20,y+sz*0.72),radius=12,fill=(20,11,5,215),outline=AMB+(255,),width=4)
    if hc: box(y1,w2,s*0.86)
    if hn: box(y2,w1,s)
    if clan: d.text((ww/2,y1),clan,font=g,fill=(255,206,150,255) if hc else (128,226,226,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0,235))
    d.text((ww/2,y2),nick,font=f,fill=(255,206,150,255) if hn else (245,245,245,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0,235)); return P
def plate(b,M,x,y,nick,clan='',s=30,hn=0,hc=0,a=1.0):
    """name over the head the way the game writes it, glued to the shot"""
    X,Y=at(M,x,y); put(b,_plate(nick,clan,max(18,int(round(s*M[0,0]))),hn,hc),X,Y,a)

# ---------- a photographed CRT with a flat blue screen ----------
@functools.lru_cache(None)
def _vg(): y,x=np.mgrid[0:900,0:1200].astype(np.float32); return ((1-0.42*np.clip(np.hypot((x-600)/600,(y-450)/450)-0.55,0,1)**1.5)*(0.94+0.06*np.sin(y*math.pi/2.2)))[...,None]
@functools.lru_cache(None)
def _crt(path):
    a=np.asarray(gen(path)).astype(np.float32); k=np.clip((a[...,2]-np.maximum(a[...,0],a[...,1])*1.30-24)/50,0,1); n,l,st,_=cv2.connectedComponentsWithStats((k>0.5).astype(np.uint8)); i=1+int(np.argmax(st[1:,4])); m=cv2.morphologyEx((l==i).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    m=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.4); o=a.copy(); s=np.clip(o[...,2]-np.maximum(o[...,0],o[...,1])*1.05-6,0,None); o[...,2]-=s*0.85; return o,m,s/255.0
def crt(path,quad,g,on=1.0):
    """game frame g (1200x900) on the tube; quad = 4 corners in 720x1280 px; the blue spill of the photo becomes the light of the game"""
    o,m,s=_crt(path); h,w_=m.shape; q=np.array(quad,np.float32)*2; c0=q.mean(0); q=c0+(q-c0)*1.02
    G=(g*_vg()).astype(np.uint8); P=cv2.warpPerspective(G,cv2.getPerspectiveTransform(np.array([(0,0),(1200,0),(1200,900),(0,900)],np.float32),q),(w_,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    lit=g.reshape(-1,3).mean(0)*on; f=o+(s*(1-m))[...,None]*lit*1.6; return Image.fromarray(np.clip(f*(1-m[...,None])+np.clip(P*1.35*on+6,0,255)*m[...,None],0,255).astype(np.uint8))
def photo(im,t,t0,t1,a,b_,k=2.0):
    u=ease((t-t0)/(t1-t0+0.15)); M=kit.M_still(im,*[lerp(p,q,u) for p,q in zip(a,b_)],rot=0.15*math.sin(t*1.2),dx=1.8*math.sin(t*1.5),dy=1.6*math.sin(t*1.9)); return shot(im,M,k),M

# ---------- the chat of the game ----------
def chat(b,t,lines,y=1000,s=46,wd=940,rows=None,t0=None):
    """lines: (time, name, colour, text, typed?) ; the window slides in at t0"""
    t0=lines[0][0] if t0 is None else t0
    if t<t0: return
    rows=rows or len(lines); lh=int(s*1.75); hh=rows*lh+74; P=Image.new('RGBA',(wd,hh),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,wd-2,hh-2),radius=14,fill=(10,9,10,222),outline=(150,112,74,255),width=3)
    d.text((26,29),'Общий   Клан   Группа   Торг',font=ui(22),fill=(190,164,132,255),anchor='lm'); d.line((14,56,wd-14,56),fill=(96,74,54,255),width=2); f=ui(s)
    live=[l for l in lines if t>=l[0]][-rows:]
    for i,l in enumerate(live):
        yy=64+int((i+0.5)*lh); n=l[1]+': ' if l[1] else ''; x=28; txt=l[3]
        if len(l)>4 and l[4]: txt=txt[:int((t-l[0])*l[4])]; txt+='|' if int(t*5)%2 and len(txt)<len(l[3]) else ''
        ff=f
        while ff.getlength(n+l[3])>wd-56: ff=ui(ff.size-1)
        d.text((x,yy),n,font=ff,fill=l[2]+(255,),anchor='lm'); d.text((x+ff.getlength(n),yy),txt,font=ff,fill=(247,242,232,255),anchor='lm')
    u=eout((t-t0)/0.22); put(b,P,W/2,y+(1-u)*60,u)
def ink(im,pts,lines,col=(38,52,120)):
    """handwriting on a photographed sheet: pts = 4 corners in 720 px, lines = [(text, 0..1 written)] ; returns a copy of the picture"""
    P=Image.new('L',(900,900),0); d=ImageDraw.Draw(P); y=150
    for s,q,sz in lines:
        f=hand(sz)
        if q>0: T=Image.new('L',(900,sz*2),0); ImageDraw.Draw(T).text((70,sz),s,font=f,fill=255,anchor='lm'); T=T.crop((0,0,int(70+(f.getlength(s)+20)*min(1,q)),sz*2)); P.paste(T,(0,int(y-sz)),T)
        y+=int(sz*1.15)
    a=np.asarray(im).astype(np.float32); m=cv2.warpPerspective(np.asarray(P),cv2.getPerspectiveTransform(np.array([(0,0),(900,0),(900,900),(0,900)],np.float32),np.array(pts,np.float32)*2),(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA).astype(np.float32)/255
    l=np.clip(a.mean(2)/90,0,1); m=(m*np.clip(l*1.2-0.2,0,1)*0.92)[...,None]; return Image.fromarray(np.clip(a*(1-m)+a*np.array(col,np.float32)/255*1.05*m,0,255).astype(np.uint8))
def flash(f,q,col=(1.0,0.86,0.66)): return f*(1+2.0*q)+0.10*q*np.array(col,np.float32) if q>0.004 else f
def dust(a,q,seed=3):
    """the picture crumbles away from the top: a RGB uint8, q 0..1"""
    if q<=0: return a
    n=_rk(); h,w_=a.shape[:2]; yy=np.linspace(0,1,h,dtype=np.float32)[:,None]; th=yy*0.75+n*0.35; k=np.clip((th-q*1.25+0.10)/0.10,0,1); sh=(1-k)*46; x,y=np.meshgrid(np.arange(w_,dtype=np.float32),np.arange(h,dtype=np.float32))
    o=cv2.remap(a,x-sh*(1+n*2),y+sh*0.6,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32); ed=np.exp(-((th-q*1.25+0.05)/0.035)**2); return np.clip(o*(0.05+0.95*k)[...,None]+ed[...,None]*np.array((120,62,22),np.float32)*(n[...,None]>0.5),0,255).astype(np.uint8)
@functools.lru_cache(None)
def _rk():
    r=np.random.RandomState(5); o=np.zeros((H,W),np.float32)
    for s,k in ((4,.45),(12,.3),(50,.25)): o+=cv2.resize(r.rand(H//s,W//s).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*k
    return np.clip(o,0,1)
