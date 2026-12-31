"""Textures: a school notebook sheet, tractor-feed printer paper with the chat, photo paper. python3 paper.py <dir>"""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from layout import ITEMS
D=sys.argv[1]+'/'; os.makedirs(D,exist_ok=True); r=np.random.RandomState(5)
def fibre(w,h,c,amt=5): n=r.normal(0,1,(h,w)); n=np.asarray(Image.fromarray((n*30+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(float)-128; return Image.fromarray((np.array(c)[None,None]+n[...,None]*amt/12).clip(0,255).astype(np.uint8))
# notebook: 5 mm squares, red margin, torn off the staples on the left
w,h=ITEMS['list'][3:5]; P=fibre(w,h,(243,240,228)); d=ImageDraw.Draw(P)
for x in range(14,w,50): d.line((x,0,x,h),fill=(176,190,214),width=2)
for y in range(20,h,50): d.line((0,y,w,y),fill=(176,190,214),width=2)
d.line((w-150,0,w-150,h),fill=(214,120,120),width=3); P.save(D+'grid.png')
# printer paper: pale bands, holes on both sides, the chat log of the clan
w,h=ITEMS['chat'][3:5]; P=fibre(w,h,(242,241,236)); d=ImageDraw.Draw(P)
for y in range(0,h,180): d.rectangle((70,y,w-70,y+90),fill=(226,234,226))
P=Image.blend(P,fibre(w,h,(242,241,236)),0.35); d=ImageDraw.Draw(P)
for x in (68,w-68): [d.line((x,y,x,y+9),fill=(196,196,190),width=2) for y in range(0,h,18)]
for y in range(40,h,128):
    for x in (34,w-34): d.ellipse((x-15,y-15,x+15,y+15),fill=(38,26,22))
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
CHAT=(('02:14','Ты','Добрый вечер.'),('02:15','Ты','Как пройти в Гиран?'),('02:16','Killer','ты чё, пьяный'),('02:18','Ты','Нет. Я трезвый.'),('02:19','Ты','Спасибо.'))
y=210; d.text((110,96),'ЛОГ КЛАНА   ночь',font=F(44),fill=(70,68,72),anchor='lm'); d.line((104,140,w-104,140),fill=(120,118,120),width=3); BOX=[]
for tm,n,s in CHAT:
    d.text((110,y),f'{tm}  {n}:',font=F(40),fill=(110,106,108) if n=='Ты' else (150,92,60),anchor='lm'); d.text((110,y+74),s,font=F(68),fill=(34,32,38),anchor='lm'); BOX.append((s,110,y+74)); y+=222
P.save(D+'tractor.png')
# photo paper: warm white frame, neutral picture field
for n,(k,cx,cy,w,h,rot,m) in ITEMS.items():
    if k!='print': continue
    P=fibre(w,h,(240,236,226),2); ImageDraw.Draw(P).rectangle((m[0],m[1],w-m[2]-1,h-m[3]-1),fill=(231,231,231)); P.save(D+n+'.png')
# the yellow note with the password
P=fibre(430,430,(250,214,84),3); P.save(D+'sticky.png')
