# Draws the pages of the design book in pencil from Jason's finished work. Run from _work/sk: ../env/bin/python ../../sketchbook.py [page ...]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pencil import *
OUT='../../../img/sketchbook/'; os.makedirs(OUT,exist_ok=True); P={}
def page(f): P[f.__name__]=f; return f
SH='../../../img/sketch/'
def keep(g,boxes,soft=14): # white everywhere but these parts of the picture
    m=np.zeros(g.shape,np.float32)
    for x,y,w,h in boxes: m[max(y,0):y+h,max(x,0):x+w]=1
    m=cv2.GaussianBlur(m,(0,0),soft); return (255-(255-g.astype(np.float32))*m).astype(np.uint8)
def blank(g,boxes):
    g=g.copy()
    for x,y,w,h in boxes: g[y:y+h,x:x+w]=255
    return g
def art(n): # shirt design as a mask
    i=cv2.imread(SH+n+'.webp',-1); a=i[...,3:].astype(np.float32)/255; g=255-(i[...,:3].mean(2,keepdims=True)*a+255*(1-a))[...,0]; return cv2.copyMakeBorder(g.astype(np.uint8),8,8,8,8,cv2.BORDER_CONSTANT,value=0)
class Screen: # an AMG screen: 1024 x 576, drawn anywhere at any size
    def __init__(s,p,x,y,w): s.p,s.x,s.y,s.k,s.w=p,x,y,w/1024,w
    def pt(s,a,b): return (s.x+a*s.k,s.y+b*s.k)
    def frame(s): s.p.rect(s.x,s.y,s.w,566*s.k,a=.85,th=2.6,amp=1.6)
    def nav(s,top,low,on=()):
        p=s.p; k=s.k; L=lambda a,b,**q: p.line(s.pt(*a),s.pt(*b),a=.7,th=1.8,over=5,**q)
        L((0,502),(1024,502)); L((92,533),(1024,533)); L((110,470),(84,563))
        t=np.zeros((int(64*k),int(s.w)),np.float32)+.34; p.shade(t,s.pt(0,502),52,.5)
        for i,x in enumerate((290,480,669,858)): L((x,502),(x-9,533))
        for i,n in enumerate(top): s.say(n,192+190*i,505,26)
        for n,x in low: s.say(n,x,536,26)
        for x,y,w,r in on: q=cv2.fillPoly(np.zeros((int(31*k),int(w*k)),np.float32),[np.int32([(9*k,0),(w*k,0),((w-9)*k,31*k),(0,31*k)])],.85); p.shade(q,s.pt(x-9,y),40,.6,ink='red')
    def say(s,t,x,y,size=26,anchor='m',**q): s.p.write(t,s.pt(x,0)[0],s.pt(0,y)[1]-6*s.k,max(15,int(size*s.k)),anchor=anchor,**({'a':.9}|q))
    def pic(s,g,**q): s.p.photo(g[:566],s.x,s.y,s.w,566*s.k,**q)
    def amg(s,x=52,y=46,w=124):
        m=mask('src/AMGthumb2.jpg',box=(0,140,320,52),t=120); s.p.mark(m,*s.pt(x,y),w*s.k,fill=1,edge=False,smooth=.8); s.p.mark(m,*s.pt(x,y),w*s.k,fill=1,edge=False,smooth=.8)
    def star(s,x=830,y=50,r=20):
        a,b=s.pt(x,y); R=r*s.k; s.p.ring(a,b,R,a=.8,th=1.6,amp=.5); [s.p.line((a,b),(a+R*np.sin(t),b-R*np.cos(t)),over=1,a=.8,th=2,amp=.3) for t in (0,2.094,4.189)]
