# Engine of l2m34 / l2m35: kit4.py (l2m30) + the cuts of l2m33, windows and items drawn the way the game shows them. No generated pictures.
import os,sys,json,math,functools
Q5=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(Q5+'../../l2m30/b'))
from kit4 import *
import kit
S5=Q5+'shots/'; M5=json.load(open(S5+'meta.json')); R.SHD.insert(0,S5); R.META.update(M5); META.update(M5)
LOW=('dusk','dusk2','dusk3','dw_grass','dw_front','dw_up','red_boss','red_walk')      # these clips had subtitles at 0.74-0.83 of the height: keep that band out of the frame
def g(n,t,t0,t1,a=1,p=(1.0,0.5,0.5),q=(1.10,0.5,0.48),k=1.5,sp=1.0,b_=None,**kw):
    if n in LOW: p,q=[(max(1.36,z*1.30),x,min(y,0.735-0.5/max(1.36,z*1.30))) for z,x,y in (p,q)]
    return fm(seq(n,(t-t0)*sp,a,b_),t,t0,t1,p,q,k,**kw)
def vcrop(a,cx,cy=0.5,z=1.0):
    """4:3 / 16:9 game frame -> vertical"""
    h,w_=a.shape[:2]; hh=h/z; ww=hh*9/16; x=min(max(cx*w_-ww/2,0),w_-ww); y=min(max(cy*h-hh/2,0),h-hh); s=H/hh; o=cv2.warpAffine(a,np.array([[s,0,-x*s],[0,s,-y*s]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); return cv2.addWeighted(o,1.5,cv2.GaussianBlur(o,(0,0),2.6),-0.5,0)
def gv(n,t,t0,t1,a=1,cx=0.5,p=(1.0,0.5,0.5),q=(1.10,0.5,0.48),k=1.5,sp=1.0,**kw): return fm(vcrop(np.asarray(seq(n,(t-t0)*sp,a)),cx),t,t0,t1,p,q,k,**kw)
def shook(f,t,q,a=16): d=t-q; return np.roll(f,(int(a*math.exp(-d*5)*math.sin(t*70)),int(a*math.exp(-d*5)*math.cos(t*83))),(0,1)) if 0<=d<1 else f
# ---------- the sword: the item icon of the phone recording ----------
@functools.lru_cache(maxsize=32)
def icon(s):
    a=Image.open(S5+'p_wshop/f0320.jpg').convert('RGB').crop((1180,710,1239,769)).resize((s,s),Image.LANCZOS); a=a.filter(ImageFilter.UnsharpMask(3,120,2)); m=Image.new('L',(s,s),0); ImageDraw.Draw(m).rounded_rectangle((0,0,s-1,s-1),radius=s//9,fill=255)
    P=Image.new('RGBA',(s+20,s+20),(0,0,0,0)); ImageDraw.Draw(P).rounded_rectangle((0,0,s+19,s+19),radius=s//9+8,fill=(16,11,9,255),outline=AMB+(255,),width=5); P.paste(a.convert('RGBA'),(10,10),m); return P
def beam(f,x,y,q=1.0,wd=90,h=900):
    """light over an item on the ground (linear frame)"""
    if q<=0: return f
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v_=np.clip((yy-(y-h))/h,0,1)**1.6*(yy<y); m=np.exp(-((xx-x)/wd)**2)*v_*0.75+np.exp(-((xx-x)/(wd*2.6))**2-((yy-y)/(wd*0.55))**2)*0.9; return f+(m*q)[...,None]*np.array((1.0,0.46,0.12),np.float32)
def drop(b,t,x,y,s=210,name='Меч',a=1.0):
    """an item lying on the ground, drawn like the mobile client draws loot: icon + name"""
    if a<=0: return
    put(b,icon(s),x,y+5*math.sin(t*3.1),a); put(b,_plate(name,'',int(s*0.20),1,0),x,y-s*0.80+5*math.sin(t*3.1),a)
from kit4 import _plate
# ---------- party window ----------
NINE=('Tank_Vasya','Hil_ne_spit','Legolaz','Klubnichka','Gnomich','xXx_Killer_xXx','BD_Masha','SWS_Petya','Ты')
@functools.lru_cache(maxsize=256)
def _party(hp,wd=640):
    s=42; lh=100; P=Image.new('RGBA',(wd,lh*len(hp)+28),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,wd-2,P.height-2),radius=16,fill=(12,10,10,226),outline=(150,112,74,255),width=3)
    for i,(n,q) in enumerate(hp):
        y=18+i*lh; off=q<0; c_=(120,110,102,255) if off else (247,242,232,255); d.text((26,y+22),n,font=ui(s),fill=c_,anchor='lm'); d.text((wd-26,y+22),'не в сети' if off else f'{q}%',font=ui(30),fill=(225,70,48,255) if off else (255,138,46,255),anchor='rm')
        d.rounded_rectangle((26,y+50,wd-26,y+68),radius=9,fill=(58,30,26,255)); x=26+(wd-52)*max(0,q)/100
        if q>2: d.rounded_rectangle((26,y+50,x,y+68),radius=9,fill=(206,52,40,255))
    return P
def party(b,t,t0,hp,x=540,y=430): u=eout((t-t0)/0.2); put(b,_party(tuple((n,int(round(q))) for n,q in hp)),x,y-40*(1-u),u)
# ---------- window of the game ----------
def win(wd,hh,title):
    P=Image.new('RGBA',(wd,hh),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,wd-2,hh-2),radius=18,fill=(14,11,10,240),outline=(150,112,74,255),width=4); d.text((34,46),title,font=D.LORA(50),fill=D.CAPC+(255,),anchor='lm'); d.line((20,88,wd-20,88),fill=(110,82,56,255),width=2); return P,d
def button(d,box,txt,on=0): d.rounded_rectangle(box,radius=14,fill=(196,92,24,255) if on else (44,33,27,255),outline=AMB+(255,) if on else (120,92,66,255),width=3); d.text(((box[0]+box[2])/2,(box[1]+box[3])/2),txt,font=ui(38),fill=(255,244,228,255),anchor='mm')
def money(b,s_,y,size=170,col=None,a=1.0,strike=0.0,x=540):
    """a price across the frame"""
    f=D.LORA(size)
    while f.getlength(s_)>960: size-=2; f=D.LORA(size)
    T=D.text_img(s_,f,(col or D.CAPC)+(255,),shadow=0.95,pad=44,spacing=2)
    if strike>0: d=ImageDraw.Draw(T); y0=T.height/2; d.line((36,y0,36+(T.width-72)*min(1,strike),y0-6),fill=(226,62,40,255),width=14)
    put(b,T,x,y,a)
def dark(f,k=0.35): return f*k
