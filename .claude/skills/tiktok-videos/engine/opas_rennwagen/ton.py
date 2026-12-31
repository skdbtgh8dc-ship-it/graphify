from klang import *
k=K('out/t6.json');P=k.P;s=lambda i,o=0:P[i]['s']+o;e=lambda i,o=0:P[i]['e']+o;X=e('l13',.35);SC=X+3.45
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
# Anspannung am Schrottplatz: tiefer Puls
def puls(m):t=T(.5);return (np.sin(2*np.pi*hz(m)*t)+.4*np.sin(4*np.pi*hz(m)*t))*np.exp(-t*7)*.5
z=0
while z<e('s3'):k.add(k.mu,z,puls([33,33,29,28][int(z/2.4)%4]),1);z+=.3
k.add(k.mu,0,streich([45,52,57],e('s3',.8),.06))
stueck(s('l4',-.4),e('o3',.4),[Am,F,C,G],tr,.72,.8,.5);stueck(e('o3',.5),e('l6',.3),[F,G,C,C],he,.66,.85,.9)
stueck(e('l6',.4),e('n2'),[Am,F,C,G],tr,.5,.55,.3);stueck(e('n2',.1),e('l10',.6),[F,Em,Dm,G],tr,.86,.8,.9)
stueck(e('l10',.75),s('m2',-.1),[F,G,Am,C],he,.6,1.0,1.8);stueck(s('m2'),s('l12',-.2),[Am,F],tr,.6,.55,.4)
k.add(k.mu,s('l12',-.3),streich([45,52,57,60],X-s('l12',-.3),.085))
def herz():t=T(.3);return np.sin(2*np.pi*(52*t+3*np.exp(-t*40)))*np.exp(-t*15)
z=s('l12')
while z<X+3.2:
    k.f(z,herz(),.9);k.f(z+.2,herz(),.6);z+=.86
sin=lambda f,t:np.sin(2*np.pi*f*t)
def blech(g=1):t=T(.5);return (lp(no(.5),900)*np.exp(-t*14)+.5*sin(130,t)*np.exp(-t*11)+.3*sin(417,t)*np.exp(-t*15))*g
def hydr(d):t=T(d);return (lp(no(d),500)*.5+.12*np.sign(sin(62,t))+.06*sin(310+40*t,t))*env(len(t),.2,.3)
def ratsche(d):
    x=np.zeros(int(d*SR)+2000)
    for a in np.arange(0,d-.03,.055):y=bp(no(.02),2500,8000)*np.exp(-T(.02)*220);i=int(a*SR);x[i:i+len(y)]+=y
    return x
def anlasser(d):   # Motor dreht, springt aber nicht an
    t=T(d);f=9.5-2.2*t/d;ph=np.cumsum(f)/SR;a=.35+.65*np.abs(np.sin(np.pi*ph))**1.6;return ((np.sign(sin(1,0*t+np.cumsum(88*a)/SR))*.16+bp(no(d),180,1500)*.55+.3*np.sin(2*np.pi*np.cumsum(240+130*a)/SR))*a)*env(len(t),.03,.12)
def klick():t=T(.06);return bp(no(.06),1200,6000)*np.exp(-t*90)+.6*sin(190,t)*np.exp(-t*60)
def papier(d=.5):t=T(d);return bp(no(d),2200,9000)*np.abs(lp(no(d),25)*30).clip(0,1)*env(len(t),.05,.2)*.35
k.f(0,hydr(e('l1',-.3)),.55);k.f(e('l1',-.3),blech(.7));k.f(s('l3',-.2),papier(.4),.6)
for a,b in((0,e('s3',.9)),(e('o3',.45),e('l6',.4))):d=b-a;w=lp(no(d),380);k.f(a,w*env(len(w),.2,.4),.13)
for i in range(5):k.f(.0+i*.15,schritt(),1.1)
k.f(s('o2',-.4),blech(.25));k.f(s('o2',.25),papier(.5),.7);k.f(e('o3',.5),stempel(),.9);k.f(e('l7',.25),ratsche(.9),.5)
for a in(e('l6',.45),e('l7',1.25),e('l10',.75)):k.f(a-.35,wusch(.7),.8)
k.f(e('n2',.2),ratsche(.4),.3);k.f(s('l9',.6),papier(.6),.9);k.f(s('l11',.1),blech(.12));k.f(s('l12',-.5),blech(.6))
k.f(X+.42,klick(),1.3);k.f(X+.55,anlasser(.75),1.0);k.f(X+1.5,anlasser(.8),1.05);k.f(X+2.5,anlasser(.92),1.15);k.f(SC,wumms(),1.0)
k.mu/=np.abs(k.mu).max()/.8;k.mu[int(X*SR):]*=0
_n=int(1.4*SR);ir=rng.standard_normal(_n)*np.exp(-np.arange(_n)/SR*3.6);ir=lp(ir,3800);ir/=np.sqrt((ir**2).sum());k.mu=k.mu+.3*fftconvolve(k.mu,ir)[:k.N]
sp=np.zeros(k.N);du=np.ones(k.N)
for l in k.J['lines']:x,_=sf.read(f"fertig/{l['id']}.wav");k.add(sp,l['s'],x);du[max(0,int((l['s']-.15)*SR)):int((l['e']+.15)*SR)]=.5
w=int(.3*SR);du=np.convolve(du,np.ones(w)/w,'same');hl=ir[:int(.4*SR)]
x=(sp+.06*fftconvolve(sp,hl)[:k.N])*1.35+k.fx*.55*(.5+.5*du)+k.mu*.42*du;x*=env(k.N,.02,.3);x=np.tanh(x*1.05)*.88
sf.write('ton2.wav',np.stack([x,np.roll(x,int(.0003*SR))],1),SR)
