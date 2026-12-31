import sys,os,numpy as np,soundfile as sf
sys.path[:0]=['../film'];T2=os.getcwd();os.chdir('../film');import st;tt=st.lade();T=[]
for i,(txt,p) in enumerate([('Tadel!',.9),('Tadel!',.93),('Tadel!',.96),('Tadel!',1.0),('Tadel!!',1.06)]):
    x,sr=st.sprich(tt,txt,9,1.05/p,16);x=np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x);e=np.convolve(np.abs(x),np.ones(400)/400,'same');k=np.where(e>.03*np.abs(x).max())[0];x=x[max(0,k[0]-300):k[-1]+600];x=np.tanh(x/np.sqrt(np.mean(x**2))*.3);T.append(x/np.abs(x).max()*.8);print(round(len(x)/sr,2))
L=int(max(map(len,T))+.12*sr);y=np.concatenate([np.pad(x,(0,L-len(x))) for x in T]);sf.write(T2+'/auf/r5_0.wav',y.astype('float32'),sr);print(len(y)/sr)
