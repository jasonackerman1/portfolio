# Round 4: the small dark loft. Run from _work:  python ../loft4.py tod=night w=2400 s=40 o=r4
import ast,sys,re,glob
L3=open('../loft.py').read(); HD=L3[:L3.index('\n# ======================= shell')]
HD=HD.replace("X0,X1,Y0,Y1,H=-7.0,7.0,-6.0,6.0,5.2","X0,X1,Y0,Y1,H=-3.9,3.9,-3.3,3.5,3.4"); a=HD.index('T=dict( # sky'); b=HD.index('LAMP=T['); HD=HD[:a]+"""T=dict( # sky strength, light through the window (W, color), sun, lamps, room fill, exposure
 morning=dict(sky=1.0,win=(95,(1,.80,.68)),sun=None,lamp=.80,fill=44,ex=.55),
 day=dict(sky=1.25,win=(170,(.82,.91,1)),sun=None,lamp=.72,fill=58,ex=.45),
 sunset=dict(sky=1.1,win=(60,(1,.55,.34)),sun=(4.2,(1,.45,.16),9,-12),lamp=.92,fill=34,ex=.70),
 night=dict(sky=1.25,win=(14,(.40,.50,1)),sun=None,lamp=1.15,fill=30,ex=.80))[TOD]
"""+HD[b:].replace("NK=T['neon']","NK=1.0"); exec(HD); exec(open('../wear.py').read())
pull('../loft.py',['plaster','wall','hook','glowbox','mac1'])
GREEN=(.30,1,.05); WARM=(1,.60,.27); CUT='cut/'
# ---------- helpers ----------
def led(M,w,x=0,y=0,z=0,col=WARM,s=9,power=0,to=(0,0,-1),th=.008):
    """a light strip along local x, with the light it throws"""
    box(M,w,th,th,emit('led',col,s),x,y,z,bev=0)
    if power:
        p=M@Vector((x,y,z)); d=(M.to_3x3()@Vector(to)).normalized(); l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=.03; l.energy=power; l.color=col; o=bpy.data.objects.new('l',l); C.objects.link(o); R=d.to_track_quat('-Z','Y').to_matrix().to_4x4(); ax=(M.to_3x3()@Vector((1,0,0))).normalized(); zz=-d; yy=zz.cross(ax); o.matrix_world=Matrix(((ax.x,yy.x,zz.x,p.x+d.x*.02),(ax.y,yy.y,zz.y,p.y+d.y*.02),(ax.z,yy.z,zz.z,p.z+d.z*.02),(0,0,0,1))); o.visible_camera=False; o.visible_glossy=False
def standee(n,x,y,z,h=None,w=None,glow=.05,turn=0,rough=.45):
    """a cut-out photo, turned to face the visitor, standing on z"""
    i=image(CUT+n+'.png'); asp=i.size[0]/i.size[1]; h=h or w/asp; w=w or h*asp; r=math.degrees(math.atan2(-x,y))+turn; m=picture(CUT+n+'.png',rough,.12,True,glow); return quad(at(x,y,z,r),w,h,m,z=h/2)
def pinned(M,n,u,z,w,d=.02,r=0,glow=.04):
    i=image(CUT+n+'.png'); return quad(M@Matrix.Translation((u,-d,z))@Matrix.Rotation(rad(r),4,'Y'),w,w*i.size[1]/i.size[0],picture(CUT+n+'.png',.45,.1,True,glow))
