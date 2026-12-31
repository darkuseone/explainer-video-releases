"""Where everything hangs on the carpet (l2m37). Units: plate px, 1 px = 0.1 mm, y down. Shared by board.py (Blender) and wall.py (compositing)."""
import math
PW,PH=4000,6800
# name: kind, cx, cy, w, h, turn (deg, clockwise on screen), margins of the picture (left, top, right, bottom) or None for paper
ITEMS={
 'hero': ('print',2000,1060,920,1400,-2.0,(42,42,42,180)),
 'p40':  ('print', 745,1100,920,1400, 3.0,(42,42,42,180)),
 'p41':  ('print',3250,1085,920,1400, 2.2,(42,42,42,180)),
 'list': ('grid', 3235,2590,900,1240,-2.6,None),
 'p42':  ('print',2010,2620,920,1400, 1.7,(42,42,42,180)),
 'sword':('print', 755,2650,920,1400,-3.2,(42,42,42,180)),
 'pw':   ('print', 755,4200,920,1400, 2.4,(42,42,42,180)),
 'p43':  ('print', 765,5760,920,1400,-1.8,(42,42,42,180)),
 's1':   ('print',1655,5430,560, 740,-4.0,(28,28,28,130)),
 's2':   ('print',2330,5480,560, 740, 3.6,(28,28,28,130)),
 's3':   ('print',1985,6240,560, 740,-1.6,(28,28,28,130)),
 'chat': ('tractor',3245,5790,1010,1380,1.9,None),
 'clock':('print',3010,3690,760, 560,-3.4,(34,34,34,34)),
 'door': ('print',3330,4470,800,1180, 2.4,(36,36,36,36)),
 'dad':  ('print',2005,4170,1000,1460,0.9,(44,44,44,170)),
}
PINC={'hero':(0.85,0.20,0.03),'dad':(0.85,0.20,0.03)}                 # the others are cream
def loc(n,u,v):
    """u,v in px from the centre of the item (y down) -> plate px"""
    _,cx,cy,w,h,r,_m=ITEMS[n]; a=math.radians(r); return cx+u*math.cos(a)-v*math.sin(a),cy+u*math.sin(a)+v*math.cos(a)
def quad(n):
    """corners of the picture (or of the whole sheet): TL,TR,BR,BL"""
    k,cx,cy,w,h,r,m=ITEMS[n]; l,t,rr,b=m or (0,0,0,0); return [loc(n,x,y) for x,y in ((-w/2+l,-h/2+t),(w/2-rr,-h/2+t),(w/2-rr,h/2-b),(-w/2+l,h/2-b))]
def pin(n): k,cx,cy,w,h,r,m=ITEMS[n]; return loc(n,0,-h/2+24)
