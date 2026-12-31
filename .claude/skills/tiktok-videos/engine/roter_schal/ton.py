from klang import *
k=K('out/t7.json');P=k.P;s=lambda i,o=0:P[i]['s']+o;e=lambda i,o=0:P[i]['e']+o
X3=e('m3',.15);X4=e('m5',.3);X5=e('h4',.2);X6=e('h4',1.6)-.55;KL=e('m6',.7);TF=e('m6',1.7);ES=e('h6',.35);UM=e('h7',.35);DUR=k.N/SR
hz=lambda m:440*2**((m-69)/12)
def ton(m,d,g):   # weicher Klavierton
    t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*q*(1+.0004*q*q)*t+.3*q)/q**(1.9+.02*(m-60))*np.exp(-t*(1.1+.55*q)*(f/260)**.35) for q in range(1,8));x+=lp(no(d),900)*np.exp(-t*60)*.12;return x*np.minimum(1,t/.006)*env(len(t),.003,.25)*g
def streich(ms,d,g):   # leise Streicherfläche
    t=T(d);x=np.zeros(len(t))
    for m in ms:
        for c in(-.06,.0,.07):x+=sum(np.sin(2*np.pi*hz(m+c)*q*t+q+c*40+.25*np.sin(2*np.pi*4.8*t))/q**1.9 for q in range(1,6))
    return x*env(len(t),min(1.4,d*.4),min(1.6,d*.4))*g/len(ms)
def stueck(a,b,akk,mel,B,g,st):   # Akkorde (Grundton, Töne), Melodie je Halbtakt
    t=a;n=0
    while t<b-.4:
        r,A=akk[n%len(akk)];d=min(4*B,b-t+1.2);k.add(k.mu,t,ton(r,min(5,d+1.5),.34*g))
        for j,o in enumerate((0,1,2,1,0,2,1,2)):
            if t+j*B/2<b:k.add(k.mu,t+j*B/2+.004*rng.random(),ton(A[o%len(A)],2.2,(.13+.03*(j%4==0))*g))
        M=mel[n%len(mel)]
        for j,m in M:
            if t+j*B<b:k.add(k.mu,t+j*B,ton(m,3.4,.27*g))
        if st:k.add(k.mu,t,streich([r+12]+A,min(4*B+1.4,b-t+1.4),.05*st))
        t+=4*B;n+=1
Am=(45,[57,60,64]);F=(41,[57,60,65]);C=(48,[55,60,64]);G=(43,[55,59,62]);Dm=(50,[57,62,65]);Em=(40,[55,59,64])
tr=[[(0,76),(2,74),(3,72)],[(0,72),(2,69)],[(0,67),(2,72),(3,74)],[(0,71)]];he=[[(0,72),(2,76)],[(0,74),(2,79)],[(0,76),(1.5,79),(3,84)],[(0,81),(2,76)]]
stueck(0,s('m3',-.2),[Am,F,C,G],tr,.84,.55,.3);stueck(s('m3',-.1),X4,[F,G,Am,C],he,.84,.6,.6)
stueck(X4+.1,s('f1',-.4),[F,Em,Dm,G],tr,.8,.8,1.0);stueck(s('h4',-.2),X6,[F,G],he,.7,.6,.7)
stueck(X6+.2,KL-.2,[Am,F,C,G],tr,.86,.5,.4);stueck(TF+.1,ES,[F,G,Am,C],he,.8,.7,1.0);stueck(ES,DUR-1.2,[F,G,C,C],he,.7,.95,1.7)
sin=lambda f,t:np.sin(2*np.pi*f*t)
def schnee():n=no(.16);t=T(.16);return bp(n,900,5200)*np.exp(-t*22)*(.6+.4*np.sign(sin(70,t)))
def klopf():t=T(.18);return sin(150,t)*np.exp(-t*32)+.4*lp(no(.18),1200)*np.exp(-t*60)
def stoff(d=.5):t=T(d);return bp(no(d),500,3500)*np.sin(np.pi*t/d)**2*.5
def wagen(d,auf=0):t=T(d);v=(.4+.6*t/d) if auf else (1-.6*t/d);return (lp(no(d),260)*.9+.3*sin(1,np.cumsum(46+22*v)/SR)+.15*sin(1,np.cumsum(92+44*v)/SR))*env(len(t),.4,.5)*v
def knarz():t=T(.7);return bp(no(.7),300,1400)*np.abs(np.sin(2*np.pi*(9*t+6*t*t)))**6*env(len(t),.05,.2)
d=X6;w=bp(no(d),180,700);w*=(.6+.4*np.sin(2*np.pi*.13*T(d)));k.f(0,w*env(len(w),.3,.6),.14)
z=.1
while z<e('m1',.9):k.f(z,schnee(),.5);z+=.36
z=X4
while z<X4+1.3:k.f(z,schnee(),.45);z+=.34
k.f(s('m3',.1),stoff(.7),.7);k.f(X3+.28,bp(no(.12),1200,6000)*np.exp(-T(.12)*28),.7)
for i in range(12):k.f(s('h3',.0)+i*.25,bp(no(.012),3000,9000)*np.exp(-T(.012)*300),.35)
k.f(s('f1',-.9),wagen(1.3),.7);k.f(s('f1',.02),klopf(),.5);k.f(X5,wagen(1.6,1),.9)
for i in range(3):k.f(KL+i*.24,klopf(),1.2)
k.f(TF-.05,knarz(),.6);w=bp(no(1.4),250,1200);k.f(TF,w*env(len(w),.2,.9),.25);k.f(UM,stoff(.8),.6)
for i in range(int((DUR-X6)*3)):
    k.f(X6+.4+i/3*.97+.1*rng.random(),bp(no(.02),1500,7000)*np.exp(-T(.02)*200),.07)
k.mu/=np.abs(k.mu).max()/.8;pass
_n=int(1.4*SR);ir=rng.standard_normal(_n)*np.exp(-np.arange(_n)/SR*3.6);ir=lp(ir,3800);ir/=np.sqrt((ir**2).sum());k.mu=k.mu+.3*fftconvolve(k.mu,ir)[:k.N]
sp=np.zeros(k.N);du=np.ones(k.N)
for l in k.J['lines']:x,_=sf.read(f"fertig/{l['id']}.wav");k.add(sp,l['s'],x);du[max(0,int((l['s']-.15)*SR)):int((l['e']+.15)*SR)]=.5
w=int(.3*SR);du=np.convolve(du,np.ones(w)/w,'same');hl=ir[:int(.4*SR)]
x=(sp+.06*fftconvolve(sp,hl)[:k.N])*1.35+k.fx*.55*(.5+.5*du)+k.mu*.42*du;x*=env(k.N,.02,.3);x=np.tanh(x*1.05)*.88
sf.write('ton2.wav',np.stack([x,np.roll(x,int(.0003*SR))],1),SR)
