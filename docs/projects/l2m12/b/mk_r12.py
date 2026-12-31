# builds docs/projects/l2m12/b/r.py from the l2m11 engine + l2m12 scenes/graphics/cover (run: python3 mk_r12.py)
import re
SRC='/home/user/explainer-video-releases/docs/projects/l2m11/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m12/b/r.py'
s=open(SRC).read()
def cut(a,b=None):
    i=s.index(a); j=s.index(b,i) if b else len(s); return s[i:j]

HEAD='''# l2m12 renderer: «Студент, из-за которого обесточили японскую Lineage 2» (Kagawa police, July 2005: a Chinese exchange student
# relayed players from China into the Japanese Lineage II through his proxy; NC Japan had to cut power for 2 minutes on 6 March 2005).
# Engine, captions and the whole end card are taken from l2m11/l2m10 (end card v5 unchanged: logos, avatar av10, link pill + click,
# Markus's phone capture, «МОБИЛЬНАЯ LINEAGE 2» + iOS / Android) — avatar, phone frames and CTA voice are read from l2m10, no new HeyGen.
# New in l2m12: the cover is the first frame (COVER frames before the story), xAI images (b/gen/*.jpg) as 'img:' shots with
# Ken Burns + light effects (blinking LEDs, alarm / police light pulse, monitor flicker, power-off).
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
A=cut('import math','SC=[')
A=A.replace("L10=os.path.abspath(B+'../../l2m10')+'/'","L10=os.path.abspath(B+'../../l2m10')+'/'\nG12=B+'gen/'                      # xAI grok-imagine-image stills (720x1280)")

SCN='''SC=[
 # hook: "Из-за одного студента японскую Lineage 2 пришлось обесточить. А потом за ним пришла полиция."
 (0.0, c(9),'img:server','vert',V(z0=1.16,z1=1.03,fx='alarm',off=w(8)+0.12)),
 (c(9), c(15),'img:police','vert',V(z0=1.02,z1=1.12,fx='police',tr=('flashred',0.2))),
 # "Япония, 2005. Японские сервера линейки — только для своих: играть из-за границы запрещают правила."
 (c(15), c(17),'img:city','vert',V(z0=1.04,z1=1.12,tr=('dissolve',0.25))),
 (c(17), c(23),'town','win',V(src=2.0,z0=1.05,z1=1.12,dark=0.3)),
 (c(23), c(29),'walls','win',V(src=0.3,z0=1.05,z1=1.12,dark=0.35)),
 # "Но китайский студент из Фукуоки, двадцать шесть лет, ставит у себя прокси — и пускает на японские сервера игроков из Китая."
 (c(29), c(36),'img:dorm','vert',V(z0=1.0,z1=1.1,cx=0.3,fx='leds',tr=('dissolve',0.2))),
 (c(36), c(40),'img:switch','vert',V(z0=1.04,z1=1.14,fx='leds',dark=0.2)),
 (c(40), c(48),'field','win',V(src=3.0,z0=1.05,z1=1.15,dark=0.5)),
 # "Они фармят адену и шмот, а студент продаёт добычу на японских аукционах."
 (c(48), c(51),'img:farm','vert',V(z0=1.02,z1=1.12,fx='screens',tr=('flash',0.12))),
 (c(51), c(53),'epic_h','win',V(src=8.0,z0=1.05,z1=1.12)),
 (c(53), c(60),'town','win',V(src=6.0,z0=1.05,z1=1.12,dark=0.3)),
 # "За девять месяцев — около десяти миллионов иен. Это примерно девяносто тысяч долларов."
 (c(60), c(67),'epic_h','win',V(src=0.5,z0=1.05,z1=1.12,gold=0.2,dark=0.3)),
 (c(67), c(72),'arch_boom','win',V(src=0.3,z0=1.05,z1=1.12,dark=0.35)),
 # "В январе японский игрок жалуется: не могу зайти в игру. Компания предупреждает студента через провайдера — бесполезно."
 (c(72), c(82),'castle','win',V(src=1.0,z0=1.05,z1=1.12,desat=0.3,dark=0.2,tr=('dissolve',0.2))),
 (c(82), c(89),'img:dorm','vert',V(z0=1.14,z1=1.22,cx=0.2,cy=0.55,fx='leds',dark=0.3)),
 # "Шестого марта нагрузка такая, что японский офис NCsoft на две минуты вырубает питание."
 (c(89), c(93),'img:switch','vert',V(z0=1.14,z1=1.24,fx='leds_fast',tr=('flashred',0.2))),
 (c(93), c(102),'img:server','vert',V(z0=1.02,z1=1.14,cx=0.6,fx='alarm',off=w(100)+0.1)),
 # "Девятнадцатого июля студента арестовывают."
 (c(102), c(104),'img:police','vert',V(z0=1.12,z1=1.2,cx=0.62,fx='police',tr=('flashred',0.2))),
 (c(104), c(106),'img:cuffs','vert',V(z0=1.0,z1=1.1)),
 # "Но не за кражу и не за взлом, а за срыв работы компании через компьютер."
 (c(106), c(114),'prison_h','win',V(src=1.0,z0=1.05,z1=1.12,dark=0.5)),
 (c(114), c(121),'hg_court','win',V(src=0.0,speed=0.6,z0=1.0,z1=1.1,cy=0.2,dark=0.4)),
 # "Для прокси — первый такой случай в Японии."
 (c(121), c(129),'img:city','vert',V(z0=1.12,z1=1.2,cx=0.7,cy=0.6,dark=0.3,tr=('flash',0.12))),
 # "А в сентябре берут второго — владельца компьютерного магазина в Токио."
 (c(129), c(133),'img:police','vert',V(z0=1.0,z1=1.06,cx=0.3,fx='police',tr=('flashred',0.2))),
 (c(133), c(140),'img:pcshop','vert',V(z0=1.04,z1=1.14,dark=0.15)),
 # "Ущерб компания оценила в сорок три миллиона иен."
 (c(140), c(147),'raid2','win',V(src=12.0,z0=1.05,z1=1.12,dark=0.4)),
 # "Вот на что шли люди ради линейки. Тебе прокси не понадобится."
 (c(147), c(154),'anth_v','vert',V(src=1.6,z0=1.12,z1=1.0,dark=0.15,tr=('dissolve',0.25))),
 (c(154), AV0+DROP+0.05,'epic_h','win',V(src=3.0,z0=1.05,z1=1.15,gold=0.25,tr=('flash',0.15))),
]

