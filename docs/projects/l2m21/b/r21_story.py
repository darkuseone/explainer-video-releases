
# ===================== l2m21 story: «Halide & Glass» =====================
QUAD['metro']=((112,493),(591,460),(616,719),(152,766))            # the phone's lit display in metro.jpg (l2m14)
SCRSZ['metro']=(1000,540)
SKINZ['metro']=[((90,630),(200,630),(205,800),(90,800)),((535,585),(660,585),(660,700),(535,700))]   # thumbs over the glass

TB,TC,TD,TE,TF,TG,TH,TI=c(5),c(20),c(31),c(44),c(60),c(71),c(92),c(102)
AV21=22.03            # video time of shots/av21 frame 1 (HeyGen line = story 21.93..25.75, 0.35 s of silence before «А»)
WIPE=0.34             # desk -> glass wipe at TG

def clip(shot,src,rel,speed=1.0):
    i=int(math.floor((src+max(0.0,rel)*speed)*FPS+1e-6))+1; return load(shot,i)
def burn(t,t0,dur=0.22):
    """the imprint switches on like a cheap LCD: a few flickers"""
    u=t-t0
    if u<0: return 0.0
    if u>=dur: return 1.0
    seq=(0.0,0.6,0.15,0.9,0.4,1.0); return seq[min(len(seq)-1,int(u/dur*len(seq)))]
def land(t,t0,dur=0.34):
    """a print dropped onto the desk -> (scale, dy, drot, alpha, lift)"""
    u=(t-t0)/dur
    if u<0: return None
    p=eout(u); return (lerp(1.13,1.0,p),lerp(-80,0,p),lerp(4.0,0.0,p),min(1.0,u*3.5),lerp(1.0,0.0,p))
def typed(s,t,t0,cps=36): return s[:max(0,int((t-t0)*cps))]
@functools.lru_cache(maxsize=256)
def mlab(s,size=26,a=0.55,col=D.CAPC): return D.mono_label(s,size,col,a)
def hot_of(col): return D.STAMP_HOT if col==D.STAMP else (255,255,255)
WSTAMP=(236,240,246)
def put_stamp(b,s,h,x,y,a=1.0,col=D.STAMP,anchor='c',glow=1.0):
    if a<=0.005: return
    S=D.stamp_img(s,h,col=col,hot=hot_of(col),glow=glow); pad=int(h*0.7)
    x0={'l':x-pad,'c':x-S.width/2,'r':x-(S.width-2*pad)-pad}[anchor]
    b.alpha_composite(D.with_alpha(S,a),(int(x0),int(y-S.height/2)))
def stamp_w(s,h): return D.stamp_img(s,h).width-2*int(h*0.7)
@functools.lru_cache(None)
def ghost(s,h,a=0.07,col=D.STAMP):
    M=ImageOps.expand(D.seg_mask(s,h,ghost=True),int(h*0.7),0)
    L=Image.new('RGBA',M.size,col+(0,)); L.putalpha(M.point(lambda v:int(v*a))); return L

# ---------- prints ----------
@functools.lru_cache(maxsize=64)
def still_card(src,i,pw,ph,seed,fade=0.0,desat=0.0,z=1.0,cx=0.5,cy=0.5,toned=True):
    im=gimg(src[4:]) if src.startswith('img:') else load(src,i)
    return D.print_card(D.cover(im,pw,ph,z=z,cx=cx,cy=cy),pw,ph,seed=seed,fade=fade,desat=desat,toned=toned)
def live_card(im,pw,ph,seed,fade=0.0,desat=0.0,z=1.0,cx=0.5,cy=0.5,toned=True):
    return D.print_card(D.cover(im,pw,ph,z=z,cx=cx,cy=cy),pw,ph,seed=seed,fade=fade,desat=desat,toned=toned)
