"""One locked frame: the square of Giran with a sitting dwarf; around him days, seasons and years go by. All layers come from one real clip (pack.py), nothing is generated.
frame(**state) -> linear RGB 1080x1920. State: ph 0..1 time of day (0 midnight, .5 noon), snow 0..1, rain 0..1, sell 0..1 (small sellers), me 0..1 / bro 0..1 (left / right dwarf), age 0..1 (dust, web), t seconds (idle animation, clouds), walk [(name, x, y_feet, dir, seed, a)], lapse 0..1 (light runs over the wall)."""
import os,math,functools
import numpy as np,cv2
W,H=1080,1920; D_=os.path.dirname(os.path.abspath(__file__))+'/'; Q=W/1152
def dec(a): a=np.asarray(a,np.float32)/255; return np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4).astype(np.float32)
def rd(p,f=cv2.IMREAD_COLOR): return cv2.imread(D_+p,f)
rs=lambda a,w,h: cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
CL=dec(rs(rd('clean.png')[...,::-1],W,H)); FU=dec(rs(rd('full.png')[...,::-1],W,H)); SE=rs(rd('sell.png',0),W,H).astype(np.float32)[...,None]/255
_y,_x=np.mgrid[0:H,0:W].astype(np.float32)
def noise(sd,cells,oct_=3):
    r=np.random.RandomState(sd); o=np.zeros((H,W),np.float32); k=0.55
    for i in range(oct_): c=cells*2**i; o+=cv2.resize(r.rand(int(c*H/W)+2,c+2).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*k; k*=0.5
    return (o-o.min())/(o.max()-o.min())
N1,N2=noise(1,10),noise(2,46)
def ground(n,k):                                                                              # the same noise laid down on the square, in perspective
    Z=900/np.maximum(_y-745,12); u=((_x-540)*Z*k/900*W+7*W+300)%(2*W); q=(Z*k*H*0.55)%(2*H); return cv2.remap(n,(W-1-np.abs(u-W+0.5)).astype(np.float32),(H-1-np.abs(q-H+0.5)).astype(np.float32),cv2.INTER_LINEAR)
GN1,GN2=ground(N1,0.55),ground(N2,0.8)
# ---- masks of the place
_b=cv2.GaussianBlur(CL,(0,0),0.8); _h=((_b[...,2]>_b[...,1]*1.55)&(_y<262)).astype(np.uint8); _h=cv2.dilate(cv2.morphologyEx(_h,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),np.ones((41,41),np.uint8)); _soft=np.clip((_b[...,2]/(_b[...,1]+0.004)-1.0)/0.75,0,1)*np.clip(_b[...,2]/0.12,0,1); SKY=(_soft*(_h>0)*(_y<262))[...,None].astype(np.float32)
def poly(p,f=2.0): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(p)*Q)],1); return cv2.GaussianBlur(m.astype(np.float32),(0,0),f)
ROOF=np.clip(poly([(0,240),(638,196),(638,298),(0,345)])+poly([(800,180),(1152,150),(1152,290),(790,310)])+poly([(652,125),(750,44),(858,125)]),0,1); LEDGE=sum(poly([(x0,y0),(x1,y1),(x1,y1+h),(x0,y0+h)],1.2) for x0,y0,x1,y1,h in ((0,488,630,452,9),(806,440,1152,462,9),(0,545,632,538,12),(806,520,1152,532,12),(636,132,864,132,8),(388,576,514,576,9),(633,500,806,500,8),(384,768,518,768,8),(0,798,1152,798,7)))
GRD=np.clip((_y-797)/6,0,1); _l=(CL.mean(2,keepdims=True)); CL,FU=[a*(1-0.42*GRD[...,None])+a.mean(2,keepdims=True)*np.array((0.98,1.0,1.02),np.float32)*0.42*GRD[...,None] for a in (CL,FU)]
REL=np.clip(_l[...,0]/np.maximum(cv2.GaussianBlur(_l[...,0],(0,0),40),1e-3),0.3,1.9); TREE=np.clip((_b[...,1]>_b[...,2]*1.15).astype(np.float32)*(_y<240)*(_x<600),0,1)*(1-SKY[...,0])
SNM=np.clip(ROOF*np.clip(1.25-0.5*N2,0,1)+LEDGE+TREE*0.62*np.clip((cv2.GaussianBlur(_b[...,1],(0,0),2)-_b[...,1])*-60+0.35,0,1),0,1)
FAR=np.clip((_y-797)/500,0,1)
# ---- dwarfs
def pack(n,x,y):
    F=[]; k=0
    while os.path.exists(D_+f'{n}/{k:02d}.webp'):
        a=rd(f'{n}/{k:02d}.webp',cv2.IMREAD_UNCHANGED); w,h=int(round(a.shape[1]*Q)),int(round(a.shape[0]*Q)); a=rs(a,w,h); F.append((dec(a[...,2::-1]),a[...,3].astype(np.float32)/255)); k+=1
    return F,int(round(x*Q)),int(round(y*Q))
