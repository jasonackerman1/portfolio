import objaverse,json,os,shutil
objaverse._VERSIONED_PATH=objaverse.BASE_PATH=os.path.abspath('obj/base'); c=json.load(open('obj/cand4.json'))
P=dict(amggt=('merc',42),gullwing=('merc',1))
U={k:c[a][i] for k,(a,i) in P.items()}; o=objaverse.load_objects([x[1] for x in U.values()],download_processes=1); a=objaverse.load_annotations(); cr=json.load(open('../model-credits.json'))
for k,x in U.items():
    u=x[1]
    if u in o: os.makedirs(f'assets/{k}',exist_ok=True); shutil.copy(o[u],f'assets/{k}/{k}.glb'); v=a[u]; cr[k]=dict(name=v['name'],by=v['user']['displayName'],url=v['viewerUrl'],license=v['license'],mb=round(os.path.getsize(o[u])/1e6,1)); print(k,'|',v['name'],'|',v['user']['displayName'],cr[k]['mb'])
json.dump(cr,open('../model-credits.json','w'),indent=1)
