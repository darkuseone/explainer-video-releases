# The evidence wall: a wall carpet, prints, a notebook sheet, printer paper, pins. Cycles, straight from above (orthographic), so wall.py can fly over it with an exact homography.
# usage: python3 board.py <textures dir> <carpet.jpg> <out prefix> <pct> <spp> <pass lamp|amb> <strip i> <of n>      |      python3 board.py <textures dir> - <out.png> 100 <spp> sprite <sticky|new>
import bpy,sys,math,os
from mathutils import Vector,Euler,Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from layout import *
T,CARPET,OUT,pct,spp,ps=os.path.abspath(sys.argv[1])+'/',sys.argv[2],os.path.abspath(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; U=1e-4
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection; SPR=ps=='sprite'
def tex(n,path,rough=0.6,coat=0.0,bump=0.0,noise=0.0,k=1.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path); i.interpolation='Cubic'; i.extension='EXTEND'; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Specular IOR Level'].default_value=0.25
    t.links.new(i.outputs[0],b.inputs['Base Color'])
    if bump or noise:
        no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=noise; no.inputs['Detail'].default_value=3; tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],no.inputs['Vector'])
        bw=t.nodes.new('ShaderNodeRGBToBW'); t.links.new(i.outputs[0],bw.inputs[0]); mx=t.nodes.new('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; t.links.new(bw.outputs[0],mx.inputs[0]); mx.inputs[1].default_value=1.4 if bump>0.5 else 0.0; t.links.new(no.outputs[0],mx.inputs[2])
        bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=min(1,bump); bu.inputs['Distance'].default_value=0.0011 if bump>0.5 else 0.0002; t.links.new(mx.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    return m
def sheet(name,w,h,m,z0,curl,bow,flap=0.0,seed=0,n=48):
    """a sheet of paper, px; pinned at the top: the lower corners lift"""
    V=[];F=[];UV=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n; x,y=(u-0.5)*2,(v-0.5)*2; z=z0+bow*(1-x*x)*0.6*(0.5-0.5*y)+curl*(abs(x)**3.2)*(max(0,-y)**2.2)*(1.0 if x*(1 if seed%2 else -1)>0 else 0.55)+curl*0.35*(abs(x)**4)*(max(0,y)**3)+flap*(max(0,-y)**2)
            V.append(((u-0.5)*w*U,(v-0.5)*h*U,z*U)); UV.append((u,v))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); l=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: l.data[li].uv=UV[me.loops[li].vertex_index]
    me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new(name,me); COL.objects.link(o); me.materials.append(m); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=2.6*U; so.offset=-1; return o
def P(x,y,z=0): return Vector(((x-PW/2)*U,-(y-PH/2)*U,z*U))
def plain(n,c,rough=0.35,coat=0.4): m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; return m
def pin3(x,y,c,z=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=27*U,location=P(x,y,z+26)); o=bpy.context.object; o.scale=(1,1,0.86); o.data.materials.append(plain('pin',c)); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; co.location=(0,0,1); W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']
r=S.render; r.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_denoising=True; c.max_bounces=4; c.device='CPU'; S.view_settings.view_transform='Standard'; r.resolution_percentage=pct
def lamp(e=3.4): l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(2.6); o=bpy.data.objects.new('s',l); COL.objects.link(o); o.rotation_euler=Vector((0.62,-0.60,-0.62)).to_track_quat('-Z','Y').to_euler()
if SPR:
    n=sys.argv[7]; w,h=(430,430) if n=='sticky' else (1000,1460); o=sheet('s',w,h,tex(n,T+('sticky.png' if n=='sticky' else 'dad.png'),0.7 if n=='sticky' else 0.4),4,0 if n=='sticky' else 46,0,60 if n=='sticky' else 0,seed=1); r.resolution_x,r.resolution_y=w+80,h+80; cam.ortho_scale=max(w,h)*U+80*U; r.film_transparent=True; lamp(); bg.inputs[0].default_value=(1,0.93,0.86,1); bg.inputs[1].default_value=0.22
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.filepath=OUT; bpy.ops.render.render(write_still=True); sys.exit()
bpy.ops.mesh.primitive_plane_add(size=1); g=bpy.context.object; g.scale=(PW*U*1.04,PH*U*1.04,1); g.data.materials.append(tex('carpet',CARPET,0.95,0,1.0,2600))
for i,(n,(k,cx,cy,w,h,rot,m)) in enumerate(ITEMS.items()):
    f={'print':n,'grid':'grid','tractor':'tractor'}[k]; pr=k=='print'; o=sheet(n,w,h,tex(n,T+f+'.png',0.42 if pr else 0.8,0.25 if pr else 0,0.15,9000),5,(34,52,40,60)[i%4] if pr else 70,8 if pr else 16,seed=i); o.location=P(cx,cy,2+(i%3)*2+(14 if n in('door','s2','dad') else 0)); o.rotation_euler=(0,0,-math.radians(rot)); x,y=pin(n); pin3(x,y,PINC.get(n,(0.80,0.72,0.58)))
r.resolution_x,r.resolution_y=PW,PH; cam.ortho_scale=PH*U; bpy.context.view_layer.update()
if ps=='lamp': lamp(3.6); bg.inputs[0].default_value=(1,0.9,0.8,1); bg.inputs[1].default_value=0.10
else: bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1.0
i,n=int(sys.argv[7]),int(sys.argv[8]); r.use_border=True; r.use_crop_to_border=True; r.border_min_x=0; r.border_max_x=1; r.border_max_y=1-i/n; r.border_min_y=1-(i+1)/n
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='16'; r.filepath=f'{OUT}_{ps}{i}.exr'; bpy.ops.render.render(write_still=True)
