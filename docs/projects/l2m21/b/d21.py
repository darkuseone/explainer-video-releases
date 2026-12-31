# l2m21 design kit «Halide & Glass» («Серебро и стекло», design/philosophy.md).
# The past = photographic prints and 35 mm film on a dark desk, with the orange date imprint of a point-and-shoot camera.
# The present = black glass: an iPhone with Markus's own recording, the imprint turns into clean white light.
# Two type voices: Lora Bold (words that are spoken) and IBM Plex Mono (everything that measures).
import math, random, functools, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W,H=1080,1920
FD=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../fonts')+'/'

NIGHT=(14,12,11)          # warm near-black desk
NIGHT_HI=(40,33,27)       # pool of lamp light on the desk
PAPER=(241,235,222)       # print border
CAPC=(245,239,227)        # caption cream
STAMP=(255,124,30)        # date imprint
STAMP_HOT=(255,222,170)
EDGE=(226,166,86)         # film edge print
GLASS=(5,6,8)
WHITE=(250,250,250)
FILM=(16,13,12)

@functools.lru_cache(None)
def F(name,size): return ImageFont.truetype(FD+name,size)
LORA=lambda s: F('Lora-Bold.ttf',s)
LORAI=lambda s: F('Lora-BoldItalic.ttf',s)
MONO=lambda s: F('IBMPlexMono-Regular.ttf',s)
MONOB=lambda s: F('IBMPlexMono-Bold.ttf',s)

def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**3
def lerp(a,b,x): return a+(b-a)*x

def cover(im,w_,h_,z=1.0,cx=0.5,cy=0.5):
    s=max(w_/im.width,h_/im.height)*z
    nw,nh=max(w_,int(im.width*s+0.5)),max(h_,int(im.height*s+0.5))
    im2=im.resize((nw,nh),Image.BICUBIC)
    x=int((nw-w_)*cx); y=int((nh-h_)*cy); return im2.crop((x,y,x+w_,y+h_))

def with_alpha(im,a):
    if a>=0.999: return im
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*max(0.0,a)))); return im

# ---------- the desk ----------
@functools.lru_cache(None)
def desk(lamp=(0.30,0.18),k=1.0):
    """warm near-black surface, one soft pool of lamp light, fine even grain"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    d=np.sqrt(((xx/W-lamp[0])/0.75)**2+((yy/H-lamp[1])/0.55)**2)
    m=np.exp(-d*d*2.2)*k
    a=np.array(NIGHT,np.float32)*(1-m[...,None])+np.array(NIGHT_HI,np.float32)*m[...,None]
    a+=np.random.RandomState(7).normal(0,2.2,(H,W,1))
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
@functools.lru_cache(None)
def glass_bg():
    """the present: black glass, a faint cool reflection from the top"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    m=np.exp(-((yy/H-0.05)/0.35)**2)*0.9+np.exp(-(((xx/W)*0.8+(yy/H)*0.4-0.62)/0.05)**2)*0.18
    a=np.array(GLASS,np.float32)[None,None,:]+m[...,None]*np.array([16,18,22],np.float32)
    a+=np.random.RandomState(9).normal(0,1.2,(H,W,1))
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')

