import json,subprocess,math,numpy as np,soundfile as sf
B='/workspace/scipop/exomoons-storm58/prod/';S='/workspace/explainer-video-releases/audio/sfx/';E='/workspace/scipop/egovirus/sfx/'
BED='/workspace/music_cc/beds_2026_11/space_ambient/frank_nora_ambient_h_spaced_out.mp3'
SR=48000;LEAD=0.12;NF=1716;TOT=NF/25
def load(f,dur=None,ch=1):
    cmd=['ffmpeg','-v','error','-i',f]+(['-t',str(dur)] if dur else [])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32).reshape(-1,ch)
EV=[]
def e(t,f,g=-16,dur=None,fo=.08):EV.append((t,f,g,dur,fo))
def eo(x):x=min(1,max(0,x));return 1-(1-x)**3
PK=[E+f'picker_tick_{k}.wav' for k in (1,2,3)]
def counter(t0,t1,n=12,g=-21,land=True):
    ts=np.linspace(t0,t1,2000);p=[eo((t-t0)/(t1-t0)) for t in ts];last=t0-1
    for k in range(1,n):
        t=ts[np.searchsorted(p,k/n)]
        if t-last>=.05:e(t,PK[k%3],g);last=t
    if land:e(t1,S+'warm/counter_land_latch.wav',-15,.6)
