import sys;VG,AB=map(float,sys.argv[1:3])
import numpy as np,soundfile as sf,json,copy
from h2 import hoer
o,sr=sf.read('../eigen/o.wav');mu=sf.read('../eigen/musik.wav')[0];vo=sf.read('../eigen/stimme.wav')[0];alt=sf.read('alt_st.wav')[0];amk=sf.read('am2_7.wav')[0]
n=min(len(o),len(mu));o=o[:n];mu=mu[:n];vo=vo[:n]
# gleiche Aufnahme? "Das hier ist die letzte Reihe" in beiden Fassungen vergleichen
a=vo[int(1.5*sr):int(2.6*sr)].mean(1);z=alt[int(1.4*sr):int(2.75*sr)].mean(1);c=np.correlate(z,a,'valid') if len(z)>len(a) else [0];k=int(np.argmax(c));print('Gleichheit Folgesatz',round(float(c[k]/np.linalg.norm(a)/np.linalg.norm(z[k:k+len(a)])),2),'Versatz s',round(1.4+k/sr-1.5,3))
print('Versatz Stem/Original',np.argmax(np.correlate(o[sr:sr*2].mean(1),(mu+vo)[sr+200:sr*2-200].mean(1),'valid'))-200)
T=json.load(open('../eigen/w/out/reihe.json'));L={l['id']:l for l in T['lines']}
y=o.copy()
# 1) Klasse neun A: 0..1.33 s
e=int(1.33*sr);r=int(.06*sr);w=np.ones(e);w[-r:]=np.linspace(1,0,r);rms=lambda x:np.sqrt(np.mean(x[np.abs(x)>.05]**2))
g=rms(vo[:int(1.2*sr)])/rms(alt[:int(1.2*sr)]);y[:e]=(mu[:e]+alt[:e]*g)*w[:,None]+o[:e]*(1-w[:,None])
# 2) Piep -> AMK
def raus(y,s,d=.42):
    a=int((s-.03)*sr);b=int((s+d+.03)*sr);N=2048;H=512;win=np.hanning(N)
    for ch in(0,1):
        x=y[a-N:b+N,ch];out=np.zeros(len(x));no=np.zeros(len(x))+1e-9
        for i in range(0,len(x)-N,H):
            X=np.fft.rfft(x[i:i+N]*win);f=np.fft.rfftfreq(N,1/sr)
            for h in(1000,2000,3000,5000,7000):
                m=np.abs(f-h)<110;q=(np.abs(f-h)>=110)&(np.abs(f-h)<330);lv=np.median(np.abs(X[q]));X[m]*=np.minimum(1,lv/(np.abs(X[m])+1e-9))
            out[i:i+N]+=np.fft.irfft(X,N)*win;no[i:i+N]+=win**2
        x2=out/no;u=np.zeros(len(x));u[N-300:len(x)-N+300]=1;u=np.convolve(u,np.ones(400)/400,'same');y[a-N:b+N,ch]=x*(1-u)+x2*u
ziel=rms(np.concatenate([vo[int(L[k]['s']*sr):int(L[k]['e']*sr)] for k in('m1','m2','m3')]).mean(1));A=amk*ziel/rms(amk)*VG
P=[L['m2']['e']+AB,L['q1']['s']+.3]
AA=[A,(lambda b:b*ziel/rms(b)*VG)(sf.read('amk_7_3.wav')[0])]
for A,s in zip(AA,P):
    raus(y,s-(AB-.02 if s<60 else 0));i=int(s*sr);y[i:i+len(A)]*=.5;y[i:i+len(A)]+=A[:,None]
hi=np.abs(y).max();y=np.where(np.abs(y)>.9,np.sign(y)*(.9+.09*np.tanh((np.abs(y)-.9)/.09)),y);sf.write('neu.wav',y,sr,subtype='PCM_24');print('Spitze vorher',round(hi,2))
rs=lambda x:np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x.mean(1)).astype('float32')
print('Anfang:',hoer(rs(y[:int(3.4*sr)])));print('m2:',hoer(rs(y[int((L['m2']['s']-.1)*sr):int((P[0]+.62)*sr)])));print('q1:',hoer(rs(y[int((P[1]-.4)*sr):int((P[1]+1)*sr)])))
for s in P:
    for nm,q in(('alt',o),('neu',y)):
        x=q[int((s+.25)*sr):int((s+.4)*sr)].mean(1);F=np.abs(np.fft.rfft(x*np.hanning(len(x))));f=np.fft.rfftfreq(len(x),1/sr);print(nm,'1 kHz-Ton dB',round(20*np.log10(F[np.abs(f-1000)<15].max()/np.median(F[(f>700)&(f<1400)])),1))
# Zeitdatei: Mund und Texte
for amk,s in zip(AA,P):
    D=len(amk)/sr
    for f in range(int(s*30),int((s+D)*30)+1):
        q=amk[max(0,int((f/30-s)*sr)):max(0,int(((f+1)/30-s)*sr))]
        if len(q):T['env'][f]=round(min(1,float(np.sqrt(np.mean((q/rms(amk)*.176)**2)))*4.5),2)
for l in T['lines']:
    for w_ in l['words']:w_['w']=w_['w'].replace('8c','9a')
json.dump(T,open('../eigen/w/out/reihe9a.json','w'),ensure_ascii=False)