# ---------- generated stills (xAI) + light effects ----------
@functools.lru_cache(None)
def gimg(name):
    im=Image.open(G12+name+'.jpg').convert('RGB')
    im=im.resize((W,int(round(im.height*W/im.width))),Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=1.6,percent=55,threshold=2))
@functools.lru_cache(None)
def gmask(name,kind):
    a=np.asarray(gimg(name)).astype(np.float32); mx=a.max(2); mn=a.min(2); sat=(mx-mn)/(mx+1)
    if kind=='led': m=np.clip((mx-150)/60,0,1)*np.clip((sat-0.35)/0.25,0,1)
    elif kind=='red': m=np.clip((a[...,0]-a[...,1]-50)/60,0,1)*np.clip((a[...,0]-110)/60,0,1)
    else: m=np.clip((mx-90)/80,0,1)            # 'bright': lit monitors
    return m.astype(np.float32)
def cells(name,t,hz,cs,p_on):
    m=gmask(name,'led'); gh,gw=m.shape[0]//cs+1,m.shape[1]//cs+1
    rng=np.random.default_rng(int(t*hz)*7919+sum(map(ord,name)))
    on=(rng.random((gh,gw))<p_on).astype(np.float32)
    return np.kron(on,np.ones((cs,cs),np.float32))[:m.shape[0],:m.shape[1]]
