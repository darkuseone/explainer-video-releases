# builds docs/projects/l2m13/b/r.py from the l2m12 engine + l2m13 scenes/graphics/cover (run: python3 mk_r13.py)
import re
SRC='/home/user/explainer-video-releases/docs/projects/l2m12/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m13/b/r.py'
s=open(SRC).read()
def cut(a,b=None):
    i=s.index(a); j=s.index(b,i) if b else len(s); return s[i:j]
def swap(old,new):
    global s
    assert s.count(old)==1,old[:60]; s=s.replace(old,new)

HEAD='''# l2m13 renderer: «Дюп в Корее: игроки сломали Lineage 2 за неделю до платного запуска» (Sept 2003, Prelude update:
# trade-window item dupe + wrong shop prices -> crystallize -> resell; NCsoft patched, banned 12, refused a rollback; GameMeca 2003/2004).
# Engine, captions and the whole end card are the l2m12 ones (end card v5 unchanged: logos, avatar av10, link pill + click,
# Markus's phone capture, «МОБИЛЬНАЯ LINEAGE 2» + iOS / Android) — avatar, phone frames and CTA voice are read from l2m10, no new HeyGen.
# Cover = first frame (COVER frames), xAI stills (b/gen/*.jpg) as 'img:' shots. New in l2m13: falling adena coins, trade window with a
# ghost copy, glitching shop price, buy -> crystals -> sell loop with an adena counter, «pay the subscription?» dialog, gold glint fx.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]

SCN='''SC=[
 # hook: "За неделю до платного запуска Lineage 2 игроки начали печатать адену."
 (0.0, c(9),'img:press','vert',V(z0=1.16,z1=1.03,fx='glint')),
 (c(9), c(11),'img:press','vert',V(z0=1.34,z1=1.46,cy=0.62,fx='glint',tr=('flash',0.12))),
 # "По слухам — кто-то напечатал триллион."
 (c(11), c(17),'hg_thieves','vert',V(src=0.4,z0=1.02,z1=1.1,gold=0.15,dark=0.1,tr=('dissolve',0.2))),
 # "Корея, сентябрь две тысячи третьего. Открытая бета, в онлайне до ста тысяч человек."
 (c(17), c(20),'img:seoul','vert',V(z0=1.04,z1=1.14,fx='screens',tr=('flash',0.12))),
 (c(20), c(25),'img:pcbang','vert',V(z0=1.02,z1=1.12,cx=0.4,fx='screens')),
 (c(25), c(28),'town','win',V(src=2.0,z0=1.05,z1=1.12,dark=0.3)),
 # "Двадцать четвёртого выходит обновление Прелюдия — и через два дня по форумам разлетаются баги."
 (c(28), c(33),'castle','win',V(src=0.5,z0=1.05,z1=1.14,dark=0.25,tr=('dissolve',0.2))),
 (c(33), c(41),'img:forum','vert',V(z0=1.02,z1=1.14,fx='screens',dark=0.15,tr=('flash',0.12))),
 # "Первый — дюп через окно обмена: копия вещи уходит другому игроку, а оригинал остаётся у тебя."
 (c(41), c(47),'img:dupe','vert',V(z0=1.04,z1=1.14,tr=('flash',0.12))),
 (c(47), c(53),'town','win',V(src=5.0,z0=1.05,z1=1.12,dark=0.5)),
 (c(53), c(57),'field','win',V(src=3.0,z0=1.05,z1=1.12,dark=0.5)),
 # "Второй — в магазине у дорогих вещей неправильная цена. Купил, разбил на кристаллы, продал — и по кругу."
 (c(57), c(63),'walls','win',V(src=0.3,z0=1.05,z1=1.12,dark=0.45,tr=('flash',0.12))),
 (c(63), c(66),'epic_h','win',V(src=8.0,z0=1.05,z1=1.12,dark=0.45)),
 (c(66), c(70),'img:crystal','vert',V(z0=1.02,z1=1.12,fx='leds',tr=('flash',0.12))),
 (c(70), c(74),'img:press','vert',V(z0=1.2,z1=1.32,cx=0.4,cy=0.4,fx='glint',dark=0.1)),
 # "Экономика за мгновение превращается в хаос."
 (c(74), c(77),'img:chaos','vert',V(z0=1.02,z1=1.1,tr=('flashred',0.2))),
 (c(77), c(81),'img:chaos','vert',V(z0=1.3,z1=1.45,cx=0.35,cy=0.55,red=0.25)),
 # "Эн-Си-Софт под утро ставит экстренный патч и банит всего двенадцать игроков."
 (c(81), c(86),'img:office','vert',V(z0=1.04,z1=1.14,fx='alarm',tr=('flash',0.12))),
 (c(86), c(91),'img:ban','vert',V(z0=1.02,z1=1.12,tr=('flashred',0.2))),
 # "Игроки требуют откатить сервера. Эн-Си-Софт отвечает: массового дюпа не было, откатывать не будем."
 (c(91), c(95),'raid2','win',V(src=20.0,z0=1.05,z1=1.12,dark=0.35)),
 (c(95), c(98),'img:office','vert',V(z0=1.2,z1=1.28,cx=0.6,fx='alarm',dark=0.25,tr=('dissolve',0.2))),
 (c(98), c(105),'castle','win',V(src=2.0,z0=1.05,z1=1.12,desat=0.4,dark=0.45)),
 # "До платного запуска — меньше недели. Люди боятся оплачивать подписку."
 (c(105), c(110),'walls','win',V(src=2.5,z0=1.05,z1=1.12,dark=0.35,tr=('flash',0.12))),
 (c(110), c(114),'img:card','vert',V(z0=1.02,z1=1.12,fx='screens')),
 # "В октябре линейка становится платной — почти тридцать тысяч вон в месяц. Онлайн — девяносто тысяч."
 (c(114), c(120),'field','win',V(src=6.0,z0=1.05,z1=1.12,dark=0.3,tr=('dissolve',0.2))),
 (c(120), c(126),'epic_h','win',V(src=2.0,z0=1.05,z1=1.12,gold=0.2,dark=0.3)),
 (c(126), c(130),'raid2','win',V(src=40.0,z0=1.05,z1=1.12,dark=0.3)),
 # "А Эн-Си-Софт за квартал зарабатывает около сорока семи миллионов долларов."
 (c(130), c(134),'img:press','vert',V(z0=1.06,z1=1.16,cx=0.6,fx='glint',tr=('flash',0.12))),
 (c(134), c(139),'epic_h','win',V(src=6.0,z0=1.05,z1=1.12,gold=0.3,dark=0.3)),
 # "Экономику сломали — а линейку это не убило."
 (c(139), c(142),'anth_v','vert',V(src=1.6,z0=1.12,z1=1.04,dark=0.15,tr=('dissolve',0.25))),
 (c(142), AV0+DROP+0.05,'epic_h','win',V(src=3.0,z0=1.05,z1=1.15,gold=0.25,tr=('flash',0.15))),
]
'''
i=s.index('SC=['); j=s.index('# ---------- generated stills'); s=s[:i]+SCN+'\n'+s[j:]

# gold glint fx (a light band sweeps over the gold) + 'gold' mask
swap("    else: m=np.clip((mx-90)/80,0,1)            # 'bright': lit monitors",
     "    elif kind=='gold': m=np.clip((a[...,0]-150)/60,0,1)*np.clip((a[...,0]-a[...,2]-40)/60,0,1)\n"
     "    else: m=np.clip((mx-90)/80,0,1)            # 'bright': lit monitors")
swap("    if off is not None and t>=off:   # power cut",
     "    elif fx=='glint':\n"
     "        m=gmask(name,'gold'); hh,ww=m.shape; yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]\n"
     "        band=np.exp(-(((xx*0.7+yy*0.5)-((t*0.55)%1.8-0.3))/0.07)**2)\n"
     "        a=a+(m*band*75)[...,None]*np.array([1.0,0.92,0.7],np.float32)\n"
     "    if off is not None and t>=off:   # power cut")

KEYS='''KEY={'lineage','2','адену','триллион','корея','2003','100','24','прелюдия','баги','дюп','обмена','копия','оригинал','остаётся',
     'неправильная','цена','кристаллы','кругу','хаос','экстренный','патч','12','откатить','массового','будем','недели','боятся',
     'октябре','платной','30','вон','90','47','миллионов','долларов','сломали','убило','мобильную','ссылке','профиля'}
