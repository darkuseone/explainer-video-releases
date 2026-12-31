# l2m25 renderer: «Тебе было 15, и у тебя была вся ночь» — a player in 2006 and the same player with 20 free minutes in 2026.
# Built by mk_r25.py from the l2m24 engine. Footage = real PC Lineage 2 from earlier videos + Markus's iPhone recordings (m_*, r_*).
# xAI stills (b/gen) are photos of rooms and things only; the game on the CRT and on the phone is real footage keyed into flat blue screens.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <out_prefix> <t...> | cover <out.png>
import math, random, json, sys, os, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

W,H,FPS=1080,1920,25
B=os.path.dirname(os.path.abspath(__file__))+'/'
FD=os.path.abspath(B+'../../../fonts')+'/'
KO='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'      # Hangul (system font)
L10=os.path.abspath(B+'../../l2m10')+'/'
G12=B+'gen/'                      # xAI grok-imagine-image-2.0 stills (720x1280)
G13=os.path.abspath(B+'../../l2m13/b/gen')+'/'   # l2m13 stills (pcbang, hall)
SHD=[os.path.abspath(B+f'../../{x}/b/shots')+'/' for x in ('l2m18','l2m20','l2m22','l2m19')]+[os.path.abspath(B+'../../l2m15/b/shots')+'/',os.path.abspath(B+'../../l2m14/b/shots')+'/',L10+'b/shots/',os.path.abspath(B+'../../l2m09/b/shots')+'/',os.path.abspath(B+'../../l2m07/b/shots')+'/',os.path.abspath(B+'../../l2m08/b/shots')+'/',os.path.abspath(B+'../../l2m02/b/shots')+'/']
A7=os.path.abspath(B+'../../l2m07/b/assets')+'/'
STYLE=os.environ.get('STYLE','B')
PAL={'A':dict(name='ЛЁД',acc=(124,224,255),acc2=(40,146,236),panel=(8,15,26),tint=(5,10,18),flash=(226,242,255)),
     'B':dict(name='ТЁПЛЫЙ',acc=(255,138,46),acc2=(232,100,22),panel=(18,15,13),tint=(12,10,9),flash=(255,238,220)),
     'C':dict(name='НЕОН',acc=(255,92,176),acc2=(150,92,255),panel=(20,10,28),tint=(12,5,18),flash=(255,226,246))}[STYLE]
ACC=PAL['acc']; ACC2=PAL['acc2']; PANEL=PAL['panel']
CREAM=(238,241,245); GOLD=ACC2; GOLD2=ACC; INK=(12,13,14); RED=(255,70,64); PAPER=ACC
YEL=ACC; BLUE=(255,255,255)
OFF=0.10                      # story voice starts here
WY,WH=470,608                 # 16:9 window
CAPY=1232                     # caption centre (social UI starts ~1500)

WD=json.load(open(B+'../v/words_chk.json'))
WC=json.load(open(L10+'v/words_cta3.json'))           # l2m10 v2 CTA: «А поиграть в мобильную линейку можно по ссылке в шапке профиля, и мы получим бонусы вдвоём»
def w(i): return WD[i][0]+OFF
def c(i): return WD[i][0]+OFF-0.08      # cut point just before word i
AV0=round(WD[-1][1]+OFF+0.08,2)       # game ends -> avatar card drops in from the top (v2)
DROP=0.30                             # fall time, lands at AV0+DROP with a bounce + shake
CTA0=AV0+DROP+0.04                    # CTA speech starts right after the landing
AVS=CTA0-0.15                         # HeyGen clip start (its audio has a 0.15 s lead)
TLNK=AV0+DROP+0.35                    # link pill pops in under the avatar
SHR=TLNK-0.35                         # (mix: pill pop sound = SHR+0.35)
TCLK=CTA0+[x[0] for x in WC if x[2].lower().startswith('ссылк')][0]   # click on the link ("ссылке")
TPH=CTA0+[x[0] for x in WC if x[2].lower().startswith('мобил')][0]-0.12   # phone capture rises in on «мобильную»
PH_SRC=1.2                            # start offset inside the phone clip (s)
TOT=round(CTA0+WC[-1][1]+1.0,2)       # ~1 s hold after the last word so the end card can be read
AMB=PAL['tint']                      # dark amber of the last game shots (epic_h, gold grade) for the edge shade
META={}
for d in SHD:
    try: META.update({k:v for k,v in json.load(open(d+'meta.json')).items() if k not in META})
    except Exception: pass

# ---------- fonts ----------
@functools.lru_cache(None)
def F(name,size,wt=None):
    f=ImageFont.truetype(name if name.startswith('/') else FD+name,size)
    if wt:
        try: f.set_variation_by_axes([wt] if not isinstance(wt,tuple) else list(wt))
        except Exception: pass
    return f
OSW=lambda s,wt=600: F('Oswald-Variable.ttf',s,wt)
CAV=lambda s,wt=700: F('Caveat-Variable.ttf',s,wt)
UNB=lambda s,wt=800: F('Unbounded-Variable.ttf',s,wt)
INTB=lambda s,wt=700: F('Inter-VariableFont_opsz,wght.ttf',s,(32,wt))
KOR=lambda s: F(KO,s)

def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**3
def back(x):
    x=min(1,max(0,x)); c_=1.7; return 1+(c_+1)*(x-1)**3+c_*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
def boil(t): return int(t*10)

# ---------- footage ----------
def fpath(shot,i):
    d=next(x+shot for x in SHD if os.path.isdir(x+shot))
    n=META.get(shot) or len([x for x in os.listdir(d) if x.endswith('.jpg')])
    i=max(1,min(n,i)); return f'{d}/f{i:04d}.jpg'
@functools.lru_cache(maxsize=24)
def load(shot,i): return Image.open(fpath(shot,i)).convert('RGB')

def grade(im,red=0.0,desat=0.0,dark=0.0,gold=0.0):
    a=np.asarray(im).astype(np.float32)
    g=a.mean(2,keepdims=True); a=g+(a-g)*(0.95-desat)
    if red>0:
        r=a.copy(); r[...,0]=r[...,0]*1.2+18; r[...,1]*=0.72; r[...,2]*=0.7; a=a*(1-red)+r*red
    if gold>0:
        gg=a.copy(); gg[...,0]=gg[...,0]*1.12+20; gg[...,1]=gg[...,1]*1.04+10; gg[...,2]*=0.8; a=a*(1-gold)+gg*gold
    a*=(1-dark)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def cover(im,w_,h_,z=1.0,cx=0.5,cy=0.5):
    s=max(w_/im.width,h_/im.height)*z
    nw,nh=max(w_,int(im.width*s+0.5)),max(h_,int(im.height*s+0.5))
    im2=im.resize((nw,nh),Image.BICUBIC)
    x=int((nw-w_)*cx); y=int((nh-h_)*cy); return im2.crop((x,y,x+w_,y+h_))

