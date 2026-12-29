import numpy as np,soundfile as sf
x,sr=sf.read('tt14/musik.wav');x=x.mean(1);v,_=sf.read('tt14/stimme.wav');v=v.mean(1)
d=4;y=x[:len(x)//d*d].reshape(-1,d).mean(1);s=sr//d
# Schleifenlänge
n=len(y);F=np.fft.rfft(y,2*n);ac=np.fft.irfft(abs(F)**2)[:n]/np.arange(n,0,-1);ac/=ac[0]
a,b=int(15*s),int(45*s);i=np.argsort(-ac[a:b])[:2000]+a;p=i[0];print('Schleife',p/s,ac[p]);
L=p*d;K=len(x)//L;print('Wdh',K)
H=1024;N=4096;w=np.hanning(N)
def S(z):return np.fft.rfft(np.lib.stride_tricks.sliding_window_view(z,N)[::H]*w,axis=1)
R=[S(x[k*L:(k+1)*L]) for k in range(K)];m=min(map(len,R));M=np.median(np.abs(np.stack([r[:m] for r in R])),axis=0)
f=np.fft.rfftfreq(N,1/sr);t=np.arange(m)*H/sr
nn='C C# D D# E F F# G G# A A# H'.split()
nm=lambda q:nn[q%12]+str(q//12-1)
print('rms',np.sqrt((x**2).mean()))
for t0 in np.arange(0,t[-1]-.5,.7):
    q=M[(t>=t0)&(t<t0+.7)].mean(0);o=[]
    for lo,hi,k in((35,170,2),(170,700,4),(700,3000,3)):
        idx=np.where((f>lo)&(f<hi))[0];pk=[j for j in idx if q[j]>q[j-1] and q[j]>=q[j+1]];pk.sort(key=lambda j:-q[j]);o.append(' '.join(nm(int(round(12*np.log2(f[j]/440)+69)))+':%d'%q[j] for j in pk[:k]))
    print('%5.1f'%t0,' | '.join(o))
E=np.log1p(M);fl=np.maximum(0,np.diff(E,axis=0))
for a_,b_ in((30,150),(150,2000),(2000,10000)):
    o=fl[:,(f>a_)&(f<b_)].sum(1);o=o-o.mean();c=np.correlate(o,o,'full')[len(o)-1:];r=sr/H
    Q=sorted([(round(np.interp(60*r/bp,np.arange(len(c)),c)/c[0],2),bp) for bp in range(50,181)],reverse=True)[:6];print(a_,b_,Q)
e=[M[:, (f>a_)&(f<b_)].sum(1).mean() for a_,b_ in((30,150),(150,600),(600,2000),(2000,6000),(6000,14000))];print('Klangverteilung',np.round(np.array(e)/sum(e),2))
import subprocess
