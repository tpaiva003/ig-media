import json, sys
from doodle import person, line, circle
from textpath import glyphs
INK="#1C1C1C"; GRN="#1F9D62"; RED="#D9534F"
def T(x,y,text,size=78,color=INK,anchor="start",w=700):
    g,_=glyphs(text,x,y,size,anchor,700 if w>=600 else 400); return dict(k="glyphs",g=g,c=color)
def P(d,fill=None,stroke=INK,w=3.5): return dict(k="path",d=d,f=fill,c=stroke,w=w)
def people(els, xs, ys, moods, shirts, arms=None):
    hairs="acdbef"
    for i,(x,y) in enumerate(zip(xs,ys)):
        for d,f in person(x,y,0.95,hairs[i],moods[i],shirts[i],(arms or ['down']*6)[i]): els.append(P(d,f))
SH=["#3FA7E0","#F2A541","#7BC67E","#E57373","#9575CD","#4DB6AC"]
NM=["Marta","João","Rita","Pedro","Ana","Luís"]
XS=[190,540,890,190,540,890]; YS=[880,880,880,1240,1240,1240]
sc=[]
# S1 hook
e=[T(90,250,"6 amigos.",104,w=700),T(90,370,"1 casa de férias.",104,w=700)]
house=line([(600,760),(600,560),(780,440),(960,560),(960,760),(600,760)])
e.append(P(house,"#F7E1B5")); e.append(P(line([(740,760),(740,650),(820,650),(820,760)])))
e.append(P(line([(640,600),(700,600),(700,650),(640,650),(640,600)]),"#BFE3F7"))
e.append(T(90,560,"Quem pagou",86,GRN)); e.append(T(90,660,"o quê?",86,GRN))
sc.append(dict(els=e,hold=0.7,speed=2.3))
# S2 contas
e=[T(90,230,"As contas da semana:",80)]
items=[("Marta, a casa","900 €"),("Rita, o supermercado","240 €"),("Pedro, um jantar","180 €"),("João, a gasolina","120 €"),("Ana e Luís","0 €")]
for k,(a,v) in enumerate(items):
    y=400+k*150; e.append(T(90,y,a,66)); e.append(T(990,y,v,66,GRN if v!="0 €" else RED,"end"))
e.append(P(line([(90,1180),(990,1180)]),None,INK,3)); e.append(T(90,1290,"Total: 1 440 €",76))
sc.append(dict(els=e,hold=0.9,speed=2.6))
# S3 confusão
e=[]
people(e,XS,YS,["sad"]*6,SH,['down','scratch','down','down','scratch','down'])
for i in range(6): e.append(T(XS[i],YS[i]+260,NM[i],50,"#555","middle"))
b1=line([(70,330),(1010,330),(1010,470),(300,470),(240,560),(250,470),(70,470),(70,330)])
e.append(P(b1,"#FFFFFF")); e.append(T(120,425,"Eu devo-te ou tu deves-me?",56))
b2=line([(400,520),(1010,520),(1010,650),(900,650),(880,730),(840,650),(400,650),(400,520)])
e.append(P(b2,"#FFFFFF")); e.append(T(440,610,"Eu paguei os cafés!",56))
sc.append(dict(els=e,hold=0.9,speed=4.0))
# S4 Rachar
e=[]
ph=line([(220,300),(860,300),(880,330),(880,1500),(860,1530),(220,1530),(200,1500),(200,330),(220,300)])
e.append(P(ph,"#FFFFFF",INK,4)); e.append(P(line([(470,345),(610,345)]),None,INK,5))
e.append(T(540,470,"Rachar",80,GRN,"middle")); e.append(T(540,570,"Cada um: 240 €",58,INK,"middle"))
tr=[("Ana → Marta","240 €"),("Luís → Marta","240 €"),("João → Marta","120 €"),("Pedro → Marta","60 €")]
for k,(a,v) in enumerate(tr):
    y=720+k*130; e.append(T(260,y,a,54)); e.append(T(830,y,v,54,GRN,"end"))
e.append(T(540,1330,"4 transferências.",62,GRN,"middle")); e.append(T(540,1420,"Feito.",62,INK,"middle"))
sc.append(dict(els=e,hold=1.0,speed=2.8))
# S5 fim
e=[T(90,250,"Divide sem",100),T(90,370,"discutir.",100,GRN)]
people(e,XS,[760,760,760,1120,1120,1120],["happy"]*6,SH,['up','down','up','down','up','down'])
e.append(T(540,1500,"rachar.pt",70,INK,"middle")); e.append(T(540,1600,"Quem é o amigo que nunca paga?",48,"#555","middle"))
sc.append(dict(els=e,hold=1.6,speed=4.0))
json.dump(dict(scenes=sc, note="Exemplo ilustrativo."),open('story.json','w'),ensure_ascii=False)
print(sum(len(s['els']) for s in sc))
