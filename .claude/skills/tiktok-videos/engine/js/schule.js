import * as W from './world.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
const {THREE,V,h,cl,mix,ss,mat,mesh,box,cyl,sph,label,person,walk}=W;
const TL=window.TL,RW=window.RW||1080,RH=RW*16/9,gl=document.createElement('canvas');
const r=new THREE.WebGLRenderer({canvas:gl,antialias:false,preserveDrawingBuffer:true});r.setSize(RW,RH,false);r.outputColorSpace=THREE.SRGBColorSpace;
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(74,9/16,.05,60);sc.add(cam);sc.background=new THREE.Color('#bfe2f7');
sc.add(new THREE.HemisphereLight('#ffffff','#c9c6d0',2.1));const sun=new THREE.DirectionalLight('#fff',1.25);sun.position.set(3,8,6);sc.add(sun);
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
mesh(new THREE.PlaneGeometry(26,30),mat('#7cc75a'),[-16.4,-.02,0],S,[-Math.PI/2,0,0]);W.tree(-7.6,-4.2,S,1.05);W.tree(-8.6,2.4,S,1.2);box(.2,1.0,24,mat('#c98a5a'),[-11,.5,0],S,0);
for(const z of[-3,-.6,1.8])for(const x of[-1.4,1.4])mesh(new THREE.BoxGeometry(1.3,.04,.32),new THREE.MeshBasicMaterial({color:'#ffffff'}),[x,3.07,z],S);
const bd=ct(1400,640,x=>{x.fillStyle='#24604a';x.fillRect(0,0,1400,640);x.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<9;i++)x.fillRect(h(i)*1100,h(i+.4)*560,300,40);x.fillStyle='#f6f6ee';x.textAlign='left';x.font='800 92px Inter';x.fillText('Mathe  8b',60,120);x.font='800 78px Inter';x.fillText('3x + 7 = 22',60,280);x.fillText('x = ?',60,400);x.font='800 60px Inter';x.fillStyle='#ffe37a';x.fillText('Klassenarbeit: Freitag!',60,560)});
box(2.9,1.42,.06,mat('#b07a45'),[-.5,1.88,-4.57],S,.01);mesh(new THREE.PlaneGeometry(2.76,1.28),new THREE.MeshBasicMaterial({map:bd.t}),[-.5,1.88,-4.535],S);box(2.7,.05,.12,mat('#b07a45'),[-.5,1.17,-4.5],S,0);
// Tür
const dG=new THREE.Group();dG.position.set(2.72,0,-4.55);S.add(dG);box(1.02,2.22,.06,mat('#ffffff'),[2.25,1.11,-4.59],S,0);box(.88,2.1,.05,mat('#2a2d38'),[2.25,1.05,-4.575],S,0);box(.9,2.1,.06,mat('#4d8f9e'),[-.46,1.05,0],dG,.01);box(.3,.5,.07,mat('#cfe9ee'),[-.46,1.55,0],dG,.01);sph(.04,mat('#d9dde2'),[-.82,1.0,.06],dG);sign('8b',.34,.2,'#ffffff','#2a2d38',[2.25,2.42,-4.58]);
// Tische
const wood=mat('#e3bd86'),leg=mat('#7d8894');function tisch(x,z){box(1.05,.05,.52,wood,[x,.72,z],S,.015);for(const a of[-1,1])for(const b of[-1,1])cyl(.018,.018,.7,leg,[x+a*.46,.35,z+b*.2],S)}
function stuhl(x,z){box(.4,.04,.4,mat('#3f7fc4'),[x,.43,z],S,.015);box(.4,.3,.04,mat('#3f7fc4'),[x,.74,z+.21],S,.015);for(const a of[-1,1])for(const b of[-1,1])cyl(.014,.014,.42,leg,[x+a*.17,.21,z+b*.17],S)}
const SEAT={I:[-1.3,-.15],A:[1.3,-.15],L:[-.8,-1.65],G1:[1.45,-1.85]};tisch(0,-.52);for(const k in SEAT){tisch(SEAT[k][0],SEAT[k][1]-.5);stuhl(...SEAT[k])}
box(1.5,.78,.6,mat('#b98a56'),[-1.75,.39,-3.55],S,.02);box(.3,.05,.22,mat('#c0392b'),[-1.6,.81,-3.5],S,0);box(.28,.05,.2,mat('#2f6fe0'),[-1.6,.86,-3.5],S,0,[0,.2,0]);sph(.05,mat('#e53935'),[-2.05,.84,-3.45],S);
for(const k of['I','A','L']){box(.22,.015,.3,mat({I:'#a24bd0',A:'#2f7be0',L:'#f2b632'}[k]),[SEAT[k][0]-.15,.755,SEAT[k][1]-.5],S,0,[0,.15,0])}
// dein Heft
const heftT=ct(620,840,x=>{x.fillStyle='#d8352f';x.fillRect(0,0,620,840);x.fillStyle='#fff';x.fillRect(60,170,500,330);x.strokeStyle='#17181c';x.lineWidth=8;x.strokeRect(60,170,500,330);x.fillStyle='#17181c';x.textAlign='center';x.font='800 48px Inter';x.fillText('Mathe – 8b',310,250);x.font='900 104px Inter';x.fillText('MEHMET',310,400);x.fillStyle='#ffd23d';x.font='900 90px Inter';x.fillText('★',310,680)});
box(.27,.014,.36,mat('#b32823'),[0,.753,-.5],S,0);mesh(new THREE.PlaneGeometry(.26,.35),new THREE.MeshBasicMaterial({map:heftT.t}),[0,.7625,-.5],S,[-Math.PI/2,0,0]);cyl(.008,.008,.17,mat('#f2b632'),[.21,.756,-.47],S,[Math.PI/2,0,.4]);
for(let i=0;i<3;i++)mesh(new THREE.IcosahedronGeometry(.032,0),mat('#ffffff'),[-.3+i*.06,.775,-.42-(i%2)*.06],S,[i,i*2,0]);
const skin=mat('#f3c9a5'),slv=mat('#d8352f');
function hand(sd,thing){const q=new THREE.Group();cam.add(q);cyl(.052,.085,.62,slv,[sd*.09,-.33,.2],q,[-.55,0,sd*.22]);box(.1,.115,.05,skin,[0,0,0],q,.022);for(let i=0;i<4;i++)mesh(new THREE.CapsuleGeometry(.0135,.05,5,12),skin,[-sd*.052,.04-i*.028,.018],q,[0,0,Math.PI/2]);mesh(new THREE.CapsuleGeometry(.0155,.055,5,12),skin,[sd*.05,.055,.018],q,[0,0,sd*.35]);if(thing){thing.position.set(-sd*.005,.13,-.012+.0);q.add(thing)}q.visible=false;return q}

