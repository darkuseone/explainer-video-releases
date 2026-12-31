# l2m35 «Кто забрал меч?» — nine people, one sword, one setting nobody changed. No generated pictures. Engine: ../../l2m33/b/kit5.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m33/b'))
from kit5 import *
import kit; from kit5 import _party
KEY={'меч','девять','нет','часа','босса','падает','один','замолчали','настройку','первый','поднял','трогает','исчезает','чат','лучник','вышел','восемь','местом','молча','телефоне','автолут','выбираешь','сразу','землю','честно','тянется','забрал','хорошее'}
GX,GY=540,1010
def sc():
    T=c; L=1400
    def ground(t,t0,t1,p=(1.0,0.5,0.5),q=(1.12,0.5,0.52),k=2.6): return gv('dun',t,t0,t1,1+int((t-t0)*12)%24,0.50,p,q,k)[0]
    def sword(t,t0,t1,on=1.0,s=(230,270),p=(1.0,0.5,0.5),q=(1.12,0.5,0.52),born=None,k=2.6):
        f=ground(t,t0,t1,p,q,k); u=1.0
        if born is not None: u=ease((t-born)/0.22)
        f=beam(f,GX,GY+70,(0.85+0.15*math.sin(t*4))*on*u); b=to_img(flash(f,math.exp(-(t-born)*7) if born is not None and t>=born else 0)); sz=int(lerp(s[0],s[1],ease((t-t0)/(t1-t0)))); y=GY-(1-u)*420
        if on>0: drop(b,t,GX,y,sz//2*2,a=min(1,on)*(min(1,u*3)))
        return b
    def a0(t): return sword(t,0,T(4),born=0.0)
    def a1(t):
        f,_=g('cr_sit',t,T(4),T(7),7,(1.0,0.5,0.6),(1.12,0.5,0.62),2.2,0.4,30); b=to_img(f); n=min(9,1+int(max(0,t-T(4))/0.10)); P=_party(tuple((q,100) for q in NINE[:n])); b.alpha_composite(P,(220,330)); return b
    def a2(t): d=t-w(10); q=1-ease((t-w(10)+0.02)/0.16); return sword(t,T(7),T(13),on=q,s=(270,290),p=(1.12,0.5,0.52),q=(1.3,0.5,0.52))
    def bar(b,t,q): put(b,hud('Рейд-босс',int(round(q*200))),540,330)
    def a3(t): f,_=gv('drag',t,T(13),T(17),1,0.60,(1.06,0.5,0.47),(1.16,0.5,0.45),2.0,0.7); b=to_img(f); q=ease((t-T(13))/(T(20)-T(13))); bar(b,t,lerp(1.0,0.45,q)); return b
    def a4(t):
        f,_=gv('boss2',t,T(17),T(20),5,0.45,(1.0,0.5,0.5),(1.12,0.5,0.45),1.5,0.6); b=to_img(f); q=ease((t-T(13))/(T(20)-T(13))); bar(b,t,lerp(1.0,0.45,q)); sign(b,t,T(17)+0.02,540,1130,'ДВА','ЧАСА',1.3); return b
    def a5(t):
        q=ease((t-T(20))/(w(23)-T(20))); f,_=gv('boss',t,T(20),T(24),14,0.50,(1.04,0.5,0.48),(1.18,0.5,0.46),1.9,0.85); d=t-w(23); f=shook(f,t,w(23),26); b=to_img(flash(f,math.exp(-d*7) if d>=0 else 0)); bar(b,t,lerp(0.30,0.0,q)); return b
    def a6(t): return sword(t,T(24),T(29),born=w(28)-0.15)
    def a7(t): f=ground(t,T(29),T(33),(1.12,0.5,0.52),(1.12,0.5,0.52),2.0); b=to_img(beam(f,GX,GY+70)); drop(b,t,GX,GY,270); sign(b,t,w(29)-0.03,540,330,'МЕЧ','1',1.25,w(32)-0.05); sign(b,t,w(32)-0.04,540,330,'ЧЕЛОВЕК','9',1.25); return b
    def a8(t): return sword(t,T(33),T(38),s=(270,340),p=(1.12,0.5,0.52),q=(1.5,0.5,0.52),k=2.2)
    OLD=lambda: ((0,'Tank_Vasya',(120,220,255),'даааа!'),(0,'Legolaz',(150,235,150),'есть!!!'),(0,'Klubnichka',(255,170,210),'что упало??'))
    def a9(t): f,_=g('cr_sit',t,T(38),T(40),7,(1.12,0.5,0.62),(1.2,0.5,0.64),1.9,0.4,30); b=to_img(f); chat(b,t,OLD()+((T(38)+0.35,'',(150,150,150),'…'),),1120,46,rows=4,t0=T(38)-1); return b
    def crowd(t,t0,t1,on=1.0,p=(1.15,0.5,0.55),q=(1.4,0.5,0.52),sat=1.0,k=2.1):
        f,M=g('cr_sit',t,t0,t1,7,p,q,k,0.35,30,sat=sat); x,y=at(M,0.52,0.42); return f,M,x,y
    def a10(t):                                               # people stand around it and nobody moves
        f,M,x,y=crowd(t,T(40),T(47)); b=to_img(beam(f,x,y+60,0.9,70,760)); drop(b,t,x,y,190); return b
    OPT=('Кто первый поднял','Случайно','Случайно, со спойлом','По очереди','По очереди, со спойлом')
    def a11(t):
        f,_=g('cr_hall',t,T(47),T(57),3,(1.0,0.5,0.5),(1.12,0.5,0.45),0.40,0.12); b=to_img(f); u=eout((t-T(47)-0.05)/0.25); P,d=win(960,690,'Распределение добычи'); hot=t>=w(56)-0.05
        for i,s_ in enumerate(OPT):
            y=150+i*108; on=i==0; d.rounded_rectangle((34,y-42,926,y+42),radius=14,fill=(70,36,16,255) if on and hot else (30,23,19,255),outline=AMB+(255,) if on and hot else (92,70,52,255),width=4 if on and hot else 2); d.ellipse((62,y-17,96,y+17),outline=AMB+(255,),width=4)
            if on: d.ellipse((70,y-9,88,y+9),fill=AMB+(255,))
            d.text((126,y),s_,font=ui(42),fill=(250,246,238,255) if on else (176,160,142,255),anchor='lm')
        z=lerp(1.0,1.06,ease((t-T(47))/(T(64)-T(47)))); P=P.resize((int(960*z),int(690*z)),Image.BICUBIC); put(b,P,540,760+60*(1-u),u); return b
    def a12(t): f,M,x,y=crowd(t,T(57),T(64),p=(1.4,0.5,0.54),q=(1.7,0.51,0.53)); b=to_img(beam(f,x,y+60,0.9,80,820)); drop(b,t,x,y,230); sign(b,t,w(62)-0.05,540,330,'КТО ПЕРВЫЙ','ТОГО И МЕЧ',0.98); return b
    def a13(t): f,M,x,y=crowd(t,T(64),T(71),p=(1.2,0.5,0.52),q=(1.35,0.5,0.50)); b=to_img(beam(f,x,y+60,0.9,70,760)); drop(b,t,x,y,170); chat(b,t,((w(66)-0.05,'Tank_Vasya',(120,220,255),'Никто не трогает, сейчас решим',30),),330,46,rows=2,t0=T(64)+0.05); return b
    def a14(t): q=1-ease((t-w(74)-0.05)/0.14); return sword(t,T(71),T(75),on=q,s=(300,320),p=(1.3,0.5,0.52),q=(1.45,0.5,0.52))
    C2=lambda: ((0,'Klubnichka',(255,170,210),'что упало??'),(0,'Tank_Vasya',(120,220,255),'Никто не трогает, сейчас решим'),(w(81)-0.08,'',(255,120,84),'Legolaz вышел из игры.'))
    def a15(t): f,M,x,y=crowd(t,T(75),T(85),p=(1.15,0.5,0.55),q=(1.4,0.5,0.55),k=1.5); b=to_img(f); chat(b,t,C2(),560,50,wd=1000,rows=3,t0=0); return b
    def a16(t):
        f,_=g('cr_sit',t,T(85),T(92),7,(1.0,0.5,0.6),(1.1,0.5,0.62),1.7,0.25,30,sat=0.25); b=to_img(f); P=_party(tuple((n,-1 if n=='Legolaz' else 100) for n in NINE)); b.alpha_composite(P,(220,330)); return b
    def a17(t): f=ground(t,T(92),T(93),(1.3,0.5,0.52),(1.36,0.5,0.52),1.4); l=f.mean(2,keepdims=True); return to_img(f*0.3+l*0.7)
    def a18(t): return out(ph('desk',t,T(93),T(101),scr('p_field',t-T(93),6.3),(1.0,0.5,0.5),(1.05,0.5,0.45))[0])
    AU=lambda t,s_: scr('p_auto',0,s_)
    def a19(t): return out(ph('close',t,T(101),T(103),ring(AU(t,1.2),1519,462,(t-w(102)+0.05)/0.35,120,62),(1.0,0.5,0.5),(1.22,0.72,0.47))[0])
    def a20(t): return out(ph('close',t,T(103),T(108),ring(AU(t,4.0),1130,472,(t-w(106))/0.4,140,66),(1.0,0.5,0.5),(1.16,0.42,0.48))[0])
    def a21(t): a=AU(t,4.0).copy(); n=ease((t-w(110)+0.1)/0.7); x=int(lerp(532,1190,n)); (cv2.line(a,(532,236),(x,236),AMB,6,cv2.LINE_AA) if n>0.01 else None); return out(ph('close',t,T(108),T(114),a,(1.16,0.42,0.44),(1.42,0.44,0.41))[0])
    def a22(t): return out(ph('right',t,T(114),T(116),AU(t,4.0),(1.0,0.5,0.5),(1.04,0.5,0.45))[0])
    def a23(t): return out(ph('close',t,T(116),T(122),scr('p_field',(t-T(116))*0.8,8.7),(1.05,0.4,0.5),(1.42,0.55,0.50))[0])
    def a24(t): return out(ph('desk',t,T(122),T(125),scr('p_field',(t-T(122))*1.6,13.4),(1.25,0.5,0.40),(1.45,0.5,0.40))[0])
    def a25(t): f,_=g('red_boss',t,T(125),v.AV0,158,(1.0,0.55,0.4),(1.3,0.6,0.42),2.4); b=to_img(f); sign(b,t,w(130)-0.05,540,400,'КТО ЗАБРАЛ','МЕЧ?',1.2); return b
    return [(0.0,a0,L),(T(4),a1,1440),(T(7),a2,L),(T(13),a3,L),(T(17),a4,L),(T(20),a5,L),(T(24),a6,L),(T(29),a7,L),(T(33),a8,L),(T(38),a9,1440),(T(40),a10,1500),(T(47),a11,L),(T(57),a12,1500),(T(64),a13,1500),(T(71),a14,L),(T(75),a15,L),
            (T(85),a16,1440),(T(92),a17,L),(T(93),a18,L),(T(101),a19,1540),(T(103),a20,1540),(T(108),a21,1600),(T(114),a22,L),(T(116),a23,1560),(T(122),a24,L),(T(125),a25,L)]
setup(B,sc,KEY,0.60,clock=lambda t: 23*60+40)
v.tops=((0.0,c(13),'ОДИН МЕЧ'),(c(13),c(93),'2006'),(c(93),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f,M=gv('dun',0,0,1,10,0.50,(1.1,0.5,0.52),(1.1,0.5,0.52),2.8); b=to_img(beam(f,540,960,1.0,110,900)); drop(b,0,540,880,400,'Меч'); return cover_text(b,(('КТО',1330,D.CAPC,190),('ЗАБРАЛ',1510,D.CAPC,200),('МЕЧ?',1710,AMB,250)))
if __name__=='__main__': main(cover_img)
