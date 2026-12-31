"""Corner mark of the L2 videos: META logo, «мобильный сервер L2Meta», «ссылка в шапке профиля». Comes and goes (docs/L2M_RULES.md, «Вотермарка»).
wm.draw(b, t, [(start, length), ...]) on the RGBA frame; wm.plan(scene_starts, end_card_time) proposes the schedule."""
import os,functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D_=os.path.dirname(os.path.abspath(__file__))+'/'; F_=D_+'../fonts/'
X1,Y0,OP=1032,178,0.92                                     # right edge, top, opacity: right of the year label, above signs and clocks, away from the buttons and captions of the apps
IN_,OUT_=0.36,0.30
def _f(s,wt): f=ImageFont.truetype(F_+'Inter-VariableFont_opsz,wght.ttf',s); f.set_variation_by_axes([14,wt]); return f
@functools.lru_cache(None)
def logo(wd):
    im=Image.open(D_+'../projects/l2m07/b/assets/end_logo.png').convert('RGB').crop((215,640,865,960)); a=np.asarray(im).astype(np.float32); al=np.clip((a.max(2)-34)*5.0,0,255).astype(np.uint8)
    a=np.clip(a*np.array((1.75,1.55,1.40))+26,0,255).astype(np.uint8); L=Image.fromarray(a).convert('RGBA'); L.putalpha(Image.fromarray(al)); L=L.crop((12,8,640,300)); return L.resize((wd,int(L.height*wd/L.width)),Image.LANCZOS)
@functools.lru_cache(None)
def mark():
    f1,f2=_f(25,650),_f(25,500); a,c='мобильный сервер L2Meta','ссылка в шапке профиля'; lg=logo(158); tw=int(max(f1.getlength(a),f2.getlength(c))); w=22+lg.width+20+tw+26; h=100; S=3; pad=16
    P=Image.new('L',(w*S,h*S),0); ImageDraw.Draw(P).rounded_rectangle((0,0,w*S-1,h*S-1),radius=24*S,fill=255); m=P.resize((w,h),Image.LANCZOS)
    o=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); sh=Image.new('L',o.size,0); sh.paste(m,(pad,pad)); o.putalpha(sh.filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.35)))
    g=Image.new('RGBA',(w,h),(15,11,9,255)); g.putalpha(m.point(lambda v:int(v*0.66))); o.alpha_composite(g,(pad,pad))
    e=Image.new('L',(w*S,h*S),0); ImageDraw.Draw(e).rounded_rectangle((S//2,S//2,w*S-S,h*S-S),radius=24*S,outline=255,width=2*S); r=Image.new('RGBA',(w,h),(255,138,46,255)); r.putalpha(e.resize((w,h),Image.LANCZOS).point(lambda v:int(v*0.55))); o.alpha_composite(r,(pad,pad))
    o.alpha_composite(lg,(pad+22,pad+(h-lg.height)//2)); d=ImageDraw.Draw(o); x=pad+22+lg.width+20; d.text((x,pad+33),a,font=f1,fill=(255,250,242,255),anchor='lm'); d.text((x,pad+67),c,font=f2,fill=(255,164,92,255),anchor='lm'); return o,pad
def level(t,times):
    for s,n in times:
        if s<=t<s+n: return min(1,(t-s)/IN_),min(1,(s+n-t)/OUT_)
    return 0,0
def draw(b,t,times):
    a,z=level(t,times)
    if a<=0: return
    u=1-(1-a)**3; k=min(u,z)*OP; P,pad=mark(); L=P.copy(); L.putalpha(P.getchannel('A').point(lambda v:int(v*k))); b.alpha_composite(L,(int(X1-P.width+pad+26*(1-u)),Y0-pad))
def plan(starts,av0,first=4.0,step=14.0,n=3.8,gap=3.0):
    """first mark on the first cut after `first` s, the next ones on the cuts nearest to every `step` s, nothing in the last `gap` s before the end card"""
    o=[]; q=first
    while True:
        c=[s for s in starts if s>=max(first,q-(3 if o else 0)) and s+n<=av0-gap]
        if not c: return o
        s=min(c,key=lambda s:abs(s-q)); o.append((s,n)); q=s+step
