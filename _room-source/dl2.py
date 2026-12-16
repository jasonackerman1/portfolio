import json,os,urllib.request as U
def g(u): return U.urlopen(U.Request(u,headers={'User-Agent':'studio-build'}),timeout=90).read()
A=json.loads(g('https://api.polyhaven.com/assets?t=textures')); print([k for k in A if any(w in k for w in ('veneer','walnut','oak','fabric','knit','cotton','jersey','plaster_grey','microcement','dark_wood','wood_table','carpet','rug','denim'))])
for t in ('black_walnut_veneer_01','american_walnut_veneer','smoked_walnut_veneer'):
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{t}'))
        for n in ('Diffuse','nor_gl','Rough','Displacement'):
            if n in f: os.makedirs(f'tex/{t}',exist_ok=True); open(f'tex/{t}/{n}.jpg','wb').write(g(f[n]['4k']['jpg']['url']))
        open(f'tex/{t}/thumb.png','wb').write(g(f'https://cdn.polyhaven.com/asset_img/thumbs/{t}.png?width=256&height=256')); print('ok',t)
    except Exception as e: print(t,e)
