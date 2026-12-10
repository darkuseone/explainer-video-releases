# l2m10 renderer: «20 000 часов и иск к NCsoft» (Smallwood v. NCsoft, Hawaii 2009-2011). 1080x1920, 25 fps.
# Engine, captions and the whole end card (avatar circle drop, link click) are taken unchanged from l2m09/b/r.py;
# End card v5 (l2m10 v2): new CTA «…и мы получим бонусы вдвоём» (v/cta3.wav, words_cta3.json), new calm HeyGen avatar (shots/av10),
# layout A: logos -> avatar circle -> link pill (clicked) -> Markus's own phone capture of mobile Lineage 2 (shots/phone, phone_prep.py)
# -> «МОБИЛЬНАЯ LINEAGE 2» + iOS / Android. No name, no disclaimer, no captions on the end card.
# Story graphics: hours counter, account cards + BAN stamps, court order quotes, NCsoft mail, 8 counts struck by the ruling.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>
import math, random, json, sys, os, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

W,H,FPS=1080,1920,25
B=os.path.dirname(os.path.abspath(__file__))+'/'
FD=os.path.abspath(B+'../../../fonts')+'/'
KO='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'      # Hangul (system font)
SHD=[B+'shots/',os.path.abspath(B+'../../l2m09/b/shots')+'/',os.path.abspath(B+'../../l2m07/b/shots')+'/',os.path.abspath(B+'../../l2m08/b/shots')+'/']
A7=os.path.abspath(B+'../../l2m07/b/assets')+'/'
CREAM=(246,234,210); GOLD=(232,184,96); GOLD2=(255,226,150); INK=(38,26,18); RED=(200,34,34); PAPER=(236,226,206)
YEL=(255,211,77)
OFF=0.10                      # story voice starts here
WY,WH=470,608                 # 16:9 window
CAPY=1232                     # caption centre (social UI starts ~1500)

