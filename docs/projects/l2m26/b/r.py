# l2m26 «Не бери трубку!» — dial-up, a second telephone in the kitchen and a boss that almost fell. Engine: kit.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys,math,functools
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,B)
from kit import *
import kit
KEY={'трубку','проводу','дозвонится','ночь','подземелье','босс','лёг','второй','свете','щелчок','шипение','потеряно','ушла','лежишь','счёт','телефоне','телефон','живёт'}
def clk(t): return 23*60+40 if t<c(21) else 2*60+14 if t<c(55) else 7*60+12 if t<c(68) else 2*60+14 if c(76)<=t<c(84) else 20*60+26

def leds(f,M,t,on):
    """modem lamps: on(i) 0..1 brightness of the i-th lamp"""
    for i,(x,y) in enumerate(((485,743),(485,770),(485,794),(485,820))):
        X,Y=pt(M,x,y); k=on(i); s=M[0,0]*2
        yy,xx=np.mgrid[0:H,0:W][0:2] if False else _grid(); r2=((xx-X)**2+(yy-Y)**2)/(s*s)
        f*=(1-(1-min(1,k))*0.93*np.exp(-r2/60.0))[...,None]; f+=(np.exp(-r2/40.0)*0.5+np.exp(-r2/900.0)*0.05)[...,None]*np.array((0.15,1.0,0.12),np.float32)*k
    return f
@functools.lru_cache(None)
def _grid(): a=np.mgrid[0:H,0:W].astype(np.float32); return a[0],a[1]
def blink(t,i): return 1.0 if (0.5+0.5*math.sin(t*(17+i*5.3)+i*2.1)+0.3*math.sin(t*41+i))>0.42 else 0.1

@functools.lru_cache(None)
def bill_img():
    """our own print on the blank sheet of the photo (no real operator, no amounts)"""
    im=gen(B+'gen/bill.jpg').copy(); cw,ch=1400,520; P=Image.new('RGB',(cw,ch),(255,255,255)); d=ImageDraw.Draw(P); ink=(40,34,30)
    d.text((215,34),'СЧЁТ ЗА ТЕЛЕФОН',font=D.LORA(98),fill=ink); d.line((70,176,1330,176),fill=ink,width=5)
    for i,s in enumerate(('интернет, ночь','интернет, снова ночь','интернет, опять ночь')): d.text((420,190+i*58),s,font=D.MONO(48),fill=ink)
    d.text((520,376),'ИТОГО: ОЙ',font=D.MONOB(96),fill=(196,40,24))
    q=np.array([(88,780),(505,833),(481,954),(25,884)],np.float32)*2; M=cv2.getPerspectiveTransform(np.array([(0,0),(cw,0),(cw,ch),(0,ch)],np.float32),q)
    T=cv2.warpPerspective(np.asarray(P),M,im.size,flags=cv2.INTER_AREA,borderValue=(255,255,255)).astype(np.float32)/255
    a=np.asarray(im).astype(np.float32); sm=cv2.GaussianBlur(a,(0,0),3); sat=sm.max(2)-sm.min(2); paper=np.clip((sm.mean(2)-95)/40,0,1)*np.clip((95-sat)/25,0,1)
    return Image.fromarray(np.clip(a*(1-paper[...,None]*(1-T)),0,255).astype(np.uint8))
