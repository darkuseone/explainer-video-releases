# l2m37 «Кто качал его перса?» — one flight over an evidence wall: a Soviet wall carpet (../../../wall3d, Blender), prints with live gameplay, threads, handwriting. No generated pictures.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path[:0]=[os.path.abspath(B+p) for p in ('../../l2m33/b','../../../pc3d','../../../watermark','../../../banner','../../../wall3d')]
from kit5 import *
import kit,wm,banner,wall
from kit4 import _plate
from wall import hand,cross,oval,loc,pin,quad,ITEMS,PW,PH as WPH
from desk import Desk
from kit3 import CP
KEY={'воровал','качал','сороковом','сорок','первый','второй','третий','меч','пароль','монитор','Друг','Брат','Хакер','армии','точками','батя','Здравствуйте','телефона','выше','ночи','дома','играл'}
AS=os.environ.get('ASSETS37','/tmp/claude-0/s/174456557482/scratchpad')+'/'
dec=wall.dec; ez=lambda x:(lambda u:u*u*u*(u*(6*u-15)+10))(min(1,max(0,x))); cl=lambda x:min(1,max(0,x))
@functools.lru_cache(None)
def WL(): return wall.Wall(AS+'wall/lamp.npy',AS+'wall/amb.npy')
@functools.lru_cache(None)
def dad_(big=0):
    if not big: return Desk(AS+'p37/dad',blur=0.0)
    d=Desk(AS+'p37/dadb',1620,2880,0.0); d.q=d.q*1.5; return d
@functools.lru_cache(None)
def sofa_(): return CP.Phone(AS+'p37/sofa')
# ---------- what is on the prints ----------
def crop(a,z,cx,cy,r=836/1178):
    """part of a frame with the proportions of the print"""
    h,w_=a.shape[:2]; ww=min(w_,h*r)/z; hh=ww/r; x=min(max(cx*w_-ww/2,0),w_-ww); y=min(max(cy*h-hh/2,0),h-hh); return a[int(y):int(y+hh),int(x):int(x+ww)]
def stamp(f,s,k=1.0):
    """the date burnt into the print by the camera"""
    h,w_=f.shape[:2]; P=_st(s,int(h*0.036)); ph,pw_=P.shape[:2]; y,x=h-ph-int(h*0.030),w_-pw_-int(w_*0.045)
    if s and y>=0 and x>=0: f=f.copy(); f[y:y+ph,x:x+pw_]+=P*k
    return f
@functools.lru_cache(None)
def _st(s,h):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',h); wd=int(f.getlength(s))+24; P=Image.new('L',(wd,h+24),0); ImageDraw.Draw(P).text((12,12+h//2),s,font=f,fill=255,anchor='lm'); a=np.asarray(P).astype(np.float32)/255; g=cv2.GaussianBlur(a,(0,0),5); return a[...,None]*np.array((1.0,0.30,0.05),np.float32)*1.1+g[...,None]*np.array((0.9,0.16,0.02),np.float32)*0.5
def film(n,t,st,a=1,z=1.0,cx=0.5,cy=0.42,k=1.35,sp=1.0,b_=None):
    if n in LOW: cy=min(cy,0.36)
    return stamp(dec(crop(np.asarray(seq(n,t*sp,a,b_)),z,cx,cy))*k,st)
def night(f,st,k=3.7):
    """dusk footage -> deep night: the sky goes down, cold shadows, the figure keeps a little lamp warmth"""
    l=f.mean(2,keepdims=True); f=np.minimum(f,0.10+0.12*f)*k; f=(f*0.55+l.clip(0,0.16)*k*0.45)*np.array((0.36,0.74,1.75),np.float32); h,w_=f.shape[:2]; yy,xx=np.mgrid[0:h,0:w_].astype(np.float32); g_=np.exp(-((xx/w_-0.5)/0.30)**2-((yy/h-0.60)/0.30)**2)[...,None]; return stamp(f*(0.75+g_*np.array((2.3,1.25,0.45),np.float32)),st)
