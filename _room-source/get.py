import objaverse,json,re,os,shutil
objaverse._VERSIONED_PATH=objaverse.BASE_PATH=os.path.abspath('obj/base')
a=objaverse.load_annotations()
OK=('by','cc0')
def top(rx,n=0,ok=OK,ex=None):
    L=sorted(((v['likeCount'],v['viewCount'],u) for u,v in a.items() if v['license'] in ok and re.search(rx,v['name'],re.I) and not (ex and re.search(ex,v['name'],re.I))),reverse=True)
    return L[n][2] if len(L)>n else None
# chosen earlier by eye; matched here by exact title
W=dict(aj_chi='^Air Jordan 1 1985$',aj_bw='^Air Jordan 1$',aj_mid="^Jordan 1 'Midnight'",technics=r'^Technics SL-1200 MK2',snespad='^Super nintendo controller$',snespad2='^Super Nintendo Contr',snes='^Super nintendo$',gb='^Gameboy$',handheld='^Gameboy$',ds='^Nintendo DS Lite',carts='^Nintendo Nostalgia',qblock='^Question Mark Block',mac='^Macintosh 128K',mac84='^1984-Macintosh',pacman='^Pacman Arcade',pizza='^Pizza Time!',burger='^Faux pulled pork',eames='^Poltrona_Eames_Comp',batmobile='^Batmobile 1989',batlight='^Batman Light',helmet='^Iron Man Helmet',joker='^Joker Mask$',popmario=r'^Mario . Funko Pop',popdead='^Deadpool Funko Pop',glove='^Nintendo Power Glove',nespad=r'\bNES controller|nintendo (entertainment system )?controller \(?nes',mixer=r'dj.?mixer|\bdjm',basketball=r'^basket.?ball$',headphones=r'^headphones$')
U={k:top(r) for k,r in W.items()}
U['handheld']=top('^Gameboy$',1) ; U['joker']=top('^Joker Mask$',1)
aj=sorted(((v['likeCount'],u) for u,v in a.items() if v['license'] in OK and v['name'].strip()=='Nike Air Jordan'),reverse=True); U['aj_blue'],U['aj_toe']=aj[0][1],aj[1][1]
print('missing',[k for k,u in U.items() if not u]); U={k:u for k,u in U.items() if u}
print('J3/J4 options',[(v['name'],v['license']) for v in a.values() if re.search(r'\b(air )?jordan.{0,8}\b(4|iv|3|iii)\b|\baj ?[34]\b|retro 4',v['name'],re.I)][:12])
o=objaverse.load_objects(list(U.values()),download_processes=1); cr={}
for k,u in U.items():
    if u in o:
        os.makedirs(f'assets/{k}',exist_ok=True); shutil.copy(o[u],f'assets/{k}/{k}.glb'); v=a[u]; cr[k]=dict(name=v['name'],by=v['user']['displayName'],url=v['viewerUrl'],license=v['license'],mb=round(os.path.getsize(o[u])/1e6,1))
json.dump(cr,open('../model-credits.json','w'),indent=1); [print(k,'|',v['name'],'|',v['by'],'|',v['license'],v['mb']) for k,v in cr.items()]
