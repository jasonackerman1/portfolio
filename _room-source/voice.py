# The voice behind the buzzer. An openly licensed AI voice (Kokoro, Apache 2.0), dropped deep and pushed through an old intercom.
# Run from _work/voice: env/bin/python ../../voice.py     writes sfx/buzzer-1.mp3 ... and prints how deep each one is
import numpy as np,soundfile as sf,subprocess,os,sys
from scipy.signal import butter,sosfilt,resample_poly
from kokoro_onnx import Kokoro
K=Kokoro('kokoro.onnx','voices.bin'); OUT='../../../sfx/'; os.makedirs(OUT,exist_ok=True)
LINES=[('Who... is it?',.78),('It’s open. Push... hard.',.80),('We don’t want any.',.80),('Is that... the pizza? Come upstairs.',.82),('You know that’s not a piano... right?',.84),('Okay. Now you’re just doing it for fun.',.84)]
mix=K.get_voice_style('am_onyx')*.6+K.get_voice_style('bm_lewis')*.4
def pitch(x,sr):
    f=[];n=int(sr*.05)
    for i in range(0,len(x)-n,n):
        w=x[i:i+n]; 
        if np.sqrt((w**2).mean())<.03: continue
        w=w-w.mean(); a=np.correlate(w,w,'full')[n-1:]; lo,hi=int(sr/260),int(sr/38); k=lo+np.argmax(a[lo:hi]); 
        if a[k]>.45*a[0]: f.append(sr/k)
    return np.median(f) if f else 0
def band(x,sr,lo,hi): return sosfilt(butter(3,[lo,hi],'band',fs=sr,output='sos'),x)
DROP=2**(-5.2/12)   # slower tape: pitch and throat size both go down
for i,(t,sp) in enumerate(LINES):
    x,sr=K.create(t.replace('’',"'"),voice=mix,speed=sp/DROP*.97,lang='en-us'); p0=pitch(x,sr); y=resample_poly(x,1000,int(1000*DROP)); p1=pitch(y,sr)
    y=y/np.abs(y).max(); t_=np.arange(len(y))/sr; sub=sosfilt(butter(2,170,'low',fs=sr,output='sos'),y); y=y+.55*sub+.10*np.roll(y,int(.011*sr))   # chest and a doubled edge
    y=np.tanh(y*2.1)/1.1; y=band(y,sr,62,4300); y=np.concatenate([y,np.zeros(int(.35*sr))]); e=np.zeros_like(y)
    for d,g in ((.037,.22),(.071,.15),(.118,.09),(.19,.05)): k=int(d*sr); e[k:]+=g*y[:-k]
    y=y+e; rng=np.random.default_rng(i); env=np.ones(len(y)); env[-int(.12*sr):]=np.linspace(1,0,int(.12*sr)); y=y+band(rng.normal(0,1,len(y)),sr,900,3800)*.010*env; y=y/np.abs(y).max()*.89
    click=np.exp(-np.arange(int(.03*sr))/(.004*sr))*rng.normal(0,.35,int(.03*sr)); y=np.concatenate([click,np.zeros(int(.04*sr)),y]); sf.write('t.wav',y,sr); o=f'{OUT}buzzer-{i+1}.mp3'; subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','t.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-ac','1','-b:a','96k',o],check=True); print(f'{i+1} {t:42} {len(y)/sr:.1f}s  natural {p0:.0f} Hz -> {p1:.0f} Hz  {os.path.getsize(o)//1024} KB')