WD=json.load(open(B+'../v/words_chk.json'))
WC=json.load(open(B+'../v/words_cta3.json'))           # v2 CTA: «А поиграть в мобильную линейку можно по ссылке в шапке профиля, и мы получим бонусы вдвоём»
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
SC=[
 # hook: "20 000 часов в Lineage 2. А потом он подал на NCsoft в суд — за то, что игра слишком затягивает."
 (0.0, c(4),'anth_v','vert',V(src=2.0,z0=1.14,z1=1.0)),
 (c(4), c(6),'raid2','win',V(src=0.4,z0=1.05,z1=1.15,tr=('flash',0.1))),
 (c(6), c(9),'val_h','win',V(src=7.5,z0=1.05,z1=1.15)),
 (c(9), c(14),'hg_court','win',V(src=0.0,speed=0.6,z0=1.0,z1=1.08,cy=0.2,tr=('flash',0.12))),
 (c(14), c(17),'last_v','win',V(src=0.5,z0=1.05,z1=1.15)),
 (c(17), c(20),'zak_h2','win',V(src=0.3,z0=1.05,z1=1.15)),
 # "Гавайи. Крейг Смолвуд, 51 год, ветеран. С 2004 он живёт в Lineage 2. Три аккаунта. Пять лет."
 (c(20), c(23),'town','win',V(src=2.0,z0=1.0,z1=1.1,tr=('dissolve',0.2))),
 (c(23), c(26),'field','win',V(src=3.0,z0=1.05,z1=1.15)),
 (c(26), c(29),'castle','win',V(src=0.5,z0=1.05,z1=1.15)),
 (c(29), c(33),'dw_fs','win',V(src=1.0,z0=1.05,z1=1.15)),
 (c(33), c(35),'sum_uni','vert',V(src=1.0,z0=1.1,z1=1.18,cy=0.4,dark=0.3)),
 (c(35), c(37),'arch_oly','win',V(src=0.5,z0=1.05,z1=1.15)),
 # "20 000 часов — это по 11 часов в день. Без выходных."
 (c(37), c(40),'mage_necro','vert',V(src=1.0,z0=1.1,z1=1.16,cy=0.4,dark=0.45)),
 (c(40), c(46),'raid2','win',V(src=12.0,z0=1.05,z1=1.15,dark=0.35)),
 (c(46), c(48),'dag_dark','vert',V(src=0.5,z0=1.15,z1=1.22,cy=0.4,dark=0.35)),
 # "Сентябрь 2009. Он заходит в игру — а все три аккаунта в бане. Без предупреждения."
 (c(48), c(50),'throne','win',V(src=0.3,z0=1.0,z1=1.08,desat=0.2,tr=('dissolve',0.2))),
 (c(50), c(54),'hg_chair','vert',V(src=0.0,z0=1.0,z1=1.06)),
 (c(54), c(62),'prison_h','win',V(src=1.0,z0=1.05,z1=1.12,dark=0.25,tr=('flashred',0.2))),
 # "NCsoft пишет: торговал за реальные деньги. Он клянётся, что нет."
 (c(62), c(68),'walls','win',V(src=0.5,z0=1.05,z1=1.12,dark=0.4)),
 (c(68), c(72),'pvp_h','win',V(src=8.0,z0=1.05,z1=1.15)),
 # "И уверен: старичков банят, чтобы все ушли в новую игру — Aion."
 (c(72), c(76),'raid2','win',V(src=40.0,z0=1.05,z1=1.15)),
 (c(76), c(83),'zak_h','win',V(src=3.0,z0=1.05,z1=1.15,dark=0.3)),
 # "Дальше хуже. Он не может встать, одеться, поговорить с семьёй. Три недели в больнице. Терапия три раза в неделю."
 (c(83), c(93),'hg_chair','vert',V(src=1.5,speed=0.8,z0=1.04,z1=1.14,desatramp=(w(83),w(85)),dark=0.15,tr=('dissolve',0.25))),
 (c(93), c(102),'lava','win',V(src=1.0,z0=1.05,z1=1.15,desat=0.6,dark=0.3)),
 # "И он идёт в суд. Сам, без адвоката."
 (c(102), c(107),'hg_court','win',V(src=0.6,speed=0.6,z0=1.04,z1=1.12,cy=0.2,tr=('flash',0.12))),
 (c(107), c(110),'lava2','win',V(src=1.0,z0=1.05,z1=1.12,desat=0.3)),
 # "Восемь пунктов: вы знали, что игра затягивает — и молчали." / "NCsoft прикрывается пользовательским соглашением."
 (c(110), c(119),'val_h','win',V(src=5.0,z0=1.05,z1=1.15,dark=0.4)),
 (c(119), c(123),'epic_h','win',V(src=3.0,z0=1.05,z1=1.15,dark=0.4)),
 # "Но в августе 2010 судья оставляет половину иска: от грубой халатности соглашение не спасает."
 (c(123), c(132),'val_h','win',V(src=0.5,z0=1.05,z1=1.15,dark=0.45,tr=('flash',0.12))),
 (c(132), c(138),'raid2','win',V(src=20.0,z0=1.05,z1=1.15,dark=0.4)),
 # "А в ноябре 2011 дело тихо закрыли. Чем всё кончилось — так и не рассказали."
 (c(138), c(146),'val_drg','win',V(src=0.3,z0=1.0,z1=1.1,desat=0.45,tr=('dissolve',0.25))),
 (c(146), c(153),'last_v','win',V(src=6.0,z0=1.05,z1=1.12,desat=0.5,dark=0.2)),
 # "20 000 часов. А сколько наиграл ты?"
 (c(153), AV0+DROP+0.05,'epic_h','win',V(src=0.5,z0=1.05,z1=1.15,gold=0.25,tr=('flash',0.15))),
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
KEY={'20','000','часов','lineage','2.','ncsoft','суд','затягивает.','гавайи.','смолвуд,','51','ветеран.','2004','три','5','11','день,',
     'выходных.','2009.','бане.','предупреждения.','реальные','деньги.','нет.','aion.','больнице.','терапия','сам,','адвоката.','восемь',
     'молчали.','соглашением,','2010-го','половину','иска:','грубой','халатности','2011-го','закрыли.','рассказали.','наиграл','ты?',
     'настоящую','мобильную','ссылке','профиля.','2'}
DISP={0:'20 000',1:None,4:'Lineage',5:'2.',11:'NCsoft',21:'Крейг',29:'живёт',31:'Lineage',34:'аккаунта.',37:'20 000',38:None,39:'часов —',
      59:'бане.',62:'NCsoft',63:'пишет:',69:'клянётся,',73:'уверен:',81:'игру —',82:'Aion.',92:'семьёй.',96:'больнице.',104:'идёт',
      107:'Сам,',111:'пунктов:',116:'затягивает —',117:'и',119:'NCsoft',131:'иска:',145:'закрыли.',147:'всё',148:'кончилось —',
      153:'20 000',154:None}
DISPC={5:'Lineage',6:'2'}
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

# hero words: (t0,t1,kind,payload) — dim + big centred text; captions hidden meanwhile
HERO=[
 (0.02, w(3)-0.06,'count',(20000,'ЧАСОВ',1.0)),
 (w(153)-0.04, w(156)-0.06,'count',(20000,'ЧАСОВ',0.8)),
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
            N,lab,dur=pl; v=int(N*eout(p/dur)); v=v//10*10 if v<N else N
            L,_=text_layer(fmt_sp(v),UNB(250,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.1)
            sc=lerp(0.8,1.0,back(p/0.25))*min(1,1040/L.width); L=scaled(L,sc)
            al=min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.40-L.height/2)))
            if p>0.3:
                q2=eout((p-0.3)/0.2)*al; L2,_=text_layer(lab.upper(),UNB(92,800),(255,255,255,255),stroke=8,sfill=(10,8,6))
                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+150+30*(1-q2))))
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
def acc_card(k,banned):
    cw,ch=270,300; P=Image.new('RGBA',(cw+40,ch+40),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((24,28,24+cw,28+ch),radius=26,fill=(0,0,0,120)); P=P.filter(ImageFilter.GaussianBlur(10)); d=ImageDraw.Draw(P)
    fill=(40,14,12,235) if banned else (18,14,10,235); out=(150,40,36,255) if banned else GOLD+(255,)
    d.rounded_rectangle((20,20,20+cw,20+ch),radius=26,fill=fill,outline=out,width=4)
    d.text((20+cw/2,62),'АККАУНТ',font=OSW(46,600),fill=((210,150,140,255) if banned else CREAM+(255,)),anchor='mm')
    L,_=text_layer(str(k),UNB(150,900),(255,255,255,255),pad=10,shadow=False)
    L=gold_fill(L,0,shimmer=False) if not banned else L.point(lambda v:v*0.55)
    P.alpha_composite(L,(int(20+cw/2-L.width/2),int(20+ch/2+30-L.height/2)))
    return P
def accounts(b,t,t0,t1,bans=()):
    a0=life(t,t0,t1)
    if a0<=0: return
    for k in range(3):
        tk=t0+k*0.09
        if t<tk: continue
        banned=len(bans)>k and t>=bans[k]
        p=eout((t-tk)/0.2); im=acc_card(k+1,banned)
        sh=0
        if banned:   # small shake on the stamp hit
            u=t-bans[k]; sh=10*math.exp(-u*18)*math.sin(u*70)
        L=fade_in(scaled(im,lerp(0.7,1.0,back((t-tk)/0.25))),p*a0)
        cx=200+k*340; cy=WY+WH/2-10
        b.alpha_composite(L,(int(cx-L.width/2+sh),int(cy-L.height/2+lerp(60,0,p))))
        if banned:
            u=t-bans[k]; im2=stamp_img('BAN',RED,64)
            s=lerp(1.9,1.0,eout(u/0.12)); L2=scaled(im2,s).rotate(-14,resample=Image.BICUBIC,expand=True)
            b.alpha_composite(fade_in(L2,min(1,u/0.05)*a0),(int(cx-L2.width/2+sh),int(cy-L2.height/2+20)))

@functools.lru_cache(None)
def paper_doc(lines,hl,src,wd=900,font=('mono',40)):
    """quote from a document on paper; hl = substring to mark (returns image + marker rect in image coords)"""
    fn=MONO(font[1],500) if font[0]=='mono' else INTB(font[1],500)
    lh=int(font[1]*1.45); hh=70+len(lines)*lh+90
    P=torn(wd,hh,77,col=(240,234,220)).copy(); d=ImageDraw.Draw(P)
    rect=None; y=50
    for ln in lines:
        if hl and hl in ln:
            x0=70+fn.getlength(ln[:ln.index(hl)]); x1=x0+fn.getlength(hl); rect=(x0-8,y-4,x1+8,y+lh-10)
        d.text((70,y),ln,font=fn,fill=(30,26,22,255)); y+=lh
    d.line((70,y+18,wd-70,y+18),fill=(120,110,95,255),width=2)
    d.text((70,y+34),src,font=INTB(30,500),fill=(110,96,80,255))
    return P,rect
def doc_show(b,t,t0,t1,lines,hl,src,cy,thl,wd=900,font=('mono',40),hlcol=(255,214,80)):
    a=life(t,t0,t1)
    if a<=0: return
    P,rect=paper_doc(lines,hl,src,wd,font); P=P.copy()
    if rect and t>thl:   # marker sweeps in
        q=eout((t-thl)/0.35); x0,y0,x1,y1=rect
        M=Image.new('RGBA',P.size,(0,0,0,0)); ImageDraw.Draw(M).rounded_rectangle((x0,y0,x0+(x1-x0)*q,y1),radius=6,fill=hlcol+(120,))
        P=Image.alpha_composite(P,M)
        # redraw text on top is not needed: multiply-like look from a translucent marker is fine
    out=Image.new('RGBA',(P.width+60,P.height+60),(0,0,0,0))
    shd=Image.new('RGBA',P.size,(0,0,0,150)); out.paste(shd,(30,42),P.getchannel('A'))
    out=out.filter(ImageFilter.GaussianBlur(12)); out.alpha_composite(P,(30,30))
    p=t-t0; s=lerp(1.12,1.0,eout(p/0.25)); L=scaled(out,s).rotate(-1.5,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(cy-L.height/2+lerp(40,0,eout(p/0.25)))))

