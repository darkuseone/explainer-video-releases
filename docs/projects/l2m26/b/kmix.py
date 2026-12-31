# Shared mix of l2m26/l2m27: story voice + CTA v3 (l2m10), series bed ducked under the voice, bank SFX, PC hum, -14 LUFS.
import json,subprocess,os,numpy as np
from scipy.io import wavfile
SR=48000; AU=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../audio')+'/'; SX=AU+'sfx/'; HQ=SX+'hq/'; FO=SX+'foley/'; W_=SX+'warm/'
_c={}
def rd(p,ss=None,to=None,af=None):
    k=(p,ss,to,af)
    if k not in _c:
        cmd=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-to',str(to)] if to is not None else [])+['-i',p]+(['-af',af] if af else [])
        _c[k]=np.frombuffer(subprocess.run(cmd+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
    return _c[k]
def arms(x): x=x[np.abs(x)>1e-3]; return float(np.sqrt(np.mean(x**2)))
def st2(x): return np.repeat(x[:,None],2,1).astype(np.float32)
def env(x,a=0.01,r=0.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/r,0,1)
def hiss(d,g=0.2,seed=1):
    r=np.random.RandomState(seed).normal(0,1,int(d*SR)); f=np.fft.rfft(r); q=np.fft.rfftfreq(len(r),1/SR); f*=np.clip(q/900,0,1)*np.exp(-(q/5200)**2); x=np.fft.irfft(f,len(r)); return st2(env(x/np.abs(x).max()*g,0.02,0.12))
def dialup(d):
    """dial-up by code: touch tones, answer tone, handshake noise, telephone band"""
    n=int(d*SR); t=np.arange(n)/SR; x=np.zeros(n); lo,hi=(697,770,852,941),(1209,1336,1477); u=0.0
    for k,(a,b) in enumerate(((2,1),(0,2),(1,0),(3,1),(2,2),(1,1),(0,0))):
        i,j=int(u*SR),int((u+0.055)*SR); x[i:j]+=env(np.sin(2*np.pi*lo[a]*t[:j-i])+np.sin(2*np.pi*hi[b]*t[:j-i]),0.003,0.006)*0.45; u+=0.08
    a=int(0.60*SR); b=int(min(d,0.82)*SR); x[a:b]+=env(np.sin(2*np.pi*2100*t[:b-a]),0.01,0.02)*0.4
    if d>0.85: m=n-b; q=t[:m]; r=np.random.RandomState(3).normal(0,1,m); x[b:]+=env(0.35*np.sin(2*np.pi*(1200+600*np.sign(np.sin(2*np.pi*75*q)))*q)+0.30*np.convolve(r,np.ones(9)/9,'same'),0.01,0.1)
    f=np.fft.rfft(x); q=np.fft.rfftfreq(n,1/SR); f*=np.clip((q-250)/150,0,1)*np.clip((3600-q)/400,0,1); return st2(np.fft.irfft(f,n))
def ring(): return rd(FO+'n08_phone_ring_hangup.mp3',0.0,0.98)
def busy(): return rd(FO+'n08_phone_ring_hangup.mp3',2.02,2.8)
TICK=lambda k: SX+f'ui/picker_tick_{k%3+1}.wav'
class Ev(list):
    def add(s,t,p,g=0.3,pan=0.0,dur=None): s.append((t,p,g,pan,dur))
    def thud(s,t,n=1,g=0.28,pan=0.0): s.add(t-0.13,W_+f'reveal_slide_thud_{n}.wav',g,pan)
    def soft(s,t,g=0.28,pan=0.0): s.add(t-0.33,HQ+'whoosh_soft.mp3',g,pan)
    def fast(s,t,g=0.2,pan=0.0): s.add(t-0.09,HQ+'whoosh_fast.mp3',g,pan)
    def tick(s,t,k=0,g=0.4,pan=0.15): s.add(t,TICK(k),g,pan)
    def latch(s,t,g=0.4,pan=0.0): s.add(t,W_+'counter_land_latch.wav',g,pan)
    def sign(s,t,n=1,g=0.28): s.thud(t+0.05,n,g); s.tick(t+0.04,n,0.34)
    def plug(s,t,g=0.5): s.add(t,FO+'n18_plug_pull.mp3',g)
def render(r,B,E,MK,HK):
    N=int((r.TOT+0.3)*SR); vo,mu,fx=[np.zeros((N,2),np.float32) for _ in range(3)]
    def put(bus,x,t,g=1.0,pan=0.0,dur=None):
        x=x.copy()
        if dur: n=min(len(x),int(dur*SR)); f=min(n,int(0.15*SR)); x=x[:n]; x[n-f:]*=np.linspace(1,0,f)[:,None]
        a=(pan+1)*np.pi/4; x[:,0]*=np.cos(a)*np.sqrt(2); x[:,1]*=np.sin(a)*np.sqrt(2); i=int(round(t*SR))
        if i<0: x=x[-i:]; i=0
        n=min(len(x),N-i)
        if n>0: bus[i:i+n]+=x[:n]*g
    K=r.kit; v=K.v; st=rd(B+'../v/story.wav'); put(vo,st,K.OFF); put(vo,rd(AU+'../docs/projects/l2m10/v/cta3.wav'),v.CTA0)
    bed=rd(AU+'music/CuIAqvgYvYSIBrRdLAub.mp3')[:N]; put(mu,bed,0.0); gd=arms(st.mean(1))*10**(-19/20)/arms(bed.mean(1))
    en=np.convolve(np.abs(vo.mean(1)),np.ones(2400)/2400,'same'); sm=np.zeros(N); s=0.0; A,Rr=np.exp(-48/(0.03*SR)),np.exp(-48/(0.4*SR))
    for i in range(0,N,48): q=en[i]; s=q+(s-q)*(A if q>s else Rr); sm[i:i+48]=s
    d=np.clip(sm/0.03,0,1); tt=np.arange(N)/SR; mu*=(gd*((1-d)*2.2+d))[:,None]
    AV=v.AV0; LAND=AV+0.30; MK=MK+[(AV-0.05,0.8),(AV+0.1,0.6),(LAND,1.0),(r.TOT,1.0)]; mu*=np.interp(tt,*zip(*MK))[:,None]
    e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0,N-e0)[:,None]
    h=rd(SX+'ambient/oven_hum.wav',af='lowpass=f=1400'); x=h.copy(); n=int(0.35*SR); q=np.linspace(0,1,n)[:,None]
    while len(x)<N: x=np.concatenate([x[:-n],x[-n:]*(1-q)+h[:n]*q,h[n:]])
    x=x[:N]/arms(h.mean(1))*arms(st.mean(1))*10**(-27/20); fx+=(x*np.interp(tt,*zip(*HK))[:,None]).astype(np.float32)
    TL=LAND+0.35; TP=v.CTA0+0.66-0.12; TC=v.CTA0+2.04
    E.add(AV+0.11,HQ+'whoosh_fast.mp3',0.4); E.add(LAND-0.40,HQ+'chair_drop.mp3',0.6); E.add(LAND,HQ+'hit_short.mp3',0.5); E.add(LAND+0.02,HQ+'logo_reveal.mp3',0.2); E.add(TP-0.23,HQ+'whoosh_soft.mp3',0.32)
    for t,k,g in ((TL-0.09,1,0.26),(TP+0.26,2,0.22),(TP+0.46,3,0.18),(TP+0.58,1,0.18)): E.add(t,W_+f'reveal_slide_thud_{k}.wav',g)
    E.add(TC,HQ+'mouse_click.mp3',0.75,0.2); E.add(TC+0.04,HQ+'sparkle.mp3',0.16,0.2)
    for t,p,g,pan,dur in E: put(fx,p if isinstance(p,np.ndarray) else rd(p),t,g,pan,dur)
    m=vo+mu+fx*0.8; e=int(r.TOT*SR); f=int(0.25*SR); m=m[:e]; m[e-f:]*=np.linspace(1,0,f)[:,None]; m=np.concatenate([np.zeros((int(round(K.COVER/K.FPS*SR)),2),np.float32),m]); wavfile.write(B+'mix_pre.wav',SR,m.astype(np.float32))
    o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
    v_=float(20*np.log10(arms(vo.mean(1)))); print('mix ok',j['input_i'],'LUFS in, voice rms',round(v_,1),'fx rms',round(float(20*np.log10(arms(fx.mean(1)*0.8))),1),'events',len(E))
