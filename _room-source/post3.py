# Glow plus the two web sizes. python ../post3.py sunset out/keep_sunset.png
import cv2,numpy as np,sys
t,src=sys.argv[1:3]; a=cv2.imread(src).astype('float32')/255; H,W=a.shape[:2]; assert (W,H)==(8192,4096)
s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA); l=s.max(2,keepdims=True); sat=l-s.min(2,keepdims=True); lo=.86 if t in('day','morning') else .84
k=np.clip((l-lo)/(1-lo),0,1); k=k*np.clip(.18+sat*3,0,1) if t in('day','morning') else k*np.clip(.45+sat*2,0,1)   # bright white walls should not glow
b=s*k; p=400; b=np.concatenate([b[:,-p:],b,b[:,:p]],1); m=b.mean(2,keepdims=True); b=np.clip(m+(b-m)*2.2,0,None); amp=.6 if t in('day','morning') else 1
g=sum(w*cv2.GaussianBlur(b,(0,0),r) for r,w in ((4,.18),(14,.2),(44,.22)))[:,p:-p]*amp; g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
o=1-(1-a)*(1-np.clip(g,0,.9)); o+=np.random.default_rng(1).normal(0,.005,(H,W,1)).astype('float32'); o=(np.clip(o,0,1)*255).astype('uint8'); R='../../img/room/'
cv2.imwrite(f'{R}loft-{t}-8k.webp',o,[cv2.IMWRITE_WEBP_QUALITY,80]); cv2.imwrite(f'{R}loft-{t}-4k.webp',cv2.resize(o,(4096,2048),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82])
