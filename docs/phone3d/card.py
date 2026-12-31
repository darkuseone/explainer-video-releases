# The phone of the end card: floats and turns a little on a transparent film. usage: python3 card.py <outdir> <i0> <i1> <step> <spp> [N: a swing from left to right in N steps, for ../banner]
import bpy,sys,math,json,os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
from model import *
TURN=int(sys.argv[6]) if len(sys.argv)>6 else 0; out,i0,i1,st,spp=os.path.abspath(sys.argv[1]),*map(int,sys.argv[2:6]); os.makedirs(out,exist_ok=True); S=bpy.context.scene; P=build(); root=P['root']
def area(loc,size,sy,e,c):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.shape='RECTANGLE'; l.size=size; l.size_y=sy; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-0.40,-0.02,0.16),0.10,0.35,3.2,(1,0.50,0.18)); area((0.42,-0.04,0.10),0.08,0.35,2.2,(0.35,0.80,1.0)); area((0.05,0.10,0.45),0.5,0.06,3.0,(1,0.9,0.8)); area((-0.1,-0.35,-0.42),0.45,0.05,0.7,(1,0.75,0.55)); area((0.12,-0.7,0.30),0.05,0.30,0.5,(1,1,1))
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(0.012,0.011,0.012,1)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.lens=85; cam.sensor_width=36; cam.sensor_fit='HORIZONTAL'; D=0.3785; co.location=(0,-D,0); co.rotation_euler=(math.pi/2,0,0)
r=S.render; r.engine='CYCLES'; r.resolution_x=1080; r.resolution_y=640; r.film_transparent=True; c=S.cycles; c.samples=spp; c.use_denoising=True; c.max_bounces=5; r.use_persistent_data=True; S.view_settings.view_transform='Standard'
r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='16'
eo=lambda x:1-(1-min(1,max(0,x)))**3; J=json.load(open(out+'/q.json')) if os.path.exists(out+'/q.json') else {}
for i in range(i0,i1,st):
    u=(i-15.5)/25; p=eo(u/0.75)                                       # swings in, then a slow sway
    yaw=-34*(1-p)+5.0*math.sin(u*1.15+0.5)*p-1.5; pit=10*(1-p)-3.5+1.6*math.sin(u*0.9); rol=-3*(1-p)+0.6*math.sin(u*0.8+1)
    if TURN: k=math.sin(math.pi*(i/TURN-0.5)); yaw,pit,rol=27*k,6-1.5*k,-1.5+2.5*k      # the banner: frame 0 = full left, TURN = full right; ../banner plays them back and forth
    root.rotation_mode='ZXY'; root.rotation_euler=(math.radians(pit),math.radians(rol),math.radians(yaw)); bpy.context.view_layer.update(); q=[]
    for sx,sz in ((-1,1),(1,1),(1,-1),(-1,-1)): v=world_to_camera_view(S,co,root.matrix_world@Vector((sx*P['SW']/2*MM,(P['f']-0.15)*MM,sz*P['SH']/2*MM))); q.append((v.x*1080,(1-v.y)*640))
    r.filepath=f'{out}/c{i:03d}.png'; bpy.ops.render.render(write_still=True); json.dump(q,open(f'{out}/q{i:03d}.json','w'))