def blurbg(im,dark=0.5):
    sm=cover(im,W//6,H//6,z=1.25).filter(ImageFilter.GaussianBlur(5))
    sm=ImageEnhance.Brightness(sm).enhance(1-dark)
    return sm.resize((W,H),Image.BICUBIC)

# scene list: (t0,t1,shot,mode,opts). mode: win (16:9 window on blurred bg) | vert (full 9:16).
# opts: src (start s in shot), speed, red, desat, desatramp, dark, gold, z0,z1, cx,cy, tr=(kind,dur) transition into this scene
V=lambda **k: k
V=lambda **k: k
V=lambda **k: k
T21=w(115)-0.04       # «ровно в девять»
TIM0=w(82)-0.05       # the 20 minutes start
TIM1=w(126)+0.05      # and run out
SC=[
 (0.0, c(3),'img:night','vert',V(z0=1.0,z1=1.1,cx=0.6,cy=0.5,scr=('castle',1.0))),
 (c(3), c(6),'walls','win',V(src=0.6,z0=1.0,z1=1.12,tr=('flash',0.1))),
 (c(6), c(9),'img:block','vert',V(z0=1.0,z1=1.12,cx=0.5,cy=0.4,tr=('flash',0.1))),
 (c(9), c(12),'img:kitchen','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.5,scr=('m_hills',1.0),tr=('flash',0.12))),
 (c(12), c(14),'img:kitchen','vert',V(z0=1.45,z1=1.6,cx=0.55,cy=0.5,scr=('m_hills',2.0),tr=('flash',0.08))),
 (c(14), c(18),'img:nursery','vert',V(z0=1.0,z1=1.14,cx=0.6,cy=0.5,tr=('dissolve',0.2))),
 (c(18), c(21),'town','win',V(src=4.5,z0=1.0,z1=1.12,tr=('flash',0.14))),
 (c(21), c(23),'img:night','vert',V(z0=1.35,z1=1.5,cx=0.8,cy=0.55,scr=('town',2.0),tr=('flash',0.08))),
 (c(23), c(25),'img:door','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.6,tr=('flash',0.08))),
 (c(25), c(28),'img:door','vert',V(z0=1.9,z1=2.15,cx=0.55,cy=0.93,tr=('flash',0.06))),
 (c(28), c(31),'castle','win',V(src=1.0,z0=1.0,z1=1.12,tr=('flash',0.12))),
 (c(31), c(33),'pc_castle','win',V(src=0.3,z0=1.05,z1=1.2,tr=('flash',0.08))),
 (c(33), c(34),'img:block','vert',V(z0=1.6,z1=1.7,cx=0.4,cy=0.3,tr=('flash',0.1))),
 (c(34), c(36),'field','win',V(src=1.5,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(36), c(38),'pc_field','win',V(src=0.2,z0=1.05,z1=1.18,tr=('flash',0.08))),
 (c(38), c(40),'sum_uni2','vert',V(src=1.3,z0=1.1,z1=1.2,cy=0.3,tr=('flash',0.08))),
 (c(40), c(43),'throne','win',V(src=0.6,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(43), c(45),'img:night','vert',V(z0=1.05,z1=1.2,cx=0.6,cy=0.5,dark=0.15,scr=('raid2',13.5),tr=('flash',0.1))),
 (c(45), c(47),'val_drg','win',V(src=1.0,z0=1.0,z1=1.15,tr=('flash',0.1))),
 (c(47), c(49),'lava2','win',V(src=4.4,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(49), c(51),'last_v','win',V(src=1.0,z0=1.1,z1=1.2,desat=0.6,dark=0.2,tr=('flash',0.08))),
 (c(51), c(54),'img:morning','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.5,tr=('dissolve',0.15))),
 (c(54), c(56),'img:morning','vert',V(z0=1.5,z1=1.6,cx=0.1,cy=0.95,tr=('flash',0.08))),
 (c(56), c(58),'epic_h','win',V(src=4.0,z0=1.0,z1=1.1,tr=('flash',0.1))),
 (c(58), c(60),'pvp_h','win',V(src=3.6,z0=1.0,z1=1.12,tr=('flash',0.1))),
 (c(60), c(62),'epic_h','win',V(src=6.0,z0=1.1,z1=1.12,desatramp=(w(60),w(61)+0.3),dark=0.15,tr=('flash',0.06))),
 (c(62), c(63),'img:office','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.6,tr=('flash',0.1))),
 (c(63), c(64),'img:block','vert',V(z0=1.25,z1=1.1,cx=0.5,cy=0.8,tr=('flash',0.1))),
 (c(64), c(65),'img:nursery','vert',V(z0=1.4,z1=1.5,cx=0.7,cy=0.9,tr=('flash',0.1))),
 (c(65), c(67),'img:balcony','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.5,tr=('flash',0.1))),
 (c(67), c(69),'img:balcony','vert',V(z0=1.6,z1=1.75,cx=0.72,cy=0.42,tr=('flash',0.08))),
 (c(69), c(72),'img:pocket','vert',V(z0=1.0,z1=1.08,cx=0.6,cy=0.3,tr=('flash',0.1))),
 (c(72), c(74),'img:kitchen','vert',V(z0=1.3,z1=1.2,cx=0.5,cy=0.5,scr=('m_hills',0.0),tr=('flash',0.1))),
 (c(74), c(76),'img:nursery','vert',V(z0=1.15,z1=1.25,cx=0.6,cy=0.5,tr=('flash',0.08))),
 (c(76), c(79),'img:kitchen','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.5,scr=('m_fly',1.2),tr=('flash',0.1))),
 (c(79), c(82),'img:kitchen','vert',V(z0=1.3,z1=1.75,cx=0.55,cy=0.47,scr=('m_fly',2.0),tr=('flash',0.06))),
 (c(82), c(85),'m_fly','mob',V(src=3.0,z0=1.0,z1=1.05,grow=(c(82),c(82)+0.3,0.75),tr=('flash',0.1))),
 (c(85), c(88),'r_classic','mob',V(src=3.0,z0=1.0,z1=1.05,tr=('flash',0.14))),
 (c(88), c(91),'r_snow','mob',V(src=1.4,z0=1.0,z1=1.04,tr=('flash',0.08))),
 (c(91), c(94),'sum_uni2','vert',V(src=1.3,z0=1.2,z1=1.3,cy=0.3,desat=0.6,tr=('flash',0.08))),
 (c(94), c(97),'m_comm','mob',V(src=1.0,z0=1.0,z1=1.05,tr=('flash',0.08))),
 (c(97), c(101),'m_tele','mob',V(src=1.0,z0=1.0,z1=1.3,cx=0.4,cy=0.3,tr=('flash',0.08))),
 (c(101), c(103),'m_buy','mob',V(src=3.0,z0=1.0,z1=1.15,cx=0.6,cy=0.3,tr=('flash',0.08))),
 (c(103), c(106),'m_shop','mob',V(src=0.6,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(106), c(110),'m_raids','mob',V(src=1.2,z0=1.0,z1=1.15,tr=('flash',0.1))),
 (c(110), T21,'m_tele','mob',V(src=3.0,z0=1.35,z1=1.75,cx=0.42,cy=0.85,tr=('flash',0.08))),
 (T21, c(119),'lava','win',V(src=5.5,z0=1.1,z1=1.25,cx=0.6,cy=0.2,tr=('flashred',0.2))),
 (c(119), c(121),'img:nursery','vert',V(z0=1.0,z1=1.08,cx=0.6,cy=0.5,tr=('dissolve',0.15))),
 (c(121), c(124),'img:kitchen','vert',V(z0=1.1,z1=1.25,cx=0.5,cy=0.5,scr=('m_island',4.4),tr=('flash',0.08))),
 (c(124), c(127),'m_island','mob',V(src=6.0,z0=1.0,z1=1.08,tr=('flash',0.08))),
 (c(127), c(131),'r_classic','mob',V(src=3.6,speed=0.4,z0=1.25,z1=1.32,cx=0.5,cy=0.15,tr=('flash',0.1))),
 (c(131), c(134),'img:pocket','vert',V(z0=1.05,z1=1.25,cx=0.5,cy=0.35,tr=('flash',0.1))),
 (c(134), c(136),'img:night','vert',V(z0=1.1,z1=1.05,cx=0.6,cy=0.5,scr=('castle',3.0),tr=('dissolve',0.15))),
 (c(136), c(138),'img:balcony','vert',V(z0=1.3,z1=1.2,cx=0.6,cy=0.45,tr=('dissolve',0.2))),
 (c(138), c(141),'r_snow','mob',V(src=4.0,z0=1.0,z1=1.08,tr=('flash',0.14))),
 (c(141), c(144),'img:night','vert',V(z0=1.2,z1=1.3,cx=0.7,cy=0.55,scr=('epic_h',4.0),tr=('flash',0.1))),
 (c(144), AV0+DROP+0.05,'walls','win',V(src=2.5,z0=1.0,z1=1.12,tr=('flash',0.1))),
]

# ---------- iPhone mock-up (landscape, Dynamic Island on the left) ----------
SCR=(1000,460)          # screen = recording 2622x1206 (iPhone 16 Pro, 2.17:1)
PY=760                  # phone centre y (captions at CAPY=1232 stay free)
@functools.lru_cache(maxsize=8)
def phone_shell(sw,sh):
    """titanium rim + black bezel + side buttons; returns shell, screen mask, offset of the screen inside the shell, margin"""
    rim=max(4,int(sh*0.017)); bz=max(8,int(sh*0.033)); o=rim+bz
    pw,ph=sw+2*o,sh+2*o; rs=int(sh*0.137); r=rs+o; M=80
    P=Image.new('RGBA',(pw+2*M,ph+2*M),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((M+14,M+30,M+pw-14,M+ph+30),radius=r,fill=(0,0,0,210)); P=P.filter(ImageFilter.GaussianBlur(30)); d=ImageDraw.Draw(P)
    btn=(128,131,138,255)   # action + volume buttons (top edge, near the island side), side button (bottom edge)
    for x0,x1 in ((0.105,0.15),(0.19,0.285),(0.305,0.40)): d.rounded_rectangle((M+pw*x0,M-6,M+pw*x1,M+8),radius=4,fill=btn)
    d.rounded_rectangle((M+pw*0.30,M+ph-8,M+pw*0.44,M+ph+6),radius=4,fill=btn)
    yy=np.linspace(0,1,ph)[:,None,None]; xx=np.linspace(0,1,pw)[None,:,None]
    g=np.array([206,208,214])*(1-yy)+np.array([112,115,124])*yy
    g=g+18*np.cos(xx*math.pi*2.0)                 # brushed-metal light bands
    met=Image.fromarray(np.clip(np.broadcast_to(g,(ph,pw,3)),0,255).astype(np.uint8)).convert('RGBA')
    mk=Image.new('L',(pw,ph),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,pw-1,ph-1),radius=r,fill=255)
    P.paste(met,(M,M),mk); d=ImageDraw.Draw(P)
    d.rounded_rectangle((M+1,M+1,M+pw-2,M+ph-2),radius=r-1,outline=(236,238,242,170),width=2)
    d.rounded_rectangle((M+rim,M+rim,M+pw-rim,M+ph-rim),radius=r-rim,fill=(5,5,7,255))
    d.rounded_rectangle((M+rim+1,M+rim+1,M+pw-rim-1,M+ph-rim-1),radius=r-rim-1,outline=(40,40,46,255),width=2)
    m=Image.new('L',(sw*2,sh*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw*2-1,sh*2-1),radius=rs*2,fill=255)
    m=m.resize((sw,sh),Image.LANCZOS)
    return P,m,o,M
@functools.lru_cache(maxsize=8)
def phone_glass(sw,sh):
    """Dynamic Island (left, vertical in landscape) + a faint diagonal glare, drawn over the screen"""
    G=Image.new('RGBA',(sw,sh),(0,0,0,0)); d=ImageDraw.Draw(G)
    iw,ih,ix=sh*0.092,sh*0.313,sh*0.027
    d.rounded_rectangle((ix,sh/2-ih/2,ix+iw,sh/2+ih/2),radius=iw/2,fill=(0,0,0,255))
    cr=iw*0.26; cy=sh/2+ih/2-iw*0.55; d.ellipse((ix+iw/2-cr,cy-cr,ix+iw/2+cr,cy+cr),fill=(16,18,30,255))
    yy=np.linspace(0,1,sh)[:,None]; xx=np.linspace(0,1,sw)[None,:]
    band=np.exp(-(((xx*0.9+yy*0.45)-0.55)/0.16)**2)*14+np.clip(0.35-yy,0,1)*14
    gl=Image.new('RGBA',(sw,sh),(255,255,255,0)); gl.putalpha(Image.fromarray(np.clip(band,0,255).astype(np.uint8)))
    G.alpha_composite(gl); return G
def put_phone(base,g,cx,cy,k=1.0,z=1.0,zx=0.5,zy=0.5):
    sw,sh=int(SCR[0]*k)//2*2,int(SCR[1]*k)//2*2
    P,m,o,M=phone_shell(sw,sh)
    scr=cover(g,sw,sh,z=z,cx=zx,cy=zy).convert('RGBA'); scr.alpha_composite(phone_glass(sw,sh))
    x0=int(cx-P.width/2); y0=int(cy-P.height/2)
    base.alpha_composite(P,(x0,y0)); base.paste(scr,(x0+M+o,y0+M+o),m)
    return (x0+M+o,y0+M+o,sw,sh)
SPLIT_TOP=(150,608)     # PC window y, height in 'split'
SPLIT_PY=1080           # phone centre in 'split'

# ---------- generated stills (xAI) + light effects ----------
@functools.lru_cache(None)
def gimg(name):
    im=Image.open(next(p+name+'.jpg' for p in (G12,G13) if os.path.exists(p+name+'.jpg'))).convert('RGB')
    im=im.resize((W,int(round(im.height*W/im.width))),Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=1.6,percent=55,threshold=2))
@functools.lru_cache(None)
def gmask(name,kind):
    a=np.asarray(gimg(name)).astype(np.float32); mx=a.max(2); mn=a.min(2); sat=(mx-mn)/(mx+1)
    if kind=='led': m=np.clip((mx-150)/60,0,1)*np.clip((sat-0.35)/0.25,0,1)
    elif kind=='red': m=np.clip((a[...,0]-a[...,1]-50)/60,0,1)*np.clip((a[...,0]-110)/60,0,1)
    elif kind=='gold': m=np.clip((a[...,0]-150)/60,0,1)*np.clip((a[...,0]-a[...,2]-40)/60,0,1)
    else: m=np.clip((mx-90)/80,0,1)            # 'bright': lit monitors
    return m.astype(np.float32)
def cells(name,t,hz,cs,p_on):
    m=gmask(name,'led'); gh,gw=m.shape[0]//cs+1,m.shape[1]//cs+1
    rng=np.random.default_rng(int(t*hz)*7919+sum(map(ord,name)))
    on=(rng.random((gh,gw))<p_on).astype(np.float32)
    return np.kron(on,np.ones((cs,cs),np.float32))[:m.shape[0],:m.shape[1]]
def img_fx(name,o,t):
    im=gimg(name); fx=o.get('fx'); off=o.get('off')
    dead=off is not None and t>=off+0.05
    a=np.asarray(im).astype(np.float32)
    if fx in ('leds','leds_fast') and not dead:
        m=gmask(name,'led'); on=cells(name,t,14 if fx=='leds_fast' else 7,28,0.55 if fx=='leds_fast' else 0.7)
        a=a*(1-m*(1-on)*0.8)[...,None]
    elif fx=='alarm' and not dead:
        m=gmask(name,'red'); s_=0.5+0.5*math.sin(2*math.pi*1.4*t)
        a=a*(1-m*(1-s_)*0.65)[...,None]; a[...,0]+=14*s_
    elif fx=='police':
        m=gmask(name,'red'); s_=max(0.0,math.sin(2*math.pi*2.2*t))**2
        a=a*(1-m*(1-s_)*0.75)[...,None]+(m*s_*45)[...,None]*np.array([1.0,0.25,0.25],np.float32)
    elif fx=='screens':
        m=gmask(name,'bright'); rng=np.random.default_rng(int(t*10)); g=rng.uniform(0.86,1.1,(m.shape[0]//60+1,m.shape[1]//60+1)).astype(np.float32)
        g=np.kron(g,np.ones((60,60),np.float32))[:m.shape[0],:m.shape[1]]
        a=a*(1+m*(g-1))[...,None]
    elif fx=='glint':
        m=gmask(name,'gold'); hh,ww=m.shape; yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]
        band=np.exp(-(((xx*0.7+yy*0.5)-((t*0.55)%1.8-0.3))/0.07)**2)
        a=a+(m*band*75)[...,None]*np.array([1.0,0.92,0.7],np.float32)
    if off is not None and t>=off:   # power cut: spark flash, then lights out
        u=t-off
        k=1.45 if u<0.04 else 0.1+0.9*math.exp(-(u-0.04)*16)
        a=a*k
        if u<0.2: a=a+np.array([30,24,40],np.float32)*(1-u/0.2)*(u<0.04)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

# ---------- real screens warped into the xAI stills (no AI drawing): corner coords are in the 720x1280 originals ----------
def _exp(q,f=1.03):   # CRT glass is bulged with rounded corners: grow the detected quad a little so no blue/white rim shows
    cx=sum(p_[0] for p_ in q)/4; cy=sum(p_[1] for p_ in q)/4
    return tuple((cx+(x-cx)*f,cy+(y-cy)*f) for x,y in q)
QUAD={'night':_exp(((451,558),(667,586),(654,768),(443,726))),      # TL TR BR BL of the blue CRT (720x1280 original)
      'vcr':_exp(((94,334),(497,334),(498,631),(98,639)),1.02)}      # the GoldStar TV
SCRSZ={'woman':(1600,1000),'night':(800,600),'vcr':(800,600)}                           # 4:3 content canvas before the warp
SKINZ={}
def homog(dst,src):
    A=[];bv=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); bv.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]); bv.append(v)
    return tuple(np.linalg.solve(np.array(A,float),np.array(bv,float)).tolist())
def occl(name,box):
    x0,y0,x1,y1=box
    if name not in SKINZ: return 1.0
    a=np.asarray(gimg(name).crop(box)).astype(np.float32); R,G,B_=a[...,0],a[...,1],a[...,2]
    skin=((R>85)&(R>G+10)&(R>B_+22)&(G>B_-6)).astype(np.uint8)*255
    zone=Image.new('L',(x1-x0,y1-y0),0); d=ImageDraw.Draw(zone); sc=W/720.0
    for poly in SKINZ[name]: d.polygon([(x*sc-x0,y*sc-y0) for x,y in poly],fill=255)
    s_=Image.fromarray(np.minimum(skin,np.asarray(zone))).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.4))
    return 1-np.asarray(s_).astype(np.float32)/255
@functools.lru_cache(None)
def quad_geom(name):
    sc=W/720.0; q=[(x*sc,y*sc) for x,y in QUAD[name]]
    x0=int(min(p_[0] for p_ in q))-4; y0=int(min(p_[1] for p_ in q))-4; x1=int(max(p_[0] for p_ in q))+5; y1=int(max(p_[1] for p_ in q))+5
    cw,ch=SCRSZ[name]; co=homog([(x-x0,y-y0) for x,y in q],[(0,0),(cw,0),(cw,ch),(0,ch)])
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=int(min(cw,ch)*0.085),fill=255)
    mw=np.asarray(m.transform((x1-x0,y1-y0),Image.PERSPECTIVE,co,Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)/255
    a=mw*occl(name,(x0,y0,x1,y1))
    return (x0,y0,x1,y1),co,Image.fromarray(np.clip(a*255,0,255).astype(np.uint8))
@functools.lru_cache(None)
def woman_key():
    a=np.asarray(gimg('woman')).astype(np.float32); m=np.clip((a[...,2]-np.maximum(a[...,0],a[...,1])-18)/70,0,1)
    box=np.zeros(m.shape,np.float32); k=W/720; box[int(405*k):int(665*k),int(188*k):int(528*k)]=1; m=m*box
    d=a.copy(); lim=np.maximum(a[...,0],a[...,1]*0.55); d[...,2]=np.where(m>0,np.minimum(d[...,2],lim),d[...,2]); d[...,1]=np.where(m>0,np.minimum(d[...,1],a[...,0]*1.05+6),d[...,1])
    return d,np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)/255
def woman_comp(content,bright):
    d,m=woman_key(); k=W/720; x0,y0,x1,y1=[int(v*k) for v in (198,416,520,654)]
    c=np.asarray(content.convert('RGB').resize((x1-x0,y1-y0),Image.LANCZOS)).astype(np.float32)
    yy=np.linspace(0,1,c.shape[0])[:,None]; xx=np.linspace(0,1,c.shape[1])[None,:]
    c=(c*1.08+7)*bright*(1-0.16*((xx-.5)**2+(yy-.5)**2)*2)[...,None]
    full=np.zeros_like(d); full[y0:y1,x0:x1]=c; full[y0:y1,x0-9:x0]=c[:,:1]; full[y0:y1,x1:x1+9]=c[:,-1:]
    out=d*(1-m[...,None])+full*m[...,None]
    col=c.mean((0,1)); Y,X=np.mgrid[0:d.shape[0],0:d.shape[1]]; r=np.sqrt(((X-(x0+x1)/2)/520)**2+((Y-(y1+40))/420)**2)   # screen light on the desk
    out+=np.clip(1-r,0,1)[...,None]**2*col*0.16*(1-m[...,None])
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
KQ=((212,549),(553,532),(567,716),(225,740))     # TL TR BR BL in the 720x1280 original
SCRSZ['kitchen']=(1900,1000)
@functools.lru_cache(None)
def kitchen_key():
    a=np.asarray(gimg('kitchen')).astype(np.float32); m=np.clip((a[...,2]-np.maximum(a[...,0],a[...,1])-25)/70,0,1); d=a.copy()
    k=W/720; box=np.zeros(m.shape,np.float32); box[int(515*k):int(755*k),int(195*k):int(585*k)]=1; m=m*box
    lim=np.maximum(a[...,0],a[...,1]*0.6); d[...,2]=np.where(box>0,np.minimum(d[...,2],lim),d[...,2])
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.9))).astype(np.float32)/255
    co=homog([(x*k,y*k) for x,y in KQ],[(0,0),(1900,0),(1900,1000),(0,1000)]); return d,m,co
def kitchen_comp(content,bright):
    d,m,co=kitchen_key(); hh,ww=m.shape
    c=np.asarray(content.convert('RGB').resize((1900,1000),Image.LANCZOS).transform((ww,hh),Image.PERSPECTIVE,co,Image.BICUBIC)).astype(np.float32)
    yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]
    gl=np.clip(1-np.abs(xx*0.8+yy*0.5-0.62)/0.1,0,1)**2*16
    out=d*(1-m[...,None])+((c*0.96+4)*bright+gl[...,None]*np.array([1,0.86,0.65],np.float32))*m[...,None]
    col=c[int(hh*.42):int(hh*.57),int(ww*.32):int(ww*.76)].mean((0,1)); Y,X=np.mgrid[0:hh,0:ww]; r=np.sqrt(((X-ww*.54)/(ww*.42))**2+((Y-hh*.55)/(hh*.2))**2)
    out+=np.clip(1-r,0,1)[...,None]**2*col*0.14*(1-m[...,None]); return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
NQ=((440,547),(677,577),(664,780),(432,737))
SCRSZ['night']=(1200,960)
@functools.lru_cache(None)
def night_key():       # the old CRT: key the blue screen, neutralise the blue spill in the whole room
    a=np.asarray(gimg('night')).astype(np.float32); sm=np.asarray(gimg('night').filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32); k=W/720
    m=np.clip((sm[...,2]-np.maximum(sm[...,0],sm[...,1]*0.8)-22)/45,0,1); poly=Image.new('L',(m.shape[1],m.shape[0]),0); ImageDraw.Draw(poly).polygon([(x*k,y*k) for x,y in NQ],fill=255); m=m*(np.asarray(poly)>0)
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)/255
    lum=a.mean(2); sp=np.clip(a[...,2]-np.maximum(a[...,0],a[...,1])*1.12,0,None); d=a.copy(); d[...,2]-=sp; spill=np.asarray(Image.fromarray(np.clip(sp,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)*(1-m)
    ys,xs=np.nonzero(m>0.5); X,Y=xs/k,ys/k; q=[(X[(X+Y).argmin()],Y[(X+Y).argmin()]),(X[(X-Y).argmax()],Y[(X-Y).argmax()]),(X[(X+Y).argmax()],Y[(X+Y).argmax()]),(X[(X-Y).argmin()],Y[(X-Y).argmin()])]
    cx,cy=sum(p[0] for p in q)/4,sum(p[1] for p in q)/4; q=[((cx+(x-cx)*1.035)*k,(cy+(y-cy)*1.035)*k) for x,y in q]
    return d,m,spill,homog(q,[(0,0),(1200,0),(1200,960),(0,960)])
def night_comp(content,bright):
    d,m,spill,co=night_key(); hh,ww=m.shape; f=content.convert('RGB')
    c=np.asarray(f.resize((1200,960),Image.LANCZOS).transform((ww,hh),Image.PERSPECTIVE,co,Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)
    col=np.asarray(f.resize((8,8),Image.BOX)).astype(np.float32).mean((0,1)); yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]
    edge=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16))).astype(np.float32)/255; vig=0.62+0.38*np.clip((edge-0.5)/0.45,0,1)    # darker towards the curved glass rim
    gl=np.clip(1-np.abs(xx*0.8+yy*0.6-0.98)/0.07,0,1)**2*14
    out=d*(1-m[...,None])+((c*1.12+8)*bright*vig[...,None]+gl[...,None])*m[...,None]
    tint=(col+18)/max(1,(col+18).max()); out+=spill[...,None]*tint*0.75*(1-m[...,None])     # screen light on the hair and the case takes the colour of the game
    out+=(edge*(1-m))[...,None]*(col+10)*0.35; return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
