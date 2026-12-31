# builds docs/projects/l2m16/b/r.py from the l2m15 renderer: new non-gold style (palette STYLE A/B/C), iPhone mock-up,
# l2m16 scenes/graphics/cover. Run: python3 mk_r16.py
SRC='/home/user/explainer-video-releases/docs/projects/l2m15/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m16/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:80]; s=s.replace(old,new)
def cut(a,b,new):
    """replace s[a-marker : b-marker) (b kept)"""
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:60],b[:60])
    i=s.index(a); j=s.index(b); assert j>i; s=s[:i]+new+s[j:]

HEAD='''# l2m16 renderer: «Во что ты будешь играть в 2027-м?» — mobile Lineage 2 (L2Meta) + the New Year event (14.12–11.01).
# Third video of the series: new non-gold style (STYLE env: A ice, B acid lime (default), C neon) and an iPhone mock-up
# (titanium rim, Dynamic Island on the left in landscape). Engine, captions and the end card are the l2m15 ones (v5, no new HeyGen).
# Footage = Markus's own iPhone recording (l2m15/b/shots/r_*) + PC Lineage 2 from earlier videos (l2m09 epic_h/anth_v/val_h,
# l2m10 raid2, l2m07 castle). No generated images, no L2Meta/other-author mobile footage.
# New here: 'stut' = slideshow stutter (frames held at N fps) + Fraps-style FPS counter, stickers, «2027» loading bar.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]
swap("SHD=[B+'shots/',os.path.abspath(B+'../../l2m14/b/shots')+'/',",
     "SHD=[B+'shots/',os.path.abspath(B+'../../l2m15/b/shots')+'/',os.path.abspath(B+'../../l2m14/b/shots')+'/',")

# ---------- palette (brand v2: no gold) ----------
swap("CREAM=(246,234,210); GOLD=(232,184,96); GOLD2=(255,226,150); INK=(38,26,18); RED=(200,34,34); PAPER=(236,226,206)\nYEL=(255,211,77); BLUE=(150,200,255)",
'''STYLE=os.environ.get('STYLE','B')
PAL={'A':dict(name='ЛЁД',acc=(124,224,255),acc2=(40,146,236),panel=(8,15,26),tint=(5,10,18),flash=(226,242,255)),
     'B':dict(name='КИСЛОТА',acc=(204,255,70),acc2=(118,212,28),panel=(13,15,12),tint=(6,9,5),flash=(242,255,222)),
     'C':dict(name='НЕОН',acc=(255,92,176),acc2=(150,92,255),panel=(20,10,28),tint=(12,5,18),flash=(255,226,246))}[STYLE]
