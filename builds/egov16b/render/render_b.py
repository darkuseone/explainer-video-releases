#!/usr/bin/env python3
"""egov16b — full visual rebuild (lab-dossier + liquid-glass + DNA code + board).
Content time T = i/25 - LEAD. Frames 0..2 = cover."""
import os,sys,json,math,random
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageOps
ROOT='/workspace/scipop/egovirus/';B=ROOT+'b/';FT=B+'foot/'
W,H,FPS=1080,1920,25;COVER_N=3;LEAD=COVER_N/FPS
VO_DUR=75.583;TAIL=0.45;NF=COVER_N+int(math.ceil((VO_DUR+TAIL)*FPS))
VOID=(14,15,18);PAPER=(243,239,230);GOLD=(228,179,90);TEAL=(63,206,194);RED=(232,58,64);INK=(16,17,21);STEEL=(150,158,168);MAG=(236,72,128)
FG='/usr/share/fonts/truetype/sand-box/google/'
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def eo(x):x=clamp(x);return 1-(1-x)**3
def eio(x):x=clamp(x);return 3*x*x-2*x**3
def eback(x):x=clamp(x);c=1.6;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,p):return a+(b-a)*p
def win(T,a,z,fi=.35,fo=.3):
    """alpha envelope for element alive in [a,z]"""
    if T<a or T>z+fo:return 0.
    return eo((T-a)/fi)*(1-eo((T-z)/fo) if T>z else 1)
@lru_cache(64)
def font(k,s):
    s=max(8,int(round(s)))
    if k=='disp':f=ImageFont.truetype(FG+'Montserrat/Montserrat-VariableFont_wght.ttf',s);f.set_variation_by_axes([900]);return f
    if k=='disp7':f=ImageFont.truetype(FG+'Montserrat/Montserrat-VariableFont_wght.ttf',s);f.set_variation_by_axes([700]);return f
    if k=='cap':f=ImageFont.truetype(FG+'Manrope/Manrope-VariableFont_wght.ttf',s);f.set_variation_by_axes([800]);return f
    if k=='semi':f=ImageFont.truetype(FG+'Manrope/Manrope-VariableFont_wght.ttf',s);f.set_variation_by_axes([600]);return f
    if k=='mono':f=ImageFont.truetype(FG+'JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf',s);f.set_variation_by_axes([600]);return f
    if k=='monob':f=ImageFont.truetype(FG+'JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf',s);f.set_variation_by_axes([800]);return f
    if k=='serif':return ImageFont.truetype(FG+'Old Standard TT/OldStandardTT-Bold.ttf',s)
    raise KeyError(k)
