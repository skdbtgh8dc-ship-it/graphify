import sys,os,numpy as np,soundfile as sf
sys.path[:0]=['../film'];os.chdir('../film');import st;tt=st.lade()
for s in range(10):
    x,sr=st.sprich(tt,'Papa hat immer gesagt, dass alles wieder gut wird. Und ich habe ihm geglaubt, jeden einzelnen Tag. Heute ist es ganz still im Haus.',s,1.0,12);f=np.abs(np.fft.rfft(x[sr:sr*4]));c=np.fft.irfft(f**2)[:sr//60];k=sr//400+np.argmax(c[sr//400:]);print(s,round(len(x)/sr,1),'Hz',round(sr/k));sf.write(f'../t4/ref{s}.wav',x.astype('float32'),sr)
