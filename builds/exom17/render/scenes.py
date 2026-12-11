# ===== exom17 overrides & scenes =====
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
