# builds docs/projects/l2m15/b/r.py from the l2m14 renderer + l2m15 scenes/graphics/cover (run: python3 mk_r15.py)
import re
SRC='/home/user/explainer-video-releases/docs/projects/l2m14/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m15/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:70]; s=s.replace(old,new)

HEAD='''# l2m15 renderer: mobile Lineage 2 (L2Meta) interface tour — 5 combat layouts (one = the 2006 classic 2x12 bars), drag-anything HUD,
# joystick modes, left-hand mirroring, world map, in-game radio (Giran FM), the huge Giran square full of traders, New Year decorations.
# Engine, captions, phone modes (mob/ins/split) and the whole end card are the l2m14 ones (end card v5, no new HeyGen).
# Footage = ONLY Markus's own iPhone screen recording (b/shots/r_*, cut by prep.py from l2m14/src/sdr.mp4) + his red-phone clip
# (l2m14/b/shots/rphone11) + one PC cutaway (l2m09 epic_h, top of the split). No generated images in this video.
# New here: 'hl' = highlight boxes drawn on the recording (rest dimmed), 'tap' = touch ripple, 'snow' = falling snow over the frame.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]
swap("SHD=[B+'shots/',L10+'b/shots/',","SHD=[B+'shots/',os.path.abspath(B+'../../l2m14/b/shots')+'/',L10+'b/shots/',")

SCN='''SC=[
 # "В мобильной линейке пять раскладок боя." — gameplay (Дуга) shrinks into the phone; counter 5
 (0.0, c(6),'r_lay','mob',V(src=34.2,grow=(0.0,0.5,2.0),z0=1.0,z1=1.06)),
 # "И одна из них — та самая, из 2006." — the classic 2x12 bars
 (c(6), c(14),'r_classic','mob',V(src=1.0,z0=1.0,z1=1.3,cx=0.6,cy=1.0,hl=[(w(10)-0.05,c(14),(0.30,0.79,0.96,0.995))],tr=('flash',0.1))),
 # "Кольцо — умения полукругом под большой палец. Дуга — вокруг огромной кнопки атаки. Полосы, три кнопки…"
 (c(14), c(21),'r_lay','mob',V(src=17.6,z0=1.2,z1=1.4,cx=0.9,cy=0.85,tr=('flash',0.08))),
 (c(21), c(26),'r_lay','mob',V(src=34.6,z0=1.2,z1=1.4,cx=0.9,cy=0.85,tr=('flash',0.08))),
 (c(26), c(28),'r_lay','mob',V(src=7.6,z0=1.15,z1=1.22,cx=0.6,cy=0.95,tr=('flash',0.08))),
 (c(28), c(30),'r_lay','mob',V(src=26.8,z0=1.15,z1=1.22,cx=0.85,cy=0.9,tr=('flash',0.08))),
 # "…а нажмёшь «Классика» —" (HUD settings, tap on the button)
 (c(30), c(33),'r_lay','mob',V(src=1.6,z0=1.3,z1=1.4,cx=0.35,cy=0.65,hl=[(w(32)-0.1,c(33),(0.30,0.585,0.39,0.675))],
                               tap=(w(32)-0.06,(0.345,0.63)),tr=('flash',0.08))),
 # "и внизу две полоски по двенадцать скиллов, как на компе." — PC 2006 on top, the phone with 2x12 below
 (c(33), c(43),'r_classic','split',V(src=2.0,top='epic_h',top_src=6.0,z0=1.0,z1=1.04,hl=[(w(35)-0.05,c(43),(0.30,0.79,0.96,0.995))],tr=('flash',0.1))),
 # "Любую кнопку тащишь пальцем куда хочешь." — HUD: «Редактировать HUD», drag any element with a finger
 (c(43), c(49),'r_hud','mob',V(src=5.5,z0=1.25,z1=1.35,cx=0.4,cy=0.15,hl=[(w(43),c(49),(0.08,0.215,0.93,0.40))],tr=('flash',0.1))),
 # "Джойстик — на месте или под пальцем."
 (c(49), c(56),'r_ctrl','mob',V(src=19.4,z0=1.25,z1=1.35,cx=0.3,cy=0.45,hl=[(w(49),c(56),(0.08,0.365,0.58,0.535))],tr=('flash',0.08))),
 # "Для левшей всё зеркалится."
 (c(56), c(60),'r_ctrl','mob',V(src=23.6,speed=0.5,z0=1.25,z1=1.35,cx=0.35,cy=0.9,hl=[(w(57),c(60),(0.08,0.71,0.74,0.86))],tr=('flash',0.08))),
 # "Карта мира — огромная: тянешь пальцем, приближаешь, весь мир на ладони."
 (c(60), c(63),'r_map','mob',V(src=5.9,z0=1.0,z1=1.12,tr=('flash',0.1))),
 (c(63), c(67),'r_map','mob',V(src=8.6,z0=1.1,z1=1.2,tr=('dissolve',0.15))),
 (c(67), c(71),'r_map','mob',V(src=16.0,z0=1.2,z1=1.0)),
 # "Недавно добавили радио: Гиран FM прямо в игре — фармишь под музыку." (no radio audio from the recording)
 (c(71), c(79),'r_radio','mob',V(src=1.2,z0=1.2,z1=1.45,cx=0.5,cy=0.5,hl=[(w(73)-0.05,c(79),(0.40,0.40,0.60,0.54))],tr=('flash',0.1))),
 (c(79), c(82),'r_snow','mob',V(src=0.3,z0=1.0,z1=1.08,tr=('dissolve',0.15))),
 # "А сам Гиран — огромный: на площади толпа торговцев, как в нулевых."
 (c(82), c(86),'r_crowd','mob',V(src=0.4,z0=1.0,z1=1.1,tr=('flash',0.1))),
 (c(86), c(92),'r_square','mob',V(src=6.0,z0=1.05,z1=1.18,cy=0.6,tr=('dissolve',0.15))),
 # "А сейчас его ещё и украсили к Новому году: снег, гирлянды, ёлка."
 (c(92), c(101),'r_snow','mob',V(src=4.3,z0=1.0,z1=1.1,snow=True,tr=('flash',0.1))),
 (c(101), c(102),'r_snow','mob',V(src=1.0,z0=1.2,z1=1.26,snow=True,tr=('flash',0.08))),
 (c(102), c(103),'r_snow','mob',V(src=5.8,z0=1.5,z1=1.6,cx=0.1,cy=0.0,snow=True,tr=('flash',0.08))),
 (c(103), c(104),'r_square','mob',V(src=4.0,z0=1.6,z1=1.7,cx=0.93,cy=0.0,snow=True,tr=('flash',0.08))),
 # "Разрабы реально заморочились. Та самая линейка — только под пальцы."
 (c(104), c(107),'r_hud','mob',V(src=9.0,z0=1.0,z1=1.08,tr=('flash',0.1))),
 (c(107), AV0+DROP+0.05,'rphone11','ins',V(src=0.3,z0=1.0,z1=1.08,tr=('dissolve',0.25))),
]
'''
i=s.index('SC=['); j=s.index('\n]\n',i)+3; s=s[:i]+SCN+s[j:]

# highlights / tap ripple on the recording itself (so they follow the in-phone zoom), snow over the whole frame
FX=r"""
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

def scene_frame(k,t):"""
swap("\ndef scene_frame(k,t):",FX)
swap("    g=grade(im,red=o.get('red',0.0),desat=desat,dark=o.get('dark',0.0),gold=o.get('gold',0.0))\n",
     "    g=grade(im,red=o.get('red',0.0),desat=desat,dark=o.get('dark',0.0),gold=o.get('gold',0.0))\n"
     "    if 'hl' in o: g=hilite(g,o['hl'],t)\n    if 'tap' in o: g=tap_fx(g,o['tap'],t)\n")
swap("""        put_phone(base,g,W/2,PY,k=k,z=z,zx=o.get('cx',0.5),zy=o.get('cy',0.5)); return base""",
     """        put_phone(base,g,W/2,PY,k=k,z=z,zx=o.get('cx',0.5),zy=o.get('cy',0.5))
        if o.get('snow'): snow_over(base,t,min(1,(t-t0)/0.3))
        return base""")

KEYS='''KEY={'5','раскладок','2006','кольцо','дуга','полосы','три','кнопки','«классика»','12','скиллов','компе','любую','джойстик','левшей',
     'зеркалится','карта','огромная','ладони','радио','гиран','fm','музыку','торговцев','нулевых','новому','году','снег','гирлянды','ёлка',
     'разрабы','заморочились','пальцы','мобильную','ссылке','профиля'}