ACC=PAL['acc']; ACC2=PAL['acc2']; PANEL=PAL['panel']
CREAM=(238,241,245); GOLD=ACC2; GOLD2=ACC; INK=(12,13,14); RED=(255,70,64); PAPER=ACC
YEL=ACC; BLUE=(255,255,255)''')
swap("AMB=(38,26,12)  ","AMB=PAL['tint']")
swap("    a[...,0]*=1.03; a[...,2]*=0.95\n","")                       # neutral grade (no warm cast)
swap("col=(255,240,200) if kind=='flash' else (255,90,70)","col=PAL['flash'] if kind=='flash' else (255,90,70)")
swap("np.array([22,14,6])","np.array(PAL['tint'])*2")
swap("(240,190,120,a)","PAL['flash']+(a,)")
swap("c1=(150,104,60),c2=(240,232,220)","c1=(118,126,140),c2=(250,252,255)")   # LINEAGE II wordmark: silver
swap("col=(16,12,9),txt=GOLD2,sc=0.8","col=PANEL,txt=GOLD2,sc=0.8")
swap("fill=((70,52,26,245) if lit else (16,12,9,235))","fill=(tuple(int(v*0.35) for v in ACC2)+(245,) if lit else PANEL+(235,))")
swap("fill=(16,12,9,225)","fill=PANEL+(225,)")
swap("fill=(12,9,7,int(215*a0))","fill=PANEL+(int(228*a0),)")
swap("fill=(36,28,20,230),outline=(110,90,64,255)","fill=tuple(min(255,v+20) for v in PANEL)+(238,),outline=(84,90,98,255)")
swap("L=Image.new('RGBA',(W,H),(8,5,3,255))","L=Image.new('RGBA',(W,H),(3,4,6,255))")

# ---------- scenes ----------
SCN='''SC=[
 # «Во что ты будешь играть в 27-м году?» — PC mass battle (l2m09 epic_h) in the 16:9 window; «2027?»
 (0.0, c(9),'epic_h','win',V(src=0.5,z0=1.0,z1=1.12)),
 # «Я — в игру 2003-го.» — the battle goes on, sticker «ИГРА 2003 ГОДА»
 (c(9), c(14),'epic_h','win',V(src=8.0,z0=1.1,z1=1.18,tr=('flash',0.08))),
 # «С телефона.» — the iPhone lands big and settles: snowy Giran from Markus's recording
 (c(14), c(16),'r_snow','mob',V(src=4.3,grow=(c(14),c(14)+0.45,2.3),z0=1.0,z1=1.05,tr=('flash',0.12))),
 # «Lineage 2.» — PC raid (l2m10 raid2) + LINEAGE II wordmark
 (c(16), c(18),'raid2','win',V(src=18.6,z0=1.05,z1=1.15,tr=('flash',0.1))),
 # «Осады замков сто на сто,» — siege crowd at the castle (l2m07 castle)
 (c(18), c(23),'castle','win',V(src=0.5,z0=1.0,z1=1.15,tr=('flash',0.08))),
 # «Антарас всем кланом до утра —» — vertical Antharas raid (l2m09 anth_v)
 (c(23), c(28),'anth_v','vert',V(src=3.0,z0=1.0,z1=1.08,tr=('flash',0.1))),
 # «а комп выдаёт слайд-шоу.» — Valakas raid held at 5 fps + Fraps counter
 (c(28), c(33),'val_h','win',V(src=2.0,stut=5,z0=1.0,z1=1.04,desat=0.15,tr=('flash',0.08))),
 # «А теперь та самая линейка — Interlude — на iOS и Android.» — iPhone, Markus's recording
 (c(33), c(39),'r_lay','mob',V(src=34.2,grow=(c(33),c(33)+0.5,1.9),z0=1.0,z1=1.06,tr=('flash',0.12))),
 (c(39), c(44),'r_lay','mob',V(src=5.9,z0=1.0,z1=1.1,tr=('flash',0.08))),
 # «Сервер L2Meta открылся в конце ноября,» — crowd on the square
 (c(44), c(51),'r_crowd','mob',V(src=0.4,z0=1.0,z1=1.08,tr=('flash',0.1))),
 # «и в Гиране уже не протолкнуться.» — the packed trade square, push in
 (c(51), c(57),'r_square','mob',V(src=8.0,z0=1.0,z1=1.35,cx=0.4,cy=0.6,tr=('flash',0.08))),
 # «А с 14 декабря — там Новый год:» — snowy Giran + falling snow
 (c(57), c(65),'r_snow','mob',V(src=0.3,z0=1.0,z1=1.1,snow=True,tr=('flash',0.12))),
 # «в городах стоит Дед Мороз.» — the tree on the square
 (c(65), c(70),'r_square','mob',V(src=4.0,z0=1.3,z1=1.45,cx=0.75,cy=0.1,snow=True,tr=('flash',0.08))),
 # «Несёшь ему праздничные украшения —» — garlands
 (c(70), c(74),'r_snow','mob',V(src=5.8,z0=1.4,z1=1.5,cx=0.1,cy=0.0,snow=True,tr=('flash',0.08))),
 # «забираешь подарки до 11 января.» — traders' chests
 (c(74), c(79),'r_square','mob',V(src=8.6,z0=1.15,z1=1.25,cy=0.7,snow=True,tr=('flash',0.08))),
 # «Ещё завезли 15 новых костюмов и новогодних агатионов. Даже олень полярной звезды есть.» — list panel, phone lower
 (c(79), c(92),'r_crowd','mob',V(src=3.0,z0=1.05,z1=1.2,py=900,k=0.9,tr=('flash',0.1))),
 # «Так что пока все ждут новинок 27-го —» — PC battle again, «2027» + loading bar
 (c(92), c(100),'epic_h','win',V(src=4.0,z0=1.1,z1=1.2,desat=0.6,dark=0.4,tr=('dissolve',0.2))),
 # «я буду в Гиране, у ёлки, с телефона.» — iPhone, the tree, snow
 (c(100), AV0+DROP+0.05,'r_square','mob',V(src=3.6,z0=1.15,z1=1.35,cx=0.7,cy=0.15,snow=True,tr=('flash',0.12))),
]
'''
cut('SC=[\n','\n# ---------- phone mock-up',SCN)

# ---------- iPhone mock-up ----------
PHONE='''# ---------- iPhone mock-up (landscape, Dynamic Island on the left) ----------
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
'''
cut('# ---------- phone mock-up (landscape)','SPLIT_TOP=(150,608)',PHONE)

# stutter + per-scene phone position/size
swap("        i=int(math.floor((src+max(0,rel)*o.get('speed',1.0))*FPS+1e-6))+1",
     "        if 'stut' in o: rel=math.floor(max(0,rel)*o['stut'])/o['stut']\n        i=int(math.floor((src+max(0,rel)*o.get('speed',1.0))*FPS+1e-6))+1")
swap("        base=blurbg(g,dark=0.62).convert('RGBA'); k=1.0","        base=blurbg(g,dark=0.62).convert('RGBA'); k=o.get('k',1.0)")
swap("            ga,gb,k0=o['grow']; k=lerp(k0,1.0,eout((t-ga)/(gb-ga)))","            ga,gb,k0=o['grow']; k=lerp(k0,k,eout((t-ga)/(gb-ga)))")
swap("        put_phone(base,g,W/2,PY,k=k,z=z,zx=o.get('cx',0.5),zy=o.get('cy',0.5))",
     "        put_phone(base,g,W/2,o.get('py',PY),k=k,z=z,zx=o.get('cx',0.5),zy=o.get('cy',0.5))")

# ---------- captions ----------
CAPS='''KEY={'27-м','2003-го','телефона','антарас','слайд-шоу','interlude','l2meta','протолкнуться','14','мороз','подарки','11','15',
     'агатионов','олень','27-го','гиране','ёлки','мобильную','ссылке','профиля'}
