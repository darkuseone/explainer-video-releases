# l2m10 footage -> b/shots/<name>/f%04d.jpg (25 fps). Only the new clip is cut here; the rest is reused from
# l2m07/l2m08/l2m09 shots (r.py SHD). raid2: TikTok @l2_vex Interlude raid compilation, 16:9 band of a letterboxed
# 9:16 video (y 652..1268), the CapCut mark sits in the black top bar and is cropped away.
import subprocess,os,glob,json,sys
S='/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/l9/tt_'
GR="eq=contrast=1.06:saturation=1.0,unsharp=5:5:0.5"
LB=f"crop=1080:608:0:656,scale=1080:-2:flags=lanczos,{GR}"
SH={'raid2': (S+'7696410458697272598.mp4',0.0,62.0,LB)}
only=sys.argv[1:]; meta={}
for n,(f,a,d,vf) in SH.items():
    if only and n not in only: continue
    o=f'shots/{n}'; os.makedirs(o,exist_ok=True)
    for x in glob.glob(o+'/*.jpg'): os.remove(x)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f,'-t',str(d),'-vf','fps=25,'+vf,'-q:v','3',o+'/f%04d.jpg'],check=True,stdin=subprocess.DEVNULL)
    meta[n]=len(glob.glob(o+'/*.jpg')); print(n,meta[n])
mp='shots/meta.json'; old=json.load(open(mp)) if os.path.exists(mp) else {}
old.update(meta); json.dump(old,open(mp,'w'))
