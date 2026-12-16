# ---------- shelf by the desk ----------
BOOK=[(.5,.08,.05),(.06,.12,.22),(.75,.62,.4),(.05,.05,.06),(.2,.33,.12),(.85,.4,.1),(.8,.78,.72)]
def books(x,y,z,w,r=0,deep=.2):
    u=-w/2
    while u<w/2-.03:
        b=random.uniform(.018,.05); h=random.uniform(.19,.29); M=at(x,y,z,r); o=box(M,b,deep*random.uniform(.8,1),h,flat('bk',[c*random.uniform(.7,1.2) for c in random.choice(BOOK)],.6),x=u+b/2,bev=.003); u+=b+.002
for x,y,i,n,r,k in [(-4.55,5.5,-1,'Television_01',12,{}),(-4.0,5.5,-1,'vintage_video_camera',-25,dict(s=1.9)),(-2.95,5.5,-1,'filmstrip_projector_8mm',-70,{})]:
    ls=sorted(levels(x,y)); put(n,at(x,y,ls[i],r),**k)
for x in (-4.5,-3.95,-3.35,-2.85):
    for j,z in enumerate(sorted(levels(x,5.5))[:-1]):
        q=(int(x*-10)+j)%5
        if q==0: put('boombox',at(x,5.45,z,0),s=.75) if z>.5 else books(x,5.5,z,.45)
        elif q==1: books(x,5.5,z,.44)
        elif q==2: put('cassette_player',at(x-.12,5.42,z,14)); put('portable_cassette_player',at(x+.12,5.42,z,-10),s=1.1); 
        elif q==3: books(x-.08,5.5,z,.28); put('potted_plant_04',at(x+.16,5.44,z),s=.8)
        else: put('marble_bust_01',at(x,5.48,z,-15),s=.62)
on('potted_plant_02',-5.5,5.2,40,s=1.25); put('Ukulele_01',at(-2.3,5.72,0,0)@Matrix.Rotation(rad(-12),4,'X'),s=1.75)
quad(frame('N',-2.85,3.2,.02),.01,.01,MATTE)
def framed(M,w,h,m,b=.045,mat=.07,fm=None,d=.035):
    fm=fm or BLACK; W,HH=w+2*(b+mat),h+2*(b+mat)
    for x in (-1,1): box(M,b,d,HH,fm,x*(W/2-b/2),-d/2,-HH/2,bev=.003)
    for z in (-1,1): box(M,W-2*b,d,b,fm,0,-d/2,z*(HH/2-b/2)-b/2,bev=.003)
    quad(M,W-2*b,HH-2*b,flat('matb',(.7,.69,.66),.9) if fm is BLACK else MATTE,y=-.008); quad(M,w,h,m,y=-.011)
framed(frame('W',5.35,3.6),.01,.01,MATTE) if 0 else None
on('plastic_crate_01',-2.25,5.0,12); on('boombox',-2.25,5.0,-8) 
# ---------- NORTH-EAST / EAST: garage bay ----------
M=frame('N',3.75,2.35,.05); box(M,2.36,.07,1.36,PLASTIC,z=-.68,bev=.01); quad(M,2.28,1.29,screen(IMG+'room/amg3.webp',1.25),y=-.0365); area((3.75,Y1-.2,2.35),(3.75,2,1),2.2,1.2,22,(.9,.95,1))
put('covered_car',at(4.75,2.75,0,4)); 
put('rollershutter_door',frame('E',-2.75,1.6,.0),only=lambda n:n.endswith('graffiti'),s=1.33,anchor='back')
for u,n,asp,w,z in ((-4.75,'mb3',(393,15,507,154),.62,2.6),(-.72,'mb7',(297,14,403,155),.62,2.6)):
    from PIL import Image as PI
    k=980/300; i=PI.open(f'art/{n}.png'); x0={'mb3':92,'mb7':297-200+0}[n]
    i=i.crop((int(92*k),int(15*k),int(208*k),int(154*k))) if n=='mb3' else i.crop((int(97*k),int(15*k),int(203*k),int(154*k))); i.save(f'art/{n}c.png'); framed(frame('E',u,z),w,w*i.height/i.width,picture(f'art/{n}c.png',.2,.7))