DISP={10:'адену.',13:'кто-то',14:None,20:'Открытая',43:'дюп',54:'остаётся',80:'NCsoft',95:'NCsoft',131:'NCsoft',142:'линейку',145:'убило.'}
'''
s=re.sub(r"KEY=\{.*?\}\nDISP=\{.*?\}\n",lambda m_:KEYS,s,count=1,flags=re.S)
assert "DISP={10:" in s

HER='''HERO=[
 (w(5)-0.04, c(9)-0.04,'title',('LINEAGE 2',None,'')),
 (w(15)-0.04, c(17)-0.06,'count',(1000000000000,'АДЕНЫ · ПО СЛУХАМ',1.0,'')),
 (w(25)-0.04, c(28)-0.06,'count',(100000,'ИГРОКОВ ОНЛАЙН',0.7,'до ')),
 (w(88)-0.04, c(91)-0.06,'big',('ВСЕГО 12','ИГРОКОВ ЗАБАНЕНО')),
 (w(107)-0.04, c(110)-0.06,'big',('< 7 ДНЕЙ','ДО ПЛАТНОГО ЗАПУСКА')),
 (w(120)-0.04, w(126)-0.04,'count',(29700,'ВОН В МЕСЯЦ',0.8,'')),
 (w(126)-0.04, c(130)-0.06,'count',(90000,'ОНЛАЙН ПОСЛЕ ЗАПУСКА',0.9,'')),
 (w(134)-0.04, c(139)-0.06,'count',(47000000,'ВЫРУЧКА NCSOFT ЗА КВАРТАЛ',1.0,'≈ $')),
]
'''
i=s.index('HERO=['); j=s.index(']\n',i)+2; s=s[:i]+HER+s[j:]

NEWG='''# ---------- l2m13 graphics ----------
@functools.lru_cache(None)
def coin_sprite(r):
    sz=2*r+8; L=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(L); c0=sz/2
    d.ellipse((c0-r,c0-r,c0+r,c0+r),fill=(140,88,22,255))
    d.ellipse((c0-r+3,c0-r+3,c0+r-3,c0+r-3),fill=(236,180,68,255))
    d.ellipse((c0-r*0.68,c0-r*0.68,c0+r*0.68,c0+r*0.68),outline=(168,108,28,255),width=max(2,r//8))
    d.ellipse((c0-r*0.6,c0-r*0.78,c0-r*0.05,c0-r*0.36),fill=(255,242,186,210))
    return L
COINS=[]
for k_ in range(46):
    R_=random.Random(900+k_); COINS.append((R_.uniform(30,1050),R_.uniform(0,1),R_.uniform(0.6,1.0),R_.uniform(0,6.28),R_.randint(22,48),R_.uniform(-25,25)))
def coin_rain(b,t,t0,t1,n=46):
    """gold adena coins fall from the top (each starts above the frame, then loops), spinning"""
    a=life(t,t0,t1,0.1,0.25)
    if a<=0: return
    u=t-t0; L=Image.new('RGBA',(W,H),(0,0,0,0))
    for x,ph,sp,r0,r,tilt in COINS[:n]:
        dist=u*sp*1500-ph*1500
        if dist<0: continue
        y=-90+dist%2150
        if y>H+90: continue
        S=coin_sprite(r); f=max(0.14,abs(math.cos(r0+u*7*sp)))
        C_=S.resize((max(2,int(S.width*f)),S.height),Image.BILINEAR).rotate(tilt,resample=Image.BILINEAR,expand=True)
        L.alpha_composite(C_,(int(x-C_.width/2),int(y-C_.height/2)))
    if a<1: L=fade_in(L,a)
    b.alpha_composite(L)

@functools.lru_cache(None)
def sword_icon(sz,tint=None):
    V_=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(V_); cx=sz/2
    bl=(214,222,234); gd=(212,166,70)
    d.polygon([(cx,sz*0.03),(cx+sz*0.075,sz*0.15),(cx+sz*0.075,sz*0.66),(cx-sz*0.075,sz*0.66),(cx-sz*0.075,sz*0.15)],fill=bl+(255,))
    d.line((cx,sz*0.14,cx,sz*0.62),fill=(140,150,166,255),width=max(2,sz//36))
    d.rounded_rectangle((cx-sz*0.23,sz*0.655,cx+sz*0.23,sz*0.725),radius=int(sz*0.02),fill=gd+(255,))
    d.rectangle((cx-sz*0.04,sz*0.725,cx+sz*0.04,sz*0.88),fill=(104,58,28,255))
    d.ellipse((cx-sz*0.07,sz*0.87,cx+sz*0.07,sz*0.99),fill=gd+(255,))
    V_=V_.rotate(-45,resample=Image.BICUBIC)
    if tint:
        a=np.asarray(V_).astype(np.float32); g=a[...,:3].mean(2,keepdims=True)/255
        a[...,:3]=np.array(tint,np.float32)*(0.55+0.6*g); V_=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    return V_
def glow(im,col,rad=16,k=1.0):
    g=Image.new('RGBA',im.size,col+(0,)); g.putalpha(im.getchannel('A').point(lambda v:int(min(255,v*k))))
    return g.filter(ImageFilter.GaussianBlur(rad))

TW_SL,TW_G=124,14
@functools.lru_cache(None)
def trade_panel():
    pw,ph=920,520; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,58,50+pw,58+ph),radius=24,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    x0,y0=40,40
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=24,fill=(16,13,10,242),outline=GOLD+(255,),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+80),radius=24,fill=(48,36,22,255)); d.rectangle((x0,y0+56,x0+pw,y0+80),fill=(48,36,22,255))
    d.text((x0+pw/2,y0+40),'ОКНО ОБМЕНА',font=OSW(50,650),fill=GOLD2+(255,),anchor='mm')
    d.line((x0+pw/2,y0+104,x0+pw/2,y0+ph-26),fill=(110,90,64,255),width=2)
    for k,lab in enumerate(('ТЫ','ИГРОК')):
        cx=x0+pw*(0.25+0.5*k); d.text((cx,y0+124),lab,font=UNB(42,800),fill=CREAM+(255,),anchor='mm')
        for (sx,sy) in tw_slots(k):
            d.rounded_rectangle((sx,sy,sx+TW_SL,sy+TW_SL),radius=12,fill=(36,28,20,255),outline=(110,90,64,255),width=2)
    return P
def tw_slots(k):
    x0,y0,pw=40,40,920; cx=x0+pw*(0.25+0.5*k); gx=cx-(3*TW_SL+2*TW_G)/2
    return [(gx+i*(TW_SL+TW_G),y0+166+j*(TW_SL+TW_G)) for j in range(2) for i in range(3)]
def trade_window(b,t,t0,t1,tc,to,tx):
    """trade window: your sword; at tc a ghost copy flies to the other player and becomes a real sword; at to the original glows; at tx ×2"""
    a=life(t,t0,t1)
    if a<=0: return
    P=trade_panel().copy(); p=t-t0
    sA=tw_slots(0)[0]; sB=tw_slots(1)[0]; SW=sword_icon(TW_SL-14); off=7
    if t>=to:   # original pulses gold
        q=0.6+0.4*math.sin((t-to)*9); P.alpha_composite(fade_in(glow(SW,GOLD2,14,2.0),q*min(1,(t-to)/0.12)),(int(sA[0]+off),int(sA[1]+off)))
    P.alpha_composite(SW,(int(sA[0]+off),int(sA[1]+off)))
    d=ImageDraw.Draw(P)
    if t>=tc:
        u=(t-tc)/0.45
        if u<1:     # ghost copy in flight (arc)
            e=ease(u); x=lerp(sA[0],sB[0],e)+off; y=lerp(sA[1],sB[1],e)+off-150*math.sin(math.pi*e)
            G_=sword_icon(TW_SL-14,tint=(150,205,255)); fl=0.55+0.25*math.sin(t*40)
            P.alpha_composite(fade_in(glow(G_,(120,190,255),12,2.0),fl),(int(x),int(y))); P.alpha_composite(fade_in(G_,fl),(int(x),int(y)))
        else:       # landed: solid copy + flash
            v=u-1; P.alpha_composite(SW,(int(sB[0]+off),int(sB[1]+off)))
            if v<0.6: P.alpha_composite(fade_in(glow(SW,(170,215,255),16,2.2),1-v/0.6),(int(sB[0]+off),int(sB[1]+off)))
            al=min(1,v/0.15); d.text((40+920*0.75,sB[1]+2*TW_SL+TW_G+38),'копия',font=OSW(44,600),fill=(170,215,255,int(255*al)),anchor='mm')
    if t>=to:
        al=min(1,(t-to)/0.15); d.text((40+920*0.25,sA[1]+2*TW_SL+TW_G+38),'оригинал',font=OSW(44,600),fill=GOLD2+(int(255*al),),anchor='mm')
    s_=lerp(0.85,1.0,eout(p/0.2)); Ls=scaled(P,s_)
    b.alpha_composite(fade_in(Ls,a),(int(W/2-Ls.width/2),int(WY+WH/2-Ls.height/2+lerp(30,0,eout(p/0.25)))))
    if t>=tx:
        q=t-tx; L,_=text_layer('×2',UNB(150,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.3)
        L=scaled(L,lerp(1.6,1.0,back(q/0.22))); b.alpha_composite(fade_in(L,min(1,q/0.06)*a),(int(W/2-L.width/2),int(WY+WH/2+40-L.height/2)))

def price_glitch(b,t,t0,t1,te):
    """shop panel: two expensive items, their prices scramble (glitch) in red; ОШИБКА В ЦЕНЕ stamp at te"""
    a=life(t,t0,t1)
    if a<=0: return
    x0,pw,ph=90,900,350; y0=int(WY+WH/2-ph/2)-30; p=t-t0
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=(12,9,7,225),outline=GOLD+(230,),width=3)
    d.text((W/2,y0+24),'МАГАЗИН',font=OSW(48,650),fill=GOLD2+(255,),anchor='ma')
    rng=random.Random(int(t*14))
    for k,(name) in enumerate(('дорогое оружие','дорогая броня')):
        y=y0+100+k*118; d.rounded_rectangle((x0+30,y,x0+pw-30,y+104),radius=16,fill=(36,28,20,235),outline=(110,90,64,255),width=2)
        P.alpha_composite(sword_icon(88) if k==0 else sword_icon(88,tint=(200,190,170)),(x0+44,y+8))
        d.text((x0+150,y+52),name,font=OSW(50,600),fill=CREAM+(255,),anchor='lm')
        n=rng.randint(3,7); txt=''.join(rng.choice('0123456789') for _ in range(n))
        txt=fmt_sp(int(txt))
        f=MONO(56,800); xr=x0+pw-56
        j=rng.randint(-6,6)
        d.text((xr+j-5,y+52),txt,font=f,fill=(60,200,255,170),anchor='rm')
        d.text((xr+j+5,y+52),txt,font=f,fill=(255,40,40,170),anchor='rm')
        d.text((xr,y+52),txt,font=f,fill=(255,236,236,255),anchor='rm')
        if rng.random()<0.25:   # glitch slice
            yy=y+rng.randint(10,80); d.rectangle((xr-300,yy,xr,yy+rng.randint(3,10)),fill=(255,60,60,160))
    P.putalpha(P.getchannel('A').point(lambda z:int(z*a)))
    b.alpha_composite(P,(0,int(lerp(40,0,eout(p/0.25)))))
    stamp_show(b,t,te,t1,'ОШИБКА В ЦЕНЕ',int(y0+ph+150),col=RED,size=78,rot=-5)

def loop_arrow(b,t,t0,t1,ys,cxc=850,rx=150):
    """arrow from the last chain card back up to the first: «и по кругу»; dots keep running round after it is drawn"""
    a=life(t,t0,t1)
    if a<=0: return
    q=eout((t-t0)/0.35); cyc=(ys[0]+ys[-1])/2; ry=(ys[-1]-ys[0])/2
    N=48; pts=[(cxc+rx*math.cos(th),cyc+ry*math.sin(th)) for th in [math.pi/2-math.pi*i/N for i in range(N+1)]]
    n=max(2,int(len(pts)*q)); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.line([(x+3,y+5) for x,y in pts[:n]],fill=(0,0,0,int(120*a)),width=11,joint='curve')
    d.line(pts[:n],fill=GOLD2+(int(245*a),),width=10,joint='curve')
    if q>0.95:
        x,y=pts[-1]; d.polygon([(x-30,y),(x+4,y-24),(x+4,y+24)],fill=GOLD2+(int(245*a),))
        u=(t-t0-0.35)
        for k in range(3):   # dots running round the loop
            v=(u*1.3+k/3)%1.0; th=math.pi/2-math.pi*v; px,py=cxc+rx*math.cos(th),cyc+ry*math.sin(th)
            d.ellipse((px-12,py-12,px+12,py+12),fill=(255,255,255,int(230*a)))
    b.alpha_composite(L)

def adena_counter(b,t,t0,t1):
    a=life(t,t0,t1)
    if a<=0: return
    p=t-t0; v=min(999999999,int(10**(3+p*10)))
    L,_=text_layer('+'+fmt_sp(v),UNB(92,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.2)
    if L.width>1000: L=scaled(L,1000/L.width)
    L=scaled(L,lerp(0.7,1.0,back(p/0.2))); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(300-L.height/2)))
    L2,_=text_layer('АДЕНА',OSW(52,650),GOLD2+(255,),stroke=5,sfill=(10,8,6)); b.alpha_composite(fade_in(L2,a),(int(W/2-L2.width/2),int(392-L2.height/2)))

