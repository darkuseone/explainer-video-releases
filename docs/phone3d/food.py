# A plate of hot borscht for the kitchen scenes: lathed faience bowl, broth with bits, sour cream, steel spoon. Metres.
import bpy,math,random
from mathutils import Euler,Matrix,Vector
def pr(n,c,rough=0.3,metal=0.0,coat=0.0,sss=0.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(0.004,0.0015,0.001)
    return m
def mesh(COL,n,V,F,m,smooth=True,mat=Matrix()):
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(n,me); COL.objects.link(o); o.matrix_world=mat; return o
def lathe(COL,n,prof,m,mat,k=96):
    V=[(r*math.cos(2*math.pi*i/k),r*math.sin(2*math.pi*i/k),z) for r,z in prof for i in range(k)]; F=[(a*k+i,a*k+(i+1)%k,(a+1)*k+(i+1)%k,(a+1)*k+i) for a in range(len(prof)-1) for i in range(k)]
    o=mesh(COL,n,V,F,m,mat=mat); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; return o
def soup(COL,at,R=0.088,K=0.86,seed=5):
    rnd=random.Random(seed); T=Matrix.Translation(at)@Matrix.Scale(K,4); W=pr('faience',(0.80,0.78,0.73),0.12,coat=0.6)
    lathe(COL,'bowl',[(0.0,0.004),(0.036,0.004),(0.040,0.0),(0.044,0.0),(0.045,0.005),(0.066,0.018),(0.081,0.036),(R-0.001,0.052),(R,0.054),(R-0.002,0.0548),(0.0835,0.052),(0.077,0.036),(0.062,0.020),(0.040,0.0095),(0.0,0.008)],W,T)
    lathe(COL,'rim',[(R-0.0002,0.0525),(R+0.0004,0.0542),(R-0.0022,0.0553)],pr('blue',(0.02,0.05,0.22),0.15,coat=0.5),T)
    z0=0.0415; k=140; V=[(0,0,z0)]; F=[]; rr=0.0800                                     # broth, a hair wavy
    for a in range(1,41):
        for i in range(k): q=2*math.pi*i/k; r=rr*a/40; V.append((r*math.cos(q),r*math.sin(q),z0+0.00016*(math.sin(r*math.cos(q)*173+1.1)*math.sin(r*math.sin(q)*141+0.4)+math.sin(r*math.cos(q+0.8)*97+2.0))+(0.0008 if a==40 else 0)))
    F=[(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+(a-1)*k+i,1+a*k+i,1+a*k+(i+1)%k,1+(a-1)*k+(i+1)%k) for a in range(1,40) for i in range(k)]
    B=pr('broth',(0.36,0.018,0.010),0.09,coat=0.7,sss=0.25); nt=B.node_tree; b=nt.nodes['Principled BSDF']; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=95; no.inputs['Detail'].default_value=6
    cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=0.38; cr.color_ramp.elements[0].color=(0.10,0.003,0.006,1); cr.color_ramp.elements[1].position=0.66; cr.color_ramp.elements[1].color=(0.40,0.026,0.010,1); tc=nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs['Fac'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],b.inputs['Base Color']); mesh(COL,'broth',V,F,B,mat=T)
    bits=[(pr('beet',(0.20,0.004,0.018),0.25,coat=0.5),(0.011,0.0017,0.0017),95),(pr('cabbage',(0.50,0.12,0.075),0.3,coat=0.4,sss=0.3),(0.014,0.0032,0.0010),60),(pr('carrot',(0.75,0.16,0.012),0.3,coat=0.4),(0.008,0.0017,0.0016),45),(pr('potato',(0.62,0.20,0.075),0.35,sss=0.3),(0.0065,0.0058,0.0050),8),(pr('dill',(0.035,0.16,0.012),0.5),(0.0036,0.0005,0.0004),190)]
    for m,(sx,sy,sz),n in bits:
        for i in range(n):
            q=rnd.uniform(0,2*math.pi); r=math.sqrt(rnd.random())*0.073; bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.data.materials.append(m); f=rnd.uniform(0.7,1.25); o.scale=(sx*f,sy,sz)
            o.location=Vector(at)+K*Vector((r*math.cos(q),r*math.sin(q),z0+(0.0008 if 'dill' in m.name else rnd.uniform(-0.0012,0.0001)-sz*0.28))); o.rotation_euler=(rnd.uniform(-.12,.12),rnd.uniform(-.12,.12),rnd.uniform(0,6.28)); bv=o.modifiers.new('b','BEVEL'); bv.width=min(sy,sz)*0.35; bv.segments=2
    V=[];F=[];n1,n2=36,18                                                                  # spoonful of sour cream
    for a in range(n2+1):
        for i in range(n1):
            q=2*math.pi*i/n1; p=math.pi*a/n2; k_=1+0.16*math.sin(3*q+1)+0.09*math.sin(5*q+2*p); V.append((0.0175*k_*math.sin(p)*math.cos(q),0.0150*k_*math.sin(p)*math.sin(q),0.0058*math.cos(p)*(1+0.10*math.sin(2*q+p))))
    F=[(a*n1+i,a*n1+(i+1)%n1,(a+1)*n1+(i+1)%n1,(a+1)*n1+i) for a in range(n2) for i in range(n1)]; o=mesh(COL,'cream',V,F,pr('cream',(0.90,0.84,0.76),0.30,coat=0.2,sss=0.4),mat=T@Matrix.Translation((-0.022,0.012,z0+0.0012))); s=o.modifiers.new('s','SUBSURF'); s.render_levels=2
    ST=pr('steel',(0.62,0.60,0.57),0.16,1.0); V=[];F=[];nu,nv=72,10; L=0.200                  # table spoon
    for a in range(nu+1):
        u=a/nu
        if u<0.33: w=0.0205*math.sqrt(max(0.0,1-((u-0.165)/0.165)**2))**0.9; d=0.0085*(w/0.0205)
        else: w=0.0; d=0
        w=max(w,(0.0032+0.0062*max(0,(u-0.45)/0.55)**1.3)*min(1,max(0,(u-0.0)/0.02)) if u>0.28 else 0.0004)
        if u>0.985: w*=math.sqrt(max(0.02,1-((u-0.985)/0.015)**2))
        z=0.016*math.sin(max(0,(u-0.30)/0.70)*math.pi*0.62)
        for j in range(nv+1): v=j/nv*2-1; V.append((u*L,v*w,z-d*(1-v*v)))
    F=[(a*(nv+1)+j,(a+1)*(nv+1)+j,(a+1)*(nv+1)+j+1,a*(nv+1)+j+1) for a in range(nu) for j in range(nv)]
    M=T@Matrix.Translation((-0.026,-0.030,0.0408))@Euler((math.radians(5),-math.radians(8),math.radians(-28))).to_matrix().to_4x4()@Matrix.Translation((0,0,0.004))
    o=mesh(COL,'spoon',V,F,ST,mat=M); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=0.0012; s=o.modifiers.new('s','SUBSURF'); s.render_levels=2
