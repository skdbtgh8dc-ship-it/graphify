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
# ---- ElevenLabs: Stimmen des Nutzers. VE[folge][rolle]=(Stimme, Regieanweisung, Lautstärke, Tempo). Der Schlüssel kommt aus den Network secrets, nie hier eintragen
ELV={'harry':'SOYHLrjzK2X1ezoPC6cr','callum':'N2lVS1w4EtoT3dr4eOWO','charlie':'IKne3meq5aSn9XLyUdCD','liam':'TX3LPaxmHKxFdv7VOQHJ','bill':'pqHfZKP75CvOlQylNhV4','eric':'cjVigY5qzO86Huf0OWal','will':'bIHbv24MWmeRgasZH58o','adam':'pNInz6obpgDQGcFmaJgB','asozial':'lryn0e97z3VQnqVPuKAg','kaan':'aTaj6nXgCGGQxP6HgAWP','lenny':'1v4EEmDK8lv1h5PIQPBD','gerhard':'AF3c6M1Rxx8bySdvd2FN','lisa':'fnEWQRqybvtowAMZuhpV','stofftier':'0bzVcjKKcXOd30njKFbJ','quirky':'D2z0vTYS2LVarc0bUt1u'}
VE={}
TEILE={}
HART={};KLANG=''                                              # HART[folge]: Rollen mit mehr Brust und Biss
def elf(txt,v,regie='',g=1.1,tempo=1.0,hoch=1.0):
    if (v,txt) in TEILE:                                      # ersten Satz aus einer fertigen Aufnahme schneiden
        x=elf(TEILE[v,txt],v,regie,g,tempo,hoch);e=np.convolve(np.abs(x),np.ones(1200)/1200,'same');p=len(txt)/len(TEILE[v,txt]);a,b=int(len(x)*max(.1,p-.17)),int(len(x)*min(.9,p+.2));k=a+int(np.argmin(e[a:b]));x=x[:k].copy();x[-300:]*=np.linspace(1,0,300);return x
    import subprocess,json
    b=json.dumps(dict(text=(f'[{regie}] ' if regie else '')+txt,model_id='eleven_v4',language_code='de'),ensure_ascii=False);f='proben/cache/el_'+hashlib.md5((ELV[v]+b).encode()).hexdigest()+'.mp3'
    if not os.path.exists(f):
        c=subprocess.run(['curl','-s','-m','90','-o',f+'.t','-w','%{http_code}','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{ELV[v]}?output_format=mp3_44100_128','-H','Content-Type: application/json','-d',b],capture_output=True,text=True).stdout
        if c!='200': raise SystemExit('ElevenLabs '+c+' '+open(f+'.t',errors='ignore').read()[:300])
        os.replace(f+'.t',f)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'aresample=44100,asetrate={int(44100*hoch)},aresample=44100,atempo={tempo/hoch}'+KLANG,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
    e=np.convolve(np.abs(x),np.ones(400)/400,'same');i=np.where(e>(.022 if KLANG else .012))[0];x=x[max(0,i[0]-300):i[-1]+900]
    return np.tanh(x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16)*.95*g
def say(who,txt):
    if who in VE.get(FOLGE,{}):
        global KLANG
        KLANG=',highpass=f=60,equalizer=f=130:t=q:w=.9:g=4,equalizer=f=420:t=q:w=1:g=-2.5,acompressor=threshold=.08:ratio=5:attack=4:release=90:makeup=2,volume=1.7,asoftclip=type=tanh:oversample=4,equalizer=f=2800:t=q:w=1:g=3.5,equalizer=f=5200:t=q:w=1:g=1.5' if who in HART.get(FOLGE,'') else ''
        return elf(txt,*VE[FOLGE][who])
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
    if n=='spritz': t=t_(.5);x=noise(.5);return (x-np.convolve(x,np.ones(6)/6,'same'))*np.sin(np.pi*t/.5)*.5
    if n=='piep': t=t_(.42); return np.sin(2*np.pi*1000*t)*np.clip(t*200,0,1)*np.clip((.42-t)*200,0,1)*.42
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

