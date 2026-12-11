# l2m07 storyboard mock frames (static), L2 style: gold/cream on black-brown, cut-out paper notes, hand-drawn marks. Not final render.
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
W,H=1080,1920; FD='/home/user/explainer-video-releases/docs/fonts/'
SH='/home/user/explainer-video-releases/docs/projects/l2m02/b/shots/'
OUT='/home/user/explainer-video-releases/docs/projects/l2m07/sb/'
S='/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/'
CREAM=(246,234,210); GOLD=(228,179,90); INK=(38,26,18); RED=(178,34,34); BG=(13,10,8)
def F(name,size,w=None):
    f=ImageFont.truetype(FD+name,size)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
OSW=lambda s,w=700: F('Oswald-Variable.ttf',s,w); CAV=lambda s,w=700: F('Caveat-Variable.ttf',s,w); UNB=lambda s,w=800: F('Unbounded-Variable.ttf',s,w)
def shot(name,i=30): return Image.open(f'{SH}{name}/f{i:04d}.jpg').convert('RGB')
def cover(im,w,h,cx=0.5,cy=0.5,z=1.0):
    s=max(w/im.width,h/im.height)*z; im2=im.resize((int(im.width*s+1),int(im.height*s+1)),Image.LANCZOS)
    x=int((im2.width-w)*cx); y=int((im2.height-h)*cy); return im2.crop((x,y,x+w,y+h))
def grade(im,warm=True,dark=0.0,desat=0.0,red=False):
    im=ImageEnhance.Color(im).enhance(0.85-desat); a=np.asarray(im).astype(float)
    if warm: a[...,0]*=1.05; a[...,2]*=0.9
    if red: a[...,0]=a[...,0]*1.15+12; a[...,1]*=0.8; a[...,2]*=0.8
    a*=1-dark; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def vertical(im,**k): return grade(cover(im,W,H),**k).convert('RGBA')
def letterbox(im,y=520,h=820,**k):
    kd=dict(k); kd['dark']=min(0.9,kd.get('dark',0)+0.45)
    bg=grade(cover(im,W,H,z=1.3),**kd).filter(ImageFilter.GaussianBlur(36)).convert('RGBA')
    win=grade(cover(im,W,h),**k).convert('RGBA'); bg.alpha_composite(win,(0,y))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    for k_ in range(40): d.line((0,y+k_,W,y+k_),fill=(0,0,0,int(90*(1-k_/40)))); d.line((0,y+h-1-k_,W,y+h-1-k_),fill=(0,0,0,int(90*(1-k_/40))))
    bg.alpha_composite(g); return bg
def vignette(b):
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W*0.72))**2+((yy-H/2)/(H*0.7))**2)
    v=(np.clip((d-0.55)/0.6,0,1)**1.4*200).astype(np.uint8); L=Image.new('RGBA',(W,H),(8,5,3,255)); L.putalpha(Image.fromarray(v)); b.alpha_composite(L)
def torn(w,h,seed,col=(236,226,206)):
    rng=random.Random(seed); pts=[]
    for x in range(0,w+1,18): pts.append((x,rng.uniform(0,10)))
    for y in range(0,h+1,18): pts.append((w-rng.uniform(0,10),y))
    for x in range(w,-1,-18): pts.append((x,h-rng.uniform(0,10)))
    for y in range(h,-1,-18): pts.append((rng.uniform(0,10),y))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    a=np.random.default_rng(seed).normal(0,6,(h,w,1)); base=np.ones((h,w,3))*np.array(col)+a
    p=Image.fromarray(np.clip(base,0,255).astype(np.uint8)).convert('RGBA'); p.putalpha(m); return p
