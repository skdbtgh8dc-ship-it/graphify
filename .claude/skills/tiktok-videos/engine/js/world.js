import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export {THREE};
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const h=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const mc={};
export function mat(c,r=.65,m=0){const k=c+'_'+r+'_'+m;return mc[k]??=new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m})}
export function mesh(g,m,p,par,rot){const o=new THREE.Mesh(g,typeof m==='object'?m:mat(m));if(p)o.position.set(...p);if(rot)o.rotation.set(...rot);o.castShadow=o.receiveShadow=true;par?.add(o);return o}
export const box=(w,hh,d,m,p,par,r=.03,rot)=>mesh(r?new RoundedBoxGeometry(w,hh,d,3,Math.min(r,w/2.01,hh/2.01,d/2.01)):new THREE.BoxGeometry(w,hh,d),m,p,par,rot);
export const cyl=(a,b,hh,m,p,par,rot,n=28)=>mesh(new THREE.CylinderGeometry(a,b,hh,n),m,p,par,rot);
export const sph=(r,m,p,par,s)=>{const o=mesh(new THREE.SphereGeometry(r,32,24),m,p,par);if(s)o.scale.set(...s);return o};
export function label(txt,w,hh,bg,fg,p,par,o={}){const c=document.createElement('canvas');c.width=1024;c.height=Math.round(1024*hh/w);const g=c.getContext('2d');g.fillStyle=bg;g.fillRect(0,0,c.width,c.height);
 if(o.border){g.strokeStyle=fg;g.lineWidth=26;g.strokeRect(24,24,c.width-48,c.height-48)}
 const L=txt.split('\n');let fs=c.height/L.length*.74;g.font=`900 ${fs}px Inter`;const mw=Math.max(...L.map(l=>g.measureText(l).width));if(mw>c.width*.86)fs*=c.width*.86/mw;g.font=`900 ${fs}px Inter`;g.fillStyle=fg;g.textAlign='center';g.textBaseline='middle';L.forEach((l,i)=>g.fillText(l,c.width/2,c.height*(.5+(i-(L.length-1)/2)*.8/L.length)+fs*.04));
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return mesh(new THREE.BoxGeometry(w,hh,.03),[0,1,2,3,5].reduce((a,i)=>(a[i]=mat(bg),a),(()=>{const a=[];a[4]=new THREE.MeshStandardMaterial({map:t,roughness:.7});return a})()),p,par,o.rot)}
export function noiseTex(a,b,rep,n=256){const c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d');g.fillStyle=a;g.fillRect(0,0,n,n);g.fillStyle=b;for(let i=0;i<n*14;i++){g.globalAlpha=.12+h(i)*.3;const s=1+h(i+.3)*2.4;g.fillRect(h(i+.1)*n,h(i+.2)*n,s,s)}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep,rep);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
export const texMat=(a,b,rep)=>new THREE.MeshStandardMaterial({map:noiseTex(a,b,rep),roughness:.92});

// ---------- Figuren
const Y=V(0,1,0);
function bone(par,r1,r2,m){const o=mesh(new THREE.CylinderGeometry(r2,r1,1,20),m,null,par);const a=mesh(new THREE.SphereGeometry(r1,20,14),m,null,par),b=mesh(new THREE.SphereGeometry(r2,20,14),m,null,par);
 return (p,q)=>{const d=q.clone().sub(p),l=d.length()||.001;o.position.copy(p).addScaledVector(d,.5);o.scale.set(1,l,1);o.quaternion.setFromUnitVectors(Y,d.multiplyScalar(1/l));a.position.copy(p);b.position.copy(q)}}
function ik(a,c,l1,l2,pole){const d=c.clone().sub(a);let L=d.length();const mx=(l1+l2)*.999;if(L>mx){d.multiplyScalar(mx/L);L=mx;c.copy(a).add(d)}const n=d.clone().normalize(),x=(l1*l1-l2*l2+L*L)/(2*L),y=Math.sqrt(Math.max(0,l1*l1-x*x));const pv=pole.clone().addScaledVector(n,-pole.dot(n)).normalize();return a.clone().addScaledVector(n,x).addScaledVector(pv,y)}
// Runder Anhänger: roter Grund, schwarzer Doppeladler, Goldrand
function adler(par,p,rot,R=.075){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#a8000f';x.fillRect(0,0,512,512);x.fillStyle='#0b0b0d';
 const H=[[0,42],[8,48],[10,62],[16,72],[26,72],[38,64],[28,62],[30,55],[21,55],[20,44],[30,48],[44,64],[60,68],[55,56],[72,54],[60,43],[75,36],[61,29],[70,16],[53,15],[56,0],[41,4],[37,-10],[26,-2],[18,-14],[35,-28],[29,-33],[35,-42],[23,-38],[16,-29],[12,-36],[22,-58],[10,-54],[0,-72]];
 x.beginPath();[...H,...H.slice().reverse().map(([a,b])=>[-a,b])].forEach(([a,b],i)=>x[i?'lineTo':'moveTo'](256+a*2.75,256-b*2.75));x.fill();
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const g=new THREE.Group(),gold=new THREE.MeshStandardMaterial({color:'#f2b632',roughness:.22,metalness:.75});g.position.set(...p);g.rotation.set(...rot);par.add(g);
 cyl(R,R,.018,gold,[0,0,0],g,[Math.PI/2,0,0],40);mesh(new THREE.TorusGeometry(R,.009,10,44),gold,[0,0,.008],g);mesh(new THREE.CircleGeometry(R*.97,40),new THREE.MeshStandardMaterial({map:t,roughness:.45}),[0,0,.0105],g);mesh(new THREE.TorusGeometry(.018,.006,8,18),gold,[0,R+.016,0],g);return g}
export function person(o){
 const g=new THREE.Group(),up=new THREE.Group(),hd=new THREE.Group();g.add(up);up.add(hd);
 const skin=mat(o.skin||'#f3c9a5',.6),shirt=mat(o.shirt,.75),pants=mat(o.pants||'#2c3550',.8),hair=mat(o.hair||'#d9a441',.8);
 const W=o.fat||1,BE=o.bein||1,AR=o.arm||1;if(o.gross)g.scale.setScalar(o.gross);
 const tor=mesh(new THREE.CapsuleGeometry(.19,.27,8,28),shirt,[0,.29,0],up);tor.scale.set(1.08*W,1,.86*W);
 const hip=mesh(new THREE.CapsuleGeometry(.165,.06,6,24),pants,[0,.86,0],g);hip.scale.set(1.08*W,1,.88*W);
 cyl(.075,.085,.16,skin,[0,.60,0],up);
 if(o.apron){const a=box(.33*W,.52,.03,'#f7f3ea',[0,.2,.172*W],up,.012);label('CHEF',.24,.09,'#f7f3ea','#d32f2f',[0,.1,.028],a)}
 if(o.stripe){for(const y of[.18,.34]){const q=cyl(.212*W,.212*W,.045,'#f4e04d',[0,y,0],up);q.scale.z=.83}}
 hd.position.set(0,.82,0);
 const sk=sph(.245,skin,[0,0,0],hd,[.95,1.05,.95]);
 for(const s of[-1,1])sph(.05,skin,[s*.232,-.02,0],hd,[.5,1,.8]);
 sph(.042,mat(o.nose||'#e8ae86',.6),[0,-.03,.245],hd,[1,.9,1]);
 // Haare: Kugelkappe mit Ausschnitt fürs Gesicht
 if(!o.bald){const c=mesh(new THREE.SphereGeometry(.262,40,24,0,Math.PI*2,0,Math.PI*.42),o.boxer?mat(o.boxer,.9):hair,[0,.012,-.012],hd,[-.33,0,0]);c.scale.set(.97,1.08,1);if(o.boxer){c.scale.set(.925,1.04,.965);c.material.side=THREE.DoubleSide}hair.side=THREE.DoubleSide;}
 if(o.curly)for(let i=0;i<26;i++){const a=i*2.4,e=.35+h(i)*1.1;sph(.062+h(i+.3)*.02,hair,[Math.sin(a)*Math.cos(e)*.25,.05+Math.sin(e)*.235,Math.cos(a)*Math.cos(e)*.235-.03],hd)}
 if(o.quiff)for(let i=0;i<5;i++)sph(.07,hair,[(i-2)*.065,.235+.02*Math.cos(i-2),.1+.02*Math.cos(i-2)],hd,[1,.95,1.25]);
 // Seitenscheitel: Strähnen laufen vom Scheitel (Figur links) über den Kopf zur anderen Seite
 if(o.scheitel){const at=(a,z,r)=>{const k=Math.sqrt(Math.max(.05,1-(z/.27)**2));return V(Math.sin(a)*r*k,Math.cos(a)*r*1.06*k+.01,z-.012)};
  const row=(a0,a1,n,r0,lift)=>{for(let i=0;i<n;i++){const u=i/(n-1),z=mix(.135,-.2,u),e=mix(a0+(a1-a0)*.62,a1,Math.min(1,u*2.6)),P=[];for(let j=0;j<=8;j++){const v=j/8,a=mix(a0,e,v);P.push(at(a,z+(u<.3?.02*Math.sin(v*Math.PI)*(1-u/.3):0),.258+lift*Math.sin(Math.PI*Math.min(1,v*.8+.18))))}mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),24,r0,10),hair,null,hd);sph(r0,hair,P[0].toArray(),hd);sph(r0,hair,P[8].toArray(),hd)}};
  row(.42,-1.22,11,.03,.045);row(.6,1.25,11,.02,.008)}
 // Bauch, Pausbacken und Doppelkinn
 const BA=o.bauch&&[.27*o.bauch,.27,.25*o.bauch,.17,.07];if(BA){sph(1,shirt,[0,BA[3],BA[4]],up,BA.slice(0,3));for(const s of[-1,1])sph(.14,skin,[s*.125,-.1,.085],hd);sph(.17,skin,[0,-.19,.045],hd,[1.15,.62,1])}
 // Pony: lockere Strähnen fallen vom Wirbel nach vorne in die Stirn
 if(o.pony)for(let i=0;i<44;i++){const f=i<22,k=f?(i/21-.5)*2:((i-22)/21-.5)*2,ph=f?k*1.25:Math.PI+k*1.85,e=f?.93+.3*Math.abs(k)**3+(h(i+.4)-.5)*.2+(i==9||i==13?.12:0):1.5+h(i)*.12,sw=(h(i+.7)-.35)*.22,P=[];
  for(let j=0;j<=7;j++){const v=j/7,t=mix(.06,e,v),q=.262+.034*Math.sin(Math.PI*Math.min(1,v*.75+.2))+(f?.022*v**3:0),a=ph+sw*v*v;P.push(V(Math.sin(a)*Math.sin(t)*q*.98,Math.cos(t)*q*1.06+.012,Math.cos(a)*Math.sin(t)*q-.012))}
  const R=.024+h(i+.2)*.008;mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),22,R,10),hair,null,hd);sph(R,hair,P[7].toArray(),hd);sph(R,hair,P[0].toArray(),hd)}
 // Nach hinten gekämmt: Strähnen von der Stirn über den Kopf in den Nacken
 if(o.zurueck)for(let i=0;i<31;i++){const k=(i-15)/15,a=k*1.22,b0=.86-.3*k*k,P=[];for(let j=0;j<=10;j++){const v=j/10,b=mix(b0,-1.85,v),q=.243+.05*Math.sin(Math.PI*Math.min(1,v*.85+.04))**.6*(1-.5*k*k)+.003*(i%2);P.push(V(Math.sin(a)*q*.98,Math.cos(a)*Math.cos(b)*q*1.06+.012,Math.cos(a)*Math.sin(b)*q-.008))}
  mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),32,.0165,8),hair,null,hd);sph(.0165,hair,P[0].toArray(),hd);sph(.0165,hair,P[10].toArray(),hd)}
 // Dünner, lückiger Schnurrbart aus einzelnen Härchen
 if(o.flaum){const m=mat(o.flaum,.9);for(const s of[-1,1])for(let i=0;i<10;i++){const x=.012+i*.0085,y=-.083-.0022*i+(h(i+s)-.5)*.006,z=Math.sqrt(Math.max(0,1-(x/.233)**2-(y/.257)**2))*.233+.003;mesh(new THREE.CapsuleGeometry(.0034,.022-.001*i,4,8),m,[s*x,y,z],hd,[.25,0,s*(.25+i*.07)])}}
 // Offene Übergangsjacke über einem Shirt: Shirt-Streifen, Kanten, Kragen, Taschen
 if(o.jacke){const in_=mat(o.jacke,.85),zi=mat('#8b8f98',.3,.7),su=(x,y)=>{const t=y>.425?Math.sqrt(Math.max(0,.19**2-(y-.425)**2)):y<.155?Math.sqrt(Math.max(0,.19**2-(y-.155)**2)):.19;return Math.sqrt(Math.max(0,t*t-(x/(1.08*W))**2))*.86*W},wd=y=>.052+.02*ss(.3,.5,y);
  for(let i=0;i<48;i++){const y=mix(.55,0,i/47);for(let j=-3;j<=3;j++){const x=j/3*wd(y);box(.028,.014,.008,in_,[x,y,su(x,y)+.001],up,0,[0,x*4,0])}}
  for(const s of[-1,1]){const P=[];for(let i=0;i<=12;i++){const y=mix(.55,-.005,i/12),x=s*(wd(y)+.012);P.push(V(x,y,su(x,y)+.006))}mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),40,.015,10),shirt,null,up);for(let i=0;i<44;i++){const y=mix(.5,.0,i/43),x=s*(wd(y)-.003);box(.009,.007,.008,zi,[x,y,su(x,y)+.009],up,.002)}
   box(.012,.09,.01,zi,[s*.135,.17,su(.135,.17)+.002],up,.003,[0,s*.7,s*-.3])}
  const c=mesh(new THREE.TorusGeometry(.125,.026,12,40,Math.PI*1.62),shirt,[0,.575,0],up);c.rotation.set(Math.PI/2+.1,0,-Math.PI*1.31);c.scale.z=2}
 // Boxerschnitt: Seiten auf kurz (Farbe o.boxer), oben dichte kurze Stoppeln
 if(o.boxer){const n=1100,im=new THREE.InstancedMesh(new THREE.CapsuleGeometry(.0062,.02,3,6),hair,n),M=new THREE.Matrix4(),Q=new THREE.Quaternion();im.frustumCulled=false;
  const top=mesh(new THREE.SphereGeometry(.266,40,20,0,Math.PI*2,0,Math.PI*.27),hair,[0,.012,-.012],hd,[-.2,0,0]);top.scale.set(.97,1.08,1);
  for(let i=0;i<n;i++){const t=Math.acos(1-(1-Math.cos(Math.PI*.285))*(i+.5)/n),a=i*2.39996,d=V(Math.sin(t)*Math.cos(a),Math.cos(t),Math.sin(t)*Math.sin(a)).applyEuler(new THREE.Euler(-.2,0,0));const up_=d.clone().lerp(V(0,1,.15),.45).normalize();Q.setFromUnitVectors(Y,up_);M.compose(V(d.x*.262,d.y*.29+.012,d.z*.27-.012),Q,V(1,.8+h(i)*.5,1));im.setMatrixAt(i,M)}hd.add(im)}
 // Trikot-Aufdruck: Schriftzug und Flaggenstreifen, liegt rund auf der Brust
 if(o.trikot){const c=document.createElement('canvas');c.width=1024;c.height=840;const x=c.getContext('2d');x.fillStyle=o.shirt;x.fillRect(0,0,1024,840);x.fillStyle='#ffffff';x.textAlign='center';x.textBaseline='middle';x.font='900 190px Inter';x.fillText(o.trikot.text,512,250,760);x.fillRect(0,418,1024,280);o.trikot.streifen.forEach((f,i)=>{x.fillStyle=f;x.fillRect(0,430+i*85,1024,86)});
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const q=mesh(new THREE.CylinderGeometry(.1925,.1925,.27,48,1,true,-1.05,2.1),new THREE.MeshStandardMaterial({map:t,roughness:.75}),[0,.29,0],up);q.scale.set(1.08*W,1,.86*W);q.castShadow=false}
 // Halskette aus Gliedern, liegt auf dem Oberkörper
 if(o.kette){const m=new THREE.MeshStandardMaterial({color:o.kette===1?'#f2b632':o.kette,roughness:.22,metalness:.75}),n=BA?58:46,kz=(x,y,z)=>{if(!BA||z<0)return z;const k=1-(x/BA[0])**2-((y-BA[3])/BA[1])**2;return k>0?Math.max(z,BA[4]+BA[2]*Math.sqrt(k)+.012):z};for(let i=0;i<n;i++){const a=i/n*Math.PI*2,f=(1+Math.cos(a))/2,y=BA?mix(.585,.385,f**2.2):mix(.585,.4,f**1.3),r=(y>.425?Math.sqrt(Math.max(0,.19**2-(y-.425)**2)):.19)+.012;const q=sph(.0165,m,[Math.sin(a)*r*1.08*W,y,kz(Math.sin(a)*r*1.08*W,y,Math.cos(a)*r*.86*W)],up,[1.15,.85,.8]);q.rotation.y=a}
  if(o.adler){const y=.285,z=kz(0,y,.2*.86*W),s=Math.atan2(z-kz(0,y+.07,.2*.86*W),.07);adler(up,[0,y,z+.014],[-s,0,0])}}
 if(o.mullet){const c=sph(.15,hair,[0,-.17,-.16],hd,[1.15,1.35,.62]);for(let i=0;i<5;i++)sph(.06,hair,[(i-2)*.07,.205+.015*Math.cos(i-2),.13],hd,[1,.75,1.1])}
 if(o.bun){sph(.105,hair,[0,.29,-.07],hd);for(const s of[-1,1])sph(.09,hair,[s*.205,.03,-.06],hd,[.6,1.4,1])}
 if(o.helmet){const m=mat(o.helmet,.25);const c=mesh(new THREE.SphereGeometry(.285,40,20,0,Math.PI*2,0,Math.PI*.5),m,[0,.06,0],hd);cyl(.33,.34,.025,m,[0,.065,.03],hd);box(.04,.05,.5,'#fff176',[0,.33,0],hd,.02);}
 if(o.cap){const m=mat(o.cap,.6);mesh(new THREE.SphereGeometry(.27,40,20,0,Math.PI*2,0,Math.PI*.46),m,[0,.03,0],hd,[-.12,0,0]);const b=cyl(.17,.17,.02,m,[0,.075,.25],hd,[.08,0,0]);b.scale.z=1.1}
 if(o.muetze){const m=mat(o.muetze,.9),b=new THREE.Group();b.rotation.x=-.33;b.position.set(0,.012,-.008);hd.add(b);const c=mesh(new THREE.SphereGeometry(.285,44,24,0,Math.PI*2,0,Math.PI*.41),m,[0,0,0],b);c.scale.y=1.12;const w=mesh(new THREE.TorusGeometry(.268,.024,14,52),m,[0,.118,0],b,[Math.PI/2,0,0]);w.scale.z=1.7;for(let i=0;i<44;i++){const a=i/44*Math.PI*2;mesh(new THREE.CapsuleGeometry(.007,.05,4,8),m,[Math.sin(a)*.29,.118,Math.cos(a)*.29],b)}}
 // Jogginganzug: Reißverschluss, Kragen, Bündchen am Saum
 if(o.jogger){const z=mat('#8b8f98',.3,.7),su=y=>{const t=y>.425?Math.sqrt(Math.max(0,.19**2-(y-.425)**2)):.19;let q=t*.86*W;const b=o.bauch;if(b){const k=1-((y-.17)/.27)**2;if(k>0)q=Math.max(q,.07+.25*b*Math.sqrt(k))}return q+.003};for(let i=0;i<60;i++){const y=mix(.52,-.03,i/59);box(.02,.011,.012,z,[0,y,su(y)],up,.003)}const k=mesh(new THREE.TorusGeometry(.115,.03,12,36),shirt,[0,.575,.01],up,[Math.PI/2+.12,0,0]);k.scale.set(1.15,1.1,1.6)}
 const eyes=[-1,1].map(s=>{const e=new THREE.Group();e.position.set(s*.088,.055,.195);hd.add(e);sph(.066,mat('#ffffff',.25),[0,0,0],e,[1,1.1,.62]);const p=sph(.027,mat('#14141c',.15),[0,0,.036],e,[1,1,.5]);sph(.008,new THREE.MeshBasicMaterial({color:'#fff'}),[.009,.011,.05],e);const lid=mesh(new THREE.SphereGeometry(.071,24,14,0,Math.PI*2,0,Math.PI*.5),skin,[0,0,0],e);lid.scale.set(1,1.1,.68);if(o.boese){const w=new THREE.Group();w.scale.set(1.02,1.12,.72);w.rotation.z=s*.24;e.add(w);w.add(lid);lid.scale.set(1,1,1)}return{e,p,lid}});
 const br=[-1,1].map(s=>box(.095,.024,.03,hair===undefined?'#333':mat(o.brow||'#8a5a1c',.8),[s*.09,.155,.225],hd,.011));
 if(o.helmet||o.cap)br.forEach(b=>b.visible=false);
 const mouth=sph(.055,mat('#7c1f2b',.5),[0,-.125,.205],hd,[1,.2,.5]);
 const ton=sph(.032,mat('#e2606b',.5),[0,-.15,.215],hd,[1,.4,.5]);
 if(o.stache){for(const s of[-1,1])mesh(new THREE.CapsuleGeometry(.026*o.stache,.075*o.stache,6,14),mat(o.brow||'#b9832c',.85),[s*.047*o.stache,o.stache>1?-.088:-.078,.24],hd,[.1,s*.3,Math.PI/2+s*(o.stache>1?-.3:.32)])}
 if(o.glasses){const GB=typeof o.glasses=='string'?o.glasses:'#c2185b';for(const s of[-1,1])mesh(new THREE.TorusGeometry(.075,.009,8,28),GB,[s*.09,.05,.252],hd);box(.04,.012,.012,GB,[0,.055,.262],hd,.004)}
 const soot=[];[[-.62,-.2],[.62,-.25],[.05,.62],[-.42,.72],[.5,.66],[-.3,-.75],[.32,-.72],[-.95,.1],[.98,.05],[.0,-.62],[-.78,-.5],[.8,-.52],[.22,.8],[-1.1,-.25],[1.1,-.2],[-.12,.85]].forEach(([a,e],i)=>{const n=V(Math.sin(a)*Math.cos(e),Math.sin(e),Math.cos(a)*Math.cos(e));const s=sph(.045+h(i+.2)*.03,mat('#4a423d',.95),[n.x*.231,n.y*.255,n.z*.231],hd,[1.15,.85,.16]);s.quaternion.setFromUnitVectors(V(0,0,1),n.clone());s.visible=false;soot.push(s)});
 const phones=new THREE.Group();hd.add(phones);mesh(new THREE.TorusGeometry(.285,.018,10,30,Math.PI),'#ff2d78',[0,.01,-.02],phones);for(const s of[-1,1])cyl(.085,.085,.07,'#ff2d78',[s*.265,-.01,-.02],phones,[0,0,Math.PI/2]);phones.visible=false;
 const sleeve=mat(o.sleeve||o.shirt,.75);
 const A=[-1,1].map(()=>({u:bone(g,.075*AR,.062*AR,sleeve),f:bone(g,.06*AR,.046*AR,o.bare?skin:sleeve),hand:sph(.066,skin.clone(),[0,0,0],g),el:V(0,0,0),ha:V(0,0,0)}));
 const Lg=[-1,1].map(()=>({u:bone(g,.1*BE,.08*BE,pants),f:bone(g,.08*BE,.06*BE,pants),shoe:sph(.09,mat(o.shoes||'#f5f5f5',.5),[0,0,0],g,[.8,.62,1.5])}));
 if(o.boese){br.forEach(b=>b.scale.set(1.12,1.5,1));mouth.rotation.z=.2}
 const c={g,up,hd,A,soot,phones,o};
 c.pose=(p={})=>{
  const hy=p.hip??0;g.position.set(...(p.pos||[0,0,0]));g.rotation.set(0,p.ry||0,0);
  up.position.set(p.sway||0,.86+hy,0);up.rotation.set(p.lean||0,p.twist||0,p.roll||0);hip.position.set(p.sway||0,.86+hy,0);
  const H=p.head||[0,0,0];hd.rotation.set(...H);up.updateMatrix();
  [-1,1].forEach((s,i)=>{const sh=V(s*.235*W,.44,0).applyMatrix4(up.matrix),ha=V(...((i?p.hr:p.hl)||[s*.34,.74+hy,.1]));const a=A[i];const el=ik(sh,ha,.31,.32,V(s*.7,-.5,-.5));a.u(sh,el);a.f(el,ha);a.hand.position.copy(ha);a.el.copy(el);a.ha.copy(ha);
   const hp=V(s*.1*BE+(p.sway||0),.83+hy,0),f=V(...((i?p.fr:p.fl)||[s*.13,0,0]));f.y+=.09;const kn=ik(hp,f,.41,.41,V(s*.12,0,1));Lg[i].u(hp,kn);Lg[i].f(kn,f);Lg[i].shoe.position.copy(f).add(V(0,-.035,.05))});
  const m=p.mouth||0,sm=p.smile??.3;mouth.scale.set(.75+.35*sm-.2*m,.12+m*1.0,.5);ton.visible=m>.35;
  const bl=p.blink??0;eyes.forEach((e,i)=>{e.lid.rotation.x=-1.75+1.75*((p.lid??.32)+(o.boese?.42:0))+1.6*bl;const k=p.look||[0,0];e.p.position.set(k[0]*.03,k[1]*.03,.036);e.e.scale.setScalar(p.eye||1)});
  br.forEach((b,i)=>{b.position.y=.155+(p.brow||0)*.045;b.rotation.z=(i?1:-1)*(p.angry||o.boese||0)*.45});
 };c.pose();return c}
