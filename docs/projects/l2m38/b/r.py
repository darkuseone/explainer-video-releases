# l2m38 «Я на 5 минут» — the whole story happens on the desktop of a computer of 2007 (../../../desk2007), then on the 3D iPhone. No generated pictures.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path[:0]=[os.path.abspath(B+p) for p in ('../../l2m33/b','../../../desk2007','../../../watermark','../../../banner','../../../pc3d')]
from kit5 import *
import kit,wm,banner,desk7 as X7
from desk import Desk
KEY={'пять','минут','девятнадцать','лет','босса','четверть','сел','хил','сидит','легли','все','где','тишина','отошёл','месяц','год','удалить','поднялась','аськи','компа','разбрелась','телефона','ник','тут','лечить','хлебом'}
ez=ease; cl=lambda x:min(1.0,max(0.0,x)); HN='Hil_ne_spit'; PARTY=('Tank_Vasya','Legolaz','xXx_Killer_xXx','BD_Masha',HN)
G_=(60,50); P_=(905,70); M_=(1215,430); Q_=(740,560); C_=(84,680)
# ---------- time ----------
def clk(t):
    """text of the taskbar clock: time, date, year"""
    def run(q,a,b): y=int(a+(b-a)*q); d=int(q*(b-a)*61); return f'{(d*7)%24:02d}:{(d*37)%60:02d}',f'{1+d%28:02d}.{1+(d//2)%12:02d}.{y}',y
    if t<w(9)-0.05: return '01:47','17.03.2007',2007
    if t<w(12)-0.02: return run(ez((t-w(9)+0.05)/(w(12)-w(9))),2007,2026.99)
    if t<w(13)-0.12: return '21:15','14.11.2026',2026
    if t<w(13)+0.30: return run(1-ez((t-w(13)+0.12)/0.42),2007,2026.99)
    if t<w(64)-0.1:
        for a,s in ((w(59),'02:31'),(w(47),'02:04'),(w(42)-0.02,'02:02'),(w(40)-0.02,'01:57'),(w(30),'01:52')):
            if t>=a: return s,'17.03.2007' ,2007
        return '01:47','17.03.2007',2007
    if t<w(66)-0.05: return '09:12','17.03.2007',2007
    if t<w(69)-0.05: return '19:40','17.04.2007',2007
    if t<w(80)-0.05: return '23:05','17.03.2008',2008
    if t<w(83)+0.1: return run(ez((t-w(80)+0.05)/(w(83)-w(80))),2008,2024)
    if t<w(100): return '00:00','26.06.2024',2024
    return '01:47','17.03.2007',2007
# ---------- windows ----------
A_=X7.arr; Bk=X7.B; fo=X7.f_
@functools.lru_cache(None)
def gwin(): return A_(X7.window(900,1030,'Lineage II',body=(10,8,8))[0],'gwin')
@functools.lru_cache(maxsize=60)
def boss(q):
    P,d=X7.cv(560,74); d.rounded_rectangle(Bk(1,1,559,73),radius=16,fill=(14,10,9,235),outline=(170,110,60,255),width=4); d.text(Bk(18,22),'Баюм',font=fo(24),fill=(255,236,212,255),anchor='lm'); d.text(Bk(542,22),f'{q}%',font=fo(26),fill=(255,150,64,255),anchor='rm'); d.rounded_rectangle(Bk(16,44,544,62),radius=10,fill=(70,26,20,255)); d.rounded_rectangle(Bk(16,44,16+528*q/100,62),radius=10,fill=(222,54,34,255)); return A_(P,('boss',q))
