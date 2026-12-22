#!/usr/bin/env python3
"""exom17 — STORM 58 exomoons (space dossier + JWST HUD + liquid glass + evidence board).
Content time T = i/25 - LEAD. Frames 0..2 = cover."""
import os,sys,json,math,random
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageOps
ROOT='/workspace/scipop/exomoons-storm58/prod/';B=ROOT;FT=B+'foot/'
W,H,FPS=1080,1920,25;COVER_N=3;LEAD=COVER_N/FPS
VO_DUR=67.908;TAIL=0.6;NF=COVER_N+int(math.ceil((VO_DUR+TAIL)*FPS))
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
AVW={k:{'t0':v[0],'t1':v[1]} for k,v in json.load(open(B+'vo/windows.json')).items()}
WORDS=[(a,z,w) for a,z,w,_ in json.load(open(B+'vo/words.json'))]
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
FR={k:sorted(os.listdir(FT+'fr_'+k)) for k in ['moonzoom','jupdot','orionh','orion3d','hot','webb','transit','dust','webbd','moonl','night','moonset']}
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
    w0=AVW[k]['t0'];i=int((T-w0)*FPS);L=AVD[k];i=max(0,min(len(L)-1,i))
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
FIX={}
def build_caps():
    ws=[]
    for a,z,w in WORDS:
        key=f'{w}@{a:.2f}'
        if key in FIX:
            if FIX[key] is None:continue
            w=FIX[key]
        elif w in FIX:w=FIX[w]
        ws.append([a,z,w])
    out=ws
    chunks=[];cur=[]
    for x in out:
        cur.append(x);L=sum(len(y[2]) for y in cur)
        if x[2][-1] in '.,?:!–' or len(cur)>=3 or L>16:chunks.append(cur);cur=[]
    if cur:chunks.append(cur)
    return chunks
CAPS=build_caps()
KEYS={}
CAPOFF=[]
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
    chip(b,'ДОСЬЕ · ЭКЗОЛУНЫ · JWST',60,92,1,col=PAPER,dot=RED,size=24,center=False)
    mm=int(T//60);ss=T%60
    q=txt(f'REC {mm:02d}:{ss:05.2f}',24,PAPER,'mono',0,True);paste(b,q,W-60-q.width/2,92,.8)
    if int(T*2)%2==0:ImageDraw.Draw(b,'RGBA').ellipse([W-60-q.width+14,84,W-60-q.width+30,100],fill=RED+(255,))