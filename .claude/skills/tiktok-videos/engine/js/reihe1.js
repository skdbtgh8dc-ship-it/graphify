// „Die letzte Reihe“ Teil 1: fünf feste Figuren (figuren.js) gegen zwei Petzen. Ton: audio4.py reihe1
import * as W from './world.js';import {FIG} from './figuren.js';
const {THREE,V,h,cl,mix,ss,mat,mesh,box,cyl,sph,person,walk}=W,PI=Math.PI;
const TL=window.TL,RW=window.RW||1080,RH=Math.round(RW*16/9),gl=document.createElement('canvas');
const {r,sc,hemi,sun,cam}=W.stage(gl,RW,RH);const out=document.createElement('canvas');out.width=1080;out.height=1920;document.body.append(out);const g=out.getContext('2d');
const P=Object.fromEntries(TL.lines.map(l=>[l.id,l])),at=(id,o=0)=>P[id].s+o,E=(id,o=0)=>P[id].e+o;
sc.background=new THREE.Color('#bfe2f7');sun.target.position.set(0,0,0);
// ---------- Raum. Letzte Reihe z=2.3 (Blick -z), Petzen z=-1.6, Tafel z=-4.4
const S=new THREE.Group();sc.add(S);
const ct=(w,hh,f)=>{const c=document.createElement('canvas');c.width=w;c.height=hh;const x=c.getContext('2d');f(x,w,hh);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return{t,x,c}};
const plane=(w,hh,m,p,rot)=>{const o=mesh(new THREE.PlaneGeometry(w,hh),m,p,S,rot);o.castShadow=false;return o};
const fl=ct(512,512,x=>{for(let i=0;i<2;i++)for(let j=0;j<2;j++){x.fillStyle=(i+j)%2?'#c9b79c':'#a99478';x.fillRect(i*256,j*256,256,256)}});fl.t.wrapS=fl.t.wrapT=THREE.RepeatWrapping;fl.t.repeat.set(4,5);
plane(7.2,8.4,new THREE.MeshStandardMaterial({map:fl.t,roughness:.6}),[0,0,-.4],[-PI/2,0,0]);
const wa=mat('#86b9a4',.95),so=mat('#8a5a38',.8),li=mat('#e9e2d2',.8);
const wand=(w,p,ry)=>{plane(w,2.4,wa,[p[0],2.2,p[2]],[0,ry,0]);plane(w,1.0,so,[p[0],.5,p[2]],[0,ry,0]);const b=box(w,.07,.05,li,[p[0],1.02,p[2]],S,.01,[0,ry,0]);b.castShadow=false};
wand(7.2,[0,0,3.6],PI);wand(7.2,[0,0,-4.4],0);wand(8.4,[-3.6,0,-.4],PI/2);wand(8.4,[3.6,0,-.4],-PI/2);plane(7.2,8.4,mat('#d9d5c8',.95),[0,3.4,-.4],[PI/2,0,0]);
for(const x of[-1.7,1.7])for(const z of[-2.4,1])plane(1.5,.35,new THREE.MeshBasicMaterial({color:'#fffdf2'}),[x,3.38,z],[PI/2,0,0]);
for(const z of[-2.6,-.2,2.2]){const f=new THREE.MeshBasicMaterial({color:'#bfe6ff'});plane(1.7,1.4,f,[3.57,2.0,z],[0,-PI/2,0]);for(const q of[-.88,0,.88])box(.06,1.5,.07,'#ffffff',[3.55,2.0,z+q],S,.01).castShadow=false;for(const q of[-.74,.74])box(.06,.07,1.8,'#ffffff',[3.55,2.0+q,z],S,.01).castShadow=false}
const poster=(z,w,hh,p,ry,bg,L)=>{const c=ct(700,Math.round(700*hh/w),(x,a,b)=>{x.fillStyle=bg;x.fillRect(0,0,a,b);x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';L.forEach(([t,s,y,f])=>{x.font=`900 ${s}px Inter`;x.fillStyle=f||'#fff';x.fillText(t,a/2,b*y,a*.9)})});const m=plane(w,hh,new THREE.MeshStandardMaterial({map:c.t,roughness:.9}),p,[0,ry,z]);return m};
poster(.03,.95,.62,[1.75,2.35,3.57],PI,'#c4302b',[['RAUCHEN',130,.32],['VERBOTEN',130,.62],['(gilt auch für euch)',50,.86,'#ffd9d6']]);poster(-.03,.95,.62,[-1.75,2.35,3.57],PI,'#2456a8',[['PETZEN',130,.32],['IST UNCOOL',110,.62],['sagt niemand hier vorne',48,.86,'#cfe0ff']]);
const uhr=new THREE.Group();uhr.position.set(0,2.5,3.55);uhr.rotation.y=PI;S.add(uhr);cyl(.25,.25,.05,'#3b2a20',[0,0,0],uhr,[PI/2,0,0],40);cyl(.215,.215,.06,'#ffffff',[0,0,.004],uhr,[PI/2,0,0],40);const z1=new THREE.Group(),z2=new THREE.Group();uhr.add(z1,z2);box(.018,.11,.01,'#17181c',[0,.05,.045],z1,0);box(.012,.17,.01,'#17181c',[0,.08,.05],z2,0);
const tafel=f=>x=>{x.fillStyle='#24604a';x.fillRect(0,0,1400,640);x.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<9;i++)x.fillRect(h(i)*1100,h(i+.4)*560,300,40);x.textAlign='left';f(x)};
const T1=ct(1400,640,tafel(x=>{x.fillStyle='#f6f6ee';x.font='900 150px Inter';x.fillText('KLASSE 9a',70,190);x.font='800 72px Inter';x.fillText('Heute: Prozentrechnung',70,340);x.fillStyle='#ffe37a';x.fillText('Bitte alle zuhören.',70,460);x.font='800 50px Inter';x.fillText('Auch ganz hinten!!!',70,560)})),T2=ct(1400,640,tafel(x=>{x.fillStyle='#ff9d8a';x.font='900 170px Inter';x.fillText('NACHSITZEN',70,230);x.fillStyle='#f6f6ee';x.font='800 76px Inter';x.fillText('Letzte Reihe, alle fünf',70,390);x.fillText('2 Stunden. RUHE!',70,510)}));
box(3.5,1.72,.06,'#8a5a34',[0,1.95,-4.37],S,.01);const tm=new THREE.MeshStandardMaterial({map:T1.t,roughness:.9});plane(3.34,1.56,tm,[0,1.95,-4.335]);box(3.2,.05,.12,'#8a5a34',[0,1.07,-4.31],S,.01);
const holz=mat('#d9a866',.55),bein=mat('#56606e',.5,.3);
function tisch(x,z,w){box(w,.05,.5,holz,[x,.72,z],S,.02);for(const a of[-1,1])for(const b of[-1,1])cyl(.02,.02,.7,bein,[x+a*(w/2-.08),.35,z+b*.2],S)}
function stuhl(x,z,s=1){box(.44*s,.04,.42,'#c9553a',[x,.43,z],S,.015);box(.44*s,.32,.04,'#c9553a',[x,.76,z+.24],S,.015);for(const a of[-1,1])for(const b of[-1,1])cyl(.014,.014,.42,bein,[x+a*.18,.21,z+b*.17],S)}
const X={leonid:1.98,utku:.95,mert:.05,finn:-.85,viktor:-1.78},BZ=2.3,NZ=-1.6,NX={N:.5,K:-.5};
tisch(1.47,BZ-.68,1.95);tisch(-.4,BZ-.68,1.75);tisch(-1.86,BZ-.68,1.1);for(const k in X)stuhl(X[k],BZ,k=='leonid'?1.5:1);tisch(0,NZ-.62,2.1);for(const k in NX)stuhl(NX[k],NZ);
for(const x of[-2.5,2.5]){tisch(x,.3,1.1);stuhl(x,.9)}
for(const[x,c]of[[.86,'#e53935'],[-.86,'#2f6fe0']]){box(.26,.05,.2,c,[x,.77,NZ-.6],S,.01);box(.24,.05,.19,'#f2c14e',[x,.82,NZ-.6],S,.01,[0,.15,0])}
box(1.5,.8,.6,'#8f5e38',[2.3,.4,-3.3],S,.02);
// ---------- Figuren
const B={};for(const k in X){B[k]=person(FIG[k]);sc.add(B[k].g)}
const N=person({hair:'#c8602a',brow:'#9a4518',pony:1,glasses:'#17181c',shirt:'#74b63e',pants:'#5a4634',skin:'#f8dcc8',nose:'#f0bfa8',fat:.9,shoes:'#4a3020'}),K=person({hair:'#2b1c14',brow:'#2b1c14',scheitel:1,glasses:'#c4122a',shirt:'#f2f2f5',pants:'#4a5a86',skin:'#eebf98',nose:'#dfa680',fat:.86,shoes:'#17181c'});
for(const q of[N,K])sc.add(q.g);for(const s of[-1,1])mesh(new THREE.ConeGeometry(.05,.1,20),mat('#d42a3a',.6),[s*.05,.5,.19],K.up,[0,0,s*PI/2]);sph(.026,'#a81d2c',[0,.5,.2],K.up);
box(.16,.2,.02,'#5a9a2c',[0,.22,.163],N.up,.02);for(let i=0;i<3;i++)cyl(.006,.006,.12,['#e53935','#2f6fe0','#f2c14e'][i],[-.045+i*.045,.33,.172],N.up);
const T=person({hair:'#8d8d96',brow:'#6d6d78',shirt:'#7a5a3c',pants:'#3b4256',skin:'#f0c4a4',bald:1,glasses:1,stache:1.15,fat:1.14,shoes:'#2b1c14'});sc.add(T.g);for(const s of[-1,1])sph(.1,mat('#8d8d96',.9),[s*.2,-.01,-.09],T.hd,[.55,1.2,1.1]);box(.08,.36,.025,'#b23a3a',[0,.3,.19],T.up,.01);
// ---------- Gegenstände
const VC={mert:'#ffb300',leonid:'#e53935',utku:'#8e44ec',finn:'#19b5d8',viktor:'#3ccf6a'},Vp={},Pi={};
for(const k in X){const v=new THREE.Group();B[k].g.add(v);box(.05,.15,.036,mat(VC[k],.25,.2),[0,0,0],v,.016);cyl(.011,.016,.045,'#17181c',[0,.095,0],v);const led=mesh(new THREE.SphereGeometry(.011,12,8),new THREE.MeshBasicMaterial({color:'#fff'}),[0,-.045,.02],v);v.led=led;Vp[k]=v;
 const p=new THREE.Group();B[k].g.add(p);box(.075,.1,.34,mat(VC[k],.35),[0,.05,.12],p,.03);box(.05,.14,.06,mat('#ff7a1a',.4),[0,-.03,0],p,.02);const ta=mesh(new THREE.CapsuleGeometry(.055,.12,8,18),new THREE.MeshStandardMaterial({color:'#5bb8f5',roughness:.1,transparent:true,opacity:.8}),[0,.14,.08],p,[PI/2,0,0]);cyl(.02,.026,.08,'#ff7a1a',[0,.06,.33],p,[PI/2,0,0]);Pi[k]=p}
const schl=new THREE.Group();B.utku.g.add(schl);cyl(.03,.045,.2,mat('#f2b632',.3,.6),[0,0,.12],schl,[PI/2,0,0]);cyl(.036,.036,.3,mat('#2f9a4a',.5),[0,0,-.08],schl,[PI/2,0,0]);
const rohr=mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(1.2,1.2,1.72),V(1.45,.95,1.4),V(1.25,.35,1.1),V(2.4,.05,.9),V(3.5,.4,1.3)]),60,.036,12),mat('#2f9a4a',.5),null,sc);
const eimer=new THREE.Group();eimer.position.set(1.42,.75,BZ-.72);sc.add(eimer);mesh(new THREE.CylinderGeometry(.17,.13,.26,32,1,true),(()=>{const m=mat('#2f7be0',.35).clone();m.side=2;return m})(),[0,.13,0],eimer);cyl(.155,.155,.01,new THREE.MeshStandardMaterial({color:'#7cc8f5',roughness:.08}),[0,.2,0],eimer);mesh(new THREE.TorusGeometry(.17,.012,8,32),'#2f7be0',[0,.26,0],eimer,[PI/2,0,0]);
const pg=(R,d,s)=>{const G=new THREE.IcosahedronGeometry(R,d),p=G.attributes.position;for(let i=0;i<p.count;i++){const n=V(p.getX(i),p.getY(i),p.getZ(i)).divideScalar(R),k=.8+.3*h(Math.round(n.x*50)+Math.round(n.y*50)*3+Math.round(n.z*50)*7+s);p.setXYZ(i,n.x*k*R,n.y*k*R,n.z*k*R)}G.computeVertexNormals();return G};
const papier=new THREE.MeshStandardMaterial({color:'#f6f3ea',roughness:.95,flatShading:true});const riese=mesh(pg(1,3,2),papier,null,sc),faust=mesh(pg(.1,1,1),papier,null,sc);
const PK=W.blobs(sc,340,papier,pg(1,1,1));PK.m.castShadow=true;
const WA=W.blobs(sc,3600,new THREE.MeshStandardMaterial({color:'#8fd3ff',roughness:.05,metalness:.1,transparent:true,opacity:.85}),new THREE.IcosahedronGeometry(1,1));
const wolke=ct(128,128,x=>{const q=x.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.45,'rgba(255,255,255,.55)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(0,0,128,128)});
const RA=W.blobs(sc,700,new THREE.MeshBasicMaterial({color:'#eef1f6',map:wolke.t,transparent:true,opacity:.24,depthWrite:false}),new THREE.PlaneGeometry(2.6,2.6));RA.m.castShadow=RA.m.receiveShadow=false;RA.m.renderOrder=5;
const see=mesh(new THREE.PlaneGeometry(7.1,8.3,1,1),new THREE.MeshStandardMaterial({color:'#4fb0ee',roughness:.08,transparent:true,opacity:.62,depthWrite:false}),[0,0,-.4],sc,[-PI/2,0,0]);see.castShadow=false;
const ente=new THREE.Group();sc.add(ente);sph(.13,'#ffd21f',[0,.07,0],ente,[1,.75,1.25]);sph(.085,'#ffd21f',[0,.2,.09],ente);mesh(new THREE.ConeGeometry(.035,.08,14),'#ff7a1a',[0,.19,.19],ente,[PI/2,0,0]);for(const s of[-1,1])sph(.013,'#17181c',[s*.045,.225,.155],ente);
// Tempo: kleine Teile werfen keinen Schatten, kleine Kugeln mit weniger Flächen
{const gk={};for(const q of[...Object.values(B),N,K,T])q.g.traverse(o=>{if(!o.isMesh||!o.geometry)return;const G=o.geometry;G.boundingSphere||G.computeBoundingSphere();if(G.boundingSphere.radius<.1||o.isInstancedMesh||G.type=='TubeGeometry')o.castShadow=false;if(G.type=='SphereGeometry'&&G.parameters.radius<.071&&G.parameters.widthSegments>18&&G.parameters.thetaLength>3){const k=G.parameters.radius;o.geometry=gk[k]??=new THREE.SphereGeometry(k,18,12)}})}
// ---------- Ablauf
const abend=t=>t>=at('z0'),HU=E('c4',.4),huddle=t=>t>=HU;
const HP={mert:[0,1.15],utku:[.6,.98],leonid:[1.2,.42],finn:[-.55,.98],viktor:[-1.1,.45]};
const talk=(who,s)=>{const l=TL.lines.find(l=>s.t>=l.s&&s.t<l.e);return l&&l.who==who?cl(s.env*1.2):0};
const WHO={M:'mert',L:'leonid',U:'utku',F:'finn',V:'viktor'},LET=Object.fromEntries(Object.entries(WHO).map(([a,b])=>[b,a]));
// Züge an der E-Zigarette: Zeitpunkt des Ausatmens
const ZUG={mert:[.0,2.6,E('p3',-.55),E('p4',.1),E('p6',.4),at('c3',.6),E('c5',.1)],leonid:[.7,3.4,E('p3',-.35),at('p7',.4),E('p17',-.3),at('z0',1.0),at('q1',.9)],utku:[.35,3.0,E('p3',-.6),at('p6',-.1),at('c1',-.1),at('q1',.3)],finn:[1.1,3.7,E('p3',-.3),at('p9',-.1),at('c2',-.15),at('q1',1.6)],viktor:[.5,4.0,E('p3',-.45),at('p7',-.1),at('p18',-.1),at('c3',-.1),at('q1',2.3)]};
const TT=at('x4',2.05),AB=at('x4',.75);
const WURF=[];for(let i=0;i<26;i++){const k=Object.keys(X)[i%5];WURF.push({k,t:at('x1',.12+i*.095),z:i%2?'N':'K',i})}
const WK=Object.fromEntries(Object.keys(X).map(k=>[k,WURF.filter(w=>w.k==k).map(w=>w.t)]));
const kopf=n=>V(NX[n],1.34,NZ);
const W1=[at('x2',.05),E('x2',1.2)],W2=[at('x3',.35),E('x3',.5)];
const wasserAn=t=>t>W1[0]&&t<W1[1]?1:t>W2[0]&&t<W2[1]?2:0;
function boy(k,s){const t=s.t,q=B[k],L=k=='leonid',b=L?1.4:1,o=q.o,ab=abend(t),i=Object.keys(X).indexOf(k),mo=talk(LET[k],s);let hip=-.36,pos=[X[k],0,BZ],ry=PI,lean=0,head=[0,.05*Math.sin(t*1.3+i*2),.03*Math.sin(t*1.9+i)];
 let hl=[-.24*(L?1.5:1),.83,.42],hr=[.26*(L?1.4:1),.92,.44];const w=o.fat>1.2?1.35:1;let steh=0;
 if(k=='utku')steh=ss(-.05,.25,t-at('x3'))*(1-ss(0,.2,t-at('p15')));if(L)steh=t>=at('p16',-.05)&&t<at('p19')?1:0;
 if(huddle(t)){steh=1;pos=[HP[k][0],0,HP[k][1]];ry=Math.atan2(-pos[0],-.55-pos[1]);lean=.33;head=[-.22+.03*Math.sin(t*2+i),0,0];hl=[-.3*w,1.02,.3]}
 hip=mix(-.36,0,steh);const my=.86+hip+.695,mz=.26;if(steh&&!huddle(t))hr=[.3*w,1.2,.35];if(huddle(t))hr=[.3*w,1.15,.36];
 // Zug
 let zug=0,aus=0;for(const z of ZUG[k]){zug=Math.max(zug,ss(-1.0,-.7,t-z)*(1-ss(-.3,-.02,t-z)));aus=Math.max(aus,t>z&&t<z+.6?1:0)}
 const mz2=huddle(t)?mz+.45:mz;hr=hr.map((v,j)=>mix(v,[.07,my-.05-(huddle(t)?.07:0),mz2+.2][j],zug));
 const versteckt=ss(-.15,.05,t-at('p5'))*(1-ss(0,.25,t-E('p5',.1)));if(versteckt>0)hr=[mix(hr[0],.3*w,versteckt),mix(hr[1],.62,versteckt),mix(hr[2],.22,versteckt)];
 // links: werfen, Pistole, jubeln
 let pist=0;for(const z of WK[k]){const u=t-z;if(u>-.3&&u<.22){const a=ss(-.3,-.08,u),c=ss(-.08,.05,u);hl=[mix(-.3*w,-.12,c),mix(mix(.85,1.42,a),1.2,c),mix(mix(.4,-.05,a),.58,c)]}}
 const wn=wasserAn(t);if(t>at('p11',-.05)&&t<at('p12'))pist=1;if(wn==2&&k!='utku')pist=1;if(pist){hl=[-.16*w,1.03+.015*Math.sin(t*31+i),.5]}
 const hose=k=='utku'&&t>at('x3',-.02)&&t<at('p15');if(hose){pist=0;hl=[-.14,1.18+.03*Math.sin(t*24),.5]}
 let ball=0;if(L&&t>=at('p16',-.05)&&t<AB+.35){ball=1;const c=ss(AB-.35,AB-.1,t),d=ss(AB-.1,AB+.08,t);hl=[-.5,1.62,mix(mix(.1,-.12,c),.5,d)];hr=[.5,1.62,mix(mix(.1,-.12,c),.5,d)];lean=mix(-.14*c,.25,d)}
 if(k!='leonid'&&t>TT&&t<at('p19')){hl=[-.3,1.5+.1*Math.sin(t*14+i),.1]}
 if(L&&t>AB+.3&&t<at('p19')){hl=[-.5,1.6+.1*Math.sin(t*14),.1];hr=[.5,1.6-.1*Math.sin(t*14),.1]}
 if(L&&t>at('p8')&&t<E('p8')){const u=ss(.1,.35,t-at('p8'))*(1-ss(.9,1.15,t-at('p8')));hl=[mix(-.3,.42,0),.95+.18*(1-u),.62]}
 if(mo>0&&!ball&&!pist&&!hose&&!huddle(t)&&k!='leonid')hl=[-.32,1.0+.09*Math.sin(t*8),.42];
 const sauer=k=='viktor'?0:(t>at('p6',-.2)&&t<at('p8')||ab?.55:0),lach=t>at('x1')&&t<at('p20'),brav=versteckt>.5||t>at('p20')&&t<at('z0');
 q.pose({pos,ry,hip,lean,head:[head[0]+.05*Math.sin(t*9)*mo-(aus?.12:0),head[1],head[2]],mouth:Math.max(mo,aus*.32,lach&&!mo?.28+.14*Math.sin(t*13+i*2):0),smile:brav?-.5:lach?1:ab?-.3:.5,brow:brav?.8:lach?.4:-.2,angry:sauer,lid:brav?.05:t>at('p17')&&t<E('p17')&&k=='finn'?0:.34,eye:k=='finn'&&t>at('p17')&&t<E('p17',.2)?1.18:1,blink:(t*.33+i*.21)%1<.035?1:0,look:[.3*Math.sin(t*.9+i),0],hl,hr,fl:steh&&!huddle(t)?[-.13*b,0,0]:huddle(t)?[-.13*b,0,0]:[-.13*b,0,.36],fr:steh?[.13*b,0,0]:[.13*b,0,.36]});
 const v=Vp[k],H=q.A[1].ha;const kipp=zug;if(ball){v.position.set(0,my-.03,mz+.12);v.rotation.set(-PI/2,0,0)}else{v.position.set(H.x,H.y+.06*(1-kipp),H.z+.045*(1-kipp)-.06*kipp);v.rotation.set(-PI/2*kipp+.15*(1-kipp),0,-.2*(1-kipp))}v.led.scale.setScalar(kipp>.5?1.6:.6);
 const l=q.A[0].ha;Pi[k].visible=!!pist;Pi[k].position.set(l.x,l.y+.02,l.z);if(k=='utku'){schl.visible=hose;schl.position.copy(l)}
 if(L){riese.visible=t>=at('p16',-.05)&&t<TT;if(t<AB)riese.position.set(X.leonid,2.42+.02*Math.sin(t*5),BZ-(hl[2]-.05)*.9);riese.scale.setScalar(.78)}
}
function nerd(k,q,s){const t=s.t,mo=talk(k,s),vis=!abend(t);q.g.visible=vis;if(!vis)return;const mel=(a,b)=>t>at(a,-.2)&&t<E(a,b),hoch=k=='N'?mel('n3',.2)||mel('p1',.2)||mel('p3',.1):mel('n3',.2)||mel('p2',.2)||mel('p12',.2);const w=wasserAn(t),nass=t>at('x1',.75)&&t<at('p12')||w==2||t>TT,ahnt=t>at('x4')&&t<TT;const wk=w?.03*Math.sin(t*37):0;
 const hr=hoch?[.27,1.55+.03*Math.sin(t*13),.08]:nass?[.17,1.38,.3]:[.24,.83,.4],hl=nass?[-.17,1.38,.3]:[-.24,.83,.4];
 q.pose({pos:[NX[k],0,NZ],ry:PI,hip:-.36,fl:[-.12,0,.36],fr:[.12,0,.36],hl,hr:mo&&nass&&t>TT?hr:hr,mouth:Math.max(mo,nass&&!mo?.4+.2*Math.sin(t*15):0),smile:nass?-.8:t>at('p12')&&t<at('p16')?-.6:.9,brow:nass?1:.4,lid:nass?.05:.24,eye:nass?1.12:1,blink:w&&(t*3+(k=='N'?.3:0))%1<.4?1:(t*.41)%1<.03?1:0,head:[(nass?.12:0)+.05*Math.sin(t*9)*mo,wk*2+(k=='N'?-.06:.06),wk],sway:wk})}
function lehrer(s){const t=s.t,mo=talk('T',s),wut=t>at('p20',-.1);T.g.visible=!abend(t);const zeigt=wut||t>at('p5')&&t<E('p5');T.pose({pos:[0,0,-3.45],ry:t<at('p5',-.1)?PI:0,mouth:mo,smile:-.6,angry:wut?1:t>at('p5')&&t<at('p6')?.6:0,brow:wut?-.2:.3,lid:wut?.12:.4,blink:(t*.31)%1<.03?1:0,head:[.05*Math.sin(t*10)*mo-(t>at('p13')&&t<at('p14')?.18:0),0,.04*Math.sin(t*2)],hl:wut?[-.42,1.05,.25]:[-.36,.8,.1],hr:t<at('p5',-.1)?[.15,1.6,.4]:zeigt?[.2,1.42+.06*Math.sin(t*12),.5]:t>at('p13')&&t<at('p14')?[.38,1.3,.35]:[.36,.8,.1]})}
const waPut=WA.put;WA.put=(p,r_,c)=>{const q=r_*ss(.5,2.2,p.distanceTo(cam.position));if(q>.002)waPut(p,q,c)};
function teilchen(s){const t=s.t;PK.begin();WA.begin();RA.begin();const ab=abend(t);
 // Papierkugeln
 if(!ab)for(const w of WURF){const f=.62,u=(t-w.t)/f,a=V(X[w.k]+.12,1.2,BZ-.58),z=kopf(w.z).add(V((h(w.i)-.5)*.3,(h(w.i+.2)-.3)*.25,.2));if(u<0)continue;let p;if(u<1){p=a.lerp(z,u);p.y+=.75*4*u*(1-u)*.5}else{const d=t-w.t-f,vx=(h(w.i+.5)-.5)*1.8,vz=.4+h(w.i+.6)*1.1,T0=.75;const e=Math.min(d,T0);p=z.clone().add(V(vx*e,1.2*e-3.6*e*e*1.0,vz*e));p.y=Math.max(.07,d>=T0?.07:p.y)}PK.put(p,.085+.03*h(w.i+.7),'#ffffff',[t<w.t+1.4?t*9:w.i,w.i,0]);if(u>1&&u<1.7)for(let j=0;j<5;j++){const d=(u-1)*f,an=j*1.25+w.i;WA.put(z.clone().add(V(Math.cos(an)*d*1.3,.9*d+Math.sin(an)*.6*d-4*d*d,-d*(.3+h(j)))),.022*(1.7-u)+.006,'#ffffff')}}
 if(t>at('x1',.8)&&t<at('p11',2))for(const[n,o]of[['N',.02],['K',-.05]])PK.put(kopf(n).add(V(o,.3,.02)),.09,'#ffffff',[1,o*9,0]);
 // Kugelvorrat
 if(t>at('p7',.3)&&!ab)for(let i=0;i<24;i++){const w=i%6;PK.put(V([1.05,.5,-.35,-1.35][i>>2>>1&3]+((w%3)-1)*.15*(w<3?1:.5),w<3?.83:.95,BZ-.8+(w%2)*.05),.085,'#ffffff',[i,i*2,0])}
 // Riesenball
 if(t>=AB&&t<TT){const u=(t-AB)/(TT-AB),a=V(X.leonid,2.42,BZ-.4),z=V(0,1.55,NZ+.1);riese.position.copy(a.lerp(z,u));riese.position.y+=.55*4*u*(1-u);riese.rotation.set(-u*7,u*2,0)}else if(t<AB)riese.rotation.set(0,0,.03*Math.sin(t*4));
 if(t>=TT&&!ab){const d=t-TT;for(let i=0;i<150;i++){const an=h(i)*PI*2,ra=.25+h(i+.3)*1.15,y0=Math.max(.08,(1.02-.62*ra)*Math.sqrt(h(i+.6)));const end=V(Math.cos(an)*ra*1.15,y0,NZ-.12+Math.sin(an)*ra*.75);if(Math.abs(end.y-1.3)<.2&&Math.abs(Math.abs(end.x)-.5)<.3)end.y=.8;const st=V((h(i+.1)-.5)*1.3,1.2+h(i+.2)*.9,NZ),k=cl(d/(.55+.5*h(i+.8)));const p=st.lerp(end,ss(0,1,k));p.y+=1.1*h(i+.4)*4*k*(1-k)*.7;p.x+=(h(i+.9)-.5)*1.6*4*k*(1-k)*.5;PK.put(p,.1+.1*h(i+.7),'#ffffff',[i+(k<1?t*8:0),i*2,0])}
  for(const[n,o]of[['N',.05],['K',-.06]]){PK.put(kopf(n).add(V(o,.32,.03)),.13,'#ffffff',[1,2,0]);PK.put(kopf(n).add(V(-o*2.4,.27,-.1)),.08,'#ffffff',[2,1,0])}
  if(d<1.4)for(let i=0;i<420;i++){const an=h(i+.11)*PI*2,sp=1+h(i+.22)*3.4,vy=1.5+h(i+.33)*3.6;const p=V(Math.cos(an)*sp*d,1.1+vy*d-4.9*d*d,NZ+Math.sin(an)*sp*d*.8);if(p.y>0)WA.put(p,.014+.03*h(i+.44)*(1-d/1.6),'#ffffff')}}
 // Wasserstrahlen
 const wn=wasserAn(t);const strahl=(a,z,n,r0,bog,str,s0,sp)=>{for(let i=0;i<n;i++){const u=(t*sp+i/n+h(i+s0)*.02)%1,p=a.clone().lerp(z,u);p.y+=bog*4*u*(1-u);const j=str*u;p.x+=(h(i+s0+.1)-.5)*j;p.y+=(h(i+s0+.2)-.5)*j;WA.put(p,r0*(.7+.7*h(i+s0+.3))*(1+u*.5),'#ffffff')}};
 const spritz=(z,n,kraft,s0)=>{for(let i=0;i<n;i++){const u=(t*2.1+h(i+s0))%1,d=u*.5,an=h(i+s0+.1)*PI*2,k=kraft*(.5+h(i+s0+.2));WA.put(z.clone().add(V(Math.cos(an)*k*d,(.6+1.6*h(i+s0+.3))*kraft*.6*d-4.5*d*d,-.12+Math.sin(an)*k*d)),(.011+.022*h(i+s0+.4))*(1-u*.6)*(.8+kraft*.2),'#ffffff')}};
 if(wn){Object.keys(X).forEach((k,i)=>{if(wn==2&&k=='utku')return;const n=i%2?'N':'K';strahl(V(X[k]+.16,1.1,BZ-.86),kopf(n).add(V((i-2)*.05,-.02,.22)),120,.021,.55,.17,i*7,1.7)});
  if(wn==2){const sw=Math.sin(t*3.1)*.55;strahl(V(X.utku+.14,1.2,BZ-.75),V(sw,1.28,NZ+.2),760,.034,.5,.36,91,1.6);for(const n of['N','K'])spritz(kopf(n),420,2.7,n=='N'?3:5)}else for(const n of['N','K'])spritz(kopf(n),300,1.9,n=='N'?3:5)}
 if(!ab&&t>at('x2')&&t<at('p20'))for(const n of['N','K'])for(let i=0;i<12;i++){const u=(t*1.3+h(i+(n=='N'?.1:.6)))%1,an=h(i+.7)*PI*2;WA.put(kopf(n).add(V(Math.cos(an)*.25,.12-u*u*.75,Math.sin(an)*.24)),.016,'#ffffff')}
 if(t>at('p13',-.2)&&t<at('p14'))for(let i=0;i<110;i++){const u=(t*1.25+h(i))%1;WA.put(V((h(i+.2)-.5)*1.3,2.7-u*2.4,-3.45+(h(i+.4)-.5)*.8+.15),.012+.012*h(i+.6),'#ffffff')}
 // Rauch
 for(const k in X){for(const z of ZUG[k]){const d=t-z;if(d<0||d>3.4||Math.abs(z-E('p3',-.45))<.3&&t>at('p4',-.05))continue;const q=B[k];const gross=(Math.abs(z-E('p3',-.45))<.3?2:1)*(k=='mert'&&Math.abs(z-E('p4',.1))<.01?.8:1);const m=q.hd.localToWorld(V(0,-.12,.27)),v=q.hd.localToWorld(V(0,-.42,1.1)).sub(m),re=q.hd.localToWorld(V(1,-.12,.27)).sub(m);for(let i=0;i<16;i++){const a=d-i*.045;if(a<0)continue;const f=1-Math.exp(-1.7*a),p=m.clone().addScaledVector(v,f*.55*(.7+.6*h(i+.3)));p.addScaledVector(re,(k=='mert'||k=='utku'?-1:1)*f*.42);p.x+=(h(i+.1)-.5)*.5*f*gross;p.y+=.1*a+(h(i+.2)-.5)*.3*f;const R=(.03+.16*f*gross*.8)*(.7+.6*h(i))*cl((3.2-a)/1.3);if(R>.004){const e=cam.rotation;RA.put(p,R,'#ffffff',[e.x,e.y,e.z])}}}}
 PK.end();WA.end();RA.end();
 const lv=t>at('x3',.8)&&t<at('p16')?mix(.02,.84,ss(0,3.6,t-at('x3',.8))):-1;see.visible=lv>0;see.position.y=lv+.012*Math.sin(t*3);ente.visible=lv>.2;ente.position.set(mix(1.6,-1.2,ss(0,3.6,t-at('x3',2.6))),lv+.02*Math.sin(t*5),NZ-1.02);ente.rotation.set(.08*Math.sin(t*4),-PI/2-.5+.3*Math.sin(t*2),0);
 eimer.visible=!huddle(t)&&t>at('p6')&&!ab;faust.visible=t>at('p8')&&t<at('p9');if(faust.visible){faust.position.copy(B.leonid.g.localToWorld(B.leonid.A[0].ha.clone())).add(V(0,.09,-.03));for(let i=0;i<0;i++);}rohr.visible=t>at('x3',.1)&&t<at('p15')}
// ---------- Kamera: harte Schnitte. n=Petzen sichtbar, l=Lehrer sichtbar, w=Wackeln
const nah=(k,o={})=>({p:[X[k]+(o.x||0),1.2,BZ-(o.d||1.72)],q:[X[k],1.17+(o.y||0),BZ],f:o.f||41,z:o.z??.1}),nn=(k,o={})=>({p:[NX[k]*.95,1.24,NZ-(o.d||1.75)],q:[NX[k],1.17,NZ],f:o.f||40,z:o.z??.12,n:1}),wB={p:[0,1.5,-4.0],q:[0,1.2,BZ],f:73,z:.35},zwei={p:[0,1.42,-4.2],q:[0,1.14,NZ],f:66,z:.2,n:1},te=(o={})=>({p:[.12,1.52,-3.45+(o.d||1.75)],q:[0,1.5,-3.45],f:o.f||42,z:.1,l:1}),seite={p:[-3.35,1.75,-1.0],q:[.2,1.05,-.55],f:88,z:0,n:1};
const SH=[[0,{...wB,z:.7}],[at('n2',-.06),{p:[2.0,1.24,.45],p2:[-1.75,1.24,.45],q:[2.0,1.15,BZ],q2:[-1.75,1.15,BZ],f:44}],[at('n3',-.06),{p:[0,1.75,1.0],q:[0,1.25,-3.4],f:60,z:.5,n:1,l:1}],[at('n3',1.0),zwei],[at('p1',-.06),nn('N')],[at('p2',-.06),nn('K')],[at('p3',-.06),nn('N',{d:1.4,f:38})],[E('p3',-.45),{...wB,z:.5}],[at('p4',-.05),nah('mert')],[at('p5',-.1),te()],[E('p5',-.75),{...wB,p:[0,1.4,-3.2],f:80}],[at('p6',-.06),nah('utku')],[at('p7',-.06),nah('viktor',{d:1.6})],[at('p8',-.06),nah('leonid',{d:1.95,x:-.18,f:44})],[at('p9',-.06),nah('finn')],[at('x1'),{...wB,p:[0,1.35,-3.0],f:82}],[at('x1',.75),{...zwei,w:.5}],[at('p10',-.05),nn('N')],[at('p11',-.06),nah('mert',{d:1.95,f:44})],[at('x2'),{...wB,p:[.2,1.25,-1.9],f:96,w:.4}],[at('x2',1.25),{...zwei,p:[0,1.38,-3.98],q:[0,1.22,NZ],w:1}],[at('x2',2.6),{...seite,w:.4}],[at('x2',3.6),{...nn('N',{d:1.6}),w:1}],[at('p12',-.02),nn('K')],[at('p13',-.06),te()],[at('p14',-.06),nah('utku',{d:1.6})],[at('x3'),{p:[.15,1.5,-.35],q:[1.1,1.32,BZ],f:60,z:.2,w:.5}],[at('x3',1.2),{...zwei,p:[0,1.38,-3.98],q:[0,1.22,NZ],w:1.6}],[at('x3',2.5),{...seite,w:.7}],[at('x3',3.5),{...zwei,w:1.2}],[at('p15',-.02),nn('N',{d:1.85,f:44})],[at('p16',-.06),{p:[1.75,1.35,-.45],q:[1.98,1.85,BZ],f:62,z:.35}],[at('p17',-.06),nah('finn')],[at('p18',-.06),nah('viktor',{d:1.45})],[at('x4'),{p:[1.4,1.5,-.9],q:[1.8,1.95,BZ],f:66,z:0}],[AB+.22,{...zwei,p:[0,1.5,-4.25],q:[0,1.4,NZ],f:70,z:.1}],[at('p19',-.05),{...zwei,f:59,z:.2}],[at('p20',-.06),te()],[E('p20',-1.0),{...wB,z:.3}],[at('p21',-.06),te({d:1.35,f:40})],[at('z0'),{...wB,z:.5}],[at('c1',-.06),nah('utku')],[at('c2',-.06),nah('finn')],[at('c3',-.06),nah('viktor',{d:1.5})],[at('c4',-.06),nah('mert')],[HU,{p:[0,.8,-2.0],q:[.03,1.36,.8],f:72,z:.12}],[at('c6',-.06),{p:[.25,1.22,-1.1],q:[1.05,1.46,.4],f:42,z:.08}],[at('c7',-.06),{p:[0,1.25,-.75],q:[0,1.5,.9],f:42,z:.15}],[at('q1'),{p:[0,.8,-1.75],q:[.03,1.32,.8],f:72,z:-.25}]];
function kamera(t){let i=SH.findIndex(a=>a[0]>t);i=(i<0?SH.length:i)-1;const[t0,c]=SH[i],e=SH[i+1]?.[0]??TL.dur,u=cl((t-t0)/(e-t0));const a=V(...c.p),b=V(...c.q);if(c.p2){a.lerp(V(...c.p2),ss(.05,.95,u));b.lerp(V(...c.q2),ss(.05,.95,u))}const d=b.clone().sub(a).normalize();a.addScaledVector(d,(c.z||0)*u);let w=(c.w||0)*.012;if(t>TT&&t<TT+.7)w=.07*(1-(t-TT)/.7);a.x+=w*Math.sin(t*61);a.y+=w*Math.sin(t*53+1);cam.position.copy(a);cam.fov=c.f;cam.updateProjectionMatrix();cam.lookAt(b);cam.rotateZ(.006*Math.sin(t*1.7)+w*.4*Math.sin(t*47));N.g.visible=K.g.visible=!!c.n&&!abend(t);T.g.visible=!!c.l&&!abend(t);return i}
// ---------- Schrift
const tx=(s,x,y,sz,c,o={})=>{g.font=`${o.w||900} ${sz}px Inter`;g.textAlign=o.a||'center';g.textBaseline='middle';g.lineJoin='round';if(o.st){g.lineWidth=o.st;g.strokeStyle=o.sc||'#0c0d12';g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)};
const pill=(x,y,w,hh,r_,c)=>{g.beginPath();g.roundRect(x,y,w,hh,r_);g.fillStyle=c;g.fill()};
const pop=(t,t0,d=.2)=>{const q=cl((t-t0)/d);return q<=0?0:q>=1?1:1+Math.sin(q*PI)*.14-(1-q)**3};
const an=(x,y,s,rot,f)=>{if(s<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);f();g.restore()};
const COL={E:'#ffffff',M:'#ffc933',L:'#ff7d70',U:'#c79bff',F:'#7fdcff',V:'#7df0a0',N:'#c9f07a',K:'#ffb3c8',T:'#ffa94d'};
const NAME={p1:['NORBERT','Petze Nr. 1','#5a9a2c'],p2:['DETLEF','Petze Nr. 2','#d42a3a'],p4:['MERT','','#c98a00'],p5:['HERR KRAUSE','','#7a5a3c'],p6:['UTKU','','#7a3fd0'],p7:['VIKTOR','','#1f9a4c'],p8:['LEONID','','#c8302b'],p9:['FINN','','#1488ab']};
const caps=[];for(const l of TL.lines){let c=[];l.words.forEach((w,i)=>{c.push(w);const nx=l.words[i+1],len=c.map(x=>x.w).join(' ').length;if(!nx||(/[.!?:]$/.test(w.w)&&!/\d\.$/.test(w.w)&&len>7)||len+nx.w.length>20){caps.push({s:c[0].s,e:nx?nx.s:l.e+.12,x:c.map(x=>x.w).join(' '),who:l.who,ws:c});c=[]}})}
const knall=(t,t0,d,s,y,c,sz=150,rot=-.06)=>{if(t>t0&&t<t0+d)an(540,y,pop(t,t0)*(1-ss(t0+d-.12,t0+d,t)),rot,()=>tx(s,0,0,sz,c,{st:sz*.16}))};
function hud(s,shot){const t=s.t;const v=g.createRadialGradient(540,960,700,540,960,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,abend(t)?'rgba(10,8,35,.55)':'rgba(30,15,0,.28)');g.fillStyle=v;g.fillRect(0,0,1080,1920);
 if(t<at('n2',-.06)){const k=1+.03*Math.sin(t*5);an(540,330,k,-.025,()=>{tx('DIE LETZTE REIHE',0,-70,104,'#fff',{st:22});tx('DIE KANACKS',0,66,142,'#ffd21f',{st:28})});an(540,520,1,0,()=>{pill(-245,-38,490,76,20,'#c4302b');tx('KLASSE 9a · TEIL 1',0,2,42,'#fff')})}
 if(t>at('n2',1.0)&&t<at('n3',-.06))an(540,330,pop(t,at('n2',1.0)),-.04,()=>{pill(-190,-85,380,170,34,'#c4302b');tx('ALLE 18',0,4,82,'#fff')});
 for(const k in NAME){const a=at(k,.05),e=Math.min(E(k),a+(k=='p5'?1.45:1.9));if(t>a&&t<e){const[n,u,c]=NAME[k];g.font='900 78px Inter';const w=g.measureText(n).width+80;an(540,300,pop(t,a),-.035,()=>{pill(-w/2,-62,w,124,26,c);tx(n,0,4,78,'#fff');if(u)tx(u,0,104,46,'#ffe14d',{st:12})})}}
 {const w=P.p9.words;['3','2','1'].forEach((z,i)=>{const a=w[i].s,e=w[i+1].s;if(t>=a&&t<e)an(540,560-0,pop(t,a,.14),0,()=>0),an(860,560,pop(t,a,.14),.08,()=>tx(z,0,0,260,'#ffd21f',{st:40}))})}
 knall(t,E('p3',-.35),.85,'NEBEL?!',400,'#ffffff');knall(t,at('x1',.05),.7,'FEUER!',380,'#ff5a3c',190);knall(t,at('x1',1.0),1.6,'KLATSCH!',400,'#ffffff',150,.05);knall(t,at('x2',.1),1.1,'WASSER MARSCH!',380,'#8fe0ff',108);knall(t,at('x2',2.7),.85,'PSSSCHHH!',380,'#8fe0ff',150,.05);knall(t,at('x3',.15),1.0,'VOLLE POWER!',360,'#ffd21f',126);knall(t,at('x3',1.35),1.1,'PLATSCH!',360,'#8fe0ff',170,.05);knall(t,at('p16',.35),1.9,'DER ENDGEGNER',300,'#ffd21f',112);knall(t,TT,1.5,'BÄÄÄM!!!',420,'#ff5a3c',180);
 if(t>TT&&t<TT+.16){g.fillStyle=`rgba(255,255,255,${.9*(1-(t-TT)/.16)})`;g.fillRect(0,0,1080,1920)}
 {const a=E('p20',-.9);if(t>a&&t<at('p21',-.06))['leonid','utku','mert','finn','viktor'].forEach((k,i)=>{const p=V(X[k],1.95+(i%2)*.28,BZ).project(cam);an((p.x+1)*540,(1-p.y)*960,pop(t,a+i*.09,.14),-.12+i*.05,()=>{pill(-84,-36,168,72,12,'#fff');g.lineWidth=7;g.strokeStyle='#d8121f';g.strokeRect(-74,-27,148,54);tx('TADEL',0,2,38,'#d8121f')})})}
 if(t>=at('z0')&&t<at('c1',-.06)){an(540,330,pop(t,at('z0',.1)),-.03,()=>{pill(-150,-150,300,90,20,'#14151c');tx('15:30',0,-103,60,'#ff6b60');tx('NACHSITZEN',0,30,150,'#ffd21f',{st:28})})}
 if(t>at('c5')&&t<at('c6',-.06))knall(t,at('c5',.4),2,'DER PLAN ...',330,'#ffd21f',140);
 const c=caps.find(c=>t>=c.s&&t<c.e);if(c){g.font='900 70px Inter';const L=c.ws,sp=g.measureText(' ').width,W_=L.map(w=>g.measureText(w.w).width),tot=W_.reduce((a,b)=>a+b,0)+sp*(L.length-1),k=Math.min(1.14,980/tot);an(540,1345,mix(.88,1,cl((t-c.s)/.08))*k,0,()=>{let x=-tot/2;L.forEach((w,i)=>{const on=t>=w.s-.03,b=/^(lan|bruder|digga)/i.test(w.w);tx(w.w,x,0,70,on?(b&&c.who!='E'?'#ffffff':b?'#ffd21f':COL[c.who]):'#c9c9d2',{st:17,a:'left'});x+=W_[i]+sp})})}
 const q=at('q1');if(t>=q){g.fillStyle=`rgba(12,10,30,${.35*ss(0,.3,t-q)})`;g.fillRect(0,0,1080,1920);an(540,390,pop(t,q+.05),-.03,()=>tx('TEIL 2',0,0,230,'#ffd21f',{st:40}));an(540,590,pop(t,q+.6),0,()=>tx('Was ist der Plan, lan?',0,0,72,'#fff',{st:18}));an(540,1330,pop(t,q+1.1),0,()=>{pill(-440,-62,880,124,40,'#fe2c55');tx('Schreib’s in die Kommentare!',0,3,56,'#fff')})}}
window.render=f=>{const t=f/30,s={t,env:TL.env[f]||0},ab=abend(t);
 hemi.intensity=ab?.85:1.05;hemi.color.set(ab?'#8f8fd0':'#eaf4ff');sun.color.set(ab?'#ffa65c':'#fff0d6');sun.intensity=ab?1.5:2.1;sun.position.set(ab?5:3,ab?4.2:8,ab?-3.5:-5);sc.environmentIntensity=ab?.45:.7;tm.map=ab?T2.t:T1.t;z1.rotation.z=-(ab?15.5:10.3)/12*2*PI;z2.rotation.z=-(ab?.5:.3)*2*PI;
 for(const k in X)boy(k,s);nerd('N',N,s);nerd('K',K,s);lehrer(s);const i=kamera(t);teilchen(s);r.render(sc,cam);g.globalAlpha=1;g.drawImage(gl,0,0,1080,1920);hud(s,i);return out};
window.info=()=>r.info.render;
window.shots=SH.map(([a],i)=>['S'+i,a,SH[i+1]?.[0]??TL.dur]);
