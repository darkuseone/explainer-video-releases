# l2m11 renderer: «Lineage 3 так и не вышла» (NCsoft vs the ex-Lineage III team -> Bluehole -> TERA / PUBG / Krafton). 1080x1920, 25 fps.
# Engine, captions and the whole end card are taken from l2m10/b/r.py (end card v5 unchanged: logos, calm avatar av10, link pill + click,
# Markus's phone capture, «МОБИЛЬНАЯ LINEAGE 2» + iOS / Android) — the avatar, phone frames and CTA voice are read from l2m10, no new HeyGen.
# Story graphics: LINEAGE III title + «НЕ ВЫШЛА» stamp, card chains (NCsoft -> new studio -> PUBG; plan -> Japanese company),
# «УВОЛЕН», ~40 developers counter, BLUEHOLE card, LINEAGE III folder + «СЕКРЕТНО», sentence panel, 2 000 000 000 won -> 0,
# file deletion window, studio timeline 2007 / 2011 / 2017 / 2018.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>
import math, random, json, sys, os, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

W,H,FPS=1080,1920,25
B=os.path.dirname(os.path.abspath(__file__))+'/'
FD=os.path.abspath(B+'../../../fonts')+'/'
KO='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'      # Hangul (system font)
L10=os.path.abspath(B+'../../l2m10')+'/'
SHD=[L10+'b/shots/',os.path.abspath(B+'../../l2m09/b/shots')+'/',os.path.abspath(B+'../../l2m07/b/shots')+'/',os.path.abspath(B+'../../l2m08/b/shots')+'/']
A7=os.path.abspath(B+'../../l2m07/b/assets')+'/'
CREAM=(246,234,210); GOLD=(232,184,96); GOLD2=(255,226,150); INK=(38,26,18); RED=(200,34,34); PAPER=(236,226,206)
YEL=(255,211,77); BLUE=(150,200,255)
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
AMB=(38,26,12)                        # dark amber of the last game shots (epic_h, gold grade) for the edge shade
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
    a[...,0]*=1.03; a[...,2]*=0.95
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
SC=[
 # hook: "Lineage 3 так и не вышла. Её команда ушла из NCsoft и основала студию, которая потом выпустила PUBG."
 (0.0, c(6),'anth_v','vert',V(src=1.6,z0=1.14,z1=1.0,dark=0.3)),
 (c(6), c(10),'val_h','win',V(src=7.5,z0=1.05,z1=1.15,tr=('flash',0.1))),
 (c(10), c(14),'raid2','win',V(src=12.0,z0=1.05,z1=1.15,dark=0.35)),
 (c(14), c(18),'epic_h','win',V(src=6.0,z0=1.05,z1=1.15,dark=0.35)),
 # "2007. Lineage 2 — хит, и NCsoft уже делает третью часть. Ведёт её продюсер второй Lineage."
 (c(18), c(19),'castle','win',V(src=0.5,z0=1.0,z1=1.08,tr=('dissolve',0.2))),
 (c(19), c(22),'town','win',V(src=2.0,z0=1.05,z1=1.12)),
 (c(22), c(28),'field','win',V(src=3.0,z0=1.05,z1=1.15,dark=0.3)),
 (c(28), c(33),'throne','win',V(src=0.0,speed=0.9,z0=1.0,z1=1.08,dark=0.3)),
 # "Но он спорит с начальством о том, какой должна быть игра, — и в феврале его увольняют. За ним уходят около сорока разработчиков."
 (c(33), c(44),'pvp_h','win',V(src=8.0,z0=1.05,z1=1.15)),
 (c(44), c(52),'hg_chair','vert',V(src=0.0,z0=1.0,z1=1.08,dark=0.1,tr=('flashred',0.2))),
 (c(52), c(55),'last_v','win',V(src=0.5,z0=1.05,z1=1.12)),
 # "С новыми инвесторами они открывают свою студию — Bluehole."
 (c(55), c(59),'dw_fs','win',V(src=0.5,z0=1.05,z1=1.15,dark=0.25,tr=('dissolve',0.2))),
 (c(59), c(64),'heal_party','win',V(src=1.0,z0=1.05,z1=1.15,dark=0.3)),
 # "NCsoft идёт в прокуратуру: вы унесли секреты Lineage 3."
 (c(64), c(68),'hg_trace','vert',V(src=0.5,z0=1.0,z1=1.08,tr=('flashred',0.2))),
 (c(68), c(73),'hg_thieves','vert',V(src=0.3,z0=1.04,z1=1.12,dark=0.2)),
 # "Суд устанавливает: секретный план игры передали японской игровой компании."
 (c(73), c(78),'hg_court','win',V(src=0.0,speed=0.6,z0=1.0,z1=1.1,cy=0.2,dark=0.25,tr=('flash',0.12))),
 (c(78), c(82),'val_drg','win',V(src=0.3,z0=1.05,z1=1.12,dark=0.35)),
 # "Руководителю — полтора года условно. Остальным — условные сроки и штрафы."
 (c(82), c(86),'prison_h','win',V(src=1.0,z0=1.05,z1=1.12,dark=0.35)),
 (c(86), c(91),'dag_dark','win',V(src=0.5,z0=1.05,z1=1.12,dark=0.4)),
 # "Потом гражданский иск: NCsoft требует миллиарды вон. Первый суд присуждает два миллиарда,"
 (c(91), c(94),'walls','win',V(src=0.3,z0=1.05,z1=1.12,dark=0.3,tr=('dissolve',0.2))),
 (c(94), c(98),'raid2','win',V(src=20.0,z0=1.05,z1=1.12,dark=0.35)),
 (c(98), c(103),'hg_thieves','vert',V(src=3.0,z0=1.1,z1=1.16,dark=0.2)),
 # "но в 2014-м Верховный суд решает: компенсации — ноль. Только уничтожить файлы Lineage 3,"
 (c(103), c(110),'hg_court','win',V(src=2.0,speed=0.6,z0=1.04,z1=1.12,cy=0.2,tr=('flash',0.12))),
 (c(110), c(113),'val_h','win',V(src=0.5,z0=1.05,z1=1.12,desat=0.5,dark=0.3)),
 (c(113), c(118),'lava','win',V(src=1.0,z0=1.05,z1=1.15,desat=0.6,dark=0.3)),
 # "а сама Lineage 3 так и не вышла."
 (c(118), c(126),'anth_v','vert',V(src=9.0,z0=1.0,z1=1.1,desat=0.7,dark=0.4,tr=('dissolve',0.25))),
 # "Bluehole тем временем выпускает TERA, а в 2017-м — PUBG, десятки миллионов копий. Сегодня эта студия называется Krafton,"
 (c(126), c(131),'sum_uni2','win',V(src=0.5,z0=1.05,z1=1.15,dark=0.4,tr=('flash',0.12))),
 (c(131), c(135),'arch_boom','win',V(src=0.3,z0=1.05,z1=1.15,dark=0.4)),
 (c(135), c(140),'dw_corr','win',V(src=0.5,z0=1.05,z1=1.15,dark=0.4)),
 (c(140), c(145),'tank_pal','win',V(src=0.3,z0=1.05,z1=1.15,dark=0.4)),
 # "так что, когда прыгаешь с парашютом в PUBG, вспомни: всё началось с Lineage 3, которой так и не случилось."
 (c(145), c(153),'raid2','win',V(src=40.0,z0=1.05,z1=1.15,tr=('dissolve',0.25))),
 (c(153), c(157),'epic_h','win',V(src=0.5,z0=1.05,z1=1.12,gold=0.15)),
 (c(157), AV0+DROP+0.05,'epic_h','win',V(src=3.0,z0=1.05,z1=1.15,gold=0.25,tr=('flash',0.15))),
]


