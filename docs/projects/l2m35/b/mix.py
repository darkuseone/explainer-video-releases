# l2m35 mix: the drop, the silence round it, the chat, the vanishing sword, the phone.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
def fire(d,seed=2):
    """a long fight: low rumble by code, no tone"""
    n=int(d*SR); q=np.random.RandomState(seed); f=np.fft.rfftfreq(n,1/SR); o=[]
    for k in range(2): x=np.fft.irfft(np.fft.rfft(q.normal(0,1,n))*np.clip((f-45)/60,0,1)*np.exp(-(f/420)**2),n); m=np.interp(np.arange(n),np.arange(0,n,6000),q.uniform(0.35,1,len(range(0,n,6000)))); o.append(env(x/np.abs(x).max()*m,0.15,0.2))
    return np.stack(o,1).astype(np.float32)
SK=(13,24,38,40,71,75,93,101,103,108,114,116,122)
for k,s in enumerate(r.v.SC[1:],1):
    t=s[0]
    if any(abs(t-c(q))<0.01 for q in SK): continue
    (E.soft if k%3==0 else E.fast)(t,0.18 if k%3==0 else 0.12,0.3*(-1)**k)
CLK=lambda t,g=0.7: E.add(t,HQ+'mouse_click.mp3',g*0.6,0.1)
E.thud(0.04,1,0.44); E.sign(0.05,1,0.34); [E.tick(c(4)+0.10*i,i,0.26,-0.3+0.07*i) for i in range(9)]; E.fast(w(10)-0.02,0.40); E.latch(w(12),0.34); E.thud(w(12)+0.02,2,0.30)
E.add(c(13),fire(c(24)-c(13)),0.62); E.thud(c(13)+0.02,3,0.34); E.thud(c(17)+0.02,1,0.34); E.sign(c(17)+0.02,2,0.30); E.add(c(20)+0.05,HQ+'impact_boom.mp3',0.20); E.add(w(23)-0.03,HQ+'impact_boom.mp3',0.40); E.thud(w(23),1,0.50)
E.sign(w(28)-0.15,1,0.36); E.thud(w(28)-0.05,2,0.30); E.latch(w(29)-0.03,0.32); E.latch(w(32)-0.04,0.32); E.thud(w(32),1,0.34)
E.latch(w(39),0.22); E.soft(c(47)+0.05,0.32); CLK(w(56)-0.05,1.2); E.thud(w(56),2,0.24); E.sign(w(62)-0.05,3,0.32); E.add(w(66)-0.05,HQ+'typing.mp3',0.32,0.1,1.1)
E.fast(w(74)+0.02,0.46); E.latch(w(74)+0.12,0.36); E.add(w(81)-0.08,HQ+'chair_drop.mp3',0.10); E.latch(w(81)-0.08,0.36); E.thud(w(81),1,0.36); E.tick(w(86),1,0.34); E.thud(c(92),2,0.22)
E.soft(c(93)+0.05,0.34); E.thud(c(93)+0.15,1,0.26); CLK(w(102)+0.25,1.3); E.soft(c(103)+0.04,0.24); E.latch(w(106)+0.1,0.24); CLK(w(107)+0.1,1.0); E.soft(w(110)-0.05,0.24); E.thud(c(114)+0.05,2,0.24); E.soft(c(116)+0.05,0.26); E.fast(c(122)+0.05,0.20); E.sign(w(130)-0.05,2,0.32)
MK=[(0,0.9),(w(10)-0.1,0.35),(c(13),1.4),(w(23),1.5),(c(24),0.7),(c(33),0.45),(w(39)-0.1,0.10),(c(47),0.35),(c(57),0.5),(c(71)-0.1,0.12),(c(75),0.12),(w(81),0.5),(c(92)-0.05,0.05),(c(93),1.1),(c(116),0.8),(c(125),1.1)]
HK=[(0,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
