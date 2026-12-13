import json
import sys
S=json.load(open(sys.argv[1]))
FK="file:///home/claude/wb/fontsource-kalam-5.3.1/files"
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:K;font-weight:700;src:url({FK}/kalam-latin-700-normal.woff2)}}
@font-face{{font-family:K;font-weight:400;src:url({FK}/kalam-latin-400-normal.woff2)}}
html,body{{margin:0;width:1080px;height:1920px;background:#FBFBF8;overflow:hidden}}
text{{font-family:K;font-weight:700}}
</style></head><body>
<svg id="svg" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs></defs><g id="board"></g>
<text id="note" x="90" y="1700" style="font:400 30px K;fill:#888"></text>
<g id="hand" style="display:none">
  <g transform="rotate(-8)">
  <path d="M0 0 L22 34 L-6 40 Z" fill="#222"/>
  <rect x="-30" y="34" width="58" height="250" rx="16" fill="#2B2B2B" transform="rotate(-38 0 34)"/>
  <rect x="-30" y="34" width="58" height="40" rx="8" fill="#555" transform="rotate(-38 0 34)"/>
  <path d="M70 70 Q120 40 165 80 Q205 70 230 110 Q270 115 275 165 Q300 200 270 250 Q250 330 160 345 Q60 350 40 260 Q20 200 45 150 Q40 100 70 70 Z" fill="#F3C9A8" stroke="#B9835F" stroke-width="5"/>
  <path d="M95 92 Q130 110 128 150 M170 92 Q195 120 185 160 M225 128 Q240 160 225 195" fill="none" stroke="#B9835F" stroke-width="5" stroke-linecap="round"/>
  <path d="M40 150 Q10 120 30 95 Q55 75 85 110" fill="#F3C9A8" stroke="#B9835F" stroke-width="5"/>
  </g>
</g>
</svg>
<script>
const S={json.dumps(S,ensure_ascii=False)};
const NS='http://www.w3.org/2000/svg', board=document.getElementById('board'), hand=document.getElementById('hand');
const scenes=[]; let t0=0; const TR=0.45;
document.fonts.ready.then(()=>{{}});
function build(){{
 S.scenes.forEach((sc,si)=>{{
  const g=document.createElementNS(NS,'g'); g.style.display='none'; board.appendChild(g); const items=[]; let t=t0+0.15;
  sc.els.forEach((e,ei)=>{{
   if(e.k==='path'){{
     const p=document.createElementNS(NS,'path'); p.setAttribute('d',e.d); p.setAttribute('fill',e.f||'none'); p.setAttribute('stroke',e.c);
     p.setAttribute('stroke-width',e.w); p.setAttribute('stroke-linecap','round'); p.setAttribute('stroke-linejoin','round'); g.appendChild(p);
     const L=p.getTotalLength(); const d=Math.max(0.10,L/(900*sc.speed)); p.style.strokeDasharray=L; p.style.strokeDashoffset=L; if(e.f) p.style.fillOpacity=0;
     items.push({{kind:'p',el:p,L,s:t,d,fill:!!e.f}}); t+=d;
   }} else if(e.k==='glyphs'){{
     e.g.forEach(d0=>{{ const p=document.createElementNS(NS,'path'); p.setAttribute('d',d0); p.setAttribute('fill',e.c); p.setAttribute('stroke',e.c);
       p.setAttribute('stroke-width',1.6); p.setAttribute('stroke-linejoin','round'); g.appendChild(p);
       const L=p.getTotalLength(); const d=Math.max(S.gmin||0.035,L/(2600*sc.speed)); p.style.strokeDasharray=L; p.style.strokeDashoffset=L; p.style.fillOpacity=0;
       items.push({{kind:'p',el:p,L,s:t,d,fill:true,ff:0.08}}); t+=d*0.85; }});
   }} else {{
     const tx=document.createElementNS(NS,'text'); tx.setAttribute('x',e.x); tx.setAttribute('y',e.y); tx.setAttribute('text-anchor',e.a);
     tx.style.fontSize=e.s+'px'; tx.style.fill=e.c; tx.textContent=e.t; g.appendChild(tx);
     const bb=tx.getBBox(); const cp=document.createElementNS(NS,'clipPath'); cp.id='c'+si+'_'+ei; const r=document.createElementNS(NS,'rect');
     r.setAttribute('x',bb.x-10); r.setAttribute('y',bb.y-20); r.setAttribute('height',bb.height+40); r.setAttribute('width',0); cp.appendChild(r);
     document.querySelector('defs').appendChild(cp); tx.setAttribute('clip-path','url(#'+cp.id+')');
     const d=Math.max(0.22,bb.width/(640*sc.speed)); items.push({{kind:'t',el:tx,r,bb,s:t,d}}); t+=d;
   }}
  }});
  const end=t; const out=end+sc.hold; scenes.push({{g,items,start:t0,end,out}}); t0=out+TR;
 }});
 window.TOTAL=t0; document.getElementById('note').textContent=S.note;
}}
function ez(x){{return x<0?0:x>1?1:x;}}
window.setT=function(T){{
 if(!scenes.length) build();
 let hp=null;
 scenes.forEach((sc,i)=>{{
  const vis=T>=sc.start-0.001 && T<sc.out+TR; sc.g.style.display=vis?'':'none'; if(!vis) return;
  const slide=T>sc.out? (T-sc.out)/TR : 0; sc.g.setAttribute('transform','translate('+(-1150*slide*slide)+',0)');
  sc.items.forEach(it=>{{
   const p=ez((T-it.s)/it.d);
   if(it.kind==='p'){{ it.el.style.strokeDashoffset=it.L*(1-p); if(it.fill) it.el.style.fillOpacity=ez((T-it.s-it.d)/(it.ff||0.3));
     if(p>0&&p<1){{ const pt=it.el.getPointAtLength(it.L*p); hp=pt; }} }}
   else {{ it.r.setAttribute('width',(it.bb.width+20)*p); if(p>0&&p<1) hp={{x:it.bb.x+it.bb.width*p,y:it.bb.y+it.bb.height*0.75}}; }}
  }});
 }});
 if(hp){{ hand.style.display=''; hand.setAttribute('transform','translate('+hp.x+','+hp.y+') scale(0.5)'); }} else hand.style.display='none';
 return window.TOTAL;
}};
</script></body></html>'''
open(sys.argv[2],'w').write(html)
