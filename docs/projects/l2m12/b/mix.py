# l2m12 mix: same chain as l2m10/l2m11 (story voice = ElevenLabs v4 Markus's voice clone, CTA v3 reused from l2m10/v/cta3.wav,
# same dark cinematic bed looped by whole bars and ducked ~-19 dB under the voice). SFX only from audio/sfx/hq, sfx/warm, the iPhone-picker ticks
# (sfx/ui/picker_tick_*) and a few ElevenLabs foley/ambient files (plug pull, neon buzz, digital glitch); banned sounds from audio/INDEX.md are not used.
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
FO=SX+'foley/'; AMB_=SX+'ambient/'
H_=r.HERO
def plug(t,g=0.55): C.extend([(t-0.06,FO+'n18_plug_pull.mp3',g,0.0),(t,HQ+'hit_short.mp3',0.4,0.0)])
# hook: server room hum + LINEAGE 2 title -> «ОБЕСТОЧЕНА» stamp -> power cut
C.append((0.0,AMB_+'s03_neon_buzz.mp3',0.18,0.0,w(8)+0.12))
boom(H_[0][0],0.45,0.5); stamp(H_[0][3][1],0.6,0.5); plug(w(8)+0.12)
# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell, plain cut = barely-there air (alternating pan)
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_==0: continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.14,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.42,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.45,0.0))
for i,p in ((15,-0.1),(33,0.1),(73,-0.1),(89,0.1),(102,-0.1),(131,0.1)): C.append((w(i)-0.04,SLAP,0.34,p))   # handwritten notes
thud(w(17)-0.04,1,0.3); thud(w(23)-0.04,2,0.3); stamp(w(27)-0.04,0.5,0.45)          # ЯПОНСКИЕ СЕРВЕРА, ИЗ-ЗА ГРАНИЦЫ, ЗАПРЕЩЕНО
C.append((c(29)+0.1,HQ+'typing.mp3',0.15,0.2,1.6))                                    # dorm PC
thud(w(39)-0.04,3,0.32); thud(w(43)-0.04,1,0.28,0.15); thud(w(45)-0.04,2,0.28,-0.15)  # proxy diagram
C.append((w(45)+0.3,HQ+'stealth_shimmer.mp3',0.12,0.0,1.2))                           # traffic dots
C.append((w(49)-0.05,HQ+'coins_drop.mp3',0.3,0.1))                                    # «фармят адену»
for k,i in enumerate((55,56,58)): thud(w(i)-0.05,k+1,0.26,(k-1)*0.15)                 # auction rows
stamp(w(59)-0.04,0.5,0.45); C.append((w(59),HQ+'coins_pour.mp3',0.2,0.0,0.9))         # ПРОДАНО
t1=H_[1][0]; boom(t1,0.45,0.5); tick_wheel(t1,0.9,26,g=0.42); C.append((t1+0.92,SX+'warm/counter_land_latch.wav',0.42,0.0))   # 10 000 000
t2=H_[2][0]; tick_wheel(t2,0.6,20,g=0.4); C.append((t2+0.62,SX+'warm/counter_land_latch.wav',0.4,0.0)); C.append((t2-0.09,HQ+'whoosh_fast.mp3',0.3,0.0))   # $90 000
C.append((w(77)-0.04,SX+'ui/RfX9NkwHXVNvcQqj2BQv.mp3',0.22,0.0,0.6))                  # login error
thud(w(83)-0.04,2,0.3); stamp(w(88)-0.04,0.55,0.45)                                   # ПРЕДУПРЕЖДЕНИЕ, БЕСПОЛЕЗНО
tl=w(91)-0.04; tick_wheel(tl,1.4,27,g=0.36)                                           # load meter 0 -> 135 %
C.append((tl+1.0,AMB_+'s03_neon_buzz.mp3',0.22,0.0,w(100)+0.1-(tl+1.0)))             # overload hum until the cut
boom(H_[3][0],0.5,0.55); plug(w(100)+0.1,0.6)                                         # 2 МИНУТЫ + power cut
stamp(w(105)-0.04,0.55,0.5)                                                           # АРЕСТ
for k,i in enumerate((109,113,116,119)): thud(w(i)-0.05,k%3+1,0.26,(k-1.5)*0.1)       # charge rows
for i in (109,113): C.append((w(i)+0.3-0.2,HQ+'paper_swipe.mp3',0.3,0.0))             # strike-through
C.append((w(116)-0.02,HQ+'gavel_x2.mp3',0.42,0.0))                                    # «срыв работы»
thud(w(124)-0.04,3,0.32); C.append((w(124)-0.02,HQ+'logo_reveal.mp3',0.16,0.0))      # ПЕРВЫЙ СЛУЧАЙ
stamp(w(133)-0.04,0.55,0.5); thud(w(135)-0.04,1,0.3)                                  # АРЕСТ №2, owner card
t3=H_[4][0]; boom(t3,0.5,0.55); tick_wheel(t3,0.7,24,g=0.42); C.append((t3+0.72,SX+'warm/counter_land_latch.wav',0.42,0.0))   # 43 000 000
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
mix=np.concatenate([np.zeros((int(round(r.COVER/r.FPS*SR)),2),np.float32),mix])   # cover frames come first: delay all audio
wavfile.write(B+'mix_pre.wav',SR,mix.astype(np.float32))
o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
print('mix ok',j['input_i'],'music gain',round(float(g_duck),3),'sfx events',len(C))
