# l2m27 «Мам, я у друга» — the night rate of a computer club. Engine: ../../l2m26/b/kit.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys,math,functools
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m26/b'))
from kit import *
import kit
KEY={'друга','ночной','тариф','утра','подвал','админ','контру','штанов','дошик','закрываются','уплачено','мороз','пары','стоя','уровень','клуб','кармане','твоём','клубе','ночь'}
L26=os.path.abspath(B+'../../l2m26/b/gen')+'/'; L22=os.path.abspath(B+'../../l2m22/b/gen')+'/'
def hm(t):
    if t<c(10): return 22*60
    if t<c(16): return 22*60+ease((t-c(11))/(c(16)-c(11)))*9*60
    if t<c(26): return 23*60+10
    if t<c(37): return 60+20
    if t<c(41): return 3*60
    if t<c(49): return 5*60
    if t<c(65): return 7*60
    return 20*60+26
def fit(g): return cv2.resize(g[:,(g.shape[1]-g.shape[0]*4//3)//2:][:,:g.shape[0]*4//3],(1200,900),interpolation=cv2.INTER_CUBIC)

@functools.lru_cache(None)
def club_key():
    """the front monitor of the basement photo: blue glass -> key + quad (1440 px copy)"""
    a=np.asarray(gen(B+'gen/club.jpg')).astype(np.float32); k=np.clip((a[...,2]-a[...,0]*1.05-28)/45,0,1); box=np.zeros(k.shape,np.float32); box[1080:1640,0:236]=1; m=((k*box)>0.5).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(m); i=1+int(np.argmax(st[1:,4])); m=cv2.morphologyEx((l==i).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    ys,xs=np.nonzero(m); q=np.array([(xs[(j).argmin()],ys[(j).argmin()]) for j in (xs+ys,ys-xs,-xs-ys,xs-ys)],np.float32); ctr=q.mean(0); q=ctr+(q-ctr)*1.04
    return cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6),q
def club(g,k=1.0):
    im=np.asarray(gen(B+'gen/club.jpg')); m,q=club_key(); h,w_=m.shape; M=cv2.getPerspectiveTransform(np.array([(0,0),(1200,0),(1200,900),(0,900)],np.float32),q)
    P=cv2.warpPerspective(g,M,(w_,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); o=im.astype(np.float32); o=o*(1-m[...,None])+np.clip(P.astype(np.float32)*1.25+6,0,255)*m[...,None]
    return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
def lids(b,k):
    """tired eyes: two soft dark lids, k 0 open .. 1 shut"""
    if k<=0.01: return b
    yy=np.mgrid[0:H,0:W].astype(np.float32); x=(yy[1]/W-0.5)*2; h=H/2*(1.05-k)*(1-0.22*x*x); d=np.abs(yy[0]-H/2)-h; a=np.clip(d/130+0.5,0,1)*255
    Lr=Image.new('RGBA',(W,H),(4,3,3,255)); Lr.putalpha(Image.fromarray(a.astype(np.uint8))); b.alpha_composite(Lr); return b
ROWS=((72,'НОЧНОЙ ТАРИФ'),(74,'СПЯЩИЙ АДМИН'),(76,'«Я У ДРУГА»'))
@functools.lru_cache(maxsize=64)
def row(i,q):
    q=q/20; wd,hh=820,100; P=Image.new('RGBA',(wd,hh),(0,0,0,0)); d=ImageDraw.Draw(P); on=q>0; d.rounded_rectangle((2,2,wd-3,hh-3),radius=22,fill=(20,16,13,230),outline=(D.STAMP+(255,)) if on else D.CAPC+(70,),width=3)
    f=D.LORA(50); s=ROWS[i][1]; d.text((wd/2,hh/2-3),s,font=f,fill=D.CAPC+(150 if q>=1 else 255,),anchor='mm'); lw=f.getlength(s)+40
    if on: d.line((wd/2-lw/2,hh/2+4,wd/2-lw/2+lw*q,hh/2+4),fill=D.STAMP+(255,),width=8)
    return P

def sc():
    T=lambda i:c(i); g0=lambda t,s='mobs':fit(seq(s,t))
    def cl(t,t0,t1,a,b_,shot_='mobs',k=2.3,flip=False):
        u=ease((t-t0)/(t1-t0+0.15)); im=club(g0(t,shot_)); im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; M=kit.M_still(im,*[lerp(p,q,u) for p,q in zip(a,b_)],rot=0.15*math.sin(t*1.1),dx=1.6*math.sin(t*1.3),dy=1.4*math.sin(t*1.7)); return shot(im,M,k),M
    def st(name,t,t0,t1,a,b_,k=1.2): im,M=push(name,t,t0,t1,a,b_); return shot(im,M,k),M
    def a0(t): return to_img(cl(t,0,T(3),(1.0,0.5,0.5),(1.16,0.42,0.56))[0])
    def a1(t): return to_img(st(L26+'mom.jpg',t,T(3),T(6),(1.15,0.55,0.42),(1.4,0.55,0.40),0.95)[0])
    def a2(t): b=to_img(cl(t,T(6),T(8),(1.5,0.15,0.58),(1.7,0.12,0.56))[0]); return b
    def a3(t):
        f,M=tube_wide(t,T(8),T(10),fit(seq('field',t-T(8))),z=(1.15,1.25),cy=(1560,1590)); b=to_img(f); x,y=R.xy(M,*R.MONTOP); sign(b,t,w(8)-0.02,x,y-10,'НОЧНОЙ','ТАРИФ',1.15); return b
    def a4(t):
        f,_=tube_wide(t,T(10),T(16),fit(seq('hero',t-T(10))),z=(1.04,1.28)); return to_img(digits(f,t,R.hm(hm(t))))
    def a5(t): return to_img(cl(t,T(16),T(19),(1.25,0.6,0.55),(1.05,0.5,0.5),'party')[0])
    def a6(t): return to_img(cl(t,T(19),T(20),(2.1,0.85,0.10),(1.9,0.75,0.16),k=2.4)[0])
    def a7(t): return to_img(cl(t,T(20),T(22),(2.0,0.22,0.44),(1.8,0.30,0.46),k=2.4)[0])
    def a8(t): return to_img(st('admin',t,T(22),T(26),(1.0,0.5,0.5),(1.25,0.42,0.60),2.4)[0])
    def a9(t):
        j=max(0,1-(t-w(27))/0.5)*math.sin(t*70) if t>w(27) else 0; f,M=cl(t,T(26),T(30),(1.6,0.10,0.52),(1.8,0.12,0.53),k=2.7,flip=True)
        b=to_img(np.roll(f,int(j*10),1)); sign(b,t,w(27),540,520,'РАШ','Б!!!',1.25); return b
    def a10(t): return to_img(tube_close(t,T(30),T(34),fit(seq('pvp',t-T(30))),z=(1.0,1.16))[0])
    def a11(t): f,M=tube_close(t,T(34),T(37),fit(seq('hero',t-T(34),20,34)),z=(1.05,1.15)); b=to_img(f); sign(b,t,w(35),540,560,'НОВЫЕ','ШТАНЫ',1.1); return b
    def noodle(t,t0,t1,a,b_):
        f,M=st('noodles',t,t0,t1,a,b_,1.15); X,Y=pt(M,370,250); yy=np.mgrid[0:H,0:W].astype(np.float32)          # drifting steam
        n=cv2.resize(np.roll(_smoke(),-int(t*42)%256,0)[:160,:90],(W,H),interpolation=cv2.INTER_CUBIC); m=np.exp(-(((yy[1]-X)/(190*M[0,0]*2))**2+((yy[0]-Y)/(260*M[0,0]*2))**2)*1.6); return f+(np.clip(n,0,1)*m*0.10)[...,None]*np.array((1,.96,.9),np.float32)
    def a12(t): return to_img(digits(noodle(t,T(37),T(41),(1.0,0.5,0.5),(1.2,0.56,0.62)),t,'03:00',y=400))
    def a13(t):
        u=t-T(41); f,_=tube_close(t,T(41),T(45),fit(seq('hall',u)),z=(1.0,1.1)); k=0.18+0.55*ease(u/1.2)-0.30*math.exp(-((u-0.85)/0.10)**2)+(0.24*ease((t-w(44)-0.25)/0.35)); return lids(to_img(digits(f,t,'05:00',y=330,k=0.9)),min(0.93,k))
    def a14(t): return to_img(cl(t,T(45),T(47),(1.1,0.5,0.5),(1.0,0.5,0.5),'red')[0])
    def a15(t): f,M=st('admin',t,T(47),T(49),(1.45,0.8,0.12),(1.35,0.7,0.2),2.3); b=to_img(f); sign(b,t,w(48)-0.02,540,560,'УЖЕ','УПЛАЧЕНО',1.2); return b
    def a16(t):
        f,M=st(L22+'block.jpg',t,T(49),T(54),(1.3,0.5,0.35),(1.1,0.5,0.45),2.6); f=digits(f*np.array((0.9,1.0,1.18),np.float32),t,'07:00',y=430); b=to_img(f); R.snow(b,t,1.0); return b
    def a17(t): f,M=st('tram',t,T(54),T(58),(1.0,0.5,0.5),(1.12,0.5,0.52),1.7); return to_img(np.roll(f,int(5*math.sin(t*9)),0))
    def a18(t):
        im=gen(B+'gen/tram.jpg'); u=(t-T(58)); M=kit.M_still(im,lerp(1.35,1.5,u/1.5),0.5,0.60,rot=1.7*math.sin(t*2.6),dy=5*math.sin(t*9)); return lids(to_img(shot(im,M,1.8)),0.30+0.34*ease(u/0.9))
    def a19(t):
        u=t-T(62); f,M=tube_close(t,T(62),T(65),fit(fr('hero',min(META['hero'],36+int(u*22)))),z=(1.0,1.2)); b=to_img(f); sign(b,t,w(63),540,560,'+1','УРОВЕНЬ',1.2); return b
    def a20(t): return to_img(cl(t,T(65),T(69),(1.0,0.5,0.5),(1.12,0.4,0.54),'mass')[0])
    def a21(t):
        f,M=cl(t,T(69),T(71),(1.12,0.4,0.54),(1.2,0.4,0.54),'mass'); b=to_img(cv2.GaussianBlur(f,(0,0),5)*0.45); g=mob('m_elf',t-T(69),0.5); R.put_phone(b,g,540,lerp(2300,820,eout((t-T(69))/0.38))+4*math.sin(t*1.7),k=0.93); return b
    def a22(t): f,M=st(L22+'pocket.jpg',t,T(71),T(72),(1.05,0.45,0.42),(1.2,0.47,0.38),1.0); b=to_img(f); R.snow(b,t,0.9); return b
    def a23(t):
        shots=(('m_fight',2.0,T(72)),('m_try',1.0,T(74)),('m_hills',2.0,T(76))); n,s,t0=[x for x in shots if x[2]<=t][-1]; b=phone(t,T(72),T(80),mob(n,t-t0,s),py=620)
        for i,(wi,_) in enumerate(ROWS):
            a=eout((t-T(72)-i*0.07)/0.25)
            if a>0: put(b,row(i,int(20*ease((t-w(wi)-0.12)/0.28)) if t>w(wi)+0.12 else 0),540,990+i*116+40*(1-a),a)
        note(b,t,T(72),885); return b
    def a24(t): return to_img(st('noodles',t,T(80),T(83),(1.35,0.55,0.55),(1.2,0.52,0.52),1.15)[0])
    def a25(t): f,M=cl(t,T(83),v.AV0,(1.12,0.45,0.52),(1.0,0.5,0.5),'party'); b=to_img(f); sign(b,t,w(84),540,560,'НАПИШИ','ЦЕНУ',1.25); return b
    L=1400
    return [(0.0,a0,L),(T(3),a1,L),(T(6),a2,L),(T(8),a3,420),(T(10),a4,700),(T(16),a5,L),(T(19),a6,L),(T(20),a7,L),(T(22),a8,520),(T(26),a9,L),(T(30),a10,262),(T(34),a11,262),(T(37),a12,L),(T(41),a13,1330),(T(45),a14,L),
            (T(47),a15,L),(T(49),a16,L),(T(54),a17,L),(T(58),a18,470),(T(62),a19,262),(T(65),a20,L),(T(69),a21,1240),(T(71),a22,L),(T(72),a23,1390),(T(80),a24,L),(T(83),a25,L)]
@functools.lru_cache(None)
def _smoke():
    r=np.random.RandomState(4); o=np.zeros((512,256),np.float32)
    for s,k in ((8,.5),(16,.3),(32,.2)): n=r.rand(512//s*2,256//s*2).astype(np.float32); o+=cv2.resize(np.tile(n[:512//s],(1,1)),(256,512),interpolation=cv2.INTER_CUBIC)*k
    return np.clip((o-0.45)*3,0,1)
setup(B,sc,KEY,0.55,clock=hm)
def clock_lab(t): return R.hm(hm(t))
v.tops=((0.0,c(8),'2006'),(c(8),c(65),lambda t:'НОЧНОЙ ТАРИФ  '+R.hm(hm(t)) if t<c(49) else 'УТРО  07:00'),(c(65),c(80),'2026'),(c(80),99,'ТВОЙ КЛУБ'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    im=club(fit(fr('party',5))); f=shot(im,kit.M_still(im,1.12,0.42,0.60),2.5); b=to_img(f); return cover_text(b,(('МАМ,',290,D.CAPC,210),('Я У ДРУГА',500,AMB,230)))
if __name__=='__main__': main(cover_img)
