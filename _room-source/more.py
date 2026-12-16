# string lights
def string(a,b,sag,n):
    a,b=Vector(a),Vector(b); P=[a.lerp(b,i/40)-Vector((0,0,sag*4*(i/40)*(1-i/40))) for i in range(41)]; wire(P,.006,BLACK)
    for k in range(1,n): p=a.lerp(b,k/n)-Vector((0,0,sag*4*(k/n)*(1-k/n))); cyl(p,p-Vector((0,0,.05)),.014,BLACK,12); bulb(p-Vector((0,0,.085)))
BM=emit('edison',(1,.42,.13),9)
def bulb(p):
    global me
    if not me:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,segments=20,ring_count=12); o=bpy.context.object; smooth(o); me=o.data; me.materials.append(BM); bpy.data.objects.remove(o)
    o=bpy.data.objects.new('bulb',me); C.objects.link(o); o.location=p; o.scale=(1,1,1.25)
z=H-.45
string((X0+.1,Y0+.3,z),(.2,.6,z-.1),.45,13); string((.2,.6,z-.1),(X1-.1,Y0+.3,z),.45,13); string((X0+.1,Y1-.4,z),(.2,.6,z-.1),.4,12); string((.2,.6,z-.1),(X1-.1,Y1-.4,z),.4,12)
# neon burger and crossbones, from the shirt
a=np.asarray(cv2.imread('art/burger.png',0)); 
for pts in contours('art/burger.png',1.25,eps=1.2):
    if len(pts)<7: continue
    M=frame('N',-3.72,3.42,.09); wire([M@Vector((x,0,y)) for x,y in pts+pts[:2]],.013,emit('nb',(.01,.36,1),4),False)
area((-3.72,Y1-.3,3.42),(-3.72,Y1,3.4),1.1,1.1,34,(.1,.55,1)); cyl((-4.2,Y1-.02,3.42),(-3.2,Y1-.02,3.42),.01,DKSTEEL,8)
# records in crates
def records(x,y,r):
    put('plastic_crate_01',at(x,y,0,r),s=1.2); n=15
    for i in range(n): box(at(x,y,0,r),.3,.0045,.3,flat('lp',[c*random.uniform(.8,1.5) for c in random.choice(BOOK)],.35),y=-.19+i*.026,z=.03+random.uniform(0,.02),bev=0)
records(-1.75,4.15,20); records(-2.15,-2.95,-40); records(-1.75,-3.2,-25)
# canvases leaning on things
def canvas(x,y,r,w,h,m,lean=12):
    M=at(x,y,0,r)@Matrix.Rotation(rad(-lean),4,'X'); box(M,w,.035,h,WHITE,bev=.003); quad(M,w,h,m,y=-.0185,z=h/2)
