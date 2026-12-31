# builds docs/projects/l2m18/b/r.py from the l2m17 renderer (brand v2 style B «Кислота», iPhone mock-up, end card v5):
# new scenes (PC footage + Markus's iPhone recording + xAI photos with real screens warped in), captions, Akirus/DK graphics, cover.
# Run: python3 mk_r18.py
SRC='/home/user/explainer-video-releases/docs/projects/l2m17/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m18/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:80]; s=s.replace(old,new)
def cut(a,b,new):
    """replace s[a-marker : b-marker) (b kept)"""
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:60],b[:60])
    i=s.index(a); j=s.index(b); assert j>i; s=s[:i]+new+s[j:]

HEAD='''# l2m18 renderer: «Первый в мире максимальный уровень — и он выбрал зло» — Akirus and the DK clan (Bartz server, Korea 2003–2006).
# Brand v2 (STYLE env: A ice, B acid lime (default), C neon), iPhone mock-up, captions and the end card from l2m16/l2m17 (v5, no new HeyGen).
# Footage = PC Lineage 2 from earlier videos (l2m07 castle/walls/throne/field/town, l2m02 pc_castle/pc_gate, l2m08 arch_boom/mage_fire,
# l2m09 epic_h/pvp_h/val_drg/val_h, l2m10 raid2) + Markus's own iPhone recording (b/shots/m_*: Talking Island, loading, NPC taxes).
# xAI stills (b/gen: seoul, pcmon, forum, dawn) are photos only; the CRT screens get real footage / a designed post warped in.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]

swap("os.path.abspath(B+'../../l2m08/b/shots')+'/']",
     "os.path.abspath(B+'../../l2m08/b/shots')+'/',os.path.abspath(B+'../../l2m02/b/shots')+'/']")
swap("G12=B+'gen/'                      # xAI grok-imagine-image stills (720x1280)",
     "G12=B+'gen/'                      # xAI grok-imagine-image-2.0 stills (720x1280)")

# scene options: hold (freeze at t), redramp (red + grey ramp)
swap("        rel=t-t0; src=o.get('src',0.0)\n",
     "        rel=t-t0; src=o.get('src',0.0)\n        if 'hold' in o: rel=min(rel,o['hold']-t0)\n")
swap("    g=grade(im,red=o.get('red',0.0),desat=desat,dark=dk,gold=o.get('gold',0.0))",
     "    rd=o.get('red',0.0)\n    if 'redramp' in o:\n        a,b_=o['redramp']; q_=ease((t-a)/(b_-a)); rd=max(rd,0.8*q_); desat=max(desat,0.55*q_)\n"
     "    g=grade(im,red=rd,desat=desat,dark=dk,gold=o.get('gold',0.0))")
swap("    if kind=='meta': c=meta_splash(i)\n",
     "    if kind=='meta': c=meta_splash(i)\n    elif kind=='quote': c=quote_card(rel)\n")

# ---------- screens in the xAI photos ----------
swap("""QUAD={'metro':((112,493),(591,460),(616,719),(152,766)),      # TL TR BR BL of the lit display
      'l2title':((77,579),(352,537),(549,1001),(185,1080))}
SCRSZ={'metro':(1000,540),'l2title':(700,1400)}                # content canvas before the warp
SKINZ={'metro':[((90,630),(200,630),(205,800),(90,800)),((535,585),(660,585),(660,700),(535,700))]}  # thumbs over the glass""",
"""def _exp(q,f=1.03):   # CRT glass is bulged with rounded corners: grow the detected quad a little so no blue/white rim shows
    cx=sum(p_[0] for p_ in q)/4; cy=sum(p_[1] for p_ in q)/4
    return tuple((cx+(x-cx)*f,cy+(y-cy)*f) for x,y in q)
QUAD={'pcmon':_exp(((447,436),(703,466),(679,699),(435,651))),      # TL TR BR BL of the blue CRT (pcmon_a)
      'forum':_exp(((183,400),(541,395),(537,665),(190,689)),1.025)} # white CRT (forum_b)
SCRSZ={'pcmon':(800,600),'forum':(800,600)}                         # 4:3 content canvas before the warp
SKINZ={}""")

# ---------- scenes ----------
SCN='''# key moments (story time)
TDIE=w(51)                                 # «умер» — entered Akirus's zone
TKILL=w(106)-0.02                          # «на входе в игру» — killed on the loading screen
TAXBOX=(0.505,0.685,0.735,0.80)            # m_tax: «Узнать о Владельце замка и налогах»
LVBOX=(0.18,0.0,0.245,0.062)               # m_island: «ур. 8» in the HUD
SC=[
 # «Первый человек в мире, прокачавший в Lineage 2 максимальный уровень,» — the big raid hall
 (0.0, c(10),'epic_h','win',V(src=0.5,z0=1.0,z1=1.12,dark=0.25)),
 # «сам выбрал стать злодеем.» — mass PvP, red
 (c(10), c(14),'pvp_h','win',V(src=1.0,z0=1.05,z1=1.15,dark=0.15,red=0.45,tr=('flashred',0.12))),
 # «И потом признался в этом всему серверу.» — the throne hall + a server announcement
 (c(14), c(21),'throne','win',V(src=0.0,speed=0.95,z0=1.0,z1=1.1,dark=0.25,tr=('flash',0.1))),
 # «Корея, 2003.» — a rainy Korean street at night (xAI photo)
 (c(21), c(23),'img:seoul','vert',V(z0=1.0,z1=1.06,tr=('flash',0.1))),
 # «Акирус первым упирается в потолок — 70 уровень.» — PC bang, real L2 raid footage on the CRT, level meter
 (c(23), c(30),'img:pcmon','vert',V(z0=1.0,z1=1.12,cx=0.62,cy=0.4,scr=('mage_fire',0.3),tr=('flash',0.1))),
 # «Потолок поднимают до 75, он берёт его за 52 дня.»
 (c(30), c(40),'arch_boom','win',V(src=3.2,z0=1.05,z1=1.15,dark=0.25,tr=('flash',0.1))),
 # «Лучший спот в Долине Драконов прозвали „зоной Акируса“.» — lava + the red dragon
 (c(40), c(48),'val_drg','win',V(src=0.2,z0=1.0,z1=1.12,dark=0.15,tr=('flash',0.1))),
 # «Зашёл без спроса — умер.» — PvP on the green; red flash + grey on «умер»
 (c(48), c(52),'pvp_h','win',V(src=9.4,z0=1.05,z1=1.15,dark=0.2,desatramp=(TDIE,TDIE+0.25),tr=('flash',0.08))),
 # «Потом он возглавил клан DK.» — siege crowd at the castle
 (c(52), c(57),'castle','win',V(src=1.5,z0=1.0,z1=1.1,dark=0.25,tr=('flash',0.1))),
 # «Клан держал замки сервера Бартц» — castle walls
 (c(57), c(63),'walls','win',V(src=2.2,z0=1.05,z1=1.12,dark=0.2,tr=('flash',0.08))),
 # «и поднял налоги в лавках.» — Markus's recording: merchant Iria, «Узнать о Владельце замка и налогах»
 (c(63), c(67),'m_tax','mob',V(src=0.1,z0=1.0,z1=1.06,cx=0.55,cy=0.6,hl=[(w(64)-0.06,c(67)-0.08,TAXBOX)],tr=('flash',0.1))),
 # «Против них поднялся весь сервер,» — the crowd on the field
 (c(67), c(72),'field','win',V(src=4.5,z0=1.0,z1=1.1,dark=0.2,tr=('flash',0.1))),
 # «даже новички в стартовых шмотках.» — Markus's recording: a level-8 character in starter gear on Talking Island
 (c(72), c(77),'m_island','mob',V(src=6.6,z0=1.0,z1=1.05,cx=0.35,cy=0.3,hl=[(w(73)-0.04,c(77)-0.08,LVBOX)],tr=('flash',0.1))),
 # «Они взяли главный замок — Аден.» — the siege
 (c(77), c(83),'pc_castle','win',V(src=1.0,z0=1.0,z1=1.12,dark=0.15,gold=0.25,tr=('flash',0.1))),
 # «Но победители перессорились из-за добычи,» — the town crowd, grey
 (c(83), c(90),'town','win',V(src=3.0,z0=1.05,z1=1.15,dark=0.3,desat=0.3,tr=('flash',0.08))),
 # «и DK вернули всё.» — the throne hall again, red
 (c(90), c(93),'throne','win',V(src=1.0,z0=1.08,z1=1.16,dark=0.2,red=0.35,tr=('flashred',0.12))),
 # «И объявили охоту.» — red PvP
 (c(93), c(96),'pvp_h','win',V(src=5.4,z0=1.05,z1=1.15,dark=0.2,red=0.5,tr=('flashred',0.1))),
 # «Того, кто воевал против них,» — dark gate, figures in the blue light; red reticles lock on
 (c(96), c(101),'pc_gate','win',V(src=0.6,z0=1.05,z1=1.15,dark=0.25,desat=0.3,tr=('flash',0.08))),
 # «убивали прямо на входе в игру —» — Markus's recording: teleport -> «Идёт загрузка…» -> red, frozen (stops before his spawn)
 (c(101), c(108),'m_load','mob',V(src=0.05,speed=0.75,hold=TKILL,redramp=(TKILL,TKILL+0.2),tr=('flash',0.1))),
 # «до 700 человек в день.» — HERO counter over the raid crowd
 (c(108), c(113),'raid2','win',V(src=20.0,z0=1.0,z1=1.1,dark=0.3,red=0.4,tr=('flashred',0.1))),
 # «В 2006-м Акирус сам распустил клан» — an empty PC bang at dawn (xAI photo)
 (c(113), c(121),'img:dawn','vert',V(z0=1.0,z1=1.1,cx=0.6,cy=0.5,tr=('flash',0.12))),
 # «и сказал: „Все стремятся к добру, а мы выбрали зло.“» — CRT at night, the post types in
 (c(121), c(130),'img:forum','vert',V(z0=1.0,z1=1.22,cx=0.5,cy=0.3,scr=('quote',0.0),tr=('flash',0.1))),
 # «Без зла добро не сияло бы так ярко.» — gold
 (c(130), c(138),'val_h','win',V(src=2.0,z0=1.0,z1=1.1,gold=0.45,tr=('flash',0.1))),
 # «Мы были злом — и лучшим боевым кланом Lineage 2.» — the raid hall, gold; the avatar card drops onto it
 (c(138), AV0+DROP+0.05,'epic_h','win',V(src=6.0,z0=1.05,z1=1.15,gold=0.35,dark=0.05,tr=('flash',0.1))),
]
'''
cut('# key moments (story time)\n','\n# ---------- iPhone mock-up',SCN)

# ---------- captions ----------
CAP='''KEY={'первый','максимальный','злодеем','корея','2003','70','75','52','акируса','умер','dk','налоги','новички','аден',
     '700','зло','злом','лучшим'}
