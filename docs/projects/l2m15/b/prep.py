# l2m15 (copy of l2m14/b/prep.py): cut shots from Markus's iPhone screen recording (src/sdr.mp4 = HDR->SDR tonemapped 25 fps mezzanine of src/screen.mp4)
# into 25 fps jpg sequences b/shots/<name>/f%04d.jpg at 2000x920 (enough for in-phone zooms up to ~1.9x).
# Avoided ranges: 9-13 s battle pass, 36-45 s (obscene player nickname), 260+ s iOS home screen.
import sys, os, subprocess, json
B=os.path.dirname(os.path.abspath(__file__))+'/'; SRC=B+'../../l2m14/src/sdr.mp4'
CUTS={'r_temple':(5.0,4.0),'r_menu':(86.0,10.0),'r_ctrl':(105.0,27.0),'r_hud':(132.0,15.5),'r_classic':(147.0,7.0),
      'r_lay':(154.0,38.0),'r_snow':(192.0,7.5),'r_map':(199.0,31.0),'r_radio':(239.0,15.0),'r_square':(46.0,14.0),'r_crowd':(76.0,10.0)}
meta={}
for n,(t0,d) in CUTS.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    o=B+'shots/'+n; os.makedirs(o,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-i',SRC,'-t',str(d),'-vf','scale=2000:920:flags=lanczos','-q:v','3',o+'/f%04d.jpg'],check=True)
    meta[n]=len([x for x in os.listdir(o) if x.endswith('.jpg')]); print(n,meta[n])
m=json.load(open(B+'shots/meta.json')) if os.path.exists(B+'shots/meta.json') else {}
m.update(meta); json.dump(m,open(B+'shots/meta.json','w'))
