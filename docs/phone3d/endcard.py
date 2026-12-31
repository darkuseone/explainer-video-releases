# New default end card: the landed card of l2m22 with the red phone replaced by the 3D iPhone. Everything else stays as it was.
# usage: python3 endcard.py <card dir from card.py> <out.mp4 | still.png> [frame]
import cv2,numpy as np,json,math,sys,os,subprocess
H0=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H0); from comp import dec,enc
CD,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2]; one=int(sys.argv[3]) if len(sys.argv)>3 else None
SRC=H0+'../footage/endcard_l2m22.mp4'; Y0,Y1=812,1452; TPH,TC=15.5,53.0      # card frame of the phone entrance / of the click
def frames(p,vf=None):
    c=cv2.VideoCapture(p); r=[]
    while True:
        ok,f=c.read()
        if not ok: return r
        r.append(f)
GS=float(os.environ.get("GS","5.2")); F=frames(SRC); G=frames(H0+'../footage/rec1218/elf_village.mp4')[int(25*GS):]
clean=np.median(np.stack(F[9:14]),0).astype(np.float32)                    # the card before the phone comes
mk=np.zeros((1920,1080),np.float32); mk[Y0+14:1432]=1; mk=cv2.GaussianBlur(mk,(0,0),6)[...,None]
def scr_mask():
    m=np.zeros((920*2,2000*2),np.uint8); r=int(8.9/145.2*4000); cv2.rectangle(m,(r,0),(4000-r,1840),255,-1); cv2.rectangle(m,(0,r),(4000,1840-r),255,-1)
    for x in (r,4000-r):
        for y in (r,1840-r): cv2.circle(m,(x,y),r,255,-1)
    k=4000/145.2; cx,w,h=8.6*k,5.9*k/2,20*k/2                             # Dynamic Island
    cv2.rectangle(m,(int(cx-w),int(920-h+w)),(int(cx+w),int(920+h-w)),0,-1)
    for y in (920-h+w,920+h-w): cv2.circle(m,(int(cx),int(y)),int(w),0,-1)
    return cv2.resize(m,(2000,920),interpolation=cv2.INTER_AREA).astype(np.float32)/255
SM=scr_mask(); lerp=lambda a,b,x:a+(b-a)*x; eo=lambda x:1-(1-min(1,max(0,x)))**3
def warp(a,q,ss=2):
    M=cv2.getPerspectiveTransform(np.array([(0,0),(2000,0),(2000,920),(0,920)],np.float32),np.array(q,np.float32)*ss); w=cv2.warpPerspective(a,M,(1080*ss,640*ss),flags=cv2.INTER_AREA if ss==1 else cv2.INTER_CUBIC)
    return cv2.resize(w,(1080,640),interpolation=cv2.INTER_AREA)
def cursor(b,i):
    """the pointer and the click rings of l2m22, over the new phone"""
    from PIL import Image,ImageDraw
    if i<TC-0.75*25: return b
    q=eo((i-(TC-18.75))/18.75); lx,ly=680,759; x,y=lerp(990,lx,q),lerp(1180,ly,q); P=Image.fromarray(b[...,::-1]).convert('RGBA'); rr=(i-TC)/25
    if rr>=0:
        for k in range(3):
            r=30+k*34+rr*260; al=max(0,1-rr*1.6-k*0.2)
            if al>0: L=Image.new('RGBA',P.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse((lx-r,ly-r,lx+r,ly+r),outline=(255,122,30,int(230*al)),width=6); P.alpha_composite(L)
    c=Image.new('RGBA',(60,80),(0,0,0,0)); ImageDraw.Draw(c).polygon([(4,4),(4,62),(18,48),(30,74),(40,70),(28,44),(48,44)],fill=(255,255,255,255),outline=(0,0,0,255),width=3)
    s=0.82 if 0<=rr<0.12 else 1; c=c.resize((int(60*s),int(80*s)),Image.LANCZOS); P.alpha_composite(c,(int(x-4),int(y-4))); return np.asarray(P.convert('RGB'))[...,::-1]
yy=np.arange(1920,dtype=np.float32); WIN=(lambda x:x*x*(3-2*x))(np.clip(np.minimum(yy-Y0-14,1432-yy)/70,0,1))[:,None,None]      # the halo dies out before the seams
def card(i):
    """i: 1-based frame of the clip"""
    f=F[i-1]
    if i<TPH: return f
    g=np.clip(f[1660:1860].mean((0,1))/clean[1660:1860].mean((0,1)),0.3,1.3); L=dec(np.clip(clean*g,0,255))
    c=cv2.imread(CD+f'c{i:03d}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/65535; al=c[...,3:]; rgb=dec(c[...,:3]*255)      # straight alpha, sRGB
    q=json.load(open(CD+f'q{i:03d}.json')); G_=dec(G[min(len(G)-1,i-16)]); G_=cv2.GaussianBlur(G_,(0,0),0.7); av=G_.mean((0,1)); m=np.clip(warp(SM,q),0,1)[...,None]; s=np.clip(warp(G_,q),0,None)*1.3
    u=(i-TPH)/25; p=eo(u/0.35); a=min(1,u/0.25); dy=int(round(1140-320+lerp(70,0,p)))
    R=np.zeros((1920,1080,3),np.float32); A=np.zeros((1920,1080,1),np.float32); h=min(640,1920-dy); body=rgb*al+s*m*np.minimum(al,1); R[dy:dy+h]=body[:h]; A[dy:dy+h]=al[:h]
    sh=cv2.GaussianBlur(A,(0,0),26)[...,None]; gl=cv2.GaussianBlur(A,(0,0),34)[...,None]*WIN
    L=L*(1-0.45*sh*a)+gl*(1-A)*(av*0.05+np.array((0.002,0.009,0.026),np.float32))*a                                            # soft shadow, light of the screen and a warm halo
    o=L*(1-A*a)+R*a; o=enc(o).astype(np.float32); o=f*(1-mk)+o*mk; return_=np.clip(o,0,255).astype(np.uint8)
    cu=cursor(return_,i); return np.where(mk>0.5,cu,return_)
if one: cv2.imwrite(OUT,card(one)); sys.exit()
P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
for i in range(1,len(F)+1): P.stdin.write(card(i).tobytes())
P.stdin.close(); P.wait(); print('ok',len(F))