DISP={15:None,16:'умения',27:None,32:'«Классика»',50:None,65:None,74:'Гиран FM',75:None,84:'Гиран',90:'как в',95:'ещё',99:'Новому',103:'ёлка.'}
'''
s=re.sub(r"KEY=\{.*?\}\nDISP=\{.*?\}\n",lambda m_:KEYS,s,count=1,flags=re.S)
assert "DISP={15:" in s
swap("HIDE=[(c(64)-0.03,c(70)-0.03)]","HIDE=[(c(33)-0.03,c(43)-0.03)]")

HER='''HERO=[
 (w(3)-0.04, c(6)-0.06,'count',(5,'РАСКЛАДОК БОЯ',0.45,'','','на телефоне')),
]
'''
i=s.index('HERO=['); j=s.index(']\n',i)+2; s=s[:i]+HER+s[j:]

NEWG='''def story_graphics(b,t):
    stamp_show(b,t,w(13)-0.04,c(14)-0.06,'2006',330,col=RED,size=150,rot=-6)
    for a_,b_,lab in ((c(14),c(21),'КОЛЬЦО'),(c(21),c(26),'ДУГА'),(c(26),c(28),'ПОЛОСЫ'),(c(28),c(30),'ТРИ КНОПКИ'),(c(30),c(33),'«КЛАССИКА»')):
        pill_show(b,t,a_+0.04,b_-0.04,lab,W/2,420,sc=0.8)
    # split: PC 2006 on top, phone with 2 bars x 12 below
    pill_show(b,t,w(35)-0.04,c(43)-0.05,'2 ПОЛОСКИ × 12',W/2,804,sc=0.85)
    pill_show(b,t,w(40)-0.04,c(43)-0.05,'ПК · 2006',260,SPLIT_TOP[0]+SPLIT_TOP[1]-70,col=(14,18,28),txt=BLUE,sc=0.62)
    pill_show(b,t,w(35)-0.04,c(43)-0.05,'ТЕЛЕФОН · 2026',W/2,SPLIT_PY+330,col=(14,18,28),txt=BLUE,sc=0.62)
    # settings
    pill_show(b,t,w(43)-0.04,c(49)-0.05,'ТАЩИШЬ ПАЛЬЦЕМ',W/2,420,sc=0.78)
    pill_show(b,t,w(49)-0.04,c(56)-0.05,'НА МЕСТЕ · ПОД ПАЛЬЦЕМ',W/2,420,sc=0.7)
    pill_show(b,t,w(57)-0.04,c(60)-0.05,'ДЛЯ ЛЕВШЕЙ',W/2,420,sc=0.78)
    pill_show(b,t,w(60)-0.04,c(71)-0.05,'КАРТА МИРА',W/2,420,sc=0.78)
    pop_show(b,t,w(73)-0.04,c(82)-0.05,card_img('РАДИО В ИГРЕ','Гиран FM · Aden Wave',(14,18,28),BLUE,tsize=72),540,300,float_=False)
    pop_show(b,t,w(84)-0.04,c(86)-0.05,card_img('ГИРАН',None,(26,18,10),GOLD2,tsize=96),540,330,float_=False)
    slap(b,note_img(('как в нулевых',),560,53,sizes=(84,)),540,330,t,w(90)-0.04,c(92)-0.12,rot=-2)
    pop_show(b,t,w(99)-0.04,c(101)-0.05,card_img('НОВЫЙ ГОД','Гиран украсили',(26,18,10),GOLD2,tsize=84),540,300,float_=False)
    for a_,b_,lab in ((c(101),c(102),'СНЕГ'),(c(102),c(103),'ГИРЛЯНДЫ'),(c(103),c(104),'ЁЛКА')):
        pill_show(b,t,a_+0.03,b_-0.02,lab,W/2,420,sc=0.85)
    pop_show(b,t,w(107)-0.04,AV0-0.05,card_img('ТА САМАЯ','только под пальцы',(26,18,10),GOLD2,tsize=84),540,330,float_=False)