def img_fx(name,o,t):
    im=gimg(name); fx=o.get('fx'); off=o.get('off')
    dead=off is not None and t>=off+0.05
    a=np.asarray(im).astype(np.float32)
    if fx in ('leds','leds_fast') and not dead:
        m=gmask(name,'led'); on=cells(name,t,14 if fx=='leds_fast' else 7,28,0.55 if fx=='leds_fast' else 0.7)
        a=a*(1-m*(1-on)*0.8)[...,None]
    elif fx=='alarm' and not dead:
        m=gmask(name,'red'); s_=0.5+0.5*math.sin(2*math.pi*1.4*t)
        a=a*(1-m*(1-s_)*0.65)[...,None]; a[...,0]+=14*s_
    elif fx=='police':
        m=gmask(name,'red'); s_=max(0.0,math.sin(2*math.pi*2.2*t))**2
        a=a*(1-m*(1-s_)*0.75)[...,None]+(m*s_*45)[...,None]*np.array([1.0,0.25,0.25],np.float32)
    elif fx=='screens':
        m=gmask(name,'bright'); rng=np.random.default_rng(int(t*10)); g=rng.uniform(0.86,1.1,(m.shape[0]//60+1,m.shape[1]//60+1)).astype(np.float32)
        g=np.kron(g,np.ones((60,60),np.float32))[:m.shape[0],:m.shape[1]]
        a=a*(1+m*(g-1))[...,None]
    if off is not None and t>=off:   # power cut: spark flash, then lights out
        u=t-off
        k=1.45 if u<0.04 else 0.1+0.9*math.exp(-(u-0.04)*16)
        a=a*k
        if u<0.2: a=a+np.array([30,24,40],np.float32)*(1-u/0.2)*(u<0.04)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def scene_frame(k,t):
    t0,t1,shot,mode,o=SC[k]
    if shot.startswith('img:'): im=img_fx(shot[4:],o,t)
    else:
        rel=t-t0; src=o.get('src',0.0)
        i=int(math.floor((src+max(0,rel)*o.get('speed',1.0))*FPS+1e-6))+1
        im=load(shot,i)
'''
SF=cut('def scene_frame','# ---------- paper / doodles')
SF=SF[SF.index("    p=ease((t-t0)"):]          # keep the rest of the l2m11 scene_frame + base_frame
PAPER=cut('# ---------- paper / doodles','# ---------- captions')
CAP=cut('# ---------- captions','# hero moments')
CAP=re.sub(r"KEY=\{.*?\}\nDISP=\{.*?\}\n",'''KEY={'lineage','2','обесточить,','полиция.','2005.','своих,','запрещают','китайский','фукуоки','прокси','китая.','адену','аукционах.',
     '9','10','миллионов','90','долларов.','январе','игру.','бесполезно.','6','марта','две','минуты','питание.','19','июля','арестовывают.',
     'кражу','взлом,','срыв','первый','сентябре','второго','токио.','43','линейки.','понадобится.','мобильную','ссылке','профиля.'}
DISP={50:'адену',66:'иен,',96:'NCsoft'}
''',CAP,flags=re.S)
assert "DISP={50" in CAP
HERO='''# hero moments: (t0,t1,kind,payload) — dim + big centred graphics; captions hidden meanwhile
HERO=[
 (w(4)-0.04, c(9)-0.04,'title',('LINEAGE 2',w(8)-0.02,'ОБЕСТОЧЕНА')),
 (w(63)-0.04, c(67)-0.06,'count',(10000000,'ИЕН · ЗА 9 МЕСЯЦЕВ',0.9,'≈ ')),
 (w(69)-0.04, c(72)-0.06,'count',(90000,'ДОЛЛАРОВ',0.6,'≈ $')),
 (w(98)-0.04, c(102)-0.06,'big',('2 МИНУТЫ','БЕЗ ПИТАНИЯ')),
 (w(144)-0.04, c(147)-0.06,'count',(43000000,'ИЕН УЩЕРБА',0.7,'')),
]
'''
HR=cut('def hero_active','# ---------- story graphics')
HR=HR.replace("        elif kind in ('count','countdown'):",'''        elif kind=='big':
            s,lab=pl
            L,_=text_layer(s,UNB(200,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.1,c1=(200,40,30),c2=(255,120,96),shimmer=False)
            sc=lerp(0.8,1.0,back(p/0.25))*min(1,1040/L.width); L=scaled(L,sc); al=min(1,q/0.1)
            b.alpha_composite(fade_in(L,al),(int(W/2-L.width/2),int(H*0.40-L.height/2)))
            if p>0.25:
                q2=eout((p-0.25)/0.2)*al; L2,_=text_layer(lab,UNB(72,800),(255,255,255,255),stroke=8,sfill=(10,8,6))
                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+130+30*(1-q2))))
        elif kind in ('count','countdown'):''')
assert "kind=='big'" in HR
SG=cut('# ---------- story graphics','@functools.lru_cache(None)\ndef profile_img')+cut('def pop_show','def l2_to_aion')+cut('def rows_panel','# ---------- l2m11 graphics')
G11=cut('# ---------- l2m11 graphics','@functools.lru_cache(None)\ndef folder_img')
NEWG='''
# ---------- l2m12 graphics ----------
def arrow_v(b,x,y1,y2,q,a,col=CREAM):
    if q<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); ye=lerp(y1,y2,q)
    d.line((x,y1,x,ye),fill=col+(int(240*a),),width=9)
    if q>0.85: d.polygon([(x-26,ye-6),(x+26,ye-6),(x,ye+24)],fill=col+(int(240*a),))
    b.alpha_composite(L)
