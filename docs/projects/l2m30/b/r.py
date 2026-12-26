# l2m30 «Ты продал своего перса» — a sold character walks past his first owner. Engine: kit4.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,B)
from kit4 import *
import kit
KEY={'продал','рублей','мимо','срочно','игра','метро','паролем','тысячи','домой','выдержал','уровень','тряпки','гиран','твой','перс','ник','меч','клан','друзья','никто','привет','нуб','нет','телефоне','продашь','сколько'}
g=lambda n: B+'gen/'+n+'.jpg'; SW=os.path.abspath(B+'../../l2m23/b/gen')+'/sword.jpg'; BAL=os.path.abspath(B+'../../l2m25/b/gen')+'/balcony.jpg'
NICK,CLAN,NEWB='Gnomich','SilverAxe','Gnomich2'; HEAD=(0.505,0.268); PAPER=((62,128),(188,151),(168,290),(38,264)); PAPER=[(x*720/216,y*1280/384) for x,y in PAPER]; Q=((171.6,531.7),(339.3,529.7),(340.7,656),(177.2,660.2))
def sc():
    T=c
    def ep(t,t0,t1,p,q,src=0.0,k=1.55,**kw): return fm(seq('epic',t-t0+src),t,t0,t1,p,q,k,**kw)
    def nm(b,M,hn=0,hc=0,s=30): plate(b,M,*HEAD,NICK,CLAN,s,hn,hc)
    def a0(t):                                               # hook: the character and his price
        f,M=ep(t,0,T(8),(1.0,0.5,0.5),(1.22,0.5,0.40)); b=to_img(flash(f,math.exp(-max(0,t-w(5))*9) if t>w(5) else 0)); nm(b,M); sign(b,t,w(4)-0.04,540,1165,'ПРОДАН','3 000 ₽',1.45); return b
    def a1(t): f,M=fm(seq('nb_town',t-T(8)),t,T(8),T(11),(1.15,0.5,0.45),(1.28,0.5,0.40),1.5); b=to_img(f); plate(b,M,0.505,0.222,NEWB,'',30); return b
    def a2(t): f,M=ep(t,T(11),T(15),(2.3,0.62,0.42),(1.05,0.5,0.45),3.0); b=to_img(f); nm(b,M); return b                 # he runs past and away
    def a3(t): return to_img(tube_wide(t,T(15),T(19),fit(seq('nb_field',t-T(15),1,28)),z=(1.0,1.16))[0])
    def a4(t): return to_img(still(g('train'),t,T(19),T(25),(1.0,0.5,0.5),(1.25,0.52,0.42),2.1)[0])
    def a5(t):
        a=seq('epic',t-T(25),60); return to_img(tube_close(t,T(25),T(34),fit(a[300:1110]),z=(1.0,1.18))[0])
    def a6(t): return to_img(still(g('deal'),t,T(34),T(40),(1.0,0.5,0.45),(1.22,0.52,0.60),1.9)[0])
    def a7(t):
        q1=(t-w(42))/0.55; q2=(t-w(44)-0.10)/0.45; im=ink(gen(g('note')),PAPER,((' логин:',q1*2,170),('gnomich',q1*2-1,205),(' пароль:',q2*2,170),('lineage2',q2*2-1,205))); f,M=photo(im,t,T(40),T(47),(1.35,0.45,0.42),(1.62,0.47,0.44),1.9); return to_img(f)
    def a8(t): f,M=still(g('deal'),t,T(47),T(50),(2.3,0.42,0.64),(2.05,0.40,0.63),2.1); b=to_img(f); sign(b,t,w(48)-0.02,540,470,'3 000 ₽','И ВСЁ',1.3); return b
    def a9(t): return to_img(still(g('away'),t,T(50),T(54),(1.55,0.44,0.62),(1.0,0.5,0.5),2.1)[0])
    def a10(t):                                              # the tube comes back to life
        p=min(1,max(0,(t-w(56))/0.35)); return to_img(tube_wide(t,T(54),T(59),fit(seq('nb_field',t-T(54),1,28)),z=(1.16,1.30),power=p)[0])
    def a11(t): f,M=fm(seq('nb_field',t-T(59),1,28),t,T(59),T(63),(1.0,0.5,0.5),(1.14,0.5,0.45),1.5); b=to_img(f); plate(b,M,0.505,0.222,NEWB,'',30); sign(b,t,w(61)-0.03,540,1190,'НОВИЧОК','1 УРОВЕНЬ',1.2); return b
    def a12(t): f,M=fm(seq('nb_wall',t-T(63)),t,T(63),T(65),(1.7,0.5,0.62),(1.45,0.5,0.50),1.45); return to_img(f)
    def a13(t): f,M=fm(seq('giran',t-T(65)),t,T(65),T(71),(1.0,0.5,0.5),(1.18,0.5,0.6),1.35); b=to_img(f); return b
    def a14(t): f,M=fm(seq('nb_town',t-T(71)),t,T(71),T(74)-0.02,(1.5,0.5,0.32),(2.1,0.5,0.28),1.35); return to_img(f)
    def a15(t): f,M=ep(t,T(74),T(77),(1.0,0.5,0.5),(1.35,0.5,0.40),1.0,1.6,shake=7*math.exp(-max(0,t-w(75))*7) if t>w(75) else 0); b=to_img(flash(f,math.exp(-(t-T(74))*10))); nm(b,M); return b
    def a16(t): f,M=ep(t,T(77),T(79),(2.35,0.5,0.28),(2.55,0.5,0.28),2.6,1.6); b=to_img(f); nm(b,M,hn=1 if t>w(77) else 0,s=40); return b
    def a17(t): f,M=still(SW,t,T(79),T(81),(1.0,0.5,0.45),(1.25,0.45,0.5),1.7); return to_img(flash(f,math.exp(-(t-T(79))*12)))
    def a18(t): f,M=ep(t,T(81),T(85),(2.0,0.5,0.30),(2.35,0.5,0.28),4.0,1.6); b=to_img(f); nm(b,M,hc=1 if t>w(83)-0.05 else 0,s=40); return b
    def a19(t):
        f,M=fm(seq('giran',t-T(85),50),t,T(85),T(90),(1.12,0.5,0.62),(1.3,0.5,0.66),1.3); b=to_img(f)
        chat(b,t,((w(87)-0.1,'Legolaz',(120,220,255),'о, Gnomich, здарова!'),(w(88),'xXx_Killer_xXx',(255,170,120),'привет, бро'),(w(89)+0.05,'Klubnichka',(255,150,200),'идёшь на рейд?')),1030,44); return b
    def a20(t): im=crt(g('empty'),Q,fit(seq('epic',t-T(90),120)[300:1110])); f,M=photo(im,t,T(90),T(95),(1.75,0.42,0.50),(1.15,0.5,0.5),2.5); return to_img(f)
    def a21(t): f,M=fm(seq('nb_town',t-T(95)),t,T(95),T(100),(1.25,0.5,0.35),(1.4,0.5,0.32),1.45); b=to_img(f); plate(b,M,0.505,0.222,NEWB,'',30); chat(b,t,((w(97)-0.05,NEWB,(150,220,150),'Привет',14),),1040,54); return b
    def a22(t):
        f,M=ep(t,T(100),T(106),(1.55,0.5,0.40),(2.0,0.5,0.34),5.0,1.6,shake=6*math.exp(-max(0,t-w(103))*6) if t>w(103) else 0); b=to_img(f); nm(b,M); chat(b,t,((T(100)-9,NEWB,(150,220,150),'Привет'),(w(103)-0.05,NICK,(255,150,90),'Чё надо, нуб?',22)),1040,54,t0=T(100)-9); return b
    def a23(t): return to_img(still(BAL,t,T(106),T(109),(1.0,0.5,0.5),(1.25,0.6,0.42),2.0)[0])
    def a24(t): a=dust(seq('epic',0.0,150),min(1,max(0,(t-w(110)+0.05)/(T(114)+0.12-w(110))))); f,M=fm(a,t,T(109),T(114),(1.35,0.5,0.40),(1.2,0.5,0.42),1.55,sat=0.75); b=to_img(f); plate(b,M,*HEAD,NICK,CLAN,30,a=1-ease((t-w(110))/0.6)); return b
    def a25(t): return out(ph('desk',t,T(114),T(124),scr('elf',t-T(114),0.6),(1.0,0.5,0.5),(1.022,0.5,0.45))[0])
    def a26(t): f,M=ph('side',t,T(124),T(132),scr('m_hills',t-T(124),4.0),(1.0,0.5,0.5),(1.06,0.5,0.42)); b=out(f); sign(b,t,w(130)-0.04,540,470,'НЕ','ПРОДАЁТСЯ',1.25); return b
    def a27(t): f,M=ep(t,T(132),v.AV0,(1.3,0.5,0.38),(1.0,0.5,0.45),6.0); b=to_img(f); nm(b,M); sign(b,t,w(135)-0.04,540,1165,'ПРОДАН ЗА','??? ₽',1.4); return b
    L=1400
    return [(0.0,a0,1480),(T(8),a1,L),(T(11),a2,L),(T(15),a3,420),(T(19),a4,L),(T(25),a5,262),(T(34),a6,L),(T(40),a7,505),(T(47),a8,L),(T(50),a9,L),(T(54),a10,420),(T(59),a11,1480),(T(63),a12,L),(T(65),a13,L),(T(71),a14,L),(T(74),a15,L),(T(77),a16,L),(T(79),a17,L),(T(81),a18,L),
            (T(85),a19,1400),(T(90),a20,L),(T(95),a21,1360),(T(100),a22,1360),(T(106),a23,L),(T(109),a24,L),(T(114),a25,L),(T(124),a26,1480),(T(132),a27,1480)]
setup(B,sc,KEY,0.60,clock=lambda t: 22*60+14 if t<c(54) else 23*60+48)
v.tops=((0.0,c(106),'2006'),(c(106),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f,M=fm(seq('epic',0.0,40),0,0,1,(1.12,0.5,0.47),(1.12,0.5,0.47),1.8); b=to_img(f); P=R.sign_img(1.35,'ПРОДАН','3 000 ₽'); put(b,P,540,330); return cover_text(b,(('ТЫ ПРОДАЛ',1310,D.CAPC,185),('СВОЕГО',1500,D.CAPC,185),('ПЕРСА',1690,AMB,240)))
if __name__=='__main__': main(cover_img)
