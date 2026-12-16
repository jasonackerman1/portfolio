# Clothes: shirts, mannequins, racks, caps. Uses helpers from loft4.py.
DES='design/'
def printmat(col,design,ink=None,rough=.92,fab=True):
    m,t,b=nodes('wear'); L=t.links.new; inp(b,Roughness=rough,Sheen_Weight=.22,Sheen_Roughness=.5); base=t.nodes.new('ShaderNodeRGB'); base.outputs[0].default_value=(*col,1); out=base.outputs[0]
    if design:
        uv=t.nodes.new('ShaderNodeUVMap'); uv.uv_map='print'; p=tx(t,design if '/' in design else DES+design+'.png',ext='CLIP'); L(uv.outputs[0],p.inputs[0]); x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; L(p.outputs[1],x.inputs[0]); L(out,x.inputs[6])
        if ink: x.inputs[7].default_value=(*ink,1)
        else: L(p.outputs[0],x.inputs[7])
        out=x.outputs[2]
    L(out,b.inputs['Base Color']); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=900; g=t.nodes.new('ShaderNodeTexCoord'); L(g.outputs['Object'],n.inputs['Vector']); q=t.nodes.new('ShaderNodeBump'); q.inputs['Distance'].default_value=.0008; q.inputs['Strength'].default_value=.35; L(n.outputs[0],q.inputs['Height'])
    b.inputs['Normal'].default_value; L(q.outputs[0],b.inputs['Normal']); return m
WEAR={}; LOGO_DROP=.118 # how far the print starts below the collar
def garment(model,key,width,col,design=None,ink=None,pw=.27,pz=.16,only=None):
    """a mesh in meters, centered, top at z=0, front facing -y, with the design printed on the chest"""
    k=(model,key)
    if k in WEAR: return WEAR[k]
    P=[p for p in lib(model) if not only or only(p)]; import bmesh; bm=bmesh.new()
    for n,d,m,b in P: t=d.copy(); t.transform(m); bm.from_mesh(t)
    me=bpy.data.meshes.new('g_'+key); bm.to_mesh(me); bm.free(); co=np.zeros(len(me.vertices)*3,'float32'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); lo,hi=co.min(0),co.max(0); s=width/(hi[0]-lo[0]); co=(co-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,hi[2]]))*s; me.vertices.foreach_set('co',co.ravel()); me.update()
    asp=1
    if design: i=image(design if '/' in design else DES+design+'.png'); asp=i.size[1]/i.size[0]
    if design and '/' not in design:
        from PIL import Image as PI
        a=PI.open(DES+design+'.png').split()[3].getbbox(); W_,H_=i.size; crop=(a[0]/W_,1-a[3]/H_,(a[2]-a[0])/W_,(a[3]-a[1])/H_); asp=(a[3]-a[1])/(a[2]-a[0])
    else: crop=(0,0,1,1)
    u=me.uv_layers.new(name='print'); ph=pw*asp; nl=len(me.loops); vi=np.zeros(nl,'int32'); me.loops.foreach_get('vertex_index',vi); fn=np.zeros(len(me.polygons)*3,'float32'); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); lt=np.zeros(len(me.polygons),'int32'); me.polygons.foreach_get('loop_total',lt); front=np.repeat(fn[:,1]<.15,lt); c=co[vi]; U=c[:,0]/pw+.5; V=(c[:,2]+pz)/ph+1; ok=front; uv=np.stack([np.where(ok,crop[0]+U*crop[2],-9),np.where(ok,crop[1]+V*crop[3],-9)],1).astype('float32'); u.data.foreach_set('uv',uv.ravel())
    me.materials.clear(); me.materials.append(printmat(col,design,ink)); me.polygons.foreach_set('material_index',np.zeros(len(me.polygons),'int32')); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.update(); WEAR[k]=me; return me
