# l2m36 «Спичка» — a match in the keyboard farms all night. No generated pictures: the desk is ../../../pc3d (Blender), the phone ../../../phone3d.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path[:0]=[os.path.abspath(B+p) for p in ('../../l2m33/b','../../../pc3d','../../../watermark')]
from kit5 import *
import kit,wm
from desk import Desk
KEY={'спичку','спать','качаться','шестой','полмиллиона','школу','форуме','эф-один','макрос','цель','удар','зажимаешь','спичкой','сам','всю','ночь','темноте','тыщ','красота','засыпаешь','перс','лежит','меньше','три','сообщения','тут','четыре','утра','спичка','двадцать','телефоне','кнопка','автофарм','нажал','спичек','ночи','проверяю','чем','кнопку'}
PC=os.environ.get('PC3D',os.path.abspath(B+'../../../pc3d'))+'/'
@functools.lru_cache(None)
def desk_(n): return Desk(PC+n,blur={'wide':0.4}.get(n,24))
def mv(t,t0,t1,p,q,k=ease):
    u=k((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(i,j,u) for i,j in zip(p,q)]; X_=min(max(x*W,W/2/z),W-W/2/z); Y_=min(max(y*H,H/2/z),H-H/2/z); return np.array([[z,0,W/2-z*X_],[0,z,H/2-z*Y_]],np.float32)
def pc(n,t,t0,t1,g_,p=(1.0,0.5,0.5),q=(1.08,0.5,0.5),fl=0.0,**kw):
    """the 3D desk with footage on the tube; the light of the game breathes a little"""
    kw.setdefault('off',0.40); kw.setdefault('spill',3.4); kw['spill']*=1+0.05*math.sin(t*23)+0.04*math.sin(t*37)+fl; M=mv(t,t0,t1,p,q); return desk_(n)(g_,M=M,**kw),M
game=lambda t,a=200,sp=1.0: np.asarray(seq('pack',t*sp,a))                 # the hero in a crowd of mobs, 1200x900
def rgb(P): return np.asarray(P.convert('RGB'))
# ---------- the forum and the macro window ----------
@functools.lru_cache(maxsize=64)
def forum(n):
    P=Image.new('RGBA',(1200,900),(226,222,212,255)); d=ImageDraw.Draw(P); d.rectangle((0,0,1200,96),fill=(92,58,34,255)); d.text((36,48),'Форум  ›  Lineage II  ›  Прокачка',font=ui(34),fill=(255,236,208,255),anchor='lm')
    d.rectangle((24,120,1176,190),fill=(196,120,58,255)); d.text((48,155),'Как качаться, пока спишь???',font=ui(40),fill=(255,255,255,255),anchor='lm')
    d.rectangle((24,190,1176,860),fill=(246,243,236,255),outline=(176,160,140,255),width=3); d.line((300,190,300,860),fill=(176,160,140,255),width=3); d.text((50,240),'Gnomich',font=ui(36),fill=(140,62,20,255),anchor='lm'); d.text((50,286),'Старожил',font=ui(26),fill=(110,100,90,255),anchor='lm'); d.rounded_rectangle((50,320,250,520),radius=10,fill=(206,196,180,255)); a=Image.open(S5+'seat/f0060.jpg').convert('RGB'); a=a.crop((int(a.width*0.14),int(a.height*0.36),int(a.width*0.40),int(a.height*0.36)+int(a.width*0.26))).resize((192,192),Image.LANCZOS); P.paste(a,(54,324)); d.text((50,560),'Сообщений: 2741',font=ui(20),fill=(110,100,90,255),anchor='lm')
    L=('Пацаны, всё просто.','Вешаешь макрос на F1,','а клавишу зажимаешь','спичкой.','Утром +1 уровень :)'); k=n
    for i,s in enumerate(L):
        d.text((336,262+i*100),s[:max(0,k)],font=ui(56),fill=(188,66,14,255) if i==3 else (34,30,28,255),anchor='lm'); k-=len(s)
    return P
@functools.lru_cache(maxsize=16)
def macro(k,on):
    P,d=win(900,600,'Макрос'); d.text((40,140),'Имя:',font=ui(34),fill=(190,164,132,255),anchor='lm'); d.text((150,140),'фарм',font=ui(42),fill=(250,246,238,255),anchor='lm')
    for i,(s,r) in enumerate((('/targetnext','следующая цель'),('/attack','удар'))):
        y=190+i*122; d.rounded_rectangle((40,y,860,y+104),radius=12,fill=(4,4,5,255),outline=AMB+(255,) if k==i+1 else (92,70,52,255),width=4); d.text((62,y+52),str(i+1),font=ui(34),fill=(130,112,94,255),anchor='lm')
        if k>i: d.text((116,y+52),s,font=ui(50),fill=(250,246,238,255),anchor='lm'); d.text((838,y+52),r,font=ui(30),fill=(255,168,92,255),anchor='rm')
    d.text((40,500),'Клавиша',font=ui(38),fill=(190,164,132,255),anchor='lm'); d.rounded_rectangle((270,450,390,552),radius=14,fill=(196,92,24,255) if on else (44,33,27,255),outline=AMB+(255,),width=4); d.text((330,501),'F1',font=ui(50),fill=(255,248,236,255),anchor='mm'); return P
@functools.lru_cache(maxsize=256)
def expbar(left,q,bad):
    P=Image.new('RGBA',(940,190),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,938,188),radius=22,fill=(17,12,9,240),outline=(214,66,44,255) if bad else AMB+(255,),width=4); d.text((36,58),'До уровня',font=ui(40),fill=(214,190,160,255),anchor='lm'); d.text((904,58),f'{left:,}'.replace(',',' '),font=ui(62),fill=(255,112,84,255) if bad else (255,250,240,255),anchor='rm')
    d.rounded_rectangle((36,116,904,152),radius=18,fill=(56,42,34,255)); d.rounded_rectangle((36,116,36+868*q/1000,152),radius=18,fill=(214,66,44,255) if bad else AMB+(255,)); return P