def packets(b,t,x,y1,y2,t0,a,col,n=4,sp=1.6):
    if t<t0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for k in range(n):
        u=((t-t0)*sp+k/n)%1.0; y=lerp(y1,y2,u); r=11
        d.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(230*a*math.sin(math.pi*u)),))
    b.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.5)))
def proxy_diagram(b,t,tp,tj,tc,t1):
    """ПРОКСИ (middle) -> ЯПОНСКИЕ СЕРВЕРА (bottom); ИГРОКИ ИЗ КИТАЯ (top) -> ПРОКСИ; traffic dots run down the arrows"""
    a=life(t,tp,t1)
    if a<=0: return
    cy=WY+WH/2+10; gap=270; x=W/2
    if t>=tj-0.22: arrow_v(b,x,cy+62,cy+gap-74,eout((t-(tj-0.22))/0.22),a)
    if t>=tc+0.08: arrow_v(b,x,cy-gap+62,cy-74,eout((t-(tc+0.08))/0.22),a)
    if t>=tc+0.3:
        packets(b,t,x,cy-gap+70,cy-70,tc+0.3,a,(255,170,160)); packets(b,t,x,cy+70,cy+gap-80,tc+0.45,a,GOLD2)
    def card(tin,P,y):
        if t<tin: return
        p=t-tin; s_=lerp(0.6,1.0,back(p/0.25))*min(1.0,1000/P.width); Ls=scaled(P,s_)
        b.alpha_composite(fade_in(Ls,min(1,p/0.08)*a),(int(x-Ls.width/2),int(y-Ls.height/2)))
    card(tp,card_img('ПРОКСИ','Фукуока',(14,18,28),BLUE,tsize=80),cy)
    card(tj,card_img('ЯПОНСКИЕ СЕРВЕРА',None,(26,18,10),GOLD2,tsize=64),cy+gap)
    card(tc,card_img('ИГРОКИ ИЗ КИТАЯ',None,(40,12,14),(255,170,160),tsize=64),cy-gap)

@functools.lru_cache(None)
def err_dialog():
    pw,ph=900,400; P=Image.new('RGBA',(pw+80,ph+80),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((50,58,50+pw,58+ph),radius=22,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    x0,y0=40,40
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=22,fill=(30,28,32,250),outline=(150,150,160,255),width=3)
    d.rounded_rectangle((x0,y0,x0+pw,y0+78),radius=22,fill=(58,56,66,255)); d.rectangle((x0,y0+56,x0+pw,y0+78),fill=(58,56,66,255))
    d.text((x0+36,y0+40),'Lineage II',font=INTB(40,700),fill=(235,235,240,255),anchor='lm')
    xx,yy=x0+pw-58,y0+40; d.line((xx-14,yy-14,xx+14,yy+14),fill=(200,200,210,255),width=5); d.line((xx-14,yy+14,xx+14,yy-14),fill=(200,200,210,255),width=5)
    tx,ty=x0+70,y0+125   # warning triangle
    d.polygon([(tx+50,ty),(tx+100,ty+88),(tx,ty+88)],fill=(255,206,70,255)); d.text((tx+50,ty+56),'!',font=UNB(56,900),fill=(30,24,10,255),anchor='mm')
    d.text((x0+210,y0+150),'Не удаётся подключиться',font=INTB(46,700),fill=(245,245,245,255),anchor='lm')
    d.text((x0+210,y0+208),'к серверу.',font=INTB(46,700),fill=(245,245,245,255),anchor='lm')
    bx0,by0=x0+pw-230,y0+ph-100; d.rounded_rectangle((bx0,by0,bx0+180,by0+66),radius=14,fill=(70,110,200,255))
    d.text((bx0+90,by0+33),'OK',font=INTB(40,700),fill=(255,255,255,255),anchor='mm')
    return P
def err_show(b,t,t0,t1):
    a=life(t,t0,t1,0.06)
    if a<=0: return
    p=t-t0; s_=lerp(0.85,1.0,eout(p/0.15)); sh=14*math.exp(-p*12)*math.sin(p*70)
    L=scaled(err_dialog(),s_); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2+sh),int(WY+WH/2-L.height/2)))

