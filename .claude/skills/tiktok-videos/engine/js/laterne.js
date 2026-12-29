import * as W from './world.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
const {THREE,V,h,cl,mix,ss,mat,mesh,box,cyl,sph,label,person,walk}=W;
const TL=window.TL,RW=window.RW||1080,RH=RW*16/9,gl=document.createElement('canvas');
const r=new THREE.WebGLRenderer({canvas:gl,antialias:false,preserveDrawingBuffer:true});r.setSize(RW,RH,false);r.outputColorSpace=THREE.SRGBColorSpace;
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(74,9/16,.05,60);sc.add(cam);sc.background=new THREE.Color('#56679c');
const hemi=new THREE.HemisphereLight('#ffffff','#c9c6d0',2.1);sc.add(hemi);const sun=new THREE.DirectionalLight('#fff',1.25);sun.position.set(3,8,6);sc.add(sun);
const out=document.createElement('canvas');out.width=1080;out.height=1920;document.body.append(out);const g=out.getContext('2d');
const P=Object.fromEntries(TL.lines.map(l=>[l.id,l]));
const ct=(w,hh,f)=>{const c=document.createElement('canvas');c.width=w;c.height=hh;const x=c.getContext('2d');f(x,w,hh);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return{t,x,c,f}};
const face=(q,p)=>Math.atan2(p.x-q[0],p.z-q[2]);
const sign_=0;

// ---------- Klassenzimmer. Du sitzt bei (0,0), Blick nach -z
const S=new THREE.Group();sc.add(S);
const sign=(t,w,hh,bg,fg,p,rot)=>{const c=ct(1024,Math.round(1024*hh/w),(x,a,b)=>{x.fillStyle=bg;x.fillRect(0,0,a,b);let fs=b*.62;x.font=`900 ${fs}px Inter`;fs*=Math.min(1,a*.88/x.measureText(t).width);x.font=`900 ${fs}px Inter`;x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.fillText(t,a/2,b*.54)});box(w+.06,hh+.06,.05,mat(bg),p,S,0,rot);const m=mesh(new THREE.PlaneGeometry(w,hh),new THREE.MeshBasicMaterial({map:c.t}),p,S,rot);m.translateZ(.032);return m};

