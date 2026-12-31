# l2m39 mix: one square of Giran. Crowd, then rain, then wind over an empty market; the years tick; silence when the server goes down; a train; one bell-less "sold" hit.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev(); IM=SX+'impact/'; ON=SX+'earshot/onc10v2/'; rs=np.random.RandomState(9)
def noise(d,lo,hi,seed,a=0.2,rl=0.3):
    n=int(d*SR); q=np.random.RandomState(seed); f=np.fft.rfftfreq(n,1/SR); o=[]
    for k in range(2): x=np.fft.irfft(np.fft.rfft(q.normal(0,1,n))*np.clip((f-lo)/(lo*0.8),0,1)*np.exp(-(f/hi)**2),n); o.append(env(x/np.abs(x).max(),a,rl))
    return np.stack(o,1).astype(np.float32)
def rain(d):
    x=noise(d,500,6500,3,0.12,0.45); n=len(x); q=np.random.RandomState(4)
    for i in range(int(d*110)): k=q.randint(0,n-900); m=q.randint(200,800); s=np.sin(2*np.pi*q.uniform(1400,4200)*np.arange(m)/SR)*np.exp(-np.arange(m)/(m*0.22))*q.uniform(.05,.28); p=q.rand(); x[k:k+m,0]+=s*p; x[k:k+m,1]+=s*(1-p)
    return x
def train(d):
    x=noise(d,45,240,7,0.25,0.4); b=noise(d,300,1500,8,0.25,0.4)*0.10; x=x+b; T=0.62; i=0
    while i*T<d-0.4:
        for o,g in ((0,1),(0.11,0.75)): k=int((i*T+o+0.1)*SR); m=int(0.09*SR); x[k:k+m]+=(noise(0.09,90,900,20+i,0.002,0.07)*0.55*g)[:max(0,len(x)-k)]
        i+=1
    return x

def murmur(t,d,g):                                                                     # the first second of the murmur, laid over itself
    a=rd(SX+'el17/crowd_murmur_gasp.mp3',0.05,1.10); n=len(a); h=n//2; W_n=np.hanning(n)[:,None].astype(np.float32); N_=int(d*SR); x=np.zeros((N_+n,2),np.float32)
    for i,k in enumerate(range(0,N_,h)): b=a if i%2 else a[::-1]; x[k:k+n]+=b*W_n
    x=x[:N_]; f=int(0.2*SR); x[:f]*=np.linspace(0,1,f)[:,None]; x[-f:]*=np.linspace(1,0,f)[:,None]; E.add(t,x.astype(np.float32),g)
def years(a,b,n,g=0.34):
    for i in range(n): E.tick(a+(b-a)*(i/n)**0.9,i,g*(0.7+0.3*i/n),0.5*math.sin(i))
