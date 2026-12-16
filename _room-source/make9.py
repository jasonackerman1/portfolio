# Turns loft8.py into loft9.py (round 9). Run from _work: python ../make9.py
s=open('../loft8.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
r("# Round 8. Made by make8.py. Run from _work:  python ../loft8.py tod=night w=2400 s=40 o=r8","# Round 9. Made by make9.py. Run from _work:  python ../loft9.py tod=night w=2400 s=40 o=r9\n# wall=66 picks the graffiti on the back wall (art/wall_<n>.png, from graffiti9.py)")
r("'art/wall8.png'","f\"art/wall_{arg.get('wall','66')}.png\"")
# desk: no figures, no sticky notes, no single speaker; an open sketchbook instead
r("speaker(-1.40,3.10,DZ,20,.27); ","")
cut("standee('pop4',.60,2.76","\n","fit('sketchbk',at(-.84,2.80,DZ,14),.34,0)")
# Batman and Spider-Man move to the retro cabinet, the Batmobile to the coffee table
r("fit('megadrive',at(cx+.50,cy-.04,.50,0),.30,0);","fit('megadrive',at(cx+.62,cy-.04,.50,0),.30,0); standee('pop4',cx+.40,cy-.10,.50,h=.125); standee('funko_93399a_DC_TtYS2_BatmanIn',cx+.27,cy-.06,.50,h=.145);")
r("fit('batmobile',J@Matrix.Translation((.1,-.17,top))@Matrix.Rotation(rad(-8),4,'Z'),.46,0); ","")
r("put('potted_plant_01',at(-3.46,1.83","fit('batmobile',at(CTX+.20,CTY-.20,tz,28),.30,0); put('potted_plant_01',at(-3.46,1.83")
# the store
cut("# ======================= SOUTH-EAST","# ======================= SOUTH-WEST","""# ======================= SOUTH-EAST: Mindless Tees =======================
exec(open('../store9.py').read())
""")
open('../loft9.py','w').write(s); print('loft9.py written')