const fl=ct(512,512,x=>{x.fillStyle='#d9b184';x.fillRect(0,0,512,512);for(let i=0;i<8;i++){x.fillStyle=['#d2a877','#dfb98d','#cda06c'][i%3];x.fillRect(0,i*64,512,60);x.fillStyle='#a87d50';x.fillRect((i*173)%512,i*64,4,60)}});fl.t.wrapS=fl.t.wrapT=THREE.RepeatWrapping;fl.t.repeat.set(3,3);
mesh(new THREE.PlaneGeometry(7,9),new THREE.MeshLambertMaterial({map:fl.t}),[0,0,-.9],S,[-Math.PI/2,0,0]);mesh(new THREE.PlaneGeometry(7,9),mat('#f4f1ea'),[0,3.1,-.9],S,[Math.PI/2,0,0]);
const wl=mat('#f0e2bd');box(6.6,3.1,.2,wl,[0,1.55,-4.7],S,0);box(.2,3.1,9,wl,[3.3,1.55,-.9],S,0);box(6.6,3.1,.2,wl,[0,1.55,3.5],S,0);
box(.2,.95,9,wl,[-3.2,.475,-.9],S,0);box(.2,.55,9,wl,[-3.2,2.83,-.9],S,0);for(const z of[-4.6,-2.75,-.55,1.65,3.4])box(.2,1.7,z<-4||z>3?.5:.28,wl,[-3.2,1.75,z],S,0);box(.34,.06,9,mat('#ffffff'),[-3.12,.97,-.9],S,.01);
for(const z of[-3.6,-1.65,.55,2.5]){box(.06,1.62,.05,mat('#ffffff'),[-3.2,1.76,z],S,0);box(.06,.05,1.9,mat('#ffffff'),[-3.2,2.05,z],S,0)}
box(6.4,.12,.03,mat('#4f8f6b'),[0,1.0,-4.59],S,0);
mesh(new THREE.PlaneGeometry(26,30),mat('#5b7560'),[-16.4,-.02,0],S,[-Math.PI/2,0,0]);W.tree(-7.6,-4.2,S,1.05);W.tree(-8.6,2.4,S,1.2);box(.2,1.0,24,mat('#c98a5a'),[-11,.5,0],S,0);
for(const z of[-3,-.6,1.8])for(const x of[-1.4,1.4])mesh(new THREE.BoxGeometry(1.3,.04,.32),new THREE.MeshBasicMaterial({color:'#ffffff'}),[x,3.07,z],S);
const bd=ct(1400,640,x=>{x.fillStyle='#24604a';x.fillRect(0,0,1400,640);x.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<9;i++)x.fillRect(h(i)*1100,h(i+.4)*560,300,40);x.fillStyle='#f6f6ee';x.textAlign='left';x.font='800 92px Inter';x.fillText('Deutsch  10a',60,120);x.font='800 78px Inter';x.fillText('Aufsatz:',60,280);x.fillText('„Ein normaler Tag“',60,400);x.font='800 60px Inter';x.fillStyle='#ffe37a';x.fillText('Viel Erfolg!',60,560)});
box(2.9,1.42,.06,mat('#b07a45'),[-.5,1.88,-4.57],S,.01);mesh(new THREE.PlaneGeometry(2.76,1.28),new THREE.MeshBasicMaterial({map:bd.t}),[-.5,1.88,-4.535],S);box(2.7,.05,.12,mat('#b07a45'),[-.5,1.17,-4.5],S,0);
// Tür
const dG=new THREE.Group();dG.position.set(2.72,0,-4.55);S.add(dG);box(1.02,2.22,.06,mat('#ffffff'),[2.25,1.11,-4.59],S,0);box(.88,2.1,.05,mat('#2a2d38'),[2.25,1.05,-4.575],S,0);box(.9,2.1,.06,mat('#4d8f9e'),[-.46,1.05,0],dG,.01);box(.3,.5,.07,mat('#cfe9ee'),[-.46,1.55,0],dG,.01);sph(.04,mat('#d9dde2'),[-.82,1.0,.06],dG);sign('10a',.34,.2,'#ffffff','#2a2d38',[2.25,2.42,-4.58]);
// Tische
const wood=mat('#e3bd86'),leg=mat('#7d8894');function tisch(x,z){box(1.05,.05,.52,wood,[x,.72,z],S,.015);for(const a of[-1,1])for(const b of[-1,1])cyl(.018,.018,.7,leg,[x+a*.46,.35,z+b*.2],S)}
function stuhl(x,z){box(.4,.04,.4,mat('#3f7fc4'),[x,.43,z],S,.015);box(.4,.3,.04,mat('#3f7fc4'),[x,.74,z+.21],S,.015);for(const a of[-1,1])for(const b of[-1,1])cyl(.014,.014,.42,leg,[x+a*.17,.21,z+b*.17],S)}
const SEAT={I:[-1.3,-.15],A:[1.3,-.15],L:[-.8,-1.65],G1:[1.45,-1.85]};tisch(0,-.52);for(const k in SEAT){tisch(SEAT[k][0],SEAT[k][1]-.5);stuhl(...SEAT[k])}
box(1.5,.78,.6,mat('#b98a56'),[-1.75,.39,-3.55],S,.02);box(.3,.05,.22,mat('#c0392b'),[-1.6,.81,-3.5],S,0);box(.28,.05,.2,mat('#2f6fe0'),[-1.6,.86,-3.5],S,0,[0,.2,0]);sph(.05,mat('#e53935'),[-2.05,.84,-3.45],S);
for(const k of['I','A','L']){box(.22,.015,.3,mat({I:'#a24bd0',A:'#2f7be0',L:'#f2b632'}[k]),[SEAT[k][0]-.15,.755,SEAT[k][1]-.5],S,0,[0,.15,0])}
// dein Heft
const heftT=ct(620,840,x=>{x.fillStyle='#fffef8';x.fillRect(0,0,620,840);x.fillStyle='#17181c';x.textAlign='left';x.font='900 58px Inter';x.fillText('Aufsatz – 10a',50,100);x.font='800 40px Inter';x.fillText('Name: Jonas Keller',50,170);x.strokeStyle='#9db4d8';x.lineWidth=4;for(let i=0;i<11;i++){x.beginPath();x.moveTo(50,250+i*50);x.lineTo(570,250+i*50);x.stroke()}x.fillStyle='#2b4a9a';x.font='700 34px Inter';['Es war ein ganz','normaler Montag, bis'].forEach((q,i)=>x.fillText(q,56,242+i*50))});
box(.27,.014,.36,mat('#ffffff'),[0,.753,-.5],S,0);mesh(new THREE.PlaneGeometry(.26,.35),new THREE.MeshBasicMaterial({map:heftT.t}),[0,.7625,-.5],S,[-Math.PI/2,0,0]);cyl(.008,.008,.17,mat('#f2b632'),[.21,.756,-.47],S,[Math.PI/2,0,.4]);
const skin=mat('#f3c9a5'),slv=mat('#8b93a5');
function hand(sd,thing){const q=new THREE.Group();cam.add(q);cyl(.052,.085,.62,slv,[sd*.09,-.33,.2],q,[-.55,0,sd*.22]);box(.1,.115,.05,skin,[0,0,0],q,.022);for(let i=0;i<4;i++)mesh(new THREE.CapsuleGeometry(.0135,.05,5,12),skin,[-sd*.052,.04-i*.028,.018],q,[0,0,Math.PI/2]);mesh(new THREE.CapsuleGeometry(.0155,.055,5,12),skin,[sd*.05,.055,.018],q,[0,0,sd*.35]);if(thing){thing.position.set(-sd*.005,.13,-.012+.0);q.add(thing)}q.visible=false;return q}

