# l2m09 mix: story voice (ElevenLabs, user's voice clone) + avatar CTA, dark cinematic bed (looped by whole bars, ducked ~-19 dB
# under the voice), SFX on events (hook counter, cuts, nickname tags, loot rows, adena counter, stamps, gavel, end-screen click).
import json, subprocess, numpy as np, os
from scipy.io import wavfile
import r
SR=48000; B=os.path.dirname(os.path.abspath(__file__))+'/'
SX='/home/user/explainer-video-releases/audio/sfx/'
MUS='/home/user/explainer-video-releases/audio/music/CuIAqvgYvYSIBrRdLAub.mp3'   # dark cinematic electronic, 124 BPM (ElevenLabs)
def rd(p,gain_db=0.0):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()*10**(gain_db/20)
N=int((r.TOT+0.3)*SR)
def put(bus,x,t,g=1.0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(bus)-i)
    if n>0: bus[i:i+n]+=x[:n]*g
def arms(x): x=x[np.abs(x)>1e-3]; return np.sqrt(np.mean(x**2))
vo=np.zeros(N,np.float32); mu=np.zeros(N,np.float32); fx=np.zeros(N,np.float32)
st=rd(B+'../v/story.wav'); put(vo,st,r.OFF)
put(vo,rd(B+'../v/cta.wav'),r.CTA0)
# music: 0..40 s, then jump back exactly 8 bars (124 BPM) and play on; 60 ms crossfade at the seam
m=rd(MUS); BAR=4*60/124; a=int(40.0*SR); j=int((40.0-8*BAR)*SR); xf=int(0.06*SR)
tail=m[j:].copy(); seam=m[a:a+xf]*np.linspace(1,0,xf)+tail[:xf]*np.linspace(0,1,xf)
bed=np.concatenate([m[:a],seam,tail[xf:]]); put(mu,bed,0.0)
g_duck=arms(st)*10**(-19/20)/arms(bed[:int(40*SR)])
env=np.abs(vo); k=int(0.05*SR); env=np.convolve(env,np.ones(k)/k,'same')
sm=np.zeros_like(env); a_att=np.exp(-1/(0.03*SR)); a_rel=np.exp(-1/(0.4*SR)); s=0.0
for i in range(0,len(env),48):
    v=env[i]; s=v+(s-v)*(a_att**48 if v>s else a_rel**48); sm[i:i+48]=s
d=np.clip(sm/0.03,0,1); mu*=g_duck*((1-d)*2.2+d*1.0)
e0=int((r.TOT-1.4)*SR); mu[e0:]*=np.linspace(1,0.0,len(mu)-e0)
w=r.w; c=r.c; SC=r.SC; AV0=r.AV0
C=[(0.0,SX+'impact/boom.wav',0.55),(0.0,SX+'bolt9/bass_hit_sub.wav',0.5),(0.02,SX+'nuk10/count_roll.wav',0.35)]
C+=[(0.04+i*0.045,SX+'nuk10/count_tick.wav',0.12) for i in range(12)]
C+=[(0.58,SX+'warm/counter_land_latch.wav',0.45)]
# transitions
for k_,(t0,t1,shot,mode,o) in enumerate(SC):
    tr=o.get('tr')
    if not tr: C.append((t0-0.02,SX+'whoosh/w2.wav',0.12)); continue
    if tr[0] in('flash','flashred'): C.append((t0-0.06,SX+'whoosh/whoosh_sharp.wav',0.3))
    else: C.append((t0-0.05,SX+'whoosh/whoosh_soft.wav',0.3))
