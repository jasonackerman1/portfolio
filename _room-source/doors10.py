# The entrance. Door 1 is the one on the site; 2 and 3 were the other ideas. Run from _work:
#   python ../doors10.py tod=night s=128 k=1.6 o=a_night      door shut
#   ... open=1   doorway cut out (see-through) with light spilling from inside      ... lamp=0   the bulb off, for its flicker
src=open('../loft9.py').read(); exec(src[:src.index('\nDARK=plaster')])
DOOR=arg.get('door','1'); AR='art/door/'; CAM=(0,-2.3,1.55); TGT=(0,3.5,1.75); FOV=66; EXP=.75
def ngroups(p): return [c for c in contours(p[0],p[1],eps=p[2]) if len(c)>7]
def neon(M,img,w,col,s,r=.011,eps=3.5):
    for pts in contours(img,w,eps=eps):
        if len(pts)>7: wire([M@Vector((x,0,y)) for x,y in pts+pts[:2]],r,emit('nn',col,s),False)
def sticker(M,n,u,z,w,rot=0,d=.004): i=image(AR+n+'.png'); return quad(M@Matrix.Translation((u,-d,z))@Matrix.Rotation(rad(rot),4,'Y'),w,w*i.size[1]/i.size[0],picture(AR+n+'.png',.45,.1,True,.03))
def floor(x0,x1,y0,y1,m,t): return obj('fl',[(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(0,1,2,3)],m,[(x0/t,y0/t),(x1/t,y0/t),(x1/t,y1/t),(x0/t,y1/t)])
def wallq(M,w,h,m,t,x=0,z0=0): return quad(M,w,h,m,x=x,z=z0+h/2,uvs=[((x-w/2)/t,z0/t),((x+w/2)/t,z0/t),((x+w/2)/t,(z0+h)/t),((x-w/2)/t,(z0+h)/t)])
w_=bpy.data.worlds.new('w'); S.world=w_; w_.use_nodes=True; BG=w_.node_tree.nodes['Background']
if DOOR=='1':
    AL='art/alley/'; OPEN='open' in arg; WET=TOD in('night','sunset'); DAY=dict(night=dict(bg=(.10,.15,.30),b=.22,sky=2.0,lamp=1,fill=70,sun=None,ex=.85),
      morning=dict(bg=(.80,.62,.66),b=.42,sky=1.15,lamp=.45,fill=150,sun=(4,(1,.66,.46),(-.62,.60,-.42)),ex=.62),
      day=dict(bg=(.62,.78,1),b=.85,sky=1.25,lamp=.0,fill=220,sun=(7,(1,.93,.82),(-.50,.62,-.80)),ex=.40),
      sunset=dict(bg=(.50,.34,.50),b=.30,sky=1.35,lamp=.8,fill=90,sun=(2.6,(1,.42,.16),(-.80,-.30,-.22)),ex=.75))[TOD]; LAMP_=DAY['lamp']*(arg.get('lamp','1')!='0'); BG.inputs[0].default_value=(*DAY['bg'],1); BG.inputs[1].default_value=DAY['b']; CAM=(.45,-3.0,1.55); TGT=(.52,3.5,1.90); FOV=68; EXP=DAY['ex']
    def grime(m,foot=1.1,amt=.75,streak=.5):
        """dirt that climbs from the ground, and water stains running down"""
        t=m.node_tree; L=t.links.new; b=t.nodes['Principled BSDF']; s=b.inputs['Base Color'].links[0].from_socket; N=t.nodes.new; g=N('ShaderNodeNewGeometry'); x=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],x.inputs[0])
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=9; L(g.outputs['Position'],n.inputs['Vector']); c=N('ShaderNodeMapping'); c.inputs['Scale'].default_value=(5,5,.35); L(g.outputs['Position'],c.inputs['Vector']); k=N('ShaderNodeTexNoise'); k.inputs['Scale'].default_value=1.2; k.inputs['Detail'].default_value=8; L(c.outputs[0],k.inputs['Vector'])
        def M(op,a,q):
            o=N('ShaderNodeMath'); o.operation=op; o.use_clamp=True
            for i,v in enumerate((a,q)):
                if isinstance(v,(int,float)): o.inputs[i].default_value=v
                else: L(v,o.inputs[i])
            return o.outputs[0]
        low=N('ShaderNodeMapRange'); L(x.outputs[2],low.inputs[0]); low.inputs[1].default_value=0; low.inputs[2].default_value=foot; low.inputs[3].default_value=1.3; low.inputs[4].default_value=0; st=N('ShaderNodeMapRange'); L(k.outputs[0],st.inputs[0]); st.inputs[1].default_value=.50; st.inputs[2].default_value=.66
        d=M('ADD',M('MULTIPLY',M('MULTIPLY',low.outputs[0],n.outputs[0]),1.5),M('MULTIPLY',st.outputs[0],streak)); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(M('MULTIPLY',d,amt),mx.inputs[0]); L(s,mx.inputs[6]); mx.inputs[7].default_value=(.010,.009,.007,1); L(mx.outputs[2],b.inputs['Base Color']); return m
    def decal(M,n,u,z,w,rot=0,d=.004,op=1): i=image(AL+n+'.png'); m=picture(AL+n+'.png',.75,0,True); q=m.node_tree; b=q.nodes['Principled BSDF']; mu=q.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=op; q.links.new(b.inputs['Alpha'].links[0].from_socket,mu.inputs[0]); q.links.new(mu.outputs[0],b.inputs['Alpha']); return quad(M@Matrix.Translation((u,-d,z))@Matrix.Rotation(rad(rot),4,'Y'),w,w*i.size[1]/i.size[0],m)
    def part(M,n,w,h,box_,u=0,z=0,d=.004,op=1):
        o=decal(M,n,0,0,1,0,d,op); me=o.data; a,c_=w/2,h/2; [setattr(me.vertices[k],'co',(u+x,0,z+y)) for k,(x,y) in enumerate(((-a,-c_),(a,-c_),(a,c_),(-a,c_)))]; x0,y0,x1,y1=box_; [setattr(me.uv_layers[0].data[k],'uv',q) for k,q in enumerate(((x0,y0),(x1,y0),(x1,y1),(x0,y1)))]; return o
    WX0,WX1=-6.2,2.62; N0=frame('N',0,0); BRK=grime(pbr('factory_brick',tint=(.74,.66,.62),val=.60,sat=.75,bump=.022)); OX,OW,OH=0,1.22,2.40; CON=grime(pbr('concrete_floor_worn_001',val=.40,bump=.006),.5,.6,.2)
    wallq(N0,OX-OW/2-WX0,6,BRK,1.9,x=(WX0+OX-OW/2)/2); wallq(N0,WX1-OX-OW/2,6,BRK,1.9,x=(WX1+OX+OW/2)/2); wallq(N0,OW,6-OH-.14,BRK,1.9,x=OX,z0=OH+.14); wallq(at(WX1,3.5,0,90),14,6,BRK,1.9,x=7)
    floor(-7,30,-5,17.2,pbr('cobblestone_floor_08',tint=(.56,.56,.60),val=.50 if WET else .62,sat=.5,rough=(.04,.45) if WET else (.45,.95),bump=.035,coat=.4 if WET else .02),2.2); box(at(-1.8,3.22),8.84,.62,.14,CON,z=0,bev=.03,uvs=2)
    sm=screen(f'art/sky4_{TOD}.png',DAY['sky'],False); [setattr(n,'extension','EXTEND') for n in sm.node_tree.nodes if n.type=='TEX_IMAGE']; SH=30*2155/3200; sk=quad(at(16.5,30),30,SH*2,sm,z=2.5+SH/2,uvs=[(0,0),(1,0),(1,2),(0,2)]); sk.visible_diffuse=False; sk.visible_shadow=False
    if DAY['sun']:
        e_,c_,d_=DAY['sun']; l=bpy.data.lights.new('sun','SUN'); l.energy=e_; l.color=c_; l.angle=rad(1.2); o=bpy.data.objects.new('sun',l); C.objects.link(o); o.rotation_euler=Vector(d_).to_track_quat('-Z','Y').to_euler()
    RAIL=flat('rail',(.03,.032,.035),.5,.8); box(at(14,17.2),30,.35,.5,CON,uvs=2); [box(at(2.6+i*.22,17.2),.025,.025,1.05,RAIL,z=.5,bev=0) for i in range(110)]; [box(at(14,17.2),30,.05,.05,RAIL,z=z) for z in (.62,1.52)]
    # the door: flaking steel, dented, painted over and written on for decades
    DR=grime(pbr('rusty_metal_04',tint=(.62,.74,.72),val=.62,sat=.75,rough=(.35,.9),bump=.006),.9,.8,.35); RU=grime(pbr('rusty_metal_05',val=.42,sat=.8,bump=.004),1.2,.5,.4); R_=frame('N',OX,0,-.20)
    for x in (-1,1): box(N0,.10,.30,OH,RU,x=x*(OW/2+.05),y=.10,uvs=1.2)
    box(N0,OW+.56,.34,.18,RU,y=.09,z=OH,uvs=1.3); box(N0,OW+.16,.40,.16,CON,y=.02,uvs=1)
    if not OPEN:
        NX,NZ=44,80; hh=OH-.17; v=[];f=[];uv=[]; dents=[(random.uniform(-.5,.5),random.uniform(.2,1.5),random.uniform(.06,.16),random.uniform(.006,.020)) for _ in range(13)]
        for j in range(NZ+1):
            for i in range(NX+1): x,z=(i/NX-.5)*OW,j/NZ*hh; v.append((x,sum(a*math.exp(-((x-p)**2+(z-q)**2)/(r*r)) for p,q,r,a in dents),z))
        for j in range(NZ):
            for i in range(NX): a=j*(NX+1)+i; f.append((a,a+1,a+NX+2,a+NX+1)); uv+=[(v[k][0]/1.7+.5,v[k][2]/1.7) for k in (a,a+1,a+NX+2,a+NX+1)]
        smooth(obj('door',v,f,DR,uv,R_@Matrix.Translation((0,-.03,.165))))
        for z in (.20,2.26): box(R_,OW-.04,.02,.09,RU,y=-.042,z=z,bev=.004,uvs=1.1)
        for x in (-1,1): box(R_,.07,.02,hh-.1,RU,x=x*(OW/2-.05),y=-.040,z=.22,bev=.004,uvs=1.1)
        box(R_,.74,.03,.42,pbr('rusty_metal_sheet',val=.5,sat=.7,bump=.004),y=-.036,z=.30,bev=.004,uvs=.9); [cyl(R_@Vector((x,-.05,z)),R_@Vector((x,-.058,z)),.011,RU,12) for x in (-.33,0,.33) for z in (.34,.68)]
        box(R_,.15,.05,.20,flat('lk',(.06,.06,.06),.5,.9),x=.43,y=-.05,z=1.02,bev=.006); cyl(R_@Vector((.43,-.05,1.12)),R_@Vector((.43,-.13,1.12)),.013,STEEL,20); cyl(R_@Vector((.43,-.12,1.12)),R_@Vector((.31,-.12,1.10)),.012,STEEL,20); cyl(R_@Vector((.43,-.06,1.40)),R_@Vector((.43,-.078,1.40)),.030,STEEL,28)
        for q in (.45,1.25,2.05): cyl(R_@Vector((-OW/2+.01,-.055,q)),R_@Vector((-OW/2+.01,-.055,q+.14)),.018,RU,16)
        decal(R_,'chino',.04,1.80,.98,3,.066,.80); decal(R_,'nsp',-.18,1.12,.74,-6,.070,.95); decal(R_,'easy',.22,.86,.62,7,.072,.72); decal(R_,'phi',-.30,2.10,.42,-4,.068,.55)
    else: # a cut-out where the door was, and the light from inside
        ho=bpy.data.materials.new('hold'); ho.use_nodes=True; nt=ho.node_tree; nt.nodes.clear(); q1=nt.nodes.new('ShaderNodeHoldout'); q2=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(q1.outputs[0],q2.inputs[0]); hp=quad(frame('N',OX,OH/2+.08,-.235),OW+.8,OH+.7,ho); hp.visible_shadow=hp.visible_diffuse=hp.visible_glossy=False
        area((OX,3.72,1.30),(OX-.05,1.2,.25),OW-.1,OH-.3,120 if TOD!='day' else 60,(1,.66,.36)); spot((OX,4.6,1.9),(OX,1.6,0),260 if TOD!='day' else 120,(1,.70,.42),46,.25); S.render.film_transparent=True
    # writing on the bricks
    decal(N0,'throw',.28,3.62,2.75,-2,.006,.80); decal(N0,'tag2',1.12,2.62,.62,5,.006,.8); decal(N0,'tag1',1.90,1.92,.82,-6,.006,.85); decal(N0,'peas',1.78,1.18,1.15,4,.006,.9); decal(N0,'chino',1.92,2.62,1.05,-4,.005,.6); decal(N0,'nsp',-.93,1.55,.52,5,.006,.8)
    # a tired light over the door, a dead buzzer
    put('industrial_wall_sconce',frame('N',.98,2.36),s=1.45,anchor='back') if 0 else None; LM=frame('N',OX,2.82); cyl(LM@Vector((0,0,.10)),LM@Vector((0,-.30,.16)),.016,RU,16); cyl(LM@Vector((0,-.30,.17)),LM@Vector((0,-.30,.06)),.05,RU,28,.19); e=cyl(LM@Vector((0,-.30,.07)),LM@Vector((0,-.30,.015)),.036,emit('blb',(1,.62,.28),34*LAMP_+.02),20); e.visible_shadow=False; spot((OX,3.2,2.83),(OX,3.22,0),190*LAMP_+.001,(1,.66,.34),128,.05); area((OX,2.9,2.7),(OX,3.6,1.3),.3,.3,9*LAMP_+.001,(1,.68,.38))
    BZ=frame('N',.98,1.42); box(BZ,.22,.035,.36,RU,y=-.018,z=-.18,bev=.004); quad(BZ,.20,.333,picture(AL+'buzzer.png',.6),y=-.0365); wire([BZ@Vector((0,-.02,.18)),BZ@Vector((.01,-.02,.55)),BZ@Vector((-.02,-.02,.95)),BZ@Vector((-.06,-.02,1.30))],.007,BLACK,False)
    # pipes, vent
    for x,r in ((2.40,.055),(2.26,.028)): cyl(N0@Vector((x,-.09,.14)),N0@Vector((x,-.09,6)),r,RU,28); [box(N0,r*2+.05,.10,.035,RU,x=x,y=-.05,z=z) for z in (.8,2.4,4.0)]
    # the roll-down gate
    GX,GW,GH=-2.76,3.0,2.72; v=[];f=[];uv=[]; NN=34
    for j in range(NN*4+1): z=j/(NN*4); y=-.018*abs(math.sin(j*math.pi/4)); [v.append((x*GW,y,z*GH)) for x in (-.5,.5)]
    for j in range(NN*4): a=j*2; f.append((a,a+1,a+3,a+2)); uv+=[(.12,.04+.94*j/(NN*4)),(.62,.04+.94*j/(NN*4)),(.62,.04+.94*(j+1)/(NN*4)),(.12,.04+.94*(j+1)/(NN*4))]
    gm=picture('art/wall_68.png',.5,.05); gt=gm.node_tree; h_=gt.nodes.new('ShaderNodeHueSaturation'); h_.inputs['Value'].default_value=1.75; tn=[n for n in gt.nodes if n.type=='TEX_IMAGE'][0]; gt.links.new(tn.outputs[0],h_.inputs['Color']); gt.links.new(h_.outputs[0],gt.nodes['Principled BSDF'].inputs['Base Color']); grime(gm,.8,.8,.45); obj('gate',v,f,gm,uv,frame('N',GX,.14,.03))
    for x in (-1,1): box(frame('N',GX+x*(GW/2+.05),0,.05),.10,.12,GH+.16,RU,uvs=1.2)
    box(frame('N',GX,GH+.14,.12),GW+.3,.34,.34,RU,bev=.02,uvs=1.6); spot((GX,1.3,4.8),(GX,3.5,1.4),210*min(1,DAY['lamp']),(1,.80,.56),62,.1)
    # trash
    put('metal_trash_can',at(1.98,3.02,.14,30),only=lambda n:'rust' in n,s=1.0); TB=[p[0] for p in lib('trashbag')]; print('bags',TB)
    for k,(x,y,z,r,s_) in enumerate(((1.42,3.10,.14,20,1.0),(2.62,2.72,0,130,1.1),(2.25,2.55,0,250,.95),(-1.02,3.06,.14,80,.95))): put('trashbag',at(x,y,z,r),only=lambda n:n==TB[k%len(TB)],s=s_)
    put('old_tyre',at(-1.50,2.62,0,35),s=1.0); put('cardboard_box_01',at(2.95,2.35,0,-32),s=.9); put('wooden_crate_02',at(-4.6,2.9,0,10),s=.8)
    for _ in range(46): x,y=random.uniform(-3,4),random.uniform(1.3,3.1); s_=random.uniform(.03,.10); quad(Matrix.Translation((x,y,(.145 if y>2.95 and x<2.6 else .012)))@Matrix.Rotation(random.uniform(0,6),4,'Z')@Matrix.Rotation(rad(-90+random.uniform(-14,14)),4,'X'),s_,s_*random.uniform(.5,1.4),flat('lit',random.choice([(.30,.28,.24),(.16,.13,.09),(.35,.34,.32),(.20,.05,.04)]),.8))
    put('street_lamp_01',at(6.4,12,0,200),s=1.0); spot((6.4,11.4,5.2),(6.4,11,0),1100*DAY['lamp'],(1,.62,.30),120,.2); spot((4.4,6,6),(4.4,6,0),240*DAY['lamp'],(1,.62,.30),110,.2); area((2,-3,6),(0,3,0),5,3,DAY['fill'],(.45,.6,1) if TOD=='night' else (.85,.90,1))
