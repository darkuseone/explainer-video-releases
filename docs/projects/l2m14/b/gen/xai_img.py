import os,sys,json,base64,urllib.request,concurrent.futures as cf
KEY=os.environ['XAI_API_KEY']
def gen(name,prompt,model=os.environ.get('XAI_IMG_MODEL','grok-imagine-image'),ar='9:16'):
    body={'model':model,'prompt':prompt,'n':1,'response_format':'b64_json','aspect_ratio':ar}
    req=urllib.request.Request('https://api.x.ai/v1/images/generations',data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+KEY,'Content-Type':'application/json'})
    try:
        r=json.load(urllib.request.urlopen(req,timeout=180))
    except urllib.error.HTTPError as e:
        return name,'HTTP %d %s'%(e.code,e.read()[:400])
    d=r['data'][0]
    open(name+'.jpg','wb').write(base64.b64decode(d['b64_json']))
    return name,'ok '+str({k:v for k,v in r.items() if k!='data'})[:200]
P=json.load(open(sys.argv[1]))
only=sys.argv[2:] 
with cf.ThreadPoolExecutor(8) as ex:
    for n,s in ex.map(lambda kv: gen(*kv), [(k,v) for k,v in P.items() if not only or k in only]): print(n,s)
