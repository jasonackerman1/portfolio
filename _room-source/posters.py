# All wall art, as flat images. Run from _work after lines.py.
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageEnhance
import numpy as np,cv2,random,math,os,glob
random.seed(5); np.random.seed(5); Image.MAX_IMAGE_PIXELS=None; SRC='../src/'
F=lambda n,s,i=0:ImageFont.truetype({'helv':'/System/Library/Fonts/Helvetica.ttc','hn':'/System/Library/Fonts/HelveticaNeue.ttc','imp':'/System/Library/Fonts/Supplemental/Impact.ttf','mono':'/System/Library/Fonts/Menlo.ttc','fut':'/System/Library/Fonts/Supplemental/Futura.ttc','din':'/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf','cour':'/System/Library/Fonts/Supplemental/Courier New Bold.ttf'}[n],s,index=i)
def lines(p,lo=28,hi=80,th=1):
    a=cv2.imread(p); a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); e=np.zeros(a.shape[:2],'uint8')
    for c in range(3): e|=cv2.Canny(cv2.GaussianBlur(a[...,c],(0,0),1.2),lo,hi)
    m=(a.max(2)>6).astype('uint8')*255; o=cv2.Canny(m,50,150); e=np.maximum(e,cv2.dilate(o,np.ones((3,3)))); e=cv2.dilate(e,np.ones((2,2),'uint8'),iterations=th)
    I=Image.fromarray(e).filter(ImageFilter.GaussianBlur(.8)); return I.crop(I.getbbox())