def card_stamp(card,pw,ph,s,a,h=None,col=D.STAMP,glow=1.0):
    if a<=0.005 or not s: return card
    sh=h or max(22,int(ph*0.075)); bd=max(14,int(round(pw*0.03))); pad=int(sh*0.7)
    S=D.stamp_img(s,sh,col=col,hot=hot_of(col),glow=glow); card=card.copy()
    card.alpha_composite(D.with_alpha(S,a),(int(bd+pw-S.width+pad-sh*0.55),int(bd+ph-S.height+pad-sh*0.5)))
    return card
def flashed(card,k):
    if k<=0.01: return card
    a=np.asarray(card).astype(np.float32); a[...,:3]=a[...,:3]+(255-a[...,:3])*k*0.55
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
def q2(x): return round(x*50)/50          # quantise tone parameters so the cached prints are reused

@functools.lru_cache(None)
def desk_a(): return D.desk((0.30,0.18))
@functools.lru_cache(None)
def desk_f(): return D.desk((0.50,0.34),1.2)
@functools.lru_cache(None)
def split_bg():
    """desk on top, black glass below (the ending + the cover)"""
    m=Image.linear_gradient('L').resize((W,H)).point(lambda v:0 if v<110 else min(255,(v-110)*3))
    return Image.composite(D.glass_bg(),D.desk((0.5,0.22)),m)

# ---------- A. hook: «Многие ждали этого 20 лет.» ----------
Y20=1080
@functools.lru_cache(None)
def let_img(): return D.text_img('ЛЕТ',D.MONOB(64),D.CAPC+(235,),shadow=0,pad=8,spacing=10)
def seg_A(b,t):
    if t>TB+0.32: return
    q=ease((t-TB)/0.3) if t>TB else 0.0
    s,dy,dr,al,lift=land(t,-0.06,0.30)
    card=live_card(clip('pc_castle',0.4,t,0.9),880,495,seed=1,z=1.06)
    card=card_stamp(card,880,495,"'06 12 13",burn(t,0.30))
    D.place(b,card,540,640+dy-150*q,rot=-2.2+dr,scale=s,alpha=al*(1-q),lift=lift)
    S=D.stamp_img('20',300); pad=210; sw=S.width-2*pad; T=let_img(); x=W/2-(sw+18+T.width)/2; a=1-q
    b.alpha_composite(D.with_alpha(ghost('20',300),a),(int(x-pad),int(Y20-S.height/2)))
    l=burn(t,w(3)-0.05)*a
    if l>0: b.alpha_composite(D.with_alpha(S,l),(int(x-pad),int(Y20-S.height/2)))
    l=burn(t,w(4)-0.05)*a
    if l>0: b.alpha_composite(D.with_alpha(T,l),(int(x+sw+10),int(Y20+160-T.height)))

# ---------- B. «В декабре 2006-го в Корее вышел Interlude — хроника Lineage 2, на которой выросло целое поколение.» ----------
B_FR1=(('castle',40),('epic_h',60),('pvp_h',60),('throne',30),('field',40),('walls',50),('town',90))
B_FR2=(('pvp_h',140),('epic_h',200),('castle',80),('field',120),('walls',100),('town',150),('epic_h',300))
def seg_B(b,t):
    if t<TB-0.01 or t>TC+0.32: return
    q=ease((t-TC)/0.3) if t>TC else 0.0
    e=eout((t-TB)/0.5); x=lerp(W+900,540,e)-q*800
    S=D.film_strip([load(s_,i) for s_,i in B_FR1],250,offset=95*(t-TB),first_no=12,width=1500,label='INTERLUDE  ·  2006')
    D.place(b,S,x,700,rot=-1.6,alpha=1-q,shadow=0.8)
    put_stamp(b,"'06 12 13",96,540,330,a=burn(t,w(6)-0.06)*(1-q))
    if t>=w(9)-0.06:
        L=mlab(typed('КОРЕЯ  ·  13.12.2006',t,w(9)-0.06),28,0.7); b.alpha_composite(D.with_alpha(L,1-q),(int(W/2-L.width/2),438))
    t2=w(16)-0.12
    if t>=t2:
        e2=eout((t-t2)/0.5); x2=lerp(-900,540,e2)+q*800
        S2=D.film_strip([load(s_,i) for s_,i in B_FR2],180,offset=260-75*(t-t2),first_no=31,width=1500,label='INTERLUDE  ·  2007')
        D.place(b,S2,x2,1088,rot=1.2,alpha=1-q,shadow=0.8)

