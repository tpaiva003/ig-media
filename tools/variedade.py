#!/usr/bin/env python3
"""Consistência e variedade: o que tem de ser sempre igual e o que tem de mudar.

  python3 tools/variedade.py verificar lote.json     confirma o lote contra o histórico (falha = não avança)
  python3 tools/variedade.py sugerir CO RA FW ...    propõe a próxima configuração de cada conta
  python3 tools/variedade.py registar lote.json      junta ao histórico, depois de o Tiago aprovar
  python3 tools/variedade.py leitura guiao.json      confirma que há tempo para ler cada plano

lote.json: [{id, data, modelo, abertura, imagem, fecho, som, clips:[...], dur, trato?}]
Histórico: tools/variedade.historico.json"""
import json,pathlib,re,sys,datetime as dt
H=pathlib.Path(__file__).resolve().parent;F=json.loads((H/'formatos.json').read_text());HF=H/'variedade.historico.json'
M,R,EX=F['modelos'],F['regras'],F['eixos'];EIXOS=('modelo','abertura','imagem','fecho','som')
hist=lambda:json.loads(HF.read_text()) if HF.exists() else []
conta=lambda i:i['id'][:2]
dia=lambda i:dt.date.fromisoformat(i['data'][:10])
def campos(L):
    e=[]
    for n,i in enumerate(L):
        q=i.get('id') or f'linha {n+1}'
        if not i.get('id'):e.append(f'{q}: falta o id')
        try:dia(i)
        except Exception:e.append(f'{q}: falta a data (AAAA-MM-DD)')
        if not isinstance(i.get('dur'),(int,float)):e.append(f'{q}: falta a duração')
        if not i.get('clips'):e.append(f'{q}: falta a lista de clips')
    v=[i.get('id') for i in L]
    e+=[f'{x}: aparece mais do que uma vez no lote' for x in sorted({x for x in v if x and v.count(x)>1})]
    return e
def verificar(L,A):
    """A = histórico. Devolve os erros do lote"""
    e=campos(L)
    if e:return e
    ids={i['id'] for i in L};A=[a for a in A if a['id'] not in ids];T=sorted(A+L,key=lambda i:(i['data'],i['id']));pares=set()
    for i in L:
        n=i['id'];m=M.get(i.get('modelo'))
        if not m:e.append(f"{n}: modelo desconhecido «{i.get('modelo')}»");continue
        if conta(i) not in m['contas']:e.append(f"{n}: o modelo «{i['modelo']}» não está previsto para esta conta")
        if m['estado']=='por fazer' and not str(i.get('pronto','')).strip():e.append(f"{n}: «{i['modelo']}» está por fazer; precisa de {m['precisa']}. Dizer em «pronto» como ficou resolvido")
        if not m['dur'][0]<=i['dur']<=m['dur'][1]:e.append(f"{n}: {i['dur']} s, e «{i['modelo']}» tem {m['dur'][0]} a {m['dur'][1]} s")
        for x in('abertura','imagem','fecho','som'):
            if i.get(x) not in EX[x]:e.append(f"{n}: falta ou está errado «{x}» ({i.get(x)})")
        C=[a for a in T if conta(a)==conta(i)];k=C.index(i);so=sum(conta(i) in v['contas'] for v in M.values())<2
        for a in C[max(0,k-1):k]+C[k+1:k+2]:  # o de antes e o de depois
            p=frozenset((n,a['id']))
            if p in pares:continue
            pares.add(p);ig=[x for x in EIXOS if a.get(x)==i.get(x)]
            if a.get('modelo')==i['modelo'] and not so:e.append(f"{n}: mesmo modelo do vizinho ({a['id']})")
            if len(ig)>R['iguais_max']+so:e.append(f"{n}: igual ao vizinho ({a['id']}) em {len(ig)} coisas: {', '.join(ig)}")
        for a in T:
            p=frozenset((n,a['id'],'clip'))
            if a['id']!=n and p not in pares and abs((dia(a)-dia(i)).days)<R['clip_repetido_entre_reels_dias']:
                c=set(map(str,a.get('clips',[])))&set(map(str,i['clips']))
                if c:pares.add(p);e.append(f"{n}: clips {', '.join(sorted(c))} já usados em {a['id']}")
        mx=F['contas'].get(conta(i),{}).get('app_max')
        if mx and i.get('imagem')=='app':
            w=round(1/mx)
            if any(sum(a.get('imagem')=='app' for a in C[j:j+w])>1 for j in range(max(0,k-w+1),k+1)):e.append(f"{n}: a app desta conta entra no máximo 1 em cada {w} reels")
    sem=lambda i:dia(i).isocalendar()[:2]
    for w in {sem(i) for i in L}:
        W=[i for i in T if sem(i)==w]
        for m in {i.get('modelo') for i in L if sem(i)==w}:
            v=[i['id'] for i in W if i.get('modelo')==m]
            if len(v)>R['mesmo_modelo_na_semana']:e.append(f"modelo «{m}» {len(v)} vezes na mesma semana: {', '.join(v)}")
        v=[i['id'] for i in W if M.get(i.get('modelo'),{}).get('estado')!='em uso']
        if len(v)>R['novos_por_semana'] and ids&set(v):e.append(f"{len(v)} formatos a testar na mesma semana ({', '.join(v)}): máximo {R['novos_por_semana']}")
    return e
