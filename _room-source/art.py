from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np,random
Image.MAX_IMAGE_PIXELS=None
R='src/'; random.seed(4)
b=Image.open('art/bund.jpg').convert('RGB'); W,H=b.size; print('bund',W,H)
c=b.crop((int(W*.44),int(H*.35),int(W*.70),int(H*.525))); c.save('art/city.png'); print(c.size)
c.resize((1200,int(1200*c.height/c.width))).save('art/city_prev.jpg')
# stencils from the shirt art
def mask(n,f):
    a=np.asarray(Image.open(R+f'room/tee-{n}.webp').convert('RGBA')).astype(float); m=f(a); m=Image.fromarray((np.clip(m,0,1)*255).astype('uint8')); bb=m.point(lambda v:255 if v>140 else 0).getbbox(); return m.crop(bb)
white=lambda a:(a[...,:3].min(2)-150)/70*(a[...,3]>200)
hater=mask('hater',white); burger=mask('deadmeat',white)
sm=Image.open(R+'room/tee-selfMade.webp').convert('RGBA'); x=np.asarray(sm).astype(float); m=(62-x[...,:3].max(2))/22*(x[...,3]>200); s=m.shape[0]; m[:int(s*.2)]=0; m[int(s*.53):]=0; m[:,:int(s*.27)]=0; m[:,int(s*.77):]=0
self_=Image.fromarray((np.clip(m,0,1)*255).astype('uint8')); self_=self_.crop(self_.getbbox())
mt=Image.open(R+'room/mt-mark.png').split()[3]
# paint layer for the south wall: 12.4 x 4.6 m, seen from inside (left = east)
PX=330; WW,HH=int(12.4*PX),int(4.6*PX); P=Image.new('RGBA',(WW,HH),(0,0,0,0))
def spray(mask,cx,z,w,col,op=1,over=.35,drips=0,rot=0):
    """cx: meters from the left edge, z: center height"""
    global P
    h=w*mask.height/mask.width; k=mask.resize((int(w*PX),int(h*PX)),Image.LANCZOS)
    pad=int(.5*PX); L=Image.new('L',(k.width+pad*2,k.height+pad*2+int(.9*PX))); L.paste(k,(pad,pad)); d=ImageDraw.Draw(L); a=np.asarray(L)
    for _ in range(drips):
        x=random.randint(pad,pad+k.width-1); ys=np.where(a[:,x]>180)[0]
        if len(ys):
            y=ys[-1]; ln=int(random.uniform(.08,.6)*PX); t=random.randint(3,7); d.rounded_rectangle((x-t//2,y-10,x+t//2,y+ln),3,fill=245); d.ellipse((x-t,y+ln-t,x+t,y+ln+t*1.6),fill=245)
    if rot: L=L.rotate(rot,Image.BICUBIC)
    o=L.filter(ImageFilter.GaussianBlur(PX*.13)).point(lambda v:int(v*over)); n=np.random.rand(L.height,L.width); 
    o=Image.fromarray((np.asarray(o)*(.55+.45*(n>.5))).astype('uint8'))
    al=ImageChops.lighter(L.filter(ImageFilter.GaussianBlur(1.6)),o).point(lambda v:int(v*op))
    lay=Image.new('RGBA',P.size,(*col,0)); A=Image.new('L',P.size); A.paste(al,(int(cx*PX-L.width/2),int(HH-z*PX-h*PX/2-pad))); lay.putalpha(A); P=Image.alpha_composite(P,lay)
blob=Image.new('L',(400,400)); ImageDraw.Draw(blob).ellipse((60,60,340,340),fill=150); blob=blob.filter(ImageFilter.GaussianBlur(50))
for x,z,w,c in [(4.1,2.2,3.4,(30,120,130)),(6.6,2.6,3.2,(200,60,90)),(5.5,3.2,3.6,(240,140,30))]: spray(blob,x,z,w,c,.55,0)
spray(hater,8.1,3.08,1.62,(236,232,222),.9,.25,14); spray(burger,2.6,3.5,1.0,(235,235,230),.8,.2,5)
spray(self_,10.75,3.78,2.0,(240,90,50),.85,.25,8); 
mt2=mt; spray(mt2,5.45,2.3,2.1,(12,14,12),1,.2,0); spray(mt2,5.38,2.36,2.02,(150,222,28),1,.3,22)
P.save('art/southpaint.png'); P.resize((WW//3,HH//3)).save('art/sp.png')
# code screen: this site's own source
co=open('../js/studio.js').read().split('\n')[60:150]
I=Image.new('RGB',(900,1500),'#12141c'); d=ImageDraw.Draw(I); f=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',17); cols=['#c8d0e4','#7fd1ff','#a8e02a','#ff9d7a','#b79cff','#6d768f']
for i,l in enumerate(co[:64]):
    d.text((16,16+i*23),str(i+61),font=f,fill='#4a5168'); xx=70
    for w in l[:78].replace('\t','  ').split(' '): d.text((xx,16+i*23),w,font=f,fill=cols[5] if l.strip().startswith('/') else cols[(sum(map(ord,w))%5) if len(w)>2 else 0]); xx+=f.getlength(w+' ')
I.save('art/code.png')
# app screens
def scr(img,bg,s,out,scale=.8):
    a=Image.open(img).convert('RGBA'); k=min(s[0]*scale/a.width,s[1]*scale/a.height); a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS); B=Image.new('RGB',s,bg); B.paste(a,((s[0]-a.width)//2,(s[1]-a.height)//2),a); B.save(out)
scr(R+'room/headsup-logo.webp','#f3e7cf',(800,620),'art/tv1.png'); scr(R+'room/tornado.png','#0a0a0c',(800,620),'art/tv2.png'); scr(R+'room/skip.webp','#1d3a6e',(800,620),'art/tv3.png',.92); scr(R+'room/storm-wordmark.png','#08080a',(1600,520),'art/stormbox.png',.86); scr(R+'room/skip.webp','#f3e7cf',(600,900),'art/skipposter.png',.8)
for n,i in [('mb1',(495,124,822,296)),('mb4',(260,86,745,460)),('mb7',(300,45,530,475))]: pass
burger.resize((burger.width*2,burger.height*2),Image.LANCZOS).save('art/burger.png')
