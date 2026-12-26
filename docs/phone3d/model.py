# The iPhone Pro itself, true size, mm. build() -> dict(root, screen, front y, screen w/h). Landscape, camera side is -y, island on the left.
import bpy,math
from mathutils import Euler,Matrix
MM=0.001
def mat(n,c,metal=0.0,rough=0.4,coat=0.0,emit=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=0.02; return m
def outline(w,h,r,n=2.45,k=24):
    P=[]
    for sx,sz,a0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(k+1):
            a=math.radians(a0+90*i/k); c,s=math.cos(a),math.sin(a); x=math.copysign(abs(c)**(2/n),c); z=math.copysign(abs(s)**(2/n),s); P.append((sx*(w/2-r)+x*r,sz*(h/2-r)+z*r))
    return P
def slab(name,w,h,r,y0,y1,bev,m,cx=0,cz=0,par=None):
    """rounded plate in XZ, from y0 (front, -y) to y1, mm"""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; sp=c.splines.new('POLY'); P=outline(w-2*bev,h-2*bev,max(r-bev,0.05)); sp.points.add(len(P)-1); sp.use_cyclic_u=True
    for q,(x,z) in zip(sp.points,P): q.co=(x*MM,z*MM,0,1)
    c.extrude=((y1-y0)/2-bev)*MM; c.bevel_depth=bev*MM; c.bevel_resolution=6; o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); c.materials.append(m)
    o.matrix_local=Matrix.Translation((cx*MM,(y0+y1)/2*MM,cz*MM))@Euler((math.pi/2,0,0)).to_matrix().to_4x4(); o.parent=par; return o
def build():
    TI=mat('titan',(0.42,0.40,0.375),1.0,0.30); GL=mat('glass',(0.003,0.003,0.004),0,0.045); BK=mat('island',(0,0,0),0,0.12); BT=mat('btn',(0.46,0.44,0.41),1.0,0.28)
    root=bpy.data.objects.new('phone',None); bpy.context.scene.collection.objects.link(root); L,Hh,T=149.6,71.5,8.25; f=-T/2
    slab('body',L,Hh,11.6,f,T/2,1.9,TI,par=root); slab('front',L-1.9,Hh-1.9,10.8,f-0.12,f+1.5,0.10,GL,par=root)
    SW=145.2; SH=SW*920/2000; scr=slab('screen',SW,SH,8.9,f-0.150,f-0.130,0.0,BK,par=root); isl=slab('island',5.9,20.0,2.95,f-0.17,f-0.15,0.0,BK,cx=-SW/2+8.6,par=root)
    for x,l in ((-22,16),(38,16)): slab('b',l,2.9,1.4,0,1,0.3,BT,par=root).matrix_local=Matrix.Translation((x*MM,0,(Hh/2+0.05)*MM))                       # power + camera control: top edge when the island is left
    for x,l in ((-43,7),(-28,11),(-14,11)): slab('b',l,2.9,1.4,0,1,0.3,BT,par=root).matrix_local=Matrix.Translation((x*MM,0,-(Hh/2+0.05)*MM))@Euler((math.pi,0,0)).to_matrix().to_4x4()
    return dict(root=root,screen=scr,island=isl,f=f,SW=SW,SH=SH,Hh=Hh,T=T)