def screen_comp(im,name,content,bright=1.0,glare=0.09):
    if name=='kitchen': return kitchen_comp(content,bright)
    if name=='night': return night_comp(content,bright)
    if name=='woman': return woman_comp(content,bright)
    (x0,y0,x1,y1),co,m=quad_geom(name)
    c=content.convert('RGB').resize(SCRSZ[name],Image.LANCZOS)
    wp=c.transform((x1-x0,y1-y0),Image.PERSPECTIVE,co,Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.55))
    a=np.asarray(wp).astype(np.float32)*0.94*bright+4
    hh,ww=a.shape[:2]; yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]
    gl=np.clip(1-np.abs((xx*0.75+yy*0.65)-0.62)/0.22,0,1)**2*255*glare      # soft diagonal reflection on the glass
    a=a+gl[...,None]*np.array([0.95,0.98,1.0],np.float32)
    out=im.copy(); out.paste(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),(x0,y0),m); return out
def feather(img,f):
    m=Image.new('L',img.size,0); ImageDraw.Draw(m).rectangle((f,f,img.width-1-f,img.height-1-f),fill=255)
    return m.filter(ImageFilter.GaussianBlur(f*0.6))
def meta_splash(i):
    # portrait splash built ONLY from Markus's recording (rec_load): META logo, "Идёт загрузка", progress bar, tip — re-stacked
    f=load('rec_load',i); fw,fh=f.size; cw,ch=SCRSZ['l2title']
    C=Image.new('RGB',(cw,ch),(38,38,50)); k=cw*0.98/(0.5035*fw)
    def put(box,cy,kk=k):
        x0,y0,x1,y1=box; im=f.crop((int(x0*fw),int(y0*fh),int(x1*fw),int(y1*fh)))
        im=im.resize((max(1,int(im.width*kk)),max(1,int(im.height*kk))),Image.LANCZOS)
        C.paste(im,(int(cw/2-im.width/2),int(cy-im.height/2)),feather(im,max(2,int(min(im.size)*0.08))))
    put((0.2517,0.0249,0.7552,0.6385),ch*0.37)
    put((0.4195,0.7546,0.5797,0.8126),ch*0.59)
    put((0.2998,0.8259,0.6995,0.8657),ch*0.625)
    put((0.2288,0.8789,0.7704,0.9701),ch*0.675,kk=k*0.9)
    ImageDraw.Draw(C).rounded_rectangle((int(0.236*cw),-30,int(0.665*cw),int(0.028*ch)),radius=18,fill=(8,8,10))   # the photo's notch
    return C
def screen_into(name,o,rel,im):
    kind,src=o['scr']; i=int(math.floor((src+max(0,rel))*FPS+1e-6))+1
    if kind=='meta': c=meta_splash(i)
    elif kind=='vhs': c=vhs_card(rel)
    else:
        f=load(kind,i); asp=SCRSZ[name][0]/SCRSZ[name][1]*1.05; cwid=min(f.width,int(f.height*asp))
        if f.height>f.width:
            chh=int(f.width/asp); y0_=int(f.height*o.get('scr_cy',0.45)-chh/2); c=f.crop((0,y0_,f.width,y0_+chh))
        else: c=f.crop(((f.width-cwid)//2,0,(f.width+cwid)//2,f.height))
    on=o.get('scr_on'); b=1.0
    if on: b=0.03+0.97*eout((rel-0.04)/on)
    return screen_comp(im,name,c,bright=b)

# ---------- l2m15: highlight boxes + touch ripple on the recording, falling snow ----------
def hilite(g,hl,t):
    act=[]
    for ta,tb,bx in hl:
        if t<ta or t>tb+0.15: continue
        k=eout((t-ta)/0.22)*(1-ease((t-tb)/0.15) if t>tb else 1.0); act.append((k,bx))
    if not act: return g
    ww,hh=g.size; m=Image.new('L',(ww,hh),0); d=ImageDraw.Draw(m); km=max(k for k,_ in act)
    boxes=[]
    for k,(x0,y0,x1,y1) in act:
        bx=(int(x0*ww)-10,int(y0*hh)-8,int(x1*ww)+10,int(y1*hh)+8); boxes.append((k,bx)); d.rounded_rectangle(bx,radius=22,fill=255)
    mm=np.asarray(m.filter(ImageFilter.GaussianBlur(6))).astype(np.float32)/255
    a=np.asarray(g).astype(np.float32)*(1-0.34*km*(1-mm))[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    pulse=0.75+0.25*math.sin(t*7.0)
    for k,bx in boxes:
        L=Image.new('RGBA',im.size,(0,0,0,0)); dl=ImageDraw.Draw(L)
        dl.rounded_rectangle(bx,radius=22,outline=YEL+(int(255*k*pulse),),width=14); L=L.filter(ImageFilter.GaussianBlur(10))
        dl=ImageDraw.Draw(L); dl.rounded_rectangle(bx,radius=22,outline=YEL+(int(255*k),),width=7)
        im.alpha_composite(L)
    return im.convert('RGB')
def tap_fx(g,tp,t):
    t0,(fx,fy)=tp; u=t-t0
    if u<0 or u>0.6: return g
    im=g.convert('RGBA'); L=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(L)
    x,y=fx*im.width,fy*im.height
    if u<0.25: r0=34; d.ellipse((x-r0,y-r0,x+r0,y+r0),fill=(255,255,255,int(150*(1-u/0.25))))
    r_=lerp(30,120,eout(u/0.6)); d.ellipse((x-r_,y-r_,x+r_,y+r_),outline=(255,255,255,int(230*(1-u/0.6))),width=8)
    im.alpha_composite(L); return im.convert('RGB')
SNOW=[(random.Random(k).uniform(0,W),random.Random(k*3+1).uniform(0,H),random.Random(k*5+2).uniform(2.5,9),
       random.Random(k*7+3).uniform(90,210),random.Random(k*11+5).uniform(0,6.28)) for k in range(170)]
def snow_over(b,t,a=1.0):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); L2=Image.new('RGBA',(W,H),(0,0,0,0)); d2=ImageDraw.Draw(L2)
    for x0,y0,r_,sp,ph in SNOW:
        y=(y0+sp*t*(r_/6))%(H+40)-20; x=(x0+30*math.sin(t*0.9+ph)+12*t)%W
        dd=d2 if r_>6 else d; al=int(a*(150+10*r_))
        dd.ellipse((x-r_,y-r_,x+r_,y+r_),fill=(255,255,255,min(235,al)))
    b.alpha_composite(L); b.alpha_composite(L2.filter(ImageFilter.GaussianBlur(2.2)))

def scene_frame(k,t):
    t0,t1,shot,mode,o=SC[k]
    if shot.startswith('img:'):
        im=img_fx(shot[4:],o,t)
        if 'scr' in o: im=screen_into(shot[4:],o,t-t0,im)
    else:
        rel=t-t0; src=o.get('src',0.0)
        if 'hold' in o: rel=min(rel,o['hold']-t0)
        if 'stut' in o: rel=math.floor(max(0,rel)*o['stut'])/o['stut']
        i=int(math.floor((src+max(0,rel)*o.get('speed',1.0))*FPS+1e-6))+1
        im=load(shot,i)
    p=ease((t-t0)/max(0.01,t1-t0)); z=lerp(o.get('z0',1.0),o.get('z1',1.0),p)
    desat=o.get('desat',0.0)
    if 'desatramp' in o:
        a,b_=o['desatramp']; desat=max(desat,0.85*ease((t-a)/(b_-a)))
    dk=o.get('dark',0.0)
    if 'dkramp' in o:
        a,b_=o['dkramp']; dk=max(dk,0.94*ease((t-a)/(b_-a)))
    rd=o.get('red',0.0)
    if 'redramp' in o:
        a,b_=o['redramp']; q_=ease((t-a)/(b_-a)); rd=max(rd,0.8*q_); desat=max(desat,0.55*q_)
    g=grade(im,red=rd,desat=desat,dark=dk,gold=o.get('gold',0.0))
    if 'stone' in o: g=stone(g,ease((t-o['stone'][0])/(o['stone'][1]-o['stone'][0])))
    if 'hl' in o: g=hilite(g,o['hl'],t)
    if 'tap' in o: g=tap_fx(g,o['tap'],t)
    if mode=='vert':
        return cover(g,W,H,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5)).convert('RGBA')
    if mode=='duo':          # the court above, the gold sword slides in below
        if t<w(119)-0.06: return cover(g,W,H,z=z,cy=0.3).convert('RGBA')
        p2=eout((t-(w(119)-0.06))/0.22); hh=H//2; y=int(H-hh*p2)
        n_=np.asarray(gimg('sword').transpose(Image.FLIP_LEFT_RIGHT)).astype(np.float32)[...,::-1]*np.array([0.75,0.85,1.25],np.float32)   # the twin: mirrored, cold light
        up=cover(g,W,hh,z=1.05,cy=0.22).convert('RGBA'); lo=cover(Image.fromarray(np.clip(n_,0,255).astype(np.uint8)),W,hh,z=lerp(1.15,1.05,p2),cy=0.22).convert('RGBA')
        base=cover(g,W,H,z=z).convert('RGBA'); base=Image.blend(base,Image.new('RGBA',(W,H),(0,0,0,255)),p2); base.paste(fade_in(up,p2),(0,0),fade_in(up,p2)); base.paste(lo,(0,y))
        ImageDraw.Draw(base).rectangle((0,y-5,W,y+5),fill=ACC+(255,)); return base
    if mode=='mob':
        base=blurbg(g,dark=0.62).convert('RGBA'); k=o.get('k',1.0)
        if 'grow' in o:
            ga,gb,k0=o['grow']; k=lerp(k0,k,eout((t-ga)/(gb-ga)))
        put_phone(base,g,W/2,o.get('py',PY),k=k,z=z,zx=o.get('cx',0.5),zy=o.get('cy',0.5))
        if o.get('snow'): snow_over(base,t,min(1,(t-t0)/0.3))
        return base
    if mode=='ins':
        base=blurbg(g,dark=0.6).convert('RGBA')
        L=g.convert('RGBA'); L.putalpha(phone_mask()); L=scaled(L,z)
        base.alpha_composite(L,(int(W/2-L.width/2),int(PY-L.height/2))); return base
    if mode=='split':
        rel=t-t0; ti=o.get('top_src',0.0)+max(0,rel)
        top=grade(load(o['top'],int(math.floor(ti*FPS+1e-6))+1),dark=0.05)
        base=blurbg(top,dark=0.62).convert('RGBA')
        ty,th=SPLIT_TOP; base.paste(cover(top,W,th,z=lerp(1.04,1.1,p)),(0,ty))
        sh=Image.new('RGBA',(W,50),(0,0,0,0)); d=ImageDraw.Draw(sh)
        for y in range(50): d.line((0,y,W,y),fill=(0,0,0,int(120*(1-y/50)**2)))
        base.alpha_composite(sh,(0,ty+th)); base.alpha_composite(sh.transpose(Image.FLIP_TOP_BOTTOM),(0,ty-50))
        put_phone(base,g,W/2,SPLIT_PY,k=1.0,z=z); return base
    base=blurbg(g,dark=0.55).convert('RGBA')
    win=cover(g,W,WH,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5))
    base.paste(win,(0,WY))
    sh=Image.new('RGBA',(W,60),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(60): d.line((0,y,W,y),fill=(0,0,0,int(110*(1-y/60)**2)))
    base.alpha_composite(sh,(0,WY+WH)); base.alpha_composite(sh.transpose(Image.FLIP_TOP_BOTTOM),(0,WY-60))
    return base

def base_frame(t):
    if t>=AV0: return None
    k=max(i for i,s in enumerate(SC) if s[0]<=t+1e-9)
    cur=scene_frame(k,t)
    tr=SC[k][4].get('tr')
    if tr:
        kind,d=tr; p=(t-SC[k][0])/d
        if p<1:
            if kind=='dissolve' and k>0:
                prev=scene_frame(k-1,t); cur=Image.blend(prev,cur,ease(p))
            elif kind in('flash','flashred'):
                col=PAL['flash'] if kind=='flash' else (255,90,70)
                a=(1-p)**1.6*(0.8 if kind=='flash' else 0.6)
                cur.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*a),)))
    return cur

# ---------- paper / doodles ----------
@functools.lru_cache(None)
def torn(w_,h_,seed,col=PAPER):
    rng=random.Random(seed); pts=[]
    for x in range(0,w_+1,16): pts.append((x,rng.uniform(0,9)))
    for y in range(0,h_+1,16): pts.append((w_-rng.uniform(0,9),y))
    for x in range(w_,-1,-16): pts.append((x,h_-rng.uniform(0,9)))
    for y in range(h_,-1,-16): pts.append((rng.uniform(0,9),y))
    m=Image.new('L',(w_,h_),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    a=np.random.default_rng(seed).normal(0,5,(h_,w_,1)); base=np.ones((h_,w_,3))*np.array(col)+a
    yy=np.linspace(0,1,h_)[:,None,None]; base=base*(0.97+0.05*yy)
    p=Image.fromarray(np.clip(base,0,255).astype(np.uint8)).convert('RGBA'); p.putalpha(m); return p

@functools.lru_cache(None)
def note_img(lines,w_,seed,col=PAPER,sizes=None,inks=None,font='cav',tape=True):
    sizes=sizes or tuple([72]*len(lines)); inks=inks or tuple([INK]*len(lines))
    fn={'cav':CAV,'unb':UNB,'osw':OSW}[font]
    hh=sum(int(s*1.12) for s in sizes)+56; p=torn(w_,hh,seed,col).copy(); d=ImageDraw.Draw(p); y=28
    for ln,s,ik in zip(lines,sizes,inks):
        d.text((w_/2,y+s*0.56),ln,font=fn(s),fill=ik+(255,),anchor='mm'); y+=int(s*1.12)
    if tape:
        t_=Image.new('RGBA',(170,46),(232,222,186,165)); p.alpha_composite(t_.rotate(4,expand=True),(int(w_/2-90),-12))
    out=Image.new('RGBA',(p.width+60,p.height+60),(0,0,0,0))
    sh=Image.new('RGBA',p.size,(0,0,0,150)); out.paste(sh,(30,42),p.getchannel('A'))
    out=out.filter(ImageFilter.GaussianBlur(12)); out.alpha_composite(p,(30,30)); return out

def slap(b,img,cx,cy,t,tin,tout=None,rot=-3,fade=0.16):
    if t<tin or (tout is not None and t>tout+fade): return
    p=(t-tin)/0.2; s=lerp(1.28,1.0,back(p)) if p<1 else 1.0
    r=rot+lerp(7,0,eout(p))*(1 if p<1 else 0)
    a=min(1,(t-tin)/0.08)
    if tout is not None and t>tout: q=(t-tout)/fade; a*=1-q; s*=1+0.06*q; cy-=30*q
    im=img
    if abs(s-1)>0.004: im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.BILINEAR)
    im=im.rotate(r,resample=Image.BICUBIC,expand=True)
    if a<1: im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    b.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))

