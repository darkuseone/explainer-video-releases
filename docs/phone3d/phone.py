# A true-size iPhone Pro (149.6 x 71.5 x 8.25 mm) in landscape, on a desk. Cycles passes for compositing footage:
#  <out>_off.exr   the scene, screen dark (glass reflections)      <out>_lit.exr  only the light of a white screen
#  <out>_mask.png  screen coverage (corners, island, focus blur)   <out>.json     4 screen corners in px (TL,TR,BR,BL)
import bpy,sys,math,json,os
from mathutils import Vector,Euler,Matrix
from bpy_extras.object_utils import world_to_camera_view
A=os.environ.get('ASSETS',os.path.abspath('assets'))+'/'; MM=0.001
scene,out,pct,spp=sys.argv[1],os.path.abspath(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
DESK=scene in ('desk','side','close','right','sofa')
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from model import *
P_=build(); root,scr,f,SW,SH,Hh,T=[P_[k] for k in ('root','screen','f','SW','SH','Hh','T')]
def gltf(n):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A+f'{n}/{n}.gltf'); return [o for o in bpy.data.objects if o not in b]
def bb(o): c=[o.matrix_world@Vector(v) for v in o.bound_box]; return [min(p[i] for p in c) for i in range(3)],[max(p[i] for p in c) for i in range(3)]
def area(loc,target,size,e,c,sy=None):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.size=size; l.shape='RECTANGLE'; l.size_y=sy or size; o=bpy.data.objects.new('l',l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
# desk
tb=gltf('wooden_table_02'); bpy.context.view_layer.update(); mz=max(bb(o)[1][2] for o in tb if o.type=='MESH')
for o in tb:
    if o.parent is None: o.location.z-=mz
KIT=scene.startswith('kitchen'); lean=math.radians(20 if DESK else 24 if KIT else 68); root.rotation_euler=(-lean,0,0); root.location=(0,0,0); bpy.context.view_layer.update()
lo=min((root.matrix_world@Vector((0,y*MM,-Hh/2*MM))).z for y in (f,T/2)); root.location.z=-lo+0.0004
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; cam.lens=60; cam.sensor_width=36; cam.sensor_fit='HORIZONTAL'
tea=gltf('tea_set_01'); keep=[]
for o in tea:
    if o.type=='MESH' and o.name.split('tea_set_01_')[-1] in ('cup_small_01','saucer_circular_04'): keep.append(o)
    elif o.type=='MESH': o.hide_render=True
bk=gltf('book_encyclopedia_set_01')
for o in bk:
    if o.type=='MESH': o.hide_render=True
if DESK:
    # two books lying behind the phone hold it; a cup of tea to the right, out of focus
    for i,(n,rz) in enumerate((('17',3),('18',-5))):
        o=next(q for q in bk if q.name.endswith('book'+n)); o.hide_render=False; mn,mx=bb(o); c=Vector([(a+b)/2 for a,b in zip(mn,mx)]); M=o.matrix_world.copy(); th=mx[0]-mn[0]
        z=0.018+0.036*0 if i==0 else 0.0365+th/2; R_=Euler((0,0,math.radians(rz))).to_matrix().to_4x4()@Euler((0,math.pi/2,0)).to_matrix().to_4x4()@Euler((math.pi/2,0,0)).to_matrix().to_4x4()
        o.parent=None; o.matrix_world=Matrix.Translation((0.012,0.124 if i==0 else 0.128,th/2+0.0005 if i==0 else 0.037+th/2))@Euler((0,0,math.radians(rz))).to_matrix().to_4x4()@Euler((0,math.pi/2,0)).to_matrix().to_4x4()@Matrix.Translation(-c)@M
    for o in keep: o.parent=None; o.location+=Vector((0.105-0.1535,0.30-(0.19 if 'saucer' in o.name else -0.05),0.004 if 'cup' in o.name else 0.001))
    co.location=(0.030,-0.262,0.088); tgt=Vector((0.001,0,0.035)); foc=0
    if scene=='side': co.location=(-0.150,-0.205,0.105); tgt=Vector((-0.004,0,0.035)); cam.lens=58
    if scene=='close': co.location=(0.016,-0.165,0.066); tgt=Vector((0.004,0,0.034)); cam.lens=60      # the screen is wider than the frame: windows and lists are readable
    if scene=='right': co.location=(0.150,-0.225,0.085); tgt=Vector((0.012,0,0.034)); cam.lens=58
    if scene=='sofa':
        # evening on the sofa: a knitted blanket, two cushions behind the phone, the glasses of l2m37 beside it
        for o in list(tb)+list(bk)+list(tea):
            if o.type=='MESH': o.hide_render=True
        import numpy as np
        from props import spectacles
        def cloth(name,x0,x1,y0,y1,z,amp,tex,rep,seed,n=150,fold=0.0):
            r_=np.random.RandomState(seed); ph=r_.rand(10)*6.28; fr=r_.uniform(9,34,(10,2))*r_.choice((-1,1),(10,2)); V=[];F=[];U_=[]
            for j in range(n+1):
                for i in range(n+1):
                    x,y=x0+(x1-x0)*i/n,y0+(y1-y0)*j/n; h=sum(math.sin(fr[k][0]*x+fr[k][1]*y+ph[k]) for k in range(10))/10; near=min(1,max(0,(math.hypot(x/0.10,(y-0.0)/0.035)-0.9)/1.0)); V.append((x,y,z+amp*h*near-0.0005+fold*max(0,y-0.10)**1.6)); U_.append((x*rep,y*rep))
            for j in range(n):
                for i in range(n): q=j*(n+1)+i; F.append((q,q+1,q+n+2,q+n+1))
            me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); l=me.uv_layers.new()
            for lo_ in me.loops: l.data[lo_.index].uv=U_[lo_.vertex_index]
            me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new(name,me); COL.objects.link(o); m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; p_=t.nodes['Principled BSDF']; p_.inputs['Specular IOR Level'].default_value=0.15; p_.inputs['Sheen Weight'].default_value=0.25
            im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(A+tex+'_diff.jpg'); hs=t.nodes.new('ShaderNodeMixRGB'); hs.blend_type='MULTIPLY'; hs.inputs[0].default_value=1; hs.inputs[2].default_value=(0.95,0.60,0.40,1); t.links.new(im.outputs[0],hs.inputs[1]); t.links.new(hs.outputs[0],p_.inputs['Base Color'])
            nm=t.nodes.new('ShaderNodeTexImage'); nm.image=bpy.data.images.load(A+tex+'_nor.jpg'); nm.image.colorspace_settings.name='Non-Color'; nn=t.nodes.new('ShaderNodeNormalMap'); nn.inputs[0].default_value=1.0; t.links.new(nm.outputs[0],nn.inputs[1]); t.links.new(nn.outputs[0],p_.inputs['Normal']); p_.inputs['Roughness'].default_value=0.95; me.materials.append(m); return o
        cloth('blanket',-0.6,0.6,-0.34,0.75,0.0,0.007,'gingham_check',6.0,3)
        pl=gltf('throw_pillows_01'); bpy.context.view_layer.update(); print('PILLOWS',[(o.name,[round(v,2) for v in bb(o)[0]+bb(o)[1]]) for o in pl if o.type=='MESH'])
        e=bpy.data.objects.new('pl',None); COL.objects.link(e)
        for o in pl:
            if o.parent is None: o.parent=e
        ms=[o for o in pl if o.type=='MESH']; mn=[min(bb(o)[0][i] for o in ms) for i in range(3)]; mx=[max(bb(o)[1][i] for o in ms) for i in range(3)]; e.scale=(0.62,)*3; e.location=(-(mn[0]+mx[0])/2*0.62+0.02,0.075-mn[1]*0.62,-mn[2]*0.62-0.02)
        spectacles(A,(0.012,-0.150,0.006),math.radians(172),0.0); co.location=(0.016,-0.330,0.215); tgt=Vector((0.004,-0.020,0.012)); cam.lens=70; area((-0.30,-0.70,0.60),(0,-0.1,0),0.5,3.2,(1,0.78,0.55))
    area((-0.55,0.35,0.55),(0,0,0.03),0.22,4.2,(1,0.66,0.36)); area((0.7,0.9,0.7),(0,0,0),0.5,2.6,(0.32,0.52,1.0)); area((-0.35,-0.55,0.75),(0,0,0),0.6,0.35,(1,0.82,0.62),0.1)
