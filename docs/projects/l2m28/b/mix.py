# l2m28 mix: kitchen and CRT hum, silence when she stands in front of the monitor, warm bed over the soup.
import r; from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
for i in range(1,len(r.v.SC)):
    t=r.v.SC[i][0]
    if i in (10,11): continue
    (E.soft if i%3==0 else E.fast)(t,0.18 if i%3==0 else 0.12,0.3*(-1)**i)
E.thud(0.05,1,0.32); E.add(c(6)+0.3,HQ+'typing.mp3',0.35,0.2,1.2); E.add(c(14)+0.25,W_+'counter_land_latch.wav',0.22,-0.2)
E.add(c(16)+0.12,SX+'impact/n04_door_knock.mp3',0.34,-0.4,1.1); E.sign(w(19),1,0.32); E.add(c(21)+0.2,HQ+'hit_short.mp3',0.24,0.3); E.sign(w(28),2,0.34)
for k in range(8): E.tick(w(35)+k*0.06,k,0.30)
E.add(w(37)-0.02,HQ+'hit_short.mp3',0.42); E.thud(w(37)+0.05,3,0.3)
p=None; last=-1
for k in range(int(c(49)*100),int(w(52)*100)+4):
    q=k/100; m=int(r.hm(q))//4
    if p is not None and m!=p and q-last>0.07: E.tick(q,m,0.34); last=q
    p=m
E.latch(w(52)+0.02,0.42); E.thud(w(56)+0.1,2,0.20,-0.2); E.thud(w(57)+0.2,3,0.24,0.0); E.thud(w(61)+0.12,1,0.48); E.add(w(61)-0.05,SX+'foley/n19_fabric_drag.mp3',0.30,0.0,0.7)
E.add(c(66)+0.1,HQ+'typing.mp3',0.75,0.2,0.9); E.sign(w(69),2,0.36); E.add(w(69)+0.02,HQ+'hit_short.mp3',0.3); E.add(w(69)+0.1,SX+'crowd/gasp_0.mp3',0.18,0.3)
E.thud(w(71)+0.02,3,0.32); E.latch(w(73)+0.05,0.32); E.sign(w(77),1,0.32)
for k in range(9): E.tick(c(78)+0.03+k*0.06,k,0.30)
E.latch(w(80)+0.02,0.42); E.sign(w(86),3,0.32)
E.soft(c(87)+0.1,0.34); E.thud(c(87)+0.2,1,0.28); E.latch(w(98)+0.16,0.42,0.1); E.add(w(102)+0.02,TICK(1),0.42,0.1); E.add(w(103)+0.12,TICK(1),0.5,0.15); E.add(w(103)+0.18,HQ+'sparkle.mp3',0.14,0.15)
E.add(c(104)+0.15,HQ+'hit_short.mp3',0.14,0.2); E.add(w(107)+0.1,HQ+'hit_short.mp3',0.14,0.2); E.add(w(113)-0.02,SX+'ui/picker_tick_2.wav',0.5,0.3); E.latch(w(114)+0.1,0.24,0.3); E.add(w(115),HQ+'logo_reveal.mp3',0.18)
MK=[(0,0.9),(c(6),1.0),(c(14),0.7),(c(21),1.1),(c(32),1.2),(c(38),0.9),(c(45),0.7),(c(53)-0.05,0.5),(c(53)+0.1,0.22),(c(65),0.15),(c(66),1.0),(c(70),0.45),(c(74),0.5),(c(78),0.8),(c(87),1.1),(c(98),1.3),(c(121),1.1)]
HK=[(0,1.2),(c(14)-0.03,1.2),(c(14),0.25),(c(21)-0.03,0.25),(c(21),1.3),(c(53),0.9),(c(60),1.3),(c(72)-0.03,1.2),(c(72),0.2),(c(74),0.8),(c(87),0.8),(c(87)+0.3,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
