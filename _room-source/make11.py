# Turns loft10.py into loft11.py (round 11). Run from _work: python ../make11.py
s=open('../loft10.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("# Round 10. Made by make10.py. Run from _work:  python ../loft10.py tod=night w=2400 s=40 o=r10","# Round 11. Made by make11.py. Run from _work:  python ../loft11.py tod=night w=2400 s=40 o=r11")
# pegboard: real 3D controllers instead of photo cut-outs
r("pin('glove',-.54,.37,.54,-4); pin3('zapper',.06,.40,.40); pin('gameboy',.43,.33,.165); pin('gba',.73,.39,.27,3)","""def pin9(n,u,z,size,ax=0,only=None,tilt=0,spin=0,d=.016,roll=0,pw=None,tint=None):
    O=fit(n,M@Matrix.Translation((u,-d,z))@Matrix.Rotation(rad(roll),4,'Y'),size,ax,only,spin,tilt,'back'); tint and recolor(O,*tint); pegs(u,z-(pw or size)*.10,(pw or size),.06)
def solid(n,u,z,w,deep,col,roll=0):
    \"\"\"a photo cut-out given a real body, so it stands off the board and throws a shadow\"\"\"
    X=M@Matrix.Translation((u,-.016-deep/2,z))@Matrix.Rotation(rad(roll),4,'Y'); shape(contours(CUT+n+'.png',w,eps=1.2),deep/2,.004,flat('body_'+n,col,.42),X); i=image(CUT+n+'.png'); quad(X@Matrix.Translation((0,-deep/2-.0052,0)),w*.985,w*.985*i.size[1]/i.size[0],picture(CUT+n+'.png',.35,.25,True,.02)); pegs(u,z-.02,w,.05)
pin9('glove',-.54,.37,.50,0,None,90,0,roll=-6); pin3('zapper',.06,.40,.40); pin9('handheld',.43,.33,.235,2,pw=.15); solid('gba',.73,.39,.26,.024,(.10,.075,.30),3)""")
N64="lambda p:p in lib('n64b')[:2]+lib('n64b')[4:10]+lib('n64b')[10:11]+lib('n64b')[12:13]"
r("pin('nes',-.70,.03,.30)","pin9('nespad',-.70,.03,.29)"); r("pin('n64',.04,.00,.27)",f"pin9('n64b',.04,.00,.27,0,{N64},90,31.5,tint=(.5,.06,2.6))")
# the arcade screen is live on the website, so leave it dark here. Corners go in js/content.js.
r("fit('pacman',at(-3.46,2.43,0,74),1.72,2);","""PM_=fit('pacman',at(-3.46,2.43,0,74),1.72,2); bpy.context.view_layer.update(); GV=[o for o in PM_ if 'scheibe' in o.name][0]; GV=[GV.matrix_world@v.co for v in GV.data.vertices]
TR,TL,BL,BR=GV; nn=(BR-TR).cross(TL-TR).normalized(); nn=nn if nn.dot(Vector((0,0,1.65))-TR)>0 else -nn; IX,IY=float(arg.get('ix',.06)),float(arg.get('iy',.045)); P9=lambda a,b: TL.lerp(TR,a).lerp(BL.lerp(BR,a),b)+nn*.004
obj('crt9',[P9(0,0),P9(1,0),P9(1,1),P9(0,1)],[(3,2,1,0)],flat('crt9',(.004,.004,.005),.18)); print('ARCADE',[[round(q.x,4),round(q.z,4),round(-q.y,4)] for q in (P9(IX,IY)+nn*.002,P9(1-IX,IY)+nn*.002,P9(1-IX,1-IY)+nn*.002,P9(IX,1-IY)+nn*.002)])
if 'test' in arg: obj('crtt',[P9(IX,IY)+nn*.003,P9(1-IX,IY)+nn*.003,P9(1-IX,1-IY)+nn*.003,P9(IX,1-IY)+nn*.003],[(3,2,1,0)],emit('tst',(.3,1,.1),1))
""".replace("\n","\n").rstrip()+"\n")
r("\n area((-3.0,2.35,1.2)","\narea((-3.0,2.35,1.2)")
open('../loft11.py','w').write(s); print('loft11.py written')
