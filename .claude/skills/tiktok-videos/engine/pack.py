import json,os,shutil,subprocess
T={'silv2':('Null Uhr Teil 2','js/silv2_b.js'),'reihe3':('Die letzte Reihe Teil 2','js/reihe3_b.js'),'reihe2':('Die letzte Reihe','js/reihe2_b.js'),'reihe':('Die letzte Reihe','js/reihe_b.js'),'pogo':('Pogo-Stick','js/pogo_b.js'),'bruder2':('Der falsche Bruder Teil 2','js/bruder2_b.js'),'fenster2':('Der Zettel 2','js/fenster2_b.js'),'take':('Klappe 42','js/take_b.js'),'reise2':('Klassenfahrt Teil 2','js/reise2_b.js'),'bad2':('Sechs Regeln Teil 2','js/bad2_b.js'),'laterne2':('Der Laternenmann Teil 2','js/laterne2_b.js'),'shem2':('Shem Shem Teil 2','js/shem2_b.js'),'silv':('Null Uhr','js/silv_b.js'),'boss':('Der Euro','js/boss_b.js'),'bruder':('Der falsche Bruder Teil 1','js/bruder_b.js'),'papa':('Der gemietete Papa','js/papa_b.js'),'mathe':('Mathe mit deinem Bro','js/mathe_b.js'),'rad':('Fahrrad ohne Bremse','js/rad_b.js'),'anne':('Anne kommt in 5 Minuten','js/anne_b.js'),'fahr':('Die Fahrprüfung','js/fahr_b.js'),'fenster':('Der Zettel Teil 1','js/fenster_b.js'),'karten2':('Die Diamantkarte Teil 2','js/karten2_b.js'),'reise':('Klassenfahrt Teil 1','js/reise_b.js'),'augen':('Rote Augen','js/augen_b.js'),'faehre':('Die letzte Fähre','js/faehre_b.js'),'bad':('Die sechs Regeln Teil 1','js/bad_b.js'),'laterne':('Der Laternenmann Teil 1','js/laterne_b.js'),'show':('Horst Quizshow','js/show_b.js'),'bus2':('Nachtbus Linie 7 Teil 2','js/bus2_b.js'),'shem':('Shem Shem','js/shem_b.js'),'oma':('Die Hochzeitstorte','js/oma_b.js'),'bus':('Nachtbus Linie 7','js/bus_b.js'),'karten':('Die Diamantkarte Teil 1','js/karten_b.js'),'schule3':('Mein Lehrer nennt mich Ali Teil 3','js/schule3_b.js'),'schule2':('Mein Lehrer nennt mich Ali Teil 2','js/schule2_b.js'),'schule':('Mein Lehrer nennt mich Ali','js/schule_b.js'),'klasse':('Ist doch alles das Gleiche','js/bundle.js'),'einkauf':('17 Tüten auf einmal','js/bundle.js'),'grill':('Der Grillmeister','js/bundle.js'),'aufhocker':('Der Aufhocker','js/grusel.js'),'pfand':('Der Pfandautomat Teil 1','js/pov_b.js')}
import sys
for e,(t,js) in [(k,v) for k,v in T.items() if k in (sys.argv[1:] or T)]:
    d=f'projekte/{e}'; os.makedirs(d+'/assets',exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{e}.wav','-af','aresample=176400,alimiter=limit=0.8:attack=2:release=60:level=false,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=176400,alimiter=limit=0.84:attack=2:release=60:level=false','-ar','48000','-b:a','192k',f'{d}/assets/ton.m4a'],check=True)
    shutil.copy(js,d+'/assets/szene.js'); tl=json.load(open(f'out/{e}.json')); D=tl['frames']/30
    open(d+'/assets/timeline.js','w').write('window.TL='+json.dumps(tl,ensure_ascii=False)+';')
    for a,b in (('/usr/share/fonts/opentype/inter/Inter-Black.otf','Inter-Black.otf'),('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf','Inter-ExtraBold.otf'),('/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf','JetBrainsMono-ExtraBold.ttf')): shutil.copy(a,f'{d}/assets/{b}')
    open(d+'/hyperframes.json','w').write(json.dumps({"$schema":"https://hyperframes.heygen.com/schema/hyperframes.json","paths":{"assets":"assets"}},indent=1))
    open(d+'/index.html','w').write(f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>{t}</title><meta name="viewport" content="width=1080, height=1920">
<style>
@font-face{{font-family:Inter;font-weight:900;src:url(assets/Inter-Black.otf)}}
@font-face{{font-family:Inter;font-weight:600 800;src:url(assets/Inter-ExtraBold.otf)}}
@font-face{{font-family:"JetBrains Mono";font-weight:700 800;src:url(assets/JetBrainsMono-ExtraBold.ttf)}}
html,body{{margin:0;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}#root canvas{{position:absolute;inset:0;width:1080px;height:1920px}}
</style></head><body>
<div id="root" data-composition-id="{e}" data-start="0" data-duration="{D:.3f}" data-width="1080" data-height="1920">
<audio id="ton" src="assets/ton.m4a" data-start="0" data-duration="{D:.3f}" data-track-index="1" data-volume="1"></audio>
</div>
<script src="assets/timeline.js"></script>
<script>
window.__hf=window.__hf||{{}};window.__hf.buildReady=window.__hf.buildReady||{{}};
window.__hf.buildReady.szene=Promise.all(['900 40px Inter','800 40px Inter','800 40px "JetBrains Mono"'].map(f=>document.fonts.load(f,'ÄÖÜß€'))).then(()=>new Promise((ok,no)=>{{
  const s=document.createElement('script');s.src='assets/szene.js';s.onerror=no;
  s.onload=()=>{{const c=document.querySelector('body>canvas');document.getElementById('root').prepend(c);window.zeichne(window.__t||0);ok()}};document.body.append(s)}}));
window.zeichne=t=>{{window.__t=t;if(window.render)window.render(Math.min(window.TL.frames-1,Math.max(0,Math.round(t*30))))}};
window.__timelines=window.__timelines||{{}};
(()=>{{let t=0;const D={D:.3f},tl={{duration:()=>D,totalDuration:()=>D,time:v=>v===undefined?t:(t=v,window.zeichne(v),tl),totalTime:v=>tl.time(v),seek:v=>tl.time(v),pause:v=>(v!==undefined&&tl.time(v),tl),play:()=>tl,paused:()=>true,progress:v=>v===undefined?t/D:tl.time(v*D),timeScale:()=>tl,kill:()=>tl,getChildren:()=>[]}};window.__timelines['{e}']=tl}})();
window.addEventListener('hf-seek',e=>{{const t=e.detail.time;window.render?window.zeichne(t):(window.__t=t,e.detail.waitUntil&&e.detail.waitUntil(window.__hf.buildReady.szene.then(()=>window.zeichne(t))))}});
</script></body></html>''')