def scene_frame(k,t):
    t0,t1,shot,mode,o=SC[k]
    rel=t-t0; src=o.get('src',0.0)
    i=int(math.floor((src+max(0,rel)*o.get('speed',1.0))*FPS+1e-6))+1
    im=load(shot,i)
    p=ease((t-t0)/max(0.01,t1-t0)); z=lerp(o.get('z0',1.0),o.get('z1',1.0),p)
    desat=o.get('desat',0.0)
    if 'desatramp' in o:
        a,b_=o['desatramp']; desat=max(desat,0.85*ease((t-a)/(b_-a)))
    g=grade(im,red=o.get('red',0.0),desat=desat,dark=o.get('dark',0.0),gold=o.get('gold',0.0))
    if mode=='vert':
        return cover(g,W,H,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5)).convert('RGBA')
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
                col=(255,240,200) if kind=='flash' else (255,90,70)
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
KEY={'lineage','3','3.','3,','ncsoft','pubg.','pubg','pubg,','2007.','хит,','третью','продюсер','увольняют.','сорока','разработчиков.','bluehole.',
     'прокуратуру.','секреты','японской','полтора','условно,','штрафы.','миллиарды','два','миллиарда,','2014-м','верховный','ноль.',
     'уничтожить','вышла.','tera,','2017-м','десятки','миллионов','krafton,','парашютом','случилось.','настоящую','мобильную','ссылке','профиля.','2'}