elif DOOR=='2':
    BG.inputs[0].default_value=(1,.8,.6,1); BG.inputs[1].default_value=.02; CAM=(0,-2.4,1.55); TGT=(0,3.5,1.62); FOV=66
    N0=frame('N',0,0); BR=pbr('whitewashed_brick',tint=(.50,.50,.50),val=.55,sat=.4,bump=.012); OW,OH=2.7,2.55; ST=flat('st',(.05,.052,.055),.48,.8); YE=flat('ye',(.42,.23,.018),.42,.2)
    for s_ in (-1,1): wallq(N0,2.6,4.4,BR,2.2,x=s_*(OW/2+1.3)); wallq(at(s_*3.95,3.5,0,-90 if s_>0 else 90),9,4.4,BR,2.2,x=s_*4.5)
    wallq(N0,OW,4.4-OH,BR,2.2,z0=OH); floor(-4,4,-5.5,3.5,pbr('concrete_floor_worn_001',val=.42,rough=(.08,.5),bump=.004,coat=.25),2.6); obj('c',[(-4,-5.5,4.4),(-4,5.5,4.4),(4,5.5,4.4),(4,-5.5,4.4)],[(0,1,2,3)],flat('cc',(.03,.03,.032),.9))
    for s_ in (-1,1): box(N0,.16,.34,OH+.1,YE,x=s_*(OW/2+.02),y=.04,uvs=1.5)
    box(N0,OW+.36,.36,.24,YE,y=.04,z=OH,uvs=1.5); quad(N0,OW,.10,picture(AR+'hazard.png',.5),y=-.145,z=OH+.12); z=quad(Matrix.Translation((0,3.42,.004))@Matrix.Rotation(rad(-90),4,'X'),OW,.16,picture(AR+'hazard.png',.6))
    # the cab
    CW,CD,CH=2.66,2.5,2.75; PL=pbr('wood_planks_grey',tint=(.95,.66,.42),val=.60,sat=1.1,bump=.006,rough=(.3,.8)); cy=3.5+.1+CD
    wallq(at(0,cy),CW,CH,PL,1.6); wallq(at(-CW/2,cy-CD/2,0,90),CD,CH,PL,1.6); wallq(at(CW/2,cy-CD/2,0,-90),CD,CH,PL,1.6); fl_=floor(-CW/2,CW/2,3.5,cy,pbr('metal_plate_02',val=.6,rough=(.15,.5)),.9); fl_.location.z=.003; obj('cc2',[(-CW/2,3.5,CH),(-CW/2,cy,CH),(CW/2,cy,CH),(CW/2,3.5,CH)],[(0,1,2,3)],ST)
    for z in (.55,1.25): box(at(0,cy-.04),CW,.05,.16,ST,z=z); [box(at(s_*(CW/2-.04),cy-CD/2,0,90),CD,.05,.16,ST,z=z) for s_ in (-1,1)]
    put('caged_hanging_light',at(0,cy-1.2,CH-.42,0),s=1.2) ; l=bpy.data.lights.new('p','POINT'); l.energy=230; l.color=(1,.72,.42); l.shadow_soft_size=.06; o=bpy.data.objects.new('p',l); C.objects.link(o); o.location=(0,cy-1.2,CH-.55)
    BK=at(0,cy-.001); cs=contours(IMG+'logo.png',1.7,eps=1.1); shape(cs,.008,.004,emit('neon',(1,.36,.14),5),at(0,cy-.10,1.90)); area((0,cy-.12,1.90),(0,cy,1.90),1.7,.35,24,(1,.42,.16))
    i=image('art/wall_66.png'); 
    for n,u,z,w,r in (('p_beastie',-.86,.95+.12,.42,-5),('p_dilla',-.36,1.02,.46,4),('p_runepmd',.86,1.0,.40,-3)):
        i=image(CUT+n+'.png'); quad(BK@Matrix.Translation((u,-.07,z))@Matrix.Rotation(rad(r),4,'Y'),w,w*i.size[1]/i.size[0],picture(CUT+n+'.png',.75,0,False,.02))
    q=image('design/deadmaus.png'); mm=picture('art/maus_w.png',.7,0,True); quad(BK@Matrix.Translation((.30,-.012,.92)),.62,.62*q.size[1]/q.size[0],printmat((.1,.1,.1),None) if 0 else mm)
    # scissor gate, half open on the left; slatted gate raised overhead
    GA=flat('ga',(.34,.35,.37),.35,1); GYM=frame('N',0,0,.02); gx0,gx1=-OW/2+.02,-OW/2+.62; n=7; gh=OH-.12
    for i in range(n+1): x=gx0+(gx1-gx0)*i/n; box(GYM,.022,.014,gh,GA,x=x,z=.06,bev=.002)
    dx=(gx1-gx0)/n
    for k in range(6):
        z0=.16+k*.39
        for i in range(n-1):
            x=gx0+i*dx
            for a,b_ in ((0,.36),(.36,0)): cyl(GYM@Vector((x,-.012,z0+a)),GYM@Vector((x+2*dx,-.012,z0+b_)),.0065,GA,8)
    box(GYM,.05,.05,gh,YE,x=gx1+.02,z=.06); cyl(GYM@Vector((gx1+.06,-.05,1.0)),GYM@Vector((gx1+.06,-.05,1.3)),.014,STEEL,16)
    for i in range(2): box(frame('N',0,OH-.10-i*.115,-.16),OW-.1,.03,.085,PL,uvs=1.6)
    # dial, lamp, call panel
    DM=frame('N',0,3.40,.0); box(DM,1.32,.05,.70,ST,y=-.025,z=-.35,bev=.02); m=picture(AR+'dial.png',.5,.1,False,.25); quad(DM,1.24,.635,m,y=-.052); spot((0,1.6,4.3),(0,3.5,3.3),22,(1,.82,.6),50,.04)
    PM=frame('N',1.92,1.42,.0); box(PM,.27,.05,.56,ST,y=-.025,z=-.28,bev=.01); quad(PM,.235,.517,picture(AR+'panel.png',.35,.2,False,.45),y=-.052)
    for s_ in (-1,1): put('industrial_wall_sconce',frame('N',s_*2.35,2.35),s=1.4,anchor='back'); spot((s_*2.35,3.1,2.4),(s_*2.35,3.4,0),70,(1,.72,.42),100,.06)
    led(at(0,3.62),OW-.2,z=.012,col=GREEN,s=10,power=14,to=(0,-1,-.05)); put('hand_truck',at(-2.35,3.05,0,-20)); on('plastic_crate_01',2.55,2.9,12); put('fire_alarm',frame('N',-1.95,1.5),anchor='back'); area((0,-3,4),(0,3,1),4,3,95,(1,.88,.74))
    sticker(frame('N',-1.98,1.05),'stk-deadmaus',0,0,.18,-8); sticker(frame('N',2.0,.95),'stk-mt',0,0,.15,9)
