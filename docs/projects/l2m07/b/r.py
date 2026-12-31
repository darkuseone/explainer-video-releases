# l2m07 renderer: "Армия в подштанниках" (Bartz war, first person). 1080x1920, 25 fps.
# Visual language: real L2 footage in a 16:9 window over its own blur <-> full vertical; cut-out paper notes with tape,
# hand-drawn marker doodles (boiling at 10 fps), motion infographics by meaning, kinetic captions above the social UI zone,
# full-screen hero words. End screen = l2m06 style (blurred bg, glowing profile card, click, small META logo).
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>
import math, random, json, sys, os, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

W,H,FPS=1080,1920,25
B=os.path.dirname(os.path.abspath(__file__))+'/'
FD=os.path.abspath(B+'../../../fonts')+'/'
L2SH=os.path.abspath(B+'../../l2m02/b/shots')+'/'
CREAM=(246,234,210); GOLD=(232,184,96); GOLD2=(255,226,150); INK=(38,26,18); RED=(196,36,36); BG=(13,10,8); PAPER=(236,226,206)
OFF=0.35                      # story voice starts here
AV0=49.75                     # avatar clip start
NB0=53.45                     # narrator "и мы получим бонусы вдвоём"
TOT=56.0
WY,WH=470,608                 # 16:9 window
CAPY=1232                     # caption centre (social UI starts ~1500)

WD=json.load(open(B+'../v/words.json'))
def w(i): return WD[i][0]+OFF
def we(i): return WD[i][1]+OFF
META=json.load(open(B+'shots/meta.json'))

# ---------- fonts ----------
@functools.lru_cache(None)
def F(name,size,wt=None):
    f=ImageFont.truetype(FD+name,size)
    if wt:
        try: f.set_variation_by_axes([wt])
        except Exception: pass
    return f
OSW=lambda s,wt=600: F('Oswald-Variable.ttf',s,wt)
CAV=lambda s,wt=700: F('Caveat-Variable.ttf',s,wt)
UNB=lambda s,wt=800: F('Unbounded-Variable.ttf',s,wt)
INTER=lambda s: F('Inter-VariableFont_opsz,wght.ttf',s)

