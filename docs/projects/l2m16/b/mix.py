# l2m16 mix: same chain as l2m10–l2m15 (story voice = ElevenLabs v4 Markus's voice clone, CTA v3 reused from l2m10/v/cta3.wav,
# same dark cinematic bed looped by whole bars and ducked ~-19 dB under the voice). SFX only from audio/sfx/hq (not ui_tap), sfx/warm,
# the iPhone-picker ticks (sfx/ui/picker_tick_*) and the sticker slap; banned sounds from audio/INDEX.md are not used.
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
put(vo,rd(r.L10+'v/cta3.wav'),r.CTA0)           # CTA v3 from l2m10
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
    last=-1
    for k in range(1,K+1):
        t=t0+D*(1-(1-k/K)**(1/3))
        if t-last<0.028 and k<K: continue
        C.append((t,SX+f'ui/picker_tick_{k%3+1}.wav',g_last if k==K else g*(0.9+0.2*((k*7)%5)/4),spread*(1 if k%2 else -1)))
        last=t
SLAP=SX+'impact/n02b_sticker_slap.mp3'
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def stamp(t,g=0.5,gh=0.45): C.extend([(t+0.09-0.21,HQ+'stamp.mp3',g,0.0),(t+0.09,HQ+'hit_short.mp3',gh,0.0)])
def boom(t,g=0.55,gh=0.6): C.extend([(t-0.095,HQ+'impact_boom.mp3',g,0.0),(t,HQ+'hit_short.mp3',gh,0.0)])
H_=r.HERO
def count(h,K,g=0.42,boom_=True):
    t0,t1,kind,pl=h; D=pl[2]
    if boom_: boom(t0,0.45,0.5)
    tick_wheel(t0,D,K,g=g); C.append((t0+D+0.02,SX+'warm/counter_land_latch.wav',0.42,0.0))
# opening: mass battle window, «2027?» lands
C.append((0.25,HQ+'whoosh_soft.mp3',0.28,0.0))
boom(w(6)-0.04,0.42,0.45)                                                             # 2027?
# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell, plain cut = barely-there air (alternating pan)
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_<1: continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.12,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.42 if tr[1]>0.09 else 0.24,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.4,0.0))
C.append((w(12)-0.04,SLAP,0.36,-0.1))                                                 # ИГРА 2003 ГОДА
C.append((w(16)-0.04,HQ+'logo_reveal.mp3',0.16,0.0))                                  # LINEAGE II
thud(w(18)-0.04,1,0.28); thud(w(23)-0.04,2,0.28,-0.2)                                 # ОСАДЫ / АНТАРАС
C.append((c(23)+0.1,HQ+'dragon_roar.mp3',0.22,0.0,c(28)-c(23)-0.1))                   # Antharas
C.append((w(31)-0.04,SLAP,0.34,0.1))                                                  # СЛАЙД-ШОУ
for k_,tt in enumerate((w(39)-0.04,w(41)-0.04)):                                      # INTERLUDE / iOS · ANDROID
    C.append((tt+0.05,SX+f'ui/picker_tick_{k_%3+1}.wav',0.55,0.25*(1 if k_%2 else -1)))
stamp(w(45)-0.04,0.5,0.4)                                                             # L2META card
C.append((c(51)+0.05,HQ+'crowd_cheer.mp3',0.11,0.0,c(57)-c(51)))                      # Giran crowd
C.append((c(57)+0.02,HQ+'stealth_shimmer.mp3',0.2,0.0))                               # snow starts
thud(w(59)-0.04,3,0.32)                                                               # НОВОГОДНИЙ ИВЕНТ
thud(w(68)-0.04,1,0.28)                                                               # ДЕД МОРОЗ
C.append((w(72)-0.04+0.05,SX+'ui/picker_tick_1.wav',0.55,-0.2))                       # УКРАШЕНИЯ
C.append((c(74)+0.05,HQ+'sparkle.mp3',0.14,0.15))                                     # → ПОДАРКИ
C.append((w(77)-0.04,SLAP,0.34,-0.1))                                                 # ДО 11 ЯНВАРЯ
thud(w(81)-0.04,1,0.3); thud(w(85)-0.04,2,0.28,-0.15); thud(w(88)-0.04,3,0.26,0.15)  # rows
boom(c(92)+0.1,0.38,0.4)                                                              # 2027
tick_wheel(w(95)-0.04,c(100)-w(95)-0.3,6,g=0.32,g_last=0.36)                          # ЗАГРУЗКА… slow ticks
C.append((w(106)-0.04,SLAP,0.36,0.1))                                                 # С ТЕЛЕФОНА
# ending (v5): card with logos + avatar drops from the top -> link pill -> phone capture rises -> title + badges -> link click
LAND=AV0+DROP
C+=[(AV0+0.2-0.09,HQ+'whoosh_fast.mp3',0.4,0.0),(LAND-0.40,HQ+'chair_drop.mp3',0.6,0.0),(LAND,HQ+'hit_short.mp3',0.5,0.0),
    (LAND+0.02,HQ+'logo_reveal.mp3',0.2,0.0),
    (r.TPH-0.43+0.2,HQ+'whoosh_soft.mp3',0.32,0.0),
    (r.TLNK+0.1-0.19,SX+'warm/reveal_slide_thud_1.wav',0.26,0.0),
    (r.TPH+0.35+0.1-0.19,SX+'warm/reveal_slide_thud_2.wav',0.22,0.0),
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
