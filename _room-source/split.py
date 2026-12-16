# Cuts the long mix into tracks: python3 _room-source/split.py "mix.mp3"   writes audio/NN-title.mp3 and prints the list for js/content.js
import re,subprocess,sys,os,unicodedata,concurrent.futures as C
T='''0:00 Do For Love
2:34 Runnin’
5:56 Can I Kick It
8:28 Memory Lane
11:50 Electric Relaxation
14:34 93 ’til Infinity
17:43 What They Do
21:15 One Love
24:14 C.R.E.A.M.
26:16 Invocation
28:48 Didn’t Cha Know
31:44 Life’s a Bitch
34:30 Footsteps in the Dark
37:25 Anti-Matter
41:54 Get Down
45:01 Hip 2 Da Game
47:39 Represent
50:54 Respiration
54:26 Halftime
57:39 Doomsday
59:25 Fu-Gee-La
1:02:30 If I Ruled the World
1:05:31 Regulate
1:08:03 Hypnotize
1:09:06 Juicy
1:10:32 Big Poppa
1:12:52 Gin and Juice
1:15:05 Survival of the Fittest
1:17:32 One Time 4 Ya Mind
1:20:23 Put It On
1:22:38 It Ain’t Hard to Tell
1:24:51 The Look of Love
1:27:19 Fall in Love'''
f=sys.argv[1]; end=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); L=[]
for l in T.split('\n'):
    t,n=l.split(' ',1); s=0
    for p in t.split(':'): s=s*60+int(p)
    L.append((s,n))
os.makedirs('audio',exist_ok=True)
def cut(i):
    s,n=L[i]; e=L[i+1][0] if i+1<len(L) else end; d=e-s; slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.replace('’','').replace('.','')).encode('ascii','ignore').decode().lower()).strip('-'); o=f'{i+1:02d}-{slug}.mp3'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(d),'-i',f,'-af',f'afade=t=in:d=0.04,afade=t=out:st={d-.6:.2f}:d=0.6','-c:a','libmp3lame','-b:a','160k','-map_metadata','-1','-metadata',f'title={n}','-metadata','artist=OMA','-metadata',f'track={i+1}/{len(L)}','audio/'+o],check=True); return o,n,d
R=list(C.ThreadPoolExecutor(8).map(cut,range(len(L))))
for o,n,d in R:
    r=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','audio/'+o])); assert abs(r-d)<.2,(o,r,d)
print(',\n'.join(f"  ['{n}', '{o[:-4]}', {round(d)}]" for o,n,d in R)); print('total',round(sum(d for *_,d in R)),'of',round(end))
