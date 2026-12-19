def fade_in(im,a):
    if a>=1: return im
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*max(0,a)))); return im

@functools.lru_cache(None)
def plate_img(num,title,names,diff):
    """paper plate: '1/7 · МАГ', class names, 'на телефоне' difficulty dots"""
    w_,h_=640,250; p=torn(w_,h_,int(num)*7+3).copy(); d=ImageDraw.Draw(p)
    d.text((34,34),f'{num}/7',font=OSW(52,600),fill=(120,96,70,255))
    d.text((150,20),title,font=UNB(76,900),fill=INK+(255,))
    d.text((36,128),names,font=OSW(34,500),fill=(70,56,42,255))
    d.text((36,184),'на телефоне:',font=CAV(46),fill=INK+(255,))
    for k in range(3):
        x=300+k*58; y=208; col=(RED if diff==3 else INK) if k<diff else None
        if col: d.ellipse((x-18,y-18,x+18,y+18),fill=col+(255,))
        else: d.ellipse((x-18,y-18,x+18,y+18),outline=(90,72,56,255),width=4)
    lab={1:'легко',2:'средне',3:'сложно'}[diff]
    d.text((480,186),lab,font=CAV(46),fill=(RED if diff==3 else INK)+(255,))
    t_=Image.new('RGBA',(170,46),(232,222,186,165)); p.alpha_composite(t_.rotate(4,expand=True),(int(w_/2-90),-12))
    out=Image.new('RGBA',(p.width+60,p.height+60),(0,0,0,0))
    out.paste(Image.new('RGBA',p.size,(0,0,0,150)),(30,42),p.getchannel('A'))
    out=out.filter(ImageFilter.GaussianBlur(12)); out.alpha_composite(p,(30,30)); return out

