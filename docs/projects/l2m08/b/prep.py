# l2m08 footage -> b/shots/<name>/f%04d.jpg (25 fps). Sources: Interlude PvP/olympiad clips from TikTok
# (@nextime75, @minotaurol2, @rand0lf_, @madbonus_ (L2Eirin), @mussalunga.l2), L2Meta (@l2meta_net), red phone from l2m07 shots.
import subprocess,os,glob,json,sys
S='/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/'
T=S+'l2tt/tt_'; M=S+'l2hq/tt_'
GR="eq=contrast=1.07:saturation=0.95,unsharp=5:5:0.6"
H=f"scale=1080:-2:flags=lanczos,{GR}"
V=f"scale=1080:-2:flags=lanczos,{GR}"
SH={ # name: (src, start, dur, vf)
 'mage_fire':  (M+'7694957468664728833.mp4',6.0,4.5,H),
 'mage_necro': (T+'7417905569538788630.mp4',12.0,5.5,V),
 'heal_party': (T+'7629335421608037653.mp4',4.0,9.0,H),
 'arch_boom':  (T+'7446150654638279958.mp4',96.0,7.0,H),
 'arch_oly':   (T+'7446150654638279958.mp4',58.0,3.0,H),
 'dag_adv':    (T+'7509379427403386134.mp4',12.5,6.5,V),
 'dag_dark':   (T+'7378958615169731872.mp4',8.0,5.0,V),
 'tank_pal':   (T+'7446133371144523013.mp4',116.0,6.0,V),
 'tank_pal2':  (T+'7446133371144523013.mp4',55.0,5.0,V),
 'sum_uni':    (T+'7414199917801000224.mp4',3.0,7.0,V),
 'sum_uni2':   (T+'7414199917801000224.mp4',17.0,5.5,V),
 'dw_fs':      (T+'7385986161124101408.mp4',17.0,6.0,H),
 'dw_corr':    (T+'7302882122212052230.mp4',17.0,5.0,V),
 'crowd':      (M+'7707978359778577684.mp4',10.0,4.0,H),
}
only=sys.argv[1:]; meta={}
for n,(f,a,d,vf) in SH.items():
    if only and n not in only: continue
    o=f'shots/{n}'; os.makedirs(o,exist_ok=True)
    for x in glob.glob(o+'/*.jpg'): os.remove(x)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',f,'-t',str(d),'-vf','fps=25,'+vf,'-q:v','2',o+'/f%04d.jpg'],check=True,stdin=subprocess.DEVNULL)
    meta[n]=len(glob.glob(o+'/*.jpg')); print(n,meta[n])
mp='shots/meta.json'; old=json.load(open(mp)) if os.path.exists(mp) else {}
old.update(meta); json.dump(old,open(mp,'w'))
