# packs the passes of board.py: python3 npz.py <name> ...
import bpy,sys,os,numpy as np
for p in sys.argv[1:]:
    d={}
    for k in ('off','day','lit','mask'):
        f=os.path.abspath(p+f'_{k}.exr')
        if not os.path.exists(f): continue
        i=bpy.data.images.load(f); w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); a=a.reshape(h,w,4)[::-1,:,:3]; d[k]=(a if k!='mask' else a[...,:1]).astype(np.float16)
    np.savez_compressed(p+'.npz',**d); print(p,{k:(v.shape,float(v.max())) for k,v in d.items()})
