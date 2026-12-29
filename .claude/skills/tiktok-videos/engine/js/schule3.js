import * as W from './world.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
const {THREE,V,h,cl,mix,ss,mat,mesh,box,cyl,sph,label,person,walk}=W;
const TL=window.TL,RW=window.RW||1080,RH=RW*16/9,gl=document.createElement('canvas');
const r=new THREE.WebGLRenderer({canvas:gl,antialias:false,preserveDrawingBuffer:true});r.setSize(RW,RH,false);r.outputColorSpace=THREE.SRGBColorSpace;
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(74,9/16,.05,60);sc.add(cam);sc.background=new THREE.Color('#bfe2f7');
const hemi=new THREE.HemisphereLight('#ffffff','#c9c6d0',2.1);sc.add(hemi);const sun=new THREE.DirectionalLight('#fff',1.25);sun.position.set(3,8,6);sc.add(sun);
const out=document.createElement('canvas');out.width=1080;out.height=1920;document.body.append(out);const g=out.getContext('2d');
const P=Object.fromEntries(TL.lines.map(l=>[l.id,l]));
const ct=(w,hh,f)=>{const c=document.createElement('canvas');c.width=w;c.height=hh;const x=c.getContext('2d');f(x,w,hh);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return{t,x,c,f}};
const sign_=0;

const face=(q,p)=>Math.atan2(p.x-q[0],p.z-q[2]);
// ---------- Schulhof: Schule bei z=0, du läufst nach -z, Schuppen bei z=-14.5 bis -18.4
const S=new THREE.Group();sc.add(S);
const sign=(t,w,hh,bg,fg,p,rot)=>{const c=ct(1024,Math.round(1024*hh/w),(x,a,b)=>{x.fillStyle=bg;x.fillRect(0,0,a,b);let fs=b*.62;x.font=`900 ${fs}px Inter`;fs*=Math.min(1,a*.88/x.measureText(t).width);x.font=`900 ${fs}px Inter`;x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.fillText(t,a/2,b*.54)});box(w+.06,hh+.06,.05,mat(bg),p,S,0,rot);const m=mesh(new THREE.PlaneGeometry(w,hh),new THREE.MeshBasicMaterial({map:c.t}),p,S,rot);m.translateZ(.032);return m};

