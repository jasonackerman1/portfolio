# What the monitors, the TV and the old set are showing.
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W='../../img/work/'; F=lambda s,i=1:ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',s,index=i)
B=Image.new('RGB',(1900,800),'#0d0e11'); d=ImageDraw.Draw(B); d.rectangle((0,0,1900,64),fill='#17191e'); [d.ellipse((24+i*30,24,40+i*30,40),fill=c) for i,c in enumerate(('#ff5f57','#febc2e','#28c840'))]
for i,n in enumerate(('vcb1','sky2','ack2','phancy1','sky1','ack1','vcb3','tees2')): im=Image.open(W+n+'.webp').convert('RGB').resize((446,251)); B.paste(im.crop((0,0,446,251)),(40+i%4*462,110+i//4*340)); d.rectangle((40+i%4*462,372+i//4*340,240+i%4*462,384+i//4*340),fill='#33373f')
B.save('art/scr_brand.png')
B=Image.new('RGB',(720,1270),'#f3e7cf'); i=Image.open('../src/room/headsup-logo.webp').convert('RGBA'); i.thumbnail((600,300)); B.paste(i,((720-i.width)//2,90),i); i=Image.open('../src/room/skip.webp').convert('RGBA'); i=i.resize((int(i.width*1.45),int(i.height*1.45))); B.paste(i,((720-i.width)//2,370),i); d=ImageDraw.Draw(B); d.rounded_rectangle((90,1100,630,1200),50,fill='#c8202f'); d.text((360,1150),'PLAY BALL',font=F(44),fill='white',anchor='mm'); B.save('art/scr_apps.png')
Image.open('art/reel.jpg').convert('RGB').resize((1280,720)).save('art/scr_tv.png')
B=Image.new('RGB',(512,400),'#5c94fc'); d=ImageDraw.Draw(B) # an 8-bit style scene, drawn here
def px(x,y,w,h,c): d.rectangle((x,y,x+w-1,y+h-1),fill=c)
for x in range(0,512,32): px(x,336,32,64,'#c84c0c'); px(x,336,30,2,'#fcbcb0'); px(x+14,352,2,48,'#000'); px(x,366,32,2,'#000')
for x,y in ((60,70),(300,48),(410,110)): px(x,y,80,18,'#fff'); px(x+16,y-14,48,16,'#fff')
for x in (176,208,240,272): px(x,206,30,30,'#c84c0c' if x!=240 else '#fc9838'); px(x,206,30,2,'#fcbcb0')
px(384,256,64,80,'#00a800'); px(376,256,80,26,'#80d010'); px(376,256,8,26,'#00a800'); d.text((20,14),'SCORE 007180   x13   WORLD 7-18',font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',20,index=1),fill='#fff')
for y in range(0,400,4): d.line((0,y,512,y),fill=None)
B.save('art/scr_mario.png')
i=Image.open('design/deadmaus.png').split()[3]; i=i.crop(i.getbbox()); o=Image.new('RGBA',i.size,(235,235,230,0)); o.putalpha(i); o.thumbnail((500,500)); o.save('art/maus_w.png')