C+=[(c(5)+0.3,SX+'foley/coin_pickup.wav',0.35),(c(5)+0.75,SX+'foley/coin_pickup.wav',0.25)]
C+=[(w(16)-0.04,SX+'impact/n02b_sticker_slap.mp3',0.38),(w(19)-0.04,SX+'impact/n02b_sticker_slap.mp3',0.35)]
C+=[(w(21)-0.06,SX+'impact/boom.wav',0.5),(w(21)-0.06,SX+'bolt9/bass_hit_sub.wav',0.55)]
C+=[(c(26)+0.05,SX+'foley/rumble_air.wav',0.45),(w(29)-0.1,SX+'crowd/ooh_1.mp3',0.35)]
C+=[(c(30),SX+'pos10/stealth_slide.wav',0.4),(c(30)+0.1,SX+'ui/shimmer_0.mp3',0.3)]
C+=[(w(34)-0.04,SX+'ui/pop1.wav',0.35),(w(37)-0.04,SX+'ui/pop2.wav',0.35)]
C+=[(c(41)+x,SX+'foley/coin_pickup.wav',g) for x,g in ((0.2,0.35),(0.55,0.3),(0.95,0.28),(1.3,0.25))]
C+=[(w(52)-0.05,SX+'whoosh/swipe_paper.wav',0.3)]
C+=[(w(55)-0.05,SX+'warm/reveal_slide_thud_1.wav',0.4)]+[(w(i)-0.05,SX+'ui/pop1.wav',0.3) for i in (57,61,65)]
C+=[(w(69)-0.05,SX+'nuk10/count_roll.wav',0.4),(w(69)+0.7,SX+'warm/counter_land_latch.wav',0.5)]
C+=[(w(72)-0.05,SX+'bolt9/bass_hit_sub.wav',0.5),(w(72)-0.03,SX+'foley/coin_pickup.wav',0.4),(w(72)+0.12,SX+'foley/coin_pickup.wav',0.3)]
C+=[(w(79)-0.04,SX+'ui/pop2.wav',0.3),(w(88)-0.04,SX+'impact/n02b_sticker_slap.mp3',0.38),(w(97),SX+'impact/hit_thud.wav',0.3)]
C+=[(w(104)-0.04,SX+'impact/stamp1.wav',0.6),(w(110)-0.04,SX+'impact/n02b_sticker_slap.mp3',0.38)]
C+=[(w(116)-0.04,SX+'ui/pop1.wav',0.3),(w(120)-0.04,SX+'ui/pop2.wav',0.32),(w(128)-0.04,SX+'impact/n02b_sticker_slap.mp3',0.35)]
C+=[(c(131)+0.05,SX+'ui/pro_typing_key_soft.wav',0.3),(w(133),SX+'eif9/calc_beep.wav',0.3)]
C+=[(w(136)-0.04,SX+'impact/stamp1.wav',0.6),(w(136)-0.04,SX+'bolt9/bass_hit_sub.wav',0.5)]
C+=[(c(138)+0.06,SX+'impact/n04_door_knock.mp3',0.55),(w(139)-0.02,SX+'impact/hit_thud.wav',0.35)]
C+=[(w(140)-0.05,SX+'nuk10/count_roll.wav',0.35),(w(140)+0.5,SX+'warm/counter_land_latch.wav',0.45)]
C+=[(w(146)-0.04,SX+'impact/n02b_sticker_slap.mp3',0.35),(c(143)+0.2,SX+'ui/shimmer_0.mp3',0.3)]
C+=[(w(154)-0.04,SX+'impact/stamp1.wav',0.55),(w(154)-0.04,SX+'bolt9/bass_hit_sub.wav',0.45)]
SHR,TCLK=r.SHR,r.TCLK
C+=[(AV0-0.35,SX+'whoosh/whoosh_soft.wav',0.4),(AV0-0.3,SX+'ui/shimmer_0.mp3',0.25),
    (SHR-0.02,SX+'whoosh/swipe_flick.wav',0.35),(SHR+0.12,SX+'ui/logo1.wav',0.3),(SHR+0.35,SX+'ui/pop1.wav',0.3),
    (TCLK,SX+'ui/click1.wav',0.7),(TCLK+0.05,SX+'ui/ding1.wav',0.35),(TCLK+0.1,SX+'ui/particles_0.mp3',0.2)]
for t,p,g in C: put(fx,rd(p),t,g)
mix=vo+mu+fx*0.8
fo=int(0.25*SR); e=int(r.TOT*SR); mix[e-fo:e]*=np.linspace(1,0,fo); mix[e:]=0
mix=mix[:int(r.TOT*SR)]
wavfile.write(B+'mix_pre.wav',SR,np.stack([mix,mix],1).astype(np.float32))
o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
print('mix ok',j['input_i'],'music gain',round(float(g_duck),3))
