# builds docs/projects/l2m17/b/r.py from the l2m16 renderer (brand v2 style B «Кислота», iPhone mock-up, end card v5):
# new scenes, captions, enchant graphics (procedural sword, roulette 70/30, shatter + crystals, blessed rewind, 1/12 and 1/280 grids), cover.
# Run: python3 mk_r17.py
SRC='/home/user/explainer-video-releases/docs/projects/l2m16/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m17/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:80]; s=s.replace(old,new)
def cut(a,b,new):
    """replace s[a-marker : b-marker) (b kept)"""
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:60],b[:60])
    i=s.index(a); j=s.index(b); assert j>i; s=s[:i]+new+s[j:]

HEAD='''# l2m17 renderer: «Одна кнопка стирала месяц жизни» — enchanting in Lineage 2 (chances of the mobile L2Meta server).
# Brand v2 (STYLE env: A ice, B acid lime (default), C neon), iPhone mock-up, captions and the end card from l2m16 (v5, no new HeyGen).
# Footage = PC Lineage 2 from earlier videos (l2m09 epic_h/pvp_h/val_h/prison_h, l2m10 raid2, l2m07 town) + Markus's own iPhone
# recording (l2m15/b/shots/r_*). No generated images: the sword, roulette, shards and crystals are drawn here.
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]

# per-scene darkening ramp (final tap -> black)
swap("    g=grade(im,red=o.get('red',0.0),desat=desat,dark=o.get('dark',0.0),gold=o.get('gold',0.0))",
     "    dk=o.get('dark',0.0)\n    if 'dkramp' in o:\n        a,b_=o['dkramp']; dk=max(dk,0.94*ease((t-a)/(b_-a)))\n"
     "    g=grade(im,red=o.get('red',0.0),desat=desat,dark=dk,gold=o.get('gold',0.0))")

# ---------- scenes ----------
SCN='''# key moments (story time)
TSH0=w(8)                                  # hook: the +16 try fails on «стирала» -> the sword shatters
S1=(w(25)+0.1,w(28)-0.02,0.12,0.38,3)      # roulette spins: (t0, t1, from, target, whole turns); 1 -> success (green)
S2=(w(33)-0.12,w(34)+0.06,0.38,0.86,1)     # 2 -> fail (red)
TSH1=w(36)                                 # «рассыпается»
S3=(w(44)-0.06,w(46)+0.04,0.30,0.84,2)     # blessed scroll -> fail
SPINS=[S1,S2,S3]
REW0=w(47)+0.02; REWS=[REW0+k*0.095 for k in range(8)]   # blessed fail: +7 rolls back to +0
TAP=w(104)+0.38                            # final: the button is pressed -> cut to black (no result shown)
SC=[
 # «В Lineage 2 была кнопка, которая за секунду стирала месяц твоей жизни.» — PC mass battle, sword +15 + button
 (0.0, c(12),'epic_h','win',V(src=0.5,z0=1.0,z1=1.1,dark=0.3)),
 # «Заточка. Кидаешь свиток на меч: +1, +2, +3 — пока безопасно.»
 (c(12), c(25),'pvp_h','win',V(src=0.5,z0=1.05,z1=1.15,dark=0.35,tr=('flash',0.1))),
 # «Дальше — казино. Повезло: меч сильнее и светится.»
 (c(25), c(33),'raid2','win',V(src=49.6,z0=1.0,z1=1.1,dark=0.35,tr=('flash',0.08))),
 # «Не повезло — он рассыпается в кристаллы.»
 (c(33), c(39),'val_h','win',V(src=1.0,z0=1.05,z1=1.12,dark=0.3,tr=('flashred',0.12))),
 # «Благословенный свиток меч не ломал, зато при неудаче сбрасывал заточку в ноль.»
 (c(39), c(51),'prison_h','win',V(src=0.5,z0=1.0,z1=1.12,dark=0.3,tr=('flash',0.1))),
 # «У кузнеца собиралась толпа — посмотреть, как кто-то точит.» — iPhone, crowd in Giran (Markus's recording)
 (c(51), c(59),'r_crowd','mob',V(src=0.4,grow=(c(51),c(51)+0.45,1.9),z0=1.0,z1=1.08,tr=('flash',0.12))),
 # «А того, кто сломал на +11, помнил весь сервер.» — the packed square, push in
 (c(59), c(69),'r_square','mob',V(src=8.0,z0=1.0,z1=1.3,cx=0.4,cy=0.6,tr=('flash',0.08))),
 # «Я посчитал по шансам мобильной L2Meta:» — iPhone, Giran gameplay
 (c(69), c(76),'r_menu','mob',V(src=0.2,z0=1.0,z1=1.08,tr=('flash',0.1))),
 # «после +3 у меча — 70% за попытку.» — chance panel, phone lower
 (c(76), c(84),'r_classic','mob',V(src=1.6,z0=1.0,z1=1.06,py=960,k=0.82,tr=('flash',0.08))),
 # «До +10 доживёт примерно каждый двенадцатый меч.» — 12 swords, 11 break
 (c(84), c(92),'town','win',V(src=0.5,z0=1.0,z1=1.1,dark=0.5,desat=0.3,tr=('flash',0.1))),
 # «До +16 — один из двухсот восьмидесяти.» — 280 swords, one survives
 (c(92), c(99),'epic_h','win',V(src=9.0,z0=1.05,z1=1.15,dark=0.55,desat=0.5,tr=('flash',0.08))),
 # «Ну что, рискнёшь на +4? Пиши, до скольки точил ты.» — sword +3, button; the tap cuts to black
 (c(99), AV0+DROP+0.05,'val_h','win',V(src=6.0,z0=1.05,z1=1.15,dark=0.3,dkramp=(TAP,TAP+0.16),tr=('flash',0.12))),
]
'''
cut('SC=[\n','\n# ---------- iPhone mock-up',SCN)

# ---------- captions ----------
CAPS='''KEY={'кнопка','месяц','жизни','заточка','+1','+2','+3','безопасно','казино','светится','кристаллы','благословенный','ноль',
     'толпа','+11','сервер','l2meta','70%','+10','12-й','+16','1','280','+4','пиши','мобильную','ссылке','профиля'}
