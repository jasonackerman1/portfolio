#!/usr/bin/env python3
# Run before every push: python3 stamp.py
# Puts a version on every script and stylesheet in index.html, so a visitor's browser can't mix old files with new ones.
import glob,hashlib,json,re
files=sorted(glob.glob('js/*.js'))+['css/studio.css']; v=hashlib.sha1(b''.join(open(f,'rb').read() for f in files)).hexdigest()[:8]
m={'three':'./js/vendor/three.module.js'}|{f'./{f}':f'./{f}?v={v}' for f in files if f.endswith('.js') and f!='js/main.js'}
s=open('index.html').read()
s=re.sub(r'<script type="importmap">.*?</script>',lambda _:'<script type="importmap">'+json.dumps({'imports':m},separators=(',',':'))+'</script>',s,flags=re.S)
s=re.sub(r'js/main\.js(\?v=\w+)?"',f'js/main.js?v={v}"',s); s=re.sub(r'css/studio\.css(\?v=\w+)?"',f'css/studio.css?v={v}"',s); open('index.html','w').write(s); print('version',v)