# ---------- C. «Айфона тогда ещё не существовало — его покажут меньше чем через месяц.» ----------
CY1,CY2,CX0=1062,1142,96
def seg_C(b,t):
    if t<TC-0.01 or t>TD+0.32: return
    q=ease((t-TD)/0.3) if t>TD else 0.0; a=1-q
    s,dy,dr,al,lift=land(t,TC,0.34) or (1.13,-80,4.0,0.0,1.0)
    im=screen_comp(gimg('night'),'night',D.cover(clip('town',3.0,t-TC),800,600),bright=1.0,glare=0.07)
    card=live_card(im,540,720,seed=5,z=1.12,cx=0.62,cy=0.44)
    card=card_stamp(card,540,720,"'06 12 13",burn(t,TC+0.38))
    D.place(b,card,540,600+dy-140*q,rot=1.8+dr,scale=s,alpha=al*(1-q),lift=lift)
    r1=burn(t,TC+0.55)*a; r2=burn(t,w(26)-0.06)*a
    for y,dt,lab,r in ((CY1,"'06 12 13",'INTERLUDE',r1),(CY2,"'07 01 09",'ПЕРВЫЙ iPHONE',r2)):
        if r<=0: continue
        put_stamp(b,dt,44,CX0,y,a=r,anchor='l')
        L=mlab(lab,30,0.8); b.alpha_composite(D.with_alpha(L,r),(int(CX0+stamp_w(dt,44)+26),int(y-L.height/2)))
    tc=w(27)-0.06
    if t>=tc:
        k=min(1.0,(t-tc)/(w(30)+0.12-tc)); n=int(round(27*(1-(1-k)**2)))
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); xb=728; ca=D.CAPC+(int(110*a),)
        d.line((xb,CY1,xb,CY2),fill=ca,width=2); d.line((xb-16,CY1,xb,CY1),fill=ca,width=2); d.line((xb-16,CY2,xb,CY2),fill=ca,width=2)
        d.line((xb,(CY1+CY2)/2,xb+22,(CY1+CY2)/2),fill=ca,width=2); b.alpha_composite(L)
        put_stamp(b,str(n),118,950,(CY1+CY2)/2-6,a=a,anchor='r')
        if n>=27:
            M=mlab('ДНЕЙ',28,0.8); b.alpha_composite(D.with_alpha(M,a*burn(t,w(30)+0.12)),(int(950-M.width+8),int(CY2+48)))

# ---------- D/E/F. the pile of prints on the desk ----------
PILE=(dict(src='img:students',pw=470,ph=600,x=300,y=560,rot=-5.5,tl=w(31)-0.08,date='05:47',td=w(34)-0.06,cy=0.40,seed=7),
      dict(src='castle',pw=600,ph=338,x=720,y=835,rot=4.0,tl=w(35)-0.08,date="'07 03 17",td=w(35)+0.28,vid=1.0,seed=8),
      dict(src='pvp_h',pw=600,ph=338,x=410,y=1075,rot=-2.6,tl=w(38)-0.08,date="'07 06 02",td=w(38)+0.28,vid=3.0,seed=9,tape=True),
      dict(src='throne',pw=640,ph=360,x=560,y=905,rot=-1.4,tl=w(51)-0.08,date=None,td=0,vid=0.2,seed=10,frz=w(56)-0.05,late=True))
PC0=(540,820)
def pile_xf(t,late):
    """(scale, dy) of the pile: pushed back a little when the years pass (E) and under the live print (F)"""
    s,dy=1.0,0.0
    if t>=TE and not late: k=ease((t-TE-0.05)/1.0); s*=lerp(1,0.9,k); dy+=70*k
    if t>=TF: k=ease((t-TF)/0.35); s*=lerp(1,0.86,k); dy+=lerp(0,-40,k)
    return s,dy