def swatches(s,x0,y,n,w=44,h=24,step=56,on=0):
    for i in range(n):
        x=x0+i*step; q=[s.pt(x+7,y),s.pt(x+w,y),s.pt(x+w-7,y+h),s.pt(x,y+h)]; s.p.poly(q,a=.75,th=1.6,over=3,amp=.5)
        m=np.zeros((int(h*s.k),int(w*s.k)),np.float32); cv2.fillPoly(m,[np.int32([(7*s.k,0),(w*s.k,0),((w-7)*s.k,h*s.k),(0,h*s.k)])],float([.1,.2,.9,.8,.55,.7,.85,.4,.25,.5,.35,.6][i%12])); s.p.shade(m,q[0] if 0 else s.pt(x,y),52,.75)
        if i==on: s.p.poly([s.pt(x+4,y-5),s.pt(x+w+6,y-5),s.pt(x+w-4,y+h+5),s.pt(x-6,y+h+5)],a=.9,th=2,over=4,amp=.6,ink='red')

@page
def jayack(p):
    m=cv2.imread('../../../img/logo.png',-1)[...,3]; ic=m[:,:]; xs=np.where(m.max(0)>127)[0]; gap=xs[np.argmax(np.diff(xs)>25)]; A=m[:,:gap+8]; B=m[:,gap+12:]
    def trim(q): y,x=np.where(q>127); return cv2.copyMakeBorder(q[y.min():y.max()+1,x.min():x.max()+1],8,8,8,8,cv2.BORDER_CONSTANT,value=0)
    A,B=trim(A),trim(B); w=470; h=A.shape[0]*w/A.shape[1]; x,y=365,150; c=x+w/2
    for q in ((c,60,c,y+h+90),(240,y+6,960,y+6),(240,y+h-6,960,y+h-6),(240,y+h*.80,960,y+h*.80)): p.guide(q[:2],q[2:])
    p.guide((c,y-10),(x-40,y+h*.86)); p.guide((c,y-10),(x+w+40,y+h*.86)); p.ring(c,y+h*.52,w*.63,a=.2,th=1,passes=1); p.ring(c,y+h*.52,w*.60,a=.15,th=1,passes=1)
    p.mark(A,x,y,w,fill=.78,th=2.8,amp=1.8,passes=3)
    yy=y+h+120; 
    for i,(f,ps,ang) in enumerate(((0,3,52),(.5,2,10),(.95,1,70))): xx=150+i*340; p.mark(A,xx,yy,190,fill=f,th=1.9,amp=2.2 if i==0 else 1.2,passes=ps,angle=ang)
    p.ring(150+2*340+95,yy+120,165,150,a=.75,th=2.4,amp=2.5,ink='red'); p.mark(B,170,1290,860,fill=.6,th=2.4,amp=1.4); [p.guide((110,q),(1090,q)) for q in (1298,1290+B.shape[0]*860/B.shape[1]-8)]
@page
def mindless(p):
    m=art('MT'); w=560; h=m.shape[0]*w/m.shape[1]; p.guide((600,60),(600,1180)); p.guide((200,140),(1000,140)); p.guide((200,140+h),(1000,140+h)); p.mark(m,320,140,w,fill=.88,th=2.8,amp=2,passes=3,angle=64)
    for i in range(3): p.mark(m,150+i*330,1230,170,fill=(0,.45,.95)[i],th=1.8,amp=1.8,passes=2,angle=(52,20,64)[i])
@page
def amghome(p):
    p.write('AMG Visualizer',80,50,82); p.write('home screen',590,78,46,a=.6)
    g=gray('fr/home.png'); g=keep(g,[(225,185,580,185),(0,205,225,135),(820,205,204,125)],10); g=np.clip((g.astype(float)-60)*1.28,0,255).astype(np.uint8); s=Screen(p,70,170,1060); s.pic(g,dark=.85); s.frame(); s.amg(); s.star(); s.say('Mercedes-Benz',856,40,24,'l'); s.say('E63 AMG',512,425,34)
    p.arrow(s.pt(135,440),s.pt(42,440),0,th=3); p.arrow(s.pt(890,440),s.pt(984,440),0,th=3); s.nav(['sedans','coupes','roadsters','suvs / wagons'],[('all vehicles',465)])
    s2=Screen(p,70,900,700); g=gray('fr/pick.png'); g=np.clip((g.astype(float)-20)*1.15,0,255).astype(np.uint8); g[:120]=255; g[498:]=255; g=keep(g,[(60,125,900,375)],6); s2.pic(g,dark=.75,fine=.8); s2.frame(); s2.amg(); s2.star(); s2.nav(['','','',''],[('all vehicles',465)],on=[(95,533,740,0)]); p.arrow(s.pt(465,572),(500,890),.12,ink='red',th=2.6)
    p.write('tap = every car,',810,960,50,a=.65); p.write('sorted by body',810,1015,50,a=.65)
