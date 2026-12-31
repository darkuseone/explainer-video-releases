"""A computer of 2007 as a place the camera can fly through: a 1600x1200 desktop, windows hang in front of it at their own depth, CRT glass over everything.
render(els, cam, prev, nxt) -> RGB float 0..255 (1080x1920). els = [(sprite, x, y, z, a, k), ...]: RGBA uint8 drawn at K px per desktop unit, x,y = left top corner, z = depth towards the viewer, k = extra scale.
cam = (cx, cy, s, yaw, pitch, roll): point of the desktop in the middle of the frame, px per unit, degrees. Everything is drawn by code, no trademarks: own flower, own theme."""
import os,math,functools
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F,K=1080,1920,2600.0,2
DW,DH=1600,1200
D_=os.path.dirname(os.path.abspath(__file__))+'/'
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans'
f_=functools.lru_cache(None)(lambda s,b=1: ImageFont.truetype(DJ+('-Bold.ttf' if b else '.ttf'),int(s*K)))
OR,OR2,INK,PAP=(255,138,46),(196,84,18),(38,30,26),(228,217,200)
# ---------- camera ----------
def rot(yaw,pitch,roll):
    a,b,c=[math.radians(q) for q in (yaw,pitch,roll)]; Y=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); P=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]); R=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return R@P@Y
def homo(cam,z=0.0,cy0=800):
    """desktop plane at depth z -> frame"""
    cx,cy,s,ya,pi,ro=cam; R=rot(ya,pi,ro); D=F/s; t=R@np.array([-cx,-cy,-z])+np.array([0,0,D]); return np.array([[F,0,W/2],[0,F,cy0],[0,0,1]])@np.column_stack([R[:,0],R[:,1],t])
