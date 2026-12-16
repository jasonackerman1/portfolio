# The QUEENS mural: 7.8 x 3.4 m. python ../queens.py  (writes art/queens2.png)
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np,random,math,cv2
random.seed(718); rng=np.random.default_rng(718); K=640; W,H=int(7.8*K),int(3.4*K)
F=lambda n,s:ImageFont.truetype(f'fonts/{n}.ttf',s)
INK=(17,18,21); CREAM=(232,222,200); RUST=(196,74,34); TEAL=(38,122,124); LIME=(150,214,36); GOLD=(226,164,44); PINK=(214,62,104)
def noise(sc,seed=0):
    r=np.random.default_rng(seed); o=np.zeros((H,W),'float32'); a=1
    for k in range(5): s=max(2,int(sc/2**k)); o+=a*cv2.resize(r.random((H//s+2,W//s+2)).astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC); a*=.55
    o-=o.min(); return o/o.max()
P=np.zeros((H,W,3),'float32')+np.array((30,31,35),'float32'); n=noise(500,1); P+=((n-.5)*26)[...,None]
P=Image.fromarray(np.clip(P,0,255).astype('uint8')); G=noise(26,3); FINE=rng.random((H,W)).astype('float32')
def lay(mask,col,op=1,worn=.0,over=0):
    """paint through a mask; worn = chance the wall shows through; over = soft overspray"""
    global P
    m=np.asarray(mask).astype('float32')/255
    if over: b=cv2.GaussianBlur(m,(0,0),K*.05)*over; m=np.maximum(m,b*(.5+.5*(FINE>.45)))
    if worn: m=m*np.clip((G-worn*.75)*7,0,1)
    m=(np.clip(m*op,0,1)*255).astype('uint8'); c=Image.new('RGB',(W,H),col) if not isinstance(col,Image.Image) else col; P.paste(c,(0,0),Image.fromarray(m))
def blank(): return Image.new('L',(W,H))
def brush(x,y,w,h,col,op=.9,worn=.35):
    m=blank(); d=ImageDraw.Draw(m); yy=y
    while yy<y+h: d.line((x+random.randint(-40,20),yy,x+w+random.randint(-30,50),yy+random.randint(-14,14)),fill=255,width=random.randint(34,70)); yy+=34
    lay(m.filter(ImageFilter.GaussianBlur(2)),col,op,worn)
def text(t,x,y,s,col,font='SedgwickAveDisplay-Regular',rot=0,op=1,worn=.12,over=.25,drips=0,anchor='mm'):
    f=F(font,s); w=int(f.getlength(t))+s; L=Image.new('L',(w,s*2)); ImageDraw.Draw(L).text((w/2,s),t,font=f,fill=255,anchor='mm'); stamp(L,x,y,1,col,rot,op,worn,over,drips)
def stamp(L,x,y,k,col,rot=0,op=1,worn=.12,over=.2,drips=0):
    if k!=1: L=L.resize((int(L.width*k),int(L.height*k)),Image.LANCZOS)
    L=L.rotate(rot,Image.BICUBIC,expand=True); m=blank(); m.paste(L,(int(x-L.width/2),int(y-L.height/2))); drip(m,drips,x-L.width/2,x+L.width/2); lay(m,col,op,worn,over)
def drip(m,n,x0,x1,lo=.05,hi=.4):
    a=np.asarray(m); d=ImageDraw.Draw(m)
    for _ in range(n):
        x=int(random.uniform(max(0,x0),min(W-1,x1))); ys=np.where(a[:,x]>200)[0]
        if len(ys): y=int(ys[-1]); l=int(random.uniform(lo,hi)*K); t=random.randint(4,9); d.line((x,y-8,x,y+l),fill=255,width=t); d.ellipse((x-t,y+l-t,x+t,y+l+t),fill=255)
def art(n,w): # one of Jason's own designs as a stencil, w in meters
    i=Image.open(f'design/{n}.png').convert('RGBA'); a=np.asarray(i).astype('float32'); m=a[...,3]*(1-a[...,:3].mean(-1)/255 if n in('think',) else np.clip((a[...,1]-a[...,2])/60,0,1) if n=='MT' else 1); L=Image.fromarray(m.astype('uint8')); L=L.crop(L.getbbox()); k=w*K/L.width; return L.resize((int(L.width*k),int(L.height*k)),Image.LANCZOS)
X=lambda m:m*K; Y=lambda m:H-m*K
# patches of old paint
for x,y,w,h,c,o in ((0,2.9,1.7,1.0,TEAL,.55),(1.9,3.3,1.6,.7,CREAM,.5),(3.3,1.5,1.9,.9,RUST,.6),(5.6,3.25,2.1,1.0,(88,36,28),.8),(.3,1.35,1.5,.8,(120,46,24),.7),(5.4,1.5,1.7,.8,TEAL,.5),(6.7,2.2,1.1,.9,CREAM,.42),(2.2,.9,1.4,.6,(60,62,70),.8),(4.3,3.35,1.2,.5,GOLD,.45)): brush(X(x),Y(y),X(w),X(h),c,o)
# handstyles, back to front
tags=['Queens','718','Mindless','JAYACK','7 train','NYC','Jay','Self Made','the way I am','dead maus','est. Queens','boro','all city','MT','one love','get up']
for i in range(150): text(random.choice(tags),random.uniform(0,W),random.uniform(0,H),random.randint(70,190),random.choice([(74,76,84),(92,90,88),(58,74,78),(96,66,54)]),random.choice(['SedgwickAveDisplay-Regular','PermanentMarker-Regular','RockSalt-Regular']),random.uniform(-14,14),.75,.2,0)
for t,x,y,s,c,r,f in (('JAYACK',.95,3.08,300,CREAM,5,'SedgwickAveDisplay-Regular'),('718',7.1,3.02,420,LIME,-6,'PermanentMarker-Regular'),('all city',4.2,3.16,230,CREAM,-3,'SedgwickAveDisplay-Regular'),('the way I am',1.35,.62,190,CREAM,4,'RockSalt-Regular'),('Mindless',5.95,.62,290,GOLD,-4,'SedgwickAveDisplay-Regular'),('NYC',3.45,.45,300,RUST,3,'PermanentMarker-Regular'),('boro',2.65,3.12,240,RUST,7,'SedgwickAveDisplay-Regular')): text(t,X(x),Y(y),s,c,f,r,.95,.1,.2,5)
stamp(art('deadmaus',.62),X(.42),Y(2.3),1,CREAM,-6,.95,.1,.2,5); stamp(art('deadmaus',.5),X(7.38),Y(1.0),1,LIME,7,.95,.08,.25,5); stamp(art('selfmade',1.05),X(5.45),Y(3.02),1,CREAM,-3,.9,.12,.15); stamp(art('deadmeat',.42),X(2.5),Y(.45),1,GOLD,-5,.9,.12,.2,3); stamp(art('splatmaus',.8),X(.5),Y(.95),1,RUST,0,.9,.1,.15); stamp(art('MT',.42),X(4.55),Y(.5),1,LIME,6,.95,.1,.2,3)
# the tag
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); grow=lambda m,r:cv2.dilate(m,el(r))
brush(X(.95),Y(2.55),X(5.9),X(1.55),(20,20,23),.93,.10)
f=F('SedgwickAveDisplay-Regular',1560); L=Image.new('L',(W*2,H*2)); ImageDraw.Draw(L).text((W,H),'QUEENS',font=f,fill=255,anchor='mm'); bb=L.getbbox(); L=L.crop(bb); L=L.resize((int(X(5.75)),int(X(1.62))),Image.LANCZOS)
a_=np.asarray(L); hh,ww=a_.shape; pad=300; q_=np.zeros((hh+2*pad,ww+2*pad),'uint8'); q_[pad:-pad,pad:-pad]=a_; gy_,gx_=np.mgrid[0:q_.shape[0],0:q_.shape[1]].astype('float32'); q_=cv2.remap(q_,gx_+(gy_-q_.shape[0]/2)*.16,gy_+60*np.sin(gx_/q_.shape[1]*3.1)-(gx_-q_.shape[1]/2)*.035,cv2.INTER_LINEAR)
m=blank(); m.paste(Image.fromarray(q_),(int(W/2-q_.shape[1]/2),int(Y(1.72)-q_.shape[0]/2))); base=m.copy()
sh=Image.fromarray(np.roll(np.roll(np.asarray(base),26,0),-26,1)); lay(sh,(150,40,24),1,.0,.0)
drip(m,34,X(1.0),X(6.8),.10,.75); lay(m,CREAM,1,.05,.34)
u=blank(); d=ImageDraw.Draw(u); pts=[(X(1.15+t*5.5),Y(.80+.10*math.sin(t*3.0)+.03*math.sin(t*9))) for t in np.linspace(0,1,900)]; [d.ellipse((x-r,y-r,x+r,y+r),fill=255) for (x,y),r in zip(pts,np.linspace(40,15,900))]; drip(u,9,X(1.2),X(5.5),.08,.4); lay(u,LIME,1,.05,.3)
m=blank(); q=ImageDraw.Draw(m); kx,ky,s=X(1.42),Y(2.80),.30*K
for p0,p1 in (((-1,.45),(-1.1,-.45)),((-1.1,-.45),(-.5,.05)),((-.5,.05),(0,-.75)),((0,-.75),(.5,.05)),((.5,.05),(1.1,-.45)),((1.1,-.45),(1,.45)),((1,.45),(-1,.45))): q.line((kx+p0[0]*s,ky+p0[1]*s,kx+p1[0]*s,ky+p1[1]*s),fill=255,width=34); [q.ellipse((kx+p[0]*s-17,ky+p[1]*s-17,kx+p[0]*s+17,ky+p[1]*s+17),fill=255) for p in (p0,p1)]
drip(m,4,kx-s,kx+s,.05,.2); lay(m,GOLD,1,.04,.3)
f7=blank(); ImageDraw.Draw(f7).ellipse((X(6.62)-.24*K,Y(1.1)-.24*K,X(6.62)+.24*K,Y(1.1)+.24*K),fill=255); lay(Image.fromarray(grow(np.asarray(f7),14)),INK); lay(f7,(150,42,134)); text('7',X(6.62),Y(1.1)-8,300,(255,255,255),'Bungee-Regular',0,1,0,0)
# wall wear so it sits in the plaster
a=np.asarray(P).astype('float32'); a*=(.90+.16*noise(160,9))[...,None]; a+=rng.normal(0,3,(H,W,1)); P=Image.fromarray(np.clip(a,0,255).astype('uint8')); P.save('art/queens2.png'); P.resize((1950,850),Image.LANCZOS).save('art/queens2_prev.jpg'); print(P.size)
