import json,os,urllib.request as U,concurrent.futures as C
M="wooden_crate_02 barrel_03 trashbag modular_pipes cardboard_box_01 old_tyre exterior_aircon_unit security_light".split()
T="rusty_metal_02 rusty_metal_03 rusty_metal_04 rusty_metal_05 rusty_painted_metal green_metal_rust rusty_metal_sheet worn_brick_wall mixed_brick_wall brick_wall_09 red_bricks_04 worn_asphalt asphalt_04".split()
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