DISP={10:'NCsoft',17:'PUBG.',23:'NCsoft',30:'продюсер',64:'NCsoft',94:'NCsoft',116:'Lineage',117:'3,',120:'Lineage',121:'3',
      126:'Bluehole',130:'TERA,',135:'PUBG',144:'Krafton,',152:'PUBG,',154:'всё',157:'Lineage',158:'3,',159:'которой'}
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
HERO=[
 (0.02, c(6)-0.04,'title',('LINEAGE III',w(4)-0.02,'НЕ ВЫШЛА')),
 (w(52)-0.04, c(55)-0.06,'count',(40,'РАЗРАБОТЧИКОВ',0.6,'≈ ')),
 (w(101)-0.04, c(103)-0.06,'count',(2000000000,'ВОН · ПЕРВЫЙ СУД',0.9,'')),
 (w(110)-0.04, c(113)-0.06,'countdown',(2000000000,'ВОН · ВЕРХОВНЫЙ СУД',0.7)),
 (w(120)-0.04, c(126)-0.04,'title',('LINEAGE III',w(124)-0.02,'НЕ ВЫШЛА')),
 (w(157)-0.04, w(160)-0.06,'title',('LINEAGE III',None,None)),
]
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
            L,_=text_layer(s,UNB(180,900),(255,255,255,255),stroke=0); L=gold_fill(L,t,phase=0.2)
            sc=lerp(0.72,1.0,back(p/0.25))*(1+0.03*p)
            if L.width*sc>1040: sc=1040/L.width
            if ts is not None and t>=ts:   # stamp hit: small shake + desaturate the title
                u=t-ts; sh=12*math.exp(-u*14)*math.sin(u*70)
                L=ImageEnhance.Color(L).enhance(max(0.25,1-u*3))
            else: sh=0
            L=scaled(L,sc); al=min(1,p/0.06)*min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2+sh),int(H*0.40-L.height/2)))
            if ts is not None: stamp_show(b,t,ts,t1-0.02,st,int(H*0.40+190),RED,104,rot=-6)
        elif kind in ('count','countdown'):
            if kind=='count':
                N,lab,dur,pre=pl; v=int(N*eout(p/dur)); v=v//10*10 if (v<N and N>=1000) else v
            else:
                N,lab,dur=pl; pre=''; v=int(N*(1-eout(p/dur))); v=v//10*10 if v>0 else 0
            zero=kind=='countdown' and v==0
            L,_=text_layer(pre+fmt_sp(v),UNB(250,900),(255,255,255,255))
            L=gold_fill(L,t,phase=0.1) if not zero else gold_fill(L,t,phase=0.1,c1=(200,40,30),c2=(255,110,90),shimmer=False)
            sc=lerp(0.8,1.0,back(p/0.25))*min(1,1040/L.width); L=scaled(L,sc)
            al=min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.40-L.height/2)))
            if p>0.3:
                q2=eout((p-0.3)/0.2)*al; L2,_=text_layer(lab.upper(),UNB(72,800),(255,255,255,255),stroke=8,sfill=(10,8,6))
                if L2.width>1040: L2=scaled(L2,1040/L2.width)
                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+140+30*(1-q2))))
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

