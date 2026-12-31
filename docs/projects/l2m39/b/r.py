# l2m39 «Шапка за два миллиарда» — one locked frame of Giran (../../../diorama), twenty years walk around a sitting dwarf. No generated pictures.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path[:0]=[os.path.abspath(B+p) for p in ('../../l2m33/b','../../../diorama','../../../watermark','../../../banner','../../../pc3d')]
from kit5 import *
from kit4 import _plate
import kit,wm,banner,dio
from desk import Desk
KEY={'двадцать','лет','шапку','миллиарда','никто','шестой','шесть','линейку','моба','шапка','кожаная','копейки','продай','дорого','большую','цифру','аден','гиране','дорогая','рынке','нолики','сидит','дождь','снег','разошлись','закрыли','новый','место','метро','телефона','продано','кто','брат','моя','копил','первая','вещь'}
ez=ease; cl=lambda x:min(1.0,max(0.0,x)); PR='2 147 483 647'; CAP='Кожаная шапка'
# ---------- things drawn over the square ----------
@functools.lru_cache(maxsize=40)
def capic(s,fr_=1):
    a=Image.open(os.path.abspath(B+'../../../diorama/cap.png')).convert('RGB'); k=a.width/60; a=a.crop((int(5*k),int(4*k),int(56*k),int(55*k))).resize((s,s),Image.LANCZOS); m=Image.new('L',(s*2,s*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,2*s-1,2*s-1),radius=s//5,fill=255); m=m.resize((s,s),Image.LANCZOS); p=max(4,s//26) if fr_ else 0
    P=Image.new('RGBA',(s+2*p,s+2*p),(0,0,0,0)); ImageDraw.Draw(P).rounded_rectangle((0,0,s+2*p-1,s+2*p-1),radius=s//10+p,fill=AMB+(255,)) if p else None; P.paste(a.convert('RGBA'),(p,p),m); return P
@functools.lru_cache(maxsize=40)
def board(price=PR,old=0,sold=0):
    """the sign of his private store"""
    w_,h=640,214; P=Image.new('RGBA',(w_+40,h+70),(0,0,0,0)); d=ImageDraw.Draw(P); sh=Image.new('L',P.size,0); ImageDraw.Draw(sh).rounded_rectangle((20,24,20+w_,24+h),radius=18,fill=170); P.putalpha(sh.filter(ImageFilter.GaussianBlur(11))); c=lambda v:tuple(int(x*(1-0.35*old)+88*0.35*old) for x in v)+(255,)
    d=ImageDraw.Draw(P); d.polygon([(20+w_//2-20,20+h-6),(20+w_//2+20,20+h-6),(20+w_//2,20+h+26)],fill=c((214,110,40))); d.rounded_rectangle((20,14,20+w_,14+h),radius=18,fill=c((22,14,10)),outline=c((255,138,46)),width=5); d.text((190,50),'Частная лавка · Продажа',font=ui(24),fill=c((214,176,136)),anchor='lm'); d.text((190,98),CAP,font=ui(42),fill=c((255,250,242)),anchor='lm')
    f=ui(50); 
    while f.getlength(price)>330: f=ui(f.size-1)
    d.text((190,168),price,font=f,fill=c((255,150,64)),anchor='lm'); d.text((204+f.getlength(price),174),'аден',font=ui(27),fill=c((214,176,136)),anchor='lm'); q=capic(138); P.alpha_composite(q,(34,14+(h-q.height)//2))
    if old: 
        for x,y,r,a0,a1 in ((20+w_-6,20,96,90,180),):
            for i in range(5): an=math.radians(lerp(a0,a1,i/4)); d.line((x,y,x+r*math.cos(an),y+r*math.sin(an)),fill=(226,222,214,120),width=2)
            for q_ in (0.35,0.6,0.85): d.arc((x-r*q_,y-r*q_,x+r*q_,y+r*q_),a0,a1,fill=(226,222,214,120),width=2)
    if sold: S=Image.new('RGBA',P.size,(0,0,0,0)); e_=ImageDraw.Draw(S); f=D.LORA(112); e_.rounded_rectangle((60,60,620,206),radius=14,fill=(198,44,24,235),outline=(255,226,206,255),width=7); e_.text((340,128),'ПРОДАНО',font=f if f.getlength('ПРОДАНО')<520 else D.LORA(100),fill=(255,246,234,255),anchor='mm'); P.alpha_composite(S.rotate(-5,resample=Image.BICUBIC,center=(340,130)))
    return P
@functools.lru_cache(maxsize=80)
def say(s,sz=40,hot=0):
    f=ui(sz); w_=int(f.getlength(s))+56; h=int(sz*1.9); P=Image.new('RGBA',(w_,h+22),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,w_-2,h-1),radius=h//3,fill=(255,248,236,246) if not hot else (255,138,46,250)); d.polygon([(w_//2-14,h-3),(w_//2+14,h-3),(w_//2,h+20)],fill=(255,248,236,246) if not hot else (255,138,46,250)); d.text((w_/2,h/2),s,font=f,fill=(28,18,12,255),anchor='mm'); return P
@functools.lru_cache(maxsize=40)
def yearimg(s): return D.text_img(s,D.LORA(210),(255,246,230,255),shadow=1.0,pad=60,spacing=4)
@functools.lru_cache(maxsize=20)
def tag(s,hot=0): f=ui(24); w_=int(f.getlength(s))+30; P=Image.new('RGBA',(w_,44),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((0,0,w_-1,43),radius=9,fill=(16,12,10,225),outline=(150,112,74,255),width=2); d.text((w_/2,22),s,font=f,fill=(236,224,206,255),anchor='mm'); return P
def pop(b,P,x,y,t,t0,a=1.0,t1=None):
    if t<t0 or (t1 and t>t1+0.15): return
    s=lerp(0.55,1.0,back((t-t0)/0.24)); q=min(1,(t-t0)/0.08)*(1-cl((t-t1)/0.15) if t1 else 1)*a; L=R.scaled(P,s) if abs(s-1)>0.004 else P; put(b,L,x,y,q)
# ---------- the locked camera: only pushes, always from the same spot ----------
CAPB=np.exp(-(((np.arange(H)-1402)/125.0)**2)**1.5).astype(np.float32)[:,None,None]*(0.55+0.45*np.exp(-(((np.arange(W)-540)/430.0)**2)**1.5)).astype(np.float32)[None,:,None]
def scene(t,t0,t1,p=(1.0,0.5,0.5),q=(1.03,0.5,0.5),shake=0.0,grey=0.0,k=1.0,**st):
    f=dio.frame(t=t,**st)*k; u=ez((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(i,j,u) for i,j in zip(p,q)]; X=min(max(x*W,W/2/z),W-W/2/z); Y=min(max(y*H,H/2/z),H-H/2/z); M=np.array([[z,0,W/2-z*X+shake*math.sin(t*71)],[0,z,H/2-z*Y+shake*math.cos(t*83)]],np.float32)
    if z>1.001 or shake: f=np.maximum(0,cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC if z>1.05 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
    f=f*(1-0.52*CAPB)
    if grey>0: l=f.mean(2,keepdims=True); f=f*(1-grey)+l*grey
    return f,M
def XY(M,x,y): p=M@np.array([x,y,1.0]); return float(p[0]),float(p[1])
SGN=(322,585)
def sgn(b,M,P=None,a=1.0,t=0,dy=0,rot=0.0,sc=1.0):
    P=P or board(); z=M[0,0]*sc; P=P if abs(z-1)<0.004 else P.resize((int(P.width*z),int(P.height*z)),Image.LANCZOS)
    if rot: P=P.rotate(rot,resample=Image.BICUBIC,expand=True)
    x,y=XY(M,*SGN); x=max(x,P.width/2-4); put(b,P,x,y+dy+3*math.sin(t*1.9),a)
def yr(b,s,y=360,a=1.0): put(b,yearimg(s),540,y,a)
def years(q,a=2006,b_=2026): return int(round(lerp(a,b_,cl(q))))
def crowd(t,n,sd,v_=9.0,lo=1040,hi=1340,front=0.0):
    """people of the square; the same generator for a calm evening and for a time-lapse"""
    r=np.random.RandomState(sd); o=[]
    for i in range(n):
        nm=('red','girl','dw','girl','red')[r.randint(5)]; di=r.choice((-1,1)); y=r.uniform(lo,hi); fr_=r.rand()<front; k0=r.randint(9); u0=r.rand(); m=r.uniform(.7,1.4); x0=r.uniform(640,1010)
        if v_>14: y=1840 if fr_ else y; v0=v_*m*(2.6 if fr_ else 1); L=W+900; x=((u0*L+t*FPS*v0)%L)-450; o.append((nm,x if di>0 else W-x,y,1,k0,1.0,v0*0.9))
        else:                                                                          # calm walkers go along the depth: seen from behind they leave, seen from the front they come
            u=(u0+t*0.075*m)%1.0; y=lerp(hi,925,u) if nm!='red' else lerp(925,hi,u); o.append((nm,x0+(x0-540)*0.35*(y-925)/500,y,1,k0,min(1,u/0.06,(1-u)/0.06),0))
    return o
# ---------- windows ----------
@functools.lru_cache(maxsize=80)
def dlg(s,red,cur):
    P,d=win(960,560,'Продажа предмета'); q=capic(190); P.alpha_composite(q,(48,118)); d.text((290,160),CAP,font=ui(58),fill=(255,250,242,255),anchor='lm'); d.text((290,236),'Количество: 1',font=ui(36),fill=(196,170,140,255),anchor='lm'); d.text((48,372),'Цена, аден:',font=ui(36),fill=(196,170,140,255),anchor='lm')
    d.rounded_rectangle((48,404,912,520),radius=14,fill=(4,4,5,255),outline=(230,60,40,255) if red else AMB+(255,),width=5); f=ui(78)
    while f.getlength(s)>800: f=ui(f.size-1)
    d.text((76,462),s+('|' if cur else ''),font=f,fill=(255,110,84,255) if red else (255,160,78,255),anchor='lm'); return P
@functools.lru_cache(maxsize=4)
def lost(): P,d=win(880,330,'Lineage II'); d.text((440,150),'Соединение с сервером потеряно',font=ui(41),fill=(255,250,242,255),anchor='mm'); button(d,(300,214,580,296),'ОК'); return P
@functools.lru_cache(maxsize=4)
def itemw(k):
    P,d=win(900,520 if k else 350,'Предмет'); P.alpha_composite(capic(200),(46,118)); d.text((292,160),CAP,font=ui(58),fill=(255,250,242,255),anchor='lm'); d.text((292,236),'Шлем · обычный',font=ui(36),fill=(196,170,140,255),anchor='lm')
    if k: d.line((46,352,854,352),fill=(96,74,54,255),width=3); d.text((46,432),'Цена:',font=ui(48),fill=(196,170,140,255),anchor='lm'); d.text((854,432),'копейки',font=ui(74),fill=(255,150,64,255),anchor='rm')
    return P
@functools.lru_cache(maxsize=200)
def sold(n):
    P=Image.new('RGBA',(980,300),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((2,2,977,297),radius=34,fill=(24,15,10,246),outline=AMB+(255,),width=6); P.alpha_composite(capic(196),(40,44)); d.text((278,84),'ПРОДАНО',font=D.LORA(84),fill=(255,250,242,255),anchor='lm'); d.text((278,158),CAP,font=ui(36),fill=(206,180,150,255),anchor='lm')
    s='+'+f'{n:,}'.replace(',',' ') if n else ''; f=ui(62)
    while f.getlength(s)>670: f=ui(f.size-1)
    d.text((278,232),s,font=f,fill=(255,150,64,255),anchor='lm'); return P
@functools.lru_cache(maxsize=80)
def comm(s,cur):
    P=Image.new('RGBA',(980,200),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,978,198),radius=40,fill=(250,244,234,248)); d.text((44,58),'Комментарий',font=ui(30),fill=(150,96,54,255),anchor='lm'); d.text((44,132),s+('|' if cur else ''),font=ui(46),fill=(28,18,12,255),anchor='lm'); return P
# ---------- others ----------
@functools.lru_cache(None)
def desk_(n): return Desk(os.path.abspath(B+'../../../pc3d')+'/'+n,blur=0.4)
def pc(t,t0,t1,g_,p,q,**kw):
    u=ez((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(i,j,u) for i,j in zip(p,q)]; X=min(max(x*W,W/2/z),W-W/2/z); Y=min(max(y*H,H/2/z),H-H/2/z); return desk_('wide')(g_,M=np.array([[z,0,W/2-z*X],[0,z,H/2-z*Y]],np.float32),**kw)
def land(n,t,a=1): f=np.asarray(seq(n,t,a)); h,w_=f.shape[:2]; hh=w_*3//4; y=int((h-hh)*0.62); return cv2.resize(f[y:y+hh],(1200,900),interpolation=cv2.INTER_AREA)
_ty=np.mgrid[0:H,0:W].astype(np.float32)
def metro(f,t):
    """a night train: the lamps of the tunnel run over the table and the phone"""
    o=0
    for i,(per,wd,k) in enumerate(((0.62,0.16,0.85),(0.62,0.05,0.5))): u=((t+i*0.11)%per)/per; x=lerp(-700,W+700,u); o=o+k*np.exp(-((_ty[1]-x+0.35*(_ty[0]-900))/(W*wd))**2)
    return f*(0.62+1.15*o[...,None]*np.array((1.0,0.86,0.66),np.float32))+0.010*o[...,None]*np.array((1.0,0.8,0.55),np.float32)
def shook(f,t,q,a=16):                                                                # like kit5.shook, but the edge is replicated instead of wrapped round
    d=t-q; return cv2.warpAffine(f,np.float32([[1,0,int(a*math.exp(-d*5)*math.cos(t*83))],[0,1,int(a*math.exp(-d*5)*math.sin(t*70))]]),(f.shape[1],f.shape[0]),borderMode=cv2.BORDER_REPLICATE) if 0<=d<1 else f
def jolt(b,t): q=3.2*math.sin(t*19)*(0.5+0.5*math.sin(t*2.3)); return Image.fromarray(np.roll(np.asarray(b),(int(round(q)),int(round(1.6*math.sin(t*13)))),(0,1)))
def sc():
    L=1400; T=c; lap=lambda t,a,b_: cl((t-a)/(b_-a))
    def a0(t):                                                 # hook: twenty years in two seconds and a half
        q=lap(t,w(2)-0.1,w(6)+0.25); f,M=scene(t,0,T(7),(1.04,0.42,0.5),(1.0,0.42,0.5),ph=0.36+3.0*q*(1 if q<1 else 1),snow=max(0,math.sin(q*math.pi*3-0.6))**1.5*0.95 if 0<q<1 else 0,sell=1-0.0*q,age=0.75*q,lapse=1.0 if 0<q<1 else 0.05,walk=crowd(t,9 if 0<q<1 else 5,4,34 if 0<q<1 else 6,front=0.2 if 0<q<1 else 0)); b=to_img(f); sgn(b,M,board(old=int(q>0.5)),t=t); yr(b,str(years(q)),330); return b
    def a1(t): f,M=scene(t,T(7),T(10),(1.42,0.27,0.40),(1.56,0.29,0.38),ph=0.40,age=0.5,walk=crowd(t,4,9,6)); b=to_img(f); q=math.exp(-abs(t-w(9)-0.05)*5) if t>w(9)-0.05 else 0; sgn(b,M,t=t,sc=1.0+0.06*q); return b
    def a2(t): x=800 if t<w(16)+0.1 else lerp(800,1750,ez((t-w(16)-0.1)/0.6)); yy=lerp(1090,1500,eout((t-T(10)+0.25)/1.1)); f,M=scene(t,T(10),T(18),(1.0,0.5,0.5),(1.05,0.45,0.48),ph=0.60+0.02*(t-T(10)),walk=crowd(t,3,12,5)+[('red',x,yy,1,0 if yy>1490 else int(t*2),1.0,30 if t>w(16)+0.15 else 0)]); b=to_img(f); sgn(b,M,t=t); pop(b,say('СКОЛЬКО?!',46),*XY(M,858,650),t,w(12)-0.05,t1=w(16)+0.15); return b
    def a3(t): return out(pc(t,T(18),T(25),land('nb_town',t-T(18)),(1.0,0.5,0.5),(1.45,0.48,0.38),off=0.55,spill=3.6))
    def a4(t): f,_=g('nb_town',t,T(25),T(31),10,(1.02,0.5,0.52),(1.20,0.5,0.55),1.25,0.9); return to_img(f)
    def a5(t):
        f,_=g('nb_field',t,T(31),T(34),1,(1.15,0.5,0.55),(1.40,0.5,0.55),1.35,1.1)
        for q in (w(31)+0.02,w(31)+0.36,w(33)-0.02): f=flash(shook(f,t,q,16),0.42*math.exp(-(t-q)*10)) if 0<=t-q<0.5 else f
        return to_img(f)
    def a6(t):
        f,_=g('dw_grass',t,T(34),T(38),40,(1.2,0.5,0.50),(1.34,0.5,0.52),0.85,0.6); u=eout((t-w(36)+0.05)/0.35); y=lerp(420,900,u**1.4); f=beam(f,540,1090,cl((t-w(36))/0.3),120,760); b=to_img(f); s=330; put(b,capic(s),540,y-26*abs(math.sin(min(1,max(0,t-w(36)-0.30)/0.35)*math.pi)),cl((t-w(36)+0.05)/0.08)); pop(b,_plate(CAP,'',46,1,0),540,680,t,w(37)-0.04); return b
    def a7(t): f,_=g('dw_grass',t,T(38),T(42),60,(1.34,0.5,0.52),(1.42,0.5,0.52),0.45,0.6); b=to_img(f); pop(b,itemw(0),540,780,t,T(38)) if t<w(39)-0.03 else put(b,itemw(1),540,800+6*math.sin(t*60)*math.exp(-(t-w(39))*8)); return b
    def dl(t):
        if t<w(48): s,r_=('',0)
        elif t<w(55)+0.1: s,r_='9'*int(1+13*cl((t-w(48))/(w(55)+0.1-w(48)))),0
        elif t<w(58)-0.05: s,r_='9'*14,1
        else: s,r_=PR,0
        if s and set(s)=={'9'}: n=len(s); s=' '.join(filter(None,[s[:n%3]]+[s[n%3+i*3:n%3+i*3+3] for i in range(n//3)]))
        return dlg(s,r_,int(t*3)%2 if t<w(48) else 1)
    def a8(t): f,M=scene(t,T(42),T(59),(1.25,0.35,0.55),(1.35,0.35,0.55),ph=0.74,walk=crowd(t,3,21,4),k=0.30); b=to_img(f); u=eout((t-T(42))/0.22); sx=9*math.sin(t*75) if w(55)+0.1<t<w(55)+0.45 else 0; put(b,dl(t),540+sx,600+50*(1-u),u); return b
    def a9(t): f,M=scene(t,T(59),T(62),(1.75,0.24,0.50),(1.95,0.24,0.49),ph=0.74,k=0.75,shake=7*math.exp(-max(0,t-w(59))*6)); b=to_img(f); s=lerp(1.5,1.0,eout((t-T(59))/0.16)); money(b,PR,520,int(150*s)); return b
    SIT=w(63)-0.02
    def seat(t,t0): d=t-t0; return dict(me=0.0) if d<0 else dict(me=1.0,sq=1-0.16*math.exp(-d*7)*math.cos(d*22))
    def small(b,M,a=1.0): [put(b,tag(s),*XY(M,x,y),a) for s,x,y in (('500',352,742),('1 200',470,728),('750',588,744),('3 000',664,770))]
    def a10(t):
        x=lerp(1350,700,ez((t-w(66))/1.2)); wk=[('dw',x+36*math.sin(t*5)*(t>w(68)),1420-26*abs(math.sin(t*9))*(t>w(69)),1,int(t*3),1.0,0)]; f,M=scene(t,T(62),T(77),(1.0,0.5,0.5),(1.08,0.42,0.48),ph=0.44+0.012*(t-T(62)),walk=wk+crowd(t,3,31,5,1000,1100),**seat(t,SIT),shake=8*math.exp(-(t-SIT)*7) if 0<t-SIT<0.6 else 0); b=to_img(f)
        if t>SIT+0.18: u=back((t-SIT-0.18)/0.3); sgn(b,M,t=t,dy=-120*(1-u),a=cl((t-SIT-0.18)/0.1),sc=1+0.07*math.exp(-abs(t-w(73)-0.1)*4)*(t>w(72)))
        if t>w(66)+0.25: put(b,_plate('Малой','',34,1,0),*XY(M,wk[0][1],862),cl((t-w(66)-0.25)/0.15))
        if t>w(74): small(b,M,cl((t-w(74)+0.02)/0.15))
        return b
    def a11(t): f,M=scene(t,T(77),T(86),(1.0,0.5,0.5),(1.06,0.45,0.48),ph=0.62+0.045*(t-T(77)),walk=crowd(t+3,8,44,9,1050,1400,front=0.15)); b=to_img(f); sgn(b,M,t=t); pop(b,say('ахах',44),*XY(M,900,700),t,w(80),t1=w(82)-0.1); pop(b,say('ЛОЛ',50),*XY(M,760,860),t,w(81)-0.05,t1=w(82)+0.05); pop(b,say('нолики попутал?',52,1),*XY(M,700,790),t,w(84)-0.05); return b
    def a12(t):                                                # rain, snow, everybody leaves
        r_=cl((t-w(87)+0.10)/0.15)*(1-cl((t-w(88)+0.02)/0.25)); s=cl((t-w(88)+0.10)/0.75); s=s if t<w(93)-0.1 else 1; q=lap(t,w(86),w(93)+0.3); se=1-cl((t-w(91)+0.05)/0.45); ph=0.44+q*2.6 if t<w(93)-0.05 else 0.02
        f,M=scene(t,T(86),T(94),(1.0,0.5,0.5),(1.08,0.42,0.48),ph=ph,rain=r_,snow=s,sell=se,age=0.5*q,lapse=1.0 if t<w(93)-0.05 else 0.0,walk=crowd(t,int(5*(1-q)),51,26)); b=to_img(f); sgn(b,M,board(old=int(t>w(89))),t=t,rot=0); yr(b,str(years(q,2006,2011)),330); return b
    def a13(t):
        d=t-w(95)+0.02; f,M=scene(min(t,w(94)+0.25),T(94),T(96),(1.08,0.42,0.48),(1.10,0.42,0.48),ph=0.02,snow=1,sell=0,age=0.5,grey=ez((t-w(94))/0.3),k=1-0.45*ez((t-w(94))/0.3)); b=to_img(f*(1-ez(d/0.16)) if d>0 else f)
        if d<0.12: sgn(b,M,board(old=1),t=0); pop(b,lost(),540,860,t,w(94)+0.12)
        return b
    def a14(t): f,_=g('nb_wall',t,T(96),T(103),1,(1.02,0.5,0.5),(1.22,0.5,0.55),1.1,0.9); b=to_img(f); pop(b,itemw(0),540,640,t,w(99)-0.05); return b
    S2=w(104)-0.02
    def a15(t): f,M=scene(t,T(103),T(109),(1.0,0.5,0.5),(1.04,0.45,0.5),ph=0.33+0.02*(t-T(103)),sell=0.0,walk=crowd(t,2,61,5,1000,1100),**seat(t,S2),shake=8*math.exp(-(t-S2)*7) if 0<t-S2<0.6 else 0); b=to_img(f); sgn(b,M,t=t,dy=-120*(1-back((t-S2-0.18)/0.3)),a=cl((t-S2-0.18)/0.1)) if t>S2+0.18 else None; return b
    def a16(t): q=lap(t,T(109),w(111)+0.25); f,M=scene(t,T(109),T(112),(1.04,0.45,0.5),(1.0,0.45,0.5),ph=0.4+3.2*q,snow=max(0,math.sin(q*math.pi*3-0.4))**1.5*0.95,rain=0.0,sell=0.0,age=q,lapse=1.0,walk=crowd(t,9,71,34,front=0.2)); b=to_img(f); sgn(b,M,board(old=int(q>0.45)),t=t); yr(b,str(years(q,2012)),330); return b
    def a17(t): return jolt(out(metro(ph('side',t,T(112),T(116),scr('p_run',t-T(112),3.0),(1.0,0.5,0.5),(1.08,0.5,0.45))[0],t)),t)
    def a18(t): return jolt(out(metro(ph('right',t,T(116),T(119),scr('p_run',t-T(112),3.0),(1.0,0.5,0.5),(1.08,0.52,0.43))[0],t)),t)
    def a19(t): f=metro(ph('close',t,T(119),T(125),scr('p_run',t-T(112),3.0),(1.0,0.5,0.5),(1.15,0.48,0.50))[0],t); b=out(f*(1-0.4*ez((t-w(121))/0.3))); n=int(2147483647*eout((t-w(122)+0.05)/(e(124)-w(122)-0.1))) if t>w(122)-0.05 else 0; pop(b,sold(n),540,560,t,w(121)-0.05); return b
    def a20(t): f,M=scene(t,T(125),T(126),(1.55,0.26,0.52),(1.72,0.26,0.50),ph=0.80,sell=0,age=0.8,shake=8*math.exp(-(t-w(125))*7) if t>w(125) else 0); b=to_img(f); sgn(b,M,board(old=1,sold=1),t=t); return b
    BR=w(129)-0.05
    def a21(t):
        d=t-BR; f,M=scene(t,T(126),T(130),(1.72,0.45,0.52),(1.24,0.74,0.50),ph=0.80,sell=0,age=0.8*(d<0),bro=cl(d/0.06),flash=0.9*math.exp(-d*7) if d>=0 else 0); b=to_img(f); 
        if d>0.1: put(b,_plate('Малой','',int(40),1,0),*XY(M,880,618),cl((d-0.1)/0.12))
        return b
    def a22(t): f,M=scene(t,T(130),T(136),(1.0,0.5,0.5),(1.05,0.55,0.5),ph=0.25+0.012*(t-T(130)),sell=0,bro=1); b=to_img(f); put(b,_plate('Старший','',32,0,0),*XY(M,290,712)); put(b,_plate('Малой','',32,1,0),*XY(M,900,632)); pop(b,say('Это же моя шапка!',50),*XY(M,700,520),t,w(132)-0.05); return b
    def a23(t): f,M=scene(t,T(136),T(142),(1.12,0.80,0.52),(1.22,0.84,0.50),ph=0.29+0.012*(t-T(136)),sell=0,bro=1); b=to_img(f); x,y=XY(M,900,632); put(b,_plate('Малой','',38,1,0),x,y); pop(b,capic(230),x,y-210,t,w(137)-0.02); return b
    def a24(t): s='Моя первая вещь: '; k=cl((t-w(143))/(w(147)-w(143))); f,M=scene(t,T(142),v.AV0,(1.0,0.5,0.5),(1.05,0.5,0.5),ph=0.745,sell=1,bro=1,snow=0.45,over=0.0,walk=crowd(t,3,81,4,1000,1120)); b=to_img(f); pop(b,comm(s[:int(len(s)*k)],int(t*4)%2 or k<1),540,430,t,T(142)+0.05); return b
    return [(0.0,a0,L),(T(7),a1,L),(T(10),a2,L),(T(18),a3,L),(T(25),a4,L),(T(31),a5,L),(T(34),a6,L),(T(38),a7,L),(T(42),a8,985),(T(59),a9,L),(T(62),a10,L),(T(77),a11,L),(T(86),a12,L),(T(94),a13,L),(T(96),a14,L),(T(103),a15,L),(T(109),a16,L),
            (T(112),a17,L),(T(116),a18,L),(T(119),a19,L),(T(125),a20,L),(T(126),a21,L),(T(130),a22,L),(T(136),a23,L),(T(142),a24,L)]
v.WD=json.load(open(B+'../v/words.json')); BAN=(w(42)+0.10,3.55)
setup(B,sc,KEY,0.75); AV0,TOT,NF=v.AV0,v.TOT,v.NF
v.tops=((c(18)+0.05,c(25)-0.02,'2006'),(c(31)+0.05,c(62),'2006'),(c(112),c(125),'2026'))
MARK=((w(64)+0.1,3.4),(c(112)+0.25,3.3))
_s0=kit.story
def story(t): b=_s0(t); wm.draw(b,t,MARK); banner.draw(b,t,*BAN,lambda u:scr('p_run',u,5.0)); return b
kit.story=story
def cover_img():
    f,M=scene(0.4,0,1,(1.22,0.36,0.44),(1.22,0.36,0.44),ph=0.735,walk=()); a=np.asarray(to_img(f).convert('RGB')).astype(np.float32); k=1-0.86*np.clip((np.arange(H)-1120)/260,0,1)[:,None,None]; b=Image.fromarray((a*k).astype(np.uint8)).convert('RGBA'); sgn(b,M)
    return cover_text(b,(('20 ЛЕТ',1300,AMB,200),('ПРОДАЁТ ШАПКУ',1470,D.CAPC,160),('ЗА 2 МИЛЛИАРДА',1625,D.CAPC,160)))
if __name__=='__main__': main(cover_img)
