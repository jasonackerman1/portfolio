# The Brooklyn loft. Run from _work:  python ../loft.py tod=sunset w=2400 s=48 o=test
import ast,sys,re
src=open('../build.py').read(); head=src[:src.index('# ======================= shell')]
head=head.replace("X0,X1,Y0,Y1,H=-6.2,6.2,-5.6,6.0,4.6","X0,X1,Y0,Y1,H=-7.0,7.0,-6.0,6.0,5.2"); head=re.sub(r"IMG='[^']*'","IMG='../src/'",head)
head=head.replace("bpy.ops.import_scene.gltf(filepath=A(f'assets/{name}/{name}.gltf'))","bpy.ops.import_scene.gltf(filepath=A(f'assets/{name}/{name}.glb' if os.path.exists(f'assets/{name}/{name}.glb') else f'assets/{name}/{name}.gltf'))")
exec(head)
def pull(path,names):
    t=open(path).read(); exec('\n'.join(ast.get_source_segment(t,n) for n in ast.walk(ast.parse(t)) if isinstance(n,ast.FunctionDef) and n.name in names),globals())
pull('../props.py',['books','framed','tee','deck','hang','stack']); pull('../more.py',['string','bulb','records','canvas','paint','skate']); pull('../build.py',['monitor','speaker'])
BOOK=[(.5,.08,.05),(.06,.12,.22),(.75,.62,.4),(.05,.05,.06),(.2,.33,.12),(.85,.4,.1),(.8,.78,.72)]
COL=[(.02,.02,.024),(.36,.03,.035),(.03,.07,.17),(.09,.09,.1),(.62,.6,.56),(.2,.42,.02),(.5,.14,.05),(.02,.02,.024),(.14,.15,.16),(.03,.07,.17)]; me=None; sh=None
BM=emit('edison',(1,.42,.13),9); WORK='../../img/work/'
TOD=arg.get('tod','sunset')
T=dict( # sky image strength, window light (W, color), sun (strength, color, height, side), lamps, room fill, exposure
 morning=dict(sky=1.15,win=(620,(1,.82,.74)),sun=None,lamp=.45,fill=(330,(1,.90,.84)),ex=.15,neon=.8),
 day=dict(sky=1.5,win=(1150,(.80,.90,1)),sun=None,lamp=.30,fill=(560,(.95,.97,1)),ex=.05,neon=.75),
 sunset=dict(sky=1.5,win=(420,(1,.58,.36)),sun=(5.5,(1,.46,.17),13,-16),lamp=.75,fill=(190,(1,.80,.66)),ex=.25,neon=1),
 night=dict(sky=2.2,win=(70,(.42,.52,1)),sun=None,lamp=1.15,fill=(75,(1,.80,.62)),ex=.5,neon=1.1))[TOD]
LAMP=T['lamp']; NK=T['neon']
def track(p,to,power,col=(1,.86,.70),size=45):
    d=(Vector(to)-Vector(p)).normalized(); q=Vector(p); cyl(q-d*.16,q+d*.04,.05,BLACK,20,.062); cyl(q-d*.06,(p[0],p[1],H-.38),.009,BLACK,8); e=cyl(q+d*.034,q+d*.0385,.048,emit('bulb',col,4+14*LAMP),20); e.visible_shadow=False; e.visible_diffuse=False; spot(q+d*.06,to,power*LAMP,col,size)
def names(n): return [p[0] for p in lib(n)]
def fit(name,M,size,ax=0,only=None,spin=0,tilt=0,anchor='bottom'):
    """place a model so its size along one axis is `size` meters, whatever units it came in"""
    P=[p for p in lib(name) if not only or only(p)]; R=Matrix.Rotation(rad(tilt),4,'X')@Matrix.Rotation(rad(spin),4,'Z'); pts=[R@m@Vector(c) for _,_,m,b in P for c in b]; lo=Vector([min(p[i] for p in pts) for i in range(3)]); hi=Vector([max(p[i] for p in pts) for i in range(3)]); k=size/(hi-lo)[ax]; c=(lo+hi)/2
    piv=Vector((c.x,c.y,lo.z)) if anchor=='bottom' else Vector((c.x,hi.y,c.z)); X=M@Matrix.Scale(k,4)@Matrix.Translation(-piv)@R; out=[]
    for n,d,m,b in P: o=bpy.data.objects.new(n,d); C.objects.link(o); o.matrix_world=X@m; out.append(o)
    return out
def recolor(objs,hue=.5,sat=1,val=1):
    for o in objs:
        o.data=o.data.copy()
        for i,m in enumerate(o.data.materials):
            if not m: continue
            m=m.copy(); o.data.materials[i]=m; t=m.node_tree
            for b in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
                s=b.inputs['Base Color']; h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=hue; h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=val
                if s.links: t.links.new(s.links[0].from_socket,h.inputs['Color'])
                else: h.inputs['Color'].default_value=s.default_value
                t.links.new(h.outputs[0],s)
