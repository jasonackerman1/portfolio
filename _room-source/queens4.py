# The QUEENS mural: 7.8 x 3.4 m. python ../queens.py  (writes art/queens4.png)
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
# QUEENS, lettered here from an open-license font (Sedgwick Ave Display), about 4.9 m wide
def letter(ch,w_,h_,rot,shear):
    f=F('SedgwickAveDisplay-Regular',1500); L=Image.new('L',(2600,2600)); ImageDraw.Draw(L).text((1300,1300),ch,font=f,fill=255,anchor='mm'); L=L.crop(L.getbbox()).resize((int(X(w_)),int(X(h_))),Image.LANCZOS); p=Image.new('L',(L.width+700,L.height+500)); p.paste(L,(350,250)); a_=np.asarray(p); hh,ww=a_.shape; gy_,gx_=np.mgrid[0:hh,0:ww].astype('float32'); a_=cv2.remap(a_,gx_+(gy_-hh/2)*shear,gy_,cv2.INTER_LINEAR); return Image.fromarray(a_).rotate(rot,Image.BICUBIC)
m=blank(); x=.92
for ch,w_,h_,dy,rot,sh in (('Q',1.16,1.50,.02,3,.10),('U',.86,1.22,.06,-2,.12),('E',.84,1.26,.10,4,.10),('E',.84,1.20,.20,-3,.12),('N',.98,1.34,.20,3,.10),('S',.98,1.62,.14,-2,.06)):
    L=letter(ch,w_,h_,rot,sh); q=blank(); q.paste(L,(int(X(x+w_/2)-L.width/2),int(Y(1.66+dy)-L.height/2))); m=ImageChops.lighter(m,q); x+=w_*.86
t0=np.asarray(m)
d=ImageDraw.Draw(m); P_=[(X(1.25+u*4.0),Y(.83+.16*u+.07*math.sin(u*3.14))) for u in np.linspace(0,1,900)]; [d.ellipse((px-r,py-r*.8,px+r,py+r*.8),fill=255) for (px,py),r in zip(P_,np.linspace(52,14,900))]
hx,hy,a1,b1=X(3.55),Y(2.82),X(.50),X(.12); [d.ellipse((hx+a1*math.cos(u)-r,hy+b1*math.sin(u)-.16*a1*math.cos(u)-r,hx+a1*math.cos(u)+r,hy+b1*math.sin(u)-.16*a1*math.cos(u)+r),fill=255) for u,r in zip(np.linspace(-.5,5.5,900),np.linspace(40,20,900))]
drip(m,30,X(1.0),X(5.7),.08,.62); t=np.asarray(m)
halo=cv2.GaussianBlur(cv2.dilate(t,np.ones((61,61),'uint8')),(0,0),70).astype('float32')*(.82+.36*G); lay(Image.fromarray(np.clip(halo,0,255).astype('uint8')),(14,14,16),.90)
lay(Image.fromarray(np.roll(np.roll(t,24,0),-24,1)),(178,44,26),1,.03,.0); lay(m,(240,234,220),1,.05,.30)
# wall wear so it sits in the plaster
a=np.asarray(P).astype('float32'); a*=(.90+.16*noise(160,9))[...,None]; a+=rng.normal(0,3,(H,W,1)); P=Image.fromarray(np.clip(a,0,255).astype('uint8')); P.save('art/queens4.png'); P.resize((1950,850),Image.LANCZOS).save('art/queens4_prev.jpg'); print(P.size)
