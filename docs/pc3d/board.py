# A 2006 desk: beige keyboard with F1 held down by a match, a 17" CRT behind it. Cycles passes, same idea as ../phone3d/phone.py:
#  <out>_off.exr night room, tube dark   <out>_day.exr morning, tube dark   <out>_lit.exr light of a white tube only   <out>_mask.exr tube coverage   <out>.json tube corners TL,TR,BR,BL
# usage: ASSETS=<dir> python3 board.py <macro|wide|top> <none|match|coin|pick|dad> <out> <percent> <samples> [passes, default off,lit,mask] [0..1: how far the thing is pushed in]
import bpy,sys,math,json,os
from mathutils import Vector,Euler,Matrix
from bpy_extras.object_utils import world_to_camera_view
A=os.environ.get('ASSETS',os.path.abspath('assets'))+'/'; MM=0.001
scene,thing,out,pct,spp=sys.argv[1],sys.argv[2],os.path.abspath(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); PS=(sys.argv[6] if len(sys.argv)>6 else 'off,lit,mask').split(','); IN=float(sys.argv[7]) if len(sys.argv)>7 else 1.0
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection
def mat(n,c,metal=0.0,rough=0.5,bump=0.0,coat=0.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if bump: no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2600; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=0.0002; t.links.new(no.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    return m
KEY=mat('key',(0.60,0.55,0.45),0,0.42,0.25); KEY2=mat('key2',(0.36,0.335,0.285),0,0.45,0.25); CASE=mat('case',(0.50,0.455,0.37),0,0.5,0.35); WELL=mat('well',(0.10,0.09,0.075),0,0.7); INK=mat('ink',(0.02,0.02,0.022),0,0.5); RED=mat('red',(0.45,0.03,0.02),0,0.5)
WOOD=mat('stick',(0.62,0.40,0.19),0,0.75,0.6); HEAD=mat('head',(0.30,0.035,0.02),0,0.8,0.9); COINM=mat('coin',(0.62,0.50,0.30),1.0,0.32); BEZ=mat('bez',(0.47,0.43,0.35),0,0.5,0.3); GLASS=mat('tube',(0.006,0.007,0.008),0,0.07)
def obj(name,me,m): o=bpy.data.objects.new(name,me); COL.objects.link(o); me.materials.append(m); return o
def ring(w,d,r,z,k=8):
    P=[]
    for sx,sy,a0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(k+1): a=math.radians(a0+90*i/k); P.append((sx*(w/2-r)+math.cos(a)*r,sy*(d/2-r)+math.sin(a)*r,z))
    return P
def cap(w,d,h,m,x,y,z,tilt=0,name='k'):
    """keycap: tapered, soft edge, shallow dish across the key"""
    tw,td=w-5.2,d-5.6; oy=0.9; R=[(w,d,1.0,0,0),(w-0.3,d-0.3,1.0,0.8,0.05)]; V=[];F=[]
    for q in (0.35,0.7,0.93): R.append((w+(tw-w)*q,d+(td-d)*q,1.0+1.6*q,h*q,oy*q))
    for a in (25,55,80): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); R.append((tw-1.1*(1-c),td-1.1*(1-c),2.6,h*0.93+(h*0.07)*s,oy))
    for q in (0.8,0.55,0.3,0.1): R.append((tw*q,td*q,2.6*q,h,oy))
    dish=lambda px,z_: z_-(0.9*(1-min(1,(px/(tw/2))**2)) if z_>=h*0.995 else 0)
    n=36
    for (a,b,r,zz,yy) in R:
        for (px,py,pz) in ring(a,b,r,zz): V.append((px*MM,(py+yy)*MM,dish(px,pz)*MM))
    for i in range(len(R)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    F.append(tuple((len(R)-1)*n+j for j in range(n))); me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=obj(name,me,m); o.location=(x*MM,y*MM,z*MM); o.rotation_euler=(math.radians(tilt),0,0); return o
FB=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
def txt(s,sz,par,x,y,z,m=INK,tw=13):
    """a legend lying on the dish of the key"""
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=sz*MM; c.font=FB; c.extrude=0.00002; o=bpy.data.objects.new('t',c); COL.objects.link(o); c.materials.append(m); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    for q in me.vertices: q.co.z=(z-0.9*(1-min(1,((x+q.co.x/MM)/(tw/2))**2))+0.05)*MM
    q=bpy.data.objects.new('t',me); COL.objects.link(q); q.parent=par; q.location=(x*MM,y*MM,0); return q
def box(name,x0,x1,y0,y1,z0,z1,m,bev=1.5):
    v=[(x*MM,y*MM,z*MM) for z in (z0,z1) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); o=obj(name,me,m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev*MM; b.segments=4; b.limit_method='NONE'; me.polygons.foreach_set('use_smooth',[True]*6)
    return o
U=19.05; H0=9.2; ZP=14.0; PRESS=3.3*min(1,max(0,(IN-0.6)/0.4)) if thing!='none' else 0.0
KB=bpy.data.objects.new('kb',None); COL.objects.link(KB)
def k_(u,row_y,wu=1.0,l='',l2='',m=KEY,ru='',dz=0,h=H0):
    """u = left edge in units, Esc starts at 0; F1 is centred on x=0"""
    x=(u+wu/2)*U-2.5*U; o=cap(wu*U-0.9,U-0.9,h,m,x,row_y,ZP+dz,0); o.parent=KB; tw=wu*U-6.0
    if l: s=5.4 if len(l)==1 else 4.6 if l[0]=='F' else 3.3; txt(l,s,o,-tw/2+1.4,1.2 if (len(l)==1 or l2) else 0.0,h,tw=tw)
    if l2: txt(l2,3.9,o,-tw/2+1.6,-4.6,h,tw=tw)
    if ru: txt(ru,4.2,o,1.2,-4.8,h,RED,tw)
    return o
FY=33.5; k_(0,FY,1,'Esc',m=KEY2); F1=None
for i in range(12):
    o=k_(2+i+(i//4)*0.5,FY,1,f'F{i+1}',dz=-PRESS if i==0 else 0); F1=o if i==0 else F1
for u,l in ((15.25,'PrtSc'),(16.25,'ScrLk'),(17.25,'Pause')): k_(u,FY,1,l,m=KEY2)
rows=[(0,[(1,'~','`',''),]+[(1,a,b,'') for a,b in zip('!@#$%^&*()_+','1234567890-=')]+[(2,'Backspace','','')]),
 (-U,[(1.5,'Tab','','')]+[(1,a,'',b) for a,b in zip('QWERTYUIOP{}','ЙЦУКЕНГШЩЗХЪ')]+[(1.5,'|','\\','')]),
 (-2*U,[(1.75,'Caps','','')]+[(1,a,'',b) for a,b in zip('ASDFGHJKL:"','ФЫВАПРОЛДЖЭ')]+[(2.25,'Enter','','')]),
 (-3*U,[(2.25,'Shift','','')]+[(1,a,'',b) for a,b in zip('ZXCVBNM<>?','ЯЧСМИТЬБЮ.')]+[(2.75,'Shift','','')]),
 (-4*U,[(1.25,'Ctrl','',''),(1.25,'Win','',''),(1.25,'Alt','',''),(6.25,'','',''),(1.25,'Alt','',''),(1.25,'Win','',''),(1.25,'Menu','',''),(1.25,'Ctrl','','')])]
for y,r in rows:
    u=0
    for wu,l,l2,ru in r: k_(u,y,wu,l,l2,KEY2 if len(l)>1 else KEY,ru); u+=wu
for j,r in enumerate((('Ins','Home','PgUp'),('Del','End','PgDn'))): [k_(15.25+i,-j*U,1,l,m=KEY2) for i,l in enumerate(r)]
k_(16.25,-3*U,1,'↑',m=KEY2); [k_(15.25+i,-4*U,1,l,m=KEY2) for i,l in enumerate('←↓→')]
for j,r in enumerate(('N/*-','789','456','123')): [k_(18.75+i,-j*U,1,l,m=KEY2 if j==0 else KEY) for i,l in enumerate(r)]
k_(18.75,-4*U,2,'0'); k_(20.75,-4*U,1,'.')
X0,X1=-2.5*U-14,(22.75-2.5)*U+14; Y0,Y1=-4*U-U/2-20,FY+U/2+26; xa,xb=-2.5*U-1.2,(22.75-2.5)*U+1.2; ZT=ZP+3.4
P=[box('well',X0+3,X1-3,Y0+3,Y1-3,2,ZP-1.5,WELL,0),box('front',X0,X1,Y0,-4*U-U/2-1,0,ZT-1.5,CASE,3.5),box('back',X0,X1,FY+U/2+1,Y1,0,ZT+1,CASE,3.5),box('left',X0,xa,Y0,Y1,0,ZT-0.4,CASE,3.5),box('right',xb,X1,Y0,Y1,0,ZT-0.4,CASE,3.5),box('mid',xa-1,xb+1,U/2+1,FY-U/2-1,3,ZT-0.6,CASE,1.0)]
for i in range(3): led=box('led',(18.9+i*1.2-2.5)*U,(18.9+i*1.2-2.5)*U+6,FY+U/2+8,FY+U/2+10.5,ZT,ZT+1.4,WELL,0.4); led.parent=KB
for o in P: o.parent=KB
for u0,u1 in ((1,2),(6,6.5),(10.5,11),(15,15.25),(18.25,22.75)):
    b=box('fill',(u0-2.5)*U+0.6,(u1-2.5)*U-0.6,FY-U/2-1.5,FY+U/2+1.5,3,ZT-0.6,CASE,1.0); b.parent=KB
for u0,u1 in ((15,15.25),(18.25,18.75)): b=box('fill',(u0-2.5)*U+0.6,(u1-2.5)*U-0.6,-4*U-U/2-1,U/2+1.5,3,ZT-0.6,CASE,1.0); b.parent=KB
KB.rotation_euler=(math.radians(5),0,0); KB.location=(0,0,0.0095)
# ---------- what holds F1 down: it is wedged into the gap between F1 and F2 ----------
gx=U/2; up=(1-IN)*26
if thing=='match':
    b=box('stick',-1.05,1.05,-1.05,1.05,0,41,WOOD,0.22); b.parent=KB; b.location=((gx-0.3)*MM,(FY+1.5)*MM,(ZP+3.0+up)*MM); b.rotation_euler=(math.radians(-7),math.radians(-9),math.radians(24))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=1); h=bpy.context.object; h.scale=(1.75*MM,1.75*MM,2.7*MM); h.data.materials.append(HEAD); h.parent=b; h.location=(0,0,41.2*MM); h.data.polygons.foreach_set('use_smooth',[True]*len(h.data.polygons))
    tx=bpy.data.textures.new('n','CLOUDS'); tx.noise_scale=0.35; dm=h.modifiers.new('d','DISPLACE'); dm.texture=tx; dm.strength=0.16
elif thing=='pick':
    bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=1.05*MM,radius2=0.98*MM,depth=52*MM); b=bpy.context.object; b.data.materials.append(WOOD); b.parent=KB; b.location=((gx+2.8)*MM,(FY+3.5)*MM,(ZP+27+up)*MM); b.rotation_euler=(math.radians(-7),math.radians(9),0)
    bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=0.98*MM,radius2=0.12*MM,depth=9*MM); q=bpy.context.object; q.data.materials.append(WOOD); q.parent=b; q.location=(0,0,30.5*MM)
elif thing=='coin':
    bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=10.25*MM,depth=1.5*MM); b=bpy.context.object; b.data.materials.append(COINM); bv=b.modifiers.new('b','BEVEL'); bv.width=0.25*MM; bv.segments=3; b.parent=KB; b.location=((gx+0.2)*MM,(FY+0.8)*MM,(ZP+11.3+up)*MM); b.rotation_euler=(math.radians(90),0,math.radians(90-9)); b.rotation_euler=(Euler((0,math.radians(90),0)).to_matrix()@Euler((0,0,0)).to_matrix()).to_euler()
    for r in (9.2,): bpy.ops.mesh.primitive_torus_add(major_radius=r*MM,minor_radius=0.35*MM,major_segments=128,minor_segments=12); t=bpy.context.object; t.data.materials.append(COINM); t.parent=b; t.location=(0,0,-0.7*MM)
if thing=='dad':
    # somebody older was here: glasses and a cup of tea in front of the keyboard (l2m37)
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../phone3d')); from props import spectacles
    spectacles(A,(0.035,-0.165,0.0),math.radians(168)); n0=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A+'tea_set_01/tea_set_01.gltf'); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in n0 and o.type=='MESH']:
        k=o.name.split('tea_set_01_')[-1]
        if k in ('cup_small_01','saucer_circular_04'): c_=[o.matrix_world@Vector(v) for v in o.bound_box]; mx_=o.matrix_world.copy(); o.parent=None; o.matrix_world=Matrix.Translation((0.205-sum(p.x for p in c_)/8,-0.165-sum(p.y for p in c_)/8,(0.004 if k[0]=='c' else 0.0)-min(p.z for p in c_)))@mx_
        else: o.hide_render=True
