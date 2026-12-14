# builds docs/projects/l2m14/b/r.py from the l2m13 renderer + l2m14 scenes/graphics/cover (run: python3 mk_r14.py)
import re
SRC='/home/user/explainer-video-releases/docs/projects/l2m13/b/r.py'
DST='/home/user/explainer-video-releases/docs/projects/l2m14/b/r.py'
s=open(SRC).read()
def swap(old,new):
    global s
    assert s.count(old)==1,old[:70]; s=s.replace(old,new)

HEAD='''# l2m14 renderer: «Десять лет Lineage 2 пытались засунуть в телефон» — 2000s PC clubs -> L2 Revolution (2016, $176M first month)
# and Lineage 2M (2019): big money, but different mobile games -> 2026: fans run the real Interlude on phones (L2Meta, unofficial).
# Engine, captions and the whole end card are the l2m13 ones (end card v5 unchanged, avatar/phone/CTA read from l2m10, no new HeyGen).
# Mobile footage = ONLY Markus's own iPhone screen recording (b/shots/rec_*, cut by prep.py from src/sdr.mp4) and his red-phone clip
# IMG_0011 (b/shots/rphone11, tracked by phone_prep.py). PC cutaways from l2m07/l2m09/l2m10 shots, xAI stills b/gen + l2m13/b/gen.
# New modes: 'mob' (recording inside a landscape phone mock-up on a blurred bg, optional grow-in), 'ins' (red-phone insert with
# feathered edges), 'split' (PC 2006 window on top, phone with the classic layout below).
# usage: python3 r.py <f0> <f1> <out.mkv>   or   python3 r.py still <t> <out.png>   or   python3 r.py cover <out.png>
'''
s=HEAD+s[s.index('import math'):]

swap("SHD=[L10+'b/shots/',","SHD=[B+'shots/',L10+'b/shots/',")
swap("G12=B+'gen/'                      # xAI grok-imagine-image stills (720x1280)",
     "G12=B+'gen/'                      # xAI grok-imagine-image stills (720x1280)\nG13=os.path.abspath(B+'../../l2m13/b/gen')+'/'   # l2m13 stills (pcbang, hall)")
swap("    im=Image.open(G12+name+'.jpg').convert('RGB')",
     "    im=Image.open(next(p+name+'.jpg' for p in (G12,G13) if os.path.exists(p+name+'.jpg'))).convert('RGB')")

