// Sem Suor: o Vasco ia comprar um café e a IA contou-o como concorrente dele próprio. 5 - 1 = 4.
import {THREE,setup,captions,marca,seg,mix,ease,back} from '../lib.js';
import {boneco,cartao,loja,estudio,sol,sombra,pop,cena,F,textos} from '../mundo.js';
export default async()=>{const D=21.6,ctx=setup({bg:'#1b0f2e',env:.32,exposure:1.14}),{s}=ctx;estudio(s,'#4a2c70',{z:-4.6});sol(s,'#ffd0a8',2.2,[-5,8,7]);s.add(new THREE.HemisphereLight('#c3b0ff','#2a1430',.9));
 const mor=new THREE.Mesh(new THREE.BoxGeometry(9,1.75,2),new THREE.MeshStandardMaterial({color:'#3a2159',roughness:.95}));mor.position.set(0,.875,-2.6);s.add(sombra(mor));
 const X=[-1.44,-.48,.48,1.44],C=[['#e9d8c0','#3c8c86'],['#f1e4cf','#d99a2b'],['#d9d3e6','#7b4a86'],['#e6ead8','#3c6e9e']];
 const PQ=X.map((x,i)=>{const l=loja({cor:C[i][0],toldo:C[i][1],nome:'CAFÉ'});l.scale.setScalar(.56);l.position.set(x,1.75,-2.0);s.add(l);return l});
 const ca=loja({cor:'#fff1dd',toldo:'#ff5a2b',nome:'CAFÉ',w:1.5,h:1.5});ca.position.set(.82,0,-.5);s.add(ca);
 const ven=cartao('À VENDA',{w:1.15,h:.36,fundo:'#ff5a2b',tinta:'#fff',fonte:'700 112px Pop'});ven.rotation.x=0;ven.position.set(.82,0,.75);s.add(ven);
 const eu=boneco({camisa:'#2fa39a',cabelo:'#20140f'});eu.position.set(-.85,0,.35);eu.scale.setScalar(1.02);s.add(eu);
 const n=(x,o={})=>{const q=cartao(x,{w:.46,h:.46,fundo:'#fff',tinta:'#2a1538',fonte:'700 420px Pop',...o});q.rotation.x=0;s.add(q);return q};const N=[1,2,3,4].map(i=>n(String(i))),n5=n('5',{w:.62,h:.62,fundo:'#ff5a2b',tinta:'#fff'});
 const ia=cartao('IA: «5 concorrentes»',{w:1.7,h:.4,fonte:'700 58px Pop',fundo:'#fff',tinta:'#2a1538',linha:'#ff5a2b'}),q4=cartao('4',{w:.9,h:.72,fonte:'700 300px Pop',fundo:'#35b27a',tinta:'#fff',sub:'concorrentes'});[ia,q4].forEach(q=>{q.rotation.x=0;s.add(q)});
 const cam=[[0,[.1,2.5,7.9],[0,1.45,0],33],[7.4,[0,2.6,7.9],[0,1.5,0],33],[11.4,[0,2.6,7.7],[0,1.5,0],33],[12.4,[.12,2.5,7.4],[.06,1.45,0],33],[15.2,[.12,2.5,7.3],[.06,1.45,0],33],[16.2,[0,2.6,7.9],[0,1.5,0],33],[D,[0,2.6,7.7],[0,1.5,0],33]];
 const L=[marca('<b>Sem Suor</b> · automações que uso',D),F(0,3.8,'O Vasco ia comprar este café. A IA <b>errou</b> nos concorrentes.'),F(3.8,7.3,'Ele perguntou à IA quantos concorrentes ia ter naquela rua.'),F(7.3,11.3,'A IA respondeu: cinco. O Vasco achou muitos e foi ver um a um.'),F(11.3,15.1,'O quinto café era… <b>o que ele ia comprar</b>.'),F(15.1,18.4,'Afinal, só tinha quatro concorrentes.'),F(18.4,99,'A IA procura. Tu confirmas.','Segue. O próximo: duas automações minhas a escrever uma por cima da outra.')];
 const go=cena(ctx,cam,captions(L,312));
 return{ctx,dur:D,desce:190,css:{'--ft':'Pop','--fb':'DM','--ac':'#ff9a6b','--tg':'rgba(18,8,32,.86)','--mk':'#0f0719'},nota:'',som:[[4,'papel'],[7.5,'encaixe'],[8.3,'encaixe'],[8.8,'encaixe'],[9.3,'encaixe'],[9.8,'encaixe'],[10.3,'vento'],[11.6,'carimbo'],[15.3,'apagar'],[15.7,'encaixe']],textos:textos(L),
 update(t){eu.vida(t);eu.humor(t<3.8?-1:t<11.5?0:t<15.2?-1:1);eu.olha(t<3.8?.6:t<7.3?.1:t<11.3?Math.sin((t-8)*1.7)*.5:t<15.2?.7:.25,t>7.3&&t<11.3?-.3:0);eu.bracos(t>11.5&&t<14.5?2.1:.2,t<3.8?1.3+Math.sin(t*5)*.12:t>11.5&&t<14.5?2.1:t>15.6?1.7+Math.sin(t*7)*.2:.25);eu.salto(seg(t,11.5,12)||seg(t,15.6,16.1));
  pop(ia,t,4.2,7.9);ia.position.set(-.72,1.98,.35);
  N.forEach((q,i)=>{const a=8.3+i*.5,v=back(seg(t,a,a+.4));q.visible=t>a;q.position.set(X[i],2.62+(1-v)*1.2,-1.75);q.scale.setScalar(Math.max(.01,Math.min(1.05,v)))});
  const v=ease(seg(t,10.5,11.5));n5.visible=t>10.5&&t<15.6;const sai=ease(seg(t,15.2,15.6));n5.position.set(.82,mix(3.6,1.6,v)+sai*.5,.1);n5.scale.setScalar(Math.max(.01,(t>11.6?1+.25*back(seg(t,11.6,12)):1)*(1-sai)));
  PQ.forEach(l=>l.vm.emissiveIntensity=t>11.4&&t<15.2?.15:1.1);ven.scale.setScalar(t>11.6&&t<15.2?1+Math.sin(t*6)*.04:1);pop(q4,t,15.7,18.4);q4.position.set(-.85,1.98,.3);go(t)}}};
