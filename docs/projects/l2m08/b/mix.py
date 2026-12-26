# l2m08 mix: story voice + avatar CTA (l2m07 clip) + narrator tail, ElevenLabs score (ducked), SFX on montage cuts, plates, cards, counters.
import json, subprocess, numpy as np, os
from scipy.io import wavfile
import r
SR=48000; B=os.path.dirname(os.path.abspath(__file__))+'/'
SX='/home/user/explainer-video-releases/audio/sfx/'; M=B+'../m/'; M7=B+'../../l2m07/m/'
def rd(p,gain_db=0.0):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()*10**(gain_db/20)
N=int((r.TOT+0.3)*SR)
def put(bus,x,t,g=1.0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(bus)-i)
    if n>0: bus[i:i+n]+=x[:n]*g
vo=np.zeros(N,np.float32); mu=np.zeros(N,np.float32); fx=np.zeros(N,np.float32)
st=rd(B+'../v/story.wav'); put(vo,st,r.OFF)
av=rd(r.V7+'av.wav'); av=av[:int(3.48*SR)]; f=int(0.04*SR); av[-f:]*=np.linspace(1,0,f)
def arms(x): x=x[np.abs(x)>1e-3]; return np.sqrt(np.mean(x**2))
av*=arms(st)/arms(av); put(vo,av,r.AV0)
put(vo,rd(r.V7+'cta.wav'),r.NB0)
m=rd(M+'music.mp3'); put(mu,m,0.0)
env=np.abs(vo); k=int(0.05*SR); env=np.convolve(env,np.ones(k)/k,'same')
sm=np.zeros_like(env); a_att=np.exp(-1/(0.03*SR)); a_rel=np.exp(-1/(0.35*SR)); s=0.0
for i in range(0,len(env),48):
    v=env[i]; s=v+(s-v)*(a_att**48 if v>s else a_rel**48); sm[i:i+48]=s
d=np.clip(sm/0.04,0,1); mu*=((1-d)*1.0+d*0.30)*0.58
# music fades out under the end screen tail
e0=int((r.TOT-1.2)*SR); mu[e0:]*=np.linspace(1,0.25,len(mu)-e0)
w=r.w; SC=r.SC
C=[(0.0,SX+'impact/boom.wav',0.6),(0.0,M7+'sfx_slash.mp3',0.6)]
C+=[(SC[k][0],SX+'whoosh/whoosh_sharp.wav',0.32) for k in range(1,8)]
C+=[(0.05+i*0.026,SX+'nuk10/count_tick.wav',0.12) for i in range(30)]
C+=[(w(2)-0.05,SX+'impact/stamp1.wav',0.6),(w(2)-0.05,SX+'bolt9/bass_hit_sub.wav',0.5)]
# section transitions (paper tears) and plates
for k,(t0,t1,shot,mode,o) in enumerate(SC):
    tr=r.TR.get(k,('cut',0))[0]
    if tr=='tear': C.append((t0-0.05,SX+'whoosh/swipe_paper.wav',0.5))
    elif tr=='dissolve': C.append((t0,SX+'whoosh/whoosh_soft.wav',0.3))
plates=[17,42,73,90,106,131,151]
C+=[(w(i),SX+'impact/n02b_sticker_slap.mp3',0.42) for i in plates]
C+=[(w(i)+0.12,SX+'ui/pop1.wav',0.25) for i in plates]
cards=[24,35,46,64,78,94,111,124,139,157,158]
C+=[(w(i),SX+'whoosh/swipe_flick.wav',0.35) for i in cards]+[(w(i)+0.22,SX+'ui/click1.wav',0.35) for i in cards]
C+=[(w(7)-0.05,SX+'impact/n02b_sticker_slap.mp3',0.4),(w(80)+0.8,SX+'impact/n02b_sticker_slap.mp3',0.38),(w(102),SX+'impact/n02b_sticker_slap.mp3',0.4),
    (w(53)-0.1,SX+'eif10/thermo_rise.wav',0.4),(w(127)-0.05,SX+'warm/counter_land_latch.wav',0.5),(w(159)-0.05,SX+'warm/counter_land_latch.wav',0.5),
    (w(127)-0.05,SX+'nuk10/count_roll.wav',0.3),(w(159)-0.05,SX+'nuk10/count_roll.wav',0.3),
    (w(111),M7+'sfx_slash.mp3',0.4),(w(91),M7+'sfx_slash.mp3',0.45),(w(73)-0.1,M7+'sfx_battle.mp3',0.18),(w(157),SX+'foley/coin_pickup.wav',0.35),(w(161),SX+'foley/coin_pickup.wav',0.3)]
tb=w(170)-0.05
C+=[(tb,SX+'whoosh/whoosh_soft.wav',0.4)]+[(tb+0.12+k*0.09,SX+'ui/pop2.wav',0.18) for k in range(7)]
C+=[(w(171),SX+'ui/ding1.wav',0.3),(w(178),SX+'impact/hit_thud.wav',0.35)]
AV0,NB0=r.AV0,r.NB0
C+=[(AV0-0.35,SX+'whoosh/whoosh_soft.wav',0.45),(AV0-0.3,SX+'riser/swell_0.mp3',0.25),(AV0+2.2,SX+'whoosh/swipe_flick.wav',0.35),
    (AV0+3.25,SX+'ui/click1.wav',0.7),(AV0+3.3,SX+'ui/ding1.wav',0.35),(NB0+0.05,SX+'impact/plop.wav',0.3),(NB0+0.45,SX+'impact/n02b_sticker_slap.mp3',0.35),
    (NB0+0.78,SX+'foley/coin_pickup.wav',0.45),(NB0+0.9,SX+'foley/coin_pickup.wav',0.35),(NB0+1.05,SX+'foley/coin_pickup.wav',0.3),(NB0+0.8,SX+'ui/particles_0.mp3',0.3)]
for t,p,g in C: put(fx,rd(p),t,g)
mix=vo+mu+fx*0.8
fo=int(0.35*SR); e=int(r.TOT*SR); mix[e-fo:e]*=np.linspace(1,0,fo); mix[e:]=0
mix=mix[:int(r.TOT*SR)]
wavfile.write(B+'mix_pre.wav',SR,np.stack([mix,mix],1).astype(np.float32))
o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
print('mix ok',j['input_i'])
