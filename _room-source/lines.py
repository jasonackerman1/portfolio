# Blueprint line drawings taken from the 3D models, and an exploded controller.
import bpy,os,sys,math
import numpy as np
from mathutils import Vector,Matrix
from math import radians as rad
def start(w,h,samples=32):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=d.type=='METAL'
    s.cycles.device='GPU'; s.cycles.samples=samples; s.render.resolution_x,s.render.resolution_y=w,h; s.view_settings.view_transform='Standard'; wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; return s
def bounds(M):
    P=[o.matrix_world@Vector(c) for o in M for c in o.bound_box]; return Vector([min(p[i] for p in P) for i in range(3)]),Vector([max(p[i] for p in P) for i in range(3)])
def cam(s,c,d,scale,up='Y'):
    cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; cd.ortho_scale=scale; o=bpy.data.objects.new('c',cd); s.collection.objects.link(o); s.camera=o; d=Vector(d).normalized(); o.location=c+d*50*max(1,scale); o.rotation_euler=(-d).to_track_quat('-Z',up).to_euler(); cd.clip_end=1e6; return o
def normals(name,views,keep=None):
    for tag,d in views.items():
        s=start(1500,1000,16); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
        bpy.ops.import_scene.gltf(filepath=os.path.abspath(f'assets/{name}/{name}.glb')); bpy.context.view_layer.update(); M=[o for o in bpy.data.objects if o.type=='MESH']
        if keep: M=keep(M); [setattr(o,'hide_render',o not in M) for o in bpy.data.objects if o.type=='MESH']
        lo,hi=bounds(M); m=bpy.data.materials.new('n'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); g=t.nodes.new('ShaderNodeNewGeometry'); v=t.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; v.inputs[1].default_value=v.inputs[2].default_value=(.5,.5,.5); e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(g.outputs['Normal'],v.inputs[0]); t.links.new(v.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0])
        for q in M: q.data.materials.clear(); q.data.materials.append(m)
        size=hi-lo; cam(s,(lo+hi)/2,d,max(size.x,size.y,size.z)*1.12); s.render.filepath=os.path.abspath(f'art/n_{name}_{tag}.png'); bpy.ops.render.render(write_still=True)
V=dict(side=(0,-1,.0001),top=(0,-.0001,1),front=(-1,0,.0001),iso=(-.8,-1,.55))
normals('batmobile',V)
def onemac(M):
    M=sorted(M,key=lambda o:(o.matrix_world@Vector(o.bound_box[0])).y); lo=bounds([M[0]])[0].y; return [o for o in M if bounds([o])[0].y<lo+28]
normals('mac84',dict(front=(0,-1,.0001),side=(1,0,.0001),iso=(1,-.75,.45)),onemac)
# exploded controller, drawn from scratch
s=start(1200,1600,96); s.view_settings.view_transform='AgX'; s.world.node_tree.nodes['Background'].inputs[0].default_value=(.93,.89,.80,1); s.render.film_transparent=True
def mat(c,r=.45,m=0):
    k=bpy.data.materials.new('m'); k.use_nodes=True; b=k.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; return k
def box(x,y,z,w,d,h,m,b=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(w,d,h); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=4; return o
def cyl(x,y,z,r,h,m): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),vertices=48); o=bpy.context.object; o.data.materials.append(m); q=o.modifiers.new('b','BEVEL'); q.width=.012; q.segments=3; return o
G=mat((.62,.6,.57)); DK=mat((.03,.03,.035)); RED=mat((.72,.03,.03),.25); PCB=mat((.03,.22,.09),.35); GOLD=mat((.8,.55,.15),.25,1); RUB=mat((.16,.17,.2),.8); SIL=mat((.7,.7,.72),.2,1); LG=mat((.42,.41,.4))
def holes(y): return [(-.95,y),(.62,y),(1.0,y)]
box(0,0,-2.1,2.6,1.15,.16,G,.05)
for x in (-1.1,1.1):
    for y in (-.42,.42): cyl(x,y,-1.98,.06,.16,G); cyl(x,y,-3.0,.05,.04,SIL); cyl(x,y,-3.16,.022,.3,SIL)
box(0,0,-1.15,2.25,.85,.05,PCB,.01); box(-.1,.05,-1.07,.52,.24,.1,DK,.01)
for i in range(8): box(-.1-.22+i*.063,.05,-1.1,.02,.34,.02,SIL,.002)
for x in (-.78,.55,.95):
    cyl(x,-.1,-1.118,.13,.012,GOLD)
for i in range(6): box(-.9+i*.1,.34,-1.118,.03,.1,.01,GOLD,.001); box(.4+i*.1,.32,-1.1,.05,.03,.03,mat((.5,.25,.1)),.004)
box(-.82,-.02,-.3,.62,.62,.06,RUB,.03); [cyl(-.82+a*.17,-.02+b*.17,-.24,.075,.09,RUB) for a,b in ((1,0),(-1,0),(0,1),(0,-1))]; box(.75,-.1,-.3,.8,.4,.06,RUB,.03); [cyl(x,-.1,-.24,.12,.09,RUB) for x in (.55,.95)]; box(-.08,-.2,-.3,.52,.2,.05,RUB,.02)
box(-.82,-.02,.45,.16,.5,.14,DK,.02); box(-.82,-.02,.45,.5,.16,.14,DK,.02); [cyl(x,-.1,.45,.14,.14,RED) for x in (.55,.95)]; [box(x,-.2,.45,.2,.07,.1,DK,.02) for x in (-.2,.06)]
box(0,0,1.35,2.6,1.15,.2,G,.05); box(0,-.02,1.455,2.36,.88,.012,DK,.005); 
for a in (1,-1): box(-.82+a*.0,-.02,1.463,.17,.54,.01,LG,.004); box(-.82,-.02,1.464,.54,.17,.01,LG,.004)
[box(x,-.1,1.463,.34,.34,.01,LG,.02) for x in (.55,.95)]; [cyl(x,-.1,1.47,.15,.01,mat((.01,.01,.01))) for x in (.55,.95)]; [box(-.08,y,1.463,.56,h,.01,LG,.02) for y,h in ((.33,.06),(.2,.06),(-.2,.16),(-.38,.06))]; box(.75,.28,1.464,.5,.06,.008,RED,.002)
ln=mat((.25,.22,.2))
for x,y in ((-1.1,-.42),(1.1,-.42),(-1.1,.42),(1.1,.42)): cyl(x,y,-.75,.005,4.6,ln)
l=bpy.data.lights.new('a','AREA'); l.energy=900; l.size=5; o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=(-4,-5,7); o.rotation_euler=(Vector((0,0,-.6))-o.location).to_track_quat('-Z','Y').to_euler()
cam(s,Vector((0,0,-.85)),(-.62,-1,.72),5.3); s.render.filepath=os.path.abspath('art/exploded.png'); bpy.ops.render.render(write_still=True)