def pile(b,t):
    qa=ease((t-w(45))/(w(50)+0.4-w(45)))
    for p in PILE:
        if t<p['tl']: continue
        s,dy,dr,al,lift=land(t,p['tl'],0.34)
        ps,pdy=pile_xf(t,p.get('late',False))
        if 'vid' in p:
            te=p.get('frz',TE); i=int(math.floor((p['vid']+max(0,min(t,te)-p['tl']))*FPS+1e-6))+1
        else: i=1
        if p.get('late'):
            fade=0.55*ease((t-w(58))/(w(59)+0.5-w(58))); desat=ease((t-w(56))/(w(57)+0.25-w(56)))
        else: fade=0.32*qa; desat=0.65*qa
        if p.get('late') and t>=w(58)-0.1:      # the last photo: the client's disconnect message burned into it
            ph_=D.cover(load(p['src'],i),p['pw'],p['ph']).convert('RGBA')
            ph_.alpha_composite(Image.new('RGBA',ph_.size,(0,0,0,int(110*min(1,(t-w(58)+0.1)/0.2)))))
            L=mlab(typed('СВЯЗЬ С СЕРВЕРОМ ПРЕРВАНА',t,w(58)-0.1,30),24,0.9,(236,232,222))
            ph_.alpha_composite(L,(int(p['pw']/2-L.width/2),int(p['ph']/2-L.height/2)))
            card=D.print_card(ph_.convert('RGB'),p['pw'],p['ph'],seed=p['seed'],fade=fade,desat=desat)
        elif t<min(TE,p.get('frz',TE)) and 'vid' in p:
            card=live_card(load(p['src'],i),p['pw'],p['ph'],p['seed'],fade=fade,desat=desat)
        else:
            card=still_card(p['src'],i,p['pw'],p['ph'],p['seed'],q2(fade),q2(desat),1.0,0.5,p.get('cy',0.5))
        if p['date']: card=card_stamp(card,p['pw'],p['ph'],p['date'],burn(t,p['td'])*(1-0.5*qa if not p.get('late') else 1))
        x=PC0[0]+(p['x']-PC0[0])*ps; y=PC0[1]+(p['y']-PC0[1])*ps+pdy+dy
        aF=1.0 if t<TF else lerp(1.0,0.36,ease((t-TF)/0.3))
        D.place(b,card,x,y,rot=p['rot']+dr,scale=s*ps,alpha=al*aF,lift=lift)
        if p.get('tape'):
            D.place(b,tape_img(3),x-40*ps,y-(p['ph']/2+20)*ps*s+dy*0,rot=-5,scale=ps,alpha=al*aF,shadow=0.2)
@functools.lru_cache(None)
def tape_img(seed): return D.tape(170,50,seed=seed)

def seg_E(b,t):
    """years go by; the servers are gone; the lamp dims"""
    t0=w(45)-0.06; t1=w(50)+0.3
    if t0<=t<w(51)+0.15:
        k=ease((t-t0)/(t1-t0)); yr=2007+int(round(18*k)); a=1-ease((t-(w(51)-0.1))/0.25)
        put_stamp(b,str(yr),110,540,250,a=burn(t,t0)*a)
    dim=0.52*ease((t-w(57))/(w(59)+0.3-w(57)))
    if dim>0: b.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(255*dim))))

def seg_F(b,t):
    """«А теперь представь…» — the lamp is on again, the live print (Markus, HeyGen line) lands on the pile"""
    ld=land(t,TF+0.02,0.36)
    if not ld: return
    s,dy,dr,al,lift=ld
    i=max(1,min(META.get('av21c',95),int(math.floor((t-AV21)*FPS+1e-6))+1))
    im=load('av21c',i)                      # v2: take A as is, partly stabilised, 900x1125 crop (b/prep_av21.py)
    card=live_card(im,560,700,seed=4,toned=False)
    card=card_stamp(card,560,700,"'26 12 19",burn(t,TF+0.45))
    wob=0.35*math.sin((t-TF)*1.3)
    D.place(b,card,540,800+dy,rot=2.0+dr+wob,scale=s,alpha=al,lift=lift+0.15)
    D.place(b,tape_img(5),540-10,800+dy-372*s,rot=-4+wob,alpha=al,shadow=0.25)