@functools.lru_cache(None)
def pay_dialog(hov):
    pw,ph=880,390; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,58,50+pw,58+ph),radius=22,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    x0,y0=40,40
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=22,fill=(30,28,32,250),outline=(150,150,160,255),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+78),radius=22,fill=(58,56,66,255)); d.rectangle((x0,y0+56,x0+pw,y0+78),fill=(58,56,66,255))
    d.text((x0+36,y0+40),'Lineage II',font=INTB(40,700),fill=(235,235,240,255),anchor='lm')
    d.text((x0+pw/2,y0+160),'Оплатить подписку?',font=INTB(54,700),fill=(245,245,245,255),anchor='mm')
    for k,(lab,col) in enumerate((('ДА',(70,110,200)),('НЕТ',(84,82,92)))):
        bx0=x0+pw/2-300+k*330; by0=y0+ph-120
        c_=tuple(min(255,int(v*1.25)) for v in col) if hov==k else col
        d.rounded_rectangle((bx0,by0,bx0+270,by0+80),radius=16,fill=c_+(255,),outline=(255,255,255,255) if hov==k else None,width=3)
        d.text((bx0+135,by0+40),lab,font=INTB(44,700),fill=(255,255,255,255),anchor='mm')
    return P
def pay_show(b,t,t0,t1,cy=900):
    """«Оплатить подписку?» — the cursor hesitates between ДА and НЕТ"""
    a=life(t,t0,t1,0.08)
    if a<=0: return
    p=t-t0; u=0.5+0.5*math.sin((t-t0)*4.2-1.2); hov=0 if u<0.42 else (1 if u>0.58 else -1)
    P=pay_dialog(hov).copy(); d=ImageDraw.Draw(P)
    x=lerp(40+440-300+135,40+440+30+135,u)+40; y=40+390-120+58
    d.polygon([(x,y),(x,y+56),(x+14,y+43),(x+26,y+68),(x+36,y+63),(x+24,y+39),(x+42,y+39)],fill=(255,255,255,255),outline=(0,0,0,255))
    s_=lerp(0.85,1.0,eout(p/0.15)); L=scaled(P,s_)
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(cy-L.height/2)))

