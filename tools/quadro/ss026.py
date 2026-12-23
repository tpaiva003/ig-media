from wbkit import Story
import json
OR="#FF6B35"; PK="#FF3366"; GREY="#6B6F80"; INK="#1C1C1C"; GRN="#15803D"
s=Story(ink=INK,note="Exemplo ilustrativo.")

def sheet(x,y,w,rows,title="encomendas.xlsx",new=(),gone=(),rh=86):
    h=110+rh*len(rows)
    s.rect(x,y,w,h,"#FFFFFF").rect(x,y,w,74,"#E8F5EC").T(x+20,y+52,title,40,GRN)
    for k,(a,b) in enumerate(rows):
        yy=y+74+rh*k
        if k: s.L([(x,yy),(x+w,yy)],None,"#CCCCCC",2.5)
        c=OR if k in new else INK
        s.T(x+24,yy+60,a,48,c).T(x+w-24,yy+60,b,48,c,"end")
        if k in gone: s.L([(x+14,yy+44),(x+w-14,yy+44)],None,PK,6)
    return s
def tick(x,y,c=GRN): return s.L([(x,y),(x+18,y+20),(x+50,y-22)],None,c,7)

# 1 gancho
s.scene(hold=1.1,speed=6.0).T(90,250,"Duas pessoas.",96).T(90,370,"O mesmo Excel.",96,OR)
s.person(300,760,1.15,'b','happy','#F2A541').person(780,760,1.15,'c','happy','#3FA7E0')
s.T(300,1180,"Ana",60,GREY,"middle").T(780,1180,"Rui",60,GREY,"middle")
s.T(90,1400,"3 encomendas desapareceram.",72,PK)
# 2 Ana
s.scene(hold=1.0,speed=6.4).T(90,250,"De manhã, a Ana abre",80).T(90,360,"encomendas.xlsx",80,GRN)
s.person(200,720,0.9,'b','happy','#F2A541').T(200,1040,"Ana",54,GREY,"middle")
sheet(360,560,620,[("Silva","120 €"),("Lopes","45 €"),("Matos","60 €")],new=(0,1,2))
s.T(360,1100,"Mete 3 encomendas.",60,OR).T(360,1180,"Grava.",60,OR)
# 3 Rui
s.scene(hold=1.0,speed=6.4).T(90,250,"À tarde, o Rui abre",80).T(90,360,"a cópia que tinha no email.",72,GRN)
s.person(200,720,0.9,'c','happy','#3FA7E0').T(200,1040,"Rui",54,GREY,"middle")
sheet(360,560,620,[("Costa","80 €")],new=(0,))
s.T(360,940,"Mete 1 encomenda.",60,OR).T(360,1020,"Grava.",60,OR)
# 4 o ultimo a gravar
s.scene(hold=1.5,speed=6.4).T(90,250,"O Rui gravou por último.",80).T(90,360,"O ficheiro dele ganhou.",80,PK)
sheet(230,520,620,[("Silva","120 €"),("Lopes","45 €"),("Matos","60 €"),("Costa","80 €")],gone=(0,1,2))
s.T(90,1130,"As 3 da Ana: apagadas.",72,PK).T(90,1230,"Sem aviso.",64,GREY)
# 5 viragem
s.scene(hold=1.3,speed=6.4).T(90,300,"Ninguém errou.",100).T(90,440,"O ficheiro é que não",80,PK).T(90,540,"aguenta duas pessoas.",80,PK)
s.person(300,900,1.0,'b','sad','#F2A541','scratch').person(780,900,1.0,'c','sad','#3FA7E0','scratch')
# 6 solucao
s.scene(hold=1.8,speed=6.8).T(90,240,"Com uma automação",80).T(90,350,"bem feita:",80,OR)
s.envelope(90,520,150,98).T(165,680,"pedido",40,GREY,"middle").arrow(270,570,380,570,OR)
sheet(380,470,560,[("Silva","120 €"),("Lopes","45 €"),("Matos","60 €"),("Costa","80 €")],title="uma só folha",rh=80)
for k in range(4): tick(962,600+80*k)
s.T(90,1010,"Cada encomenda entra sozinha,",62).T(90,1090,"sempre no fim da folha.",62)
s.T(90,1200,"E confirma que ficou lá.",68,GRN)
# 7 qualidade
s.scene(hold=1.3,speed=6.8).T(90,300,"Uma automação bem feita",76).T(90,400,"não diz só \"feito\".",76).T(90,560,"Confirma.",130,OR)
tick(560,520,OR)
# 8 fim
s.scene(hold=2.4,speed=7.0).T(90,300,"Feito não chega.",100).T(90,420,"Tem de ficar lá.",100,PK)
s.L([(90,470),(640,470)],None,OR,4)
s.T(90,650,"semsuor.ai",64).T(90,800,"Qual é o nome do teu",56,GREY).T(90,880,"ficheiro \"final_v2\"?",56,GREY)
s.save('ss026.json')
_j=json.load(open('ss026.json')); _j['gmin']=0.013; json.dump(_j,open('ss026.json','w'),ensure_ascii=False)
