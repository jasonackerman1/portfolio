# The back wall: "Greetings from Queens" by Rob Anderson (Fresh Meadows, Queens), from Jason's photo of it.
# Run from _work: python ../mural8.py  (writes art/wall8.png, 7.8 x 3.4 m)
from PIL import Image,ImageOps
import numpy as np,cv2
K=480; W,H=int(7.8*K),int(3.4*K); rng=np.random.default_rng(8)
p=np.asarray(ImageOps.exif_transpose(Image.open('../../_reference/graffiti/widzy8nzxvx31.jpg')).convert('RGB'))
src=np.float32([[500+2*x,650+2*y] for x,y in ((49,65),(1468,57),(1470,763),(48,757))]); mh=3.10; mw=mh*2.035; w,h=int(mw*K),int(mh*K)
m=cv2.warpPerspective(p,cv2.getPerspectiveTransform(src,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC).astype('float32')
def noise(sc):
    o=np.zeros((H,W),'float32');a=1
    for k in range(5): s=max(2,int(sc/2**k)); o+=a*cv2.resize(rng.random((H//s+2,W//s+2)).astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC); a*=.55
    o-=o.min(); return o/o.max()
g=m.mean(-1,keepdims=True); m=g+(m-g)*.84; m=255*(m/255)**1.25*np.interp(np.arange(h)/h,[0,.45,1],[.56,.52,.27])[:,None,None]          # sits in a dim room
B=np.zeros((H,W,3),'float32')+np.array((15,15,17),'float32'); x0,y0=int(.06*K),H-h-int(.13*K)
B[y0:y0+h,x0:x0+w]=m; B*=(.90+.17*noise(170))[...,None]; B+=rng.normal(0,2,(H,W,1))
Image.fromarray(np.clip(B,0,255).astype('uint8')).save('art/wall8.png'); print('mural ends at x =',3.9-.06-mw)
