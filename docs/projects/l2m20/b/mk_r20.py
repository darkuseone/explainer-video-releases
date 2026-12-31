# builds docs/projects/l2m20/b/r.py from the l2m19 renderer (brand v2 style B «Кислота», iPhone mock-up, end card v5):
# new scenes (PC town crowd for the hook + Markus's iPhone recording rec.mp4 / old r_radio), highlights and taps on the real
# interface, captions, the «Оформление» card (three theme swatches, drawn as graphics — not a copy of the game UI), cover.
# Run: python3 mk_r20.py
SRC='/home/user/explainer-video-releases/docs/projects/l2m19/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m20/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:80]; s=s.replace(old,new)
def cut(a,b,new):
    """replace s[a-marker : b-marker) (b kept)"""
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:60],b[:60])
    i=s.index(a); j=s.index(b); assert j>i; s=s[:i]+new+s[j:]

HEAD='''# l2m20 renderer: «Lineage 2 в кармане» — the new L2Meta mobile interface (update 9–16.12.2026), shown on Markus's own recording.
# Brand v2 (STYLE env: A ice, B acid lime (default), C neon), iPhone mock-up, captions and the end card from l2m16–l2m19 (v5, no new HeyGen).
# Footage = PC Lineage 2 town crowd (l2m07 town) for the hook + Markus's iPhone recording (b/shots/m_*, cut from rec.mp4 by prep.py)
# + his older recording (l2m15 r_radio, the in-game radio window). Yellow boxes / white ripples mark the real buttons.
# The theme switch (16.12) is not in the recording, so it is a graphic card with three abstract swatches, not a fake game window.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]

# no VHS screen, no camera shake in this video
swap("    elif kind=='vhs': c=vhs_card(rel)\n","")
swap("        b=shake_img(bf,t); story_graphics(b,t); draw_hero(b,t)","        b=bf; story_graphics(b,t); draw_hero(b,t)")
# several touch ripples per scene
swap("    if 'tap' in o: g=tap_fx(g,o['tap'],t)\n",
     "    if 'tap' in o:\n        for tp_ in (o['tap'] if isinstance(o['tap'],list) else [o['tap']]): g=tap_fx(g,tp_,t)\n")

# ---------- scenes ----------
SCN='''# key moments (story time); boxes are normalised on the 2000x920 recording frames
TAP_COMM=(0.967,0.26)                      # «Сообщество» icon in the HUD
TAP_CEL=(0.967,0.45)                       # «Цель» icon
TAP_RAD=(0.925,0.08)                       # «Радио» icon
CARDS=(0.25,0.148,0.693,0.928)             # the four cards of «Сообщество»
C_TL=(0.253,0.152,0.467,0.526); C_TR=(0.478,0.152,0.690,0.526); C_BL=(0.253,0.55,0.467,0.924)
SH_W=(0.082,0.152,0.278,0.522); SH_A=(0.288,0.152,0.483,0.522); SH_J=(0.493,0.152,0.688,0.326); SH_C=(0.493,0.348,0.688,0.522)
DOLLBOX=(0.36,0.17,0.51,0.97)              # m_tryon: the doll
TP_CITY=(0.087,0.26,0.24,0.345); TP_FARM=(0.25,0.155,0.915,0.545); TP_BOSS=(0.25,0.585,0.915,0.86)
FLY_BTN=(0.503,0.33,0.574,0.42); FLY_TAP=(0.538,0.375)
MAP_RAID=(0.25,0.135,0.33,0.205); MAP_MON=(0.333,0.135,0.408,0.205)
WHEEL=(0.705,0.44,0.96,0.985)
TG_NEAR=(0.35,0.243,0.44,0.311); TG_HIT=(0.446,0.243,0.542,0.311)
RADIO_IC=(0.903,0.025,0.948,0.135); RADIO_BOX=(0.40,0.40,0.60,0.68)
SC=[
 # «20 лет в Lineage 2 за новым мечом бегали к торговцу через весь город.» — PC town, the crowd running
 (0.0, c(14),'town','win',V(src=2.0,speed=1.2,z0=1.0,z1=1.14,dark=-0.35)),
 # «В мобильной линейке на L2Meta теперь хватает пары касаний.» — the HUD, tap on «Сообщество», the window opens
 (c(14), c(24),'m_hin','mob',V(src=0.56,z0=1.0,z1=1.04,tap=(w(22)-0.04,TAP_COMM),tr=('flash',0.12))),
 # «Открываешь «Сообщество» — и всё на одном экране.»
 (c(24), c(31),'m_comm','mob',V(src=0.5,hold=c(24)+0.01,z0=1.0,z1=1.05,cx=0.45,hl=[(w(27)-0.06,c(31)-0.1,CARDS)],tr=('flash',0.1))),
 # «Магазин — как витрина: оружие, броня, бижутерия, расходники,»
 (c(31), c(38),'m_shop','mob',V(src=0.0,z0=1.0,z1=1.05,cx=0.35,hl=[(w(34)-0.06,c(38)-0.1,SH_W),(w(35)-0.06,c(38)-0.1,SH_A),
     (w(36)-0.06,c(38)-0.1,SH_J),(w(37)-0.06,c(38)-0.1,SH_C)],tr=('flash',0.1))),
 # «а перед покупкой броню можно примерить прямо на своём персонаже.»
 (c(38), c(48),'m_tryon','mob',V(src=0.8,z0=1.0,z1=1.08,cx=0.43,hl=[(w(43)-0.06,c(48)-0.1,DOLLBOX)],tr=('flash',0.1))),
 # «Телепорт: города, места для фарма, боссы.»
 (c(48), c(54),'m_tele','mob',V(src=0.4,hold=c(48)+0.01,z0=1.0,z1=1.05,cx=0.4,hl=[(w(49)-0.06,w(50)+0.1,TP_CITY),
     (w(51)-0.06,w(53)-0.12,TP_FARM),(w(53)-0.06,c(54)-0.1,TP_BOSS)],tr=('flash',0.1))),
 # «Нажал «Лететь»» — the list, tap
 (c(54), w(56)-0.05,'m_fly','mob',V(src=1.27,hl=[(w(55)-0.12,w(56)-0.1,FLY_BTN)],tap=(w(55)+0.02,FLY_TAP),tr=('flash',0.08))),
 # «— и ты» — the loading screen, fast
 (w(56)-0.05, w(59)-0.1,'m_fly','mob',V(src=2.6,speed=4.0,tr=('flash',0.1))),
 # «уже в лесу.»
 (w(59)-0.1, c(61),'m_fly','mob',V(src=7.6,z0=1.0,z1=1.04,tr=('dissolve',0.15))),
 # «Рядом бафер со своими профилями и автофарм.»
 (c(61), c(68),'m_comm','mob',V(src=2.0,hold=c(61)+0.01,z0=1.02,z1=1.07,cx=0.45,hl=[(w(62)-0.06,c(67)-0.1,C_TR),(w(67)-0.06,c(68)-0.1,C_BL)],tr=('flash',0.1))),
 # «Карты — как на компьютере:» — the parchment map
 (c(68), c(72),'m_map1','mob',V(src=1.6,z0=1.0,z1=1.06,tr=('flash',0.1))),
 # «пергамент, подписи,» — zoomed labels
 (c(72), c(74),'m_mons','mob',V(src=3.8,z0=1.0,z1=1.06,tr=('flash',0.08))),
 # «рейды,»
 (c(74), c(75),'m_raids','mob',V(src=2.3,hl=[(c(74)+0.02,c(75)-0.05,MAP_RAID)],tr=('flash',0.08))),
 # «монстры.»
 (c(75), c(76),'m_mons','mob',V(src=2.3,hl=[(c(75)+0.02,c(76)-0.05,MAP_MON)],tr=('flash',0.08))),
 # «Кнопки боя настраиваются под себя:» — the fight HUD, combat wheel, tap on «Цель»
 (c(76), c(81),'m_fight','mob',V(src=0.0,z0=1.0,z1=1.05,cx=0.7,hl=[(w(76)-0.06,c(81)-0.25,WHEEL)],tap=(c(81)-0.3,TAP_CEL),tr=('flash',0.1))),
 # «кого бить первым — ближайшего, того, кто бьёт тебя, или сразу лекаря.» — «Выбор цели»
 (c(81), c(92),'m_target2','mob',V(src=0.0,hold=c(81)+0.01,z0=1.0,z1=1.16,cx=0.42,cy=0.3,
     hl=[(w(84)-0.06,c(92)-0.1,TG_NEAR),(w(85)-0.06,c(92)-0.1,TG_HIT)],tr=('flash',0.1))),
 # «Боевой пропуск, рейтинги, достижения — тоже здесь,»
 (c(92), c(98),'m_comm','mob',V(src=13.56,hold=c(92)+0.01,z0=1.0,z1=1.05,cx=0.45,
     hl=[(w(92)-0.06,c(98)-0.1,C_TL),(w(94)-0.06,c(98)-0.1,C_BL),(w(95)-0.06,c(98)-0.1,C_TR)],tr=('flash',0.1))),
 # «а в углу» — zoom on the «Радио» icon
 (c(98), c(102),'m_hills','mob',V(src=4.0,z0=1.7,z1=2.5,cx=0.94,cy=0.04,hl=[(c(98)+0.08,c(102)-0.05,RADIO_IC)],tap=(c(102)-0.22,TAP_RAD),tr=('flash',0.08))),
 # «— радио прямо в игре.» — the radio window (Markus's older recording)
 (c(102), c(106),'r_radio','mob',V(src=2.4,z0=1.15,z1=1.3,cx=0.5,cy=0.55,hl=[(c(102)+0.12,c(106)-0.05,RADIO_BOX)],tr=('flash',0.08))),
 # «С 16 декабря оформление можно переключить: фирменное золотое, классическое, как на компьютере, или стекло.»
 (c(106), c(120),'m_comm','mob',V(src=15.4,hold=c(106)+0.01,z0=1.0,z1=1.06,cx=0.45,dark=0.15,tr=('flash',0.1))),
 # «Та самая Lineage 2. Только теперь — в кармане.» — running over the hills
 (c(120), AV0+DROP+0.05,'m_hills','mob',V(src=2.4,z0=1.0,z1=1.06,tr=('flash',0.12))),
]
'''
cut('# key moments (story time)\n','\n# ---------- iPhone mock-up',SCN)

# ---------- captions ----------
CAP='''KEY={'20','касаний','сообщество','экране','витрина','примерить','телепорт','лететь','лесу','бафер','автофарм','компьютере',
     'ближайшего','лекаря','радио','16','стекло','кармане'}
