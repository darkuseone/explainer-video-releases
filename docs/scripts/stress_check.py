# Objective check of Russian stress, pauses and sentence endings in a voice take.
# usage: python stress_check.py take.wav words.json script.txt <model_dir> [out.json]
#   words.json  [[start,end,word,prob],...] from ASR of the same wav (scripts of the project), any spelling
#   script.txt  the text sent to ElevenLabs (stress = U+0301 after the vowel; IPA inserts as /…/{слово́})
#   model_dir   facebook/wav2vec2-xlsr-53-espeak-cv-ft (config.json, vocab.json, pytorch_model.bin)
# Stress = the vowel that wins on duration + loudness + pitch, cross-checked by vowel reduction (unstressed «о» sounds as ɐ/ə/a).
# Punctuation = the pause after the word and the pitch movement over its last 0.35 s (a full stop must fall).
import sys,json,re,subprocess,difflib,warnings; warnings.filterwarnings('ignore')
import numpy as np, torch, parselmouth
from transformers import Wav2Vec2ForCTC, Wav2Vec2Config
wav,wj,sc,md=sys.argv[1:5]; out=sys.argv[5] if len(sys.argv)>5 else None
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
torch.set_num_threads(4)
m=Wav2Vec2ForCTC(Wav2Vec2Config.from_pretrained(md)); m.load_state_dict(torch.load(md+'/pytorch_model.bin',map_location='cpu',weights_only=True),strict=False); m.eval()
voc={v:k for k,v in json.load(open(md+'/vocab.json')).items()}; STEP=320/16000
x=torch.tensor((y-y.mean())/(y.std()+1e-7))[None]
with torch.no_grad(): ids=m(x).logits[0].argmax(-1).numpy()
ph=[];prev=0
for i,t in enumerate(ids):
    if t>3:
        if t==prev: ph[-1][2]=(i+1)*STEP
        else: ph.append([voc[int(t)],i*STEP,(i+1)*STEP])
    prev=t
VOW=set('aeiouyɪəɐɨʊɛɔæɑʉøœɵʌ'); RUV='аеёиоуыэюя'
snd=parselmouth.Sound(y.astype(np.float64),16000); I=snd.to_intensity(minimum_pitch=75); P=snd.to_pitch(0.01,65,350)
def f0(a,b): v=np.array([P.get_value_at_time(t) for t in np.arange(a,b,0.01)]); return v[~np.isnan(v)]
def loud(a,b): return float(np.nanmax([I.get_value(t) or np.nan for t in np.linspace(a,b,8)]+[0]))
norm=lambda s:re.sub(r'[^а-яa-z0-9]','',s.lower().replace('ё','е').replace('\u0301',''))
txt=re.sub(r'\[[^\]]*\]',' ',open(sc).read()); txt=re.sub(r'/[^/]+/\{([^}]+)\}',r'\1',txt)
T=[]
for tk in re.findall(r'[^\s]+',txt.replace('-','- ')):
    if not re.search('[а-яёa-z]',tk.lower()): 
        if T and tk in '—–…': T[-1][2]=tk
        continue
    T.append([tk,norm(tk),re.search(r'[.,:;!?…—]+$',tk).group() if re.search(r'[.,:;!?…—]+$',tk) else ''])
W=[]
for a,b,w,*_ in json.load(open(wj)):
    p=w.replace('-','- ').split(); p=[q for q in p if norm(q)]
    for k,q in enumerate(p): W.append((a+(b-a)*k/len(p),a+(b-a)*(k+1)/len(p),norm(q)))
al={'2':'два','lineage':'линеидж'}
sm=difflib.SequenceMatcher(None,[t[1] for t in T],[al.get(w[2],w[2]) for w in W],autojunk=False); M={}
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal' or (op=='replace' and i2-i1==j2-j1):
        for k in range(i2-i1): M[i1+k]=j1+k
rows=[];db=np.array([20*np.log10(np.sqrt(np.mean(y[i:i+160]**2))+1e-6) for i in range(0,len(y)-160,160)]); thr=max(np.percentile(db,5)+8,-50)
def pause_after(t):
    """longest quiet run within ±0.25 s of the end of the word"""
    i0,i1=int((t-0.15)*100),min(len(db),int((t+0.30)*100)); best=0;pos=t;i=max(0,i0)
    while i<i1:
        if db[i]<thr:
            j=i
            while j<len(db) and db[j]<thr: j+=1
            if j-i>best: best=j-i; pos=i/100
            i=j
        else: i+=1
    return best/100,pos
for i,(tk,n,pu) in enumerate(T):
    if i not in M: rows.append(dict(i=i,word=tk,miss=True)); print(f'{i:3d} {tk:16s} NOT HEARD'); continue
    a,b,h=W[M[i]]; vs=[k for k,ch in enumerate(re.sub('[^а-яё\u0301]','',tk.lower())) if ch in RUV]; cl=re.sub('[^а-яё\u0301]','',tk.lower())
    exp=next((k for k,v in enumerate(vs) if cl[v+1:v+2]=='\u0301' or cl[v]=='ё'),0 if len(vs)==1 else None)
    seg=[p for p in ph if a-0.05<=(p[1]+p[2])/2<b+0.02]; nu=[p for p in seg if any(c in VOW for c in p[0])]
    sc_=[]
    for k,p in enumerate(nu):
        nx=[q for q in ph if q[1]>p[1]]; e=min(nx[0][1] if nx else p[2],p[1]+0.2); v=f0(p[1],e); sc_.append((e-p[1],loud(p[1],e),float(np.median(v)) if len(v) else np.nan))
    got=None
    if len(nu)>1:
        A=np.array(sc_); A[:,2]=np.where(np.isnan(A[:,2]),np.nanmin(A[:,2]) if not np.isnan(A[:,2]).all() else 100,A[:,2]); z=lambda q:(q-q.mean())/(q.std()+1e-6); got=int(np.argmax(z(A[:,0])+z(A[:,1])+0.7*z(A[:,2])))
    elif nu: got=0
    pa,pos=pause_after(b); v=f0(max(a,pos-0.45),pos); mv=round(12*np.log2(np.median(v[-6:])/np.median(v[:8])),1) if pu and len(v)>14 else None
    fl=''
    if len(vs)>1: fl='ok' if len(nu)==len(vs) and got==exp else ('STRESS? ' if len(nu)==len(vs) else 'check')
    rows.append(dict(i=i,word=tk,heard=h,ph=' '.join(p[0] for p in seg),exp=exp,got=got,flag=fl,pause=pa if pu else None,move=mv,a=round(a,2),b=round(b,2)))
    print(f"{i:3d} {tk:16s} {a:6.2f} {' '.join(p[0] for p in seg):34s} exp {exp} got {got} {fl:8s} {('pause %.2f pitch %s st'%(pa,mv)) if pu else ''}")
if out: json.dump(rows,open(out,'w'),ensure_ascii=False)
