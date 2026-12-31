import re,json,numpy as np,soundfile as sf,ast,sys
src=open('q/engine/audio3.py').read();i=src.index("EP2['reihe']=[");ep=ast.literal_eval(src[i+len("EP2['reihe']="):src.index(']\n',i)+1])
c=lambda f:(f-.5)/30
W2=np.mean([c(1762)-.45,c(1784)-1.2,c(1805)-1.9,c(1814)-2.2]);W1=np.mean([c(1047)-.75,c(1069)-1.5])
S=dict(e1=.12,e2=c(88)+.06,e3=c(157)+.08,e4=c(238)+.07,k1=c(319)+.08,a1=c(396)+.08,k2=c(476)+.08,t1=c(568)+.05,v1=c(627)+.08,t4=c(679)+.05,m1=c(736)+.08,u1=c(796)+.08,l1=c(875)+.08,f1=c(960)+.08,w1=W1,k3=W1+2.8,a2=c(1172)+.05,t2=c(1254)+.05,k6=c(1352)+.05,e5=c(1450)+.05,m2=c(1527)+.08,l2=c(1597)+.05,f2=c(1693)+.05,w2=W2,t3=c(1855)+.05,k7=c(1898)+.05,t5=c(1978)+.05,m3=c(2033)+.08,d1=c(2154)+.08,q1=c(2229)+.02)
for k_ in('e5','m3','u1','l2','d1','k2'):S[k_]+=.011
S.update(json.loads(sys.argv[1]) if len(sys.argv)>1 else {})
dur=S['q1']+2.8;ids=[x[0] for x in ep]+['_'];S['_']=dur;L=[]
for n,(id,who,txt,cap,post) in enumerate(ep):
    t=S[id];e=S[ids[n+1]]
    if who=='-':L.append(dict(id=id,who='-',s=t,e=e,end=e,words=[]));continue
    d=e-post-t;sp=txt.split();cp=(cap or txt).split();w=[len(re.sub(r'\W','',q))+1.3+(5.5 if q[-1] in '.!?:' else 1.8 if q[-1]==',' else 0) for q in sp];w[-1]-=5.5 if sp[-1][-1] in '.!?' else 0
    k=np.concatenate([[0],np.cumsum(w)])/sum(w)*d
    if len(cp)!=len(sp):k=np.linspace(0,d,len(cp)+1)
    L.append(dict(id=id,who=who,s=t,e=t+d,end=e,words=[dict(w=q,s=t+k[i],e=t+k[i+1]) for i,q in enumerate(cp)]))
P={l['id']:l for l in L};fr=2313
def z(n,m,o,f):
    v=[w['s'] for w in P[n]['words'] if w['w'].startswith(m)][0]+o;print(f'{n} {m}: Schnitt {v*30:.1f} erwartet ({f-1},{f}]')
z('e3','Marco',-.08,199);z('f1','Feuer',-.06,1008);z('t5','nur',-.1,2000)
for a,b,f in[('m1',.02,786),('m2',.42+.02+.08,1571),('m3',.28,2135),('k6',.1,1410),('k6',.4,1419),('k6',.7,1428)]:print(a,f'{(P[a]["e"]+b)*30:.1f} erwartet ({f-1},{f}]')
x,sr=sf.read('stimme.wav');x=x.mean(1);env=np.zeros(fr)
for l in L:
    if l['who']=='-':continue
    a,b=int(l['s']*sr),int(l['e']*sr);y=x[a:b];g=(.176/np.sqrt(np.mean(y[np.abs(y)>.06]**2)))
    for f in range(int(l['s']*30),min(fr,int(l['e']*30)+1)):
        q=x[int(f/30*sr):int((f+1)/30*sr)]*g;env[f]=min(1,np.sqrt(np.mean(q**2))*4.5)
json.dump(dict(ep='reihe',dur=dur,frames=fr,lines=L,env=[round(float(e),2) for e in env]),open('w/out/reihe.json','w'),ensure_ascii=False);print('dur',dur)