def circle_pts(cx,cy,rx,ry,seed,turns=1.12,n=80):
    rng=random.Random(seed); a0=rng.uniform(0,6.28); pts=[]
    for i in range(n):
        a=a0+i/(n-1)*2*math.pi*turns; j=rng.uniform(-4,4)+8*math.sin(i*0.21+seed)
        pts.append((cx+(rx+j)*math.cos(a),cy+(ry+j*0.7)*math.sin(a)))
    return pts
def draw_stroke(b,pts,prog,col,wd,t,alpha=235,shadow=True):
    if prog<=0: return
    n=max(2,int(len(pts)*min(1,prog))); rng=random.Random(boil(t)*13+len(pts))
    q=[(x+rng.uniform(-1.6,1.6),y+rng.uniform(-1.6,1.6)) for x,y in pts[:n]]
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    if shadow: d.line([(x+3,y+5) for x,y in q],fill=(0,0,0,110),width=wd+2,joint='curve')
    d.line(q,fill=col+(alpha,),width=wd,joint='curve')
    for x,y in (q[0],q[-1]): d.ellipse((x-wd/2,y-wd/2,x+wd/2,y+wd/2),fill=col+(alpha,))
    b.alpha_composite(L)

# ---------- text helpers ----------
def text_layer(s,font,fill,stroke=0,sfill=(0,0,0),shadow=True,pad=40):
    bb=font.getbbox(s,stroke_width=stroke); w_=bb[2]-bb[0]+pad*2; h_=bb[3]-bb[1]+pad*2
    L=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(L)
    if shadow:
        d.text((pad-bb[0],pad-bb[1]+6),s,font=font,fill=(0,0,0,190),stroke_width=stroke+6,stroke_fill=(0,0,0,190))
        L=L.filter(ImageFilter.GaussianBlur(8)); d=ImageDraw.Draw(L)
    d.text((pad-bb[0],pad-bb[1]),s,font=font,fill=fill,stroke_width=stroke,stroke_fill=sfill)
    return L,(pad-bb[0],pad-bb[1])

def gold_fill(L,t,phase=0.0,c1=GOLD,c2=GOLD2,shimmer=True):
    a=np.asarray(L).astype(np.float32); al=a[...,3:4]
    h_,w_=a.shape[:2]; yy=np.linspace(0,1,h_)[:,None]; xx=np.linspace(0,1,w_)[None,:]
    g=np.array(c2,np.float32)*(1-yy[...,None])+np.array(c1,np.float32)*yy[...,None]
    g=np.broadcast_to(g,(h_,w_,3)).copy()
    if shimmer:
        band=((xx*0.8+yy*0.35)-((t*0.55+phase)%1.6-0.3)); sh=np.exp(-(band/0.07)**2)
        g=g+sh[...,None]*np.array([90,80,60],np.float32)
    isTxt=(a[...,0:3].mean(2,keepdims=True)>60)
    rgb=np.where(isTxt,g,a[...,0:3])
    return Image.fromarray(np.clip(np.concatenate([rgb,al],2),0,255).astype(np.uint8))

def fade_in(im,a):
    if a>=1: return im
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*max(0,a)))); return im

def scaled(im,s):
    if abs(s-1)<0.005: return im
    return im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.BILINEAR)

# ---------- captions (1-2 words, white + black outline, key words yellow) ----------
KEY={'пятнадцать','вся','ночь','двадцать','минут','проснулся','спишь','осада','замка','полночь','час','пати','полчаса','четыре','упал','тебе','школу','счастлив','работа','ипотека',
     'дети','балкон','тридцать','пять','уснул','телефон','гиране','интерлюд','телепорт','меню','купил','босс','девять','свободен','лавка','карман','осталась','кем'}
DISP={2:'15,',18:'2006',19:None,20:None,21:'22:00',22:None,43:'4 утра',44:None,53:'7…',72:'35',73:None,117:'21:00',118:None}
DISPC={}
HIDE=[]

def build_groups():
    words=[]
    for k_,(w0,w1,s0,_) in enumerate(WD):
        d_=DISP.get(k_,s0)
        if d_ is None or s0 in ('–','—','-'): continue
        words.append((w0+OFF,w1+OFF,d_))
    for k_,(w0,w1,s0,_) in enumerate(WC):
        words.append((w0+CTA0,w1+CTA0,DISPC.get(k_,s0)))
    merged=[]
    for a,b,s in words:
        if s.startswith('-') and merged: merged[-1]=(merged[-1][0],b,merged[-1][2]+s)
        else: merged.append((a,b,s))
    words=merged
    G=[];cur=[]
    for i,(a,b,s) in enumerate(words):
        cur.append((a,b,s))
        txt=' '.join(x[2] for x in cur)
        nxt=words[i+1] if i+1<len(words) else None
        lim=15 if len(s)<=2 else 13
        joinable=nxt and len(txt)+1+len(nxt[2])<=lim and not nxt[2].startswith('«') and not (len(nxt[2])<=2 and i+2<len(words) and not nxt[2][0].isdigit())
        if nxt and nxt[2][0].isdigit() and s!='Lineage': joinable=False
        tiny=nxt and len(cur)<3 and len(txt)+1+len(nxt[2])<=9 and (len(nxt[2])>2 or len(s)<=2)
        brk= s[-1] in '.,?!…:»—' or (len(cur)>=2 and not tiny) or not (joinable or tiny) or (nxt and nxt[0]-b>0.3)
        if brk: G.append(cur); cur=[]
    if cur: G.append(cur)
    out=[]
    for j,g in enumerate(G):
        t0=g[0][0]-0.03; t1=(G[j+1][0][0]-0.03) if j+1<len(G) else g[-1][1]+0.4
        t1=min(t1,g[-1][1]+0.45)
        if t0<AV0<t1: t1=AV0
        out.append((t0,t1,g))
    return out
GROUPS=build_groups()


# hero moments: (t0,t1,kind,payload) — dim + big centred graphics; captions hidden meanwhile
HERO=[]
def hero_active(t): return any(a<=t<b for a,b,_,_ in HERO) or any(a<=t<b for a,b in HIDE)



@functools.lru_cache(maxsize=256)
def cap_word(s,key):
    f=UNB(86,820)
    L,_=text_layer(s,f,(YEL if key else (255,255,255))+(255,),stroke=9,sfill=(10,8,6))
    return L

def draw_captions(b,t):
    if hero_active(t): return
    for t0,t1,g in GROUPS:
        if not (t0<=t<t1): continue
        y0=CAPY if t<AV0 else 1300
        out_p=(t-(t1-0.08))/0.08 if t>t1-0.08 else 0
        parts=[]
        for a,b_,s in g:
            if t<a-0.03: continue
            k=s.lower().strip('«»—"')
            key=k in KEY or k.strip('.,?!…:') in KEY
            parts.append((s.upper(),key,a))
        if not parts: return
        ims=[cap_word(s,key) for s,key,a in parts]
        sp=-40; tw=sum(L.width for L in ims)+sp*(len(ims)-1)
        sc=min(1.0,1060/tw) if tw>0 else 1
        x=W/2-tw*sc/2
        for (s,key,a),L in zip(parts,ims):
            age=t-a; pp=eout(age/0.12); s_=sc*lerp(1.25,1.0,pp)
            ww=L.width*sc; Ls=scaled(L,s_)
            al=min(1,age/0.06)*(1-ease(out_p))
            if al<1: Ls=fade_in(Ls,al)
            cx=x+ww/2
            b.alpha_composite(Ls,(int(cx-Ls.width/2),int(y0-Ls.height/2+lerp(14,0,pp))))
            x+=ww+sp*sc
        return

@functools.lru_cache(None)
def stamp_img(s,col,size):
    f=UNB(size,900); bb=f.getbbox(s); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    pw,ph=tw+90,th+80
    L=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((8,8,pw-8,ph-8),radius=18,outline=col+(255,),width=10)
    d.text((pw/2,ph/2),s,font=f,fill=col+(255,),anchor='mm')
    rng=np.random.default_rng(len(s)*7); a=np.asarray(L.getchannel('A')).astype(np.float32)
    holes=(rng.random(a.shape)>0.86)*rng.uniform(0.3,1,a.shape); a=a*(1-holes*0.75)
    L.putalpha(Image.fromarray(a.astype(np.uint8)))
    out=Image.new('RGBA',(pw+40,ph+40),(0,0,0,0)); out.alpha_composite(L,(20,20)); return out

def stamp_show(b,t,t0,t1,s,y,col=RED,size=86,rot=-7):
    if not (t0<=t<t1+0.15): return
    p=t-t0; im=stamp_img(s,col,size)
    sc=lerp(1.9,1.0,eout(p/0.13)); a=min(1,p/0.06)
    if t>t1: a*=1-(t-t1)/0.15
    if im.width*sc>1000: sc=1000/im.width
    L=scaled(im,sc).rotate(rot,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))

def draw_hero(b,t):
    for t0,t1,kind,pl in HERO:
        if not (t0<=t<t1): continue
        p=(t-t0); q=(t1-t)
        dim=Image.new('RGBA',(W,H),(0,0,0,int(120*min(1,p/0.1)*min(1,q/0.12)))); b.alpha_composite(dim)
        if kind=='title':
            s,ts,st=pl
            L,_=text_layer(s,UNB(230,900),(255,255,255,255),stroke=0); L=gold_fill(L,t,phase=0.2)
            sc=lerp(0.72,1.0,back(p/0.25))*(1+0.03*p)
            if L.width*sc>1040: sc=1040/L.width
            if ts is not None and t>=ts:   # stamp hit: small shake + desaturate the title
                u=t-ts; sh=12*math.exp(-u*14)*math.sin(u*70)
            else: sh=0
            L=scaled(L,sc); al=min(1,p/0.06)*min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2+sh),int(H*0.40-L.height/2)))
            if ts is not None: stamp_show(b,t,ts,t1-0.02,st,int(H*0.40+190),RED,104,rot=-6)
        elif kind=='big':
            s,lab=pl
            L,_=text_layer(s,UNB(200,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.1,c1=(200,40,30),c2=(255,120,96),shimmer=False)
            sc=lerp(0.8,1.0,back(p/0.25))*min(1,1040/L.width); L=scaled(L,sc); al=min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.40-L.height/2)))
            if p>0.25:
                q2=eout((p-0.25)/0.2)*al; L2,_=text_layer(lab,UNB(72,800),(255,255,255,255),stroke=8,sfill=(10,8,6))
                if L2.width>1040: L2=scaled(L2,1040/L2.width)
                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+130+30*(1-q2))))
        elif kind in ('count','countdown'):
            if kind=='count':
                N,lab,dur,pre=pl[:4]; suf=pl[4] if len(pl)>4 else ''; v=int(N*eout(p/dur)); v=v//10*10 if (v<N and N>=1000) else v
            else:
                N,lab,dur=pl; pre=''; suf=''; v=int(N*(1-eout(p/dur))); v=v//10*10 if v>0 else 0
            zero=kind=='countdown' and v==0
            L,_=text_layer(pre+fmt_sp(v)+(suf if v>=N else ''),UNB(250,900),(255,255,255,255))
            L=gold_fill(L,t,phase=0.1) if not zero else gold_fill(L,t,phase=0.1,c1=(200,40,30),c2=(255,110,90),shimmer=False)
            sc=lerp(0.8,1.0,back(p/0.25))*min(1,1040/L.width); L=scaled(L,sc)
            al=min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.40-L.height/2)))
            if p>0.3:
                q2=eout((p-0.3)/0.2)*al; L2,_=text_layer(lab.upper(),UNB(72,800),(255,255,255,255),stroke=8,sfill=(10,8,6))
                if L2.width>1040: L2=scaled(L2,1040/L2.width)
                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+140+30*(1-q2))))
            if len(pl)>5 and p>0.45:
                q3=eout((p-0.45)/0.2)*al; L3,_=text_layer(pl[5],OSW(50,500),CREAM+(255,),stroke=5,sfill=(10,8,6))
                b.alpha_composite(fade_in(L3,q3),(int(W/2-L3.width/2),int(H*0.40+250)))
        return

# ---------- story graphics ----------
MONO=lambda s,wt=500: F('JetBrainsMono-VariableFont_wght.ttf',s,wt)
def fmt_sp(v): return f'{v:,}'.replace(',',' ')
def life(t,t0,t1,fi=0.12,fo=0.15):
    """alpha of an element living t0..t1 (+fade out)"""
    if t<t0 or t>t1+fo: return 0.0
    a=min(1,(t-t0)/fi)
    if t>t1: a*=1-(t-t1)/fo
    return max(0.0,a)

def pop_show(b,t,t0,t1,im,cx,cy,float_=True):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    p=t-t0; s=lerp(0.6,1.0,back(p/0.25)); fl=math.sin(t*2.4)*6 if float_ else 0
    L=scaled(im,s); b.alpha_composite(fade_in(L,a),(int(cx-L.width/2),int(cy-L.height/2+fl)))

