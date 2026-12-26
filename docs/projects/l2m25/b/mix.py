# l2m25 mix: story voice = ElevenLabs v4 (../v/story.wav), CTA v3 reused from l2m10/v/cta3.wav, the series bed ducked ~-19 dB
# under the voice; it thins out behind mum's door, stops when the PC goes to the balcony, returns with the phone.
# SFX: only the bank, no new generations. Banned sounds from audio/INDEX.md are not used.
import json, subprocess, numpy as np, os, random
from scipy.io import wavfile
import r
SR=48000; B=os.path.dirname(os.path.abspath(__file__))+'/'
AU='/home/user/explainer-video-releases/audio/'
SX=AU+'sfx/'; HQ=SX+'hq/'; EL=SX+'el17/'
MUS=AU+'music/CuIAqvgYvYSIBrRdLAub.mp3'   # dark cinematic electronic, 124 BPM (ElevenLabs)
_cache={}
def rd(p,af=None,ss=None,to=None):
    k=(p,af,ss,to)
    if k not in _cache:
        cmd=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-to',str(to)] if to is not None else [])+['-i',p]
        if af: cmd+=['-af',af]
        raw=subprocess.run(cmd+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
        _cache[k]=np.frombuffer(raw,np.float32).reshape(-1,2).copy()
    return _cache[k]
def pitch(semi): return f'asetrate={SR}*{2**(semi/12):.5f},aresample={SR}'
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

w=r.w; c=r.c; SC=r.SC; AV0=r.AV0; DROP=r.DROP; TCLK=r.TCLK; T21=r.T21; TIM0=r.TIM0; TIM1=r.TIM1
# ---- music automation (multiplies the ducked bed): (time, gain), linear in between
MK=[(0,1.0),(c(9)-0.05,1.0),(c(9)+0.05,0.55),(c(14),0.35),(c(18)-0.1,0.3),(c(18),1.1),(c(23),0.9),(c(23)+0.1,0.3),(c(28)-0.05,0.3),(c(28)+0.05,1.1),(c(51)-0.05,1.0),(c(51)+0.1,0.5),
    (c(56)-0.05,0.5),(w(59),1.25),(c(60),1.0),(w(67),0.35),(c(69),0.0),(c(74),0.0),(c(76),0.3),(TIM0,0.5),(w(87),1.1),(T21-0.3,0.8),(T21-0.05,0.2),(T21,1.2),(c(119),0.8),
    (TIM1-0.05,0.8),(TIM1+0.05,0.3),(c(134),0.3),(c(138)-0.05,0.25),(w(139),1.1),(AV0-0.05,0.8),(AV0+0.1,0.5),(AV0+DROP,1.0),(r.TOT,1.0)]
tt=np.arange(len(mu))/SR; mu*=np.interp(tt,[x[0] for x in MK],[x[1] for x in MK])[:,None]
e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0.0,len(mu)-e0)[:,None]

C=[]   # (t, file|array, gain, pan[, dur])
TICK=lambda k: SX+f'ui/picker_tick_{k%3+1}.wav'
def tick_wheel(t0,D,K,g=0.5,g_last=0.6,spread=0.18):
    last=-1
    for k in range(1,K+1):
        t=t0+D*(1-(1-k/K)**(1/3))
        if t-last<0.028 and k<K: continue
        C.append((t,TICK(k),g_last if k==K else g*(0.9+0.2*((k*7)%5)/4),spread*(1 if k%2 else -1)))
        last=t
SLAP=SX+'impact/n02b_sticker_slap.mp3'
LATCH=SX+'warm/counter_land_latch.wav'
ROAR=HQ+'dragon_roar.mp3'
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def stamp(t,g=0.5,gh=0.45): C.extend([(t+0.09-0.21,HQ+'stamp.mp3',g,0.0),(t+0.09,HQ+'hit_short.mp3',gh,0.0)])
def boom(t,g=0.55,gh=0.6): C.extend([(t-0.095,HQ+'impact_boom.mp3',g,0.0),(t,HQ+'hit_short.mp3',gh,0.0)])
def click(t,g=0.6,pan=0.15): C.append((t,HQ+'mouse_click.mp3',g,pan))
def typing(t,d,g=2.6,pan=0.0): C.append((t,HQ+'typing.mp3',g,pan,d))
def slap(t,g=0.38,pan=0.0): C.append((t,SLAP,g,pan))
def flip(t,g=0.5): C.extend([(t,TICK(0),g,0.25),(t+0.07,TICK(1),g*0.8,0.25)])     # clock digits flip
HEART1=rd(SX+'impact/heart.flac',ss=25.25,to=26.15)        # one pair

# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell, plain cut = barely-there air
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_<1: continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.12,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.4 if tr[1]>0.09 else 0.24,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.4,0.0))
def shatter(t,g=0.5): C.extend([(t-0.02,EL+'crystal_shatter.mp3',g,0.0,1.1),(t,HQ+'hit_short.mp3',0.5,0.0),(t-0.095,HQ+'impact_boom.mp3',0.45,0.0)])
# --- hook
boom(0.03,0.35,0.3); slap(w(2)-0.05,0.38)
for k_ in range(9): C.append((c(3)+0.06+0.11*k_,TICK(k_),0.45,-0.2+0.05*k_))
stamp(w(7)-0.04,0.5,0.4); C.append((c(9)-0.05,SX+'whoosh/whoosh_fast_heavy.wav',0.35,0.0)); flip(w(12)-0.06,0.7); C.append((w(13),HQ+'hit_short.mp3',0.35,0.0)); slap(w(15)-0.04,0.36)
# --- the night of 2006
boom(w(18)-0.02,0.45,0.35); flip(c(21)+0.02); typing(c(21)+0.1,0.8,1.8)
C.extend([(c(23),HEART1,0.7,0.0),(w(26)-0.05,HEART1,0.7,0.0)]); thud(w(24)-0.04,1,0.22)
C.append((c(28)+0.02,EL+'crowd_murmur_gasp.mp3',0.24,0.0,1.6)); stamp(w(31)-0.05,0.48,0.4)
flip(c(33)+0.02,0.6)
for k_ in range(11): C.append((c(34)+0.05+0.1*k_,TICK(k_),0.42,0.1))
typing(w(35),0.7,2.0)
for k_ in range(8): C.append((c(38)+0.05+0.11*k_,TICK(k_),0.42,0.1))
slap(w(39)-0.04,0.36,0.1); flip(c(43)+0.02,0.6)
C.append((c(45)-0.05,ROAR,0.34,0.0)); stamp(w(46)-0.03,0.5,0.45); C.append((w(47),SX+'impact/stinger_metal_heavy_04.ogg',0.24,0.0)); slap(w(49)-0.04,0.38)
flip(c(51)+0.02,0.7); slap(w(55)-0.04,0.36)
stamp(w(59)-0.03,0.5,0.4); C.append((w(59)+0.3,HQ+'crowd_cheer.mp3',0.2,0.0,1.2))
# --- twenty years
t_=c(60)+0.05
while t_<w(67)-0.1: C.append((t_,TICK(int(t_*20)),0.42,0.0)); t_+=0.17
for i_ in (62,63,64): thud(w(i_)-0.04,1+i_%3,0.3)
C.append((w(66),SX+'foley/n18_plug_pull.mp3',0.7,0.0,0.7)); slap(w(67)-0.04,0.38)
C.extend([(c(69),HEART1,0.45,0.0),(w(72)-0.05,HQ+'hit_short.mp3',0.36,0.0)]); flip(c(74)+0.02,0.6); thud(w(75)-0.04,1,0.2)
# --- 20 minutes
C.append((TIM0,HQ+'whoosh_fast.mp3',0.3,0.0)); flip(TIM0,0.6); slap(w(87)-0.04,0.38); thud(w(90)-0.04,3,0.24); slap(w(92)-0.04,0.34)
click(w(97)-0.02); slap(w(97)-0.04,0.3); click(w(100)); click(w(101)); C.append((w(102)-0.02,HQ+'coins_drop.mp3',0.22,0.1,0.8)); slap(w(102)-0.04,0.32)
slap(w(109)-0.04,0.34,-0.1); C.append((T21-0.3,SX+'whoosh/whoosh_fast_heavy.wav',0.4,0.0)); boom(T21,0.42,0.4); C.append((w(118)+0.2,ROAR,0.36,0.0))
slap(w(123)-0.1,0.34)
for k_ in range(6): C.append((TIM1-0.72+0.12*k_,TICK(k_),0.5,0.0))
C.append((TIM1+0.02,SX+'warm/counter_land_latch.wav',0.6,0.0)); slap(w(128)-0.04,0.34); C.append((w(133)-0.05,SX+'foley/n19_fabric_drag.mp3',0.5,0.0,0.6))
# --- the night is gone, the game stayed
C.append((c(134),HEART1,0.5,0.0)); stamp(w(139)-0.02,0.46,0.38); thud(c(141)+0.02,1,0.22)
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
    t,p,g,pan=e[:4]; x=p if isinstance(p,np.ndarray) else rd(p)
    put(fx,x,t,g,pan,e[4] if len(e)>4 else None)
mix=vo+mu+fx*0.8
fo=int(0.25*SR); e=int(r.TOT*SR); mix[e-fo:e]*=np.linspace(1,0,fo)[:,None]; mix[e:]=0
mix=mix[:int(r.TOT*SR)]
mix=np.concatenate([np.zeros((int(round(r.COVER/r.FPS*SR)),2),np.float32),mix])   # cover frames come first: delay all audio
wavfile.write(B+'mix_pre.wav',SR,mix.astype(np.float32))
o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
print('mix ok',j['input_i'],'music gain',round(float(g_duck),3),'sfx events',len(C))
