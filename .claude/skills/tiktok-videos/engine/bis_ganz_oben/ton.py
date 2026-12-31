from klang import *
k=K('out/t4.json');P=k.P;s=lambda i,o=0:P[i]['s']+o;e=lambda i,o=0:P[i]['e']+o
F1=s('p1',-.8);F2=s('p4',-.8);F3=s('j5',-1.0);ZU=e('s5',.35);ZE=ZU+1.55;UM=e('s6',.35)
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
trau=[[(0,76),(2,74),(3,72)],[(0,72),(2,69)],[(0,67),(2,72),(3,74)],[(0,71)]]
hell=[[(0,76),(1,79),(2,76)],[(0,74),(2,71)],[(0,72),(1,76),(2,72)],[(0,69),(2,72)]]
stueck(.0,F1-.1,[Am,F,Dm,Em],trau,.86,.8,.6);stueck(F1,F2-.2,[C,G,Am,F],hell,.72,.95,.35);stueck(F2,s('j4',.8),[C,G,Am,F],hell,.6,.7,0)
stueck(s('p6',-.2),F3-.1,[F,Em],[[(0,72)],[(0,71),(2,67)]],.86,.8,.7);stueck(F3+.3,ZU-.5,[Am,F,Dm,Em],trau,.9,.8,.8)
stueck(ZE+.15,k.D,[F,G,C,Am,F,G,C,C],[[(0,72),(2,76)],[(0,74),(2,79)],[(0,76),(1.5,79),(3,84)],[(0,81),(2,76)],[(0,77),(2,81)],[(0,79),(2,83)],[(0,84)],[(0,76)]],.8,1.0,1.7)
for a,b in((0,F1),(F3,k.D)):   # Wind
    d=b-a;w=lp(no(d),420)-lp(no(d),120);t=T(d);w*=(.6+.4*np.sin(t*.7)+.2*np.sin(t*1.9));k.f(a,w*env(len(w),.4,.8),.22)
def reiss(d):   # Reißverschluss
    x=np.zeros(int((d+.1)*SR));n=int(d*62)
    for i in range(n):
        q=i/n;a=int(d*SR*(q+.12*np.sin(q*6.28)/6.28));y=bp(no(.012),1500+2600*q,7000+2000*q)*np.exp(-T(.012)*260);x[a:a+len(y)]+=y
    return x
k.f(s('p2',.1),reiss(1.6),.9);k.f(ZU,reiss(1.5),2.2)
for i in range(9):k.f(s('p4',-.2)+i*.2,schritt(),.7)
k.f(s('j4',.92),lp(no(.16),1600)*np.exp(-T(.16)*28),1.0)
for i in range(7):k.f(e('p6',.1)+i*.36,schritt(),.55)
for t0 in(F1,F2,F3):k.f(t0-.45,wusch(.9),.5)
def schluchz(g):d=.34;t=T(d);return (bp(no(d),700,3600)*np.sin(np.pi*np.minimum(1,t/d))**2*(1+.5*np.sin(2*np.pi*11*t)))*g   # zittriges Einatmen
for t0,g in((ZE+.35,.3),(ZE+.62,.24),(s('j9',-.45),.28),(UM+.9,.22),(UM+1.2,.2)):k.f(t0,schluchz(g))
k.mu/=np.abs(k.mu).max()/.8
_n=int(1.6*SR);ir=rng.standard_normal(_n)*np.exp(-np.arange(_n)/SR*3.2);ir=lp(ir,3800);ir/=np.sqrt((ir**2).sum());k.mu=k.mu+.38*fftconvolve(k.mu,ir)[:k.N]
sp=np.zeros(k.N);du=np.ones(k.N)
for l in k.J['lines']:x,_=sf.read(f"fertig/{l['id']}.wav");k.add(sp,l['s'],x);du[max(0,int((l['s']-.15)*SR)):int((l['e']+.15)*SR)]=.5
w=int(.3*SR);du=np.convolve(du,np.ones(w)/w,'same');hl=ir[:int(.5*SR)]
x=(sp+.05*fftconvolve(sp,hl)[:k.N])*1.35+k.fx*.55*(.5+.5*du)+k.mu*.3*du;x*=env(k.N,.02,1.4);x=np.tanh(x*1.05)*.88
sf.write('ton2.wav',np.stack([x,np.roll(x,int(.0003*SR))],1),SR)
