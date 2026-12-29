# Vertonung mit den neuen Stimmen (Supertonic). python audio3.py <folge>
import sys,re,st
_a=sys.argv[1:]
src=open('audio2.py').read().replace("for e in sys.argv[1:] or EP2: build2(e)","").replace("src=open('audio.py').read()","src=re.sub(r\"(?m)^(from piper|T=\\{).*$\",'',open('audio.py').read())").replace("P['p7']['s']","P[KIPP[ep]]['s']")
import re; exec(src)
KIPP={'pfand':'p7','schule':'s10b','schule2':'t10','schule3':'u8','karten':'q1','bus':'b1','oma':'o1','bus2':'n1','shem':'o1','show':'h1','laterne':'l1','bad':'b1','reise':'r1','augen':'a1','faehre':'f1'}
# Rolle: (sid, Tonhöhe, Tempo, Lautstärke)
W3={'schule':{'D':(8,1.24,.93,1.05),'A':(7,1.62,1.0,1),'L':(5,1.7,.95,1.05),'I':(3,1.24,1.0,1),'T':(9,1,.94,1.05),'X':(6,.9,.93,1.1)}}
_t=None; FOLGE='schule'
import os,hashlib; os.makedirs('proben/cache',exist_ok=True)
def sprich(txt,sid,sp):                                    # Sätze werden gemerkt, damit Änderungen schnell gehen
    global _t; f='proben/cache/'+hashlib.md5(f'{txt}|{sid}|{sp:.4f}'.encode()).hexdigest()+'.npz'
    if not os.path.exists(f):
        _t=_t or st.lade(); x,sr=st.sprich(_t,txt,sid,sp,14); np.savez(f,x=x,sr=sr)
    d=np.load(f); return d['x'],int(d['sr'])
def say(who,txt):
    if who=='C' and 'C' not in W3[FOLGE]:                                           # alle Kinder im Chor
        xs=[say(k,txt) for k in 'AID']; n=int(np.median([len(x) for x in xs])); return np.tanh(sum(np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x) for x in xs)*.55)
    sid,p,sp,g=W3[FOLGE][who]; x,sr=sprich(txt,sid,sp/p); x=np.asarray(x,float); r=sr*p/SR
    x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x); e=np.convolve(np.abs(x),np.ones(400)/400,'same'); i=np.where(e>.012)[0]; x=x[max(0,i[0]-300):i[-1]+900]
    return np.tanh(x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16)*.95*g
_S2=S
def S(n):
    if n=='knock': t=t_(.2); k=(np.sin(2*np.pi*170*t)*np.exp(-32*t)+lp(noise(.2),8)*np.exp(-45*t))*1.5; return np.concatenate([k,np.zeros(4000),k,np.zeros(4000),k])
    if n=='click': t=t_(.16); return noise(.16)*(np.exp(-90*t)+.8*np.exp(-90*np.abs(t-.08)))*.6
    if n=='tuer': t=t_(1.0); f=260+90*np.sin(2*np.pi*1.3*t)+30*np.sin(2*np.pi*17*t); return lp(((np.cumsum(f)/SR)%1)*2-1,6)*np.sin(np.pi*t)*.35
    if n=='stuhl': t=t_(.4); return lp(noise(.4),6)*(np.sin(2*np.pi*70*t)>-.2)*np.sin(np.pi*t/.4)*.9
    return _S2(n)