import math
WIND=SX+'ambient/s01_wind_howl.mp3'; land=lambda t,n=1,g=0.30: (E.thud(t,n,g),E.latch(t+0.01,g))
# hook
murmur(0.0,w(2),0.30); E.thud(0.03,1,0.36); years(w(2)-0.1,w(6)+0.25,20); E.add(w(2)-0.1,WIND,0.30,0,2.2); E.thud(w(6)+0.24,1,0.4); E.latch(w(9)-0.05,0.42); E.add(w(9)-0.05,HQ+'impact_boom.mp3',0.24)
E.tick(w(12)-0.05,1,0.4); E.soft(w(16)+0.10,0.26,0.5); murmur(c(10),3.0-0.9,0.20)
# 2006
E.plug(c(18)-0.02,0.30); E.soft(c(18)+0.1,0.16); [E.add(w(21)+0.13*i,ON+f'key_{1+i%12}.wav',0.42) for i in range(9)]; E.fast(c(25),0.15); land(w(30)-0.03,2,0.24)
for t,g in ((w(31)+0.02,0.42),(w(31)+0.36,0.42),(w(33)-0.02,0.6)): E.add(t,HQ+'hit_short.mp3',g); E.thud(t,2,g*0.6)
E.soft(w(36)+0.05,0.30); E.thud(w(36)+0.32,1,0.44); E.add(w(36)+0.32,SX+'ui/fit_land.light_fingertip_book.wav',0.7); E.tick(w(37)-0.04,1,0.44); land(c(38),2,0.26); land(w(39)-0.03,1,0.30); E.tick(w(41)-0.03,2,0.44)
E.soft(c(42),0.2); E.soft(r.BAN[0]+0.20,0.16); E.soft(r.BAN[0]+r.BAN[1]-0.05,0.10)
n=14; [E.add(w(48)+(w(55)+0.1-w(48))*i/n,ON+f'key_{1+i%12}.wav',0.55+0.02*i) for i in range(n)]; E.thud(w(55)+0.12,3,0.50); E.add(w(55)+0.12,HQ+'hit_short.mp3',0.30); E.add(w(58)-0.05,ON+'key-return_1.wav',0.8); E.latch(w(58)-0.03,0.36)
E.add(w(59)-0.02,HQ+'impact_boom.mp3',0.46); E.thud(w(59),1,0.55)
# the square
murmur(c(62),c(86)-c(62),0.24); S=w(63)-0.02; E.thud(S,1,0.60); E.add(S,SX+'ui/fit_land.light_fingertip_book.wav',0.8); land(S+0.22,2,0.28); [E.add(w(68)+0.21*i,SX+'ui/fit_land.light_finger_phone.wav',0.34,0.3) for i in range(8)]; E.latch(w(73)+0.05,0.36); [E.tick(w(74)+0.07*i,i,0.26) for i in range(4)]
E.fast(c(77),0.14); E.tick(w(80),1,0.40,0.5); E.tick(w(81)-0.05,2,0.40,0.2); E.add(w(81),SX+'crowd/ooh_0.mp3',0.24); land(w(84)-0.05,1,0.30)
# years go by
E.add(w(87)-0.12,rain(w(88)-w(87)+0.45),0.42); E.add(w(87)-0.1,SX+'bolt9/thunder_roll_far.wav',0.34,0,2.4); E.add(w(88)-0.10,WIND,0.52,0,c(94)-w(88)+0.1); years(w(86),w(93)+0.3,34,0.26); [E.tick(w(91)-0.05+0.05*i,i,0.20,rs.uniform(-.6,.6)) for i in range(9)]; E.thud(w(93)-0.05,1,0.42)
land(w(94)+0.12,3,0.34); E.plug(w(95)-0.03,0.55); E.thud(w(95),1,0.45)
E.soft(c(96)+0.05,0.26); land(w(99)-0.05,2,0.26); S=w(104)-0.02; E.thud(S,1,0.60); E.add(S,SX+'ui/fit_land.light_fingertip_book.wav',0.8); land(S+0.22,2,0.28); E.add(c(103),WIND,0.24,0,2.4)
years(c(109),w(111)+0.25,22); E.add(c(109),WIND,0.34,0,1.3); E.thud(w(111)+0.24,1,0.4)
# the train, the phone
E.add(c(112)-0.05,train(c(125)-c(112)),0.40); E.soft(c(112)+0.02,0.24); E.soft(c(116),0.16); E.thud(w(121)-0.05,1,0.55); E.add(w(121)-0.04,HQ+'logo_reveal.mp3',0.22,0,1.3); E.latch(w(121)-0.04,0.46)
n=20; a,b_=w(122)-0.02,e(124)-0.1; [E.tick(a+(b_-a)*(i/n)**1.3,i,0.26,0.2) for i in range(n)]; E.thud(e(124)-0.08,2,0.46)
E.add(w(125)-0.03,HQ+'impact_boom.mp3',0.40); E.fast(c(126),0.12); E.add(r.w(129)-0.05,HQ+'logo_reveal.mp3',0.24,0,1.6); E.thud(w(129)-0.03,1,0.55); E.latch(w(129)-0.03,0.40)
land(w(132)-0.05,2,0.28); E.soft(c(136),0.16); E.latch(w(137),0.30); E.soft(c(142),0.18); murmur(c(142),r.AV0-c(142),0.16); [E.add(w(143)+0.085*i,ON+f'key_{1+rs.randint(12)}.wav',0.40) for i in range(14)]
MK=[(0,0.9),(w(7),0.8),(w(9)-0.1,0.5),(w(10),1.0),(c(18)-0.1,0.9),(c(18)+0.05,0.7),(w(31),0.9),(w(36)-0.05,0.3),(w(37),0.9),(w(48),0.9),(w(55),1.2),(w(58)-0.1,0.2),(w(59)-0.05,0.05),(w(59),1.1),(c(77),1.0),(w(84),0.5),(w(86)-0.05,0.4),(w(87),0.8),(w(92),0.5),(w(93),0.25),(w(95)-0.05,0.15),(w(95)+0.05,0.0),(c(96)-0.05,0.0),(c(96)+0.1,0.7),(w(104),0.9),(c(112),0.8),(w(119),0.6),(w(120),0.15),(w(121)-0.06,0.0),(w(121)+0.05,1.2),(w(125)-0.1,1.0),(w(125),0.25),(w(128),0.12),(w(129)-0.05,0.0),(w(129)+0.05,1.25),(w(136),1.0),(w(142),1.1)]
HK=[(0,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