@functools.lru_cache(None)
def profile_img():
    L1,_=text_layer('Craig Smallwood',OSW(92,650),(255,255,255,255),stroke=6,sfill=(8,8,8),pad=24)
    L2,_=text_layer('51 год · ветеран · Гавайи',OSW(58,500),GOLD2+(255,),stroke=5,sfill=(8,8,8),pad=20)
    wd=max(L1.width,L2.width)+60; hh=L1.height+L2.height-10
    P=Image.new('RGBA',(wd,hh+20),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((10,14,wd-10,hh+6),radius=26,fill=(6,10,18,160),outline=(120,170,255,140),width=3)
    P.alpha_composite(L1,(int(wd/2-L1.width/2),0)); P.alpha_composite(L2,(int(wd/2-L2.width/2),L1.height-16))
    return P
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
def l2_to_aion(b,t,t0,ta,t1):
    a=life(t,t0,t1)
    if a<=0: return
    cy=WY+WH/2-20
    A=pill('LINEAGE II',(26,18,10),GOLD2)
    if t>ta: A=fade_in(A,lerp(1,0.45,eout((t-ta)/0.4)))
    pop_show(b,t,t0,t1,A,W/2,cy-150,float_=False)
    if t>ta-0.25:   # arrow grows down
        q=eout((t-(ta-0.25))/0.25); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        y1=cy-70; y2=lerp(y1,cy+60,q); d.line((W/2,y1,W/2,y2),fill=CREAM+(int(240*a),),width=10)
        if q>0.9: d.polygon([(W/2-30,y2-10),(W/2+30,y2-10),(W/2,y2+30)],fill=CREAM+(int(240*a),))
        b.alpha_composite(L)
    if t>ta: pop_show(b,t,ta,t1,pill('AION',(18,30,58),(170,215,255)),W/2,cy+150,float_=False)

def rows_panel(b,t,t0,t1,title,rows,strike=(),y0=None,rh=104,num_w=170,nfs=60,tfs=52):
    """rows: (t_in, big, text); strike: (t_strike, row_index)"""
    a0=life(t,t0,t1)
    if a0<=0: return
    x0,pw=90,900; ph=96+len(rows)*(rh+12); y0=y0 if y0 is not None else int(WY+WH/2-ph/2)
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=(12,9,7,int(215*a0)),outline=GOLD+(int(220*a0),),width=3)
    d.text((W/2,y0+26),title,font=OSW(46,650),fill=GOLD2+(int(255*a0),),anchor='ma')
    b.alpha_composite(P)
    for k,(tk,big,txt) in enumerate(rows):
        if t<tk: continue
        p=eout((t-tk)/0.18); y=y0+92+k*(rh+12)
        R=Image.new('RGBA',(pw-60,rh+4),(0,0,0,0)); dr=ImageDraw.Draw(R)
        dr.rounded_rectangle((0,0,pw-61,rh),radius=16,fill=(36,28,20,230),outline=(110,90,64,255),width=2)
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

@functools.lru_cache(None)
def folder_img():
    fw,fh=660,430; P=Image.new('RGBA',(fw+100,fh+100),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((54,70,54+fw,50+fh),radius=22,fill=(0,0,0,160)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,50,50+250,50+80),radius=18,fill=(190,152,88,255))
    d.rounded_rectangle((50,90,50+fw,50+fh),radius=22,fill=(214,178,112,255),outline=(150,112,60,255),width=3)
    rng=np.random.default_rng(5)
    d.rounded_rectangle((50+90,90+90,50+fw-90,90+300),radius=10,fill=(244,238,224,255),outline=(170,150,120,255),width=2)
    d.text((50+fw/2,90+160),'LINEAGE III',font=UNB(64,900),fill=INK+(255,),anchor='mm')
    d.text((50+fw/2,90+240),'внутренние материалы',font=OSW(44,550),fill=(110,90,70,255),anchor='mm')
    return P
def folder_show(b,t,t0,t1):
    a=life(t,t0,t1)
    if a<=0: return
    p=t-t0; P=folder_img(); s=lerp(1.15,1.0,eout(p/0.25))
    L=scaled(P,s).rotate(-2,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(WY+WH/2-L.height/2+lerp(50,0,eout(p/0.25)))))

