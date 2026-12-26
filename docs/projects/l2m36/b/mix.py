# l2m36 mix: the match clicks in, the fight far behind the tube, three blows in the dark, the dead morning, the phone.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
def hum(d,seed=4):
    """a room at night with a tube on: fan noise by code, no tone"""
    n=int(d*SR); q=np.random.RandomState(seed); f=np.fft.rfftfreq(n,1/SR); o=[]
    for k in range(2): x=np.fft.irfft(np.fft.rfft(q.normal(0,1,n))*np.clip((f-70)/80,0,1)*np.exp(-(f/520)**2),n); o.append(env(x/np.abs(x).max(),0.2,0.25))
    return np.stack(o,1).astype(np.float32)
SK=(4,8,42,44,48,66,70,87,97,103,115,117,125)
HARD=[w(59+i)-0.04 for i in range(3)]+[c(140),c(142)]
for k,s in enumerate(r.v.SC[1:],1):
    t=s[0]
    if any(abs(t-c(q))<0.01 for q in SK) or any(abs(t-h)<0.01 for h in HARD): continue
    (E.soft if k%3==0 else E.fast)(t,0.18 if k%3==0 else 0.12,0.3*(-1)**k)
CLK=lambda t,g=0.7: E.add(t,HQ+'mouse_click.mp3',g*0.6,0.1)
def key(t,g=1.0): CLK(t,1.3*g); E.latch(t+0.01,0.34*g); E.thud(t+0.02,2,0.26*g)
hit=lambda t,g: (E.add(t,HQ+'hit_short.mp3',0.44*g),E.thud(t,1,0.40*g))
E.thud(0.04,1,0.30); key(w(3)+0.02); E.thud(c(4)+0.02,3,0.40); E.sign(c(4)+0.02,2,0.24); CLK(w(7),1.3); E.thud(w(7)+0.03,3,0.24); [hit(c(8)+0.15+0.55*i,0.55) for i in range(3)]
E.thud(c(12)+0.05,2,0.26); E.latch(w(19)-0.05,0.24); E.tick(c(21)+0.05,1,0.30); E.tick(c(21)+0.45,2,0.26); E.soft(c(25)+0.05,0.26); E.add(c(25)+0.35,HQ+'typing.mp3',0.30,0.1,0.9)
E.soft(c(31)+0.05,0.24); CLK(w(33),1.0); E.latch(w(35)-0.03,0.30); E.latch(w(37)-0.03,0.32); key(w(41)-0.02,1.1); E.add(w(43)-0.03,HQ+'impact_boom.mp3',0.26); E.thud(w(43),1,0.44); [hit(c(44)+0.08+0.40*i,0.8) for i in range(3)]; [E.tick(c(48)+0.09*i,i,0.24,-0.3+0.06*i) for i in range(9)]
E.add(c(50),hum(c(66)-c(50)),0.16); [hit(c(50)+0.35+0.72*i,0.16) for i in range(4)]
for i in range(3): hit(w(59+i)-0.03,1.15); E.add(w(59+i)-0.03,HQ+'impact_boom.mp3',0.16+0.05*i)
E.soft(w(63),0.24); E.soft(c(66)+0.02,0.36); [E.thud(c(66)+0.10+0.24*i,2,0.20) for i in range(5)]; E.thud(w(72)-0.02,1,0.52); E.add(w(72)-0.02,HQ+'impact_boom.mp3',0.36)
E.latch(w(74)-0.05,0.24); [E.tick(w(75)+0.09*i,8-i,0.30) for i in range(8)]; E.thud(w(78),2,0.30); E.soft(c(79)+0.05,0.26)
E.latch(w(87)-0.05,0.36); E.latch(w(89)-0.05,0.36); E.tick(w(94)-0.03,1,0.34); E.thud(w(95),2,0.26); E.latch(w(97)-0.03,0.42); E.thud(w(97),1,0.42); E.sign(w(97),1,0.26)
CLK(w(102),1.2); E.thud(w(102)+0.02,2,0.28); E.soft(c(103)+0.05,0.34); E.thud(c(103)+0.15,1,0.26); E.soft(w(114),0.22); E.fast(c(115)+0.03,0.18); CLK(w(117)+0.05,1.5); E.latch(w(117)+0.08,0.38); E.thud(w(117)+0.08,1,0.34); [hit(c(119)+0.1+0.45*i,0.32) for i in range(3)]; key(w(123)+0.30,0.7)
E.soft(c(125)+0.05,0.28); E.tick(c(125)+0.30,1,0.24); E.tick(c(125)+0.80,2,0.22); E.thud(c(135)+0.05,2,0.22); key(c(138)+0.05,0.7); key(c(140)+0.03,0.8); key(c(142)+0.03,0.9)
MK=[(0,0.9),(c(4),1.2),(w(7),0.35),(c(8),1.4),(c(12),0.8),(c(25),0.5),(w(43)-0.1,0.15),(c(44),1.4),(c(50),0.25),(w(59)-0.15,0.04),(c(62),0.4),(w(65),0.15),(c(66),0.9),(w(72)-0.15,0.04),(c(73),0.4),(c(87)-0.05,0.10),(w(97)-0.1,0.04),(c(100),0.4),(c(103),1.1),(c(125),0.35),(c(138),1.1)]
HK=[(0,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