@functools.lru_cache(None)
def dw(n): return pack(n,*{'L':(0,784),'R':(740,712)}[n])
def idle(n,t):
    F,x,y=dw(n); p=(t*30/{'L':89.12,'R':40.83}[n])%1*len(F); i=int(p); k=p-i; a,b=F[i%len(F)],F[(i+1)%len(F)]; return a[0]*(1-k)+b[0]*k,a[1]*(1-k)+b[1]*k,x,y
@functools.lru_cache(maxsize=80)
def top(n,i,s):
    """snow that lies on everything that looks up: the upper edge of the figure"""
    F,x,y=dw(n); m=F[i][1]; h=int(4+24*s); o=np.zeros_like(m); 
    sh=np.zeros_like(m); sh[h:]=m[:-h]; o=np.clip(m-sh,0,1); r=np.random.RandomState(7).rand(m.shape[0]//7+2,m.shape[1]//7+2).astype(np.float32); r=cv2.resize(r,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC); q=np.random.RandomState(5).rand(*m.shape).astype(np.float32); o=cv2.GaussianBlur(o,(0,0),2.2)*np.clip(r*1.5+0.10,0,1)*(0.86+0.14*q); e=np.zeros_like(m); e[:-1]=m[1:]; return np.clip(cv2.GaussianBlur(o,(0,0),1.0)*1.5,0,1)*m
@functools.lru_cache(None)
def walkers():
    o={}
    for n in ('red','girl','dw'):
        z=np.load(D_+f'w_{n}.npz')['a']; o[n]=[(dec(a[...,2::-1]),a[...,3].astype(np.float32)/255) for a in z]
    return o
WK={'red':(0.86,1.25),'girl':(0.95,1.0),'dw':(0.66,1.2)}                    # height of a figure against a human, own brightness
# ---- light of the day: gain over the night plate
_P=np.array([0,0.20,0.25,0.31,0.5,0.69,0.76,0.82,1.0]); _G=np.array([(1.5,1.5,1.7),(1.5,1.5,1.7),(3.6,2.5,2.2),(6.6,5.0,3.9),(8.2,6.8,5.4),(8.0,5.7,3.9),(5.6,2.9,1.9),(1.8,1.6,1.7),(1.5,1.5,1.7)]); _S0=np.array([(.004,.007,.022),(.005,.009,.028),(.10,.07,.13),(.17,.32,.58),(.13,.33,.72),(.20,.33,.55),(.16,.09,.16),(.007,.009,.03),(.004,.007,.022)]); _S1=np.array([(.010,.016,.045),(.014,.02,.05),(.95,.42,.20),(.75,.72,.70),(.50,.68,.92),(.95,.70,.42),(1.05,.34,.10),(.03,.02,.05),(.010,.016,.045)])
ip=lambda T,p: np.array([np.interp(p,_P,T[:,i]) for i in range(3)],np.float32)
def day(p): return float(np.clip((math.sin((p-0.25)*2*math.pi)+0.12)*2.2,0,1))
def relight(a,g,sh): return a*g*sh
def frame(ph=0.5,snow=0.0,rain=0.0,sell=1.0,me=1.0,bro=0.0,age=0.0,t=0.0,walk=(),lapse=0.0,over=0.0,sun=1.0,flash=0.0,sq=1.0):
    """over: clouds; sq: vertical squash of the dwarf when he sits down"""
    p=ph%1.0; over=max(over,0.8*rain,0.75*snow); g=ip(_G,p); d=day(p); gr=g.mean(); g=(g*(1-0.55*over)+gr*np.array((0.92,1.0,1.10),np.float32)*0.55*over)*(1-0.42*over*d)
    # shadow of the houses opposite walks over the square while the day goes
    if d>0 and over<0.7:
        c=(p-0.5)*2.6; e=(_x-540)/760-c*1.25+(_y-1000)/2100; lit=np.clip(0.5+e*(-1 if c>0 else 1)*3.0+0.5,0,1); k=d*(1-over)*sun*min(1,abs(c)*1.9); sh=(1-0.62*k*(1-lit))[...,None]*(1+0.16*d*(1-over))
    else: sh=1.0
    f=CL*(1-SE*sell)+FU*SE*sell if sell>0 else CL
    if age>0: l=f.mean(2,keepdims=True); f=f*(1-0.25*age)+l*0.25*age
    f=f*g*sh
    if rain>0: f=f*(1-0.30*rain*GRD[...,None])+(GRD*FAR*0.0+GRD*np.clip(GN1*2.4-1.1,0,1)*(1.25-0.5*FAR))[...,None]*rain*g*0.030*np.array((0.75,0.95,1.2),np.float32)
    if snow>0:
        gc=np.clip((snow*1.32-GN1*0.62-GN2*0.22-0.20*np.clip(REL-0.8,0,1))/0.22,0,1)*GRD*0.96; m=np.clip(np.maximum(SNM*min(1,snow*2.2),gc),0,1)[...,None]*(1-SKY); f=f*(1-m)+m*np.array((0.104,0.125,0.158),np.float32)*g*sh*np.where(GRD>0.5,(0.62+0.30*GN2+0.22*GN1)*np.clip(0.80+0.22*REL,0.6,1.2),0.80+0.35*N2)[...,None]
    # sky
    v_=np.clip(_y/250,0,1)[...,None]; s=ip(_S0,p)*(1-v_)+ip(_S1,p)*v_; sx=-60+1240*np.clip((p-0.25)/0.5,-0.3,1.3) if 0.2<p<0.8 else -999; sy=210-185*math.sin(min(1,max(0,(p-0.25)/0.5))*math.pi)
    if sx>-900: r=np.hypot(_x-sx,_y-sy); s=s+((np.exp(-(r/120)**2)*0.9+np.clip((44-r)/3,0,1)*5)*(1-over))[...,None]*np.array((1,0.72,0.42),np.float32)*d
    else: q=((p+0.25)%1)/0.5; r=np.hypot(_x-(-40+1200*q),_y-(200-160*math.sin(min(1,max(0,q))*math.pi))); s=s+(np.clip((26-r)/2,0,1)*0.75+np.exp(-(r/70)**2)*0.06)[...,None]*np.array((1,.95,.85),np.float32)*(1-over); s=s+((N2>0.93)*(N1>0.4)*0.10)[...,None]*(1-over)
    c_=np.roll(N1,int(t*(26+620*lapse))%W,1)*0.6+np.roll(N2,int(t*(40+900*lapse))%W,1)*0.4; c_=np.clip((c_-0.52+0.40*over)*3.2,0,1)[...,None]; s=s*(1-0.75*over)+(s.mean()*np.array((0.80,0.88,1.0),np.float32)*(0.55+0.5*c_))*0.75*over; s=s*(1-c_*0.75*(1-0.7*over))+c_*0.75*(1-0.7*over)*(ip(_S1,p)*0.55+0.25*d*(1-0.5*over)+0.004); f=f*(1-SKY)+s*SKY
    W_=sorted(walk,key=lambda q:q[2]); back=[q for q in W_ if q[2]<1560]; front=[q for q in W_ if q[2]>=1560]; gd=ip(_G,0.5)
    for q in back: man(f,q,g,sh,t)
    if bro>0: figure(f,'R',bro,g,sh,snow,age*0.0,t,1.0)
    if me>0: figure(f,'L',me,g,sh,snow,age,t,sq)
    for q in front: man(f,q,g*0.35,1.0,t,1)
    if rain>0: f=f+streaks(t)[...,None]*rain*(0.05+0.10*d+0.03)*np.array((.85,.95,1.1),np.float32)
    if snow>0.03: f=flakes(f,t,snow,0.10+0.62*d,lapse)
    if flash>0: f=f*(1+2.2*flash)+0.05*flash
    return np.maximum(0,f)
def figure(f,n,a,g,sh,snow,age,t,sq):
    c,m,x,y=idle(n,t); h,w=m.shape
    if n=='L':      # the shadow under him: what the plate had there
        e=np.exp(-(((_x-300)/400)**2+((_y-1610)/110)**2)**1.3)*0.80*a; f*=(1-e)[...,None]
    else: e=np.exp(-(((_x-920)/240)**2+((_y-1500)/80)**2)**1.3)*0.70*a; f*=(1-e)[...,None]
    c=c*np.array((1.10,1.0,0.84),np.float32)                                            # the plate was lit by the moon
    if age>0: l=c.mean(2,keepdims=True); c=c*(1-0.55*age)+(l*0.75+0.018)*np.array((1.0,0.93,0.80),np.float32)*0.55*age
    if snow>0.12: i=int((t*30/{'L':89.12,'R':40.83}[n])%1*len(dw(n)[0]))%len(dw(n)[0]); s=top(n,i,round(min(1,snow),1))[...,None]*min(1,snow*1.6); c=c*(1-s)+s*np.array((0.125,0.135,0.155),np.float32)
    if abs(sq-1)>0.002: M=np.array([[2-sq if sq<1 else 1/sq,0,0],[0,sq,h*(1-sq)]],np.float32); M[0,2]=w*0.4*(1-M[0,0]); c=cv2.warpAffine(c,M,(w,h),borderMode=cv2.BORDER_REPLICATE); m=cv2.warpAffine(m,M,(w,h))
    k=(m*a)[...,None]; s_=sh if isinstance(sh,float) else sh[y:y+h,x:x+w]; R=f[y:y+h,x:x+w]; hh,ww=R.shape[:2]; k=k[:hh,:ww]; R*=(1-k); R+=c[:hh,:ww]*g*(s_ if isinstance(s_,float) else s_*0.6+0.4)*1.08*k
def man(f,q,g,sh,t,near=0):
    """(name, x, y_feet, dir, seed, a[, speed px per frame])"""
    n,x,y,di,sd,a=q[:6]; v=q[6] if len(q)>6 else 0; L=walkers()[n]; c,m=L[int(t*7+sd)%len(L)]; hm,br=WK[n]; hh=int((y-745)/(1600-745)*1010*hm)
    if hh<20: return
    k=hh/m.shape[0]; w=max(8,int(m.shape[1]*k)); c,m=[cv2.resize(z,(w,hh),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR) for z in (c,m)]
    if di<0: c,m=c[:,::-1],m[:,::-1]
    rx,ry=int(w*0.62),max(4,int(hh*0.075)); X0,X1,Y0,Y1=max(0,int(x-rx*2)),min(W,int(x+rx*2)),max(0,int(y-hh*0.02-ry*2)),min(H,int(y+ry*2))
    if X1>X0 and Y1>Y0 and not near: f[Y0:Y1,X0:X1]*=(1-0.62*a*np.exp(-((_x[Y0:Y1,X0:X1]-x)/rx)**2*1.6-((_y[Y0:Y1,X0:X1]-y+hh*0.02)/ry)**2))[...,None]
    b=int(abs(v)); p=b//2+4
    c=cv2.copyMakeBorder(c*m[...,None],0,0,p,p,cv2.BORDER_CONSTANT); m=cv2.copyMakeBorder(m,0,0,p,p,cv2.BORDER_CONSTANT)
    if b>2: c,m=cv2.blur(c,(b,1+near*9)),cv2.blur(m,(b,1+near*9))
    x0,y0=int(x-m.shape[1]/2),int(y-hh); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+m.shape[1]),min(H,y0+hh)
    if X1<=X0 or Y1<=Y0: return
    s=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0)); R=f[Y0:Y1,X0:X1]; R*=(1-(m[s]*a)[...,None]); R+=c[s]*a*g*0.115*br*(1.0 if isinstance(sh,float) else 0.85)
