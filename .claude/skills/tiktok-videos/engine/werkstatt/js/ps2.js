// Baukasten im Look alter Konsolen-Spiele: eckige Körper, grobe Pixel-Muster, Fotogesicht auf dem Kopf
import * as N3 from 'three';export {N3};
export const PI=Math.PI,cl=x=>Math.max(0,Math.min(1,x)),mix=(a,b,u)=>a+(b-a)*u,ss=(a,b,t)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)};
let S=7;export const zu=()=>(S=(S*16807)%2147483647)/2147483647;
export const lw=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
export const tx=(c,rx=1,ry=1)=>{const t=new N3.CanvasTexture(c);t.magFilter=N3.NearestFilter;t.minFilter=N3.LinearMipmapLinearFilter;t.anisotropy=8;t.colorSpace=N3.SRGBColorSpace;t.wrapS=t.wrapT=N3.RepeatWrapping;t.repeat.set(rx,ry);return t};
export const rausch=(g,w,h,f,st=.12,bw=6,bh=2)=>{g.fillStyle=f;g.fillRect(0,0,w,h);for(let y=0;y<h;y+=bh)for(let x=0;x<w;){const b=1+Math.floor(zu()*bw);const q=zu()-.5;g.fillStyle=q>0?`rgba(255,255,255,${q*st})`:`rgba(0,0,0,${-q*st*1.6})`;g.fillRect(x,y,b,bh);x+=b}};
export const stoff=(f,w=48,h=48,st=.2,rx=1,ry=1,bw,bh)=>{const[c,g]=lw(w,h);rausch(g,w,h,f,st,bw,bh);return new N3.MeshLambertMaterial({map:tx(c,rx,ry),flatShading:true})};
export const farbe=(c,o={})=>new N3.MeshLambertMaterial({color:c,flatShading:true,...o});
export const mal=(w,h,fn,o={})=>{const[c,g]=lw(w,h);fn(g,w,h);return new N3.MeshLambertMaterial({map:tx(c),flatShading:true,...o})};
export const kiste=(w,h,d,m,p=[0,0,0],el,r)=>{const q=new N3.Mesh(new N3.BoxGeometry(w,h,d),m);q.position.set(...p);if(r)q.rotation.set(...r);el?.add(q);return q};
export const rohr=(a,b,h,m,p=[0,0,0],el,r,n=9)=>{const q=new N3.Mesh(new N3.CylinderGeometry(a,b,h,n),m);q.position.set(...p);if(r)q.rotation.set(...r);el?.add(q);return q};
export const klotz=(r,m,p,el,s=[1,1,1],d=1)=>{const q=new N3.Mesh(new N3.IcosahedronGeometry(r,d),m);q.position.set(...p);q.scale.set(...s);el?.add(q);return q};
export const flach=(w,h,m,p,el,r)=>{const q=new N3.Mesh(new N3.PlaneGeometry(w,h),m);q.position.set(...p);if(r)q.rotation.set(...r);el?.add(q);return q};
// Körper aus Ringen [y,rx,rz,zVersatz]; u=.5 ist vorne
export const ringe=(R,m,n=12)=>{const P=[],U=[],I=[];R.forEach(([y,a,b,z=0],j)=>{for(let i=0;i<=n;i++){const w=(i/n)*2*PI-PI,e=.8,s=Math.sin(w),c=Math.cos(w);P.push(Math.sign(s)*Math.abs(s)**e*a,y,Math.sign(c)*Math.abs(c)**e*b+z);U.push(i/n,(y-R[0][0])/(R.at(-1)[0]-R[0][0]))}});
 for(let j=0;j<R.length-1;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;I.push(a,a+1,b,a+1,b+1,b)}const g=new N3.BufferGeometry();g.setAttribute('position',new N3.Float32BufferAttribute(P,3));g.setAttribute('uv',new N3.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return new N3.Mesh(g,m)};
// Gesicht: Foto wird auf eine Leinwand gelegt, Mund/Augen/Brauen werden pro Bild verformt
export function gesicht(bild,o){const[c,g]=lw(512,512),[b,k]=lw(512,512),[m,q]=lw(512,512);const sx=184/o.hw,sy=215/o.hh;const X=x=>256+(x-o.cx)*sx,Y=y=>256+(y-o.cy)*sy;
 q.drawImage(bild,X(0),Y(0),bild.width*sx,bild.height*sy);q.globalCompositeOperation='destination-in';q.save();q.translate(256,256);q.scale(o.rx||178,o.ry||222);const v=q.createRadialGradient(0,0,.8,0,0,1);v.addColorStop(0,'#000');v.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=v;q.fillRect(-2,-2,4,4);q.restore();
 const w=k.createLinearGradient(0,0,0,512);w.addColorStop(0,o.haar);w.addColorStop(o.h1||.36,o.haar);w.addColorStop((o.h1||.36)+.05,o.haut);w.addColorStop(o.h2||.98,o.haut);w.addColorStop(Math.min(1,(o.h2||.98)+.02),o.kinn||o.haut);k.fillStyle=w;k.fillRect(0,0,512,512);for(let i=0;i<2600;i++){k.fillStyle=`rgba(${zu()>.5?'255,255,255':'0,0,0'},${.07*zu()})`;k.fillRect(zu()*512|0,zu()*512|0,5,3)}k.drawImage(m,0,0);
 const mx=X(o.mx),my=Y(o.my),mw=o.mw*sx,ey=Y(o.ey),el=X(o.el),er=X(o.er);const t=new N3.CanvasTexture(c);t.colorSpace=N3.SRGBColorSpace;t.anisotropy=8;let alt='';
 const mach=({mund=0,zu:z=0,braue=0,wut=0,schief=0})=>{const key=[mund,z,braue,wut,schief].map(x=>x.toFixed(2)).join();if(key==alt)return;alt=key;g.drawImage(b,0,0);
  if(braue||wut)for(let x=el-62;x<er+62;x+=4){const r=Math.min(Math.abs(x-el),Math.abs(x-er)),f=1-ss(38,62,r)*(x>el&&x<er?.4:1),d=(braue*17-wut*15*(1-Math.min(1,Math.abs(x-mx)/75)))*f;g.drawImage(b,x,ey-78,4,60,x,ey-78,4,60-d)}
  if(z>0)for(const e of[el,er]){g.save();g.beginPath();g.ellipse(e,ey+1,33,15,0,0,7);g.clip();g.drawImage(b,e-34,ey-21,68,7,e-34,ey-16,68,2+z*27);g.fillStyle='rgba(60,25,15,.55)';g.fillRect(e-30,ey-15+z*26,60,2.5);g.restore()}
  const O=mund*(o.auf||44);if(O>1||schief){const W=mw*1.02;for(let x=mx-W*1.5;x<mx+W*1.5;x+=3){const u=(x-mx)/W,d=O*Math.max(0,1-u*u*.98)**.6*(Math.abs(u)<1?1:0),d2=O*Math.max(0,1-(u/1.5)**2)*.5,D=Math.max(d,d2*(Math.abs(u)<1?1:1));
    if(Math.abs(u)<1){g.fillStyle='#260b0b';g.fillRect(x,my-1,3,d+2);if(d>9){g.fillStyle='#d9cfb4';g.fillRect(x,my,3,Math.min(8,d*.3));if(d>20){g.fillStyle='#8c3b38';g.fillRect(x,my+d*.72,3,d*.28)}}g.drawImage(b,x,my,3,100,x,my+d,3,100-d*.75)}
    else g.drawImage(b,x,my-20,3,120,x,my-20+d2*.0,3,120)}}
  t.needsUpdate=true};mach({});return{t,mach}}
export function kopf(ge,o){const K=new N3.Group(),G=new N3.SphereGeometry(1,22,16),p=G.attributes.position,uv=G.attributes.uv;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const u=z>=0?x:Math.sign(x||1)*(2-Math.abs(x));uv.setXY(i,cl(.5+u*.36),.5+y*.42);
  const kn=y<-.2?1-(o.kinn??.22)*((-y-.2)/.8)**1.3:1;let zz=z>0?z*(.92):z*1.0;if(z>0){zz+=.26*Math.exp(-((x/.17)**2))*Math.exp(-(((y+.12)/.2)**2));zz-=.09*Math.exp(-(((Math.abs(x)-.38)/.17)**2)-(((y-.13)/.13)**2));zz+=.07*Math.exp(-((x/.4)**2)-(((y+.75)/.2)**2))}p.setXYZ(i,x*kn*.98,y,zz)}
 G.computeVertexNormals();const M=new N3.Mesh(G,new N3.MeshLambertMaterial({map:ge.t}));K.add(M);const hm=farbe(o.haut);for(const s of[-1,1])klotz(.2,hm,[s*.99,-.05,-.08],K,[.35,1.15,.75]);K.scale.set(...(o.gr||[.148,.196,.165]));return K}
