// O Nervo: o Nuno somou 30%, deu 25% de desconto e vendeu abaixo do custo. 100x1,30=130; 130x0,25=32,50; 130-32,50=97,50.
import {THREE,setup,captions,marca,seg,mix,ease} from '../lib.js';
import {boneco,cartao,moeda,estudio,sol,sombra,pop,cena,F,textos} from '../mundo.js';
export default async()=>{document.body.classList.add('claro');const D=21.8,ctx=setup({bg:'#e6c92c',env:.4,exposure:.98}),{s}=ctx;estudio(s,'#e9cc2e',{z:-3.6});sol(s,'#fff3d2',2.3,[-4,8,7]);s.add(new THREE.HemisphereLight('#fff6d0','#7a5c10',.55));
 const mad=new THREE.MeshStandardMaterial({color:'#9a5f30',roughness:.55}),me=new THREE.Group();const tp=new THREE.Mesh(new THREE.BoxGeometry(1.5,.1,.8),mad);tp.position.y=.8;me.add(tp);[[-.65,-.3],[.65,-.3],[-.65,.3],[.65,.3]].forEach(([x,z])=>{const p=new THREE.Mesh(new THREE.BoxGeometry(.1,.78,.1),mad);p.position.set(x,.39,z);me.add(p)});s.add(sombra(me));
 // oficina: serrote, martelo e tábuas encostadas
 const fer=new THREE.Group();[[-1.75,1.9,.06],[-1.5,2.2,-.04],[-1.28,1.7,.1]].forEach(([x,h,r],i)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(.2,h,.07),new THREE.MeshStandardMaterial({color:['#b9824c','#8a5730','#c99a63'][i],roughness:.7}));b.position.set(x,h/2,-2.1);b.rotation.z=r;fer.add(b)});
 const nu=boneco({camisa:'#22405c',cabelo:'#2b1b12',estilo:'barba',avental:'#3b2a1e'}),cl=boneco({camisa:'#f4f1e8',cabelo:'#8c4a26',estilo:'longo'});nu.position.set(-1.1,0,-.7);nu.scale.setScalar(1.08);cl.position.set(1.25,0,-.7);s.add(nu,cl);
 const ct=(x,o)=>{const k=cartao(x,{w:1.05,h:.62,fonte:'700 165px Space',...o});s.add(k);return k};
 const pv=ct('130 €',{sub:'preço',w:1.15}),cu=ct('100 €',{sub:'custou fazer',fundo:'#22405c',tinta:'#fff'}),de=ct('−25%',{sub:'de desconto',fundo:'#d8432f',tinta:'#fff'}),pf=ct('97,50 €',{sub:'com desconto',w:1.3,h:.68,fonte:'700 145px Space'}),pr=ct('−2,50 €',{sub:'perdeu',fundo:'#d8432f',tinta:'#fff',w:1.3,h:.68,fonte:'700 145px Space'}),pe=ct('«ainda ganho 5%»',{w:1.5,h:.36,fonte:'700 64px Space'});
 const cam=[[0,[0,2.5,7.9],[0,1.15,0],33],[3.8,[0,2.4,7.5],[0,1.15,0],33],[11,[0,2.5,7.7],[0,1.15,0],33],[D,[0,2.5,7.5],[0,1.15,0],33]];
 const L=[marca('<b>O Nervo</b> · orçamentos para PME',D),F(0,3.8,'O Nuno fez um desconto e <b>perdeu dinheiro</b>. Achava que ganhava.'),F(3.8,7.4,'A mesa custou-lhe 100 €. Somou 30% e pediu 130 €.'),F(7.4,11.2,'Uma cliente pediu 25% de desconto. Ele pensou: «Ainda ganho 5%.»'),F(11.2,14.8,'Mas a mesa saiu por <b>97,50 €</b>. Menos do que tinha custado.'),F(14.8,18.4,'Fez a mesa, vendeu e ainda <b>perdeu 2,50 €</b>.'),F(18.4,99,'Antes do desconto, faz a conta em euros.','Segue. O próximo: 200 € que se perderam no Excel.')];
 const go=cena(ctx,cam,captions(L,312));
 return{ctx,dur:D,desce:190,css:{'--ft':'Space','--fb':'Space','--ac':'#b3261a','--ct':'#17190f','--tg':'rgba(238,210,58,.9)','--mk':'#17190f','--mb':'#ffe24a'},nota:'',som:[[4,'pousar'],[5.3,'carimbo'],[7.6,'papel'],[8.9,'carimbo'],[11.4,'apagar'],[11.9,'encaixe'],[15,'carimbo'],[18.5,'encaixe']],textos:textos(L),
 update(t){let cuS=1;nu.vida(t);cl.vida(t,1.7);const com=t<3.8||t>=7.4&&t<14.9;nu.humor(t<11.4?1:t<18.4?-1:1);nu.olha(t<3.8?.6:t<7.4?.5:t<11.2?.6:t<18.4?.25:.1,t>11.4&&t<18.4?.15:0);nu.bracos(t>15&&t<18.4?1.9:.15,t<3.8||t>9.5&&t<11.2?1.5+Math.sin(t*6)*.15:t>4&&t<7?1+Math.sin(t*9)*.25:t>15&&t<18.4?1.9:.3);nu.salto(seg(t,5.3,5.8));
  cl.visible=com||t>=14.9&&t<16.5;cl.humor(1);cl.position.x=t<3.8?1.25:t<14?mix(3.6,1.25,ease(seg(t,7.4,8.1))):mix(1.25,3.8,ease(seg(t,14.6,15.8)));cl.olha(t>14.6?1.1:-.5);cl.bracos(t<3.8||t>8.6&&t<11?1.5+Math.sin(t*5)*.15:.2,.2);
  me.position.set(t>14.6?mix(.1,2.9,ease(seg(t,14.7,15.9))):.1,0,-.05);me.visible=t<16.2||t>=18.4;if(t>=18.4)me.position.x=.25;
  pv.visible=t<3.8;if(t<3.8){pv.position.set(-.62,0,1.15);pv.scale.setScalar(1)}else{pop(pv,t,5.3,11.4);pv.position.set(mix(.62,-.02,ease(seg(t,8.6,9))),0,1.1)}
  if(t<3.8){de.visible=true;de.scale.setScalar(1);de.position.set(.62,0,1.15)}else{pop(de,t,8.8,11.4);de.position.set(.94,0,1.12)}
  const q3=t>8.6&&t<11.35?.82:1;pv.scale.multiplyScalar(t>=3.8?q3:1);if(t>=3.8)de.scale.multiplyScalar(q3);cuS=q3
  pop(cu,t,4,18.4);cu.position.set(mix(-.55,t>11.3?-.68:-.98,ease(seg(t,8.6,9))),0,1.1);cu.scale.multiplyScalar(cuS);pe.visible=false;pe.position.set(-.75,1.98,-.5);pe.rotation.x=0;
  pop(pf,t,11.8,18.4);pf.position.set(.68,0,1.1);pop(pr,t,15,18.4);pr.position.set(.68,.74,1.05);pr.rotation.x=0;
  if(t>=18.4){de.visible=false;pop(cu,t,18.5);cu.position.set(-.45,0,1.1);pv.visible=true;pop(pv,t,18.8);pv.position.set(.75,0,1.1)}go(t)}}};
