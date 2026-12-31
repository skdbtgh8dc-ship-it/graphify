// Knete-Look: weiche Figuren, echte Schatten, Umgebungslicht
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export {THREE};export const V=(x,y,z)=>new THREE.Vector3(x,y,z),PI=Math.PI;
export const h=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)},cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const bt=(()=>{const n=256,c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d');g.fillStyle='#808080';g.fillRect(0,0,n,n);for(let i=0;i<260;i++){const x=h(i)*n,y=h(i+.3)*n,r=8+h(i+.6)*26;for(const dx of[-n,0,n])for(const dy of[-n,0,n]){const q=g.createRadialGradient(x+dx,y+dy,0,x+dx,y+dy,r);const v=h(i+.8)>.5?255:0;q.addColorStop(0,`rgba(${v},${v},${v},.13)`);q.addColorStop(1,`rgba(${v},${v},${v},0)`);g.fillStyle=q;g.fillRect(x+dx-r,y+dy-r,2*r,2*r)}}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(2,2);return t})();
const mc={};export const M=(c,r=.62,o={})=>mc[c+r+JSON.stringify(o)]??=new THREE.MeshPhysicalMaterial({color:c,roughness:r,bumpMap:bt,bumpScale:o.b??1.1,sheen:.35,sheenRoughness:.5,sheenColor:new THREE.Color(c).lerp(new THREE.Color('#fff'),.5),clearcoat:o.cc||0,clearcoatRoughness:.15,metalness:o.m||0});
export const mesh=(g,m,p,par,rot)=>{const o=new THREE.Mesh(g,m);if(p)o.position.set(...p);if(rot)o.rotation.set(...rot);o.castShadow=o.receiveShadow=true;par?.add(o);return o};
export const box=(w,hh,d,m,p,par,r=.03,rot)=>mesh(new RoundedBoxGeometry(w,hh,d,4,Math.min(r,w/2.01,hh/2.01,d/2.01)),m,p,par,rot);
export const cyl=(a,b,hh,m,p,par,rot,n=40)=>mesh(new THREE.CylinderGeometry(a,b,hh,n),m,p,par,rot);
export const sph=(r,m,p,par,s,rot)=>{const o=mesh(new THREE.SphereGeometry(r,40,30),m,p,par,rot);if(s)o.scale.set(...s);return o};
export const cap=(r,l,m,p,par,rot)=>mesh(new THREE.CapsuleGeometry(r,l,10,24),m,p,par,rot);
export const tor=(R,r,m,p,par,rot,a=PI*2)=>mesh(new THREE.TorusGeometry(R,r,16,48,a),m,p,par,rot);
export const ct=(w,hh,f)=>{const c=document.createElement('canvas');c.width=w;c.height=hh;const x=c.getContext('2d');f(x,w,hh);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return{t,x,c}};
// Auge: dunkles glänzendes Oval mit farbigem Schimmer
const irT={};export function auge(par,p,s,farbe,rot){const e=new THREE.Group();e.position.set(...p);if(rot)e.rotation.set(...rot);par.add(e);const t=irT[farbe]??=ct(256,256,x=>{x.fillStyle='#1a0f0c';x.fillRect(0,0,256,256);const q=x.createRadialGradient(128,190,8,128,150,120);q.addColorStop(0,farbe);q.addColorStop(.55,farbe+'88');q.addColorStop(1,'#1a0f0c00');x.fillStyle=q;x.fillRect(0,0,256,256);x.fillStyle='#0a0506';x.beginPath();x.ellipse(128,122,50,58,0,0,7);x.fill()}).t;
 const g=new THREE.SphereGeometry(1,40,30),uv=g.attributes.uv,q=g.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,.5+q.getX(i)*.5,.5+q.getY(i)*.5);const k=mesh(g,new THREE.MeshPhysicalMaterial({map:t,roughness:.12,clearcoat:1,clearcoatRoughness:.03}),[0,0,0],e);k.scale.set(s*.8,s,s*.36);const w=new THREE.MeshBasicMaterial({color:'#fff'});const l1=sph(s*.24,w,[-s*.24,s*.38,s*.31],e,[1,1.1,.3]),l2=sph(s*.11,w,[s*.26,-s*.34,s*.3],e,[1,1,.3]);l1.castShadow=l2.castShadow=false;e.kugel=k;return e}
export function buehne(r,sc){const pm=new THREE.PMREMGenerator(r);sc.environment=pm.fromScene(new RoomEnvironment(),.05).texture;r.toneMapping=THREE.NeutralToneMapping;r.outputColorSpace=THREE.SRGBColorSpace;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap}
// Lockenkopf
export const locken=(hd,m,R,n,pred,r0=.1)=>{for(let i=0,k=0;i<900&&k<n;i++){const y=1-2*(i+.5)/900,a=i*2.39996,q=Math.sqrt(1-y*y),v=V(Math.cos(a)*q,y,Math.sin(a)*q);if(!pred(v,i))continue;k++;sph(r0*(.85+.4*h(i)),m,[v.x*R[0],v.y*R[1],v.z*R[2]],hd,[1,.92,1])}};