# ======================= shell =======================
def plaster(col=(.74,.72,.68),paintimg=None):
    m,t,b=nodes('plaster'); L=t.links.new; inp(b,Roughness=.82); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=12; g=t.nodes.new('ShaderNodeTexCoord'); L(g.outputs['Object'],n.inputs['Vector']); r=t.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value=.88; r.inputs[4].default_value=1.06; L(n.outputs[0],r.inputs[0]); x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*col,1); L(r.outputs[0],x.inputs[7]); out=x.outputs[2]
    if paintimg:
        uv=t.nodes.new('ShaderNodeUVMap'); uv.uv_map='paint'; p=tx(t,paintimg,ext='CLIP'); L(uv.outputs[0],p.inputs[0]); y=t.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; L(p.outputs[1],y.inputs[0]); L(out,y.inputs[6]); L(p.outputs[0],y.inputs[7]); out=y.outputs[2]
    L(out,b.inputs['Base Color']); n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=34; n2.inputs['Detail'].default_value=8; L(g.outputs['Object'],n2.inputs['Vector']); q=t.nodes.new('ShaderNodeBump'); q.inputs['Distance'].default_value=.004; q.inputs['Strength'].default_value=.5; L(n2.outputs[0],q.inputs['Height']); L(q.outputs[0],b.inputs['Normal']); return m
def wall(w,u0,u1,z0,z1,mat,tile=1.75,paint=False):
    M=frame(w,0,0); uv=[(u/tile,z/tile) for u,z in ((u0,z0),(u1,z0),(u1,z1),(u0,z1))]; o=obj('wall'+w,[(u0,0,z0),(u1,0,z0),(u1,0,z1),(u0,0,z1)],[(0,1,2,3)],mat,uv,M)
    if paint:
        l=o.data.uv_layers.new(name='paint')
        for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): l.data[i].uv=q