def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**3
def back(x):
    x=min(1,max(0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
def boil(t): return int(t*10)          # 10 fps hand-drawn jitter seed

# ---------- footage ----------
def fpath(shot,i):
    d=B+'shots/'+shot if os.path.isdir(B+'shots/'+shot) else L2SH+shot
    n=META.get(shot) or len([x for x in os.listdir(d) if x.endswith('.jpg')])
    i=max(1,min(n,i)); return f'{d}/f{i:04d}.jpg'
@functools.lru_cache(maxsize=24)
def load(shot,i): return Image.open(fpath(shot,i)).convert('RGB')

def grade(im,red=0.0,desat=0.0,dark=0.0,gold=0.0):
    a=np.asarray(im).astype(np.float32)
    g=a.mean(2,keepdims=True)
    sat=0.9-desat
    a=g+(a-g)*sat
    a[...,0]*=1.04; a[...,2]*=0.93
    if red>0:
        r=a.copy(); r[...,0]=r[...,0]*1.2+18; r[...,1]*=0.72; r[...,2]*=0.7; a=a*(1-red)+r*red
    if gold>0:
        gg=a.copy(); gg[...,0]=gg[...,0]*1.12+20; gg[...,1]=gg[...,1]*1.04+10; gg[...,2]*=0.8; a=a*(1-gold)+gg*gold
    a*=(1-dark)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def cover(im,w,h,z=1.0,cx=0.5,cy=0.5):
    s=max(w/im.width,h/im.height)*z
    nw,nh=max(w,int(im.width*s+0.5)),max(h,int(im.height*s+0.5))
    im2=im.resize((nw,nh),Image.BICUBIC)
    x=int((nw-w)*cx); y=int((nh-h)*cy); return im2.crop((x,y,x+w,y+h))

def blurbg(im,dark=0.5):
    sm=cover(im,W//6,H//6,z=1.25).filter(ImageFilter.GaussianBlur(5))
    sm=ImageEnhance.Brightness(sm).enhance(1-dark)
    return sm.resize((W,H),Image.BICUBIC)

# scene list: (t0,t1,shot,mode,opts). mode: win | vert. opts: src (start s in shot), red,desat,dark,gold, z0,z1 (zoom), cx,cy, wy (window y)
SC=[
 (0.0,  w(11)-0.14, 'giran','win',dict(src=1.0,z0=1.06,z1=1.14)),
 (w(11)-0.14, w(15)-0.11,'castle','win',dict(z0=1.04,z1=1.12)),
 (w(15)-0.11, w(21)-0.1,'dk','win',dict(red=0.35,z0=1.05,z1=1.18,cy=0.55)),
 (w(21)-0.1, w(32)-0.15,'lava','win',dict(red=0.25,z0=1.08,z1=1.0)),
 (w(32)-0.15, w(45)-0.12,'town','win',dict(z0=1.02,z1=1.12)),
 (w(45)-0.12, w(59)-0.13,'field','win',dict(dark=0.2,z0=1.0,z1=1.1)),
 (w(59)-0.13, w(64)-0.08,'r_marble','vert',dict(expand=0.35,z0=1.0,z1=1.08)),
 (w(64)-0.08, w(78)-0.1,'charsel','vert',dict(z0=1.34,z1=1.42,cx=1.0,cy=0.4)),
 (w(78)-0.1, w(87)-0.06,'lava2','win',dict(red=0.4,z0=1.04,z1=1.14)),
 (w(87)-0.06, w(92)-0.1,'walls','vert',dict(z0=1.0,z1=1.15)),
 (w(92)-0.1, w(94)-0.06,'throne','win',dict(gold=0.35,z0=1.05,z1=1.15)),
 (w(94)-0.06, w(101)-0.08,'walls','win',dict(src=2.4,desatramp=(w(94),w(96)),z0=1.0,z1=1.06)),
 (w(101)-0.08, w(103)-0.12,'dk','win',dict(src=5.0,red=0.6,z0=1.15,z1=1.3,cy=0.5)),
 (w(103)-0.12, w(108)-0.1,'r_meta','vert',dict(z0=1.0,z1=1.06)),
 (w(108)-0.1, AV0-0.3,'r_purple','win',dict(z0=1.0,z1=1.08)),
]
# transitions at scene boundaries: (kind, duration)
TR={1:('tear',0.32),2:('flashred',0.25),3:('cut',0),4:('tear',0.32),5:('dissolve',0.4),6:('cut',0),7:('tear',0.32),8:('flashred',0.25),
    9:('flash',0.3),10:('cut',0),11:('cut',0),12:('flashred',0.25),13:('tear',0.32),14:('dissolve',0.3)}

def scene_frame(k,t):
    t0,t1,shot,mode,o=SC[k]
    rel=t-t0; src=o.get('src',0.0)
    i=int(math.floor((src+max(0,rel))*FPS+1e-6))+1
    im=load(shot,i)
    p=ease((t-t0)/max(0.01,t1-t0)); z=lerp(o.get('z0',1.0),o.get('z1',1.0),p)
    desat=o.get('desat',0.0)
    if 'desatramp' in o:
        a,b=o['desatramp']; desat=max(desat,0.85*ease((t-a)/(b-a)))
    red=o.get('red',0.0)
    if k==0: red=max(red,0.6*ease((t-w(10))/0.3)); desat=max(desat,0.5*ease((t-w(10))/0.3))
    if k==4: red=max(red,0.55*math.exp(-max(0,t-w(41))*2.5)*(t>=w(41)))
    g=grade(im,red=red,desat=desat,dark=o.get('dark',0.0),gold=o.get('gold',0.0))
    if mode=='vert':
        exp=o.get('expand',0)
        if exp and rel<exp:
            hh=int(lerp(WH,H,eout(rel/exp))); y=int(lerp(WY,0,eout(rel/exp)))
            base=blurbg(g).convert('RGBA'); win=cover(g,W,hh,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5))
            base.paste(win,(0,y)); return base
        return cover(g,W,H,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5)).convert('RGBA')
    base=blurbg(g,dark=0.55).convert('RGBA')
    win=cover(g,W,WH,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5))
    base.paste(win,(0,WY))
    sh=Image.new('RGBA',(W,60),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(60): d.line((0,y,W,y),fill=(0,0,0,int(110*(1-y/60)**2)))
    base.alpha_composite(sh,(0,WY+WH)); base.alpha_composite(sh.transpose(Image.FLIP_TOP_BOTTOM),(0,WY-60))
    return base

def torn_mask(p,seed=7,vertical=False):
    rng=np.random.default_rng(seed); ys=np.arange(H)
    j=np.cumsum(rng.normal(0,2.2,H)); j=(j-j.mean())*1.0+np.sin(ys/37.0)*9
    edge=(p*(W+160)-80)+j
    xs=np.arange(W)[None,:]
    m=(xs<edge[:,None]).astype(np.uint8)*255
    strip=((xs>=edge[:,None]-16)&(xs<edge[:,None])).astype(np.uint8)*255
    return Image.fromarray(m),Image.fromarray(strip)

def base_frame(t):
    if t>=AV0-0.3: return None
    k=max(i for i,s in enumerate(SC) if s[0]<=t+1e-9)
    cur=scene_frame(k,t)
    tr=TR.get(k)
    if tr and tr[0]!='cut':
        kind,d=tr; p=(t-SC[k][0])/d
        if p<1:
            if kind=='tear':
                prev=scene_frame(k-1,t); m,strip=torn_mask(eout(p),seed=k)
                prev.paste(cur,(0,0),m); pap=Image.new('RGBA',(W,H),PAPER+(255,)); prev.paste(pap,(0,0),strip); cur=prev
            elif kind=='dissolve':
                prev=scene_frame(k-1,t); cur=Image.blend(prev,cur,ease(p))
            elif kind in('flash','flashred'):
                col=(255,236,190) if kind=='flash' else (255,120,90)
                a=(1-p)**1.6*(0.85 if kind=='flash' else 0.55)
                fl=Image.new('RGBA',(W,H),col+(int(255*a),)); cur.alpha_composite(fl)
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
def note_img(lines,w_,seed,col=PAPER,sizes=None,inks=None,font='cav',tape=True,strike=False):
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

def slap(b,img,cx,cy,t,tin,tout=None,rot=-3,fade=0.18):
    """paper note slapped on: overshoot scale + rotation settle; exits with a quick lift + fade"""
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
def arrow_pts(x0,y0,x1,y1,bend=40,seed=4):
    rng=random.Random(seed); pts=[]
    for i in range(30):
        u=i/29; pts.append((x0+(x1-x0)*u+math.sin(u*math.pi)*bend,y0+(y1-y0)*u+rng.uniform(-1.5,1.5)))
    return pts
def draw_arrow(b,x0,y0,x1,y1,prog,col,t,wd=8,bend=40,seed=4):
    pts=arrow_pts(x0,y0,x1,y1,bend,seed); draw_stroke(b,pts,min(1,prog*1.25),col,wd,t)
    if prog>0.8:
        a=math.atan2(y1-pts[-4][1],x1-pts[-4][0]); hp=min(1,(prog-0.8)/0.2)
        for da in (2.55,-2.55):
            draw_stroke(b,[(x1,y1),(x1+44*hp*math.cos(a+da),y1+44*hp*math.sin(a+da))],1,col,wd,t)
def scribble_x(b,cx,cy,r,prog,col,t,wd=10):
    draw_stroke(b,[(cx-r,cy-r*0.8),(cx+r,cy+r*0.8)],min(1,prog*2),col,wd,t)
    draw_stroke(b,[(cx+r,cy-r*0.8),(cx-r,cy+r*0.8)],max(0,prog*2-1),col,wd,t)

# ---------- text helpers ----------
def text_layer(s,font,fill,stroke=0,sfill=(0,0,0),shadow=True,pad=40):
    bb=font.getbbox(s,stroke_width=stroke); w_=bb[2]-bb[0]+pad*2; h_=bb[3]-bb[1]+pad*2
    L=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(L)
    if shadow:
        d.text((pad-bb[0],pad-bb[1]+6),s,font=font,fill=(0,0,0,200),stroke_width=stroke+8,stroke_fill=(0,0,0,200))
        L=L.filter(ImageFilter.GaussianBlur(9)); d=ImageDraw.Draw(L)
    d.text((pad-bb[0],pad-bb[1]),s,font=font,fill=fill,stroke_width=stroke,stroke_fill=sfill)
    return L,(pad-bb[0],pad-bb[1])

def gold_fill(L,t,phase=0.0,c1=GOLD,c2=GOLD2,shimmer=True):
    """recolour opaque text pixels with a vertical gold gradient + a moving diagonal shine band"""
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

# ---------- captions ----------
KEY={'викторине','бот','барц','корея','дикей','драконьи','рыцари','налог','red','revolution','геран','гиран','сила','нуля','подштанники','подштанниках',
     'пачками','отхилиться','аден','замок','добычи','вернулись','линейка','телефоне','бонусы','ссылка','профиля','мобильную','линейку','вдвоём','армия','2004','двадцать'}
FIX={'Дикей':'DK','Дикей,':'DK,','Геран':'Гиран','2004.':'2004.','Двадцать':'Двадцать'}
def build_groups():
    words=[(w0+OFF,w1+OFF,s) for w0,w1,s,_ in WD]
    av=json.load(open(B+'../v/words_av.json'))
    words+= [(a+AV0,b+AV0,s) for a,b,s,_ in av if a<3.45]
    nb=json.load(open(B+'../v/words_cta.json'))
    words+= [(a+NB0,b+NB0,s) for a,b,s,_ in nb]
    G=[];cur=[]
    for i,(a,b,s) in enumerate(words):
        s=FIX.get(s,s).replace(' -за','-за')
        if s.startswith('-') and cur: cur[-1]=(cur[-1][0],b,cur[-1][2]+s); continue
        cur.append((a,b,s))
        txt=' '.join(x[2] for x in cur)
        nxt=words[i+1] if i+1<len(words) else None
        brk= s[-1] in '.,?!…:' or len(cur)>=3 or len(txt)>14 or (nxt and nxt[0]-b>0.35) or not nxt
        if brk: G.append(cur); cur=[]
    out=[]
    for j,g in enumerate(G):
        t0=g[0][0]-0.04; t1=(G[j+1][0][0]-0.04) if j+1<len(G) else g[-1][1]+0.5
        t1=min(t1,g[-1][1]+0.7)
        out.append((t0,t1,g))
    return out
GROUPS=build_groups()

# hero words: (t0,t1,kind,payload)
HERO=[
 (w(10),w(10)+0.75,'big',('БОТ',RED,330)),
 (w(11),w(11)+1.25,'big',('2004',None,300)),
 (w(18),w(18)+0.7,'stamp',('DK',RED,360)),
 (w(58),w(58)+0.85,'big',('СИЛА',None,300)),
 (w(75),w(78)-0.12,'ransom',('АРМИЯ','В ПОДШТАННИКАХ')),
 (w(91),w(91)+0.95,'big',('АДЕН',None,330)),
 (w(102),w(102)+0.95,'big',('ВЕРНУЛИСЬ',RED,170)),
]
def hero_active(t): return any(a<=t<b for a,b,_,_ in HERO)

def draw_captions(b,t):
    if hero_active(t): return
    for t0,t1,g in GROUPS:
        if not (t0<=t<t1): continue
        out_p=(t-(t1-0.12))/0.12 if t>t1-0.12 else 0
        parts=[]
        for a,b_,s in g:
            if t<a-0.04: continue
            k=s.lower().strip('.,?!…:«»—')
            key=k in KEY or s in('DK','DK,')
            f=UNB(84,800) if key else OSW(98,620)
            parts.append((s.upper(),f,key,a))
        if not parts: return
        sp=46; ws=[p[1].getlength(p[0]) for p in parts]; tw=sum(ws)+sp*(len(parts)-1)
        sc=min(1.0,980/tw) if tw>0 else 1
        x=W/2-tw*sc/2
        for (s,f,key,a),ww in zip(parts,ws):
            age=t-a; pp=eout(age/0.16); s_=sc*lerp(1.22,1.0,pp)
            L,(ox,oy)=text_layer(s,f,(255,255,255,255) if key else CREAM+(255,),stroke=0)
            if key: L=gold_fill(L,t,phase=a)
            if abs(s_-1)>0.01: L=L.resize((int(L.width*s_),int(L.height*s_)),Image.BILINEAR)
            al=min(1,age/0.1)*(1-ease(out_p))
            if al<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*al)))
            cx=x+ww*sc/2; dy=lerp(18,0,pp)
            b.alpha_composite(L,(int(cx-L.width/2),int(CAPY-L.height/2+dy)))
            x+=(ww+sp)*sc
        return