# S1 hook
e(0.0,S+'impact/impact_0.mp3',-15,1.0,.3);e(0.02,S+'whoosh/whoosh_soft.wav',-18,.9)
counter(.25,2.15,16,-21)
for k in range(10):e(.3+k*.18,S+'ui/pop1.wav',-28)
e(2.9,S+'impact/stamp1.wav',-11,.8);e(2.92,S+'ui/RfX9NkwHXVNvcQqj2BQv.mp3',-22,.5)
# S2
e(3.7,E+'whoosh-short_1.wav',-17);e(3.85,S+'impact/stamp1.wav',-8,.8);e(3.97,E+'hit_1.wav',-14)
e(4.78,S+'whoosh/swipe_flick.wav',-17);e(5.84,E+'tick-crisp_1.wav',-17)
e(6.78,S+'whoosh/whoosh_soft.wav',-16,.9);e(6.85,S+'ui/photon.wav',-17,1.2,.3);e(7.1,S+'ui/sub_click.wav',-15)
for k in range(5):e(7.15+k*.11,S+'ui/click1.wav',-26)
# S3
e(8.48,S+'whoosh/swipe_paper.wav',-12)
for k in range(8):e(8.75+k*.075,PK[k%3],-18)
for k in range(10):e(9.3+k*.08,S+'ui/pro_typing_key_soft.wav',-19)
e(9.93,S+'impact/stamp1.wav',-9,.8)
e(10.58,S+'whoosh/whoosh_cinematic.wav',-15,1.6,.4);e(11.0,S+'ui/shimmer_0.mp3',-20)
e(12.65,S+'ui/sub_click.wav',-14);e(12.7,S+'tri10/orbit_tick.wav',-17)
for t in (13.02,13.36,13.62):e(t,S+'ui/pop2.wav',-17)
e(13.5,E+'hit_2.wav',-14);e(13.52,S+'impact/m4a_twist_sting.mp3',-19,1.2,.4)
# S4
e(14.48,S+'whoosh/whoosh_soft.wav',-16,.9);e(14.99,S+'ui/pop1.wav',-18)
e(15.6,S+'eif10/thermo_rise.wav',-15,1.2,.3);counter(15.69,16.7,10,-22)
e(16.95,S+'eif9/heat_shimmer.wav',-16,1.0,.3);e(16.96,S+'impact/glitch_hit.wav',-13)
e(17.98,S+'whoosh/whoosh_cinematic.wav',-16,1.4,.4)
counter(18.04,18.94,9,-20)
e(19.3,S+'pos10/field_hum.wav',-24,2.3,.5)
for t in (19.66,20.27,20.82,21.28):e(t,S+'nuk10/dot_pop.wav',-15);e(t+.02,E+'tick-crisp_2.wav',-19)
# S5
e(21.88,E+'whoosh-long_1.wav',-16,1.2);e(22.0,S+'tri10/spin_up.wav',-20,1.5,.4)
e(22.35,S+'ui/sub_click.wav',-15)
for k in range(10):e(22.4+k*.32,S+'tri10/orbit_tick.wav',-24)
e(24.26,E+'hit_1.wav',-14);e(24.28,S+'ui/photon.wav',-19,1.0,.3)
e(25.46,S+'impact/stamp1.wav',-9,.8)
e(26.5,S+'whoosh/whoosh_soft.wav',-16,.9);e(26.61,E+'snap_1.wav',-14)
for t in (26.75,26.98,27.2):e(t,S+'ui/pop2.wav',-19)
e(28.05,S+'ui/pop1.wav',-17)
for t in (28.15,28.65,29.3):e(t,S+'warm/reveal_slide_thud_1.wav',-14,.8);e(t,E+'swell_1.wav',-24)
e(29.6,S+'ui/tick2.wav',-18)
# S6
e(30.85,E+'whoosh-short_2.wav',-17);e(31.0,S+'whoosh/swipe_flick.wav',-18)
e(31.25,S+'ui/fit_pop_lip_pop.wav',-12);e(31.88,S+'impact/stamp1.wav',-8,.8);e(31.9,S+'impact/hit_thud.wav',-13)
e(32.45,S+'whoosh/whoosh_cinematic.wav',-15,1.4,.4);e(33.0,E+'whoosh-short_3.wav',-19)
e(33.75,S+'eif9/sun_sweep.wav',-18,1.2,.3);e(33.76,S+'foley/electric_airflow.wav',-23,1.0,.4)
e(34.93,S+'impact/n02b_sticker_slap.mp3',-12,.6);e(35.55,S+'whoosh/whoosh_sharp.wav',-18);e(35.82,S+'impact/n02b_sticker_slap.mp3',-12,.6)
e(37.02,S+'foley/n03_calendar_tear.mp3',-22,.6);e(38.26,E+'hit_2.wav',-13);e(38.28,S+'ui/shimmer_0.mp3',-19)
# S7
e(39.38,S+'whoosh/swipe_paper.wav',-14);e(39.45,E+'tick-crisp_3.wav',-16)
e(41.1,S+'pos10/quantum_ping.wav',-21);e(41.58,S+'ui/pop1.wav',-18);e(42.09,S+'ui/pop1.wav',-18)
e(42.6,S+'ui/chime_kalimba_g.wav',-15);e(42.95,S+'whoosh/swipe_flick.wav',-18)
e(43.1,S+'ui/glitch_0.mp3',-22,.8,.2);e(44.09,S+'ui/pop2.wav',-18);e(44.1,S+'impact/deflate.wav',-16,.6)
# S8
e(44.98,S+'whoosh/whoosh_cinematic.wav',-15,1.4,.4);e(45.0,S+'impact/hit_thud.wav',-12)
for t in (46.32,46.8,47.88):e(t,S+'impact/n02b_sticker_slap.mp3',-14,.6)
e(46.9,S+'whoosh/swipe_flick.wav',-21);e(48.0,S+'whoosh/swipe_flick.wav',-21)
e(48.16,S+'ui/ding1.wav',-17);e(48.96,S+'ui/tick3.wav',-16)
e(50.0,S+'whoosh/swipe_paper.wav',-13)
for t in (50.65,51.07,51.5):e(t,S+'nuk10/dot_pop.wav',-17)
e(51.66,S+'eif10/tape_ratchet.wav',-18,1.0,.3)
e(53.47,S+'riser/riser_forcefield_04.ogg',-18);e(53.5,E+'hit_1.wav',-12);e(53.52,S+'ui/photon.wav',-18,1.0,.3)
# S9
e(54.55,S+'whoosh/whoosh_soft.wav',-15,.9);counter(55.5,56.3,4,-19)
e(55.3,S+'ui/pop1.wav',-18);e(56.9,S+'ui/tick1.wav',-17);e(57.13,S+'warm/reveal_slide_thud_2.wav',-15,.8)
e(58.47,S+'impact/stamp1.wav',-9,.8);e(58.5,S+'impact/boom.wav',-19,1.0,.4)
e(59.08,S+'whoosh/whoosh_cinematic.wav',-15,1.4,.4)
for k in range(14):e(59.5+k*.09,S+'ui/pro_typing_key_soft.wav',-19)
e(60.69,S+'impact/stamp1.wav',-8,.8)
e(61.38,S+'whoosh/swipe_flick.wav',-17)
for k in range(3):e(61.5+(k+1)*.8/3,PK[k%3],-15)
e(62.34,S+'warm/counter_land_latch.wav',-14,.6)
# S10
e(63.62,E+'whoosh-short_2.wav',-17);e(63.75,S+'whoosh/whoosh_soft.wav',-19,.9)
e(65.05,E+'whoosh-long_2.wav',-16,1.2)
for t in (65.44,65.62,65.8):e(t,S+'tri10/calm_chime.wav',-19,1.2,.4)
e(66.46,E+'tick-crisp_1.wav',-17);e(66.97,S+'impact/impact_1.mp3',-15,2.0,.8);e(66.95,E+'swell_1.wav',-19)
# ---------- build ----------
N=int(round(TOT*SR));vo=np.zeros(N,np.float32)
v,sr=sf.read(B+'vo/vo.wav',dtype='float32');assert sr==SR
if v.ndim>1:v=v.mean(1)
o=int(LEAD*SR);vo[o:o+len(v)]=v[:N-o]
sfx=np.zeros(N,np.float32);cache={}
for t,f,g,dur,fo in EV:
    k=(f,dur)
    if k not in cache:cache[k]=load(f,dur)[:,0]
    a=cache[k].copy()
    if dur:n=min(len(a),int(fo*SR));a[-n:]*=np.linspace(1,0,n)
    s=int((t+LEAD)*SR);a=a*10**(g/20);a=a[:max(0,N-s)];sfx[s:s+len(a)]+=a
