# The QUEENS mural: 7.8 x 3.4 m. python ../queens.py  (writes art/queens.png)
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
# the piece
word='QUEENS'; cx=[1.62,2.60,3.47,4.30,5.22,6.16]; cy=[1.84,1.76,1.90,1.74,1.88,1.78]; rot=[6,-5,4,-6,5,-7]; sz=[1.30,1.22,1.20,1.22,1.26,1.32]; masks=[]
for ch,x,y,r,s in zip(word,cx,cy,rot,sz):
    S=int(1000*s); f=F('Chango-Regular',S); L=Image.new('L',(int(S*1.7),int(S*1.7))); ImageDraw.Draw(L).text((L.width/2,L.height/2),ch,font=f,fill=255,anchor='mm'); bb=L.getbbox(); L=L.crop(bb); L=L.resize((int(X(1.12*s/1.25)),int(X(1.52*s/1.25))),Image.LANCZOS); p=Image.new('L',(L.width+400,L.height+400)); p.paste(L,(200,200)); a=np.asarray(p)
    h,w=a.shape; gy,gx=np.mgrid[0:h,0:w].astype('float32'); ph=x*2; mx=gx+26*np.sin(gy/h*5+ph)+(gy-h/2)*(.10 if r>0 else -.08); my=gy+20*np.sin(gx/w*5+ph); a=cv2.remap(a,mx,my,cv2.INTER_LINEAR); a=cv2.GaussianBlur(a,(0,0),9); a=np.clip((a.astype('float32')-112)*9,0,255).astype('uint8')
    p=Image.fromarray(a).rotate(r,Image.BICUBIC); m=blank(); m.paste(p,(int(X(x)-p.width/2),int(Y(y)-p.height/2))); masks.append(np.asarray(m))
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
grow=lambda m,r:cv2.dilate(m,el(r)); allm=np.maximum.reduce(masks)
cloud=blank(); d=ImageDraw.Draw(cloud)
for i in range(46): t=i/45; r=random.uniform(.2,.36)*K; d.ellipse((X(.85+t*6.05)-r,Y(1.8+.62*math.sin(t*19))-r,X(.85+t*6.05)+r,Y(1.8+.62*math.sin(t*19))+r),fill=255)
c=np.maximum(np.asarray(cloud),grow(allm,70)); c=Image.fromarray(c); drip(c,26,X(.9),X(6.9),.08,.5); lay(Image.fromarray(grow(np.asarray(c),16)),CREAM,.96,.05,.2); lay(c,(88,26,24),.98,.0); 
for i in range(60): x,y=random.uniform(.8,7),random.uniform(1,2.6); r=random.uniform(.012,.05)*K; m=blank(); ImageDraw.Draw(m).ellipse((X(x)-r,Y(y)-r,X(x)+r,Y(y)+r),fill=255); lay(ImageChops.multiply(m,c),random.choice([RUST,PINK,GOLD]),.75)
gy=np.linspace(0,1,H)[:,None]
def grad(stops):
    t=(np.arange(H)-Y(2.62))/(Y(1.02)-Y(2.62)); o=np.stack([np.interp(t,[s for s,_ in stops],[q[k] for _,q in stops]) for k in range(3)],-1); o=np.repeat(o[:,None],W,1); o+=((G-.5)*26)[...,None]; return Image.fromarray(np.clip(o,0,255).astype('uint8'))
