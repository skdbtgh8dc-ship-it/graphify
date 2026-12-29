import sys
src=open('audio.py').read().replace("for e in sys.argv[1:] or EP: build(e)",""); exec(src)
V.update({'H':('high',0,.93,.95),'D':('emo',4,.92,1.06),'M':('ker',0,.92,1.07),'K':('ker',0,.9,.96),'C':('emo',4,.9,.86)})
_S=S
def S(n):
    if n=='step': t=t_(.16); return (lp(noise(.16),25)*2.2*np.exp(-28*t)+np.sin(2*np.pi*70*t)*np.exp(-35*t)*.8)
    if n=='bell':
        t=t_(2.6); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-d*t) for f,a,d in((620,.5,1.6),(1240,.35,2.2),(1870,.3,3),(2590,.2,4),(3350,.15,6)))*.7
    if n=='hbell': t=t_(.5); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-d*t) for f,a,d in((2100,.5,8),(4300,.3,11),(5900,.2,15)))*.8
    if n=='church':
        t=t_(4); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-d*t) for f,a,d in((110,.6,.8),(220,.5,1),(264,.4,1.2),(330,.3,1.6),(440,.35,2)))*.9
    if n=='screech': t=t_(1.3); x=saw(1,1.3)*0; f=900+500*np.sin(2*np.pi*11*t)-500*t; ph=np.cumsum(f)/SR; return (((ph%1)*2-1)*.4+noise(1.3)*.5)*np.exp(-2*t)*np.minimum(1,t*30)*.8
    if n=='hit': t=t_(2.2); return np.sin(2*np.pi*(33*t+7*(1-np.exp(-9*t))))*np.exp(-2*t)+lp(noise(2.2),60)*2.5*np.exp(-3*t)
    if n=='wood': t=t_(.35); return (np.sin(2*np.pi*95*t)*np.exp(-20*t)+lp(noise(.35),14)*np.exp(-24*t))*.9
    if n=='beep': t=t_(.12); return np.sin(2*np.pi*1480*t)*np.minimum(1,(.12-t)*60)*.35
    if n=='jingle': return np.concatenate([pluck(f,.13,9) for f in(784,988,1175,1568)])*.6
    if n=='print': t=t_(1.1); return noise(1.1)*(np.sin(2*np.pi*31*t)>.1)*.22*(np.sin(2*np.pi*3*t)>-.7)
    if n=='notif': return np.concatenate([pluck(1046,.12,12),pluck(1396,.5,7)])*.8
    if n=='err': t=t_(.5); return np.sign(np.sin(2*np.pi*155*t))*.18*np.minimum(1,(.5-t)*30)
    if n=='riser': t=t_(2.2); return (lp(noise(2.2),5)*.5+np.sin(2*np.pi*(120*t+110*t*t))*.25)*(t/2.2)**2
    if n=='heart': return np.concatenate([S('thud')[:int(.18*SR)],np.zeros(int(.1*SR)),S('thud')*.7])*.9
    return _S(n)
