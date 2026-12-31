# builds docs/projects/l2m19/b/r.py from the l2m18 renderer (brand v2 style B «Кислота», iPhone mock-up, end card v5):
# new scenes (real PC Antharas raid footage + raid bank + Markus's iPhone recording + xAI photos with real screens warped in),
# captions, Antharas graphics (boss HP panel with the raid clock, raid tiles, petrify grade, camera shake, VHS rewind), cover.
# Run: python3 mk_r19.py
SRC='/home/user/explainer-video-releases/docs/projects/l2m18/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m19/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:80]; s=s.replace(old,new)
def cut(a,b,new):
    """replace s[a-marker : b-marker) (b kept)"""
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:60],b[:60])
    i=s.index(a); j=s.index(b); assert j>i; s=s[:i]+new+s[j:]

HEAD='''# l2m19 renderer: «350 человек и 5 часов против одного дракона» — the first Antharas kill (Lineage 2 test server, summer 2004)
# and the eight students who killed the dragons in Lineage 1 (2001).
# Brand v2 (STYLE env: A ice, B acid lime (default), C neon), iPhone mock-up, captions and the end card from l2m16–l2m18 (v5, no new HeyGen).
# Footage = real PC Lineage 2: Antharas raid (l2m09 anth_v), raids/lava (l2m09 epic_h/val_h/val_drg/prison_h, l2m10 raid2),
# fields (l2m02 pc_field, l2m07 field) + Markus's own iPhone recording (b/shots/m_*: shop try-on, world map with Antharas' Lair).
# xAI stills (b/gen: night, students, vcr) are photos only; the CRT/TV screens get real footage warped in.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]

# vertical footage on a 4:3 screen: crop a 4:3 window instead of squashing the frame
swap("""        f=load(kind,i); asp=SCRSZ[name][0]/SCRSZ[name][1]*1.05; cwid=min(f.width,int(f.height*asp))
        c=f.crop(((f.width-cwid)//2,0,(f.width+cwid)//2,f.height))""",
"""        f=load(kind,i); asp=SCRSZ[name][0]/SCRSZ[name][1]*1.05; cwid=min(f.width,int(f.height*asp))
        if f.height>f.width:
            chh=int(f.width/asp); y0_=int(f.height*o.get('scr_cy',0.45)-chh/2); c=f.crop((0,y0_,f.width,y0_+chh))
        else: c=f.crop(((f.width-cwid)//2,0,(f.width+cwid)//2,f.height))""")
swap("    elif kind=='quote': c=quote_card(rel)\n","    elif kind=='vhs': c=vhs_card(rel)\n")
# petrify grade
swap("    if 'hl' in o: g=hilite(g,o['hl'],t)\n",
     "    if 'stone' in o: g=stone(g,ease((t-o['stone'][0])/(o['stone'][1]-o['stone'][0])))\n    if 'hl' in o: g=hilite(g,o['hl'],t)\n")
# camera shake on the footage (graphics stay still)
swap("        b=bf; story_graphics(b,t); draw_hero(b,t)","        b=shake_img(bf,t); story_graphics(b,t); draw_hero(b,t)")

# ---------- screens in the xAI photos ----------
cut("QUAD={'pcmon'","def homog(dst,src):",
"""QUAD={'night':_exp(((451,558),(667,586),(654,768),(443,726))),      # TL TR BR BL of the blue CRT (720x1280 original)
      'vcr':_exp(((94,334),(497,334),(498,631),(98,639)),1.02)}      # the GoldStar TV
SCRSZ={'night':(800,600),'vcr':(800,600)}                           # 4:3 content canvas before the warp
SKINZ={}
""")

# ---------- scenes ----------
SCN='''# key moments (story time)
TKILL=w(109)                               # «падает»
MAPBOX=(0.465,0.48,0.565,0.68)             # m_map: Antharas' Lair
DOLLBOX=(0.36,0.19,0.50,0.92)              # m_tryon: the doll wearing the Mithril Breastplate
SC=[
 # «Чтобы впервые убить этого дракона в Lineage 2 понадобилось» — the real Antharas raid, the dragon close
 (0.0, c(9),'anth_v','vert',V(src=15.4,z0=1.0,z1=1.12,cy=0.45,dark=0.1)),
 # «350 человек и 5 часов,» — the raid crowd
 (c(9), c(14),'epic_h','win',V(src=2.0,z0=1.0,z1=1.1,dark=0.2,tr=('flash',0.1))),
 # «а в первой Lineage его убили 8 студентов.» — 2001 PC bang (xAI photo)
 (c(14), c(22),'img:students','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.55,fx='screens',tr=('flash',0.1))),
 # «Антарас — дракон земли размером с гору.» — title over the dragon
 (c(22), c(29),'anth_v','vert',V(src=13.2,z0=1.05,z1=1.15,cy=0.4,dark=0.1,tr=('flash',0.12))),
 # «Восемь месяцев он убивал всех, кто к нему приходил.» — the dragon head over the raid, red
 (c(29), c(38),'anth_v','vert',V(src=9.6,z0=1.08,z1=1.18,cx=0.35,cy=0.3,dark=0.15,red=0.35,tr=('flashred',0.1))),
 # «Лето 2004. NCsoft» — a sunny green cave raid
 (c(38), c(42),'raid2','win',V(src=13.3,speed=0.75,z0=1.0,z1=1.1,tr=('flash',0.1))),
 # «закрывает тестовый сервер и на прощание» — the field, greying
 (c(42), c(48),'field','win',V(src=6.0,z0=1.05,z1=1.12,dark=0.2,desatramp=(w(44),w(44)+0.4),tr=('flash',0.08))),
 # «выдаёт всем максимальный уровень и лучшую броню.» — Markus's recording: shop try-on, Mithril Breastplate on the doll
 (c(48), c(55),'m_tryon','mob',V(src=0.3,z0=1.0,z1=1.06,cx=0.42,cy=0.5,hl=[(w(53)-0.06,c(55)-0.08,DOLLBOX)],tr=('flash',0.1))),
 # «В полпятого утра» — 4 a.m., a lone player at a CRT (xAI photo), the raid gathering on the screen
 (c(55), c(59),'img:night','vert',V(z0=1.0,z1=1.08,cx=0.62,cy=0.52,scr=('anth_v',0.4),tr=('flash',0.1))),
 # «у логова собираются 350 человек.» — Markus's recording: world map panning to Antharas' Lair
 (c(59), c(64),'m_map','mob',V(src=0.6,hold=c(59)+0.8,z0=1.0,z1=1.06,cx=0.52,cy=0.55,hl=[(c(59)+0.75,c(64)-0.08,MAPBOX)],tr=('flash',0.1))),
 # «Через час у дракона половина здоровья,»
 (c(64), c(70),'anth_v','vert',V(src=6.7,z0=1.0,z1=1.1,cy=0.45,tr=('flash',0.1))),
 # «но он превращает людей в камень» — petrify grade
 (c(70), c(76),'anth_v','vert',V(src=0.3,z0=1.05,z1=1.12,cy=0.55,stone=(w(75)-0.1,w(75)+0.35),tr=('flash',0.08))),
 # «и хвостом раскидывает десятки.» — raid hall, camera shake
 (c(76), c(80),'epic_h','win',V(src=8.0,z0=1.05,z1=1.15,dark=0.15,tr=('flash',0.08))),
 # «Рейд тает, Антарас лечится.» — dark hall, raid tiles greying
 (c(80), c(84),'prison_h','win',V(src=3.0,z0=1.0,z1=1.1,dark=0.2,desat=0.25,tr=('flash',0.08))),
 # «Первая попытка — провал,»
 (c(84), c(88),'anth_v','vert',V(src=12.0,z0=1.08,z1=1.0,cy=0.45,dark=0.3,desatramp=(w(87)-0.05,w(87)+0.2),tr=('flash',0.08))),
 # «никто не уходит.»
 (c(88), c(91),'raid2','win',V(src=32.0,z0=1.0,z1=1.08,dark=0.2,tr=('flash',0.08))),
 # «Второй заход.»
 (c(91), c(93),'anth_v','vert',V(src=1.0,z0=1.1,z1=1.16,cy=0.5,tr=('flash',0.12))),
 # «На последних процентах он дышит лавой,» — lava, fire flash on «лавой»
 (c(93), c(99),'val_h','win',V(src=1.0,z0=1.0,z1=1.12,red=0.15,tr=('flash',0.08))),
 # «почти 10 000 урона за раз.»
 (c(99), c(105),'val_h','win',V(src=9.0,z0=1.05,z1=1.15,red=0.25,tr=('flashred',0.1))),
 # «Около десяти утра Антарас падает.» — slow motion, freeze + white flash on «падает»
 (c(105), c(110),'anth_v','vert',V(src=15.0,speed=0.6,hold=TKILL,z0=1.0,z1=1.12,cy=0.42,dkramp=(TKILL+0.5,TKILL+1.4),tr=('flash',0.1))),
 # «На полу 620 миллионов адены.» — HERO counter + coin rain over the raid, gold
 (c(110), c(115),'epic_h','win',V(src=5.0,z0=1.0,z1=1.1,gold=0.45,dark=0.1,tr=('flash',0.12))),
 # «На обычных серверах это повторили только через 8 месяцев,»
 (c(115), c(122),'raid2','win',V(src=15.6,speed=0.6,z0=1.0,z1=1.1,dark=0.15,tr=('flash',0.1))),
 # «тысячей человек.»
 (c(122), c(126),'epic_h','win',V(src=4.0,z0=1.05,z1=1.15,dark=0.15,tr=('flash',0.08))),
 # «А в первой Lineage разработчики уверяли — драконов не убить.» — a dragon in the lava, grey
 (c(126), c(136),'val_drg','win',V(src=2.0,z0=1.0,z1=1.12,dark=0.3,desat=0.45,tr=('flash',0.1))),
 # «В 2001-м их убили 8 студентов.» — the PC bang again, closer
 (c(136), c(143),'img:students','vert',V(z0=1.1,z1=1.2,cx=0.55,cy=0.5,fx='screens',tr=('flash',0.1))),
 # «Они 20 раз пересмотрели запись боя и нашли слабое место.» — the fight on a VHS tape: rewind ×20, play, pause, red circle
 (c(143), AV0+DROP+0.05,'img:vcr','vert',V(z0=1.0,z1=1.16,cx=0.4,cy=0.36,scr=('vhs',0.0),tr=('flash',0.1))),
]
'''
cut('# key moments (story time)\n','\n# ---------- iPhone mock-up',SCN)

# ---------- captions ----------
CAP='''KEY={'впервые','350','5','8','студентов','антарас','гору','восемь','2004','максимальный','броню','полпятого','половина','камень',
     'провал','второй','лавой','10','падает','тысячей','2001','20','слабое'}
DISP={6:'Lineage 2',7:None,17:'Lineage',40:'NCsoft',41:None,48:'выдаёт',56:'полпятого',57:None,114:'адены.',124:'тысячей',129:'Lineage'}
DISPC={}
HIDE=[]
'''
cut('KEY={',"\ndef build_groups():",CAP)
swap("HERO=[(w(108)-0.04,c(113)-0.02,'count',(700,'человек в день',0.9,'ДО '))]\n",
     "HERO=[(w(22)-0.04,c(25)-0.02,'title',('АНТАРАС',None,None)),\n      (w(112)-0.06,c(115)-0.02,'count',(620000000,'адены на полу',1.0,''))]\n")

# ---------- l2m19 graphics ----------
GFX='''# ---------- l2m19 graphics: Antharas ----------
WHT=(255,255,255); FAIL=(214,46,40); HEAL=(60,220,90)
def flash_over(b,t,ts,col=(255,60,50),amax=0.55,dur=0.28):
    u=t-ts
    if 0<=u<dur: b.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*amax*(1-u/dur)**1.5),)))