def deleting(b,t,t0,t1,tb):
    """«Удаление…» window: LINEAGE III files, red progress bar tb..tb+1.1"""
    a=life(t,t0,t1)
    if a<=0: return
    pw,ph=900,360; x0=(W-pw)//2; y0=int(WY+WH/2-ph/2-10); p=t-t0
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0+10,y0+18,x0+pw+10,y0+ph+18),radius=22,fill=(0,0,0,120))
    P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=22,fill=(24,20,18,248),outline=(120,60,50,255),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+80),radius=22,fill=(60,22,20,255)); d.rectangle((x0,y0+56,x0+pw,y0+80),fill=(60,22,20,255))
    d.text((x0+40,y0+40),'Удаление',font=INTB(42,700),fill=(255,220,210,255),anchor='lm')
    # folder icon
    fx,fy=x0+50,y0+120; d.rounded_rectangle((fx,fy,fx+46,fy+18),radius=5,fill=(214,178,112,255)); d.rounded_rectangle((fx,fy+10,fx+96,fy+76),radius=8,fill=(214,178,112,255))
    d.text((fx+130,fy+38),'LINEAGE III',font=UNB(52,900),fill=CREAM+(255,),anchor='lm')
    q=eout((t-tb)/1.1) if t>tb else 0.0
    bx0,by0,bx1,by1=x0+50,y0+240,x0+pw-50,y0+290
    d.rounded_rectangle((bx0,by0,bx1,by1),radius=12,fill=(50,44,40,255))
    if q>0: d.rounded_rectangle((bx0,by0,bx0+(bx1-bx0)*q,by1),radius=12,fill=(220,50,40,255))
    d.text((bx1,by0-26),f'{int(q*100)} %',font=INTB(36,700),fill=(255,180,170,255),anchor='rm')
    P.putalpha(P.getchannel('A').point(lambda v:int(v*a)))
    b.alpha_composite(P,(0,int(lerp(40,0,eout(p/0.25)))))

def story_graphics(b,t):
    # hook chain: NCsoft -> new studio -> PUBG
    chain(b,t,[(w(10)-0.04,'NCSOFT',(26,18,10),GOLD2),(w(13)-0.04,'НОВАЯ СТУДИЯ',(10,24,48),BLUE),(w(17)-0.04,'PUBG',(46,34,6),(255,206,70))],c(18)-0.05)
    slap(b,note_img(('2007',),420,41,sizes=(92,)),540,330,t,w(18)-0.04,c(22)-0.12,rot=-3)
    pop_show(b,t,w(25)-0.04,c(28)-0.05,card_img('LINEAGE III','в разработке',(26,18,10),GOLD2,tsize=80),540,WY+WH/2)
    pop_show(b,t,w(28)-0.04,c(33)-0.05,card_img('ПРОДЮСЕР LINEAGE II','руководит Lineage III',(14,18,28),BLUE,tsize=74,font='osw'),540,WY+WH/2)
    slap(b,note_img(('февраль 2007',),600,43,sizes=(80,)),540,330,t,w(46)-0.04,c(52)-0.12,rot=3)
    stamp_show(b,t,w(48)-0.04,c(52)-0.1,'УВОЛЕН',int(H*0.42),col=RED,size=110,rot=-8)
    pop_show(b,t,w(60)-0.04,c(64)-0.05,card_img('BLUEHOLE','новая студия · 2007',(10,24,48),BLUE,tsize=96),540,WY+WH/2)
    slap(b,note_img(('прокуратура',),560,45,sizes=(80,)),540,330,t,w(65)-0.04,c(68)-0.12,rot=-2)
    folder_show(b,t,w(69)-0.04,c(73)-0.05)
    stamp_show(b,t,w(70)-0.04,c(73)-0.1,'СЕКРЕТНО',int(WY+WH/2+40),col=RED,size=90,rot=-10)
    chain(b,t,[(w(75)-0.04,'ПЛАН LINEAGE III',(26,18,10),GOLD2),(w(79)-0.04,'ЯПОНСКАЯ КОМПАНИЯ',(40,12,14),(255,170,160))],c(82)-0.05,gap=260)
    rows_panel(b,t,w(82)-0.04,c(91)-0.05,'УГОЛОВНЫЙ ПРИГОВОР',[(w(82)-0.05,'1,5','года условно — руководителю'),(w(86)-0.05,None,'остальным — условно и штрафы')],num_w=170,tfs=46)
    slap(b,note_img(('гражданский иск',),640,47,sizes=(78,)),540,330,t,w(92)-0.04,c(98)-0.12,rot=3)
    pop_show(b,t,w(95)-0.04,c(98)-0.05,card_img('МИЛЛИАРДЫ ВОН','требует NCsoft',(26,18,10),GOLD2,tsize=80,font='osw'),540,WY+WH/2)
    slap(b,note_img(('2014 · Верховный суд',),760,49,sizes=(72,)),540,330,t,w(105)-0.04,c(110)-0.12,rot=-2)
    deleting(b,t,w(113)-0.04,c(118)-0.05,w(114))
    rows_panel(b,t,w(126)-0.04,c(145)-0.05,'ОТ BLUEHOLE ДО KRAFTON',[(w(126)-0.05,'2007','Bluehole'),(w(130)-0.05,'2011','TERA'),
               (w(135)-0.05,'2017','PUBG'),(w(144)-0.05,'2018','Krafton')],num_w=230,nfs=56)
    slap(b,note_img(('десятки миллионов копий',),820,51,sizes=(70,)),540,330,t,w(137)-0.04,c(140)-0.12,rot=2)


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
    P=gold_fill(P,0,shimmer=False,c1=(150,104,60),c2=(240,232,220))
    sh=Image.new('RGBA',P.size,(0,0,0,0)); sh.paste(Image.new('RGBA',P.size,(0,0,0,170)),(0,0),P.getchannel('A'))
    out=Image.new('RGBA',(P.width+40,P.height+40),(0,0,0,0)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)),(24,26)); out.alpha_composite(P,(20,20))
    s=wd/out.width; return out.resize((wd,int(out.height*s)),Image.LANCZOS)
