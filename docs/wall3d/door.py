# A door of a Soviet flat opens on a dark room lit by a CRT. python3 door.py <out dir> <pct> <spp> <i0> <i1> <n>: frame i of n, 0 = shut, n-1 = open
import bpy,sys,math
from mathutils import Vector
OUT,pct,spp,i0,i1,N=sys.argv[1],*map(int,sys.argv[2:7])
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection
def mat(n,c,rough=0.5,metal=0,bump=0,scale=8): 
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if bump: no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=scale; no.inputs['Detail'].default_value=8; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=0.004; t.links.new(no.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    return m
PAINT=mat('paint',(0.62,0.58,0.50),0.32,0,0.25,14); WALL=mat('wall',(0.30,0.20,0.13),0.8,0,0.4,40); STEEL=mat('steel',(0.7,0.62,0.5),0.25,1); FLOOR=mat('floor',(0.20,0.10,0.045),0.28,0,0.2,6); DARK=mat('dark',(0.05,0.05,0.06),0.7)
def box(x0,x1,y0,y1,z0,z1,m,par=None,bev=0.004):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); o.location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2); bpy.ops.object.transform_apply(location=True,scale=True); o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    o.parent=par; return o
W,H=0.80,2.00
box(-3,-0.08,0,0.12,0,2.7,WALL,bev=0); box(W+0.08,3,0,0.12,0,2.7,WALL,bev=0); box(-3,3,0,0.12,H+0.08,2.7,WALL,bev=0); box(-3,3,-3,4,-0.05,0,FLOOR,bev=0)
for a in ((-0.09,0.0,-0.02,0.14,0,H+0.09),(W,W+0.09,-0.02,0.14,0,H+0.09),(-0.09,W+0.09,-0.02,0.14,H,H+0.09)): box(*a,PAINT)
D=bpy.data.objects.new('door',None); COL.objects.link(D); D.location=(0,0.03,0)
box(0.004,W-0.004,0,0.04,0.008,H-0.004,PAINT,D)
for x0,x1,z0,z1 in ((0.10,0.70,0.16,0.80),(0.10,0.70,0.98,1.84)):
    for a in ((x0,x0+0.035,z0,z1),(x1-0.035,x1,z0,z1),(x0,x1,z0,z0+0.035),(x0,x1,z1-0.035,z1)): box(a[0],a[1],-0.012,0.002,a[2],a[3],PAINT,D,0.005)
box(W-0.085,W-0.045,-0.006,0,0.86,1.06,STEEL,D,0.003); box(W-0.075,W-0.055,-0.055,0,0.985,1.005,STEEL,D,0.004); box(W-0.185,W-0.055,-0.062,-0.044,0.984,1.006,STEEL,D,0.008)
# the room: the back wall with the glow of the tube, the back of a chair
box(-1.5,2.3,3.2,3.3,0,2.7,WALL,bev=0); box(0.95,1.75,2.3,2.9,0.70,0.74,DARK); mon=box(1.08,1.52,2.45,2.85,0.76,1.12,DARK,None,0.02); box(0.92,1.42,1.62,1.66,0.45,1.0,DARK,None,0.02)
def area(loc,tgt,s,e,c): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.size=s; o=bpy.data.objects.new('l',l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
area((1.25,2.35,1.0),(0.5,0,0.9),0.42,95,(0.42,0.66,1.0)); area((-1.3,-1.6,2.3),(0.4,0,1.0),0.5,11.0,(1,0.62,0.33)); W_=bpy.data.worlds.new('w'); S.world=W_; W_.use_nodes=True; W_.node_tree.nodes['Background'].inputs[0].default_value=(0.10,0.12,0.2,1); W_.node_tree.nodes['Background'].inputs[1].default_value=0.03
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; co.location=(0.20,-2.35,1.30); co.rotation_euler=(Vector((0.46,0,0.98))-co.location).to_track_quat('-Z','Y').to_euler(); cam.lens=46; cam.sensor_fit='VERTICAL'; cam.sensor_height=30
r=S.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=1092,1662; r.resolution_percentage=pct; c=S.cycles; c.samples=spp; c.use_denoising=True; c.max_bounces=5; S.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'; r.use_persistent_data=True
for i in range(i0,i1):
    k=i/(N-1); D.rotation_euler=(0,0,math.radians(1.0+62*k*k*(3-2*k))); r.filepath=f'{OUT}/d{i:03d}.png'; bpy.ops.render.render(write_still=True)