def note(b,lines,cx,cy,w,seed=1,rot=-3,tape=True,col=(236,226,206),sizes=None,inks=None,font=None):
    sizes=sizes or [72]*len(lines); inks=inks or [INK]*len(lines); font=font or CAV
    hh=sum(int(s*1.15) for s in sizes)+60; p=torn(w,hh,seed,col); d=ImageDraw.Draw(p); y=30
    for ln,s,ik in zip(lines,sizes,inks):
        d.text((w/2,y+s*0.55),ln,font=font(s),fill=ik+(255,),anchor='mm'); y+=int(s*1.15)
    if tape:
        t=Image.new('RGBA',(170,48),(230,220,180,150)); d2=ImageDraw.Draw(t); p.alpha_composite(t.rotate(4,expand=True),(int(w/2-90),-14))
    sh=Image.new('RGBA',(p.width+60,p.height+60),(0,0,0,0)); sh.paste(Image.new('RGBA',p.size,(0,0,0,150)),(30,40),p.getchannel('A'))
    sh=sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(p,(30,30)); sh=sh.rotate(rot,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(sh,(int(cx-sh.width/2),int(cy-sh.height/2)))
def rough_circle(b,cx,cy,rx,ry,col=RED,w=7,seed=3):
    rng=random.Random(seed); d=ImageDraw.Draw(b)
    for k in range(2):
        pts=[]; a0=rng.uniform(0,6.28)
        for i in range(0,75):
            a=a0+i/70*2*math.pi*1.08; j=rng.uniform(-6,6)
            pts.append((cx+(rx+j)*math.cos(a),cy+(ry+j)*math.sin(a)))
        d.line(pts,fill=col+(235,),width=w,joint='curve')
def rough_arrow(b,x0,y0,x1,y1,col=CREAM,w=7,seed=4):
    rng=random.Random(seed); d=ImageDraw.Draw(b); pts=[]
    for i in range(21):
        t=i/20; pts.append((x0+(x1-x0)*t+rng.uniform(-3,3)+math.sin(t*3.1)*30,y0+(y1-y0)*t+rng.uniform(-3,3)))
    d.line(pts,fill=col+(240,),width=w,joint='curve'); a=math.atan2(y1-pts[-3][1],x1-pts[-3][0])
    for da in (2.6,-2.6): d.line((x1,y1,x1+42*math.cos(a+da),y1+42*math.sin(a+da)),fill=col+(240,),width=w)
def chatlog(b,lines,cx,cy,w=900,seed=5):
    h=len(lines)*62+50; p=Image.new('RGBA',(w,h),(10,8,14,215)); d=ImageDraw.Draw(p); y=26
    for nick,col,msg in lines:
        f=F('Inter-VariableFont_opsz,wght.ttf',36); d.text((26,y),nick,font=f,fill=col+(255,)); d.text((26+f.getlength(nick)+12,y),msg,font=f,fill=(235,230,220,255)); y+=62
    m=torn(w,h,seed).getchannel('A'); p.putalpha(Image.fromarray(np.minimum(np.asarray(p.getchannel('A')),np.asarray(m))))
    p=p.rotate(-2,expand=True,resample=Image.BICUBIC); b.alpha_composite(p,(int(cx-p.width/2),int(cy-p.height/2)))
def caption(b,word,key=False,y=1600):
    f=OSW(150); s=word.upper(); col=GOLD if key else CREAM
    L=Image.new('RGBA',(W,260),(0,0,0,0)); d=ImageDraw.Draw(L); d.text((W/2,130),s,font=f,fill=(0,0,0,200),anchor='mm',stroke_width=10,stroke_fill=(0,0,0,200))
    L=L.filter(ImageFilter.GaussianBlur(8)); ImageDraw.Draw(L).text((W/2,130),s,font=f,fill=col+(255,),anchor='mm'); b.alpha_composite(L,(0,y-130))
def tag(b,txt,x,y):
    f=OSW(34,500); d=ImageDraw.Draw(b); d.text((x,y),txt,font=f,fill=CREAM+(200,))
def label(b,n,t,desc):
    L=Image.new('RGBA',(W,120),(0,0,0,190)); d=ImageDraw.Draw(L); d.text((24,20),f'{n}  {t}',font=OSW(44,700),fill=GOLD+(255,)); d.text((24,72),desc,font=OSW(30,400),fill=(230,220,200,255)); b.alpha_composite(L,(0,0))
frames=[]
def save(b,name): vignette(b); frames.append(b.convert('RGB')); b.convert('RGB').save(OUT+name+'.jpg',quality=88)
# 1 hook: chat-log quiz over mobile Giran crowd (horizontal window)
b=letterbox(shot('giran',60)); chatlog(b,[('[DK]Страж:',(255,110,90),'сколько будет 17 × 23?'),('[DK]Страж:',(255,110,90),'5 секунд.'),('Я:',(170,220,255),'эм...'),('[DK]Страж:',(255,110,90),'бот. умри.')],540,330)
rough_circle(b,540,930,260,170,seed=11); caption(b,'БОТ',True); label(b,'1','0–4 с · хук','лог чата-вырезка поверх мобильного геймплея, красная обводка от руки'); save(b,'01')
# 2 2004 Bartz
b=vertical(shot('pc_castle',40),dark=0.1); note(b,['2004','сервер Bartz · Корея'],300,420,520,seed=2,rot=-4,sizes=[110,52]); rough_circle(b,600,1060,300,200,col=CREAM,seed=12)
caption(b,'BARTZ',True); label(b,'2','4–8 с · где и когда','вертикальный кадр замка, бумажная записка на скотче'); save(b,'02')
# 3 DK tyranny (red, dragon raid)
b=letterbox(shot('pc_raid',60),red=True); note(b,['DK','Драконьи рыцари'],330,340,520,seed=3,rot=3,sizes=[120,50],inks=[RED,INK])
note(b,['налог выше'],790,1450,380,seed=13,rot=-6,sizes=[76],col=(232,214,190)); rough_arrow(b,900,1390,960,1250,col=RED,seed=23); caption(b,'НАЛОГ',True,y=1680); label(b,'3','8–14 с · кто такие DK','рейд в красном тоне; «DK» красными чернилами; налог на клочке бумаги'); save(b,'03')
# 4 Red Revolution took Giran, then lost it
b=vertical(shot('crowd',60),dark=0.1); note(b,['май · Гиран','налог ниже'],330,420,480,seed=4,rot=-3,sizes=[70,70]); d=ImageDraw.Draw(b)
d.line((140,400,520,470),fill=RED+(230,),width=9); d.line((150,470,510,410),fill=RED+(230,),width=9)
caption(b,'ОТБИЛИ',True); label(b,'4','14–19 с · первая попытка','толпа у Гирана; записка, которую зачёркивают красным'); save(b,'04')
# 5 the call
b=letterbox(shot('pc_field',40),dark=0.3); note(b,['«Даже первые уровни,','если соберутся вместе, —','это сила»'],540,930,900,seed=5,rot=-1,sizes=[66,66,66])
tag(b,'призыв альянса Bartz, 2004 · blog.ncsoft.com',150,1360); caption(b,'ВМЕСТЕ',True); label(b,'5','19–23 с · призыв','лист пергамента по центру, под ним размытая толпа'); save(b,'05')
# 6 underwear army (me)
b=vertical(shot('charsel',40),dark=0.05); rough_arrow(b,820,520,650,820); note(b,['это я'],860,420,300,seed=6,rot=6,sizes=[90],tape=False)
note(b,['меч + стартовая броня','= «армия в подштанниках»'],540,1330,820,seed=16,rot=-2,sizes=[56,56]); caption(b,'ПОДШТАННИКИ',True,y=1640); label(b,'6','23–30 с · армия в подштанниках','персонаж в стартовом шмоте (мобильный клиент), стрелка от руки'); save(b,'06')
# 7 dying in packs
b=letterbox(shot('pc_gate',40)); d=ImageDraw.Draw(b)
for k in range(4):
    x=160+k*120; [d.line((x+i*22,1420,x+i*22+6,1520),fill=CREAM+(230,),width=7) for i in range(4)]; d.line((x-10,1500,x+90,1430),fill=CREAM+(230,),width=7)
caption(b,'ПАЧКАМИ',False,y=1700); label(b,'7','30–34 с · умирали пачками','бой у ворот; счёт смертей палочками мелом'); save(b,'07')
# 8 Aden taken
b=vertical(shot('pc_castle',70)); ov=Image.new('RGBA',(W,H),(255,220,150,60)); b.alpha_composite(ov); rough_circle(b,540,900,380,260,col=GOLD,w=10,seed=18)
note(b,['АДЕН'],540,420,620,seed=8,rot=-3,sizes=[120],font=UNB,inks=[INK]); caption(b,'АДЕН',True); label(b,'8','34–38 с · взяли Аден','золотая вспышка, кольцо от руки вокруг замка'); save(b,'08')
# 9 twist
b=letterbox(shot('pc_castle',70),desat=0.7,dark=0.2); note(b,['поругались','из-за добычи'],360,380,480,seed=9,rot=4,sizes=[64,64])
note(b,['DK вернулись'],700,1440,520,seed=19,rot=-5,sizes=[86],inks=[RED]); caption(b,'ВЕРНУЛИСЬ',True,y=1680); label(b,'9','38–43 с · поворот','та же картинка обесцвечивается; две записки'); save(b,'09')
# 10 bridge to phone + small logo
b=vertical(shot('hook',40)); logo=Image.open(S+'sb/l2m06_end.png').convert('RGBA').crop((300,180,780,410)); logo=logo.resize((240,115))
m=Image.new('L',logo.size,0); ImageDraw.Draw(m).ellipse((0,0,240,115),fill=255); m=m.filter(ImageFilter.GaussianBlur(14)); logo.putalpha(m); b.alpha_composite(logo,(800,300))
note(b,['а теперь — на телефоне'],540,1330,700,seed=10,rot=-2,sizes=[62]); caption(b,'ТЕЛЕФОНЕ',True,y=1640); label(b,'10','43–46 с · мост','та же линейка на айфоне; маленький логотип L2Meta в углу'); save(b,'10')
# 11 CTA-A: avatar 3 s on the liked end-screen background (blur + small META logo)
src=Image.open(S+'sb/l2m06_end.png').convert('RGBA')
b=src.filter(ImageFilter.GaussianBlur(6)); b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,60)))
logo=src.crop((300,180,780,410)); b.paste(src.crop((0,560,W,1120)).filter(ImageFilter.GaussianBlur(40)),(0,560))
av=Image.open('/home/user/explainer-video-releases/docs/projects/l2m02/b/av/f0300.jpg').convert('RGBA').crop((200,250,980,1030)).resize((520,520))
m=Image.new('L',(520,520),0); ImageDraw.Draw(m).ellipse((0,0,519,519),fill=255); c=Image.new('RGBA',(560,560),(0,0,0,0)); ImageDraw.Draw(c).ellipse((0,0,559,559),fill=GOLD+(255,)); c.paste(av,(20,20),m)
b.alpha_composite(c,(260,560)); caption(b,'ПОИГРАТЬ?',True,y=1600)
label(b,'11','46–49 с · аватар 3 с','готовый клип «Хочешь поиграть в мобильную линейку? Ссылка в шапке профиля»'); save(b,'11')
# 12 CTA-B: the liked end screen: glowing profile card, click on link, iOS · Android
b=src.copy(); d=ImageDraw.Draw(b)
for r,a_ in ((70,60),(48,120),(30,200)): d.ellipse((205-r,1045-r,205+r,1045+r),outline=GOLD+(a_,),width=5)
note(b,['iOS · Android'],540,1330,420,seed=21,rot=-2,sizes=[60],tape=False)
label(b,'12','49–51 с · клик','финальная заставка как в l2m06: шапка профиля светится, клик по ссылке, «и мы получим бонусы вдвоём»'); save(b,'12')
# contact sheet
cols=4; rows=3; sh=Image.new('RGB',(cols*360,rows*640),(0,0,0))
for i,f in enumerate(frames): sh.paste(f.resize((360,640)),((i%cols)*360,(i//cols)*640))
sh.save(OUT+'storyboard_sheet.jpg',quality=88); print('ok',len(frames))