EP2['schule']=[
('s1','L','Schnell! Er guckt gerade nicht!',None,1.75),
('s2','T','Ali! Was machst du denn da?',None,.3),
('s3','D','Ich heiße nicht Ali.',None,.3),
('s4','T','Ja, ist doch alles das Gleiche.',None,.3),
('s5','D','Ich heiße Mehmet!',None,.3),
('s6','T','Mehmet, Ali. Ist alles das Gleiche.',None,.4),
('s7','A','Äh, Herr Schneider? Ali bin ich.',None,.3),
('s8','T','Du bist doch Hassan!',None,.7),
('s9','I','Sag es ihm noch mal. Aber richtig laut!',None,.5),
('s10','D','Ich heiße Mehmet!','ICH HEISSE MEHMET!',.9),
('s10b','-',1.5,None,0),
('s11','T','Ja, bitte?',None,2.6),
('s12','X','Guten Tag. Wir suchen einen Schüler.',None,.6),
('s13','X','Sein Name ist Mehmet.',None,1.5),
('s14','I','Sag jetzt bloß nichts!',None,.6),
('s15','T','Mehmet? So einen habe ich hier nicht.',None,.7),
('s16','X','Komisch. Wir haben den Namen bis auf den Flur gehört.',None,1.0),
('s17','T','Ach, der da? Das ist doch Ali.',None,1.1),
('s18','X','Dann zeig mir mal dein Heft, Ali.',None,2.9),
('s19','A','Ich heiße Mehmet!',None,.6),
('s20','I','Nein! Ich heiße Mehmet!',None,.4),
('s21','L','Quatsch! Ich heiße Mehmet!',None,.4),
('s22','T','Sag ich doch. Alles das Gleiche!',None,.8),
('s23','X','Netter Versuch. Und wer ist dann das hier?',None,2.6),
('s24','I','Das Foto ist von heute.',None,.7),
('s25','A','Und es wurde durchs Fenster gemacht.',None,2.5),
('q1','-',6.0,None,0),('q2','-',4.0,None,0)]
SFX2['schule']=[('s1',('e',.35),'whoosh'),('s1',('e',.95),'boing'),('s2',-.25,'whoosh'),('s3',.0,'whoosh'),('s3',.5,'click'),('s4',0,'whoosh'),('s6',0,'pop'),('s7',0,'whoosh'),('s8',0,'whoosh'),('s9',0,'whoosh'),('s10',-.15,'stuhl'),('s10',('e',.05),'hit'),('s10b',.25,'knock'),('s11',('e',.4),'tuer')]+[('s11',('e',1.0+i*.4),'step') for i in range(4)]+[('s13',('e',.1),'hit'),('s13',('e',.3),'heart'),('s13',('e',1.0),'heart'),('s14',0,'whoosh'),('s16',('e',.1),'hit'),('s17',0,'whoosh'),('s17',('e',.3),'heart')]+[('s18',.4+i*.5,'step') for i in range(4)]+[('s18',('e',.4),'whoosh'),('s18',('e',.9),'heart'),('s18',('e',1.7),'heart'),('s19',-.3,'stuhl'),('s19',0,'jingle'),('s20',-.2,'stuhl'),('s21',-.2,'stuhl'),('s22',0,'whoosh'),('s23',0,'hit'),('s23',('e',.1),'whoosh'),('s23',('e',.7),'hit'),('s24',0,'heart'),('s25',.3,'riser'),('s25',('e',.5),'hit'),('s25',('e',1.5),'click'),('q1',0,'hit'),('q1',.5,'pop'),('q1',1.0,'pop'),('q2',0,'whoosh'),('q2',1.2,'pop')]
W3['schule2']=W3['schule']
EP2['schule2']=[
('t1','X','Wer von euch heißt Mehmet?',None,.35),
('t2','I','Sag jetzt nichts!',None,.35),
('t3','D','Ich bin Mehmet!',None,1.0),
('t4','X','Gut. Dann gib mir die Kugel.',None,.35),
('t5','D','Welche Kugel?',None,.3),
('t6','X','Die Papierkugel. Hier auf dem Foto.',None,1.5),
('t7','L','Die liegt doch da vorne!',None,1.3),
('t8','X','Und woher ist das Papier?',None,.35),
('t9','D','Vom Tisch vom Lehrer.',None,.7),
('t10','T','Nein! Nicht aufmachen!',None,.5),
('t11','A','Ich habe sie schon! Lies vor!',None,1.5),
('t12','D','Letzte Warnung, Mehmet. Heute holen wir dich ab.',None,.6),
('t13','D','Aber ich kenne euch doch gar nicht!',None,.4),
('t14','X','Dann ist der Brief nicht für dich.',None,1.0),
('t15','T','Nein. Er ist für mich.',None,1.0),
('t16','T','Ich heiße auch Mehmet.',None,1.3),
('t17','I','Sie heißen auch Mehmet?',None,.35),
('t18','A','Ist doch alles das Gleiche!',None,1.1),
('t19','X','Zwanzig Jahre haben wir dich gesucht.','20 Jahre haben wir dich gesucht.',.6),
('t20','T','Mehmet, du musst mir helfen!',None,.5),
('t21','D','Ach, jetzt kennt er meinen Namen.',None,.6),
('t22','-',2.6,None,0),
('t23','L','Hä? Wo ist der Lehrer?',None,.5),
('t24','I','Das Fenster ist offen!',None,3.0),
('q1','-',6.0,None,0),('q2','-',4.0,None,0)]
SFX2['schule2']=[('t2',0,'whoosh'),('t3',-.15,'stuhl'),('t3',('e',.05),'hit'),('t4',0,'whoosh'),('t6',('e',.1),'whoosh'),('t6',('e',.6),'ding'),('t7',-.3,'whoosh'),('t7',('e',.3),'boing'),('t8',-.3,'whoosh'),('t9',('e',.1),'heart'),('t10',-.2,'whoosh'),('t11',-.2,'stuhl'),('t11',('e',.25),'print'),('t12',('e',.1),'hit'),('t13',0,'whoosh'),('t14',('e',.1),'heart'),('t15',('e',.1),'heart'),('t16',('e',.05),'hit'),('t17',-.3,'whoosh'),('t18',('e',.05),'tada'),('t19',('e',.05),'hit'),('t20',-.35,'whoosh'),('t20',('e',.05),'ding'),('t22',-.05,'click'),('t22',.1,'hit'),('t22',.7,'stuhl'),('t22',1.2,'wood'),('t22',1.5,'tuer'),('t22',2.5,'click'),('t23',0,'whoosh'),('t24',0,'whoosh')]+[('t24',('e',.3+i*.2),'step') for i in range(14)]+[('q1',0,'hit'),('q1',.5,'pop'),('q1',1.0,'pop'),('q2',0,'whoosh'),('q2',1.2,'pop')]
W3['schule3']=W3['schule']
EP2['schule3']=[
('u1','D','Los, wir laufen hinterher!',None,.9),
('u2','A','Warte! Wir kommen mit!',None,.5),
('u3','L','Seht ihr das hier?',None,1.2),
('u4','I','Die gehen bis zum Schuppen!',None,1.6),
('u5','D','Herr Schneider? Sind Sie hier?',None,1.7),
('u6','T','Kommt schnell rein!',None,1.7),
('u7','D','Was wollen die Männer von Ihnen?',None,.6),
('u8','T','Vor zwanzig Jahren habe ich etwas mitgenommen.','Vor 20 Jahren habe ich etwas mitgenommen.',.4),
('u9','T','Und nie zurückgebracht.',None,.7),
('u10','I','Haben Sie Geld gestohlen?',None,.5),
('u11','-',1.5,None,0),
('u12','X','Herr Schneider! Wir wissen, dass Sie da drin sind!',None,2.0),
('u13','X','Geben Sie es uns zurück.',None,.7),
('u14','T','Na gut. Hier haben Sie es.',None,1.3),
('u15','D','Was? Das ist ein Buch!',None,.9),
('u16','X','Wir sind von der Stadtbücherei.',None,1.2),
('u17','X','Zwanzig Jahre zu spät. Das macht tausend Euro.','20 Jahre zu spät. Das macht 1.000 Euro.',.6),
('u18','I','Haben Sie das Buch überhaupt gelesen?',None,.4),
('u19','T','Nur die erste Seite.',None,.7),
('u20','T','Danke, Mehmet. Danke, Ali. Danke, Amira.',None,.3),
('u21','T','Und danke, Kevin!',None,.5),
('u22','L','Ich heiße Luka!',None,.4),
('u23','C','Ist doch alles das Gleiche!',None,1.2),
('u24','X','Moment mal. Du bist doch Mehmet, oder?',None,.5),
('u25','X','Für dich haben wir auch einen Brief.',None,2.6),
('q1','-',6.0,None,0),('q2','-',4.0,None,0)]
SFX2['schule3']=[('u1',('e',.0),'whoosh'),('u1',('e',.55),'thud')]+[('u1',('e',.8+i*.3),'step') for i in range(9)]+[('u3',-.3,'whoosh'),('u3',('e',.3),'pop'),('u4',-.3,'whoosh')]+[('u4',('e',.1+i*.42),'step') for i in range(4)]+[('u5',('e',.5),'tuer'),('u6',('e',.3),'step'),('u6',('e',.7),'step'),('u6',('e',1.2),'thud'),('u8',-.4,'whoosh'),('u9',('e',.1),'hit'),('u10',-.3,'whoosh'),('u11',.15,'knock'),('u11',.75,'heart'),('u12',('e',.4),'tuer'),('u12',('e',.9),'hit'),('u13',('e',.1),'heart'),('u14',-.35,'whoosh'),('u14',('e',.15),'riser'),('u15',('e',.1),'tada'),('u16',('e',.05),'ding'),('u17',('e',.05),'err'),('u18',-.3,'whoosh'),('u19',('e',.1),'boing'),('u20',-.3,'whoosh'),('u20',('e',.02),'ding'),('u21',('e',.05),'err'),('u22',-.2,'whoosh'),('u23',('e',.05),'tada'),('u24',-.3,'whoosh'),('u25',('e',.2),'print'),('u25',('e',1.2),'hit'),('q1',0,'hit'),('q1',.5,'pop'),('q1',1.0,'pop'),('q2',0,'whoosh'),('q2',1.2,'pop')]
W3['karten']={'D':(8,1.1,1.08,1),'C':(7,1.22,1.08,1.05),'K':(3,1,1.02,1.05)}
EP2['karten']=[
('v1','D','Zwei Packungen, bitte!',None,.25),
('v2','C','Bruder, ich habe kein Geld dabei.',None,.15),
('v3','D','Egal, ich zahle. Aber wir machen halbe-halbe!',None,.15),
('v4','C','Okay, Bruder. Abgemacht!',None,1.3),
('r1','-',2.6,None,0),
('v5','D','Ach, Mann. Das sind nur zwei Euro.','Ach, Mann. Das sind nur 2 Euro.',.2),
('v6','C','Haha! Jetzt bin ich dran!',None,.2),
('r2','-',4.6,None,0),
('v7','C','Oh mein Gott! Zehntausend Euro!','Oh mein Gott! 10.000 EURO!',.2),
('v8','D','Ja, Mann! Fünftausend für jeden!','JAAA, MANN! 5.000 für jeden!',.35),
('v9','C','Hä? Wieso für jeden?',None,.2),
('v10','D','Wir haben doch gerade eingeschlagen!',None,.2),
('v11','C','Ja, aber gezogen habe ich sie. Nicht du!',None,.2),
('v12','K','Das ist jetzt aber ganz schön frech.',None,.2),
('v13','C','Halt dich da raus!',None,.25),
('v14','C','Hier! Die leere Packung kannst du behalten.',None,.8),
('v15','D','Echt? Die gehört jetzt mir?',None,.2),
('v16','C','Ja, von mir aus! Viel Spaß mit dem Müll!',None,.6),
('v17','D','Warte mal! Da ist noch eine Karte drin.',None,.2),
('r3','-',4.4,None,0),
('v18','K','Das ist die Diamantkarte! Eine Million Euro!','Das ist die Diamantkarte! EINE MILLION EURO!',.2),
('v19','D','Ich bin Millionär!','ICH BIN MILLIONÄR!',.35),
('v20','C','Ja, Bruder! Wir sind reich! Halbe-halbe!','JAAA! Bruder, wir sind reich! Halbe-halbe!',.4),
('v21','D','Was? Halbe-halbe?',None,.2),
('v22','C','Das war doch meine Packung!',None,.2),
('v23','K','Aber du hast sie ihm geschenkt. Ich habe es gehört.',None,.2),
('v24','C','Bruder! Wir haben doch eingeschlagen!',None,.7),
('q1','-',5.5,None,0)]
SFX2['karten']=[('v1',.1,'pop'),('v2',-.2,'whoosh'),('v4',('e',.35),'klatsch'),('r1',0,'whoosh'),('r1',.45,'ratsch'),('r1',1.35,'pop'),('r1',2.3,'err'),('v6',-.15,'whoosh'),('r2',-.05,'whoosh'),('r2',.4,'ratsch'),('r2',1.35,'pop'),('r2',2.2,'pop'),('r2',2.5,'roll'),('r2',3.9,'glanz'),('v8',-.25,'whoosh'),('v9',-.1,'boing'),('v12',-.2,'whoosh'),('v13',-.2,'whoosh'),('v14',('e',.05),'whoosh'),('v14',('e',.45),'thud'),('v16',-.2,'whoosh'),('v17',-.35,'whoosh'),('r3',.0,'roll'),('r3',1.1,'roll'),('r3',2.2,'roll'),('r3',3.3,'hit'),('r3',3.35,'glanz'),('v18',-.2,'whoosh'),('v19',-.2,'tada'),('v20',-.2,'whoosh'),('v21',-.05,'boing'),('v23',-.2,'whoosh'),('v24',-.2,'whoosh'),('q1',0,'hit'),('q1',.45,'pop'),('q1',.9,'pop')]
_S3=S
def S(n):
    if n=='ratsch': t=t_(.4); x=noise(.4); return (x-lp(x,6))*(1+.6*np.sign(np.sin(2*np.pi*(40+60*t)*t)))*np.sin(np.pi*t/.4)**.6*.55
    if n=='klatsch': t=t_(.18); return lp(noise(.18),3)*np.exp(-38*t)*2.2
    if n=='glanz': return sum(np.pad(pluck(f,.9,5),(int(i*.06*SR),int((6-i)*.06*SR))) for i,f in enumerate((1046,1318,1568,2093,2637,3136)))*.4
    if n=='roll': t=t_(1.1); return lp(noise(1.1),4)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.minimum(1,t*2)*.5
    return _S3(n)