# ---------- Diamantkarte Teil 2 (Schluss)
KIPP['karten2']='r1'
W3['karten2']=W3['karten']
EP2['karten2']=[
('v1','C','Bruder, bitte! Wir teilen halbe-halbe!',None,.2),
('v2','D','Eben war das noch mein Müll!',None,.2),
('v3','C','Das war doch nur ein Witz!',None,.2),
('v4','K','Ein Witz? Gelacht hat hier keiner.',None,.25),
('v5','C','Dann nehme ich eben mein Gold und gehe!','Dann nehme ich eben mein GOLD und gehe!',.2),
('v6','K','Moment! Erst muss ich die Karte prüfen.',None,.3),
('r0','-',1.6,None,0),
('v7','K','Sie ist echt. Aber hinten steht noch etwas.',None,.3),
('r1','-',1.5,None,0),
('v8','D','Nur gültig zusammen mit dem Golddrachen.','NUR GÜLTIG zusammen mit dem GOLDDRACHEN.',.3),
('v9','K','Ohne ihn ist sie keinen Cent wert.',None,.4),
('v10','C','Haha! Der Golddrache gehört mir!',None,.2),
('v11','C','Jetzt will ich neunzig Prozent!','Jetzt will ich 90 PROZENT!',.3),
('v12','D','Dann zerreiße ich sie. Dann kriegt keiner etwas.',None,.35),
('v13','C','Stopp! Bist du verrückt?',None,.25),
('v14','K','Ich mache den Laden jetzt zu. Noch zehn Sekunden!','Ich mache den Laden jetzt zu. Noch 10 SEKUNDEN!',.2),
('r2','-',3.4,None,0),
('v15','C','Okay. Du hast bezahlt, und ich war gierig.',None,.25),
('v16','C','Es tut mir leid, Bruder. Nimm du den Golddrachen.',None,.4),
('v17','D','Nein. Halbe-halbe. Wie abgemacht.','Nein. HALBE-HALBE. Wie abgemacht.',1.4),
('r3','-',2.6,None,0),
('v18','K','Eine Million Euro! Fünfhunderttausend für jeden!','EINE MILLION EURO! 500.000 für jeden!',.3),
('v19','C','Wir sind reich, Bruder! Noch eine Packung?',None,.25),
('v20','D','Ja. Du bezahlst!','Ja. DU bezahlst!',.9),
('q1','-',4.6,None,0)]
SFX2['karten2']=[('v2',-.2,'whoosh'),('v3',-.2,'whoosh'),('v4',-.2,'whoosh'),('v5',-.2,'whoosh'),('v6',-.2,'whoosh'),('r0',.2,'wisch'),('r0',.8,'ding'),('r1',.25,'whoosh'),('r1',.7,'hit'),('v9',-.2,'whoosh'),('v10',-.2,'whoosh'),('v11',-.05,'boing'),('v12',-.2,'whoosh'),('v12',.5,'riser'),('v13',-.15,'hit'),('v14',-.2,'whoosh'),('r2',.3,'klick2'),('r2',1.05,'klick2'),('r2',1.8,'klick2'),('r2',2.55,'klick2'),('v15',-.2,'whoosh'),('v17',-.2,'whoosh'),('v17',('e',.4),'klatsch'),('r3',.0,'roll'),('r3',1.1,'hit'),('r3',1.15,'glanz'),('v18',-.2,'tada'),('v19',-.2,'whoosh'),('v20',-.2,'boing'),('q1',0,'hit'),('q1',.45,'pop'),('q1',.9,'pop')]
def finale(P,n):                                     # verspielt -> Spannung ab der Rückseite -> Herzschlag beim Countdown -> fröhlicher Schluss
    mu=np.zeros(n);t=0;k=0;A=P['r1']['s']+.6;B=P['v14']['e'];Z=P['v15']['s'];F=P['r3']['s']+1.1
    while t<n/SR-.3:
        if t<A: add(mu,pluck(147*2**([0,7,3,7,5,8,3,7][k%8]/12),.2,16),t,.2);t+=.27
        elif t<B: add(mu,pluck((73.4,73.4,87.3,69.3)[(k//8)%4]*(2 if k%2 else 1),.22,13),t,.24);add(mu,noise(.04)*np.exp(-80*t_(.04)),t,.06 if k%2 else 0);t+=.24
        elif t<Z: add(mu,np.sin(2*np.pi*50*t_(.25))*np.exp(-13*t_(.25)),t,.5);t+=.38
        elif t<F:
            for f in ((220,262,330),(175,220,262),(196,247,294),(165,196,247))[(k//4)%4][k%3:k%3+1]: add(mu,pluck(f,.9,3.5),t,.13)
            t+=.33
        else:
            ba,ch=((131,(262,330,392)),(98,(247,294,392)),(110,(262,330,440)),(87.3,(262,349,440)))[(k//4)%4]
            add(mu,np.sin(2*np.pi*(48*t_(.2)+5*(1-np.exp(-30*t_(.2)))))*np.exp(-14*t_(.2)),t,.36 if k%2==0 else 0);add(mu,pluck(ba,.24,11),t,.2)
            for f in ch: add(mu,pluck(f*(1 if k%2 else 2),.22,10),t+.12,.055)
            t+=.24
        k+=1
    dr=drone(n,55,.6)*np.clip((np.arange(n)/SR-A)/2,0,1)*np.clip((F-np.arange(n)/SR)/1.5,0,1)
    return mu+dr*.8

# ---------- Das Fenster gegenüber (reiner Grusel, keine Witze)
KIPP['fenster']='g1'
W3['fenster']={'E':(9,.95,.97,1.1),'P':(6,1.0,1.0,1.0),'F':(3,1.02,.98,1.05)}
EP2['fenster']=[
('g1','E','Diese Wohnung steht seit zwei Jahren leer.',None,.2),
('g2','E','Heute Nacht brennt dort Licht.',None,.35),
('g3','E','Null Uhr dreizehn. Fünfter Stock. Du bist allein.','0 Uhr 13. Fünfter Stock. Du bist allein.',.25),
('g4','E','Du zoomst ran.',None,.45),
('g5','E','Da steht eine Frau. Und sie schaut genau zu dir.',None,.35),
('g6','E','Du machst dein Licht aus.',None,.5),
('g7','E','Sie hebt einen Zettel hoch.',None,.1),
('r1','-',1.7,None,0),
('g8','E','Du wählst den Notruf.',None,.5),
('g9','P','Bleiben Sie ganz ruhig. Wir sind in acht Minuten da.',None,.3),
('g10','E','Dann kommt der nächste Zettel.',None,.05),
('r2','-',1.8,None,0),
('g11','E','Drüben geht das Licht aus.',None,.5),
('g12','E','Und dein Aufzug fährt los.',None,.25),
('g13','E','Erster. Zweiter. Dritter. Vierter.',None,.2),
('g14','E','Er hält im Fünften. Bei dir.',None,.35),
('g15','E','Licht unter deiner Tür. Schritte.',None,.2),
('r3','-',1.9,None,0),
('g16','F','Machen Sie auf! Schnell!',None,.15),
('g17','F','Und drehen Sie sich nicht um!',None,.45),
('g18','E','Du schaust durch den Spion. Es ist die Frau von drüben.',None,.25),
('g19','E','Aber wieso sollst du dich nicht umdrehen?',None,.3),
('g20','E','Du spulst dein Video zurück. Sekunde drei.',None,.2),
('g21','E','Du hast nur auf sie geschaut.',None,.25),
('g22','E','Aber in der Scheibe spiegelt sich dein Zimmer.',None,.5),
('g23','E','Und hinter dir steht jemand.',None,.7),
('g24','E','Er war die ganze Zeit da.',None,.4),
('g25','E','Die Polizei braucht noch vier Minuten.',None,.25),
('g26','E','Rennst du zur Tür, weiß er, dass du ihn gesehen hast.',None,.25),
('g27','E','Bleibst du still, kommt er näher.',None,.4),
('g28','E','Rennen? Oder stillhalten?',None,.2),
('q1','-',3.2,None,0)]
SFX2['fenster']=[('g1',-.1,'whoosh'),('g2',.1,'klick2'),('g3',-.1,'whoosh'),('g4',.0,'riser2'),('g5',-.05,'hit'),('g6',-.1,'whoosh'),('g6',('e',-.1),'klick2'),('g7',-.05,'whoosh'),('r1',0,'hit'),('g8',.45,'beep'),('g8',.85,'beep'),('g8',1.25,'beep'),('g10',-.1,'whoosh'),('g10',.0,'vib'),('r2',0,'hit'),('g11',('e',-.15),'klick2'),('g12',-.1,'notif'),('g13',.0,'klick2'),('g14',.2,'ding'),('g15',-.05,'whoosh'),('g15',.2,'schloss'),('g15',1.4,'tritt'),('r3',-.3,'tritt'),('r3',.2,'tritt'),('r3',.9,'knock'),('g18',-.1,'whoosh'),('g19',-.1,'whoosh'),('g20',.1,'rutsch'),('g20',('e',-.7),'klick2'),('g22',.6,'riser'),('g23',-.1,'hit'),('g23',.0,'boom'),('g24',-.05,'hit'),('g25',-.1,'whoosh'),('g26',-.1,'whoosh'),('g27',.4,'knarz'),('q1',-.05,'hit')]
def nachts(P,n):                                     # dunkler Dauerton + tickende Uhr, Lücke beim Licht-aus, Herzschlag vor der Tür, völlige Stille vor der Spiegelung
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1); s1=P['g22']['e']-.1;s2=P['g23']['s']+.05
    d=sum(np.sin(2*np.pi*f*tt+.8*np.sin(2*np.pi*.06*tt*k))*a for k,(f,a) in enumerate(((41.2,.55),(41.6,.4),(61.7,.2),(65.4,.16),(87.3,.10)),1))
    mu=d*.17*(.55+.3*r(P['g12']['s'],P['g15']['e'])+.6*r(s2,s2+.2)); mu+=lp(rng.uniform(-1,1,n),14)*.10*(.6+.4*np.sin(2*np.pi*.13*tt))
    t=0;k=0
    while t<n/SR-.3:
        if t<P['g15']['s'] or P['g18']['s']<t<s1: add(mu,noise(.018)*np.exp(-260*t_(.018)),t,.16 if k%2 else .24)       # Uhr
        if P['g12']['s']<t<P['g18']['s'] or t>s2:
            for o,a in((0,.5),(.22,.36)): add(mu,np.sin(2*np.pi*48*t_(.2))*np.exp(-17*t_(.2)),t+o,a)                       # Herz
        if k%8==0 and not s1-1<t<s2: add(mu,pluck((330,311,294,311)[(k//8)%4],2.8,1.4),t,.07)
        if t>s2 and k%2==0: add(mu,pluck(82.4*(1 if k%4 else 1.0595),1.2,3),t,.2)
        t+=.5 if t<P['g12']['s'] else .72 if t<s2 else .6; k+=1
    a=P['g6']['e'];st_=np.clip(np.minimum((tt-a)*9,(a+.55-tt)*9),0,1)*.95+np.clip(np.minimum((tt-s1)*5,(s2-tt)*20),0,1)*.98
    return mu*(1-np.clip(st_,0,.99))*1.15

# ---------- Die Fahrprüfung (Erzähler-Comedy, eigene Figuren: Paul, Memo, Prüfer Kessler)
KIPP['fahr']='f1'
W3['fahr']={'E':(9,1.12,1.06,1.1),'K':(6,1.0,1.08,1.12),'P':(5,1.08,1.0,1.08)}
EP2['fahr']=[
('f1','E','Das ist Paul. Er hat heute Fahrprüfung.',None,.05),
('f2','E','Sein Bruder Memo fährt mit dem Roller vor.',None,.1),
('f3','E','Der Prüfer heißt Kessler.',None,.05),
('f4','E','Bei ihm besteht keiner. Seit neunzehnhundertachtundachtzig.','Bei ihm besteht keiner. Seit 1988.',.15),
('f5','E','Kessler prüft den Gurt. Dreimal.',None,.1),
('f6','K','Ein Fehler, und Sie laufen nach Hause!',None,.15),
('f7','P','Ganz ruhig, Chef.',None,.15),
('f8','E','Paul hat nicht gelernt. Aber Memo hat eine Nebelmaschine.',None,.1),
('f9','E','Nebel links heißt links.',None,.12),
('f10','E','Nebel rechts heißt rechts.',None,.12),
('f11','E','Und ganz viel Nebel heißt: Bremsen!',None,.15),
('f12','E','Paul fährt perfekt. Kessler zittert schon.',None,.12),
('f13','E','Dann übersieht Paul eine rote Ampel.',None,.08),
('f14','E','Memo macht einfach Nebel davor.',None,.15),
('f15','K','Wo kommt denn der Nebel her?',None,.15),
('f16','P','November, Chef.',None,.2),
('f17','E','Siebzig in der Dreißigerzone.','70 in der Dreißigerzone.',.08),
('f18','E','Memo macht aus der Drei eine Acht.','Memo macht aus der 3 eine 8.',.2),
('f19','E','Jetzt wird Kessler fies. Kreisverkehr.',None,.1),
('f20','E','Vier Wolken. Vierte Ausfahrt.',None,.2),
('f21','K','So. Und jetzt Autobahn!',None,.15),
('f22','E','Dort sind Roller aber verboten.',None,.1),
('f23','E','Also steht Memo auf dem Abschleppwagen.',None,.15),
('f24','K','Der schon wieder!',None,.15),
('f25','E','Dann klemmt die Nebelmaschine.',None,.1),
('f26','E','Riesige Wolke. Zwölf Kilometer Stau.','Eine riesige Wolke. Zwölf Kilometer Stau!',.15),
('f27','E','Kessler misst die Rettungsgasse nach.',None,.15),
('f28','E','Perfekt. Und wer fährt durch? Memo.',None,.2),
('f29','E','Null Fehler. Kessler macht den Mund auf.','0 Fehler. Kessler macht den Mund auf.',.35),
('f30','K','Nicht bestanden!',None,.3),
('f31','P','Was? Wieso das denn?',None,.2),
('f32','K','Ihre Prüfung ist doch erst morgen!',None,.6),
('f33','P','Memo! Nebel!',None,.5),
('q1','-',3.2,None,0)]
SFX2['fahr']=[('f1',0,'jingle'),('f2',-.1,'whoosh'),('f3',-.08,'whoosh'),('f4',.6,'hit2'),('f4',('e',-.5),'print'),('f5',.7,'click'),('f5',1.1,'click'),('f5',1.45,'click'),('f6',-.1,'whoosh'),('f8',-.1,'whoosh'),('f8',1.6,'blow'),('f9',.1,'blow'),('f10',.1,'blow'),('f11',.2,'blow'),('f11',('e',-.3),'bremse'),('f12',-.1,'whoosh'),('f13',.6,'err'),('f14',.1,'blow'),('f15',-.1,'boing'),('f17',-.1,'whoosh'),('f18',-.1,'whoosh'),('f18',.9,'wisch'),('f18',('e',0),'ding'),('f19',-.1,'whoosh'),('f20',.1,'plopp'),('f20',.4,'plopp'),('f20',.7,'plopp'),('f20',1.0,'plopp'),('f21',-.1,'hit'),('f22',-.1,'err'),('f23',-.1,'whoosh'),('f23',1.2,'horn'),('f24',-.1,'boing'),('f25',.6,'knarz'),('f26',-.1,'boom'),('f26',1.1,'bremse'),('f26',1.5,'horn'),('f27',-.1,'whoosh'),('f27',.6,'ratsch'),('f28',.0,'ding'),('f28',1.6,'jingle'),('f29',-.1,'whoosh'),('f29',.4,'stift'),('f29',1.2,'trom'),('f30',-.1,'hit'),('f31',-.1,'whoosh'),('f32',('e',.05),'nach'),('f33',-.1,'whoosh'),('f33',.7,'blow'),('q1',-.1,'boom'),('q1',.3,'pop')]
def flott(P,n):                                      # eigene flotte Ska-Musik, hält bei den Pointen an
    mu=np.zeros(n);b=60/152;t=0;k=0;stop=[(P['f15']['s']-.1,P['f16']['e']),(P['f24']['s']-.05,P['f24']['e']),(P['f29']['s']+1.0,P['f33']['s'])]
    ak=((98,(294,370,440)),(82.4,(247,330,392)),(65.4,(262,330,392)),(73.4,(294,370,440)));mel=(587,740,880,740,659,0,784,659,523,659,784,0,740,659,587,0)
    while t<n/SR-.3:
        if not any(a<=t<e for a,e in stop):
            ba,ch=ak[(k//4)%4]
            add(mu,pluck(ba*(1 if k%2==0 else 1.5),.26,9),t,.30); x=t_(.18)
            if k%2==0: add(mu,np.sin(2*np.pi*(52*x+5*(1-np.exp(-30*x))))*np.exp(-15*x),t,.34)
            else: add(mu,noise(.12)*np.exp(-30*t_(.12)),t,.12)
            for f in ch: add(mu,pluck(f,.1,24),t+b/2,.08)
            add(mu,noise(.03)*np.exp(-90*t_(.03)),t+b/2,.07)
            m=mel[k%16]
            if m and (k//16)%2==0: add(mu,pluck(m,.22,10),t,.07)
        t+=b;k+=1
    return mu
# ---------- Anne kommt in 5 Minuten (Kaan, Leon, Anne, Nachbar) – K/L/A normal, X/Y/B = nach Shem (schnell)
KIPP['anne']='g1'
W3['anne']={'K':(5,.9,.98,1.1),'L':(9,.95,1.04,1.1),'A':(1,.95,1.0,1.12),'N':(6,.94,1.02,1.1),'X':(5,1.08,1.1,1.14),'Y':(9,1.1,1.14,1.14),'B':(1,1.02,1.1,1.16)}
EP2['anne']=[
('n1','L','Digga, wer ist Anne?',None,.12),
('n2','K','Meine Mutter, Bruder.',None,.12),
('n3','A','Oolum! Der Urlaub ist vorbei!','Oğlum! Der Urlaub ist vorbei!',.05),
('n4','A','Ich bin in fünf Minuten zu Hause!',None,.35),
('n5','L','Wolltest du nicht aufräumen?',None,.2),
('n6','K','Walla, ich bin tot.','Vallah, ich bin tot.',.35),
('n7','K','Erstmal Schemm.','Erstmal SHEM.',.15),
('g1','-',3.0,None,0),
('n8','X','Schneller! Schneller!',None,.9),
('n9','Y','Ich hab nur zwei Hände!',None,.7),
('n10','Y','Seit wann hast du einen Papagei?',None,.12),
('n11','X','Egal! Putz ihn!',None,.1),
('g2','-',2.5,None,0),
('n12','N','Was macht ihr in meiner Wohnung?',None,.4),
('n13','X','Bruder, in welchem Stock sind wir hier?',None,.2),
('n14','N','Der dritte.',None,.3),
('n15','Y','Digga, du wohnst im vierten!',None,.05),
('g3','-',1.9,None,0),
('n16','A','Allah, Allah! Was ist das Weiße da?',None,.2),
('n17','X','Puderzucker.',None,.3),
('n18','A','Was für Puderzucker? Hier ist ja alles voller Staub!',None,.15),
('n19','A','Ha, ha, hatschi!','Ha… ha… HATSCHI!',.7),
('g4','-',2.9,None,0),
('n20','B','Oolum! Hol mal das Sofa!','Oğlum! Hol mal das Sofa!',.25),
('g5','-',1.0,None,0),
('n21','B','Mach mal lauter!',None,.1),
('g6','-',5.6,None,0),
('n22','X','Oh nein. Mein Vater.',None,.25),
('n23','B','Erstmal Schemm!','Erstmal SHEM!',.1),
('q1','-',1.6,None,0)]
SFX2['anne']=[('n1',-.05,'beep'),('n2',-.08,'whoosh'),('n3',-.05,'pop'),('n4',('e',0),'hit2'),('n5',-.08,'whoosh'),('n6',-.08,'whoosh'),('n7',-.1,'whoosh'),('g1',.0,'whoosh'),('g1',.55,'wisch'),('g1',.95,'riser2'),('g1',1.75,'boom'),('g1',1.75,'boing'),('g1',2.2,'hit'),('n8',('e',.05),'lauf'),('n8',('e',.5),'whoosh'),('n9',-.1,'boing'),('n9',('e',.1),'ratsch'),('n9',('e',.45),'platsch'),('n10',-.1,'pop'),('n11',-.1,'whoosh'),('g2',.0,'wisch'),('g2',.4,'wood'),('g2',.8,'glanz'),('g2',1.5,'schloss'),('g2',1.9,'tuer'),('n12',-.1,'hit2'),('n13',-.08,'whoosh'),('n14',-.05,'pop'),('n15',-.1,'boing'),('g3',.0,'whoosh'),('g3',.3,'lauf'),('g3',1.2,'tuer'),('n16',-.1,'hit2'),('n17',-.05,'plopp'),('n18',-.08,'whoosh'),('n19',('e',-.45),'blow'),('n19',('e',.0),'boom'),('n19',('e',.35),'boing'),('g4',.0,'whoosh'),('g4',.5,'whoosh'),('g4',1.0,'wisch'),('g4',1.4,'whoosh'),('g4',1.9,'glanz'),('n20',-.05,'hit'),('g5',.0,'roll'),('g5',.6,'whoosh'),('n21',-.05,'pop'),('g6',.0,'boom'),('n22',-.55,'notif'),('n22',-.1,'hit2'),('n23',-.1,'boing'),('q1',.0,'boom')]
def hibbel(P,n):                                     # eigene Musik: träge am Anfang, nach Shem 172 Schläge, am Ende Disco
    mu=np.zeros(n);kick=lambda a:np.sin(2*np.pi*(50*t_(.2)+5*(1-np.exp(-32*t_(.2)))))*np.exp(-14*t_(.2))*a
    t=0;b=60/88;k=0
    while t<P['n7']['e']-.1:                         # verschlafen
        ba=(65.4,65.4,58.3,49)[(k//4)%4];add(mu,pluck(ba*2,.5,5),t,.22)
        if k%4==2: add(mu,noise(.12)*np.exp(-26*t_(.12)),t,.10)
        if k%2==0: add(mu,kick(1),t,.26)
        for f in ((262,311,392),(262,311,392),(233,294,349),(196,247,294))[(k//4)%4]: add(mu,pluck(f,.5,5),t+b/2,.05)
        t+=b;k+=1
    a0=P['g1']['s']+1.75;stop=[(P['g2']['s']+1.35,P['n15']['s']-.05),(P['g3']['s']+1.25,P['g4']['s']),(P['g4']['s']+2.3,P['g5']['s'])]
    t=a0;b=60/172;k=0;d0=P['g5']['s'];mel=(784,0,784,932,784,0,622,698,784,0,1047,932,784,698,622,0)
    while t<d0:                                      # hippelig
        if not any(x<=t<y for x,y in stop):
            ba=(65.4,65.4,77.8,58.3)[(k//8)%4];add(mu,kick(1),t,.40);add(mu,noise(.03)*np.exp(-95*t_(.03)),t+b/2,.10)
            if k%2: add(mu,noise(.12)*np.exp(-32*t_(.12)),t,.15)
            for q in (0,.25,.5,.75): add(mu,pluck(ba*(2 if q in(.25,.75) else 1),.12,18),t+q*b,.17)
            for q in (0,1):
                m=mel[(k*2+q)%16]
                if m: add(mu,pluck(m,.14,14),t+q*b/2,.085)
        t+=b;k+=1
    t=d0;b=60/128;k=0;stop=[(P['n22']['s']-.6,P['n23']['e']-.05)];ak=((110,(440,523,659)),(87.3,(349,440,523)),(130.8,(392,523,659)),(98,(392,494,587)))
    ml=(880,0,784,880,0,1047,880,784,659,0,784,0,880,784,659,587)
    while t<n/SR-.25:                                # Disco
        if not any(x<=t<y for x,y in stop):
            ba,ch=ak[(k//4)%4];add(mu,kick(1),t,.46);add(mu,noise(.07)*np.exp(-45*t_(.07)),t+b/2,.13)
            if k%2: add(mu,noise(.15)*np.exp(-25*t_(.15)),t,.17)
            for q in (0,.5): add(mu,pluck(ba*(1 if q==0 else 2),.2,11),t+q*b,.24)
            for f in ch: add(mu,pluck(f,.24,9),t+b/2,.065)
            for q in (0,1):
                m=ml[(k*2+q)%16]
                if m: add(mu,pluck(m,.26,8),t+q*b/2,.09)
        t+=b;k+=1
    return mu

# ---------- Fahrrad ohne Bremse (Ich-Sicht; I = ich, F = Freund Jonas, E = Erzähler)
KIPP['rad']='r4'
W3['rad']={'E':(8,1.0,1.02,1.08),'I':(5,1.06,1.06,1.14),'F':(9,.98,1.08,1.12),'S':(5,1.12,.62,1.2)}
EP2['rad']=[
('r1','E','Was, wenn dein Fahrrad auf dem steilsten Berg keine Bremse hat?',None,.35),
('r2','F','Wer bremst, verliert!',None,1.5),
('r3','I','Warte! Was stand da gerade?',None,.5),
('r4','I','Meine Bremse! Die ist abgebrochen!',None,.3),
('r5','E','Dieses Fahrrad hat ab jetzt keine Bremse mehr.',None,.4),
('r6','I','Meine Schuhe qualmen!',None,.8),
('r7','I','Wir überholen gerade ein Auto!',None,.9),
('r8','I','Wo ist die Straße hin?',None,.15),
('g1','S','Aaaaaah!',None,1.35),
('r10','F','Noch einmal!',None,.5),
('r11','E','Noch sechshundert Meter bis zur Sperrung.','Noch 600 Meter bis zur Sperrung.',.5),
('r12','F','Mein Rad!',None,1.5),
('r13','I','Er ist einfach weg.',None,.4),
('r14','I','Bremsen, bremsen, bremsen!',None,.5),
('r15','I','Eine Schranke! Kopf runter!',None,.7),
('r16','E','Gleich weißt du, warum hier gesperrt ist.',None,.9),
('r17','I','Da fehlt die Brücke!',None,.15),
('q1','S','Aaaaaaaah!',None,3.2)]
SFX2['rad']=[('r2',-.1,'whoosh'),('r2',('e',.7),'whoosh'),('r3',-.1,'hit2'),('r4',-.35,'knarz'),('r4',-.1,'knock'),('r5',-.1,'nach'),('r6',-.2,'bremse'),('r7',-.1,'horn'),('r7',('e',.2),'whoosh'),('g1',.0,'riser'),('g1',.1,'wind'),('g1',2.45,'boom'),('g1',2.45,'fire'),('r10',.0,'pop'),('r11',-.1,'hit2'),('r12',-.3,'knarz'),('r12',.0,'boing'),('r12',('e',.6),'whoosh'),('r14',-.1,'bremse'),('r14',.9,'bremse'),('r15',-.1,'klingel'),('r15',('e',.35),'whoosh'),('r15',('e',.45),'boom'),('r16',('e',.5),'whoosh'),('r17',-.1,'hit'),('q1',.1,'wind'),('q1',1.2,'whoosh'),('q1',3.3,'platsch'),('q1',3.3,'boom')]
def abfahrt(P,n):                                    # eigene Musik: treibend, wird mit dem Tempo schneller; dazu Fahrtwind
    mu=np.zeros(n);T=n/SR;w=np.convolve(np.random.default_rng(4).normal(size=n+80),np.ones(80)/80,'valid')[:n];tt=np.arange(n)/SR
    luft=[(P['g1']['s'],P['g1']['s']+2.4),(P['r17']['s']-.1,T)];tun=(P['r16']['s']-.3,P['r17']['s']-.2)
    mu+=w*1.1*(.10+.5*np.clip(tt/T,0,1))*(.8+.2*np.sin(2*np.pi*.7*tt))
    t=0;k=0;ak=((73.4,(294,349,440)),(58.3,(233,294,349)),(87.3,(262,349,440)),(65.4,(262,330,392)));mel=(587,0,698,0,880,0,784,698,587,0,523,0,587,698,440,0)
    while t<T-.3:
        b=60/(112+66*min(1,t/(T-6)));fr=any(a<=t<e for a,e in luft);tn=tun[0]<=t<tun[1]
        ba,ch=ak[(k//8)%4]
        if fr:
            for f in ch: add(mu,pluck(f*2,.6,4),t,.05)
        else:
            x=t_(.24);add(mu,np.sin(2*np.pi*(50*x+6*(1-np.exp(-28*x))))*np.exp(-13*x),t,.34)
            for q in (0,.5): add(mu,pluck(ba*(1 if q==0 else 2),.18,13),t+q*b,.2)
            if k%2 and not tn: add(mu,noise(.13)*np.exp(-28*t_(.13)),t,.13)
            if not tn:
                for f in ch: add(mu,pluck(f,.16,14),t+b/2,.05)
                m=mel[k%16]
                if m and t>P['r2']['s']: add(mu,pluck(m,.35,7),t,.085)
        t+=b;k+=1
    return mu

# ---------- Mathe-Prüfung mit deinem Bro (Leuchtkeks, glutrote Augen, dunkle Märchenwelt)
KIPP['mathe']='m10'
W3['mathe']={'E':(8,1.0,1.04,1.1),'B':(5,1.0,.95,1.12),'L':(9,1.02,.98,1.12),'T':(6,1.0,1.02,1.12),'K':(7,.9,1.0,1.14),'X':(8,1.4,1.04,1.12),'M':(6,.88,.92,1.2),'H':(2,1.0,1.0,1.14),'Z':(3,1.25,1.04,1.12),'S':(3,1.35,1.02,1.12)}
EP2['mathe']=[
('m1','E','Du und dein Bro schreibt eine Mathe-Prüfung.',None,.15),
('m2','B','Bro, was hast du bei eins?',None,.2),
('m3','L','Meinen Namen.',None,.25),
('m4','B','Boah, ist das schwer.',None,.25),
('m5','E','Euer Spicker steht auf einem Leuchtkeks.',None,.2),
('m6','T','Spicker weg!',None,.2),
('m7','E','Also wird er aufgegessen.',None,.75),
('m8','B','Weißt du jetzt die Lösung?',None,.2),
('m9','L','Ja. Aber nicht mehr die Frage.',None,.3),
('m10','E','Dann fliegt euer Tisch aus dem Fenster.',None,.35),
('m11','E','Du und dein Bro. Komplett weg. Mitten in der Prüfung.',None,.25),
('m12','B','Digga, schau mal da, eine Sechs!',None,.15),
('m13','L','Nein, das ist eine Neun.',None,.2),
('m14','S','Ich mache nur Kopfstand.',None,.45),
('m15','E','In einem Dorf wird jemand gesucht.',None,.15),
('m16','K','Halt! Habt ihr die Unbekannte gesehen?',None,.2),
('m17','B','Meine Nachbarin? Die kennt auch keiner.',None,.25),
('m18','X','Psst! Ich bin heute ein Plus.',None,.25),
('m19','K','Ach so. Weitergehen.',None,.35),
('m20','E','Der Mond macht die Aufsicht.',None,.2),
('m21','M','Hallo ihr zwei! Schreibt ihr ab?',None,.25),
('m22','B','Nee. Wir schreiben gar nichts.',None,.25),
('m23','M','Sehr vorbildlich!',None,.35),
('m24','E','Eine Hexe gibt euch jetzt Nachhilfe.',None,.2),
('m25','H','Drei Drachen minus zwei Drachen?',None,.25),
('m26','L','Immer noch ein Drache!',None,.2),
('m27','H','Richtig! Lauft!',None,.45),
('m28','E','Am Lavastrom wartet ein Zirkel.',None,.15),
('m29','B','Bro, wie kommen wir hier raus?',None,.2),
('m30','Z','Keine Ahnung. Ich drehe mich nur im Kreis.',None,.25),
('m31','L','Das kenne ich.',None,.35),
('m32','T','Noch eine Minute!',None,.2),
('m33','B','Schreib einfach irgendwas hin!',None,.15),
('m34','L','Mit welchem Stift?',None,.1),
('g1','-',1.3,None,0),
('m35','E','Dann kriegt ihr die Prüfung zurück.',None,.2),
('m36','T','Fünfzehn Punkte!',None,.25),
('m37','B','Digga, wie?',None,.25),
('m38','T','Ihr habt als Einzige die Unbekannte gefunden.',None,.2),
('m39','X','Psst! Ich bin ein Plus!',None,.35),
('m40','T','Und morgen schreiben wir Chemie.',None,.35),
('m41','L','Ich habe schon gelernt.',None,.2),
('q1','-',2.2,None,0)]
SFX2['mathe']=[('m1',0,'klingel'),('m2',-.08,'whoosh'),('m3',('e',0),'pop'),('m4',-.05,'plopp'),('m5',-.1,'glanz'),('m6',-.1,'hit2'),('m7',('e',-.3),'mampf'),('m7',('e',.45),'boom'),('m8',-.05,'whoosh'),('m10',-.1,'riser'),('m10',('e',-.1),'rip'),('m10',('e',.25),'boom'),('m11',-.05,'wind'),('m12',-.08,'whoosh'),('m14',-.1,'boing'),('m15',-.15,'whoosh'),('m16',-.1,'hit2'),('m18',-.08,'plopp'),('m18',.6,'knarz'),('m20',-.15,'whoosh'),('m21',-.1,'boom'),('m23',('e',0),'ding'),('m24',-.15,'whoosh'),('m24',.2,'glanz'),('m26',('e',-.2),'fire'),('m27',('e',-.2),'fire'),('m28',-.15,'whoosh'),('m30',.9,'wisch'),('m30',1.5,'wisch'),('m32',-.1,'glocke' if 0 else 'horn'),('m33',-.08,'whoosh'),('g1',.0,'riser2'),('g1',.6,'ratsch'),('g1',1.1,'boom'),('m35',-.05,'print'),('m36',-.05,'jingle'),('m37',-.05,'boing'),('m39',-.08,'plopp'),('m40',-.08,'stift'),('m41',-.05,'glanz'),('q1',.05,'boom')]
def maerchen(P,n):                                   # eigene Musik: a-Moll harmonisch, Spieluhr + Chorflächen + Hall, in der Traumwelt voller
    mu=np.zeros(n);T=n/SR;b=60/100;a0,a1=P['m10']['e']+.2,P['g1']['s']+1.1;AM=((110,(220,262,330)),(82.4,(208,247,330)),(87.3,(220,262,349)),(82.4,(208,247,294)),(110,(220,262,330)),(73.4,(220,294,349)),(82.4,(208,247,330)),(110,(220,262,330)))
    ML=(1319,0,1047,988,1047,0,880,0, 1245,0,988,831,988,0,659,0, 1397,0,1319,1175,1319,0,1047,0, 988,1047,988,831,740 if 0 else 698,0,659,0, 1319,0,1760,1661,1760,0,1319,0, 1175,0,1397,1319,1175,0,880,0, 988,0,831,988,1175,0,988,0, 880,0,0,659,880,0,0,0)
    def spieluhr(f,d=1.3): x=t_(d);return (np.sin(2*np.pi*f*x)+.45*np.sin(2*np.pi*f*2.76*x)*np.exp(-9*x)+.2*np.sin(2*np.pi*f*5.4*x)*np.exp(-22*x))*np.exp(-3.4*x)
    def chor(f,d):
        x=t_(d);y=sum(np.sin(2*np.pi*f*dt*x+3*np.sin(2*np.pi*4.6*x+i)*.35)/(1+k)**1.3 for i,dt in enumerate((.995,1,1.006)) for k in (0,) )+.35*sum(np.sin(2*np.pi*2*f*dt*x) for dt in (.997,1.004))+.12*np.sin(2*np.pi*3*f*x)
        h_=np.minimum(1,np.minimum(x/.35,(d-x)/.4));return y*np.clip(h_,0,1)
    k=0;t=0.
    while t<T-.4:
        w=a0<=t<a1;pau=a1-1.1<=t<a1+.1;ba,ch=AM[(k//4)%8]
        if not pau:
            if k%4==0:
                for f in ch: add(mu,chor(f,min(4*b+.3,T-t-.05)),t,.030 if w else .016)
                if w: add(mu,chor(ch[0]*2,min(4*b+.3,T-t-.05)),t,.016)
                add(mu,chor(ba,min(4*b,T-t-.05)),t,.085 if w else .045)
            if w:
                x=t_(.34)
                if k%2==0: add(mu,np.sin(2*np.pi*(46*x+4*(1-np.exp(-26*x))))*np.exp(-9*x),t,.34)
                if k%4==2: add(mu,noise(.2)*np.exp(-20*t_(.2)),t,.09)
                add(mu,noise(.04)*np.exp(-80*t_(.04)),t+b/2,.05)
                add(mu,pluck(ba*2,.4,6),t+(b/2 if k%2 else 0),.12)
            for q in (0,1):
                f=ML[(k*2+q)%64]
                if f: add(mu,spieluhr(f if w else f/2*1),t+q*b/2,.075 if w else .055)
                add(mu,spieluhr(ch[(k*2+q)%3]*2,.6),t+q*b/2,.022)
        t+=b;k+=1
    r_=np.random.default_rng(7);L=int(1.9*SR);ir=r_.normal(size=L)*np.exp(-3.1*np.arange(L)/SR);ir=np.convolve(ir,np.ones(5)/5,'same');ir/=np.sqrt((ir**2).sum());m=1<<int(np.ceil(np.log2(n+L)));hall=np.fft.irfft(np.fft.rfft(mu,m)*np.fft.rfft(ir,m),m)[:n]
    return mu*.8+hall*.5

def streicher(P,n):                                  # eigene Musik: langsame, traurige Streicher (Dark Fantasy), lange Bögen, kein Schlagzeug, keine Glocken
    r_=np.random.default_rng(11);T=n/SR;B=2.2;mu=np.zeros((2,n+SR*3))
    N_=lambda m:440*2**((m-69)/12)
    def bogen(f,d,vib=.006,an=.35,ab=.5,hell=5.5,von=None,stimmen=1):   # Streicherton: Obertöne, Korpus, Vibrato, Bogengeräusch
        x=t_(d);y=np.zeros((2,len(x)));kor=lambda q:1+1.1*np.exp(-((q-290)/90)**2)+.9*np.exp(-((q-480)/120)**2)+.7*np.exp(-((q-1100)/260)**2)+.8*np.exp(-((q-2500)/600)**2)
        for s in range(stimmen):
            v=5.1+.7*r_.random();ff=f*(1+(r_.random()-.5)*.007*(stimmen>1))*(1+vib*np.clip((x-.25)/.5,0,1)*np.sin(2*np.pi*v*x+r_.random()*6)+.0012*np.sin(2*np.pi*.7*x+r_.random()*6))
            if von: ff=ff*(von/f)**np.exp(-x/.055)
            ph=2*np.pi*np.cumsum(ff)/SR+r_.random()*6;pan=.5+(r_.random()-.5)*.8*(stimmen>1);z=np.zeros(len(x))
            for k in range(1,min(18,int(7500/f))+1): z+=np.sin(k*ph+k*k*.7)*kor(k*f)*np.exp(-k/hell)/k**.55
            y[0]+=z*np.cos(pan*np.pi/2);y[1]+=z*np.sin(pan*np.pi/2)
        ge=np.convolve(r_.normal(size=len(x)),np.ones(9)/9,'same')*.05;y+=ge
        return y/stimmen**.6*np.clip(np.minimum(1-np.exp(-x/an*2.2),((d-x)/ab)),0,1)*(.86+.14*np.sin(np.pi*x/d))
    def rein(y,t,g):
        i=int(max(0,t)*SR);j=min(mu.shape[1],i+y.shape[1]);mu[:,i:j]+=y[:,:j-i]*g
    AK=((38,(57,62,65,69)),(45,(57,60,64,69)),(41,(57,60,65,69)),(43,(55,59,62,67)),(38,(57,62,65,72)),(36,(55,60,64,67)),(46-12,(58,62,65,69)),(45,(57,61,64,69)))
    ML=(((77,1.5),(76,.5),(74,2)),((72,1),(74,1),(76,2)),((81,2.5),(79,.75),(77,.75)),((74,3),(71,1)),((77,1),(81,1),(82,1),(81,1)),((79,2),(76,2)),((74,1.5),(77,1.5),(76,1)),((73,2),(76,2)))
    t=-.25;k=0;vor=None
    while t<T:
        ba,ch=AK[k%8]
        rein(bogen(N_(ba),B+.7,.003,.4,.7,4.2,stimmen=3),t,.15);rein(bogen(N_(ba+12),B+.7,.004,.4,.7,4.8,stimmen=3),t,.085)
        for c in ch: rein(bogen(N_(c),B+.75,.0055,.5,.75,4.6,stimmen=4),t+.02*r_.random(),.034)
        u=t
        for m,l in ML[k%8]:
            d=l*B/4;hoch=(k//8)%2
            rein(bogen(N_(m),d+.22,.0095,.14,.24,7,von=vor),u,.062);u+=d;vor=N_(m)
            if hoch: rein(bogen(N_(m-12),d+.25,.007,.2,.25,5.5),u-d,.04)
        t+=B;k+=1
    L=int(3.2*SR);m=1<<int(np.ceil(np.log2(mu.shape[1]+L)));aus=[]
    for q in mu:
        ir=np.convolve(r_.normal(size=L),np.ones(14)/14,'same')*np.exp(-2.1*np.arange(L)/SR);ir/=np.sqrt((ir**2).sum());aus.append(q*.62+.42*np.fft.irfft(np.fft.rfft(q,m)*np.fft.rfft(ir,m),m)[:len(q)])
    y=(aus[0]+aus[1])[:n]*.5;y*=np.minimum(1,t_(T+1)[:n]/.15);y/=np.sqrt((y**2).mean());import os
    return y*.135*(0 if os.environ.get('OHNE') else 1)

# ---------- Der gemietete Papa (traurige Erzählung, eigene Fassung)
KIPP['papa']='p20'
W3['papa']={'E':(8,1.0,1.0,1.12),'D':(6,.96,.95,1.14),'M':(3,1.25,1.0,1.1),'J':(5,1.3,1.0,1.1),'B':(8,1.24,1.0,1.12)}
EP2['papa']=[
('p1','E','Seit ich sechs war, habe ich mir zu jedem Geburtstag einen Papa gemietet.',None,.12),
('p2','E','Damit meine Klasse denkt, ich hätte einen.',None,.15),
('p3','E','Ich nahm immer denselben Mann, damit es keiner merkt. Herrn Berg.',None,.2),
('p4','E','Als ich neun wurde, stand er schon um acht Uhr morgens vor der Tür.',None,.1),
('p5','E','Dabei hatte ich ihn erst für drei Uhr bestellt.',None,.12),
('p6','E','Er brachte Geschenke mit und hängte mit mir die ganzen Girlanden auf.',None,.15),
('d1','D','Na, mein Großer!',None,.15),
('p7','E','So nannte er mich vor allen Kindern.',None,.12),
('p8','E','Er fuhr uns zum Bowling und blieb, bis das letzte Kind abgeholt war.',None,.15),
('p9','E','Und bei jedem Abschied musste er kurz schniefen.',None,.15),
('d2','D','Bis nächstes Jahr, mein Sohn.',None,.15),
('p10','E','Dann zwinkerte er mir zu und fuhr davon.',None,.35),
('p11','E','An meinem zehnten Geburtstag kam er nicht.',None,.25),
('p12','E','Es wurde acht Uhr.',None,.15),
('p13','E','Es wurde zwölf Uhr.',None,.15),
('p14','E','Es wurde drei Uhr. Und er war immer noch nicht da.',None,.2),
('p15','E','Dann kamen schon die ersten Kinder mit Geschenken.',None,.12),
('m1','M','Hey, wo ist denn dein Papa? Wir haben heute auch etwas für ihn!',None,.2),
('p16','E','Ich schlich nach oben und schrieb ihm eine Nachricht.',None,.1),
('p17','B','Wo bist du? Ich brauche dich.',None,.2),
('p18','E','Aber er antwortete nicht.',None,.15),
('p19','E','Als ich wieder runterkam, starrten mich alle an.',None,.12),
('j1','J','Sag mal, hast du überhaupt einen Papa?',None,.25),
('p20','E','Ich wusste nicht, was ich sagen sollte. Aber genau da hielt sein Auto vor dem Haus.',None,.15),
('p21','E','Ich war so erleichtert. Bis er ausstieg.',None,.25),
('p22','E','Er war viel dünner als früher. Und ganz blass.',None,.2),
('d3','D','Tut mir leid, mein Großer. Ich bin zu spät. Wer hat Lust zu feiern?',None,.3),
('p23','E','Er musste husten. Alle rannten zu ihm und gaben ihm das Geschenk.',None,.1),
('p24','E','Doch es rutschte ihm sofort aus den Händen.',None,.3),
('p25','E','Trotzdem machte er den ganzen Tag alles mit.',None,.1),
('p26','E','Er schnitt mit zitternden Händen die Torte an.',None,.1),
('p27','E','Er baute das Trampolin auf und bekam dabei kaum noch Luft.',None,.12),
('p28','E','Ich sagte ihm, dass er das nicht machen muss, wenn er krank ist.',None,.15),
('d4','D','Ach was, mein Sohn. Heute ist doch dein Tag.',None,.3),
('p29','E','Als das letzte Kind weg war, setzte er sich hin. Und sackte einfach zusammen.',None,.25),
('b1','B','Was ist los? Geht es dir gut?',None,.3),
('p30','E','Er sagte nichts. Ich rüttelte ihn. Aber er atmete nicht mehr.',None,.45),
('b2','B','Nein! Bitte wach wieder auf! Ich brauche dich doch!',None,.45),
('p31','E','Da fiel ein Brief aus seiner Jacke.',None,.35),
('d5','D','Mein Großer. Ich bin schon lange sehr krank.',None,.2),
('d6','D','Eigentlich hatte ich nur noch bis zum Sommer. Aber ich wollte unbedingt noch einmal deine Kerzen sehen.',None,.25),
('d7','D','Ich hatte nie ein eigenes Kind. Du warst das Schönste in meinem Leben.',None,.3),
('p32','E','In dem Umschlag lag das ganze Geld. Aus jedem einzelnen Jahr.',None,.2),
('p33','E','Er hatte nie etwas davon behalten.',None,.5),
('b3','B','Ich habe dich auch lieb, Papa.',None,.1),
('q1','-',3.6,None,0)]
SFX2['papa']=[('p1',.3,'klick2'),('p1',2.6,'click'),('p2',-.1,'whoosh'),('p3',-.1,'tuer'),('p4',-.1,'klingel'),('p6',-.1,'whoosh'),('p6',1.4,'pop'),('d1',-.08,'whoosh'),('p8',-.1,'roll'),('p9',-.1,'whoosh'),('p10',('e',-.5),'roll'),('p12',-.05,'click'),('p13',-.05,'click'),('p14',-.05,'click'),('p15',-.1,'klingel'),('m1',-.1,'whoosh'),('p17',.0,'klick2'),('p17',.5,'klick2'),('p17',('e',-.05),'nach'),('p19',-.1,'step'),('p20',2.4,'roll'),('p21',('e',-.7),'tuer'),('d3',-.1,'whoosh'),('p23',1.0,'step'),('p24',.9,'tritt'),('p26',-.05,'whoosh'),('p27',.4,'boing'),('p29',('e',-.4),'tritt'),('p30',-.05,'heart'),('p31',.4,'papier' if 0 else 'wisch'),('d5',-.1,'print')]
def abschied(P,n):                                   # eigene Musik: leises Klavier mit warmen Streicherflächen, erst hell (F-Dur), ab dem kranken Papa Moll, am Ende groß und warm
    mu=np.zeros(n+SR*4);T=n/SR;b=60/66;r_=np.random.default_rng(5);t1=P['p11']['s']-.3;t2=P['p30']['s'];t3=P['d5']['s']-.2;N_=lambda m:440*2**((m-69)/12)
    def kl(m,d,v=1):                                 # weiches Klavier
        f=N_(m);x=t_(d);y=sum(np.sin(2*np.pi*f*k*np.sqrt(1+.0004*k*k)*x+k)*np.exp(-(1.1+.55*k)*x*(f/260)**.35)/k**1.75 for k in range(1,8));return v*y*np.minimum(1,x/.006)*np.minimum(1,(d-x)/.08)
    def st(m,d):
        x=t_(d);f=N_(m);y=0
        for q in range(3):
            ph=2*np.pi*np.cumsum(f*(1+(q-1)*.0025)*(1+.004*np.sin(2*np.pi*(4.8+.3*q)*x+q)))/SR;y=y+sum(np.sin(k*ph+q*k)/k**1.7*np.exp(-k/5) for k in range(1,9))
        return y*np.clip(np.minimum(x/.9,(d-x)/.9),0,1)
    H=((41,(57,60,65),(72,69,65,67)),(48,(55,60,64),(67,None,64,60)),(50,(57,62,65),(69,65,None,64)),(46,(58,62,65),(62,65,70,69)))
    D=((38,(57,62,65),(69,None,65,64)),(46,(58,62,65),(65,None,62,None)),(41,(57,60,65),(60,65,69,None)),(45,(57,61,64),(64,None,61,None)))
    S=((41,(57,60,65),(72,77,76,72)),(45,(57,60,64),(76,72,None,69)),(46,(58,62,65),(74,77,81,79)),(48,(58,60,64),(76,None,72,None)))
    t=0;k=0
    while t<T:
        A=H if t<t1 else D if t<t3 else S;ba,ch,ml=A[k%4];still=t2-.4<t<t3-1.0;g_=.8 if t<t1 else .72 if t<t3 else 1.05;d=4*b
        if not still:
            y=st(ba,d+.8);add(mu,y,t,.034*g_)
            for c in ch: add(mu,st(c,d+.8),t,.017*g_)
            add(mu,kl(ba-12 if ba>43 else ba,3.2),t,.20*g_)
            for i in range(8):
                if t<t1 or t>=t3 or i%2==0: add(mu,kl(ch[(0,1,2,1)[i%4]],1.9,.8+.2*r_.random()),t+i*b/2+.012*r_.random(),.085*g_)
            for i,m in enumerate(ml):
                if m: add(mu,kl(m,2.8),t+i*b+.01*r_.random(),.17*g_)
        elif k%2==0: add(mu,kl(62,3.4),t,.10);add(mu,st(38,d+.8),t,.03)
        t+=d;k+=1
    L=int(2.4*SR);ir=np.convolve(r_.normal(size=L),np.ones(10)/10,'same')*np.exp(-2.8*np.arange(L)/SR);ir/=np.sqrt((ir**2).sum());m=1<<int(np.ceil(np.log2(len(mu)+L)));h_=np.fft.irfft(np.fft.rfft(mu,m)*np.fft.rfft(ir,m),m)
    y=(mu*.75+h_[:len(mu)]*.4)[:n];y*=np.clip((T-t_(T+1)[:n])/1.6,0,1);y/=np.sqrt((y**2).mean());import os
    return y*.085*(0 if os.environ.get('OHNE') else 1)

# ---------- Der falsche Bruder Teil 1 (Horror, sechs Anzeichen, zwei Regeln, A oder B)
KIPP['bruder']='s24'
W3['bruder']={'E':(9,.95,1.06,1.12),'B':(5,.88,.95,1.14),'K':(3,1.2,1.0,1.1),'M':(1,1.0,1.02,1.1)}
EP2['bruder']=[
('s1','E','Dein Bruder ist nach einem Jahr auf See wieder zu Hause.',None,.08),
('s2','E','Mama weint vor Freude.',None,.12),
('s3','E','Aber der Hund freut sich nicht. Acht Jahre lang hat Bruno vor seinem Bett geschlafen.',None,.1),
('s4','E','Jetzt knurrt er und geht nicht zu ihm hin.',None,.2),
('s5','E','Dein Bruder grinst und wuschelt dir durch die Haare.',None,.1),
('b1','B','Na, mein Kleiner?',None,.25),
('s6','E','So hat er dich noch nie genannt.',None,.1),
('s7','E','Für ihn warst du immer nur der Frosch.',None,.25),
('s8','E','Regel Nummer eins. Wenn jemand aus deiner Familie verändert zurückkommt, sag es nicht laut.',None,.1),
('s9','E','Teste ihn heimlich. Frag nach etwas, das nur ihr zwei wissen könnt.',None,.15),
('s10','E','Abends beim Essen fragst du ihn:',None,.08),
('k1','K','Weißt du noch, was wir im Baumhaus versteckt haben?',None,.3),
('s11','E','Er schaut dich einen Moment zu lange an.',None,.45),
('b2','B','Na klar weiß ich das. Das holen wir morgen.',None,.25),
('s12','E','Aber ihr hattet nie ein Baumhaus.',None,.35),
('s13','E','Regel Nummer zwei. Wenn er merkt, dass du ihn testest, sei nie mit ihm allein.',None,.2),
('s14','E','In der Nacht wirst du wach. Er steht im Flur.',None,.15),
('s15','E','Er starrt auf die Tür, hinter der deine Mama schläft. Eine ganze Stunde lang.',None,.3),
('s16','E','Am nächsten Morgen sagt Mama:',None,.05),
('m1','M','Er ist so ruhig geworden. Richtig erwachsen!',None,.2),
('s17','E','Dein Bruder hat immer alles mit links gemacht. Jetzt hält er die Tasse mit rechts.',None,.25),
('s18','E','Während er duscht, öffnest du seinen Seesack.',None,.12),
('s19','E','Da ist sein Ausweis. Das Foto stimmt. Aber der Name gehört einem Fremden.',None,.25),
('s20','E','Und ganz unten liegt das Handy von deinem Bruder. Völlig zerstört.',None,.3),
('s21','E','Im Bad wird das Wasser abgestellt.',None,.35),
('b3','B','Na, kleiner Frosch? Was suchst du denn da?',None,.4),
('s22','E','Er kennt deinen Spitznamen.',None,.15),
('s23','E','Das heißt, dein echter Bruder hat ihm davon erzählt.',None,.3),
('s24','E','Zeigst du Mama den Ausweis? Oder suchst du zuerst deinen echten Bruder?',None,.35),
('q1','-',3.0,None,0)]
SFX2['bruder']=[('s1',-.05,'tuer'),('s1',1.2,'step'),('s1',1.7,'step'),('s2',-.08,'whoosh'),('s3',-.08,'whoosh'),('s4',-.1,'boom'),('s4',.15,'knarz'),('s5',-.08,'whoosh'),('s6',-.08,'hit2'),('s7',-.05,'riser2'),('s7',('e',-.4),'hit'),('s8',-.1,'boom'),('s9',-.08,'whoosh'),('s10',-.08,'whoosh'),('s11',-.05,'heart'),('s11',1.0,'heart'),('s12',.5,'hit'),('s13',-.1,'boom'),('s14',-.1,'wind'),('s14',1.7,'knarz'),('s15',-.05,'heart'),('s15',1.2,'heart'),('s15',2.4,'heart'),('s16',-.1,'whoosh'),('s17',1.9,'whoosh'),('s17',('e',-.5),'hit'),('s18',-.1,'water'),('s18',1.4,'ratsch'),('s19',.1,'wisch'),('s19',('e',-.5),'hit'),('s20',.2,'wisch'),('s20',('e',-.7),'hit'),('s21',('e',-.3),'click'),('b3',-.25,'tuer'),('b3',-.1,'boom'),('s22',-.05,'heart'),('s23',-.08,'riser'),('s24',-.05,'hit2'),('s24',1.7,'hit2'),('q1',.05,'boom')]
def unheil(P,n):                                     # eigene Musik: tiefer Dauerton in e-Moll/H, langsamer Puls, reibende hohe Streicher, wird bei jedem Anzeichen dichter; Stille vor den Schrecken
    r_=np.random.default_rng(9);mu=np.zeros(n);T=n/SR;tt=np.arange(n)/SR;stufe=[P['s4']['s'],P['s7']['e'],P['s12']['e'],P['s17']['e'],P['s19']['e'],P['s20']['e']]
    dr=sum(a*np.sin(2*np.pi*f*tt+1.3*np.sin(2*np.pi*.11*tt+i)) for i,(f,a) in enumerate(((41.2,.5),(61.7,.36),(82.6,.24),(123.6,.13),(164.8,.06),(174.6,.05))))*(.8+.2*np.sin(2*np.pi*.17*tt));mu+=dr*.16
    rau=np.convolve(r_.normal(size=n),np.ones(90)/90,'same')*(.5+.5*np.sin(2*np.pi*.09*tt));mu+=rau*.30
    b=60/62;t=.0;k=0
    while t<T-.5:
        st=sum(t>=x for x in stufe);x=t_(.7);still=any(P[a]['s']-.55<t<P[a]['s']-.02 for a in('s4','s11','b3')) or P['s21']['s']<t<P['b3']['s']-.05
        if not still:
            add(mu,np.sin(2*np.pi*(38*x+3.2*(1-np.exp(-22*x))))*np.exp(-6*x),t,.30+.03*st)
            if st>=2: add(mu,np.sin(2*np.pi*(38*x+2.4*(1-np.exp(-22*x))))*np.exp(-8*x),t+.24,.2)
            for q in range(2 if st>=1 else 1): add(mu,noise(.03)*np.exp(-130*t_(.03)),t+q*b/2,.05+.012*st)
            if k%4==0:
                f=(493.9,523.3,466.2,587.3)[(k//4)%4]*(2 if st>=4 else 1);d=4*b;y=t_(d);h_=sum(np.sin(2*np.pi*f*c*y+.5*np.sin(2*np.pi*5.2*y+c*9)*(y/d)) for c in(1,1.0595,.996,1.5))*np.sin(np.pi*y/d)**1.4;add(mu,h_,t,.009+.0035*st)
            if k%8==4: z=t_(3.2);add(mu,(np.sin(2*np.pi*659.3*z)+.5*np.sin(2*np.pi*659.3*2.76*z)*np.exp(-6*z))*np.exp(-1.6*z),t,.045);add(mu,np.sin(2*np.pi*698.5*z)*np.exp(-1.7*z),t+b,.035)
        t+=b;k+=1
    for x in stufe:
        i=int(x*SR);z=t_(2.4);y=(np.sin(2*np.pi*(55*z-6*z*z))+.4*np.convolve(r_.normal(size=len(z)),np.ones(40)/40,'same')*3)*np.exp(-2.1*z);add(mu,y,x,.30)
    L=int(1.8*SR);ir=r_.normal(size=L)*np.exp(-3.4*np.arange(L)/SR);ir=np.convolve(ir,np.ones(16)/16,'same');ir/=np.sqrt((ir**2).sum());m=1<<int(np.ceil(np.log2(n+L)));mu=mu*.85+np.fft.irfft(np.fft.rfft(mu,m)*np.fft.rfft(ir,m),m)[:n]*.3
    lu=np.ones(n)
    for a,x0,x1 in(('s4',-.5,-.05),('s11',-.35,.0),('b3',-.6,-.12)): lu*=1-.93*np.clip(np.minimum((tt-P[a]['s']-x0)*14,(P[a]['s']+x1-tt)*30),0,1)
    import os
    return mu*lu*np.clip((T-tt)/1.2,0,1)*(0 if os.environ.get('OHNE') else 1)

# ---------- Der Euro (Gefängnis-Boss, eigene Fassung)
KIPP['boss']='b4'
W3['boss']={'E':(9,1.0,1.08,1.12),'B':(8,.82,.92,1.2),'G':(5,.84,.98,1.12),'N':(7,.92,1.0,1.12),'D':(2,1.0,1.02,1.1),'K':(5,1.16,1.02,1.1)}
EP2['boss']=[
('z1','E','Ein fremder Mann steht am Parkautomaten. Ihm fehlt genau ein Euro.',None,.1),
('z2','E','Du gibst ihm deinen.',None,.15),
('z3','E','Der Mann ist riesig. Und er sagt kein Wort.',None,.12),
('z4','E','Er merkt sich nur dein Gesicht.',None,.25),
('z5','E','Ein Jahr später verhaftet die Polizei den Falschen. Nämlich dich.',None,.15),
('z6','E','Du kommst in das härteste Gefängnis im ganzen Land.',None,.25),
('z7','E','Im Speisesaal drehen sich dreihundert Köpfe zu dir um.',None,.12),
('z8','E','Einer zieht dir einfach dein Tablett weg.',None,.1),
('g1','G','Dein Essen ist jetzt mein Essen!',None,.2),
('z9','E','Alle lachen. Da steht ganz hinten jemand auf.',None,.3),
('z10','E','Plötzlich ist es still. Sogar die Wärter schauen auf ihre Schuhe.',None,.2),
('z11','E','Es ist der Mann vom Parkautomaten. Dein Euro hängt an seiner Kette.',None,.25),
('b1','B','Wer hat ihm das Tablett weggenommen?',None,.35),
('z12','E','Du bekommst es sofort zurück. Und von allen anderen den Nachtisch dazu.',None,.2),
('z13','E','In deiner Zelle liegt nur eine alte Matratze.',None,.12),
('z14','E','Der Boss schaut den Wärter an. Nur ganz kurz.',None,.2),
('z15','E','Am nächsten Tag hast du ein großes Bett, einen Fernseher, und der Wärter klingelt, bevor er reinkommt.',None,.25),
('z16','E','Dann kommt ein Neuer. Acht Wärter müssen ihn festhalten.',None,.12),
('n1','N','Der Kleine da arbeitet ab heute für mich!',None,.3),
('z17','E','Der Boss klappt langsam sein Buch zu. Hinter ihm stehen dreihundert Männer auf.',None,.3),
('b2','B','Du setzt dich jetzt hin.',None,.4),
('z18','E','Der Neue setzt sich hin. Die acht Wärter auch.',None,.25),
('z19','E','Dann kommt die Direktorin.',None,.08),
('d1','D','Das war ein Irrtum. Sie dürfen nach Hause.',None,.2),
('z20','E','Dreihundert Männer trommeln zum Abschied. Nur für dich.',None,.25),
('z21','E','Der Boss bringt dich bis zum Tor.',None,.12),
('k1','K','Warum hast du mir eigentlich geholfen?',None,.35),
('b3','B','Alle sind an mir vorbeigegangen. Nur du nicht.',None,.35),
('z22','E','Das Tor geht auf. Und er geht einfach mit raus.',None,.2),
('k2','K','Warte mal. Darfst du das denn überhaupt?',None,.35),
('b4','B','Ich war hier nie eingesperrt. Das Gefängnis gehört mir.',None,.2),
('q1','-',2.0,None,0)]
SFX2['boss']=[('z1',-.05,'whoosh'),('z2',.35,'glanz'),('z3',-.05,'boom'),('z4',-.08,'whoosh'),('z5',-.1,'siren2'),('z5',('e',-.6),'hit'),('z6',-.08,'whoosh'),('z6',('e',-.25),'boom'),('z7',-.1,'whoosh'),('z8',.9,'rutsch'),('g1',-.08,'hit2'),('z9',-.06,'whoosh'),('z9',('e',-.35),'boom'),('z10',-.05,'click'),('z11',-.08,'step'),('z11',.5,'step'),('z11',('e',-.9),'glanz'),('b1',-.1,'boom'),('z12',-.05,'whoosh'),('z12',2.0,'pop'),('z12',2.4,'pop'),('z12',2.8,'pop'),('z13',-.08,'whoosh'),('z14',('e',-.4),'ding'),('z15',-.08,'tada'),('z15',('e',-1.6),'klingel'),('z16',-.1,'tuer'),('z16',1.4,'step'),('n1',-.08,'hit2'),('z17',1.2,'brett'),('z17',('e',-.9),'riser2'),('b2',-.12,'boom'),('z18',.9,'tritt'),('z18',('e',-.4),'tritt'),('z19',-.08,'whoosh'),('d1',('e',0),'print'),('z20',.1,'trom'),('z20',1.1,'trom2'),('z20',2.0,'trom'),('z21',-.08,'whoosh'),('z22',.0,'knarz'),('k2',-.06,'whoosh'),('b4',-.1,'boom'),('q1',-.35,'hit'),('q1',.0,'glanz')]
def hofgang(P,n):                                    # eigene Musik: 82 BPM, d-Moll, gezupfte Gitarre, tiefer 808-Bass, trockene Klatsche, Hi-Hats; Pausen vor den Auftritten des Bosses
    r_=np.random.default_rng(21);mu=np.zeros(n+SR*3);T=n/SR;b=60/82;N_=lambda m:440*2**((m-69)/12);tt=np.arange(n)/SR
    CH=((38,(62,65,69)),(34,(62,65,70)),(43,(62,67,70)),(33,(61,64,69)));ME=((74,None,72,69),(70,None,69,65),(67,70,None,69),(64,None,61,None))
    def gi(m,d,v): f=N_(m);x_=t_(d);y=sum(np.sin(2*np.pi*f*k*x_+k)*np.exp(-(1.6+.95*k)*x_)/k**1.15 for k in range(1,9))*np.minimum(1,x_/.003);return v*y[:int(d*SR)]*np.minimum(1,(d-t_(d))[:int(d*SR)]/.05)
    def ba(m,d): x=t_(d);f=N_(m);return np.tanh(1.7*np.sin(2*np.pi*(f*x+.9*(1-np.exp(-26*x)))))*np.exp(-1.5*x)*np.minimum(1,(d-x)/.05)
    k=0;t=0.
    while t<T:
        q=k%16;ba_,ch=CH[(k//16)%4];ml=ME[(k//16)%4];z=k//16
        if q in(0,3,6,8,11,14): add(mu,gi(ch[(0,1,2,1,2,0)[(0,3,6,8,11,14).index(q)]]-(12 if q in(0,8) else 0),1.3,.30),t+.006*r_.random(),1)
        if q%4==0 and ml[q//4] and z%2==1: add(mu,gi(ml[q//4],1.6,.36),t,1)
        if z>=1:
            if q in(0,7,10): add(mu,ba(ba_,b*(1.4 if q==0 else .7)),t,.34)
            if q in(0,10): x=t_(.22);add(mu,np.sin(2*np.pi*(46*x+3.4*(1-np.exp(-34*x))))*np.exp(-15*x),t,.42)
            if q in(4,12): x=t_(.2);c=noise(.2);c=c-np.convolve(c,np.ones(12)/12,'same');add(mu,c*np.exp(-22*x),t,.17)
            if q%2==0 or q in(13,15): x=t_(.05);c=noise(.05);c=c-np.convolve(c,np.ones(5)/5,'same');add(mu,c*np.exp(-95*x),t,.055+.02*(q%4==0))
        k+=1;t=k*b/4
    mu=mu[:n];lu=np.ones(n)
    for a,x0,x1 in(('z9',2.1,None),('b1',-.35,None),('b2',-.45,None),('b4',-.4,None)):
        s0=P[a]['s']+x0;e0={'z9':P['z11']['s'],'b1':P['b1']['e']+.1,'b2':P['b2']['e']+.15,'b4':P['b4']['e']-.1}[a];lu*=1-.88*np.clip(np.minimum((tt-s0)*16,(e0-tt)*16),0,1)
    L=int(1.1*SR);ir=r_.normal(size=L)*np.exp(-5*np.arange(L)/SR);ir/=np.sqrt((ir**2).sum());m=1<<int(np.ceil(np.log2(n+L)));mu=mu*.9+np.fft.irfft(np.fft.rfft(mu,m)*np.fft.rfft(ir,m),m)[:n]*.16;mu/=np.sqrt((mu**2).mean());import os
    return mu*.10*lu*np.clip((T-tt)/1.0,0,1)*(0 if os.environ.get('OHNE') else 1)

# ---------- Null Uhr (Silvester im Auto, eigene Fassung). Alle Sätze eine Stimme: Adam, sobald Dateien in adam/ liegen
KIPP['silv']='r1'
VE['silv']={'J':('adam','excited',1.12,1.06),'A':('adam','shouting, panicked',1.15,1.05),'F':('adam','urgent, scared',1.12,1.05),'L':('adam','nervous',1.12),'R':('adam','cold, robotic announcement',1.12),'D':('adam','low, menacing',1.14)}
W3['silv']={k:(9,1.0,1.08,1.12) for k in 'JAFL'}|{'R':(9,.94,1.0,1.14),'D':(9,.96,.94,1.12)}
EP2['silv']=[
('j1','J','Nur noch drei Sekunden, Leute!',None,.25),
('j2','J','Drei! Zwei! Eins!',None,.12),
('j3','J','Frohes neues Jahr!',None,.2),
('w0','-',1.7,None,0),
('r1','R','Achtung. Das neue Jahr hat begonnen.',None,.3),
('r2','R','Die erste Zählung startet jetzt.',None,.3),
('j4','J','Was zur Hölle war das?',None,.2),
('w1','-',1.9,None,0),
('d1','D','Ihr seid zu spät.',None,.5),
('w2','-',3.2,None,0),
('a1','A','Macht sofort auf! Ihr habt kaum noch Zeit!',None,.15),
('f1','F','Hört nicht auf ihn! Er wurde schon gezählt!',None,.5),
('a2','A','Und du wurdest auch schon gezählt.',None,.4),
('w4','-',2.9,None,0),
('l1','L','Warte mal. Warum ist mein Name rot?',None,.4),
('w5','-',4.6,None,0),
('j5','J','Hast du das gerade auch gesehen?',None,.3),
('w6','-',2.4,None,0),
('w7','-',1.5,None,0),
('j6','J','Moment mal. Wenn du hier bei uns sitzt,',None,.12),
('j7','J','wer steht dann da draußen?',None,.9),
('r3','R','Ihr habt die falsche Person mitgenommen.',None,.4),
('r4','R','Zählung beendet. Wählt eine Seite.',None,.3),
('q1','-',4.4,None,0)]
SFX2['silv']=[('j1',-.05,'whoosh'),('j3',-.12,'boom'),('j3',.5,'platsch'),('w0',.1,'boom'),('w0',.9,'boom'),('r1',-.35,'click'),('r1',-.12,'err'),('r2',-.08,'click'),('j4',-.1,'whoosh'),('w1',.1,'whoosh'),('w1',.75,'bremse'),('d1',-.1,'hit'),('d1',('e',.35),'hit2'),('w2',.9,'boom'),('w2',2.4,'whoosh'),('a1',-.25,'knock'),('a1',-.05,'hit2'),('f1',-.08,'whoosh'),('a2',-.4,'riser2'),('a2',-.02,'boom'),('w4',.0,'screech'),('w4',.9,'notif'),('w4',1.2,'pop'),('w4',1.5,'pop'),('w4',1.8,'pop'),('w4',2.2,'err'),('w5',.2,'notif'),('w5',1.6,'riser2'),('w5',3.3,'hit'),('j5',-.15,'whoosh'),('w6',.1,'vib'),('w6',1.2,'vib'),('w7',.1,'bremse'),('w7',1.0,'boom'),('j7',.0,'click'),('j7',.35,'hit'),('r3',-.2,'click'),('r4',-.1,'click'),('r4',.9,'whoosh'),('q1',-.05,'boom'),('q1',.9,'pop'),('q1',1.5,'pop')]
_sN=say
def say(who,txt):
    f='adam/'+hashlib.md5(txt.encode()).hexdigest()+'.wav'
    if FOLGE in('silv','silv2') and os.path.exists(f):
        x,sr=sf.read(f);x=x.mean(1) if x.ndim>1 else x;x=np.interp(np.arange(0,len(x)-1,sr/SR),np.arange(len(x)),x);e=np.convolve(np.abs(x),np.ones(400)/400,'same');i=np.where(e>.012)[0];x=x[max(0,i[0]-300):i[-1]+900];x=np.tanh(x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16)*1.05
    else: x=_sN(who,txt)
    if FOLGE in('silv','silv2') and who=='R': X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);x=np.fft.irfft(X*np.clip((q-260)/160,0,1)*np.clip((3800-q)/700,0,1),len(x));x=np.tanh(x*3)*.42+np.random.default_rng(5).normal(size=len(x))*.004
    return x
def nulluhr(P,n):                                    # eigene Musik: gedämpfter Party-Beat im Autoradio bis Mitternacht, dann Rauschen, tiefer Dauerton, Motor, Herzschlag, reibende Streicher
    r_=np.random.default_rng(31);mu=np.zeros(n);T=n/SR;tt=np.arange(n)/SR;ab=P['w0']['s']+1.1;b=60/126;t=0.;k=0
    while t<ab:
        x=t_(.2);add(mu,np.sin(2*np.pi*(48*x+3.6*(1-np.exp(-30*x))))*np.exp(-14*x),t,.30)
        for j,m in enumerate((57,60,64,69)): y=t_(.16);f=440*2**((m+(0,-4,3,-2)[(k//4)%4]-69)/12);add(mu,lp(((f*y)%1)*2-1,5)*np.exp(-12*y),t+b/2,.05)
        add(mu,noise(.03)*np.exp(-110*t_(.03)),t+b/2,.06);t+=b;k+=1
    ra=np.convolve(r_.normal(size=n),np.ones(3)/3,'same');mu+=ra*.05*np.clip((tt-ab)*20,0,1)*np.clip((P['r1']['s']+.1-tt)*8,0,1)
    a=np.clip((tt-ab)/1.5,0,1);dr=sum(v*np.sin(2*np.pi*f*tt+1.2*np.sin(2*np.pi*.09*tt+i)) for i,(f,v) in enumerate(((36.7,.5),(55,.4),(73.4,.26),(77.8,.16),(110,.12),(155.6,.05))));mu+=dr*.17*a*(.8+.2*np.sin(2*np.pi*.2*tt))
    V_=np.interp(tt,[0,P['r1']['s'],P['w1']['s']+.7,P['w1']['s']+1.5,P['a2']['e']+.2,P['w5']['e'],P['w7']['s'],P['w7']['s']+1.0,T],[38,38,22,0,0,86,86,0,0]);ph=np.cumsum(38+V_*.55)/SR;mu+=np.tanh(2*np.sin(2*np.pi*ph)+np.sin(4*np.pi*ph))*.05*np.clip(V_/20,0,1)+lp(r_.normal(size=n),30)*.16*V_/86
    t=P['w2']['s']+.8
    while t<T-.4:
        x=t_(.4)
        for o in(0,.22): add(mu,np.sin(2*np.pi*(42*x+3*(1-np.exp(-22*x))))*np.exp(-9*x),t+o,.34 if o==0 else .22)
        t+=.95 if t<P['w4']['s'] else .72
    for x0,f in((P['w2']['s']+1,466),(P['a2']['s'],523),(P['w5']['s']+1.4,587),(P['w6']['s'],494),(P['j7']['s']+.3,622),(P['r4']['s'],554)):
        y=t_(3.4);add(mu,sum(np.sin(2*np.pi*f*c*y+.5*np.sin(2*np.pi*5.4*y+c*7)*y/3) for c in(1,1.0595,.994,1.498))*np.sin(np.pi*y/3.4)**1.3,x0,.026)
    lu=np.ones(n)
    for s0,e0 in((ab-.02,P['r1']['s']-.35),(P['d1']['e']+.35,P['w2']['s']+.85),(P['j7']['s']-.12,P['j7']['s']+.3)): lu*=1-.85*np.clip(np.minimum((tt-s0)*20,(e0-tt)*20),0,1)
    return mu*lu*np.clip((T-tt)/1.0,0,1)*(0 if os.environ.get('OHNE') else 1)

# ---------- Shem Shem Teil 2 (Omas Mehl)
KIPP['shem2']='p1'
W3['shem2']={**W3['oma'],'F':(5,1.0,1.1,1.12)}
EP2['shem2']=[
('p1','E','Teil zwei! Woher kennt Oma das Wort Schem Schem?','Teil zwei! Woher kennt Oma das Wort Shem Shem?',.1),
('p2','M','Oma, was heißt das denn wirklich?',None,.08),
('p3','O','Setzt euch. Das ist sechzig Jahre her.',None,.12),
('p4','E','Oma hatte früher eine kleine Bäckerei.',None,.05),
('p5','E','Auf ihrem Sack sollte stehen: Schönes Mehl.',None,.08),
('p6','E','Aber der Drucker war müde. Und schrieb: Schem Schem.','Aber der Drucker war müde. Und schrieb: Shem Shem.',.12),
('p7','O','Seitdem heißt mein Mehl eben so!',None,.12),
('p8','V','Und warum habt ihr das Mehl vor mir versteckt?',None,.15),
('p9','M','Weil du morgen Geburtstag hast! Wir wollten dir einen Kuchen backen!',None,.12),
('p10','E','Memos Papa wird ganz rot.',None,.12),
('p11','E','Aber jetzt ist das Mehl weg. Die Wache hat alles aufgegessen.',None,.1),
('p12','O','Der letzte Sack liegt im Kühlschrank!',None,.12),
('p13','E','Und der Kühlschrank ist verhaftet.',None,.12),
('p14','V','Wo ist denn der Schlüssel? Den hatte ich doch gerade noch!',None,.12),
('p15','E','Der Schlüssel ist in einem Knödel. Nur in welchem?',None,.1),
('p16','E','Zehn Polizisten kauen jetzt ganz, ganz vorsichtig.',None,.35),
('p17','R','Aua! Mein Zahn!',None,.08),
('p18','M','Gefunden!',None,.12),
('p19','V','Kühlschrank, Sie sind frei!',None,.12),
('p20','E','Die Tür geht auf. Und da steht schon eine Torte.',None,.08),
('p21','E','Mit seinem Gesicht drauf.',None,.15),
('p22','O','Die habe ich gestern schon gebacken.',None,.12),
('p23','M','Oma! Und wofür war dann das ganze Schem Schem?','Oma! Und wofür war dann das ganze Shem Shem?',.12),
('p24','O','Für die Knödel natürlich!',None,.2),
('p25','E','Dann klingelt es wieder. Diesmal ist es die Feuerwehr.',None,.1),
('p26','F','Guten Abend! Hier soll es Knödel geben?',None,.15),
('p27','O','Essen ist fertig!',None,1.6)]
SFX2['shem2']=[('p1',-.05,'pop'),('p2',-.08,'whoosh'),('p4',-.1,'whoosh'),('p4',.1,'glanz'),('p6',('e',-.5),'print'),('p7',-.08,'whoosh'),('p8',-.05,'hit2'),('p9',-.08,'whoosh'),('p10',.4,'boing'),('p11',-.05,'whoosh'),('p13',.8,'click'),('p14',-.08,'whoosh'),('p15',.3,'glanz'),('p16',.3,'mampf'),('p16',1.1,'mampf'),('p16',1.9,'mampf'),('p16',2.7,'mampf'),('p17',-.12,'knock'),('p18',0,'glanz'),('p19',-.05,'click'),('p20',.2,'knarz'),('p20',('e',-.7),'tada'),('p23',-.05,'whoosh'),('p24',-.05,'boing'),('p25',.2,'klingel'),('p25',1.3,'tuer'),('p25',2.0,'step'),('p25',2.4,'step'),('p27',-.05,'glanz'),('p27',('e',.1),'tada')]
def huepf2(P,n): return huepf({**P,'o15':P['p10'],'o25':P['p17'],'o27':P['p17'],'o35':P['p24'],'o20':P['p25'],'o24':P['p27']},n)

# ---------- Der Laternenmann Teil 2
KIPP['laterne2']='m1'
W3['laterne2']={**W3['laterne'],'L':(6,.9,.88,1.12)}
EP2['laterne2']=[
('m1','N','Komm, Jonas. Und schau nicht zurück.',None,.3),
('m2','K','Wartet! Ich komme mit!',None,.35),
('m3','N','Hier hat er früher unterrichtet. Vor vierzig Jahren.',None,.3),
('m4','D','Und was ist dann passiert?',None,.45),
('m5','N','In einer Nacht ging überall das Licht aus. Er führte seine Klasse mit der Laterne nach draußen.',None,.45),
('m6','N','Aber am Ende fehlten drei Kinder.',None,.5),
('m7','K','Darum sucht er noch drei Kinder!',None,1.5),
('m8','X','Jonas Keller. Komm zur Tür.',None,.4),
('w1','-',3.0,None,0),
('m9','K','Da hinten! Da kommt das Licht!',None,.25),
('m10','N','Die Tür ist zu! Ich kenne den Code nicht!',None,.35),
('m11','K','Neun! Vier! Eins! Das ist der Code!',None,.3),
('w2','-',2.4,None,0),
('m12','K','Sie ist offen! Raus hier!',None,.5),
('w3','-',1.4,None,0),
('m13','L','Endlich. Jetzt seid ihr alle draußen.',None,.6),
('w4','-',2.2,None,0),
('m14','K','Er wollte uns gar nichts tun.',None,.35),
('m15','N','Nein. Er wollte uns nur nach Hause bringen.',None,.8),
('m16','T','Jonas! Was macht ihr denn hier draußen?',None,.3),
('m17','D','Herr Novak hat uns geholfen!',None,.4),
('m18','T','Welcher Herr Novak? Wir haben gar keinen Hausmeister.',None,.6),
('w5','-',4.6,None,0),
('q1','-',1.8,None,0)]
SFX2['laterne2']=[('m1',-.05,'schloss'),('m1',.6,'step'),('m1',1.1,'step'),('m1',1.6,'step'),('m2',-.1,'wisch'),('m3',.3,'step'),('m3',.9,'step'),('m5',1.2,'click'),('m6',('e',-.2),'hit'),('m7',('e',.3),'heart'),('w1',.2,'riser'),('w1',1.4,'hit'),('w1',2.0,'step'),('w1',2.6,'step'),('m9',-.05,'wisch'),('m10',.0,'knarz'),('m10',.5,'knock'),('m11',-.1,'wisch'),('w2',.3,'beep'),('w2',.85,'beep'),('w2',1.4,'beep'),('w2',1.9,'schloss'),('m12',-.1,'tuer'),('w3',.0,'whoosh'),('m13',-.5,'heart'),('w4',.8,'glanz'),('m16',-.15,'wisch'),('m18',('e',-.2),'heart'),('w5',.4,'wisch'),('w5',2.2,'riser'),('w5',3.6,'hit'),('q1',0,'hit')]
_sL=say
def say(who,txt):
    x=_sL(who,txt)
    if FOLGE=='laterne2' and who in 'XL':
        y=np.asarray(x,float);z=np.zeros(len(y)+int(.6*SR))
        if who=='X': y=lp(y,5);y=y-lp(y,60);y=np.tanh(y*3.2)*.5
        for d,a in ((0,1),(.07,.32),(.14,.2),(.23,.12),(.34,.08)): i=int(d*SR);z[i:i+len(y)]+=y*a
        return z*.9
    return x
def grusel2(P,n):
    tt=np.arange(n)/SR;r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1);gut=P['w4']['s']+.6
    d=sum(np.sin(2*np.pi*f*tt+.7*np.sin(2*np.pi*.08*tt*k))*a for k,(f,a) in enumerate(((49,.5),(49.5,.4),(58.27,.2),(73.4,.16),(98,.14)),1))
    mu=d*.17*(.5+.35*r(P['m5']['s'],P['m6']['e'])+.45*r(P['w1']['s'],P['w1']['e'])-1.1*r(gut-.8,gut+.6)+.75*r(P['m18']['s'],P['w5']['e']))+lp(rng.uniform(-1,1,n),12)*.03
    for i,f in enumerate((659,523)): add(mu,pluck(f,1.6,2.2),P['m8']['s']-1.15+i*.45,.34)
    mel=(659,0,587,523,587,0,494,440,0,523,494,392,440,0,0,0)
    for a,z,v in((P['w1']['s'],P['m10']['s'],.13),(P['w3']['s'],P['w4']['s'],.08),(P['w5']['s'],P['q1']['e']-.4,.13)):
        t=a+.1;k=0
        while t<z:
            f=mel[k%16]
            if f: add(mu,pluck(f*2,1.8,2.4),t,v)
            t+=.27+.012*(k%5);k+=1
    t=gut;k=0
    while t<P['m16']['s']-.2:                       # warme Auflösung in Dur
        for f in((262,330,392),(220,262,330),(175,220,262),(196,247,294))[k%4]:
            x=t_(2.6);add(mu,sum(np.sin(2*np.pi*f*c*x)*a for c,a in((1,1),(2,.3),(1.004,.6)))*np.sin(np.pi*x/2.6)**1.2,t,.05)
        t+=1.6;k+=1
    pl=r(P['w1']['e'],P['m10']['s'])*(1-r(P['m12']['e'],P['w3']['s']+.3));mu+=np.exp(-8*((tt*92/60)%1))*np.sin(2*np.pi*46*tt)*.26*pl
    return mu*np.clip((n/SR-tt)/.8,0,1)

# ---------- Sechs Regeln Teil 2
KIPP['bad2']='s1'
W3['bad2']=dict(W3['bad'])
EP2['bad2']=[
('s1','K','Tim, das ist deine eigene Nummer! Wie geht das?',None,.3),
('s2','D','Mein altes Handy! Das habe ich gestern verloren.',None,.4),
('s3','B','Kommt zu mir! Ich bin der echte Bademeister.',None,.3),
('s4','K','Aber vorhin stand da ein anderer Name!',None,.25),
('s5','B','Das war die Jacke von meinem Kollegen.',None,.6),
('s6','X','Regel sieben. Schwimmt zu Frau Sommer. Jetzt.','REGEL 7. Schwimmt zu Frau Sommer. Jetzt.',.4),
('s7','K','Tim, schau! Da leuchtet etwas in ihrer Tasche!',None,1.1),
('s8','D','Ich rufe jetzt mein altes Handy an.',None,.2),
('w1','-',2.8,None,0),
('s9','K','Das klingelt ja bei Frau Sommer!',None,.6),
('s10','F','Ihr solltet doch nur auf mich hören.',None,.7),
('s11','B','Raus aus dem Wasser! Lauft zu mir!',None,1.3),
('s12','K','Emil ist noch in der Umkleide!',None,.25),
('s13','B','Den Schlüssel hat sie mir selbst gegeben.',None,1.2),
('s14','E','Sie hat das Handy! Ich habe es gesehen. Da hat sie mich eingesperrt!',None,.5),
('s15','K','Sie rennt zum Bus!',None,1.1),
('s16','B','Weit kommt sie nicht.',None,2.2),
('s17','K','Sie war erst seit gestern unsere Lehrerin.',None,.4),
('s18','B','Tim, das ist dein altes Handy. Es ist aus.',None,1.0),
('s19','X','Regel acht. Schau noch mal nach dem Bademeister auf dem Stuhl.','REGEL 8. Schau noch mal nach dem Bademeister auf dem Stuhl.',.4),
('w2','-',5.6,None,0),
('q1','-',1.7,None,0)]
SFX2['bad2']=[('s1',-.05,'hit'),('s2',-.1,'wisch'),('s3',-.1,'platsch'),('s4',-.1,'wisch'),('s7',-.1,'wisch'),('s7',('e',.0),'riser'),('s8',.5,'click')]+[('w1',.35+i*.8+j,'nach') for i in range(3) for j in (0,.22)]+[('s9',-.15,'hit'),('s9',0.2,'nach'),('s10',('e',.05),'heart'),('s11',-.1,'pfeife'),('s11',('e',.0),'platsch'),('s11',('e',.45),'pfeife'),('s12',-.35,'knock'),('s12',.9,'knock'),('s13',('e',.05),'schloss'),('s13',('e',.45),'tuer'),('s15',-.15,'wisch'),('s15',('e',.0),'lauf'),('s16',('e',-.3),'siren2'),('s16',('e',.9),'bremse'),('s17',-.1,'wisch'),('s18',('e',.1),'heart'),('w2',.9,'riser'),('w2',1.7,'heart'),('w2',2.9,'wisch'),('w2',3.35,'hit'),('q1',0,'hit')]+[(b,-.32,'nach') for b in('s6','s19')]
_sB2=say
def say(who,txt):
    x=_sB2(who,txt)
    if FOLGE=='bad2' and who=='X':
        y=np.asarray(x,float);y=lp(y,5);y=y-lp(y,60);y=np.tanh(y*3.2)*.5;z=np.zeros(len(y)+int(.4*SR))
        for d,a in ((0,1),(.07,.32),(.14,.2),(.23,.12)): i=int(d*SR);z[i:i+len(y)]+=y*a
        return z*.9
    return x
def jagd2(P,n):
    tt=np.arange(n)/SR;r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1);mu=np.zeros(n)
    d=sum(np.sin(2*np.pi*f*tt+.6*np.sin(2*np.pi*.1*tt*k))*a for k,(f,a) in enumerate(((55,.5),(55.4,.4),(65.4,.22),(82.4,.18),(110,.12)),1))
    mu+=d*.15*(.5+.5*r(P['s6']['s'],P['s9']['s'])-.6*r(P['s16']['e']+1.6,P['s17']['s']+.4)+1.0*r(P['s18']['e'],P['w2']['s']+1))
    b=60/108;t=0;k=0;bs=(55,55,65.4,55,49,49,65.4,73.4)
    while t<n/SR-.3:
        if not(P['w1']['s']<=t<P['s9']['s'] or t>P['s16']['e']+1.6):
            for q in range(4): add(mu,pluck(bs[(k//4)%8]*(2 if q==3 else 1),.22,14),t+q*b/4,.17)
            add(mu,noise(.04)*np.exp(-90*t_(.04)),t+b/2,.07)
            if k%2==0: add(mu,np.sin(2*np.pi*52*t_(.25))*np.exp(-14*t_(.25)),t,.35)
        if k%8==0: add(mu,pluck((440,523,415,494)[(k//8)%4],2.4,1.8),t,.05)
        t+=b;k+=1
    return (mu+lp(rng.uniform(-1,1,n),20)*.05*(.7+.3*np.sin(2*np.pi*.4*tt)))*np.clip((n/SR-tt)/.8,0,1)

# ---------- Klassenfahrt Teil 2
KIPP['reise2']='t1'
W3['reise2']={**W3['reise'],'A':(6,1.1,1.02,1.12),'R':(1,.9,.96,1.12)}
EP2['reise2']=[
('t1','K','Raus hier! Schnell!',None,.25),
('t2','M','Die Tür geht nicht auf!',None,.3),
('t3','H','Die habe ich abgeschlossen. Der Mann holt euch gleich ab.',None,.6),
('t4','X','Regel sechs. Lauft in das Lager. Dort sitzt Herr Brandt.','REGEL 6. Lauft in das Lager. Dort sitzt Herr Brandt.',.35),
('t5','H','Halt! Stehen bleiben!',None,.1),
('w1','-',1.9,None,0),
('t6','K','Herr Brandt! Sie sind ja gar nicht krank!',None,.35),
('t7','A','Der Mann hat meinen Bus gestohlen. Und mich hier eingesperrt.',None,.4),
('t8','D','Schreiben Sie mir die ganze Zeit die Regeln?',None,.35),
('t9','A','Nein. Mein Handy hat er auch.',None,.4),
('t10','M','Aber wer schreibt uns dann?',None,.7),
('t11','X','Regel sieben. Ich bin im Bus. Und ich schlafe nicht.','REGEL 7. Ich bin im Bus. Und ich schlafe nicht.',.3),
('w2','-',2.8,None,0),
('t12','K','Frau Krüger! Sie war die ganze Zeit wach!',None,.4),
('t13','R','Ich habe seinen Tee heimlich weggekippt.',None,.5),
('t14','G','Noch fünf Minuten bis zum Tunnel.',None,.4),
('t15','A','Hier ist mein Ersatzschlüssel! Drück den roten Knopf, Leo!',None,.2),
('w3','-',1.9,None,0),
('t16','G','Was ist denn jetzt los? Der Bus ist aus!',None,.35),
('t17','R','Ihre Fahrt ist zu Ende. Die Polizei ist schon da.',None,1.5),
('t18','K','Alle sind in Sicherheit. Wir haben es geschafft!',None,.4),
('t19','M','Leo, schau mal. Das lag auf seinem Sitz.',None,.3),
('t20','D','Das ist eine Liste. Wir waren nur die Ersten.',None,.2),
('w4','-',4.2,None,0),
('q1','-',1.7,None,0)]
SFX2['reise2']=[('t1',-.05,'hit'),('t1',.3,'lauf'),('t2',-.2,'knock'),('t2',.6,'knock'),('t3',-.1,'wisch'),('t5',-.1,'hit'),('t5',.5,'lauf'),('w1',.1,'lauf'),('w1',1.2,'tuer'),('t6',-.1,'wisch'),('t9',('e',0),'heart'),('t10',('e',.1),'heart'),('w2',-.1,'wisch'),('w2',.2,'riser'),('w2',1.3,'hit'),('t12',-.1,'wisch'),('t14',-.1,'heart'),('t15',-.1,'schluessel') if False else ('t15',-.1,'wisch'),('w3',.75,'click'),('w3',.8,'beep'),('w3',1.0,'bremse'),('t16',-.1,'hit'),('t17',-.1,'wisch'),('t17',('e',-.2),'siren2'),('t18',-.1,'wisch'),('t19',-.1,'wisch'),('w4',.3,'riser'),('w4',2.4,'hit'),('q1',0,'heart')]+[(b,-.32,'nach') for b in('t4','t11')]
_sR2=say
def say(who,txt):
    x=_sR2(who,txt)
    if FOLGE=='reise2' and who=='X':
        y=np.asarray(x,float);y=lp(y,5);y=y-lp(y,60);y=np.tanh(y*3.2)*.5;z=np.zeros(len(y)+int(.4*SR))
        for d,a in ((0,1),(.07,.32),(.14,.2),(.23,.12)): i=int(d*SR);z[i:i+len(y)]+=y*a
        return z*.9
    return x
def fahrt2(P,n):                                 # Motorbrummen im Bus, tickende Uhr, Puls; im Lager gedämpft
    tt=np.arange(n)/SR;r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1);mu=np.zeros(n)
    bus=r(P['w2']['s']-.1,P['w2']['s'])*(1-r(P['t12']['s']-.2,P['t12']['s']))+r(P['t13']['s']-.2,P['t13']['s'])*(1-r(P['t15']['s']-.2,P['t15']['s']))
    mu+=(lp(rng.uniform(-1,1,n),60)*1.6+np.sin(2*np.pi*58*tt)*.06+np.sin(2*np.pi*87*tt)*.03)*.5*bus
    d=sum(np.sin(2*np.pi*f*tt+.6*np.sin(2*np.pi*.1*tt*k))*a for k,(f,a) in enumerate(((49,.5),(49.4,.4),(58.3,.24),(73.4,.18),(98,.1)),1))
    mu+=d*.15*(.5+.4*r(P['t10']['s'],P['w2']['s']+1)-.4*r(P['t12']['s'],P['t13']['s'])+.4*r(P['t14']['s'],P['w3']['s'])-.8*r(P['t17']['e'],P['t18']['s'])+.9*r(P['t20']['s'],P['w4']['s']+2))
    b=60/112;t=0;k=0;bs=(49,49,58.3,49,43.7,43.7,58.3,65.4)
    while t<n/SR-.3:
        if t<P['w1']['s']+1.5 or P['t13']['s']<t<P['w3']['s']+.9:
            for q in range(4): add(mu,pluck(bs[(k//4)%8]*(2 if q==3 else 1),.2,15),t+q*b/4,.17)
            if k%2==0: add(mu,np.sin(2*np.pi*50*t_(.25))*np.exp(-14*t_(.25)),t,.35)
        if t<P['t17']['e'] or t>P['t20']['s']: add(mu,noise(.02)*np.exp(-160*t_(.02)),t,.10); add(mu,np.sin(2*np.pi*2100*t_(.03))*np.exp(-110*t_(.03)),t+b/2,.05)
        t+=b;k+=1
    t=P['t17']['e']+1.3;k=0
    while t<P['t20']['s']-.5:
        for f in((262,330,392),(196,247,294),(220,262,330),(175,220,262))[k%4]: x=t_(2.4);add(mu,sum(np.sin(2*np.pi*f*c*x)*a for c,a in((1,1),(2,.3),(1.004,.6)))*np.sin(np.pi*x/2.4)**1.2,t,.05)
        t+=1.5;k+=1
    return mu*np.clip((n/SR-tt)/.8,0,1)

# ---------- Klappe 42
KIPP['take']='n5'
W3['take']={'K':(5,1.14,1.03,1.08),'F':(3,1.05,1.03,1.05),'R':(9,1.0,1.06,1.12),'S':(7,1.05,1.04,1.08),'B':(6,.84,1.0,1.14)}
EP2['take']=[
('n1','K','In dieser Stadt hat jeder',None,1.3),
('n2','F','Geht es dem Jungen gut?',None,.4),
('n3','R','Das stand nicht im Drehbuch!',None,.25),
('n4','R','Kann bitte jemand nach dem Jungen sehen?',None,.1),
('w2','-',2.3,None,0),
('n5','K','Wo bin ich hier?',None,.2),
('w3','-',1.1,None,0),
('n6','R','Oh nein.',None,.35),
('n7','R','Alle Schauspieler sofort raus hier!',None,.35),
('n8','K','Was? Warum bin ich hier?',None,.35),
('n9','R','Hey, mein Freund! Keine Sorge. Alles wird gut. Bleib bitte ganz ruhig stehen.',None,.3),
('n10','K','Wie lange bin ich schon hier?',None,.2),
('w4','-',1.0,None,0),
('n11','K','Wo ist meine Familie?',None,.4),
('n12','K','Und wo sind sie jetzt?',None,.15),
('n13','R','Alarm! Haltet ihn auf!',None,.35),
('w5','-',9.4,None,0),
('n14','K','Was passiert hier?',None,.35),
('n15','S','Äh, wir sind Schauspieler, Bruder. So wie du.',None,.3),
('n16','K','Warum bin ich ein Schauspieler?',None,.25),
('n17','B','Hey, du! Was machst du denn hier?',None,.2),
('n18','K','Schnell, schnell, schnell!',None,.7),
('w6','-',1.5,None,0),
('n19','B','Sorry, Kleiner.',None,.35),
('n20','B','Und Klappe, die zweiundvierzigste!',None,.15),
('w7','-',1.0,None,0),
('n21','K','In dieser Stadt kann jeder Hund sprechen! Außer',None,.5),
('n22','K','Moment mal.',None,.4),
('n23','K','Was ist das denn?',None,.1),
('w8','-',2.7,None,0)]
SFX2['take']=[('n1',('e',-.12),'bonk'),('n1',('e',.35),'plumps'),('n4',('e',.0),'glitch'),('w2',.35,'glitch'),('w2',.9,'glitch'),('w2',1.4,'aus'),('w3',.0,'lauf'),('n6',-.1,'hit'),('n7',.2,'lauf'),('n8',-.1,'wisch'),('n10',-.1,'wisch'),('n11',-.1,'heart'),('n12',-.1,'hit'),('n13',('e',.0),'click'),('w5',.0,'alarm'),('w5',1.2,'alarm'),('w5',2.4,'alarm'),('w5',.3,'lauf'),('w5',1.75,'whoosh'),('w5',2.15,'bonk'),('w5',2.6,'plumps'),('w5',3.2,'lauf'),('w5',4.35,'tuer'),('w5',6.0,'wisch'),('w5',7.6,'riser'),('n17',-.12,'hit'),('n18',-.1,'wisch'),('n18',.35,'kritz'),('n18',.9,'kritz'),('w6',.0,'hit'),('w6',.5,'step'),('n19',-.1,'heart'),('n20',('e',.0),'beep'),('n20',('e',.12),'glanz'),('w7',.05,'whoosh'),('n22',-.05,'hit'),('n23',-.1,'wisch'),('n23',('e',.1),'riser'),('w8',1.0,'hit'),('w8',1.7,'heart')]
_sT=S
def S(n):
    if n=='bonk': t=t_(.4); return (np.sin(2*np.pi*(190+170*np.exp(-14*t))*t)*np.exp(-9*t)+lp(noise(.4),6)*np.exp(-50*t))*1.2
    if n=='plumps': t=t_(.4); return (np.sin(2*np.pi*70*t)*np.exp(-12*t)+lp(noise(.4),24)*np.exp(-16*t)*2)*1.0
    if n=='glitch': t=t_(.45); k=(np.floor(t*38)*7919%13)/13; return np.sign(np.sin(2*np.pi*(300+2400*k)*t))*(k>.35)*np.exp(-3*t)*.22
    if n=='aus': t=t_(1.1); return np.sin(2*np.pi*(420*t-180*t*t))*np.exp(-2.4*t)*.5
    if n=='alarm': t=t_(1.1); return np.tanh(2.2*np.sin(2*np.pi*(520*t+90*(1-np.cos(2*np.pi*t/1.1))/(2*np.pi)*2.2)))*np.minimum(1,t*30)*np.clip((1.1-t)*14,0,1)*.24
    if n=='kritz': t=t_(.42); return lp(noise(.42),3)*(.5+.5*np.sin(2*np.pi*11*t))**2*np.clip((.42-t)*12,0,1)*.7
    return _sT(n)
def studio(P,n):
    tt=np.arange(n)/SR;r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1);mu=np.zeros(n)
    def froh(a,z):                              # fröhliches Zupfen der heilen Stadt
        t=a;k=0;ak=((262,330,392,523),(349,440,523,698),(392,494,587,784),(262,330,392,523))
        while t<z:
            A=ak[(k//8)%4];add(mu,pluck(A[(0,2,1,3,0,2,3,1)[k%8]]*1,1.1,5),t,.16)
            if k%4==0: add(mu,pluck(A[0]/2,.8,5),t,.22)
            if k%8==6: add(mu,pluck(A[3]*2,.7,7),t,.08)
            t+=.17;k+=1
    froh(0,P['n1']['e']-.1);froh(P['w7']['s']+.35,P['n21']['e'])
    a,z=P['n2']['s']-.2,P['w7']['s'];an=r(a,a+.6)*(1-r(z-.1,z))+r(P['n22']['s'],P['n22']['s']+.8)
    d=sum(np.sin(2*np.pi*f*tt+.6*np.sin(2*np.pi*.11*tt*k))*a_ for k,(f,a_) in enumerate(((49,.5),(49.5,.4),(73.4,.24),(98,.16),(116.5,.1)),1))
    mu+=d*.15*an*(.55+.4*r(P['w2']['s'],P['w2']['s']+1.5)+.35*r(P['n12']['s'],P['w5']['s']))+lp(rng.uniform(-1,1,n),16)*.04*an
    b=60/126;t=P['n13']['e'];k=0;bs=(49,49,58.3,49,65.4,65.4,58.3,46.2)      # Flucht
    while t<P['n14']['s']-1.9 or P['n17']['s']<t<P['w6']['s']+.2 or t<P['n17']['s']:
        if t<P['n14']['s']-1.9 or t>=P['n17']['s']:
            for q in range(4): add(mu,pluck(bs[(k//4)%8]*(2 if q==3 else 1),.2,15),t+q*b/4,.18)
            add(mu,np.sin(2*np.pi*52*t_(.25))*np.exp(-14*t_(.25)),t,.35);add(mu,noise(.04)*np.exp(-90*t_(.04)),t+b/2,.08)
        t+=b;k+=1
    for q in('w2','w4','n19'): 
        for i,f in enumerate((587,554,440)): add(mu,pluck(f,2.2,1.8),P[q]['s']+.2+i*.42,.10)
    return mu*np.clip((n/SR-tt)/.15,0,1)

# ---------- Der Zettel Teil 2
KIPP['fenster2']='a14'
W3['fenster2']=dict(W3['fenster'])
EP2['fenster2']=[
('a1','E','Er steht direkt hinter dir. Und du hältst still.',None,.2),
('a2','E','Im schwarzen Display siehst du, wie er näher kommt.',None,.1),
('r1','-',1.3,None,0),
('a3','E','Da vibriert dein Handy. Unbekannte Nummer.',None,.1),
('r2','-',2.6,None,0),
('a4','E','Du gähnst laut. Und gehst ganz langsam zur Tür.',None,.25),
('a5','E','Hinter dir knarrt der Boden. Ein Schritt. Noch einer.',None,.2),
('a6','F','Jetzt! Kommen Sie raus!',None,.2),
('a7','E','Sie zieht dich in den Flur und schließt von außen ab.',None,.25),
('a8','E','Drinnen rüttelt er an der Klinke. Dann wird es still.',None,.45),
('a9','F','Er versteckt sich in Wohnungen. Erst in meiner. Jetzt in Ihrer.',None,.3),
('a10','E','Endlich Blaulicht. Die Polizei stürmt deine Wohnung.',None,.3),
('a11','P','Hier ist überhaupt niemand.',None,.2),
('a12','E','Das Fenster zur Feuertreppe steht offen.',None,.3),
('a13','P','Und welche Frau meinen Sie? Drüben wohnt seit zwei Jahren niemand.',None,.35),
('a14','E','Du drehst dich um. Der Flur ist leer.',None,.35),
('a15','E','Und dein Schlüssel steckt nicht mehr.',None,.3),
('a16','E','An deiner Tür klebt ein Zettel.',None,.1),
('r3','-',2.4,None,0),
('a17','E','Drüben geht das Licht wieder an.',None,.35),
('a18','E','Da stehen sie. Alle beide.',None,.15),
('r4','-',3.0,None,0)]
SFX2['fenster2']=[('a1',-.05,'hit'),('a2',.3,'knarz'),('r1',.0,'tritt'),('r1',.7,'tritt'),('a3',-.05,'vib'),('a3',.5,'vib'),('r2',-.1,'whoosh'),('a4',-.1,'whoosh'),('a4',1.6,'tritt'),('a4',2.3,'tritt'),('a5',.1,'knarz'),('a5',1.75,'tritt'),('a5',2.6,'tritt'),('a6',-.15,'hit'),('a6',.55,'tuer'),('a7',-.05,'whoosh'),('a7',('e',-.7),'tuer'),('a7',('e',-.15),'schloss'),('a8',.2,'ruettel'),('a8',.9,'ruettel'),('a9',-.1,'whoosh'),('a10',-.1,'siren2'),('a10',('e',-.6),'boom'),('a11',-.1,'whoosh'),('a12',-.1,'wind'),('a13',-.1,'whoosh'),('a13',2.0,'heart'),('a14',-.1,'whoosh'),('a14',('e',-.7),'hit'),('a15',-.05,'whoosh'),('a15',('e',-.4),'heart'),('a16',-.1,'riser2'),('r3',.0,'hit'),('r3',.0,'boom'),('a17',('e',-.35),'klick2'),('a18',-.1,'hit'),('r4',.0,'riser2'),('r4',.9,'boom'),('r4',1.7,'heart')]
_sF=S
def S(n):
    if n=='ruettel':
        x=np.zeros(int(.6*SR))
        for i in range(5): add(x,noise(.05)*np.exp(-70*t_(.05))+np.sin(2*np.pi*(150+30*(i%2))*t_(.05))*np.exp(-50*t_(.05)),i*.105,.75)
        return x
    return _sF(n)
def nachts2(P,n):
    tt=np.arange(n)/SR; r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1); ru=r(P['a8']['e']-.4,P['a9']['s'])*(1-r(P['a14']['s'],P['a14']['e']))
    d=sum(np.sin(2*np.pi*f*tt+.8*np.sin(2*np.pi*.06*tt*k))*a for k,(f,a) in enumerate(((41.2,.55),(41.6,.4),(61.7,.2),(65.4,.16),(87.3,.10)),1))
    mu=d*.18*(.75-.3*ru+.5*r(P['a16']['s'],P['r3']['s']+.2))+lp(rng.uniform(-1,1,n),14)*.10*(.6+.4*np.sin(2*np.pi*.13*tt))
    t=0;k=0
    while t<n/SR-.5:
        h_=t<P['a9']['s'] or t>P['a14']['s']
        if h_:
            for o,a in((0,.5),(.2,.36)): add(mu,np.sin(2*np.pi*48*t_(.2))*np.exp(-17*t_(.2)),t+o,a)
        else: add(mu,noise(.018)*np.exp(-260*t_(.018)),t,.2)
        if k%6==0: add(mu,pluck((330,311,294,311)[(k//6)%4],2.8,1.4),t,.08)
        if t>P['a16']['s'] and k%2==0: add(mu,pluck(82.4*(1 if k%4 else 1.0595),1.2,3),t,.2)
        t+=.5 if P['a4']['s']<t<P['a7']['s'] else .66; k+=1
    a=P['a11']['s']-.1; st_=np.clip(np.minimum((tt-a)*8,(P['a12']['s']-tt)*8),0,1)*.85
    return mu*(1-st_)*1.15*np.clip((n/SR-tt)/.5,0,1)

# ---------- Der falsche Bruder Teil 2
KIPP['bruder2']='c16'
W3['bruder2']={**W3['bruder'],'A':(5,1.02,1.0,1.14)}
EP2['bruder2']=[
('c1','E','Er steht in der Tür. Den Ausweis hältst du hinter deinem Rücken.',None,.2),
('c2','K','Ich suche nur ein Handtuch.',None,.2),
('c3','B','Dann such mal schön weiter.',None,.3),
('c4','E','Regel Nummer drei. Hör auf den Hund. Er hat es zuerst gemerkt.',None,.2),
('c5','E','Du lässt Bruno an dem kaputten Handy schnuppern. Und er rennt los.',None,.15),
('c6','E','Durch den Regen. Bis zum alten Hafen.',None,.25),
('c7','E','Vor Halle sieben bleibt er stehen. Und wedelt mit dem Schwanz.',None,.25),
('c8','E','Du klopfst euer Geheimzeichen.',None,.15),
('w1','-',1.1,None,0),
('c9','E','Und von drinnen klopft jemand zurück.',None,.75),
('c10','E','Da sitzt er. Dein echter Bruder.',None,.25),
('c11','A','Frosch! Ich wusste, dass du mich findest!',None,.25),
('c12','E','Die Lampe hält er mit links.',None,.3),
('c13','K','Wer ist der Mann bei uns zu Hause?',None,.25),
('c14','A','Das ist Martin. Er war mit mir auf dem Schiff. Alle haben uns verwechselt. Und er wollte mein Leben.',None,.35),
('c15','E','Zu Hause deckt Mama gerade den Tisch. Da geht die Tür auf.',None,.35),
('c16','A','Mama? Ich bin es!',None,.35),
('c17','E','Zwei Brüder. Ein Gesicht. Und Mama weiß nicht, wer der echte ist.',None,.25),
('c18','E','Aber du weißt, wie du es beweisen kannst.',None,.2),
('c19','K','Was haben wir im Baumhaus versteckt?',None,.35),
('c20','B','Eine Schatzkiste natürlich!',None,.35),
('c21','A','Welches Baumhaus? Wir hatten nie eins.',None,.5),
('c22','E','Zehn Minuten später klicken die Handschellen.',None,.25),
('c23','E','Und Bruno schläft wieder vor dem richtigen Bett.',None,.4),
('c24','E','Nur eins verstehst du nicht. Auf beiden Ausweisen steht derselbe Geburtstag.',None,.4),
('c25','K','Mama, warum sehen sie gleich aus?',None,.6),
('c26','M','Damals habe ich zwei Babys bekommen.',None,.3),
('w2','-',2.8,None,0)]
SFX2['bruder2']=[('c1',-.05,'boom'),('c1',('e',-.5),'heart'),('c2',-.08,'whoosh'),('c3',-.08,'hit2'),('c4',-.1,'boom'),('c5',-.08,'whoosh'),('c5',1.2,'schnueff'),('c5',1.9,'schnueff'),('c5',('e',-.4),'lauf'),('c6',-.1,'regen'),('c6',.0,'lauf'),('c6',2.0,'regen'),('c7',-.1,'whoosh'),('c7',1.2,'regen'),('c8',-.1,'whoosh'),('w1',.0,'knock'),('c9',('e',.05),'knock'),('c10',-.25,'tuer'),('c10',-.05,'glanz'),('c11',-.1,'whoosh'),('c12',-.05,'glanz'),('c13',-.1,'whoosh'),('c14',-.1,'whoosh'),('c14',('e',-.4),'hit'),('c15',-.1,'whoosh'),('c15',('e',-.35),'tuer'),('c16',-.1,'hit'),('c17',-.08,'riser2'),('c17',.0,'hit2'),('c17',.8,'hit2'),('c18',-.08,'whoosh'),('c19',-.08,'whoosh'),('c20',-.08,'hit2'),('c21',-.08,'whoosh'),('c21',('e',-.5),'hit'),('c22',-.2,'siren2'),('c22',('e',-.25),'schloss'),('c23',-.1,'glanz'),('c24',-.08,'hit2'),('c24',('e',-.55),'hit'),('c25',-.08,'whoosh'),('c26',-.3,'heart'),('c26',('e',-.45),'riser'),('w2',.0,'boom'),('w2',.9,'heart'),('w2',1.8,'heart')]
_sB=S
def S(n):
    if n=='regen': t=t_(2.4); return (noise(2.4)*.5+lp(noise(2.4),8)*.9)*np.clip(np.minimum(t*4,(2.4-t)*4),0,1)*.16
    if n=='schnueff': t=t_(.32); return lp(noise(.32),5)*np.sin(np.pi*np.clip(t/.32,0,1))**2*(.4+.6*(np.sin(2*np.pi*7*t)>0))*1.1
    return _sB(n)
def heimkehr(P,n):                                   # Teil 2: düster, Lauf durch den Regen mit Puls, warmes Klavier beim echten Bruder, Spannung bei der Probe, offenes Ende
    r_=np.random.default_rng(21);tt=np.arange(n)/SR;r=lambda a,b:np.clip((tt-a)/max(.01,b-a),0,1);mu=np.zeros(n)
    warm=lambda x:P['c10']['s']-.1<x<P['c13']['s'] or P['c22']['e']<x<P['c24']['s']
    wm=r(P['c10']['s']-.4,P['c10']['s'])*(1-r(P['c13']['s'],P['c13']['s']+.6))+r(P['c22']['e'],P['c22']['e']+.4)*(1-r(P['c24']['s']-.2,P['c24']['s']+.3))
    dr=sum(a*np.sin(2*np.pi*f*tt+1.3*np.sin(2*np.pi*.11*tt+i)) for i,(f,a) in enumerate(((41.2,.5),(61.7,.36),(82.6,.24),(123.6,.13),(174.6,.05))))
    mu+=dr*.16*(1-.9*wm)*(1+.4*r(P['c24']['s'],P['w2']['s']))
    t=0;k=0;b=60/104
    while t<n/SR-.4:
        lauf=P['c5']['e']-.4<t<P['c8']['s'];probe=P['c16']['e']<t<P['c21']['s']
        if lauf:
            add(mu,np.sin(2*np.pi*(44*t_(.4)+3*(1-np.exp(-22*t_(.4)))))*np.exp(-9*t_(.4)),t,.5)
            for q in range(4): add(mu,pluck((82.4,82.4,98,77.8)[(k//2)%4]*(1+(q==3)),.25,12),t+q*b/4,.16)
        elif not warm(t) and k%2==0:
            add(mu,np.sin(2*np.pi*(38*t_(.7)+3.2*(1-np.exp(-22*t_(.7)))))*np.exp(-6*t_(.7)),t,.34)
            if probe: add(mu,noise(.03)*np.exp(-130*t_(.03)),t+b,.08)
            if k%8==0: add(mu,pluck((659,698,622,587)[(k//8)%4],2.6,1.8),t,.07)
        if warm(t):
            A=((262,330,392,523),(220,262,330,440),(175,262,349,440),(196,247,294,392))[(k//4)%4]
            for q,f in enumerate((A[k%4],A[(k+2)%4])): add(mu,pluck(f,2.4,1.9),t+q*b/2,.17)
            if k%4==0: add(mu,pluck(A[0]/2,2.8,1.5),t,.2)
        t+=b;k+=1
    a=P['c21']['s']-.35;st_=np.clip(np.minimum((tt-a)*10,(P['c21']['e']-.4-tt)*8),0,1)*.85+np.clip(np.minimum((tt-P['c26']['s']+.5)*6,(P['c26']['e']-tt)*8),0,1)*.7
    return mu*(1-np.clip(st_,0,.95))*1.1*np.clip((n/SR-tt)/.6,0,1)

KIPP['reihe']='w2'
VE['reihe']={'E':('adam','lässig, erzählend',1.12,1.1),'M':('asozial','',1.12,1.08),'U':('harry','rotzig, Straßenslang, frech',1.12,1.1),'L':('charlie','frech, Straßenslang, tief',1.14,1.08),'V':('callum','rau, tief, genervt, Straßenslang',1.12,1.1),'F':('liam','frech, rotzig, laut, jung',1.12,1.1),'K':('will','nerdy, whiny, nasal',1.0,1.16,1.42),'A':('eric','nerdy, whiny, nasal',1.06,1.14,1.12),'T':('bill','streng, genervt',1.12,1.08),'D':('lenny_ersatz','tief, ruhig, drohend',1.14)}
ELV['lenny_ersatz']='nPczCjzI2devNBz1zQrb'
W3['reihe']={k:(9,1,1,1) for k in 'EMULVFKATD'}
EP2['reihe']=[
('e1','E','Klasse acht C. Das hier ist die letzte Reihe.','Klasse 8c. Das hier ist die letzte Reihe.',.12),
('e2','E','Fünf Jungs. Null Hausaufgaben.',None,.15),
('e3','E','Und ganz vorne: Marco und Kroko.',None,.15),
('e4','E','Die zwei verpetzen uns. Jeden Tag.',None,.12),
('k1','K','Herr Brandt! Da hinten ist ein Handy an!',None,.06),
('a1','A','Herr Brandt! Da hinten kaut einer Kaugummi!',None,.06),
('k2','K','Herr Brandt! Da hinten atmet einer zu laut!',None,.15),
('t1','T','Nachsitzen! Alle fünf!',None,.2),
('v1','V','Juckt uns nicht, lan!',None,.15),
('t4','T','Dann rufe ich eure Eltern an!',None,.15),
('m1','M','Juckt uns auch nicht, Digga!',None,.45),
('u1','U','Yeter lan! Operation Papierkugel!',None,.2),
('l1','L','Macht die nass! Dann fliegen die besser.',None,.7),
('f1','F','Drei, zwei, eins, Feuer!',None,.0),
('w1','-',2.8,None,0),
('k3','K','Ihh! Die Kugeln sind nass!',None,.1),
('a2','A','Herr Brandt! Hier drinnen regnet es!',None,.15),
('t2','T','Quatsch. Drinnen regnet es nicht.',None,1.0),
('k6','K','Ich mache jetzt Beweisfotos!',None,1.5),
('e5','E','Ab da haben wir ein bisschen übertrieben.',None,.15),
('m2','M','Ein bisschen?',None,1.45),
('l2','L','Hadi lan! Die habe ich die ganze Nacht geknetet.',None,.2),
('f2','F','Und die hier ist fürs Petzen!',None,.2),
('w2','-',3.6,None,0),
('t3','T','Wer war das?',None,.35),
('k7','K','Ich habe alles fotografiert!',None,.9),
('t5','T','Da bist ja nur du drauf.',None,.2),
('m3','M','Oha, Digga! Das war die Selfiekamera!',None,1.0),
('d1','D','Letzte Reihe. Mitkommen.',None,.5),
('q1','-',2.8,None,0)]
SFX2['reihe']=[('e1',-.05,'klingel'),('e2',.0,'pop'),('e3',-.08,'whoosh'),('k1',-.08,'whoosh'),('a1',-.08,'whoosh'),('k2',-.08,'whoosh'),('t1',-.05,'hit2'),('v1',-.08,'whoosh'),('t4',-.05,'hit2'),('m1',-.06,'whoosh'),('m1',('e',.02),'boing'),('u1',-.05,'hit2'),('l1',-.08,'whoosh'),('l1',.9,'platsch'),('f1',-.08,'whoosh')]+[('w1',.05+i*.17,'whoosh') for i in range(8)]+[('w1',.4+i*.25,'klatsch') for i in range(9)]+[('k3',-.05,'klatsch'),('a2',-.05,'whoosh'),('t2',-.05,'whoosh'),('t2',('e',.3),'whoosh'),('t2',('e',.5),'klatsch'),('k6',-.05,'whoosh'),('k6',('e',.1),'click'),('k6',('e',.4),'click'),('k6',('e',.7),'click'),('k6',('e',1.0),'whoosh'),('k6',('e',1.15),'klatsch'),('e5',-.05,'whoosh'),('m2',('e',.02),'piep'),('m2',('e',.55),'boom'),('q1',.3,'piep'),('l2',-.05,'thud'),('f2',-.05,'whoosh'),('f2',.4,'knarz'),('f2',1.0,'knarz'),('w2',.0,'boing'),('w2',.05,'whoosh'),('w2',.3,'wind'),('w2',2.2,'platsch'),('w2',2.2,'boom'),('w2',2.25,'klatsch'),('k7',-.05,'whoosh'),('t5',-.05,'whoosh'),('m3',-.05,'boing'),('m3',('e',.35),'tuer'),('d1',-.1,'hit'),('q1',0,'hit2'),('q1',.7,'pop')]
KIPP['reihe2']='w2'
VE['reihe2']={**VE['reihe'],'W':('harry','flüstert geheimnisvoll, verschwörerisch',1.3,1.04)}
W3['reihe2']={k:(9,1,1,1) for k in 'EMULVFKATDW'}
_r={x[0]:x for x in EP2['reihe']};HART['reihe2']='EMULVFW'
TEILE.update({('charlie','Macht die nass!'):'Macht die nass! Dann fliegen die besser.',('harry','Yeter lan!'):'Yeter lan! Operation Papierkugel!'})
VE['reihe2'].update({'W':('harry','',1.3,.82),'G':('will','nerdy, whiny, nasal',1.0,1.6,1.42),'H':('eric','nerdy, whiny, nasal',1.06,1.55,1.12)})
W3['reihe2'].update(G=(9,1,1,1),H=(9,1,1,1))
for _k,_h in dict(E=.8,M=.82,U=.76,L=.86,V=.8,F=.75,W=.8).items(): _v=list(VE['reihe2'][_k])+[1.0]*(5-len(VE['reihe2'][_k]));_v[4]=_h;VE['reihe2'][_k]=tuple(_v)
EP2['reihe2']=[('e1','E','Klasse neun A. Das hier ist die letzte Reihe.','Klasse 9a. Das hier ist die letzte Reihe.',.12),_r['e2'],('e3','E','Und ganz vorne:',None,.6),_r['e4'],_r['k1'],_r['a1'],_r['k2'],
_r['t4'],_r['m1'],_r['u1'],('l1','L','Aber nass. Nass fliegt besser, Bruder.',None,.2),_r['f1'],('w1','-',2.1,None,0),_r['k3'],
('u3','L','Macht die nass!',None,.1),('w3','-',3.2,None,0),_r['a2'],_r['t2'],('w4','-',2.3,None,.0),_r['k6'],_r['e5'],_r['m2'],('l2','L','Die habe ich die ganze Nacht geknetet.',None,.2),_r['f2'],_r['w2'],_r['t3'],_r['k7'],_r['t5'],('m3','M','Oha, Digga! Das war die Selfiekamera!',None,.45),
('a4','-',1.5,None,0),('k8','G','Herr Brandt! Da hinten ist ein Handy an!',None,.0),('a5','H','Herr Brandt! Da hinten kaut einer Kaugummi!',None,.0),('k9','G','Herr Brandt! Da hinten atmet einer zu laut!',None,.35),
('t6','T','Nachsitzen! Alle fünf!',None,1.1),('w5','-',3.0,None,.6),
('v4','V','Alter, das war das fünfte Mal diese Woche!',None,.3),('m4','M','Es ist Dienstag, Digga!',None,.9),('u4','U','Yeter lan!',None,.35),('u5','W','Rache!',None,.5),('q1','-',3.2,None,0)]
_weg={'d1','q1'}
SFX2['reihe2']=[x for x in SFX2['reihe'] if x[0] not in _weg and x[2]!='tuer' and not(x[0]=='w1' and x[1]>1.9)]+[('u3',-.05,'whoosh')]+[('w3',.05+i*.5,'spritz') for i in range(5)]+[('w3',2.1,'platsch'),('w3',2.6,'platsch'),('w4',.05,'whoosh'),('w4',.45,'whoosh'),('w4',1.15,'thud'),('w4',1.3,'ding'),('a4',.0,'hit2'),('a4',.9,'ratsch'),('k8',-.05,'whoosh'),('a5',-.05,'whoosh'),('k9',-.05,'whoosh'),('t6',-.05,'hit2')]+[('t6',('e',.1+i*.16),'thud') for i in range(5)]+[('w5',.0,'klingel'),('w5',.4,'klingel'),('w5',.8,'klingel'),('w5',1.3,'step'),('w5',1.6,'step'),('w5',1.9,'step')]+[('v4',-.6+i*.75,'click') for i in range(13)]+[('v4',-.5,'hit'),('m4',('e',.15),'boing'),('u4',-.05,'whoosh'),('u5',-.15,'hit'),('q1',0,'hit2'),('q1',.9,'pop')]
_ids={x[0] for x in EP2['reihe2']};SFX2['reihe2']=[x for x in SFX2['reihe2'] if x[0] in _ids]
def bande(P,n):                                      # eigener frecher Beat: Bass, Klatschen, gezupftes Riff; Stille vor den Treffern, dunkler Schluss
    tt=np.arange(n)/SR;mu=np.zeros(n);b=60/98;t=0;k=0;W=P['w2']['s'];dunkel=P['v4']['s']-.5 if 'v4' in P else P['m3']['e']+.3
    while t<dunkel:
        if not(P['t3']['s']-.1<t<P['m3']['s']) and not(W+.25<t<W+2.2) and not(P['m2']['s']-.1<t<P['m2']['e']+.1):
            q=k%16
            if q in(0,6,10): add(mu,np.sin(2*np.pi*(46*t_(.35)+4*(1-np.exp(-24*t_(.35)))))*np.exp(-9*t_(.35)),t,.5)
            if q in(4,12): add(mu,(noise(.12)*np.exp(-32*t_(.12))),t,.16)
            if q%2==0: add(mu,noise(.03)*np.exp(-150*t_(.03)),t,.055)
            f=(55,55,65.4,49)[(k//16)%4]
            if q in(0,3,6,10,13): add(mu,pluck(f,.5,5),t,.36)
            if P['e4']['s']<t: 
                r=(0,None,3,None,5,None,3,0,None,0,7,None,5,None,3,None)[q]
                if r is not None: add(mu,pluck(220*2**(r/12),.3,11),t,.13)
        t+=b/4;k+=1
    d=sum(a*np.sin(2*np.pi*f*tt+np.sin(2*np.pi*.13*tt+f)) for f,a in((41.2,.5),(61.7,.3),(65.4,.15),(82.4,.15)))
    mu+=d*.2*np.clip((tt-dunkel)*2,0,1);t=dunkel+.3
    while t<n/SR-.4: add(mu,np.sin(2*np.pi*(40*t_(.6)+3*(1-np.exp(-22*t_(.6)))))*np.exp(-6*t_(.6)),t,.36);add(mu,pluck((330,311,247)[int((t-dunkel)/.98)%3],1.6,2.6),t+.3,.09);t+=.98
    return mu*np.clip((n/SR-tt)/.4,0,1)

# ---- Die letzte Reihe Teil 2: nur aus gespeicherten Aufnahmen
KIPP['reihe3']='w1';VE['reihe3']=dict(VE['reihe2']);VE['reihe3']['J']=('will','nerdy, whiny, nasal',1.05,.88,1.2);HART['reihe3']='EMULVFW';W3['reihe3']=dict(W3['reihe2']);W3['reihe3']['J']=(9,1,1,1)
EP2['reihe3']=[('r1','W','Rache!',None,.95),('w0','-',1.9,None,0),('l2','L','Die habe ich die ganze Nacht geknetet.',None,.12),('v1','V','Zieht, Jungs! Zieht!',None,.35),('h1','-',1.7,None,0),
('f2','F','Die ist für jedes Mal Petzen!',None,.15),('e1','E','Klar. Gleich petzen sie wieder.',None,.15),('k1','K','Herr Brandt! Da hinten ist ein Handy an!',None,.06),('a1','A','Herr Brandt! Da hinten kaut einer Kaugummi!',None,.12),
('t1','T','Ruhe da hinten!',None,.15),('v2','V','Juckt uns nicht.',None,.15),('f1','F','Drei, zwei, eins, Feuer!',None,.25),('w1','-',2.7,None,0),('u2','U','Hä? Was?',None,.1),('w2','-',3.1,None,0),
('t3','T','Wer war das?',None,.35),('a2','A','Wir haben nämlich alles gefilmt.',None,.1),('w3','-',2.9,None,0),('t6','T','Nachsitzen! Alle fünf!',None,.7),('v4','V','Alter, das war das fünfte Mal diese Woche!',None,.3),('w4','-',2.0,None,0),
('k5','K','Das waren wir.',None,.55),('k6','J','Ab heute arbeitet ihr für uns.',None,.6),('w6','-',1.7,None,0),('k8','K','Herr Brandt! Da hinten atmet einer zu laut!',None,.25),('w7','-',2.8,None,0),('u4','U','Yeter lan!',None,.4),('q1','-',3.0,None,0)]
SFX2['reihe3']=[('r1',-.1,'hit'),('r1',.5,'ratsch'),('w0',-.02,'klingel'),('w0',.4,'klingel'),('l2',-.05,'thud'),('v1',-.05,'whoosh'),('v1',.5,'knarz'),('v1',1.3,'knarz'),('h1',0,'knarz'),('h1',.6,'knarz'),('h1',1.2,'ding'),('f2',-.05,'whoosh'),('e1',-.05,'whoosh'),('k1',-.05,'whoosh'),('a1',-.05,'whoosh'),('t1',-.05,'hit2'),('v2',-.05,'whoosh'),('f1',-.05,'whoosh'),('w1',.0,'whoosh'),('w1',.42,'wind'),('w1',.75,'boing'),('w1',1.6,'knarz'),('w1',2.2,'knarz'),('w2',.0,'whoosh'),('w2',.2,'wind'),('w2',1.05,'platsch'),('w2',1.05,'boom'),('w2',1.1,'klatsch'),('w2',1.5,'klatsch'),('w2',1.9,'klatsch'),('a2',-.05,'whoosh'),('w3',.0,'click'),('w3',.1,'pop'),('w3',1.4,'ding'),('t6',-.05,'hit2'),('t6',('e',.1),'thud'),('w4',.0,'knarz'),('w4',.6,'boing'),('k5',-.05,'whoosh'),('k6',-.05,'hit'),('w6',.0,'klingel'),('w6',.5,'pop'),('k8',-.05,'whoosh'),('w7',.0,'whoosh'),('w7',.7,'ding'),('w7',1.7,'pop'),('u4',-.05,'hit2'),('q1',0,'hit2'),('q1',.7,'pop')]
def bande2(P,n): p=lambda a,b=None:dict(s=P[a]['s'],e=P[b or a]['e']); return bande(dict(e4=p('l2'),w2=p('w1'),t3=dict(s=P['u2']['s'],e=0),m3=dict(s=P['w2']['s']+1.6,e=0),m2=p('w4'),v4=dict(s=P['u4']['s']+.4,e=0)),n)

# ---- Null Uhr Teil 2 (Zeitschleife): dieselben Adam-Aufnahmen, neue Bedeutung
KIPP['silv2']='j3';VE['silv2']=dict(VE['silv']);W3['silv2']=dict(W3['silv'])
_s={x[0]:x for x in EP2['silv']};_g=lambda i,p:(i,)+tuple(_s[i][1:4])+(p,)
EP2['silv2']=[('w0','-',2.5,None,0),('w1','-',1.5,None,.05),_g('j1',.3),_g('j2',.12),('w2','-',2.3,None,0),_g('j3',.35),_g('r1',.3),_g('r2',.3),('w3','-',3.1,None,0),_g('d1',.45),('w4','-',2.0,None,0),('w5','-',2.9,None,0),_g('l1',.35),_g('j5',.25),('w6','-',3.6,None,0),_g('a1',.35),_g('a2',.45),('w7','-',2.6,None,0),_g('j6',.2),_g('j7',1.6),_g('r3',.3),_g('r4',.3),('q1','-',5.4,None,0)]
SFX2['silv2']=[('w0',.05,'hit'),('w0',.9,'pop'),('w0',1.7,'click'),('w0',2.2,'glitch'),('w1',.0,'riser2'),('w1',.1,'wind'),('w1',.7,'glitch'),('w1',1.4,'hit'),('j1',-.05,'whoosh'),('w2',.3,'whoosh'),('w2',.9,'riser2'),('j3',-.12,'boom'),('j3',.5,'platsch'),('r1',-.35,'click'),('r1',-.12,'err'),('r2',-.08,'click'),('w3',.2,'whoosh'),('w3',1.2,'whoosh'),('w3',1.9,'riser2'),('d1',-.1,'hit'),('d1',('e',.1),'hit2'),('w4',.1,'bremse'),('w4',.9,'aus'),('w4',1.6,'boom'),('w5',.1,'notif'),('w5',.6,'pop'),('w5',.95,'pop'),('w5',1.3,'pop'),('w5',1.9,'err'),('w5',2.0,'hit'),('j5',-.15,'whoosh'),('w6',.2,'notif'),('w6',1.6,'riser2'),('w6',2.5,'hit'),('a1',-.3,'knock'),('a1',-.05,'hit2'),('a2',-.4,'riser2'),('a2',-.02,'boom'),('w7',.2,'glitch'),('w7',1.1,'step'),('w7',1.6,'step'),('w7',2.1,'step'),('j6',-.1,'whoosh'),('j7',.0,'click'),('j7',.35,'hit'),('j7',('e',.7),'boom'),('r3',-.2,'click'),('r4',-.1,'click'),('q1',-.05,'boom'),('q1',.9,'pop'),('q1',1.5,'pop')]
def schleife(P,n):                                   # eigene Musik: Dröhnen, Rücklauf-Sog, Autoradio, Rauschen, Herzschlag, reibende Streicher
    r_=np.random.default_rng(47);mu=np.zeros(n);T=n/SR;tt=np.arange(n)/SR;z0=P['w1']['s'];z1=P['w1']['e'];ab=P['r1']['s']-.7;b=60/126;t=z1;k=0
    while t<ab:
        x=t_(.2);add(mu,np.sin(2*np.pi*(48*x+3.6*(1-np.exp(-30*x))))*np.exp(-14*x),t,.30)
        for j,m in enumerate((57,60,64,69)): y=t_(.16);f=440*2**((m+(0,-4,3,-2)[(k//4)%4]-69)/12);add(mu,lp(((f*y)%1)*2-1,5)*np.exp(-12*y),t+b/2,.05)
        add(mu,noise(.03)*np.exp(-110*t_(.03)),t+b/2,.06);t+=b;k+=1
    y=t_(1.5);sog=np.sin(2*np.pi*np.cumsum(900*np.exp(-1.6*y)+60)/SR)*y/1.5*.5+noise(1.5)*(y/1.5)**2*.6;add(mu,sog,z0,.22)
    ra=np.convolve(r_.normal(size=n),np.ones(3)/3,'same');mu+=ra*.05*np.clip((tt-ab)*20,0,1)*np.clip((P['r1']['s']+.1-tt)*8,0,1)
    a=np.maximum(np.clip((z0+.5-tt)*2,0,1),np.clip((tt-ab)/1.5,0,1));dr=sum(v*np.sin(2*np.pi*f*tt+1.2*np.sin(2*np.pi*.09*tt+i)) for i,(f,v) in enumerate(((36.7,.5),(55,.4),(73.4,.26),(77.8,.16),(110,.12),(155.6,.05))));mu+=dr*.17*a*(.8+.2*np.sin(2*np.pi*.2*tt))
    V_=np.interp(tt,[0,z0,z1,P['r2']['e'],P['d1']['s'],P['w4']['s']+.1,P['w4']['s']+1,T],[0,0,38,38,88,88,0,0]);ph=np.cumsum(38+V_*.55)/SR;mu+=np.tanh(2*np.sin(2*np.pi*ph)+np.sin(4*np.pi*ph))*.05*np.clip(V_/20,0,1)+lp(r_.normal(size=n),30)*.16*V_/86
    t=P['w4']['s']+1.7
    while t<T-.4:
        x=t_(.4)
        for o in(0,.22): add(mu,np.sin(2*np.pi*(42*x+3*(1-np.exp(-22*x))))*np.exp(-9*x),t+o,.34 if o==0 else .22)
        t+=.95 if t<P['a2']['s'] else .7
    for x0,f in((0,466),(P['w2']['s']+.6,494),(P['w5']['s']+1.7,523),(P['w6']['s']+2.2,587),(P['a2']['s'],523),(P['j7']['e'],622),(P['r4']['s'],554)):
        y=t_(3.4);add(mu,sum(np.sin(2*np.pi*f*c*y+.5*np.sin(2*np.pi*5.4*y+c*7)*y/3) for c in(1,1.0595,.994,1.498))*np.sin(np.pi*y/3.4)**1.3,x0,.026)
    lu=np.ones(n)
    for s0,e0 in((ab-.02,P['r1']['s']-.35),(P['w4']['s']+1.0,P['w4']['s']+1.6),(P['j7']['s']-.12,P['j7']['s']+.3)): lu*=1-.85*np.clip(np.minimum((tt-s0)*20,(e0-tt)*20),0,1)
    return mu*lu*np.clip((T-tt)/1.0,0,1)

_src=open('audio2.py').read(); _b=_src[_src.index('def build2'):_src.rindex('for e in sys.argv')].replace("P['p7']['s']","P[KIPP[ep]]['s']").replace("P[id]['s']+o,.36)","(P[id]['s']+o if not isinstance(o,tuple) else P[id]['e']+o[1]),.36)")
_b=_b.replace("    duck=1-","    if ep=='bus': mu=stimmung(P,n)\n    if ep in('reihe','reihe2'): mu=bande(P,n)\n    if ep=='reihe3': mu=bande2(P,n)\n    if ep=='silv2': mu=schleife(P,n)\n    if ep=='bruder2': mu=heimkehr(P,n)\n    if ep=='fenster2': mu=nachts2(P,n)\n    if ep=='take': mu=studio(P,n)\n    if ep=='reise2': mu=fahrt2(P,n)\n    if ep=='bad2': mu=jagd2(P,n)\n    if ep=='laterne2': mu=grusel2(P,n)\n    if ep=='shem2': mu=huepf2(P,n)\n    if ep=='silv': mu=nulluhr(P,n)\n    if ep=='karten2': mu=finale(P,n)\n    if ep=='fenster': mu=nachts(P,n)\n    if ep=='fahr': mu=flott(P,n)\n    if ep=='anne': mu=hibbel(P,n)\n    if ep=='rad': mu=abfahrt(P,n)\n    if ep=='mathe': mu=streicher(P,n)\n    if ep=='papa': mu=abschied(P,n)\n    if ep=='bruder': mu=unheil(P,n)\n    if ep=='boss': mu=hofgang(P,n)\n    if ep=='bad': mu=jagd(P,n)\n    if ep=='reise': mu=fahrt(P,n)\n    if ep=='augen': mu=disco(P,n)\n    if ep=='faehre': mu=nebel(P,n)\n    if ep=='laterne': mu=grusel(P,n)\n    if ep=='show': mu=elektro(P,n)\n    if ep=='bus2': mu=stimmung2(P,n)\n    if ep in ('oma','shem'): mu=huepf(P,n)\n    duck=1-");exec(_b)
for e in _a or ['schule']: FOLGE=e; build2(e)
