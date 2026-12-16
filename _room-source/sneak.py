import os,glob,numpy as np,cv2
from PIL import Image; from rembg import remove,new_session
R=os.path.expanduser('~/Documents/portfolio/_reference/sneakers/'); s=new_session('isnet-general-use')
for p in glob.glob('cut/sneak_*.png'): os.remove(p)
for i,p in enumerate(sorted(glob.glob(R+'*.png'))):
    im=Image.open(p).convert('RGB'); o=remove(im,session=s,post_process_mask=True); a=np.asarray(o.split()[3]); n,l,st,_=cv2.connectedComponentsWithStats((a>60).astype('uint8')); k=1+np.argmax(st[1:,4]); a=np.where(cv2.dilate((l==k).astype('uint8'),np.ones((5,5),'uint8'))>0,a,0).astype('uint8'); o=im.convert('RGBA'); o.putalpha(Image.fromarray(a)); b=Image.fromarray((a>30).astype('uint8')*255).getbbox(); o=o.crop(b); o.thumbnail((760,760),Image.LANCZOS); o.save(f'cut/sneak_{i:02d}.png')
S=Image.new('RGB',(7*260,2*230),'#3d5c3d')
for i,p in enumerate(sorted(glob.glob('cut/sneak_*.png'))): im=Image.open(p); im.thumbnail((250,222)); S.paste(im,(i%7*260,i//7*230),im)
S.save('ref/snk.jpg')
