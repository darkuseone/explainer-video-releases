"""Flight over the evidence wall (l2m37). Plates of board.py (lamp + ambient) -> any camera through one homography; live footage, handwriting and threads are drawn at output size, so a close push stays sharp.
W_=Wall(lamp.npy, amb.npy); W_.render(state, light, items) -> linear RGB 1080x1920. Units of the wall: plate px of layout.py."""
import math,numpy as np,cv2,os,sys,functools
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from layout import *
W,H=1080,1920; F_=2300.0; FN=os.path.dirname(os.path.abspath(__file__))+'/../fonts/Caveat-Variable.ttf'
dec=lambda a:(lambda x:np.where(x<=0.04045,x/12.92,((x+0.055)/1.055)**2.4).astype(np.float32))(np.asarray(a).astype(np.float32)/255)
WARM=np.array((1.0,0.83,0.63),np.float32); COOL=np.array((0.50,0.66,1.0),np.float32)
def homo(c,w=W,h=H):
    """camera (cx,cy,zoom,roll,tilt x,tilt y in deg, oy = height of the target in the frame) -> plate px to frame px"""
    cx,cy,z,ro,tx,ty,oy=c; a,b,g=[math.radians(v) for v in (tx,ty,ro)]
    Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Ry=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); Rz=np.array([[math.cos(g),-math.sin(g),0],[math.sin(g),math.cos(g),0],[0,0,1]])
    R=Rx@Ry@Rz; K=np.array([[F_,0,W/2],[0,F_,oy],[0,0,1]]); P=np.column_stack([R[:,0],R[:,1],np.array([0,0,F_/z])]); M=K@P@np.array([[1,0,-cx],[0,1,-cy],[0,0,1.0]]); return np.diag([w/W,h/H,1])@M
def pt(M,x,y): p=M@np.array([x,y,1.0]); return p[0]/p[2],p[1]/p[2]
@functools.lru_cache(maxsize=256)
def hand(s,size,col=(30,28,44),wt=700):
    """handwriting, RGBA, drawn at double size"""
    f=ImageFont.truetype(FN,size*2); f.set_variation_by_axes([wt]); b=f.getbbox(s,stroke_width=2); P=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),col+(0,)); ImageDraw.Draw(P).text((20-b[0],20-b[1]),s,font=f,fill=col+(255,),stroke_width=2,stroke_fill=col+(255,)); return np.asarray(P)
