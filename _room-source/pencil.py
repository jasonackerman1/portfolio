# A pencil. Draws wobbly lines, shades in strokes, and turns logos, screens and video frames into sketchbook pages.
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H=1200,1600
class Page:
    def __init__(s,seed,w=W,h=H):
        s.r=np.random.default_rng(seed); s.w,s.h=w,h; s.D=np.zeros((h,w),np.float32); s.red=np.zeros((h,w),np.float32)
        s.grain=cv2.GaussianBlur(s.r.normal(0,1,(h,w)).astype(np.float32),(0,0),.8); s.grain/=s.grain.std()
    def noise(s,shape,sig):
        k=max(1,int(sig/3)); h,w=shape; n=cv2.GaussianBlur(s.r.normal(0,1,(h//k+3,w//k+3)).astype(np.float32),(0,0),sig/k); n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); return n/(n.std()+1e-6)
    # lay graphite down: a mask of strokes, how dark, how much paper shows through
    def lay(s,m,a,tooth=.30,ink='D',at=(0,0)):
        x,y=map(int,at); h,w=m.shape; X0,Y0=max(x,0),max(y,0); X1,Y1=min(x+w,s.w),min(y+h,s.h)
        if X1<=X0 or Y1<=Y0: return
        m=m[Y0-y:Y1-y,X0-x:X1-x]; g=np.clip(1-tooth*(s.grain[Y0:Y1,X0:X1]*.75+.55),0.05,1); d=np.clip(m*a*g,0,1); L=getattr(s,ink); L[Y0:Y1,X0:X1]=1-(1-L[Y0:Y1,X0:X1])*(1-d)
    def wob(s,P,amp,seg=9):
        P=np.asarray(P,np.float32); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L=d[-1]
        if L<2: return P
        n=max(3,int(L/seg)); t=np.linspace(0,L,n); Q=np.c_[np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])]
        k=max(2,int(L/85)+2); u=np.linspace(0,1,n); c=np.linspace(0,1,k); return Q+np.c_[np.interp(u,c,s.r.normal(0,amp,k)),np.interp(u,c,s.r.normal(0,amp,k))]
    def stroke(s,Ps,a=.6,th=2,amp=1.1,passes=2,ink='D',tooth=.30):
        for _ in range(passes):
            m=np.zeros((s.h*2,s.w*2),np.uint8)
            for P in Ps:
                Q=s.wob(P,amp); n=len(Q); pr=np.interp(np.linspace(0,1,n),[0,.12,.8,1],[.6,1,.95,.45])*s.r.uniform(.8,1)
                for i in range(n-1): cv2.line(m,tuple(int(v*2) for v in Q[i]),tuple(int(v*2) for v in Q[i+1]),int(255*pr[i]),max(1,int(round(th*2*(.7+.3*pr[i])))),cv2.LINE_AA)
            s.lay(cv2.resize(m,(s.w,s.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255,a/(passes**.45),tooth,ink)
    def line(s,p,q,over=9,**k):
        p,q=np.float32(p),np.float32(q); u=(q-p)/(np.linalg.norm(q-p)+1e-6); s.stroke([[p-u*s.r.uniform(.2,1)*over,q+u*s.r.uniform(.2,1)*over]],**k)
    def poly(s,P,**k):
        P=list(P); [s.line(P[i],P[(i+1)%len(P)],**k) for i in range(len(P))]
    def rect(s,x,y,w,h,**k): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],**k)
    def ring(s,x,y,rx,ry=None,**k):
        ry=ry or rx; a0=s.r.uniform(0,6.3); t=np.linspace(a0,a0+6.28*1.07,60); s.stroke([np.c_[x+rx*np.cos(t)*(1+.006*np.sin(t*2)),y+ry*np.sin(t)]],**k)
    def guide(s,p,q,over=40,a=.22): s.line(p,q,over=over,a=a,th=1,amp=.5,passes=1)
    # shading in strokes: tone 0..1, darkest where the mask is 1
    def shade(s,tone,at,angle=52,a=.62,length=34,soft=.8,ink='D'):
        h,w=tone.shape; p=int(length*1.5); n=s.r.normal(0,1,(h+2*p,w+2*p)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.9); L=length; K=np.zeros((2*L+1,2*L+1),np.float32); t=np.radians(angle); cv2.line(K,(int(L-L*np.cos(t)),int(L+L*np.sin(t))),(int(L+L*np.cos(t)),int(L-L*np.sin(t))),1,1,cv2.LINE_AA); K/=K.sum(); n=cv2.filter2D(n,-1,K)[p:p+h,p:p+w]; n/=n.std()
        s.lay(np.clip(.5*tone+(tone-.42)*.35+n*.26*np.sqrt(np.clip(tone,0,1)),0,1)*np.clip(tone*6,0,1),a,.34,ink,at)
    def warp(s,g,amp,sig=26):
        h,w=g.shape; y,x=np.mgrid[:h,:w].astype(np.float32); return cv2.remap(g,x+s.noise((h,w),sig)*amp,y+s.noise((h,w),sig)*amp,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # a photo or screen: contour lines plus shading. dark=how much tone to keep
    def photo(s,g,x,y,w,h,dark=.8,line=.95,angle=52,quad=None,fine=1.0,gamma=1.0,ink='D'):
        g=cv2.resize(g,(int(w),int(h)),interpolation=cv2.INTER_AREA if g.shape[1]>w else cv2.INTER_CUBIC).astype(np.float32)/255; M=np.ones_like(g)
        if quad is not None: M=np.zeros(g.shape,np.uint8); cv2.fillPoly(M,[np.int32([[a*w,b*h] for a,b in quad])],255); M=M.astype(np.float32)/255
        b=cv2.GaussianBlur(g,(0,0),.8*fine); e=b-cv2.GaussianBlur(g,(0,0),2.1*fine); E=np.clip(-e*13-.10,0,1)
        for k,(am,al) in enumerate(((1.0,1),(1.7,.45))): s.lay(s.warp(E*M,am),line*al,.28,ink,(x,y))
        T=np.clip(1-cv2.GaussianBlur(g,(0,0),2.2),0,1)**(1/gamma)*dark; T=np.clip((T-.10)/.9,0,1); T=np.round(T*5)/5*.5+T*.5; s.shade(s.warp(T*M,1.5),(x,y),angle,.66,ink=ink); s.shade(s.warp(np.clip(T-.62,0,1)*1.9*M,1.5),(x,y),angle+62,.5,ink=ink)
    # a logo: mask -> redrawn outline, with optional shading
    def mark(s,m,x,y,w,fill=.75,angle=52,a=.8,th=2.2,amp=1.2,passes=2,edge=True,smooth=1.6,ink='D'):
        h=int(m.shape[0]*w/m.shape[1]); w=int(w); z=cv2.resize(m,(w*2,h*2),interpolation=cv2.INTER_CUBIC if m.shape[1]<w*2 else cv2.INTER_AREA); z=cv2.GaussianBlur(z,(0,0),smooth); B=(z>127).astype(np.uint8)
        if edge:
            C,_=cv2.findContours(B,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); P=[]
            for c in C:
                if len(c)<26: continue
                c=c[:,0,:].astype(np.float32)/2; k=int(s.r.integers(len(c))); c=np.roll(c,k,0); c=np.r_[c,c[:min(14,len(c)//4)]]; P.append(c+[x,y])
            s.stroke(P,a=a,th=th,amp=amp,passes=passes)
        if fill: s.shade(s.warp(cv2.resize(B*1.0,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)*fill,2.2),(x,y),angle,.78,ink=ink)
        return h
    def write(s,t,x,y,size=44,font='CoveredByYourGrace',a=.72,tilt=0,ink='D',anchor='l'):
        f=ImageFont.truetype(F+font+'.ttf',size); b=f.getbbox(t); w,h=b[2]+30,b[3]+30; i=Image.new('L',(w,h)); ImageDraw.Draw(i).text((12,8),t,font=f,fill=255)
        if tilt: i=i.rotate(tilt,Image.BICUBIC,expand=True)
        x={'l':x,'m':x-i.width/2,'r':x-i.width}[anchor]; s.lay(s.warp(np.asarray(i,np.float32)/255,.7,14),a,.30,ink,(x,y))
    def arrow(s,p,q,bend=.15,**k):
        p,q=np.float32(p),np.float32(q); d=q-p; n=np.float32([-d[1],d[0]]); c=(p+q)/2+n*bend; t=np.linspace(0,1,24)[:,None]; P=(1-t)**2*p+2*t*(1-t)*c+t*t*q; k={'a':.6,'th':2,'amp':.6,'passes':1}|k; s.stroke([P],**k); v=q-P[-4]; v/=np.linalg.norm(v); o=np.float32([-v[1],v[0]]); s.stroke([[q-v*20+o*10,q,q-v*20-o*10]],**k)
    def smudge(s): s.D=np.clip(s.D+cv2.GaussianBlur(s.D,(0,0),9)*.05+np.clip(s.noise((s.h,s.w),120)*.004+.003,0,1),0,1)
    def save(s,f,width=1050,q=80):
        s.smudge(); A=1-(1-s.D*.93)*(1-s.red*.85); t=np.divide(s.red,s.D+s.red,out=np.zeros_like(s.D),where=(s.D+s.red)>.01)[...,None]; C=np.float32([44,43,47])*(1-t)+np.float32([176,34,34])*t
        im=np.dstack([np.broadcast_to(C,(s.h,s.w,3)),A*255]).clip(0,255).astype(np.uint8); Image.fromarray(im,'RGBA').resize((width,int(s.h*width/s.w)),Image.LANCZOS).save(f,quality=q,method=6)
F='fonts/'
def gray(f): return cv2.imread(f,0)
def mask(f,dark=False,box=None,t=None):
    i=cv2.imread(f,-1)
    if i.ndim==3 and i.shape[2]==4 and not dark: g=i[...,3]
    else: g=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2GRAY)
    if box: x,y,w,h=box; g=g[y:y+h,x:x+w]
    if t: g=np.where(g>t,255,0).astype(np.uint8)
    if dark: g=255-g
    ys,xs=np.where(g>127); return cv2.copyMakeBorder(g[ys.min():ys.max()+1,xs.min():xs.max()+1],6,6,6,6,cv2.BORDER_CONSTANT,value=0)