def calc(b,t,t0,t1):
    a=life(t,t0,t1)
    if a<=0: return
    p=t-t0; cy=WY+WH/2-40
    L0,_=text_layer('20 000 ч  /  5 лет',OSW(64,600),CREAM+(255,),stroke=4,sfill=(8,6,4))
    b.alpha_composite(fade_in(L0,a),(int(W/2-L0.width/2),int(cy-200)))
    v=min(11,int(11*eout(p/0.55))+ (1 if p>0.05 else 0))
    L,_=text_layer(f'≈ {v}' if v>=11 else str(v),UNB(230,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.2)
    L=scaled(L,lerp(0.85,1.0,back(p/0.25)))
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(cy+10-L.height/2)))
    L2,_=text_layer('ЧАСОВ В ДЕНЬ',OSW(66,650),CREAM+(255,),stroke=4,sfill=(8,6,4))
    b.alpha_composite(fade_in(L2,a),(int(W/2-L2.width/2),int(cy+150)))

def week(b,t,t0,t1):
    a=life(t,t0,t1)
    if a<=0: return
    days=['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС']; cw,ch,gap=128,190,14; x0=W/2-(7*cw+6*gap)/2; cy=WY+WH/2-20
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    for k,dn in enumerate(days):
        tk=t0+0.05+k*0.075; on=t>=tk; x=x0+k*(cw+gap)
        q=eout((t-tk)/0.15) if on else 0
        fill=tuple(int(lerp(a_,b_,q)) for a_,b_ in zip((22,18,14),(120,84,30)))+(int(230*a),)
        d.rounded_rectangle((x,cy-ch/2,x+cw,cy+ch/2),radius=18,fill=fill,outline=(GOLD if on else (90,80,66))+(int(255*a),),width=3)
        d.text((x+cw/2,cy-ch/2+40),dn,font=OSW(44,600),fill=(CREAM if k<5 else (255,150,140))+(int(255*a),),anchor='mm')
        if on: d.text((x+cw/2,cy+30),'11ч',font=UNB(40,800),fill=GOLD2+(int(255*a*q),),anchor='mm')
    b.alpha_composite(P)

