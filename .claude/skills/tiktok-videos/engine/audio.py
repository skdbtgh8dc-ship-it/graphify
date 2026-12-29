# Vertonung + Musik + SFX -> out/<ep>.wav, out/<ep>.json (Timeline mit Wort-Timings)
from piper import PiperVoice,SynthesisConfig
import numpy as np,soundfile as sf,json,sys,re
SR=44100; rng=np.random.default_rng(3)
M='models/vits-piper-de_DE-'
def tts(n,f): return PiperVoice.load(M+n+'/'+f)
T={'high':tts('thorsten-high','de_DE-thorsten-high.onnx'),'emo':tts('thorsten_emotional-medium','de_DE-thorsten_emotional-medium.onnx'),'ker':tts('kerstin-low','de_DE-kerstin-low.onnx')}
# who: (model, sid, speed, pitch)
V={'N':('high',0,1.0,1.0),'R':('emo',0,1.0,1.13),'RA':('emo',1,1.0,1.13),'F':('ker',0,1.0,.93),'B':('emo',4,1.1,.86),
   'M':('emo',4,1.0,1.10),'A':('emo',0,1.0,1.22),'I':('ker',0,.95,1.06),'T':('emo',1,.95,.92),'P':('ker',0,.92,.92)}
def say(who,txt):
    m,sid,sp,p=V[who]
    c=list(T[m].synthesize(txt,SynthesisConfig(speaker_id=sid if m=='emo' else None,length_scale=p/sp))); x=np.concatenate([q.audio_float_array for q in c]).astype(float)
    r=c[0].sample_rate*p/SR; x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
    e=np.convolve(np.abs(x),np.ones(400)/400,'same'); i=np.where(e>.012)[0]; x=x[max(0,i[0]-300):i[-1]+900]
    x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2))/.16
    return np.tanh(x)*.95