mesh(new THREE.PlaneGeometry(50,60),mat('#7cc75a'),[0,0,-12],S,[-Math.PI/2,0,0]);mesh(new THREE.PlaneGeometry(3.4,14.4),mat('#93d46f'),[0,.004,-7.3],S,[-Math.PI/2,0,0]);
for(let i=0;i<60;i++){const x=(h(i)-.5)*13,z=-1.5-h(i+.4)*12.5;if(Math.abs(x)<.5)continue;for(const d of[-1,0,1])mesh(new THREE.ConeGeometry(.018,.16,5),mat('#4f9e3c'),[x+d*.035,.07,z],S,[0,0,-d*.3]);if(i%3==0){sph(.045,mat(['#ffffff','#ffd84a','#ff8fb0'][i%9/3|0]),[x+.1,.2,z],S);cyl(.008,.008,.2,mat('#4f9e3c'),[x+.1,.1,z],S)}}
// Schulwand mit offenem Fenster
const put=mat('#e9d3a4');box(9,6,.3,put,[-5.45,3,0],S,0);box(9,6,.3,put,[5.45,3,0],S,0);box(1.9,.95,.3,put,[0,.475,0],S,0);box(1.9,3.35,.3,put,[0,4.325,0],S,0);box(2.1,.07,.5,mat('#ffffff'),[0,.96,0],S,0);box(20,.4,.4,mat('#b9523d'),[0,6.1,0],S,0);
for(const x of[-7,-4,4,7])for(const y of[1.8,4.4]){box(1.7,1.5,.1,mat('#ffffff'),[x,y,-.14],S,0);box(1.5,1.3,.1,mat('#8fc4e6'),[x,y,-.17],S,0);box(.06,1.3,.1,mat('#ffffff'),[x,y,-.19],S,0)}
for(const d of[-1,1]){const q=new THREE.Group();q.position.set(d*.95,1.78,-.12);q.rotation.y=d*1.15;S.add(q);for(const y of[-.78,.78])box(.85,.06,.05,mat('#ffffff'),[-d*.42,y,0],q,0);for(const x of[0,.85])box(.06,1.62,.05,mat('#ffffff'),[-d*x,0,0],q,0)}
for(const[x,z,k]of[[-4.6,-7,1.1],[5.2,-10,1.25],[-6.5,-15,1.3],[7,-19,1.2],[-3.6,-20.5,1.25],[3.4,-21,1.1]])W.tree(x,z,S,k);
for(let x=-14;x<=14;x+=.36)if(Math.abs(x)>0)box(.24,1.25,.06,mat('#c98a5a'),[x,.62,-23],S,.02);
box(1.8,.07,.45,mat('#b07a45'),[-2.7,.48,-5],S,.02);for(const x of[-3.4,-2])box(.08,.46,.4,mat('#7d8894'),[x,.23,-5],S,0);
// Fußspuren und Krawatte
for(let i=0;i<17;i++){const q=sph(.1,mat('#3f7f2e'),[(i%2?.13:-.13)+.12*Math.sin(i*.5),.008,-6.6-i*.46],S,[.75,.08,1.5]);const b=sph(.06,mat('#3f7f2e'),[(i%2?.13:-.13)+.12*Math.sin(i*.5),.008,-6.4-i*.46],S,[.9,.08,.9])}
box(.1,.015,.45,mat('#b23a3a'),[.5,.02,-4.4],S,0,[0,.7,0]);
// Schuppen
const pl=['#a8703f','#b37a47','#9c6637'];const wand=(x0,x1,z,ax)=>{const n=Math.round(Math.abs(x1-x0)/.3),w=(x1-x0)/n;for(let i=0;i<n;i++){const c=x0+(i+.5)*w;ax?box(.1,2.5,Math.abs(w)-.015,mat(pl[i%3]),[z,1.25,c],S,0):box(Math.abs(w)-.015,2.5,.1,mat(pl[(i+1)%3]),[c,1.25,z],S,0)}};
wand(-1.95,-.62,-14.5);wand(.62,1.95,-14.5);wand(-1.95,1.95,-18.4);wand(-14.5,-18.4,-1.95,1);wand(-14.5,-18.4,1.95,1);box(1.24,.4,.1,mat(pl[0]),[0,2.3,-14.5],S,0);
box(4.6,.12,4.6,mat('#7a3b2c'),[0,2.58,-16.45],S,0);mesh(new THREE.PlaneGeometry(3.9,3.9),mat('#8d7a63'),[0,.012,-16.45],S,[-Math.PI/2,0,0]);sign('FAHRRÄDER',1.3,.26,'#ffffff','#2a2d38',[0,2.32,-14.42]);
const tuer=new THREE.Group();tuer.position.set(-.6,0,-14.52);S.add(tuer);for(let i=0;i<4;i++)box(.285,2.06,.06,mat('#5f8f6a'),[.15+i*.3,1.04,0],tuer,0);for(const y of[.45,1.65])box(1.16,.12,.09,mat('#4a7355'),[.6,y,0],tuer,0);sph(.04,mat('#d9dde2'),[1.08,1.02,.06],tuer);sph(.04,mat('#d9dde2'),[1.08,1.02,-.06],tuer);
const rad=(x,y,z,ry,c)=>{const q=new THREE.Group();q.position.set(x,y,z);q.rotation.y=ry;S.add(q);for(const a of[-.5,.5]){mesh(new THREE.TorusGeometry(.31,.022,8,30),mat('#23252a'),[a,.33,0],q);for(let i=0;i<4;i++)cyl(.005,.005,.6,mat('#c5cbd1'),[a,.33,0],q,[0,0,i*Math.PI/4])}for(const[a,b,d,e]of[[-.5,.33,-.12,.72],[-.12,.72,.42,.72],[.5,.33,.42,.8],[-.05,.33,-.14,.82],[-.05,.33,.42,.72],[-.5,.33,-.05,.33]]){const l=Math.hypot(d-a,e-b);cyl(.02,.02,l,mat(c),[(a+d)/2,(b+e)/2,0],q,[0,0,-Math.atan2(d-a,e-b)])}box(.22,.05,.11,mat('#23252a'),[-.15,.85,0],q,.02);cyl(.015,.015,.4,mat('#c5cbd1'),[.42,.86,0],q,[Math.PI/2,0,0])};
rad(1.62,0,-17.3,Math.PI/2,'#e4473c');rad(-1.65,0,-15.6,Math.PI/2,'#2f7be0');box(.6,.5,.5,mat('#c79a5d'),[-1.3,.25,-17.95],S,.01);box(.5,.4,.45,mat('#b98a4e'),[-1.3,.7,-17.95],S,.01);
box(1.7,.05,.25,mat('#8a5a30'),[.6,1.75,-18.2],S,0);for(let i=0;i<4;i++)cyl(.07,.07,.2,mat(['#e4473c','#f2b632','#35a35a','#3f86d8'][i]),[.0+i*.36,1.88,-18.2],S);
cyl(.006,.006,.35,mat('#23252a'),[0,2.35,-16.6],S);const birne=sph(.07,new THREE.MeshBasicMaterial({color:'#ffe9a0'}),[0,2.14,-16.6],S);
// Figuren
const skin=mat('#f3c9a5'),slv=mat('#d8352f');
function hand(sd,thing){const q=new THREE.Group();cam.add(q);cyl(.052,.085,.62,slv,[sd*.09,-.33,.2],q,[-.55,0,sd*.22]);box(.1,.115,.05,skin,[0,0,0],q,.022);for(let i=0;i<4;i++)mesh(new THREE.CapsuleGeometry(.0135,.05,5,12),skin,[-sd*.052,.04-i*.028,.018],q,[0,0,Math.PI/2]);mesh(new THREE.CapsuleGeometry(.0155,.055,5,12),skin,[sd*.05,.055,.018],q,[0,0,sd*.35]);if(thing){thing.position.set(-sd*.005,.13,-.012+.0);q.add(thing)}q.visible=false;return q}

