import numpy as np,soundfile as sf,subprocess,json,sys
F=float(sys.argv[1]) if len(sys.argv)>1 else 1.20
GAP={1:0.28,2:0.38,3:0.34,4:0.34,5:0.48,6:0.36,7:0.34,8:0.40,9:0.50}  # gap after line i
sr=48000;out=[];timing=[];t=0.0
import os
for i in range(1,11):
    src=os.environ.get(f'L{i:02d}', f'tts/L{i:02d}_t1.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'atempo={F}','-ar','48000','-ac','1',f'tts/L{i:02d}_at.wav'],check=True)
    y,_=sf.read(f'tts/L{i:02d}_at.wav')
    e=np.convolve(np.abs(y),np.ones(240)/240,'same');thr=10**(-45/20)
    nz=np.where(e>thr)[0];a=max(0,nz[0]-int(0.03*sr));b=min(len(y),nz[-1]+int(0.12*sr))
    y=y[a:b]
    timing.append({'line':i,'t0':round(t,3),'t1':round(t+len(y)/sr,3),'trim':round(a/sr,4),'F':F})
    out.append(y);t+=len(y)/sr
    if i in GAP: out.append(np.zeros(int(GAP[i]*sr)));t+=GAP[i]
v=np.concatenate(out)
sf.write('vo/vo_raw.wav',v,sr)
# processing chain
subprocess.run(['ffmpeg','-v','error','-y','-i','vo/vo_raw.wav','-af','bass=g=1.8:f=150,treble=g=-1:f=7000,acompressor=ratio=1.8:attack=25:release=200:threshold=-20dB,loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','vo/vo.wav'],check=True)
json.dump(timing,open('vo/line_timing.json','w'),indent=1)
print('total',round(t,2));[print(x) for x in timing]