for i in range(3): put('old_tyre',at(5.75,.1,.1+i*.175,i*40)@Matrix.Rotation(rad(90),4,'X'),anchor='origin' if 0 else 'bottom') if 0 else None
def tyre(x,y,z,r): 
    P=put('old_tyre',Matrix.Translation((x,y,z))@Matrix.Rotation(rad(r),4,'Z')@Matrix.Rotation(rad(90),4,'X')@Matrix.Translation((0,0,-.3)))
for i in range(4): tyre(5.8,.15,.09+i*.172,i*37)
put('metal_tool_chest',at(5.75,5.45,.0,-90)) ; on('metal_toolbox',5.75,.15,-100); on('korean_fire_extinguisher_01',5.85,-.45,-90)
put('tool_cart',at(3.15,5.35,0,0),s=.85); [on(n,3.15+dx,5.35+dy,r,**k) for n,dx,dy,r,k in (('Megaphone_01',.25,0,30,{}),('spray_paint_bottles_02',-.3,.08,0,{}),('retro_multimeter',-.02,.05,10,{}))]
track((3.6,4.6,H-.42),(4.6,3.0,1),230,(1,.9,.78),62); track((3.6,1.6,H-.42),(5.2,2.2,1.1),190,(1,.9,.78),60); track((3.6,3.1,H-.42),(X1,2.8,2),80,(1,.85,.66),52)
# ---------- EAST (south half): gallery ----------
FR=flat('whitef',(.78,.77,.74),.35)
for u,z,n,y in ((1.4,3.12,1,0),(2.95,3.12,2,0),(4.5,3.12,3,0),(2.17,1.98,4,0),(3.73,1.98,5,0)):
    w=1.2; framed(frame('E',u,z,.012),w,w*347/517,picture(IMG+f'work/way{n}.webp',.55,0,glow=.12),.04,.085,FR)
for u in (1.45,2.95,4.45): track((3.6,-u,H-.42),(X1,-u,2.35),150,(1,.93,.84),56)
box(at(4.75,-2.95,0,90),1.9,.42,.07,OAK,z=.40,bev=.01,uvs=1.4); [box(at(4.75,-2.95+s*.75,0,90),.05,.38,.4,DKSTEEL) for s in (-1,1)]
on('Camera_01',4.75,-3.35,-60); on('binder_notebook',4.75,-2.6,80,s=.7); put('ArmChair_01',at(5.35,-4.75,0,-40)); on('potted_plant_01',5.75,-.95,0,s=1.0)
# ---------- SOUTH: Mindless Tees workshop ----------
def tee(n,u,z,w=1.0,tilt=0):
    M=frame('S',u,z,.1)@Matrix.Rotation(rad(tilt),4,'Y'); N=72; v=[];f=[];uv=[]
    for j in range(N+1):
        for i in range(N+1):
            x,q=i/N-.5,.5-j/N; s=noise.noise(Vector((x*3.4+u*9,q*1.6,u)))*.035+noise.noise(Vector((x*9+u*5,q*3.2,3)))*.012; v.append((x*w,-.05*math.cos(x*2.6)-s*(.35+j/N),q*w))
    for j in range(N):
        for i in range(N):
            f.append(((j+1)*(N+1)+i,(j+1)*(N+1)+i+1,j*(N+1)+i+1,j*(N+1)+i)); uv+=[(i/N,1-(j+1)/N),((i+1)/N,1-(j+1)/N),((i+1)/N,1-j/N),(i/N,1-j/N)]
    m=picture(IMG+f'room/tee-{n}.webp',.95,0,True); o=obj('tee',v,f,m,uv,M); smooth(o)
    a=M@Vector((0,.02,w*.52)); cyl(M@Vector((-.2*w,-.02,w*.44)),M@Vector((.2*w,-.02,w*.44)),.012,OAK,10); wire([M@Vector((0,-.02,w*.45)),M@Vector((0,-.01,w*.53)),M@Vector((.02,.03,w*.56)),M@Vector((0,.09,w*.54))],.003,STEEL)
