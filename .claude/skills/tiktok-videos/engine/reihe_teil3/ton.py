from klang import *
k=K('out/t3.json');P=k.P;s=lambda i,o=0:P[i]['s']+o;e=lambda i,o=0:P[i]['e']+o
TUE=e('a1',.12);WAS=TUE+.75;WUR=e('u4',.15);PUF=WUR+.42
for i in('e1','u2','v1','u3','l1','f1','m1','k1','a1','k2','m2','u4','v2','l2','k3','r1','m3','e2'):k.f(s(i,-.2),wusch())
t=s('k1',-.3)
while t<e('a1'):k.f(t,schritt(),1.1);t+=.35
k.f(e('m1',.02),riser(.55),.5);k.f(TUE-.05,tuer(.6),1.2);k.f(TUE+.05,schlag(),.5);k.f(WAS-.1,wusch(.35),2);k.f(WAS+.16,platsch(),1.2);k.f(WAS+.2,wumms(),.6);k.f(WAS+.5,schlag(),.5)
t=WAS+1.3
while t<WUR:k.f(t,tropf(),.45);t+=.31+.12*rng.random()
k.f(s('u4',-.1),riser(e('u4')-s('u4')+.2),.8);k.f(WUR-.05,wusch(.45),3);k.f(PUF,puff(),1.2);k.f(PUF,wumms(),.8)
k.f(PUF+1.45,np.sin(2*np.pi*1250*T(.12))*np.exp(-T(.12)*30),.12);k.f(PUF+1.95,np.sin(2*np.pi*1250*T(.12))*np.exp(-T(.12)*30),.12)   # zweimal Blinzeln
k.f(e('v2'),lacher(.5),.6);k.f(e('l2'),lacher(1.0),.9);k.f(s('r1',-.05),wumms(),1.1);k.f(s('r1',-.05),schlag(),.8)
musik(k,[(s('m1',-.1),s('k1',-.35)),(TUE-.1,s('m2',-.1)),(e('u4'),s('v2',-.1)),(s('a3'),s('e2',-.1))],mel=(0,7,3,8,7,3,2,3));mische(k,'ton2.wav')