def draw_hero(b,t):
    for t0,t1,kind,pl in HERO:
        if not (t0<=t<t1): continue
        p=(t-t0); q=(t1-t)
        dim=Image.new('RGBA',(W,H),(0,0,0,int(120*min(1,p/0.12)*min(1,q/0.15)))); b.alpha_composite(dim)
        if kind in('big','stamp'):
            s,col,size=pl; f=UNB(size,900)
            L,_=text_layer(s,f,(255,255,255,255) if col is None else col+(255,),stroke=0 if col is None else 6,sfill=(255,230,220) if col else (0,0,0))
            if col is None: L=gold_fill(L,t,phase=0.2)
            if kind=='stamp':
                sc=lerp(1.9,1.0,eout(p/0.12)); rot=-8
            else:
                sc=lerp(0.72,1.0,back(p/0.28))*(1+0.04*p); rot=0
            sc*=lerp(1.0,1.08,ease(1-q/0.15)) if q<0.15 else 1
            if L.width*sc>1020: sc=1020/L.width
            L=L.resize((int(L.width*sc),int(L.height*sc)),Image.BICUBIC)
            if rot: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
            al=min(1,p/0.08)*min(1,q/0.15)
            if al<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*al)))
            b.alpha_composite(L,(int(W/2-L.width/2),int(H*0.43-L.height/2)))
        elif kind=='ransom':
            l1,l2=pl; rng=random.Random(5)
            for li,(line,y0,size,tin) in enumerate(((l1,700,150,t0),(l2,900,118,w(77)))):
                if t<tin: continue
                xs=[];tot=0
                for ch in line:
                    f=UNB(size,900) if ch!=' ' else None; ww=(f.getlength(ch)+34) if f else 40; xs.append(ww); tot+=ww
                sc=min(1,1040/tot); x=W/2-tot*sc/2
                for ci,ch in enumerate(line):
                    ww=xs[ci]*sc; tin_c=tin+ci*0.035
                    if ch==' ' or t<tin_c: x+=ww; continue
                    seed=li*40+ci; rr=random.Random(seed)
                    col=[PAPER,(250,244,232),(30,24,20),(178,34,34),(232,184,96)][rr.randrange(5)]
                    ink=INK if col!=(30,24,20) and col!=(178,34,34) else CREAM
                    fnt=UNB(int(size*sc*rr.uniform(0.86,1.08)),900)
                    bw=int(ww-6); bh=int(size*sc*1.25)
                    pc=torn(bw,bh,seed+300,col).copy(); d=ImageDraw.Draw(pc)
                    d.text((bw/2,bh/2),ch,font=fnt,fill=ink+(255,),anchor='mm')
                    pp=eout((t-tin_c)/0.12); s_=lerp(1.6,1,pp)
                    im=pc.resize((max(1,int(bw*s_)),max(1,int(bh*s_))),Image.BILINEAR).rotate(rr.uniform(-9,9),expand=True,resample=Image.BICUBIC)
                    shd=Image.new('RGBA',im.size,(0,0,0,0)); shd.paste(Image.new('RGBA',im.size,(0,0,0,130)),(0,0),im.getchannel('A'))
                    b.alpha_composite(shd.filter(ImageFilter.GaussianBlur(6)),(int(x+ww/2-im.width/2+5),int(y0-im.height/2+9+rr.uniform(-14,14))))
                    b.alpha_composite(im,(int(x+ww/2-im.width/2),int(y0-im.height/2+rr.uniform(-14,14))))
                    x+=ww
        return

