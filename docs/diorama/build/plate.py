import cv2,numpy as np
X='/tmp/claude-0/s/174456557482/scratchpad/'; P=np.load(X+'dio/S2.npy').astype(np.float32); H,W=P.shape[:2]; o=P.copy(); rs=np.random.RandomState(2)
# ---- wall and its base behind the hat, the labels and the left dwarf's head: copied from the clean part of the wall
def copy(dst,src,flip=0,f=10):
    x0,y0,x1,y1=dst; a=P[src[1]:src[1]+(y1-y0),src[0]:src[0]+(x1-x0)]; a=a[:,::-1] if flip else a; m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(cv2.erode(m,np.ones((f,f),np.uint8)),(0,0),f/3)[...,None]; t=np.zeros_like(o); t[y0:y1,x0:x1]=a; o[:]=o*(1-m)+t*m
# strip of the wall base: columns 520..630 are clean between y 700 and 846
base=P[690:850,584:630]; tile=np.concatenate([base,base[:,::-1]]*13,1)
def wallbase(x0,x1,y0=700):
    w=x1-x0; t=tile[y0-690:,:w]; m=np.zeros((850-y0,w),np.float32)+1; m[:14]*=np.linspace(0,1,14)[:,None]; k=min(20,w//4); m[:,:k]*=np.linspace(0,1,k)[None]; 
    if x1<W: m[:,-k:]*=np.linspace(1,0,k)[None]
    o[y0:850,x0:x1]=o[y0:850,x0:x1]*(1-m[...,None])+t*m[...,None]
copy((752,808,812,852),(700,808),0,6); wallbase(803,W,718); wallbase(0,336,790); wallbase(440,520,806); wallbase(520,632,806)
copy((300,742,378,852),(506,742),0,8)
# label "Olha..." on the wall
copy((1030,655,W,744),(884,638),0,8)
# ---- the ground: colour by row from what is visible, stone texture in perspective from the foreground
Y=np.arange(H); 
def med(y0,y1,x0,x1,q=40): return np.percentile(P[y0:y1,x0:x1].reshape(-1,3),q,axis=0)
q5=lambda y:np.percentile(P[y-5:y+6,570:745].reshape(-1,3),55,axis=0); q3=lambda y:np.percentile(P[y-1:y+2,550:745].reshape(-1,3),28,axis=0)*1.03; K=[(y,q3(y)) for y in range(851,926,3)]+[(950,q5(945)),(1010,q5(945)*0.98),(1250,q5(945)*0.62+med(1650,1720,880,1140)*0.38),(1660,med(1650,1720,880,1140)),(H,med(1900,2040,200,1100))]
_c=np.mean([c for y,c in K if 930<y<1000],0); _c=_c/_c.mean(); K=[(y,(c.mean()*0.45+0.55*np.mean([q.mean() for z,q in K if 930<z<1000]))*(0.75*_c+0.25*c/c.mean())) if y<926 else (y,c) for y,c in K]
row=np.stack([np.interp(Y,[k for k,_ in K],[c[i] for _,c in K]) for i in range(3)],1).astype(np.float32); row=cv2.GaussianBlur(row[:,None],(1,0),0,sigmaX=1,sigmaY=26) if 0 else np.where((np.arange(H)>990)[:,None,None],cv2.blur(row[:,None],(1,61)),cv2.blur(row[:,None],(1,17)))
Y0,Y1=1892,2044; f=P[Y0:Y1,40:1112]; det=f/np.maximum(cv2.GaussianBlur(f,(0,0),70),4); hh,ww=det.shape[:2]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); hz=800.0; Z=1100.0/np.maximum(yy-hz,6); U=(xx-576)*Z; za,zb=1100/(Y1-hz),1100/(Y0-hz)
def layer(du,s_):
    q=(Z*s_-za)/(zb-za); k=np.floor(q); zt=np.abs((q*0.5)%1.0*2-1); z_=za+zt*(zb-za); py=hz+1100/z_-Y0; off=np.sin(k*12.9898+du)*43758.5453; off=(off-np.floor(off))*2000; u=(U*s_+off)/z_/ww; ut=np.abs((u*0.5)%1.0*2-1); return cv2.remap(det,(ut*(ww-1)).astype(np.float32),np.clip(py,0,hh-1).astype(np.float32),cv2.INTER_LINEAR)
D=layer(0.3,1.0)*0.6+layer(4.1,0.61)*0.4; D=1+(D-1)*1.35; far=np.clip((yy-880)/330,0.12,1)[...,None]; D=1+(D-1)*far*0.85; G=row*D
m=np.zeros((H,W),np.uint8); m[850:1700]=1                                       # what has to be replaced
keep=np.zeros((H,W),np.float32); keep[1690:]=1
# foreground around the dwarfs stays as filmed
poly=np.array([(0,1905),(560,1905),(900,1905),(930,1700),(W,1690),(W,H),(0,H)]); keep=np.zeros((H,W),np.uint8); cv2.fillPoly(keep,[poly],1); keep=cv2.GaussianBlur(cv2.erode(keep,np.ones((25,25),np.uint8)).astype(np.float32),(0,0),14)[...,None]
g=np.clip((yy-846)/6,0,1)[...,None]; o=o*(1-g)+(P*keep+G*(1-keep))*g
o[806:852,798:836]=o[806:852,840:878]; o[843:852,770:]=o[838:839,770:]; o[841:852,:300]=o[838:839,:300]; u8=np.clip(o,0,255).astype(np.uint8); pu=(((np.minimum(o[...,0],o[...,2])-o[...,1])>9)|(o.min(2)>120))&(yy>790)&(yy<852)&(xx<770); pu=cv2.dilate(pu.astype(np.uint8),np.ones((15,15),np.uint8)); o=cv2.inpaint(u8,pu,5,cv2.INPAINT_TELEA).astype(np.float32)
clean=o.copy()
# statue and column stay; sellers
s=np.zeros((H,W),np.float32);  s[812:965,345:452]=1; s[812:955,452:752]=1; s=cv2.GaussianBlur(s,(0,0),4)[...,None]
df=np.abs(cv2.GaussianBlur(P-o,(0,0),1.2)).max(2)>15; df=cv2.dilate(df.astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32); df[868:]*=1; s=s*cv2.GaussianBlur(df,(0,0),3)[...,None]; s[:, :336]=0
full=o*(1-s)+P*s; np.save(X+'dio/sell.npy',(s[...,0]*255).astype(np.uint8))
cv2.imwrite(X+'dio/clean.png',np.clip(clean,0,255).astype(np.uint8)); cv2.imwrite(X+'dio/full.png',np.clip(full,0,255).astype(np.uint8)); cv2.imwrite(X+'b.jpg',np.clip(np.concatenate([clean,full],1)[::2,::2]*1.7,0,255).astype(np.uint8))