@functools.lru_cache(None)
def card_skill(icon,name,sub):
    """skill card like the reference: dark glass, thin gold border, icon, name, orange mono role line"""
    w_,h_=900,168
    c=Image.new('RGBA',(w_+40,h_+40),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((24,28,24+w_,28+h_),radius=26,fill=(0,0,0,120)); c=c.filter(ImageFilter.GaussianBlur(10)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((20,20,20+w_,20+h_),radius=24,fill=(22,16,12,228),outline=GOLD+(255,),width=3)
    ic=Image.open(ICO+icon+'.png').convert('RGBA').resize((124,124),Image.NEAREST)
    m=Image.new('L',(124,124),0); ImageDraw.Draw(m).rounded_rectangle((0,0,123,123),radius=12,fill=255)
    c.paste(ic,(42,42),m); d.rounded_rectangle((40,40,168,168),radius=13,outline=(200,190,170,255),width=2)
    fn=INTER(54)
    try: fn.set_variation_by_axes([24,800])
    except Exception: pass
    nm=name
    while fn.getlength(nm)>w_-210 and len(nm)>4: nm=nm[:-2]+'…'
    d.text((196,46),nm,font=fn,fill=(250,246,238,255))
    mono=F('JetBrainsMono-VariableFont_wght.ttf',32,700)
    d.text((198,118),sub,font=mono,fill=ORANGE+(255,))
    return c

def card_show(b,t,t0,t1,icon,name,sub,y=300):
    if not (t0<=t<t1+0.2): return
    im=card_skill(icon,name,sub); p=eout((t-t0)/0.28)
    x=int(lerp(W+40,W/2-im.width/2,p)); a=min(1,(t-t0)/0.15)
    if t>t1: q=(t-t1)/0.2; a*=1-q; x=int(W/2-im.width/2-120*q)
    b.alpha_composite(fade_in(im,a),(x,int(y-im.height/2)))

def plate_show(b,t,t0,t1,num,title,names,diff):
    if not (t0<=t<t1+0.18): return
    slap(b,plate_img(num,title,names,diff),340,320,t,t0,t1,rot=-2.5)

def range_bar(b,t,t0,t1):
    """healer: attack range 400 -> 900"""
    if not (t0<=t<t1+0.15): return
    a=min(1,(t-t0)/0.15)*(1-ease((t-t1)/0.15) if t>t1 else 1)
    pnl=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(pnl)
    y=WY+WH-90; x0=110; x1=970
    d.rounded_rectangle((x0-30,y-62,x1+30,y+58),radius=22,fill=(14,10,8,int(200*a)))
    sc=(x1-x0)/900
    v=lerp(400,900,eout((t-t0-0.35)/0.9))
    d.rectangle((x0,y-10,x0+400*sc,y+10),fill=(150,140,125,int(255*a)))
    d.rectangle((x0+400*sc,y-10,x0+v*sc,y+10),fill=GOLD+(int(255*a),))
    for val in (400,900):
        xx=x0+val*sc; d.line((xx,y-22,xx,y+22),fill=CREAM+(int(255*a),),width=4)
    f=OSW(40,600)
    d.text((x0,y-58),'дальность атаки',font=f,fill=CREAM+(int(230*a),))
    d.text((x0+400*sc,y+20),'400 обычно',font=OSW(34,500),fill=(200,190,170,int(230*a)),anchor='ma')
    d.text((x0+v*sc,y+20),f'{int(v)}',font=OSW(40,700),fill=GOLD2+(int(255*a),),anchor='ma')
    b.alpha_composite(pnl)

def big_counter(b,t,t0,t1,v0,v1,fmt,label,y=WY+WH-120,col=GOLD):
    if not (t0<=t<t1+0.15): return
    a=min(1,(t-t0)/0.12)*(1-ease((t-t1)/0.15) if t>t1 else 1)
    v=int(lerp(v0,v1,eout((t-t0)/0.6)))
    L,_=text_layer(fmt.format(v),UNB(150,900),(255,255,255,255)); L=gold_fill(L,t,phase=0.3)
    L2,_=text_layer(label,OSW(52,600),CREAM+(255,))
    b.alpha_composite(fade_in(L,a),(int(W/2-L.width/2),int(y-L.height/2)))
    b.alpha_composite(fade_in(L2,a),(int(W/2-L2.width/2),int(y+70)))

def tier_board(b,t,t0):
    if t<t0: return
    rows=[('Маг','Hurricane',1),('Хилер','MightOfHeaven',1),('Саммонер','Boxer',1),('Лучник','LethalShot',2),
          ('Танк','Aggression',2),('Гном','CreateItem',2),('Даггер','Backstab',3)]
    x0,y0,rw,rh=110,225,860,112
    pnl=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(pnl)
    a0=min(1,(t-t0)/0.25)
    d.rounded_rectangle((x0-30,y0-40,x0+rw+30,y0+len(rows)*rh+150),radius=30,fill=(14,10,8,int(215*a0)),outline=GOLD+(int(200*a0),),width=3)
    d.text((W/2,y0+2),'КОГО БРАТЬ НА ТЕЛЕФОНЕ',font=OSW(50,650),fill=GOLD2+(int(255*a0),),anchor='ma')
    b.alpha_composite(pnl)
    hl_t=w(171); late_t=w(178)
    for k,(nm,ic,df) in enumerate(rows):
        tk=t0+0.12+k*0.09
        if t<tk: continue
        p=eout((t-tk)/0.2); y=y0+90+k*rh
        row=Image.new('RGBA',(rw,rh-14),(0,0,0,0)); d=ImageDraw.Draw(row)
        hl=(k<2 and t>=hl_t); late=(k==6 and t>=late_t)
        fill=(60,44,20,235) if hl else ((60,18,18,235) if late else (30,24,20,220))
        d.rounded_rectangle((0,0,rw-1,rh-15),radius=18,fill=fill,outline=(GOLD if hl else (RED if late else (90,76,60)))+(255,),width=4 if (hl or late) else 2)
        icn=Image.open(ICO+ic+'.png').convert('RGBA').resize((80,80),Image.NEAREST); row.paste(icn,(14,12))
        d.text((118,14),nm.upper(),font=UNB(54,800),fill=(GOLD2 if hl else CREAM)+(255,))
        for j_ in range(3):
            cx=rw-330+j_*52; cy=(rh-14)//2
            if j_<df: d.ellipse((cx-17,cy-17,cx+17,cy+17),fill=(RED if df==3 else GOLD)+(255,))
            else: d.ellipse((cx-17,cy-17,cx+17,cy+17),outline=(120,104,86,255),width=4)
        tag='СТАРТ' if hl else ('ПОТОМ' if late else '')
        if tag: d.text((rw-30,(rh-14)//2),tag,font=OSW(40,700),fill=(GOLD2 if hl else (255,140,120))+(255,),anchor='rm')
        row=fade_in(row,p)
        b.alpha_composite(row,(int(x0+lerp(60,0,p)),int(y)))

def story_graphics(b,t):
    # hook: title note over the phone
    slap(b,note_img(('кого брать,','если играешь с телефона?'),760,41,sizes=(78,56)),540,320,t,w(7)-0.05,w(17)-0.2,rot=-2)
    # 1 mage
    plate_show(b,t,w(17),w(24)-0.15,1,'МАГ','Archmage · Mystic Muse · Storm Screamer',1)
    card_show(b,t,w(24),w(35)-0.25,'Hurricane','Hurricane','основа · одна кнопка, урон по цели')
    card_show(b,t,w(35),w(42)-0.3,'Volcano','Volcano · Cyclone · Raging Waves','без зарядки · откат 10 мин')
    # 2 healer
    plate_show(b,t,w(42),w(46)-0.15,2,'ХИЛЕР','Cardinal · Eva\'s Saint · Shillien Saint',1)
    card_show(b,t,w(46),w(64)-0.25,'MightOfHeaven','Might of Heaven','бьёт любых мобов, не только нежить')
    range_bar(b,t,w(53)-0.1,w(64)-0.3)
    card_show(b,t,w(64),w(73)-0.3,'MajorHeal','Major Heal','в пати хилер нужен всегда')
    # 3 archer
    plate_show(b,t,w(73),w(78)-0.15,3,'ЛУЧНИК','Sagittarius · Moonlight · Ghost Sentinel',2)
    card_show(b,t,w(78)-0.05,w(80)+0.6,'LethalShot','Lethal Shot','+ Double и Stunning Shot · урон ↑')
    slap(b,note_img(('бег + стрельба','на сенсоре = навык'),560,33,sizes=(60,52)),540,320,t,w(80)+0.8,w(90)-0.25,rot=3)
    # 4 dagger
    plate_show(b,t,w(90),w(94)-0.15,4,'ДАГГЕР','Adventurer · Wind Rider · Ghost Hunter',3)
    card_show(b,t,w(94),w(102)-0.25,'Backstab','Backstab · Lethal Blow','урон в спину · нужна позиция')
    slap(b,note_img(('не для первого','персонажа'),520,36,sizes=(64,64),inks=(RED,RED)),540,320,t,w(102),w(106)-0.2,rot=-4)
    # 5 tank
    plate_show(b,t,w(106),w(111)-0.15,5,'ТАНК','Phoenix Knight · Hell Knight · Templars',2)
    card_show(b,t,w(111),w(124)-0.25,'Aggression','Aggression · Aura of Hate','цель бежит к тебе · 3–5 с без контроля')
    card_show(b,t,w(124),w(131)-0.3,'SymbolOfDefense','Symbol of Defense','баф пати · радиус 900 · 2 мин')
    big_counter(b,t,w(127)-0.05,w(131)-0.3,0,1000,'+{}','P.Def и M.Def всей пати')
    # 6 summoner
    plate_show(b,t,w(131),w(139)-0.15,6,'САММОНЕР','Arcana Lord · Elemental · Spectral Master',1)
    card_show(b,t,w(139),w(151)-0.3,'Boxer','Boxer the Unicorn','бьёт питомец · ты на дистанции')
    # 7 dwarf
    plate_show(b,t,w(151),w(157)-0.15,7,'ГНОМ','Maestro · Fortune Seeker',2)
    card_show(b,t,w(157),w(159)-0.1,'CreateItem','Create Item','крафт')
    card_show(b,t,w(158),w(164)-0.3,'Spoil','Spoil · Mass Sweeper','спойл · у спойлера масс-свип',y=500)
    big_counter(b,t,w(159)-0.05,w(164)-0.3,1,100,'×{}','рецепты крафта на сервере',y=WY+WH-60)
    # verdict
    tier_board(b,t,w(170)-0.05)
    # small META logo over the phone shots
    for t0_,t1_ in ((w(7),w(17)-0.15),):
        if t0_+0.2<=t<t1_:
            lg=fade_in(meta_logo(260),min(1,(t-t0_-0.2)/0.3)); b.alpha_composite(lg,(W-lg.width-60,WY+20))