const I=person({hair:'#1d1618',brow:'#1d1618',shirt:'#a24bd0',pants:'#2f3a5c',skin:'#ebbf9a',bun:1}),A=person({hair:'#2e211a',brow:'#1d1410',shirt:'#2f7be0',stripe:1,pants:'#33363f',skin:'#cf9a70',curly:1}),L=person({hair:'#7a4a24',brow:'#5b3517',shirt:'#f2b632',pants:'#3b4a7a',skin:'#f1c7a8',cap:'#1fa67a'}),G1=person({hair:'#c98a3a',shirt:'#57a86a',pants:'#33363f',mullet:1});
const T=person({hair:'#a9a9b2',brow:'#7d7d88',shirt:'#7d8f5a',sleeve:'#efe9da',pants:'#5a4634',skin:'#f0c4a4',bald:1,glasses:1,stache:1,fat:1.12,shoes:'#3a2a20'});for(const s of[-1,1])sph(.1,mat('#a9a9b2'),[s*.2,-.01,-.09],T.hd,[.55,1.2,1.1]);box(.075,.36,.025,mat('#b23a3a'),[0,.3,.175],T.up,.01);
const mann=hc=>{const q=person({hair:hc,brow:'#15151a',shirt:'#2b2f3d',pants:'#23252f',skin:'#e3cdbf',shoes:'#101116',fat:1.04});box(.13,.24,.03,mat('#ffffff'),[0,.37,.165],q.up,.01);box(.05,.3,.02,mat('#17181c'),[0,.33,.185],q.up,.005);for(const s of[-1,1])box(.15,.085,.03,mat('#0c0d12'),[s*.085,.06,.25],q.hd,.02);box(.06,.015,.02,mat('#0c0d12'),[0,.075,.26],q.hd,0);return q};
const X1=mann('#1b1b20'),X2=mann('#5a5a62'),X3=mann('#1b1b20'),DU=person({hair:'#241a16',brow:'#1a120e',shirt:'#d8352f',pants:'#2c3550',skin:'#f3c9a5',quiff:1});
for(const q of[I,A,L,G1,T,X1,X2,X3,DU]){sc.add(q.g);q.hd.scale.setScalar(.8);q.hd.position.y=.78}

