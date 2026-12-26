# l2box compositor: green-screen gift box (720x1280, 30 fps) + HeyGen Video 1 insert (box contents) + L2Meta graphics.
# Soft key with despill, insert tracked to the green area per frame, inner shadow from the box walls, warm light spill
# onto the cardboard, colour/grain match, watermark (@sillybaloo, frames 128-157) removed by template tracking + inpaint.
# Output 1080x1920, source length + 1.0 s hold so the text can be read. usage: python3 comp.py [still <frame> <out.png>]
import os, sys, glob, json, math, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont

B=os.path.dirname(os.path.abspath(__file__))+'/'
S='/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/box/'
SRC="/root/.claude/uploads/1daf0731-67b3-5928-83d9-53622580d33d/a88da41e-aiodownloader--Baloo_Dalmatian_on_Instagram_22CHRISTMAS_GIFT_A_tr-6145795.mp4"
FD=os.path.abspath(B+'../../fonts')+'/'
A7=os.path.abspath(B+'../l2m07/b/assets')+'/'
FPS=30; W0,H0=720,1280; W,H=1080,1920
EXTRA=30                                   # +1.0 s hold at the end
FR=sorted(glob.glob(S+'fr/f*.jpg')); NSRC=len(FR); NOUT=NSRC+EXTRA
INS=sorted(glob.glob(S+'ins/i*.png')); NI=len(INS)
GOLD=(232,184,96); GOLD2=(255,226,150); CREAM=(246,234,210)

# ---------- key ----------
def keymask(a):
    r,g,b=a[...,0],a[...,1],a[...,2]
    k=np.clip((g-np.maximum(r,b)-35)/45.0,0,1)
    return k
def despill(a):
    a=a.copy(); lim=np.maximum(a[...,0],a[...,2])*1.03; a[...,1]=np.minimum(a[...,1],lim); return a

# ---------- placement: rows where the green covers most of the width, smoothed over time ----------
@functools.lru_cache(None)
def rects():
    raw=[]
    for f in FR:
        a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
        k=keymask(a)>0.5; rows=np.nonzero(k.mean(1)>0.6)[0]
        raw.append((rows.min(),rows.max()) if len(rows)>40 else None)
    first=next(i for i,r in enumerate(raw) if r and i>=215)
    out=[]; last=raw[first]
    for i,r in enumerate(raw):
        if i<first or r is None or (r[1]-r[0])<500: out.append(last if i>=first else raw[first])
        else: out.append(r); last=r
    y0=np.array([o[0] for o in out],float); y1=np.array([o[1] for o in out],float)
    k=np.ones(9)/9; y0=np.convolve(np.pad(y0,4,mode='edge'),k,'valid'); y1=np.convolve(np.pad(y1,4,mode='edge'),k,'valid')
    return [(int(a),int(b)) for a,b in zip(y0,y1)]

# ---------- watermark ----------
@functools.lru_cache(None)
def wm_template():
    g=cv2.imread(FR[133],0); return cv2.subtract(g,cv2.medianBlur(g,15))[400:490,232:368]
def remove_wm(n,a):
    if not (126<=n<=158): return a
    g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY); hp=cv2.subtract(g,cv2.medianBlur(g,15))
    T=wm_template(); r=cv2.matchTemplate(hp[150:800],T,cv2.TM_CCOEFF_NORMED); _,mx,_,loc=cv2.minMaxLoc(r)
    if mx<0.6: return a
    x,y=loc[0],loc[1]+150; h,w=T.shape
    m=np.zeros(g.shape,np.uint8); sub=hp[y:y+h,x:x+w]
    m[y:y+h,x:x+w]=((sub>10)*255).astype(np.uint8)
    m=cv2.dilate(m,np.ones((5,5),np.uint8))
    return cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)

# ---------- insert timing: 0.8x speed, first frame held until 5.8 s ----------
def ins_frame(t):
    st=(t-5.8)*0.8
    x=min(max(st,0),(NI-1)/24.0)*24.0; i0=int(x); f=x-i0; i1=min(NI-1,i0+1)
    a=np.asarray(Image.open(INS[i0]).convert('RGB')).astype(np.float32)
    if f>0.02: a=a*(1-f)+np.asarray(Image.open(INS[i1]).convert('RGB')).astype(np.float32)*f
    return a

