# The Mindless Tees corner: two dressed mannequins, two low racks, and a table with the deck and the cap.
def look(x,y): return math.degrees(math.atan2(-x,y))
def baked(name,key,k=1,spin=0,only=None):
    """one mesh from a model: turned, scaled, centered in x and y, standing on z=0"""
    import bmesh
    bm=bmesh.new()
    for n,d,m,b in lib(name):
        if only and not only((n,d,m,b)): continue
        t=d.copy(); t.transform(m); bm.from_mesh(t)
    me=bpy.data.meshes.new(key); bm.to_mesh(me); bm.free(); me.transform(Matrix.Rotation(rad(spin),4,'Z')); return me
def coords(me): c=np.zeros(len(me.vertices)*3,'float32'); me.vertices.foreach_get('co',c); return c.reshape(-1,3)
def setc(me,c): me.vertices.foreach_set('co',c.astype('float32').ravel()); me.update()
def smoothed(me): me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.update()
# --- the DeadMaus cap, with the logo centered on the front like the real one ---
def capmesh(width=.185):
    me=baked('cap2','cap9'); c=coords(me); lo,hi=c.min(0),c.max(0); crown=c[c[:,2]>lo[2]+.55*(hi[2]-lo[2])]; q=(crown.min(0)+crown.max(0))/2; low=c[c[:,2]<lo[2]+.4*(hi[2]-lo[2])]; d=low[:,:2]-q[:2]; far=d[np.argsort(-(d**2).sum(1))[:len(d)//30]].mean(0); a=-math.pi/2-math.atan2(far[1],far[0])
    me.transform(Matrix.Rotation(a,4,'Z')@Matrix.Translation((-q[0],-q[1],-lo[2]))); c=coords(me); crown=c[c[:,2]>.5*c[:,2].max()]; k=width/(crown[:,0].max()-crown[:,0].min()); setc(me,c*k); c=c*k; print('cap turned',round(math.degrees(a)),'size',c.max(0)-c.min(0))
    i=image(DES+'deadmaus.png'); from PIL import Image as PI; a_=PI.open(DES+'deadmaus.png').split()[3].getbbox(); W0,H0=i.size; crop=(a_[0]/W0,1-a_[3]/H0,(a_[2]-a_[0])/W0,(a_[3]-a_[1])/H0); pw=.060; ph=pw*(a_[3]-a_[1])/(a_[2]-a_[0]); zc=c[:,2].max()*.60
    nl=len(me.loops); vi=np.zeros(nl,'int32'); me.loops.foreach_get('vertex_index',vi); v=c[vi]; U=v[:,0]/pw+.5; V=(v[:,2]-zc)/ph+.5; ok=(v[:,1]<-.02)&(v[:,2]>c[:,2].max()*.34); uv=np.stack([np.where(ok,crop[0]+U*crop[2],-9),np.where(ok,crop[1]+V*crop[3],-9)],1).astype('float32'); u=me.uv_layers.new(name='print'); u.data.foreach_set('uv',uv.ravel())
    me.materials.clear(); me.materials.append(printmat(BK,'deadmaus',W_)); me.polygons.foreach_set('material_index',np.zeros(len(me.polygons),'int32')); smoothed(me); return me
CAP=capmesh()
# --- mannequins ---
SKIN=flat('skin9',(.50,.50,.53),.38)
def body(h=1.80):
    big=max(lib('manneq'),key=lambda p:0 if 'Ico' in p[0] else len(p[1].vertices)); me=baked('manneq','body9',only=lambda p:p[0]==big[0]); import bmesh
    c=coords(me); lo,hi=c.min(0),c.max(0); k=h/(hi[2]-lo[2]); setc(me,(c-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]]))*k)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=3,use_grid_fill=True,smooth=.6); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.12 or (v.co.z<h*.825 and abs(v.co.x)<.205 and v.co.z>.12)],context='VERTS'); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(SKIN); smoothed(me); return me
BODY=body()
def shoes(gap=.07):
    me=baked('aj_bw','shoes9'); c=coords(me); lo,hi=c.min(0),c.max(0); c=c-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]]); k=.31/(hi[1]-lo[1]); c*=k; c[:,0]+=np.where(c[:,0]>0,gap,-gap); setc(me,c); return me
def keepmats(me,name):
    me.materials.clear(); idx=[]
    for n,d,m,b in lib(name):
        base=len(me.materials); [me.materials.append(x) for x in d.materials]; a=np.zeros(len(d.polygons),'int32'); d.polygons.foreach_get('material_index',a); idx.append(a+base)
    me.polygons.foreach_set('material_index',np.concatenate(idx)); smoothed(me); return me