tee('deadmeat',-4.35,1.95,1.15); tee('mindblown',-3.2,1.95,1.15); tee('thinkDifferently',-2.05,1.95,1.15); tee('mtBaseball',-2.4,3.25,1.1) ; tee('mtBaseball',-4.05,3.2) if 0 else None
def deck(u,z,tilt,tex):
    M=frame('S',u,z,.06)@Matrix.Rotation(rad(tilt),4,'Y'); w,h=.205,.81; v=[];f=[];uv=[]; NX,NY=8,40
    for j in range(NY+1):
        q=j/NY-.5
        for i in range(NX+1):
            x=i/NX-.5; k=max(0,abs(q)-.36)/.14; v.append((x*w,-.02-.07*k*k-.012*(1-(2*x)**2)*-1,q*h))
    for j in range(NY):
        for i in range(NX): f.append((j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i)); uv+=[(i/NX,j/NY),((i+1)/NX,j/NY),((i+1)/NX,(j+1)/NY),(i/NX,(j+1)/NY)]
    m=picture(IMG+'room/deck.webp',.25,.6,True); o=obj('deck',v,f,m,uv,M); smooth(o); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.011
for i in range(4): deck(-5.75+i*.27,3.3,0,0) 
TEE=contours(IMG+'room/tee-deadmeat.webp',.62,eps=1.5)
def hang(x,y,z,r,col):
    o=shape([max(TEE,key=len)],.022,.012,fabric(col),at(x,y,z-.34,r),'garm'); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q=bpy.data.objects.new('garment',me); C.objects.link(q); q.matrix_world=o.matrix_world.copy(); bpy.data.objects.remove(o)
    k=q.modifiers.new('r','REMESH'); k.mode='VOXEL'; k.voxel_size=.014; k.use_smooth_shade=True; t=bpy.data.textures.get('fold') or bpy.data.textures.new('fold','CLOUDS'); t.noise_scale=.16; d=q.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.05; d.texture_coords='GLOBAL'; k=q.modifiers.new('sm','SMOOTH'); k.iterations=4
    wire([(x,y,z-.04),(x,y,z),(x+.012,y+.02,z+.035),(x,y,z+.05)],.003,STEEL)
rx,ry=-1.35,-4.75
for s in (-1,1):
    cyl((rx+s*.95,ry,.06),(rx+s*.95,ry,1.72),.018,BLACK,14); cyl((rx+s*.95,ry-.3,.06),(rx+s*.95,ry+.3,.06),.018,BLACK,14)
