import json,os,urllib.request as U,concurrent.futures as C
M="""boombox spray_paint_bottles spray_paint_bottles_02 baseball_01 baseball_bat Sofa_01 sofa_02 sofa_03 ArmChair_01 modern_arm_chair_01 mid_century_lounge_chair covered_car gaming_console gamepad cassette_player portable_cassette_player Television_01 television_02 vintage_video_camera Camera_01 filmstrip_projector_8mm modular_airduct_circular_01 industrial_pipe_lamp hanging_industrial_lamp caged_hanging_light industrial_wall_lamp industrial_wall_sconce industrial_caged_sconce desk_lamp_arm_01 modern_ceiling_lamp_01 mounted_fluorescent_lights flood_lights industrial_coffee_table modern_coffee_table_01 coffee_table_round_01 steel_frame_shelves_01 steel_frame_shelves_02 steel_frame_shelves_03 wooden_display_shelves_01 Shelf_01 worn_metal_rack industrial_storage_cart tool_cart metal_tool_chest metal_toolbox wooden_ladder_02 ladder_sectioned_01 potted_plant_01 potted_plant_02 potted_plant_04 pachira_aquatica_01 calathea_orbifolia_01 book_encyclopedia_set_01 decorative_book_set_01 binder_notebook office_notepads stationery_supplies classic_laptop metal_office_desk throw_pillows_01 fancy_picture_frame_01 hanging_picture_frame_01 korean_fire_extinguisher_01 wooden_crate_01 wooden_crate_02 plastic_crate_01 plastic_crate_02 cardboard_box_01 metal_stool_01 metal_stool_02 bar_chair_round_01 marble_bust_01 concrete_cat_statue rubber_duck_toy Ukulele_01 chess_set dartboard wall_clock industrial_microscope vintage_suitcase street_rat metal_trash_can old_tyre rollershutter_door exterior_aircon_unit modular_industrial_pipes_01 modular_electric_cables security_camera_01 power_box_01 utility_box_01 WetFloorSign_01 american_football dirty_football fishermans_hat spray vintage_telephone_wall_clock korean_public_payphone_01 ceramic_vase_03 alarm_clock_01 standing_picture_frame_01 wooden_stool_01 side_table_01 vintage_lighter projector_screen Megaphone_01 retro_multimeter""".split()
T="brick_wall_001 red_brick_03 factory_brick brick_wall_10 dark_brick_wall painted_worn_brick brown_brick_02 smooth_concrete_floor concrete_floor_worn_001 concrete_floor_02 wood_floor_worn dark_wooden_planks denim_fabric poly_wool_herringbone quatrefoil_jacquard_fabric".split()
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
