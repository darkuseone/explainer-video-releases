# l2m21 mix: story voice = ElevenLabs v4 (Markus's voice clone), CTA v3 reused from l2m10/v/cta3.wav, the series bed
# (audio/music/CuIAqvgYvYSIBrRdLAub.mp3, 124 BPM) ducked ~-19 dB under the voice.
# SFX: only the bank (audio/sfx/hq, warm, foley, ambient, impact, ui/picker_tick_*) — no new generations.
# Banned sounds from audio/INDEX.md are not used. Prints landing = paper swipe + warm thud, date imprints = soft phone shutter,
# counters = picker ticks + counter_land_latch, film strips = film crackle + soft whoosh.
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

w=r.w; c=r.c; AV0=r.AV0; DROP=r.DROP; TCLK=r.TCLK
TB,TC,TD,TE,TF,TG,TH,TI=r.TB,r.TC,r.TD,r.TE,r.TF,r.TG,r.TH,r.TI
# ---- music automation (multiplies the ducked bed): quieter on the old prints, it lifts on «А теперь представь»
# and on the glass (present day), a small dip under «Персонажи… серверах, которых давно нет».
MK=[(0,0.85),(TB,0.85),(TD,1.0),(w(51)-0.2,1.0),(w(51)+0.2,0.7),(w(59)+0.3,0.7),(TF-0.1,1.2),(TF+1.0,1.0),
    (TG-0.1,1.0),(TG+0.15,1.35),(TG+1.4,1.0),(w(102)-0.15,1.0),(w(102)+0.1,1.3),(AV0-0.05,1.3),(AV0+0.1,0.6),(AV0+DROP,1.0),(r.TOT,1.0)]
tt=np.arange(len(mu))/SR; mu*=np.interp(tt,[x[0] for x in MK],[x[1] for x in MK])[:,None]
e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0.0,len(mu)-e0)[:,None]

C=[]   # (t, file|array, gain, pan[, dur])
TICK=lambda k: SX+f'ui/picker_tick_{k%3+1}.wav'
LATCH=SX+'warm/counter_land_latch.wav'
def thud(t,n,g=0.28,pan=0.0): C.append((t+0.06-0.19,SX+f'warm/reveal_slide_thud_{n}.wav',g,pan))
def swipe(t,g=0.3,pan=0.0): C.append((t-0.32,HQ+'paper_swipe.mp3',g,pan))         # swipe peak (0.39 s) ~ just before the landing
def land(t,n,g=0.26,pan=0.0): swipe(t+0.25,g+0.04,pan); thud(t+0.28,n,g,pan)          # a print lands on the desk (land() takes ~0.3 s)
def shutter(t,g=0.11,pan=0.0): C.append((t-0.01,FO+'n20_phone_shutter.mp3',g,pan))     # the orange date imprint burns in
def click(t,g=0.6,pan=0.15): C.append((t,HQ+'mouse_click.mp3',g,pan))
def tick(t,k=0,g=0.5,pan=0.15): C.append((t,TICK(k),g,pan))
def tap(t,pan=0.3): click(t-0.01,0.42,pan); tick(t+0.01,1,0.4,pan)       # a finger tap on the phone screen

# --- A. hook: the print of the castle, '06 12 13, the big «20 ЛЕТ»
land(-0.06,1,0.3); shutter(0.30)
thud(w(3)-0.05,2,0.3); C.append((w(3)-0.04,HQ+'hit_short.mp3',0.26,0.0))
thud(w(4)-0.05,3,0.24)
# --- B. the film strip: crackle + a slow whoosh, the date, «КОРЕЯ · 13.12.2006» typed
C.append((TB-0.43+0.1,HQ+'whoosh_soft.mp3',0.3,-0.2)); C.append((TB-0.05,SX+'ambient/s02_film_crackle.mp3',0.22,0.0,TC-TB+0.1))
shutter(w(6)-0.06,0.12); C.append((w(9)-0.06-0.43,HQ+'typing.mp3',0.5,0.15,0.75))
C.append((w(16)-0.12-0.43+0.1,HQ+'whoosh_soft.mp3',0.24,0.2))
# --- C. the night print, the two dates, 27 days counter
land(TC,2,0.28); shutter(TC+0.38); shutter(TC+0.55,0.08,-0.2); shutter(w(26)-0.06,0.08,-0.2)
tc=w(27)-0.06; t1=w(30)+0.12; prev=-1
for kk in range(0,400):
    tt_=tc+kk/100.0
    if tt_>t1: break
    k_=min(1.0,(tt_-tc)/(t1-tc)); n=int(round(27*(1-(1-k_)**2)))
    if n!=prev and n%2==1 and n<27: tick(tt_,n,0.32,0.15)
    prev=n
