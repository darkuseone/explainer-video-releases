import cv2,numpy as np
X='/tmp/claude-0/s/174456557482/scratchpad/'
HP=np.array([(186,224),(166,206),(158,190),(167,173),(172,160),(170,150),(167,130),(167,110),(171,98),(180,93),(179,80),(184,65),(192,59),(205,58),(218,54),(230,42),(245,35),(258,33),(272,37),(283,45),(295,54),(307,57),(312,52),(318,54),(327,68),(335,95),(339,118),(338,135),(333,141),(336,150),(342,165),(341,178),(345,196),(330,230)],np.float32)
def warps(A):
    g=lambda a:cv2.cvtColor(a[:300],cv2.COLOR_BGR2GRAY); r=g(A[0]); mk=np.zeros_like(r); mk[60:225,190:330]=1; W=np.eye(2,3,dtype=np.float32); o=[]
    for a in A:
        try: _,W=cv2.findTransformECC(r,g(a),W.copy(),cv2.MOTION_AFFINE,(3,80,1e-5),mk,5)
        except cv2.error as e: print('ecc',e)
        o.append(W.copy())
    return o
if __name__=='__main__':
    A=np.load(X+'dio/L2.npy'); W=warps(A); o=[]
    for i in (0,8,14,18,22,26,30,34):
        c=np.clip(A[i][:300,80:400].astype(float)*1.8,0,255).astype(np.uint8).copy(); p=HP@W[i][:,:2].T+W[i][:,2]; cv2.polylines(c,[np.round((p-[80,0])*8).astype(np.int32)],True,(0,255,255),1,cv2.LINE_AA,3); o.append(cv2.resize(c,None,fx=1.5,fy=1.5))
    cv2.imwrite(X+'c.jpg',np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)],0))
