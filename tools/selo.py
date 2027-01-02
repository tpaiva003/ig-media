#!/usr/bin/env python3
"""Selo de qualidade: a única porta antes de um reel ser aprovado.

  python3 selo.py lote.json [--rever]      (--rever: cria folhas de fotogramas para o revisor)

lote.json: [{id, mp4, brand, caption, texts?, math?, composicao?, tags_in_comment?, pendente?: [..],
             compreensao?: [{por, data, sha256, imagem?, reconto, historia_certa: bool, mensagem, mensagem_certa: bool, compreensao: 0-10, perdeu_se?}, ...] (2 ou mais),
             (cada espectador dá também vontade, beleza e realismo, 0-10)
             guiao: {estrutura: "MAS/LOGO"|"ESPINHA"|"CIRCULO", batidas: {desejo,problema,pior,viragem,desfecho,licao: segundos}, partilha: "a quem se envia e porquê"},
             revisao?: {por, data, sha256, veredicto: "APROVA"|"BLOQUEIA", notas}}]
A compreensão é do «espectador frio»: só vê os fotogramas, sem legenda nem contexto, e conta a história por palavras dele.
A revisão é de quem NÃO fez o vídeo e fica presa ao sha256 do ficheiro: se o vídeo mudar, deixa de valer.
Resultado: SELO (pode ser aprovado) · CONDICIONADO (falta uma confirmação do Tiago) · SEM SELO (não mostrar para aprovação).
"""
import hashlib,json,pathlib,re,subprocess,sys
H=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(H))
import qa_reels,qa_abertura,variedade
FECHO=re.compile(r"(?i)\b(?:segue|siga|sigam): a seguir\b");SEGUE=re.compile(r"(?i)\b(?:segue|siga|sigam|segue-nos)\b")
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
CAT=H/'som_real'/'catalogo.json'
def imagem(p):
    """impressão digital só da imagem: trocar o som não obriga a repetir o teste e a revisão da imagem"""
    return subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:v','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip()[4:]
def som_real(p,h):
    """critério de som: só gravações reais, com autor, página e licença. Nada sintetizado nem gerado por IA"""
    f=pathlib.Path(p).with_suffix('.som.json')
    if not f.exists():return ['som sem prova de origem: misturar com som_real/misturar.py (só gravações reais)']
    d=json.loads(f.read_text());c=json.loads(CAT.read_text());e=[]
    if d.get('sha256')!=h:e.append('a prova do som é de outra versão do vídeo')
    if len(d.get('sons',{}))<5:e.append('som pobre: menos de 5 gravações')
    for n in d.get('sons',{}):
        k=c.get(n)
        if not k or k.get('origem')!='gravacao' or k.get('licenca')!='CC0-1.0' or not k.get('autor') or not str(k.get('fonte','')).startswith('http'):e.append(f'som «{n}» sem prova de gravação real')
    return e
def mesma(r,h,p):return r.get('sha256')==h or bool(r.get('imagem')) and r['imagem']==imagem(p)
def som(p):
    x=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true,silencedetect=n=-45dB:d=0.7','-f','null','-'],capture_output=True,text=True).stderr
    e=[];i=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",x)[-1])
    if not -19<=i<=-13:e.append(f'volume {i} LUFS (entre -19 e -13)')
    m=[float(s) for s in re.findall(r"silence_start: (-?[\d.]+)",x)]
    if m and m[0]<.3:e.append('começa em silêncio')
    return e
def ficha(it):
    f=pathlib.Path(it['mp4']).with_suffix('.ficha.json');return json.loads(f.read_text()) if f.exists() else {}
MIN_COMPREENSAO=7
def compreensao(C,h,p):
    """dois espectadores frios no mínimo; todos contam a mesma história e acertam na mensagem; nenhum abaixo de 6, média de 7 ou mais"""
    C=[C] if isinstance(C,dict) else C or []
    if len(C)<2:return ['faltam espectadores frios (mínimo 2, um deles pouco atento)']
    e=[]
    for c in C:
        q=c.get('por','espectador')
        if not mesma(c,h,p):e.append(f'o vídeo mudou depois do teste ({q}): repetir')
        if not str(c.get('reconto','')).strip() or c.get('historia_certa') is not True:e.append(f'{q} não contou a história certa')
        if not str(c.get('mensagem','')).strip() or c.get('mensagem_certa') is not True:e.append(f'{q} não percebeu a mensagem')
        if c.get('compreensao',0)<6:e.append(f"{q}: compreensão {c.get('compreensao',0)}/10 (mínimo 6)")
    m=sum(c.get('compreensao',0) for c in C)/len(C)
    if m<MIN_COMPREENSAO:e.append(f'compreensão média {m:.1f}/10 (mínimo {MIN_COMPREENSAO})')
    return e