@functools.lru_cache(None)
def end_bg():
    im=load('av10',1)
    g=ImageEnhance.Brightness(im).enhance(0.32)
    bg=cover(g,W//8,H//8,z=1.4).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC)
    a=np.asarray(bg).astype(np.float32)
    yy=np.linspace(0,1,H)[:,None,None]; a=a*(0.8+0.2*np.cos(yy*3.1))+np.array([22,14,6])*(1-yy)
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
    d.rounded_rectangle((40,40,40+pw,40+ph),radius=62,fill=((70,52,26,245) if lit else (16,12,9,235)),outline=GOLD+(255,),width=4)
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
        if a>2: b.alpha_composite(Image.new("RGBA",(W,H),(240,190,120,a)))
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
    d.rounded_rectangle((20,20,20+wd,20+hh),radius=hh//2,fill=(16,12,9,225),outline=GOLD+(255,),width=3)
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
    v=(np.clip((d-0.55)/0.6,0,1)**1.5*170).astype(np.uint8); L=Image.new('RGBA',(W,H),(8,5,3,255)); L.putalpha(Image.fromarray(v)); return L

def frame(t):
    bf=base_frame(t)
    if bf is None:
        b=end_frame(t)
        if b is None:   # avatar card drops onto the frozen-on last game shot
            tt=min(t,SC[-1][1]-0.01)
            under=scene_frame(len(SC)-1,tt) if t<AV0+DROP+0.02 else None
            b=drop_frame(t,under)
    else:
        b=bf; story_graphics(b,t); draw_hero(b,t)
    b.alpha_composite(vignette())
    if t<AV0: draw_captions(b,t)   # v5: no captions on the end card
    rgb=b.convert('RGB')
    if t>TOT-0.25:
        rgb=Image.blend(rgb,Image.new('RGB',(W,H),(0,0,0)),ease((t-(TOT-0.25))/0.25))
    return rgb

if __name__=='__main__':
    if sys.argv[1]=='still':
        frame(float(sys.argv[2])).save(sys.argv[3]); sys.exit()
    f0,f1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    NF=int(round(TOT*FPS)); f1=min(f1,NF)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','ffv1','-level','3',out],stdin=subprocess.PIPE)
    for f in range(f0,f1):
        p.stdin.write(frame(f/FPS).tobytes())
    p.stdin.close(); p.wait()
