import sys;sys.path.insert(0,__file__.rsplit('/',1)[0]);import variedade as v
B=lambda id,data,modelo,**k:dict(dict(id=id,data=data,modelo=modelo,abertura='cena',imagem='pessoas',fecho='frase',som='mesa',dur=13,clips=[id]),**k)
def t(n,L,A,q):
    e=v.verificar(L,A);ok=(not e) if q is None else any(q in x for x in e);print('ok ' if ok else 'FALHA',n,'' if ok else e);return ok
d=dict(abertura='fala',fecho='pergunta',som='casa')
R=[t('3.ª da semana',[B('RA-3','2027-01-09','conversa')],[B('RA-1','2027-01-04','conversa'),B('FW-1','2027-01-05','conversa'),B('RA-2','2027-01-07','e-justo',**d)],'3 vezes'),
t('vizinho seguinte',[B('RA-0','2027-01-02','conversa')],[B('RA-1','2027-01-04','conversa',**d)],'mesmo modelo'),
t('por fazer',[B('RA-3','2027-01-09','um-plano',dur=8)],[],'por fazer'),t('por fazer pronto',[B('RA-3','2027-01-09','um-plano',dur=8,pronto='sim')],[],None),
t('sem clips',[B('RA-9','2027-01-09','conversa',clips=[])],[],'clips'),t('id repetido',[B('RA-1','2027-01-09','conversa')]*2,[],'mais do que uma vez'),
t('28 dias passa',[B('RA-5','2027-02-01','conversa',clips=[7])],[B('FW-1','2027-01-04','conversa',clips=[7])],None),t('27 dias não',[B('RA-5','2027-01-31','conversa',clips=[7])],[B('FW-1','2027-01-04','conversa',clips=[7])],'já usados'),
t('sem data',[dict(id='RA-1',modelo='conversa')],[],'falta a data'),t('app a mais',[B('CO-9','2027-01-20','pergunta-ao-dinheiro',imagem='app')],[B('CO-8','2027-01-13','conta-que-falta',imagem='app',**d)],'1 em cada 4'),
t('IN seguido',[B('IN-2','2027-01-09','lugar',abertura='fala',fecho='pergunta')],[B('IN-1','2027-01-02','lugar',som='rua')],None),
t('bom',[B('RA-3','2027-01-09','conversa',**d)],[B('RA-2','2027-01-07','e-justo')],None)]
print(v.sugerir('XX',[]),v.sugerir('IN',[B('IN-1','2027-01-02','lugar')])['modelos']);print(sum(R),'de',len(R))
