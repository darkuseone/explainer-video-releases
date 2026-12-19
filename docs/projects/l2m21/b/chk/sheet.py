import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import r
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
TS=[float(x) for x in sys.argv[2].split(',')]
def one(t):
    p=f'/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/l21/st/st_{t:.2f}.png'
    (r.cover_img() if t<0 else r.frame(t)).save(p); return p
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: ps=list(ex.map(one,TS))
    n=len(ps); cols=8; rows=(n+cols-1)//cols; w,h=270,480
    S=Image.new('RGB',(cols*w,rows*h)); d=ImageDraw.Draw(S)
    for k,(p,t) in enumerate(zip(ps,TS)):
        x,y=(k%cols)*w,(k//cols)*h; S.paste(Image.open(p).resize((w,h)),(x,y)); d.text((x+4,y+4),f'{t:.2f}',fill=(255,255,0))
    S.save(sys.argv[1],quality=85)
