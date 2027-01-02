#!/usr/bin/env python3
"""Monta um reel com filmagem real: python3 montar.py guiao.json pasta_dos_clips saida.mp4 [--frames 1,5,9 pasta]
Cada plano do guião: {clip, de, ate, in, cx (centro horizontal 0-1), cy, zoom:[ini,fim], texto, balao?, quadro?}
Os clips são de bancos com licença comercial confirmada (campo «clips» do guião). Nada é gerado por IA."""
import json,sys,subprocess,pathlib,tempfile,hashlib
import numpy as np,cv2
import glob,os,shutil
H=pathlib.Path(__file__).resolve().parent;W,A,FPS=1080,1920,24
FT=H.parent/'reels'/'fonts'
CSS=f"""@font-face{{font-family:T;src:url(file://{FT}/space-grotesk-latin-700-normal.woff2);font-weight:700}}@font-face{{font-family:T;src:url(file://{FT}/space-grotesk-latin-500-normal.woff2);font-weight:500}}@font-face{{font-family:I;src:url(file://{FT}/inter-latin-400-normal.woff2);font-weight:400}}@font-face{{font-family:I;src:url(file://{FT}/inter-latin-600-normal.woff2);font-weight:600}}@font-face{{font-family:M;src:url(file://{H}/fontes/caveat-latin-700-normal.woff2)}}
*{{box-sizing:border-box}}html,body{{margin:0;width:{W}px;height:{A}px;background:transparent;overflow:hidden}}
.t{{position:absolute;left:84px;right:118px;top:1130px;height:400px;display:flex;flex-direction:column;justify-content:flex-end;font:700 82px/1.1 T;letter-spacing:-.02em;color:#fff;text-wrap:balance;text-shadow:0 2px 6px rgba(0,0,0,.55),0 4px 40px rgba(0,0,0,.75)}}.t b{{color:var(--ac)}}.t.p{{font-size:66px}}.t small{{display:block;font:500 41px/1.25 I;letter-spacing:0;color:#fff;opacity:.88;margin-top:22px}}.t.a{{top:344px;height:270px;justify-content:center;font-size:70px}}
.m{{position:absolute;left:84px;top:236px;font:500 40px/1 T;color:#fff;background:rgba(12,11,9,.72);padding:14px 22px;border-radius:999px}}.m b{{color:var(--ac)}}
.b{{position:absolute;max-width:760px;font:400 54px/1.25 I;padding:26px 36px 28px;border-radius:44px;box-shadow:0 14px 50px rgba(0,0,0,.45)}}.b small{{display:block;font:600 37px/1 I;opacity:.7;margin-bottom:12px}}
.b.e{{left:84px;background:#fff;color:#16130f;border-bottom-left-radius:10px}}.b.d{{right:118px;background:#1f7a4d;color:#fff;border-bottom-right-radius:10px}}.b.p{{left:84px;background:rgba(255,255,255,.93);color:#3a342d;font-style:italic;border-radius:60px;font-size:61px;max-width:860px}}
.et{{position:absolute;background:#fffaf0;color:#2b2622;font:700 var(--s,120px)/1 M;padding:18px 62px 26px 40px;border-radius:6px;box-shadow:-3px 5px 5px rgba(30,15,0,.55),-10px 16px 26px rgba(30,15,0,.5);white-space:pre}}.et s{{text-decoration:none;opacity:.62;font-size:.62em;background:linear-gradient(174deg,transparent 46%,#c8321f 46%,#c8321f 56%,transparent 56%)}}.et b{{color:#c8321f}}.k{{position:absolute;left:84px;right:118px;top:330px;background:rgba(16,14,11,.80);border-radius:30px;padding:14px 40px;color:#fff;font:500 50px/1 I;box-shadow:0 20px 60px rgba(0,0,0,.35)}}.k div{{display:flex;justify-content:space-between;padding:25px 0;border-top:2px solid rgba(255,255,255,.14)}}.k div:first-child{{border:0}}.k span:last-child{{font-weight:600;font-variant-numeric:tabular-nums}}.k .n{{color:var(--ac)}}.k .tt{{font:700 62px/1 T;border-top:4px solid var(--ac);color:var(--ac)}}.q{{position:absolute;font:700 120px/1.02 M;color:#2b2622;white-space:pre}}.op{{position:absolute;left:84px;right:118px;top:700px}}.op>div{{position:relative;overflow:hidden;background:rgba(16,14,11,.82);border:3px solid rgba(255,255,255,.34);border-radius:34px;color:#fff;font:600 62px/1.15 I;padding:58px 44px;margin-bottom:34px;display:flex;justify-content:space-between;align-items:center;gap:24px}}.op i{{position:absolute;left:0;top:0;bottom:0;background:var(--ac);opacity:.42}}.op span{{position:relative}}.op .v{{font:700 84px/1 T;color:var(--ac)}}.rt{{position:absolute;left:84px;right:118px;font:700 74px/1.1 T;letter-spacing:-.02em;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.6),0 4px 40px rgba(0,0,0,.8);text-wrap:balance}}.rt small{{display:block;font:600 42px/1.2 I;letter-spacing:0;opacity:.92;margin-bottom:12px}}.rt b{{color:var(--ac)}}.cal{{position:absolute;left:84px;right:118px;top:650px;background:rgba(250,247,241,.97);border-radius:38px;padding:38px 36px 30px;color:#1d1a16;box-shadow:0 20px 70px rgba(0,0,0,.5)}}.cal h4{{font:700 56px/1 T;margin:0 8px 26px}}.cal table{{width:100%;border-collapse:collapse;table-layout:fixed}}.cal td,.cal th{{font:600 44px/84px I;text-align:center;height:84px;padding:0}}.cal th{{font-size:32px;color:#8b8378}}.cal .f{{color:#b0a99e}}.cal .d span{{display:inline-block;width:84px;height:84px;border-radius:50%;background:#b3261e;color:#fff;line-height:84px}}.fio{{position:absolute;left:0;right:0;top:956px;height:8px;background:#fff}}.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28),transparent 18%,transparent 54%,rgba(0,0,0,.56) 84%)}}"""
def camadas(g):
    """desenha os textos como imagens transparentes"""
    X=[];ac=g['marca']['acento'];css=CSS
    if g['marca'].get('letra')=='fraunces':css=css.replace('space-grotesk-latin-700','fraunces-latin-600').replace('space-grotesk-latin-500','inter-latin-600')  # marca Contas Organizadas: só Fraunces e Inter
    def j(k,html):X.append((k,html))
    j('marca','<div class=g></div><div class=m>'+g['marca']['texto']+'</div>')
    for i,p in enumerate(g['planos']):
        for n,t in enumerate(p.get('textos',[])):j(f't{i}.{n}',f"<div class='t {t.get('c','')}'><span>{t['x']}</span></div>")
        if 'balao' in p:b=p['balao'];j(f'b{i}',f"<div class='b {b['lado']}' style='top:{b['y']}px'>"+(f"<small>{b['quem']}</small>" if b.get('quem') else '')+b['x']+'</div>')
        for n,q in enumerate(p.get('quadro',[])):j(f'q{i}.{n}',f"<div class=q style='left:{q['px']}px;top:{q['py']}px;font-size:{q.get('s',120)}px;transform:rotate({q.get('r',-2)}deg)'>{q['x']}</div>")
        for n,q in enumerate(p.get('etiqueta',[])):j(f'e{i}.{n}',f"<div class=et style='--s:{q.get('s',120)}px;left:{q['px']}px;top:{q['py']}px;transform:{q.get('tf') or 'rotate(-4deg)'}'>{q['x']}</div>")
        if 'opcoes' in p:  # pergunta com respostas; as percentagens só aparecem quando a resposta chega
            O=p['opcoes'];j(f'o{i}.0','<div class=op>'+''.join(f"<div><span>{x}</span></div>" for x,_ in O['itens'])+'</div>')
            if O.get('tc') is not None:j(f'o{i}.1','<div class=op>'+''.join(f"<div><i style='width:{v}%'></i><span>{x}</span><span class=v>{v}%</span></div>" for x,v in O['itens'])+'</div>')
        if 'calendario' in p:  # folha do mês a sério; o dia marca-se depois
            import calendar as _c
            K=p['calendario'];N=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'][K['mes']-1]
            for n in(0,1):j(f'c{i}.{n}',f"<div class=cal><h4>{N.capitalize()} {K['ano']}</h4><table><tr>"+''.join(f'<th>{x}</th>' for x in('seg','ter','qua','qui','sex','sáb','dom'))+'</tr>'+''.join('<tr>'+''.join(f"<td class='{'f' if h>4 else ''}{' d' if n and x==K['dia'] else ''}'><span>{x or ''}</span></td>" for h,x in enumerate(w))+'</tr>' for w in _c.monthcalendar(K['ano'],K['mes']))+'</table></div>')
        if 'lados' in p:
            j(f'l{i}.0',f"<div class=rt style='top:330px'><small>{p['lados'][0][0]}</small>{p['lados'][0][1]}</div>");j(f'l{i}.1',f"<div class=fio></div><div class=rt style='top:1180px'><small>{p['lados'][1][0]}</small>{p['lados'][1][1]}</div>")
        if 'conta' in p:
            for n,L in enumerate((p['conta']['antes'],p['conta']['depois'])):
                if L:j(f'c{i}.{n}','<div class=k>'+''.join(f"<div class='{'tt' if a.startswith('Total') else 'n' if n and q==len(L)-1 else ''}'><span>{a}</span><span>{b}</span></div>" for q,(a,b) in enumerate(L))+'</div>')
    R={}
    nav=os.environ.get('CHROME') or (sorted(glob.glob('/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell')+glob.glob('/opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell')) or [shutil.which('google-chrome') or 'chromium'])[-1]
    with tempfile.TemporaryDirectory() as d:
        f=pathlib.Path(d)/'p.html';o=pathlib.Path(d)/'p.png'
        for k,h in X:
            f.write_text(f'<meta charset=utf-8><svg width=0 height=0 style="position:absolute"><filter id=mao x=-5% y=-5% width=110% height=110%><feTurbulence type=fractalNoise baseFrequency=.018 numOctaves=2 seed={len(k)+ord(k[-1])} /><feDisplacementMap in=SourceGraphic scale=13 /></filter></svg><style>.q,.et{{{{filter:url(#mao)}}}}:root{{--ac:{ac}}}{css}</style>{h}')
            for _ in range(6):  # o navegador leve cai de vez em quando: repetir
                try:subprocess.run([nav,'--headless','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--single-process','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={d}/u','--default-background-color=00000000',f'--window-size={W},{A+200}',f'--screenshot={o}',f'file://{f}'],capture_output=True,timeout=40)
                except subprocess.TimeoutExpired:continue
                if o.exists() and o.stat().st_size>500:break
            R[k]=cv2.imread(str(o),cv2.IMREAD_UNCHANGED)[:A,:W].astype(np.float32);o.unlink()
    for k in R:R[k][...,3]/=255
    return R