# (id, who, gesprochen, untertitel|None, pause danach)  who '-' = Pause/Drop mit Dauer
EP={
'klasse':[
('s1','N','Vierte Stunde, Mathe. Herr Schneider hat jetzt schon keine Lust mehr.',None,.15),
('s2','N','Hinten sitzen Mehmet, Ali, Amira und Luka.',None,.2),
('s3','N','Und am Ende ist die Papierkugel sein kleinstes Problem!',None,.2),
('a1','M','Pass auf, Bruder. Drei Punkte!',None,.25),
('a2','N','Versuch eins.',None,1.3),
('a3','T','Wer war das?',None,.3),
('a4','N','Niemand. Natürlich.',None,.6),
('b1','N','Versuch zwei.',None,1.5),
('b2','T','Ali! Was machst du da?',None,.35),
('b3','M','Ich heiße nicht Ali.',None,.35),
('b4','T','Ja, ist doch alles das Gleiche.',None,.5),
('b5','M','Ich heiße Mehmet!',None,.3),
('b6','T','Sag ich doch. Alles das Gleiche.',None,.6),
('b7','A','Äh, Ali bin ich.',None,.4),
('b8','T','Du bist doch Hassan!',None,.8),
('c1','N','Ehrlich: Wurde dein Name auch schon mal falsch gesagt? Schreib es in die Kommentare!',None,.3),
('c2','N','Dann hat Amira eine Idee.',None,.4),
('drop','-',9.4,None,0),
('d1','T','Ruhe! Alle zum Direktor!',None,.4),
('d2','I','Alles klar, Herr Schröder!',None,.4),
('d3','T','Ich heiße Schneider!',None,.7),
('d4','M','Ist doch alles das Gleiche.',None,1.1),
('d5','N','Eins zu null für die letzte Reihe.',None,.5),
('d6','P','Herr Schuster? Kommen Sie mal bitte?',None,.6),
('d7','T','Schneider!',None,2.6)],
'einkauf':[
('a1','N','Ronny trägt den kompletten Einkauf auf einmal hoch.',None,.12),
('a2','N','Siebzehn Tüten. Fünfter Stock. Aufzug kaputt.','17 Tüten. Fünfter Stock. Aufzug kaputt.',.12),
('a3','N','Und am Ende sind die Tüten sein kleinstes Problem!',None,.15),
('a4','R','Zweimal laufen ist für Anfänger!',None,.25),
('b1','N','Versuch eins. Ronny hebt an.',None,.9),
('b2','N','Die Tüte nicht.',None,.35),
('b2b','N','Nachbarin Krause weiß es besser.',None,.2),
('b3','F','Junge, lauf doch einfach zweimal!',None,.2),
('b4','RA','Niemals!',None,.3),
('c1','N','Versuch zwei. Tüten an beide Arme, und eine auf den Kopf.',None,.2),
('c2','N','Erster Stock. Läuft super!',None,.4),
('c3','N','Zweiter Stock. Die Finger werden blau.',None,.3),
('c4','N','Dritter Stock. Eine Melone verabschiedet sich.',None,1.1),
('d1','N','Ehrlich: Läufst du einmal oder zweimal? Schreib es in die Kommentare!',None,.3),
('d2','N','Vierter Stock. Ronny macht seine Musik an.',None,.15),
('drop','-',10.5,None,0),
('e1','N','Oben! Alle Tüten! Weltrekord!',None,.9),
('e2','N','Jetzt nur noch aufschließen.',None,.7),
('e3','N','Der Schlüssel liegt im Auto.',None,.5),
('e4','R','Also doch zweimal laufen.',None,.7),
('f1','F','Der Aufzug geht übrigens seit gestern wieder.',None,1.0),
('f2','RA','Nein!',None,2.6)],
'grill':[
('a1','N','Ronny will heute nur ganz kurz grillen.',None,.12),
('a2','N','Eine Wurst. Zwei Minuten. Was soll da schiefgehen?',None,.12),
('a3','N','Und am Ende ist die Wurst sein kleinstes Problem!',None,.15),
('a4','R','Ich bin der Grillmeister!',None,.25),
('b1','N','Versuch eins. Ein Streichholz.',None,1.2),
('b2','N','Nichts.',None,.3),
('b2b','N','Nachbar Basti weiß es besser.',None,.2),
('b3','B','Nimm doch einen Anzünder!',None,.15),
('b4','RA','Ein Profi braucht keinen Anzünder!',None,.3),
('c1','N','Versuch zwei. Der Föhn von seiner Frau.',None,1.0),
('c2','N','Die Wurst ist noch roh. Aber Ronny ist schon gut durch.',None,.35),
('d1','N','Ehrlich: Gas oder Kohle? Schreib es in die Kommentare!',None,.3),
('d2','N','Versuch drei. Ronny holt den Laubbläser.',None,.5),
('d3','R','Volle Pulle!',None,.15),
('drop','-',10.5,None,0),
('e1','N','Es brennt! Endlich!',None,.3),
('e1b','N','Die Flamme ist vier Meter hoch.',None,.3),
('e2','N','Leider auch die Hecke. Und das Gartenhaus.',None,.4),
('e3','N','Die Feuerwehr kommt. Mit Blaulicht.',None,.9),
('e3b','B','Wo brennt es denn?',None,.15),
('e3c','R','Hier nicht!',None,.8),
('e4','N','Alles gelöscht. Nur eine hat überlebt.',None,.3),
('e5','N','Die Wurst.',None,.7),
('f1','B','Und? Ist sie durch?',None,.9),
('f2','R','Innen noch roh.',None,2.8)]}
# ---- Synth-Helfer
def t_(d): return np.arange(int(d*SR))/SR
def noise(d): return rng.uniform(-1,1,int(d*SR))
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def pluck(f,d=.25,dec=14): t=t_(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-20*t)+.15*np.sin(8*np.pi*f*t)*np.exp(-40*t))*np.exp(-dec*t)
def kick(): t=t_(.28); return np.sin(2*np.pi*(48*t+9*(1-np.exp(-30*t))))*np.exp(-11*t)
def saw(f,d): t=t_(d); return sum(((t*f*k+k)%1)*2-1 for k in(.994,1,1.006))/3
def S(n):
    if n=='whoosh': t=t_(.35); return lp(noise(.35),12)*np.sin(np.pi*t/.35)**2*.9
    if n=='rip': t=t_(.4); return noise(.4)*(np.sin(2*np.pi*38*t)>0)*np.exp(-5*t)*.6
    if n=='thud': t=t_(.4); return np.sin(2*np.pi*(55*t+4*(1-np.exp(-25*t))))*np.exp(-9*t)+lp(noise(.4),30)*np.exp(-18*t)
    if n=='boing': t=t_(.6); return np.sin(2*np.pi*(180*t+6*np.sin(2*np.pi*9*t)/3+90*t*t))*np.exp(-5*t)*.6
    if n=='pop': t=t_(.12); return np.sin(2*np.pi*(400*t+2500*t*t))*np.exp(-22*t)*.7
    if n=='ding': t=t_(1.3); return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t))*np.exp(-3.5*t)*.45
    if n=='trom': return np.concatenate([saw(f,d)*np.minimum(1,t_(d)*40)*np.minimum(1,(d-t_(d))*20)*.4 for f,d in((233,.3),(220,.3),(207,.3),(196,.8))])
    if n=='boom': t=t_(1.4); return (np.sin(2*np.pi*(38*t+8*(1-np.exp(-14*t))))*np.exp(-3*t)+lp(noise(1.4),22)*1.6*np.exp(-4*t))
    if n=='fire': t=t_(1.5); return lp(noise(1.5),18)*np.sin(np.pi*t/1.5)*1.3
    if n=='blow': t=t_(1.4); return (lp(noise(1.4),5)*.5+saw(140,1.4)*.14)*np.sin(np.pi*t/1.4)**.5
    if n=='siren': return np.concatenate([(np.sign(np.sin(2*np.pi*f*t_(.42)))*.12+np.sin(2*np.pi*f*t_(.42))*.2) for f in(440,587)*2])
    if n=='water': t=t_(1.8); return lp(noise(1.8),3)*np.sin(np.pi*t/1.8)**.5*.4
    if n=='tada': return sum(np.pad(saw(f,.9)*np.exp(-2.5*t_(.9)),(int(.12*SR*0),0)) for f in(523,659,784,1046))*.16
    if n=='bump': return S('thud')*.6
    if n=='match': t=t_(.5); return noise(.5)*np.exp(-9*t)*.4
