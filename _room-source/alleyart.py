# Real tags lifted from openly licensed photos (CC BY 2.0: david_shankbone, stuart mcalpine). Run from _work: python ../alleyart.py
from PIL import Image,ImageDraw
import numpy as np,cv2,os
os.makedirs('art/alley',exist_ok=True); rng=np.random.default_rng(4)
def up(n,k=3): a=cv2.imread(f'graf/g{n}.jpg'); return cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype('float32')
def save(n,rgb,al): Image.fromarray(np.dstack([np.broadcast_to(np.array(rgb,'uint8'),al.shape+(3,)),(np.clip(al,0,1)*255).astype('uint8')])).save(f'art/alley/{n}.png')
def worn(al,s=18,k=.55):
    h,w=al.shape; g=cv2.resize(rng.random((h//s+2,w//s+2)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(rng.random((h//4+2,w//4+2)).astype('float32'),(w,h))*.4; return al*np.clip((g-k*.55)*7,0,1)
r=up(122); red=r[...,2]-(r[...,0]+r[...,1])/2; m=np.clip((red-42)/55,0,1); H,W=m.shape; print(W,H)
save('reds',(150,16,22),worn(m,k=.35)); save('blacks',(10,10,12),worn(m[:,::1],k=.30)); save('whites',(222,220,212),worn(m,k=.45))
def one(n,x0,y0,x1,y1,rgb,k=.3,fe=.10):
    q=m[int(y0*H):int(y1*H),int(x0*W):int(x1*W)].copy(); h,w_=q.shape; e=lambda L: np.clip(np.minimum(np.arange(L),np.arange(L)[::-1])/(L*fe),0,1); save(n,rgb,worn(q,k=k)*e(w_)[None]*e(h)[:,None])
one('nsp',.27,.64,.58,.98,(8,8,10)); one('easy',.555,.64,.86,1.0,(214,212,202),.5); one('chino',.16,.04,.69,.41,(128,16,20),.45); one('peas',.17,.34,.63,.66,(8,8,10),.35); one('phi',.0,.54,.29,.83,(206,204,196),.5)
w=up(120); g=w.min(-1); sat=w.max(-1)-g; wh=np.clip((g-118)/60,0,1)*np.clip((90-sat)/40,0,1)
def crop(a,x0,y0,x1,y1): return a[y0*3:y1*3,x0*3:x1*3]
save('tag1',(226,226,222),crop(wh,84,212,200,286)); save('tag2',(226,226,222),crop(wh,214,232,312,330))
# the throw-up: white fill plus its black outline
c=crop(wh,322,190,876,470); fill=cv2.morphologyEx((c>.25).astype('uint8'),cv2.MORPH_CLOSE,np.ones((25,25),'uint8')); n,l,st,_=cv2.connectedComponentsWithStats(fill); keep=np.isin(l,[i for i in range(1,n) if st[i,4]>9000]).astype('uint8'); body=cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((61,61),'uint8')); body=cv2.morphologyEx(body,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(95,95))); shape=cv2.GaussianBlur(cv2.dilate(body,np.ones((17,17),'uint8')).astype('float32'),(0,0),3)
img=crop(w,322,190,876,470)[...,::-1]; dark=np.clip((95-img.mean(-1))/45,0,1); col=img*np.clip(1-dark[...,None]*.8,0,1); al=np.clip(shape*np.maximum(np.clip(c*1.3,0,1),dark),0,1); Image.fromarray(np.dstack([np.clip(col,0,255),al*255]).astype('uint8')).save('art/alley/throw.png')
B=Image.open('art/door/buzzer.png').convert('RGB'); d=ImageDraw.Draw(B)
for i in range(4): y=400+i*140; d.rounded_rectangle((50,y,420,y+96),8,fill=(150,142,118) if i!=2 else (40,38,34))
a=np.asarray(B).astype('float32'); h_,w_=a.shape[:2]; n_=cv2.resize(rng.random((40,24)).astype('float32'),(w_,h_),interpolation=cv2.INTER_CUBIC); a=a*(.45+.55*n_)[...,None]; r_=np.clip((cv2.resize(rng.random((60,36)).astype('float32'),(w_,h_),interpolation=cv2.INTER_CUBIC)-.62)*4,0,1)[...,None]; a=a*(1-r_*.8)+np.array((92,44,18))*r_*.8; Image.fromarray(a.astype('uint8')).save('art/alley/buzzer.png')
C=Image.new('RGB',(1500,900),(90,60,50))
for i,n in enumerate(('reds','tag1','tag2','throw')): q=Image.open(f'art/alley/{n}.png'); q.thumbnail((700,430)); C.paste(q,(i%2*750,i//2*450),q)
C.save('t/g/al.jpg')
