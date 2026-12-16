# One skyline, four kinds of light. The buildings never move.
from PIL import Image
import numpy as np,cv2
a=cv2.imread('ny/morning.jpg'); H0,W0=a.shape[:2]; h=int(W0*.62); y=int(.54*H0-.60*h); a=a[y:y+h,int(W0*.06):int(W0*.98)]; a=cv2.resize(a,(3200,int(3200*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA); H,W=a.shape[:2]; f=a.astype('float32')/255
wl=int(.60*H); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); b,g,r=[f[...,i] for i in range(3)]
cand=((b>r+.02)&(b>.42)).astype('uint8'); cand[wl:]=0; cand=cv2.morphologyEx(cand,cv2.MORPH_OPEN,np.ones((3,3),'uint8')); n,lab=cv2.connectedComponents(cand); top=np.unique(lab[0]); sky=np.isin(lab,top[top>0]).astype('float32'); q=W/960
def poly(pts,v): cv2.fillPoly(sky,[(np.array(pts)*q).astype('int32')],v)
poly([(0,300),(84,300),(84,349),(0,349)],1); poly([(611,206),(630,206),(637,330),(604,330)],0); poly([(619.6,168),(621,168),(622,206),(618.6,206)],0); poly([(497,249),(521,249),(521,335),(497,335)],0); poly([(536,233),(557,233),(557,335),(536,335)],0)
col=np.cumprod(sky,0); sky=cv2.GaussianBlur(np.minimum(sky,cv2.GaussianBlur(col,(0,0),1)+sky*0+0*sky) if 0 else sky,(0,0),1.1)[...,None]
rng=np.random.default_rng(3); yy=np.linspace(0,1,H)[:,None,None]; C=lambda *c:np.array(c[::-1],'float32')
def grad(stops): t=np.arange(H)/wl; return np.stack([np.interp(t,[s for s,_ in stops],[c[k] for _,c in stops]) for k in (2,1,0)],-1)[:,None].astype('float32')
water=np.clip((np.arange(H)-wl)/(H*.02),0,1)[:,None,None].astype('float32')*(1-sky); bld=(1-sky)*(1-water); lum=f.mean(-1,keepdims=True)
def windows(den,seed=1):
    r=np.random.default_rng(seed); m=np.zeros((H,W,3),'float32'); block=cv2.resize(r.random((H//46+2,W//38+2)).astype('float32'),(W,H),interpolation=cv2.INTER_NEAREST)
    for yy_ in range(0,wl,5):
        for xx in range(0,W,5):
            if bld[yy_,xx,0]>.97 and r.random()<den*(.25+1.5*block[yy_,xx]): c=C(1,.80,.48) if r.random()<.72 else C(.82,.92,1); m[yy_:yy_+2,xx:xx+2]=c*r.uniform(.45,1.1)
    g=cv2.GaussianBlur(m,(0,0),6)*1.1; return (m+g)*bld
def refl(w): # lights smeared on the water
    s=cv2.flip(w[:wl],0); s=cv2.resize(s,(W,H-wl)); s=cv2.GaussianBlur(s,(0,0),sigmaX=4,sigmaY=46); o=np.zeros_like(w); n=cv2.resize(np.random.default_rng(2).random(((H-wl)//5+1,W//40)).astype('float32'),(W,H-wl))[...,None]; o[wl:]=s*(1.2+2.2*n); return o*water
def save(n,x): cv2.imwrite(f'art/sky4_{n}.png',(np.clip(x,0,1)*255).astype('uint8'))
save('day',np.clip(f*1.02,0,1))
hz=np.exp(-((np.arange(H)/wl-1)/.30)**2)[:,None,None].astype('float32')
m=f*.86*C(1.06,.97,.92)*(1-sky)+sky*grad([(0,(.46,.60,.80)),(.55,(.78,.76,.80)),(.85,(.98,.80,.66)),(1,(1,.84,.68))]); m=1-(1-m)*(1-hz*C(.34,.22,.16)*.7); save('morning',m)
w=windows(.16); d=f*C(.52,.34,.34)*(1-sky)+sky*grad([(0,(.10,.17,.36)),(.4,(.36,.30,.46)),(.72,(.86,.45,.34)),(1,(1,.66,.34))]); d=d*(1-water)+water*(lum*C(.62,.40,.40)+C(.06,.04,.07)+hz*0); d=d+w*.75+refl(w)*.5; d=1-(1-d)*(1-hz*C(.30,.12,.04)*.8*(1-water)); save('sunset',d)
w=windows(.095,5)*1.15; n=f*C(.24,.26,.36)*(1-sky)+sky*grad([(0,(.014,.022,.055)),(.6,(.030,.040,.085)),(1,(.20,.15,.17))]); n=n+w+refl(w)*.42; i=np.argmax(sky[:wl,:,0]<.5,0); tx=int(np.argmin(np.where((np.arange(W)>W*.3)&(np.arange(W)<W*.8),i,9999))); n[max(0,i[tx]-4):i[tx]+50,tx-2:tx+3]+=C(.5,.6,1); save('night',n)
S=np.vstack([np.hstack([cv2.resize(cv2.imread(f'art/sky4_{k}.png'),(960,int(960*H/W))) for k in p]) for p in (('morning','day'),('sunset','night'))]); cv2.imwrite('art/sky4.jpg',S); print(W,H)
