from wbkit import Story
INK="#1C1C1C"; GRN="#15803D"; AMB="#B7950B"; RED="#C0392B"; GREY="#6B6F80"
s=Story(ink=INK,note="Exemplo ilustrativo.")
# 1 gancho
s.scene(hold=0.9,speed=5.8).T(90,250,"No orçamento,",88).T(90,365,"a fábrica trabalha a 100%.",80,GRN)
s.rect(330,720,420,300,"#EAF2F8").L([(330,720),(400,640),(470,720),(540,640),(610,720),(680,640),(750,720)])
s.rect(690,560,40,120,"#DDDDDD").rect(380,820,80,60,"#FFFFFF").rect(500,820,80,60,"#FFFFFF").rect(620,820,80,60,"#FFFFFF")
s.T(540,1180,"todos os dias do ano.",64,GREY,"middle")
# 2 realidade
s.scene(hold=0.9,speed=5.8).T(90,250,"Na vida real,",88).T(90,365,"quase nunca.",88,RED)
s.person(330,760,1.2,'f','sad','#F2A541','scratch')
s.T(560,720,"uma avaria",62).T(560,840,"duas baixas",62).T(560,960,"uma encomenda",62).T(560,1040,"que atrasa",62)
# 3 dado
s.scene(hold=1.4,speed=5.8).T(90,250,"A indústria portuguesa",80).T(90,360,"usa 81,5% da capacidade.",80,AMB)
s.rect(90,560,900,150,"#FFFFFF").rect(90,560,round(900*0.815),150,"#BFE3C8").T(540,665,"81,5%",80,INK,"middle")
s.T(90,820,"Inquérito à indústria, INE e",46,GREY).T(90,880,"Comissão Europeia, 4.º trimestre de 2026.",46,GREY)
# 4 custo fixo por peça
s.scene(hold=1.4,speed=6.4).T(90,250,"Custos fixos: 10 000 €",80).T(90,360,"Capacidade: 1 000 peças",80)
s.T(90,520,"custo fixo por peça",52,GREY)
for k,(a,v,c) in enumerate([("a 100%","10 €",GRN),("a 80%","12,50 €",AMB),("a 60%","16,67 €",RED)]):
    y=680+k*150; s.T(90,y,a,76).T(990,y,v,84,c,"end")
# 5 margem
s.scene(hold=1.6,speed=6.4).T(90,250,"Vendes a 15 €.",80).T(90,360,"O material custa 3 €.",80)
s.T(90,520,"ganhas por peça",52,GREY)
for k,(a,v,c) in enumerate([("a 100%","+2 €",GRN),("a 80%","−0,50 €",RED),("a 60%","−4,67 €",RED)]):
    y=680+k*150; s.T(90,y,a,76).T(990,y,v,84,c,"end")
s.T(90,1180,"O mesmo preço. Outra conta.",64)
# 6 ponto de equilíbrio
s.scene(hold=1.8,speed=6.4).T(90,250,"Para não perder dinheiro,",80).T(90,360,"precisas de 834 peças.",80,GRN)
s.T(90,600,"83,4%",200,INK)
s.T(90,720,"da capacidade.",64,GREY)
s.L([(90,800),(990,800)],None,AMB,4)
s.T(90,960,"A média da indústria:",70).T(90,1070,"81,5%.",110,RED)
# 7 o que fazer
s.scene(hold=2.4,speed=6.7).T(90,250,"No orçamento de 2027,",80).T(90,360,"faz 3 cenários:",80,GRN)
s.L([(90,400),(560,400)],None,AMB,4)
s.T(90,540,"a 100%, a 80% e a 60%.",64).T(90,620,"E vê onde deixas de perder.",64)
s.T(90,800,"onervo.pt",64).T(90,940,"Em que mês a tua empresa",54,GREY).T(90,1010,"esteve mesmo a 100%?",54,GREY)
s.T(90,1180,"Guarda para quando o fizeres.",54,AMB)
s.save('nv.json')
import json
_j=json.load(open('nv.json')); _j['gmin']=0.02; json.dump(_j,open('nv.json','w'),ensure_ascii=False)
