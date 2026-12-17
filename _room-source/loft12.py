# Round 12. Made by make12.py. Run from _work:  python ../loft12.py tod=night w=2400 s=40 o=r12
# wall=66 picks the graffiti on the back wall (art/wall_<n>.png, from graffiti9.py)
# dj=0 turns off the lights on the record shelf
# tvl=0 turns off the TV's glow and neon=0 the DeadMaus neon (used to measure the light each one throws); depth=1 writes distances
import ast,sys,re,glob
L3=open('../loft.py').read(); HD=L3[:L3.index('\n# ======================= shell')]
HD=HD.replace("X0,X1,Y0,Y1,H=-7.0,7.0,-6.0,6.0,5.2","X0,X1,Y0,Y1,H=-3.9,3.9,-3.3,3.5,3.4"); a=HD.index('T=dict( # sky'); b=HD.index('LAMP=T['); HD=HD[:a]+"""T=dict( # sky strength, light through the window (W, color), sun, lamps, room fill, exposure
 morning=dict(sky=1.0,win=(95,(1,.80,.68)),sun=None,lamp=.80,fill=44,ex=.55),
 day=dict(sky=1.25,win=(170,(.82,.91,1)),sun=None,lamp=.72,fill=58,ex=.45),
 sunset=dict(sky=1.1,win=(60,(1,.55,.34)),sun=(4.2,(1,.45,.16),9,-12),lamp=.92,fill=34,ex=.70),
 night=dict(sky=1.25,win=(14,(.40,.50,1)),sun=None,lamp=1.15,fill=30,ex=.80))[TOD]
"""+HD[b:].replace("NK=T['neon']","NK=1.0"); exec(HD); exec(open('../wear.py').read())
pull('../loft.py',['plaster','wall','hook','glowbox','mac1'])
TVL=arg.get('tvl','1')!='0'; DJ=arg.get('dj','1')!='0'; NEON=arg.get('neon','1')!='0'; GREEN=(.30,1,.05); WARM=(1,.60,.27); CUT='cut/'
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
wall('N',X0,X1,0,H,flat('felt',(.006,.006,.007),.95)); wall('E',-Y1,-Y0,0,H,DARK); wall('S',-X1,-X0,0,H,plaster((.03,.03,.03),f"art/wall_{arg.get('wall','jay')}.png"),paint=True)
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
slats('N',X0+.01,X1-.01)
for s,L in (('E',6.8),('S',7.8),('W',6.8)): box(frame(s,-.1 if s=='E' else (.1 if s=='W' else 0),0,.01),L,.02,.12,BLACK)
# dropped ceiling edge hiding light: warm on the desk side, green over the mural
for (x,y,w,d) in ((0,Y1-.16,7.8,.32),(0,Y0+.16,7.8,.32),(X0+.16,.1,.32,6.2),(X1-.16,.1,.32,6.2)): box(at(x,y),w,d,.05,flat('cove',(.02,.02,.022),.7),z=H-.22,bev=.002)
led(frame('N',0,H-.15,.26),7.2,s=7,power=26,to=(0,1,-.15)); led(frame('S',0,H-.15,.26),7.2,col=(1,.84,.66),s=5,power=16,to=(0,1,-.5)); led(frame('E',.6,H-.15,.26),4.6,s=5,power=12,to=(0,1,-.2)); led(frame('W',-.2,H-.15,.26),5.6,s=5,power=12,to=(0,1,-.2))
for u in (-1.80,1.80): box(frame('N',u,0,.026),.016,.012,H-.75 if abs(u)<1.9 else 2.2,emit('vl',WARM,6.5),z=.28 if abs(u)<1.9 else .6,bev=0); area((u,Y1-.06,1.6),(u,0,1.3),.03,2.2,5.5,WARM)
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
box(frame('W',c,Z0-.05,.03),ww+.16,.16,.05,WALD,bev=.004)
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
    M=at(x,y,0,r); box(M,w+.018,.022,h+.018,PLASTIC,z=z-h/2-.009,bev=.005); quad(M,w,h,screen(im,s),y=-.0120,z=z); box(M,.11,.018,.11,DKSTEEL,y=.02,z=z-.055,bev=.003)
    b=M@Vector((0,.03,z)); p=Vector((x*.62,3.335,z-.02)); e=(b+p)/2+Vector((.10 if x<=0 else -.10,.02,0)); j=Vector((p.x,p.y,DZ))
    cyl(j,p+Vector((0,0,.05)),.017,DKSTEEL,24); cyl(j,j+Vector((0,0,.012)),.045,DKSTEEL,32); box(at(p.x,p.y-.02,0),.07,.09,.016,DKSTEEL,z=DZ-.062)
    for q,w_ in ((p,.022),(e,.022),(b,.018)): cyl(q-Vector((0,0,.022)),q+Vector((0,0,.022)),w_,DKSTEEL,24)
    cyl(p,e,.013,DKSTEEL,20); cyl(e,b,.013,DKSTEEL,20)