def story_graphics(b,t):
    coin_rain(b,t,w(9)-0.08,c(17)-0.06)
    slap(b,note_img(('Корея · сентябрь 2003',),700,41,sizes=(84,)),540,330,t,w(17)-0.04,c(20)-0.12,rot=-3)
    pop_show(b,t,w(20)-0.04,c(25)-0.05,card_img('ОТКРЫТАЯ БЕТА','Lineage II · Корея',(14,18,28),BLUE,tsize=78),540,900,float_=False)
    slap(b,note_img(('24 сентября',),520,43,sizes=(84,)),540,330,t,w(28)-0.04,c(31)-0.12,rot=3)
    pop_show(b,t,w(31)-0.04,c(33)-0.05,card_img('ОБНОВЛЕНИЕ','Prelude',(26,18,10),GOLD2,tsize=84),540,WY+WH/2,float_=False)
    slap(b,note_img(('26 сентября',),520,45,sizes=(84,)),540,330,t,w(34)-0.04,c(37)-0.12,rot=-2)
    rows_panel(b,t,w(37)-0.04,c(41)-0.05,'ФОРУМ',[(w(38)-0.05,None,'дюп вещей'),(w(39)+0.15,None,'баг кристаллов')],y0=760,tfs=52)
    stamp_show(b,t,w(41)-0.04,c(47)-0.06,'БАГ №1',330,col=RED,size=100,rot=-6)
    trade_window(b,t,w(47)-0.04,c(57)-0.05,w(49)-0.06,w(53)-0.04,w(55)-0.02)
    stamp_show(b,t,w(57)-0.04,c(63)-0.06,'БАГ №2',330,col=RED,size=100,rot=5)
    price_glitch(b,t,w(59)-0.04,c(66)-0.05,w(64)-0.04)
    gy=[WY+WH/2-210,WY+WH/2,WY+WH/2+210]
    chain(b,t,[(w(66)-0.04,'КУПИЛ',(26,18,10),GOLD2),(w(67)-0.04,'КРИСТАЛЛЫ',(14,18,28),BLUE),(w(70)-0.04,'ПРОДАЛ',(26,18,10),GOLD2)],c(74)-0.05,gap=210)
    loop_arrow(b,t,w(71)-0.04,c(74)-0.05,gy)
    adena_counter(b,t,w(72)-0.06,c(74)-0.05)
    stamp_show(b,t,w(79)-0.04,c(81)-0.06,'ХАОС',int(H*0.42),col=RED,size=150,rot=-7)
    slap(b,note_img(('утро 26 сентября',),640,47,sizes=(84,)),540,330,t,w(81)-0.04,c(86)-0.12,rot=2)
    pop_show(b,t,w(83)-0.04,c(86)-0.05,card_img('ЭКСТРЕННЫЙ ПАТЧ',None,(40,12,14),(255,170,160),tsize=64),540,900,float_=False)
    pop_show(b,t,w(92)-0.04,c(95)-0.05,card_img('ОТКАТИТЕ СЕРВЕРА!','требуют игроки',(40,12,14),(255,170,160),tsize=58),540,WY+WH/2,float_=False)
    rows_panel(b,t,w(96)-0.04,c(105)-0.05,'ОТВЕТ NCSOFT',[(w(98)-0.05,None,'массового дюпа не было'),(w(102)-0.05,None,'отката не будет')],tfs=52)
    stamp_show(b,t,w(103)-0.04,c(105)-0.04,'ОТКАЗ',1010,col=RED,size=104,rot=-7)
    pay_show(b,t,w(110)-0.04,c(114)-0.05)
    slap(b,note_img(('октябрь 2003',),540,49,sizes=(84,)),540,330,t,w(114)-0.04,c(120)-0.12,rot=-3)
    pop_show(b,t,w(117)-0.04,c(120)-0.05,card_img('ПЛАТНЫЙ ЗАПУСК',None,(26,18,10),GOLD2,tsize=66),540,WY+WH/2,float_=False)
    slap(b,note_img(('IV квартал 2003',),600,51,sizes=(84,)),540,330,t,w(131)-0.04,c(134)-0.12,rot=2)
    coin_rain(b,t,w(134)-0.06,c(139)-0.06)

