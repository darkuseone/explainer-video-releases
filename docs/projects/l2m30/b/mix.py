# l2m30 mix: metro and snow, paper and ink, the tube wakes up, the character crumbles to dust.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
SK=(15,16,17,18)
for i in range(1,len(r.v.SC)):
    t=r.v.SC[i][0]
    if i in SK: continue
    (E.soft if i%3==0 else E.fast)(t,0.18 if i%3==0 else 0.12,0.3*(-1)**i)
E.thud(0.05,1,0.34); E.sign(w(4)-0.04,1,0.36); E.latch(w(5)+0.02,0.34); E.add(c(11)-0.05,HQ+'whoosh_fast.mp3',0.42,-0.4); E.thud(c(11)+0.15,3,0.34,0.3)
E.add(c(25)+0.2,HQ+'typing.mp3',0.32,0.2,1.1); E.add(w(42)+0.0,SX+'foley/n19_fabric_drag.mp3',0.20,0.0,1.0); E.add(c(47)+0.05,SX+'foley/n19_fabric_drag.mp3',0.26,-0.2,0.5); E.sign(w(48)-0.02,2,0.34)
for k in range(4): E.thud(c(50)+0.05+k*0.42,2+k%2,0.13,0.1*(-1)**k)
E.latch(w(56)+0.0,0.40); E.add(w(56)+0.02,HQ+'hit_short.mp3',0.22); E.sign(w(61)-0.03,3,0.34)
E.add(c(65)+0.2,SX+'crowd/ooh_0.mp3',0.10,0.2) if os.path.exists(SX+'crowd/ooh_0.mp3') else None
E.add(c(74)-0.02,HQ+'impact_boom.mp3',0.42); E.thud(c(74),1,0.40); E.thud(c(77),2,0.36); E.latch(w(77),0.28); E.thud(c(79),3,0.38); E.thud(c(81),1,0.36); E.latch(w(83),0.28)
for q in (w(87)-0.1,w(88),w(89)+0.05): E.latch(q,0.24,0.2)
E.add(w(97)-0.05,HQ+'typing.mp3',0.40,0.1,0.5); E.latch(w(97)+0.5,0.24); E.add(w(103)-0.05,HQ+'typing.mp3',0.30,0.1,0.6); E.thud(w(103),1,0.38); E.add(w(105),HQ+'hit_short.mp3',0.26)
E.add(w(110),SX+'foley/n02_plaster_crumble.mp3',0.40,0.0,1.6)
E.soft(c(114)+0.05,0.34); E.thud(c(114)+0.15,1,0.26); E.sign(w(130)-0.04,2,0.34); E.add(w(130),HQ+'sparkle.mp3',0.12,0.1); E.sign(w(135)-0.04,1,0.38)
MK=[(0,0.9),(c(15),0.8),(c(25),1.0),(c(34),0.9),(c(50),0.6),(c(53),0.45),(c(54),0.8),(c(65),1.2),(c(71),0.6),(c(74)-0.03,0.4),(c(74),1.3),(c(85),0.9),(c(90),0.45),(c(100),0.8),(c(106),0.6),(c(113),0.4),(c(114),1.2),(c(132),1.0)]
HK=[(0,0.0),(c(15)-0.03,0.0),(c(15),1.2),(c(19)-0.03,1.2),(c(19),0.2),(c(25),1.2),(c(34)-0.03,1.2),(c(34),0.0),(w(56)-0.03,0.0),(w(56),1.2),(c(59),0.5),(c(90),0.9),(c(95),0.3),(c(106),0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