elif KIT:
    from food import soup
    soup(COL,(0.112,-0.146,0) if scene=='kitchen2' else (0.022,-0.158,0))
    for n,x,y,rz in (('pot_enamel_01',-0.02,0.135,20),('vintage_electric_kettle',0.30,0.62,-40),('wooden_cutting_board',-0.36,0.42,25)):
        g=gltf(n); e=bpy.data.objects.new(n,None); COL.objects.link(e)
        for o in g:
            if o.parent is None: o.parent=e
        e.location=(x,y,0); e.rotation_euler=(0,0,math.radians(rz))
    for o in keep: o.hide_render=True
    if scene=='kitchen3': co.location=(-0.050,-0.330,0.190); tgt=Vector((0.012,-0.110,0.020)); cam.lens=70      # the soup in focus, the phone behind it
    elif scene=='kitchen': co.location=(0.002,-0.375,0.345); tgt=Vector((0.002,-0.066,0.0)); cam.lens=84
    else: co.location=(0.120,-0.325,0.235); tgt=Vector((0.010,-0.040,0.020)); cam.lens=76
    area((-0.60,0.25,0.60),(0,0,0.03),0.25,6.5,(1,0.72,0.42)); cool=area((0.6,0.8,0.7),(0,0,0),0.5,3.0,(0.42,0.60,1.0)); cool=cool or bpy.context.scene.objects[-1]
    if scene=='kitchen3': [setattr(o,'visible_glossy',False) for o in bpy.data.objects if o.type=='LIGHT' and (o.location-Vector((0.6,0.8,0.7))).length<1e-3]      # no blue mirror on the broth
    area((0.25,-0.75,0.8),(0,-0.1,0),0.5,1.6,(1,0.86,0.68),0.3)
