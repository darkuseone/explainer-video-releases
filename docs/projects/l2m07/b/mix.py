# l2m07 mix: story voice + avatar CTA + narrator tail, ElevenLabs score (ducked under voice, breathes in the pauses), SFX on scene events.
import json, subprocess, numpy as np, os
from scipy.io import wavfile
import r
SR=48000; B=os.path.dirname(os.path.abspath(__file__))+'/'
SX='/home/user/explainer-video-releases/audio/sfx/'; M=B+'../m/'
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
put(vo,rd(B+'../v/story.wav'),r.OFF)
av=rd(B+'../v/av.wav'); av=av[:int(3.48*SR)]; f=int(0.04*SR); av[-f:]*=np.linspace(1,0,f)
# loudness-match avatar to narrator (RMS of active speech)
def arms(x): x=x[np.abs(x)>1e-3]; return np.sqrt(np.mean(x**2))
st=rd(B+'../v/story.wav'); av*=arms(st)/arms(av)
put(vo,av,r.AV0)
put(vo,rd(B+'../v/cta.wav'),r.NB0)
# music: duck by voice envelope
m=rd(M+'music.mp3'); put(mu,m,0.0)
env=np.abs(vo); k=int(0.05*SR); env=np.convolve(env,np.ones(k)/k,'same')
sm=np.zeros_like(env); a_att=np.exp(-1/(0.03*SR)); a_rel=np.exp(-1/(0.35*SR)); s=0.0
for i in range(0,len(env),48):
    v=env[i]; s=v+(s-v)*(a_att**48 if v>s else a_rel**48); sm[i:i+48]=s
