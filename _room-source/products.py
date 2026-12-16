# Clean product pictures for the store page, transparent background.
L=open('../loft4.py').read(); import ast,sys,re,glob
pre=L[:L.index('GREEN=(')]; exec(pre); TEES['mindblown']=(BK,W_,.29); TEES['selfmade']=((.17,.175,.185),(.012,.012,.014),.31)
import os; os.makedirs('prod',exist_ok=True)
def shotof(n,build,pos,tgt,ang=24,res=(1000,1000)):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    build(); S.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=d.type=='METAL'
    S.cycles.device='GPU'; S.cycles.samples=96; S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.5; S.render.resolution_x,S.render.resolution_y=res
    for q,t,e,s in (((-1.2,-1.5,1.1),(0,0,-.3),34,1.0),((1.4,-1.1,.4),(0,0,-.3),14,1.2),((0,1.0,1.0),(0,0,-.2),30,.8)):
        l=bpy.data.lights.new('a','AREA'); l.size=s; l.energy=e; o=bpy.data.objects.new('a',l); C.objects.link(o); o.location=q; o.rotation_euler=(Vector(t)-Vector(q)).to_track_quat('-Z','Y').to_euler()
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); C.objects.link(co); S.camera=co; co.location=pos; co.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); cd.angle=rad(ang); S.render.filepath=A(f'prod/{n}.png'); bpy.ops.render.render(write_still=True)
for n in TEES: shotof(n,lambda:wear(teemesh(n),at(0,0,0)),(0,-1.75,-.30),(0,0,-.30))
def hat():
    capon(at(0,0,0,-14),BK,size=.19); quad(at(0,0,0,-14)@Matrix.Translation((0,-.0905,.094))@Matrix.Rotation(rad(-24),4,'X'),.062,.062,picture('art/maus_w.png',.8,0,True))
shotof('hat',hat,(0,-.95,.16),(0,-.03,.075),20)