else:
    co.location=(0.018,-0.19,0.255); tgt=Vector((0,0.0,0.01)); cam.lens=62
    for o in keep: o.parent=None; o.location+=Vector((0.10-0.1535,0.17-(0.19 if 'saucer' in o.name else -0.05),0.004 if 'cup' in o.name else 0.001))
    area((-0.75,0.10,0.35),(0,0,0),0.2,4.5,(1,0.66,0.36)); area((0.8,0.15,0.5),(0,0,0),0.5,1.8,(0.35,0.55,1.0))
co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler(); cam.shift_y=0.10 if scene=='close' else -0.05 if scene=='sofa' else -0.12 if DESK else 0
bpy.context.view_layer.update(); cam.dof.use_dof=True; cam.dof.focus_distance=(co.location-root.matrix_world.translation).length; cam.dof.aperture_fstop=9 if KIT else 11 if scene=='close' else 5.6
if scene=='kitchen3': cam.dof.focus_distance=(co.location-Vector((0.015,-0.165,0.04))).length; cam.dof.aperture_fstop=8
Wd=bpy.data.worlds.new('w'); S.world=Wd; Wd.use_nodes=True; nt=Wd.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(A+'cabin.hdr'); bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=0.07
mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('ROT','0'))))
r=S.render; r.engine='CYCLES'; r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=pct; c=S.cycles; c.samples=spp; c.use_denoising=True; c.device='CPU'; c.max_bounces=6; r.threads_mode='AUTO'; S.view_settings.view_transform='Standard'; r.use_persistent_data=True
def go(p,fmt='OPEN_EXR'):
    r.image_settings.file_format=fmt; r.image_settings.color_mode='RGB'
    if fmt=='OPEN_EXR': r.image_settings.color_depth='16'
    r.filepath=p; bpy.ops.render.render(write_still=True)
b=root.matrix_world; px=[]
for sx,sz in ((-1,1),(1,1),(1,-1),(-1,-1)):
    v=world_to_camera_view(S,co,b@Vector((sx*SW/2*MM,(f-0.15)*MM,sz*SH/2*MM))); px.append((v.x*1080,(1-v.y)*1920))
json.dump(px,open(out+'.json','w')); print('CORNERS',px)
go(out+'_off.exr')
EM=bpy.data.materials.new('em'); EM.use_nodes=True; n=EM.node_tree; n.nodes.clear(); em=n.nodes.new('ShaderNodeEmission'); mo=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(em.outputs[0],mo.inputs[0]); em.inputs[1].default_value=1.0
scr.data.materials[0]=EM; bg.inputs[1].default_value=0
for o in bpy.data.objects:
    if o.type=='LIGHT': o.hide_render=True
go(out+'_lit.exr')
BL=bpy.data.materials.new('bl'); BL.use_nodes=True; n=BL.node_tree; n.nodes.clear(); h=n.nodes.new('ShaderNodeEmission'); h.inputs[1].default_value=0; mo=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(h.outputs[0],mo.inputs[0])
for o in bpy.data.objects:
    if o.type in ('MESH','CURVE') and o is not scr:
        for s in o.material_slots: s.material=BL
c.max_bounces=0; c.use_denoising=False; c.samples=max(64,spp); go(out+'_mask.exr')
