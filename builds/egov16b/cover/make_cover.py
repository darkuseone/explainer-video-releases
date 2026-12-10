# egov16b cover: gt15/«пятница» style — generated art + huge Montserrat Black lines, red slanted plaque, gold line, gold tag
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1080,1920
F='/usr/share/fonts/truetype/sand-box/google/Montserrat/'
import glob
VF=[p for p in glob.glob(F+'*.ttf') if 'Italic' not in p][0]
def font(s):
    f=ImageFont.truetype(VF,s)
    try: f.set_variation_by_axes([900])
    except Exception: pass
    return f
RED=(230,57,70);GOLD=(228,179,90);VOID=(14,15,18);WHITE=(255,255,255)
art=Image.open('art2.jpg').convert('RGB')
s=max(W/art.width,H/art.height)
art=art.resize((round(art.width*s),round(art.height*s)),Image.LANCZOS)
art=art.crop(((art.width-W)//2,(art.height-H)//2,(art.width-W)//2+W,(art.height-H)//2+H))
art=art.filter(ImageFilter.UnsharpMask(3,120,2))
art=ImageEnhance.Color(art).enhance(1.12)
bg=art.convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(max(0,min(1,(860-y)/420))*150))
dk=Image.new('RGBA',(W,H),VOID+(255,));dk.putalpha(g.resize((W,H)));bg.alpha_composite(dk)
def fit(s,maxw,size):
    while font(size).getlength(s)>maxw: size-=2
    return font(size)
def text_layer(s,f,fill=WHITE,grad=None,stroke=6):
    bb=f.getbbox(s,stroke_width=stroke);w=bb[2]-bb[0]+80;h=bb[3]-bb[1]+80
    L=Image.new('RGBA',(w,h));o=(40-bb[0],40-bb[1])
    sh=Image.new('RGBA',(w,h));ImageDraw.Draw(sh).text((o[0]+4,o[1]+10),s,font=f,fill=(0,0,0,235),stroke_width=stroke+4)
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    if grad:
        m=Image.new('L',(w,h));ImageDraw.Draw(m).text(o,s,font=f,fill=255)
        gi=Image.new('RGBA',(w,h))
        for y in range(h):
            t=y/h;c=tuple(int(grad[0][i]*(1-t)+grad[1][i]*t) for i in range(3))
            ImageDraw.Draw(gi).line([(0,y),(w,y)],fill=c+(255,))
        st=Image.new('RGBA',(w,h));ImageDraw.Draw(st).text(o,s,font=f,fill=(0,0,0,0),stroke_width=stroke,stroke_fill=(10,8,6,255))
        L.alpha_composite(st);gi.putalpha(m);L.alpha_composite(gi)
    else:
        ImageDraw.Draw(L).text(o,s,font=f,fill=fill+(255,),stroke_width=stroke,stroke_fill=(10,10,12,255))
    return L
def plaque(s,f,bgc,fg,angle=0,padx=40,pady=22,outline=None):
    bb=f.getbbox(s);w=bb[2]-bb[0]+2*padx;h=bb[3]-bb[1]+2*pady
    P=Image.new('RGBA',(w+60,h+60));d=ImageDraw.Draw(P)
    sh=Image.new('RGBA',P.size);ImageDraw.Draw(sh).rectangle((34,40,w+34,h+40),fill=(0,0,0,200));P.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d.rectangle((30,30,w+30,h+30),fill=bgc+(255,),outline=(outline+(255,)) if outline else None,width=4 if outline else 0)
    d.text((30+padx-bb[0],30+pady-bb[1]),s,font=f,fill=fg+(255,))
    return P.rotate(angle,expand=True,resample=Image.BICUBIC) if angle else P
def pc(L,y): bg.alpha_composite(L,((W-L.width)//2,y))
pc(plaque('ЭГОВИРУСЫ · NATURE',font(46),VOID,GOLD,padx=26,pady=12,outline=GOLD),120)
pc(text_layer('РОДНЯ ОСПЫ',fit('РОДНЯ ОСПЫ',900,170)),235)
pc(plaque('В КИШЕЧНИКЕ',fit('В КИШЕЧНИКЕ',820,140),RED,WHITE,angle=3),430)
pc(text_layer('У 180 МЛН ЛЮДЕЙ',fit('У 180 МЛН ЛЮДЕЙ',940,120),grad=((255,236,140),(228,160,40)),stroke=5),640)
bg.convert('RGB').save('cover.jpg',quality=95,subsampling=0)
bg.convert('RGB').resize((270,480),Image.LANCZOS).save('thumb.jpg',quality=90)
print('ok',VF)
