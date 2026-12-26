# l2m13 pacing (copy of l2m12 trim.py, pauses by word index) (reference ~3 w/s): silence runs between words get a pause by the punctuation of the word before them.
# Final pause lengths after tempo T. Word times are mapped to the new timeline -> words.json.
import json, numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('raw.wav'); x=x.astype(np.float32)/32768
# v2 repair: the take swallows the ending of «пла́тной» (‑ной ~20 dB below «плат»), lift it so it is heard after the tempo change
for t0_,t1_,g_ in ((49.935,50.105,9.0),):
    i0,i1=int(t0_*sr),int(t1_*sr); r_=int(0.015*sr); env=np.ones(i1-i0,np.float32)*10**(g_/20)
    env[:r_]=np.linspace(1,env[r_],r_); env[-r_:]=np.linspace(env[-r_-1],1,r_); x[i0:i1]*=env
T=float(__import__('os').environ.get('T','1.22')); C=0.08; M=0.13; P=0.22; PAR=0.30; BIG=0.38; END=__import__('json').load(open('words_raw.json'))[-1][1]+0.35
W=[w for w in json.load(open('words_raw.json')) if w[1]<=END]
# pause after word index (final length before tempo): PAR between paragraphs, P sentence, M short beat
IDX={0:C,2:P,6:C,12:PAR,17:M,25:PAR,26:M,30:M,35:C,40:PAR,41:M,48:P,49:C,52:C,53:M,56:PAR,62:PAR,73:PAR,77:P,79:M,84:C,87:PAR,
     89:M,91:P,95:PAR,100:M,107:P,108:M,111:PAR,120:PAR,122:M}   # v2 (2026-12-13): no hook, story starts with «Корея»
def cls(i):
    if i in IDX: return IDX[i]
    t=W[i][2]
    if t[-1] in '.?!': return P
    if t[-1] in ',:;': return C
    return None
h=int(sr*0.01); nf=len(x)//h; db=20*np.log10(np.sqrt(np.mean(x[:nf*h].reshape(nf,h)**2,1)+1e-12))
sil=db<-42; runs=[];i=0
while i<nf:
    if sil[i]:
        j=i
        while j<nf and sil[j]: j+=1
        runs.append((i*.01,j*.01)); i=j
    else: i+=1
mr=[]
for a,b in runs:
    if mr and a-mr[-1][1]<0.07: mr[-1]=(mr[-1][0],b)
    else: mr.append((a,b))
runs=[r for r in mr if 0.05<r[0]<END]
best={}
for a,b in runs:
    prev=[k for k in range(len(W)) if W[k][0]<a-0.02]
    if prev:
        k=prev[-1]
        if k not in best or (b-a)>(best[k][1]-best[k][0]): best[k]=(a,b)
BEST=set(best.values())
segs=[];pos=0.0;cur=0.0;MAP=[]   # MAP: (raw_a, raw_b, new_a)
for a,b in runs:
    L=min(b,END)-a
    # word index whose end is the nearest before the run centre
    prev=[k for k in range(len(W)) if W[k][0]<a-0.02]; idx=prev[-1] if prev else None
    tgt=None
    if idx is not None and (a,b) in BEST and idx+1<len(W) and W[idx+1][0]>=a-0.1:
        v=cls(idx)
        if v is not None: tgt=v*T
    if tgt is None:
        if L>=0.3: tgt=max(0.10,0.3*L)
        else: continue
    keep=min(L,tgt)/2
    seg=x[int(pos*sr):int((a+keep)*sr)]; MAP.append((pos,a+keep,cur)); cur+=len(seg)/sr; segs.append(seg)
    if tgt>L: z=np.zeros(int((tgt-L)*sr),np.float32); segs.append(z); cur+=len(z)/sr
    pos=min(b,END)-keep
seg=x[int(pos*sr):int(END*sr)]; MAP.append((pos,END,cur)); segs.append(seg)
y=np.concatenate(segs); wavfile.write('story_pre.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16))
def m(t):
    for ra,rb,na in MAP:
        if t<=rb+1e-6: return (na+max(0,t-ra))/T
    return (MAP[-1][2]+t-MAP[-1][0])/T
NW=[[round(m(a),3),round(m(b),3),w,p] for a,b,w,p in W]
json.dump(NW,open('words.json','w'),ensure_ascii=False)
print('dur',round(len(y)/sr,2),'->',round(len(y)/sr/T,2),'words',len(NW),'w/s',round(len(NW)/(len(y)/sr/T),2))
