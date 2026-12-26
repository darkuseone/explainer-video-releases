# l2m22 mix: story voice = ElevenLabs v4 (Markus's voice clone), CTA v3 reused from l2m10/v/cta3.wav, the series bed
# (audio/music/CuIAqvgYvYSIBrRdLAub.mp3, 124 BPM) ducked ~-19 dB under the voice.
# SFX: only the bank (sfx/hq, warm, foley, ambient, ui/picker_tick_*) - no new generations, nothing from the banned list.
# Idea: the hum of the PC lives as long as the PC is on; the plug is pulled -> hum and music stop.
import json, subprocess, numpy as np, os
from scipy.io import wavfile
import r
SR=48000; B=os.path.dirname(os.path.abspath(__file__))+'/'
AU='/home/user/explainer-video-releases/audio/'
SX=AU+'sfx/'; HQ=SX+'hq/'; FO=SX+'foley/'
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
st=rd(B+'../v2/story.wav'); put(vo,st,r.OFF)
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

w=r.w; c=r.c; AV0=r.AV0; DROP=r.DROP; TCLK=r.TCLK
TB,TB2,TB3,TC,TC2,TCL,TD,TD2,TD3,TE,TF,TG,TX,TG2,TH,TI,TOFF=r.TB,r.TB2,r.TB3,r.TC,r.TC2,r.TCL,r.TD,r.TD2,r.TD3,r.TE,r.TF,r.TG,r.TX,r.TG2,r.TH,r.TI,r.TOFF
# ---- music automation: everything stops when the plug is pulled («торговля окончена»), returns with the morning, lifts on the phone
MK=[(0,0.95),(TB,0.85),(TC2,0.85),(TCL,0.6),(TD,0.95),(TD2,0.95),(TD3-0.02,0.7),(TD3+0.06,0.0),(TE-0.05,0.0),(TE+0.25,0.8),(TF-0.1,1.0),(w(61)-0.1,1.0),(w(61)+0.2,1.35),
    (TG+1.3,1.0),(TX,1.0),(TX+0.1,0.7),(TH,0.85),(TI,1.0),(TOFF-0.02,1.0),(TOFF+0.1,0.45),(AV0-0.05,0.7),(AV0+0.1,0.6),(AV0+DROP,1.0),(r.TOT,1.0)]
tt=np.arange(len(mu))/SR; mu*=np.interp(tt,[x[0] for x in MK],[x[1] for x in MK])[:,None]
e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0.0,len(mu)-e0)[:,None]
# ---- the PC itself: a low fan / transformer hum lives exactly as long as the computer is on (the sound tells the story too)
def loop(x,sec,xf=0.35):
    n=int(xf*SR); r_=np.linspace(0,1,n)[:,None]; o=x.copy()
    while len(o)<int(sec*SR)+n: o=np.concatenate([o[:-n],o[-n:]*(1-r_)+x[:n]*r_,x[n:]])
    return o[:int(sec*SR)]
HK=[(0,1.0),(TB,1.0),(TB+0.05,1.35),(TB3-0.02,1.35),(TB3+0.05,1.0),(TD-0.02,1.0),(TD+0.05,0.7),(TD2,0.7),(TD2+0.05,0.5),(w(47)-0.05,0.5),(w(47)-0.02,0.0),(TE-0.02,0.0),(TE+0.3,0.8),(TF,1.0),
    (w(64)-0.1,1.0),(TG,0.0),(TI-0.03,0.0),(TI+0.05,1.0),(TOFF,1.0),(TOFF+0.08,0.0),(r.TOT,0.0)]
hum=loop(rd(SX+'ambient/oven_hum.wav','lowpass=f=1400'),r.TOT); hum=hum/arms(hum.mean(1))*arms(st.mean(1))*10**(-27/20)
fx[:len(hum)]+=hum*np.interp(np.arange(len(hum))/SR,[x[0] for x in HK],[x[1] for x in HK])[:,None]

