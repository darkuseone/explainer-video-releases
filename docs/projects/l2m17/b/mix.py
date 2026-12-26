# l2m17 mix: story voice = ElevenLabs v4 (Markus's voice clone), CTA v3 reused from l2m10/v/cta3.wav, the series bed
# (audio/music/CuIAqvgYvYSIBrRdLAub.mp3, 124 BPM) ducked ~-19 dB under the voice. New here: the bed is automated with the story —
# it drops out on every shatter, sinks before each roulette result ("casino" silence), and is cut dead by the final tap
# (only a heartbeat in the silence) until the end card lands. SFX: the bank (audio/sfx/hq, warm, ui/picker_tick_*, impact, riser)
# + 4 new ElevenLabs SFX v3 sounds in audio/sfx/el17 (crystal shatter, anvil, blade ignite, crowd murmur + gasp).
# Banned sounds from audio/INDEX.md are not used.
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
S1,S2,S3,TSH0,TSH1,REW0,REWS,TAP=r.S1,r.S2,r.S3,r.TSH0,r.TSH1,r.REW0,r.REWS,r.TAP
# ---- music automation (multiplies the ducked bed): (time, gain), linear in between
MK=[(0,1.0),(TSH0-0.02,1.0),(TSH0+0.06,0.12),(c(12)-0.35,0.12),(c(12)+0.05,1.0),
    (w(27)+0.15,1.0),(S1[0]+0.35,0.18),(S1[1]-0.02,0.18),(S1[1]+0.06,1.05),
    (S2[0],1.0),(S2[0]+0.25,0.3),(TSH1-0.02,0.3),(TSH1+0.05,0.08),(c(39)-0.3,0.08),(c(39)+0.05,1.0),
    (S3[0],1.0),(S3[0]+0.25,0.3),(REW0,0.3),(REW0+0.6,0.06),(w(50)+0.2,0.06),(c(51)+0.1,1.0),
    (w(94)-0.05,1.0),(w(94)+0.3,0.35),(w(95)-0.06,0.35),(w(95)+0.02,1.1),(c(99)-0.1,1.0),
    (c(99)+0.3,0.65),(TAP-0.01,0.65),(TAP+0.02,0.0),(AV0+0.1,0.0),(AV0+DROP,1.0),(r.TOT,1.0)]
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
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def stamp(t,g=0.5,gh=0.45): C.extend([(t+0.09-0.21,HQ+'stamp.mp3',g,0.0),(t+0.09,HQ+'hit_short.mp3',gh,0.0)])
def boom(t,g=0.55,gh=0.6): C.extend([(t-0.095,HQ+'impact_boom.mp3',g,0.0),(t,HQ+'hit_short.mp3',gh,0.0)])
def click(t,g=0.6,pan=0.15): C.append((t,HQ+'mouse_click.mp3',g,pan))
HEART2=rd(SX+'impact/heart.flac',ss=25.25,to=26.95)        # two heartbeat pairs (first thump at +0.11 s)
HEART1=rd(SX+'impact/heart.flac',ss=25.25,to=26.15)        # one pair
def spin(sp,g=0.42):
    last=-1; ts=r.roul_ticks(sp)
    for k,t in enumerate(ts):
        if t-last<0.045 and k<len(ts)-1: continue
        C.append((t,TICK(k),g*(1.15 if k==len(ts)-1 else 1.0),0.25*(1 if k%2 else -1))); last=t
def shatter(t,g=0.85):
    C.extend([(t-0.03,EL+'crystal_shatter.mp3',g,0.0),(t-0.095,HQ+'impact_boom.mp3',0.42,0.0),(t,HQ+'hit_short.mp3',0.35,0.0)])

# transitions: flash = fast whoosh peaking on the cut, dissolve = soft swell, plain cut = barely-there air
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    if k_<1: continue
    tr=o.get('tr'); pan=0.35 if k_%2 else -0.35
    if not tr: C.append((t0-0.1,HQ+'whoosh_fast.mp3',0.12,pan))
    elif tr[0] in('flash','flashred'): C.append((t0-0.09,HQ+'whoosh_fast.mp3',0.4 if tr[1]>0.09 else 0.24,pan*0.6))
    else: C.append((t0-0.43+tr[1]/2,HQ+'whoosh_soft.mp3',0.4,0.0))
# --- hook: glowing +15 sword, the button, the +16 try -> shatter
C.append((0.12,HQ+'whoosh_soft.mp3',0.22,0.0)); C.append((0.05,HQ+'stealth_shimmer.mp3',0.16,0.0))
thud(w(4)-0.04,1,0.28)                                                     # ТОЧИТЬ button
C.append((TSH0-1.25,rd(SX+'riser/riser_tension.wav',ss=1.5),0.22,0.0,1.25)) # tension into the try
click(w(7)-0.05,0.75)                                                      # press
shatter(TSH0)
C.append((w(9)-0.04,SLAP,0.36,-0.1))                                       # −1 МЕСЯЦ ЖИЗНИ
# --- safe +1..+3
thud(w(12)-0.04,2,0.26)                                                    # ЗАТОЧКА
C.append((w(14)-0.06,HQ+'paper_swipe.mp3',0.5,0.3))                        # the scroll flies in
C.append((w(16)+0.1,HQ+'sparkle.mp3',0.3,0.0))                             # ...and lands on the sword
for k_,tp in enumerate((w(17),w(19),w(21))):
    click(tp-0.12,0.42,0.2)
    C.append((tp-0.05,rd(HQ+'sparkle.mp3',af=pitch(2*k_)),0.3,-0.1+0.1*k_))  # each safe plus rings a step higher
    C.append((tp-0.04,SX+'warm/counter_land_latch.wav',0.3,0.0))