def qualidade(C):
    """ser percebido não chega: dá vontade de ver, é bonito e não parece artificial. Nenhum abaixo de 6, média de 7 ou mais"""
    C=[C] if isinstance(C,dict) else C or [];e=[]
    for k in('vontade','beleza','realismo'):
        v=[c.get(k) for c in C]
        if not v or any(not isinstance(x,(int,float)) for x in v):e.append(f'falta a nota de {k}');continue
        m=sum(v)/len(v)
        if min(v)<6 or m<7:e.append(f'{k}: {v}, média {m:.1f} (nenhum abaixo de 6, média 7)')
    return e
FORMATOS=json.loads((H/'formatos.json').read_text());MODELOS=tuple(FORMATOS['modelos'])
ESTRUTURAS=('MAS/LOGO','ESPINHA','CIRCULO');BATIDAS=('desejo','problema','pior','viragem','desfecho','licao')
def guiao(g,D,curto=False):
    """a história está montada numa estrutura conhecida e as batidas caem no sítio certo"""
    if not g:return ['falta o guião (estrutura, batidas e a quem se envia)']
    e=[];b=g.get('batidas',{})
    if curto:  # formatos curtos não contam uma história: gancho, resposta e fecho
        if not str(g.get('partilha','')).strip():e.append('falta dizer a quem se envia e porquê')
        f=[k for k in('gancho','resposta','fecho') if not isinstance(b.get(k),(int,float))]
        if f:return e+['faltam batidas: '+', '.join(f)]
        if b['gancho']!=0 or not b['gancho']<b['resposta']<b['fecho']<D:e.append('batidas fora de ordem')
        if not .2<=b['resposta']/D<=.75:e.append(f"resposta aos {b['resposta']/D:.0%} do vídeo (entre 20% e 75%)")
        return e
    if g.get('estrutura') not in ESTRUTURAS:e.append('estrutura desconhecida: '+str(g.get('estrutura')))
    if not str(g.get('partilha','')).strip():e.append('falta dizer a quem se envia e porquê')
    f=[k for k in BATIDAS if not isinstance(b.get(k),(int,float))]
    if f:return e+['faltam batidas: '+', '.join(f)]
    t=[b[k] for k in BATIDAS]
    if t!=sorted(t) or len(set(t))<len(t):e.append('batidas fora de ordem')
    if b['desejo']>.5 and b.get('gancho')!=0:e.append('nem o desejo nem o gancho estão no primeiro fotograma')
    if b['desejo']>3:e.append(f"o desejo só chega aos {b['desejo']} s (máximo 3)")
    if b['problema']>5.5:e.append(f"o problema só chega aos {b['problema']} s (máximo 5,5)")
    if not .3<=b['viragem']/D<=.75:e.append(f"viragem aos {b['viragem']/D:.0%} do vídeo (entre 30% e 75%)")
    if not .6<=b['desfecho']/D<=.92:e.append(f"desfecho aos {b['desfecho']/D:.0%} do vídeo (entre 60% e 92%)")
    return e
TIPOS=('filmagem','app','3d','conversa')
def origem_imagem(p,h):
    """de onde vem a imagem. Filmagem real exige autor ou banco, página e licença; imagem gerada por IA não entra"""
    f=pathlib.Path(p).with_suffix('.imagem.json')
    if not f.exists():return ['imagem sem prova de origem (.imagem.json)'],None
    d=json.loads(f.read_text());e=[]
    if not mesma(d,h,p):e.append('a prova da imagem é de outra versão do vídeo')
    if d.get('tipo') not in TIPOS:e.append('tipo de imagem desconhecido')
    if d.get('tipo')=='filmagem':
        D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout);m=2 if D<=13 else 3 if D<=16 else 4  # num reel curto, voltar ao mesmo objeto dá coerência
        if len(d.get('clips',[]))<m:e.append(f'menos de {m} clips filmados')
        for c in d.get('clips',[]):
            n=c.get('id','?')
            if not str(c.get('fonte','')).startswith('http') or not c.get('licenca'):e.append(f'plano «{n}» sem página ou licença')
            if c.get('ia') is not False:e.append(f'plano «{n}»: confirmar que não foi gerado por IA')
            if c.get('cara') is not False and c.get('papel_neutro') is not True:e.append(f'plano «{n}»: cara reconhecível (usar mãos, objetos e lugares)')
    return e,d.get('tipo')
def duracoes(p):
    x=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,duration','-of','json',p],capture_output=True,text=True).stdout)['streams'];d={s['codec_type']:float(s['duration']) for s in x}
    return [f"imagem acaba aos {d['video']:.1f} s e o som aos {d['audio']:.1f} s"] if abs(d['video']-d['audio'])>.2 else []