def fit(ins,w,h,zoom=1.18):
    hh,ww=ins.shape[:2]; s=max(w/ww,h/hh)*zoom
    im=Image.fromarray(ins.astype(np.uint8)).resize((int(ww*s)+1,int(hh*s)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return np.asarray(im.crop((x,y,x+w,y+h))).astype(np.float32)

def grade(x,rng):
    g=x.mean(2,keepdims=True); x=g+(x-g)*0.86            # a bit less saturated, like the phone footage
    x=x*0.92+8                                            # lift blacks, tame highlights
    x[...,2]*=0.95
    x=cv2.GaussianBlur(x,(0,0),0.7)                       # camera softness
    x=x+rng.normal(0,3.2,x.shape[:2])[...,None]           # grain
    return x

# ---------- graphics ----------
@functools.lru_cache(None)
def F(name,size,wt=None):
    f=ImageFont.truetype(FD+name,size)
    if wt:
        try: f.set_variation_by_axes([wt])
        except Exception: pass
    return f
@functools.lru_cache(None)
def meta_logo(wd):
    im=Image.open(A7+'end_logo.png').convert('RGB').crop((215,680,865,960))
    a=np.asarray(im).astype(np.float32); lum=a.max(2)
    al=np.clip((lum-40)*3.2,0,255).astype(np.uint8)
    L=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); L.putalpha(Image.fromarray(al))
    s=wd/L.width; return L.resize((wd,int(L.height*s)),Image.LANCZOS)
def ease(x): x=min(1,max(0,x)); return 1-(1-x)**3
def gold_text(s,font,t):
    bb=font.getbbox(s); w_=bb[2]-bb[0]+80; h_=bb[3]-bb[1]+80
    L=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((40-bb[0],46-bb[1]),s,font=font,fill=(0,0,0,210),stroke_width=10,stroke_fill=(0,0,0,210)); L=L.filter(ImageFilter.GaussianBlur(9))
    M=Image.new('L',(w_,h_),0); ImageDraw.Draw(M).text((40-bb[0],40-bb[1]),s,font=font,fill=255)
    yy=np.linspace(0,1,h_)[:,None]; xx=np.linspace(0,1,w_)[None,:]
    g=np.array(GOLD2,float)*(1-yy[...,None])+np.array(GOLD,float)*yy[...,None]; g=np.broadcast_to(g,(h_,w_,3)).copy()
    band=(xx*0.8+yy*0.3)-((t*0.5)%1.6-0.3); g+=np.exp(-(band/0.07)**2)[...,None]*np.array([80,70,50])
    C=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).convert('RGBA'); C.putalpha(M); L.alpha_composite(C); return L
def plain_text(s,font,col):
    bb=font.getbbox(s); w_=bb[2]-bb[0]+60; h_=bb[3]-bb[1]+60
    L=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((30-bb[0],34-bb[1]),s,font=font,fill=(0,0,0,220),stroke_width=7,stroke_fill=(0,0,0,220)); L=L.filter(ImageFilter.GaussianBlur(6))
    ImageDraw.Draw(L).text((30-bb[0],30-bb[1]),s,font=font,fill=col+(255,)); return L
def fadein(im,a):
    if a>=1: return im
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); return im