# ---------- story graphics by meaning ----------
def chatlog(b,t):
    lines=[(OFF+0.3,'[DK]Страж:',(255,110,90),'сколько будет 17 × 23?'),(OFF+1.55,'[DK]Страж:',(255,110,90),'5 секунд.'),
           (w(7),'Я:',(150,210,255),'эм...'),(w(9)-0.1,'[DK]Страж:',(255,110,90),'бот. умри.')]
    tout=SC[0][1]
    if t>tout+0.1: return
    vis=[l for l in lines if t>=l[0]]
    if not vis: return
    f=INTER(38); h_=len(vis)*60+44; wd=940
    p=Image.new('RGBA',(wd,h_),(10,8,14,222)); d=ImageDraw.Draw(p); y=22
    for i,(t0,nick,col,msg) in enumerate(vis):
        n=len(msg); k=min(n,int((t-t0)/0.035)+1)
        d.text((26,y),nick,font=f,fill=col+(255,)); d.text((26+f.getlength(nick)+12,y),msg[:k],font=f,fill=(236,230,220,255)); y+=60
    m=torn(wd,h_,5).getchannel('A'); p.putalpha(ImageChops.multiply(p.getchannel('A'),m))
    p=p.rotate(-1.5,expand=True,resample=Image.BICUBIC)
    a=1-ease((t-tout)/0.1) if t>tout else 1
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    b.alpha_composite(p,(int(W/2-p.width/2),250))

