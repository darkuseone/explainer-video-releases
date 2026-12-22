# l2m22 «Phosphor Vigil» kit: photographed desk stills whose monitor / phone screens were shot as flat blue.
# Linear-light compositing: room = neutral ambient + light map of the screen (extracted from the blue spill of the photo itself)
# x mean colour of the picture on the tube; the picture is mapped on the curved glass through the photographed outline.
import os, functools, math
import numpy as np, cv2
cv2.setNumThreads(1)
B=os.path.dirname(os.path.abspath(__file__))+'/'
SW,SH=1584,2816; W,H=1080,1920; G=2.2
LUT=(np.arange(256)/255.0).astype(np.float32)**G
def dec(u8): return LUT[u8]
def enc(lin): return np.clip(cv2.pow(np.clip(lin,0,1),1/G)*255+0.5,0,255).astype(np.uint8)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def still(name):
    im=cv2.cvtColor(cv2.imread(B+'gen/'+name+'.jpg'),cv2.COLOR_BGR2RGB)
    if im.shape[1]!=SW: im=cv2.resize(im,(SW,SH),interpolation=cv2.INTER_LANCZOS4)
    return im
CLOCK={'desk_night':((1240,2000),(1445,2014),(1445,2100),(1240,2082)),'desk_close':((1172,2025),(1537,2035),(1535,2187),(1172,2170)),
       'desk_morning':((1241,2005),(1445,2020),(1445,2106),(1241,2089)),'desk_phone':((1241,1999),(1445,2011),(1445,2097),(1241,2080))}

def cam(cx,cy,z,rot=0.0):
    """still coords -> frame; the still always covers the frame"""
    s=W/SW*z; hw,hh=W/2/s,H/2/s
    cx=SW/2 if hw>=SW/2 else min(max(cx,hw),SW-hw); cy=SH/2 if hh>=SH/2 else min(max(cy,hh),SH-hh)
    c,s_=math.cos(math.radians(rot))*s,math.sin(math.radians(rot))*s
    return np.array([[c,-s_,W/2-c*cx+s_*cy],[s_,c,H/2-s_*cx-c*cy]],np.float32)
def warp(a,M,interp=cv2.INTER_LINEAR,border=cv2.BORDER_REPLICATE):
    if M[0,0]<0.75: interp=cv2.INTER_LINEAR
    return cv2.warpAffine(a,M,(W,H),flags=interp,borderMode=border)