def desk_frame(t):
    b=(desk_f() if t>=TF else desk_a()).copy()
    seg_A(b,t); seg_B(b,t); seg_C(b,t)
    if t>=TD-0.1: pile(b,t)
    if TE<=t<TF: seg_E(b,t)
    if t>=TF: seg_F(b,t)
    return b

# ---------- G. glass: «Не ремейк и не другая игра… Та же карта, тот же Гиран, те же классы — только под пальцы.» ----------
G_PC=((TG,'town',2.0),(c(80),'field',1.0),(c(86),'pvp_h',2.0),(c(89),'epic_h',4.0))
G_PH=((TG,'r_crowd',1.0),(c(80),'r_map',10.6),(c(83),'r_square',9.0),(c(86),'r_lay',7.4),(c(89),'r_classic',2.6))
G_TAPS=((w(90)-0.02,(0.905,0.79)),(w(91)+0.1,(0.83,0.62)))
GPY,GK=905,0.86
STRIKE=(('РЕМЕЙК',330,w(72)-0.06,w(72)+0.3),('ДРУГАЯ ИГРА',740,w(75)-0.06,w(76)+0.12))
def timeline(b,t,y,t0):
    L=mlab('2006',26,0.5); R_=mlab('2026',26,0.9); x0=72+L.width+18; x1=W-72-R_.width-18
    b.alpha_composite(L,(72,int(y-L.height/2))); b.alpha_composite(R_,(W-72-R_.width,int(y-R_.height/2)))
    Ly=Image.new('RGBA',(W,60),(0,0,0,0)); d=ImageDraw.Draw(Ly)
    d.line((x0,30,x1,30),fill=D.CAPC+(80,),width=2)
    for k in range(11): xx=x0+k*(x1-x0)/10; d.line((xx,22,xx,38),fill=D.CAPC+(110,),width=2)
    p=eout((t-t0)/0.8); xd=lerp(x0,x1,p); d.line((x0,30,xd,30),fill=D.CAPC+(200,),width=2)
    d.ellipse((xd-7,23,xd+7,37),fill=(255,255,255,240))
    b.alpha_composite(Ly,(0,int(y-30)))
def seg_G(b,t):
    timeline(b,t,212,TG+0.05)
    k=max(i for i,e in enumerate(G_PC) if e[0]<=t+1e-9); t0,sh,src=G_PC[k]
    card=live_card(clip(sh,src,t-t0),600,338,seed=11,z=1.04)
    card=card_stamp(card,600,338,"'06",1.0,h=34)
    if k>0: card=flashed(card,1-(t-t0)/0.12)
    ld=land(t,TG+0.1,0.36)
    if ld:
        s,dy,dr,al,lift=ld; D.place(b,card,540,462+dy,rot=-3+dr,scale=s,alpha=al,lift=lift)
    k=max(i for i,e in enumerate(G_PH) if e[0]<=t+1e-9); t0,sh,src=G_PH[k]
    g=clip(sh,src,t-t0)
    for tp in G_TAPS: g=tap_fx(g,tp,t)
    if k>0 and t-t0<0.1: g=Image.blend(g.convert('RGB'),Image.new('RGB',g.size,(255,255,255)),0.35*(1-(t-t0)/0.1))
    py=lerp(1500,GPY,eout((t-TG)/0.42))
    x0,y0,sw,sh_=put_phone(b,g,540,py,k=GK)
    put_stamp(b,"'26 12 19",36,x0+sw-60,y0+sh_+52,a=burn(t,TG+0.5),col=WSTAMP,anchor='r',glow=0.6)
    for s_,x,ta,ts in STRIKE:
        if t<ta or t>c(80)+0.2: continue
        a=burn(t,ta,0.16)*(1-ease((t-c(80))/0.2)); L=mlab(s_,34,0.85); xl=x-L.width/2; yl=1228
        b.alpha_composite(D.with_alpha(L,a),(int(xl),int(yl-L.height/2)))
        if t>=ts:
            p=eout((t-ts)/0.18); Ly=Image.new('RGBA',(W,24),(0,0,0,0))
            ImageDraw.Draw(Ly).line((xl+4,12,lerp(xl+4,xl+L.width-4,p),12),fill=D.STAMP+(int(255*a),),width=5)
            b.alpha_composite(Ly,(0,yl-12))
    if t>=c(80)+0.25:
        L=mlab(typed('ЗАПИСЬ С ТЕЛЕФОНА  ·  L2META, НЕОФИЦИАЛЬНЫЙ СЕРВЕР',t,c(80)+0.25,60),22,0.5)
        b.alpha_composite(L,(int(W/2-L.width/2),1214))