@page
def amgpaint(p):
    p.write('pick a paint, pick a wheel',80,50,72); g=gray('fr/paint.png'); g=keep(g,[(180,155,700,225)],9); s=Screen(p,70,160,1060); s.pic(g,dark=.9); s.frame(); s.say('E63 AMG',40,22,40,'l'); swatches(s,200,446,12)
    w=gray('fr/paint.png')[25:95,820:980]; a,b=s.pt(820,25); p.photo(blank(w,[(0,66,160,4)]),a,b,160*s.k,70*s.k,dark=.9,fine=.8); p.ring(*s.pt(941,60),38*s.k,a=.8,th=2.2,ink='red'); s.nav(['exterior','interior','options','specs'],[('explore',280),('media gallery',655)],on=[(96,502,196,0),(92,533,380,0)])
    g=gray('fr/paint.png'); c=g[268:382,262:364]; r=g[268:392,374:480]; x0,y0,w0=70,860,1060; m=np.zeros(g.shape,np.uint8); m[292:332,552:590]=255; g=cv2.inpaint(g,m,5,cv2.INPAINT_TELEA); r=g[180:395,470:815]; p.photo(keep(r,[(8,8,329,199)],8),70,850,1060,660,dark=.95,fine=2.2)
@page
def amginterior(p):
    p.write('interior',80,50,82); p.write('leather + trim',360,78,46,a=.6); g=gray('fr/int.png'); t=g.copy(); m=np.zeros(g.shape,np.uint8); cv2.fillPoly(m,[np.int32([(505,0),(1024,0),(1024,502),(335,502)])],1); t[m==0]=255; s=Screen(p,70,170,1060); s.pic(t,dark=.82,gamma=.9); s.frame(); s.say('E63 AMG',40,22,40,'l')
    for a,b in (((268,0),(105,502)),((455,0),(290,502)),((500,0),(335,502))): p.line(s.pt(*a),s.pt(*b),a=.75,th=2)
    for i,(x,y) in enumerate(((349,117),(332,173),(312,227),(287,299),(271,358),(249,415))): swatches(s,x,y,1,50,26,0,0 if i in(2,3) else 9)
    s.say('black leather',298,228,27,'r'); s.say('burl walnut',274,300,27,'r'); s.nav(['exterior','interior','options','specs'],[('explore',280),('media gallery',655)],on=[(290,502,190,0),(92,533,380,0)])
    w=g[25:305,640:880]; p.photo(keep(w,[(6,10,228,262)],8),120,850,620,690,dark=.9,fine=1.9)
    for i,n in enumerate(('leather','wood','carbon fiber')):
        y=930+i*190; q=[(845,y),(1080,y),(1040,y+105),(805,y+105)]; p.poly(q,a=.8,th=2.2); m=np.zeros((105,275),np.float32); cv2.fillPoly(m,[np.int32([(40,0),(275,0),(235,105),(0,105)])],(.75,.5,.85)[i]); p.shade(m,(805,y),(20,4,45)[i],.75); p.shade(m*.7,(805,y),(100,8,135)[i],.6); p.write(n,815,y+110,40,a=.7)