export const walk=(t,sp=1.6,a=.26)=>{const w=t*sp*Math.PI*2/2,s=Math.sin(w),c=Math.cos(w);return{fl:[-.12,Math.max(0,c)*.16,s*a],fr:[.12,Math.max(0,-c)*.16,-s*a],hip:Math.abs(s)*-.03}};

// ---------- Objekte
export function bag(i){const g=new THREE.Group(),C=['#f2c14e','#e4572e','#4caf7a','#4d8fe0','#f4f1e8','#b565c9','#f78da7'];const c=C[i%7],w=.25,hh=.3;
 const geo=new RoundedBoxGeometry(w,hh,.15,3,.025);const p=geo.attributes.position;for(let k=0;k<p.count;k++){const y=p.getY(k)/hh+.5;p.setX(k,p.getX(k)*(1.08-.16*y)+.008*Math.sin(y*9+i));p.setZ(k,p.getZ(k)*(1.15-.35*y))}geo.computeVertexNormals();mesh(geo,mat(c,.45),[0,-.31,0],g);
 box(w*1.0,.055,.17,i%7==4?'#e4572e':'#ffffff',[0,-.33,0],g,.01);
 for(const z of[-.035,.035])mesh(new THREE.TorusGeometry(.075,.009,8,20,Math.PI),mat(c,.45),[0,-.165,z],g).scale.y=1.9;
 if(i%4==0)mesh(new THREE.CapsuleGeometry(.03,.24,6,14),'#d99a4e',[.06,-.13,0],g,[.1,0,-.2]);
 if(i%4==1){for(let q=0;q<4;q++)mesh(new THREE.ConeGeometry(.022,.2,8),'#3f9b46',[-.06+q*.02,-.1,0],g,[0,0,(1.5-q)*.2])}
 if(i%4==2)cyl(.035,.035,.16,'#ffffff',[-.05,-.13,0],g);
 if(i%4==3)sph(.05,'#e53935',[.04,-.15,0],g);return g}
