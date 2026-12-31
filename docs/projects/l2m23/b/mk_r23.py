# builds b/r.py from the l2m19 renderer (fast-cut story format, iPhone mock-up, end card v5), warm orange palette;
# enchant graphics (scroll, button, shards) come from l2m17. Run: python3 mk_r23.py
P='/home/user/explainer-video-releases/docs/projects/'
s=open(P+'l2m19/b/r.py').read(); e17=open(P+'l2m17/b/r.py').read()
def swap(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
def cut(a,b,new):
    global s
    assert s.count(a)==1 and s.count(b)==1,(a[:60],b[:60]); i=s.index(a); j=s.index(b); assert j>i; s=s[:i]+new+s[j:]
def grab(a,b): i=e17.index(a); return e17[i:e17.index(b,i)]
s='''# l2m23 renderer: «Меч за $28 000 исчез за секунду» — the Execution Sword lawsuit (Lineage 1, Korea, 2012–2013) and the +9 sword (2020).
# Built by mk_r23.py from the l2m19 engine. Footage = real PC Lineage 2 from earlier videos + Markus's iPhone recordings (m_*, r_*).
# xAI stills (b/gen) are photos of objects and places only; the monitor gets real footage composited through a blue key.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <out_prefix> <t...> | cover <out.png>
'''+s[s.index('import math'):]
swap("'B':dict(name='КИСЛОТА',acc=(204,255,70),acc2=(118,212,28),panel=(13,15,12),tint=(6,9,5),flash=(242,255,222))",
     "'B':dict(name='ТЁПЛЫЙ',acc=(255,138,46),acc2=(232,100,22),panel=(18,15,13),tint=(12,10,9),flash=(255,238,220))")
swap("SHD=[B+'shots/',","SHD=[os.path.abspath(B+f'../../{x}/b/shots')+'/' for x in ('l2m18','l2m20','l2m22','l2m19')]+[")
swap("def screen_comp(im,name,content,bright=1.0,glare=0.09):\n","""@functools.lru_cache(None)
def woman_key():
    a=np.asarray(gimg('woman')).astype(np.float32); m=np.clip((a[...,2]-np.maximum(a[...,0],a[...,1])-18)/70,0,1)
    box=np.zeros(m.shape,np.float32); k=W/720; box[int(405*k):int(665*k),int(188*k):int(528*k)]=1; m=m*box
    d=a.copy(); lim=np.maximum(a[...,0],a[...,1]*0.55); d[...,2]=np.where(m>0,np.minimum(d[...,2],lim),d[...,2]); d[...,1]=np.where(m>0,np.minimum(d[...,1],a[...,0]*1.05+6),d[...,1])
    return d,np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)/255
def woman_comp(content,bright):
    d,m=woman_key(); k=W/720; x0,y0,x1,y1=[int(v*k) for v in (198,416,520,654)]
    c=np.asarray(content.convert('RGB').resize((x1-x0,y1-y0),Image.LANCZOS)).astype(np.float32)
    yy=np.linspace(0,1,c.shape[0])[:,None]; xx=np.linspace(0,1,c.shape[1])[None,:]
    c=(c*1.08+7)*bright*(1-0.16*((xx-.5)**2+(yy-.5)**2)*2)[...,None]
    full=np.zeros_like(d); full[y0:y1,x0:x1]=c; full[y0:y1,x0-9:x0]=c[:,:1]; full[y0:y1,x1:x1+9]=c[:,-1:]
    out=d*(1-m[...,None])+full*m[...,None]
    col=c.mean((0,1)); Y,X=np.mgrid[0:d.shape[0],0:d.shape[1]]; r=np.sqrt(((X-(x0+x1)/2)/520)**2+((Y-(y1+40))/420)**2)   # screen light on the desk
    out+=np.clip(1-r,0,1)[...,None]**2*col*0.16*(1-m[...,None])
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
def screen_comp(im,name,content,bright=1.0,glare=0.09):
    if name=='woman': return woman_comp(content,bright)
""")
swap("SCRSZ={'night'","SCRSZ={'woman':(1600,1000),'night'")
SCN='''TBRK=w(4)+0.18        # hook: the sword breaks on «уничтожила»
TGONE=w(35)+0.06      # «Вспышка…»
T9=w(107)-0.04        # «Плюс девять!»
SC=[
 (0.0, c(2),'img:woman','vert',V(z0=1.12,z1=1.2,cx=0.42,cy=0.42,scr=('mk_c',0.5))),
 (c(2), c(6),'img:sword','vert',V(z0=1.0,z1=1.14,cx=0.5,cy=0.4,tr=('flash',0.1))),
 (c(6), c(10),'epic_h','win',V(src=2.0,z0=1.0,z1=1.12,dark=0.3,tr=('flash',0.1))),
 (c(10), c(14),'img:gavel','vert',V(z0=1.0,z1=1.12,cx=0.5,cy=0.5,tr=('flash',0.1))),
 (c(14), 6.55,'img:seoul','vert',V(z0=1.0,z1=1.1,tr=('flash',0.1))),
 (6.55, c(18),'img:woman','vert',V(z0=1.0,z1=1.1,cx=0.4,cy=0.45,scr=('val_h',1.0),tr=('flash',0.08))),
 (c(18), c(21),'pc_castle','win',V(src=0.2,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(21), c(24),'epic_h','win',V(src=8.0,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(24), c(29),'img:sword','vert',V(z0=1.45,z1=1.3,cx=0.72,cy=0.3,tr=('flash',0.1))),
 (c(29), c(32),'mk_c','win',V(src=0.2,z0=1.0,z1=1.1,dark=0.35,tr=('flash',0.1))),
 (c(32), TGONE,'mk_a','win',V(src=1.6,z0=1.1,z1=1.25,dark=0.35,tr=('flash',0.06))),
 (TGONE, c(37),'val_h','win',V(src=9.0,z0=1.1,z1=1.2,red=0.2,tr=('flash',0.2))),
 (c(37), c(40),'prison_h','win',V(src=3.0,z0=1.0,z1=1.1,dark=0.35,desatramp=(w(39)-0.05,w(39)+0.25),tr=('flash',0.08))),
 (c(40), c(44),'raid2','win',V(src=13.3,z0=1.0,z1=1.1,dark=0.2,tr=('flash',0.1))),
 (c(44), c(49),'img:court','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.55,tr=('flash',0.1))),
 (c(49), c(51),'mk_b','win',V(src=0.05,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(51), c(53),'dw_fs','win',V(src=1.0,z0=1.05,z1=1.15,tr=('flash',0.08))),
 (c(53), c(55),'pvp_h','win',V(src=0.6,z0=1.05,z1=1.2,red=0.2,tr=('flashred',0.1))),
 (c(55), c(58),'img:court','vert',V(z0=1.35,z1=1.45,cx=0.5,cy=0.52,tr=('flash',0.1))),
 (c(58), c(62),'field','win',V(src=3.0,z0=1.0,z1=1.1,dark=0.4,tr=('flash',0.08))),
 (c(62), c(66),'arch_boom','win',V(src=4.6,z0=1.05,z1=1.15,dark=0.2,tr=('flash',0.08))),
 (c(66), c(69),'mage_fire','win',V(src=1.4,z0=1.05,z1=1.15,dark=0.2,tr=('flash',0.08))),
 (c(69), c(75),'m_buy','mob',V(src=0.2,py=690,z0=1.0,z1=1.1,cx=0.7,cy=0.4,tr=('flash',0.1))),
 (c(75), c(77),'val_h','win',V(src=0.5,z0=1.0,z1=1.1,dark=0.2,tr=('flash',0.08))),
 (c(77), c(79),'val_drg','win',V(src=1.0,z0=1.0,z1=1.15,red=0.3,dark=0.2,tr=('flashred',0.1))),
 (c(79), c(81),'epic_h','win',V(src=4.0,z0=1.05,z1=1.15,dark=0.2,tr=('flash',0.08))),
 (c(81), c(83),'last_v','win',V(src=1.0,z0=1.1,z1=1.25,dark=0.2,tr=('flash',0.08))),
 (c(83), c(85),'img:gavel','vert',V(z0=1.3,z1=1.4,cx=0.45,cy=0.5,tr=('flash',0.12))),
 (c(85), c(88),'img:court','vert',V(z0=1.6,z1=1.7,cx=0.5,cy=0.5,tr=('flash',0.08))),
 (c(88), c(92),'pc_raid2','win',V(src=3.0,z0=1.05,z1=1.12,dark=0.2,tr=('flash',0.08))),
 (c(92), c(95),'val_drg','win',V(src=2.6,z0=1.0,z1=1.12,dark=0.3,tr=('flash',0.08))),
 (c(95), c(98),'img:gavel','vert',V(z0=1.05,z1=1.15,cx=0.5,cy=0.55,dark=0.15,tr=('flash',0.1))),
 (c(98), c(101),'img:seoul','vert',V(z0=1.15,z1=1.0,tr=('flash',0.1))),
 (c(101), c(103),'pc_castle','win',V(src=2.0,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(103), T9,'mk_c','win',V(src=2.6,z0=1.05,z1=1.2,dark=0.3,tr=('flash',0.08))),
 (T9, c(109),'img:sword','vert',V(z0=1.1,z1=1.25,cx=0.5,cy=0.4,gold=0.4,tr=('flash',0.2))),
 (c(109), c(112),'throne','win',V(src=1.0,z0=1.0,z1=1.12,tr=('flash',0.1))),
 (c(112), c(115),'last_v','win',V(src=9.0,z0=1.0,z1=1.1,tr=('flash',0.08))),
 (c(115), c(118),'raid2','win',V(src=32.0,z0=1.0,z1=1.1,dark=0.1,tr=('flash',0.1))),
 (c(118), c(121),'mk_b','win',V(src=0.3,speed=0.6,z0=1.1,z1=1.2,tr=('flash',0.08))),
 (c(121), c(125),'img:gold','vert',V(z0=1.0,z1=1.1,cx=0.5,cy=0.4,fx='glint',tr=('flash',0.12))),
 (c(125), c(129),'img:gold','vert',V(z0=1.9,z1=2.1,cx=0.5,cy=0.2,fx='glint',tr=('flash',0.08))),
 (c(129), c(131),'mk_a','win',V(src=2.4,z0=1.1,z1=1.2,dark=0.45,tr=('flash',0.1))),
 (c(131), c(135),'img:gavel','duo',V(z0=1.0,z1=1.1,tr=('flash',0.1))),
 (c(135), c(139),'r_square','mob',V(src=1.0,z0=1.0,z1=1.06,tr=('flash',0.12))),
 (c(139), c(142),'m_comm','mob',V(src=1.0,z0=1.0,z1=1.08,cx=0.4,tr=('flash',0.08))),
 (c(142), c(145),'m_fight','mob',V(src=0.4,py=690,z0=1.0,z1=1.08,tr=('flash',0.08))),
 (c(145), c(146),'m_hills','mob',V(src=2.0,py=690,z0=1.0,z1=1.08,tr=('flash',0.08))),
 (c(146), c(150),'m_island','mob',V(src=4.4,py=690,z0=1.0,z1=1.1,red=0.1,tr=('flashred',0.1))),
 (c(150), AV0+DROP+0.05,'r_square','mob',V(src=6.0,z0=1.05,z1=1.15,dark=0.15,tr=('flash',0.1))),
]
'''
cut('# key moments (story time)\n','\n# ---------- iPhone mock-up',SCN)
swap("    if mode=='mob':\n","""    if mode=='duo':          # the court above, the gold sword slides in below
        if t<w(133)-0.06: return cover(g,W,H,z=z).convert('RGBA')
        p2=eout((t-(w(133)-0.06))/0.22); hh=H//2; y=int(H-hh*p2)
        up=cover(g,W,hh,z=1.05).convert('RGBA'); lo=cover(img_fx('gold',{'fx':'glint'},t),W,hh,z=lerp(1.15,1.05,p2),cy=0.22).convert('RGBA')
        base=cover(g,W,H,z=z).convert('RGBA'); base=Image.blend(base,Image.new('RGBA',(W,H),(0,0,0,255)),p2); base.paste(fade_in(up,p2),(0,0),fade_in(up,p2)); base.paste(lo,(0,y))
        ImageDraw.Draw(base).rectangle((0,y-5,W,y+5),fill=ACC+(255,)); return base
    if mode=='mob':
""")
CAP='''KEY={'уничтожила','$28','000','суд','64','меч','казни','исчез','вспышка','нет','вернула','промахнулась','серьгу','вердикт','неосторожность',
     'вернули','девять','первый','статую','настоящий','золота','бриллиантами','памятник','безопасно','страх','нажал'}
DISP={7:'$28 000',8:None,9:None,15:'2012-й.',17:'64,',98:'Проходит',99:'7',137:'Lineage 2',138:None}
DISPC={}
HIDE=[]
'''
cut('KEY={',"\ndef build_groups():",CAP)
cut("HERO=[(w(22)","def hero_active(t)","""HERO=[(w(7)-0.05,c(10)-0.02,'count',(28000,'долларов',0.55,'$')),
      (T9,c(109)-0.02,'title',('+9',None,None))]
""")
G17=(grab("@functools.lru_cache(None)\ndef shadow_plate","def draw_sword")+grab("def shards_on","def gem(")+
     grab("@functools.lru_cache(None)\ndef scroll_img","RX0,RX1=")).replace('(240,255,200)','(255,226,190)')
GFX='''# ---------- l2m23 graphics ----------
WHT=(255,255,255); FAIL=(214,46,40); OKG=(70,196,96); BTY=1060
def flash_over(b,t,ts,col=(255,60,50),amax=0.55,dur=0.28):
    u=t-ts
    if 0<=u<dur: b.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*amax*(1-u/dur)**1.5),)))
SHAKES=[(TBRK,30),(w(11)+0.1,14),(TGONE,26),(w(43)+0.02,14),(w(54)+0.05,14),(w(77)+0.1,22),(w(95),16),(w(97)+0.04,16),(T9,26)]
def shake_img(b,t):
    dx=dy=0.0
    for ts,amp in SHAKES:
        u=t-ts
        if 0<=u<0.6: e=amp*math.exp(-u*8); dx+=e*math.sin(u*58); dy+=e*0.6*math.cos(u*47)
    if abs(dx)<0.5 and abs(dy)<0.5: return b
    s_=1.04; bb=b.resize((int(W*s_),int(H*s_)),Image.BILINEAR); x0=(bb.width-W)/2-dx; y0=(bb.height-H)/2-dy
    return bb.crop((int(x0),int(y0),int(x0)+W,int(y0)+H))
'''+G17+'''
def shatter(b,t,tb,x,y,L,n=60):
    O=Image.new('RGBA',(W,H),(0,0,0,0)); shards_on(ImageDraw.Draw(O),t,tb,x,y,L,n=n); b.alpha_composite(O)
# --- item slot: the photo of the sword in an inventory cell
@functools.lru_cache(None)
def slot_img(kind):
    q=400; P=Image.new('RGBA',(q+80,q+150),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((40,52,40+q,52+q+66),radius=30,fill=(0,0,0,190)); P=P.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(P)
    full=kind!='empty'; col=ACC if full else (120,116,112)
    d.rounded_rectangle((40,40,40+q,40+q+66),radius=30,fill=PANEL+(246,))
    if full:
        im=gimg('sword'); c_=im.crop((60,190,1080,1210)).resize((q-24,q-24),Image.LANCZOS); m=Image.new('L',c_.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,q-25,q-25),radius=22,fill=255); P.paste(c_,(52,52),m)
    else:
        d.rounded_rectangle((52,52,28+q,28+q),radius=22,fill=(8,7,7,255)); d.line((190,190,290,290),fill=(150,44,38,255),width=14); d.line((290,190,190,290),fill=(150,44,38,255),width=14)
    d.rounded_rectangle((40,40,40+q,40+q+66),radius=30,outline=col+(255,),width=5)
    d.text((40+q/2,40+q+26),'МЕЧ КАЗНИ' if full else 'ПУСТО',font=UNB(42,900),fill=(WHT if full else (190,150,146))+(255,),anchor='mm'); return P
def slot_show(b,t,t0,tb,t1,cx=540,cy=770):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    I=scaled(slot_img('empty' if t>=tb else 'full'),lerp(0.6,1.0,back((t-t0)/0.25))); b.alpha_composite(fade_in(I,a),(int(cx-I.width/2),int(cy-I.height/2)))
# --- the court rebuilds the morning: four steps
STEPS=[(62,'Другая вещь','НЕ ВЫШЛО',FAIL),(69,'Свиток для оружия','КУПЛЕН',OKG),(76,'Меч Казни','ИСЧЕЗ',FAIL),(81,'Серьга','ЗАТОЧИЛА',None)]
MARK=[w(65)-0.02,w(71)-0.02,w(78)-0.02,w(82)-0.06]
def steps_panel(b,t):
    t0=c(58)+0.04; t1=c(83)-0.05; a=life(t,t0,t1,0.1)
    if a<=0: return
    P=Image.new('RGBA',(W,620),(0,0,0,0)); d=ImageDraw.Draw(P); x0,x1=60,1020; rh=84; n=sum(t>=w(i)-0.05 for i,*_ in STEPS)
    vis=sum(eout((t-(w(i)-0.05))/0.18) for i,*_ in STEPS[:n]); hh=int(84+vis*rh+16*(vis>0))
    d.rounded_rectangle((x0,20,x1,20+hh),radius=28,fill=PANEL+(242,),outline=ACC+(255,),width=3)
    d.text((x0+34,62),'УТРО 2 ДЕКАБРЯ 2012',font=UNB(38,900),fill=ACC+(255,),anchor='lm')
    for k,(i,nm,st,col) in enumerate(STEPS[:n]):
        y=104+k*rh+rh//2; al=int(255*eout((t-(w(i)-0.05))/0.18))
        d.ellipse((x0+30,y-26,x0+82,y+26),fill=ACC+(al,)); d.text((x0+56,y),str(k+1),font=UNB(32,900),fill=INK+(al,),anchor='mm')
        d.text((x0+104,y),nm,font=INTB(44,800),fill=WHT+(al,),anchor='lm')
        if t>=MARK[k]:
            f=UNB(32,900); tw=f.getlength(st); col=col or ACC
            d.rounded_rectangle((x1-78-tw,y-31,x1-30,y+31),radius=16,fill=col+(255,)); d.text((x1-54-tw/2,y),st,font=f,fill=(INK if col==ACC else WHT)+(255,),anchor='mm')
    b.alpha_composite(fade_in(P,a),(0,int(lerp(40,0,eout((t-t0)/0.2)))+60))
# --- the safe scale
def scale_panel(b,t):
    t0=c(142); t1=c(150)-0.05; a=life(t,t0,t1,0.1)
    if a<=0: return
    P=Image.new('RGBA',(W,190),(0,0,0,0)); d=ImageDraw.Draw(P); ts=[w(142)+0.05,w(143)+0.02,w(144)+0.05,w(146)+0.05,w(146)+0.25]
    for k in range(5):
        x=94+k*184; lit=t>=ts[k]; col=(OKG if k<3 else FAIL) if lit else (44,40,38)
        d.rounded_rectangle((x,20,x+156,150),radius=26,fill=col+(246,),outline=(255,255,255,90),width=3); d.text((x+78,85),f'+{k+1}',font=UNB(56,900),fill=(WHT if lit else (120,114,110))+(255,),anchor='mm')
    b.alpha_composite(fade_in(P,a),(0,960))
def years(b,t):
    t0=w(98)-0.04; t1=c(101)-0.05; a=life(t,t0,t1,0.08)
    if a<=0: return
    y=2013+int(7*ease((t-t0-0.1)/0.75)); L=big_txt(str(y),230,ACC); L=scaled(L,min(1,1000/L.width)); b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),620))

def fit_sticker(s_,size,**k):       # keep stickers off the frame edges
    while True:
        I=sticker_img(s_,size,**k)
        if I.width<=1000 or size<40: return I
        size-=3
def story_graphics(b,t):
    # hook
    flash_over(b,t,TBRK,col=(255,255,255),amax=0.95,dur=0.3); shatter(b,t,TBRK,540,800,900,80)
    if TBRK<=t<c(6)+0.1: stamp_show(b,t,TBRK+0.12,c(6)-0.05,'УНИЧТОЖЕН',400,RED,110,rot=-6)
    stamp_show(b,t,w(11)+0.1,c(14)-0.05,'ИСК В СУД',420,RED,130,rot=-6)
    pill_show(b,t,w(14)-0.04,6.5,'КОРЕЯ · 2012',W/2,300,sc=0.9)
    slap(b,fit_sticker('64 ГОДА',110),540,330,t,w(16)-0.04,c(18)-0.05,rot=-3)
    pill_show(b,t,w(22)-0.05,c(24)-0.05,'ПЕРВАЯ LINEAGE',W/2,330,sc=0.8)
    foot(b,t,c(18),c(24)-0.05,'в кадре — Lineage 2',WY+WH+34)
    pop_show(b,t,w(26)-0.04,c(29)-0.05,card_img('МЕЧ КАЗНИ','цена — до 30 000 000 вон',PANEL,WHT,tsize=88),W/2,360)
    # the scroll and the empty slot
    slot_show(b,t,c(29)+0.03,TGONE,c(40)-0.06)
    scroll_fly(b,t,w(30)-0.05,w(34)+0.3,980,1150,560,800)
    flash_over(b,t,TGONE,col=(255,250,240),amax=1.0,dur=0.4); shatter(b,t,TGONE,540,790,560,70)
    pop_show(b,t,c(40)+0.03,c(44)-0.05,card_img('NCSOFT','просьба вернуть меч',PANEL,WHT,tsize=80),W/2,310)
    stamp_show(b,t,w(43)+0.02,c(44)-0.05,'ОТКАЗ',774,RED,170,rot=-7)
    pill_show(b,t,w(44)-0.04,c(49)-0.05,'СЕУЛ · СУД',W/2,300,sc=0.85)
    slap(b,fit_sticker('ХОТЕЛА — ДЕШЁВУЮ',72),540,340,t,w(49)-0.04,c(53)-0.05,rot=-3)
    slap(b,fit_sticker('ПОПАЛА — В МЕЧ',78,bg=FAIL,fg=WHT),540,340,t,w(53)-0.04,c(55)-0.05,rot=3)
    pill_show(b,t,w(55)-0.04,c(58)-0.05,'РАЗБОР ПО ШАГАМ',W/2,300,sc=0.72)
    steps_panel(b,t)
    flash_over(b,t,w(77)+0.1,col=(255,70,50),amax=0.5,dur=0.3)
    stamp_show(b,t,w(83)-0.02,c(84)-0.05,'ВЕРДИКТ',420,WHT,140,rot=-5)
    slap(b,fit_sticker('НА ОШИБКУ НЕ ПОХОЖЕ',64,bg=FAIL,fg=WHT),540,420,t,w(84)-0.04,c(88)-0.05,rot=-3)
    slap(b,fit_sticker('А ЕСЛИ ОШИБКА?',76),540,340,t,w(88)-0.04,c(92)-0.05,rot=3)
    slap(b,fit_sticker('ГРУБАЯ НЕОСТОРОЖНОСТЬ',58,bg=FAIL,fg=WHT),540,340,t,w(93)-0.04,c(95)-0.05,rot=-3)
    stamp_show(b,t,w(95)-0.02,c(98)-0.05,'ИСК ОТКЛОНЁН',420,RED,108,rot=-6)
    years(b,t)
    pill_show(b,t,w(101)-0.04,c(103)-0.05,'ДРУГОЙ ИГРОК',W/2,330,sc=0.8)
    slot_show(b,t,c(103)+0.03,99,T9-0.1,cy=700); button(b,t,c(103)+0.05,T9-0.12,'ЗАТОЧИТЬ',presses=(w(106)+0.05,),y=1060)
    flash_over(b,t,T9,col=(255,240,220),amax=0.9,dur=0.4)
    slap(b,fit_sticker('ПЕРВЫЙ В ИСТОРИИ',74),540,330,t,w(109)-0.04,c(115)-0.05,rot=-3)
    pill_show(b,t,w(115)-0.04,c(118)-0.05,'NCSOFT · 2020',W/2,330,sc=0.8)
    slap(b,fit_sticker('СТАТУЯ В ИГРЕ',84),540,340,t,w(118)-0.04,c(121)-0.05,rot=-3)
    foot(b,t,c(121),c(129)-0.05,'иллюстрация',1560)
    button(b,t,c(129)+0.03,c(131)-0.06,'ЗАТОЧИТЬ',presses=(w(130)+0.05,),y=774)
    if t>=c(131):
        slap(b,fit_sticker('ЕЙ — СУД',92,bg=FAIL,fg=WHT),540,250,t,w(132)-0.04,c(135)-0.05,rot=-3); slap(b,fit_sticker('ЕМУ — ПАМЯТНИК',80),540,1560,t,w(134)-0.04,c(135)-0.05,rot=3)
    pill_show(b,t,w(136)-0.04,c(142)-0.05,'МОБИЛЬНАЯ LINEAGE 2',W/2,330,sc=0.66)
    foot(b,t,c(135)+0.2,c(142)-0.05,'неофициальный сервер L2Meta',420)
    scale_panel(b,t)
    slap(b,fit_sticker('БЕЗОПАСНО',84,bg=OKG,fg=INK),540,340,t,w(145)-0.04,c(146)-0.05,rot=-3)
    slap(b,fit_sticker('НА СВОЙ СТРАХ',84,bg=FAIL,fg=WHT),540,340,t,w(147)-0.04,c(150)-0.05,rot=3)
    button(b,t,c(150)+0.02,AV0-0.02,'ЗАТОЧИТЬ?',pulse=True,y=360)

'''
cut('# ---------- l2m19 graphics: Antharas ----------\n','# ---------- end screen ----------',GFX)
i=s.index('def cover_img():'); j=s.index('def frame_at(fi)'); s=s[:i]+'''def cover_img():
    b=cover(gimg('sword'),W,H,z=1.05,cy=0.4).convert('RGBA')
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    for y in range(H): d.line((0,y,W,y),fill=(0,0,0,int(215*max(1-y/900,0)**0.8+190*max(0,(y-1150)/770))))
    b.alpha_composite(sh); O=Image.new('RGBA',(W,H),(0,0,0,0)); shards_on(ImageDraw.Draw(O),0.24,0.0,430,1060,900,n=70); b.alpha_composite(O); b.alpha_composite(vignette())
    big_line(b,'МЕЧ ЗА',225,150,(255,255,255)); big_line(b,'$28 000',430,240,ACC,stroke=12)
    big_line(b,'ИСЧЕЗ ЗА СЕКУНДУ',625,120,(255,255,255))
    S=sticker_img('И ОНА ПОШЛА В СУД',62,bg=FAIL,fg=WHT).rotate(-3,resample=Image.BICUBIC,expand=True); b.alpha_composite(S,(int(W/2-S.width/2),int(1450-S.height/2)))
    return b.convert('RGB')
'''+s[j:]
swap("        frame(float(sys.argv[2])).save(sys.argv[3]); sys.exit()","        for x_ in sys.argv[3:]: frame(float(x_)).save(f'{sys.argv[2]}_{float(x_):05.2f}.png')\n        sys.exit()")
open(P+'l2m23/b/r.py','w').write(s); print(len(s.split(chr(10))),'lines')