def glass_G(t):
    b=D.glass_bg().copy(); seg_G(b,t); return b

# ---------- H. metro: «Пять минут в метро — и ты снова на площади Гирана.» ----------
@functools.lru_cache(None)
def h_shade():
    a=np.zeros((H,W),np.float32); yy=np.arange(H)[:,None]
    a=np.maximum(np.clip(1-yy/430,0,1)**1.6*165,np.clip((yy-1180)/740,0,1)**1.3*185)
    L=Image.new('RGBA',(W,H),(4,5,7,255)); L.putalpha(Image.fromarray(np.broadcast_to(a,(H,W)).astype(np.uint8))); return L
def frame_H(t):
    f=clip('r_square',8.0,t-TH); asp=SCRSZ['metro'][0]/SCRSZ['metro'][1]*1.05; cw=min(f.width,int(f.height*asp))
    im=screen_comp(gimg('metro'),'metro',f.crop(((f.width-cw)//2,0,(f.width+cw)//2,f.height)),bright=1.02,glare=0.07)
    z=lerp(1.0,1.16,ease((t-TH)/(TI-TH+0.2)))
    b=D.cover(im,W,H,z=z,cx=0.66,cy=0.42).convert('RGBA'); b.alpha_composite(h_shade())
    t0=w(92)-0.06
    if t>=t0:
        sec=300-int(t-t0); put_stamp(b,f'{sec//60:02d}:{sec%60:02d}',64,540,300,a=burn(t,t0),col=WSTAMP,glow=0.7)
    return b

# ---------- I. «Двадцать лет ждали. Дождались.» ----------
def frame_I(t):
    b=split_bg().copy()
    s,dy,dr,al,lift=land(t,TI,0.34) or (1.13,-80,4.0,0.0,1.0)
    card=live_card(clip('pc_castle',1.2,t-TI,0.8),740,416,seed=1,z=1.06)
    pulse=1.0+0.7*math.exp(-max(0,t-(w(105)-0.04))*5) if t>=w(105)-0.04 else 1.0
    card=card_stamp(card,740,416,"'06 12 13",1.0,glow=pulse)
    D.place(b,card,520,520+dy,rot=-3+dr,scale=s,alpha=al,lift=lift)
    py=lerp(1500,1010,eout((t-TI-0.06)/0.4))
    x0,y0,sw,sh_=put_phone(b,clip('rec_snow',1.0,t-TI),560,py,k=0.8)
    put_stamp(b,"'26 12 19",36,x0+sw-50,y0+sh_+52,a=burn(t,TI+0.3),col=WSTAMP,anchor='r',glow=0.6*pulse)
    return b

# ---------- top labels (the measuring voice) ----------
TOPL=((0.0,'АРХИВ  ·  ДЕКАБРЬ 2006'),(TB,'КОРЕЯ  ·  INTERLUDE'),(TC,'2006  →  2007'),(TD,'КЛУБ  ·  ОСАДА  ·  КЛАН'),
      (TE,'ПОТОМ'),(TF,'СЕЙЧАС  ·  2026'),(TG,'ТОГДА  /  СЕЙЧАС'),(TH,'МЕТРО'),(TI,'2006  →  2026'))
def top_labels(b,t):
    k=max(i for i,(t0,_) in enumerate(TOPL) if t0<=t+1e-9); t0,s=TOPL[k]
    s_=typed(s,t,t0+0.04,44)
    if s_: L=mlab(s_,26,0.55); b.alpha_composite(L,(56,150))
    R_=mlab(f'{k+1:02d}/{len(TOPL):02d}',26,0.55); b.alpha_composite(R_,(W-56-R_.width,150))

def story_frame(t):
    if t<TG: b=desk_frame(t)
    elif t<TG+WIPE:
        a=desk_frame(t); g=glass_G(t); e=int(H*(1-eout((t-TG)/WIPE)))
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle((0,e,W,H),fill=255); m=m.filter(ImageFilter.GaussianBlur(6))
        b=Image.composite(g,a,m)
        if 0<e<H:
            Ly=Image.new('RGBA',(W,40),(0,0,0,0)); d=ImageDraw.Draw(Ly); d.line((0,20,W,20),fill=(255,255,255,150),width=2)
            b.alpha_composite(Ly.filter(ImageFilter.GaussianBlur(3)),(0,e-20)); b.alpha_composite(Ly,(0,e-20))
    elif t<TH: b=glass_G(t)
    elif t<TH+0.2: b=Image.blend(glass_G(t),frame_H(t),ease((t-TH)/0.2))
    elif t<TI: b=frame_H(t)
    elif t<TI+0.2: b=Image.blend(frame_H(t),frame_I(t),ease((t-TI)/0.2))
    else: b=frame_I(t)
    top_labels(b,t)
    return b

# ---------- captions: Lora Bold, cream, key words in the imprint orange, sentence case ----------
CAPS=88
KEY={'2006-го','interlude','поколение','айфона','клубы','осады','клан','выросли','нет','представь','кармане','карта','гиран','классы',
     'пальцы','метро','гирана','дождались'}
DISP={3:None,4:None,7:'2006-го',11:'Interlude —',12:'хроника',13:'Lineage 2,',14:None,16:'которой',22:'ещё',24:'существовало —',
      27:'меньше',34:'утра.',35:'Осады',37:'выходным.',38:'Клан,',62:'представь:',65:'Interlude —',70:'кармане.',71:'Не',74:'не',
      85:'Гиран,',88:'классы —',95:'метро —',101:'Гирана.',104:'ждали.',105:'Дождались.'}
def ckey(s): return s.lower().strip('.,:;!?—– «»') in KEY
def build_groups():
    f=D.LORA(CAPS); words=[]
    for k,(w0,w1,s0,_) in enumerate(WD):
        s=DISP.get(k,s0)
        if s is None: continue
        words.append((w0+OFF,w1+OFF,s))
    G=[];cur=[]
    for i,(a,b_,s) in enumerate(words):
        cur.append((a,b_,s)); nxt=words[i+1] if i+1<len(words) else None
        txt=' '.join(x[2] for x in cur)
        brk=nxt is None or s[-1] in '.,:;!?—' or len(cur)>=3 or f.getlength(txt+' '+nxt[2])>930 or nxt[0]-b_>0.3
        if brk: G.append(cur); cur=[]
    out=[]
    for j,g in enumerate(G):
        t0=g[0][0]-0.03; t1=(G[j+1][0][0]-0.03) if j+1<len(G) else g[-1][1]+0.4
        t1=min(t1,g[-1][1]+0.5,AV0); out.append((t0,t1,g))
    return out
GROUPS=build_groups()
@functools.lru_cache(maxsize=512)
def cap_img(s,key):
    f=D.LORA(CAPS); pad=26; ref=f.getbbox('ЁЙДрукgy')
    L=Image.new('RGBA',(int(f.getlength(s))+2*pad,ref[3]-ref[1]+2*pad),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((pad,pad-ref[1]),s,font=f,fill=(D.STAMP if key else D.CAPC)+(255,))
    Sh=L.getchannel('A').filter(ImageFilter.GaussianBlur(9)); O=Image.new('RGBA',L.size,(0,0,0,0))
    O.putalpha(Sh.point(lambda v:int(v*0.85))); out=Image.new('RGBA',L.size,(0,0,0,0)); out.alpha_composite(O,(0,4)); out.alpha_composite(L)
    return out
def draw_captions(b,t):
    for t0,t1,g in GROUPS:
        if not (t0<=t<t1): continue
        f=D.LORA(CAPS); sp=f.getlength(' '); tw=sum(f.getlength(s) for _,_,s in g)+sp*(len(g)-1)
        sc=min(1.0,980/tw); x=W/2-tw*sc/2; out=ease((t-(t1-0.08))/0.08) if t>t1-0.08 else 0.0
        for a,_,s in g:
            wd=f.getlength(s)*sc
            if t>=a-0.03:
                age=t-(a-0.03); p=eout(age/0.16); L=cap_img(s,ckey(s))
                if sc<0.999: L=scaled(L,sc)
                al=min(1.0,age/0.09)*(1-out)
                b.alpha_composite(D.with_alpha(L,al),(int(x-26*sc),int(CAPY-L.height/2+lerp(16,0,p))))
            x+=wd+sp*sc
        return

# ---------- frame ----------
@functools.lru_cache(None)
def vignette():
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W*0.78))**2+((yy-H/2)/(H*0.74))**2)
    v=(np.clip((d-0.55)/0.6,0,1)**1.5*140).astype(np.uint8); L=Image.new('RGBA',(W,H),(4,3,3,255)); L.putalpha(Image.fromarray(v)); return L
@functools.lru_cache(None)
def last_story():
    b=story_frame(AV0-0.01); b.alpha_composite(vignette()); return b
def frame(t):
    if t<AV0:
        b=story_frame(t); b.alpha_composite(vignette()); draw_captions(b,t)
        rgb=D.grain(b,int(round(t*FPS)),amt=4.0).convert('RGB')
    else:
        b=end_frame(t)
        if b is None: b=drop_frame(t,last_story() if t<AV0+DROP+0.02 else None)
        b.alpha_composite(vignette()); rgb=b.convert('RGB')
    if t>TOT-0.25: rgb=Image.blend(rgb,Image.new('RGB',(W,H),(0,0,0)),ease((t-(TOT-0.25))/0.25))
    return rgb

# ---------- cover (first frames) ----------
COVER=3
NF=COVER+int(round(TOT*FPS))
@functools.lru_cache(None)
def cover_img():
    b=split_bg().copy()
    ph=D.cover(load('pc_castle',45),820,461,z=1.08)
    D.place(b,D.print_card(ph,820,461,date="'06",seed=1,stamp_h=46),500,815,rot=-3.2)
    x0,y0,sw,sh=put_phone(b,load('r_snow',60),585,1300,k=0.86)
    T1=D.text_img('ТОТ САМЫЙ',D.LORA(96),D.CAPC+(255,),spacing=6); b.alpha_composite(T1,(int(W/2-T1.width/2),int(265-T1.height/2)))
    T2=D.text_img('INTERLUDE',D.LORA(150),D.STAMP+(255,),spacing=4); b.alpha_composite(T2,(int(W/2-T2.width/2),int(405-T2.height/2)))
    T3=D.text_img('теперь на телефоне',D.LORAI(92),D.WHITE+(255,)); b.alpha_composite(T3,(int(W/2-T3.width/2),int(1625-T3.height/2)))
    L=D.mono_label('2006  →  2026',30,a=0.7); b.alpha_composite(L,(int(W/2-L.width/2),1700))
    b.alpha_composite(vignette())
    return D.grain(b,4,amt=3.0).convert('RGB')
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