DISP={6:'Lineage 2',7:None,35:'берёт',48:'Зашёл',56:'DK.',61:'Бартц',85:'перессорились',90:'DK',92:'всё.',
      122:'«Все',145:'Lineage 2.»',146:None}
DISPC={}
HIDE=[]
'''
cut('KEY={',"\ndef build_groups():",CAP)
swap("HERO=[]\n","HERO=[(w(108)-0.04,c(113)-0.02,'count',(700,'человек в день',0.9,'ДО '))]\n")

# ---------- l2m18 graphics ----------
GFX='''# ---------- l2m18 graphics: Akirus / DK ----------
WHT=(255,255,255); FAIL=(214,46,40); DKR=(150,18,22)
@functools.lru_cache(None)
def shadow_plate(w_,h_,amax=170):
    yy,xx=np.mgrid[0:h_,0:w_]; dd=np.sqrt(((xx-w_/2)/(w_/2))**2+((yy-h_/2)/(h_/2))**2)
    P=Image.new('RGBA',(w_,h_),(0,0,0,255)); P.putalpha(Image.fromarray((np.clip(1-dd,0,1)**1.2*amax).astype(np.uint8))); return P
def flash_over(b,t,ts,col=(255,60,50),amax=0.55,dur=0.28):
    u=t-ts
    if 0<=u<dur: b.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*amax*(1-u/dur)**1.5),)))

