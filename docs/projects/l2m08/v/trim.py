# l2m08 storyteller pacing: each pause (merged silence run, keyed by its start in raw.wav) set by the script's punctuation.
# Final pause lengths after tempo T: C comma, M dash/colon, E ellipsis, P period, PAR paragraph, BIG chapter beat.
import numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('raw.wav'); x=x.astype(np.float32)/32768
T=1.12; C=0.16; M=0.25; E=0.40; P=0.42; PAR=0.62; BIG=0.80; END=80.35
CLS={1.68:P,3.92:P,6.83:M,8.56:PAR,9.56:M,11.80:P,12.90:C,13.64:P,16.06:M,18.87:PAR,21.04:P,24.13:M,27.22:P,29.02:M,30.55:PAR,
     33.55:P,35.15:P,38.47:M,39.24:PAR,41.43:P,44.86:P,46.37:PAR,48.91:P,51.76:M,54.09:P,55.27:M,56.98:PAR,58.35:M,60.37:P,61.80:C,
     62.91:P,65.15:PAR,66.99:M,67.76:P,68.75:C,70.73:P,73.35:PAR,76.59:P,78.21:P}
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
    elif L>=0.3: tgt=max(0.12,0.4*L)
    else: continue
    keep=min(L,tgt)/2
    segs.append(x[int(pos*sr):int((a+keep)*sr)])
    if tgt>L: segs.append(np.zeros(int((tgt-L)*sr),np.float32))
    pos=min(b,END)-keep
segs.append(x[int(pos*sr):int(END*sr)])
assert used==set(CLS), set(CLS)-used
y=np.concatenate(segs); wavfile.write('story_pre.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16))
print('dur',len(y)/sr,'->',len(y)/sr/T)
