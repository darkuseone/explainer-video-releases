# l2m09 pacing (reference ~3 w/s): silence runs between words get a pause by the punctuation of the word before them.
# Final pause lengths after tempo T. Word times are mapped to the new timeline -> words.json.
import json, numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('raw.wav'); x=x.astype(np.float32)/32768
T=1.27; C=0.08; M=0.13; P=0.22; PAR=0.30; BIG=0.38; END=76.95
W=[w for w in json.load(open('words_raw.json')) if w[1]<=END]
PARW={'звал':BIG,'празднует':PAR,'дроп':PAR,'рядом':PAR,'ожерелье':PAR,'пропал':PAR,'счет':PAR,'запора':PAR,'сам':PAR,'дропа':PAR,'одены':PAR}
OVR={'2005':P,'виноват':P,'сказал':M,'найду':P,'ник':M,'невидимости':M,'мной':M,'антарас':M,'ip':M,'прецедентом':M,'руками':M}
def cls(i):
    t=W[i][2]; k=t.strip('.,?!:;«»"—- ').lower()
    if k in PARW: return PARW[k]
    if k in OVR: return OVR[k]
    if t.endswith('-2.') or (k=='деньгами' and i<120): return PAR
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