def taxbar(b,t,t_in,t_out,v0,v1,ta,tb,up=True,x0=742,y0=232):
    """hand-drawn bar chart on a paper scrap: bar height animates v0->v1 between ta..tb"""
    if t<t_in or t>t_out+0.15: return
    pw,ph=280,260; card=torn(pw,ph,77,(240,232,214)).copy(); d=ImageDraw.Draw(card)
    d.text((pw/2,34),'налог',font=CAV(56),fill=INK+(255,),anchor='mm')
    v=lerp(v0,v1,ease((t-ta)/(tb-ta))); bh=int(150*v)
    rng=random.Random(boil(t))
    d.line((40,236,pw-40,236+rng.uniform(-2,2)),fill=INK+(255,),width=5)
    col=RED if up else (40,120,60)
    d.rectangle((pw/2-46+rng.uniform(-2,2),236-bh,pw/2+46+rng.uniform(-2,2),234),fill=col+(225,),outline=INK+(255,),width=4)
    im=card.rotate(4,expand=True,resample=Image.BICUBIC)
    a=min(1,(t-t_in)/0.12)*(1-ease((t-t_out)/0.15) if t>t_out else 1)
    if a<1: im.putalpha(im.getchannel('A').point(lambda vv:int(vv*a)))
    b.alpha_composite(im,(x0,y0))
    if t>ta:
        pr=(t-ta)/0.45
        if up: draw_arrow(b,x0+250,y0+250,x0+262,y0+40,pr,RED,t,wd=8,bend=-18,seed=9)
        else: draw_arrow(b,x0+250,y0+40,x0+262,y0+250,pr,(40,140,70),t,wd=8,bend=18,seed=10)

def tally(b,t,t0,t1,n=17):
    if t<t0 or t>t1: return
    k=min(n,int((t-t0)/0.11)+1)
    strip=torn(860,170,31,(34,30,28)).copy(); b.alpha_composite(strip,(110,250))
    for i in range(k):
        g=i//5; j=i%5; x=170+g*150+j*24; rng=random.Random(i*7+boil(t))
        if j<4: draw_stroke(b,[(x+rng.uniform(-2,2),285),(x+6+rng.uniform(-2,2),385)],1,(235,232,225),7,t,shadow=False)
        else: draw_stroke(b,[(x-100,368),(x+10,300)],1,(235,232,225),7,t,shadow=False)

def hpbar(b,t,t0,t1):
    if t<t0 or t>t1+0.15: return
    card=torn(520,150,91,(240,232,214)).copy(); d=ImageDraw.Draw(card)
    d.text((70,52),'DK',font=UNB(44,900),fill=RED+(255,),anchor='mm')
    v=max(0.08,1-0.92*ease((t-t0-0.25)/1.5)); rng=random.Random(boil(t))
    d.rounded_rectangle((130,30,490,78),radius=10,outline=INK+(255,),width=4)
    d.rounded_rectangle((136,36,136+int(348*v),72),radius=8,fill=(200,40,40,240))
    d.text((310,112),'хил не успевает',font=CAV(40),fill=INK+(255,),anchor='mm')
    im=card.rotate(-3,expand=True,resample=Image.BICUBIC)
    a=min(1,(t-t0)/0.12)*((1-ease((t-t1)/0.15)) if t>t1 else 1)
    if a<1: im.putalpha(im.getchannel('A').point(lambda vv:int(vv*a)))
    b.alpha_composite(im,(W-im.width-50,1110-im.height+30))

def checks(b,t,items,tout):
    for t0,x,y in items:
        if t0<=t<tout: draw_stroke(b,[(x-16,y),(x-2,y+16),(x+26,y-24)],(t-t0)/0.22,(40,130,60),8,t,shadow=False)

def flag(b,t,t0,x,y,prog_end=0.4):
    if t<t0: return
    pr=(t-t0)/prog_end
    draw_stroke(b,[(x,y),(x+4,y-210)],min(1,pr*2),INK,9,t)
    if pr>0.5:
        q=min(1,(pr-0.5)*2); rng=random.Random(boil(t))
        wv=math.sin(t*9)*8
        pts=[(x+4,y-210),(x+4+150*q,y-190+wv),(x+4,y-140)]
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).polygon(pts,fill=RED+(230,)); b.alpha_composite(L)
        draw_stroke(b,pts+[pts[0]],1,INK,5,t,shadow=False)

