# l2m32 «Паровоз!» — somebody runs at the party with a whole floor of monsters behind him. Engine: ../../l2m30/b/kit4.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m30/b'))
from kit4 import *
import kit
KEY={'поздороваться','тридцать','мобов','паровоз','вздрогнул','круме','девять','спокойно','танк','хил','лучник','чаем','донышке','этаж','вам','падает','вас','жив','нет','лежит','сорян','рес','телефоне','спиной','убегал','водил'}
g=lambda n: B+'gen/'+n+'.jpg'; PR=lambda p,n: os.path.abspath(B+f'../../{p}/b/gen')+f'/{n}.jpg'; HAND=PR('l2m24','hand'); TOWER=PR('l2m29','tower'); Q=((466,469.6),(627.6,479.5),(619,611.6),(461.4,595.7))
@functools.lru_cache(maxsize=256)
def _party(hp,wd=640):
    """the party window: name, class colour, health"""
    s=42; lh=100; P=Image.new('RGBA',(wd,lh*len(hp)+28),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,wd-2,P.height-2),radius=16,fill=(12,10,10,226),outline=(150,112,74,255),width=3)
    for i,(n,q) in enumerate(hp):
        y=18+i*lh; c_=(247,242,232,255) if q>0 else (140,128,118,255); d.text((26,y+22),n,font=ui(s),fill=c_,anchor='lm'); d.text((wd-26,y+22),f'{q}%' if q>0 else 'мёртв',font=ui(30),fill=(255,138,46,255) if q>0 else (225,70,48,255),anchor='rm')
        d.rounded_rectangle((26,y+50,wd-26,y+68),radius=9,fill=(58,30,26,255)); x=26+(wd-52)*q/100
        if q>2: d.rounded_rectangle((26,y+50,x,y+68),radius=9,fill=(206,52,40,255))
    return P