SCN='''SC=[
 # "Десять лет Lineage 2 пытались засунуть в телефон." — big PC battle, then it gets squeezed into a phone
 (0.0, c(4),'epic_h','vert',V(src=2.0,z0=1.28,z1=1.12,gold=0.1)),
 (c(4), c(8),'epic_h','mob',V(src=3.6,grow=(c(4),c(4)+0.55,2.5),z0=1.0,z1=1.08)),
 # "Получалось что угодно, кроме Lineage 2."
 (c(8), c(14),'img:l2title','vert',V(z0=1.04,z1=1.18,cx=0.3,cy=0.62,tr=('flash',0.1))),
 # "В нулевых по ней сходили с ума: клубы до утра, осады на сотни человек."
 (c(14), c(21),'img:pcbang','vert',V(z0=1.04,z1=1.14,cx=0.4,fx='screens',tr=('dissolve',0.2))),
 (c(21), c(24),'img:hall','vert',V(z0=1.14,z1=1.04,cy=0.4,fx='screens',tr=('flash',0.1))),
 (c(24), c(28),'castle','win',V(src=0.5,z0=1.05,z1=1.14,dark=0.15)),
 # "В шестнадцатом вышла Revolution — сто семьдесят шесть миллионов долларов за месяц. Потом — Lineage 2M."
 (c(28), c(33),'img:rev','vert',V(z0=1.02,z1=1.12,cy=0.55,tr=('flash',0.1))),
 (c(33), c(38),'img:rev','vert',V(z0=1.25,z1=1.38,cx=0.45,cy=0.55,dark=0.1)),
 (c(38), c(42),'img:l2m','vert',V(z0=1.06,z1=1.16,cy=0.4,tr=('flash',0.1))),
 # "Деньги огромные, но это были другие игры — под мобилку. Не та линейка."
 (c(42), c(44),'img:l2m','vert',V(z0=1.2,z1=1.12,cy=0.4,gold=0.2)),
 (c(44), c(51),'img:rev','vert',V(z0=1.06,z1=1.16,cy=0.6,tr=('dissolve',0.2))),
 (c(51), c(54),'img:l2title','vert',V(z0=1.35,z1=1.45,cx=0.25,cy=0.65,desat=0.6,dark=0.2)),
 # "А в этом году фанаты запустили на телефоне ту самую: Интерлюд, как на компе в две тысячи шестом."
 # the same cafe phone, now with the REAL screen: META loading screen from Markus's recording (warped into the photo)
 (c(54), c(59),'img:l2title','vert',V(z0=1.1,z1=1.2,cx=0.3,cy=0.62,scr=('meta',2.3),scr_on=0.16,tr=('flash',0.12))),
 (c(59), c(64),'rphone11','ins',V(src=0.2,z0=1.0,z1=1.06,tr=('flash',0.1))),
 (c(64), c(70),'rec_classic','split',V(src=1.0,top='epic_h',top_src=6.0,z0=1.0,z1=1.04,tr=('flash',0.1))),
 # "Управление под пальцы, интерфейс переставляешь как удобно." — four HUD layouts from the recording
 (c(70), c(72),'rec_classic','mob',V(src=3.5,z0=1.0,z1=1.03,tr=('flash',0.08))),
 (c(72), c(74),'rec_strips','mob',V(src=0.6,z0=1.0,z1=1.03,tr=('flash',0.08))),
 (c(74), c(76),'rec_ring','mob',V(src=0.3,z0=1.0,z1=1.03,tr=('flash',0.08))),
 (c(76), c(77),'rec_arc','mob',V(src=0.6,z0=1.0,z1=1.03,tr=('flash',0.08))),
 # "В ноябре открылся мобильный сервер, за два часа больше двух тысяч онлайн."
 (c(77), c(82),'rec_crowd','mob',V(src=2.6,z0=1.0,z1=1.1,cx=0.45,tr=('dissolve',0.2))),
 (c(82), c(89),'rec_crowd','mob',V(src=5.6,z0=1.1,z1=1.2,cx=0.5)),
 # "А ещё можно так: днём фармишь с телефона, вечером за компом — тем же персонажем."
 (c(89), c(97),'img:metro','vert',V(z0=1.02,z1=1.14,cx=0.6,cy=0.6,scr=('rec_snow',0.4),tr=('flash',0.1))),
 (c(97), c(100),'img:desk','vert',V(z0=1.04,z1=1.12,cx=0.7,tr=('flash',0.1))),
 (c(100), c(103),'img:desk','vert',V(z0=1.2,z1=1.3,cx=0.75,cy=0.6,fx='screens')),
 # "Та самая линейка из нулевых — теперь в кармане."
 (c(103), AV0+DROP+0.05,'rphone11','ins',V(src=2.9,z0=1.0,z1=1.08,gold=0.15,tr=('dissolve',0.25))),
]

# ---------- phone mock-up (landscape) for Markus's screen recording ----------
SCR=(1000,460)          # phone screen = recording aspect 2622x1206 (2.17:1)
PY=760                  # phone centre y (captions at CAPY=1232 stay free)
@functools.lru_cache(maxsize=6)
def phone_shell(sw,sh):
    bz=max(10,int(22*sw/1000)); pw,ph=sw+2*bz,sh+2*bz; r=int(ph*0.17); M=70
    P=Image.new('RGBA',(pw+2*M,ph+2*M),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((M,M+16,M+pw,M+ph+16),radius=r,fill=(0,0,0,190)); P=P.filter(ImageFilter.GaussianBlur(24)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((M,M,M+pw,M+ph),radius=r,fill=(20,20,24,255),outline=(110,110,122,255),width=max(2,bz//5))
    d.rounded_rectangle((M+3,M+3,M+pw-3,M+ph-3),radius=r-3,outline=(54,54,62,255),width=max(1,bz//7))
    d.ellipse((M+bz*0.22,M+ph/2-bz*0.2,M+bz*0.62,M+ph/2+bz*0.2),fill=(44,44,52,255))   # camera (landscape: left edge)
    m=Image.new('L',(sw,sh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),radius=max(6,r-bz),fill=255)
    return P,m,bz,M
def put_phone(base,g,cx,cy,k=1.0,z=1.0,zx=0.5,zy=0.5):
    sw,sh=int(SCR[0]*k)//2*2,int(SCR[1]*k)//2*2
    P,m,bz,M=phone_shell(sw,sh)
    scr=cover(g,sw,sh,z=z,cx=zx,cy=zy)
    x0=int(cx-P.width/2); y0=int(cy-P.height/2)
    base.alpha_composite(P,(x0,y0)); base.paste(scr,(x0+M+bz,y0+M+bz),m)
    return (x0+M+bz,y0+M+bz,sw,sh)
SPLIT_TOP=(150,608)     # PC window y, height in 'split'
SPLIT_PY=1080           # phone centre in 'split'
'''
i=s.index('SC=['); j=s.index('# ---------- generated stills'); s=s[:i]+SCN+'\n'+s[j:]

