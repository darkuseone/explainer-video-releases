# l2m31 mix: the vault, the gate at night, a dead quiet chat, one arrow on the stone.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
SK=(5,9,41,39,40,59,64,77,80,95)
for k,s in enumerate(r.v.SC[1:],1):
    t=s[0]
    if any(abs(t-c(q))<0.01 for q in SK): continue
    (E.soft if k%3==0 else E.fast)(t,0.18 if k%3==0 else 0.12,0.3*(-1)**k)
E.thud(0.05,1,0.34); E.sign(w(1)-0.05,1,0.32); E.thud(c(5),2,0.40); E.add(c(5)+0.1,SX+'ambient/s01_wind_howl.mp3',0.16,0.0,2.0) if os.path.exists(SX+'ambient/s01_wind_howl.mp3') else None
E.thud(c(9)+0.1,1,0.34); E.add(c(9)+0.2,FO+'n06b_lift_doors.mp3',0.16,0.0,1.6)
E.sign(w(25)-0.03,2,0.34); E.sign(w(27)+0.05,3,0.32); E.sign(w(34)-0.05,1,0.32); E.latch(w(35),0.30)
for q,n in ((39,1),(40,2),(41,3)): E.thud(c(q),n,0.36,0.2*(-1)**n); E.latch(c(q)+0.05,0.22)
E.add(w(67)-0.05,HQ+'typing.mp3',0.34,0.1,0.7); E.add(w(74)-0.05,HQ+'typing.mp3',0.34,-0.1,0.7)
E.add(c(77),HQ+'chair_drop.mp3',0.34,0.2); E.thud(c(80),1,0.36); E.sign(c(87)+0.02,2,0.30)
E.thud(w(97),3,0.40); E.latch(w(97)+0.05,0.30); E.sign(w(100)-0.05,3,0.28); E.sign(w(103)-0.05,2,0.28)
d=(w(108)-c(104)-0.25)/6
for i in range(6): E.latch(c(104)+0.10+i*d,0.20,0.25*(-1)**i)
E.add(w(108)-0.02,HQ+'impact_boom.mp3',0.36); E.soft(c(112)+0.05,0.34); E.thud(c(112)+0.15,1,0.26); E.sign(w(126)-0.04,2,0.34); E.add(w(126),HQ+'sparkle.mp3',0.12,0.1); E.sign(w(134)-0.04,1,0.38)
MK=[(0,1.1),(c(5),0.7),(c(18),0.9),(c(31),0.8),(c(36),1.1),(c(54),0.6),(c(59)-0.03,0.4),(c(59),0.05),(c(64),0.05),(c(77),0.3),(c(83),0.8),(c(90),0.4),(c(95),0.25),(c(104),0.6),(c(109),0.7),(c(112),1.2),(c(130),1.0)]
HK=[(0,0.0),(c(44)-0.03,0.0),(c(44),1.2),(c(54),0.9),(c(59),1.5),(c(77)-0.03,1.2),(c(77),0.0),(c(109)-0.03,0.0),(c(109),1.2),(c(112),0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
