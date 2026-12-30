# Vertonung „Die letzte Reihe“ (Supertonic, Akzent über lang, kräftige Stimmen). python audio4.py reihe1
import sys
_arg=sys.argv[1:]; sys.argv=['audio3.py']
_s=open('audio3.py').read(); exec(_s[:_s.rindex('for e in _a or')])
import sherpa_onnx,st
KIPP['reihe1']='c3'
# Rolle: (sid, Tonhöhe, Tempo, Lautstärke, Sprache/Akzent, Druck)
W4={'M':(8,.93,1.16,1.08,'tr',2.2),'U':(6,.93,1.18,1.05,'tr',2.4),'L':(9,.84,1.14,1.1,'sq',2.4),'V':(5,.86,1.12,1.08,'hr',2.4),'F':(7,1.06,1.18,1.05,'de',1.8),'N':(5,1.6,1.05,1,'de',.8),'K':(7,1.5,1.0,1,'de',.8),'T':(9,1.0,1.08,1.08,'de',1.4)}
W4['E']=W4['M']; _tt=None
def roh(txt,sid,sp,lang):
    global _tt; f='proben/cache/'+hashlib.md5(f'4{txt}|{sid}|{sp:.4f}|{lang}'.encode()).hexdigest()+'.npz'
    if not os.path.exists(f):
        _tt=_tt or st.lade(); g=sherpa_onnx.GenerationConfig(); g.sid=sid; g.speed=sp; g.num_steps=16; g.extra['lang']=lang; a=_tt.generate(txt,g); np.savez(f,x=np.array(a.samples),sr=a.sample_rate)
    d=np.load(f); return d['x'].astype(float),int(d['sr'])
# Erzähler: tief, ruhig, ohne Akzent (Vorbild ElevenLabs „Adam“). SLOT = feste Länge je Satz, damit das Bild passt.
# Liegt stimmen/erzaehler_<n>.wav (n=1,2,3; mono) vor, wird diese Aufnahme benutzt.
SLOT={'Die letzte Reihe, lan. Die Kanacks!':(1,1.52726),'Klasse neun A, Bruder. Alle achtzehn. Viermal sitzengeblieben, Digga!':(2,3.70624),'Und ganz vorne, Bruder: die zwei Petzen!':(3,2.04982)}
def erz(txt):
    n,z=SLOT[txt]; f=f'stimmen/erzaehler_{n}.wav'; N=int(round(z*SR))
    if os.path.exists(f): x,sr=sf.read(f); x=x if x.ndim==1 else x.mean(1); x=_schnitt(np.interp(np.arange(0,len(x)-1,sr/SR),np.arange(len(x)),x))
    else:
        sp=1.15
        for _ in range(9):
            x=_roh2(txt,sp)
            if .9*N<len(x)<=N: break
            sp=round(sp*min(1.25,max(.85,len(x)/(.96*N))),3)
    x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16; x=x+.45*lp(x,60); lv=np.sqrt(np.convolve(x*x,np.ones(2500)/2500,'same'))+.02; x=x*(.14/lv)**.3
    x=np.tanh(x*1.3); x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.18; print('Erzähler',n,round(len(x)/SR,2),'->',z)
    return np.interp(np.linspace(0,len(x)-1,N),np.arange(len(x)),x) if len(x)>N else np.pad(x,(0,N-len(x)))
def _schnitt(x): e=np.convolve(np.abs(x),np.ones(400)/400,'same'); i=np.where(e>.012)[0]; return x[max(0,i[0]-300):i[-1]+900]
def _roh2(txt,sp,p=.83): x,sr=roh(txt,7,sp/p,'de'); r=sr*p/SR; return _schnitt(np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x))
def say(who,txt):
    if who=='E': return erz(txt)
    sid,p,sp,g,lang,dr=W4[who]; x,sr=roh(txt,sid,sp/p,lang); r=sr*p/SR
    x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x); e=np.convolve(np.abs(x),np.ones(400)/400,'same'); i=np.where(e>.012)[0]; x=x[max(0,i[0]-300):i[-1]+900]
    x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16
    if dr>1.5: x=x+.55*lp(x,55)                                     # mehr Brust
    lv=np.sqrt(np.convolve(x*x,np.ones(1500)/1500,'same'))+.02; x=x*(.14/lv)**.45   # Kompressor
    x=np.tanh(x*dr)/np.tanh(dr*.5); return x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.17*g
_S3=S
def S(n):
    if n=='wurf': t=t_(.35); return lp(noise(.35),6)*np.sin(np.pi*t/.35)**2*.9
    if n=='klatsch': t=t_(.3); return (noise(.3)*np.exp(-38*t)*.8+np.sin(2*np.pi*(180-260*t)*t)*np.exp(-22*t))*.9
    if n=='wasser': t=t_(1.3); w=noise(1.3)-lp(noise(1.3),4); return (w*.35+lp(noise(1.3),12)*.8*(1+.6*np.sin(2*np.pi*13*t)))*np.minimum(1,np.minimum(t*14,(1.3-t)*7))*.55
    if n=='puff': t=t_(.9); return (noise(.9)-lp(noise(.9),3))*np.sin(np.pi*t/.9)**2*.22
    if n=='blub': t=t_(.12); f=500+3500*t; return np.sin(2*np.pi*f*t)*np.sin(np.pi*t/.12)*.6
    if n=='platsch': t=t_(1.6); return (np.sin(2*np.pi*(52-14*t)*t)*np.exp(-3.4*t)*1.2+noise(1.6)*np.exp(-7*t)*.6+lp(noise(1.6),14)*np.exp(-3*t)*1.3)
    if n=='quak': t=t_(.22); f=420-500*t; return np.sign(np.sin(2*np.pi*f*t))*np.exp(-9*t)*.3
    return _S3(n)