C=[]   # (t, file|array, gain, pan[, dur])
TICK=lambda k: SX+f'ui/picker_tick_{k%3+1}.wav'
LATCH=SX+'warm/counter_land_latch.wav'
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def click(t,g=0.6,pan=0.1): C.append((t,HQ+'mouse_click.mp3',g,pan))
def tick(t,k=0,g=0.5,pan=0.15): C.append((t,TICK(k),g,pan))
def tap(t,pan=0.1): click(t-0.01,0.42,pan); tick(t+0.01,1,0.4,pan)
def soft(t,g=0.28,pan=0.0): C.append((t-0.43+0.1,HQ+'whoosh_soft.mp3',g,pan))
def fast(t,g=0.2,pan=0.0): C.append((t-0.09,HQ+'whoosh_fast.mp3',g,pan))
def sign(t,n=1,g=0.26,pan=0.0): thud(t,n,g,pan); tick(t+0.02,n,0.34,pan)
def crt_off(t,g=1.0):                                                      # power button, the picture collapses, a dull thump
    C.append((t-0.03,LATCH,0.5*g,0.0)); C.append((t-0.02,FO+'n18_plug_pull.mp3',0.20*g,0.0)); fast(t+0.10,0.20*g); thud(t+0.30,2,0.26*g)

# --- A. hook: the clock runs from 23:12 to 03:47
thud(0.02,1,0.3); C.append((0.0,HQ+'hit_short.mp3',0.24,0.0))
prev=None; t0=w(3)-0.1; n_=0; last=-1
for kk in range(int(t0*100),int((w(7)+0.25)*100)):
    q=kk/100.0; h=int(r.clock_time(q))//15
    if h!=prev and prev is not None and q-last>0.075: tick(q,n_,0.34,0.1); n_+=1; last=q
    prev=h
C.append((w(7)+0.16,LATCH,0.44,0.1))
# --- B. into the market, sitting down, the sign over the head
soft(TB,0.3); soft(TB2,0.22,-0.2); fast(TB3,0.14)
sign(w(19)+0.08,1,0.3); C.append((w(19)+0.1-0.43,HQ+'typing.mp3',0.7,0.1,0.8)); prev=None; last=-1
for kk in range(int((w(24)-0.1)*100),int(TC*100)):
    q=kk/100.0; h=int(r.clock_time(q))//12
    if h!=prev and prev is not None and q-last>0.09: tick(q,kk,0.20,0.25); last=q
    prev=h
# --- C. the client is closed, the sign goes out
soft(TC,0.2); click(TCL-0.03,0.75,0.2); fast(TCL+0.1,0.2,-0.1); C.append((w(39)+0.03,FO+'n18_plug_pull.mp3',0.10,0.0)); thud(w(39)+0.2,3,0.22)
# --- D. the block hums till the morning; the plug; silence
C.append((TD-0.15,SX+'ambient/s01_wind_howl.mp3',0.20,0.0,TD2-TD+0.35))
for k_ in range(9): tick(TD+0.10+k_*0.13,k_,0.17,0.6*(-1)**k_)
soft(TD2,0.2); C.append((w(47)-0.06,FO+'n18_plug_pull.mp3',0.62,0.0)); thud(w(47)+0.0,2,0.3)
fast(TD3+0.08,0.16); thud(TD3+0.42,3,0.26)
# --- E. the morning: running to the monitor
C.append((TE+0.0,LATCH,0.3,0.0)); soft(w(53),0.34); thud(w(54)+0.1,1,0.26); sign(w(55)+0.02,2,0.26)
# --- F. the same square: the phone rises in front of the old monitor, the monitor goes down
soft(TF,0.2); soft(w(61)+0.05,0.32); thud(w(61)+0.28,3,0.28); C.append((w(64)-0.05,LATCH,0.26,0.0))
# --- G. the phone rises, three steps, the game is closed, the seller stays
soft(TG+0.05,0.26); sign(w(68)+0.02,1,0.28); tap(w(67)); tap(w(69)-0.02); C.append((w(71)+0.02,LATCH,0.34,0.25)); tap(w(72)); click(TX-0.02,0.55,0.1); fast(TX+0.1,0.2)
soft(TG2+0.08,0.28); thud(TG2+0.12,2,0.22)
# --- H. winter street, pocket
C.append((TH-0.1,SX+'ambient/s01_wind_howl.mp3',0.16,0.0,TI-TH+0.25)); C.append((TH+0.02,HQ+'paper_swipe.mp3',0.22,0.1)); sign(w(84)-0.04,3,0.28,-0.1); C.append((w(84)+0.12,HQ+'coins_drop.mp3',0.13,-0.1))
# --- I. twenty years later the computer can be switched off
soft(TI,0.26); crt_off(TOFF,1.15); sign(TOFF+r.COFF,1,0.3)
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
