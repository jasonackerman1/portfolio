import objaverse,json,os,shutil
objaverse._VERSIONED_PATH=objaverse.BASE_PATH=os.path.abspath('obj/base'); c=json.load(open('obj/cand3.json'))
P=dict(sofagreen=('sofa',11),sofagrey=('sofa',5),sofa8=('sofa',8),zapper=('zapper',0),zapper2=('zapper',3),tr808=('mpc',1),ps2pad=('ps',9),gcpad=('gc',1),gcpad2=('gc',9),noguchi=('table',9),giotto=('table',11),atari=('atari',0))
U={k:c[a][i] for k,(a,i) in P.items()}; o=objaverse.load_objects([x[1] for x in U.values()],download_processes=1); a=objaverse.load_annotations(); cr=json.load(open('../model-credits.json'))
for k,x in U.items():
    u=x[1]
    if u in o: os.makedirs(f'assets/{k}',exist_ok=True); shutil.copy(o[u],f'assets/{k}/{k}.glb'); v=a[u]; cr[k]=dict(name=v['name'],by=v['user']['displayName'],url=v['viewerUrl'],license=v['license'],mb=round(os.path.getsize(o[u])/1e6,1)); print(k,'|',v['name'],'|',v['user']['displayName'],cr[k]['mb'])
json.dump(cr,open('../model-credits.json','w'),indent=1)
