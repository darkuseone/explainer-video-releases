# l2m34 «Забыл один ноль» — a sword for five millions instead of fifty. No generated pictures. Engine: ../../l2m33/b/kit5.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m33/b'))
from kit5 import *
import kit
KEY={'ноль','меч','полгода','гиран','землю','пятьдесят','миллионов','цену','рябит','семь','довольный','продано','спрос','сумку','пять','ошибку','верни','ошибся','нет','телефона','купить','точно','десять','тысяч','семьсот','тридцать','шесть','да','цифры','дорогой'}
@functools.lru_cache(maxsize=64)
def _shop(txt,cur,on):
    P,d=win(940,520,'Личная лавка: продажа'); P.alpha_composite(icon(150),(40,118)); d.text((236,165),'Меч +7',font=ui(46),fill=(255,206,150,255),anchor='lm'); d.text((236,232),'Цена, аден:',font=ui(34),fill=(190,164,132,255),anchor='lm')
    d.rounded_rectangle((40,300,900,392),radius=12,fill=(4,4,5,255),outline=(255,138,46,255),width=3); d.text((64,346),txt+('|' if cur else ''),font=ui(58),fill=(250,246,238,255),anchor='lm'); button(d,(40,418,470,494),'Начать продажу',on); button(d,(490,418,900,494),'Отмена'); return P
