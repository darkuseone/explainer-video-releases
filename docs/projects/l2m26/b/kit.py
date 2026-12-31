# Shared engine of l2m26 «Не бери трубку!» and l2m27 «Мам, я у друга»: the look of l2m22 («Не выключай комп!») cut faster.
# Desk + CRT + captions + phone come from l2m22/b/r.py (loaded as R); the end card is the finished one of l2m22, dropped in from the top.
import importlib.util, json, math, os, subprocess, sys, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
K=os.path.dirname(os.path.abspath(__file__))+'/'
sp=importlib.util.spec_from_file_location('r22',K+'../../l2m22/b/r.py'); R=importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
C,D=R.C,R.D; W,H,FPS=R.W,R.H,R.FPS; ease,eout,back,lerp=R.ease,R.eout,R.back,R.lerp
SH=K+'shots/'; META=json.load(open(SH+'meta.json')); OFF=R.OFF; COVER=3; DROP=0.30
R.SHD.insert(0,SH); R.META.update(META); AMB=(255,138,46)

class V: pass
v=V()                                   # the current video: B, WD, SC, AV0, TOT ...
def setup(B,scenes_fn,key,tail,tops=(),clock=None):
    v.B=B; v.WD=R.WD=json.load(open(B+'../v/words.json')); v.AV0=R.AV0=round(v.WD[-1][1]+OFF+tail,2)
    v.CTA0=v.AV0+DROP+0.04; v.TOT=round(v.CTA0+R.WC[-1][1]+1.0,2); v.NF=COVER+int(round(v.TOT*FPS)); v.tops=tops
    if clock: R.clock_time=clock
    v.SC=scenes_fn(); R.SC=tuple((s[0],s[1]) for s in v.SC); R.CY_={s[1]:s[2] for s in v.SC}; R.KEY=key; R.DISP={}; R.GROUPS=R.build_groups()
def w(i): return v.WD[i][0]+OFF
def e(i): return v.WD[i][1]+OFF
def c(i): return w(i)-0.08

# ---------- pictures ----------
def fr(shot,i): return R.fr(shot,i)
def seq(shot,rel,a=1,b_=None): return R.seq(shot,rel,a,b_)
def mob(shot,rel,src=0.0): return R.load(shot,min(META[shot],1+int((src+max(0,rel))*FPS+1e-6)))
@functools.lru_cache(None)
def gen(path):
    im=Image.open(path).convert('RGB'); im=im.resize((1440,int(im.height*1440/im.width)),Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=2.2,percent=60,threshold=2))
def M_still(im,z,cx,cy,rot=0.0,dx=0.0,dy=0.0):
    """still (px of the 1440 copy) -> frame; cx,cy in 0..1 = the point in the centre of the frame"""
    s=max(W/im.width,H/im.height)*z; hw,hh=W/2/s,H/2/s; X=min(max(cx*im.width,hw),im.width-hw); Y=min(max(cy*im.height,hh),im.height-hh)
    c_,s_=math.cos(math.radians(rot))*s,math.sin(math.radians(rot))*s
    return np.array([[c_,-s_,W/2-c_*X+s_*Y+dx],[s_,c_,H/2-s_*X-c_*Y+dy]],np.float32)
def shot(im,M,k=1.0,tint=(1,1,1)):
    a=C.dec(np.asarray(im)); f=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC if M[0,0]>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return np.maximum(0,f)*np.array(tint,np.float32)*k
def push(name,t,t0,t1,a,b,**k):
    """slow camera move over a still: a,b = (zoom,cx,cy)"""
    u=ease((t-t0)/(t1-t0+0.15)); z,x,y=[lerp(p,q,u) for p,q in zip(a,b)]; im=gen(v.B+'gen/'+name+'.jpg') if '/' not in name else gen(name)
    return im,M_still(im,z,x,y,rot=0.15*math.sin(t*1.1),dx=1.6*math.sin(t*1.3),dy=1.4*math.sin(t*1.7))
to_img=R.to_img; radial=R.radial
def pt(M,x,y): p=M@np.array([x*2.0,y*2.0,1.0]); return float(p[0]),float(p[1])      # 720x1280 coords of the generated still -> frame
# ---------- the desk of l2m22 ----------
def tube_wide(t,t0,t1,content,z=(1.05,1.25),cy=(1470,1590),glow=8.5,amb=0.5,power=1.0,ck=1.0,gain=1.35,name='desk_night'):
    u=ease((t-t0)/(t1-t0+0.15)); dx,dy=R.drift(t); M=C.cam(lerp(800,880,u)+dx,lerp(cy[0],cy[1],u)+dy,lerp(z[0],z[1],u),rot=0.2*math.sin(t*0.7))
    q=[(content,power,gain,True)] if power>0.001 else [None]
    return R.room(name,M,q,t,amb,glow*(power if power>0 else 1),ck=ck),M
def tube_close(t,t0,t1,content,z=(1.0,1.12),cx=(793,846),cy=(1300,1290),glow=7.5,amb=0.4,power=1.0,ck=1.0,gain=1.35):
    u=ease((t-t0)/(t1-t0+0.15)); dx,dy=R.drift(t); M=C.cam(lerp(cx[0],cx[1],u)+dx,lerp(cy[0],cy[1],u)+dy,lerp(z[0],z[1],u))
    q=[(content,power,gain,True)] if power>0.001 else [None]
    return R.room('desk_close',M,q,t,amb,glow*(power if power>0 else 1),ck=ck),M