# --- hook: server announcement (typed)
def announce(b,t,t0,t1,y,who,msg):
    a=life(t,t0,t1,0.1)
    if a<=0: return
    pw,ph=980,190; x0=(W-pw)//2
    P=Image.new('RGBA',(W,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,48,x0+pw,48+ph),radius=22,fill=(0,0,0,170)); P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,40,x0+pw,40+ph),radius=22,fill=(9,11,8,236),outline=ACC+(255,),width=3)
    d.text((x0+38,40+44),who,font=OSW(44,600),fill=ACC+(255,),anchor='lm')
    n=int(len(msg)*min(1,max(0,(t-t0-0.15)/0.55)))
    s_=msg[:n]+('|' if (n<len(msg) or int(t*3)%2==0) else '')
    d.text((x0+38,40+128),s_,font=UNB(64,900),fill=WHT+(255,),anchor='lm')
    p=eout((t-t0)/0.25)
    b.alpha_composite(fade_in(P,a),(0,int(y-P.height/2+lerp(30,0,p))))

# --- Korea: Akirus's level meter (69 -> 70 cap; cap raised to 75; 71..75 in 52 days)
LVY=290
def lvl_state(t):
    t70=w(28)-0.04; tcap=w(33)-0.04; st=[w(35)-0.04+k*0.15 for k in range(5)]; ta=w(23)-0.06
    if t<t70: return 69,70,0.12+0.86*ease((t-ta)/(t70-ta)),None
    cap=70 if t<tcap else 75
    done=[x for x in st if t>=x]; lv=70+len(done); last=done[-1] if done else t70
    if lv>=cap: xp=1.0
    else: xp=min(1.0,(t-last)/0.15) if done else 0.0
    return lv,cap,xp,last
