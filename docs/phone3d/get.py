import json,os,subprocess,sys
R='assets/'   # CC0 models and light from polyhaven.com, run inside a scratch folder
def j(u): return json.loads(subprocess.run(['curl','-s','-m','30','-A','asset-fetch',u],capture_output=True).stdout)
def dl(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): subprocess.run(['curl','-sf','-m','120','-A','asset-fetch','-o',p,u])
for m in ('wooden_table_02','book_encyclopedia_set_01','tea_set_01','desk_lamp_arm_01'):
    f=j('https://api.polyhaven.com/files/'+m)['gltf']['2k']['gltf']; b=R+m+'/'; dl(f['url'],b+m+'.gltf')
    for k,v in f['include'].items(): dl(v['url'],b+k)
for h in ('fireplace','cabin'): dl(j('https://api.polyhaven.com/files/'+h)['hdri']['2k']['hdr']['url'],R+h+'.hdr')
