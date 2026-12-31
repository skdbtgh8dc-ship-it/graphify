from klang import *
k=K('out/t2.json');P=k.P;s=lambda i,o=0:P[i]['s']+o;e=lambda i,o=0:P[i]['e']+o
for j in range(3):k.f(j*.35+.03,schlag(),.9-.2*j)
for i in('e1','m1','r2','l1','f1','r3','v1','r4','r6','k1','m2','e2','u1','f2','u2','l2','u3','v2','m3','e3'):k.f(s(i,-.2),wusch())
k.f(s('r4'),wumms(),1.1);k.f(s('r4',.1),bp(no(1.0),60,260)*np.exp(-T(1.0)*3),.5)
for w in P['r5']['words']:k.f(w['s']+.12,stempel())
k.f(P['r6']['words'][-1]['s'],schlag(),.8)
t=s('e2');n=0
while t<s('u1')-.1:k.f(t,tick(n%2),.55);t+=.5;n+=1
for a,b in((s('u1',.3),e('u1')),(s('u2',-.3),e('u2',.1)),(s('u3',-.1),s('u3',1.6))):
    t=a
    while t<b:k.f(t,kreide(.1+.1*rng.random()));t+=.17+.08*rng.random()
k.f(e('m3'),lacher(1.4),.8);k.f(s('e3',-1.1),riser(1.2),.8);k.f(s('e3',-.05),tuer(.8));t=s('e3',.2)
while t<k.D-.3:k.f(t,tropf(),.8);t+=.42
musik(k,[(0,s('e1')),(s('r4',-.3),s('r5')),(s('e2',-.2),s('u1',-.1)),(s('e3',-1.1),s('e3'))]);mische(k,'ton2.wav')
