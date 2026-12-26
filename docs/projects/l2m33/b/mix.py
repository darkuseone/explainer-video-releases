# l2m33 mix: running feet by code (dirt, grass, water), the map line clicks, the friend's message drops the music, the phone.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
def steps(d,kind='dirt',rate=2.9,seed=1):
    """running feet: soft filtered noise, no tone; every step a little different"""
    n=int(d*SR); q=np.random.RandomState(seed); o=np.zeros((n,2),np.float32); t=0.06; i=0; lo,hi,ln={'dirt':(70,900,0.055),'grass':(300,4200,0.11),'water':(250,2600,0.20)}[kind]
    while t<d-0.02:
        m=int((ln*3.2)*SR); x=np.fft.irfft(np.fft.rfft(q.normal(0,1,m))*np.clip(np.fft.rfftfreq(m,1/SR)/lo,0,1)**2*np.exp(-(np.fft.rfftfreq(m,1/SR)/hi)**2),m); x/=np.abs(x).max()+1e-9
        a=np.arange(m)/SR; x*=np.clip(a/0.006,0,1)*np.exp(-a/ln)*q.uniform(0.7,1.0); p=0.12*(-1)**i; k=int(t*SR); z=min(m,n-k); o[k:k+z,0]+=(x*(1-p))[:z]; o[k:k+z,1]+=(x*(1+p))[:z]; t+=1/rate*q.uniform(0.95,1.05); i+=1
    f=int(0.05*SR); o[-f:]*=np.linspace(1,0,f)[:,None]; return o
ST=lambda a,b,kind,g,seed: E.add(a,steps(b-a,kind,seed=seed),g)
SK=(14,43,57,68,98,101,110,115,118)
for k,s in enumerate(r.v.SC[1:],1):
    t=s[0]
    if any(abs(t-c(q))<0.01 for q in SK): continue
    (E.soft if k%3==0 else E.fast)(t,0.18 if k%3==0 else 0.12,0.3*(-1)**k)
ST(0,c(7),'dirt',0.42,1); E.thud(0.05,1,0.34); E.sign(0.05,2,0.28); E.latch(w(11)-0.05,0.34); E.thud(w(11),2,0.28); E.thud(c(14)+0.02,1,0.34); E.latch(c(14)+0.05,0.24); E.sign(w(25)-0.05,2,0.28)
E.latch(w(36)-0.05,0.28); E.soft(w(38)+0.05,0.36); [E.tick(w(39)+i*0.09,i,0.20,-0.3+i*0.07) for i in range(9)]; E.latch(w(39)+0.05,0.28); E.thud(w(42)+0.05,1,0.34); E.sign(w(46)-0.05,1,0.32); E.add(w(52)-0.1,HQ+'typing.mp3',0.30,0.1,0.6)
ST(c(55),c(57),'dirt',0.42,2); [E.tick(c(57)+i*0.11,i,0.18,-0.3+i*0.05) for i in range(int((c(61)-c(57))/0.11))]; E.latch(w(58),0.28); E.latch(w(60),0.28); ST(c(61),c(70),'dirt',0.36,3); E.thud(w(68)+0.02,1,0.46); E.add(w(68),HQ+'hit_short.mp3',0.36)
ST(c(70),c(76),'dirt',0.36,4); ST(c(76),c(79),'grass',0.42,5); ST(c(81),c(84),'water',0.55,6); ST(c(84),c(89),'dirt',0.36,7); E.sign(w(88)-0.05,2,0.32); ST(c(89),c(98),'dirt',0.62,8); E.thud(c(98)+0.02,3,0.30); ST(c(98),c(101)-0.2,'grass',0.24,9)
E.thud(c(101)+0.02,1,0.40); E.add(c(101),HQ+'crowd_cheer.mp3',0.10,0,1.3); E.add(w(107)-0.1,HQ+'typing.mp3',0.30,0.1,0.5); E.add(w(110)-0.1,HQ+'typing.mp3',0.30,-0.1,0.7); E.soft(w(112)+0.1,0.42); E.latch(w(113)-0.05,0.34); E.thud(w(113)+0.02,1,0.40)
E.soft(c(118)+0.05,0.34); E.thud(c(118)+0.15,1,0.26); E.latch(w(128)+0.30,0.30); E.add(w(129)+0.36,HQ+'mouse_click.mp3',0.6); E.soft(w(129)+0.75,0.34); ST(c(141),c(148),'grass',0.16,10); ST(c(148),r.v.AV0,'dirt',0.36,11); E.sign(w(154)-0.05,2,0.32)
MK=[(0,1.2),(c(14),0.9),(c(32),0.6),(c(43),0.7),(c(55)-0.03,0.4),(c(55),1.2),(c(84),1.2),(c(89),1.6),(c(98),1.6),(c(98)+0.1,0.35),(c(101),1.4),(w(107)-0.15,1.0),(w(107)-0.1,0.15),(c(115),0.15),(c(116),0.8),(c(118),1.1),(c(135),1.0),(c(148),1.2)]
HK=[(0,0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