def party(b,t,t0,hp,x=540,y=430): u=eout((t-t0)/0.2); put(b,_party(tuple((n,int(max(0,round(q)))) for n,q in hp)),x,y-40*(1-u),u)
def vcrop(a,cx,cy=0.5,z=1.0):
    """4:3 game frame -> vertical"""
    h,w_=a.shape[:2]; hh=h/z; ww=hh*9/16; x=min(max(cx*w_-ww/2,0),w_-ww); y=min(max(cy*h-hh/2,0),h-hh); s=H/hh; o=cv2.warpAffine(a,np.array([[s,0,-x*s],[0,s,-y*s]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); return cv2.addWeighted(o,1.5,cv2.GaussianBlur(o,(0,0),2.6),-0.5,0)
NINE=('Tank_Vasya','Hil_ne_spit','Legolaz','Klubnichka','Gnomich','xXx_Killer_xXx','BD_Masha','SWS_Petya','Ты')
def sc():
    T=c; st=lambda n,t,t0,t1,a,b_,k=2.0: still(n if '/' in n else g(n),t,t0,t1,a,b_,k)
    def sh(f,t,q,t1,a=12): return np.roll(f,(int(a*math.exp(-(t-q)*5)*math.sin(t*70)),int(a*math.exp(-(t-q)*5)*math.cos(t*83))),(0,1)) if q<=t<t1 else f
    def a0(t): return to_img(st('horde',t,0,T(6),(2.5,0.49,0.63),(1.75,0.49,0.58),2.4)[0])
    def a1(t):
        f,_=st('horde',t,T(6),T(10),(1.75,0.49,0.55),(1.0,0.5,0.5),2.4); b=to_img(f); q=int(round(30*ease((t-w(6))/(w(9)-w(6))))); sign(b,t,w(6),540,420,'ЗА НИМ',f'{max(1,q)}',1.35); return b
    def a2(t): f,_=st('loco',t,T(10),T(13),(1.0,0.5,0.5),(1.3,0.5,0.42),2.3); b=to_img(f); sign(b,t,w(12)-0.05,540,1230,'ПАРО','ВОЗ',1.5); return b
    def a3(t): return to_img(tube_close(t,T(13),T(18),fit(seq('pull',t-T(13),100)),z=(1.0,1.2))[0])
    def a4(t): f,_=fm(seq('cr_sit',t-T(18),8),t,T(18),T(24),(1.0,0.5,0.6),(1.25,0.5,0.75),2.1); b=to_img(f); sign(b,t,w(23)-0.05,540,400,'БАШНЯ','КРУМЫ',1.25); return b
    def a5(t):                                               # nine names, one after another
        f,_=fm(seq('cr_hall',t-T(24)),t,T(24),T(27),(1.0,0.5,0.6),(1.15,0.5,0.6),0.85); b=to_img(f); n=min(9,1+int(max(0,t-T(24))/0.085)); P=_party(tuple((q,100) for q in NINE[:n])); b.alpha_composite(P,(220,330)); return b
    def a6(t): f,_=fm(seq('cr_walk',t-T(27),14),t,T(27),T(29),(1.0,0.5,0.5),(1.12,0.5,0.55),1.8); return to_img(f)
    def a7(t): f,_=st(HAND,t,T(29),T(31),(1.0,0.5,0.5),(1.25,0.5,0.6),2.2); b=to_img(f); party(b,t,T(29),(('Танк',96),),y=300); return b
    def a8(t): f,_=st('yawn',t,T(31),T(33),(1.0,0.5,0.5),(1.22,0.52,0.42),2.2); b=to_img(f); party(b,t,T(31),(('Хил',100),),y=300); return b
    def a9(t): f,_=st('tea',t,T(33),T(38),(1.0,0.5,0.5),(1.5,0.72,0.68),1.9); b=to_img(f); party(b,t,T(33),(('Лучник',100),),y=300); return b
    def a10(t): f,_=fm(seq('cr_walk',t-T(38),40),t,T(38),T(44),(1.15,0.5,0.5),(1.35,0.5,0.55),1.3); b=to_img(f); chat(b,t,((T(38)+0.05,'Kruma_boy',(190,190,190),'продам С-шку, дёшево'),(T(38)+0.35,'Tank_Vasya',(120,220,255),'где лучник?')),1000,46,rows=3); return b
    def a11(t):
        f,_=st('loco',t,T(44),T(45),(1.35,0.5,0.42),(2.1,0.54,0.40),2.6); b=to_img(flash(sh(f,t,T(44),T(45),20),math.exp(-(t-T(44))*9)))
        chat(b,t,((T(38)-1,'Kruma_boy',(190,190,190),'продам С-шку, дёшево'),(T(38)-1,'Tank_Vasya',(120,220,255),'где лучник?'),(T(44)-0.01,'???',(255,110,70),'ПАРОВОЗ!')),1240,46,rows=3); return b
    def a12(t): return to_img(tube_close(t,T(45),T(53),fit(seq('pull',t-T(45),40)),z=(1.0,1.42))[0])                 # the real pull in Cruma, held

    def a14(t):
        f,_=st('horde',t,T(53),T(56),(2.7,0.49,0.62),(3.0,0.49,0.60),2.6); b=to_img(f); q=lerp(18,4,ease((t-T(53))/0.8)); party(b,t,T(53),(('Паровозик',q),),y=400); return b
    def a15(t): k=0.35+0.65*ease((t-T(56))/1.0); return to_img(st('eyes',t,T(56),T(59),(1.5,0.5,0.35),(1.2,0.5,0.40),2.2)[0]*k)
    def a16(t): f,_=st('horde',t,T(59),T(61),(1.9,0.5,0.40),(1.0,0.5,0.5),2.5); return to_img(sh(f,t,T(59),T(61),10))
    def a17(t): u=(t-T(61))/(T(68)-T(61)); f,_=st('loco',t,T(61),T(68),(1.0,0.5,0.5),(1.9,0.53,0.42),2.3); return to_img(np.roll(f,(int(6*u*math.sin(t*66)),int(6*u*math.cos(t*79))),(0,1)))
    def a18(t):
        d=max(0,t-w(70)); u=ease(d/0.35); a=np.asarray(gen(g('horde'))); f,M=still(g('horde'),t,T(68),T(71),(2.1,0.49,0.62),(2.5,0.49,0.62),2.5)
        if u>0: f=cv2.warpAffine(f,cv2.getRotationMatrix2D((540,1100),-14*u,1+0.25*u),(W,H),borderMode=cv2.BORDER_REFLECT); l=f.mean(2,keepdims=True); f=(l*u+f*(1-u))*(1-0.45*u)
        b=to_img(f); party(b,t,T(68)-1,(('Паровозик',4 if d<=0 else 0),),y=400); return b
    def a19(t): return to_img(st('eyes',t,T(71),T(74),(1.0,0.5,0.5),(1.12,0.5,0.45),2.3)[0])
    def a20(t): return to_img(st('eyes',t,T(74),T(78),(2.3,0.76,0.40),(3.0,0.80,0.40),2.6)[0])
    HP=lambda t: (('Танк',lerp(62,34,ease((t-T(78))/1.6))),('Хил',lerp(30,0,ease((t-T(78))/(w(83)-T(78)-0.1)))),('Лучник',100))
    def a21(t):
        if t<T(81): f,_=st(HAND,t,T(78),T(81),(1.5,0.5,0.62),(1.7,0.5,0.66),2.0)
        else: f,_=st('yawn',t,T(81),T(84),(1.15,0.52,0.42),(1.0,0.5,0.5),2.2); k=ease((t-w(82))/0.35); l=f.mean(2,keepdims=True); f=(f*(1-k)+l*k)*(1-0.4*k)
        b=to_img(f); party(b,t,T(78),HP(t),y=360); return b
    def dead(): return cv2.cvtColor(cv2.cvtColor(fit(fr('neph',296)),cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB)
    def a22(t): im=crt(g('mug'),Q,fit(dead())); return to_img(photo(im,t,T(84),T(88),(1.0,0.5,0.5),(1.3,0.6,0.42),2.4)[0])
    def a23(t): im=crt(g('mug'),Q,fit(dead())); f,_=photo(im,t,T(88),T(93),(2.3,0.70,0.43),(2.7,0.74,0.42),2.2); b=to_img(f); party(b,t,T(88)+0.05,(('Танк',12),('Хил',0),('Лучник',100 if t<w(92)-0.05 else 0)),y=400); return b
    C1=((w(101)-0.05,'Паровозик',(255,170,120),'Сорян, пацаны',26),(w(103)-0.05,'Паровозик',(255,170,120),'Рес есть?',22))
    def a24(t): f,_=fm(seq('cr_walk',(t-T(93))*0.6,30),t,T(93),T(105),(1.1,0.5,0.6),(1.3,0.5,0.65),1.25,sat=0.08); b=to_img(f); chat(b,t,((T(93)+0.1,'Tank_Vasya',(150,150,150),'…'),)+C1,1000,52,rows=3); return b
    def a25(t): y=2006+int(round(20*ease((t-T(105))/(w(107)-T(105))))); f,_=st(TOWER,t,T(105),T(108),(1.0,0.5,0.5),(1.18,0.5,0.55),1.6); return to_img(digits(f*0.8,t,str(y)))
    def a26(t): return out(ph('desk',t,T(108),T(112),scr('m_fight',t-T(108),1.0),(1.0,0.5,0.5),(1.022,0.5,0.45))[0])
    def a27(t): return out(ph('side',t,T(112),T(118),scr('m_hills',t-T(112),11.0),(1.0,0.5,0.5),(1.05,0.5,0.42))[0])
    def a28(t): return out(ph('side',t,T(118),T(124),scr('m_hills',t-T(112),11.0,(lerp(1.0,1.7,ease((t-T(118))/1.2)),0.5,0.52)),(1.5,0.5,0.40),(1.62,0.5,0.40))[0])
    def a29(t): return to_img(st('eyes',t,T(124),T(129),(1.0,0.5,0.5),(1.5,0.5,0.35),2.3)[0])
    def a30(t): f,_=st('horde',t,T(129),T(135),(1.0,0.5,0.5),(1.6,0.49,0.55),2.4); b=to_img(f); sign(b,t,w(134)-0.05,540,420,'УБЕГАЛ','?',1.35); return b
    def a31(t): f,_=st('loco',t,T(135),v.AV0,(1.0,0.5,0.5),(1.35,0.52,0.42),2.4); b=to_img(f); sign(b,t,w(138)-0.05,540,420,'ИЛИ','ВОДИЛ?',1.35); return b
    L=1400
    return [(0.0,a0,L),(T(6),a1,L),(T(10),a2,1480),(T(13),a3,262),(T(18),a4,L),(T(24),a5,1440),(T(27),a6,L),(T(29),a7,L),(T(31),a8,L),(T(33),a9,1500),(T(38),a10,1400),(T(44),a11,780),(T(45),a12,262),(T(53),a14,1500),(T(56),a15,L),(T(59),a16,L),(T(61),a17,L),(T(68),a18,1500),
            (T(71),a19,1450),(T(74),a20,L),(T(78),a21,L),(T(84),a22,1500),(T(88),a23,1500),(T(93),a24,1400),(T(105),a25,700),(T(108),a26,L),(T(112),a27,L),(T(118),a28,L),(T(124),a29,1450),(T(129),a30,L),(T(135),a31,L)]
setup(B,sc,KEY,0.60,clock=lambda t: 1*60+38 if t<c(105) else 20*60+26)
v.tops=((0.0,c(18),'2006'),(c(18),c(105),'БАШНЯ КРУМЫ'),(c(105),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f,M=still(g('horde'),0,0,1,(1.12,0.49,0.44),(1.12,0.49,0.44),3.0); return cover_text(to_img(f),(('ОН ВЕДЁТ',1450,D.CAPC,170),('ПАРОВОЗ!',1660,AMB,240)))
if __name__=='__main__': main(cover_img)