# --- camera shake on the footage: tail swipes, lava breath, the kill
SHAKES=[(w(77)+0.1,22),(w(78)+0.12,18),(w(97)+0.05,14),(w(109),26)]
def shake_img(b,t):
    dx=dy=0.0
    for ts,amp in SHAKES:
        u=t-ts
        if 0<=u<0.6: e=amp*math.exp(-u*8); dx+=e*math.sin(u*58); dy+=e*0.6*math.cos(u*47)
    if abs(dx)<0.5 and abs(dy)<0.5: return b
    s_=1.04; bb=b.resize((int(W*s_),int(H*s_)),Image.BILINEAR)
    x0=(bb.width-W)/2-dx; y0=(bb.height-H)/2-dy
    return bb.crop((int(x0),int(y0),int(x0)+W,int(y0)+H))

# --- petrify: grey-blue stone grade
def stone(g,q):
    if q<=0: return g
    a=np.asarray(g).astype(np.float32); L=a.mean(2,keepdims=True)
    st=np.clip((L-128)*1.25+128,0,255)*np.array([0.9,0.95,1.04],np.float32)+6
    return Image.fromarray(np.clip(a*(1-q)+st*q,0,255).astype(np.uint8))

# --- hook: typed announcement (reused for the Lineage 1 developers)
def announce(b,t,t0,t1,y,who,msg,msize=64):
    a=life(t,t0,t1,0.1)
    if a<=0: return
    pw,ph=980,190; x0=(W-pw)//2
    P=Image.new('RGBA',(W,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,48,x0+pw,48+ph),radius=22,fill=(0,0,0,170)); P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,40,x0+pw,40+ph),radius=22,fill=(9,11,8,236),outline=ACC+(255,),width=3)
    d.text((x0+38,40+44),who,font=OSW(44,600),fill=ACC+(255,),anchor='lm')
    n=int(len(msg)*min(1,max(0,(t-t0-0.15)/0.55)))
    s_=msg[:n]+('|' if (n<len(msg) or int(t*3)%2==0) else '')
    d.text((x0+38,40+128),s_,font=UNB(msize,900),fill=WHT+(255,),anchor='lm')
    p=eout((t-t0)/0.25)
    b.alpha_composite(fade_in(P,a),(0,int(y-P.height/2+lerp(30,0,p))))

