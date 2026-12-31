import sys,time,numpy as np,cv2,onnxruntime as ort
X='/tmp/claude-0/s/174456557482/scratchpad/'; o=ort.SessionOptions(); o.intra_op_num_threads=2; o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; S=ort.InferenceSession(X+'esr/biref.onnx',o,providers=['CPUExecutionProvider']); N=S.get_inputs()[0].name; T=time.time()
def matte(b):
    a=cv2.resize(b[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255; a=((a-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32)).transpose(2,0,1)[None]; m=S.run(None,{N:a})[-1][0,0]
    if m.min()<-0.01 or m.max()>1.01: m=1/(1+np.exp(-m))
    return (cv2.resize(m,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8)
P=np.load(X+'dio/S2.npy'); what=sys.argv[1]
if what=='L':
    A=np.load(X+'dio/L2.npy'); M=[]
    for i in range(0,45,5): Q=P.copy(); Q[784:1920,0:800]=A[i]; M.append(matte(Q[720:1960,0:880])[64:1200,0:800]); print('L',i,time.time()-T,flush=True)
    np.save(X+'dio/Lm.npy',np.stack(M))
if what=='R':
    A=np.load(X+'dio/R2.npy'); M=[]
    for i in range(0,21,3): Q=P.copy(); Q[712:1720,740:1152]=A[i]; M.append(matte(Q[690:1760,680:1152])[22:1030,60:472]); print('R',i,time.time()-T,flush=True)
    np.save(X+'dio/Rm.npy',np.stack(M))
if what=='W':
    D='/home/user/explainer-video-releases/docs/projects/'
    for n,p,a,st in (('red','l2m33/b/shots/red_walk',60,4),('girl','l2m33/b/shots/girl',10,3),('dw','l2m30/b/shots/nb_field',5,3),('rider','l2m30/b/shots/rider',60,5)):
        O=[]
        for i in range(6):
            b=cv2.imread(f'{D}{p}/f{a+i*st:04d}.jpg'); m=matte(b); ys,xs=np.nonzero(m>120); O.append((b,m))
        ys,xs=np.nonzero(np.max([m for _,m in O],0)>120); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; np.savez(X+f'dio/w_{n}.npz',a=np.stack([np.dstack([b,m])[y0:y1,x0:x1] for b,m in O])); print(n,(x0,y0,x1,y1),time.time()-T,flush=True)
print('MDONE',what,flush=True)
