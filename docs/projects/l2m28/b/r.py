# l2m28 «Её нельзя поставить на паузу!» — mum, soup and a raid that has no pause button. Engine: ../../l2m29/b/kit3.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m29/b'))
from kit3 import *
import kit,kit3
KEY={'нельзя','паузу','суп','третий','пати','девять','хил','ты','лягут','минут','были','назад','молча','монитором','капсом','лежит','холодный','интернет','двадцать','нет','телефоне','кухню','тарелкой','автофарм','сам','горячий','иду'}
def hm(t): return 21*60+7+ease((t-c(49))/(w(52)-c(49)))*60
@functools.lru_cache(None)
def shout_key():
    a,m,q=keyed(B+'gen/shout.jpg'); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.6); ctr=q.mean(0); return a,m,ctr+(q-ctr)*1.045
@functools.lru_cache(None)
def _vig(): y,x=np.mgrid[0:900,0:1200].astype(np.float32); return (1-0.42*np.clip(np.hypot((x-600)/600,(y-450)/450)-0.55,0,1)**1.5)[...,None]
def shout(g):
    """the game on the blue tube; blue light on his hand becomes the light of the game"""
    a,m,q=shout_key(); h,w_=m.shape; M=cv2.getPerspectiveTransform(np.array([(0,0),(1200,0),(1200,900),(0,900)],np.float32),q); g=(g*_vig()).astype(np.uint8); P=cv2.warpPerspective(g,M,(w_,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    o=a.copy(); s=np.clip(o[...,2]-np.maximum(o[...,0],o[...,1])*1.05-8,0,None); o[...,2]-=s*0.8
    return Image.fromarray(np.clip(o*(1-m[...,None])+np.clip(P*1.3+6,0,255)*m[...,None],0,255).astype(np.uint8))
def sc():
    T=c
    def sh(t,t0,t1,a,b_,name='boss',k=2.3):
        im=shout(fit(seq(name,t))); u=ease((t-t0)/(t1-t0+0.15)); M=kit.M_still(im,*[lerp(p,q,u) for p,q in zip(a,b_)],rot=0.2*math.sin(t*1.3),dx=2*math.sin(t*1.7),dy=1.8*math.sin(t*2.1)); return shot(im,M,k),M
    g=lambda n: B+'gen/'+n+'.jpg'
    def a0(t): return to_img(sh(t,0,T(6),(1.22,0.40,0.52),(1.0,0.5,0.5))[0])
    def a1(t): return to_img(tube_close(t,T(6),T(14),fit(seq('party',t-T(6))),z=(1.0,1.14))[0])
    def soup(t,t0,t1,a,b_,k=2.0,st=1.0,cold=0.0):
        f,M=still(g('soup'),t,t0,t1,a,b_,k)
        if cold: l=f.mean(2,keepdims=True); f=(f*(1-cold)+l*cold)*np.array((0.72,0.95,1.35),np.float32)
        X,Y=pt(M,238,820); r=M[0,0]*2; return (steam(f,t,X,Y,150*r,170*r,0.16*st) if st else f),M
    def a2(t): return to_img(soup(t,T(14),T(16),(1.55,0.33,0.72),(1.35,0.36,0.70))[0])
    def a3(t): f,M=still(g('hall'),t,T(16),T(21),(1.0,0.5,0.5),(1.22,0.55,0.42),2.0); b=to_img(f); sign(b,t,w(19)-0.02,520,330,'ТРЕТИЙ','РАЗ',1.2); return b
    def a4(t): return to_img(tube_wide(t,T(21),T(25),fit(seq('raid',t-T(21))),z=(1.02,1.18),cy=(1500,1560))[0])
    def a5(t): f,M=tube_close(t,T(25),T(32),fit(seq('raid2',t-T(25))),z=(1.0,1.18)); b=to_img(f); sign(b,t,w(28)-0.02,540,560,'ХИЛ —','ТЫ',1.3); return b
    def a6(t):
        f,M=tube_close(t,T(32),T(38),fit(seq('mass',t-T(32))),z=(1.12,1.2),cy=(1290,1290)); b=to_img(f); q=1-ease((t-w(35))/(w(37)+0.12-w(35)))*0.99; put(b,hud('ПАТИ',int(200*q)),540,560); return b
    def a7(t): return to_img(sh(t,T(38),T(45),(1.45,0.20,0.62),(1.15,0.40,0.55),'boss2')[0])
    def a8(t): f,_=tube_wide(t,T(45),T(53),fit(seq('field',t-T(45))),z=(1.02,1.2)); return to_img(digits(f,t,R.hm(hm(t))))
    def a9(t): return to_img(still(g('door'),t,T(53),T(60),(1.0,0.5,0.45),(1.45,0.47,0.42),2.0)[0])
    def a10(t):
        u=eout((t-T(60))/0.9); f,M=still(g('block'),t,T(60),T(65),(1.32,0.5,0.40),(1.05,0.5,0.45),2.3); return to_img(np.roll(f,int(10*math.exp(-max(0,t-w(61))*9)*math.sin(t*55)) if t>w(61) else 0,0))
    def a11(t): return to_img(still(g('block'),t,T(65),T(66),(1.5,0.5,0.20),(1.62,0.5,0.20),2.4)[0])
    def a12(t):
        f,M=tube_close(t,T(66),T(70),fit(seq('red',t-T(66))),z=(1.0,1.12)); b=to_img(f); j=5*math.sin(t*63)*math.exp(-max(0,t-w(69))*5) if t>w(69) else 0; sign(b,t,w(69)-0.02,540+j,540,'ХИЛ!!!','ХИЛ!!!',1.25); return b
    def a13(t):
        a=fit(seq('mass',t-T(70),20)).astype(np.float32); l=a.mean(2,keepdims=True); a=np.clip((a*0.12+l*0.88)*1.15,0,255).astype(np.uint8); return to_img(tube_wide(t,T(70),T(72),a,z=(1.25,1.12),cy=(1560,1520),glow=8)[0])
    def a14(t): return to_img(soup(t,T(72),T(74),(1.25,0.36,0.74),(1.45,0.33,0.72),1.7,0,0.45)[0])
    def a15(t): f,M=still(L26+'socket.jpg',t,T(74),T(78),(1.0,0.5,0.5),(1.18,0.5,0.52),1.3); b=to_img(f); sign(b,t,w(77)-0.02,540,470,'ВИНОВАТ','ИНТЕРНЕТ',1.1); return b
    def a16(t):
        y=2006+int(round(20*ease((t-T(78))/(w(80)-T(78))))); f,_=tube_wide(t,T(78),T(81),fit(seq('hero',t-T(78))),z=(1.0,1.1),name='desk_morning',amb=0.8,glow=4); return to_img(digits(f,t,str(y)))
    def a17(t): f,M=tube_close(t,T(81),T(87),fit(seq('mobs',t-T(81))),z=(1.0,1.12)); b=to_img(f); sign(b,t,w(86)-0.02,540,560,'ПАУЗЫ','НЕТ',1.3); return b
    def a18(t): return out(ph('desk',t,T(87),T(98),scr('elf',t-T(87),0.6),(1.0,0.5,0.5),(1.022,0.5,0.45))[0])
    def kit_st(f,M,t,k=0.05): X,Y=float(M[0,0]*560+M[0,2]),float(M[1,1]*1010+M[1,2]); return steam(f,t,X,Y,300,360,k)
    def a19(t):                                              # by the plate: the auto-farm card of the game menu
        g_=scr('afmenu',0.0,0.4,(lerp(1.0,1.5,ease((t-w(102)+0.05)/0.45)),0.36,0.72)); f,M=ph('kitchen',t,T(98),T(104),g_,(1.0,0.5,0.5),(1.10,0.48,0.32)); return out(kit_st(f,M,t))
    def a20(t): f,M=ph('kitchen2',t,T(104),T(109),seq('afon',t-T(104)),(1.0,0.5,0.5),(1.12,0.55,0.40)); return out(f)
    def a21(t): f,M=ph('kitchen3',t,T(109),T(115),seq('afon',t-T(104)),(1.0,0.5,0.5),(1.08,0.5,0.55)); return out(steam(f,t,540,840,330,430,0.07))
    def a22(t): f,M=ph('kitchen',t,T(115),T(121),seq('afon',t-T(104)),(1.12,0.5,0.52),(1.0,0.5,0.5)); b=out(kit_st(f,M,t,0.11)); return b
    def a23(t): return to_img(still(g('hall'),t,T(121),v.AV0,(1.35,0.55,0.38),(1.15,0.52,0.44),2.0)[0])
    L=1400
    return [(0.0,a0,L),(T(6),a1,L),(T(14),a2,L),(T(16),a3,L),(T(21),a4,L),(T(25),a5,262),(T(32),a6,L),(T(38),a7,L),(T(45),a8,700),(T(53),a9,L),(T(60),a10,L),(T(65),a11,L),(T(66),a12,262),(T(70),a13,L),(T(72),a14,L),(T(74),a15,L),
            (T(78),a16,L),(T(81),a17,262),(T(87),a18,L),(T(98),a19,885),(T(104),a20,L),(T(109),a21,L),(T(115),a22,1420),(T(121),a23,L)]
setup(B,sc,KEY,0.60,clock=lambda t: hm(t) if t<c(78) else 20*60+26)
v.tops=((0.0,c(78),lambda t:'2006  '+R.hm(hm(t))),(c(78),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    im=shout(fit(fr('boss',12))); f=shot(im,kit.M_still(im,1.05,0.45,0.55),2.5); return cover_text(to_img(f),(('ЕЁ НЕЛЬЗЯ',240,D.CAPC,190),('НА ПАУЗУ!',430,AMB,200)))
if __name__=='__main__': main(cover_img)