def sheet(w,h,out,title,sub,items,notes):
    B=Image.new('RGB',(w,h),'#123f7c'); n=(np.random.normal(0,1,(h//8,w//8))*2.2); n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); B=Image.fromarray(np.clip(np.asarray(B).astype(float)+n[...,None]+np.random.normal(0,2,(h,w,1)),0,255).astype('uint8')); d=ImageDraw.Draw(B,'RGBA')
    for x in range(0,w,40): d.line((x,0,x,h),fill=(255,255,255,34 if x%200 else 64))
    for y in range(0,h,40): d.line((0,y,w,y),fill=(255,255,255,34 if y%200 else 64))
    W=(236,243,255); d.rectangle((40,40,w-40,h-40),outline=W,width=5); d.rectangle((54,54,w-54,h-54),outline=W,width=2)
    for p,x,y,s,cap in items:
        L=lines(p); k=s/L.width; L=L.resize((s,int(L.height*k)),Image.LANCZOS).point(lambda v:min(255,int(v*1.5))); X,Y=int(x-s/2),int(y-L.height/2); B.paste(W,(X,Y),L); d=ImageDraw.Draw(B,'RGBA')
        yy=Y+L.height+42; d.line((X,yy,X+s,yy),fill=W,width=2)
        for q in (X,X+s): d.line((q,yy-14,q,yy+14),fill=W,width=2); sx=1 if q==X else -1; d.polygon([(q,yy),(q+sx*16,yy-5),(q+sx*16,yy+5)],fill=W)
        f=F('mono',22); t=cap; tw=f.getlength(t); d.rectangle((x-tw/2-10,yy-15,x+tw/2+10,yy+15),fill=(18,63,124,255)); d.text((x,yy),t,font=f,fill=W,anchor='mm')
    bh=190; d.rectangle((54,h-54-bh,w-54,h-54),outline=W,width=3,fill=(14,52,104,255)); d.line((w*.64,h-54-bh,w*.64,h-54),fill=W,width=3); d.text((90,h-54-bh/2-26),title,font=F('din',110),fill=W,anchor='lm'); d.text((92,h-54-bh/2+52),sub,font=F('mono',26),fill=W,anchor='lm')
    for i,t in enumerate(notes): d.text((w*.64+26,h-54-bh+32+i*36),t,font=F('mono',23),fill=W)
    B.save(out)
N=lambda a,b:f'art/n_{a}_{b}.png'
sheet(1600,2000,'art/bp_bat.png','BATMOBILE','GOTHAM CITY  /  1989',[(N('batmobile','iso'),800,420,1180,'PERSPECTIVE'),(N('batmobile','side'),800,960,1240,'SIDE ELEVATION'),(N('batmobile','top'),640,1390,900,'PLAN'),(N('batmobile','front'),1330,1390,350,'FRONT')],['DRAWN BY   J. ACK','SCALE      1:24','SHEET      1 OF 1','STATUS     CLASSIFIED'])
sheet(1600,2000,'art/bp_mac.png','MACINTOSH','CUPERTINO  /  JANUARY 24, 1984',[(N('mac84','iso'),800,560,980,'PERSPECTIVE'),(N('mac84','front'),460,1360,640,'SIDE'),(N('mac84','side'),1160,1360,640,'FRONT')],['DRAWN BY   J. ACK','MEMORY     128K','SCREEN     9 INCH','SAYS       HELLO'])
# exploded controller
B=Image.new('RGB',(1600,2000),'#efe6d2'); d=ImageDraw.Draw(B); x=Image.open('art/exploded.png').convert('RGBA'); x=x.crop(x.getbbox()); k=1560/x.height; x=x.resize((int(x.width*k),1560),Image.LANCZOS); sh=Image.new('L',B.size); sh.paste(x.split()[3].point(lambda v:v//4),(470,230)); B.paste((120,100,80),(0,0),sh.filter(ImageFilter.GaussianBlur(26))); B.paste(x,(430,200),x); d=ImageDraw.Draw(B)
d.text((90,90),'CONTROLLER',font=F('din',170),fill='#c8201f'); d.text((94,250),'8-BIT, TAKEN APART',font=F('mono',30),fill='#33302b')
for y,t in ((470,'SHELL, TOP'),(700,'BUTTONS'),(900,'RUBBER'),(1110,'BOARD'),(1390,'SHELL, BOTTOM'),(1700,'SCREWS')): d.text((94,y),t,font=F('mono',27),fill='#33302b'); d.line((94+F('mono',27).getlength(t)+16,y+16,440,y+16),fill='#33302b',width=2)
d.rectangle((90,1880,1510,1884),fill='#33302b'); d.text((94,1905),'FIG. 01',font=F('mono',30),fill='#33302b'); d.text((1508,1905),'1985',font=F('mono',30),fill='#33302b',anchor='ra'); B.save('art/p_exploded.png')
# Gone in 60 Seconds: original print
B=Image.new('RGB',(1200,1700),'#0d0d0f'); d=ImageDraw.Draw(B,'RGBA'); cx,cy,r=600,720,470
for i in range(9,0,-1): d.ellipse((cx-r-i*9,cy-r-i*9,cx+r+i*9,cy+r+i*9),outline=(230,60,20,10),width=14)
d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='#17181c',outline='#e9e4d8',width=7)
for i in range(0,61):
    a=math.radians(135+i*4.5); q=r-22; l=62 if i%10==0 else 38 if i%5==0 else 20; c='#e8381b' if i>=50 else '#e9e4d8'; d.line((cx+math.cos(a)*q,cy+math.sin(a)*q,cx+math.cos(a)*(q-l),cy+math.sin(a)*(q-l)),fill=c,width=9 if i%10==0 else 4)
    if i%10==0: d.text((cx+math.cos(a)*(q-112),cy+math.sin(a)*(q-112)),str(i),font=F('din',72),fill=c,anchor='mm')
a=math.radians(135+60*4.5-5); d.line((cx-math.cos(a)*70,cy-math.sin(a)*70,cx+math.cos(a)*350,cy+math.sin(a)*350),fill='#e8381b',width=16); d.ellipse((cx-46,cy-46,cx+46,cy+46),fill='#e8381b'); d.text((cx,cy+215),'SECONDS',font=F('din',70),fill='#e9e4d8',anchor='mm')
d.text((600,1375),'GONE IN',font=F('imp',120),fill='#e9e4d8',anchor='mm'); d.text((600,1525),'60 SECONDS',font=F('imp',196),fill='#e8381b',anchor='mm'); B.save('art/p_gone.png')
# Queens sign and rap print
B=Image.new('RGB',(2000,620),'#0c0c0d'); d=ImageDraw.Draw(B); d.rectangle((0,46,2000,60),fill='#f4f2ec'); d.text((90,330),'Queens',font=F('hn',290,1),fill='#f6f4ef',anchor='lm')
for i,(t,c,k) in enumerate((('7','#b5359b','#fff'),('E','#0a59c4','#fff'),('F','#f26a1b','#fff'),('J','#9a6330','#fff'))): X=1290+i*186; d.ellipse((X-80,250,X+80,410),fill=c); d.text((X,331),t,font=F('hn',122,1),fill=k,anchor='mm')
B.save('art/p_queens.png')
B=Image.new('RGB',(1200,1700),'#f2b705'); d=ImageDraw.Draw(B); y=90
for t in ('BIGGIE','EMINEM','MOBB DEEP','RUN-DMC','LL COOL J','LOST BOYZ'):
    s=400; f=F('imp',s); s=int(s*1040/f.getlength(t)); s=min(s,300); f=F('imp',s); b=f.getbbox(t); d.text((600,y-b[1]),t,font=f,fill='#111',anchor='ma') if 0 else d.text((600-(b[2]-b[0])/2-b[0],y-b[1]),t,font=f,fill='#111'); y+=b[3]-b[1]+30
print('rap',y); Z=B.crop((0,0,1200,y+60)); B=Z.resize((1200,1560)); C=Image.new('RGB',(1200,1700),'#f2b705'); C.paste(B,(0,0)); d=ImageDraw.Draw(C); d.rectangle((80,1570,1120,1576),fill='#111'); d.text((82,1600),'NEW YORK TO DETROIT',font=F('din',56),fill='#111'); d.text((1118,1600),'ON REPEAT',font=F('din',56),fill='#111',anchor='ra'); C.save('art/p_rap.png')
# pennants
def pennant(t,bg,fg,out):
    B=Image.new('RGBA',(1500,560),(0,0,0,0)); d=ImageDraw.Draw(B); d.polygon([(0,0),(1500,280),(0,560)],fill=bg); d.rectangle((0,0,60,560),fill=fg); s=250; f=F('imp',s); L=Image.new('RGBA',(1200,400),(0,0,0,0)); e=ImageDraw.Draw(L); e.text((0,200),t,font=f,fill=fg,anchor='lm'); L=L.crop(L.getbbox()); w=min(1000,L.width); L=L.resize((w,260)); a=np.asarray(L).copy(); o=np.zeros_like(a)
    for x in range(w): k=1-.55*x/1200; h=int(260*k); c=cv2.resize(a[:,x:x+1],(1,h),interpolation=cv2.INTER_AREA).reshape(h,1,4); y=(260-h)//2; o[y:y+h,x:x+1]=c
    L=Image.fromarray(o); B.paste(L,(110,150),L); B.save(out)
pennant('METS','#0a2f87','#ff5a12','art/pen_mets.png'); pennant('KNICKS','#f5651d','#0b4fa0','art/pen_knicks.png')
# record sleeves
P=['#d8432a','#113a5d','#e8b53a','#1b1b1d','#f0e9db','#2f7d5b','#7a3b8f','#c96b3c','#9fb7c9']
for i in range(12):
    B=Image.new('RGB',(400,400),P[i%9]); d=ImageDraw.Draw(B); c=P[(i*4+3)%9] if P[(i*4+3)%9]!=P[i%9] else '#fff'; k=i%6
    if k==0: [d.ellipse((200-r,200-r,200+r,200+r),outline=c,width=14) for r in range(30,190,34)]
    elif k==1: [d.rectangle((40+j*54,360-abs(math.sin(j*1.3+i))*260,78+j*54,360),fill=c) for j in range(6)]
    elif k==2: d.polygon([(0,400),(400,0),(400,400)],fill=c); d.ellipse((60,60,180,180),fill=P[(i+5)%9])
    elif k==3: d.text((200,200),random.choice(['NY','QNS','718','BK','95']),font=F('imp',230),fill=c,anchor='mm')
    elif k==4: [d.line((0,j*28,400,j*28+90),fill=c,width=12) for j in range(-4,16)]
    else: d.rectangle((70,70,330,330),fill=c); d.ellipse((120,120,280,280),fill=P[i%9])
    B.save(f'art/lp{i}.png')
# branding board
B=Image.new('RGB',(2000,1400),'#c69c6d'); n=np.random.normal(0,16,(1400,2000,1)); B=Image.fromarray(np.clip(np.asarray(B)+n,0,255).astype('uint8'))
for f,x,y,w,r in (('vcb1',60,60,760,-2),('sky2',880,50,560,3),('ack2',1480,80,460,-3),('phancy1',90,560,560,2),('sky1',720,470,640,-1),('ack1',1420,480,520,2),('vcb3',110,960,560,-3),('dm1',740,900,580,2),('trix4',1390,880,560,-2)):
    i=Image.open(f'../../img/work/{f}.webp').convert('RGB'); i=i.resize((w,int(w*i.height/i.width))); c=Image.new('RGBA',(i.width+24,i.height+24),'#fbfaf6'); c.paste(i,(12,12)); c=c.rotate(r,expand=True,resample=Image.BICUBIC); s=Image.new('L',(c.width+40,c.height+40)); s.paste(c.split()[3].point(lambda v:v//2),(24,28)); B.paste((60,40,20),(x-10,y-10),s.filter(ImageFilter.GaussianBlur(9))); B.paste(c,(x,y),c); ImageDraw.Draw(B).ellipse((x+c.width//2-11,y+8,x+c.width//2+11,y+30),fill=random.choice(['#d8321f','#1f66d8','#f2c21a']))
B.save('art/board.png')
# skylines, cropped so the waterline sits at the same height in all four
def sky(src,wl,out,tone=None):
    a=Image.open(f'ny/{src}.jpg').convert('RGB'); W=a.width; h=W//2; y=int(min(max(0,wl*a.height-.62*h),a.height-h)); a=a.crop((0,y,W,y+h)).resize((4096,2048),Image.LANCZOS)
    if tone: a=tone(a)
    a.save(out); print(out,round((wl*Image.open(f'ny/{src}.jpg').height-y)/h,3))
def dawn(a):
    x=np.asarray(a).astype('float32')/255; g=np.linspace(0,1,2048)[:,None,None]; x=x*.86+.07; x*=np.array([1.10,.97,.88])*(g<2)*1.0; hz=np.exp(-((g-.5)/.22)**2); x=1-(1-x)*(1-hz*np.array([.42,.25,.14])*.75); return Image.fromarray((np.clip(x,0,1)*255).astype('uint8'))
sky('morning',.54,'art/sky_day.png'); sky('morning',.54,'art/sky_morning.png',dawn); sky('sunset',.67,'art/sky_sunset.png'); sky('night',.69,'art/sky_night.png')
