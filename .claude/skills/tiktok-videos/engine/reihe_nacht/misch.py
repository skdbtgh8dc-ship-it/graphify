# Stimmen auf das fertige Schulhof-Video legen (Bild bleibt unverändert)
import subprocess,numpy as np,soundfile as sf,os,json
from zeilen import *
START['l1']=9.4;SR=44100;D=94;N=SR*D;W=json.load(open('wahl.json')) if os.path.exists('wahl.json') else {};KUT=json.load(open('kut.json')) if os.path.exists('kut.json') else {}
sp=np.zeros(N);du=np.ones(N);ids=[z[0] for z in Z];st=[START[i] for i in ids]+[D-1.2]
for n,(id,w,u,t,_) in enumerate(Z):
    x,sr=sf.read(f'auf/{id}_{W.get(id,0)}.wav');x=x[:int(KUT.get(id,99)*sr)];e=np.convolve(np.abs(x),np.ones(sr//60)/(sr//60),'same');k=np.where(e>.03*np.abs(x).max())[0];x=x[max(0,k[0]-sr//40):k[-1]+sr//12]
    p=JU.get(w,1);platz=st[n+1]-st[n]-.08;d=len(x)/sr;te=max(1,d/platz);sf.write('fertig/_.wav',x,sr)
    f=(f'rubberband=pitch={p}:formant=shifted:tempo={te:.3f},' if p!=1 or te>1 else '')+'loudnorm=I=-16:TP=-2'
    subprocess.run(['ffmpeg','-v','error','-y','-i','fertig/_.wav','-af',f,'-ar',str(SR),'-ac','1',f'fertig/{id}.wav'],check=True);y=sf.read(f'fertig/{id}.wav')[0]
    a=int(st[n]*SR);y=y[:N-a];sp[a:a+len(y)]+=y;du[max(0,a-4000):a+len(y)+3000]=.62;print(id,w,round(d,2),'Platz',round(platz,2),'Tempo',round(te,2))
w=int(.1*SR);du=np.convolve(du,np.ones(w)/w,'same');b=sf.read('../nacht/ton2.wav')[0].mean(1)[:N];r=np.zeros(N)
for v,g in((.043,.14),(.081,.09),(.13,.05)):q=int(v*SR);r[q:]+=sp[:-q]*g     # leichter Hall vom Schulhof
x=(sp+r)*1.25+b*du*.75;x=np.tanh(x*1.05)*.88;sf.write('mix.wav',np.stack([x,x],1),SR)
for v in('mit','ohne'):subprocess.run(['ffmpeg','-v','error','-y','-i',f'../nacht/Schulhof-Feuerschlacht-{v}-Untertitel.mp4','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','256k','-t','94','-movflags','+faststart',f'Schulhof-mit-Stimmen-{v}-Untertitel.mp4'],check=True)