@functools.lru_cache(maxsize=200)
def partyw(hp,st):
    P,d=X7.cv(330,26+5*82); d.rounded_rectangle(Bk(1,1,329,25+5*82),radius=20,fill=(14,11,10,238),outline=(150,112,74,255),width=4)
    for i,(n,q) in enumerate(zip(PARTY,hp)):
        y=14+i*82; h=n==HN; 
        if h: d.rounded_rectangle(Bk(6,y,324,y+80),radius=14,fill=(66,38,18,255))
        d.text(Bk(16,y+22),n,font=fo(20),fill=(255,176,100,255) if h else ((250,244,234,255) if q else (130,120,112,255)),anchor='lm'); d.text(Bk(314,y+22),st if h else (f'{q}%' if q else 'лежит'),font=fo(19),fill=(255,214,150,255) if h else (255,120,84,255),anchor='rm')
        d.rounded_rectangle(Bk(16,y+42,314,y+60),radius=9,fill=(58,28,24,255)); 
        if q>1: d.rounded_rectangle(Bk(16,y+42,16+298*q/100,y+60),radius=9,fill=(212,56,40,255) if q<35 else (232,96,44,255))
        d.rounded_rectangle(Bk(16,y+63,314,y+71),radius=5,fill=(52,96,170,255) if q else (40,44,54,255))
    return A_(P,('party',hp,st))
@functools.lru_cache(maxsize=300)
def chatw(lines):
    P,d=X7.cv(620,216); d.rounded_rectangle(Bk(1,1,619,215),radius=14,fill=(8,7,8,226),outline=(150,112,74,255),width=4); d.text(Bk(16,17),'Общий    Клан    Группа    Торг',font=fo(13),fill=(200,170,136,255),anchor='lm'); d.line(Bk(8,32,612,32),fill=(96,74,54,255),width=3)
    for i,(n,s,cur) in enumerate(lines[-4:]):
        y=56+i*44; f=fo(27); h=n==HN; d.text(Bk(16,y),n+':',font=f,fill=(255,160,78,255) if h else (126,214,226,255),anchor='lm'); d.text((16*X7.K+f.getlength(n+': '),y*X7.K),s+('|' if cur else ''),font=f,fill=(255,250,240,255),anchor='lm')
    return A_(P,('chat',lines))
def lines(t):
    typ=lambda s,a,b:(s[:int(len(s)*cl((t-a)/(b-a))+0.001)],cl((t-a)/(b-a))<1)
    if t<w(13)-0.12:
        L=[('Legolaz','бьём!!',False)]; s,k=typ('я на 5 минут',w(4)-0.06,w(7)+0.22)
        if t>=w(3)-0.05: L.append((HN,s,k or int(t*4)%2==0 and t<w(9)))
        return tuple(L)
    L=[('Tank_Vasya','держу!',False),('Legolaz','ещё чуть-чуть!!',False)]
    if t>=w(26)+0.1: s,k=typ('я на 5 минут',w(27)-0.06,w(30)+0.22); L.append((HN,s,k))
    H_=(('Tank_Vasya','хил'),('Legolaz','ХИЛ'),('BD_Masha','ХИИИЛ!!'),('xXx_Killer_xXx','ХИЛ!!!!!'),('Tank_Vasya','ХИИИИЛ!!!'))
    for i,(n,s) in enumerate(H_):
        if t>=w(43)-0.08+i*0.17: L.append((n,s,False))
    return tuple(L)
@functools.lru_cache(maxsize=8)
def hil(i): P,d=X7.window(330,170,'Сообщение'); d.text(Bk(165,100),'ХИЛ'+'!'*3,font=fo(62),fill=(206,54,20,255),anchor='mm'); return A_(P,('hil',i))
@functools.lru_cache(None)
def deadw(): P,d=X7.window(420,190,'Персонаж погиб',body=(24,19,17)); d.text(Bk(210,76),'Вы погибли',font=fo(30),fill=(255,236,214,255),anchor='mm'); d.rounded_rectangle(Bk(50,112,370,166),radius=12,fill=(196,92,24,255),outline=(255,190,130,255),width=4); d.text(Bk(210,139),'В ближайший город',font=fo(24),fill=(255,250,242,255),anchor='mm'); return A_(P,'deadw')
def roster(t):
    """who is on line, status of the healer"""
    if t<w(64)-0.1: return (1,1,1,1),'Отошёл'
    if t<w(66)-0.05: return (0,1,0,1),'Отошёл · 7 часов'
    if t<w(69)-0.05: return (0,1,0,0),'Отошёл · 31 день'
    if t<w(100): return (0,0,0,0),'Отошёл · 1 год'
    return (0,0,0,0),'Отошёл'