DISP={30:'выдаёт',39:'Interlude',41:'iOS',45:'L2Meta',46:None,53:'Гиране',63:'Новый',88:'олень',89:'полярной',90:'звезды',103:'Гиране,'}
DISPC={}
HIDE=[]'''
cut('KEY={',"\n\ndef build_groups():",CAPS)
swap("HERO=[\n (w(3)-0.04, c(6)-0.06,'count',(5,'РАСКЛАДОК БОЯ',0.45,'','','на телефоне')),\n]","HERO=[]")

# ---------- story graphics ----------
SG='''# ---------- l2m16 graphics (brand v2) ----------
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

def story_graphics(b,t):
    big_show(b,t,w(6)-0.04,c(9)-0.06,'2027?',300,230)
    slap(b,sticker_img('ИГРА 2003 ГОДА'),540,330,t,w(12)-0.04,c(14)-0.1,rot=-3)
    pop_show(b,t,w(16)-0.04,c(18)-0.05,l2_mark(620),540,300,float_=False)
    pill_show(b,t,w(18)-0.04,c(23)-0.05,'ОСАДЫ · 100 НА 100',W/2,330,sc=0.8)
    pill_show(b,t,w(23)-0.04,c(28)-0.05,'АНТАРАС · ВСЕМ КЛАНОМ',W/2,330,sc=0.74)
    fraps(b,t,c(28),c(33))
    slap(b,sticker_img('СЛАЙД-ШОУ'),540,330,t,w(31)-0.04,c(33)-0.1,rot=2)
    pill_show(b,t,w(39)-0.04,c(41)-0.05,'INTERLUDE',W/2,400,sc=0.85)
    pill_show(b,t,w(41)-0.04,c(44)-0.05,'iOS · ANDROID',W/2,400,sc=0.85)
    pop_show(b,t,w(45)-0.04,c(51)-0.05,card_img('L2META','неофициальный сервер · открылся 27.11',PANEL,ACC,tsize=84),540,320,float_=False)
    pop_show(b,t,w(59)-0.04,c(65)-0.05,card_img('НОВОГОДНИЙ ИВЕНТ','14.12 — 11.01',PANEL,ACC,tsize=56),540,320,float_=False)
    pill_show(b,t,w(68)-0.04,c(70)-0.05,'ДЕД МОРОЗ В ГОРОДАХ',W/2,400,sc=0.76)
    pill_show(b,t,w(72)-0.04,c(74)-0.02,'УКРАШЕНИЯ',W/2,400,sc=0.85)
    pill_show(b,t,c(74),w(77)-0.08,'УКРАШЕНИЯ → ПОДАРКИ',W/2,400,sc=0.76)
    slap(b,sticker_img('ДО 11 ЯНВАРЯ'),540,380,t,w(77)-0.04,c(79)-0.1,rot=-2)
    rows_panel(b,t,w(79)-0.04,c(92)-0.05,'НОВОГОДНЕЕ ОБНОВЛЕНИЕ',
               [(w(81)-0.04,'15','новых костюмов'),(w(85)-0.04,'5','новогодних агатионов'),(w(88)-0.04,None,'олень полярной звезды')],y0=150,rh=92)
    nv=sum(min(1.0,max(0.0,eout((t-tk)/0.22))) for tk in (w(81)-0.04,w(85)-0.04,w(88)-0.04))
    foot(b,t,w(81)-0.04,c(92)-0.05,'костюмы и агатионы — в личном кабинете L2Meta',int(150+96+max(1.0,nv)*104+22))
    big_show(b,t,c(92)+0.1,c(100)-0.05,'2027',640,270)
    load_bar(b,t,w(95)-0.04,c(100)-0.05,860)
    slap(b,sticker_img('С ТЕЛЕФОНА'),540,380,t,w(106)-0.04,AV0-0.05,rot=-3)