C.append((t1-0.02,LATCH,0.42,0.1))
# --- D. the pile: three prints land, the dates burn in
for p in r.PILE[:3]: land(p['tl'],1+(p['seed']%3),0.26,(p['x']-540)/900)
for p in r.PILE[:3]: shutter(p['td'],0.07,(p['x']-540)/900)
# --- E. the years go by: a tick on every year, a latch on 2025, the late print freezes, the disconnect
t0=w(45)-0.06; t1=w(50)+0.3; prev=2007
yrs=[]
for kk in range(0,600):
    tt_=t0+kk/200.0
    if tt_>t1+0.02: break
    k_=r.ease((tt_-t0)/(t1-t0)); yr=2007+int(round(18*k_))
    if yr!=prev: yrs.append((tt_,yr)); prev=yr
for i_,(tt_,yr) in enumerate(yrs[:-1]): tick(tt_,i_,0.3,-0.1)
if yrs: C.append((yrs[-1][0]-0.02,LATCH,0.38,-0.1))
land(r.PILE[3]['tl'],3,0.24,0.05)
C.append((w(56)-0.05,FO+'n18_plug_pull.mp3',0.16,0.0))                    # the last print freezes: the client drops
C.append((w(58)-0.1-0.43,HQ+'typing.mp3',0.55,0.1,0.8))                    # СВЯЗЬ С СЕРВЕРОМ ПРЕРВАНА
# --- F. «А теперь представь»: the live print with the avatar lands on top
C.append((TF-0.43+0.1,HQ+'whoosh_soft.mp3',0.32,0.0)); land(TF+0.02,2,0.3); shutter(TF+0.45,0.12)
# --- G. desk -> glass: the PC print and the phone, strikes, taps
C.append((TG-0.09,HQ+'whoosh_fast.mp3',0.3,0.0)); land(TG+0.1,1,0.26,-0.1)
C.append((TG+0.42-0.19,SX+'warm/reveal_slide_thud_3.wav',0.24,0.1))     # the phone rises into place
shutter(TG+0.5,0.1,0.2)
for s_,x,ta,ts in r.STRIKE: thud(ta,2,0.18,(x-540)/600); C.append((ts-0.32,HQ+'paper_swipe.mp3',0.16,(x-540)/600))
C.append((c(80)+0.25-0.43,HQ+'typing.mp3',0.38,0.0,0.7))                  # ЗАПИСЬ С ТЕЛЕФОНА
for k_,(tp,_) in enumerate(r.G_TAPS): tap(tp,0.3)
for k_,(t_,_,_) in enumerate(r.G_PH[1:]): C.append((t_-0.09,HQ+'whoosh_fast.mp3',0.12,0.25*(1 if k_%2 else -1)))
# --- H. metro: a soft whoosh on the cut, the 05:00 timer ticks once per second
C.append((TH-0.43+0.1,HQ+'whoosh_soft.mp3',0.3,0.0)); shutter(w(92)-0.06,0.1)
for s_ in range(1,4):
    if w(92)-0.06+s_<TI: tick(w(92)-0.06+s_,s_,0.22,0.0)
# --- I. the two prints side by side: «Двадцать лет ждали — дождались.»
C.append((TI-0.43+0.1,HQ+'whoosh_soft.mp3',0.3,0.0)); land(TI,3,0.28,-0.1); shutter(TI+0.3,0.1,0.15)
thud(w(105)-0.04,1,0.26); C.append((w(105)-0.02,HQ+'hit_short.mp3',0.24,0.0))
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
