import sys,os,numpy as np,soundfile as sf
sys.path[:0]=['../film'];T=os.getcwd();os.chdir('../film');import st;tt=st.lade()
x,sr=st.sprich(tt,'So. Jetzt gucket mer erst amol. Des han i scho hundertmal gsagt. Wenn oiner moint, er woiß älles besser, no soll er\'s halt selber mache. I trink jetzt mein Kaffee.',9,.98,16);p=.86
x=np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x);n=np.arange(len(x))/sr;rng=np.random.default_rng(2);f=np.convolve(rng.standard_normal(len(x)),np.ones(500)/500,'same');f/=np.abs(f).max()
x=x*(1+.35*f)+.0;x=np.tanh(x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.3)*.8;sf.write(T+'/refm.wav',(x/np.abs(x).max()*.85).astype('float32'),sr);print(len(x)/sr)
