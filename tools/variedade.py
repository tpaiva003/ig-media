#!/usr/bin/env python3
"""Consistência e variedade: o que tem de ser sempre igual e o que tem de mudar.

  python3 tools/variedade.py verificar lote.json     confirma o lote contra o histórico (falha = não avança)
  python3 tools/variedade.py sugerir CO RA FW ...    propõe a próxima configuração de cada conta
  python3 tools/variedade.py registar lote.json      junta ao histórico, depois de o Tiago aprovar

lote.json: [{id, data, modelo, abertura, imagem, fecho, som, clips:[...], dur, trato?}]
Histórico: tools/variedade.historico.json"""
import json,pathlib,sys,datetime as dt
H=pathlib.Path(__file__).resolve().parent;F=json.loads((H/'formatos.json').read_text());HF=H/'variedade.historico.json'
M,R,EX=F['modelos'],F['regras'],F['eixos'];EIXOS=('modelo','abertura','imagem','fecho','som')
hist=lambda:json.loads(HF.read_text()) if HF.exists() else []
conta=lambda i:i['id'][:2]
dia=lambda i:dt.date.fromisoformat(i['data'][:10])
def verificar(L,A):
    """A = histórico. Devolve os erros do lote"""
    e=[];T=sorted(A+L,key=lambda i:(i['data'],i['id']));ids={i['id'] for i in L}
    for i in L:
        n=i['id'];m=M.get(i.get('modelo'))
        if not m:e.append(f"{n}: modelo desconhecido «{i.get('modelo')}»");continue
        if conta(i) not in m['contas']:e.append(f"{n}: o modelo «{i['modelo']}» não está previsto para esta conta")
        if not m['dur'][0]<=i.get('dur',0)<=m['dur'][1]:e.append(f"{n}: {i.get('dur')} s, e «{i['modelo']}» tem {m['dur'][0]} a {m['dur'][1]} s")
        for x in('abertura','imagem','fecho','som'):
            if i.get(x) not in EX[x]:e.append(f"{n}: falta ou está errado «{x}» ({i.get(x)})")
        ant=[a for a in T if conta(a)==conta(i) and (a['data'],a['id'])<(i['data'],i['id'])]
        if ant:
            a=ant[-1];ig=[x for x in EIXOS if a.get(x)==i.get(x)]
            if a.get('modelo')==i['modelo']:e.append(f"{n}: mesmo modelo do anterior ({a['id']})")
            if len(ig)>R['iguais_max']:e.append(f"{n}: igual ao anterior ({a['id']}) em {len(ig)} coisas: {', '.join(ig)}")
        for a in T:
            if a['id']!=n and (a['id'] not in ids or a['id']<n) and abs((dia(a)-dia(i)).days)<=R['clip_repetido_entre_reels_dias']:
                c=set(map(str,a.get('clips',[])))&set(map(str,i.get('clips',[])))
                if c:e.append(f"{n}: clips {', '.join(sorted(c))} já usados em {a['id']}")
        mx=F['contas'].get(conta(i),{}).get('app_max')
        if mx and i.get('imagem')=='app' and sum(a.get('imagem')=='app' for a in ant[-3:])>=max(1,round(4*mx)):e.append(f"{n}: a app desta conta entra no máximo 1 em cada {round(1/mx)} reels")
    S={}
    for i in L:S.setdefault((dia(i).isocalendar()[:2],i.get('modelo')),[]).append(i['id'])
    for (_,m),v in S.items():
        if len(v)>R['mesmo_modelo_na_semana']:e.append(f"modelo «{m}» {len(v)} vezes na mesma semana: {', '.join(v)}")
    nv={}
    for i in L:
        if M.get(i.get('modelo'),{}).get('estado')!='em uso':nv.setdefault(dia(i).isocalendar()[:2],[]).append(i['id'])
    for v in nv.values():
        if len(v)>R['novos_por_semana']:e.append(f"{len(v)} formatos a testar na mesma semana ({', '.join(v)}): máximo {R['novos_por_semana']}")
    return e
def sugerir(c,A):
    """menos usado primeiro; nunca o modelo anterior; cada eixo foge ao valor mais recente"""
    P=sorted([a for a in A if conta(a)==c],key=lambda i:i['data']);u=P[-1] if P else {}
    k=[m for m,v in M.items() if c in v['contas'] and m!=u.get('modelo') and v['estado']!='por fazer'] or [m for m,v in M.items() if c in v['contas'] and m!=u.get('modelo')]
    k.sort(key=lambda m:(sum(a['modelo']==m for a in P),M[m]['estado']!='em uso'))
    q=lambda x:sorted(EX[x],key=lambda v:(v==u.get(x),sum(a.get(x)==v for a in P[-6:])))[0]
    return dict(conta=c,anterior=u.get('id'),modelos=k[:3],**{x:q(x) for x in('abertura','fecho')})
def main():
    o=sys.argv[1]
    if o=='sugerir':
        for c in sys.argv[2:]:print(json.dumps(sugerir(c,hist()),ensure_ascii=False))
        return
    L=json.load(open(sys.argv[2]));A=[a for a in hist() if a['id'] not in {i['id'] for i in L}]
    if o=='registar':HF.write_text(json.dumps(sorted(A+L,key=lambda i:i['data']),ensure_ascii=False,indent=1));print(len(A+L),'no histórico');return
    e=verificar(L,A);print('\n'.join(e) or 'VARIEDADE OK');sys.exit(bool(e))
if __name__=='__main__':main()
