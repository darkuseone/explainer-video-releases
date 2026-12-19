# l2m18 mix: story voice = ElevenLabs v4 (Markus's voice clone), CTA v3 reused from l2m10/v/cta3.wav, the series bed
# (audio/music/CuIAqvgYvYSIBrRdLAub.mp3, 124 BPM) ducked ~-19 dB under the voice and automated with the story: it drops out on
# «умер», is cut dead on the loading-screen kill (only a heartbeat), sinks under the forum quote and swells for the last line.
# SFX: only the bank (audio/sfx/hq, el17, warm, ui/picker_tick_*, impact, riser) — no new generations. Banned sounds
# from audio/INDEX.md are not used.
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

w=r.w; c=r.c; SC=r.SC; AV0=r.AV0; DROP=r.DROP; SHR,TCLK=r.SHR,r.TCLK
TDIE,TKILL=r.TDIE,r.TKILL
# ---- music automation (multiplies the ducked bed): (time, gain), linear in between
MK=[(0,1.0),(TDIE-0.03,1.0),(TDIE+0.05,0.12),(c(52)-0.2,0.12),(c(52)+0.05,1.0),
    (TKILL-0.02,1.0),(TKILL+0.03,0.0),(c(108)-0.06,0.0),(c(108)+0.02,1.1),(c(113)-0.1,1.0),
    (c(121)-0.1,1.0),(c(121)+0.3,0.45),(c(130)-0.1,0.45),(c(130)+0.05,1.1),(AV0-0.05,1.1),(AV0+0.1,0.5),(AV0+DROP,1.0),(r.TOT,1.0)]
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
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def stamp(t,g=0.5,gh=0.45): C.extend([(t+0.09-0.21,HQ+'stamp.mp3',g,0.0),(t+0.09,HQ+'hit_short.mp3',gh,0.0)])
def boom(t,g=0.55,gh=0.6): C.extend([(t-0.095,HQ+'impact_boom.mp3',g,0.0),(t,HQ+'hit_short.mp3',gh,0.0)])
def click(t,g=0.6,pan=0.15): C.append((t,HQ+'mouse_click.mp3',g,pan))
def typing(t,d,g=2.6,pan=0.0): C.append((t,HQ+'typing.mp3',g,pan,d))
HEART1=rd(SX+'impact/heart.flac',ss=25.25,to=26.15)        # one pair

# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell, plain cut = barely-there air
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_<1: continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.12,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.4 if tr[1]>0.09 else 0.24,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.4,0.0))
# --- hook: first in the world, max level, villain, the announcement
C.append((0.05,HQ+'stealth_shimmer.mp3',0.16,0.0)); thud(0.04,1,0.3)                 # ПЕРВЫЙ В МИРЕ
C.append((w(8)-0.04,SLAP,0.38,-0.1)); C.append((w(8)-0.06,EL+'blade_ignite.mp3',0.3,0.1))   # МАКС. УРОВЕНЬ
stamp(w(13)-0.02,0.55,0.45); C.append((w(13)+0.06,SX+'impact/stinger_metal_heavy_04.ogg',0.22,0.0))   # ЗЛОДЕЙ
thud(w(16)-0.06,2,0.26); typing(w(16)+0.1,0.6)                                        # [ОБЪЯВЛЕНИЕ] typed
# --- Korea, the level cap
thud(c(21)+0.05,3,0.2)                                                                 # КОРЕЯ · 2003
thud(w(23)-0.06,1,0.28); typing(c(23)+0.25,0.9,2.0,0.25)                               # level meter; keys in the PC bang
C.extend([(w(28)-0.04,LATCH,0.5,0.0),(w(28)-0.08,EL+'blade_ignite.mp3',0.34,0.0)])     # 70 = MAX
C.append((w(33)-0.3,rd(HQ+'whoosh_soft.mp3'),0.3,0.0)); thud(w(33)-0.04,2,0.26)         # cap -> 75
for k_ in range(5): C.append((w(35)-0.04+k_*0.15,TICK(k_),0.55,0.2*(1 if k_%2 else -1)))  # 71..75
C.extend([(w(35)-0.04+4*0.15,LATCH,0.55,0.0),(w(35)+0.5,HQ+'sparkle.mp3',0.22,0.0)])
C.append((w(38)-0.04,SLAP,0.38,0.15))                                                  # 52 ДНЯ
# --- Dragon Valley
C.append((c(40)-0.1,HQ+'dragon_roar.mp3',0.42,0.0))
thud(w(43)-0.04,1,0.22)                                                                # ДОЛИНА ДРАКОНОВ
C.extend([(w(46)-0.04,SLAP,0.4,0.0),(w(46),HQ+'hit_short.mp3',0.3,0.0)])                # ЗОНА АКИРУСА
boom(TDIE,0.55,0.55); stamp(TDIE,0.45,0.3)                                             # УМЕР / УБИТ
# --- DK, castles, taxes
boom(w(56)-0.06,0.38,0.35); C.append((w(56)+0.02,SX+'impact/stinger_bell_heavy_05.ogg',0.16,0.0))   # DK
thud(w(59)-0.04,2,0.24)                                                                # ЗАМКИ · СЕРВЕР БАРТЦ
click(w(64)-0.1,0.6,0.2); C.extend([(w(64)-0.04,SLAP,0.36,-0.1),(w(64)+0.05,HQ+'coins_drop.mp3',0.26,0.2)])   # НАЛОГИ ↑
# --- uprising
C.append((c(67)+0.02,HQ+'crowd_cheer.mp3',0.2,0.0,c(72)-c(67)+0.2))                    # the whole server rises
C.extend([(w(68)-0.04,HQ+'paper_swipe.mp3',0.45,-0.2),(w(68)+0.1,HQ+'paper_swipe.mp3',0.4,0.2)])   # DK crossed out
thud(w(73)-0.04,1,0.2)                                                                 # «ур. 8» box
C.append((w(79)-0.2,HQ+'crowd_cheer.mp3',0.34,0.0)); stamp(w(82)-0.02,0.5,0.4)          # АДЕН ВЗЯТ
# --- the quarrel, DK back
C.append((c(83)+0.05,EL+'crowd_murmur_gasp.mp3',0.35,0.0,c(90)-c(83)))
thud(w(84)-0.04,2,0.24)
C.extend([(w(85)-0.04,rd(EL+'crystal_shatter.mp3',af=pitch(-6)),0.32,0.0,0.6),(w(85)-0.02,HQ+'hit_short.mp3',0.35,0.0)])   # the pill cracks
boom(w(90)-0.04,0.36,0.3); stamp(w(91)-0.02,0.5,0.4); C.append((w(91)+0.07,SX+'impact/stinger_metal_heavy_04.ogg',0.22,0.0))   # DK · РЕВАНШ
# --- the hunt
C.extend([(w(95)-0.06,SLAP,0.4,0.0),(w(95)-0.15,HQ+'impact_boom.mp3',0.3,0.0)])          # ОХОТА
for k_,tk in enumerate(r.ret_times()):
    C.append((tk,HQ+'whoosh_fast.mp3',0.1,0.3*(1 if k_%2 else -1))); C.append((tk+0.2,TICK(k_),0.6,(r.RET[k_][0]-540)/600))
C.append((c(101)+0.02,HQ+'stealth_shimmer.mp3',0.3,0.0))                               # teleport beam -> loading
boom(TKILL,0.6,0.6); stamp(TKILL+0.02,0.45,0.3); C.append((TKILL+0.3,HEART1,0.6,0.0))  # killed on the loading screen
# --- 700 a day
boom(w(108)-0.04,0.45,0.4); tick_wheel(w(108)-0.04,0.9,14,g=0.4,g_last=0.5); C.append((w(108)-0.04+0.9,LATCH,0.55,0.0))
# --- 2006: the end of DK, the forum post
C.extend([(w(118)-0.04,SLAP,0.38,0.0),(w(118)-0.1,HQ+'impact_boom.mp3',0.26,0.0)])      # КЛАН РАСПУЩЕН
C.append((c(121)+0.02,SX+'ui/glitch_0.mp3',0.08,0.0))                                  # CRT wakes
typing(w(122)-0.06,0.55); typing(w(126)-0.06,0.55,2.6,0.1)
C.append((w(134)-0.1,HQ+'stealth_shimmer.mp3',0.22,0.0)); C.append((w(134),HQ+'sparkle.mp3',0.2,0.0))   # «сияло»
thud(w(138)-0.04,3,0.18)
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