# --- boss panel: Antharas HP + the raid clock (times from the 2004 report: 4:30 gathering, ~5:30 half HP,
#     6:45 a quarter, 8:20 second attempt, ~9:50 the kill)
BPY=262
HPK=[(0,100),(w(65),100),(w(69)+0.3,50),(w(72),46),(c(80),25),(w(82)-0.1,25),(w(84)-0.1,55),(w(91)+0.1,55),(w(91)+0.4,50),
     (w(92)+0.1,50),(w(95)+0.2,4),(w(108)+0.05,3),(TKILL+0.02,0)]
CLK=[(0,'04:30'),(w(64)+0.02,'05:30'),(w(80)-0.02,'06:45'),(w(91)-0.02,'08:20'),(w(105)-0.02,'09:50')]
def hp_at(t):
    for (t0,v0),(t1,v1) in zip(HPK,HPK[1:]):
        if t<t1: return v0 if t<t0 else lerp(v0,v1,ease((t-t0)/max(1e-3,t1-t0)))
    return HPK[-1][1]
def clock_icon(d,cx,cy,r,hh,mm,col):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=col,width=4)
    for ang,ln,wd in ((math.radians((hh%12+mm/60)*30-90),r*0.5,5),(math.radians(mm*6-90),r*0.78,4)):
        d.line((cx,cy,cx+math.cos(ang)*ln,cy+math.sin(ang)*ln),fill=col,width=wd)
