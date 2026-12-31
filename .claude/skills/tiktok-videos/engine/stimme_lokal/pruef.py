import sys,glob,os,json;sys.path[:0]=['../tt'];os.chdir('../tt')
import numpy as np,soundfile as sf
src=open('spk.py').read();exec(src[:src.index("r=sf.read('ref.wav'")])
from h2 import hoer
def lade(f):
    x,sr=sf.read(f,dtype='float32');x=x if x.ndim==1 else x.mean(1);return np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype('float32')
A=emb(lade('../cb/vorlage.wav'));K=emb(sf.read('ref.wav',dtype='float32')[0][16000*27:16000*50])
for f in sorted(glob.glob('../cb/auf/*.wav')):
    x=lade(f)
    if len(x)<4000:continue
    hu=np.convolve(np.abs(x),np.ones(200)/200,'same');i=np.where(hu>.012)[0];y=x[i[0]:i[-1]]
    print(os.path.basename(f)[:-4],'Länge',round(len(y)/16000,2),'Asozial',round(float(emb(x)@A),2),'TikTok',round(float(emb(x)@K),2),f0(y),'Hz |',hoer(np.concatenate([np.zeros(4000,'float32'),x,np.zeros(4000,'float32')])),flush=True)
