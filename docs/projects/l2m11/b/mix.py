# l2m11 mix: same chain as l2m10 (story voice = ElevenLabs v4 Markus's voice clone, CTA v3 reused from l2m10/v/cta3.wav,
# same dark cinematic bed looped by whole bars and ducked ~-19 dB under the voice). SFX only from audio/sfx/hq, sfx/warm and
# the iPhone-picker ticks (sfx/ui/picker_tick_*); banned sounds from audio/INDEX.md are not used.
import json, subprocess, numpy as np, os
from scipy.io import wavfile
import r
SR=48000; B=os.path.dirname(os.path.abspath(__file__))+'/'
AU='/home/user/explainer-video-releases/audio/'
SX=AU+'sfx/'; HQ=SX+'hq/'
MUS=AU+'music/CuIAqvgYvYSIBrRdLAub.mp3'   # dark cinematic electronic, 124 BPM (ElevenLabs)
_cache={}
def rd(p):
    if p not in _cache:
        raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
        _cache[p]=np.frombuffer(raw,np.float32).reshape(-1,2).copy()
    return _cache[p]
N=int((r.TOT+0.3)*SR)
def put(bus,x,t,g=1.0,pan=0.0,dur=None):
    """add stereo x at time t; pan -1..1 (equal-power balance, 0 = as recorded); dur = cut with a 0.15 s fade-out"""
    x=x.copy()
    if dur is not None:
        n=min(len(x),int(dur*SR)); f=min(n,int(0.15*SR)); x=x[:n]; x[n-f:]*=np.linspace(1,0,f)[:,None]
    a=(pan+1)*np.pi/4; x[:,0]*=np.cos(a)*np.sqrt(2); x[:,1]*=np.sin(a)*np.sqrt(2)
    i=int(round(t*SR))
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(bus)-i)
    if n>0: bus[i:i+n]+=x[:n]*g
def arms(x): x=x[np.abs(x)>1e-3]; return np.sqrt(np.mean(x**2))
vo=np.zeros((N,2),np.float32); mu=np.zeros((N,2),np.float32); fx=np.zeros((N,2),np.float32)
st=rd(B+'../v/story.wav'); put(vo,st,r.OFF)
put(vo,rd(r.L10+'v/cta3.wav'),r.CTA0)           # CTA v3 from l2m10: «А поиграть в мобильную линейку можно по ссылке в шапке профиля, и мы получим бонусы вдвоём»
# music: 0..40 s, then jump back exactly 8 bars (124 BPM) and play on; 60 ms crossfade at the seam
m=rd(MUS); BAR=4*60/124; a=int(40.0*SR); j=int((40.0-8*BAR)*SR); xf=int(0.06*SR); ramp=np.linspace(0,1,xf)[:,None]
tail=m[j:].copy(); seam=m[a:a+xf]*(1-ramp)+tail[:xf]*ramp
bed=np.concatenate([m[:a],seam,tail[xf:]]); put(mu,bed,0.0)
g_duck=arms(st.mean(1))*10**(-19/20)/arms(bed[:int(40*SR)].mean(1))
env=np.abs(vo.mean(1)); k=int(0.05*SR); env=np.convolve(env,np.ones(k)/k,'same')
sm=np.zeros_like(env); a_att=np.exp(-1/(0.03*SR)); a_rel=np.exp(-1/(0.4*SR)); s=0.0
for i in range(0,len(env),48):
    v=env[i]; s=v+(s-v)*(a_att**48 if v>s else a_rel**48); sm[i:i+48]=s
d=np.clip(sm/0.03,0,1); mu*=(g_duck*((1-d)*2.2+d*1.0))[:,None]
e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0.0,len(mu)-e0)[:,None]

w=r.w; c=r.c; SC=r.SC; AV0=r.AV0; DROP=r.DROP; SHR,TCLK=r.SHR,r.TCLK
C=[]   # (t, file, gain, pan[, dur])
def tick_wheel(t0,D,K,g=0.5,g_last=0.6,spread=0.18):
    """iPhone-picker ticks for a counter v=V*eout((t-t0)/D): one tick per 1/K of the value, so they slow down with the digits"""
    last=-1
    for k in range(1,K+1):
        t=t0+D*(1-(1-k/K)**(1/3))
        if t-last<0.028 and k<K: continue
        C.append((t,SX+f'ui/picker_tick_{k%3+1}.wav',g_last if k==K else g*(0.9+0.2*((k*7)%5)/4),spread*(1 if k%2 else -1)))
        last=t
