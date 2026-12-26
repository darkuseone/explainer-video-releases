# l2m34 mix: keys of the price, a click, "sold", the silence when the zero is counted, the phone.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
def crowd(d,seed=3):
    """evening square: far murmur by code, no tone"""
    n=int(d*SR); q=np.random.RandomState(seed); f=np.fft.rfftfreq(n,1/SR); o=[]
    for k in range(2): x=np.fft.irfft(np.fft.rfft(q.normal(0,1,n))*np.clip((f-160)/200,0,1)*np.exp(-(f/900)**2),n); m=np.interp(np.arange(n),np.arange(0,n,4800),q.uniform(0.55,1,len(range(0,n,4800)))); o.append(env(x/np.abs(x).max()*m,0.4,0.4))
    return np.stack(o,1).astype(np.float32)
SK=(33,39,53,69,96,102,105,112,114,119,126,129)
for k,s in enumerate(r.v.SC[1:],1):
    t=s[0]
    if any(abs(t-c(q))<0.01 for q in SK): continue
    (E.soft if k%3==0 else E.fast)(t,0.18 if k%3==0 else 0.12,0.3*(-1)**k)
KEYT=lambda t,g=0.5: E.add(t,HQ+'mouse_click.mp3',g*0.55,0.1)
E.thud(0.05,1,0.30); E.latch(w(3),0.34); E.thud(w(3)+0.05,1,0.42); E.add(w(3)+0.05,HQ+'hit_short.mp3',0.30); E.fast(w(9)-0.02,0.30); E.sign(w(12)-0.05,2,0.28)
E.add(c(14),crowd(c(50)-c(14)),0.30); E.add(c(72),crowd(c(89)-c(72),5),0.34); E.sign(w(26)-0.05,3,0.30); E.thud(w(31),1,0.34); E.latch(w(31)-0.05,0.24)
E.soft(c(33)+0.05,0.26); [E.tick(w(i)-0.03,i,0.40) for i in (35,36,37,38)]; [E.tick(w(40)+0.28*k,k,0.40) for k in range(3)]; E.soft(w(43)+0.1,0.28); KEYT(w(50)+0.05,1.4); E.thud(w(50)+0.08,2,0.26)
E.sign(w(55)-0.03,1,0.42); E.add(w(55),HQ+'coins_drop.mp3',0.34); E.add(w(55),HQ+'hit_short.mp3',0.36); E.thud(c(63)+0.05,3,0.28); E.latch(w(67)-0.05,0.36); E.thud(w(67),1,0.30)
E.fast(w(70),0.30); E.thud(w(71),1,0.48); E.add(w(71),HQ+'impact_boom.mp3',0.26); [E.latch(w(82)+0.18*i,0.20,-0.3+0.15*i) for i in range(5)]; E.thud(w(87),2,0.36)
E.add(w(92)-0.05,HQ+'typing.mp3',0.32,0.1,0.8); E.thud(c(96)+0.02,3,0.28); E.add(w(99)-0.05,HQ+'typing.mp3',0.30,-0.1,0.4); E.latch(w(101),0.34); E.thud(w(101),1,0.34)
E.soft(c(105)+0.05,0.34); E.thud(c(105)+0.15,1,0.26); [KEYT(c(110)+0.12+0.22*i,0.8) for i in range(3)]; KEYT(w(113)+0.05,1.4); E.soft(c(114)+0.05,0.28); E.thud(c(114)+0.1,2,0.26); E.fast(c(119)+0.05,0.18); E.latch(w(124),0.30); E.latch(w(126)+0.2,0.20); E.latch(w(128)+0.2,0.20)
[E.tick(w(135)+0.17*k,k,0.42) for k in range(5)]; E.latch(w(138)+0.1,0.28); E.sign(w(146)-0.05,2,0.32)
MK=[(0,1.1),(c(14),0.8),(c(33),0.45),(c(39),0.35),(c(53)-0.05,0.10),(w(55),1.4),(c(63),0.9),(w(67)-0.1,0.10),(c(72)-0.05,0.10),(c(77),0.9),(c(89),0.7),(w(99)-0.1,0.25),(c(102),0.4),(c(105),1.1),(c(114),0.5),(c(129),0.35),(c(139),1.1)]
HK=[(0,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
