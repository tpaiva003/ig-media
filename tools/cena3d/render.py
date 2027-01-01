#!/usr/bin/env python3
"""Cenas 3D para reels: python3 render.py <cena> saida.mp4 [--frames 0,1.5,9] [--mood calm]
Precisa de `npm i three` (pasta indicada em THREE_DIR, por omissão ./node_modules/three). Chrome sem interface, sem GPU."""
import sys,os,subprocess,threading,http.server,functools,pathlib,tempfile,json,wave,time
import numpy as np
from concurrent.futures import ThreadPoolExecutor
H=pathlib.Path(__file__).resolve().parent;TH=pathlib.Path(os.environ.get('THREE_DIR',H/'node_modules/three'));FPS=30
class S(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        p=p.split('?')[0].lstrip('/')
        return str(TH/p[6:]) if p.startswith('three/') else str(H.parent/p)
    def log_message(s,*a):pass
def shots(port,cena,ts,out,idx):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1080,'height':1920});err=[]
        pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' and '404' not in m.text else None)
        pg.goto(f'http://127.0.0.1:{port}/cena3d/page.html?c={cena}')
        try:pg.wait_for_function('window.READY===true',timeout=180000)
        except Exception:raise SystemExit('erro na cena: '+' | '.join(err[:4]))
        meta=pg.evaluate('META')
        for k,t in zip(idx,ts) if ts else []:
            pg.evaluate(f'setT({t})');pg.screenshot(path=str(out/f'f{k:05d}.jpg'),type='jpeg',quality=92)
        b.close();return meta
ZONA='''()=>{const o=[];document.querySelectorAll('#cap .c,#cap .b').forEach(e=>{if(e.style.display==='none')return;const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect();if(r.top<218||r.bottom>1570||r.right>962)o.push(e.innerText.slice(0,40)+` [${Math.round(r.top)}-${Math.round(r.bottom)}, dir ${Math.round(r.right)}]`)});const v=[...document.querySelectorAll('#cap .c,#cap .b')].filter(e=>e.style.display!=='none').map(e=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()});for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)if(v[i].top<v[j].bottom-2&&v[j].top<v[i].bottom-2)o.push('legendas sobrepostas');return o}'''
def zonas(port,cena):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1080,'height':1920});pg.goto(f'http://127.0.0.1:{port}/cena3d/page.html?c={cena}&pr=.1');pg.wait_for_function('window.READY===true',timeout=180000);e=set()
        for i in range(int(pg.evaluate('DUR')*2)):pg.evaluate(f'setT({i/2+.45})');e|=set(pg.evaluate(ZONA))
        b.close();return sorted(e)
def garante_three():
    if not TH.exists():
        if 'THREE_DIR' in os.environ:raise SystemExit('THREE_DIR não existe')
        subprocess.run(['npm','i','--no-save','--prefix',str(H),'three@0.188.0'],check=True,stdout=subprocess.DEVNULL)
def sons(ev,dur,path):
    sys.path.insert(0,str(H));import som;som.mistura(ev,dur,path)
def main():
    garante_three();a=sys.argv[1:];cena,out=a[0],pathlib.Path(a[1]);srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),S);threading.Thread(target=srv.serve_forever,daemon=True).start();port=srv.server_port
    W=pathlib.Path(tempfile.mkdtemp(prefix='cena-'))
    if '--zonas' in a:print(cena,zonas(port,cena) or 'zonas OK');return
    if '--frames' in a:
        ts=[float(x) for x in a[a.index('--frames')+1].split(',')];out.mkdir(parents=True,exist_ok=True);t0=time.time();shots(port,cena,ts,out,range(len(ts)));print('ok',round((time.time()-t0)/len(ts),2),'s/fotograma');return
    z=zonas(port,cena)
    if z:raise SystemExit('texto fora da zona segura: '+' | '.join(z))
    meta=shots(port,cena,[],W,[]);n=round(meta['dur']*FPS);J=int(os.environ.get('JOBS','2'));procs=[]
    for j in range(J):
        code=f"import sys;sys.path.insert(0,{str(H)!r});import render,pathlib;ix=list(range({j},{n},{J}));render.shots({port},{cena!r},[i/30 for i in ix],pathlib.Path({str(W)!r}),ix)"
        procs.append(subprocess.Popen([sys.executable,'-c',code]))
    if any(p.wait() for p in procs):raise SystemExit('falhou a captura')
    mood=a[a.index('--mood')+1] if '--mood' in a else 'calm'
    subprocess.run([sys.executable,str(H.parent/'reels/music2.py'),str(meta['dur']),str(W/'m.wav'),cena,mood],check=True);sons(meta['som'],meta['dur'],W/'s.wav')
    subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',str(W/'f%05d.jpg'),'-i',str(W/'m.wav'),'-i',str(W/'s.wav'),'-filter_complex',f"[1]volume=.34[a];[a][2]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,afade=t=out:st={meta['dur']-1}:d=1[o]",'-map','0:v','-map','[o]','-c:v','libx264','-preset','slow','-crf','19','-maxrate','4600k','-bufsize','9000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','44100','-t',str(meta['dur']),'-movflags','+faststart',str(out)],check=True)
    rec=H.parent/'som_real/receitas'/f'{out.stem}.json'
    if rec.exists():
        t=out.with_suffix('.sint.mp4');out.rename(t);subprocess.run([sys.executable,str(H.parent/'som_real/misturar.py'),str(rec),str(t),str(out)],check=True);t.unlink()
    else:print('SEM SOM REAL: falta',rec,'(o selo bloqueia)')
    import hashlib
    out.with_suffix('.ficha.json').write_text(json.dumps({'cena':cena,'composicao':meta['composicao'],'textos':meta['textos'],'zonas':'OK','dur':meta['dur'],'sha256':hashlib.sha256(out.read_bytes()).hexdigest()},ensure_ascii=False,indent=1))
    subprocess.run(['rm','-rf',str(W)]);print(out)
if __name__=='__main__':main()