DISP={3:'Lineage 2',4:None,18:'L2Meta',19:None,25:'«Сообщество»',27:'всё',46:'своём',55:'«Лететь»',62:'бафер',87:'бьёт',
      122:'Lineage 2.',123:None}
DISPC={}
HIDE=[]
'''
cut('KEY={',"\ndef build_groups():",CAP)
swap("HERO=[(w(22)-0.04,c(25)-0.02,'title',('АНТАРАС',None,None)),\n      (w(112)-0.06,c(115)-0.02,'count',(620000000,'адены на полу',1.0,''))]\n",
     "HERO=[]\n")

# ---------- l2m20 graphics ----------
GFX='''# ---------- l2m20 graphics: mobile interface ----------
WHT=(255,255,255); FAIL=(214,46,40)
def flash_over(b,t,ts,col=(255,60,50),amax=0.55,dur=0.28):
    u=t-ts
    if 0<=u<dur: b.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*amax*(1-u/dur)**1.5),)))
def stone(g,q):
    return g

# --- «Оформление» (16.12): three theme swatches, highlighted in turn. Abstract previews, not a copy of the game windows.
TH0=w(106)-0.06; TH1=c(120)-0.05
THEMES=[('ЗОЛОТОЕ','фирменное L2Meta',w(112)-0.06),('КЛАССИКА','как на ПК',w(114)-0.06),('СТЕКЛО','прозрачные окна',w(119)-0.06)]
GOLDC=(236,190,96); GOLDD=(122,84,30)
TPX,TPY,TPW,TPH=40,112,1000,380          # card on the top, above the phone
MW,MH=260,158                            # mini window inside a tile
def tile_xy(k): return 60+k*330, TPY+96
def mini_window(kind,under=None):
    P=Image.new('RGBA',(MW,MH),(0,0,0,0)); d=ImageDraw.Draw(P)
    if kind==0:    # brand gold: dark plate, gold frame, gold title bar and button
        d.rounded_rectangle((0,0,MW-1,MH-1),radius=14,fill=(16,18,28,250),outline=GOLDC+(255,),width=4)
        d.rounded_rectangle((7,7,MW-8,MH-8),radius=10,outline=GOLDD+(255,),width=2)
        for y in range(12,40): d.line((12,y,MW-13,y),fill=tuple(int(lerp(a_,b_,(y-12)/28)) for a_,b_ in zip(GOLDC,GOLDD))+(255,))
        d.text((MW/2,26),'L2META',font=UNB(20,900),fill=(24,18,8,255),anchor='mm')
        for y,x1 in ((54,MW-18),(84,MW-70)): d.rounded_rectangle((18,y,x1,y+20),radius=8,fill=(42,46,64,255))
        d.rounded_rectangle((MW-112,MH-44,MW-18,MH-16),radius=10,fill=GOLDC+(255,))
    elif kind==1:  # classic: grey-blue title bar, brown-grey plate, beige thin frame
        d.rounded_rectangle((0,0,MW-1,MH-1),radius=6,fill=(36,35,32,245),outline=(150,140,116,255),width=2)
        d.rectangle((4,4,MW-5,34),fill=(56,66,86,255)); d.line((4,35,MW-5,35),fill=(150,140,116,255),width=2)
        d.text((14,19),'Окно',font=OSW(22,500),fill=(222,212,180,255),anchor='lm')
        for y,x1 in ((52,MW-18),(82,MW-70)): d.rectangle((16,y,x1,y+20),fill=(58,56,50,255),outline=(92,88,78,255))
        d.rectangle((MW-110,MH-44,MW-18,MH-16),fill=(90,86,76,255),outline=(160,150,126,255))
    else:          # glass: what is behind, blurred and brightened, white rim
        if under is not None:
            g=ImageEnhance.Brightness(under.convert('RGB').filter(ImageFilter.GaussianBlur(12))).enhance(2.1).convert('RGBA')
            m=Image.new('L',(MW,MH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,MW-1,MH-1),radius=16,fill=255); P.paste(g,(0,0),m)
        L=Image.new('RGBA',(MW,MH),(0,0,0,0)); dl=ImageDraw.Draw(L)
        dl.rounded_rectangle((0,0,MW-1,MH-1),radius=16,fill=(255,255,255,70),outline=(255,255,255,210),width=2)
        dl.rounded_rectangle((10,10,MW-11,36),radius=10,fill=(255,255,255,70))
        for y,x1 in ((52,MW-18),(82,MW-70)): dl.rounded_rectangle((18,y,x1,y+20),radius=9,fill=(255,255,255,52))
        dl.rounded_rectangle((MW-112,MH-44,MW-18,MH-16),radius=12,fill=(255,255,255,150))
        P.alpha_composite(L)
    return P
