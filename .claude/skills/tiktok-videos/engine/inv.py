import sys,re,os,hashlib,json,subprocess
s=open('audio3.py').read();s=s[:s.index("_src=open('audio2.py')")];sys.argv=['x'];exec(s)
known=set()
def k(v,regie,txt): 
    b=json.dumps(dict(text=(f'[{regie}] ' if regie else '')+txt,model_id='eleven_v4',language_code='de'),ensure_ascii=False);return 'el_'+hashlib.md5((ELV[v]+b).encode()).hexdigest()+'.mp3'
h={}
for e in VE:
    for l in EP2[e]:
        w,t=l[1],l[2]
        if w in VE[e]:
            v,r=VE[e][w][:2]
            for vv,rr in {(v,r)}|{(x[0],x[1]) for q in VE.values() for x in q.values()}:
                for tt in (t,TEILE.get((vv,t),t)):
                    f=k(vv,rr,tt)
                    if os.path.exists('proben/cache/'+f): h[f]=(vv,rr,tt)
for f,x in sorted(h.items(),key=lambda a:a[1]): print(x)
a=[f for f in os.listdir('proben/cache') if f.startswith('el_') and f.endswith('.mp3') and f not in h];print('unbekannt',len(a));open('unbek.txt','w').write('\n'.join(a))
tot={e:sum(len(l[2]) for l in EP2[e] if isinstance(l[2],str)) for e in EP2 if e not in VE};print(tot,sum(tot.values()))
