
# ===================== l2m22 story: «Phosphor Vigil» =====================
TB,TB2,TB3,TC,TC2,TD,TD2,TD3,TE,TF,TG,TG2,TH,TI=c(8),c(15),c(19),c(27),c(35),c(40),c(45),w(48)-0.16,c(50),c(58),c(67),c(76),c(81),c(86)
TOFF=w(91)-0.02         # «выключить»: the CRT is switched off for good
COFF=0.62               # length of the CRT switch-off

@functools.lru_cache(None)
def st(name,merge=False): return C.Still(name,merge_phone=merge,warm=name!='desk_morning')
@functools.lru_cache(maxsize=48)
def fr(shot,i):
    n=META[shot]; i=max(1,min(n,i)); return cv2.cvtColor(cv2.imread(fpath(shot,i)),cv2.COLOR_BGR2RGB)
def seq(shot,rel,a=1,b_=None):
    """forward, then ping-pong inside [a,b]: the picture on the tube never freezes"""
    b_=b_ or META[shot]; n=b_-a; k=int(max(0,rel)*FPS+1e-6)%(2*n); return fr(shot,a+(k if k<=n else 2*n-k))
def crowd(rel):
    k=int(max(0,rel)*FPS+1e-6)
    return fr('mk_d',14+k) if k<=44 else fr('mk_b',min(28,k-44))
def drift(t,a=2.2): return a*math.sin(t*0.9)+a*0.6*math.sin(t*1.7+1.0),a*0.8*math.sin(t*1.1+0.5)

# ---------- light helpers ----------
def rgbl(col): return np.array([(x/255.0)**2.2 for x in col],np.float32)
def light_layer(rgba,cx,cy,tex=None,k=1.0):
    """an RGBA sprite as light in linear space (numpy, frame size); tex = wall texture it falls on"""
    L=np.zeros((H,W,3),np.float32); x,y=int(cx-rgba.width/2),int(cy-rgba.height/2)
    x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+rgba.width),min(H,y+rgba.height)
    if x1<=x0 or y1<=y0: return L
    a=np.asarray(rgba)[y0-y:y1-y,x0-x:x1-x]; l=C.dec(a[...,:3])*(a[...,3:4]/255.0).astype(np.float32)*k
    if tex is not None: l=l*tex[y0:y1,x0:x1,None]
    L[y0:y1,x0:x1]=l; return L
def wall_tex(S,M,amt=0.55):
    r_=C.warp(S.base[...,0],M)+0.002; m=cv2.blur(r_,(61,61)); return (1-amt+amt*np.clip(r_/m,0.3,1.9)).astype(np.float32)
