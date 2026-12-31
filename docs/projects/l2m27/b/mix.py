# l2m27 mix: the basement hums all night, stops in the morning frost; music lifts on the phone.
import r; from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
for i in range(1,len(r.v.SC)):
    t=r.v.SC[i][0]; (E.soft if i%3==0 else E.fast)(t,0.18 if i%3==0 else 0.12,0.3*(-1)**i)
E.thud(0.05,1,0.3); E.add(c(3)+0.05,ring(),0.10); E.sign(w(8),1,0.32); E.add(w(10),HQ+'coins_drop.mp3',0.22)
p=None; last=-1
for k in range(int(c(11)*100),int(c(16)*100)):
    q=k/100; m=int(r.hm(q))//20
    if p is not None and m!=p and q-last>0.07: E.tick(q,m,0.34); last=q
    p=m
E.latch(c(16)-0.1,0.42); E.add(c(20)-0.05,SX+'ambient/9RAHSu9s7685zOWMjMec.mp3',0.30,-0.2,1.0)
E.add(w(27)-0.1,HQ+'typing.mp3',0.7,-0.4,0.9); E.sign(w(27),2,0.34); E.add(w(27)+0.3,SX+'el17/crowd_murmur_gasp.mp3',0.22,-0.5,0.9)
E.fast(c(30)+0.25,0.3,0.2); E.add(c(30)+0.35,HQ+'hit_short.mp3',0.35); E.add(c(32)+0.1,HQ+'mouse_click.mp3',0.5); E.add(c(33)+0.1,HQ+'mouse_click.mp3',0.5); E.sign(w(35),3)
E.latch(c(37)+0.05,0.4); E.latch(c(41)+0.05,0.4); E.sign(w(48),1,0.36); E.add(w(48)+0.02,HQ+'stamp.mp3',0.0)
E.add(c(49)-0.1,SX+'ambient/s01_wind_howl.mp3',0.26,0.0,c(54)-c(49)+0.3); E.latch(c(49)+0.05,0.4)
for k in range(5): E.thud(c(54)+0.25+k*0.46,1+k%3,0.17,0.3*(-1)**k)
E.add(c(63)+0.0,HQ+'logo_reveal.mp3',0.22); E.sign(w(63),2,0.32); E.soft(c(69)+0.1,0.36); E.thud(c(69)+0.34,1,0.3); E.add(c(71),HQ+'paper_swipe.mp3',0.24)
for i in (72,74,76): E.add(w(i)+0.1,HQ+'paper_swipe.mp3',0.20,0.1); E.tick(w(i)+0.36,i,0.42)
E.sign(w(84),2,0.32)
MK=[(0,0.9),(c(6),0.9),(c(10),1.1),(c(16),0.9),(c(30),1.15),(c(37),0.7),(c(41),0.35),(c(47),0.5),(c(49),0.25),(c(58),0.3),(c(62),0.5),(w(63),1.3),(c(65),0.8),(c(69),1.0),(c(69)+0.3,1.4),(c(80),1.0)]
HK=[(0,1.2),(c(3)-0.03,1.2),(c(3),0.0),(c(6)-0.03,0.0),(c(6),1.2),(c(20),1.5),(c(41),1.2),(c(49)-0.03,1.0),(c(49)+0.05,0.0),(c(62),0.0),(c(62)+0.05,1.0),(c(69),1.0),(c(69)+0.3,0.0),(c(83)-0.03,0.0),(c(83)+0.05,1.0),(r.v.AV0,0.8),(r.v.AV0+0.3,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
