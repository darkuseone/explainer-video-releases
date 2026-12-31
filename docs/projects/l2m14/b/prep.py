# l2m14/l2m15: cut shots from Markus's iPhone screen recording (src/sdr.mp4 = HDR->SDR tonemapped 25 fps mezzanine of src/screen.mp4)
# into 25 fps jpg sequences b/shots/<name>/f%04d.jpg at 2000x920 (enough for in-phone zooms up to ~1.9x).
# Avoided ranges: 9-13 s battle pass, 36-45 s (obscene player nickname), 260+ s iOS home screen.
import sys, os, subprocess, json
B=os.path.dirname(os.path.abspath(__file__))+'/'; SRC=B+'../src/sdr.mp4'
CUTS={'rec_crowd':(76.0,10.0),'rec_classic':(147.0,7.0),'rec_strips':(161.5,3.0),'rec_ring':(171.4,2.4),'rec_arc':(188.0,3.2),'rec_snow':(192.0,7.0),'rec_load':(1.0,4.2)}
meta={}
for n,(t0,d) in CUTS.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    o=B+'shots/'+n; os.makedirs(o,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-i',SRC,'-t',str(d),'-vf','scale=2000:920:flags=lanczos','-q:v','3',o+'/f%04d.jpg'],check=True)
    meta[n]=len([x for x in os.listdir(o) if x.endswith('.jpg')]); print(n,meta[n])
m=json.load(open(B+'shots/meta.json')) if os.path.exists(B+'shots/meta.json') else {}
m.update(meta); json.dump(m,open(B+'shots/meta.json','w'))