def load_meter(b,t,t0,t1,dur=1.4,top=1.35):
    """«НАГРУЗКА НА СЕРВЕР»: bar 0 -> 135 %, red blinking «ПЕРЕГРУЗКА» once past 100 %"""
    a=life(t,t0,t1)
    if a<=0: return
    p=t-t0; v=top*eout(p/dur); pw,ph=900,300; x0=(W-pw)//2; y0=640
    P=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),radius=28,fill=(12,9,7,225),outline=GOLD+(230,),width=3)
    d.text((W/2,y0+30),'НАГРУЗКА НА СЕРВЕР',font=OSW(50,650),fill=GOLD2+(255,),anchor='ma')
    bx0,by0,bx1,by1=x0+50,y0+120,x0+pw-50,y0+190
    d.rounded_rectangle((bx0,by0,bx1,by1),radius=16,fill=(50,44,40,255))
    f=min(1.0,v); col=(80,200,90) if v<0.6 else ((240,200,60) if v<0.9 else (230,50,40))
    if f>0.01: d.rounded_rectangle((bx0,by0,bx0+(bx1-bx0)*f,by1),radius=16,fill=col+(255,))
    d.text((bx1,by1+44),f'{int(v*100)} %',font=UNB(52,900),fill=(255,255,255,255),anchor='rm')
    if v>1.0 and int(t*6)%2==0: d.text((bx0,by1+44),'ПЕРЕГРУЗКА',font=UNB(46,900),fill=(255,80,60,255),anchor='lm')
    P.putalpha(P.getchannel('A').point(lambda z:int(z*a)))
    b.alpha_composite(P,(0,int(lerp(40,0,eout(p/0.25)))))

def story_graphics(b,t):
    slap(b,note_img(('Япония · 2005',),560,41,sizes=(84,)),540,330,t,w(15)-0.04,c(17)-0.12,rot=-3)
    pop_show(b,t,w(17)-0.04,c(23)-0.05,card_img('ЯПОНСКИЕ СЕРВЕРА','только для своих',(26,18,10),GOLD2,tsize=70),540,WY+WH/2,float_=False)
    pop_show(b,t,w(23)-0.04,c(29)-0.05,card_img('ИЗ-ЗА ГРАНИЦЫ','вход запрещён правилами',(40,12,14),(255,170,160),tsize=74),540,WY+WH/2-80,float_=False)
    stamp_show(b,t,w(27)-0.04,c(29)-0.1,'ЗАПРЕЩЕНО',int(WY+WH/2+160),col=RED,size=92,rot=-8)
    slap(b,note_img(('Фукуока · 26 лет',),620,43,sizes=(84,)),540,330,t,w(33)-0.04,c(36)-0.12,rot=3)
    proxy_diagram(b,t,w(39)-0.04,w(43)-0.04,w(45)-0.04,c(48)-0.05)
    rows_panel(b,t,w(55)-0.04,c(60)-0.05,'ИНТЕРНЕТ-АУКЦИОН',[(w(55)-0.05,'¥','адена'),(w(56)-0.05,'¥','оружие'),(w(58)-0.05,'¥','броня')],num_w=150,tfs=54)
    stamp_show(b,t,w(59)-0.04,c(60)-0.08,'ПРОДАНО',int(WY+WH/2+200),col=RED,size=96,rot=-9)
    slap(b,note_img(('январь 2005',),520,45,sizes=(84,)),540,330,t,w(73)-0.04,c(77)-0.12,rot=-2)
    err_show(b,t,w(77)-0.04,c(82)-0.05)
    pop_show(b,t,w(83)-0.04,c(89)-0.05,card_img('ПРЕДУПРЕЖДЕНИЕ','через провайдера',(14,18,28),BLUE,tsize=74),540,WY+WH/2-80,float_=False)
    stamp_show(b,t,w(88)-0.04,c(89)-0.08,'БЕСПОЛЕЗНО',int(WY+WH/2+170),col=RED,size=92,rot=-7)
    slap(b,note_img(('6 марта 2005',),540,47,sizes=(84,)),540,330,t,w(89)-0.04,c(93)-0.12,rot=3)
    load_meter(b,t,w(91)-0.04,w(98)-0.12)
    slap(b,note_img(('19 июля 2005',),540,49,sizes=(84,)),540,330,t,w(102)-0.04,c(105)-0.12,rot=-3)
    stamp_show(b,t,w(105)-0.04,c(106)-0.06,'АРЕСТ',int(H*0.42),col=RED,size=120,rot=-8)
    rows_panel(b,t,w(106)-0.04,c(121)-0.05,'ОБВИНЕНИЕ',[(w(109)-0.05,None,'кража'),(w(113)-0.05,None,'взлом'),
               (w(116)-0.05,None,'срыв работы компании'),(w(119)-0.05,None,'через компьютер · ст. 234-2')],
               strike=((w(109)+0.3,0),(w(113)+0.3,1)),tfs=50)
    pop_show(b,t,w(124)-0.04,c(129)-0.05,card_img('ПЕРВЫЙ СЛУЧАЙ','прокси · Япония · 2005',(26,18,10),GOLD2,tsize=84),540,WY+WH/2)
    slap(b,note_img(('сентябрь 2005',),560,51,sizes=(84,)),540,330,t,w(131)-0.04,c(135)-0.12,rot=2)
    stamp_show(b,t,w(133)-0.04,c(135)-0.08,'АРЕСТ №2',int(H*0.42),col=RED,size=110,rot=-8)
    pop_show(b,t,w(135)-0.04,c(140)-0.05,card_img('ВЛАДЕЛЕЦ ПК-МАГАЗИНА','Икэбукуро, Токио · 29 лет',(14,18,28),BLUE,tsize=64,font='osw'),540,WY+WH/2)

