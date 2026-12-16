# Flat close-ups cut out of the finished 360° picture.
import cv2,numpy as np
a=cv2.imread('../../img/room/loft-sunset-8k.webp'); H,W=a.shape[:2]
def shot(out,yaw,pitch,fov,w=1400,h=1000):
    f=w/2/np.tan(np.radians(fov)/2); x,y=np.meshgrid(np.arange(w)-w/2,np.arange(h)-h/2); d=np.stack([x,-y,np.full_like(x,f)],-1).astype('float64'); d/=np.linalg.norm(d,axis=-1,keepdims=True); p=np.radians(pitch); Y=d[...,1]*np.cos(p)+d[...,2]*np.sin(p); Z=-d[...,1]*np.sin(p)+d[...,2]*np.cos(p)
    lon=np.arctan2(d[...,0],Z)+np.radians(yaw); lat=np.arcsin(np.clip(Y,-1,1)); u=((lon/(2*np.pi)+.5)%1)*W; v=(.5-lat/np.pi)*H
    cv2.imwrite(f'../../img/work/me-{out}.webp',cv2.remap(a,u.astype('float32'),v.astype('float32'),cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_WRAP),[cv2.IMWRITE_WEBP_QUALITY,86])
shot('games',-34,4,28); shot('jordans',122,1,33); shot('queens',213,4,42)