DISP={1:'Lineage 2',2:None,17:'+1,',18:None,19:'+2,',20:None,21:'+3,',22:None,64:'+11,',65:None,73:'мобильной',74:'L2Meta:',75:None,
      77:'+3',78:None,85:'+10',86:None,87:'доживёт',90:'12-й',93:'+16',94:None,95:'1',96:'из',97:'280.',98:None,101:'рискнёшь',
      103:'+4?',104:None}
DISPC={}
HIDE=[]'''
cut('KEY={',"\n\ndef build_groups():",CAPS)

# ---------- story graphics ----------
SG='''# ---------- l2m17 graphics: enchanting ----------
SWX,SWY,SWL=540,740,540        # hero sword centre / height
LBY=330                        # level label («+3») y
STY=168                        # status pill y
BTY=1090                       # button / roulette y
WHT=(255,255,255); FAIL=(214,46,40)
@functools.lru_cache(None)
def blade_img(L,tint=None):
    """procedural sword pointing up, height L (drawn 2x, downsampled); tint greys it toward a colour"""
    s_=2; h_=int(L)*s_; w_=int(L*0.42)*s_; cx=w_/2; u=h_/560.0
    I=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(I)
    bw=33*u; tip=6*u; sh=74*u; base=398*u; lw=max(1,int(3*u))
    d.polygon([(cx,tip),(cx-bw,tip+sh),(cx-bw,base),(cx,base)],fill=(230,236,246,255))
    d.polygon([(cx,tip),(cx+bw,tip+sh),(cx+bw,base),(cx,base)],fill=(146,156,176,255))
    d.line([(cx-bw+lw,tip+sh),(cx-bw+lw,base)],fill=(255,255,255,255),width=lw)
    d.line([(cx,tip+sh+8*u),(cx,base-18*u)],fill=(104,114,134,255),width=max(1,int(7*u)))
    gy=base; met=(72,76,88,255); hi=(196,202,214,255)
    d.ellipse((cx-104*u,gy-6*u,cx-72*u,gy+30*u),fill=met,outline=hi,width=lw)
    d.ellipse((cx+72*u,gy-6*u,cx+104*u,gy+30*u),fill=met,outline=hi,width=lw)
    d.rounded_rectangle((cx-90*u,gy,cx+90*u,gy+26*u),radius=int(12*u),fill=met,outline=hi,width=lw)
    d.ellipse((cx-14*u,gy-1*u,cx+14*u,gy+27*u),fill=ACC+(255,),outline=(20,24,16,255),width=lw)
    d.rectangle((cx-12*u,gy+26*u,cx+12*u,gy+120*u),fill=(48,36,30,255))
    for k in range(7):
        yy=gy+34*u+k*12.5*u; d.line([(cx-12*u,yy),(cx+12*u,yy+6*u)],fill=(92,70,54,255),width=max(1,int(4*u)))
    d.ellipse((cx-21*u,gy+118*u,cx+21*u,gy+158*u),fill=(178,184,196,255),outline=(90,94,104,255),width=lw)
    d.ellipse((cx-8*u,gy+130*u,cx+8*u,gy+146*u),fill=ACC+(255,))
    I=I.resize((w_//s_,h_//s_),Image.LANCZOS)
    if tint:
        a=np.asarray(I).astype(np.float32); g=a[...,:3].mean(2,keepdims=True)/255
        a[...,:3]=np.array(tint,np.float32)*(0.45+0.7*g); I=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    return I
@functools.lru_cache(None)
def blade_aura(L):
    S=blade_img(L); pad=int(L*0.25)
    A=Image.new('RGBA',(S.width+2*pad,S.height+2*pad),(0,0,0,0)); A.alpha_composite(S,(pad,pad))
    g2=glow(A,ACC,rad=max(10,L//9),k=1.5); g2.alpha_composite(glow(A,ACC,rad=max(4,L//24),k=2.4)); return g2
@functools.lru_cache(None)
def blade_flat(L,col):
    S=blade_img(L); F_=Image.new('RGBA',S.size,col+(0,)); F_.putalpha(S.getchannel('A')); return F_
@functools.lru_cache(None)
def shadow_plate(w_,h_,amax=170):
    yy,xx=np.mgrid[0:h_,0:w_]; dd=np.sqrt(((xx-w_/2)/(w_/2))**2+((yy-h_/2)/(h_/2))**2)
    P=Image.new('RGBA',(w_,h_),(0,0,0,255)); P.putalpha(Image.fromarray((np.clip(1-dd,0,1)**1.2*amax).astype(np.uint8))); return P
def star(d,x,y,r,col,a):
    q=r*0.24
    d.polygon([(x,y-r),(x+q,y-q),(x+r,y),(x+q,y+q),(x,y+r),(x-q,y+q),(x-r,y),(x-q,y-q)],fill=col+(int(255*max(0,min(1,a))),))
def draw_sword(b,t,x,y,L,a=1.0,gl=0.0,grey=0.0,fl=0.0,flc=WHT,sc=1.0,spark=True):
    if a<=0.01: return
    if gl>0.01:
        A=scaled(blade_aura(L),sc); pulse=0.8+0.2*math.sin(t*7.0)
        b.alpha_composite(fade_in(A,gl*pulse*a),(int(x-A.width/2),int(y-A.height/2)))
    S=blade_img(L)
    if grey>0.01: S=Image.blend(S,blade_img(L,(96,98,106)),min(1.0,grey))
    S=scaled(S,sc); b.alpha_composite(fade_in(S,a),(int(x-S.width/2),int(y-S.height/2)))
    if fl>0.01:
        F_=scaled(blade_flat(L,flc),sc); b.alpha_composite(fade_in(F_,min(1,fl)*a),(int(x-F_.width/2),int(y-F_.height/2)))
    if spark and gl>0.3 and L>=200:
        O=Image.new('RGBA',(int(L*0.7),int(L*1.1)),(0,0,0,0)); d=ImageDraw.Draw(O); R=random.Random(4)
        for k in range(12):
            ph=(t*0.9+R.random())%1.0; px=O.width/2+R.uniform(-0.09,0.09)*L; py=O.height*(0.78-0.62*ph)
            star(d,px,py,R.uniform(0.012,0.028)*L*(1-abs(ph-0.5)),(240,255,210),gl*math.sin(ph*math.pi))
        b.alpha_composite(fade_in(O,a),(int(x-O.width/2),int(y-O.height/2)))
def shards_on(d,t,tb,x,y,L,n=46,seed=7,dur=1.4):
    dt=t-tb
    if dt<0 or dt>dur: return
    R=random.Random(seed)
    for k in range(n):
        px=x+R.uniform(-0.06,0.06)*L; py=y+R.uniform(-0.45,0.22)*L
        vx=R.uniform(-1,1)*L*1.6; vy=R.uniform(-1.7,-0.2)*L; g_=L*4.4
        sx=px+vx*dt; sy=py+vy*dt+0.5*g_*dt*dt
        rot=R.uniform(0,6.28)+R.uniform(-10,10)*dt; sz=R.uniform(0.02,0.055)*L
        al=1.0 if dt<dur*0.55 else max(0.0,1-(dt-dur*0.55)/(dur*0.45))
        col=R.choice([(236,240,250),(170,182,200),(196,238,255),ACC])
        d.polygon([(sx+sz*math.cos(rot+q),sy+sz*0.7*math.sin(rot+q)) for q in (0.0,2.2,4.1)],fill=col+(int(255*al),))
def burst(b,t,tb,x,y,L,col=(220,246,255)):
    dt=t-tb
    if not (0<=dt<0.3): return
    P=scaled(shadow_plate(400,400,255),(L*0.5+L*1.4*eout(dt/0.3))/400)
    F_=Image.new('RGBA',P.size,col+(0,)); F_.putalpha(P.getchannel('A').point(lambda v:int(v*0.8*(1-dt/0.3)**1.5)))
    b.alpha_composite(F_,(int(x-F_.width/2),int(y-F_.height/2)))
def gem(d,cx,cy,s_,a):
    A_=int(255*a)
    d.polygon([(cx,cy-s_),(cx+s_*0.72,cy-s_*0.18),(cx,cy+s_),(cx-s_*0.72,cy-s_*0.18)],fill=(140,214,255,A_),outline=(255,255,255,A_))
    d.polygon([(cx,cy-s_),(cx-s_*0.72,cy-s_*0.18),(cx,cy-s_*0.05)],fill=(214,246,255,A_))
    d.line([(cx-s_*0.72,cy-s_*0.18),(cx+s_*0.72,cy-s_*0.18)],fill=(255,255,255,A_),width=2)
def crystals(b,t,tb,x,y,L,t1,floor=1010,n=7,seed=11):
    dt=t-tb-0.05
    if dt<0: return
    a0=life(t,tb,t1,0.05,0.15)
    if a0<=0: return
    R=random.Random(seed); O=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(O)
    for k in range(n):
        fx=x+(k-(n-1)/2)*L*0.14+R.uniform(-12,12); y0=y-0.1*L+R.uniform(-0.1,0.1)*L; vy0=-R.uniform(0.6,1.2)*L; g_=L*5.0
        T_=(-vy0+math.sqrt(vy0*vy0+2*g_*(floor-y0)))/g_
        if dt<T_: yy=y0+vy0*dt+0.5*g_*dt*dt; xx=x+(fx-x)*dt/T_
        else:
            tl=dt-T_; yy=floor-abs(math.sin(tl*13))*L*0.06*math.exp(-tl*6); xx=fx
        sz=L*R.uniform(0.04,0.055); gem(d,xx,yy,sz,a0)
        ph=(t*1.3+k*0.37)%1.6
        if dt>T_ and ph<0.35: star(d,xx+sz*0.3,yy-sz*0.5,sz*0.7,(255,255,255),a0*math.sin(ph/0.35*math.pi))
    b.alpha_composite(O)
@functools.lru_cache(None)
def scroll_img(sz):
    s_=2; w_,h_=int(sz*1.5)*s_,sz*s_; u=h_/100
    I=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(I)
    d.rectangle((14*u,18*u,w_-14*u,h_-18*u),fill=(236,216,170,255))
    for x0 in (2*u,w_-26*u): d.rounded_rectangle((x0,8*u,x0+24*u,h_-8*u),radius=int(12*u),fill=(200,170,120,255),outline=(120,90,56,255),width=int(3*u))
    for k in range(3):
        yy=34*u+k*14*u; d.line((40*u,yy,w_-40*u,yy),fill=(150,120,80,255),width=int(4*u))
    d.ellipse((w_/2-10*u,h_-38*u,w_/2+10*u,h_-18*u),fill=FAIL+(255,))
    return I.resize((w_//s_,h_//s_),Image.LANCZOS)
def scroll_fly(b,t,t0,t1,x0,y0,x1,y1):
    if not (t0<=t<t1+0.4): return
    if t<t1:
        p=ease((t-t0)/(t1-t0)); I=scroll_img(110).rotate(lerp(22,-8,p),resample=Image.BICUBIC,expand=True)
        I=scaled(I,lerp(1.0,0.5,p)); a=min(1,(t-t0)/0.08)*(1 if t<t1-0.06 else (t1-t)/0.06)
        b.alpha_composite(fade_in(I,a),(int(lerp(x0,x1,p)-I.width/2),int(lerp(y0,y1,p)+math.sin(p*math.pi)*-60-I.height/2)))
    else:
        dt=t-t1; O=Image.new('RGBA',(500,500),(0,0,0,0)); d=ImageDraw.Draw(O)
        for k in range(10):
            an=k*0.628+0.3; r_=40+220*eout(dt/0.4); star(d,250+r_*math.cos(an),250+r_*math.sin(an),16*(1-dt/0.4)+4,(240,255,200),1-dt/0.4)
        b.alpha_composite(O,(int(x1-250),int(y1-250)))
@functools.lru_cache(None)
def btn_img(s_,hot):
    f=UNB(62,900); tw=f.getlength(s_); pw,ph=int(tw+150),124
    P=Image.new('RGBA',(pw+80,ph+90),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,54,40+pw,54+ph),radius=62,fill=(0,0,0,170)); P=P.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,48,40+pw,48+ph),radius=62,fill=tuple(int(v*0.45) for v in ACC2)+(255,))
    d.rounded_rectangle((40,40,40+pw,40+ph),radius=62,fill=(ACC if hot else ACC2)+(255,))
    d.text((40+pw/2,40+ph/2),s_,font=f,fill=INK+(255,),anchor='mm'); return P
def button(b,t,t0,t1,s_,presses=(),y=BTY,pulse=False):
    a=life(t,t0,t1,0.1)
    if a<=0: return
    sc=lerp(0.6,1.0,back((t-t0)/0.25)); hot=False
    for tp in presses:
        q=t-tp
        if 0<=q<0.22: sc*=lerp(0.88,1.0,eout(q/0.22)); hot=True
    if pulse: sc*=1+0.035*math.sin(t*10)
    I=scaled(btn_img(s_,hot),sc); b.alpha_composite(fade_in(I,a),(int(W/2-I.width/2),int(y-I.height/2)))
    for tp in presses:
        q=t-tp
        if 0<=q<0.45:
            O=Image.new('RGBA',(420,420),(0,0,0,0)); d=ImageDraw.Draw(O); r_=30+160*eout(q/0.45); al=int(235*(1-q/0.45)*a)
            d.ellipse((210-r_,210-r_,210+r_,210+r_),outline=(255,255,255,al),width=8)
            if q<0.16: d.ellipse((184,184,236,236),fill=(255,255,255,int(al*0.7)))
            b.alpha_composite(O,(int(W/2+70-210),int(y-210)))
RX0,RX1=150,930
def roul_v(t,spins=None):
    v=None
    for t0,t1,v0,tg,turns in (spins or SPINS):
        if t>=t0: v=(v0+(turns+tg-v0)*eout((t-t0)/(t1-t0)))%1.0 if t<t1 else tg
    return v
def roul_ticks(sp,step=0.1):
    """times when the needle crosses a 10% mark (mix: picker ticks)"""
    t0,t1,v0,tg,turns=sp; out=[]; last=math.floor(v0/step); tt=t0
    while tt<t1:
        tt+=0.004; u=v0+(turns+tg-v0)*eout((tt-t0)/(t1-t0)); k=math.floor(u/step)
        if k!=last: out.append(tt); last=k
    return out
def roulette(b,t,t0,t1):
    a=life(t,t0,t1,0.12)
    if a<=0: return
    v=roul_v(t); O=Image.new('RGBA',(W,240),(0,0,0,0)); d=ImageDraw.Draw(O); y0=90; h_=74; xm=RX0+(RX1-RX0)*0.7
    d.rounded_rectangle((RX0-10,y0-10,RX1+10,y0+h_+10),radius=24,fill=(0,0,0,180))
    d.rounded_rectangle((RX0,y0,xm,y0+h_),radius=16,fill=ACC2+(255,)); d.rectangle((xm-16,y0,xm,y0+h_),fill=ACC2+(255,))
    d.rounded_rectangle((xm,y0,RX1,y0+h_),radius=16,fill=FAIL+(255,)); d.rectangle((xm,y0,xm+16,y0+h_),fill=FAIL+(255,))
    d.text(((RX0+xm)/2,y0+h_/2),'УСПЕХ 70%',font=UNB(40,900),fill=INK+(255,),anchor='mm')
    d.text(((xm+RX1)/2,y0+h_/2),'30%',font=UNB(40,900),fill=WHT+(255,),anchor='mm')
    for t0_,t1_,_,tg,_ in SPINS:
        if t1_<=t<t1_+0.5:
            q=1-(t-t1_)/0.5; x0_,x1_=(RX0,xm) if tg<0.7 else (xm,RX1)
            d.rounded_rectangle((x0_-5,y0-5,x1_+5,y0+h_+5),radius=18,outline=(255,255,255,int(255*q)),width=7)
    if v is not None:
        x=RX0+(RX1-RX0)*v
        d.line((x,y0-6,x,y0+h_+12),fill=(0,0,0,200),width=12); d.line((x,y0-6,x,y0+h_+12),fill=WHT+(255,),width=6)
        d.polygon([(x-22,y0-40),(x+22,y0-40),(x,y0-6)],fill=WHT+(255,),outline=(0,0,0,255))
    b.alpha_composite(fade_in(O,a),(0,int(BTY-y0-h_/2)))
# level label timeline: (from, text|None, colour, shake)
LV=[(0.0,'+15',ACC,0),(w(7)-0.05,'+16?',WHT,0),(TSH0,None,WHT,0),
    (c(12)+0.05,'+0',WHT,0),(w(17)-0.04,'+1',ACC,0),(w(19)-0.04,'+2',ACC,0),(w(21)-0.04,'+3',ACC,0),
    (w(25)+0.1,'+4?',WHT,0),(S1[1],'+4',ACC,0),(S2[0],'+5?',WHT,0),(S2[1],'+5',FAIL,1),(TSH1,None,WHT,0),
    (c(39)+0.05,'+7',ACC,0),(S3[0],'+8?',WHT,0),(S3[1],'+8',FAIL,1)]+[(tr,f'+{7-k}',FAIL,0) for k,tr in enumerate(REWS)]+[
    (w(50)-0.04,'+0',FAIL,1),(c(51),None,WHT,0),
    (c(99)+0.05,'+3',ACC,0),(w(103)-0.04,'+4?',WHT,0),(TAP,None,WHT,0)]
def level_label(b,t):
    cur=None
    for e in LV:
        if e[0]<=t: cur=e
    if not cur or cur[1] is None: return
    t0,s_,col,sh=cur; p=(t-t0)/0.22
    L=big_txt(s_,175,col); L=scaled(L,lerp(1.4,1.0,back(p)) if p<1 else 1.0)
    dx=sh*math.sin(t*90)*14*max(0,1-(t-t0)/0.5)
    b.alpha_composite(L,(int(W/2-L.width/2+dx),int(LBY-L.height/2)))
def fl_at(t,ts,dur=0.28):
    return max([max(0.0,1-(t-x)/dur) for x in ts if x<=t]+[0.0])
def shake_at(t,ts,dur=0.45):
    v=fl_at(t,ts,dur); return math.sin(t*85)*16*v
@functools.lru_cache(None)
def grid280(state):
    I=Image.new('RGBA',(W,H),(0,0,0,0))
    S=blade_img(54) if state=='on' else fade_in(blade_img(54,(84,86,94)),0.6)
    S=S.rotate(-38,resample=Image.BICUBIC,expand=True)
    for rr in range(G2R):
        for cc in range(G2C):
            if (cc,rr)==KEEP2: continue
            x=G2X0+cc*G2DX; y=G2Y0+rr*G2DY; I.alpha_composite(S,(int(x-S.width/2),int(y-S.height/2)))
    return I
G2C,G2R,G2DX,G2DY=20,14,50,52; G2X0,G2Y0=540-9.5*50,770-6.5*52; KEEP2=(13,8)
G12P=[(540+(cc-1.5)*228,790+(rr-1)*232) for rr in range(3) for cc in range(4)]; KEEP12=5
_o=[i for i in range(12) if i!=KEEP12]; random.Random(5).shuffle(_o)
G12B={i:w(86)+k*0.105 for k,i in enumerate(_o)}          # break times (mix: one crack each)

def story_graphics(b,t):
    # dark plate under the hero sword
    if t<c(51) or c(99)<=t<TAP+0.1: b.alpha_composite(shadow_plate(760,1080),(SWX-380,SWY-560))
    # --- hook: +15 sword, the button, the +16 try shatters it
    if t<TSH0: draw_sword(b,t,SWX,SWY+math.sin(t*2.2)*6,SWL,gl=1.0,fl=fl_at(t,[w(7)-0.05],0.3))
    if TSH0<=t<c(12):
        burst(b,t,TSH0,SWX,SWY,SWL); O=Image.new('RGBA',(W,H),(0,0,0,0)); shards_on(ImageDraw.Draw(O),t,TSH0,SWX,SWY,SWL); b.alpha_composite(O)
        crystals(b,t,TSH0,SWX,SWY,SWL,c(12)-0.05)
    button(b,t,w(4)-0.04,TSH0-0.02,'ТОЧИТЬ',presses=(w(7)-0.05,))
    slap(b,sticker_img('−1 МЕСЯЦ ЖИЗНИ',72,bg=FAIL,fg=WHT),540,LBY,t,w(9)-0.04,c(12)-0.1,rot=-3)
    # --- safe +1..+3
    if c(12)<=t<TSH1:
        pop=lerp(0.6,1.0,back((t-c(12))/0.3))
        gl=eout((t-S1[1])/0.35) if t>=S1[1] else 0.0
        fl=max(fl_at(t,[w(16)+0.12,w(17)-0.04,w(19)-0.04,w(21)-0.04]),fl_at(t,[S1[1]],0.4))
        flr=fl_at(t,[S2[1]],0.5)
        draw_sword(b,t,SWX+shake_at(t,[S2[1]]),SWY+math.sin(t*2.2)*6,SWL,gl=gl*(1-flr),fl=flr if flr>0 else fl,flc=FAIL if flr>0 else WHT,sc=pop)
    scroll_fly(b,t,w(14)-0.04,w(16)+0.12,900,230,SWX,SWY-80)
    button(b,t,c(12)+0.1,w(25)-0.06,'ТОЧИТЬ',presses=(w(17)-0.12,w(19)-0.12,w(21)-0.12))
    if TSH1<=t<c(39):
        burst(b,t,TSH1,SWX,SWY,SWL,(255,200,190)); O=Image.new('RGBA',(W,H),(0,0,0,0)); shards_on(ImageDraw.Draw(O),t,TSH1,SWX,SWY,SWL,seed=9); b.alpha_composite(O)
        crystals(b,t,TSH1,SWX,SWY,SWL,c(39)-0.05,seed=13)
    # --- casino
    roulette(b,t,w(25)-0.04,TSH1+0.3)
    roulette(b,t,c(39)+0.05,c(51)-0.05)
    # --- blessed scroll: +7, fail -> rolls back to +0
    if c(39)<=t<c(51):
        pop=lerp(0.6,1.0,back((t-c(39))/0.3)); rw=ease((t-REW0)/0.7) if t>=REW0 else 0.0
        flr=fl_at(t,[S3[1]],0.5)
        draw_sword(b,t,SWX+shake_at(t,[S3[1],w(50)-0.04]),SWY+math.sin(t*2.2)*6,SWL,gl=1.0-rw,grey=rw*0.75,fl=flr,flc=FAIL,sc=pop)
    # status pills
    pill_show(b,t,w(12)-0.04,w(23)-0.06,'ЗАТОЧКА',W/2,STY,sc=0.72)
    pill_show(b,t,w(23)-0.04,c(25),'БЕЗОПАСНО',W/2,STY,col=ACC,txt=INK,sc=0.72)
    pill_show(b,t,w(27)-0.04,c(33),'КАЗИНО',W/2,STY,col=FAIL,txt=WHT,sc=0.72)
    pill_show(b,t,w(38)-0.04,c(39),'МЕЧ → КРИСТАЛЛЫ',W/2,STY,col=FAIL,txt=WHT,sc=0.66)
    pill_show(b,t,w(39)-0.04,w(42)-0.06,'БЛАГОСЛОВЕННЫЙ СВИТОК',W/2,STY,col=(238,241,245),txt=INK,sc=0.6)
    pill_show(b,t,w(42)-0.04,w(46)-0.06,'МЕЧ НЕ ЛОМАЕТСЯ',W/2,STY,col=ACC,txt=INK,sc=0.66)
    pill_show(b,t,w(46)-0.04,c(51),'НЕУДАЧА → +0',W/2,STY,col=FAIL,txt=WHT,sc=0.66)
    level_label(b,t)
    # --- the blacksmith crowd
    pill_show(b,t,w(52)-0.04,c(59)-0.05,'ТОЛПА ЗРИТЕЛЕЙ',W/2,340,sc=0.76)
    slap(b,sticker_img('СЛОМАЛ НА +11',78,bg=FAIL,fg=WHT),540,340,t,w(62)-0.04,c(66)-0.06,rot=-3)
    pill_show(b,t,w(66)-0.04,c(69)-0.05,'ВЕСЬ СЕРВЕР ПОМНИТ',W/2,340,sc=0.74)
    # --- the maths
    pop_show(b,t,w(73)-0.04,c(76)-0.05,card_img('L2META','неофициальный сервер · мобильная',PANEL,ACC,tsize=84),540,320,float_=False)
    rows_panel(b,t,w(76)-0.04,c(84)-0.05,'ШАНС ЗАТОЧКИ ОРУЖИЯ',
               [(w(77)-0.04,'+1–3','100% · безопасно'),(w(81)-0.04,'+4–12','70% за попытку'),(w(83)-0.04,'+16','35% за попытку')],
               y0=140,rh=92,num_w=290,nfs=54,tfs=48)
    nv=sum(min(1.0,max(0.0,eout((t-tk)/0.22))) for tk in (w(77)-0.04,w(81)-0.04,w(83)-0.04))
    foot(b,t,w(77)-0.04,c(84)-0.05,'физическое оружие · вики L2Meta',int(140+96+max(1.0,nv)*104+24))
    # 1 of 12
    if c(84)<=t<c(92):
        a=life(t,c(84),c(92)-0.05,0.1)
        b.alpha_composite(fade_in(shadow_plate(1080,900,190),a),(0,790-450))
        O=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(O)
        for i,(x,y) in enumerate(G12P):
            ta=w(84)+i*0.035
            if t<ta: continue
            sc=lerp(0.5,1.0,back((t-ta)/0.22))
            if i==KEEP12:
                gl=eout((t-w(90)+0.04)/0.3) if t>=w(90)-0.04 else 0.0
                draw_sword(b,t,x,y,200,a=a,gl=gl,sc=sc*(1+0.08*gl),spark=False)
            elif t<G12B[i]: draw_sword(b,t,x,y,200,a=a,sc=sc,spark=False)
            else:
                q=t-G12B[i]; draw_sword(b,t,x,y+min(14,q*60),200,a=a*0.4,grey=1.0,fl=max(0,1-q/0.2),flc=FAIL,spark=False)
                shards_on(d,t,G12B[i],x,y,200,n=9,seed=20+i,dur=0.7)
        b.alpha_composite(O)
        if t>=w(90)-0.04:
            x,y=G12P[KEEP12]; r_=128+6*math.sin(t*8); O=Image.new('RGBA',(W,H),(0,0,0,0))
            ImageDraw.Draw(O).ellipse((x-r_*0.7,y-r_,x+r_*0.7,y+r_),outline=ACC+(int(255*a),),width=7); b.alpha_composite(O)
    big_show(b,t,w(85)-0.04,w(90)-0.06,'ДО +10',LBY,150,col=WHT)
    big_show(b,t,w(90)-0.04,c(92)-0.05,'1 ИЗ 12',LBY,175)
    # 1 of 280
    if c(92)<=t<c(99):
        a=life(t,c(92),c(99)-0.05,0.1)
        b.alpha_composite(fade_in(shadow_plate(1080,960,200),a),(0,770-480))
        rv=eout((t-w(92)+0.04)/0.5); yc=int(G2Y0-30+rv*(G2R*G2DY+10))
        xc=int(G2X0-30+ease((t-w(94))/0.6)*(G2C*G2DX+10)) if t>=w(94) else 0
        if yc>0:
            L=Image.new('RGBA',(W,H),(0,0,0,0))
            if xc>0: L.paste(grid280('off').crop((0,0,xc,yc)),(0,0))
            L.paste(grid280('on').crop((xc,0,W,yc)),(xc,0))
            b.alpha_composite(fade_in(L,a) if a<1 else L)
            x=G2X0+KEEP2[0]*G2DX; y=G2Y0+KEEP2[1]*G2DY
            if yc>y:
                gl=eout((t-w(95)+0.04)/0.3) if t>=w(95)-0.04 else 0.0
                if gl<=0:
                    S=blade_img(54).rotate(-38,resample=Image.BICUBIC,expand=True); b.alpha_composite(fade_in(S,a),(int(x-S.width/2),int(y-S.height/2)))
                else: draw_sword(b,t,x,y,54,a=a,gl=gl,sc=1+1.2*gl,spark=False)
                if gl>0:
                    r_=76+6*math.sin(t*8); O=Image.new('RGBA',(W,H),(0,0,0,0))
                    ImageDraw.Draw(O).ellipse((x-r_*0.8,y-r_,x+r_*0.8,y+r_),outline=ACC+(int(255*a*gl),),width=6); b.alpha_composite(O)
    big_show(b,t,w(93)-0.04,w(95)-0.06,'ДО +16',LBY,150,col=WHT)
    big_show(b,t,w(95)-0.04,c(99)-0.05,'1 ИЗ 280',LBY,175)
    # --- final: +3, «+4?», the tap -> black
    if c(99)<=t<TAP+0.08:
        pop=lerp(0.6,1.0,back((t-c(99))/0.3)); a=1.0 if t<TAP else 1-(t-TAP)/0.08
        draw_sword(b,t,SWX,SWY+math.sin(t*2.2)*6,SWL,a=a,gl=0.0,fl=fl_at(t,[TAP],0.1),sc=pop)
    button(b,t,c(99)+0.1,TAP+0.02,'ТОЧИТЬ',presses=(TAP-0.04,),pulse=t>=w(103)-0.04)
    if TAP<=t<TAP+0.12:
        b.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,int(150*(1-(t-TAP)/0.12)))))
    slap(b,sticker_img('ПИШИ В КОММЕНТАХ',56),540,760,t,w(105)-0.04,AV0-0.05,rot=-3)

'''
cut('def story_graphics(b,t):','# ---------- end screen ----------',SG)

# ---------- cover ----------
COV='''@functools.lru_cache(None)
def cover_img():
    g=load('epic_h',int(5.6*FPS)+1)
    b=cover(grade(g,dark=0.5,desat=0.35),W,H).filter(ImageFilter.GaussianBlur(2)).convert('RGBA')
    b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,50)))
    b.alpha_composite(shadow_plate(1080,1300,200),(0,590))
    draw_sword(b,0.25,540,1240,760,gl=1.0)
    b.alpha_composite(vignette())
    big_line(b,'ДОТОЧИТЬ МЕЧ',330,118,(255,255,255))
    big_line(b,'ДО +16',555,250,ACC,stroke=12)
    S=sticker_img('1 ШАНС ИЗ 280',84,bg=FAIL,fg=WHT).rotate(-3,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(S,(int(W/2-S.width/2),int(800-S.height/2)))
    return b.convert('RGB')
'''
cut('@functools.lru_cache(None)\ndef cover_img():','def frame_at(fi):',COV)

open(DST,'w').write(s)
print('written',s.count('\n'),'lines')