def poster(M,n,w,fm=None,mat=0,glow=.05): i=image(CUT+n+'.png' if '/' not in n else n); p=CUT+n+'.png' if '/' not in n else n; framed(M,w,w*i.size[1]/i.size[0],picture(p,.55,.0,False,glow),.014,mat,fm or BLACK,.028)
# ======================= shell =======================
DARK=plaster((.032,.034,.038)); CEIL=plaster((.026,.027,.030)); WAL=pbr('american_walnut_veneer',tint=(1,.80,.60),val=1.5,sat=1.15,bump=.001,rough=(.25,.6)); WALD=pbr('black_walnut_veneer_01',tint=(1,.84,.66),val=.95,bump=.001,rough=(.22,.55))
wall('N',X0,X1,0,H,flat('felt',(.006,.006,.007),.95)); wall('E',-Y1,-Y0,0,H,DARK); wall('S',-X1,-X0,0,H,plaster((.03,.03,.03),'art/queens.png'),paint=True)
U0,U1,Z0,Z1=-1.45,1.75,.50,3.0
for a,b,c,d in ((Y0,U0,0,H),(U1,Y1,0,H),(U0,U1,0,Z0),(U0,U1,Z1,H)): wall('W',a,b,c,d,DARK)
fl=pbr('wood_floor_worn',val=.26,sat=.5,rough=(.10,.50),bump=.002,coat=.25); t=1.9
obj('floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],[(0,1,2,3)],fl,[(Y0/t,X0/t),(Y0/t,X1/t),(Y1/t,X1/t),(Y1/t,X0/t)])
obj('ceil',[(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],[(0,1,2,3)],CEIL)
# walnut slats: whole north wall, wrapping onto the first part of east and west
def slats(w,u0,u1,z0=.0,z1=H,sw=.032,gap=.016,dp=.024,mat=WAL):
    v=[];f=[];uv=[]; M=frame(w,0,0); u=u0
    while u+sw<=u1:
        n=len(v); v+=[(u,0,z0),(u,-dp,z0),(u+sw,-dp,z0),(u+sw,0,z0),(u,0,z1),(u,-dp,z1),(u+sw,-dp,z1),(u+sw,0,z1)]; ox,oy=random.random(),random.random()
        for q,wd in (((0,1,5,4),dp),((1,2,6,5),sw),((2,3,7,6),dp)): f.append(tuple(n+i for i in q)); uv+=[(oy,ox),(oy,ox+wd/1.1),(oy+(z1-z0)/1.1,ox+wd/1.1),(oy+(z1-z0)/1.1,ox)]
        u+=sw+gap
    o=obj('slats',v,f,mat,uv,M); return o
slats('N',X0+.01,X1-.01); slats('E',-Y1+.03,-2.24); slats('W',2.06,Y1-.02)
for s,L in (('E',6.8),('S',7.8),('W',6.8)): box(frame(s,-.1 if s=='E' else (.1 if s=='W' else 0),0,.01),L,.02,.12,BLACK)
# dropped ceiling edge hiding light: warm on the desk side, green over the mural
for (x,y,w,d) in ((0,Y1-.16,7.8,.32),(0,Y0+.16,7.8,.32),(X0+.16,.1,.32,6.2),(X1-.16,.1,.32,6.2)): box(at(x,y),w,d,.05,flat('cove',(.02,.02,.022),.7),z=H-.22,bev=.002)
led(frame('N',0,H-.15,.26),7.2,s=7,power=26,to=(0,1,-.15)); led(frame('S',0,H-.15,.26),7.2,col=GREEN,s=7,power=30,to=(0,1,-.5)); led(frame('E',.6,H-.15,.26),4.6,s=5,power=12,to=(0,1,-.2)); led(frame('W',-.2,H-.15,.26),5.6,s=5,power=12,to=(0,1,-.2))
for u in (-3.42,-1.83,1.83): box(frame('N',u,0,.026),.016,.012,H-.75 if abs(u)<1.9 else 2.2,emit('vl',WARM,6.5),z=.28 if abs(u)<1.9 else .6,bev=0); area((u,Y1-.06,1.6),(u,0,1.3),.03,2.2,5.5,WARM)
for ax in (((-3.2,-1.35),(3.2,-1.35)),((-3.0,1.55),(3.0,1.55))): cyl((*ax[0],H-.03),(*ax[1],H-.03),.014,BLACK,8)
def track(p,to,power,col=(1,.82,.62),size=45):
    d=(Vector(to)-Vector(p)).normalized(); q=Vector(p); cyl(q-d*.13,q+d*.03,.038,BLACK,24,.044); cyl(q-d*.05,(p[0],p[1],H-.02),.007,BLACK,8); e=cyl(q+d*.026,q+d*.030,.034,emit('bulb',col,14),20); e.visible_shadow=False; e.visible_diffuse=False; spot(q+d*.05,to,power*LAMP,col,size,.025)
TZ=H-.24
# window
M=frame('W',0,0,-.10); c=(U0+U1)/2; ww=U1-U0
for x in (U0,U1): box(M,.06,.24,Z1-Z0,BLACK,x=x,z=Z0)
for z in (Z0-.01,Z1-.05): box(M,ww+.06,.24,.06,BLACK,x=c,z=z)
for k in range(1,6): box(M,.045 if k in(2,4) else .022,.05,Z1-Z0,BLACK,x=U0+ww*k/6,z=Z0)
for k in range(1,5): box(M,ww,.05,.045 if k==4 else .022,BLACK,x=c,z=Z0+(Z1-Z0)*k/5)
box(frame('W',c,Z0-.05,.15),ww+.2,.40,.05,WALD,bev=.004)
sk=quad(frame('W',.15,1.10+1.0,-7),17.5,17.5*2155/3200,screen(f'art/sky4_{TOD}.png',T['sky'],False)); sk.visible_diffuse=False; sk.visible_shadow=False
area((X0-.25,c,(Z0+Z1)/2),(0,c*.5,.9),ww,Z1-Z0,*T['win'])
if T['sun']:
    e,col,el,az=T['sun']; l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=col; l.angle=rad(.9); o=bpy.data.objects.new('sun',l); C.objects.link(o); d=Vector((math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(az))*math.cos(rad(el)),-math.sin(rad(el)))); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
# ======================= NORTH: desk, neon =======================
cs=contours(IMG+'logo.png',2.25,eps=1.1); NZ=2.52; shape(cs,.008,.004,emit('neon',(1,.36,.14),3.4),frame('N',0,NZ,.12)); shape(cs,.026,0,BLACK,frame('N',0,NZ,.075),'back'); area((0,Y1-.10,NZ),(0,Y1,NZ),2.2,.34,20,(1,.42,.16)); area((0,Y1-.3,NZ),(0,0,.5),2.2,.4,16,(1,.42,.18))
DX,DY,DZ=0,3.0,.75; D=at(DX,DY); box(D,3.1,.78,.045,WALD,z=DZ-.045,bev=.005,uvs=1.2); box(D,3.06,.02,.20,BLACK,0,.34,DZ-.25)
for x in (-1.46,1.46): box(D,.05,.70,.05,BLACK,x,0,.0); [box(D,.05,.05,DZ-.045,BLACK,x,y) for y in (-.32,.32)]
box(D,.42,.56,.56,flat('drw',(.018,.018,.02),.4),1.08,.06,.10); [box(D,.39,.012,.165,flat('drf',(.022,.022,.025),.35),1.08,-.228,.115+i*.18,bev=.003) for i in range(3)]
led(frame('N',0,DZ-.10,.09),2.9,s=6,power=16,to=(0,.3,-1)); led(frame('N',0,DZ+.02,.06),2.9,s=5,power=10,to=(0,.4,1))
def mon(x,y,r,w,h,im,z,s=1.25): 
    M=at(x,y,0,r); box(M,w+.018,.028,h+.018,PLASTIC,z=z-h/2-.009,bev=.005); quad(M,w,h,screen(im,s),y=-.0150,z=z); box(M,.06,.03,z-DZ,DKSTEEL,y=.05,z=DZ); box(M,.26,.2,.010,DKSTEEL,y=.03,z=DZ)
mon(0,3.14,0,1.10,.4634,'art/scr_brand.png',1.14); mon(-.93,3.02,24,.66,.4125,WORK+'dash1.webp',1.11); mon(.86,3.04,-22,.34,.60,'art/scr_apps.png',1.16)
box(at(0,2.80),.44,.135,.016,PLASTIC,z=DZ,bev=.005); K1=flat('k',(.04,.04,.045),.5); K2=flat('k2',(.30,.62,.06),.5)
for r in range(5):
    for c_ in range(15): box(at(0,2.80),.0235,.020,.010,K2 if (r,c_) in ((0,0),(4,14),(2,0)) else K1,-.195+c_*.0279,.046-r*.023,DZ+.015,bev=.003,seg=1)
box(at(.05,2.80),.95,.36,.004,fabric((.02,.02,.022)),z=DZ,bev=.002); box(at(.36,2.80,0,-8),.06,.10,.032,PLASTIC,z=DZ+.004,bev=.015,seg=4)
fit('mac84',at(1.33,3.08,DZ,0),.36,1,mac1,spin=-118); speaker(-1.40,3.10,DZ,20,.27); put('mid_century_lounge_chair',at(.02,2.02,0,172),s=.88)
standee('pop4',.60,2.76,DZ,h=.125); standee('funko_93399a_DC_TtYS2_BatmanIn',-.52,2.80,DZ,h=.135); on('office_notepads',-.36,2.74,10,s=.4,below=1.5)
# ======================= NORTH-WEST: retro corner =======================
PX_,PZ,PW,PH=-2.63,1.70,1.42,1.02; M=frame('N',PX_,PZ,.045); box(M,PW,.02,PH,flat('peg',(.060,.062,.066),.55),z=-PH/2,bev=.003); hv=[];hf=[]
for i in range(int(PW/.04)-1):
    for j in range(int(PH/.04)-1): x,z=-PW/2+.04+i*.04,-PH/2+.04+j*.04; n=len(hv); hv+=[(x+.005*math.cos(k*math.pi/4),-.0105,z+.005*math.sin(k*math.pi/4)) for k in range(8)]; hf.append(tuple(range(n,n+8)))
obj('holes',hv,hf,flat('hole',(.002,.002,.002),.95),None,M)
for x in (-1,1): box(M,.03,.045,PH+.06,WALD,x*(PW/2+.015),0,-PH/2-.03)
for z in (-1,1): box(M,PW,.045,.03,WALD,0,0,z*(PH/2+.015)-.015)
def pin(n,u,z,w,r=0): pinned(M,n,u,z,w,.035,r); cyl(M@Vector((u,-.01,z)),M@Vector((u,-.03,z)),.004,STEEL,8)
pin('glove',-.38,.33,.50,-4); pin('gameboy',.14,.31,.155); pin('gba',.44,.36,.25,3); pin('nes',-.50,.04,.27); pin('n64',-.14,.03,.25); pin('nes',.50,.07,.25,-3)
fit('snespad',M@Matrix.Translation((.20,-.035,.03)),.60,0,None,0,90,'back'); fit('xbox360',M@Matrix.Translation((-.49,-.06,-.22)),.235,0,None,0,0,'back'); fit('ds',M@Matrix.Translation((-.16,-.05,-.21)),.20,0,None,0,0,'back'); fit('handheld',M@Matrix.Translation((.12,-.04,-.20)),.22,2,None,0,0,'back')
for i,u in enumerate((.32,.46,.60)): fit('sonic',M@Matrix.Translation((u,-.05,-.21)),.13,0,None,0,0,'back')
box(M,1.36,.10,.016,WALD,0,-.06,-.43)
for i,u in enumerate((-.62,-.50,-.38)): fit('sonic',M@Matrix.Translation((u,-.07,-.414)),.105,0)
for i,u in enumerate((-.22,-.06,.10,.26,.42,.58)): q=M@Vector((u,-.075,-.414)); standee(f'car{[1,4,6,3,9,0][i]}',q.x,q.y,q.z,w=.115)
led(frame('N',PX_,PZ+PH/2+.05,.10),1.4,s=7,power=24,to=(0,.16,-1))
for pts in contours('design/deadmaus.png',.62,eps=3.5): 
    if len(pts)>9: Q=frame('N',PX_,2.68,.085); wire([Q@Vector((x,0,y)) for x,y in pts+pts[:2]],.0085,emit('nb',(.22,1,.03),5),False)
area((PX_,Y1-.2,2.68),(PX_,Y1,2.66),.6,.6,9,GREEN)
cx,cy=-2.63,3.18; box(at(cx,cy),1.55,.46,.40,WALD,z=.10,bev=.005,uvs=1.0); [box(at(cx,cy),.50,.01,.34,flat('dr',(.014,.014,.016),.4),x,-.234,.13,bev=.002) for x in (-.515,0,.515)]; led(at(cx,cy),1.5,y=.1,z=.07,s=5,power=5,col=GREEN)
CT=at(cx-.30,cy-.02,.50,-7)@Matrix.Scale(1.05,4); put('Television_01',CT); quad(CT,.375,.29,screen('art/scr_mario.png',1.0),-.075,-.236,.235)
fit('megadrive',at(cx+.33,cy-.06,.50,-6),.30,0); fit('snes',at(cx+.40,cy+.10,.62,0),.01,0) if 0 else None; on('gamepad',cx+.62,cy-.10,60,s=.55,below=1.4)
fit('pacman',at(-3.46,2.43,0,74),1.72,2); area((-3.0,2.35,1.2),(-1.5,1.6,.8),.35,.35,5,(1,.78,.3))
# ======================= NORTH-EAST: AMG touchscreen =======================
KX,KY=3.02,2.62; KR=math.degrees(math.atan2(-KX,KY)); GL=flat('gloss',(.010,.010,.012),.05); cyl((KX,KY,0),(KX,KY,.07),.70,GL,96); cyl((KX,KY,.012),(KX,KY,.030),.712,emit('rim',(.9,.95,1),4.5),96)
K=at(KX,KY,.075,KR); box(K,.46,.12,.82,GL,z=.02,bev=.015); box(K,.34,.012,.008,emit('kl',(.8,.04,.03),4),0,-.064,.64); KT=K@Matrix.Translation((0,-.05,1.36))@Matrix.Rotation(rad(-5),4,'X'); box(KT,1.46,.055,.85,PLASTIC,z=-.425,bev=.010); quad(KT,1.40,.7912,screen(IMG+'room/amg3.webp',1.0),y=-.0285); kp=KT@Vector((0,-.031,0)); print('KIOSK',[round(v,4) for v in kp],round(KR,3)); track((2.2,1.55,TZ),(KX,KY,1.2),42,(.95,.97,1),42)
# ======================= EAST: TV, gallery, sneakers and caps =======================
TVY=.55; M=frame('E',-TVY,1.42,.05); box(M,1.52,.04,.87,PLASTIC,z=-.435,bev=.006); quad(M,1.48,.8325,screen('art/scr_tv.png',1.15),y=-.0205); print('TV',[round(v,4) for v in M@Vector((0,-.024,0))]); led(frame('E',-TVY,1.86,.03),1.3,s=4,power=7,to=(0,.5,1)); led(frame('E',-TVY,.97,.03),1.3,s=4,power=7,to=(0,.5,-1))
box(at(X1-.21,TVY,0,-90),1.9,.38,.34,WALD,z=.14,bev=.005,uvs=1.0); [box(at(X1-.21,TVY,0,-90),.60,.01,.28,flat('dr2',(.014,.014,.016),.4),x,-.194,.17,bev=.002) for x in (-.625,0,.625)]; led(at(X1-.15,TVY,0,-90),1.8,z=.11,s=5,power=5)
fit('batmobile',at(X1-.24,TVY+.42,.48,-96),.40,0); standee('funko_889698268981__09522',X1-.24,TVY-.50,.48,h=.20); standee('funko_71PBQnNpfuL',X1-.24,TVY-.76,.48,h=.17); standee('pop1',X1-.24,TVY+.80,.48,h=.14); on('potted_plant_04',X1-.22,TVY-.15,0,s=.8,below=.7)
for i in range(5): framed(frame('E',-(1.88-i*.66),2.42,.012),.50,.50*347/517,picture(WORK+f'way{i+1}.webp',.55,0,glow=.05),.014,.045,BLACK,.025)
for y in (1.2,-.1): track((2.5,y,TZ),(X1,y+.05,2.35),26,(1,.9,.78),66)
# lit shelving: caps, stacks, sneakers in clear cases
SY=-2.12; SW=1.86; J=frame('E',-SY,0,0); box(J,SW,.015,2.18,flat('jb',(.016,.016,.018),.6),0,-.008,.22)
for x in (-SW/2,SW/2): box(J,.025,.36,2.2,WALD,x,-.18,.22)
LV=[.22,.60,.98,1.36,1.74,2.12]
for i,z in enumerate(LV+[2.42-.0]): 
    box(J,SW,.36,.022,WALD,0,-.18,z,bev=.002)
for z in LV[1:]+[2.42]: led(J,SW-.06,y=-.335,z=z-.010,col=WARM,s=7,power=3.4,to=(0,.35,-1),th=.006)
led(J,SW,y=-.02,z=2.46,col=GREEN,s=6,power=7,to=(0,-.2,1)); led(J,SW-.05,y=-.10,z=.205,col=GREEN,s=6,power=5)
def onshelf(i,u,d=.17): q=J@Vector((u,-d,LV[i]+.0225)); return q
CAPC=[BK,(.07,.072,.078),(.17,.34,.02),BK,(.42,.02,.025),(.018,.045,.12)]
for i in range(6): q=onshelf(5,-.76+i*.304); capon(at(q.x,q.y,q.z,-90+(i-2.5)*-4)@Matrix.Translation((0,0,0)),CAPC[i],size=.175); pinq=at(q.x,q.y,q.z,-90+(i-2.5)*-4)@Matrix.Translation((0,-.083,.088))@Matrix.Rotation(rad(-24),4,'X'); quad(pinq,.055,.055,picture('art/maus_w.png',.8,0,True))
def fold(x,y,z,r,n,cols):
    for k in range(n): box(at(x+random.uniform(-.004,.004),y,z+k*.026,r+random.uniform(-1.5,1.5)),.25,.29,.027,fabric(cols[k//2%len(cols)]),bev=.012,seg=4)
for i,u in enumerate((-.70,-.35,0,.35,.70)): q=onshelf(4,u,.18); fold(q.x,q.y,q.z,-90,[7,9,6,8,7][i],[[BK,(.07,.072,.078)],[(.42,.02,.025)],[W_,(.07,.072,.078)],[(.018,.045,.12),BK],[(.17,.34,.02),BK]][i])
for i,u in enumerate((-.70,-.35,0,.35,.70)): q=onshelf(0,u,.18); fold(q.x,q.y,q.z,-90,[8,6,9,7,8][i],[[(.07,.072,.078),W_],[BK],[(.018,.045,.12)],[(.42,.02,.025),BK],[W_]][i])
SNK=sorted(glob.glob('cut/sneak_*.png')); ac,tn,b_=nodes('acrylic'); inp(b_,Base_Color=(.9,.95,1,1),Roughness=.03,Alpha=.022,Specular_IOR_Level=.25)
for i in range(15):
    lev,c_=3-i//5,i%5; q=J@Vector((-.732+c_*.366,-.185,LV[lev]+.0225)); CB=at(q.x,q.y,q.z,-90)
    for (x,y,z,w,d,h) in ((0,0,0,.345,.30,.006),(0,0,.235,.345,.30,.005),(-.17,0,0,.005,.30,.24),(.17,0,0,.005,.30,.24),(-.1725,-.15,0,.004,.004,.24),(.1725,-.15,0,.004,.004,.24),(0,-.15,.236,.345,.004,.004)): box(CB,w,d,h,ac if (z or y or x) else flat('cb',(.02,.02,.022),.3),x,y,z,bev=0)
    if i<len(SNK): n=os.path.basename(SNK[i])[:-4]; standee(n,q.x-.02,q.y,q.z+.008,w=.285,glow=.16,rough=.6)
    elif SNK: standee('pop2',q.x-.02,q.y,q.z+.008,h=.19,glow=.12)
track((2.3,-1.35,TZ),(X1,SY,1.2),30,(1,.9,.78),60)
# ======================= SOUTH-EAST: Mindless Tees =======================
def look(x,y): return math.degrees(math.atan2(-x,y))
def mq(x,y,n,turn=0,hat=None): r=look(x,y)+turn; manneq(x,y,r,n,1.78,.10); wear(teemesh(n),at(x,y,1.585,r)@Matrix.Diagonal((1,1.12,1.04,1))); cyl((x,y,0),(x,y,.10),.27,GL,64); cyl((x,y,.01),(x,y,.022),.276,emit('mb',GREEN,4),64); 
mq(1.12,-2.72,'deadmaus',6); mq(1.98,-2.80,'splatmaus',-4)
barrack(.30,-2.05,look(.30,-2.05),[('deadmeat',5),('selfmade',5)]); barrack(2.42,-2.10,look(2.42,-2.10)+3,[('think',5),('haterhater',5)],length=.85); barrack(-.52,-2.35,look(-.52,-2.35)-4,[('MT',4),('meetthevillians',4)],length=.6)
tb=at(1.30,-1.83,0,look(1.30,-1.83)); box(tb,.92,.46,.04,WALD,z=.46,bev=.004,uvs=1.0); box(tb,.92,.46,.03,WALD,z=.10,bev=.004); [box(tb,.03,.42,.5,BLACK,x,0,0) for x in (-.44,.44)]; led(tb,.86,y=-.20,z=.452,col=GREEN,s=6,power=5)
for x,k,cc in ((-.30,6,[BK]),(0,8,[(.42,.02,.025),BK]),(.30,5,[(.07,.072,.078),W_])): q=tb@Vector((x,.03,.50)); fold(q.x,q.y,q.z,look(1.30,-1.83),k,cc)
for x in (-.28,.02,.31): q=tb@Vector((x,0,.13)); fold(q.x,q.y,q.z,look(1.3,-1.83),5,[random.choice([BK,(.018,.045,.12),(.07,.072,.078)])])
for x,k,c_ in ((-.30,6,BK),(.30,5,(.17,.34,.02))): q=tb@Vector((x,-.02,.50+k*.027)); P_=at(q.x,q.y,q.z,look(1.3,-1.83)); capon(P_,c_,size=.175); quad(P_@Matrix.Translation((0,-.083,.088))@Matrix.Rotation(rad(-24),4,'X'),.055,.055,picture('art/maus_w.png',.8,0,True))
for p,to,e in (((.9,-1.35,TZ),(1.12,-2.7,1.2),40),((1.9,-1.35,TZ),(1.98,-2.8,1.2),40),((.1,-1.35,TZ),(.3,-2.1,1.1),34),((1.6,-.6,TZ),(1.3,-1.83,.5),26),((2.7,-1.1,TZ),(2.6,-2.1,1.2),40)): track(p,to,e,(1,.9,.78),46)
for u in (-2.6,-1.0,.8,2.6): track((-u,-1.35,TZ),(-u,Y0,2.15),40,(1,.93,.84),62)
# ======================= SOUTH-WEST: turntables and records =======================
hx,hy=-2.30,-2.93; B=at(hx,hy,0,180); KW=2.15; [box(B,KW,.46,.03,WALD,z=z,bev=.003,uvs=1.0) for z in (.06,.455,.86)]; [box(B,.025,.45,.8,WALD,-KW/2+.0125+i*(KW-.025)/5,0,.07) for i in range(6)]
SL=[(.5,.08,.05),(.06,.12,.22),(.75,.62,.4),(.05,.05,.06),(.2,.33,.12),(.8,.4,.1),(.8,.78,.72),(.1,.1,.11)]
for c_ in range(5):
    for r in range(2):
        x=-KW/2+.032+c_*(KW-.025)/5
        while x<-KW/2+(c_+1)*(KW-.025)/5-.014: q=random.choice(SL); box(B,.0055,.30,.31,flat('lps',[v*random.uniform(.5,1.1) for v in q],.4),x,-.06,.092+r*.396,bev=0); x+=.0078
led(B,KW-.06,y=-.20,z=.452,col=WARM,s=5,power=3); led(B,KW-.06,y=-.20,z=.856,col=WARM,s=5,power=3)
for dx in (-.50,.50): fit('technics',at(hx+dx,hy+.02,.89,180),.45,0)
fit('soundcraft',at(hx,hy+.02,.89,180),.33,0); [speaker(hx+dx,hy-.02,.89,180-(14 if dx<0 else -14),.40) for dx in (-.92,.92)]
for x,y,r in ((-1.35,-2.25,158),(-1.78,-2.28,172)): records(x,y,r)
put('boombox',at(-3.42,-2.28,0,128),s=.9) if 0 else None
for n,u,z,w,r in (('p_runepmd',3.45,1.62,.46,3),('p_beastie',2.93,1.60,.44,-2),('p_dilla',1.15,1.40,.48,2)): pinned(frame('S',0,0,.004),n,u,z,w,.004,r,.02)
W2=lambda y,z:frame('W',y,z,.012)
poster(W2(-2.62,1.82),'p_rappers',.62); poster(W2(-1.86,1.84),'p_names',.54); poster(W2(-2.24,.80),'p_nwa',.78) if 0 else None
Q=frame('W',-2.40,2.62,.04); box(Q,1.35,.05,.42,BLACK,z=-.21,bev=.005); quad(Q,1.32,.409,screen('art/p_queens.png',.9,False),y=-.026); led(frame('W',-2.40,2.85,.06),1.3,s=5,power=5,to=(0,.4,-1))
pinned(frame('W',0,0,.004),'pen_knicks',-2.86,1.12,.74,.004,4); pinned(frame('W',0,0,.004),'pen_met',-2.02,1.08,.74,.004,-3); pinned(frame('W',0,0,.03),'ban_mets',2.55,2.44,.46,.006)
track((-2.6,-1.35,TZ),(X0,-2.35,1.8),34,(1,.88,.74),62); track((-2.0,-1.35,TZ),(hx,hy,.9),34,(1,.86,.7),58)
# ======================= WEST: window seat =======================
box(at(-2.15,.40,0,4),2.1,2.5,.012,pbr('poly_wool_herringbone',val=.30,bump=.004),z=.001,bev=.004,uvs=.6)
fit('eames',at(-2.62,.62,0,look(-2.62,.62)+20),.80,0); put('side_table_01',at(-3.10,-.55,0,90),s=.78); fit('pizza',at(-3.08,-.52,.43,70),.46,0)
WS=Z0+.002; fit('pothos',at(X0+.14,1.42,WS,0),.36,2); standee('funko_49459-1',X0+.12,1.02,WS,h=.17); standee('funko_Funko-POP-Disney-Classic',X0+.12,.10,WS,h=.16); standee('funko_images',X0+.12,-.22,WS,h=.15); fit('pothos',at(X0+.14,-1.10,WS,120),.30,2)
put('potted_plant_01',at(-3.50,1.92,0,20),s=.80) if 0 else None; fit('monstera',at(-3.50,-1.40,0,40),.80,2); put('potted_plant_02',at(3.45,1.72,0,0),s=.95); put('potted_plant_01',at(3.42,-3.0,0,60),s=.9); fit('pothos',at(1.62,3.14,0,30),.62,2)
for x,y,r in ((-1.9,3.28,0),(1.95,3.28,90)): fit('hangplant',at(x,y,2.28,r),.62,2) if 0 else None
for y in (1.95,2.35,2.75): fit('vines',at(X0+.10,y,2.15,90),.5,2) if 0 else None
skate(.95,-.95,62)
track((-2.2,1.55,TZ),(-2.6,.7,.4),22,(1,.80,.58),50); track((-2.6,1.55,TZ),(-2.63,3.4,1.6),30,(1,.88,.72),58); track((0,1.55,TZ),(0,2.95,.8),26,(1,.84,.64),62); poster(frame('N',2.30,1.78,.03),'p_oldskool',.50); track((1.6,1.55,TZ),(2.3,3.4,1.75),22,(1,.92,.8),40)
poster(frame('E',.70,1.45,.012),'p_nyc',.56)
# ======================= render =======================
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*T['win'][1],1); w.node_tree.nodes['Background'].inputs[1].default_value=.03
area((0,0,H-.30),(0,0,0),5,4.5,T['fill'],(1,.80,.62))
src=open('../build.py').read(); tail=src[src.index("cd=bpy.data.cameras.new('cam')"):].replace("arg.get('e',.6)","arg.get('e',T['ex'])").replace("S.render.resolution_x,S.render.resolution_y=1300,800","S.render.resolution_x,S.render.resolution_y=int(arg.get('vw',1300)),int(arg.get('vw',1300))*8//13"); exec(tail)