class Still:
    def __init__(s,name,min_area=3000,merge_phone=False,warm=True):
        a=dec(still(name))
        if merge_phone:                      # the phone of desk_phone placed on the same desk (stills are pixel-aligned)
            p=dec(still('desk_phone')); m=np.zeros((SH,SW),np.float32); cv2.rectangle(m,(618,1968),(1000,2158),1,-1); m=cv2.GaussianBlur(m,(0,0),7)
            a=a*(1-m[...,None])+p*m[...,None]
        s.name=name
        R,Gc,Bc=a[...,0],a[...,1],a[...,2]
        k=ss(0.10,0.42,Bc-np.maximum(R,Gc)*1.0)                         # screen key
        mk=(k>0.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(mk)
        ids=[i for i in range(1,n) if st[i,4]>min_area and st[i,4]/(st[i,2]*st[i,3])>0.85 and st[i,1]<2200]   # reflections on the desk are not screens
        ids.sort(key=lambda i:-st[i,4]); s.scr=[]
        gl=np.maximum(0,Bc-0.80*R-0.004)                                 # blue spill = the light of the screen on the room
        inside=np.zeros((SH,SW),np.float32)
        for i in ids[:2]:
            x,y,w,h=st[i,:4]; p=10; x0,y0,x1,y1=x-p,y-p,x+w+p,y+h+p
            own=cv2.dilate((l[y0:y1,x0:x1]==i).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32)
            kk=np.clip(k[y0:y1,x0:x1]*own,0,1); kk=cv2.GaussianBlur(kk,(0,0),0.9)
            s.scr.append(dict(box=(x0,y0,x1,y1),key=kk,uv=s._uv(kk>0.5)))
            inside[y0:y1,x0:x1]=np.maximum(inside[y0:y1,x0:x1],cv2.dilate(kk,np.ones((5,5),np.uint8)))
        s.base=np.dstack([R,np.minimum(np.maximum(0,Gc-0.10*gl),R*1.0+0.001) if warm else np.maximum(0,Gc-0.10*gl),np.minimum(Bc,0.80*R+0.004)])*(1-inside[...,None])
        gl=gl*(1-inside)
        # dim spill is quantised in the jpeg: rebuild it as smooth irradiance x surface texture, keep the sharp map where light is strong
        nb=cv2.GaussianBlur(1-inside,(0,0),22)+1e-3; lum=s.base[...,0]+0.004
        smooth=cv2.GaussianBlur(gl,(0,0),22)/nb*np.clip(lum/(cv2.GaussianBlur(lum,(0,0),22)+1e-4),0.35,2.2)
        k2=ss(0.012,0.060,cv2.GaussianBlur(gl,(0,0),5)); s.glow=((smooth*(1-k2)+cv2.GaussianBlur(gl,(0,0),0.8)*k2)*(1-inside)).astype(np.float32)
        g=s.base; n=g.mean(2,keepdims=True); s.glow2=None if not merge_phone else Still('desk_phone').glow
        s.base=(g*0.85+n*0.15*np.array([1.05,1.0,0.92],np.float32)).astype(np.float32)
    @staticmethod
    def _uv(m):
        h,w=m.shape; ys=np.where(m.sum(1)>w*0.5)[0]; xs=np.where(m.sum(0)>h*0.5)[0]
        ys=ys[int(len(ys)*.06):int(len(ys)*.94)]; xs=xs[int(len(xs)*.06):int(len(xs)*.94)]
        L=np.polyfit(ys,[np.argmax(m[y]) for y in ys],2); R=np.polyfit(ys,[w-1-np.argmax(m[y][::-1]) for y in ys],2)
        T=np.polyfit(xs,[np.argmax(m[:,x]) for x in xs],2); Bo=np.polyfit(xs,[h-1-np.argmax(m[:,x][::-1]) for x in xs],2)
        Y,X=np.mgrid[0:h,0:w].astype(np.float32)
        l,r,t,b=np.polyval(L,Y),np.polyval(R,Y),np.polyval(T,X),np.polyval(Bo,X)
        return ((X-l)/(r-l)).astype(np.float32),((Y-t)/(b-t)).astype(np.float32)

SATT=1.6      # the bounce light is a little more saturated than the mean of the picture
def tube(content,uv,t,power=1.0,crt=True,zoom=1.0):
    """content uint8 RGB -> linear picture on the glass (box size). power: 1 on .. 0 off (collapse to a line, a dot, nothing)"""
    u,v=uv; ch,cw=content.shape[:2]; lin=dec(content)
    gain=1.0
    if power<1:
        p=1-power                                                       # 0..1 progress of the switch-off
        sy=max(0.004,1-min(1,p/0.38)**0.7); sx=1.0 if p<0.38 else max(0.004,1-((p-0.38)/0.42)**0.6 if p<0.80 else 0.004)
        gain=(1+7*min(1,p/0.38)) if p<0.80 else 8*max(0,1-(p-0.80)/0.20)
        uu=(u-0.5)/sx+0.5; vv=(v-0.5)/sy+0.5
    else: uu,vv=u,v
    d=1.0
    ks=max(1,int(cw/max(1,u.shape[1])*0.8))
    if ks>1: lin=cv2.blur(lin,(ks,ks))
    out=cv2.remap(lin,(uu*(cw-1)).astype(np.float32),(vv*(ch-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if power>=1 else cv2.BORDER_CONSTANT)
    if power<1:
        mean=lin.mean((0,1))+0.03; k=min(1,(1-power)/0.38)
        inside=((uu>0)&(uu<1)&(vv>0)&(vv<1)).astype(np.float32)[...,None]
        out=out*(1-k*0.75)+inside*np.array([0.78,0.90,1.0],np.float32)*0.45*k
        out=cv2.GaussianBlur(out,(0,0),1.6*k+0.01) if k>0.05 else out
    r2=((u-0.5)*2)**2+((v-0.5)*2)**2
    if crt:
        out=out*(1.06-0.30*np.clip(r2/2,0,1)**1.4)[...,None]             # tube shading
        lines=262; amp=0.11*min(1.0,max(0.0,(u.shape[0]*zoom*0.68/lines-1.6)/1.2))
        if amp>0.005: out=out*(1-amp+amp*np.cos(2*np.pi*lines*v))[...,None]
        roll=np.exp(-(((v-(t*0.21)%1.3+0.15))/0.10)**2)*0.05; out=out*(1+roll)[...,None]
        out=out*np.array([0.97,1.0,1.10],np.float32)
    return out*gain

_AM={}
def amb_map(tint):
    """night ambient: a little cold light from the window on the left, warm dusk on the right; tuple tint = flat"""
    if tint!='night': return np.array(tint,np.float32)
    if 'n' not in _AM:
        x=ss(0.02,0.80,np.linspace(0,1,W))[None,:,None]; y=np.linspace(0,1,H)[:,None,None]
        _AM['n']=(np.array((0.66,0.98,1.62))*1.45*(1-x)*(1.12-0.35*y)+np.array((1.05,0.98,0.92))*x).astype(np.float32)
    return _AM['n']
def compose(S,M,screens,amb=0.62,glow=5.0,t=0.0,bloom=0.20,extra_light=None,amb_tint=(1.06,0.99,0.88)):
    """screens: list of (content_uint8, power, gain, crt) for S.scr in order; returns linear frame float32"""
    base=warp(S.base,M); gl=warp(S.glow,M); out=base*(amb_map(amb_tint)*amb)
    tint=np.zeros(3,np.float32)
    for q,sc in zip(screens,S.scr):
        if q is None: continue
        content,power,gain,crt=q; x0,y0,x1,y1=sc['box']; key=sc['key'][...,None]
        z=M[0,0]/0.6818; pic=tube(content,sc['uv'],t,power,crt,z)*gain
        fl=1+0.012*math.sin(t*51.0)+0.010*math.sin(t*17.3) if crt else 1.0
        pic=pic*fl
        glass=np.array([0.0035,0.0038,0.0045],np.float32)*(1.2-sc['uv'][1][...,None])          # unlit glass is not pure black
        Mp=M.copy(); Mp[:,2]+=M[:,:2]@np.array([x0,y0],np.float32)
        P=cv2.warpAffine(np.dstack([(pic+glass)*key,key[...,0]]).astype(np.float32),Mp,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        mean=(pic*key).sum((0,1))/key.sum(); 
        sel=(sc is S.scr[0]) or len([x for x in screens if x is not None])==1
        out=out*(1-P[...,3:4])+P[...,:3]
        lum=mean.mean(); mt=np.maximum(0,lum+(mean-lum)*SATT)
        if sel or S.glow2 is None: tint+=mt*glow
        else: out+=warp(S.glow2,M)[...,None]*(mt*glow*0.30)
        if bloom>0:
            sm=cv2.resize(P[...,:3],(W//8,H//8),interpolation=cv2.INTER_AREA)
            b1=cv2.GaussianBlur(sm,(0,0),3.0); b2=cv2.GaussianBlur(sm,(0,0),16.0)
            out+=cv2.resize(b1*0.55+b2*0.9,(W,H),interpolation=cv2.INTER_LINEAR)*bloom
    out+=gl[...,None]*tint
    if extra_light is not None: out+=extra_light
    return out

def clock_layer(S_name,M,rgba):
    """rgba uint8 image of the display (any size) -> linear additive light in frame space, with a small halo"""
    q=np.array(CLOCK[S_name],np.float32); h,w=rgba.shape[:2]
    P=cv2.getPerspectiveTransform(np.array([(0,0),(w,0),(w,h),(0,h)],np.float32),q); M3=np.vstack([M,[0,0,1]])@P
    lin=dec(rgba[...,:3])*(rgba[...,3:4]/255.0).astype(np.float32)
    k=max(1,int(1/ max(1e-3,M[0,0]*(q[1,0]-q[0,0])/w)*0.7))
    if k>1: lin=cv2.blur(lin,(k,k))
    L=cv2.warpPerspective(lin.astype(np.float32),M3,(W,H),flags=cv2.INTER_LINEAR)
    sm=cv2.resize(L,(W//8,H//8),interpolation=cv2.INTER_AREA); hal=cv2.GaussianBlur(sm,(0,0),2.2)*0.6+cv2.GaussianBlur(sm,(0,0),12)*1.5
    return L*1.25+cv2.resize(hal,(W,H),interpolation=cv2.INTER_LINEAR)