def mail(b,t,t0,t1,thl):
    a=life(t,t0,t1)
    if a<=0: return
    pw,ph=900,430; x0=(W-pw)//2; y0=int(WY+WH/2-ph/2-10); p=t-t0
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0+10,y0+18,x0+pw+10,y0+ph+18),radius=22,fill=(0,0,0,110))
    P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=22,fill=(246,244,240,255))
    d.rounded_rectangle((x0,y0,x0+pw,y0+86),radius=22,fill=(34,40,52,255)); d.rectangle((x0,y0+60,x0+pw,y0+86),fill=(34,40,52,255))
    # envelope icon
    ex,ey=x0+44,y0+26; d.rectangle((ex,ey,ex+50,ey+34),outline=(230,230,236,255),width=4); d.line((ex,ey,ex+25,ey+20,ex+50,ey),fill=(230,230,236,255),width=4)
    d.text((x0+120,y0+43),'NCsoft',font=INTB(44,750),fill=(255,255,255,255),anchor='lm')
    d.text((x0+pw-40,y0+43),'05.10.2009',font=INTB(36,500),fill=(190,196,210,255),anchor='rm')
    d.text((x0+50,y0+140),'Ваши аккаунты заблокированы.',font=INTB(46,700),fill=(30,30,36,255),anchor='lm')
    d.text((x0+50,y0+220),'Причина:',font=INTB(40,500),fill=(90,90,100,255),anchor='lm')
    s='real money transfers'; f=MONO(54,700); tw=f.getlength(s); ry=y0+310
    if t>thl:
        q=eout((t-thl)/0.3); d.rounded_rectangle((x0+44,ry-40,x0+44+(tw+28)*q,ry+40),radius=8,fill=(255,120,110,150))
    d.text((x0+58,ry),s,font=f,fill=(170,20,20,255),anchor='lm')
    P.putalpha(P.getchannel('A').point(lambda v:int(v*a)))
    dy=lerp(50,0,eout(p/0.25)); b.alpha_composite(P,(0,int(dy)))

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

