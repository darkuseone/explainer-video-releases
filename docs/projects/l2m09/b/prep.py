# l2m09 footage -> b/shots/<name>/f%04d.jpg (25 fps).
# Raid footage: TikTok @l2_vex (Antharas / Valakas / Frintezza / Zaken epics, Interlude). The L2VEX.COM watermark sits in the
# top strip of every clip, so it is cropped away (no blur). HeyGen machinima: ../gen/vid_*.mp4. Avatar: ../gen/av.mp4.
import subprocess,os,glob,json,sys
S='/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/l9/tt_'
G=os.path.dirname(os.path.abspath(__file__))+'/../gen/'
GR="eq=contrast=1.06:saturation=1.0,unsharp=5:5:0.5"
HC=f"crop=1760:990:80:90,scale=1080:-2:flags=lanczos,{GR}"          # 16:9 PC clip, top 90 px (watermark) cut
HV=f"crop=1707:960:106:90,scale=1080:-2:flags=lanczos,{GR}"         # letterboxed 16:9 clip
VA=f"crop=883:1570:98:280,scale=1080:1920:flags=lanczos,{GR}"       # vertical Antharas clip, watermark row cut
VL=f"crop=1080:875:0:525,scale=1080:-2:flags=lanczos,{GR}"          # 'last epics' vertical: footage band only
HG="scale=1080:-2:flags=lanczos,unsharp=5:5:0.4"
SH={ # name: (src, start, dur, vf)
 'anth_v':  (S+'7702623641808162070.mp4',5.0,19.0,VA),
 'epic_h':  (S+'7715976143270104342.mp4',6.0,14.0,HC),
 'val_h':   (S+'7702992983582444822.mp4',3.0,13.0,HV),
 'val_drg': (S+'7702992983582444822.mp4',20.0,6.0,HV),
 'zak_h':   (S+'7711854279782354198.mp4',5.0,7.0,HC),
 'zak_h2':  (S+'7711854279782354198.mp4',30.0,7.0,HC),
 'pvp_h':   (S+'7698250976691604758.mp4',4.0,12.0,HC),
 'prison_h':(S+'7706992578134019350.mp4',5.0,10.0,HC),
 'last_v':  (S+'7699450423802940694.mp4',4.0,14.0,VL),
 'hg_dragon': (G+'vid_dragon.mp4',0,6.0,HG),
 'hg_thieves':(G+'vid_thieves.mp4',0,6.0,HG),
 'hg_chair':  (G+'vid_chair.mp4',0,6.0,HG),
 'hg_trace':  (G+'vid_trace.mp4',0,6.0,HG),
 'hg_court':  (G+'vid_court.mp4',0,6.0,HG),
 'av9':       (G+'av3_final.mp4',0,8.0,"scale=1080:-2:flags=lanczos"),
}
only=sys.argv[1:]; meta={}
for n,(f,a,d,vf) in SH.items():
    if only and n not in only: continue
    if not os.path.exists(f): print('skip',n); continue
    o=f'shots/{n}'; os.makedirs(o,exist_ok=True)
    for x in glob.glob(o+'/*.jpg'): os.remove(x)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f,'-t',str(d),'-vf','fps=25,'+vf,'-q:v','3',o+'/f%04d.jpg'],check=True,stdin=subprocess.DEVNULL)
    meta[n]=len(glob.glob(o+'/*.jpg')); print(n,meta[n])
mp='shots/meta.json'; old=json.load(open(mp)) if os.path.exists(mp) else {}
old.update(meta); json.dump(old,open(mp,'w'))
if 'av9' in meta:   # v2: open eyes over the blink at the drop-in landing
    subprocess.run(['python3','fixblink.py'],check=True)