mon(0,3.14,0,1.10,.4634,'art/scr_brand.png',1.14); mon(-.93,3.02,24,.66,.4125,WORK+'dash1.webp',1.11); mon(.86,3.04,-22,.34,.60,'art/scr_apps.png',1.16)
box(at(0,2.80),.44,.135,.016,PLASTIC,z=DZ,bev=.005); K1=flat('k',(.04,.04,.045),.5); K2=flat('k2',(.30,.62,.06),.5)
for r in range(5):
    for c_ in range(15): box(at(0,2.80),.0235,.020,.010,K2 if (r,c_) in ((0,0),(4,14),(2,0)) else K1,-.195+c_*.0279,.046-r*.023,DZ+.015,bev=.003,seg=1)
box(at(.05,2.80),.95,.36,.004,fabric((.02,.02,.022)),z=DZ,bev=.002); box(at(.36,2.80,0,-8),.06,.10,.032,PLASTIC,z=DZ+.004,bev=.015,seg=4)
fit('mac84',at(1.33,3.08,DZ,0),.36,1,mac1,spin=-118); put('mid_century_lounge_chair',at(.02,2.02,0,172),s=.88)
fit('sketchbk',at(-.84,2.80,DZ,14),.34,0)
# ======================= NORTH-WEST: retro corner =======================
PX_,PZ,PW,PH=-2.84,1.64,1.84,1.26; M=frame('N',PX_,PZ,.045); box(M,PW,.02,PH,flat('peg',(.060,.062,.066),.55),z=-PH/2,bev=.003); hv=[];hf=[]
for i in range(int(PW/.04)-1):
    for j in range(int(PH/.04)-1): x,z=-PW/2+.04+i*.04,-PH/2+.04+j*.04; n=len(hv); hv+=[(x+.005*math.cos(k*math.pi/4),-.0105,z+.005*math.sin(k*math.pi/4)) for k in range(8)]; hf.append(tuple(range(n,n+8)))
obj('holes',hv,hf,flat('hole',(.002,.002,.002),.95),None,M)
for x in (-1,1): box(M,.03,.045,PH+.06,WALD,x*(PW/2+.015),0,-PH/2-.03)
for z in (-1,1): box(M,PW,.045,.03,WALD,0,0,z*(PH/2+.015)-.015)
CHR=flat('chrome',(.62,.63,.65),.18,1)
def pegs(u,ztop,w,out=.045):
    for sx in (-1,1):
        x=round((u+sx*w*.27)/.04)*.04; z=round(ztop/.04)*.04; a=M@Vector((x,-.010,z)); b=M@Vector((x,-out,z-.004)); cyl(a,b,.0032,CHR,10); cyl(b,b+Vector((0,0,.014)),.0032,CHR,10); box(M,.014,.004,.030,CHR,x,-.012,z-.015,bev=.001)