EP2={
'aufhocker':[
('h1','H','Wenn du nachts Schritte hinter dir hörst, bist du in Sicherheit.',None,.35),
('h2','H','Erst wenn sie aufhören, sitzt er schon auf dir.',None,.7),
('h3','H','In Deutschland nennt man ihn: den Aufhocker.',None,1.0),
('h4','H','Ich bin in den Ferien bei Oma Lisbeth, in einem Dorf bei Hildesheim.',None,.3),
('h5','H','Neben ihrer Tür hängt eine kleine Glocke. Nimm sie mit, sagt Oma, wenn es dunkel wird.',None,.5),
('h6','H','Vor langer Zeit, erzählt sie, stahl ein Junge nachts Äpfel.',None,.3),
('h7','H','Auf dem Heimweg hörte er Schritte. Und dann: nichts mehr.',None,.6),
('h8','H','Etwas sprang ihm auf den Rücken. Und mit jedem Schritt wurde es schwerer.',None,.2),
('h9','H','Zehn Kilo. Fünfzig. Hundert.','10 Kilo. 50. 100.',.5),
('h10','H','Erst als die Kirchenglocke läutete, ließ es ihn los. Seine Haare waren weiß.',None,.8),
('h11','H','Gestern kam ich zu spät vom See zurück. Der Weg führt durch den Wald.',None,.5),
('h12','H','Dann hörte ich sie. Schritte. Direkt hinter mir.',None,.6),
('h13','H','Gut, dachte ich. Solange ich sie höre, bin ich sicher.',None,1.0),
('h14','H','Dann hörten sie auf.',None,1.6),
('h15','H','Mein Rucksack wurde schwer. Aber ich hatte gar keinen Rucksack dabei.',None,.9),
('h16','H','Lange Finger legten sich auf meine Schultern. Meine Knie gaben nach.',None,.4),
('h17','H','Ich griff in meine Tasche. Die Glocke!',None,.3),
('h18','H','Ich läutete, so fest ich konnte.',None,1.5),
('h19','H','Oma stand an der Tür. Aber sie schaute nicht mich an. Sie schaute auf den Boden.',None,.4),
('h20','H','Da waren nur meine Fußspuren. Aber viel zu tief.',None,1.0),
('h21','H','Jetzt liege ich im Bett. Und über mir, auf dem Dachboden, höre ich Schritte.',None,.7),
('h22','H','Zum Glück.',None,2.0),
('h23','H','Moment. Sie haben aufgehört.',None,2.6)],
'pfand':[
('p1','M','Zweitausendfünfhundert Euro?!','2.500 Euro?!',.25),
('p2','D','Für zehn Flaschen?','Für 10 Flaschen?',.35),
('p3','M','Drück auf den Knopf! Schnell!',None,1.5),
('p4','D','Das ist doch bestimmt ein Fehler.',None,.25),
('p5','M','Na und? Ab zur Kasse! Das ist unser Glückstag!',None,2.4),
('p6','K','Ihren Bon, bitte.',None,.9),
('p7','K','Zweitausend ... Moment mal.','2.000 ... Moment mal.',.5),
('p7b','D','Stimmt was nicht?',None,.4),
('p8','K','Chef! Kommst du mal kurz?',None,1.7),
('p9','C','Wo habt ihr den her?',None,.35),
('p10','D','Aus dem Automaten! Ehrlich!',None,.4),
('p11','C','Unmöglich. Der Automat ist seit gestern kaputt.',None,1.3),
('p12','M','Aber ... er hat doch gedruckt!',None,.5),
('p13','C','Das ist Betrug. Ich rufe jetzt die Polizei.',None,.6),
('p13b','M','Bitte nicht! Wir haben nichts gemacht!',None,.6),
('p14','D','Oh nein. Mama ...',None,2.2),
('p15','K','Chef? Der Automat geht gerade an.',None,1.9),
('p16','M','Leon ... woher kennt der deinen Namen?',None,1.9),
('q1','-',6.2,None,0),('q2','-',4.2,None,0)]}
SFX2={'aufhocker':[('h1',0,'hit')]+[('h1',.6+i*.62,'step') for i in range(6)]+[('h2',.0,'step'),('h2',.6,'step'),('h2',2.2,'hit'),('h3',1.9,'hit'),('h5',1.0,'hbell'),('h6',-.1,'whoosh'),('h6',2.6,'pop'),('h7',.9,'step'),('h7',1.4,'step'),('h7',1.9,'step'),('h8',.25,'thud'),('h9',0,'thud'),('h9',.9,'thud'),('h9',1.7,'hit'),('h10',.8,'church'),('h10',2.8,'church'),('h11',0,'whoosh')]+[('h12',1.3+i*.55,'step') for i in range(4)]+[('h13',i*.55,'step') for i in range(7)]+[('h14',1.25,'heart'),('h14',2.15,'heart'),('h15',.0,'thud'),('h15',2.3,'hit'),('h16',.2,'riser'),('h16',2.9,'thud'),('h17',1.4,'pop')]+[('h18',.1+i*.27,'hbell') for i in range(12)]+[('h18',1.9,'screech'),('h19',0,'whoosh'),('h20',1.9,'hit')]+[('h21',2.4+i*.6,'wood') for i in range(5)]+[('h22',.0,'wood'),('h22',.65,'wood'),('h22',1.3,'wood'),('h23',1.7,'heart'),('h23',2.5,'heart'),('h23',3.2,'hit')],
'pfand':[('p1',0,'jingle'),('p1',.5,'beep'),('p3',0,'whoosh'),('p3',2.35,'beep'),('p3',2.55,'print'),('p4',0,'whoosh'),('p5',0,'whoosh')]+[('p5',2.2+i*.42,'step') for i in range(6)]+[('p6',.9,'whoosh'),('p7',.1,'beep'),('p7',.9,'err'),('p8',.0,'whoosh')]+[('p8',1.6+i*.4,'step') for i in range(4)]+[('p9',0,'hit'),('p10',0,'whoosh'),('p11',1.6,'hit'),('p12',0,'whoosh'),('p13',0,'whoosh'),('p13',1.4,'heart'),('p13',2.4,'heart'),('p14',-.35,'notif'),('p14',1.2,'heart'),('p15',.5,'jingle'),('p15',1.6,'whoosh'),('p15',1.9,'print'),('p15',2.9,'hit'),('p16',.4,'heart'),('p16',1.4,'heart'),('p16',2.0,'riser'),('q1',0,'hit'),('q1',.5,'pop'),('q1',1.0,'pop'),('q2',0,'whoosh'),('q2',1.0,'pop')]}
def drone(n,f,lv):
    t=np.arange(n)/SR; lfo=.7+.3*np.sin(2*np.pi*.07*t)
    x=sum(np.sin(2*np.pi*f*k*t+.6*np.sin(2*np.pi*.11*k*t))/k for k in(1,1.5,2,2.997,4))*lfo
    w=lp(rng.uniform(-1,1,n),40)*(1+.8*np.sin(2*np.pi*.13*t))*1.6
    return (x*.16+w*.35)*lv