d=np.clip(sm/0.04,0,1)
gain=(1-d)*1.0+d*0.30
mu*=gain*0.62
# SFX cues
w=r.w; we=r.we; SC=r.SC
C=[
 (0.02,M+'sfx_slash.mp3',0.85),
 (r.OFF+0.3,SX+'ui/pop1.wav',0.35),(r.OFF+1.55,SX+'ui/pop1.wav',0.35),(w(7),SX+'ui/pop2.wav',0.3),(w(9)-0.1,SX+'ui/pop1.wav',0.35),
 (w(7)-0.1,M+'sfx_marker.mp3',0.55),
 (we(10)+0.02,SX+'impact/glitch_hit.wav',0.4),(we(10),SX+'bolt9/bass_hit_sub.wav',0.45),
 (SC[1][0]-0.05,SX+'whoosh/swipe_paper.wav',0.55),(w(11),SX+'impact/stamp1.wav',0.6),(w(11),SX+'impact/boom.wav',0.35),
 (w(12),SX+'impact/n02b_sticker_slap.mp3',0.45),
 (SC[2][0],SX+'whoosh/whoosh_fast_heavy.wav',0.4),(w(18),SX+'impact/stamp1.wav',0.75),(w(18),SX+'eif9/metal_groan.wav',0.35),
 (w(19),SX+'impact/n02b_sticker_slap.mp3',0.4),
 (SC[3][0],SX+'whoosh/whoosh_sharp.wav',0.35),(w(21),SX+'impact/n02b_sticker_slap.mp3',0.4),(w(21)+0.15,M+'sfx_marker.mp3',0.35),(w(22)+0.25,M+'sfx_marker.mp3',0.3),
 (w(24)-0.1,SX+'whoosh/swipe_paper.wav',0.35),(w(25),SX+'eif10/thermo_rise.wav',0.45),
 (SC[4][0]-0.05,SX+'whoosh/swipe_paper.wav',0.55),(w(32),SX+'impact/n02b_sticker_slap.mp3',0.4),(w(35),SX+'hum9/flag_flap.wav',0.5),
 (w(38),SX+'pos10/level_drop.wav',0.45),(w(41),M+'sfx_slash.mp3',0.6),(w(41),M+'sfx_marker.mp3',0.5),
 (SC[5][0],SX+'riser/riser_tension.wav',0.3),(w(51)-0.1,SX+'whoosh/swipe_paper.wav',0.4),(23.6,M+'sfx_battle.mp3',0.22),
 (w(58)-0.03,SX+'impact/boom.wav',0.55),(w(58),SX+'bolt9/bass_hit_sub.wav',0.6),
 (SC[6][0],SX+'whoosh/whoosh_soft.wav',0.5),(SC[6][0]+0.3,SX+'impact/n02b_sticker_slap.mp3',0.35),(SC[6][0]+0.3,M+'sfx_marker.mp3',0.35),
 (SC[7][0]-0.05,SX+'whoosh/swipe_paper.wav',0.5),(SC[7][0]+0.3,M+'sfx_marker.mp3',0.3),(w(66)+0.3,M+'sfx_marker.mp3',0.3),
]
# ransom letters: stamp per word
C+=[(w(75),SX+'impact/stamp1.wav',0.5),(w(77),SX+'impact/stamp1.wav',0.55),(w(77)+0.25,SX+'impact/stamp_0.mp3',0.4)]
C+=[(SC[8][0],M+'sfx_slash.mp3',0.7),(SC[8][0]+0.05,M+'sfx_battle.mp3',0.35),(w(82)-0.1,SX+'impact/n02b_sticker_slap.mp3',0.35),(w(86),SX+'eif10/heartbeat_pair.wav',0.4)]
C+=[(SC[8][0]+0.1+i*0.11*5,SX+'nuk10/count_tick.wav',0.22) for i in range(4)]
C+=[(w(87)-0.9,SX+'riser/riser1.wav',0.35),(w(90),SX+'impact/boom.wav',0.7),(w(90),SX+'tri10/supernova_boom.wav',0.35),(w(90)+0.05,M+'sfx_marker.mp3',0.35),
    (w(91),SX+'bolt9/bass_hit_sub.wav',0.55),(SC[10][0],SX+'whoosh/whoosh_sharp.wav',0.3),(w(92),SX+'impact/n02b_sticker_slap.mp3',0.35),
    (w(96)-0.05,SX+'impact/n02b_sticker_slap.mp3',0.35),(w(99)+0.1,SX+'foley/n03_calendar_tear.mp3',0.6),
    (SC[12][0],SX+'bolt9/bass_hit_sub.wav',0.75),(SC[12][0],M+'sfx_slash.mp3',0.55),(w(102),SX+'impact/hit_thud.wav',0.5),
    (SC[13][0]-0.05,SX+'whoosh/swipe_paper.wav',0.45),(w(103),SX+'impact/n02b_sticker_slap.mp3',0.35),(w(103)+0.1,SX+'tri10/calm_chime.wav',0.35),
    (SC[14][0]+0.15,SX+'ui/logo1.wav',0.3),
    (r.AV0-0.35,SX+'whoosh/whoosh_soft.wav',0.45),(r.AV0-0.3,SX+'riser/swell_0.mp3',0.25),(r.AV0+2.2,SX+'whoosh/swipe_flick.wav',0.35),
    (r.AV0+3.25,SX+'ui/click1.wav',0.7),(r.AV0+3.3,SX+'ui/ding1.wav',0.35),(r.NB0+0.05,SX+'impact/plop.wav',0.3),(r.NB0+0.45,SX+'impact/n02b_sticker_slap.mp3',0.35),
    (r.NB0+0.78,SX+'foley/coin_pickup.wav',0.45),(r.NB0+0.9,SX+'foley/coin_pickup.wav',0.35),(r.NB0+1.05,SX+'foley/coin_pickup.wav',0.3),(r.NB0+0.8,SX+'ui/particles_0.mp3',0.3)]
for t,p,g in C: put(fx,rd(p),t,g)
mix=vo+mu+fx*0.8
# soft fade at the end
fo=int(0.35*SR); e=int(r.TOT*SR); mix[e-fo:e]*=np.linspace(1,0,fo); mix[e:]=0
mix=mix[:int(r.TOT*SR)]
st=np.stack([mix,mix],1)
wavfile.write(B+'mix_pre.wav',SR,st.astype(np.float32))
o=subprocess.run(['ffmpeg','-i',B+'mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rfind('{'):o.rfind('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix_pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','pcm_s16le',B+'mix.wav'],check=True)
print('mix ok',j['input_i'])