// Figuren
const I=person({hair:'#1d1618',brow:'#1d1618',shirt:'#a24bd0',pants:'#2f3a5c',skin:'#ebbf9a',bun:1}),A=person({hair:'#2e211a',brow:'#1d1410',shirt:'#2f7be0',stripe:1,pants:'#33363f',skin:'#cf9a70',curly:1}),L=person({hair:'#7a4a24',brow:'#5b3517',shirt:'#f2b632',pants:'#3b4a7a',skin:'#f1c7a8',cap:'#1fa67a'}),G1=person({hair:'#c98a3a',shirt:'#57a86a',pants:'#33363f',mullet:1});
const T=person({hair:'#a9a9b2',brow:'#7d7d88',shirt:'#7d8f5a',sleeve:'#efe9da',pants:'#5a4634',skin:'#f0c4a4',bald:1,glasses:1,stache:1,fat:1.12,shoes:'#3a2a20'});for(const s of[-1,1])sph(.1,mat('#a9a9b2'),[s*.2,-.01,-.09],T.hd,[.55,1.2,1.1]);box(.075,.36,.025,mat('#b23a3a'),[0,.3,.175],T.up,.01);
const mann=hc=>{const q=person({hair:hc,brow:'#15151a',shirt:'#2b2f3d',pants:'#23252f',skin:'#e3cdbf',shoes:'#101116',fat:1.04});box(.13,.24,.03,mat('#ffffff'),[0,.37,.165],q.up,.01);box(.05,.3,.02,mat('#17181c'),[0,.33,.185],q.up,.005);for(const s of[-1,1])box(.15,.085,.03,mat('#0c0d12'),[s*.085,.06,.25],q.hd,.02);box(.06,.015,.02,mat('#0c0d12'),[0,.075,.26],q.hd,0);return q};
const X1=mann('#1b1b20'),X2=mann('#5a5a62'),X3=mann('#1b1b20'),DU=person({hair:'#241a16',brow:'#1a120e',shirt:'#d8352f',pants:'#2c3550',skin:'#f3c9a5',quiff:1});
for(const q of[I,A,L,G1,T,X1,X2,X3,DU]){sc.add(q.g);q.hd.scale.setScalar(.8);q.hd.position.y=.78}
const knip=new THREE.Group();sc.add(knip);box(.2,.13,.09,mat('#17181c'),[0,0,0],knip,.015);cyl(.05,.055,.1,mat('#3a3f4a'),[0,0,.08],knip,[Math.PI/2,0,0]);
const ball=mesh(new THREE.IcosahedronGeometry(.055,1),mat('#ffffff'),[0,0,0],sc);{const p=ball.geometry.attributes.position;for(let i=0;i<p.count;i++){const n=V(p.getX(i),p.getY(i),p.getZ(i)),k=.82+.3*h(Math.round(n.x*300)+Math.round(n.y*300)*3+Math.round(n.z*300)*7);p.setXYZ(i,n.x*k,n.y*k,n.z*k)}ball.geometry.computeVertexNormals()}
const hBm=new THREE.Mesh(ball.geometry,mat('#ffffff'));const hW=hand(1,hBm);hBm.position.set(-.01,.09,.03);const hS=hand(-1),hS2=hand(1);
const fotoT=ct(900,680,()=>{});const foto=new THREE.Group();sc.add(foto);box(.36,.28,.008,mat('#ffffff'),[0,0,0],foto,0);{const m=new THREE.Mesh(new THREE.PlaneGeometry(.33,.249),new THREE.MeshBasicMaterial({map:fotoT.t}));m.position.z=.006;foto.add(m)}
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
const at=(id,o=0)=>P[id].s+o,E=(id,o=0)=>P[id].e+o;
const e0=[0,1.34,.28],st_=[0,1.62,.15],lT=[.3,1.5,-3.1],lL=[-.62,1.28,-1.65],lI=[-1.3,1.24,-.25],lA=[1.3,1.24,-.25],lX=[1.45,1.52,-3.4],lN=[.28,1.55,-1.5],lH=[0,.76,-.55],lF=[-4.0,1.42,-2.6];
const hit=E('s1',.95),NAH=[.28,0,-1.42];
const KF=[[0,e0,[-.4,1.28,-1.9]],[E('s1',.1),e0,[-.35,1.3,-1.9]],[E('s1',.4),e0,lT],[E('s2'),e0,lT],[E('s2',.25),e0,lT],[at('s4'),e0,lT],[at('s6',1),[0,1.36,.1],lT],[E('s6'),[0,1.36,.1],lT],[at('s7',.3),e0,lA],[E('s7'),e0,lA],[at('s8',.25),e0,lT],[E('s8',.35),e0,lT],[at('s9',.25),e0,lI],[E('s9',.05),e0,lI],[at('s10',-.05),e0,lT],[at('s10',.3),st_,lT],[at('s10b',.3),st_,lT],[at('s10b',.8),st_,[2.2,1.4,-4.5]],[at('s11'),e0,[1.2,1.45,-3.7]],[E('s11',.4),e0,[1.9,1.4,-4.4]],[E('s11',1.9),e0,lX],[E('s12'),e0,lX],[E('s13'),[0,1.34,.05],lX],[E('s13',.9),e0,lX],[at('s14',.2),e0,lI],[E('s14',.1),e0,lI],[at('s15',.3),e0,[.55,1.5,-3.1]],[E('s15'),e0,[.55,1.5,-3.1]],[at('s16',.3),e0,lX],[E('s16',.6),[0,1.34,.1],lX],[at('s17',.2),e0,lT],[E('s17',.6),e0,lT],[at('s18',.3),e0,lX],[E('s18',-.05),e0,lN],[E('s18',.45),e0,lN],[E('s18',.95),[0,1.32,.0],lH],[E('s18',2.1),[0,1.28,-.08],lH],[at('s19',.1),e0,[1.25,1.42,-.3]],[E('s19',.15),e0,[1.25,1.5,-.3]],[at('s20',.2),e0,[-1.25,1.5,-.3]],[E('s20',.05),e0,[-1.25,1.5,-.3]],[at('s21',.25),e0,[-.7,1.5,-1.7]],[E('s21'),e0,[-.7,1.5,-1.7]],[at('s22',.3),[.2,1.4,.25],[1.12,1.5,-3.2]],[E('s22',.3),[.2,1.4,.25],[1.12,1.5,-3.2]],[at('s23',.2),e0,lN],[E('s23',.0),e0,lN],[E('s23',.6),[.06,1.36,-.42],[.2,1.4,-1.0]],[E('s23',2.2),[.06,1.36,-.47],[.2,1.4,-1.0]],[at('s24',.3),e0,lI],[E('s24',.2),e0,lI],[at('s25',.35),e0,[1.25,1.5,-.3]],[E('s25',-.25),e0,[1.25,1.5,-.3]],[E('s25',.6),[.05,1.36,.2],lF],[TL.dur,[.05,1.36,.1],lF]];
const ZF=[[0,74],[at('s2',-.3),68],[at('s2',.1),58],[at('s4',-.1),58],[at('s4',.25),46],[E('s4'),44],[at('s5',.05),56],[at('s6',-.05),54],[at('s6',.2),40],[E('s6'),36],[at('s7',.3),68],[E('s7',.1),66],[at('s8',.25),40],[E('s8',.3),38],[at('s9',.3),66],[at('s10',-.05),64],[at('s10',.3),60],[E('s10',.7),44],[at('s10b',.8),52],[E('s11',.3),50],[E('s11',2),46],[E('s12'),42],[at('s13',.1),30],[E('s13',.7),26],[at('s14',.2),64],[E('s14',.1),60],[at('s15',.3),42],[E('s15'),38],[at('s16',.3),36],[E('s16',.6),27],[at('s17',.2),44],[E('s17',.6),40],[at('s18',.3),52],[E('s18',.2),66],[E('s18',2.1),66],[E('s21'),70],[at('s22',.3),38],[E('s22',.3),35],[at('s23',.25),52],[E('s23'),46],[E('s23',.6),62],[at('s24',.3),70],[E('s25',-.25),68],[E('s25',.6),40],[E('s25',1.6),25],[at('q1',2),23],[TL.dur,22]];
const zoom=t=>{let i=ZF.findIndex(k=>k[0]>t);if(i<0)i=ZF.length-1;const a=ZF[Math.max(0,i-1)],b=ZF[i];return mix(a[1],b[1],ss(0,1,(t-a[0])/Math.max(.001,b[0]-a[0])))};
const talk=(who,s)=>{const l=TL.lines.find(l=>s.t>=l.s&&s.t<l.e);return l&&l.who==who?cl(s.env*1.15):0};