@functools.lru_cache(maxsize=40)
def messenger(on,st,ghost=0,drop=0,away=0):
    P,d=X7.window(350,478,'Контакты'+(' (Не отвечает)' if ghost else ''),act=0 if ghost else 1,icon=X7.GRN if not ghost else X7.GRY); d.rectangle(Bk(10,42,340,70),fill=(226,216,202,255)); d.text(Bk(20,56),'Пати',font=fo(16),fill=(150,72,20,255),anchor='lm')
    for i,n in enumerate(PARTY):
        y=74+i*78; h=n==HN
        if h: d.rounded_rectangle(Bk(8,y+2,342,y+76),radius=10,fill=(255,206,150,255) if drop else (250,232,208,255),outline=(222,110,30,255),width=6 if drop else 4)
        g=X7.GRY if h or away or not on[i] else X7.GRN; X7.flower(d,36,y+38,20,g,badge=1 if h or away else (0 if on[i] else 2)); d.text(Bk(68,y+27),n,font=fo(21),fill=(30,24,20,255) if h or away or on[i] else (140,134,128,255),anchor='lm'); d.text(Bk(68,y+54),st if h else ('Отошёл' if away else ('В сети' if on[i] else 'Не в сети')),font=fo(17,0),fill=(176,84,24,255) if h or away else ((60,140,44,255) if on[i] else (150,144,138,255)),anchor='lm')
    a=np.asarray(P).copy()
    if ghost: a[...,:3]=(a[...,:3]*0.45+255*0.55).astype(np.uint8)
    return X7.reg(('msn',on,st,ghost,drop,away),a)
@functools.lru_cache(maxsize=60)
def talkw(s,sent,ghost=0):
    P,d=X7.window(500,400,HN+(' (Не отвечает)' if ghost else ''),act=0 if ghost else 1,icon=X7.GRY); d.rectangle(Bk(12,44,488,268),fill=(246,238,224,255),outline=(170,158,146,255),width=3); d.rectangle(Bk(12,280,488,344),fill=(246,238,224,255),outline=(222,110,30,255),width=4); d.rounded_rectangle(Bk(350,352,488,390),radius=8,fill=(226,112,34,255)); d.text(Bk(419,371),'Отправить',font=fo(18),fill=(255,250,244,255),anchor='mm')
    if sent: d.text(Bk(24,68),'Tank_Vasya  02:31',font=fo(15),fill=(40,96,176,255),anchor='lm'); d.text(Bk(24,104),'Ты где??',font=fo(38),fill=(24,20,18,255),anchor='lm')
    d.text(Bk(24,312),s,font=fo(34),fill=(24,20,18,255),anchor='lm'); a=np.asarray(P).copy()
    if ghost: a[...,:3]=(a[...,:3]*0.45+255*0.55).astype(np.uint8)
    return X7.reg(('talk',s,sent,ghost),a)
@functools.lru_cache(maxsize=4)
def delw(hot):
    P,d=X7.window(420,220,'Удаление'); d.text(Bk(210,78),'Удалить контакт',font=fo(26,0),fill=(30,24,20,255),anchor='mm'); d.text(Bk(210,114),HN+'?',font=fo(30),fill=(30,24,20,255),anchor='mm')
    for i,(x,s) in enumerate(((40,'Да'),(230,'Нет'))): d.rounded_rectangle(Bk(x,150,x+150,200),radius=10,fill=(244,170,104,255) if hot==i else (246,242,234,255),outline=(222,110,30,255) if hot==i else (150,140,130,255),width=5); d.text(Bk(x+75,175),s,font=fo(25),fill=(30,24,20,255),anchor='mm')
    return A_(P,('del',hot))
