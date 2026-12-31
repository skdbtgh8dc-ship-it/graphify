import json,subprocess,os,numpy as np,soundfile as sf
from zeilen import *
W=json.load(open('wahl.json')) if os.path.exists('wahl.json') else {};KUT=json.load(open('kut.json')) if os.path.exists('kut.json') else {};SR=44100
def schnitt(x,sr):e=np.convolve(np.abs(x),np.ones(sr//60)/(sr//60),'same');i=np.where(e>.03*np.abs(x).max())[0];return x[max(0,i[0]-sr//40):i[-1]+sr//9]
t=.25;L=[];env=[]
for id,w,u,tx,pa,ge in Z:
    k_=f'{id}_{W.get(id,0)}';f=f'auf/{k_}.wav'
    if os.path.exists(f):
        x,sr=sf.read(f);x=x[:int(KUT.get(k_,99)*sr)];sf.write('fertig/_.wav',schnitt(x,sr),sr);p=ST[w][1]
        subprocess.run(['ffmpeg','-v','error','-y','-i','fertig/_.wav','-af',(f'rubberband=pitch={p}:formant=shifted,' if p!=1 else '')+'loudnorm=I=-17:TP=-2','-ar',str(SR),'-ac','1',f'fertig/{id}.wav'],check=True);x=sf.read(f'fertig/{id}.wav')[0]
    else:x=.05*np.ones(int((len(u)/14+.3)*SR))
    d=len(x)/SR;ws=u.split();n=[len(q)+2+(6 if q[-1] in '.!?…,' else 0) for q in ws];k=t;wo=[]
    for q,m in zip(ws,n):dd=d*m/sum(n);wo.append(dict(w=q,s=round(k,3),e=round(k+dd,3)));k+=dd
    L.append(dict(id=id,who=w,text=u,s=round(t,3),e=round(t+d,3),words=wo));env.append((t,x));t+=d+pa
D=t;N=int(D*30)+1;ev=np.zeros(N)
for s,x in env:
    for f in range(int(s*30),min(N,int((s+len(x)/SR)*30))):a=int((f/30-s)*SR);y=x[max(0,a):a+1500];ev[f]=min(1,np.sqrt(np.mean(y*y))*6.5) if len(y) else 0
json.dump(dict(dur=round(D,3),env=[round(float(q),3) for q in ev],lines=L),open('out/t6.json','w'),ensure_ascii=False);print('Dauer',round(D,1))
import base64
B={k:'data:image/png;base64,'+base64.b64encode(open(f'ges/{n}.png','rb').read()).decode() for k,n in json.load(open('gwahl.json')).items()}
open('js/ges.js','w').write('window.GES='+json.dumps(B)+';window.GEO='+open('geo.json').read()+';')
subprocess.run('js/node_modules/.bin/esbuild js/t6_szene.js --bundle --outfile=js/_b.js --log-level=warning && cat js/ges.js js/_b.js > js/szene_b.js',shell=True,check=True)
