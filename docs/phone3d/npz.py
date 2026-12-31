import bpy,sys,numpy as np
for p in sys.argv[1:]:
    d={}
    for k in ('off','lit','mask'):
        i=bpy.data.images.load(__import__('os').path.abspath(p+f'_{k}.exr')); w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); a=a.reshape(h,w,4)[::-1,:,:3][...,::-1]
        d[k]=(a if k!='mask' else a[...,:1]).astype(np.float16)
    np.savez_compressed(p+'.npz',**d); print(p,{k:float(v.max()) for k,v in d.items()})