@functools.lru_cache(None)
def pill(s,col,txt):
    f=UNB(70,900); tw=f.getlength(s); pw,ph=int(tw+90),130
    P=Image.new('RGBA',(pw+60,ph+60),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((30,30,30+pw,30+ph),radius=40,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(10)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((30,30,30+pw,30+ph),radius=40,fill=col+(240,),outline=txt+(255,),width=4)
    d.text((30+pw/2,30+ph/2),s,font=f,fill=txt+(255,),anchor='mm'); return P
def rows_panel(b,t,t0,t1,title,rows,strike=(),y0=None,rh=104,num_w=170,nfs=60,tfs=52):
    """rows: (t_in, big, text); strike: (t_strike, row_index)"""
    a0=life(t,t0,t1)
    if a0<=0: return
    x0,pw=90,900; nv=sum(min(1.0,max(0.0,eout((t-tk)/0.22))) for tk,_,_ in rows); ph=int(96+max(1.0,nv)*(rh+12)); y0=y0 if y0 is not None else int(WY+WH/2-ph/2)
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=PANEL+(int(228*a0),),outline=GOLD+(int(220*a0),),width=3)
    d.text((W/2,y0+26),title,font=OSW(46,650),fill=GOLD2+(int(255*a0),),anchor='ma')
    b.alpha_composite(P)
    for k,(tk,big,txt) in enumerate(rows):
        if t<tk: continue
        p=eout((t-tk)/0.18); y=y0+92+k*(rh+12)
        R=Image.new('RGBA',(pw-60,rh+4),(0,0,0,0)); dr=ImageDraw.Draw(R)
        dr.rounded_rectangle((0,0,pw-61,rh),radius=16,fill=tuple(min(255,v+20) for v in PANEL)+(238,),outline=(84,90,98,255),width=2)
        if big:
            L,_=text_layer(big,UNB(nfs,900),(255,255,255,255),pad=8,shadow=False); L=gold_fill(L,t,phase=k*0.3)
            R.alpha_composite(L,(int(num_w/2+6-L.width/2),int(rh/2-L.height/2)))
        dr.text((num_w+10 if big else 34,rh/2),txt,font=OSW(tfs,600),fill=CREAM+(255,),anchor='lm')
        for ts,ki in strike:
            if ki==k and t>=ts:
                q=eout((t-ts)/0.16); tw=OSW(tfs,600).getlength(txt); xs=(num_w+10 if big else 34)-10
                dr.line((xs,rh/2+4,xs+(tw+20)*q,rh/2-2),fill=(225,40,36,255),width=8)
        R=fade_in(R,p*a0); b.alpha_composite(R,(int(x0+30+lerp(70,0,p)),int(y)))


# ---------- l2m11 graphics ----------
@functools.lru_cache(None)
def card_img(title,sub,bg,fg,tsize=64,font='unb',sub_col=CREAM):
    f=UNB(tsize,900) if font=='unb' else OSW(tsize,650); tw=f.getlength(title)
    fs=OSW(46,550); sw=fs.getlength(sub) if sub else 0
    pw=int(max(tw,sw)+110); th=int(tsize*1.45); ph=th+(64 if sub else 0)+30
    P=Image.new('RGBA',(pw+60,ph+60),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((30,38,30+pw,38+ph),radius=34,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((30,30,30+pw,30+ph),radius=34,fill=bg+(240,),outline=fg+(255,),width=4)
    d.text((30+pw/2,30+15+th/2),title,font=f,fill=fg+(255,),anchor='mm')
    if sub: d.text((30+pw/2,30+15+th+26),sub,font=fs,fill=sub_col+(255,),anchor='mm')
    return P

def chain(b,t,items,t1,gap=210,cy=None):
    """vertical chain of cards linked by arrows; items: (t_in, title, bg, fg); earlier cards dim when the next one lands"""
    a=life(t,items[0][0],t1)
    if a<=0: return
    n=len(items); cy=cy if cy is not None else WY+WH/2
    ys=[cy+(k-(n-1)/2)*gap for k in range(n)]
    for k,(tk,ti,bg,fg) in enumerate(items):
        if k>0 and t>=tk-0.22:   # arrow grows down from the previous card
            q=eout((t-(tk-0.22))/0.22); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
            y1=ys[k-1]+62; y2=lerp(y1,ys[k]-74,q)
            d.line((W/2,y1,W/2,y2),fill=CREAM+(int(240*a),),width=9)
            if q>0.85: d.polygon([(W/2-26,y2-6),(W/2+26,y2-6),(W/2,y2+24)],fill=CREAM+(int(240*a),))
            b.alpha_composite(L)
        if t<tk: continue
        P=card_img(ti,None,bg,fg)
        nxt=items[k+1][0] if k+1<n else None
        if nxt is not None and t>nxt: P=fade_in(P,lerp(1,0.5,eout((t-nxt)/0.3)))
        p=t-tk; s=lerp(0.6,1.0,back(p/0.25)); al=min(1,p/0.08)*a
        s*=min(1.0,1000/P.width); Ls=scaled(P,s); b.alpha_composite(fade_in(Ls,al),(int(W/2-Ls.width/2),int(ys[k]-Ls.height/2)))


# ---------- l2m12 graphics ----------
def arrow_v(b,x,y1,y2,q,a,col=CREAM):
    if q<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); ye=lerp(y1,y2,q)
    d.line((x,y1,x,ye),fill=col+(int(240*a),),width=9)
    if q>0.85: d.polygon([(x-26,ye-6),(x+26,ye-6),(x,ye+24)],fill=col+(int(240*a),))
    b.alpha_composite(L)
def packets(b,t,x,y1,y2,t0,a,col,n=4,sp=1.6):
    if t<t0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for k in range(n):
        u=((t-t0)*sp+k/n)%1.0; y=lerp(y1,y2,u); r=11
        d.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(230*a*math.sin(math.pi*u)),))
    b.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.5)))
def proxy_diagram(b,t,tp,tj,tc,t1):
    """ПРОКСИ (middle) -> ЯПОНСКИЕ СЕРВЕРА (bottom); ИГРОКИ ИЗ КИТАЯ (top) -> ПРОКСИ; traffic dots run down the arrows"""
    a=life(t,tp,t1)
    if a<=0: return
    cy=WY+WH/2+10; gap=270; x=W/2
    if t>=tj-0.22: arrow_v(b,x,cy+62,cy+gap-74,eout((t-(tj-0.22))/0.22),a)
    if t>=tc+0.08: arrow_v(b,x,cy-gap+62,cy-74,eout((t-(tc+0.08))/0.22),a)
    if t>=tc+0.3:
        packets(b,t,x,cy-gap+70,cy-70,tc+0.3,a,(255,170,160)); packets(b,t,x,cy+70,cy+gap-80,tc+0.45,a,GOLD2)
    def card(tin,P,y):
        if t<tin: return
        p=t-tin; s_=lerp(0.6,1.0,back(p/0.25))*min(1.0,1000/P.width); Ls=scaled(P,s_)
        b.alpha_composite(fade_in(Ls,min(1,p/0.08)*a),(int(x-Ls.width/2),int(y-Ls.height/2)))
    card(tp,card_img('ПРОКСИ','Фукуока',(14,18,28),BLUE,tsize=80),cy)
    card(tj,card_img('ЯПОНСКИЕ СЕРВЕРА',None,(26,18,10),GOLD2,tsize=64),cy+gap)
    card(tc,card_img('ИГРОКИ ИЗ КИТАЯ',None,(40,12,14),(255,170,160),tsize=64),cy-gap)

@functools.lru_cache(None)
def err_dialog():
    pw,ph=900,400; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,58,50+pw,58+ph),radius=22,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    x0,y0=40,40
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=22,fill=(30,28,32,250),outline=(150,150,160,255),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+78),radius=22,fill=(58,56,66,255)); d.rectangle((x0,y0+56,x0+pw,y0+78),fill=(58,56,66,255))
    d.text((x0+36,y0+40),'Lineage II',font=INTB(40,700),fill=(235,235,240,255),anchor='lm')
    xx,yy=x0+pw-58,y0+40; d.line((xx-14,yy-14,xx+14,yy+14),fill=(200,200,210,255),width=5); d.line((xx-14,yy+14,xx+14,yy-14),fill=(200,200,210,255),width=5)
    tx,ty=x0+70,y0+125   # warning triangle
    d.polygon([(tx+50,ty),(tx+100,ty+88),(tx,ty+88)],fill=(255,206,70,255)); d.text((tx+50,ty+56),'!',font=UNB(56,900),fill=(30,24,10,255),anchor='mm')
    d.text((x0+210,y0+150),'Не удаётся подключиться',font=INTB(46,700),fill=(245,245,245,255),anchor='lm')
    d.text((x0+210,y0+208),'к серверу.',font=INTB(46,700),fill=(245,245,245,255),anchor='lm')
    bx0,by0=x0+pw-230,y0+ph-100; d.rounded_rectangle((bx0,by0,bx0+180,by0+66),radius=14,fill=(70,110,200,255))
    d.text((bx0+90,by0+33),'OK',font=INTB(40,700),fill=(255,255,255,255),anchor='mm')
    return P
def err_show(b,t,t0,t1):
    a=life(t,t0,t1,0.06)
    if a<=0: return
    p=t-t0; s_=lerp(0.85,1.0,eout(p/0.15)); sh=14*math.exp(-p*12)*math.sin(p*70)
    L=scaled(err_dialog(),s_); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2+sh),int(WY+WH/2-L.height/2)))

def load_meter(b,t,t0,t1,dur=1.4,top=1.35):
    """«НАГРУЗКА НА СЕРВЕР»: bar 0 -> 135 %, red blinking «ПЕРЕГРУЗКА» once past 100 %"""
    a=life(t,t0,t1)
    if a<=0: return
    p=t-t0; v=top*eout(p/dur); pw,ph=900,300; x0=(W-pw)//2; y0=640
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=(12,9,7,225),outline=GOLD+(230,),width=3)
    d.text((W/2,y0+30),'НАГРУЗКА НА СЕРВЕР',font=OSW(50,650),fill=GOLD2+(255,),anchor='ma')
    bx0,by0,bx1,by1=x0+50,y0+120,x0+pw-50,y0+190
    d.rounded_rectangle((bx0,by0,bx1,by1),radius=16,fill=(50,44,40,255))
    f=min(1.0,v); col=(80,200,90) if v<0.6 else ((240,200,60) if v<0.9 else (230,50,40))
    if f>0.01: d.rounded_rectangle((bx0,by0,bx0+(bx1-bx0)*f,by1),radius=16,fill=col+(255,))
    d.text((bx1,by1+44),f'{int(v*100)} %',font=UNB(52,900),fill=(255,255,255,255),anchor='rm')
    if v>1.0 and int(t*6)%2==0: d.text((bx0,by1+44),'ПЕРЕГРУЗКА',font=UNB(46,900),fill=(255,80,60,255),anchor='lm')
    P.putalpha(P.getchannel('A').point(lambda z:int(z*a)))
    b.alpha_composite(P,(0,int(lerp(40,0,eout(p/0.25)))))

# ---------- l2m13 graphics ----------
@functools.lru_cache(None)
def coin_sprite(r):
    sz=2*r+8; L=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(L); c0=sz/2
    d.ellipse((c0-r,c0-r,c0+r,c0+r),fill=(140,88,22,255))
    d.ellipse((c0-r+3,c0-r+3,c0+r-3,c0+r-3),fill=(236,180,68,255))
    d.ellipse((c0-r*0.68,c0-r*0.68,c0+r*0.68,c0+r*0.68),outline=(168,108,28,255),width=max(2,r//8))
    d.ellipse((c0-r*0.6,c0-r*0.78,c0-r*0.05,c0-r*0.36),fill=(255,242,186,210))
    return L
COINS=[]
for k_ in range(46):
    R_=random.Random(900+k_); COINS.append((R_.uniform(30,1050),R_.uniform(0,1),R_.uniform(0.6,1.0),R_.uniform(0,6.28),R_.randint(22,48),R_.uniform(-25,25)))
def coin_rain(b,t,t0,t1,n=46):
    """gold adena coins fall from the top (each starts above the frame, then loops), spinning"""
    a=life(t,t0,t1,0.1,0.25)
    if a<=0: return
    u=t-t0; L=Image.new('RGBA',(W,H),(0,0,0,0))
    for x,ph,sp,r0,r,tilt in COINS[:n]:
        dist=u*sp*1500-ph*1500
        if dist<0: continue
        y=-90+dist%2150
        if y>H+90: continue
        S=coin_sprite(r); f=max(0.14,abs(math.cos(r0+u*7*sp)))
        C_=S.resize((max(2,int(S.width*f)),S.height),Image.BILINEAR).rotate(tilt,resample=Image.BILINEAR,expand=True)
        L.alpha_composite(C_,(int(x-C_.width/2),int(y-C_.height/2)))
    if a<1: L=fade_in(L,a)
    b.alpha_composite(L)

@functools.lru_cache(None)
def sword_icon(sz,tint=None):
    V_=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(V_); cx=sz/2
    bl=(214,222,234); gd=(212,166,70)
    d.polygon([(cx,sz*0.03),(cx+sz*0.075,sz*0.15),(cx+sz*0.075,sz*0.66),(cx-sz*0.075,sz*0.66),(cx-sz*0.075,sz*0.15)],fill=bl+(255,))
    d.line((cx,sz*0.14,cx,sz*0.62),fill=(140,150,166,255),width=max(2,sz//36))
    d.rounded_rectangle((cx-sz*0.23,sz*0.655,cx+sz*0.23,sz*0.725),radius=int(sz*0.02),fill=gd+(255,))
    d.rectangle((cx-sz*0.04,sz*0.725,cx+sz*0.04,sz*0.88),fill=(104,58,28,255))
    d.ellipse((cx-sz*0.07,sz*0.87,cx+sz*0.07,sz*0.99),fill=gd+(255,))
    V_=V_.rotate(-45,resample=Image.BICUBIC)
    if tint:
        a=np.asarray(V_).astype(np.float32); g=a[...,:3].mean(2,keepdims=True)/255
        a[...,:3]=np.array(tint,np.float32)*(0.55+0.6*g); V_=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    return V_
def glow(im,col,rad=16,k=1.0):
    g=Image.new('RGBA',im.size,col+(0,)); g.putalpha(im.getchannel('A').point(lambda v:int(min(255,v*k))))
    return g.filter(ImageFilter.GaussianBlur(rad))

TW_SL,TW_G=124,14
@functools.lru_cache(None)
def trade_panel():
    pw,ph=920,520; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,58,50+pw,58+ph),radius=24,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    x0,y0=40,40
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=24,fill=(16,13,10,242),outline=GOLD+(255,),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+80),radius=24,fill=(48,36,22,255)); d.rectangle((x0,y0+56,x0+pw,y0+80),fill=(48,36,22,255))
    d.text((x0+pw/2,y0+40),'ОКНО ОБМЕНА',font=OSW(50,650),fill=GOLD2+(255,),anchor='mm')
    d.line((x0+pw/2,y0+104,x0+pw/2,y0+ph-26),fill=(110,90,64,255),width=2)
    for k,lab in enumerate(('ТЫ','ИГРОК')):
        cx=x0+pw*(0.25+0.5*k); d.text((cx,y0+124),lab,font=UNB(42,800),fill=CREAM+(255,),anchor='mm')
        for (sx,sy) in tw_slots(k):
            d.rounded_rectangle((sx,sy,sx+TW_SL,sy+TW_SL),radius=12,fill=(36,28,20,255),outline=(110,90,64,255),width=2)
    return P
def tw_slots(k):
    x0,y0,pw=40,40,920; cx=x0+pw*(0.25+0.5*k); gx=cx-(3*TW_SL+2*TW_G)/2
    return [(gx+i*(TW_SL+TW_G),y0+166+j*(TW_SL+TW_G)) for j in range(2) for i in range(3)]
def trade_window(b,t,t0,t1,tc,to,tx):
    """trade window: your sword; at tc a ghost copy flies to the other player and becomes a real sword; at to the original glows; at tx ×2"""
    a=life(t,t0,t1)
    if a<=0: return
    P=trade_panel().copy(); p=t-t0
    sA=tw_slots(0)[0]; sB=tw_slots(1)[0]; SW=sword_icon(TW_SL-14); off=7
    if t>=to:   # original pulses gold
        q=0.6+0.4*math.sin((t-to)*9); P.alpha_composite(fade_in(glow(SW,GOLD2,14,2.0),q*min(1,(t-to)/0.12)),(int(sA[0]+off),int(sA[1]+off)))
    P.alpha_composite(SW,(int(sA[0]+off),int(sA[1]+off)))
    d=ImageDraw.Draw(P)
    if t>=tc:
        u=(t-tc)/0.45
        if u<1:     # ghost copy in flight (arc)
            e=ease(u); x=lerp(sA[0],sB[0],e)+off; y=lerp(sA[1],sB[1],e)+off-150*math.sin(math.pi*e)
            G_=sword_icon(TW_SL-14,tint=(150,205,255)); fl=0.55+0.25*math.sin(t*40)
            P.alpha_composite(fade_in(glow(G_,(120,190,255),12,2.0),fl),(int(x),int(y))); P.alpha_composite(fade_in(G_,fl),(int(x),int(y)))
        else:       # landed: solid copy + flash
            v=u-1; P.alpha_composite(SW,(int(sB[0]+off),int(sB[1]+off)))
            if v<0.6: P.alpha_composite(fade_in(glow(SW,(170,215,255),16,2.2),1-v/0.6),(int(sB[0]+off),int(sB[1]+off)))
            al=min(1,v/0.15); d.text((40+920*0.75,sB[1]+2*TW_SL+TW_G+38),'копия',font=OSW(44,600),fill=(170,215,255,int(255*al)),anchor='mm')
    if t>=to:
        al=min(1,(t-to)/0.15); d.text((40+920*0.25,sA[1]+2*TW_SL+TW_G+38),'оригинал',font=OSW(44,600),fill=GOLD2+(int(255*al),),anchor='mm')
    s_=lerp(0.85,1.0,eout(p/0.2)); Ls=scaled(P,s_)
    b.alpha_composite(fade_in(Ls,a),(int(W/2-Ls.width/2),int(WY+WH/2-Ls.height/2+lerp(30,0,eout(p/0.25)))))
    if t>=tx:
        q=t-tx; L,_=text_layer('×2',UNB(150,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.3)
        L=scaled(L,lerp(1.6,1.0,back(q/0.22))); b.alpha_composite(fade_in(L,min(1,q/0.06)*a),(int(W/2-L.width/2),int(WY+WH/2+40-L.height/2)))

def price_glitch(b,t,t0,t1,te):
    """shop panel: two expensive items, their prices scramble (glitch) in red; ОШИБКА В ЦЕНЕ stamp at te"""
    a=life(t,t0,t1)
    if a<=0: return
    x0,pw,ph=90,900,350; y0=int(WY+WH/2-ph/2)-30; p=t-t0
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=(12,9,7,225),outline=GOLD+(230,),width=3)
    d.text((W/2,y0+24),'МАГАЗИН',font=OSW(48,650),fill=GOLD2+(255,),anchor='ma')
    rng=random.Random(int(t*14))
    for k,(name) in enumerate(('дорогое оружие','дорогая броня')):
        y=y0+100+k*118; d.rounded_rectangle((x0+30,y,x0+pw-30,y+104),radius=16,fill=(36,28,20,235),outline=(110,90,64,255),width=2)
        P.alpha_composite(sword_icon(88) if k==0 else sword_icon(88,tint=(200,190,170)),(x0+44,y+8))
        d.text((x0+150,y+52),name,font=OSW(50,600),fill=CREAM+(255,),anchor='lm')
        n=rng.randint(3,7); txt=''.join(rng.choice('0123456789') for _ in range(n))
        txt=fmt_sp(int(txt))
        f=MONO(56,800); xr=x0+pw-56
        j=rng.randint(-6,6)
        d.text((xr+j-5,y+52),txt,font=f,fill=(60,200,255,170),anchor='rm')
        d.text((xr+j+5,y+52),txt,font=f,fill=(255,40,40,170),anchor='rm')
        d.text((xr,y+52),txt,font=f,fill=(255,236,236,255),anchor='rm')
        if rng.random()<0.25:   # glitch slice
            yy=y+rng.randint(10,80); d.rectangle((xr-300,yy,xr,yy+rng.randint(3,10)),fill=(255,60,60,160))
    P.putalpha(P.getchannel('A').point(lambda z:int(z*a)))
    b.alpha_composite(P,(0,int(lerp(40,0,eout(p/0.25)))))
    stamp_show(b,t,te,t1,'ОШИБКА В ЦЕНЕ',int(y0+ph+150),col=RED,size=78,rot=-5)

def loop_arrow(b,t,t0,t1,ys,cxc=850,rx=150):
    """arrow from the last chain card back up to the first: «и по кругу»; dots keep running round after it is drawn"""
    a=life(t,t0,t1)
    if a<=0: return
    q=eout((t-t0)/0.35); cyc=(ys[0]+ys[-1])/2; ry=(ys[-1]-ys[0])/2
    N=48; pts=[(cxc+rx*math.cos(th),cyc+ry*math.sin(th)) for th in [math.pi/2-math.pi*i/N for i in range(N+1)]]
    n=max(2,int(len(pts)*q)); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.line([(x+3,y+5) for x,y in pts[:n]],fill=(0,0,0,int(120*a)),width=11,joint='curve')
    d.line(pts[:n],fill=GOLD2+(int(245*a),),width=10,joint='curve')
    if q>0.95:
        x,y=pts[-1]; d.polygon([(x-30,y),(x+4,y-24),(x+4,y+24)],fill=GOLD2+(int(245*a),))
        u=(t-t0-0.35)
        for k in range(3):   # dots running round the loop
            v=(u*1.3+k/3)%1.0; th=math.pi/2-math.pi*v; px,py=cxc+rx*math.cos(th),cyc+ry*math.sin(th)
            d.ellipse((px-12,py-12,px+12,py+12),fill=(255,255,255,int(230*a)))
    b.alpha_composite(L)

def adena_counter(b,t,t0,t1):
    a=life(t,t0,t1)
    if a<=0: return
    p=t-t0; v=min(999999999,int(10**(3+p*10)))
    L,_=text_layer('+'+fmt_sp(v),UNB(92,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.2)
    if L.width>1000: L=scaled(L,1000/L.width)
    L=scaled(L,lerp(0.7,1.0,back(p/0.2))); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(300-L.height/2)))
    L2,_=text_layer('АДЕНА',OSW(52,650),GOLD2+(255,),stroke=5,sfill=(10,8,6)); b.alpha_composite(fade_in(L2,a),(int(W/2-L2.width/2),int(392-L2.height/2)))

