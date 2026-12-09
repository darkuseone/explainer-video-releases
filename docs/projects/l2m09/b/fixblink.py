# l2m09 v2: the HeyGen CTA clip blinks on frames 3-6 and looks down on 7-8, exactly when the avatar lands after the drop-in.
# Paste the open eyes of frame 1 (looking into the lens) into frames 2-8 (sub-pixel aligned by phase correlation, feathered mask).
import numpy as np
from PIL import Image, ImageFilter
D="shots/av9/"; SRC=1; FIX=(2,3,4,5,6,7,8)
X0,Y0,X1,Y1=380,545,700,665          # eye band (both eyes + brows' lower edge)
def arr(i): return np.asarray(Image.open(f'{D}f{i:04d}.jpg').convert('RGB')).astype(np.float32)
def shift_of(a,b):
    ga=a[Y0-40:Y1+60,X0-40:X1+40].mean(2); gb=b[Y0-40:Y1+60,X0-40:X1+40].mean(2)
    ga=ga-ga.mean(); gb=gb-gb.mean(); F=np.fft.fft2(ga)*np.conj(np.fft.fft2(gb)); r=np.fft.ifft2(F/(np.abs(F)+1e-6)).real
    dy,dx=np.unravel_index(r.argmax(),r.shape); h,w=r.shape
    return (dy if dy<h/2 else dy-h),(dx if dx<w/2 else dx-w)
src=arr(SRC)
m=Image.new('L',(1080,1920),0); m.paste(255,(X0+30,Y0+20,X1-30,Y1-20)); m=m.filter(ImageFilter.GaussianBlur(18))
for i in FIX:
    dst=arr(i); dy,dx=shift_of(dst,src)       # how far frame i moved relative to frame 2
    sh=np.roll(np.roll(src,dy,0),dx,1)
    mm=np.asarray(m.transform(m.size,Image.AFFINE,(1,0,-dx,0,1,-dy))).astype(np.float32)[...,None]/255
    out=dst*(1-mm)+sh*mm
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'{D}f{i:04d}.jpg',quality=95)
    print(i,'shift',dy,dx)
