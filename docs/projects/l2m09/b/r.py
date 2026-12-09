# l2m09 renderer: «Ограбление Антараса» (Korea 2005 loot heist). 1080x1920, 25 fps. Engine adapted from l2m08/b/r.py.
# Reference style (LoreMaster shorts): 1-2 word captions (white, black outline, key words #FFD34D), cuts every 1-2 s,
# 16:9 raid footage in a window + full-screen 9:16 HeyGen machinima; in-game nickname tags (Korean + translation),
# loot list, adena counter, stamps. Ending: HeyGen avatar CTA -> platform-neutral end screen (avatar, Markus Brown, link click).
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>
import math, random, json, sys, os, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

W,H,FPS=1080,1920,25
B=os.path.dirname(os.path.abspath(__file__))+'/'
FD=os.path.abspath(B+'../../../fonts')+'/'
KO='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'      # Hangul (system font)
SHD=[B+'shots/',os.path.abspath(B+'../../l2m07/b/shots')+'/',os.path.abspath(B+'../../l2m08/b/shots')+'/']
A7=os.path.abspath(B+'../../l2m07/b/assets')+'/'
CREAM=(246,234,210); GOLD=(232,184,96); GOLD2=(255,226,150); INK=(38,26,18); RED=(200,34,34); PAPER=(236,226,206)
YEL=(255,211,77)
OFF=0.10                      # story voice starts here
WY,WH=470,608                 # 16:9 window
CAPY=1232                     # caption centre (social UI starts ~1500)