export function tree(x,z,par,s=1){const g=new THREE.Group();g.position.set(x,0,z);g.scale.setScalar(s);cyl(.11,.16,2.2,'#8a5a3b',[0,1.1,0],g);const m=new THREE.MeshStandardMaterial({color:'#62bd4b',flatShading:true,roughness:.85});for(const[a,b,c,r]of[[0,3.1,0,1],[-.6,2.6,.2,.75],[.6,2.7,.2,.7],[.1,2.5,.6,.7]])mesh(new THREE.IcosahedronGeometry(r,2),m,[a,b,c],g);par.add(g);return g}
export function wheel(x,z,par,r=.33){const g=new THREE.Group();g.position.set(x,r,z);par.add(g);cyl(r,r,.2,mat('#23252a',.9),[0,0,0],g,[Math.PI/2,0,0],36);cyl(r*.62,r*.62,.215,mat('#cfd4da',.25,.7),[0,0,0],g,[Math.PI/2,0,0]);cyl(r*.2,r*.2,.23,mat('#8d949c',.3,.7),[0,0,0],g,[Math.PI/2,0,0]);return g}
export function car(col,par,open=false){const g=new THREE.Group();par.add(g);const paint=mat(col,.22,.1),gl=mat('#1d2a3a',.08,.3);
 const ex=(pts,d,m,z=0)=>{const s=new THREE.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));const e=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.07,bevelThickness:.07,bevelSegments:5});e.translate(0,0,-d/2);const o=mesh(e,m,[0,0,z],g);return o};
 if(open){ex([[-1.0,.3],[1.75,.3],[1.8,.72],[.95,.88],[-1.0,.9]],1.42,paint);box(.95,.12,1.55,paint,[-1.4,.34,0],g,.04);for(const s of[-1,1])box(.95,.55,.1,paint,[-1.4,.62,s*.72],g,.04);box(.12,.2,1.5,paint,[-1.86,.42,0],g,.04);box(1.35,.06,1.4,paint,[-1.45,1.98,0],g,.03,[0,0,.5]);box(.06,.5,1.25,mat('#3a3f47',.9),[-.98,.68,0],g,.01)}
 else ex([[-1.8,.3],[1.75,.3],[1.8,.72],[.95,.88],[-1.75,.92]],1.42,paint);
 ex([[-1.0+(open?.0:-.55),.95],[.85,.95],[.3,1.42],[-1.0+(open?.05:-.35),1.45]],1.18,paint);
 for(const s of[-1,1]){ex([[-.35,.99],[.62,.99],[.2,1.36],[-.35,1.38]],.02,gl,s*.6);if(!open)ex([[-1.3,.99],[-.52,.99],[-.52,1.38],[-1.2,1.38]],.02,gl,s*.6)}
 box(.03,.5,1.1,gl,[.66,1.18,0],g,.01,[0,0,.86]);
 for(const s of[-1,1]){sph(.12,mat('#fff7d6',.15),[1.84,.66,s*.52],g,[.5,1,1]);box(.05,.2,.16,'#e53935',[-1.9,.66,s*.68],g,.02);wheel(1.15,s*.72,g);wheel(-1.2,s*.72,g);sph(.08,paint,[.72,1.03,s*.86],g,[.7,.8,1.2]);box(.14,.03,.03,mat('#dfe3e7',.2,.8),[-.15,.8,s*.8],g,.01)}
 box(.12,.16,1.5,mat('#dfe3e7',.25,.7),[1.88,.38,0],g,.05);box(.12,.16,1.5,mat('#dfe3e7',.25,.7),[-1.93,.36,0],g,.05);label('RO NY 17',.46,.11,'#ffffff','#111',[1.96,.4,0],g,{rot:[0,Math.PI/2,0]});label('RO NY 17',.46,.11,'#ffffff','#111',[-2.01,.38,0],g,{rot:[0,-Math.PI/2,0]});return g}