def wobble(p,seed,amp):
    r=np.random.RandomState(seed); n=len(p); K=np.hanning(max(5,n//3)); K/=K.sum(); g=lambda:np.convolve(np.pad(r.normal(0,1,n),(n,n),mode='edge'),K,'same')[n:2*n]; a,b=g(),g(); a,b=[q/max(1e-6,np.abs(q).max())*amp for q in (a,b)]; return [(x+u,y+v) for (x,y),u,v in zip(p,a,b)]
def cross(w,h,seed=1): return [wobble([(-w/2+w*u,-h/2+h*u) for u in np.linspace(0,1,60)],seed,14),wobble([(w/2-w*u,-h/2+h*u) for u in np.linspace(0,1,60)],seed+1,14)]
def oval(rx,ry,seed=1,turns=1.12): return [wobble([(rx*(1+0.04*u)*math.cos(a),ry*(1+0.05*u)*math.sin(a)) for u,a in ((i/90,-2.2+2*math.pi*turns*i/90) for i in range(91))],seed,3)]
class Wall:
    def __init__(s,lamp,amb):
        q=lambda a:np.clip(np.sqrt(np.clip(a.astype(np.float32),0,4))*32767,0,65535).astype(np.uint16)
        a=np.load(lamp,mmap_mode='r'); s.L=[np.empty((a.shape[0]>>k,a.shape[1]>>k,3),np.uint16) for k in range(3)]
        A=np.empty(a.shape,np.uint16)
        for y in range(0,a.shape[0],400): A[y:y+400]=q(a[y:y+400,:,::-1])
        s.L[0]=A
        for k in (1,2): s.L[k]=cv2.resize(s.L[k-1],(s.L[k-1].shape[1]//2,s.L[k-1].shape[0]//2),interpolation=cv2.INTER_AREA)
        b=np.load(amb).astype(np.float32)[:,:,::-1]; s.sa=a.shape[1]/b.shape[1]; s.A=[q(b)]; s.A.append(cv2.resize(s.A[0],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    def _w(s,P,sc,M,w,h):
        o=cv2.warpPerspective(P,M@np.array([[sc,0,(sc-1)/2],[0,sc,(sc-1)/2],[0,0,1.0]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)/32767; return o*o
    def field(s,M,L,w,h):
        """light on the wall: L = (x, y, radius, power, room 0..1)"""
        x,y,r,p,room=L; yy,xx=np.mgrid[0:h//8+1,0:w//8+1].astype(np.float32)*8; I=np.linalg.inv(M); d=I[2,0]*xx+I[2,1]*yy+I[2,2]; X=(I[0,0]*xx+I[0,1]*yy+I[0,2])/d; Y=(I[1,0]*xx+I[1,1]*yy+I[1,2])/d; q=np.hypot(X-x,(Y-y)*0.86)/r
        f=p*(0.86*np.exp(-q**2*0.9)+0.20*np.exp(-(q*0.45)**2))+room; f=cv2.resize(f.astype(np.float32),(f.shape[1]*8,f.shape[0]*8),interpolation=cv2.INTER_LINEAR)[:h,:w]; return f[...,None]
    def render(s,c,L,photos=(),inks=(),threads=(),sprites=(),half=False):
        """photos: (name, linear RGB frame, glow, under) ; inks: (item or None, u, v, turn, RGBA or strokes, scale, 0..1, colour, width) ; threads: (x0,y0,x1,y1, 0..1) ; sprites: (RGBA, x, y, turn, scale, height 0..1)"""
        w,h=(W//2,H//2) if half else (W,H); M=homo(c,w,h); z=c[2]*w/W; k=0 if z>0.72 else 1 if z>0.36 else 2; P=s._w(s.L[k],2.0**k,M,w,h); f=s.field(M,L,w,h); A=s._w(s.A[0 if z>0.36 else 1],s.sa*(1 if z>0.36 else 2),M,w,h)
        o=P*f*WARM*1.25+A*(COOL*0.055+WARM*0.05*L[4])
        for n,g,glow,under in photos:
            q=np.array(quad(n),np.float32); m_=np.zeros((h,w),np.uint8); p=np.array([pt(M,*v) for v in q])
            if p[:,0].max()<0 or p[:,0].min()>w or p[:,1].max()<0 or p[:,1].min()>h: continue
            cv2.fillConvexPoly(m_,np.round(p*16).astype(np.int32),255,cv2.LINE_AA,4)
            for u in under:
                uk,ux,uy,uw,uh,ur,_=ITEMS[u]; cv2.fillConvexPoly(m_,np.round(np.array([pt(M,*loc(u,a*uw/2,b*uh/2)) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))])*16).astype(np.int32),0,cv2.LINE_AA,4)
            sw=np.linalg.norm(p[1]-p[0]); g=np.asarray(g,np.float32)
            while g.shape[1]>2.2*sw and g.shape[1]>64: g=cv2.resize(g,(g.shape[1]//2,g.shape[0]//2),interpolation=cv2.INTER_AREA)
            gh,gw=g.shape[:2]; T=cv2.getPerspectiveTransform(np.array([(0,0),(gw,0),(gw,gh),(0,gh)],np.float32),p.astype(np.float32)); G=cv2.warpPerspective(g,T,(w,h),flags=cv2.INTER_CUBIC if sw>gw else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); np.maximum(G,0,out=G)
            sh=P.mean(2,keepdims=True)/0.80; al=m_[...,None].astype(np.float32)/255; o=o*(1-al)+al*(G*(sh*f*(0.55+0.45*WARM)*1.15+glow)+0.012*sh*f)
        for it in inks:
            n,u,v,ro,D,sc,a,col,wd=it
            if a<=0: continue
            if isinstance(D,np.ndarray):
                kx,cx,cy,_,_,r,_=ITEMS[n] if n else (0,u,v,0,0,0,0); x,y=loc(n,u,v) if n else (u,v); an=math.radians((r if n else 0)+ro); dh,dw=D.shape[:2]; S=np.array([[math.cos(an)*sc/2,-math.sin(an)*sc/2,x],[math.sin(an)*sc/2,math.cos(an)*sc/2,y],[0,0,1]])@np.array([[1,0,-dw/2],[0,1,-dh/2],[0,0,1.0]]); al=D[...,3].astype(np.float32)/255
                if a<1: al=al*np.clip((a*(dw+80)-np.arange(dw,dtype=np.float32))/60,0,1)[None]
                qs=z*sc/2
                while qs<0.5 and min(al.shape)>8: al=cv2.resize(al,(al.shape[1]//2,al.shape[0]//2),interpolation=cv2.INTER_AREA); S=S@np.diag([2,2,1.0]); qs*=2
                m=cv2.warpPerspective(al,M@S,(w,h),flags=cv2.INTER_LINEAR)[...,None]; cl=dec(np.array(D[0,0,:3])[None])[0]
            else:
                m=np.zeros((h,w),np.float32); m8=np.zeros((h,w),np.uint8); tot=len(D)
                for i,st in enumerate(D):
                    e=min(1,max(0,a*tot-i)); nn=int(len(st)*e)
                    if nn<2: continue
                    pp=np.array([pt(M,*(loc(n,u+x,v+y) if n else (u+x,v+y))) for x,y in st[:nn]]); cv2.polylines(m8,[np.round(pp*16).astype(np.int32)],False,255,max(1,int(round(wd*z))),cv2.LINE_AA,4)
                m=m8[...,None].astype(np.float32)/255*0.93; cl=dec(np.array(col)[None])[0]
            o=o*(1-m)+m*cl*(f*WARM*1.05+0.06)
        if threads:
            B=np.zeros((h,w),np.uint8); X1=np.zeros((h,w),np.uint8); X2=np.zeros((h,w),np.uint8); tw=max(1,int(round(11*z))); hi=max(1,int(round(4*z)))
            for x0,y0,x1,y1,a in threads:
                if a<=0: continue
                x1,y1=x0+(x1-x0)*a,y0+(y1-y0)*a; I=lambda *q:tuple(int(round(v*16)) for v in pt(M,*q)); cv2.line(B,I(x0+10,y0+10),I(x1+26,y1+26),255,max(1,int(round(15*z))),cv2.LINE_AA,4); cv2.line(X1,I(x0,y0),I(x1,y1),255,tw,cv2.LINE_AA,4); cv2.line(X2,I(x0-2,y0-2),I(x1-2,y1-2),255,hi,cv2.LINE_AA,4)
                if z>0.6:
                    ln=math.hypot(x1-x0,y1-y0); nx,ny=(x1-x0)/max(ln,1),(y1-y0)/max(ln,1)
                    for d_ in np.arange(6,ln-6,13.0):
                        qx,qy=x0+nx*d_,y0+ny*d_; q=pt(M,qx,qy)
                        if -20<q[0]<w+20 and -20<q[1]<h+20: cv2.line(X2,I(qx-nx*4-ny*5,qy-ny*4+nx*5),I(qx+nx*4+ny*5,qy+ny*4-nx*5),70,max(1,int(2.6*z)),cv2.LINE_AA,4)
            o*=1-0.62*cv2.GaussianBlur(B,(0,0),max(0.6,5*z))[...,None].astype(np.float32)/255; a1=X1[...,None].astype(np.float32)/255; a2=X2[...,None].astype(np.float32)/255; lt=f*WARM*1.15+0.05; o=o*(1-a1)+a1*lt*(np.array((0.55,0.085,0.012),np.float32)*(1-a2)+np.array((1.0,0.27,0.05),np.float32)*a2)
        for D,x,y,ro,sc,up in sprites:                          # a sheet that falls on the wall: up 1 -> 0
            sc_=sc*(1+0.55*up); an=math.radians(ro); dh,dw=D.shape[:2]; S=np.array([[math.cos(an)*sc_,-math.sin(an)*sc_,x],[math.sin(an)*sc_,math.cos(an)*sc_,y],[0,0,1]])@np.array([[1,0,-dw/2],[0,1,-dh/2],[0,0,1.0]]); fl=cv2.INTER_AREA if z*sc_<0.7 else cv2.INTER_LINEAR
            a=cv2.warpPerspective(D[...,3:].astype(np.float32),M@S,(w,h),flags=fl); a=a[...,None] if a.ndim==2 else a; C=cv2.warpPerspective(D[...,:3].astype(np.float32)*D[...,3:],M@S,(w,h),flags=fl); d_=(16+150*up)*z; sh=cv2.warpAffine(a,np.array([[1,0,d_],[0,1,d_]],np.float32),(w,h)); sh=cv2.GaussianBlur(sh,(0,0),max(1,(8+50*up)*z))[...,None]
            o=o*(1-0.6*sh*(1-0.4*up)); o=o*(1-a)+C*(f*(0.5+0.5*WARM)*1.12+0.10)
        return o
def sprite(path,front=None,pos=None):
    """PNG of board.py sprite -> premultiply-free linear RGBA; front = linear picture put into pos (l,t,w,h) of the sheet, keeping the shading of the paper"""
    a=np.asarray(Image.open(path).convert('RGBA')).astype(np.float32); C,A=dec(a[...,:3]),a[...,3:]/255
    if front is not None: l,t,w,h=pos; g=cv2.resize(np.asarray(front,np.float32),(w,h),interpolation=cv2.INTER_AREA if front.shape[1]>w else cv2.INTER_CUBIC); s=C[t:t+h,l:l+w].mean(2,keepdims=True)/0.80; C[t:t+h,l:l+w]=np.maximum(0,g)*np.clip(s*1.1,0.5,1.4)
    return np.dstack([C,A]).astype(np.float32)
