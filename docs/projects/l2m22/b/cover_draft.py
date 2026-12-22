# l2m22 cover draft (before the script is approved): l2m21 kit «Halide & Glass» + dorm.jpg from l2m12, real PC frame on the CRT.
import sys,os
B=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,B+'../../l2m21/b')
import r
from PIL import Image,ImageFilter
D=r.D; W,H=r.W,r.H
r.G12=B+'../../l2m12/b/gen/'
r.QUAD['dorm']=((336,531),(560,527),(578,745),(351,760)); r.SCRSZ['dorm']=(800,600)
im=r.screen_comp(r.gimg('dorm'),'dorm',D.cover(r.load('field',60),800,600,z=1.0),bright=1.15,glare=0.06)
b=D.cover(im,W,H,z=1.12,cx=0.6,cy=0.45).convert('RGBA'); b.alpha_composite(r.h_shade()); b.alpha_composite(r.h_shade())
def put(s,f,col,y,sp=2):
    T=D.text_img(s,f,col+(255,),spacing=sp)
    if T.width>1040: T=T.resize((1040,int(T.height*1040/T.width)),Image.LANCZOS)
    b.alpha_composite(T,(int(W/2-T.width/2),int(y-T.height/2)))
put('НЕ ВЫКЛЮЧАЙ',D.LORA(142),D.CAPC,270); put('КОМП!',D.LORA(250),D.STAMP,470)
r.put_stamp(b,'03:47',84,560,652)
put('там продаётся меч',D.LORAI(100),D.WHITE,1500)
b.alpha_composite(r.vignette()); D.grain(b,4,amt=3.0).convert('RGB').save(sys.argv[1],quality=92)
