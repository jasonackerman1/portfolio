# Real Queens and New York graffiti for the back wall, from openly licensed photos (CC BY 2.0, see credits.html).
# Run from _work: python ../graffiti9.py   writes art/wall_<n>.png, 7.8 x 3.4 m
from PIL import Image,ImageFilter
import numpy as np,cv2
K=460; W,H=int(7.8*K),int(3.4*K)
Q={120:[(0,100),(1024,100),(1024,547),(0,547)],67:[(0,110),(1024,110),(1024,557),(0,557)],66:[(22,136),(898,38),(903,640),(11,640)],62:[(38,268),(988,268),(988,683),(38,683)],68:[(60,285),(965,285),(965,680),(60,680)],96:[(0,120),(1024,120),(1024,567),(0,567)]}
LIFT={120:.78,67:1.15,66:.72,62:.62,68:.60,96:.85}
for n,q in Q.items():
    rng=np.random.default_rng(n); p=np.asarray(Image.open(f'graf/g{n}.jpg').convert('RGB'))
    p=cv2.fastNlMeansDenoisingColored(p,None,3,5,5,15); big=cv2.resize(p,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); big=cv2.addWeighted(big,1.25,cv2.GaussianBlur(big,(0,0),1.6),-.25,0)
    m=cv2.warpPerspective(big,cv2.getPerspectiveTransform(np.float32(q)*2,np.float32([[0,0],[W,0],[W,H],[0,H]])),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype('float32')
    m=cv2.addWeighted(m,1.3,cv2.GaussianBlur(m,(0,0),3),-.3,0)
    g=rng.normal(0,1,(H,W)).astype('float32'); g=.6*g+2.4*cv2.GaussianBlur(g,(0,0),1.5)+6*cv2.GaussianBlur(g,(0,0),5); m*=(1+.035*g)[...,None]   # the grain of the wall
    m=255*np.clip(m/255,0,1)**1.12*LIFT[n]*.80*np.interp(np.arange(H)/H,[0,.5,1],[1,.92,.50])[:,None,None]
    Image.fromarray(np.clip(m,0,255).astype('uint8')).save(f'art/wall_{n}.png')
# Jason's own QUEENS piece, made in ChatGPT: wall=jay. Full width, no stretching; its top sits just under the ceiling trim.
p=np.asarray(Image.open('../../_reference/graffiti/queens-chatgpt.png').convert('RGB')); h=round(W*p.shape[0]/p.shape[1]); m=cv2.resize(p,(W,h),interpolation=cv2.INTER_LANCZOS4).astype('float32'); m=cv2.addWeighted(m,1.35,cv2.GaussianBlur(m,(0,0),2.2),-.35,0)
g=np.random.default_rng(5).normal(0,1,(h,W)).astype('float32'); g=.6*g+2.4*cv2.GaussianBlur(g,(0,0),1.5)+6*cv2.GaussianBlur(g,(0,0),5); m*=(1+.02*g)[...,None]; m=255*np.clip(m/255,0,1)**1.12*.66*np.interp(np.arange(h)/h,[0,.6,1],[1,.95,.62])[:,None,None]
B=np.zeros((H,W,3),'float32')+10; y=H-h-int(.04*K); B[y:y+h]=m; Image.fromarray(np.clip(B,0,255).astype('uint8')).save('art/wall_jay.png'); print('jay',p.shape,'top at',(H-y)/K,'m')
# his skate deck, cleaned up: the store photo is small, so find its edges again at 5x
d=Image.open('../../img/shop/deck.webp').convert('RGBA'); d=d.crop(d.getbbox()); d=d.resize((d.width*5,d.height*5),Image.LANCZOS); a=np.asarray(d).astype('float32'); s=cv2.GaussianBlur(a[...,1]-a[...,2],(0,0),2.6); ink=np.clip((s-58)/16+.5,0,1)[...,None]; al=np.clip((cv2.GaussianBlur(a[...,3],(0,0),4)-128)/12+.5,0,1)[...,None]*255
o=np.concatenate([np.array((16,16,17))*(1-ink)+np.array((150,205,38))*ink,al],2).astype('uint8'); Image.fromarray(o).rotate(-90,expand=True).save('art/deck9.png'); print('deck',o.shape)
# the big pieces on the deck come from his original artwork, so they are crisp
D=np.asarray(Image.open('art/deck9.png')).copy(); h,w=D.shape[:2]; ink=(D[...,1]>120)
def design(n):
    i=Image.open(f'design/{n}.png').convert('RGBA'); a=np.asarray(i).astype('float32'); m=a[...,3]*(np.clip((a[...,1]-a[...,2])/60,0,1) if n=='MT' else 1); L=Image.fromarray(m.astype('uint8')); return L.crop(L.getbbox())
for n,(x0,y0,x1,y1) in dict(deadmaus=(80,40,293,300),MT=(1122,15,1420,345)).items():
    W3=[int(v*3) for v in (x0,y0,x1,y1)]; s=ink[W3[1]:W3[3],W3[0]:W3[2]]; ys=np.where(s.sum(1)>8)[0]; xs=np.where(s.sum(0)>8)[0]; B=(W3[0]+xs[0],W3[1]+ys[0],W3[0]+xs[-1],W3[1]+ys[-1]); D[W3[1]:W3[3],W3[0]:W3[2],:3]=(16,16,17); L=design(n); k=min((B[2]-B[0])/L.width,(B[3]-B[1])/L.height)*1.04; L=L.resize((int(L.width*k),int(L.height*k)),Image.LANCZOS); ox,oy=(B[0]+B[2]-L.width)//2,(B[1]+B[3]-L.height)//2
    m=np.asarray(L).astype('float32')[...,None]/255; R=D[oy:oy+L.height,ox:ox+L.width,:3]; D[oy:oy+L.height,ox:ox+L.width,:3]=(R*(1-m)+np.array((150,205,38))*m).astype('uint8')
for x0,y0,x1,y1 in ((1094,160,1123,222),(442,0,966,192),(397,186,1018,350)): D[y0*3:y1*3,x0*3:x1*3,:3]=(16,16,17)
L=design('selfmade').resize((int(603*3),int(318*3)),Image.LANCZOS); m=np.asarray(L).astype('float32')[...,None]/255; ox,oy=405*3,22*3; R=D[oy:oy+L.height,ox:ox+L.width,:3]; D[oy:oy+L.height,ox:ox+L.width,:3]=(R*(1-m)+np.array((150,205,38))*m).astype('uint8')
Image.fromarray(D).save('art/deck9.png'); Image.fromarray(D).resize((w//3,h//3)).save('t/g/deck9.png')