def shop(b,t,t0,txt,y=760,on=0,a=1.0): u=eout((t-t0)/0.2); put(b,_shop(txt,int(t*4)%2,on),540,y+50*(1-u),u*a)
def sc():
    T=c; L=1400
    def a0(t):                                                # the price loses its last zero
        f,_=g('seat',t,0,T(4),1,(1.25,0.35,0.52),(1.55,0.30,0.50),2.0); b=to_img(f); d=t-w(3); money(b,'50 000 000' if d<0 else '5 000 000',420,190,AMB if d<0 else (232,72,46))
        if 0<=d<0.7: T0=D.text_img('0',D.LORA(190),AMB+(255,),shadow=0.9,pad=30,spacing=2).rotate(-160*d,expand=True); put(b,T0,900+120*d,420+1900*d*d,1-d/0.7)
        return b
    def a1(t): f,_=g('red_boss',t,T(4),T(10),150,(1.1,0.55,0.4),(1.4,0.66,0.45),2.3); return to_img(f)
    def a2(t): f,_=gv('mobs',t,T(10),T(14),1,0.45,(1.0,0.5,0.5),(1.15,0.5,0.5),2.2); b=to_img(f); sign(b,t,w(12)-0.05,540,400,'КОПИЛ','ПОЛГОДА',1.2); return b
    def a3(t): return to_img(g('seat',t,T(14),T(20),1,(1.0,0.5,0.5),(1.18,0.5,0.52),1.9)[0])
    def a4(t):
        f,M=g('seat',t,T(20),T(28),40,(1.35,0.28,0.52),(1.6,0.24,0.50),2.0); b=to_img(f); d=t-(w(26)-0.05)
        if d>=0: X_,Y_=at(M,0.225,0.345); u=back(d/0.28); P=_tag(); P=R.scaled(P,max(0.3,u)) if abs(u-1)>0.005 else P; put(b,P,max(300,X_),Y_,min(1,d/0.1))
        return b
    def a5(t): f,_=g('giran',t,T(28),T(33),10,(1.2,0.5,0.6),(1.0,0.5,0.5),0.75); b=to_img(f); d=t-(w(31)-0.05); (money(b,'50 000 000',640,lerp(260,200,eout(d/0.25)),AMB,min(1,d/0.1)) if d>=0 else None); return b
    def typed(t):
        n=sum(t>=w(i)-0.03 for i in (35,36,37,38)); n+=sum(t>=w(40)+0.28*k for k in range(3)) if n==4 else 0; return '5'+'0'*(n-1) if n else ''
    def a6(t): f,_=g('seat',t,T(33),T(39),60,(1.5,0.26,0.45),(1.6,0.26,0.45),0.8); b=to_img(f); shop(b,t,T(33),typed(t)); return b
    def a7(t):                                                # the zeros swim before the eyes
        f,_=g('seat',t,T(39),T(50),60,(1.6,0.26,0.45),(1.7,0.26,0.45),0.8); b=to_img(f); s_=typed(t); u=ease((t-T(39))/0.5); z=lerp(1.0,1.65,u); P=_shop(s_,int(t*4)%2,0); P=P.resize((int(P.width*z),int(P.height*z)),Image.BICUBIC); q=ease((t-w(43))/0.5)*(1-ease((t-w(46))/0.6)); o=int(34*q*math.sin(t*6))
        x=lerp(540,760,u); put(b,P,x-o,780+o//3); (put(b,P,x+o,780-o//3,0.45) if q>0.02 else None); return b
    def a8(t):
        if t<w(51)-0.02: f,_=g('seat',t,T(50),T(53),60,(1.7,0.26,0.45),(1.7,0.26,0.45),0.8); b=to_img(f); shop(b,t,0,'5000000',on=1); return b
        return to_img(g('seat',t,w(51),T(53),80,(1.9,0.24,0.44),(2.3,0.24,0.41),2.1)[0])
    def a9(t):
        f,_=g('seat',t,T(53),T(57),100,(1.3,0.3,0.52),(1.4,0.3,0.52),1.7); d=t-w(55); b=to_img(flash(shook(f,t,w(55)),math.exp(-d*7) if d>=0 else 0)); sign(b,t,w(55)-0.03,540,430,'МЕЧ +7','ПРОДАН',1.45); return b
    def a10(t): return to_img(g('rider',t,T(57),T(63),10,(1.5,0.50,0.27),(2.0,0.50,0.24),1.6)[0])
    def a11(t):
        f,_=g('giran',t,T(63),T(69),40,(1.3,0.4,0.6),(1.4,0.4,0.6),0.55); b=to_img(f); u=eout((t-T(63)-0.05)/0.25); P,d=win(860,330,'Сумка'); a=Image.open(S5+'p_inv/f0060.jpg').convert('RGB').crop((876,118,982,224)).resize((160,160),Image.LANCZOS); P.paste(a,(40,126)); d.text((230,166),'Адена',font=ui(42),fill=(190,164,132,255),anchor='lm')
        s_='5 000 000' if t>=w(67)-0.05 else '…'; d.text((230,240),s_,font=ui(82),fill=(255,170,90,255),anchor='lm'); put(b,P,540,760+50*(1-u),u); return b
    def a12(t):
        f,_=g('giran',t,T(69),T(72),60,(1.4,0.4,0.6),(1.5,0.4,0.6),0.45); b=to_img(shook(f,t,w(71),22)); money(b,'50 000 000',560,190,D.CAPC,0.9,(t-w(70))/0.25)
        if t>=w(71)-0.03: money(b,'5 000 000',840,lerp(300,215,eout((t-w(71))/0.2)),(236,78,48))
        return b
    def a13(t): return to_img(g('giran',t,T(72),T(77),20,(1.15,0.58,0.72),(1.4,0.58,0.70),1.6)[0])
    TG=((0.17,0.10,'48 000 000'),(0.62,0.075,'52 000 000'),(0.80,0.33,'50 000 000'),(0.40,0.47,'5 000 000'),(0.20,0.62,'49 000 000'))
    def a14(t):                                               # walking from shop to shop
        f,M=g('giran',t,T(77),T(89),30,(1.0,0.5,0.5),(1.45,0.42,0.47),1.25); b=to_img(f)
        for i,(x,y,s_) in enumerate(TG):
            d=t-(w(82)+0.18*i)
            if d<0: continue
            X_,Y_=at(M,x,y); hot=i==3 and t>=w(87)-0.05; P=_price(s_,hot); z=back(d/0.25)*(1.25 if hot else 1); P=R.scaled(P,max(0.3,z)); put(b,P,X_,Y_,min(1,d/0.1)*(0.35 if t>=w(87)-0.05 and i!=3 else 1))
        return b
    CH=lambda: ((w(92)-0.05,'Ты',(255,206,150),'Брат, верни, я ошибся!',22),(w(99)-0.05,'Skupshik',(120,220,255),'А я нет',14))
    def a15(t): f,_=g('seat',t,T(89),T(96),100,(1.35,0.28,0.50),(1.6,0.26,0.47),1.6); b=to_img(f); chat(b,t,CH(),1130,50,rows=2,t0=T(89)+0.05); return b
    def a16(t): f,M=g('red_boss',t,T(96),T(102),162,(1.15,0.55,0.4),(1.45,0.62,0.42),2.3); b=to_img(f); plate(b,M,0.50,0.225,'Skupshik','',22); chat(b,t,CH(),1130,50,rows=2,t0=0); return b
    def a17(t): y=2006+int(round(20*ease((t-T(102))/(w(104)-T(102))))); f,_=g('seat',t,T(102),T(105),1,(1.0,0.5,0.5),(1.12,0.5,0.5),0.75); return to_img(digits(f,t,str(y)))
    def a18(t): return out(ph('right',t,T(105),T(110),scr('p_merch',t-T(105),3.6),(1.0,0.5,0.5),(1.06,0.52,0.43))[0])
    BUY=lambda t: scr('p_buy',0,float(np.interp(t,(T(110),T(112),w(113)+0.25),(6.6,10.2,11.6))))
    def a19(t): return out(ph('desk',t,T(110),T(112),BUY(t),(1.45,0.66,0.42),(1.55,0.68,0.42))[0])
    def a20(t): return out(ph('desk',t,T(110),T(114),ring(BUY(t),1725,822,(t-w(112))/0.35,130,70),(1.45,0.66,0.42),(1.75,0.76,0.43))[0])
    ASK=lambda : scr('p_buy',0,12.52)
    def a21(t): return out(ph('close',t,T(114),T(119),ASK(),(1.0,0.5,0.5),(1.12,0.47,0.52))[0])
    def a22(t): return out(ph('close',t,T(119),T(126),ring(ASK(),1192,405,(t-w(120))/0.4,82,36),(1.25,0.46,0.52),(1.62,0.55,0.51))[0])
    def a23(t):
        a=ring(ASK(),855,530,(t-w(126))/0.25,140,58); a=ring(a,1142,530,(t-w(128))/0.25,140,58); return out(ph('close',t,T(126),T(129),a,(1.3,0.44,0.55),(1.36,0.44,0.56))[0])
    def a24(t): return out(ph('close',t,T(129),T(139),count(ASK(),t),(1.62,0.55,0.51),(1.85,0.60,0.505))[0])
    XS=(1160,1174,1199,1213,1227)
    def count(a,t):                                           # five digits, counted one by one
        n=sum(t>=w(135)+0.17*k for k in range(5)); a=a.copy()
        if n: x=XS[n-1]; cv2.line(a,(1150,424),(x+7,424),AMB,5,cv2.LINE_AA)
        return a
    def a25(t): f,_=g('seat',t,T(139),v.AV0,1,(1.25,0.35,0.52),(1.0,0.5,0.5),1.9); b=to_img(f); sign(b,t,w(146)-0.05,540,400,'САМЫЙ ДОРОГОЙ','НОЛЬ?',1.0); return b
    return [(0.0,a0,L),(T(4),a1,L),(T(10),a2,L),(T(14),a3,L),(T(20),a4,L),(T(28),a5,L),(T(33),a6,L),(T(39),a7,L),(T(50),a8,L),(T(53),a9,L),(T(57),a10,L),(T(63),a11,L),(T(69),a12,L),(T(72),a13,L),(T(77),a14,L),(T(89),a15,1440),(T(96),a16,1440),
            (T(102),a17,700),(T(105),a18,L),(T(110),a19,L),(T(112),a20,L),(T(114),a21,1520),(T(119),a22,1560),(T(126),a23,1560),(T(129),a24,1620),(T(139),a25,L)]
@functools.lru_cache(None)
def _tag():
    f=ui(44); s_='Меч +7'; P=Image.new('RGBA',(520,170),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((3,3,516,150),radius=16,fill=(16,11,12,238),outline=(196,150,214,255),width=4); d.text((150,48),'<Лавка: продажа>',font=ui(30),fill=(206,170,224,255),anchor='lm'); d.text((150,102),s_,font=f,fill=(250,246,238,255),anchor='lm'); i=icon(100); P.alpha_composite(i,(20,17)); return P
@functools.lru_cache(maxsize=16)
def _price(s_,hot):
    f=ui(38); w_=int(f.getlength(s_))+50; P=Image.new('RGBA',(w_,74),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((2,2,w_-3,71),radius=12,fill=(196,60,20,250) if hot else (16,11,12,232),outline=AMB+(255,) if hot else (196,150,214,255),width=4); d.text((w_/2,37),s_,font=f,fill=(255,250,240,255),anchor='mm'); return P
setup(B,sc,KEY,0.60,clock=lambda t: 21*60+10)
v.tops=((0.0,c(14),'ОДИН НОЛЬ'),(c(14),c(102),'2006, ГИРАН'),(c(102),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f,M=g('seat',0,0,1,1,(1.45,0.27,0.46),(1.45,0.27,0.46),2.4); a=np.asarray(to_img(f).convert('RGB')).astype(np.float32); k=1-0.75*np.clip((np.arange(H)-1050)/330,0,1)[:,None,None]; b=Image.fromarray((a*k).astype(np.uint8)).convert('RGBA')
    return cover_text(b,(('ЗАБЫЛ',1340,D.CAPC,190),('ОДИН НОЛЬ',1520,AMB,200),('И ПОТЕРЯЛ МЕЧ',1690,D.CAPC,110)))
if __name__=='__main__': main(cover_img)
