s=open('js/karten.js').read()
a=s.index("const strahl=new THREE.Group()"); c=s.index("const e0=["); d=s.index("shot(0,E('v1'")
neu_karte='''KT.hw=ct(504,720,x=>{x.fillStyle='#fff6dc';x.fillRect(0,0,504,720);x.fillStyle='#5a1fa8';x.fillRect(0,0,504,150);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font=`900 74px ${FT}`;x.fillText('ACHTUNG!',252,80);x.fillStyle='#17181c';x.font=`900 64px ${FT}`;x.fillText('NUR GÜLTIG',252,235);x.font=`900 58px ${FT}`;x.fillText('ZUSAMMEN',252,325);x.fillText('MIT DEM',252,395);x.fillStyle='#e0392b';x.fillRect(30,450,444,120);x.fillStyle='#ffe45c';x.font=`900 58px ${FT}`;x.fillText('GOLDDRACHEN',252,513,410);x.fillStyle='#17181c';x.font=`800 40px ${FT}`;x.fillText('Einzeln: 0 €',252,640)});const kh=karte('hw');
'''
kopf=s[:a]+neu_karte+s[a:d]
i=s.index("KF.sort("); j=s.index("function world(s)"); mitte=s[i:j]
ts=s.index("// ---------- Schrift"); hu=s.index("function hud(s)"); schrift=s[ts:hu]; rend=s[s.index("window.render=f=>"):]
w='''
const L2=[.02,.965,-.98];
shot(0,E('v1'),[0,1.52,.16],[1.24,1.36,-.55],60,e0,lF,52);shot(at('v2',.12),E('v2'),e0,lG,46,e0,lG,42);shot(at('v3',.1),E('v3'),e0,lF,56,e0,lF,52);
shot(at('v4',.14),E('v4'),[0,1.52,.1],lK,52,[0,1.52,.02],lK,46);shot(at('v5',.12),E('v5'),e0,lF,56,e0,lG,50);
shot(at('v6',.14),E('v6'),[0,1.52,.08],lK,52,[0,1.52,.0],lK,48);shot(at('r0',.1),E('r0'),[0,1.5,-.2],[-.05,1.42,-1.95],50,[0,1.5,-.35],[-.05,1.44,-1.95],42);shot(at('v7',.1),E('v7'),[0,1.52,-.1],lK,50,[0,1.52,-.15],lK,46);
shot(at('r1',.05),at('r1',.5),[0,1.5,-.4],L2,58,[0,1.45,-.62],L2,52);shot(at('r1',.8),E('v8'),[.02,1.44,-.72],L2,46,[.02,1.42,-.8],L2,41);
shot(at('v9',.14),E('v9'),[0,1.52,.02],lK,50,[0,1.52,-.05],lK,45);shot(at('v10',.12),E('v10'),e0,lF,58,e0,lF,52);shot(at('v11',.0),E('v11'),e0,lG,48,e0,lG,38);
shot(at('v12',.14),E('v12',.1),[0,1.5,.0],[.4,1.36,-1.2],54,[0,1.5,.0],[.75,1.34,-1.0],48);shot(at('v13',.08),E('v13'),e0,lG,54,e0,lG,46);shot(at('v14',.14),E('v14'),[0,1.52,.1],lK,54,[0,1.52,.02],lK,48);
shot(at('r2',.1),at('r2',.9),e0,lG,46,e0,lG,42);shot(at('r2',1.05),at('r2',1.65),[0,1.52,.0],lK,42,[0,1.52,-.05],lK,39);shot(at('r2',1.8),E('r2'),e0,lG,40,[.1,1.5,.08],lG,33);
shot(at('v15',.12),E('v15'),e0,lF,54,e0,lG,48);shot(E('v15',.2),E('v16',.1),e0,lF,56,e0,lF,51);shot(at('v17',.12),E('v17',1.3),e0,lF,55,e0,lF,51);
shot(at('r3',.05),at('r3',1.05),[0,1.5,-.45],[0,.97,-1.0],56,[0,1.46,-.6],[0,.97,-1.0],48);shot(at('r3',1.2),E('r3',-.05),[0,1.48,-.55],[0,1.0,-1.0],54,[0,1.5,-.4],[0,1.06,-1.0],58);
shot(at('v18',.16),E('v18'),[0,1.52,.12],[-.05,1.5,-1.95],58,[0,1.52,.02],[-.05,1.46,-1.95],50);shot(at('v19',.14),E('v19'),e0,[1.28,1.35,-.55],60,e0,lF,54);shot(at('v20',.1),TL.dur,e0,lF,56,e0,lF,60);
'''+mitte+'''
function world(s){const t=s.t,k=kam(t),k0=kam(Math.max(0,t-1/30));cam.position.copy(k.p);cam.position.y+=.004*Math.sin(t*1.9);cam.position.x+=.003*Math.sin(t*1.3);cam.fov=k.f;kz=Math.tan(29*Math.PI/180)/Math.tan(k.f*Math.PI/360);const jubel=t>at('r3',1.1)&&t<E('v19'),wob=jubel?.010*Math.sin(t*17):t>at('r2')&&t<at('v15')?.002*Math.sin(t*41):0;
 cam.lookAt(cam.position.clone().add(V(Math.sin(k.y)*Math.cos(k.pi),Math.sin(k.pi)+wob,-Math.cos(k.y)*Math.cos(k.pi))));cam.rotateZ(.012*Math.sin(t*.9)-(k.y-k0.y)*.5);cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
 qm.uniforms.blur.value.set(cl((k.y-k0.y)*1.0,-.16,.16),cl((k.pi-k0.pi)*-.55,-.1,.1));
 const zuDir=Math.atan2(-FR[0],.12-FR[2]),mC=talk('C',s),mK=talk('K',s),hin=t>=at('r1')&&t<at('v9');
 const frei=t<at('v15',.1)||t<at('v17');               // hält er den Golddrachen?
 {let o={mouth:mC,blink:(t*.42)%1<.035?1:0,smile:.2,brow:.2+.35*mC,lid:.2,head:[.05*Math.sin(t*8)*mC,.05*Math.sin(t*1.7),.04*Math.sin(t*2.1)],hl:[-.27,.74,.08],hr:[.17,1.02,.38],yr:[-.1,1,.05],pr:[0,0,1],cr:'halt'};
 const bitte=()=>{const b=.05*Math.sin(t*10)*mC;return{hl:[-.16,1.14+b,.4],yl:[.2,1,.05],pl:[1,0,0],cl:'offen',angry:-.8,brow:.7,smile:-.5,head:[.08,0,.12]}};
 if(t<at('v2'))Object.assign(o,bitte());
 if(t>=at('v2')&&t<at('v3'))Object.assign(o,{look:[0,-.4],smile:-.4,lid:.3,angry:-.5});
 if(t>=at('v3',-.1)&&t<at('v4'))Object.assign(o,{hl:[-.42,1.2+.04*Math.sin(t*9),.24],yl:[-.5,.7,.3],pl:[0,.6,.8],cl:'offen',smile:.9,brow:.9});
 if(t>=at('v4')&&t<at('v5'))Object.assign(o,{look:[-1,0]});
 if(t>=at('v5',-.1)&&t<at('v6'))Object.assign(o,{angry:.9,brow:-.1,smile:-.5,hr:[.2,1.2,.36],hl:[-.4,.95,.2],pl:[0,0,1],cl:'faust'});
 if(t>=at('v10',-.1)&&t<at('v12'))Object.assign(o,{hr:[.2,1.22+.04*Math.abs(Math.sin(t*8)),.38],hl:t>at('v11')?[-.12,1.13,.22]:[-.42,1.45+.05*Math.sin(t*14),.1],pl:t>at('v11')?[.3,0,-1]:[0,0,1],yl:t>at('v11')?[.6,.7,.1]:[0,1,0],cl:t>at('v11')?'offen':'faust',smile:1,brow:.5,lid:.38,angry:.5,schief:.8,head:[-.1,0,.09*Math.sin(t*9)]});
 if(t>=at('v12',-.1)&&t<at('v13'))Object.assign(o,{look:[-.3,-.3],eye:mix(1,1.2,ss(at('v12',.8),E('v12'),t)),lid:.1,smile:-.3,mouth:.12,brow:.8});
 if(t>=at('v13',-.05)&&t<at('v14'))Object.assign(o,{hl:[-.32,1.28,.45],yl:[-.1,1,.1],pl:[0,0,1],cl:'offen',eye:1.22,lid:0,brow:1.1,smile:-.5,mouth:Math.max(mC,.25)});
 if(t>=at('v14')&&t<at('v15'))Object.assign(o,{look:t>at('r2',1.7)?[-.1,-1]:[Math.sin(t*4)>0?-1:.4,0],eye:1.12,lid:.08,smile:-.6,angry:-.6,brow:.8,mouth:.1+.05*Math.sin(t*20),head:[.1*ss(at('r2',1.7),at('r2',2.2),t),0,.012*Math.sin(t*37)]});
 if(t>=at('v15')&&t<E('v16',.35)){const q=ss(E('v15',.05),E('v15',.5),t);Object.assign(o,{look:[0,mix(-.8,0,q)],angry:-.9,smile:-.35,brow:.5,lid:.32,head:[mix(.16,.05,q),0,.08],hr:pos3([.17,1.02,.38],[.02,1.14,.62],q)})}
 if(t>=E('v16',.2)&&t<at('v17',.3))Object.assign(o,{hr:[.02,1.14,.62],look:[0,0],angry:-.7,smile:-.1,lid:.2});
 if(t>=at('v17',.3)&&t<at('v19')){const q=ss(E('v17',.05),E('v17',.45),t);Object.assign(o,{hr:pos3([.02,1.14,.62],[.2,1.05,.4],ss(at('v17',.3),at('v17',.8),t)),smile:mix(.2,1,q),brow:.8,eye:1.08,lid:.05,hl:[mix(-.24,-.03,q),mix(.8,1.2,q),mix(.2,.5,q)],yl:[0,1,.15],pl:[0,0,1],cl:'offen'})}
 if(t>=at('v19',-.2)&&t<E('v19')){const hu=Math.abs(Math.sin(t*9))*.05;Object.assign(o,{hl:[-.4,1.55+.07*Math.sin(t*15),.1],cl:'faust',pl:[0,0,1],yl:[0,1,0],hr:[.4,1.5+.07*Math.sin(t*15+1),.12],yr:[0,1,0],cr:'faust',smile:1,eye:1.1,lid:0,brow:.9,mouth:Math.max(mC,.4),hip:hu*.6})}
 if(t>=E('v19'))Object.assign(o,{hl:[-.27,.74,.08],hr:[.27,.74,.08],cr:'locker',yr:[0,-1,.1],smile:t>E('v20')?.8:-.1,eye:t<E('v20',.3)?1.15:1,lid:.1,look:[0,0],brow:t<E('v20')?1:.4,mouth:t>at('v20',.8)&&t<E('v20',.4)?.35:0});
 C.pose({pos:FR,ry:zuDir,...o});C.updateMatrixWorld(true)}
 {let o={mouth:mK,blink:(t*.37+.4)%1<.035?1:0,smile:.3,brow:.2+.4*mK,lid:.2,hl:[-.26,1.0,.4],hr:[.26,1.0,.4],yl:[0,.1,1],yr:[0,.1,1],pl:[0,-1,0],pr:[0,-1,0],cl:'locker',cr:'locker',head:[.06+.05*Math.sin(t*8)*mK,.06*Math.sin(t*1.4),0],look:[.3,0]};let ry=0;
 if(t<at('v5'))Object.assign(o,{hl:[-.1,1.06,.24],hr:[.1,1.02,.27],yl:[1,.1,0],yr:[-1,.1,0],pl:[0,0,-1],pr:[0,0,-1],lid:.42,smile:-.3,brow:.1}),ry=.2;
 if(t>=at('v6',-.1)&&t<at('r0'))Object.assign(o,{hr:[.12,1.12,.6],yr:[0,.2,1],pr:[0,1,0],cr:'offen',brow:.5});
 if(t>=at('r0')&&t<at('r1'))Object.assign(o,{hr:t<at('v7')?[.05,1.32,.42]:[.2,1.2,.42],yr:[-.1,1,.05],pr:[0,0,1],cr:'halt',look:t<at('v7',.6)?[-.1,-.5]:[0,0],angry:t<at('v7')?.5:0,lid:t<at('v7')?.42:.2,head:[t<at('v7')?.16:.04,0,.05*Math.sin(t*5)],brow:t<at('v7')?0:.7});
 if(t>=at('v9',-.1)&&t<at('v10'))Object.assign(o,{hl:[-.36,1.15,.3],hr:[.36,1.15,.3],yl:[-.4,.9,.1],yr:[.4,.9,.1],pl:[0,0,1],pr:[0,0,1],cl:'offen',cr:'offen',angry:-.6,smile:-.4,brow:.6});
 if(t>=at('v14',-.1)&&t<at('v15'))Object.assign(o,{hl:[-.26,1.32+(t>at('r2')?.03*Math.sin(t*16):0),.3],yl:[.3,.95,0],pl:[0,0,1],cl:'zeig',lid:.3,angry:.4,smile:-.1,brow:.4});
 if(t>=at('r3',1)&&t<at('v19',.3))Object.assign(o,{hl:[-.34,1.5+.05*Math.sin(t*15),.14],hr:[.34,1.5+.05*Math.sin(t*15+1),.14],yl:[.1,1,0],yr:[-.1,1,0],pl:[0,0,1],pr:[0,0,1],cl:'offen',cr:'offen',eye:1.2,brow:1.1,smile:1,mouth:Math.max(mK,.35),lid:0});
 K.pose({pos:[-.05,0,-1.92],ry,...o});K.updateMatrixWorld(true)}
 for(const q of[pB,pR,k1,k2,k3,kg_,kd,kh,zehn,strahl])q.visible=false;
 const flach=(q,x,z,rz,y=0)=>{q.visible=true;q.position.set(x,TH+.02+y,z);q.rotation.set(-Math.PI/2,0,rz)};let Li=null,Re=null;
 flach(pR,-.42,-1.12,.35);pR.oben.visible=false;
 // Golddrache
 if(t<at('v17',.8)){kg_.visible=true;kg_.position.copy(C.hw(1,V(0,.125,.03)));blick(kg_,-.08)}else if(t<at('r3')){kg_.visible=true;kg_.position.copy(C.hw(1,V(0,.125,.03)));blick(kg_,-.1)}
 // Diamantkarte
 const halten=(x=-.07,y0=-.2,rz=.14)=>{const y=y0+.006*Math.sin(t*2.4);kd.visible=true;kd.position.copy(camW(x,y,-.48));blick(kd,rz);Li={p:[x-.035,y-.14,-.47],y:[.25,.95,0],z:[.2,0,-1],f:'halt'}};
 if(t<at('r0',.05)){const z=ss(at('v6',.9),E('v6',.2),t);halten(-.07,-.2+.09*z)}
 else if(t<at('r1')){kd.visible=true;kd.position.copy(K.hw(1,V(0,.1,.03)));blick(kd,.06)}
 else if(hin){const q=ss(at('r1',.25),at('r1',.75),t),y=.16*Math.sin(q*Math.PI);const zeig=q>.5?kh:kd;flach(zeig,.02,-.98,.05,y);zeig.rotation.y=(q>.5?(q-1):q)*Math.PI;zeig.scale.setScalar(1.25);if(t>at('v8',.1)){const x=mix(-.04,.05,((t-at('v8'))*.9)%1);const w=cam.worldToLocal(V(.02+x,TH+.05,-.868));Re={p:[w.x+.03,w.y-.075,w.z+.02],y:[-.35,.85,-.35],z:[0,-.5,-.85],f:'zeig',frei:1}}}
 else if(t<at('v12',-.05)){flach(kh,.1,-1.0,.1);kh.scale.setScalar(1);if(t>at('v10'))kh.visible=true}
 else if(t<at('v14')){const z=.02*Math.sin(t*23)*ss(at('v12',.3),E('v12'),t),y=-.12;kd.visible=true;kd.position.copy(camW(-.01,y,-.46));blick(kd,z);Li={p:[-.083,y-.085,-.445],y:[.55,.83,0],z:[.25,0,-1],f:'spitz'};Re={p:[.063,y-.085,-.445],y:[-.55,.83,0],z:[-.25,0,-1],f:'spitz'}}
 else if(t<at('r3'))halten(-.09,-.215,.16);
 kd.scale.setScalar(hin?1.25:1);
 if(t>=at('r3')){const q=ss(at('r3',.1),at('r3',1.0),t);flach(kd,mix(-.26,-.066,q),-1.0,.0);flach(kg_,mix(.26,.066,q),-1.0,.0);const wL=cam.worldToLocal(V(kd.position.x-.04,TH+.03,-.93));if(t<at('r3',1.5)){const w=ss(at('r3',1.15),at('r3',1.45),t);Li={p:[wL.x-.02,wL.y-.06-.4*w,wL.z],y:[.2,.6,-.75],z:[0,-.7,-.7],f:'spitz',frei:1};const wR=cam.worldToLocal(V(kg_.position.x+.04,TH+.03,-.93));Re={p:[wR.x+.02,wR.y-.06-.4*w,wR.z],y:[-.2,.6,-.75],z:[0,-.7,-.7],f:'spitz',frei:1}}
  if(t>at('r3',1.05)&&t<at('v18',.1)){strahl.visible=true;strahl.position.set(0,TH+.012,-1.0);strahl.rotation.set(-Math.PI/2,0,t*.6);strahl.scale.setScalar(ss(1.05,1.35,t-at('r3'))*(1.0+.06*Math.sin(t*9)))}}
 // Gesten
 if(t>at('v17',.05)&&t<at('v17',1.0)){const q=inn(t,at('v17',.05),at('v17',1.0),.2);Re={p:[.13+.02*Math.sin(t*12),mix(-.6,-.17,q),-.46],y:[-.12,.95,-.3],z:[-.3,.1,1],f:'offen'}}
 if(t>E('v17',-.1)&&t<E('v17',1.25)){const c=E('v17',.4),q=ss(c-.4,c,t)*(1-ss(c+.35,c+.75,t));const ho=cam.worldToLocal(C.hw(0,V(0,.05,.03)));Re={p:[mix(.25,ho.x+.012,q),mix(-.6,ho.y-.055,q),mix(-.4,ho.z+.03,q)],y:[-.05,.98,-.15],z:[0,0,-1],f:'offen',frei:1}}
 for(const[a,f]of[['v2','zeig'],['v20','zeig']])if(t>at(a,-.05)&&t<E(a,.2)){const q=inn(t,at(a,-.05),E(a,.2),.2);Re={p:[.12,mix(-.6,-.19,q),-.46],y:[-.12,.95,-.35],z:[-.3,.3,.9],f}}
 du(0,Li&&Li.p,Li&&Li.y,Li&&Li.z,Li&&Li.f,Li&&Li.frei);du(1,Re&&Re.p,Re&&Re.y,Re&&Re.z,Re&&Re.f,Re&&Re.frei);sc.updateMatrixWorld(true)}
'''+schrift+'''
function hud(s){const t=s.t;if(t<P.q1.s){pill(446,130,188,62,16,'rgba(16,17,24,.9)');tx('TEIL 2',540,163,34,'#fff',{w:800})}
 if(t<E('v2'))sc2(540,300,Math.max(.9,pop(t,-.1))*(1-ss(E('v2',-.15),E('v2'),t)),()=>{tx('1 MILLION EURO',0,-40,84,'#ffe45c',{st:22,dy:6});tx('TEILEN ODER BEHALTEN?',0,48,56,'#fff',{st:18,dy:5})});
 const c=caps.find(c=>t>=c.s&&t<c.e);if(c)sc2(540,1400,mix(.88,1,cl((t-c.s)/.09)),()=>{g.font=`900 66px ${FT}`;const k=Math.min(1,960/g.measureText(c.x).width);tx(c.x,0,0,66*k,COL[c.who],{st:17,dy:5})});
 [.3,1.05,1.8,2.55].forEach((a,i)=>{const d=t-at('r2',a);if(d>=0&&d<.75)sc2(540,430,pop(t,at('r2',a),.18),()=>tx(String(4-i),0,0,300,i>1?'#ff4a3d':'#fff',{st:40,dy:10}))});
 {const q=(t-at('r3',1.08))/.35;if(q>=0&&q<1){g.fillStyle=`rgba(255,250,220,${.85*(1-q)})`;g.fillRect(0,0,1080,1920)}}
 {const cs=['#7de9ff','#ff9be0','#ffd23d','#a06bff','#fff'];for(const a of[at('r3',1.12),at('v18',.3),at('v19',.2)]){const d=t-a;if(d>0&&d<2.6)for(let i=0;i<80;i++){const x=540+(h(i)-.5)*1500*Math.min(1,d*2.2),y=700-900*h(i+.3)*Math.min(1,d*3)+900*d*d*(.4+h(i+.6)*.5);g.save();g.translate(x,y);g.rotate(d*6+i);g.scale(1,Math.cos(d*9+i));g.fillStyle=cs[i%5];g.fillRect(-13,-8,26,16);g.restore()}}}
 const q=P.q1.s;if(t>=q){g.fillStyle=`rgba(12,12,20,${.62*ss(0,.3,t-q)})`;g.fillRect(0,0,1080,1920);sc2(540,560,pop(t,q+.1),()=>{tx('HÄTTEST DU',0,-52,104,'#fff',{st:22,dy:6});tx('AUCH GETEILT?',0,62,104,'#ffe45c',{st:24,dy:6})});
  const B=(y,t0,c,c2,a,b,ic)=>sc2(540,y,pop(t,t0)*(1+.012*Math.sin((t-t0)*5)),()=>{pill(-470,-88,940,196,42,'#0c0d12');pill(-460,-80,920,176,36,c2);pill(-460,-86,920,166,36,c);g.beginPath();g.arc(-362,-3,62,0,7);g.fillStyle='#fff';g.fill();tx(ic,-362,0,86,c);tx(a,72,-32,64,'#fff');tx(b,72,34,37,'#fff',{w:800})});
  B(800,q+.45,'#1fa04a','#0f6b2e','JA, KLAR','Halbe-halbe ist halbe-halbe','+');sc2(540,934,pop(t,q+.7),()=>tx('ODER',0,0,44,'#ffe45c',{st:13}));B(1068,q+.9,'#ee2742','#9c1027','NIEMALS','Er war viel zu gierig','–');sc2(540,1270,pop(t,q+1.4),()=>tx('Schreib’s in die Kommentare!',0,0,50,'#fff',{st:14,w:800,i:1}))}}
'''
open('js/karten2.js','w').write(kopf+w+rend)
