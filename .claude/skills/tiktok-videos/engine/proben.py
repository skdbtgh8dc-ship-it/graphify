import st,sys,numpy as np,soundfile as sf,subprocess
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
SR=44100
E='Ronny trägt den ganzen Einkauf auf einmal hoch. Und am Ende sind die Tüten sein kleinstes Problem!'
W='Junge, lauf doch einfach zweimal! Der Aufzug geht übrigens seit gestern wieder.'
K='Ich heiße nicht Ali! Ich heiße Mehmet! Mann, wie oft denn noch?'
# Nr: (Gruppe, Name, sid, Tonhöhe, Tempo, Text, Extra)
P={1:('maenner','Mann 1',5,1,1.05,E),2:('maenner','Mann 2',6,1,1.05,E),3:('maenner','Mann 3',7,1,1.0,E),4:('maenner','Mann 4',8,1,1.05,E),5:('maenner','Mann 5',9,1,1.05,E),
6:('frauen','Frau 1',0,1,1.05,W),7:('frauen','Frau 2',1,1,1.0,W),8:('frauen','Frau 3',2,1,1.05,W),9:('frauen','Frau 4',3,1,1.0,W),10:('frauen','Frau 5',4,1,1.05,W),
11:('kinder','Junge, ca. 10',7,1.62,1.0,K),12:('kinder','Junge, frech',5,1.75,1.08,K),13:('kinder','Mädchen, ca. 10',3,1.24,1.0,K),14:('kinder','Mädchen, jünger',1,1.36,1.0,K),15:('kinder','Kleinkind',0,1.55,.92,'Mama? Mama! Ich will ein Eis! Bitte, bitte, bitte!'),16:('kinder','Baby',3,1.78,.8,'Mama! Gaga. Dada. Mama, nein! Hihihi!'),
17:('spezial','Opa',9,.93,.84,'Früher sind wir hundertmal gelaufen. Barfuß. Im Schnee!'),18:('spezial','Oma',4,.93,.86,'Nimm die Glocke mit, mein Schatz, wenn es dunkel wird.'),19:('spezial','Monster',6,.68,.92,'Hörst du die Schritte noch? Nein? Dann bin ich schon da.'),20:('spezial','Grusel-Erzähler',9,.96,.88,'Wenn du nachts Schritte hinter dir hörst, bist du in Sicherheit.')}
def ton(t,n,sid,p,sp,txt):
    x,sr=st.sprich(t,txt,sid,sp/p,14); x=x.astype(float); x=np.interp(np.arange(0,len(x)-1,p*sr/SR),np.arange(len(x)),x)
    i=np.where(np.abs(x)>.01)[0]; x=x[max(0,i[0]-800):i[-1]+4000]
    if n in(17,18): tt=np.arange(len(x))/SR; x=x*(1+.10*np.sin(2*np.pi*6.2*tt))
    if n==19: d=int(.028*SR); y=x.copy(); y[d:]+=.55*x[:-d]; x=y
    x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.13; return np.tanh(x)
def karte(n,name,g):
    c={'maenner':('#143a63','#4d9be6'),'frauen':('#5a1a4a','#f07fc0'),'kinder':('#6b4a08','#ffd23d'),'spezial':('#24183d','#a884f2')}[g]; im=Image.new('RGB',(1080,1920),c[0]); d=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',s)
    d.text((540,430),'STIMME',font=F(90),fill='white',anchor='mm'); d.text((540,760),str(n),font=F(500),fill=c[1],anchor='mm'); d.text((540,1130),name,font=F(100),fill='white',anchor='mm'); d.text((540,1620),'Schreib mir einfach die Nummer',font=F(46),fill='white',anchor='mm'); im.save(f'proben/{n}.png')
if __name__=='__main__':
    nur=[int(a) for a in sys.argv[1:]] or list(P); t=st.lade()
    for n in nur:
        g,name,sid,p,sp,txt=P[n]; x=ton(t,n,sid,p,sp,txt); sf.write(f'proben/{n}.wav',np.concatenate([np.zeros(9000),x,np.zeros(16000)]),SR); karte(n,name,g)