WD=json.load(open(B+'../v/words_chk.json'))
WC=json.load(open(B+'../v/words_cta.json'))
def w(i): return WD[i][0]+OFF
def c(i): return WD[i][0]+OFF-0.08      # cut point just before word i
AV0=round(WD[-1][1]+OFF+0.08,2)       # game ends -> avatar card drops in from the top (v2)
DROP=0.30                             # fall time, lands at AV0+DROP with a bounce + shake
CTA0=AV0+DROP+0.04                    # CTA speech starts right after the landing
AVS=CTA0-0.15                         # HeyGen clip start (its audio has a 0.15 s lead)
SHR=CTA0+2.30                         # avatar shrinks into the end card ("можно...")
TCLK=CTA0+3.08                        # click on the link ("ссылке")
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
SC=[
 # hook: "250 человек часами убивали дракона, а всю добычу забрали двое, которых в рейд никто не звал."
 (0.0, 1.12,'anth_v','vert',V(src=0.3,z0=1.14,z1=1.0)),
 (1.12, c(4),'epic_h','win',V(src=2.0,z0=1.1,z1=1.2,tr=('flash',0.1))),
 (c(4), c(5),'anth_v','vert',V(src=15.0,z0=1.25,z1=1.35,tr=('flash',0.1))),
 (c(5), c(10),'hg_thieves','vert',V(src=3.4,z0=1.15,z1=1.25,tr=('flash',0.12))),
 (c(10), c(16),'last_v','win',V(src=0.5,z0=1.05,z1=1.15)),
 # "Корея. Конец 2005. Сервер Эйрин. Антарас — главный дракон Lineage 2."
 (c(16), c(19),'val_h','win',V(src=7.5,z0=1.0,z1=1.1,desat=0.35,tr=('dissolve',0.2))),
 (c(19), c(21),'zak_h','win',V(src=2.0,z0=1.05,z1=1.15)),
 (c(21), c(26),'anth_v','vert',V(src=13.4,z0=1.0,z1=1.12,tr=('flash',0.18))),
 # "Дракон падает. Рейд празднует. А двое, в невидимости — R-богач и «Будешь жить со мной?» — подбегают и собирают весь дроп."
 (c(26), c(30),'hg_dragon','vert',V(src=0.2,z0=1.0,z1=1.06)),
 (c(30), c(34),'hg_thieves','vert',V(src=0.0,z0=1.0,z1=1.08,tr=('dissolve',0.2))),
 (c(34), c(41),'dag_dark','vert',V(src=0.5,z0=1.1,z1=1.2,cy=0.4,dark=0.25)),
 (c(41), c(46),'hg_thieves','vert',V(src=1.8,z0=1.0,z1=1.12)),
 # "Тогда лут с босса мог поднять любой, кто стоял рядом."
 (c(46), c(50),'epic_h','win',V(src=6.0,z0=1.1,z1=1.2)),
 (c(50), c(55),'val_h','win',V(src=9.0,z0=1.05,z1=1.15)),
 # loot list / adena counter
 (c(55), c(61),'zak_h2','win',V(src=0.3,z0=1.05,z1=1.15,dark=0.15)),
 (c(61), c(67),'pvp_h','win',V(src=8.0,z0=1.05,z1=1.15,dark=0.15)),
 (c(67), c(72),'last_v','win',V(src=4.0,z0=1.05,z1=1.15,dark=0.3,gold=0.25)),
 (c(72), c(77),'val_h','win',V(src=0.3,z0=1.05,z1=1.15,dark=0.3,gold=0.25,tr=('flash',0.15))),
 # raid leader
 (c(77), c(85),'last_v','win',V(src=6.0,z0=1.0,z1=1.12)),
 (c(85), c(98),'hg_chair','vert',V(src=0.0,speed=0.85,z0=1.0,z1=1.06,desatramp=(w(96),w(98)),tr=('dissolve',0.25))),
 # police / lawyer
 (c(98), c(101),'prison_h','win',V(src=1.0,z0=1.05,z1=1.12,desat=0.2)),
 (c(101), c(107),'val_h','win',V(src=10.5,z0=1.05,z1=1.15,desat=0.3)),
 (c(107), c(109),'zak_h2','win',V(src=2.5,z0=1.1,z1=1.18,desat=0.3)),
 (c(109), c(115),'prison_h','win',V(src=5.0,z0=1.05,z1=1.12)),
 # thief's own clan leader / IP trace
 (c(115), c(120),'pvp_h','win',V(src=9.5,z0=1.05,z1=1.12)),
 (c(120), c(124),'epic_h','win',V(src=9.0,z0=1.1,z1=1.2)),
 (c(124), c(128),'town','win',V(src=2.0,z0=1.0,z1=1.1)),
 (c(128), c(131),'dag_dark','vert',V(src=3.0,z0=1.2,z1=1.3,cy=0.4,dark=0.3)),
 (c(131), c(136),'hg_trace','vert',V(src=0.0,z0=1.0,z1=1.1,tr=('dissolve',0.2))),
 (c(136), c(138),'hg_thieves','vert',V(src=5.0,z0=1.3,z1=1.45,red=0.25,tr=('flashred',0.25))),
 # court
 (c(138), c(143),'hg_court','vert',V(src=0.0,z0=1.0,z1=1.06,tr=('flash',0.15))),
 (c(143), c(151),'hg_court','vert',V(src=3.4,z0=1.0,z1=1.1)),
 (c(151), c(156),'anth_v','vert',V(src=1.5,z0=1.0,z1=1.1,gold=0.2,tr=('dissolve',0.2))),
 (c(156), AV0+DROP+0.05,'epic_h','win',V(src=0.5,z0=1.05,z1=1.15,gold=0.25)),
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
KEY={'250','дракона,','добычу','двое,','звал.','корея.','2005.','эйрин.','антарас.','lineage','2.','дракон','падает.','невидимости.',
     'r-богач','дроп.','любой,','рядом.','2','заточки,','13','воскрешения','ожерелье.','4','миллиарда','адены.','11','тысяч','долларов',
     'деньгами.','настоящую','сасорис','пропал.','имуществом.','адвоката','счёт.','вора,','запора.','незнакомцу.','ip.','сам.','суд.','штраф.',
     'миллиона','вон.','серьга','прецедентом.','реальными','мобильную','2?','ссылке','профиля.'}
DISP={24:'Lineage',25:'2.',34:'R-богач',35:None,92:'пока их',93:None,47:'лут с',59:'заточки,',60:None,71:'адены.',114:'счёт.',67:'Остальное —',68:None,82:'чём'}
DISPC={5:'Lineage',6:'2'}
HIDE=[(c(34),c(41)-0.02)]               # nickname tags carry the text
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

# hero words: (t0,t1,kind,payload) — dim + big centred text; captions hidden meanwhile
HERO=[
 (0.02, w(2)-0.06,'count',('250','человек')),
 (w(21)-0.04, w(22)-0.06,'big',('АНТАРАС',None,150)),
 (w(136)-0.04, c(138)-0.04,'stamp',('ОН САМ',RED,150)),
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
        y0=CAPY if t<SHR else 1300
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
        dim=Image.new('RGBA',(W,H),(0,0,0,int(110*min(1,p/0.1)*min(1,q/0.12)))); b.alpha_composite(dim)
        if kind=='big':
            s,col,size=pl
            L,_=text_layer(s,UNB(size,900),(255,255,255,255),stroke=0); L=gold_fill(L,t,phase=0.2)
            sc=lerp(0.72,1.0,back(p/0.25))*(1+0.04*p)
            if L.width*sc>1040: sc=1040/L.width
            L=scaled(L,sc); al=min(1,p/0.06)*min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.43-L.height/2)))
        elif kind=='stamp':
            s,col,size=pl; stamp_show(b,t,t0,t1-0.01,s,int(H*0.43),col,size,rot=-8)
        elif kind=='count':
            num,lab=pl; n=min(250,int(1+249*eout(p/0.55)))
            L,_=text_layer(str(n),UNB(330,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.1)
            sc=lerp(0.8,1.0,back(p/0.25)); L=scaled(L,sc)
            al=min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.40-L.height/2)))
            if p>0.3:
                q2=eout((p-0.3)/0.2)*al; L2,_=text_layer(lab.upper(),UNB(92,800),(255,255,255,255),stroke=8,sfill=(10,8,6))
                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+170+30*(1-q2))))
        return

