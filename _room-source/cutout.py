# Cut photos out of their backgrounds. python cutout.py folder [folder...]
import os,sys,glob,subprocess,io
from PIL import Image; from rembg import remove,new_session
R=os.path.expanduser('~/Documents/portfolio/_reference/'); s=new_session('isnet-general-use')
def op(p):
    try: im=Image.open(p); im.seek(0); return im.convert('RGBA')
    except Exception: subprocess.run(['sips','-s','format','png',p,'--out','cut/_t.png'],capture_output=True); return Image.open('cut/_t.png').convert('RGBA')
for d in sys.argv[1:]:
    for p in sorted(glob.glob(R+d+'/*')):
        n=d.split('-')[0]+'_'+os.path.splitext(os.path.basename(p))[0][:24].replace(' ','').replace('+','').replace(',','').replace('.','')
        im=op(p); a=im.split()[3].getextrema()[0]
        if a>0: im=remove(im.convert('RGB'),session=s,post_process_mask=True)
        b=im.split()[3].point(lambda v:255 if v>20 else 0).getbbox(); im=im.crop(b); im.save(f'cut/{n}.png'); print(n,im.size,'had alpha' if a==0 else '')