def clock(b,t,s,y=430,a=1.0,h=190): put(b,_clk(s,h),540,y,a)
@functools.lru_cache(maxsize=64)
def _clk(s,h): return D.stamp_img(s,h,glow=0.9)
def hhmm(m): m=int(m)%1440; return f'{m//60:02d}:{m%60:02d}'
# frame of the recording with the auto-farm button: x,y of the button on the 2000x920 screen
OFFB,ONB=(1684,357),(1645,268)
@functools.lru_cache(None)
def _big():
    from kit3 import CP
    P=CP.Phone(os.path.abspath(B+'../../../phone3d/desk'),2160,3840); P.q=P.q*2; return P
def ph2(t,t0,t1,g_,p,q,k=1.6):
    """the desk scene of the phone at double size: small buttons stay readable in a close push"""
    f=_big()(g_[...,::-1],gain=k,spill=k)[...,::-1]; M=mv(t,t0,t1,p,q).copy(); M[:,:2]*=0.5; return np.maximum(0,cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_AREA if M[0,0]<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT))
def sc():
    T=c; L=1400
    def ins(t,a,b_): i=min(5,max(0,int((t-a)/(b_-a)*6))); return f'top{i}'
    def a0(t): return out(pc(ins(t,w(1)+0.10,w(3)+0.02),t,0,T(4),game(t),(1.10,0.47,0.36),(1.35,0.45,0.33),off=0.9)[0])
    def a1(t): return out(pc('macro',t,T(4),T(5),game(t),(1.25,0.45,0.52),(1.0,0.5,0.5),off=0.75)[0])
    def a2(t): q=1-ease((t-w(7)+0.02)/0.10); f,_=pc('wide',t,T(5),T(8),game(t),(1.0,0.5,0.5),(1.06,0.5,0.45),off=0.05+0.95*q,spill=5.0-1.6*q); return out(f)
    def a3(t): f,_=gv('pack',t,T(8),T(12),200,0.515,(1.25,0.5,0.55),(1.75,0.5,0.56),2.2); return to_img(f)
    def a4(t): f,_=g('nb_town',t,T(12),T(16),1,(1.32,0.5,0.62),(1.45,0.5,0.62),1.15,0.9); return to_img(digits(f,t,'2006',520))
    def a5(t): f,_=gv('pull',t,T(16),T(21),60,0.55,(1.15,0.5,0.5),(1.3,0.5,0.55),1.5); b=to_img(f); u=eout((t-T(16)-0.05)/0.22); put(b,expbar(500000,870,0),540,560+50*(1-u),u); return b
    def a6(t): f,_=g('dusk',t,T(21),T(25),120,(1.0,0.5,0.5),(1.1,0.5,0.5),0.9); b=to_img(f); clock(b,t,'23:40',430); return b
    def a7(t): n=int(max(0,t-T(25)-0.12)*105); f,_=pc('wide',t,T(25),T(31),rgb(forum(n)),(1.30,0.48,0.40),(1.52,0.485,0.385),off=0.5,spill=0.55,gain=1.0); return out(f)
    def a8(t):
        f,_=gv('pack',t,T(31),T(38),260,0.515,(1.3,0.5,0.55),(1.5,0.5,0.56),0.9); b=to_img(f); u=eout((t-T(31)-0.03)/0.22); k=(t>=w(35)-0.03)+(t>=w(37)-0.03); put(b,macro(k,int(w(33)-0.03<=t<w(35)-0.1)),540,780+50*(1-u),u); return b
    def a9(t): return out(pc(ins(t,w(41)-0.42,w(41)+0.02),t,T(38),T(42),game(t),(1.0,0.5,0.5),(1.28,0.45,0.33),off=0.8)[0])
    def a10(t): d=t-w(43); return out(pc('macro',t,T(42),T(44),game(t),(1.7,0.42,0.52),(1.5,0.42,0.52),fl=1.2*math.exp(-d*7) if d>=0 else 0)[0])
    def hit(t,q,sp=1.3): return to_img(gv('pack',t,T(44),T(48),225,0.515,(1.35,0.5,0.55),q,2.2,sp)[0])
    def a11(t): return hit(t,(1.7,0.5,0.56))
    def a12(t): f,_=gv('pack',t,T(48),T(50),120,0.55,(1.1,0.5,0.5),(1.25,0.5,0.52),1.7,5.0); b=to_img(f); clock(b,t,hhmm(lerp(1440,1440+232,ease((t-T(48))/(T(50)-T(48))))),430); return b
    def a13(t): return out(pc('wide',t,T(50),T(55),game(t,sp=1.2),(1.18,0.45,0.42),(1.05,0.47,0.44),off=0.05,spill=5.0)[0])
    def a14(t): return out(pc('macro',t,T(55),T(59),game(t,sp=1.2),(1.0,0.5,0.5),(1.22,0.45,0.48),off=0.06,spill=6.0)[0])
    def bang(i): 
        def f_(t):
            t0=w(59+i)-0.04; d=t-t0; f,_=gv('pack',t,t0,t0+0.5,(232,262,300)[i],0.515,((1.45,0.5,0.55),(1.7,0.5,0.56),(2.0,0.5,0.56))[i],((1.55,0.5,0.55),(1.8,0.5,0.56),(2.15,0.5,0.56))[i],2.2); return to_img(flash(shook(f,t,t0,20),0.55*math.exp(-d*9)))
        return f_
    b0,b1,b2=bang(0),bang(1),bang(2)
    def a15(t):                                               # the eyes close
        f,_=pc('wide',t,T(62),T(66),game(t),(1.05,0.47,0.44),(1.12,0.47,0.42),off=0.05,spill=5.0); z=0.55*ease((t-w(63))/0.35)-0.25*ease((t-w(63)-0.40)/0.2)+0.80*ease((t-w(65)-0.12)/0.5); return out(lids(f,z))
    def dead(t): a=game(0,424).astype(np.float32); l=a.mean(2,keepdims=True); a=a*0.12+l*0.88; return (a*np.array((0.95,0.62,0.56),np.float32)).clip(0,255).astype(np.uint8)
    def a16(t):                                               # morning: run to the desk
        f,M=pc('wide',t,T(66),T(70),dead(t),(1.0,0.5,0.5),(1.75,0.48,0.38),off=0.0,day=0.55,spill=2.0,gain=1.2); return out(np.roll(f,int(9*math.sin(t*21)*(t<w(69)+0.2)),0))
    def a17(t):
        d=t-w(72); f,_=fm(vcrop(dead(t),0.515),t,T(70),T(73),(1.5,0.5,0.55),(1.7,0.5,0.56),1.5); b=to_img(shook(f,t,w(72)-0.02,18))
        if d>=-0.03: P,dr=win(760,250,'Персонаж погиб'); button(dr,(60,130,700,214),'В ближайший город'); u=eout((d+0.03)/0.18); put(b,P,540,560+50*(1-u),u)
        return b
    def a18(t):
        f,_=fm(vcrop(dead(t),0.515),t,T(73),T(79),(1.7,0.5,0.56),(1.45,0.5,0.55),1.1); b=to_img(f); q=ease((t-w(75))/0.75); put(b,expbar(int(lerp(500,640,q))*1000,int(lerp(870,834,q)),1 if t>=w(75) else 0),540,560+(5*math.sin(t*70) if 0<=t-w(75)<0.5 else 0)); return b
    WH=(120,220,255); CH=((w(87)-0.05,'Vasya','02:14  Ты тут?'),(w(89)-0.05,'Vasya','03:02  Эй, ты тут?'),(w(97)-0.03,'Vasya','04:00  Спичка, что ли?'))
    def talk(b,t,y,s,rows=3,t0=None): chat(b,t,tuple((a,n,(255,170,90) if i==2 else WH,x) for i,(a,n,x) in enumerate(CH)),y,s,1000,rows,T(79)+0.05 if t0 is None else t0)
    def a19(t): f,_=fm(vcrop(dead(t),0.515),t,T(79),T(87),(1.3,0.5,0.55),(1.4,0.5,0.55),0.9); b=to_img(f); talk(b,t,900,46); return b
    def a20(t): f,_=fm(vcrop(dead(t),0.515),t,T(87),T(92),(1.55,0.5,0.55),(1.65,0.5,0.55),0.9); b=to_img(f); talk(b,t,900,50,t0=0); return b
    def a21(t): f,_=fm(vcrop(dead(t),0.515),t,T(92),T(97),(1.8,0.5,0.55),(1.95,0.5,0.55),0.75); b=to_img(f); clock(b,t,'04:00',480,min(1,max(0,(t-w(94)+0.05)/0.1))); talk(b,t,900,50,t0=0); return b
    def a22(t): f,_=pc('macro',t,T(97),T(100),dead(t),(1.0,0.5,0.5),(1.5,0.43,0.50),off=0.2,day=0.45,spill=1.0); b=out(f); talk(b,t,520,54,t0=0); return b
    def a23(t): y=2006+int(round(20*ease((t-T(100))/(w(102)-T(100))))); f,_=g('giran',t,T(100),T(103),10,(1.0,0.5,0.5),(1.15,0.5,0.5),0.75); return to_img(digits(f,t,str(y),430))
    def a24(t): return out(ph('right',t,T(103),T(108),scr('p_field',t-T(103),8.0),(1.0,0.5,0.5),(1.07,0.52,0.43))[0])
    def a25(t): return out(ph('side',t,T(108),T(112),scr('p_field',t-T(103),8.0),(1.0,0.5,0.5),(1.08,0.5,0.43))[0])
    FA=lambda t: scr('p_field',0,11.9)
    def a26(t): return out(ph2(t,T(112),T(115),ring(FA(t),*OFFB,(t-w(114))/0.35,170,62),(1.25,0.6,0.42),(2.0,0.78,0.42)))
    def a27(t): return out(ph2(t,T(115),T(117),ring(FA(t),*OFFB,1,170,62),(2.5,0.785,0.415),(2.8,0.785,0.413)))
    af=lambda t: np.asarray(seq('afon',t))
    def a28(t): return out(ph2(t,T(117),T(119),ring(af(t-T(117)),*ONB,(t-T(117))/0.22,150,56),(2.5,0.77,0.40),(1.9,0.75,0.41)))
    def a29(t): return out(ph('right',t,T(119),T(122),af(t-T(117)),(1.0,0.5,0.5),(1.10,0.52,0.43))[0])
    def a30(t): i=5-min(5,max(0,int((t-w(123)+0.05)/0.42*6))); return out(pc(f'top{i}',t,T(122),T(125),game(t),(1.2,0.46,0.36),(1.05,0.5,0.4),off=0.9)[0])
    def a31(t): f,_=ph('lie',t,T(125),T(132),af(t-T(117)),(1.0,0.5,0.5),(1.08,0.5,0.47),amb=0.18,spill=2.4); return out(digits(f,t,'03:47',400,0.9,200))
    def a32(t): return out(ph('side',t,T(132),T(135),af(t-T(117)),(1.05,0.5,0.45),(1.35,0.5,0.43),amb=0.18,spill=2.4)[0])
    def a33(t): return out(ph('close',t,T(135),T(138),af(t-T(117)),(1.0,0.5,0.5),(1.2,0.47,0.50),amb=0.18,spill=2.2)[0])
    def last(n,i,j):
        def f_(t): return out(pc(n,t,T(138),v.AV0,game(t),(1.12,0.46,0.5),(1.30,0.45,0.5),off=0.8)[0])
        return f_
    l0,l1,l2=last('coin',0,0),last('pick',0,0),last('macro',0,0)
    return [(0.0,a0,L),(T(4),a1,L),(T(5),a2,L),(T(8),a3,L),(T(12),a4,L),(T(16),a5,L),(T(21),a6,L),(T(25),a7,1440),(T(31),a8,L),(T(38),a9,L),(T(42),a10,L),(T(44),a11,L),(T(48),a12,L),(T(50),a13,L),(T(55),a14,L),(w(59)-0.04,b0,L),(w(60)-0.04,b1,L),(w(61)-0.04,b2,L),(T(62),a15,L),(T(66),a16,L),(T(70),a17,L),(T(73),a18,L),
            (T(79),a19,L),(T(87),a20,L),(T(92),a21,L),(T(97),a22,L),(T(100),a23,L),(T(103),a24,L),(T(108),a25,L),(T(112),a26,1700),(T(115),a27,1700),(T(117),a28,1700),(T(119),a29,L),(T(122),a30,L),(T(125),a31,L),(T(132),a32,L),(T(135),a33,1560),(T(138),l0,L),(T(140),l1,L),(T(142),l2,L)]