SLAP=SX+'impact/n02b_sticker_slap.mp3'
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def stamp(t,g=0.5,gh=0.45): C.extend([(t+0.09-0.21,HQ+'stamp.mp3',g,0.0),(t+0.09,HQ+'hit_short.mp3',gh,0.0)])
def swipe(t,g=0.32,pan=0.0): C.append((t-0.2,HQ+'paper_swipe.mp3',g,pan))
def boom(t,g=0.55,gh=0.6): C.extend([(t-0.095,HQ+'impact_boom.mp3',g,0.0),(t,HQ+'hit_short.mp3',gh,0.0)])
H_=r.HERO
# hook: LINEAGE III title -> «НЕ ВЫШЛА» stamp
boom(H_[0][0]); stamp(H_[0][3][1],0.6,0.5)
# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell, plain cut = barely-there air (alternating pan)
SKIP={r.c(157)}                         # the final title carries its own boom
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_==0 or any(abs(t0-x)<1e-6 for x in SKIP): continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.14,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.42,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.45,0.0))
# chain NCsoft -> new studio -> PUBG
for k,i in enumerate((10,13,17)): thud(w(i)-0.04,k+1,0.3,(k-1)*0.2)
for i,p in ((18,-0.1),(46,0.1),(65,-0.1),(92,0.1),(105,-0.1),(137,0.1)): C.append((w(i)-0.04,SLAP,0.34,p))   # handwritten notes
thud(w(25)-0.04,1,0.28); thud(w(28)-0.04,2,0.28)                       # LINEAGE III card, producer card
stamp(w(48)-0.04,0.55,0.5)                                              # УВОЛЕН
t40=H_[1][0]; boom(t40,0.45,0.5); tick_wheel(t40,0.6,20,g=0.45)         # ~40 developers
C+=[(t40+0.62,SX+'warm/counter_land_latch.wav',0.42,0.0)]
thud(w(60)-0.04,3,0.32); C.append((w(60)-0.04+0.02,HQ+'logo_reveal.mp3',0.16,0.0))   # BLUEHOLE card
C.append((w(66)-0.1,HQ+'typing.mp3',0.16,0.2,1.2))                      # prosecutors' screen
swipe(w(69)-0.04,0.34,-0.1); stamp(w(70)-0.04,0.55,0.45)               # folder + СЕКРЕТНО
C+=[(w(73)-0.02,HQ+'gavel_x2.mp3',0.4,0.0)]                             # «Суд устанавливает»
thud(w(75)-0.04,1,0.3,-0.15); thud(w(79)-0.04,2,0.3,0.15)              # plan -> Japanese company
thud(w(82)-0.04,3,0.28); thud(w(86)-0.05,1,0.24,0.15)                   # sentence panel rows
thud(w(95)-0.04,2,0.28)                                                 # «миллиарды вон» card
tm=H_[2][0]; boom(tm,0.45,0.5); tick_wheel(tm,0.9,26,g=0.42)            # 2 000 000 000 won
C+=[(tm+0.92,SX+'warm/counter_land_latch.wav',0.42,0.0),(tm+0.55,HQ+'coins_pour.mp3',0.22,0.0,1.0)]
C+=[(w(107)-0.02,HQ+'gavel_x2.mp3',0.45,0.0)]                           # Supreme Court
tz=H_[3][0]; tick_wheel(tz,0.7,22,g=0.42); C+=[(tz-0.09,HQ+'whoosh_fast.mp3',0.3,0.0)]   # ... -> 0
boom(tz+0.7,0.55,0.6)
swipe(w(113)-0.04,0.3,0.1); C.append((w(114),HQ+'typing.mp3',0.12,-0.2,1.0)); C.append((w(114)+1.1,HQ+'hit_short.mp3',0.35,0.0))   # deleting
boom(H_[4][0],0.4,0.45); stamp(H_[4][3][1],0.6,0.5)                     # LINEAGE III ... НЕ ВЫШЛА
for k,i in enumerate((126,130,135,144)): thud(w(i)-0.05,k%3+1,0.28,(k-1.5)*0.12)   # studio timeline
C+=[(w(135)-0.05+0.05,HQ+'hit_short.mp3',0.3,0.0)]                      # PUBG row accent
boom(H_[5][0],0.5,0.55); C.append((H_[5][0]+0.02,HQ+'logo_reveal.mp3',0.18,0.0))   # final LINEAGE III
# ending (v5): card with logos + avatar drops from the top -> link pill -> phone capture rises -> title + badges -> link click
LAND=AV0+DROP
C+=[(AV0+0.2-0.09,HQ+'whoosh_fast.mp3',0.4,0.0),(LAND-0.40,HQ+'chair_drop.mp3',0.6,0.0),(LAND,HQ+'hit_short.mp3',0.5,0.0),
    (LAND+0.02,HQ+'logo_reveal.mp3',0.2,0.0),
    (r.TPH-0.43+0.2,HQ+'whoosh_soft.mp3',0.32,0.0),                                  # phone capture rises in
    (r.TLNK+0.1-0.19,SX+'warm/reveal_slide_thud_1.wav',0.26,0.0),                     # link pill
    (r.TPH+0.35+0.1-0.19,SX+'warm/reveal_slide_thud_2.wav',0.22,0.0),                 # «МОБИЛЬНАЯ LINEAGE 2»
    (r.TPH+0.55+0.1-0.19,SX+'warm/reveal_slide_thud_3.wav',0.18,-0.2),(r.TPH+0.67+0.1-0.19,SX+'warm/reveal_slide_thud_1.wav',0.18,0.2),
    (TCLK,HQ+'mouse_click.mp3',0.75,0.2),(TCLK+0.04,HQ+'sparkle.mp3',0.16,0.2)]
for e in C:
    t,p,g,pan=e[:4]; put(fx,rd(p),t,g,pan,e[4] if len(e)>4 else None)
mix=vo+mu+fx*0.8
fo=int(0.25*SR); e=int(r.TOT*SR); mix[e-fo:e]*=np.linspace(1,0,fo)[:,None]; mix[e:]=0
mix=mix[:int(r.TOT*SR)]
wavfile.write(B+'mix_pre.wav',SR,mix.astype(np.float32))
o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
print('mix ok',j['input_i'],'music gain',round(float(g_duck),3),'sfx events',len(C))
