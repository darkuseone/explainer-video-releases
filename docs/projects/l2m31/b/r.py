# l2m31 «Он вынес клан за одну ночь» — the clan warehouse only the leader can open. Engine: ../../l2m30/b/kit4.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m30/b'))
from kit4 import *
import kit
KEY={'сто','один','взламывать','склад','любой','клан-лидер','несёшь','ресы','адену','меч','клан','тихо','всё','лидер','лидера','пустой','ночь','стрелу','забыл','пошутил','стало','телефоне','кармане','моём','простил'}
g=lambda n: B+'gen/'+n+'.jpg'; GT=os.path.abspath(B+'../../l2m29/b/gen')+'/gates.jpg'; POC=os.path.abspath(B+'../../l2m22/b/gen')+'/pocket.jpg'
Q=((358,449.6),(629.6,460.6),(629.6,699.8),(356.8,664)); LD='ClanLider'
def sc():
    T=c; st=lambda n,t,t0,t1,a,b_,k=2.0: still(n if '/' in n else g(n),t,t0,t1,a,b_,k)
    def rd(t,t0,t1,p,q,src=0.0,k=1.25,**kw): f,M=fm(seq('rider',t-t0+src),t,t0,t1,p,q,k,**kw); return f,M
    def nm(b,M,hn=0,s=34): plate(b,M,0.497,0.148,LD,'SilverAxe',s,hn,0)
    def a0(t): f,M=fm(seq('crowd',t),t,0,T(5),(1.0,0.5,0.6),(1.18,0.5,0.55),1.15); b=to_img(f); sign(b,t,w(1)-0.05,540,420,'100 ЧЕЛОВЕК','3 ГОДА',1.15); return b
    def a1(t): return to_img(st('thief',t,T(5),T(9),(1.45,0.45,0.60),(1.12,0.5,0.52),2.3)[0])
    def a2(t): return to_img(st(GT,t,T(9),T(18),(1.0,0.5,0.5),(1.45,0.5,0.62),2.0)[0])
    def a3(t): f,M=st('full',t,T(18),T(27),(1.0,0.5,0.5),(1.22,0.5,0.45),2.4); b=to_img(f); sign(b,t,w(25)-0.03,540,430,'ОБЩИЙ','СКЛАД',1.35); return b
    def a4(t): f,M=st('give',t,T(27),T(31),(1.0,0.5,0.5),(1.18,0.5,0.55),2.1); b=to_img(f); sign(b,t,w(27)+0.05,540,400,'ПОЛОЖИТЬ —','ЛЮБОЙ',1.12); return b
    def a5(t):
        z=(1.0,0.5,0.5) if t<w(34)-0.05 else (1.55,0.5,0.24); f,M=rd(t,T(31),T(36),z,(z[0]*1.08,z[1],z[2]),shake=5*math.exp(-max(0,t-w(35))*7) if t>w(35) else 0); b=to_img(f); nm(b,M,1 if t>w(35) else 0); sign(b,t,w(34)-0.05,540,1180,'ЗАБРАТЬ —','ЛИДЕР',1.2); return b
    def a6(t): f,M=fm(seq('nb_field',t-T(36),1,28),t,T(36),T(39),(1.0,0.5,0.5),(1.12,0.5,0.5),1.5); b=to_img(f); plate(b,M,0.505,0.222,'Gnomich','SilverAxe',30); return b
    def a7(t): return to_img(st('full',t,T(39),T(40),(2.1,0.22,0.70),(2.25,0.22,0.68),2.7)[0])
    def a8(t): return to_img(st('full',t,T(40),T(41),(2.6,0.84,0.50),(2.8,0.84,0.52),2.6)[0])
    def a9(t): return to_img(st('give',t,T(41),T(44),(1.9,0.52,0.45),(1.65,0.55,0.55),2.3)[0])
    def a10(t): return to_img(tube_close(t,T(44),T(54),fit(seq('raid2',t-T(44))),z=(1.0,1.18))[0])
    def cg(b,t,lines,t0): chat(b,t,lines,980,50,rows=3,t0=t0)
    def a11(t): im=crt(g('morning'),Q,fit(seq('dun',t-T(54)))); return to_img(photo(im,t,T(54),T(59),(1.0,0.5,0.5),(1.18,0.62,0.45),1.35)[0])
    def bg(t,t0,t1,p,q): return fm(seq('nb_wall',0.0),t,t0,t1,p,q,1.0,sat=0.55)
    def quiet(t):                                            # the empty clan chat, only the cursor blinks
        f,M=bg(t,T(59),T(64),(1.2,0.5,0.4),(1.3,0.5,0.4)); b=to_img(f); cg(b,t,((T(59)-9,'',(1,1,1),'|' if int(t*2.4)%2 else ' '),),T(59)-9); return b
    L1=((w(67)-0.05,'Klubnichka',(255,150,200),'Пацаны, а где всё?',26),(w(74)-0.05,'Legolaz',(120,220,255),'А где лидер?',24))
    def a13(t): f,M=bg(t,T(64),T(77),(1.3,0.5,0.4),(1.5,0.5,0.4)); b=to_img(f); cg(b,t,((T(59)-9,'',(1,1,1),' '),)+L1,T(59)-9); return b
    def a14(t): return to_img(st('table',t,T(77),T(80),(1.9,0.58,0.42),(1.65,0.55,0.45),2.8)[0])
    def a15(t): f,M=st('bare',t,T(80),T(83),(1.0,0.5,0.5),(1.12,0.5,0.45),2.8); return to_img(f)
    def a16(t):                                              # everybody fades out of the battle, one stays
        k=ease((t-w(85))/(T(87)-w(85))); f,M=fm(seq('crowd',t-T(83),60),t,T(83),T(87),(1.18,0.5,0.6),(1.0,0.5,0.55),1.15,sat=1-k); return to_img(f*(1-0.55*k))
    def a17(t): return to_img(st('thief',t,T(87),T(90),(1.0,0.5,0.5),(1.25,0.45,0.45),2.4)[0])
    def a18(t): return to_img(st('bare',t,T(90),T(95),(1.25,0.5,0.45),(1.7,0.5,0.62),2.8)[0])
    def a19(t): return to_img(st('arrow',t,T(95),T(98),(1.0,0.5,0.5),(1.35,0.52,0.60),2.4)[0])
    def a20(t):
        z=(1.9,0.40,0.62) if t<w(101)-0.05 else (2.3,0.68,0.60); f,M=st('arrow',t,T(98),T(104),z,(z[0]*1.1,z[1],z[2]),2.5); b=to_img(f); sign(b,t,w(100)-0.05,540,480,'ЗАБЫЛ','?',1.2,w(103)-0.05); sign(b,t,w(103)-0.05,540,480,'ПОШУТИЛ','?',1.2); return b
    def a21(t):
        f,M=st('table',t,T(104),T(109),(1.0,0.5,0.5),(1.18,0.52,0.45),2.6); b=to_img(f); d=(w(108)-T(104)-0.25)/6; C_=(205,170,130)
        chat(b,t,tuple((T(104)+0.10+i*d,'',C_,n+' вышел из клана') for i,n in enumerate(('Legolaz','xXx_Killer_xXx','Klubnichka','Tank_Vasya','Gnomich','Hil_ne_spit')))+((w(108)-0.02,'',(255,120,80),'Клан распущен'),),640,42,rows=5,t0=T(104)); return b
    def a22(t):
        y=2006+int(round(20*ease((t-T(109))/(w(111)-T(109))))); f,_=tube_wide(t,T(109),T(112),fit(seq('hall',t-T(109))),z=(1.05,1.12)); return to_img(digits(f,t,str(y)))
    def a23(t): return out(ph('desk',t,T(112),T(116),scr('elf',t-T(112),1.6),(1.0,0.5,0.5),(1.022,0.5,0.45))[0])
    def a24(t): g_=scr('m_inv',t-T(116),1.0,(lerp(1.0,1.30,ease((t-w(119))/1.0)),0.62,0.5)); return out(ph('side',t,T(116),T(125),g_,(1.0,0.5,0.5),(1.07,0.5,0.42))[0])
    def a25(t): f,M=still(POC,t,T(125),T(130),(1.0,0.5,0.5),(1.35,0.58,0.42),2.0); b=to_img(f); sign(b,t,w(126)-0.04,540,430,'В МОЁМ','КАРМАНЕ',1.25); return b
    def a26(t): f,M=rd(t,T(130),v.AV0,(1.75,0.5,0.20),(2.1,0.5,0.19),4.0); b=to_img(f); sign(b,t,w(134)-0.04,540,1170,'ПРОСТИЛ','БЫ?',1.35); return b
    L=1400
    return [(0.0,a0,L),(T(5),a1,L),(T(9),a2,L),(T(18),a3,L),(T(27),a4,L),(T(31),a5,1480),(T(36),a6,L),(T(39),a7,640),(T(40),a8,640),(T(41),a9,1500),(T(44),a10,262),(T(54),a11,1500),(T(59),quiet,1400),(T(64),a13,1400),(T(77),a14,L),(T(80),a15,L),(T(83),a16,L),(T(87),a17,L),
            (T(90),a18,L),(T(95),a19,L),(T(98),a20,L),(T(104),a21,L),(T(109),a22,700),(T(112),a23,L),(T(116),a24,L),(T(125),a25,L),(T(130),a26,1480)]
setup(B,sc,KEY,0.60,clock=lambda t: 3*60+12 if t<c(109) else 20*60+26)
v.tops=((0.0,c(18),'2006'),(c(18),c(54),'СКЛАД КЛАНА'),(c(54),c(109),'2006, УТРО'),(c(109),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f,M=still(g('thief'),0,0,1,(1.18,0.45,0.50),(1.18,0.45,0.50),2.9); return cover_text(to_img(f),(('ВЫНЕС КЛАН',1330,D.CAPC,175),('ЗА ОДНУ',1500,D.CAPC,175),('НОЧЬ',1690,AMB,250)))
if __name__=='__main__': main(cover_img)
