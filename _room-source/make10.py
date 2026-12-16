# Turns loft9.py into loft10.py (round 10). Run from _work: python ../make10.py
s=open('../loft9.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("# Round 9. Made by make9.py. Run from _work:  python ../loft9.py tod=night w=2400 s=40 o=r9","# Round 10. Made by make10.py. Run from _work:  python ../loft10.py tod=night w=2400 s=40 o=r10")
r("arg.get('wall','66')","arg.get('wall','jay')")   # Jason's QUEENS piece
i=s.index("Q=frame('S',3.13,2.50,.20)"); j=s.index("\n",i); s=s[:i]+s[j+1:]   # no subway sign: it covered the DeadMaus logo
open('../loft10.py','w').write(s); print('loft10.py written')