@functools.lru_cache(maxsize=8)
def radial(cx,cy,rx,ry,p=2.0):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=((xx-cx)/rx)**2+((yy-cy)/ry)**2; return np.exp(-d*p).astype(np.float32)
@functools.lru_cache(maxsize=400)
def clock_rgba(s,colon=True):
    s2=s if colon else s.replace(':',' ')
    M_=D.seg_mask('88:88',150); I=Image.new('RGBA',(620,250),(0,0,0,0))
    G_=D.seg_mask('88:88',150,ghost=True); gh=Image.new('RGBA',G_.size,D.STAMP+(0,)); gh.putalpha(G_.point(lambda v:int(v*0.05)))
    S_=D.stamp_img(s,150,glow=0.55); x=310-S_.width//2; y=125-S_.height//2
    I.alpha_composite(gh,(310-gh.width//2,125-gh.height//2))
    if not colon:
        a=np.asarray(S_).copy(); mid=S_.width//2; a[:,mid-30:mid+22,3]=0; S_=Image.fromarray(a)
    I.alpha_composite(S_.crop((max(0,-x),max(0,-y),min(S_.width,620-x),min(S_.height,250-y))),(max(0,x),max(0,y))); return np.asarray(I)
def hm(m): m=int(m)%1440; return f'{m//60:02d}:{m%60:02d}'
def clock_time(t):
    """minutes of the day on the alarm clock"""
    if t<TB:
        k=ease((t-(w(3)-0.1))/(w(7)+0.18-(w(3)-0.1))); return 23*60+12+k*(4*60+35)
    if t<TC: return 19*60+30+ease((t-(w(24)-0.1))/(TC-w(24)))*160
    if t<TD: return 23*60+58+(1 if t>TC2 else 0)
    if t<TE: return 5*60+31
    if t<TF: return 7*60+12
    return 20*60+26

# ---------- the sign over the seller ----------
@functools.lru_cache(maxsize=8)
def sign_img(k=1.0,l1='ПРОДАЮ',l2='МЕЧ'):
    f=D.LORA(int(66*k)); sp=f.getlength(' '); w1,w2=f.getlength(l1),f.getlength(l2); pw=int(w1+sp+w2+84*k); ph=int(112*k); tl=int(24*k); pad=int(60*k)
    P=Image.new('RGBA',((pw+2*pad)*2,(ph+tl+2*pad)*2),(0,0,0,0)); d=ImageDraw.Draw(P); x0,y0,x1,y1=pad*2,pad*2,(pad+pw)*2,(pad+ph)*2; xm=(x0+x1)//2
    shp=lambda dr,g,**a: (dr.rounded_rectangle((x0-g,y0-g,x1+g,y1+g),radius=int(20*k)*2+g,**a),dr.polygon([(xm-tl*2-g,y1+g-2),(xm+tl*2+g,y1+g-2),(xm,y1+tl*2+g*1.4)],**a))
    shp(d,3,fill=D.STAMP+(255,)); shp(d,-3,fill=(17,12,9,255)); P=P.resize((P.width//2,P.height//2),Image.LANCZOS)
    gl=Image.new('RGBA',P.size,D.STAMP+(0,)); gl.putalpha(P.getchannel('A').filter(ImageFilter.GaussianBlur(int(22*k))).point(lambda v:int(v*0.55)))
    gl.alpha_composite(P); d=ImageDraw.Draw(gl); yy=pad+ph/2-2*k
    d.text((pad+42*k,yy),l1,font=f,fill=D.CAPC+(255,),anchor='lm'); d.text((pad+42*k+w1+sp,yy),l2,font=f,fill=D.STAMP+(255,),anchor='lm')
    return gl
def put_sign(b,cx,ytip,a=1.0,s=1.0,k=1.0):
    """ytip = where the tail of the sign points"""
    if a<=0.01: return
    P=sign_img(k); pad=int(60*k); L=scaled(P,s) if abs(s-1)>0.004 else P
    b.alpha_composite(D.with_alpha(L,a),(int(cx-L.width/2),int(ytip-(P.height-pad)*s)))
def flick_off(t,t0):
    u=t-t0
    if u<0: return 1.0
    sq=(0.35,0.9,0.15,0.6,0.1,0.35,0.0); k=int(u/0.045); return sq[k] if k<len(sq) else 0.0
def burn(t,t0,dur=0.22):
    u=t-t0
    if u<0: return 0.0
    if u>=dur: return 1.0
    sq=(0.0,0.6,0.15,0.9,0.4,1.0); return sq[min(len(sq)-1,int(u/dur*len(sq)))]

# ---------- the desk ----------
def room(name,M,q,t,amb,glow,ck=1.0,merge=False,wall=None,bloom=0.22,amb_tint='night'):
    S=st(name,merge); f=C.compose(S,M,q,amb=amb,glow=glow,t=t,bloom=bloom,amb_tint=amb_tint)
    if ck>0:
        s_=hm(clock_time(t)); f+=C.clock_layer(name,M,clock_rgba(s_,colon=(t%1.0)<0.6 or t<TB))*ck
    if wall is not None:                                                  # digits / light projected on the wallpaper
        rgba,cx,cy,k=wall; f+=light_layer(rgba,cx,cy,wall_tex(S,M),k)
        f+=(C.warp(S.base,M)*radial(cx,cy,620,420)[...,None])*rgbl(D.STAMP)*2.2*k
    return f
def to_img(f): return Image.fromarray(C.enc(f)).convert('RGBA')
def xy(M,x,y): p=M@np.array([x,y,1.0]); return float(p[0]),float(p[1])
MON=(820,1720); MONTOP=(822,1412)          # monitor centre / top edge of its case (desk_* wide stills)

def scene_A(t):
    k=ease(t/(TB+0.3)); dx,dy=drift(t); M=C.cam(lerp(792,872,k)+dx,lerp(1470,1590,k)+dy,lerp(1.04,1.28,k),rot=0.25*math.sin(t*0.7))
    big=D.stamp_img(hm(clock_time(t)),232,glow=0.9)
    return to_img(room('desk_night',M,[(seq('mk_a',t,1,100),1,1.35,True)],t,0.50,8.5,wall=(big,540,430,0.95)))
def scene_B1(t):
    k=ease((t-TB)/(TB2-TB+0.2)); dx,dy=drift(t); M=C.cam(lerp(793,846,k)+dx,lerp(1330,1290,k)+dy,lerp(1.0,1.11,k))
    return to_img(room('desk_close',M,[(crowd(t-TB),1,1.35,True)],t,0.40,7.5))
def scene_B2(t):
    k=ease((t-TB2)/(TB3-TB2+0.2)); dx,dy=drift(t); M=C.cam(lerp(700,800,k)+dx,1000+dy,1.42)
    return to_img(room('desk_close',M,[(seq('mk_c',t-TB2),1,1.4,True)],t,0.40,7.5))
def cam_sign(t): dx,dy=drift(t); return C.cam(954+dx,1540+dy,lerp(1.30,1.42,ease((t-TB3)/3.0)),rot=0.2*math.sin(t*0.6))
def scene_B3(t):
    M=cam_sign(t); b=to_img(room('desk_night',M,[(seq('mk_c',t-TB2),1,1.4,True)],t,0.50,8.5))
    p=back((t-(w(19)+0.02))/0.3) if t>w(19) else 0.0; x,y=xy(M,*MONTOP)
    if p>0: put_sign(b,x,y-10+3*math.sin(t*2.2),a=min(1,(t-w(19))/0.12),s=lerp(0.6,1.0,p))
    return b
def scene_C1(t):
    k=ease((t-TC)/(TC2-TC+0.2)); dx,dy=drift(t); M=C.cam(lerp(846,793,k)+dx,lerp(1285,1300,k)+dy,lerp(1.12,1.0,k))
    return to_img(room('desk_close',M,[(seq('mk_a',t-TC,34,100),1,1.35,True)],t,0.40,7.5))
@functools.lru_cache(None)
def desktop():
    """the empty desktop after the client is closed"""
    I=Image.new('RGB',(1200,900),(44,92,140)); d=ImageDraw.Draw(I); d.rectangle((0,852,1200,900),fill=(196,192,182)); d.line((0,852,1200,852),fill=(240,238,232),width=3)
    d.rounded_rectangle((8,860,150,894),radius=4,fill=(212,208,198),outline=(120,118,110),width=2); d.text((79,877),'Пуск',font=D.MONOB(24),fill=(30,30,30),anchor='mm')
    d.text((1140,877),'23:59',font=D.MONO(24),fill=(30,30,30),anchor='mm')
    for k in range(4): d.rounded_rectangle((46,46+150*k,118,112+150*k),radius=8,fill=(214,222,230),outline=(20,40,60),width=3); d.rectangle((38,124+150*k,126,134+150*k),fill=(220,228,236))
    return np.asarray(I)
TCL=w(36)+0.24          # the client closes
def scene_C2(t):
    M=C.cam(*[a+b_ for a,b_ in zip((954,1540),drift(t))],lerp(1.36,1.42,(t-TC2)/2.2),rot=0.2*math.sin(t*0.6))
    g=seq('mk_a',t-TC,34,100)
    if t>=TCL:                                                            # the game window collapses into the taskbar
        p=eout((t-TCL)/0.20); dk=desktop().copy()
        if p<1:
            ww,hh=max(8,int(1200*(1-p))),max(6,int(852*(1-p))); x=int(lerp(0,420,p)); y=int(lerp(0,850,p)); s_=cv2.resize(g,(ww,hh)); y1=min(900,y+hh); x1=min(1200,x+ww); dk[y:y1,x:x1]=s_[:y1-y,:x1-x]
        g=dk
    b=to_img(room('desk_night',M,[(g,1,1.35,True)],t,0.50,8.5)); x,y=xy(M,*MONTOP)
    put_sign(b,x,y-10+3*math.sin(t*2.2),a=flick_off(t,w(39)+0.06)); return b

# ---------- the block: every window is somebody's shop ----------
WX0,WX1=(47,133,315,401,583,670),(42,130,316,404,589,679); WY=(177,260,343.5,427,513,599,686,774,861,949,1038,1127)
@functools.lru_cache(None)
def block():
    im=cv2.cvtColor(cv2.imread(C.B+'gen/block.jpg'),cv2.COLOR_BGR2RGB); a=C.dec(cv2.resize(im,(1440,2560),interpolation=cv2.INTER_LANCZOS4)); lum=im.astype(np.float32).mean(2)
    rs=np.random.RandomState(11); wins=[]
    for r_,y in enumerate(WY):
        q=(y-177)/950
        for j in range(6):
            x=lerp(WX0[j],WX1[j],q); x0,x1,y0,y1=int(x-19),int(x+20),int(y-18),int(y+18); p=lum[y0:y1,x0:x1]
            thr=np.percentile(p,62); m=1-C.ss(thr-4,thr+14,cv2.GaussianBlur(p,(0,0),0.6)); m[:2]*=0.3; m[:, :1]*=0.4; m[:,-1:]*=0.4
            yy=np.linspace(0,1,y1-y0)[:,None]; m=m*(0.62+0.5*yy)
            m=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),(0,0),0.9).clip(0,1.2)
            lamp=rs.rand()<0.20; col=np.array((1.0,0.55,0.22) if lamp else [(0.62,0.80,1.0),(0.78,0.86,1.0),(1.0,0.84,0.62),(0.55,0.95,0.85)][rs.randint(4)],np.float32)
            wins.append(dict(b=(x0*2,y0*2),m=m,lamp=lamp,col=col,t=rs.rand(),ph=rs.rand()*50,hz=2.5+rs.rand()*4,k=0.55+0.6*rs.rand(),off=rs.rand()<0.12))
    return a,wins
def flk(t,ph,hz):
    k=(t+ph)*hz; i=int(math.floor(k)); h=lambda n:(math.sin(n*127.1+ph*311.7)*43758.5453)%1.0; return lerp(h(i),h(i+1),ease(min(1,(k-i)*2.2)))
def scene_D(t):
    a,wins=block(); L=np.zeros(a.shape,np.float32); u=(t-TD)
    for k,wn in enumerate(wins):
        if wn['off']: continue
        on=min(1,max(0,(u-(-0.25+wn['t']*1.25))/0.06))
        if on<=0: continue
        g=(0.85 if wn['lamp'] else 0.45+0.75*flk(t,wn['ph'],wn['hz']))*wn['k']*on; x,y=wn['b']; h_,w_=wn['m'].shape
        L[y:y+h_,x:x+w_]+=wn['m'][...,None]*wn['col']*g
    sm=cv2.resize(L,(360,640),interpolation=cv2.INTER_AREA); bl=cv2.GaussianBlur(sm,(0,0),2.2)*0.55+cv2.GaussianBlur(sm,(0,0),11)*0.8
    f=a*0.62*np.array([0.95,0.97,1.0],np.float32)+L*0.95+cv2.resize(bl,(1440,2560),interpolation=cv2.INTER_LINEAR)*(0.9)+a*cv2.resize(cv2.GaussianBlur(sm,(0,0),20),(1440,2560))*7
    z=lerp(1.16,1.02,ease(u/(TD2-TD+0.3))); s=W/1440*z; cx,cy=720,lerp(1010,1180,ease(u/2.4)); M=np.array([[s,0,W/2-s*cx],[0,s,H/2-s*cy]],np.float32)
    M[1,2]=min(0,max(H-2560*s,M[1,2])); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    b=to_img(f); snow(b,t,1.0); return b
@functools.lru_cache(maxsize=16)
def flake(r):
    n=r*4+4; I=Image.new('L',(n,n),0); ImageDraw.Draw(I).ellipse((n/2-r,n/2-r,n/2+r,n/2+r),fill=255); I=I.filter(ImageFilter.GaussianBlur(r*0.42+0.4)); O=Image.new('RGBA',(n,n),(236,240,248,0)); O.putalpha(I); return O
_SN=[(random.Random(k*7+1).random(),random.Random(k*7+2).random(),random.Random(k*7+3).random(),random.Random(k*7+4).random()) for k in range(90)]
def snow(b,t,k=1.0):
    for x,y,z,p in _SN:
        r=2+int(z**3*9); v=130+z*330; yy=(y*(H+80)+t*v)%(H+80)-40; xx=(x*W+math.sin(t*0.8+p*9)*26*z+t*38*z)%W
        b.alpha_composite(D.with_alpha(flake(r),(0.60-0.34*z)*k),(max(0,min(W-r*4-4,int(xx))),max(0,min(H-r*4-4,int(yy)))))

def scene_D2(t):
    u=t-TD2; hit=w(47)-0.04; j=max(0,1-(t-hit)/0.22) if t>=hit else 0.0
    z=lerp(1.04,1.13,ease(u/1.2))+0.05*j; im=np.asarray(D.cover(gimg('plug'),W,H,z=z,cx=0.5+0.02*math.sin(t*61)*j,cy=lerp(0.40,0.52,ease(u/1.2))+0.02*math.sin(t*47)*j))
    f=C.dec(im); d=1.0 if t<hit else lerp(0.34,0.16,ease((t-hit)/0.3)); f=f*d
    if t>=hit and t<hit+0.12:                                              # a small spark in the socket
        g=radial(585,790,120,120,2.5)[...,None]*(1-(t-hit)/0.12); f=f+g*np.array([1.0,0.86,0.62],np.float32)*1.6+C.dec(im)*radial(585,790,420,420)[...,None]*(1-(t-hit)/0.12)*1.2
    return to_img(f)
def scene_D3(t):
    u=t-TD3; M=C.cam(954,1590,lerp(1.30,1.36,ease(u/1.2))); p=max(0.0,1-u/COFF)
    f=room('desk_night',M,[(desktop() if False else seq('mk_c',u),p,1.35,True) if p>0.001 else None],t,lerp(0.50,0.26,ease(u/0.5)),8.5*(p if p>0 else 1),ck=flick_off(t,TD3+0.05)); return to_img(f)
def scene_E(t):
    u=t-TE; run=ease((t-w(52)+0.1)/(w(54)+0.25-w(52)+0.1)); M=C.cam(lerp(792,950,run),lerp(1420,1640,run)+7*run*(1-run)*4*math.sin(u*21),lerp(1.0,1.50,run),rot=1.1*run*(1-run)*4*math.sin(u*11))
    on=min(1,max(0,(u-0.0)/0.4)); b=to_img(room('desk_morning',M,[(seq('mk_c',u),1,1.15*on,True)],t,0.92,3.0,bloom=0.12,amb_tint=(1.02,0.99,0.94)))
    x,y=xy(M,*MONTOP); s0=w(55)-0.05
    if t>s0: put_sign(b,x,y-14,a=min(1,(t-s0)/0.1),s=lerp(0.7,1.0,back((t-s0)/0.28)))
    b.alpha_composite(top_shade()); return b
@functools.lru_cache(None)
def top_shade(h=820,a=150):
    y=np.clip(1-np.arange(H)/h,0,1)[:,None]**0.8*a; L=Image.new('RGBA',(W,H),(24,15,8,255)); L.putalpha(Image.fromarray(np.broadcast_to(y,(H,W)).astype(np.uint8))); return L
PY_F,PY_G=1500,800      # phone centre: in front of the monitor / on its own
def f_base(t):
    """2026, the same tube still shows the old market; it goes down when the same square lights up on the phone"""
    k=ease((t-TF)/(TG-TF)); dx,dy=drift(t); M=C.cam(846+dx,lerp(1290,1215,k)+dy,lerp(1.0,1.10,k)); q=min(1,(t-TF)/0.10); dim=ease((t-(w(64)-0.15))/0.5)
    return room('desk_close',M,[(seq('mk_a',t-TF,34,100),1,1.35*(0.35+0.65*q)*lerp(1,0.16,dim),True)],t,lerp(0.42,0.24,dim),8.0)
def f_phone(t):
    """0..1 rise of the phone, starts on «та же площадь»"""
    return eout((t-(w(61)-0.12))/0.55)
def scene_F(t):
    f=f_base(t); up=f_phone(t)
    if up<=0: return to_img(f)
    py=lerp(2250,PY_F,up)+4*math.sin(t*1.7); g=sq(t-(w(61)-0.12)); m=C.dec(np.asarray(g.resize((32,16)))).mean((0,1))
    f=f*(1-0.55*up*radial(540,int(py)//8*8,900,470,1.3)[...,None])+radial(540,int(py)//8*8,760,430,1.6)[...,None]*m*0.10*up
    b=to_img(f); put_phone(b,g,540,py,k=0.90); return b

# ---------- the present: the same desk, the phone in front ----------
@functools.lru_cache(None)
def bg_now():
    S=st('desk_night'); f=C.compose(S,C.cam(826,1500,1.30),[None],amb=0.62,glow=0); return cv2.GaussianBlur(f,(0,0),13)
GP=905
def lit(b_lin,g,cx,cy,k): 
    m=C.dec(np.asarray(g.resize((32,16)))).mean((0,1)); m=m.mean()+(m-m.mean())*2.0
    return b_lin+bg_now()*radial(cx,cy,760,640,1.4)[...,None]*m*9*k+radial(cx,cy,700,420,1.7)[...,None]*m*0.075*k
STEPS=(('ЛАВКА',67,68),('ОФЛАЙН-ТОРГОВЛЯ',69,71),('ВЫХОД ИЗ ИГРЫ',72,75))
@functools.lru_cache(maxsize=32)
def step_img(i,on,tog):
    s=STEPS[i][0]; wd,hh=820,92; P=Image.new('RGBA',(wd*2,hh*2),(0,0,0,0)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((3,3,wd*2-4,hh*2-4),radius=44,fill=(20,16,13,225) if on else (14,12,11,120),outline=(D.STAMP+(255,)) if on else D.CAPC+(50,),width=4 if on else 3)
    P=P.resize((wd,hh),Image.LANCZOS); d=ImageDraw.Draw(P); ca=D.CAPC+(255 if on else 90,)
    d.text((40,hh/2),f'{i+1}',font=D.MONOB(38),fill=(D.STAMP+(255,)) if on else ca,anchor='lm'); d.text((100,hh/2-2),s,font=D.LORA(44),fill=ca,anchor='lm')
    if i==1:
        T=Image.new('RGBA',(108*3,56*3),(0,0,0,0)); e=ImageDraw.Draw(T); c0=tuple(int(lerp(a_,b_,tog)) for a_,b_ in zip((70,64,58),D.STAMP)); e.rounded_rectangle((0,0,323,167),radius=84,fill=c0+(255 if on else 120,)); x=lerp(84,240,tog); e.ellipse((x-68,16,x+68,152),fill=(255,252,246,255 if on else 120)); P.alpha_composite(T.resize((108,56),Image.LANCZOS),(wd-148,18))
    elif on:
        e=ImageDraw.Draw(P); e.line((wd-104,46,wd-86,64),fill=D.STAMP+(255,),width=7); e.line((wd-87,64,wd-54,28),fill=D.STAMP+(255,),width=7)
    return P
TX=w(73)+0.02      # the game is closed on the phone
def sq(rel): return clip('r_square',1.0,rel)
def clip(shot,src,rel,speed=1.0):
    i=int(math.floor((src+max(0.0,rel)*speed)*FPS+1e-6))+1; return load(shot,min(META[shot],i))
BLK=Image.new('RGB',(2000,920),(5,5,6))
def phone_scr(t,g):
    if t<TX: return g
    p=eout((t-TX)/0.26)
    if p>=1: return BLK
    im=BLK.copy(); s=1-p; m=g.resize((max(4,int(2000*s)),max(4,int(920*s)))); im.paste(m,(int(1000-m.width/2),int(lerp(460,860,p)-m.height/2))); return im
def scene_G(t):
    g=sq(t-(w(61)-0.12)); s_=phone_scr(t,g); on=1.0 if t<TX else max(0.0,1-(t-TX)/0.3); up=ease((t-TG)/0.45); py=lerp(PY_F,PY_G,up)+4*math.sin(t*1.7)
    f=lit(bg_now(),g,540,py,on)
    if up<1: f=f_base(t)*(1-up)*0.8+f*up
    b=to_img(f); x0,y0,sw,sh_=put_phone(b,s_,540,py,k=0.90)
    t0=w(68)-0.04
    if t>=t0: put_sign(b,540,y0-24,a=min(1,(t-t0)/0.1),s=lerp(0.6,1.0,back((t-t0)/0.3)))
    L=mlab(typed('ЗАПИСЬ С ТЕЛЕФОНА  ·  L2META, НЕОФИЦИАЛЬНЫЙ СЕРВЕР',t,TG+0.35,60),22,0.55); b.alpha_composite(L,(int(W/2-L.width/2),int(y0+sh_+34)))
    for i,(s,a_,b_) in enumerate(STEPS):
        e=eout((t-TG-0.40-i*0.07)/0.35); 
        if e<=0: continue
        ts=w(a_)-0.04 if i!=1 else w(69)-0.04; tog=round(ease((t-(w(71)-0.05))/0.16)*8)/8 if i==1 else 0
        P=step_img(i,t>=ts,tog); pop=1+0.035*max(0,1-(t-ts)/0.2) if t>=ts else 1.0; P=scaled(P,pop)
        b.alpha_composite(D.with_alpha(P,e),(int(W/2-P.width/2),int(1185+i*108-P.height/2+lerp(60,0,e))))
    return b
@functools.lru_cache(None)
def world_mask(w_,h_):
    yy,xx=np.mgrid[0:h_,0:w_].astype(np.float32); ey=np.clip(np.minimum(yy,h_-1-yy)/120,0,1); ex=np.clip(np.minimum(xx,w_-1-xx)/90,0,1); m=ey*ey*(3-2*ey)*(0.25+0.75*ex*ex*(3-2*ex)); return m
GW,GY=640,262           # height and top of the glowing square
HEAD=(665,318)          # Markus's character inside the crop: the camera of the recording turns around it, so it stays in place
def scene_G2(t):
    """the phone is off, the world on the server goes on: the same square glows above the dark phone, the seller stays"""
    u=t-TG2; a=burn(t,TG2+0.02,0.3); g=sq(t-(w(61)-0.12)).crop((330,190,1410,830)); z=lerp(1.02,1.10,ease(u/2.0))
    cr=D.cover(g,W,GW,z=z,cx=HEAD[0]/1080,cy=HEAD[1]/640); m=world_mask(W,GW)[...,None]*a
    l=C.dec(np.asarray(cr))*0.80*np.array([1.03,0.95,0.84],np.float32); mean=l.mean((0,1))
    f=bg_now()*0.9+bg_now()*radial(540,600,900,900,1.2)[...,None]*mean*9*a+radial(540,600,820,560,1.6)[...,None]*mean*0.05*a
    fl=np.zeros_like(f); fl[GY:GY+GW]=l*m; f[GY:GY+GW]=f[GY:GY+GW]*(1-m)+l*m
    f+=cv2.resize(cv2.GaussianBlur(cv2.resize(fl,(135,240),interpolation=cv2.INTER_AREA),(0,0),8),(W,H))*0.16
    b=to_img(f); put_phone(b,BLK,540,1335,k=0.70)
    put_sign(b,HEAD[0],GY+HEAD[1]-18+3*math.sin(t*2.2),a=a); return b

def scene_H(t):
    u=t-TH; z=lerp(1.02,1.10,ease(u/2.4)); im=D.cover(gimg('pocket'),W,H,z=z,cx=0.45,cy=0.42); f=C.dec(np.asarray(im))*0.92
    s=W/720*z; ox=(W*z-W)*0.45; oy=(H*z-H)*0.42; px,py=355*s-ox,470*s-oy; pu=0.72+0.28*math.sin(t*5.2); a=burn(t,w(84)-0.08)
    if a>0:
        f=f+C.dec(np.asarray(im))*radial(int(px)//8*8,int(py)//8*8,330,330,1.6)[...,None]*rgbl(D.STAMP)*4.5*a*pu+radial(int(px)//8*8,int(py)//8*8,190,150,2.0)[...,None]*rgbl(D.STAMP)*0.10*a*pu
    b=to_img(f); snow(b,t,0.9)
    if a>0: put_sign(b,px,py-34+3*math.sin(t*2.2),a=a,s=lerp(0.8,1.0,back((t-w(84)+0.08)/0.3)))
    return b
def scene_I(t):
    u=t-TI; dx,dy=drift(t,1.6); M=C.cam(950+dx,lerp(1640,1700,ease(u/3))+dy,lerp(1.34,1.48,ease(u/3.0))); p=1.0 if t<TOFF else max(0.0,1-(t-TOFF)/COFF)
    ph=np.asarray(sq(u).resize((900,414)).crop((30,0,870,414)))
    q=[(seq('mk_c',u),p,1.35,True) if p>0.001 else None,(ph,1,0.95,False)]
    f=room('desk_night',M,q,t,lerp(0.50,0.34,0 if t<TOFF else ease((t-TOFF)/0.5)),8.5,merge=True); b=to_img(f)
    t0=TOFF+COFF*0.92
    if t>t0: x,y=xy(M,807,1972); put_sign(b,x,y-8,a=min(1,(t-t0)/0.1),s=lerp(0.6,0.92,back((t-t0)/0.28)))
    return b

SC=((0.0,scene_A),(TB,scene_B1),(TB2,scene_B2),(TB3,scene_B3),(TC,scene_C1),(TC2,scene_C2),(TD,scene_D),(TD2,scene_D2),(TD3,scene_D3),(TE,scene_E),(TF,scene_F),(TG,scene_G),(TG2,scene_G2),(TH,scene_H),(TI,scene_I))
# caption line of every scene: the text lives on the empty wall
CY_={scene_A:705,scene_B1:262,scene_B2:430,scene_B3:470,scene_C1:262,scene_C2:470,scene_D:1420,scene_D2:1420,scene_D3:560,scene_E:330,scene_F:262,scene_G:285,scene_G2:1040,scene_H:1330,scene_I:470}

# ---------- small measuring voice ----------
def typed(s,t,t0,cps=36): return s[:max(0,int((t-t0)*cps))]
@functools.lru_cache(maxsize=256)
def mlab(s,size=26,a=0.55,col=D.CAPC): return D.mono_label(s,size,col,a)
TOPL=((0.0,'2006  ·  НОЧЬ'),(TB,'2006  ·  ВЕЧЕР'),(TC,'2006  ·  НОЧЬ'),(TE,'2006  ·  УТРО'),(TF,'2026'))
def top_labels(b,t):
    t0,s=max((e for e in TOPL if e[0]<=t+1e-9),key=lambda e:e[0]); s_=typed(s,t,t0+0.04,44)
    if s_: L=mlab(s_,30,0.66); b.alpha_composite(L,(56,150))
def story_frame(t):
    t0,fn=max((e for e in SC if e[0]<=t+1e-9),key=lambda e:e[0]); b=fn(t); top_labels(b,t); return b

# ---------- captions: Lora Bold, cream, key words amber ----------
CAPS=88
KEY={'меча','всю','ночь','игроки','игре','закрылся','магазин','утра','шнур','окончена','купили','телефоне','лавку','офлайн-торговлю','остаётся','работает','выключить','гирана','продаёшь'}
DISP={9:'Lineage 2',10:None,70:'офлайн-торговлю',71:None}
def ckey(s): return s.lower().strip('.,:;!?—– «»') in KEY
def build_groups():
    f=D.LORA(CAPS); words=[]; cuts=[e[0] for e in SC]
    for k,(w0,w1,s0,_) in enumerate(WD):
        s=DISP.get(k,s0)
        if s is None: continue
        words.append((w0+OFF,w1+OFF,s))
    G=[];cur=[]
    for i,(a,b_,s) in enumerate(words):
        cur.append((a,b_,s)); nxt=words[i+1] if i+1<len(words) else None; txt=' '.join(x[2] for x in cur)
        brk=nxt is None or s[-1] in '.,:;!?—' or len(cur)>=3 or f.getlength(txt+' '+nxt[2])>930 or nxt[0]-b_>0.3 or any(a<cu<=nxt[0]+0.02 for cu in cuts)
        if brk: G.append(cur); cur=[]
    out=[]
    for j,g in enumerate(G):
        t0=g[0][0]-0.03; t1=(G[j+1][0][0]-0.03) if j+1<len(G) else g[-1][1]+0.5; t1=min(t1,g[-1][1]+0.5,AV0)
        nc=min([cu for cu in cuts if cu>g[0][0]+0.12] or [1e9]); out.append((t0,min(t1,nc),g))
    return out
GROUPS=build_groups()
@functools.lru_cache(maxsize=512)
def cap_img(s,key):
    f=D.LORA(CAPS); pad=30; ref=f.getbbox('ЁЙДрукgy'); L=Image.new('RGBA',(int(f.getlength(s))+2*pad,ref[3]-ref[1]+2*pad),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((pad,pad-ref[1]),s,font=f,fill=((255,138,46) if key else D.CAPC)+(255,)); A=L.getchannel('A'); out=Image.new('RGBA',L.size,(0,0,0,0))
    for r_,k in ((13,0.9),(4,0.75)):
        O=Image.new('RGBA',L.size,(6,4,3,0)); O.putalpha(A.filter(ImageFilter.GaussianBlur(r_)).point(lambda v:int(min(255,v*k*1.25)))); out.alpha_composite(O,(0,3))
    if key: O=Image.new('RGBA',L.size,D.STAMP+(0,)); O.putalpha(A.filter(ImageFilter.GaussianBlur(11)).point(lambda v:int(v*0.45))); out.alpha_composite(O)
    out.alpha_composite(L); return out
def draw_captions(b,t):
    fn=max((e for e in SC if e[0]<=t+1e-9),key=lambda e:e[0])[1]; cy=CY_[fn]
    for t0,t1,g in GROUPS:
        if not (t0<=t<t1): continue
        f=D.LORA(CAPS); sp=f.getlength(' '); tw=sum(f.getlength(s) for _,_,s in g)+sp*(len(g)-1); sc=min(1.0,980/tw); x=W/2-tw*sc/2; out=ease((t-(t1-0.08))/0.08) if t>t1-0.08 else 0.0
        for a,_,s in g:
            wd=f.getlength(s)*sc
            if t>=a-0.03:
                age=t-(a-0.03); p=eout(age/0.16); L=cap_img(s,ckey(s)); L=scaled(L,sc) if sc<0.999 else L
                b.alpha_composite(D.with_alpha(L,min(1.0,age/0.09)*(1-out)),(int(x-30*sc),int(cy-L.height/2+lerp(16,0,p))))
            x+=wd+sp*sc
        return

# ---------- frame ----------
_G=[np.random.RandomState(300+k).normal(0,1,(H+64,W+64,1)).astype(np.float32) for k in range(3)]
def grain(b,fi,amt=3.2):
    """fine full-resolution film grain, strongest in the mid shadows"""
    a=np.asarray(b.convert('RGB')).astype(np.float32); n=_G[fi%3]; ox,oy=(fi*23)%64,(fi*41)%64
    k=0.45+0.55*np.exp(-((a.mean(2,keepdims=True)-60)/70)**2); return Image.fromarray(np.clip(a+n[oy:oy+H,ox:ox+W]*amt*k,0,255).astype(np.uint8))
@functools.lru_cache(None)
def vignette():
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W*0.80))**2+((yy-H/2)/(H*0.76))**2)
    v=(np.clip((d-0.55)/0.6,0,1)**1.5*120).astype(np.uint8); L=Image.new('RGBA',(W,H),(4,3,3,255)); L.putalpha(Image.fromarray(v)); return L
@functools.lru_cache(None)
def last_story():
    b=story_frame(AV0-0.01); b.alpha_composite(vignette()); return b
def frame(t):
    if t<AV0:
        b=story_frame(t); b.alpha_composite(vignette()); draw_captions(b,t); rgb=grain(b,int(round(t*FPS)))
    else:
        b=end_frame(t)
        if b is None: b=drop_frame(t,last_story() if t<AV0+DROP+0.02 else None)
        b.alpha_composite(vignette()); rgb=b.convert('RGB')
    if t>TOT-0.25: rgb=Image.blend(rgb,Image.new('RGB',(W,H),(0,0,0)),ease((t-(TOT-0.25))/0.25))
    return rgb

# ---------- cover ----------
COVER=3
NF=COVER+int(round(TOT*FPS))
@functools.lru_cache(None)
def cover_img():
    M=C.cam(950,1545,1.42); b=to_img(C.compose(st('desk_night'),M,[(fr('mk_b',9),1,1.45,True)],amb=0.55,glow=9.5,t=1.0,bloom=0.26,amb_tint='night')+C.clock_layer('desk_night',M,clock_rgba('03:47'))*1.2)
    x,y=xy(M,*MONTOP); put_sign(b,x,y-8,s=1.12)
    for s,yy,col,sz in (('НЕ ВЫКЛЮЧАЙ',262,D.CAPC,122),('КОМП!',455,(255,138,46),250)):
        T=D.text_img(s,D.LORA(sz),col+(255,),shadow=0.95,pad=44,spacing=2); b.alpha_composite(T,(int(W/2-T.width/2),int(yy-T.height/2)))
    b.alpha_composite(vignette()); return grain(b,4)
def frame_at(fi):
    return cover_img() if fi<COVER else frame((fi-COVER)/FPS)

if __name__=='__main__':
    if sys.argv[1]=='still':
        for a_ in sys.argv[3:]: frame(float(a_)).save(f'{sys.argv[2]}_{float(a_):06.2f}.png')
        sys.exit()
    if sys.argv[1]=='cover': cover_img().save(sys.argv[2]); sys.exit()
    f0,f1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; f1=min(f1,NF)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','ffv1','-level','3',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame_at(f).tobytes())
    p.stdin.close(); p.wait()