def levelup(f,q,x=0.5,y=0.62):
    """the column of light of a new level"""
    if not 0<=q<1.1: return f
    h,w_=f.shape[:2]; yy,xx=np.mgrid[0:h,0:w_].astype(np.float32); a=min(1,q/0.12)*max(0,1-q/1.1)**1.2; m=np.exp(-((xx/w_-x)/0.17)**2)*np.clip(1.15-np.abs(yy/h-y+0.25)/0.62,0,1)+0.7*np.exp(-(((xx/w_-x)/0.42)**2+((yy/h-y-0.16)/0.07)**2)*2)
    for i in range(5): u=(q*1.5+i/5)%1; m+=0.8*np.exp(-((np.hypot((xx/w_-x)/0.30,(yy/h-(y+0.16-0.55*u))/0.045)-1)/0.16)**2)*(1-u)
    return f+(m*a)[...,None]*np.array((0.95,0.46,0.14),np.float32)
def swordpic(t,t0):
    f=cv2.resize(dec(crop(vcrop(np.asarray(seq('dun',t*0.5,1,24)),0.5),1.0,0.5,0.5)),(836,1178),interpolation=cv2.INTER_CUBIC)*4.0; q=cl((t-t0)/0.24); gl=(0.85+0.15*math.sin(t*4))*q; yy,xx=np.mgrid[0:1178,0:836].astype(np.float32); m=np.exp(-((xx-418)/95)**2)*np.clip(yy/760,0,1)**1.7*(yy<760)+np.exp(-((xx-418)/250)**2-((yy-770)/70)**2)
    f=f*(0.45+0.2*q)+(m*gl)[...,None]*np.array((1.0,0.46,0.12),np.float32)
    if q>0:
        b=Image.fromarray(CP.enc(f)).convert('RGBA'); put(b,icon(330),418,600-int((1-q)**2*520),1.0); put(b,_plate('Меч','',58,1,0),418,356-int((1-q)**2*520),q); f=dec(np.asarray(b.convert('RGB')))+max(0,1-(t-t0-0.2)*6)*0.5*(t>t0+0.2)
    return stamp(f,"16.11.07 08:03")
@functools.lru_cache(maxsize=64)
def login(n):
    P=Image.new('RGBA',(1200,900),(14,12,16,255)); d=ImageDraw.Draw(P); d.text((600,190),'Lineage II',font=D.LORA(110),fill=(236,214,184,255),anchor='mm')
    for i,(a,s) in enumerate((('Логин','gnom2007'),('Новый пароль','•'*n))): y=360+i*170; d.text((230,y),a,font=ui(40),fill=(206,178,146,255),anchor='lm'); d.rounded_rectangle((230,y+34,970,y+110),radius=10,fill=(4,4,6,255),outline=AMB+(255,) if i else (120,92,66,255),width=4); d.text((256,y+72),s,font=ui(48),fill=(250,246,238,255),anchor='lm')
    button(d,(420,730,780,816),'Сохранить',1); return P
