# l2m07 footage -> b/shots/<name>/f%04d.jpg (25 fps). Sources: L2Meta TikTok (@l2meta_net) clips, red-phone shots cut from
# the user's own l2m05/l2m06 renders (window area only), l2m02 shot library. Avatar CTA = HeyGen clip from l2m01 v2 (0-3.6 s).
import subprocess,os,glob,json,sys
S='/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/'
T=S+'l2hq/tt_'; R=S+'ref_rel/'
GR="eq=contrast=1.06:saturation=0.9,unsharp=5:5:0.5"
H=f"scale=1080:-2:flags=lanczos,{GR}"
RED="crop=1080:650:0:520,"+GR
SH={ # name: (src, start, dur, vf)
 'dk':     (T+'7701686426206817544.mp4',24.0,11.0,f"crop=iw:ih*0.47:0:0,scale=1080:-2:flags=lanczos,{GR}"),
 'lava':   (T+'7694957468664728833.mp4',3.0,9.0,H),
 'lava2':  (T+'7694957468664728833.mp4',19.0,9.0,H),
 'castle': (T+'7710941442654440724.mp4',10.5,4.4,H),
 'walls':  (T+'7710941442654440724.mp4',33.0,5.5,H),
 'throne': (T+'7710941442654440724.mp4',21.6,2.2,H),
 'field':  (T+'7710941442654440724.mp4',46.0,11.0,H),
 'town':   (T+'7712936403906088213.mp4',7.0,9.0,H),
 'r_marble':(R+'l2m06_l2m06.mp4',10.5,1.9,RED),
 'r_meta': (R+'l2m05_l2m05.mp4',4.0,2.4,RED),
 'r_purple':(R+'l2m06_l2m06.mp4',7.6,2.8,RED),
 'r_thumb':(R+'l2m06_l2m06.mp4',30.5,2.4,RED),
 'r_hand': (R+'l2m05_l2m05.mp4',10.5,1.9,RED),
 'av':     (S+'cta/cta_l2m01v2.mp4',0.0,3.6,"null"),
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
subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-i',S+'cta/cta_l2m01v2.mp4','-t','3.6','-vn','-ac','1','-ar','48000','../v/av.wav'],check=True)