# scene_frame: new modes mob / ins / split
swap("""    if mode=='vert':
        return cover(g,W,H,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5)).convert('RGBA')
""","""    if mode=='vert':
        return cover(g,W,H,z=z,cx=o.get('cx',0.5),cy=o.get('cy',0.5)).convert('RGBA')
    if mode=='mob':
        base=blurbg(g,dark=0.62).convert('RGBA'); k=1.0
        if 'grow' in o:
            ga,gb,k0=o['grow']; k=lerp(k0,1.0,eout((t-ga)/(gb-ga)))
        put_phone(base,g,W/2,PY,k=k,z=z,zx=o.get('cx',0.5),zy=o.get('cy',0.5)); return base
    if mode=='ins':
        base=blurbg(g,dark=0.6).convert('RGBA')
        L=g.convert('RGBA'); L.putalpha(phone_mask()); L=scaled(L,z)
        base.alpha_composite(L,(int(W/2-L.width/2),int(PY-L.height/2))); return base
    if mode=='split':
        rel=t-t0; ti=o.get('top_src',0.0)+max(0,rel)
        top=grade(load(o['top'],int(math.floor(ti*FPS+1e-6))+1),dark=0.05)
        base=blurbg(top,dark=0.62).convert('RGBA')
        ty,th=SPLIT_TOP; base.paste(cover(top,W,th,z=lerp(1.04,1.1,p)),(0,ty))
        sh=Image.new('RGBA',(W,50),(0,0,0,0)); d=ImageDraw.Draw(sh)
        for y in range(50): d.line((0,y,W,y),fill=(0,0,0,int(120*(1-y/50)**2)))
        base.alpha_composite(sh,(0,ty+th)); base.alpha_composite(sh.transpose(Image.FLIP_TOP_BOTTOM),(0,ty-50))
        put_phone(base,g,W/2,SPLIT_PY,k=1.0,z=z); return base
""")

