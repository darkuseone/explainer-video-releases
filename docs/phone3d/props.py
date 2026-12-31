"""Things that link the scenes of l2m37: the father's round glasses (round_spectacles, polyhaven CC0), drawn true size, folded open, lying on a table."""
import bpy,math
from mathutils import Vector,Euler,Matrix
def spectacles(A,loc,rz=0.0,rx=0.0,k=1.0):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A+'round_spectacles/round_spectacles.gltf'); O=[o for o in bpy.data.objects if o not in b]; bpy.context.view_layer.update()
    P=[o.matrix_world@Vector(v) for o in O if o.type=='MESH' for v in o.bound_box]; mn=[min(p[i] for p in P) for i in range(3)]; mx=[max(p[i] for p in P) for i in range(3)]; print('spectacles',[round(v,3) for v in mn],[round(v,3) for v in mx])
    for m in {q.material for o in O if o.type=='MESH' for q in o.material_slots}:
        print('mat',m.name)
        if any(k in m.name.lower() for k in ('lens','glass')) and 'frame' not in m.name.lower():      # reading glasses, not sunglasses
            t=m.node_tree; t.nodes.clear(); a,b_,x,f,u=[t.nodes.new('ShaderNode'+n) for n in ('BsdfTransparent','BsdfGlossy','MixShader','Fresnel','OutputMaterial')]; a.inputs[0].default_value=(0.93,0.95,0.94,1); b_.inputs['Roughness'].default_value=0.03; f.inputs[0].default_value=1.5; t.links.new(f.outputs[0],x.inputs[0]); t.links.new(a.outputs[0],x.inputs[1]); t.links.new(b_.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],u.inputs[0])
    e=bpy.data.objects.new('spectacles',None); bpy.context.scene.collection.objects.link(e); c=Matrix.Translation((-(mn[0]+mx[0])/2,-(mn[1]+mx[1])/2,-mn[2]))
    for o in O:
        if o.parent is None: o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=c@o.matrix_basis
    e.location=loc; e.rotation_euler=(rx,0,rz); e.scale=(k,)*3; return e,O
