import subprocess as p,os
from concurrent.futures import ThreadPoolExecutor as X
R=[(0,90),(155,201),(566,629),(677,738),(1045,1071),(1252,1354),(1525,1599),(1760,1902),(1976,2035),(2131,2313)]
J=[]
for a,b in R:
    n=max(1,round((b-a)/60))
    J+=[(a+(b-a)*i//n,a+(b-a)*(i+1)//n) for i in range(n)]
env=dict(os.environ,RW='1080',JS='js/reihe9_b.js')
def f(j):
    a,b=j;return p.run(['node','render2.js','reihe9a',str(a),str(b),f's9/{a}.mp4'],env=env,capture_output=True,text=True).stdout.count('ERR')
with X(4) as x:print('Fehler',sum(x.map(f,J)))
G=[2313*i//4 for i in range(5)];T=[];k=0;L=[]   # Teile: neu gerendert oder aus der vorigen Fassung
def alt(a,b):
    for i in range(4):
        u,v=max(a,G[i]),min(b,G[i+1])
        if u<v:L.append((f'seg/{i}.mp4',u-G[i],v-G[i]))
for a,b in J:
    alt(k,a);L.append((f's9/{a}.mp4',0,b-a));k=b
alt(k,2313)
c=['ffmpeg','-v','error','-y'];[c.extend(['-i',q]) for q,_,_ in L]
g=''.join(f'[{i}:v]trim=start_frame={u}:end_frame={v},setpts=PTS-STARTPTS[v{i}];' for i,(q,u,v) in enumerate(L))+''.join(f'[v{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1:a=0[v]'
c+=['-i','../../tt/neu.wav','-filter_complex',g,'-map','[v]','-map',f'{len(L)}:a','-c:v','libx264','-preset','medium','-crf','19','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-profile:v','high','-c:a','aac','-b:a','256k','-movflags','+faststart','Die-letzte-Reihe-9a-AMK.mp4'];p.run(c,check=True);print('FERTIG')
