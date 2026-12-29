# Pogo-Stick: Ton mit festen Zeiten (Sprungplan steht hier und geht als "J" in die JSON-Datei)
import sys
s=open('audio3.py').read();s=s[:s.rindex("for e in _a or")];exec(s)
FOLGE='pogo'
W3['pogo']={'I':(5,1.02,1.08,1.12),'F':(9,.94,1.08,1.05),'E':(8,1,1,1)}
#      Landung vorher, Landung nachher, Höhe
J=[(-.85,.45,1.2),(.45,1.75,2),(1.75,4.15,4),(4.15,6.5,8),(6.5,10.3,16),(10.3,15.5,32),(15.5,22.6,60),(22.6,31.75,100),(31.75,44.7,200)]
Z=[('p1','I',.12,'Achtundvierzig! Und neunundvierzig!'),('p2','F',2.15,'Stopp! Das ist viel zu hoch!'),('p3','I',4.5,'Ich mach doch gar nichts!'),('p4','F',6.55,'Pass auf den Storch auf!'),
('p5','I',19.5,'Ich spüre meine Hände nicht mehr!'),('p6','I',23.0,'Nein, nein, nein! Er verbiegt sich!'),('p7','I',30.1,'Bitte halt! Bitte halt!'),('p8','I',34.9,'Ich will hier runter!')]
D=45.0;n=int(D*SR);tt=np.arange(n)/SR;vo=np.zeros(n);fx=np.zeros(n);L=[]
for i,w,t,x in Z:
    a=say(w,x);d=len(a)/SR;add(vo,a,t);sp=x.split();c=np.linspace(0,d,len(sp)+1);L.append(dict(id=i,who=w,s=t,e=t+d,end=t+d,words=[dict(w=q,s=t+c[k],e=t+c[k+1]) for k,q in enumerate(sp)]));print(i,t,round(t+d,2))
# Wind folgt dem Tempo, oben fast still
v=np.zeros(n);H=np.zeros(n)
for a,b,h_ in J:
    m=(tt>=a)&(tt<b);k=(tt[m]-a)/(b-a);v[m]=np.abs(1-2*k)*4*h_/(b-a);H[m]=4*h_*k*(1-k)
w1=lp(rng.uniform(-1,1,n),9);w2=lp(rng.uniform(-1,1,n),45)
g=np.clip(v/62,0,1)
fx+=(w1*.9*g**1.5+w2*2.6*g**1.2)*(1+.25*np.sin(2*np.pi*.9*tt)*np.sin(2*np.pi*2.3*tt))*.62
fx+=(lp(rng.uniform(-1,1,n),30))*.05*np.clip(H/60,0,1)                      # Höhenrauschen
vg=lp(rng.uniform(-1,1,n),3)*0
def feder(q):                                                              # Metallfeder: Zusammendrücken, Abschuss
    d=.75;t=t_(d);f=(210-16*q)*(1+1.4*np.exp(-9*t))*(1+.10*np.sin(2*np.pi*15*t)*np.exp(-3*t));p=2*np.pi*np.cumsum(f)/SR
    return (np.sin(p)+.45*np.sin(2.76*p)+.25*np.sin(5.4*p))*np.exp(-5.5*t)*.5
for i,(a,b,h_) in enumerate(J[1:]):
    s_=min(1,.35+.1*i);add(fx,feder(i),a-.02,.34);add(fx,S('hit2'),a-.05,.25+.5*s_);add(fx,S('whoosh'),a+.05,.3*s_)
    if i>=4:
        add(fx,S('boom'),a-.05,.4+.08*i)
        for k in range(14): t=t_(.09);add(fx,lp(noise(.09),4)*np.exp(-45*t),a+.05+rng.random()*.9,.35*rng.random()+.1)       # Steinchen
def vogel(f0,f1,d,r_): t=t_(d);f=f0+(f1-f0)*t/d;p=np.cumsum(f)/SR;return lp(((p%1)*2-1)*np.sin(np.pi*t/d)**.6,3)*(1+.3*np.sin(2*np.pi*r_*t))*.5
for k in range(9): add(fx,lp(noise(.03),2)*np.exp(-120*t_(.03)),7.35+k*.075,.7)                                              # Storch klappert
for a,q in((26.3,.5),(26.75,.8),(27.05,.6),(27.5,1),(27.8,.7),(28.3,.4)): add(fx,vogel(430,560,.16,28),a,.16*q);add(fx,vogel(560,390,.22,30),a+.16,.16*q)
add(fx,S('knarz'),22.75,.5);add(fx,S('knarz'),23.9,.35);add(fx,S('knarz'),31.9,.55);add(fx,S('riser2'),36.9,.0) if 0 else None
t=t_(1.1);add(fx,(sum(a*np.sin(2*np.pi*f*t)*np.exp(-d_*t) for f,a,d_ in((1320,.5,5),(2210,.4,7),(3480,.3,9),(5100,.2,12)))+noise(1.1)*np.exp(-60*t)),38.45,.42)
for a in(38.9,39.25,39.7): t=t_(.5);add(fx,np.sin(2*np.pi*(1700*t+300*np.sin(2*np.pi*9*t)/30))*np.exp(-9*t),a,.09)
for i,a in enumerate((36.6,37.3,38.0)): add(fx,S('heart'),a,.3)
for i in range(6): add(fx,S('heart'),40.6+i*.62,.3)
r=np.clip((tt-41)/3.6,0,1);fx+=np.sin(2*np.pi*(95*tt+16*np.clip(tt-41,0,4)**2))*.09*r**2
mu=sum(a*np.sin(2*np.pi*f*tt+np.sin(2*np.pi*.1*tt+f)) for f,a in((49,.5),(73.5,.3),(98,.2)))*.09*np.clip((tt-10)/8,0,1)*(.35+.65*np.clip(H/200,0,1))
duck=1-.5*np.clip(np.convolve(np.abs(vo),np.ones(6000)/6000,'same')/.06,0,1)
m=np.tanh((vo+(mu+fx)*duck)*.95);m[tt>44.72]*=np.exp(-(tt[tt>44.72]-44.72)*200)
sf.write('out/pogo_vo.wav',np.stack([vo,vo],1),SR);sf.write('out/pogo.wav',np.stack([m,m],1),SR)
fr=int(D*30);env=[round(min(1,4.5*float(np.sqrt(np.mean(vo[int(i/30*SR):int((i+1)/30*SR)]**2)))),2) for i in range(fr)]
json.dump(dict(ep='pogo',dur=D,frames=fr,lines=L,env=env,J=J),open('out/pogo.json','w'),ensure_ascii=False)
