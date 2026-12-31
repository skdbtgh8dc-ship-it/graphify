from klang import *
k=K('out/t5.json');P=k.P;s=lambda i,o=0:P[i]['s']+o;e=lambda i,o=0:P[i]['e']+o
sin=lambda f,t:np.sin(2*np.pi*f*t)
def glas(f=2100,g=.5):t=T(.7);return (sin(f,t)*np.exp(-t*9)+.6*sin(f*1.53,t)*np.exp(-t*14)+.4*sin(f*2.31,t)*np.exp(-t*20))*g
def blech(g=1):t=T(.4);return (lp(no(.4),900)*np.exp(-t*16)+.5*sin(130,t)*np.exp(-t*13)+.25*sin(417,t)*np.exp(-t*18))*g
def quietsch(d=.55):t=T(d);f=520+260*np.sin(np.pi*t/d)+25*np.sin(2*np.pi*31*t);return np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*23*t))*env(len(t),.08,.15)*.09
def schluerf(d=.62):t=T(d);return bp(no(d),900,5200)*(.45+.55*np.abs(np.sin(2*np.pi*(13+9*t)*t)))*env(len(t),.12,.1)*.5
def schraub(d):t=T(d);return (np.abs(np.sin(2*np.pi*19*t))**6*bp(no(d),700,4800)+.2*np.sign(sin(95,t)))*env(len(t),.05,.08)*.12
def papier(d=.5):t=T(d);return bp(no(d),2200,9000)*np.abs(lp(no(d),25)*30).clip(0,1)*env(len(t),.05,.2)*.35
def pling():
    x=np.zeros(int(.8*SR))
    for f,o in((1318,0),(1760,.09),(2093,.18)):t=T(.5);y=sin(f,t)*np.exp(-t*8)*.25;a=int(o*SR);x[a:a+len(y)]+=y
    return x
# Raumton: Werkstatt, ganz leise Vögel aus dem Hof
r_=lp(no(k.D),260);k.f(0,r_/np.abs(r_).max()*.05);t=T(k.D);k.f(0,(sin(100,t)+.4*sin(200,t))*.006)
for z in np.arange(1.2,k.D-2,4.7):
    for q in range(3):d=.09;u=T(d);k.f(z+q*.13+rng.random()*.3,np.sin(2*np.pi*np.cumsum(3100+900*np.sin(u*60+q))/SR)*env(len(u),.02,.04),.018)
for z,d in((e('m1',.05),.35),(s('k4',-.85),.5),(e('m8',.25),.4)):k.f(z,schraub(d),.5)
# kleines Radio: eigene Blasmusik-Polka, blechern und leise
def tuba(m,d):t=T(d);f=440*2**((m-69)/12);return sum(sin(f*q,t)/q**1.3 for q in(1,2,3,4))*env(len(t),.02,.06)*np.exp(-t*3)
def horn(m,d):t=T(d);f=440*2**((m-69)/12);return sum(np.sin(2*np.pi*f*q*t+.1*np.sin(2*np.pi*5.5*t)*q)/q for q in range(1,7))*env(len(t),.03,.05)*.45
B=60/112;mel=[(67,1),(72,.5),(76,.5),(79,1),(76,1),(77,.5),(76,.5),(74,1),(71,1),(67,1),(74,1),(71,.5),(74,.5),(77,1),(74,1),(76,.5),(74,.5),(72,1),(72,2)]
z=0;i=0;bar=0
while z<k.D-.5:
    m,d=mel[i%len(mel)];x=horn(m,d*B*.95);k.add(k.mu,z,x,.5);z+=d*B;i+=1
z=0;H=[48,43,48,43,43,43,48,43,50,43,43,43,48,43]
while z<k.D-.5:
    k.add(k.mu,z,tuba(H[bar%14]-12,.4),.9)
    for n in(60,64,67) if H[bar%14]==48 else(59,62,67):k.add(k.mu,z+B/2*1.0,horn(n,.13),.16)
    z+=B;bar+=1
mu=bp(k.mu,420,3200);mu/=np.abs(mu).max()
# Radio verstummt genau in den peinlichen Pausen
au=np.ones(k.N)
for a,b in((e('k1',.1),s('m1',-.1)),(e('a2'),s('m6',-.3)),(e('r1',.05),s('m9',-.4)),(e('a5'),s('m11',-.1)),(e('m11',.15),k.D)):au[int(a*SR):int(b*SR)]=.0
w=int(.05*SR);au=np.convolve(au,np.ones(w)/w,'same')
# Geräusche
k.f(s('k3',.0),papier(.6),.9);k.f(s('k3',1.3),papier(.4),.8);k.f(e('k3',.35),papier(.3),.4)
for q in range(4):k.f(e('m3',.2)+q*.13,schritt(),.9)
k.f(e('m3',.6),glas(1500,.14));k.f(e('k4',.38),tick(),.12)
for q in range(4):k.f(e('m5',.35)+q*.2,schritt(),1.0)
k.f(e('m5',.98),blech(.5));k.f(e('m5',1.0),quietsch(),1)
for q,g in((1.65,.6),(1.95,.8),(2.25,.6),(2.42,.5)):k.f(e('m5',q),blech(g*.6));k.f(e('m5',q+.06),glas(1700+300*q,.12*g))
k.f(s('a2',-.12),glas(2100,.4));k.f(e('a2',.1),glas(2300,.32));k.f(e('a2',.1),tropf(),.4)
k.f(s('m9',-.8),schluerf(),.9);k.f(e('m9',.25),schluerf(.7),1);k.f(e('a5',.45),schluerf(.75),1.1)
for q in range(9):k.f(s('k8',.85)+q*.13+.03*(q%3),tick(q%2),.2)
k.f(s('r1',-.22),pling(),.6);k.f(s('a4',-.3),tick(),.15)
k.f(e('m11',.25),stempel(),.5);k.f(k.D-.6,schluerf(.5),.45)
sp=np.zeros(k.N);du=np.ones(k.N)
for l in k.J['lines']:
    x,_=sf.read(f"fertig/{l['id']}.wav");k.add(sp,l['s'],x);du[max(0,int((l['s']-.12)*SR)):int((l['e']+.12)*SR)]=.45
w=int(.2*SR);du=np.convolve(du,np.ones(w)/w,'same');n=int(.28*SR);hl=lp(rng.standard_normal(n)*np.exp(-np.arange(n)/SR*17),3500);hl/=np.sqrt((hl**2).sum())
x=(sp+.11*fftconvolve(sp,hl)[:k.N])*1.35+k.fx*.6*(.5+.5*du)+mu*au[:k.N]*.055*du;x*=env(k.N,.02,.25);x=np.tanh(x*1.05)*.88
sf.write('ton2.wav',np.stack([x,np.roll(x,int(.0003*SR))],1),SR)