function world(s){const t=s.t;let i=KF.findIndex(k=>k[0]>t);if(i<0)i=KF.length-1;const a=KF[Math.max(0,i-1)],b=KF[i],u=ss(0,1,(t-a[0])/Math.max(.001,b[0]-a[0]));const p=V(...a[1]).lerp(V(...b[1]),u),sp=V(...a[1]).distanceTo(V(...b[1]))/Math.max(.1,b[0]-a[0]);
 const da=V(...a[2]).sub(V(...a[1])),db=V(...b[2]).sub(V(...b[1]));const ya=Math.atan2(da.x,da.z);let yb=Math.atan2(db.x,db.z);while(yb-ya>Math.PI)yb-=2*Math.PI;while(ya-yb>Math.PI)yb+=2*Math.PI;const pa=Math.atan2(da.y,Math.hypot(da.x,da.z)),pb=Math.atan2(db.y,Math.hypot(db.x,db.z)),y=mix(ya,yb,u),pi=mix(pa,pb,u);
 const bob=cl(sp-.3);p.y+=Math.abs(Math.sin(t*7.5))*.05*bob+.006*Math.sin(t*1.7);const nerv=t>at('s13')?.003:0;cam.position.copy(p);cam.lookAt(p.clone().add(V(Math.sin(y)*Math.cos(pi),Math.sin(pi)+nerv*Math.sin(t*23),Math.cos(y)*Math.cos(pi))));cam.fov=zoom(t);cam.updateProjectionMatrix();cam.rotateZ(.012*Math.sin(t*3.7)*bob+.004*Math.sin(t*1.1));

 const sitz=(q,k,ziel,o={})=>{const[x,z]=SEAT[k],u=o.auf||0;const ry=ziel?face([x,0,z],{x:ziel[0],z:ziel[1]}):Math.PI;q.pose({pos:[x,0,z],ry,hip:mix(-.36,0,u),fl:[-.12,0,mix(.36,0,u)],fr:[.12,0,mix(.36,.02,u)],hl:[-.2,mix(.84,1.0,u),.34],hr:[.2,mix(.84,1.0,u),.34],blink:(t*.37+x)%1<.03?1:0,lid:.25,...o})};
 const me=[p.x,p.z],mL=talk('L',s),mI=talk('I',s),mA=talk('A',s),mT=talk('T',s),mX=talk('X',s),ernst=t>at('s13');
 const aA=ss(-.25,.15,t-at('s19')),aI=ss(-.2,.15,t-at('s20')),aL=ss(-.2,.15,t-at('s21')),hs=(a,o)=>a>0&&!0?o:{};
 const lach=t>hit&&t<at('s2',.8);
 sitz(I,'I',t<at('s2')||(t>at('s12')&&t<at('s14',-.3))?null:t>at('s25',.3)?[-4,-2.6]:me,{mouth:mI,auf:aI,smile:ernst?-.7:t>at('s9',-.3)?1:.4,brow:ernst?.9:.4,lid:ernst?.08:.3,eye:ernst?1.1:1,head:[.06*Math.sin(t*9)*mI,0,.05],...(t>at('s9')&&t<E('s9',.3)?{hl:[-.1,1.12,.3],hr:[.1,1.12,.3]}:t>at('s14')&&t<E('s14',.3)?{hr:[.06,1.12,.3]}:aI>.3&&t<E('s22')?{hr:[.05,1.2,.22]}:{})});
 sitz(A,'A',t<at('s2')||(t>at('s12')&&t<at('s14'))||(t>at('s6')&&t<E('s7'))&&0?null:me,{mouth:mA,auf:aA,smile:ernst&&t<at('s19')?-.6:.6,brow:ernst?.7:.6,lid:.18,head:[.05*Math.sin(t*8)*mA,0,-.04],...(t>at('s7',-.1)&&t<at('s8',.3)?{hr:[.36,1.55,.12]}:aA>.3&&t<E('s22')?{hr:[-.02,1.22,.22]}:{})});
 sitz(L,'L',t<E('s1',.35)||lach||(t>at('s21',-.4)&&t<E('s21',.2))||(t>at('s14')&&t<at('s15'))?me:null,{mouth:lach?.5+.3*Math.sin(t*16):mL,auf:aL,smile:1,brow:.6,head:[.05*Math.sin(t*9)*mL,0,.06],...(t<E('s1',.2)?{hr:[.34,1.2+.05*Math.sin(t*12),.3]}:aL>.3?{hr:[.0,1.22,.22]}:{})});
 sitz(G1,'G1',null,{});
 // Lehrer
 {const um=ss(-.05,.25,t-hit),w=t>at('s2'),zu=t>at('s10b',.7)&&t<at('s15',-.1)||t>at('s15',2)&&t<at('s17',-.2),zeigt=(t>at('s2',.1)&&t<at('s3',.2))||(t>at('s17',.3)&&t<E('s17',.7));const wg=ss(0,1.3,t-at('s18',.6)),T0=[mix(.3,1.2,wg),0,-3.25];
 T.pose({pos:T0,ry:mix(Math.PI+.35,zu?1.25:t>at('s7')&&t<at('s9')?.35:face(T0,p),um),mouth:mT,blink:(t*.31)%1<.03?1:0,angry:w&&t<at('s4')||t>at('s8')&&t<at('s9')?1:0,brow:t>at('s10')&&t<at('s12')?1:.15,lid:t>hit&&t<at('s2',.6)?0:t>at('s10')&&t<at('s12')?.05:.42,eye:t>hit&&t<at('s2',.5)?1.25:1,smile:t>at('s22')?1:t<at('s4')?-.8:.1,head:[t<hit?-.05:-.25*Math.exp(-cl(t-hit,0,9)*4)+.06*Math.sin(t*9)*mT,t>at('s4')&&t<at('s7')?.2*Math.sin(t*5)*mT:0,.04],
  hl:t<hit?[-.3,.9,.12]:t>at('s4')&&t<at('s7')||t>at('s22')?[-.42,1.24+.05*Math.sin(t*7),.28]:[-.34,.8,.08],hr:t<hit?[.12,1.62+.03*Math.sin(t*13),.45]:zeigt?[.12,1.4,.6]:t>at('s8')&&t<E('s8',.3)?[.35,1.4,.55]:t>at('s4')&&t<at('s7')||t>at('s22')?[.42,1.24-.05*Math.sin(t*7),.28]:[.34,.8,.08]})}
 // Männer
 const d0=E('s11',.35);dG.rotation.y=-1.55*ss(0,.7,t-d0);
 {const a=[2.25,-5.1],b=[1.5,-3.45],n=[NAH[0],NAH[2]],q=cl((t-d0-.45)/1.4),g0=at('s18',.35),w=cl((t-g0)/(E('s18',.05)-g0));const pos=w>0?[mix(b[0],n[0],w),0,mix(b[1],n[1],w)]:[mix(a[0],b[0],q),0,mix(a[1],b[1],q)];const mv=q>0&&q<1||w>0&&w<1;X1.g.visible=t>d0+.2;const z=t>at('s23',1.3);
 X1.pose({pos,ry:mv?(w>0?Math.atan2(n[0]-b[0],n[1]-b[1]):Math.atan2(b[0]-a[0],b[1]-a[1])):t<at('s13')?face(pos,{x:.3,z:-3.0})*.4:face(pos,p),mouth:mX,smile:t>at('s16')?-.1:-.6,brow:0,angry:.4,head:[t>at('s18')&&t<at('s19',-.6)&&w>=1?.28:.02,.02*Math.sin(t*2),t>at('s16')&&t<at('s17')?.16:0],...(mv?walk(t,2.0,.28):{}),hr:z?[-.06,1.28,mix(.2,.5,ss(0,.4,t-at('s23',1.3)))]:t>E('s18',-.4)&&t<at('s19')?[.05,1.02,.52]:[.34,.8,.08],hl:[-.34,.8,.08]});
 foto.visible=z;if(z){foto.position.copy(X1.g.localToWorld(X1.A[1].ha.clone())).add(V(0,.13,.06));foto.lookAt(p);foto.rotateZ(.04*Math.sin(t*2))}
 const q2=cl((t-d0-1.0)/1.3),c=[2.25,-3.75],pz=[mix(a[0],c[0],q2),0,mix(a[1],c[1],q2)];X2.g.visible=t>d0+.6;X2.pose({pos:pz,ry:q2<1?0:face(pz,p),smile:-.8,angry:.3,hl:[-.08,.9,.24],hr:[.08,.9,.25],...(q2>0&&q2<1?walk(t+.3,2.0,.26):{})});}
 // Mann am Fenster
 {const pz=[-4.0,0,-2.6];X3.g.visible=t>at('s23');const kl=t>E('s25',1.1);X3.pose({pos:pz,ry:face(pz,p),smile:kl?.9:-.5,angry:.3,hl:kl?[-.12,1.4,.3]:[-.12,1.15,.28],hr:kl?[.12,1.4,.3]:[.12,1.15,.28],head:[0,0,t>at('q1')?.18:0]});knip.visible=X3.g.visible;knip.position.copy(X3.g.localToWorld(V(0,kl?1.4:1.15,.36)));knip.lookAt(p)}
 DU.g.visible=false;
 // Kugel und Hände
 const t0=E('s1',.45),fq=(t-t0)/(hit-t0);const Z=V(.3,1.86,-3.05);ball.visible=fq>0;if(fq>0&&fq<1){ball.position.copy(V(.2,1.35,-.4).lerp(Z,fq));ball.position.y+=.45*4*fq*(1-fq)*.6}else if(fq>=1){const d=t-hit;ball.position.set(.3+.5*Math.min(d,.9),Math.max(.05,1.9+1.1*d-4.9*d*d),-3.0+.9*Math.min(d,.9))}ball.rotation.set(t*9,t*7,0);if(fq>1&&t>hit+1)ball.rotation.set(1,1,0);
 hW.visible=t<E('s1',.75);hBm.visible=fq<=0;{const a=ss(-.45,-.1,t-t0),b=ss(-.08,.08,t-t0),c=ss(.1,.3,t-t0);hW.position.set(mix(mix(.13,.24,a),.08,b),mix(mix(-.2,.05,a),-.05,b)-c*.7,mix(mix(-.55,-.42,a),-.7,b));hW.rotation.set(mix(mix(-.1,.5,a),-.9,b),-.1,.06+.03*Math.sin(t*3))}
 // Hände schützen das Heft
 {const a=E('s18',.75),b=at('s19',-.1),q=ss(0,.35,t-a)*(1-ss(b-.3,b,t));for(const[o,sd]of[[hS,-1],[hS2,1]]){o.visible=q>0;o.position.set(sd*mix(.3,.17,q),mix(-.7,-.17,q),-.5);o.rotation.set(-.35,0,-sd*.5+.02*Math.sin(t*27))}}}