@page
def amggallery(p):
    p.write('media gallery',80,50,82); g=gray('fr/gal.png'); t=g.copy(); t[500:]=255; m=np.zeros(g.shape,np.uint8); cv2.fillPoly(m,[np.int32([(258,0),(1024,0),(1024,502),(104,502)])],1); t[m==0]=255; s=Screen(p,70,170,1060); s.pic(t,dark=.8); s.frame(); p.line(s.pt(258,0),s.pt(104,502),a=.8,th=2.4); s.say('E63 AMG',40,22,40,'l'); s.nav(['','','','photos'],[('explore',280),('media gallery',655)],on=[(669,502,190,0),(470,533,380,0)])
    p.write('how the screens connect',80,815,56,a=.7); N=[('home',600,885),('all cars',180,1095),('exterior',600,1095),('interior',1020,1095),('options',180,1290),('specs',600,1290),('gallery',1020,1290)]
    src=dict(home='home',exterior='paint',interior='int',gallery='gal'); src['all cars']='pick'
    for n,x,y in N:
        w,h=230,128; p.rect(x-115,y,w,h,a=.8,th=2.2)
        if n in src: p.photo(gray(f'fr/{src[n]}.png')[:566],x-115,y,w,h,dark=.8,fine=.6)
        else: [p.line((x-85,y+26+i*19),(x-85+(150,110,165,90,130)[i],y+26+i*19),a=.5,th=1.6) for i in range(5)]
        p.write(n,x,y+130,36,anchor='m',a=.75)
    for a,b,c in (((480,980),(230,1070),.12),((690,1035),(690,1090),0),((720,980),(960,1070),-.12),((560,1245),(240,1282),.05),((700,1245),(960,1282),-.05)):
        if a!=b: p.arrow(a,b,c,ink='red',th=2.2)