COUNTS=[('I','Обман'),('II','Нечестная торговля'),('III','Клевета'),('IV','Халатность'),('V','Грубая халатность'),
        ('VI','Умышленный вред'),('VII','Неосторожный вред'),('VIII','Штрафные убытки')]
DISMISSED=(0,1,5,7)
def counts(b,t,t0,t1,title,tin=None,tstrike=None):
    a0=life(t,t0,t1)
    if a0<=0: return
    rh=58; x0,pw=110,860; ph=92+len(COUNTS)*(rh+8); y0=int(WY+WH/2-ph/2-8)
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=26,fill=(12,9,7,int(222*a0)),outline=GOLD+(int(220*a0),),width=3)
    d.text((W/2,y0+22),title,font=OSW(44,650),fill=GOLD2+(int(255*a0),),anchor='ma')
    for k,(rn,txt) in enumerate(COUNTS):
        tk=(tin if tin is not None else t0)+k*0.06
        if t<tk: continue
        q=eout((t-tk)/0.15)*a0; y=y0+84+k*(rh+8)
        dead=tstrike is not None and k in DISMISSED and t>=tstrike+DISMISSED.index(k)*0.08
        live=tstrike is not None and k not in DISMISSED and t>=tstrike+0.4
        col=(120,110,100) if dead else ((255,226,150) if live else CREAM)
        d.rounded_rectangle((x0+22,y,x0+pw-22,y+rh),radius=12,fill=((60,46,20) if live else (34,27,20))+(int(225*q),),outline=((200,160,80) if live else (90,74,56))+(int(255*q),),width=2)
        d.text((x0+84,y+rh/2),rn,font=OSW(38,600),fill=GOLD+(int(255*q),),anchor='mm')
        d.text((x0+140,y+rh/2),txt,font=OSW(40,550),fill=col+(int(255*q),),anchor='lm')
        if dead:
            u=eout((t-(tstrike+DISMISSED.index(k)*0.08))/0.14); tw=OSW(40,550).getlength(txt)
            d.line((x0+130,y+rh/2+3,x0+130+(tw+24)*u,y+rh/2-1),fill=(225,40,36,int(255*q)),width=6)
        if live:   # check mark
            cx,cy=x0+pw-70,y+rh/2; d.line((cx-16,cy,cx-4,cy+13,cx+18,cy-14),fill=(255,226,150,int(255*q)),width=7,joint='curve')
    b.alpha_composite(P)

