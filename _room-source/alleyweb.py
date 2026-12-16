# Turns the alley renders into the web pictures. Run from _work: python ../alleyweb.py
from PIL import Image
import numpy as np,json,os
R='../../img/alley/'; os.makedirs(R,exist_ok=True); box=None
for t in ('night','morning','day','sunset'):
    shut=Image.open(f'out/a_{t}.png').convert('RGB'); op=Image.open(f'out/a_{t}_open.png').convert('RGBA'); a=np.asarray(op)[...,3]; W,H=op.size
    if box is None:
        ys,xs=np.where(a<128); box=(int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1); print('doorway',[round(v,5) for v in (box[0]/W,box[1]/H,box[2]/W,box[3]/H)],W,H)
    shut.save(R+f'{t}.webp',quality=82,method=6); op.save(R+f'{t}-open.webp',quality=80,alpha_quality=90,method=6)
    d=shut.crop(box).convert('RGBA'); m=255-np.asarray(op.crop(box))[...,3]; d.putalpha(Image.fromarray(m)); d.save(R+f'{t}-door.webp',quality=86,method=6)
    f=f'out/a_{t}_off.png'
    if os.path.exists(f): Image.open(f).convert('RGB').resize((W//2,H//2),Image.LANCZOS).save(R+f'{t}-off.webp',quality=74,method=6)