SCRCODE='\n# ---------- real screens warped into the xAI stills (no AI drawing): corner coords are in the 720x1280 originals ----------\nQUAD={\'metro\':((112,493),(591,460),(616,719),(152,766)),      # TL TR BR BL of the lit display\n      \'l2title\':((77,579),(352,537),(549,1001),(185,1080))}\nSCRSZ={\'metro\':(1000,540),\'l2title\':(700,1400)}                # content canvas before the warp\nSKINZ={\'metro\':[((90,630),(200,630),(205,800),(90,800)),((535,585),(660,585),(660,700),(535,700))]}  # thumbs over the glass\ndef homog(dst,src):\n    A=[];bv=[]\n    for (x,y),(u,v) in zip(dst,src):\n        A.append([x,y,1,0,0,0,-u*x,-u*y]); bv.append(u)\n        A.append([0,0,0,x,y,1,-v*x,-v*y]); bv.append(v)\n    return tuple(np.linalg.solve(np.array(A,float),np.array(bv,float)).tolist())\ndef occl(name,box):\n    x0,y0,x1,y1=box\n    if name not in SKINZ: return 1.0\n    a=np.asarray(gimg(name).crop(box)).astype(np.float32); R,G,B_=a[...,0],a[...,1],a[...,2]\n    skin=((R>85)&(R>G+10)&(R>B_+22)&(G>B_-6)).astype(np.uint8)*255\n    zone=Image.new(\'L\',(x1-x0,y1-y0),0); d=ImageDraw.Draw(zone); sc=W/720.0\n    for poly in SKINZ[name]: d.polygon([(x*sc-x0,y*sc-y0) for x,y in poly],fill=255)\n    s_=Image.fromarray(np.minimum(skin,np.asarray(zone))).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.4))\n    return 1-np.asarray(s_).astype(np.float32)/255\n@functools.lru_cache(None)\ndef quad_geom(name):\n    sc=W/720.0; q=[(x*sc,y*sc) for x,y in QUAD[name]]\n    x0=int(min(p_[0] for p_ in q))-4; y0=int(min(p_[1] for p_ in q))-4; x1=int(max(p_[0] for p_ in q))+5; y1=int(max(p_[1] for p_ in q))+5\n    cw,ch=SCRSZ[name]; co=homog([(x-x0,y-y0) for x,y in q],[(0,0),(cw,0),(cw,ch),(0,ch)])\n    m=Image.new(\'L\',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=int(min(cw,ch)*0.085),fill=255)\n    mw=np.asarray(m.transform((x1-x0,y1-y0),Image.PERSPECTIVE,co,Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)/255\n    a=mw*occl(name,(x0,y0,x1,y1))\n    return (x0,y0,x1,y1),co,Image.fromarray(np.clip(a*255,0,255).astype(np.uint8))\ndef screen_comp(im,name,content,bright=1.0,glare=0.09):\n    (x0,y0,x1,y1),co,m=quad_geom(name)\n    c=content.convert(\'RGB\').resize(SCRSZ[name],Image.LANCZOS)\n    wp=c.transform((x1-x0,y1-y0),Image.PERSPECTIVE,co,Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.55))\n    a=np.asarray(wp).astype(np.float32)*0.94*bright+4\n    hh,ww=a.shape[:2]; yy=np.linspace(0,1,hh)[:,None]; xx=np.linspace(0,1,ww)[None,:]\n    gl=np.clip(1-np.abs((xx*0.75+yy*0.65)-0.62)/0.22,0,1)**2*255*glare      # soft diagonal reflection on the glass\n    a=a+gl[...,None]*np.array([0.95,0.98,1.0],np.float32)\n    out=im.copy(); out.paste(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),(x0,y0),m); return out\ndef feather(img,f):\n    m=Image.new(\'L\',img.size,0); ImageDraw.Draw(m).rectangle((f,f,img.width-1-f,img.height-1-f),fill=255)\n    return m.filter(ImageFilter.GaussianBlur(f*0.6))\ndef meta_splash(i):\n    # portrait splash built ONLY from Markus\'s recording (rec_load): META logo, "Идёт загрузка", progress bar, tip — re-stacked\n    f=load(\'rec_load\',i); fw,fh=f.size; cw,ch=SCRSZ[\'l2title\']\n    C=Image.new(\'RGB\',(cw,ch),(38,38,50)); k=cw*0.98/(0.5035*fw)\n    def put(box,cy,kk=k):\n        x0,y0,x1,y1=box; im=f.crop((int(x0*fw),int(y0*fh),int(x1*fw),int(y1*fh)))\n        im=im.resize((max(1,int(im.width*kk)),max(1,int(im.height*kk))),Image.LANCZOS)\n        C.paste(im,(int(cw/2-im.width/2),int(cy-im.height/2)),feather(im,max(2,int(min(im.size)*0.08))))\n    put((0.2517,0.0249,0.7552,0.6385),ch*0.37)\n    put((0.4195,0.7546,0.5797,0.8126),ch*0.59)\n    put((0.2998,0.8259,0.6995,0.8657),ch*0.625)\n    put((0.2288,0.8789,0.7704,0.9701),ch*0.675,kk=k*0.9)\n    ImageDraw.Draw(C).rounded_rectangle((int(0.236*cw),-30,int(0.665*cw),int(0.028*ch)),radius=18,fill=(8,8,10))   # the photo\'s notch\n    return C\ndef screen_into(name,o,rel,im):\n    kind,src=o[\'scr\']; i=int(math.floor((src+max(0,rel))*FPS+1e-6))+1\n    if kind==\'meta\': c=meta_splash(i)\n    else:\n        f=load(kind,i); asp=SCRSZ[name][0]/SCRSZ[name][1]*1.05; cwid=min(f.width,int(f.height*asp))\n        c=f.crop(((f.width-cwid)//2,0,(f.width+cwid)//2,f.height))\n    on=o.get(\'scr_on\'); b=1.0\n    if on: b=0.03+0.97*eout((rel-0.04)/on)\n    return screen_comp(im,name,c,bright=b)\n\ndef scene_frame(k,t):'
swap('\ndef scene_frame(k,t):',SCRCODE)
swap("    if shot.startswith('img:'): im=img_fx(shot[4:],o,t)","    if shot.startswith('img:'):\n        im=img_fx(shot[4:],o,t)\n        if 'scr' in o: im=screen_into(shot[4:],o,t-t0,im)")