@functools.lru_cache(None)
def pay_dialog(hov):
    pw,ph=880,390; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,58,50+pw,58+ph),radius=22,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    x0,y0=40,40
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=22,fill=(30,28,32,250),outline=(150,150,160,255),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+78),radius=22,fill=(58,56,66,255)); d.rectangle((x0,y0+56,x0+pw,y0+78),fill=(58,56,66,255))
    d.text((x0+36,y0+40),'Lineage II',font=INTB(40,700),fill=(235,235,240,255),anchor='lm')
    d.text((x0+pw/2,y0+160),'Оплатить подписку?',font=INTB(54,700),fill=(245,245,245,255),anchor='mm')
    for k,(lab,col) in enumerate((('ДА',(70,110,200)),('НЕТ',(84,82,92)))):
        bx0=x0+pw/2-300+k*330; by0=y0+ph-120
        c_=tuple(min(255,int(v*1.25)) for v in col) if hov==k else col
        d.rounded_rectangle((bx0,by0,bx0+270,by0+80),radius=16,fill=c_+(255,),outline=(255,255,255,255) if hov==k else None,width=3)
        d.text((bx0+135,by0+40),lab,font=INTB(44,700),fill=(255,255,255,255),anchor='mm')
    return P
def pay_show(b,t,t0,t1,cy=900):
    """«Оплатить подписку?» — the cursor hesitates between ДА and НЕТ"""
    a=life(t,t0,t1,0.08)
    if a<=0: return
    p=t-t0; u=0.5+0.5*math.sin((t-t0)*4.2-1.2); hov=0 if u<0.42 else (1 if u>0.58 else -1)
    P=pay_dialog(hov).copy(); d=ImageDraw.Draw(P)
    x=lerp(40+440-300+135,40+440+30+135,u)+40; y=40+390-120+58
    d.polygon([(x,y),(x,y+56),(x+14,y+43),(x+26,y+68),(x+36,y+63),(x+24,y+39),(x+42,y+39)],fill=(255,255,255,255),outline=(0,0,0,255))
    s_=lerp(0.85,1.0,eout(p/0.15)); L=scaled(P,s_)
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(cy-L.height/2)))

# ---------- l2m14 graphics ----------
def pill_show(b,t,t0,t1,s,cx,cy,col=PANEL,txt=GOLD2,sc=0.8):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    p=t-t0; P=scaled(pill(s,col,txt),sc*lerp(0.6,1.0,back(p/0.25)))
    b.alpha_composite(fade_in(P,a),(int(cx-P.width/2),int(cy-P.height/2)))

# ---------- l2m16 graphics (brand v2) ----------
@functools.lru_cache(None)
def sticker_img(s,size=76,bg=None,fg=None):
    """brand v2 sticker: solid accent plate, dark text"""
    bg=bg or ACC; fg=fg or INK; f=UNB(size,900); tw=f.getlength(s); pw,ph=int(tw+84),int(size*1.62)
    P=Image.new('RGBA',(pw+70,ph+70),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((35,47,35+pw,47+ph),radius=20,fill=(0,0,0,175)); P=P.filter(ImageFilter.GaussianBlur(13)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((35,35,35+pw,35+ph),radius=20,fill=bg+(255,))
    d.text((35+pw/2,35+ph/2+2),s,font=f,fill=fg+(255,),anchor='mm'); return P
@functools.lru_cache(None)
def big_txt(s,size,col):
    L,_=text_layer(s,UNB(size,900),col+(255,),stroke=11,sfill=(6,7,9)); return L
def big_show(b,t,t0,t1,s,y,size=220,col=None):
    a=life(t,t0,t1,0.06)
    if a<=0: return
    L=big_txt(s,size,col or ACC); p=t-t0
    L=scaled(L,lerp(0.7,1.0,back(p/0.25))*min(1,1040/L.width))
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))
def fraps(b,t,t0,t1):
    """Fraps-style yellow FPS counter in the corner of the PC window"""
    if not (t0<=t<t1): return
    v=(9,7,8,5,6,4,7)[int((t-t0)*5)%7]
    L,_=text_layer(str(v),MONO(96,800),(255,232,0,255),stroke=4,sfill=(0,0,0),shadow=False,pad=6)
    b.alpha_composite(L,(30,WY+10))
def load_bar(b,t,t0,t1,y):
    a=life(t,t0,t1,0.1)
    if a<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    x0,w_,h_=190,700,34; fr=0.08+0.29*eout((t-t0)/2.0)
    d.rounded_rectangle((x0,y,x0+w_,y+h_),radius=17,fill=(0,0,0,int(150*a)),outline=(255,255,255,int(150*a)),width=2)
    d.rounded_rectangle((x0+5,y+5,x0+5+(w_-10)*fr,y+h_-5),radius=12,fill=ACC+(int(255*a),))
    d.text((W/2,y+h_+44),f'ЗАГРУЗКА… {int(fr*100)}%',font=MONO(42,700),fill=(236,238,242,int(235*a)),anchor='mm')
    b.alpha_composite(L)
def foot(b,t,t0,t1,s,y):
    a=life(t,t0,t1)
    if a<=0: return
    L,_=text_layer(s,MONO(30,500),(226,230,236,int(225*a)),stroke=3,sfill=(0,0,0),shadow=False,pad=6)
    b.alpha_composite(L,(int(W/2-L.width/2),int(y-L.height/2)))

# ---------- l2m23 graphics ----------
WHT=(255,255,255); FAIL=(214,46,40); OKG=(70,196,96); BTY=1060
def flash_over(b,t,ts,col=(255,60,50),amax=0.55,dur=0.28):
    u=t-ts
    if 0<=u<dur: b.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*amax*(1-u/dur)**1.5),)))
SHAKES=[(w(7),16),(w(18),12),(w(31),14),(w(46),24),(w(55),12),(w(59),18),(w(67),14),(w(87),12),(T21,28),(TIM1,18),(w(139),12)]
def shake_img(b,t):
    dx=dy=0.0
    for ts,amp in SHAKES:
        u=t-ts
        if 0<=u<0.6: e=amp*math.exp(-u*8); dx+=e*math.sin(u*58); dy+=e*0.6*math.cos(u*47)
    if abs(dx)<0.5 and abs(dy)<0.5: return b
    s_=1.04; bb=b.resize((int(W*s_),int(H*s_)),Image.BILINEAR); x0=(bb.width-W)/2-dx; y0=(bb.height-H)/2-dy
    return bb.crop((int(x0),int(y0),int(x0)+W,int(y0)+H))
@functools.lru_cache(None)
def shadow_plate(w_,h_,amax=170):
    yy,xx=np.mgrid[0:h_,0:w_]; dd=np.sqrt(((xx-w_/2)/(w_/2))**2+((yy-h_/2)/(h_/2))**2)
    P=Image.new('RGBA',(w_,h_),(0,0,0,255)); P.putalpha(Image.fromarray((np.clip(1-dd,0,1)**1.2*amax).astype(np.uint8))); return P
def star(d,x,y,r,col,a):
    q=r*0.24
    d.polygon([(x,y-r),(x+q,y-q),(x+r,y),(x+q,y+q),(x,y+r),(x-q,y+q),(x-r,y),(x-q,y-q)],fill=col+(int(255*max(0,min(1,a))),))
def shards_on(d,t,tb,x,y,L,n=46,seed=7,dur=1.4):
    dt=t-tb
    if dt<0 or dt>dur: return
    R=random.Random(seed)
    for k in range(n):
        px=x+R.uniform(-0.06,0.06)*L; py=y+R.uniform(-0.45,0.22)*L
        vx=R.uniform(-1,1)*L*1.6; vy=R.uniform(-1.7,-0.2)*L; g_=L*4.4
        sx=px+vx*dt; sy=py+vy*dt+0.5*g_*dt*dt
        rot=R.uniform(0,6.28)+R.uniform(-10,10)*dt; sz=R.uniform(0.02,0.055)*L
        al=1.0 if dt<dur*0.55 else max(0.0,1-(dt-dur*0.55)/(dur*0.45))
        col=R.choice([(236,240,250),(170,182,200),(196,238,255),ACC])
        d.polygon([(sx+sz*math.cos(rot+q),sy+sz*0.7*math.sin(rot+q)) for q in (0.0,2.2,4.1)],fill=col+(int(255*al),))
def burst(b,t,tb,x,y,L,col=(220,246,255)):
    dt=t-tb
    if not (0<=dt<0.3): return
    P=scaled(shadow_plate(400,400,255),(L*0.5+L*1.4*eout(dt/0.3))/400)
    F_=Image.new('RGBA',P.size,col+(0,)); F_.putalpha(P.getchannel('A').point(lambda v:int(v*0.8*(1-dt/0.3)**1.5)))
    b.alpha_composite(F_,(int(x-F_.width/2),int(y-F_.height/2)))
@functools.lru_cache(None)
def scroll_img(sz):
    s_=2; w_,h_=int(sz*1.5)*s_,sz*s_; u=h_/100
    I=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(I)
    d.rectangle((14*u,18*u,w_-14*u,h_-18*u),fill=(236,216,170,255))
    for x0 in (2*u,w_-26*u): d.rounded_rectangle((x0,8*u,x0+24*u,h_-8*u),radius=int(12*u),fill=(200,170,120,255),outline=(120,90,56,255),width=int(3*u))
    for k in range(3):
        yy=34*u+k*14*u; d.line((40*u,yy,w_-40*u,yy),fill=(150,120,80,255),width=int(4*u))
    d.ellipse((w_/2-10*u,h_-38*u,w_/2+10*u,h_-18*u),fill=FAIL+(255,))
    return I.resize((w_//s_,h_//s_),Image.LANCZOS)
def scroll_fly(b,t,t0,t1,x0,y0,x1,y1):
    if not (t0<=t<t1+0.4): return
    if t<t1:
        p=ease((t-t0)/(t1-t0)); I=scroll_img(110).rotate(lerp(22,-8,p),resample=Image.BICUBIC,expand=True)
        I=scaled(I,lerp(1.0,0.5,p)); a=min(1,(t-t0)/0.08)*(1 if t<t1-0.06 else (t1-t)/0.06)
        b.alpha_composite(fade_in(I,a),(int(lerp(x0,x1,p)-I.width/2),int(lerp(y0,y1,p)+math.sin(p*math.pi)*-60-I.height/2)))
    else:
        dt=t-t1; O=Image.new('RGBA',(500,500),(0,0,0,0)); d=ImageDraw.Draw(O)
        for k in range(10):
            an=k*0.628+0.3; r_=40+220*eout(dt/0.4); star(d,250+r_*math.cos(an),250+r_*math.sin(an),16*(1-dt/0.4)+4,(255,226,190),1-dt/0.4)
        b.alpha_composite(O,(int(x1-250),int(y1-250)))
@functools.lru_cache(None)
def btn_img(s_,hot):
    f=UNB(62,900); tw=f.getlength(s_); pw,ph=int(tw+150),124
    P=Image.new('RGBA',(pw+80,ph+90),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,54,40+pw,54+ph),radius=62,fill=(0,0,0,170)); P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,48,40+pw,48+ph),radius=62,fill=tuple(int(v*0.45) for v in ACC2)+(255,))
    d.rounded_rectangle((40,40,40+pw,40+ph),radius=62,fill=(ACC if hot else ACC2)+(255,))
    d.text((40+pw/2,40+ph/2),s_,font=f,fill=INK+(255,),anchor='mm'); return P
