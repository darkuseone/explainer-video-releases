"""strips of board.py -> one linear BGR float16 plate. python3 exr.py <prefix> <pass> <n> <out.npy> [preview.jpg]"""
import bpy,numpy as np,os,sys
def load(p): i=bpy.data.images.load(os.path.abspath(p)); w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); return a.reshape(h,w,4)[::-1,:,:3][...,::-1].astype(np.float16)
if __name__=='__main__':
    pf,ps,n,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; a=np.concatenate([load(f'{pf}_{ps}{k}.exr') for k in range(n)]); print(a.shape,a.max(),a.mean()); np.save(out,a)
    if len(sys.argv)>5:
        import cv2; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../phone3d'); from comp import enc
        k=max(1,a.shape[1]//1000); cv2.imwrite(sys.argv[5],enc(a[::k,::k].astype(np.float32)))
