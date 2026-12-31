# Baut js/reihe_fig.js aus js/reihe.js: gleiche Folge, aber mit den fünf festen Figuren aus figuren.js in der letzten Reihe
K=open('js/reihe.js').read()
def R(a,b):
    global K
    assert K.count(a)==1,(K.count(a),a[:80]); K=K.replace(a,b)
R("const TL=window.TL","const LEER=()=>new THREE.Group();import {person} from './world.js';import {FIG} from './figuren.js';\nconst TL=window.TL")
i=K.index("const U=fig({skin:'#dba274'");j=K.index("const Kr=fig(")
K=K[:i]+'''// Feste Figuren: gleiche Posen-Angaben wie figur(), umgerechnet auf person()
const held=(k,sk=1.05)=>{const o={...FIG[k],gross:1},q=person(o),G=new THREE.Group();G.add(q.g);q.g.scale.setScalar(sk);sc.add(G);G.visible=false;G.T={};G.K=LEER();G.up=LEER();const B=o.bein||1,dick=o.fat>1.2;
 q.g.traverse(m=>{if(!m.isMesh)return;const w=m.material;if(w.emissive&&!w.hell){w.hell=1;if(w.map){w.emissiveMap=w.map;w.emissive.set('#fff')}else w.emissive.copy(w.color);w.emissiveIntensity=.2}const g=m.geometry;g.boundingSphere||g.computeBoundingSphere();if(g.boundingSphere.radius<.06||m.isInstancedMesh)m.castShadow=false});
 G.pose=(p={})=>{G.position.set(...p.pos);G.rotation.set(0,p.ry||0,0);const st=!p.sitz,hy=(1.355/sk-1.68),f=v=>v&&v.map((x,i)=>x/sk*(i==0&&dick?1.12:1)),fz=st?.06:.36;
  q.pose({hip:hy,lean:p.lean||0,head:p.kopf||[0,0,0],mouth:p.mund||0,smile:p.smile??.4,brow:p.brow||0,angry:p.angry||0,lid:cl((.9-(p.auge??.55))*.75),eye:p.auge>.9?1.14:1,blink:p.blink?1:0,look:(p.look||[0,0]).map(x=>x*1.1),hl:f(p.hl)||[-.24,.8,.45],hr:f(p.hr)||[.24,.8,.45],fl:[-.14*B,0,fz],fr:[.14*B,0,fz]})};return G};
const U=held('utku'),Vi=held('finn'),Fi=held('viktor'),Me=held('mert'),Le=held('leonid',1.08);
'''+K[j:]
R("ket(Me);ket(U);","")
R("RIE.position.set(1.2,2.12+","RIE.position.set(1.2,2.25+")
open('js/reihe_fig.js','w').write(K)
