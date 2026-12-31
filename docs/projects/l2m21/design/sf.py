# style frames for l2m21 «Halide & Glass»: python3 -I sf.py <out_dir>
import sys, os, importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.abspath(HERE+'/..')+'/../'
sys.path.insert(0,HERE+'/../b')
import d21 as D
from PIL import Image, ImageDraw
spec=importlib.util.spec_from_file_location('r20',P+'l2m20/b/r.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OUT=sys.argv[1]
def fr(shot,i): return R.load(shot,i)
def still(p): return Image.open(P+p).convert('RGB')

def hook():
    b=D.desk().copy()
    ph=D.cover(fr('pc_castle',45),900,506,z=1.08)
    card=D.print_card(ph,900,506,date="'06 12 13",seed=1)
    D.place(b,card,540,640,rot=-2.2)
    L=D.mono_label('АРХИВ  ·  КОРЕЯ  ·  ДЕКАБРЬ 2006',28); b.alpha_composite(L,(64,150))
    L=D.mono_label('01/24',28); b.alpha_composite(L,(D.W-64-L.width,150))
    S=D.stamp_img('20',300); T=D.text_img('ЛЕТ',D.MONOB(64),D.CAPC+(235,),shadow=0,pad=8,spacing=10)
    sw=S.width-2*int(300*0.7); tw=sw+18+T.width; x=D.W/2-tw/2
    b.alpha_composite(S,(int(x-int(300*0.7)),int(1070-S.height/2)))
    b.alpha_composite(T,(int(x+sw+18-8),int(1070+150-T.height+10)))
    C=D.text_img('Многие ждали этого',D.LORA(88),D.CAPC+(255,)); b.alpha_composite(C,(int(D.W/2-C.width/2),int(1330-C.height/2)))
    return D.grain(b,1)

def archive():
    b=D.desk(lamp=(0.62,0.35)).copy()
    frames=[fr('castle',40),fr('epic_h',60),fr('pvp_h',60),fr('throne',30),fr('field',40)]
    S=D.film_strip(frames,250,offset=180,first_no=12)
    D.place(b,S,540,300,rot=-1.6)
    p1=D.print_card(D.cover(still('l2m13/b/gen/pcbang.jpg'),460,600,cy=0.45),460,600,date="'06 12 30",seed=2,fade=0.18,desat=0.25)
    D.place(b,p1,250,960,rot=6.5)
    p2=D.print_card(D.cover(fr('pvp_h',80),560,420),560,420,date="'07 03 17",seed=3,fade=0.2,desat=0.3)
    D.place(b,p2,850,1120,rot=-7)
    av=fr('av10',40).crop((240,330,960,1230))
    p3=D.print_card(D.cover(av,560,700),560,700,date="'26 12 19",seed=4,toned=False)
    D.place(b,p3,560,930,rot=2.0,lift=0.4)
    tp=D.tape(190,54,seed=3); D.place(b,tp,560,560,rot=-4,shadow=0.25)
    C=D.text_img('А теперь представьте',D.LORA(80),D.CAPC+(255,)); b.alpha_composite(C,(int(D.W/2-C.width/2),int(1400-C.height/2)))
    L=D.mono_label('ЖИВОЙ КАДР  ·  2026',26); b.alpha_composite(L,(int(D.W/2-L.width/2),1490))
    return D.grain(b,2)

def glass():
    b=D.glass_bg().copy()
    g=fr('r_snow',60)
    R.put_phone(b,g,540,800,k=0.86)
    L=D.mono_label('2006',30,a=0.5); b.alpha_composite(L,(100,330))
    L2=D.mono_label('2026',30,a=0.9); b.alpha_composite(L2,(D.W-100-L2.width,330))
    d=ImageDraw.Draw(b); d.line((100+L.width+20,330+L.height/2,D.W-100-L2.width-20,330+L.height/2),fill=D.CAPC+(90,),width=2)
    for k in range(11):
        x=100+L.width+20+k*(D.W-200-L.width-L2.width-40)/10; d.line((x,330+L.height/2-8,x,330+L.height/2+8),fill=D.CAPC+(120,),width=2)
    S=D.stamp_img("'26 12 19",40,col=(235,240,248),glow=0.6); b.alpha_composite(S,(int(970-S.width+28),int(1045-S.height/2)))
    C1=D.text_img('Тот же ',D.LORA(104),D.WHITE+(255,)); C2=D.text_img('Гиран.',D.LORA(104),D.STAMP+(255,))
    x=D.W/2-(C1.width+C2.width-60)/2
    b.alpha_composite(C1,(int(x),int(1320-C1.height/2))); b.alpha_composite(C2,(int(x+C1.width-60),int(1320-C2.height/2)))
    L=D.mono_label('ЗАПИСЬ С ТЕЛЕФОНА',26,a=0.55); b.alpha_composite(L,(int(D.W/2-L.width/2),1420))
    return D.grain(b,3,amt=2.5)

def cover():
    b=D.desk(lamp=(0.5,0.3)).copy()
    gl=D.glass_bg().copy(); m=Image.linear_gradient('L').resize((D.W,D.H)).point(lambda v:0 if v<120 else min(255,(v-120)*3))
    b=Image.composite(gl,b,m)
    ph=D.cover(fr('pc_castle',45),820,461,z=1.08)
    D.place(b,D.print_card(ph,820,461,date="'06",seed=1,stamp_h=46),520,800,rot=-3.2)
    x0,y0,sw,sh=R.put_phone(b,fr('r_snow',60),560,1200,k=0.86)
    S=D.stamp_img("'26",40,col=(235,240,248),glow=0.6); b.alpha_composite(S,(int(x0+sw-S.width+10),int(y0+sh-S.height+4)))
    T1=D.text_img('ТОТ САМЫЙ',D.LORA(96),D.CAPC+(255,),spacing=6); b.alpha_composite(T1,(int(D.W/2-T1.width/2),int(330-T1.height/2)))
    T2=D.text_img('INTERLUDE',D.LORA(150),D.STAMP+(255,),spacing=4); b.alpha_composite(T2,(int(D.W/2-T2.width/2),int(462-T2.height/2)))
    T3=D.text_img('теперь на телефоне',D.LORAI(92),D.WHITE+(255,)); b.alpha_composite(T3,(int(D.W/2-T3.width/2),int(1490-T3.height/2)))
    L=D.mono_label('2006  →  2026',30,a=0.7); b.alpha_composite(L,(int(D.W/2-L.width/2),1572))
    return D.grain(b,4,amt=3)

for name,fn in (('sf1_hook',hook),('sf2_archive',archive),('sf3_glass',glass),('sf0_cover',cover)):
    fn().convert('RGB').save(f'{OUT}/{name}.png'); print(name)