// Haarschale: Kugelteile hinten und oben
export const schale=(m,K,f,s=[1.06,1.06,1.08])=>{const G=new N3.SphereGeometry(1,18,14).toNonIndexed(),p=G.attributes.position,A=[],B=[],u=G.attributes.uv;for(let i=0;i<p.count;i+=3){const y=(p.getY(i)+p.getY(i+1)+p.getY(i+2))/3,z=(p.getZ(i)+p.getZ(i+1)+p.getZ(i+2))/3,x=(p.getX(i)+p.getX(i+1)+p.getX(i+2))/3;if(f(x,y,z))for(let j=0;j<3;j++){A.push(p.getX(i+j),p.getY(i+j),p.getZ(i+j));B.push(u.getX(i+j)*3,u.getY(i+j)*2)}}const g=new N3.BufferGeometry();g.setAttribute('position',new N3.Float32BufferAttribute(A,3));g.setAttribute('uv',new N3.Float32BufferAttribute(B,2));g.computeVertexNormals();const q=new N3.Mesh(g,m);q.scale.set(...s);m.side=2;K.add(q);return q};
const V=(...a)=>new N3.Vector3(...a),AY=V(0,1,0);
const seg=(m,a,b)=>{m.position.copy(a).add(b).multiplyScalar(.5);const d=b.clone().sub(a),l=d.length();m.scale.y=l;m.quaternion.setFromUnitVectors(AY,d.normalize())};
function hand(m){const H=new N3.Group();kiste(.075,.095,.034,m,[0,-.045,0],H);for(let i=0;i<4;i++)kiste(.016,.07,.026,m,[-.028+i*.0187,-.118-(i==1||i==2?.008:0),.006],H,[-.45,0,0]);kiste(.022,.065,.026,m,[.048,-.05,.016],H,[-.3,0,.55]);return H}
export function mensch(o){const w=new N3.Group(),B=new N3.Group();w.add(B);const h=o.h||1,b=o.b||1,ba=o.bauch||0;
 const T=ringe([[.80,.17*b,.115*b+ba*.5],[.92,.185*b,.13*b+ba*.9,ba*.25],[1.05,.188*b,.135*b+ba,ba*.4],[1.18,.192*b,.13*b+ba*.6,ba*.2],[1.32,.2*b,.12*b],[1.42,.165*b,.1*b],[1.47,.08,.075]],o.rumpf,14);B.add(T);
 const hals=rohr(.062,.07,.12,o.hautM,[0,1.5,0],B);const be=[-1,1].map(s=>{const q=ringe([[.82,.092*b,.11],[.5,.078,.085],[.1,.075,.085]],o.hose,8);const G=new N3.Group();G.position.set(s*.088*b,.84,0);q.position.y=-.84;G.add(q);kiste(.105,.09,.27,o.schuh,[s*.004*b,.045-.84,.045],G);B.add(G);return G});
 const arm=[-1,1].map(s=>{const a={s,sch:V(s*(.2*b+.012),1.375,0)};a.sk=klotz(.082,o.aermel,a.sch.toArray(),B,[1,1.05,1]);a.o=new N3.Mesh(new N3.CylinderGeometry(.056,.066,1,8),o.lang?o.aermel:o.aermel);a.u=new N3.Mesh(new N3.CylinderGeometry(.036,.05,1,8),o.lang?o.aermel:o.hautM);a.h=hand(o.hautM);if(s<0)a.h.scale.x=-1;B.add(a.o,a.u,a.h);return a});
 const K=kopf(o.ge,o.kopf);const KG=new N3.Group();KG.position.set(0,1.515,.012);K.position.y=.16;KG.add(K);B.add(KG);w.scale.setScalar(h);
 const sch=new N3.Mesh(new N3.CircleGeometry(.36*b,20),new N3.MeshBasicMaterial({color:0,transparent:true,opacity:.28,depthWrite:false}));sch.rotation.x=-PI/2;sch.position.y=.006;w.add(sch);
 return{w,B,K,KG,arm,beine:be,setz(q){w.position.set(...q.p);w.rotation.y=q.ry||0;B.position.y=q.at||0;B.rotation.set(q.vor||0,0,q.seit||0);KG.rotation.set((q.k||[0,0,0])[0],(q.k||[0,0,0])[1],(q.k||[0,0,0])[2]);o.ge.mach(q.g||{});
   arm.forEach((a,i)=>{const z=V(...((i?q.r:q.l)||[a.s*.27,.86,.05])),l1=.29,l2=.27;let d=z.clone().sub(a.sch),L=d.length();if(L>l1+l2-.01){d.setLength(l1+l2-.01);z.copy(a.sch).add(d);L=l1+l2-.01}d.normalize();const x=(l1*l1-l2*l2+L*L)/(2*L),y=Math.sqrt(Math.max(0,l1*l1-x*x)),po=V(a.s*.5,-.8,-.55);po.sub(d.clone().multiplyScalar(po.dot(d))).normalize();const e=a.sch.clone().add(d.multiplyScalar(x)).add(po.multiplyScalar(y));
    const mi=a.sch.clone().lerp(e,.62);seg(a.o,a.sch,o.lang?e:e);seg(a.u,e,z);a.h.position.copy(z);const dr=(i?q.hr:q.hl);if(dr)a.h.rotation.set(...dr);else a.h.quaternion.setFromUnitVectors(V(0,-1,0),z.clone().sub(e).normalize())});
   be.forEach((x,i)=>x.rotation.x=(q.geh||0)*(i?1:-1));}}}