def button(b,t,t0,t1,s_,presses=(),y=BTY,pulse=False):
    a=life(t,t0,t1,0.1)
    if a<=0: return
    sc=lerp(0.6,1.0,back((t-t0)/0.25)); hot=False
    for tp in presses:
        q=t-tp
        if 0<=q<0.22: sc*=lerp(0.88,1.0,eout(q/0.22)); hot=True
    if pulse: sc*=1+0.035*math.sin(t*10)
    I=scaled(btn_img(s_,hot),sc); b.alpha_composite(fade_in(I,a),(int(W/2-I.width/2),int(y-I.height/2)))
    for tp in presses:
        q=t-tp
        if 0<=q<0.45:
            O=Image.new('RGBA',(420,420),(0,0,0,0)); d=ImageDraw.Draw(O); r_=30+160*eout(q/0.45); al=int(235*(1-q/0.45)*a)
            d.ellipse((210-r_,210-r_,210+r_,210+r_),outline=(255,255,255,al),width=8)
            if q<0.16: d.ellipse((184,184,236,236),fill=(255,255,255,int(al*0.7)))
            b.alpha_composite(O,(int(W/2+70-210),int(y-210)))

def shatter(b,t,tb,x,y,L,n=60):
    O=Image.new('RGBA',(W,H),(0,0,0,0)); shards_on(ImageDraw.Draw(O),t,tb,x,y,L,n=n); b.alpha_composite(O)
# --- item slot: the photo of the sword in an inventory cell
@functools.lru_cache(None)
def slot_img(kind):
    q=400; P=Image.new('RGBA',(q+80,q+150),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,52,40+q,52+q+66),radius=30,fill=(0,0,0,190)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    full=kind!='empty'; col=ACC if full else (120,116,112)
    d.rounded_rectangle((40,40,40+q,40+q+66),radius=30,fill=PANEL+(246,))
    if full:
        im=gimg('sword'); c_=ImageEnhance.Brightness(im.crop((230,210,850,830))).enhance(1.7).resize((q-24,q-24),Image.LANCZOS); m=Image.new('L',c_.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,q-25,q-25),radius=22,fill=255); P.paste(c_,(52,52),m)
    else:
        d.rounded_rectangle((52,52,28+q,28+q),radius=22,fill=(8,7,7,255)); d.line((190,190,290,290),fill=(150,44,38,255),width=14); d.line((290,190,190,290),fill=(150,44,38,255),width=14)
    d.rounded_rectangle((40,40,40+q,40+q+66),radius=30,outline=col+(255,),width=5)
    d.text((40+q/2,40+q+26),'ЗАРИЧ' if full else 'ПУСТО',font=UNB(42,900),fill=(WHT if full else (190,150,146))+(255,),anchor='mm'); return P
def slot_show(b,t,t0,tb,t1,cx=540,cy=770):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    I=scaled(slot_img('empty' if t>=tb else 'full'),lerp(0.6,1.0,back((t-t0)/0.25))); b.alpha_composite(fade_in(I,a),(int(cx-I.width/2),int(cy-I.height/2)))
# --- seven-segment clock, drawn here: warm orange, unlit segments faintly visible
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg',' ':''}
@functools.lru_cache(400)
def seg7(txt,h,col):
    w_=int(h*0.56); th=max(6,int(h*0.125)); g=int(h*0.17); cw=int(h*0.26); pad=60
    TW=sum(cw if ch==':' else w_ for ch in txt)+g*(len(txt)-1); L=Image.new('RGBA',(TW+2*pad,h+2*pad),(0,0,0,0)); d=ImageDraw.Draw(L); x=pad; sl=0
    for ch in txt:
        if ch==':':
            for yy in (0.32,0.68): d.ellipse((x+cw/2-th*.62,pad+h*yy-th*.62,x+cw/2+th*.62,pad+h*yy+th*.62),fill=col+(255,))
            x+=cw+g; continue
        t_=th/2; q=th*0.18; x0,x1,y0,ym,y1=x+t_,x+w_-t_,pad+t_,pad+h/2,pad+h-t_
        def hs(xa,xb,y): return [(xa+q,y),(xa+q+t_,y-t_),(xb-q-t_,y-t_),(xb-q,y),(xb-q-t_,y+t_),(xa+q+t_,y+t_)]
        def vs(xx,ya,yb): return [(xx,ya+q),(xx+t_,ya+q+t_),(xx+t_,yb-q-t_),(xx,yb-q),(xx-t_,yb-q-t_),(xx-t_,ya+q+t_)]
        S={'a':hs(x0,x1,y0),'g':hs(x0,x1,ym),'d':hs(x0,x1,y1),'f':vs(x0,y0,ym),'e':vs(x0,ym,y1),'b':vs(x1,y0,ym),'c':vs(x1,ym,y1)}
        for k_,poly in S.items(): d.polygon(poly,fill=col+(255 if k_ in SEG[ch] else 26,))
        x+=w_+g
    A=L.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*0.75)); G=Image.new('RGBA',L.size,col+(0,)); G.putalpha(A)
    m_=int(h*0.2); sh=Image.new('RGBA',L.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((pad-m_-14,pad-m_,L.width-pad+m_+14,L.height-pad+m_),radius=int(h*0.2),fill=PANEL+(232,),outline=(70,62,56,255),width=3); sh.alpha_composite(G); sh.alpha_composite(L); return sh   # the clock has its own dark case, so it reads on any shot
def clock(b,t,t0,t1,txt,y=215,h=150,col=None,pop=True):
    a=life(t,t0,t1,0.06,0.08)
    if a<=0: return
    L=seg7(txt,h,col or ACC); L=scaled(L,lerp(1.25,1.0,eout((t-t0)/0.16))) if pop else L
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))
def hhmm(m): m=int(m)%1440; return f'{m//60:02d}:{m%60:02d}'
# --- one line typed into the game chat
def chat(b,t,t0,t1,s_,y=390):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    P=Image.new('RGBA',(W,130),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((90,14,990,116),radius=24,fill=PANEL+(240,),outline=ACC+(255,),width=4)
    n=int(len(s_)*min(1,max(0,(t-t0-0.05)/0.6))); d.text((126,65),s_[:n]+('|' if n<len(s_) else ''),font=INTB(48,800),fill=WHT+(255,),anchor='lm'); b.alpha_composite(fade_in(P,a),(0,int(y-65)))
def fit_sticker(s_,size,**k):       # keep stickers off the frame edges
    while True:
        I=sticker_img(s_,size,**k)
        if I.width<=1000 or size<40: return I
        size-=3
def story_graphics(b,t):
    # hook
    big_show(b,t,w(2)-0.05,c(3)-0.03,'15 ЛЕТ',330,size=230)
    if c(3)<=t<c(9): clock(b,t,c(3)+0.02,c(9)-0.04,hhmm(22*60+int(9*60*ease((t-c(3))/(w(8)-c(3))))//5*5),y=230,h=170,pop=False)
    stamp_show(b,t,w(7)-0.04,c(9)-0.04,'ВСЯ НОЧЬ',470,ACC,130,rot=-5)
    clock(b,t,w(12)-0.06,c(14)-0.04,'20:00',y=330,h=230,col=(255,70,50)); flash_over(b,t,w(12)-0.06,col=(255,60,40),amax=0.4,dur=0.25)
    slap(b,fit_sticker('ПОКА НЕ ПРОСНУЛСЯ',76,bg=FAIL,fg=WHT),540,360,t,w(15)-0.04,c(18)-0.05,rot=-3)
    # 2006: the clock of one night
    big_show(b,t,w(18)-0.05,c(21)-0.04,'2006',310,size=250)
    clock(b,t,c(21)+0.02,c(33)-0.03,'22:00')
    slap(b,fit_sticker('МАМА ЗА ДВЕРЬЮ',80),540,400,t,w(24)-0.04,c(28)-0.05,rot=-3)
    stamp_show(b,t,w(31)-0.05,c(33)-0.04,'ОСАДА',395,RED,110,rot=-5)
    clock(b,t,c(33)+0.02,c(34)-0.02,'00:00')
    if c(34)<=t<c(43): clock(b,t,c(34),c(43)-0.03,hhmm(60*eout((t-c(34))/(w(37)-c(34)))+30*eout((t-c(38))/1.0)*(t>=c(38))),pop=False)
    chat(b,t,w(35)-0.05,c(38)-0.05,'ищу пати, хил есть???')
    slap(b,fit_sticker('ПОЛЧАСА ПЕШКОМ',80),540,390,t,w(39)-0.04,c(43)-0.05,rot=3)
    big_show(b,t,c(38)+0.01,c(40)-0.09,'ТВОЙ ПЕРС',760,size=72,col=WHT); big_show(b,t,c(91)+0.01,c(94)-0.09,'ТВОЙ ПЕРС',755,size=78,col=WHT)
    clock(b,t,c(43)+0.02,c(51)-0.03,'04:00')
    stamp_show(b,t,w(46)-0.05,c(47)-0.03,'БОСС УПАЛ',395,RED,104,rot=-5)
    slap(b,fit_sticker('МЕЧ НЕ ТЕБЕ',88,bg=FAIL,fg=WHT),540,390,t,w(49)-0.04,c(51)-0.05,rot=3)
    clock(b,t,c(51)+0.02,c(56)-0.03,'07:00'); slap(b,fit_sticker('В ШКОЛУ',100),540,400,t,w(55)-0.04,c(56)-0.04,rot=-4)
    stamp_show(b,t,w(59)-0.05,c(60)-0.03,'СЧАСТЛИВ',330,ACC,140,rot=-5)
    # twenty years in three words
    if c(60)<=t<c(69):
        y_=2006+int(19.99*min(1,(t-c(60))/(w(68)-c(60)))); clock(b,t,c(60)+0.02,c(69)-0.04,str(y_),pop=False)
    for i_,e_,s_ in ((62,63,'РАБОТА'),(63,64,'ИПОТЕКА'),(64,65,'ДЕТИ')): slap(b,fit_sticker(s_,100),540,400,t,w(i_)-0.04,c(e_)-0.03,rot=-3 if i_%2 else 3)
    slap(b,fit_sticker('КОМП НА БАЛКОНЕ',80,bg=FAIL,fg=WHT),540,400,t,w(67)-0.04,c(69)-0.05,rot=-3)
    big_show(b,t,w(72)-0.05,c(74)-0.04,'35 ЛЕТ',330,size=230)
    clock(b,t,c(74)+0.02,TIM0-0.03,'21:00')
    slap(b,fit_sticker('УСНУЛ',100),540,400,t,w(75)-0.04,c(76)-0.04,rot=-3)
    # 20 minutes on the phone
    if TIM0<=t<TIM1+0.5 and not (T21<=t<c(119)):
        r_=max(0,1200*(1-(t-TIM0)/(TIM1-TIM0))); m_=int(math.ceil(r_)); clock(b,t,TIM0,TIM1+0.5,f'{m_//60:02d}:{m_%60:02d}',col=ACC if r_>240 else (255,70,50),pop=False)
    foot(b,t,TIM0+0.1,c(91)-0.05,'Interlude · неофициальный сервер L2Meta',1062)
    slap(b,fit_sticker('ГИРАН',104),540,400,t,w(87)-0.04,c(88)-0.04,rot=-3); slap(b,fit_sticker('ТОТ ЖЕ INTERLUDE',80),540,400,t,w(90)-0.04,c(91)-0.05,rot=3)
    slap(b,fit_sticker('НЕ НАДО БЕЖАТЬ',80,bg=FAIL,fg=WHT),540,400,t,w(92)-0.04,c(94)-0.04,rot=-3)
    slap(b,fit_sticker('ТЕЛЕПОРТ В МЕНЮ',80),540,400,t,w(97)-0.04,c(101)-0.05,rot=-3); slap(b,fit_sticker('МЕЧ КУПЛЕН',92),540,400,t,w(102)-0.04,c(106)-0.05,rot=3)
    slap(b,fit_sticker('ВО СКОЛЬКО БОСС?',80),540,400,t,w(109)-0.04,T21-0.04,rot=-3)
    clock(b,t,T21,c(119)-0.03,'21:00',y=290,h=260,col=(255,70,50)); flash_over(b,t,T21,col=(255,60,40),amax=0.6,dur=0.3)
    foot(b,t,T21,c(119)-0.03,'мета-босс L2Meta: ежедневно, 21:00 МСК',WY+WH+34); foot(b,t,T21,c(119)-0.03,'в кадре другой босс Lineage 2',WY+WH+76)
    slap(b,fit_sticker('ТЫ СВОБОДЕН',92),540,400,t,w(123)-0.1,c(124)-0.04,rot=-3)
    flash_over(b,t,TIM1,col=(255,60,40),amax=0.4,dur=0.25)
    slap(b,fit_sticker('ЛАВКА РАБОТАЕТ',84),540,400,t,w(128)-0.04,c(131)-0.05,rot=-3); foot(b,t,w(128),c(131)-0.05,'офлайн-торговля: команда .offline',1062)
    clock(b,t,c(134)+0.02,c(138)-0.03,'04:00',col=(150,132,120)); stamp_show(b,t,w(139)-0.04,c(141)-0.04,'ИГРА ОСТАЛАСЬ',340,ACC,92,rot=-4)
    button(b,t,c(141)+0.02,AV0-0.02,'НАПИШИ ИМЯ',pulse=True,y=330)

# ---------- end screen ----------
@functools.lru_cache(None)
def meta_logo(wd):
    im=Image.open(A7+'end_logo.png').convert('RGB').crop((215,640,865,960))
    a=np.asarray(im).astype(np.float32); lum=a.max(2)
    al=np.clip((lum-28)*5.0,0,255).astype(np.uint8)
    L=Image.fromarray(np.clip(a*1.35+8,0,255).astype(np.uint8)).convert('RGBA'); L.putalpha(Image.fromarray(al))
    L=L.crop(L.getbbox())
    s=wd/L.width; return L.resize((wd,int(L.height*s)),Image.LANCZOS)
@functools.lru_cache(None)
def l2_mark(wd):
    """'LINEAGE II' wordmark (metal gradient), same height family as the META logo"""
    L1,_=text_layer('LINEAGE',UNB(70,900),(255,255,255,255),pad=12,shadow=False)
    L2,_=text_layer('II',UNB(120,900),(255,255,255,255),pad=12,shadow=False)
    P=Image.new('RGBA',(L1.width+L2.width-10,max(L1.height,L2.height)),(0,0,0,0))
    P.alpha_composite(L1,(0,int(P.height-L1.height-6))); P.alpha_composite(L2,(L1.width-10,0))
    P=gold_fill(P,0,shimmer=False,c1=(118,126,140),c2=(250,252,255))
    sh=Image.new('RGBA',P.size,(0,0,0,0)); sh.paste(Image.new('RGBA',P.size,(0,0,0,170)),(0,0),P.getchannel('A'))
    out=Image.new('RGBA',(P.width+40,P.height+40),(0,0,0,0)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)),(24,26)); out.alpha_composite(P,(20,20))
    s=wd/out.width; return out.resize((wd,int(out.height*s)),Image.LANCZOS)
@functools.lru_cache(None)
def end_bg():
    im=load('av10',1)
    g=ImageEnhance.Brightness(im).enhance(0.32)
    bg=cover(g,W//8,H//8,z=1.4).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC)
    a=np.asarray(bg).astype(np.float32)
    yy=np.linspace(0,1,H)[:,None,None]; a=a*(0.8+0.2*np.cos(yy*3.1))+np.array(PAL['tint'])*2*(1-yy)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
def particles(b,t,n=40,seed=2,col=GOLD2):
    rng=random.Random(seed); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for i in range(n):
        x=rng.uniform(0,W); y0=rng.uniform(0,H); sp=rng.uniform(18,60); r=rng.uniform(1.5,4)
        y=(y0-t*sp)%H; tw=0.5+0.5*math.sin(t*rng.uniform(1,3)+i)
        d.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(60+140*tw),))
    b.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.2)))