def lids(f,z):
    """eyelids: z 0 open .. 1 shut"""
    if z<=0.002: return f
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=(1-z)*1150*np.sqrt(np.clip(1-((xx-W/2)/(W*0.85))**2,0,1)); return f*np.clip((r-np.abs(yy-H*0.46))/(60+160*z)+0.5*(1-z),0,1)[...,None]
setup(B,sc,KEY,0.60,clock=lambda t: 21*60+10)
v.tops=((c(12),c(66),'2006, НОЧЬ'),(c(66),c(100),'2006, УТРО'),(c(103),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
# the corner mark: after the hook, in the quiet dark scene, over the phone
MARK=((c(12)+0.10,3.6),(c(50)+0.05,3.1),(c(103)+0.10,4.2))
_story=kit.story
def story(t): b=_story(t); wm.draw(b,t,MARK); return b
kit.story=story
def cover_img():
    f,_=pc('macro',0.0,0,1,game(1.0),(1.42,0.44,0.52),(1.42,0.44,0.52),off=1.5,spill=5.0,gain=2.2); a=np.asarray(out(f).convert('RGB')).astype(np.float32); k=1-0.72*np.clip((np.arange(H)-1080)/300,0,1)[:,None,None]; b=Image.fromarray((a*k).astype(np.uint8)).convert('RGBA')
    return cover_text(b,(('СПИЧКА',1340,AMB,230),('КАЧАЛА ПЕРСА',1530,D.CAPC,150),('ВСЮ НОЧЬ',1690,D.CAPC,150)))
if __name__=='__main__': main(cover_img)