# ---------- story graphics ----------
@functools.lru_cache(None)
def tag_img(kor,rus):
    """in-game nickname tag: Korean nick (white, outlined) + translation under it"""
    L1,_=text_layer(kor,KOR(84),(255,255,255,255),stroke=6,sfill=(8,8,8),pad=24)
    L2,_=text_layer(rus,OSW(60,600),GOLD2+(255,),stroke=5,sfill=(8,8,8),pad=20)
    wd=max(L1.width,L2.width)+60; hh=L1.height+L2.height-10
    P=Image.new('RGBA',(wd,hh+20),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((10,14,wd-10,hh+6),radius=26,fill=(6,10,18,150),outline=(120,170,255,140),width=3)
    P.alpha_composite(L1,(int(wd/2-L1.width/2),0)); P.alpha_composite(L2,(int(wd/2-L2.width/2),L1.height-16))
    return P
def tag_show(b,t,t0,t1,kor,rus,cx,cy):
    if not (t0<=t<t1+0.15): return
    im=tag_img(kor,rus); p=(t-t0)
    s=lerp(0.6,1.0,back(p/0.25)); a=min(1,p/0.08)
    if t>t1: a*=1-(t-t1)/0.15
    fl=math.sin(t*2.4)*6
    L=scaled(im,s); b.alpha_composite(fade_in(L,a),(int(cx-L.width/2),int(cy-L.height/2+fl)))

def loot_panel(b,t,t0,t1):
    if not (t0<=t<t1+0.15): return
    rows=[(w(57)-0.05,'2','свитка заточки'),(w(61)-0.05,'13','свитков воскрешения'),(w(65)-0.05,'1','ожерелье')]
    a0=min(1,(t-t0)/0.15)*((1-(t-t1)/0.15) if t>t1 else 1)
    x0,y0,pw=100,548,880; ph=110+len(rows)*118
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=(12,9,7,int(215*a0)),outline=GOLD+(int(220*a0),),width=3)
    d.text((W/2,y0+30),'РЕЙДУ ОСТАЛОСЬ:',font=OSW(46,650),fill=GOLD2+(int(255*a0),),anchor='ma')
    b.alpha_composite(P)
    for k,(tk,num,name) in enumerate(rows):
        if t<tk: continue
        p=eout((t-tk)/0.18); y=y0+104+k*118
        R=Image.new('RGBA',(pw-60,104),(0,0,0,0)); dr=ImageDraw.Draw(R)
        dr.rounded_rectangle((0,0,pw-61,100),radius=18,fill=(36,28,20,230),outline=(110,90,64,255),width=2)
        L,_=text_layer(num,UNB(66,900),(255,255,255,255),pad=10,shadow=False); L=gold_fill(L,t,phase=k*0.3)
        R.alpha_composite(L,(int(78-L.width/2),int(50-L.height/2)))
        dr.text((160,50),name,font=OSW(56,600),fill=CREAM+(255,),anchor='lm')
        R=fade_in(R,p*a0); b.alpha_composite(R,(int(x0+30+lerp(70,0,p)),int(y)))