def lvl_meter(b,t):
    t0=w(23)-0.06; t1=c(40)-0.06
    a=life(t,t0,t1,0.12,0.15)
    if a<=0: return
    lv,cap,xp,last=lvl_state(t)
    pw,ph=880,230; x0=(W-pw)//2; y0=LVY-ph//2
    P=Image.new('RGBA',(W,ph+90),(0,0,0,0)); d=ImageDraw.Draw(P); oy=45
    d.rounded_rectangle((x0,oy+10,x0+pw,oy+10+ph),radius=28,fill=(0,0,0,170)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    mx=lv>=cap
    d.rounded_rectangle((x0,oy,x0+pw,oy+ph),radius=28,fill=PANEL+(236,),outline=(ACC if mx else (90,96,104))+(255,),width=4)
    d.text((x0+150,oy+42),'УРОВЕНЬ',font=OSW(36,600),fill=CREAM+(220,),anchor='mm')
    L,_=text_layer(str(lv),UNB(132,900),WHT+(255,),pad=6,shadow=False)
    if mx: L=gold_fill(L,t,phase=0.1)
    pk=1.0
    if last is not None and t-last<0.22: pk=lerp(1.28,1.0,eout((t-last)/0.22))
    L=scaled(L,pk); P.alpha_composite(L,(int(x0+150-L.width/2),int(oy+138-L.height/2)))
    d.text((x0+300,oy+52),'АКИРУС',font=UNB(50,900),fill=WHT+(255,),anchor='lm')
    d.text((x0+300,oy+112),f'ПОТОЛОК: {cap}',font=OSW(46,650),fill=(ACC if mx else CREAM)+(255,),anchor='lm')
    bx0,bx1,by=x0+300,x0+pw-44,oy+160
    d.rounded_rectangle((bx0,by,bx1,by+34),radius=17,fill=(0,0,0,200),outline=(120,126,134,255),width=2)
    if xp>0: d.rounded_rectangle((bx0+5,by+5,bx0+5+(bx1-bx0-10)*xp,by+29),radius=12,fill=ACC+(255,))
    if mx and int(t*4)%2==0: d.text((bx1,by-28),'MAX',font=UNB(34,900),fill=ACC+(255,),anchor='rm')
    p=eout((t-t0)/0.25)
    b.alpha_composite(fade_in(P,a),(0,int(y0-oy+lerp(-40,0,p))))

# --- Dragon Valley sign
@functools.lru_cache(None)
def hazard_img(s,size=72):
    f=UNB(size,900); tw=f.getlength(s); pw,ph=int(tw+130),int(size*2.5)
    P=Image.new('RGBA',(pw+70,ph+70),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((35,47,35+pw,47+ph),radius=16,fill=(0,0,0,175)); P=P.filter(ImageFilter.GaussianBlur(13))
    S=Image.new('RGBA',(pw,ph),(18,16,12,255)); ds=ImageDraw.Draw(S)
    for x in range(-ph,pw+ph,58): ds.polygon([(x,0),(x+29,0),(x+29-ph,ph),(x-ph,ph)],fill=(255,206,0,255))
    m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,ph-1),radius=16,fill=255)
    P.paste(S,(35,35),m); d=ImageDraw.Draw(P)
    d.rounded_rectangle((35+20,35+20,35+pw-20,35+ph-20),radius=10,fill=(255,206,0,255),outline=(18,16,12,255),width=4)
    d.text((35+pw/2,35+ph/2+2),s,font=f,fill=INK+(255,),anchor='mm'); return P