def split_note(b,t,img,cx,cy,tin,tsplit,tout):
    if t<tin or t>tout+0.2: return
    if t<tsplit: slap(b,img,cx,cy,t,tin,None,rot=3); return
    q=eout((t-tsplit)/0.5); wd=img.width; hw=wd//2
    rng=np.random.default_rng(3); jag=(np.cumsum(rng.normal(0,3,img.height))+hw).astype(int)
    m=np.zeros((img.height,wd),np.uint8)
    for y in range(img.height): m[y,:max(1,min(wd-1,jag[y]))]=255
    ml=Image.fromarray(m); mr=ImageChops.invert(ml)
    a=1-ease((t-tout)/0.2) if t>tout else 1
    for mm,dx,rot in ((ml,-1,-9),(mr,1,9)):
        part=img.copy(); part.putalpha(ImageChops.multiply(img.getchannel('A'),mm))
        part=part.rotate(3+rot*q,resample=Image.BICUBIC,expand=True)
        if a<1: part.putalpha(part.getchannel('A').point(lambda v:int(v*a)))
        b.alpha_composite(part,(int(cx-part.width/2+dx*90*q),int(cy-part.height/2+30*q)))

@functools.lru_cache(None)
def meta_logo(wd):
    im=Image.open(B+'assets/end_logo.png').convert('RGB').crop((215,680,865,960))
    a=np.asarray(im).astype(np.float32); lum=a.max(2)
    al=np.clip((lum-40)*3.2,0,255).astype(np.uint8)
    L=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); L.putalpha(Image.fromarray(al))
    s=wd/L.width; return L.resize((wd,int(L.height*s)),Image.LANCZOS)

def story_graphics(b,t):
    chatlog(b,t)
    if w(7)-0.1<t<SC[0][1]:
        draw_stroke(b,circle_pts(540,WY+330,230,150,seed=11),(t-(w(7)-0.1))/0.5,RED,10,t)
    # 2004 / Bartz
    slap(b,note_img(('сервер Bartz · Корея',),600,2,sizes=(64,)),540,330,t,w(12),SC[1][1]-0.15,rot=-3)
    # DK
    slap(b,note_img(('Драконьи рыцари',),560,3,sizes=(66,),inks=(RED,)),540,330,t,w(19),SC[2][1]-0.12,rot=2)
    # castles / spots checklist + tax up
    if w(21)<=t<SC[3][1]+0.15:
        lines=('замки',) if t<w(22) else ('замки','лучшие споты')
        cy=300+(0 if len(lines)==1 else 34)
        slap(b,note_img(lines,420,4,sizes=(58,)*len(lines)),300,cy,t,w(21),SC[3][1]-0.1,rot=-4)
        checks(b,t,[(w(21)+0.15,455,cy-(0 if len(lines)==1 else 32)),(w(22)+0.25,475,cy+32)][:len(lines)],SC[3][1]-0.1)
    taxbar(b,t,w(24)-0.1,SC[3][1]-0.1,0.25,0.95,w(25),we(31),up=True)
    # Red Revolution takes Giran
    nt=note_img(('весна · Гиран',),470,6,sizes=(62,))
    slap(b,nt,300,320,t,w(32),SC[4][1]-0.15,rot=-3)
    if t<SC[4][1]: flag(b,t,w(35)-0.05,560,WY+470)
    if t>=w(36)-0.1: taxbar(b,t,w(36)-0.1,SC[4][1]-0.15,0.95,0.3,w(38),we(39),up=False)
    if w(41)<=t<SC[4][1]:
        scribble_x(b,600,WY+370,150,(t-w(41))/0.35,RED,t,wd=12)
        if t<SC[4][1]: draw_stroke(b,[(110,322),(500,312)],(t-w(41))/0.25,RED,9,t)
    # the call: parchment
    if w(51)-0.1<=t<w(58):
        ls=['«Даже первые уровни,']
        if t>=w(54): ls.append('если соберутся вместе,')
        if t>=w(57): ls.append('— это сила»')
        im=note_img(tuple(ls),900,15,col=(234,214,170),sizes=(70,)*len(ls),tape=False)
        slap(b,im,540,WY+WH/2,t,w(51)-0.1,w(58)-0.15,rot=-1)
        if t>w(51)+0.3:
            tg,_=text_layer('призыв альянса Bartz, 2004',OSW(34,400),CREAM+(200,),shadow=True); b.alpha_composite(tg,(int(W/2-tg.width/2),WY+WH-30))
    # me: red phone, then starter gear
    if SC[6][0]+0.3<=t<SC[6][1]:
        draw_arrow(b,860,420,700,700,(t-SC[6][0]-0.3)/0.4,CREAM,t,wd=8,bend=-50,seed=6)
        slap(b,note_img(('это я',),300,16,sizes=(84,),tape=False),860,340,t,SC[6][0]+0.3,SC[6][1]-0.05,rot=6)
    if SC[7][0]<=t<w(75)-0.05:
        lines=('меч',) if t<w(66) else ('меч','стартовая броня')
        cy=330+(0 if len(lines)==1 else 34)
        slap(b,note_img(lines,520,17,sizes=(60,)*len(lines)),300,cy,t,SC[7][0]+0.05,w(75)-0.12,rot=-3)
        checks(b,t,[(SC[7][0]+0.3,400,cy-(0 if len(lines)==1 else 33)),(w(66)+0.3,560,cy+33)][:len(lines)],w(75)-0.12)
        draw_arrow(b,760,470,640,780,(t-SC[7][0]-0.25)/0.4,CREAM,t,wd=8,bend=40,seed=8)
    # dying in packs + DK can't heal
    tally(b,t,SC[8][0]+0.1,SC[8][1]-0.05)
    hpbar(b,t,w(82)-0.1,SC[8][1]-0.1)
    # Aden: gold ring + crown
    if w(90)<=t<SC[9][1]:
        draw_stroke(b,circle_pts(540,880,400,300,seed=18),(t-w(90))/0.45,GOLD,12,t)
    if SC[10][0]<=t<SC[10][1]:
        draw_stroke(b,[(430,WY+170),(460,WY+90),(500,WY+150),(540,WY+70),(580,WY+150),(620,WY+90),(650,WY+170),(430,WY+170)],(t-SC[10][0]-0.05)/0.45,GOLD,9,t)
        slap(b,note_img(('главный замок',),480,20,sizes=(64,)),540,320,t,w(92),SC[10][1]-0.1,rot=-2)
    # twist: note tears in half
    split_note(b,t,note_img(('поругались','из-за добычи'),520,9,sizes=(66,66)),540,330,w(96)-0.05,w(99)+0.1,SC[11][1]-0.12)
    # 20 years later -> my phone
    slap(b,note_img(('20+ лет','2004 … 2026'),460,23,sizes=(96,48)),300,330,t,w(103),SC[13][1]-0.1,rot=-4)
    if t>=SC[14][0]+0.15 and t<AV0:
        lg=meta_logo(300); a=min(1,(t-SC[14][0]-0.15)/0.3)*(1-ease((t-(AV0-0.5))/0.2) if t>AV0-0.5 else 1)
        lg=lg.copy(); lg.putalpha(lg.getchannel('A').point(lambda v:int(v*a)))
        b.alpha_composite(lg,(W//2-lg.width//2,270))

# ---------- end screen ----------
@functools.lru_cache(None)
def end_bg():
    im=load('r_purple',40)
    g=grade(im,dark=0.35)
    bg=cover(g,W//8,H//8,z=1.6).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC)
    a=np.asarray(bg).astype(np.float32)*0.55
    yy=np.linspace(0,1,H)[:,None,None]
    a=a*(0.75+0.25*np.sin(yy*3.1))+np.array([28,16,6])*(1-yy)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
@functools.lru_cache(None)
def card_img():
    im=Image.open(B+'assets/end_card.png').convert('RGBA').crop((40,590,1040,1104))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),radius=46,fill=255)
    im.putalpha(m); return im
@functools.lru_cache(None)
def promo_img():
    im=Image.open(B+'assets/end_logo.png').convert('RGBA').crop((150,1058,930,1204))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((4,4,im.width-5,im.height-5),radius=26,fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(2))); return im
