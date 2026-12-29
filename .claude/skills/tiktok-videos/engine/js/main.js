import * as W from './world.js';
const {THREE,V,h,cl,mix,ss,mat,mesh,box,cyl,sph,label,person,walk,bag,tree,car,house,sausage,blobs,stage,wheel,window_,texMat}=W;
const TL=window.TL,EP=TL.ep,RW=window.RW||1080,RH=RW*16/9;
const gl=document.createElement('canvas'),S=stage(gl,RW,RH),{sc,cam,hemi,sun,L}=S;
const out=document.createElement('canvas');out.width=1080;out.height=1920;document.body.append(out);const g2=out.getContext('2d');
const P=Object.fromEntries(TL.lines.map(l=>[l.id,l]));
const RONNY={hair:'#e0a93b',brow:'#a8701c',shirt:'#1fa67a',pants:'#3b4a7a',mullet:1,stache:1,bare:1,sleeve:'#1fa67a'};
const set=(n)=>{const g=new THREE.Group();g.visible=false;sc.add(g);sets[n]=g;return g},sets={};
const BG={sky:'#8fcdf2'};
const fx=blobs(sc,700,new THREE.MeshBasicMaterial({toneMapped:false})),solid=blobs(sc,500,new THREE.MeshStandardMaterial({roughness:.8})),conf=blobs(sc,400,new THREE.MeshStandardMaterial({roughness:.6,side:THREE.DoubleSide}),new THREE.BoxGeometry(1,1,.15));
const glow=new THREE.Mesh(new THREE.CircleGeometry(1,48),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{c:{value:new THREE.Color('#f0f')},a:{value:.8}},vertexShader:'varying vec2 v;void main(){v=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 v;uniform vec3 c;uniform float a;void main(){float r=length(v);gl_FragColor=vec4(c*a*pow(max(0.,1.-r),1.5),1.);}'}));glow.rotation.x=-Math.PI/2;glow.visible=false;sc.add(glow);
const R=person(EP=='grill'?{...RONNY,apron:1}:RONNY);sc.add(R.g);
let X={};
const beat=t=>(t-P.drop.s)/(60/128);
const PC=['#ff2fa0','#21e6c1','#ffb300','#7c4dff','#3dff6e','#ff5722'];
const F={}; // Bildzustand
const at=(p,l,fov=42)=>{F.p=V(...p);F.l=V(...l);F.fov=fov};
const talk=(who,s)=>{const l=TL.lines.find(l=>s.t>=l.s&&s.t<l.e);return l&&l.who[0]==who?cl(s.env*1.15):0};
const ov=(t,c='y')=>F.ov={t,c};
const blink=t=>{const q=(t*.37)%1;return q<.035?1:0};
const RP=(s,p)=>R.pose({blink:blink(s.t),mouth:talk('R',s),...p});
const dance=(t,k=0,o={})=>{const b=beat(t)*Math.PI,s=Math.sin(b+k),c=Math.cos(b*.5+k);return{hip:-.05-.05*Math.abs(s),sway:.07*s,roll:-.12*s,twist:.3*c,hl:[-.42,1.55+.3*s,.22],hr:[.42,1.55-.3*s,.22],fl:[-.18,Math.max(0,s)*.1,0],fr:[.18,Math.max(0,-s)*.1,0],head:[.12*Math.abs(s),.2*c,.12*s],mouth:.6,smile:1,...o}};
function party(s,ctr,r=5){const b=Math.floor(beat(s.t)),c=PC[((b%6)+6)%6],c2=PC[(b+3)%6],pu=1-((beat(s.t)%1+1)%1)*.55;F.party=1;hemi.intensity=.16;sun.intensity=.3;F.bg='#160b2e';F.env=.16;
 L[0].color.set(c);L[0].intensity=26*pu;L[0].position.set(ctr[0]-1.6,ctr[1]+2.5,ctr[2]+1.9);L[1].color.set(c2);L[1].intensity=20*pu;L[1].position.set(ctr[0]+1.9,ctr[1]+1.6,ctr[2]+1.4);
 glow.visible=true;glow.position.set(ctr[0],ctr[1]+.03,ctr[2]);glow.scale.setScalar(r*.6);glow.material.uniforms.c.value.set(c);glow.material.uniforms.a.value=.9*pu;
 for(let i=0;i<46;i++){const y=(h(i+.4)*4+s.t*(.3+h(i)*.5))%4;fx.put(V(ctr[0]+(h(i)-.5)*r*1.5,ctr[1]+y,ctr[2]+(h(i+.7)-.5)*3),.018+.02*h(i+.9),PC[i%6])}}
function confetti(s,c,t0,n=150){const q=s.t-t0;for(let i=0;i<n;i++){const a=h(i)*6.28,v=1+h(i+.2)*2.2;const y=c[1]+3.6*q*(.5+h(i+.6)*.6)-2.0*q*q*.9;conf.put(V(c[0]+Math.cos(a)*v*q*.8,Math.max(c[1]-1.2,y),c[2]+Math.sin(a)*v*q*.5),.035,PC[i%6],[q*6*h(i+.1),q*5*h(i+.3),i])}}
// ------- EPISODE 1
function buildE(){
 let g=set('street');const road=mesh(new THREE.PlaneGeometry(60,9),texMat('#6d737d','#3f444c',7),[0,0,4],g,[-Math.PI/2,0,0]);road.material.map.repeat.set(22,3.3);box(60,.14,3.5,texMat('#d8d5cd','#b8b4aa',8),[0,.03,-2.2],g,0);box(60,.16,.18,'#f1efe9',[0,.04,-.4],g,.02);
 for(let i=-8;i<9;i++)box(1.5,.012,.13,'#ffffff',[i*3.2,.004,4.6],g,0);
 house(0,7,'#f3dcae',null,g);house(-7.6,8,'#f1b9a5',['BÄCKEREI','#e08a2c'],g);house(8,8.6,'#bcd6e8',['KIOSK','#3f86d8'],g);house(-16,8.4,'#e9e4d6',['FRISEUR','#d6336c'],g);house(17,8.6,'#cfe3c0',['DÖNER','#e4472e'],g);
 box(1.25,2.3,.12,'#2f6b4f',[0,1.2,-3.95],g,.03);box(1.5,.12,.6,'#f3efe6',[0,2.5,-3.75],g,.03);label('17',.32,.28,'#2458b8','#fff',[1.0,2.0,-3.93],g);
 // Fenster von Frau Krause
 box(1.7,1.55,.08,mat('#26364d',.3),[2.45,1.75,-3.96],g,.01);for(const x of[1.6,3.3])box(.09,1.7,.55,'#ffffff',[x,1.75,-3.75],g,.02);box(1.85,.1,.6,'#ffffff',[2.45,2.6,-3.75],g,.02);box(1.95,1.0,.75,'#f3dcae',[2.45,.5,-3.62],g,.01);box(2.0,.09,.85,'#f3efe6',[2.45,1.02,-3.6],g,.03);
 for(let i=0;i<9;i++)sph(.085,['#e53935','#ffd54f','#ff8a80'][i%3],[1.65+i*.2,1.12,-3.25],g);box(1.9,.13,.14,'#a0522d',[2.45,1.03,-3.24],g,.03);
 tree(-4.6,-1.4,g);tree(6.3,-1.4,g);X.car=car('#f2b632',g,true);X.car.position.set(.9,0,1.3);const c2=car('#4d8fe0',g);c2.position.set(6.3,0,1.3);const c3=car('#e4572e',g);c3.position.set(-7.5,0,1.3);
 // Schlüssel auf dem Autodach
 const k=X.key=new THREE.Group();mesh(new THREE.TorusGeometry(.055,.014,10,24),mat('#ffd54f',.2,.7),[0,0,0],k);box(.17,.025,.02,mat('#ffd54f',.2,.7),[.13,0,0],k,.006);box(.02,.05,.02,mat('#ffd54f',.2,.7),[.18,-.025,0],k,.004);box(.02,.04,.02,mat('#ffd54f',.2,.7),[.14,-.02,0],k,.004);box(.09,.13,.03,'#e53935',[-.09,-.06,0],k,.02);k.scale.setScalar(2.1);g.add(k);
 // Treppenhaus
 g=set('stairs');const wall=mat('#f0e3c4',.95),wl=mat('#8fb8a8',.8),st=mat('#cbbfae',.8);
 box(16,9,.2,wall,[2,3,-1.15],g,0);for(let i=0;i<10;i++){box(.42,.24*(i+1)+.0,1.9,st,[.2+i*.4,.12*(i+1),-.05],g,.015);box(.44,.035,1.94,'#8b6f56',[.2+i*.4,.24*(i+1),-.05],g,.01)}
 box(5,.24,1.9,st,[-2.5,-.12,-.05],g,.01);box(5,2.4,1.9,st,[6.5,1.2,-.05],g,.01);box(16,.2,8,'#9c8f80',[2,-.34,3],g,0);
 const sl=Math.atan2(2.4,4);box(4.7,.1,.03,wl,[2,1.75,-1.03],g,.01,[0,0,sl]);
 for(let i=0;i<=10;i+=2)cyl(.018,.018,.85,mat('#3b3f46',.4,.4),[i*.4,.24*i+.42,.86],g);box(4.75,.06,.07,'#8b4f2b',[2,2.08,.86],g,.03,[0,0,sl]);
 X.fl=[1,2,3,4].map(n=>{const a=label(n+'. STOCK',1.3,.42,'#2f6b4f','#fff',[1.0,3.0,-1.03],g);return a});
 box(1.0,1.5,.08,'#ffffff',[4.4,4.3,-1.03],g,.02);box(.85,1.35,.09,new THREE.MeshBasicMaterial({color:'#bfe6ff'}),[4.4,4.3,-1.02],g,.01);
 box(.95,2.05,.08,'#7a4a2e',[-3.3,1.02,-1.02],g,.02);sph(.04,mat('#e6c35c',.2,.8),[-2.95,1,-.95],g);
 // oberster Stock
 g=set('top');box(12,.2,6,texMat('#c9b79c','#a8957a',3),[0,-.1,1],g,0);box(12,6,.2,wall,[0,3,-1.1],g,0);box(12,.1,.03,'#8b6f56',[0,.05,-.98],g,.01);
 box(1.15,2.25,.1,'#ffffff',[-.9,1.12,-1],g,.02);box(.98,2.1,.12,'#2f6b4f',[-.9,1.05,-.98],g,.02);for(const y of[.6,1.5])box(.68,.65,.02,'#3b8363',[-.9,y,-.91],g,.01);sph(.045,mat('#e6c35c',.2,.8),[-.52,1.02,-.88],g);label('RONNY',.34,.12,'#f5e6c0','#333',[-.9,1.95,-.9],g);box(.9,.03,.5,'#b0413e',[-.9,.02,-.55],g,.01);
 label('5. STOCK',1.1,.36,'#2f6b4f','#fff',[.15,2.75,-.98],g);
 box(1.5,2.4,.1,mat('#9aa3ad',.35,.5),[1.35,1.2,-1],g,.02);box(1.2,2.15,.1,new THREE.MeshBasicMaterial({color:'#ffe9b8'}),[1.35,1.08,-.98],g,0);X.dl=box(.6,2.15,.05,mat('#c3cad2',.25,.6),[1.05,1.08,-.62],g,.01);X.dr=box(.6,2.15,.05,mat('#c3cad2',.25,.6),[1.65,1.08,-.62],g,.01);
 for(const x of[.68,2.02])box(.14,2.4,.55,mat('#9aa3ad',.35,.5),[x,1.2,-.75],g,.01);box(1.5,.22,.55,mat('#9aa3ad',.35,.5),[1.35,2.3,-.75],g,.01);
 X.def=label('AUFZUG\nDEFEKT',.72,.42,'#ffffff','#d32f2f',[1.35,1.5,-.57],g,{border:1,rot:[0,0,-.07]});
 X.K=person({hair:'#c9c9d2',brow:'#9a9aa5',shirt:'#8e5bb5',pants:'#6b4b86',bun:1,glasses:1,fat:1.12,skin:'#f2cdb4'});sc.add(X.K.g);
 X.B=person({hair:'#3a2a20',shirt:'#e4572e',pants:'#333',skin:'#c98f66',brow:'#2a1c14'});sc.add(X.B.g);X.C=person({hair:'#7a2f1b',shirt:'#3f86d8',stripe:1,skin:'#f1c7a8',brow:'#7a2f1b'});sc.add(X.C.g);
 X.bags=[...Array(18)].map((_,i)=>{const b=bag(i);sc.add(b);return b});
 const m=X.melon=new THREE.Group();sph(.17,'#3c9a45',[0,0,0],m);for(let i=0;i<6;i++)mesh(new THREE.TorusGeometry(.169,.008,6,30),'#1f6b2c',[0,0,0],m,[0,i*Math.PI/6,0]);sc.add(m);
}
const put=(o,p,r=[0,0,0],s=1)=>{o.visible=true;o.position.set(...p);o.rotation.set(...r);o.scale.setScalar(s)};
// Tüten an Ronnys Armen, Hals und Kopf
function load(s,n=17,sw=1,c=R){c.g.updateMatrixWorld(true);const t=s.t;for(let i=0;i<n;i++){const b=X.bags[i];const side=i%2,k=Math.floor(i/2);let p;
  if(i==16){p=V(0,.63,.02).applyMatrix4(c.hd.matrixWorld);b.visible=true;b.position.copy(p);b.rotation.set(0,c.g.rotation.y+.2,.06*Math.sin(t*9));b.scale.setScalar(1);continue}
  const a=c.A[side],f=(k%4)/3.4;p=a.ha.clone().lerp(a.el,k<4?f:f*.9+.06);p.y-=k<4?-.03:.13;p.x+=(side?1:-1)*(k<4?.05:.17)*1;p.z+=(k%2?.1:-.08);p.applyMatrix4(c.g.matrixWorld);
  b.visible=true;b.position.copy(p);b.scale.setScalar(.95);b.rotation.set(Math.sin(t*8+i)*.13*sw,c.g.rotation.y+(h(i)-.5)*.9,Math.sin(t*7+i*2)*.12*sw)}}