// Figuren
const L=person({hair:'#7a4a24',brow:'#5b3517',shirt:'#f2b632',pants:'#3b4a7a',skin:'#f1c7a8',cap:'#1fa67a'}),G1=person({hair:'#c98a3a',shirt:'#57a86a',pants:'#33363f',mullet:1});
const K=person({hair:'#2e211a',brow:'#1d1410',shirt:'#2f9e8f',pants:'#33363f',skin:'#cf9a70',curly:1});
const T=person({hair:'#8a3f2a',brow:'#6b2f1f',shirt:'#a2456b',pants:'#3a3346',skin:'#f0c4a4',bun:1,glasses:1,shoes:'#3a2a20'});
const N=person({hair:'#7a7d88',brow:'#5c5f69',shirt:'#3d5a80',pants:'#2b3a52',skin:'#e6b896',stache:1,cap:'#2b3a52',fat:1.14,shoes:'#23252a'});box(.34,.1,.03,mat('#ffd23d'),[0,.3,.19],N.up,.01);{const q=new THREE.Group();q.position.set(.2,.02,.17);N.up.add(q);mesh(new THREE.TorusGeometry(.05,.01,8,24),mat('#d9dde2'),[0,0,0],q);for(let i=0;i<4;i++)box(.018,.1,.012,mat('#d9b84a'),[(i-1.5)*.025,-.09,0],q,.004,[0,0,(i-1.5)*.2])}
for(const q of[L,G1,K,T,N]){sc.add(q.g);q.hd.scale.setScalar(.8);q.hd.position.y=.78}
// Der Laternenmann: Umhang, glattes Gesicht ohne Augen und Mund
const Y=new THREE.Group();sc.add(Y);cyl(.2,.46,1.35,mat('#33514d'),[0,.68,0],Y);sph(.25,mat('#33514d'),[0,1.3,0],Y,[1.15,.6,.9]);const yK=new THREE.Group();yK.position.set(0,1.6,0);Y.add(yK);sph(.27,mat('#2a4440'),[0,.02,-.05],yK,[1,1.12,1]);mesh(new THREE.ConeGeometry(.16,.34,24),mat('#2a4440'),[0,.28,-.14],yK,[-.55,0,0]);const yG=sph(.2,mat('#f1ede2'),[0,-.01,.09],yK,[.92,1.1,.95]);
const yA=new THREE.Group();yA.position.set(.24,1.28,.05);Y.add(yA);cyl(.07,.11,.55,mat('#33514d'),[0,-.24,.0],yA);const LT=new THREE.Group();Y.add(LT);cyl(.012,.012,.12,mat('#23252a'),[0,.2,0],LT);cyl(.11,.13,.04,mat('#23252a'),[0,.13,0],LT);cyl(.12,.12,.04,mat('#23252a'),[0,-.13,0],LT);const glut=new THREE.MeshBasicMaterial({color:'#ffd98a'});cyl(.085,.085,.22,glut,[0,0,0],LT);for(let i=0;i<4;i++){const a=i*Math.PI/2+.78;cyl(.009,.009,.24,mat('#23252a'),[Math.cos(a)*.095,0,Math.sin(a)*.095],LT)}
const hof=ct(256,256,x=>{const q=x.createRadialGradient(128,128,6,128,128,126);q.addColorStop(0,'rgba(255,214,130,.85)');q.addColorStop(.35,'rgba(255,180,80,.28)');q.addColorStop(1,'rgba(255,170,70,0)');x.fillStyle=q;x.fillRect(0,0,256,256)});const schein=new THREE.Sprite(new THREE.SpriteMaterial({map:hof.t,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));schein.scale.setScalar(.95);LT.add(schein);const lampe=new THREE.PointLight('#ffb85a',1.1,2.2,1.4);lampe.position.set(0,.1,.35);LT.add(lampe);
// Schulgebäude gegenüber, Laternenpfahl, Bänke
box(1,7,26,mat('#6d6a86'),[-15.5,3.5,-1],S,0);for(let i=0;i<9;i++)for(let j=0;j<3;j++)box(.1,1.1,1.5,mat(h(i*3+j)>.8?'#ffdf9a':'#39436b'),[-14.98,1.6+j*2,-12+i*2.7],S,0);mesh(new THREE.TorusGeometry(1.5,.05,8,50),mat('#e8e8f0'),[-6.6,.0,-3.3],S,[Math.PI/2,0,0]).scale.z=.1;
// Handy
const hT=ct(420,860,x=>{x.fillStyle='#d3202a';x.fillRect(0,0,420,860);x.fillStyle='#fff';x.textAlign='center';x.beginPath();x.moveTo(210,130);x.lineTo(320,320);x.lineTo(100,320);x.closePath();x.fill();x.fillStyle='#d3202a';x.font='900 130px Inter';x.fillText('!',210,300);x.fillStyle='#fff';x.font='900 58px Inter';x.fillText('NICHT AUS',210,430);x.fillText('DEM FENSTER',210,500);x.fillText('SCHAUEN',210,570);x.font='900 92px Inter';x.fillText('9 · 4 · 1',210,740)});
const handy=new THREE.Group();sc.add(handy);box(.13,.255,.014,mat('#17181c'),[0,0,0],handy,.006);{const m=new THREE.Mesh(new THREE.PlaneGeometry(.118,.242),new THREE.MeshBasicMaterial({map:hT.t}));m.position.z=.008;handy.add(m)}
// Lautsprecher über der Tafel
box(.62,.34,.16,mat('#d9dce4'),[.72,2.76,-4.5],S,.03);for(let i=0;i<5;i++)box(.5,.022,.02,mat('#5b606e'),[.72,2.67+i*.045,-4.41],S,0);
const hS=hand(-1),hS2=hand(1);
// Alles auf Comic-Material umstellen
const grad=new THREE.DataTexture(new Uint8Array([196,196,196,255,255,255,255,255]),2,1,THREE.RGBAFormat);grad.minFilter=grad.magFilter=THREE.NearestFilter;grad.needsUpdate=true;const cv=new Map();
const toon=m=>{if(!m.isMeshStandardMaterial)return m;if(!cv.has(m))cv.set(m,new THREE.MeshToonMaterial({color:m.color.clone().multiplyScalar(.8),map:m.map,gradientMap:grad,side:m.side}));return cv.get(m)};
sc.traverse(o=>{if(o.isMesh)o.material=Array.isArray(o.material)?o.material.map(toon):toon(o.material)});
// ---------- Kontur + Fischauge
const opt={samples:4};const tC=new THREE.WebGLRenderTarget(RW*1.25|0,RH*1.25|0,opt);tC.texture.colorSpace=THREE.NoColorSpace;const tN=new THREE.WebGLRenderTarget(RW*1.25|0,RH*1.25|0,{minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthTexture:new THREE.DepthTexture(RW*1.25|0,RH*1.25|0,THREE.FloatType)});const nm=new THREE.MeshNormalMaterial({side:2});
const Q=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);const qm=new THREE.ShaderMaterial({uniforms:{c:{value:tC.texture},n:{value:tN.texture},d:{value:tN.depthTexture},px:{value:new THREE.Vector2(1/1080,1/1920)},k:{value:.2},w:{value:0},near:{value:.05},far:{value:60}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform sampler2D c,n,d;uniform vec2 px;uniform float k,w,near,far;
float Z(vec2 u){float z=texture2D(d,u).x;return near*far/(far-z*(far-near));}
void main(){vec2 p=(v-.5)*vec2(.5625,1.);float r2=dot(p,p);p*=(1.+k*r2*2.2)/(1.+k*.42);vec2 u=p/vec2(.5625,1.)+.5;vec3 col=texture2D(c,u).rgb;
vec2 j=u+vec2(sin(u.y*95.+w)+sin(u.y*37.-w*2.),sin(u.x*88.+w*3.)+sin(u.x*41.+w))*px*.75;float z=Z(j),e=0.;vec3 a=texture2D(n,j).xyz;
for(int i=0;i<8;i++){float t=float(i)*.7854;vec2 q=j+vec2(cos(t),sin(t))*px*2.3;float zz=Z(q);e=max(e,smoothstep(.035,.08,abs(zz-z)/min(z,zz)));e=max(e,smoothstep(.35,.7,distance(texture2D(n,q).xyz,a)));}
e*=1.-smoothstep(9.,30.,z)*.5;gl_FragColor=vec4(mix(col,vec3(.03,.03,.05),e),1.);gl_FragColor=linearToOutputTexel(gl_FragColor);}`});
const qq=new THREE.Mesh(new THREE.PlaneGeometry(2,2),qm);Q.add(qq);
// ---------- Kamerafahrt
const at=(id,o=0)=>P[id].s+o,E=(id,o=0)=>P[id].e+o;const AUS=at('l5',1.5);
const e0=[0,1.34,.28],c0=[-.62,.98,.28],c1=[-1.5,1.42,-.55],lK=[1.3,1.22,-.2],lT=[.1,1.42,-3.2],lS=[.72,2.5,-4.4],lC=[.42,.95,-1.35],lC2=[-.74,.93,-1.35],lD=[1.9,1.4,-4.3],lY=[-6.6,1.18,-2.4],lN=[1.35,1.42,-3.5],lB=[-.9,.0,-.35],nN=[.24,1.3,-1.0];
const KF=[[0,e0,[.1,1.0,-2.4]],[.35,e0,lK],[E('l1',.05),e0,lK],[at('l2',-.05),e0,[1.0,1.2,-.22]],[E('l2',.1),e0,[1.0,1.2,-.22]],[at('l3',.25),e0,lT],[E('l3',.25),e0,lT],[at('l4',-.75),e0,lS],[at('l4',1.6),e0,lS],[at('l4',2.1),e0,lT],[AUS,e0,lT],[AUS+.35,e0,[.3,1.3,-3]],[AUS+1.0,c0,lC],[E('l6',.05),c0,lC],[at('l7',.25),c0,[.35,1.12,-3.0]],[E('l7',.1),c0,[.35,1.12,-3.0]],[at('l8',-.1),c1,lY],[E('l8',.35),c1,lY],[E('l8',.7),c1,lY],[E('l8',1.5),c1,[-6.55,1.52,-2.4]],[E('l8',1.8),c1,[-6.55,1.52,-2.4]],[at('l9',-.35),c0,lD],[E('l9',.1),c0,lN],[at('l10',.2),c0,lC2],[E('l10',.05),c0,lC2],[at('l11',.25),c0,lN],[E('l11',.2),c0,lN],[at('l12',-.8),c0,lS],[E('l12',.1),c0,lS],[at('l13',.15),c0,lC2],[E('l13',.05),c0,lC2],[at('l14',.7),c0,lS],[at('l14',1.9),c0,[.2,1.3,-3.2]],[at('l14',3.1),c0,lB],[E('l15',.1),c0,lB],[at('l16',.25),c0,lC2],[E('l17',.05),c0,lC2],[at('l18',.2),c0,nN],[E('l18',.2),c0,nN],[at('l19',.5),c0,lS],[E('l19',.1),c0,lS],[at('l20',.15),c0,[-.74,.95,-1.35]],[E('l20',.1),c0,[-.74,.95,-1.35]],[at('l21',.2),c0,nN],[TL.dur,[-.6,1.0,.2],[.24,1.26,-1.0]]];
const ZF=[[0,74],[.35,66],[E('l1'),60],[at('l2',-.02),32],[E('l2',.1),26],[at('l3',.25),50],[E('l3',.3),44],[at('l4',-.7),46],[at('l4',1.6),36],[at('l4',2.1),42],[AUS-.3,34],[AUS+.6,72],[E('l6'),58],[at('l7',.25),46],[E('l7',.1),36],[at('l8',-.1),66],[E('l8'),58],[E('l8',.5),24],[E('l8',1.8),12],[at('l9',-.35),66],[E('l9'),48],[at('l10',.2),62],[E('l10'),56],[at('l11',.25),46],[E('l11',.2),32],[at('l12',-.8),52],[E('l12'),32],[at('l13',.15),58],[E('l13'),42],[at('l14',.7),52],[at('l14',2),44],[at('l14',3.1),64],[E('l15'),46],[at('l16',.25),56],[E('l17'),44],[at('l18',.2),70],[E('l18'),62],[at('l19',.5),52],[E('l19'),32],[at('l20',.15),62],[E('l20'),54],[at('l21',.2),52],[E('l21',.4),42],[at('l22',.3),62],[E('l22'),50],[TL.dur,46]];
const zoom=t=>{let i=ZF.findIndex(k=>k[0]>t);if(i<0)i=ZF.length-1;const a=ZF[Math.max(0,i-1)],b=ZF[i];return mix(a[1],b[1],ss(0,1,(t-a[0])/Math.max(.001,b[0]-a[0])))};
const talk=(who,s)=>{const l=TL.lines.find(l=>s.t>=l.s&&s.t<l.e);return l&&l.who==who?cl(s.env*1.15):0};
const flach=[];sc.traverse(o=>{if(o.isMesh&&o.material.isMeshBasicMaterial&&o.material!==glut&&!handy.getObjectById(o.id))flach.push([o.material,o.material.color.clone()])});const NB=new THREE.Color('#3b4486'),TAG=new THREE.Color('#56679c'),NACHT=new THREE.Color('#262f66');
let blurP=0;
function world(s){const t=s.t;let i=KF.findIndex(k=>k[0]>t);if(i<0)i=KF.length-1;const a=KF[Math.max(0,i-1)],b=KF[i],u=ss(0,1,(t-a[0])/Math.max(.001,b[0]-a[0]));const p=V(...a[1]).lerp(V(...b[1]),u),sp=V(...a[1]).distanceTo(V(...b[1]))/Math.max(.1,b[0]-a[0]);
 const da=V(...a[2]).sub(V(...a[1])),db=V(...b[2]).sub(V(...b[1]));const ya=Math.atan2(da.x,da.z);let yb=Math.atan2(db.x,db.z);while(yb-ya>Math.PI)yb-=2*Math.PI;while(ya-yb>Math.PI)yb+=2*Math.PI;const pa=Math.atan2(da.y,Math.hypot(da.x,da.z)),pb=Math.atan2(db.y,Math.hypot(db.x,db.z)),y=mix(ya,yb,u),pi=mix(pa,pb,u);
 const bob=cl(sp-.3),dk=t>AUS,fl_=dk?0:t>AUS-.5?(h(Math.floor(t*22))>.55?.5:0):0;p.y+=Math.abs(Math.sin(t*7.5))*.04*bob+.006*Math.sin(t*1.7);const nerv=dk?.0035:0;cam.position.copy(p);cam.lookAt(p.clone().add(V(Math.sin(y)*Math.cos(pi),Math.sin(pi)+nerv*Math.sin(t*19)*zoom(t)/60,Math.cos(y)*Math.cos(pi))));cam.fov=zoom(t);cam.updateProjectionMatrix();
 const sw=ss(at('l14',1),at('l14',3),t)*(1-ss(E('l17'),at('l18'),t));cam.rotateZ(.012*Math.sin(t*3.7)*bob+.004*Math.sin(t*1.1)+sw*.07*Math.sin(t*1.6));blurP=sw*(5+3*Math.sin(t*2.3));
 // Licht
 const q_=dk?1:fl_;hemi.color.set('#ffffff').lerp(new THREE.Color('#7f8be0'),q_);hemi.groundColor.set('#c9c6d0').lerp(new THREE.Color('#4a4f9a'),q_);hemi.intensity=mix(2.1,1.05,q_);sun.intensity=mix(1.1,.22,q_);sun.color.set('#fff').lerp(new THREE.Color('#8fa0ff'),q_);flach.forEach(([m,c])=>m.color.copy(c).lerp(NB.clone().multiply(c),q_*.92));sc.background.copy(TAG).lerp(NACHT,q_);
 const mK=talk('K',s),mT=talk('T',s),mN=talk('N',s),bl=o=>(t*.36+o)%1<.03?1:0;
 // Mitschüler
 const sitz=(q,k,o)=>{const[x,z]=SEAT[k];dk&&t>AUS+.5?q.pose({pos:[k=='L'?2.4:x+.1,0,k=='L'?1.6:z+.55],ry:Math.PI+.3,hip:-.5,fl:[-.14,0,.3],fr:[.14,0,.05],hl:[-.14,.98,.2],hr:[.14,.98,.2],lean:.3}):q.pose({pos:[x,0,z],ry:t>at('l3')?Math.PI:Math.PI,hip:-.36,fl:[-.12,0,.36],fr:[.12,0,.36],hl:[-.2,.84,.34],hr:[.2,.84,.34],...o})};sitz(L,'L');sitz(G1,'G1');
 // Can
 {const duck=ss(AUS+.35,AUS+.95,t);if(duck<.5)K.pose({pos:[1.3,0,-.15],ry:t<at('l3')?face([1.3,0,-.15],p):Math.PI+.2,hip:-.36,fl:[-.12,0,.36],fr:[.12,0,.36],mouth:mK,brow:.9,lid:.12,smile:-.3,blink:bl(.1),hr:t<at('l3',.3)?[.36,1.16,.36]:[.2,.84,.34],hl:[-.2,.86,.34],head:[.04*Math.sin(t*9)*mK,0,.05]});
 else{const weg=t>E('l8',.6)?1:0,pz=[weg?-.76:.42,0,-1.35];K.pose({pos:pz,ry:t>at('l10',-.1)&&t<E('l11')||t>at('l20')&&t<at('l21')?face(pz,{x:.5,z:-.2}):face(pz,p),hip:-.42,fl:[-.14,0,.32],fr:[.14,0,-.06],mouth:mK,brow:1.2,lid:.05,eye:1.12,smile:-.7,blink:bl(.1),hl:t>at('l18')&&t<at('l20')?[-.24,1.12,.05]:[-.16,.86,.3],hr:t>at('l18')&&t<at('l20')?[.24,1.12,.05]:t<at('l8')||t>at('l13',-.3)&&t<at('l14')?[.06,.98,.32]:[.18,.82,.32],head:[.05*Math.sin(t*8)*mK,0,.04]})}
 handy.visible=t<at('l3',.4);if(handy.visible){handy.position.copy(K.g.localToWorld(K.A[1].ha.clone())).add(V(-.02,.165,.0));handy.lookAt(p);handy.rotateZ(.03*Math.sin(t*31))}}
 {const w=ss(at('l2',-.1),at('l2',.12),t)*(1-ss(E('l2',.05),E('l2',.35),t));if(w>0&&handy.visible){const d=cam.getWorldDirection(V(0,0,0)).multiplyScalar(1).add(cam.position);cam.lookAt(d.lerp(handy.position.clone().sub(cam.position).normalize().add(cam.position),w));cam.fov=mix(cam.fov,38,w);cam.updateProjectionMatrix()}}
 // Lehrerin
 {const pz=[.1,0,-3.25],g_=ss(AUS+.5,AUS+1.1,t);T.pose({pos:[mix(.1,.35,g_),0,-3.25],hip:-.42*g_,fl:[-.13,0,.3*g_],fr:[.13,0,0],ry:t>at('l4',-.7)&&t<at('l5',-.1)?face(pz,{x:.72,z:-6})*.0+.5:face(pz,p),mouth:mT,blink:bl(.5),brow:t>at('l4')?1.2:.1,angry:t>at('l3')&&t<at('l4',-.8)?1:0,lid:t>at('l4')?.04:.3,eye:t>at('l4')?1.15:1,smile:-.7,hl:t>at('l5',-.1)&&t<AUS?[-.45,1.25,.35]:[-.3,.82,.12],hr:t>at('l3',-.1)&&t<E('l3',.4)?[.16,1.3,.55]:t>at('l5',-.1)&&t<AUS?[.45,1.25,.35]:t>at('l7',-.1)&&t<at('l8')?[.08,1.02,.3]:[.3,.82,.12],head:[.05*Math.sin(t*8)*mT,0,0]})}
 // Hausmeister
 {const d0=at('l9',-.7);dG.rotation.y=-1.5*ss(0,.4,t-d0)*(1-ss(E('l9',.5),E('l9',.9),t));N.g.visible=t>d0-.05;const a_=[2.25,-5.1],b_=[1.3,-3.5],c_=[.3,-1.0],q=ss(0,1.1,t-d0-.1),w=ss(0,1,(t-E('l17',.0))/.55),mv=q>0&&q<1||w>0&&w<1,pz=[mix(mix(a_[0],b_[0],q),c_[0],w),0,mix(mix(a_[1],b_[1],q),c_[1],w)];const nah=t>at('l18');
 N.pose({pos:pz,ry:mv&&!nah?Math.atan2(b_[0]-a_[0],b_[1]-a_[1]):t>at('l19',.2)&&t<at('l20')?face(pz,p)-.5:t>at('l20')&&t<at('l21')?face(pz,{x:-.76,z:-1.35}):face(pz,p),hip:nah?-.24:0,mouth:mN,blink:bl(.7),angry:nah&&t<at('l19')?.6:.2,brow:.6,lid:.12,smile:-.6,...(mv?walk(t,2.2,.28):{fl:[-.14,0,nah?.22:0],fr:[.14,0,nah?-.12:0]}),...(nah?{hip:-.24}:{}),hl:t>at('l18',-.1)&&t<E('l18',.4)?[-.24,1.28,.5]:[-.34,.72,.12],hr:t>at('l9',-.1)&&t<E('l9',.2)?[.42,1.3,.4]:t>at('l18',-.1)&&t<E('l18',.4)?[.24,1.28,.5]:t>at('l22',.2)?[.1,1.0,mix(.3,.62,ss(0,.8,t-at('l22',.2)))]:[.34,.72,.12],head:[.04*Math.sin(t*8)*mN,0,.03]})}
 // Laternenmann
 {const pz=[-6.6,0,-2.4];Y.visible=dk;Y.position.set(...pz);Y.rotation.y=face(pz,p);const hb=ss(E('l8',.5),E('l8',1.4),t);yK.rotation.set(mix(.5,-.08,hb),0,.22*hb);yA.rotation.set(mix(-.5,-1.7,hb),0,.1);LT.position.set(.3,mix(.82,1.18,hb),mix(.36,.55,hb));LT.rotation.z=.12*Math.sin(t*2.6);lampe.intensity=1.1+.25*Math.sin(t*17)*Math.sin(t*7)}
 // Eigene Hände
 for(const[o,sd]of[[hS,-1],[hS2,1]]){const ohr=ss(at('l18',.6),at('l18',1),t)*(1-ss(E('l18',.2),E('l18',.5),t)),tisch_=1-ss(.2,.7,t),bod_=ss(at('l14',2.4),at('l14',3.1),t)*(1-ss(E('l15'),at('l16',.2),t)),q=Math.max(ohr,tisch_,bod_);o.visible=q>.01;const z=ohr>0?[.33,.0,-.5]:bod_>0?[.15,-.13,-.55]:[.17,-.24,-.56];o.position.set(sd*mix(z[0]+.1,z[0],q),mix(-.8,z[1],q),z[2]);o.rotation.set(ohr>0?-.1:-.75,0,-sd*(ohr>0?.1:.35)+.02*Math.sin(t*27)*(dk?1:0))}}
// ---------- Bedienoberfläche
const tx=(s,x,y,sz,c,o={})=>{g.font=`${o.w||900} ${sz}px Inter`;g.textAlign=o.a||'center';g.textBaseline='middle';g.lineJoin='round';if(o.st){g.lineWidth=o.st;g.strokeStyle=o.sc||'#0c0d12';g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)};
const pill=(x,y,w,hh,r_,c)=>{g.beginPath();g.roundRect(x,y,w,hh,r_);g.fillStyle=c;g.fill()};
const COL={K:'#ffe14d',T:'#b6f5d8',N:'#b6f5d8',X:'#ffa04a',D:'#9fd0ff',Z:'#ff7a70'};
const caps=[];for(const l of TL.lines){let c=[];l.words.forEach((w,i)=>{c.push(w);const nx=l.words[i+1],len=c.map(x=>x.w).join(' ').length;if(!nx||(/[.!?]$/.test(w.w)&&!/^\.+$/.test(w.w)&&!/\d/.test(w.w))||len+nx.w.length>21){caps.push({s:c[0].s,e:nx?nx.s:l.e+.25,x:c.map(x=>x.w).join(' '),who:l.who});c=[]}})}
const pop=(t,t0,d=.22)=>{const q=cl((t-t0)/d);return q<=0?0:q>=1?1:1+Math.sin(q*Math.PI)*.12-(1-q)**3};
const sc2=(x,y,s,f)=>{if(s<=0)return;g.save();g.translate(x,y);g.scale(s,s);f();g.restore()};
function hud(s){const t=s.t;pill(468,112,144,54,14,'rgba(20,21,28,.82)');tx('TEIL 1',540,141,30,'#fff');
 if(t<at('l3')){const k=1-ss(at('l2',-.35),at('l2',-.1),t);if(k>0){g.globalAlpha=k;tx('MONTAG · 7:52 UHR',48,240,48,'#fff',{a:'left',st:12});tx('Raum 9 · Aufsatz, Klasse 10a',48,300,38,'#ffd84a',{a:'left',st:10});g.globalAlpha=1}}
 {const a=at('l2',-.05),b=at('l3',.1);if(t>a&&t<b){const y=mix(-240,205,ss(0,.25,t-a))-450*ss(b-.2,b,t);pill(60,y,960,214,34,'#d3202a');g.lineWidth=6;g.strokeStyle='#5c0a10';g.stroke();tx('⚠ WARNUNG',104,y+48,36,'#fff',{a:'left',w:800});tx('Nicht aus dem Fenster schauen',104,y+107,50,'#fff',{a:'left'});tx('NEUN · VIER · EINS',104,y+168,40,'#ffd3d3',{a:'left',w:800})}}
 if(t>=AUS&&t<AUS+.12){g.fillStyle=`rgba(0,0,0,${.8*(1-(t-AUS)/.12)})`;g.fillRect(0,0,1080,1920)}
 if(t>AUS){const q=g.createRadialGradient(540,900,520,540,960,1180);q.addColorStop(0,'rgba(8,8,30,0)');q.addColorStop(1,'rgba(8,8,30,.55)');g.fillStyle=q;g.fillRect(0,0,1080,1920)}
 const q=P.q1.s;const kur=(x_,c_,k)=>{g.save();g.transform(1,0,-.16,1,0,0);tx(x_,0,0,64*k,c_,{st:15});g.restore()};
 const c=caps.find(c=>t>=c.s&&t<c.e);const zeig=(x_,w)=>{g.font='900 64px Inter';const k=Math.min(1,940/g.measureText(x_).width);w=='X'||w=='Z'||w=='-'?kur(x_,w=='-'?'#ffa04a':COL[w],k):tx(x_,0,0,64*k,COL[w],{st:15})};
 if(c&&c.who!='-')sc2(540,1345,mix(.9,1,cl((t-c.s)/.08)),()=>zeig(c.x,c.who));else if(t>at('l14',.3)&&t<E('l14',-.05))sc2(540,1345,1,()=>zeig('(eine Spieluhr spielt)','-'));
 if(t>=q){g.fillStyle=`rgba(10,10,20,${.62*ss(0,.3,t-q)})`;g.fillRect(0,0,1080,1920);sc2(540,560,pop(t,q+.1),()=>{tx('WAS WÜRDEST',0,-48,96,'#fff',{st:18});tx('DU TUN?',0,58,96,'#ffe14d',{st:18})});
  const B_=(y,t0,c,s_,ic)=>sc2(540,y,pop(t,t0),()=>{pill(-440,-78,880,156,34,c);g.beginPath();g.arc(-350,0,48,0,7);g.fillStyle='#fff';g.fill();g.strokeStyle=c;g.lineWidth=10;g.lineCap=g.lineJoin='round';g.beginPath();if(ic){g.arc(-364,0,15,0,7);g.moveTo(-349,0);g.lineTo(-318,0);g.moveTo(-328,0);g.lineTo(-328,14)}else{g.rect(-372,-24,44,50);g.moveTo(-350,-24);g.lineTo(-350,26)}g.stroke();tx(s_,38,3,58,'#fff')});
  B_(810,q+1,'#2f8f57','MIT NOVAK GEHEN',1);sc2(540,942,pop(t,q+1.3),()=>tx('ODER',0,0,42,'#ffe14d',{st:10}));B_(1074,q+1.6,'#d3222a','HIER BLEIBEN',0);sc2(540,1240,pop(t,q+2.2),()=>tx('Kommentiere für Teil 2 👇',0,0,50,'#fff',{st:12,w:800}))}}
window.render=f=>{const t=f/30,s={t,env:TL.env[f]||0};world(s);qm.uniforms.w.value=Math.floor(f/5)*1.7;r.setRenderTarget(tC);r.render(sc,cam);sc.overrideMaterial=nm;schein.visible=false;const bg=sc.background;sc.background=null;r.setRenderTarget(tN);r.setClearColor(0,1);r.clear();r.render(sc,cam);sc.overrideMaterial=null;schein.visible=true;sc.background=bg;r.setRenderTarget(null);r.render(Q,qc);g.globalAlpha=1;g.filter=blurP>.4?`blur(${blurP.toFixed(1)}px)`:'none';g.drawImage(gl,0,0,1080,1920);g.filter='none';hud(s);return out};
window.shots=TL.lines.map((l,i,a)=>[l.id,l.s,a[i+1]?.s??TL.dur]);

window.schnitte=window.shots;