def story_graphics(b,t):
    slap(b,note_img(('Гавайи, США',),560,41,sizes=(80,)),540,330,t,w(20)-0.04,c(26)-0.12,rot=-3)
    pop_show(b,t,w(21)-0.04,c(26)-0.08,profile_img(),540,700)
    slap(b,note_img(('с 2004 года',),560,43,sizes=(80,)),540,330,t,w(27)-0.04,c(33)-0.12,rot=3)
    accounts(b,t,w(33)-0.04,c(35)-0.05)
    slap(b,note_img(('2004 — 2009',),560,45,sizes=(84,)),540,330,t,w(35)-0.04,c(37)-0.12,rot=-2)
    doc_show(b,t,w(37)-0.04,c(40)-0.05,('"Plaintiff played','Lineage II from 2004-2009','for over 20,000 hours."'),'20,000 hours',
             'Решение суда США, 04.08.2010',760,w(38))
    calc(b,t,w(40)-0.04,c(46)-0.05)
    week(b,t,w(46)-0.04,c(48)-0.05)
    slap(b,note_img(('сентябрь 2009',),600,47,sizes=(80,)),540,330,t,w(48)-0.04,c(50)-0.12,rot=3)
    accounts(b,t,w(55)-0.04,c(62)-0.05,bans=(w(59)-0.05,w(59)+0.17,w(60)+0.12))
    mail(b,t,w(62)-0.04,c(68)-0.05,w(64)-0.05)
    slap(b,note_img(('«не торговал»',),600,49,sizes=(80,)),540,330,t,w(69)-0.04,c(72)-0.12,rot=-2)
    l2_to_aion(b,t,w(76)-0.04,w(82)-0.08,c(83)-0.05)
    rows_panel(b,t,w(85)-0.04,c(93)-0.05,'НЕ МОЖЕТ:',[(w(88)-0.05,None,'встать'),(w(89)-0.05,None,'одеться'),(w(90)-0.05,None,'поговорить с семьёй')],
               strike=((w(88)+0.25,0),(w(89)+0.3,1),(w(92)+0.2,2)))
    rows_panel(b,t,w(93)-0.04,c(102)-0.05,'ИЗ ИСКА:',[(w(93)-0.05,'3','недели в больнице'),(w(97)-0.05,'3×','в неделю — терапия')])
    slap(b,note_img(('сам, без адвоката',),720,51,sizes=(78,)),540,330,t,w(107)-0.04,c(110)-0.12,rot=-3)
    counts(b,t,w(110)-0.04,c(119)-0.05,'ИСК: 8 ПУНКТОВ')
    doc_show(b,t,w(119)-0.04,c(123)-0.05,('ПОЛЬЗОВАТЕЛЬСКОЕ СОГЛАШЕНИЕ','. . . . . . . . . . . . .','ответственность NCsoft','ограничена суммой оплаты','. . . . . . . . . . . . .'),
             'ответственность NCsoft','NC Interactive, User Agreement',760,w(120),font=('inter',46),hlcol=(140,190,255))
    counts(b,t,w(125)-0.04,c(132)-0.05,'РЕШЕНИЕ 04.08.2010',tin=w(125)-0.04,tstrike=w(130)-0.05)
    doc_show(b,t,w(132)-0.04,c(138)-0.05,('"a claim for gross negligence','cannot be waived or subject','any limitation of liability"'),'gross negligence',
             'Решение суда США, 04.08.2010, с. 47',760,w(133))
    slap(b,note_img(('ноябрь 2011',),560,53,sizes=(80,)),540,330,t,w(140)-0.04,c(146)-0.12,rot=2)
    stamp_show(b,t,w(145)-0.04,c(153)-0.1,'ДЕЛО ЗАКРЫТО',WY+WH/2,col=RED,size=84,rot=-6)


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