A=grad([(0,(236,246,150)),(.35,LIME),(.72,(30,140,120)),(1,(14,74,92))]); B=grad([(0,(255,226,140)),(.4,(240,130,40)),(.8,(190,44,50)),(1,(96,20,48))])
for i in (1,0,2,3,4,5):
    m=masks[i]; ext=m.copy()
    for k in range(1,19): ext=np.maximum(ext,np.roll(np.roll(m,k*4,0),-k*4,1))
    lay(Image.fromarray(grow(ext,17)),INK); lay(Image.fromarray(ext),(150,44,26) if i%2==0 else (16,70,78)); 
    ed=np.roll(np.roll(m,72,0),-72,1); lay(Image.fromarray(cv2.subtract(cv2.morphologyEx(ext,cv2.MORPH_GRADIENT,el(3)),m)),INK,.7)
    lay(Image.fromarray(grow(m,15)),INK); lay(Image.fromarray(m),A if i%2==0 else B)
    ins=blank(); q=ImageDraw.Draw(ins); x0,y0=X(cx[i]),Y(cy[i])
    for _ in range(9): px,py=x0+random.uniform(-.5,.5)*K,y0+random.uniform(0,.75)*K; r=random.uniform(.02,.075)*K; q.ellipse((px-r,py-r,px+r,py+r),outline=255,width=9)
    for _ in range(3): px=x0+random.uniform(-.5,.4)*K; q.line([(px,y0+.1*K),(px+.06*K,y0+.3*K),(px-.02*K,y0+.36*K),(px+.07*K,y0+.75*K)],fill=255,width=11)
    lay(Image.fromarray(cv2.min(np.asarray(ins),cv2.erode(m,el(14)))),(240,250,220) if i%2==0 else (255,220,150),.5)
    inner=cv2.erode(m,el(22)); sh=cv2.subtract(inner,np.roll(np.roll(inner,20,0),-20,1)); sh[:, :]=sh; lay(Image.fromarray(cv2.GaussianBlur(sh,(0,0),3)),(255,255,255),.82)
    lo=cv2.subtract(m,np.roll(np.roll(m,-34,0),34,1)); lay(Image.fromarray(cv2.GaussianBlur(lo,(0,0),12)),(0,0,0),.32)
def star(x,y,r):
    m=blank(); q=ImageDraw.Draw(m); q.polygon([(x+math.cos(i*math.pi/4-math.pi/2)*(r if i%2==0 else r*.2),y+math.sin(i*math.pi/4-math.pi/2)*(r if i%2==0 else r*.2)) for i in range(8)],fill=255); lay(Image.fromarray(cv2.GaussianBlur(np.asarray(m),(0,0),r*.14)),(255,255,255),.6); lay(m,(255,255,255))
for x,y,r in ((1.28,2.4,.17),(3.2,2.52,.12),(5.0,2.5,.15),(6.45,2.42,.18),(4.2,1.22,.09)): star(X(x),Y(y),r*K)
m=blank(); q=ImageDraw.Draw(m); kx,ky,s=X(1.6),Y(2.83),.36*K # crown
q.polygon([(kx-s,ky+s*.45),(kx-s*1.1,ky-s*.45),(kx-s*.5,ky),(kx,ky-s*.75),(kx+s*.5,ky),(kx+s*1.1,ky-s*.45),(kx+s,ky+s*.45)],fill=255); lay(Image.fromarray(grow(np.asarray(m),18)),INK); lay(m,GOLD,1,.0)
f7=blank(); ImageDraw.Draw(f7).ellipse((X(6.62)-.24*K,Y(1.1)-.24*K,X(6.62)+.24*K,Y(1.1)+.24*K),fill=255); lay(Image.fromarray(grow(np.asarray(f7),14)),INK); lay(f7,(150,42,134)); text('7',X(6.62),Y(1.1)-8,300,(255,255,255),'Bungee-Regular',0,1,0,0)
m=Image.fromarray(allm); drip(m,0,0,W); e=blank(); e.paste(255,(0,0),Image.fromarray(allm)); e2=e.copy(); drip(e2,16,X(1),X(6.8),.06,.34); lay(Image.fromarray(cv2.subtract(np.asarray(e2),allm)),INK,.95)
# wall wear so it sits in the plaster
a=np.asarray(P).astype('float32'); a*=(.90+.16*noise(160,9))[...,None]; a+=rng.normal(0,3,(H,W,1)); P=Image.fromarray(np.clip(a,0,255).astype('uint8')); P.save('art/queens.png'); P.resize((1950,850),Image.LANCZOS).save('art/queens_prev.jpg'); print(P.size)