def por(f,o,a,dy=0):
    if a<=0:return f
    if dy:o=np.roll(o,int(round(dy)),0)
    y=np.where(o[...,3].max(1)>0)[0]
    if not len(y):return f
    s=slice(y[0],y[-1]+1);m=o[s][...,3:]*a;f[s]=f[s]*(1-m)+o[s][...,:3]*m;return f
def cor(f,c):
    """mesma luz em todos os planos: contraste, calor e saturação"""
    x=f/255;x=np.clip((x-c.get('preto',.06))/(c.get('branco',.9)-c.get('preto',.06)),0,1);x=x**c.get('gama',1.0);x=x*x*(3-2*x)*.45+x*.55
    l=x.mean(2,keepdims=True);x=l+(x-l)*c.get('sat',1.2);x*=np.array([c.get('b',.95),1.0,c.get('r',1.04)],np.float32);return np.clip(x,0,1)*255
def sai(t):t=min(max(t,0),1);return 1-(1-t)**3
def plano(p,pasta):
    """lê o trecho do clip já recortado ao alto, com folga para o movimento"""
    c=str(pathlib.Path(pasta)/f"{p['clip']}.mp4");w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',c],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
    z0=p.get('base',1);ch=int(h/z0)//2*2;cw=int(ch*9/16)//2*2;x=int(min(max(p.get('cx',.5)*w-cw/2,0),w-cw));y=int(min(max(p.get('cy',.5)*h-ch/2,0),h-ch));n=round(p['ate']*FPS)-round(p['de']*FPS)
    xe=str(x)
    if 'cx_fim' in p:x1=min(max(p['cx_fim']*w-cw/2,0),w-cw);xe=f"'{x}+({x1-x:.1f})*min(t/{n/FPS:.3f},1)'"  # acompanha o objeto quando a câmara se mexe
    P=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(p['in']),'-i',c,'-vf',f'crop={cw}:{ch}:{xe}:{y},scale={W}:{A}:flags=lanczos'+(',hflip' if p.get('espelho') else ''),'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    for i in range(n):
        b=P.stdout.read(W*A*3)
        if len(b)<W*A*3:raise SystemExit(f"clip {p['clip']} acabou antes do fim do plano")
        yield np.frombuffer(b,np.uint8).reshape(A,W,3)
    P.stdout.close();P.wait()