'''
swap("    x0,pw=90,900; ph=96+len(rows)*(rh+12); y0=y0 if y0 is not None else int(WY+WH/2-ph/2)",
     "    x0,pw=90,900; nv=sum(min(1.0,max(0.0,eout((t-tk)/0.22))) for tk,_,_ in rows); ph=int(96+max(1.0,nv)*(rh+12)); y0=y0 if y0 is not None else int(WY+WH/2-ph/2)")
cut('def story_graphics(b,t):','# ---------- end screen ----------',SG)

# ---------- cover ----------
COV='''@functools.lru_cache(None)
def cover_img():
    g=load('r_square',int(3.8*FPS)+1)
    b=blurbg(g,dark=0.55).convert('RGBA')
    b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,40)))
    put_phone(b,grade(g),W/2,1235,k=1.0,z=1.25,zx=0.72,zy=0.12)
    g2=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g2).rectangle((0,0,W,1060),fill=(0,0,0,175)); b.alpha_composite(g2.filter(ImageFilter.GaussianBlur(70)))
    snow_over(b,1.3)
    b.alpha_composite(vignette())
    big_line(b,'ВО ЧТО ИГРАТЬ',250,132,(255,255,255))
    big_line(b,'В 2027?',490,250,ACC,stroke=12)
    S=sticker_img('ИГРА 2003 ГОДА',70).rotate(-2,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(S,(int(W/2-S.width/2),int(745-S.height/2)))
    L,_=text_layer('НА ТЕЛЕФОНЕ',UNB(74,900),(255,255,255,255),stroke=8,sfill=(0,0,0),pad=10)
    b.alpha_composite(L,(int(W/2-L.width/2),int(870-L.height/2)))
    return b.convert('RGB')
'''
cut('@functools.lru_cache(None)\ndef cover_img():','def frame_at(fi):',COV)

assert 'GOLD=(232' not in s
open(DST,'w').write(s)
print('written',s.count('\n'),'lines')
