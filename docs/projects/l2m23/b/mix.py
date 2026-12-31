# l2m23 mix: story voice = ElevenLabs v4 (../v/story.wav), CTA v3 reused from l2m10/v/cta3.wav, the series bed ducked ~-19 dB
# under the voice; it drops out on «Вспышка… и меча больше нет», sinks under the verdict and lifts on «Плюс девять!».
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

w=r.w; c=r.c; SC=r.SC; AV0=r.AV0; DROP=r.DROP; TCLK=r.TCLK; TBRK=r.TBRK; TGONE=r.TGONE; T9=r.T9
# ---- music automation (multiplies the ducked bed): (time, gain), linear in between
MK=[(0,1.0),(TBRK-0.02,1.0),(TBRK+0.03,0.35),(c(6),1.0),(c(32),1.0),(TGONE-0.03,0.8),(TGONE+0.02,0.0),(w(39)+0.3,0.0),(c(40),1.0),
    (w(77),1.0),(w(77)+0.12,0.25),(c(79),0.9),(c(82),0.9),(w(83)-0.05,0.4),(c(95),0.5),(w(97)+0.3,0.4),(c(98)+0.1,1.0),
    (c(103),1.0),(T9-0.15,0.3),(w(108)+0.35,0.5),(w(108)+0.42,1.2),(c(115),1.0),(c(129),0.6),(c(135)-0.05,0.6),(c(135)+0.05,1.0),(w(146),0.7),
    (AV0-0.05,0.65),(AV0+0.1,0.5),(AV0+DROP,1.0),(r.TOT,1.0)]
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
C.append((0.05,HQ+'typing.mp3',1.8,0.1,0.6)); shatter(TBRK,0.55); stamp(TBRK+0.12,0.4,0.3)
tick_wheel(w(7)-0.05,0.55,12,g=0.4,g_last=0.5); C.append((w(7)+0.5,LATCH,0.5,0.0)); stamp(w(11)+0.1,0.5,0.4)
thud(w(14)-0.04,1); slap(w(16)-0.04); thud(w(22)-0.05,2,0.24); C.append((w(19),HQ+'typing.mp3',1.8,0.1,0.6))
thud(w(26)-0.04,3,0.28); C.append((w(27),EL+'blade_ignite.mp3',0.35,0.0))
# --- the scroll, the flash, the empty slot
thud(c(29)+0.03,1,0.24); C.extend([(w(30)-0.05,HQ+'paper_swipe.mp3',0.45,0.3),(w(33),HQ+'stealth_shimmer.mp3',0.34,0.0)])
shatter(TGONE,0.65); C.append((w(37)-0.1,HEART1,0.6,0.0))
thud(c(40)+0.03,2,0.24); stamp(w(43)+0.02,0.55,0.45); thud(w(44)-0.04,3,0.24)
slap(w(49)-0.04,0.38,-0.1); slap(w(53)-0.04,0.4,0.1); C.append((w(54)+0.05,HQ+'hit_short.mp3',0.3,0.0)); thud(w(55)-0.04,1,0.24)
# --- four steps of that morning
thud(c(58)+0.04,2,0.24)
for k_,(i_,*_) in enumerate(r.STEPS): C.append((w(i_)-0.05,TICK(k_),0.6,-0.2)); slap(r.MARK[k_],0.36,0.2)
C.append((r.MARK[1],HQ+'mouse_click.mp3',0.6,0.2)); shatter(w(77)+0.1,0.4)
C.append((w(81),HQ+'sparkle.mp3',0.2,0.1))
# --- the verdict
stamp(w(83)-0.02,0.55,0.5); slap(w(84)-0.04,0.4); slap(w(88)-0.04,0.36,0.1); slap(w(93)-0.04,0.4,-0.1); C.append((w(93),HQ+'hit_short.mp3',0.3,0.0))
stamp(w(95)-0.02,0.55,0.5); C.append((w(97)+0.04,HQ+'hit_short.mp3',0.35,0.0))
# --- seven years later: +9
tick_wheel(w(98)+0.06,0.75,14,g=0.4,g_last=0.5); C.append((w(98)+0.81,LATCH,0.5,0.0)); thud(w(101)-0.04,3,0.22)
click(w(106)+0.05,0.75); C.append((T9-0.1,EL+'blade_ignite.mp3',0.22,0.0)); boom(w(108)+0.42,0.42,0.4); C.append((w(108)+0.4,HQ+'crowd_cheer.mp3',0.26,0.0))   # after the word, not over it
slap(w(109)-0.04); thud(w(115)-0.04,1,0.22); slap(w(118)-0.04,0.38,0.1); C.append((w(118),SX+'foley/n02_plaster_crumble.mp3',1.2,0.0))
C.extend([(w(121),EL+'blade_ignite.mp3',0.35,0.0),(w(126),HQ+'sparkle.mp3',0.24,0.1)])
thud(c(129)+0.03,2,0.22); click(w(130)+0.05,0.75); stamp(w(132)-0.04,0.45,0.35); slap(w(134)-0.04,0.42); C.append((w(134),HQ+'crowd_cheer.mp3',0.18,0.0,1.0))
# --- mobile: the safe scale
thud(w(136)-0.04,3,0.24)
for k_,x_ in enumerate((w(142)+0.05,w(143)+0.02,w(144)+0.05)): C.append((x_,TICK(k_),0.65,-0.2+0.2*k_))
slap(w(145)-0.04,0.36); C.append((w(146)+0.05,HQ+'hit_short.mp3',0.4,0.0)); slap(w(147)-0.04,0.38); C.append((w(148),HEART1,0.5,0.0)); thud(c(150)+0.02,1,0.22)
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
