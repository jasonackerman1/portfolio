# Turns loft5.py into loft6.py (round 6). Run from _work: python ../make6.py
s=open('../loft5.py').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i+1); s=s[:i]+new+s[j:]
def r(a,b):
    global s
    assert a in s,a[:90]; s=s.replace(a,b)
r("# Round 5: the small dark loft with more air. Made by make5.py. Run from _work:  python ../loft5.py tod=night w=2400 s=40 o=r5","# Round 6. Made by make6.py. Run from _work:  python ../loft6.py tod=night w=2400 s=40 o=r6\n# tvl=0 turns off the TV's glow and neon=0 the DeadMaus neon (used to measure the light each one throws); depth=1 writes distances")
r("'art/queens2.png'","'art/queens3.png'"); r("'art/names_wall.png'","'art/names_fade.png'")
r("GREEN=(.30,1,.05);","TVL=arg.get('tvl','1')!='0'; NEON=arg.get('neon','1')!='0'; GREEN=(.30,1,.05);")
r("emit('nb',(.22,1,.03),5)","emit('nb',(.22,1,.03),5 if NEON else .25)"); r(",.6,.6,9,GREEN)",",.6,.6,9 if NEON else .001,GREEN)")
# monitors on arms
cut("def mon(x,y,r,w,h,im,z,s=1.25):","mon(0,3.14,0","""def mon(x,y,r,w,h,im,z,s=1.25):
    M=at(x,y,0,r); box(M,w+.018,.022,h+.018,PLASTIC,z=z-h/2-.009,bev=.005); quad(M,w,h,screen(im,s),y=-.0120,z=z); box(M,.11,.018,.11,DKSTEEL,y=.02,z=z-.055,bev=.003)
    b=M@Vector((0,.03,z)); p=Vector((x*.62,3.335,z-.02)); e=(b+p)/2+Vector((.10 if x<=0 else -.10,.02,0)); j=Vector((p.x,p.y,DZ))
    cyl(j,p+Vector((0,0,.05)),.017,DKSTEEL,24); cyl(j,j+Vector((0,0,.012)),.045,DKSTEEL,32); box(at(p.x,p.y-.02,0),.07,.09,.016,DKSTEEL,z=DZ-.062)
    for q,w_ in ((p,.022),(e,.022),(b,.018)): cyl(q-Vector((0,0,.022)),q+Vector((0,0,.022)),w_,DKSTEEL,24)
    cyl(p,e,.013,DKSTEEL,20); cyl(e,b,.013,DKSTEEL,20)
""")
# pegboard: everything hangs on real hooks, close to the board
cut("def pin(n,u,z,w,r=0):","box(M,.72,.11,.018,WALD,.46","""CHR=flat('chrome',(.62,.63,.65),.18,1)
def pegs(u,ztop,w,out=.045):
    for sx in (-1,1):
        x=round((u+sx*w*.27)/.04)*.04; z=round(ztop/.04)*.04; a=M@Vector((x,-.010,z)); b=M@Vector((x,-out,z-.004)); cyl(a,b,.0032,CHR,10); cyl(b,b+Vector((0,0,.014)),.0032,CHR,10); box(M,.014,.004,.030,CHR,x,-.012,z-.015,bev=.001)
def pin(n,u,z,w,r=0,drop=.42): i=image(CUT+n+'.png'); pinned(M,n,u,z,w,.017,r,.03); pegs(u,z+w*i.size[1]/i.size[0]*drop*.5,w)
def pin3(n,u,z,size,ax=0,only=None,tilt=0,spin=0,d=.013,pw=None): fit(n,M@Matrix.Translation((u,-d,z)),size,ax,only,spin,tilt,'back'); pegs(u,z-(pw or size)*.10,(pw or size),.06)
def padonly(p):
    P_=[q[2]@Vector(c) for q in lib('snespad') for c in q[3]]; lo=min(v.x for v in P_); hi=max(v.x for v in P_); c=[(p[2]@Vector(k)).x for k in p[3]]; return max(c)-min(c)<.35*(hi-lo) and (max(c)+min(c))/2<lo+.30*(hi-lo)
pin('glove',-.54,.37,.54,-4); pin3('zapper',.06,.40,.40); pin('gameboy',.43,.33,.165); pin('gba',.73,.39,.27,3)
pin('nes',-.70,.03,.30); pin3('snespad',-.33,.02,.27,0,padonly,90,90); pin('n64',.04,.00,.27); pin3('gcpad',.39,.01,.26,0,None,90); pin3('ps2pad',.72,.03,.26)
pin3('xbox360',-.68,-.33,.25); pin3('ds',-.32,-.34,.22)
""")
# wall and posters
r("slap('p_beastie',Y0+.50,1.80,.50,-4.5,.000); slap('p_dilla',Y0+1.18,1.93,.54,3.5,.004); slap('p_runepmd',Y0+.92,1.28,.46,-2,.010)","slap('p_beastie',Y0+.44,2.28,.50,-4.5,.000); slap('p_dilla',Y0+1.28,2.02,.54,3.5,.004); slap('p_runepmd',Y0+.62,1.46,.46,-2.5,.010)")
cut("Q=frame('W',2.55,2.55,.05);","track((-2.6,-1.35,TZ),(X0,-2.35,1.8)","""Q=frame('S',2.62,2.66,.20); box(Q,1.42,.06,.44,BLACK,z=-.22,bev=.005); quad(Q,1.38,.4278,screen('art/p_queens.png',1.0,False),y=-.031); [cyl(Q@Vector((x,0,.22)),Q@Vector((x,0,.60)),.010,BLACK,12) for x in (-.5,.5)]
""")
# the store: display forms, not mannequins
cut("STX=1.28; mq(","barrack(.02,","""TEES['lime']=((.17,.36,.02),None,.2); TEES['navy']=((.018,.045,.12),None,.2); TEES['orange']=((.62,.17,.02),None,.2)
def plain(n): return garment('blanktee',n,.60,TEES[n][0])
def form(x,y,n,turn=0,top=1.52):
    r_=look(x,y)+turn; F_=at(x,y,0,r_); wear(teemesh(n),at(x,y,top,r_)); MB=flat('form',(.020,.020,.022),.55)
    for (a,b,c),(dx,dy,dz) in (((.150,.072,.28),(0,.006,-.38)),((.175,.048,.060),(0,.012,-.150)),((.056,.050,.085),(0,.010,-.035))):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=24); o=bpy.context.object; smooth(o); o.data.materials.append(MB); o.matrix_world=F_@Matrix.Translation((dx,dy,top+dz))@Matrix.Diagonal((a,b,c,1))
    q=F_@Vector((0,.006,top)); cyl(q+Vector((0,0,-.02)),q+Vector((0,0,.045)),.052,MB,40); cyl(q+Vector((0,0,.045)),q+Vector((0,0,.060)),.056,WALD,40); cyl(q+Vector((0,0,.060)),q+Vector((0,0,.082)),.014,CHR,20)
    c=F_@Vector((0,.006,0)); cyl(c,c+Vector((0,0,top-.6)),.012,CHR,20); cyl(c,c+Vector((0,0,.022)),.18,GL,64); cyl(c+Vector((0,0,.004)),c+Vector((0,0,.012)),.185,emit('mb',GREEN,4),64)
STX=1.28; form(STX-.40,-2.62,'deadmeat',3,1.56); form(STX+.42,-2.62,'deadmaus',-3,1.56)
""")
r("[('deadmeat',4),('selfmade',4)]","[('selfmade',5),('haterhater',4)]"); r("[('think',4),('haterhater',4)]","[('MT',5),('splatmaus',4)]")
r("((-.34,6,[BK]),(0,6,[(.42,.02,.025)]),(.34,6,[(.07,.072,.078)]))","((-.34,6,[(.17,.36,.02)]),(0,6,[(.62,.17,.02)]),(.34,6,[(.018,.045,.12)]))"); r("((-.34,BK),(0,(.17,.34,.02)),(.34,BK))","((-.34,BK),(0,(.42,.02,.025)),(.34,BK))")
r("box(frame('W',c,Z0-.05,.15),ww+.2,.40,.05,WALD,bev=.004)","box(frame('W',c,Z0-.05,.03),ww+.16,.16,.05,WALD,bev=.004)")
# the lounge: a modern sectional and a low table
cut("box(at(-2.15,.40,0,4),2.1,2.5","track((-2.2,1.55,TZ),(-2.6,.7,.4)","""box(at(-2.35,.10,0,0),2.3,3.3,.012,pbr('poly_wool_herringbone',tint=(.9,.86,.78),val=.75,bump=.004),z=.001,bev=.004,uvs=.6)
fit('sofagreen',at(-2.90,.08,0,90),2.66,0); CTX,CTY=-2.16,.66; fit('giotto',at(CTX,CTY,.013,0),.80,0,lambda p:'Giotto' in p[0]); tz=drop(CTX+.05,CTY+.05,1.2)
fit('tr808',at(CTX+.02,CTY+.14,tz,look(CTX,CTY)+8),.40,0); BQ=at(CTX-.10,CTY-.20,tz,look(CTX,CTY)-14); box(BQ,.26,.19,.030,flat('bk1',(.40,.05,.03),.5),bev=.002); box(BQ,.23,.17,.026,flat('bk2',(.55,.50,.42),.6),z=.0305,bev=.002); q=BQ@Vector((0,0,.058)); standee('funko_889698268981__09522',q.x,q.y,q.z,h=.15)
put('spray_paint_bottles',at(CTX+.22,CTY-.16,tz,30),s=.9); put('potted_plant_01',at(-3.46,1.83,0,20),s=1.02)
""")
r("standee('funko_889698268981__09522',X1-.24,TVY-.50,.48,h=.20); ","standee('pop0',X1-.24,TVY-.50,.48,h=.15); ")
r("track((-2.2,1.55,TZ),(-2.6,.7,.4),22,(1,.80,.58),50)","track((-1.6,1.55,TZ),(-2.5,.2,.4),40,(1,.84,.66),64); track((-1.6,-1.35,TZ),(-2.6,-.6,.4),30,(1,.84,.66),60)")
# light thrown by the TV
r("led(frame('E',-TVY,1.86,.03)","TVL and area((X1-.12,TVY,1.42),(0,TVY,1.1),1.4,.8,15,(.86,.92,1)); led(frame('E',-TVY,1.86,.03)")
# distances for the moving camera
s=s.rstrip()
i=s.index("exec(tail)",s.index("src=open('../build.py')")); s=s[:i]+"""
if 'depth' in arg:
    tail=tail.replace("c.use_denoising=True","c.use_denoising=False").replace("bpy.ops.render.render(write_still=True)\\nprint('DONE')","bpy.ops.render.render(write_still=True)\\nprint('DONE')"); S.view_layers[0].use_pass_z=True
    tail=tail.replace("S.render.image_settings.file_format='PNG'","S.render.image_settings.media_type='MULTI_LAYER_IMAGE'; S.render.image_settings.file_format='OPEN_EXR_MULTILAYER'").replace("+'.png')","+'.exr')",1)
exec(tail)
"""
open('../loft6.py','w').write(s); print('loft6.py written')
