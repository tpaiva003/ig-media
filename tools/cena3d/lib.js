// cena3d: biblioteca comum das cenas 3D (Three.js, MIT). Ver LEIA.md.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE, RoundedBoxGeometry };
export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const ease=x=>{x=clamp(x);return 1-Math.pow(1-x,3)};
export const inout=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
export const back=x=>{x=clamp(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const seg=(t,a,b)=>clamp((t-a)/(b-a));
export const mix=(a,b,k)=>a+(b-a)*k;
export function rng(s){return ()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
// câmara por pontos-chave: [[t,[x,y,z],[alvo],fov],...] com transição suave entre pontos
export function camAt(keys,t){let i=0;while(i<keys.length-1&&t>=keys[i+1][0])i++;const a=keys[i],b=keys[Math.min(i+1,keys.length-1)];
  const k=a===b?0:inout((t-a[0])/(b[0]-a[0]));const L=(p,q)=>p.map((v,j)=>mix(v,q[j],k));return{p:L(a[1],b[1]),l:L(a[2],b[2]),f:mix(a[3]||32,b[3]||32,k)}}
export function canvasTex(w,h,draw,aniso=8){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=aniso;t.userData={c,g};return t}
export function paperNoise(g,w,h,amt=10,seed=3){const r=rng(seed),d=g.getImageData(0,0,w,h);for(let i=0;i<d.data.length;i+=4){const n=(r()-.5)*amt;d.data[i]+=n;d.data[i+1]+=n;d.data[i+2]+=n}g.putImageData(d,0,0)}
export function wood(base='#3a2416',dark='#1d110a',seed=5){return canvasTex(1024,1024,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);const r=rng(seed);
  for(let i=0;i<420;i++){const y=r()*h,a=.04+r()*.16;g.strokeStyle=r()>.45?dark:'#6b4529';g.globalAlpha=a;g.lineWidth=.6+r()*3.2;g.beginPath();let yy=y;g.moveTo(0,yy);for(let x=0;x<=w;x+=32){yy=y+Math.sin(x*.006+i)*7+Math.sin(x*.019+i*2)*2.5;g.lineTo(x,yy)}g.stroke()}
  g.globalAlpha=.55;g.fillStyle='#0d0805';for(const y of[256,512,768])g.fillRect(0,y,w,3);g.globalAlpha=1;paperNoise(g,w,h,12,seed)})}
// folha fina que se pode curvar: curl em função de y
export function sheet(w,h,tex,{seg=36,rough=.86,back='#efeae0',thick=false}={}){const geo=new THREE.PlaneGeometry(w,h,10,seg);geo.userData.base=geo.attributes.position.array.slice();
  const m=new THREE.MeshStandardMaterial({map:tex,roughness:rough,metalness:0,side:THREE.DoubleSide});const o=new THREE.Mesh(geo,m);o.castShadow=o.receiveShadow=true;
  o.bend=(f)=>{const p=geo.attributes.position,b=geo.userData.base;for(let i=0;i<p.count;i++){const r=f(b[i*3],b[i*3+1]);p.setXYZ(i,b[i*3]+(r.x||0),b[i*3+1]+(r.y||0),r.z||0)}p.needsUpdate=true;geo.computeVertexNormals()};return o}
export function setup({bg='#0b0908',env=.35,exposure=1,fog}={}){
  const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(window.PR||1);r.setSize(1080,1920);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
  r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=exposure;document.getElementById('gl').appendChild(r.domElement);
  const s=new THREE.Scene();s.background=new THREE.Color(bg);if(fog)s.fog=new THREE.Fog(fog[0],fog[1],fog[2]);
  const pm=new THREE.PMREMGenerator(r);s.environment=pm.fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=env;
  const c=new THREE.PerspectiveCamera(32,1080/1920,.1,200);return{r,s,c}}
export function spot(s,col,int,pos,tgt,{angle=.6,pen=.8,size=1024,bias=-.0004,radius=6}={}){const l=new THREE.SpotLight(col,int,0,angle,pen,1.6);l.position.set(...pos);l.target.position.set(...tgt);l.castShadow=true;l.shadow.mapSize.set(size,size);l.shadow.bias=bias;l.shadow.radius=radius;s.add(l,l.target);return l}
// legendas: [{t0,t1,html,cls,y}] em HTML por cima do 3D. A primeira está visível no fotograma 0.
// base: y do título. 284 = em cima; 1230 = em baixo (cena com baixo:true)
export function captions(list,base=284){const root=document.getElementById('cap');const E=list.map(c=>{const d=document.createElement('div');d.className='c '+(c.cls||'');d.style.top=(c.y??(c.cls==='k'?base-(base>900?66:52):base))+'px';d.innerHTML=c.html;root.appendChild(d);return d});
  return t=>list.forEach((c,i)=>{const on=t>=c.t0&&t<c.t1;E[i].style.display=on?'block':'none';if(!on)return;const a=c.t0<=0?1:ease((t-c.t0+.07)/.22),o=Math.min(1,(c.t1-t)/.12);E[i].style.opacity=Math.min(a,c.keep?1:o);E[i].style.transform=`translateY(${(1-a)*26}px)`})}
// etiqueta da marca: fica no ecrã do princípio ao fim, para se saber de quem é o vídeo
export const marca=(html,dur)=>({t0:0,t1:dur+1,cls:'k m',y:232,html,keep:1});