else:
    BG.inputs[0].default_value=(1,.7,.5,1); BG.inputs[1].default_value=.02; CAM=(-.15,-2.2,1.55); TGT=(.05,3.5,1.66); FOV=68
    WALN=pbr('black_walnut_veneer_01',tint=(1,.80,.60),val=1.0,bump=.001,rough=(.25,.55)); DK=flat('dk',(.020,.021,.024),.7); floor(-4.5,4.5,-5,8,pbr('wood_floor_worn',val=.30,sat=.6,rough=(.10,.5),bump=.002,coat=.25),1.9); obj('c',[(-4.5,-5,3.75),(-4.5,8,3.75),(4.5,8,3.75),(4.5,-5,3.75)],[(0,1,2,3)],DK)
    for s_ in (-1,1): wallq(at(s_*3.3,-1,0,-90 if s_>0 else 90),12,3.75,DK,2)
    SL=[(.5,.08,.05),(.06,.12,.22),(.75,.62,.4),(.05,.05,.06),(.2,.33,.12),(.8,.4,.1),(.8,.78,.72),(.1,.1,.11),(.35,.10,.28),(.1,.38,.40)]; LP=[flat('lp',c,.4) for c in SL]
    ART=[WORK+f'way{i}.webp' for i in range(1,6)]+['art/wall_66.png','art/wall_68.png','art/wall_120.png',WORK+'amg1.webp',WORK+'vcb1.webp',WORK+'phancy1.webp',WORK+'sky2.webp']
    def spines(M,w,z,deep=.28):
        x=-w/2+.008
        while x<w/2-.012: t=random.choice((.0045,.0055,.007)); box(M,t,deep,.315,random.choice(LP),x=x,y=-.0,z=z,bev=0); x+=t+.0022
    def cover(M,x,z,k,y=-.17,s=.315):
        m=picture(ART[k%len(ART)],.35,.35,False,.03); i=image(ART[k%len(ART)]); a=i.size[0]/i.size[1]; u0=.5-.5/a; quad(M@Matrix.Translation((x,y,z+s/2))@Matrix.Rotation(rad(-7),4,'X'),s,s,m,uvs=[(u0,0),(1-u0,0),(1-u0,1),(u0,1)])
    def case(M,w,h=2.75,seed=0):
        """a tall record shelf, 34 cm deep, back against local y=.17"""
        box(M,w,.02,h,DK,y=.17); [box(M,.03,.36,h,WALN,x=s_*(w/2-.015),y=0) for s_ in (-1,1)]; R=7
        for r in range(R+1): box(M,w,.36,.026,WALN,z=r*(h-.026)/R,bev=.002)
        for r in range(R):
            z=r*(h-.026)/R+.026
            led(M,w-.1,y=-.165,z=z+(h/R)-.034,s=5,power=1.6 if r%2 else .9,to=(0,.4,-1),th=.005)
            if (r+seed)%3==1 and r>1: [cover(M,x,z,r*3+i+seed*4) for i,x in enumerate(np.arange(-w/2+.21,w/2-.15,.345))]
            else: spines(M,w-.07,z)
    GAP=1.12
    case(frame('N',-GAP/2-.98,0,.18),1.94,seed=0); case(frame('N',GAP/2+.98,0,.18),1.94,seed=1)
    # the middle shelf is the door, swung toward you
    HX=GAP/2; A_=68; DM=at(HX,3.14,.03,A_)@Matrix.Translation((-GAP/2,.0,0)); case(DM,GAP-.02,2.70,seed=2)
    box(frame('N',0,2.75,.18),6.6,.40,1.0,DK); [box(at(s_*2.95,3.32),.72,.4,2.75,DK) for s_ in (-1,1)]; [box(at(s_*GAP/2,4.4,0,90),2.0,.04,2.75,DK) for s_ in (-1,1)]; 
    PK=quad(at(0,6.4),2.5,4.5,screen(AR+'peek.png',1.5,False),z=1.48); PK.visible_diffuse=False
    led(at(-GAP/2+.03,3.36)@Matrix.Rotation(rad(90),4,'Y'),2.7,x=-1.36,s=14,col=GREEN,power=0); area((-.05,4.6,1.5),(-.15,0,.6),1.0,2.2,44,(1,.62,.32)); area((-.1,3.9,2.4),(-.3,1.5,0),.9,.3,34,GREEN)
    NM=frame('N',0,3.27,.42); neon(NM,AR+'records.png',1.75,(1,.22,.10),8,.0095,1.4); area((0,2.9,3.27),(0,3.5,3.2),1.6,.4,22,(1,.30,.14)); area((0,2.8,2.9),(0,0,0),1.6,.4,20,(1,.40,.2))
    # bins on both sides, full of records
    for s_ in (-1,1):
        for k in range(2):
            BM=at(s_*2.28,1.75-k*1.75,0,-90 if s_>0 else 90); box(BM,1.6,.86,.62,WALN,z=.10,uvs=1.0); box(BM,1.5,.78,.10,BLACK); [box(BM,1.6,.03,.22,WALN,y=q,z=.72) for q in (-.415,.415)]; [box(BM,.03,.86,.22,WALN,x=x,z=.72) for x in (-.785,-.26,.26,.785)]
            for c_ in range(3):
                for j in range(15): g=-.34+j*.046; M_=BM@Matrix.Translation((-.522+c_*.522,g,.74))@Matrix.Rotation(rad(-17),4,'X'); (cover(BM,-.522+c_*.522,.74,c_*5+k*3+(2 if s_>0 else 0),y=g-.02,s=.32) if j==0 else box(M_,.31,.004,.31,LP[(j*7+c_*3+k)%len(LP)],bev=0))
        for k in range(3): poster(at(s_*3.28,2.6-k*1.35,2.15,-90 if s_>0 else 90),('p_beastie','p_dilla','p_nyc','p_runepmd','p_oldskool','p_love')[k+(3 if s_>0 else 0)],.62,WALD if 0 else None)
        spot((s_*1.4,1.2,3.2),(s_*2.3,1.2,.8),60,(1,.80,.58),70,.05); spot((s_*1.4,.6,3.2),(s_*3.28,1.2,2.1),40,(1,.84,.66),60,.05)
    spot((-1.5,1.6,3.2),(-1.6,3.4,1.5),60,(1,.80,.58),70,.05); spot((1.5,1.6,3.2),(1.6,3.4,1.5),60,(1,.80,.58),70,.05); area((0,-2,3.2),(0,2,.5),3,2,18,(1,.8,.62)); box(at(0,1.1),1.3,2.9,.010,fabric((.10,.016,.018)),bev=.004)
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); C.objects.link(cam); S.camera=cam; cam.location=CAM; cam.rotation_euler=(Vector(TGT)-Vector(CAM)).to_track_quat('-Z','Y').to_euler(); cd.angle=rad(FOV); S.render.engine='CYCLES'
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
for d in pr.devices: d.use=d.type=='METAL'
c=S.cycles; c.device='GPU'; c.samples=int(arg.get('s',64)); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=7; c.sample_clamp_indirect=6; c.caustics_reflective=c.caustics_refractive=False
k=float(arg.get('k',1)); S.render.resolution_x,S.render.resolution_y=int(1600*k),int(900*k); S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=EXP; S.render.filepath=A(f"out/{arg.get('o','door'+DOOR)}.png"); bpy.ops.render.render(write_still=True); print('DONE')