@functools.lru_cache(maxsize=8)
def tile_plate(k,sel):
    tw,th=300,266; T=Image.new('RGBA',(tw+40,th+40),(0,0,0,0)); d=ImageDraw.Draw(T)
    d.rounded_rectangle((20,20,20+tw,20+th),radius=22,fill=(255,255,255,16),outline=(255,255,255,46),width=2)
    name,sub,_=THEMES[k]
    d.text((20+tw/2,20+206),name,font=UNB(36,900),fill=(ACC if sel else WHT)+(255,),anchor='mm')
    d.text((20+tw/2,20+244),sub,font=OSW(28,500),fill=CREAM+(205,),anchor='mm')
    if sel:
        G=Image.new('RGBA',T.size,(0,0,0,0)); dg=ImageDraw.Draw(G)
        dg.rounded_rectangle((20,20,20+tw,20+th),radius=22,outline=ACC+(255,),width=12); G=G.filter(ImageFilter.GaussianBlur(9))
        T.alpha_composite(G); d=ImageDraw.Draw(T)
        d.rounded_rectangle((20,20,20+tw,20+th),radius=22,outline=ACC+(255,),width=6)
        cx,cy,r=20+tw-34,58,23
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=ACC+(255,)); d.line([(cx-12,cy+1),(cx-3,cy+10),(cx+12,cy-8)],fill=INK+(255,),width=6)
    return T
