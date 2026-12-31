# l2m37 mix: a wall at night: paper, a marker, threads, the keys of an old keyboard; the music leaves before the door opens.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev(); IM=SX+'impact/'; WH=SX+'whoosh/'
slap=lambda t,g=0.5,p=0.0: E.add(t,IM+'n02b_sticker_slap.mp3',g,p)
paper=lambda t,g=0.3,p=0.0: E.add(t,HQ+'paper_swipe.mp3',g,p)
tap=lambda t,g=0.5,p=0.0: E.add(t,SX+'ui/fit_land.light_fingertip_book.wav',g,p)
def felt(d,seed=1,g=0.5):
    """a felt-tip on photo paper, by code: soft squeakless rub that follows the strokes"""
    n=int(d*SR); q=np.random.RandomState(seed); x=q.normal(0,1,n); f=np.fft.rfftfreq(n,1/SR); y=np.fft.irfft(np.fft.rfft(x)*np.clip((f-500)/900,0,1)*np.exp(-(f/3400)**2),n); t=np.arange(n)/SR; k=0.35+0.65*np.abs(np.sin(2*np.pi*(6.5+1.5*q.rand())*t+q.rand()*6))**0.7; y=y/np.abs(y).max()*k*g; return st2(env(y,0.012,0.05))
mark=lambda t,d,g=0.30,p=0.12,s=1: E.add(t,felt(d,s),g,p)
L=r.PLAN()
for k,(t0,d,dip,st) in enumerate(L[1:],1):                                   # every flight of the camera
    far=d*(1+2.5*dip)
    if t0>r.w(108) and t0<r.w(121): E.soft(t0,0.16); continue
    (E.fast if d<0.5 else E.soft)(t0+(0 if d<0.5 else 0.05),min(0.34,0.13+0.16*far),0.35*(-1)**k)
E.thud(0.03,1,0.34); paper(0.10,0.22); tap(0.62,0.5)
lv=lambda t,n,g=0.34: (E.thud(t,1,g),E.latch(t+0.02,0.30),E.tick(t+0.10,n,0.26),E.add(t,HQ+'logo_reveal.mp3',0.10,0,1.0))
lv(w(11)-0.02,1,0.44); mark(w(11)+0.08,0.30,0.34)
for a,b_,i,d in r.SEQ: tap(w(i)-0.02,0.42,0.2)
mark(w(20)-0.05,0.33,s=2); lv(w(24)-0.04,2); mark(w(24),0.30,s=3); E.thud(w(26)-0.02,2,0.36); mark(w(26)+0.02,0.42,0.36,s=4)
mark(w(27)+0.06,0.26,s=5); mark(w(29)-0.05,0.18,0.40,s=6); mark(w(30)+0.02,0.26,s=7); mark(w(32)-0.05,0.18,0.40,s=8); mark(w(35)-0.04,0.38,s=9)
E.soft(r.BAN[0]+0.20,0.20); tap(r.BAN[0]+0.24,0.45); E.soft(r.BAN[0]+r.BAN[1]-0.05,0.12)
lv(w(38)-0.04,3); mark(w(38),0.30,s=10); E.add(w(44)-0.02,HQ+'whoosh_fast.mp3',0.16); E.add(w(44)+0.18,HQ+'hit_short.mp3',0.36); E.thud(w(44)+0.18,1,0.40); E.add(w(44)+0.16,HQ+'stealth_shimmer.mp3',0.16,0.1,1.2); mark(w(47)-0.03,0.38,s=11)
E.add(w(50)+0.02,HQ+'typing.mp3',0.32,0.1,max(0.3,e(52)-w(50))); mark(w(54)+0.02,0.55,0.30,s=12); slap(w(57)-0.18,0.62,0.15); E.thud(w(57)-0.02,2,0.22)
lv(w(59)-0.04,1,0.46); mark(w(59),0.34,0.36,s=13)
for i,t in enumerate((e(67)-0.15,w(71)+0.05,w(78)-0.05)): mark(t,0.15,0.50,-0.1,20+i); mark(t+0.15,0.15,0.50,0.1,30+i); E.thud(t+0.28,2,0.22)
paper(c(79)+0.12,0.30); [mark(w(99)+0.02+0.14*i,0.14,0.42,0.1*i,40+i) for i in range(4)]
E.tick(w(101)+0.25,1,0.30); E.tick(w(101)+0.55,2,0.30); E.latch(w(104)-0.03,0.46); E.thud(w(104)-0.02,3,0.40)
E.add(w(107)-0.02,SX+'ui/fit_click_floss_lid.wav',0.40,0.2); E.add(w(107)+0.15,SX+'eif10/heartbeat_pair.wav',0.42); E.add(w(107)+0.95,SX+'eif10/heartbeat_pair.wav',0.46)
E.thud(w(112)-0.03,1,0.55); E.add(w(112)-0.03,HQ+'impact_boom.mp3',0.30); mark(w(112)+0.02,0.28,0.38,s=50)
n=41; a,b_=w(117),e(121); rs=np.random.RandomState(9)
for i in range(0,n,2): E.add(a+(b_-a)*i/n+rs.uniform(-0.015,0.015),TICK(int(rs.randint(3))),0.30+0.10*rs.rand(),0.1)      # one finger: single slow keys
E.add(w(126)+0.02,FO+'n18_plug_pull.mp3',0.30,0,0.5); E.thud(w(126)+0.05,3,0.30)
E.fast(w(131)+0.02,0.16); slap(w(131)+0.0,0.66); E.thud(w(131)+0.14,1,0.34); mark(w(145)+0.05,0.32,0.38,s=51); E.latch(w(146)-0.04,0.34)
E.soft(c(147)+0.10,0.36); [tap(w(147)+0.40+0.075*i,0.34,(-1)**i*0.3) for i in range(9)]; E.thud(c(147)+0.62,2,0.32)
MK=[(0,0.9),(c(12),1.2),(c(26),0.7),(c(27),1.0),(w(44)-0.1,0.35),(w(45),1.2),(c(58)-0.1,0.4),(w(59),1.3),(c(61),0.6),(c(79),0.7),(c(98),0.35),(c(101),0.5),(w(104),0.12),(c(107),0.03),(w(112)-0.1,0.02),(c(117),0.10),(c(122),0.35),(c(126),0.5),(w(131)-0.05,0.3),(w(131)+0.2,1.3),(c(147),1.4)]
HK=[(0,0.0),(c(101),0.0),(c(104),0.5),(c(107),0.9),(c(122),0.8),(w(126),0.8),(w(126)+0.15,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