W3['bus']={'F':(3,1.1,1.04,1),'O':(8,.97,1.06,1),'Q':(8,.97,1.06,.95),'T':(6,.93,1.0,1.08),'S':(2,1,1.06,1),'X':(7,.92,1.04,1.05),'P':(9,1.0,1.08,1.1)}
EP2['bus']=[
('b1','F','Hallo! Ich möchte eine Pizza bestellen.',None,.18),
('b2','O','Hier ist der Notruf der Polizei.',None,.2),
('b3','F','Ja, genau! Eine große Pizza!',None,.35),
('b4','O','Können Sie nicht frei sprechen?',None,.2),
('b5','F','Genau. Und bitte richtig scharf.',None,.3),
('b6','O','Ist der Mann in Ihrer Nähe?',None,.15),
('b7','F','Ja, ganz vorne. Er schaut die ganze Zeit.',None,.25),
('b8','O','Und wohin dürfen wir liefern?',None,.15),
('b9','F','Zum Nachtbus. Linie sieben.','Zum Nachtbus. Linie 7.',.3),
('b10','O','Können Sie aussteigen?',None,.45),
('b11','F','Nein. Hier ist schon alles geschlossen.',None,.4),
('b12','T','Die Türen bleiben zu.',None,.6),
('b13','S','Ich habe den Bus! Den Fahrer kennen wir!',None,.2),
('b14','S','Vor zwei Jahren ist dort eine junge Frau verschwunden.',None,1.5),
('b15','T','Linie sieben? Das ist mein Bus.','Linie 7? Das ist mein Bus.',.3),
('b16','T','Und so lange bestellt niemand eine Pizza.',None,.55),
('b17','T','Das ist die Polizei, oder?',None,.7),
('b18','F','Ja! Und die ist gleich hier!',None,.6),
('b19','T','Sehr gut. Ich habe gehofft, dass Sie anrufen.',None,.4),
('b20','T','Ganz ruhig bleiben. Nicht umdrehen.',None,.3),
('b21','T','Hinter Ihnen sitzt einer. Seit Sie eingestiegen sind.',None,.35),
('b22','F','Aber Sie starren doch mich an!',None,.25),
('b23','T','Nicht Sie. Den Mann in der letzten Reihe.',None,.7),
('b24','T','Drei Runden bin ich gefahren. Er steigt nicht aus.',None,.5),
('b25','T','Und jetzt steht er auf.',None,1.6),
('b26','X','Anhalten! Das ist meine Schwester!',None,.2),
('b27','F','Den Mann kenne ich nicht!',None,.3),
('b28','T','Komisch. Ihre Schwester bestellt gerade eine Pizza.',None,.35),
('b29','Q','Guten Abend. Die Pizza ist da.',None,.3),
('b30','Q','Schauen Sie mal nach draußen.',None,.45),
('b31','P','Polizei! Hände nach oben!',None,.9),
('b32','O','Kommen Sie gut nach Hause.',None,.6),
('b33','T','Ich fahre erst, wenn oben das Licht angeht.',None,.4),
('b34','T','Vor zwei Jahren habe ich nicht gewartet.',None,2.6),
('b35','T','Mach das Licht an. Bitte.',None,2.2),
('b36','Q','Hier ist noch einmal die Polizei.',None,.3),
('b37','Q','Der Mann im Bus war nicht allein.',None,.5),
('q1','-',4.2,None,0)]
SFX2['bus']=[('b1',0,'hit'),('b2',-.1,'click'),('b5',('e',.1),'heart'),('b7',-.05,'hit'),('b9',('e',.0),'stift'),('b10',('e',.05),'heart'),('b11',-.25,'click'),('b11',('e',.05),'schloss'),('b13',-.35,'step'),('b14',('e',.05),'hit'),('b14',('e',.5),'riser'),('b15',-.3,'wisch'),('b17',('e',.0),'heart'),('b18',('e',.05),'hit'),('b20',('e',.05),'heart'),('b21',('e',-.8),'hit'),('b23',('e',.0),'riser'),('b25',('e',.1),'step'),('b25',('e',.6),'step'),('b25',('e',1.1),'step'),('b25',('e',1.3),'hit'),('b26',-.1,'bremse'),('b28',0,'wisch'),('b29',-.15,'click'),('b30',('e',.0),'siren2'),('b31',-.1,'hit'),('b31',('e',.15),'klick2'),('b33',-.3,'tuerbus'),('b34',('e',.9),'wind'),('b35',('e',.7),'klick2'),('b35',('e',1.2),'vib'),('b35',('e',1.75),'vib'),('b37',('e',.0),'hit'),('q1',.2,'heart'),('q1',.9,'klick2'),('q1',1.5,'hit')]
_S4=S
def S(n):
    if n=='stift': t=t_(.9); return lp(noise(.9),3)*(np.sin(2*np.pi*4.5*t)**2)*.35
    if n=='schloss': t=t_(.5); return (np.sin(2*np.pi*140*t)*np.exp(-26*t)+noise(.5)*np.exp(-70*t)*.6+np.roll(noise(.5)*np.exp(-70*t),int(.12*SR))*.5)*1.1
    if n=='wisch': t=t_(1.1); return lp(noise(1.1),7)*np.sin(np.pi*t/1.1)**2*.8
    if n=='bremse': t=t_(1.4); return (lp(noise(1.4),5)*.7+np.sin(2*np.pi*(820-90*t)*t)*.09)*np.minimum(1,t*12)*np.exp(-1.6*t)
    if n=='siren2': t=t_(3.0); f=np.where((t%1.0)<.5,440,587); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),14)*np.sin(np.pi*t/3)**.7*.16
    if n=='klick2': t=t_(.1); return noise(.1)*np.exp(-90*t)*.6
    if n=='tuerbus': t=t_(1.3); return lp(noise(1.3),2)*np.exp(-3*t)*.5+np.pad(S('thud'),(int(.7*SR),0))[:len(t)]*.7 if len(S('thud'))+int(.7*SR)>=len(t) else lp(noise(1.3),2)*np.exp(-3*t)*.5
    if n=='vib': t=t_(.42); return lp(np.sign(np.sin(2*np.pi*165*t)),8)*.4*np.minimum(1,(.42-t)*40)
    if n=='wind': t=t_(2.2); return lp(noise(2.2),22)*np.sin(np.pi*t/2.2)*1.3
    return _S4(n)
_say=say
def say(who,txt):
    x=_say(who,txt)
    if who in 'QB': y=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); x=np.fft.irfft(y*np.clip((f-300)/150,0,1)*np.clip((3400-f)/500,0,1),len(x)); x=np.tanh(x*2.6)*.5
    return x
