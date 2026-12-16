import bpy,os,sys,math,random,json
import numpy as np, cv2
from mathutils import Vector,Matrix,noise
from math import radians as rad
random.seed(11); A=os.path.abspath; IMG='src/'
arg=dict(a.split('=') for a in sys.argv[1:] if '=' in a)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
X0,X1,Y0,Y1,H=-6.2,6.2,-5.6,6.0,4.6; EYE=1.65
# ---------- materials ----------
def nodes(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; return m,t,t.nodes['Principled BSDF']
def image(p,data=False):
    i=bpy.data.images.load(A(p),check_existing=True)
    if data: i.colorspace_settings.name='Non-Color'
    return i
def inp(b,**k):
    for n,v in k.items(): b.inputs[n.replace('_',' ')].default_value=v
def flat(n,col,rough=.5,metal=0,**k):
    m,t,b=nodes(n); inp(b,Base_Color=(*col,1),Roughness=rough,Metallic=metal,**k); return m
def emit(n,col,s):
    m,t,b=nodes(n); inp(b,Base_Color=(0,0,0,1),Emission_Color=(*col,1),Emission_Strength=s); return m
def tx(t,p,data=False,ext='REPEAT'):
    n=t.nodes.new('ShaderNodeTexImage'); n.image=image(p,data); n.extension=ext; return n
def screen(p,s=1.6,gloss=True):
    m,t,b=nodes('scr_'+os.path.basename(p)); n=tx(t,p); t.links.new(n.outputs[0],b.inputs['Emission Color']); inp(b,Base_Color=(.01,.01,.01,1),Emission_Strength=s,Roughness=.12 if gloss else .6); return m
def picture(p,rough=.5,coat=0,alpha=False,glow=0):
    m,t,b=nodes('pic_'+os.path.basename(p)); n=tx(t,p); t.links.new(n.outputs[0],b.inputs['Base Color']); inp(b,Roughness=rough,Coat_Weight=coat,Coat_Roughness=.06)
    if alpha: t.links.new(n.outputs[1],b.inputs['Alpha'])
    if glow: t.links.new(n.outputs[0],b.inputs['Emission Color']); inp(b,Emission_Strength=glow)
    return m
def pbr(name,tint=None,rough=(0,1),bump=.02,paint=None,val=1,sat=1,coat=0):
    d=f'tex/{name}/'; m,t,b=nodes(name+str(random.random())[2:6]); L=t.links.new; c=tx(t,d+'Diffuse.jpg'); out=c.outputs[0]
    h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=val; h.inputs['Saturation'].default_value=sat; L(out,h.inputs['Color']); out=h.outputs[0]
    if tint:
        x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L(out,x.inputs[6]); x.inputs[7].default_value=(*tint,1); out=x.outputs[2]
    r=tx(t,d+'Rough.jpg',True); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value,mr.inputs[4].default_value=rough; L(r.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
    if paint:
        uv=t.nodes.new('ShaderNodeUVMap'); uv.uv_map='paint'; p=tx(t,paint,ext='CLIP'); L(uv.outputs[0],p.inputs[0]); x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'
        ma=t.nodes.new('ShaderNodeMath'); ma.operation='MULTIPLY'; ma.inputs[1].default_value=.94; L(p.outputs[1],ma.inputs[0]); L(ma.outputs[0],x.inputs[0]); L(out,x.inputs[6]); L(p.outputs[0],x.inputs[7]); out=x.outputs[2]
    L(out,b.inputs['Base Color'])
    n=tx(t,d+'nor_gl.jpg',True); nm=t.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=1; L(n.outputs[0],nm.inputs[1]); nn=nm.outputs[0]
    if os.path.exists(d+'Displacement.jpg') and bump:
        q=tx(t,d+'Displacement.jpg',True); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=bump; L(q.outputs[0],bp.inputs['Height']); L(nn,bp.inputs['Normal']); nn=bp.outputs[0]
    L(nn,b.inputs['Normal']); inp(b,Coat_Weight=coat,Coat_Roughness=.12); return m
def fabric(col):
    m,t,b=nodes('fab'); inp(b,Base_Color=(*col,1),Roughness=.95,Sheen_Weight=.25); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=420; q=t.nodes.new('ShaderNodeBump'); q.inputs['Distance'].default_value=.0015; t.links.new(n.outputs[0],q.inputs['Height']); t.links.new(q.outputs[0],b.inputs['Normal']); return m
BLACK=flat('black',(.012,.013,.016),.38,.6); STEEL=flat('steel',(.32,.33,.35),.32,1); DKSTEEL=flat('dksteel',(.05,.053,.06),.45,.9); PLASTIC=flat('plastic',(.015,.015,.017),.35); WHITE=flat('white',(.75,.73,.69),.5); MATTE=flat('mat',(.022,.022,.024),.9)
OAK=pbr('wood_floor_worn',val=.62,sat=.85,bump=.002); 
# ---------- geometry ----------
def obj(n,v,f,m,uv=None,M=None):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new(n,me); C.objects.link(o); me.materials.append(m)
    if uv is not None:
        u=me.uv_layers.new(name='UVMap'); 
        for i,x in enumerate(uv): u.data[i].uv=x
    if M is not None: o.matrix_world=M
    return o
def frame(w,u,z,d=0):
    """local x: right, local -y: toward the viewer, z up. u measured rightwards as seen from inside."""
    p,r={'N':((u,Y1-d),0),'E':((X1-d,-u),-90),'S':((-u,Y0+d),180),'W':((X0+d,u),90)}[w]
    return Matrix.Translation((*p,z))@Matrix.Rotation(rad(r),4,'Z')
def at(x,y,z=0,r=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(rad(r),4,'Z')
def quad(M,w,h,m,x=0,y=0,z=0,uvs=None,n='quad'):
    a,b=w/2,h/2; return obj(n,[(x-a,y,z-b),(x+a,y,z-b),(x+a,y,z+b),(x-a,y,z+b)],[(0,1,2,3)],m,uvs or [(0,0),(1,0),(1,1),(0,1)],M)
def box(M,w,d,h,m,x=0,y=0,z=0,bev=.004,seg=2,n='box',uvs=1.):
    """z = bottom"""
    v=[(x+sx*w/2,y+sy*d/2,z+(h if sz else 0)) for sz in (0,1) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
    f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; o=obj(n,v,f,m,M=M); u=o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons:
        a=max(range(3),key=lambda i:abs(p.normal[i])); ax=[i for i in range(3) if i!=a]
        if (w,d,h)[ax[0]]<(w,d,h)[ax[1]]: ax=ax[::-1]
        for li in p.loop_indices: c=o.data.vertices[o.data.loops[li].vertex_index].co; u.data[li].uv=(c[ax[0]]/uvs,c[ax[1]]/uvs)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=min(bev,min(w,d,h)*.45); q.segments=seg; smooth(o)
    return o
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
def cyl(a,b,r,m,n=24,r2=None):
    a,b=Vector(a),Vector(b); d=b-a; r2=r if r2 is None else r2; M=Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); L=d.length
    v=[(math.cos(i*2*math.pi/n)*q,math.sin(i*2*math.pi/n)*q,z) for q,z in ((r,0),(r2,L)) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]; o=obj('cyl',v,f,m,M=M)
    for p in o.data.polygons[:-2]: p.use_smooth=True
    return o
def wire(pts,r,m,bez=True):
    c=bpy.data.curves.new('wire','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; s=c.splines.new('NURBS' if bez else 'POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    if bez: s.use_endpoint_u=True; s.order_u=3
    o=bpy.data.objects.new('wire',c); c.materials.append(m); C.objects.link(o); return o
def contours(path,w,chan=3,eps=.8,thr=128):
    a=cv2.imread(path,cv2.IMREAD_UNCHANGED); a=a[...,chan] if a.ndim==3 else a; a=cv2.copyMakeBorder(a,4,4,4,4,cv2.BORDER_CONSTANT,value=0); k=w/a.shape[1]; cs,_=cv2.findContours((a>thr).astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); out=[]
    for c in cs:
        if len(c)<24: continue
        c=c[:,0].astype(float); n=len(c); kr=np.ones(7)/7; c=np.stack([np.convolve(np.r_[c[-3:,i],c[:,i],c[:3,i]],kr,'valid') for i in (0,1)],1); c=cv2.approxPolyDP(c.astype('float32')[:,None],eps,True)[:,0]
        out.append([((x-a.shape[1]/2)*k,(a.shape[0]/2-y)*k) for x,y in c])
    return out
def shape(cs,ext,bev,m,M,n='shape'):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=2
    for pts in cs:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,pts): p.co=(*q,0,1)
    o=bpy.data.objects.new(n,c); c.materials.append(m); C.objects.link(o); o.matrix_world=M@Matrix.Rotation(rad(90),4,'X'); return o
# ---------- imported props ----------
CACHE={}
def lib(name):
    if name in CACHE: return CACHE[name]
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A(f'assets/{name}/{name}.gltf')); bpy.context.view_layer.update(); new=[o for o in bpy.data.objects if o not in old]
    r=[(o.name.split('.')[0],o.data,o.matrix_world.copy(),[tuple(c) for c in o.bound_box]) for o in new if o.type=='MESH']
    for o in new: bpy.data.objects.remove(o)
    CACHE[name]=r; return r
def put(name,M,only=None,s=1,anchor='bottom',flip=None):
    P=[p for p in lib(name) if not only or only(p[0])]; assert P,name
    pts=[m@Vector(c) for _,_,m,b in P for c in b]; lo=[min(p[i] for p in pts) for i in range(3)]; hi=[max(p[i] for p in pts) for i in range(3)]; c=[(a+b)/2 for a,b in zip(lo,hi)]
    piv=(c[0],c[1],lo[2]) if anchor=='bottom' else (c[0],hi[1],c[2]) if anchor=='back' else (c[0],c[1],hi[2]) if anchor=='top' else (0,0,0)
    T=M@Matrix.Scale(s,4)@Matrix.Translation([-q for q in piv]); R=[]
    for n,d,m,b in P: o=bpy.data.objects.new(n,d); C.objects.link(o); o.matrix_world=T@m; R.append(o)
    return R
def drop(x,y,z=4.):
    """height of whatever is under this point"""
    bpy.context.view_layer.update(); r=S.ray_cast(bpy.context.view_layer.depsgraph,(x,y,z),(0,0,-1)); return r[1].z if r[0] else 0
def on(name,x,y,r=0,below=4.,**k): return put(name,at(x,y,drop(x,y,below),r),**k)
def levels(x,y,z=4.):
    o=[]
    while z>.02 and len(o)<12:
        q=drop(x,y,z)
        if q<=.01: break
        o.append(round(q,3)); z=q-.06
    return o
def spot(p,to,power,col=(1,.82,.62),size=45,r=.04,blend=.6):
    l=bpy.data.lights.new('s','SPOT'); l.energy=power*3.4; l.color=col; l.spot_size=rad(size); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new('s',l); C.objects.link(o); d=Vector(to)-Vector(p); o.location=p; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); return o
def track(p,to,power,col=(1,.82,.62),size=45):
    d=(Vector(to)-Vector(p)).normalized(); q=Vector(p); cyl(q-d*.16,q+d*.04,.05,BLACK,20,.062); cyl(q-d*.06,(p[0],p[1],H-.30),.009,BLACK,8); e=cyl(q+d*.034,q+d*.0385,.048,emit('bulb',col,28),20); e.visible_shadow=False; e.visible_diffuse=False; spot(q+d*.06,to,power,col,size)
def area(p,to,w,h,power,col,vis=False):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=power; l.color=col; o=bpy.data.objects.new('a',l); C.objects.link(o); o.location=p; o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis; o.visible_glossy=vis; o.visible_transmission=vis; return o
# ======================= shell =======================
def wall(w,u0,u1,z0,z1,mat,tile=1.75,paint=False):
    M=frame(w,0,0); uv=[(u/tile,z/tile) for u,z in ((u0,z0),(u1,z0),(u1,z1),(u0,z1))]; o=obj('wall'+w,[(u0,0,z0),(u1,0,z0),(u1,0,z1),(u0,0,z1)],[(0,1,2,3)],mat,uv,M)
    if paint:
        l=o.data.uv_layers.new(name='paint')
        for i,(a,b) in enumerate(((0,0),(1,0),(1,1),(0,1))): l.data[i].uv=(a,b)
brick=pbr('brick_wall_001',val=1.15,sat=.72,bump=.02); wall('N',X0,X1,0,H,brick); wall('E',-Y1,-Y0,0,H,brick)
wall('S',-X1,-X0,0,H,pbr('brick_wall_001',paint='art/southpaint.png',val=1.15,sat=.72,bump=.02),paint=True)
WU0,WU1,WZ0,WZ1=-4.7,-.5,.95,4.0
for u0,u1,z0,z1 in ((Y0,WU0,0,H),(WU1,Y1,0,H),(WU0,WU1,0,WZ0),(WU0,WU1,WZ1,H)): wall('W',u0,u1,z0,z1,brick)
fl=pbr('concrete_floor_worn_001',val=.62,rough=(.05,.62),bump=.004,coat=.25); t=2.8
obj('floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],[(0,1,2,3)],fl,[(X0/t,Y0/t),(X1/t,Y0/t),(X1/t,Y1/t),(X0/t,Y1/t)])
ce=pbr('dark_wooden_planks',val=.55,bump=.01); obj('ceil',[(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],[(0,1,2,3)],ce,[(X0/2,Y0/2),(X0/2,Y1/2),(X1/2,Y1/2),(X1/2,Y0/2)])
for y in (-4.2,-1.5,1.2,3.9): # I-beams
    box(at(0,y),12.4,.2,.02,DKSTEEL,z=H-.02); box(at(0,y),12.4,.02,.26,DKSTEEL,z=H-.28); box(at(0,y),12.4,.2,.022,DKSTEEL,z=H-.3)
for s in 'NESW':
    L=12.4 if s in 'NS' else 11.6; m=.2 if s in 'EW' else 0
    for a,b in (((-L/2-(-.2 if s=='E' else 0)),L/2),): box(frame(s,(0 if s in 'NS' else (-.2 if s=='E' else .2)),0,.012),L,.024,.16,BLACK)
# window, with the city outside
M=frame('W',(WU0+WU1)/2,0,-.12); ww,wh=WU1-WU0,WZ1-WZ0
for u in (-ww/2,ww/2): box(M,.1,.3,wh,DKSTEEL,x=u,z=WZ0)
for z in (WZ0-.02,WZ1-.06): box(M,ww+.1,.3,.08,DKSTEEL,z=z)
for i in range(1,6): box(M,.035 if i%2 else .07,.07,wh,DKSTEEL,x=-ww/2+ww*i/6,z=WZ0)
for i in range(1,4): box(M,ww,.07,.035,DKSTEEL,z=WZ0+wh*i/4)
gl,tn,b=nodes('glass'); inp(b,Base_Color=(1,1,1,1),Roughness=.02,Transmission_Weight=1,IOR=1.05,Alpha=.25); None
box(frame('W',(WU0+WU1)/2,WZ0-.06,.06),ww+.3,.34,.05,OAK)
city=quad(frame('W',-3.0,2.75,-5.5),13.5,6.1,screen('art/city2.png',1.15,False)); city.visible_diffuse=False
area((X0-.4,-2.6,2.6),(0,-1.5,.4),4,2.8,150,(.38,.48,1))
# ducts and pipes
DUCT=flat('duct',(.5,.51,.53),.3,1)
def duct(a,b,r=.22):
    a,b=Vector(a),Vector(b); cyl(a,b,r,DUCT,40); n=int((b-a).length/.9)
    for i in range(n+1): p=a.lerp(b,i/n); d=(b-a).normalized(); cyl(p-d*.018,p+d*.018,r+.014,STEEL,40)
duct((-2.9,Y0,H-.62),(-2.9,Y1,H-.62)); duct((-2.9,2.5,H-.62),(X1,2.5,H-.62),.17)
for x in (-1.6,.8,3.2): box(at(x,2.5-.19),.3,.06,.12,DKSTEEL,z=H-.68)
COP=flat('copper',(.55,.25,.13),.3,1)
for i,(d,r,m) in enumerate(((.1,.035,COP),(.2,.022,DKSTEEL),(.27,.022,DKSTEEL))): cyl((X0+.1,Y1-d,H-.42-.02*i),(X1-.1,Y1-d,H-.42-.02*i),r,m,16)
cyl((X1-.12,Y0+.14,0),(X1-.12,Y0+.14,H),.05,DKSTEEL,20); cyl((X0+.14,Y1-.14,0),(X0+.14,Y1-.14,H),.06,COP,20); cyl((X0+.3,Y1-.12,0),(X0+.3,Y1-.12,H),.03,DKSTEEL,16)
for x in (-.6,3.0): cyl((x,Y0,H-.34),(x,Y1-.4,H-.34),.018,STEEL,12)
wire([(X0+.2,-5,H-.36),(-4,-4,H-.6),(-2,-4.1,H-.34),(0,-3.8,H-.62),(2,-4.1,H-.34),(4.2,-3.7,H-.6),(6,-4,H-.36)],.008,BLACK)
for ax in (((-5.4,-3.1),(5.4,-3.1)),((-3.6,3.3),(2.6,3.3)),((3.6,-5),(3.6,5.2))): cyl((*ax[0],H-.31),(*ax[1],H-.31),.018,BLACK,8)
# ======================= NORTH: neon + desk =======================
NE=(1,.17,.06); sign=emit('neon',(1,.075,.018),3.6); cs=contours(IMG+'logo.png',4.5,eps=1.1); NZ=3.12
shape(cs,.012,.006,sign,frame('N',0,NZ,.16)); shape(cs,.05,0,BLACK,frame('N',0,NZ,.095),'back')
rail=[(-1.95,0),(1.95,0)]
for z in (-.28,.28): cyl((-1.95,Y1-.03,NZ+z),(1.95,Y1-.03,NZ+z),.012,DKSTEEL,10)
wire([(1.9,Y1-.06,NZ-.3),(2.1,Y1-.05,2.5),(2.0,Y1-.04,1.6),(1.8,Y1-.06,.9),(1.7,Y1-.1,.1)],.008,BLACK)
area((0,Y1-.35,NZ),(0,Y1,NZ),3.6,.5,40,NE); area((0,Y1-.4,NZ-.1),(0,0,.6),3.8,.6,130,(1,.2,.08))
D=at(0,5.1); DZ=.76
box(D,3.5,.95,.055,OAK,z=DZ-.055,bev=.008,n='desk',uvs=1.6)
for x in (-1.62,1.62):
    for y in (-.4,.4): box(D,.06,.06,DZ-.055,DKSTEEL,x,y)
    box(D,.06,.8,.06,DKSTEEL,x); 
box(D,.5,.6,.58,DKSTEEL,1.25,.1,.06); [box(D,.46,.02,.17,BLACK,1.25,-.21,.08+i*.19) for i in range(3)]; [box(D,.12,.02,.012,STEEL,1.25,-.225,.16+i*.19) for i in range(3)]
def monitor(x,y,r,w,h,im,z=1.3,s=1.5,stand=True):
    M=at(x,y,0,r); box(M,w+.03,.035,h+.03,PLASTIC,z=z-h/2-.015,bev=.008); o=quad(M,w,h,screen(im,s),y=-.0185,z=z)
    if stand: box(M,.09,.03,z-DZ,DKSTEEL,y=.06,z=DZ); box(M,.36,.24,.014,DKSTEEL,y=.04,z=DZ)
    return o
monitor(0,5.28,0,1.36,.765,'art/reel.jpg',1.36); monitor(-1.06,5.14,22,.52,.87,'art/code.png',1.36,1.2); monitor(1.1,5.16,-22,.86,.49,IMG+'work/tees3.webp',1.27,1.2)
box(at(0,4.8),.46,.14,.018,PLASTIC,z=DZ,bev=.006)
for r in range(5):
    for c in range(15): box(at(0,4.8),.0245,.021,.011,flat('k',(.05,.05,.055),.5) if (r,c) not in ((0,0),(4,14),(2,0)) else flat('k2',(.9,.22,.1),.5),-.203+c*.029,.048-r*.024,DZ+.017,bev=.003,seg=1)
box(at(.02,4.8),1.1,.4,.004,fabric((.02,.02,.025)),z=DZ,bev=.002); m=on('rubber_duck_toy',.62,5.02,-25,s=.42)
o=obj('mouse',*[[],[]],PLASTIC) if 0 else box(at(.4,4.79,0,-8),.062,.105,.034,PLASTIC,z=DZ+.004,bev=.016,seg=4)
put('desk_lamp_arm_01',at(-1.6,5.3,DZ+.08,-60)); spot((-1.42,5.02,1.5),(-1.2,4.85,.76),14,(1,.75,.5),80)
for x in (-.82,.82):
    pass
def speaker(x,y,z,r,h=.36):
    M=at(x,y,z,r); box(M,h*.62,h*.6,h,PLASTIC,bev=.01)
    for zz,q,mm in ((h*.36,h*.23,BLACK),(h*.76,h*.1,BLACK)):
        a=M@Vector((0,-h*.3,zz)); n=M.to_3x3()@Vector((0,-1,0)); cyl(a,a+n*.008,q*1.12,STEEL,36); cyl(a+n*.004,a+n*.0085,q,flat('cone',(.9,.2,.09),.5),36,q*.97); cyl(a+n*.008,a+n*.016,q*.38,mm,24,q*.2)
speaker(-.62+(-.95),5.33,DZ,12) if 0 else None
speaker(1.56,5.3,DZ,-18,.38); speaker(-1.42,5.36,DZ,16,.38) if 0 else None
on('spray_paint_bottles',.82,4.86,10); on('stationery_supplies',-.62,4.98,0,only=lambda n:'cup' in n or 'holder' in n or 'mug' in n) if any('cup' in p[0] or 'holder' in p[0] or 'mug' in p[0] for p in lib('stationery_supplies')) else None
on('office_notepads',-.78,4.78,14,s=.55); on('Camera_01',1.32,4.85,-30); on('binder_notebook',-1.35,4.82,20,only=lambda n:True,s=.75)
put('mid_century_lounge_chair',at(-.15,3.95,0,162),s=.95)
# cables under desk
for k in range(6): wire([(-.7+k*.25,5.4,.74),(-.6+k*.28,5.55,.35),(-.2+k*.2,5.7,.12),(1.6,5.8,.05)],.005,BLACK)
# desk-side shelf, left
sh=put('steel_frame_shelves_03',frame('N',-3.6,0,.06),anchor='bottom')  if 0 else put('steel_frame_shelves_03',at(-3.75,5.58,0,0))
bpy.context.view_layer.update(); L3={x:levels(-3.75+x,5.5) for x in (-.9,-.4,.2,.8)}; print('L3',L3)
bpy.app.driver_namespace['x']=0
def rows(x,y): return levels(x,y)
def shelf(name,x,y,i,r=0,**k):
    ls=sorted(levels(x,y)); z=ls[min(i,len(ls)-1)]; return put(name,at(x,y,z,r),**k)
exec(open('props.py').read()); exec(open('more.py').read())
# ======================= camera + render =======================
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.12,.2,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
area((0,0,H-.4),(0,0,0),8,8,190,(1,.82,.68))
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); C.objects.link(cam); S.camera=cam; cam.location=(0,0,EYE); S.render.engine='CYCLES'
view=arg.get('view','pano')
if view=='pano':
    cd.type='PANO'
    try: cd.panorama_type='EQUIRECTANGULAR'
    except Exception: cd.cycles.panorama_type='EQUIRECTANGULAR'
    cam.rotation_euler=(rad(90),0,0); W=int(arg.get('w',2048)); S.render.resolution_x,S.render.resolution_y=W,W//2
else:
    y,p,f=map(float,view.split(',')); cd.angle=rad(f); cam.rotation_euler=(rad(90+p),0,rad(-y)); S.render.resolution_x,S.render.resolution_y=1400,900
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
for d in pr.devices: d.use=d.type=='METAL'
c=S.cycles; c.device='GPU'; c.samples=int(arg.get('s',64)); c.use_adaptive_sampling=True; c.adaptive_threshold=float(arg.get('t',.03)); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=8; c.diffuse_bounces=4; c.glossy_bounces=4; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(arg.get('e',.6))
S.render.image_settings.file_format='PNG'; S.render.filepath=A('out/'+arg.get('o','t')+'.png')
if 'save' in arg: bpy.ops.wm.save_as_mainfile(filepath=A('studio.blend'))
if 'views' in arg:
    cd.type='PERSP'; S.render.resolution_x,S.render.resolution_y=1300,800
    for i,q in enumerate(arg['views'].split(';')):
        y,p,f=map(float,q.split(',')); cd.angle=rad(f); cam.rotation_euler=(rad(90+p),0,rad(-y)); S.render.filepath=A(f'out/v{i}.png'); bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(write_still=True)
print('DONE')
