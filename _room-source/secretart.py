# Pictures for the hidden extras. Run from _work after the room renders: python ../secretart.py
# room-sky / room-wall: what the window and the graffiti wall look like from where you stand (white = visible).
# loft-sign-<time>: the corner with the DeadMaus neon switched off.
import sys,re,numpy as np,cv2
from PIL import Image
R='../../img/room/'
for n,k in (('sky',1),('wall',.5)):
    m=Image.open(f'out/k_{n}.png').convert('L'); m=m.resize((int(m.width*k),int(m.height*k)),Image.LANCZOS); m.save(R+f'mask-{n}.webp',quality=80,method=6); print(n,m.size)
src=open('../post3.py').read()
for t in (sys.argv[1:] or ['night','sunset','day','morning']):
    full=Image.open(f'out/t_{t}.png').convert('RGB'); off=Image.open(f'out/k_off_{t}.png').convert('RGB'); full.paste(off,(2949,1516)); full.save('out/off_tmp.png')
    g={'__name__':'x'}; sys.argv=['post3.py','SIGNTMP','out/off_tmp.png']; exec(src,g)
    im=Image.open(R+'loft-SIGNTMP-8k.webp').convert('RGB'); im.crop((2949,1516,2949+491,1516+360)).save(R+f'loft-sign-{t}.webp',quality=88,method=6)
import os
for s in ('8k','4k'): os.remove(R+f'loft-SIGNTMP-{s}.webp')