def stimmung(P,n):                                   # eigene dunkle Musik: tiefer Dauerton, Regen, spärliche Töne
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1)
    d=sum(np.sin(2*np.pi*f*tt+.8*np.sin(2*np.pi*.09*tt*k))*a for k,(f,a) in enumerate(((58.27,.5),(58.7,.35),(69.3,.16),(116.5,.16),(87.3,.12)),1))*(.75+.25*np.sin(2*np.pi*.11*tt))
    span=.55+.45*r(P['b12']['s'],P['b15']['s'])-.25*r(P['b19']['s'],P['b19']['e'])+.4*r(P['b21']['s'],P['b26']['s'])-.75*r(P['b31']['e'],P['b32']['e'])+.5*r(P['b36']['s'],P['q1']['s']+1)
    rain=(rng.uniform(-1,1,n)-lp(rng.uniform(-1,1,n),3))*.010+lp(rng.uniform(-1,1,n),12)*.05
    inn=np.clip(r(0,.3),0,1); mu=d*.17*span+rain*inn
    puls=np.exp(-7*((tt*56/60)%1))*np.sin(2*np.pi*49*tt)*.16*np.clip(r(P['b20']['s'],P['b24']['s'])-r(P['b31']['s'],P['b31']['e']),0,1); mu+=puls
    t=1.2;k=0
    while t<P['b31']['s']: add(mu,pluck((233.1,277.2,261.6,349.2,220)[k%5],2.6,1.6),t,.05); t+=(3.1,4.3,2.7)[k%3];k+=1
    t=P['b32']['s'];k=0                                 # Heimweg: warme, einzelne Töne
    while t<P['b35']['e']: add(mu,pluck((233.1,277.2,349.2,415.3,349.2,311.1)[k%6],2.8,1.3),t,.085); add(mu,pluck((116.5,87.3,92.5)[k//2%3],3,1.1),t,.07 if k%2==0 else 0); t+=1.15;k+=1
    return mu
W3['oma']={'E':(8,1.3,1.16,1.08),'N':(8,1.3,1.16,1.08),'M':(7,1.6,1.12,1.05),'O':(1,1.12,1.06,1.08),'V':(6,1.0,1.1,1.1),'P':(9,1.05,1.12,1.1),'R':(9,1.12,1.12,1.1)}
EP2['oma']=[
('o1','E','Ich und Memo essen heimlich die Hochzeitstorte.',None,.04),
('o2','E','Die Hochzeit ist morgen. Und sein Papa ist Polizist.',None,.08),
('o3','M','Bruder, chill! Er kommt erst in fünf Minuten.',None,.05),
('o4','M','Und er bringt nur ein paar Kollegen mit.',None,.1),
('o5','E','Schnell! Die Torte in das Polizeiauto. Klappe zu!',None,.1),
('o6','M','Bruder, da sucht kein Polizist.',None,.45),
('o7','E','Es klingelt. Es ist die ganze Wache!',None,.1),
('o8','E','Zehn Polizisten. Ein Tisch. Und wir.','10 Polizisten. Ein Tisch. Und wir.',.12),
('o9','O','Essen ist fertig!',None,.08),
('o10','E','Memos Oma gibt mir zwanzig Knödel.','Memos Oma gibt mir 20 Knödel.',.05),
('o11','E','Aber nach drei Stockwerken Torte hast du null Hunger.',None,.08),
('o12','O','Iss, mein Junge! Du bist ja ganz dünn!',None,.1),
('o13','V','Warum hat der Kleine Sahne am Ohr?',None,.1),
('o14','M','Das ist Sonnencreme!',None,.15),
('o15','E','Es ist Dezember.',None,.2),
('o16','E','Memo kaut seit zehn Minuten auf der Serviette.',None,.08),
('o17','E','Die Knödel müssen weg. Alle in meinen Pulli!',None,.1),
('o18','O','Aufgegessen! Noch ein Teller!',None,.1),
('o19','E','Vierzig Knödel. Dann platzt mein Pulli.','40 Knödel. Dann platzt mein Pulli.',.35),
('o20','E','Es regnet Knödel. Direkt auf das Polizeiauto.',None,.05),
('o21','E','Und die Sirene geht an!',None,.1),
('o22','P','Einsatz! Alle raus!',None,.08),
('o23','E','Zehn Polizisten rennen los. Mit Serviette im Kragen.','10 Polizisten rennen los. Mit Serviette im Kragen.',.1),
('o24','M','Geschafft!',None,.3),
('o25','V','Moment. Das kommt doch von hier.',None,.25),
('o26','E','Er macht die Klappe auf.',None,.35),
('o27','V','Was ist das denn?',None,.15),
('o28','O','Mein Nachtisch!',None,.12),
('o29','E','Oma verteilt die Torte. An die ganze Wache.',None,.08),
('o30','E','Um Mitternacht verhaftet Memos Papa den Kühlschrank.',None,.08),
('o31','V','Sie haben das Recht, zu schweigen!',None,.12),
('o32','R','Oma, was ist da drin?',None,.1),
('o33','O','Liebe. Und fünf Kilo Zucker.','Liebe. Und 5 Kilo Zucker.',.2),
('o34','M','Und die Hochzeit morgen?',None,.35),
('o35','O','Welche Hochzeit?',None,1.3)]
SFX2['oma']=[('o1',-.05,'pop'),('o1',.5,'mampf'),('o1',1.3,'mampf'),('o2',0,'whoosh'),('o2',('e',-1.0),'trom2'),('o3',0,'whoosh'),('o5',0,'whoosh'),('o5',('e',-.25),'thud'),('o6',('e',.1),'klingel'),('o7',.9,'tuer'),('o7',('e',-.3),'hit2'),('o8',0,'pop'),('o8',1.0,'pop'),('o8',1.6,'boing'),('o9',-.05,'ding'),('o10',('e',-.5),'thud'),('o11',0,'whoosh'),('o12',-.05,'whoosh'),('o13',-.05,'hit2'),('o14',-.05,'boing'),('o15',0,'whoosh'),('o16',.3,'mampf'),('o16',1.1,'mampf'),('o17',.9,'pop'),('o17',1.3,'pop'),('o17',1.7,'pop'),('o18',-.05,'ding'),('o19',.3,'riser2'),('o19',('e',.0),'plopp'),('o20',.2,'boing'),('o20',.7,'pop'),('o20',1.1,'pop'),('o20',1.5,'thud'),('o21',.35,'tatue'),('o22',.2,'tatue'),('o23',.1,'lauf'),('o23',1.1,'lauf'),('o24',-.05,'ding'),('o25',-.1,'rip'),('o25',('e',.0),'heart'),('o26',.3,'knarz'),('o26',('e',.0),'hit2'),('o28',-.05,'ding'),('o29',0,'whoosh'),('o30',0,'whoosh'),('o30',('e',-.35),'klick3'),('o31',-.05,'hit2'),('o33',-.05,'glanz'),('o34',-.05,'pop'),('o35',-.15,'rip'),('o35',('e',.15),'boing'),('o35',('e',.55),'tada')]
_S5=S
def S(n):
    if n=='mampf': t=t_(.3); return lp(noise(.3),5)*(np.exp(-22*t)+.9*np.exp(-26*np.abs(t-.15)))*1.3
    if n=='trom2': t=t_(.5); return np.sin(2*np.pi*(90*t+6*np.exp(-20*t)))*np.exp(-9*t)*.9
    if n=='hit2': t=t_(.7); return np.sin(2*np.pi*(62*t+4*(1-np.exp(-18*t))))*np.exp(-6*t)*.9+lp(noise(.7),25)*np.exp(-12*t)*1.4
    if n=='klingel': return np.concatenate([pluck(988,.28,6),pluck(784,.7,4)])*.8
    if n=='riser2': t=t_(1.6); return np.sin(2*np.pi*(180*t+190*t*t))*(t/1.6)**2*.3*(.6+.4*np.sin(2*np.pi*14*t))
    if n=='plopp': t=t_(.3); return (np.sin(2*np.pi*(260*t+900*t*t))*np.exp(-13*t)+lp(noise(.3),4)*np.exp(-40*t))*1.2
    if n=='tatue': t=t_(1.6); f=np.where((t%.8)<.4,440,587); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),7)*.26*np.minimum(1,(1.6-t)*8)
    if n=='lauf': t=t_(.9); return lp(noise(.9),18)*2.6*np.maximum(0,np.sin(2*np.pi*9*t))**6
    if n=='knarz': t=t_(.5); return lp(((np.cumsum(170+120*t+40*np.sin(2*np.pi*11*t))/SR)%1)*2-1,5)*np.sin(np.pi*t/.5)*.35
    if n=='klick3': t=t_(.25); return (np.sin(2*np.pi*2300*t)*np.exp(-45*t)+np.sin(2*np.pi*3100*t)*np.exp(-60*np.abs(t-.09)))*.45
    return _S5(n)
def huepf(P,n):                                          # eigene fröhlich-freche Musik: Tuba-Bass, Zupfer, Schnipser (101 Schläge je Minute)
    mu=np.zeros(n);b=60/101;t=0;k=0;ak=[(65.4,(262,330,392)),(65.4,(262,330,392)),(87.3,(262,349,440)),(98,(247,294,392))];mel=[784,0,659,784,880,784,659,0,587,659,698,587,659,0,523,0]
    def tuba(f): x=t_(.3); return lp(np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)+.2*np.sin(6*np.pi*f*x),3)*np.exp(-7*x)*np.minimum(1,x*90)
    pausen=[(P['o15']['s']-.05,P['o15']['e']+.15),(P['o25']['s']-.1,P['o27']['e']+.05),(P['o35']['s']-.15,P['o35']['e']+.45)];eng=(P['o20']['s'],P['o24']['e'])
    while t<n/SR-.05:
        r,cc=ak[(k//4)%4];still=any(a<=t<z for a,z in pausen);wild=eng[0]<=t<eng[1]
        if not still:
            add(mu,tuba(r if k%2==0 else r*1.498),t,.34)
            for f in cc: add(mu,pluck(f,.16,18),t+b/2,.085)
            if k%2: add(mu,lp(noise(.05),2)*np.exp(-60*t_(.05)),t,.35)
            add(mu,noise(.03)*np.exp(-120*t_(.03)),t+b/2,.10)
            m=mel[k%16]
            if m: add(mu,pluck(m,.3,9),t,.10)
            if wild:
                for q in range(4): add(mu,pluck(cc[q%3]*2,.1,24),t+q*b/4,.08)
        t+=b;k+=1
    return mu
W3['bus2']={**W3['bus'],'M':(9,.9,1.0,1.08),'B':(6,.93,1.02,1.0),'L':(2,1.14,.98,.95)}
EP2['bus2']=[
('n1','Q','Der Mann im Bus war nicht allein.',None,.2),
('n2','Q','Der zweite wartet in ihrer Wohnung.',None,.35),
('n3','T','Darum geht das Licht nicht an.',None,.35),
('n4','Q','Bleiben Sie im Bus sitzen! Wir brauchen acht Minuten!',None,.25),
('n5','T','So viel Zeit hatte Lena auch nicht.',None,1.5),
('n6','M','Kein Wort.',None,.9),
('n7','M','Wer ist da unten?',None,.2),
('n8','F','Das weiß ich nicht.',None,.25),
('n9','M','Antworte ihm. Er soll verschwinden.',None,.6),
('n10','B','Guten Abend! Hier ist Ihre Pizza.',None,.7),
('n11','F','Oh! Die habe ich ganz vergessen.',None,.3),
('n12','B','War es die scharfe Pizza?',None,.25),
('n13','F','Nein. Diesmal ganz mild.',None,.3),
('n14','T','Das heißt, er hat keine Waffe.',None,.35),
('n15','B','Und für wie viele Personen?',None,.25),
('n16','F','Nur für zwei.',None,.3),
('n17','T','Dann ist er allein mit ihr.',None,.45),
('n18','M','Das dauert zu lange!',None,.3),
('n19','B','Ich finde die Tür nicht. Machen Sie bitte das Licht an.',None,.35),
('n20','M','Kein Licht!',None,.35),
('n21','F','Zu spät.',None,1.3),
('n22','T','Dritter Stock. Das helle Fenster.',None,.2),
('n23','O','Wir sehen es. Zugriff!',None,.35),
('n24','P','Polizei! Auf den Boden!',None,.8),
('n25','M','Um die Frau ging es doch gar nicht.',None,.3),
('n26','O','Worum ging es dann?',None,.4),
('n27','M','Um den Nachtbus.',None,1.1),
('n28','T','Das Licht ist an, Lena.',None,.35),
('n29','T','Dieses Mal habe ich gewartet.',None,1.5),
('n30','L','Ich weiß. Ich habe es gesehen.',None,1.2),
('n31','T','Lena?',None,.6),
('n32','L','Nicht umdrehen.',None,.6),
('n33','L','Fahren Sie los. Der dritte steht vor der Tür.',None,.5),
('q1','-',3.6,None,0)]
SFX2['bus2']=[('n1',-.1,'click'),('n2',('e',.0),'hit'),('n3',('e',.05),'heart'),('n4',0,'wisch'),('n5',('e',.15),'tuerbus'),('n5',('e',.8),'step'),('n5',('e',1.15),'step'),('n6',-.2,'hit'),('n6',('e',.2),'klingel'),('n8',('e',.0),'heart'),('n9',('e',.1),'step'),('n9',('e',.4),'click'),('n10',('e',.05),'heart'),('n11',-.1,'wisch'),('n14',-.1,'hit'),('n17',-.1,'hit'),('n18',-.1,'wisch'),('n19',('e',-.3),'riser'),('n20',-.05,'hit'),('n21',('e',.15),'schloss'),('n21',('e',.2),'hit'),('n22',-.1,'wisch'),('n23',('e',.05),'siren2'),('n24',-.12,'thud'),('n24',('e',.2),'klick2'),('n27',-.1,'heart'),('n27',('e',.05),'hit'),('n27',('e',.55),'wind'),('n29',('e',.35),'tuerbus'),('n29',('e',1.0),'schloss'),('n30',('e',.1),'hit'),('n30',('e',.5),'heart'),('n31',('e',.1),'heart'),('n32',('e',.0),'riser'),('n33',('e',.0),'hit'),('q1',.3,'heart'),('q1',.9,'knock'),('q1',1.7,'hit')]
def stimmung2(P,n):                                  # dunkler Dauerton, Regen, Puls beim Klingel-Dialog, warme Töne am Foto, dann Stille
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1)
    d=sum(np.sin(2*np.pi*f*tt+.8*np.sin(2*np.pi*.09*tt*k))*a for k,(f,a) in enumerate(((58.27,.5),(58.7,.35),(69.3,.16),(116.5,.16),(87.3,.12)),1))*(.75+.25*np.sin(2*np.pi*.11*tt))
    span=.7+.3*r(P['n5']['s'],P['n6']['s'])+.4*r(P['n17']['s'],P['n21']['s'])-.8*r(P['n24']['e'],P['n25']['s'])+.4*r(P['n26']['e'],P['n27']['e'])-.55*r(P['n28']['s']-.4,P['n28']['s'])+.9*r(P['n29']['e'],P['n32']['e'])
    rain=(rng.uniform(-1,1,n)-lp(rng.uniform(-1,1,n),3))*.010+lp(rng.uniform(-1,1,n),12)*.05
    mu=d*.17*span+rain*np.clip(r(0,.3),0,1)
    pl=np.clip(r(P['n9']['e'],P['n11']['s'])-r(P['n21']['e'],P['n21']['e']+.4),0,1)
    mu+=np.exp(-7*((tt*66/60)%1))*np.sin(2*np.pi*49*tt)*.18*pl
    t=.8;k=0
    while t<P['n24']['s']: add(mu,pluck((233.1,277.2,261.6,349.2,220)[k%5],2.6,1.6),t,.05); t+=(2.6,3.4,2.2)[k%3];k+=1
    t=P['n28']['s']-.4;k=0
    while t<P['n29']['e']+.6: add(mu,pluck((233.1,277.2,349.2,415.3)[k%4],2.8,1.3),t,.085); add(mu,pluck((116.5,87.3)[k//2%2],3,1.1),t,.07 if k%2==0 else 0); t+=1.0;k+=1
    return mu
W3['shem']=W3['oma']
_neu={'o1':('Ich und Memo haben heimlich Schem Schem.','Ich und Memo haben heimlich Shem Shem.'),'o2':('Das ganze Päckchen. Und sein Papa ist Polizist.',None),'o5':('Schnell! Das Schem Schem in das Polizeiauto. Klappe zu!','Schnell! Das Shem Shem in das Polizeiauto. Klappe zu!'),'o11':('Aber ich denke nur an das Schem Schem.','Aber ich denke nur an das Shem Shem.'),'o13':('Warum ist der Kleine so weiß im Gesicht?',None),'o28':('Da ist ja mein Mehl!',None),'o29':('Oma macht daraus neue Knödel. Für die ganze Wache.',None),'o33':('Liebe. Und ganz viel Mehl.',None),'o34':('Oma, das heißt Schem Schem!','Oma, das heißt Shem Shem!'),'o35':('Das Wort habt ihr doch von mir.',None)}
EP2['shem']=[(i,w,*_neu.get(i,(a,b)),p) for i,w,a,b,p in EP2['oma']]
SFX2['shem']=[x for x in SFX2['oma'] if not (x[0]=='o1' and x[2]=='mampf')]+[('o1',.45,'plopp'),('o1',1.2,'plopp')]
W3['show']={'E':(8,1.04,1.2,1.08),'H':(5,1.0,1.18,1.12),'M':(9,1.04,1.14,1.05),'O':(1,1.08,1.0,1.2),'F':(6,.95,1.08,1.08)}
EP2['show']=[
('h1','E','Du bist komplett auf Schem und platzt live in die größte Quizshow.','Du bist komplett auf Shem und platzt live in die größte Quizshow.',.04),
('h2','E','Du schiebst den Kandidaten vom Stuhl und brüllst:',None,.02),
('h3','H','Weg da! Jetzt spielt Horst!',None,.08),
('h4','E','Der Moderator liest die erste Frage vor.',None,.03),
('h5','M','Welches Tier macht ...',None,.0),
('h6','H','Die Kuh!',None,.1),
('h7','E','Richtig! Bei Frage zwei bist du fertig, da sucht er noch die Karte.','Richtig! Bei Frage 2 bist du fertig, da sucht er noch die Karte.',.04),
('h8','E','Frage drei, richtig. Frage vier, richtig. Frage fünf löst du im Handstand.','Frage 3, richtig. Frage 4, richtig. Frage 5 löst du im Handstand.',.04),
('h9','E','Das Publikum vergisst zu atmen.',None,.06),
('h10','M','Möchten Sie jemanden anrufen?',None,.05),
('h11','H','Ja! Und zwar mich!',None,.03),
('h12','E','Du rufst dich an. Und du gehst ran.',None,.08),
('h13','E','Bei Frage zwölf schwitzt der Moderator durch den Anzug.','Bei Frage 12 schwitzt der Moderator durch den Anzug.',.06),
('h14','E','Letzte Frage. Eine Million Euro. Das Licht geht aus.','Letzte Frage. 1 Million Euro. Das Licht geht aus.',.3),
('h15','E','Du schläfst kurz ein, wachst auf und sagst:',None,.04),
('h16','H','Die Antwort ist B!',None,.08),
('h17','E','Und der ganze Saal explodiert vor Konfetti.',None,.04),
('h18','E','Sie bringen dir den Scheck. Du sagst:',None,.03),
('h19','H','Ist das mein Trinkgeld?',None,.06),
('h20','M','Mehr haben wir nicht!',None,.05),
('h21','H','Dann kaufe ich die Show!',None,.06),
('h22','E','Du kaufst die Show. Dann den Sender. Dann den Satelliten.',None,.06),
('h23','E','Mama ruft an.',None,.03),
('h24','O','Junge! Warum bist du auf jedem Kanal?',None,.05),
('h25','H','Mama! Ich bin jetzt das Fernsehen!',None,.06),
('h26','E','Du feuerst alle und machst deine eigene Show:',None,.04),
('h27','H','Wer wird Schem-Millionär?','Wer wird Shem-Millionär?',.06),
('h28','E','Du stellst die Frage. Du antwortest. Du gewinnst. Und bist neidisch auf dich.',None,.08),
('h29','E','Dann klingelt das Telefon.',None,.05),
('h30','F','Hier ist das Finanzamt.',None,.25),
('h31','H','Moment! Eine Sekunde!',None,.05),
('h32','E','Du zahlst alles zurück. Mit der Geldkanone.',None,.05),
('h33','E','Und am Ende schuldet das Finanzamt dir Geld.',None,1.0)]
SFX2['show']=[('h1',('e',-1.5),'whoosh'),('h1',('e',-1.0),'thud'),('h2',.1,'whoosh'),('h2',.9,'boing'),('h3',-.05,'hit2'),('h4',0,'whoosh'),('h6',-.05,'ding'),('h7',0,'ding'),('h7',.8,'whoosh'),('h8',.6,'ding'),('h8',1.7,'ding'),('h8',2.4,'whoosh'),('h9',0,'whoosh'),('h9',('e',-.2),'trom2'),('h10',-.05,'pop'),('h11',-.05,'klingel'),('h12',.8,'pop'),('h13',0,'whoosh'),('h13',.9,'plopp'),('h14',.0,'trom2'),('h14',.9,'trom2'),('h14',('e',-.5),'riser2'),('h14',('e',.0),'hit2'),('h15',.3,'boing'),('h16',-.05,'hit2'),('h17',-.05,'tada'),('h17',.7,'plopp'),('h18',0,'whoosh'),('h19',-.05,'rip'),('h20',-.05,'boing'),('h21',-.05,'hit2'),('h22',.0,'ding'),('h22',1.0,'ding'),('h22',2.0,'ding'),('h23',-.1,'klingel'),('h24',-.05,'whoosh'),('h25',-.05,'pop'),('h26',.1,'plopp'),('h26',.5,'plopp'),('h27',-.05,'tada'),('h28',.0,'pop'),('h28',.9,'pop'),('h28',1.7,'ding'),('h28',2.6,'boing'),('h29',-.1,'klingel'),('h30',-.05,'hit2'),('h31',-.05,'whoosh'),('h32',1.4,'plopp'),('h32',1.7,'plopp'),('h32',2.0,'plopp'),('h33',0,'whoosh'),('h33',('e',.05),'tada')]
def elektro(P,n):                                    # eigene schnelle Synthie-Pop-Musik (128 Schläge je Minute, a-Moll), Stopps vor Pointen
    mu=np.zeros(n);b=60/128;t=0;k=0;ak=[(55,(220,262,330)),(43.65,(175,220,262)),(65.4,(196,262,330)),(49,(196,247,294))];mel=[880,0,784,880,0,1047,988,784,880,0,659,784,0,659,587,659]
    saw=lambda f,d,q:lp(((np.arange(int(d*SR))/SR*f)%1)*2-1,q)*np.minimum(1,np.arange(int(d*SR))/SR*200)*np.exp(-np.arange(int(d*SR))/SR*(3/d))
    kick=lambda:(lambda x:np.sin(2*np.pi*(48*x+7*(1-np.exp(-28*x))))*np.exp(-11*x))(t_(.28))
    stop=[(P['h14']['e']-.05,P['h16']['s']),(P['h19']['s']-.05,P['h19']['e']+.05),(P['h30']['s']-.05,P['h31']['s'])]
    while t<n/SR-.05:
        r,cc=ak[(k//4)%4]
        if not any(a<=t<z for a,z in stop):
            add(mu,kick(),t,.42)
            for q in range(4): add(mu,saw(r*(2 if q%2 else 1)*2,b/4*.95,6),t+q*b/4,.13)
            for f in cc: add(mu,saw(f,b*.45,4),t+b/2,.05); add(mu,saw(f*1.006,b*.45,4),t+b/2,.04)
            if k%2: add(mu,lp(noise(.12),2)*np.exp(-28*t_(.12)),t,.30)
            add(mu,noise(.03)*np.exp(-110*t_(.03)),t+b/2,.10)
            for q in range(2):
                m=mel[(k*2+q)%16]
                if m and k>=8: add(mu,pluck(m,.35,8),t+q*b/2,.085)
        t+=b;k+=1
    return mu
W3['laterne']={'K':(7,1.12,.96,1.05),'T':(2,1.02,1.08,1.08),'N':(9,.9,1.02,1.12),'X':(6,.84,.88,1.1),'D':(5,1.1,1.0,1.0),'Z':(5,1.1,.95,1.05)}
EP2['laterne']=[
('l1','K','Jonas! Warum zählt mein Handy rückwärts?',None,.35),
('l2','X','Neun. Vier. Eins.',None,.3),
('l3','T','Alle Handys weg! Sofort!',None,1.5),
('l4','X','Frau Winter, bitte in die Turnhalle. Frau Winter.',None,.5),
('l5','T','Alle unter die Tische! Weg von den Fenstern!',None,.6),
('l6','K','Wer ist Frau Winter?',None,.3),
('l7','T','Es gibt hier keine Frau Winter.',None,.8),
('l8','K','Da steht ein Mann mit einer Laterne.',None,2.6),
('l9','N','Keiner geht raus! Keiner!',None,.35),
('l10','K','Herr Novak? Was machen Sie hier?',None,.25),
('l11','N','Türen abschließen. Er ist schon im Haus.',None,1.5),
('l12','X','Guten Morgen, zehn a. Ich suche Jonas Keller.','Guten Morgen, 10a. Ich suche Jonas Keller.',.6),
('l13','K','Jonas, warum kennt der deinen Namen?',None,.3),
('l14','-',4.2,None,0),
('l15','Z','Ich mache dir die Tür auf.','.fua rüT eid rid ehcam hcI',.35),
('l16','K','Seit wann redest du rückwärts?',None,.25),
('l17','D','Das mache ich gar nicht.',None,.35),
('l18','N','Nicht zuhören! Ohren zu!',None,.7),
('l19','X','Danke, Jonas. Jetzt fehlen nur noch drei.',None,.7),
('l20','K','Herr Novak, kennen Sie den Mann?',None,.45),
('l21','N','Er war hier mal Lehrer.',None,.7),
('l22','N','Jonas, du kommst jetzt mit mir. Oder du bleibst hier und wartest auf ihn.',None,.4),
('q1','-',4.8,None,0)]
SFX2['laterne']=[('l1',-.05,'wisch'),('l2',-.15,'hit'),('l3',-.1,'wisch'),('l4',('e',.1),'heart'),('l5',1.5,'click'),('l5',1.55,'hit'),('l7',('e',.1),'heart'),('l8',-.1,'wisch'),('l8',('e',.3),'riser'),('l8',('e',1.5),'hit'),('l9',-.75,'tuer'),('l9',-.05,'hit'),('l10',-.1,'wisch'),('l11',('e',.1),'schloss'),('l11',('e',.5),'heart'),('l13',-.15,'wisch'),('l14',3.2,'heart'),('l15',-.1,'riser'),('l16',-.1,'hit'),('l18',-.1,'hit'),('l19',('e',.0),'heart'),('l20',-.1,'wisch'),('l21',('e',.0),'hit'),('l22',('e',-1.2),'riser'),('q1',0,'hit'),('q1',1.0,'click'),('q1',1.6,'click')]
_S9b=S
def S(n):
    if n=='platsch': t=t_(1.1); return (lp(noise(1.1),4)*np.exp(-5*t)*1.6+lp(noise(1.1),22)*np.exp(-3.2*t)*2.4)*np.minimum(1,t*90)
    if n=='pfeife': t=t_(.75); return np.sin(2*np.pi*(2650*t)+3*np.sin(2*np.pi*34*t))*np.minimum(1,t*60)*np.clip((.75-t)*12,0,1)*.42
    if n=='tropf': t=t_(.16); return np.sin(2*np.pi*(700*t+2600*t*t))*np.exp(-26*t)*.7
    if n=='tritt': t=t_(.5); return (np.sin(2*np.pi*62*t)*np.exp(-9*t)+.5*np.sin(2*np.pi*410*t)*np.exp(-16*t)+.3*np.sin(2*np.pi*663*t)*np.exp(-12*t))*1.3
    if n=='rutsch': t=t_(3.2); return (lp(noise(3.2),3)*.5+lp(noise(3.2),14)*1.2)*np.minimum(1,t*3)*np.clip((3.2-t)*3,0,1)*(.7+.3*np.sin(2*np.pi*2.3*t))
    if n=='brett': t=t_(.3); return (np.sin(2*np.pi*88*t)*np.exp(-18*t)+lp(noise(.3),10)*np.exp(-30*t))*1.2
    if n=='nach': t=t_(.4); return (np.sin(2*np.pi*1175*t)*np.exp(-9*t)+np.sin(2*np.pi*1568*t)*np.exp(-9*np.maximum(0,t-.1))*(t>.1))*.4
    return _S9b(n)
_say0=say
def say(who,txt):
    x=_say0(who,txt)
    if FOLGE in ('laterne','bad','reise') and who=='X':                    # Lautsprecher: schmal, leicht verzerrt, mit Hall
        y=np.asarray(x,float); y=lp(y,5); y=y-lp(y,60); y=np.tanh(y*3.2)*.5; z=np.zeros(len(y)+int(.4*SR))
        for d,a in ((0,1),(.07,.32),(.14,.2),(.23,.12)): i=int(d*SR); z[i:i+len(y)]+=y*a
        return z*.9
    if FOLGE=='laterne' and who=='Z': return np.asarray(x)[::-1]*.95
    return x
def grusel(P,n):                                     # Klassenraum-Summen, Durchsage-Gong, tiefer Dauerton, Spieluhr, Herzschlag
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1); aus=P['l5']['s']+1.5
    mu=np.sin(2*np.pi*100*tt)*.012*(1-r(aus,aus+.05))+lp(rng.uniform(-1,1,n),12)*.04
    d=sum(np.sin(2*np.pi*f*tt+.7*np.sin(2*np.pi*.08*tt*k))*a for k,(f,a) in enumerate(((49,.5),(49.5,.4),(58.27,.2),(73.4,.16),(98,.14)),1))
    mu+=d*.17*(.35+.45*r(aus,aus+2)+.5*r(P['l8']['e'],P['l8']['e']+2)-.5*r(P['l9']['s'],P['l9']['s']+.5)+.4*r(P['l15']['s'],P['l18']['s'])-.5*r(P['l20']['s'],P['l21']['s'])+.6*r(P['l22']['s'],P['l22']['e']))
    for q in ('l4','l12'):
        for i,f in enumerate((659,523)): add(mu,pluck(f,1.6,2.2),P[q]['s']-1.15+i*.45,.34)
    mel=(659,0,587,523,587,0,494,440,0,523,494,392,440,0,0,0);t=P['l14']['s']+.1;k=0
    while t<P['l19']['e']: 
        f=mel[k%16]
        if f: add(mu,pluck(f*2,1.8,2.4),t,.17 if t<P['l15']['s'] else .07)
        t+=.27+.012*(k%5);k+=1
    pl=r(P['l9']['e'],P['l11']['s']); mu+=np.exp(-8*((tt*70/60)%1))*np.sin(2*np.pi*46*tt)*.16*pl
    return mu
W3['bad']={'K':(3,1.2,1.0,1.08),'D':(5,1.12,1.0,1.05),'B':(9,.98,1.04,1.12),'X':(6,.86,.92,1.12),'E':(8,1.12,1.0,1.05),'F':(2,1.0,.9,1.05)}
EP2['bad']=[
('b1','B','Achtung! Alle raus aus dem Wasser!',None,.9),
('b2','X','Regel eins. Bleib im Wasser. Er ist kein Bademeister.','REGEL 1. Bleib im Wasser. Er ist kein Bademeister.',.35),
('b3','K','Tim, alle gehen raus!',None,.3),
('b4','K','Auf seinem Schild steht Olaf. Vorhin hieß er noch Sven.',None,.8),
('b5','X','Regel zwei. Schau zum Hochsitz.','REGEL 2. Schau zum Hochsitz.',.9),
('b6','K','Der echte Bademeister bewegt sich nicht.',None,.5),
('b6b','K','Tim, das ist eine Puppe!',None,.5),
('b7','B','Ihr zwei! Raus da! Letzte Warnung!',None,1.2),
('b8','K','Die Umkleide ist abgeschlossen!',None,.5),
('b9','E','Hilfe! Macht die Tür auf!',None,.3),
('b10','K','Das ist Emil! Er ist eingesperrt!',None,.8),
('b11','X','Regel drei. Tauch unter die Brücke. Kein Laut.','REGEL 3. Tauch unter die Brücke. Kein Laut.',3.4),
('b12','K','Wo ist er?',None,.5),
('b13','D','Genau über uns.',None,3.0),
('b14','X','Regel vier. Lauf auf den Turm. Nimm die blaue Rutsche.','REGEL 4. Lauf auf den Turm. Nimm die blaue Rutsche.',.4),
('b15','K','Da ist die Treppe! Komm!',None,1.9),
('b16','K','Tim, schau mal runter. Das ist Frau Sommer!',None,.4),
('b17','K','Sie gibt ihm die Schlüssel!',None,.6),
('b18','B','Ihr kommt hier nicht weg!',None,.4),
('b19','D','Los, Mia! Rutsch!',None,2.6),
('b20','K','Da ist ein Gitter! Es ist zu!',None,.4),
('b21','D','Die Nummer hat uns reingelegt.',None,.6),
('b22','B','Ich bin direkt hinter euch.',None,2.9),
('b23','B','Hört nicht auf das Handy! Jede Regel hat euch von den anderen weggebracht.',None,.9),
('b24','X','Regel fünf. Er lügt. Nimm die Hand von Frau Sommer.','REGEL 5. Er lügt. Nimm die Hand von Frau Sommer.',.5),
('b25','F','Kommt, Kinder. Gebt mir eure Hand.',None,.8),
('b26','X','Regel sechs. Schau, wem diese Nummer gehört.','REGEL 6. Schau, wem diese Nummer gehört.',1.1),
('b27','K','Tim, das ist deine eigene Nummer.',None,1.0),
('q1','-',5.0,None,0)]
SFX2['bad']=[('b1',-.1,'pfeife'),('b1',('e',.05),'pfeife'),('b3',-.1,'wisch'),('b4',0,'wisch'),('b5',('e',.0),'riser'),('b6',-.05,'wisch'),('b6b',-.15,'hit'),('b7',-.15,'pfeife'),('b7',('e',.2),'platsch'),('b8',-.35,'knock'),('b9',-.4,'knock'),('b9',('e',.0),'knock'),('b10',-.1,'hit'),('b11',('e',.3),'platsch'),('b12',-.25,'tropf'),('b13',-.3,'tropf')]+[('b13',('e',.25+i*.48),'brett') for i in range(5)]+[('b13',('e',2.5),'heart'),('b15',-.1,'wisch')]+[('b15',('e',.1+i*.26),'brett') for i in range(6)]+[('b16',-.1,'wisch'),('b17',('e',.0),'hit'),('b18',-.1,'hit'),('b19',('e',.1),'rutsch'),('b20',-.2,'tritt'),('b21',('e',.1),'heart'),('b22',-.3,'tritt'),('b22',('e',.3),'tritt'),('b22',('e',.9),'tritt'),('b22',('e',1.4),'tritt'),('b22',('e',1.6),'platsch'),('b23',-.4,'tropf'),('b25',-.1,'wisch'),('b26',('e',-.1),'riser'),('b27',-.15,'hit'),('b27',('e',.0),'heart'),('q1',0,'hit'),('q1',1.0,'click'),('q1',1.6,'click')]+[(b,-.32,'nach') for b in ('b2','b5','b11','b14','b24','b26')]
def jagd(P,n):                                       # treibender Bass (108 Schläge), Wasserrauschen, unter Wasser dumpf, Stille unter der Brücke
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1); mu=np.zeros(n)
    d=sum(np.sin(2*np.pi*f*tt+.6*np.sin(2*np.pi*.1*tt*k))*a for k,(f,a) in enumerate(((55,.5),(55.4,.4),(65.4,.22),(82.4,.18),(110,.12)),1))
    tauch=(P['b11']['e']+.35,P['b12']['s']-.3); still=(P['b12']['s']-.3,P['b14']['s']-.4)
    mu+=d*.15*(.45+.4*r(P['b5']['e'],P['b7']['s'])+.4*r(P['b14']['s'],P['b19']['s'])+.4*r(P['b26']['s'],P['q1']['s']))
    b=60/108;t=0;k=0;bs=(55,55,65.4,55,49,49,65.4,73.4)
    while t<n/SR-.3:
        ruhe=still[0]<=t<still[1] or P['b22']['e']+1.7<=t<P['b24']['s'] or P['b26']['e']<=t<P['b27']['e']+.4
        if not ruhe:
            for q in range(4): add(mu,pluck(bs[(k//4)%8]*(2 if q==3 else 1),.22,14),t+q*b/4,.17)
            add(mu,noise(.04)*np.exp(-90*t_(.04)),t+b/2,.07)
            if k%2==0: add(mu,np.sin(2*np.pi*52*t_(.25))*np.exp(-14*t_(.25)),t,.35)
        if k%8==0: add(mu,pluck((440,523,415,494)[(k//8)%4],2.4,1.8),t,.05)
        t+=b;k+=1
    w=np.clip(np.minimum((tt-tauch[0])*8,(tauch[1]-tt)*8),0,1); mu=mu*(1-w)+lp(mu,40)*2.2*w
    mu+=lp(rng.uniform(-1,1,n),20)*(.05+.10*w)*(.7+.3*np.sin(2*np.pi*.4*tt)); return mu
W3['reise']={'K':(3,1.2,1.0,1.08),'M':(7,1.14,1.0,1.05),'D':(5,1.12,1.0,1.05),'G':(9,.94,1.0,1.12),'X':(6,.86,.92,1.12),'H':(2,1.0,.94,1.08)}
EP2['reise']=[
('r1','K','Leo, das ist nicht unser Fahrer!',None,.25),
('r2','M','Stimmt! Wo ist denn Herr Brandt?',None,.35),
('r3','G','Herr Brandt ist krank. Alle Handys in den Eimer!',None,.8),
('r4','X','Regel eins. Gib dein Handy nicht ab. Sag, es ist kaputt.','REGEL 1. Gib dein Handy nicht ab. Sag, es ist kaputt.',.35),
('r5','K','Er kommt! Versteck das Handy!',None,.8),
('r6','G','Dein Handy. Sofort.',None,.35),
('r7','D','Das ist leider kaputt.',None,.3),
('r8','M','Das fällt ihm jeden Tag runter.',None,1.3),
('r9','K','Er ist weg. Warum schläft Frau Krüger?',None,.3),
('r10','M','Sie hat seinen Tee getrunken.',None,.5),
('r11','K','Zum Zoo geht es links. Warum fahren wir auf die Autobahn?',None,.9),
('r12','X','Regel zwei. Schau aus dem Fenster. Tu so, als wäre nichts.','REGEL 2. Schau aus dem Fenster. Tu so, als wäre nichts.',.7),
('r13','G','Achtundzwanzig Schüler. Um zwölf sind wir am Tunnel.','28 Schüler. Um zwölf sind wir am Tunnel.',.4),
('r14','K','Welcher Tunnel?',None,.6),
('r15','G','Gibt es da hinten ein Problem?',None,.5),
('r16','M','Nein, nein! Mir ist nur schlecht!',None,.5),
('r17','D','Ich rufe jetzt die Polizei.',None,.8),
('r18','X','Regel drei. Nicht anrufen. Er hört mit.','REGEL 3. Nicht anrufen. Er hört mit.',.9),
('r19','X','Regel vier. Wenn er aussteigt, zieh den roten Hebel.','REGEL 4. Wenn er aussteigt, zieh den roten Hebel.',.4),
('r20','K','Und was ist mit den anderen?',None,.3),
('r21','D','Wir holen Hilfe.',None,.9),
('r22','G','Ich muss tanken. Keiner bewegt sich!',None,1.4),
('r23','D','Jetzt! Der Hebel!',None,1.5),
('r24','K','Lauft! Zum Laden mit dem Licht!',None,1.0),
('r25','G','Kommt sofort zurück!',None,.6),
('r26','K','Bitte helfen Sie uns! Rufen Sie die Polizei!',None,.7),
('r27','H','Ich weiß. Ich habe auf euch gewartet.',None,.6),
('r28','M','Sie haben auf uns gewartet?',None,.4),
('r29','H','Ich schreibe dir seit heute Morgen, Leo.',None,.7),
('r30','K','Woher kennen Sie seinen Namen?',None,.7),
('r31','M','Der Bus fährt weg! Mit allen anderen!',None,.5),
('r32','H','Lass ihn fahren. Setzt euch hin.',None,.9),
('r33','X','Regel fünf. Raus aus dem Laden. Sofort!','REGEL 5. Raus aus dem Laden. Sofort!',.8),
('r34','D','Die Regeln kommen nicht von Ihnen!',None,.7),
('r35','H','Setz dich hin, Leo.',None,.9),
('q1','-',5.0,None,0)]
SFX2['reise']=[('r1',-.05,'wisch'),('r3',-.1,'wisch'),('r5',-.1,'wisch'),('r5',('e',.05),'tritt'),('r5',('e',.45),'tritt'),('r6',-.1,'hit'),('r8',('e',.2),'tritt'),('r8',('e',.6),'tritt'),('r9',-.1,'wisch'),('r10',('e',0),'heart'),('r11',-.1,'wisch'),('r13',-.15,'wisch'),('r14',-.1,'hit'),('r15',-.15,'hit'),('r16',-.1,'wisch'),('r17',.2,'click'),('r17',.6,'click'),('r17',('e',.0),'riser'),('r20',-.1,'wisch'),('r21',('e',.2),'bremse'),('r22',('e',.3),'tuerbus'),('r23',-.1,'hit'),('r23',('e',.05),'siren2'),('r23',('e',.5),'tuerbus'),('r24',-.1,'wisch'),('r24',('e',.0),'lauf'),('r25',-.1,'hit'),('r26',-.2,'knock'),('r27',-.15,'hit'),('r29',('e',-.1),'heart'),('r31',-.2,'wisch'),('r32',('e',.1),'riser'),('r34',-.15,'hit'),('r34',('e',.0),'heart'),('r35',-.1,'hit'),('r35',('e',.2),'schloss'),('q1',0,'hit'),('q1',1.0,'click'),('q1',1.6,'click')]+[(b,-.32,'nach') for b in ('r4','r12','r18','r19','r33')]
def fahrt(P,n):                                      # Motorbrummen im Bus, tickender Puls (100 Schläge), Flucht mit Trommeln, im Laden Neonröhre und Stille
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1); raus=P['r23']['e']+1.0; rein=P['r26']['e']+.5; mu=np.zeros(n)
    bus=1-r(raus,raus+.4); mu+=bus*(np.sin(2*np.pi*41*tt+.8*np.sin(2*np.pi*5.5*tt))*.10+lp(rng.uniform(-1,1,n),30)*.16)
    d=sum(np.sin(2*np.pi*f*tt+.6*np.sin(2*np.pi*.09*tt*k))*a for k,(f,a) in enumerate(((51.9,.5),(52.3,.4),(61.7,.22),(77.8,.18),(103.8,.1)),1))
    mu+=d*.16*(.35+.4*r(P['r10']['s'],P['r13']['s'])-.3*r(raus,raus+1)+.5*r(rein,P['r29']['s'])+.4*r(P['r33']['s'],P['q1']['s']))
    mu+=np.sin(2*np.pi*100*tt)*.014*r(rein-.5,rein)
    b=.6;t=0;k=0
    while t<n/SR-.3:
        fl=P['r23']['s']<=t<rein; still=rein<=t<P['r33']['s'] or P['r15']['s']-.3<=t<P['r16']['s']
        if not still:
            add(mu,noise(.03)*np.exp(-120*t_(.03)),t,.09); add(mu,noise(.03)*np.exp(-120*t_(.03)),t+b/2,.05)
            for q in range(4): add(mu,pluck((51.9,51.9,61.7,46.2)[(k//4)%4]*(2 if q%2 else 1),.2,15),t+q*b/4,.2 if fl else .11)
            if fl: add(mu,np.sin(2*np.pi*55*t_(.22))*np.exp(-15*t_(.22)),t,.5); add(mu,np.sin(2*np.pi*70*t_(.2))*np.exp(-18*t_(.2)),t+b/2,.3)
        elif k%4==0: add(mu,pluck((415,392,415,370)[(k//4)%4],2.2,1.8),t,.05)
        t+=b;k+=1
    return mu
W3['augen']={'J':(3,1.12,1.06,1.08),'E':(8,1.02,1.12,1.08),'C':(8,1.5,1.12,1.12),'M':(1,1.06,1.04,1.08),'V':(6,.98,1.06,1.12),'P':(2,.98,1.02,1.12)}
EP2['augen']=[
('a1','J','Timo, ich hab vergessen, dir was zu sagen.',None,.15),
('a2','J','Meine Mutter ist bei der Polizei.',None,.55),
('a3','E','Was? Und das sagst du mir jetzt?',None,.3),
('a4','C','Ich ziehe heute noch aus!',None,.9),
('a5','M','Herzlich willkommen! Kommt rein, kommt rein!',None,.35),
('a6','V','Das Shem gehört meinem Sohn!',None,.45),
('a7','E','Papa! Die sind zum Essen hier!',None,.4),
('a8','P','Was genau gehört Ihrem Sohn?',None,.6),
('a9','V','Die Zukunft. Die Zukunft gehört meinem Sohn.',None,.8),
('a10','P','Was ist mit euren Augen? Die sind ja rot!',None,.35),
('a11','J','Wir haben Zwiebeln geschnitten.',None,.4),
('a12','P','Und Sie? Warum haben Sie rote Augen?',None,.4),
('a13','V','Ich habe zugeschaut.',None,.45),
('a14','P','Es gibt aber Pizza. Ganz ohne Zwiebeln.',None,.5),
('a15','V','Deswegen weine ich ja!',None,.6),
('a16','P','Und was riecht hier so komisch?',None,.35),
('a17','E','Das ist der Papagei.',None,.35),
('a18','C','Jedes Mal bin ich das! Ich war drei Tage gar nicht hier!',None,.7),
('a19','P','Moment. Euer Papagei kann sprechen?',None,.35),
('a20','V','Sie hören den auch? Gott sei Dank! Ich dachte, ich werde verrückt.',None,.4),
('a21','C','Tu nicht so! Erzähl denen mal, woher du sie kennst.',None,.5),
('a22','J','Mama? Ihr kennt euch?',None,.6),
('a23','V','Weißt du noch? Damals. Die Nacht im Zoo.',None,.4),
('a24','P','Kein Wort! Nicht vor den Kindern!',None,.4),
('a25','E','Welche Nacht im Zoo?',None,.6),
('a26','C','Soll ich denen erzählen, aus welchem Käfig ihr mich geklaut habt?',None,.5),
('a27','J','Was?!',None,.3),
('q1','-',2.0,None,0)]
SFX2['augen']=[('a1',-.05,'pop'),('a2',('e',.0),'hit2'),('a3',-.05,'boing'),('a4',-.05,'whoosh'),('a4',('e',.1),'klingel'),('a5',-.1,'whoosh'),('a6',-.1,'thud'),('a6',('e',.0),'hit2'),('a7',-.05,'boing'),('a8',-.05,'whoosh'),('a9',.0,'pop'),('a9',('e',.05),'ding'),('a10',-.05,'whoosh'),('a11',-.05,'pop'),('a12',-.05,'whoosh'),('a13',('e',.05),'boing'),('a14',-.05,'pop'),('a15',-.05,'plopp'),('a15',('e',.05),'trom2'),('a16',-.05,'whoosh'),('a17',-.05,'pop'),('a18',-.1,'hit2'),('a18',.1,'boing'),('a19',-.05,'whoosh'),('a20',-.05,'pop'),('a20',('e',-.1),'ding'),('a21',-.1,'hit2'),('a22',-.05,'whoosh'),('a23',-.05,'pop'),('a24',-.1,'thud'),('a25',-.05,'whoosh'),('a26',-.1,'riser2'),('a26',('e',.0),'hit2'),('a27',-.05,'boing'),('q1',0,'hit2')]
def disco(P,n):                                      # eigene Elektro-Pop-Musik (124 Schläge, d-Moll), stoppt bei den peinlichen Pausen
    mu=np.zeros(n);b=60/124;t=0;k=0;stop=[(P['a2']['e']-.05,P['a3']['s']),(P['a6']['e'],P['a7']['s']),(P['a8']['s'],P['a9']['e']),(P['a12']['e'],P['a13']['s']),(P['a18']['e'],P['a19']['e']),(P['a22']['e'],P['a23']['s']),(P['a25']['e'],P['a26']['e'])]
    ak=((73.4,(294,349,440)),(58.3,(233,294,349)),(87.3,(262,349,440)),(65.4,(262,330,392)));mel=(587,0,523,587,0,440,0,523,587,0,698,659,0,587,523,0)
    while t<n/SR-.3:
        if not any(a<=t<e for a,e in stop):
            ba,ch=ak[(k//4)%4]; x=t_(.22); add(mu,np.sin(2*np.pi*(48*x+5*(1-np.exp(-30*x))))*np.exp(-13*x),t,.42)
            add(mu,noise(.05)*np.exp(-70*t_(.05)),t+b/2,.10)
            if k%2: add(mu,noise(.14)*np.exp(-28*t_(.14)),t,.15)
            for q in (0,.5,.75): add(mu,pluck(ba*(2 if q else 1),.2,12),t+q*b,.2)
            for f in ch: add(mu,pluck(f,.22,11),t+b/2,.055)
            if (k//8)%2:
                for q in (0,1):
                    m=mel[(k*2+q)%16]
                    if m: add(mu,pluck(m,.3,8),t+q*b/2,.075)
        t+=b;k+=1
    return mu
W3['faehre']={'E':(9,.92,1.0,1.1),'W':(6,.86,.94,1.1)}
EP2['faehre']=[
('f1','E','Du hast die letzte Fähre verpasst.',None,.3),
('f2','E','Der Hafen ist leer. Nur der Leuchtturmwärter ist noch da.',None,.3),
('f3','E','Plötzlich hörst du ein Nebelhorn.',None,1.3),
('f4','E','Aus dem Nebel kommt eine Fähre. Auf ihr steht die Nummer neun.',None,.4),
('f5','E','Der Wärter wird kreidebleich.',None,.3),
('f6','W','Nummer neun ist vor dreißig Jahren gesunken.',None,.5),
('f7','E','Dann siehst du es. Die Fähre schwimmt nicht.',None,.5),
('f8','E','Sie läuft. Auf langen, dünnen Beinen.',None,.5),
('f9','E','Das ist keine Fähre. Das ist ein Wesen.',None,.7),
('f10','E','Ihr müsst ins Hafenbüro. Dort steht das Funkgerät.',None,.25),
('f11','E','Achtzig Meter über den offenen Steg.',None,.3),
('f12','E','Der Wärter kennt die Regel: Der Leuchtturm blendet das Wesen.',None,.3),
('f13','E','Solange er leuchtet, sieht es euch nicht.',None,.4),
('f14','E','Ihr rennt los. Fünfzig Meter. Zwanzig.',None,.35),
('f15','E','Dann geht der Leuchtturm aus.',None,1.0),
('f16','E','Jetzt sieht es jede Bewegung.',None,.4),
('f17','E','Ihr bleibt stehen. Keiner atmet.',None,.6),
('f18','E','Eins.',None,.75),('f19','E','Zwei.',None,.75),('f20','E','Drei.',None,.8),
('f21','E','Das Licht springt wieder an. Ihr seid im Büro!',None,.3),
('f22','W','Hier Hafen Nordkap. Wir brauchen Hilfe!',None,.35),
('f23','E','Die Küstenwache schickt die Fähre zwei.',None,.3),
('f24','E','Ihr seid gerettet. Doch draußen ist Nummer neun verschwunden.',None,.5),
('f25','E','Der Sturm wird stärker. Echte Fähren schaukeln auf den Wellen.',None,.5),
('f26','E','Da kommen zwei Fähren aus dem Nebel. Auf beiden steht eine Zwei.',None,.4),
('f27','E','Beide öffnen ihre Rampe. Eine davon ist das Wesen.',None,.5),
('f28','E','In welche steigst du ein?',None,.3),
('q1','-',4.0,None,0)]
SFX2['faehre']=[('f1',-.05,'whoosh'),('f3',('e',.05),'horn'),('f4',-.05,'whoosh'),('f4',('e',-.1),'hit'),('f5',-.05,'hit'),('f7',-.05,'whoosh'),('f8',-.1,'tritt'),('f8',.5,'tritt'),('f8',1.1,'tritt'),('f8',1.7,'tritt'),('f9',('e',-.6),'hit'),('f10',-.05,'whoosh'),('f12',-.05,'whoosh'),('f14',-.05,'whoosh'),('f14',.2,'lauf'),('f15',('e',.0),'click'),('f15',('e',.05),'hit'),('f16',('e',.0),'heart'),('f17',('e',.0),'heart'),('f18',-.05,'hit'),('f18',.3,'heart'),('f19',-.05,'hit'),('f19',.3,'heart'),('f20',-.05,'hit'),('f20',.3,'heart'),('f21',-.05,'click'),('f21',.0,'riser2'),('f22',-.15,'nach'),('f24',('e',-.3),'hit'),('f25',-.05,'wind'),('f26',-.1,'horn'),('f26',('e',-.3),'hit'),('f27',-.05,'tuerbus'),('f28',-.05,'riser2'),('q1',0,'hit'),('q1',.5,'click'),('q1',.9,'click')]
_S10=S
def S(n):
    if n=='horn': t=t_(1.6); return np.tanh(sum(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*4*t))*a for f,a in ((87,.8),(88,.6),(174,.4),(261,.25),(348,.12))))*np.minimum(1,t*6)*np.clip((1.6-t)*3,0,1)*.6
    return _S10(n)
def nebel(P,n):                                      # Meer, tiefer Dauerton, Puls beim Rennen, völlige Stille wenn das Licht aus ist
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1); aus=P['f15']['e'];an=P['f21']['s']; st_=r(aus,aus+.08)*(1-r(an-.05,an))
    d=sum(np.sin(2*np.pi*f*tt+.7*np.sin(2*np.pi*.07*tt*k))*a for k,(f,a) in enumerate(((46.2,.5),(46.6,.4),(55,.22),(69.3,.18),(92.5,.12)),1))
    mu=d*.17*(.5+.4*r(P['f4']['s'],P['f9']['s'])-.3*r(P['f23']['s'],P['f24']['s'])+.5*r(P['f24']['e'],P['f28']['e']))
    mu+=lp(rng.uniform(-1,1,n),18)*(.10+.14*r(P['f25']['s'],P['f25']['e']))*(.6+.4*np.sin(2*np.pi*.17*tt))
    t=0;k=0;b=.56
    while t<n/SR-.3:
        if P['f10']['s']<=t<aus or P['f25']['s']<=t:
            for q in range(4): add(mu,pluck((46.2,46.2,55,41.2)[(k//4)%4]*(2 if q%2 else 1),.2,15),t+q*b/4,.17)
            add(mu,np.sin(2*np.pi*52*t_(.24))*np.exp(-14*t_(.24)),t,.32)
        elif k%4==0: add(mu,pluck((370,349,370,311)[(k//4)%4],2.6,1.6),t,.06)
        t+=b;k+=1
    return mu*(1-.97*st_)
_src=open('audio2.py').read(); _b=_src[_src.index('def build2'):_src.rindex('for e in sys.argv')].replace("P['p7']['s']","P[KIPP[ep]]['s']").replace("P[id]['s']+o,.36)","(P[id]['s']+o if not isinstance(o,tuple) else P[id]['e']+o[1]),.36)")
_b=_b.replace("    duck=1-","    if ep=='bus': mu=stimmung(P,n)\n    if ep=='bad': mu=jagd(P,n)\n    if ep=='reise': mu=fahrt(P,n)\n    if ep=='augen': mu=disco(P,n)\n    if ep=='faehre': mu=nebel(P,n)\n    if ep=='laterne': mu=grusel(P,n)\n    if ep=='show': mu=elektro(P,n)\n    if ep=='bus2': mu=stimmung2(P,n)\n    if ep in ('oma','shem'): mu=huepf(P,n)\n    duck=1-");exec(_b)
for e in _a or ['schule']: FOLGE=e; build2(e)