SHOES=keepmats(shoes(),'aj_bw')
def put9(me,M): o=bpy.data.objects.new(me.name,me); C.objects.link(o); o.matrix_world=M; return o
def person(x,y,tee,pants,turn=0,hat=True,z=.06,tint=None):
    r_=look(x,y)+turn; M=at(x,y,z,r_); put9(BODY,M); put9(SHOES,M@Matrix.Translation((0,-.035,0))); P=fit(pants,M@Matrix.Translation((0,.005,.085)),1.00,2)
    if tint: recolor(P,*tint)
    wear(teemesh(tee,.62),M@Matrix.Translation((0,0,1.565))@Matrix.Diagonal((1,1.26,1.02,1)))
    if hat: put9(CAP,M@Matrix.Translation((0,.005,1.705)))
    cyl((x,y,0),(x,y,z),.33,GL,96); cyl((x,y,.008),(x,y,.022),.338,emit('mb9',GREEN,4),96)
# --- low racks, turned so you can see every shirt ---
def rack9(x,y,turn,items,h=1.30,gap=.115):
    L=len(items)*gap+.16; M=at(x,y,0,look(x,y)+turn)@Matrix.Translation((0,-L/2,0)); R=.013
    A_=(.10+gap/2,L)
    for a in A_: cyl(M@Vector((0,a,.03)),M@Vector((0,a,h)),R,BLACK,16); cyl(M@Vector((-.24,a,.03)),M@Vector((.24,a,.03)),R,BLACK,16)
    for q in (h,): cyl(M@Vector((0,-.0,q)),M@Vector((0,L,q)),R,BLACK,16)
    cyl(M@Vector((0,A_[0],.16)),M@Vector((0,L,.16)),R*.8,BLACK,16)
    for i,n in enumerate(items): hung(n,M@Matrix.Translation((0,.10+i*gap-(.03 if i==0 else 0),h))@Matrix.Rotation(rad(-turn*(.85 if i==0 else 0)),4,'Z'),1)
STX=1.28
person(STX-.50,-2.72,'deadmeat','sweat',12); person(STX+.50,-2.72,'deadmaus','jeans17',-12,tint=(.5,.75,.42))
rack9(-.16,-2.22,24,['selfmade','splatmaus','deadmeat','think','haterhater','deadmaus']); rack9(2.78,-2.02,-24,['splatmaus','MT','haterhater','selfmade','deadmaus','think'])
# --- the table: his skate deck on a stand, and the cap ---
ty=-1.86; tb=at(STX,ty,0,180); box(tb,1.24,.46,.04,WALD,z=.56,bev=.004,uvs=1.0); box(tb,1.16,.40,.42,flat('tb9',(.016,.016,.018),.4),z=.14,bev=.004); [box(tb,.030,.018,.42,WALD,-.565+i*.0455,-.207,.14,bev=.002) for i in range(26)]; led(tb,1.14,y=-.16,z=.125,col=GREEN,s=6,power=5)
def deck9(M,w=.80,hh=.205):
    NX,NY=60,10; v=[];f=[];uv=[]
    for j in range(NY+1):
        for i in range(NX+1): q=i/NX-.5; x=j/NY-.5; k=max(0,abs(q)-.34)/.16; v.append((q*w,.055*k*k+.010*(1-(2*x)**2),x*hh))
    for j in range(NY):
        for i in range(NX): a=j*(NX+1)+i; f.append((a,a+1,a+NX+2,a+NX+1)); uv+=[(p/NX,t_/NY) for p,t_ in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
    o=obj('deck9',v,f,picture('art/deck9.png',.22,.5,True,.03),uv,M); smooth(o); e=o.modifiers.new('s','SOLIDIFY'); e.thickness=.011; e.offset=1
SD=tb@Matrix.Translation((-.17,.02,.60)); deck9(SD@Matrix.Translation((0,-.01,.145))@Matrix.Rotation(rad(-22),4,'X'))
for x in (-.22,.22): cyl(SD@Vector((x,-.075,.006)),SD@Vector((x,.11,.006)),.006,CHR,12); cyl(SD@Vector((x,.02,.006)),SD@Vector((x,.085,.20)),.006,CHR,12); cyl(SD@Vector((x,-.075,.006)),SD@Vector((x,-.075,.035)),.006,CHR,12)
HS=tb@Matrix.Translation((.43,.0,.60)); cyl(HS@Vector((0,0,0)),HS@Vector((0,0,.012)),.075,GL,64); cyl(HS@Vector((0,0,0)),HS@Vector((0,0,.10)),.008,CHR,16); put9(CAP,HS@Matrix.Translation((0,0,.085))@Matrix.Rotation(rad(-10),4,'Z'))
for p,to,e in (((STX-.5,-1.1,TZ),(STX-.5,-2.72,1.2),46),((STX+.5,-1.1,TZ),(STX+.5,-2.72,1.2),50),((-.1,-1.0,TZ),(-.16,-2.2,.95),34),((2.5,-1.0,TZ),(2.78,-2.0,.95),34),((STX,-.6,TZ),(STX,ty,.65),34)): track(p,to,e,(1,.92,.82),44)
for u in (-2.6,-1.0,.8,2.6): track((-u,-1.35,TZ),(-u,Y0,2.15),34,(1,.93,.84),62)