def wear(me,M): o=bpy.data.objects.new('wear',me); C.objects.link(o); o.matrix_world=M; return o
W_=(.82,.81,.78); BK=(.012,.012,.014); TEES=dict(deadmaus=(BK,W_,.27),splatmaus=(BK,W_,.33),deadmeat=((.42,.02,.025),W_,.28),selfmade=((.17,.175,.185),(.012,.012,.014),.31),think=(W_,None,.22),haterhater=((.018,.045,.12),W_,.23),meetthevillians=(BK,W_,.29),MT=((.06,.062,.067),None,.19))
def teemesh(n,width=.60): c,i,w=TEES[n]; return garment('blanktee',n,width,c,n,i,w,LOGO_DROP if n not in('selfmade','meetthevillians') else LOGO_DROP+.015)
def hung(n,M,k=6,gap=.065):
    """k of one shirt on hangers, along the bar that runs away from the viewer"""
    me=teemesh(n)
    for i in range(k):
        X=M@Matrix.Translation((random.uniform(-.006,.006),i*gap,0))@Matrix.Rotation(rad(random.uniform(-3,3)),4,'Z'); wear(me,X@Matrix.Translation((0,0,-.075))); fit('hanger',X@Matrix.Translation((0,0,-.19)),.43,0)
def barrack(x,y,r,items,h=1.62,length=.95):
    """a black bar rack, seen end-on; items = list of (design, count)"""
    M=at(x,y,0,r); R=.012
    for a in (0,length):
        for s in (-1,1): cyl(M@Vector((s*.27,a,.03)),M@Vector((s*.27,a,h)),R,BLACK,12)
        cyl(M@Vector((-.27,a,h)),M@Vector((.27,a,h)),R,BLACK,12); cyl(M@Vector((-.27,a,.04)),M@Vector((.27,a,.04)),R,BLACK,12)
    for s in (-1,1): cyl(M@Vector((s*.27,0,.04)),M@Vector((s*.27,length,.04)),R,BLACK,12)
    cyl(M@Vector((0,-.03,h)),M@Vector((0,length+.03,h)),R,BLACK,12); y0=.04
    for n,k in items: hung(n,M@Matrix.Translation((0,y0,h+.0)),k); y0+=k*.065+.07
def manneq(x,y,r,n,h=1.80,z=0,pants=(.02,.022,.028),skin=(.60,.59,.57)):
    P=[p for p in lib('manneq')]; pts=[m@Vector(c) for _,_,m,b in P for c in b]; big=max(P,key=lambda p:len(p[1].vertices)); M=at(x,y,z,r); o=fit('manneq',M,h,2,lambda p:p[0]==big[0])[0]; m,t,b=nodes('mq'); K=t.links.new; g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],s.inputs[0])
    def mth(op,a,c=None):
        q=t.nodes.new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,c)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: K(v,q.inputs[i])
        return q.outputs[0]
    R=mth('SQRT',mth('ADD',mth('POWER',mth('SUBTRACT',s.outputs[0],x),2),mth('POWER',mth('SUBTRACT',s.outputs[1],y),2))); Z=s.outputs[2]
    leg=mth('MULTIPLY',mth('LESS_THAN',Z,z+h*.555),mth('LESS_THAN',R,.235)); X=t.nodes.new('ShaderNodeMix'); X.data_type='RGBA'; X.inputs[6].default_value=(*skin,1); X.inputs[7].default_value=(*pants,1); K(leg,X.inputs[0]); K(X.outputs[2],b.inputs['Base Color'])
    hide=mth('MULTIPLY',mth('MULTIPLY',mth('GREATER_THAN',Z,z+h*.56),mth('LESS_THAN',Z,z+h*.835)),mth('MULTIPLY',mth('LESS_THAN',R,.245),mth('GREATER_THAN',R,.07))); K(mth('SUBTRACT',1.0,hide),b.inputs['Alpha']) # nothing under the shirt, so nothing pokes through
    inp(b,Roughness=.42); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(m); smooth(o); return o
def capon(M,col=BK,ink=W_,size=.185,model='cap2'):
    """a cap with DeadMaus stitched on the front panel"""
    P=lib(model); objs=fit(model,M,size,0)
    for o in objs: o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(fabric(col)); smooth(o)
    return objs
