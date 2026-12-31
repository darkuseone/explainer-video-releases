"""The mid-roll sticker of the L2 videos (Markus, 31.12.2026): the 3D iPhone with the game running swings left and right, no background, two small lines above it.
banner.draw(b, t, t0, d, clip) on the RGBA frame b (1080x1920): t0 start, d length in s (3.5-4), clip(u) -> 2000x920 RGB frame of the phone recording u seconds after the start.
The frames of the swing come from ../phone3d/card.py <dir> 0 41 1 14 40 (Blender)."""
import os,json,math,functools
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D_=os.path.dirname(os.path.abspath(__file__))+'/'; Q=json.load(open(D_+'turn/q.json')); N=len(Q)
L1,L2='Настоящая мобильная линейка','ссылка в шапке профиля'
CX,CY,WD=520,1448,820                                        # centre of the phone and width of its 1080 px frame: above the captions of the apps, left of their buttons
@functools.lru_cache(maxsize=48)
def _ph(i): a=np.asarray(Image.open(D_+f'turn/{i:02d}.webp').convert('RGBA')).astype(np.float32); return a[...,:3],a[...,3:]/255
@functools.lru_cache(None)
def _mask():
    h,w=920,2000; m=Image.new('L',(w*2,h*2),0); d=ImageDraw.Draw(m); r=int(8.9/145.2*4000); d.rounded_rectangle((0,0,4000,1840),radius=r,fill=255); k=4000/145.2; x,a,b=8.6*k,5.9*k/2,20*k/2; d.rounded_rectangle((x-a,920-b,x+a,920+b),radius=a,fill=0)
    return np.asarray(m.resize((w,h),Image.LANCZOS)).astype(np.float32)/255
@functools.lru_cache(None)
def _text():
    f=lambda s,wt:(lambda q:(q.set_variation_by_axes([14,wt]),q)[1])(ImageFont.truetype(D_+'../fonts/Inter-VariableFont_opsz,wght.ttf',s)); a,b=f(50,760),f(38,620); P=Image.new('RGBA',(980,170),(0,0,0,0)); S=P.copy(); d=ImageDraw.Draw(S)
    for q,s,y in ((a,L1,52),(b,L2,114)): d.text((490,y),s,font=q,fill=(0,0,0,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0,255))
    S=S.filter(ImageFilter.GaussianBlur(7)); P.alpha_composite(S); P.alpha_composite(S); d=ImageDraw.Draw(P); d.text((490,52),L1,font=a,fill=(255,250,242,255),anchor='mm',stroke_width=2,stroke_fill=(20,12,8,255)); d.text((490,114),L2,font=b,fill=(255,150,64,255),anchor='mm',stroke_width=2,stroke_fill=(20,12,8,255)); return P
def back(x): x=min(1,max(0,x)); s=1.4; return 1+(s+1)*(x-1)**3+s*(x-1)**2
def pose(u):
    """step of the swing: left -> right -> left, 2.6 s a cycle, starts turned away"""
    return (0.5-0.5*math.cos(2*math.pi*(u+0.15)/2.6))*(N-1)
def phone(g,p):
    i=int(p); k=p-i; i1=min(N-1,i+1); (a,al),(b,bl)=_ph(i),_ph(i1); q=np.array(Q[i],np.float32)*(1-k)+np.array(Q[i1],np.float32)*k; al_=al*(1-k)+bl*k; c=(a*al*(1-k)+b*bl*k)/np.maximum(al_,1e-3)
    g=cv2.GaussianBlur(g,(0,0),0.8).astype(np.float32); M=cv2.getPerspectiveTransform(np.array([(0,0),(2000,0),(2000,920),(0,920)],np.float32),q*2)
    s,m=[cv2.resize(cv2.warpPerspective(x,M,(2160,1280),flags=cv2.INTER_LINEAR),(1080,640),interpolation=cv2.INTER_AREA) for x in (g,_mask())]
    m=m[...,None]*al_; return np.dstack([np.clip(c*(1-m)+(s*1.08+c*0.5)*m,0,255),al_*255]).astype(np.uint8)
def draw(b,t,t0,d,clip):
    u=t-t0
    if not 0<=u<d: return
    x=back(u/0.42); z=min(1,(d-u)/0.26); z=z*z*(3-2*z); dy=int((1-x)*620+(1-z)*620); L=Image.fromarray(phone(np.asarray(clip(u)),pose(u)),'RGBA'); k=WD/1080; L=L.resize((WD,int(640*k)),Image.LANCZOS)
    X_,Y_=CX-L.width//2,CY-L.height//2+dy+int(5*math.sin(u*2.4)); pad=60; A=Image.new('L',(L.width+2*pad,L.height+2*pad),0); A.paste(L.getchannel('A'),(pad,pad)); S=Image.new('RGBA',A.size,(0,0,0,0)); S.putalpha(A.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*0.62)))
    def put(P,x_,y_):
        if y_<b.height and y_+P.height>0: b.alpha_composite(P.crop((max(0,-x_),0,P.width,min(P.height,b.height-y_))),(max(0,x_),y_))
    put(S,X_-pad,Y_-pad+22); put(L,X_,Y_); T=_text(); a=min(1,max(0,(u-0.22)/0.22))*z
    if a>0: P=T.copy(); P.putalpha(T.getchannel('A').point(lambda v:int(v*a))); put(P,CX-490,CY-L.height//2-128+int((1-a)*26))
if __name__=='__main__':
    import sys; o=Image.new('RGB',(5*360,640))
    for i,u in enumerate((0.12,0.5,1.1,1.7,2.4)): b=Image.new('RGBA',(1080,1920),(92,40,34,255)); draw(b,u,0,3.8,lambda q:Image.open(D_+f'../projects/l2m33/b/shots/p_run/f{120+int(q*25):04d}.jpg').convert('RGB')); o.paste(b.convert('RGB').resize((360,640),Image.LANCZOS),(i*360,0))
    o.save(sys.argv[1])