def pin(n,u,z,w,r=0,drop=.42): i=image(CUT+n+'.png'); pinned(M,n,u,z,w,.017,r,.03); pegs(u,z+w*i.size[1]/i.size[0]*drop*.5,w)
def pin3(n,u,z,size,ax=0,only=None,tilt=0,spin=0,d=.013,pw=None): fit(n,M@Matrix.Translation((u,-d,z)),size,ax,only,spin,tilt,'back'); pegs(u,z-(pw or size)*.10,(pw or size),.06)
def padonly(p):
    P_=[q[2]@Vector(c) for q in lib('snespad') for c in q[3]]; lo=min(v.x for v in P_); hi=max(v.x for v in P_); c=[(p[2]@Vector(k)).x for k in p[3]]; return max(c)-min(c)<.35*(hi-lo) and (max(c)+min(c))/2<lo+.30*(hi-lo)
def pin9(n,u,z,size,ax=0,only=None,tilt=0,spin=0,d=.016,roll=0,pw=None,tint=None):
    O=fit(n,M@Matrix.Translation((u,-d,z))@Matrix.Rotation(rad(roll),4,'Y'),size,ax,only,spin,tilt,'back'); tint and recolor(O,*tint); pegs(u,z-(pw or size)*.10,(pw or size),.06)
def solid(n,u,z,w,deep,col,roll=0):
    """a photo cut-out given a real body, so it stands off the board and throws a shadow"""
    X=M@Matrix.Translation((u,-.016-deep/2,z))@Matrix.Rotation(rad(roll),4,'Y'); shape(contours(CUT+n+'.png',w,eps=1.2),deep/2,.004,flat('body_'+n,col,.42),X); i=image(CUT+n+'.png'); quad(X@Matrix.Translation((0,-deep/2-.0052,0)),w*.985,w*.985*i.size[1]/i.size[0],picture(CUT+n+'.png',.35,.25,True,.02)); pegs(u,z-.02,w,.05)
pin9('glove',-.54,.37,.50,0,None,90,0,roll=-6); pin3('zapper',.06,.40,.40); pin9('handheld',.43,.33,.235,2,pw=.15); solid('gba',.73,.39,.26,.024,(.10,.075,.30),3)
pin9('nespad',-.70,.03,.29); pin3('snespad',-.33,.02,.27,0,padonly,90,90); pin9('n64b',.04,.00,.27,0,lambda p:p in lib('n64b')[:2]+lib('n64b')[4:10]+lib('n64b')[10:11]+lib('n64b')[12:13],90,31.5,tint=(.5,.06,2.6)); pin3('gcpad',.39,.01,.26,0,None,90); pin3('ps2pad',.72,.03,.26)
pin3('xbox360',-.68,-.33,.25); pin3('ds',-.32,-.34,.22)
box(M,.72,.11,.018,WALD,.46,-.065,-.50)
for i,u in enumerate((.22,.42)): fit('sonic',M@Matrix.Translation((u,-.075,-.482)),.15,0)
q=M@Vector((.67,-.08,-.482)); standee('car1',q.x,q.y,q.z,w=.15)
led(frame('N',PX_,PZ+PH/2+.05,.10),1.8,s=7,power=30,to=(0,.16,-1))
for pts in contours('design/deadmaus.png',.58,eps=3.5): 
    if len(pts)>9: Q=frame('N',PX_,2.74,.085); wire([Q@Vector((x,0,y)) for x,y in pts+pts[:2]],.0085,emit('nb',(.22,1,.03),5 if NEON else .03),False)
area((PX_,Y1-.2,2.74),(PX_,Y1,2.72),.6,.6,9 if NEON else .001,GREEN)
cx,cy=-2.84,3.18; box(at(cx,cy),1.70,.46,.40,WALD,z=.10,bev=.005,uvs=1.0); [box(at(cx,cy),.55,.01,.34,flat('dr',(.014,.014,.016),.4),x,-.234,.13,bev=.002) for x in (-.565,0,.565)]; led(at(cx,cy),1.65,y=.1,z=.07,s=5,power=5,col=GREEN)
CT=at(cx-.12,cy-.01,.50,0); put('Television_01',CT); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); NX,NZ_=26,20; SX0,SX1,SZ0,SZ1=-.252,.098,.098,.372; gv=[];gf=[];gu=[]
for j in range(NZ_+1):
    for i in range(NX+1):
        x=SX0+(SX1-SX0)*i/NX; z=SZ0+(SZ1-SZ0)*j/NZ_; hit=S.ray_cast(dg,CT@Vector((x,-.6,z)),CT.to_3x3()@Vector((0,1,0))); y=(CT.inverted()@hit[1]).y if hit[0] else -.19; gv.append((x,y-.0025,z))