def melody(b,P,ids,root):                                  # leise Spieluhr
    seq=[0,3,7,8,7,3,2,-1]
    for a,z in ids:
        t=P[a]['s'];k=0
        while t<P[z]['end']-.3: add(b,pluck(root*2**(seq[k%8]/12),1.1,3.2),t,.10); t+=.62;k+=1
def build2(ep):
    t=.12; Ls=[]; segs=[]
    for id,who,txt,cap,post in EP2[ep]:
        if who=='-': Ls.append(dict(id=id,who='-',s=t,e=t+txt,end=t+txt,words=[])); t+=txt; continue
        x=say(who,txt); d=len(x)/SR; sp=txt.split(); cp=(cap or txt).split()
        w=[len(re.sub(r'\W','',q))+1.3+(5.5 if q[-1] in '.!?:' else 1.8 if q[-1]==',' else 0) for q in sp]; w[-1]-=5.5 if sp[-1][-1] in '.!?' else 0
        c=np.concatenate([[0],np.cumsum(w)])/sum(w)*d
        if len(cp)!=len(sp): c=np.linspace(0,d,len(cp)+1)
        Ls.append(dict(id=id,who=who,s=t,e=t+d,end=t+d+post,words=[dict(w=q,s=t+c[i],e=t+c[i+1]) for i,q in enumerate(cp)])); segs.append((t,x)); t+=d+post
    dur=t; n=int(dur*SR); vo=np.zeros(n); P={l['id']:l for l in Ls}
    for s,x in segs: add(vo,x,s)
    fx=np.zeros(n)
    for id,o,nm in SFX2[ep]: add(fx,S(nm),P[id]['s']+o,.36)
    tt=np.arange(n)/SR; mu=np.zeros(n)
    if ep=='aufhocker':
        mu=drone(n,49,.62); melody(mu,P,[('h3','h5'),('h6','h10'),('h19','h21')],392)
        for a,z in((P['h14']['e'],P['h15']['s']),(P['h23']['s']-.9,P['h23']['e']+.4)): mu*=1-np.clip(np.minimum((tt-a)*6,(z-tt)*6),0,1)*.93   # Stille
    else:
        hum=np.sin(2*np.pi*100*tt)*.012+lp(rng.uniform(-1,1,n),9)*.03; dr=drone(n,55,.75)*np.clip((tt-P['p7']['s'])/3,0,1)
        k=0;q=0.
        while q<P['p7']['s']: add(mu,pluck(147*2**([0,7,3,7,5,8,3,7][k%8]/12),.2,16),q,.2); q+=.27;k+=1
        mu=mu+hum+dr
    duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(6000)/6000,'same')/.06,0,1)
    m=np.tanh((vo+mu*duck*.75+fx)*.9)
    sf.write(f'out/{ep}_vo.wav',np.stack([vo,vo],1),SR); sf.write(f'out/{ep}.wav',np.stack([m,m],1),SR)
    fr=int(dur*30); env=[float(np.sqrt(np.mean(vo[int(i/30*SR):int((i+1)/30*SR)]**2))) for i in range(fr)]
    json.dump(dict(ep=ep,dur=dur,frames=fr,lines=Ls,env=[round(min(1,e*4.5),2) for e in env]),open(f'out/{ep}.json','w'),ensure_ascii=False)
    print(ep,round(dur,1),fr); print(' '.join(f"{l['id']}:{l['s']:.1f}-{l['e']:.1f}" for l in Ls))
for e in sys.argv[1:] or EP2: build2(e)