@functools.lru_cache(None)
def disclaimer():
    L,_=text_layer('неофициальный (приватный) сервер L2Meta',INTER(28),(200,190,170,190),shadow=False,pad=6); return L

def particles(b,t,n=46,seed=2,col=GOLD2):
    rng=random.Random(seed); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for i in range(n):
        x=rng.uniform(0,W); y0=rng.uniform(0,H); sp=rng.uniform(18,60); r=rng.uniform(1.5,4)
        y=(y0-t*sp)%H; tw=0.5+0.5*math.sin(t*rng.uniform(1,3)+i)
        d.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(70+150*tw),))
    b.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.2)))

def avatar_circle(b,t,cx,cy,d_,ring=True):
    i=int(math.floor((t-AV0)*FPS+1e-6))+1
    im=load('av',i).crop((200,300,980,1080)).resize((d_,d_),Image.LANCZOS)
    m=Image.new('L',(d_*2,d_*2),0); ImageDraw.Draw(m).ellipse((0,0,d_*2-1,d_*2-1),fill=255); m=m.resize((d_,d_),Image.LANCZOS)
    if ring:
        R=d_+40; g=Image.new('RGBA',(R+80,R+80),(0,0,0,0)); dd=ImageDraw.Draw(g)
        dd.ellipse((40,40,40+R,40+R),fill=GOLD+(150,)); g=g.filter(ImageFilter.GaussianBlur(18))
        dd=ImageDraw.Draw(g); dd.ellipse((40+6,40+6,40+R-6,40+R-6),outline=GOLD2+(255,),width=8)
        b.alpha_composite(g,(int(cx-g.width/2),int(cy-g.height/2)))
    b.paste(im,(int(cx-d_/2),int(cy-d_/2)),m)

