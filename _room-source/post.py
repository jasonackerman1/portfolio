import cv2,numpy as np
a=cv2.imread('out/final.png').astype('float32')/255; H,W=a.shape[:2]
s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA); l=s.max(2,keepdims=True); sat=(s.max(2)-s.min(2))[...,None]
b=s*np.clip((l-.82)/.18,0,1); p=400; b=np.concatenate([b[:,-p:],b,b[:,:p]],1)
# keep colored light colored: push the glow toward its hue
m=b.mean(2,keepdims=True); b=np.clip(m+(b-m)*2.6,0,None)
g=sum(w*cv2.GaussianBlur(b,(0,0),r) for r,w in ((4,.22),(14,.24),(44,.26)))[:,p:-p]
g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR); o=1-(1-a)*(1-np.clip(g,0,.9))
o+=np.random.normal(0,.006,(H,W,1)).astype('float32')  # faint film grain hides banding
o=(np.clip(o,0,1)*255).astype('uint8'); R='../img/room/'
cv2.imwrite(R+'studio-8k.webp',o,[cv2.IMWRITE_WEBP_QUALITY,80]); cv2.imwrite(R+'studio-4k.webp',cv2.resize(o,(4096,2048),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82])
