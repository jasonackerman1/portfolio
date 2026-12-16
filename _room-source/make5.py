# Turns loft4.py into loft5.py (round 5: fewer things, more air). Run from _work: python ../make5.py
s=open('../loft4.py').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i+1); s=s[:i]+new+s[j:]
def r(a,b):
    global s
    assert a in s,a[:90]; s=s.replace(a,b)
r("# Round 4: the small dark loft. Run from _work:  python ../loft4.py tod=night w=2400 s=40 o=r4","# Round 5: the small dark loft with more air. Made by make5.py. Run from _work:  python ../loft5.py tod=night w=2400 s=40 o=r5")
r("'art/queens.png'","'art/queens2.png'"); r("slats('N',X0+.01,X1-.01); slats('E',-Y1+.03,-2.24); slats('W',2.06,Y1-.02)","slats('N',X0+.01,X1-.01)")
r("for u in (-3.42,-1.83,1.83):","for u in (-1.80,1.80):")
# pegboard: bigger, fewer things, more room around each
cut("PX_,PZ,PW,PH=-2.63","for i in range(int(PW/.04)-1):","PX_,PZ,PW,PH=-2.84,1.64,1.84,1.26; M=frame('N',PX_,PZ,.045); box(M,PW,.02,PH,flat('peg',(.060,.062,.066),.55),z=-PH/2,bev=.003); hv=[];hf=[]\n")
cut("pin('glove',-.38","led(frame('N',PX_,PZ+PH/2+.05","""pin('glove',-.42,.34,.60,-4); pin('gameboy',.24,.33,.20); pin('gba',.64,.36,.31,3)
pin('nes',-.60,-.08,.34); pin('n64',-.10,-.06,.31); fit('snespad',M@Matrix.Translation((.50,-.035,-.06)),.66,0,None,0,90,'back')
fit('xbox360',M@Matrix.Translation((-.60,-.06,-.40)),.27,0,None,0,0,'back'); fit('ds',M@Matrix.Translation((-.14,-.05,-.41)),.24,0,None,0,0,'back')
box(M,.72,.11,.018,WALD,.46,-.065,-.50)
for i,u in enumerate((.22,.42)): fit('sonic',M@Matrix.Translation((u,-.075,-.482)),.15,0)
q=M@Vector((.67,-.08,-.482)); standee('car1',q.x,q.y,q.z,w=.15)
""")
r("1.4,s=7,power=24,to=(0,.16,-1)","1.8,s=7,power=30,to=(0,.16,-1)")
r("contours('design/deadmaus.png',.62,eps=3.5)","contours('design/deadmaus.png',.58,eps=3.5)"); r("Q=frame('N',PX_,2.68,.085)","Q=frame('N',PX_,2.74,.085)"); r("area((PX_,Y1-.2,2.68),(PX_,Y1,2.66)","area((PX_,Y1-.2,2.74),(PX_,Y1,2.72)")
# the old TV: square to the wall, picture fitted to the curve of the glass
cut("cx,cy=-2.63,3.18","fit('megadrive'","""cx,cy=-2.84,3.18; box(at(cx,cy),1.70,.46,.40,WALD,z=.10,bev=.005,uvs=1.0); [box(at(cx,cy),.55,.01,.34,flat('dr',(.014,.014,.016),.4),x,-.234,.13,bev=.002) for x in (-.565,0,.565)]; led(at(cx,cy),1.65,y=.1,z=.07,s=5,power=5,col=GREEN)
CT=at(cx-.12,cy-.01,.50,0); put('Television_01',CT); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); NX,NZ_=26,20; SX0,SX1,SZ0,SZ1=-.252,.098,.098,.372; gv=[];gf=[];gu=[]
for j in range(NZ_+1):
    for i in range(NX+1):
        x=SX0+(SX1-SX0)*i/NX; z=SZ0+(SZ1-SZ0)*j/NZ_; hit=S.ray_cast(dg,CT@Vector((x,-.6,z)),CT.to_3x3()@Vector((0,1,0))); y=(CT.inverted()@hit[1]).y if hit[0] else -.19; gv.append((x,y-.0025,z))
for j in range(NZ_):
    for i in range(NX): k=j*(NX+1)+i; gf.append((k,k+1,k+NX+2,k+NX+1)); gu+=[(a/NX,b/NZ_) for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
tm,tt,tb_=nodes('crt'); tn_=tx(tt,'art/scr_mario.png'); tt.links.new(tn_.outputs[0],tb_.inputs['Emission Color']); tt.links.new(tn_.outputs[1],tb_.inputs['Alpha']); inp(tb_,Base_Color=(.01,.01,.01,1),Emission_Strength=1.1,Roughness=.12); smooth(obj('crt',gv,gf,tm,gu,CT)); print('CRT depth',min(v[1] for v in gv),max(v[1] for v in gv))
""")
r("fit('megadrive',at(cx+.33,cy-.06,.50,-6),.30,0)","fit('megadrive',at(cx+.50,cy-.04,.50,0),.30,0)"); r("on('gamepad',cx+.62,cy-.10,60,s=.55,below=1.4)","None")
r("poster(frame('N',2.30,1.78,.03),'p_oldskool',.50); track((1.6,1.55,TZ),(2.3,3.4,1.75),22,(1,.92,.8),40)","None"); r("poster(frame('E',.70,1.45,.012),'p_nyc',.56)","None")
r("standee('pop1',X1-.24,TVY+.80,.48,h=.14); ","")
# sneaker wall
cut("SY=-2.12; SW=1.86","# ======================= SOUTH-EAST","""SY=-1.86; SW=2.02; J=frame('E',-SY,0,0); RH=.43; B0=.74; NR=3; top=B0+NR*RH; box(J,SW,.015,top-.30,flat('jb',(.016,.016,.018),.6),0,-.008,.30)
for x in (-SW/2,SW/2): box(J,.026,.36,top-.28,WALD,x,-.18,.30)
for i in range(NR+1): box(J,SW,.36,.024,WALD,0,-.18,B0+i*RH-.024,bev=.002)
box(J,SW,.36,.024,WALD,0,-.18,.30); [box(J,SW/3-.02,.012,B0-.37,flat('cab',(.016,.016,.018),.38),(k-1)*(SW/3-.006),-.352,.335,bev=.002) for k in range(3)]
for i in range(1,NR+1): led(J,SW-.06,y=-.335,z=B0+i*RH-.034,col=WARM,s=7,power=6.5,to=(0,.35,-1),th=.006)
led(J,SW,y=-.02,z=top+.01,col=GREEN,s=6,power=7,to=(0,-.2,1)); led(J,SW-.05,y=-.10,z=.285,col=GREEN,s=6,power=6)
SNK=sorted(glob.glob('cut/sneak_*.png')); ac,tn,b_=nodes('acrylic'); inp(b_,Base_Color=(.9,.95,1,1),Roughness=.03,Alpha=.02,Specular_IOR_Level=.25)
for i in range(15):
    row,c_=NR-1-i//5,i%5; q=J@Vector((-.784+c_*.392,-.185,B0+row*RH)); CB=at(q.x,q.y,q.z,-90)
    for (x,y,z,w,d,h) in ((0,0,0,.37,.31,.006),(0,0,.262,.37,.31,.005),(-.1825,0,0,.005,.31,.265),(.1825,0,0,.005,.31,.265),(-.185,-.155,0,.004,.004,.265),(.185,-.155,0,.004,.004,.265),(0,-.155,.263,.37,.004,.004)): box(CB,w,d,h,ac if (z or y or x) else flat('cb',(.02,.02,.022),.3),x,y,z,bev=0)
    if i<len(SNK): n=os.path.basename(SNK[i])[:-4]; standee(n,q.x-.02,q.y,q.z+.008,w=.315,glow=.16,rough=.6)
    else: standee('pop2',q.x-.02,q.y,q.z+.008,h=.21,glow=.12)
track((2.0,-1.1,TZ),(X1,SY,1.3),30,(1,.9,.78),60)
def fold(x,y,z,r,n,cols):
    for k in range(n): box(at(x+random.uniform(-.004,.004),y,z+k*.026,r+random.uniform(-1.5,1.5)),.25,.29,.027,fabric(cols[k//2%len(cols)]),bev=.012,seg=4)
""")
# the store: one table, two mannequins behind it, a rack on each side
cut("mq(1.12,-2.72,'deadmaus',6)","for u in (-2.6,-1.0,.8,2.6): track","""STX=1.28; mq(STX-.36,-2.74,'deadmaus',3); mq(STX+.40,-2.74,'splatmaus',-3)
barrack(.02,-2.52,look(.02,-2.52),[('deadmeat',4),('selfmade',4)],length=.62); barrack(2.62,-2.62,look(2.62,-2.62),[('think',4),('haterhater',4)],length=.62)
ty=-2.02; tb=at(STX,ty,0,180); box(tb,1.10,.42,.035,WALD,z=.62,bev=.004,uvs=1.0); box(tb,1.10,.42,.03,WALD,z=.16,bev=.004); [box(tb,.03,.40,.62,BLACK,x,0,0) for x in (-.535,.535)]; led(tb,1.04,y=-.18,z=.612,col=WARM,s=6,power=5)
for x,k,cc in ((-.34,6,[BK]),(0,6,[(.42,.02,.025)]),(.34,6,[(.07,.072,.078)])): q=tb@Vector((x,.02,.655)); fold(q.x,q.y,q.z,180,k,cc)
for x,c_ in ((-.34,BK),(0,(.17,.34,.02)),(.34,BK)): q=tb@Vector((x,0,.19)); P_=at(q.x,q.y,q.z,180); capon(P_,c_,size=.18); quad(P_@Matrix.Translation((0,-.0855,.0905))@Matrix.Rotation(rad(-24),4,'X'),.056,.056,picture('art/maus_w.png',.8,0,True))
for p,to,e in (((STX-.4,-1.2,TZ),(STX-.36,-2.74,1.2),40),((STX+.4,-1.2,TZ),(STX+.4,-2.74,1.2),40),((0,-1.2,TZ),(.02,-2.5,1.1),32),((2.4,-1.2,TZ),(2.62,-2.6,1.1),32),((STX,-.6,TZ),(STX,ty,.4),24)): track(p,to,e,(1,.9,.78),46)
""")
# DJ corner: tight to the wall, less on the floor
r("hx,hy=-2.30,-2.93; B=at(hx,hy,0,180); KW=2.15;","hx,hy=-2.66,-3.06; B=at(hx,hy,0,180); KW=1.90;"); r("for dx in (-.92,.92)]","for dx in (-.80,.80)]"); r("for dx in (-.50,.50): fit('technics',at(hx+dx,hy+.02,.89,180),.45,0)","for dx in (-.43,.43): fit('technics',at(hx+dx,hy+.02,.89,180),.42,0)"); r("fit('soundcraft',at(hx,hy+.02,.89,180),.33,0)","fit('soundcraft',at(hx,hy+.02,.89,180),.30,0)"); r("hy-.02,.89,180-(14 if dx<0 else -14),.40)","hy-.02,.89,180-(14 if dx<0 else -14),.36)")
r("for x,y,r in ((-1.35,-2.25,158),(-1.78,-2.28,172)): records(x,y,r)","records(-1.42,-2.72,176)")
cut("for n,u,z,w,r in (('p_runepmd'","track((-2.6,-1.35,TZ),(X0,-2.35,1.8)","""# names wall, with show posters slapped over it
NW=1.80; i_=image('art/names_wall.png'); NH=NW*i_.size[1]/i_.size[0]; ZT=3.17; wq=frame('W',Y0+NW/2,0,.003); quad(wq,NW,ZT-.12,picture('art/names_wall.png',.8,0),z=(ZT+.12)/2)
def slap(n,u,z,w,rot,d):
    \"\"\"a paper poster stuck up by hand: tilted, with lifted corners and tape\"\"\"
    i=image(CUT+n+'.png'); h=w*i.size[1]/i.size[0]; M_=frame('W',u,z,.006+d)@Matrix.Rotation(rad(rot),4,'Y'); N=14; v=[];f=[];uv=[]
    for j in range(N+1):
        for k in range(N+1):
            x,y=k/N-.5,j/N-.5; c=max(0,abs(x)+abs(y)-.78)/.22; v.append((x*w,-.0015-.022*c*c*(1 if (x*y>0)==(rot>0) else .35)-.0022*noise.noise(Vector((x*5+u,y*5,z))),y*h))
    for j in range(N):
        for k in range(N): a=j*(N+1)+k; f.append((a,a+1,a+N+2,a+N+1)); uv+=[(p/N,q/N) for p,q in ((k,j),(k+1,j),(k+1,j+1),(k,j+1))]
    smooth(obj('slap',v,f,picture(CUT+n+'.png',.75,0,False,.03),uv,M_))
    for sx in (-1,1): quad(M_@Matrix.Translation((sx*w*.43,-.004,h*.485))@Matrix.Rotation(rad(sx*38+random.uniform(-9,9)),4,'Y'),.10,.034,flat('tape',(.46,.44,.38),.55))
slap('p_beastie',Y0+.50,1.80,.50,-4.5,.000); slap('p_dilla',Y0+1.18,1.93,.54,3.5,.004); slap('p_runepmd',Y0+.92,1.28,.46,-2,.010)
Q=frame('W',2.55,2.55,.05); box(Q,1.38,.05,.43,BLACK,z=-.215,bev=.005); quad(Q,1.35,.4185,screen('art/p_queens.png',.9,False),y=-.026); led(frame('W',2.55,2.80,.07),1.3,s=5,power=5,to=(0,.4,-1))
""")
r("fit('monstera',at(-3.50,-1.40,0,40),.80,2); put('potted_plant_02',at(3.45,1.72,0,0),s=.95); put('potted_plant_01',at(3.42,-3.0,0,60),s=.9); ","fit('monstera',at(3.42,1.66,0,200),1.05,2); ")
r("standee('funko_images',X0+.12,-.22,WS,h=.15); ",""); r("skate(.95,-.95,62)","None")
open('../loft5.py','w').write(s); print('loft5.py written')
