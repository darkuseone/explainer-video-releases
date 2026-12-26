# l2m29 «Кто пойдёт будить?» — Baium: the boss you have to wake up yourself. Engine: kit3.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,B)
from kit3 import *
import kit,kit3
KEY={'боссом','умрёт','сам','дерзости','статуя','баюм','императором','вечно','богам','ответили','живи','взаперти','рейд','спит','разбудить','друга','разбудил','сразу','ошибаться','закрыт','пять','стоит','карте','телефоне','будить','ты','я-то'}
g=lambda n: B+'gen/'+n+'.jpg'
@functools.lru_cache(None)
def gates_parts(): a=np.asarray(gen(g('gates'))).astype(np.float32); return a,a.shape[0],a.shape[1]
def gates(q):
    """q 0 open .. 1 shut: both leaves slide to the middle, the light between them dies"""
    a,h,w_=gates_parts(); c0,hw=0.5165*w_,0.030*w_; s=hw*q*0.92; yy,xx=np.mgrid[0:h,0:w_].astype(np.float32); d=xx-c0; k=np.exp(-(np.maximum(0,np.abs(d)-hw)/(0.20*w_))**2)*np.clip((0.79*h-yy)/(0.05*h),0,1)
    src=np.where(np.abs(d)<hw-s, d*hw/max(1e-3,hw-s), d+np.sign(d)*s*k)
    o=cv2.remap(a,(c0+src).astype(np.float32),yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); warm=np.clip((o[...,0]-o[...,2]*1.15)/90,0,1)[...,None]
    return Image.fromarray(np.clip(o*(1-warm*0.80*q),0,255).astype(np.uint8))
@functools.lru_cache(None)
def clean(n): return [i for i in range(1,META[n]+1) if 34<cv2.imread(R.fpath(n,i),cv2.IMREAD_REDUCED_GRAYSCALE_8).mean()<120 and not (n=='b_calm' and i<17)]
def bolt(t,t0,k=1.0):
    """lightning: two short flashes"""
    u=t-t0; return k*(math.exp(-u*16)*(u>=0)+0.6*math.exp(-(u-0.16)*18)*(u>=0.16))
