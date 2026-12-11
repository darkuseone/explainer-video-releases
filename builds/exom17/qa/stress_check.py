import json,re,sys,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
V='аеёиоуыэюяАЕЁИОУЫЭЮЯ'
RISK=['Орио','тума','инфракра','Уэ','сгу','кандида','шампа','седьмо','Земли','зая','луны','лу́ны','пода','проседа','облета','симметри','неро','комка','слегка','Чужи','разгляде','прожекто','молода','горя','астроно','совпаде']
tag=sys.argv[1] if len(sys.argv)>1 else 't1'
m=WhisperModel('medium',device='cpu',compute_type='int8')
idx=[int(x) for x in sys.argv[2:]] or range(1,11)
for i in idx:
    base=f'tts/L{i:02d}_{tag}'
    y,sr=sf.read(base+'.wav'); 
    seg,_=m.transcribe(y.astype(np.float32) if sr==16000 else librosa.resample(y.astype(np.float32),orig_sr=sr,target_sr=16000),language='ru',beam_size=5,condition_on_previous_text=False)
    txt=' '.join(s.text.strip() for s in seg)
    print(f'L{i:02d} ASR: {txt}')
    al=json.load(open(base+'.mp3.json'))
    a=al['alignment'];ch=a['characters'];st=a['character_start_times_seconds'];en=a['character_end_times_seconds']
    text=''.join(ch)
    f0,vf,_=librosa.pyin(y,fmin=70,fmax=300,sr=sr,frame_length=2048,hop_length=240)
    rms=librosa.feature.rms(y=y,frame_length=1024,hop_length=240)[0]
    def stat(t0,t1):
        a0,a1=int(t0*sr/240),max(int(t0*sr/240)+1,int(t1*sr/240))
        ff=f0[a0:a1];ff=ff[~np.isnan(ff)]
        return (t1-t0)*1000,(np.median(ff) if len(ff) else 0),20*np.log10(rms[a0:a1].mean()+1e-9)
    for mm in re.finditer(r'[А-Яа-яЁё\u0301-]+',text):
        w=mm.group(0)
        if '\u0301' not in w and 'ё' not in w.lower(): continue
        if not any(r.replace('\u0301','') in w.replace('\u0301','') for r in RISK): continue
        rows=[]
        for k in range(mm.start(),mm.end()):
            if ch[k] in V:
                stressed = k+1<len(ch) and ch[k+1]=='\u0301' or ch[k] in 'ёЁ'
                d,f,r=stat(st[k],en[k]+ (en[k+1]-en[k] if stressed and k+1<len(ch) else 0))
                rows.append((ch[k]+('*' if stressed else ''),d,f,r))
        if len(rows)<2: continue
        tgt=[r for r in rows if '*' in r[0]]
        oth=[r for r in rows if '*' not in r[0]]
        sc=0
        if tgt:
            t=tgt[0]; sc=(t[1]>=max(o[1] for o in oth))+(t[2]>=max(o[2] for o in oth))+(t[3]>=max(o[3] for o in oth)-1)
        print('   ',w.replace('\u0301',"'"),' '.join(f'{r[0]}:{r[1]:.0f}ms/{r[2]:.0f}Hz/{r[3]:.0f}dB' for r in rows),'score',sc,'/3')