def sugerir(c,A):
    """menos usado primeiro; nunca o modelo anterior; cada eixo foge ao valor mais recente"""
    T=[m for m,v in M.items() if c in v['contas']]
    if not T:return dict(conta=c,erro='conta sem modelos em formatos.json')
    P=sorted([a for a in A if conta(a)==c],key=lambda i:i['data']);u=P[-1] if P else {}
    k=[m for m in T if (m!=u.get('modelo') or len(T)==1)];pr=[m for m in k if M[m]['estado']!='por fazer'];o=sorted(pr,key=lambda m:(sum(a['modelo']==m for a in P),M[m]['estado']!='em uso'))
    q=lambda x:sorted(EX[x],key=lambda v:(v==u.get(x),sum(a.get(x)==v for a in P[-6:])))[0]
    return dict(conta=c,anterior=u.get('id'),modelos=o[:3],por_fazer={m:M[m]['precisa'] for m in k if M[m]['estado']=='por fazer'},abertura=q('abertura'),fecho=q('fecho'))
def leitura(g):
    """tempo para ler cada plano: 0,2 s por palavra + 0,4 s. Abaixo de três quartos disso, não se lê"""
    e=[];lim=lambda x:re.sub('<[^>]+>',' ',x).replace('\u00a0','_')
    for p in g['planos']:
        t=p.get('textos',[])
        for n,x in enumerate(t or [{'t':0,'x':''}]):
            f=t[n+1]['t'] if n+1<len(t) else p['ate']-p['de'];d=f-x['t'];z=re.sub('<small>.*?</small>','',x['x'])+(' '+p['balao']['x'] if 'balao' in p else '')+''.join(' '+a+' '+b for a,b in p.get('lados',[]))+(' '.join(['']+[a for a,_ in p['opcoes']['itens']]) if 'opcoes' in p and n==0 else '')
            w=len(lim(z).split());pr=.2*w+.4
            if w and d<.75*pr:e.append(f"{g['id']}, aos {p['de']+x['t']:.1f} s: {w} palavras em {d:.1f} s (precisa de {pr:.1f})")
    return e
def main():
    if len(sys.argv)<3 or sys.argv[1] not in('sugerir','verificar','registar','leitura'):sys.exit(__doc__)
    o=sys.argv[1]
    if o=='sugerir':
        for c in sys.argv[2:]:print(json.dumps(sugerir(c,hist()),ensure_ascii=False))
        return
    L=json.load(open(sys.argv[2]))
    if o=='leitura':e=leitura(L);print('\n'.join(e) or 'LEITURA OK');sys.exit(bool(e))
    e=verificar(L,hist())
    if e:print('\n'.join(e));sys.exit(1)
    if o=='registar':
        A=[a for a in hist() if a['id'] not in {i['id'] for i in L}]+L;HF.write_text(json.dumps(sorted(A,key=lambda i:i['data']),ensure_ascii=False,indent=1));print(len(A),'no histórico')
    else:print('VARIEDADE OK')
if __name__=='__main__':main()
