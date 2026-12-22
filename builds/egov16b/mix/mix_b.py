import json,subprocess,math,numpy as np,soundfile as sf
R='/workspace/scipop/egovirus/';B=R+'b/';S='/workspace/explainer-video-releases/audio/sfx/';E=R+'sfx/'
SR=48000;LEAD=0.12;VO_DUR=75.583;TOT=1904/25  # 76.16
def load(f,dur=None,ch=1):
    cmd=['ffmpeg','-v','error','-i',f]+(['-t',str(dur)] if dur else [])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-']
    a=np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32)
    return a.reshape(-1,ch)
EV=[]
def e(t,f,g=-16,dur=None,fo=.08):EV.append((t,f,g,dur,fo))
def eo(x):x=min(1,max(0,x));return 1-(1-x)**3
def eio(x):x=min(1,max(0,x));return 3*x*x-2*x**3
def counter(t0,t1,n=12,g=-21):
    # ticks when eased progress crosses k/n
    ts=np.linspace(t0,t1,2000);p=[eo((t-t0)/(t1-t0)) for t in ts];last=t0-1
    for k in range(1,n):
        t=ts[np.searchsorted(p,k/n)]
        if t-last>=.05:e(t,E+f'picker_tick_{1+k%3}.wav',g);last=t
    e(t1,S+'warm/counter_land_latch.wav',-15,.6)
PK=[E+f'picker_tick_{k}.wav' for k in (1,2,3)]
# S1
e(0.02,S+'whoosh/whoosh_soft.wav',-17,.9);e(.45,E+'tick-crisp_1.wav',-17)
counter(1.72,2.75)
for k in range(4):e(3.0+k*.15,S+'ui/pop1.wav',-24)
e(3.78,E+'whoosh-short_1.wav',-17)
# S2
e(3.98,S+'impact/stamp1.wav',-9,.8);e(4.85,S+'whoosh/swipe_flick.wav',-17);e(5.93,S+'whoosh/whoosh_soft.wav',-17,.9)
e(6.40,S+'impact/glitch_hit.wav',-12);e(6.42,E+'hit_1.wav',-16)
# S3
e(7.33,S+'whoosh/swipe_paper.wav',-12);e(8.18,S+'impact/stamp1.wav',-11,.8)
counter(9.2,10.9);e(11.6,S+'ui/shimmer_0.mp3',-19)
# S4
e(12.58,S+'whoosh/whoosh_soft.wav',-16,.9)
for k in range(5):e(12.8+k*.2,S+'ui/click1.wav',-23)
e(13.9,E+'tick-crisp_2.wav',-16);e(13.92,E+'hit_2.wav',-14)
for k in range(8):e(15.0+k*.14,S+'ui/pro_typing_key_soft.wav',-18)
e(16.13,S+'impact/stamp1.wav',-9,.8);e(17.2,E+'whoosh-long_1.wav',-15,1.2);e(17.27,E+'snap_1.wav',-13)
# S5
e(18.73,S+'whoosh/whoosh_soft.wav',-16,.9)
for k in range(4):e(19.45+k*.12,S+'ui/pop1.wav',-20)
e(20.0,E+'snap_2.wav',-13);e(21.08,E+'whoosh-short_2.wav',-17)
for k in range(5):e(21.12+k*.1,S+'ui/click1.wav',-24)
e(22.2,E+'hit_1.wav',-14);e(23.38,S+'ui/particles_0.mp3',-18);counter(24.4,25.5)
# S6
e(26.25,S+'whoosh/whoosh_cinematic.wav',-15,1.8,.4);e(27.15,S+'impact/impact_0.mp3',-12)
counter(28.15,29.6);e(30.5,S+'warm/reveal_slide_thud_1.wav',-13,.8);e(31.3,S+'warm/reveal_slide_thud_2.wav',-15,.8);e(32.0,S+'impact/stamp1.wav',-9,.8)
# S7
e(32.88,S+'whoosh/whoosh_soft.wav',-17,.9);e(33.0,S+'eif10/tape_ratchet.wav',-19,1.0,.3)
e(34.0,E+'tick-crisp_3.wav',-16);e(34.6,E+'hit_2.wav',-15);e(35.63,S+'foley/n20_phone_shutter.mp3',-13,.7)
last=0
ts=np.linspace(36.95,38.05,3000);v=[1900+99*eio((t-36.95)/1.1) for t in ts]
for k in range(1,len(ts)):
    if int(v[k])!=int(v[k-1]) and ts[k]-last>=.045:e(ts[k],PK[k%3],-17);last=ts[k]
