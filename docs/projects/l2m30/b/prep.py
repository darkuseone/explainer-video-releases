# Cuts for l2m30/31/32 -> l2m30/b/shots/<name>/f%04d.jpg + meta.json (not in git). Needs a folder with the clips under short names (sources: README.md).
# usage: python3 -I prep.py <folder> [shot names]
import os,sys,json,subprocess,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
B=os.path.dirname(os.path.abspath(__file__))+'/'; S=B+'shots/'; T=os.path.abspath(sys.argv[1])+'/'
def cap(a,y0,y1):
    """thin white subtitle -> gone (inpaint)"""
    h=a.shape[0]; s=slice(int(y0*h),int(y1*h)); g=a[s].min(2).astype(np.float32); m=np.zeros(a.shape[:2],np.uint8); m[s]=((g>110)&(g-cv2.GaussianBlur(g,(0,0),9)>35)); return cv2.inpaint(a,cv2.dilate(m,np.ones((7,9),np.uint8)),5,cv2.INPAINT_TELEA)
def nick(a,box):
    """someone else's name over the head -> gone; box in fractions"""
    h,w=a.shape[:2]; x0,y0,x1,y1=[int(v) for v in (box[0]*w,box[1]*h,box[2]*w,box[3]*h)]; b=a[y0:y1,x0:x1]; g=b.max(2).astype(np.float32); d=np.abs(g-cv2.medianBlur(b.max(2),21).astype(np.float32)); m=np.zeros((h,w),np.uint8); m[y0:y1,x0:x1]=cv2.dilate((d>16).astype(np.uint8),np.ones((5,5),np.uint8)); return cv2.inpaint(a,m,4,cv2.INPAINT_TELEA)
def warm(a):
    """red desert -> brown stone dusk"""
    f=a.astype(np.float32); l=f@np.array((.2,.5,.3),np.float32); f=l[...,None]*0.42+f*0.58; return np.clip(f*np.array((0.92,1.02,1.0),np.float32)*1.06,0,255).astype(np.uint8)
P9=(1080,1920); P4=(1200,900)
# name: clip, start, seconds, crop (x,y,w,h) in fractions, size, cleaners, speed
J={'epic':('epic',1.0,9.0,(0,0,1,1),P9,('cap','nickE','warm'),1),'rider':('epic',27.0,8.0,(.13,.02,.74,.72),P9,('nickR',),1),
   'nb_town':('newb',2.45,1.22,(0,0,1,1),P9,('nickN',),0.6),'nb_field':('newb',21.8,1.15,(0,0,1,1),P9,('nickN',),0.8),'nb_wall':('newb',47.25,0.65,(0,0,1,1),P9,('nickN',),0.5),
   'giran':('giran',3.95,4.6,(.20,.055,.60,.60),P9,(),1),
   'crowd':('mass',3.15,5.6,(0,0,1,1),P9,(),1),'cr_hall':('cruma',0.0,1.35,(0,0,1,1),P9,(),1),'cr_sit':('cruma',3.05,1.3,(0,0,1,1),P9,(),1),'cr_walk':('cruma',5.6,3.2,(0,0,1,1),P9,(),1),
   'pull':('warlord',9.6,8.6,(.030,.254,.94,.298),P4,(),1),'pack':('warlord',18.4,17.0,(.030,.254,.94,.298),P4,(),1),'neph':('neph',8.2,12.0,(0,.02,1,.42),P4,(),1),'cata':('cata',0.2,16.0,(0,.215,1,.50),P4,(),1)}
def rs(a,z): b=cv2.resize(a,z,interpolation=cv2.INTER_LANCZOS4); return np.clip(cv2.addWeighted(b,1.5,cv2.GaussianBlur(b,(0,0),2.4),-0.5,0),0,255).astype(np.uint8)
def cut(n):
    f,t0,d,(x,y,w,h),z,cl,sp=J[n]; os.makedirs(S+n,exist_ok=True); [os.remove(S+n+'/'+q) for q in os.listdir(S+n)]; c=cv2.VideoCapture(T+f+'.mp4'); fps=c.get(5); c.set(0,t0*1000); F=[]
    while len(F)<int(d*fps):
        ok,a=c.read()
        if not ok: break
        F.append(a)
    N=int(len(F)/fps/sp*25)
    for k in range(N):
        p=k/25*sp*fps; i=int(p); u=p-i; a=F[min(i,len(F)-1)]
        if sp<1 and u>0.05: a=cv2.addWeighted(a,1-u,F[min(i+1,len(F)-1)],u,0)
        if 'cap' in cl: a=cap(a,.745,.83)
        if 'nickE' in cl: a=nick(a,(.40,.245,.60,.29))
        if 'nickR' in cl: a=nick(a,(.38,.10,.62,.158))
        if 'nickN' in cl: a=nick(a,(.38,.195,.62,.245))
        if 'warm' in cl: a=warm(a)
        H,W=a.shape[:2]; a=a[int(y*H):int((y+h)*H),int(x*W):int((x+w)*W)]; r=z[0]/z[1]; hh,ww=a.shape[:2]
        if ww/hh>r: q=int(hh*r); a=a[:,(ww-q)//2:][:,:q]
        else: q=int(ww/r); a=a[:q]
        cv2.imwrite(S+f'{n}/f{k+1:04d}.jpg',rs(a,z),[1,94])
    return n,N
if __name__=='__main__':
    cv2.setNumThreads(1); L=[a for a in sys.argv[2:] if a in J] or list(J); M=json.load(open(S+'meta.json')) if os.path.exists(S+'meta.json') else {}
    with ProcessPoolExecutor(4) as ex: M.update(dict(ex.map(cut,L)))
    json.dump(M,open(S+'meta.json','w')); print(M)