def paint(mask,bg,fg,out,asp=1.25,k=.78):
    from PIL import Image as PI,ImageFilter as F
    m=PI.open(mask); m=m.split()[3] if m.mode=='RGBA' else m.convert('L'); W=900; HH=int(W*asp); s=min(W*k/m.width,HH*k/m.height); m=m.resize((int(m.width*s),int(m.height*s))); B=PI.new('RGB',(W,HH),bg); q=((W-m.width)//2,(HH-m.height)//2); sh=PI.new('L',(W,HH)); sh.paste(m,q); B.paste(PI.new('RGB',(W,HH),tuple(int((a+b)/2) for a,b in zip(bg,fg))),(0,0),sh.filter(F.GaussianBlur(30)).point(lambda v:int(v*.6))); B.paste(fg,q,m); B.save(out); return picture(out,.55)
canvas(2.35,-5.05,180,.9,1.12,paint(IMG+'room/mt-mark.png',(225,60,110),(20,20,26),'art/c1.png'),9); canvas(1.75,-4.95,190,.7,.87,paint('art/burger.png',(250,190,40),(25,25,30),'art/c2.png'),14)
canvas(-.35,-5.2,178,.8,1.0,paint(IMG+'logo.png',(24,28,40),(255,106,77),'art/c3.png',1.25,.86),9)
# skateboards
def skate(x,y,r,flip=False,z=0):
    M=at(x,y,z+.095,r); w,h=.2,.8; v=[];f=[];NX,NY=8,36
    for j in range(NY+1):
        q=j/NY-.5
        for i in range(NX+1): u=i/NX-.5; hw=w*min(1,math.sqrt(max(.0005,1-max(0,(abs(q)-.375)/.125)**2))); v.append((u*hw,q*h,.065*(max(0,abs(q)-.34)/.16)**2+.012*(2*u)**2))
    for j in range(NY):
        for i in range(NX): k=j*(NX+1)+i; f.append((k,k+1,k+NX+2,k+NX+1))
    o=obj('board',v,f,flat('grip',(.02,.02,.022),.95),None,M); smooth(o); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.011
    for s in (-1,1):
        box(M,.07,.09,.028,STEEL,y=s*.22,z=-.04); cyl(M@Vector((-.075,s*.22,-.05)),M@Vector((.075,s*.22,-.05)),.009,STEEL,10)
        for t in (-1,1): cyl(M@Vector((t*.075,s*.22,-.066)),M@Vector((t*.108,s*.22,-.066)),.028,flat('wh',(.55,.85,.1),.4),24)
skate(-.75,-2.75,68); skate(1.55,3.1,-35)
# plinth with bust in the gallery, floor lamps, shop clutter
box(at(3.05,-1.5,0,-65),.42,.42,.98,WHITE,bev=.004); put('marble_bust_01',at(3.05,-1.5,.98,-68),s=1.05); track((2.0,-1.9,H-.42),(3.05,-1.5,1.3),90,(1,.93,.84),26)
on('WetFloorSign_01',3.0,.35,-70); tyre(3.15,1.2,.09,10); tyre(3.2,1.25,.262,60); put('metal_toolbox',at(3.1,1.95,0,-70)); put('plastic_crate_02',at(2.75,-3.35,0,-30)); stack(2.75,-3.35,.2,3,-30)
put('cardboard_box_01',at(5.55,-3.95,0,12)) if 0 else None
put('metal_stool_01',at(-2.55,-4.1,0,20)); on('american_football',-2.55,-4.1,30,s=.7)
# bucket of bats and balls near the app shelf
cyl((-3.05,-3.75,.0),(-3.05,-3.75,.36),.14,flat('bucket',(.75,.12,.08),.4),36,.165)
for i in range(16): t=i*2.4; q=.03+.028*math.sqrt(i); put('baseball_01',at(-3.05+q*math.cos(t),-3.75+q*math.sin(t),.335+.03*math.cos(i*3),i*50))
for x,y in ((-2.75,-3.45),(-2.9,-3.3),(-3.4,-3.4)): put('baseball_01',at(x,y,0,x*300))
put('baseball_bat',at(-2.62,-3.75,.035,60)@Matrix.Rotation(rad(90),4,'Y'),anchor='bottom' if 1 else '')
put('plastic_crate_01',at(-5.6,-1.35,0,80)) if 0 else None
for x,y,r in ((-4.3,-.55,60),): put('mid_century_lounge_chair',at(x,y,0,118),s=.98)
put('side_table_01',at(-3.55,-.95,0,25),s=.85); on('vintage_lighter',-3.5,-.85,30,below=1.5); on('binder_notebook',-3.6,-1.0,100,below=1.5,s=.6)
put('wall_clock',frame('E',.17,3.3,.0),anchor='back',s=1.5); put('dartboard',frame('W',5.75,1.75,0),anchor='back') 
put('security_camera_01',frame('S',-6.0,4.05,0),anchor='back') if 0 else None
for p,q,w in ((( -5.6,-1.0,.15),(-5.9,-.2,3),30),): spot(p,q,w,(1,.5,.8),90)

track((-2.6,3.3,H-.42),(-5.0,2.9,.6),110,(1,.84,.66),60); track((-4.4,-3.1,H-.42),(-4.7,Y0,3.6),90,(1,.86,.68),55); track((-4.4,-3.1,H-.42),(-5.6,-2.2,.5),60,(1,.84,.66),60)