PL=plaster(); brick=pbr('brick_wall_001',val=1.35,sat=.68,bump=.02)
wall('N',X0,X1,0,H,brick); wall('E',-Y1,-Y0,0,H,PL); wall('S',-X1,-X0,0,H,plaster((.78,.77,.74),'art/southpaint.png'),paint=True)
U0,U1,Z0,Z1=-3.0,5.4,.45,4.75
for a,b,c,d in ((Y0,U0,0,H),(U1,Y1,0,H),(U0,U1,0,Z0),(U0,U1,Z1,H)): wall('W',a,b,c,d,PL)
fl=pbr('wood_floor_worn',val=.60,sat=.60,rough=(.10,.58),bump=.003,coat=.12); t=2.2
obj('floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],[(0,1,2,3)],fl,[(Y0/t,X0/t),(Y0/t,X1/t),(Y1/t,X1/t),(Y1/t,X0/t)])
obj('ceil',[(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],[(0,1,2,3)],plaster((.80,.79,.76)))
BEAM=pbr('wood_floor_worn',val=.55,sat=.7,bump=.004)
for y in (-4.8,-2.4,0,2.4,4.8): box(at(0,y),14,.2,.36,BEAM,z=H-.36,bev=.01,uvs=1.5)
SK=flat('skirt',(.62,.60,.56),.5)
for s,L in (('N',14),('E',12),('S',14),('W',12)): box(frame(s,0,0,.012),L,.024,.2,SK)
# tall steel windows
bays=3; pil=.34; bw=(U1-U0-pil*(bays-1))/bays; M=frame('W',0,0,-.12)
for i in range(bays):
    a=U0+i*(bw+pil); c=a+bw/2
    for x in (a,a+bw): box(M,.07,.26,Z1-Z0,BLACK,x=x,z=Z0)
    for z in (Z0-.01,Z1-.06): box(M,bw+.07,.26,.07,BLACK,x=c,z=z)
    for k in range(1,4): box(M,.028 if k!=2 else .05,.06,Z1-Z0,BLACK,x=a+bw*k/4,z=Z0)
    for k in range(1,6): box(M,bw,.06,.028 if k!=4 else .05,BLACK,x=c,z=Z0+(Z1-Z0)*k/6)
    if i<bays-1: wall('W',a+bw,a+bw+pil,Z0,Z1,PL); cyl((X0+.12,a+bw+pil/2,0),(X0+.12,a+bw+pil/2,H),.12,flat('iron',(.70,.68,.64),.45),32); [cyl((X0+.12,a+bw+pil/2,z),(X0+.12,a+bw+pil/2,z+.1),.17,flat('iron',(.70,.68,.64),.45),32) for z in (0,H-.1)]
box(frame('W',(U0+U1)/2,Z0-.05,.12),U1-U0+.2,.36,.05,OAK,bev=.008)
sky=quad(frame('W',1.1,2.44,-9),27,13.5,screen(f'art/sky_{TOD}.png',T['sky'],False)); sky.visible_diffuse=False; sky.visible_shadow=False
for i in range(bays): c=U0+i*(bw+pil)+bw/2; area((X0-.3,c,(Z0+Z1)/2+.2),(0,c*.6,1.0),bw,Z1-Z0,T['win'][0]/3,T['win'][1])
if T['sun']:
    e,col,el,az=T['sun']; l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=col; l.angle=rad(.9); o=bpy.data.objects.new('sun',l); C.objects.link(o); d=Vector((math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(az))*math.cos(rad(el)),-math.sin(rad(el)))); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
DUCT=flat('duct',(.62,.63,.65),.28,1)
a,b=(X0,3.6,H-.62),(X1,3.6,H-.62); cyl(a,b,.2,DUCT,40); [cyl((x-.02,3.6,H-.62),(x+.02,3.6,H-.62),.214,STEEL,40) for x in np.arange(X0+.6,X1,1.1)]
for ax in (((-6,-3.3),(6,-3.3)),((4.2,-5.4),(4.2,5.2)),((-6,3.0),(3.6,3.0))): cyl((*ax[0],H-.39),(*ax[1],H-.39),.018,BLACK,8)
# ======================= NORTH: neon, desk, pegboard, dashboards =======================
cs=contours(IMG+'logo.png',4.3,eps=1.1); NZ=3.3; shape(cs,.012,.006,emit('neon',(1,.075,.018),3.6*NK),frame('N',0,NZ,.16)); shape(cs,.05,0,BLACK,frame('N',0,NZ,.095),'back')
for z in (-.28,.28): cyl((-1.9,Y1-.03,NZ+z),(1.9,Y1-.03,NZ+z),.012,DKSTEEL,10)
area((0,Y1-.35,NZ),(0,Y1,NZ),3.5,.5,40*NK,(1,.17,.06)); area((0,Y1-.4,NZ-.1),(0,0,.6),3.6,.6,80*NK,(1,.2,.08))
D=at(0,5.15); DZ=.76; box(D,4.3,.95,.055,OAK,z=DZ-.055,bev=.008,uvs=1.6)
for x in (-2.0,2.0):
    for y in (-.4,.4): box(D,.06,.06,DZ-.055,BLACK,x,y)
    box(D,.06,.8,.06,BLACK,x)
monitor(0,5.33,0,1.36,.765,'art/reel.jpg',1.36); monitor(-1.06,5.19,22,.52,.87,'art/code.png',1.36,1.2); monitor(1.1,5.21,-22,.86,.49,WORK+'tees3.webp',1.27,1.2)
box(at(0,4.85),.46,.14,.018,PLASTIC,z=DZ,bev=.006); K1=flat('k',(.05,.05,.055),.5); K2=flat('k2',(.9,.22,.1),.5)
for r in range(5):
    for c in range(15): box(at(0,4.85),.0245,.021,.011,K2 if (r,c) in ((0,0),(4,14),(2,0)) else K1,-.203+c*.029,.048-r*.024,DZ+.017,bev=.003,seg=1)
box(at(.02,4.85),1.1,.4,.004,fabric((.02,.02,.025)),z=DZ,bev=.002); box(at(.4,4.84,0,-8),.062,.105,.034,PLASTIC,z=DZ+.004,bev=.016,seg=4)
put('desk_lamp_arm_01',at(-1.72,5.35,DZ+.08,-60)); spot((-1.54,5.07,1.5),(-1.3,4.9,.76),14*LAMP,(1,.75,.5),80); speaker(-1.45,5.42,DZ,14,.34) if 0 else None
on('office_notepads',-.72,4.83,14,s=.55); on('Camera_01',.78,4.86,-30); put('mid_century_lounge_chair',at(-.1,4.0,0,160),s=.95)
for k in range(6): wire([(-.7+k*.25,5.5,.74),(-.6+k*.28,5.65,.35),(-.2+k*.2,5.8,.12),(1.6,5.9,.05)],.005,BLACK)
def mac1(p): # one of the three Macs in that model
    ys=sorted({round(min((m@Vector(c)).y for c in b),1) for _,_,m,b in lib('mac84')}); y=min((p[2]@Vector(c)).y for c in p[3]); return y<ys[0]+28
fit('mac84',at(1.82,5.22,DZ,0),.52,1,mac1,spin=-110)
# dashboards
for i,z in enumerate((3.12,2.16,1.2)): M=frame('N',-6.05,z,.06); box(M,1.46,.06,.94,PLASTIC,z=-.47,bev=.01); quad(M,1.40,.875,screen(WORK+f'dash{i+1}.webp',1.5),y=-.032)
# pegboard
PX_,PZ,PW,PH=-3.98,2.2,2.2,1.5; M=frame('N',PX_,PZ,.05); box(M,PW,.03,PH,flat('peg',(.82,.79,.72),.6),z=-PH/2,bev=.004); hol=flat('hole',(.05,.045,.04),.9)
hv=[];hf=[]
for i in range(43):
    for j in range(29):
        x,z=-PW/2+.05+i*.05,-PH/2+.05+j*.05; n=len(hv); hv+=[(x+.006*math.cos(k*math.pi/4),-.0155,z+.006*math.sin(k*math.pi/4)) for k in range(8)]; hf.append(tuple(range(n,n+8)))
obj('holes',hv,hf,hol,None,M); framec=OAK
for x in (-1,1): box(M,.05,.06,PH+.1,framec,x*(PW/2+.025),0,-PH/2-.05)
for z in (-1,1): box(M,PW,.06,.05,framec,0,0,z*(PH/2+.025)-.025)
def hook(u,z): m=M@Vector((u,-.015,z)); cyl(m,m+Vector((0,-.07,0)),.004,STEEL,8)
def flatmount(n,u,z,size,ax=0,only=None,tilt=90,spin=0,d=.05): # lay a tabletop model against the board
    fit(n,frame('N',PX_+u,PZ+z,.05+d),size,ax,only,spin,tilt,'back'); hook(u-.06,z+.09); hook(u+.06,z+.09)
pad=lambda p:not re.search('cable|cord|wire|plug',p[0],re.I)
flatmount('nespad',-.72,.43,.42,0,tilt=0); flatmount('snespad',.02,.36,.95,0); flatmount('handheld',.78,.40,.42,2,tilt=0); flatmount('ds',-.74,-.02,.34,0,tilt=0); flatmount('glove',.18,-.12,.62,0); flatmount('gb',.80,-.16,.34,2,tilt=0)
for i,u in enumerate((-.82,-.5,-.18)): box(M,.2,.045,.15,flat('cart',[(.55,.55,.57),(.12,.12,.14),(.75,.6,.1)][i],.5),u,-.04,-.62,bev=.01); quad(M,.15,.09,picture(f'art/lp{i+5}.png'),u,-.064,-.535)
box(M,1.0,.12,.02,OAK,-.5,-.07,-.645); box(M,.8,.14,.02,OAK,.62,-.08,-.62)
def glowbox(objs,c,s):
    for o in objs:
        o.data=o.data.copy()
        for i,m in enumerate(o.data.materials):
            m=m.copy(); o.data.materials[i]=m
            for b in [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s
glowbox(fit('qblock',frame('N',PX_+.42,PZ-.6,.14),.17,0),(1,.42,.02),.35); fit('popmario',frame('N',PX_+.72,PZ-.6,.14),.2,2)
area((PX_,Y1-.5,PZ+1.1),(PX_,Y1,PZ-.1),2.0,.1,26*LAMP+8,(1,.88,.7)); box(frame('N',PX_,PZ+.86,.12),2.0,.1,.03,BLACK)
# media console under it
cx,cy=-3.98,5.62; box(at(cx,cy),2.3,.5,.46,BEAM,z=.12,bev=.008,uvs=1.4); [box(at(cx,cy),.05,.4,.12,BLACK,x) for x in (-1.05,1.05)]; [box(at(cx,cy),.72,.012,.38,OAK,x,-.256,.16,bev=.003) for x in (-.76,0,.76)]
put('Television_01',at(cx-.15,cy-.02,.58,0),s=1.15); quad(at(cx-.15,cy-.02,.58)@Matrix.Scale(1.15,4),.375,.29,screen('art/tv3.png',2.0),-.075,-.236,.235)
fit('snes',at(cx+.58,cy-.12,.58,0),.5,0,spin=0); fit('helmet',at(cx+.95,cy,.58,-12),.28,2)
# neon burger over the pegboard
for pts in contours('art/burger.png',1.0,eps=1.2):
    if len(pts)>6: Q=frame('N',PX_,4.0,.09); wire([Q@Vector((x,0,y)) for x,y in pts+pts[:2]],.011,emit('nb',(.01,.36,1),4*NK),False)
area((PX_,Y1-.3,4.0),(PX_,Y1,4.0),.9,.9,24*NK,(.1,.55,1))
# branding board
framed(frame('N',3.35,2.35),1.75,1.225,picture('art/board.png',.8),.045,.0,OAK); area((3.35,Y1-.6,3.3),(3.35,Y1,2.3),1.6,.1,22*LAMP+6,(1,.9,.75))
put('steel_frame_shelves_02',at(2.55,5.7,0),s=.01) if 0 else None
# ======================= NORTH-EAST: AMG showroom =======================
KX,KY=5.15,4.45; KR=-49.2; GL=flat('gloss',(.012,.012,.014),.06,0); 
cyl((KX,KY,0),(KX,KY,.11),1.35,GL,96); cyl((KX,KY,.112),(KX,KY,.118),1.345,GL,96); cyl((KX,KY,.02),(KX,KY,.05),1.372,emit('rim',(.85,.92,1),5),96)
K=at(KX,KY,.12,KR); box(K,.95,.5,.03,BLACK,bev=.01); box(K,.62,.16,1.0,GL,z=.03,bev=.02); box(K,.5,.02,.012,emit('kl',(.8,.04,.03),5),0,-.085,.72)
KT=K@Matrix.Translation((0,-.06,1.62))@Matrix.Rotation(rad(-6),4,'X'); box(KT,1.86,.07,1.09,PLASTIC,z=-.545,bev=.012); quad(KT,1.78,1.006,screen(IMG+'room/amg3.webp',1.15),y=-.0365); print('KIOSK',[round(v,4) for v in KT@Vector((0,-.04,0))])
track((4.2,2.6,H-.5),(KX,KY,1.3),150,(.95,.97,1),50); track((4.2,4.0,H-.5),(KX+.3,KY+.4,.2),110,(.95,.97,1),60)
# ======================= EAST: blueprints, gallery, Jordans =======================
WF=flat('wf',(.80,.79,.76),.35)
for y,n in ((3.62,'bp_bat'),(2.52,'bp_mac'),(1.42,'p_exploded')): framed(frame('E',-y,2.45,.012),.84,1.05,picture(f'art/{n}.png',.6),.028,.035,BLACK)
for y,z,n in ((.28,3.1,1),(-.98,3.1,2),(-2.24,3.1,3),(-.35,2.06,4),(-1.61,2.06,5)): framed(frame('E',-y,z,.012),.97,.97*347/517,picture(f'../../img/work/way{n}.webp',.55,0,glow=.06),.03,.075,BLACK)
for y in (3.1,1.6,.1,-1.4): track((4.2,y,H-.5),(X1,y,2.4),120,(1,.94,.86),58)
JY,JW,JB=-4.35,2.85,.62; J=frame('E',-JY,0,0); SH=flat('shelf',(.055,.055,.06),.4); box(J,JW,.02,2.42,flat('jb',(.10,.10,.11),.6),0,-.01,JB)
for x in (-JW/2,-JW/6,JW/6,JW/2): box(J,.03,.36,2.42,SH,x,-.18,JB)
for k in range(5): box(J,JW+.03,.36,.03,SH,0,-.18,JB+k*.6-.0)
for k in range(1,5): box(J,JW-.1,.015,.012,emit('jl',(1,.93,.82),10),0,-.33,JB+k*.6-.013); area(J@Vector((0,-.3,JB+k*.6-.03)),J@Vector((0,-.12,JB+k*.6-.6)),JW-.1,.04,20,(1,.93,.84))
def shoe(c,r,model,hue=.5,sat=1,val=1,spin=0,only=None,ax=0,size=.40):
    z=JB+(3-r)*.6+.03; x=(c-1)*JW/3; o=[]
    for dx,dy,q in (((-.05,-.24,-6),(.09,-.12,8)) if model not in('aj_bw',) else ((0,-.18,0),)): o+=fit(model,J@Matrix.Translation((x+dx,dy,z))@Matrix.Rotation(rad(q),4,'Z'),size,ax,only,spin)
    if (hue,sat,val)!=(.5,1,1): recolor(o,hue,sat,val)
print('AJ',{n:names(n)[:8] for n in ('aj_chi','aj_blue','aj_mid','aj_toe','aj_bw')})
blue=lambda p:True
shoe(0,0,'aj_chi'); shoe(1,0,'aj_chi',.565,1.25,1.5); shoe(2,0,'aj_chi',.12,1.1,.8)
shoe(0,1,'aj_toe'); shoe(1,1,'aj_bw',size=.62); shoe(2,1,'aj_mid',spin=90)
shoe(0,2,'aj_chi',.5,0,.75); shoe(1,2,'aj_toe',.12,1,.8); shoe(2,2,'aj_chi',.5,1.25,1.15)
shoe(0,3,'aj_mid',.5,.1,.9,spin=90); shoe(1,3,'aj_bw',.5,1,1,size=.62); shoe(2,3,'aj_toe',.5,0,1)
BXC=[(.55,.03,.03),(.02,.02,.022),(.42,.42,.43),(.6,.2,.04)]
for i in range(9): box(J,.34,.24,.125,flat('sb',BXC[(i*3+i//3)%4],.5),-1.15+(i//3)*.40+random.uniform(-.01,.01),-.2,JB-.6+(i%3)*.127+.0,bev=.003) if 0 else box(J,.34,.24,.125,flat('sb',BXC[(i*3+i//3)%4],.5),-1.15+(i//3)*.40,-.2,.02+(i%3)*.127,bev=.003)
recolor(fit('basketball',J@Matrix.Translation((.95,-.2,.02)),.25,2),.45,1.15,.8); track((4.2,JY,H-.5),(X1,JY,1.8),120,(1,.94,.86),55)
def pennantq(w,u,z,r,im,s=1.15): quad(frame(w,u,z,.02)@Matrix.Rotation(rad(r),4,'Y'),s,s*.373,picture(im,.9,0,True))
pennantq('E',4.0,3.62,-5,'art/pen_knicks.png'); pennantq('E',4.95,3.98,4,'art/pen_mets.png')
# ======================= SOUTH: tees, hip-hop, apps =======================
tee('deadmeat',-5.0,2.1,1.1); tee('mindblown',-3.85,2.1,1.1); tee('thinkDifferently',-2.7,2.1,1.1); [deck(-6.65+i*.27,2.4,0,0) for i in range(4)]
TEE=contours(IMG+'room/tee-deadmeat.webp',.62,eps=1.5); rx,ry=-1.75,-5.15
for s_ in (-1,1): cyl((rx+s_*.95,ry,.06),(rx+s_*.95,ry,1.72),.018,BLACK,14); cyl((rx+s_*.95,ry-.3,.06),(rx+s_*.95,ry+.3,.06),.018,BLACK,14)
cyl((rx-.95,ry,1.72),(rx+.95,ry,1.72),.018,BLACK,14)
for i in range(19): hang(rx-.84+i*.093,ry,1.68,90+random.uniform(-16,10),COL[(i*7+i//4)%10])
tbx,tby=4.2,-5.2; box(at(tbx,tby),2.5,.75,.05,OAK,z=.80,bev=.008,uvs=1.5); [box(at(tbx,tby),.05,.65,.8,BLACK,x) for x in (-1.15,1.15)]; tz=.85
for i in range(5): stack(tbx-1.0+i*.38,tby-.08,tz,4+(i*2)%5)
on('spray_paint_bottles',tbx+.98,tby+.12,20); on('spray_paint_bottles_02',tbx+.8,tby+.26,160); fit('joker',at(tbx+1.05,tby-.18,tz,170),.26,2)
put('wooden_ladder_02',at(.15,-5.05,0,75),s=1.25); canvas(2.35,-5.55,180,.9,1.12,paint(IMG+'room/mt-mark.png',(225,60,110),(20,20,26),'art/c1.png'),9); canvas(1.75,-5.4,190,.7,.87,paint('art/burger.png',(250,190,40),(25,25,30),'art/c2.png'),14)
for x,y,r,n in ((-.5,-4.95,0,'spray_paint_bottles_02'),(.95,-4.8,20,'spray_paint_bottles'),(1.1,-5.0,140,'spray_paint_bottles_02')): put(n,at(x,y,0,r))
on('wooden_stool_01',1.5,-4.55,0)
# hip-hop corner: two Technics, a mixer, records
hx,hy=-3.85,-5.55; KW=2.4; box(at(hx,hy,0,180),KW,.5,.04,OAK,z=.86,bev=.006); box(at(hx,hy,0,180),KW,.5,.04,OAK,z=.06)
for i in range(6): box(at(hx,hy,0,180),.03,.48,.8,OAK,-KW/2+.015+i*(KW-.03)/5,0,.08)
box(at(hx,hy,0,180),KW,.48,.03,OAK,z=.46)
for c in range(5):
    for r in range(2):
        if (c,r) in ((2,1),): continue
        x=-KW/2+.04+c*(KW-.03)/5
        while x<-KW/2+(c+1)*(KW-.03)/5-.02: q=random.choice(BOOK); box(at(hx,hy,0,180),.006,.31,.31,flat('lps',[v*random.uniform(.7,1.6) for v in q],.4),x,-.06,.1+r*.39,bev=0); x+=.0085
for dx in (-.62,.62): fit('technics',at(hx+dx,hy+.02,.90,180),.47,0)
MX=at(hx,hy+.02,.90,180); box(MX,.30,.36,.09,PLASTIC,bev=.006)
for i in range(3):
    for j in range(4): q=MX@Vector((-.09+i*.09,-.02+j*.045,.09)); cyl(q,q+Vector((0,0,.018)),.011,STEEL if j else K2,16)
    box(MX,.008,.09,.004,STEEL,-.09+i*.09,-.1,.09,bev=0); box(MX,.026,.014,.02,WHITE,-.09+i*.09,-.1+i*.02,.092)
for dx in (-1.02,1.02): speaker(hx+dx,hy-.02,.90,180-(12 if dx<0 else -12),.46)
fit('headphones',at(hx-.02,hy+.22,.06+.83,200),.17,0) if 0 else None
box(at(hx-.75,hy+.42,0,200),.36,.36,.33,flat('crate',(.10,.28,.5),.6),bev=.01) if 0 else records(hx+.75,hy+.75,172); records(hx+.2,hy+.8,186)
framed(frame('S',3.2,2.35,.012),.82,1.16,picture('art/p_rap.png',.6),.028,.03,BLACK); framed(frame('S',4.3,2.35,.012),.82,1.16,picture('art/p_gone.png',.6),.028,.03,BLACK)
Q=frame('S',3.75,3.5,.05); box(Q,2.1,.08,.66,BLACK,z=-.33,bev=.008); quad(Q,2.05,.635,screen('art/p_queens.png',.9+.5*LAMP,False),y=-.042)
for i in range(3): framed(frame('S',5.35,3.05-i*.0,.01),.01,.01,MATTE) if 0 else None
# apps shelf
sx,sy=-5.95,-5.62; AS='S'; ASM=at(sx,sy,0,180)
for x in (-.68,.68):
    for y in (-.19,.19): box(ASM,.03,.03,2.2,BLACK,x,y)
for z in (.14,.72,1.3,2.17): box(ASM,1.36,.42,.035,OAK,z=z)
def crt(x,z,im,s,r): P=ASM@Matrix.Translation((x,0,z))@Matrix.Rotation(rad(r),4,'Z'); put('Television_01',P,s=s); quad(P@Matrix.Scale(s,4),.375,.29,screen(im,2.0),-.075,-.236,.235)
crt(-.33,1.335,'art/tv1.png',1.08,5); crt(.33,1.335,'art/tv2.png',1.08,-5); crt(-.3,.755,'art/tv3.png',1.0,4)
for q in range(9): put('baseball_01',ASM@Matrix.Translation((.3+random.uniform(-.14,.14),random.uniform(-.12,.1),.757)))
books(sx-.35,sy,.175,.55,180); records(sx+.35,sy+.02,180) if 0 else None; put('plastic_crate_01',ASM@Matrix.Translation((.34,0,.175))@Matrix.Rotation(rad(90),4,'Z'))
Q=ASM@Matrix.Translation((0,0,2.5)); box(Q,1.3,.12,.46,BLACK,z=-.23,bev=.01); quad(Q,1.24,.40,screen('art/stormbox.png',2.2,False),y=-.0615)
put('baseball_bat',at(-5.1,-5.8,0,0)@Matrix.Rotation(rad(8),4,'X'))
for x,to in ((-5.6,-5.9),(-3.8,-3.85),(-1.6,-1.6),(.6,.5),(2.8,2.8),(4.8,4.9)): track((x,-3.3,H-.5),(to,Y0,2.2),130,(1,.90,.76),58)
# arcade
fit('pacman',at(-6.45,-4.15,0,90),1.75,2); area((-5.9,-4.15,1.2),(-4,-4.0,.8),.4,.4,9,(1,.8,.3))
# ======================= WEST: lounge by the windows =======================
rug=pbr('quatrefoil_jacquard_fabric',tint=(.30,.55,.75),val=.75,sat=.25,bump=.004); box(at(-4.35,1.35,0,1),3.3,4.1,.014,rug,z=.001,bev=.005,uvs=.7)
put('sofa_02',at(-5.75,1.35,0,90),s=1.36); put('throw_pillows_01',at(-5.65,.55,drop(-5.55,.6),80),only=lambda n:n.endswith('1'),s=.9)
put('modern_coffee_table_01',at(-4.0,1.35,.015,0),s=1.3); fit('pizza',at(-3.98,1.75,drop(-3.98,1.75),70),.62,0); fit('burger',at(-4.05,.95,drop(-4.05,.95),0),.22,0); on('gamepad',-3.85,1.2,60,below=1.2)
fit('eames',at(-3.3,3.45,0,150),.92,0,spin=0) ; put('modern_arm_chair_01',at(-3.6,-1.0,0,172),s=.98)
on('potted_plant_01',-6.45,5.5,0,s=1.35); on('potted_plant_01',-6.4,-2.55,80,s=1.1); on('potted_plant_02',-6.3,3.75,10,s=1.3)
for x,y in ((-4.2,.5),(-4.2,2.2)): put('hanging_industrial_lamp',at(x,y,H-.38),anchor='top',s=1.0); spot((x,y,H-1.65),(x,y,0),62*LAMP,(1,.76,.5),115,.1)
# ======================= middle: the Batmobile on a plinth, boards, pops =======================
PXX,PYY=3.15,.55; box(at(PXX,PYY,0,-78),.95,.5,.86,WF,bev=.004); box(at(PXX,PYY,0,-78),.93,.48,.02,GL,z=.86); fit('batmobile',at(PXX,PYY,.88,-78-12),.80,0); track((2.4,-.6,H-.5),(PXX,PYY,1),70,(1,.95,.9),24) if 0 else spot((2.2,-.4,H-.5),(PXX,PYY,1),70*LAMP+30,(1,.95,.9),26)
fit('batlight',at(6.45,1.45,0,-60),.5,0); skate(-.6,-2.8,68); skate(1.75,3.15,-35); on('boombox',2.75,-4.95,170,below=.5) if 0 else None
put('boombox',at(hx+.02,hy-.05,.50,180),s=.6)
def pop(M,k,s=.17):
    """a little vinyl figure: big head, small body"""
    X=M@Matrix.Scale(s/.2,4); c=dict(bat=((.02,.02,.025),(.10,.10,.11),(.02,.02,.025)),joker=((.80,.78,.74),(.20,.04,.28),(.03,.25,.06)),mickey=((.72,.52,.38),(.55,.02,.02),(.01,.01,.01)),cookie=((.02,.12,.62),(.02,.12,.62),None),elmo=((.65,.02,.01),(.65,.02,.01),None),bugs=((.42,.43,.46),(.42,.43,.46),None),spidey=((.60,.01,.01),(.02,.06,.35),None),iron=((.50,.01,.01),(.50,.01,.01),None),daffy=((.015,.015,.018),(.015,.015,.018),None),bird=((.85,.60,.02),(.85,.60,.02),None),cap=((.03,.10,.40),(.03,.10,.40),None))[k]
    V=lambda n,q:flat('v_'+n,q,.28); hd,bd,hr=V('h',c[0]),V('b',c[1]),V('x',c[2]) if c[2] else None; BK,WH=V('bk',(.005,.005,.005)),V('wh',(.85,.85,.83))
    box(X,.05,.035,.06,bd,0,0,.025,bev=.012,seg=4); [box(X,.02,.028,.03,V('f',(.7,.5,.02)) if k in('mickey','bird') else bd,x,-.002,0,bev=.006) for x in (-.015,.015)]; [box(X,.016,.02,.045,bd if k!='bugs' else hd,x,0,.035,bev=.007) for x in (-.033,.033)]
    box(X,.115,.095,.10,hd,0,0,.082,bev=.034,seg=6)
    def ball(x,y,z,r,m,sy=1,sz=1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=20,ring_count=12); o=bpy.context.object; smooth(o); o.data.materials.append(m); o.matrix_world=X@Matrix.Translation((x,y,z))@Matrix.Diagonal((1,sy,sz,1))
    if k in('cookie','elmo','bird'): [ball(x,-.03,.185,.019,WH) for x in (-.02,.02)]; [ball(x+.004,-.048,.187,.007,BK) for x in (-.02,.02)]; ball(0,-.052,.128,.014 if k!='elmo' else .016,V('n',(.9,.3,.02)),1.6 if k=='bird' else 1) if k!='cookie' else box(X,.06,.01,.02,BK,0,-.046,.10,bev=.004)
    elif k in('spidey','iron'): [ball(x,-.046,.135,.017,WH if k=='spidey' else V('e',(.6,.85,1)),.3,.9) for x in (-.026,.026)]
    else: [ball(x,-.047,.128,.012,BK,.5) for x in (-.027,.027)]
    if k=='iron': box(X,.075,.02,.07,V('g',(.75,.48,.06)),0,-.041,.095,bev=.009)
    if k=='bat': box(X,.07,.02,.032,V('s',(.72,.50,.38)),0,-.041,.088,bev=.008); [cyl(X@Vector((x,0,.17)),X@Vector((x*1.1,0,.215)),.014*s/.2,hd,14,.001) for x in (-.04,.04)]; box(X,.10,.008,.085,hd,0,.024,.0,bev=.003); [ball(x,-.05,.135,.011,WH,.3,.7) for x in (-.026,.026)]
    if k=='joker': box(X,.12,.075,.035,hr,0,.014,.155,bev=.016); box(X,.05,.006,.012,V('r',(.6,.02,.02)),0,-.0485,.10,bev=.003)
    if k=='mickey': [ball(x,.005,.197,.034,hr,.4) for x in (-.056,.056)]; box(X,.118,.07,.07,hr,0,.02,.117,bev=.03,seg=5); ball(0,-.055,.115,.011,BK)
    if k=='bugs': [box(X,.022,.012,.10,hd,x,.01,.17,bev=.006) for x in (-.022,.022)]; box(X,.06,.02,.035,WH,0,-.042,.088,bev=.012)
    if k=='daffy': box(X,.05,.05,.016,V('o',(.9,.35,.02)),0,-.065,.105,bev=.007)
    if k=='cap': box(X,.08,.02,.04,V('s',(.72,.50,.38)),0,-.041,.083,bev=.008); ball(0,-.02,.05,.016,WH,.6)
for k,y in (('mickey',-2.55),('cookie',-2.2),('bugs',-.95),('elmo',3.05),('bird',3.4),('daffy',4.9)): pop(at(X0+.22,y,Z0,90),k,.24)
for k,x,y,r in (('bat',-1.42,5.0,12),('joker',-1.22,4.86,4),('spidey',1.28,4.9,-12)): pop(at(x,y,DZ,r),k,.18)
pop(at(hx-.33,hy+.08,.90,180),'cap',.2) if 0 else None
for k,u in (('spidey',-1.0),('iron',-.2),('cap',.2),('bat',.65)): pop(J@Matrix.Translation((u,-.18,JB+2.43)),k,.24)
pop(ASM@Matrix.Translation((.12,-.1,2.205)),'iron',.01) if 0 else None; pop(at(-4.15,1.28,drop(-4.15,1.28,1.2),70),'cookie',.18)
z=H-.5; string((X0+.2,-3.2,z),(1.0,-3.0,z),.5,15); string((X0+.2,4.2,z),(1.6,2.6,z),.45,15)
BM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2+9*LAMP
on('dirty_football',-2.2,-3.2,0) if 0 else None; put('korean_fire_extinguisher_01',at(6.7,-2.75,0,-90),s=.95) if 0 else None
# ======================= render =======================
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*T['win'][1],1); w.node_tree.nodes['Background'].inputs[1].default_value=.15
area((.6,0,H-.45),(.6,0,0),10,9,*T['fill'])
tail=src[src.index("cd=bpy.data.cameras.new('cam')"):].replace("arg.get('e',.6)","arg.get('e',T['ex'])"); exec(tail)
