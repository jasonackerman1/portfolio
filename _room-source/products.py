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
def put9_(me,M): o=bpy.data.objects.new(me.name,me); C.objects.link(o); o.matrix_world=M; return o
for n in TEES: shotof(n,lambda:wear(teemesh(n),at(0,0,0)),(0,-1.75,-.30),(0,0,-.30))
import ast
st=open('../store9.py').read(); exec(st[st.index('def baked('):st.index('# --- mannequins ---')])   # the cap with its logo centered
shotof('hat',lambda:put9_(CAP,at(0,0,0,-10)),(0,-.95,.17),(0,-.02,.070),20)
# web sizes
from PIL import Image as PI
for n in list(TEES)+['hat']: PI.open(f'prod/{n}.png').convert('RGBA').save(f'../../img/shop/{n}.webp',quality=88,method=6)
d=PI.open('art/deck9.png').convert('RGBA').rotate(90,expand=True); k=920/d.height; d=d.resize((int(d.width*k),920),PI.LANCZOS); C_=PI.new('RGBA',(1000,1000),(0,0,0,0)); C_.alpha_composite(d,((1000-d.width)//2,40)); C_.save('../../img/shop/deck.webp',quality=90,method=6); print('PRODUCTS DONE')