@functools.lru_cache(maxsize=40)
def player(k):
    P,d=X7.window(310,150,'Плеер',body=(22,17,15)); d.text(Bk(16,56),'Lineage II OST',font=fo(17),fill=(255,166,86,255),anchor='lm'); r=np.random.RandomState(k)
    for i in range(22): h=4+r.rand()**1.6*46*(1-i/34); d.rectangle(Bk(16+i*13,138-h,26+i*13,138),fill=(255,int(150+60*(1-h/50)),70,255))
    return A_(P,('pl',k))
@functools.lru_cache(maxsize=2)
def wallp(): return X7.wall(os.path.abspath(B+'../../l2m33/b/shots/dusk/f0100.jpg'),0.75)
_N=None
def crumble(key,q):
    """a window falls apart into pixels"""
    global _N
    a=X7._REG[key]; h,w_=a.shape[:2]
    if _N is None: _N=np.random.RandomState(3).rand(200,120).astype(np.float32)
    n=cv2.resize(_N[:h//16+1,:w_//16+1],None,fx=16,fy=16,interpolation=cv2.INTER_NEAREST)[:h,:w_]; m=n*0.55+np.linspace(0,0.45,h,dtype=np.float32)[:,None]>q; o=a.copy(); o[...,3]=o[...,3]*m; return o
# ---------- the desktop at the moment t ----------
def game(t):
    if t<w(24): n,a=('b_walk',10)
    elif t<w(37): n,a=('b_calm',1)
    elif t<w(50): n,a=('b_storm',1)
    else: n,a=('b_bolt',1)
    g_=np.asarray(seq(n,t,a)); g_=g_[90:90+1201]; return np.dstack([np.clip(g_*1.12,0,255).astype(np.uint8),np.full(g_.shape[:2],255,np.uint8)])
def hp(t):
    a=(82,90,74,88)
    if t<w(37): return a+(100,)
    q=cl((t-w(37))/(w(47)-w(37))); L=[int(lerp(x,y,q)) for x,y in zip(a,(9,14,6,11))]
    return tuple((0 if t>=w(51)+i*0.17 else x) for i,x in enumerate(L))+(0 if t>=w(54) else 100,)
def els(t,flat=0):
    tm,da,yr=clk(t); L=[(X7.bezel(),-130,-130,2,1,1)] if not flat else []; L+=[(wallp(),0,0,0,1,1)]
    for i,(k,n) in enumerate((('pc','Мой компьютер'),('dir','Новая папка (3)'),('bin','Корзина'),('l2','Lineage II'),('doc','курсовая\nфинал_2'),('doc','курсовая\nфинал_ТОЧНО'))): L.append((X7.icon(k,n),1215+(i%3)*126,30+(i//3)*150,1,1,1))
    L.append((X7.taskbar(tm,da,yr),0,1150,6,1,1))
    def wn(sp,x,y,z,a=1.0,k=1.0): h_,w_=X7._REG[sp].shape[:2]; L.append((X7.shadow(int(w_*k/2),int(h_*k/2)),x-56,y-40,max(1,z*0.4),a*0.9,2.0)); L.append((sp,x,y,z,a,k))
    late=t>w(100); on,st=roster(t); gone=t>w(84)-0.05 and not late
    if not late and not (t>w(64)-0.1):
        L.append((player(int(t*12)%40 if t>0 else 0),885,990,22,1,1)); wn(gwin(),*G_,30); L.append((game(t),G_[0]+5,G_[1]+36,30,1,890*2/1080))
        q=25 if t<w(37) else int(lerp(25,17,cl((t-w(37))/4))); q=q if t>w(20) else int(lerp(31,25,ez((t-w(17))/(w(20)-w(17)+0.4)))); L.append((boss(q),G_[0]+170,G_[1]+56,62,1,1))
        L.append((chatw(lines(t)),*C_,84,1,1))
        if t>w(13)-0.12: L.append((partyw(hp(t),('сидит' if t<w(54) else 'лежит') if t>=w(33)-0.06 else '100%'),*P_,100,1,1))
        if t>=w(46)-0.04:
            n=int(cl((t-w(46)+0.04)/0.46)*17)+1
            if t<w(50)-0.1:
                for i in range(n): L.append((hil(0),250+230*math.sin(i*0.42)+i*7,430+i*19+70*math.cos(i*0.5),130+i*4,1,1))
        if t>=w(53)-0.04:
            for i in range(min(8,1+int((t-w(53)+0.04)/0.055))): L.append((deadw(),150+i*38,330+i*52,140+i*12,1,1.1))
    if t>w(55)-0.6:
        gh=1 if (w(80)+0.55<t and not late) else 0; ms=messenger(on,st,gh,1 if late and t>w(135)-0.05 else 0,1 if late else 0)
        if gone:
            q=cl((t-w(84)+0.05)/0.75)
            if q<1: L.append((crumble(ms,q),*M_,60+q*60,1,1))
        else: wn(ms,*M_,60)
        if w(55)-0.2<t<w(64)+0.0 or (gh and not gone): 
            s='Ты где??'; k=cl((t-w(59)+0.12)/(e(60)-w(59)-0.05)); sent=t>e(60)+0.05; u=eout((t-w(55)+0.2)/0.2)
            if not late: wn(talkw('' if sent else s[:int(len(s)*k)]+('|' if int(t*5)%2 else ''),int(sent),gh),*Q_,140,u)
    if w(71)-0.1<t<w(79)+0.45: u=eout((t-w(71)+0.1)/0.18); hot=0 if w(75)-0.05<t<w(78)-0.05 else (1 if t>=w(78)+0.12 else 2); wn(delw(hot),1130,640,190,u if t<w(79)+0.25 else 1-cl((t-w(79)-0.25)/0.15))
    cu=curs(t)
    if cu: L.append((X7.cursor(),cu[0],cu[1],215,1,cu[2])); 
    if late and t>w(129): L.insert(-1,(X7.icon('avi','5_минут.avi'),cu[0]-46,cu[1]-30,205,0.92,1.0))
    return L
def curs(t):
    if w(71)<t<w(79)+0.5:
        a,b_,c_=(1480,980),(1238,812),(1428,812); p=[lerp(x,y,ez((t-w(72))/(w(75)-w(72)))) for x,y in zip(a,b_)]; u=ez((t-w(78)+0.10)/0.30); p=[lerp(x,y,u) for x,y in zip(p,c_)]
        if w(75)<t<w(78): p[0]+=3.2*math.sin(t*43); p[1]+=2.4*math.sin(t*57)
        return p[0],p[1],1.25*(0.85 if 0<=t-w(79)<0.10 else 1)
    if t>w(129)-0.1 and t<v.AV0+1: u=ez((t-w(129)-0.1)/(w(135)-w(129)-0.1)); return lerp(1060,1420,u),lerp(1090,860,u)-60*math.sin(math.pi*u),1.25
    return None
# ---------- camera: (start, seconds, (cx,cy,s,yaw,pitch,roll), dip) ----------
def KEYS():
    HR=(P_[0]+165,P_[1]+14+4*82+40); MR=(M_[0]+175,M_[1]+74+4*78+38)
    return [(-9,0.1,(318,800,1.95,11,-7,0),0),(0.0,2.2,(326,775,2.18,5,-4,0),0),(w(8)-0.02,0.62,(1518,1171,6.3,-6,-5,0),0.55),
     (w(13)-0.14,0.75,(520,560,1.12,0,0,0),0.0),(w(17)-0.1,1.1,(505,420,1.45,7,3,0),0),(w(20)-0.08,0.55,(515,225,1.95,-6,5,0),0.08),
     (w(23)-0.02,0.60,(372,760,1.80,9,-6,0),0.15),(w(31)-0.05,0.50,(1050,400,2.35,-10,-3,0),0.18),(w(34)-0.05,0.55,(560,470,1.42,6,2,0),0),
     (w(37)-0.05,0.55,(1010,440,1.50,-9,2,0),0.1),(w(40)-0.22,0.45,(1518,1190,5.6,-7,-5,0),0.6),(w(43)-0.18,0.50,(372,800,1.80,8,-6,0),0.5),(w(46)-0.10,0.40,(480,690,1.40,3,0,-3),0),
     (w(47)-0.05,0.45,(HR[0],HR[1]+20,2.65,-8,-4,0),0.25),(w(50)-0.08,0.5,(960,330,1.60,-5,2,0),0),(w(53)-0.12,0.45,(500,640,1.22,0,0,0),0),
     (w(55)-0.10,0.60,(985,770,1.78,8,-3,0),0.2),(w(62)-0.12,0.50,(MR[0],MR[1]-10,2.55,-9,-3,0),0.12),(w(69)-0.05,0.8,(MR[0],MR[1]-30,2.75,-5,-2,0),0),
     (w(71)-0.12,0.55,(1338,750,2.02,6,-2,0),0.05),(w(80)-0.12,0.65,(1250,800,1.55,-8,-2,0),0),(w(100)-5,0.1,(1330,900,1.9,8,-3,0),0),(w(131),1.6,(1390,800,2.35,-5,-3,0),0)]
def cam(t):
    K_=v.K_; s=K_[0][2]
    for t0,d,q,dip in K_[1:]:
        if t<t0: break
        u=ez((t-t0)/d); z=math.exp(lerp(math.log(s[2]),math.log(q[2]),u))*(1-dip*math.sin(math.pi*min(1,u))); s=tuple(lerp(a,b_,u) for a,b_ in zip(s,q)); s=(s[0],s[1],z)+s[3:]; last=t0+d
        if t>t0+d: pw=1+0.022*min(3,t-t0-d); s=(s[0],s[1],s[2]*pw)+s[3:]
    j=6*math.exp(-(t-w(53))*5) if 0<=t-w(53)<0.8 else 0
    return (s[0]+j*math.sin(t*71)/s[2]*4,s[1]+j*math.cos(t*83)/s[2]*4,s[2],s[3]+0.9*math.sin(t*0.9),s[4]+0.7*math.sin(t*1.3+1),s[5]+0.25*math.sin(t*0.7))
_gx,_gy=np.meshgrid(np.linspace(-1,1,270,dtype=np.float32),np.linspace(-1.78,1.78,480,dtype=np.float32))
def glare(t):
    """a day passes over the glass: the light of a window slides across the tube"""
    o=0
    for t0,d,k in ((w(64)-0.15,1.0,1.0),(w(66)-0.1,0.55,0.8),(w(69)-0.1,0.6,0.8)):
        u=(t-t0)/d
        if 0<u<1: x=lerp(-2.6,2.6,u); q=_gx+0.45*_gy; b_=sum(np.clip(1.4-np.abs(q-x-dx)*7,0,1) for dx in (-0.22,0.12)); o=o+b_*k*70*math.sin(math.pi*u)
    if isinstance(o,int): return None
    return cv2.resize(cv2.GaussianBlur(o,(0,0),5),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*np.array((1.0,0.78,0.52),np.float32)
def shot7(t):
    g_=0.85*ez((t-w(53)+0.05)/0.25) if w(53)-0.1<t<w(55)-0.0 else 0.0
    f=X7.render(els(t),cam(t),cam(t-0.011),cam(t+0.011),glare(t),g_); return Image.fromarray(np.clip(f,0,255).astype(np.uint8)).convert('RGBA')
def flat(t):
    f=np.zeros((X7.H,X7.W,3),np.float32); M=X7.homo((800,600,0.675,0,0,0),0)
    for sp,x,y,z,a,k in els(t,1): X7.blit(f,M,sp,x,y,a,k)
    y=800-405; return np.clip(cv2.resize(f[y:y+810],(1200,900),interpolation=cv2.INTER_LINEAR),0,255).astype(np.uint8)
# ---------- the machine itself ----------
@functools.lru_cache(None)
def dsk(): return Desk(os.path.abspath(B+'../../../pc3d/wide'),blur=0.4)
@functools.lru_cache(None)
def lastd(): return flat(w(86)-0.02)
def mv(t,t0,t1,p,q):
    u=ez((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(i,j,u) for i,j in zip(p,q)]; X_=min(max(x*W,W/2/z),W-W/2/z); Y_=min(max(y*H,H/2/z),H-H/2/z); return np.array([[z,0,W/2-z*X_],[0,z,H/2-z*Y_]],np.float32)
def pcoff(t):
    d=t-w(89)+0.02; g_=lastd()
    if d>0:
        o=np.zeros_like(g_); hh=int(900*(1-ez(d/0.13))) if d<0.13 else 0; ww=1200 if d<0.13 else int(1200*(1-ez((d-0.13)/0.16)))
        if d<0.13 and hh>4: a=cv2.resize(g_,(1200,hh),interpolation=cv2.INTER_AREA).astype(np.float32); o[450-hh//2:450-hh//2+hh]=np.clip(a*1.4+60*(d/0.13),0,255)
        elif ww>6: cv2.line(o,(600-ww//2,450),(600+ww//2,450),(255,240,220),9); o=cv2.GaussianBlur(o,(0,0),5)
        g_=o
    f=dsk()(g_,off=0.42,spill=3.4,M=mv(t,w(86),w(91),(1.04,0.5,0.45),(1.22,0.49,0.40)),gain=1.5); return out(f)
FATE=(('Tank_Vasya','двое детей'),('Legolaz','ипотека'),('xXx_Killer_xXx','бухгалтер'),('BD_Masha','переехала'),(HN,'Отошёл · 19 лет'))
@functools.lru_cache(maxsize=16)
def card(n,s,on=0,w_=560):
    P,d=X7.cv(w_,104); d.rounded_rectangle(Bk(1,1,w_-1,103),radius=22,fill=(28,21,18,240) if not on else (62,34,16,245),outline=(150,112,74,255) if not on else (255,150,64,255),width=5); X7.flower(d,56,52,30,X7.GRN if on else X7.GRY,badge=0 if on else 1); d.text(Bk(104,36),n,font=fo(31),fill=(255,248,238,255),anchor='lm'); d.text(Bk(104,74),s,font=fo(23,0),fill=(140,226,112,255) if on else (214,184,150,255),anchor='lm'); return A_(P,('card',n,s,on))
def drift(t):
    """the party in the dark: everybody floats away"""
    f=np.empty((H,W,3),np.float32); f[:]=(9,7,7); d=t-w(91)+0.12; c_=(0,0,1.15+0.05*d,0,0,0); V_=((-1.5,-1.25,300),(1.5,-0.75,-500),(-1.2,0.2,520),(1.4,0.8,-200),(0.0,0.05,-120)); y,x=np.mgrid[0:H,0:W].astype(np.float32); f+=(np.exp(-(((x-540)/700)**2+((y-820)/700)**2))*16)[...,None]*np.array((1,0.6,0.35),np.float32)
    for i in (3,1,4,0,2): vx,vy,vz=V_[i]; u=max(0,d-0.10)**1.5; X7.blit(f,X7.homo((0,0,1.62,14*vx*u*0.6,-8*vy*u*0.5,3*vx*u),vz*u*0.9),card(*FATE[i]),-280+vx*95*u,-300+i*118+vy*190*u,1.0)
    return Image.fromarray(np.clip(f,0,255).astype(np.uint8)).convert('RGBA')
# ---------- 2026 ----------
def nickcard(b,t,t0,ton,y=430,k=1.0):
    u=eout((t-t0)/0.3); on=t>=ton; P=Image.fromarray(X7._REG[card(HN,'В сети' if on else 'Отошёл · 19 лет',int(on))]); z=0.80*k*(1+0.10*math.exp(-(t-ton)*7)*(1 if on else 0)); P=P.resize((int(P.width*z),int(P.height*z)),Image.LANCZOS)
    if on: g_=Image.new('RGBA',(W,H),(0,0,0,0)); q=math.exp(-(t-ton)*3); ImageDraw.Draw(g_).ellipse((540-640,y-230,540+640,y+230),fill=(255,140,50,int(90*q))); b.alpha_composite(g_.filter(ImageFilter.GaussianBlur(70))) if q>0.05 else None
    put(b,P,540,y-90*(1-u),u)
def talk(b,t,t0,y=560,s=44):
    WH=(126,214,226); O=(255,160,78); chat(b,t,((w(113)-0.05,HN,O,'Всё, я тут. Кого лечить?',15),(w(120)-0.05,'Tank_Vasya',WH,'ТЫ ГДЕ БЫЛ?!'),(w(125)-0.05,HN,O,'да за хлебом вышел',24)),y,s,1000,3,t0)
def sc():
    v.K_=KEYS(); D7=lambda: (lambda t: shot7(t)); L=1400
    def p0(t): return out(ph('right',t,w(94),w(101),scr('m_fight',t-w(94),1.0),(1.0,0.5,0.5),(1.08,0.52,0.43))[0])
    def p1(t): return out(ph('side',t,w(101),w(104),scr('m_fight',t-w(94),1.0),(1.02,0.5,0.47),(1.10,0.5,0.43))[0])
    def p2(t): f,_=ph('close',t,w(104),w(111),scr('p_field',t-w(104),6.0),(1.0,0.5,0.5),(1.14,0.48,0.50)); b=out(f*(1-0.45*ez((t-w(106))/0.4))); nickcard(b,t,w(108)-0.10,w(110)-0.02) if t>w(108)-0.1 else None; return b
    def p3(t): f,_=ph('close',t,w(111),w(118),scr('p_field',t-w(104),6.0),(1.16,0.48,0.50),(1.30,0.47,0.50)); b=out(f*0.60); talk(b,t,w(111)); return b
    def p4(t): f,_=ph('right',t,w(118),w(129),scr('p_field',t-w(104),6.0),(1.0,0.5,0.5),(1.10,0.52,0.43)); b=out(f*0.78); talk(b,t,0,440); return b
    Z=[(0.0,D7(),1290),(w(8)-0.02,D7(),1330),(w(13)-0.14,D7(),1560),(w(17)-0.1,D7(),1470),(w(20)-0.08,D7(),990),(w(23)-0.02,D7(),1330),(w(31)-0.05,D7(),1330),(w(34)-0.05,D7(),1010),
       (w(37)-0.05,D7(),1010),(w(43)-0.18,D7(),1330),(w(46)-0.10,D7(),1480),(w(47)-0.05,D7(),1330),(w(50)-0.08,D7(),1330),(w(53)-0.12,D7(),1560),(w(55)-0.10,D7(),1630),(w(62)-0.12,D7(),1260),(w(71)-0.12,D7(),1360),(w(80)-0.12,D7(),1080),
       (w(86)-0.10,pcoff,1560),(w(91)-0.12,drift,1500),(c(94),p0,L),(w(101)-0.08,p1,L),(w(104)-0.08,p2,L),(w(111)-0.08,p3,L),(w(118)-0.08,p4,L),(w(129)-0.12,D7(),1430)]
    return Z
setup(B,sc,KEY,0.70); AV0,TOT,NF=v.AV0,v.TOT,v.NF
v.tops=((w(13)+0.35,w(55)-0.1,'2007, НОЧЬ'),(c(94)+0.05,w(129)-0.12,'2026'))
BAN=(w(34)+0.30,3.55); MARK=((w(14)+0.35,3.3),(w(95)+0.15,3.6))
_s0=kit.story
def story(t): b=_s0(t); wm.draw(b,t,MARK); banner.draw(b,t,*BAN,lambda u:scr('p_run',u,5.0)); return b
kit.story=story
def cover_img():
    t=w(7)+0.4; L=[x for x in els(t) if x[3]!=62]; f=X7.render(L,(480,470,1.36,7,-4,0)); a=np.clip(f,0,255); k=1-0.86*np.clip((np.arange(H)-1010)/230,0,1)[:,None,None]; b=Image.fromarray((a*k).astype(np.uint8)).convert('RGBA')
    return cover_text(b,(('«Я НА 5 МИНУТ»',1290,AMB,200),('ВЕРНУЛСЯ',1480,D.CAPC,170),('ЧЕРЕЗ 19 ЛЕТ',1640,D.CAPC,170)))
if __name__=='__main__': main(cover_img)
