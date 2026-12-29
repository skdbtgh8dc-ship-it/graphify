# Vertonung mit den neuen Stimmen (Supertonic). python audio3.py <folge>
import sys,re,st
_a=sys.argv[1:]
src=open('audio2.py').read().replace("for e in sys.argv[1:] or EP2: build2(e)","").replace("src=open('audio.py').read()","src=re.sub(r\"(?m)^(from piper|T=\\{).*$\",'',open('audio.py').read())").replace("P['p7']['s']","P[KIPP[ep]]['s']")
import re; exec(src)
KIPP={'pfand':'p7','schule':'s10b','schule2':'t10'}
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
_src=open('audio2.py').read(); _b=_src[_src.index('def build2'):_src.rindex('for e in sys.argv')].replace("P['p7']['s']","P[KIPP[ep]]['s']").replace("P[id]['s']+o,.36)","(P[id]['s']+o if not isinstance(o,tuple) else P[id]['e']+o[1]),.36)")
exec(_b)
for e in _a or ['schule']: FOLGE=e; build2(e)