'''
i=s.index('def story_graphics(b,t):'); j=s.index('# ---------- end screen'); s=s[:i]+NEWG+s[j:]

COV='''@functools.lru_cache(None)
def cover_img():
    g=load('r_classic',76)
    b=blurbg(g,dark=0.55).convert('RGBA')
    b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,40)))
    put_phone(b,grade(hilite(g,[(0,1,(0.30,0.79,0.96,0.995))],0.5)),W/2,1380,k=1.0,z=1.0)
    g2=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g2).rectangle((0,0,W,1080),fill=(0,0,0,170)); b.alpha_composite(g2.filter(ImageFilter.GaussianBlur(70)))
    b.alpha_composite(vignette())
    big_line(b,'5 РАСКЛАДОК',250,150,(255,255,255))
    big_line(b,'LINEAGE 2',470,220,None,stroke=0,gold=True)
    big_line(b,'НА ТЕЛЕФОНЕ',690,150,(240,48,40),stroke=12)
    N=note_img(('и одна — как в 2006',),820,67,sizes=(84,)); N=N.rotate(-2,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(N,(int(W/2-N.width/2),int(900-N.height/2)))
    return b.convert('RGB')
'''
i=s.index('@functools.lru_cache(None)\ndef cover_img():'); j=s.index('def frame_at'); s=s[:i]+COV+s[j:]
open(DST,'w').write(s); print('written',len(s.splitlines()),'lines')