def um(it):
    f=ficha(it);h=sha(it['mp4']);e=duracoes(it['mp4'])
    it['composicao']=it.get('composicao') or f.get('composicao') or '?';it['_ult']=''
    if e:return e,h
    T=it.get('texts') or f.get('textos') or []
    if f and not mesma(f,h,it['mp4']):e.append('a ficha é de outra versão do vídeo')
    if not T:e.append('faltam os textos do ecrã (texts)')
    e+=qa_reels.check({**it,'texts':T})[1]+qa_abertura.video(it['mp4'])+som(it['mp4'])+som_real(it['mp4'],h)
    for nome,t in(('ecrã',' '.join(T)),('legenda',it.get('caption',''))):
        b,a=qa_abertura.escrita(t);e+=[f'{x} ({nome})' for x in b]
        if len(a)>=2:e.append(f'reescrever a {nome}: '+', '.join(a))
        if FECHO.search(t):e.append(f'fecho proibido «Segue: a seguir» ({nome})')
    if not SEGUE.search(' '.join(T)):e.append('não pede para seguir no ecrã')
    it['composicao']=it.get('composicao') or f.get('composicao')
    if not it['composicao']:e.append('falta a composição')
    e+=compreensao(it.get('compreensao'),h,it['mp4'])+qualidade(it.get('compreensao'))
    if it['composicao'] not in MODELOS and it['composicao']!='filmagem-legenda':e.append('modelo desconhecido: '+str(it['composicao']))
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',it['mp4']],capture_output=True,text=True).stdout)
    if D>20 and not str(it.get('longo','')).strip():e.append(f'{D:.0f} s: acima de 20 s só com razão escrita em «longo» (as pessoas ficam cerca de 6 s)')
    e+=guiao(it.get('guiao'),D,FORMATOS['modelos'].get(it['composicao'],{}).get('tipo')=='curto');o,it['_tipo']=origem_imagem(it['mp4'],h);e+=o
    r=it.get('revisao')
    if not r:e.append('falta a revisão independente')
    elif not mesma(r,h,it['mp4']):e.append('o vídeo mudou depois da revisão: rever de novo')
    elif r.get('veredicto')!='APROVA':e.append('revisor bloqueou: '+r.get('notas',''))
    it['_ult']=(T or [''])[-1];return e,h
def lote(L):
    """regras do conjunto, com 4 ou mais reels: no máximo metade com a mesma composição e metade a acabar em pergunta"""
    e=[]
    if len(L)<4:return e
    C=[i['composicao'] for i in L]
    for c in set(C):
        if C.count(c)>len(L)/2:e.append(f'{C.count(c)} de {len(L)} reels com a composição «{c}»')
    r=sum(i.get('_tipo') in('filmagem','app') for i in L)
    if r<len(L)/2:e.append(f'só {r} de {len(L)} reels têm imagem real (mínimo metade)')
    p=sum('?' in i['_ult'] for i in L)
    if p>len(L)/2:e.append(f'{p} de {len(L)} acabam em pergunta')
    return e
def folha(it,d):
    d.mkdir(exist_ok=True);o=d/f"{it['id']}.jpg"
    subprocess.run(['ffmpeg','-v','error','-y','-i',it['mp4'],'-vf','fps=1,scale=270:-1,tile=6x4','-frames:v','1',str(o)],check=True);print('ver',o,sha(it['mp4']))
def main():
    L=json.load(open(sys.argv[1]))
    if '--rever' in sys.argv:
        for i in L:folha(i,pathlib.Path(sys.argv[1]).resolve().parent/'revisao')
        return
    R=[];mau=0
    for i in L:
        e,h=um(i);s='SEM SELO' if e else 'CONDICIONADO' if i.get('pendente') else 'SELO';mau+=bool(e)
        R.append({'id':i['id'],'selo':s,'sha256':h,'erros':e,'pendente':i.get('pendente',[])});print(f"{i['id']:8s} {s:13s}",'; '.join(e or i.get('pendente',[])))
    g=lote(L)+['variedade: '+x for x in variedade.verificar(L,variedade.hist())]
    if g:
        mau+=1;print('LOTE SEM SELO:','; '.join(g))
        for r in R:r['selo']='SEM SELO';r['erros'].append('lote: '+'; '.join(g))
    else:print('LOTE OK')
    pathlib.Path(sys.argv[1]).with_suffix('.selo.json').write_text(json.dumps(R,ensure_ascii=False,indent=1));sys.exit(bool(mau))
if __name__=='__main__':main()
