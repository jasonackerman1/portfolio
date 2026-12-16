# Signs, stickers and labels for the three entrance mock-ups. Run from _work: python ../doorart.py
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2,os
os.makedirs('art/door',exist_ok=True); F=lambda n,s:ImageFont.truetype(n if '/' in n else f'fonts/{n}.ttf',s); HV='/System/Library/Fonts/HelveticaNeue.ttc'; HB=lambda s:ImageFont.truetype(HV,s,index=1)
for n in ('stk-deadmaus','stk-mt','stk-mindblown'):
    i=Image.open(f'../../img/shop/{n}.webp').convert('RGBA'); i.crop(i.getbbox()).save(f'art/door/{n}.png')
L=Image.open('../../img/logo.png').convert('RGBA'); L=L.crop(L.getbbox())
def fitted(i,w): return i.resize((w,int(i.height*w/i.width)),Image.LANCZOS)
# buzzer: four names, one lit
B=Image.new('RGB',(600,1000),(52,52,55)); d=ImageDraw.Draw(B)
for x in range(0,600): 
    v=52+int(6*np.sin(x*.7)+4*np.sin(x*2.3)); d.line((x,0,x,1000),fill=(v,v,v+2))
for y in range(60,330,26): [d.ellipse((x,y,x+10,y+10),fill=(12,12,12)) for x in range(130,470,26)]
for i,(n,lit) in enumerate((('5   JAYACK',1),('4',0),('3',0),('2',0))):
    y=400+i*140; d.rounded_rectangle((50,y,420,y+96),8,fill=(196,255,90) if lit else (168,163,146)); d.text((76,y+48),n,font=HB(54),fill=(10,14,4) if lit else (60,56,48),anchor='lm'); d.ellipse((462,y+8,542,y+88),fill=(20,20,22),outline=(150,150,155),width=6); d.ellipse((480,y+26,524,y+70),fill=(170,255,60) if lit else (110,110,112))
B.save('art/door/buzzer.png'); E_=np.asarray(B).astype(int); m=(E_[...,1]>200)&(E_[...,1]-E_[...,2]>80); Image.fromarray((np.asarray(B)*m[...,None]).astype('uint8')).save('art/door/buzzer_lit.png')
S=Image.new('RGB',(900,220),(0,92,58)); d=ImageDraw.Draw(S); d.rounded_rectangle((8,8,892,212),14,outline='white',width=7); d.text((450,112),'WATER ST',font=HB(140),fill='white',anchor='mm'); S.save('art/door/street.png')
# marker tags for a steel door
T=Image.new('RGBA',(1150,2350),(0,0,0,0)); d=ImageDraw.Draw(T)
def tag(t,x,y,s,c,r,f='SedgwickAveDisplay-Regular'):
    q=Image.new('RGBA',(int(F(f,s).getlength(t))+s,s*2),(0,0,0,0)); ImageDraw.Draw(q).text((q.width/2,s),t,font=F(f,s),fill=c,anchor='mm'); q=q.rotate(r,Image.BICUBIC,expand=True); T.alpha_composite(q,(max(0,int(x-q.width/2)),max(0,int(y-q.height/2))))
for a in (('JAYACK',560,1010,250,(236,232,220,235),9),('718',250,1800,210,(150,214,36,235),-12,'PermanentMarker-Regular'),('Queens',820,1880,170,(236,232,220,220),14),('self made',420,2040,120,(214,62,104,220),-5),('est. 1982' if 0 else 'MT',880,1500,190,(150,214,36,220),-10),('7 train',830,2060,100,(226,164,44,220),6,'RockSalt-Regular')): tag(*a)
m=fitted(Image.open('design/deadmaus.png').convert('RGBA').crop(Image.open('design/deadmaus.png').getbbox()),300); w=Image.new('RGBA',m.size,(150,214,36,235)); w.putalpha(m.split()[3]); T.alpha_composite(w.rotate(-8,Image.BICUBIC,expand=True),(90,1440)); T.save('art/door/tags.png')
# elevator: floor dial, control panel, gate warning
D=Image.new('RGB',(1600,820),(26,25,23)); d=ImageDraw.Draw(D); d.pieslice((60,60,1540,1540),180,360,fill=(206,178,112),outline=(90,70,30),width=14); d.pieslice((170,170,1430,1430),180,360,fill=(20,19,18))
for i,t in enumerate(('1','2','3','4','5')):
    a=np.radians(180-18-i*36); x,y=800+515*np.cos(a),800-515*np.sin(a); d.text((x,y),t,font=HB(150),fill=(150,255,50) if t=='5' else (226,208,160),anchor='mm')
a=np.radians(18); d.line((800,800,800+640*np.cos(a),800-640*np.sin(a)),fill=(222,70,40),width=16); d.ellipse((740,740,860,860),fill=(206,178,112)); D.save('art/door/dial.png')
P=Image.new('RGB',(500,1100),(70,70,72)); d=ImageDraw.Draw(P)
for i,(n,lab,on) in enumerate((('5','JAYACK',1),('4','',0),('3','',0),('2','',0),('1','STREET',0))):
    y=60+i*200; d.ellipse((50,y,200,y+150),fill=(170,255,60) if on else (34,34,36),outline=(170,170,172),width=10); d.text((125,y+75),n,font=HB(84),fill=(10,14,4) if on else (210,208,200),anchor='mm'); d.text((240,y+75),lab,font=HB(50),fill='white',anchor='lm')
P.save('art/door/panel.png')
Z=Image.new('RGB',(1600,100),(224,170,20)); d=ImageDraw.Draw(Z); [d.polygon([(x,100),(x+60,100),(x+160,0),(x+100,0)],fill=(16,16,16)) for x in range(-200,1700,130)]; Z.save('art/door/hazard.png')
# shop neon
for t,f,n in (('Records','SedgwickAveDisplay-Regular','records'),):
    q=Image.new('RGBA',(2400,900),(0,0,0,0)); ImageDraw.Draw(q).text((1200,450),t,font=F(f,620),fill=(255,255,255,255),anchor='mm'); q.crop(q.getbbox()).save(f'art/door/{n}.png')
# what you see through the hidden door: the loft, taken from the finished 360 picture
pano=np.asarray(Image.open('out/p_night.png').convert('RGB')); ph,pw=pano.shape[:2]; W,H=1000,1800; fx=W/2/np.tan(np.radians(27)); x,y=np.meshgrid(np.arange(W)-W/2+.5,np.arange(H)-H/2+.5); yaw=np.radians(-4); lon=np.arctan2(x,fx)+yaw; lat=np.arctan2(-y,np.hypot(x,fx))-.10
Image.fromarray(cv2.remap(pano,((lon/(2*np.pi)+.5)*pw).astype('float32'),((.5-lat/np.pi)*ph).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)).save('art/door/peek.png')