KEYS='''KEY={'десять','телефон','кроме','нулевых','осады','2016-м','176','2m','другие','линейка','фанаты','самую','interlude','2006',
     'пальцы','ноябре','онлайн','днём','вечером','персонажем','кармане','мобильную','ссылке','профиля'}
DISP={29:'2016-м',30:None,40:'2M.',41:None,64:'Interlude,',89:'А',90:'ещё',92:'так:',93:'днём',94:'фармишь',96:'телефона,',
      99:'компом,',102:'персонажем.',103:'Та',107:'нулевых —',110:'кармане.'}
'''
s=re.sub(r"KEY=\{.*?\}\nDISP=\{.*?\}\n",lambda m_:KEYS,s,count=1,flags=re.S)
assert "DISP={29:" in s
swap("HIDE=[]","HIDE=[(c(64)-0.03,c(70)-0.03)]   # split screen: captions would sit on the phone; labels carry it")

HER='''HERO=[
 (0.0, c(4)-0.04,'title',('10 ЛЕТ',None,None)),
 (w(33)-0.04, c(38)-0.06,'count',(176000000,'ЗА ПЕРВЫЙ МЕСЯЦ',1.0,'$','','Lineage 2 Revolution · Корея')),
 (w(85)-0.04, c(89)-0.06,'count',(2100,'ОНЛАЙН ЗА ПЕРВЫЕ 2 ЧАСА',0.8,'','+','по данным L2Meta')),
]
'''
i=s.index('HERO=['); j=s.index(']\n',i)+2; s=s[:i]+HER+s[j:]
# count: optional suffix + small source note
swap("                N,lab,dur,pre=pl; v=int(N*eout(p/dur)); v=v//10*10 if (v<N and N>=1000) else v",
     "                N,lab,dur,pre=pl[:4]; suf=pl[4] if len(pl)>4 else ''; v=int(N*eout(p/dur)); v=v//10*10 if (v<N and N>=1000) else v")
swap("                N,lab,dur=pl; pre=''; v=int(N*(1-eout(p/dur)))","                N,lab,dur=pl; pre=''; suf=''; v=int(N*(1-eout(p/dur)))")
swap("            L,_=text_layer(pre+fmt_sp(v),UNB(250,900),(255,255,255,255))","            L,_=text_layer(pre+fmt_sp(v)+(suf if v>=N else ''),UNB(250,900),(255,255,255,255))")
swap("""                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+140+30*(1-q2))))
        return""","""                b.alpha_composite(fade_in(L2,q2),(int(W/2-L2.width/2),int(H*0.40+140+30*(1-q2))))
            if len(pl)>5 and p>0.45:
                q3=eout((p-0.45)/0.2)*al; L3,_=text_layer(pl[5],OSW(50,500),CREAM+(255,),stroke=5,sfill=(10,8,6))
                b.alpha_composite(fade_in(L3,q3),(int(W/2-L3.width/2),int(H*0.40+250)))
        return""")
# the title (10 ЛЕТ) is a bit bigger and sits higher over the battle
swap("            L,_=text_layer(s,UNB(180,900),(255,255,255,255),stroke=0); L=gold_fill(L,t,phase=0.2)",
     "            L,_=text_layer(s,UNB(230,900),(255,255,255,255),stroke=0); L=gold_fill(L,t,phase=0.2)")