def fmt_sp(v): return f'{v:,}'.replace(',',' ')
def money(b,t,t0,tsw,t1):
    """4 000 000 000 adena counts up, then flips to $11 000"""
    if not (t0<=t<t1+0.15): return
    a=min(1,(t-t0)/0.1)*((1-(t-t1)/0.15) if t>t1 else 1)
    dim=Image.new('RGBA',(W,WH),(0,0,0,int(90*a))); b.alpha_composite(dim,(0,WY))
    cy=WY+WH/2-30
    if t<tsw:
        v=int(4_000_000_000*eout((t-t0)/0.75)); v=v//1000*1000 if v<4_000_000_000 else v
        L,_=text_layer(fmt_sp(v),UNB(104,900),(255,255,255,255),stroke=0); L=gold_fill(L,t,phase=0.3)
        lab='АДЕНЫ'; sc=min(1,1000/L.width); dy=0
    else:
        p=t-tsw
        L,_=text_layer('$11 000',UNB(170,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.1,c1=(120,200,110),c2=(210,255,190))
        sc=lerp(1.4,1.0,eout(p/0.14)); lab='ЖИВЫМИ ДЕНЬГАМИ'; dy=0
    L=scaled(L,sc); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(cy-L.height/2+dy)))
    L2,_=text_layer(lab,OSW(60,650),CREAM+(255,),stroke=4,sfill=(8,6,4))
    b.alpha_composite(fade_in(L2,a),(int(W/2-L2.width/2),int(cy+L.height/2-30)))

def fine(b,t,t0,t1):
    """court: 2 000 000 вон"""
    if not (t0<=t<t1+0.15): return
    p=t-t0; a=min(1,p/0.1)*((1-(t-t1)/0.15) if t>t1 else 1)
    v=int(2_000_000*eout(p/0.5)); v=v//1000*1000 if v<2_000_000 else v
    L,_=text_layer(fmt_sp(v)+' ₩',UNB(120,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.2)
    L=scaled(L,min(1,1000/L.width)); y=780
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))
    L2,_=text_layer('ШТРАФ ВОРУ',OSW(60,650),CREAM+(255,),stroke=4,sfill=(8,6,4))
    b.alpha_composite(fade_in(L2,a),(int(W/2-L2.width/2),int(y+L.height/2-30)))

def story_graphics(b,t):
    slap(b,note_img(('Корея','конец 2005'),520,41,sizes=(84,64)),540,330,t,w(16)-0.04,c(19)-0.12,rot=-3)
    slap(b,note_img(('сервер Эйрин',),560,43,sizes=(80,)),540,330,t,w(19)-0.04,c(21)-0.12,rot=3)
    tag_show(b,t,w(34)-0.04,c(41)-0.06,'R부자','«R-богач»',540,620)
    tag_show(b,t,w(37)-0.04,c(41)-0.06,'너나랑살래','«Будешь жить со мной?»',540,1000)
    if w(52)-0.05<=t<c(55):
        draw_stroke(b,circle_pts(540,WY+WH/2+20,400,210,seed=5),(t-(w(52)-0.05))/0.45,RED,9,t)
    loot_panel(b,t,w(55)-0.05,c(67)-0.05)
    money(b,t,w(69)-0.05,w(72)-0.05,c(77)-0.05)
    tag_show(b,t,w(79)-0.04,c(85)-0.08,'서소리스','рейд-лидер «Сасорис»',540,330)
    slap(b,note_img(('«не вернусь в игру,','пока их не найду»'),800,47,sizes=(70,70)),540,360,t,w(88)-0.04,w(96)-0.05,rot=-2)
    stamp_show(b,t,w(104)-0.04,c(107)-0.05,'НЕ ИМУЩЕСТВО',330)
    slap(b,note_img(('адвокат —','за свой счёт'),560,51,sizes=(72,72)),540,330,t,w(110)-0.04,c(115)-0.1,rot=3)
    tag_show(b,t,w(116)-0.04,c(120)-0.08,'백의민족','клан вора',540,330)
    tag_show(b,t,w(120)-0.04,c(124)-0.08,'100년변비','«Сто лет запора»',540,330)
    slap(b,note_img(('«продал незнакомцу»',),720,53,sizes=(74,)),540,330,t,w(128)-0.04,c(131)-0.1,rot=-3)
    fine(b,t,w(140)-0.05,c(143)-0.05)
    slap(b,note_img(('= 1 серьга Антараса',),760,57,sizes=(76,)),540,330,t,w(146)-0.04,c(151)-0.1,rot=-2)
    stamp_show(b,t,w(154)-0.04,AV0-0.12,'ПРЕЦЕДЕНТ',330,col=GOLD2,size=96)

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
    im=load('av9',1)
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
    i=int(math.floor((t-AVS)*FPS+1e-6))+1; n=META.get('av9',113)
    if i>n:   # idle tail: slow ping-pong over the last 6 silent frames instead of a frozen face
        k=(i-n)//2; per=10; k%=per; i=n-(k if k<=5 else per-k)
    return load('av9',max(1,i))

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