# --- DK card (crossed out on «против них»)
@functools.lru_cache(None)
def dk_card():
    return card_img('DK','клан · сервер Бартц',DKR,WHT,tsize=96)
def dk_show(b,t,t0,t1,cy,strike=None):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    p=t-t0; C=scaled(dk_card(),lerp(0.6,1.0,back(p/0.25)))
    if strike is not None and t>=strike:
        C=C.copy(); d=ImageDraw.Draw(C); q=eout((t-strike)/0.18); w_,h_=C.size
        d.line((40,40,40+(w_-80)*q,40+(h_-80)*q),fill=ACC+(255,),width=16)
        if t>=strike+0.12:
            q2=eout((t-strike-0.12)/0.18); d.line((w_-40,40,w_-40-(w_-80)*q2,40+(h_-80)*q2),fill=ACC+(255,),width=16)
    b.alpha_composite(fade_in(C,a),(int(W/2-C.width/2),int(cy-C.height/2+math.sin(t*2.4)*5)))

# --- taxes up: sticker + bouncing arrow
def tax_show(b,t,t0,t1,cy):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    slap(b,sticker_img('НАЛОГИ',86,bg=FAIL,fg=WHT),470,cy,t,t0,t1,rot=-3)
    p=t-t0; y=cy-lerp(0,26,abs(math.sin(p*7.5)))*min(1,p/0.2)
    A=Image.new('RGBA',(200,220),(0,0,0,0)); d=ImageDraw.Draw(A)
    d.polygon([(100,8),(188,104),(132,104),(132,212),(68,212),(68,104),(12,104)],fill=FAIL+(255,),outline=WHT+(255,))
    A=scaled(A,lerp(0.4,0.62,back(min(1,p/0.25))))
    b.alpha_composite(fade_in(A,a),(int(760-A.width/2),int(y-A.height/2)))

