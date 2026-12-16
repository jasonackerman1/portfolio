# Turns loft7.py into loft8.py (round 8). Run from _work: python ../make8.py
s=open('../loft7.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
def line(start,new):
    """replace the whole line that starts with `start`"""
    global s
    i=s.index('\n'+start)+1; j=s.index('\n',i); s=s[:i]+new+s[j:]
r("# Round 7. Made by make7.py. Run from _work:  python ../loft7.py tod=night w=2400 s=40 o=r7","# Round 8. Made by make8.py. Run from _work:  python ../loft8.py tod=night w=2400 s=40 o=r8")
# back wall: Rob Anderson's mural, lit white so its colors stay true; the subway sign hangs on the bare part
r("'art/queens4.png'","'art/wall8.png'")
r("led(frame('S',0,H-.15,.26),7.2,col=GREEN,s=7,power=30,to=(0,1,-.5))","led(frame('S',0,H-.15,.26),7.2,col=(1,.84,.66),s=5,power=16,to=(0,1,-.5))")
r("Q=frame('S',2.62,2.66,.20)","Q=frame('S',3.13,2.50,.20)"); r("box(Q,1.42,.06,.44,BLACK","box(Q,1.22,.06,.38,BLACK"); r("z=-.22,bev=.005); quad(Q,1.38,.4278","z=-.19,bev=.005); quad(Q,1.18,.3658"); r("Vector((x,0,.22)),Q@Vector((x,0,.60))","Vector((x,0,.19)),Q@Vector((x,0,.78))")
# the touchscreen kiosk is gone; The Way I Am hangs there instead
i=s.index("KX,KY=3.02,2.62"); j=s.index("# ======================= EAST: TV"); s=s[:i]+"""for i,(u,z) in enumerate(((-.64,2.22),(0,2.22),(.64,2.22),(-.32,1.70),(.32,1.70))): framed(frame('N',2.86+u,z,.032),.50,.50*347/517,picture(WORK+f'way{i+1}.webp',.55,0,glow=.05),.014,.045,BLACK,.025)
GL=flat('gloss',(.010,.010,.012),.05)
for x in (2.45,3.25): track((x,1.55,TZ),(x,Y1,1.95),24,(1,.90,.78),58)
"""+s[j:]
# one big screen, with a long low console and the AMG GT R on a lit stand
line("TVY=.55;","""TVY,TVZ,TVW=1.33,1.64,2.90; TVH=TVW*9/16; M=frame('E',-TVY,TVZ,.05); box(M,TVW+.03,.04,TVH+.03,PLASTIC,z=-TVH/2-.015,bev=.004); quad(M,TVW,TVH,screen('art/scr_tv.png',1.05),y=-.0205); print('TV',[round(v,4) for v in M@Vector((0,-.024,0))]); TVL and area((X1-.12,TVY,TVZ),(0,TVY,1.1),TVW,TVH,64,(.86,.92,1)); led(frame('E',-TVY,TVZ+TVH/2+.03,.03),TVW-.2,s=4,power=10,to=(0,.5,1)); led(frame('E',-TVY,TVZ-TVH/2-.03,.03),TVW-.2,s=4,power=8,to=(0,.5,-1))""")
line("box(at(X1-.21,TVY,0,-90),1.9","""CX=X1-.28; CB_=at(CX,TVY,0,-90); box(CB_,TVW,.50,.30,WALD,z=.12,bev=.005,uvs=1.0); [box(CB_,TVW/4-.03,.01,.24,flat('dr2',(.014,.014,.016),.4),(k-1.5)*(TVW/4-.005),-.254,.15,bev=.002) for k in range(4)]; led(at(CX+.1,TVY,0,-90),TVW-.1,z=.09,s=5,power=7)
CARY=2.22; P_=at(CX-.01,CARY,.42,-90); box(P_,.80,.44,.035,GL,bev=.004); box(P_,.806,.446,.008,emit('rim',(.9,.95,1),5),z=.010,bev=0); fit('amggt',at(CX-.01,CARY,.455,float(arg.get('car',-72))),.70,0); spot((2.3,1.5,2.6),(CX,CARY,.5),26,(.95,.97,1),26,.03); area((CX-.5,CARY,1.0),(CX,CARY,.5),.7,.15,3,(.95,.97,1)); print('CAR',CX,CARY)""")
line("fit('batmobile'","""standee('pop0',CX,TVY-.98,.42,h=.15); standee('funko_71PBQnNpfuL',CX,TVY-1.24,.42,h=.17); on('potted_plant_04',CX+.02,TVY-.62,0,s=.8,below=.7)""")
i=s.index("for i in range(5): framed(frame('E'"); j=s.index("# lit shelving: caps"); s=s[:i]+s[j:]
r("led(J,SW,y=-.02,z=top+.01","fit('batmobile',J@Matrix.Translation((.1,-.17,top))@Matrix.Rotation(rad(-8),4,'Z'),.46,0); led(J,SW,y=-.02,z=top+.01")
r("put('spray_paint_bottles',at(CTX+.22,CTY-.16,tz,30),s=.9); ","")
open('../loft8.py','w').write(s); print('loft8.py written')
