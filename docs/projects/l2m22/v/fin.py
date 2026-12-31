# l2m22 voice finish (copy of l2m21): trim.py -> rubberband x T + warm chain + loudnorm -> story.wav; ASR of story.wav -> words_chk.json
# (tokens from words.json; times from the ASR of the final file where the words match, mapped times elsewhere)
import json,os,subprocess,sys,difflib,re
T=os.environ.get('T','1.15')
subprocess.run(['python3','trim.py'],check=True,env=dict(os.environ,T=T))
subprocess.run(['ffmpeg','-v','error','-y','-i','story_pre.wav','-af',f'rubberband=tempo={T}:pitchq=quality:formant=preserved,bass=g=1.8:f=150,treble=g=-1:f=7000,deesser,acompressor=ratio=1.8:attack=25:release=200,alimiter=limit=0.95,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000','-ac','1','story.wav'],check=True)
subprocess.run(['python3',sys.argv[1],'story.wav','words_chk_asr.json'],check=True)
W=json.load(open('words.json')); A=json.load(open('words_chk_asr.json'))
n=lambda s:re.sub(r'[^0-9a-zа-я]','',s.lower().replace('ё','е'))
sm=difflib.SequenceMatcher(None,[n(w[2]) for w in W],[n(a[2]) for a in A],autojunk=False)
out=[list(w) for w in W]; hit=0
for i,j,k in sm.get_matching_blocks():
    for q in range(k): out[i+q][0],out[i+q][1]=A[j+q][0],A[j+q][1]; hit+=1
json.dump(out,open('words_chk.json','w'),ensure_ascii=False)
d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','story.wav'],capture_output=True,text=True).stdout)
print('story',round(d,2),'s; matched',hit,'of',len(W)); print(' '.join(a[2] for a in A))
