from wbkit import Story
NAVY="#16204A"; BRASS="#B08D57"; GRN="#15803D"; NEG="#B45309"
s=Story(ink=NAVY)
# 1
s.scene(hold=0.8,speed=2.9).T(90,250,"A Sofia tem um salão.",86).T(90,360,"Está sempre cheio.",86,BRASS)
s.rect(560,560,380,420,"#EAF2F8").L([(560,700),(940,700)]).person(330,760,1.15,'b','happy','#F2A541').person(750,820,0.8,'d','happy','#7BC67E')
# 2
s.scene(hold=0.8,speed=3.1).T(90,250,"Mas no fim do mês",86).T(90,360,"sobra pouco.",86,NEG)
s.person(540,760,1.2,'b','sad','#F2A541','scratch').T(540,1250,"Porquê?",90,BRASS,"middle")
# 3
s.scene(hold=0.9,speed=3.3).T(90,250,"Três serviços.",86).T(90,360,"Qual deixa mais?",86,BRASS)
for k,(n,v) in enumerate([("Corte","25 €"),("Coloração","60 €"),("Tratamento","40 €")]):
    y=520+k*260; s.rect(90,y,900,200,"#FFFFFF").T(140,y+125,n,70).T(940,y+125,v,70,NAVY,"end")
s.rect(70,760,940,240,None,BRASS,6).T(540,1390,"A Sofia aposta nesta.",60,BRASS,"middle")
# 4
s.scene(hold=1.4,speed=3.3).T(90,230,"Cada hora do salão",76).T(90,330,"custa 20 €.",76,BRASS)
s.T(90,480,"preço − materiais − horas",50,"#6B6F80")
rows=[("Corte","25 − 1 − 10","14 €",GRN),("Coloração","60 − 18 − 40","2 €",NEG),("Tratamento","40 − 22 − 20","−2 €",NEG)]
for k,(n,c,v,col) in enumerate(rows):
    y=650+k*230; s.T(90,y,n,64).T(90,y+80,c,54,"#6B6F80").T(990,y+40,v,84,col,"end")
# 5
s.scene(hold=1.0,speed=3.5).T(90,260,"A coloração, a mais cara,",72).T(90,360,"deixa só 2 €.",72,NEG)
s.T(90,520,"E o tratamento",72).T(90,620,"dá prejuízo.",72,NEG)
s.person(540,960,1.1,'b','flat','#F2A541')
s.T(90,1400,"Faturar muito não é ganhar muito.",56,NAVY)
# 6
s.scene(hold=1.8,speed=3.9).T(90,300,"Cada número",100).T(90,420,"no seu lugar.",100,BRASS)
s.L([(90,470),(560,470)],None,BRASS,4)
s.T(90,650,"contasorganizadas.com",64).T(90,800,"Sabe quanto lhe deixa",56,"#6B6F80").T(90,880,"cada serviço?",56,"#6B6F80")
s.save('co.json')