const hS=hand(-1),hS2=hand(1);
const ausT=ct(700,450,x=>{x.fillStyle='#ffffff';x.fillRect(0,0,700,450);x.fillStyle='#2458b8';x.fillRect(0,0,700,120);x.fillStyle='#fff';x.textAlign='center';x.font='900 70px Inter';x.fillText('STADTBÜCHEREI',350,85);x.fillStyle='#e3cdbf';x.fillRect(45,160,190,240);x.fillStyle='#1b1b20';x.fillRect(45,160,190,60);x.fillRect(65,255,150,38);x.fillStyle='#2b2f3d';x.fillRect(45,350,190,50);x.fillStyle='#17181c';x.textAlign='left';x.font='800 40px Inter';x.fillText('Abteilung:',270,225);x.font='900 52px Inter';x.fillText('MAHNUNGEN',270,290);x.font='800 34px Inter';x.fillText('Lächelt nie.',270,365)});
const ausw=new THREE.Group();sc.add(ausw);box(.35,.235,.008,mat('#ffffff'),[0,0,0],ausw,0);{const m=new THREE.Mesh(new THREE.PlaneGeometry(.34,.2186),new THREE.MeshBasicMaterial({map:ausT.t}));m.position.z=.006;ausw.add(m)}
const buT=ct(700,960,x=>{x.fillStyle='#c0392b';x.fillRect(0,0,700,960);x.strokeStyle='#ffd23d';x.lineWidth=14;x.strokeRect(36,36,628,888);x.fillStyle='#ffd23d';x.textAlign='center';x.font='900 116px Inter';x.fillText('NAMEN',350,230);x.fillText('RICHTIG',350,350);x.fillText('MERKEN',350,470);x.fillStyle='#fff';x.font='800 50px Inter';x.fillText('Für Anfänger',350,570);x.fillStyle='#fff';x.fillRect(200,660,300,190);x.fillStyle='#17181c';x.font='800 34px Inter';x.fillText('Stadtbücherei',350,710);x.font='900 46px Inter';x.fillStyle='#d3222a';x.fillText('Rückgabe',350,765);x.fillText('2006',350,820)});
const buch=new THREE.Group();sc.add(buch);box(.27,.37,.05,mat('#fffdf4'),[0,0,0],buch,0);box(.285,.39,.012,mat('#a93226'),[0,0,-.028],buch,0);{const m=new THREE.Mesh(new THREE.PlaneGeometry(.28,.384),new THREE.MeshBasicMaterial({map:buT.t}));m.position.z=.03;buch.add(m)}
const brT=ct(900,1200,x=>{x.fillStyle='#fffdf4';x.fillRect(0,0,900,1200);x.strokeStyle='rgba(90,90,110,.28)';x.lineWidth=5;for(let i=0;i<26;i++){x.beginPath();x.moveTo(h(i)*900,h(i+.2)*1200);x.lineTo(h(i+.4)*900,h(i+.6)*1200);x.stroke()}x.fillStyle='rgba(90,90,110,.07)';for(let i=0;i<12;i++){x.beginPath();x.moveTo(h(i+.1)*900,h(i+.5)*1200);x.lineTo(h(i+.3)*900,h(i+.7)*1200);x.lineTo(h(i+.8)*900,h(i+.9)*1200);x.fill()}x.fillStyle='#17181c';x.textAlign='center';x.font='800 62px Inter';x.fillText('An: MEHMET',450,170);x.fillText('von der Stadtbücherei',450,250);x.fillStyle='#d3222a';x.font='900 150px Inter';x.fillText('LETZTE',450,490);x.font='900 128px Inter';x.fillText('WARNUNG!',450,640);x.fillStyle='#17181c';x.font='800 66px Inter';x.fillText('Dein Buch fehlt seit',450,810);x.fillText('3 Wochen!',450,900)});
const brief=new THREE.Group();cam.add(brief);{const m=new THREE.Mesh(new THREE.PlaneGeometry(.3,.4,10,14),new THREE.MeshBasicMaterial({map:brT.t,side:2}));const p=m.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,(h(i)-.5)*.016);brief.add(m)}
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
const J0=E('u1',-.1),J1=E('u1',.6),hop=t=>{const q=(t-J0)/(J1-J0);return q>0&&q<1?Math.sin(q*Math.PI)*.55:0};
const ein=E('u6',1.2),TA=E('u5',.5),TB=E('u12',.4),c0=[.1,1.46,-16.05],lT=[.25,1.5,-17.7],lX=[.05,1.52,-14.75],lIi=[-1.15,1.33,-16.5],lAi=[1.2,1.33,-16.5],lLi=[-.85,1.33,-17.45];
const KF=[[0,[0,1.5,2.6],[0,1.45,-6]],[J0,[0,1.5,1.3],[0,1.35,-8]],[J1,[0,1.46,-1.3],[0,1.3,-10]],[at('u2',-.1),[.0,1.46,-2.4],[1.6,1.3,-4.6]],[E('u2'),[0,1.46,-5.0],[1.6,1.3,-7.2]],[at('u3'),[0,1.46,-5.7],[-.9,1.2,-7.3]],[E('u3',-.1),[0,1.46,-5.8],[-.9,1.15,-7.3]],[E('u3',.35),[0,1.46,-5.8],[0,.05,-7.6]],[E('u3',1.0),[0,1.44,-6.0],[0,.6,-11]],[at('u4',.2),[0,1.46,-6.1],[0,1.5,-14.5]],[E('u4'),[0,1.46,-7.4],[0,1.5,-14.5]],[E('u4',1.5),[0,1.48,-12.0],[0,1.45,-14.5]],[TA,[0,1.48,-12.0],[0,1.45,-14.5]],[TA+.9,[0,1.48,-12.0],[.2,1.5,-16.6]],[E('u6',.1),[0,1.48,-12.0],[.2,1.5,-16.6]],[ein,c0,lT],[E('u9',.3),[.1,1.46,-16.2],lT],[at('u10',.2),c0,lIi],[E('u10',.1),c0,lIi],[at('u11',.35),c0,[.0,1.35,-14.6]],[E('u13',.2),c0,lX],[at('u14',.2),c0,lT],[E('u14',.2),c0,lT],[E('u14',.8),[.12,1.4,-16.35],[.22,1.26,-17.1]],[E('u15',.6),[.12,1.4,-16.4],[.22,1.26,-17.1]],[at('u16',.2),c0,lX],[E('u16',.1),c0,lX],[E('u16',.45),c0,[.06,1.37,-14.9]],[at('u17',.1),c0,[.06,1.37,-14.9]],[at('u17',.5),c0,lX],[E('u17',.2),c0,lX],[at('u18',.2),c0,lIi],[E('u18',.05),c0,lIi],[at('u19',.15),c0,lT],[E('u19',.2),c0,lT],[at('u20',.2),c0,lT],[at('u21'),c0,lT],[E('u21',.1),c0,lT],[at('u22',.15),c0,lLi],[E('u22',.05),c0,lLi],[at('u23',.35),[.03,1.5,-14.98],[.03,1.3,-17.3]],[E('u23',.7),[.03,1.5,-14.95],[.03,1.3,-17.3]],[at('u24',.2),c0,lX],[E('u25',.1),c0,lX],[E('u25',.7),c0,[0,1.3,-14.75]],[TL.dur,c0,[0,1.3,-14.75]]];
const ZF=[[0,72],[J1,74],[at('u2'),66],[E('u2'),66],[at('u3'),62],[E('u3',.35),64],[at('u4',.2),50],[E('u4'),42],[E('u4',1.5),62],[TA,58],[TA+.9,46],[E('u6'),40],[ein,58],[at('u8'),50],[E('u8'),40],[E('u9',.3),30],[at('u10',.2),64],[E('u10'),58],[at('u11',.35),58],[E('u12'),50],[TB+.9,58],[E('u13'),42],[at('u14',.2),50],[E('u14',.2),48],[E('u14',.8),44],[E('u15',.6),38],[at('u16',.2),54],[E('u16'),48],[E('u16',.45),33],[at('u17',.1),31],[at('u17',.5),52],[E('u17'),40],[at('u18',.2),64],[E('u18'),58],[at('u19',.15),42],[E('u19',.2),34],[at('u20',.2),50],[at('u21'),46],[E('u21'),34],[at('u22',.15),58],[E('u22'),50],[at('u23',.35),82],[E('u23',.7),78],[at('u24',.2),50],[E('u24'),40],[E('u25'),36],[E('u25',.7),58],[TL.dur,56]];
const zoom=t=>{let i=ZF.findIndex(k=>k[0]>t);if(i<0)i=ZF.length-1;const a=ZF[Math.max(0,i-1)],b=ZF[i];return mix(a[1],b[1],ss(0,1,(t-a[0])/Math.max(.001,b[0]-a[0])))};
const talk=(who,s)=>{const l=TL.lines.find(l=>s.t>=l.s&&s.t<l.e);return l&&(l.who==who||l.who=='C'&&'AIL'.includes(who))?cl(s.env*1.15):0};
function world(s){const t=s.t;let i=KF.findIndex(k=>k[0]>t);if(i<0)i=KF.length-1;const a=KF[Math.max(0,i-1)],b=KF[i],u=ss(0,1,(t-a[0])/Math.max(.001,b[0]-a[0]));const p=V(...a[1]).lerp(V(...b[1]),u),sp=V(...a[1]).distanceTo(V(...b[1]))/Math.max(.1,b[0]-a[0]);
 const da=V(...a[2]).sub(V(...a[1])),db=V(...b[2]).sub(V(...b[1]));const ya=Math.atan2(da.x,da.z);let yb=Math.atan2(db.x,db.z);while(yb-ya>Math.PI)yb-=2*Math.PI;while(ya-yb>Math.PI)yb+=2*Math.PI;const pa=Math.atan2(da.y,Math.hypot(da.x,da.z)),pb=Math.atan2(db.y,Math.hypot(db.x,db.z)),y=mix(ya,yb,u),pi=mix(pa,pb,u);
 const bob=cl(sp-.3);p.y+=Math.abs(Math.sin(t*9.5))*.06*bob+hop(t)+.006*Math.sin(t*1.7);const nerv=t>at('u11')&&t<at('u14')?.004:0;cam.position.copy(p);cam.lookAt(p.clone().add(V(Math.sin(y)*Math.cos(pi),Math.sin(pi)+nerv*Math.sin(t*23),Math.cos(y)*Math.cos(pi))));cam.fov=zoom(t);cam.updateProjectionMatrix();cam.rotateZ(.012*Math.sin(t*3.7)*bob+.004*Math.sin(t*1.1));

 const mL=talk('L',s),mI=talk('I',s),mA=talk('A',s),mT=talk('T',s),mX=talk('X',s),drin=t>ein-.45,q_=[p.x,0,p.z];
 // Licht: draußen Sonne, drinnen dunkel, mit offener Tür heller
 const offen=ss(TB,TB+.6,t),lx=drin?mix(1.0,1.75,offen):2.1;hemi.intensity=lx;sun.intensity=drin?mix(.35,.8,offen):1.25;birne.visible=true;
 const inn=t>TA&&t<ein?1:0;tuer.rotation.y=1.5*(t<ein?ss(TA,TA+.9,t):t<TB?1-ss(ein,ein+.3,t):ss(TB,TB+.6,t));
 const steh=(q,pos,ziel,o)=>{q.g.scale.setScalar(.88);q.pose({pos,ry:ziel==null?Math.PI:face(pos,{x:ziel[0],z:ziel[1]}),blink:(t*.37+pos[0])%1<.03?1:0,lid:.2,brow:.5,...o})};
 const me=[p.x,p.z],lauf=t<at('u3',.1)?walk(t,3.3,.34):t>E('u4',.1)&&t<E('u4',1.5)?walk(t,2.6,.3):null,arm=lauf?{hl:[-.3,1.05+.12*Math.sin(t*10),.3*Math.sin(t*10)],hr:[.3,1.05-.12*Math.sin(t*10),-.3*Math.sin(t*10)],lean:.12}:{};
 const chor=t>at('u23')&&t<E('u23',.6)?{hl:[-.42,1.24+.06*Math.sin(t*9),.28],hr:[.42,1.24-.06*Math.sin(t*9),.28],smile:1}:{},raus=t>J1;
 for(const q of[I,A,L])q.g.visible=drin||raus;
 if(!drin){const z=Math.max(p.z,-12.2),stop=t>E('u4',1.4);
  steh(A,[mix(.6,1.15,ss(J1,at('u2'),t)),0,z-(stop?.0:.95)],t>at('u2',-.2)&&t<E('u2',.2)?me:stop?[0,-14.5]:null,{mouth:mA,smile:.8,...lauf||{},...arm});
  steh(L,[-.75,0,z-1.75+(stop?1.0:0)],t>at('u3',-.2)&&t<E('u3',.1)?me:stop?[0,-14.5]:null,{mouth:mL,smile:.8,...lauf||{},...arm,...(t>at('u3')&&t<E('u3',.4)?{hr:[.42,.75,.42]}:{})});
  steh(I,[-1.35,0,z-(stop?.2:.4)],stop?[0,-14.5]:null,{mouth:mI,...lauf||{},...arm,...(t>at('u4')&&t<E('u4',.1)?{hr:[.15,1.4,.6]}:{})})}
 else{const zu=ss(E('u22'),at('u23',.25),t)*(1-ss(E('u23',.7),at('u24',.2),t)),zT=t<at('u11')||t>at('u14',-.2)&&t<at('u16')||t>at('u19')&&t<at('u22'),z=zT?[.25,-17.6]:[0,-14.6];
  steh(I,[mix(-1.15,-.78,zu),0,mix(-16.6,-17.0,zu)],t>at('u10',-.2)&&t<E('u10',.2)||t>at('u18',-.2)&&t<E('u18',.1)?(t<at('u11')?me:[.25,-17.6]):t>at('u23',-.2)&&t<at('u24')?me:z,{mouth:mI,brow:.8,smile:t>at('u15')?.9:-.2,lid:t>at('u15')?.3:.1,...(t>at('u18')&&t<E('u18')?{hr:[.12,1.35,.5]}:{}),...chor});
  steh(A,[mix(1.2,.86,zu),0,mix(-16.6,-16.95,zu)],t>at('u23',-.2)&&t<at('u24')?me:z,{mouth:mA,brow:.8,smile:t>at('u15')?1:-.1,...chor});
  steh(L,[mix(-.85,-.3,zu),0,mix(-17.5,-17.75,zu)],t>at('u22',-.2)&&t<at('u24')?me:z,{mouth:mL,brow:.6,smile:t>at('u22')&&t<at('u23')?-.6:.7,angry:t>at('u22')&&t<at('u23')?.8:0,...(t>at('u22',-.1)&&t<E('u22',.1)?{hl:[-.08,1.15,.28],hr:[.08,1.15,.28]}:{}),...chor})}
 // Lehrer
 {const T0=[.28,0,-17.65],h0=t>at('u14')&&t<at('u16'),froh=t>at('u19');T.g.visible=t>TA-.1;
 T.pose({pos:T0,ry:t>at('u12')&&t<at('u13',.6)?.05:t>at('u21',-.1)&&t<at('u22',.8)?face(T0,{x:-.85,z:-16.6})*.9:face(T0,p),mouth:mT,brow:froh?.5:1,lid:froh?.35:.05,eye:t>at('u11')&&t<at('u13')?1.2:1.05,smile:froh?1:-.8,blink:(t*.31)%1<.03?1:0,head:[t>at('u8',.4)&&t<at('u10')?.18:.05*Math.sin(t*9)*mT,0,.04+(froh?0:.012*Math.sin(t*29))],
  hl:t<ein?[-.05,1.2,.3]:h0?[-.13,1.2,.5]:froh&&t<at('u23')?[-.4,1.2+.04*Math.sin(t*6),.25]:t<at('u14')?[-.1,1.0,-.24]:[-.33,.8,.08],hr:t<ein?[.03,1.42,.32]:h0?[.13,1.2,.5]:t>at('u20',-.1)&&t<at('u22')?[.3,1.35+.05*Math.sin(t*5),.42]:t<at('u14')?[.1,1.0,-.24]:[.33,.8,.08]});
 buch.visible=drin&&t>at('u14',.1);if(t<at('u16',.1)){const q=ss(at('u14',.1),at('u14',.5),t);buch.position.copy(T.g.localToWorld(V(0,mix(1.0,1.25,q),mix(.3,.56,q))));buch.lookAt(p.x,p.y,p.z)}}
 // Männer: laufen erst in die falsche Richtung, dann stehen sie in der Tür
 {const k=t<at('u6'),q=t-at('u2',-.3),tp=ss(TB+.5,TB+1.3,t);const los=t>at('u11');
 const pos1=k?[mix(3,9,cl(q/3)),0,-9.5]:[0,0,mix(-13.7,-14.5,tp)];X1.g.visible=k?q>0&&q<3:los;const lk=k?walk(t,3.6,.34):tp>0&&tp<1?walk(t,2,.2):{};const z=t>at('u16',.1)&&t<at('u17',.7),br=t>E('u25',.2);
 X1.pose({pos:pos1,ry:k?Math.PI/2:t<at('u15')?face(pos1,{x:.28,z:-17.6}):t>at('u17')&&t<at('u18')||t>at('u18')&&t<at('u24',-.1)?face(pos1,{x:.28,z:-17.6}):face(pos1,p),mouth:mX,angry:.4,smile:-.4,head:[.02,.02*Math.sin(t*2),t>at('u24')&&t<at('u25')?.16:0],hl:[-.33,.8,.08],hr:z?[-.03,1.22,.42]:t>at('u13')&&t<at('u14')||t>at('u17',.7)&&t<at('u18')?[.12,1.15,.5]:t>at('u25',.1)&&t<E('u25',.5)?[.05,1.15,.45]:[.33,.8,.08],...lk});
 ausw.visible=z&&!k;if(ausw.visible){ausw.position.copy(X1.g.localToWorld(X1.A[1].ha.clone())).add(V(0,.13,-.05));ausw.lookAt(p)}
 if(buch.visible&&t>=at('u16',.1)){buch.position.copy(X1.g.localToWorld(V(-.36,.86,.12)));buch.rotation.set(0,Math.PI,0);buch.visible=t>at('u17')}
 [[X2,.7,-13.2,.35],[X3,-.7,-13.1,.7]].forEach(([m,x,z_,d])=>{const ps=k?[mix(3,9,cl((q-d)/3)),0,-9.5-d]:[x,0,z_];m.g.visible=k?q>d&&q<3:los;m.pose({pos:ps,ry:k?Math.PI/2:face(ps,p),smile:-.8,angry:.3,hl:[-.08,.9,.24],hr:[.08,.9,.25],...(k?walk(t+d,3.6,.34):{})})})}
 DU.g.visible=G1.g.visible=false;
 // Hände: am Fensterrahmen, Türgriff, Brief
 hS.visible=hS2.visible=brief.visible=false;
 {const q=ss(J0-.45,J0-.1,t)*(1-ss(J0+.15,J0+.45,t));if(q>0){hS.visible=hS2.visible=true;hS.position.set(-.17,mix(-.6,-.2,q),-.5);hS2.position.set(.17,mix(-.6,-.2,q),-.5);hS.rotation.set(-.5,0,.2);hS2.rotation.set(-.5,0,-.2)}}
 {const a=E('u25',.25),q=ss(0,.35,t-a)*(1-ss(at('q1',-.3),at('q1',.15),t));if(q>0){const k=ss(.1,.6,t-a);brief.visible=hS.visible=hS2.visible=true;brief.position.set(0,mix(-.6,.02,q),-.6);brief.scale.set(1,mix(.3,1,k),1);brief.rotation.set(-.06,0,.02*Math.sin(t*2));for(const[o,sd]of[[hS,-1],[hS2,1]]){o.position.set(sd*.15,mix(-.75,-.2,q),-.53);o.rotation.set(-.1,0,-sd*.12+.012*Math.sin(t*23))}}}
}
// ---------- Bedienoberfläche
const tx=(s,x,y,sz,c,o={})=>{g.font=`${o.w||900} ${sz}px Inter`;g.textAlign=o.a||'center';g.textBaseline='middle';g.lineJoin='round';if(o.st){g.lineWidth=o.st;g.strokeStyle=o.sc||'#0c0d12';g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)};
const pill=(x,y,w,hh,r_,c)=>{g.beginPath();g.roundRect(x,y,w,hh,r_);g.fillStyle=c;g.fill()};
const COL={L:'#8ff0b8',D:'#9fd0ff',T:'#ffa94d',A:'#7fc4ff',I:'#e6a6ff',X:'#ff6b60'};COL.D='#ffe14d';COL.C='#ffffff';
const caps=[];for(const l of TL.lines){let c=[];l.words.forEach((w,i)=>{c.push(w);const nx=l.words[i+1],len=c.map(x=>x.w).join(' ').length;if(!nx||(/[.!?]$/.test(w.w)&&!/^\.+$/.test(w.w)&&!/\d/.test(w.w))||len+nx.w.length>21){caps.push({s:c[0].s,e:nx?nx.s:l.e+.25,x:c.map(x=>x.w).join(' '),who:l.who});c=[]}})}
const pop=(t,t0,d=.22)=>{const q=cl((t-t0)/d);return q<=0?0:q>=1?1:1+Math.sin(q*Math.PI)*.12-(1-q)**3};
const sc2=(x,y,s,f)=>{if(s<=0)return;g.save();g.translate(x,y);g.scale(s,s);f();g.restore()};
function hud(s){const t=s.t;pill(468,112,144,54,14,'rgba(20,21,28,.82)');tx('TEIL 3',540,141,30,'#fff');
 const f0=at('u7',.1),fe=f0+3;if(t>f0&&t<fe){const x=mix(-420,36,ss(0,.3,t-f0))-460*ss(fe-.3,fe,t),done=t>f0+1.4;pill(x,300,390,82,41,'rgba(20,21,28,.88)');g.beginPath();g.arc(x+43,341,27*(done&&t<f0+1.6?1.2:1),0,7);g.fillStyle=done?'#fff':'#fe2c55';g.fill();g.lineWidth=6;g.lineCap='round';g.strokeStyle=done?'#fe2c55':'#fff';g.beginPath();if(done){g.moveTo(x+31,342);g.lineTo(x+40,351);g.lineTo(x+56,332)}else{g.moveTo(x+30,341);g.lineTo(x+56,341);g.moveTo(x+43,328);g.lineTo(x+43,354)}g.stroke();tx('Folg für mehr',x+88,342,37,'#fff',{a:'left',w:800})}
 if(t<at('u2',-.2)){const k=1-ss(-.3,0,t-at('u2',-.2));sc2(540,310,k,()=>{tx('DEIN LEHRER IST WEG',0,-46,84,'#fff',{st:20});tx('TEIL 3: DAS FINALE',0,58,70,'#ffe14d',{st:18})})}
 {const k=at('u11',.15);if(t>k&&t<k+1.2)for(let i=0;i<3;i++)sc2(330+i*210,440+(i%2)*90,pop(t,k+i*.29),()=>{g.rotate((i-1)*.09);tx('BUMM',0,0,92,'#fff',{st:20})})}
 {const st_=(a,b,s_,c)=>{if(t>a&&t<b)sc2(540,400,pop(t,a),()=>{g.rotate(-.04);g.font='900 78px Inter';const w=g.measureText(s_).width+90;pill(-w/2,-62,w,124,30,c);tx(s_,0,4,78,'#fff')})};
  st_(at('u20',.3),E('u20',.2),'✓ NAMEN: 3 VON 4','#1f9d55');st_(E('u21',.02),at('u22',.1),'✗ KEVIN?!','#dc3131');st_(E('u17',-.75),at('u18',.1),'1.000 €','#dc3131')}
 const c=caps.find(c=>t>=c.s&&t<c.e);if(c)sc2(540,1345,mix(.9,1,cl((t-c.s)/.08)),()=>{g.font='900 64px Inter';const k=Math.min(1,960/g.measureText(c.x).width);tx(c.x,0,0,64*k,COL[c.who],{st:15})});
 const q=P.q1.s,q2=P.q2.s;if(t>=q){g.fillStyle=`rgba(14,14,20,${.62*ss(0,.3,t-q)+(t>q2?.14:0)})`;g.fillRect(0,0,1080,1920);
  if(t<q2){sc2(540,560,pop(t,q+.1),()=>{tx('WAS WÜRDEST',0,-48,96,'#fff',{st:18});tx('DU TUN?',0,58,96,'#ffe14d',{st:18})});const B_=(y,t0,c,s_,ic)=>sc2(540,y,pop(t,t0),()=>{pill(-430,-72,860,144,34,c);g.beginPath();g.arc(-345,0,46,0,7);g.fillStyle='#fff';g.fill();g.strokeStyle=c;g.lineWidth=10;g.lineCap=g.lineJoin='round';g.beginPath();if(ic){g.moveTo(-368,0);g.lineTo(-324,0);g.moveTo(-342,-20);g.lineTo(-322,0);g.lineTo(-342,20)}else{g.moveTo(-364,2);g.lineTo(-350,17);g.lineTo(-324,-16)}g.stroke();tx(s_,40,3,64,'#fff')});B_(800,q+.5,'#2f6fe0','WEGRENNEN',1);sc2(540,928,pop(t,q+.85),()=>tx('ODER',0,0,42,'#ffe14d',{st:10}));B_(1056,q+1,'#dc3131','BEZAHLEN',0);sc2(540,1200,pop(t,q+1.5),()=>tx('Schreib es in die Kommentare',0,0,46,'#fff',{st:12,w:800}))}
  else{sc2(540,690,pop(t,q2),()=>{tx('NEUE',0,-56,124,'#fff',{st:20});tx('GESCHICHTE?',0,76,124,'#ffe14d',{st:20})});const d=t>q2+1.2;sc2(490,960,pop(t,q2+.35)*(d&&t<q2+1.4?1.1:1),()=>{pill(-210,-56,420,112,56,d?'rgba(40,41,50,.95)':'#fe2c55');tx(d?'✓ GEFOLGT':'+ FOLGEN',0,3,52,'#fff')});sc2(780,960,pop(t,q2+.5)*(d&&t<q2+1.4?1.25:1),()=>{g.beginPath();g.moveTo(0,36);g.bezierCurveTo(-70,-14,-40,-62,0,-26);g.bezierCurveTo(40,-62,70,-14,0,36);if(d){g.fillStyle='#fe2c55';g.fill()}else{g.lineWidth=8;g.strokeStyle='#fff';g.stroke()}});sc2(540,1080,pop(t,q2+.6),()=>tx('Folgen & liken für mehr',0,0,46,'#fff',{st:12,w:800}))}}}
window.render=f=>{const t=f/30,s={t,env:TL.env[f]||0};world(s);qm.uniforms.w.value=Math.floor(f/5)*1.7;r.setRenderTarget(tC);r.render(sc,cam);sc.overrideMaterial=nm;const bg=sc.background;sc.background=null;r.setRenderTarget(tN);r.setClearColor(0,1);r.clear();r.render(sc,cam);sc.overrideMaterial=null;sc.background=bg;r.setRenderTarget(null);r.render(Q,qc);g.globalAlpha=1;g.drawImage(gl,0,0,1080,1920);hud(s);return out};
window.shots=TL.lines.map((l,i,a)=>[l.id,l.s,a[i+1]?.s??TL.dur]);
