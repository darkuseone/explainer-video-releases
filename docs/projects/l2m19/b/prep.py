# l2m19: cut shots from Markus's new iPhone recording (2622x1206 after rotation, HEVC 60 fps, SDR bt709)
# into 25 fps jpg sequences b/shots/<name>/f%04d.jpg at 2000x920. SRC = path to the recording (not in the repo).
# Avoided ranges: 0:50-1:02 (nickname), 2:53 (other player's name), donate store 14:13-15:28, winter pass price screens.
import sys, os, subprocess, json
B=os.path.dirname(os.path.abspath(__file__))+'/'; SRC=os.environ['SRC']
CUTS={'m_tryon':(763.2,3.6),'m_map':(1035.6,1.8)}   # shop try-on (Mithril Breastplate on the doll), world map panning to Antharas' Lair
meta={}
for n,(t0,d) in CUTS.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    o=B+'shots/'+n; os.makedirs(o,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-i',SRC,'-t',str(d),'-vf','fps=25,scale=2000:920:flags=lanczos','-q:v','3',o+'/f%04d.jpg'],check=True)
    meta[n]=len([x for x in os.listdir(o) if x.endswith('.jpg')]); print(n,meta[n],flush=True)
    m=json.load(open(B+'shots/meta.json')) if os.path.exists(B+'shots/meta.json') else {}
    m.update(meta); json.dump(m,open(B+'shots/meta.json','w'))