SFX={'klasse':[('s2',0,'whoosh'),('s2',.9,'pop'),('s2',1.4,'pop'),('s2',1.8,'pop'),('s2',2.4,'pop'),('s3',0,'whoosh'),('a1',0,'pop'),('a2',.85,'whoosh'),('a2',1.45,'thud'),('a3',0,'pop'),('a4',0,'whoosh'),('a4',.9,'ding'),('b1',.85,'whoosh'),('b1',1.45,'boing'),('b2',0,'boom'),('b3',0,'pop'),('b4',0,'pop'),('b5',0,'pop'),('b6',.0,'pop'),('b7',-.05,'pop'),('b8',1.5,'trom'),('c2',1.2,'ding'),('drop',0,'boom'),('drop',.2,'whoosh'),('drop',1.8,'whoosh'),('drop',3.6,'whoosh'),('drop',5.4,'whoosh'),('drop',7.2,'whoosh'),('d1',-.05,'boom'),('d2',0,'pop'),('d3',0,'pop'),('d4',-.1,'whoosh'),('d4',1.6,'tada'),('d5',0,'ding'),('d6',-.4,'thud'),('d7',0,'boom'),('d7',1.0,'trom')],
'einkauf':[('a2',.0,'whoosh'),('a3',0,'whoosh'),('a4',0,'pop'),('b1',1.9,'whoosh'),('b2',-.15,'rip'),('b2',.25,'thud'),('b3',0,'pop'),('b4',0,'pop'),('c1',.9,'boing'),('c1',1.7,'boing'),('c1',2.6,'pop'),('c2',0,'whoosh'),('c3',0,'whoosh'),('c4',1.3,'pop'),('c4',1.9,'bump'),('c4',2.4,'bump'),('c4',2.9,'bump'),('c4',3.4,'bump'),('d1',0,'pop'),('drop',0,'boom'),('e1',0,'tada'),('e2',1.4,'whoosh'),('e3',-.35,'trom'),('f1',-.55,'ding'),('f2',0,'boom'),('f2',.7,'thud'),('f2',1.0,'bump'),('f2',1.3,'bump'),('f2',1.7,'bump')],
'grill':[('a2',0,'whoosh'),('a3',0,'whoosh'),('a4',0,'pop'),('b1',1.0,'match'),('b2',-.6,'pop'),('b3',0,'pop'),('b4',0,'pop'),('c1',.9,'blow'),('c2',-.65,'boom'),('d1',0,'pop'),('d2',.8,'whoosh'),('d3',.1,'blow'),('drop',0,'boom'),('drop',.1,'fire'),('drop',4,'fire'),('e1',0,'fire'),('e2',.2,'fire'),('e2',1.5,'fire'),('e3',0,'siren'),('e3',1.7,'siren'),('e4',-.7,'water'),('e4',.6,'water'),('e5',0,'tada'),('f1',0,'pop'),('f2',.9,'trom')]}
def add(b,x,t,g=1):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x*g
def music(dur,ds,de,root):
    b=np.zeros(int(dur*SR)); bt=60/116; n=lambda s:root*2**(s/12)
    ch=[0,0,5,7]; t=0;k=0                                 # tapsige Pizzicato-Begleitung
    while t<dur-2.2:
        if not(ds-.05<=t<de):
            c=ch[(k//8)%4]
            if k%2==0: add(b,pluck(n(c+(0 if k%4==0 else -5)),.3,10),t,.55)
            else:
                for s in(12,16,19): add(b,pluck(n(c+s),.14,26),t,.16)
            m=[24,None,28,31,None,28,26,None,24,26,28,None,19,None,23,None][k%16]
            if m and (k//16)%2: add(b,pluck(n(m),.2,18),t,.2)
            add(b,noise(.03)*np.exp(-150*t_(.03)),t,.10)
        t+=bt/2;k+=1
    bt=60/128;k=0;t=ds                                    # Drop
    lead=[0,0,7,0,10,7,3,5, 0,0,7,0,12,10,7,3]
    while t<de-.02:
        if k%4==0: add(b,kick(),t,1.0)
        if k%4==2: add(b,noise(.09)*np.exp(-45*t_(.09)),t,.28)
        if k%8==4: add(b,lp(noise(.16),2)*np.exp(-22*t_(.16)),t,.55)
        r=[0,0,-4,-2][(k//16)%4]
        if k%4: add(b,saw(n(r-12),bt/4*.9),t,.32)
        s=lead[k%16]; e=np.exp(-9*t_(bt/4)); add(b,lp(saw(n(24+s),bt/4),3)*e,t,.34)
        if k%4==2:
            for q in(12,15,19): add(b,lp(saw(n(r+q),bt/2),4)*np.exp(-7*t_(bt/2)),t,.15)
        t+=bt/4;k+=1
    d=1.6; r=t_(d); add(b,lp(noise(d),4)*(r/d)**2*.6+np.sin(2*np.pi*(200*r+250*r*r))*(r/d)**2*.15,ds-d)
    return b
def build(ep):
    t=.05; L=[]; segs=[]
    for id,who,txt,cap,post in EP[ep]:
        if who=='-': L.append(dict(id=id,who='-',s=t,e=t+txt,end=t+txt,words=[])); t+=txt; continue
        x=say(who,txt); d=len(x)/SR; sp=txt.split(); cp=(cap or txt).split()
        w=[len(re.sub(r'\W','',q))+1.3+(4.5 if q[-1] in '.!?:' else 1.5 if q[-1]==',' else 0) for q in sp]; w[-1]-=4.5 if sp[-1][-1] in '.!?' else 0
        c=np.concatenate([[0],np.cumsum(w)])/sum(w)*d
        L.append(dict(id=id,who=who,s=t,e=t+d,end=t+d+post,words=[dict(w=q,s=t+c[i],e=t+c[i+1]) for i,q in enumerate(cp)]))
        segs.append((t,x)); t+=d+post
    dur=t; n=int(dur*SR); vo=np.zeros(n)
    for s,x in segs: add(vo,x,s)
    D=next(l for l in L if l['id']=='drop'); P={l['id']:l for l in L}
    mu=music(dur,D['s'],D['e'],{'einkauf':98,'grill':110}.get(ep,104)); fx=np.zeros(n)
    for id,o,nm in SFX[ep]: add(fx,S(nm),P[id]['s']+o,.30)
    duck=np.convolve(np.abs(vo),np.ones(6000)/6000,'same'); duck=1-.65*np.clip(duck/.06,0,1)
    tt=np.arange(n)/SR; g=np.where((tt>=D['s'])&(tt<D['e']),.62,.34)
    mix=vo*1.0+mu*duck*g+fx; mix=np.tanh(mix*.9)
    sf.write(f'out/{ep}_vo.wav',np.stack([vo,vo],1),SR)
    sf.write(f'out/{ep}.wav',np.stack([mix,mix],1),SR)
    fr=int(dur*30); env=[float(np.sqrt(np.mean(vo[int(i/30*SR):int((i+1)/30*SR)]**2))) for i in range(fr)]
    json.dump(dict(ep=ep,dur=dur,frames=fr,lines=L,env=[round(min(1,e*4.5),2) for e in env]),open(f'out/{ep}.json','w'),ensure_ascii=False)
    print(ep,round(dur,1),fr); print(' '.join(f"{l['id']}:{l['s']:.1f}-{l['end']:.1f}" for l in L))
for e in sys.argv[1:] or EP: build(e)