cyl((rx-.95,ry,1.72),(rx+.95,ry,1.72),.018,BLACK,14); cyl((rx-.95,ry,.22),(rx+.95,ry,.22),.014,BLACK,14)
COL=[(.02,.02,.024),(.36,.03,.035),(.03,.07,.17),(.09,.09,.1),(.62,.6,.56),(.2,.42,.02),(.5,.14,.05),(.02,.02,.024),(.14,.15,.16),(.03,.07,.17)]
for i in range(19): hang(rx-.84+i*.093,ry,1.68,90+random.uniform(-16,10),COL[(i*7+i//4)%10])
def stack(x,y,z,n,r=0):
    for i in range(n): box(at(x+random.uniform(-.008,.008),y,z+i*.034,r+random.uniform(-2,2)),.3,.36,.034,fabric(COL[(i//2+int(abs(x)*10))%10]),bev=.016,seg=4)
tbx,tby=3.4,-4.75; put('metal_office_desk',at(tbx,tby,0,180),s=.95); tz=drop(tbx,tby)
for i in range(3): stack(tbx-.65+i*.36,tby-.1,tz,5+i%3*2)
on('boombox',tbx+.5,tby-.12,168,s=.85); on('spray_paint_bottles',tbx+.12,tby+.22,20); on('spray_paint_bottles_02',tbx+.42,tby+.22,160); on('industrial_pipe_lamp',tbx+.85,tby,200)
put('wooden_ladder_02',at(.62,-4.65,0,75),s=1.2); 
for x,y,r,n,k in ((-.1,-4.5,0,'spray_paint_bottles_02',{}),(.1,-4.35,60,'spray_paint_bottles',{}),(1.3,-4.4,20,'spray_paint_bottles',{}),(1.5,-4.55,140,'spray_paint_bottles_02',{}),(1.15,-4.75,0,'plastic_crate_02',{}),(2.1,-5.2,10,'cardboard_box_01',{}),(1.75,-5.25,70,'wooden_crate_02',{}) ): put(n,at(x,y,0,r),**k)
for dx,dy in ((-.12,.06),(.02,.08),(.14,.05),(-.1,-.08),(.05,-.06)): put('spray_paint_bottles',at(1.15+dx,-4.75+dy,.03,random.uniform(0,360)),only=lambda n:n=='spray_paint_bottles')
sh=fabric((.3,.28,.25)); N=40 # drop cloth
v=[];f=[]
for j in range(N+1):
    for i in range(N+1): x,y=i/N*3.1-1.1,-5.55+j/N*1.45; v.append((x+.08*noise.noise(Vector((y*3,1,0))),y+.07*noise.noise(Vector((x*2,5,0))),.012+.03*max(0,noise.noise(Vector((x*2.2,y*3.1,0))))))
for j in range(N):
    for i in range(N): a=j*(N+1)+i; f.append((a,a+1,a+N+2,a+N+1))
smooth(obj('cloth',v,f,sh))
for x,tox in ((-4.4,-4.6),(-1.6,-1.5),(.4,.7),(2.6,2.9),(4.6,4.6)): track((x,-3.1,H-.42),(tox,Y0,2.2),190,(1,.86,.68),58)
area((.75,-4.6,.12),(.75,Y0,2.3),2.0,.12,30,(.62,1,.16)); box(at(.75,-5.35),2.1,.06,.05,BLACK,z=.03); box(at(.75,-5.35),2.0,.03,.012,emit('led',(.5,1,.1),9),z=.08)
# ---------- SOUTH-WEST: apps ----------
sx,sy=-4.6,-5.15; put('steel_frame_shelves_03',at(sx,sy,0,180),s=.98); print('SW',[(x,sorted(levels(sx+x,sy))) for x in (-.8,-.3,.3,.8)])
def crt(n,x,z,im,r=180,s=1.,w=.375,h=.29,dx=-.075,dz=.235,y=-.236):
    M=at(x,sy+.02,z,r); put(n,M,s=s); P=at(x,sy+.02,z,r)@Matrix.Scale(s,4); o=quad(P,w,h,screen(im,2.2),dx,y,dz); return o
def lv(x,i): q=sorted(levels(sx+x,sy)); return q[i]
tops={x:sorted(levels(sx+x,sy)) for x in (-.75,-.25,.35,.85)}
slots=[(x,z) for x in tops for z in tops[x]]; ims=iter(['art/tv1.png','art/tv2.png','art/tv3.png']*4)
for x in tops:
    for j,z in enumerate(tops[x]):
        nxt=tops[x][j+1] if j+1<len(tops[x]) else 9; gap=nxt-z; k=(list(tops).index(x)*2+j)%4
        if gap>.5 and k in (0,2) : crt('Television_01',sx+x,z,next(ims),180+random.uniform(-8,8),s=min(1,(gap-.05)/.47))
        elif k==1: [put('baseball_01',at(sx+x+random.uniform(-.17,.17),sy+random.uniform(-.1,.15),z,random.uniform(0,360))) for _ in range(5)]; put('fishermans_hat',at(sx+x,sy-.1,z,20),s=.01 if 1 else 1)
        elif k==3: books(sx+x,sy,z,.36,180)
        else: put('plastic_crate_01',at(sx+x,sy,z,90),s=min(1,gap/.3)); [put('baseball_01',at(sx+x+random.uniform(-.1,.1),sy+random.uniform(-.1,.1),z+.2*min(1,gap/.3)+random.uniform(0,.03),q*50)) for q in range(9)]
M=frame('S',4.6,2.82,.08); box(M,1.7,.14,.58,BLACK,z=-.29,bev=.01); quad(M,1.62,.5,screen('art/stormbox.png',2.6,False),y=-.0715)
put('baseball_bat',at(-3.2,-5.4,0,0)@Matrix.Rotation(rad(9),4,'X')); put('baseball_bat',at(-3.08,-5.42,0,50)@Matrix.Rotation(rad(7),4,'X')); on('vintage_suitcase',-5.75,-4.0,100,only=lambda n:'_01_' in n,s=.9)
# ---------- WEST: lounge + dashboards ----------
for i,u in enumerate((1.15,2.95,4.75)):
    M=frame('W',u,2.55,.06); box(M,1.68,.06,1.07,PLASTIC,z=-.535,bev=.01); quad(M,1.62,1.0125,screen(IMG+f'work/dash{i+1}.webp',1.7),y=-.032)
area((X0+.25,2.95,2.5),(0,2.6,.6),5,1,38,(.45,.66,1))
put('sofa_02',at(-4.75,2.9,0,90),s=1.32); put('throw_pillows_01',at(-4.7,2.2,drop(-4.6,2.25),80),only=lambda n:'01' in n[-2:],s=.9)
rug=pbr('quatrefoil_jacquard_fabric',val=.5,sat=.8,bump=.004); t=.7
def rugf(x,y,w,d,r,m):
    o=box(at(x,y,0,r),w,d,.014,m,z=.001,bev=.005,uvs=.7); return o
rugf(-3.2,2.8,2.7,3.7,2,rug); 
put('industrial_coffee_table',at(-3.75,2.85,0,0),s=1.0) if 0 else put('modern_coffee_table_01',at(-3.15,2.85,.015,0),s=1.2)
for n,dx,dy,r,k in (('gaming_console',.02,-.42,100,{}),('gamepad',.05,.02,70,{}),('chess_set',0,.42,5,dict(s=.62)),): on(n,-3.15+dx,2.85+dy,r,below=1.5,**k)
put('modern_arm_chair_01',at(-2.95,4.75,0,14)); put('modern_arm_chair_01',at(-3.35,.75,0,165)) if 0 else None
on('potted_plant_01',-5.7,.15,0,s=1.15); on('potted_plant_02',-5.75,5.05 if 0 else -.75,10,s=.8)
for i,u in enumerate((-4.3,-3.5,-2.7,-1.9)): put('wooden_crate_01',at(-5.75,u,0,90),s=.92)
for n,y,r,k in (('book_encyclopedia_set_01',-4.25,90,{}),('television_02',-3.45,80,{}),('potted_plant_04',-2.95,0,{}),('Camera_01',-2.6,70,{}),('vintage_telephone_wall_clock',-2.0,90,dict(s=.8)),('concrete_cat_statue',-1.6,100,{})): on(n,-5.75,y,r,below=1.2,**k)
put('korean_public_payphone_01',frame('W',-.1 if 0 else -5.15,1.55,.0),anchor='back')
for x,y in ((-3.3,1.9),(-3.3,3.7)): put('hanging_industrial_lamp',at(x,y,H-.5),anchor='top'); spot((x,y,H-1.75),(x,y,0),75,(1,.74,.46),120,.1)
for x,y in ((-1.6,-3.0),(2.2,-2.6)): put('caged_hanging_light',at(x,y,H-.3,0),anchor='top')
track((-2.4,3.3,H-.42),(-.3,4.9,.8),120,(1,.84,.66),50); track((1.6,3.3,H-.42),(.6,5.0,.8),90,(1,.84,.66),50); track((-3.4,3.3,H-.42),(-3.8,5.8,1.6),170,(1,.86,.68),60)
# ---------- middle of the room ----------
rug2=pbr('poly_wool_herringbone',val=.35,bump=.003); rugf(.1,3.85,2.6,1.9,-3,rug2)
put('industrial_storage_cart',at(2.35,-3.6,0,12),s=.62) if 0 else None
on('dirty_football',-1.9,-2.8,0); on('wooden_stool_01',1.95,-4.2,0); put('cardboard_box_01',at(5.6,-5.2,0,20)) if 0 else None
