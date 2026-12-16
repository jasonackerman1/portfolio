# Extra pictures the website uses to bring the room to life. Run from _work after loft6.py.
import OpenEXR,numpy as np,cv2,os,sys
R='../../img/room/'
if 'depth' in sys.argv:
    z=[p.channels['ViewLayer.Depth.Z'].pixels for p in OpenEXR.File('out/depth.exr').parts if 'ViewLayer.Depth.Z' in p.channels][0]; z=np.clip(np.nan_to_num(z,posinf=30,nan=30),.35,30)
    # treat the window as one flat pane at the wall, so its thin bars stay straight
    H_,W_=z.shape; lon=((np.arange(W_)+.5)/W_-.5)*2*np.pi; lat=(.5-(np.arange(H_)+.5)/H_)*np.pi; lo,la=np.meshgrid(lon,lat); dx=np.cos(la)*np.sin(lo); dy=np.cos(la)*np.cos(lo); dz=np.sin(la); t=np.where(dx<-1e-3,-3.92/np.minimum(dx,-1e-3),99); y=dy*t; h=1.65+dz*t; pane=(dx<0)&(y>-1.62)&(y<1.92)&(h>.40)&(h<3.12)&(z>t-.32); z=np.where(pane,t,z)
    z=cv2.medianBlur(z.astype('float32'),5); i=1/z; i=cv2.dilate(i,np.ones((3,3),'uint8')); v=np.clip(i/2.0,0,1)**.5; print('nearest',z.min(),'p1',np.percentile(z,1),'median',np.median(z)); cv2.imwrite(R+'loft-depth.webp',(v*255).round().astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,101])
if 'light' in sys.argv:
    L=lambda n:cv2.resize(cv2.imread(f'out/l_{n}.png'),(2048,1024),interpolation=cv2.INTER_AREA).astype('float32')
    b=L('base')
    for n,o,s in (('notv','tv',3),('noneon','neon',1.0)):
        d=np.clip(b-L(n),0,255); d=cv2.GaussianBlur(np.concatenate([d[:,-40:],d,d[:,:40]],1),(0,0),s)[:,40:-40]; d=np.clip(d-1.2,0,255); print(o,'mean',d.mean(),'max',d.max()); cv2.imwrite(R+f'loft-glow-{o}.webp',d.round().astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,88])
