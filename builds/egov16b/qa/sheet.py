import sys,glob
from PIL import Image,ImageDraw
fs=sys.argv[2:];out=sys.argv[1];tw,th=360,640;cols=min(6,len(fs));rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*(th+24)),(0,0,0));d=ImageDraw.Draw(S)
for k,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((tw,th));x=(k%cols)*tw;y=(k//cols)*(th+24);S.paste(im,(x,y+24));d.text((x+4,y+4),f.split('/')[-1],fill=(255,255,0))
S.save(out,quality=85)
