import os,sys,json,base64,urllib.request
K=os.environ['ELEVENLABS_API_KEY']
def tts(text,out):
    body=json.dumps({'text':text,'model_id':'eleven_v4','voice_settings':{'stability':0.65,'similarity_boost':0.75}}).encode()
    r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/7fU3YUxRrVGjNaZ5dzEH/with-timestamps?output_format=mp3_44100_192',data=body,headers={'xi-api-key':K,'Content-Type':'application/json'})
    j=json.load(urllib.request.urlopen(r,timeout=300))
    open(out,'wb').write(base64.b64decode(j['audio_base64']))
    json.dump({'text':text,'alignment':j.get('alignment')},open(out+'.json','w'),ensure_ascii=False)
if __name__=='__main__':
    L=open('vo/accented.txt').read().strip().split('\n')
    idx=[int(x) for x in sys.argv[1:]] or range(1,len(L)+1)
    tag=os.environ.get('TAG','t1')
    for i in idx:
        out=f'tts/L{i:02d}_{tag}.mp3'
        if os.path.exists(out): continue
        tts(L[i-1],out);print('ok',out,flush=True)