// ---------- Das Foto: einmal von draußen aufgenommen
{const s={t:at('s6',.3),env:0};world(s);DU.g.visible=true;const fw=Math.PI+.1;DU.pose({pos:[0,0,-.02],ry:fw,hip:-.36,fl:[-.12,0,.36],fr:[.12,0,.36],hl:[-.2,.86,.34],hr:[.3,1.45,.2],mouth:.6,brow:.5});const c=new THREE.PerspectiveCamera(27,900/680,.05,60);c.position.set(-3.9,1.6,-2.6);c.lookAt(-.15,1.12,-.1);const os=r.getSize(new THREE.Vector2());r.setSize(900,680,false);r.render(sc,c);const x=fotoT.x;x.drawImage(gl,0,0,900,680);r.setSize(os.x,os.y,false);DU.g.visible=false;const v=V(0,1.27,-.02).project(c),X=(v.x+1)*450,Y=(1-v.y)*340;x.strokeStyle='#f01e1e';x.lineWidth=16;x.beginPath();x.ellipse(X,Y,120,130,.1,0,7);x.stroke();x.fillStyle='rgba(0,0,0,.6)';x.fillRect(620,600,280,80);x.fillStyle='#ffb52e';x.font='800 46px "JetBrains Mono"';x.fillText('HEUTE 09:41',632,655);if(x.measureText('HEUTE 09:41').width>260){x.fillStyle='#000';x.fillRect(540,600,360,80);x.fillStyle='#ffb52e';x.fillText('HEUTE 09:41',556,655)}fotoT.t.needsUpdate=true}
// ---------- Bedienoberfläche
const tx=(s,x,y,sz,c,o={})=>{g.font=`${o.w||900} ${sz}px Inter`;g.textAlign=o.a||'center';g.textBaseline='middle';g.lineJoin='round';if(o.st){g.lineWidth=o.st;g.strokeStyle=o.sc||'#0c0d12';g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)};
const pill=(x,y,w,hh,r_,c)=>{g.beginPath();g.roundRect(x,y,w,hh,r_);g.fillStyle=c;g.fill()};
const COL={L:'#8ff0b8',D:'#9fd0ff',T:'#ffa94d',A:'#7fc4ff',I:'#e6a6ff',X:'#ff6b60'};COL.D='#ffe14d';
const caps=[];for(const l of TL.lines){let c=[];l.words.forEach((w,i)=>{c.push(w);const nx=l.words[i+1],len=c.map(x=>x.w).join(' ').length;if(!nx||(/[.!?]$/.test(w.w)&&!/^\.+$/.test(w.w)&&!/\d/.test(w.w))||len+nx.w.length>21){caps.push({s:c[0].s,e:nx?nx.s:l.e+.25,x:c.map(x=>x.w).join(' '),who:l.who});c=[]}})}
const pop=(t,t0,d=.22)=>{const q=cl((t-t0)/d);return q<=0?0:q>=1?1:1+Math.sin(q*Math.PI)*.12-(1-q)**3};
const sc2=(x,y,s,f)=>{if(s<=0)return;g.save();g.translate(x,y);g.scale(s,s);f();g.restore()};
function hud(s){const t=s.t;pill(468,112,144,54,14,'rgba(20,21,28,.82)');tx('TEIL 1',540,141,30,'#fff');
 const f0=at('s15',.2),fe=f0+3;if(t>f0&&t<fe){const x=mix(-420,36,ss(0,.3,t-f0))-460*ss(fe-.3,fe,t),done=t>f0+1.4;pill(x,300,390,82,41,'rgba(20,21,28,.88)');g.beginPath();g.arc(x+43,341,27*(done&&t<f0+1.6?1.2:1),0,7);g.fillStyle=done?'#fff':'#fe2c55';g.fill();g.lineWidth=6;g.lineCap='round';g.strokeStyle=done?'#fe2c55':'#fff';g.beginPath();if(done){g.moveTo(x+31,342);g.lineTo(x+40,351);g.lineTo(x+56,332)}else{g.moveTo(x+30,341);g.lineTo(x+56,341);g.moveTo(x+43,328);g.lineTo(x+43,354)}g.stroke();tx('Folg für Teil 2',x+88,342,37,'#fff',{a:'left',w:800})}
 if(t<E('s1',.25)){const k=1-ss(-.05,.25,t-E('s1'));sc2(540,330,k,()=>{tx('DEIN LEHRER SAGT',0,-46,82,'#fff',{st:18});tx('IMMER DEN FALSCHEN NAMEN',0,46,62,'#ffe14d',{st:16})})}
 if(t>hit&&t<hit+.75)sc2(540,430,pop(t,hit),()=>{g.rotate(-.07);tx('BONK!',0,0,170,'#ffe14d',{st:26})});
 {const k=at('s10b',.25);if(t>k&&t<k+1.15)for(let i=0;i<3;i++)sc2(330+i*210,460+(i%2)*90,pop(t,k+i*.29),()=>{g.rotate((i-1)*.09);tx('KLOPF',0,0,82,'#fff',{st:20})})}
 for(const k of[at('s3',.5),E('s25',1.5)]){const q=t-k;if(q>=0&&q<.4){g.fillStyle=`rgba(255,255,255,${(k<20?.35:.95)*(1-q/.4)})`;g.fillRect(0,0,1080,1920)}}
 const c=caps.find(c=>t>=c.s&&t<c.e);if(c)sc2(540,1345,mix(.9,1,cl((t-c.s)/.08)),()=>{g.font='900 64px Inter';const k=Math.min(1,960/g.measureText(c.x).width);tx(c.x,0,0,64*k,COL[c.who],{st:15})});
 const q=P.q1.s,q2=P.q2.s;if(t>=q){g.fillStyle=`rgba(14,14,20,${.62*ss(0,.3,t-q)+(t>q2?.14:0)})`;g.fillRect(0,0,1080,1920);
  if(t<q2){sc2(540,560,pop(t,q+.1),()=>{tx('WAS WÜRDEST',0,-48,96,'#fff',{st:18});tx('DU TUN?',0,58,96,'#ffe14d',{st:18})});const B_=(y,t0,c,s_,ic)=>sc2(540,y,pop(t,t0),()=>{pill(-430,-72,860,144,34,c);g.beginPath();g.arc(-345,0,46,0,7);g.fillStyle='#fff';g.fill();g.strokeStyle=c;g.lineWidth=10;g.lineCap=g.lineJoin='round';g.beginPath();if(ic){g.moveTo(-368,0);g.lineTo(-324,0);g.moveTo(-342,-20);g.lineTo(-322,0);g.lineTo(-342,20)}else{g.moveTo(-364,2);g.lineTo(-350,17);g.lineTo(-324,-16)}g.stroke();tx(s_,40,3,64,'#fff')});B_(800,q+.5,'#2f6fe0','NAME SAGEN',1);sc2(540,928,pop(t,q+.85),()=>tx('ODER',0,0,42,'#ffe14d',{st:10}));B_(1056,q+1,'#dc3131','SCHWEIGEN',0);sc2(540,1200,pop(t,q+1.5),()=>tx('Schreib es in die Kommentare',0,0,46,'#fff',{st:12,w:800}))}
  else{sc2(540,690,pop(t,q2),()=>{tx('NÄCHSTER',0,-56,124,'#fff',{st:20});tx('TEIL?',0,76,124,'#ffe14d',{st:20})});const d=t>q2+1.2;sc2(490,960,pop(t,q2+.35)*(d&&t<q2+1.4?1.1:1),()=>{pill(-210,-56,420,112,56,d?'rgba(40,41,50,.95)':'#fe2c55');tx(d?'✓ GEFOLGT':'+ FOLGEN',0,3,52,'#fff')});sc2(780,960,pop(t,q2+.5)*(d&&t<q2+1.4?1.25:1),()=>{g.beginPath();g.moveTo(0,36);g.bezierCurveTo(-70,-14,-40,-62,0,-26);g.bezierCurveTo(40,-62,70,-14,0,36);if(d){g.fillStyle='#fe2c55';g.fill()}else{g.lineWidth=8;g.strokeStyle='#fff';g.stroke()}});sc2(540,1080,pop(t,q2+.6),()=>tx('Folgen & liken für Teil 2',0,0,46,'#fff',{st:12,w:800}))}}}
window.render=f=>{const t=f/30,s={t,env:TL.env[f]||0};world(s);qm.uniforms.w.value=Math.floor(f/5)*1.7;r.setRenderTarget(tC);r.render(sc,cam);sc.overrideMaterial=nm;const bg=sc.background;sc.background=null;r.setRenderTarget(tN);r.setClearColor(0,1);r.clear();r.render(sc,cam);sc.overrideMaterial=null;sc.background=bg;r.setRenderTarget(null);r.render(Q,qc);g.globalAlpha=1;g.drawImage(gl,0,0,1080,1920);hud(s);return out};
window.shots=TL.lines.map((l,i,a)=>[l.id,l.s,a[i+1]?.s??TL.dur]);
