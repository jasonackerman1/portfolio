# Spray paint layer for the south wall (14 x 5.2 m, left edge = east corner)
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageFont
import numpy as np,random,re
R='../src/'; random.seed(4); np.random.seed(4); ART=open('../art.py').read()
a=ART.index('# stencils from'); b=ART.index('# paint layer'); exec(ART[a:b])
PX=300; WW,HH=int(14*PX),int(5.2*PX); P=Image.new('RGBA',(WW,HH),(0,0,0,0)); a=ART.index('def spray('); b=ART.index('for x,z,w,c in [(4.1'); exec(ART[a:b])
for x,z,w,c in [(5.1,2.4,3.6,(20,150,170)),(7.6,2.7,3.4,(235,60,110)),(6.4,3.6,4.0,(250,170,30))]: spray(blob,x,z,w,c,.75,0)
spray(hater,8.75,3.35,1.75,(18,18,22),.95,.2,14); spray(burger,3.4,3.95,1.15,(18,18,22),.9,.18,6); spray(self_,11.4,4.35,1.9,(235,80,40),.9,.2,6)
spray(mt,6.47,2.75,2.45,(12,14,12),1,.2,0); spray(mt,6.38,2.82,2.36,(140,215,20),1,.3,24)
P.save('art/southpaint.png'); burger.resize((burger.width*2,burger.height*2),Image.LANCZOS).save('art/burger.png')
s0=ART.index('# code screen'); exec(ART[s0:ART.index("for n,i in [('mb1'")].replace('../js/studio.js','../../js/studio.js'))