# ---------- the tube ----------
MY,MZ=215,82; SW,SH=322,242
MO=bpy.data.objects.new('mon',None); COL.objects.link(MO); MO.location=(0.105,MY*MM,(MZ+SH/2)*MM); MO.rotation_euler=(math.radians(-4),0,math.radians(-3))
def rr(w,h,r,k=16): return [(p[0],p[1]) for p in ring(w,h,r,0,k)]
def frame(name,outer,inner,y0,y1,m):
    n=len(outer); V=[];F=[]
    for pts,y in ((outer,y1),(outer,y0+5),([(a*0.988,b*0.988) for a,b in outer],y0),([(a*1.055,b*1.07) for a,b in inner],y0),(inner,y0+9)): V+=[(x*MM,y*MM,z*MM) for x,z in pts]
    for i in range(4): F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); o=obj(name,me,m); o.parent=MO; me.polygons.foreach_set('use_smooth',[True]*len(F)); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(50); return o
OUT=[(x,z-6) for x,z in rr(396,338,22)]; frame('bezel',OUT,rr(SW,SH,13),-22,60,BEZ)
bk=box('back',-185,185,50,330,-170,150,BEZ,30); bk.parent=MO; ft=box('foot',-120,120,20,230,-(MZ+SH/2),-(MZ+SH/2)+16,BEZ,7); ft.parent=MO; nk=box('neck',-70,70,60,190,-(MZ+SH/2)+10,-150,BEZ,5); nk.parent=MO
bt=box('btn',150,166,-25,-20,-160,-149,KEY2,1.5); bt.parent=MO
G=24; V=[];F=[]
for j in range(G+1):
    for i in range(G+1): x=(i/G-0.5)*(SW+6); z=(j/G-0.5)*(SH+6); V.append((x*MM,(-14+7*((x/(SW/2))**2+(z/(SH/2))**2)/2)*MM,z*MM))
