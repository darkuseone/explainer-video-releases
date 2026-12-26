# Footage for l2m26 + l2m27 -> l2m26/b/shots (not in git). PC windows are cut from the finished videos l2m18/19/24/25
# (their 16:9 window is clean at y 470..1078); mobile = bank docs/footage/rec1218; end card = docs/footage/endcard_l2m22.mp4.
# usage: REL=<dir with l2m18.mp4 l2m19.mp4 l2m24.mp4 l2m25.mp4> python3 prep.py
import os,json,subprocess
B=os.path.dirname(os.path.abspath(__file__))+'/'; S=B+'shots/'; REL=os.environ['REL']+'/'; F=os.path.abspath(B+'../../../footage')+'/'
WIN='crop=1080:600:0:474'
PC={'dun':('l2m18',5.5,1.3),'hall':('l2m19',41.4,1.5),'party':('l2m19',13.2,1.5),'boss':('l2m18',15.0,1.5),'drag':('l2m18',16.9,1.0),'hero':('l2m18',11.4,2.2),
    'pvp':('l2m24',28.3,0.6),'boss2':('l2m24',45.0,1.0),'mobs':('l2m18',18.1,0.8),'mass':('l2m18',46.4,1.5),'field':('l2m25',12.0,0.5),'red':('l2m18',43.8,1.2)}
MB={'m_fight':('field_fight',4,14),'m_elf':('elf_village',6,16),'m_hills':('hills',2,18),'m_try':('shop_tryon',22,11),'m_inv':('inventory',2,12),'m_map':('world_map',6,10),'m_merch':('merchants',2,8)}
jobs=[(n,REL+v+'.mp4',t,d,WIN) for n,(v,t,d) in PC.items()]+[(n,F+'rec1218/'+v+'.mp4',t,d,'null') for n,(v,t,d) in MB.items()]+[('end',F+'endcard_l2m22.mp4',0,9,'null')]
ps=[]
for n,src,t,d,vf in jobs:
    os.makedirs(S+n,exist_ok=True); ps.append(subprocess.Popen(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-t',str(d),'-vf',vf,'-r','25','-q:v','2',S+n+'/f%04d.jpg'],stdin=subprocess.DEVNULL))
    if len(ps)==4: [p.wait() for p in ps]; ps=[]
[p.wait() for p in ps]
json.dump({n:len(os.listdir(S+n)) for n,*_ in jobs},open(S+'meta.json','w')); print(open(S+'meta.json').read())
