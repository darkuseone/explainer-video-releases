# l2m20 mix: story voice = ElevenLabs v4 (Markus's voice clone), CTA v3 reused from l2m10/v/cta3.wav, the series bed
# (audio/music/CuIAqvgYvYSIBrRdLAub.mp3, 124 BPM) ducked ~-19 dB under the voice; it lifts while the in-game radio is shown.
# SFX: only the bank (audio/sfx/hq, el17, warm, impact, ui/picker_tick_*) — no new generations. Banned sounds from
# audio/INDEX.md are not used. Taps on the phone = soft click + picker tick, yellow boxes = picker ticks.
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

w=r.w; c=r.c; SC=r.SC; AV0=r.AV0; DROP=r.DROP; TCLK=r.TCLK
# ---- music automation (multiplies the ducked bed): (time, gain), linear in between
MK=[(0,1.0),(w(102)-0.15,1.0),(w(102)+0.1,1.45),(c(106)+0.05,1.45),(c(106)+0.35,1.0),
    (AV0-0.05,1.0),(AV0+0.1,0.6),(AV0+DROP,1.0),(r.TOT,1.0)]
tt=np.arange(len(mu))/SR; mu*=np.interp(tt,[x[0] for x in MK],[x[1] for x in MK])[:,None]
e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0.0,len(mu)-e0)[:,None]

C=[]   # (t, file|array, gain, pan[, dur])
TICK=lambda k: SX+f'ui/picker_tick_{k%3+1}.wav'
SLAP=SX+'impact/n02b_sticker_slap.mp3'
LATCH=SX+'warm/counter_land_latch.wav'
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def click(t,g=0.6,pan=0.15): C.append((t,HQ+'mouse_click.mp3',g,pan))
def slap(t,g=0.38,pan=0.0): C.append((t,SLAP,g,pan))
def tick(t,k=0,g=0.5,pan=0.15): C.append((t,TICK(k),g,pan))
def tap(t,pan=0.3): click(t-0.01,0.42,pan); tick(t+0.01,1,0.4,pan)       # a finger tap on the phone screen
def boxes(sc):                                                           # a tick when each yellow box lights up
    for k_,(ta,tb,bx) in enumerate(SC[sc][4].get('hl',[])): tick(ta+0.02,k_,0.45,0.2*(1 if k_%2 else -1))

# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_<1: continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.12,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.36 if tr[1]>0.09 else 0.22,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.36,0.0))
for k_ in range(len(SC)):
    if SC[k_][2]!='m_fly': boxes(k_)
# --- hook: 20 years of running across the town
thud(0.04,1,0.32); C.append((0.05,HQ+'hit_short.mp3',0.3,0.0))                       # 20 ЛЕТ
C.append((0.3,EL+'crowd_murmur_gasp.mp3',0.12,0.0,3.6))                               # the crowd in the town
slap(w(11)-0.04,0.38,-0.1)                                                            # ЧЕРЕЗ ВЕСЬ ГОРОД
# --- the phone
thud(w(17)-0.04,2,0.24)                                                               # L2META · НЕОФИЦИАЛЬНЫЙ СЕРВЕР
tap(w(22)-0.04); slap(w(22)-0.04,0.36,0.1)                                            # tap «Сообщество», 2 КАСАНИЯ
C.append((w(23)-0.1,HQ+'whoosh_soft.mp3',0.22,0.0))                                   # the window opens
thud(w(24)-0.04,3,0.22); slap(w(27)-0.04,0.34,-0.1)                                   # «СООБЩЕСТВО», ВСЁ НА ОДНОМ ЭКРАНЕ
thud(w(31)-0.04,1,0.22)                                                               # МАГАЗИН-ВИТРИНА
slap(w(43)-0.04,0.36,0.1); C.append((w(43)+0.1,HQ+'sparkle.mp3',0.2,0.0))             # ПРИМЕРКА
thud(w(48)-0.04,2,0.22)                                                               # ТЕЛЕПОРТ
# --- «Лететь»: tap, teleport shimmer, loading, the forest
tick(r.SC[6][4]['hl'][0][0]+0.02,0,0.45,0.2); tap(w(55)+0.02); slap(w(55)-0.02,0.34,0.0)
C.extend([(w(55)+0.05,HQ+'stealth_shimmer.mp3',0.42,0.0),(w(59)-0.1-0.43,HQ+'whoosh_soft.mp3',0.3,0.0)])
slap(w(59)-0.04,0.34,0.1)                                                             # УЖЕ В ЛЕСУ
thud(w(61)-0.04,3,0.22); C.append((w(62)+0.05,HQ+'sparkle.mp3',0.16,0.1))             # БАФЕР · АВТОФАРМ
# --- maps: parchment
thud(w(68)-0.04,1,0.22); C.append((c(68)-0.3,HQ+'paper_swipe.mp3',0.36,-0.1)); C.append((c(72)-0.3,HQ+'paper_swipe.mp3',0.3,0.1))
# --- combat buttons, target choice
thud(w(76)-0.04,2,0.22); C.append((c(76)+0.04,HQ+'hit_short.mp3',0.22,0.0))           # КНОПКИ БОЯ (a hit on the field)
tap(c(81)-0.3)                                                                        # «Цель»
thud(w(81)-0.04,3,0.22)                                                               # КОГО БИТЬ ПЕРВЫМ
slap(w(90)-0.04,0.4,0.0); C.append((w(90)+0.02,SX+'impact/stinger_metal_heavy_04.ogg',0.16,0.0))   # СРАЗУ ЛЕКАРЯ
thud(w(92)-0.04,1,0.22)                                                               # ПРОГРЕСС
# --- the radio: zoom on the icon, tap, the window (the bed lifts in MK)
tap(c(102)-0.22,0.4); slap(w(102)-0.04,0.34,-0.1)
# --- «Оформление»: the card drops in, a latch on every swatch
C.append((r.TH0-0.43+0.15,HQ+'whoosh_soft.mp3',0.3,0.0)); thud(r.TH0+0.04,2,0.3)
for k_,(_,_,ts) in enumerate(r.THEMES): tap(ts,0.25*(k_-1)); C.append((ts+0.05,LATCH,0.4,0.25*(k_-1)))
# --- the ending: «Та самая Lineage 2. Только теперь — в кармане.»
thud(w(120)-0.04,3,0.26)
slap(w(126)-0.04,0.42,0.0); C.append((w(126)-0.02,HQ+'hit_short.mp3',0.3,0.0))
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
