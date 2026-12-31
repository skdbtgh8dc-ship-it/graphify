# Erzähler, Schulleiter, Petzen: freie Supertonic-Stimmen (Tonhöhe, Tempo, Druck)
import os,sys,numpy as np,soundfile as sf
sys.path[:0]=['.','../film'];T2=os.getcwd();os.chdir('../film');import st
R=dict(T=(9,1.0,1.08,1.8),E=(7,.83,1.12,1.3),R=(9,.93,1.08,2.2),K=(7,1.5,1.05,.9),A=(5,1.6,1.1,.9));tt=st.lade();exec(open(T2+'/zeilen.py').read());os.makedirs(T2+'/auf',exist_ok=True)
for id,w,u,t,_ in Z:
    if w not in R:continue
    sid,p,sp,dr=R[w];x,sr=st.sprich(tt,t or u,sid,sp/p,16);x=np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x)
    x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16;X=np.fft.rfft(x);fq=np.fft.rfftfreq(len(x),1/sr);lo=np.fft.irfft(X/(1+(fq/170)**4),len(x))
    if w in'ER':x=x+.5*lo
    x=np.tanh(x*dr)/np.tanh(dr*.5);sf.write(f'{T2}/auf/{id}_0.wav',(x/np.abs(x).max()*.8).astype('float32'),sr);print(id,round(len(x)/sr,2))