export function house(x,w,col,shop,par,z=-4,fl=5){const g=new THREE.Group();g.position.set(x,0,z);par.add(g);const H=fl*2.9+.6;box(w,H,4,mat(col,.9),[0,H/2,-2],g,0);box(w,.55,.12,'#857d74',[0,.27,.03],g,0);box(w+.05,.25,.3,'#f3efe6',[0,3.2,.08],g,.03);box(w+.1,.35,.5,'#f3efe6',[0,H,.1],g,.04);box(w,1.2,3.4,'#b9523d',[0,H+.5,-1.9],g,.02,[.15,0,0]);
 const n=Math.round(w/1.7);for(let f=1;f<fl;f++)for(let i=0;i<n;i++)window_((i-(n-1)/2)*w/n,f*2.9+1.75,g,h(x+f*3+i)>.75);
 if(shop){box(w*.62,1.75,.08,mat('#16233a',.1,.3),[-w*.12,1.45,.03],g,.01);label(shop[0],w*.55,.42,shop[1],'#fff',[-w*.12,2.88,.1],g);const st=9;for(let i=0;i<st;i++)box(w*.66/st,.04,.95,i%2?'#ffffff':shop[1],[-w*.12+(i-(st-1)/2)*w*.66/st,2.42,.5],g,.01,[.42,0,0]);box(.85,2.1,.08,'#6b4630',[w*.34,1.05,.05],g,.02)}return g}