def theme_card(b,t):
    a=life(t,TH0,TH1,0.12,0.15)
    if a<=0: return
    dy=int(lerp(-36,0,eout((t-TH0)/0.28)))
    unders={}
    x2,y2=tile_xy(2); unders[2]=b.crop((x2+20,y2+18+dy,x2+20+MW,y2+18+MH+dy))   # glass sees the frame behind the card
    oy=60; L=Image.new('RGBA',(W,TPH+2*oy),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((TPX,oy+16,TPX+TPW,oy+16+TPH),radius=30,fill=(0,0,0,175)); L=L.filter(ImageFilter.GaussianBlur(16)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((TPX,oy,TPX+TPW,oy+TPH),radius=30,fill=PANEL+(238,),outline=(84,90,98,255),width=3)
    d.text((TPX+40,oy+52),'ОФОРМЛЕНИЕ',font=UNB(50,900),fill=WHT+(255,),anchor='lm')
    bs='С 16 ДЕКАБРЯ'; fb=UNB(32,900); bw=fb.getlength(bs)+48
    d.rounded_rectangle((TPX+TPW-40-bw,oy+28,TPX+TPW-40,oy+76),radius=14,fill=ACC+(255,))
    d.text((TPX+TPW-40-bw/2,oy+53),bs,font=fb,fill=INK+(255,),anchor='mm')
    b.alpha_composite(fade_in(L,a),(0,TPY-oy+dy))
    sel=-1
    for k,(_,_,ts) in enumerate(THEMES):
        if t>=ts: sel=k
    for k in range(3):
        x,y=tile_xy(k); y+=dy
        T=tile_plate(k,sel==k).copy(); T.alpha_composite(mini_window(k,unders.get(k)),(40,38))
        al=a*(1.0 if sel<0 or sel==k else 0.62)
        sc=1.0
        if sel==k:
            p=t-THEMES[k][2]; sc=lerp(1.12,1.05,back(min(1,p/0.22))) if p<0.22 else 1.05
        if abs(sc-1)>0.004: T=scaled(T,sc)
        cx,cy=x+150,y+133
        b.alpha_composite(fade_in(T,al),(int(cx-T.width/2),int(cy-T.height/2)))

def story_graphics(b,t):
    # --- hook: 20 years of running across a PC town
    big_show(b,t,0.04,c(11)-0.05,'20 ЛЕТ',290,size=250)
    slap(b,sticker_img('ЧЕРЕЗ ВЕСЬ ГОРОД',68),540,300,t,w(11)-0.04,c(14)-0.06,rot=-3)
    # --- the phone
    pill_show(b,t,w(17)-0.04,c(22)-0.05,'L2META · НЕОФИЦИАЛЬНЫЙ СЕРВЕР',W/2,300,sc=0.56)
    slap(b,sticker_img('2 КАСАНИЯ',100),540,310,t,w(22)-0.04,c(24)-0.06,rot=-3)
    pill_show(b,t,w(24)-0.04,c(27)-0.05,'«СООБЩЕСТВО»',W/2,300,sc=0.75)
    slap(b,sticker_img('ВСЁ НА ОДНОМ ЭКРАНЕ',58),540,310,t,w(27)-0.04,c(31)-0.06,rot=-3)
    pill_show(b,t,w(31)-0.04,c(38)-0.05,'МАГАЗИН-ВИТРИНА',W/2,300,sc=0.72)
    slap(b,sticker_img('ПРИМЕРКА',100),540,310,t,w(43)-0.04,c(48)-0.06,rot=-3)
    pill_show(b,t,w(48)-0.04,c(54)-0.05,'ТЕЛЕПОРТ',W/2,300,sc=0.75)
    slap(b,sticker_img('1 КАСАНИЕ',100),540,310,t,w(55)-0.02,w(59)-0.16,rot=-3)
    slap(b,sticker_img('УЖЕ В ЛЕСУ',100),540,310,t,w(59)-0.04,c(61)-0.06,rot=3)
    pill_show(b,t,w(61)-0.04,c(68)-0.05,'БАФЕР · АВТОФАРМ',W/2,300,sc=0.72)
    pill_show(b,t,w(68)-0.04,c(76)-0.05,'КАРТЫ КАК НА ПК',W/2,300,sc=0.72)
    pill_show(b,t,w(76)-0.04,c(81)-0.05,'КНОПКИ БОЯ',W/2,300,sc=0.75)
    pill_show(b,t,w(81)-0.04,c(90)-0.05,'КОГО БИТЬ ПЕРВЫМ',W/2,300,sc=0.72)
    slap(b,sticker_img('СРАЗУ ЛЕКАРЯ',88,bg=FAIL,fg=WHT),540,310,t,w(90)-0.04,c(92)-0.06,rot=-3)
    pill_show(b,t,w(92)-0.04,c(98)-0.05,'ПРОГРЕСС',W/2,300,sc=0.75)
    slap(b,sticker_img('РАДИО В ИГРЕ',96),540,310,t,w(102)-0.04,c(106)-0.06,rot=-3)
    theme_card(b,t)
    pill_show(b,t,w(120)-0.04,c(126)-0.05,'ТА САМАЯ LINEAGE 2',W/2,300,sc=0.72)
    slap(b,sticker_img('В КАРМАНЕ',110),540,320,t,w(126)-0.04,AV0-0.06,rot=-3)

'''
cut('# ---------- l2m19 graphics: Antharas ----------','# ---------- end screen ----------',GFX)

# ---------- cover ----------
COV='''@functools.lru_cache(None)
def cover_img():
    # the real «Сообщество» window in the iPhone, the promise on top, the plate under the phone
    g=grade(load('m_comm',100),dark=0.0)
    b=blurbg(g,dark=0.72).convert('RGBA')
    put_phone(b,g,W/2,880,k=1.0)
    b.alpha_composite(vignette())
    big_line(b,'ВСЯ LINEAGE 2',250,130,(255,255,255))
    big_line(b,'В ОДНОМ МЕНЮ',420,150,ACC,stroke=12)
    S=sticker_img('НОВЫЙ ИНТЕРФЕЙС',62).rotate(-3,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(S,(int(W/2-S.width/2),int(1270-S.height/2)))
    P=scaled(pill('L2META · НЕОФИЦИАЛЬНЫЙ СЕРВЕР',PANEL,ACC),0.5)
    b.alpha_composite(P,(int(W/2-P.width/2),int(1420-P.height/2)))
    return b.convert('RGB')
'''
cut('@functools.lru_cache(None)\ndef cover_img():','def frame_at(fi):',COV)

open(DST,'w').write(s)
print('ok',len(s.splitlines()))
