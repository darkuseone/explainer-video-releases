# image edit via xAI (same desk, other states): python3 xai_edit.py edits.json [names]; key from env only
import os,sys,json,base64,urllib.request,concurrent.futures as cf
KEY=os.environ['XAI_API_KEY']
def gen(name,o):
    src=base64.b64encode(open(o['src']+'.jpg','rb').read()).decode()
    body={'model':'grok-imagine-image-2.0','prompt':o['prompt'],'n':1,'response_format':'b64_json','aspect_ratio':'9:16','resolution':o.get('res','2k'),
          'image':{'url':'data:image/jpeg;base64,'+src,'type':'image_url'}}
    req=urllib.request.Request('https://api.x.ai/v1/images/edits',data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+KEY,'Content-Type':'application/json'})
    try: r=json.load(urllib.request.urlopen(req,timeout=100))
    except urllib.error.HTTPError as e: return name,'HTTP %d %s'%(e.code,e.read()[:300])
    open(name+'.jpg','wb').write(base64.b64decode(r['data'][0]['b64_json'])); return name,'ok '+str(r.get('usage'))
P=json.load(open(sys.argv[1])); only=sys.argv[2:]
with cf.ThreadPoolExecutor(4) as ex:
    for n,s in ex.map(lambda kv: gen(*kv),[(k,v) for k,v in P.items() if not only or k in only]): print(n,s)