NEWG='''# ---------- l2m14 graphics ----------
def pill_show(b,t,t0,t1,s,cx,cy,col=(16,12,9),txt=GOLD2,sc=0.8):
    a=life(t,t0,t1,0.08)
    if a<=0: return
    p=t-t0; P=scaled(pill(s,col,txt),sc*lerp(0.6,1.0,back(p/0.25)))
    b.alpha_composite(fade_in(P,a),(int(cx-P.width/2),int(cy-P.height/2)))

def story_graphics(b,t):
    stamp_show(b,t,w(11)-0.04,c(14)-0.06,'НЕ ТО',330,col=RED,size=120,rot=-6)
    slap(b,note_img(('нулевые',),420,41,sizes=(88,)),540,330,t,w(14)-0.04,c(21)-0.12,rot=-3)
    pop_show(b,t,w(28)-0.04,c(33)-0.05,card_img('2016','Lineage 2 Revolution',(14,18,28),BLUE,tsize=96),540,330,float_=False)
    pop_show(b,t,w(38)-0.04,c(42)-0.05,card_img('2019','Lineage 2M',(14,18,28),BLUE,tsize=96),540,330,float_=False)
    coin_rain(b,t,w(42)-0.06,c(44)-0.02)
    stamp_show(b,t,w(51)-0.04,c(54)-0.06,'НЕ ТА ЛИНЕЙКА',560,col=RED,size=96,rot=-6)
    pop_show(b,t,w(58)-0.04,c(62)-0.05,card_img('L2META','неофициальный сервер',(26,18,10),GOLD2,tsize=84),540,250,float_=False)
    pop_show(b,t,w(62)-0.04,c(64)-0.05,card_img('ТА САМАЯ',None,(26,18,10),GOLD2,tsize=84),540,330,float_=False)
    # split: PC 2006 on top, phone (classic skill bars) below
    pill_show(b,t,w(64)-0.04,c(70)-0.05,'INTERLUDE',W/2,804,sc=0.9)
    pill_show(b,t,w(67)-0.04,c(70)-0.05,'ПК · 2006',260,SPLIT_TOP[0]+SPLIT_TOP[1]-70,col=(14,18,28),txt=BLUE,sc=0.62)
    pill_show(b,t,w(65)-0.04,c(70)-0.05,'ТЕЛЕФОН · 2026',W/2,SPLIT_PY+330,col=(14,18,28),txt=BLUE,sc=0.62)
    # HUD layouts
    for k_,(a_,b_,lab) in enumerate(((c(70),c(72),'КЛАССИКА'),(c(72),c(74),'ПОЛОСЫ'),(c(74),c(76),'КОЛЬЦО'),(c(76),c(77),'ДУГА'))):
        pill_show(b,t,a_+0.04,b_-0.04,lab,W/2,420,sc=0.72)
    slap(b,note_img(('ноябрь 2026',),560,47,sizes=(84,)),540,330,t,w(77)-0.04,c(82)-0.12,rot=2)
    pop_show(b,t,w(93)-0.04,c(97)-0.05,card_img('ДНЁМ','с телефона',(26,18,10),GOLD2,tsize=84),540,210,float_=False)
    pop_show(b,t,w(97)-0.04,c(100)-0.05,card_img('ВЕЧЕРОМ','за компом',(14,18,28),BLUE,tsize=84),540,210,float_=False)
    pop_show(b,t,w(100)-0.04,c(103)-0.05,card_img('ТОТ ЖЕ ПЕРСОНАЖ','Aurora x50 · ПК + телефон',(26,18,10),GOLD2,tsize=66),540,210,float_=False)

'''
i=s.index('def story_graphics(b,t):'); j=s.index('# ---------- end screen'); s=s[:i]+NEWG+s[j:]

COV='''@functools.lru_cache(None)
def cover_img():
    g=load('rec_crowd',90)
    b=blurbg(g,dark=0.55).convert('RGBA')
    b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,40)))
    put_phone(b,grade(g),W/2,1380,k=1.0,z=1.04)
    g2=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g2).rectangle((0,0,W,1080),fill=(0,0,0,170)); b.alpha_composite(g2.filter(ImageFilter.GaussianBlur(70)))
    b.alpha_composite(vignette())
    big_line(b,'ТА САМАЯ',230,132,(255,255,255))
    big_line(b,'LINEAGE 2',440,220,None,stroke=0,gold=True)
    big_line(b,'ТЕПЕРЬ',650,132,(255,255,255))
    big_line(b,'НА ТЕЛЕФОНЕ',830,150,(240,48,40),stroke=12)
    N=note_img(('Interlude, как в 2006',),820,61,sizes=(84,)); N=N.rotate(-2,resample=Image.BICUBIC,expand=True)
    b.alpha_composite(N,(int(W/2-N.width/2),int(1040-N.height/2)))
    return b.convert('RGB')
'''
i=s.index('@functools.lru_cache(None)\ndef cover_img():'); j=s.index('def frame_at'); s=s[:i]+COV+s[j:]
open(DST,'w').write(s); print('written',len(s.splitlines()),'lines')