@functools.lru_cache(None)
def name_img():
    L,_=text_layer('Markus Brown',UNB(80,800),(255,255,255,255),stroke=0); return L
@functools.lru_cache(None)
def link_img(lit):
    pw,ph=900,124; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    if lit:
        d.rounded_rectangle((40,40,40+pw,40+ph),radius=62,outline=GOLD2+(200,),width=16); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,40,40+pw,40+ph),radius=62,fill=(tuple(int(v*0.35) for v in ACC2)+(245,) if lit else PANEL+(235,)),outline=GOLD+(255,),width=4)
    # chain-link icon
    cx,cy=40+76,40+ph//2
    for dx,ang in ((-11,-40),(11,-40)):
        R=Image.new('RGBA',(80,80),(0,0,0,0)); ImageDraw.Draw(R).rounded_rectangle((14,28,66,52),radius=12,outline=GOLD2+(255,),width=6)
        R=R.rotate(ang,resample=Image.BICUBIC); P.alpha_composite(R,(cx+dx-40,cy-40+(-dx//2)))
    f=INTB(54,700); s1='l2meta.net/ru/r/'; s2='MARKUS'
    tw=f.getlength(s1)+f.getlength(s2); x=40+150+(pw-170-tw)/2
    d.text((x,cy),s1,font=f,fill=CREAM+(255,),anchor='lm'); d.text((x+f.getlength(s1),cy),s2,font=f,fill=GOLD2+(255,),anchor='lm')
    return P
@functools.lru_cache(None)
def disclaimer():
    L,_=text_layer('неофициальный (приватный) сервер L2Meta',INTB(30,450),(200,190,170,200),shadow=False,pad=6); return L
@functools.lru_cache(None)
def circ_mask(d_):
    m=Image.new('L',(d_*3,d_*3),0); ImageDraw.Draw(m).ellipse((0,0,d_*3-1,d_*3-1),fill=255); return m.resize((d_,d_),Image.LANCZOS)

def av_frame(t):
    i=int(math.floor((t-AVS)*FPS+1e-6))+1; n=META.get('av10',140)
    if i>n:   # idle tail: slow ping-pong over the last 6 silent frames instead of a frozen face
        k=(i-n)//2; per=10; k%=per; i=n-(k if k<=5 else per-k)
    return load('av10',max(1,i))

@functools.lru_cache(None)
def amber_edges():
    """edge shade in the game's amber: ~18% of the width / ~14% of the height from each edge"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    ex=np.clip(1-np.minimum(xx,W-1-xx)/(W*0.18),0,1); ey=np.clip(1-np.minimum(yy,H-1-yy)/(H*0.14),0,1)
    e=1-(1-ex**1.7)*(1-ey**1.7)
    L=Image.new('RGBA',(W,H),AMB+(255,)); L.putalpha(Image.fromarray((e*225).astype(np.uint8))); return L

def drop_pose(t):
    """(dy, dx, scale) of the falling avatar card"""
    u=t-AV0
    if u<DROP: return -H*(1-(u/DROP)**2), 0.0, 1.06
    v=u-DROP
    dy=38*math.exp(-v*8)*math.sin(v*30)
    dx=11*math.exp(-v*10)*math.sin(v*61+0.7)
    return dy, dx, 1.0+0.06*math.exp(-v*7)

CIR_D=360                             # v5 layout A: smaller circle, phone capture below
CIR_C=(540,455)
def avatar_card(t):
    """v4: the end card itself (blurred bg, logos, avatar in the ring) with the amber edge shade; it drops in at AV0"""
    b=end_bg().copy(); particles(b,t)
    l2=l2_mark(400); mt=meta_logo(300); y=170; gap=40
    x=W/2-(l2.width+gap*2+5+mt.width)/2
    b.alpha_composite(l2,(int(x),int(y-l2.height/2))); x+=l2.width+gap
    b.alpha_composite(Image.new('RGBA',(5,118),GOLD+(170,)),(int(x),y-59)); x+=5+gap
    b.alpha_composite(mt,(int(x),int(y-mt.height/2)))
    avatar_circle(b,t,CIR_C[0],CIR_C[1],CIR_D,(628,655),700)
    b.alpha_composite(amber_edges())
    v=t-(AV0+DROP)
    if v>0:   # warm carry-over from the game grade right after the landing
        a=int(55*math.exp(-v*2.5))
        if a>2: b.alpha_composite(Image.new("RGBA",(W,H),PAL['flash']+(a,)))
    return b

def drop_frame(t,under):
    """avatar card falling onto the last game frame (under), then bounce + shake"""
    dy,dx,s=drop_pose(t); card=avatar_card(t); end_overlays(card,t)
    if s!=1.0:
        cw,ch=int(W*s),int(H*s); card=card.resize((cw,ch),Image.BILINEAR)
    else: cw,ch=W,H
    u=t-AV0
    if u<DROP:   # vertical motion blur ~ speed of the fall
        sp=int(min(300,2*H*u/DROP**2/FPS*0.6))
        if sp>6:   # box blur along the fall (180-degree shutter), transparent past the bottom edge
            a=np.asarray(card).astype(np.float32); a[...,:3]*=a[...,3:4]/255
            a=np.concatenate([a,np.zeros((sp,cw,4),np.float32)],0)
            cs=np.concatenate([np.zeros((1,cw,4),np.float32),np.cumsum(a,0)],0)
            o=(cs[sp:sp+ch]-cs[0:ch])/sp
            al=np.maximum(o[...,3:4],1e-3); o[...,:3]=o[...,:3]*255/al
            card=Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA')
        q=ease(u/DROP); under=under.copy()
        under.alpha_composite(Image.new('RGBA',(W,H),AMB+(int(170*q),)))
        y_edge=int(H+dy)   # shadow under the card's bottom edge
        sh=Image.new('RGBA',(W,90),(0,0,0,0)); dd=ImageDraw.Draw(sh)
        for y in range(90): dd.line((0,y,W,y),fill=(0,0,0,int(160*(1-y/90)**2)))
        if 0<y_edge<H: under.alpha_composite(sh,(0,y_edge))
        b=under
    else:
        b=Image.new('RGBA',(W,H),(0,0,0,255))
    b.alpha_composite(card,(int(W/2-cw/2+dx),int(H/2-ch/2+dy)))
    return b

def avatar_circle(b,t,cx,cy,d_,src_c,src_side,ring_a=1.0):
    im=av_frame(t); sx,sy=src_c; h_=src_side/2
    cr=im.crop((int(sx-h_),int(sy-h_),int(sx+h_),int(sy+h_))).resize((d_,d_),Image.LANCZOS)
    if ring_a>0:
        R=d_+44; g=Image.new('RGBA',(R+80,R+80),(0,0,0,0)); dd=ImageDraw.Draw(g)
        dd.ellipse((40,40,40+R,40+R),fill=GOLD+(int(140*ring_a),)); g=g.filter(ImageFilter.GaussianBlur(18))
        dd=ImageDraw.Draw(g); dd.ellipse((40+6,40+6,40+R-6,40+R-6),outline=GOLD2+(int(255*ring_a),),width=8)
        b.alpha_composite(g,(int(cx-g.width/2),int(cy-g.height/2)))
    b.paste(cr,(int(cx-d_/2),int(cy-d_/2)),circ_mask(d_))

@functools.lru_cache(None)
def phone_mask():
    """feathered alpha for the 1080x700 phone insert: soft top/bottom into the end-card background, light side fade"""
    ph,pw=700,1080; yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32)
    ey=np.clip(np.minimum(yy,ph-1-yy)/110,0,1); ex=np.clip(np.minimum(xx,pw-1-xx)/26,0,1)
    m=ey*ex; m=m*m*(3-2*m); return Image.fromarray((m*255).astype(np.uint8))
def phone_insert(b,t,cy=1140):
    if t<TPH: return
    u=t-TPH; n=META.get('phone',231)
    i=min(n,max(1,int(math.floor((PH_SRC+u)*FPS))+1))
    im=load('phone',i).convert('RGBA'); im.putalpha(phone_mask())
    p=eout(u/0.35); a=min(1,u/0.25)
    L=scaled(im,lerp(0.92,1.0,p))
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(cy-L.height/2+lerp(70,0,p))))
@functools.lru_cache(None)
def mob_title():
    L,_=text_layer('МОБИЛЬНАЯ LINEAGE 2',UNB(60,900),(255,255,255,255)); return L
@functools.lru_cache(None)
def badge(s):
    f=INTB(44,700); wd=int(f.getlength(s)+70); hh=76
    P=Image.new('RGBA',(wd+40,hh+40),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((20,20,20+wd,20+hh),radius=hh//2,fill=PANEL+(225,),outline=GOLD+(255,),width=3)
    d.text((20+wd/2,20+hh/2),s,font=f,fill=CREAM+(255,),anchor='mm'); return P
def end_frame(t):
    if t<AV0+0.9: return None   # drop/bounce is composed in frame() over the game frame
    b=avatar_card(t); end_overlays(b,t); return b
def end_overlays(b,t):
    """v5: everything that appears after the landing (phone, title, badges, link + click); also drawn on the bouncing card"""
    phone_insert(b,t)
    # «МОБИЛЬНАЯ LINEAGE 2» + iOS / Android badges
    tt=TPH+0.35
    if t>=tt:
        p=eout((t-tt)/0.3); L=gold_fill(mob_title(),t,phase=0.2)
        b.alpha_composite(fade_in(L,p),(int(W/2-L.width/2),int(1478-L.height/2+lerp(24,0,p))))
    bx=[badge('iOS'),badge('Android')]; gap=-16; tw=sum(x.width for x in bx)+gap; x=W/2-tw/2
    for k,P in enumerate(bx):
        tb=TPH+0.55+k*0.12
        if t>=tb:
            p=back((t-tb)/0.3); Ps=scaled(P,lerp(0.6,1.0,p))
            b.alpha_composite(fade_in(Ps,min(1,(t-tb)/0.12)),(int(x+P.width/2-Ps.width/2),int(1575-Ps.height/2)))
        x+=P.width+gap
    # link pill under the avatar + click
    LY=745
    if t>=TLNK:
        p=back((t-TLNK)/0.3); lit=t>=TCLK
        P=link_img(lit); s=lerp(0.6,0.9,p)*(0.95 if TCLK<=t<TCLK+0.1 else 1.0)
        P=scaled(P,s); a=min(1,(t-TLNK)/0.15)
        b.alpha_composite(fade_in(P,a),(int(W/2-P.width/2),int(LY-P.height/2)))
        lx,ly=W/2+140,LY+14
        tc=TCLK-0.75
        if t>=tc:
            q2=eout((t-tc)/0.75); cx_=lerp(990,lx,q2); cy_=lerp(1180,ly,q2)
            if t>=TCLK:
                rr=t-TCLK
                for k_ in range(3):
                    r=30+k_*34+rr*260; al=max(0,1-rr*1.6-k_*0.2)
                    if al>0:
                        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).ellipse((lx-r,ly-r,lx+r,ly+r),outline=GOLD2+(int(230*al),),width=6); b.alpha_composite(L)
            cur=Image.new('RGBA',(60,80),(0,0,0,0)); dd=ImageDraw.Draw(cur)
            dd.polygon([(4,4),(4,62),(18,48),(30,74),(40,70),(28,44),(48,44)],fill=(255,255,255,255),outline=(0,0,0,255),width=3)
            s_=0.82 if TCLK<=t<TCLK+0.12 else 1.0
            b.alpha_composite(scaled(cur,s_),(int(cx_-4),int(cy_-4)))
    return


# ---------- frame ----------
@functools.lru_cache(None)
def vignette():
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W*0.75))**2+((yy-H/2)/(H*0.72))**2)
    v=(np.clip((d-0.55)/0.6,0,1)**1.5*170).astype(np.uint8); L=Image.new('RGBA',(W,H),(3,4,6,255)); L.putalpha(Image.fromarray(v)); return L

def frame(t):
    bf=base_frame(t)
    if bf is None:
        b=end_frame(t)
        if b is None:   # avatar card drops onto the frozen-on last game shot
            tt=min(t,SC[-1][1]-0.01)
            under=scene_frame(len(SC)-1,tt) if t<AV0+DROP+0.02 else None
            b=drop_frame(t,under)
    else:
        b=shake_img(bf,t); story_graphics(b,t); draw_hero(b,t)
    b.alpha_composite(vignette())
    if t<AV0: draw_captions(b,t)   # v5: no captions on the end card
    rgb=b.convert('RGB')
    if t>TOT-0.25:
        rgb=Image.blend(rgb,Image.new('RGB',(W,H),(0,0,0)),ease((t-(TOT-0.25))/0.25))
    return rgb


# ---------- cover (first frame) ----------
COVER=3                               # cover frames before the story (0.12 s); audio is delayed by the same amount in mix.py
NF=COVER+int(round(TOT*FPS))
def big_line(b,s,y,size,fill,stroke=10,gold=False,maxw=1000):
    L,_=text_layer(s,UNB(size,900),(255,255,255,255) if gold else fill+(255,),stroke=stroke,sfill=(10,8,6))
    if gold: L=gold_fill(L,0.9,phase=0.0)
    if L.width>maxw+80: L=scaled(L,(maxw+80)/L.width)
    b.alpha_composite(L,(int(W/2-L.width/2),int(y-L.height/2)))
@functools.lru_cache(None)
def cover_img():       # the same hour, twenty years apart: CRT above, phone below
    n=screen_into('night',V(scr=('castle',1.0)),0.0,gimg('night')); k=screen_into('kitchen',V(scr=('m_hills',1.0)),0.0,gimg('kitchen')); hh=H//2
    b=Image.new('RGBA',(W,H)); b.paste(cover(n,W,hh,z=1.05,cx=0.75,cy=0.36).convert('RGBA'),(0,0)); b.paste(cover(k,W,hh,z=1.0,cy=0.68).convert('RGBA'),(0,hh))
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(H): d.line((0,y,W,y),fill=(0,0,0,int(225*max(0,1-y/560)**0.7+215*max(0,(y-1380)/540)**0.6)))
    b.alpha_composite(sh); ImageDraw.Draw(b).rectangle((0,hh-5,W,hh+5),fill=ACC+(255,)); b.alpha_composite(vignette())
    big_line(b,'В 15 БЫЛА',185,130,(255,255,255)); big_line(b,'ВСЯ НОЧЬ',360,200,ACC,stroke=12)
    big_line(b,'ТЕПЕРЬ',1545,130,(255,255,255)); big_line(b,'20 МИНУТ',1715,200,ACC,stroke=12)
    return b.convert('RGB')
def frame_at(fi):
    return cover_img() if fi<COVER else frame((fi-COVER)/FPS)

if __name__=='__main__':
    if sys.argv[1]=='still':
        for x_ in sys.argv[3:]: frame(float(x_)).save(f'{sys.argv[2]}_{float(x_):05.2f}.png')
        sys.exit()
    if sys.argv[1]=='cover':
        cover_img().save(sys.argv[2]); sys.exit()
    f0,f1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    f1=min(f1,NF)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','ffv1','-level','3',out],stdin=subprocess.PIPE)
    for f in range(f0,f1):
        p.stdin.write(frame_at(f).tobytes())
    p.stdin.close(); p.wait()
