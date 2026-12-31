import numpy as np,json
from scipy.signal import butter,sosfilt,fftconvolve
import soundfile as sf
SR=44100;D=94;N=SR*D;rng=np.random.default_rng(3)
SEG=[(0,23.4),(70,72.6),(78.6,82),(72.6,78.6),(86,98),(82,86),(23.4,66)]
def Z(t):
    o=0
    for a,b in SEG:
        if a<=t<b:return o+t-a
        o+=b-a
    return max(0,t) if t<1 else D-.01
fx=np.zeros(N);mu=np.zeros(N)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def add(b,t,x,g=1):i=int((Z(t) if b is fx else t)*SR);n=min(len(x),N-i);b[i:i+n]+=x[:n]*g
no=lambda d:rng.standard_normal(int(d*SR));T=lambda d:np.arange(int(d*SR))/SR
def env(n,a,r):e=np.ones(n);k=int(a*SR);m=int(r*SR);e[:k]=np.linspace(0,1,k);e[-m:]*=np.linspace(1,0,m)**1.5;return e
def feuer(d,st):
    x=no(d+.3);t=T(d+.3);a=bp(x,70,420)*1.6+bp(no(d+.3),500,2600)*.45;a*=1+.35*np.sin(2*np.pi*13*t+2*np.sin(2*np.pi*3.1*t))
    kn=np.zeros(len(t));
    for i in rng.integers(0,len(t)-400,int(d*26)):kn[i:i+300]+=rng.standard_normal(300)*np.exp(-np.arange(300)/50)*.7
    return (a+kn)*env(len(t),.05,.3)*st
for a,b,l in[(.15,3,1),(.9,1.7,.45),(2.1,3.2,.45),(4.55,4.95,.6),(8.95,10.35,1.1),(13.7,15.2,.4),(15.6,17.6,1),(18.3,19,.8),(19.35,20.8,.8),(21.15,23.3,1.3),(27.2,28.35,.8),(70.2,72,1),(72.75,74.7,.9),(75.2,76.4,.8),(76.9,78.3,.8),(79,80.5,1.2),(80.4,81.8,1.2),(82.3,83.4,1),(83.3,84.4,1),(84.7,85.8,1.3),(87.85,89.3,.9),(90.75,92.2,.9),(92.75,94.5,1.2),(94.4,96.1,1.3),(96.2,97.75,1.5)]:add(fx,a,feuer(b-a,l),.3)
def schritt(t,g):d=.09;x=lp(no(d),900)*np.exp(-T(d)*45);add(fx,t,x,g*.5)
for a,b,s,g in[(.2,2.4,.17,.5),(15.7,17.6,.17,.6),(18,21,.2,.8),(23.4,25.7,.37,1.3),(31,33,.155,1.2),(33,34.8,.16,1.3),(47.9,49.6,.45,.9),(70.3,72.2,.2,.6),(74.6,78.6,.1,.8),(79.1,81.8,.18,.6),(92.7,97.8,.11,.7),(53.5,59.5,.085,.75),(53.6,59.5,.31,1.4)]:
    t=a
    while t<b:schritt(t,g);t+=s
x=no(1.1);t=T(1.1);add(fx,35.15,lp(x,1800)*np.exp(-t*5)*(1-np.exp(-t*200)),.75);add(fx,35.15,np.sin(2*np.pi*(70*t+30*np.exp(-t*20)))*np.exp(-t*9),.55)
x=no(2.4);t=T(2.4);add(fx,35.3,bp(x,3200,9500)*np.exp(-t*1.7),.3)
add(fx,28.2,bp(no(2.6),2500,6000)*env(int(2.6*SR),.6,.6),.05)
t=T(.6);add(fx,47.15,np.sign(np.sin(2*np.pi*np.cumsum(180+90*np.sin(t*9))/SR))*env(len(t),.1,.2)*.06+lp(no(.6),500)*np.exp(-t*8),.5)
add(fx,39.0,lp(no(.2),2500)*np.exp(-T(.2)*30),.5)
def rak(t0,g):
    t=T(.35);add(fx,t0,np.sin(2*np.pi*np.cumsum(900+2600*t/.35)/SR)*env(len(t),.05,.1),.04*g);t=T(1.5);add(fx,t0+.35,lp(no(1.5),420)*np.exp(-t*5)*2.2+np.sin(2*np.pi*55*t)*np.exp(-t*8),.42*g);k=no(1.1)*(rng.random(int(1.1*SR))>.996)*4;add(fx,t0+.6,bp(k,1500,8000)*np.exp(-T(1.1)*2),.4*g)
for j in range(11):rak(59.8+j*.55,1)
for j in(-.0,.9,1.8):rak(max(0,j),.35)
for t0 in(5.6,12.5,74.0,81.9,37.5,43.7):rak(t0,.12)
for t0 in(3.38,15.38,21,31,44.95,53.1,55.4,70,72.6,75,78.61,82,86,90,92.6):t=T(.28);add(fx,t0-.14,bp(no(.28),500,4500)*np.sin(np.pi*t/.28)**2,.16)
for w0 in(14.5,78.65,87.75,92.65):t=T(.9);add(fx,w0,(np.sin(2*np.pi*(48*t+40*np.exp(-t*18)))+.4*lp(no(.9),700))*np.exp(-t*4.5),.8)
# Musik: selbst gemacht, 92 BPM, Moll, setzt an den Pointen aus
B=60/92;mel=[0,3,7,3,8,7,3,2];ba=[45,45,41,43]
def zupf(f,d,g):t=T(d);return sum(np.sin(2*np.pi*f*k*t)/k**1.6 for k in(1,2,3,4))*np.exp(-t*7)*g
aus=[(Z(a),Z(b)) for a,b in[(27.1,31),(34.9,36.4),(44.6,47.1),(51.8,53.4)]]
k=0;t0=0
while t0<D-1:
    r=ba[(k//8)%4];f=440*2**((r-69)/12);frei=any(a<=t0<b for a,b in aus)
    if not frei:
        if k%4==0:t=T(.32);add(mu,t0,np.sin(2*np.pi*(46*t+7*(1-np.exp(-t*30))))*np.exp(-t*11),.85)
        if k%8==4:add(mu,t0,bp(no(.2),900,5500)*np.exp(-T(.2)*22),.4)
        if k%2==0:add(mu,t0,bp(no(.05),6000,12000)*np.exp(-T(.05)*80),.18)
        if k%8 in(0,3,6):t=T(.42);add(mu,t0,np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*4),.3)
        add(mu,t0,zupf(440*2**((r+24+mel[k%8]-69)/12),.5,.09))
    k+=1;t0=k*B/2
def raum(x,g):n=int(.5*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*9);ir/=np.sqrt((ir**2).sum());return x+g*fftconvolve(x,ir)[:N]
fx=raum(fx,.25);L=json.load(open('out/nacht.json'))['lines'];du=np.ones(N)
for l in L:du[int((Z(l['s'])-.1)*SR):int((Z(l['e'])+.1)*SR)]=.42
w=int(.12*SR);du=np.convolve(du,np.ones(w)/w,'same');x=(fx*(.45+.55*du)+mu*.55*du);x*=env(N,.01,.8);x=np.tanh(x*1.2)*.8
sf.write('ton2.wav',np.stack([x,np.roll(x,int(.0004*SR))],1),SR)