@lru_cache(512)
def txt(s,size,col,k='cap',stroke=0,shadow=True,glow=None,al=255):
    f=font(k,size);bb=f.getbbox(s,stroke_width=stroke);m=max(24,int(size*.35))
    q=Image.new('RGBA',(bb[2]-bb[0]+2*m,bb[3]-bb[1]+2*m));o=(m-bb[0],m-bb[1])
    if glow:
        g=Image.new('RGBA',q.size);ImageDraw.Draw(g).text(o,s,font=f,fill=glow+(170,),stroke_width=stroke+3,stroke_fill=glow+(170,))
        q.alpha_composite(g.filter(ImageFilter.GaussianBlur(size*.18)))
    if shadow:
        sh=Image.new('RGBA',q.size);ImageDraw.Draw(sh).text((o[0],o[1]+max(3,size//18)),s,font=f,fill=(0,0,0,190),stroke_width=stroke+2,stroke_fill=(0,0,0,190))
        q.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(3,size//14))))
    ImageDraw.Draw(q).text(o,s,font=f,fill=col+(al,),stroke_width=stroke,stroke_fill=(8,9,11,255))
    return q
def fitsize(s,k,size,maxw):
    while size>14 and font(k,size).getlength(s)>maxw:size-=2
    return size
def comp(b,q,xy=(0,0)):
    if b.mode=='RGB':b.paste(q,xy,q)
    else:b.alpha_composite(q,xy)
def paste(b,q,x,y,alpha=1.,center=True):
    if alpha<=0.004 or q is None:return
    if alpha<.996:
        q=q.copy();q.putalpha(q.getchannel('A').point(lambda v,a=alpha:int(v*a)))
    if center:x-=q.width/2;y-=q.height/2
    comp(b,q,(int(round(x)),int(round(y)))) if 0<=x and 0<=y and x+q.width<=W and y+q.height<=H else _pclip(b,q,int(round(x)),int(round(y)))
def _pclip(b,q,x,y):
    x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+q.width),min(H,y+q.height)
    if x1<=x0 or y1<=y0:return
    comp(b,q.crop((x0-x,y0-y,x1-x,y1-y)),(x0,y0))
def scaled(q,s):
    if abs(s-1)<.003:return q
    return q.resize((max(1,int(q.width*s)),max(1,int(q.height*s))),Image.BICUBIC)
@lru_cache(64)
def rmask(w,h,r):
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],radius=r,fill=255);return m
@lru_cache(32)
def glowimg(col,r,a):
    y,x=np.mgrid[-r:r,-r:r];d=np.sqrt(x*x+y*y)/r;al=np.clip(1-d,0,1)**2.2*a
    arr=np.zeros((2*r,2*r,4),np.uint8);arr[...,:3]=col;arr[...,3]=(al*255).astype(np.uint8);return Image.fromarray(arr)
# ---------- glass panel (liquid-glass, muse12 style) ----------
def glass(b,x,y,w,h,a=1.,r=34,tint=(255,255,255),edge=TEAL,blur=16,fill=20):
    if a<=0.01:return
    x,y,w,h=int(x),int(y),int(w),int(h)
    x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1-x0<4 or y1-y0<4:return
    sh=Image.new('RGBA',(w+80,h+80));ImageDraw.Draw(sh).rounded_rectangle([40,52,40+w,52+h],radius=r,fill=(0,0,0,int(140*a)))
    paste(b,sh.filter(ImageFilter.GaussianBlur(18)),x-40,y-40,1,center=False)
    reg=b.crop((x0,y0,x1,y1)).filter(ImageFilter.GaussianBlur(blur))
    reg=ImageEnhance.Brightness(reg).enhance(1.12)
    p=Image.new('RGBA',(w,h));p.paste(reg,(x0-x,y0-y))
    ov=Image.new('RGBA',(w,h),tint+(fill,));p.alpha_composite(ov)
    d=ImageDraw.Draw(p)
    # top sheen gradient
    sheen=np.zeros((h,w,4),np.uint8);sheen[...,:3]=255;sheen[...,3]=(np.clip(1-np.linspace(0,1,h)*2.2,0,1)[:,None]*28).astype(np.uint8)
    p.alpha_composite(Image.fromarray(sheen))
    d.rounded_rectangle([0,0,w-1,h-1],radius=r,outline=(255,255,255,70),width=2)
    d.rounded_rectangle([1,1,w-2,h-2],radius=r,outline=edge+(60,),width=1)
    p.putalpha(Image.fromarray((np.array(rmask(w,h,r))*a).astype(np.uint8)))
    comp(b,p.crop((x0-x,y0-y,x1-x,y1-y)),(x0,y0))
def chip(b,s,cx,cy,a,col=PAPER,dot=RED,size=30,k='monob',bg=(16,18,22),bga=200,center=True,edge=None):
    if a<=0.01:return
    f=font(k,size);tw=f.getlength(s);hh=int(size*1.75);ww=int(tw+size*1.4+(size*.9 if dot else 0))
    q=Image.new('RGBA',(ww,hh));d=ImageDraw.Draw(q)
    d.rounded_rectangle([0,0,ww-1,hh-1],radius=hh//2,fill=bg+(bga,),outline=(edge or col)+(110,),width=2)
    x=size*.7
    if dot:d.ellipse([x,hh/2-size*.22,x+size*.44,hh/2+size*.22],fill=dot+(255,));x+=size*.9
    d.text((x,hh/2),s,font=f,fill=col+(255,),anchor='lm')
    paste(b,q,cx if center else cx+ww/2,cy,a)
def kword(b,s,cx,cy,size,col,t0,T,k='disp',glow=None,ghost=True,maxw=960,dur_out=None,out_t=None,stroke=0):
    """kinetic word: scale 0.86->1 back-ease, ghost outline trail, fade"""
    if T<t0:return
    size=fitsize(s,k,size,maxw);p=(T-t0)/.42;a=eo(p)
    if out_t is not None and T>out_t:a*=1-eo((T-out_t)/.28)
    if a<=0:return
    q=txt(s,size,col,k,stroke,True,glow)
    sc=lerp(.86,1.,eback(p))
    if ghost and p<1.6:
        g=txt(s,size,col,k,0,False,None);ga=.35*(1-clamp(p/1.6))
        paste(b,scaled(g,sc*1.06+.06*clamp(p)),cx,cy,ga*a)
    paste(b,scaled(q,sc),cx,cy+18*(1-eo(p)),a)
def stamp(b,s,cx,cy,t0,T,col=RED,size=64,rot=-7,out_t=None):
    if T<t0:return
    p=(T-t0)/.22;a=clamp(p*2)
    if out_t and T>out_t:a*=1-eo((T-out_t)/.25)
    if a<=0:return
    f=font('monob',size);tw=f.getlength(s);ww=int(tw+size*1.1);hh=int(size*1.7)
    q=Image.new('RGBA',(ww+20,hh+20));d=ImageDraw.Draw(q)
    d.rounded_rectangle([10,10,ww+9,hh+9],radius=10,outline=col+(240,),width=max(4,size//11))
    d.rounded_rectangle([18,18,ww+1,hh+1],radius=7,outline=col+(120,),width=2)
    d.text((10+ww/2,10+hh/2),s,font=f,fill=col+(240,),anchor='mm')
    # ink texture
    rng=np.random.default_rng(len(s)*7);arr=np.array(q);holes=rng.random(arr.shape[:2])<.10;arr[...,3][holes]=(arr[...,3][holes]*.35).astype(np.uint8)
    q=Image.fromarray(arr).rotate(rot,expand=True,resample=Image.BICUBIC)
    sc=lerp(1.5,1.,eo(p));paste(b,scaled(q,sc),cx,cy,a)
def counter_val(T,t0,t1,v1,v0=0):return v0+(v1-v0)*eo((T-t0)/(t1-t0)) if T>=t0 else v0
def fmt(v):return f'{int(round(v)):,}'.replace(',','\u2009')
# ---------- timing ----------
LT={x['line']:x for x in json.load(open(B+'vo/line_timing.json'))}
AVW={w['id']:w for w in json.load(open(B+'vo/windows.json'))}
WORDS=[l.split(' ',2) for l in open(B+'qa/asr_words.txt').read().strip().split('\n')]
WORDS=[(float(a),float(z),w) for a,z,w in WORDS]
# ---------- background ----------
rng0=random.Random(16)
BASE=np.zeros((H,W,3),np.float32)
gy=np.linspace(0,1,H)[:,None]
BASE[...,0]=lerp(12,17,gy);BASE[...,1]=lerp(13,18,gy);BASE[...,2]=lerp(17,24,gy)
BASEIM=Image.fromarray(BASE.astype(np.uint8)).convert('RGB')
dg=ImageDraw.Draw(BASEIM,'RGBA')
for x in range(30,W,54):
    for y in range(30,H,54):dg.point((x,y),fill=(40,44,52,255))
PARTS=[dict(x=rng0.uniform(0,W),y=rng0.uniform(0,H),z=rng0.uniform(.25,1),k=rng0.random(),ph=rng0.uniform(0,6.28)) for _ in range(85)]
VIG=None
def vig():
    global VIG
    if VIG is None:
        y,x=np.mgrid[0:H,0:W];d=np.sqrt(((x-W/2)/(W*.62))**2+((y-H/2)/(H*.58))**2);VIG=np.clip(1.08-.42*d**2,.45,1.05).astype(np.float32)[...,None]
    return VIG
NOISE=[np.random.default_rng(i).normal(0,7.5,(H//2,W//2)).astype(np.float32) for i in range(6)]
def theme(T):
    """(c1,c2,alarm)"""
    if 39.6<=T<43.1:return RED,RED,eo((T-39.6)/.4)*(1-eo((T-42.9)/.3))
    if 26.2<=T<32.9:return TEAL,(40,200,120),0
    if 53.2<=T<63.8:return GOLD,RED,0
    return TEAL,RED,0
def background(T):
    b=BASEIM.copy();c1,c2,al=theme(T)
    paste(b,glowimg(c1,760,.30),220+140*math.sin(T*.21),420+160*math.cos(T*.17),1)
    paste(b,glowimg(c2,700,.26+.25*al),880+120*math.cos(T*.19),1500+140*math.sin(T*.23),1)
    paste(b,glowimg(GOLD,420,.12),540+300*math.sin(T*.13+1),1000+260*math.cos(T*.11),1)
    d=ImageDraw.Draw(b,'RGBA')
    for p in PARTS:
        z=p['z'];y=(p['y']-T*(18+50*z))%(H+80)-40;x=p['x']+18*math.sin(T*.6*z+p['ph'])
        col=TEAL if p['k']<.55 else GOLD if p['k']<.8 else RED
        a=int(40+120*z*z);r=1.5+5*z*z
        if p['k']>.9 and z>.6:
            d.ellipse([x-r*3,y-r*2,x+r*3,y+r*2],outline=col+(a,),width=2)
        else:d.ellipse([x-r,y-r,x+r,y+r],fill=col+(a,))
    return b
def post(b,i,alarm=0.):
    a=np.asarray(b.convert('RGB'),np.float32)
    a*=vig()
    n=NOISE[i%6];a+=np.repeat(np.repeat(n,2,0),2,1)[...,None]
    if alarm>0:a[...,0]+=18*alarm;a[...,1:]*=1-.12*alarm
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
# ---------- 3D-ish builds ----------
def fib(n):
    i=np.arange(n)+.5;phi=np.arccos(1-2*i/n);th=math.pi*(1+5**.5)*i
    return np.stack([np.cos(th)*np.sin(phi),np.sin(th)*np.sin(phi),np.cos(phi)],1)
FIB=fib(260);LIGHT=np.array([-.5,-.6,.62]);LIGHT/=np.linalg.norm(LIGHT)
@lru_cache(16)
def vbody(R,col):
    s=2*R+40;y,x=np.mgrid[0:s,0:s].astype(np.float32);x=(x-s/2)/R;y=(y-s/2)/(R*.82)
    r2=x*x+y*y;inside=r2<1;z=np.sqrt(np.clip(1-r2,0,1))
    lam=np.clip(-.5*x-.6*y+.62*z,0,1);rim=np.clip(1-z,0,1)**3
    c=np.array(col,np.float32)/255;rgb=(c*(.25+.75*lam[...,None])+rim[...,None]*.35)*255
    arr=np.zeros((s,s,4),np.uint8);arr[...,:3]=np.clip(rgb,0,255);arr[...,3]=np.where(inside,255,0)
    im=Image.fromarray(arr);g=glowimg(col,int(R*1.35),.55);out=Image.new('RGBA',(int(R*2.7),int(R*2.7)));out.alpha_composite(g,((out.width-g.width)//2,(out.height-g.height)//2));out.alpha_composite(im,((out.width-s)//2,(out.height-s)//2));return out
def virus3d(R,T,col=GOLD,knob=TEAL,spin=.9):
    base=vbody(int(R),col).copy();d=ImageDraw.Draw(base);cx=cy=base.width/2
    a=T*spin;ca,sa=math.cos(a),math.sin(a);b_=.35;cb,sb=math.cos(b_),math.sin(b_)
    P=FIB.copy();x=P[:,0]*ca+P[:,2]*sa;z=-P[:,0]*sa+P[:,2]*ca;y=P[:,1]*cb-z*sb;z=P[:,1]*sb+z*cb
    order=np.argsort(z)
    for j in order:
        if z[j]<-.05:continue
        n=np.array([x[j],y[j],z[j]]);lam=clamp(float(n@LIGHT))
        rr=R*.075*(.55+.45*z[j]);px=cx+x[j]*R*.97;py=cy+y[j]*R*.82*.97
        cc=tuple(int(knob[k]*(.35+.75*lam)+40*lam*lam) for k in range(3))
        d.ellipse([px-rr,py-rr,px+rr,py+rr],fill=tuple(min(255,v) for v in cc)+(255,))
        if lam>.6:d.ellipse([px-rr*.35-rr*.3,py-rr*.35-rr*.3,px-rr*.3+rr*.1,py-rr*.3+rr*.1],fill=(255,255,255,110))
    return base
def helix(b,x0,x1,cy,amp,T,a=1.,n=30,horiz=True):
    if a<=0:return
    lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);pts=[]
    cols=[TEAL,GOLD,RED,PAPER]
    for k in range(n):
        u=k/(n-1);ang=k*.62+T*1.7;x=lerp(x0,x1,u)
        y1=cy+amp*math.cos(ang);z1=math.sin(ang);y2=cy-amp*math.cos(ang);z2=-z1
        da=int(255*a*(.45+.55*(1-abs(z1)*.4)))
        d.line([(x,y1),(x,y2)],fill=cols[k%4]+(int(150*a),),width=6)
        pts+= [(z1,x,y1,TEAL),(z2,x,y2,GOLD)]
    for z,x,y,c in sorted(pts):
        r=7+6*(z+1)/2;aa=int(255*a*(.35+.65*(z+1)/2))
        d.ellipse([x-r,y-r,x+r,y+r],fill=c+(aa,))
    gl=lay.filter(ImageFilter.GaussianBlur(10));comp(b,gl);comp(b,lay)
def globe(b,cx,cy,R,T,a,dots_n):
    if a<=0:return
    lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);rot=T*.45;tilt=.35
    def pr(lat,lon):
        x=math.cos(lat)*math.sin(lon+rot);y=math.sin(lat);z=math.cos(lat)*math.cos(lon+rot)
        y,z=y*math.cos(tilt)-z*math.sin(tilt),y*math.sin(tilt)+z*math.cos(tilt)
        return cx+R*x,cy-R*y,z
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(20,40,48,int(120*a)),outline=TEAL+(int(200*a),),width=3)
    for latd in range(-60,61,30):
        ps=[pr(math.radians(latd),math.radians(l)) for l in range(0,361,8)]
        for p,q in zip(ps,ps[1:]):
            if p[2]>0 and q[2]>0:d.line([p[:2],q[:2]],fill=TEAL+(int(90*a),),width=2)
    for lond in range(0,360,30):
        ps=[pr(math.radians(l),math.radians(lond)) for l in range(-90,91,8)]
        for p,q in zip(ps,ps[1:]):
            if p[2]>0 and q[2]>0:d.line([p[:2],q[:2]],fill=TEAL+(int(90*a),),width=2)
    r=random.Random(3)
    for k in range(dots_n):
        lat=math.asin(r.uniform(-.9,.95));lon=r.uniform(0,6.283);x,y,z=pr(lat,lon)
        if z>0:rr=3+3*z;d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=GOLD+(int(255*a),))
    comp(b,lay.filter(ImageFilter.GaussianBlur(6)));comp(b,lay)
# ---------- footage ----------
FR={k:sorted(os.listdir(FT+'fr_'+k)) for k in ['buf_a','buf_b','amo_p','amo_e','amo_e2']}
@lru_cache(8)
def still(n):return Image.open(FT+n).convert('RGB')
def fframe(k,T,t0):
    L=FR[k];i=min(len(L)-1,max(0,int((T-t0)*FPS)));return Image.open(FT+'fr_'+k+'/'+L[i]).convert('RGB')
def cover_crop(im,w,h,zoom=1.,fx=.5,fy=.5):
    s=max(w/im.width,h/im.height)*zoom;nw,nh=int(im.width*s+1),int(im.height*s+1);im=im.resize((nw,nh),Image.BICUBIC)
    x=int((nw-w)*fx);y=int((nh-h)*fy);return im.crop((x,y,x+w,y+h))
def grade(im,mode=None):
    if mode=='sepia':g=ImageOps.grayscale(im);return ImageOps.colorize(g,(30,20,12),(240,210,160))
    if mode=='red':g=ImageOps.grayscale(im);return ImageOps.colorize(g,(10,4,6),(255,110,100))
    if mode=='teal':g=ImageOps.grayscale(im);return ImageOps.colorize(g,(6,16,20),(170,255,240))
    im=ImageEnhance.Contrast(im).enhance(1.12);return ImageEnhance.Color(im).enhance(1.08)
def fpanel(b,im,cx,cy,w,h,a,T,t0,label=None,lcol=TEAL,zoom=(1.0,1.07),dur=4.,r=30,fx=.5,fy=.5,edge=TEAL,rise=40,circle=False):
    if a<=0.01:return
    z=lerp(zoom[0],zoom[1],eio((T-t0)/dur));p=eo((T-t0)/.45)
    c=cover_crop(im,w,h,z,fx,fy).convert('RGBA')
    m=Image.new('L',(w,h),0)
    if circle:ImageDraw.Draw(m).ellipse([0,0,w-1,h-1],fill=255)
    else:m=rmask(w,h,r).copy()
    c.putalpha(m.point(lambda v,a=a:int(v*a)))
    fr=Image.new('RGBA',(w+60,h+60));dd=ImageDraw.Draw(fr)
    if circle:dd.ellipse([18,26,w+42,h+50],fill=(0,0,0,int(150*a)))
    else:dd.rounded_rectangle([18,30,w+42,h+52],radius=r,fill=(0,0,0,int(150*a)))
    fr=fr.filter(ImageFilter.GaussianBlur(14));fr.alpha_composite(c,(30,30));dd=ImageDraw.Draw(fr)
    if circle:dd.ellipse([28,28,w+31,h+31],outline=edge+(int(220*a),),width=4)
    else:dd.rounded_rectangle([28,28,w+31,h+31],radius=r+2,outline=edge+(int(200*a),),width=3);dd.rounded_rectangle([31,31,w+28,h+28],radius=r,outline=(255,255,255,int(60*a)),width=1)
    paste(b,fr,cx,cy+rise*(1-p),1)
    if label:chip(b,label,cx,cy+h/2+6+rise*(1-p),a,col=PAPER,dot=lcol,size=26)
# ---------- avatar ----------
AVD={k:sorted(os.listdir(ROOT+f'av/fr_{k}')) for k in 'ABC'}
CROP=(230,280,1050,1100)
def avframe(k,T):
    w0=AVW[k]['t0'] if k!='A' else 0.;i=int((T-w0)*FPS);L=AVD[k];i=max(0,min(len(L)-1,i))
    return Image.open(ROOT+f'av/fr_{k}/'+L[i]).convert('RGB').crop(CROP)
def avatar(b,k,T,cx,cy,S,a=1.,circ=0.,iris=1.):
    """square (circ=0) -> circle (circ=1); iris = reveal 0..1"""
    if a<=0.01 or iris<=0.01:return
    S=int(S);im=avframe(k,T).resize((S,S),Image.LANCZOS).convert('RGBA')
    r=int(lerp(46,S/2,circ));m=rmask(S,S,r).copy()
    if iris<.999:
        ir=Image.new('L',(S,S),0);rr=S*.72*eo(iris);ImageDraw.Draw(ir).ellipse([S/2-rr,S/2-rr,S/2+rr,S/2+rr],fill=255);m=Image.fromarray(np.minimum(np.array(m),np.array(ir)))
    im.putalpha(m.point(lambda v,a=a:int(v*a)))
    fr=Image.new('RGBA',(S+120,S+120));dd=ImageDraw.Draw(fr)
    dd.rounded_rectangle([40,58,S+80,S+90],radius=r+10,fill=(0,0,0,int(170*a*iris)))
    fr=fr.filter(ImageFilter.GaussianBlur(18));fr.alpha_composite(im,(60,60));dd=ImageDraw.Draw(fr)
    ga=int(230*a*eo(iris))
    dd.rounded_rectangle([54,54,S+65,S+65],radius=r+6,outline=RED+(ga,),width=5)
    dd.rounded_rectangle([60,60,S+59,S+59],radius=r,outline=(255,255,255,int(ga*.35)),width=2)
    paste(b,fr,cx,cy,1)
    if circ<.5 and iris>.6:
        chip(b,'МАРКУС БРАУН',cx-S/2+150,cy+S/2-8,a*eo((iris-.6)/.4),col=PAPER,dot=RED,size=24)
# ---------- pictos ----------
def person(d,x,y,s,col,a,fill=False):
    hr=s*.2;d.ellipse([x-hr,y-s*.5,x+hr,y-s*.5+2*hr],outline=None if fill else col+(a,),fill=col+(a,) if fill else None,width=max(2,int(s*.05)))
    d.rounded_rectangle([x-s*.34,y-s*.04,x+s*.34,y+s*.5],radius=int(s*.22),outline=None if fill else col+(a,),fill=col+(a,) if fill else None,width=max(2,int(s*.05)))
def tube(d,x,y,w,h,col,lvl,a,lit=0.):
    d.rounded_rectangle([x,y,x+w,y+h],radius=w//2,outline=(200,210,220,int(160*a)),width=3)
    ly=y+h*(1-lvl);d.rounded_rectangle([x+5,ly,x+w-5,y+h-5],radius=(w-10)//2,fill=(int(lerp(70,col[0],lit)),int(lerp(80,col[1],lit)),int(lerp(95,col[2],lit)),int(220*a)))
    d.rectangle([x-6,y-8,x+w+6,y+6],fill=(200,210,220,int(200*a)))
@lru_cache(16)
def _silmask(h,width):
    s=h;w=int(s*.72);m=Image.new('L',(w,s+10),0);d=ImageDraw.Draw(m);cx=w/2
    hr=s*.12;d.ellipse([cx-hr,0,cx+hr,2.5*hr],fill=255)
    d.rounded_rectangle([cx-s*.075,2.2*hr,cx+s*.075,2.95*hr],radius=int(s*.03),fill=255)
    top=2.85*hr;d.ellipse([cx-s*.34,top,cx+s*.34,top+s*.34],fill=255)
    d.rectangle([cx-s*.34,top+s*.17,cx+s*.34,s],fill=255)
    m=m.filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>128 else 0)
    inner=m.filter(ImageFilter.MinFilter(2*(width//2)+1))
    return Image.fromarray((np.array(m).astype(int)-np.array(inner)).clip(0,255).astype(np.uint8))
def silhouette(d,cx,top,h,col,a,width=6):
    o=_silmask(int(h),int(width));lay=Image.new('RGBA',o.size,col+(0,));lay.putalpha(o.point(lambda v,a=a:int(v*a/255)))
    comp(d._image,lay,(int(cx-o.width/2),int(top)))
# ---------- captions ----------
FIX={'Оспы':'оспы','Оспа.':'оспа.','Оспа?':'оспа?','Буйволов':'буйволов','паксвирусы.':'поксвирусы.','Семейство':'семейство','То@36.80':'той','есть@36.92':None,'самое,':'самой,','убило':'убила','Не@65.72':'Ни','Для@27.70':'до','нас.':'нас?','покоя.':'покоя:','загадку.':'загадку:','Nature':'«Nature»','читал.':'читал:'}
def build_caps():
    ws=[]
    for a,z,w in WORDS:
        key=f'{w}@{a:.2f}'
        if key in FIX:
            if FIX[key] is None:continue
            w=FIX[key]
        elif w in FIX:w=FIX[w]
        ws.append([a,z,w])
    # merge 'эго'+'вирусы'
    out=[]
    for x in ws:
        if out and out[-1][2].lower()=='эго':out[-1]=[out[-1][0],x[1],out[-1][2]+x[2]];continue
        out.append(x)
    chunks=[];cur=[]
    for x in out:
        cur.append(x);L=sum(len(y[2]) for y in cur)
        if x[2][-1] in '.,?:!–' or len(cur)>=3 or L>16:chunks.append(cur);cur=[]
    if cur:chunks.append(cur)
    return chunks
CAPS=build_caps()
KEYS={'оспы':RED,'оспа.':RED,'оспа?':RED,'180':GOLD,'85':GOLD,'360':GOLD,'30':TEAL,'эговирусами.':GOLD,'эговирусов':GOLD,'эговирусы?':GOLD,'страннее.':GOLD,'четвёртой':TEAL,'сорока.':TEAL,'гигант.':GOLD,'поксвирусы.':RED,'полумиллиарда':RED,'приехали.':RED,'одноклеточные,':TEAL,'квартиранты.':TEAL,'квартирантов':TEAL,'угроза,':TEAL,'учебнике.':GOLD,'нас?':GOLD,'кишечнике.':TEAL,'кишечника':TEAL,'«Nature»':PAPER}
CAPOFF=[(41.45,43.1),(72.2,99)]
def captions(b,T):
    if any(a<=T<z for a,z in CAPOFF):return
    for ch in CAPS:
        a=ch[0][0]-.08;z=ch[-1][1]+.12
        nxt=[c for c in CAPS if c[0][0]>ch[0][0]]
        if nxt:z=min(max(z,ch[-1][1]+.12),nxt[0][0][0]-.08)
        if a<=T<z:break
    else:return
    size=58;f=font('cap',size);sp=f.getlength(' ')
    words=[w[2].upper() for w in ch];widths=[f.getlength(w) for w in words];tot=sum(widths)+sp*(len(words)-1)
    if tot>940:size=int(size*940/tot);f=font('cap',size);sp=f.getlength(' ');widths=[f.getlength(w) for w in words];tot=sum(widths)+sp*(len(words)-1)
    x=W/2-tot/2;cy=1500
    for (wa,wz,w),wu,ww in zip(ch,words,widths):
        if T>=wa-.05:
            p=eo((T-wa+.05)/.18);act=wa-.05<=T<wz+.05
            col=KEYS.get(w,GOLD if act else PAPER) if (w in KEYS or act) else PAPER
            if w in KEYS and not act:col=KEYS[w]
            q=txt(wu,size,col,'cap',3,True,None)
            paste(b,scaled(q,lerp(.8,1.,eback(p))),x+ww/2,cy+10*(1-p),p)
        x+=ww+sp
# ---------- header ----------
def header(b,T):
    chip(b,'ДОСЬЕ · ЭГОВИРУСЫ',60,92,1,col=PAPER,dot=RED,size=24,center=False)
    mm=int(T//60);ss=T%60
    q=txt(f'REC {mm:02d}:{ss:05.2f}',24,PAPER,'mono',0,True);paste(b,q,W-60-q.width/2,92,.8)
    if int(T*2)%2==0:ImageDraw.Draw(b,'RGBA').ellipse([W-60-q.width+14,84,W-60-q.width+30,100],fill=RED+(255,))
# ===================== SCENES =====================
def L(n,k='t0'):return LT[n][k]
def scenes(b,T):
    al=0.
    # ---------- S1 hook (avatar A, L01) ----------
    if T<4.2:
        iris=1-eo((T-3.80)/.3) if T>3.80 else 1.
        avatar(b,'A',min(T,3.86),540,505,600,1,0,iris)
        kword(b,'РОДНЯ ОСПЫ',540,935,104,PAPER,0.0,T,glow=RED,out_t=3.75)
        if T>.45:
            p=eo((T-.45)/.35);d=ImageDraw.Draw(b,'RGBA');d.rounded_rectangle([540-300*p,990,540+300*p,1000],radius=5,fill=RED+(int(255*win(T,.45,3.75)),))
        if T>=1.72:
            v=counter_val(T,1.72,2.75,180e6);a=win(T,1.72,3.75)
            paste(b,txt(fmt(v),112,GOLD,'monob',0,True,GOLD),540,1130,a)
            chip(b,'ЧЕЛОВЕК',540,1240,a*eo((T-2.6)/.3),col=PAPER,dot=GOLD,size=28)
        if T>=3.0:
            d=ImageDraw.Draw(b,'RGBA')
            for k in range(10):
                pa=eo((T-3.0-k*.05)/.2)*win(T,3.0,3.75)
                person(d,180+k*80,1340,62,GOLD if k%3==0 else STEEL,int(230*pa),fill=k%3==0)
    # ---------- S2 «нет, не новая оспа — страннее» ----------
    if 3.8<=T<7.55:
        a=win(T,3.86,6.0,.3,.35)
        im=grade(still('st_tem.jpg'),None)
        fpanel(b,im,540,640,720,760,a,T,3.86,None,zoom=(1.08,1.18),dur=3,fy=.45,edge=RED)
        chip(b,'НОВАЯ ОСПА?',540,1080,a,col=PAPER,dot=RED,size=40)
        if T>4.85:
            p=eo((T-4.85)/.25);d=ImageDraw.Draw(b,'RGBA');d.line([(540-200,1080),(540-200+400*p,1080)],fill=RED+(int(255*a),),width=9)
        stamp(b,'НЕТ',760,380,4.0,T,RED,96,-9,out_t=5.85)
        kword(b,'ВСЁ КУДА',540,820,96,PAPER,5.95,T,out_t=7.3)
        if T>=6.4:
            g=virus3d(170,T,GOLD,TEAL,1.4);pa=win(T,6.4,7.3);paste(b,g,540,500+20*math.sin(T*2),pa)
            q=txt('СТРАННЕЕ',150,GOLD,'disp',0,True,RED);p=(T-6.42)
            jit=(1-clamp(p/.35))
            kword(b,'СТРАННЕЕ',540,1010,150,GOLD,6.42,T,glow=RED,out_t=7.3)
    # ---------- S3 Nature source card + 85 000 + globe ----------
    if 7.25<=T<12.75:
        a=win(T,7.35,12.4,.4,.3);p=eo((T-7.35)/.45)
        y0=230+60*(1-p);glass(b,70,y0,940,470,a,edge=PAPER,fill=28)
        if a>0:
            d=ImageDraw.Draw(b,'RGBA')
            paste(b,txt('nature',96,PAPER,'serif',0,False),250,y0+95,a)
            chip(b,'18 НОЯБРЯ 2026',780,y0+95,a,col=PAPER,dot=GOLD,size=26)
            for k,line in enumerate(['Closest relatives of poxviruses','prevail in human and animal guts','worldwide']):
                lp=eo((T-7.7-k*.18)/.3)
                paste(b,txt(line,40,PAPER,'semi',0,False),110,y0+200+k*56,a*lp,center=False)
            paste(b,txt('Gaïa et al. · Nature 659, 1074–1081',26,STEEL,'mono',0,False),110,y0+380,a*eo((T-8.3)/.3),center=False)
            # sheen sweep
            sx=((T-7.4)*700)%1800-300
            sh=Image.new('RGBA',(160,470));ImageDraw.Draw(sh).rectangle([0,0,160,470],fill=(255,255,255,int(22*a)));sh=sh.filter(ImageFilter.GaussianBlur(30)).rotate(12,expand=True)
            if 70<sx<1010:paste(b,sh,sx,y0+235,1)
        stamp(b,'ИССЛЕДОВАНИЕ',760,y0+455,8.2,T,GOLD,40,-5,out_t=12.3)
        if T>=9.15:
            a2=win(T,9.15,12.4);v=counter_val(T,9.2,10.9,85000)
            paste(b,txt(fmt(v)+'+',118,GOLD,'monob',0,True,GOLD),330,880,a2)
            chip(b,'ОБРАЗЦОВ ДНК',330,990,a2*eo((T-10.7)/.3),col=PAPER,dot=TEAL,size=28)
            n=int(170*eo((T-9.2)/2.6))
            globe(b,800,1150,190,T,a2,n)
            chip(b,'СО ВСЕГО МИРА',330,1190,a2*eo((T-11.65)/.3),col=PAPER,dot=GOLD,size=30)
            helix(b,90,560,1300,40,T,a2*eo((T-11.2)/.4)*.9,n=14)
    # ---------- S4 gut samples -> big viruses -> catalog -> ЭГОВИРУСЫ ----------
    if 12.45<=T<18.95:
        a=win(T,12.6,18.55,.4,.3)
        im=grade(still('st_villi.jpg'))
        fpanel(b,im,540,560,900,640,a,T,12.6,'ПРОБЫ КИШЕЧНИКА',TEAL,zoom=(1.05,1.25),dur=6,fx=.3,fy=.5)
        if a>0:
            sy=240+640*(((T-12.7)/1.3)%1);d=ImageDraw.Draw(b,'RGBA')
            if T<14.6:d.line([(90,sy),(990,sy)],fill=TEAL+(int(200*a),),width=4)
            if T>=13.9:
                for (bx,by,bw) in [(250,420,170),(640,640,140)]:
                    pb=eo((T-13.9)/.25);d.rectangle([bx,by,bx+bw*pb,by+bw*pb],outline=GOLD+(int(255*a),),width=4)
                    if pb>.9:paste(b,txt('VIRUS?',24,GOLD,'monob',0,False),bx+bw/2,by-20,a,center=True)
                g=virus3d(110,T,GOLD,TEAL);paste(b,g,700,520,a*eo((T-14.1)/.35)*(1-eo((T-17.0)/.3)))
        if 12.6<=T<15.0:
            ab=win(T,12.75,14.85,.3,.25);glass(b,90,960,900,150,ab,edge=TEAL);d=ImageDraw.Draw(b,'RGBA')
            pr=eo((T-12.8)/1.0);paste(b,txt('АНАЛИЗ ПРОБ',28,PAPER,'monob',0,False),130,1000,ab,center=False)
            paste(b,txt(f'{int(pr*100)}%',28,TEAL,'monob',0,False),860,1000,ab,center=False)
            d.rounded_rectangle([130,1050,130+740*pr,1070],radius=10,fill=TEAL+(int(230*ab),))
            kword(b,'КРУПНЫЕ ВИРУСЫ',540,1250,92,GOLD,13.92,T,glow=GOLD,out_t=14.85)
        # catalog scroller
        if 14.95<=T<17.3:
            ac=win(T,15.0,17.0,.3,.3);glass(b,90,900,900,470,ac,edge=STEEL)
            fams=['Poxviridae','Herpesviridae','Adenoviridae','Mimiviridae','Phycodnaviridae','Asfarviridae','Iridoviridae','Marseilleviridae','Coronaviridae','Retroviridae','Papillomaviridae','Polyomaviridae']*3
            paste(b,txt('ПОИСК В КАТАЛОГАХ…',30,PAPER,'monob',0,False),130,935,ac,center=False)
            off=eo((T-15.0)/1.2)*1400;lay=Image.new('RGBA',(840,300));dl=ImageDraw.Draw(lay)
            for k,fm in enumerate(fams):
                yy=k*52-off+10
                if -50<yy<300:dl.text((10,yy),f'{k%12+1:02d}  {fm}',font=font('mono',32),fill=STEEL+(200,));dl.text((780,yy),'✕' if T>15.2 else '',font=font('mono',32),fill=RED+(200,))
            m=np.array(rmask(840,300,10)).astype(np.float32);fade=np.minimum(1,np.minimum(np.linspace(0,4,300),np.linspace(4,0,300)))[:,None];lay.putalpha(Image.fromarray((np.array(lay.getchannel('A'))*fade*ac).astype(np.uint8)))
            comp(b,lay,(120,1000))
            stamp(b,'0 СОВПАДЕНИЙ',540,1170,16.15,T,RED,56,-6,out_t=17.0)
        if T>=17.2:
            kword(b,'ЭГОВИРУСЫ',540,1060,140,GOLD,17.25,T,glow=GOLD,out_t=18.5)
            chip(b,'НОВАЯ ГРУППА ВИРУСОВ',540,1200,win(T,17.6,18.5),col=PAPER,dot=GOLD,size=30)
    # ---------- S5 buffalo 1/4, humans 1/40, 180M ----------
    if 18.6<=T<26.45:
        a=win(T,18.75,21.05,.4,.35)
        fpanel(b,fframe('buf_a',T,18.75),540,520,900,600,a,T,18.75,'БУЙВОЛЫ',TEAL,zoom=(1.0,1.08),dur=2.6,fy=.35)
        if T<21.5:
            at=win(T,19.4,21.0,.3,.3);d=ImageDraw.Draw(b,'RGBA')
            for k in range(4):
                pk=eo((T-19.45-k*.12)/.25);lit=eo((T-20.0)/.3) if k==3 else 0
                if lit>0:paste(b,glowimg(TEAL,90,.8*lit),205+k*100+30,1030,at*pk)
                tube(d,190+k*100,940,60,180,TEAL,.6,at*pk,lit)
            kword(b,'1 ИЗ 4',780,1030,120,TEAL,20.0,T,glow=TEAL,out_t=21.0)
            chip(b,'ПРОБ',780,1120,at*eo((T-20.3)/.3),col=PAPER,dot=TEAL,size=26)
        if T>=21.0:
            ap=win(T,21.1,22.95,.35,.3);d=ImageDraw.Draw(b,'RGBA')
            chip(b,'ЛЮДИ',540,250,ap,col=PAPER,dot=GOLD,size=30)
            for k in range(40):
                r_,c_=divmod(k,8);pk=eo((T-21.1-k*.012)/.25)*ap;lit=k==27 and T>=22.2
                if lit:paste(b,glowimg(GOLD,80,.9),150+c_*112,360+r_*130,pk)
                person(d,150+c_*112,360+r_*130,86,GOLD if lit else STEEL,int(235*pk),fill=lit)
            kword(b,'1 ИЗ 40',540,1060,130,GOLD,22.2,T,glow=GOLD,out_t=23.3)
        if T>=23.3:
            ae=win(T,23.35,26.2)
            chip(b,'ОЦЕНКА',540,300,ae,col=PAPER,dot=GOLD,size=30)
            # dense dot field = people
            d=ImageDraw.Draw(b,'RGBA');rr=random.Random(5);n=int(900*eo((T-23.4)/1.6))
            for k in range(n):
                x=rr.uniform(90,990);y=rr.uniform(380,900);dd_=rr.random()<.18
                d.ellipse([x-4,y-4,x+4,y+4],fill=(GOLD if dd_ else (70,78,90))+(int(230*ae),))
            v=counter_val(T,24.4,25.5,180e6);paste(b,txt(fmt(v),112,GOLD,'monob',0,True,GOLD),540,1030,ae*eo((T-24.35)/.25))
            chip(b,'НОСИТЕЛЕЙ',540,1140,ae*eo((T-25.55)/.3),col=PAPER,dot=RED,size=30)
    # ---------- S6 genome giant: DNA code rain + helix + bars ----------
    if 26.1<=T<33.1:
        a=win(T,26.25,32.75,.4,.3)
        rr=random.Random(7);lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=font('monob',30)
        for c_ in range(24):
            sp=rr.uniform(120,320);ph=rr.uniform(0,H)
            for r_ in range(16):
                y=(ph+T*sp+r_*36)%(H+200)-100;x=22+c_*45;ch='ACGT'[(r_*7+c_*3+int(T*6))%4]
                aa=int(a*(30+150*(r_/15)**2))
                d.text((x,y),ch,font=f,fill=((90,240,170) if r_==15 else TEAL)+(aa,))
        comp(b,lay)
        helix(b,70,1010,400,105,T,a,n=34)
        if T<30.6:
            at=win(T,26.4,30.2,.4,.3);glass(b,70,1150,940,130,at,edge=TEAL)
            seq=''.join(random.Random(42).choice('ACGT') for k in range(400));off=int((T-26.4)*14)
            fm=font('monob',44);x=100-((T-26.4)*14%1)*34
            d=ImageDraw.Draw(b,'RGBA')
            for k in range(26):
                ch=seq[(off+k)%400];col={'A':TEAL,'C':GOLD,'G':RED,'T':PAPER}[ch]
                d.text((x+k*34,1215),ch,font=fm,fill=col+(int(230*at),),anchor='lm')
            chip(b,'ГЕНОМ ЭГОВИРУСА',540,1150,at,col=PAPER,dot=TEAL,size=24)
        kword(b,'ГИГАНТ',540,650,150,GOLD,27.15,T,glow=GOLD,out_t=32.6)
        if T>=28.1:
            v=counter_val(T,28.15,29.6,360000);a2=win(T,28.1,32.6)
            glass(b,90,760,900,200,a2,edge=GOLD)
            paste(b,txt(fmt(v),104,GOLD,'monob',0,True,GOLD),420,860,a2)
            paste(b,txt('БУКВ ДНК',38,PAPER,'cap',0,False),820,860,a2*eo((T-29.4)/.3))
        if T>=30.4:
            a3=win(T,30.45,32.6);glass(b,90,1000,900,380,a3,edge=TEAL);d=ImageDraw.Draw(b,'RGBA')
            p1=eo((T-30.5)/.6);p2=eo((T-31.3)/.5)
            paste(b,txt('ЭГОВИРУС',30,GOLD,'monob',0,False),130,1045,a3,center=False)
            d.rounded_rectangle([130,1095,130+820*p1,1160],radius=14,fill=GOLD+(int(235*a3),))
            paste(b,txt('КОРОНАВИРУС',30,TEAL,'monob',0,False),130,1190,a3*eo((T-30.9)/.3),center=False)
            d.rounded_rectangle([130,1240,130+max(1,820*30/360*p2),1305],radius=14,fill=TEAL+(int(235*a3),))
            paste(b,txt('≈30 000',34,TEAL,'monob',0,False),330,1272,a3*p2)
            stamp(b,'×12',830,1260,32.0,T,RED,70,-8,out_t=32.6)
    # ---------- S7 phylo tree -> pox family -> century picker -> half-billion ----------
    if 32.75<=T<39.9:
        a=win(T,32.9,39.5,.4,.3);glass(b,70,210,940,560,a,edge=STEEL)
        d=ImageDraw.Draw(b,'RGBA');g=eo((T-33.0)/1.0)
        if a>0:
            paste(b,txt('ДРЕВО РОДСТВА',28,STEEL,'monob',0,False),110,245,a,center=False)
            # trunk + branches grow
            rx,ry=130,520;tip=[(560,330,'ДРУГИЕ ДНК-ВИРУСЫ',STEEL,33.0),(560,430,'ГИГАНТСКИЕ ВИРУСЫ',STEEL,33.3),(640,560,'ЭГОВИРУСЫ',GOLD,34.0),(640,680,'ПОКСВИРУСЫ',RED,34.6)]
            d.line([(rx,ry),(rx+200*g,ry)],fill=PAPER+(int(200*a),),width=5)
            for (tx,ty,lab,col,t0) in tip:
                pg=eo((T-t0)/.45)
                if pg<=0:continue
                if col in(GOLD,RED):
                    jx=430;d.line([(rx+200,ry),(rx+200,620),(jx,620)],fill=PAPER+(int(200*a),),width=5);d.line([(jx,620),(jx,ty),(jx+(tx-jx-20)*pg,ty)],fill=col+(int(255*a),),width=7)
                else:d.line([(rx+200,ry),(rx+200,ty),(rx+200+(tx-rx-220)*pg,ty)],fill=col+(int(150*a),),width=4)
                if pg>.7:
                    if col!=STEEL:paste(b,glowimg(col,46,.9),tx,ty,a)
                    d.ellipse([tx-12,ty-12,tx+12,ty+12],fill=col+(int(255*a),))
                    paste(b,txt(lab,34 if col!=STEEL else 26,col if col!=STEEL else STEEL,'cap',0,False),tx+30,ty,a*eo((pg-.7)/.3),center=False) if False else paste(b,txt(lab,34 if col!=STEEL else 26,col,'cap',0,False),tx+30+txt(lab,34 if col!=STEEL else 26,col,'cap',0,False).width/2,ty,a*eo((pg-.7)/.3))
            if T>=34.9:
                pb=eo((T-34.9)/.3);d.line([(990,560),(990,680)],fill=GOLD+(int(220*a*pb),),width=4)
                chip(b,'БЛИЖАЙШАЯ РОДНЯ',830,740,a*pb,col=PAPER,dot=GOLD,size=22)
        if T>=35.6:
            a2=win(T,35.65,39.5)
            card=Image.new('RGBA',(430,470),PAPER+(255,));ph=cover_crop(still('st_em.jpg'),390,340,1.05+.04*clamp((T-35.6)/4));card.paste(ph,(20,20))
            dc=ImageDraw.Draw(card);dc.text((20,380),'СЕМЕЙСТВО ОСПЫ',font=font('cap',30),fill=INK+(255,));dc.text((20,420),'Poxviridae · ТЭМ',font=font('mono',22),fill=(90,90,90,255))
            card=card.rotate(-3,expand=True,resample=Image.BICUBIC);p=eo((T-35.65)/.35)
            paste(b,card,290,1080+60*(1-p),a2);paste(b,glowimg(RED,22,1),290,850+60*(1-p),a2)
            dd2=ImageDraw.Draw(b,'RGBA');dd2.ellipse([280,840+60*(1-p),300,860+60*(1-p)],fill=RED+(int(255*a2),))
        if T>=36.85:
            a3=win(T,36.9,39.5);glass(b,560,850,430,420,a3,edge=GOLD)
            v=1900+99*eio((T-36.95)/1.1)
            for k in range(-3,4):
                yr=int(v)+k;frac=v-int(v);off=(k-frac)
                if abs(off)>2.6:continue
                yy=1060+off*62;sc=math.cos(min(1.4,abs(off)*.55))
                paste(b,txt(str(yr),int(64*max(.45,sc)),PAPER if abs(off)<.5 else STEEL,'monob',0,False),775,yy,a3*max(0,sc)**1.5)
            d.rounded_rectangle([590,1025,960,1095],radius=16,outline=GOLD+(int(200*a3),),width=3)
            chip(b,'ЗА ВЕК',775,890,a3,col=PAPER,dot=GOLD,size=26)
        if T>=38.1:
            a4=win(T,38.15,39.5);v=counter_val(T,38.2,39.0,5e8)
            paste(b,txt('≈ '+fmt(v),84,RED,'monob',0,True,RED),540,1360,a4)
    # ---------- S8 «первая мысль… ну всё, приехали» (no avatar) ----------
    if 39.5<=T<43.35:
        a=win(T,39.62,42.95,.35,.3);al=a
        im=grade(still('st_tem.jpg'),'red').filter(ImageFilter.GaussianBlur(2))
        bgp=cover_crop(im,W,H,1.0+.08*clamp((T-39.6)/3.4),.5,.45).convert('RGBA')
        paste(b,bgp,0,0,a*.55,center=False)
        q=txt('ПЕРВАЯ МЫСЛЬ,',58,PAPER,'monob',0,True)
        n=int(len('ПЕРВАЯ МЫСЛЬ,')*clamp((T-39.68)/.5))
        if n>0:paste(b,txt('ПЕРВАЯ МЫСЛЬ,'[:n],58,PAPER,'monob',0,True),130,640,a*(1-eo((T-41.5)/.3)),center=False)
        if T>40.4:paste(b,txt('когда я это читал:',44,STEEL,'semi',0,True),130,740,a*eo((T-40.4)/.3)*(1-eo((T-41.5)/.3)),center=False)
        kword(b,'НУ ВСЁ,',540,880,150,PAPER,41.56,T,out_t=42.95)
        if T>=41.86:
            p=T-41.86;q=txt('ПРИЕХАЛИ.',170,RED,'disp',0,True,RED)
            if p<.45 and int(p*25)%2==0:
                paste(b,txt('ПРИЕХАЛИ.',170,TEAL,'disp',0,False),540-12,1080,.45*a);paste(b,txt('ПРИЕХАЛИ.',170,MAG,'disp',0,False),540+12,1080,.45*a)
            kword(b,'ПРИЕХАЛИ.',540,1080,170,RED,41.86,T,glow=RED,out_t=42.95)
        # hazard stripes
        if a>0:
            hz=Image.new('RGBA',(W,60));dh=ImageDraw.Draw(hz)
            for k in range(-2,30):x=k*60-((T*80)%60);dh.polygon([(x,0),(x+30,0),(x+60,60),(x+30,60)],fill=RED+(150,))
            paste(b,hz,0,1290,a*.8,center=False)
    # ---------- S9 avatar B: «но… цель не мы, а одноклеточные» ----------
    wb0,wb1=AVW['B']['t0'],AVW['B']['t1']
    if wb0-.05<=T<wb1+.3:
        iris=eo((T-wb0)/.35);out=1-eo((T-(wb1-.1))/.3) if T>wb1-.1 else 1
        c=eio((T-49.0)/.5);cx=lerp(540,195,c);cy=lerp(500,330,c);S=lerp(600,300,c)
        avatar(b,'B',min(T,wb1),cx,cy,S,out,c,iris*out if T>wb1-.1 else iris)
    if 43.1<=T<49.3:
        a=win(T,43.15,48.95,.3,.3)
        kword(b,'НО',880,900,110,GOLD,43.15,T,out_t=44.0)
        # genome strip with trace genes
        if T>=43.9:
            ag=win(T,43.9,48.95);glass(b,70,870,940,120,ag,edge=MAG);d=ImageDraw.Draw(b,'RGBA');rr=random.Random(11);x=90-((T-43.9)*160)%60
            k=0
            while x<1000:
                w_=rr.randint(20,70);hot=rr.random()<.22;pg=eo((T-44.2-k*.03)/.2)
                if x+w_<1000 and x>80:d.rounded_rectangle([x,905,x+w_,955],radius=8,fill=(MAG if hot else (60,66,78))+(int(230*ag*pg),))
                x+=w_+8;k+=1
            chip(b,'СЛЕДЫ В ГЕНАХ',540,1030,ag*eo((T-44.3)/.3),col=PAPER,dot=MAG,size=26)
        if T>=44.9:
            at=win(T,44.95,48.95);d=ImageDraw.Draw(b,'RGBA')
            silhouette(d,290,1100,300,STEEL,int(230*at*(1-.5*eo((T-46.6)/.3))),6)
            if T>=46.5:
                fpanel(b,fframe('amo_p',T,46.5),770,1250,300,300,at,T,46.5,None,zoom=(1.1,1.2),dur=2.5,circle=True,edge=TEAL,rise=20)
            pm=eo((T-46.55)/.45);rx_=lerp(290,770,pm);ry_=lerp(1230,1250,pm);R=lerp(150,170,pm)
            rot=T*1.5;col=RED if pm<.5 else TEAL
            for k in range(4):
                an=rot+k*math.pi/2;d.arc([rx_-R,ry_-R,rx_+R,ry_+R],math.degrees(an),math.degrees(an)+50,fill=col+(int(255*at),),width=6)
            d.line([(rx_-R-30,ry_),(rx_-R+25,ry_)],fill=col+(int(255*at),),width=4);d.line([(rx_+R-25,ry_),(rx_+R+30,ry_)],fill=col+(int(255*at),),width=4)
            if T>=45.75:stamp(b,'НЕ МЫ',290,1420,45.8,T,RED,52,-6,out_t=48.9)
            if T>=46.7:chip(b,'ОДНОКЛЕТОЧНЫЕ',770,1445,at*eo((T-46.75)/.3),col=PAPER,dot=TEAL,size=28)
    # ---------- S10 nest: ты -> квартирант -> вирус ----------
    if 48.95<=T<53.5:
        a=win(T,49.05,53.1,.4,.3);z=lerp(.9,1.1,eio((T-49.0)/4.1));cx,cy=560,1000
        d=ImageDraw.Draw(b,'RGBA');R1=430*z
        if a>0:
            paste(b,glowimg(TEAL,int(R1*1.1),.35),cx,cy,a)
            d.ellipse([cx-R1,cy-R1,cx+R1,cy+R1],outline=TEAL+(int(220*a),),width=5)
            silhouette(d,cx,cy-R1*.86,R1*1.7,TEAL,int(60*a),4)
            chip(b,'ТЫ',cx,cy-R1+10,a,col=PAPER,dot=TEAL,size=30)
            if T>=50.3:
                p=eo((T-50.35)/.45);R2=int(250*z*p)
                if R2>20:fpanel(b,fframe('amo_e',T,49.0),cx,cy+30,2*R2,2*R2,a,T,50.3,None,zoom=(1.15,1.25),dur=3,circle=True,edge=MAG,rise=0)
                chip(b,'КВАРТИРАНТЫ',cx,cy+30-R2*1.0-30,a*p,col=PAPER,dot=MAG,size=28)
            if T>=51.45:
                p=eo((T-51.5)/.4);g=virus3d(int(62*z),T,GOLD,RED,1.6);paste(b,g,cx+90*z,cy+70,a*p)
                for k in range(6):
                    an=T*2+k*1.05;paste(b,virus3d(18,T+k,GOLD,RED),cx+90*z+math.cos(an)*120*z,cy+70+math.sin(an)*90*z,a*eo((T-52.0-k*.06)/.3))
                chip(b,'И ИХ ВИРУСЫ',cx,cy+R1-30,a*eo((T-52.1)/.3),col=PAPER,dot=GOLD,size=30)
    # ---------- S11 board: old riddle -> ancestors -> training -> jump ----------
    if 53.1<=T<64.0:
        a=win(T,53.25,63.55,.4,.3)
        if a>0:
            bd=Image.new('RGBA',(W,H),(22,20,18,int(120*a)));comp(b,bd)
        def pcard(cx,cy,w,h,t0,rot,body,label,pin_col=RED):
            p=eo((T-t0)/.4);aa=a*p
            if aa<=0:return
            card=Image.new('RGBA',(w,h),PAPER+(255,));body(card)
            dc=ImageDraw.Draw(card);dc.text((18,h-48),label,font=font('cap',30),fill=INK+(255,))
            card=card.rotate(rot,expand=True,resample=Image.BICUBIC)
            sh=Image.new('RGBA',(card.width+60,card.height+60));sh.paste((0,0,0,140),(30,40,30+card.width,40+card.height),card.getchannel('A'))
            paste(b,sh.filter(ImageFilter.GaussianBlur(14)),cx,cy+70*(1-p)+10,aa);paste(b,card,cx,cy+70*(1-p),aa)
            dd=ImageDraw.Draw(b,'RGBA');py=cy-h/2+12+70*(1-p);paste(b,glowimg(pin_col,24,.9),cx,py,aa);dd.ellipse([cx-11,py-11,cx+11,py+11],fill=pin_col+(int(255*aa),))
        def thread(p0,p1,t0,col=RED):
            p=eo((T-t0)/.5)
            if p<=0 or a<=0:return
            d=ImageDraw.Draw(b,'RGBA');pts=[]
            for k in range(21):
                u=k/20*p;x=lerp(p0[0],p1[0],u);y=lerp(p0[1],p1[1],u)+math.sin(math.pi*u)*40
                pts.append((x,y))
            d.line(pts,fill=col+(int(230*a),),width=4)
        def body_q(c):
            dc=ImageDraw.Draw(c);dc.text((c.width/2,(c.height-50)/2),'?',font=font('disp',int(150+10*math.sin(T*3))),fill=RED+(255,),anchor='mm')
        pcard(290,380,380,300,53.3,3,body_q,'СТАРАЯ ЗАГАДКА')
        kword(b,'СТАРАЯ ЗАГАДКА',540,1080,100,PAPER,53.6,T,glow=RED,out_t=55.35)
        kword(b,'ОТКУДА ОСПА?',540,1080,110,RED,55.6,T,glow=RED,out_t=56.55)
        kword(b,'МИЛЛИОНЫ ЛЕТ',540,1080,110,GOLD,58.1,T,glow=GOLD,out_t=58.65)
        def body_em(c):c.paste(cover_crop(still('st_em.jpg'),c.width-36,c.height-80,1.15+.05*clamp((T-55.5)/6),.5,.5),(18,18))
        pcard(780,400,420,330,55.55,-3,body_em,'ОСПА: ОТКУДА?')
        thread((290,250),(780,260),55.9)
        if T>=56.65:
            ar=win(T,56.7,58.7,.35,.35);glass(b,70,620,940,190,ar,edge=GOLD)
            off=(T-56.7)*420;d=ImageDraw.Draw(b,'RGBA')
            for k in range(-2,30):
                x=1000-((k*90+off)%1080)+40
                if 90<x<990:
                    big=k%5==0;d.line([(x,700),(x,760 if big else 740)],fill=PAPER+(int((220 if big else 120)*ar),),width=3)
            chip(b,'← МИЛЛИОНЫ ЛЕТ НАЗАД',540,665,ar,col=PAPER,dot=GOLD,size=28)
            paste(b,txt('ПРЕДКИ ОСПЫ',44,GOLD,'cap',0,True),540,785,ar*eo((T-57.0)/.3))
        def body_am(c):c.paste(cover_crop(grade(fframe('amo_e2',T,58.7)),c.width-36,c.height-80,1.1),(18,18))
        pcard(290,1060,400,360,58.7,-2,body_am,'ОДНОКЛЕТОЧНЫЕ',TEAL)
        if T>=59.0 and T<61.4:
            for k in range(5):
                an=T*2.4+k*1.25;paste(b,virus3d(16,T+k,GOLD,RED),290+math.cos(an)*150,1030+math.sin(an)*110,a*eo((T-59.0-k*.1)/.3))
            chip(b,'ТРЕНИРОВКА',290,840,a*win(T,59.0,61.3),col=PAPER,dot=GOLD,size=26)
        def body_an(c):
            src=still('st_villi.jpg') if T>=62.45 else grade(fframe('buf_b',T,60.1),'sepia')
            c.paste(cover_crop(src,c.width-36,c.height-80,1.08),(18,18))
        pcard(790,1080,420,360,60.1,2.5,body_an,'КЛЕТКИ ЖИВОТНЫХ' if T>=62.45 else 'ДРЕВНИЕ ЖИВОТНЫЕ',GOLD)
        thread((290,890),(790,910),60.4,GOLD)
        if 61.3<=T<63.6:
            p=eio((T-61.4)/.9);x=lerp(290,790,p);y=lerp(1030,1060,p)-math.sin(math.pi*p)*330
            d=ImageDraw.Draw(b,'RGBA')
            for k in range(14):
                pp=max(0,p-k*.03);xx=lerp(290,790,pp);yy=lerp(1030,1060,pp)-math.sin(math.pi*pp)*330
                d.ellipse([xx-8+k*.4,yy-8+k*.4,xx+8-k*.4,yy+8-k*.4],fill=GOLD+(int(200*a*(1-k/14)),))
            paste(b,virus3d(44,T,GOLD,RED,2),x,y,a*(1-eo((T-63.3)/.25)))
            kword(b,'ПЕРЕСКОЧИЛИ',540,1340,92,GOLD,61.85,T,glow=GOLD,out_t=63.4)
    # ---------- S12 avatar C: «опасны ли? нет связи, не угроза, пропущенная страница» ----------
    wc0,wc1=AVW['C']['t0'],AVW['C']['t1']
    if wc0-.05<=T<wc1+.3:
        iris=eo((T-wc0)/.35)*(1-eo((T-(wc1-.15))/.3) if T>wc1-.15 else 1)
        avatar(b,'C',min(T,wc1),540,480,560,1,0,iris)
    if 63.7<=T<70.6:
        kword(b,'ОПАСНЫ ЛИ?',540,960,110,PAPER,63.8,T,glow=RED,out_t=65.5)
        aq=win(T,63.95,65.45,.4,.3)
        if aq>0:
            paste(b,virus3d(110,T,GOLD,TEAL,1.1),540,1230,aq)
            for k in range(3):
                an=T*1.6+k*2.09;paste(b,txt('?',54,RED,'monob',0,True,RED),540+math.cos(an)*200,1230+math.sin(an)*110,aq)
        if 65.55<=T<68.7:
            ac=win(T,65.6,68.4,.3,.3);glass(b,90,880,900,300,ac,edge=TEAL);d=ImageDraw.Draw(b,'RGBA')
            paste(b,txt('СВЯЗЬ С БОЛЕЗНЯМИ',36,PAPER,'cap',0,False),130,950,ac,center=False)
            paste(b,txt('0',120,TEAL,'monob',0,True,TEAL),880,960,ac*eo((T-66.0)/.3))
            paste(b,txt('пока не найдена',32,STEEL,'semi',0,False),130,1010,ac*eo((T-66.5)/.3),center=False)
            stamp(b,'НЕ УГРОЗА',540,1110,67.6,T,TEAL,60,-5,out_t=68.4)
        if T>=68.5:
            ab=win(T,68.55,70.35,.35,.3);cx,cy=540,1130;pw,ph=360,430
            if ab>0:
                d=ImageDraw.Draw(b,'RGBA')
                d.rounded_rectangle([cx-pw-14,cy-ph/2-14,cx+pw+14,cy+ph/2+14],radius=18,fill=(60,40,28,int(255*ab)))
                d.rectangle([cx-pw,cy-ph/2,cx,cy+ph/2],fill=(236,228,210,int(255*ab)))
                for k in range(8):d.line([(cx-pw+40,cy-ph/2+60+k*42),(cx-60,cy-ph/2+60+k*42)],fill=(150,140,125,int(200*ab)),width=3)
                d.rectangle([cx,cy-ph/2,cx+pw,cy+ph/2],fill=(244,238,224,int(255*ab)))
                pg=Image.new('RGBA',(pw,ph));pgd=ImageDraw.Draw(pg)
                pgd.text((pw/2,70),'ЭГОВИРУСЫ',font=font('disp',44),fill=INK+(255,),anchor='mm')
                gv=virus3d(70,T,GOLD,TEAL);pg.alpha_composite(gv,(int(pw/2-gv.width/2),int(ph/2-gv.height/2+20)))
                paste(b,pg,cx+pw/2,cy,ab*eo((T-69.0)/.3))
                fp=eio((T-68.6)/.55)
                if fp<1:
                    xr=cx+pw*math.cos(math.pi*fp);shade=int(255*ab)
                    d.polygon([(cx,cy-ph/2),(xr,cy-ph/2-30*math.sin(math.pi*fp)),(xr,cy+ph/2+30*math.sin(math.pi*fp)),(cx,cy+ph/2)],fill=(225,216,198,shade) if fp<.5 else (236,228,210,shade))
                chip(b,'ПРОПУЩЕННАЯ СТРАНИЦА',540,1400,ab*eo((T-69.2)/.3),col=PAPER,dot=GOLD,size=28)
    # ---------- S13 finale: scan of a human, unknown life inside ----------
    if T>=70.3:
        a=eo((T-70.35)/.45);d=ImageDraw.Draw(b,'RGBA');cx=540
        lay=Image.new('RGBA',(W,H));dl=ImageDraw.Draw(lay);silhouette(dl,cx,230,1150,TEAL,int(220*a),8)
        comp(b,lay.filter(ImageFilter.GaussianBlur(8)));comp(b,lay)
        sy=lerp(230,1380,eio((T-70.4)/1.8))
        if T<72.4:d.line([(140,sy),(940,sy)],fill=TEAL+(int(230*a),),width=5);paste(b,glowimg(TEAL,140,.5),cx,sy,a)
        rr=random.Random(9)
        for k in range(22):
            x=rr.uniform(330,750);y=rr.uniform(700,1250);tk=70.5+(y-230)/1150*1.8
            if T>tk:
                p=eo((T-tk)/.3);col=[GOLD,RED,TEAL,MAG][k%4];r=6+5*math.sin(T*3+k)
                paste(b,glowimg(col,30,.9),x,y,a*p);d.ellipse([x-r,y-r,x+r,y+r],fill=col+(int(255*a*p),))
                if k%5==0:paste(b,txt('?',34,PAPER,'monob',0,True),x+24,y-26,a*p)
        kword(b,'ЧТО ЕЩЁ ЖИВОЕ',540,1420,90,PAPER,72.3,T)
        kword(b,'И НЕЗАМЕЧЕННОЕ',540,1535,90,GOLD,73.5,T,glow=GOLD)
        kword(b,'СИДИТ ВНУТРИ НАС?',540,1655,84,RED,74.15,T,glow=RED)
    return al
COVER=Image.open(B+'cover/cover.jpg').convert('RGB')
def frame(i):
    if i<COVER_N:return COVER.copy()
    T=i/FPS-LEAD;b=background(T);al=scenes(b,T);header(b,T);captions(b,T);return post(b,i,al)
if __name__=='__main__':
    a,z=int(sys.argv[1]),int(sys.argv[2]);od=sys.argv[3] if len(sys.argv)>3 else B+'render/frames'
    os.makedirs(od,exist_ok=True)
    for i in range(a,min(z,NF)):
        frame(i).save(f'{od}/f{i:05d}.jpg',quality=93,subsampling=0)
        if i%100==0:print(i,flush=True)
