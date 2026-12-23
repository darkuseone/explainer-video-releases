# l2m23 voice finish. words_raw.json = word times of the raw take (ASR, tokens corrected to the approved text).
# Every pause after a mark gets a target length AFTER the tempo change; speech itself is never cut (cuts only inside silence).
# then rubberband xT + warm chain + loudnorm -> story.wav, words.json
import json,os,subprocess,numpy as np
from scipy.io import wavfile
T=float(os.environ.get('T','1.22'))
sr,x=wavfile.read('raw.wav'); x=x.astype(np.float32)/32768; W=json.load(open('words_raw.json'))
h=int(sr*.005); db=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+h]**2))+1e-6) for i in range(0,len(x)-h,h)])
TGT={'para':0.34,'stop':0.25,'dots':0.40,'dash':0.15,'comma':0.10}
def cls(k):
    m=W[k][3]; return m
R=[]                                   # silent run for every marked word: (a,b,target)
for k in range(len(W)-1):
    if not W[k][3]: continue
    a=int(max(W[k][0]+0.08,W[k][1]-0.30)/.005); b=int((W[k+1][0]+0.12)/.005); best=(0,0); i=a; lim=int((W[k+1][1]-0.05)/.005)
    while i<b:
        if db[i]<-40:
            j=i
            while j<b+20 and db[j]<-40: j+=1
            if j-i>best[1]-best[0]: best=(i,j)
            i=j
        else: i+=1
    R.append((k,best[0]*.005,best[1]*.005,TGT[W[k][3]]))
L=24; q=min((float(np.mean(db[i:i+L])+db[i:i+L].std()),i) for i in range(20,len(db)-L-40)); tone=x[q[1]*h:(q[1]+L)*h]
def fill(n):
    r=np.tile(np.concatenate([tone,tone[::-1]]),n//(2*len(tone))+2)[:n]; return r
END=min(W[-1][1]+0.30,len(x)/sr); segs=[];MAP=[];pos=0.0;cur=0.0
for k,a,b,tg in R:
    n=b-a; want=tg*T
    if a<pos+0.05: print('skip',W[k][2],a,b,pos); continue
    if n<0.03:                          # spoken without a break: leave it, report it
        print('no break after',W[k][2],round(n,3)); continue
    if n>=want: ka=want*0.55; kb=want-ka; add=0
    else: ka=n*0.6; kb=n-ka; add=want-n
    s=x[int(pos*sr):int((a+ka)*sr)]; MAP.append((pos,a+ka,cur)); segs.append(s); cur+=len(s)/sr
    if add>0.01: z=fill(int(add*sr)); segs.append(z); cur+=len(z)/sr
    pos=b-kb
s=x[int(pos*sr):int(END*sr)]; MAP.append((pos,END,cur)); segs.append(s)
f=int(.004*sr); y=segs[0]
for s in segs[1:]:
    r=np.linspace(0,1,f); m=y[-f:]*(1-r)+s[:f]*r; y=np.concatenate([y[:-f],m,s[f:]])
wavfile.write('story_pre.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16))
loss=[0.004*i for i in range(len(segs))]
def m(t):
    for i,(ra,rb,na) in enumerate(MAP):
        if t<=rb+1e-6: return max(0,(na+max(0,t-ra)-0.004*i*1.5)/T)
json.dump([[round(m(a),3),round(m(b),3),s,p] for a,b,s,p in W],open('words.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-i','story_pre.wav','-af',f'rubberband=tempo={T}:pitchq=quality:formant=preserved,bass=g=1.8:f=150,treble=g=-1:f=7000,deesser,acompressor=ratio=1.8:attack=25:release=200,alimiter=limit=0.95,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000','-ac','1','story.wav'],check=True)
d=len(y)/sr/T; print('story',round(d,2),'s',round(len(W)/d*60),'wpm')