C.append((w(23)-0.04,SX+'warm/counter_land_latch.wav',0.45,0.0))          # БЕЗОПАСНО
# --- casino: spin -> success
thud(w(25)-0.04,3,0.26)                                                    # roulette bar
stamp(w(27)-0.04,0.45,0.32)                                                # КАЗИНО
spin(S1); C.append((S1[0]+0.15,HEART1,0.55,0.0))
C.extend([(S1[1]-0.08,EL+'blade_ignite.mp3',0.62,0.0),(S1[1],SX+'warm/counter_land_latch.wav',0.5,0.0)])
C.append((w(32)-0.04,HQ+'sparkle.mp3',0.22,0.2))                           # светится
# spin -> fail -> crystals
spin(S2); C.extend([(S2[1],HQ+'hit_short.mp3',0.5,0.0),(S2[1]-0.095,HQ+'impact_boom.mp3',0.28,0.0)])
shatter(TSH1,0.9)
thud(w(38)-0.04,1,0.26)                                                    # МЕЧ → КРИСТАЛЛЫ
# --- blessed scroll: intact, fail -> rolls back to +0
C.append((w(39)-0.04,HQ+'logo_reveal.mp3',0.18,0.0)); C.append((w(39),HQ+'stealth_shimmer.mp3',0.14,0.0))
thud(w(42)-0.04,2,0.26)                                                    # МЕЧ НЕ ЛОМАЕТСЯ
spin(S3); C.extend([(S3[1],HQ+'hit_short.mp3',0.5,0.0),(S3[1]-0.095,HQ+'impact_boom.mp3',0.28,0.0)])
C.append((REW0-0.05,rd(HQ+'whoosh_soft.mp3',af='areverse,'+pitch(-5)),0.5,0.0))   # power-down rewind
for k_,tr in enumerate(REWS[1:]): C.append((tr,rd(TICK(k_),af=pitch(-5)),0.42,0.2*(1 if k_%2 else -1)))
boom(w(50)-0.04,0.48,0.5)                                                  # +0
# --- the blacksmith crowd
C.append((w(52)-0.06,EL+'anvil_3hits.mp3',0.5,-0.25)); C.append((w(52)+0.52,EL+'anvil_3hits.mp3',0.32,-0.3))
C.append((c(51)+0.05,HQ+'crowd_cheer.mp3',0.1,0.0,c(59)-c(51)))           # murmur on the square
thud(w(52)-0.04,1,0.22)                                                    # ТОЛПА ЗРИТЕЛЕЙ
C.append((w(62)-1.3,EL+'crowd_murmur_gasp.mp3',0.55,0.0))                  # the gasp lands on «сломал»
C.append((w(62)-0.04,SLAP,0.36,0.1))                                       # СЛОМАЛ НА +11
thud(w(66)-0.04,2,0.26)                                                    # ВЕСЬ СЕРВЕР ПОМНИТ
# --- the maths
stamp(w(73)-0.04,0.45,0.35)                                                # L2META card
thud(w(77)-0.04,1,0.3); thud(w(81)-0.04,2,0.3,-0.15); thud(w(83)-0.04,3,0.26,0.15)   # chance rows
for i in range(12): C.append((w(84)+i*0.035+0.02,TICK(i),0.22,(r.G12P[i][0]-540)/700))
R=random.Random(3)
for i,tb in r.G12B.items():
    C.append((tb-0.02,rd(EL+'crystal_shatter.mp3',af=pitch(R.choice((-3,-1,1,3)))),0.17,(r.G12P[i][0]-540)/700,0.4))
C.append((w(90)-0.06,EL+'blade_ignite.mp3',0.4,0.0)); thud(w(90)-0.04,3,0.3)          # 1 ИЗ 12
tick_wheel(w(92)-0.04,0.5,10,g=0.24,g_last=0.28)                                       # 280 swords fill in
C.append((w(94)-0.05,rd(HQ+'whoosh_soft.mp3',af='areverse,'+pitch(-3)),0.38,0.0))     # they all go grey
boom(w(95)-0.04,0.6,0.55); C.append((w(95)-0.02,SX+'impact/stinger_bell_heavy_05.ogg',0.22,0.0))   # 1 ИЗ 280
# --- final: +3, «+4?», heartbeat, the tap -> silence
C.append((c(99)+0.15,HEART2,0.55,0.0))
thud(w(103)-0.04,2,0.28)                                                   # +4?
click(TAP-0.04,0.85,0.1); C.append((TAP,HQ+'hit_short.mp3',0.35,0.0))
C.append((TAP+0.3,HEART1,0.65,0.0))                                        # alone in the silence
C.append((w(105)-0.04,SLAP,0.34,-0.1))                                     # ПИШИ В КОММЕНТАХ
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
