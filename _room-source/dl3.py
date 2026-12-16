import json,os,urllib.request as U,concurrent.futures as C
M="fire_hydrant trashbag security_light hand_truck fire_alarm metal_trash_can modular_fire_escape wooden_bookshelf_worn street_lamp_01 water_manhole_cover".split()
T="cobblestone_floor_08 cobblestone_floor_04 rusty_painted_metal green_metal_rust metal_plate_02 whitewashed_brick worn_shutter brick_wall_10 factory_brick wood_planks_grey concrete_wall_006".split()
def get(u,p=None):
    r=U.Request(u,headers={'User-Agent':'studio-build'})
    for k in range(3):
        try:
            b=U.urlopen(r,timeout=60).read(); break
        except Exception as e:
            if k==2: raise
    if p: os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(b)
    return b
def model(m):
    try:
        f=json.loads(get(f'https://api.polyhaven.com/files/{m}')); g=f['gltf'].get('2k') or f['gltf']['1k']; g=g['gltf']
        get(g['url'],f'assets/{m}/{m}.gltf')
        for k,v in g['include'].items():
            assert '..' not in k and not k.startswith('/'); get(v['url'],f'assets/{m}/{k}')
        return m,'ok'
    except Exception as e: return m,repr(e)[:60]
def texr(t):
    try:
        f=json.loads(get(f'https://api.polyhaven.com/files/{t}'))
        for n in ['Diffuse','nor_gl','Rough','Displacement']:
            if n in f: get(f[n]['4k']['jpg']['url'],f'tex/{t}/{n}.jpg')
        get(f'https://cdn.polyhaven.com/asset_img/thumbs/{t}.png?width=256&height=256',f'tex/{t}/thumb.png'); return t,'ok'
    except Exception as e: return t,repr(e)[:60]
with C.ThreadPoolExecutor(12) as x:
    print([r for r in x.map(model,M) if r[1]!='ok']); print([r for r in x.map(texr,T) if r[1]!='ok'])
