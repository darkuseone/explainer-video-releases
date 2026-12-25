# Cuts for l2m28/l2m29 -> l2m29/b/shots/<name>/f%04d.jpg + meta.json (not in git). Needs a folder with the TikTok clips (sources: README.md).
# usage: python3 prep.py <folder with clips>
import os,sys,json,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
B=os.path.dirname(os.path.abspath(__file__))+'/'; S=B+'shots/'; FT=os.path.abspath(B+'../../../footage')+'/'; T=os.path.abspath(sys.argv[1])+'/'
BA,CR,ST=T+'b_7390504483815427333.mp4',T+'c_7541850341474602262.mp4',T+'c_7541523037544385814.mp4'
top=lambda x,y=0,w=770: f'crop={w}:{w*16//9}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5'     # caption-free upper part of the vertical clip
tv=lambda y: f'crop=576:432:0:{y},scale=1200:900:flags=lanczos,unsharp=5:5:0.4'
J={'b_calm':(BA,4.0,5.0,top(155)),'b_bolt':(BA,10.2,2.4,top(155)),'b_walk':(BA,12.6,8.4,top(155)),'b_aura':(BA,0.0,2.0,top(155)),'b_storm':(BA,2.6,1.6,top(155)),
   'raid':(CR,3.0,6.0,tv(130)),'raid2':(CR,52.0,5.0,tv(130)),'stairs':(ST,25.0,5.0,tv(150)),
   'end3d':(FT+'endcard.mp4',0,99,'null'),'map':(FT+'rec1218/world_map.mp4',19.0,12.8,'null'),'afmenu':(FT+'rec1218/teleport.mp4',0.0,2.0,'null'),'elf':(FT+'rec1218/elf_village.mp4',0.0,6.0,'null')}
def cut(n):
    p,a,d,vf=J[n]; os.makedirs(S+n,exist_ok=True); [os.remove(S+n+'/'+x) for x in os.listdir(S+n)]
    subprocess.run(['ffmpeg','-v','error','-y','-threads','1','-ss',str(a),'-t',str(d),'-i',p,'-vf',f'fps=25,{vf}' if vf!='null' else 'fps=25','-q:v','2',S+n+'/f%04d.jpg'],check=True); return n,len(os.listdir(S+n))
with ThreadPoolExecutor(3) as ex: M=dict(ex.map(cut,J))
# auto-farm switched ON: the screen of the red phone of the old end card, straightened (frames 72..140 are free of the cursor)
os.makedirs(S+'afon',exist_ok=True); c=cv2.VideoCapture(FT+'endcard_l2m22.mp4'); c.set(cv2.CAP_PROP_POS_FRAMES,72); k=0
P=cv2.getPerspectiveTransform(np.array([(110,919),(1033,919),(1033,1345),(110,1345)],np.float32),np.array([(0,0),(2000,0),(2000,920),(0,920)],np.float32))
for i in range(66):
    ok,a=c.read()
    if ok: k+=1; g=cv2.warpPerspective(a,P,(2000,920),flags=cv2.INTER_CUBIC); g=cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),2.2),-0.5,0); cv2.imwrite(S+f'afon/f{k:04d}.jpg',g,[cv2.IMWRITE_JPEG_QUALITY,93])
M['afon']=k; json.dump(M,open(S+'meta.json','w')); print(M)
