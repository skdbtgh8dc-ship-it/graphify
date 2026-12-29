import sys,re,json,subprocess,os
d,u=sys.argv[1:3];os.makedirs(d,exist_ok=True)
C=['curl','-sL','--max-time','60','-A','Mozilla/5.0','-b',d+'/c.txt','-c',d+'/c.txt','-e','https://www.tiktok.com/']
subprocess.run(C+['-o',d+'/p.html',u])
h=open(d+'/p.html').read();m=re.search(r'__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>',h,re.S)
if not m: sys.exit('keine Daten '+str(len(h)))
it=json.loads(m[1])['__DEFAULT_SCOPE__']['webapp.video-detail'];it=it.get('itemInfo',{}).get('itemStruct') or sys.exit(str(it)[:300])
v=it['video'];print(d,it['author']['uniqueId'],'|',it['desc'],'|',it['stats'],'|',v['duration'],'s | Musik:',it['music'].get('title'),'-',it['music'].get('authorName'),it['music'].get('original'))
subprocess.run(C+['-o',d+'/ref.mp4',v['playAddr']])
for s in v.get('subtitleInfos',[]):
    print('  UT',s['LanguageCodeName'],s.get('Source'))
    if s['LanguageCodeName'].startswith('deu') or s.get('Source')=='ASR': subprocess.run(C+['-o',d+'/ref.vtt',s['Url']])
