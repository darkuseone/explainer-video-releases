# Cuts for l2m33/34/35 -> l2m33/b/shots/<name>/f%04d.jpg + meta.json (not in git). Needs a folder with the TikTok clips <id>.mp4 (sources: ../script.md).
# usage: python3 -I prep.py <folder> [shot names]
import os,sys,json,subprocess,importlib.util,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
B=os.path.dirname(os.path.abspath(__file__))+'/'; S=B+'shots/'; T=os.path.abspath(sys.argv[1])+'/'; FT=os.path.abspath(B+'../../../footage/rec1218')+'/'
A,D,SW,BS,SW2,RD='7501377472517115191','7501377483804085510','7303597617064185094','7505450774625848581','7505450791940017414','7498429962156805381'
# name: clip, start, seconds, crop (x,y,w,h), caption band (y0,y1), nick box, speed
C0=(.72,.835)
J={'dw_back':(A,0.2,3.3,(0,0,1,1),C0,None,1),'dw_grass':(A,10.1,4.7,(0,0,1,1),C0,None,1),'dw_front':(A,57.75,0.75,(0,0,1,1),C0,None,.5),'dw_river':(A,50.7,4.6,(0,0,1,1),C0,None,1),'dw_up':(A,55.4,2.2,(0,0,1,1),C0,None,1),
   'rocks':(A,47.6,3.0,(0,0,1,1),C0,None,1),'falls':(A,38.2,4.2,(0,0,1,1),C0,None,1),
   'plain':(D,3.1,2.7,(0,0,1,1),C0,None,1),'dusk':(D,12.1,9.8,(0,0,1,1),C0,None,1),'dusk2':(D,24.1,11.6,(0,0,1,1),C0,None,1),'dusk3':(D,35.9,9.0,(0,0,1,1),C0,None,1),
   'gate_red':(BS,19.6,4.0,(0,0,1,1),(.70,.84),None,1),'gate_dark':(BS,24.6,5.8,(0,0,1,1),(.70,.84),None,1),'red_boss':(RD,14.0,9.0,(0,0,1,1),(.735,.82),(.40,.245,.60,.29),1),'red_walk':(RD,0.3,8.0,(0,0,1,1),(.735,.82),(.40,.245,.60,.29),1),
   'swamp':(BS,37.9,1.1,(0,0,1,1),None,None,.5),'girl':(SW2,38.0,1.9,(0,0,1,.92),None,None,1)}
JP={'p_map':('world_map',8.3,3.6),'p_tp':('teleport',3.0,3.0),'p_load':('fly_load',2.0,4.0),'p_land':('dark_village',0.0,11.0),'p_run':('hills',0.0,22.0),'p_elf':('elf_village',0.0,24.0),'p_field':('field_fight',0.0,33.0),'p_merch':('merchants',0.0,16.0),'p_buy':('buy_confirm',0.0,14.0),'p_wshop':('weapon_shop',9.0,13.0),'p_auto':('autoloot',0.0,18.0),'p_inv':('inventory',2.0,18.0)}
def cap(a,y0,y1):
    """subtitle -> gone (inpaint)"""
    h=a.shape[0]; s=slice(int(y0*h),int(y1*h)); g=a[s].max(2).astype(np.float32); w=a[s].min(2).astype(np.float32); m=np.zeros(a.shape[:2],np.uint8); m[s]=((w>120)&(g-cv2.GaussianBlur(g,(0,0),h/110)>30)); return cv2.inpaint(a,cv2.dilate(m,np.ones((9,11),np.uint8)),6,cv2.INPAINT_TELEA) if m.any() else a
def nick(a,box):
    h,w=a.shape[:2]; x0,y0,x1,y1=[int(v) for v in (box[0]*w,box[1]*h,box[2]*w,box[3]*h)]; b=a[y0:y1,x0:x1]; g=b.max(2).astype(np.float32); d=np.abs(g-cv2.medianBlur(b.max(2),21).astype(np.float32)); m=np.zeros((h,w),np.uint8); m[y0:y1,x0:x1]=cv2.dilate((d>16).astype(np.uint8),np.ones((5,5),np.uint8)); return cv2.inpaint(a,m,4,cv2.INPAINT_TELEA)
def rs(a,z=(1080,1920)): b=cv2.resize(a,z,interpolation=cv2.INTER_LANCZOS4); return np.clip(cv2.addWeighted(b,1.45,cv2.GaussianBlur(b,(0,0),2.4),-0.45,0),0,255).astype(np.uint8)
def new(n): os.makedirs(S+n,exist_ok=True); [os.remove(S+n+'/'+q) for q in os.listdir(S+n)]
def cut(n):
    cv2.setNumThreads(1); new(n)
    if n=='seat': return seat()
    if n in JP:
        f,t0,d=JP[n]; subprocess.run(['ffmpeg','-v','error','-y','-threads','1','-ss',str(t0),'-t',str(d),'-i',FT+f+'.mp4','-vf','fps=25','-q:v','2',S+n+'/f%04d.jpg'],check=True); return n,len(os.listdir(S+n))
    f,t0,d,(x,y,w,h),cb,nb,sp=J[n]; c=cv2.VideoCapture(T+f+'.mp4'); fps=c.get(5); c.set(0,t0*1000); F=[]
    while len(F)<int(d*fps):
        ok,a=c.read()
        if not ok: break
        F.append(a)
    N=int(len(F)/fps/sp*25)
    for k in range(N):
        p=k/25*sp*fps; i=int(p); u=p-i; a=F[min(i,len(F)-1)]
        if cb: a=cap(a,*cb)
        if sp<1 and u>0.05: b=F[min(i+1,len(F)-1)]; a=cv2.addWeighted(a,1-u,cap(b,*cb) if cb else b,u,0)
        if nb: a=nick(a,nb)
        H,W=a.shape[:2]; a=a[int(y*H):int((y+h)*H),int(x*W):int((x+w)*W)]; hh,ww=a.shape[:2]; q=int(hh*9/16)
        if ww>q: a=a[:,(ww-q)//2:][:,:q]
        cv2.imwrite(S+f'{n}/f{k+1:04d}.jpg',rs(a),[1,94])
    return n,N
def seat():
    """two dwarfs in their shops: the camera stands still, so the subtitle band is taken from the median of the whole clip"""
    c=cv2.VideoCapture(T+SW+'.mp4'); fps=c.get(5); F=[]
    while True:
        ok,a=c.read()
        if not ok: break
        F.append(a)
    F=F[int(1*fps):int(26*fps)]; m=np.median(np.stack(F[::max(1,len(F)//60)]),0).astype(np.uint8); H=m.shape[0]; k=np.zeros((H,1,1),np.float32); k[int(.60*H):int(.75*H)]=1; k=cv2.GaussianBlur(k[:,:,0],(1,31),0)[...,None]; k=k.reshape(H,1,1)
    for i in range(150): a=F[int(i/25*fps)]; cv2.imwrite(S+f'seat/f{i+1:04d}.jpg',rs(np.clip(a*(1-k)+m*k,0,255).astype(np.uint8)),[1,94])
    return 'seat',150
if __name__=='__main__':
    AL=list(J)+list(JP)+['seat']; L=[a for a in sys.argv[2:] if a in AL] or AL; os.makedirs(S,exist_ok=True); M=json.load(open(S+'meta.json')) if os.path.exists(S+'meta.json') else {}
    with ProcessPoolExecutor(4) as ex: M.update(dict(ex.map(cut,L)))
    json.dump(M,open(S+'meta.json','w')); print(M)
