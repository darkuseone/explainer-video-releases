# l2m26 mix: the hum of the PC and the music live as long as the line does; a click, hiss, silence; dial-up by code.
import r; from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev(); z=w(41)
for i in range(1,len(r.v.SC)):                       # light air on the cuts
    t=r.v.SC[i][0]; (E.soft if i%3==0 else E.fast)(t,0.18 if i%3==0 else 0.12,0.3*(-1)**i)
E.add(0.0,ring(),0.20); E.thud(0.05,1,0.3)
E.add(c(10)+0.02,dialup(1.1),0.10); E.add(w(18)+0.05,busy(),0.26); E.sign(w(18),1)
E.thud(c(26)+0.05,2,0.32); E.add(c(26)+0.1,HQ+'dragon_roar.mp3',0.16,0.0,1.2); E.latch(c(33),0.4)
E.add(c(36),SX+'eif10/heartbeat_pair.wav',0.5); E.add(c(38)-0.02,TICK(0),0.0)
for k,q in enumerate((0.0,0.16,0.30,0.46,0.58,0.74)): E.tick(c(38)+0.15+q,k,0.28,0.1)
E.plug(z+0.02,0.7); E.thud(z+0.12,2,0.35); E.add(c(42),hiss(c(43)-c(42)+0.05),0.42); E.thud(c(43)+0.08,3,0.4); E.thud(c(45)+0.1,1,0.3); E.add(c(45)+0.02,HQ+'hit_short.mp3',0.4)
E.add(c(47)+0.05,dialup(1.15),0.17); E.sign(w(48),2); E.thud(c(52)+0.1,3,0.3); E.add(w(58)-0.1,HQ+'paper_swipe.mp3',0.34); E.thud(w(66)+0.05,2,0.36); E.add(w(66),HQ+'hit_short.mp3',0.4)
for k in range(8): E.tick(w(65)-0.1+k*0.055,k,0.3)
E.soft(c(70)+0.1,0.34); E.thud(c(70)+0.38,1,0.3); E.add(c(76)+0.05,ring(),0.14); E.add(c(80),hiss(w(82)-c(80)),0.18); E.latch(w(82),0.45); E.thud(w(82)+0.25,2,0.3); E.soft(c(84)+0.05,0.32)
MK=[(0,0.9),(c(21),1.0),(c(24),1.15),(c(29)-0.05,1.15),(c(29)+0.1,0.6),(z,0.6),(z+0.06,0.0),(c(55),0.0),(c(55)+0.4,0.6),(c(62),0.6),(c(70),0.8),(c(70)+0.3,1.35),(c(76),1.0),(w(82),0.8),(w(82)+0.08,0.1),(c(84)-0.05,0.1),(c(84)+0.15,1.35)]
HK=[(0,0.7),(c(43)-0.03,1.1),(c(43),0.35),(c(55),0.35),(c(55)+0.1,0.0),(c(68),0.0),(c(68)+0.1,0.8),(c(73),0.0),(c(80),0.0),(c(80)+0.05,1.0),(w(82),1.0),(w(82)+0.1,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
