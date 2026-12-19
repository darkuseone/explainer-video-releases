# l2m19 mix: story voice = ElevenLabs v4 (Markus's voice clone), CTA v3 reused from l2m10/v/cta3.wav, the series bed
# (audio/music/CuIAqvgYvYSIBrRdLAub.mp3, 124 BPM) ducked ~-19 dB under the voice and automated with the story: it sinks
# under «провал», lifts for the second assault, is cut dead on the kill (only a heartbeat), returns with the 620M loot,
# sinks under the developers' quote and stays low on the VHS tape.
# SFX: only the bank (audio/sfx/hq, el17, foley, warm, ui/picker_tick_*, impact) — no new generations. Banned sounds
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

w=r.w; c=r.c; SC=r.SC; AV0=r.AV0; DROP=r.DROP; TCLK=r.TCLK; TKILL=r.TKILL
# ---- music automation (multiplies the ducked bed): (time, gain), linear in between
MK=[(0,1.0),(w(87)-0.05,1.0),(w(87)+0.05,0.3),(c(90)-0.05,0.3),(w(91)-0.06,1.15),
    (TKILL-0.02,1.15),(TKILL+0.03,0.0),(w(112)-0.2,0.0),(w(112)-0.06,1.1),(c(115),1.0),
    (c(126)-0.1,1.0),(c(126)+0.3,0.45),(c(136)-0.1,0.45),(c(136)+0.05,0.95),(c(143)-0.05,0.95),(c(143)+0.25,0.65),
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
# --- hook: first kill, 350 people, 5 hours, 8 students
C.append((0.02,ROAR,0.34,0.0)); thud(0.04,1,0.3)                                       # ПЕРВОЕ УБИЙСТВО
slap(w(9)-0.04,0.38,-0.1); C.append((w(9)+0.05,EL+'crowd_murmur_gasp.mp3',0.18,0.0,1.2))  # 350 ЧЕЛОВЕК
slap(w(12)-0.04,0.4,0.15); C.append((w(12)-0.02,HQ+'hit_short.mp3',0.3,0.0))           # 5 ЧАСОВ
thud(w(16)-0.06,2,0.24)                                                               # LINEAGE 1
slap(w(20)-0.04,0.42,0.0); C.append((w(20)+0.04,SX+'impact/stinger_metal_heavy_04.ogg',0.22,0.0))   # 8 СТУДЕНТОВ
# --- the dragon
boom(w(22)-0.04,0.5,0.45); C.append((w(22)-0.1,ROAR,0.5,0.0))                          # АНТАРАС title
C.append((w(28)-0.3,SX+'foley/rumble_air.wav',0.35,0.0))                                # «размером с гору»
slap(w(29)-0.04,0.4,0.1); C.append((w(29)-0.02,HQ+'hit_short.mp3',0.3,0.0))            # 8 МЕСЯЦЕВ
# --- the test server
thud(w(38)-0.04,3,0.22)                                                               # ЛЕТО · 2004
thud(c(42)+0.04,1,0.24); typing(c(42)+0.15,0.5,2.2,0.15)                              # ТЕСТОВЫЙ СЕРВЕР card
stamp(w(44)+0.04,0.5,0.4)                                                             # ЗАКРЫТ
thud(w(50)-0.06,2,0.24); C.extend([(w(50)+0.1,EL+'blade_ignite.mp3',0.3,0.0),(w(51)-0.04,LATCH,0.5,0.0)])   # УРОВЕНЬ 75 — ВСЕМ
click(w(53)-0.08,0.6,0.2); slap(w(53)-0.04,0.36,-0.1); C.append((w(53)+0.25,HQ+'sparkle.mp3',0.22,0.0))   # ЛУЧШАЯ БРОНЯ
# --- the raid: boss panel, the gathering
C.append((w(55)-0.06-0.3,HQ+'whoosh_soft.mp3',0.3,0.0)); thud(w(55)-0.02,3,0.26)      # boss panel drops in
C.append((w(60)-0.1,EL+'crowd_murmur_gasp.mp3',0.24,0.0,c(64)-w(60)+0.1))              # people gather at the lair
click(c(59)+0.7,0.6,0.15)                                                             # Antharas' Lair on the map
slap(w(62)-0.04,0.36,0.1)                                                             # 350 ЧЕЛОВЕК
for k_,(ts,_) in enumerate(r.CLK[1:]): flip(ts,0.5)                                   # clock flips
C.append((w(66),HQ+'hit_short.mp3',0.22,0.0)); C.append((w(69)+0.2,HQ+'impact_boom.mp3',0.26,0.0))   # HP down to 50
# petrification
C.extend([(w(75)-0.12,rd(EL+'crystal_shatter.mp3',af=pitch(-8)),0.34,0.0,0.7),(w(75)-0.08,SX+'foley/n02_plaster_crumble.mp3',1.6,0.0),
          (w(75)-0.04,HQ+'hit_short.mp3',0.3,0.0)]); slap(w(75)-0.04,0.3,0.1)
# the tail: two heavy swipes
for ts,g in ((w(77)+0.1,0.5),(w(78)+0.12,0.42)):
    C.extend([(ts-0.25,SX+'whoosh/whoosh_fast_heavy.wav',g*0.8,0.0),(ts-0.095,HQ+'impact_boom.mp3',g,0.0),(ts,HQ+'hit_short.mp3',g*0.8,0.0)])
C.append((ts+0.1,EL+'crowd_murmur_gasp.mp3',0.22,0.0,1.0))
# the raid melts: tiles go grey one by one
for k_,td in enumerate(sorted(x for x in r.DIE if x<90)[::2]): C.append((td,SX+'impact/thock.wav',0.16,0.3*(1 if k_%2 else -1)))
# the dragon heals
C.extend([(w(82)-0.2,HQ+'stealth_shimmer.mp3',0.34,0.0),(w(83),HQ+'sparkle.mp3',0.22,0.0)])
boom(w(87)-0.02,0.42,0.35); stamp(w(87)-0.02,0.5,0.35); C.append((w(87)+0.08,SX+'impact/stinger_bell_heavy_05.ogg',0.16,0.0))   # ПРОВАЛ
# --- second assault
slap(w(91)-0.04,0.4,0.0); C.append((w(91)+0.02,SX+'impact/stinger_metal_heavy_04.ogg',0.24,0.0))   # ВТОРОЙ ЗАХОД
C.append((w(95)+0.15,HQ+'impact_boom.mp3',0.24,0.0))                                   # HP down to 4%
C.extend([(w(97)-0.35,ROAR,0.45,0.0),(w(97)-0.05,SX+'foley/n10_card_fire.mp3',0.7,0.0,1.6)]); boom(w(97)+0.05,0.4,0.3)   # lava breath
slap(w(100)-0.04,0.4,0.1); C.append((w(100)-0.02,HQ+'hit_short.mp3',0.32,0.0))         # ≈10 000 УРОНА
C.append((w(108)-0.3,ROAR,0.42,0.0))                                                   # «Антарас...
boom(TKILL,0.62,0.6); stamp(TKILL+0.05,0.45,0.3); C.append((TKILL+0.35,HEART1,0.6,0.0))   # ...падает»
# --- 620 000 000 adena
tick_wheel(w(112)-0.06,1.0,16,g=0.4,g_last=0.5); C.append((w(112)-0.06+1.0,LATCH,0.55,0.0))
C.extend([(w(112)-0.1,HQ+'coins_pour.mp3',0.4,0.0),(w(112)+0.3,HQ+'crowd_cheer.mp3',0.24,0.0)])
# --- live servers, 8 months later
thud(w(116)-0.04,2,0.24)
slap(w(122)-0.04,0.38,-0.1); slap(w(124)-0.04,0.36,0.1)
# --- Lineage 1: the developers' claim
thud(w(130)-0.06,1,0.24); typing(w(130)+0.1,0.8,2.4,0.0); typing(w(133)-0.06,0.7,2.4,0.1)
thud(w(137)-0.04,3,0.22)                                                              # КОРЕЯ · 2001
slap(w(141)-0.04,0.42,0.0); C.append((w(141)+0.04,SX+'impact/stinger_metal_heavy_04.ogg',0.2,0.0))   # 8 СТУДЕНТОВ
# --- the VHS tape: rewind ×20, play, pause, the weak spot circled
C.append((c(143)+0.02,SX+'ui/glitch_0.mp3',0.1,0.0))
C.append((w(144)-0.08,SX+'whoosh/swipe_flick.wav',0.3,0.0)); C.append((w(144)-0.06,SX+'ui/glitch_0.mp3',0.12,0.0))
for k_,tk in enumerate(r.RW_T):
    if k_%2==0 or k_==len(r.RW_T)-1: C.append((tk,TICK(k_),0.5 if k_<len(r.RW_T)-1 else 0.6,0.18*(1 if k_%4 else -1)))
C.append((r.RW_T[-1]+0.02,LATCH,0.5,0.0))
click(w(148)-0.08,0.5,-0.1); click(w(150)-0.08,0.6,-0.1)                               # PLAY, PAUSE
C.append((w(151)-0.1,HQ+'paper_swipe.mp3',0.4,0.15)); C.append((w(152)-0.04,HQ+'hit_short.mp3',0.26,0.0))   # the circle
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