def boss_panel(b,t):
    t0=w(55)-0.06; t1=c(110)+0.1
    a=life(t,t0,t1,0.15,0.2)
    if a<=0: return
    pw,ph=960,160; x0=(W-pw)//2; oy=40
    P=Image.new('RGBA',(W,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,oy+10,x0+pw,oy+10+ph),radius=26,fill=(0,0,0,170)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    hp=hp_at(t); gh=max(hp,hp_at(t-0.35)); heal=w(82)-0.1<=t<w(84); dead=hp<=0.01
    d.rounded_rectangle((x0,oy,x0+pw,oy+ph),radius=26,fill=PANEL+(236,),outline=(FAIL if dead else (90,96,104))+(255,),width=4)
    fn=UNB(46,900); d.text((x0+34,oy+46),'АНТАРАС',font=fn,fill=WHT+(255,),anchor='lm')
    d.text((x0+34+fn.getlength('АНТАРАС')+18,oy+50),'дракон земли',font=OSW(34,500),fill=CREAM+(190,),anchor='lm')
    cur=[(ts,s_) for ts,s_ in CLK if t>=ts]; tc,sv=cur[-1]; prev=cur[-2][1] if len(cur)>1 else None
    u=t-tc; fm=MONO(50,800); cx_=x0+pw-34; q=eout(u/0.22) if (prev and u<0.22) else 1.0
    if q<1: d.text((cx_,oy+46-34*q),prev,font=fm,fill=CREAM+(int(255*(1-q)),),anchor='rm')
    d.text((cx_,oy+46+34*(1-q)),sv,font=fm,fill=(ACC if u<0.6 and prev else CREAM)+(int(255*q),),anchor='rm')
    hh,mm=map(int,sv.split(':')); clock_icon(d,cx_-fm.getlength('00:00')-34,oy+46,20,hh,mm,CREAM+(255,))
    bx0,bx1,by=x0+34,x0+pw-34,oy+94; ww=bx1-bx0-8
    low=hp<10 and not dead and int(t*6)%2==0
    d.rounded_rectangle((bx0,by,bx1,by+42),radius=12,fill=(0,0,0,215),outline=((255,90,80) if low else (120,126,134))+(255,),width=3 if low else 2)
    if gh>hp+0.2: d.rounded_rectangle((bx0+4,by+4,bx0+4+ww*gh/100,by+38),radius=9,fill=(255,236,220,210))
    if hp>0.3: d.rounded_rectangle((bx0+4,by+4,bx0+4+ww*hp/100,by+38),radius=9,fill=(HEAL if heal else FAIL)+(255,))
    d.text((bx1-14,by+21),f'{int(math.ceil(hp-1e-6))}%',font=MONO(32,800),fill=WHT+(255,),anchor='rm')
    p=eout((t-t0)/0.25)
    b.alpha_composite(fade_in(P,a),(0,int(BPY-ph/2-oy+lerp(-40,0,p))))
    if heal:   # «+HP» pulses in the empty part of the bar, right of the fill
        k=(t-(w(82)-0.1))%0.5/0.5; L,_=text_layer('+HP',UNB(34,900),HEAL+(255,),stroke=4,sfill=(0,0,0),shadow=False,pad=6)
        b.alpha_composite(fade_in(L,0.45+0.55*math.sin(k*math.pi)),(int(bx0+ww*hp/100+30),int(BPY+35-L.height/2)))

# --- «рейд тает»: party tiles going grey
_rg=random.Random(77); DIE=[w(80)-0.05+_rg.uniform(0,1.1) if _rg.random()<0.66 else 99 for _ in range(40)]
def raid_tiles(b,t,t0,t1):
    a=life(t,t0,t1,0.1)
    if a<=0: return
    cols,sz,gap=20,36,8; tw_=cols*sz+(cols-1)*gap; x0=(W-tw_)//2; y0=376
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((x0-22,y0-14,x0+tw_+22,y0+2*sz+gap+14),radius=18,fill=(0,0,0,int(170*a)))
    for k in range(40):
        x=x0+(k%cols)*(sz+gap); y=y0+(k//cols)*(sz+gap); u=t-DIE[k]
        col=(64,68,74) if u>=0 else ACC
        if 0<=u<0.12: col=(255,80,70)
        d.rounded_rectangle((x,y,x+sz,y+sz),radius=8,fill=col+(int(255*a),))
    b.alpha_composite(L)

# --- the VHS tape on the TV: rewind ×20, play, pause, the weak spot circled
VHS_PT=(0.72,0.36)          # the dragon's head in the paused frame (anth_v 16.8 s)
def vhs_src(t):
    tr=w(144)-0.04; tp=w(148)-0.05; tz=w(150)-0.05
    if t<tr: return 'PLAY',14.6+(t-c(143))
    if t<tp: return 'REW',18.4-((t-tr)*7.0)%3.4
    if t<tz: return 'PLAY',16.8-(tz-t)
    return 'PAUSE',16.8
def vhs_card(rel):
    t=c(143)+rel; mode,src=vhs_src(t)
    i=max(1,min(475,int(src*FPS)+1)); f=load('anth_v',i)
    y0=int(f.height*0.40-405); c_=f.crop((0,y0,1080,y0+810)).resize((800,600),Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.1))
    a=np.asarray(c_).astype(np.float32)*1.2
    a[...,0]=np.roll(a[...,0],4,axis=1); a[...,2]=np.roll(a[...,2],-3,axis=1)
    a[::3]*=0.8
    rng=np.random.default_rng(int(t*25)); a+=rng.normal(0,7,a.shape[:2])[...,None]
    if mode=='REW':
        for k in range(3):
            y=int((t*900+k*230)%600); hh=min(16,600-y)
            a[y:y+hh]=a[y:y+hh]*0.35+rng.uniform(120,235,(hh,800,1))
            y2=min(599,y+16); a[y2:y2+40]=np.roll(a[y2:y2+40],int(rng.uniform(15,40)),axis=1)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
    col=(236,255,236,255); sh=(0,0,0,200); x,y=40,44
    def tri(x,y,dirn):
        pts=[(x,y-20),(x,y+20),(x+34*dirn,y)] if dirn>0 else [(x+34,y-20),(x+34,y+20),(x,y)]
        d.polygon([(px+3,py+3) for px,py in pts],fill=sh); d.polygon(pts,fill=col)
    if mode=='REW': tri(x,y,-1); tri(x+36,y,-1); lab='REW'; lx=x+92
    elif mode=='PLAY': tri(x,y,1); lab='PLAY'; lx=x+52
    else:
        for xx in (x,x+20): d.rectangle((xx+3,y-17,xx+14,y+23),fill=sh); d.rectangle((xx,y-20,xx+11,y+20),fill=col)
        lab='PAUSE'; lx=x+52
    fo=MONO(44,700); d.text((lx+3,y+3),lab,font=fo,fill=sh,anchor='lm'); d.text((lx,y),lab,font=fo,fill=col,anchor='lm')
    if mode=='PAUSE' and t>=w(151)-0.1:
        cx,cy=VHS_PT[0]*800,VHS_PT[1]*600
        draw_stroke(im,circle_pts(cx,cy,120,92,5),eout((t-(w(151)-0.1))/0.4),(255,52,44),12,t)
    return im.convert('RGB')

# --- «пересмотрели 20 раз»: counter ticks
RW_T=[w(144)-0.04+k*(w(147)+0.2-(w(144)-0.04))/19 for k in range(20)]
def rewatch(b,t):
    if t<RW_T[0]: return
    n=sum(t>=x for x in RW_T)
    slap(b,sticker_img(f'ПЕРЕСМОТР ×{n}',84),540,300,t,RW_T[0],AV0-0.06,rot=-3)

def story_graphics(b,t):
    # --- hook
    big_show(b,t,0.04,c(9)-0.05,'ПЕРВОЕ УБИЙСТВО',260,88,col=WHT)
    slap(b,sticker_img('350 ЧЕЛОВЕК',84),540,250,t,w(9)-0.04,c(14)-0.06,rot=-3)
    slap(b,sticker_img('5 ЧАСОВ',84,bg=FAIL,fg=WHT),560,400,t,w(12)-0.04,c(14)-0.06,rot=4)
    pill_show(b,t,w(16)-0.06,c(22)-0.05,'LINEAGE 1',W/2,230,sc=0.7)
    slap(b,sticker_img('8 СТУДЕНТОВ',96),540,400,t,w(20)-0.04,c(22)-0.06,rot=-3)
    # --- the dragon
    slap(b,sticker_img('8 МЕСЯЦЕВ',96,bg=FAIL,fg=WHT),540,1050,t,w(29)-0.04,c(38)-0.06,rot=-3)
    # --- the test server
    pill_show(b,t,w(38)-0.04,c(42)-0.05,'ЛЕТО · 2004',W/2,300,sc=0.75)
    pop_show(b,t,c(42)+0.04,c(48)-0.05,card_img('ТЕСТОВЫЙ СЕРВЕР','NCsoft · Корея',(24,28,34),WHT,tsize=66),W/2,300)
    stamp_show(b,t,w(44)+0.04,c(48)-0.05,'ЗАКРЫТ',774,RED,130,rot=-7)
    pill_show(b,t,w(50)-0.06,c(55)-0.05,'УРОВЕНЬ 75 — ВСЕМ',W/2,280,sc=0.72)
    slap(b,sticker_img('ЛУЧШАЯ БРОНЯ',84),540,420,t,w(53)-0.04,c(55)-0.06,rot=-3)
    # --- the raid
    boss_panel(b,t)
    slap(b,sticker_img('350 ЧЕЛОВЕК',84),540,430,t,w(62)-0.04,c(64)-0.06,rot=-3)
    slap(b,sticker_img('ОКАМЕНЕНИЕ',84,bg=(150,156,166),fg=INK),540,430,t,w(75)-0.04,c(76)-0.06,rot=-3)
    flash_over(b,t,w(77)+0.1,col=(255,255,255),amax=0.35,dur=0.2)
    flash_over(b,t,w(78)+0.12,col=(255,255,255),amax=0.3,dur=0.2)
    raid_tiles(b,t,c(80)+0.02,c(84)-0.05)
    stamp_show(b,t,w(87)-0.02,c(88)-0.05,'ПРОВАЛ',900,RED,140,rot=-7)
    slap(b,sticker_img('ВТОРОЙ ЗАХОД',84),540,415,t,w(91)-0.04,c(99)-0.06,rot=-3)
    flash_over(b,t,w(97)+0.05,col=(255,130,30),amax=0.6,dur=0.4)
    slap(b,sticker_img('≈10 000 УРОНА',88,bg=FAIL,fg=WHT),540,415,t,w(100)-0.04,c(105)-0.06,rot=-3)
    flash_over(b,t,TKILL,col=(255,255,255),amax=0.85,dur=0.35)
    stamp_show(b,t,TKILL+0.05,c(110)-0.05,'ПОВЕРЖЕН',830,ACC,120,rot=-6)
    coin_rain(b,t,w(112)-0.1,c(115)-0.05)
    # --- live servers
    pill_show(b,t,w(116)-0.04,c(122)-0.05,'ОБЫЧНЫЕ СЕРВЕРЫ',W/2,300,sc=0.72)
    slap(b,sticker_img('8 МЕСЯЦЕВ СПУСТЯ',66,bg=FAIL,fg=WHT),540,280,t,w(122)-0.04,c(126)-0.06,rot=-3)
    slap(b,sticker_img('1000 ЧЕЛОВЕК',84),560,420,t,w(124)-0.04,c(126)-0.06,rot=3)
    # --- Lineage 1, 2001
    announce(b,t,w(130)-0.06,c(136)-0.05,300,'РАЗРАБОТЧИКИ LINEAGE 1:','«ДРАКОНОВ НЕ УБИТЬ»',msize=54)
    pill_show(b,t,w(137)-0.04,c(143)-0.05,'КОРЕЯ · 2001',W/2,230,sc=0.7)
    slap(b,sticker_img('8 СТУДЕНТОВ',96),540,400,t,w(141)-0.04,c(143)-0.06,rot=-3)
    rewatch(b,t)

'''
cut('# ---------- l2m18 graphics: Akirus / DK ----------','# ---------- end screen ----------',GFX)

# ---------- cover ----------
COV='''@functools.lru_cache(None)
def cover_img():
    # the dragon (real raid footage, brightened) sits in the middle, the promise is on the dark top, the twist on the empty ground
    g=ImageEnhance.Brightness(grade(load('anth_v',int(16.8*FPS)+1),dark=0.0)).enhance(1.45)
    b=blurbg(g,dark=0.75).convert('RGBA'); oy=430
    b.paste(g.crop((0,0,W,H-oy)),(0,oy))
    sh=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(300): d.line((0,y,W,y),fill=(0,0,0,int(235*(1-y/300)**1.5)))
    b.alpha_composite(sh,(0,oy)); b.alpha_composite(vignette())
    big_line(b,'350 ЧЕЛОВЕК',200,128,(255,255,255))
    big_line(b,'5 ЧАСОВ',370,170,ACC,stroke=12)
    big_line(b,'1 ДРАКОН',540,128,(255,255,255))
    S=sticker_img('А УБИЛИ 8 СТУДЕНТОВ',58,bg=FAIL,fg=WHT).rotate(-3,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(S,(int(W/2-S.width/2),int(1450-S.height/2)))
    return b.convert('RGB')
'''
cut('@functools.lru_cache(None)\ndef cover_img():','def frame_at(fi):',COV)

open(DST,'w').write(s)
print('ok',len(s.splitlines()))