def sc():
    T=c; st=lambda n,t,t0,t1,a,b_,k=2.0: still(g(n),t,t0,t1,a,b_,k)
    def fl(f,q,col=(0.75,0.86,1.0)): return f*(1+2.2*q)+0.10*q*np.array(col,np.float32) if q>0.004 else f
    def B1(n,u,a=1,b_=None):                                # the clip without its black and white strobe frames, ping-pong
        l=clean(n)[a-1:b_]; k=int(max(0,u)*FPS+1e-6)%(2*len(l)-1); return fr(n,l[k if k<len(l) else 2*len(l)-2-k])
    def a0(t): f=full(B1('b_aura',t,3),t,0,T(6),(1.42,0.42,0.22),(1.18,0.45,0.32),1.35); return to_img(fl(f,bolt(t,0.35)))
    def a1(t): f,M=st('look',t,T(6),T(12),(1.0,0.5,0.45),(1.28,0.35,0.42),2.9); return to_img(f)
    def a2(t): return to_img(tube_close(t,T(12),T(17),fit(seq('stairs',t-T(12))),z=(1.0,1.15))[0])
    def a3(t): return to_img(st('tower',t,T(17),T(23),(1.0,0.5,0.5),(1.55,0.55,0.44),1.7)[0])
    def a4(t):                                              # the statue: the real boss turned to stone
        f=full(stone(B1('b_calm',0.0,30)),t,T(23),T(30),(1.0,0.5,0.6),(1.22,0.44,0.30),1.35); b=to_img(f); sign(b,t,w(29)-0.02,540,1130,'ЭТО','БАЮМ',1.3); return b
    def a5(t): return to_img(st('emperor',t,T(30),T(41),(1.45,0.5,0.52),(1.0,0.5,0.5),1.8)[0])
    def a6(t): f,M=st('emperor',t,T(41),T(47),(1.1,0.5,0.35),(1.5,0.5,0.12),1.9); return to_img(f)
    def a7(t): f=full(B1('b_bolt',t-T(47),12,28),t,T(47),T(51),(1.05,0.5,0.4),(1.2,0.45,0.3),1.4); return to_img(fl(f,bolt(t,w(48)-0.05,1.2)+bolt(t,w(50)-0.05)))
    def a8(t):
        f,M=st('prison',t,T(51),T(60),(1.5,0.5,0.58),(1.0,0.5,0.5),2.3); return to_img(f)
    def a9(t): return to_img(tube_wide(t,T(60),T(64),fit(seq('stairs',t-T(60),30)),z=(1.04,1.24))[0])
    def a10(t): return to_img(tube_close(t,T(64),T(68),fit(seq('party',t-T(64))),z=(1.14,1.02))[0])
    def zzz(b,t,t0):
        for i in range(3):
            u=t-t0-i*0.24
            if u>0:
                L=D.text_img('Z',D.LORA(96+i*40),D.CAPC+(255,),shadow=0.9,pad=30,spacing=0); put(b,L.rotate(-10+6*math.sin(t*2+i),resample=Image.BICUBIC),650+i*95,430-i*105-18*u,min(1,u/0.18)*0.92)
    def a11(t): b=to_img(full(stone(B1('b_calm',0.0,60)),t,T(68),T(71),(1.12,0.45,0.30),(1.3,0.43,0.24),1.35)); zzz(b,t,w(70)-0.05); return b
    def a12(t): b=to_img(full(stone(B1('b_calm',0.0,80)),t,T(71),T(78),(1.30,0.5,0.72),(1.0,0.5,0.45),1.35)); sign(b,t,w(77)-0.02,540,1130,'КТО','РАЗБУДИТ?',1.2); return b
    def a13(t): return to_img(st('look',t,T(78),T(86),(1.55,0.30,0.40),(1.35,0.62,0.34),3.0)[0])
    def a14(t):                                             # he wakes: the colour comes back
        k=1-ease((t-w(90)+0.02)/0.34); f=full(stone(B1('b_aura',0.0 if k>0.98 else t-w(90),14),k),t,T(86),T(91),(1.15,0.45,0.34),(1.5,0.42,0.22),1.35,shake=5*(1-k)*math.exp(-max(0,t-w(90))*4)); return to_img(fl(f,bolt(t,w(90)+0.04,1.0)))
    def a15(t): f=full(B1('b_walk',t-T(91),66,150),t,T(91),T(95),(1.15,0.45,0.40),(1.5,0.45,0.32),1.45,shake=7*math.exp(-max(0,t-w(93))*7) if t>w(93) else 0); f=fl(f,bolt(t,w(93)-0.03,1.0),(1.0,0.35,0.20)); return to_img(f)
    def a16(t): f=full(B1('b_storm',t-T(95),1),t,T(95),T(100),(1.0,0.5,0.5),(1.28,0.44,0.26),1.35); return to_img(fl(f,bolt(t,w(99)-0.02,0.9)))
    def a17(t): return to_img(st('look',t,T(100),T(102),(2.0,0.18,0.42),(2.15,0.18,0.42),3.0)[0])
    def a18(t): return to_img(st('look',t,T(102),T(105),(2.15,0.47,0.36),(2.35,0.47,0.35),3.1)[0])
    def a19(t): return to_img(tube_close(t,T(105),T(108),fit(seq('raid2',t-T(105))),z=(1.0,1.12))[0])
    def gt(t,t0,t1,a,b_):
        q=ease((t-w(108)-0.1)/(w(112)+0.12-w(108)-0.1)); im=gates(round(q,3)); u=ease((t-t0)/(t1-t0+0.15)); sh=6*math.exp(-max(0,t-w(112)-0.10)*8)*math.sin(t*63) if t>w(112)+0.10 else 0
        M=kit.M_still(im,*[lerp(p,z,u) for p,z in zip(a,b_)],dx=sh,dy=1.4*math.sin(t*1.7)); return shot(im,M,1.9)
    def a20(t): b=to_img(gt(t,T(108),T(117),(1.0,0.5,0.5),(1.30,0.5,0.60))); sign(b,t,w(112)+0.10,540,330,'ВХОД','ЗАКРЫТ',1.3); return b
    def a21(t):
        n=1+int(round(4*ease((t-w(119))/(w(122)-w(119))))); f,_=tube_wide(t,T(117),T(123),fit(seq('hall',t-T(117))),z=(1.02,1.16)); P=D.stamp_img(str(n),330,glow=0.9); f=f+R.light_layer(P,540,440,None,0.95); return to_img(f)
    def a22(t): return to_img(st('tower',t,T(123),T(129),(1.6,0.54,0.46),(1.1,0.5,0.5),1.9)[0])
    def mp(t):                                              # a real drag of the map in the phone, then closer to the Tower of Insolence
        z=lerp(1.0,1.55,ease((t-w(131)+0.25)/0.55)); return ring(scr('map',min(1.36,t-T(129)),2.4,(z,0.668,0.440)),*((lerp(1336,1000,ease((z-1)/0.55)),lerp(405,460,ease((z-1)/0.55)))),(t-w(132)+0.1)/0.45,250,165)
    def a23(t): f,M=ph('desk',t,T(129),T(138),mp(t),(1.0,0.5,0.5),(1.022,0.5,0.45)); return out(f)
    def a24(t): f=full(B1('b_calm',t-T(138),12),t,T(138),T(144),(1.5,0.42,0.21),(1.7,0.42,0.19),1.35); return to_img(f)
    def a25(t): return to_img(st('look',t,T(144),v.AV0,(1.7,0.45,0.36),(1.0,0.5,0.45),2.9)[0])
    L=1400
    return [(0.0,a0,L),(T(6),a1,L),(T(12),a2,262),(T(17),a3,L),(T(23),a4,L),(T(30),a5,L),(T(41),a6,L),(T(47),a7,L),(T(51),a8,L),(T(60),a9,420),(T(64),a10,262),(T(68),a11,L),(T(71),a12,L),(T(78),a13,L),(T(86),a14,L),(T(91),a15,L),(T(95),a16,L),
            (T(100),a17,L),(T(102),a18,L),(T(105),a19,262),(T(108),a20,L),(T(117),a21,760),(T(123),a22,L),(T(129),a23,L),(T(138),a24,L),(T(144),a25,L)]
setup(B,sc,KEY,0.60,clock=lambda t: 3*60+7 if t<c(123) else 20*60+26)
v.tops=((0.0,c(17),'2006'),(c(17),c(60),'БАШНЯ ДЕРЗОСТИ'),(c(60),c(123),'2006'),(c(123),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f=full(stone(fr('b_storm',16),0.55),0,0,1,(1.16,0.45,0.10),(1.16,0.45,0.10),1.5); return cover_text(to_img(f),(('КТО ПОЙДЁТ',1330,D.CAPC,190),('БУДИТЬ?',1530,AMB,250)))
if __name__=='__main__': main(cover_img)
