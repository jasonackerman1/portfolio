# Turns loft11.py into loft12.py (round 12). Run from _work: python ../make12.py
# Extra switches: border=u0,v0,u1,v1 renders only that part of the picture (v from the top); back=1 turns the camera around;
# mask=sky or mask=wall paints that one thing white and the rest black, so the website can draw behind the furniture.
s=open('../loft11.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("# Round 11. Made by make11.py. Run from _work:  python ../loft11.py tod=night w=2400 s=40 o=r11","# Round 12. Made by make12.py. Run from _work:  python ../loft12.py tod=night w=2400 s=40 o=r12")
r("5 if NEON else .25","5 if NEON else .03")
# spray cans on the floor by the graffiti, one tipped over
r("# names wall, with show posters","""SC=[(-.98,-2.86,(.36,.80,.05),0),(-.86,-2.78,(.90,.10,.38),0),(-1.07,-2.72,(.05,.45,.95),0)]
def can(M,col):
    c=flat('can',col,.28,.1); al=flat('al',(.55,.56,.58),.25,1); P=lambda z: M@Vector((0,0,z)); cyl(P(0),P(.010),.0345,al,48); cyl(P(.010),P(.168),.034,c,48); cyl(P(.168),P(.182),.034,al,48,.021); cyl(P(.182),P(.188),.013,al,32); cyl(P(.186),P(.206),.0085,c,24)
    w_=flat('lab',(.82,.81,.78),.5); cyl(P(.055),P(.115),.0343,w_,48)
for x,y,col,_ in SC: can(at(x,y,0,0)@Matrix.Scale(1.35,4),col)
can(at(-.74,-2.60,.046,52)@Matrix.Rotation(rad(90),4,'Y')@Matrix.Scale(1.35,4),(.95,.42,.04))
# names wall, with show posters""")
i=s.index("exec(tail)"); s=s[:i]+"""if 'border' in arg:
    u0,v0,u1,v1=map(float,arg['border'].split(',')); tail=tail.replace("else: bpy.ops.render.render(write_still=True)",f"else:\\n    S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y={u0},{u1},{1-v1},{1-v0}; bpy.ops.render.render(write_still=True)")
if 'back' in arg: tail=tail.replace("cam.rotation_euler=(rad(90),0,0)","cam.rotation_euler=(rad(90),0,rad(180))")
if 'mask' in arg:
    for m in bpy.data.materials:
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED': n.inputs['Emission Strength'].default_value=0
                if n.type=='EMISSION': n.inputs['Strength'].default_value=0
    for l in bpy.data.lights: l.energy=0
    w.node_tree.nodes['Background'].inputs[1].default_value=0; T_=sk if arg['mask']=='sky' else [o for o in bpy.data.objects if o.name.startswith('wallS')][0]; T_.data=T_.data.copy(); T_.data.materials.clear(); T_.data.materials.append(emit('msk',(1,1,1),1)); T_.visible_diffuse=T_.visible_glossy=T_.visible_transmission=False
    tail=tail.replace("S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(arg.get('e',T['ex']))","S.view_settings.view_transform='Standard'")
"""+s[i:]
open('../loft12.py','w').write(s); print('loft12.py written')