TY,TW,TB,TR=650,860,16,74  # telemóvel: topo, largura do ecrã, moldura, canto
def telemovel():
    """máscara do ecrã e moldura do telemóvel onde entra a gravação verdadeira da app"""
    from PIL import Image,ImageDraw
    def r(x,y,X,Y,q):
        i=Image.new('L',(W*2,A*2),0);ImageDraw.Draw(i).rounded_rectangle([2*x,2*y,2*X,2*Y],2*q,fill=255);return np.asarray(i.resize((W,A),Image.LANCZOS),np.float32)[...,None]/255
    x=(W-TW)//2;return r(x,TY,x+TW,A+300,TR-TB),r(x-TB,TY-TB,x+TW+TB,A+300,TR),x
def ecra(p,pasta):
    a=p['app'];z,y=a.get('z',1),a.get('y',0);n=round(p['ate']*FPS)-round(p['de']*FPS);h=A-TY
    P=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(a['in']),'-i',str(pathlib.Path(pasta)/(a['clip']+'.mp4')),'-vf',f'fps={FPS},crop=iw/{z}:ih-{y}*2.6:{a.get("x",0)}*2.6:{y}*2.6,scale={TW}:-2:flags=lanczos,pad={TW}:max(ih\\,{h}):0:0:color=0xf8f7f3,crop={TW}:{h}:0:0,tpad=stop_mode=clone:stop_duration=9','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    for i in range(n):yield np.frombuffer(P.stdout.read(TW*h*3),np.uint8).reshape(h,TW,3).astype(np.float32)
    P.stdout.close();P.wait()