@functools.lru_cache(maxsize=4)
def noise(k): r=np.random.RandomState(k); n=cv2.resize(r.rand(225,300).astype(np.float32),(1200,900),interpolation=cv2.INTER_NEAREST); return (n**1.6*190).astype(np.uint8)
def fit(g): return cv2.resize(g[:,(g.shape[1]-g.shape[0]*4//3)//2:][:,:g.shape[0]*4//3],(1200,900),interpolation=cv2.INTER_CUBIC)       # 4:3 centre of the PC window
def hiss(g,t,k):
    n=noise(int(t*25)%7)[...,None].repeat(3,2); r=int(120*math.sin(t*60)); g=np.roll(g,r,1); return np.clip(g*(1-k)+n*k,0,255).astype(np.uint8)
def grey(g,k=0.45): m=g.mean(2,keepdims=True); return np.clip((m*0.8+g*0.2)*k*1.6,0,255).astype(np.uint8)
def dialog(g,l1,l2,btn,p=1.0):
    im=Image.fromarray(g); d=ImageDraw.Draw(im); ww,hh=int(820*p),int(330*p); x,y=600-ww//2,440-hh//2
    d.rectangle((x-4,y-4,x+ww+4,y+hh+4),fill=(150,120,70)); d.rectangle((x,y,x+ww,y+hh),fill=(20,19,24))
    if p>0.95:
        d.text((600,y+76),l1,font=D.LORA(66),fill=(240,232,215),anchor='mm'); d.text((600,y+156),l2,font=D.LORA(66),fill=(255,150,70),anchor='mm')
        d.rectangle((490,y+224,710,y+294),fill=(52,46,44),outline=(150,120,70),width=3); d.text((600,y+258),btn,font=D.MONOB(38),fill=(235,226,208),anchor='mm')
    return np.asarray(im)

def sc():
    T=lambda i:c(i); t41=w(41)-0.03
    def a0(t): im,M=push('phone',t,0,T(5),(1.0,0.5,0.5),(1.32,0.30,0.55)); return to_img(shot(im,M,1.25))
    def a1(t): f,_=tube_wide(t,T(5),T(10),fit(seq('hero',t-T(5)))); return to_img(f)
    def a2(t): im,M=push('socket',t,T(10),T(13),(1.05,0.45,0.5),(1.35,0.45,0.55)); return to_img(leds(shot(im,M,1.5),M,t,lambda i:blink(t,i)))
    def a3(t): f,_=tube_close(t,T(13),T(17),fit(seq('mobs',t-T(13)))); return to_img(f)
    def a4(t):
        im,M=push('phone',t,T(17),T(21),(1.45,0.22,0.55),(1.65,0.25,0.55)); b=to_img(shot(im,M,1.35)); x,y=pt(M,215,600); sign(b,t,w(18),max(330,x+60),y-20,'ЛИНИЯ','ЗАНЯТА',0.95); return b
    def a5(t): return R.scene_D(R.TD+0.75+(t-T(21)))
    def a6(t): f,_=tube_close(t,T(24),T(25),fit(seq('dun',t-T(24))),z=(1.0,1.16)); return to_img(f)
    def a7(t): f,_=tube_close(t,T(25),T(26),fit(seq('party',t-T(25))),z=(1.2,1.3)); return to_img(f)
    def boss(t,t0,t1,q0,q1,z=(1.05,1.2)):
        f,_=tube_close(t,t0,t1,fit(seq('boss',t-t0)),z=z); b=to_img(f); q=lerp(q0,q1,min(1,(t-t0)/(t1-t0))); put(b,hud('БОСС',int(q*200),(255,70,48)),540,455,min(1,(t-t0)/0.12+0.3)); return b
    def a8(t): return boss(t,T(26),T(29),0.22,0.04)
    def a9(t): im,M=push('mom',t,T(29),T(34),(1.75,0.72,0.34),(1.55,0.70,0.36)); return to_img(shot(im,M,1.0))
    def a10(t): im,M=push('mom',t,T(34),T(36),(1.0,0.5,0.5),(1.1,0.5,0.45)); return to_img(shot(im,M,0.95))
    def a11(t): return boss(t,T(36),T(38),0.03,0.015,(1.25,1.4))
    def a12(t): im,M=push('mom',t,T(38),t41,(1.35,0.55,0.42),(1.8,0.55,0.42)); return to_img(shot(im,M,0.95))
    def a13(t):
        im,M=push('socket',t,t41,T(42),(1.5,0.55,0.58),(1.6,0.6,0.6)); f=shot(im,M,1.5 if t<w(41)+0.12 else 1.0)
        return to_img(leds(f,M,t,lambda i:1.0 if t<w(41)+0.10+0.09*i else 0.0))
    def a14(t): f,_=tube_close(t,T(42),T(43),hiss(fit(fr('boss',30)),t,0.55+0.25*math.sin(t*37)),z=(1.1,1.2)); return to_img(f)
    def a15(t): f,_=tube_close(t,T(43),T(45),grey(fit(fr('hero',36)),0.9),z=(1.2,1.42)); return to_img(f)
    def a16(t):
        g=dialog(grey(fit(fr('hero',36)),0.5),'Соединение','потеряно','ОК',eout((t-T(45))/0.16)); f,_=tube_close(t,T(45),T(47),g,z=(1.0,1.08),glow=5); return to_img(f)
    def a17(t):
        im,M=push('socket',t,T(47),T(50),(1.2,0.5,0.52),(1.45,0.5,0.56)); u=t-T(47); b=to_img(leds(shot(im,M,1.4),M,t,lambda i:blink(t,i) if u>0.2+0.2*i else 0.0)); sign(b,t,w(48),540,560,'НАБОР','НОМЕРА…',0.95); return b
    def a18(t): f,_=tube_close(t,T(50),T(52),fit(seq('dun',t-T(50),12)),z=(1.0,1.14)); return to_img(f)
    def a19(t):
        g=grey(fit(fr('dun',30)),0.55); g=dialog(g,'Вернуться','в деревню?','ДА',eout((t-T(52))/0.16)); f,_=tube_close(t,T(52),T(55),g,z=(1.08,1.2),glow=5); return to_img(f)
    def a20(t): f,_=tube_wide(t,T(55),T(58),fit(seq('party',t-T(55))),z=(1.0,1.12),glow=3.0,amb=0.92,name='desk_morning',gain=1.0); return shade_top(to_img(f))
    def bill(t,t0,t1,a,b_):
        u=ease((t-t0)/(t1-t0+0.15)); im=bill_img(); M=kit.M_still(im,*[lerp(p,q,u) for p,q in zip(a,b_)],dx=1.5*math.sin(t*1.3)); return to_img(shot(im,M,1.25))
    def a21(t): return bill(t,T(58),T(62),(1.0,0.5,0.6),(1.18,0.42,0.66))
    def a22(t):
        b=bill(t,T(62),T(68),(1.45,0.36,0.67),(1.6,0.37,0.67)); q=eout((t-w(65)+0.1)/0.5) if t>w(65)-0.1 else 0
        put(b,hud('БОСС №2: СЧЁТ',int(q*200),(255,70,48)),540,455,min(1,max(0,(t-w(64))/0.12))); return b
    def a23(t): f,_=tube_close(t,T(68),T(70),fit(seq('mobs',t-T(68))),z=(1.0,1.06)); return to_img(f)
    def a24(t):
        dim=ease((t-T(70))/0.4); f,_=tube_close(t,T(70),T(73),fit(seq('mobs',t-T(68))),z=(1.06,1.1),gain=lerp(1.35,0.25,dim)); b=to_img(f*(1-0.35*dim)); g=mob('m_fight',t-T(70),1.0)
        R.put_phone(b,g,540,lerp(2300,1440,eout((t-T(70))/0.4))+4*math.sin(t*1.7),k=0.92); return b
    def a25(t): b=phone(t,T(73),T(76),mob('m_elf',t-T(73),1.0),py=800); note(b,t,T(73),1075); return b
    def a26(t): im,M=push('phone',t,T(76),T(80),(1.15,0.35,0.55),(1.4,0.28,0.55)); return to_img(shot(im,M,1.3))
    def a27(t):
        p=1.0 if t<w(82) else max(0.0,1-(t-w(82))/0.5); f,_=tube_close(t,T(80),T(84),hiss(fit(seq('boss',t-T(80))),t,0.25 if t<w(82) else 0.6),z=(1.0,1.1),power=p); return to_img(f)
    def a28(t): return phone(t,T(84),T(86),mob('m_hills',t-T(84),2.0),py=800)
    def a29(t): return phone(t,T(86),v.AV0,mob('m_fight',t-T(86),4.0),py=800,k=0.97)
    L=1400; U=300; P_=1240
    return [(0.0,a0,L),(T(5),a1,470),(T(10),a2,L),(T(13),a3,262),(T(17),a4,L),(T(21),a5,L),(T(24),a6,262),(T(25),a7,262),(T(26),a8,300),(T(29),a9,L),(T(34),a10,L),(T(36),a11,300),(T(38),a12,L),(t41,a13,L),(T(42),a14,262),
            (T(43),a15,262),(T(45),a16,262),(T(47),a17,L),(T(50),a18,262),(T(52),a19,262),(T(55),a20,330),(T(58),a21,400),(T(62),a22,300),(T(68),a23,262),(T(70),a24,262),(T(73),a25,P_),(T(76),a26,L),(T(80),a27,262),(T(84),a28,P_),(T(86),a29,P_)]
def online(t): s=int(2*3600+13*60+40+t); return f'НА ЛИНИИ  {s//3600:02d}:{s//60%60:02d}:{s%60:02d}'
def tops():
    z=w(41)+0.1; return ((0.0,z,online),(z,c(55),'НЕТ СВЯЗИ'),(c(55),c(68),'ЧЕРЕЗ МЕСЯЦ'),(c(68),c(76),'2026'),(c(76),c(84),'2006'),(c(84),99,'2026'))
setup(B,sc,KEY,0.45,clock=clk); v.tops=tops(); AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    im=gen(B+'gen/phone.jpg'); b=to_img(shot(im,kit.M_still(im,1.28,0.32,0.50),1.5)); return cover_text(b,(('НЕ БЕРИ',300,D.CAPC,210),('ТРУБКУ!',520,AMB,250)))
if __name__=='__main__': main(cover_img)