'''
i=s.index('def story_graphics(b,t):'); j=s.index('# ---------- end screen'); s=s[:i]+NEWG+s[j:]

COV='''@functools.lru_cache(None)
def cover_img():
    b=cover(gimg('press'),W,H,z=1.08,cx=0.5,cy=0.62).convert('RGBA')
    b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,60)))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rectangle((0,0,W,1180),fill=(0,0,0,175)); b.alpha_composite(g.filter(ImageFilter.GaussianBlur(70)))
    b.alpha_composite(vignette())
    big_line(b,'ИГРОКИ',300,124,(255,255,255))
    big_line(b,'СЛОМАЛИ',500,200,(240,48,40),stroke=12)
    big_line(b,'LINEAGE 2',720,210,None,stroke=0,gold=True)
    big_line(b,'ЗА НЕДЕЛЮ',920,124,(255,255,255))
    big_line(b,'ДО ЗАПУСКА',1070,124,(255,255,255))
    N=note_img(('дюп на триллион адены?',),920,61,sizes=(88,)); N=N.rotate(-2,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(N,(int(W/2-N.width/2),int(1330-N.height/2)))
    return b.convert('RGB')
'''
i=s.index('@functools.lru_cache(None)\ndef cover_img():'); j=s.index('def frame_at'); s=s[:i]+COV+s[j:]

swap("q2=eout((p-0.25)/0.2)*al; L2,_=text_layer(lab,UNB(72,800),(255,255,255,255),stroke=8,sfill=(10,8,6))\n",
     "q2=eout((p-0.25)/0.2)*al; L2,_=text_layer(lab,UNB(72,800),(255,255,255,255),stroke=8,sfill=(10,8,6))\n                if L2.width>1040: L2=scaled(L2,1040/L2.width)\n")
open(DST,'w').write(s); print('written',len(s.splitlines()),'lines')