@page
def vickys(p):
    r=cv2.imread('src/vcbThumb.jpg')[...,2].astype(np.float32)[55:]; r=np.clip((r-30)/(195-30),0,1); C,_=cv2.findContours((r<.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); full=cv2.drawContours(np.zeros(r.shape,np.uint8),C,-1,255,-1)
    cap=cv2.erode(full,np.ones((15,15),np.uint8)); cap[238:]=0; s=(r*(cap>0)*255).astype(np.uint8); s[:40]=0; Y,X=np.where(s>90); sb=(X.min()-6,Y.min()-6,X.max()+7,Y.max()+7); lift=cv2.dilate(cv2.threshold(cv2.resize(s,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),85,255,cv2.THRESH_BINARY)[1],np.ones((5,5),np.uint8))
    m=cv2.resize(np.where(cap>0,255,(1-r)*255).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); m=np.where(lift>127,0,m).astype(np.uint8); m=cv2.copyMakeBorder(m,18,0,18,18,cv2.BORDER_CONSTANT,value=0); w=860; x,y=170,130; k=w/m.shape[1]*3
    p.guide((x+w/2+2,60),(x+w/2+2,1080)); p.guide((90,y+215*k),(1110,y+215*k))
    for cx,cy,q in ((322,80,75),(66,210,72),(582,210,72)): p.ring(x+cx*k,y+cy*k,q*k,a=.28,th=1.2,passes=2)
    p.guide((x+95*k,y+300*k),(x+322*k,y+545*k),70); p.guide((x+552*k,y+300*k),(x+326*k,y+545*k),70); p.mark(m,x,y,w,fill=.8,th=2.4,amp=1,passes=2,angle=58,smooth=1)
    t=cv2.threshold(cv2.resize(s[sb[1]:sb[3],sb[0]:sb[2]],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),85,255,cv2.THRESH_BINARY)[1]; p.mark(t,100,1165,600,fill=1,th=1.8,amp=.9,passes=2,smooth=1); p.mark(t,790,1370,300,fill=0,th=1.3,amp=1.2,passes=2,smooth=1); p.line((110,1455),(690,1435),a=.5,th=2.4,amp=3); p.mark(m,850,1130,170,fill=.6,th=1.6,amp=1.4,smooth=1.2)
@page
def vickyskit(p):
    g=gray('src/0000__0001_vcb1.jpg.jpg'); c=g[45:505,245:725]; c=np.clip((c.astype(float)-8)*1.22,0,255).astype(np.uint8); p.write("Vicky's: everything it goes on",80,50,66); p.photo(c,80,170,1040,996,dark=.82,fine=1.5)
    L=[('letterhead',180,1210),('tablet',560,1210),('cards',860,1210),('cd + pen',180,1300),('envelopes',560,1300),('phone',860,1300)]
    for n,x,y in L: p.write(n,x+50,y,52,a=.7); p.rect(x,y+18,28,28,a=.7,th=1.8,over=3); p.stroke([[(x+3,y+30),(x+13,y+42),(x+36,y+6)]],a=.85,th=2.8,ink='red')
@page
def silversky(p):
    m=mask('src/ssThumb.jpg',t=215,box=(0,0,640,505)); n,l,st,_=cv2.connectedComponentsWithStats((m>127).astype(np.uint8)); m=np.where(np.isin(l,[q for q in range(1,n) if st[q][4]>1500]),m,0).astype(np.uint8); w=830; k=w/m.shape[1]; x,y=185,130
    for cx,cy,r in ((240,140,138),(150,268,150),(380,175,122),(440,350,100),(310,390,116)): p.ring(x+cx*k*.97,y+cy*k*.95,r*k,a=.25,th=1.2,passes=2)
    p.guide((600,60),(600,1000)); p.guide((x-60,y+300*k),(x+w+60,y+110*k),30); p.guide((x-60,y+395*k),(x+w+60,y+205*k),30); p.mark(m,x,y,w,fill=.72,th=2.6,amp=1.6,passes=2)
    t=mask('src/ssThumb.jpg',t=200,box=(0,525,640,90)); p.mark(t,160,1060,880,fill=.8,th=2,amp=1,passes=2); p.guide((110,1066),(1090,1066)); h=t.shape[0]*880/t.shape[1]; p.guide((110,1054+h),(1090,1054+h))
    for i in range(3): p.mark(m,150+i*330,1290,220,fill=(0,.95,.4)[i],th=1.8,amp=2,passes=(3,1,2)[i],angle=(52,52,110)[i])
@page
def phancy(p):
    m=mask('src/psThumb.jpg',t=212,box=(0,0,640,445)); w=700; x,y=250,110; h=m.shape[0]*w/m.shape[1]; [p.guide(a,b) for a,b in (((600,40),(600,y+h+50)),((190,y+h/2),(1010,y+h/2)),((x,y),(x+w,y+h)),((x+w,y),(x,y+h)))]
    p.mark(m,x,y,w,fill=.85,th=2.5,amp=1.6,passes=2); t=mask('src/psThumb.jpg',t=212,box=(0,455,640,165)); p.mark(t,310,y+h+70,580,fill=.85,th=1.8,amp=.8,passes=2)
    n,l,st,_=cv2.connectedComponentsWithStats((m>127).astype(np.uint8)); ids=sorted(range(1,n),key=lambda q:-st[q][2]*st[q][3]); inner=np.where(np.isin(l,ids[1:4]),m,0).astype(np.uint8)
    for i in range(3): p.mark(inner,170+i*320,1300,210,fill=(0,.5,0)[i],th=(1.6,1.8,3)[i],amp=(2.4,1.4,1.6)[i],passes=(3,2,1)[i])
@page
def ackademic(p):
    i=cv2.imread('src/adThumb.jpg'); g=i[...,1]; m=np.where(g<75,255,0).astype(np.uint8); a=m[30:520]; y0,x0=np.where(a>0); a=cv2.copyMakeBorder(a[y0.min():y0.max()+1,x0.min():x0.max()+1],6,6,6,6,cv2.BORDER_CONSTANT,value=0); w=780; x,y=210,90; k=w/a.shape[1]; h=a.shape[0]*k
    p.guide((x+w/2,50),(x+w/2,y+h+50)); p.ring(x+w*.30,y+h*.60,w*.31,h*.34,a=.25,th=1.2); p.ring(x+w*.70,y+h*.60,w*.31,h*.34,a=.25,th=1.2); p.guide((150,y+h*.27),(1050,y+h*.27)); p.mark(a,x,y,w,fill=.8,th=2.5,amp=1.6,passes=2,angle=60,smooth=1.1)
    t=m[525:620]; y0,x0=np.where(t>0); t=cv2.copyMakeBorder(t[y0.min():y0.max()+1,x0.min():x0.max()+1],6,6,6,6,cv2.BORDER_CONSTANT,value=0); p.mark(t,230,y+h+60,740,fill=.9,th=1.7,amp=.8,passes=2)
    s=a.copy(); 
    for j in range(3): p.mark(cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)) if j==0 else s,160+j*320,1310,180,fill=(0,.35,.95)[j],th=1.8,amp=(2.4,1.6,1)[j],passes=(3,2,1)[j],smooth=1.4)
