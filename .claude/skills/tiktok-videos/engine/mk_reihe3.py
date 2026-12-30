L=open('js/reihe2.js').read().split('\n')
f=lambda p:next(i for i,l in enumerate(L) if l.startswith(p))
kopf=L[:f('// ---------- Schnitte')];licht=L[f('function licht')];schr=L[f('// ---------- Schrift und'):f('const PZ=')];blase=[l for l in L if l.startswith('const blase=')]
kopf=[l for l in kopf if not l.startswith("const piep=") and not l.startswith("const W1=at(")]
K='\n'.join(kopf);i=K.index('// ================= Die letzte Reihe =================\n')+len('// ================= Die letzte Reihe =================\n')
K=K[:i]+"const NA=1e9,H1=at('h1'),W1=at('w1'),W2=at('w2'),W3=at('w3'),W4=at('w4'),W6=at('w6'),W7=at('w7'),LOS=wt('f1',/^Feuer/i,.05),FALL=W1+.4,RUCK=FALL+.36,HEIM=W2+.05,IMP=W2+1.05;\n"+K[i:]
K=K.replace("'KLASSE 9a',550,170","'KLASSE 9a',550,170").replace("'Heute: Ruhe!'","'Heute: Mathe'").replace("'(bitte)'","'(ohne Kugeln!)'")
assert 'ohne Kugeln' in K
szene=r'''
// ---------- Teil 2: Seil, Knoten, neue Chefs
const seil=(c,r_)=>{const o=new N3.Mesh(new N3.BufferGeometry(),M(c,.8));o.castShadow=true;sc.add(o);return(p,q=16)=>{o.visible=!!p;if(p){o.geometry.dispose();o.geometry=new N3.TubeGeometry(new N3.CatmullRomCurve3(p),q,r_,8)}}},S1=seil('#b9772c',.045),S2=seil('#e2303a',.038);
const HK=V(0,4.35,-2),PV=V(0,4.45,.4),SLE=gr(0);for(const s of[-1,1])tor(.13,.04,M('#e2303a',.6),[s*.13,0,0],SLE,[0,0,0]);sph(.07,M('#b81c28',.6),[0,0,0],SLE);
const GLA=[[Me,'#1c1e28'],[Vi,'#c8303a']].map(([f,c])=>{const q=new N3.Group();f.K.add(q);brill({K:q},c,.34);q.visible=false;return q}),CHEF=[Kr,Ma].map(f=>{const q=new N3.Group();f.up.add(q);for(let i=0;i<17;i++){const a=(i/16-.5)*2.3;sph(.026,gold,[.18*Math.sin(a),1.0-.2*Math.cos(a),.14+.12*Math.cos(a)],q)}const b=new N3.Group();f.K.add(b);for(const s of[-1,1])box(.52,.34,.06,M('#0c0d14',.15),[s*.32,.1,.93],b,.06);box(.2,.07,.05,M('#0c0d14',.15),[0,.18,.94],b,.02);q.visible=b.visible=false;return[q,b]});
const BL2=sph(.5,new N3.MeshStandardMaterial({color:'#ff7ac0',roughness:.12,transparent:true,opacity:.88}),[0,-.33,.8],Kr.K);
const KLR=RE5.flatMap((f,j)=>[...Array(11)].map((_,i)=>{const a=(h(i+j*9)-.5)*2.7;return kug(f.K,[Math.sin(a)*.74,.72+.4*h(i+.4)-.3*Math.abs(Math.sin(a)),Math.cos(a)*.42-.02],.19+.06*h(i+.2),nasM)})),HAUF=gr(0);for(let i=0;i<60;i++)kug(HAUF,[(h(i)-.5)*3.6,.84+.12*h(i+.3),2.25+.35*h(i+.6)],.09+.05*h(i+.8),nasM);
const kugelort=t=>{if(t<H1)return V(0,1.1,-2);if(t<LOS)return V(.03*Math.sin(t*1.3),mix(1.1,3.05,ss(H1+.05,H1+1.35,t)),-2);if(t<FALL)return V(0,3.05,-2);if(t<RUCK){const v=(t-FALL)/.36;return V(0,mix(3.05,2.42,v*v),-2)}if(t<HEIM){const w=t-RUCK;return V(.09*Math.sin(w*2.6),2.42+.2*Math.exp(-3*w)*Math.sin(w*17),-2)}const v=cl((t-HEIM)/(IMP-HEIM)),w=v*v*(3-2*v)*.6+v*v*.4;return V(0,mix(2.42,1.62,w)-.75*Math.sin(w*PI)*.55,mix(-2,2.35,w))};
// ---------- Schnitte
const C=[],e=(t,n,p,l,f,q=.94)=>C.push({t,n,p,l,f,q}),nah=(id,i,o=-.08,d=1.5,f=44,n='RN')=>e(at(id,o),n,[RX[i]+(i>2?-.18:.18),1.38,2.98-d],[RX[i],1.2,3],f,.92),nerd=(t,s,d=1.55,f=44,n='N')=>e(t,n,[s*.46-s*.12,1.36,-2.0-d],[s*.46,1.2,-2],f,.92),leh=(t,x=.1,z=-2.35,f=48,n='T')=>e(t,n,[x,1.42,z],[0,1.22,-4.2],f,.92),row=(t,n='RW',z=-2.6,y=1.25)=>e(t,n,[-.02,1.48,z],[-.02,y,3],62,.94),paar=(t,n='N2',y=1.45)=>e(t,n,[0,1.42,-4.8],[0,y,-2],62,.95);
e(0,'PA',[0,9,0],[0,9,-1],40,1);row(at('w0',-.02),'RW',-2.4);nah('l2',4,-.05,2.6,50,'RG');e(at('v1',-.06),'RZ',[-.05,1.55,-2.3],[-.05,1.3,3],62,.95);e(H1-.05,'BA',[.5,1.5,2.1],[0,2.0,-3],58,.93);nah('f2',2);paar(at('e1',-.06),'N2',1.62);
nerd(at('k1',-.08),1);nerd(at('a1',-.08),-1);leh(at('t1',-.05),.2,-2.4,52);nah('v2',1);nah('f1',2);row(LOS-.04,'RT');paar(FALL-.1,'NU',1.62);nah('u2',0);paar(W2-.03,'NU',1.62);row(HEIM+.5,'RI',-2.7,1.35);row(IMP+1.15,'RK',-1.4,1.25);
leh(at('t3',-.05),.05,-2.7);nerd(at('a2',-.05),-1,1.7,46);e(W3-.05,'FO',[0,9,0],[0,9,-1],40,1);leh(at('t6',-.05),.05,-2.6);row(E('t6',.05),'RK',-2.2);nah('v4',1);e(W4-.03,'NO',[.6,1.15,-4.6],[0,2.3,-1.6],62,.95);paar(at('k5',-.06),'N2',1.3);nerd(at('k6',-.06),1,1.25,42);
paar(W6-.03,'NV',1.35);e(at('k8',-.05),'NV',[.34,1.36,-3.6],[.46,1.2,-2],46,.92);row(W7-.03,'RC',-1.9);nah('u4',0,-.08,1.4,44,'RC');row(at('q1',-.02),'RC',-2.6);C.sort((a,b)=>a.t-b.t);
const rolle=(w,s)=>{const l=TL.lines.find(l=>s.t>=l.s&&s.t<l.e);return l&&l.who==w?cl(s.env*1.25):0},zw=(t,a,b_=a)=>!!P[a]&&t>=at(a,-.08)&&t<E(b_,.1);
function spiel(s,c){const t=s.t,n=c.n,u=t-c.t,bl=o=>((t*.31+o)%1)<.03,z=(f,p)=>{f.visible=true;f.pose(p);return f},R=n[0]=='R',NN=n[0]=='N',TV=n[0]=='T',BV=n=='BA',nach=t>=IMP&&t<W6-.04,neu=t>=W6-.04;FI.forEach(f=>f.visible=false);
 HW.visible=R||NN;VW.visible=!HW.visible;NT.visible=NN||BV;RTi.visible=(R&&n!='RZ')||NN||BV;TT.visible=!HW.visible;PYR.visible=BRG.visible=SPR.visible=HAU.visible=TKL.visible=LIS.visible=PFO.visible=SCH.visible=EIM.visible=HP.visible=RIE.visible=SLE.visible=false;for(const q of[...GUM,...TRO,...MAT,...FLU,...WAS,...FLA,...KLB,...BOD])q.visible=false;S1(null);S2(null);KLR.forEach(q=>q.visible=nach);HAUF.visible=nach&&R;GLA.forEach(q=>q.visible=neu);CHEF.forEach(q=>q.forEach(x=>x.visible=neu));
 const pf=.5-.5*Math.cos(t*2.2);BL2.visible=neu&&n=='RC';BL2.scale.setScalar(.12+.42*pf);BL2.position.z=.76+.26*pf;BLA.visible=t<LOS&&!zw(t,'v1')&&(n=='RW'||n=='RT'||NN);BLA.scale.setScalar(.12+.3*pf);BLA.position.z=.7+.3*pf;
 const mu='UVFML'.split('').map(w=>rolle(w,s)),mK=rolle('K',s)+rolle('J',s),mA=rolle('A',s);
 if(n=='RZ'){const tk=Math.sin(u*7.2),zg=.5+.5*tk,pt=[V(-1.75,.6,4.0)];[[4,-1.3,3.9],[1,-.72,3.6],[0,-.22,3.35],[3,.28,3.1],[2,.78,2.85]].forEach(([i,x,zz],k)=>{const f=RE5[i],lx=x-.09*zg;z(f,{pos:[lx,0,zz],ry:PI-.95,lean:-.16-.1*zg,mund:i==1?mu[1]:.25+.3*zg,smile:-.2,angry:.7,auge:i==4?.35:.6,kopf:[-.05,.35,.04*tk],hl:[-.06,.98,.5],hr:[.12,1.04,.54],fl:[-.16,.04,.24],fr:[.16,.04,-.12],dick:i==4?1.62:1,hop:0});f.updateMatrixWorld(true);pt.push(f.localToWorld(V(.03,1.01,.6)))});pt.push(V(1.45,1.75,2.5),V(1.62,3.0,2.3),V(1.7,4.6,2.1));S1(pt,70)}
 else if(!neu&&(R||NN||BV))RE5.forEach((f,i)=>{if(BV&&i!=2&&i!=1&&i!=3)0;const wf=t>=LOS-.05&&t<FALL+.4;let hl=[-.24,.84,.5],hr=[.24,.84,.5],mund=mu[i],smile=.6,auge=.55,look=[.12*Math.sin(t*.8+i),0],kopf=[.05*mu[i]*Math.sin(t*9),.07*Math.sin(t*.7+i*2),.04*Math.sin(t*1.1+i)],p=[RX[i],-.02,3],brow=0,angry=.2,sitz=1,lean=0;
  if(n=='RW'){hl=[-.07,.98,.42];hr=[.07,.98+.03*Math.sin(t*10+i),.44];angry=.7;smile=1}
  if(n=='RG'&&i==4){hl=[-.5,1.42,.15];hr=[.5,1.42,.15];p=[1.2,0,3.0];sitz=0;smile=.9}
  if(zw(t,'f2')&&i==2){hr=[.32,1.25+.1*Math.abs(Math.sin(t*6)),.44];angry=.8}if(zw(t,'v2')&&i==1){hl=[-.34,1.36,-.1];hr=[.34,1.36,-.1];auge=.35}if(zw(t,'f1')&&i==2){hr=[.32,1.2+.1*Math.abs(Math.sin(t*5)),.42];angry=.6}
  if(n=='RT'||NN&&wf){hl=[-.38,1.5+.08*Math.sin(t*15+i),.12];hr=[.38,1.5+.08*Math.cos(t*15+i),.12];mund=.75;smile=1;auge=.8;sitz=0}
  if(zw(t,'u2')&&i==0){kopf=[-.05,0,.2*Math.sin(t*2.4)];brow=1;auge=.95;angry=0;smile=-.3;hr=[.36,1.12,.35];hl=[-.36,1.12,.35];look=[.2,.4]}
  if(n=='RI'&&t<IMP){mund=.95;auge=1;brow=1;angry=-.8;smile=-.6;look=[0,.5];hl=[-.36,1.35,.3];hr=[.36,1.35,.3];kopf=[-.12,0,.03*Math.sin(t*40+i)]}
  if(nach){const w=t-IMP;mund=mu[i];smile=-.9;auge=w<1?.98:i%2?.45:.7;angry=w<1.2?-.6:.5;brow=w<1?1:0;look=[w>1.4?(i<2?-.5:i>2?.5:0):0,0];kopf=[w<.5?.3*Math.sin(w*20)*Math.exp(-5*w):.06,.06*Math.sin(t+i),(i-2)*.03];if(zw(t,'v4')&&i==1)angry=.6}
  z(f,{pos:p,ry:PI,sitz,mund,smile,auge,brow,angry,look,kopf,hl,hr,lean,dick:i==4?1.62:1,blink:!wf&&!(n=='RI')&&bl(i*.21)})});
 // vorne: Petzen
 if((NN&&!neu)&&t>=at('e1',-.1)){const auf_=n=='NU'||n=='NO',ve=t>RUCK,st=zw(t,'k5','k6')||n=='NO';z(Kr,{pos:[.46,-.02,-2],ry:PI,sitz:1,mund:n=='NU'&&!ve?.3:mK,smile:st||ve?.9:.5,auge:st?.5:.75,brow:n=='NU'?.9:.6,angry:st?.45:0,look:auf_?[0,.8]:st?[-.05,0]:[.1*Math.sin(t),0],kopf:[(auf_?-.28:0)+.05*mK*Math.sin(t*9),0,.05*Math.sin(t*1.4)],hl:st?[-.1,1.0,.45]:[-.26,.84,.48],hr:st?[.1,1.0+.02*Math.sin(t*10),.47]:zw(t,'k1')||zw(t,'e1')?[.36,1.62+.06*Math.sin(t*14),.05]:[.26,.84,.48],blink:n!='NU'&&bl(.15)});
  const hd=zw(t,'a2');z(Ma,{pos:[-.46,-.02,-2],ry:PI,sitz:1,mund:n=='NU'&&!ve?.3:mA,smile:st||ve||hd?.9:.4,auge:st?.5:.65,brow:.6,angry:st?.45:0,look:auf_?[0,.8]:[.1*Math.sin(t*1.2+1),0],kopf:[(auf_?-.28:0)+.05*mA*Math.sin(t*9),0,.05*Math.sin(t*1.2+2)],hl:[-.26,.84,.48],hr:hd?[.3,1.2,.5]:zw(t,'a1')||zw(t,'e1')?[.36,1.62+.06*Math.sin(t*15+1),.05]:[.26,.84,.48],blink:n!='NU'&&bl(.6)});if(hd){HP.visible=true;HP.position.copy(Ma.localToWorld(V(.32,1.36,.56)));HP.rotation.set(0,PI-.25,.06)}}
 // Nachher: getauschte Plätze
 if(neu){if(NN)[[Me,.46,mK],[Vi,-.46,0]].forEach(([f,x,m],i)=>z(f,{pos:[x,-.02,-2],ry:PI,sitz:1,mund:m,smile:-.8,auge:.6,angry:.5,brow:-.1,look:zw(t,'k8')?[.3*Math.sin(t*2),-.1]:[0,0],kopf:[.05*m*Math.sin(t*9),0,.04*Math.sin(t*1.3+i)],hl:[-.26,.84,.48],hr:[.36,1.55+.05*Math.sin(t*9+i),.05],blink:bl(.2+i*.4)}));
  if(R||NN){[[Kr,-.46],[Ma,.42]].forEach(([f,x],i)=>z(f,{pos:[x,-.02,3],ry:PI,sitz:1,smile:.95,auge:.55,brow:.2,look:[0,0],kopf:[-.1,0,.07*Math.sin(t*1.8+i)],hl:[-.34,1.36,-.1],hr:[.34,1.36,-.1]}));
   [[U,-1.42,2.98],[Fi,1.42,3.05],[Le,0,3.85]].forEach(([f,x,zz],i)=>{const L_=f==Le,wd=Math.sin(t*5);z(f,{pos:[x,0,zz],ry:PI+(i==0?.0:0),sitz:0,mund:i==0?mu[0]:0,smile:-.8,auge:.5,angry:.75,brow:-.1,look:i==0&&!zw(t,'u4')?[-.5,0]:i==1?[.5,0]:[0,0],kopf:[0,0,.03*Math.sin(t*1.5+i)],hl:L_?null:i==1?[-.42,1.2,.4+.1*wd]:[-.24,1.0,.42],hr:L_?[.2,1.2,.4]:i==0?[.42,1.14,.42]:[.24,1.0,.42],dick:L_?1.62:1,blink:bl(i*.3)})});SCH.visible=R;SCH.scale.setScalar(1.45);SCH.position.set(0,2.35,3.35);SCH.rotation.set(.1,0,.05*Math.sin(t));FLA[0].visible=R;FLA[0].position.copy(U.localToWorld(V(.44,1.2,.5)));FLA[0].rotation.set(0,0,0)}}
 // Lehrer
 if(TV||BV&&0){const m=rolle('T',s);z(TE,{pos:[0,0,-4.2],ry:0,mund:m,smile:-.7,angry:zw(t,'t6')||zw(t,'t1')?.9:.6,brow:.3,auge:.75,look:[0,0],kopf:[.06*m*Math.sin(t*9),0,.03*Math.sin(t*2)],hr:zw(t,'t6')?[.36,1.3+.07*Math.sin(t*16),.44]:zw(t,'t1')?[.36,1.42+.04*Math.sin(t*12),.3]:[.36,1.05,.4],blink:bl(.5)})}
 // Riesenkugel am Seil
 if(n=='RG'){RIE.visible=true;RIE.scale.setScalar(.62);RIE.position.set(1.2,2.12+.03*Math.sin(t*7),2.9);RIE.rotation.set(.3,t*.3,0)}
 const o=kugelort(t);if((BV||NN&&!neu||n=='RI')&&t<IMP&&n!='NO'){RIE.visible=true;RIE.scale.setScalar(.62);RIE.position.copy(o);RIE.rotation.set(t>HEIM?-(t-HEIM)*3:.2,.4,0);const ob=o.clone().add(V(0,.6,0));if(t<LOS)S1([ob,HK.clone().add(V(0,-.05,0)),V(0,4.3,0),V(0,3.6,2.6)],40);if(t>=RUCK-.12){S2([ob,ob.clone().lerp(PV,.5),PV],20);SLE.visible=true;SLE.position.copy(ob).add(V(0,.1,-.1))}}
 if(n=='NO'){const v=.25*Math.sin(u*2.4);S2([PV,V(v*.5,3.4,-.6),V(v,2.55,-1.4)],20);SLE.visible=true;SLE.scale.setScalar(1.7);SLE.position.set(v,2.5,-1.48)}else SLE.scale.setScalar(1);
 if(t>=IMP&&t<IMP+1.5&&R)MAT.forEach((q,i)=>{const w=t-IMP,a=h(i)*6.283;q.visible=true;q.position.set(Math.cos(a)*(1+3*h(i+.4))*w,1.55+(Math.sin(a)*2.2+1.3)*w-4.9*w*w,2.35-(1+2.6*h(i+.6))*w);if(q.position.y<.08)q.position.y=.08});
 WINM.forEach(([q,c_])=>q.color.set(c_));TUR.rotation.y=0;LI.visible=false}
'''
sch=r'''
const PZ=['k1','a1'].map(i=>P[i].s+.35);
const FOT=[];const knips=(t,n,p,l,f)=>{const c={t:t-.5,n,p,l,f,q:1};cam.fov=f;cam.aspect=1.35;cam.position.set(...p);cam.lookAt(...l);cam.updateProjectionMatrix();spiel({t,env:0},c);licht(t,c);r.render(sc,cam);cam.aspect=9/16;const o=document.createElement('canvas');o.width=740;o.height=548;o.getContext('2d').drawImage(cv,0,0,740,548);return o};
const fotos=()=>{for(let i=0;i<14;i++)FOT.push(knips(at('v1')+.1+i*.11,'RZ',[-.05,1.8,-1.2],[-.05,1.2,3],44))};
function schrift(s,c){const t=s.t,n=c.n,u=t-c.t;
 if(n=='FO'){const q=g.createRadialGradient(540,800,60,540,900,1200);q.addColorStop(0,'#4ac0c8');q.addColorStop(1,'#20407a');g.fillStyle=q;g.fillRect(0,0,1080,1920);const w=t-W3;mit(540,790,pop(t,c.t-.05),()=>{PL(-440,-420,880,800,64,'#15161f','#fff',10);const k=Math.floor(Math.max(0,w)*10)%26,o=FOT[k<14?k:26-k]||FOT[0];g.save();g.beginPath();g.roundRect(-400,-300,800,592,26);g.clip();g.drawImage(o,-400,-300,800,592);g.restore();TX('BEWEIS-VIDEO',-60,-358,64,'#fff');if(w%1<.6){g.fillStyle='#ff2f3a';g.beginPath();g.arc(300,-358,20,0,7);g.fill()}TX('REC',362,-355,40,'#fff');PL(-360,322,720,14,7,'#444a5c');PL(-360,322,720*cl(w/2.9),14,7,'#ff3b4a')},-.03);mit(540,1330,pop(t,W3+1.4),()=>{TX('Diesmal NICHT',0,-55,92,'#fff',{st:26});TX('die Selfiekamera!',0,55,92,'#ffd23f',{st:26})},.02);untertitel(t);return}
 if(n=='PA'){const q=g.createLinearGradient(0,0,0,1920);q.addColorStop(0,'#3a2a44');q.addColorStop(1,'#1a1230');g.fillStyle=q;g.fillRect(0,0,1080,1920);const w=t+.35;mit(540,820,1,()=>{PL(-430,-560,860,1060,18,'#fff8e2','#d8c8a0',6);const zl=(s_,y,f_,a,c_='#22305a')=>{const k=cl((w-a)/.22);if(k<=0)return;g.save();g.beginPath();g.rect(-430,y-f_,860*k,f_*2);g.clip();TX(s_,0,y,f_,c_,{f:FR_,w:700});g.restore()};zl('OPERATION',-400,110,-1);zl('RACHE',-250,190,-1,'#e2303a');zl('1. Riesenkugel',-60,84,.5);zl('2. Seil',70,84,.75);zl('3. Zielen (wichtig!)',200,76,1.0);zl('STRENG GEHEIM',370,84,1.25,'#e2303a')},-.03);untertitel(t);return}
 if(n=='RW'&&t<at('l2')){mit(540,330,pop(t,at('w0',.02)),()=>{TX('DIE LETZTE REIHE',0,-95,92,'#fff',{st:26});TX('TEIL 2',0,50,200,'#ffd23f',{st:34})},-.02);mit(540,1440,pop(t,at('w0',.45)),()=>{PL(-420,-62,840,124,28,'rgba(14,12,20,.9)','#ffd23f',7);TX('Am nächsten Morgen, 7:41',0,4,56,'#fff')})}
 if(n=='BA')mit(540,330,pop(t,H1+1.2),()=>TX('FALLE BEREIT',0,0,122,'#ffd23f',{st:28}),-.04);
 const pz=PZ.filter(x=>t>=x).length;if(pz&&n=='N'&&t<at('t1')){const l=PZ[pz-1],k=1+.25*Math.max(0,1-(t-l)/.2);mit(540,250,k*pop(t,PZ[0]),()=>{PL(-330,-62,660,124,28,'rgba(14,12,20,.9)','#ffd23f',7);TX('HEUTE GEPETZT:',-70,4,50,'#fff');TX(String(pz),225,5,86,'#ffd23f')})}
 if(n=='RN'&&zw(t,'f1'))['3','2','1'].forEach((z_,i)=>{const w=P.f1.words[i],nx=P.f1.words[i+1]?.s??99;if(t>=w.s&&t<nx)mit(540,310,pop(t,w.s),()=>TX(z_,0,0,260,'#ffd23f',{st:36}))});
 if(n=='NU'&&t>RUCK+.55&&t<W2)mit(540,1450,pop(t,RUCK+.55),()=>TX('…',0,-30,220,'#fff',{st:34}));
 if(n=='RN'&&zw(t,'u2'))mit(540,300,pop(t,at('u2',.1)),()=>TX('???',0,0,220,'#ffd23f',{st:34}),.05*Math.sin(t*5));
 if(n=='RI'&&t<IMP)mit(540,330,pop(t,c.t+.05),()=>TX('OH OH …',0,0,150,'#fff',{st:32}),-.04);
 if(t>=IMP&&t<IMP+1.12){const w=t-IMP;if(w<.14){g.fillStyle=`rgba(255,255,255,${.9*(1-w/.14)})`;g.fillRect(0,0,1080,1920)}mit(540,350,pop(t,IMP+.03),()=>TX('PLATSCH!!!',0,0,164,'#8fdcff',{st:34}),-.07)}
 if(n=='RK'&&t<at('t3'))mit(540,330,pop(t,c.t+.05),()=>TX('SELBER GETROFFEN',0,0,84,'#ffd23f',{st:28}),-.03);
 if(n=='RK'&&t>E('t6'))mit(540,330,pop(t,c.t+.05),()=>TX('SCHON WIEDER',0,0,120,'#ff3b4a',{st:28}),-.03);
 if(n=='NO')mit(540,330,pop(t,W4+.15),()=>{TX('WER HAT DEN KNOTEN',0,-55,78,'#fff',{st:24});TX('UMGEBUNDEN?!',0,55,112,'#ff3b4a',{st:30})},-.02);
 if(n=='NV'&&t<at('k8'))mit(540,330,pop(t,W6+.05),()=>{TX('10 MINUTEN SPÄTER',0,-60,88,'#fff',{st:26});if(t>W6+.5)TX('Neuer Sitzplan',0,55,100,'#ffd23f',{st:26})},-.02);
 if(n=='NV'&&zw(t,'k8'))mit(540,280,pop(t,at('k8')),()=>{PL(-400,-66,800,132,28,'#e2303a','#fff',8);TX('PETZE IN AUSBILDUNG',0,5,62,'#fff')},-.03);
 if(n=='RC'&&t<at('u4',-.1))mit(540,340,pop(t,W7+.2),()=>TX('DIE NEUEN CHEFS',0,0,104,'#ffd23f',{st:28}),-.03);
 if(n=='RC'&&t>=at('q1',-.02)){mit(540,330,pop(t,at('q1',.7)),()=>TX('TEIL 3?',0,0,210,'#ffd23f',{st:38}),-.04);mit(540,1470,pop(t,at('q1',1.2)),()=>TX('Wer gewinnt am Ende?',0,0,78,'#fff',{st:22}))}
 untertitel(t)}
window.render=f=>{if(!frisch){frisch=1;CT.forEach(q=>q());fotos()}const t=f/30+.0001,s={t,env:TL.env[f]||0};let i=C.findIndex(c=>c.t>t);if(i<0)i=C.length;const c=C[Math.max(0,i-1)],en=C[i]?.t??TL.dur,u=cl((t-c.t)/(en-c.t)),ein=1+.05*(1-cl((t-c.t)/.13)),im=t>=IMP?Math.exp(-6*(t-IMP))*.09:0;g.globalAlpha=1;
 if(c.n!='FO'&&c.n!='PA'){cam.fov=c.f*mix(1,c.q,u)*ein;cam.far=60;cam.position.set(c.p[0]+.02*Math.sin(t*.9)+im*Math.sin(t*70),c.p[1]+.012*Math.sin(t*1.3)+im*Math.cos(t*83),c.p[2]);cam.lookAt(...c.l);cam.updateProjectionMatrix();spiel(s,c);licht(t,c);r.render(sc,cam);g.drawImage(cv,0,0,1080,1920);const v=g.createRadialGradient(540,900,600,540,930,1250);v.addColorStop(0,'rgba(20,8,14,0)');v.addColorStop(1,'rgba(20,8,14,.32)');g.fillStyle=v;g.fillRect(0,0,1080,1920)}
 schrift(s,c);return out};
window.schnitte=C.map((c,i)=>[c.n,+c.t.toFixed(2),+(C[i+1]?.t??TL.dur).toFixed(2)]);window.shots=TL.lines.map((l,i,a)=>[l.id,l.s,a[i+1]?.s??TL.dur]);
'''
S='\n'.join(schr).replace('YETER|','YETER|GEFILMT|ARBEITET|JEDES|WAREN|')
open('js/reihe3.js','w').write(K+szene+licht+'\n'+S+sch)
