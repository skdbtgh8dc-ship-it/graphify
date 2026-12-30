// Figurenblatt: window.blatt('mert') -> Canvas 1080x1920
import {THREE,V,person,stage,mesh,mat} from './world.js';import {FIG} from './figuren.js';
window.blatt=k=>{const W=1080,H=1920,cv=document.createElement('canvas'),{r,sc,sun,cam}=stage(cv,W,H),o=FIG[k];
 sc.background=new THREE.Color(o.grund||'#f0b95a');sun.position.set(3,7,8);mesh(new THREE.CircleGeometry(30,48),mat(o.grund||'#f0b95a',.95),[0,0,0],sc,[-Math.PI/2,0,0]);
 const c=person(o);sc.add(c.g);const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');
 const shot=(x,y,w,h,pose,p,t,f)=>{r.setSize(w,h,false);cam.aspect=w/h;cam.fov=f;cam.position.set(...p);cam.lookAt(V(...t));cam.updateProjectionMatrix();c.pose(pose);r.render(sc,cam);g.drawImage(cv,x,y,w,h)};
 const st={smile:.7,lid:.3,brow:-.25,mouth:.16,hip:.06,hl:[-(o.hand||.36),.8,.1],hr:[o.hand||.36,.8,.1],fl:[-.13*(o.bein||1),0,0],fr:[.13*(o.bein||1),0,0]};
 shot(0,0,1080,1060,{...st,ry:-.25},[0,1.72,o.adler?2.35:2.1],[0,o.adler?1.42:1.56,0],31);
 shot(0,1068,536,852,st,[0,1.15,5],[0,.98,0],28);shot(544,1068,536,852,{...st,ry:.95},[0,1.15,5],[0,.98,0],28);
 g.fillStyle='#fff';g.fillRect(0,1060,W,8);g.fillRect(536,1060,8,860);
 g.font='900 110px Inter';g.lineWidth=22;g.lineJoin='round';g.strokeStyle='#111';g.textAlign='left';g.strokeText(o.name,50,150);g.fillText(o.name,50,150);return out};