@page
def ackkit(p):
    g=gray('../../../img/work/ack1.webp'); c=g[25:540,120:860]; c=np.clip((c.astype(float)-5)*1.28,0,255).astype(np.uint8); p.write('(ACK)ademic: the kit',80,50,72); p.photo(c,70,190,1060,738,dark=.9,fine=1.4)
    i=cv2.imread('src/adThumb.jpg')[...,1]; a=np.where(i<75,255,0).astype(np.uint8)[30:520]; y0,x0=np.where(a>0); a=a[y0.min():y0.max()+1,x0.min():x0.max()+1]; a=cv2.copyMakeBorder(a,6,6,6,6,cv2.BORDER_CONSTANT,value=0)
    for j,(n,x) in enumerate((('sticker',250),('card',600),('cover',950))):
        if j==0: p.ring(x,1160,135,a=.8,th=2.6); p.ring(x,1160,122,a=.4,th=1.4)
        if j==1: p.rect(x-150,1070,300,180,a=.8,th=2.4); [p.line((x+5,1120+q*32),(x+(120,90,105)[q],1120+q*32),a=.45,th=1.8) for q in range(3)]
        if j==2: p.rect(x-105,1020,210,290,a=.8,th=2.4); [p.ring(x-105,1045+q*30,9,6,a=.7,th=1.8,passes=1) for q in range(9)]
        w=(130,100,120)[j]; p.mark(a,(x-65,x-130,x-60)[j],(1080,1100,1090)[j],w,fill=.9,th=1.5,amp=.9,smooth=1.2); p.write(n,x,1335,48,anchor='m',a=.7)
def story(p,title,F,notes,dark=.8):
    p.write(title,80,44,72); w,h=500,281
    for i,f in enumerate(F):
        x=80+i%2*540; y=160+i//2*470; g=gray(f'fr/{f}.png'); H0=int(g.shape[0]*.965); g=g[:H0]; g=cv2.createCLAHE(1.6,(4,4)).apply(g); p.photo(g,x,y,w,h,dark=dark,fine=1,gamma=1.15); p.rect(x,y,w,h,a=.9,th=2.6,amp=1.6); p.ring(x+24,y+h+36,20,a=.7,th=2); p.write(str(i+1),x+24,y+h+6,40,anchor='m',a=.85); p.write(notes[i],x+58,y+h+8,40,a=.72)
        for j in range(2): p.line((x+58,y+h+82+j*34),(x+w-(20,150)[j],y+h+82+j*34),a=.28,th=1.3,amp=1.6,passes=1)
