import json,subprocess,sys,os,glob,numpy as np,soundfile as sf
from zeilen import *
W=json.load(open('wahl.json')) if os.path.exists('wahl.json') else {};SR=44100;KUT=dict(l1=2.4,l2=2.6,m1=2.72,f1=1.68,m2=1.6,u3=1.95,v2=2.05)   # Restgeräusche hinten abschneiden (Sekunden)
def schnitt(x,sr):
    e=np.convolve(np.abs(x),np.ones(sr//60)/(sr//60),'same');i=np.where(e>.03*np.abs(x).max())[0];return x[max(0,i[0]-sr//40):i[-1]+sr//12]
os.makedirs('fertig',exist_ok=True);t=.12;L=[];env=[]
for id,w,u,tx,pa in Z:
    v=W.get(id,0);f=f'auf/{id}_{v}.wav'
    if os.path.exists(f):
        o=f'fertig/{id}.wav';pi=JU.get(w,1);x,sr=sf.read(f);x=x[:int(KUT.get(id,99)*sr)] if v==0 else x;x=x if id=='r5' else schnitt(x,sr);sf.write('fertig/_.wav',x,sr)
        subprocess.run(['ffmpeg','-v','error','-y','-i','fertig/_.wav','-af',(f'rubberband=pitch={pi}:formant=shifted,' if pi!=1 else '')+'loudnorm=I=-16:TP=-2','-ar',str(SR),'-ac','1',o],check=True);x=sf.read(o)[0]
    else:x=.05*np.ones(int(len(u)/15*SR))
    d=len(x)/SR;ws=u.split();n=[len(q)+2+(5 if q[-1] in '.!?…,' else 0) for q in ws];k=t;wo=[]
    if id=='r5':   # Tadel einzeln finden: gleichmäßig
        n=[1]*5
    for q,m in zip(ws,n):dd=d*m/sum(n);wo.append(dict(w=q,s=round(k,3),e=round(k+dd*.92,3)));k+=dd
    L.append(dict(id=id,who=w,text=u,s=round(t,3),e=round(t+d,3),words=wo));env.append((t,x));t+=d+pa
D=t;N=int(D*30)+1;ev=np.zeros(N)
for s,x in env:
    for f in range(int(s*30),min(N,int((s+len(x)/SR)*30))):a=int((f/30-s)*SR);y=x[max(0,a):a+1500];ev[f]=min(1,np.sqrt(np.mean(y*y))*6.5) if len(y) else 0
json.dump(dict(dur=round(D,3),env=[round(float(q),3) for q in ev],lines=L),open('out/t3.json','w'),ensure_ascii=False);print('Dauer',round(D,1))
z=open('/home/user/graphify/.claude/skills/tiktok-videos/engine/js/reihe_fig.js').read().split('\n');i=next(k for k,l in enumerate(z) if l.startswith('// ---------- Schnitte'))
o=[l for l in z[:i] if not l.startswith(('const piep','const W1='))];o=[l.replace('const st=!p.sitz,hy=(1.355/sk-1.68)','const st=!p.sitz,hy=(1.355/sk-1.68)+(p.hoch||0)/sk').replace('fz=st?.06','fz=p.hoch?.02:st?.06') for l in o];o=[l.replace('G.T={};','G.T={};G.hdd=q.hd;') if l.startswith('const held') else l for l in o]
o=['const MTG=new THREE.Group();' + l.replace('tisch(RO,x,z-.56,.95)','tisch(MTG,x,z-.56,.95)') if 'tisch(RO,x,z-.56,.95)' in l else l for l in o];hh=[l for l in z if l.startswith(('const TX=','const ROT=','const caps=','function untertitel'))];hh=[l.replace('/^(REIHE','/^(TADEL|RUHE|SCHULLEITER|WIND|RACHE|WASSER|MEHL|FÄLLIG|SCHLIMM|REIHE') for l in hh]
open('js/szene.js','w').write('\n'.join(o+hh)+'\n'+open('js/t3_szene.js').read());subprocess.run('js/node_modules/.bin/esbuild js/szene.js --bundle --outfile=js/szene_b.js --log-level=warning',shell=True,check=True)
