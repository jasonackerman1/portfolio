# Contact sheet of models. Run from _work: python ../lineup.py
L=open('../loft7.py').read(); pre=L[:L.index('# ---------- helpers')]; exec(pre)
N=sys.argv[1].split(','); 
for i,n in enumerate(N):
    n,ax=n.split(':') if ':' in n else (n,'2')
    try: fit(n,at((i-(len(N)-1)/2)*1.1,0,0,0),1.0,int(ax)); print(n,[(p[0][:18],len(p[1].vertices)) for p in lib(n)][:8])
    except Exception as e: print(n,repr(e))
obj('f',[(-9,-5,0),(9,-5,0),(9,5,0),(-9,5,0)],[(0,1,2,3)],flat('g',(.35,.35,.36),.8))
area((-3,-4,4),(0,0,.5),3,3,260,(1,1,1)); area((4,-3,2),(0,0,.5),2,2,120,(1,1,1))
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); C.objects.link(co); S.camera=co; co.location=(0,-11,1.6); co.rotation_euler=(rad(84.5),0,0); cd.angle=rad(2*math.degrees(math.atan(len(N)*.57/11))); S.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
for d in p.devices: d.use=d.type=='METAL'
S.cycles.device='GPU'; S.cycles.samples=32; S.render.resolution_x,S.render.resolution_y=1900,480; S.view_settings.view_transform='AgX'; S.render.filepath=A('out/lineup.png'); bpy.ops.render.render(write_still=True)
