# scratch arrays -> docs/diorama assets (webp)
import numpy as np,cv2,os,sys
X='/tmp/claude-0/s/174456557482/scratchpad/dio/'; O='/home/user/explainer-video-releases/docs/diorama/'; q=[cv2.IMWRITE_WEBP_QUALITY,92]
for n in ('clean','full'): cv2.imwrite(O+n+'.png',cv2.imread(X+n+'.png'))
cv2.imwrite(O+'sell.png',np.load(X+'sell.npy')); cv2.imwrite(O+'cap.png',cv2.imread(X+'cap.png'))
def interp(M,n,st):
    o=[]
    for i in range(n): j=i/st; a=int(j)%len(M); b=(a+1)%len(M); k=j-int(j); k=k if a+1<len(M) or n%st==0 else min(1,(j-a)*st/max(1,(n-a*st))); o.append((M[a]*(1-k)+M[b]*k).astype(np.uint8))
    return o
for n,st in (('L',5),('R',3)):
    if not (os.path.exists(X+n+'2.npy') and os.path.exists(X+n+'m.npy')): print('no',n); continue
    A=np.load(X+n+'2.npy'); M=interp(np.load(X+n+'m.npy').astype(np.float32),len(A),st); os.makedirs(O+n,exist_ok=True)
    if n=='R':
        for m in M: m[184:244,318:]=0
    if n=='L':                                                                         # the toe of the boot lies outside the moving crop: taken from the still plate
        P=np.load(X+'S2.npy')[784:1920,0:880].astype(np.float32); ms=np.load(X+'Lst.npy')[64:1200].astype(np.float32); k=np.clip((798-np.arange(880))/26,0,1).astype(np.float32); B_=[]
        md=np.median(np.stack(M),0).astype(np.float32); md2=np.max(np.stack(M),0).astype(np.float32)*0.5+md*0.5; M=[np.concatenate([np.concatenate([m[:300],np.where(np.arange(800)[None]<105,np.maximum(m[300:640],np.where(md2[300:640]>90,255,0)),m[300:640]),m[640:]],0)],0).astype(np.uint8) for m in M]
        sys.path.insert(0,'/tmp/claude-0/s/174456557482/scratchpad'); import head; WP=head.warps(A); CL=np.array([(190,190),(166,197),(146,210),(134,228),(124,262),(118,300),(400,300),(400,150),(345,150),(330,190)],np.float32)
        for a,m,wp in zip(A,M,WP):
            a_=np.zeros_like(P); a_[:,:800]=a; m_=np.zeros_like(ms); m_[:,:800]=m; a_=a_*k[None,:,None]+P*(1-k[None,:,None]); m_=m_*k[None]+ms*(1-k[None])
            sh=lambda p:cv2.fillPoly(np.zeros((300*4,880*4),np.uint8),[np.round(p*4).astype(np.int32)],255)
            hp=cv2.erode(cv2.resize(sh(head.HP@wp[:,:2].T+wp[:,2]),(880,300),interpolation=cv2.INTER_AREA),np.ones((5,5),np.uint8)); hp=cv2.GaussianBlur(hp.astype(np.float32),(0,0),1.1)
            dx=(wp[0,0]*250+wp[0,1]*200+wp[0,2]-250)*0.42; cl=cv2.GaussianBlur(cv2.resize(sh(CL+[dx,0]),(880,300),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),1.1)
            t_=m_[:262].copy(); low=np.clip((np.arange(262)-0)/1,0,1)[:,None]; bd=np.where((np.arange(880)[None]<110)|(np.arange(880)[None]>300),t_,np.minimum(t_,cl[:262])); m_[:262]=np.maximum(bd,hp[:262]); m_[:150]=hp[:150]; m_=np.where(m_<12,0,m_)
            t_=cv2.dilate((a_[270:330,:84].min(2)>70).astype(np.uint8),np.ones((9,9),np.uint8))>0; m_[270:330,:84][t_]=0; c,lb,st,_=cv2.connectedComponentsWithStats((m_>60).astype(np.uint8)); b=1+int(np.argmax(st[1:,4])); m_*=cv2.dilate((lb==b).astype(np.uint8),np.ones((9,9),np.uint8)); B_.append((a_,m_))
        A,M=[np.clip(a,0,255).astype(np.uint8) for a,_ in B_],[np.clip(m,0,255).astype(np.uint8) for _,m in B_]
    for i,(a,m) in enumerate(zip(A,M)): cv2.imwrite(O+f'{n}/{i:02d}.webp',np.dstack([a,m]),q)
for n in ('red','girl','dw'):
    a=np.load(X+f'w_{n}.npz')['a'].copy(); u=(a[...,3].max(0)>100).astype(np.uint8); c,lb,st,_=cv2.connectedComponentsWithStats(u); b=1+int(np.argmax(st[1:,4])); x,y,w,h=st[b][:4]; a[...,3]*=(cv2.dilate((lb==b).astype(np.uint8),np.ones((5,5),np.uint8)))[None]; a=a[:,y:y+h,x:x+w]
    if n=='red': a[:,int(h*0.86):,int(w*0.80):,3]=0
    k=min(1,900/a.shape[1]); np.savez_compressed(O+f'w_{n}.npz',a=np.stack([cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) for b in a]) if k<1 else a)
print('packed')