'''
END=cut('# ---------- end screen',"if __name__=='__main__':")
COV='''
# ---------- cover (first frame) ----------
COVER=3                               # cover frames before the story (0.12 s); audio is delayed by the same amount in mix.py
NF=COVER+int(round(TOT*FPS))
def big_line(b,s,y,size,fill,stroke=10,gold=False,maxw=1000):
    L,_=text_layer(s,UNB(size,900),(255,255,255,255) if gold else fill+(255,),stroke=stroke,sfill=(10,8,6))
    if gold: L=gold_fill(L,0.9,phase=0.0)
    if L.width>maxw+80: L=scaled(L,(maxw+80)/L.width)
    b.alpha_composite(L,(int(W/2-L.width/2),int(y-L.height/2)))
@functools.lru_cache(None)
def cover_img():
    b=cover(gimg('server'),W,H,z=1.1,cx=0.6,cy=0.5).convert('RGBA')
    b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,70)))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rectangle((0,0,W,1060),fill=(0,0,0,170)); b.alpha_composite(g.filter(ImageFilter.GaussianBlur(70)))
    b.alpha_composite(vignette())
    big_line(b,'ИЗ-ЗА НЕГО',330,118,(255,255,255))
    big_line(b,'ВЫРУБИЛИ',520,200,(240,48,40),stroke=12)
    big_line(b,'LINEAGE 2',740,210,None,stroke=0,gold=True)
    big_line(b,'В ЯПОНИИ',940,118,(255,255,255))
    N=note_img(('10 000 000 иен и арест',),900,61,sizes=(92,)); N=N.rotate(-2,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(N,(int(W/2-N.width/2),int(1330-N.height/2)))
    return b.convert('RGB')
def frame_at(fi):
    return cover_img() if fi<COVER else frame((fi-COVER)/FPS)

if __name__=='__main__':
    if sys.argv[1]=='still':
        frame(float(sys.argv[2])).save(sys.argv[3]); sys.exit()
    if sys.argv[1]=='cover':
        cover_img().save(sys.argv[2]); sys.exit()
    f0,f1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    f1=min(f1,NF)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','ffv1','-level','3',out],stdin=subprocess.PIPE)
    for f in range(f0,f1):
        p.stdin.write(frame_at(f).tobytes())
    p.stdin.close(); p.wait()
'''
out=HEAD+A+SCN+SF+PAPER+CAP+HERO+HR+SG+G11+NEWG+END+COV
open(DST,'w').write(out); print('written',len(out.splitlines()),'lines')
