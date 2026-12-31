# builds b/r.py from the l2m24 renderer: one clock runs through the video (night of 2006, then a 20-minute countdown). Run: python3 mk_r25.py
P='/home/user/explainer-video-releases/docs/projects/'
s=open(P+'l2m24/b/r.py').read()
def swap(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
s='''# l2m25 renderer: «Тебе было 15, и у тебя была вся ночь» — a player in 2006 and the same player with 20 free minutes in 2026.
# Built by mk_r25.py from the l2m24 engine. Footage = real PC Lineage 2 from earlier videos + Markus's iPhone recordings (m_*, r_*).
# xAI stills (b/gen) are photos of rooms and things only; the game on the CRT and on the phone is real footage keyed into flat blue screens.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <out_prefix> <t...> | cover <out.png>
'''+s[s.index('import math'):]
SCN='''T21=w(115)-0.04       # «ровно в девять»
TIM0=w(82)-0.05       # the 20 minutes start
TIM1=w(126)+0.05      # and run out
SC=[
 (0.0, c(3),'img:night','vert',V(z0=1.0,z1=1.1,cx=0.6,cy=0.5,scr=('castle',1.0))),
 (c(3), c(6),'walls','win',V(src=0.6,z0=1.0,z1=1.12,tr=('flash',0.1))),
 (c(6), c(9),'img:block','vert',V(z0=1.0,z1=1.12,cx=0.5,cy=0.4,tr=('flash',0.1))),
 (c(9), c(12),'img:kitchen','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.5,scr=('m_hills',1.0),tr=('flash',0.12))),
 (c(12), c(14),'img:kitchen','vert',V(z0=1.45,z1=1.6,cx=0.55,cy=0.5,scr=('m_hills',2.0),tr=('flash',0.08))),
 (c(14), c(18),'img:nursery','vert',V(z0=1.0,z1=1.14,cx=0.6,cy=0.5,tr=('dissolve',0.2))),
 (c(18), c(21),'town','win',V(src=4.5,z0=1.0,z1=1.12,tr=('flash',0.14))),
 (c(21), c(23),'img:night','vert',V(z0=1.35,z1=1.5,cx=0.8,cy=0.55,scr=('town',2.0),tr=('flash',0.08))),
 (c(23), c(25),'img:door','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.6,tr=('flash',0.08))),
 (c(25), c(28),'img:door','vert',V(z0=1.9,z1=2.15,cx=0.55,cy=0.93,tr=('flash',0.06))),
 (c(28), c(31),'castle','win',V(src=1.0,z0=1.0,z1=1.12,tr=('flash',0.12))),
 (c(31), c(33),'pc_castle','win',V(src=0.3,z0=1.05,z1=1.2,tr=('flash',0.08))),
 (c(33), c(34),'img:block','vert',V(z0=1.6,z1=1.7,cx=0.4,cy=0.3,tr=('flash',0.1))),
 (c(34), c(36),'field','win',V(src=1.5,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(36), c(38),'pc_field','win',V(src=0.2,z0=1.05,z1=1.18,tr=('flash',0.08))),
 (c(38), c(40),'sum_uni2','vert',V(src=1.3,z0=1.1,z1=1.2,cy=0.3,tr=('flash',0.08))),
 (c(40), c(43),'throne','win',V(src=0.6,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(43), c(45),'img:night','vert',V(z0=1.05,z1=1.2,cx=0.6,cy=0.5,dark=0.15,scr=('raid2',13.5),tr=('flash',0.1))),
 (c(45), c(47),'val_drg','win',V(src=1.0,z0=1.0,z1=1.15,tr=('flash',0.1))),
 (c(47), c(49),'lava2','win',V(src=4.4,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(49), c(51),'last_v','win',V(src=1.0,z0=1.1,z1=1.2,desat=0.6,dark=0.2,tr=('flash',0.08))),
 (c(51), c(54),'img:morning','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.5,tr=('dissolve',0.15))),
 (c(54), c(56),'img:morning','vert',V(z0=1.5,z1=1.6,cx=0.1,cy=0.95,tr=('flash',0.08))),
 (c(56), c(58),'epic_h','win',V(src=4.0,z0=1.0,z1=1.1,tr=('flash',0.1))),
 (c(58), c(60),'pvp_h','win',V(src=3.6,z0=1.0,z1=1.12,tr=('flash',0.1))),
 (c(60), c(62),'epic_h','win',V(src=6.0,z0=1.1,z1=1.12,desatramp=(w(60),w(61)+0.3),dark=0.15,tr=('flash',0.06))),
 (c(62), c(63),'img:office','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.6,tr=('flash',0.1))),
 (c(63), c(64),'img:block','vert',V(z0=1.25,z1=1.1,cx=0.5,cy=0.8,tr=('flash',0.1))),
 (c(64), c(65),'img:nursery','vert',V(z0=1.4,z1=1.5,cx=0.7,cy=0.9,tr=('flash',0.1))),
 (c(65), c(67),'img:balcony','vert',V(z0=1.0,z1=1.08,cx=0.5,cy=0.5,tr=('flash',0.1))),
 (c(67), c(69),'img:balcony','vert',V(z0=1.6,z1=1.75,cx=0.72,cy=0.42,tr=('flash',0.08))),
 (c(69), c(72),'img:pocket','vert',V(z0=1.0,z1=1.08,cx=0.6,cy=0.3,tr=('flash',0.1))),
 (c(72), c(74),'img:kitchen','vert',V(z0=1.3,z1=1.2,cx=0.5,cy=0.5,scr=('m_hills',0.0),tr=('flash',0.1))),
 (c(74), c(76),'img:nursery','vert',V(z0=1.15,z1=1.25,cx=0.6,cy=0.5,tr=('flash',0.08))),
 (c(76), c(79),'img:kitchen','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.5,scr=('m_fly',1.2),tr=('flash',0.1))),
 (c(79), c(82),'img:kitchen','vert',V(z0=1.3,z1=1.75,cx=0.55,cy=0.47,scr=('m_fly',2.0),tr=('flash',0.06))),
 (c(82), c(85),'m_fly','mob',V(src=3.0,z0=1.0,z1=1.05,grow=(c(82),c(82)+0.3,0.75),tr=('flash',0.1))),
 (c(85), c(88),'r_classic','mob',V(src=3.0,z0=1.0,z1=1.05,tr=('flash',0.14))),
 (c(88), c(91),'r_snow','mob',V(src=1.4,z0=1.0,z1=1.04,tr=('flash',0.08))),
 (c(91), c(94),'sum_uni2','vert',V(src=1.3,z0=1.2,z1=1.3,cy=0.3,desat=0.6,tr=('flash',0.08))),
 (c(94), c(97),'m_comm','mob',V(src=1.0,z0=1.0,z1=1.05,tr=('flash',0.08))),
 (c(97), c(101),'m_tele','mob',V(src=1.0,z0=1.0,z1=1.3,cx=0.4,cy=0.3,tr=('flash',0.08))),
 (c(101), c(103),'m_buy','mob',V(src=3.0,z0=1.0,z1=1.15,cx=0.6,cy=0.3,tr=('flash',0.08))),
 (c(103), c(106),'m_shop','mob',V(src=0.6,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(106), c(110),'m_raids','mob',V(src=1.2,z0=1.0,z1=1.15,tr=('flash',0.1))),
 (c(110), T21,'m_tele','mob',V(src=3.0,z0=1.35,z1=1.75,cx=0.42,cy=0.85,tr=('flash',0.08))),
 (T21, c(119),'lava','win',V(src=5.5,z0=1.1,z1=1.25,cx=0.6,cy=0.2,tr=('flashred',0.2))),
 (c(119), c(121),'img:nursery','vert',V(z0=1.0,z1=1.08,cx=0.6,cy=0.5,tr=('dissolve',0.15))),
 (c(121), c(124),'img:kitchen','vert',V(z0=1.1,z1=1.25,cx=0.5,cy=0.5,scr=('m_island',4.4),tr=('flash',0.08))),
 (c(124), c(127),'m_island','mob',V(src=6.0,z0=1.0,z1=1.08,tr=('flash',0.08))),
 (c(127), c(131),'r_classic','mob',V(src=3.6,speed=0.4,z0=1.25,z1=1.32,cx=0.5,cy=0.15,tr=('flash',0.1))),
 (c(131), c(134),'img:pocket','vert',V(z0=1.05,z1=1.25,cx=0.5,cy=0.35,tr=('flash',0.1))),
 (c(134), c(136),'img:night','vert',V(z0=1.1,z1=1.05,cx=0.6,cy=0.5,scr=('castle',3.0),tr=('dissolve',0.15))),
 (c(136), c(138),'img:balcony','vert',V(z0=1.3,z1=1.2,cx=0.6,cy=0.45,tr=('dissolve',0.2))),
 (c(138), c(141),'r_snow','mob',V(src=4.0,z0=1.0,z1=1.08,tr=('flash',0.14))),
 (c(141), c(144),'img:night','vert',V(z0=1.2,z1=1.3,cx=0.7,cy=0.55,scr=('epic_h',4.0),tr=('flash',0.1))),
 (c(144), AV0+DROP+0.05,'walls','win',V(src=2.5,z0=1.0,z1=1.12,tr=('flash',0.1))),
]
'''
i=s.index("TFOUND=w(31)"); j=s.index('\n# ---------- iPhone mock-up'); s=s[:i]+SCN+s[j:]
CAP='''KEY={'пятнадцать','вся','ночь','двадцать','минут','проснулся','спишь','осада','замка','полночь','час','пати','полчаса','четыре','упал','тебе','школу','счастлив','работа','ипотека',
     'дети','балкон','тридцать','пять','уснул','телефон','гиране','интерлюд','телепорт','меню','купил','босс','девять','свободен','лавка','карман','осталась','кем'}
DISP={2:'15,',18:'2006',19:None,20:None,21:'22:00',22:None,43:'4 утра',44:None,53:'7…',72:'35',73:None,117:'21:00',118:None}
DISPC={}
HIDE=[]
'''
i=s.index("KEY={"); j=s.index("\ndef build_groups():"); s=s[:i]+CAP+s[j:]
i=s.index("SHAKES=["); j=s.index("def shake_img"); s=s[:i]+"SHAKES=[(w(7),16),(w(18),12),(w(31),14),(w(46),24),(w(55),12),(w(59),18),(w(67),14),(w(87),12),(T21,28),(TIM1,18),(w(139),12)]\n"+s[j:]
# the phone in the kitchen: flat blue screen keyed, real recording warped into it
swap("def screen_comp(im,name,content,bright=1.0,glare=0.09):\n","""KQ=((212,549),(553,532),(567,716),(225,740))     # TL TR BR BL in the 720x1280 original
SCRSZ['kitchen']=(1900,1000)
@functools.lru_cache(None)
def kitchen_key():
    a=np.asarray(gimg('kitchen')).astype(np.float32); m=np.clip((a[...,2]-np.maximum(a[...,0],a[...,1])-25)/70,0,1); d=a.copy()
    k=W/720; box=np.zeros(m.shape,np.float32); box[int(515*k):int(755*k),int(195*k):int(585*k)]=1; m=m*box
    lim=np.maximum(a[...,0],a[...,1]*0.6); d[...,2]=np.where(box>0,np.minimum(d[...,2],lim),d[...,2])
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.9))).astype(np.float32)/255
    co=homog([(x*k,y*k) for x,y in KQ],[(0,0),(1900,0),(1900,1000),(0,1000)]); return d,m,co
def kitchen_comp(content,bright):
    d,m,co=kitchen_key(); hh,ww=m.shape
    c=np.asarray(content.convert('RGB').resize((1900,1000),Image.LANCZOS).transform((ww,hh),Image.PERSPECTIVE,co,Image.BICUBIC)).astype(np.float32)
    yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]
    gl=np.clip(1-np.abs(xx*0.8+yy*0.5-0.62)/0.1,0,1)**2*16
    out=d*(1-m[...,None])+((c*0.96+4)*bright+gl[...,None]*np.array([1,0.86,0.65],np.float32))*m[...,None]
    col=c[int(hh*.42):int(hh*.57),int(ww*.32):int(ww*.76)].mean((0,1)); Y,X=np.mgrid[0:hh,0:ww]; r=np.sqrt(((X-ww*.54)/(ww*.42))**2+((Y-hh*.55)/(hh*.2))**2)
    out+=np.clip(1-r,0,1)[...,None]**2*col*0.14*(1-m[...,None]); return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
NQ=((440,547),(677,577),(664,780),(432,737))
SCRSZ['night']=(1200,960)
@functools.lru_cache(None)
def night_key():       # the old CRT: key the blue screen, neutralise the blue spill in the whole room
    a=np.asarray(gimg('night')).astype(np.float32); sm=np.asarray(gimg('night').filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32); k=W/720
    m=np.clip((sm[...,2]-np.maximum(sm[...,0],sm[...,1]*0.8)-22)/45,0,1); poly=Image.new('L',(m.shape[1],m.shape[0]),0); ImageDraw.Draw(poly).polygon([(x*k,y*k) for x,y in NQ],fill=255); m=m*(np.asarray(poly)>0)
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)/255
    lum=a.mean(2); sp=np.clip(a[...,2]-np.maximum(a[...,0],a[...,1])*1.12,0,None); d=a.copy(); d[...,2]-=sp; spill=np.asarray(Image.fromarray(np.clip(sp,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)*(1-m)
    ys,xs=np.nonzero(m>0.5); X,Y=xs/k,ys/k; q=[(X[(X+Y).argmin()],Y[(X+Y).argmin()]),(X[(X-Y).argmax()],Y[(X-Y).argmax()]),(X[(X+Y).argmax()],Y[(X+Y).argmax()]),(X[(X-Y).argmin()],Y[(X-Y).argmin()])]
    cx,cy=sum(p[0] for p in q)/4,sum(p[1] for p in q)/4; q=[((cx+(x-cx)*1.035)*k,(cy+(y-cy)*1.035)*k) for x,y in q]
    return d,m,spill,homog(q,[(0,0),(1200,0),(1200,960),(0,960)])
def night_comp(content,bright):
    d,m,spill,co=night_key(); hh,ww=m.shape; f=content.convert('RGB')
    c=np.asarray(f.resize((1200,960),Image.LANCZOS).transform((ww,hh),Image.PERSPECTIVE,co,Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)
    col=np.asarray(f.resize((8,8),Image.BOX)).astype(np.float32).mean((0,1)); yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]
    edge=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16))).astype(np.float32)/255; vig=0.62+0.38*np.clip((edge-0.5)/0.45,0,1)    # darker towards the curved glass rim
    gl=np.clip(1-np.abs(xx*0.8+yy*0.6-0.98)/0.07,0,1)**2*14
    out=d*(1-m[...,None])+((c*1.12+8)*bright*vig[...,None]+gl[...,None])*m[...,None]
    tint=(col+18)/max(1,(col+18).max()); out+=spill[...,None]*tint*0.75*(1-m[...,None])     # screen light on the hair and the case takes the colour of the game
    out+=(edge*(1-m))[...,None]*(col+10)*0.35; return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
def screen_comp(im,name,content,bright=1.0,glare=0.09):
    if name=='kitchen': return kitchen_comp(content,bright)
    if name=='night': return night_comp(content,bright)
""")
i=s.index("# --- the floating nick over"); j=s.index("def fit_sticker(")
GFX='''# --- seven-segment clock, drawn here: warm orange, unlit segments faintly visible
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg',' ':''}
@functools.lru_cache(400)
def seg7(txt,h,col):
    w_=int(h*0.56); th=max(6,int(h*0.125)); g=int(h*0.17); cw=int(h*0.26); pad=60
    TW=sum(cw if ch==':' else w_ for ch in txt)+g*(len(txt)-1); L=Image.new('RGBA',(TW+2*pad,h+2*pad),(0,0,0,0)); d=ImageDraw.Draw(L); x=pad; sl=0
    for ch in txt:
        if ch==':':
            for yy in (0.32,0.68): d.ellipse((x+cw/2-th*.62,pad+h*yy-th*.62,x+cw/2+th*.62,pad+h*yy+th*.62),fill=col+(255,))
            x+=cw+g; continue
        t_=th/2; q=th*0.18; x0,x1,y0,ym,y1=x+t_,x+w_-t_,pad+t_,pad+h/2,pad+h-t_
        def hs(xa,xb,y): return [(xa+q,y),(xa+q+t_,y-t_),(xb-q-t_,y-t_),(xb-q,y),(xb-q-t_,y+t_),(xa+q+t_,y+t_)]
        def vs(xx,ya,yb): return [(xx,ya+q),(xx+t_,ya+q+t_),(xx+t_,yb-q-t_),(xx,yb-q),(xx-t_,yb-q-t_),(xx-t_,ya+q+t_)]
        S={'a':hs(x0,x1,y0),'g':hs(x0,x1,ym),'d':hs(x0,x1,y1),'f':vs(x0,y0,ym),'e':vs(x0,ym,y1),'b':vs(x1,y0,ym),'c':vs(x1,ym,y1)}
        for k_,poly in S.items(): d.polygon(poly,fill=col+(255 if k_ in SEG[ch] else 26,))
        x+=w_+g
    A=L.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*0.75)); G=Image.new('RGBA',L.size,col+(0,)); G.putalpha(A)
    m_=int(h*0.2); sh=Image.new('RGBA',L.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((pad-m_-14,pad-m_,L.width-pad+m_+14,L.height-pad+m_),radius=int(h*0.2),fill=PANEL+(232,),outline=(70,62,56,255),width=3); sh.alpha_composite(G); sh.alpha_composite(L); return sh   # the clock has its own dark case, so it reads on any shot
def clock(b,t,t0,t1,txt,y=215,h=150,col=None,pop=True):
    a=life(t,t0,t1,0.06,0.08)
    if a<=0: return
    L=seg7(txt,h,col or ACC); L=scaled(L,lerp(1.25,1.0,eout((t-t0)/0.16))) if pop else L
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))
def hhmm(m): m=int(m)%1440; return f'{m//60:02d}:{m%60:02d}'
# --- one line typed into the game chat
def chat(b,t,t0,t1,s_,y=390):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    P=Image.new('RGBA',(W,130),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((90,14,990,116),radius=24,fill=PANEL+(240,),outline=ACC+(255,),width=4)
    n=int(len(s_)*min(1,max(0,(t-t0-0.05)/0.6))); d.text((126,65),s_[:n]+('|' if n<len(s_) else ''),font=INTB(48,800),fill=WHT+(255,),anchor='lm'); b.alpha_composite(fade_in(P,a),(0,int(y-65)))
'''
s=s[:i]+GFX+s[j:]
i=s.index("    # hook\n"); j=s.index("# ---------- end screen ----------")
STORY='''    # hook
    big_show(b,t,w(2)-0.05,c(3)-0.03,'15 ЛЕТ',330,size=230)
    if c(3)<=t<c(9): clock(b,t,c(3)+0.02,c(9)-0.04,hhmm(22*60+int(9*60*ease((t-c(3))/(w(8)-c(3))))//5*5),y=230,h=170,pop=False)
    stamp_show(b,t,w(7)-0.04,c(9)-0.04,'ВСЯ НОЧЬ',470,ACC,130,rot=-5)
    clock(b,t,w(12)-0.06,c(14)-0.04,'20:00',y=330,h=230,col=(255,70,50)); flash_over(b,t,w(12)-0.06,col=(255,60,40),amax=0.4,dur=0.25)
    slap(b,fit_sticker('ПОКА НЕ ПРОСНУЛСЯ',76,bg=FAIL,fg=WHT),540,360,t,w(15)-0.04,c(18)-0.05,rot=-3)
    # 2006: the clock of one night
    big_show(b,t,w(18)-0.05,c(21)-0.04,'2006',310,size=250)
    clock(b,t,c(21)+0.02,c(33)-0.03,'22:00')
    slap(b,fit_sticker('МАМА ЗА ДВЕРЬЮ',80),540,400,t,w(24)-0.04,c(28)-0.05,rot=-3)
    stamp_show(b,t,w(31)-0.05,c(33)-0.04,'ОСАДА',395,RED,110,rot=-5)
    clock(b,t,c(33)+0.02,c(34)-0.02,'00:00')
    if c(34)<=t<c(43): clock(b,t,c(34),c(43)-0.03,hhmm(60*eout((t-c(34))/(w(37)-c(34)))+30*eout((t-c(38))/1.0)*(t>=c(38))),pop=False)
    chat(b,t,w(35)-0.05,c(38)-0.05,'ищу пати, хил есть???')
    slap(b,fit_sticker('ПОЛЧАСА ПЕШКОМ',80),540,390,t,w(39)-0.04,c(43)-0.05,rot=3)
    big_show(b,t,c(38)+0.01,c(40)-0.09,'ТВОЙ ПЕРС',760,size=72,col=WHT); big_show(b,t,c(91)+0.01,c(94)-0.09,'ТВОЙ ПЕРС',755,size=78,col=WHT)
    clock(b,t,c(43)+0.02,c(51)-0.03,'04:00')
    stamp_show(b,t,w(46)-0.05,c(47)-0.03,'БОСС УПАЛ',395,RED,104,rot=-5)
    slap(b,fit_sticker('МЕЧ НЕ ТЕБЕ',88,bg=FAIL,fg=WHT),540,390,t,w(49)-0.04,c(51)-0.05,rot=3)
    clock(b,t,c(51)+0.02,c(56)-0.03,'07:00'); slap(b,fit_sticker('В ШКОЛУ',100),540,400,t,w(55)-0.04,c(56)-0.04,rot=-4)
    stamp_show(b,t,w(59)-0.05,c(60)-0.03,'СЧАСТЛИВ',330,ACC,140,rot=-5)
    # twenty years in three words
    if c(60)<=t<c(69):
        y_=2006+int(19.99*min(1,(t-c(60))/(w(68)-c(60)))); clock(b,t,c(60)+0.02,c(69)-0.04,str(y_),pop=False)
    for i_,e_,s_ in ((62,63,'РАБОТА'),(63,64,'ИПОТЕКА'),(64,65,'ДЕТИ')): slap(b,fit_sticker(s_,100),540,400,t,w(i_)-0.04,c(e_)-0.03,rot=-3 if i_%2 else 3)
    slap(b,fit_sticker('КОМП НА БАЛКОНЕ',80,bg=FAIL,fg=WHT),540,400,t,w(67)-0.04,c(69)-0.05,rot=-3)
    big_show(b,t,w(72)-0.05,c(74)-0.04,'35 ЛЕТ',330,size=230)
    clock(b,t,c(74)+0.02,TIM0-0.03,'21:00')
    slap(b,fit_sticker('УСНУЛ',100),540,400,t,w(75)-0.04,c(76)-0.04,rot=-3)
    # 20 minutes on the phone
    if TIM0<=t<TIM1+0.5 and not (T21<=t<c(119)):
        r_=max(0,1200*(1-(t-TIM0)/(TIM1-TIM0))); m_=int(math.ceil(r_)); clock(b,t,TIM0,TIM1+0.5,f'{m_//60:02d}:{m_%60:02d}',col=ACC if r_>240 else (255,70,50),pop=False)
    foot(b,t,TIM0+0.1,c(91)-0.05,'Interlude · неофициальный сервер L2Meta',1062)
    slap(b,fit_sticker('ГИРАН',104),540,400,t,w(87)-0.04,c(88)-0.04,rot=-3); slap(b,fit_sticker('ТОТ ЖЕ INTERLUDE',80),540,400,t,w(90)-0.04,c(91)-0.05,rot=3)
    slap(b,fit_sticker('НЕ НАДО БЕЖАТЬ',80,bg=FAIL,fg=WHT),540,400,t,w(92)-0.04,c(94)-0.04,rot=-3)
    slap(b,fit_sticker('ТЕЛЕПОРТ В МЕНЮ',80),540,400,t,w(97)-0.04,c(101)-0.05,rot=-3); slap(b,fit_sticker('МЕЧ КУПЛЕН',92),540,400,t,w(102)-0.04,c(106)-0.05,rot=3)
    slap(b,fit_sticker('ВО СКОЛЬКО БОСС?',80),540,400,t,w(109)-0.04,T21-0.04,rot=-3)
    clock(b,t,T21,c(119)-0.03,'21:00',y=290,h=260,col=(255,70,50)); flash_over(b,t,T21,col=(255,60,40),amax=0.6,dur=0.3)
    foot(b,t,T21,c(119)-0.03,'мета-босс L2Meta: ежедневно, 21:00 МСК',WY+WH+34); foot(b,t,T21,c(119)-0.03,'в кадре другой босс Lineage 2',WY+WH+76)
    slap(b,fit_sticker('ТЫ СВОБОДЕН',92),540,400,t,w(123)-0.1,c(124)-0.04,rot=-3)
    flash_over(b,t,TIM1,col=(255,60,40),amax=0.4,dur=0.25)
    slap(b,fit_sticker('ЛАВКА РАБОТАЕТ',84),540,400,t,w(128)-0.04,c(131)-0.05,rot=-3); foot(b,t,w(128),c(131)-0.05,'офлайн-торговля: команда .offline',1062)
    clock(b,t,c(134)+0.02,c(138)-0.03,'04:00',col=(150,132,120)); stamp_show(b,t,w(139)-0.04,c(141)-0.04,'ИГРА ОСТАЛАСЬ',340,ACC,92,rot=-4)
    button(b,t,c(141)+0.02,AV0-0.02,'НАПИШИ ИМЯ',pulse=True,y=330)

'''
s=s[:i]+STORY+s[j:]
i=s.index('def cover_img():'); j=s.index('def frame_at(fi)'); s=s[:i]+'''def cover_img():       # the same hour, twenty years apart: CRT above, phone below
    n=screen_into('night',V(scr=('castle',1.0)),0.0,gimg('night')); k=screen_into('kitchen',V(scr=('m_hills',1.0)),0.0,gimg('kitchen')); hh=H//2
    b=Image.new('RGBA',(W,H)); b.paste(cover(n,W,hh,z=1.05,cx=0.75,cy=0.36).convert('RGBA'),(0,0)); b.paste(cover(k,W,hh,z=1.0,cy=0.68).convert('RGBA'),(0,hh))
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(H): d.line((0,y,W,y),fill=(0,0,0,int(225*max(0,1-y/560)**0.7+215*max(0,(y-1380)/540)**0.6)))
    b.alpha_composite(sh); ImageDraw.Draw(b).rectangle((0,hh-5,W,hh+5),fill=ACC+(255,)); b.alpha_composite(vignette())
    big_line(b,'В 15 БЫЛА',185,130,(255,255,255)); big_line(b,'ВСЯ НОЧЬ',360,200,ACC,stroke=12)
    big_line(b,'ТЕПЕРЬ',1545,130,(255,255,255)); big_line(b,'20 МИНУТ',1715,200,ACC,stroke=12)
    return b.convert('RGB')
'''+s[j:]
open(P+'l2m25/b/r.py','w').write(s); print(len(s.split(chr(10))),'lines')