@functools.lru_cache(None)
def _st():
    r=np.random.RandomState(3); o=np.zeros((H*2,W),np.float32)
    for i in range(900): x,y,l=r.randint(-60,W),r.randint(0,H*2),r.randint(60,170); cv2.line(o,(x,y),(x+l//9,y+l),float(r.uniform(.25,1)),int(r.choice((1,1,1,2))),cv2.LINE_AA)
    return cv2.GaussianBlur(o,(0,0),0.7)
def streaks(t): y=int(H-(t*3300)%H); a=_st(); return np.roll(a,-y,0)[:H]
@functools.lru_cache(None)
def _fl():
    r=np.random.RandomState(8); O=[]
    for n,s0,s1 in ((900,1.2,2.4),(330,2.6,5.0),(60,8,17)):
        o=np.zeros((H,W),np.float32)
        for i in range(n): cv2.circle(o,(int(r.randint(W)*8),int(r.randint(H)*8)),int(r.uniform(s0,s1)*8),float(r.uniform(.45,1)),-1,cv2.LINE_AA,3)
        O.append(cv2.GaussianBlur(o,(0,0),0.6+s1*0.22))
    return O
def flakes(f,t,s,k,lapse=0):
    for i,(o,v,u) in enumerate(zip(_fl(),(190,330,620),(24,-40,70))): q=np.roll(o,(int(t*v*(1+1.6*lapse))%H,int(t*u+26*math.sin(t*1.1+i))%W),(0,1)); a=np.clip(q*(0.9,0.85,0.42)[i]*min(1,s*1.6),0,1)[...,None]; f=f*(1-a)+a*k*np.array((.92,.97,1.05),np.float32)
    return f
