#!/usr/bin/env python3
"""Banda sonora só com gravações reais: python3 misturar.py receitas/<id>.json video.mp4 saida.mp4

Receita: {id, dur, camadas:[{som, t, de?, dur?, pico|nivel, ...}]}
  som: nome no catalogo.json (autor, fonte e licença obrigatórios; origem tem de ser «gravacao»)
  t: segundo em que o som deve bater; com `golpe` (padrão nos sons com `pico`) o ataque é alinhado ao t
  pico: dBFS do pico (objetos) · nivel: RMS em dBFS (ambientes) · ciclo: repete com passagem suave
  fi/fo: entrada e saída em s · lp/hp: filtro em Hz · pan: -1..1 · sala: nome da acústica · molhado: 0..1
  limpa: redução do chiado da gravação em dB (6 nos objetos, 0 nos ambientes; acima de 12 soa a água, usar `abre`)
  abre: só deixa passar o que fica a menos de N dB do pico (teclas, passos, relógio) · vel: velocidade da fita (0.94 a 1.06 para não repetir)
  curva: [[t, dB], ...] volume ao longo do vídeo
Escreve o vídeo com o som novo (a imagem é copiada tal e qual) e <saida>.som.json com as fontes."""
import hashlib,json,pathlib,re,subprocess,sys
import numpy as np
H=pathlib.Path(__file__).resolve().parent;SR=44100;CAT=json.loads((H/'catalogo.json').read_text())
def abre(n,limpa=0):
    c=CAT[n]
    assert c['origem']=='gravacao' and c['licenca'] and c['fonte'].startswith('http') and c['autor'],f'{n}: sem prova de gravação'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(H/c['ficheiro'])]+(['-af',f'afftdn=nr={limpa}:nf=-38:tn=1'] if limpa else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
db=lambda x:10**(x/20)
def filtro(x,lp,hp):
    F=np.fft.rfft(x,axis=0);f=np.fft.rfftfreq(len(x),1/SR)[:,None]
    if lp:F=F/np.sqrt(1+(f/lp)**6)
    if hp:F=F*np.sqrt((f/hp)**6/(1+(f/hp)**6))
    return np.fft.irfft(F,len(x),axis=0)
def reverbera(x,n,w):
    ir=abre(n);N=len(x)+len(ir);m=np.fft.irfft(np.fft.rfft(x,N,axis=0)*np.fft.rfft(ir,N,axis=0),N,axis=0);m*=np.sqrt((x**2).mean()/((m[:len(x)]**2).mean()+1e-12));y=np.zeros((N,2));y[:len(x)]=x*(1-w);return y+m*w
def porta(x,n):
    b=int(.005*SR);a=np.abs(x).max(1);m=len(a)//b;e=a[:m*b].reshape(m,b).max(1);on=e>e.max()*db(-n);g=np.zeros(m);v=0
    for i in range(m):
        k=on[i:i+2].any();v=1 if k else v*.86;g[i]=v
    return x*np.interp(np.arange(len(x)),np.arange(m)*b+b/2,.03+.97*g)[:,None]
def ciclo(x,n,xf=.6):
    k=min(int(xf*SR),len(x)//3);r=np.linspace(0,1,k)[:,None];o=x.copy()
    while len(o)<n:o=np.vstack([o[:-k],o[-k:]*np.sqrt(1-r)+x[:k]*np.sqrt(r),x[k:]])
    return o[:n]
def mistura(rec):
    T=int(rec['dur']*SR);M=np.zeros((T+5*SR,2))
    for c in rec['camadas']:
        x=abre(c['som'],c.get('limpa',6 if 'pico' in c else 0))[int(c.get('de',0)*SR):]
        d=c.get('dur')
        if c.get('ciclo'):x=ciclo(x,int((d or rec['dur']-c['t'])*SR))
        elif d:x=x[:int(d*SR)]
        if c.get('vel'):k=np.arange(0,len(x)-1,c['vel']);x=np.stack([np.interp(k,np.arange(len(x)),x[:,j]) for j in(0,1)],1)
        x=filtro(x,c.get('lp'),c.get('hp',40));t=c['t']
        if c.get('abre'):x=porta(x,c['abre'])
        if 'pico' in c:
            a=np.abs(x).max(1);x=x*db(c['pico'])/a.max()
            if c.get('golpe',True):on=max(0,np.argmax(a>.25*a.max())-int(.004*SR));t-=on/SR
        else:x=x*db(c['nivel'])/np.sqrt((x**2).mean()+1e-12)
        fi,fo=c.get('fi',.004 if 'pico' in c else .15),c.get('fo',.06 if 'pico' in c else .25);n=len(x);e=np.ones(n);a,b=min(n,int(fi*SR)),min(n,int(fo*SR))
        if a:e[:a]*=np.linspace(0,1,a)
        if b:e[-b:]*=np.linspace(1,0,b)**1.5
        x=x*e[:,None]
        if c.get('sala'):x=reverbera(x,c['sala'],c.get('molhado',.3))
        p=c.get('pan',0);x=x*[np.sqrt(1-max(0,p)),np.sqrt(1+min(0,p))]
        i=int(round(t*SR))
        if i<0:x=x[-i:];i=0
        if c.get('curva'):q=(np.arange(len(x))+i)/SR;k=np.array(c['curva']);x=x*db(np.interp(q,k[:,0],k[:,1]))[:,None]
        n=min(len(x),len(M)-i);M[i:i+n]+=x[:n]
    M=M[:T];M[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]**1.3;return M
def lufs(p):return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',str(p),'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
def main():
    rec=json.loads(pathlib.Path(sys.argv[1]).read_text());v,o=sys.argv[2],pathlib.Path(sys.argv[3]);M=mistura(rec);w=o.with_suffix('.tmp.wav')
    def grava(g,out,args):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-']+args[0]+['-af',f'volume={g}dB,acompressor=threshold=-15dB:ratio=3.5:attack=4:release=90:knee=4,alimiter=limit=.74:level=false:attack=3:release=80']+args[1]+[str(out)],input=M.astype(np.float32).tobytes(),check=True)
    g=0
    for _ in range(6):grava(g,w,([],[]));g+=rec.get('lufs',-17.5)-lufs(w)
    grava(g,o,(['-i',v],['-map','1:v','-map','0:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart']));w.unlink()
    n=sorted({c['som'] for c in rec['camadas']}|{c['sala'] for c in rec['camadas'] if c.get('sala')})
    o.with_suffix('.som.json').write_text(json.dumps({'receita':rec['id'],'sha256':hashlib.sha256(o.read_bytes()).hexdigest(),'sons':{k:{x:CAT[k][x] for x in('autor','fonte','licenca','origem')} for k in n}},ensure_ascii=False,indent=1));print(o.name,round(lufs(o),1),'LUFS',len(rec['camadas']),'camadas')
if __name__=='__main__':main()
