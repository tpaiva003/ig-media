#!/usr/bin/env python3
"""Porta de abertura e de escrita (jan 2027). python3 qa_abertura.py lista.json  (mesma lista do qa_reels.py; chave opcional "novo3d")
Bloqueia: fotograma 0 vazio, último fotograma preto, fim parado, antítese, «Guarda para», travessões. Avisa (2 avisos = reescrever): 👇, tríades, rótulos, pares curtos, «sozinho»."""
import io,json,re,subprocess,sys
import numpy as np
from PIL import Image
B={'antítese':r"(?i)\bnão (?:é|são|era|foi|está|diz|quer dizer)\b[^.!?\n]{1,60}[.,:;]\s*(?:é|são|era|foi)\b",'antítese «não é o mesmo que»':r"(?i)\bnão (?:é o mesmo que|quer dizer que|é (?:serviço|dinheiro|líquido|lei)\b)",'«guarda para»':r"(?i)\bguard(?:a|e|em)\b(?: (?:isto|est[ea] \w+))? para\b",'travessão':r"[\u2013\u2014]"}
A={'nega no fim':r"(?i)[,.] (?:e )?não (?:só )?(?:o|a|os|as|uma?|com|pela|depois)\b[^.,!?\n]{0,35}[.!]",'👇':"👇",'lista de 3':r"(?m)^1\. .+\n+2\. .+\n+3\. .+$(?!\n+4\.)",'rótulo':r"(?im)(?:^|[.!?] )(?:a|o|os) (?:regra|dica|lição|erro|método|risco|conta|teste|essencial|passos|conselho|fórmula)\b[^.:\n]{0,30}:",'sozinho':r"(?i)\b(?:sozinh[oa]s?|(?:num só|no mesmo) sítio)\b",'envia a quem':r"(?i)\b(?:envi[ae]m?|manda|partilhe?)(?:-o)?(?: isto)? (?:a|com) quem\b"}
def fr(f,t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,t):.3f}','-i',f,'-frames:v','1','-vf','scale=270:-1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    return np.asarray(Image.open(io.BytesIO(b)).convert('L'),float)
def dur(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def bordas(x):return (np.abs(np.diff(x[80:330,18:250],axis=1))>40).mean()*100
def corpo(t):return re.split(r"\n(?:🇬🇧|EN:|Fontes?:|#)",t)[0]
def escrita(t):
    t=corpo(t);return [k for k,r in B.items() if re.search(r,t)],[k for k,r in A.items() if re.search(r,t)]
def video(f):
    e=[];d=dur(f);a=fr(f,0);m=fr(f,.5);z=fr(f,d-.12)
    if bordas(a)<.6:e.append(f'fotograma 0 vazio ({bordas(a):.2f})')
    if np.abs(a-m).mean()<.35:e.append('nada mexe no primeiro meio segundo')
    if z.mean()<6:e.append('último fotograma preto')
    par=0;p=a
    for i in range(1,int(d*2)):
        q=fr(f,i/2);par=par+.5 if np.abs(p-q).mean()<.3 else 0;p=q
        if par>=2:e.append(f'imagem parada aos {i/2:.1f} s');break
    return e
if __name__=='__main__':
    mau=0
    for it in json.load(open(sys.argv[1])):
        e=video(it['mp4']) if it.get('mp4') else [];w=[]
        for t in it.get('texts',[])+([it['caption']] if it.get('caption') else []):b,a=escrita(t);e+=b;w+=a
        w=sorted(set(w))
        if len(w)>=2:e.append('reescrever: '+', '.join(w))
        mau+=bool(e);print(f"{it['id']:10s}",'OK' if not e else 'ERROS: '+'; '.join(e),('| aviso: '+', '.join(w)) if w and not e else '')
    sys.exit(bool(mau))