@functools.lru_cache(maxsize=256)
def tube(n,L=('Здравствуйте.','Примите, пожалуйста,','в группу.')):
    """what the father types: the chat of the game over the hunt"""
    P=Image.new('RGBA',(1200,900),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((30,430,1170,880),radius=16,fill=(8,7,9,236),outline=(150,112,74,255),width=5); d.text((64,480),'Группа',font=ui(38),fill=(190,164,132,255),anchor='lm'); k=n
    for i,s in enumerate(L):
        if k>0: d.text((64,572+i*106),s[:k]+('|' if k<len(s) else ''),font=ui(78),fill=(255,246,230,255),anchor='lm')
        k-=len(s)
    return P
@functools.lru_cache(maxsize=4)
def _dwarf(i):
    """the same dwarf at night on the tube: the father plays the son's character"""
    a=np.asarray(seq('dusk3',i/25,1)); return Image.fromarray(CP.enc(night(cv2.resize(dec(a[330:1140]),(1200,900),interpolation=cv2.INTER_CUBIC),'',k=3.4))).convert('RGBA')
def dadpic(t):
    r_=cl((t-w(109)+0.05)/0.55)
    if r_<=0: return _blank()
    f=dadpic_(t); return cv2.resize(_blank(),(f.shape[1],f.shape[0]))*(1-r_)**2+f*r_ if r_<1 else f
@functools.lru_cache(None)
def _blank():
    """the print nobody has seen yet: undeveloped, with a question mark"""
    r=np.random.RandomState(3); n=cv2.resize(r.rand(26,19).astype(np.float32),(912,1246),interpolation=cv2.INTER_CUBIC); f=(0.018+0.020*n)[...,None]*np.array((1.0,0.80,0.66),np.float32); D_=hand('?',760,(226,84,20)); a=cv2.resize(D_[...,3].astype(np.float32)/255,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA); h,w_=a.shape; y,x=(1246-h)//2,(912-w_)//2; f[y:y+h,x:x+w_]=f[y:y+h,x:x+w_]*(1-a[...,None])+a[...,None]*dec(np.array([[226,84,20]]))[0]; return f.astype(np.float32)
def dadpic_(t):
    off=cl((t-w(126)-0.05)/0.10); n=0 if t<w(117) else int(cl((t-w(117))/(e(121)-w(117)))*41+1); a=_dwarf(int(t*25)).copy()
    if n: a.alpha_composite(tube(min(42,n)))
    f=dad_(w(109)-0.3<t<w(124))(np.asarray(a.convert('RGB')),off=1.55,power=1-off,gain=1.5,spill=1.6*(1+0.05*math.sin(t*23)+0.04*math.sin(t*37))); return stamp(crop(f,1.0,0.5,0.49,912/1246),'19.11.07 03:01')
def phonepic(t):
    g_=np.array(scr('p_field',max(0,t-w(130)),2.0)); g_[14:47,374:434]=g_[14:47,300:360]; f=sofa_()(g_[...,::-1],gain=1.6,spill=2.2,amb=1.5)[...,::-1]; return crop(f,1.0,0.49,0.42,912/1246)
def pwpic(t):
    n=int(cl((t-w(50))/(e(52)-w(50)))*9); f=dad_(w(48)<t<w(59))(np.asarray(login(n).convert('RGB')),off=1.5,gain=1.35,spill=1.6); return stamp(crop(f,1.35,0.50,0.40),'17.11.07 22:10')
def doorpic(t):
    q=cl((t-w(107))/(w(112)-w(107)-0.15))*11; i=int(q); k=q-i; a,b=[np.asarray(_door(min(11,j))) for j in (i,i+1)]; f=dec(cv2.addWeighted(a,1-k,b,k,0))*2.4; return crop(f,1.0,0.5,0.5,728/1108)
@functools.lru_cache(None)
def _door(i): return Image.open(AS+f'door/d{i:03d}.png').convert('RGB')
@functools.lru_cache(maxsize=8)
def alarm(s,on):
    P=Image.new('RGB',(1384,984),(9,7,7)); d=ImageDraw.Draw(P); d.rectangle((0,700,1384,984),fill=(38,21,13)); d.rounded_rectangle((120,230,1264,760),radius=60,fill=(24,20,19),outline=(52,42,37),width=6); d.rounded_rectangle((180,290,1204,700),radius=30,fill=(8,4,4)); f=dec(np.asarray(P)); L=np.asarray(D.stamp_img(s,330,glow=0.9)).astype(np.float32); al=L[...,3:]/255; C=dec(L[...,:3])*al; h,w_=C.shape[:2]; y,x=495-h//2,692-w_//2; x0,y0=max(0,x),max(0,y); C=C[y0-y:y0-y+984-y0,x0-x:x0-x+1384-x0]; f[y0:y0+C.shape[0],x0:x0+C.shape[1]]+=C*(2.0 if on else 1.3)
    r=f[430:700][::-1]*0.30; f[760:760+224]+=cv2.GaussianBlur(r[:224],(0,0),9); return f
@functools.lru_cache(maxsize=40)
def _code(k):
    r=np.random.RandomState(7); P=Image.new('RGB',(1008,1164),(3,8,4)); d=ImageDraw.Draw(P); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',36); L=[''.join(r.choice(list('01ABCDEF:/_x>#')) for _ in range(r.randint(12,44))) for _ in range(80)]
    for i in range(25): d.text((26,10+i*46),L[(i+k)%80],font=f,fill=(54,214,104) if (i+k)%7 else (200,255,210))
    return dec(np.asarray(P))*0.8
SR=504/582      # suspects: proportions of the small prints
def suspect(n,t):
    if n=='s3': return _code(int(t*9)%40)
    a,z,cx,cy=(('rider',1.0,0.5,0.36),('epic',1.5,0.5,0.47))[n=='s2']; return dec(crop(np.asarray(seq(a,t,1 if n=='s1' else 90)),z,cx,cy,SR))*(1.3 if n=='s1' else 2.6)
# ---------- the camera: every stop drifts, the flights between the stops overlap them ----------
def P_(n,z0,z1=None,dy0=0,dy1=None,dx0=0,dx1=None,ro=0,tx=0,ty=0,oy=810,oy1=None): 
    k,cx,cy,w_,h_,r_,_m=ITEMS[n]; z1=z1 or z0*1.06; dy1=dy0 if dy1 is None else dy1; dx1=dx0 if dx1 is None else dx1; oy1=oy if oy1 is None else oy1
    a,b_=loc(n,dx0,dy0),loc(n,dx1,dy1); return (a[0],a[1],z0,-r_+ro,tx,ty,oy),(b_[0],b_[1],z1,-r_*0.6+ro,tx*0.4,ty*0.4,oy1)
FULL=((2000,3400,0.300,0,0,0,960),(2000,3400,0.292,0,0,0,960))
def cam_plan():
    # (start of the stop = word, length of the flight in, dip of the zoom, [from, to])
    return [(-1.0,0.01,0,((1990,1500,0.46,-7,9,-9,960),(1990,1300,0.56,-5,7,-6,930))),
     (0.30,0.62,0,P_('hero',1.16,1.36,-40,-150,ty=5,oy=900)),
     (w(9)-0.05,0.55,0,P_('hero',1.62,1.75,-120,-150,ro=2,oy=880)),
     (w(11)-0.10,0.36,0,P_('hero',1.18,1.24,60,60,ro=-2,oy=830)),
     (w(12)+0.05,0.62,0.22,P_('p40',1.13,1.22,ty=-7,oy=800)),
     (w(22)-0.02,0.72,0.45,P_('p41',1.12,1.18,ty=7,oy=800)),
     (w(26)-0.06,0.24,0,P_('p41',1.80,1.95,600,600,ro=-3,oy=800)),
     (w(27)-0.08,0.52,0.12,P_('list',1.16,1.16,-150,-90,tx=6,oy=760)),
     (w(33)+0.02,0.60,0,P_('list',0.98,1.02,40,60,ro=1.5,oy=540)),
     (w(36)-0.02,0.60,0.10,P_('p42',0.80,0.83,ty=-6,oy=520)),
     (w(40)+0.05,0.55,0.16,P_('sword',1.12,1.30,ty=-6,oy=800)),
     (w(44)+0.02,0.34,0,P_('sword',1.42,1.52,-60,-70,ro=1.5,oy=740)),
     (w(49)-0.08,0.55,0.18,P_('pw',1.16,1.22,tx=6,oy=800)),
     (w(54)+0.05,0.45,0,P_('pw',1.55,1.66,-60,-40,60,80,ro=-2,oy=860)),
     (w(58)-0.04,0.60,0.16,P_('p43',1.13,1.24,tx=6,oy=800)),
     (w(61)-0.02,0.62,0.10,((1992,5800,0.84,-2,4,-5,1060),(1992,5800,0.87,0,2,-2,1060))),
     (w(63)+0.0,0.42,0,P_('s1',1.62,1.72,ty=5,oy=830)),
     (w(68)-0.02,0.42,0,P_('s2',1.62,1.72,ty=-5,oy=830)),
     (w(72)-0.02,0.42,0,P_('s3',1.62,1.74,tx=5,oy=830)),
     (w(79)+0.02,0.66,0.20,P_('chat',1.28,1.32,-436,-430,0,0,ty=-4,oy=620)),
     (w(84)+0.05,0.55,0,P_('chat',1.32,1.35,-92,-88,0,0,ro=0.6,oy=488)),
     (w(90)-0.05,0.50,0,P_('chat',1.02,1.07,0,20,ro=-1,oy=770)),
     (w(98)-0.02,0.42,0,P_('chat',1.17,1.24,60,80,-10,0,ro=-1.5,oy=740)),
     (w(101)+0.02,0.60,0.20,P_('clock',1.30,1.42,tx=-6,oy=800)),
     (w(106)-0.05,0.52,0,P_('door',1.36,1.62,ty=-7,oy=860)),
     (w(109)+0.10,0.66,0.12,P_('dad',1.05,1.16,tx=5,oy=810)),
     (w(113)-0.02,0.55,0,P_('dad',1.72,1.86,90,120,-40,-60,ro=2,oy=880)),
     (w(117)-0.12,0.60,0,P_('dad',2.05,2.30,-150,-165,-10,0,ro=-1.5,oy=800)),
     (w(122)-0.05,0.75,0,P_('dad',0.92,0.84,ty=6,oy=830)),
     (w(130)-0.05,0.55,0,P_('dad',1.08,1.16,oy=800)),
     (w(135)+0.10,0.70,0,P_('dad',1.40,1.62,-160,-190,ro=1,oy=800)),
     (w(142)-0.02,0.55,0,P_('dad',1.10,1.14,oy=800)),
     (w(147)-0.05,1.00,0,FULL)]
@functools.lru_cache(None)
def PLAN(): return cam_plan()
def camera(t):
    L=PLAN(); s=None
    for i,(t0,d,dip,(p,q)) in enumerate(L):
        a=t0-d*0.55; t1=L[i+1][0] if i+1<len(L) else v.AV0
        if i and t<a: break
        u=(t-t0+0.3)/(t1-t0+0.6); u=max(-0.05,min(1.05,u)); st=[lerp(x,y,u) for x,y in zip(p,q)]; st[2]=p[2]*(q[2]/p[2])**u
        if s is None: s=st; continue
        k=ez((t-a)/d); z=math.exp(lerp(math.log(s[2]),math.log(st[2]),k))*(1-dip*math.sin(math.pi*k)); far=math.hypot(st[0]-s[0],st[1]-s[1]); s=[lerp(x,y,k) for x,y in zip(s,st)]; s[2]=z; s[3]+=math.sin(math.pi*k)*min(3.5,far/700)*(1 if st[0]>s[0] else -1)
    z=s[2]; s[0]+=(2.6*math.sin(t*1.9)+1.7*math.sin(t*3.1+1))/z; s[1]+=(2.4*math.sin(t*1.6+2)+1.5*math.sin(t*3.7))/z; s[3]+=0.16*math.sin(t*1.3)
    for q_,a in KICK():
        d=t-q_
        if 0<=d<0.5: s[1]+=a*math.exp(-d*9)*math.sin(d*52)/z; s[0]+=0.6*a*math.exp(-d*9)*math.cos(d*47)/z
    return s
@functools.lru_cache(None)
def KICK(): return ((w(11),16),(w(24),14),(w(26),10),(w(38),14),(w(44)+0.22,20),(w(57)-0.04,18),(w(59),14),(w(112),14),(w(131)+0.16,22))
# ---------- ink, threads, sheets ----------
RED=(214,62,14); MARG=612                                  # v of the white margin of a big print
@functools.lru_cache(None)
def INK():
    o=[]; T=lambda n,s,t,d=0.35,u=0,v_=MARG,z=150,ro=-2,col=(30,28,44): o.append((n,u,v_,ro,hand(s,z,col),1.0,t,d,None,0)); S=lambda n,st,t,d,u,v_,col=RED,wd=13: o.append((n,u,v_,0,st,1.0,t,d,col,wd))
    T('hero','кто?!',w(11)+0.06,0.30,z=190,col=RED); T('p40','ур. 40',w(20)-0.05); T('p41','ур. 41',w(24)-0.02,z=175); S('p41',oval(190,82,3),w(26)+0.02,0.30,0,MARG); T('p41','?!',w(26)+0.16,0.16,u=300,z=170,col=RED)
    T('list','вещи',w(27)+0.05,0.30,u=-130,v_=-330,z=170); T('list','адена',w(30)+0.0,0.30,u=-110,v_=-60,z=170); T('list','показалось?',w(35)-0.05,0.40,u=-20,v_=270,z=150,col=RED)
    ck=[[(-62,0),(-40,18),(-18,46),(4,20),(40,-40),(84,-92)]]; ck=[[(lerp(a[0],b_[0],k/8),lerp(a[1],b_[1],k/8)) for a,b_ in zip(ck[0],ck[0][1:]) for k in range(8)]]; S('list',ck,w(29)-0.05,0.18,250,-330,wd=17); S('list',ck,w(32)-0.05,0.18,250,-60,wd=17)
    T('p42','ур. 42',w(38)-0.02,z=175); T('sword','вчера не было!',w(47)-0.05,0.40,z=120,col=RED); T('pw','новый пароль',w(50)+0.05,0.40,z=125); T('p43','ур. 43 !!!',w(59)-0.02,z=175,col=RED)
    for n,s in (('s1','друг'),('s2','брат'),('s3','хакер')): T(n,s,-9,0.1,v_=302,z=118)
    S('s1',cross(430,500,2),e(67)-0.15,0.30,0,-40,wd=24); S('s2',cross(430,500,5),w(71)+0.05,0.30,0,-40,wd=24); S('s3',cross(430,500,8),w(78)-0.05,0.30,0,-40,wd=24)
    fm_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',68); cw=fm_.getlength('.')
    for i,(ln,pre) in enumerate(((0,12),(3,3),(3,14),(4,7))): S('chat',oval(33,31,20+i),w(99)+0.02+0.14*i,0.16,110+cw*(pre+0.5)-505,210+222*ln+74+22-690,wd=9)
    T('dad','БАТЯ',w(112)-0.04,0.24,v_=650,z=185,col=RED); return o
SEQ=[('hero','p40',12,0.55),('p40','p41',22,0.62),('p41','list',27,0.4),('list','p42',36,0.45),('p42','sword',40,0.4),('sword','pw',49,0.45),('pw','p43',58,0.45),('p43','s1',61,0.5),('s1','s2',68,0.3),('s2','s3',72,0.3),('s2','chat',79,0.5),('clock','dad',109,0.45)]
@functools.lru_cache(None)
def THR():
    o=[(*pin(a),*pin(b_),w(i)-d*0.55,d) for a,b_,i,d in SEQ]; t=w(147)+0.12
    for k,n in enumerate(('p40','p41','list','sword','pw','p43','s1','s2','s3','chat','door')): o.append((*pin(n),*pin('dad'),t+0.045*k,0.34))
    return o
@functools.lru_cache(None)
def sticky():
    P=wall.sprite(AS+'wall/sticky.png').copy(); h,w_=P.shape[:2]
    for s,y,z in (('пароль:',150,64),('gnom2007',262,64)):
        D_=hand(s,z); a=cv2.resize(D_[...,3].astype(np.float32)/255,None,fx=.5*1.5,fy=.5*1.5,interpolation=cv2.INTER_AREA); ah,aw=a.shape; x=(w_-aw)//2; y0=y-ah//2+20; P[y0:y0+ah,x:x+aw,:3]=P[y0:y0+ah,x:x+aw,:3]*(1-a[...,None])+dec(np.array([[30,28,60]]))*a[...,None]
    return P
NEW=(40+44,40+44,912,1246)
def newprint(t): return wall.sprite(AS+'wall/new.png',phonepic(t),NEW)
def light(t,s):
    on=1.0 if t>0.05 else 0.6; r=820/max(0.55,s[2])+260; pw=1.05*on*(1+0.012*math.sin(t*11)); room=0.012
    if t>=w(147)-0.3: u=ez((t-w(147)+0.3)/1.0); r=lerp(r,3300,u); pw=lerp(pw,0.98,u); room=lerp(room,0.16,u)
    if w(106)-0.3<t<w(112): pw*=1-0.35*ez((t-w(106)+0.3)/0.4)
    cy=s[1]+(700-s[6])/s[2]; return (s[0]-60/s[2],cy,r,pw,room)
def near(n,s,m=1.2):
    _,cx,cy,w_,h_,_r,_m=ITEMS[n]; return abs(cx-s[0])<(w_/2+W/2/s[2]*m) and abs(cy-s[1])<(h_/2+H/s[2]*0.62*m)
def photos(t,s):
    o=[]; q=lambda i:t-w(i)
    F={'hero':lambda:levelup(night(film('dusk',t+0.4,'',k=1.0),'14.11.07 02:14'),q(11)),'p40':lambda:film('dw_up',t,'14.11.07 23:40',k=1.2),'p41':lambda:levelup(film('dw_back',t,'15.11.07 07:55',cy=0.5,k=1.15),q(24)),'p42':lambda:levelup(film('dw_grass',t,'16.11.07 07:58',a=20,k=1.2),q(38)),'sword':lambda:swordpic(t,w(44)-0.02),'pw':lambda:pwpic(t),'p43':lambda:levelup(film('dusk3',t,'18.11.07 07:51',k=1.9),q(59)),'s1':lambda:suspect('s1',t),'s2':lambda:suspect('s2',t),'s3':lambda:suspect('s3',t),'clock':lambda:alarm('03:00' if t>=w(104)-0.02 else '02:59',t>=w(104)-0.02),'door':lambda:doorpic(t),'dad':lambda:dadpic(t)}
    for n,f in F.items():
        if near(n,s): o.append((n,f(),{'dad':0.55,'pw':0.45,'clock':0.7,'door':0.75,'s3':0.5}.get(n,0.30),('door',) if n=='clock' else ()))
    return o
def board(t):
    s=camera(t); a=camera(t-0.010); b_=camera(t+0.010); Ma,Mb=wall.homo(a),wall.homo(b_); I=np.linalg.inv(wall.homo(s)); d=max(math.dist(wall.pt(Ma,*wall.pt(I,x,y)),wall.pt(Mb,*wall.pt(I,x,y))) for x,y in ((540,960),(100,200),(980,1750)))
    n=1 if d<3 else min(10,2+int(d/11)); half=d>70; m=1 if n<2 else max(1,math.ceil(d*1.1/(n-1)/3.5)); ph_=photos(t,s); ink=[(i,u,v_,ro,D_,sc,cl((t-t0)/dd),col,wd) for i,u,v_,ro,D_,sc,t0,dd,col,wd in INK() if t>t0 and near(i,s,1.4)]; th=[(*x[:4],ez((t-x[4])/x[5])) for x in THR() if t>x[4]]; sp=[]
    tk=w(57)-0.16
    if t>=tk and near('pw',s): x,y=loc('pw',205,-300); sp.append((sticky(),x,y,-7,0.92,1-ez((t-tk)/0.16)))
    tn=w(131)
    if t>=tn and near('dad',s): sp.append((newprint(t),ITEMS['dad'][1]+10,ITEMS['dad'][2]+16,-2.6,1.0,1-ez((t-tn)/0.18)))
    ink2=[]
    if t>=tn+0.2: ink=[x for x in ink if x[0]!='dad']
    if t>w(145): ink2=[(None,ITEMS['dad'][1]-18,ITEMS['dad'][2]+668,-2.6,hand('ур. 78 !',185,RED),1.0,cl((t-w(145)-0.05)/0.3),None,0)]
    acc=0
    for k in range(n):
        q=camera(t+(k/(n-1)-0.5)*0.022) if n>1 else s; f=WL().render(q,light(t,q),ph_,ink,th,sp,half)
        if ink2: f=over(f,q,ink2,t,half)
        if m>1:      # the gaps between the rendered moments are filled by re-projection, so a fast flight is a smooth streak and not a comb
            h_,w2=f.shape[:2]; g=0; I_=np.linalg.inv(wall.homo(q,w2,h_))
            for j in range(m): qj=camera(t+((k+(j+0.5)/m-0.5)/(n-1)-0.5)*0.022); g=g+cv2.warpPerspective(f,wall.homo(qj,w2,h_)@I_,(w2,h_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            f=g/m
        acc=acc+f
    f=acc/n
    if half: f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
    for i,q in ((11,0.10),(24,0.08),(38,0.08),(59,0.08)):
        d_=t-w(i)
        if 0<=d_<0.5: f=f*(1+q*3*math.exp(-d_*9))
    return np.maximum(0,f)
def over(f,c,inks,t,half):
    """ink on top of the new print"""
    h,w_=f.shape[:2]; M=wall.homo(c,w_,h)
    for n,u,v_,ro,D_,sc,a,_c,_w in inks:
        an=math.radians(ro); dh,dw=D_.shape[:2]; S=np.array([[math.cos(an)*sc/2,-math.sin(an)*sc/2,u],[math.sin(an)*sc/2,math.cos(an)*sc/2,v_],[0,0,1]])@np.array([[1,0,-dw/2],[0,1,-dh/2],[0,0,1.0]]); al=D_[...,3].astype(np.float32)/255*np.clip((a*(dw+80)-np.arange(dw,dtype=np.float32))/60,0,1)[None]; m=cv2.warpPerspective(al,M@S,(w_,h),flags=cv2.INTER_AREA)[...,None]; f=f*(1-m)+m*dec(np.array([[214,62,14]]))[0]*0.9
    return f
def sc():
    N=lambda: (lambda t: to_img(board(t)))
    # caption heights: lower third of the print; higher while the banner stands below
    return [(0.0,N(),1165),(w(26)-0.12,N(),1420),(w(27)-0.12,N(),1240),(w(33)-0.12,N(),925),(w(36)-0.10,N(),800),(BAN[0]+BAN[1]-0.05,N(),1330),(w(49)-0.1,N(),1165),(w(61)-0.1,N(),300),(w(63)-0.1,N(),1510),(w(79)-0.1,N(),1342),(w(90)-0.1,N(),1500),(w(98)-0.1,N(),1440),(w(101)-0.1,N(),1330),(w(109)-0.05,N(),1150),(w(113)-0.1,N(),1330),(w(117)-0.1,N(),1330),(w(122)-0.1,N(),1140),(w(130)-0.1,N(),1240),(c(147),N(),505)]
OFF_=kit.OFF; v.WD=json.load(open(B+'../v/words.json'))
BAN=(w(33)-0.10,3.55)
setup(B,sc,KEY,0.55); AV0,TOT,NF=v.AV0,v.TOT,v.NF
MARK=((w(12)+0.55,3.3),(w(131)+0.75,3.3))
_s0=kit.story
@functools.lru_cache(maxsize=32)
def _band(cy,x0,x1,k):
    """soft shadow exactly under the words that are on screen"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); dx=np.maximum(0,np.maximum(x0-xx,xx-x1)); m=np.exp(-(np.abs(yy-cy)/62)**2.4)*np.exp(-(dx/46)**2); P=np.zeros((H,W,4),np.uint8); P[...,:3]=(24,13,8); P[...,3]=(m*k*1.5).astype(np.uint8); return Image.fromarray(P,'RGBA')
def band(b,t):
    cy=R.CY_[max((x for x in v.SC if x[0]<=t+1e-9),key=lambda x:x[0])[1]]; f=D.LORA(R.CAPS); sp=f.getlength(' ')
    for t0,t1,g in R.GROUPS:
        if not t0<=t<t1: continue
        W_=[f.getlength(x[2]) for x in g]; tw=sum(W_)+sp*(len(g)-1); z=min(1.0,980/tw); x=W/2-tw*z/2; xe=x
        for (a,_,_s),l in zip(g,W_):
            if t>=a-0.03: xe+=(l+sp)*z*ez(min(1,(t-a+0.03)/0.16))
        k=min(1,(t-g[0][0]+0.03)/0.1)*min(1,(t1-t)/0.08)
        if xe>x and k>0: return Image.alpha_composite(b,_band(cy,int(x),int(xe-sp*z),int(k*100)))
        break
    return b
def story(t):
    b=_s0(t)
    for a,z in ((w(27)-0.12,w(36)-0.1),(w(79)-0.1,w(101)-0.1)):      # white words on white paper: a soft shadow under the caption
        if a<=t<z: b=band(b,t)
    wm.draw(b,t,MARK); banner.draw(b,t,*BAN,lambda u:scr('p_run',u,5.0)); return b
kit.story=story
def cover_img():
    s=(ITEMS['hero'][1]+10,ITEMS['hero'][2]-40,1.02,3.5,5,5,820); f=WL().render(s,(s[0],s[1],1300,1.15,0.03),[('hero',night(film('dusk',1.5,'',k=1.0),'14.11.07 02:14'),0.6,())],(),[(*pin('hero'),*pin(n),1.0) for n in ('p40','p41')]); a=np.asarray(to_img(f).convert('RGB')).astype(np.float32); k=1-0.80*np.clip((np.arange(H)-900)/330,0,1)[:,None,None]; b=Image.fromarray((a*k).astype(np.uint8)).convert('RGBA')
    return cover_text(b,(('КТО КАЧАЛ',1240,D.CAPC,200),('ЕГО ПЕРСА',1410,AMB,200),('ПО НОЧАМ?',1580,D.CAPC,200)))
if __name__=='__main__': main(cover_img)
