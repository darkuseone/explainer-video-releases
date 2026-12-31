# l2m38 mix: an old computer at night: its fan, a mechanical keyboard, mouse clicks, windows that land; silence where the healer is silent; one relay click when the nick lights up.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev(); IM=SX+'impact/'; ON=SX+'earshot/onc10v2/'
def fan(d,seed=4):
    n=int(d*SR); q=np.random.RandomState(seed); f=np.fft.rfftfreq(n,1/SR); o=[]
    for k in range(2): x=np.fft.irfft(np.fft.rfft(q.normal(0,1,n))*np.clip((f-70)/80,0,1)*np.exp(-(f/560)**2),n); o.append(env(x/np.abs(x).max(),0.15,0.12))
    return np.stack(o,1).astype(np.float32)
rs=np.random.RandomState(5)
def keys(a,b,n,g=0.5):
    for i in range(n): E.add(a+(b-a)*(i+0.3*rs.rand())/n,ON+f'key_{1+rs.randint(12)}.wav',g*(0.8+0.4*rs.rand()),0.2*rs.uniform(-1,1))
CLK=lambda t,g=0.6: E.add(t,HQ+'mouse_click.mp3',g,0.1)
knock=lambda t,g=0.5: (E.add(t,SX+'ui/fit_land.light_fingertip_book.wav',g,-0.1),E.add(t+0.13,SX+'ui/fit_land.light_fingertip_book.wav',g*0.85,0.1))
land=lambda t,n=1,g=0.26: (E.thud(t,n,g),E.latch(t+0.01,g*0.9))
for k,(t0,d,q,dip) in enumerate(r.KEYS()[2:]):                                       # flights of the camera
    if t0>w(99) and t0<w(129) or t0<0: continue
    (E.fast if d<0.52 else E.soft)(t0+(0 if d<0.52 else 0.08),0.15+0.16*dip,0.3*(-1)**k)
E.add(0.0,fan(w(89)),0.20); E.thud(0.03,1,0.36); knock(0.10,0.4); keys(w(4)-0.06,w(7)+0.22,12,0.6); E.add(w(7)+0.27,ON+'key-return_1.wav',0.7)
n=26; a,b_=w(9),w(12); [E.tick(a+(b_-a)*(i/n)**0.85,i,0.30,0.2) for i in range(n)]; E.thud(w(12)-0.02,1,0.5); E.latch(w(12)-0.02,0.44); E.add(w(12)-0.02,HQ+'impact_boom.mp3',0.24)
[E.tick(w(13)-0.10+0.045*i,i,0.18,-0.2) for i in range(9)]
for i in range(4): E.add(w(17)+0.02+0.36*i,HQ+'hit_short.mp3',0.24); 
E.latch(w(22)-0.03,0.40); keys(w(27)-0.06,w(30)+0.22,12,0.6); E.add(w(30)+0.26,ON+'key-return_2.wav',0.7); E.thud(w(33)-0.03,2,0.42); E.add(w(34)+0.1,HQ+'impact_boom.mp3',0.18)
E.soft(r.BAN[0]+0.20,0.18); E.soft(r.BAN[0]+r.BAN[1]-0.05,0.10); [E.add(w(37)+0.1+0.33*i,HQ+'hit_short.mp3',0.22) for i in range(3)]
E.tick(w(40)-0.02,1,0.44); E.latch(w(40)-0.02,0.24); E.tick(w(42)-0.02,2,0.44); E.latch(w(42)-0.02,0.24)
for i in range(5): t=w(43)-0.08+i*0.17; keys(t-0.10,t+0.06,4,0.55); knock(t,0.30)
for i in range(16): E.add(w(46)-0.04+0.46*i/16,SX+'ui/fit_land.light_finger_phone.wav',0.30+0.016*i,-0.5+i*0.06)
E.thud(w(46)+0.44,1,0.5); E.thud(w(49),2,0.3)
for i in range(4): E.thud(w(51)+i*0.17,1+i%3,0.36); E.add(w(51)+i*0.17,HQ+'hit_short.mp3',0.30)
E.add(w(53)-0.05,HQ+'impact_boom.mp3',0.44); [land(w(53)-0.04+i*0.055,1+i%3,0.15) for i in range(8)]
land(w(55)-0.12,2); keys(w(59)-0.12,e(60)-0.05,8,0.6); E.add(e(60)+0.03,ON+'key-return_1.wav',0.8); knock(w(62)-0.02,0.34)
for i in (64,66,69): E.soft(w(i)-0.02,0.22); E.tick(w(i)-0.05,i,0.36); E.latch(w(i)-0.04,0.22)
land(w(71)-0.06,1,0.34); CLK(w(79)+0.0,0.8); E.latch(w(79)+0.27,0.28); [E.tick(w(80)-0.05+0.07*i,i,0.20) for i in range(10)]
E.add(w(80)+0.55,HQ+'hit_short.mp3',0.22); E.add(w(84)-0.05,hiss(0.75,0.20)); [E.tick(w(84)+0.05*i,i,0.12,rs.uniform(-0.6,0.6)) for i in range(12)]
E.soft(w(86)-0.06,0.24); E.plug(w(89)-0.05,0.42); E.thud(w(89),1,0.4); E.add(w(91)+0.05,HQ+'whoosh_soft.mp3',0.20)
E.soft(c(94)+0.05,0.30); E.thud(c(94)+0.12,1,0.24); E.soft(w(101)-0.03,0.16); E.fast(w(104)-0.06,0.14); knock(w(108)-0.08,0.42)
E.add(w(110)-0.03,SX+'ui/fit_click_floss_lid.wav',0.60); E.thud(w(110),1,0.50); E.add(w(110)-0.02,HQ+'logo_reveal.mp3',0.18,0,1.2)
land(w(111)-0.03,2,0.24); keys(w(113)-0.05,w(113)+1.55,20,0.42); E.soft(w(118)-0.05,0.18); knock(w(120)-0.05,0.46); knock(w(125)-0.05,0.46); E.thud(w(128)-0.02,2,0.30)
E.fast(w(129)-0.08,0.20); CLK(w(129)+0.12,0.6); E.add(w(129),fan(r.AV0-w(129)+0.1,6),0.16); land(w(135)-0.03,2,0.26); CLK(w(138)+0.1,0.8); E.latch(w(138)+0.12,0.30)
MK=[(0,0.9),(w(9)-0.05,0.8),(w(12)-0.1,0.6),(w(12)+0.1,1.2),(w(23)-0.1,1.1),(w(27)-0.1,0.35),(w(31),0.3),(w(34),1.1),(w(47)-0.1,1.2),(w(47)+0.05,0.12),(w(50),0.5),(w(53)-0.1,0.7),(w(54)+0.1,0.10),(w(59),0.25),(e(60)+0.1,0.03),(w(62),0.10),(w(64),0.5),(w(69),0.6),(w(71)-0.1,0.25),(w(78),0.08),(w(80),0.7),(w(86),0.6),(w(89)-0.05,0.3),(w(89)+0.1,0.0),(w(91),0.08),(c(94)-0.05,0.15),(c(94)+0.1,1.1),(w(104),0.9),(w(107)+0.2,0.08),(w(110)-0.05,0.02),(w(110)+0.05,1.2),(w(118),0.9),(w(123),0.35),(w(128)+0.2,1.3),(w(138),1.2)]
HK=[(0,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