# --- «победители перессорились»: a pill that cracks in two
def split_show(b,t,t0,ts,t1,s_,cy):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    P=scaled(pill(s_,PANEL,ACC),0.8*lerp(0.6,1.0,back((t-t0)/0.25)))
    if t<ts: b.alpha_composite(fade_in(P,a),(int(W/2-P.width/2),int(cy-P.height/2))); return
    u=eout((t-ts)/0.35); hw=P.width//2
    for k,(box,dx,rot) in enumerate((((0,0,hw,P.height),-1,6),((hw,0,P.width,P.height),1,-6))):
        Hh=P.crop(box)
        if u>0: Hh=Hh.rotate(rot*u,resample=Image.BICUBIC,expand=True)
        x=W/2+dx*(hw/2+70*u)-Hh.width/2; y=cy-Hh.height/2+18*u
        b.alpha_composite(fade_in(Hh,a),(int(x),int(y)))

# --- the hunt: red reticles lock onto targets in the window
RET=[(300,690),(760,830),(520,610),(850,650)]
def ret_times(): return [c(96)+0.15+k*0.3 for k in range(len(RET))]
def reticles(b,t,t0,t1):
    a=life(t,t0,t1,0.06,0.1)
    if a<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for (x,y),tk in zip(RET,ret_times()):
        if t<tk: continue
        u=t-tk; r=lerp(150,56,eout(u/0.2)); al=int(255*a*min(1,u/0.06)); col=(255,64,52,al)
        d.ellipse((x-r,y-r,x+r,y+r),outline=col,width=6)
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            d.line((x+dx*(r-22),y+dy*(r-22),x+dx*(r+26),y+dy*(r+26)),fill=col,width=6)
        if u>0.2: d.ellipse((x-7,y-7,x+7,y+7),fill=col)
    b.alpha_composite(L)

# --- the forum post on the CRT (designed card, typed in sync with the voice)
QLINES=[('Все стремятся к добру.',(20,22,26)),('А мы выбрали зло.',(176,18,22))]
def quote_card(rel):
    t=c(121)+rel; cw,ch=SCRSZ['forum']
    C=Image.new('RGB',(cw,ch),(220,222,214)); d=ImageDraw.Draw(C)
    d.rectangle((0,0,cw,70),fill=(30,52,112)); d.text((26,35),'[공지] 혈맹 DK 해산',font=KOR(34),fill=(255,255,255),anchor='lm')
    d.text((cw-26,35),'2006',font=OSW(32,600),fill=(200,210,236),anchor='rm')
    d.rectangle((0,70,cw,118),fill=(214,218,228)); d.text((26,94),'АКИРУС · глава клана DK',font=OSW(32,600),fill=(30,52,112),anchor='lm')
    ts=[w(122)-0.06,w(126)-0.06]; y=235
    for (ln,col),t_ in zip(QLINES,ts):
        if t>=t_:
            n=int(len(ln)*min(1,(t-t_)/0.5)); s_=ln[:n]
            if n<len(ln) and int(t*8)%2==0: s_+='|'
            d.text((40,y),s_,font=OSW(76,650),fill=col,anchor='lm')
        y+=125
    if t>=w(128): d.text((cw-40,y+40),'— Акирус',font=OSW(44,500),fill=(60,64,74),anchor='rm')
    return C