_GR=[np.random.RandomState(100+i).normal(0,1,(H//2,W//2)).astype(np.float32) for i in range(6)]
def grain(b,fi,amt=5.0):
    """animated film grain over the whole frame (half-res noise, cycled)"""
    n=_GR[fi%6]; n=np.repeat(np.repeat(n,2,0),2,1)
    a=np.asarray(b).astype(np.float32); a[...,:3]+=n[...,None]*amt
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8),b.mode)

# ---------- seven-segment date imprint ----------
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g'}
def _segs(w,h,t,gap):
    def hs(y,x0,x1): return [(x0+gap,y),(x0+gap+t/2,y-t/2),(x1-gap-t/2,y-t/2),(x1-gap,y),(x1-gap-t/2,y+t/2),(x0+gap+t/2,y+t/2)]
    def vs(x,y0,y1): return [(x,y0+gap),(x+t/2,y0+gap+t/2),(x+t/2,y1-gap-t/2),(x,y1-gap),(x-t/2,y1-gap-t/2),(x-t/2,y0+gap+t/2)]
    a=t/2
    return {'a':hs(a,a,w-a),'g':hs(h/2,a,w-a),'d':hs(h-a,a,w-a),'f':vs(a,a,h/2),'e':vs(a,h/2,h-a),'b':vs(w-a,a,h/2),'c':vs(w-a,h/2,h-a)}
def _adv(ch,h):
    return {' ':0.40,"'":0.30,'.':0.30,':':0.34}.get(ch,0.86)*h
@functools.lru_cache(None)
def seg_mask(text,h,slant=0.11,ghost=False,ss=4):
    Hh=h*ss; w=0.56*Hh; t=0.13*Hh; gap=0.17*t; pad=int(0.25*Hh)
    tw=sum(_adv(ch,Hh) for ch in text)-0.30*Hh
    M=Image.new('L',(int(tw+2*pad+slant*Hh),int(Hh+2*pad)),0); d=ImageDraw.Draw(M)
    P=_segs(w,Hh,t,gap); x=pad
    for ch in text:
        if ch in SEG or (ghost and ch.isdigit()):
            for s in ('abcdefg' if ghost else SEG[ch]): d.polygon([(x+px,pad+py) for px,py in P[s]],fill=255)
        elif ch=="'":
            d.polygon([(x+0.02*Hh,pad),(x+0.02*Hh+t,pad),(x+0.02*Hh+t*0.55,pad+0.26*Hh),(x+0.02*Hh-t*0.15,pad+0.26*Hh)],fill=255)
        elif ch=='.':
            d.rectangle((x+0.03*Hh,pad+Hh-t,x+0.03*Hh+t,pad+Hh),fill=255)
        elif ch==':':
            for yy in (0.3,0.7): d.rectangle((x+0.06*Hh,pad+Hh*yy-t/2,x+0.06*Hh+t,pad+Hh*yy+t/2),fill=255)
        x+=_adv(ch,Hh)
    base=pad+Hh
    M=M.transform(M.size,Image.AFFINE,(1,slant,-slant*base,0,1,0),resample=Image.BICUBIC)
    return M.resize((M.width//ss,M.height//ss),Image.LANCZOS)

@functools.lru_cache(None)
def stamp_img(text,h,col=STAMP,hot=STAMP_HOT,glow=1.0,ghost=0.0):
    """the imprint: soft burned-in core, hot centre, two halation layers"""
    m=seg_mask(text,h); pad=int(h*0.7)
    M=ImageOps.expand(m,pad,0)
    out=Image.new('RGBA',M.size,(0,0,0,0))
    def lay(mask,c,a):
        L=Image.new('RGBA',M.size,c+(0,)); L.putalpha(mask.point(lambda v:int(min(255,v*a)))); out.alpha_composite(L)
    if ghost>0:
        lay(ImageOps.expand(seg_mask(text,h,ghost=True),pad,0),col,ghost)
    lay(M.filter(ImageFilter.GaussianBlur(h*0.30)),col,0.55*glow)
    lay(M.filter(ImageFilter.GaussianBlur(h*0.085)),col,0.95*glow)
    lay(M.filter(ImageFilter.GaussianBlur(max(0.6,h*0.012))),col,1.0)
    core=M.filter(ImageFilter.MinFilter(3 if h<90 else 5)).filter(ImageFilter.GaussianBlur(max(0.8,h*0.02)))
    lay(core,hot,0.85)
    return out

# ---------- prints ----------
def print_tone(im,fade=0.0,desat=0.0,warm=1.0,seed=0):
    """paper print: lifted blacks, rolled highlights, a little warmth, slight edge falloff"""
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255
    g=a.mean(2,keepdims=True); a=g+(a-g)*(0.9-desat*0.9)
    a=0.06+0.88*a**0.95
    a[...,0]*=1+0.035*warm; a[...,2]*=1-0.07*warm
    if fade>0: a=a*(1-fade)+np.array([0.80,0.75,0.66])*fade*(0.55+0.45*g)
    h_,w_=a.shape[:2]; yy=np.linspace(-1,1,h_)[:,None]; xx=np.linspace(-1,1,w_)[None,:]
    a*=(1-0.13*(xx**2+yy**2)**1.4)[...,None]
    return Image.fromarray(np.clip(a*255,0,255).astype(np.uint8))

@functools.lru_cache(None)
def paper(w_,h_,seed=0):
    rs=np.random.RandomState(seed); a=np.ones((h_,w_,3),np.float32)*np.array(PAPER,np.float32)
    a+=rs.normal(0,2.0,(h_,w_,1))
    yy=np.linspace(-1,1,h_)[:,None]; xx=np.linspace(-1,1,w_)[None,:]
    a-=(8*(xx**2+yy**2))[...,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def print_card(photo,pw,ph,date=None,seed=0,fade=0.0,desat=0.0,border=None,stamp_h=None,stamp_col=STAMP,toned=True):
    """a matte print with a thin cream border; photo is an RGB image already sized pw x ph"""
    b=border if border is not None else max(14,int(round(pw*0.03)))
    card=paper(pw+2*b,ph+2*b,seed).copy()
    ph_=print_tone(photo,fade,desat,seed=seed) if toned else photo.convert('RGB')
    card.paste(ph_,(b,b))
    d=ImageDraw.Draw(card); d.rectangle((b-1,b-1,b+pw,b+ph),outline=(196,186,168))
    card=card.convert('RGBA')
    if date:
        sh=stamp_h or max(22,int(ph*0.075)); S=stamp_img(date,sh,col=stamp_col,hot=STAMP_HOT if stamp_col==STAMP else (255,255,255))
        pad=int(sh*0.7)
        card.alpha_composite(S,(int(b+pw-S.width+pad-sh*0.55),int(b+ph-S.height+pad-sh*0.5)))
    return card

def tape(w_,h_,seed=1):
    """a strip of matte tape with torn ends"""
    rs=random.Random(seed); T=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(T)
    pts=[(0,0)]
    for y in range(0,h_+1,max(3,h_//9)): pts.append((rs.uniform(0,7),y))
    pts+= [(0,h_),(w_,h_)]
    for y in range(h_,-1,-max(3,h_//9)): pts.append((w_-rs.uniform(0,7),y))
    pts+=[(w_,0)]
    d.polygon(pts,fill=(232,226,208,150))
    a=np.asarray(T).astype(np.float32); a[...,3]*=np.clip(1+np.random.RandomState(seed).normal(0,0.06,(h_,w_)),0,1.2)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def place(base,card,cx,cy,rot=0.0,scale=1.0,alpha=1.0,shadow=1.0,lift=0.0):
    """rotate with an anti-aliased edge, soft contact + ambient shadow from one light (top-left)"""
    if scale!=1.0: card=card.resize((max(1,int(card.width*scale)),max(1,int(card.height*scale))),Image.BICUBIC)
    c=ImageOps.expand(card,4,(0,0,0,0)) if card.mode=='RGBA' else card
    if abs(rot)>0.01: c=c.rotate(rot,resample=Image.BICUBIC,expand=True)
    if alpha<1: c=with_alpha(c,alpha)
    x=int(cx-c.width/2); y=int(cy-c.height/2)
    if shadow>0:
        A=c.getchannel('A'); pad=60
        Sm=ImageOps.expand(A,pad,0)
        for blur,op,dx,dy in ((10+lift*20,0.55,8+lift*18,14+lift*30),(38+lift*30,0.35,14+lift*24,34+lift*40)):
            L=Image.new('RGBA',Sm.size,(0,0,0,0)); L.putalpha(Sm.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*op*shadow*alpha)))
            base.alpha_composite(L,(int(x-pad+dx),int(y-pad+dy)))
    base.alpha_composite(c,(x,y))
    return base

# ---------- 35 mm film strip (horizontal: 36 x 24 mm frames, 8 KS perforations per frame) ----------
def film_strip(frames,fh,offset=0.0,first_no=12,width=W,seed=0,label='400  ·  2006'):
    """frames: list of RGB images (any size). Returns RGBA strip of the given width; offset in px slides the film left."""
    s=fh/24.0; FH=int(round(35*s)); pitch=38*s; fw=36*s; top=(35-24)/2*s
    S=Image.new('RGBA',(width,FH),FILM+(255,)); d=ImageDraw.Draw(S)
    k0=int(offset//pitch)-1
    for k in range(k0,k0+int(width/pitch)+3):
        x0=k*pitch-offset+(pitch-fw)/2
        if x0>width or x0+fw<0: continue
        im=frames[k%len(frames)]
        fr=print_tone(cover(im,int(fw),int(fh)),desat=0.05)
        m=Image.new('L',fr.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,fr.width-1,fr.height-1),radius=int(0.6*s),fill=255)
        S.paste(fr,(int(x0),int(top)),m)
        # edge print under the bottom perforations: frame number + half-frame arrow
        f=MONOB(max(11,int(1.45*s))); n=first_no+k
        d.text((x0+fw*0.5,FH-0.95*s),f'{n}',font=f,fill=EDGE+(230,),anchor='mm')
        xa=x0+fw*0.5+pitch*0.5; d.text((xa+0.45*s,FH-0.95*s),f'{n}A',font=f,fill=EDGE+(200,),anchor='mm')
        tx=xa-f.getlength(f'{n}A')/2-0.2*s; ty=FH-0.95*s
        d.polygon([(tx-0.75*s,ty-0.45*s),(tx,ty),(tx-0.75*s,ty+0.45*s)],fill=EDGE+(200,))
        if k%2==0: d.text((x0+fw*0.15,0.95*s),label,font=MONO(max(10,int(1.3*s))),fill=EDGE+(170,),anchor='lm')
    # KS perforations 2.8 x 1.98 mm, pitch 4.75 mm, 2 mm from the edge: cut-outs
    A=S.getchannel('A'); dA=ImageDraw.Draw(A); pp=4.75*s; pw_,ph_=2.8*s*0.72,1.98*s
    j0=int(offset//pp)-1
    for j in range(j0,j0+int(width/pp)+3):
        x=j*pp-offset
        for y in (2.0*s, FH-2.0*s-ph_):
            dA.rounded_rectangle((x,y,x+pw_,y+ph_),radius=0.35*s,fill=0)
            d.rounded_rectangle((x-1,y-1,x+pw_+1,y+ph_+1),radius=0.35*s+1,outline=(150,140,124,255),width=1)
    S.putalpha(A)
    return S

# ---------- type ----------
def text_img(s,font,fill,shadow=0.75,pad=30,spacing=0):
    if spacing:
        ws=[font.getlength(ch) for ch in s]; tw=int(sum(ws)+spacing*(len(s)-1)); bb=font.getbbox('ЁЙQ')
        L=Image.new('RGBA',(tw+2*pad,bb[3]-bb[1]+2*pad+10),(0,0,0,0)); d=ImageDraw.Draw(L); x=pad
        for ch,wd in zip(s,ws): d.text((x,pad-bb[1]),ch,font=font,fill=fill); x+=wd+spacing
    else:
        bb=font.getbbox(s); L=Image.new('RGBA',(bb[2]-bb[0]+2*pad,bb[3]-bb[1]+2*pad),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.text((pad-bb[0],pad-bb[1]),s,font=font,fill=fill)
    if shadow>0:
        Sh=L.getchannel('A').filter(ImageFilter.GaussianBlur(pad*0.33))
        O=Image.new('RGBA',L.size,(0,0,0,0)); O.putalpha(Sh.point(lambda v:int(v*shadow)))
        O2=Image.new('RGBA',L.size,(0,0,0,0)); O2.alpha_composite(O,(0,max(2,pad//8))); O2.alpha_composite(L); L=O2
    return L
def mono_label(s,size=30,col=CAPC,a=0.62,spacing=None):
    return text_img(s,MONO(size),col+(int(255*a),),shadow=0.0,pad=8,spacing=size*0.12 if spacing is None else spacing)