@page
def storyreel(p): story(p,'animation reel',['r5','r7','r20','r22.5','r24.5','r33'],['car comes apart','panels snap back in','lane assist, from above','title card','laptop rises up','cross the start line'])
@page
def storymaybach(p): story(p,'Maybach S600',['m4','m14','m24','m36','m42','m53'],['drive by, title in','two cars, split screen','AMG side','Maybach side','logo moment','champagne'])
def curve(A):
    A=np.asarray(A,float)
    if len(A)<3: return A
    t=np.linspace(0,1,30)[:,None]; c=2*A[len(A)//2]-(A[0]+A[-1])/2; return (1-t)**2*A[0]+2*t*(1-t)*c+t*t*A[-1]
def tee(p,x,y,k,**q):
    R=[(0,52),(40,46),(78,14),(120,28),(190,62),(262,176),(192,222),(160,178),(158,300),(164,470),(80,482),(0,484)]; from_=np.array(R,float)
    R=np.r_[from_,from_[::-1][1:]*[-1,1]]; L=[R[:7],R[6:8],R[7:12],R[11:17],R[15:17],R[16:]]
    r=lambda A: np.asarray(A,float)*k+[x,y]
    half=lambda sg: [np.array([(0,52),(34,46),(60,30),(78,14)])*[sg,1],np.array([(78,14),(130,30),(190,60)])*[sg,1],np.array([(190,60),(232,115),(262,178)])*[sg,1],np.array([(262,178),(228,206),(192,220)])*[sg,1],np.array([(192,220),(176,200),(158,172)])*[sg,1],np.array([(160,172),(156,300),(164,472)])*[sg,1],np.array([(164,472),(84,484),(0,486)])*[sg,1],np.array([(0,64),(40,58),(70,38),(90,19)])*[sg,1],np.array([(188,62),(168,110),(160,176)])*[sg,1]]
    for sg in (1,-1): p.stroke([r(A) for A in half(sg)],**({'a':.75,'th':2.2,'amp':1.6,'passes':2}|q)) if False else [p.stroke([r(curve(A))],**({'a':.75,'th':2.2,'amp':1.6,'passes':2}|q)) for A in half(sg)]
    for a,b in (((150,330),(96,352)),((-156,380),(-90,420)),((150,200),(112,250)),((-152,210),(-118,262))): p.line(r([a])[0],r([b])[0],a=.35,th=1.6,passes=1)
def shirt(n,layout,w,ang=52,tw=150,fill=.85):
    def f(p):
        m=art(n); h=m.shape[0]*w/m.shape[1]
        if layout==0: p.guide((600,50),(600,120+h)); p.mark(m,600-w/2,90,w,fill=fill,th=2.2,amp=1.5,passes=2,angle=ang,smooth=1.3); k=1.0; ty=min(1060,max(930,h+150)); tee(p,330,ty,k); p.mark(m,330-tw/2,ty+105,tw,fill=.9,th=1.2,amp=.6,passes=1); p.mark(m,700,ty+60,300,fill=0,th=1.7,amp=2.6,passes=3); p.arrow((690,ty+230),(520,ty+250),-.1,ink='red',th=2.4)
        else: k=2.0; tee(p,600,50,k,th=2.8,amp=2.4); t2=w; p.mark(m,600-w/2,250,w,fill=fill,th=2,amp=1.2,passes=2,angle=ang,smooth=1.3); p.guide((600,60),(600,1060)); [p.mark(m,120+i*350,1130,270 if h/w<1.2 else 220,fill=(0,.5,.95)[i],th=1.6,amp=(2.4,1.6,1)[i],passes=(3,2,1)[i],angle=(52,15,ang)[i]) for i in range(3)]
    return f
for n,q in dict(deadmaus=(1,400),splatmaus=(0,760,60),deadmeat=(1,440),selfmade=(0,920,40,180),think=(1,330),haterhater=(0,520,58,130),meetthevillians=(0,860,52,180),mindblown=(1,360,64)).items(): P[n]=shirt(n,*q)
ORDER='jayack mindless amghome amgpaint amginterior amggallery storyreel storymaybach vickys vickyskit silversky phancy ackademic ackkit deadmaus splatmaus selfmade think haterhater meetthevillians deadmeat mindblown'.split(); assert set(ORDER)==set(P)
if __name__=='__main__':
    for i,(n,f) in enumerate(P.items()):
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        p=Page(100+i); f(p); p.save(OUT+n+'.webp',q=58); print(n,os.path.getsize(OUT+n+'.webp')//1024,'KB',flush=True)
