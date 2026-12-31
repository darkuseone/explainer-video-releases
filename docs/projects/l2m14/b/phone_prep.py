# l2m14: Markus's red-phone clips (IMG_0011 / IMG_0012) -> stabilized 1080x700 inserts (copy of l2m10 phone_prep.py; usage: phone_prep.py <src.mov> <shot name>)
# The red case is tracked per frame (HSV mask + hole fill = phone silhouette), the crop follows its smoothed centre/width so the
# phone fills the width; everything outside the phone (table) is replaced by a dark, warm, heavy blur of the same frame.
import sys, glob, os, subprocess, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
SRC=sys.argv[1]; NM=sys.argv[2]; B=os.path.dirname(os.path.abspath(__file__))+'/'; OUT=B+'shots/'+NM+'/'; TMP=B+'shots/'+NM+'_raw/'
os.makedirs(OUT,exist_ok=True); os.makedirs(TMP,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-vf','fps=25','-q:v','2',TMP+'f%04d.jpg'],check=True)
fs=sorted(glob.glob(TMP+'f*.jpg'))
OW,OH,PW=1080,700,1060          # output size, phone width inside it
masks=[]; box=[]
for f in fs:
    a=np.asarray(Image.open(f).convert('HSV')).astype(int); h,s,v=a[...,0],a[...,1],a[...,2]
    m=((h<12)|(h>240))&(s>110)&(v>60)
    m=ndimage.binary_closing(m,iterations=4); m=ndimage.binary_fill_holes(m)
    lab,n=ndimage.label(m); m=lab==(np.argmax(ndimage.sum(m,lab,range(1,n+1)))+1)
    ys,xs=np.nonzero(m); masks.append(m); box.append((xs.min(),ys.min(),xs.max(),ys.max()))
box=np.array(box,np.float32)
k=np.ones(11)/11
def sm(x): return np.convolve(np.pad(x,5,mode='edge'),k,'valid')
cx=sm((box[:,0]+box[:,2])/2); cy=sm((box[:,1]+box[:,3])/2); pw=sm(box[:,2]-box[:,0])
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); sc=PW/pw[i]
    W2,H2=int(im.width*sc),int(im.height*sc); im=im.resize((W2,H2),Image.LANCZOS)
    M=Image.fromarray((masks[i]*255).astype(np.uint8)).resize((W2,H2),Image.BILINEAR)
    x0=int(cx[i]*sc-OW/2); y0=int(cy[i]*sc-OH/2)
    def crop(L,fill):
        c=Image.new(L.mode,(OW,OH),fill); c.paste(L,(-x0,-y0)); return c
    fg=crop(im,(0,0,0)); M=crop(M,0).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2.5))
    bg=fg.resize((OW//8,OH//8),Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((OW,OH),Image.BICUBIC)
    a=np.asarray(bg).astype(np.float32)*0.42+np.array([16,10,4]); bg=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    bg.paste(fg,(0,0),M); bg.save(OUT+f'f{i+1:04d}.jpg',quality=93)
print('phone frames',len(fs))
