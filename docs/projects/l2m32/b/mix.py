# l2m32 mix: calm party, one word in the chat, a rumble that grows until it hits, silence, tea.
import os,sys,r; sys.path.insert(0,os.path.abspath(r.B+"../../l2m26/b")); from kmix import *
w,c,e=r.w,r.c,r.e; E=Ev()
def rumble(d,seed=2):
    """low stampede by code: filtered noise with uneven footfalls, grows to the end"""
    n=int(d*SR); q=np.random.RandomState(seed); x=q.normal(0,1,n); f=np.fft.rfft(x); h=np.fft.rfftfreq(n,1/SR); f*=np.clip(h/38,0,1)**2*np.exp(-(h/150)**2); x=np.fft.irfft(f,n); x/=np.abs(x).max(); a=np.full(n,0.45); i=0
    while i<n: k=min(n-i,int(0.11*SR)); a[i:i+k]+=np.exp(-np.arange(k)/(0.03*SR))*q.uniform(.4,1); i+=int(q.uniform(0.045,0.10)*SR)
    return st2(env(x*a*np.linspace(0.25,1,n)**1.4,0.05,0.12))
SK=(6,10,29,31,33,44,56,59,68,71,74,81)
for k,s in enumerate(r.v.SC[1:],1):
    t=s[0]
    if any(abs(t-c(q))<0.01 for q in SK): continue
    (E.soft if k%3==0 else E.fast)(t,0.18 if k%3==0 else 0.12,0.3*(-1)**k)
E.add(0.0,rumble(c(10)+0.2),0.55); E.thud(0.05,1,0.34); E.sign(w(6),2,0.30); E.thud(c(10)+0.02,1,0.42); E.sign(w(12)-0.05,1,0.36)
E.sign(w(23)-0.05,2,0.30); [E.latch(c(24)+i*0.085,0.13,0.05*i-0.2) for i in range(9)]; E.thud(c(29)+0.02,2,0.30); E.latch(c(31)+0.03,0.24); E.latch(c(33)+0.03,0.24)
E.latch(c(38)+0.05,0.20); E.latch(c(38)+0.40,0.20); E.add(c(44)-0.02,HQ+'impact_boom.mp3',0.46); E.thud(c(44),1,0.42); E.latch(c(44),0.30)
E.add(c(45),rumble(w(70)-c(45),5),0.85); E.thud(c(59)+0.02,2,0.36); E.thud(c(68)+0.02,3,0.34); E.add(w(70),HQ+'chair_drop.mp3',0.40); E.thud(w(70)+0.05,1,0.42)
E.thud(c(74)+0.02,2,0.30); E.latch(w(80),0.24); E.thud(c(81)+0.02,3,0.32); E.latch(w(83)-0.1,0.34); E.latch(w(92)-0.05,0.34); E.thud(w(92),1,0.30)
E.add(w(101)-0.05,HQ+'typing.mp3',0.32,0.1,0.6); E.add(w(103)-0.05,HQ+'typing.mp3',0.32,-0.1,0.5)
E.soft(c(108)+0.05,0.34); E.thud(c(108)+0.15,1,0.26); E.add(c(124),rumble(r.v.AV0-c(124),9),0.45); E.sign(w(134)-0.05,2,0.34); E.sign(w(138)-0.05,1,0.38)
MK=[(0,1.0),(c(10),0.9),(c(18),0.7),(c(38),0.55),(c(44)-0.03,0.3),(c(44),1.4),(c(56),1.0),(c(68),1.4),(w(70),0.15),(c(71),0.1),(c(78),0.5),(c(84),0.25),(c(101),0.35),(c(105),0.8),(c(108),1.2),(c(124),0.7),(c(129),1.0)]
HK=[(0,0.0),(c(13)-0.03,0.0),(c(13),1.2),(c(18),0.6),(c(44)-0.03,0.6),(c(44),0.0),(w(70),0.6),(c(84),1.0),(c(105)-0.03,0.9),(c(105),0.0),(r.TOT,0.0)]
render(r,r.B,E,MK,HK)
