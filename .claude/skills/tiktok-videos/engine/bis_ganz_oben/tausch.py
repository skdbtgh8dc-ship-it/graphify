# „Ich kann nicht.“ langsamer, ohne dass sich sonst etwas verschiebt
import json,subprocess,numpy as np,soundfile as sf
x,sr=sf.read('auf/j1_2.wav');x=x[int(.06*sr):int(1.04*sr)];sf.write('fertig/_.wav',x,sr);subprocess.run('ffmpeg -v error -y -i fertig/_.wav -af loudnorm=I=-18:TP=-2 -ar 44100 -ac 1 fertig/j1.wav',shell=True,check=True);x=sf.read('fertig/j1.wav')[0]
J=json.load(open('out/t4.json'));l=next(q for q in J['lines'] if q['id']=='j1');s=l['s']=7.41;d=len(x)/44100;l['e']=round(s+d,3);k=s
for w,m in zip(l['words'],(.24,.36,.4)):w['s']=round(k,3);k+=d*m;w['e']=round(k,3)
for f in range(int(s*30),int((s+d)*30)+1):y=x[max(0,int((f/30-s)*44100)):][:1500];J['env'][f]=round(float(min(1,np.sqrt(np.mean(y*y))*6.5)),3) if len(y) else 0
json.dump(J,open('out/t4.json','w'),ensure_ascii=False);print(s,l['e'])