export function window_(x,y,g,fl){box(1.0,1.6,.1,'#ffffff',[x,y,.03],g,.02);box(.84,1.42,.1,mat('#22354f',.08,.3),[x,y,.05],g,.01);box(.05,1.42,.05,'#ffffff',[x,y,.11],g,.01);box(.84,.05,.05,'#ffffff',[x,y+.25,.11],g,.01);box(1.15,.07,.22,'#f3efe6',[x,y-.83,.1],g,.02);if(fl){box(.9,.16,.2,'#a0522d',[x,y-.7,.22],g,.03);for(let i=0;i<5;i++)sph(.09,['#e53935','#ff8a80','#ffd54f'][i%3],[x-.36+i*.18,y-.56,.24],g)}}
export function sausage(par,s=1){const g=new THREE.Group();const m=new THREE.MeshStandardMaterial({color:'#c4603a',roughness:.28});const c=new THREE.QuadraticBezierCurve3(V(-.17,0,0),V(0,.07,0),V(.17,0,0));mesh(new THREE.TubeGeometry(c,24,.042,16),m,null,g);for(const x of[-.17,.17])sph(.042,m,[x,0,0],g);for(const x of[-.08,0,.08])box(.012,.02,.07,'#5d2a17',[x,.066-Math.abs(x)*.2,0],g,.004,[0,.5,0]);g.scale.setScalar(s);par.add(g);return g}
// ---------- Partikel
export function blobs(sc,n,mt,geo){const m=new THREE.InstancedMesh(geo||new THREE.IcosahedronGeometry(1,1),mt,n);m.frustumCulled=false;m.setColorAt(0,new THREE.Color(1,1,1));sc.add(m);const M=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),c=new THREE.Color();let k=0;return{m,begin(){k=0},put(p,s,col,r){if(k>=n)return;e.set(...(r||[0,0,0]));q.setFromEuler(e);M.compose(p,q,typeof s==='number'?V(s,s,s):s);m.setMatrixAt(k,M);m.setColorAt(k,c.set(col));k++},end(){m.count=k;m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true}}}
export function stage(canvas,W,H){const r=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.NeutralToneMapping;r.toneMappingExposure=1.0;
 const sc=new THREE.Scene();const pm=new THREE.PMREMGenerator(r);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
 const hemi=new THREE.HemisphereLight('#dcecff','#b9a68c',1.0);sc.add(hemi);const sun=new THREE.DirectionalLight('#fff1d8',2.6);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:50});sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;sun.shadow.radius=4;sc.add(sun,sun.target);
 const L=[0,1].map(()=>{const p=new THREE.PointLight('#fff',0,14,1.4);sc.add(p);return p});
 const cam=new THREE.PerspectiveCamera(45,W/H,.05,120);return{r,sc,hemi,sun,L,cam}}