def story_graphics(b,t):
    # --- hook
    big_show(b,t,0.04,c(10)-0.05,'ПЕРВЫЙ В МИРЕ',230,118,col=WHT)
    slap(b,sticker_img('МАКС. УРОВЕНЬ',80),540,430,t,w(8)-0.04,c(10)-0.06,rot=-3)
    stamp_show(b,t,w(13)-0.02,c(14)-0.05,'ЗЛОДЕЙ',774,RED,140,rot=-7)
    announce(b,t,w(16)-0.06,c(21)-0.06,300,'[ОБЪЯВЛЕНИЕ] АКИРУС:','«МЫ БЫЛИ ЗЛОМ»')
    # --- Korea, levels
    pill_show(b,t,c(21)+0.05,c(23)-0.05,'КОРЕЯ · 2003',W/2,240,sc=0.7)
    lvl_meter(b,t)
    slap(b,sticker_img('52 ДНЯ',96),760,470,t,w(38)-0.04,c(40)-0.08,rot=4)
    # --- Dragon Valley
    pill_show(b,t,w(43)-0.04,w(46)-0.08,'ДОЛИНА ДРАКОНОВ',W/2,300,sc=0.7)
    slap(b,hazard_img('ЗОНА АКИРУСА'),540,300,t,w(46)-0.04,c(52)-0.06,rot=-3)
    flash_over(b,t,TDIE)
    stamp_show(b,t,TDIE,c(52)-0.05,'УБИТ',774,RED,130,rot=-8)
    # --- DK, castles, taxes
    dk_show(b,t,w(56)-0.06,c(63)-0.05,290)
    pill_show(b,t,w(59)-0.04,c(63)-0.05,'ЗАМКИ · СЕРВЕР БАРТЦ',W/2,540,sc=0.62)
    tax_show(b,t,w(64)-0.04,c(67)-0.06,300)
    # --- uprising
    dk_show(b,t,c(67)+0.02,c(72)-0.05,290,strike=w(68)-0.02)
    stamp_show(b,t,w(82)-0.02,c(83)-0.05,'АДЕН ВЗЯТ',774,ACC,112,rot=-6)
    foot(b,t,w(79)-0.04,c(83)-0.05,'осада Адена · 17 июля 2004',1110)
    # --- the quarrel, DK back
    split_show(b,t,w(84)-0.04,w(85)-0.02,c(90)-0.05,'ПОБЕДИТЕЛИ',300)
    dk_show(b,t,w(90)-0.04,c(93)-0.05,290)
    stamp_show(b,t,w(91)-0.02,c(93)-0.05,'РЕВАНШ',774,RED,130,rot=-6)
    # --- the hunt
    slap(b,sticker_img('ОХОТА',96,bg=FAIL,fg=WHT),540,300,t,w(95)-0.06,c(101)-0.08,rot=-3)
    reticles(b,t,c(96),c(101)-0.06)
    flash_over(b,t,TKILL,amax=0.6)
    stamp_show(b,t,TKILL,c(108)-0.04,'УБИТ НА ВХОДЕ',PY,RED,92,rot=-6)
    # --- 2006: the end of DK
    slap(b,sticker_img('КЛАН РАСПУЩЕН',84,bg=FAIL,fg=WHT),540,880,t,w(118)-0.04,c(121)-0.06,rot=-4)
    foot(b,t,w(138)-0.04,AV0-0.02,'— Акирус, глава DK, 2006',1110)

'''
cut('# ---------- l2m17 graphics: enchanting ----------','# ---------- end screen ----------',GFX)

# ---------- cover ----------
COV='''@functools.lru_cache(None)
def cover_img():
    g=grade(load('val_drg',int(0.6*FPS)+1),dark=0.05,red=0.15)
    b=blurbg(g,dark=0.6).convert('RGBA'); wy=900
    b.paste(cover(g,W,WH,z=1.12),(0,wy))
    sh=Image.new('RGBA',(W,60),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(60): d.line((0,y,W,y),fill=(0,0,0,int(110*(1-y/60)**2)))
    b.alpha_composite(sh,(0,wy+WH)); b.alpha_composite(sh.transpose(Image.FLIP_TOP_BOTTOM),(0,wy-60))
    b.alpha_composite(vignette())
    big_line(b,'ПЕРВЫЙ В МИРЕ',330,124,(255,255,255))
    big_line(b,'МАКС. УРОВЕНЬ',540,150,ACC,stroke=12)
    S=sticker_img('…И ВЫБРАЛ ЗЛО',96,bg=FAIL,fg=WHT).rotate(-3,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(S,(int(W/2-S.width/2),int(wy-10-S.height/2)))
    return b.convert('RGB')
'''
cut('@functools.lru_cache(None)\ndef cover_img():','def frame_at(fi):',COV)

open(DST,'w').write(s)
print('ok',len(s.splitlines()))