def phone(t,t0,t1,g,py=800,k=0.93,rise=None):
    """the present: the recording in the iPhone, the same dark desk behind it"""
    up=1.0 if rise is None else eout((t-rise)/0.45); y=lerp(2300,py,up)+4*math.sin(t*1.7); kk=k*lerp(1.0,1.035,ease((t-t0)/(t1-t0+0.1)))
    b=to_img(R.lit(R.bg_now(),g,540,int(y)//8*8,1.0)); R.put_phone(b,g,540,y,k=kk); return b
def note(b,t,t0,y,s='ЗАПИСЬ С ТЕЛЕФОНА  ·  L2META, НЕОФИЦИАЛЬНЫЙ СЕРВЕР'):
    L=R.mlab(R.typed(s,t,t0,70),24,0.7); b.alpha_composite(L,(int(W/2-L.width/2),int(y)))
def sign(b,t,t0,x,y,l1,l2,k=1.0,t1=None):
    if t<t0 or (t1 and t>t1): return
    P=R.sign_img(k,l1,l2); s=lerp(0.6,1.0,back((t-t0)/0.28)); L=R.scaled(P,s) if abs(s-1)>0.004 else P; pad=int(60*k)
    b.alpha_composite(D.with_alpha(L,min(1,(t-t0)/0.1)),(int(x-L.width/2),int(y+3*math.sin(t*2.2)-(P.height-pad)*s)))
def digits(f,t,s,y=430,k=0.95,h=232):
    """big amber alarm-clock digits, light on the wall"""
    L=D.stamp_img(s,h,glow=0.9); return f+R.light_layer(L,540,y,None,k)
@functools.lru_cache(maxsize=64)
def hud(txt,q,col=(255,138,46),wd=900):
    """slim progress plate: the boss / the bill"""
    q=q/200.0; hh=118; P=Image.new('RGBA',(wd,hh),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((1,1,wd-2,hh-2),radius=22,fill=(17,12,9,238),outline=D.STAMP+(255,),width=3)
    d.text((34,38),txt,font=D.LORA(42),fill=D.CAPC+(255,),anchor='lm'); d.text((wd-34,38),f'{int(round(q*100))}%',font=D.MONOB(40),fill=col+(255,),anchor='rm')
    d.rounded_rectangle((34,76,wd-34,96),radius=10,fill=(66,46,34,255)); x=34+(wd-68)*q
    if x>44: d.rounded_rectangle((34,76,x,96),radius=10,fill=col+(255,))
    return P
def put(b,P,cx,cy,a=1.0): b.alpha_composite(D.with_alpha(P,a),(int(cx-P.width/2),int(cy-P.height/2)))
def shade_top(b): b.alpha_composite(R.top_shade()); return b

# ---------- frame ----------
_end=functools.lru_cache(maxsize=4)(lambda i: Image.open(f'{SH}end/f{max(1,min(META["end"],i)):04d}.jpg').convert('RGB'))
@functools.lru_cache(None)
def last_story():
    b=story(v.AV0-0.01); b.alpha_composite(R.vignette()); return b.convert('RGB')
def story(t):
    s=max((x for x in v.SC if x[0]<=t+1e-9),key=lambda x:x[0]); b=s[1](t)
    if v.tops:
        for t0,t1,txt in v.tops:
            if t0<=t<t1: x=txt(t) if callable(txt) else R.typed(txt,t,t0+0.04,44); b.alpha_composite(R.mlab(x,32,0.75),(56,150)) if x else None
    return b
def frame(t):
    if t<v.AV0:
        b=story(t); b.alpha_composite(R.vignette()); R.draw_captions(b,t); return R.grain(b,int(round(t*FPS)))
    u=t-v.AV0
    if u<DROP:                                            # the card falls from the top, blurred along the way
        y=int(-H*(1-(u/DROP)**2)); card=np.asarray(_end(9)); n=int(min(300,2*H*u/DROP**2/FPS*0.6))//2*2+1
        if n>3: card=cv2.blur(card,(1,n))
        o=np.asarray(last_story()).astype(np.float32)*(1-0.55*ease(u/DROP)); o=o.astype(np.uint8); y1=H+y
        if y1>0: o[:y1]=card[H-y1:]
        return Image.fromarray(o)
    return _end(1+int(round((u-DROP)*FPS)))
def cover_text(b,lines):
    for s,yy,col,sz in lines:
        f=D.LORA(sz)
        while f.getlength(s)>950: sz-=2; f=D.LORA(sz)
        T=D.text_img(s,f,col+(255,),shadow=0.95,pad=44,spacing=2); b.alpha_composite(T,(int(W/2-T.width/2),int(yy-T.height/2)))
    b.alpha_composite(R.vignette()); return R.grain(b,4)
def main(cover_fn):
    cov=functools.lru_cache(None)(cover_fn); at=lambda fi: cov() if fi<COVER else frame((fi-COVER)/FPS); a=sys.argv
    if a[1]=='still':
        for x in a[3:]: frame(float(x)).save(f'{a[2]}_{float(x):06.2f}.jpg',quality=92)
    elif a[1]=='sheet':                                   # sheet out.jpg t0 t1 step
        ts=np.arange(float(a[3]),float(a[4]),float(a[5])); s=Image.new('RGB',(8*240,math.ceil(len(ts)/8)*427))
        for i,x in enumerate(ts): im=frame(float(x)).resize((240,427)); ImageDraw.Draw(im).text((4,4),f'{x:.2f}',font=D.MONOB(22),fill=(255,255,0)); s.paste(im,(i%8*240,i//8*427))
        s.save(a[2],quality=88)
    elif a[1]=='cover': cov().save(a[2])
    else:
        f0,f1,out=int(a[1]),min(int(a[2]),v.NF),a[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','ffv1','-level','3',out],stdin=subprocess.PIPE)
        for f in range(f0,f1): p.stdin.write(at(f).tobytes())
        p.stdin.close(); p.wait()