def avatar_card(t):
    """full-screen avatar frame with the amber edge shade and the bottom caption gradient"""
    b=av_frame(t).convert('RGBA')
    b.alpha_composite(amber_edges())
    v=t-(AV0+DROP)
    if v>0:   # warm carry-over from the game grade right after the landing
        a=int(55*math.exp(-v*2.5))
        if a>2: b.alpha_composite(Image.new("RGBA",(W,H),(240,190,120,a)))
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(1000,H,8): d.rectangle((0,y,W,y+8),fill=(0,0,0,int(150*((y-1000)/(H-1000))**1.5)))
    b.alpha_composite(sh); return b

def drop_frame(t,under):
    """avatar card falling onto the last game frame (under), then bounce + shake"""
    dy,dx,s=drop_pose(t); card=avatar_card(t)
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

def end_frame(t):
    if t<SHR:   # avatar full screen (lands at AV0+DROP)
        if t<AV0+0.9: return None   # drop/bounce is composed in frame() over the game frame
        return avatar_card(t)
    q=eout((t-SHR)/0.5)
    b=end_bg().copy(); particles(b,t)
    # logos row
    la=ease((t-SHR-0.1)/0.35)
    if la>0:
        l2=l2_mark(440); mt=meta_logo(330); y=310
        b.alpha_composite(fade_in(l2,la),(int(290-l2.width/2),int(y-l2.height/2+lerp(-30,0,la))))
        b.alpha_composite(fade_in(mt,la),(int(805-mt.width/2),int(y-mt.height/2+lerp(-30,0,la))))
        L=Image.new('RGBA',(5,130),GOLD+(int(170*la),)); b.alpha_composite(L,(560,y-65))
    # full frame fading out while the circle forms
    if q<1:
        fa=1-ease((t-SHR)/0.22)
        if fa>0: b.alpha_composite(fade_in(avatar_card(t),fa))
    d_=int(lerp(1100,430,q)); cx=540; cy=lerp(660,710,q)
    avatar_circle(b,t,cx,cy,d_,(540,lerp(660,650,q)),lerp(1100,760,q),ring_a=q)
    # name + link pill
    tn=SHR+0.25
    if t>=tn:
        p=eout((t-tn)/0.3); L=name_img(); b.alpha_composite(fade_in(L,p),(int(W/2-L.width/2),int(1005-L.height/2+lerp(30,0,p))))
    tl=SHR+0.35
    if t>=tl:
        p=back((t-tl)/0.3); lit=t>=TCLK
        P=link_img(lit); s=lerp(0.7,1.0,p)*(0.95 if TCLK<=t<TCLK+0.1 else 1.0)
        P=scaled(P,s); a=min(1,(t-tl)/0.15)
        b.alpha_composite(fade_in(P,a),(int(W/2-P.width/2),int(1135-P.height/2)))
        # cursor travels in and clicks
        lx,ly=W/2+150,1150
        tc=SHR+0.45
        if t>=tc:
            q2=eout((t-tc)/(TCLK-tc)); cx_=lerp(960,lx,q2); cy_=lerp(1520,ly,q2)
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
    if t>=SHR+0.6:
        dsc=disclaimer(); b.alpha_composite(fade_in(dsc,min(1,(t-SHR-0.6)/0.3)),(W//2-dsc.width//2,1430))
    return b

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
    draw_captions(b,t)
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