def end_frame(t):
    b=end_bg().copy(); particles(b,t)
    vig=Image.new('RGBA',(W,H),(0,0,0,0)); b.alpha_composite(vig)
    lg=meta_logo(330); b.alpha_composite(lg,(W//2-lg.width//2,240))
    s1=AV0+2.2   # avatar shrinks when "ссылка" starts
    if t<AV0+3.5:
        if t<s1: cx,cy,d_=540,830,600
        else:
            q=eout((t-s1)/0.4); cx=540; cy=lerp(830,515,q); d_=int(lerp(600,210,q))
        if t<AV0+0.25:
            q=eout((t-(AV0-0.3))/0.55); d_=int(d_*lerp(0.6,1,q))
        avatar_circle(b,t,cx,cy,d_)
    # profile card slides in, glows; click on the link
    tc=s1+0.15
    if t>=tc:
        q=eout((t-tc)/0.45); cd=card_img()
        sc=0.97; im=cd.resize((int(cd.width*sc),int(cd.height*sc)),Image.LANCZOS)
        y=int(lerp(1200,665,q))
        glow=(0.5+0.5*math.sin((t-tc)*4))*min(1,(t-tc)/0.5)
        g=Image.new('RGBA',(im.width+120,im.height+120),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle((60,60,60+im.width,60+im.height),radius=46,outline=GOLD+(int(120+120*glow),),width=10)
        g=g.filter(ImageFilter.GaussianBlur(16)); a=min(1,(t-tc)/0.25)
        if a<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); g.putalpha(g.getchannel('A').point(lambda v:int(v*a)))
        b.alpha_composite(g,(W//2-g.width//2,y-60)); b.alpha_composite(im,(W//2-im.width//2,y))
        # link box in card coords (approx) -> click
        lx,ly=W//2-im.width//2+int(60*sc)+230,y+int(470*sc)
        tclick=AV0+3.25
        if t>=tc+0.5:
            # cursor travels in
            q2=eout((t-(tc+0.5))/0.55); cx_=lerp(900,lx,q2); cy_=lerp(1480,ly+12,q2)
            if t>=tclick:
                rr=(t-tclick)
                for k_ in range(3):
                    r=40+k_*34+rr*260; al=max(0,1-rr*1.6-k_*0.2)
                    if al>0:
                        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).ellipse((lx-r,ly+12-r,lx+r,ly+12+r),outline=GOLD2+(int(230*al),),width=6); b.alpha_composite(L)
            cur=Image.new('RGBA',(60,80),(0,0,0,0)); dd=ImageDraw.Draw(cur)
            pts=[(4,4),(4,62),(18,48),(30,74),(40,70),(28,44),(48,44)]
            dd.polygon(pts,fill=(255,255,255,255),outline=(0,0,0,255),width=3)
            s_=0.85 if tclick<=t<tclick+0.12 else 1.0
            cur=cur.resize((int(60*s_),int(80*s_)))
            b.alpha_composite(cur,(int(cx_-4),int(cy_-4)))
    # promo chip + iOS/Android note after the click
    tp=NB0+0.05
    if t>=tp:
        pr=promo_img(); q=back((t-tp)/0.3); s_=lerp(0.8,0.82,1)*lerp(0.7,1,q)
        im=pr.resize((int(pr.width*s_),int(pr.height*s_)),Image.LANCZOS)
        b.alpha_composite(im,(W//2-im.width//2,1300))
        slap(b,note_img(('iOS · Android',),380,21,sizes=(58,),tape=True),830,660,t,NB0+0.45,None,rot=6)
    if t>=NB0+1.0:
        dsc=disclaimer(); b.alpha_composite(dsc,(W//2-dsc.width//2,1428))
    # coin sparkle on "бонусы"
    tb=NB0+0.78
    if tb<=t<tb+1.2:
        rng=random.Random(9); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); p=(t-tb)
        for i in range(26):
            a=rng.uniform(0,6.28); sp=rng.uniform(300,760); x=540+math.cos(a)*sp*p; y=1350+math.sin(a)*sp*p+500*p*p; r=rng.uniform(8,16)*(1-p/1.2)
            d.ellipse((x-r,y-r,x+r,y+r),fill=GOLD2+(int(255*(1-p/1.2)),),outline=GOLD+(255,),width=3)
        b.alpha_composite(L)
    return b

# ---------- frame ----------
GRAIN=[Image.fromarray(np.clip(np.random.default_rng(s).normal(128,10,(H//2,W//2)),0,255).astype(np.uint8)).resize((W,H)) for s in range(4)]
@functools.lru_cache(None)
def vignette():
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W*0.75))**2+((yy-H/2)/(H*0.72))**2)
    v=(np.clip((d-0.55)/0.6,0,1)**1.5*190).astype(np.uint8); L=Image.new('RGBA',(W,H),(8,5,3,255)); L.putalpha(Image.fromarray(v)); return L

def frame(t):
    bf=base_frame(t)
    if bf is None or t>=AV0-0.3:
        b=end_frame(t)
        if t<AV0+0.1 and bf is None:
            # gold dissolve from the last story shot
            prev=scene_frame(len(SC)-1,min(t,SC[-1][1]-0.01)); story_graphics(prev,min(t,SC[-1][1]-0.01))
            q=ease((t-(AV0-0.3))/0.4); b=Image.blend(prev,b,q)
            fl=Image.new('RGBA',(W,H),(255,226,160,int(120*math.sin(q*math.pi)))); b.alpha_composite(fl)
    else:
        b=bf; story_graphics(b,t); draw_hero(b,t)
    b.alpha_composite(vignette())
    draw_captions(b,t)
    rgb=b.convert('RGB')
    gr=GRAIN[int(t*FPS)%4]
    rgb=ImageChops.overlay(rgb,Image.merge('RGB',(gr,gr,gr)))
    if t>TOT-0.35:
        rgb=Image.blend(rgb,Image.new('RGB',(W,H),(0,0,0)),ease((t-(TOT-0.35))/0.35))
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