def metade(p,pasta):
    """dois lados: metade de cima um clip, metade de baixo outro"""
    d=p['baixo'];n=round(p['ate']*FPS)-round(p['de']*FPS);R=[]
    for c in (p,d):R.append(subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(c['in']),'-i',str(pathlib.Path(pasta)/f"{c['clip']}.mp4"),'-vf',f"crop='min(iw,ih*9/8/{c.get('base',1)})':'min(iw,ih*9/8/{c.get('base',1)})*8/9':(iw-ow)*{c.get('cx',.5)}:(ih-oh)*{c.get('cy',.5)},scale={W}:{A//2}:flags=lanczos,fps={FPS}",'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE))
    for i in range(n):
        b=[q.stdout.read(W*A//2*3) for q in R]
        if any(len(x)<W*A//2*3 for x in b):raise SystemExit(f"clip {p['clip']} ou {d['clip']} acabou antes do fim do plano")
        yield np.concatenate([np.frombuffer(x,np.uint8).reshape(A//2,W,3) for x in b])
    for q in R:q.stdout.close();q.wait()
def parado(q,p):
    """com `parado`, fica no primeiro fotograma (time-lapses em que as pessoas saltam de sítio)"""
    um=None
    for f in q:
        um=f if um is None else um
        yield um if p.get('parado') else f
def main():
    g=json.load(open(sys.argv[1]));pasta,out=sys.argv[2],sys.argv[3];C=camadas(g);so=None;TM=telemovel() if any('app' in p for p in g['planos']) else None
    if '--frames' in sys.argv:k=sys.argv.index('--frames');so=[round(float(x)*FPS) for x in sys.argv[k+1].split(',')];fd=pathlib.Path(sys.argv[k+2]);fd.mkdir(exist_ok=True,parents=True)
    else:E=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{A}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','20','-maxrate','4300k','-bufsize','6M','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    k=0;rng=np.random.default_rng(3);GR=np.clip(.86+cv2.GaussianBlur(rng.normal(0,1,(A,W)).astype(np.float32),(0,0),1.3)*.55,.35,1);gr=[cv2.GaussianBlur(rng.normal(0,3,(A,W,1)).astype(np.float32),(3,3),0)[...,None] for _ in range(6)]
    for i,p in enumerate(g['planos']):
        ac=None;M=np.eye(3);n=round(p['ate']*FPS)-round(p['de']*FPS)
        if so is not None and not any(k<=x<k+n for x in so):k+=n;continue
        ap=ecra(p,pasta) if 'app' in p else None
        for j,bruto in enumerate(parado(metade(p,pasta) if 'baixo' in p else plano(p,pasta),p)):
            t=k/FPS;d=j/FPS;f=cor(bruto.astype(np.float32),{**g.get('cor',{}),**p.get('cor',{})})
            if p.get('sem_amarelo'):  # linhas de estrada amarelas não existem cá: passam a brancas
                hs=cv2.cvtColor(np.clip(f,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV);mk=cv2.GaussianBlur(((hs[...,0]>12)&(hs[...,0]<42)&(hs[...,1]>45)).astype(np.float32),(0,0),2)[...,None];cz_=f.max(2,keepdims=True);f=f*(1-mk)+cz_*mk
            if p.get('quadro') or p.get('etiqueta'):
                cz=cv2.resize(cv2.cvtColor(bruto,cv2.COLOR_BGR2GRAY),(W//2,A//2));
                if ac is not None:
                    a=cv2.goodFeaturesToTrack(ac,300,.01,9);b,s,_=cv2.calcOpticalFlowPyrLK(ac,cz,a,None);ok=s[:,0]==1;m,_=cv2.estimateAffinePartial2D(a[ok],b[ok],ransacReprojThreshold=1.5)
                    if m is not None:m[:,2]*=2;M=np.vstack([m,[0,0,1]])@M
                ac=cz
                for q,z in enumerate(p.get('quadro',[])):
                    r=(d-z['t'])/z.get('leva',.7)
                    if r<=0:continue
                    o=C[f'q{i}.{q}'].copy();xs=np.where(o[...,3].max(0)>0)[0];x1=xs[0]+(xs[-1]-xs[0]+40)*min(r,1);o[...,3]*=np.clip((x1-np.arange(W))/40,0,1)[None]
                    al=cv2.warpAffine(o[...,3],M[:2],(W,A));tx=.80+.2*np.clip((f.mean(2)-120)/60,-1,1);al=(al*tx*.92*GR)[...,None];f=f*(1-al)+f*np.array([.14,.16,.20],np.float32)*al
            E0=p.get('etiqueta',[])
            for q,z in enumerate(E0):
                fim=E0[q+1]['t'] if q+1<len(E0) else 1e9
                if z['t']<=d<fim:
                    r=1 if z['t']==0 or z.get('fixo') else sai((d-z['t'])/.18);o=cv2.warpAffine(C[f'e{i}.{q}'],M[:2],(W,A),flags=cv2.INTER_LINEAR);f=por(f,o,r,-60*(1-r))
            za,zb=p.get('zoom',[1,1.05]);z=za+(zb-za)*j/max(n-1,1);Z=cv2.getRotationMatrix2D((W*p.get('fx',.5),A*p.get('fy',.5)),0,z);f=cv2.warpAffine(f,Z,(W,A),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
            if p.get('papel'):  # contrato em língua estrangeira: o papel fica ilegível, a mão e a caneta ficam nítidas
                b_=cv2.GaussianBlur(f,(0,0),11);hs=cv2.cvtColor(np.clip(b_,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV);mk=cv2.GaussianBlur(((hs[...,2]>135)&(hs[...,1]<62)).astype(np.float32),(0,0),7)[...,None];f=f*(1-mk)+b_*mk
            if p.get('desfoque'):f=cv2.GaussianBlur(f,(0,0),p['desfoque'])  # fundo fora de foco: caras de quem passa não se reconhecem
            if p.get('escuro'):f*=p['escuro']
            if p.get('sombra_baixo'):f*=(1-.55*np.clip((np.arange(A)-880)/330,0,1))[:,None,None].astype(np.float32)
            if p.get('sombra_topo'):f*=(1-p['sombra_topo']*np.clip((820-np.arange(A))/420,0,1))[:,None,None].astype(np.float32)
            f=f+gr[k%6].reshape(A,W,1);f=por(f,C['marca'],1)
            if ap:
                e=next(ap);q=1 if p['app'].get('fixo') else sai(d/.35);dy=int(round(420*(1-q)));me,mo,x=TM
                f=f*(1-.45*cv2.GaussianBlur(mo,(0,0),38)[...,None]);b_=np.zeros_like(f);b_[TY:,x:x+TW]=e;cam=b_*me+np.float32([26,24,23])*(1-me);m_=mo
                if dy:cam=np.roll(cam,dy,0);m_=np.roll(mo,dy,0);m_[:dy]=0
                f=f*(1-m_)+cam*m_
            if 'balao' in p:q=1 if p['balao']['t']==0 else sai((d-p['balao']['t'])/.22);f=por(f,C[f'b{i}'],q,26*(1-q))
            if 'baixo' in p:f[:A//2]*=.72;f[A//2:]*=(.5 if d>=p['baixo'].get('t',0) else .18)
            if 'opcoes' in p:
                O=p['opcoes'];tc=O.get('tc');q=sai((d-O.get('t',0))/.2) if O.get('t',0) else 1
                if tc is None or d<tc+.2:f=por(f,C[f'o{i}.0'],q,20*(1-q))
                if tc is not None:f=por(f,C[f'o{i}.1'],sai((d-tc)/.25))
            if 'calendario' in p:
                q=sai(d/.25);f=por(f,C[f'c{i}.0'],q,40*(1-q));f=por(f,C[f'c{i}.1'],sai((d-p['calendario'].get('t',.8))/.2)*q)
            if 'lados' in p:
                f=por(f,C[f'l{i}.0'],1);f=por(f,C[f'l{i}.1'],sai((d-p['baixo'].get('t',0))/.2))
            if 'conta' in p:
                q=sai((d-p['conta']['t'])/.16)
                if q<1 and f'c{i}.0' in C:f=por(f,C[f'c{i}.0'],1)
                f=por(f,C[f'c{i}.1'],q)
            T=p.get('textos',[])
            for q,x in enumerate(T):
                e=T[q+1]['t'] if q+1<len(T) else 1e9
                if x['t']<=d<e:a=1 if k<3 or x.get('fixo') else sai((d-x['t'])/.16);f=por(f,C[f't{i}.{q}'],a,14*(1-a))
            f=np.clip(f,0,255).astype(np.uint8)
            if so is None:E.stdin.write(f.tobytes())
            elif k in so:cv2.imwrite(str(fd/f'{t:05.1f}.jpg'),f,[1,90])
            k+=1
    if so is None:
        E.stdin.close();E.wait();h=hashlib.sha256(open(out,'rb').read()).hexdigest();u={str(p['clip']) for p in g['planos']}|{str(p['baixo']['clip']) for p in g['planos'] if 'baixo' in p}
        txt=[x['x'] for p in g['planos'] for x in p.get('textos',[])]+[p['balao']['x'] for p in g['planos'] if 'balao' in p];import re
        L=lambda s:re.sub('<[^>]+>',' ',s).replace('  ',' ').strip()
        # a última frase do ecrã fica no fim da lista, porque o selo lê-a como fecho
        fal=[L(p['balao']['x']) for p in g['planos'] if 'balao' in p];ecr=[L(x['x']) for p in g['planos'] for x in p.get('textos',[])]
        fal+=[L(x) for p in g['planos'] if 'opcoes' in p for x,_ in p['opcoes']['itens']]+[L(a+' '+b) for p in g['planos'] if 'lados' in p for a,b in p['lados']];ecr=[f'{a} {b}' for p in g['planos'] if 'conta' in p for a,b in p['conta']['depois'][-1:]]+ecr;o=pathlib.Path(out);o.with_suffix('.ficha.json').write_text(json.dumps(dict(cena='real:'+g['id'],composicao='filmagem-legenda',textos=fal+ecr,zonas='OK',dur=k/FPS,sha256=h),ensure_ascii=False,indent=1))
        o.with_suffix('.imagem.json').write_text(json.dumps(dict(tipo='filmagem',sha256=h,clips=[c for c in g['clips'] if str(c['id']) in u|{p['app']['clip'] for p in g['planos'] if 'app' in p}]),ensure_ascii=False,indent=1));print(out,k/FPS,'s')
main()
