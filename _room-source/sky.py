import json,urllib.request as U,urllib.parse as P,re,time
def g(u): return U.urlopen(U.Request(u,headers={'User-Agent':'portfolio-studio-build/1.0'}),timeout=120).read()
def info(**k):
    d=json.loads(g('https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',**k)))); return list(d['query']['pages'].values())
import os
cr=json.load(open('../sky-credits.json')) if os.path.exists('../sky-credits.json') else {}
def save(key,p):
    i=p['imageinfo'][0]; m=i['extmetadata']; open(f'ny/{key}.jpg','wb').write(g(i['url'])); cr[key]=dict(title=p['title'][5:],by=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:80],license=m['LicenseShortName']['value'],url=i['descriptionurl']); print(key,cr[key],i['width'],i['height']); json.dump(cr,open('../sky-credits.json','w'),indent=1); time.sleep(45)
cr.update(night=dict(title='Manhattan at night.jpg',by='Bruno_53',license='CC BY 2.0',url='https://commons.wikimedia.org/wiki/File:Manhattan_at_night.jpg'),sunset=dict(title='Panorama of Brooklyn bridge and Manhattan.jpg',by='Luca Bravo',license='CC0',url='https://commons.wikimedia.org/wiki/File:Panorama_of_Brooklyn_bridge_and_Manhattan.jpg'))
for k,t in dict(morning='Lower Manhattan from Brooklyn Bridge - Flickr id 44831308674.jpg').items(): save(k,info(titles='File:'+t)[0])
c=[p for p in info(generator='search',gsrsearch='Brooklyn Bridge, view from Brooklyn Bridge Park, New York City filetype:bitmap',gsrnamespace=6,gsrlimit=50) if p['imageinfo'][0]['width']==5704 and p['imageinfo'][0]['height']==2972]; save('day',c[0])
json.dump(cr,open('../sky-credits.json','w'),indent=1)
