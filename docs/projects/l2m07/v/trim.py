# l2m07 storyteller pacing: each pause (merged silence run, keyed by its start in raw.wav) set by the script's punctuation.
# Final pause lengths after tempo T: C comma, M dash/colon, E ellipsis, P period, PAR paragraph, BIG chapter beat.
import numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('raw.wav'); x=x.astype(np.float32)/32768
T=1.12; C=0.16; M=0.25; E=0.40; P=0.42; PAR=0.62; BIG=0.80; END=55.3
CLS={2.79:P,4.05:M,5.15:PAR,7.19:P,8.62:C,9.25:PAR,11.52:M,12.61:P,13.66:C,15.05:E,17.57:PAR,21.2:P,23.52:PAR,26.15:M,28.16:C,
     29.27:M,30.12:BIG,31.49:P,32.3:P,34.48:C,35.45:P,36.89:M,38.28:PAR,40.13:P,42.43:PAR,43.75:E,45.16:P,46.33:BIG,47.35:M,48.86:P,50.47:BIG,52.85:P}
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
segs=[];pos=0.0;used=set()
for a,b in runs:
    key=min(CLS,key=lambda k:abs(k-a)); L=min(b,END)-a
    if abs(key-a)<0.03: tgt=CLS[key]*T; used.add(key)
    elif L>=0.12: tgt=max(0.08,0.3*L)
    else: continue
    keep=min(L,tgt)/2
    segs.append(x[int(pos*sr):int((a+keep)*sr)])
    if tgt>L: segs.append(np.zeros(int((tgt-L)*sr),np.float32))
    pos=min(b,END)-keep
segs.append(x[int(pos*sr):int(END*sr)])
assert used==set(CLS), set(CLS)-used
y=np.concatenate(segs); wavfile.write('story_pre.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16))
print('dur',len(y)/sr,'->',len(y)/sr/T)