counter(38.2,39.0,10)
# S8
e(39.6,S+'impact/heart.flac',-7,1.5,.3);e(40.45,S+'impact/heart.flac',-9,1.3,.3)
for k in range(9):e(39.68+k*.055,S+'ui/pro_typing_key_soft.wav',-17)
e(41.54,S+'impact/hit_thud.wav',-10);e(41.84,S+'impact/glitch_hit.wav',-9);e(41.86,S+'impact/boom.wav',-13,1.0,.4)
# S9
e(43.05,E+'whoosh-short_3.wav',-17);e(43.15,E+'tick-crisp_1.wav',-15)
for k in range(6):e(44.2+k*.09,S+'ui/click1.wav',-24)
e(44.95,S+'ui/photon.wav',-19,1.0,.3);e(45.78,S+'impact/stamp1.wav',-9,.8);e(46.55,E+'whoosh-short_1.wav',-15);e(47.0,S+'ui/sub_click.wav',-13)
# S10
e(49.0,S+'whoosh/whoosh_soft.wav',-18,.9);e(50.33,S+'ui/photon.wav',-17,1.0,.3);e(51.5,S+'ui/pop1.wav',-16);e(52.05,S+'ui/shimmer_0.mp3',-19)
# S11
for t in (53.28,55.53,58.68,60.08):e(t,S+'impact/n02b_sticker_slap.mp3',-14,.6)
e(55.9,S+'whoosh/swipe_flick.wav',-19);e(56.68,S+'eif10/tape_ratchet.wav',-16,1.2,.3);e(58.1,E+'hit_1.wav',-15)
e(60.4,S+'whoosh/swipe_flick.wav',-19);e(61.38,S+'whoosh/whoosh_cinematic.wav',-14,1.4,.4);e(62.3,E+'hit_2.wav',-14)
e(62.45,S+'whoosh/swipe_paper.wav',-17)
# S12
e(63.72,E+'whoosh-short_2.wav',-17);e(63.8,E+'tick-crisp_2.wav',-15);e(65.58,S+'whoosh/swipe_paper.wav',-15)
e(66.0,S+'warm/counter_land_latch.wav',-14,.6);e(67.58,S+'impact/stamp1.wav',-9,.8);e(68.58,E+'swipe_paper.wav',-9)
# S13
e(70.33,E+'whoosh-long_2.wav',-15,1.2);e(70.45,S+'foley/electric_airflow.wav',-22,1.8,.5)
for k in range(8):e(70.6+k*.22,S+'ui/pop1.wav',-26)
e(72.28,S+'impact/hit_thud.wav',-15);e(73.48,E+'tick-crisp_3.wav',-15);e(74.12,S+'impact/impact_1.mp3',-13,2.0,.8);e(74.1,E+'swell_1.wav',-18)
# ---------- build ----------
N=int(round(TOT*SR));vo=np.zeros(N,np.float32)
v,sr=sf.read(B+'vo/vo_b.wav',dtype='float32');assert sr==SR
o=int(LEAD*SR);vo[o:o+len(v)]=v[:N-o]
sfx=np.zeros(N,np.float32);cache={}
for t,f,g,dur,fo in EV:
    k=(f,dur)
    if k not in cache:cache[k]=load(f,dur)[:,0]
    a=cache[k].copy()
    if dur:n=int(fo*SR);a[-n:]*=np.linspace(1,0,n)
    s=int((t+LEAD)*SR);a=a*10**(g/20);a=a[:max(0,N-s)];sfx[s:s+len(a)]+=a
bed=load(R+'audio_bed.mp3',TOT+1,2)[:N]
if len(bed)<N:bed=np.pad(bed,((0,N-len(bed)),(0,0)))
# voice envelope with 0.6 s hold -> bed -19 dB under voice, -13 dB in longer gaps
hop=480;rms=np.sqrt(np.convolve(vo**2,np.ones(hop)/hop,'same')[::hop]);act=rms>0.01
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
r=subprocess.run(['ffmpeg','-i',B+'mix/mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
af=f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.89"
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'mix/mix_pre.wav','-af',af,'-ar','48000','-c:a','pcm_s16le',B+'mix/master.wav'],check=True)
json.dump([(round(t,3),f.split('/')[-1],g) for t,f,g,_,_ in EV],open(B+'mix/sfx_events.json','w'),indent=0)
print('events',len(EV),'pre I',j['input_i'],'N',N/SR)