def pt(M,x,y): p=M@np.array([x,y,1.0]); return p[0]/p[2],p[1]/p[2]
@functools.lru_cache(maxsize=400)
def _mip(key,n): a=_REG[key]; return cv2.resize(a,(max(1,a.shape[1]>>n),max(1,a.shape[0]>>n)),interpolation=cv2.INTER_AREA)
_REG={}
def reg(key,a): _REG[key]=a; return key
def blit(f,M,sp,x,y,a=1.0,k=1.0,tint=None):
    """sprite (array or registered key) on the plane M"""
    A=_REG[sp] if isinstance(sp,(str,tuple)) else sp; h,w=A.shape[:2]; u=k/K; T=M@np.array([[u,0,x],[0,u,y],[0,0,1]]); q=np.array([pt(T,*p) for p in ((0,0),(w,0),(w,h),(0,h))]); x0,y0=np.floor(q.min(0)).astype(int)-1; x1,y1=np.ceil(q.max(0)).astype(int)+2; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0 or a<=0.003: return
    sc=np.linalg.norm(q[1]-q[0])/w; n=0
    while sc<0.55 and n<4: sc*=2; n+=1
    if n: B=_mip(sp,n) if isinstance(sp,(str,tuple)) else cv2.resize(A,(max(1,w>>n),max(1,h>>n)),interpolation=cv2.INTER_AREA); T=T@np.diag([w/B.shape[1],h/B.shape[0],1.0])
    else: B=A
    S=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.0]])@T; P=cv2.warpPerspective(B,S,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR if sc<1.6 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype(np.float32); al=P[...,3:]*(a/255.0); c=P[...,:3]
    if tint is not None: c=c*np.array(tint,np.float32)
    R_=f[y0:y1,x0:x1]; R_*=(1-al); R_+=c*al
@functools.lru_cache(maxsize=64)
def shadow(w,h):
    """soft shadow of a window, 1/4 size"""
    p=60; m=Image.new('L',((w+2*p)//2,(h+2*p)//2),0); ImageDraw.Draw(m).rectangle((p//2,p//2,(w+p)//2,(h+p)//2),fill=255); a=np.zeros((m.height,m.width,4),np.uint8); a[...,3]=(np.asarray(m.filter(ImageFilter.GaussianBlur(16)),np.float32)*0.62).astype(np.uint8); return reg(('sh',w,h),a)
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32)
def _lens(k=0.045):
    x,y=(_xx-W/2)/(H/2),(_yy-H/2)/(H/2); r=x*x+y*y; g=1+k*r-k*0.55; return (x*g*(H/2)+W/2).astype(np.float32),(y*g*(H/2)+H/2).astype(np.float32),np.clip(1.10-0.36*r,0,1)[...,None]
_LX,_LY,_VG=_lens()
def triads(f,cam,s):
    """the shadow mask of the tube appears when the camera comes close"""
    k=min(1,max(0,(s-2.6)/2.2))*0.62
    if k<=0.01: return f
    I=np.linalg.inv(homo(cam)); w_=I[2,0]*_xx+I[2,1]*_yy+I[2,2]; X=(I[0,0]*_xx+I[0,1]*_yy+I[0,2])/w_; Y=(I[1,0]*_xx+I[1,1]*_yy+I[1,2])/w_
    ph=(X%1.0)[...,None]-np.array((0.17,0.5,0.83),np.float32); ph=np.abs(ph-np.round(ph)); m=np.clip(1.55-ph*4.2,0.10,1.4); Y=Y+0.5*(np.floor(X)%2); g=np.clip(1.5-np.abs(Y%1.0-0.5)*2.3,0.35,1.15)[...,None]; return f*(1-k)+f*m*g*k*1.75
def post(f,cam,s,glare=None,grey=0.0):
    if grey>0: l=f.mean(2,keepdims=True); f=f*(1-grey)+l*np.array((0.86,0.80,0.76),np.float32)*grey
    f=triads(f,cam,s); b=cv2.resize(f,(W//6,H//6),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(np.maximum(b-110,0),(0,0),9); f=f+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*0.24
    f=cv2.remap(f,_LX,_LY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*_VG
    if glare is not None: f=f+glare
    return f
def smear(f,cam_a,cam_b,cam):
    """motion blur: the frame is re-projected along the path of the camera"""
    A,B_=homo(cam_a),homo(cam_b); I=np.linalg.inv(homo(cam)); d=max(math.dist(pt(A,*pt(I,x,y)),pt(B_,*pt(I,x,y))) for x,y in ((540,960),(60,150),(1020,1800)))
    if d<4: return f
    n=min(44,int(d/4)+2); half=d>60; g=cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA) if half else f; S=np.diag([0.5,0.5,1.0]) if half else np.eye(3); Si=np.linalg.inv(S); o=0
    for j in range(n): u=j/(n-1); q=tuple(a*(1-u)+b*u for a,b in zip(cam_a,cam_b)); o=o+cv2.warpPerspective(g,S@homo(q)@I@Si,(g.shape[1],g.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o=o/n; return cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR) if half else o
def render(els,cam,ca=None,cb=None,glare=None,grey=0.0,bg=(4,3,3)):
    f=np.empty((H,W,3),np.float32); f[:]=bg
    for sp,x,y,z,a,k in els:
        M=homo(cam,z); blit(f,M,sp,x,y,a,k)
    if ca is not None: f=smear(f,ca,cb,cam)
    return post(f,cam,cam[2],glare,grey)
# ---------- drawing helpers ----------
def cv(w,h,c=(0,0,0,0)): P=Image.new('RGBA',(int(w*K),int(h*K)),c); return P,ImageDraw.Draw(P)
def B(*q): return tuple(int(round(v*K)) for v in q)
def grad(w,h,stops):
    y=np.linspace(0,1,int(h*K)); a=np.stack([np.interp(y,[s for s,_ in stops],[c[i] for _,c in stops]) for i in range(3)],1); return Image.fromarray(np.repeat(a[:,None],int(w*K),1).astype(np.uint8)).convert('RGBA')
def flower(d,x,y,r,c,badge=0):
    for i in range(6): a=math.pi/3*i; p,q=x+math.cos(a)*r*0.56,y+math.sin(a)*r*0.56; d.ellipse(B(p-r*0.44,q-r*0.44,p+r*0.44,q+r*0.44),fill=c+(255,),outline=tuple(int(v*0.62) for v in c)+(255,),width=2)
    d.ellipse(B(x-r*0.32,y-r*0.32,x+r*0.32,y+r*0.32),fill=(255,214,120,255) if badge!=2 else (226,222,214,255))
    if badge==1: d.ellipse(B(x+r*0.18,y+r*0.12,x+r*1.02,y+r*0.96),fill=(250,248,242,255),outline=(90,84,78,255),width=3); X,Y=x+r*0.60,y+r*0.54; d.line(B(X,Y,X,Y-r*0.27),fill=(60,54,50,255),width=4); d.line(B(X,Y,X+r*0.20,Y+r*0.05),fill=(60,54,50,255),width=4)
GRN,GRY=(96,196,74),(158,154,148)
def window(w,h,title,act=1,body=PAP,icon=None,ghost=0.0):
    """title bar 34 units, border 5; returns image, draw. ghost: the washed-out look of a program that does not answer"""
    P,d=cv(w,h); P.paste(grad(w,h,((0,(255,164,84)),(0.02,(222,104,30)),(1,(150,62,14)))) if act else grad(w,h,((0,(176,160,146)),(1,(120,108,98)))),(0,0)); t=grad(w-4,34,((0,(255,190,120)),(0.10,(240,128,44)),(0.5,(214,92,20)),(0.52,(190,76,12)),(1,(226,112,36))) if act else ((0,(200,188,176)),(0.5,(160,146,132)),(1,(176,162,148)))); P.paste(t,B(2,2)); d=ImageDraw.Draw(P); d.rectangle(B(5,36,w-5,h-5),fill=body+(255,))
    m=Image.new('L',P.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,P.width-1,P.height+40),radius=9*K,fill=255); P.putalpha(m); x=14
    if icon: flower(d,22,19,11,icon); x=40
    d.text(B(x+1,20.5),title,font=f_(16),fill=(70,24,0,200),anchor='lm'); d.text(B(x,19),title,font=f_(16),fill=(255,250,242,255),anchor='lm')
    for i,(c,s) in enumerate((((206,54,34),'x'),((190,82,20),'o'),((190,82,20),'_'))):
        X=w-32-i*28; d.rounded_rectangle(B(X,7,X+24,30),radius=5*K,fill=c+(255,),outline=(255,226,196,255),width=3)
        if s=='x': d.line(B(X+7,13,X+17,24),fill='white',width=5); d.line(B(X+17,13,X+7,24),fill='white',width=5)
        elif s=='o': d.rectangle(B(X+7,13,X+17,24),outline='white',width=4)
        else: d.line(B(X+7,23,X+17,23),fill='white',width=6)
    return P,d
def arr(P,key): return reg(key,np.asarray(P.convert('RGBA')))
@functools.lru_cache(None)
def cursor():
    P,d=cv(44,56); q=[(3,2),(3,40),(12,32),(19,49),(26,46),(19,30),(32,30)]; d.polygon([B(x+3,y+4) for x,y in q],fill=(0,0,0,110)); d.polygon([B(*p) for p in q],fill=(255,255,255,255)); d.line([B(*p) for p in q+q[:1]],fill=(20,16,14,255),width=4); return arr(P,'cur')
@functools.lru_cache(maxsize=16)
def bezel(led=1):
    p=130; P,d=cv(DW+2*p,DH+2*p+60); d.rounded_rectangle((0,0,P.width-1,P.height-1),radius=70*K,fill=(30,27,26,255)); d.rounded_rectangle(B(10,10,DW+2*p-10,DH+2*p+50),radius=62*K,outline=(70,62,58,255),width=6); d.rounded_rectangle(B(p-26,p-26,p+DW+26,p+DH+26),radius=40*K,fill=(8,7,7,255)); d.ellipse(B(DW/2+p+170,DH+p+94,DW/2+p+186,DH+p+110),fill=(120,255,120,255) if led else (60,50,46,255)); d.text(B(DW/2+p,DH+p+102),'SyncMaestro 17',font=f_(30,0),fill=(120,110,104,255),anchor='mm')
    P=P.filter(ImageFilter.GaussianBlur(1)); return arr(P,('bez',led))
@functools.lru_cache(maxsize=8)
def wall(path,k=0.62):
    a=Image.open(path).convert('RGB'); w,h=a.size; hh=int(w*DH/DW); y=int((h-hh)*0.42); a=a.crop((0,y,w,y+hh)).resize((DW*K//2,DH*K//2),Image.LANCZOS); x=np.asarray(a).astype(np.float32)*k; o=np.dstack([np.clip(x,0,255),np.full(x.shape[:2],255.0)]).astype(np.uint8); return reg(('wall',path,k),cv2.resize(o,(DW*K,DH*K),interpolation=cv2.INTER_CUBIC))
@functools.lru_cache(maxsize=32)
def icon(kind,name):
    P,d=cv(130,136); x=65
    if kind=='pc': d.rounded_rectangle(B(33,12,97,60),radius=8,fill=(210,204,194,255),outline=(90,84,78,255),width=3); d.rectangle(B(39,18,91,53),fill=(196,96,30,255)); d.rectangle(B(50,62,80,68),fill=(180,172,160,255)); d.rounded_rectangle(B(38,68,92,76),radius=4,fill=(210,204,194,255))
    if kind=='dir': d.rounded_rectangle(B(32,18,62,40),radius=8,fill=(224,150,60,255)); d.rounded_rectangle(B(32,26,98,74),radius=8,fill=(250,190,100,255),outline=(170,100,30,255),width=3)
    if kind=='doc': d.rectangle(B(42,8,88,74),fill=(250,248,244,255),outline=(120,112,104,255),width=3); [d.line(B(49,20+i*9,81 if i<5 else 66,20+i*9),fill=(150,142,134,255),width=3) for i in range(6)]
    if kind=='bin': d.polygon([B(40,20),B(90,20),B(84,76),B(46,76)],fill=(214,208,200,220),outline=(110,104,98,255)); [d.line(B(50+i*10,26,51+i*9,72),fill=(120,114,108,255),width=3) for i in range(4)]; d.rectangle(B(36,14,94,21),fill=(190,184,176,255))
    if kind=='l2': d.rounded_rectangle(B(35,10,95,72),radius=14,fill=(24,14,10,255),outline=(214,110,40,255),width=5); d.text(B(65,42),'II',font=f_(40),fill=(255,170,90,255),anchor='mm')
    if kind=='avi': d.rounded_rectangle(B(38,8,92,74),radius=6,fill=(44,36,32,255),outline=(200,190,180,255),width=3); d.polygon([B(56,26),B(56,56),B(80,41)],fill=(255,150,64,255))
    for i,l in enumerate(name.split('\n')): d.text(B(x+1,94+i*20),l,font=f_(14.5,0),fill=(0,0,0,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0,150)); d.text(B(x,93+i*20),l,font=f_(14.5,0),fill=(255,252,246,255),anchor='mm')
    return arr(P,('ic',kind,name))
@functools.lru_cache(maxsize=256)
def taskbar(tm,date,yr,tabs=('Lineage II','Контакты','Плеер')):
    """the bar grows older: 2007 glossy, 2010 glass, 2016 flat, 2024 rounded"""
    P,d=cv(DW,50); f=f_(17)
    if yr<2010:
        P.paste(grad(DW,50,((0,(120,106,96)),(0.06,(64,56,50)),(0.48,(34,29,26)),(0.52,(16,13,12)),(1,(40,33,29)))),(0,0)); P.paste(grad(136,50,((0,(255,196,130)),(0.08,(246,140,54)),(0.5,(214,92,18)),(0.52,(178,68,8)),(1,(236,124,42)))),(0,0)); d.text(B(74,26),'Пуск',font=f_(24),fill=(90,30,0,255),anchor='mm'); d.text(B(73,24),'Пуск',font=f_(24),fill=(255,250,242,255),anchor='mm')
        for i,s in enumerate(tabs): x=160+i*220; d.rounded_rectangle(B(x,6,x+208,45),radius=10,fill=(92,78,68,255) if i==0 else (56,48,43,255),outline=(150,130,114,255),width=3); d.text(B(x+16,26),s,font=f_(16,0),fill=(255,246,236,255),anchor='lm')
        d.rectangle(B(DW-150,0,DW,50),fill=(84,46,20,255)); d.line(B(DW-150,0,DW-150,50),fill=(200,130,80,255),width=3)
    elif yr<2016:
        P.paste(grad(DW,50,((0,(170,150,136)),(0.04,(96,80,70)),(1,(58,46,40)))),(0,0)); d.ellipse(B(10,1,58,49),fill=(208,96,26,255),outline=(255,214,170,255),width=4); [d.rectangle(B(24+i*11,16+j*10,33+i*11,24+j*10),fill='white') for i in (0,1) for j in (0,1)]
        for i in range(4): x=80+i*66; d.rounded_rectangle(B(x,4,x+58,46),radius=8,fill=(130,110,98,255),outline=(210,190,176,255),width=3)
    elif yr<2022:
        d.rectangle(B(0,0,DW,50),fill=(24,20,18,255)); [d.rectangle(B(16+i*12,14+j*12,26+i*12,24+j*12),fill='white') for i in (0,1) for j in (0,1)]; d.rectangle(B(56,6,330,44),fill=(60,54,50,255)); d.text(B(72,25),'Поиск',font=f_(16,0),fill=(180,172,164,255),anchor='lm')
    else:
        d.rectangle(B(0,0,DW,50),fill=(238,234,228,255)); [d.rounded_rectangle(B(620+i*56,6,658+i*56,44),radius=16,fill=((214,96,26),(120,112,106),(70,64,60),(196,150,110),(150,142,136))[i]+(255,)) for i in range(5)]
    c=(40,34,30,255) if yr>=2022 else (255,246,234,255); d.text(B(DW-75,17),tm,font=f_(20),fill=c,anchor='mm'); d.text(B(DW-75,38),date,font=f_(14.5),fill=c,anchor='mm'); return arr(P,('tb',tm,date,yr))
