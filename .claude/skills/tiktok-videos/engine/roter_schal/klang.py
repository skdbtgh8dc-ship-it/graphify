# Geräusche, Musik und Mischung für die Klassenzimmer-Folgen (alles selbst erzeugt)
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;rng=np.random.default_rng(5)
class K:
    def __init__(s,js,bpm=92):s.J=json.load(open(js));s.D=s.J['dur'];s.N=int(s.D*SR)+SR//10;s.fx=np.zeros(s.N);s.mu=np.zeros(s.N);s.P={l['id']:l for l in s.J['lines']};s.B=60/bpm
    def add(s,b,t,x,g=1):
        i=max(0,int(t*SR));n=min(len(x),s.N-i)
        if n>0:b[i:i+n]+=x[:n]*g
    def f(s,t,x,g=1):s.add(s.fx,t,x,g)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
no=lambda d:rng.standard_normal(int(d*SR));T=lambda d:np.arange(int(d*SR))/SR
def env(n,a,r):e=np.ones(n);k=int(a*SR);m=int(r*SR);e[:k]=np.linspace(0,1,k);e[-m:]*=np.linspace(1,0,m)**1.5;return e
def wumms():t=T(.9);return (np.sin(2*np.pi*(48*t+40*np.exp(-t*18)))+.4*lp(no(.9),700))*np.exp(-t*4.5)*.8
def schlag():t=T(.35);return (np.sin(2*np.pi*(85*t+12*np.exp(-t*30)))*np.exp(-t*16)+lp(no(.35),1800)*np.exp(-t*30)*.8)*.8
def stempel():t=T(.3);return (np.sin(2*np.pi*(120*t+9*np.exp(-t*50)))*np.exp(-t*20)+bp(no(.3),700,4000)*np.exp(-t*55)*1.2)*.9
def wusch(d=.28):t=T(d);return bp(no(d),500,4500)*np.sin(np.pi*t/d)**2*.16
def kreide(d=.16):return bp(no(d),2200,6500)*env(int(d*SR),.02,.06)*.16
def tropf():t=T(.16);return np.sin(2*np.pi*np.cumsum(700+900*t/.16)/SR)*np.exp(-t*28)*.3
def schritt():return lp(no(.09),900)*np.exp(-T(.09)*45)*.45
def tick(h_=0):return bp(no(.03),2200+900*h_,6000)*np.exp(-T(.03)*160)*.8
def platsch(d=1.6):t=T(d);x=bp(no(d),350,7000)*np.exp(-t*2.6)*.8+lp(no(d),500)*np.exp(-t*7)*1.4;return x*env(len(t),.004,.3)
def puff(d=1.4):t=T(d);return lp(no(d),650)*np.exp(-t*4.2)*2.2+np.sin(2*np.pi*(60*t+14*np.exp(-t*25)))*np.exp(-t*9)*.9+bp(no(d),1500,5000)*np.exp(-t*3)*.12
def tuer(d=.7):t=T(d);return np.sign(np.sin(2*np.pi*np.cumsum(170+80*np.sin(t*8))/SR))*env(len(t),.15,.2)*.045
def riser(d=1.5):t=T(d);return (bp(no(d),700,4000)*.18+np.sin(2*np.pi*np.cumsum(180+500*(t/d)**2)/SR)*.09)*(t/d)**2
def lacher(d=1.6,n=5):   # nur leises Rumpeln der Tische beim Lachen
    x=np.zeros(int(d*SR));
    for i in range(int(d*9)):a=int(i/9*SR);y=schritt()*.7;x[a:a+len(y)]+=y[:max(0,len(x)-a)]
    return x
def musik(k,aus=(),laut=1,mel=(0,3,7,3,8,7,3,2),ba=(45,45,41,43)):
    def zupf(f,d,g):t=T(d);return sum(np.sin(2*np.pi*f*q*t)/q**1.6 for q in(1,2,3,4))*np.exp(-t*7)*g
    n=0;t0=0
    while t0<k.D-.8:
        r=ba[(n//8)%4];f=440*2**((r-69)/12)
        if not any(a<=t0<b for a,b in aus):
            if n%4==0:t=T(.32);k.add(k.mu,t0,np.sin(2*np.pi*(46*t+7*(1-np.exp(-t*30))))*np.exp(-t*11),.85*laut)
            if n%8==4:k.add(k.mu,t0,bp(no(.2),900,5500)*np.exp(-T(.2)*22),.4*laut)
            if n%2==0:k.add(k.mu,t0,bp(no(.05),6000,12000)*np.exp(-T(.05)*80),.18*laut)
            if n%8 in(0,3,6):t=T(.42);k.add(k.mu,t0,np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*4),.3*laut)
            k.add(k.mu,t0,zupf(440*2**((r+24+mel[n%8]-69)/12),.5,.09),laut)
        n+=1;t0=n*k.B/2
def mische(k,ziel,mu=.42):
    n=int(.4*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*12);ir/=np.sqrt((ir**2).sum());hall=lambda x,g:x+g*fftconvolve(x,ir)[:k.N]
    sp=np.zeros(k.N);du=np.ones(k.N)
    for l in k.J['lines']:
        x,_=sf.read(f"fertig/{l['id']}.wav");k.add(sp,l['s'],x,1.15 if l['who']!='R' else 1.3);du[max(0,int((l['s']-.1)*SR)):int((l['e']+.1)*SR)]=.32
    w=int(.12*SR);du=np.convolve(du,np.ones(w)/w,'same');x=hall(sp,.05)*1.5+hall(k.fx,.18)*(.45+.55*du)*.55+k.mu*mu*du;x*=env(k.N,.005,.7);x=np.tanh(x*1.1)*.85
    sf.write(ziel,np.stack([x,x],1),SR)
