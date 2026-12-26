# builds b/r.py from the l2m23 renderer (approved format): new scenes and graphics for the cursed sword Zariche. Run: python3 mk_r24.py
P='/home/user/explainer-video-releases/docs/projects/'
s=open(P+'l2m23/b/r.py').read()
def swap(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
s='''# l2m24 renderer: «Меч, который нельзя снять» — the cursed sword Zariche and the red nick (Lineage 2 C5 / Interlude).
# Built by mk_r24.py from the l2m23 engine. Footage = real PC Lineage 2 from earlier videos + Markus's iPhone recordings (m_*, r_*).
# xAI stills (b/gen) are photos of props and places only; the nick, system message, party list, CP bar and timer are our own graphics.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <out_prefix> <t...> | cover <out.png>
'''+s[s.index('import math'):]
SCN='''TFOUND=w(31)-0.05     # «демонический меч найден»
TRED=w(51)-0.02       # «красный»
TCP=w(82)+0.12        # one hit, the shield is gone
TEXP=w(98)+0.05       # «исчезнет»
SC=[
 (0.0, c(4),'img:hand','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.4)),
 (c(4), c(6),'img:sword','vert',V(z0=1.25,z1=1.4,cx=0.5,cy=0.25,tr=('flash',0.1))),
 (c(6), c(8),'img:hand','vert',V(z0=1.5,z1=1.65,cx=0.4,cy=0.5,tr=('flash',0.1))),
 (c(8), c(10),'pvp_h','win',V(src=0.6,z0=1.0,z1=1.12,red=0.2,tr=('flashred',0.1))),
 (c(10), c(14),'img:crowd','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.6,tr=('flash',0.1))),
 (c(14), c(16),'pc_field','win',V(src=0.2,z0=1.05,z1=1.2,red=0.15,tr=('flash',0.08))),
 (c(16), c(18),'sum_uni','vert',V(src=3.0,z0=1.0,z1=1.06,cy=0.4,tr=('flash',0.1))),
 (c(18), c(20),'sum_uni2','vert',V(src=0.2,z0=1.1,z1=1.2,cy=0.3,tr=('flash',0.08))),
 (c(20), c(22),'field','win',V(src=6.0,z0=1.0,z1=1.08,dkramp=(w(20)+0.1,w(23)+0.3),tr=('flash',0.06))),
 (c(22), c(24),'img:dark','vert',V(z0=1.0,z1=1.14,cx=0.5,cy=0.4,tr=('dissolve',0.2))),
 (c(24), c(26),'img:crack','vert',V(z0=1.05,z1=1.2,cx=0.5,cy=0.6,tr=('flash',0.08))),
 (c(26), c(28),'town','win',V(src=4.5,z0=1.0,z1=1.1,dark=0.3,tr=('flash',0.08))),
 (c(28), c(30),'field','win',V(src=1.5,z0=1.0,z1=1.1,dark=0.35,tr=('flash',0.08))),
 (c(30), TFOUND,'throne','win',V(src=2.0,z0=1.0,z1=1.1,dark=0.35,tr=('flash',0.08))),
 (TFOUND, c(34),'img:sword','vert',V(z0=1.0,z1=1.12,cx=0.5,cy=0.4,tr=('flash',0.2))),
 (c(34), c(36),'img:sword','vert',V(z0=1.7,z1=1.5,cx=0.5,cy=0.2,tr=('flash',0.1))),
 (c(36), c(39),'castle','win',V(src=1.0,z0=1.0,z1=1.1,dark=0.1,tr=('flash',0.08))),
 (c(39), c(41),'walls','win',V(src=3.6,z0=1.0,z1=1.12,tr=('flash',0.08))),
 (c(41), c(44),'arch_boom','win',V(src=4.6,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(44), c(47),'m_fight','mob',V(src=3.4,z0=1.0,z1=1.08,tr=('flash',0.1))),
 (c(47), TRED,'mage_necro','vert',V(src=2.0,z0=1.0,z1=1.08,cy=0.5,dark=0.25,tr=('flash',0.08))),
 (TRED, c(52),'mage_necro','vert',V(src=3.2,z0=1.15,z1=1.25,cy=0.5,red=0.55,tr=('flashred',0.2))),
 (c(52), c(55),'lava','win',V(src=5.5,z0=1.05,z1=1.15,red=0.3,dark=0.1,tr=('flash',0.08))),
 (c(55), c(58),'img:hand','vert',V(z0=1.15,z1=1.4,cx=0.5,cy=0.5,tr=('flash',0.12))),
 (c(58), c(60),'throne','win',V(src=0.4,z0=1.05,z1=1.15,dark=0.5,tr=('flash',0.08))),
 (c(60), c(62),'town','win',V(src=0.6,z0=1.05,z1=1.15,dark=0.5,tr=('flash',0.08))),
 (c(62), c(64),'walls','win',V(src=0.6,z0=1.05,z1=1.15,dark=0.5,tr=('flash',0.08))),
 (c(64), c(68),'raid2','win',V(src=13.3,z0=1.0,z1=1.1,dark=0.25,tr=('flash',0.1))),
 (c(68), c(71),'val_h','win',V(src=0.5,z0=1.0,z1=1.1,dark=0.2,tr=('flash',0.08))),
 (c(71), c(73),'epic_h','win',V(src=4.0,z0=1.05,z1=1.15,dark=0.2,tr=('flash',0.08))),
 (c(73), c(79),'m_raids','mob',V(src=1.0,z0=1.0,z1=1.14,tr=('flash',0.1))),
 (c(79), TCP,'dw_fs','win',V(src=0.6,z0=1.05,z1=1.15,tr=('flash',0.1))),
 (TCP, c(85),'dw_fs','win',V(src=1.8,z0=1.2,z1=1.3,red=0.15,tr=('flash',0.14))),
 (c(85), c(87),'last_v','win',V(src=1.0,z0=1.1,z1=1.25,tr=('flash',0.08))),
 (c(87), c(89),'arch_oly','win',V(src=0.3,z0=1.05,z1=1.2,tr=('flash',0.1))),
 (c(89), c(93),'img:sword','vert',V(z0=1.35,z1=1.55,cx=0.5,cy=0.35,red=0.25,tr=('flashred',0.1))),
 (c(93), c(96),'img:dark','vert',V(z0=1.3,z1=1.15,cx=0.5,cy=0.4,tr=('flash',0.1))),
 (c(96), c(99),'img:sword','vert',V(z0=1.0,z1=1.05,cx=0.5,cy=0.4,dkramp=(TEXP,TEXP+0.35),tr=('flash',0.08))),
 (c(99), c(103),'pvp_h','win',V(src=8.6,z0=1.05,z1=1.2,red=0.2,desatramp=(w(102)-0.05,w(102)+0.25),tr=('flashred',0.1))),
 (c(103), c(106),'mage_fire','win',V(src=1.4,z0=1.05,z1=1.15,dark=0.35,tr=('flash',0.1))),
 (c(106), c(109),'img:crack','vert',V(z0=1.3,z1=1.4,cx=0.5,cy=0.8,dark=0.25,tr=('flash',0.08))),
 (c(109), c(113),'img:sword','vert',V(z0=1.2,z1=1.05,cx=0.5,cy=0.9,tr=('flash',0.1))),
 (c(113), c(116),'pc_castle','win',V(src=0.2,z0=1.0,z1=1.12,red=0.15,tr=('flash',0.08))),
 (c(116), c(117),'img:crowd','vert',V(z0=1.4,z1=1.55,cx=0.4,cy=0.8,red=0.3,tr=('flashred',0.12))),
 (c(117), c(122),'img:sword','duo',V(z0=1.0,z1=1.08,tr=('flash',0.1))),
 (c(122), c(125),'pc_raid2','win',V(src=2.2,z0=1.05,z1=1.15,tr=('flash',0.1))),
 (c(125), c(129),'val_drg','win',V(src=1.0,z0=1.0,z1=1.15,red=0.2,tr=('flashred',0.1))),
 (c(129), c(132),'lava2','win',V(src=4.4,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(132), c(135),'r_square','mob',V(src=1.0,z0=1.0,z1=1.06,tr=('flash',0.12))),
 (c(135), c(140),'m_island','mob',V(src=4.4,py=690,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(140), AV0+DROP+0.05,'img:sword','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.4,tr=('flash',0.12))),
]
'''
i=s.index("TBRK=w(4)+0.18"); j=s.index('\n# ---------- iPhone mock-up'); s=s[:i]+SCN+s[j:]
cut("        if t<w(133)-0.06: return","        base=cover(g,W,H,z=z)","""        if t<w(119)-0.06: return cover(g,W,H,z=z,cy=0.3).convert('RGBA')
        p2=eout((t-(w(119)-0.06))/0.22); hh=H//2; y=int(H-hh*p2)
        n_=np.asarray(gimg('sword').transpose(Image.FLIP_LEFT_RIGHT)).astype(np.float32)[...,::-1]*np.array([0.75,0.85,1.25],np.float32)   # the twin: mirrored, cold light
        up=cover(g,W,hh,z=1.05,cy=0.22).convert('RGBA'); lo=cover(Image.fromarray(np.clip(n_,0,255).astype(np.uint8)),W,hh,z=lerp(1.15,1.05,p2),cy=0.22).convert('RGBA')
""")
CAP='''KEY={'нельзя','снять','весь','сервер','темнеет','трясётся','найден','зарич','один','красный','максимум','сам','выбросить','продать','выкинуло','карте','щит',
     'герою','кровь','исчезнет','убьют','пропадёт','упадёт','следующий','второй','босса','отобрать','интерлюд','телефоне','поднял'}
DISP={1:'Lineage 2',2:None,103:'50',104:'на',105:'50'}
DISPC={}
HIDE=[]
'''
i=s.index("KEY={'уничтожила'"); j=s.index("\ndef build_groups():"); s=s[:i]+CAP+s[j:]
i=s.index("HERO=[(w(7)"); j=s.index("def hero_active(t)"); s=s[:i]+"HERO=[]\n"+s[j:]
i=s.index("SHAKES=["); j=s.index("def shake_img"); s=s[:i]+"SHAKES=[(w(7),14),(w(15),16),(w(24)+0.05,26),(w(25),34),(w(25)+0.3,26),(TFOUND,22),(TRED,24),(w(67),14),(TCP,28),(TEXP,16),(w(102),18),(w(116),20),(w(126)+0.1,18)]\n"+s[j:]
swap("im=gimg('sword'); c_=im.crop((60,190,1080,1210))","im=gimg('sword'); c_=ImageEnhance.Brightness(im.crop((230,210,850,830))).enhance(1.7)")
swap("'МЕЧ КАЗНИ' if full else 'ПУСТО'","'ЗАРИЧ' if full else 'ПУСТО'")
i=s.index("# --- the court rebuilds the morning"); j=s.index("def fit_sticker(")
GFX='''# --- the floating nick over a character's head: white, then red
def nick(b,t,t0,t1,s_,y,tred=None,size=120):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    red=tred is not None and t>=tred; q=back((t-(tred if red else t0))/0.22); L=big_txt(s_,size,(255,46,38) if red else WHT)
    if red:
        A=L.getchannel('A').filter(ImageFilter.GaussianBlur(24)).point(lambda v:min(255,int(v*1.3))); G=Image.new('RGBA',L.size,(255,30,20,0)); G.putalpha(A); G.alpha_composite(L); L=G
    L=scaled(L,min(1.0,1000/L.width)*lerp(1.35 if red else 0.7,1.0,q)); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))
# --- the system message every player gets
def sysmsg(b,t,t0,t1,y=250):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    P=Image.new('RGBA',(W,230),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((50,16,1030,214),radius=26,fill=PANEL+(244,),outline=(214,46,40,255),width=5)
    d.text((88,62),'СООБЩЕНИЕ ВСЕМ ИГРОКАМ',font=INTB(34,800),fill=(255,170,110,255),anchor='lm')
    s_='Найден демонический меч Зарич'; n=int(len(s_)*min(1,max(0,(t-t0-0.12)/0.75))); d.text((88,140),s_[:n]+('|' if n<len(s_) else ''),font=INTB(53,800),fill=WHT+(255,),anchor='lm')
    b.alpha_composite(fade_in(P,a),(0,int(lerp(y-60,y,eout((t-t0)/0.18)))))
# --- party list: your row is thrown out
def party(b,t,t0,t1,tk):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    rows=[('ТЫ',(255,46,38)),('ТАНК',WHT),('ХИЛ',WHT),('БАФЕР',WHT)]
    for k,(nm,col) in enumerate(rows):
        P=Image.new('RGBA',(760,96),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((4,4,754,90),radius=20,fill=PANEL+(244,),outline=(ACC if k else (214,46,40))+(255,),width=3)
        d.text((34,47),nm,font=UNB(42,900),fill=col+(255,),anchor='lm'); d.rounded_rectangle((330,32,724,62),radius=15,fill=(50,44,42,255)); d.rounded_rectangle((330,32,330+int(394*(0.35 if k==0 else 0.95-0.1*k)),62),radius=15,fill=(214,46,40,255))
        dx=0; al=a
        if k==0 and t>=tk: q=(t-tk)/0.35; dx=int(1100*q*q); P=P.rotate(-10*min(1,q),resample=Image.BICUBIC,expand=True); al=a*max(0,1-q*0.8)
        y=60+k*102-(int(102*eout((t-tk-0.25)/0.2)) if k and t>tk+0.25 else 0)
        if al>0 and dx<900: b.alpha_composite(fade_in(P,al),(160+dx,y))
# --- CP: the shield bar breaks to zero
def cpbar(b,t,t0,t1,th):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    P=Image.new('RGBA',(W,200),(0,0,0,0)); d=ImageDraw.Draw(P); hit=t>=th; v=max(0,1-(t-th)/0.12) if hit else 1.0
    d.rounded_rectangle((60,20,1020,180),radius=28,fill=PANEL+(244,),outline=(ACC if not hit else FAIL)+(255,),width=5)
    d.text((96,68),'ЩИТ (CP)',font=UNB(40,900),fill=WHT+(255,),anchor='lm'); d.text((984,68),'100%' if not hit else f'{int(100*v)}%',font=UNB(48,900),fill=(ACC if not hit else (255,80,64))+(255,),anchor='rm')
    d.rounded_rectangle((96,110,984,152),radius=21,fill=(50,44,42,255))
    if v>0.03: d.rounded_rectangle((96,110,96+int(888*v),152),radius=21,fill=(246,190,60,255))
    b.alpha_composite(fade_in(P,a),(0,230))
# --- 24 hours without a kill
def timer(b,t,t0,t1,te):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    q=min(1,max(0,(t-t0-0.1)/(te-t0-0.15))); s_=int(86400*(1-q**1.4)); L=big_txt(f'{s_//3600:02d}:{s_//60%60:02d}:{s_%60:02d}',150,ACC if s_>14400 else (255,60,46)); L=scaled(L,min(1,980/L.width))
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),640)); foot(b,t,t0,t1,'без убийства',880)
# --- 50 / 50
def fifty(b,t,t0,t1):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    P=Image.new('RGBA',(W,330),(0,0,0,0)); d=ImageDraw.Draw(P); pk=0 if w(107)<=t<c(109) else 1 if t>=c(109) else -1
    for k,(nm,col) in enumerate((('ПРОПАДЁТ',(120,116,112)),('УПАДЁТ',FAIL))):
        x=50+k*500; on=pk in(-1,k); d.rounded_rectangle((x,20,x+480,300),radius=30,fill=(PANEL if on else (12,11,10))+(244,),outline=(col if on else (60,56,54))+(255,),width=6)
        d.text((x+240,120),'50%',font=UNB(110,900),fill=((ACC if on else (90,86,82)))+(255,),anchor='mm'); d.text((x+240,232),nm,font=UNB(44,900),fill=(WHT if on else (110,106,102))+(255,),anchor='mm')
    P=scaled(P,lerp(0.75,1,back((t-t0)/0.25))); b.alpha_composite(fade_in(P,a),(int(W/2-P.width/2),int(300-P.height/2)))
# --- the red mark on the world map
def mark(b,t,t0,t1,x=620,y=790):
    a=life(t,t0,t1,0.06)
    if a<=0: return
    O=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(O)
    for k in range(2):
        q=((t-t0)*1.3+k*0.5)%1; r_=20+130*q; d.ellipse((x-r_,y-r_,x+r_,y+r_),outline=(255,40,30,int(255*(1-q)*a)),width=9)
    s_=lerp(2.2,1,back((t-t0)/0.25)); r_=26*s_; d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=(255,40,30,int(255*a)),outline=(255,255,255,int(255*a)),width=6); b.alpha_composite(O)
def quake(b,t,t0,t1):       # dust falling from the top of the frame
    if not t0<=t<t1: return
    O=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(O); rng=np.random.default_rng(5)
    for k in range(70):
        x=rng.uniform(0,W); y=(rng.uniform(0,H)+(t-t0)*rng.uniform(700,1500))%H; r_=rng.uniform(2,8); d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=(150,130,110,int(rng.uniform(60,170))))
    b.alpha_composite(O)
'''
s=s[:i]+GFX+s[j:]
i=s.index("    # hook\n"); j=s.index("# ---------- end screen ----------")
STORY='''    # hook
    stamp_show(b,t,w(7)-0.04,c(8)-0.04,'НЕ СНЯТЬ',400,RED,150,rot=-6)
    nick(b,t,c(8)+0.04,c(10)-0.04,'ТЫ',330,tred=w(8)+0.12,size=190)
    slap(b,fit_sticker('ЗА ТОБОЙ ВЕСЬ СЕРВЕР',72,bg=FAIL,fg=WHT),540,360,t,w(12)-0.04,c(16)-0.05,rot=-3)
    # an ordinary mob, then the dark and the quake
    pill_show(b,t,w(17)-0.04,c(20)-0.05,'ОБЫЧНЫЙ МОБ',W/2,300,sc=0.8)
    quake(b,t,c(24),c(28)); sysmsg(b,t,w(28)-0.05,TFOUND-0.02)
    flash_over(b,t,TFOUND,col=(255,60,40),amax=0.7,dur=0.35)
    stamp_show(b,t,w(33)-0.05,c(34)-0.04,'НАЙДЕН',380,RED,150,rot=-6)
    pop_show(b,t,w(35)-0.05,c(36)-0.05,card_img('ЗАРИЧ','демонический меч',PANEL,WHT,tsize=120),W/2,360)
    slap(b,fit_sticker('ОДИН НА ВЕСЬ МИР',80),540,340,t,w(37)-0.04,c(41)-0.05,rot=-3)
    slap(b,fit_sticker('С ЛЮБОГО МОБА',88),540,340,t,w(44)-0.04,c(47)-0.05,rot=3)
    # the nick turns red
    nick(b,t,c(47)+0.04,c(52)-0.04,'ТВОЙ НИК',830,tred=TRED,size=150); flash_over(b,t,TRED,col=(255,30,20),amax=0.6,dur=0.35)
    slap(b,fit_sticker('КАРМА: МАКСИМУМ',84,bg=FAIL,fg=WHT),540,340,t,w(54)-0.04,c(55)-0.05,rot=-3)
    slap(b,fit_sticker('НАДЕЛСЯ САМ',88),540,340,t,w(57)-0.1,c(58)-0.05,rot=3)
    slot_show(b,t,c(58)+0.02,99,c(64)-0.05)
    for i_,e_,s_ in ((59,60,'СНЯТЬ'),(61,62,'ВЫБРОСИТЬ'),(63,64,'ПРОДАТЬ')): stamp_show(b,t,w(i_)-0.02,c(e_)-0.03,s_+' ✕' if False else 'НЕ '+s_,330,RED,110,rot=-5)
    # thrown out of the party, no heal, the mark on the map
    party(b,t,c(64)+0.03,c(73)-0.05,w(67)-0.02)
    slap(b,fit_sticker('НЕ ЛЕЧАТ',84,bg=FAIL,fg=WHT),540,1420,t,w(72)-0.04,c(73)-0.04,rot=-3)
    slap(b,fit_sticker('ТЫ ЗДЕСЬ',92,bg=FAIL,fg=WHT),540,330,t,w(77)-0.04,c(79)-0.05,rot=-3); mark(b,t,w(75),c(79)-0.04); foot(b,t,c(73)+0.1,c(79)-0.05,'метка — иллюстрация',470)
    # one hit
    cpbar(b,t,c(79)+0.03,c(87)-0.05,TCP); shatter(b,t,TCP,540,770,700,60); flash_over(b,t,TCP,col=(255,240,220),amax=0.8,dur=0.25)
    slap(b,fit_sticker('ДАЖЕ ГЕРОЮ',92),540,340,t,w(88)-0.04,c(89)-0.05,rot=-3)
    # blood, 24 hours
    slap(b,fit_sticker('МЕЧУ НУЖНА КРОВЬ',80,bg=FAIL,fg=WHT),540,340,t,w(91)-0.04,c(93)-0.05,rot=-3)
    timer(b,t,c(93)+0.03,c(99)-0.05,TEXP); shatter(b,t,TEXP,540,800,900,70)
    stamp_show(b,t,w(101)-0.02,c(103)-0.04,'ТЕБЯ УБИЛИ?',360,RED,112,rot=-5)
    fifty(b,t,c(103)+0.03,c(113)-0.05)
    nick(b,t,c(113)+0.04,c(117)-0.04,'СЛЕДУЮЩИЙ',360,tred=w(116)-0.02,size=130)
    # the twin and the boss
    slap(b,fit_sticker('ЗАРИЧ',92),540,250,t,w(119)-0.04,c(122)-0.05,rot=-3); slap(b,fit_sticker('АКАМАНАХ',92,bg=FAIL,fg=WHT),540,1560,t,w(120)-0.04,c(122)-0.05,rot=3)
    pop_show(b,t,w(123)-0.05,c(129)-0.05,card_img('ГОРДОН','босс, который охотится на владельца',PANEL,WHT,tsize=104),W/2,320); foot(b,t,w(123),c(132)-0.05,'в кадре — другие боссы Lineage 2',WY+WH+34)
    slap(b,fit_sticker('ОТОБРАТЬ МЕЧ',84,bg=FAIL,fg=WHT),540,340,t,w(130)-0.04,c(132)-0.05,rot=-3)
    pill_show(b,t,w(132)-0.04,c(140)-0.05,'МОБИЛЬНАЯ LINEAGE 2',W/2,330,sc=0.66); foot(b,t,c(132)+0.2,c(140)-0.05,'Interlude · неофициальный сервер L2Meta',420)
    button(b,t,c(140)+0.02,AV0-0.02,'ПОДНЯТЬ?',pulse=True,y=330)

'''
s=s[:i]+STORY.replace("s_+' ✕' if False else 'НЕ '+s_","'НЕ '+s_")+s[j:]
i=s.index('def cover_img():'); j=s.index('def frame_at(fi)'); s=s[:i]+'''def cover_img():
    b=cover(gimg('hand'),W,H,z=1.0,cy=0.4).convert('RGBA'); sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(H): d.line((0,y,W,y),fill=(0,0,0,int(215*max(1-y/900,0)**0.8+190*max(0,(y-1150)/770))))
    b.alpha_composite(sh); b.alpha_composite(vignette())
    big_line(b,'ЭТОТ МЕЧ',235,150,(255,255,255)); big_line(b,'НЕЛЬЗЯ',430,230,ACC,stroke=12); big_line(b,'СНЯТЬ',650,230,ACC,stroke=12)
    S=sticker_img('ЗА ТОБОЙ ВЕСЬ СЕРВЕР',58,bg=FAIL,fg=WHT).rotate(-3,resample=Image.BICUBIC,expand=True); b.alpha_composite(S,(int(W/2-S.width/2),int(1500-S.height/2)))
    return b.convert('RGB')
'''+s[j:]
open(P+'l2m24/b/r.py','w').write(s); print(len(s.split(chr(10))),'lines')