const arms=(y=.98,j=0)=>({hl:[-.55,y+j,.18],hr:[.55,y-j,.18]});
const pile=(n=17)=>{for(let i=0;i<n;i++){const r=i<5?0:i<10?1:2;const q=i<5?i:i<10?i-5:i-10;if(r==2)put(X.bags[i],[-2.9+q*.33,.47+.0,3.0-(q%2)*.32+.05],[0,h(i),0]);else put(X.bags[i],[-.72+(r?.05:.0)+(h(i)-.5)*.1,.85+r*.27,.82+q*.23],[0,h(i)*.7+1.2,(h(i+.4)-.5)*.2])}};
const stairX=q=>[mix(-.9,4.6,q),Math.max(0,Math.min(2.4,(Math.floor(cl(q*5.5-.9,0,4.2)/.4))*.24+(q*5.5-.9>0?.12:0)))];
function climb(s,q0,q1,fast=1.5,extra={}){const q=mix(q0,q1,s.u),x=mix(-1.2,5,q),y=cl((x)*.6+.12,0,2.4);const w=walk(s.t,fast,.24);RP(s,{pos:[x,y,0],ry:Math.PI/2-.55,...w,fl:[w.fl[0],w.fl[1]*1.6+.02,w.fl[2]],fr:[w.fr[0],w.fr[1]*1.6+.02,w.fr[2]],...arms(1.02,.05*Math.sin(s.t*8)),lean:.12,brow:-.3,angry:.6,...extra});load(s);return[x,y]}
const floor=n=>X.fl.forEach((f,i)=>f.visible=i==n-1);
const SHOTS1=[
['a1',0,s=>{F.set='street';pile();RP(s,{pos:[-2.0,0,2.2],ry:-.25,hl:[-.62,1.25+.08*Math.sin(s.t*7),.3],hr:[.62,1.25+.08*Math.sin(s.t*7+1),.3],smile:1,brow:.6,head:[-.05,.2*Math.sin(s.t*3),0]});at([-3.3+s.u*.5,1.9,7.6-s.u*1.3],[-1.3,1.45,1],44);ov('17 TÜTEN. 1 VERSUCH.')}],
['a2',0,s=>{F.set='street';pile();RP(s,{pos:[-4.5,0,2]});at([-3.3+s.u*.6,1.7,3.6-s.u*.3],[-.95,.95,1.35],42);ov('17 TÜTEN')}],
['a2',.95,s=>{F.set='street';RP(s,{pos:[-.9,0,.7],ry:Math.PI,head:[-.6*s.u,0,0]});at([-1.8,1.1,7],[-.2,mix(1.6,12.5,ss(0,1,s.u)),-3],58);ov('5. STOCK','r')}],
['a2',1.95,s=>{F.set='top';put(X.def,[1.35,1.5,-.57],[0,0,-.07+.04*Math.sin(s.lt*9)*Math.exp(-s.lt*3)]);F.noR=1;at([1.2,1.5,mix(3.2,2.2,s.u)],[1.35,1.45,-1],40);ov('AUFZUG: DEFEKT','r')}],
['a3',0,s=>{F.set='street';pile();RP(s,{pos:[-2.0,0,2.2],ry:-.2,hl:[-.35,1.0,.12],hr:[.35,1.0,.12],smile:1,lid:.45,brow:.5*Math.sin(s.t*6),look:[.4*Math.sin(s.t*3),0],head:[0,.15*Math.sin(s.t*2),0]});at([-2.25,1.72,mix(4.3,3.4,s.u)],[-2.0,1.52,2.2],40)}],
['a4',0,s=>{F.set='street';pile();RP(s,{pos:[-2.0,0,2.2],ry:-.1,hl:[-.33,.98,.1],hr:[.36,1.62+.07*Math.sin(s.t*12),.34],angry:.4,brow:.4,head:[.06*Math.sin(s.t*10),0,.08*Math.sin(s.t*5)]});at([-1.75,1.65,3.75],[-1.98,1.56,2.2],42)}],
['b1',0,s=>{F.set='street';const k=ss(.2,1,s.u);const j=.012*Math.sin(s.t*55)*k;RP(s,{pos:[-2.1+j,0,2.6],ry:0,...arms(mix(.62,.98,k)),hip:mix(-.28,-.02,k),lean:mix(.35,0,k),angry:1,lid:.5,smile:-.4,mouth:.25*k,fl:[-.24,0,0],fr:[.24,0,0]});load(s,16,.3);at([-2.8,1.35,mix(6.6,5.7,s.u)],[-2.05,1.05,2.5],42);ov('VERSUCH 1')}],
['b2',0,s=>{F.set='street';RP(s,{pos:[-2.1,0,2.6],...arms(.98),eye:1.18,lid:.05,brow:1,mouth:.7,head:[.35,0,0]});load(s,16,.6);const q=s.lt+.05;X.bags[0].visible=false;
 for(let i=0;i<14;i++){const vx=(h(i)-.55)*2,vz=h(i+.3)*1.7;let y=.75+1.2*q*h(i+.5)-4.9*q*q;const gr=.075;if(y<gr)y=gr+Math.abs(Math.sin(q*9+i))*.12*Math.exp(-q*3);solid.put(V(-2.6+vx*q,y,2.9+vz*q),.075,['#ff9800','#e53935','#8bc34a','#ffc107'][i%4],[q*6,i,q*4])}
 at([-2.9,1.35,6.3],[-2.25,1.12,2.7],44);ov('VERSUCH 1: RATSCH!','r')}],
['b2b',0,s=>{F.set='street';F.noR=1;krause(s);at([mix(1.2,1.7,s.u),1.9,mix(1.2,-.3,s.u)],[2.45,1.8,-3.7],40)}],
['b3',0,s=>{F.set='street';F.noR=1;krause(s);at([2.2,1.95,-1.55],[2.45,1.85,-3.6],42)}],
['b4',0,s=>{F.set='street';RP(s,{pos:[-2.0,0,2.2],ry:.15,hl:[-.5,1.2,.4],hr:[.5,1.2,.4],angry:1,brow:-.2,head:[0,.45*Math.sin(s.t*17),0]});at([-1.8,1.65,mix(3.7,3.3,s.u)],[-1.98,1.56,2.2],42)}],
['c1',0,s=>{F.set='street';const n=Math.floor(mix(0,16.5,ss(.18,.72,s.u)))+(s.u>.8?1:0);RP(s,{pos:[-1.6,0,3.0],ry:.05,...arms(1.0,.02*Math.sin(s.t*20)),smile:.8,lid:.25,look:[s.u<.4?-.6:s.u<.7?.6:0,s.u>.75?1:0],brow:.6,hip:-.03*Math.abs(Math.sin(s.t*10))});if(n)load(s,Math.min(16,n),.7);if(s.u>.8){load(s,17,.5);X.bags[16].position.y+=.9*(1-ss(.8,.88,s.u))}at([-1.4,1.55,mix(7.2,6.4,s.u)],[-1.6,1.3,3],40);ov('VERSUCH 2')}],
['c2',0,s=>{F.set='stairs';floor(1);const[x,y]=climb(s,.1,.8);at([x+1.3,y+1.7,5.0],[x,y+1.35,0],46);ov('1. STOCK','g')}],
['c3',0,s=>{F.set='stairs';floor(2);const[x,y]=climb(s,.15,.5,1.1,{lid:.1,eye:1.1,smile:-.5});at([x+1.1,y+1.6,4.4],[x,y+1.4,0],44);ov('2. STOCK','y')}],
['c3',.95,s=>{F.set='stairs';floor(2);const w=.02*Math.sin(s.t*40);RP(s,{pos:[1.2,.75,0],ry:.0,...arms(1.02,w),lid:.05,eye:1.2,brow:1,mouth:.4,look:[1,-.6],head:[.1,.5,0]});load(s,17,.6);R.A[1].hand.material.color.set('#3f6ff2');R.A[0].hand.material.color.set('#3f6ff2');R.A[1].hand.scale.setScalar(1.25+.12*Math.sin(s.t*14));at([2.0,1.95,mix(2.9,2.4,s.u)],[1.55,1.95,0],42);ov('FINGER: BLAU','r')}],
['c4',0,s=>{F.set='stairs';floor(3);const[x,y]=climb(s,.5,.72,1.1,{});if(s.lt>1){}put(X.melon,[x-.25,y+1.0,.45]);at([x+1.2,y+1.6,4.7],[x,y+1.3,0],46);ov('3. STOCK')}],
['c4',1.45,s=>{F.set='stairs';floor(3);RP(s,{pos:[3.1,1.95,0],ry:-Math.PI/2+.7,...arms(.98),eye:1.25,lid:0,brow:1,mouth:.8,head:[.35,0,0]});load(s,17,.4);const q=s.lt,x=2.9-q*2.1,ph=(q*2.1/.8)%1,y=Math.max(.17,Math.floor(Math.max(0,x)/.4)*.24+.41)+.45*Math.abs(Math.sin(ph*Math.PI));put(X.melon,[x,y,.35],[0,0,q*9]);at([mix(3.0,x+.9,ss(.0,.5,s.u)),y+1.5,5.4],[mix(2.7,x+.5,ss(0,.5,s.u)),mix(2.9,y+.75,ss(0,.5,s.u)),0],52);ov('TSCHÜSS, MELONE!','r')}],
['d1',0,s=>{F.set='stairs';floor(3);const p=Math.sin(s.t*9);RP(s,{pos:[1.7,1.08,0],ry:.0,...arms(.92),lean:.18+.03*p,hip:-.05+.012*p,lid:.55,brow:.3,smile:-.6,mouth:.35+.2*p,head:[-.15,.1*Math.sin(s.t),.1],fl:[-.15,-.1,.0],fr:[.15,.05,0]});load(s,17,.4);for(let i=0;i<5;i++){const q=(s.t*1.1+i*.37)%1;solid.put(V(1.7+(i-2)*.16,2.95+.1*q-q*q*.9,.35),V(.022,.035,.022),'#6fc7ff')}at([1.8+.3*s.u,2.6,mix(4.7,4.1,s.u)],[1.7,2.35,0],44);ov('EINMAL ODER ZWEIMAL?\nAB IN DIE KOMMENTARE!')}],
['d2',0,s=>{F.set='stairs';floor(4);R.phones.visible=s.lt>1.1;const b=s.lt>1.1?Math.sin(s.t*13)*.12:0;RP(s,{pos:[1.2,.75,0],ry:.1,...arms(1.0),lid:s.lt>1.1?.55:.3,smile:s.lt>1.1?1:0,angry:.7,head:[b,0,b*.5]});load(s,17,.4);at([1.35,2.45,mix(3.9,2.8,s.u)],[1.2,2.35,0],42);ov('4. STOCK')}],
['drop',0,s=>{const c=Math.floor(beat(s.t)/2+1e-3)%11;R.phones.visible=true;const pt=s.t;const st=()=>{F.set='stairs';floor(4)};
 if(c==0||c==5||c==9){st();const q=((beat(pt)/2)%1);const[x,y]=climb({...s,u:q},.15+.05*c/9,.75,3.2,{smile:1,mouth:.7,angry:.8,lean:.25});party(s,[x,y,.3]);at([x+1.5,y+.9,4.0],[x,y+1.3,0],52)}
 else if(c==1||c==7){st();RP(s,{pos:[1.2,.75,0],ry:0,...dance(pt),hl:[-.55,1.15,.2],hr:[.55,1.15,.2]});load(s,17,1.6);party(s,[1.2,.75,.5]);at([1.2+.5*Math.sin(beat(pt)),1.5,3.0],[1.2,2.3,0],54)}
 else if(c==2||c==6){st();F.noR=c==2;X.on.push(X.K,X.B,X.C);X.K.pose({pos:[-1.6,0,.1],ry:.15,...dance(pt,1)});X.B.pose({pos:[-.75,0,-.3],ry:0,...dance(pt,2.4)});X.C.pose({pos:[-2.4,0,-.25],ry:.2,...dance(pt,4)});party(s,[-1.6,0,.6]);at([-1.5+.4*Math.sin(beat(pt)*.7),1.1,5.2],[-1.6,1.25,0],48);if(c==6)F.noR=1}
 else if(c==3||c==8){F.set='street';RP(s,{pos:[-1.9,0,3.2],ry:0,...dance(pt,0),twist:beat(pt)*3.14,hl:[-.6,1.2,0],hr:[.6,1.2,0]});R.g.rotation.y=beat(pt)*Math.PI;load(s,17,1);party(s,[-1.9,0,3.2],6);at([-2.6,.7,7.2],[-1.7,1.35,2.6],50)}
 else{F.set='top';RP(s,{pos:[0,0,.3],ry:0,...dance(pt)});R.g.position.y=.35*Math.abs(Math.sin(beat(pt)*Math.PI));load(s,17,1.4);X.on.push(X.K,X.B);X.K.pose({pos:[-1.0,0,-.3],...dance(pt,1)});X.B.pose({pos:[1.0,0,-.3],...dance(pt,3)});party(s,[0,0,.6]);at([0,1.0+.3*Math.sin(beat(pt)),5.4],[0,1.5,0],48)}
 if(s.lt<2.2)ov('TREPPENHAUS-MODUS: AN','g');else if(s.lt>6&&s.lt<9)ov('ALLE TANZEN!','y')}],
['e1',0,s=>{F.set='top';const j=Math.abs(Math.sin(s.lt*7))*.16;RP(s,{pos:[-.1,j,.5],hl:[-.52,1.5,.2],hr:[.52,1.5,.2],mouth:.8,smile:1,brow:1,fl:[-.16,0,0],fr:[.16,0,0]});load(s,17,1);confetti(s,[0,1.4,1],P.e1.s,190);at([.1,1.4,mix(6.0,5.2,s.u)],[0,1.4,0],44);ov('NEUER WELTREKORD!','g')}],
['e2',0,s=>{F.set='top';const p=Math.sin(s.t*16);RP(s,{pos:[-.55,0,.35],ry:.15,hl:[-.2,.85+.05*p,.2],hr:[.2,.85-.05*p,.2],eye:s.u>.55?1.25:1,lid:s.u>.55?0:.3,brow:s.u>.55?1:.2,look:[s.u>.55?0:.5*p,s.u>.55?0:-.8],smile:s.u>.55?-1:.5,head:[s.u>.55?0:.3,0,0],twist:.1*p});floorBags();at([-.3,1.55,mix(4.4,2.3,s.u)],[-.5,1.42,.2],42)}],
['e3',0,s=>{F.set='street';F.noR=1;X.key.position.set(.8,1.72+.03*Math.sin(s.t*5),2.0);X.key.rotation.set(0,.25*Math.sin(s.t*4),.15);X.key.visible=true;at([mix(-.6,.35,s.u),2.15,mix(5.4,4.0,s.u)],[.85,1.45,1.6],38);ov('SCHLÜSSEL: IM AUTO','r')}],
['e4',0,s=>{F.set='top';RP(s,{pos:[-.55,0,.35],ry:.1,lean:.12,hl:[-.3,.72,.08],hr:[.3,.72,.08],lid:.55,brow:.6,angry:-.9,smile:-1,head:[.12,0,.1]});floorBags();at([-.35,1.5,2.55],[-.5,1.4,.2],42);ov('ZWEIMAL LAUFEN: 1:0','r')}],
['f1',0,s=>{F.set='top';lift(s,ss(.0,.28,s.u));RP(s,{pos:[-.55,0,.4],ry:.6,hl:[-.3,.74,.08],hr:[.3,.74,.08],lid:0,eye:1.2,brow:1,smile:-1,mouth:.3,head:[0,.45,0]});floorBags();at([.5,1.5,mix(5.4,4.6,s.u)],[.42,1.25,-.2],48);if(s.lt>1.3)ov('AUFZUG: REPARIERT','g')}],
['f2',0,s=>{F.set='top';lift(s,1);RP(s,{pos:[-.55,0,.4],ry:0,hl:[-.27,1.55,.2],hr:[.27,1.55,.2],lid:0,eye:1.35,brow:1,smile:-1,mouth:1,head:[-.12,0,.05*Math.sin(s.t*40)]});floorBags();at([-.55,1.55,mix(2.6,1.55,s.u)],[-.55,1.52,.4],46);F.shake=.02}],
['f2',.8,s=>{F.set='stairs';floor(4);const q=s.lt;RP(s,{pos:[4.6,2.4,.0],ry:-.9,hl:[-.3,1.72,.12],hr:[.3,1.72,.12],lid:0,eye:1.2,brow:1,smile:-1,mouth:.8,hip:-.1});
 for(let i=0;i<17;i++){const v=1.3+h(i)*1.6,x0=4.0+h(i+.2)*.6,x=Math.max(-3.4+h(i+.6)*2.6,x0-v*Math.max(0,q-h(i)*.4)),m=x>-3.3+h(i+.6)*2.6,y=(x>0?Math.ceil(x/.4)*.24:0)+.42+(m?.4*Math.abs(Math.sin(q*7+i)):-.02);put(X.bags[i],[x,y,(h(i+.8)-.5)*1.2],m?[q*4+i,i,q*6]:[0,i,0])}
 for(let i=0;i<40;i++){const v=1.6+h(i+.1)*2,x=Math.max(-4+h(i)*3.6,4.2-v*q),y=(x>0?Math.ceil(x/.4)*.24:0)+.07+.3*Math.abs(Math.sin(q*8+i*2))*Math.exp(-q*.6);solid.put(V(x,y,(h(i+.4)-.45)*1.4),.07,['#ff9800','#e53935','#8bc34a','#ffc107'][i%4],[q*5,i,q*5])}
 at([mix(3.0,1.0,s.u),2.5,mix(5.4,5.8,s.u)],[mix(3.1,.3,s.u),mix(2.9,1.2,s.u),0],54);ov('SCHICK DAS DEM, DER\nNIE ZWEIMAL LÄUFT')}],
];
function krause(s){X.on.push(X.K);const m=talk('F',s);X.K.pose({pos:[2.45,.22,-3.72],ry:-.1,hl:[-.38,1.02,.32],hr:[.38,1.02+.25*m,.38],mouth:m,brow:.4,lid:.45,smile:.1,blink:blink(s.t),head:[.06*Math.sin(s.t*6),.12*Math.sin(s.t*2.4),.07*Math.sin(s.t*4)]})}
function floorBags(){for(let i=0;i<17;i++)put(X.bags[i],i<9?[-1.65+(i%3)*.08-(i%2)*.27,.46,-.3+i*.17]:[.12+(i%3)*.3,.46,.75+(i%2)*.32+.0],[0,h(i)*2,0])}
function lift(s,k){X.def.visible=false;X.dl.position.x=1.05-.5*k;X.dr.position.x=1.65+.5*k;X.dl.scale.x=X.dr.scale.x=1-.75*k;X.on.push(X.K);const m=talk('F',s);X.K.pose({pos:[1.35,0,-.52+.35*k*0+.0],ry:-.35,mouth:m,smile:.9,lid:.45,brow:.5,hl:[-.3,.95,.25],hr:[.33,1.05+.25*m,.32],head:[.05*Math.sin(s.t*7),-.2,.05]})}
// ------- EPISODE 2
function buildG(){
 const g=set('garden');const gr=mesh(new THREE.PlaneGeometry(50,40),texMat('#7cc35a','#4f9a3c',9),[0,0,0],g,[-Math.PI/2,0,0]);
 for(let i=0;i<140;i++){const x=(h(i)-.5)*9,z=(h(i+.3)-.4)*7;mesh(new THREE.ConeGeometry(.02,.13,5),'#5aa944',[x,.06,z],g,[(h(i)-.5)*.5,0,(h(i+.1)-.5)*.6])}
 for(let i=0;i<6;i++)for(let j=0;j<4;j++)box(.72,.05,.72,(i+j)%2?'#d9d2c4':'#cdc5b5',[-1.85+i*.75,.015,-1.6+j*.75],g,.02);
 // Haus
 box(9,5.6,3,mat('#f6e3bd',.9),[-2.5,2.8,-6.3],g,0);const ro=box(9.8,.25,3.6,'#b9523d',[-2.5,6.0,-5.6],g,.04,[.55,0,0]);box(2.3,2.2,.1,'#ffffff',[-1.7,1.1,-4.8],g,.02);for(const x of[-2.25,-1.15])box(.98,2.0,.1,mat('#22354f',.08,.3),[x,1.05,-4.77],g,.01);window_(-4,1.6,V0(g,0,0,-4.8),true);window_(-4,4.2,V0(g,0,0,-4.8),true);window_(-1.7,4.2,V0(g,0,0,-4.8),true);window_(.8,4.2,V0(g,0,0,-4.8),false);window_(.9,1.7,V0(g,0,0,-4.8),true);
 // Zaun links
 for(let i=0;i<13;i++)box(.05,1.15,.3,'#f7f4ec',[-3.0,.58,-4+i*.4],g,.02);for(const y of[.35,.9])box(.06,.09,5.2,'#e6e1d4',[-2.95,y,-1.6],g,.02);
 // Hecke hinten rechts
 X.hedge=new THREE.Group();g.add(X.hedge);const hm=new THREE.MeshStandardMaterial({color:'#3f8f3c',flatShading:true,roughness:.9});X.hm=hm;for(let i=0;i<14;i++)mesh(new THREE.IcosahedronGeometry(.55+h(i)*.15,2),hm,[3.3+h(i)*.2,.55+(i%2)*.55,-3.6+i*.38],X.hedge);
 // Gartenhaus
 const sh=X.shed=new THREE.Group();sh.position.set(2.1,0,-3.9);g.add(sh);X.sm=new THREE.MeshStandardMaterial({color:'#c08a52',roughness:.85});box(1.8,1.9,1.4,X.sm,[0,.95,0],sh,.02);for(let i=0;i<6;i++)box(.02,1.9,.02,'#9a6a3a',[-.75+i*.3,.95,.71],sh,0);for(const s of[-1,1])box(1.15,.09,1.7,'#8c3b2c',[s*.48,2.13,0],sh,.02,[0,0,-s*.5]);box(.6,1.4,.05,'#7a5230',[0,.7,.72],sh,.01);label('RONNYS HÜTTE',.95,.17,'#f5e6c0','#5a3a1c',[0,1.62,.74],sh);
 tree(-4.6,-3.2,g);tree(5.2,-4.6,g,1.2);tree(5.4,1,g);
 // Tisch
 const tb=new THREE.Group();tb.position.set(1.25,0,-.75);g.add(tb);box(.8,.05,.6,'#c98f55',[0,.72,0],tb,.02);for(const x of[-.33,.33])for(const z of[-.22,.22])box(.05,.72,.05,'#a87140',[x,.36,z],tb,.01);cyl(.05,.05,.2,'#e53935',[-.2,.85,.05],tb);cyl(.02,.045,.06,'#fff',[-.2,.97,.05],tb);cyl(.05,.05,.2,'#ffca28',[-.05,.85,.12],tb);cyl(.02,.045,.06,'#fff',[-.05,.97,.12],tb);cyl(.15,.12,.03,'#ffffff',[.18,.76,0],tb);
 // Grill
 const q=X.grill=new THREE.Group();q.position.set(0,0,0);g.add(q);const red=mat('#d4322c',.2,.1);const bowl=mesh(new THREE.SphereGeometry(.36,40,20,0,Math.PI*2,Math.PI/2,Math.PI/2),red,[0,.86,0],q);bowl.scale.y=.72;red.side=THREE.DoubleSide;mesh(new THREE.TorusGeometry(.36,.018,10,44),mat('#dfe3e7',.2,.8),[0,.86,0],q,[Math.PI/2,0,0]);cyl(.33,.33,.03,'#2b2624',[0,.79,0],q);for(let i=0;i<22;i++)sph(.045,mat(i%3?'#2a2625':'#4a4340',.95),[(h(i)-.5)*.5,.82,(h(i+.4)-.5)*.5],q);
 for(let i=-6;i<=6;i++){const l=2*Math.sqrt(.115-(i*.05)**2);cyl(.006,.006,l,mat('#c9ced4',.25,.8),[i*.05,.875,0],q,[Math.PI/2,0,0],8)}for(let i=0;i<3;i++){const a=i*2.09+.5;const b=cyl(.017,.017,.72,mat('#8d949c',.3,.7),[Math.cos(a)*.26,.34,Math.sin(a)*.26],q);b.rotation.set(Math.sin(a)*-.25,0,Math.cos(a)*.25)}
 X.w=sausage(sc,.95);
 X.blow=new THREE.Group();sc.add(X.blow);box(.2,.24,.36,'#ff7a1a',[0,0,0],X.blow,.07);cyl(.055,.075,.62,'#2b2d33',[0,-.02,.46],X.blow,[Math.PI/2,0,0]);box(.05,.12,.22,'#2b2d33',[0,.17,0],X.blow,.02);
 X.dry=new THREE.Group();sc.add(X.dry);cyl(.06,.075,.24,'#ff6fae',[0,0,.03],X.dry,[Math.PI/2,0,0]);cyl(.045,.055,.05,'#333',[0,0,.17],X.dry,[Math.PI/2,0,0]);box(.05,.17,.06,'#ff6fae',[0,-.12,-.03],X.dry,.02);
 X.match=new THREE.Group();sc.add(X.match);box(.014,.2,.014,'#e8c88f',[0,.05,0],X.match,.003);
 // Feuerwehr
 const f=X.truck=new THREE.Group();sc.add(f);const rd=mat('#d92525',.22,.1);box(3.6,1.75,1.8,rd,[-.9,1.45,0],f,.09);box(1.5,1.9,1.8,rd,[1.75,1.5,0],f,.14);box(5.0,.35,1.7,'#2b2d33',[0,.5,0],f,.05);box(5.12,.2,1.84,'#ffffff',[-.02,1.0,0],f,.03);for(const z of[-.91,.91])box(.95,.75,.03,mat('#1d2a3a',.08,.3),[1.75,1.85,z],f,.02);box(.04,.8,1.5,mat('#1d2a3a',.08,.3),[2.49,1.85,0],f,.02);label('FEUERWEHR',2.6,.5,'#d92525','#fff',[-.9,1.75,.915],f);for(const x of[-1.7,1.6])for(const z of[-.8,.8])wheel(x,z,f,.47);for(const z of[-.35,.35])box(3.4,.06,.06,mat('#cfd4da',.25,.7),[-.8,2.5,z],f,.01);for(let i=0;i<11;i++)box(.05,.05,.7,mat('#cfd4da',.25,.7),[-2.4+i*.32,2.5,0],f,.01);X.bl=[-.5,.5].map(z=>cyl(.12,.14,.22,new THREE.MeshBasicMaterial({color:'#2f7bff',toneMapped:false}),[1.75,2.55,z],f));for(const z of[-.6,.6])sph(.13,mat('#fff7d6',.1),[2.5,.95,z],f,[.5,1,1]);
 X.B=person({hair:'#3a2a20',shirt:'#8e5bb5',pants:'#333',skin:'#c98f66',brow:'#2a1c14',cap:'#3f86d8',glasses:0});X.K=person({hair:'#c9c9d2',brow:'#9a9aa5',shirt:'#e86a9a',pants:'#6b4b86',bun:1,glasses:1,fat:1.12});
 X.F=[0,1,2].map(i=>person({hair:'#3a2a20',shirt:'#26345c',pants:'#26345c',helmet:'#e8332c',stripe:1,skin:['#e9b48e','#a8714a','#f3c9a5'][i],fat:1.05,shoes:'#222',brow:'#3a2a20'}));for(const c of[X.B,X.K,...X.F])sc.add(c.g);
}
const V0=(g,x,y,z)=>{const q=new THREE.Group();q.position.set(x,y,z);g.add(q);return q};
function flame(t,p,hh,w,n=60,k=0){for(let i=0;i<n;i++){const sp=.9+h(i+k)*.8,q=(t*sp+h(i+k+.3))%1,a=h(i+k+.6)*6.28+t*1.2,r=w*Math.sqrt(h(i+k+.8))*(1-q*.75);const x=p[0]+Math.cos(a)*r+.12*hh*.3*Math.sin(t*5+q*5+i)*q,y=p[1]+q*hh,z=p[2]+Math.sin(a)*r;const s=w*.42*(1-q)**.8*(.6+h(i+k+.1)*.7)+.01;fx.put(V(x,y,z),V(s,s*1.5,s),q<.22?'#fff0a0':q<.42?'#ffc22e':q<.68?'#ff8a1c':'#ee3f14',[i,t*2+i,0])}}
function smoke(t,p,hh,w,n=30,c='#8c8a88',k=0){for(let i=0;i<n;i++){const q=(t*(.35+h(i+k)*.25)+h(i+k+.4))%1;const s=w*(.25+q*.8)*(1-ss(.7,1,q));solid.put(V(p[0]+(h(i+k+.2)-.5)*w*(1+2*q)+.3*q,p[1]+q*hh,p[2]+(h(i+k+.6)-.5)*w),s*.6,c,[i,i*2,0])}}
function water(t,a,b,n=70,hh=1.2){for(let i=0;i<n;i++){const q=(t*1.6+i/n)%1;const p=V(...a).lerp(V(...b),q);p.y+=Math.sin(q*Math.PI)*hh;const j=.04+.18*q;p.x+=(h(i)-.5)*j;p.y+=(h(i+.3)-.5)*j;p.z+=(h(i+.6)-.5)*j;solid.put(p,.035+.05*q*h(i+.1),i%3?'#7fd0ff':'#d9f3ff')}}
const wurst=(p=[0,.92,0],r=[0,.3,0],s=.95)=>{X.w.visible=true;put(X.w,p,r,s)};
const soot=n=>R.soot.forEach((s,i)=>s.visible=i<n);
const hold=(o,a,to)=>{R.g.updateMatrixWorld(true);o.visible=true;o.position.copy(a.ha.clone().applyMatrix4(R.g.matrixWorld));o.lookAt(V(...to))};
const gl_=(s,k=1,p=[0,1.6,.5])=>{L[0].color.set('#ff8a2a');L[0].intensity=k*(9+2*Math.sin(s.t*31)+1.5*Math.sin(s.t*47));L[0].position.set(...p)};
const char_=()=>{X.hm.color.set('#2f2b28');X.sm.color.set('#3a302a')};
const RB={pos:[0,0,-.72],ry:0};
const SHOTS2=[
['a1',0,s=>{F.set='garden';wurst();RP(s,{...RB,hl:[-.45,1.15,.35],hr:[.45,1.2+.12*Math.sin(s.t*8),.35],smile:1,brow:.6,head:[0,.2*Math.sin(s.t*3),0]});at([mix(-1.3,-.8,s.u),1.75,mix(5.6,4.5,s.u)],[0,1.4,-.7],44);ov('NUR KURZ GRILLEN')}],
['a2',0,s=>{F.set='garden';RP(s,{...RB,hr:[.2,1.45,.5],head:[.35,0,0]});wurst([.0,mix(1.45,.92,ss(.3,.75,s.u)),0],[0,.3,0]);at([.35,1.75,mix(1.75,1.35,s.u)],[0,1.02,0],40);ov('1 WURST')}],
['a2',1.0,s=>{F.set='garden';wurst();RP(s,{...RB,hl:[-.2,1.3,.3],hr:[-.05,1.32,.28],look:[-.5,-.8],head:[.25,-.15,0],smile:.6});at([.9,1.7,2.6],[0,1.4,-.6],42);ov('DAUER: 2 MINUTEN','g')}],
['a3',0,s=>{F.set='garden';wurst();RP(s,{...RB,hl:[-.35,1.0,.12],hr:[.35,1.0,.12],smile:1,lid:.45,brow:.5*Math.sin(s.t*6),look:[.4*Math.sin(s.t*3),0]});at([-.3,1.72,mix(1.6,.75,s.u)],[0,1.5,-.72],42)}],
['a4',0,s=>{F.set='garden';wurst();RP(s,{...RB,hl:[-.33,.98,.1],hr:[.12,1.18+.04*Math.sin(s.t*14),.27],brow:.7,smile:1,head:[-.12,0,.05*Math.sin(s.t*7)]});at([.35,1.45,1.0],[0,1.5,-.72],44)}],
['b1',0,s=>{F.set='garden';wurst();const k=ss(.35,.65,s.u);RP(s,{...RB,lean:.18*k,hr:[mix(.35,.1,k),mix(1.4,1.08,k),mix(.4,.62,k)],look:[0,-.7],head:[.3*k,0,0],smile:.2});hold(X.match,R.A[1],[0,3,0]);X.match.rotation.set(0,0,.3);if(s.u>.25&&s.u<.82){const p=X.match.position;flame(s.t,[p.x-.04,p.y+.14,p.z],.13,.035,14)}else if(s.u>=.82){const p=X.match.position;smoke(s.t,[p.x-.04,p.y+.17,p.z],.5,.07,9,'#d6d6d6')}at([mix(1.2,.9,s.u),1.75,mix(2.6,1.9,s.u)],[.05,1.25,-.3],42);ov('VERSUCH 1')}],
['b2',0,s=>{F.set='garden';wurst();RP(s,{...RB,lid:.6,brow:.3,smile:-.7});at([0,1.55,1.05],[0,1.42,-.72],44);ov('VERSUCH 1: PFFF.','r')}],
['b2b',0,s=>{basti(s);at([mix(-1.3,-1.7,s.u),1.75,mix(1.6,.6,s.u)],[-3.2,1.45,-1.6],42)}],
['b3',0,s=>{basti(s);at([-2.0,1.7,-.1],[-3.2,1.5,-1.6],44)}],
['b4',0,s=>{F.set='garden';wurst();RP(s,{...RB,ry:-.2,hl:[-.45,1.2,.35],hr:[.3,1.65+.05*Math.sin(s.t*13),.35],angry:.9,brow:.2,head:[0,.25*Math.sin(s.t*9),0]});at([-.25,1.62,mix(1.15,.85,s.u)],[0,1.52,-.72],44)}],
['c1',0,s=>{F.set='garden';wurst();const on=s.u>.35,j=on?.01*Math.sin(s.t*70):0;RP(s,{...RB,lean:.1,hr:[.22+j,1.3,.36],hl:[-.4,1.0,.2],lid:.45,smile:.8,look:[0,-.6],angry:.5});hold(X.dry,R.A[1],[0,.85,0]);if(on){for(let i=0;i<26;i++){const q=(s.t*2.2+h(i))%1;solid.put(V(.18-.2*q+(h(i+.2)-.5)*.5*q,1.25-.4*q+(q>.7?(q-.7)*2:0),mix(-.25,.15,q)),.012+.012*h(i+.5),'#6b6562')}gl_(s,.25*ss(.4,1,s.u),[0,1.05,.2])}at([mix(1.3,1.0,s.u),1.75,mix(2.7,2.1,s.u)],[.02,1.3,-.35],42);ov('VERSUCH 2: DER FÖHN')}],
['c1',2.75,s=>{F.set='garden';F.shake=.05;RP(s,{...RB,lid:0,eye:1.3,brow:1,mouth:1,lean:-.15});const q=s.lt/.6;for(let i=0;i<70;i++){const a=h(i)*6.28,e=h(i+.4)*3-1,r=(.3+1.1*Math.sqrt(cl(q)))*h(i+.6);solid.put(V(Math.cos(a)*r,1.1+e*r*.6+.3*q,Math.sin(a)*r*.7-.1),.13+.16*h(i+.2),['#3c3836','#57504c','#726a65'][i%3],[i,i,0])}at([.3,1.6,2.5],[0,1.3,-.4],46);ov('PUFF!','r')}],
['c2',0,s=>{F.set='garden';wurst();at([.35,1.35,mix(1.1,.8,s.u)],[0,.93,0],38);RP(s,{...RB,head:[.3,0,0]});ov('WURST: ROH','r')}],
['c2',1.3,s=>{F.set='garden';wurst();soot(16);RP(s,{...RB,lid:.0,eye:1.15,brow:.6,smile:-.4,blink:Math.floor(s.lt*5)%4==1?1:0,hl:[-.33,.75,.1],hr:[.33,.75,.1]});smoke(s.t,[0,1.86,-.75],.8,.16,14,'#77716c');at([0,1.6,mix(1.2,.8,s.u)],[0,1.56,-.72],42);ov('RONNY: GUT DURCH','g')}],
['d1',0,s=>{F.set='garden';wurst();soot(6);const k=Math.sin(s.t*3.2);RP(s,{...RB,hl:[-.55,1.3+.15*k,.35],hr:[.55,1.3-.15*k,.35],look:[k*.8,0],roll:.05*k,brow:.7});at([mix(-.6,.4,s.u),1.7,2.7],[0,1.45,-.6],44);ov('GAS ODER KOHLE?\nAB IN DIE KOMMENTARE!')}],
['d2',0,s=>{F.set='garden';wurst();soot(5);const k=ss(.35,.6,s.u);RP(s,{...RB,pos:[0,0,-1.1],hr:[mix(.35,.2,k),mix(.8,1.22,k),mix(.1,.36,k)],hl:[mix(-.35,-.02,k),mix(.8,1.35,k),mix(.1,.4,k)],angry:1,lid:.42,smile:.8});hold(X.blow,R.A[1],[0,1.0,1]);at([mix(1.4,.8,s.u),1.2,mix(2.3,1.5,s.u)],[.05,1.35,-1],44);ov('VERSUCH 3: LAUBBLÄSER','r')}],
['d3',0,s=>{F.set='garden';wurst();soot(5);const j=.012*Math.sin(s.t*80);F.shake=.012;RP(s,{...RB,pos:[0,0,-1.1],hr:[.2+j,1.22,.36],hl:[-.02+j,1.35,.4],angry:1,lid:.2,eye:1.15,smile:1});hold(X.blow,R.A[1],[0,1.0,1]);gl_(s,ss(0,1,s.u)*.8);flame(s.t,[0,.85,0],.5*s.u,.2,30);at([-.4,1.5,1.0],[0,1.5,-1.1],46)}],
['drop',0,s=>{F.set='garden';const c=Math.floor(beat(s.t)/2+1e-3)%11,pt=s.t;soot(6);X.blow.visible=false;wurst([0,1.0+.5*Math.abs(Math.sin(beat(pt)*Math.PI)),0],[0,beat(pt)*3,0]);const D={...dance(pt)};
 const big=()=>flame(pt,[0,.85,0],3.6,.42,120);
 if(c==0||c==5){RP(s,{pos:[0,0,-1.3],...D,hr:[.2,1.22,.36],hl:[-.02,1.35,.4],angry:1});hold(X.blow,R.A[1],[0,1,1]);flame(pt,[.0,.85,.0],3.4,.4,120);party(s,[0,0,-.4]);at([1.9,.7,4.6],[0,1.75,-.6],56)}
 else if(c==1||c==7){RP(s,{pos:[-.75,0,.2],...D});flame(pt,[.35,.85,-.6],3.2,.38,110);X.grill.position.set(.35,0,-.6);X.w.visible=false;party(s,[-.6,0,.6]);at([-.75+.3*Math.sin(beat(pt)),1.35,3.0],[-.5,1.4,0],50)}
 else if(c==2||c==8){F.noR=1;X.on.push(X.B,X.K);X.K.pose({pos:[-.55,0,.6],...dance(pt,1)});X.B.pose({pos:[.55,0,.6],...dance(pt,2.6)});flame(pt,[0,.85,-.6],3.2,.38,110);X.grill.position.set(0,0,-.6);X.w.visible=false;party(s,[0,0,.9]);at([.5*Math.sin(beat(pt)*.6),1.0,4.6],[0,1.35,0],50)}
 else if(c==3||c==9){RP(s,{pos:[0,0,-1.3],...D});F.shake=.01;flame(pt,[0,.85,.0],1.0,.32,60);party(s,[0,0,0]);X.w.scale.setScalar(1.7);at([.5,1.25,1.9],[0,1.3,0],44)}
 else if(c==4||c==10){RP(s,{pos:[0,0,1.0],...D});R.g.rotation.y=beat(pt)*Math.PI;X.on.push(X.B,X.K);X.K.pose({pos:[-1.0,0,.4],...dance(pt,1)});X.B.pose({pos:[1.0,0,.4],...dance(pt,3)});flame(pt,[0,.85,-1],3.8,.42,120);X.grill.position.set(0,0,-1);X.w.visible=false;party(s,[0,0,1]);at([0,.8,5.8],[0,1.55,0],50)}
 else{RP(s,{pos:[0,0,-1.3],...D});big();party(s,[0,0,-.3]);at([-2.1,2.9,4.0],[0,1.4,-.4],54)}
 if(s.lt<2.2)ov('GEBLÄSE: STUFE 10','r');else if(s.lt>6&&s.lt<9)ov('GRILLMEISTER-MODUS','g')}],
['e1',0,s=>{F.set='garden';soot(9);wurst();RP(s,{pos:[-.75,0,-.5],ry:.2,hl:[-.45,1.85,.1],hr:[.45,1.85,.1],hip:.06*Math.abs(Math.sin(s.t*12)),mouth:.8,smile:1,brow:1});flame(s.t,[0,.85,0],2.2,.36,110);gl_(s,1.4);at([.3,1.4,4.7],[-.2,1.6,-.4],46);ov('ES BRENNT!','g')}],
['e1b',0,s=>{F.set='garden';soot(9);wurst();RP(s,{pos:[-.95,0,-.6],ry:.7,lean:-.12,head:[-.5,0,0],lid:0,eye:1.2,brow:1,mouth:.5});flame(s.t,[0,.85,0],3.7,.44,150);smoke(s.t,[0,4,-.3],2.5,.9,30,'#6e6a67');gl_(s,2);at([.8,.9,6.4],[0,mix(1.8,2.9,s.u),-.3],54);ov('FLAMMENHÖHE: 4 METER','r')}],
['e2',0,s=>{F.set='garden';F.noR=1;for(let i=0;i<6;i++)flame(s.t+i,[3.2,.9+.4*(i%2),-3.2+i*.7],1.5,.4,34,i*7);gl_(s,3,[2.4,2,.5]);X.hm.color.set('#6b5a2c');at([mix(-.2,.4,s.u),1.6,3.2],[3.1,1.3,-1.2],50);ov('HECKE: WEG','r')}],
['e2',1.35,s=>{F.set='garden';F.noR=1;for(let i=0;i<5;i++)flame(s.t+i,[1.4+i*.35,1.6+(i%2)*.4,-3.6+.3*(i%2)],1.9,.42,42,i*7);smoke(s.t,[2.1,3.5,-3.9],2.5,1,30,'#5e5a58');gl_(s,3.5,[2.1,2,-2]);X.sm.color.set('#7a5230');at([mix(.9,1.3,s.u),1.5,1.9],[2.1,1.75,-3.9],50);ov('GARTENHAUS: AUCH','r')}],
['e3',0,s=>{F.set='garden';const x=mix(-6.5,1.0,1-(1-cl(s.u*1.5))**3);truck(s,[x,0,1.9]);F.noR=1;for(let i=0;i<4;i++)flame(s.t+i,[3.2,.9,-2.6+i*.9],1.4,.4,30,i*7);at([1.3,1.5,8.9],[.55,1.55,0],50);if(s.u>.55)F.shake=.0;ov('TATÜTATA!','y')}],
['e3b',0,s=>{F.set='garden';truck(s,[-.6,0,-2.2]);F.noR=1;const c=X.F[0];X.on.push(c);c.pose({pos:[0,0,.3],ry:.05,mouth:talk('B',s),brow:.6,look:[Math.sin(s.t*7),0],head:[0,.35*Math.sin(s.t*5),0],hl:[-.45,1.0,.2],hr:[.38,1.62,.25]});at([.2,1.6,2.5],[0,1.5,.2],42)}],
['e3c',0,s=>{F.set='garden';soot(10);RP(s,{pos:[-.1,0,.4],hl:[-.42,1.2,.3],hr:[.42,1.2,.3],smile:1,brow:.9,lid:.05,look:[Math.sin(s.t*6),0],head:[0,.2*Math.sin(s.t*9),0]});for(let i=0;i<5;i++)flame(s.t+i,[1.3+i*.35,1.4+(i%2)*.4,-3.6],2,.42,40,i*7);for(let i=0;i<2;i++)flame(s.t+i,[-.7-i*.5,.4,-2.6],1.5,.35,40,i*9);flame(s.t,[0,2.28,.35],.35,.07,18);gl_(s,1.5,[.6,2.4,-.8]);at([-.05,1.65,2.75],[-.05,1.62,.4],46);if(s.lt>.45)ov('LÜGE!','r')}],
['e4',-.72,s=>{F.set='garden';char_();truck(s,[-3.4,0,-2.6]);F.noR=1;wurst();X.F.forEach((c,i)=>{X.on.push(c);const p=[-1.0+i*.75,0,1.6+(i%2)*.3];c.pose({pos:p,ry:Math.PI-(.5+.12*i),hr:[.12,1.15,.45],hl:[-.12,1.1,.38],lean:-.08});water(s.t+i*.2,[p[0]+.25,1.15,p[2]-.55],[1.6+i*.6,1.2,-3.0+i*.7],60,1.3)});smoke(s.t,[2.4,1.2,-3],3,1.5,40,'#d8dde0');at([-1.0,2.3,5.6],[.7,1.2,-1],50);ov('WASSER MARSCH!','g')}],
['e4',1.0,s=>{F.set='garden';char_();soot(16);wurst();RP(s,{pos:[-.75,0,-.5],ry:.2,lid:.45,smile:-1,angry:-.8,lean:.1,head:[.1,.3,0]});for(let i=0;i<9;i++){const q=(s.t*1.4+i*.31)%1;solid.put(V(-.75+(h(i)-.5)*.5,1.75-1.3*q,-.28),V(.02,.034,.02),'#7fd0ff')}smoke(s.t,[2.6,1,-3],2.5,1.2,30,'#a9a6a3');at([mix(1.0,.6,s.u),1.7,mix(4.6,3.2,s.u)],[0,1.25,-.5],46);ov('GARTEN: WEG','r')}],
['e5',0,s=>{F.set='garden';char_();wurst([0,.94+.02*Math.sin(s.t*3),0],[0,s.lt*1.1,0]);F.noR=1;hemi.intensity=.7;L[0].color.set('#ffe28a');L[0].intensity=5;L[0].position.set(0,1.7,.4);for(let i=0;i<18;i++){const a=i/18*6.28+s.t*.8;fx.put(V(Math.cos(a)*.33,1.0+.12*Math.sin(s.t*4+i),Math.sin(a)*.33),.007+.007*Math.abs(Math.sin(s.t*6+i)),'#fff3a8')}at([Math.sin(s.lt*.5)*.4,1.28,mix(1.0,.72,s.u)],[0,.94,0],38);ov('ÜBERLEBT: DIE WURST','g')}],
['f1',0,s=>{end(s);const c=X.F[0];c.pose({pos:[.75,0,-.35],ry:-.65,mouth:talk('B',s),brow:.8,lid:.2,hl:[-.35,.95,.2],hr:[.35,1.0+.2*talk('B',s),.3],head:[.1,-.15,0]});bite(s,ss(.55,.9,s.u));at([.35,1.6,mix(4.2,3.6,s.u)],[.15,1.4,-.4],42)}],
['f2',0,s=>{end(s);X.on.length=0;bite(s,s.lt<1.3?.55:.2,s.lt<.05?0:1);at([-.2,1.65,mix(1.7,1.4,s.u)],[-.42,1.53,-.45],42)}],
['f2',1.35,s=>{end(s);bite(s,.15,1);X.F.forEach((c,i)=>{if(i)X.on.push(c);c.pose({pos:[.35+i*.55,0,-.3-.5*(i%2)],ry:-.35,hr:[.12,1.72,.2],hl:[-.3,.8,.1],lid:.7,smile:-.8,roll:.03*Math.sin(s.t*9+i),head:[.25,0,.22*Math.sin(s.t*8)]})});at([.2,1.65,mix(4.6,5.4,s.u)],[.2,1.45,-.4],46);ov('SCHICK DAS\nDEINEM GRILLMEISTER')}],
];
function basti(s){F.set='garden';F.noR=1;const m=talk('B',s);X.on.push(X.B);X.B.pose({pos:[-3.35,.12,-1.6],ry:.75,hl:[-.3,1.1,.3],hr:[.36,1.15+.4*(m>.05?1:.2)+.1*m,.34],mouth:m,lid:.42,brow:.6,smile:.7,blink:blink(s.t),head:[.05*Math.sin(s.t*7),.1*Math.sin(s.t*3),.08]})}
function truck(s,p){X.truck.visible=true;X.truck.position.set(...p);const b=Math.floor(s.t*7)%2;X.bl.forEach((m,i)=>m.material.color.set(i==b?'#8fc0ff':'#0b2c80'));L[1].color.set('#2f7bff');L[1].intensity=14*b;L[1].position.set(p[0]+1.7,3,p[2]+1.2)}
function end(s){F.set='garden';char_();soot(16);X.on.push(X.F[0]);smoke(s.t,[2.6,1,-3],2.6,1.2,30,'#a9a6a3')}
function bite(s,k,ch=0){const m=ch?.18+.16*Math.sin(s.t*22)*(s.lt<.9&&!talk('R',s)?1:0):0;RP(s,{pos:[-.5,0,-.45],ry:.3,hr:[mix(.35,.13,k),mix(1.2,1.5,k),mix(.4,.34,k)],hl:[-.33,.8,.1],lid:.35,smile:-.3,brow:.4,mouth:Math.max(talk('R',s),m,k>.4&&!ch?.7*k:0),look:[.4,0]});R.g.updateMatrixWorld(true);const q=R.A[1].ha.clone().add(V(-.04,.07,.05)).applyMatrix4(R.g.matrixWorld);wurst(q.toArray(),[0,-.2,.5],.85)}
// ------- EPISODE 3: Klassenzimmer
const NM=['MEHMET','ALI','AMIRA','LUKA'],SX=[-1.35,-.45,.45,1.35],SZ=1.55;
function buildK(){const g=set('klasse');
 box(9.4,.2,9.6,texMat('#cfa877','#b58c5c',5),[0,-.1,0],g,0);const w=mat('#f3e7c8',.95),lo=mat('#8dbfb0',.85);for(const[a,b,c]of[[9.4,0,-4.3],[9.4,0,4.6]]){box(a,3.6,.2,w,[b,1.8,c],g,0);box(a,1.0,.24,lo,[b,.5,c],g,0)}for(const x of[-4.6,4.6]){box(.2,3.6,9.4,w,[x,1.8,0],g,0);box(.24,1.0,9.4,lo,[x,.5,0],g,0)}
 for(const z of[-2.4,.2,2.8]){box(.1,1.7,1.7,'#ffffff',[-4.47,2.1,z],g,.02);box(.12,1.52,1.52,new THREE.MeshBasicMaterial({color:'#bfe6ff'}),[-4.46,2.1,z],g,0);box(.14,1.52,.06,'#ffffff',[-4.45,2.1,z],g,0)}
 box(4.3,1.75,.08,'#a8713f',[0,1.95,-4.17],g,.03);box(4.1,1.55,.1,mat('#23604a',.9),[0,1.95,-4.15],g,.01);label('MATHE',1.3,.32,'#23604a','#f4f7ef',[-1.1,2.42,-4.085],g);label('17 + 4 = ?',1.5,.36,'#23604a','#ffe98a',[-.95,1.85,-4.085],g,{rot:[0,0,.04]});label('RUHE!!!',1.2,.36,'#23604a','#ff9d8a',[1.1,2.1,-4.085],g,{rot:[0,0,-.06]});box(4.1,.05,.14,'#a8713f',[0,1.12,-4.1],g,.01);
 box(1.9,.07,.8,'#b87b45',[1.15,.78,-2.5],g,.02);box(1.8,.7,.06,'#9c6636',[1.15,.4,-2.15],g,.01);for(const x of[.3,2.0])box(.07,.75,.7,'#9c6636',[x,.38,-2.5],g,.01);cyl(.05,.045,.12,'#e4472e',[.55,.87,-2.4],g);for(let i=0;i<4;i++)box(.3,.04,.22,['#3f86d8','#f2b632','#e4472e','#4caf7a'][i],[1.7,.83+i*.042,-2.45],g,.008,[0,h(i)*.4,0]);label('HERR SCHNEIDER',.62,.15,'#ffffff','#17305c',[1.05,.92,-2.12],g);
 g.children.forEach(o=>{if(o.geometry?.parameters?.height>3||o.position.x<-4.4)o.castShadow=false});{const d=box(9.4,.1,9.6,mat('#fbf7ee',.95),[0,3.62,0],g,0);d.castShadow=false;for(const x of[-1.6,1.6])for(const z of[-2.4,.6,3.2])box(.4,.04,1.5,new THREE.MeshBasicMaterial({color:'#ffffff'}),[x,3.55,z],g,0).castShadow=false}
 X.door=new THREE.Group();X.door.position.set(3.95,0,-4.16);g.add(X.door);box(1.0,2.2,.08,'#d9734a',[-.5,1.1,0],X.door,.02);sph(.045,mat('#dfe3e7',.2,.8),[-.88,1.05,.07],X.door);box(1.16,2.32,.06,'#ffffff',[3.45,1.16,-4.19],g,.02);
 for(let i=0;i<4;i++){const x=SX[i];box(.84,.05,.58,'#d9a868',[x,.72,SZ-.55],g,.02);for(const a of[-.36,.36])for(const b of[-.24,.24])cyl(.018,.018,.72,mat('#5d6670',.4,.5),[x+a,.36,SZ-.55+b],g);box(.46,.05,.44,['#e4572e','#3f86d8','#4caf7a','#f2b632'][i],[x,.44,SZ+.02],g,.02);box(.46,.4,.05,['#e4572e','#3f86d8','#4caf7a','#f2b632'][i],[x,.86,SZ+.27],g,.02);for(const a of[-.2,.2])for(const b of[-.16,.2])cyl(.015,.015,.44,mat('#5d6670',.4,.5),[x+a,.22,SZ+.02+b],g);
  label(NM[i],.44,.13,'#ffffff','#17305c',[x+(i%2?.12:-.12),.815,SZ-.8],g,{rot:[.18,Math.PI,0]});box(.26,.025,.19,['#ffffff','#ffd54f','#ff8ab5','#9ad0ff'][i],[x+(i%2?-.2:.2),.757,SZ-.55],g,.006,[0,h(i),0]);const rs=box(.32,.42,.2,['#22304d','#7c4dff','#d6336c','#2f6b4f'][i],[x+.36,.21,SZ+.3],g,.07)}
 for(let i=0;i<3;i++)label(['WIR SIND\nEIN TEAM','ABC','PAUSE\nIST TOLL'][i],1.05,.8,['#f2b632','#3f86d8','#e4572e'][i],'#ffffff',[-2.6+i*2.6,2.25,4.47],g,{rot:[0,Math.PI,(i-1)*.03]});cyl(.24,.24,.05,'#ffffff',[-1.3,2.9,4.46],g,[Math.PI/2,0,0]);box(.02,.17,.02,'#111',[-1.3,2.97,4.42],g,0);box(.12,.02,.02,'#111',[-1.25,2.9,4.42],g,0);
 X.M=person({hair:'#241a16',brow:'#1a120e',shirt:'#e23b3b',pants:'#2c3550',skin:'#e6b78f',quiff:1});X.A=person({hair:'#2e211a',brow:'#1d1410',shirt:'#2f7be0',stripe:1,pants:'#33363f',skin:'#cf9a70',curly:1});X.I=person({hair:'#1d1618',brow:'#1d1618',shirt:'#a24bd0',pants:'#2f3a5c',skin:'#ebbf9a',bun:1});X.L=person({hair:'#7a4a24',brow:'#5b3517',shirt:'#f2b632',pants:'#3b4a7a',skin:'#f1c7a8',cap:'#1fa67a'});
 X.T=person({hair:'#a9a9b2',brow:'#7d7d88',shirt:'#7d8f5a',sleeve:'#efe9da',pants:'#5a4634',skin:'#f0c4a4',bald:1,glasses:1,stache:1,fat:1.14,shoes:'#3a2a20'});for(const s of[-1,1])sph(.1,mat('#a9a9b2',.85),[s*.2,-.01,-.09],X.T.hd,[.55,1.2,1.1]);box(.075,.36,.025,'#b23a3a',[0,.3,.175],X.T.up,.01);
 X.D=person({hair:'#b5482a',brow:'#7a2f1b',shirt:'#24406e',pants:'#1c2a48',skin:'#f3cdb2',bun:1});X.ALL=['M','A','I','L','T','D'];for(const k of X.ALL)sc.add(X[k].g);
}
const ST={M:0,A:1,I:2,L:3};
const sit=(s,k,p={})=>{X.on.push(X[k]);X[k].pose({pos:[SX[ST[k]],0,SZ],ry:Math.PI,hip:-.36,fl:[-.13,0,.38],fr:[.13,0,.38],hl:[-.24,.8,.42],hr:[.24,.8,.42],mouth:talk(k,s),blink:blink(s.t+ST[k]*.7),smile:.6,head:[.03*Math.sin(s.t*3+ST[k]),.12*Math.sin(s.t*1.3+ST[k]*2),0],...p})};
const alle=(s,p={},ex={})=>'MAIL'.split('').forEach(k=>sit(s,k,{...p,...(ex[k]||{})}));
const lehrer=(s,p={})=>{X.on.push(X.T);X.T.pose({pos:[-.55,0,-2.7],ry:0,mouth:talk('T',s),blink:blink(s.t+.5),lid:.42,smile:-.5,brow:0,head:[.05*Math.sin(s.t*8)*talk('T',s),0,0],...p})};
const kugel=(p,sz=.062,k=0)=>solid.put(V(...p),V(sz,sz*.92,sz*1.05),'#fffdf4',[F.sp||0,k,(F.sp||0)*.7]);
const flug=(a,b,q,hh=.9)=>[mix(a[0],b[0],q),mix(a[1],b[1],q)+Math.sin(q*Math.PI)*hh,mix(a[2],b[2],q)];
const brav={hl:[-.1,.8,.4],hr:[.1,.8,.4],smile:1,lid:.2,brow:.9,look:[0,.9],head:[-.12,0,.08]};
const KM=[SX[0],1.38,SZ];
const SHOTS3=[
['s1',0,s=>{F.set='klasse';lehrer(s,{lid:.62,hl:[-.33,.8,.1],hr:[.35,1.65,-.2],ry:.25,head:[.12,0,.06]});alle(s);at([mix(1.9,1.3,s.u),1.75,mix(2.1,1.2,s.u)],[-.35,1.45,-2.9],50);ov('4. STUNDE: MATHE')}],
['s1',2.1,s=>{F.set='klasse';lehrer(s,{lid:.66,brow:-.4,hl:[-.3,.9,.12],hr:[.22,1.36,.24],head:[.12,.05*Math.sin(s.t),.14]});at([-.45,1.62,mix(-.95,-1.25,s.u)],[-.55,1.52,-2.7],42);ov('LUST: 0 %','r')}],
['s2',0,s=>{F.set='klasse';alle(s,{smile:1,brow:.5},{M:{hr:[.3,1.5,.4]},L:{hl:[-.3,1.45,.35]}});const o=[.75,1.25,1.65,2.25],i=o.filter(x=>s.lt>x).length;const x=i?SX[i-1]:0;at([mix(0,x,i?.75:0),1.5,i?-.75:-2.2],[i?x:0,i?1.28:1.0,SZ],i?46:62);if(i)ov(NM[i-1],['r','y','g','y'][i-1])}],
['s3',0,s=>{F.set='klasse';sit(s,'M',{hl:[-.1,1.1,.45],hr:[.1,1.1,.45],angry:.6,lid:.4,smile:1,look:[0,-.5]});sit(s,'A',{look:[1,0],head:[0,.5,0],smile:1});F.sp=s.t*3;kugel([SX[0],1.17+.01*Math.sin(s.t*20),SZ-.47],.075);at([SX[0]+.3,1.4,mix(-.25,.25,s.u)],[SX[0],1.24,SZ],46);ov('MUNITION: 1 KUGEL')}],
['a1',0,s=>{F.set='klasse';sit(s,'M',{hr:[.36,1.45,-.05],angry:.3,brow:.4,smile:1});sit(s,'A',{look:[1,0],head:[0,.55,0],smile:1,mouth:.25+.2*Math.sin(s.t*14)});kugel([SX[0]-.38,1.52,SZ+.05]);at([SX[0]-.1,1.42,.05],[SX[0]+.12,1.3,SZ],48)}],
['a2',0,s=>{F.set='klasse';const q=cl((s.lt-.8)/.6),A=[SX[0]-.3,1.5,SZ-.2],Z=[-.9,2.35,-4.05];lehrer(s,{ry:Math.PI-.4,hr:[.2,1.75,.42],head:[-.1,0,0]});alle(s,{look:[0,.4]},{M:{hr:q>0?[.22,1.25,.75]:[.36,1.5,-.15],lean:q>0?.2:-.1}});F.sp=s.t*14;if(s.lt<1.4)kugel(q?flug(A,Z,q,.5):[SX[0]-.38,1.55,SZ+.1]);else{const d=s.lt-1.4;kugel([-.9,Math.max(.06,2.35-4.9*d*d),-4.0+.5*d])}at([-2.3,1.95,mix(4.0,3.5,s.u)],[-.75,1.45,-2.4],54);ov(s.lt<1.4?'VERSUCH 1':'VERSUCH 1: DANEBEN',s.lt<1.4?'y':'r')}],
['a3',0,s=>{F.set='klasse';lehrer(s,{angry:1,lid:.12,eye:1.1,hr:[.28,1.5,.42],hl:[-.4,1.0,.15]});at([-.35,1.62,-1.15],[-.55,1.5,-2.7],44)}],
['a4',0,s=>{F.set='klasse';alle(s,brav);for(let i=0;i<4;i++)for(let k=0;k<14;k++){const a=k/14*6.28+s.t;fx.put(V(SX[i]+Math.cos(a)*.2,1.92+.02*Math.sin(s.t*4+i),SZ+Math.sin(a)*.2),.018,'#ffe066')}at([0,1.7,mix(-3.75,-3.4,s.u)],[0,1.1,SZ],62);ov('SCHULDIG: NIEMAND','g')}],
['b1',0,s=>{F.set='klasse';const q=cl((s.lt-.75)/.65),A=[SX[0]-.3,1.5,SZ-.2],Z=[-.45,1.86,-2.5],hit=s.lt>1.4;lehrer(s,hit?{lid:0,eye:1.25,brow:1,mouth:.6,head:[-.25*Math.exp(-(s.lt-1.4)*3),0,.1],smile:-1}:{lid:.55,hl:[-.1,1.2,.35],hr:[.1,1.2,.35],head:[.25,0,0]});F.sp=s.t*14;if(!hit)kugel(q?flug(A,Z,q,.45):[-9,0,0]);else{const d=s.lt-1.4;kugel([-.45+.9*d,1.95+1.5*d-4.9*d*d,-2.4+.9*d])}at([mix(.25,.05,s.u),1.68,mix(-.2,-.75,s.u)],[-.5,1.55,-2.7],46);if(hit&&s.lt<1.6)F.shake=.03;ov(hit?'VERSUCH 2: TREFFER!':'VERSUCH 2',hit?'g':'y')}],
['b2',0,s=>{F.set='klasse';lehrer(s,{angry:1,lid:.1,eye:1.12,hr:[.12,1.42,.62],hl:[-.42,1.0,.1],lean:.12});at([-.4,1.6,mix(-1.0,-1.3,s.u)],[-.5,1.5,-2.7],46)}],
['b3',0,s=>{F.set='klasse';sit(s,'M',{hl:[-.38,1.12,.4],hr:[.38,1.12,.4],brow:.7,smile:-.2,lid:.2});sit(s,'A',{look:[.8,0],smile:1});at([SX[0]+.25,1.42,-.15],[SX[0]+.05,1.2,SZ],48);ov('SCHILD: MEHMET','g')}],
['b4',0,s=>{F.set='klasse';lehrer(s,{lid:.6,brow:.3,hr:[.42,1.25+.1*Math.sin(s.t*9),.3],head:[0,.25*Math.sin(s.t*5),0]});at([-.75,1.62,-1.15],[-.55,1.5,-2.7],44)}],
['b5',0,s=>{F.set='klasse';sit(s,'M',{hl:[-.1,1.02,.3],hr:[.1,1.02,.3],brow:.2,angry:.7,lid:.1,eye:1.08});at([SX[0],1.4,mix(.35,.55,s.u)],[SX[0],1.34,SZ],46)}],
['b6',0,s=>{F.set='klasse';lehrer(s,{ry:.35,lid:.66,brow:.5,hl:[-.42,1.28,.25],hr:[.42,1.28,.25],roll:.05,smile:.3});at([-.1,1.62,-1.0],[-.55,1.5,-2.7],46);ov('NAMEN GELERNT: 0','r')}],
['b7',0,s=>{F.set='klasse';sit(s,'A',{hr:[.34,1.72,.1],brow:.8,smile:.4,lid:.15});sit(s,'M',{ry:Math.PI,head:[0,-.6,0],look:[-1,0],smile:-.4,lid:.5});sit(s,'I',{hl:[-.05,1.28,.2],hr:[.05,1.28,.2],lid:.7});at([SX[1]+.1,1.45,-.2],[SX[1],1.25,SZ],50);ov('DER ECHTE ALI','g')}],
['b8',0,s=>{F.set='klasse';lehrer(s,{angry:.5,lid:.3,hr:[.12,1.4,.62]});at([-.3,1.6,-1.2],[-.52,1.5,-2.7],44)}],
['b8',1.35,s=>{F.set='klasse';alle(s,{lid:.55,smile:-.8,look:[0,0],head:[.05,0,0],brow:0},{M:{hl:[-.04,1.3,.2],hr:[.04,1.3,.2],head:[.3,0,0]}});at([0,1.65,-3.6],[0,1.08,SZ],62);ov('HASSAN?!','r')}],
['c1',0,s=>{F.set='klasse';sit(s,'M',{hl:[-.4,1.25+.06*Math.sin(s.t*6),.35],hr:[.4,1.25-.06*Math.sin(s.t*6),.35],brow:.8,look:[.3*Math.sin(s.t*2),0]});sit(s,'A',{head:[0,.3,0],smile:1});at([mix(-1.15,-.85,s.u),1.5,-1.1],[-.92,1.2,SZ],52);ov('NAME AUCH IMMER FALSCH?\nAB IN DIE KOMMENTARE!')}],
['c2',0,s=>{F.set='klasse';const k=s.u>.55;sit(s,'I',{hr:k?[.3,1.75,.15]:[.08,1.17,.26],lid:k?.1:.5,smile:1,brow:k?1:.1,angry:k?0:.6,look:[k?0:-.6,k?0:.6]});if(k)for(let i=0;i<10;i++){const a=i/10*6.28;fx.put(V(SX[2]+Math.cos(a)*(.32+.03*Math.sin(s.t*12)),1.95+Math.sin(a)*.2,SZ+.1),.025,'#ffe066')}at([SX[2]-.15,1.45,mix(.0,.35,s.u)],[SX[2],1.35,SZ],46);ov('PLAN: GENIAL','g')}],
['drop',0,s=>{F.set='klasse';const pt=s.t,c=Math.floor(beat(pt)/2+1e-3)%10,D=k=>dance(pt,k);F.sp=pt*9;const sturm=(n,ctr=[0,0,-.4])=>{for(let i=0;i<n;i++){const q=(pt*(.75+h(i)*.4)+h(i+.3))%1,a=[(h(i+.1)-.5)*4,1.2+h(i+.5)*.5,2.0],b=[-.4+(h(i+.7)-.5)*1.8,1.5,-3.6];kugel(flug(a,b,q,.8+h(i)*.6),.06,i)}};const st=(k,x,z,o={})=>{X.on.push(X[k]);X[k].pose({pos:[x,0,z],ry:0,...D(ST[k]*1.4),...o})};
 if(c==0||c==6){alle(s,{smile:1,mouth:.7,angry:.3},Object.fromEntries('MAIL'.split('').map((k,i)=>{const b=Math.sin(beat(pt)*Math.PI+i*1.5);return[k,{hr:[.3,1.35+.3*b,.35-.35*b],hl:[-.3,1.35-.3*b,.35+.35*b],roll:.12*b}]})));sturm(26);party(s,[0,0,1]);at([.5*Math.sin(beat(pt)*.7),1.5,-3.5],[0,1.2,SZ],64)}
 else if(c==1||c==5||c==8){lehrer(s,{hl:[-.22,1.75,.25],hr:[.22,1.75,.25],lid:0,eye:1.25,brow:1,mouth:.9,smile:-1,hip:-.12,lean:.15,ry:.25*Math.sin(pt*9)});sturm(34);party(s,[-.5,0,-2]);at([-.1,1.35,.5],[-.5,1.35,-2.7],50)}
 else if(c==2||c==7){for(const[k,x]of[['M',-1.05],['A',-.36],['I',.36],['L',1.05]])st(k,x,-2.0+(k=='A'||k=='I'?.3:0));party(s,[0,0,-1]);at([.6*Math.sin(beat(pt)*.6),1.15,.62],[0,1.25,-1.9],74);confetti({t:pt},[0,1.6,-1.3],pt-((pt*1.1)%1.6),110)}
 else if(c==3||c==9){st('M',-.35,-1.4,{ry:0});X.M.g.rotation.y=beat(pt)*Math.PI;st('I',.55,-1.2);sturm(14);party(s,[0,0,-.8]);at([.1,1.0,.6],[.1,1.25,-1.4],72)}
 else{lehrer(s,{pos:[-.55,0,-2.7],...D(1),mouth:.5,lid:.1,smile:-.4});for(const[k,x]of[['A',-1.6],['L',.6]])st(k,x,-1.9);party(s,[-.5,0,-1.8]);at([-.45,1.2,.6],[-.5,1.3,-2.4],62)}
 if(s.lt<2.2)ov('PAPIERKUGEL-MODUS: AN','g');else if(s.lt>5&&s.lt<8)ov('100 WÜRFE, 100 TREFFER')}],
['d1',0,s=>{F.set='klasse';muell();lehrer(s,{angry:1,lid:.05,eye:1.15,hl:[-.45,1.5,.2],hr:[.45,1.5,.2],lean:.1});F.shake=.012;at([-.35,1.55,mix(-.9,-1.25,s.u)],[-.55,1.48,-2.7],48);ov('WUT: 100 %','r')}],
['d2',0,s=>{F.set='klasse';muell();sit(s,'I',{hr:[.26,1.78,.12],smile:1,brow:.6,lid:.3});sit(s,'A',{smile:1,look:[-.8,0]});sit(s,'L',{smile:1,look:[.8,0]});at([SX[2]+.1,1.42,-.15],[SX[2],1.28,SZ],50)}],
['d3',0,s=>{F.set='klasse';muell();lehrer(s,{angry:1,lid:0,eye:1.2,hl:[-.1,1.22,.3],hr:[.1,1.22,.3],lean:.12});at([-.5,1.6,mix(-1.2,-1.55,s.u)],[-.55,1.52,-2.7],44)}],
['d4',0,s=>{F.set='klasse';muell();sit(s,'M',{lean:-.16,hl:[-.16,1.12,.28],hr:s.lt>1.3?[.42,1.25,.3]:[.16,1.12,.28],lid:.52,smile:1,brow:.7,head:[-.06,0,.1]});if(s.lt>1.4){sit(s,'A',{mouth:.8,smile:1,eye:1.1,hl:[-.2,1.5,.2],hr:[.2,1.5,.2]})}else sit(s,'A',{smile:1,look:[.9,0]});at([SX[0]+.18,1.42,mix(.1,.42,s.u)],[SX[0]+.06,1.3,SZ],46);if(s.lt>1.4)ov('ALLES DAS GLEICHE!','g')}],
['d5',0,s=>{F.set='klasse';muell();alle(s,{smile:1,mouth:.5+.3*Math.sin(s.t*15),brow:.8},Object.fromEntries('MAIL'.split('').map((k,i)=>[k,{hl:[-.36,1.7+.08*Math.sin(s.t*9+i),.1],hr:[.36,1.7+.08*Math.sin(s.t*9+i+1),.1]}])));confetti(s,[0,1.8,SZ-.5],P.d5.s,150);at([0,1.7,mix(-3.8,-3.4,s.u)],[0,1.2,SZ],62);ov('LETZTE REIHE 1:0 LEHRER','g')}],
['d6',0,s=>{F.set='klasse';muell();X.door.rotation.y=1.5*ss(0,.25,s.lt);X.on.push(X.D);X.D.pose({pos:[3.4,0,-3.75],ry:-.65,mouth:talk('P',s),brow:.6,lid:.3,hl:[-.33,.8,.1],hr:[.3,1.2+.2*talk('P',s),.35],smile:.5});lehrer(s,{ry:1.2,lid:0,eye:1.15,brow:.8,smile:-1});at([mix(1.6,1.9,s.u),1.62,mix(-1.1,-1.5,s.u)],[3.25,1.42,-3.7],48);ov('DIE DIREKTORIN')}],
['d7',0,s=>{F.set='klasse';muell();lehrer(s,{lid:0,eye:1.35,brow:1,smile:-1,mouth:1,hl:[-.28,1.62,.1],hr:[.28,1.62,.1],head:[-.15,0,.05*Math.sin(s.t*40)]});F.shake=.02;at([-.55,1.55,mix(-1.35,-1.75,s.u)],[-.55,1.52,-2.7],46)}],
['d7',.85,s=>{F.set='klasse';muell();X.door.rotation.y=1.5;const f=ss(.05,.35,s.u);lehrer(s,{hip:-.55*f,fl:[-.2,0,.45*f],fr:[.2,0,.45*f],lean:.35*f,hl:[-.2,.75,.45],hr:[.2,.75,.45],head:[.35*f,0,0],lid:.7,smile:-1});for(const[k,x]of[['M',-1.22],['A',.1],['I',.55],['L',-1.7]]){X.on.push(X[k]);X[k].pose({pos:[x,0,-2.75-(k=='I'||k=='L'?.35:0)],ry:x<-.5?.45:-.45,smile:1,brow:.7,hl:k=='M'?[-.33,.8,.1]:[-.2,1.3,.3],hr:k=='M'?[.62,1.05,.15]:[.2,1.3,.3],mouth:.2+.2*Math.sin(s.t*13+x),lid:.3})}at([-.55,1.75,mix(.55,.75,s.u)],[-.55,1.2,-2.7],66);ov('SCHICK DAS DEM, DESSEN\nNAME IMMER FALSCH IST')}],
];
function muell(){F.sp=0;for(let i=0;i<70;i++){const x=(h(i)-.5)*7,z=(h(i+.4)-.55)*6.4;if(Math.abs(z-1)<.45)continue;solid.put(V(x,.06,z),V(.062,.057,.066),'#fffdf4',[h(i)*6,h(i+.1)*6,0])}}
// ------- Bild
({grill:buildG,klasse:buildK}[EP]||buildE)();
const SH=({grill:SHOTS2,klasse:SHOTS3}[EP]||SHOTS1).map(([id,o,f])=>({s:P[id].s+o,f,id}));SH[0].s=0;SH.forEach((q,i)=>q.e=i+1<SH.length?SH[i+1].s:TL.dur);
const base=EP=='grill'?['K','B']:['K','B','C'];
const skinC=new THREE.Color(R.o.skin||'#f3c9a5');
function text(str,x,y,fs,col,rot,sc_=1,sw=.2){g2.save();g2.translate(x,y);g2.rotate(rot);g2.scale(sc_,sc_);g2.font=`900 ${fs}px Inter`;g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=14;g2.shadowOffsetY=6;g2.lineWidth=fs*sw;g2.strokeStyle='#0b0b0f';g2.strokeText(str,0,0);g2.shadowColor='transparent';g2.fillStyle=col;g2.fillText(str,0,0);g2.restore()}
window.render=(fr)=>{const t=fr/30;let i=SH.findIndex(q=>t>=q.s-1e-6&&t<q.e-1e-6);if(i<0)i=SH.length-1;const q=SH[i],s={t,lt:t-q.s,d:q.e-q.s,u:cl((t-q.s)/(q.e-q.s)),env:TL.env[fr]||0};
 Object.assign(F,{ov:null,noR:0,shake:0,party:0,bg:BG.sky,env:.42,set:null});hemi.intensity=EP=='klasse'?1.35:1.0;sun.intensity=EP=='klasse'?2.2:2.6;L[0].intensity=L[1].intensity=0;glow.visible=false;X.on=[];
 for(const k in sets)sets[k].visible=false;R.phones.visible=false;R.soot.forEach(o=>o.visible=false);R.A.forEach(a=>{a.hand.material.color.copy(skinC);a.hand.scale.setScalar(1)});
 if(EP=='grill'){for(const k of['w','blow','dry','match','truck'])X[k].visible=false;X.grill.position.set(0,0,0);X.hm.color.set('#3f8f3c');X.sm.color.set('#c08a52')}
 else if(EP=='klasse'){F.noR=1;F.sp=0;X.door.rotation.y=0}
 else{X.bags.forEach(b=>b.visible=false);X.melon.visible=false;X.def.visible=true;X.dl.position.x=1.05;X.dr.position.x=1.65;X.dl.scale.x=X.dr.scale.x=1;X.key.visible=false}
 fx.begin();solid.begin();conf.begin();q.f(s);fx.end();solid.end();conf.end();
 sets[F.set].visible=true;R.g.visible=!F.noR;[X.K,X.B,X.C,...(X.F||[]),...(X.ALL||[]).map(k=>X[k])].forEach(c=>c&&(c.g.visible=X.on.includes(c)));
 sc.background=new THREE.Color(F.bg);sc.environmentIntensity=F.env;
 const sk=(F.shake||0)+.004;cam.position.copy(F.p).add(V(Math.sin(t*2.1)*sk+(F.shake?Math.sin(t*61)*F.shake:0),Math.sin(t*1.7+1)*sk+(F.shake?Math.sin(t*73)*F.shake:0),0));cam.fov=F.fov;cam.updateProjectionMatrix();cam.lookAt(F.l);
 sun.target.position.copy(F.l);const sd=F.set=='street'||F.set=='garden'?V(-6,11,9):F.set=='klasse'?V(-3.5,7,F.p.z<F.l.z?-9:9):V(-3.5,7,9);sun.position.copy(F.l).add(sd);
 S.r.render(sc,cam);g2.imageSmoothingQuality='high';g2.drawImage(gl,0,0,1080,1920);
 if(F.ov){const pal={y:'#ffd83d',r:'#ff4b3e',g:'#4fe06a'};const ls=F.ov.t.split('\n');g2.font='900 100px Inter';const mw=Math.max(...ls.map(l=>g2.measureText(l).width));const fs=Math.min(82,100*900/mw);const a=s.lt<.18?mix(.4,1.12,s.lt/.18):s.lt<.28?mix(1.12,1,(s.lt-.18)/.1):1;ls.forEach((l,k)=>text(l,540,300+k*fs*1.22,fs,pal[F.ov.c],-.035,F.party?1:a))}
 const ln=TL.lines.find(l=>t>=l.s&&t<l.e+.08&&l.words.length);if(ln){const w=ln.words.findLast(w=>t>=w.s-1e-6)||ln.words[0];const a=cl((t-w.s)/.09);g2.font='900 104px Inter';const fs=Math.min(104,104*940/g2.measureText(w.w).width);text(w.w,540,1130,fs,ln.who=='N'?'#ffffff':'#ffe04a',0,mix(.8,1,a))}
 return out};
window.shots=SH.map(q=>[q.id,q.s,q.e]);
