# l2m29 mix: thunder on the boss, near silence at the statue, stone doors, a held breath in the club.
import r; from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev(); BO=SX+'bolt9/'
for i in range(1,len(r.v.SC)):
    t=r.v.SC[i][0]; (E.soft if i%3==0 else E.fast)(t,0.18 if i%3==0 else 0.11,0.3*(-1)**i)
def thunder(t,g=0.4,d=1.6,pan=0.0): E.add(t,BO+'thunder_crack_close.wav',g,pan,d)
thunder(0.30,0.42,1.5); E.thud(0.05,1,0.36); E.add(c(6),BO+'bass_hit_sub.wav',0.22); E.thud(w(11)+0.04,3,0.36)
for k in range(3): E.thud(c(12)+0.16+k*0.28,1+k%3,0.17,0.3*(-1)**k)
E.add(c(17)-0.05,SX+'ambient/s01_wind_howl.mp3',0.26,0.0,c(23)-c(17)+0.3); E.add(c(23)+0.02,HQ+'impact_boom.mp3',0.26); E.add(c(23)+0.35,SX+'foley/n02_plaster_crumble.mp3',1.4,0.2); E.sign(w(29),1,0.34)
E.add(c(30)+0.05,HQ+'logo_reveal.mp3',0.20); E.add(c(41)+0.05,BO+'thunder_roll_far.wav',0.30,0.0,2.0)
thunder(w(48)-0.06,0.44,1.4); thunder(w(50)-0.06,0.30,1.2,0.3); E.add(w(51)-0.10,HQ+'impact_boom.mp3',0.30); E.add(w(53)+0.02,SX+'impact/stinger_metal_heavy_04.ogg',0.26); E.add(c(54),SX+'ambient/s01_wind_howl.mp3',0.18,0.0,c(60)-c(54))
E.add(w(65)-0.02,HQ+'sparkle.mp3',0.18,0.2); E.add(w(67)-0.02,SX+'el17/blade_ignite.mp3',0.16,0.0,0.8); E.add(c(68)+0.0,SX+'foley/n02_plaster_crumble.mp3',1.2,-0.2)
for k in range(3): E.add(w(70)-0.02+k*0.24,TICK(1),0.26,0.2+0.1*k)
for k in range(4): E.thud(c(71)+0.25+k*0.44,1+k%3,0.16+0.03*k,0.15*(-1)**k)
E.sign(w(77),2,0.34);E.add(w(85)+0.05,SX+'crowd/gasp_1.mp3',0.10,0.3)
E.add(w(90)-0.12,SX+'el17/crystal_shatter.mp3',0.26,0.0,1.3); thunder(w(90)+0.03,0.42,1.3); E.add(w(91)-0.05,HQ+'dragon_roar.mp3',0.24,0.0,1.3); E.add(w(93)-0.03,HQ+'impact_boom.mp3',0.5); E.thud(w(93)+0.05,3,0.42); thunder(w(99)-0.03,0.32,1.0,-0.3); E.add(c(105)+0.1,HQ+'hit_short.mp3',0.26)
E.add(w(108)+0.05,SX+'foley/n06b_lift_doors.mp3',0.42,0.0,1.3); E.add(w(112)+0.06,HQ+'impact_boom.mp3',0.62); E.thud(w(112)+0.14,3,0.5); E.add(w(112)+0.25,SX+'foley/n02_plaster_crumble.mp3',1.5); E.sign(w(112)+0.12,2,0.2)
for k in range(5): E.tick(w(119)+k*(w(122)-w(119))/4.6,k,0.44)
E.latch(w(122)+0.02,0.46); E.add(c(123),SX+'ambient/s01_wind_howl.mp3',0.24,0.0,c(129)-c(123)+0.2)
E.soft(c(129)+0.1,0.34); E.thud(c(129)+0.2,1,0.28); E.add(w(130)-0.02,HQ+'paper_swipe.mp3',0.20,0.1); E.add(w(131)-0.2,TICK(1),0.4,0.1); E.add(w(132)-0.08,HQ+'paper_swipe.mp3',0.26,0.2); E.latch(w(132)+0.34,0.34,0.2)
E.add(c(138)+0.02,BO+'thunder_roll_far.wav',0.28,0.0,1.7);
MK=[(0,1.2),(c(6),0.8),(c(17),1.0),(c(23),0.35),(c(30),1.0),(c(47),1.2),(c(51),0.35),(c(60),1.1),(c(68)-0.05,1.1),(c(68)+0.05,0.08),(c(78),0.12),(c(86),0.3),(w(90),0.2),(w(90)+0.2,1.4),(c(100)-0.05,1.2),(c(100)+0.05,0.05),(c(105),0.1),(c(105)+0.1,1.2),(w(112)+0.06,1.2),(w(112)+0.2,0.3),(c(117),0.7),(c(123),0.8),(c(129),1.3),(c(138),0.6),(c(144),0.9)]
HK=[(0,0.0),(c(6)-0.03,0.0),(c(6),1.1),(c(17)-0.03,1.1),(c(17),0.0),(c(60)-0.03,0.0),(c(60),1.1),(c(68)-0.03,1.1),(c(68),0.0),(c(78)-0.03,0.0),(c(78),1.3),(c(86)-0.03,1.3),(c(86),0.0),(c(100)-0.03,0.0),(c(100),1.4),(c(108)-0.03,1.2),(c(108),0.0),(c(117)-0.03,0.0),(c(117),1.1),(c(123),0.0),(c(144)-0.03,0.0),(c(144),1.2),(r.v.AV0,0.9),(r.v.AV0+0.3,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