for j in range(G):
    for i in range(G): a=j*(G+1)+i; F.append((a,a+1,a+G+2,a+G+1))
me=bpy.data.meshes.new('scr'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); scr=obj('scr',me,GLASS); scr.parent=MO
# ---------- desk, room ----------
def gltf(n): b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A+f'{n}/{n}.gltf'); return [o for o in bpy.data.objects if o not in b]
tb=gltf('wooden_table_02'); bpy.context.view_layer.update(); mz=max((o.matrix_world@Vector(v)).z for o in tb if o.type=='MESH' for v in o.bound_box)
for o in tb:
    if o.parent is None: o.location.z-=mz; o.location.y+=0.08
def area(loc,target,size,e,c,sy=None):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size; o=bpy.data.objects.new('l',l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; cam.sensor_width=36; cam.sensor_fit='HORIZONTAL'; cam.dof.use_dof=True
f1=Vector((0,FY*MM,0.034))
if scene=='macro': co.location=(-0.040,-0.085,0.078); tgt=Vector((0.012,0.045,0.057)); cam.lens=44; foc=Vector((0.006,FY*MM,0.036)); fs=9; cam.shift_y=0.0
elif scene=='top': co.location=(0.030,-0.052,0.150); tgt=Vector((0.008,0.034,0.026)); cam.lens=62; foc=f1; fs=8
elif thing=='dad': co.location=(0.030,-0.520,0.300); tgt=Vector((0.098,0.110,0.118)); cam.lens=38; foc=Vector((0.10,0.12,0.15)); fs=8
else: co.location=(0.000,-0.430,0.345); tgt=Vector((0.112,0.110,0.105)); cam.lens=36; foc=Vector((0.06,0.16,0.12)); fs=5.6
co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler(); cam.dof.focus_distance=(foc-co.location).length; cam.dof.aperture_fstop=fs; cam.clip_start=0.005
Wd=bpy.data.worlds.new('w'); S.world=Wd; Wd.use_nodes=True; nt=Wd.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(A+'cabin.hdr'); bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('ROT','0'))))
r=S.render; r.engine='CYCLES'; r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=pct; c=S.cycles; c.samples=spp; c.use_denoising=True; c.device='CPU'; c.max_bounces=5; S.view_settings.view_transform='Standard'
def go(p): r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='16'; r.filepath=p; bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update(); px=[]
for sx,sz in ((-1,1),(1,1),(1,-1),(-1,-1)): v=world_to_camera_view(S,co,MO.matrix_world@Vector((sx*SW/2*MM,-0.008,sz*SH/2*MM))); px.append((v.x*1080,(1-v.y)*1920))
v=world_to_camera_view(S,co,KB.matrix_world@Vector((0,FY*MM,(ZP+H0)*MM))); json.dump({'tube':px,'f1':(v.x*1080,(1-v.y)*1920)},open(out+'.json','w')); print('CORNERS',px)
if 'off' in PS: bg.inputs[1].default_value=0.03; L=[area((-0.55,-0.10,0.50),(0,0,0.02),0.16,2.4,(1,0.55,0.24)),area((0.7,-0.5,0.8),(0.05,0,0),0.5,0.5,(0.35,0.5,1.0))]; go(out+'_off.exr'); [bpy.data.objects.remove(o) for o in L]
if 'day' in PS: bg.inputs[1].default_value=0.30; L=[area((-0.95,0.25,0.75),(0.03,0.05,0.03),0.45,26,(1,0.80,0.58)),area((0.3,-0.9,0.9),(0,0,0),0.8,5,(0.75,0.86,1.0))]; go(out+'_day.exr'); [bpy.data.objects.remove(o) for o in L]
bg.inputs[1].default_value=0
def em(col): m=bpy.data.materials.new('em'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); q=n.nodes.new('ShaderNodeEmission'); u=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(q.outputs[0],u.inputs[0]); q.inputs[1].default_value=col; return m
scr.data.materials[0]=em(1.0)
if 'lit' in PS: go(out+'_lit.exr')
if 'mask' in PS:
    BL=em(0.0)
    for o in bpy.data.objects:
        if o.type in ('MESH','CURVE','FONT') and o is not scr:
            for s in o.material_slots: s.material=BL
    c.max_bounces=0; c.use_denoising=False; c.samples=max(64,spp); go(out+'_mask.exr')