T_LOGO,T_TITLE,T_OS,T_LINK=8.0,8.45,8.95,9.45
def graphics(b,t):
    if t<T_LOGO: return
    # soft dark backing for readability (top over the lid, bottom over the front wall)
    a0=ease((t-T_LOGO)/0.4)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for y in range(170,560): d.line((0,y,W,y),fill=(8,5,3,int(a0*215*math.sin(math.pi*(y-170)/390))))
    for y in range(1240,1530): d.line((0,y,W,y),fill=(8,5,3,int(a0*175*math.sin(math.pi*(y-1240)/290))))
    b.alpha_composite(L)
    p=ease((t-T_LOGO)/0.5); lg=meta_logo(int(600*(0.86+0.14*p)))
    glow=lg.filter(ImageFilter.GaussianBlur(16)); b.alpha_composite(fadein(glow,0.8*p),(W//2-glow.width//2,365-glow.height//2))
    b.alpha_composite(fadein(lg,p),(W//2-lg.width//2,365-lg.height//2))
    if t>=T_TITLE:
        p=ease((t-T_TITLE)/0.4); L=gold_text('МОБИЛЬНАЯ LINEAGE 2',F('Unbounded-Variable.ttf',56,900),t)
        b.alpha_composite(fadein(L,p),(W//2-L.width//2,int(1320-L.height/2+30*(1-p))))
    if t>=T_OS:
        p=ease((t-T_OS)/0.35); L=plain_text('iOS  ·  Android',F('Oswald-Variable.ttf',58,600),CREAM)
        b.alpha_composite(fadein(L,p),(W//2-L.width//2,int(1395-L.height/2+20*(1-p))))
    if t>=T_LINK:
        p=ease((t-T_LINK)/0.35); L=plain_text('ссылка в шапке профиля',F('Oswald-Variable.ttf',52,500),GOLD2)
        b.alpha_composite(fadein(L,p),(W//2-L.width//2,int(1460-L.height/2+20*(1-p))))

# ---------- frame ----------
def frame(n):
    t=n/FPS; sn=min(n,NSRC-1)
    a=np.asarray(Image.open(FR[sn]).convert('RGB'))
    a=remove_wm(sn,np.ascontiguousarray(a)).astype(np.float32)
    k=keymask(a)
    if k.max()>0.05:
        y0,y1=rects()[sn]
        rng=np.random.default_rng(n)
        r0,r1=max(0,y0-40),min(H0-1,y1+90)                             # fit with margin so the opening never runs past the insert
        ins=grade(fit(ins_frame(t),W0,r1-r0+1),rng)
        layer=cv2.copyMakeBorder(ins,r0,H0-1-r1,0,0,cv2.BORDER_REFLECT)
        # green specks above the opening (flap edges, around the hand): warm light leaking out of the box, not content
        glow=cv2.GaussianBlur(ins,(0,0),25).mean((0,1))*1.35+np.array([40,22,0])
        above=(np.arange(H0)<y0-25)[:,None,None]
        layer=np.where(above,np.clip(glow,0,255)[None,None,:]*np.ones_like(layer),layer)
        band=np.zeros(H0,bool); band[max(0,y0-25):y1+26]=True
        k=np.where(band[:,None],k,np.clip((k-0.55)*2.2,0,1))          # outside the box opening: only solid green
        m=cv2.GaussianBlur(k,(0,0),1.8)                                # feathered matte
        inner=cv2.GaussianBlur(k,(0,0),30)                             # distance-like falloff from the walls
        shade=np.clip(0.38+0.8*inner,0.38,1.0)
        top=np.clip((np.arange(H0)[:,None]-y0)/110.0,0,1); shade*=np.where(np.arange(H0)[:,None]<y0-25,1.0,0.72+0.28*top)   # back wall shadow
        layer=layer*shade[...,None]
        src=despill(a)
        out=src*(1-m[...,None])+layer*m[...,None]
        # warm light spilling out of the box onto the cardboard edges
        lum=cv2.GaussianBlur(layer.mean(2)*k,(0,0),38)
        spill=np.clip(lum/255.0,0,1)*(1-m)*0.55
        out=out+spill[...,None]*np.array([255,190,110])*0.55
        a=np.clip(out,0,255)
    im=Image.fromarray(a.astype(np.uint8)).resize((W,H),Image.LANCZOS).convert('RGBA')
    graphics(im,t)
    return im.convert('RGB')

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='still':
        frame(int(sys.argv[2])).save(sys.argv[3]); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','ffv1','-level','3',S+'comp.mkv'],stdin=subprocess.PIPE)
    for n in range(NOUT): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait(); print('frames',NOUT)