for j in range(NZ_):
    for i in range(NX): k=j*(NX+1)+i; gf.append((k,k+1,k+NX+2,k+NX+1)); gu+=[(a/NX,b/NZ_) for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
tm,tt,tb_=nodes('crt'); tn_=tx(tt,'art/scr_mario.png'); tt.links.new(tn_.outputs[0],tb_.inputs['Emission Color']); tt.links.new(tn_.outputs[1],tb_.inputs['Alpha']); inp(tb_,Base_Color=(.01,.01,.01,1),Emission_Strength=1.1,Roughness=.12); smooth(obj('crt',gv,gf,tm,gu,CT)); print('CRT depth',min(v[1] for v in gv),max(v[1] for v in gv))
fit('megadrive',at(cx+.62,cy-.04,.50,0),.30,0); standee('pop4',cx+.40,cy-.10,.50,h=.125); standee('funko_93399a_DC_TtYS2_BatmanIn',cx+.27,cy-.06,.50,h=.145); fit('snes',at(cx+.40,cy+.10,.62,0),.01,0) if 0 else None; None
PM_=fit('pacman',at(-3.46,2.43,0,74),1.72,2); bpy.context.view_layer.update(); GV=[o for o in PM_ if 'scheibe' in o.name][0]; GV=[GV.matrix_world@v.co for v in GV.data.vertices]
TR,TL,BL,BR=GV; nn=(BR-TR).cross(TL-TR).normalized(); nn=nn if nn.dot(Vector((0,0,1.65))-TR)>0 else -nn; IX,IY=float(arg.get('ix',.06)),float(arg.get('iy',.045)); P9=lambda a,b: TL.lerp(TR,a).lerp(BL.lerp(BR,a),b)+nn*.004
obj('crt9',[P9(0,0),P9(1,0),P9(1,1),P9(0,1)],[(3,2,1,0)],flat('crt9',(.004,.004,.005),.18)); print('ARCADE',[[round(q.x,4),round(q.z,4),round(-q.y,4)] for q in (P9(IX,IY)+nn*.002,P9(1-IX,IY)+nn*.002,P9(1-IX,1-IY)+nn*.002,P9(IX,1-IY)+nn*.002)])
if 'test' in arg: obj('crtt',[P9(IX,IY)+nn*.003,P9(1-IX,IY)+nn*.003,P9(1-IX,1-IY)+nn*.003,P9(IX,1-IY)+nn*.003],[(3,2,1,0)],emit('tst',(.3,1,.1),1))
area((-3.0,2.35,1.2),(-1.5,1.6,.8),.35,.35,5,(1,.78,.3))
# ======================= NORTH-EAST: AMG touchscreen =======================
for i,(u,z) in enumerate(((-.64,2.22),(0,2.22),(.64,2.22),(-.32,1.70),(.32,1.70))): framed(frame('N',2.86+u,z,.032),.50,.50*347/517,picture(WORK+f'way{i+1}.webp',.55,0,glow=.05),.014,.045,BLACK,.025)
GL=flat('gloss',(.010,.010,.012),.05)
for x in (2.45,3.25): track((x,1.55,TZ),(x,Y1,1.95),24,(1,.90,.78),58)
# ======================= EAST: TV, gallery, sneakers and caps =======================
TVY,TVZ,TVW=1.33,1.64,2.90; TVH=TVW*9/16; M=frame('E',-TVY,TVZ,.05); box(M,TVW+.03,.04,TVH+.03,PLASTIC,z=-TVH/2-.015,bev=.004); quad(M,TVW,TVH,screen('art/scr_tv.png',1.05),y=-.0205); print('TV',[round(v,4) for v in M@Vector((0,-.024,0))]); TVL and area((X1-.12,TVY,TVZ),(0,TVY,1.1),TVW,TVH,64,(.86,.92,1)); led(frame('E',-TVY,TVZ+TVH/2+.03,.03),TVW-.2,s=4,power=10,to=(0,.5,1)); led(frame('E',-TVY,TVZ-TVH/2-.03,.03),TVW-.2,s=4,power=8,to=(0,.5,-1))
CX=X1-.28; CB_=at(CX,TVY,0,-90); box(CB_,TVW,.50,.30,WALD,z=.12,bev=.005,uvs=1.0); [box(CB_,TVW/4-.03,.01,.24,flat('dr2',(.014,.014,.016),.4),(k-1.5)*(TVW/4-.005),-.254,.15,bev=.002) for k in range(4)]; led(at(CX+.1,TVY,0,-90),TVW-.1,z=.09,s=5,power=7)
CARY=2.22; P_=at(CX-.01,CARY,.42,-90); box(P_,.80,.44,.035,GL,bev=.004); box(P_,.806,.446,.008,emit('rim',(.9,.95,1),5),z=.010,bev=0); fit('amggt',at(CX-.01,CARY,.455,float(arg.get('car',-72))),.70,0); spot((2.3,1.5,2.6),(CX,CARY,.5),26,(.95,.97,1),26,.03); area((CX-.5,CARY,1.0),(CX,CARY,.5),.7,.15,3,(.95,.97,1)); print('CAR',CX,CARY)
standee('pop0',CX,TVY-.98,.42,h=.15); standee('funko_71PBQnNpfuL',CX,TVY-1.24,.42,h=.17); on('potted_plant_04',CX+.02,TVY-.62,0,s=.8,below=.7)
# lit shelving: caps, stacks, sneakers in clear cases
SY=-1.86; SW=2.02; J=frame('E',-SY,0,0); RH=.43; B0=.74; NR=3; top=B0+NR*RH; box(J,SW,.015,top-.30,flat('jb',(.016,.016,.018),.6),0,-.008,.30)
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
# ======================= SOUTH-EAST: Mindless Tees =======================
exec(open('../store9.py').read())
# ======================= SOUTH-WEST: turntables and records =======================
hx,hy=-2.66,-3.06; B=at(hx,hy,0,180); KW=1.90; [box(B,KW,.46,.03,WALD,z=z,bev=.003,uvs=1.0) for z in (.06,.455,.86)]; [box(B,.025,.45,.8,WALD,-KW/2+.0125+i*(KW-.025)/5,0,.07) for i in range(6)]
SL=[(.5,.08,.05),(.06,.12,.22),(.75,.62,.4),(.05,.05,.06),(.2,.33,.12),(.8,.4,.1),(.8,.78,.72),(.1,.1,.11)]
for c_ in range(5):
    for r in range(2):
        x=-KW/2+.032+c_*(KW-.025)/5
        while x<-KW/2+(c_+1)*(KW-.025)/5-.014: q=random.choice(SL); box(B,.0055,.30,.31,flat('lps',[v*random.uniform(.5,1.1) for v in q],.4),x,-.06,.092+r*.396,bev=0); x+=.0078
led(B,KW-.06,y=-.20,z=.452,col=WARM,s=5 if DJ else .05,power=3.5 if DJ else .001); led(B,KW-.06,y=-.20,z=.856,col=WARM,s=5 if DJ else .05,power=3.5 if DJ else .001); led(B,KW-.06,y=-.16,z=.045,col=GREEN,s=6 if DJ else .05,power=7 if DJ else .001); led(B,KW-.10,y=.20,z=.905,col=GREEN,s=5 if DJ else .05,power=9 if DJ else .001,to=(0,.25,1))
for dx in (-.43,.43): fit('technics',at(hx+dx,hy+.02,.89,180),.42,0)
fit('soundcraft',at(hx,hy+.02,.89,180),.30,0); [speaker(hx+dx,hy-.02,.89,180-(14 if dx<0 else -14),.36) for dx in (-.80,.80)]
records(-1.42,-2.72,176)
put('boombox',at(-3.42,-2.28,0,128),s=.9) if 0 else None
SC=[(-.98,-2.86,(.36,.80,.05),0),(-.86,-2.78,(.90,.10,.38),0),(-1.07,-2.72,(.05,.45,.95),0)]
def can(M,col):
    c=flat('can',col,.28,.1); al=flat('al',(.55,.56,.58),.25,1); P=lambda z: M@Vector((0,0,z)); cyl(P(0),P(.010),.0345,al,48); cyl(P(.010),P(.168),.034,c,48); cyl(P(.168),P(.182),.034,al,48,.021); cyl(P(.182),P(.188),.013,al,32); cyl(P(.186),P(.206),.0085,c,24)
    w_=flat('lab',(.82,.81,.78),.5); cyl(P(.055),P(.115),.0343,w_,48)
for x,y,col,_ in SC: can(at(x,y,0,0)@Matrix.Scale(1.35,4),col)
can(at(-.74,-2.60,.046,52)@Matrix.Rotation(rad(90),4,'Y')@Matrix.Scale(1.35,4),(.95,.42,.04))
# names wall, with show posters slapped over it
NW=1.80; i_=image('art/names_fade.png'); NH=NW*i_.size[1]/i_.size[0]; ZT=3.17; wq=frame('W',Y0+NW/2,0,.003); quad(wq,NW,ZT-.12,picture('art/names_fade.png',.8,0),z=(ZT+.12)/2)
def slap(n,u,z,w,rot,d):
    """a paper poster stuck up by hand: tilted, with lifted corners and tape"""
    i=image(CUT+n+'.png'); h=w*i.size[1]/i.size[0]; M_=frame('W',u,z,.006+d)@Matrix.Rotation(rad(rot),4,'Y'); N=14; v=[];f=[];uv=[]
    for j in range(N+1):
        for k in range(N+1):
            x,y=k/N-.5,j/N-.5; c=max(0,abs(x)+abs(y)-.78)/.22; v.append((x*w,-.0015-.022*c*c*(1 if (x*y>0)==(rot>0) else .35)-.0022*noise.noise(Vector((x*5+u,y*5,z))),y*h))
    for j in range(N):
        for k in range(N): a=j*(N+1)+k; f.append((a,a+1,a+N+2,a+N+1)); uv+=[(p/N,q/N) for p,q in ((k,j),(k+1,j),(k+1,j+1),(k,j+1))]
    smooth(obj('slap',v,f,picture(CUT+n+'.png',.75,0,False,.03),uv,M_))
    for sx in (-1,1): quad(M_@Matrix.Translation((sx*w*.43,-.004,h*.485))@Matrix.Rotation(rad(sx*38+random.uniform(-9,9)),4,'Y'),.10,.034,flat('tape',(.46,.44,.38),.55))
slap('p_beastie',Y0+.44,2.28,.50,-4.5,.000); slap('p_dilla',Y0+1.28,2.02,.54,3.5,.004); slap('p_runepmd',Y0+.62,1.46,.46,-2.5,.010)
pinned(frame('W',0,0,.004),'ban_mets',2.27,2.50,.58,.010,0,.05); pinned(frame('W',0,0,.004),'pen_knicks',3.00,2.74,.74,.006,5,.05); pinned(frame('W',0,0,.004),'pen_met',2.98,2.34,.74,.006,-4,.05); track((-2.2,1.55,TZ),(X0,2.55,2.45),24,(1,.92,.80),46)
track((-2.6,-1.35,TZ),(X0,-2.35,1.8),34,(1,.88,.74),62); track((-2.0,-1.35,TZ),(hx,hy,.9),34,(1,.86,.7),58)
# ======================= WEST: window seat =======================
box(at(-2.35,.10,0,0),2.3,3.3,.012,pbr('poly_wool_herringbone',tint=(.9,.86,.78),val=.75,bump=.004),z=.001,bev=.004,uvs=.6)
fit('sofagreen',at(-2.90,.08,0,90),2.66,0); CTX,CTY=-2.16,.66; fit('giotto',at(CTX,CTY,.013,0),.80,0,lambda p:'Giotto' in p[0]); tz=drop(CTX+.05,CTY+.05,1.2)
fit('tr808',at(CTX+.02,CTY+.14,tz,look(CTX,CTY)+8),.40,0); BQ=at(CTX-.10,CTY-.20,tz,look(CTX,CTY)-14); box(BQ,.26,.19,.030,flat('bk1',(.40,.05,.03),.5),bev=.002); box(BQ,.23,.17,.026,flat('bk2',(.55,.50,.42),.6),z=.0305,bev=.002); q=BQ@Vector((0,0,.058)); standee('funko_889698268981__09522',q.x,q.y,q.z,h=.15)
fit('batmobile',at(CTX+.20,CTY-.20,tz,28),.30,0); put('potted_plant_01',at(-3.46,1.83,0,20),s=1.02)
track((-1.6,1.55,TZ),(-2.5,.2,.4),40,(1,.84,.66),64); track((-1.6,-1.35,TZ),(-2.6,-.6,.4),30,(1,.84,.66),60); track((-2.6,1.55,TZ),(-2.63,3.4,1.6),30,(1,.88,.72),58); track((0,1.55,TZ),(0,2.95,.8),26,(1,.84,.64),62); None
None
# ======================= render =======================
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*T['win'][1],1); w.node_tree.nodes['Background'].inputs[1].default_value=.03
area((0,0,H-.30),(0,0,0),5,4.5,T['fill'],(1,.80,.62))
src=open('../build.py').read(); tail=src[src.index("cd=bpy.data.cameras.new('cam')"):].replace("arg.get('e',.6)","arg.get('e',T['ex'])").replace("S.render.resolution_x,S.render.resolution_y=1300,800","S.render.resolution_x,S.render.resolution_y=int(arg.get('vw',1300)),int(arg.get('vw',1300))*8//13"); 
if 'depth' in arg:
    tail=tail.replace("c.use_denoising=True","c.use_denoising=False").replace("bpy.ops.render.render(write_still=True)\nprint('DONE')","bpy.ops.render.render(write_still=True)\nprint('DONE')"); S.view_layers[0].use_pass_z=True
    tail=tail.replace("S.render.image_settings.file_format='PNG'","S.render.image_settings.media_type='MULTI_LAYER_IMAGE'; S.render.image_settings.file_format='OPEN_EXR_MULTILAYER'").replace("+'.png')","+'.exr')",1)
if 'border' in arg:
    u0,v0,u1,v1=map(float,arg['border'].split(',')); tail=tail.replace("else: bpy.ops.render.render(write_still=True)",f"else:\n    S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y={u0},{u1},{1-v1},{1-v0}; bpy.ops.render.render(write_still=True)")
if 'back' in arg: tail=tail.replace("cam.rotation_euler=(rad(90),0,0)","cam.rotation_euler=(rad(90),0,rad(180))")
if 'mask' in arg:
    for m in bpy.data.materials:
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED': n.inputs['Emission Strength'].default_value=0
                if n.type=='EMISSION': n.inputs['Strength'].default_value=0
    for l in bpy.data.lights: l.energy=0
    w.node_tree.nodes['Background'].inputs[1].default_value=0; T_=sk if arg['mask']=='sky' else [o for o in bpy.data.objects if o.name.startswith('wallS')][0]; T_.data=T_.data.copy(); T_.data.materials.clear(); T_.data.materials.append(emit('msk',(1,1,1),1)); T_.visible_diffuse=T_.visible_glossy=T_.visible_transmission=False
    tail=tail.replace("S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(arg.get('e',T['ex']))","S.view_settings.view_transform='Standard'")
exec(tail)
