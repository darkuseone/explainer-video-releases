# l2m22 v2 voice finish: the take is kept as spoken (no tempo change, no pause is ever shortened).
# el_words.txt = word times from ElevenLabs (one line = one paragraph). Where the silence at a full stop is shorter than natural,
# the room tone of the same take is inserted in the quietest spot; then a light warm chain + constant gain to -16 LUFS -> story.wav, words.json
import json,subprocess,re,numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('raw.wav'); x=x.astype(np.float32)/32768
P=[[(float(t.split()[0]),float(t.split()[1]),t.split(' ',2)[2]) for t in l.strip().split('|')] for l in open('el_words.txt') if l.strip()]
W=[w for p in P for w in p]; last={sum(len(q) for q in P[:k+1])-1 for k in range(len(P))}
MIN={'para':0.55,'stop':0.40,'dash':0.24,'comma':0.14}
h=int(sr*0.005); e=np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)]); db=20*np.log10(e); floor=np.percentile(db,4)
rooms=[];i=0; thr=max(floor+7,-52)
while i<len(db):
    if db[i]<thr:
        j=i
        while j<len(db) and db[j]<thr: j+=1
        rooms.append((i,j)); i=j
    else: i+=1
L=24; q=min((float(np.mean(db[i:i+L])+db[i:i+L].std()),i) for i in range(20,len(db)-L-60)); tone=x[q[1]*h:(q[1]+L)*h]   # the cleanest 0.12 s of the take
print('room tone at',round(q[1]*h/sr,2),'s, level',round(q[0],1),'dB')
def fill(n):
    if len(tone)<int(0.05*sr): return np.zeros(n,np.float32)
    f=np.concatenate([tone,tone[::-1]]); return np.tile(f,n//len(f)+1)[:n]
ins=[]
for k,(a,b,w) in enumerate(W[:-1]):
    kind='para' if k in last else 'stop' if w[-1] in '.?!…' else 'dash' if w[-1] in '—:' else 'comma' if w[-1]==',' else None
    if not kind: continue
    n0=W[k+1][0]; lo,hi=int((b-0.22)*sr/h),int((n0+0.10)*sr/h); c=[(max(r[0],lo),min(r[1],hi)) for r in rooms if r[1]>lo and r[0]<hi]; c=[r for r in c if r[1]>r[0]]
    if c: r=max(c,key=lambda r:r[1]-r[0]); have=(r[1]-r[0])*h/sr; at=(r[0]+r[1])/2*h/sr
    else: q=int(np.argmin(db[lo:hi]))+lo; have=0.0; at=q*h/sr
    add=max(0.0,MIN[kind]-have)
    if kind in ('comma','dash') and have<0.03: add=0.0          # spoken without a break: do not cut into the word
    if add>0.02: ins.append((at,add))
    print(f'{w:14s} {kind:5s} have {have:.2f} add {add if add>0.02 else 0:.2f}')
seg=[];p=0;f=int(0.006*sr)
for at,add in ins:
    i=int(at*sr); a=x[p:i].copy(); z=fill(int(add*sr)).copy()
    if len(a)>f: a[-f:]*=np.linspace(1,0,f); 
    z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); seg+=[a,z]; p=i
seg.append(x[p:]); y=np.concatenate(seg); wavfile.write('story_pre.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16))
m=lambda t:t+sum(d for at,d in ins if at<=t+1e-6)
json.dump([[round(m(a),3),round(m(b-0.01),3),w,1.0] for a,b,w in W],open('words.json','w'),ensure_ascii=False)
CH='bass=g=1.8:f=150,treble=g=-1:f=7000,deesser,acompressor=ratio=1.5:attack=25:release=220'
o=subprocess.run(['ffmpeg','-hide_banner','-i','story_pre.wav','-af',CH+',ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i','story_pre.wav','-af',f'{CH},volume={-16-I}dB,alimiter=limit=0.84:level=0','-ar','48000','-ac','1','story.wav'],check=True)
print('raw',round(len(x)/sr,2),'story',round(len(y)/sr,2),'words',len(W),'gain',round(-16-I,1))