bed=load(BED,TOT+6,2)[int(4*SR):int(4*SR)+N]   # skip the slow fade-in
if len(bed)<N:bed=np.pad(bed,((0,N-len(bed)),(0,0)))
# normalize bed to ~ -20 LUFS-ish by RMS relative to voice
def rms(x):return float(np.sqrt(np.mean(x**2))+1e-9)
vr=rms(vo[vo!=0]);br=rms(bed)
bed=bed*(vr/br)   # bed matched to voice RMS, then ducked −19 dB under voice
hop=480;rr=np.sqrt(np.convolve(vo**2,np.ones(hop)/hop,'same')[::hop]);act=rr>0.01
hold=int(.6*SR/hop);a2=act.copy()
for i in np.where(act)[0]:a2[i:i+hold]=True
gdb=np.where(a2,-19.,-13.);sm=np.copy(gdb)
for i in range(1,len(sm)):
    c=.25 if sm[i]<sm[i-1] else .04;sm[i]=sm[i-1]+(gdb[i]-sm[i-1])*c
g=np.interp(np.arange(N),np.arange(len(sm))*hop,10**(sm/20)).astype(np.float32)
fin=np.minimum(1,np.arange(N)/(.4*SR));fout=np.clip((N-np.arange(N))/(.8*SR),0,1)
bed=bed*(g*fin*fout)[:,None]
mix=bed+vo[:,None]+sfx[:,None]*np.array([[1,1]],np.float32)
sf.write(B+'mix/mix_pre.wav',mix,SR,subtype='FLOAT')
import re
def meas(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
I0,_=meas(B+'mix/mix_pre.wav');g=-14-I0
for it in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix/mix_pre.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled','-ar','48000','-c:a','pcm_s16le',B+'mix/master.wav'],check=True)
    I1,P1=meas(B+'mix/master.wav')
    if abs(I1+14)<0.15:break
    g+=-14-I1
j={'input_i':I0,'master_I':I1,'master_peak':P1}
json.dump([(round(t,3),f.replace('/workspace/',''),g) for t,f,g,_,_ in EV],open(B+'mix/sfx_events.json','w'),indent=0)
print('events',len(EV),'pre I',j['input_i'],'N',N/SR)
