# „Nachsitzen. Drei Stunden. Und richtig schlechte Laune.“ in drei klaren Stücken, Länge wie im Bild
import sys,os,subprocess,numpy as np,soundfile as sf
sys.path[:0]=['../film'];T2=os.getcwd();os.chdir('../film');import st;tt=st.lade();P=[]
for t,sp in(('Nachsitzen.',.92),('Drei Stunden.',.9),('Und richtig schlechte Laune.',1.15)):
    p=.83;x,sr=st.sprich(tt,t,7,sp/p,16);x=np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x);e=np.convolve(np.abs(x),np.ones(400)/400,'same');k=np.where(e>.03*np.abs(x).max())[0];P+=[x[max(0,k[0]-300):k[-1]+700],np.zeros(int(.17*sr))]
y=np.concatenate(P[:-1]);X=np.fft.rfft(y);fq=np.fft.rfftfreq(len(y),1/sr);y=y+.5*np.fft.irfft(X/(1+(fq/170)**4),len(y));y/=np.abs(y).max();print(len(y)/sr);te=max(1,len(y)/sr/2.66);sf.write('/tmp/e2.wav',(y*.8).astype('float32'),sr)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/e2.wav','-af',f'atempo={te},loudnorm=I=-16:TP=-2','-ar','44100','-ac','1',T2+'/fertig/e2.wav'],check=True)
