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
    if int(T*2)%2==0:ImageDraw.Draw(b,'RGBA').ellipse([W-60-q.width+14,84,W-60-q.width+30,100],fill=RED+(255,))# ===== exom17 overrides & scenes =====
GRAIN=os.environ.get('GRAIN','1')=='1'
# --- space background: starfield + drifting nebula haze ---
_r=random.Random(58)
SB=BASEIM.copy();_d=ImageDraw.Draw(SB,'RGBA')
for _ in range(900):
    x,y=_r.uniform(0,W),_r.uniform(0,H);z=_r.random()**3;r=.6+1.6*z
    c=_r.choice([(255,255,255),(200,230,255),(255,226,190),(170,240,235)])
    _d.ellipse([x-r,y-r,x+r,y+r],fill=c+(int(70+170*z),))
BASEIM=SB
_neb=Image.open(FT+'orion_lw.jpg').convert('RGB')
_neb=_neb.resize((int(_neb.width*1.9),int(_neb.height*1.9)),Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
_neb=ImageEnhance.Brightness(_neb).enhance(.55)
NEB=np.asarray(_neb,np.float32)
def theme(T):
    if 31.0<=T<32.6:return RED,RED,eo((T-31.0)/.3)*(1-eo((T-32.2)/.3))
    if 14.4<=T<18.0:return RED,GOLD,0
    if 21.85<=T<30.9:return TEAL,GOLD,0
    if 44.9<=T<54.5:return GOLD,RED,0
    if 63.6<=T:return (90,120,255),TEAL,0
    return TEAL,RED,0
def background(T):
    b=BASEIM.copy()
    # nebula haze drifting slowly (parallax)
    ox=int(300+120*math.sin(T*.05));oy=int(200+T*2.2)%max(1,NEB.shape[0]-H) if NEB.shape[0]>H else 0
    sub=NEB[oy:oy+H, ox:ox+W] if NEB.shape[0]>=H+oy and NEB.shape[1]>=W+ox else None
    if sub is not None and sub.shape[:2]==(H,W):
        a=np.asarray(b,np.float32);a=a+sub*.42;b=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    c1,c2,al=theme(T)
    paste(b,glowimg(c1,760,.26),220+140*math.sin(T*.21),420+160*math.cos(T*.17),1)
    paste(b,glowimg(c2,700,.22+.25*al),880+120*math.cos(T*.19),1500+140*math.sin(T*.23),1)
    d=ImageDraw.Draw(b,'RGBA')
    for p in PARTS:
        z=p['z'];y=(p['y']+T*(10+34*z))%(H+80)-40;x=p['x']+10*math.sin(T*.4*z+p['ph'])
        col=(255,255,255) if p['k']<.6 else TEAL if p['k']<.85 else GOLD
        a=int(50+150*z*z);r=1+3.2*z*z
        d.ellipse([x-r,y-r,x+r,y+r],fill=col+(a,))
        if z>.85:d.line([(x-r*3,y),(x+r*3,y)],fill=col+(a//2,),width=1);d.line([(x,y-r*3),(x,y+r*3)],fill=col+(a//2,),width=1)
    return b
_post_orig=post
def post(b,i,alarm=0.):
    if GRAIN:return _post_orig(b,i,alarm)
    a=np.asarray(b.convert('RGB'),np.float32);a*=vig()
    if alarm>0:a[...,0]+=18*alarm;a[...,1:]*=1-.12*alarm
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
# --- extra helpers ---
def ff(k,T,t0,speed=1.,loop=True):
    L=FR[k];i=int((T-t0)*FPS*speed)
    if loop:
        n=len(L);i=i%(2*n-2) if n>1 else 0;i=i if i<n else 2*n-2-i
    i=max(0,min(len(L)-1,i));return Image.open(FT+'fr_'+k+'/'+L[i]).convert('RGB')
def reticle(b,cx,cy,r,a,col=GOLD,T=0,label=None):
    if a<=0.01:return
    d=ImageDraw.Draw(b,'RGBA');A=int(230*a);rr=r*(1+.06*math.sin(T*6))
    for k in range(4):
        ang=k*90+T*40
        d.arc([cx-rr,cy-rr,cx+rr,cy+rr],ang+10,ang+60,fill=col+(A,),width=4)
    d.line([(cx-rr-22,cy),(cx-rr+10,cy)],fill=col+(A,),width=3);d.line([(cx+rr-10,cy),(cx+rr+22,cy)],fill=col+(A,),width=3)
    d.line([(cx,cy-rr-22),(cx,cy-rr+10)],fill=col+(A,),width=3);d.line([(cx,cy+rr-10),(cx,cy+rr+22)],fill=col+(A,),width=3)
    if label:chip(b,label,cx,cy-rr-48,a,col=PAPER,dot=col,size=24)
@lru_cache(64)
def sphere(R,col,tex=None,glow=.55,ring=False):
    """shaded sphere, optional texture from footage key at frame idx (tex=(key,idx,tint))"""
    s=2*R;y,x=np.mgrid[0:s,0:s].astype(np.float32);x=(x-R)/R;y=(y-R)/R
    r2=x*x+y*y;inside=r2<1;z=np.sqrt(np.clip(1-r2,0,1))
    lam=np.clip(-.55*x-.45*y+.7*z,0,1);rim=np.clip(1-z,0,1)**2.5
    if tex:
        k,idx,tint=tex;im=Image.open(FT+'fr_'+k+'/'+FR[k][idx]).convert('RGB')
        im=cover_crop(im,s,s,1.0);base=np.asarray(im,np.float32)/255
        if tint:base=base*.55+np.array(tint,np.float32)/255*.45*base.mean(2,keepdims=True)*1.6
    else:base=np.ones((s,s,3),np.float32)*np.array(col,np.float32)/255
    rgb=(base*(.18+.95*lam[...,None])+rim[...,None]*np.array(col,np.float32)/255*.55)*255
    arr=np.zeros((s,s,4),np.uint8);arr[...,:3]=np.clip(rgb,0,255);arr[...,3]=np.where(inside,255,0)
    im=Image.fromarray(arr);m=im.getchannel('A').filter(ImageFilter.GaussianBlur(1.2));im.putalpha(m)
    out=Image.new('RGBA',(int(R*2.9),int(R*2.9)))
    if glow>0:g=glowimg(col,int(R*1.45),glow);out.alpha_composite(g,((out.width-g.width)//2,(out.height-g.height)//2))
    out.alpha_composite(im,((out.width-s)//2,(out.height-s)//2));return out
def lightcurve(b,x0,y0,w,h,T,t0,t1,dips,col=TEAL,a=1.,base=.25,noise=.012,seed=1,labels=None,lab_t=None,dipcols=None):
    """draw a light curve pen moving from t0..t1; dips=[(u_center,depth,width,shape)] shape 'u' flat or 'v'"""
    if a<=0.01:return
    d=ImageDraw.Draw(b,'RGBA');p=clamp((T-t0)/(t1-t0))
    d.line([(x0,y0+h*base),(x0+w,y0+h*base)],fill=(255,255,255,int(40*a)),width=2)
    rs=np.random.default_rng(seed).normal(0,noise,800)
    pts=[];n=int(800*p)
    for k in range(max(2,n)):
        u=k/799;v=0.
        for (uc,dep,wd,sh) in dips:
            q=abs(u-uc)/wd
            if q<1:
                if sh=='u':v=max(v,dep*(1 if q<.6 else 1-(q-.6)/.4))
                elif sh=='v':v=max(v,dep*(1-q))
                else:# ragged asym
                    v=max(v,dep*(1-q)*(1.25 if u<uc else .6)+.12*dep*math.sin(u*400))
        pts.append((x0+u*w,y0+h*base+(v+rs[k])*h))
    if len(pts)>1:
        gl=Image.new('RGBA',(W,H));ImageDraw.Draw(gl).line(pts,fill=col+(int(200*a),),width=9)
        comp(b,gl.filter(ImageFilter.GaussianBlur(8)));d.line(pts,fill=col+(int(255*a),),width=4)
        px,py=pts[-1]
        if p<1:paste(b,glowimg(PAPER,26,.9),px,py,a);d.ellipse([px-7,py-7,px+7,py+7],fill=PAPER+(int(255*a),))
    if labels:
        for (uc,dep,wd,sh),lab,k in zip(dips,labels,range(9)):
            if p>=uc+wd*.3:
                pa=eo((T-(t0+(uc+wd*.3)*(t1-t0)))/.25)*a;cc=dipcols[k] if dipcols else GOLD
                paste(b,txt(lab,30,cc,'monob',0,True),x0+uc*w,y0+h*base+dep*h+44,pa)
def glasscard(b,x,y,w,h,a,edge=TEAL):glass(b,x,y,w,h,a,edge=edge)
def bottle(b,cx,cy,s,a,T,t0):
    if a<=0.01:return
    lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);A=int(255*a);g=(40,110,70)
    d.rounded_rectangle([cx-s*.32,cy-s*.2,cx+s*.32,cy+s*.9],radius=int(s*.12),fill=g+(A,),outline=(120,220,160,A),width=4)
    d.polygon([(cx-s*.32,cy-s*.16),(cx-s*.1,cy-s*.55),(cx+s*.1,cy-s*.55),(cx+s*.32,cy-s*.16)],fill=g+(A,))
    d.rectangle([cx-s*.11,cy-s*.95,cx+s*.11,cy-s*.5],fill=GOLD+(A,))
    d.rounded_rectangle([cx-s*.26,cy+s*.15,cx+s*.26,cy+s*.5],radius=8,fill=PAPER+(A,))
    d.text((cx,cy+s*.32),'STORM 58',font=font('monob',int(s*.11)),fill=INK+(A,),anchor='mm')
    comp(b,lay)
    # cork wiggle (held)
    w=math.sin((T-t0)*30)*6*(1-clamp((T-t0)/.6))
    d2=ImageDraw.Draw(b,'RGBA');d2.rounded_rectangle([cx-s*.09+w,cy-s*1.12,cx+s*.09+w,cy-s*.93],radius=6,fill=(210,170,110,A))
def newspaper(b,cx,cy,w,h,title,sub,icon,a,T,t0,rot=0,col=INK):
    if T<t0 or a<=0.01:return
    p=eo((T-t0)/.35);aa=a*p
    card=Image.new('RGBA',(w,h),PAPER+(255,));dc=ImageDraw.Draw(card)
    dc.rectangle([0,0,w,58],fill=INK+(255,));dc.text((w/2,30),'КОСМО-ВЕСТНИК',font=font('serif',36),fill=PAPER+(255,),anchor='mm')
    fs=fitsize(title,'disp',64,w-40);dc.text((w/2,108),title,font=font('disp',fs),fill=col+(255,),anchor='mm')
    dc.text((w/2,160),sub,font=font('semi',26),fill=(90,90,96,255),anchor='mm')
    for k in range(5):dc.line([(24,h-150+k*24),(w-24 if k<4 else w*.6,h-150+k*24)],fill=(170,165,155,255),width=6)
    icon(card,w/2,(h-150+190)/2+6)
    card=card.rotate(rot,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',(card.width+60,card.height+60));sh.paste((0,0,0,150),(30,42,30+card.width,42+card.height),card.getchannel('A'))
    sc=lerp(1.25,1.,eo((T-t0)/.25))
    paste(b,scaled(sh.filter(ImageFilter.GaussianBlur(14)),sc),cx,cy+12,aa);paste(b,scaled(card,sc),cx,cy,aa)
def pin_card(b,cx,cy,w,h,t0,T,rot,body,label,pin=RED,a=1.):
    if T<t0:return
    p=eo((T-t0)/.4);aa=a*p
    if aa<=0:return
    card=Image.new('RGBA',(w,h),PAPER+(255,));body(card)
    dc=ImageDraw.Draw(card);dc.text((w/2,h-34),label,font=font('cap',30),fill=INK+(255,),anchor='mm')
    card=card.rotate(rot,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',(card.width+60,card.height+60));sh.paste((0,0,0,140),(30,40,30+card.width,40+card.height),card.getchannel('A'))
    paste(b,sh.filter(ImageFilter.GaussianBlur(14)),cx,cy+60*(1-p)+10,aa);paste(b,card,cx,cy+60*(1-p),aa)
    py=cy-h/2+12+60*(1-p);paste(b,glowimg(pin,24,.9),cx,py,aa);ImageDraw.Draw(b,'RGBA').ellipse([cx-11,py-11,cx+11,py+11],fill=pin+(int(255*aa),))
def thread(b,p0,p1,T,t0,a,col=RED):
    p=eo((T-t0)/.5)
    if p<=0 or a<=0:return
    d=ImageDraw.Draw(b,'RGBA');pts=[]
    for k in range(21):
        u=k/20*p;pts.append((lerp(p0[0],p1[0],u),lerp(p0[1],p1[1],u)+math.sin(math.pi*u)*36))
    d.line(pts,fill=col+(int(230*a),),width=4)
def wipe_avatar(k,T,cx,cy,S,circ=0.):
    w0,w1=AVW[k]['t0'],AVW[k]['t1']
    iris=eo((T-w0)/.35)*(1-eo((T-(w1-.15))/.3) if T>w1-.15 else 1)
    avatar(b_global[0],k,min(T,w1),cx,cy,S,1,circ,iris)
b_global=[None]
# captions keys
KEYS={'шесть':GOLD,'тысяч.':GOLD,'лун?':RED,'одной.':RED,'муха':TEAL,'прожектора.':GOLD,'девятого':GOLD,'декабря':GOLD,'Ориона':MAG,'три':GOLD,'луны.':GOLD,'инфракрасном.':RED,'Тридцать':GOLD,'часов':GOLD,'Уэбб':TEAL,'четыре':GOLD,'проседал.':RED,'дважды.':GOLD,'кандидата:':TEAL,'пять':GOLD,'семь':GOLD,'Земли.':TEAL,'шампанское':GOLD,'рано:':RED,'пыли.':RED,'комка':RED,'разные.':GOLD,'гладкие':TEAL,'симметричные,':TEAL,'неровные.':RED,'мало:':RED,'два':GOLD,'третий.':GOLD,'кандидаты,':TEAL,'ноль.':RED,'Уэбба':TEAL,'марте':GOLD,'двадцать':GOLD,'седьмого':GOLD,'года.':GOLD,'Земли':TEAL,'ночи?':GOLD,'жёсткое:':RED,'случайными,':RED}
CAPS=build_caps()
def header(b,T):
    chip(b,'ДОСЬЕ · ЭКЗОЛУНЫ',60,92,1,col=PAPER,dot=RED,size=24,center=False)
    mm=int(T//60);ss=T%60
    q=txt(f'JWST · REC {mm:02d}:{ss:05.2f}',24,PAPER,'mono',0,True);paste(b,q,W-60-q.width/2,92,.8)
    if int(T*2)%2==0:ImageDraw.Draw(b,'RGBA').ellipse([W-60-q.width-8,84,W-60-q.width+8,100],fill=RED+(255,))
# ================= SCENES =================
def scenes(b,T):
    b_global[0]=b;al=0.;d=ImageDraw.Draw(b,'RGBA')
    WA0,WA1=AVW['A']['t0'],AVW['A']['t1']
    # ---------- S1 hook 0-3.7 ----------
    if T<3.75:
        a=win(T,0,3.55,.25,.25)
        v=counter_val(T,.25,2.15,6500)
        paste(b,txt(fmt(v),150,GOLD,'monob',0,True,GOLD),540,905,a*eo(T/.25))
        chip(b,'ЧУЖИХ ПЛАНЕТ НАЙДЕНО',540,1010,a*eo((T-.3)/.3),col=PAPER,dot=GOLD,size=30)
        # dot field: 650 dots = 6500 planets
        n=int(650*clamp(v/6500));rr=random.Random(5)
        for k in range(650):
            x=90+(k%50)*18.2;y=1090+(k//50)*21
            if k<n:
                c=[GOLD,TEAL,PAPER,(255,150,90)][rr.randrange(4)]
                d.ellipse([x-5,y-5,x+5,y+5],fill=c+(int(220*a*(1-.55*clamp((T-2.85)/.3))),))
        if T>=2.88:
            pa=win(T,2.9,3.6,.2,.2);glass(b,170,1120,740,250,pa,edge=RED)
            kword(b,'А ЛУН?',540,1230,150,RED,2.92,T,glow=RED,out_t=3.62)
    # ---------- avatar A: square top, shrinks to corner circle at 3.7 ----------
    if WA0-.05<=T<WA1+.3:
        m=eio((T-3.7)/.5)
        cx=lerp(540,195,m);cy=lerp(470,330,m);S=lerp(540,250,m)
        wipe_avatar('A',T,cx,cy,S,circ=m)
    # ---------- S2 «ни одной · муха у прожектора» 3.7-8.45 ----------
    if 3.7<=T<8.6:
        a=win(T,3.72,8.3,.25,.3)
        if T<4.9:
            stamp(b,'0',720,640,3.85,T,RED,190,-8,out_t=4.75)
            kword(b,'НИ ОДНОЙ',540,900,130,PAPER,3.97,T,glow=RED,out_t=4.75)
            chip(b,'ПОДТВЕРЖДЁННЫХ ЭКЗОЛУН',540,1040,win(T,4.1,4.75,.2,.2),col=PAPER,dot=RED,size=30)
        if 4.75<=T<6.95:
            ap=win(T,4.8,6.75,.3,.25)
            fpanel(b,grade(ff('moonzoom',T,4.8)),600,860,820,700,ap,T,4.8,'НАША ЛУНА · РЕАЛЬНАЯ СЪЁМКА',zoom=(1.0,1.12),dur=2.2,edge=PAPER)
            kword(b,'ЛУНУ — НЕ РАЗГЛЯДЕТЬ',540,1340,74,PAPER,5.84,T,out_t=6.75)
        if T>=6.75:
            ap=win(T,6.8,8.35,.3,.3)
            fpanel(b,grade(ff('jupdot',T,6.8)),600,860,820,700,ap,T,6.8,'ПЛАНЕТА СИЯЕТ · ТЕЛЕСКОП',zoom=(1.6,2.1),dur=1.8,edge=GOLD)
            # spotlight rays + fly
            if ap>0:
                lay=Image.new('RGBA',(W,H));dl=ImageDraw.Draw(lay)
                for k in range(12):
                    an=k*math.pi/6+T*.3;dl.line([(600,860),(600+math.cos(an)*420,860+math.sin(an)*330)],fill=(255,240,200,int(60*ap)),width=10)
                comp(b,lay.filter(ImageFilter.GaussianBlur(10)))
                paste(b,glowimg((255,245,220),240,.8*ap),600,860,1)
                fx_=600+150+18*math.sin(T*9);fy_=860-110+14*math.cos(T*11)
                d.ellipse([fx_-6,fy_-4,fx_+6,fy_+4],fill=(20,20,24,int(255*ap)))
                d.ellipse([fx_-10,fy_-9,fx_-1,fy_-2],fill=(230,240,255,int(140*ap)));d.ellipse([fx_+1,fy_-9,fx_+10,fy_-2],fill=(230,240,255,int(140*ap)))
                reticle(b,fx_,fy_,38,ap*eo((T-7.1)/.25),TEAL,T,'МУХА = ЛУНА')
                kword(b,'МУХА У ПРОЖЕКТОРА',540,1340,80,GOLD,7.08,T,glow=GOLD,out_t=8.3)
    # ---------- S3 source card + Orion + 3 moons 8.45-14.5 ----------
    if 8.45<=T<14.6:
        a=win(T,8.5,10.6,.35,.3)
        if a>0:
            p=eo((T-8.5)/.45);y0=300+50*(1-p)
            glass(b,80,y0,920,560,a,edge=GOLD)
            paste(b,txt('The Astrophysical Journal Letters',42,PAPER,'serif',0,False),540,y0+70,a)
            day=1+int(8*eo((T-8.75)/.6));paste(b,txt(f'{day} ДЕКАБРЯ 2026',96,GOLD,'disp',0,True,GOLD),540,y0+200,a)
            paste(b,txt('Vanderburg et al. · JWST NIRCam',34,STEEL,'mono',0,False),540,y0+310,a)
            s='DOI 10.3847/2041-8213/aec1da';n=int(len(s)*clamp((T-9.3)/.8));paste(b,txt(s[:n]+('▌' if int(T*6)%2 else ''),30,TEAL,'mono',0,False),540,y0+380,a)
            stamp(b,'СВЕЖАЯ СТАТЬЯ',540,y0+480,9.93,T,RED,52,-4,out_t=10.55)
        if T>=10.55:
            ap=win(T,10.6,14.4,.35,.25)
            fpanel(b,grade(ff('orionh',T,10.6)),540,820,960,860,ap,T,10.6,'ТУМАННОСТЬ ОРИОНА · ~1500 СВ. ЛЕТ',zoom=(1.0,1.18),dur=3.8,edge=MAG,lcol=MAG)
            if T>=12.6:
                pa=ap*eo((T-12.65)/.3);cx,cy=560,800
                reticle(b,cx,cy,120,pa,GOLD,T,'STORM 58')
                paste(b,sphere(40,(255,140,70)),cx,cy,pa)
                for k,(t0,rad,sp) in enumerate([(13.02,95,2.6),(13.36,140,1.6),(13.62,185,1.0)]):
                    if T>=t0:
                        an=T*sp+k*2.1;pq=eo((T-t0)/.25)*ap
                        d.ellipse([cx-rad,cy-rad*.35,cx+rad,cy+rad*.35],outline=(255,255,255,int(70*pq)),width=2)
                        paste(b,sphere(13+4*k,(200,220,255)),cx+math.cos(an)*rad,cy+math.sin(an)*rad*.35,pq)
                kword(b,'3 ЛУНЫ?',540,1330,150,GOLD,13.5,T,glow=GOLD,out_t=14.35)
    # ---------- S4 young hot planet + Webb 36h + 4 dips 14.45-21.9 ----------
    if 14.45<=T<18.15:
        a=win(T,14.5,17.95,.35,.25)
        mode='red' if T>=16.95 else None
        im=ff('hot',T,14.5)
        if T>=16.95:
            g=grade(im,'red');u=clamp((T-16.95)/.4);hh=int(im.height*u)
            im=im.copy();im.paste(g.crop((0,0,im.width,hh)),(0,0))
        fpanel(b,im,470,760,600,600,a,T,14.5,'ГОРЯЧИЙ ГИГАНТ · СИМУЛЯЦИЯ NASA',zoom=(1.0,1.1),dur=3.5,edge=RED,lcol=RED,circle=True)
        if T>=16.95 and T<17.4:
            yy=460+600*clamp((T-16.95)/.4);d.line([(170,yy),(770,yy)],fill=RED+(int(230*a),),width=5)
        chip(b,'~1 МЛН ЛЕТ',470,380,a*eo((T-14.99)/.3),col=PAPER,dot=GOLD,size=34)
        # thermometer
        ta=a*eo((T-15.6)/.3)
        if ta>0:
            x0=870;d.rounded_rectangle([x0-26,470,x0+26,1060],radius=26,outline=(255,255,255,int(160*ta)),width=4)
            lv=clamp((T-15.69)/1.0);lv=eo(lv);yt=1040-540*lv
            d.rounded_rectangle([x0-14,yt,x0+14,1046],radius=14,fill=lerp_col(GOLD,RED,lv)+(int(240*ta),))
            paste(b,glowimg(RED,70,.7*ta),x0,1046,1);d.ellipse([x0-36,1020,x0+36,1092],fill=RED+(int(255*ta),))
            v=counter_val(T,15.69,16.7,2250);paste(b,txt(f'{fmt(v)} K',52,GOLD,'monob',0,True),x0-10,1150,ta)
        if T>=16.9:kword(b,'СВЕТИТСЯ В ИК',540,1330,104,RED,16.96,T,glow=RED,out_t=17.95)
        else:kword(b,'МОЛОДАЯ И ГОРЯЧАЯ',540,1330,90,PAPER,14.6,T,out_t=16.85)
    if 17.95<=T<21.95:
        a=win(T,18.0,21.75,.3,.3)
        fpanel(b,grade(ff('webb',T,18.0)),540,520,920,520,a,T,18.0,'ТЕЛЕСКОП «УЭББ» · NASA',zoom=(1.0,1.1),dur=3.5,edge=GOLD,lcol=GOLD)
        hrs=int(36*eo((T-18.04)/.9));paste(b,txt(f'{hrs:02d}:00 Ч',64,GOLD,'monob',0,True,GOLD),850,330,a*eo((T-18.04)/.2))
        glass(b,60,880,960,470,a,edge=TEAL)
        paste(b,txt('ЯРКОСТЬ ПЛАНЕТЫ',28,STEEL,'mono',0,False),250,920,a)
        dips=[(.16,.32,.035,'u'),(.42,.45,.035,'u'),(.66,.6,.04,'u'),(.86,.34,.035,'u')]
        lightcurve(b,100,940,880,360,T,19.3,21.6,dips,TEAL,a,base=.18,labels=['4,1σ','10σ','23,8σ','4,7σ'])
        nd=sum(1 for t in (19.66,20.27,20.82,21.28) if T>=t)
        if nd:paste(b,txt(f'ПРОВАЛОВ: {nd}',40,GOLD,'monob',0,True,GOLD),760,920,a)
    # ---------- S5 orbits + sizes 21.9-30.9 ----------
    if 21.85<=T<26.7:
        a=win(T,21.9,26.45,.35,.3);cx,cy=540,760
        if a>0:
            paste(b,sphere(95,(255,130,60),('hot',60,None),.7),cx,cy,a)
            for k,(rad,P,col,lab) in enumerate([(220,.82,GOLD,'0,8 СУТ'),(320,1.5,TEAL,'1,5 СУТ'),(410,3.0,MAG,'3 СУТ')]):
                pk=a*eo((T-21.9-k*.12)/.35)
                d.ellipse([cx-rad,cy-rad*.42,cx+rad,cy+rad*.42],outline=col+(int(150*pk),),width=3)
                an=(T-21.9)*2.4/P+k*2.0
                mx,my=cx+math.cos(an)*rad,cy+math.sin(an)*rad*.42
                if k==0 and T>=22.3:
                    for j in range(10):
                        aj=an-j*.07;paste(b,glowimg(GOLD,14,.5*(1-j/10)*pk),cx+math.cos(aj)*rad,cy+math.sin(aj)*rad*.42,1)
                paste(b,sphere(16+5*k,col),mx,my,pk)
                if k==0 and T>=22.3:reticle(b,mx,my,34,pk*eo((T-22.35)/.25),GOLD,T)
                paste(b,txt(lab,26,col,'monob',0,True),cx+rad*.72,cy+rad*.42+28,pk)
            chip(b,'САМАЯ БЫСТРАЯ ЛУНА',540,300,a*eo((T-22.35)/.3),col=PAPER,dot=GOLD,size=30)
            if T>=24.2:kword(b,'< 1 СУТОК',540,1190,110,GOLD,24.26,T,glow=GOLD,out_t=25.4)
            if T>=25.4:
                stamp(b,'ДВАЖДЫ ×2',540,1210,25.46,T,GOLD,72,-5,out_t=26.45)
    if 26.45<=T<31.05:
        a=win(T,26.5,30.75,.3,.3)
        kword(b,'3 КАНДИДАТА',540,400,120,TEAL,26.61,T,glow=TEAL,out_t=30.7)
        if a>0:
            base_y=960;ER=28
            items=[(140,ER,'ЗЕМЛЯ',(70,140,255),28.05),(330,ER*3,'×3',GOLD,28.15),(570,ER*5,'×5',TEAL,28.65),(850,ER*7,'×7',MAG,29.3)]
            # place: keep within width
            xs=[120,270,520,840];Rs=[ER,int(ER*2.6),int(ER*4.3),int(ER*6.0)]
            early={1:26.75,2:26.98,3:27.2}
            for j,((x_,r_,lab,col,t0),x,R) in enumerate(zip(items,xs,Rs)):
                ta=early.get(j,t0)
                if T>=ta:
                    pa=a*clamp((T-ta)/.15)
                    if lab=='ЗЕМЛЯ':sp=sphere(R,col,None,.5);s_=eback((T-t0)/.4)
                    else:
                        if T<t0:
                            sp=sphere(34,col,None,.9);s_=eback((T-ta)/.35);R=34
                            chip(b,'?',x,base_y+ER*6-150,pa,col=PAPER,dot=col,size=26)
                        else:
                            sp=sphere(R,col,('moonl',30,col),.45);s_=lerp(34/R,1.,eback((T-t0)/.45))
                    bob=0 if T>=t0 else 6*math.sin(T*5+j)
                    paste(b,scaled(sp,max(.05,s_)),x,base_y-R*max(.05,s_)+ER*6+bob,pa)
                    if T>=t0:paste(b,txt(lab,52 if lab!='ЗЕМЛЯ' else 30,col,'disp' if lab!='ЗЕМЛЯ' else 'cap',0,True),x,base_y+ER*6+70,pa*eo((T-t0)/.25))
            d.line([(60,base_y+ER*6+R*0+2+ER*0),(1020,base_y+ER*6+2)],fill=(255,255,255,int(50*a)),width=2)
            chip(b,'РАДИУС · ВЕРОЯТНО РАЗДУТЫ ГАЗОМ',540,1300,a*eo((T-29.6)/.3),col=PAPER,dot=TEAL,size=26)
    # ---------- avatar B ----------
    WB0,WB1=AVW['B']['t0'],AVW['B']['t1']
    if WB0-.05<=T<WB1+.3:
        m=eio((T-33.0)/.5)
        wipe_avatar('B',T,lerp(540,195,m),lerp(470,330,m),lerp(540,250,m),circ=m)
    # ---------- S6 шампанское / пыль / заголовки 30.9-39.4 ----------
    if 30.85<=T<32.7:
        a=win(T,31.0,32.45,.25,.25)
        bottle(b,540,1080,280,a,T,31.25)
        stamp(b,'РАНО',720,1000,31.88,T,RED,110,-10,out_t=32.45)
    if 32.4<=T<35.0:
        a=win(T,32.5,34.8,.3,.25)
        fpanel(b,grade(ff('dust',T,32.5,loop=True)),540,1000,960,600,a,T,32.5,'ПЫЛЬ ОРИОНА · ИК-СНИМОК ESA/NASA',zoom=(1.0,1.12),dur=2.4,edge=RED,lcol=RED)
        if a>0:
            for k in range(3):
                cx,cy=330+k*190,980+(k%2)*70;rr=random.Random(k)
                for j in range(26):
                    an=T*(1.2+.3*j%3)+j;r_=rr.uniform(8,60)
                    d.ellipse([cx+math.cos(an)*r_-5,cy+math.sin(an)*r_*.6-5,cx+math.cos(an)*r_+5,cy+math.sin(an)*r_*.6+5],fill=(240,190,150,int(160*a*eo((T-33.75-k*.1)/.3))))
            kword(b,'СГУСТКИ ПЫЛИ?',540,1340,96,RED,33.75,T,glow=RED,out_t=34.8)
    if 34.8<=T<39.5:
        a=win(T,34.85,39.25,.2,.3)
        def moon_icon(c,x,y):
            sp=sphere(60,(200,215,235));c.alpha_composite(sp,(int(x-sp.width/2),int(y-sp.height/2)))
        def dust_icon(c,x,y):
            dc=ImageDraw.Draw(c);rr=random.Random(3)
            for j in range(60):
                r_=rr.uniform(0,70);an=rr.uniform(0,6.3);dc.ellipse([x+math.cos(an)*r_-6,y+math.sin(an)*r_*.7-6,x+math.cos(an)*r_+6,y+math.sin(an)*r_*.7+6],fill=(150,120,100,200))
        newspaper(b,290,960,440,560,'НАШЛИ 3 ЛУНЫ!','сенсация недели',moon_icon,a,T,34.93,-4)
        newspaper(b,790,990,440,560,'3 КОМКА ПЫЛИ','тоже наука',dust_icon,a,T,35.82,3,col=(120,90,70))
        if T>=35.5:paste(b,txt('VS',90,RED,'disp',0,True,RED),540,700,a*eo((T-35.55)/.25))
        kword(b,'СЛЕГКА РАЗНЫЕ',540,1350,104,GOLD,38.26,T,glow=GOLD,out_t=39.2)
    # ---------- S7 гладкие vs неровные 39.4-44.95 ----------
    if 39.3<=T<45.05:
        a=win(T,39.4,44.8,.3,.3)
        kword(b,'СТАВКА: ЛУНЫ',620,330,84,TEAL,39.45,T,glow=TEAL,out_t=44.8)
        glass(b,60,470,960,400,a,edge=TEAL);glass(b,60,920,960,400,a*eo((T-42.9)/.3),edge=RED)
        paste(b,txt('ЛУНА',34,TEAL,'monob',0,True),150,510,a)
        lightcurve(b,110,520,860,300,T,41.1,42.6,[(.5,.55,.16,'u')],TEAL,a,base=.18,noise=.006,seed=3)
        if T>=41.58:chip(b,'ГЛАДКИЕ',330,800,a*eo((T-41.58)/.25),col=PAPER,dot=TEAL,size=28)
        if T>=42.09:chip(b,'СИММЕТРИЧНЫЕ',720,800,a*eo((T-42.09)/.25),col=PAPER,dot=TEAL,size=28)
        if T>=42.6:mark(b,900,600,42.6,T,TEAL,True,a)
        a2=a*eo((T-42.95)/.3)
        if a2>0:
            paste(b,txt('ПЫЛЬ',34,RED,'monob',0,True),150,960,a2)
            lightcurve(b,110,970,860,300,T,43.1,44.3,[(.5,.55,.18,'r')],RED,a2,base=.18,noise=.02,seed=4)
            if T>=44.09:chip(b,'НЕРОВНЫЕ',540,1250,a2*eo((T-44.09)/.25),col=PAPER,dot=RED,size=28);mark(b,900,1050,44.1,T,RED,False,a2)
    # ---------- S8 evidence board 44.95-54.55 ----------
    if 44.9<=T<54.6:
        a=win(T,45.0,54.35,.3,.3)
        if T<49.95:
            ap=win(T,45.0,49.8,.3,.3)
            fpanel(b,grade(ff('transit',T,45.0)),540,520,900,506,ap,T,45.0,'ТРАНЗИТ · АНИМАЦИЯ NASA',zoom=(1.9,2.05),dur=5,edge=GOLD,lcol=GOLD,fx=.18,fy=.42)
            kword(b,'ЭТОГО МАЛО',540,330,90,RED,45.0,T,glow=RED,out_t=46.2)
        def mbody(col,n):
            def f(c):
                sp=sphere(50,col);c.alpha_composite(sp,(int(c.width/2-sp.width/2),40))
                dc=ImageDraw.Draw(c)
                for j in range(3):
                    x=c.width/2-80+j*80;y=225
                    if j<n:dc.rounded_rectangle([x-28,y-28,x+28,y+28],radius=8,fill=GOLD+(255,));dc.line([(x-14,y+2),(x-4,y+13),(x+15,y-12)],fill=INK+(255,),width=7)
                    else:dc.rounded_rectangle([x-28,y-28,x+28,y+28],radius=8,outline=(150,150,150,255),width=4)
            return f
        if T>=46.2:
            pin_card(b,190,1060,300,330,46.32,T,-3,mbody(TEAL,1),'ЛУНА 1',RED,a)
            pin_card(b,540,1080,300,330,46.8,T,2,mbody(MAG,1),'ЛУНА 2',RED,a)
            pin_card(b,890,1060,300,330,47.88,T,-2,mbody(GOLD,2),'БЫСТРАЯ',GOLD,a)
            thread(b,(190,900),(540,915),T,46.9,a);thread(b,(540,915),(890,900),T,48.0,a,GOLD)
        if T>=49.95:
            ar=win(T,50.0,54.35,.3,.3);glass(b,70,250,940,520,ar,edge=GOLD)
            paste(b,txt('ПРАВИЛО АСТРОНОМОВ',40,GOLD,'cap',0,True),540,310,ar)
            lightcurve(b,120,360,840,240,T,50.4,51.6,[(.2,.5,.05,'u'),(.55,.5,.05,'u'),(.9,.5,.05,'u')],GOLD,ar,base=.15,noise=.006,seed=6)
            if T>=51.6:
                dd=ImageDraw.Draw(b,'RGBA')
                for x in (120+.2*840,120+.55*840):
                    for yy in range(380,640,22):dd.line([(x,yy),(x,yy+10)],fill=PAPER+(int(160*ar),),width=3)
                paste(b,txt('2 СОВПАДЕНИЯ = МОЖЕТ БЫТЬ СЛУЧАЙНОСТЬ',30,PAPER,'cap',0,True),540,700,ar*eo((T-51.66)/.3))
            if T>=53.4:
                x=120+.9*840;pa=ar*eo((T-53.47)/.25)
                reticle(b,x,470,60,pa,GOLD,T,'№3')
                paste(b,txt('?',90,GOLD,'disp',0,True,GOLD),x,470,pa*(.7+.3*math.sin(T*8)))
                kword(b,'НУЖЕН ТРЕТИЙ',540,1340,110,GOLD,53.5,T,glow=GOLD,out_t=54.35)
    # ---------- S9 status + Webb proposal + March 2027 54.55-63.65 ----------
    if 54.5<=T<59.2:
        a=win(T,54.6,59.0,.3,.25)
        glass(b,90,330,900,560,a,edge=TEAL)
        paste(b,txt('СТАТУС ЭКЗОЛУН',40,PAPER,'cap',0,True),540,395,a)
        paste(b,txt('КАНДИДАТОВ',44,TEAL,'cap',0,False),140,520,a,center=False)
        paste(b,txt(str(int(counter_val(T,55.5,56.3,3))),120,TEAL,'monob',0,True,TEAL),860,545,a*eo((T-55.5)/.2))
        paste(b,txt('ПОДТВЕРЖДЕНО',44,RED,'cap',0,False),140,710,a*eo((T-56.9)/.3),center=False)
        if T>=58.4:paste(b,scaled(txt('0',140,RED,'monob',0,True,RED),lerp(1.4,1.,eo((T-58.47)/.25))),860,735,a)
        chip(b,'ЛУЧШИЕ НА СЕГОДНЯ',540,1000,a*eo((T-55.3)/.3),col=PAPER,dot=GOLD,size=34)
        rr=random.Random(5);fa=a*eo((T-54.7)/.4)*(.55 if T<57.1 else .9)
        for k in range(500):
            x=90+(k%50)*18.2;y=1250+(k//50)*16
            c=[GOLD,TEAL,PAPER,(255,150,90)][rr.randrange(4)];tw=.6+.4*math.sin(T*3+k)
            d.ellipse([x-4,y-4,x+4,y+4],fill=c+(int(200*fa*tw),))
        if T>=57.0:
            pa=a*eo((T-57.13)/.3);glass(b,150,1110,780,120,pa,edge=GOLD)
            paste(b,txt('6 500 ПЛАНЕТ : 0 ЛУН',56,GOLD,'disp',0,True,GOLD),540,1170,pa)
    if 59.0<=T<63.75:
        a=win(T,59.1,63.55,.3,.25)
        fpanel(b,grade(ff('webbd',T,59.1)),540,520,900,480,a,T,59.1,'«УЭББ» · АНИМАЦИЯ NASA',zoom=(1.0,1.1),dur=4,edge=GOLD,lcol=GOLD)
        if T<61.4:
            ga=win(T,59.2,61.3,.3,.25);glass(b,120,830,840,400,ga,edge=PAPER)
            paste(b,txt('ЗАЯВКА · ВРЕМЯ НА «УЭББ»',36,PAPER,'cap',0,True),540,880,ga)
            for k in range(4):
                n=clamp((T-59.5-k*.25)/.3);dd=ImageDraw.Draw(b,'RGBA');dd.line([(170,960+k*50),(170+(620 if k<3 else 380)*n,960+k*50)],fill=(255,255,255,int(140*ga)),width=8)
            stamp(b,'ПОДАНО',720,1140,60.69,T,TEAL,64,-6)
        else:
            ga=win(T,61.4,63.5,.3,.25);glass(b,190,820,700,440,ga,edge=GOLD)
            paste(b,txt('РЕШЕНИЕ',34,STEEL,'cap',0,False),540,870,ga)
            months=['ДЕКАБРЬ','ЯНВАРЬ','ФЕВРАЛЬ','МАРТ'];u=clamp((T-61.5)/.8)*3;k=int(u);fr_=u-k
            for j in range(-1,2):
                idx=min(3,max(0,k+j))
                if 0<=k+j<=3:
                    yy=1010+(j-fr_ if k<3 else j)*90;aa=ga*(1-min(1,abs(j-(fr_ if k<3 else 0))*.75))
                    paste(b,txt(months[k+j],88 if j==0 else 60,GOLD if months[k+j]=='МАРТ' else PAPER,'disp',0,True),540,yy,aa)
            if T>=62.34:paste(b,txt('2027',72,GOLD,'monob',0,True,GOLD),540,1180,ga*eo((T-62.34)/.25))
    # ---------- S10 avatar C + night sky with 3 moons 63.6-end ----------
    WC0=AVW['C']['t0'];WC1=WC0+1.55
    if WC0-.05<=T<WC1+.3:
        iris=eo((T-WC0)/.35)*(1-eo((T-(WC1-.15))/.3) if T>WC1-.15 else 1)
        avatar(b,'C',min(T,WC1),540,470,540,1,0,iris)
    if T>=63.7:
        big=eio((T-65.05)/.6)
        a=eo((T-63.75)/.4)
        cy=lerp(1060,820,big);hh=int(lerp(520,1180,big));ww=int(lerp(900,1000,big))
        sky=grade(ff('night',T,63.75,speed=.7,loop=False))
        fpanel(b,sky,540,cy,ww,hh,a,T,63.75,'НАШЕ НЕБО · СЪЁМКА NPS',zoom=(1.05,1.18),dur=5,edge=(90,120,255),lcol=(90,120,255),fy=.6)
        if T>=65.3:
            for k,(t0,R,x,y) in enumerate([(65.44,92,700,cy-hh*.28),(65.62,58,380,cy-hh*.36),(65.8,38,520,cy-hh*.16)]):
                if T>=t0:
                    p=eback((T-t0)/.45);pa=a*clamp((T-t0)/.2)
                    sp=sphere(R,(220,228,245),('moonl',(int((T-t0)*25)+k*150)%len(FR['moonl']),None),.45)
                    paste(b,scaled(sp,max(.05,p)),x,y+6*math.sin(T*.8+k),pa)
        kword(b,'КАКИМИ БЫ СТАЛИ',540,1330,94,PAPER,66.46,T)
        kword(b,'НАШИ НОЧИ?',540,1440,110,GOLD,66.97,T,glow=GOLD)
    return al
def mark(b,cx,cy,t0,T,col,ok,a):
    p=eo((T-t0)/.3);aa=a*clamp((T-t0)/.12)
    if aa<=0:return
    sc=lerp(1.6,1.,p);r=46*sc;d=ImageDraw.Draw(b,'RGBA')
    paste(b,glowimg(col,int(70*sc),.6*aa),cx,cy,1)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=col+(int(255*aa),),width=6)
    if ok:d.line([(cx-r*.45,cy+r*.02),(cx-r*.1,cy+r*.38),(cx+r*.5,cy-r*.35)],fill=col+(int(255*aa),),width=9)
    else:d.line([(cx-r*.4,cy-r*.4),(cx+r*.4,cy+r*.4)],fill=col+(int(255*aa),),width=9);d.line([(cx-r*.4,cy+r*.4),(cx+r*.4,cy-r*.4)],fill=col+(int(255*aa),),width=9)
def lerp_col(c1,c2,p):return tuple(int(lerp(c1[i],c2[i],p)) for i in range(3))
CAPOFF=[(66.4,99)]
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
