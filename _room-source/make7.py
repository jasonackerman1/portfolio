# Turns loft6.py into loft7.py (round 7). Run from _work: python ../make7.py
s=open('../loft6.py').read()
def r(a,b):
    global s
    assert a in s,a[:90]; s=s.replace(a,b)
r("# Round 6. Made by make6.py. Run from _work:  python ../loft6.py tod=night w=2400 s=40 o=r6","# Round 7. Made by make7.py. Run from _work:  python ../loft7.py tod=night w=2400 s=40 o=r7\n# dj=0 turns off the lights on the record shelf")
r("'art/queens3.png'","'art/queens4.png'")
r("TVL=arg.get('tvl','1')!='0';","TVL=arg.get('tvl','1')!='0'; DJ=arg.get('dj','1')!='0';")
r("led(B,KW-.06,y=-.20,z=.452,col=WARM,s=5,power=3); led(B,KW-.06,y=-.20,z=.856,col=WARM,s=5,power=3)","led(B,KW-.06,y=-.20,z=.452,col=WARM,s=5 if DJ else .05,power=3.5 if DJ else .001); led(B,KW-.06,y=-.20,z=.856,col=WARM,s=5 if DJ else .05,power=3.5 if DJ else .001); led(B,KW-.06,y=-.16,z=.045,col=GREEN,s=6 if DJ else .05,power=7 if DJ else .001); led(B,KW-.10,y=.20,z=.905,col=GREEN,s=5 if DJ else .05,power=9 if DJ else .001,to=(0,.25,1))")
r(",1.4,.8,15,(.86,.92,1))",",1.4,.8,42,(.86,.92,1))")
# Knicks and Mets on the black wall over the arcade
r("Q=frame('S',2.62,2.66,.20);","pinned(frame('W',0,0,.004),'ban_mets',2.27,2.50,.58,.010,0,.05); pinned(frame('W',0,0,.004),'pen_knicks',3.00,2.74,.74,.006,5,.05); pinned(frame('W',0,0,.004),'pen_met',2.98,2.34,.74,.006,-4,.05); track((-2.2,1.55,TZ),(X0,2.55,2.45),24,(1,.92,.80),46)\nQ=frame('S',2.62,2.66,.20);")
open('../loft7.py','w').write(s); print('loft7.py written')
