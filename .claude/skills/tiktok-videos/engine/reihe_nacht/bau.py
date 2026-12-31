import re,json,subprocess
z=open('/home/user/graphify/.claude/skills/tiktok-videos/engine/js/reihe_fig.js').read().split('\n')
i=next(k for k,l in enumerate(z) if l.startswith('// ---------- Klassenzimmer'))
o=[]
for l in z[:i]:
    if l.startswith(('const piep','const W1=','const wt=','// Feste Figuren: gleiche','const held',' q.g.traverse',' G.pose=(p={})=>{G.position.set(...p.pos);G.rotation.set(0,p.ry||0,0);const st','  q.pose({hip','const U=held','const RE5','Le.T.sw',"{const ket=")): 
        if l.startswith('Le.T.sw'):o.append(l.split(';',2)[2])
        if l.startswith('{const ket'):o.append('{')
        continue
    if 'RK=fig(' in l:l=l.split(',RK=fig(')[0]+';'
    if 'for(const f of[RK])' in l:l=l.split('for(const f of[RK])')[0]+'}'
    o.append(l)
h=[l for l in z if l.startswith(('const TX=','const ROT=','const caps=','function untertitel'))]
h=[re.sub(r'\^\(REIHE','^(FEUERDRACHE|DUELL|HINTERN|RAUCHT|HEISS|VERRÄTER|JEDEN|LAUFT|STEHEN|BLEIBEN|LUFT|SCHULHOF|BRANDT|WUNDERKERZEN|NEUES|REIHE',l) for l in h]
open('js/nacht.js','w').write('\n'.join(o+h)+'\n'+open('js/nacht_szene.js').read())
L=[('e1','E','Silvester. Nachts auf dem Schulhof.',.4,3.1),('u1','U','Guckt mal, lan! Mein Feuerdrache!',4.5,6.2),('m1','M','Digga, der ist doch Spielzeug!',6.5,8.6),('l1','L','Oha! AMK!',10.4,11.6),('v1','V','Bruder, ich will auch einen!',11.8,13.3),('f1','F','Duell. Jetzt!',13.6,15.1),('v2','V','Zu langsam, lan!',16.0,17.7),('m2','M','Bleib stehen, Digga!',18.6,20.4),('l2','L','Wartet, lan! Ich krieg keine Luft!',24.0,26.7),('f2','F','Leonid… dein Hintern raucht.',28.7,30.8),('l3','L','HEISS! HEISS! HEISS!',31.1,33.0),('l4','L','Ahhh… Bruder, tut das gut.',36.7,38.8),('k1','K','Feuer auf dem Schulhof! Das petze ich!',39.3,41.9),('a1','A','Herr Brandt! Herr Brandt!',42.1,44.3),('m3','M','Nicht der schon wieder, lan.',45.1,46.9),('t1','T','Guten Abend, letzte Reihe.',48.3,50.3),('u2','U','Das sind nur Wunderkerzen, Bruder!',50.7,52.9),('m4','M','Lauft, lan! LAUFT!',53.4,55.1),('t2','T','STEHEN BLEIBEN!',57.6,59.3),('m5','M','Digga… frohes Neues.',60.1,62.0),('e2','E','Und wer ist jetzt schuld?',62.6,64.9),('n1','M','Jetzt bin ich dran, Digga!',70.2,72.2),('n2','V','Zu heiß, lan! Weg hier!',72.9,74.7),('n3','F','Ihr entkommt uns nicht!',75.9,78.1),('n4','U','Zwei gegen zwei, lan!',78.8,80.4),('n5','L','Ey! Passt doch auf, AMK!',82.9,85.3),('n6','U','Sorry, Bruder…',86.3,87.5),('n7','V','VERRÄTER, lan!',88.2,89.7),('n8','F','Du bist auch dran.',90.05,90.9),('n9','M','Du auch? AMK!',91.1,92.4),('n10','L','Jeder gegen jeden, lan!',93.0,95.0)]
T=[]
for id,w,tx,s,e in L:
    W=tx.split();n=[len(x)+2 for x in W];k=s;ws=[]
    for x,m in zip(W,n):d=(e-s)*m/sum(n);ws.append(dict(w=x,s=round(k,3),e=round(k+d*.92,3)));k+=d
    T.append(dict(id=id,who=w,text=tx,s=s,e=e,words=ws))
json.dump(dict(dur=66,env=[],lines=T),open('out/nacht.json','w'),ensure_ascii=False)
subprocess.run('js/node_modules/.bin/esbuild js/nacht.js --bundle --outfile=js/nacht_b.js --log-level=warning',shell=True,check=True)