EP2['reihe1']=[
('n1','E','Die letzte Reihe, lan. Die Kanacks!',None,.12),
('n2','E','Klasse neun A, Bruder. Alle achtzehn. Viermal sitzengeblieben, Digga!','Klasse 9a, Bruder. Alle 18. Viermal sitzengeblieben, Digga!',.12),
('n3','E','Und ganz vorne, Bruder: die zwei Petzen!',None,.2),
('p1','N','Herr Krause! Da hinten lacht einer!',None,.12),
('p2','K','Herr Krause! Da hinten isst einer!',None,.12),
('p3','N','Herr Krause! Die rauchen schon wieder!',None,.45),
('p4','M','Das ist kein Rauch, lan! Das ist Nebel, Bruder!',None,.5),
('p5','T','Ruhe jetzt! Sonst gibt es einen Tadel!',None,.25),
('p6','U','Immer die zwei, lan! Jeden Tag, Bruder!',None,.2),
('p7','V','Es reicht, Bruder. Papierkugeln raus, Digga!',None,.2),
('p8','L','Aber nass, Bruder. Nass klatscht besser, lan!',None,.2),
('p9','F','Drei, zwei, eins. Feuer, Digga!',None,.05),
('x1','-',2.8,None,0),
('p10','N','Iih! Die Kugeln sind nass!',None,.2),
('p11','M','Jetzt Wasser, lan! Alle zusammen, Bruder!',None,.05),
('x2','-',4.6,None,0),
('p12','K','Herr Krause! Hier regnet es!',None,.2),
('p13','T','Unsinn! Hier drin regnet es nicht.',None,.35),
('p14','U','Bring den Schlauch, Bruder! Volle Kanne, lan!',None,.05),
('x3','-',4.4,None,0),
('p15','N','Hilfe! Ich kann doch gar nicht schwimmen!',None,.35),
('p16','L','Und jetzt der große Ball, Bruder! Drei Tage geknetet, lan!',None,.2),
('p17','F','Oha, Digga! Der ist ja riesig, Digga!',None,.2),
('p18','V','Der ist fürs Petzen, Bruder!',None,.05),
('x4','-',4.0,None,0),
('p19','K','Herr Krause. Das war die letzte Reihe.',None,.4),
('p20','T','Jetzt reicht es! Tadel! Alle fünf!',None,.35),
('p21','T','Und heute wird nachgesessen!',None,.35),
('z0','-',2.0,None,0),
('c1','U','Zwei Stunden, lan. Wegen bisschen Wasser, Bruder!',None,.25),
('c2','F','Das ist mein zehnter Tadel, Digga. Diese Woche!',None,.4),
('c3','V','Die zwei sind fällig, Bruder.',None,.35),
('c4','M','Alle zu mir, lan!',None,.7),
('c5','M','Wir schmieden jetzt einen Plan, Bruder.',None,.35),
('c6','L','Was für einen Plan, lan?',None,.35),
('c7','M','Das seht ihr im nächsten Teil, Digga!',None,.5),
('q1','-',4.5,None,0)]
SFX2['reihe1']=[('n1',0,'hit'),('n2',-.05,'whoosh'),('n2',.75,'pop'),('n3',-.05,'whoosh'),('p1',0,'ding'),('p2',0,'ding'),('p3',0,'ding'),('p3',('e',.05),'err')]+[('n1',1.2,'puff'),('n1',2.0,'puff'),('p4',('e',.0),'puff'),('c1',-.2,'puff'),('c5',('e',.0),'puff')]+[('p5',0,'thud'),('p6',-.05,'whoosh'),('p7',-.05,'whoosh'),('p8',-.05,'whoosh'),('p8',.75,'klatsch'),('p9',.1,'pop'),('p9',.55,'pop'),('p9',.95,'pop')]+[('x1',.05+i*.17,'wurf') for i in range(11)]+[('x1',.6+i*.18,'klatsch') for i in range(11)]+[('p11',-.05,'whoosh')]+[('x2',i*.85,'wasser') for i in range(5)]+[('p12',0,'ding'),('p13',0,'pop'),('p13',.9,'klatsch'),('p14',-.05,'whoosh')]+[('x3',i*.62,'wasser') for i in range(6)]+[('x3',.1,'riser'),('p15',.3,'quak'),('p15',1.1,'quak'),('p16',-.05,'whoosh'),('p16',.9,'thud'),('p17',-.05,'whoosh'),('p18',-.05,'whoosh'),('x4',.1,'wurf'),('x4',.2,'riser'),('x4',2.05,'platsch'),('x4',2.05,'hit'),('p19',0,'pop'),('p20',0,'hit'),('p20',('e',-.9),'klatsch'),('p20',('e',0),'err'),('p21',('e',.05),'err'),('z0',.0,'bell'),('c1',-.05,'whoosh'),('c2',-.05,'whoosh'),('c3',('e',.05),'heart'),('c4',('e',.05),'stuhl'),('c4',('e',.3),'stuhl'),('c5',('e',.05),'hit'),('c6',('e',.05),'heart'),('c7',0,'whoosh'),('c7',('e',.05),'hit'),('q1',.05,'pop'),('q1',.6,'pop')]
exec(_b)
if __name__=='__main__':
    for e in _arg or ['reihe1']: build2(e)
